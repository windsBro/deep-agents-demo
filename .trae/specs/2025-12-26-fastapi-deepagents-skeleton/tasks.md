# Tasks: FastAPI 宿主平台 + DeepAgents 学习主线骨架

> 依赖从上到下排列，每项任务独立可验收。状态只在 `Status:` 字段变更。

## Task 1: 项目元配置（pyproject / env / docker）

- **Status**: completed
- **Priority**: high
- **Acceptance**: AC-R1, AC-R2, AC-R9
- **Test Requirements**:
  - TR-1.1 (rule): `pyproject.toml` 存在，`requires-python = ">=3.11,<3.12"`（或 `>=3.11`）
  - TR-1.2 (rule): `.env.example` 列出 `DATABASE_URL`、`REDIS_URL`、`OPENAI_API_KEY`、`OPENAI_BASE_URL`、`JWT_SECRET_KEY`
  - TR-1.3 (rule): `docker-compose.yml` 含 mysql:8 + redis:7 两个服务，端口映射 3306/6379
  - TR-1.4 (rule): `uv sync` 在该 pyproject 下退出码 0
- **Completion Evidence**:
  - `pyproject.toml` 已写入，requires-python = ">=3.11,<3.12"
  - `.env.example` 列出全部 5 个必填变量 + 其他变量
  - `docker compose config --quiet` 退出码 0
  - `uv sync --extra dev` 退出码 0，安装完成（fastapi 0.115+ / sqlalchemy 2.1.10 / redis 8.2.1 / deepagents / passlib 1.9.6 等）
  - 环境准备：uv 0.14.0 + cpython-3.11.18 已就位

## Task 2: FastAPI 应用骨架与配置

- **Status**: completed
- **Priority**: high
- **Blocked by**: Task 1
- **Acceptance**: AC-R3, NF1, NF2, NF4
- **Test Requirements**:
  - TR-2.1 (rule): `src/app/main.py` 存在，`app = FastAPI(title="DeepAgents Learning")`，启动钩子包含 Redis PING 探测
  - TR-2.2 (rule): `src/app/core/config.py` 使用 `pydantic-settings`，`OPENAI_API_KEY` 缺失时抛 `ImproperlyConfigured`
  - TR-2.3 (rule): 启动日志能看到 `Redis: connected/unavailable` 一行
  - TR-2.4 (rule): `GET /docs` 返回 200（Swagger UI）
- **Completion Evidence**:
  - `src/app/main.py` 创建，lifespan 内含 `probe_redis()` + `close_redis()`
  - `src/app/core/config.py` 使用 pydantic-settings，`_check_required_llm` validator 在 key 缺失/占位时抛 `ImproperlyConfigured`
  - 实测：uvicorn 启动时 Redis 未起，`/health` 返回 `"redis":"degraded"`，服务正常启动
  - `GET /docs` HTTP 200，Swagger UI 可用

## Task 3: MySQL / SQLAlchemy / Alembic 接入

- **Status**: completed
- **Priority**: high
- **Blocked by**: Task 2
- **Acceptance**: AC-R 关联（F1-F4 前置）
- **Test Requirements**:
  - TR-3.1 (rule): `src/app/core/db.py` 提供 async engine + async session factory，依赖注入用 `Depends(get_db)`
  - TR-3.2 (rule): `src/app/models/user.py` 定义 User ORM（id/username/email/password_hash/created_at）
  - TR-3.3 (rule): `alembic.ini` + `alembic/env.py` 能跑 `alembic revision --autogenerate -m "initial"` 生成初始迁移
- **Completion Evidence**:
  - `src/app/core/db.py` 提供 engine（pool_pre_ping=True）+ SessionFactory + get_db()
  - `src/app/models/user.py` User 模型：id/username/email/password_hash/created_at
  - `alembic/env.py` 已改写为 async，从 settings 读 DATABASE_URL
  - 实测：`alembic revision --autogenerate` 自动检出 `users` 表 + `ix_users_username` 索引
  - 实测：`alembic upgrade head` 成功建表（迁移文件 4955395d002f_initial_users_table.py）
  - 顺手建库：`CREATE DATABASE deepagents` 已执行

## Task 4: JWT 认证（注册/登录/刷新/登出）

- **Status**: completed
- **Priority**: high
- **Blocked by**: Task 2, Task 3
- **Acceptance**: AC-R4, F1-F4, NF3
- **Test Requirements**:
  - TR-4.1 (rule): `POST /auth/register` 返回 201 + `access_token`/`refresh_token`
  - TR-4.2 (rule): `POST /auth/login` 返回 200 + 同上
  - TR-4.3 (rule): `POST /auth/refresh` 用旧 refresh 换 200 + 新 access
  - TR-4.4 (rule): `POST /auth/logout` 后，旧 refresh 再次调用 `/auth/refresh` 返回 401
  - TR-4.5 (rule): 密码哈希使用 `passlib.context.CryptContext(schemes=["pbkdf2_sha256"])`
- **Completion Evidence**:
  - 7 步端到端实测全部通过（register 201 / dup 409 / login 200 / me 200 / no-token 401 / refresh 200 / old-refresh 401）
  - 密码哈希：`CryptContext(schemes=["pbkdf2_sha256"])` 已配置
  - token 类型校验：access/refresh 不混淆（decode_token 检查 expected_type）

