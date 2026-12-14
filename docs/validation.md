# What was actually tested / 实测与兼容性

[English README](../README.md) · [中文首页](../README.zh-CN.md) · [Roadmap](roadmap.md)

Both directions passed a **human-mediated smoke test**. The records below are public summaries, not the original receipts. All inputs were synthetic.

两个方向均已通过**人工转交版**测试。下表是公开脱敏摘要，不是原始回执。测试只使用合成输入。

| Check / 检查 | Observation / 实测证据 | Limit / 不代表 |
| --- | --- | --- |
| Cloud starts / 云端发起 | The local agent wrote a fresh file. Dot read it directly through read-only Drive and checked task ID, revision, attempt, marker and values. / 本地 Agent 写新文件，Dot 通过只读 Drive 连接读正文并核对版本、尝试号、探针和结果。 | No native file event; no Dot write. / 无原生文件触发，不证明 Dot 可写。 |
| Local starts / 本地发起 | Dot read the task body from Drive, returned one correct and one deliberately incorrect calculation, then a person forwarded the review. The local agent checked and transcribed it. / Dot 读任务正文，判出一对一错；人转回后本地 Agent 核对并转录。 | Not automatic transport or an independent application rerun. / 不是自动消息传输，也不是应用真机复跑。 |
| Skill loading / Skill 加载 | Local runner first followed the Markdown, then reported native invocation of an earlier version. / 首次按文本执行，复测时本地 Agent 自报原生调用上一版。 | We did not inspect local runtime logs. Latest native load and the installer in specific clients remain unverified. / 未直接看本机运行日志；最新版原生加载、各客户端安装仍未复测。 |
| Receipt checker / 回执校验器 | Run the [matching and stale example](../dot-local-agent-handoff/references/structured-check.md). CLI tests cover identity, stale version/attempt, artifact-byte hash, matching failure, replay, conflict and malformed records. / 正反例可复跑；CLI 测了标识、旧版本/尝试号、文件字节哈希、失败回执、重放、冲突及坏输入。 | A match is not proof that the task succeeded, evidence is truthful, or a human authorized it. Duplicate checks use only the explicitly supplied records. / 匹配不等于业务成功、证据真实或已获授权；查重仅覆盖显式给出的记录。 |
| Model / 模型 | Dot may use native subagents where the actual host supports them. / 宿主能力可用时可用 Dot 原生子代理。 | These pilots did not prove any local model, reasoning mode, or subagent invocation. / 本轮不证明用了某个本地模型、推理模式或子代理。 |

**Compatibility / 兼容性：** Chat and Drive body readback were exercised. GitHub hosts this project; that does not prove its PR events or comment-writing work as a handoff adapter. The Skill follows the public Agent Skills format. A valid format, native client loading, and a complete trial are three different checks. / 聊天转交和 Drive 正文读回已经实测。仓库能发到 GitHub，不等于 PR 事件或自动评论已经适配。符合格式、客户端原生加载、完成实际交接是三件事。
