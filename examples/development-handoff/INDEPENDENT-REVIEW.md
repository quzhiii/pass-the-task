# Bookstore: independent rerun / 书店样例独立复跑

**PASS for this fixture only / 仅此合成样例通过。** 2026-12-14 UTC · Reviewer E, separate Dot-native reviewer · Linux x86_64, CPython 3.12.16, Git 2.56.1. The reviewer used fresh temporary repositories on the same cloud host. The original author receipts remain unchanged. No Windows run, external delivery or agent dispatch was tested by the demo.

复核方在同一云端环境另建干净副本，实际复跑两个修订。作者原回执的独立复核栏保留 `NOT_RUN`，本页另记后来取得的证据。两个版本都没有前置补丁。

## What ran / 执行结果

From the repository root / 在仓库根目录：

```bash
python3 examples/development-handoff/replay.py --verbose
python3 examples/development-handoff/replay.py --resolve-demo --verbose
python3 examples/development-handoff/replay.py --challenge --verbose
```

All three wrappers exited 0 **because** the expected failures occurred. For both revisions, `git apply --check --index ../regression.patch ../fix.patch` exited 0 against the pinned base. Test patch first, then product patch. The results below are child-process outcomes, not additional independent samples.

| Check / 检查 | Passed / failed / errors / skipped | Exit |
| --- | --- | --- |
| Test patch only, both revisions / 仅加测试，3 本断言失败 | 3 / 1 / 0 / 0 | 1 |
| Both patches, same suite / 修复后同一组 | 4 / 0 / 0 / 0 | 0 |
| Original checks again / 重跑原两项，已含在上行 | 2 / 0 / 0 / 0 | 0 |
| Deliberately wrong rule: only 3 or 4 books qualify / 错误规则，测 2、3、4 本 | 3 / 0 / 0 / 0 | 0 |
| Same wrong rule, add 5 books / 同一错误规则，加测 5 本 | 3 / 1 / 0 / 0 | 1 |

The red and green command was `python -E -S -B -m unittest -v test_bookstore test_boundary`; the original checks used only `test_bookstore`. The stale r01 fix failed a dry run on r02 (exit 1); it was not applied. The r02 replay used its own patch.

另用独立脚本从种子重建提交标识和 Git 索引，核对下列文件字节及最终树。修复后的两个版本在整数 0 至 100 及 10 亿上都符合“满 3 本赠书签”。这些检查不证明所有输入都正确。

## Exact inputs / 复核对象

`synthetic:bookstore` · `TASK-BOOKSTORE-001` · each revision / 两个修订均为 `a01`。Raw file digests below are SHA-256; Git IDs identify only the synthetic repositories.

```text
replay.py                fc0897cc0ebe44570a679405d204a9319976b8963fbeb380a1311973b3d6c16c

r01 / SYNTH-BOOKSTORE-R01
tested commit            51d6788cb15d175fee1e8a816569f9b5704fd065
final tree               536c67248f581664355d1ffb0f0428acc204b875
development-task.json    d45768611a37bf943b1c6b598fa472977b23cf77108ae335de3b79ec6ca74c39
development-result.json  157e1142fd3067f71d26981240a138896230631c7d6a1d0c1e5645e5d3d43049
regression.patch  527 B  4809bcb879d38275c165f2ae4347b598cef150d82c87845e7bafa3fc226dd7af
fix.patch         345 B  859bf2cc6225e768854df752a4c5f9915d23b5ad495f0c1d0c532824dcacd87d

r02 / SYNTH-BOOKSTORE-R02 (files in r02/)
tested commit            41fa97355cb6d718ae0827edadf611419afdda11
final tree               ec251824a9b4467e148ffb736db3d39bd61edc87
development-task.json    40520b065bdce161e89b947acc7ea16543da6aac0e99605a57ed69a398f1f551
development-result.json  8ad7dd53e8c4695cbd5d689bd9c9775f01de771cb5301c36a2b80369d699cb38
regression.patch  527 B  4809bcb879d38275c165f2ae4347b598cef150d82c87845e7bafa3fc226dd7af
fix.patch         392 B  36e048ab2de8578c84fec7b254a69fd650864b357965f9dc2f6d0c4f49aa9fe4
```
