# Spec: Demo 01 — TODO 计划 + Recitation

> 增量 spec 第 2 份。在前一份 FastAPI 骨架基础上，实现 `demos/demo_01_todo/`。

## 1. Problem（问题）

`demo_00_hello` 只演示了最小 agent。但真实使用中，用户常常抛出"写一篇关于 X 的文章 / 对比 A 和 B / 完成多步骤任务"这类复杂请求。普通 agent 容易在长上下文中迷失。

DeepAgents 的核心机制之一是 **TODO list middleware**（默认内置）：agent 会自动在对话里维护一份任务清单，每完成一项就 recite（复述）进度。本 demo 让你**亲眼看到**这个机制工作。

## 2. Users（使用者）

学习者本人。通过两种方式观察：
1. 命令行 `python -m demos.demo_01_todo.main "..."` 直接看 agent 输出
2. 通过 FastAPI `POST /api/agents/01/chat` 在 Swagger UI 里调

## 3. Goals（目标）

- **G1**：写一个"复杂多步任务"的 prompt（如"对比 Python vs JavaScript，给我一份 3 段总结"），agent 能自动生成 todo list。
- **G2**：代码里清晰注释——哪一步是 agent 在"列 todo"、哪一步是"执行"、哪一步是"recite 进度"。
- **G3**：FastAPI 暴露 `POST /api/agents/01/chat`，与 demo 00 走同一套 JWT 鉴权。
- **G4**：独立入口 `python -m demos.demo_01_todo.main "..."` 能跑通。
- **G5**：从响应里能观察到 agent 调用了 `todo` 类工具（不是只用文本回答）。

## 4. Non-goals（不做的事）

- **N1**：不实现 filesystem / sub-agent / summarization（那是后面的 demo）。
- **N2**：不暴露"完整 messages trace"接口（用户选了最小闭环）。
- **N3**：不改 FastAPI 骨架、不改 JWT、不改数据库。
- **N4**：不写新的 git commit（按你的规则）。

## 5. Functional Requirements

| ID | 描述 | 类型 |
|---|---|---|
| F1 | `demos/demo_01_todo/agent.py` 提供 `build_agent()`，prompt 引导 agent 用 todo 工具 | rule |
| F2 | `demos/demo_01_todo/main.py` 支持命令行运行 | rule |
| F3 | `demos/demo_01_todo/router.py` 暴露 `POST /api/agents/01/chat`，需 Bearer JWT | rule |
| F4 | 在 `demos/demos_router.py` 的 DEMO_REGISTRY 里加上 `("01", "demos.demo_01_todo.router")` | rule |
| F5 | 选一个多步 prompt（如"对比 X 和 Y，输出 3 段总结"），agent 调用过程中会出现 todo 工具调用 | rule |

## 6. Non-functional Requirements

| ID | 描述 | 类型 |
|---|---|---|
| NF1 | 全中文注释，重点解释"为什么这一步会触发 todo" | rubric |
| NF2 | 与 demo_00 共享 `demos._shared.llm.build_chat_model`，不重复造 model | rule |

## 7. Constraints / Assumptions

- **C1**：OPENAI_API_KEY 已填真实值（用户已确认）。
- **C2**：DeepAgents 0.7.x 默认已经内置 todo 工具，我们不需要手动挂载中间件；关键是 prompt 设计让 agent **愿意用** todo。
- **C3**：Todo 工具的实际名称需要通过真实 invoke 才能看到（不同版本可能叫 `todo_list` / `todo` / `update_todo_list`）。代码里用注释标明这个事实。

## 8. Acceptance Criteria

### Rule 类

- **AC-R1**：`uv run python -m demos.demo_01_todo.main "对比 Python 和 JavaScript 的优劣，给我一份 3 段总结"` 能跑通，返回非空文本。
- **AC-R2**：`POST /api/agents/01/chat` 带 Bearer token → 200，返回非空文本。
- **AC-R3**：不带 Bearer token → 401。
- **AC-R4**：响应或日志中能观察到 agent 调用了 todo 类工具（不是只用文本作答）。

### Rubric 类

- **AC-Q1（教学注释质量，0-3）**：
  - 0：代码没注释
  - 1：只有函数头注释
  - 2：agent.py / main.py / router.py 都有模块头 docstring
  - 3：在关键决策点（为什么这个 prompt 会触发 todo、如何观察 todo 调用）有逐步中文解释
  - **pass：≥ 2**
