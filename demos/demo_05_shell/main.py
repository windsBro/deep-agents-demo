"""
demos/demo_05_shell/main.py
----------------------------------------------------------------------
命令行演示：uv run python -m demos.demo_05_shell.main
"""

from __future__ import annotations

from demos.demo_05_shell.agent import build_agent


def run(message: str) -> str:
    agent = build_agent()
    result = agent.invoke({"messages": [("user", message)]})
    return result["messages"][-1].content


if __name__ == "__main__":
    # 演示：让 agent 跑 ls 看沙箱里有什么
    msg = "帮我执行 ls 命令，看看当前目录下有什么文件"
    print(f"👤 USER: {msg}")
    print()
    print("🤖 AGENT:")
    print(run(msg))
