"""
定时调度模块
- 使用 APScheduler BlockingScheduler
- 从数据库 system_config 读取采集间隔，支持动态调整
"""
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

from src.crawler.spider import run_crawl
from src.models.init_db import init_database, get_connection

# 默认采集间隔（分钟）
DEFAULT_CRAWL_INTERVAL_MINUTES = 5


def get_crawl_interval():
    """从数据库读取采集间隔（分钟）"""
    try:
        conn = get_connection()
        row = conn.execute("SELECT value FROM system_config WHERE key='crawl_interval_minutes'").fetchone()
        conn.close()
        if row and row[0]:
            return max(1, int(float(row[0])))
    except Exception:
        pass
    return DEFAULT_CRAWL_INTERVAL_MINUTES


def scheduled_task():
    """定时任务入口"""
    print("=" * 50)
    print("[SCHEDULED] 定时采集任务触发")
    run_crawl()
    print("=" * 50)


def start_scheduler():
    """启动调度器（后台运行，不阻塞）"""
    init_database()

    interval_minutes = get_crawl_interval()

    scheduler = BackgroundScheduler()
    scheduler.add_job(
        scheduled_task,
        trigger=IntervalTrigger(minutes=interval_minutes),
        id="security_news_crawl",
        name="安全资讯定时采集",
        replace_existing=True,
    )

    scheduler.start()
    print(f"[INFO] 调度器已启动，每 {interval_minutes} 分钟采集一次")


if __name__ == "__main__":
    start_scheduler()
