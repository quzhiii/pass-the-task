# Pass the Task｜把任务接过去

[English](README.md) · 简体中文

**一个 Agent 修好问题，另一个拿同一版代码、补丁和测试，自己再跑一遍。**

**云端 ChatGPT Dot** 和**本地 Agent** 都能发起任务。谁来写代码、跑测试，谁来独立复核，看哪边有需要的工具、材料和你的授权。最后要不要采用，由你决定。

两边交接的是**一张任务单、一份固定版本的输入、一份能核对的回执**。这里有 Markdown 模板、可选的 Skill 和离线样例。在两个对话间复制一段文字就能试。不用远控电脑，仓库也不提供 Agent 运行环境或写入权限。

[先看架构](#协作全景) · [不安装，直接试](#不安装直接试) · [技术路线图](#技术路线图) · [可选：复跑公开样例](#公开演示验证的是交接流程) · [实测记录](docs/validation.md)

![你授权并转交材料，云端 Dot 和本地 Agent 都能开发、测试、复核。](docs/diagrams/handoff-strip.svg)

## 协作全景

![两条人工转交示例：本地发起、Dot 修复、本地复跑；或 Dot 发起、本地修复、Dot 复跑。](docs/diagrams/roles.svg)

**做事和送件，是两条链路。** 下图展示开发与复验需要交接哪些材料；任务在哪边完成、文件怎么送、能不能自动收，都要各自验证。

![开发交接：设定任务和版本，在隔离副本修复和测试，转交补丁和回执，由另一方独立复跑。](docs/diagrams/development-loop.svg)

交接时可以标明这次要做什么。下面四种模式按需选用，写上名称不会自动获得权限。

| 模式 | 应该交回什么 |
| --- | --- |
| `review` 复核 | 只读已有材料，说明哪些结论有证据、还缺什么。 |
| `develop` 开发 | 在获准的工作区改代码，交回 Git 补丁、能复现问题的测试、修复前后的结果。 |
| `execute` 执行 | 按授权运行指定检查或操作应用，记录环境、结果和失败项，不改源码。 |
| `verify` 复验 | 另取同一版输入和候选补丁独立复跑，单独交回执。跑不了就写原因。 |

代码用完整 Git 提交号，文件用 SHA-256 固定版本。一个工作区只留一个写入方。版本不对就停。读了开发者的测试日志，算**复核证据**，不算独立复跑。详见[开发交接协议](dot-local-agent-handoff/references/development-protocol.md)和[协作架构](docs/architecture.md)。

## 不安装，直接试

1. **选一个手头的小任务。** 例如：「本地 Agent 说这次修复已经通过，但我想让另一边确认，它测的是不是我准备合入的那一版。」
2. **发给任一方：**「请帮我写一张可转发的任务单。写明要核对的问题、完整提交号或文件哈希、允许读什么、达到什么算通过。先不要执行或改文件。」把确认过的任务单和必要材料转给另一方。
3. **收回可核对的结果。** 对上任务号、版本和候选产物。如果对方只看了日志，就写“复核了证据”；另开干净副本实际跑过，才写“独立复跑”。

可直接复制[任务单](dot-local-agent-handoff/assets/task-card.md)或[复核请求](dot-local-agent-handoff/assets/review-request.md)，并用[执行回执](dot-local-agent-handoff/assets/result-receipt.md)或[独立复核回执](dot-local-agent-handoff/assets/review-receipt.md)记录结论和未测项。

## 哪些做过，哪些还没验证？

- **人工双向交接做过。** Dot 通过只读 Drive 读回本地回执；反过来，本地发起请求后，人把 Dot 的判断带回本地核对。[看实测记录和边界](docs/validation.md)。
- **据一项获授权的项目记录**，云端做过开发、测试、生成 Git 补丁和独立核验。原始材料未公开。这不证明文件能自动传送，也不能据此推断其他环境有同样的能力或权限。
- **公开样例可以自己复跑。** 下方的书店测试验证的是这份合成代码的失败和修复，不验证自动派单、云端写回或真实业务系统。

## 怎么请 Dot 用原生子代理

![可选的原生子代理分工：一位找反例，一位核对证据，Dot 汇总，人决定。](docs/diagrams/dot-review.svg)

想听两份独立判断时，在**个人 Dot 对话**附上允许查看的任务单和证据，再发这段：

```text
只读核对附件里的任务单、固定版本和回执。不改文件，不运行命令。
如果当前支持，请用两位 Dot 原生子代理，均请求 GPT-6.3 Astra + Persistent。
A 找可能误判为通过的情况，B 独立核对版本和证据。
两位先分别判断，再由你汇总分歧和缺少的测试。
逐一记录是否实际运行、实际模型和模式；看不到写 UNKNOWN。
不支持就说明，不要另开 Work 或 Codex 任务。
```

能用什么取决于当前环境。请求的配置不能当作实际运行记录。[分派规则](dot-local-agent-handoff/references/dot-delegation.md) · [逐次调用记录](docs/execution-record.md)。

## 技术路线图

![四阶段：人工双向已实测；定向取件、授权回传、可选的本机执行分别验收。](docs/diagrams/transport-roadmap.svg)

**已做过：** 人工双向交接。**下一步要证明：** Dot 能把一个合成包投到指定位置，本地能读回完全相同的字节。通知可以省掉一句“写好了”，不能替代写入权限。各阶段的通过条件见[完整技术路线图](docs/roadmap.zh-CN.md)。

### 文件怎么传？

先用私聊或附件。**收到补丁不等于获准应用补丁。** 真实回执、密钥、私有链接和完整日志请留在公开仓库之外。

[路线图](docs/roadmap.zh-CN.md)分四步：人工转交（0）、限定收件与只读核对（1）、单独授权回传（2）、可选的本机执行（3）。即使本机能收件，也得另验 Dot 能否把文件投到指定位置。用[同步目录或私有仓库](docs/transports.md)前，两个方向分别试。

要复用时，把[整份 Skill 目录](dot-local-agent-handoff/)放进兼容的客户端，或直接把 [SKILL.md](dot-local-agent-handoff/SKILL.md) 当作说明。先用[合成任务](examples/TASK-DEMO-001-r01.md)或[反向请求](examples/REQUEST-DEMO-002-r01.md)试跑，记得换一组新标记。

## 公开演示：验证的是交接流程

**书店是虚构的测试夹具。** 真实项目的源码和验收材料不公开，所以用「满 3 本送书签」这个最小规则，让任何人无需拿到私有仓库，就能验证：旧版是否真的失败、补丁能否按固定版本应用、独立复核能不能找出假通过，换了基线是否会停。运行的是 Git 和 Python；它不验证自动回传、远程执行或某个真实项目。

下载仓库，先看一下[脚本](examples/development-handoff/replay.py)，确认后在根目录运行。需要 Python 3.10+ 和 Git 2.32+：

```bash
python3 examples/development-handoff/replay.py
```

Windows 装有 Python 启动器时，可用 `py -3 examples/development-handoff/replay.py`。

带着 bug 的代码也能通过原有两项测试。[补上新用例](examples/development-handoff/regression.patch)，**买 3 本的测试就失败了**；[应用修复补丁](examples/development-handoff/fix.patch)，再跑同一组测试就能通过。`STOP_BASE_MISMATCH` 也是预期结果：起始版本变了，旧补丁就得停。[整个演示](examples/development-handoff/README.md)在临时 Git 目录里运行，不调用真实 Agent，也不改你的项目。

**为什么还要测 5 本？** 独立复核时发现，即使误改成「只有买 3 本或 4 本才送」，测 2、3、4 本也全都能过。加到 5 本才露馅。用 `python3 examples/development-handoff/replay.py --challenge` 就能看到这两套测试的差别。

<details>
<summary>回执上写着 PASS，却是上一次的，能识别吗？</summary>

```bash
python3 dot-local-agent-handoff/scripts/validate.py examples/json/task.json examples/json/receipt-stale.json
```

预期返回 `REJECTED`（退出码 2）：这次要的是 `a02`，收到的却是 `a01`。[换成匹配的回执试试](dot-local-agent-handoff/references/structured-check.md)。记录对得上，不代表结果真实，也不表示已经获准执行。

</details>

[相关项目](docs/related-projects.md) · [更新记录](CHANGELOG.md) · [MIT 许可证](LICENSE) · [Agent Skills 格式](https://agentskills.io/specification) · [了解 ChatGPT Dots](https://learn.chatgpt.com/docs/dots)
