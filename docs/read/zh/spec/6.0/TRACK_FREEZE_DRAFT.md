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
| `inputProjectSha256` | 用作渲染输入的精确 OSTFP ZIP 的 SHA-256。显式重渲染时指替换前的冻结 ZIP。记录来源，也是事务的新鲜度前提。包含该记录的 ZIP 有独立标识。 |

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

开发中的 SDK 检查 Production JSON 冻结记录，并在引用声明未通过时仍保留格式正确的记录。显式启用的 OSTFP 读取器解析 Manifest 绑定，核对内嵌单声道或立体声整数 PCM WAVE 的声明及精确时长向上取整结果。支持已保存 Timeline 内的终点，最多 128 个阶跃速度区间。检查通过只证明该范围内的已保存媒体与时序。渲染来源、播放及提交冻结或解除仍由宿主操作确认。[检查示例](../../examples/sdk/track-freeze/README.md#check-an-embedded-render)

对于线性项目，SDK 可暂存一条外部渲染的冻结。它比对输入 ZIP 摘要，检查通道、原始素材覆盖范围与渲染结果。输出 ZIP 同时包含 WAV、绑定和冻结记录。原始字节保留以供条件式保存或撤销。宿主负责渲染、控制播放并在提交时再次核对 ZIP 标识。[暂存渲染](../../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

显式重新渲染采用相同结构及未使用的渲染素材 ID。一个候选内替换所选通道的冻结记录，保留旧 WAVE 和绑定以供复用和撤销。现有草案读取器正常使用新记录。宿主从已冻结的输入快照渲染原始实时链，再条件式保存替换结果。[替换已保存冻结渲染](../../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

草案解除暂存操作在同一线性子集中核对当前 ZIP 摘要和已保存通道输入。只移除所选记录，保留渲染字节、绑定、当前混音器设置与其他冻结。实时运行的通道返回精确原 ZIP。宿主确认设备可用后条件式保存完整候选。[暂存解除](../../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

一键解除可核对每条已冻结轨道并在一个候选中移除所有记录。保留既有渲染素材和绑定。任一轨无法恢复实时播放就不返回候选。可在核对目标宿主能力并报告从冻结切换到实时播放后，用它为使用已发布 Production 格式的宿主准备项目。[解除所有轨道](../../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

JavaScript 和 Python 参考宿主核验两轨的单一保存修订、与混音器保存的竞争、用已发布读取器重新打开，以及撤销和重做时 ZIP 精确恢复。[全轨保存与撤销](../../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

Node.js 和 Python 参考宿主通过核对修订的 SQLite 检查点保存冻结和解除，验证每个重开的 ZIP 和回执。单区域用例在混音器前选原 WAV 或冻结 WAV，并读取可区分样本。撤销精确恢复先前 ZIP。竞争时保留先保存者，重载后解除仍保留其增益。[运行参考宿主](../../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

重渲染时，参考宿主查验输入 ZIP 摘要和条件式保存。竞争后重载先保存的项目，拒绝旧渲染摘要。重开成功替换的包，选择新绑定 WAV，并观察撤销与重做时精确恢复 ZIP。[替换的保存与撤销](../../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

参考宿主拒绝冻结通道的原设备控制编辑，但接受推子调整。组合操作在同一修订发布解除与源编辑。第二步失败保留冻结项目，成功只使用一次条件式保存和撤销。[冻结编辑与组合操作](../../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

独立采集可包含被拒的设备编辑、失败或成功的组合操作以及撤销、重做。验证器比较包字节、隔离混音信号和报告的修订变化。现有结果使用合成采集。[扩展 DAW 采集](../../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

可选命令行入口提供采集要求，运行适配器并核验输出。测试使用模拟子进程。独立 DAW 证据需要连接到实际混音器和项目操作的适配器。[适配器接口](../../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

重新渲染配置验证混音器保存竞争、旧存储修订及渲染摘要被拒、两个 WAV 绑定及撤销重做的精确恢复。将采集信号与相应绑定渲染比对，并记录报告的所选素材。[重新渲染采集](../../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

全轨解除采集在一条 MIDI 和一条音频轨道冻结的情况下，核对保存竞争及旧摘要被拒。验证解除后的两个输入及撤销、重做后的精确 ZIP。[全轨采集流程](../../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

MIDI 参考运行使用测试乐器和插入比较冻结前后 360,000 个 PCM 帧。冻结时降低推子会改变推子后发送，推子前发送保持原电平。解除恢复乐器和插入，同时保留新推子电平。两套 SDK 都公开已保存发送抽头。实际 DAW 和插件播放待集成验证。[信号流和测量](../../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

初次播放和事务验收应使用一个 MIDI 通道及一个音频通道，验证无双重播放、保留原始链和字节、冻结时可编辑混音器，并拒绝过期或不完整的提交。

开发 SDK 在暂存冻结或解除之前检查原始音频区域。声明的源帧窗口必须在绑定素材内，淡变时长必须在区域内。对识别的整数 PCM WAVE，还用绑定字节核对帧数、采样率及声道数。检查失败阻止生成候选。[暂存和源范围示例](../../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

暂存会检查目标通道上活动 Portable DSP 的图、槽映射与资源绑定。在冻结区间或解除后的整个实时播放时间轴共同检查布尔型 `deviceControl.enabled` 和 `deviceControl.bypass`。同 tick 控制点一起生效，终点不含在内。Production 变更时，在同一候选更新 Portable DSP 的 Production 固定引用及其 Manifest 摘要。为解除保留图和资源。宿主核验设备执行。[Portable DSP 依赖示例](../../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

采集流程接受 MIDI 轨道或单个原生音频区域的六个 OSTFP 检查点及各四个 PCM 分轨。对音频区域，解析原 WAV 并核验源偏移及时间轴位置。比较保存状态和每个采集信号，含旧操作遭拒及撤销。此流程用合成采集测试；独立 DAW 证据须来自实际混音器和项目操作。[采集流程和核验命令](../../examples/sdk/track-freeze/README.md#check-a-daw-capture)
