"""
src/app/models/__init__.py
----------------------------------------------------------------------
models 包：所有 ORM 模型集中在这里。
注意：必须在这里 import 各个模型模块，Alembic autogenerate 才看得见。
"""

from app.models.user import User  # noqa: F401

__all__ = ["User"]
