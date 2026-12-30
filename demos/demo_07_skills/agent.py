"""
demos/demo_07_skills/agent.py
----------------------------------------------------------------------
Demo 07 — Skills 按需加载的可复用行为

======================================================================
学习重点：
======================================================================

1. SkillsMiddleware 让 agent 有一堆"可复用技能"
2. 但 skill 不自动加载——agent 调 load_skill("xxx") 才读进来
3. 这样省 context（不需要的 skill 不占窗口）

Skill 格式：(name, description) 元组列表
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.skills import SkillsMiddleware

from demos._shared.llm import build_chat_model


SYSTEM_PROMPT = """你是一个助手。

你有一些可复用技能，需要时用 load_skill 工具加载。
输出语言：中文。
"""


def build_agent() -> Any:
    """构造带 skills 能力的 agent。"""
    backend = FilesystemBackend()
    model = build_chat_model()

    # 定义两个 skill：name + description
    # agent 看到 description 后，决定要不要 load_skill("email_writer")
    skills_mw = SkillsMiddleware(
        backend=backend,
        sources=[
            (
                "email_writer",
                "写专业邮件：开头称呼、正文分段、结尾敬语。用户让你写邮件时用这个技能。",
            ),
            (
                "code_formatter",
                "格式化代码：统一缩进、去掉多余空行、加注释。用户让你整理代码时用这个技能。",
            ),
        ],
    )

    return create_deep_agent(
        model=model,
        tools=[],
        system_prompt=SYSTEM_PROMPT,
        middleware=[skills_mw],
    )
