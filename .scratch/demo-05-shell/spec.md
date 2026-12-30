# Spec: Demo 05 — Shell Access 沙箱命令执行

## 1. Problem

agent 需要执行命令（ls、cat、grep），但不能直接操作用户真实系统。

## 2. Solution

`FilesystemMiddleware(tools=[..., "execute"])` — 开启沙箱 shell 工具，agent 在虚拟文件系统里跑命令。

## 3. Goals

- **G1**：`agent.py` 显式启用 `execute` 工具
- **G2**：命令行演示 agent 跑 `ls` / `cat`
- **G3**：FastAPI 暴露 `POST /api/agents/05/chat`
