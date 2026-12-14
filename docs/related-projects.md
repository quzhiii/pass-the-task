# Related work / 相关项目

[English README](../README.md) · [中文首页](../README.zh-CN.md)

These comparisons describe public project documentation, not a benchmark or compatibility claim. / 以下比较只依据公开项目资料，不代表实测对接、兼容承诺或性能排名。

| Project | What we would borrow / 值得借鉴 | What we are not claiming / 不代表 |
| --- | --- | --- |
| [Cross-Agent Handoff](https://github.com/kristianrolando/cross-agent-handoff) | A reusable checkpoint and a distinction between documented support and tested resume. / 用可交接的状态快照，区分「文档支持」和「实际续接验证」。 | We do not install session hooks or copy entire agent context today. / 当前未安装会话钩子，不转发整段工作上下文。 |
| [Pragmatic Orchestration](https://github.com/CodeAlive-AI/pragmatic-orchestration) | Separate execution and independent review; a review should make the evidence gap clear. / 区分执行者与独立复核者，写清本轮证据缺口。 | We do not launch the other tools that project supports. / 本项目不因此获得其他客户端的启动权限。 |
| [A2A Protocol](https://a2a-protocol.org/latest/) | Keep task identity, messages, and artifacts distinct, so a future adapter has a clear mapping. / 任务身份、消息和产物分开，给以后的适配留出边界。 | A human-readable task card and local JSON validator are not an A2A server or a claim of conformance. / 明文任务卡和本地 JSON 校验不等于实现或兼容 A2A。 |

Our current focus is narrower: make a task and its evidence portable across a personal assistant, a local executor, and a human reviewer **without requiring either assistant to expose an API**. The [roadmap](roadmap.md) starts with reliable handoffs before adding automatic transport. / 现阶段只做一件更窄的事：个人助手、本地执行 Agent 与人之间，可以交接同一任务和证据，而且不要求任何一端先开放 API。先验证交接，再做自动传输。
