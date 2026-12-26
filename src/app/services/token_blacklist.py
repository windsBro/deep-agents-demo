"""
src/app/services/token_blacklist.py
----------------------------------------------------------------------
refresh-token 黑名单。登出时把 refresh token 的 jti 拉黑。

设计要点（来自 spec NF6 + Redis 软降级经验）：
  * 业务代码只调用 `is_revoked(jti)` / `revoke(jti, ttl)`
  * 内部根据 settings.redis_available 自动选 Redis 或内存 set()
  * 内存 set() 用 dict[jti -> expire_at] 实现，避免长期累积
"""

from __future__ import annotations

import time
from typing import Dict

from app.core.config import settings
from app.core.redis_client import get_redis


# 内存兜底：jti -> 过期时间戳（秒）
_memory_blacklist: Dict[str, float] = {}

# Redis key 前缀
_KEY_PREFIX = "auth:revoked:"


def _purge_memory_expired() -> None:
    """定期清掉内存里已经过期的条目，避免 dict 越长越大。"""
    now = time.time()
    expired = [jti for jti, exp in _memory_blacklist.items() if exp <= now]
    for jti in expired:
        _memory_blacklist.pop(jti, None)


async def revoke(jti: str, ttl_seconds: int) -> None:
    """
    把 refresh token 的 jti 拉黑 ttl_seconds 秒（一般 = refresh token 的剩余有效期）。
    """
    if settings.redis_available:
        # Redis 路径：SET key value EX ttl —— 到期自动删除
        await get_redis().setex(f"{_KEY_PREFIX}{jti}", ttl_seconds, "1")
    else:
        # 内存路径：记录过期时间戳
        _purge_memory_expired()
        _memory_blacklist[jti] = time.time() + ttl_seconds


async def is_revoked(jti: str) -> bool:
    """判断 jti 是否已被拉黑。"""
    if settings.redis_available:
        return bool(await get_redis().exists(f"{_KEY_PREFIX}{jti}"))
    _purge_memory_expired()
    return jti in _memory_blacklist
