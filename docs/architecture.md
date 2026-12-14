# Two-way handoffs / 双向交接架构

[English README](../README.md) · [中文首页](../README.zh-CN.md) · [Bookstore example / 书店样例](../examples/development-handoff/README.md)

**Make two decisions: who does the work, and how does the evidence travel?** A cloud workspace might be able to produce a tested patch without being able to put it in your repository. A local agent might be able to read that patch without permission to apply it.

**谁来做，和材料怎么传，要分开判断。** 云端可能已经改好代码、跑完测试，却没有权限把补丁写进你的仓库。本地 Agent 能读到补丁，也可能还没有获准应用它。

![Two possible routes with manual transfer. Either side can make the patch while the other checks it independently. 两边都可以修复，另一边独立复跑。](diagrams/roles.svg)

![The development loop. 任务、隔离开发、补丁和独立复验各自留证。](diagrams/development-loop.svg)

## 1. Assign the work / 分配工作

Choose a route for this task. The arrows show a person passing approved materials, not one agent starting another. These are examples, not claims that both hosts have the same tools.

按任务选路线。图里的箭头表示人转交已批准的材料，不是一个 Agent 远程启动另一个。以下都是示例，实际分工取决于两端能用什么。

| Start / 发起 | One possible route / 一种分工 |
| --- | --- |
| Local / 本地 | The local agent isolates a failing example. Dot develops and tests a fix in an approved cloud copy. A separate local run checks the exact patch against the pinned base. / 本地提取最小复现样例，Dot 在获准的云端副本里修复并自测，本地另取同一版代码复跑这份补丁。 |
| Dot / 云端 | Dot pins a test case. The local agent fixes the code and returns a patch. If the code and tools are available in the approved cloud workspace, Dot independently reruns the tests. / Dot 固定用例，本地修复并交回补丁。云端获准使用所需代码和工具时，Dot 可以独立复跑。 |
| Source must stay local / 源码不能外传 | The local agent runs the application. Dot reviews only approved, redacted observations and proposes the next test. Mark the cloud rerun `NOT_RUN`. / 本地操作应用，Dot 只看获准分享的脱敏结果并建议补测。云端复跑记为 `NOT_RUN`。 |

**One writer per workspace.** A reviewer uses a fresh copy and returns a separate [review receipt](../dot-local-agent-handoff/assets/review-receipt.md). If the reviewer merely read the original logs, report a review, not another execution.

**一个工作区只留一个写入方。** 复验方用干净副本，单独交[复核回执](../dot-local-agent-handoff/assets/review-receipt.md)。只读了原来的日志，就写「证据复核」，不能多算一次执行。

<details>
<summary>Copy a development brief / 复制一份开发分工说明</summary>

Use with an approved [task card](../dot-local-agent-handoff/assets/task-card.md). Roles can be separate people or authorized agents. If you use Dot-native subagents, request them explicitly in Dot. A role description doesn’t invoke a tool.

配合已确认的[任务单](../dot-local-agent-handoff/assets/task-card.md)使用。可以由不同的人或获准的 Agent 分工。想用 Dot 原生子代理时，在 Dot 对话里明确提出；写下角色并不会启动工具。

```text
Use only the approved files, actions and isolated workspaces on the card.
Stop if the base, permissions, dependencies or tools don't match.
Test author: capture the failing assertion before reading the proposed fix.
Developer: make the smallest patch and rerun the same test plus regressions.
Challenger: find a wrong implementation that could still pass these tests.
Verifier: start fresh. Check the base and patch bytes, then independently
rerun the approved checks. Return a separate receipt, including omissions.
Keep each writer in a separate workspace. Don't push, merge or deploy.
```

```text
只用任务单里获准的文件、操作和隔离工作区。基线、权限、依赖或工具不符就停。
测试方先不看修复方案，在旧版上记录实际失败的断言。
开发方给最小补丁，重跑同一检查，另跑回归测试。
挑战方找一种仍可能通过这些测试的错误实现。
复验方另取干净副本，核对基线和补丁字节，独立复跑获准的检查。
单独交回复验回执，列明未测项。各方分开写入，不推送、不合并、不部署。
```

