"""
demos/demo_01_todo/agent.py
----------------------------------------------------------------------
Demo 01 — 让 agent 主动用 TODO list 拆解复杂任务

======================================================================
学习重点（重要）：
======================================================================

1. 为什么 demo_00 不需要写 todo，demo_01 才需要？
   * DeepAgents 在 0.7.x 里，TODO 工具是**默认内置**的中间件能力。
     你不写任何代码，agent 就已经"有"todo 工具可用。
   * 但**有工具 ≠ 会用工具**。模型要不要主动调 todo，取决于：
     a) 任务复杂度
     b) system_prompt 是否明确引导
     c) 用户给的 prompt 是否多步

2. 本 demo 与 demo_00 的区别：
   * demo_00：1 个简单 prompt，agent 直接回文本
   * demo_01：给一个"必须分多步"的 prompt，配强引导的 system_prompt，
     观察 agent 调用 todo 工具的过程

3. 如何"看到"agent 调了 todo？
   * 最终回复里只能看到文本
   * 真正的 todo 调用过程在 messages 列表的中间
   * 本 demo 暂时不暴露完整 trace（spec 边界 N2），但你可以通过
     uvicorn 日志看到 model → tool 之间的往返

======================================================================
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent

from demos._shared.llm import build_chat_model


# 关键设计：这份 system_prompt 明确告诉 agent
# "复杂任务请先列 todo" —— 这是触发 todo 工具调用的核心
SYSTEM_PROMPT = """你是一个严谨的任务规划助手。

行为规则：
1. 当用户的请求包含两个或以上子任务、或需要分阶段完成时，你**必须**先用 todo 工具列出待办事项，再逐项完成。
2. 每完成一项，更新 todo 状态（标记为已完成）。
3. 全部完成后，再输出最终总结给用户。
4. 简单一问一答的请求（如"你好"）不需要列 todo，直接回答即可。

输出语言：中文。回答风格：简洁、有结构、分点。
"""


def build_agent() -> Any:
    """
    构造一个会主动规划的 DeepAgent。

    与 demo_00 的区别：
      - 不传额外 tools —— 因为 todo 是默认内置的，不需要手动加
      - system_prompt 重点引导"复杂任务先列 todo"
    """
    return create_deep_agent(
        model=build_chat_model(),
        tools=[],                 # 不额外加工具，让 todo 等内置工具自己发挥
        system_prompt=SYSTEM_PROMPT,
    )
