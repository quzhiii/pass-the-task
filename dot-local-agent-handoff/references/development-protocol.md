# Optional code repair handoff / 可选：代码修复交接

**For a question, document or log review, stop at the ordinary Markdown cards.** Use this extension when someone will deliver a patch and another person needs to know exactly what it fixes, where it applies and which checks ran. No install, JSON or command execution is required for a human handoff.

**只想让对方看一份文件或日志？用普通任务单和回执就够了。** 交补丁时才需要回答三个问题：基于哪版改的？交回的是哪份补丁？哪些检查确实跑过？先写 Markdown；下方 JSON 只是可选的核对附件。

[Task / 任务](../assets/task-card.md) · [Result / 结果](../assets/result-receipt.md) · [Independent review / 独立复核](../assets/review-receipt.md)

## The handoff in four steps / 四步交接

1. **Pin the input.** Agree on the task ID, revision, attempt, input ID, repository alias, complete base commit, dependency order, allowed files, expected failing assertion and an unaffected behavior. A branch or a screenshot is not the base. The recipient checks these against a trusted copy, not just two files received together.
   **先锁输入。** 从可信任务单核对任务号、修订、尝试号、输入 ID、仓库代号、完整基线、前置补丁顺序、可改范围，以及哪个断言该失败、哪项原有行为不能坏。不要从回执倒推任务。
2. **Separate roles from permission.** `review` reads evidence only. `develop` prepares a candidate in an approved isolated workspace. `execute` runs specified checks, not source edits. `verify` means a separately authorized, fresh independent rerun. One writer per workspace. Permission to transfer, read, write, apply, test, post or merge is separate in each direction.
   **角色不是授权。** 看证据、开发候选、执行检查、另起干净副本独立复跑是不同动作。同一工作区只留一个写入者。能收文件不等于能改、能执行、能代发或合并。收到回执不自动应用补丁，不照跑回执里的命令。
3. **Show the failure and the repair.** On the pinned baseline plus required dependencies and the test alone, record the actual failed assertion. On the candidate, repeat that test and check unrelated behavior separately. Report exact commands, versions, exit codes, counts and skips. A missing dependency, setup error, timeout or zero collected tests is not a red test.
   **先证明旧版确实错。** 按顺序还原前置状态，只加测试、不加修复，记录断言名与预期和实际。修复后重跑同一检查，再单列无关回归。区分断言失败和环境错误；重叠的样本不相加。
4. **Return evidence, not permission.** List immutable patch bytes in order. If an independent check comes later, attach a new review receipt naming the original result's SHA-256; do not rewrite the result. A disputed, stale, incomplete or conflicting result stops release.
   **回执只证明观察到什么。** 逐件列原始字节和顺序。后到的独立复核另留回执，绑定原结果哈希；不得改原结果补签。开发者自测通过不能覆盖复核反对。放行由人决定。

**Stop on drift.** A different base, missing dependency, changed hash or uncertain state means stop before applying. A genuine patch conflict is distinct from a mismatched input. Do not automatically rebase, resolve, force-apply, normalize line endings or silently choose a different file. A changed base, dependency, scope or candidate needs a new approved revision; an unchanged-input retry gets a new attempt. Keep the old record.

**不符就停。** 版本、前置状态或字节不符，记录实际所见，不能换版本硬套。输入不符与补丁冲突分开报。不得自动变基、解冲突、强行应用、改换行或转码。换基线、依赖、范围或候选就升修订；原输入重试升尝试号。原件保留。

## Optional local comparison / 可选：本地核对

Copy [development-task.json](../assets/development-task.json) and [development-result.json](../assets/development-result.json) into one private directory per revision and attempt. The supplied pair is a **placeholder**, not a real Git revision or a pass. Replace the sample IDs; pin the task first. Hash exactly its stored UTF-8 bytes, including the final newline. Keep the original bytes of patches and receipts, not a pasted or re-serialized substitute.

