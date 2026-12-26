# Demo 06 — Human-in-the-loop（工具调用前人工审批）

> 状态：**占位**（实现留给下个 spec）

## 学习目标

某些工具调用（写文件、跑 shell、发请求）有副作用，不能让 agent 自己决定。
DeepAgents 支持**工具调用前暂停 → 等人审批 → 批准 / 编辑 / 拒绝**。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/human-in-the-loop

## 前置 demo

- `demo_05_shell`（先有"危险"工具才有审批意义）

## 关键概念

- LangGraph 的 `interrupt` 机制
- FastAPI 这边的扩展：暴露 `/api/agents/06/interrupts` 让前端轮询待审批项
- 学习重点：哪些工具该审批？哪些自动放行？

## 验收标准

- [ ] 让 agent 调一个"危险工具"（如写文件），跑到一半停住
- [ ] 调一个"批准"接口后，agent 继续跑完
