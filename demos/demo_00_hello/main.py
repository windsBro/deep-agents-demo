"""
demos/00_hello/main.py
----------------------------------------------------------------------
独立运行入口：`python -m demos.00_hello.main "你好"`

这样在不依赖 FastAPI 的情况下也能验证 agent 是否工作，
跟官方 Quickstart 的 notebook 用法对齐。
"""

from __future__ import annotations

import sys

from demos.demo_00_hello.agent import build_agent


def run(prompt: str) -> str:
    """同步调用 agent 并返回文本。"""
    agent = build_agent()
    result = agent.invoke(
        {"messages": [("user", prompt)]},
    )
    # LangGraph 返回 messages 列表，最后一条是 assistant 的回复
    return result["messages"][-1].content


if __name__ == "__main__":
    # 从命令行参数读 prompt；没传就用默认值
    user_prompt = " ".join(sys.argv[1:]) or "你好，介绍一下你自己"
    print(f"👤 USER: {user_prompt}")
    print()
    reply = run(user_prompt)
    print(f"🤖 AGENT: {reply}")
