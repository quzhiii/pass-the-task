# Pass the Task

English · [简体中文](README.zh-CN.md)

**Let your Dot plan and review. Let your local agent run the test. Stop re-explaining the job in every chat.**

Your coding agent says “tests pass.” Which revision did it run? The reviewer says “looks good.” Did it run the test or read the log? When you still have to ask each agent for the version, evidence, and next step, you are doing the coordination yourself.

Pass the Task is a small set of templates and a plain-text Skill: **one task card, one pinned input, one checkable receipt**. You can try it in chat. There is no orchestration server to install.

[Try it without installing](#try-it-without-installing) · [Both directions](#either-side-can-start) · [Automation roadmap](docs/roadmap.md)

## Why pair Dot with a local agent?

- **You set the scope.** “Review this export, but don’t change the document” travels with the request. You remain the one who approves changes, merges, or publication.
- **Your personal Dot coordinates and can ask for a second opinion.** It can split the work, collect evidence, and resolve discrepancies. Where native subagents are available, one can design a failure case while another independently checks the same evidence. The parent Dot brings their findings together. **GPT-6.3 Astra + Persistent** is an option for difficult judgment calls where the exact configuration is available, not a requirement for checking a filename.
- **The local agent owns the real test.** Give it the files, tools, and environment you have already authorized. The receipt says what it actually ran. Reading that receipt is not the same as rerunning the test.

For example, two files are both called `report.pdf`: the original and a new export. Dot can set the rule for identifying the right copy; the local agent can actually open both; a separate reviewer checks whether the evidence points to the intended version. You no longer have to accept “looks good” without knowing which file someone saw.

Models and reasoning modes belong to the runner, not to the Skill. Log **requested configuration, actual configuration, and evidence source** separately for each invocation. Use `UNKNOWN` when the runner does not expose a value. Persistent does not mean unlimited usage or unattended execution on a computer that is off. The workflow does not depend on any one model. See the [execution record](docs/execution-record.md).

## Try it without installing

1. **Ask either side for a task card.** “Write a handoff for a second agent. Name the question, exact input version, one pass/fail check, and what it may read. Don’t modify anything yet.” Or use the [task card](dot-local-agent-handoff/assets/task-card.md) or [review request](dot-local-agent-handoff/assets/review-request.md).
2. **Give the other side only what it needs.** Paste the card and attach the relevant file or a redacted sample. Ask what was checked, what evidence supports the result, and what did not run.
3. **Check the receipt against the card.** Match the task ID, revision, attempt, and input. A log review does not count as a second test run.

## Either side can start

![Both handoff directions have been tested with a person relaying the request or reply; automated dispatch is not enabled.](docs/architecture.png)

| Direction | What we verified |
| --- | --- |
| **Dot → local → Dot** | A local agent created a receipt and Dot read the body through its read-only Drive connection, checking input, attempt, and result. In a later attempt the local agent reported invoking the earlier Skill natively; we did not independently inspect its local invocation log. |
| **Local → Dot → local** | A local agent initiated a synthetic review. Dot read the task directly from Drive and identified one correct and one deliberately wrong result in chat. A person handed the answer back; the local agent checked and transcribed it. Dot did not write to Drive. |
| **Automatic triggers and direct dispatch** | Not tested. Neither handoff pilot established what local model ran or whether subagents were invoked. |

## Next: stop forwarding “it’s ready, please take a look”

**Automate notification and evidence transfer before automating authorization.** For code, start with one authorized private repo: the local side prepares a designated PR → an event alerts Dot → Dot reads the pinned SHA → you get a private receipt. No automatic comments, edits, merges, or local startup. Drive can still carry files, but a native file-change trigger was not verified for the read-only connection used in the pilot. Read the [roadmap and acceptance checks](docs/roadmap.md).

## Where should the files go?

- **Chat or attachments** for a one-off review, a paragraph, or a small sample.
- **A sync folder** for receipts and larger artifacts. Drive readback is tested; verify local write and cloud read separately for another provider.
- **Private GitHub** for pinned commits, PR diffs, and project history. Check writes, comments, and triggers separately. See [handoff channels](docs/transports.md).

To reuse the workflow, copy the [entire Skill folder](dot-local-agent-handoff/) into a compatible host. See [Codex Skills](https://learn.chatgpt.com/docs/build-skills) and [Qoder Skills](https://docs.qoder.com/extensions/skills), or give the agent `SKILL.md` as instructions. Start with a [synthetic task](examples/TASK-DEMO-001-r01.md) or [reverse request](examples/REQUEST-DEMO-002-r01.md). Pick a fresh marker; the example receipt is not a test result.

Keep real project receipts, private links, credentials, and full logs out of the public repository. A receipt is evidence, not new permission.

[MIT](LICENSE) · [Agent Skills specification](https://agentskills.io/specification) · [About ChatGPT Dots](https://learn.chatgpt.com/docs/dots)
