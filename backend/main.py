"""
网络安全资讯聚合平台 - 后端入口
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routes.api import router as api_router
from src.routes.auth import router as auth_router
from src.models.init_db import init_database

app = FastAPI(
    title="网络安全资讯聚合平台",
    description="从多个公开数据源采集安全资讯，提供检索与展示",
    version="1.0.0",
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(api_router)
app.include_router(auth_router)


@app.on_event("startup")
async def startup_event():
    """应用启动时初始化数据库 + 启动定时采集"""
    init_database()
    # 在后台线程启动定时采集调度器
    import threading
    from src.scheduler.task import start_scheduler
    t = threading.Thread(target=start_scheduler, daemon=True)
    t.start()
    print("[INFO] 定时采集调度器已在后台启动")


@app.get("/")
async def root():
    return {"message": "Hello World - 网络安全资讯聚合平台 API"}


@app.get("/api/health")
async def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
