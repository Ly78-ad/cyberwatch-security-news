"""
F3 - 用户认证路由
JWT 注册/登录 + 个人订阅管理 + 收藏 + 阅读历史
"""
import hashlib
import secrets
import time
import sqlite3
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

from src.models.init_db import get_connection

router = APIRouter(prefix="/api/user", tags=["用户接口"])

# 简易 JWT 实现（生产环境应使用 python-jose）
JWT_SECRET = "cyberwatch-secret-key-change-in-production"
security = HTTPBearer(auto_error=False)


def hash_password(password: str, salt: str = "") -> str:
    """密码哈希"""
    if not salt:
        salt = secrets.token_hex(16)
    h = hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
    return f"{salt}${h}"


def verify_password(password: str, stored: str) -> bool:
    """验证密码"""
    parts = stored.split("$", 1)
    if len(parts) != 2:
        return False
    salt, h = parts
    return hash_password(password, salt) == stored


def make_token(user_id: int, username: str, role: str = "user") -> str:
    """生成简易 JWT token"""
    import json, base64
    header = base64.urlsafe_b64encode(json.dumps({"alg": "HS256", "typ": "JWT"}).encode()).rstrip(b"=").decode()
    payload_data = {"user_id": user_id, "username": username, "role": role, "exp": int(time.time()) + 86400}
    payload = base64.urlsafe_b64encode(json.dumps(payload_data).encode()).rstrip(b"=").decode()
    import hmac
    sig = hmac.new(JWT_SECRET.encode(), f"{header}.{payload}".encode(), hashlib.sha256).hexdigest()[:32]
    return f"{header}.{payload}.{sig}"


def decode_token(token: str) -> Optional[dict]:
    """解析简易 JWT token"""
    try:
        import json, base64, hmac
        parts = token.split(".")
        if len(parts) != 3:
            return None
        header, payload, sig = parts
        expected = hmac.new(JWT_SECRET.encode(), f"{header}.{payload}".encode(), hashlib.sha256).hexdigest()[:32]
        if sig != expected:
            return None
        padding = 4 - len(payload) % 4
        if padding != 4:
            payload += "=" * padding
        data = json.loads(base64.urlsafe_b64decode(payload))
        if data.get("exp", 0) < time.time():
            return None
        return data
    except Exception:
        return None


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Optional[dict]:
    """从 token 获取当前用户"""
    if not credentials:
        return None
    return decode_token(credentials.credentials)


def require_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """要求登录"""
    if not credentials:
        raise HTTPException(status_code=401, detail="未登录")
    user = decode_token(credentials.credentials)
    if not user:
        raise HTTPException(status_code=401, detail="Token 无效或已过期")
    return user


def require_admin(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """要求管理员权限"""
    if not credentials:
        raise HTTPException(status_code=401, detail="未登录")
    user = decode_token(credentials.credentials)
    if not user:
        raise HTTPException(status_code=401, detail="Token 无效或已过期")
    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="需要管理员权限")
    return user


# ── 请求模型 ──
class RegisterReq(BaseModel):
    username: str
    password: str
    email: Optional[str] = None

class LoginReq(BaseModel):
    username: str
    password: str

class SubscriptionReq(BaseModel):
    keyword: str
    webhook_url: Optional[str] = None
    email: Optional[str] = None

# ── 注册 ──
@router.post("/register")
async def register(req: RegisterReq):
    if len(req.username) < 2 or len(req.password) < 4:
        raise HTTPException(400, "用户名至少2字符，密码至少4字符")
    pw_hash = hash_password(req.password)
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)",
            (req.username, pw_hash, req.email),
        )
        conn.commit()
        row = conn.execute("SELECT id FROM users WHERE username = ?", (req.username,)).fetchone()
        user_id = row[0]
        token = make_token(user_id, req.username, "user")
        return {"code": 200, "message": "注册成功", "data": {"token": token, "user_id": user_id, "username": req.username, "role": "user"}}
    except sqlite3.IntegrityError:
        raise HTTPException(400, "用户名已存在")
    finally:
        conn.close()

