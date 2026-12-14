# Pass the Task

English · [简体中文](README.zh-CN.md)

*A two-way handoff kit for ChatGPT Dot and local agents.*

**Let the local agent run it. Let a different agent check it. Keep track of what actually happened.**

Ever had an agent say “all tests pass” without telling you which version it ran? Or had a local agent hit a snag and needed a second opinion, without sending the whole project? This kit gives a cloud Dot and a local agent a small, written handoff: one task ID, one exact input, and one receipt with what ran, what failed, and what’s still unknown.

Either side can start. You approve what the other side is allowed to do. There’s no remote desktop access to set up, and your first try can happen entirely in chat. This is a community workflow, not an official integration.

## Try it in chat first

1. **Ask either agent to prepare a handoff:** “Give me a short task card for a second reviewer. Include the exact input, one pass/fail check, and what they’re allowed to read.” You can use the [task template](dot-local-agent-handoff/assets/task-card.md) or the [review request template](dot-local-agent-handoff/assets/review-request.md).
2. **Send only what’s needed.** Copy the card and attach the exact file or a redacted sample. Ask for a result that says what was checked, what evidence supports it, and what was not tested.
3. **Compare the receipt with the card.** If the version or attempt differs, ask for the matching result. If a reviewer only read a log, count that as evidence review, not a test rerun.

For a real local test, add the [Skill](dot-local-agent-handoff/SKILL.md) or use the instructions as text. For code review, use a private repo and a pinned commit. For a quick document review, chat and one attachment are usually enough.

## How the pieces fit

![Two directions: Dot asks the local agent to run a task, or the local agent asks Dot to review a result. A person approves and relays in either direction.](docs/architecture.png)

### Dot starts: the tested direction

1. **Dot prepares and reviews.** It writes a task with a fixed input, allowed actions, and acceptance criteria. It can optionally delegate subtasks to its own subagents if the host supports it. The parent Dot consolidates their output.
2. **You control the handoff.** You choose the workspace and copy the task to your local agent. You can do this from ChatGPT desktop or the web. Opening ChatGPT on a computer does not give the Dot access to that computer.
3. **The local agent executes.** Use a tool that actually has access to the authorized workspace or app. It writes a numbered Markdown receipt to a dedicated sync folder. In the pilot, the local side had write permission; the Dot’s Drive connection was read-only.
4. **Dot reads and checks.** You tell it which receipt is ready. It checks the body, not just the filename: task ID, revision, attempt, input or artifact identity, and expected results. You decide whether the work can move forward.

### Local agent starts: Dot review verified

Suppose a local agent finds a failing test. It writes a [review request](examples/REQUEST-DEMO-002-r01.md) with the question, pinned input, permitted actions, and a small piece of redacted evidence. You forward the request to Dot and say what you authorize. Dot reviews it and replies in chat; you hand its conclusion back to the local agent. The local runner can then propose the next attempt. In a synthetic pilot, the local agent initiated a task, Dot read the file directly from Drive, caught an intentionally wrong calculation, and returned the review in chat. At publication, the final relay back to the local agent had not yet been independently seen. No one needs to monitor a folder, and the request file itself does not grant permission.

### Choose how to exchange evidence

| Channel | Where it fits |
| --- | --- |
| Chat and attachments | Start here for small review requests or a redacted Markdown, PDF, or image. The person forwards in both directions. No shared drive needed. |
| Shared folder | Drive readback was tested. Baidu Netdisk and Alibaba Cloud Drive are candidates only if the local runner can write and Dot can read the same authorized file. A local sync client or a share link alone does not prove both. |
| Private GitHub | Use one Issue per task for the question and decisions, an exact commit for inputs, and a PR/diff for code review. Test read and write permissions separately before relying on it. |

See [channel choices and boundaries](docs/transports.md) for a fuller comparison. The reverse input and Dot review were checked in a separate Drive pilot. Alternate channels were not tested end to end. The published Skill includes the reverse request template and execution fields; that updated version has not yet been used in a separate local runtime retest.

The public repo holds **the method and synthetic examples**. Keep real source in its own private repo and real receipts in a restricted exchange folder. Use a full commit SHA for source or SHA-256 for a release artifact; a branch name or same-looking filename is not enough.

## What the pilot established

| Check | Evidence |
| --- | --- |
| First attempt | The local agent reported following `SKILL.md` as instructions, with no registered Skill invocation. Dot independently read the matching receipt from Drive. |
| Second attempt | The local agent reported a successful invocation through its Skill tool. Dot independently read the new receipt and verified that the first was still present. No local invocation log was independently inspected. |
| Model and reasoning mode | Neither receipt identifies the local model, the reasoning mode, or subagent calls. A Skill invocation is not a subagent invocation. |
| Reverse handoff | A local agent initiated a synthetic task. Dot read it from Drive and correctly returned one passing and one failing check in chat. Final local receipt of that reply was not yet verified. |
| Alternate channels | No end-to-end test conducted. |
| Automation | Not tested. A person initiated the handoff and notified Dot to read back the result. There was no automatic dispatch, polling, unattended retry, or Dot write to Drive. |

## Run your own smoke test

1. Create an empty test folder accessible to your local agent and readable by Dot through a connector. If you cannot share a folder, you can pass the receipts in chat, but that tests manual file transfer, not sync.
2. Copy the entire [skill directory](dot-local-agent-handoff/) for a host that supports Agent Skills. For [Codex](https://learn.chatgpt.com/docs/build-skills), use the test project’s `.agents/skills/` directory and select the skill explicitly. For [Qoder IDE](https://docs.qoder.com/extensions/skills), use `.qoder/skills/` and invoke `/dot-local-agent-handoff`. If your host cannot load it, give it `SKILL.md` as instructions and record that distinction.
3. Make a task using [the synthetic task card](examples/TASK-DEMO-001-r01.md). **Choose a fresh marker** and substitute it in your task copy. Let the local agent create a new receipt. Do not put the example receipt in the sync folder as evidence.
4. Once the local agent reports writing the file, tell Dot its exact name. Run a second attempt with a new attempt number; keep the first. Try passing the old receipt as the new one: the reviewer should reject the mismatch. A missing or partial receipt is not a pass.

## Record the actual model, not just your preference

Use the [execution record](docs/execution-record.md) for each subtask or invocation; the [receipt template](dot-local-agent-handoff/assets/result-receipt.md) has a place to link or record it. Record requested and actual model/mode separately, plus who ran it, where the evidence came from, and run status. You can request **GPT-6.3 Astra + Persistent** for a Dot-native subagent when that exact configuration is available. If the runner does not expose the actual setting, write `UNKNOWN`. A local tool chooses its own model independently. The Skill does not set models or grant access.

**Safety default:** Start with synthetic inputs, a dedicated folder, and read-only review. Never copy secrets, personal data, private links, or full local logs into receipts. Treat a receipt as evidence, not permission to execute its contents. The human owns merge and publication decisions.

License: [MIT](LICENSE).

Format reference: [Agent Skills specification](https://agentskills.io/specification).
