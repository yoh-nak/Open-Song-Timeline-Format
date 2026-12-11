<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-031.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 3001–3007

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 正式发布

同一提交通过了 Windows、Ubuntu 和 macOS 的分发检查。发布内容包括 npm 包、Python wheel、源代码 ZIP、验证报告和 SHA-256 清单。重新下载的五个文件与发布前的验证产物逐字节一致。规范版本为 OSTF 6.0.0。

[公开照记录](../../../releases/receipts/SDK-0.15.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## SDK 0.15.0 发布评估

SDK 0.15.0 包含独立 Core 的 MusicXML 有限反复导入和 Portable DSP 的 WAV 处理示例，采用 OSTF 6.0.0。将在 Windows、Ubuntu 和 macOS 上以 SDK 0.14.0 为基准核验候选提交及分发包。

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## 通过 TypeScript 和 JavaScript 将 MusicXML 反复导入独立 Core

有限反复操作通过小节映射将 MusicXML 中书写的小节对应到已有 Core 6.0.0 Score 的播放顺序。TypeScript 和 JavaScript 的 Conversion 新增预览与暂存 API。预览和候选字节与现有 Python 示例一致。九项稳定性候选范围保持不变。

[小节映射与操作示例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## SDK 1.0 分发包与最低运行时准备

本地构建的 SDK 0.14.0 npm 包和 wheel 在 Windows 上使用 Node.js 22.0.0 和 Python 3.11.0 通过九项检查。源代码 ZIP 验证增加了 SDK 范围表、npm 锁文件和包版本核对。正式候选版仍需在三个平台核对其自身提交。

[SDK 1.0 候选版发布判定](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## 按语言列出 SDK 1.0 稳定性候选操作

支持范围表列出 TypeScript/JavaScript 和 Python 的九项稳定候选操作、输入条件与公开 API。检查程序核对四种语言版本的操作和 32 个 API 链接与机器可读范围是否一致。表中记录 SDK 0.14.0 的发布验证结果及 1.0 候选包需要重新验证的条件。

[SDK 1.0 稳定性候选操作列表](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## 分发检查核验稳定 API 候选变更

TypeScript 声明或 Python 调用形式发生变化时，核对操作、导出名称、前后哈希和兼容性依据。0.14.0 发布验证记录和本地比较均无差异并通过。测试拒绝了未审查、重复和过期记录。

<a id="sdk-0140を互換性検証の基準に採用"></a>
## 采用 SDK 0.14.0 作为兼容性基线

SDK 0.14.0 发布的 npm 包和 wheel 与发布记录一致，并与在 Windows 上重新构建的包比较。九项稳定性候选操作的 TypeScript 声明和 Python 调用形式均一致。使用发布源码构建的 C 客户端在替换为开发中的 ABI 1 库后输出相同。

[SDK 0.14.0 发布验证报告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
