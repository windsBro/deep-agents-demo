# 01-agent.py — interrupt_on 配置

Status: in_progress
Type: task
Priority: high

## Acceptance

- `agent.py` 用 `create_deep_agent(..., interrupt_on={"write_file": True})`
- 自带 MemorySaver checkpointer（HITL 必需，否则暂停状态丢失）
