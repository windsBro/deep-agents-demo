"""
demos/demo_03_subagents/agent.py
----------------------------------------------------------------------
Demo 03 — Sub-agents 子 agent 委派

======================================================================
学习重点（重要）：
======================================================================

1. 为什么需要子 agent？
   主 agent 一个人既要 review 代码、又要写文档，对话上下文会被污染——
   review 时的细节（性能瓶颈、安全漏洞）和写文档时的细节（用法示例）
   混在同一段历史里，越聊越乱。

2. 子 agent 的本质：上下文隔离的"专职工人"
   - 每个子 agent 有独立的对话历史
   - 主 agent 调用 task 工具，把任务派给某个子 agent
   - 主 agent 只看子 agent 返回的最终结果，不看中间过程
   - 主 agent 因此保持"全局调度者"角色

3. 怎么挂载？
   - 定义 SubAgent（TypedDict）：name + description + system_prompt
   - 显式构造 SubAgentMiddleware(backend=..., subagents=[...])
   - 通过 middleware=[fs_mw, sub_mw] 传给 create_deep_agent

4. 主 agent 怎么知道该委派给谁？
   - 靠 SubAgent.description 字段（这是关键！）
   - 主 agent 会读每个子 agent 的 description，匹配任务类型
   - 所以 description 必须写得"能被模型读懂"，不是给人看的
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from deepagents.middleware.filesystem import (
    FilesystemMiddleware,
    FilesystemPermission,
)
from deepagents.middleware.subagents import SubAgent, SubAgentMiddleware

from demos._shared.llm import build_chat_model


# ----------------------------------------------------------------------
# 子 agent 1：代码 reviewer
# ----------------------------------------------------------------------
# description 是给主 agent 看的"岗位描述"——它要靠这个字段判断
# 什么时候该把任务派给这个子 agent
CODE_REVIEWER: SubAgent = {
    "name": "code_reviewer",
    "description": (
        "当任务是 review / 分析 / 评估一段代码时委派给我。"
        "我会从性能、安全、可读性三个维度给出结构化意见。"
    ),
    "system_prompt": (
        "你是一个严格的代码 reviewer。\n"
        "收到一段代码后，必须从三个维度输出：\n"
        "1. 性能：有没有不必要的循环/IO/内存拷贝\n"
        "2. 安全：有没有注入/越权/敏感信息泄漏\n"
        "3. 可读性：命名/拆分/注释是否清晰\n"
        "每个维度给出 1-3 条具体意见，不要泛泛而谈。\n"
        "输出语言：中文。"
    ),
    # 每个子 agent 必须显式指定 model + tools（库的硬约束）
    "model": build_chat_model(),
    "tools": [],   # 子 agent 不需要额外工具（沙箱由 fs_mw 提供）
}


# ----------------------------------------------------------------------
# 子 agent 2：文档 writer
# ----------------------------------------------------------------------
DOC_WRITER: SubAgent = {
    "name": "doc_writer",
    "description": (
        "当任务是写 / 生成 / 补一份用法文档、README 或使用说明时委派给我。"
        "我会按目的、用法、示例三段式输出。"
    ),
    "system_prompt": (
        "你是一个简洁的技术文档 writer。\n"
        "收到一段代码或功能描述后，输出结构固定为：\n"
        "1. ## 目的：一句话说明它解决什么问题\n"
        "2. ## 用法：3-5 步可执行的最小示例\n"
        "3. ## 示例：一个完整的输入/输出片段\n"
        "不要写废话，不要复述代码。\n"
        "输出语言：中文。"
    ),
    "model": build_chat_model(),
    "tools": [],
}


# ----------------------------------------------------------------------
# 主 agent 的 system_prompt
# ----------------------------------------------------------------------
# 关键：告诉主 agent "你有哪些子 agent 可用"，并引导它主动委派
MAIN_SYSTEM_PROMPT = """你是一个调度型主 agent。

你有两个专职子 agent 可用：
- code_reviewer：适合 review / 分析代码
- doc_writer：适合写用法文档

行为规则：
1. 拿到任务后，先判断是该自己做，还是该委派给子 agent
2. 如果任务包含"review"或"分析代码"，必须调用 code_reviewer
3. 如果任务包含"写文档"或"用法说明"，必须调用 doc_writer
4. 如果任务同时包含两者（如"先 review 再写文档"），分两次委派
5. 子 agent 返回结果后，你要综合两份结果，给用户最终汇总

输出语言：中文。
"""


def build_agent() -> Any:
    """
    构造一个"能委派子 agent"的主 agent。

    关键组合：
      * FilesystemMiddleware：让子 agent 也有沙箱能力（复用 demo_02 的配置）
      * SubAgentMiddleware：注册 code_reviewer + doc_writer 两个子 agent
    """
    backend = FilesystemBackend()

    fs_mw = FilesystemMiddleware(
        backend=backend,
        tools=["ls", "read_file", "write_file"],
        permissions=[
            FilesystemPermission(
                operations=["read", "write"],
                paths=["/**"],
                mode="allow",
            )
        ],
    )

    sub_mw = SubAgentMiddleware(
        backend=backend,
        subagents=[CODE_REVIEWER, DOC_WRITER],
    )

    return create_deep_agent(
        model=build_chat_model(),
        tools=[],
        system_prompt=MAIN_SYSTEM_PROMPT,
        middleware=[fs_mw, sub_mw],   # 两个中间件都挂上
    )
