# Optional structured receipt check / 可选：机器可核对的回执

The Markdown task and receipt are still the human-facing records. When the task is already authorized, each side may also create a small JSON envelope. This checker only opens files explicitly named on the command line. It neither executes a task nor watches a directory, calls a model, or changes any file. / Markdown 仍是给人看的主记录；任务已获授权时，可另附小型 JSON。校验器只读命令行指明的文件，不执行任务、不监听、不调模型、不改文件。

From the repository root, use Python 3 and no third-party packages. On a system with a `python` command for Python 3, substitute it for `python3`.

```bash
python3 dot-local-agent-handoff/scripts/validate.py examples/json/task.json examples/json/receipt-matching.json
python3 dot-local-agent-handoff/scripts/validate.py examples/json/task.json examples/json/receipt-stale.json
```

The first returns `MATCH` (exit 0). The second receipt also claims `PASS` but comes from the wrong attempt, so it returns `REJECTED` (exit 2). With `--seen PRIOR.json` (repeatable), an identical prior record returns `DUPLICATE` (exit 3); differing contents for the same attempt are rejected. Without prior records the duplicate check is `NOT_CHECKED`. This is comparison, not a durable queue or replay ledger. / 第一条匹配；第二份虽然声称通过，但尝试号错了，必须拒收。可显式提供旧回执查重；未提供就不宣称查过重。

## Record format / 字段

- Both: `schema_version: "1"`, `task_id`, `revision`, `attempt`, `input_id`. These must match exactly. The task is the record of the already-chosen input; do not derive it from an incoming receipt. / 两份文件都要有以上字段，且逐字匹配。任务版本事先锁定，不能从新回执反推。
- Receipt only: `status` must be `PASS`, `FAIL`, `BLOCKED`, or `NOT_RUN`. The checker never turns a failure into a success. / 回执带状态，校验匹配并不会改变失败状态。
- Optional: `artifact_sha256` is one lowercase 64-digit SHA-256 pinned by the task and repeated in the receipt. To compare actual bytes, explicitly pass `--artifact PATH`. Otherwise the tool only compares declarations. No paths are taken from JSON. / 可选哈希要两边一致。只有显式传入本地文件才会校验实际字节；文件内的路径不会被采用。

Use human or independent review for the task outcome, model evidence, identity, and authority. No signature or timestamp is verified by the checker. / 业务结果、模型、身份和授权留给人工或独立复核；脚本不验签、不验时间。
