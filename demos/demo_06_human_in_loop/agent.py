"""
demos/demo_06_human_in_loop/agent.py
----------------------------------------------------------------------
Demo 06 — Human-in-the-loop 工具调用前审批

======================================================================
学习重点：
======================================================================

1. 问题：agent 自动调危险工具（写文件、删数据）时，没人审就执行了
2. 解法：interrupt_on={"工具名": True} → agent 调到这个工具时**暂停**
3. 暂停状态：通过 checkpointer 保存（MemorySaver）
4. 恢复：人 approve 后用 Command(resume=...) 让 agent 继续

关键点：
- HITL 必须配 checkpointer，否则暂停状态会丢
- interrupt_on 是 create_deep_agent 的参数，不是 middleware
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.filesystem import (
    FilesystemMiddleware,
    FilesystemPermission,
)
from langgraph.checkpoint.memory import MemorySaver

from demos._shared.llm import build_chat_model


SYSTEM_PROMPT = """你是一个文件助手。

行为规则：
1. 用户让你写文件时，你就写
2. 输出语言：中文
"""


def build_agent() -> Any:
    """构造带 HITL 审批能力的 agent。"""
    backend = FilesystemBackend()
    model = build_chat_model()

    fs_mw = FilesystemMiddleware(
        backend=backend,
        tools=["ls", "read_file", "write_file"],
        permissions=[
            FilesystemPermission(
                operations=["read", "write"],
                paths=["/**"],
                mode="allow",
            )
        ],
    )

    return create_deep_agent(
        model=model,
        tools=[],
        system_prompt=SYSTEM_PROMPT,
        middleware=[fs_mw],
        # 关键：write_file 工具调用前必须暂停等人类审批
        interrupt_on={"write_file": True},
        # HITL 必须配 checkpointer，否则暂停状态丢失
        checkpointer=MemorySaver(),
    )
