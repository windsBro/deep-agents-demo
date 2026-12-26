"""
src/app/api/deps.py
----------------------------------------------------------------------
FastAPI 可复用依赖。核心是 get_current_user：
  从 Authorization: Bearer <access_token> 解出当前用户。
"""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_db
from app.core.security import TokenError, decode_token
from app.models.user import User

# tokenUrl 只是给 Swagger UI 用，告诉它"点 Authorize 时往哪个端点发用户名密码"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User:
    """
    依赖注入：解 Bearer token → 返回 User ORM 对象。

    用法：
        @router.post("/me")
        async def me(user: User = Depends(get_current_user)):
            return {"username": user.username}
    """
    credentials_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = decode_token(token, expected_type="access")
    except TokenError:
        raise credentials_exc

    user_id = int(payload["sub"])
    user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    if user is None:
        raise credentials_exc
    return user
