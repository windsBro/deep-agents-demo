"""
demos/demos_router.py
----------------------------------------------------------------------
聚合所有已实现 demo 的 router，挂到 /api/agents/ 下。

新增 demo 时只需在本文件的 DEMO_REGISTRY 里加一行：
    ("00", "demos.00_hello.router"),
    ("01", "demos.01_todo.router"),
    ...

未实现的 demo 不加入 registry（避免 import 错误拖垮整个 app）。
"""

from __future__ import annotations

import importlib

from fastapi import APIRouter


# (demo 编号, router 模块路径)
# 只放已经实现的 demo
DEMO_REGISTRY: list[tuple[str, str]] = [
    ("00", "demos.demo_00_hello.router"),
    ("01", "demos.demo_01_todo.router"),
    ("02", "demos.demo_02_filesystem.router"),
    ("03", "demos.demo_03_subagents.router"),
    ("04", "demos.demo_04_context_mgmt.router"),
    ("05", "demos.demo_05_shell.router"),
    ("06", "demos.demo_06_human_in_loop.router"),
    ("07", "demos.demo_07_skills.router"),
    ("08", "demos.demo_08_memory.router"),
]


def build_agents_router() -> APIRouter:
    """构造聚合 router。每个 demo 的 router 挂在 /NN/ 前缀下。"""
    root = APIRouter()

    for demo_id, module_path in DEMO_REGISTRY:
        try:
            module = importlib.import_module(module_path)
        except ImportError as e:
            # 未实现或依赖缺失的 demo 直接跳过，不阻塞其他 demo
            import logging
            logging.getLogger(__name__).warning(
                "demo %s skipped: %s", demo_id, e
            )
            continue

        # 每个 demo 挂在 /00, /01, ... 前缀下
        root.include_router(module.router, prefix=f"/{demo_id}", tags=[f"demo-{demo_id}"])

    return root
