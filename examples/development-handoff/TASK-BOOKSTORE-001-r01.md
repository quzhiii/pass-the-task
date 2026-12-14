# TASK-BOOKSTORE-001 · r01 / a01

**模拟任务单 / Synthetic task.** 书店说「满三本送书签」，两本、四本的测试都过了，买三本却拿不到。请在不改变两本和四本原有结果的前提下修好它。

The shop promises a bookmark for three or more books. Fix the missing bookmark at exactly three without changing the results at two or four. A basket contains a nonnegative integer number of books.

- Project / 项目：`synthetic:bookstore` · input `SYNTH-BOOKSTORE-R01` · [task bytes / 任务附件](development-task.json)
- Base commit：`51d6788cb15d175fee1e8a816569f9b5704fd065`
- Base tree：`a3739e8c3e028694bed653377d999f014cebacb1`
- Dependencies / 前置补丁：none。用[合成源文件](seed/bookstore.py.txt)和[原有测试](seed/test_bookstore.py.txt)按[复现说明](README.md)新建隔离副本。
- Roles / 分工：one developer prepares two patches in a disposable repository; a separate reviewer can rerun from scratch. The person decides whether to use either result. 开发者只写自己的临时副本；复核者另起副本，人决定是否采用。

## Scope and acceptance / 范围与验收

1. Only add `test_boundary.py` and correct `bookstore.py`. Do not edit `test_bookstore.py`, introduce packages or change the promotion. 仅新增边界测试、修正送书签的判断；保留原测试。
2. Confirm the original 2 and 4 cases pass. Add only the test patch: 3 must fail with `BOOKMARK_AT_THREE`; 2, 4, 5 must pass. Only an assertion counts. 三本断言失败才算复现；环境或导入错误不算。
3. Apply the correction only in that disposable copy, rerun the same four cases, then rerun the original two separately. Both commands must exit 0 with no skips or errors. 保留两次结果，不重复计数。
4. Return separate, ordered test and product patches, exact byte counts and SHA-256 digests, preflight, checkout and final tree, command logs and [one result receipt](RESULT-BOOKSTORE-001-r01-a01.md). No merge or release. 交接只带必要证据，不自动合并、发布或转发。
5. Reject a different base or bytes **before** applying. In a separate throwaway conflict exercise only, permit a dry-run and check that nothing changed. A new base needs a new approval and revision. 真实交接遇版本不符就停；合成冲突演练只试套，不修冲突。

This card is a record, not permission to execute, transfer, or write to any real project. 本单不是对任何真实仓库、设备或服务的授权。
