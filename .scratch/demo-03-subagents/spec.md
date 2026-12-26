# Spec: Demo 03 — Sub-agents 子 agent 委派

## 1. Problem

主 agent 拿到一个复杂任务（比如"review 这段代码再写一份文档"），单靠自己要同时扮演 reviewer + writer 两个角色，**上下文会被污染**——review 的细节和写文档的细节混在同一段对话里，越聊越乱。

DeepAgents 的 sub-agent 机制让主 agent 把任务**委派**给上下文隔离的子 agent：
- 每个子 agent 有独立的对话上下文
- 主 agent 只看子 agent 返回的最终结果，不看中间过程
- 主 agent 因此可以保持"全局调度者"角色

## 2. Users

学习者本人。

## 3. Goals

- **G1**：在 `agent.py` 里显式构造 2 个子 agent：
  - `code_reviewer`：专门 review 代码（system_prompt 引导从性能/安全/可读性三维度）
  - `doc_writer`：专门写文档（system_prompt 引导从目的/用法/示例三段式）
- **G2**：通过 `SubAgentMiddleware(backend=..., subagents=[...])` 挂到主 agent
- **G3**：用一个"先 review 这段代码，再写一份用法文档"的 prompt，观察主 agent 自动委派
- **G4**：FastAPI 暴露 `POST /api/agents/03/chat`，走同一套 JWT

## 4. Non-goals

- **N1**：不实现 sub-agent 之间互相调用（每个子 agent 只被主 agent 调用）
- **N2**：不实现 state 共享（子 agent 完全隔离）
- **N3**：不改 FastAPI / JWT 骨架

## 5. Functional Requirements

| ID | 描述 | 类型 |
|---|---|---|
| F1 | `agent.py` 定义 `code_reviewer` 和 `doc_writer` 两个 `SubAgent`（dict） | rule |
| F2 | 显式构造 `SubAgentMiddleware(backend=..., subagents=[...])` 并通过 `middleware=[...]` 传给 `create_deep_agent` | rule |
| F3 | `main.py` 命令行入口 | rule |
| F4 | `router.py` 暴露 `POST /api/agents/03/chat` | rule |
| F5 | `demos_router.py` 注册 `("03", "demos.demo_03_subagents.router")` | rule |

## 6. Non-functional

| ID | 描述 | 类型 |
|---|---|---|
| NF1 | 注释解释"为什么子 agent 上下文隔离"、"主 agent 怎么决定委派给谁" | rubric |

## 7. Constraints

- **C1**：qnaigc 免费模型有 QPS 限流，命令行和 FastAPI 不要连打两次
- **C2**：SubAgentMiddleware 需要 `backend` 参数（从 deepagents 取 FilesystemBackend 或类似），需在代码里显式构造

## 8. Acceptance Criteria

- **AC-R1**：命令行跑通，返回非空文本
- **AC-R2**：FastAPI `/api/agents/03/chat` 带 token → 200
- **AC-R3**：未带 token → 401
- **AC-R4**：响应或日志能观察到主 agent 调用了 task 工具委派给子 agent（不是自己直接回答）
