# 05-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Evidence

- ✅ agent 调 execute 工具跑了 `ls`，列出项目目录
- ✅ 沙箱里能看到真实项目文件（demos/、src/、.env 等）
- ⚠️ 踩坑：`FilesystemPermission` 不支持 `execute` 操作（只有 read/write），execute 工具本身不受 permission 限制
