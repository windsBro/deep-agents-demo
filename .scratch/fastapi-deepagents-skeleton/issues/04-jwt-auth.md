# 04-JWT 认证（注册/登录/刷新/登出）

Status: resolved
Type: task
Priority: high
Blocked by: 02, 03

## Acceptance

AC-R4, F1-F4, NF3

## Test Requirements

- TR-4.1: `/auth/register` 201 + token 对
- TR-4.2: `/auth/login` 200 + token 对
- TR-4.3: `/auth/refresh` 200 + 新 access
- TR-4.4: `/auth/logout` 后旧 refresh → 401
- TR-4.5: 密码哈希用 `pbkdf2_sha256`

## Answer

- 7 步端到端全过（register 201 / dup 409 / login 200 / me 200 / no-token 401 / refresh 200 / old-refresh 401）
- 密码哈希 `CryptContext(schemes=["pbkdf2_sha256"])`
- token 类型校验：access/refresh 不混淆
