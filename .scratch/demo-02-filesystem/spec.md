# Spec: Demo 02 — Filesystem 沙箱显式配置

## 1. Problem

DeepAgents 0.7.x 默认已经把 filesystem 中间件挂上了（demo_00 的 traceback 里能看到 `filesystem.py`）。但"能用"≠"理解它怎么配"。

本 demo 要让学习者**显式控制** filesystem：
- 限制 agent 能用哪些文件工具（白名单）
- 指定权限等级（read / edit / write）
- 观察 agent 真的把内容写进沙箱文件

## 2. Users

学习者本人。

## 3. Goals

- **G1**：在 `agent.py` 里显式构造 `FilesystemMiddleware`，限制工具集为 `['ls', 'read_file', 'write_file']`（故意不开放 `edit_file` / `delete` / `execute`）
- **G2**：用一个"请把刚才的对比结论写到 notes.md，再读出来确认"的 prompt，观察 agent 调用 write_file → read_file 两个工具
- **G3**：FastAPI 暴露 `POST /api/agents/02/chat`，走同一套 JWT
- **G4**：命令行 `python -m demos.demo_02_filesystem.main "..."` 可独立跑

## 4. Non-goals

- **N1**：不挂 shell/execute 工具（留给 demo_05）
- **N2**：不实现 sub-agent（demo_03）
- **N3**：不暴露沙箱文件查询接口（用户没选）
- **N4**：不改 JWT / FastAPI 骨架

## 5. Functional Requirements

| ID | 描述 | 类型 |
|---|---|---|
| F1 | `agent.py` 显式实例化 `FilesystemMiddleware(tools=['ls','read_file','write_file'], permissions=[FilesystemPermission.read, FilesystemPermission.edit, FilesystemPermission.write])` 并通过 `middleware=[...]` 传给 `create_deep_agent` | rule |
| F2 | `main.py` 命令行入口 | rule |
| F3 | `router.py` 暴露 `POST /api/agents/02/chat` | rule |
| F4 | `demos_router.py` 注册 `("02", "demos.demo_02_filesystem.router")` | rule |

## 6. Non-functional

| ID | 描述 | 类型 |
|---|---|---|
| NF1 | 注释解释"为什么限制工具集"、"权限分级的意义" | rubric |

## 7. Constraints

- **C1**：qnaigc 免费模型有 QPS 限流，冒烟时命令行和 FastAPI 不要连打两次
- **C2**：沙箱默认在 `.deepagents_fs/` 或类似目录（具体位置由库决定，代码里不硬编码）

## 8. Acceptance Criteria

- **AC-R1**：命令行跑通，返回非空文本
- **AC-R2**：FastAPI `/api/agents/02/chat` 带 token → 200
- **AC-R3**：未带 token → 401
- **AC-R4**：响应或日志能观察到 agent 调用了 write_file / read_file 等文件工具（不是只输出文本）
