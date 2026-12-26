# Demo 02 — Filesystem 沙箱

> 状态：**占位**（实现留给下个 spec）

## 学习目标

DeepAgents 给 agent 一个**虚拟文件系统**：可以 read / write / edit / search。
这让 agent 能把长工具输出"卸载"到磁盘，避免上下文爆炸。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/filesystem

## 前置 demo

- `demo_01_todo`

## 关键概念

- 沙箱默认在 `.deepagents_fs/` 之类的目录
- 工具：`read_file` / `write_file` / `edit_file` / `search_files` / `list_directory`
- 权限：`FilesystemPermission.read` / `edit` / `write`

## 验收标准

- [ ] 让 agent "把刚才的回答写到 notes.md"，然后真的在沙箱里能看到文件
- [ ] 观察长输出如何被自动卸载
