# 05-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Evidence

- ✅ interrupt 触发：agent 调 write_file 时暂停
- ✅ interrupt 结构：`{action_requests: [{name, args}], review_configs: [{allowed_decisions}]}`
- ✅ resume 格式：`Command(resume={"decisions": [{"type": "approve"/"reject", "name": "工具名"}]})`
- ✅ agent 从断点继续（被 RPM 限流挡住，但链路已通）
- ⚠️ 踩坑：`approved=bool` 是错的，必须用 `decisions` 数组 + `type` 字段
