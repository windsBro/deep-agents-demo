"""
demos/demo_08_memory/main.py
----------------------------------------------------------------------
命令行演示：uv run python -m demos.demo_08_memory.main
"""

from __future__ import annotations

from demos.demo_08_memory.agent import build_agent


def run(message: str) -> str:
    agent = build_agent()
    result = agent.invoke({"messages": [("user", message)]})
    return result["messages"][-1].content


if __name__ == "__main__":
    # 第 1 轮：告诉 agent 我的偏好
    msg1 = "我叫张三，我喜欢用 Python 编程"
    print(f"👤 USER: {msg1}")
    print("🤖 AGENT:")
    print(run(msg1))
    print()

    # 第 2 轮：问它还记不记得（注意：这里没传 thread_id，靠 MemoryMiddleware 持久化）
    msg2 = "我叫什么名字？我喜欢用什么语言编程？"
    print(f"👤 USER: {msg2}")
    print("🤖 AGENT:")
    print(run(msg2))
