"""
src/app/main.py
----------------------------------------------------------------------
FastAPI 应用入口。

启动顺序（lifespan）：
  1. 创建 FastAPI 实例
  2. 探测 Redis（失败则降级，不阻塞启动）
  3. 挂载 auth / agents 路由
  4. 挂载 Swagger UI（默认 /docs）

启动命令（单入口契约 NF4）：
  uv run uvicorn app.main:app --reload
"""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.redis_client import close_redis, probe_redis

# 路由模块
try:
    from app.api.routes import auth as auth_routes
except ImportError:
    auth_routes = None  # type: ignore[assignment]

# Agent demo 路由聚合：/api/agents/00/chat, /api/agents/01/chat, ...
# 每个 demo 目录自带 router.py，这里统一挂到 /api/agents/ 下
agents_router = None  # type: ignore[assignment]
try:
    from fastapi import APIRouter
    from demos import _shared  # noqa: F401  触发共享模块
    from demos.demos_router import build_agents_router
    agents_router = build_agents_router()
except ImportError:
    agents_router = None  # type: ignore[assignment]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    lifespan = 启动 + 关闭钩子。

    把 Redis 探测放在这里而不是模块顶层，是为了：
      * 避免 import 阶段就连数据库（违反"惰性初始化"经验）
      * 让 `uvicorn app.main:app` 在 Redis 没起时也能启动，
        只是日志打 WARN，主流程（auth）照常可用
    """
    logger.info("Starting %s (env=%s)", settings.app_name, settings.app_env)

    # 1) 探测 Redis — 失败只降级，不阻塞
    await probe_redis()

    # 2) 路由挂载（在 lifespan 外面也行，但放这里方便看启动顺序）
    yield

    # 3) 关闭钩子
    await close_redis()
    logger.info("Shutdown complete.")


def create_app() -> FastAPI:
    """应用工厂。分离"实例化"和"路由挂载"，方便测试和扩展。"""
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        lifespan=lifespan,
    )

    # 健康检查（最简单的）
    @app.get("/health", tags=["meta"])
    async def health() -> dict:
        return {
            "status": "ok",
            "app": settings.app_name,
            "redis": "connected" if settings.redis_available else "degraded",
        }

    # 挂载 auth 路由（Task 4 实现）
    if auth_routes is not None:
        app.include_router(auth_routes.router, prefix="/auth", tags=["auth"])

    # 挂载 agents 路由（Task 6 实现，内部再按 demo 子路径分发）
    if agents_router is not None:
        app.include_router(agents_router, prefix="/api/agents", tags=["agents"])

    return app


# 单入口契约：uvicorn 加载的就是这个 `app` 对象
app = create_app()
