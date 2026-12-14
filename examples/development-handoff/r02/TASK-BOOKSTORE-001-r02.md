# TASK-BOOKSTORE-001 · r02 / a01

**模拟重新批准 / Simulated re-approval.** [r01](../TASK-BOOKSTORE-001-r01.md) 之后，书店把数字 3 提成 `minimum_books`。旧补丁不能沿用。演练假定负责人另行批准在下列新基线上重做；不是对任何实际代码库的授权。

The threshold moved into a named variable. The old patch was refused. This optional exercise assumes separate approval to prepare a fresh correction on the exact new base below. No real approval or transfer is implied.

- Project / 项目：`synthetic:bookstore` · input `SYNTH-BOOKSTORE-R02` · [task bytes / 任务附件](development-task.json)
- Base commit：`41fa97355cb6d718ae0827edadf611419afdda11`
- Base tree：`7bd394960a9156c69f07d6d20e008429736bd104`
- Dependencies / 前置补丁：none。新基线已含[变量提取](../seed/bookstore-r02.py.txt)，不带 r01 的修复补丁。
- Scope / 范围：one writer in a fresh, disposable copy. Keep `minimum_books` and the rule “a bookmark for three or more books.” Add `test_boundary.py`, change only the comparison in `bookstore.py`, leave `test_bookstore.py` intact. 一人一份隔离副本；保留变量和原测试，不强套、自动变基或修改旧回执。

## Checks / 检查

1. Check the exact input and both patch digests before application. Stop if different. 核对新基线和补丁字节，不符即停。
2. Original tests: 2/2. Test patch alone: fail only `BOOKMARK_AT_THREE`; 2, 4, 5 pass. 先复现三本错误，不能把执行环境错误当红测。
3. Test patch plus regenerated fix: same four cases pass. Original tests rerun: 2/2. No errors or skips. 重跑全部四项和原有两项，计数不相加。
4. Supply [fresh evidence](RESULT-BOOKSTORE-001-r02-a01.md) with exact commands, exits, patch order, hashes and tested tree. The reviewer uses another copy; the person decides acceptance. 另交本修订凭据，复核另起副本，不合并、不发布。

The [opt-in replay](../README.md) does not access a real repository, delivery channel or device. 本演练不涉及真实项目、发件或远程设备。
