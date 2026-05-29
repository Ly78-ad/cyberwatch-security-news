"""
数据库初始化脚本 - SQLite + FTS5 全文检索
"""
import sqlite3
from pathlib import Path

DB_DIR = Path(__file__).resolve().parent.parent.parent / "data"
DB_PATH = DB_DIR / "security_news.db"


def get_connection():
    """获取数据库连接"""
    DB_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.row_factory = sqlite3.Row
    return conn


def create_tables(conn: sqlite3.Connection):
    """创建表结构"""
    cursor = conn.cursor()

    # 1. 资讯表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT    NOT NULL,
            source      TEXT    NOT NULL,
            summary     TEXT,
            content     TEXT,
            url         TEXT    NOT NULL UNIQUE,
            publish_time TEXT,
            crawl_time  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)

    # 2. FTS5 全文检索虚拟表
    cursor.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS news_fts USING fts5(
            title,
            summary,
            content='news',
            content_rowid='id',
            tokenize='unicode61'
        )
    """)

    # 3. 触发器 - INSERT 同步
    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS news_ai AFTER INSERT ON news BEGIN
            INSERT INTO news_fts(rowid, title, summary)
            VALUES (new.id, new.title, new.summary);
        END
    """)

    # 4. 触发器 - DELETE 同步
    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS news_ad AFTER DELETE ON news BEGIN
            INSERT INTO news_fts(news_fts, rowid, title, summary)
            VALUES ('delete', old.id, old.title, old.summary);
        END
    """)

    # 5. 触发器 - UPDATE 同步
    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS news_au AFTER UPDATE ON news BEGIN
            INSERT INTO news_fts(news_fts, rowid, title, summary)
            VALUES ('delete', old.id, old.title, old.summary);
            INSERT INTO news_fts(rowid, title, summary)
            VALUES (new.id, new.title, new.summary);
        END
    """)

    # 6. 资讯标签表 (F4)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news_tags (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            news_id INTEGER NOT NULL REFERENCES news(id) ON DELETE CASCADE,
            tag     TEXT    NOT NULL,
            UNIQUE(news_id, tag)
        )
    """)

    # 7. CVE 缓存表 (F1)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cve_cache (
            cve_id      TEXT PRIMARY KEY,
            description TEXT,
            severity    TEXT,
            cvss_score  REAL,
            published   TEXT,
            references_json TEXT,
            fetched_at  TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)

    # 8. 资讯-CVE 关联表 (F1)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news_cve (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            news_id INTEGER NOT NULL REFERENCES news(id) ON DELETE CASCADE,
            cve_id  TEXT    NOT NULL,
            UNIQUE(news_id, cve_id)
        )
    """)

    # 9. 用户表 (F3)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            email         TEXT,
            role          TEXT    NOT NULL DEFAULT 'user',
            created_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)
    # 兼容旧表：尝试添加 role 字段
    try:
        cursor.execute("ALTER TABLE users ADD COLUMN role TEXT NOT NULL DEFAULT 'user'")
    except sqlite3.OperationalError:
        pass

    # 10. 关键词订阅表 (F2)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            keyword    TEXT    NOT NULL,
            webhook_url TEXT,
            email      TEXT,
            is_active  INTEGER NOT NULL DEFAULT 1,
            created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)
    # 兼容旧表：尝试添加 email 字段
    try:
        cursor.execute("ALTER TABLE subscriptions ADD COLUMN email TEXT")
    except sqlite3.OperationalError:
        pass

    # 11. 收藏表 (F3)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookmarks (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            news_id    INTEGER NOT NULL REFERENCES news(id) ON DELETE CASCADE,
            created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
            UNIQUE(user_id, news_id)
        )
    """)

    # 12. 阅读历史表 (F3)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reading_history (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            news_id    INTEGER NOT NULL REFERENCES news(id) ON DELETE CASCADE,
            read_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)

    # 13. RSS 源管理表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rss_sources (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT    NOT NULL,
            url        TEXT    NOT NULL UNIQUE,
            is_active  INTEGER NOT NULL DEFAULT 1,
            created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)

    # 14. 操作日志表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin_logs (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            admin_user TEXT    NOT NULL,
            action     TEXT    NOT NULL,
            detail     TEXT,
            created_at TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)

    # 15. 系统配置表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_config (
            key        TEXT PRIMARY KEY,
            value      TEXT,
            updated_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    """)

    # 索引
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_news_source ON news(source)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_news_publish_time ON news(publish_time)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_tags_news_id ON news_tags(news_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_tags_tag ON news_tags(tag)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_news_cve_news_id ON news_cve(news_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_news_cve_cve_id ON news_cve(cve_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_bookmarks_user ON bookmarks(user_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_history_user ON reading_history(user_id)")

    conn.commit()


def rebuild_fts(conn: sqlite3.Connection):
    """重建 FTS 索引"""
    conn.execute("INSERT INTO news_fts(news_fts) VALUES('rebuild')")
    conn.commit()


def seed_admin(conn: sqlite3.Connection):
    """预置管理员账号 + 默认 RSS 源 + 默认配置"""
    import hashlib, secrets
    # 管理员账号
    row = conn.execute("SELECT id FROM users WHERE username = '123456'").fetchone()
    if row:
        conn.execute("UPDATE users SET role = 'admin' WHERE username = '123456'")
    else:
        salt = secrets.token_hex(16)
        pw_hash = f"{salt}${hashlib.sha256(f'{salt}654321'.encode()).hexdigest()}"
        conn.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, 'admin')",
            ("123456", pw_hash),
        )
    # 默认 RSS 源
    default_sources = [
        ("SeeBug", "https://paper.seebug.org/rss/"),
        ("安全客", "https://api.anquanke.com/data/v1/rss"),
        ("先知社区", "https://xz.aliyun.com/feed"),
        ("安全脉搏", "https://www.secpulse.com/feed"),
    ]
    for name, url in default_sources:
        conn.execute(
            "INSERT OR IGNORE INTO rss_sources (name, url) VALUES (?, ?)",
            (name, url),
        )
    # 默认系统配置
    default_configs = [
        ("crawl_interval_minutes", "10"),
        ("nvd_api_key", ""),
        ("site_name", "CyberWatch"),
    ]
    for key, value in default_configs:
        conn.execute(
            "INSERT OR IGNORE INTO system_config (key, value) VALUES (?, ?)",
            (key, value),
        )
    conn.commit()


def init_database():
    """初始化数据库入口"""
    try:
        conn = get_connection()
        create_tables(conn)
        seed_admin(conn)
        print(f"[OK] 数据库初始化完成: {DB_PATH}")
        conn.close()
        return True
    except sqlite3.Error as e:
        print(f"[ERROR] 数据库初始化失败: {e}")
        return False


if __name__ == "__main__":
    init_database()
