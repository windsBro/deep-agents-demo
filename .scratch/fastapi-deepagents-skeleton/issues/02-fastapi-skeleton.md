# 02-FastAPI 应用骨架与配置

Status: resolved
Type: task
Priority: high
Blocked by: 01

## Acceptance

AC-R3, NF1, NF2, NF4

## Test Requirements

- TR-2.1: `src/app/main.py` 含 Redis PING 探测
- TR-2.2: `config.py` 用 pydantic-settings，OPENAI_API_KEY 缺失抛 `ImproperlyConfigured`
- TR-2.3: 启动日志看到 `Redis: connected/unavailable`
- TR-2.4: `GET /docs` 200

## Answer

- `main.py` lifespan 内含 `probe_redis()` + `close_redis()`
- `config.py` validator 在 key 缺失/占位时抛错
- 实测：Redis 未起时 `/health` 返回 `"redis":"degraded"`，服务正常启动
- `GET /docs` HTTP 200
