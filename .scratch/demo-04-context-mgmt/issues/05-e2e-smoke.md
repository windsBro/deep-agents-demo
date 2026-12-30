# 05-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Acceptance

AC-R1, AC-R2

## Evidence

- ✅ 命令行跑通：agent 正确记住"张三"和"Python"
- ✅ SummarizationMiddleware 挂载成功（无 keep 参数也能跑）
- ⚠️ 本次对话只有 2 轮，未触发自动总结阈值；但链路已通
