"""
demos/demo_08_memory/agent.py
----------------------------------------------------------------------
Demo 08 — Persistent Memory 跨会话记忆

======================================================================
学习重点：
======================================================================

1. MemoryMiddleware 让 agent 自动存关键信息到持久化存储
2. 下次对话时 agent 能读回来（不是靠 checkpointer 的 thread_id）
3. 用 FilesystemBackend 存到沙箱文件系统
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.memory import MemoryMiddleware

from demos._shared.llm import build_chat_model


SYSTEM_PROMPT = """你是一个长期助手。

你有记忆能力：
- 重要信息自动存到 memory
- 下次对话时自动读取之前的记忆

输出语言：中文。
"""


def build_agent() -> Any:
    """构造带持久记忆的 agent。"""
    backend = FilesystemBackend()
    model = build_chat_model()

    memory_mw = MemoryMiddleware(
        backend=backend,
        sources=[],  # 空列表：用默认 memory 目录
    )

    return create_deep_agent(
        model=model,
        tools=[],
        system_prompt=SYSTEM_PROMPT,
        middleware=[memory_mw],
    )
