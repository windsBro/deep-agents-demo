"""
demos/demo_03_subagents/main.py
----------------------------------------------------------------------
命令行独立运行：`uv run python -m demos.demo_03_subagents.main "你的问题"`

观察点：
  * 默认 prompt 故意设计成"先 review 再写文档"——主 agent 必须分两次委派
  * 看最终回复里是否能看到 code_reviewer 和 doc_writer 两个子 agent 的产出
"""

from __future__ import annotations

import sys

from demos.demo_03_subagents.agent import build_agent


# 默认 prompt：故意同时触发两个子 agent
DEFAULT_PROMPT = (
    "这段 Python 代码需要 review，然后再为它写一份用法文档：\n"
    "\n"
    "```python\n"
    "def add(a, b):\n"
    "    return a + b\n"
    "```\n"
    "\n"
    "请先委派 code_reviewer 给出 review 意见，再委派 doc_writer 写用法文档。"
)


def run(prompt: str) -> str:
    agent = build_agent()
    result = agent.invoke({"messages": [("user", prompt)]})
    return result["messages"][-1].content


if __name__ == "__main__":
    user_prompt = " ".join(sys.argv[1:]) or DEFAULT_PROMPT
    print(f"👤 USER: {user_prompt}")
    print()
    print("🤖 AGENT:")
    print(run(user_prompt))
