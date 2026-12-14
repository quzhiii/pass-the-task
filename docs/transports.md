# Can I stop downloading each file? / 每次都要手动下载吗？

[English roadmap](roadmap.md) · [中文路线图](roadmap.zh-CN.md) · [Evidence / 实测边界](validation.md)

**If the files exist only in chat, someone still has to save them.** Ask for one bundle per attempt. To remove that last click, the sender must be able to publish to an approved location and the recipient must be able to retrieve the exact bytes. A folder name in a prompt does neither.

**只在聊天里收到附件，仍要有人点下载。** 可以把一次交付合成一个包。想连这一次也省掉，要做到两件事：发件方能把包写到约定位置，收件方能从那里读到同一份内容。光告诉 Dot 一个本机路径不够。

| Route / 渠道 | What you still do / 人还要做什么 | What to prove / 需要验证 |
| --- | --- | --- |
| One attachment / 单个附件 | Save it once, then point the local agent at that file. / 每次保存一个包，指定这一份给本地 Agent。 | Verify before opening or applying. / 先核验，再决定是否使用。 |
| Private sync folder / 专用同步目录 | Ask the other side to check once unless a trigger is separately approved. / 未另行批准触发器时，仍需提示对方查一次。 | Each direction needs its own writer, sync and reader. / 两个方向分别验证写入、同步和读回。 |
| Private delivery repo / 私有投递仓库 | For repeated code handoffs, approve a specific delivery commit. / 频繁交补丁时，指定本次投递提交。 | A pinned read is different from publishing, notifying or running. / 按版本读、投递、通知和运行分开验。 |

**Pilot:** Both directions worked with a person in the loop. A local write and Dot's readback through Google Drive were observed. Dot returned its review in chat; a person relayed it. No direct Dot write, automatic pickup or private GitHub handoff was demonstrated. The routes below are designs, not installed adapters.

**实测：** 双向都有人转交。本地写入、Dot 通过 Google Drive 读到正文这段跑过；Dot 在聊天里答复，由人转回。没有证明 Dot 能直写、自动取件或通过私有 GitHub 完成交接。下面是方案，不是已装好的功能。

## 1. One bundle, one explicit read / 一个包，明确读哪一份

Keep a project inbox **outside** any source checkout. Example locations, not commands:

每个项目在源码目录外单设收件箱。以下是路径示例，不是命令：

| System / 系统 | Example / 示例 |
| --- | --- |
| Windows | `%USERPROFILE%\PassTheTask\bookshop\inbox` |
| macOS | `~/PassTheTask/bookshop/inbox/` |
| Linux | `~/PassTheTask/bookshop/inbox/` |

Ask for the card, redacted evidence and any required patches in one archive, with its byte count and SHA-256 in the approved conversation. Save just that archive. Tell the local side: **“Check this exact bundle against my approved task and digest. List missing or unexpected items. Stop before applying anything, running tests or starting an agent.”**

请把交接单、必要的脱敏证据和补丁打成一个包，在已确认的对话里另给字节数和 SHA-256。保存后可以这样说：**「只核对我指定的包、已确认的任务单和摘要。列出缺件和多出的文件。不要应用补丁、跑测试或启动其他 Agent。」**

A Skill is not a background process. Unattended pickup requires a separately installed and approved local worker or host integration. Limit it to this inbox, never the whole Downloads folder. Ignore temporary files. Before unpacking, bound file counts and expanded size. Reject absolute paths, traversal, links, redirected directories, duplicate or colliding names and unlisted entries. Verify a private, isolated copy and keep untrusted files out of the working tree.

Skill 不会自己常驻。自动取件需要本机另装并授权的接收程序或宿主插件。只看这个收件箱，别扫描整个下载目录。忽略临时文件；解包前限制文件数与展开大小，拒收绝对路径、越界路径、链接、重定向目录、重名冲突和清单外文件。在隔离位置核验副本，不把来件直接放进源码目录。

## 2. A shared inbox and outbox / 专用收发目录

Name directions from the local side: `inbox/` receives from Dot, `outbox/` sends to Dot. Grant each writer only its approved destination and each reader only its approved inputs. Separate shares if inherited access is broader. With read-only cloud access, keep local → Dot readback and return the answer in private chat. Never widen sharing to fix a denial.

以本地为参照：`inbox/` 收 Dot 的交付，`outbox/` 放给 Dot 的材料。各自只写获准的目标，只读获准的输入。父目录会扩大可见范围时，拆成独立共享空间。云端只有读权，就保留本地 → Dot 读回，答复走原私聊。权限不够也别把文件改成公开可读。

**Proposed publication rule / 建议的投递规则：**

