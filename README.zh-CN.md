# Pass the Task｜把任务接过去

[English](README.md) · 简体中文

**让云端 Dot 分工和复核，让本地 Agent 真跑。中间不用每次从头讲一遍。**

本地 Agent 说「测试都过了」，可它跑的是哪一版？Dot 看的是同一个文件，还是上次的结果？Pass the Task 用**一张任务单、一个固定版本、一份可核对的回执**解决交接问题。两边都能先发起，你确认权限；不用远控，也不用搭服务。

[直接试](#不安装直接试) · [实测记录](docs/validation.md) · [技术路线图](docs/roadmap.zh-CN.md)

![Dot 负责协调与复核，人授权并转交，本地 Agent 负责执行。](docs/diagrams/handoff-strip.svg)

## 不安装，直接试

1. **请任意一边写交接单。** 复制这句：「给我一张可交给另一个 Agent 的任务单。写清要判断的问题、准确的输入版本、一个通过条件，以及它可以读什么；先不要改文件。」
2. **把任务单和一份必要材料交给另一边。** 用聊天文字或附件就行。指定要它回：检查了什么、证据是什么、哪些没测。也可从[任务单](dot-local-agent-handoff/assets/task-card.md)或[复核请求](dot-local-agent-handoff/assets/review-request.md)模板开始。
3. **拿带编号的回执回来。** 核对任务号、修订与尝试号，以及具体版本和结论。只看了日志，就写「复核了证据」，别写「又独立跑了一遍」。

## 看一次「旧回执被拒收」

下载仓库后，在仓库根目录用 Python 3 运行，不用装依赖：

```bash
python3 dot-local-agent-handoff/scripts/validate.py examples/json/task.json examples/json/receipt-stale.json
```

回执虽然写着 `PASS`，但是上一次的 `a01`，不是当前的 `a02`，所以被拒收。[跟正确回执对照试一次](dot-local-agent-handoff/references/structured-check.md)。程序只核对记录，不替人判断业务有没有通过。

## 三方各做什么

**你**定目标和权限；**个人 Dot**拆任务、分配可用的原生子代理并汇总独立复核；**本地 Agent**在你授权的环境里真跑。复杂判断可在可用时选 GPT-6.3 Astra + Persistent，普通核对不必用同一配置。模型由运行端决定，实际配置看不到就记 `UNKNOWN`。见[执行记录](docs/execution-record.md)。

![人决定范围；Dot 规划复核；本地 Agent 执行并产出回执。](docs/diagrams/roles.svg)

## 怎么请 Dot 用原生子代理

在**个人 Dot 对话**发下面这段即可。把附件和示例版本换成你的材料；不需要用本地 Skill 去调用云端模型。

```text
请只读复核我附上的任务单和回执，以任务单中的完整提交 SHA
或文件哈希为固定版本。不要修改文件，也不要运行本机命令。

如果当前支持，请用两位 Dot 原生子代理，均请求 GPT-6.3 Astra
+ Persistent：A 独立找两个可能误判为通过的情况；
B 独立核对版本和回执，看现有证据到底支持哪些结论。
请先让两位分别判断，再由你汇总分歧、缺少的证据和最小补测。

请记录每位是否实际运行、用的模型和推理模式。看不到就写
UNKNOWN，不支持就告诉我。不要另开 Work 或 Codex 任务。
```

![示例分工：原生子代理 A 找反例，B 只读核对证据，主 Dot 综合，人放行。](docs/diagrams/dot-review.svg)

这是**可选分工方式**，不是已自动化的交接链路。模型和模式取决于宿主实际可用性；没运行便不能声称已使用。只有一次简单读回时不用额外分派。另见[Skill 分派规则](dot-local-agent-handoff/references/dot-delegation.md)。

## 两边都能发起

![Dot 先发或本地先发都已做过人工交接；人确认许可并转交，未启用自动派单。](docs/architecture.png)

**两条人工转交都已通过**：Dot 发起后能读回本地回执；本地发起后也能收到 Dot 的复核，经人转交并在本地核对。没有通过这两次测试验证模型、自动派单或 Dot 写 Drive。[看完整实测边界](docs/validation.md)。

## 下一步：先省掉「写完了，帮我看一下」

**先自动化通知和证据流转，保留人的授权。** 对代码任务，优先用一个已授权的私有仓库试：本地准备一个限定的 PR → 事件提醒 Dot → Dot 只读核对固定 SHA → 私聊给你回执。暂不自动评论、修改代码、合并或启动本机。Drive 可以继续当文件通道；当前只读连接没有已验证的文件事件触发。详见[技术路线图和验收条件](docs/roadmap.zh-CN.md)。

## 文件放哪里？

- **聊天或附件**：适合一次复核、一段文字、少量脱敏证据。
- **同步目录**：适合大一些的回执或产物；Google Drive 已跑过，其他网盘需要分别验证本地写入和云端读回。
- **私有 GitHub**：适合固定提交、PR 差异和项目记录。写权限、评论和事件触发分别验证。看[渠道说明](docs/transports.md)。

要复用时，把[整份 Skill 目录](dot-local-agent-handoff/)搬到支持 Agent Skills 的客户端。可参考 [Codex Skills](https://learn.chatgpt.com/docs/build-skills)、[Qoder Skills](https://docs.qoder.com/extensions/skills)，或直接把 `SKILL.md` 当成说明发给 Agent。用[合成任务](examples/TASK-DEMO-001-r01.md)或[反向请求](examples/REQUEST-DEMO-002-r01.md)试跑，记得换探针值，别把仓库里的示例回执冒充实测。

公开仓库只放方法和合成样例。不要上传真实回执、私有路径、密钥或完整运行日志。回执是证据，不是新增授权。

[相关开源项目](docs/related-projects.md) · [更新记录](CHANGELOG.md) · [MIT 许可证](LICENSE) · [Agent Skills 格式](https://agentskills.io/specification) · [了解 ChatGPT Dots](https://learn.chatgpt.com/docs/dots)
