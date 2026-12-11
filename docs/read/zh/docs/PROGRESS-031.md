<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-031.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 3001–3013

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 已发布

同一提交在 Windows、Ubuntu 和 macOS 上通过分发和最低运行时九项操作验证。核验了 Portable DSP C ABI。重新下载的五个公开文件与 npm 包、Python wheel、源码 ZIP、验证报告及 SHA-256 清单一致。OSTF 规范仍为 6.0.0。

[公开照记录](../../../releases/receipts/SDK-1.0.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## 准备 SDK 1.0.0 发布候选版

npm 和 wheel 在 Windows 隔离环境中通过分发测试。与已发布的 SDK 0.15.0 相比，已有稳定 API 无变化，新增两个 TypeScript OSTFP 反复 API。正式发布需要在三个平台上验证候选提交。

[发布验证和分发流程](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## 将 OSTFP 反复 API 纳入 SDK 1.0 的稳定性候选

以已发布的 SDK 0.15.0 为基准，核验了两项新增的 TypeScript OSTFP 反复 API。在 Windows 最低运行时重跑了九项操作。静态路由及录音审阅的候选 ZIP 均与 Python 一致。

[稳定性候选操作](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## 采用 SDK 0.15.0 作为兼容性基线

公开的 npm 包和 wheel 与发布记录的哈希一致。独立 Core 的反复导入纳入稳定性候选范围。九项操作中的 16 个 TypeScript 条目与 18 个 Python 条目的声明和调用形式均保持一致。在 Windows 上，以最低运行时重新执行了 MusicXML 转换，并用候选 DLL 验证了 Portable DSP 的 C 客户端。

[SDK 0.15.0 发布核验记录](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## 在 OSTFP 反复预览中审阅录音帧

TypeScript 和 JavaScript 可审阅原生 PCM WAVE 区间。共享用例中的各 Visit 源帧、素材 SHA-256 和候选 ZIP 均与 Python 一致。测试也确认会拒绝篡改的审阅，并在复用现有计划时返回原始 ZIP。

[包含录音审阅的导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## 通过 TypeScript 和 JavaScript 将 MusicXML 反复导入 OSTFP

隔离安装的 npm 包和 Python wheel 对静态 Production 路由 OSTFP 的反复预览及候选字节完全一致。用例验证了素材保留，以及拒绝过期归档、过期小节映射和被修改的预览。录音审阅仍由 Python 提供。本次未运行托管 CI。

[OSTFP 反复导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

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