1. Use a fresh destination for each attempt. Stage files first. Publish without overwriting, using an atomic local operation where supported. For a multi-file delivery, publish a final manifest such as `READY.json` last. Include identity, pinned input, relative names, byte counts and SHA-256 of the payloads. This marker is a proposed transport convention, not a required Skill file.

   每次尝试用新位置。先暂存，再用支持原子提交且不覆盖旧件的方式发布。多文件最后才发布完成清单（如 `READY.json`），列明任务身份、固定输入、相对文件名、字节数和各文件 SHA-256。这是建议的传输约定，不是 Skill 必填文件。
2. Sync can reorder files. Even if the marker arrives first, accept nothing until the receiving side independently reads and verifies every expected file. If safe publication or complete readback is unavailable, stop and use one approved attachment instead.

   同步顺序可能变化。即使先看到完成清单，也要在收件端逐件读回并核验，全部一致才接收。不能安全发布或完整读回，就停下，改由人转交单包。

[Google Drive push notifications](https://developers.google.com/workspace/drive/api/guides/push) require a separately configured HTTPS receiver. They do not establish an event connection to Dot. / Drive API 推送需要另配 HTTPS 接收端，不代表 Dot 已能监听。

Baidu Netdisk and Aliyun Drive were not tested here. [Alibaba Cloud OSS](https://www.alibabacloud.com/help/en/oss/user-guide/what-is-oss) is a separate object storage option. / 百度网盘和阿里云盘在这里都未实测。阿里云 OSS 是另一种对象存储方案，需要另行配置。

## 3. A private delivery repo for patches / 补丁用独立私有投递仓库

**Separate audiences by repository.** Use a private delivery repository per access group, not the public example repo or a product repo. Everyone with content access must be allowed to see the delivery history. Branches and paths organize tasks; [branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) controls changes, not who can read each folder. Keep deployment credentials, workflows, private source snapshots and full logs out. A patch can itself reveal source.

**按谁有权看，决定是否分仓。** 不同权限组分开建私有投递仓库，不借用公开示例库或产品库。能读仓库的人都应获准看投递历史。分支、目录用来分类；分支保护约束改动，不能用来隔离读取。不要放部署凭据、工作流、私有源码快照或完整日志。补丁本身也可能泄露源码。

- **Reader / 读方：** Prefer an authorized [GitHub App scoped to selected repositories](https://docs.github.com/en/apps/using-github-apps/installing-a-github-app-from-a-third-party) with [Contents: read](https://docs.github.com/en/rest/repos/contents) for file retrieval. Check [PR access](https://docs.github.com/en/rest/pulls/pulls) separately if needed. For people, [organization roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization) include Read; an ordinary [personal private repo collaborator](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) also gets write access. / 取件优先使用仅选投递库、内容只读的已授权连接。读 PR 另验。组织可设只读角色；个人私有库的普通协作者同时有写权。
- **Version / 版本：** Use a branch per task for navigation. Fetch only the approved full **delivery commit** and allowlisted paths. Confirm regular files using [Git tree modes](https://docs.github.com/en/rest/git/trees); the Contents API can follow a symlink. The **source** repository, `base_commit`, optional `base_tree` and ordered dependencies come from the [development handoff](../dot-local-agent-handoff/references/development-protocol.md), never from the delivery branch. / 一个任务一条分支方便定位；只按获准的完整投递提交读取指定路径，先核实文件类型，不能只看返回正文。产品源码基线和依赖顺序以开发交接单为准。
- **Writer / 写方：** Publishing a bundle and [posting a comment](https://docs.github.com/en/rest/issues/comments) need separate approval and proof. Keep product repositories out of scope. If the sender cannot publish, use private chat. / 投包和发评论各自验权、验结果，均不写产品库。发件方没有写权就走私聊。

## Same item or new work? / 重复投递还是新任务？

For a future receiver, reserve one slot per project, direction, item kind, task or request ID, revision and attempt. Pin the expected sender, input and digest **before** accepting. Keep a durable local record: a verified repeat reuses the prior result; changed bytes under the same key stop for review. Never select by timestamp, `latest` or a filename suffix. Preserve disagreements; the owner decides whether to change scope (new revision) or rerun (new attempt).

接收器可按项目、方向、件别、任务号或请求号、修订和尝试号去重。接收前先锁定发送方、输入和摘要。持久记录已收项：同一件重投沿用原记录；同号不同内容停下核查。不能按时间、`latest` 或文件名后缀挑版本。双方结论不一时保留原记录，由人决定改范围升修订号，还是重跑升尝试号。

A hash checks bytes against a trusted reference. A replacement file and its replacement hash can agree. A [matching record](../dot-local-agent-handoff/references/structured-check.md) proves neither identity nor permission; the checker only compares prior records you supply. / 哈希只能与可信基准比对字节。文件和摘要一起被换掉仍能相符。记录匹配不能证明发件人或授权；现有校验器只与显式提供的旧记录比对。
