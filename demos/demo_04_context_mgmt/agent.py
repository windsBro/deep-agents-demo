"""
demos/demo_04_context_mgmt/agent.py
----------------------------------------------------------------------
Demo 04 — Context Management 长对话自动总结

======================================================================
学习重点：
======================================================================

1. 问题：聊久了 messages 越积越多，每轮 LLM 调用都要发全部 → token 爆炸
2. 解法：SummarizationMiddleware 自动把旧消息压成 summary
3. 触发：当 messages 条数或 token 数超过阈值时自动触发
4. 保留：keep=("messages", 20) 表示最近 20 条消息保留原样，更早的压成一段
5. 用户无感：agent 自己知道"我在跟一个长期任务"，不会因为压缩而失忆
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.filesystem import (
    FilesystemMiddleware,
    FilesystemPermission,
)
from deepagents.middleware.summarization import create_summarization_middleware

from demos._shared.llm import build_chat_model


SYSTEM_PROMPT = """你是一个长期任务助手。

行为规则：
1. 用户会跟你多轮对话，你要记住之前聊过的内容
2. 如果用户问"我刚才说了什么"，你要能答出来
3. 输出语言：中文
"""


def build_agent() -> Any:
    """构造带自动总结能力的 agent。"""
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

    # create_summarization_middleware 用默认配置即可（keep 由内部默认值控制）
    sum_mw = create_summarization_middleware(
        model=model,
        backend=backend,
    )

    return create_deep_agent(
        model=model,
        tools=[],
        system_prompt=SYSTEM_PROMPT,
        middleware=[fs_mw, sum_mw],
    )
