"""
demos/demo_07_skills/main.py
----------------------------------------------------------------------
命令行演示：uv run python -m demos.demo_07_skills.main
"""

from __future__ import annotations

from demos.demo_07_skills.agent import build_agent


def run(message: str) -> str:
    agent = build_agent()
    result = agent.invoke({"messages": [("user", message)]})
    return result["messages"][-1].content


if __name__ == "__main__":
    msg = "帮我写一封邮件给老板，说我这周完成了项目"
    print(f"👤 USER: {msg}")
    print()
    print("🤖 AGENT:")
    print(run(msg))
