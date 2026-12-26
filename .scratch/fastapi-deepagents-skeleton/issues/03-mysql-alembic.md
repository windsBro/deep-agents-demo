# 03-MySQL / SQLAlchemy / Alembic 接入

Status: resolved
Type: task
Priority: high
Blocked by: 02

## Acceptance

F1-F4 前置

## Test Requirements

- TR-3.1: `db.py` async engine + session factory + `Depends(get_db)`
- TR-3.2: `user.py` User ORM（id/username/email/password_hash/created_at）
- TR-3.3: `alembic revision --autogenerate` 生成初始迁移

## Answer

- `db.py` 提供 engine（pool_pre_ping=True）+ SessionFactory + get_db()
- `user.py` User 模型 5 字段
- `alembic/env.py` 改写为 async，从 settings 读 URL
- 实测：autogenerate 自动检出 `users` 表 + `ix_users_username`
- 实测：`alembic upgrade head` 建表成功（迁移 4955395d002f）
- 顺手建库：`CREATE DATABASE deepagents`
