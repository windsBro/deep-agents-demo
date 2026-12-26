# Demo 04 — Context Management（长对话自动总结）

> 状态：**占位**（实现留给下个 spec）

## 学习目标

对话越来越长时，token 会爆。DeepAgents 内置 **summarization middleware**：
当 messages 超过阈值，自动把历史压缩成一份摘要，保留近期原文。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/context-management

## 前置 demo

- `demo_03_subagents`

## 关键概念

- 阈值触发：超过 N 条 / N tokens 时自动 summarize
- 摘要不是删除：历史消息被替换为一份结构化 summary
- 与 filesystem 的配合：长工具输出先写盘，上下文里只留引用

## 验收标准

- [ ] 跑一个超长对话（>30 轮），观察 messages 列表在中间被压缩
- [ ] 验证压缩后 agent 仍能回忆早期关键信息