每次尝试单独保存两份附件。模板里的重复字母是占位，不能当真实基线。先固定任务附件，以原文件字节计算 `task_sha256`，末尾换行也计入。不要把聊天转录件、重新排版的 JSON 或转换换行后的补丁当原件。

From the repository root, with Python 3 and no external packages / 在仓库根目录用 Python 3：

```bash
python3 dot-local-agent-handoff/scripts/validate_development.py dot-local-agent-handoff/assets/development-task.json dot-local-agent-handoff/assets/development-result.json
```

Expected: `MATCH`, `receipt_status: NOT_RUN`, `task_outcome_verified: false`. To compare raw bytes for the synthetic example, run this from its `examples/development-handoff/` directory / 要核对合成示例的实际补丁字节，请在示例目录运行：

```bash
python3 ../../dot-local-agent-handoff/scripts/validate_development.py development-task.json development-result.json --patch regression.patch --patch fix.patch
```

Use `--dependency PATH` and `--patch PATH` once per file, **in the declared order**, and `--review PATH` for a pre-existing independent receipt. Provide all files of that type or none. No path or command in a record is followed. Check local file selection and access first. Select regular files, not symlinks. The checker rejects terminal symlinks and checks declared file sizes before reading patches. It is not a sandbox for untrusted directories. For each type: `BYTES_MATCH` checks supplied bytes, `NOT_CHECKED` means declared but not compared, `NONE_DECLARED` means no artifact declared. The returned `result_sha256` identifies the exact result bytes.

只读命令行明确指定的本地文件。前置补丁和交付补丁按各自清单顺序逐个传入；不传就不查该类文件的实际字节。`MATCH`（退出 0）只表示记录符合下方规则，连失败、阻塞和未运行的回执也可能匹配。`REJECTED`（退出 2）表示不匹配或记录不可用。

**Exit 0 is a record match, not approval.** Even a developer `PASS` alongside an independent `FAIL` can match structurally. Stop release and reconcile the disagreement. Exit 2 rejects malformed or inconsistent records or mismatched supplied bytes. No Git operations, signature checks, command execution, path discovery, queue, replay ledger or network access. The checker cannot prove that a Git object exists, a patch applies, a command ran, an assertion means what it says, the reviewer is independent, or a release is safe. It does not parse Markdown or compare the independent receipt's prose. Check those separately.

**不会自动做的事：** 不运行 Git，不验签、不执行、不联网、不查重入队。实际基线、补丁适用性、日志与断言真假、复核身份及其回执正文，都需要另行核对。原有 [v1 校验器](structured-check.md)和普通交接保持不变，不要把下列字段塞进旧 JSON。

## dev-1 field reference / 字段约定

The two attachments are closed UTF-8 JSON objects, at most 64 KiB each. No comments, extra or duplicate keys. Use the template fields below, not a conversion of [v1](structured-check.md). Plain Markdown remains the option for non-Git changes, features without a red baseline or checks without measurable counts. Do not manufacture a result to fit this narrow repair profile.

附件不接收未知字段或重复键。无 Git 基线、无真实红测的新功能、没有可计数结果的观察，都可只用 Markdown，不造数据凑模板。

### Task / 任务

- Both records: `schema_version: "dev-1"`; identical `task_id`, `revision`, `attempt`, `input_id` using the ordinary identity syntax, e.g. `TASK-DEMO-004 / r01 / a01 / SYNTH-BOOKS`. Compare with the authorized card and any independent receipt, not just the attachment names.
- `repository`: approved public or redacted repository ID, or a synthetic ID. `base_commit`: full lowercase Git object ID (40 or 64 hex digits; never all zeros). `base_tree`: the base commit's tree ID or `null` if not recorded. All Git IDs use the same width. A local snapshot is not an upstream commit.
- `dependencies`: ordered array, `[]` if none. Each item: `path`, `bytes`, `sha256`, `required_state`. For `in_base` verify presence; never apply twice. For `apply_in_order` the baseline must lack that change; only an authorized operator may add it in the listed order, in isolation. If either state is uncertain, stop.
- 两份附件逐字匹配四项身份；仓库可用合成代号，完整提交不能换成短 SHA、标签或分支。前置补丁逐件写明已在基线内还是待按序应用，不能凭文件存在推断已合入。

