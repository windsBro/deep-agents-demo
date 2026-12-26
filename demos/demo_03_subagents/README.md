# Demo 03 — Sub-agents（子 agent 委派）

> 状态：**占位**（实现留给下个 spec）

## 学习目标

主 agent 可以把"某个独立子任务"委派给一个 **sub-agent**，sub-agent 有自己独立的上下文窗口，干完只把结论返回给主 agent。
这是 DeepAgents 防止主上下文爆炸的关键机制。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/subagents

## 前置 demo

- `demo_02_filesystem`（sub-agent 默认带文件系统）

## 关键概念

- `SubAgentMiddleware`
- 主 agent 调用 `task` 工具 → 起一个 sub-agent → 主 agent 只拿到 sub-agent 的最终报告
- 学习重点：什么时候该委派？（任务边界清晰、上下文独立、可并行）

## 验收标准

- [ ] 一个 agent 同时被委派 2 个独立子任务（如"查 A" + "查 B"）
- [ ] 观察 sub-agent 的 context 不污染主 agent
