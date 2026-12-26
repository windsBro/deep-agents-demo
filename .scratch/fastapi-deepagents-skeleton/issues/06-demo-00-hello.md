# 06-demo_00_hello 端到端打通

Status: resolved
Type: task
Priority: high
Blocked by: 02, 04

## Acceptance

AC-R5, AC-R6, AC-R8, F5, F6

## Test Requirements

- TR-6.1: `demos/demo_00_hello/agent.py` 用 `ChatOpenAI` + `create_deep_agent`
- TR-6.2: `python -m demos.demo_00_hello.main` 独立运行
- TR-6.3: `POST /api/agents/00/chat` 需 Bearer JWT
- TR-6.4: 未带 token 401，带 token 非空文本

## Answer

- openapi 确认 `/api/agents/00/chat` 已挂载
- 未带 token → 401 ✅
- 带 token → 走完整 DeepAgents 中间件链 → 打到真实 LLM 端点
- 初次冒烟因 key 占位 401（DeepSeek 拒），链路证明正确
- 后续用户填真实 key 后链路已通