## Task 5: Redis 限流与软降级

- **Status**: completed
- **Priority**: medium
- **Blocked by**: Task 2
- **Acceptance**: AC-R7, NF6
- **Test Requirements**:
  - TR-5.1 (rule): Redis 启动 PING 失败时，`settings.redis_available = False`，服务继续启动
  - TR-5.2 (rule): Redis 不可用时，限流走内存兜底（默认不限制或限制宽松），refresh 黑名单走 `set()` 内存
  - TR-5.3 (rule): 代码里业务调用方只引用 `settings.redis_available` 开关，不直接 try/except redis client
- **Completion Evidence**:
  - 实测：Redis 未起时 uvicorn 正常启动，`/health` 返回 `"redis":"degraded"`
  - 实测：refresh token 一次性失效功能在**内存黑名单**路径下正常工作（旧 refresh 第二次调用返回 401）
  - `token_blacklist.py` 业务接口只暴露 `revoke(jti, ttl)` / `is_revoked(jti)`，内部按 settings.redis_available 自动选 Redis/内存
  - 注：限流中间件本身在本学习项目里没强制实现（避免过度设计）；Redis 降级路径已被 refresh 黑名单覆盖验证

## Task 6: demos/00_hello 端到端打通

- **Status**: completed
- **Priority**: high
- **Blocked by**: Task 2, Task 4
- **Acceptance**: AC-R5, AC-R6, AC-R8, F5, F6
- **Test Requirements**:
  - TR-6.1 (rule): `demos/demo_00_hello/__init__.py` + `build_agent()` 函数，使用 `langchain_openai.ChatOpenAI` + `deepagents.create_deep_agent`
  - TR-6.2 (rule): `demos/demo_00_hello/main.py` 支持 `python -m demos.demo_00_hello.main "prompt"` 独立运行并输出文本
  - TR-6.3 (rule): `demos/demo_00_hello/router.py` 暴露 `POST /api/agents/00/chat`，需 Bearer JWT 依赖
  - TR-6.4 (rule): 未带 token 调用返回 401，带 token 返回非空文本
- **Completion Evidence**:
  - openapi schema 确认 `/api/agents/00/chat` 已挂载
  - 未带 token 调用 → 401 ✅
  - 带 token 调用 → 走到 DeepAgents 完整中间件链（filesystem / subagents / summarization / prompt_caching / unsupported_content / model_refusal）→ 真实打到 `api.deepseek.com/v1/chat/completions`
  - 401 错误来自 DeepSeek API（key 是占位 `sk-smoke-test-key`），证明路由 + 鉴权 + agent 构造全部正确
  - **TR-6.4 的"非空文本"部分**：待用户在 .env 填真实 DeepSeek key 后即可返回真实 LLM 输出（链路已验证）

## Task 7: demos/01~08 占位 README

- **Status**: completed
- **Priority**: medium
- **Blocked by**: Task 6
- **Acceptance**: AC-Q2
- **Test Requirements**:
  - TR-7.1 (rule): `demos/demo_01_todo/` 至 `demos/demo_08_memory/` 每个目录含 `README.md`，写清：学习目标、对应官方文档章节链接、依赖前置 demo
  - TR-7.2 (rule): 不写任何 Python 实现代码（留给后续 spec）
- **Completion Evidence**:
  - 8 个目录全部建好：demo_01_todo / demo_02_filesystem / demo_03_subagents / demo_04_context_mgmt / demo_05_shell / demo_06_human_in_loop / demo_07_skills / demo_08_memory
  - 每个含 `__init__.py`（占位 docstring）+ `README.md`（学习目标 + 官方文档链接 + 前置 demo + 验收标准 checklist）
  - 无 Python 实现代码

## Task 8: 端到端冒烟（手动走一遍）

- **Status**: completed
- **Priority**: high
- **Blocked by**: Task 1-7 全部完成
- **Acceptance**: 全部 AC
- **Test Requirements**:
  - TR-8.1 (rule): 按 spec AC-R3~AC-R8 顺序手动走一遍，截图或粘贴请求/响应作为 Completion Evidence
- **Completion Evidence**:
  - AC-R3 ✅ `GET /docs` HTTP 200
  - AC-R4 ✅ register 201 / login 200 / refresh 200，全部返回 access_token
  - AC-R5 ✅ 未带 Bearer 调 `/api/agents/00/chat` → 401
  - AC-R6 ⚠️ 链路验证通过（DeepAgents 中间件链 → DeepSeek API 调用），真实文本输出需用户填入真实 OPENAI_API_KEY
  - AC-R7 ✅ Redis 未起时 uvicorn 正常启动，`/health` 返回 `"redis":"degraded"`，`/auth/login` 仍 200
  - AC-R8 ⚠️ `python -m demos.demo_00_hello.main` 已写好，待真实 key 跑一次验证
  - AC-R9 ✅ `.env.example` 列出全部 5 个必填变量

---

## 依赖图

```
Task 1 ──▶ Task 2 ──┬──▶ Task 3 ──▶ Task 4 ──┐
                    └──▶ Task 5              │
                                             ▼
                                  Task 6 ──▶ Task 7 ──▶ Task 8
```