</details>

## 2. Bind the patch to its input / 把补丁和输入对应起来

1. **Agree on the base.** Record the project, task ID, revision, attempt, full base commit and any prerequisite patches in order. Name the allowed files and the test that should fail. / **定基线。** 写明项目、任务号、修订、尝试号、完整基线提交和有序前置补丁。约定可改文件和预期失败的测试。
2. **Show the failure and fix.** In the bookstore example, the old code wrongly rejects an order of three. A test that fails because the setup is broken doesn’t count. Rerun the same test after the fix and check the existing tests separately. / **先复现再修复。** 书店旧代码在买 3 本时没有送书签。环境报错不能算复现。修好后重跑同一项测试，另查原有用例有没有退步。
3. **Challenge the result.** A patch that accepts only three or four books still passes checks at two, three and four. Testing five catches the mistake. A passing run applies only to the cases and environment actually exercised. / **找反例。** 如果补丁只在买 3 本或 4 本时送书签，测 2、3、4 本全能过，测 5 本就会失败。通过只覆盖实际测过的输入和环境。
4. **Return an identifiable candidate.** Record patch order, raw byte lengths and SHA-256, the tested version, commands, results and omissions. A new base needs a new review. Don’t force the old patch onto it or silently reuse an earlier receipt. / **交回可核对的候选版本。** 记录补丁顺序、原始字节数、SHA-256、实测版本、命令、结果与遗漏。换了基线要重新核对，不能强套旧补丁或沿用旧回执。

Use the [development protocol](../dot-local-agent-handoff/references/development-protocol.md) for a patch handoff. The optional [task](../dot-local-agent-handoff/assets/development-task.json) and [result](../dot-local-agent-handoff/assets/development-result.json) JSON files are templates, not evidence of a run. For a plain text review, the [Markdown request](../dot-local-agent-handoff/assets/review-request.md) is enough.

交补丁时看[开发交接协议](../dot-local-agent-handoff/references/development-protocol.md)。可选的[任务 JSON](../dot-local-agent-handoff/assets/development-task.json) 和[结果 JSON](../dot-local-agent-handoff/assets/development-result.json) 都是模板，不是实测凭据。只看一段文字，用 [Markdown 复核请求](../dot-local-agent-handoff/assets/review-request.md) 就够了。

## 3. Choose a delivery route / 选择传输方式

Start with one private attachment. Before replacing manual transfer, check that the sender can deliver to the exact destination and the recipient can retrieve **the same bytes**. Check the return direction separately. A notification, a download, applying a patch, running tests and merging are distinct actions.

先在私聊里转交一个附件。想省掉手动转交，要先证明发件方能投到指定位置，收件方能取回**字节一致的文件**；回传方向另验。收到通知、下载、应用补丁、跑测试和合并都要分别确认。

[Channels / 交接渠道](transports.md) · [Roadmap](roadmap.md) · [中文路线图](roadmap.zh-CN.md) · [Evidence / 实测边界](validation.md)

<details>
<summary>Earlier manual trials and optional Dot reviews / 早期人工试跑与可选的 Dot 分工</summary>

The [original handoff diagram](architecture.png) shows the two early manual trials. Its local-execution example doesn’t fix that role permanently. The diagram below is an optional review pattern, not an automatic connection or evidence of an actual invocation.

[旧交接图](architecture.png)记录了最初两次人工试跑。本地执行是当时的分工，不是固定职责。下图是可选的原生子代理复核方式，不代表已自动连接或实际调用。

![Optional independent Dot reviews: one reviewer tries a counterexample and another inspects the evidence. 两位子代理可分别找反例、核证据。](diagrams/dot-review.svg)

[Dot delegation / Dot 分派规则](../dot-local-agent-handoff/references/dot-delegation.md) · [Invocation records / 调用记录](execution-record.md)

</details>

Optional host documentation / 可选的客户端说明：[Codex Skills](https://learn.chatgpt.com/docs/build-skills) · [Qoder Skills](https://docs.qoder.com/extensions/skills). See [compatibility limits / 兼容性边界](validation.md).
