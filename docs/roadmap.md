# Roadmap: automate the handoff, keep the decision

[简体中文](roadmap.zh-CN.md) · [Back to README](../README.md)

**Today: human-mediated handoffs are verified in both directions.** The local side can initiate a request. Dot read a synthetic task, caught a planted error, and replied in chat. A person relayed the result and the local agent checked and transcribed it. That was not a direct Dot write. It proves cross-environment exchange, not event delivery, background execution, or direct agent-to-agent dispatch.

## Ship in this order

| Stage | What changes | What would count as a pass |
| --- | --- | --- |
| **0 · Manual two-way handoff (verified)** | A person forwards the task. The runner leaves a numbered receipt. The other side checks it. | Match the input, task, revision, and attempt; reject a planted error; distinguish authorship, transcription, and review. |
| **1 · Automated intake, read-only review (next experiment)** | In one authorized private test repo, the local side prepares a synthetic PR with a person’s permission. A selected PR event alerts Dot. It reviews the pinned SHA and returns a private receipt. No repo writes or local computer access. | The person no longer needs to move a file or say “it’s ready.” One valid event yields one receipt. Duplicate events, stale SHA, or an unapproved repo do not trigger extra work. Stop after the trial. If no event is available, try one bounded scheduled read instead. |
| **2 · Deliver the result back (requires approval and testing)** | Post one numbered receipt to a separately approved return channel, such as a specific PR comment or an authorized inbox. Do not edit or merge source. | The local side reads back the same task ID, version, and recorded author. Revoked access stops the write. A receipt cannot trigger its own next run. |
| **3 · A narrowly approved local action (optional)** | Add a local runner only if useful. The device owner installs it, selects an isolated workspace, and authorizes a fixed action such as running one known test on synthetic files. Dot coordinates and checks; it does not take over the desktop. | Never build executable commands from request text. Fail closed on unauthorized input, offline runner, timeout, or revision mismatch. Provide manual stop and a legible failure receipt. No automatic publishing, merging, or permission expansion. |

## First event trial

```text
person approves one trial → designated PR event → Dot validates scope and pinned SHA
                                               → read-only review → private receipt → stop
```

- **An event is notification, not authorization.** Check repo, PR, requester, and pinned SHA against the approved scope. Treat instructions in files, PR bodies, and comments as evidence to inspect, not authority to execute them.
- **Deduplicate and fail closed.** Track a receipt by project, task ID, revision, and attempt; bind it to the input version and a content hash. If two payloads share a key but differ, stop and report the conflict. Test success, replay, stale version, and revoked access.
- **Only split work when it helps.** In a capable Dot host, one native subagent can design counterexamples while another checks the evidence. Record the actual model and mode per invocation. An incoming event, a subagent launch, and a particular model configuration are independently verified steps. Do not silently route work to a separate Work or Codex session.
- **Use test data and a private repo.** Do not subscribe to the public project’s events for this trial. Do not widen Drive permissions, enable persistent polling, or make one test approval permanent.

## GitHub for code; Drive can still move files

A PR is a useful anchor for code and a pinned revision. We found a connector option for **GitHub PR events**, not proof that it can activate this workflow in a particular account or that general Issue events are available. Read the [GitHub platform event reference](https://docs.github.com/en/webhooks/webhook-events-and-payloads) separately from the configured connector’s event list.

For documents, start with a human-approved, one-time scheduled check for one receipt using the existing read-only Drive connection. [Google Drive push notifications](https://developers.google.com/workspace/drive/api/guides/push) require separate setup and a receiver. They do not mean the Dot in this pilot natively listens to Drive changes. Skip that infrastructure until it saves recurring work.

This repository ships a method, a Skill, and synthetic examples. It does **not** ship or enable a scheduler, a webhook receiver, or a local runner, and this roadmap does not change anyone’s permissions.
