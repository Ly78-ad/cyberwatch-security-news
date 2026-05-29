"""
F4 - 自动标签 + 情感分析模块
基于关键词规则的轻量级实现，无外部 ML 依赖
"""
import re
import sqlite3
from typing import List, Tuple
from src.models.init_db import get_connection

# 标签关键词规则
TAG_RULES = {
    "漏洞": [
        "CVE-", "漏洞", "vulnerability", "exploit", "PoC", "RCE", "XSS", "SQL注入",
        "SQL injection", "buffer overflow", "溢出", "提权", "privilege escalation",
        "0day", "zero-day", "补丁", "patch", "修复", "fix", "安全更新",
    ],
    "数据泄露": [
        "数据泄露", "data breach", "数据泄漏", "泄露", "leak", "exposed",
        "数据库暴露", "信息泄露", "隐私", "privacy", "GDPR", "拖库",
    ],
    "APT": [
        "APT", "高级持续性威胁", "国家级攻击", "apt", "高级威胁",
        "供应链攻击", "supply chain", "后门", "backdoor", "木马", "trojan",
        "远控", "RAT", "间谍", "spyware",
    ],
    "勒索软件": [
        "勒索", "ransomware", "勒索软件", "加密勒索", "赎金", "WannaCry",
        "LockBit", "REvil", "Conti",
    ],
    "Web安全": [
        "Web安全", "web security", "OWASP", "注入攻击", "injection",
        "CSRF", "SSRF", "文件上传", "file upload", "目录遍历", "XSS",
        "跨站脚本", "cross-site",
    ],
    "网络攻击": [
        "DDoS", "僵尸网络", "botnet", "钓鱼", "phishing", "攻击", "attack",
        "入侵", "intrusion", "黑客", "hacker", "恶意软件", "malware",
    ],
    "密码学": [
        "加密", "encryption", "密码学", "cryptography", "证书", "certificate",
        "SSL", "TLS", "HTTPS", "PKI", "密钥", "key",
    ],
    "移动安全": [
        "移动安全", "mobile security", "Android", "iOS", "安卓", "应用安全",
        "app安全", "移动应用",
    ],
}

# 情感关键词
POSITIVE_WORDS = [
    "修复", "已修复", "patched", "fixed", "防护", "防护措施", "安全加固",
    "加固", "升级", "update", "mitigation", "缓解", "检测", "detection",
    "预警", "预警通告", "安全建议", "best practice",
]

NEGATIVE_WORDS = [
    "严重", "critical", "高危", "紧急", "urgent", "攻击", "attack",
    "泄露", "breach", "入侵", "入侵检测", "恶意", "malicious",
    "威胁", "threat", "0day", "在野利用", "exploited", "勒索",
    "ransomware", "损失", "loss", "事件", "incident",
]


def classify_tags(title: str, summary: str) -> List[str]:
    """根据关键词规则自动打标签"""
    text = f"{title} {summary}".lower()
    tags = []
    for tag, keywords in TAG_RULES.items():
        for kw in keywords:
            if kw.lower() in text:
                tags.append(tag)
                break
    return tags


def analyze_sentiment(title: str, summary: str) -> list:
    """基于关键词提取实际匹配到的关键词"""
    text = f"{title} {summary}".lower()
    matched = []
    for w in POSITIVE_WORDS:
        if w.lower() in text:
            matched.append(w)
    for w in NEGATIVE_WORDS:
        if w.lower() in text:
            matched.append(w)
    return matched[:3]


def tag_news_item(news_id: int, title: str, summary: str):
    """为单条资讯打标签并入库"""
    tags = classify_tags(title, summary)
    sentiment_words = analyze_sentiment(title, summary)

    for word in sentiment_words:
        if word not in tags:
            tags.append(word)

    conn = get_connection()
    cursor = conn.cursor()
    for tag in tags:
        try:
            cursor.execute(
                "INSERT OR IGNORE INTO news_tags (news_id, tag) VALUES (?, ?)",
                (news_id, tag),
            )
        except sqlite3.Error:
            pass
    conn.commit()
    conn.close()


def tag_all_untagged():
    """批量为未打标签的资讯打标签"""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    rows = cursor.execute("""
        SELECT n.id, n.title, n.summary FROM news n
        WHERE NOT EXISTS (SELECT 1 FROM news_tags t WHERE t.news_id = n.id)
    """).fetchall()
    conn.close()

    count = 0
    for row in rows:
        tag_news_item(row["id"], row["title"], row["summary"] or "")
        count += 1

    print(f"[OK] 已为 {count} 条资讯打标签")
    return count


def get_tags_for_news(news_id: int) -> List[str]:
    """获取某条资讯的所有标签"""
    conn = get_connection()
    rows = conn.execute(
        "SELECT tag FROM news_tags WHERE news_id = ?", (news_id,)
    ).fetchall()
    conn.close()
    return [row[0] for row in rows]


def get_all_tags_with_count() -> List[dict]:
    """获取所有标签及数量"""
    conn = get_connection()
    rows = conn.execute("""
        SELECT tag, COUNT(*) as count FROM news_tags
        WHERE tag NOT LIKE 'sentiment:%'
        GROUP BY tag ORDER BY count DESC
    """).fetchall()
    conn.close()
    return [{"tag": row[0], "count": row[1]} for row in rows]


if __name__ == "__main__":
    tag_all_untagged()
