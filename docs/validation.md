# What was actually tested / 实测与兼容性

[English README](../README.md) · [中文首页](../README.zh-CN.md) · [Roadmap](roadmap.md)

Execution and delivery are different questions. Below, **historical observation**, **reproducible fixture**, **author-reported**, and **not verified** refer to different kinds of evidence. None grants a new permission.

执行和交接分别看。**历史实测、公开合成可复跑、项目方报告、未验证**是四种不同等级的证据，不构成新的授权。

## Verified or reproducible here / 有实测或可复跑材料

| Scope / 范围 | What the evidence supports / 证据支持 | What it does not support / 不代表 |
| --- | --- | --- |
| Cloud starts, human-mediated / 云端发起、人工转交 | In a synthetic historical check the local agent wrote a new file. Dot read its body through a read-only Drive connector and checked task identity, revision, attempt, marker and values. / 本地写新文件，Dot 经只读 Drive 连接读回，核对任务、修订、尝试号、探针及结果。 | No native file trigger and no Dot write. / 无原生文件触发、未证明 Dot 可写。 |
| Local starts, human-mediated / 本地发起、人工转交 | In a synthetic historical check Dot read the task body from Drive, distinguished a valid calculation from a planted error, and returned a review in chat. The person forwarded it; the local side transcribed it. / Dot 直读任务正文，在聊天指出埋错，人转回并由本地转录。 | No automatic return or independent application execution. Original receipts are not published here. / 不是自动回传，也未复跑真实应用；不发布原始回执。 |
| Envelope checker / 回执校验 | [Read-only CLI and adversarial fixtures](../dot-local-agent-handoff/references/structured-check.md): identity, stale attempts, byte hash, replay, conflicting receipts and malformed input. / 可复跑校验：标识、旧尝试、字节哈希、重复、冲突和坏输入。 | A matching envelope is not proof of success, authorship, or permission. Duplicate detection covers only the supplied history. / 匹配不是业务通过、作者身份或授权证明；查重只覆盖显式历史。 |
| Synthetic engineering / 合成开发 | [Run the public red–green example](../examples/development-handoff/) or read its [independent synthetic review](../examples/development-handoff/INDEPENDENT-REVIEW.md): deterministic baseline, real pre-fix assertion failure, a hashed Git patch, applied and rerun in an isolated checkout. The example shows stale-base rejection. / 确定基线，修复前真实断言失败，补丁按原始字节校验，在隔离副本应用并复跑，演示旧基线拦截。 | Runs on a synthetic fixture, not a private project, a specific commercial environment, a native Windows workspace, or an automated transport. / 仅证明合成行为，不证明私有项目、特定商业环境、本机 Windows 或自动传输。 |
| Skill loading / Skill 加载 | An earlier local run used the Markdown, and the local runner reported loading an earlier Skill version natively. / 早期本地测试按 Markdown 执行，后续有本地 Agent 报告原生加载早期版本。 | No direct runtime-log check, and no promise that the current Skill loads in every host. / 未直查运行日志，本版也不保证各宿主可原生加载。 |

## A real hosted development workflow, author-reported / 一个真实研发闭环，由项目方报告

The maintainers report an authorized setup where Dot read a fixed revision in a private GitHub repository, exported and checked source, ran Python and Node tests, wrote a product fix and regression tests, and provided a real Git patch after an independent challenge. A local reviewer reports independently applying or porting the patch and rerunning relevant tests. This repo publishes no private inputs, patches, runtime logs, or private acceptance evidence; the reproducible engineering evidence here is the separate synthetic example.

项目方报告曾在明确授权的环境里完成私有 GitHub 固定版本读取与源码核验、Python／Node 测试、源码修改、回归测试、独立挑战和补丁交付。本地复核方报告独立应用或移植了补丁并复跑。这里不公开任何私有输入、补丁、运行日志或私有验收证据；可供公众复跑的是独立的合成示例。

**Subagents / 子代理。** One supported Dot host was reported to use native GPT‑6.3 Astra with Persistent reasoning. This is an example configuration, not a requirement, guaranteed feature, or access/usage promise. Requested, agent-reported and runner-observed values are different; record them per invocation in [the execution record](execution-record.md), and use `UNKNOWN` when they cannot be seen. Labeling a mode does not prove task recovery.

一套受支持的 Dot 环境被报告使用原生 GPT‑6.3 Astra 与 Persistent。这只是宿主配置样例，不是本项目的要求、通用保证或额度承诺。逐次区分请求值、自报和实际可见的运行配置；无法看见写 `UNKNOWN`。模式标签不证明中断恢复。

## Not verified or enabled by this repository / 本仓库未验证或未启用

- Reading a repository does not demonstrate write access; it does not demonstrate automatic return, GitHub event reception, direct shared-folder writes, or remote launch of a local agent. / GitHub 读取不证明可写，更不证明自动回传、事件接收、直写共享目录或远程启动本地 Agent。
- An event is not a verified payload and a verified payload is not permission to apply a patch, run code, merge, or deploy. / 通知不等于收到了正确文件，收到并校验也不等于获准应用、执行、合并或部署。
- The project is a collection of formats, documentation and optional local checks, not a live transport or executor. See the staged [transport plan](transports.md). / 本项目提供格式、文档、示例和可选本地校验，不是运行中的消息渠道或执行器。
