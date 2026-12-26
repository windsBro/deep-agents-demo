# 05-Redis 限流与软降级

Status: resolved
Type: task
Priority: medium
Blocked by: 02

## Acceptance

AC-R7, NF6

## Test Requirements

- TR-5.1: Redis 启动 PING 失败 → `settings.redis_available = False`，服务继续
- TR-5.2: Redis 不可用时黑名单走内存 set()
- TR-5.3: 业务调用方只读 `settings.redis_available`，不直接 try/except

## Answer

- 实测：Redis 未起时 uvicorn 正常启动，`/health` 显示 `"redis":"degraded"`
- 实测：refresh 一次性失效在内存黑名单路径下工作（旧 refresh 第二次 401）
- `token_blacklist.py` 内部按 `redis_available` 自动选 Redis/内存
- 注：限流中间件未强制实现（避免过度设计），降级路径已被黑名单覆盖验证
