# Spec: Demo 07 — Skills 按需加载的可复用行为

## 1. Problem

agent 有一堆可复用技能（写邮件、查天气、格式化数据），但每次都加载会爆 context。

## 2. Solution

`SkillsMiddleware(sources=[...])` — agent 按需 `load_skill("xxx")` 才加载，省 context。

## 3. Goals

- **G1**：定义一个 skill（比如 `email_writer`）
- **G2**：agent 能通过 `load_skill` 工具加载它
- **G3**：FastAPI 暴露 `POST /api/agents/07/chat`
