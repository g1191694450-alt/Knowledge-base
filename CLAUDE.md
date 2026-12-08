# Claude Code adapter

@AGENTS.md

## 边界

- `.agents/skills/` 是唯一 Skill 语义根；`.claude/skills/` 只放发现入口，不存放或修改 Skill 正文。
- 客户端 Hook 与门禁统一调用 `05-scripts/agent_guard.py`；Markdown 规则不替代可执行阻断。
- 用户级指令与自动记忆是非权威背景。汇报或写回前，以当前 checkout 和实时检查结果为准。
- 未经用户当次明确授权，不执行 commit、push 或任何外部状态变更。
