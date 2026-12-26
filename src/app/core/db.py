"""
src/app/core/db.py
----------------------------------------------------------------------
SQLAlchemy 2.0 async 引擎与会话工厂。

设计要点：
  * 单一 async engine（连接池），单例
  * async_sessionmaker 生成请求级会话
  * FastAPI 依赖 `get_db()` 给路由注入
  * 所有 ORM 模型继承同一个 `Base`，Alembic 能自动发现
"""

from __future__ import annotations

from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from .config import settings


class Base(DeclarativeBase):
    """所有 ORM 模型的基类。Alembic 通过它的子类发现表。"""


# ---- engine 单例 ----
# pool_pre_ping=True 让 SQLAlchemy 每次从池里取连接前先 ping 一下，
# 避免 MySQL 8 自动断空闲连接（wait_timeout=8h 默认）导致的"服务器已经消失"错误。
engine: AsyncEngine = create_async_engine(
    settings.database_url,
    echo=False,                # 学习期不打 SQL 日志；想调试改成 True
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
)

# ---- session 工厂 ----
# expire_on_commit=False 让 commit 之后对象还能读字段，避免在路由里 commit 完立刻访问属性报 DetachedInstanceError
SessionFactory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    FastAPI 依赖注入入口。

    用法：
        @router.post("/register")
        async def register(db: AsyncSession = Depends(get_db)):
            ...

    每个请求独立 session；请求结束自动关闭（即使抛异常也关）。
    """
    async with SessionFactory() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()
