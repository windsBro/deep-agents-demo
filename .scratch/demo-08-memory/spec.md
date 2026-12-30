# Spec: Demo 08 — Persistent Memory 跨会话记忆

## 1. Problem

agent 每次对话都从零开始，不记得上次聊过什么。

## 2. Solution

`MemoryMiddleware(backend=...)` — agent 自动把关键信息存到持久化存储，下次对话能读回来。

## 3. Goals

- **G1**：用 FileSystemBackend 作为 memory 存储
- **G2**：两轮对话演示"记住用户偏好"
- **G3**：FastAPI 暴露 `POST /api/agents/08/chat`
