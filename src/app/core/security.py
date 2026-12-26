"""
src/app/core/security.py
----------------------------------------------------------------------
安全相关的两个原子能力：
  1. 密码哈希（pbkdf2_sha256，避开 bcrypt 二进制兼容坑）
  2. JWT 签发与校验（access / refresh 两种 token）

设计要点：
  * 哈希和校验只依赖 passlib + jose，不依赖数据库
  * token 里存的是 user_id + type(access/refresh)，不存敏感字段
  * refresh token 用 jti (JWT ID) 标识，登出时把 jti 拉黑
"""

from __future__ import annotations

import uuid
from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings


# ---- 密码哈希 ----
# 用 pbkdf2_sha256 而不是 bcrypt：
#   * 纯 Python 实现，跨平台一致
#   * 不会因为 passlib 与 bcrypt 后端版本不匹配在 Windows 上报错（上次项目踩过坑）
_pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def hash_password(plain: str) -> str:
    """把明文密码哈希成可存数据库的字符串。"""
    return _pwd_context.hash(plain)


def verify_password(plain: str, hashed: str) -> bool:
    """登录时校验明文密码是否匹配哈希。"""
    return _pwd_context.verify(plain, hashed)


# ---- JWT ----
class TokenError(Exception):
    """token 无效或过期时抛出。路由层捕获后返回 401。"""


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _create_token(
    subject: str,
    token_type: str,
    expires_delta: timedelta,
    extra: dict[str, Any] | None = None,
) -> tuple[str, str]:
    """
    内部统一签发函数。返回 (token_string, jti)。
    jti 用于后续把 refresh token 拉黑。
    """
    jti = uuid.uuid4().hex
    payload: dict[str, Any] = {
        "sub": subject,            # subject 通常是 user_id 的字符串
        "type": token_type,        # "access" 或 "refresh"
        "jti": jti,
        "iat": int(_now().timestamp()),
        "exp": int((_now() + expires_delta).timestamp()),
    }
    if extra:
        payload.update(extra)
    token = jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)
    return token, jti


def create_access_token(user_id: int) -> str:
    """短期 token，给 /api/* 用。"""
    token, _ = _create_token(
        subject=str(user_id),
        token_type="access",
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
    )
    return token


def create_refresh_token(user_id: int) -> tuple[str, str]:
    """
    长期 token，给 /auth/refresh 用。
    返回 (token, jti) —— jti 要存到 Redis 黑名单以便登出时拉黑。
    """
    return _create_token(
        subject=str(user_id),
        token_type="refresh",
        expires_delta=timedelta(days=settings.refresh_token_expire_days),
    )


def decode_token(token: str, expected_type: str) -> dict[str, Any]:
    """
    解码并校验 token。失败抛 TokenError。
    expected_type: "access" 或 "refresh" —— 防止把 access token 当 refresh 用（混淆攻击）。
    """
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
    except JWTError as e:
        raise TokenError(f"invalid token: {e}") from e

    if payload.get("type") != expected_type:
        raise TokenError(f"expected {expected_type} token, got {payload.get('type')}")

    if not payload.get("sub"):
        raise TokenError("token missing subject")

    return payload
