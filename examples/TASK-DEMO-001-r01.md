# TASK-DEMO-001 / r01

Synthetic task card / 合成任务单；不涉及真实项目。

- Task ID / 任务号: TASK-DEMO-001
- Revision / 修订: r01
- Input / 输入: 8, 13, 21
- Marker / 探针: DEMO-REPLACE-ME
- Expected / 预期: sum = 42
- Output / 产物: RESULT-DEMO-001-r01-a01.md
- Scope / 范围: Only calculate the supplied sum and, once I name and authorize an empty test directory, write one new Markdown receipt there. No other file reads or writes, network or repository actions. / 只计算这三个数。仅在我明确指定并授权的空测试目录内新建一份 Markdown 回执；不读写其他文件，不联网，不操作仓库。
- Evidence / 证据: Record the project, task ID, revision, attempt, marker, input, sum and whether the host actually invoked the Skill or only followed the text instructions. Do not overwrite a prior attempt. / 记项目、任务号、修订、尝试号、探针、输入、求和结果及是否原生调用 Skill。不覆盖旧回执。
- Blocker / 阻塞: If you cannot write in the named folder, stop and report `BLOCKED`. / 指定目录不可写则停止，报告 `BLOCKED`。

Before using this, choose a fresh marker and authorize the exact test directory in the conversation. / 使用前先换一个新的探针值，在对话里确认准确的测试目录。