# ── 登录 ──
@router.post("/login")
async def login(req: LoginReq):
    conn = get_connection()
    row = conn.execute("SELECT id, username, password_hash, role FROM users WHERE username = ?", (req.username,)).fetchone()
    conn.close()
    if not row or not verify_password(req.password, row[2]):
        raise HTTPException(401, "用户名或密码错误")
    role = row[3] if len(row) > 3 else "user"
    token = make_token(row[0], row[1], role)
    return {"code": 200, "message": "登录成功", "data": {"token": token, "user_id": row[0], "username": row[1], "role": role}}

# ── 订阅管理 ──
@router.get("/subscriptions")
async def list_subscriptions(user: dict = Depends(require_user)):
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, keyword, webhook_url, email, is_active, created_at FROM subscriptions WHERE user_id = ?",
        (user["user_id"],),
    ).fetchall()
    conn.close()
    data = [{"id": r[0], "keyword": r[1], "webhook_url": r[2], "email": r[3], "is_active": bool(r[4]), "created_at": r[5]} for r in rows]
    return {"code": 200, "data": data}

@router.post("/subscriptions")
async def add_subscription(req: SubscriptionReq, user: dict = Depends(require_user)):
    conn = get_connection()
    conn.execute(
        "INSERT INTO subscriptions (user_id, keyword, webhook_url, email) VALUES (?, ?, ?, ?)",
        (user["user_id"], req.keyword, req.webhook_url, req.email),
    )
    conn.commit()
    conn.close()
    return {"code": 200, "message": "订阅添加成功"}

@router.delete("/subscriptions/{sub_id}")
async def delete_subscription(sub_id: int, user: dict = Depends(require_user)):
    conn = get_connection()
    conn.execute("DELETE FROM subscriptions WHERE id = ? AND user_id = ?", (sub_id, user["user_id"]))
    conn.commit()
    conn.close()
    return {"code": 200, "message": "订阅已删除"}

# ── 收藏 ──
@router.get("/bookmarks")
async def list_bookmarks(user: dict = Depends(require_user)):
    conn = get_connection()
    rows = conn.execute("""
        SELECT b.id, b.news_id, b.created_at, n.title, n.source, n.summary, n.url, n.publish_time
        FROM bookmarks b JOIN news n ON n.id = b.news_id
        WHERE b.user_id = ? ORDER BY b.created_at DESC
    """, (user["user_id"],)).fetchall()
    conn.close()
    data = [{"id": r[0], "news_id": r[1], "created_at": r[2], "title": r[3], "source": r[4], "summary": r[5], "url": r[6], "publish_time": r[7]} for r in rows]
    return {"code": 200, "data": data}

@router.post("/bookmarks/{news_id}")
async def add_bookmark(news_id: int, user: dict = Depends(require_user)):
    conn = get_connection()
    try:
        conn.execute("INSERT INTO bookmarks (user_id, news_id) VALUES (?, ?)", (user["user_id"], news_id))
        conn.commit()
        return {"code": 200, "message": "收藏成功"}
    except sqlite3.IntegrityError:
        return {"code": 200, "message": "已收藏"}
    finally:
        conn.close()

@router.delete("/bookmarks/{news_id}")
async def remove_bookmark(news_id: int, user: dict = Depends(require_user)):
    conn = get_connection()
    conn.execute("DELETE FROM bookmarks WHERE user_id = ? AND news_id = ?", (user["user_id"], news_id))
    conn.commit()
    conn.close()
    return {"code": 200, "message": "已取消收藏"}

# ── 阅读历史 ──
@router.get("/history")
async def list_history(user: dict = Depends(require_user), limit: int = Query(50, ge=1, le=200)):
    conn = get_connection()
    rows = conn.execute("""
        SELECT h.news_id, h.read_at, n.title, n.source, n.summary, n.url
        FROM reading_history h JOIN news n ON n.id = h.news_id
        WHERE h.user_id = ? ORDER BY h.read_at DESC LIMIT ?
    """, (user["user_id"], limit)).fetchall()
    conn.close()
    data = [{"news_id": r[0], "read_at": r[1], "title": r[2], "source": r[3], "summary": r[4], "url": r[5]} for r in rows]
    return {"code": 200, "data": data}

@router.post("/history/{news_id}")
async def add_history(news_id: int, user: dict = Depends(require_user)):
    conn = get_connection()
    conn.execute("INSERT INTO reading_history (user_id, news_id) VALUES (?, ?)", (user["user_id"], news_id))
    conn.commit()
    conn.close()
    return {"code": 200, "message": "已记录"}
