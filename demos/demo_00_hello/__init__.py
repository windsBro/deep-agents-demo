"""
demos/00_hello/__init__.py
----------------------------------------------------------------------
Demo 00 — Hello DeepAgent
======================================================================

学习目标（对应官方 Quickstart）：
  * 用 `create_deep_agent` 构造一个最小可用 agent
  * 理解 agent = (model + tools + system_prompt) 的最小骨架
  * 知道如何 invoke 并拿到文本响应

对应官方文档：
  https://docs.langchain.com/oss/python/deepagents/quickstart

这个 demo 的边界：
  * 只用 1 个"假"工具（返回固定字符串），不调真实 LLM 联网
  * 但仍走 OpenAI 兼容协议（默认 DeepSeek），能看到真实模型输出
"""

from demos._shared.llm import build_chat_model  # noqa: F401  — 复用 LLM 构造

from .agent import build_agent  # noqa: F401
