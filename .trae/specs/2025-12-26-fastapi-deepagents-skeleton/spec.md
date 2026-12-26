# Spec: FastAPI 宿主平台 + DeepAgents 学习主线骨架

> 增量 spec 的第 1 份。覆盖范围限定为：FastAPI 平台骨架 + `demos/00_hello/` 端到端打通 + `demos/01~08` 占位。其余 8 个 demo 各自后续单独开 spec。

## 1. Problem（问题）

用户想以 **DeepAgents（LangChain）** 为主要学习目标，按照官方文档一步一步跟学。但 DeepAgents 的 demo 是孤立脚本，无法演示"在真实 Web 后端里调用 agent、做用户鉴权、持久化对话"的完整链路。

因此需要一个 **FastAPI 宿主平台** 作为学习的承载：

* 提供注册/登录（JWT），让 agent 路由有真实的身份上下文；
* 提供 MySQL（用户数据持久化）+ Redis（限流/refresh-token 黑名单），都是生产里真实会用的组件；
* 每个 DeepAgents demo 既能被 FastAPI 以 HTTP 方式调用，也能独立 `python -m demos.NN.main` 运行，便于跟文档对照学习。

## 2. Users（使用者）

唯一用户：**学习者本人**（在本机开发）。没有生产部署目标，没有多租户需求。

## 3. Goals（目标）

* **G1**：用 `uv` 在 Python 3.11 下建立可运行的 FastAPI 项目骨架。
* **G2**：JWT 认证闭环（注册 → 登录 → 拿 access/refresh → 刷新 → 登出拉黑）。
* **G3**：MySQL 通过 SQLAlchemy 2.0 async 接入，Alembic 管迁移。
* **G4**：Redis 惰性探测 + 软降级：服务在 Redis 不可用时仍能启动并跑通主流程，只是限流/refresh 黑名单走内存兜底。
* **G5**：`demos/00_hello/` 端到端跑通：注册 → 登录 → 带 Bearer token 调 agent，返回真实 LLM 输出。
* **G6**：`demos/01~08/` 每个目录放占位 README，写清楚该阶段要学什么、对应官方文档哪一节、留到下个 spec 实现。
* **G7**：代码**全中文注释**，每个模块头部说明它在整体中的位置和职责（学习价值 > 性能优化）。

## 4. Non-goals（不做的事）

* **N1**：本 spec **不实现** `demos/01~08` 的具体逻辑（每个都是后续独立 spec 的事）。
* **N2**：不引入 Celery、Prometheus、结构化日志框架、Dockerfile（lean 边界）。
* **N3**：不做前端页面，只暴露 Swagger UI（`/docs`）。
* **N4**：不部署到任何远程环境，只在本机 `uv run uvicorn` 跑。
* **N5**：不做单元测试覆盖（lean 边界），但保留 pytest 依赖与 1-2 条冒烟测试。
* **N6**：不创建 git commit（用户规则）。

## 5. Functional Requirements（功能需求）

| ID | 描述                                                                                                       | 类型   |
| -- | -------------------------------------------------------------------------------------------------------- | ---- |
| F1 | `/auth/register`：注册（username/email/password），返回 access\_token + refresh\_token                           | rule |
| F2 | `/auth/login`：登录（username/password），返回 token                                                             | rule |
| F3 | `/auth/refresh`：用 refresh\_token 换新的 access\_token                                                       | rule |
| F4 | `/auth/logout`：把当前 refresh\_token 加入黑名单（Redis 或内存），失效                                                    | rule |
| F5 | `/api/agents/00/chat`：POST `{ "message": "..." }`，带 Bearer JWT，调用 `demos/00_hello` 的 agent，返回 agent 文本响应 | rule |
| F6 | `demos/00_hello/main.py`：能 `python -m demos.00_hello.main "你好"` 独立运行                                     | rule |
| F7 | `docker-compose.yml`：`docker compose up -d` 一键起 MySQL 8 + Redis 7                                        | rule |
| F8 | 启动时若 Redis 不可达，日志打出 WARN，服务继续启动，`/auth/*` 仍可用                                                            | rule |

## 6. Non-functional Requirements（非功能）

