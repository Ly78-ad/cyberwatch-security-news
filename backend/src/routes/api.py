"""
资讯聚合平台 RESTful API 路由
防注入 + FTS5/LIKE 双模式搜索 + 高亮 + CVE + 标签 + 统计 + 管理员功能
"""
import re
import sqlite3
from fastapi import APIRouter, Query, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from src.models.init_db import get_connection, DB_PATH
from src.services.cve_parser import get_cves_for_news, extract_cve_ids, get_cve_info
from src.services.auto_tagger import get_tags_for_news, get_all_tags_with_count, tag_all_untagged
from src.routes.auth import require_admin

router = APIRouter(prefix="/api", tags=["资讯接口"])


def _log_action(admin_user: str, action: str, detail: str = ""):
    """记录管理员操作日志"""
    conn = get_connection()
    conn.execute(
        "INSERT INTO admin_logs (admin_user, action, detail) VALUES (?, ?, ?)",
        (admin_user, action, detail),
    )
    conn.commit()
    conn.close()


class RoleUpdateReq(BaseModel):
    role: str

class RssSourceReq(BaseModel):
    name: str
    url: str
    is_active: int = 1

class ConfigUpdateReq(BaseModel):
    configs: dict


def _highlight_text(text: str, keyword: str) -> str:
    """在文本中高亮关键词，用 <mark>...</mark> 包裹"""
    if not text or not keyword:
        return text
    escaped = re.escape(keyword)
    return re.sub(escaped, f"<mark>{keyword}</mark>", text, flags=re.IGNORECASE)


def _build_fts_query(keyword: str) -> tuple[str, list]:
    safe_keyword = keyword.replace('"', '""')
    fts_sql = """
        SELECT n.id, n.title, n.source, n.summary, n.url, n.publish_time, n.crawl_time
        FROM news_fts JOIN news n ON n.id = news_fts.rowid
        WHERE news_fts MATCH ?
    """
    return fts_sql, [f'"{safe_keyword}"']


def _build_like_query(keyword: str) -> tuple[str, list]:
    like_sql = """
        SELECT id, title, source, summary, url, publish_time, crawl_time
        FROM news WHERE (title LIKE ? OR summary LIKE ?)
    """
    pattern = f"%{keyword}%"
    return like_sql, [pattern, pattern]


