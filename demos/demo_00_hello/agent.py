"""
demos/00_hello/agent.py
----------------------------------------------------------------------
最小 DeepAgent 的构造逻辑。

学习重点：
  1. create_deep_agent 接收什么参数？
     - model: LLM
     - tools: 一个工具列表（空也行）
     - system_prompt: 引导 agent 行为的系统提示
  2. 为什么是 deep_agent 而不是普通 agent？
     - deep_agent 内部自动挂了 todo-list / sub-agent / filesystem 等中间件
     - 但本 demo 只用最基础的能力，其余中间件后续 demo 再展开
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from langchain_core.tools import tool

from demos._shared.llm import build_chat_model


# ---- 一个最简单的"假"工具：让 agent 有可调用的东西 ----
# 学习重点：工具就是一个普通 Python 函数，用 @tool 装饰器
# 签名（含 docstring）会被自动转成 JSON Schema 喂给 LLM
@tool
def get_current_time() -> str:
    """返回当前时间（UTC）。当用户问"现在几点"时调用。"""
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat()


SYSTEM_PROMPT = (
    "你是一个简洁的中文助手。"
    "回答要短、要准确。"
    "如果用户问时间，必须调用 get_current_time 工具，不要自己编。"
)


def build_agent() -> Any:
    """
    构造一个最小 DeepAgent。

    返回的是一个 compiled LangGraph，调用方式：
        result = agent.invoke({"messages": [("user", "你好")]})
        # result["messages"][-1].content 是最终回复
    """
    return create_deep_agent(
        model=build_chat_model(),
        tools=[get_current_time],
        system_prompt=SYSTEM_PROMPT,
    )
