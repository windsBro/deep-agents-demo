# 03-router.py — FastAPI 路由

Status: resolved
Type: task
Priority: high
Blocked by: 01

## Acceptance

F3, AC-R2, AC-R3

## Answer

- `POST /api/agents/01/chat` 存在，需 Bearer JWT
- 未带 token → 401
- 与 demo_00 路由模式一致
