# 02-main.py — 命令行入口

Status: resolved
Type: task
Priority: high
Blocked by: 01

## Acceptance

F3, AC-R1

## Answer

- 默认 prompt 故意同时触发两个子 agent（"先 review 再写文档"）
- 命令行能跑通 build_agent()，走到子 agent 调用阶段