| ID  | 描述                                                                          | 类型     |
| --- | --------------------------------------------------------------------------- | ------ |
| NF1 | Python 版本锁定 3.11，由 `pyproject.toml` 的 `requires-python` 强制                  | rule   |
| NF2 | 所有配置走 `pydantic-settings` + `.env`；`OPENAI_API_KEY` 缺失时启动直接抛错（不静默跑空）        | rule   |
| NF3 | 密码哈希用 `passlib` + `pbkdf2_sha256`（纯 Python，避开 bcrypt 二进制兼容坑）                | rule   |
| NF4 | 单入口契约：只通过 `uv run uvicorn app.main:app` 启动，禁止多入口                            | rule   |
| NF5 | 代码全部有中文注释，模块头 docstring 说明职责                                                | rubric |
| NF6 | Redis 探测结果写到 `settings.redis_available`，调用方只读该开关，不在业务路径 try/except 包 client | rule   |

## 7. Constraints / Dependencies / Assumptions（约束与假设）

* **C1**：用户本机已有 `uv` 命令（否则需要先安装）。
* **C2**：LLM 走 OpenAI 兼容协议，默认指向 DeepSeek（`OPENAI_BASE_URL=https://api.deepseek.com/v1`），key 由用户在 `.env` 填写。
* **C3**：MySQL/Redis 优先本地原生端口（3306/6379）；若没起，提供 `docker-compose.yml` 备选。
* **C4**：`.env` 不进 git（`.gitignore` 已包含 `.env`）；只提交 `.env.example`。
* **C5**：不引入 Alembic autogenerate 复杂配置，仅搭建基础迁移目录 + 首个 `initial` 迁移。
* **C6**：本仓库不是 git 仓库时也能工作；用户后续会自行 `git init`（已完成）。

### 7.1 依赖清单（写入 `pyproject.toml`）

**核心框架**
* `fastapi` — Web 框架本体
* `uvicorn[standard]` — ASGI 服务器
* `pydantic` v2 + `pydantic-settings` — 配置与数据校验

**数据库**
* `sqlalchemy[asyncio]` 2.0+ — ORM
* `aiomysql` — MySQL async 驱动
* `alembic` — 迁移工具

**Redis**
* `redis[hiredis]` — Redis async client

**认证**
* `python-jose[cryptography]` — JWT 签发/校验
* `passlib[pbkdf2]` — 密码哈希（**特意不用 bcrypt**，避开二进制兼容坑）

**LLM / DeepAgents**
* `deepagents` — LangChain 官方 DeepAgents 库
* `langchain-openai` — OpenAI 兼容 client（指向 DeepSeek）

**开发**
* `pytest` + `pytest-asyncio` — 冒烟测试
* `ruff` — lint（可选）

**明确不引入**（lean 边界）
* ❌ Celery、❌ Prometheus、❌ structlog、❌ Dockerfile、❌ bcrypt

## 8. Open Questions（开放问题）

无。前两轮 grill 已收敛全部决策点（见对话历史）。

## 9. Acceptance Criteria（验收标准）

### Rule 类（可客观验证）

* **AC-R1**：`uv sync` 在干净环境下装完所有依赖，退出码 0。
* **AC-R2**：`docker compose config` 能校验 compose 文件语法。
* **AC-R3**：启动后访问 `GET /docs` 返回 Swagger UI 页面（HTTP 200）。
* **AC-R4**：按顺序 `POST /auth/register` → `POST /auth/login` → `POST /auth/refresh` 都返回 200 且包含 `access_token` 字段。
* **AC-R5**：未带 Bearer token 访问 `POST /api/agents/00/chat` 返回 401。
* **AC-R6**：带 Bearer token 调用 `POST /api/agents/00/chat`，能返回一段非空文本响应（LLM 真实输出）。
* **AC-R7**：停止 Redis 后 `uvicorn` 仍能启动，且 `/auth/login` 仍能正常返回 token。
* **AC-R8**：`python -m demos.00_hello.main "hello"` 能独立输出一段文本（不依赖 FastAPI）。
* **AC-R9**：`.env.example` 存在且列出所有必填环境变量。

### Rubric 类（需要主观评估）

* **AC-Q1（中文注释完整度，0-3）**：
  * 0：关键模块无注释
  * 1：仅函数签名有注释
  * 2：每个模块有头 docstring + 关键函数有注释
  * 3：每个模块有头 docstring + 复杂逻辑（Redis 降级、JWT 签发）有逐步中文解释
  * **pass 阈值：≥ 2**

* **AC-Q2（目录结构清晰度，0-3）**：
  * 0：所有文件堆在根目录
  * 1：分了 src/demos 但内部乱
  * 2：src/app/{core,models,api,services} + demos/NN\_xxx/ 分层清晰
  * 3：同 2，且每个 demo 目录自带 README 说明学习目标
  * **pass 阈值：≥ 2**
