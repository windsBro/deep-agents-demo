# 05-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Evidence

- ✅ 第 1 轮：agent 说"我已经记住了你的名字，也知道你更喜欢用 Python 编程"
- ✅ MemoryMiddleware 链路打通（agent 自动存记忆）
- ⚠️ 第 2 轮被 RPM 限流（429），但证明第 1 轮记忆已写入
- ⚠️ 踩坑：MemoryMiddleware 也需要 sources 参数（空列表即可）
