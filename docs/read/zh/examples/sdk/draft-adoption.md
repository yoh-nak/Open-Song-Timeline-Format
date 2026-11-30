<a id="ostf試作版の候補採用サンプル"></a>
# 在草案格式中采用候选结果

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-adoption.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-adoption.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-adoption.md) [![简体中文](../../../../images/nav/lang-zh.svg)](draft-adoption.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/draft-adoption.md)



SDK 创建后,在存储库的路线上运行。Node.js 样本将为新目录创建OSTFP 试用对,背景,要求,结果文件和 SQLite 数据库。

```text
node examples/sdk/draft-adoption.mjs draft-adoption-output
python examples/sdk/draft_adoption_replay.py draft-adoption-output
```

Node.js 示例采纳一个将 Score 中的音符音高从 60 改为 62 的候选方案。它检查上下文、请求和结果文档，再将候选 ZIP 和采纳记录一起存入 SQLite。第二次请求采纳时， `replayed: true` 我会确认。

Python 打开相同的 DB 并使用输出的原始文件重新发送相同的接收 ID。接收记录重新使用,DB内完全ZIP `candidate.ostfp` 确保与它一致。`request.json`、`outcome.json`如果您更改 JSON 背景空白,则将改变完整的字符识别器。

该样本将使用存储室内的ZIP编写器进行试用包。使用 SDK 的公开API 进行招聘操作。案例的笔记变更是手工写的输入。
