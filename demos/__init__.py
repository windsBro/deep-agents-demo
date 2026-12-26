"""
demos/__init__.py
----------------------------------------------------------------------
demos 包：DeepAgents 官方文档的逐步跟学。

目录约定：
  demos/
    00_hello/         ← 你在这里（最小 agent）
    01_todo/          ← TODO 计划 + recitation
    02_filesystem/     ← 沙箱文件读写
    ...

每个 demo 目录都提供两个入口：
  1. build_agent() -> 可被 FastAPI / 其他 demo 复用
  2. main.py       -> 可 `python -m demos.NN_xxx.main "prompt"` 独立跑
"""