### Result / 结果

- `task_sha256`: digest of the exact task attachment. `status`: producer's `PASS | FAIL | BLOCKED | NOT_RUN`, never a release decision. `patches`: ordered array of `path`, `bytes`, `sha256`, `role` (`test | product | combined`). Use distinct relative paths (also distinct under case folding) with `/`, no drive, empty, `.` or `..` components. Count raw bytes, not characters, lines or KiB. Digests are 64 lowercase SHA-256 hex digits. An existing failing test can justify a product-only patch; name it. For a combined patch, preserve the test-only reproduction procedure separately.
- `tested_ref`: full checked-out commit during candidate tests, not a branch. With uncommitted changes this can still be the base commit. `final_tree`: complete tree tested including test files, not the base commit or an unverified index. Use `null` when unobserved. `environment`: OS, tool/runtime versions, and isolated workspace description without sensitive paths.
- `applicability`: `status`, `base_commit`, exact `command`, `exit_code`. Report `clean` only on a successful applicability check on the pinned state (exit 0), not a clean working directory. A genuine `conflict` has a positive exit and overall `BLOCKED`; do not test a partially applied candidate. If ordered dependencies were added, include `effective_tree` for the actual tree immediately before checking the candidate. For `not_checked` use null for base, command and exit, omit `effective_tree` and explain why in Markdown. If a setup error prevented a valid check, preserve the failed command and observed error separately; do not call it a conflict.
- 结果绑定任务原件哈希。补丁按交付顺序逐件列原始字节数与摘要。测试提交不一定等于最终内容；另记实际测试树。适用性区分检查通过、真实冲突和没有有效检查。依赖叠加后再记实际检查起点。环境错误不能冒充冲突。
- `runs`: at least one row for each `phase` (`red | green | regression`). Each row: `status`, exact `command`, integer `exit_code`, nonnegative integer `passed`, `failed`, `errors`, `skipped`, plus a `note` naming the assertion, scope, expected vs observed and skip reasons as applicable. Do not double-count repeated tests; distinguish separate observations in the note. For `NOT_RUN` use null exit and counts; command may be planned or null. For `BLOCKED` keep known exit and counts if available; use null for an unavailable set and explain any partial evidence in Markdown.
- A producer `PASS` requires a product or combined patch, `clean`, known environment, tested commit and final tree, and all three phases. Red: `FAIL`, positive exit, one or more failed assertions, no errors. Repeat each red command unchanged for green. Green and unaffected regression: `PASS`, exit 0, at least one pass, no failures or errors. Skips are not passes. Exact duplicate rows are rejected.
- 每阶段分开写，红测必须是断言实际失败；绿色结果须复跑同一命令并另列无关回归。未运行的退出码和各计数用 `null`，不能填 0。缺少证据就写明缺口，不能把工具报错算成复现。
- `independent_review`: `status`, `source`, `version`, `sha256`. If no independent rerun took place, use `NOT_RUN`; if not known, use `UNKNOWN`. Both require three null metadata fields. A readback alone belongs in Markdown, not a rerun claim. If a separate prior rerun receipt exists, give its status (`PASS | FAIL | BLOCKED`), redacted origin, reviewed version and receipt digest. A claimed independent pass must name exactly `final_tree`. Check that receipt against the same identity, input, ordered artifacts and actual version. Later reviews reference the frozen result, never circular hashes.
- 独立复跑未做写 `NOT_RUN`，不知道有没有做写 `UNKNOWN`；两者的来源、版本和哈希留空值。只读复核不能充当复跑。已有独立回执才填来源、版本和凭据哈希；复核的是不同版本，就不能据此报独立通过。
