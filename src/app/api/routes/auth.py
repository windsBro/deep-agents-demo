"""
src/app/api/routes/auth.py
----------------------------------------------------------------------
/auth 路由组：注册、登录、刷新、登出、当前用户。
挂载在 main.py 的 /auth 前缀下。
"""

from __future__ import annotations

from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.core.config import settings
from app.core.db import get_db
from app.core.security import (
    TokenError,
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.schemas.auth import (
    LoginRequest,
    MeResponse,
    RefreshRequest,
    RegisterRequest,
    TokenPair,
)
from app.services.token_blacklist import is_revoked, revoke

router = APIRouter()

DbDep = Annotated[AsyncSession, Depends(get_db)]
UserDep = Annotated[User, Depends(get_current_user)]


@router.post("/register", response_model=TokenPair, status_code=status.HTTP_201_CREATED)
async def register(body: RegisterRequest, db: DbDep) -> TokenPair:
    """注册新用户，返回 token 对（顺便登录，省一步）。"""
    # 1) 检查用户名是否已占用
    existing = (
        await db.execute(select(User).where(User.username == body.username))
    ).scalar_one_or_none()
    if existing is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, "username already taken")

    # 2) 建用户 —— 密码存哈希，不存明文
    user = User(
        username=body.username,
        email=body.email,
        password_hash=hash_password(body.password),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    # 3) 直接签发 token，省得再调一次登录
    return _issue_token_pair(user.id)


@router.post("/login", response_model=TokenPair)
async def login(body: LoginRequest, db: DbDep) -> TokenPair:
    """用 username/password 换 token。"""
    user = (
        await db.execute(select(User).where(User.username == body.username))
    ).scalar_one_or_none()

    # 统一错误："用户名或密码错误" —— 不暴露到底是哪个错了（防枚举）
    if user is None or not verify_password(body.password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid username or password")

    return _issue_token_pair(user.id)


@router.post("/refresh", response_model=TokenPair)
async def refresh(body: RefreshRequest, db: DbDep) -> TokenPair:
    """用 refresh_token 换新的 token 对。"""
    try:
        payload = decode_token(body.refresh_token, expected_type="refresh")
    except TokenError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid refresh token")

    jti = payload["jti"]

    # 检查是否已被登出拉黑
    if await is_revoked(jti):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "refresh token revoked")

    user_id = int(payload["sub"])
    user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "user no longer exists")

    # 把旧 refresh token 拉黑（一次性使用：刷新后旧的作废）
    ttl = int(timedelta(days=settings.refresh_token_expire_days).total_seconds())
    await revoke(jti, ttl)

    return _issue_token_pair(user_id)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(body: RefreshRequest) -> None:
    """把当前 refresh token 拉黑。access token 短期自然过期，不强制处理。"""
    try:
        payload = decode_token(body.refresh_token, expected_type="refresh")
    except TokenError:
        # 已经无效就当登出成功（幂等）
        return
    ttl = int(timedelta(days=settings.refresh_token_expire_days).total_seconds())
    await revoke(payload["jti"], ttl)


@router.get("/me", response_model=MeResponse)
async def me(user: UserDep) -> MeResponse:
    """返回当前登录用户。需要 Bearer access token。"""
    return MeResponse(user_id=user.id, username=user.username, email=user.email)


# ---- 内部工具 ----
def _issue_token_pair(user_id: int) -> TokenPair:
    """统一的"给用户签发一对 token"逻辑。refresh token 的 jti 这里不存（刷新时再拉黑）。"""
    access = create_access_token(user_id)
    refresh, _jti = create_refresh_token(user_id)
    return TokenPair(
        access_token=access,
        refresh_token=refresh,
        access_expires_minutes=settings.access_token_expire_minutes,
    )
