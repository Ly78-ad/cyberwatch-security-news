"""
F1 - CVE 漏洞数据关联模块
从资讯文本中提取 CVE 编号，通过 NVD API 获取详情并缓存
"""
import re
import sqlite3
import json
from typing import List, Dict, Optional
from datetime import datetime

import httpx

from src.models.init_db import get_connection

# CVE 编号正则
CVE_PATTERN = re.compile(r'CVE-\d{4}-\d{4,}', re.IGNORECASE)

# NVD API 2.0
NVD_API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"

# 请求间隔（秒），NVD API 限制 5 req/30s (无 API key)
REQUEST_DELAY = 6.5


def extract_cve_ids(text: str) -> List[str]:
    """从文本中提取所有 CVE 编号"""
    if not text:
        return []
    matches = CVE_PATTERN.findall(text)
    # 统一大写并去重
    return list(set(m.upper() for m in matches))


def fetch_cve_from_nvd(cve_id: str) -> Optional[Dict]:
    """从 NVD API 获取单个 CVE 详情"""
    try:
        resp = httpx.get(
            NVD_API_URL,
            params={"cveId": cve_id},
            timeout=15,
            headers={"User-Agent": "CyberWatch/1.0"},
        )
        if resp.status_code == 200:
            data = resp.json()
            vulns = data.get("vulnerabilities", [])
            if vulns:
                cve_data = vulns[0].get("cve", {})
                # 提取描述
                desc_list = cve_data.get("descriptions", [])
                description = ""
                for d in desc_list:
                    if d.get("lang") == "en":
                        description = d.get("value", "")
                        break
                if not description and desc_list:
                    description = desc_list[0].get("value", "")

                # 提取 CVSS 评分
                metrics = cve_data.get("metrics", {})
                cvss_score = None
                severity = None
                for version_key in ["cvssMetricV31", "cvssMetricV30", "cvssMetricV2"]:
                    metric_list = metrics.get(version_key, [])
                    if metric_list:
                        cvss_data = metric_list[0].get("cvssData", {})
                        cvss_score = cvss_data.get("baseScore")
                        severity = cvss_data.get("baseSeverity")
                        break

                # 提取参考链接
                refs = cve_data.get("references", [])
                ref_urls = [r.get("url", "") for r in refs[:5]]

                return {
                    "cve_id": cve_id,
                    "description": description[:500],
                    "severity": severity,
                    "cvss_score": cvss_score,
                    "published": cve_data.get("published", "")[:10],
                    "references_json": json.dumps(ref_urls, ensure_ascii=False),
                }
        elif resp.status_code == 403:
            print(f"[WARN] NVD API 限流，稍后重试: {cve_id}")
    except Exception as e:
        print(f"[WARN] 获取 CVE {cve_id} 失败: {e}")
    return None


def get_cve_info(cve_id: str) -> Optional[Dict]:
    """获取 CVE 信息（优先缓存）"""
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM cve_cache WHERE cve_id = ?", (cve_id,)
    ).fetchone()
    conn.close()

    if row:
        return {
            "cve_id": row[0],
            "description": row[1],
            "severity": row[2],
            "cvss_score": row[3],
            "published": row[4],
            "references": json.loads(row[5]) if row[5] else [],
        }

    # 缓存未命中，从 NVD 获取
    info = fetch_cve_from_nvd(cve_id)
    if info:
        conn = get_connection()
        try:
            conn.execute("""
                INSERT OR REPLACE INTO cve_cache
                (cve_id, description, severity, cvss_score, published, references_json)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                info["cve_id"], info["description"], info["severity"],
                info["cvss_score"], info["published"], info["references_json"],
            ))
            conn.commit()
        except sqlite3.Error:
            pass
        conn.close()

        return {
            "cve_id": info["cve_id"],
            "description": info["description"],
            "severity": info["severity"],
            "cvss_score": info["cvss_score"],
            "published": info["published"],
            "references": json.loads(info["references_json"]) if info["references_json"] else [],
        }

    return None


def scan_news_for_cves():
    """扫描所有资讯，提取 CVE 编号并建立关联"""
    import time

    conn = get_connection()
    rows = conn.execute("""
        SELECT n.id, n.title, n.summary, n.content FROM news n
        WHERE NOT EXISTS (SELECT 1 FROM news_cve nc WHERE nc.news_id = n.id)
    """).fetchall()
    conn.close()

    total_cves = 0
    for row in rows:
        news_id = row[0]
        text = f"{row[1]} {row[2] or ''} {row[3] or ''}"
        cve_ids = extract_cve_ids(text)

        if cve_ids:
            conn = get_connection()
            for cve_id in cve_ids:
                try:
                    conn.execute(
                        "INSERT OR IGNORE INTO news_cve (news_id, cve_id) VALUES (?, ?)",
                        (news_id, cve_id),
                    )
                    total_cves += 1
                except sqlite3.Error:
                    pass
            conn.commit()
            conn.close()

            # 逐个获取 CVE 详情（遵守 NVD 速率限制）
            for cve_id in cve_ids:
                get_cve_info(cve_id)
                time.sleep(REQUEST_DELAY)

    print(f"[OK] CVE 扫描完成，关联 {total_cves} 条 CVE")
    return total_cves


def get_cves_for_news(news_id: int) -> List[Dict]:
    """获取某条资讯关联的所有 CVE"""
    conn = get_connection()
    rows = conn.execute("""
        SELECT nc.cve_id, c.description, c.severity, c.cvss_score, c.published, c.references_json
        FROM news_cve nc
        LEFT JOIN cve_cache c ON c.cve_id = nc.cve_id
        WHERE nc.news_id = ?
    """, (news_id,)).fetchall()
    conn.close()

    result = []
    for row in rows:
        result.append({
            "cve_id": row[0],
            "description": row[1] or "",
            "severity": row[2] or "UNKNOWN",
            "cvss_score": row[3],
            "published": row[4] or "",
            "references": json.loads(row[5]) if row[5] else [],
        })
    return result


if __name__ == "__main__":
    scan_news_for_cves()
