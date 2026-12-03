<a id="track-freeze-and-unfreeze"></a>
# 跟踪冷却和不冷却

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/TRACK_FREEZE_DRAFT.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/TRACK_FREEZE_DRAFT.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/TRACK_FREEZE_DRAFT.md) [![简体中文](../../../../images/nav/lang-zh.svg)](TRACK_FREEZE_DRAFT.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/TRACK_FREEZE_DRAFT.md)



**发展规格。** 该合同是为未来的生产会议进行审查。该发布会将其分配的个人资料版本、URI计划和OSTFP强制性。使用现有发布版本,对于不需要本合同的项目。

<a id="what-a-frozen-track-plays"></a>
## 什么是冷冻轨道

生产会业主持 `trackFreezes`,一个可选的冷冻记录序列,由 `channels[].id`是的缺席记录意味着 **生活**是的目前的记录意味着 **冷冻**,即使保存的播放不可用。记录取代输入该频道的混合器的信号,并将其转换为PCM。它留下了原始剪辑、笔记、设备链和音频来源可用于不冷冻。它留下轨道获益,面板,滑动,单人,发送和下流巴士在相同的混合器控制下。

在冷冻之前,源和订购的设备链供应混合器。冷冻后,验证的资产将提供相同的点。既是先祖,又是后祖的发送者都通过现有字符串接收替代信号。主持人不得将直播源与播放器混合,也不要在播放器上重新运行过渡的设备链。

```mermaid
flowchart LR
  original["Core tracks / Production audioRegions"] --> devices["Production deviceIds"]
  devices --> live["live"]
  record["Production trackFreezes"] --> asset["Manifest → PCM audioSource"]
  asset --> frozen["frozen"]
  live --> mode{"Choose one source"}
  frozen --> mode
  mode --> mixer["Channel mixer"]
  mixer --> routes["Sends → bus / master"]
```

<a id="saved-json"></a>
## 保存 JSON

 [JSON Schema 草案](../../../../../spec/6.0/track-freezes.draft-1.schema.json) 确认其价值 `trackFreezes`是的交叉文件身份、时间和路由需要下面的语法检查。

```json
{
  "trackFreezes": [
    {
      "channelId": "lead",
      "renderAssetId": "lead-freeze",
      "endTick": 3840,
      "scoreSha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      "inputProjectSha256": "fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210"
    }
  ]
}
```

| Field | Contract |
|---|---|
| `channelId` | 解決一次的現有 `track` 或 `audioTrack` 生产频道。每频道最多一张录音。 |
| `renderAssetId` | 通过生产解决 `assets[]` 和现有 OSTFP 宣言 强制到一个包围的 `audioSource` PCM 资产检查其准确的比特、申报样品率、频道计算和框架计算。频道计算必须匹配目标混合器频道。 |
| `endTick` | 仅限的终点 所提供的间隔 `[0, endTick)` 源点点点点点。选择的框架从零框开始,并在原始速度上使用保存的节奏地图。保留精确的天花板,以样品速度在框架中加倍,根据采用准确的速度算法计算。雷达器包含所需的尾巴在所宣布的间隔内。交换时间在这个间隔之外保持沉默。 |
| `scoreSha256` | SHA-256 的准确的分数比特用于发行。必须符合活跃的分数和生产的分数强制性,以便使用分数。 |
| `inputProjectSha256` | 用于渲染的原始 OSTFP ZIP 的 SHA-256。重新渲染时使用替换前的冻结 ZIP。该摘要用于记录来源及保存前核对修订。 |

<a id="freeze-reopen-and-unfreeze"></a>
## 冷却、重新打开、不冷却

1. **冷却。** 选择一个直播频道。进行一致的源项目审查。解决其原始笔记或音频、乐器或源、订购输入效果、设备状态和上流自动化。放下即时之后的链条,并在轨道混合器控制之前。包含一个完整的终端间隔,涵盖所有适用的源材料和声明的尾巴。第一個草案覆蓋了自含入口的運河的儲存線形播放。需要替代访问或直播输入的项目、涉及目标的跨频道侧链或未解决的上流依赖的项目在第一次操作之外。
2. **承诺。** 与现有的 ZIP SHA-256 相比 `inputProjectSha256` 即时承诺之前。将资产、示威输入和生产记录集合起来。现有轨道输入和编辑必须保持不完整。在修订错误或未经验证的情况下,将项目的以前修订保持不完整。失败的作品不是冻结。
3. **重新打开和编辑。** 使用保存的序列仅在验证频道后,得分强制性,显现和解决媒体。支持作家必须拒绝在编辑中冻结或原子不冻结或重新播放受影响的频道时,将播放输入更改。输入包括源时间线、选择的带和区域、上流自动化、工具、输入和依赖资产。混合器的下流变更,在冷冻时可以保存。如果一个强制性是固定的,发行错过或所有权是双重的,保持保存状态并报告为什么播放不可用。单独缺少的插件不会阻止验证保存的播放。输入 ZIP 消化记录来源,并且不能自行验证外部作家的制作编辑。
4. **不冷却。** 检查目前的项目审查并确认原始轨道及其存储输入可以重新启动后,删除频道记录并恢复原始源和设备链的评估。保留所有当前的混合器控制。此操作不要求交付的资产可播放。如果目前的前提条件阻止重新启动,报告并留下保存状态无效。保持可重复使用的资产默认。单独的删除只能在检查所有剩余参考,包括历史或共享链接后删除资产。

