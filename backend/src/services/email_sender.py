"""
邮件发送模块
支持 SMTP 邮件通知
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
import sqlite3

from src.models.init_db import get_connection


def get_email_config() -> Optional[dict]:
    """从数据库获取邮件配置"""
    try:
        conn = get_connection()
        rows = conn.execute("""
            SELECT key, value FROM system_config
            WHERE key IN ('smtp_host', 'smtp_port', 'smtp_user', 'smtp_password', 'smtp_from', 'smtp_ssl')
        """).fetchall()
        conn.close()

        if not rows:
            return None

        config = {row[0]: row[1] for row in rows}
        required_keys = ['smtp_host', 'smtp_port', 'smtp_user', 'smtp_password', 'smtp_from']
        if not all(key in config for key in required_keys):
            return None

        return {
            'host': config['smtp_host'],
            'port': int(config['smtp_port']),
            'user': config['smtp_user'],
            'password': config['smtp_password'],
            'from_addr': config['smtp_from'],
            'use_ssl': config.get('smtp_ssl', 'true').lower() == 'true',
        }
    except Exception as e:
        print(f"[ERROR] 获取邮件配置失败: {e}")
        return None


def send_email(to_addr: str, subject: str, body: str) -> bool:
    """发送邮件"""
    config = get_email_config()
    if not config:
        print("[WARN] 邮件未配置，跳过发送")
        return False

    try:
        msg = MIMEMultipart('alternative')
        msg['From'] = f"CyberWatch <{config['from_addr']}>"
        msg['To'] = to_addr
        msg['Subject'] = f"[CyberWatch] {subject}"

        # HTML 邮件内容
        html_body = f"""
        <html>
        <body style="font-family: 'Segoe UI', Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
            <div style="background: linear-gradient(135deg, #10b981, #06b6d4); padding: 20px; border-radius: 10px 10px 0 0;">
                <h2 style="color: white; margin: 0;">CyberWatch 安全资讯通知</h2>
            </div>
            <div style="background: #f8f9fa; padding: 20px; border: 1px solid #e9ecef; border-top: none;">
                <h3 style="color: #333; margin-top: 0;">{subject}</h3>
                <div style="color: #666; line-height: 1.6;">
                    {body.replace(chr(10), '<br>')}
                </div>
            </div>
            <div style="background: #333; padding: 15px; border-radius: 0 0 10px 10px; text-align: center;">
                <p style="color: #888; margin: 0; font-size: 12px;">
                    CyberWatch 网络安全资讯聚合平台<br>
                    <a href="http://localhost:5173" style="color: #10b981;">访问平台</a>
                </p>
            </div>
        </body>
        </html>
        """

        msg.attach(MIMEText(html_body, 'html', 'utf-8'))

        if config['use_ssl']:
            server = smtplib.SMTP_SSL(config['host'], config['port'])
        else:
            server = smtplib.SMTP(config['host'], config['port'])
            server.starttls()

        server.login(config['user'], config['password'])
        server.sendmail(config['from_addr'], [to_addr], msg.as_string())
        server.quit()

        print(f"[OK] 邮件发送成功: {to_addr}")
        return True

    except Exception as e:
        print(f"[ERROR] 邮件发送失败: {e}")
        return False


def test_email_config() -> bool:
    """测试邮件配置是否正确"""
    config = get_email_config()
    if not config:
        return False

    try:
        if config['use_ssl']:
            server = smtplib.SMTP_SSL(config['host'], config['port'])
        else:
            server = smtplib.SMTP(config['host'], config['port'])
            server.starttls()

        server.login(config['user'], config['password'])
        server.quit()
        return True
    except Exception as e:
        print(f"[ERROR] 邮件配置测试失败: {e}")
        return False


if __name__ == "__main__":
    print("Email sender module loaded.")
    config = get_email_config()
    if config:
        print(f"邮件配置: {config['host']}:{config['port']}")
    else:
        print("邮件未配置")