@router.get("/news")
async def get_news(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    keyword: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    exclude_source: Optional[str] = Query(None, description="排除指定来源"),
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    tag: Optional[str] = Query(None, description="标签筛选"),
):
    """资讯列表与全文搜索"""
    if not DB_PATH.exists():
        raise HTTPException(500, "数据库未初始化")

    conn = get_connection()
    try:
        params: list = []

        if keyword:
            fts_sql, fts_params = _build_fts_query(keyword)
            fts_where, extra = "", []
            if source:
                fts_where += " AND n.source = ?"
                extra.append(source)
            if exclude_source:
                fts_where += " AND n.source != ?"
                extra.append(exclude_source)
            if start_date:
                fts_where += " AND n.publish_time >= ?"
                extra.append(start_date)
            if end_date:
                fts_where += " AND n.publish_time <= ?"
                extra.append(end_date)

            full_sql = fts_sql + fts_where
            all_params = fts_params + extra
            count = conn.execute(f"SELECT COUNT(*) FROM ({full_sql})", all_params).fetchone()[0]

            if count > 0:
                base_sql, params = full_sql, all_params
            else:
                like_sql, like_params = _build_like_query(keyword)
                like_where = ""
                if source:
                    like_where += " AND source = ?"
                    like_params.append(source)
                if exclude_source:
                    like_where += " AND source != ?"
                    like_params.append(exclude_source)
                if start_date:
                    like_where += " AND publish_time >= ?"
                    like_params.append(start_date)
                if end_date:
                    like_where += " AND publish_time <= ?"
                    like_params.append(end_date)
                base_sql, params = like_sql + like_where, like_params
        else:
            base_sql = "SELECT id, title, source, summary, url, publish_time, crawl_time FROM news WHERE 1=1"
            if source:
                base_sql += " AND source = ?"
                params.append(source)
            if exclude_source:
                base_sql += " AND source != ?"
                params.append(exclude_source)
            if start_date:
                base_sql += " AND publish_time >= ?"
                params.append(start_date)
            if end_date:
                base_sql += " AND publish_time <= ?"
                params.append(end_date)

        # 标签筛选
        if tag:
            base_sql = f"""
                SELECT n.id, n.title, n.source, n.summary, n.url, n.publish_time, n.crawl_time
                FROM ({base_sql}) n
                JOIN news_tags t ON t.news_id = n.id AND t.tag = ?
            """
            params.append(tag)

        total = conn.execute(f"SELECT COUNT(*) FROM ({base_sql})", params).fetchone()[0]
        offset = (page - 1) * size
        rows = conn.execute(f"{base_sql} ORDER BY publish_time DESC LIMIT ? OFFSET ?", params + [size, offset]).fetchall()

        news_list = []
        # 批量获取标签和 CVE（避免 N+1 查询）
        news_ids = [row[0] for row in rows]
        tags_map = {}
        cves_map = {}
        if news_ids:
            placeholders = ",".join(["?"] * len(news_ids))
            tag_rows = conn.execute(
                f"SELECT news_id, tag FROM news_tags WHERE news_id IN ({placeholders})",
                news_ids
            ).fetchall()
            for tr in tag_rows:
                tags_map.setdefault(tr[0], []).append(tr[1])
            cve_rows = conn.execute(
                f"SELECT nc.news_id, nc.cve_id FROM news_cve nc WHERE nc.news_id IN ({placeholders})",
                news_ids
            ).fetchall()
            for cr in cve_rows:
                cves_map.setdefault(cr[0], []).append({"cve_id": cr[1]})

        for row in rows:
            title, summary = row[1], row[3] or ""
            if keyword:
                title = _highlight_text(title, keyword)
                summary = _highlight_text(summary, keyword)
            news_list.append({
                "id": row[0], "title": title, "source": row[2], "summary": summary,
                "url": row[4], "publish_time": row[5], "crawl_time": row[6],
                "tags": tags_map.get(row[0], []), "cves": cves_map.get(row[0], []),
            })

        return {"code": 200, "data": {"total": total, "page": page, "size": size, "pages": (total + size - 1) // size if total > 0 else 0, "list": news_list}}
    except sqlite3.OperationalError as e:
        raise HTTPException(400, f"查询错误: {e}")
    finally:
        conn.close()


@router.get("/news/{news_id}")
async def get_news_detail(news_id: int):
    """资讯详情"""
    conn = get_connection()
    row = conn.execute("SELECT * FROM news WHERE id = ?", (news_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(404, "资讯不存在")
    tags = get_tags_for_news(news_id)
    cves = get_cves_for_news(news_id)
    return {
        "code": 200,
        "data": {
            "id": row[0], "title": row[1], "source": row[2], "summary": row[3],
            "content": row[4], "url": row[5], "publish_time": row[6], "crawl_time": row[7],
            "tags": tags, "cves": cves,
        },
    }


@router.get("/tags")
async def get_tags():
    """获取所有标签及数量"""
    tags = get_all_tags_with_count()
    return {"code": 200, "data": tags}


@router.get("/cve/{cve_id}")
async def get_cve_detail(cve_id: str):
    """获取 CVE 详情"""
    info = get_cve_info(cve_id.upper())
    if not info:
        raise HTTPException(404, "CVE 未找到")
    return {"code": 200, "data": info}


@router.get("/stats")
async def get_stats():
    """统计面板：各来源数量 + 标签分布 + 每日趋势"""
    conn = get_connection()
    try:
        # 来源统计
        rows = conn.execute("SELECT source, COUNT(*) AS count FROM news GROUP BY source ORDER BY count DESC").fetchall()
        sources = [{"source": r[0], "count": r[1]} for r in rows]
        total = sum(s["count"] for s in sources)

        # 标签统计
        tags = get_all_tags_with_count()

        # 每日趋势（近 14 天）
        trend_rows = conn.execute("""
            SELECT DATE(publish_time) as day, COUNT(*) as count
            FROM news WHERE publish_time >= DATE('now', '-14 days')
            GROUP BY DATE(publish_time) ORDER BY day
        """).fetchall()
        trend = [{"date": r[0], "count": r[1]} for r in trend_rows]

        return {"code": 200, "data": {"total": total, "sources": sources, "tags": tags, "trend": trend}}
    except Exception as e:
        raise HTTPException(500, str(e))
    finally:
        conn.close()


@router.post("/admin/tag-all")
async def admin_tag_all(user: dict = Depends(require_admin)):
    """手动触发全量打标签"""
    count = tag_all_untagged()
    _log_action(user["username"], "自动打标签", f"处理 {count} 条")
    return {"code": 200, "message": f"已为 {count} 条资讯打标签"}


@router.post("/admin/scan-cve")
async def admin_scan_cve(user: dict = Depends(require_admin)):
    """手动触发 CVE 扫描"""
    from src.services.cve_parser import scan_news_for_cves
    count = scan_news_for_cves()
    _log_action(user["username"], "CVE扫描", f"关联 {count} 条")
    return {"code": 200, "message": f"CVE 扫描完成，关联 {count} 条"}


@router.post("/admin/crawl")
async def admin_crawl(user: dict = Depends(require_admin), source: Optional[str] = Query(None)):
    """手动触发一次数据采集（后台执行，可指定来源）"""
    import asyncio
    from src.crawler.spider import run_crawl, fetch_feed, save_to_db, RSS_SOURCES
    _log_action(user["username"], "手动采集", f"触发采集{(' - ' + source) if source else ''}")
    def do_crawl():
        if source:
            src = next((s for s in RSS_SOURCES if s["name"] == source), None)
            if src:
                items = fetch_feed(src)
                save_to_db(items)
        else:
            run_crawl()
    asyncio.get_event_loop().run_in_executor(None, do_crawl)
    return {"code": 200, "message": f"采集{source or ''}已启动"}


# ── 用户管理 ──

@router.get("/admin/users")
async def admin_list_users(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    user: dict = Depends(require_admin),
):
    """分页查询所有用户"""
    conn = get_connection()
    try:
        total = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        offset = (page - 1) * size
        rows = conn.execute(
            "SELECT id, username, email, role, created_at FROM users ORDER BY id LIMIT ? OFFSET ?",
            (size, offset),
        ).fetchall()
        users = [
            {"id": r[0], "username": r[1], "email": r[2], "role": r[3], "created_at": r[4]}
            for r in rows
        ]
        return {"code": 200, "data": {"total": total, "page": page, "size": size, "list": users}}
    finally:
        conn.close()


@router.put("/admin/users/{user_id}/role")
async def admin_update_role(user_id: int, req: RoleUpdateReq, user: dict = Depends(require_admin)):
    """修改用户角色"""
    if req.role not in ("user", "admin"):
        raise HTTPException(400, "角色只能是 user 或 admin")
    if user_id == user.get("user_id"):
        raise HTTPException(400, "不能修改自己的角色")
    conn = get_connection()
    row = conn.execute("SELECT username FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "用户不存在")
    conn.execute("UPDATE users SET role = ? WHERE id = ?", (req.role, user_id))
    conn.commit()
    conn.close()
    _log_action(user["username"], "修改角色", f"用户 {row[0]} -> {req.role}")
    return {"code": 200, "message": "角色已更新"}


@router.delete("/admin/users/{user_id}")
async def admin_delete_user(user_id: int, user: dict = Depends(require_admin)):
    """删除用户"""
    if user_id == user.get("user_id"):
        raise HTTPException(400, "不能删除自己")
    conn = get_connection()
    row = conn.execute("SELECT username FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "用户不存在")
    conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    _log_action(user["username"], "删除用户", f"用户 {row[0]}")
    return {"code": 200, "message": "用户已删除"}


@router.post("/admin/users/{user_id}/reset-password")
async def admin_reset_password(user_id: int, user: dict = Depends(require_admin)):
    """重置用户密码为 123456"""
    import hashlib, secrets
    conn = get_connection()
    row = conn.execute("SELECT username FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "用户不存在")
    salt = secrets.token_hex(16)
    pw_hash = f"{salt}${hashlib.sha256(f'{salt}123456'.encode()).hexdigest()}"
    conn.execute("UPDATE users SET password_hash = ? WHERE id = ?", (pw_hash, user_id))
    conn.commit()
    conn.close()
    _log_action(user["username"], "重置密码", f"用户 {row[0]}")
    return {"code": 200, "message": f"密码已重置为 123456"}


# ── 资讯管理 ──

@router.get("/admin/news")
async def admin_list_news(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    user: dict = Depends(require_admin),
):
    """分页查询资讯（管理员）"""
    conn = get_connection()
    try:
        base_sql = "SELECT id, title, source, url, publish_time, crawl_time FROM news WHERE 1=1"
        params = []
        if keyword:
            base_sql += " AND (title LIKE ? OR summary LIKE ?)"
            params += [f"%{keyword}%", f"%{keyword}%"]
        if source:
            base_sql += " AND source = ?"
            params.append(source)
        total = conn.execute(f"SELECT COUNT(*) FROM ({base_sql})", params).fetchone()[0]
        offset = (page - 1) * size
        rows = conn.execute(
            f"{base_sql} ORDER BY crawl_time DESC LIMIT ? OFFSET ?",
            params + [size, offset],
        ).fetchall()
        news_list = [
            {"id": r[0], "title": r[1], "source": r[2], "url": r[3], "publish_time": r[4], "crawl_time": r[5]}
            for r in rows
        ]
        return {"code": 200, "data": {"total": total, "page": page, "size": size, "list": news_list}}
    finally:
        conn.close()


@router.delete("/admin/news/{news_id}")
async def admin_delete_news(news_id: int, user: dict = Depends(require_admin)):
    """删除资讯"""
    conn = get_connection()
    row = conn.execute("SELECT title FROM news WHERE id = ?", (news_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "资讯不存在")
    conn.execute("DELETE FROM news WHERE id = ?", (news_id,))
    conn.commit()
    conn.close()
    _log_action(user["username"], "删除资讯", f"#{news_id} {row[0][:30]}")
    return {"code": 200, "message": "资讯已删除"}


# ── RSS 源管理 ──

@router.get("/admin/rss-sources")
async def admin_list_rss(user: dict = Depends(require_admin)):
    """获取 RSS 源列表"""
    conn = get_connection()
    rows = conn.execute("SELECT id, name, url, is_active, created_at FROM rss_sources ORDER BY id").fetchall()
    conn.close()
    data = [{"id": r[0], "name": r[1], "url": r[2], "is_active": bool(r[3]), "created_at": r[4]} for r in rows]
    return {"code": 200, "data": data}


@router.post("/admin/rss-sources")
async def admin_add_rss(req: RssSourceReq, user: dict = Depends(require_admin)):
    """添加 RSS 源"""
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO rss_sources (name, url, is_active) VALUES (?, ?, ?)",
            (req.name, req.url, req.is_active),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(400, "该 URL 已存在")
    conn.close()
    _log_action(user["username"], "添加RSS源", f"{req.name} -> {req.url}")
    return {"code": 200, "message": "RSS 源已添加"}


@router.put("/admin/rss-sources/{source_id}")
async def admin_update_rss(source_id: int, req: RssSourceReq, user: dict = Depends(require_admin)):
    """编辑 RSS 源"""
    conn = get_connection()
    try:
        conn.execute(
            "UPDATE rss_sources SET name=?, url=?, is_active=? WHERE id=?",
            (req.name, req.url, req.is_active, source_id),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(400, "该 URL 已存在")
    conn.close()
    _log_action(user["username"], "编辑RSS源", f"#{source_id} {req.name}")
    return {"code": 200, "message": "RSS 源已更新"}


@router.delete("/admin/rss-sources/{source_id}")
async def admin_delete_rss(source_id: int, user: dict = Depends(require_admin)):
    """删除 RSS 源"""
    conn = get_connection()
    row = conn.execute("SELECT name FROM rss_sources WHERE id = ?", (source_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "RSS 源不存在")
    conn.execute("DELETE FROM rss_sources WHERE id = ?", (source_id,))
    conn.commit()
    conn.close()
    _log_action(user["username"], "删除RSS源", f"#{source_id} {row[0]}")
    return {"code": 200, "message": "RSS 源已删除"}


# ── 热门资讯 ──

@router.get("/admin/hot-news")
async def admin_hot_news(user: dict = Depends(require_admin)):
    """热门资讯 Top10（按收藏数排序）"""
    conn = get_connection()
    rows = conn.execute("""
        SELECT n.id, n.title, n.source, COUNT(b.id) as bookmark_count
        FROM news n LEFT JOIN bookmarks b ON b.news_id = n.id
        GROUP BY n.id ORDER BY bookmark_count DESC LIMIT 10
    """).fetchall()
    conn.close()
    data = [{"id": r[0], "title": r[1], "source": r[2], "bookmark_count": r[3]} for r in rows]
    return {"code": 200, "data": data}


# ── 操作日志 ──

@router.get("/admin/logs")
async def admin_list_logs(
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    user: dict = Depends(require_admin),
):
    """查询操作日志"""
    conn = get_connection()
    try:
        total = conn.execute("SELECT COUNT(*) FROM admin_logs").fetchone()[0]
        offset = (page - 1) * size
        rows = conn.execute(
            "SELECT id, admin_user, action, detail, created_at FROM admin_logs ORDER BY id DESC LIMIT ? OFFSET ?",
            (size, offset),
        ).fetchall()
        logs = [
            {"id": r[0], "admin_user": r[1], "action": r[2], "detail": r[3], "created_at": r[4]}
            for r in rows
        ]
        return {"code": 200, "data": {"total": total, "page": page, "size": size, "list": logs}}
    finally:
        conn.close()


# ── 系统配置 ──

@router.get("/admin/config")
async def admin_get_config(user: dict = Depends(require_admin)):
    """获取系统配置"""
    conn = get_connection()
    rows = conn.execute("SELECT key, value FROM system_config").fetchall()
    conn.close()
    data = {r[0]: r[1] for r in rows}
    return {"code": 200, "data": data}


@router.put("/admin/config")
async def admin_update_config(req: ConfigUpdateReq, user: dict = Depends(require_admin)):
    """更新系统配置"""
    conn = get_connection()
    for key, value in req.configs.items():
        conn.execute(
            "INSERT INTO system_config (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value=?, updated_at=datetime('now','localtime')",
            (key, str(value), str(value)),
        )
    conn.commit()
    conn.close()
    _log_action(user["username"], "更新配置", str(list(req.configs.keys())))
    return {"code": 200, "message": "配置已更新"}


@router.post("/admin/test-email")
async def admin_test_email(user: dict = Depends(require_admin)):
    """测试邮件配置"""
    from src.services.email_sender import send_email, get_email_config
    config = get_email_config()
    if not config:
        return {"code": 400, "message": "邮件未配置，请先填写 SMTP 配置"}

    # 获取管理员邮箱
    conn = get_connection()
    admin_user = conn.execute("SELECT email FROM users WHERE username = ?", (user["username"],)).fetchone()
    conn.close()

    if not admin_user or not admin_user[0]:
        return {"code": 400, "message": "管理员账号未设置邮箱，请先在用户信息中设置邮箱"}

    test_subject = "CyberWatch 邮件配置测试"
    test_body = "这是一封测试邮件，如果您收到此邮件，说明邮件配置成功！"

    if send_email(admin_user[0], test_subject, test_body):
        return {"code": 200, "message": "测试邮件已发送"}
    else:
        return {"code": 500, "message": "邮件发送失败，请检查配置"}


# ── 日报接口 ──

@router.get("/daily")
async def get_daily_latest():
    """获取最新一期日报（今天或最近有数据的一天）"""
    conn = get_connection()
    try:
        row = conn.execute("""
            SELECT DATE(publish_time) as day FROM news
            WHERE publish_time IS NOT NULL
            GROUP BY DATE(publish_time) ORDER BY day DESC LIMIT 1
        """).fetchone()
        if not row:
            return {"code": 200, "data": {"date": None, "sections": []}}
        date = row[0]
        return _build_daily(conn, date)
    finally:
        conn.close()


def _build_daily(conn, date: str):
    """构建某一天的日报数据"""
    rows = conn.execute("""
        SELECT id, title, source, summary, url, publish_time
        FROM news WHERE DATE(publish_time) = ?
        ORDER BY publish_time DESC
    """, (date,)).fetchall()
    if not rows:
        return {"code": 200, "data": {"date": date, "total": 0, "sections": []}}

    # 按标签分组
    sections_map = {}
    for row in rows:
        tags = get_tags_for_news(row[0])
        primary_tag = tags[0] if tags else "其他"
        if primary_tag in ("positive", "negative", "neutral"):
            primary_tag = "其他"
        if primary_tag not in sections_map:
            sections_map[primary_tag] = []
        sections_map[primary_tag].append({
            "id": row[0], "title": row[1], "source": row[2],
            "summary": row[3], "url": row[4], "publish_time": row[5], "tags": tags,
        })

    # 按数量排序
    sections = [{"tag": k, "count": len(v), "items": v} for k, v in sections_map.items()]
    sections.sort(key=lambda s: s["count"], reverse=True)

    return {"code": 200, "data": {"date": date, "total": len(rows), "sections": sections}}


@router.get("/daily/archive/list")
async def get_daily_archive():
    """获取日报归档列表（最近60天有哪些天有数据，附带每日头条标题）"""
    conn = get_connection()
    try:
        rows = conn.execute("""
            SELECT DATE(publish_time) as day, COUNT(*) as count
            FROM news WHERE publish_time IS NOT NULL
              AND publish_time >= DATE('now', '-60 days')
            GROUP BY DATE(publish_time) ORDER BY day DESC
        """).fetchall()

        # 按月分组，同时获取每天的头条标题
        months = {}
        for row in rows:
            day = row[0]
            ym = day[:7]
            # 取当天第一条标题
            top = conn.execute(
                "SELECT title FROM news WHERE DATE(publish_time) = ? ORDER BY publish_time DESC LIMIT 1",
                (day,),
            ).fetchone()
            top_title = top[0] if top else ""
            if ym not in months:
                months[ym] = []
            months[ym].append({"date": day, "count": row[1], "topTitle": top_title})

        archive = [{"month": k, "days": v} for k, v in months.items()]
        return {"code": 200, "data": archive}
    finally:
        conn.close()


@router.get("/daily/{date}")
async def get_daily_by_date(date: str):
    """获取指定日期的日报"""
    conn = get_connection()
    try:
        return _build_daily(conn, date)
    finally:
        conn.close()
