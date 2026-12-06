# OSTF SDK 0.4.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.4.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.4.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.4.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.4.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.4.0.md)



播放相同的句子,可以检查哪个 take 的声音能响起多少次。样品的旋律是第一次是MIDI 67 ,第二次是MIDI 60。每個數字都從240tick開始。遊戲的開始位置為240和960tick。

用途 `readCoreVisitNoteWindow` 使用 TypeScript 或 JavaScript,或 `read_core_visit_note_window` 在Python中,适当的笔记门覆盖半开放性能标签窗口。每個事件都帶來一個訪問 ID,原始得分,以及實際性能範圍,直到硬切割。Queries 使用已保存的 Comp 或一个明确的 Per-Visit 过度,包括沉默。在访问中持续的部分保留了关门。

- [点数、图表和使用](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/en/score.md#visit-note-window) · [日本语](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/ja/score.md#visit-note-window)
- [OSTF生态系统地图:Lite、Core、OSTFP、工具和API区域](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/OVERVIEW.md)是的所有五种语言都通过他们处理的 OSTF 文件或合同索引集体公共登录。
- [可行的例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.4.0/examples/sdk/visit-note-window) · [API 语言参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/sdk/reference/README.md)
- 下载此版本的文件。对于 Node.js 22+ 而言,运行 `npm install --offline ./ostf-sdk-development-0.4.0.tgz`是的Python 3.11+ 运行 `python -m pip install --no-index ./ostf_sdk_development-0.4.0-py3-none-any.whl`.
- 源 ZIP 包括规格、示例、图表、API 和字段参考资源。JSON 验证会识别测试的承包和分销包。比较下载与 `SHA256SUMS.txt`.

这是一个额外的 SDK 更新为 OSTF 6.0.0。现有源信号呼叫器可以保持其当前的API。新查询支持独立的核心6.0.0,固定订单终端计划和空白访问部分。条件笔记保持其概率。剪辑选项、直播、MIDI 设备编程、额外 DSP 和外部音频发动机仍然是单独的工作。C++ 和 Rust 保留了以前的预览表面。
