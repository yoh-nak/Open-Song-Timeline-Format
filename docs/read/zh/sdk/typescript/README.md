<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# TypeScript 和 JavaScript 版 OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/typescript/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/typescript/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/typescript/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/typescript/README.md)



[读取已保存的 MIDI 控制点](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素时序](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[描述的语言参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/typescript/README.md)

Node.js SDK 编辑 **1.1.28** 打包为供 GitHub Releases 使用的 npm 归档。它读取 Core 乐谱和 OSTFP 包，保留原始字节，并提供限定范围的编辑、验证和转换。宿主可以向运行中的 SDK 查询受支持的 Lite、Expression、Portable DSP 和 Reproducibility 操作。 [SDK 发布列表](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [规格和SDK范围](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

<a id="scale-additions"></a>
<a id="adding-scales--sdk-1x"></a>
## 添加天平 ^ SDK 1.x

使用软件包根读取相通度横跨选择区并添加一个计时尺度
而不改变现有的和弦或比例。

```text
readDraftScaleContext(source, maxByteLength, startTick, endTick) → { original, ppq, startTick, endTick, chords, scales }
encodeDraftScaleContext(context) → Uint8Array
parseDraftScaleAdditions(source, startTick, endTick) → readonly DraftScaleAddition[]
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing) → readonly DraftScaleAddition[]
writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal) → Promise<{ original, output, inspection }>
writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options?) → Promise<ByteSequence>
```

以分数滴答通过半开放范围. 积分需要所有现有的规模投放.
向作家提供原始的文物身份. ▁对本地模式使用候选模式
OSTFP. 现有名称草稿仍然有效. 作家现在拒绝 IDs 已经使用到其它处
▁在分数和曲面和弦的排列中. 分配新内容 ID 和清新的▁stale(摇篮)
重试前的选择。 ▁见 [订正1 实例和错误](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="selected-split"></a>
<a id="splitting-selected-notes--sdk-1x"></a>
## 分割选中的音符 ^ SDK 1.x

使用软件包根将一个持续音符变成反复攻击. 留着第一个
ID 并提供新鲜的 ID ▁按求婚顺序排列的中风。

```text
parseDraftNoteSplits(source, selectedNotes) → readonly DraftNoteSplit[]
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds) → readonly groups
writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds) → Promise<{ original, output, inspection }>
writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options?) → Promise<ByteSequence>
```

解析器对照选定的半开分数间隔检查提案 。
记录修改和保留 IDs. 作家需要原始文物
确定身份,在遣返候选人之前验证整个提案。 使用候选人
本地模式 OSTFP. 过 ID 列表,从不串. 一次一样的中风
保留原音符字节。 现有名称和呼号不变.
See [修订版1,实例和错误](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison).

<a id="selected-velocity"></a>
<a id="selected-attack-velocity--sdk-1x"></a>
## 选定攻击速度 ^ SDK 1.x

使用包根来软化一个剪辑中所选的音符而无需改变发音,发时或放出速度.

```text
parseDraftVelocityChanges(source) → readonly DraftVelocityChange[]
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes) → { original, output, inspection }
writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options?) → Promise<ByteSequence>
```

修订 1 接受 JSON 阵列 : `{noteId, before, after}` 最高可达65,536个UTF-8字节.
仅对缺失的上个值无效使用. 选定的供应独有 IDs 和至少一个变化。
将 " 直接核心5.4.0和6.0.0注 " 改为 " 候选人 " 。 `output`. 仅限得分的 OSTFP
▁为本地版提供原始存档身份并使用候选模式。
承诺前检查新鲜度. 现有名称草案仍然有效。 ▁现在复制选中内容
▁在发送前失败, 且速度指示符不变 。
See [合同、诊断和实例](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="tools-negotiation"></a>
<a id="stable-tools-negotiation--sdk-1x"></a>
## SDK 1.x 稳定工具谈判

`negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[] }> | null`

软件包根和 `ostf-sdk-development/tools` ▁导出相同的函数。 现有来电者保留"拼写草稿". ▁这个开发合同既保留了进口,签名,又保留了下面跨越SDK 1.x的行为. ▁它不会改变过去的释放。

```js
import { negotiateDraftTool } from "ostf-sdk-development/tools";
const target = "track-range";
const row = { operation: "listen", target, requiredHostFeatures: [] };
const host = { revisions: [1, 2], operations: [row] };
const tool = { revisions: [2, 3], operations: [
  { ...row, requiredHostFeatures: ["start", "stop", "track-output"] }
] };
const available = new Set(["start", "stop", "track-output"]);
negotiateDraftTool(host, tool, target, available); // { revision: 2, operations: ["listen"] }
available.delete("stop");
negotiateDraftTool(host, tool, target, available); // null
```

使用带有非空标识符的解码声明. ▁每一份业务清单均适用于业主公布的每一份修订。 ▁主机行列表支持操作/目标对 。 ▁该功能集提供了当前的主机能力. ▁每个工具行都需要列出的每个特性. 绳子完全吻合 最高共享正安全整数取胜. ▁每次行动的第一个符合条件的发生决定了顺序. 替代行可独立获得资格. 空相交点返回为无效 。 投入保持不变,结果及其清单均被冻结。

工具要求中缺少或空的特征标识符,不能再允许访问。 只对不需要任何特性的操作使用空数组 。 谈判前验证有线数据. 选择或主机状态改变时刷新能力 。 协议没有规定发现,编辑授权,执行或撤销保证.

要在性能顺序中显示重复的行,请 `readCoreVisitNoteWindow`是的每个结果都保持其源笔记和门在那个通道上听到。 [工作例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) 一条路线现在可以明确地在一个通道上休息。 [路径例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-package"></a>
## 安装和检查本地包装

在应用目录中安装下载的归档。如果本地缓存没有 MusicXML 解析器依赖，npm 会获取它们。

```sh
npm install ./ostf-sdk-development-1.1.28.tgz
```

测试从 develop 构建的包时，请在安装命令中使用实际文件名。使用下方示例查询已安装的 SDK 版本和能力。上方下载链接指向已发布的版本。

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

[SDK 0.2.0 笔记窗示例和钢琴滚动](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="immediate-parameter-changes"></a>
## 立即参数变化

`checkDraftToolParameterProposal(catalog, request)`

使用新打入的目录来检查拟议增益变化 。 SDK检查目标,修改,读取和写出赠款,当前值和域. 主办方拥有确认和本土发送. 现有的SDK签名不变.

▁对于应用和撤消,同步引用适配器必须返回精确的观测值 `applied`. 缺少、打错或不同的值生成 `reopen-required`. 写作可能已经发生 。 重试前重新打开并检查设备 。 参考主机不发出成功收发或提前办理本案的改版. Python会话也关闭了工程同步并取消客户端的处理.

[查一下证明人](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-automation-validation"></a>
## 块自动化验证

`checkDraftToolParameterProposal(catalog, request, block)`

SDK 1.x对照授权的目录和主机发布的块检查一修订一阶或线性坡道提案. 框架抵消额必须严格在内部增加 `[0, frameCount)`. 公羊需要一个明确启用的数字参数. 持续时间为正整数至区块长度. 斜坡在下一个街区可能完成. 主办方追踪各项请求中未完成的事件。

A `checked` ▁结果允许进一步审查。 参考主机需要布尔赠款,单独确认并重新检查访问权限、块身份和交接回话后的目录。 过期或被替换的要约返回 `stale-block`. 已撤消的访问返回 `denied`. 无论是发送音频。 现有的SDK签名和决定不变.

[运行对齐的检查](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="saved-device-automation-points"></a>
## 保存的设备自动化点

`insertOstfpDeviceAutomationPoint`, `replaceOstfpDeviceAutomationPoint`, `removeOstfpDeviceAutomationPoint`

SDK 1.x支持在支持的OSTFP中每编辑一个数字设备步骤点,并配有一个制作会话伴奏. 以ID方式解决车道问题,并使用非负式安全整数"源头滴答". 只在空勾选时插入。 仅替换或去除已存在的点。 数值从0到1不等。 ▁删除最后一点被拒绝 。 ▁删除了第一个点后,下一个点之前的基线就未解决了.

编剧们还原候选字节. ▁他们拒绝一个僵硬的ZIP身份,在不变的替换上保留了原来的字节. 参考主机检查保存的修订版, 即使是在精确的 Undo 之后 。 ▁只有布尔 `true` (c) 证实一项储蓄或许可。 提供字符串或数字的主机必须经过明显的布尔值 。 SDK签名不变.

[运行配对示例](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="parameter-catalog-reads"></a>
## 参数目录读取

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog`

读取一个主机授权的参数目录修订 1(最多为65,536 UTF-8字节)以显示一个控制. 使用参数ID来选择 。 名称和选择标签可能重复。 仅用读取权限显示当前值 。 书写、自动化和调制是独立的赠款。

SDK验证结构和域. ▁在显示值前,▁请检查返回的实例和产品与发现和项目, 并对照当前请求进行修改 。 拒绝的管道答复(`null`)与有效的空参数列表不同。 ▁必须丢弃不匹配的回复 。 ▁在提议编辑前重读. SDK 1.x保留了现有的签名和诊断. 不需要移徙。

[运行配对示例](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="project-sync-notifications"></a>
## ▁项目同步通知

SDK 1.x保证在过程内进行连续投票. 给每个打开的工程一个独特的ID. 民意调查 `notice` ▁从上一个开始 **已接受** 修订,甚至对发送者。 重复一次错过的民意调查。 打开 `notify`,隐藏旧的快照并使用 `read` 和 `accept` 来刷新。 较新的通知提高了最低限度可接受的修订。 关闭连接客户端 。

承诺后公布完整的授权视图。 捕获过程中相互竞争的承诺或关闭 `SDK.STALE_ARTIFACT`. 一套改变范围的建议 `SDK.INVALID_ARGUMENT`. 既不公布被否决的意见,也不公布失败. 不需要签名迁移. 持久性和外部性 DAWs 是在这种担保之外。

[运行配对示例](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)
