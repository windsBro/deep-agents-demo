"""
demos/_shared/llm.py
----------------------------------------------------------------------
统一构造 ChatOpenAI 实例（OpenAI 兼容协议 → 默认指向 DeepSeek）。

为什么抽出共享：
  * 9 个 demo 都会用同样的 model 配置
  * 一处改 base_url / model，全部 demo 同步生效
"""

from __future__ import annotations

from functools import lru_cache

from langchain_openai import ChatOpenAI

from app.core.config import settings


@lru_cache
def build_chat_model() -> ChatOpenAI:
    """
    构造一个 ChatOpenAI 实例（lru_cache 保证全局只构造一次）。

    关键参数：
      base_url —— OpenAI 兼容端点，默认 DeepSeek
      api_key  —— 从 .env 读
      model    —— 默认 deepseek-chat
    """
    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
        # 注意：kimi-k3.1-pro / deepseek-v4 等模型强制 temperature=1
        # 如果换其他模型（如 deepseek-chat 官方版），可以改回 0.0
        temperature=1.0,
        timeout=60,
    )
