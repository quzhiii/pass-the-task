# The missing bookmark / 消失的书签

A bookstore promises **one free bookmark for three or more books**. The tests for 2 and 4 books pass. A customer who buys exactly 3 gets nothing. What should the next agent receive besides “fixed”?

书店说「买满三本送一枚书签」。两本不送，四本送，原来的两项测试都过了。偏偏买三本的人收不到。换一个人来验，除了“修好了”，还需要交给他什么？

[Task / 任务单](TASK-BOOKSTORE-001-r01.md) · [Test / 测试补丁](regression.patch) · [Fix / 修复补丁](fix.patch) · [Receipt / 回执](RESULT-BOOKSTORE-001-r01-a01.md) · [Run log / 实跑记录](replay.log)

**Fictional store, real tests and [independent rerun](INDEPENDENT-REVIEW.md).** A separate reviewer found the missing five-book case and reran both revisions in fresh copies on the same cloud host. The store, code fixture and r02 approval are synthetic. The replay script calls only Git and Python, not agents, models, Skills or remote services.

**书店、示例代码和 r02 授权是模拟的，[独立复跑](INDEPENDENT-REVIEW.md)是真的。** 复核者发现漏测了五本，在同一云端环境另建干净副本，复跑了两个修订。脚本只用 Git 和 Python，不调用模型、智能体或 Skill，未验证同步盘、消息触发、用户电脑或真实订单。收到文件不等于获准执行。

## Replay / 复跑

From the Pass the Task root, inspect [replay.py](replay.py) and the patches first. If you choose to run it, the script creates disposable repositories, never uses your project's Git index, and removes its temporary copies. It does **not** execute commands from any receipt. Use Git 2.32+ and Python 3.10+ (standard library only). On Windows, substitute `py -3` for `python3`.

在仓库根目录先看脚本和补丁，确认后再运行。只在新建的临时仓库内创建合成提交、应用补丁和测试，结束即清理。脚本不读取回执里的命令。无需安装第三方包。

```bash
python3 examples/development-handoff/replay.py
```

| Observation / 观察 | What it shows / 能说明什么 |
| --- | --- |
| `LEGACY` 2/2, exit 0 | The old tests missed the boundary. 旧测试没检查三本。 |
| `RED` 3 passed, 1 failed, exit 1 | Test patch only: exactly 3 returned `False`. 只加测试，三本断言确实失败。 |
| `GREEN` 4/4, exit 0 | After `>` becomes `>=`, the same 2, 3, 4, 5 cases pass. 同一组用例重跑通过。 |
| `REGRESSION` 2/2, exit 0 | Separate rerun of the two old tests, not six distinct cases. 原测试单跑，不累加。 |
| `STOP_BASE_MISMATCH` | On a second base the old patch is refused. A separate dry-run also finds a conflict (exit 1). Nothing is applied there. 换了基线就停；另做只读试套，也发现冲突。 |

Outer exit **0** means the expected observations occurred, including the failed assertion and refusal. An import error, missing test, wrong assertion, unexpected success or changed patch does not count. Add `--verbose` to see child commands and exit codes.

脚本退出 **0** 表示预期现象都出现了，包括应有的红测和拒绝。环境报错、少跑了测试、错了别处或旧代码意外通过，都不能算复现。加 `--verbose` 可见逐条命令和退出码。

## What the reviewer added / 复核者多问了一句

**Would a shop that gives bookmarks only at 3 or 4 books pass?** Yes: all three draft cases (2, 3, 4) passed on that deliberately wrong rule. The reviewer proposed 5. Now the same rule fails `BOOKMARK_ABOVE_THRESHOLD`. Both delivered revisions include that fourth test by default. Four examples still do not prove every input.

**如果店员只给买三本或四本的人送书签呢？** 这条故意写错的规则，最初竟然能过 3/3。复核者追问了五本，错误就暴露了。交付版把五本也纳入默认测试。四项通过仍不等于穷尽所有输入。

