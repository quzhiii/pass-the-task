# Pass the Task

English · [简体中文](README.zh-CN.md)

**Let your Dot plan and review. Let your local agent run the test. Stop re-explaining the job in every chat.**

Your local agent says “tests pass.” Did Dot review the same files, or yesterday’s output? Pass the Task gives both sides **one task card, one pinned input, and one checkable receipt**. Either side can initiate; you approve the scope. No remote desktop access or service to install.

[Try in chat](#try-it-without-installing) · [What passed](docs/validation.md) · [Roadmap](docs/roadmap.md)

## Try it without installing

1. **Ask either side for a task card.** “Write a handoff for a second agent. Name the question, exact input version, one pass/fail check, and what it may read. Don’t modify anything yet.” Or use the [task card](dot-local-agent-handoff/assets/task-card.md) or [review request](dot-local-agent-handoff/assets/review-request.md).
2. **Give the other side only what it needs.** Paste the card and attach the relevant file or a redacted sample. Ask what was checked, what evidence supports the result, and what did not run.
3. **Check the receipt against the card.** Match the task ID, revision, attempt, and input. A log review does not count as a second test run.

## Try the wrong-receipt demo

From a downloaded copy, run this with Python 3 (no dependencies):

```bash
python3 dot-local-agent-handoff/scripts/validate.py examples/json/task.json examples/json/receipt-stale.json
```

It rejects a receipt marked `PASS` because it belongs to attempt `a01`, not `a02`. [Compare with the matching example](dot-local-agent-handoff/references/structured-check.md). This checks record identity, not whether the work really passed.

## Who does what?

**You** decide the goal and scope. **Your personal Dot** breaks up the work, can assign native subagents when available, and reconciles independent checks. **The local agent** runs the actual test in the authorized environment. Choose GPT-6.3 Astra + Persistent for difficult judgments only where available. The runner sets the model; use `UNKNOWN` when it does not expose the actual configuration. See the [execution record](docs/execution-record.md).

## Either side can start

![Both handoff directions have been tested with a person relaying the request or reply; automated dispatch is not enabled.](docs/architecture.png)

**Both human-mediated directions passed.** Dot read a local receipt, and a local agent independently checked a Dot review that a person relayed back. Neither run validated automatic dispatch, direct Dot writes to Drive, or a particular model. [See the evidence boundaries](docs/validation.md).

## Next: stop forwarding “it’s ready, please take a look”

**Automate notification and evidence transfer before automating authorization.** For code, start with one authorized private repo: the local side prepares a designated PR → an event alerts Dot → Dot reads the pinned SHA → you get a private receipt. No automatic comments, edits, merges, or local startup. Drive can still carry files, but a native file-change trigger was not verified for the read-only connection used in the pilot. Read the [roadmap and acceptance checks](docs/roadmap.md).

## Where should the files go?

- **Chat or attachments** for a one-off review, a paragraph, or a small sample.
- **A sync folder** for receipts and larger artifacts. Drive readback is tested; verify local write and cloud read separately for another provider.
- **Private GitHub** for pinned commits, PR diffs, and project history. Check writes, comments, and triggers separately. See [handoff channels](docs/transports.md).

To reuse the workflow, copy the [entire Skill folder](dot-local-agent-handoff/) into a compatible host. See [Codex Skills](https://learn.chatgpt.com/docs/build-skills) and [Qoder Skills](https://docs.qoder.com/extensions/skills), or give the agent `SKILL.md` as instructions. Start with a [synthetic task](examples/TASK-DEMO-001-r01.md) or [reverse request](examples/REQUEST-DEMO-002-r01.md). Pick a fresh marker; the example receipt is not a test result.

Keep real project receipts, private links, credentials, and full logs out of the public repository. A receipt is evidence, not new permission.

[Related projects](docs/related-projects.md) · [Changelog](CHANGELOG.md) · [MIT](LICENSE) · [Agent Skills specification](https://agentskills.io/specification) · [About ChatGPT Dots](https://learn.chatgpt.com/docs/dots)
