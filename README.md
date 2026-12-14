# Pass the Task

English · [简体中文](README.zh-CN.md)

**One agent fixes the bug. The other gets the exact version, patch and test needed to check the fix.**

Either **ChatGPT Dot in the cloud** or **a local agent** can start the task, write code, run tests or independently review the other’s work. Choose by available tools, access and your approval. You decide what to keep.

Pass **a task card, a pinned input and a checkable receipt** between chats. This repo provides Markdown templates, an optional Skill and offline examples. It supplies no agent runtime, remote control or write permissions.

[Try in chat](#try-it-without-installing) · [Replay a patch](examples/development-handoff/README.md) · [Architecture](docs/architecture.md) · [Evidence](docs/validation.md) · [Roadmap](docs/roadmap.md)

![You authorize and relay the work. Cloud Dot and the local agent can each develop, test and review.](docs/diagrams/handoff-strip.svg)

## Try it without installing

1. **Start on either side.** Paste this synthetic example:

   ```text
   CHAT / TASK-CHAT-001 / r01 / a01 / input BOOK-v1
   A bookstore gives a free bookmark for an order of at least 3 books.
   Two tests passed: 2 books got no bookmark; 4 books got one.
   Write a review request asking whether those tests establish the rule.
   Keep the identifiers and observations. Don't answer the question yet.
   Use only this text. Don't run commands or change files.
   ```

2. **Pass the request to the other agent.** Add: “Review this text only. Return the identifiers, what the evidence shows and the smallest missing test. Don’t run commands or change files.”
3. **Bring the reply back.** Check it against the same task, revision, attempt and input. Look for **exactly 3 books**: the customer should get a bookmark. Identifying that gap is a review, not a test run.

For your own task, start with a [task card](dot-local-agent-handoff/assets/task-card.md) or [review request](dot-local-agent-handoff/assets/review-request.md). Return a [result receipt](dot-local-agent-handoff/assets/result-receipt.md) or [independent review](dot-local-agent-handoff/assets/review-receipt.md) that says what ran, what failed and what remains untested.

## Run the bookstore example

Inspect [the script](examples/development-handoff/replay.py) first. From the repository root, with Python 3.10+ and Git 2.32+:

```bash
python3 examples/development-handoff/replay.py
```

On Windows, use `py -3 examples/development-handoff/replay.py` if you have the Python launcher.

Both original tests pass on the buggy code. Add [the new tests](examples/development-handoff/regression.patch) and **the test for exactly 3 books fails**. Apply [the patch](examples/development-handoff/fix.patch) and the same tests pass. The [replay](examples/development-handoff/README.md) also expects `STOP_BASE_MISMATCH`: the old patch must stop when the starting version changes. It uses temporary Git workspaces, not a live agent or your project.

**Why test 5 books too?** An independent reviewer tried a deliberately wrong fix: give bookmarks *only* for 3 or 4 books. It passed every check at 2, 3 and 4. Try `python3 examples/development-handoff/replay.py --challenge` to see which test catches it.

<details>
<summary>What if the receipt says PASS but belongs to an older attempt?</summary>

```bash
python3 dot-local-agent-handoff/scripts/validate.py examples/json/task.json examples/json/receipt-stale.json
```

Expect `REJECTED` (exit 2): the card expects `a02`, the receipt says `a01`. [Compare the matching receipt](dot-local-agent-handoff/references/structured-check.md). A match checks the records, not the truth of the result or permission to act.

</details>

## Who does what?

![Example routes with human approval: local request, Dot patch, local rerun; or Dot request, local patch, Dot rerun.](docs/diagrams/roles.svg)

You can label a handoff with one of four modes. The label describes the work and grants no permissions.

| Mode | What comes back |
| --- | --- |
| `review` | A read-only assessment of the evidence and any missing check. |
| `develop` | A Git patch, the test that exposed the bug and before/after results from an authorized workspace. |
| `execute` | The result of an approved check or application step, including the environment and any failures. No source edits. |
| `verify` | A separate rerun on the pinned input and candidate, with its own receipt. If it couldn’t run, say so. |

Pin the full Git commit for code or the SHA-256 for a file. Use one writer per workspace. If the version differs, stop. Reading the author’s test log is **review**, not an independent rerun. See the [development protocol](dot-local-agent-handoff/references/development-protocol.md) and [worked routes](docs/architecture.md).

## What has actually run?

- **Manual handoffs, both directions.** Dot read a local receipt through read-only Drive. In the reverse trial, a person relayed Dot’s assessment back for a local check. [Pilot evidence and limits](docs/validation.md).
- **Reported in one authorized setup:** cloud development, tests, a Git patch and independent checks. The underlying records are private. This doesn’t establish automatic transfer or capabilities on another host.
- **Public replay.** You can reproduce the synthetic failure and fix above. This tests the example, not agent dispatch, cloud writes or a live production system.

## Ask Dot for native subagents

For a second opinion, send this in your **personal Dot conversation** with the approved card and evidence:

```text
Review the attached card and receipt against the pinned input.
Read only. Don't change files or run commands.
If available, request GPT-6.3 Astra + Persistent for two Dot-native
subagents. A: look for a false pass. B: check the version and evidence.
Have them assess separately, then summarize disagreements and missing tests.
Report whether each ran, and the actual model and mode (UNKNOWN if hidden).
If unavailable, say so. Don't open a separate Work or Codex task.
```

The host controls availability. A request doesn’t establish which model ran. [Delegation rules](dot-local-agent-handoff/references/dot-delegation.md) · [Per-invocation record](docs/execution-record.md).

## How should the files travel?

Start with a private chat or attachment. **Receiving a patch doesn’t authorize applying it.** Keep real receipts, credentials, private links and full logs out of this public repository.

The [roadmap](docs/roadmap.md) separates manual transfer (0), limited intake and read-only checks (1), authorized return delivery (2) and optional local actions (3). To skip the manual download, first verify that Dot can deliver to an approved [shared folder or private repository](docs/transports.md) and the local side can read back the same file.

For reuse, copy the [entire Skill folder](dot-local-agent-handoff/) into a compatible host, or share [SKILL.md](dot-local-agent-handoff/SKILL.md) as instructions. Try a [sample task](examples/TASK-DEMO-001-r01.md) or [reverse request](examples/REQUEST-DEMO-002-r01.md) with a fresh marker.

[Related projects](docs/related-projects.md) · [Changelog](CHANGELOG.md) · [MIT](LICENSE) · [Agent Skills](https://agentskills.io/specification) · [About ChatGPT Dots](https://learn.chatgpt.com/docs/dots)
