# Spec: Demo 06 — Human-in-the-loop 工具调用前审批

## 1. Problem

agent 自动调工具时，有些动作（写文件、删数据）危险，需要人先审一下。

## 2. Solution

`interrupt_on={"tool_name": True}` — agent 调到这个工具时**暂停**，等人类 approve/reject，再继续。

## 3. Goals

- **G1**：`agent.py` 用 `interrupt_on={"write_file": True}`
- **G2**：命令行演示"agent 暂停 → 人 approve → agent 继续"
- **G3**：FastAPI 暴露 `POST /api/agents/06/chat`（首聊触发暂停）+ `POST /api/agents/06/resume`（人审批后继续）

## 4. Non-goals

- **N1**：不实现前端 UI（命令行 + Swagger 演示）
