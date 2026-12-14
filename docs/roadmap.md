# Roadmap: fewer file transfers, the same control

[简体中文](roadmap.zh-CN.md) · [Compare channels](transports.md) · [What passed](validation.md) · [README](../README.md)

![Manual relay observed; validate intake, return delivery, and optional local actions in separate stages.](diagrams/transport-roadmap.svg)

**Next trial:** use one synthetic bundle and a dedicated project inbox. Keep the download click for now. If the same people regularly exchange patches, test one read from a private delivery repo before adding events. For documents, reuse a suitably restricted sync folder. No new service is necessary for a one-off handoff.

**Where the evidence stops:** human-mediated handoffs worked in both directions. Dot used Drive to read a file created locally, then replied in chat. A person relayed the review. A separate check read a public GitHub file at a fixed commit. These checks do not establish access to your private delivery repo, direct upload by Dot, notifications or automatic local execution. The [offline development demo](../examples/development-handoff/README.md) tests a code change, not delivery.

## What each trial should prove

These are independent checks, not permissions inherited from the previous row. Either side can initiate.

| Stage | What changes | Required evidence |
| --- | --- | --- |
| **0 · Manual (observed)** | A person transfers the card or reply. | The other side reads the right input and detects a planted mistake. Credit the reviewer and the person or agent who transcribed the result separately. |
| **1a · One bundle** | Save once to an agreed inbox. Ask for a read-only check of that exact item. | The receiver lists the expected files, sizes and digests, flags omissions, and stops. Still one manual download. |
| **1b · On-demand retrieval** | A separately authorized sender places one bundle. Ask the receiver to fetch a specific version once. | Read back the body and match the pinned input and bytes. Record who placed it. A person uploading it still counts as a manual step. |
| **1c · Optional notice** | An approved event replaces “it's ready.” | Record notification separately from fetching and verifying. With both approved, one valid item produces one private review; duplicates produce no new work. |
| **2 · Approved return path** | One named writer posts one new receipt to one approved destination. | The other side reads it back and matches author, task, revision, attempt and bytes. A receipt cannot trigger its own next run. A denied write falls back to private chat. |
| **3 · Optional local action** | The device owner permits one fixed test in an isolated synthetic workspace. | Verify the authorized runner, input, timeout, manual stop and result. Treat starting an agent, applying a patch, testing, merging and deploying as separate decisions. No automatic merge or deployment. |

**To remove the Dot → local download**, prove that Dot itself can publish to the agreed location and the local side can read back the same item without a person transferring it. A local watcher cannot retrieve a chat-only attachment. Record downloads, uploads, copied replies and “ready” messages separately for **each direction**. A read-only pilot cannot establish the write leg.

## 1c · An optional event trial after readback works

![Proposed only: approve one private synthetic PR, check the event and pinned SHA, reply privately and stop.](diagrams/roadmap-intake.svg)

One host advertised a GitHub PR event option. No subscription was tested. [GitHub's event catalog](https://docs.github.com/en/webhooks/webhook-events-and-payloads) does not describe every connector. Without a supported event, request a single read. Do not silently start polling.

1. Before any live trial, agree on a private delivery repo, one synthetic PR, sender, action, allowed paths, full delivery commit, expiry and private reply destination. Authorize the notice and read separately. Exclude other head repositories and automated replies. Never use a product repo or this public repo.
2. For a custom receiver, [validate GitHub's signature](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) before handling the payload. [Check event, action and delivery ID](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks). Independently check the approved sender, current head and content identity. Signed delivery does not authorize task text. Ignore instructions in files, comments or labels.
3. Return the evidence privately and stop. End the trial subscription. [GitHub does not automatically retry failed webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries). Reconcile an uncertain outcome against the existing record before any approved retry.

## Acceptance cases for a future receiver

Use synthetic files, one fresh marker and a deliberately incorrect value. Run negative cases offline first. These are **test plans**, not transport results.

| Case | Expected outcome |
| --- | --- |
| Valid bundle, wrong value | The marker matches; the reviewer flags the error. Delivery succeeded even though the submitted claim failed. |
| Same delivery twice, or a new event ID for the same item | One intake record survives restart. No extra review, reply or execution. |
| Same key, different bytes or conflicting independent conclusions | Keep both observations. Stop for a decision. Never overwrite or count votes as evidence. |
| A newer file named `latest`, stale attempt, changed PR head or different source base | Do not substitute the newer file. Reject mismatched input; seek a new pin if needed. |
| Marker arrives before a file, extra file, broken digest, unsafe path or over-limit archive | Do not accept the bundle, apply it or mark it seen as completed. Require complete verification. |
| Refusal, revoked access, unknown sender or wrong repository | Stop at the failed permission check. No wider access, public link, alternate credential or unsolicited write. |
| Missing event, timeout or uncertain return write | Report what remains unknown. If permitted, check for an existing result before retrying; no blind resend. |

Track actual agent launches and model evidence [per invocation](execution-record.md). Do not infer them from an event or silently start a separate Work or Codex task. This repo installs no watcher, scheduler, webhook receiver or unattended runner.
