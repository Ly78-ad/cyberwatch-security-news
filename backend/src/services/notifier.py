"""
F2 - 推送通知模块
支持钉钉、企业微信机器人 Webhook 和邮件通知
"""
import json
import sqlite3
from typing import List, Dict, Optional

import httpx

from src.models.init_db import get_connection
from src.services.email_sender import send_email


def send_dingtalk(webhook_url: str, title: str, text: str) -> bool:
    """发送钉钉机器人消息"""
    payload = {
        "msgtype": "markdown",
        "markdown": {
            "title": f"[CyberWatch] {title}",
            "text": f"### {title}\n\n{text}\n\n---\n*CyberWatch 网络安全资讯聚合平台*",
        },
    }
    try:
        resp = httpx.post(webhook_url, json=payload, timeout=10)
        data = resp.json()
        return data.get("errcode") == 0
    except Exception as e:
        print(f"[WARN] 钉钉推送失败: {e}")
        return False


def send_wechat_work(webhook_url: str, title: str, text: str) -> bool:
    """发送企业微信机器人消息"""
    payload = {
        "msgtype": "markdown",
        "markdown": {
            "content": f"## {title}\n\n{text}\n\n> CyberWatch 网络安全资讯聚合平台",
        },
    }
    try:
        resp = httpx.post(webhook_url, json=payload, timeout=10)
        data = resp.json()
        return data.get("errcode") == 0
    except Exception as e:
        print(f"[WARN] 企微推送失败: {e}")
        return False


def send_feishu(webhook_url: str, title: str, text: str) -> bool:
    """发送飞书机器人消息"""
    payload = {
        "msg_type": "interactive",
        "card": {
            "header": {
                "title": {
                    "tag": "plain_text",
                    "content": f"[CyberWatch] {title}"
                },
                "template": "green"
            },
            "elements": [
                {
                    "tag": "markdown",
                    "content": f"**{title}**\n\n{text}\n\n---\n*CyberWatch 网络安全资讯聚合平台*"
                }
            ]
        }
    }
    try:
        resp = httpx.post(webhook_url, json=payload, timeout=10)
        data = resp.json()
        return data.get("code") == 0 or data.get("StatusCode") == 0
    except Exception as e:
        print(f"[WARN] 飞书推送失败: {e}")
        return False


def detect_webhook_type(url: str) -> str:
    """根据 URL 自动判断 Webhook 类型"""
    if "dingtalk" in url or "oapi.dingtalk" in url:
        return "dingtalk"
    elif "qyapi.weixin" in url or "work.weixin" in url or "weixin" in url:
        return "wechat_work"
    elif "feishu" in url or "larksuite" in url:
        return "feishu"
    return "dingtalk"  # 默认钉钉


def send_webhook(webhook_url: str, title: str, text: str) -> bool:
    """统一发送入口"""
    wh_type = detect_webhook_type(webhook_url)
    if wh_type == "dingtalk":
        return send_dingtalk(webhook_url, title, text)
    elif wh_type == "wechat_work":
        return send_wechat_work(webhook_url, title, text)
    elif wh_type == "feishu":
        return send_feishu(webhook_url, title, text)
    return False


def check_and_notify(news_id: int, title: str, summary: str):
    """检查新资讯是否匹配用户订阅的关键词，匹配则推送"""
    conn = get_connection()
    rows = conn.execute("""
        SELECT s.id, s.user_id, s.keyword, s.webhook_url, s.email
        FROM subscriptions s
        WHERE s.is_active = 1
    """).fetchall()

    # 获取用户邮箱（如果订阅中没有配置邮箱）
    user_emails = {}
    for row in rows:
        sub_id, user_id, keyword, webhook_url, email = row
        if user_id not in user_emails and not email:
            user_row = conn.execute("SELECT email FROM users WHERE id = ?", (user_id,)).fetchone()
            if user_row and user_row[0]:
                user_emails[user_id] = user_row[0]

    conn.close()

    text = f"{title} {summary or ''}".lower()
    notified_webhook = []
    notified_email = []

    for row in rows:
        sub_id, user_id, keyword, webhook_url, email = row
        if keyword.lower() in text:
            msg_text = f"**关键词**: {keyword}\n\n**摘要**: {summary[:200] if summary else '无'}"

            # Webhook 通知
            if webhook_url:
                if send_webhook(webhook_url, title, msg_text):
                    notified_webhook.append(sub_id)

            # 邮件通知
            email_addr = email or user_emails.get(user_id)
            if email_addr:
                email_body = f"关键词: {keyword}\n\n摘要: {summary[:200] if summary else '无'}"
                if send_email(email_addr, title, email_body):
                    notified_email.append(sub_id)

    if notified_webhook:
        print(f"[OK] Webhook 推送: {len(notified_webhook)} 个订阅匹配")
    if notified_email:
        print(f"[OK] 邮件推送: {len(notified_email)} 个订阅匹配")


def get_user_subscriptions(user_id: int) -> List[Dict]:
    """获取用户的所有订阅"""
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, keyword, webhook_url, is_active, created_at FROM subscriptions WHERE user_id = ?",
        (user_id,),
    ).fetchall()
    conn.close()
    return [
        {
            "id": r[0], "keyword": r[1], "webhook_url": r[2],
            "is_active": bool(r[3]), "created_at": r[4],
        }
        for r in rows
    ]


if __name__ == "__main__":
    print("Notifier module loaded. Use check_and_notify() to test.")
