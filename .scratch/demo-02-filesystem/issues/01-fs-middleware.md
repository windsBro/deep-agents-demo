# 01-agent.py — 显式配置 FilesystemMiddleware

Status: resolved
Type: task
Priority: high

## Acceptance

F1, AC-R1

## Test Requirements

- TR-1.1: 显式构造 FilesystemMiddleware，tools 白名单 = ['ls', 'read_file', 'write_file']
- TR-1.2: 通过 middleware=[...] 传给 create_deep_agent

## Answer

- 显式构造 FilesystemMiddleware
- 白名单故意不含 'edit_file' / 'delete' / 'execute'
- FilesystemPermission(operations=['read','write'], paths=['/**'], mode='allow')
- 踩到的坑：FilesystemPermission 是 dataclass 不是 Enum，初始代码用 `.read` 属性报错，改成 dataclass 构造后通过
