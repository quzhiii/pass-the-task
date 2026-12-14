# RESULT-BOOKSTORE-001-r01-a01

**PASS · author’s automated checks only / 仅开发者自动化自测通过。** Three books now qualify. 满三本已能拿到书签。

- [TASK-BOOKSTORE-001](TASK-BOOKSTORE-001-r01.md) · `r01 / a01` · `synthetic:bookstore` · `SYNTH-BOOKSTORE-R01`
- Started / 开始：2026-12-14 10:49:23 UTC · Linux x86_64 · CPython 3.12.16 · Git 2.56.1
- Checkout / 测试时的 HEAD：`51d6788cb15d175fee1e8a816569f9b5704fd065` · no prerequisite patches
- Tested tree / 已测暂存树：`536c67248f581664355d1ffb0f0428acc204b875` · changes staged, not committed
- [Task sidecar / 任务附件](development-task.json) · [Result sidecar / 结果附件](development-result.json) · [Commands and exits / 命令和退出码](replay.log)

## Delivered bytes in order / 交付次序

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| 1. [regression.patch](regression.patch) | 527 | `4809bcb879d38275c165f2ae4347b598cef150d82c87845e7bafa3fc226dd7af` |
| 2. [fix.patch](fix.patch) | 345 | `859bf2cc6225e768854df752a4c5f9915d23b5ad495f0c1d0c532824dcacd87d` |

`replay.log` SHA-256: `a85938315deabcda645ac0b86980e957e9ebd0f02440fd191c9a218e5a0caec9`

## Observed / 实测

Author replay: `python3 examples/development-handoff/replay.py --verbose`, exit 0. The script copied the verified patch bytes next to a fresh temporary repository. The paths below are relative to that disposable checkout, not to a real project.

| Check | Command in temporary repository | Passed / failed / errors / skipped | Exit |
| --- | --- | --- | ---: |
| Original tests / 原测试 | `python -E -S -B -m unittest -v test_bookstore` | 2 / 0 / 0 / 0 | 0 |
| Both patches, check only / 试套 | `git apply --check --index ../regression.patch ../fix.patch` | n/a | 0 |
| Test patch only / 红测 | `python -E -S -B -m unittest -v test_bookstore test_boundary` | 3 / 1 / 0 / 0 | 1 |
| Both applied / 修复后 | `python -E -S -B -m unittest -v test_bookstore test_boundary` | 4 / 0 / 0 / 0 | 0 |
| Legacy rerun / 原测试复跑 | `python -E -S -B -m unittest -v test_bookstore` | 2 / 0 / 0 / 0 | 0 |

`test_three_books` expected `True`, observed `False`: `AssertionError: False is not True : BOOKMARK_AT_THREE`. The same command then passed with the fix. The repeated 2- and 4-book checks are included in the four; do not add them. 三本断言按预期失败，修复后同一组四项通过；两项旧测试不重复计数。

**Separate negative control / 另做反例。** On the changed base `41fa97355cb6d718ae0827edadf611419afdda11`, the r01 candidate was refused. The separate probe `git apply --check --index ../fix.patch` exited 1, `bookstore.py: patch does not apply`; `git status --porcelain` remained empty. No r02 repair ran in this command. 换基线后拒用旧补丁；如要继续，先另获批准。[Simulated next revision / 模拟新修订](r02/TASK-BOOKSTORE-001-r02.md)

Only disposable Git data and synthetic test files were modified by the runner, then cleaned up. No network, Skill or model calls by this script; no external transfer, merge, remote device, native app or customer validation. 独立复跑在作者出具回执时未计入（`NOT_RUN`）；后续应另附复核记录，不改本回执，不据此自动放行。
