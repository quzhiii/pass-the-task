# Independent review receipt / 独立复核回执

- Task or review request ID / 任务或复核请求号:
- Revision and attempt / 修订与尝试号:
- Reviewed input and exact version / 已核对的输入和确切版本:
- Review type / 复核类型: Evidence readback / evidence review / actual rerun（读回／证据审查／实际复跑）
- Findings / 判定: For each criterion, record the conclusion and the smallest supporting evidence. / 逐项写结论和最少支撑证据。
- Not verified and why / 未验证事项及理由:
- Next smallest test / 最小补测:
- Evidence author, reviewer, and writer / 证据提供方、复核方、转录或写入方:
- Delivery destination / 交付位置:

Return through the approved route. This receipt grants no permission to execute, modify, or publish. / 走已批准的交付渠道。本回执不授予执行、修改或发布权限。

## Optional: independent patch review / 可选：独立补丁复核

- Match the complete task ID, revision, attempt and input ID; identify the source and raw SHA-256 of the task and result under review. / 核对任务号、修订、尝试号、输入 ID；注明任务和结果的来源及原件 SHA-256。
- Record the repository alias, actual full base, ordered dependency states, patch paths, lengths and hashes, tested commit and final tree. / 逐项记录仓库代号、实测完整基线、前置补丁顺序与状态、补丁路径／字节数／哈希、测试提交和最终 tree。
- Distinguish file comparison, applicability check and fresh isolated rerun. Give actual commands, environment, exit codes, counts, skips and deviations, or `NOT_RUN` / `UNKNOWN`. / 分开写字节核对、适用性检查与独立复跑。记录命令、环境、退出码、各项计数、跳过及差异；未做和未知分开写。
- Return a separate, attributable receipt. Do not edit the producer's original to add approval. / 单独交回复核凭据，不改原回执，不代替用户放行。 [Protocol / 详见协议](../references/development-protocol.md)
