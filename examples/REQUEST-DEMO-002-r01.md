# REQUEST-DEMO-002 / r01

A reverse handoff example: the local agent asks for independent review.  
反向交接示例：本地 Agent 提请独立复核。纯合成数据，不是真实回执。

- Requestor / 提出方: local agent
- Input / 输入: two synthetic receipts, same task and revision; attempts a01 and a02
- Question / 问题: The run expected a02, but the evidence attached is labeled a01. Is it enough to pass? / 期待本次 a02，附上的却是 a01，能不能判通过？
- Allowed on approval / 经用户批准后的范围: Read the synthetic evidence only; no changes, production calls, or repository operations. / 仅读合成证据，不修改、不调用生产服务、不操作仓库。
- Expected output / 需要的结论: Evidence accepted or rejected, why, and the smallest next check. / 是否收证、理由和最小补测。
- Approval / 批准: Pending until the person forwards the task and confirms scope. / 等人转交并确认范围，不由此文件自行授权。
- Return path / 交付: Dot replies with this request ID in chat; the person hands the review back to the local agent. / Dot 在聊天里按请求号回复，人把结论交回本地。

Suggested forwarding text / 人可复制的转交语：

> Please review REQUEST-DEMO-002, revision r01. Read only the synthetic evidence attached here. Report whether it passes and what evidence is missing.  
> 请复核 REQUEST-DEMO-002，修订 r01。只读我在这里附上的合成证据，告诉我结果能不能过、还缺什么。
