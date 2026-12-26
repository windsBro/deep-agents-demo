# 01-agent.py — 定义 2 个子 agent + 挂载 SubAgentMiddleware

Status: in_progress
Type: task
Priority: high

## Acceptance

F1, F2, AC-R1

## Test Requirements

- TR-1.1: `code_reviewer` SubAgent 含 name/description/system_prompt
- TR-1.2: `doc_writer` SubAgent 含 name/description/system_prompt
- TR-1.3: `SubAgentMiddleware(backend=..., subagents=[...])` 显式构造
- TR-1.4: 通过 `middleware=[fs, sub]` 传给 create_deep_agent（复用 demo_02 的 fs 中间件）

## Answer

- 踩坑 1：SubAgent 不是只需 name+description，**还必须显式指定 model 和 tools**（库的硬约束，错了会 ValueError）
- 踩坑 2：SubAgentMiddleware 需要显式 backend（用 FilesystemBackend()）
- 主 agent 已能走到 _run_subagent（栈里有证据）→ 委派机制已打通
- 最终冒烟因 qnaigc 免费模型限流（429）失败：主 agent + 2 子 agent 至少 3 次 LLM 调用，免费 QPS 扛不住
