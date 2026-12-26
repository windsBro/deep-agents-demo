"""
alembic/env.py
----------------------------------------------------------------------
Alembic 迁移脚本的环境配置。

关键改动（相对默认模板）：
  1. 从 app.core.config.settings 读 DATABASE_URL
  2. 用 async engine 跑迁移（因为 sqlalchemy.url 是 mysql+aiomysql://）
  3. 把所有 ORM 模型的 metadata 暴露给 autogenerate

学习重点：
  * 同步 vs 异步 engine 的区别 —— Alembic 默认是同步的，但我们 app 是 async，
    所以这里要走 asyncio 路径
"""

from __future__ import annotations

import asyncio
import os
import sys
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

# ---- 把 src/ 加进 import 路径，让 alembic 能找到 app.* ----
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
SRC_ROOT = os.path.join(PROJECT_ROOT, "src")
if SRC_ROOT not in sys.path:
    sys.path.insert(0, SRC_ROOT)

# ---- 引入我们的配置和模型 metadata ----
from app.core.config import settings  # noqa: E402
from app.core.db import Base  # noqa: E402
import app.models  # noqa: E402,F401  — 触发所有模型 import，让 Base.metadata 完整

# Alembic Config 对象
config = context.config

# 把 settings 里的 URL 塞进去（覆盖 alembic.ini 里的空值）
config.set_main_option("sqlalchemy.url", settings.database_url)

# 日志配置
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# autogenerate 用的 metadata
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """离线模式：生成 SQL 但不连接数据库（用于审计）。"""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    """同步回调：在 async 连接里跑迁移。"""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """异步模式：用 async engine 跑迁移（与 app 用同一套配置）。"""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)
    await connectable.dispose()


def run_migrations_online() -> None:
    """在线模式：实际连数据库跑迁移。"""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
