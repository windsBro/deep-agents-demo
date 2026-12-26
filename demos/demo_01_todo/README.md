# Demo 01 — TODO 计划 + Recitation

> 状态：**占位**（实现留给下个 spec）

## 学习目标

DeepAgents 的核心能力之一是让 agent **自主拆解任务**：面对一个复杂问题时，先列 todo list，再逐项完成。本 demo 让你亲眼看到这个过程。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/overview#todo-list
- 官方 notebook `deep-agents-from-scratch/1_todo.ipynb`

## 前置 demo

- `demo_00_hello` —— 必须先跑通最小 agent

## 关键概念

- **TODO list middleware**：agent 自动维护一份任务清单
- **Recitation**：每完成一项，agent 会口头复述"我刚做了什么、下一步做什么"，便于人类跟踪

## 验收标准（下个 spec 实现时用）

- [ ] 调用 `agent.invoke({"messages": [("user", "写一篇关于 Python 的 3 段简介")]})`
- [ ] 能从 result 的 messages 里观察到 agent 先生成 todo、再逐项完成
- [ ] 在 FastAPI 上挂 `/api/agents/01/chat`
