# 01-agent.py — 显式挂载 SummarizationMiddleware

Status: in_progress
Type: task
Priority: high

## Acceptance

F1, AC-R1

## Test Requirements

- TR-1.1: 用 `create_summarization_middleware(model=..., backend=...)`
- TR-1.2: 通过 `middleware=[fs_mw, sum_mw]` 传给 create_deep_agent

## Answer

- 踩坑：`create_summarization_middleware` 不接受 `keep` 参数（只有底层 `SummarizationMiddleware` 才有）
- 用默认配置跑通
