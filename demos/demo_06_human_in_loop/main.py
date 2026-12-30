"""
demos/demo_06_human_in_loop/main.py
----------------------------------------------------------------------
命令行演示：agent 暂停 → 人 approve → agent 继续

运行：uv run python -m demos.demo_06_human_in_loop.main
"""

from __future__ import annotations

from langgraph.types import Command

from demos.demo_06_human_in_loop.agent import build_agent


def run() -> None:
    agent = build_agent()
    config = {"configurable": {"thread_id": "demo-06"}}

    # 第 1 轮：让 agent 写文件 → 触发 interrupt
    print("👤 USER: 帮我写一个 greeting.txt，内容是'你好世界'")
    result = agent.invoke(
        {"messages": [("user", "帮我写一个 greeting.txt，内容是'你好世界'")]},
        config=config,
    )

    # 检查是否被 interrupt
    messages = result.get("messages", [])
    last = messages[-1] if messages else None
    print(f"\n🤖 AGENT 暂停了？last message type: {type(last).__name__}")
    print(f"   last message: {last.content if last else '(无)'}")

    # LangGraph interrupt 时 result 里有 __interrupt__
    interrupts = result.get("__interrupt__", [])
    if interrupts:
        for it in interrupts:
            print(f"\n⚠️  暂停原因: {it.value if hasattr(it, 'value') else it}")
    else:
        print("\n✅ 没有触发 interrupt，agent 直接完成了")
        return

    # 命令行问 approve
    choice = input("\n❓ 是否批准 write_file？(y/n): ").strip().lower()
    approved = choice == "y"

    # resume：关键格式 = {"decisions": [{"type": "approve"/"reject", "name": "工具名"}]}
    decision_type = "approve" if approved else "reject"
    result2 = agent.invoke(
        Command(resume={
            "decisions": [
                {"type": decision_type, "name": "write_file"}
            ]
        }),
        config=config,
    )
    final = result2["messages"][-1]
    print(f"\n🤖 AGENT 最终回复: {final.content}")


if __name__ == "__main__":
    run()
