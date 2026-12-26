"""
demos/demo_02_filesystem/main.py
----------------------------------------------------------------------
命令行独立运行：`uv run python -m demos.demo_02_filesystem.main "你的问题"`

观察点：
  * 默认 prompt 让 agent 把"今天的学习笔记"写到 notes.md，再读出来确认
  * 看最终回复里是否能看到 agent 调用了 write_file + read_file
"""

from __future__ import annotations

import sys

from demos.demo_02_filesystem.agent import build_agent


# 默认 prompt：故意触发 write_file → read_file 工具链
DEFAULT_PROMPT = (
    "请把以下内容写进沙箱里的 notes.md："
    "'今天学习了 DeepAgents 的文件系统能力，知道了 write_file 和 read_file 两个工具。'"
    "写完后读出来确认内容正确。"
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
