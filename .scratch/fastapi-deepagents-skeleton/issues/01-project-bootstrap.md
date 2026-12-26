# 01-项目元配置（pyproject / env / docker）

Status: resolved
Type: task
Priority: high

## Acceptance

AC-R1, AC-R2, AC-R9

## Test Requirements

- TR-1.1 (rule): `pyproject.toml` 存在，`requires-python = ">=3.11,<3.12"`
- TR-1.2 (rule): `.env.example` 列出 `DATABASE_URL`、`REDIS_URL`、`OPENAI_API_KEY`、`OPENAI_BASE_URL`、`JWT_SECRET_KEY`
- TR-1.3 (rule): `docker-compose.yml` 含 mysql:8 + redis:7，端口映射 3306/6379
- TR-1.4 (rule): `uv sync` 退出码 0

## Answer

- `pyproject.toml` 写入，requires-python = ">=3.11,<3.12"
- `.env.example` 列出全部 5 个必填变量
- `docker compose config --quiet` 退出码 0
- `uv sync --extra dev` 退出码 0
- 环境准备：uv 0.14.0 + cpython-3.11.18 已就位
