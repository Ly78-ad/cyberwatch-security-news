"""
数据采集与清洗模块
- 支持多源 RSS 采集
- HTML 清洗防 XSS
- 时间标准化
- 参数化查询防注入
- 自动重试机制
"""
import sqlite3
import re
from datetime import datetime
from typing import List, Dict, Optional

import feedparser
from bs4 import BeautifulSoup
import httpx

from src.models.init_db import get_connection

# User-Agent 配置
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

# 重试配置
MAX_RETRIES = 3
RETRY_DELAY = 2  # 秒

# 数据源配置
RSS_SOURCES = [
    {
        "name": "SeeBug",
        "url": "https://paper.seebug.org/rss/",
    },
    {
        "name": "安全客",
        "url": "https://api.anquanke.com/data/v1/rss",
    },
    {
        "name": "先知社区",
        "url": "https://xz.aliyun.com/feed",
    },
    {
        "name": "嘶吼",
        "url": "https://www.4hou.com/feed",
    },
    {
        "name": "IT之家",
        "url": "https://www.ithome.com/rss/",
    },
]


def clean_html(raw_html: Optional[str]) -> str:
    """
    清洗 HTML，移除所有标签，防存储型 XSS
    截断前 500 字作为摘要
    """
    if not raw_html:
        return ""
    soup = BeautifulSoup(raw_html, "lxml")
    text = soup.get_text(separator=" ", strip=True)
    text = re.sub(r'\s+', ' ', text).strip()
    return text[:500]


def normalize_time(raw_time: Optional[str]) -> Optional[str]:
    """
    将多样化时间戳统一为北京时间（UTC+8）YYYY-MM-DD HH:MM:SS 格式
    - 有时区标记（如 +0800、UTC）→ 转换为北京时间
    - 无时区标记 → 视为已是北京时间（RSS 源均为中文站点）
    """
    if not raw_time:
        return None

    from datetime import timezone, timedelta

    # 北京时间 UTC+8
    beijing_tz = timezone(timedelta(hours=8))

    formats = [
        "%a, %d %b %Y %H:%M:%S %z",   # Mon, 25 May 2026 16:55:09 +0800
        "%Y-%m-%dT%H:%M:%S%z",         # 2026-05-28T16:40:39+08:00
        "%Y-%m-%dT%H:%M:%SZ",          # 2026-05-28T08:40:39Z (UTC)
        "%Y-%m-%d %H:%M:%S",           # 2026-05-28 16:40:39 (无时区)
        "%Y-%m-%d",                     # 2026-05-28
    ]

    raw_time = raw_time.strip()
    for fmt in formats:
        try:
            dt = datetime.strptime(raw_time, fmt)
            if dt.tzinfo is not None:
                # 有时区信息，统一转换为北京时间
                dt = dt.astimezone(beijing_tz)
            # 无时区信息，视为已是北京时间，直接格式化
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
    return None


def fetch_feed(source: Dict) -> List[Dict]:
    """采集单个 RSS 源，带重试机制"""
    items = []
    headers = {"User-Agent": USER_AGENT}

    for attempt in range(MAX_RETRIES):
        try:
            resp = httpx.get(
                source["url"],
                timeout=15,
                follow_redirects=True,
                headers=headers
            )
            resp.raise_for_status()
            feed = feedparser.parse(resp.text)

            for entry in feed.entries:
                summary_raw = getattr(entry, "summary", "") or getattr(entry, "description", "")
                content_raw = ""
                if hasattr(entry, "content") and entry.content:
                    content_raw = entry.content[0].get("value", "")

                items.append({
                    "title": clean_html(getattr(entry, "title", "")),
                    "source": source["name"],
                    "summary": clean_html(summary_raw),
                    "content": clean_html(content_raw) if content_raw else clean_html(summary_raw),
                    "url": getattr(entry, "link", ""),
                    "publish_time": normalize_time(getattr(entry, "published", None)),
                })
            break  # 成功则退出重试循环

        except Exception as e:
            if attempt < MAX_RETRIES - 1:
                print(f"[WARN] 采集 {source['name']} 第 {attempt + 1} 次失败，{RETRY_DELAY}秒后重试: {e}")
                import time
                time.sleep(RETRY_DELAY)
            else:
                print(f"[ERROR] 采集 {source['name']} 失败（已重试 {MAX_RETRIES} 次）: {e}")

    return items


def save_to_db(items: List[Dict]) -> List[Dict]:
    """参数化查询写入数据库，跳过重复 URL，返回新插入的条目"""
    conn = get_connection()
    cursor = conn.cursor()
    inserted, skipped = 0, 0
    new_items = []

    for item in items:
        if not item["url"] or not item["title"]:
            skipped += 1
            continue
        try:
            cursor.execute("""
                INSERT INTO news (title, source, summary, content, url, publish_time)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                item["title"],
                item["source"],
                item["summary"],
                item["content"],
                item["url"],
                item["publish_time"],
            ))
            inserted += 1
            new_items.append(item)
        except sqlite3.IntegrityError:
            skipped += 1
            continue

    conn.commit()
    conn.close()
    print(f"[OK] 写入 {inserted} 条，跳过 {skipped} 条")
    return new_items


def run_crawl():
    """执行一次完整采集"""
    print(f"[INFO] 开始采集 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    all_items = []
    for source in RSS_SOURCES:
        items = fetch_feed(source)
        all_items.extend(items)
        print(f"  - {source['name']}: 获取 {len(items)} 条")
    new_items = save_to_db(all_items)

    # F4: 自动打标签
    try:
        from src.services.auto_tagger import tag_all_untagged
        tag_all_untagged()
    except Exception as e:
        print(f"[WARN] 自动打标签失败: {e}")

    # F2: 只对新采集的资讯进行通知
    if new_items:
        try:
            from src.services.notifier import check_and_notify
            # 获取新插入资讯的 ID
            conn = get_connection()
            for item in new_items:
                row = conn.execute(
                    "SELECT id, title, summary FROM news WHERE url = ?",
                    (item["url"],)
                ).fetchone()
                if row:
                    check_and_notify(row[0], row[1], row[2] or "")
            conn.close()
            print(f"[INFO] 已对 {len(new_items)} 条新资讯进行通知检查")
        except Exception as e:
            print(f"[WARN] 通知失败: {e}")

    print("[INFO] 采集完成")


if __name__ == "__main__":
    run_crawl()
