"""
demos/demo_01_todo/main.py
----------------------------------------------------------------------
命令行独立运行：`uv run python -m demos.demo_01_todo.main "你的问题"`

观察点：
  * 跑一个多步任务（默认是"对比 Python 和 JavaScript"）
  * 看最终回复是不是结构化、分点的
  * 想看到 todo 工具调用过程：把 build_agent(debug=True) 打开
"""

from __future__ import annotations

import sys

from demos.demo_01_todo.agent import build_agent


# 默认 prompt：故意设计成"必须分多步"的任务
# 这样能触发 agent 列 todo
DEFAULT_PROMPT = (
    "请对比 Python 和 JavaScript 在以下三个维度的优劣："
    "1) 学习曲线  2) 生态系统  3) 适用场景。"
    "给我一份结构化总结。"
)


def run(prompt: str) -> str:
    """同步调用 agent 并返回文本。"""
    agent = build_agent()
    result = agent.invoke({"messages": [("user", prompt)]})
    return result["messages"][-1].content


if __name__ == "__main__":
    user_prompt = " ".join(sys.argv[1:]) or DEFAULT_PROMPT
    print(f"👤 USER: {user_prompt}")
    print()
    print("🤖 AGENT:")
    print(run(user_prompt))
