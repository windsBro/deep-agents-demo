# 05-端到端冒烟

Status: resolved
Type: task
Priority: high
Blocked by: 01, 02, 03, 04

## Acceptance

AC-R1, AC-R2, AC-R4

## Evidence

- ✅ 端到端跑通：换模型 `deepseek/deepseek-v4.1-flash-1214` + `temperature=1.0` 后完整跑通
- ✅ 主 agent 自动委派：用户 prompt 触发两次 task 工具调用，分别派给 code_reviewer 和 doc_writer
- ✅ 两个子 agent 独立产出：code_reviewer 给了性能/安全/可读性分析，doc_writer 给了目的/用法/示例/注意事项
- ✅ 主 agent 综合：最后输出"建议的下一步"作为汇总
- 踩坑沉淀：
  - 免费 `qiniu/conatus-free` QPS 扛不住"主 agent + 2 子 agent"多次调用
  - `kimi-k3.1-pro-highspeed` 强制 temperature=1（之前 0.0 报 400）
  - `kimi-k3.1-pro-highspeed` 仍有 RPM 限流
  - 最终 `deepseek/deepseek-v4.1-flash-1214` 是最稳选择
