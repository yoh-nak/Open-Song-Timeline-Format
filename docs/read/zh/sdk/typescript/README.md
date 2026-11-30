<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# TypeScript 和 JavaScript 版 OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/typescript/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/typescript/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/typescript/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/typescript/README.md)



[读取已保存的 MIDI 控制点](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素时序](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window)

[描述的语言参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/reference/typescript/README.md)

Node.js SDK 编辑 **0.6.0** 在 GitHub 发布中,它可以作为一个 npm tarball。它阅读核心分数和OSTFP包,保留原始比特,并提供精密编辑、验证和转换。主机可以查询运行 SDK 为其支持的 Lite、Expression、Portable DSP 和 Reproducibility 操作。 [下载 SDK 0.6.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [规格和SDK范围](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0)

要在性能顺序中显示重复的行,请 `readCoreVisitNoteWindow`是的每个结果都保持其源笔记和门在那个通道上听到。 [工作例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.6.0/examples/sdk/visit-note-window) 一条路线现在可以明确地在一个通道上休息。 [路径例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-package"></a>
## 安装和检查本地包装

从您的应用程序目录,安装下载的档案。

```sh
npm install --offline ./ostf-sdk-development-0.6.0.tgz
```

测试此分支构建的 0.10.0 候选包时，请在安装命令中使用实际候选包的文件名。安装后的 SDK 显示 0.10.0，并声明支持 serial-dsp-tanh。上方下载链接指向已发布的 SDK 0.6.0。

使用此示例作为 ES 模块。它打印了 SDK 版本和由安装的连接所宣布的报价 ID。

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

要确认一个单独的分数,跑步 `npx --no-install ostf-validate --auto-core song.ostf`是的JSON 报告确定了执行的检查。每个编辑或转换都有自己的支持输入、预算和诊断。TypeScript 声明包含在档案中。 [API 参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="build-from-source"></a>
## 由源构建

在存储库的根上,运行 `python tools/bootstrap_baseline.py` 准备固定测试输入。在 `sdk/typescript`走路 `npm ci`, `npm run typecheck`, `npm run build` 和 `npm test`是的密封文件包含 TypeScript 5.9.3 字符串。该包针对 Node.js 22 及以后。可选的 SQLite 商店需要运行时间 `node:sqlite`是的浏览器执行是无限的。

SDK是MIT许可的。看 `LICENSE` 和 `UNICODE-LICENSE` 包含的通知。

[SDK 0.2.0 笔记窗示例和钢琴滚动](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#note-window)
