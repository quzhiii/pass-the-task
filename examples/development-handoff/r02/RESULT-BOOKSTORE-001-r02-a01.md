# RESULT-BOOKSTORE-001-r02-a01

**PASS · author’s automated checks only / 仅开发者自动化自测通过。** The new patch keeps `minimum_books` and includes equality. 新补丁保留变量，三本也送。

- [TASK-BOOKSTORE-001](TASK-BOOKSTORE-001-r02.md) · `r02 / a01` · `synthetic:bookstore` · `SYNTH-BOOKSTORE-R02`
- Started / 开始：2026-12-14 10:49:24 UTC · Linux x86_64 · CPython 3.12.16 · Git 2.56.1
- Checkout / 测试时的 HEAD：`41fa97355cb6d718ae0827edadf611419afdda11` · no prerequisite patches
- Tested tree / 已测暂存树：`ec251824a9b4467e148ffb736db3d39bd61edc87` · changes staged, not committed
- [Task sidecar / 任务附件](development-task.json) · [Result sidecar / 结果附件](development-result.json) · [Commands and exits / 命令和退出码](replay.log)

## Delivered bytes in order / 交付次序

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| 1. [regression.patch](regression.patch) | 527 | `4809bcb879d38275c165f2ae4347b598cef150d82c87845e7bafa3fc226dd7af` |
| 2. [fix.patch](fix.patch) | 392 | `36e048ab2de8578c84fec7b254a69fd650864b357965f9dc2f6d0c4f49aa9fe4` |

`replay.log` SHA-256: `2c0cfb68a054b994b1092e41212e863c544fc857ef24f73860268f2a79694da5`

## Observed / 实测

Author replay: `python3 examples/development-handoff/replay.py --resolve-demo --verbose`, exit 0. The script copied the verified patch bytes next to a fresh temporary repository. The paths below are relative to that disposable checkout, not to a real project.

| Check | Command in temporary repository | Passed / failed / errors / skipped | Exit |
| --- | --- | --- | ---: |
| Original tests / 原测试 | `python -E -S -B -m unittest -v test_bookstore` | 2 / 0 / 0 / 0 | 0 |
| Both patches, check only / 试套 | `git apply --check --index ../regression.patch ../fix.patch` | n/a | 0 |
| Test patch only / 红测 | `python -E -S -B -m unittest -v test_bookstore test_boundary` | 3 / 1 / 0 / 0 | 1 |
| Both applied / 修复后 | `python -E -S -B -m unittest -v test_bookstore test_boundary` | 4 / 0 / 0 / 0 | 0 |
| Legacy rerun / 原测试复跑 | `python -E -S -B -m unittest -v test_bookstore` | 2 / 0 / 0 / 0 | 0 |

`test_three_books` expected `True`, observed `False`: `AssertionError: False is not True : BOOKMARK_AT_THREE`. The same command then passed with the fix. The repeated 2- and 4-book checks are included in the four; do not add them. 三本断言按预期失败，修复后同一组四项通过；两项旧测试不重复计数。

**New revision / 新修订。** This was an opt-in simulation using the new r02 patch, not a forced application of r01. No real-world approval is asserted. 原回执保留；新基线用新补丁重跑，未强套旧版。

Only disposable Git data and synthetic test files were modified by the runner, then cleaned up. No network, Skill or model calls by this script; no external transfer, merge, remote device, native app or customer validation. 独立复跑在作者出具回执时未计入（`NOT_RUN`）；后续应另附复核记录，不改本回执，不据此自动放行。
