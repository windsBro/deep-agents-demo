"""
src/app/core/redis_client.py
----------------------------------------------------------------------
Redis 客户端 + 启动期探测。

设计要点（来自 spec NF6 + 经验教训）：
  * 启动时由 main.py 的 lifespan 调用 `probe_redis()`，只探测一次
  * 探测结果写到 settings.redis_available
  * 业务代码只判断 settings.redis_available，不再 try/except
  * Redis 不可用时，限流走内存、refresh 黑名单走内存 set()
"""

from __future__ import annotations

import logging
from typing import Optional

import redis.asyncio as aioredis

from .config import settings

logger = logging.getLogger(__name__)

# 模块级单例 client。即便 Redis 不可用也保留 client 对象本身，
# 因为 redis-py 的连接是惰性的，构造不抛异常；只有真正用的时候才连。
_redis: Optional[aioredis.Redis] = None


def get_redis() -> aioredis.Redis:
    """返回 redis 客户端单例。即便 redis_available=False 也能拿到对象，
    但调用方应先判断 settings.redis_available 决定是否走降级路径。"""
    global _redis
    if _redis is None:
        _redis = aioredis.from_url(
            settings.redis_url,
            encoding="utf-8",
            decode_responses=True,   # 自动把 bytes 解码为 str
        )
    return _redis


async def probe_redis() -> bool:
    """
    应用启动时调用一次。

    为什么要在 lifespan 里显式 PING 一次：
      redis-py 的 client 构造时不连接，连接发生在首次命令调用时。
      所以 try/except 包构造函数无法判断"是否真的可用"。
      必须主动发一条 PING 拿到结果，再把布尔值固化到 settings。
    """
    try:
        client = get_redis()
        pong = await client.ping()
        settings.redis_available = bool(pong)
        logger.info("Redis: connected @ %s", settings.redis_url)
    except Exception as e:  # noqa: BLE001 — 启动期要兜住所有连接类异常
        settings.redis_available = False
        logger.warning(
            "Redis: unavailable (%s). 限流/refresh 黑名单将走内存降级路径。",
            type(e).__name__,
        )
    return settings.redis_available


async def close_redis() -> None:
    """应用关闭时调用，释放连接池。"""
    global _redis
    if _redis is not None:
        await _redis.aclose()
        _redis = None
