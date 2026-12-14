# Handoff channels / 交接渠道

**The task contract stays the same. Only delivery changes.** Keep the project, task ID, revision, attempt, version or artifact ID, scope, and evidence when switching channels.  
**换的是送件方式，不是任务标准。** 项目、任务号、修订、尝试号、输入版本或产物标识、权限边界和证据不变。

## Chat / 聊天和附件

Use chat when you need a second opinion on one test, paragraph, or screenshot. A person brings the request to Dot and passes the answer back to the local agent. Files or pasted text can work in either direction; a path on a local machine is not a cloud attachment.  
适合一条用例、一段稿件或几张脱敏截图。把实际文件或文字交给 Dot，在聊天里拿答复，再交回本地。不要只贴本机路径并假定云端能打开它。

## Shared storage / 共享存储

A sync folder works only when the local runner has a legitimate way to write and the reviewer has a legitimate way to read the same file. Test it with a new synthetic marker, one signed-off request, and a body readback. Cloud visibility, local write access, and cloud write access are separate.  
本地能写且复核方能读同一文件才成立。用一次新的合成探针验证正文，不只看文件名。Google Drive 的本地写入到 Dot 读回已实测；百度网盘、阿里云盘在这个案例中未验证。遇到登录、提取码或权限限制，不要把文件改公开来绕过；可以改走附件。

[Alibaba Cloud OSS](https://www.alibabacloud.com/help/en/oss/user-guide/what-is-oss) is object storage, not the same as a consumer sync drive. Treat it as a separately configured option: choose a narrowly scoped location, verify access on both sides, and have a person notify the reviewer. Not needed for a small trial.  
如果「阿里云」指 OSS，那是另外一条需要配置的对象存储路线，不是阿里云盘同步目录。先划定最小权限和范围，再做探针。不建议为了首轮协作先搭服务。

## Private GitHub / 私有 GitHub

For code, use one [Issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues) per task and link the [exact revision](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files). The local agent may prepare an Issue, branch, patch, or PR if the user authorizes the relevant action. Dot can review what it can actually access and report in chat if posting permission is missing. Reading a repository does not prove that Dot can post a comment, push to a branch, or see every Issue. Test with synthetic material in a designated private repo before relying on the write leg. No automatic watching or cross-agent dispatch is assumed.  
代码协作建议一个任务一个 Issue，正文写目标与证据，评论写决定，PR 或补丁承载改动；把完整 SHA 和固定文件链接放在 Issue。只读也能做代码复核，结论可以先回聊天。若要由 Dot 写评论，单独验证权限，并由人授权这次写入。公开示例仓库不承载真实任务、日志、数据或私有项目链接。
