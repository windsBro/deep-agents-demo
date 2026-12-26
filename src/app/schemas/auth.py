"""
src/app/schemas/auth.py
----------------------------------------------------------------------
auth 模块的请求/响应模型。
"""

from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """POST /auth/register 入参。"""
    username: str = Field(min_length=3, max_length=64)
    password: str = Field(min_length=6, max_length=128)
    email: EmailStr | None = None


class LoginRequest(BaseModel):
    """POST /auth/login 入参。学习项目用 username 而非 email。"""
    username: str
    password: str


class RefreshRequest(BaseModel):
    """POST /auth/refresh 入参。"""
    refresh_token: str


class TokenPair(BaseModel):
    """登录/注册的响应：access + refresh。"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    access_expires_minutes: int


class MeResponse(BaseModel):
    """/auth/me 的响应。"""
    user_id: int
    username: str
    email: str | None
