# Demo 07 — Skills（可复用行为包）

> 状态：**占位**（实现留给下个 spec）

## 学习目标

Skills 是一种"agent 按需加载的行为包"：平时不占上下文，需要时才把对应的 instruction + 工具挂上去。
这是把"通用 agent"变成"领域专家"的机制。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/skills

## 前置 demo

- `demo_03_subagents`

## 关键概念

- Skill = 一段 instruction + 可选的工具集
- agent 通过 `skill` 工具主动加载某个 skill
- 与我们现在用的 `ask-matt` / `grill-with-docs` 本质上是同一思路（你已经在用了）

## 验收标准

- [ ] 定义一个 "code-review" skill：加载后 agent 知道按代码审查的格式输出
- [ ] 验证不加载时 agent 不知道这套格式
