# 08-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04, 05, 06, 07

## Acceptance

全部 AC

## Answer

- AC-R3 ✅ `GET /docs` 200
- AC-R4 ✅ register/login/refresh 全 200 含 access_token
- AC-R5 ✅ 未带 token 调 `/api/agents/00/chat` → 401
- AC-R6 ⚠️ 链路通，真实文本待真实 key（后续已解决）
- AC-R7 ✅ Redis 未起 uvicorn 正常，`/health` degraded，`/auth/login` 200
- AC-R8 ⚠️ `python -m demos.demo_00_hello.main` 写好，待真实 key（后续已解决）
- AC-R9 ✅ `.env.example` 列全 5 个必填变量
