"""
demos/demo_05_shell/agent.py
----------------------------------------------------------------------
Demo 05 — Shell Access 沙箱命令执行

======================================================================
学习重点：
======================================================================

1. FilesystemMiddleware 的 tools 列表加 "execute" 就开启沙箱 shell
2. agent 可以在虚拟文件系统里跑 ls / cat / grep 等命令
3. 命令不会操作用户真实系统——全在沙箱 backend 里
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.filesystem import (
    FilesystemMiddleware,
    FilesystemPermission,
)

from demos._shared.llm import build_chat_model


SYSTEM_PROMPT = """你是一个命令行助手。

行为规则：
1. 用户让你跑命令时，用 execute 工具执行
2. 输出语言：中文
"""


def build_agent() -> Any:
    """构造带沙箱命令执行能力的 agent。"""
    backend = FilesystemBackend()
    model = build_chat_model()

    fs_mw = FilesystemMiddleware(
        backend=backend,
        # 关键：tools 列表加 "execute" 就开启沙箱 shell
        tools=["ls", "read_file", "write_file", "execute"],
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
    )
