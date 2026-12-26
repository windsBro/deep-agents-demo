"""
src/app/models/user.py
----------------------------------------------------------------------
User ORM 模型 —— 平台唯一一张表。

学习项目不需要复杂领域，User 就够了：
  * 注册 / 登录 / JWT 都围绕它
  * 未来 demo 想加"对话历史"时再加 Conversation 表
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base


class User(Base):
    """
    平台用户。

    字段设计要点：
      * username 唯一、非空 —— 登录用它
      * email 唯一、可空 —— 学习项目非必须，但留着不亏
      * password_hash 存哈希，不存明文 —— 由 security.py 用 passlib 算
    """

    __tablename__ = "users"

    # 主键用字符串 UUID 比自增 int 更适合学习（不暴露用户数量），
    # 但学习项目简化为自增 int，便于 Swagger 里看清
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    username: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    email: Mapped[Optional[str]] = mapped_column(String(255), unique=True, nullable=True)

    # 用 pbkdf2_sha256 哈希后约 80 字符，留 255 余量
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
