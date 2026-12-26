# Demo 05 — Shell Access（沙箱命令执行）

> 状态：**占位**（实现留给下个 spec）

## 学习目标

DeepAgents 可以让 agent 在沙箱里跑 shell 命令。
这是从"聊天机器人"到"能干活的 agent"的关键一跃。

## 对应官方文档

- https://docs.langchain.com/oss/python/deepagents/shell

## 前置 demo

- `demo_02_filesystem`

## 关键概念

- 沙箱选择：本地 subprocess / docker / 远程
- 安全边界：白名单命令？超时？输出截断？
- 学习项目简化：用本地 subprocess，但要设超时

## 验收标准

- [ ] 让 agent "列出当前目录文件" → 调用 shell 工具 → 返回真实 ls 输出
- [ ] 让 agent "跑 python -c 'print(1+1)'" → 拿到 stdout
