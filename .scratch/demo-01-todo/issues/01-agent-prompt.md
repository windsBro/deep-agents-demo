# 01-agent.py — prompt 设计引导 todo

Status: resolved
Type: task
Priority: high

## Acceptance

F1, AC-R1

## Test Requirements

- TR-1.1: `build_agent()` 复用 `demos._shared.llm.build_chat_model`
- TR-1.2: system_prompt 明确引导"复杂任务先列 todo"

## Answer

- `agent.py` 复用共享 LLM
- system_prompt 4 条行为规则（多步任务必须先列 todo / 完成后更新状态 / 全部完成才输出总结 / 简单问答不用 todo）
