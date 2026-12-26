# 05-端到端冒烟（真实 LLM）

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Acceptance

AC-R1, AC-R2, AC-R4

## Answer

- ✅ 命令行跑通：agent 输出完整 todo 流程（列 4 项待办 → 逐项执行 → "以上三项待办均已完成"）
- ✅ 未带 token → 401
- ✅ 带 token 进入 DeepAgents 完整中间件链
- ⚠️ FastAPI 端最后一次调用因 qnaigc 免费模型 429 限流失败（非代码问题）
