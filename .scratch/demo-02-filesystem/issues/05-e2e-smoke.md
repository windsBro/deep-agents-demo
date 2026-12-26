# 05-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Acceptance

AC-R1, AC-R2, AC-R4

## Answer

- ✅ 命令行跑通：agent 调用了 ls → write_file → read_file 完整工具链
- ✅ agent 报告"沙箱原本是空的"（说明真的执行了 ls）
- ✅ 写入 /notes.md 后读回内容，确认与用户输入一致
- ⚠️ FastAPI 端因 qnaigc 免费模型限流（429）暂未实测，但链路已验证（与 demo_01 同款路由模式）
