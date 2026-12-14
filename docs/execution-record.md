# Execution record / 子任务执行记录

Add one row per actual invocation. Do not write one model setting for the whole workflow.  
每次实际调用记一行。别把主会话的模型填成全链路的模型。

| Invocation ID / 调用号 | Type / 调用类型 | Requested model / mode | Actual model / mode | Evidence / 证据 | Status / 状态 |
| --- | --- | --- | --- | --- | --- |
| DEMO-01 | dot-native-subagent | GPT-6.3 Astra / Persistent | UNKNOWN / UNKNOWN | not available / 无实际运行记录 | NOT_RUN |
| DEMO-02 | local-skill-invocation | not requested / not requested | UNKNOWN / UNKNOWN | agent-reported / 本地回执自报 | PASS (Skill invocation only / 仅 Skill 调用) |
| DEMO-03 | dot-readback | not requested / not requested | UNKNOWN / UNKNOWN | reviewer-observed / 复核方读到正文 | PASS (readback only / 仅读回) |

These rows are examples, not raw pilot logs.  
以上为字段示例，不是实测原始记录。

- **Type:** Distinguish the coordinating Dot, a Dot-native subagent, a local agent, and its Skill invocation. A hosted job or a separate ChatGPT, Work, or Codex thread is not a Dot-native subagent. / 区分主 Dot、Dot 自己的子代理、本地 Agent 和本地 Skill 工具调用；独立的 ChatGPT、Work 或 Codex 会话不等同于 Dot 子代理。
- **Actual model and mode:** Record the runner metadata if shown. If you only have an agent’s account of it, label it `agent-reported`. If no source reports it, use `UNKNOWN`. If unavailable, record `BLOCKED` or record the actual fallback and its approval. Never substitute the desired configuration. / 有运行元数据就据实记录；只有 Agent 自报就标为自报；没证据写 `UNKNOWN`。不可用就记阻塞，或记录经允许的实际替代配置，不把请求值当成实测值。
- **Evidence:** Keep task ID, revision, attempt and artifact identity alongside the record. If using logs, share only the minimum redacted evidence with an authorized reviewer. / 与任务号、修订、尝试号及产物标识一并保存。日志只给有权复核的人看必要的脱敏片段。
- **Persistence:** A mode label is not a recovery test. For recovery, log a real interruption, the input version, and what was still pending before and after resuming. / 模式标签不证明中断能恢复；验证恢复需要记录真实中断、输入版本及续接前后的未完成事项。
