# Demo 08 — Persistent Memory（跨会话持久记忆）

> 状态：**占位**（实现留给下个 spec）

## 学习目标

默认 agent 是无状态的：每次 invoke 都是全新会话。
DeepAgents 提供 **state + store** 两层持久化：
- state：单会话内的消息历史
- store：跨会话的长期记忆（用户偏好、项目上下文）

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/memory

## 前置 demo

- 全部前面的 demo（这是综合能力）

## 关键概念

- `MemoryMiddleware`
- 我们已有的 MySQL / Redis 正好可以当 store 后端
- 学习重点：哪些信息该进长期记忆？哪些只该在会话内？

## 验收标准

- [ ] 第一次对话告诉 agent "我喜欢用 Python"
- [ ] 第二次新会话，agent 还记得"用户喜欢 Python"
- [ ] 记忆存在 MySQL 或 Redis，重启服务后仍在
