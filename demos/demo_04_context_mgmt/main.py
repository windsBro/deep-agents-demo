"""
demos/demo_04_context_mgmt/main.py
----------------------------------------------------------------------
命令行独立运行：`uv run python -m demos.demo_04_context_mgmt.main "你的问题"`

观察点：
  * 多轮对话模拟：第一条说"我叫张三"，第二条问"我叫什么"
  * 如果 agent 能记住"张三"，说明 context management 工作正常
"""

from __future__ import annotations

import sys

from demos.demo_04_context_mgmt.agent import build_agent


def run(messages: list[tuple[str, str]]) -> str:
    """
    多轮对话：messages = [("user", "你好我叫张三"), ("user", "我叫什么?")]
    """
    agent = build_agent()
    # DeepAgents 支持传入完整的 messages 列表做多轮
    result = agent.invoke({"messages": messages})
    return result["messages"][-1].content


if __name__ == "__main__":
    # 多轮对话模拟
    turns = [
        ("user", "你好，我叫张三，我在学 Python。"),
        ("user", "我刚才说我叫什么？我在学什么语言？"),
    ]
    for role, content in turns:
        print(f"👤 {role}: {content}")
    print()
    print("🤖 AGENT:")
    print(run(turns))
