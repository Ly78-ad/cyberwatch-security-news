# 网络安全资讯聚合平台 (CyberWatch)

从多个公开安全数据源自动采集资讯，提供全文检索、来源筛选、时间范围过滤与数据统计可视化。

## 技术栈

| 层级 | 技术选型 |
|------|---------|
| 前端框架 | Vue 3 (Composition API) + Vite 5 |
| UI 组件库 | Element Plus 2.x |
| 图表库 | ECharts 5.x |
| 后端框架 | FastAPI 0.109 + Uvicorn |
| 数据库 | SQLite 3 + FTS5 全文检索引擎 |
| 数据采集 | feedparser + httpx + BeautifulSoup4 |
| 定时任务 | APScheduler 3.x |

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- npm 9+

### 一、启动后端

```bash
# 1. 进入后端目录
cd backend

# 2. 创建并激活 Python 虚拟环境
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 启动后端服务（自动初始化数据库）
python main.py
```

后端启动后监听 `http://localhost:8000`，API 文档自动生成于 `http://localhost:8000/docs`。

### 二、首次数据采集

后端启动后，手动执行一次爬虫以填充数据库：

```bash
# 在 backend 目录下，确保虚拟环境已激活
python -m src.crawler.spider
```

采集来源：FreeBuf、安全客、先知社区（共 3 个 RSS 数据源）。

后续采集由 APScheduler 自动执行（默认每 2 小时一次）。

### 三、启动前端

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 启动开发服务器
npm run dev
```

前端启动后访问 `http://localhost:5173`。

### 四、构建生产版本（可选）

```bash
cd frontend
npm run build
```

构建产物输出至 `frontend/dist/` 目录。

## 项目目录结构

```
security-news-platform/
├── frontend/                     # 前端项目
│   ├── src/
│   │   ├── api/index.js          # Axios 请求封装
│   │   ├── router/index.js       # Vue Router 路由配置
│   │   ├── views/Home.vue        # 主页面（资讯列表+搜索+统计）
│   │   ├── components/           # 可复用组件
│   │   └── utils/                # 工具函数
│   ├── index.html                # 入口 HTML
│   ├── vite.config.js            # Vite 配置（含 API 代理）
│   └── package.json
├── backend/                      # 后端项目
│   ├── main.py                   # FastAPI 应用入口
│   ├── src/
│   │   ├── models/init_db.py     # 数据库初始化（SQLite + FTS5）
│   │   ├── crawler/spider.py     # RSS 数据采集与清洗
│   │   ├── routes/api.py         # RESTful API 路由
│   │   ├── scheduler/task.py     # APScheduler 定时采集
│   │   └── services/             # 业务逻辑层
│   ├── data/security_news.db     # SQLite 数据库文件（自动生成）
│   └── requirements.txt
├── docs/                         # 项目文档
├── screenshots/                  # 功能截图
└── README.md
```

## API 接口概览

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/news` | 资讯列表（分页、搜索、筛选） |
| GET | `/api/stats` | 各来源资讯数量统计 |
| GET | `/api/health` | 健康检查 |

### GET /api/news 参数

| 参数 | 类型 | 说明 |
|------|------|------|
| `page` | int | 页码，默认 1 |
| `size` | int | 每页条数，默认 10，最大 100 |
| `keyword` | string | 全文搜索关键词（FTS5 + LIKE 双模式） |
| `source` | string | 来源筛选（FreeBuf / 安全客 / 先知社区） |
| `start_date` | string | 起始日期 (YYYY-MM-DD) |
| `end_date` | string | 结束日期 (YYYY-MM-DD) |

### 数据源

| 数据源 | 类型 | URL |
|--------|------|-----|
| FreeBuf | RSS | https://www.freebuf.com/feed |
| 安全客 | RSS | https://api.anquanke.com/data/v1/rss |
| 先知社区 | RSS | https://xz.aliyun.com/feed |

## AI 使用说明

本项目使用 Claude (Anthropic) 作为 AI 编程辅助工具，具体使用范围：

1. **后端框架搭建**：FastAPI 项目骨架、路由注册、CORS 配置由 AI 生成初始代码
2. **数据库设计**：SQLite 建表语句、FTS5 全文索引及触发器由 AI 生成
3. **爬虫模块**：RSS 采集逻辑、HTML 清洗函数由 AI 生成初版
4. **前端页面**：Vue 3 组件结构、ECharts 配置由 AI 生成初版

所有 AI 生成代码均经过人工审查与安全加固，详见 `docs/AI_CODE_REVIEW.md`。