```bash
python3 examples/development-handoff/replay.py --red-only
python3 examples/development-handoff/replay.py --challenge
```

- `--red-only` needs only the runner, [old source](seed/bookstore.py.txt), [old tests](seed/test_bookstore.py.txt) and [test patch](regression.patch). It does not read `fix.patch`. 可先不拿修复补丁，单独复现错误。
- `--challenge` keeps one deliberately wrong function fixed and changes only which tests run. It replays the **coverage** of the draft, not an old result receipt. 用同一段故意写错的实现，先跑草稿覆盖的三项，再加第五本。[Both probes / 两次实跑](review-probes.log)

## What if the base changed? / 基线变了怎么办？

In [the changed source](seed/bookstore-r02.py.txt) the threshold is now a named variable. The r01 receipt remains valid only for r01. **Stop**; do not force, silently rebase, or treat the old approval as covering new bytes. A person must approve the new base and scope before a fresh candidate and rerun. An unchanged-input retry gets a new attempt instead.

新版把门槛提成了变量。旧回执仍只证明旧版。先停止，说明差异；不要强套、自动变基或沿用原授权。换基线要由人确认，升修订、重做补丁、重跑；原输入不变的重试才只升尝试号。

The following **separate, opt-in simulation** uses a regenerated patch on r02/a01. No real approval is implied. 下面只模拟重新获准的情形，不代表对真实项目授权：

```bash
python3 examples/development-handoff/replay.py --resolve-demo
```

[r02 task / 新任务单](r02/TASK-BOOKSTORE-001-r02.md) · [New fix / 新补丁](r02/fix.patch) · [r02 receipt / 新回执](r02/RESULT-BOOKSTORE-001-r02-a01.md) · [r02 log / 新记录](r02/replay.log)

## Check the package without running the repair / 不运行修复，只核对文件

From this example directory (`examples/development-handoff/`), optionally compare the [task](development-task.json), [result](development-result.json) and both patch files. Use one extra `../` in the checker path if working inside `r02/`.

```bash
python3 ../../dot-local-agent-handoff/scripts/validate_development.py development-task.json development-result.json --patch regression.patch --patch fix.patch
```

`MATCH` and `BYTES_MATCH` compare the records and supplied bytes. They do not authenticate the sender, prove the tests ran or grant release approval. 对上文件不等于业务通过。要核对授权、来源与实际行为，仍须另做复核。[Protocol / 协议](../../dot-local-agent-handoff/references/development-protocol.md)

### Reproducibility notes / 复现细节

- These are **synthetic** Git SHA-1 commits, not revisions of Pass the Task. Both use regular `100644` files, branch `main`, `core.autocrlf=false`, `core.filemode=false`, no templates. Author and committer are both `Pass the Task Demo <demo@example.invalid>`. Fixed fixture dates are not run dates.
- Before the first issued receipt, review replaced the 416-byte draft test patch (SHA-256 `723026ca4741f9295893fa9f486bd66e1cfb78c04df1b9b9cfe608a4678e9f6a`, not shipped) with the 527-byte four-case version recorded in both receipts. 草稿只说明复核过程，不能拿来替代交付件。
- r01: copy `seed/bookstore.py.txt` and `seed/test_bookstore.py.txt` without the final `.txt`. Commit `Seed bookstore promotion`, UTC `2001-01-01T00:00:00+0000`. r02: child commit, replace only `bookstore.py` from `seed/bookstore-r02.py.txt`, message `Extract the minimum book count`, UTC `2001-01-02T00:00:00+0000`. Both messages end in a single LF.
- [LF policy](.gitattributes): keep original bytes including trailing newlines. If a copy converted LF to CRLF, obtain the original again before checking. Never silently normalize a received patch to make its digest match. 文件一旦转码或改换行，应重新取原件。
- The recorded author runs used Linux x86_64, CPython 3.12.16 and Git 2.56.1. The four modes also ran on Linux with CPython 3.13.5 and Git 2.47.3. Other runtimes and operating systems were not tested here. Elapsed times may vary.
