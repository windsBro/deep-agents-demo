# Spec: Demo 04 — Context Management 长对话自动总结

## 1. Problem

主 agent 聊久了，messages 列表会越积越多。每轮 LLM 调用都要把整个 messages 发过去：
- token 成本线性增长
- 撞到模型 context window 上限就直接报错

DeepAgents 的 SummarizationMiddleware 自动解决这个问题：
- 当 messages 接近阈值时，自动把旧消息压缩成一段 summary
- 保留最近 N 条消息（`keep`），旧的全部压成一段
- 用户完全无感——agent 自己知道"我在跟一个长期任务"

## 2. Users

学习者本人。

## 3. Goals

- **G1**：在 `agent.py` 里显式构造 `create_summarization_middleware(model, backend, trigger=..., keep=("messages", 20))`
- **G2**：通过多轮对话观察 agent 是否自动触发总结
- **G3**：FastAPI 暴露 `POST /api/agents/04/chat`

## 4. Non-goals

- **N1**：不自定义 summary_prompt（用默认的）
- **N2**：不实现持久化记忆（那是 demo 08）

## 5. Functional Requirements

| ID | 描述 | 类型 |
|---|---|---|
| F1 | `agent.py` 用 `create_summarization_middleware` 显式挂载 | rule |
| F2 | 多轮对话（同一 session_id）触发总结时不报错 | rule |
| F3 | `main.py` 命令行入口 | rule |
| F4 | `router.py` 暴露 `POST /api/agents/04/chat` | rule |
| F5 | 注册到 DEMO_REGISTRY | rule |

## 6. Acceptance Criteria

- **AC-R1**：命令行跑通，多轮对话不爆 context window
- **AC-R2**：FastAPI `/api/agents/04/chat` 带 token → 200
- **AC-R3**：未带 token → 401
