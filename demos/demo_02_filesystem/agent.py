"""
demos/demo_02_filesystem/agent.py
----------------------------------------------------------------------
Demo 02 — 显式配置 FilesystemMiddleware

======================================================================
学习重点（重要）：
======================================================================

1. DeepAgents 0.7.x 默认已经内置 filesystem 中间件
   - demo_00 的 traceback 里能看到 `deepagents/middleware/filesystem.py`
   - 也就是说：你即使不传 middleware 参数，agent 也"有"文件工具

2. 但默认配置是"全开"——所有工具都暴露。
   生产/学习环境我们要**收紧**：
     * 白名单 tools=['ls','read_file','write_file']
     * 故意不开放 'edit_file' / 'delete' / 'execute'
       （execute 留给 demo_05 shell，edit/delete 太危险）

3. permissions 的语义：
   - FilesystemPermission.read   → 允许 read_file
   - FilesystemPermission.write  → 允许 write_file
   - FilesystemPermission.edit   → 允许 edit_file（本 demo 没开）
   本 demo 只开 read + write，故意不开 edit，让你看到"权限边界"
"""

from __future__ import annotations

from typing import Any

from deepagents import create_deep_agent
from deepagents.middleware.filesystem import (
    FilesystemMiddleware,
    FilesystemPermission,
)

from demos._shared.llm import build_chat_model


# 白名单：只开放 3 个最安全的文件工具
# 注意：'execute' / 'edit_file' / 'delete' 故意不在列表里
_ALLOWED_TOOLS = ["ls", "read_file", "write_file"]


# 权限规则：dataclass，需要 operations + paths
# operations 是 Literal['read','write'] 的列表
# paths 是 glob 模式，'/**' 表示对沙箱内所有路径生效
_PERMISSIONS = [
    FilesystemPermission(
        operations=["read", "write"],
        paths=["/**"],
        mode="allow",
    ),
]


SYSTEM_PROMPT = """你是一个会用文件系统的助手。

可用工具：
- ls：列目录
- read_file：读文件
- write_file：新建/覆盖写入文件

行为规则：
1. 当用户让你"记录"/"保存"/"写到文件"时，必须调用 write_file 把内容写进沙箱。
2. 写完后，调用 read_file 把内容读出来，向用户确认。
3. 不要自己假装写过——必须真的调用工具。
4. 简单问答不需要动文件。

输出语言：中文。
"""


def build_agent() -> Any:
    """
    构造一个"带沙箱文件能力"的 DeepAgent。

    关键区别于 demo_00/01：
      * 显式构造 FilesystemMiddleware（收紧工具集）
      * 通过 middleware=[fs_middleware] 传给 create_deep_agent
      * 这样 DeepAgents 不会再用默认的"全开"配置
    """
    fs_middleware = FilesystemMiddleware(
        tools=_ALLOWED_TOOLS,
        permissions=_PERMISSIONS,
    )

    return create_deep_agent(
        model=build_chat_model(),
        tools=[],
        system_prompt=SYSTEM_PROMPT,
        middleware=[fs_middleware],   # 显式挂载
    )
