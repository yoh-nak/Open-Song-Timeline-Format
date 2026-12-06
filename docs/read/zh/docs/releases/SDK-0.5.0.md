# OSTF SDK 0.5.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.5.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.5.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.5.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.5.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.5.0.md)



您可以使用 TypeScript/JavaScript 和 Python 播放相同的栏目两次,第二次只允许节奏休息的分数。第一次是旋律1音和伴奏的候选2音,第二次是960至1200tick的不同 take的旋律1音。 [描述和执行例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/ja/score.md#visit-parts)

用途 `readCoreVisitNoteWindow` 或 `read_core_visit_note_window` 固定和沉默的轨道零件在一个单独的核心 6.0.0 订购完成计划。解释部分超越计划故障。一个未确定的默认功能,如果每个路径在每个访问中解决。一个开放的部分或未解决的默认情况为整个查询返回未支持的格式诊断。六个论点和返回的笔记记录是无变的。沉默的计划现在可以返回一个空白的列表。查看 The `core-visit-part-note-window` 能够在多个 SDK 版本中集成。 [英语指南](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/en/score.md#visit-parts) · [火灾合同](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

- 对于 Node.js 22+ 安装下载的档案 `npm install --offline ./ostf-sdk-development-0.5.0.tgz`.
- 使用 Python 3.11+ `python -m pip install --no-index ./ostf_sdk_development-0.5.0-py3-none-any.whl`.
- 源 ZIP 包括规格、字段和 API 参考资源、图像手册和可运行样品。验证 JSON 和 SHA-256 显然识别这个结构。

OSTF 保持在 6.0.0。C++ 和 Rust 保持其预览 API。直播 improvisation,Clip Choices,外部设备编程和额外的DSP发动机仍然不在新查询中。