用冷却和不冷却,每一步都是一步。一个已经活着的冷冻不会产生任何编辑,而一个已经冷冻的冷冻需要明确的冷冻操作。使用多种冷冻渠道,验证受影响的参考,并以原子方式承诺每一个变化的绑定。主持人将国家检查、冻结、不冻结和储存输送播放作为单独的功能展出。

<a id="compatibility-and-implementation-status"></a>
## 兼容性和实施状态

核心、Lite 和发布的生产会议计划不变。此字段需要未来的制作修订,以便读者可以诊断不受支持的播放,而不是沉默地玩源。兼容性出口可以明确表明或表明可听的结果,并报告可逆转编辑损失,或者在出口前明确不冻结,并报告播放变更。保持原始项目在任何路线上。

开发版 SDK 能检查内嵌的 PCM WAVE，并根据宿主提供的 WAV 生成冻结候选 OSTFP。生成解冻候选时，仅移除指定记录，同时保留 WAV、当前混音器设置和其他冻结记录。渲染、播放和有条件的保存由宿主负责。 [解冻候选示例](../../../../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

Node.js 和 Python 参考宿主通过 SQLite 保存并重新打开 OSTFP。发生保存冲突时保留先提交的项目，撤销会恢复上一个 ZIP。单音频区域的测试检查推子前采样来自哪个 WAV。 [参考宿主示例](../../../../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

MIDI 参考宿主使用测试乐器和插入效果，对比冻结前后的 36 万个 PCM 帧。冻结时降低推子，推子后发送随之降低，推子前发送保持原电平。解冻会恢复乐器和插入效果，并保留新的推子电平。两个 SDK 均可读取已保存的发送取样点。实际 DAW 和插件的播放尚待验证。 [信号流程和测量结果](../../../../../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

MIDI 验证工具比对六个 OSTFP 检查点和 24 个 WAV 文件，以核对保存状态和信号路径。自动测试使用模拟采集文件。实际验证需要 DAW 适配器导出混音信号和项目操作结果。 验证工具也支持单个原生音频片段。它解析原始 WAV，按保存的素材起点和时间线位置还原音频，并与采集信号及冻结 WAV 比对。 [采集和验证步骤](../../../../../examples/sdk/track-freeze/README.md#check-a-daw-capture)

在生成冻结或解冻候选项目之前，开发版 SDK 会确认原音频片段的帧范围位于绑定素材之内，淡入淡出的总长度也在片段范围内。 对于支持的整数 PCM WAVE 素材，SDK 还会比对实际帧数、采样率和声道数与声明是否一致。

对于保存状态下处于启用状态的 Portable DSP，候选生成会检查图与资源绑定，同时保留图和资源文件，并更新 Production 引用及 Manifest 摘要。

依赖检查会同时考虑保存的状态与启用、旁路自动化。冻结按渲染区间检查，解冻按实时播放时间线检查。同一 tick 的点同时生效。

参考宿主会拒绝单独编辑冻结轨道源设备的自动化，并可在一个保存修订中完成解冻和编辑。一次撤销即可精确恢复此前的压缩包。 [参考宿主](../../../../../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

扩展采集流程会核对源编辑被拒、合并解冻和编辑、撤销及重做后的归档文件、混音信号与所报告的修订。 [扩展 DAW 采集步骤](../../../../../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

验证工具可以生成采集条件文件、运行 DAW 适配器并核对导出结果。当前适配器测试使用模拟采集文件。 [适配器接口](../../../../../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

重新渲染会替换选定轨道的冻结记录并添加绑定的 WAV，同时保留原 WAV 和其他冻结记录。 [替换冻结音频](../../../../../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

参考宿主会在保存冲突后拒绝基于旧版本的渲染，并在重新打开项目后核对新的 WAV。撤销与重做会精确还原对应的 ZIP。 [替换保存与撤销](../../../../../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

重新渲染采集流程会核对保存冲突、拒绝过时渲染、选择新的 WAV，以及撤销和重做时精确恢复 ZIP。 [重新渲染采集步骤](../../../../../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

批量解冻会验证所有冻结轨道的原始输入，并在一个保存候选中移除所有冻结记录，同时保留原渲染和混音设置。 [解除所有轨道的冻结](../../../../../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

参考宿主会在一个修订中保存批量解冻。保存冲突会保留两条轨道的冻结状态，撤销后精确还原冻结 ZIP。 [批量解冻的保存和撤销](../../../../../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

批量解冻采集流程会核对 MIDI 和音频、保存冲突，以及撤销和重做后 ZIP 是否完全一致。 [批量解冻采集步骤](../../../../../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)
