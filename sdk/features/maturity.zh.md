# 各功能的成熟度

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← 功能目录](README.zh.md) · [兼容性表](compatibility.zh.md)

<!-- Generated from sdk/features/daw.json, integration.json, maturity.json and tools-access.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[符号说明](#legend) · [各目标集成情况](#integration) · [DAW 各功能的 SDK 成熟度](#daw) · [功能成熟度与依据](#details)

<a id="status"></a>
## 开发状态概览

◎ 仅限已发布的 SDK 承诺，或经过旧客户端或固定旧实现比对的版本化 ABI。◆ 表示所列条件下已与 SDK 1.1.27 比对。实际运行可靠性需单独验证。R 表示回归测试不一致。

同一功能的稳定部分、扩展和限制分别判定。数量按范围统计，不代表完成率。

**实现与提供情况**  ◎ 稳定保证 **6** · ◆ 已与 1.1.27 比对 **10** · ◐ 有限支持 **29** · P 预览版 **50** · △ 实验阶段 **34** · E 参考示例 **48**

**规划与缺口**  ◇ 规划中 **2** ([外部分析请求](#scope-analysis-external) / [多设备同步播放](#scope-network-playback)) · × 暂不支持 **1** ([按乐器分轨](#scope-stems))

**验证与保证限制**  ? 未验证 **16** ([DAW 播放定位显示](#scope-playback-verification) / [扫描仪与 DAW 接入](#scope-recognition-verification) / [按文字生成整首成品音频](#scope-gen-full-song) / [外部 AI 与 DAW 编曲接入](#scope-arrangement-verification) / [伴奏的 DAW 回放与听感](#scope-groove-verification) / [音高编辑听感评估](#scope-audition-verification) / [歌词自动注音](#scope-singing-auto-pronunciation) / [歌词清晰度与自然度](#scope-singing-quality) / [外部 MIDI 输入](#scope-midi-device) / [外部设备多通道录音](#scope-audio-device) / [自动降噪与音频输出](#scope-noise-reduction) / [从歌声自动提取歌词](#scope-singing-transcription) / [独立 DAW 同步验证](#scope-sync-daw) / [AUv2 宿主](#scope-auv2) / [跨设备协作](#scope-network-devices) / [歌声编辑器内回放](#scope-vocal-editor-check)) · ! 无保证 **3** ([Rust crate · 编译器 ABI](#scope-rust-abi) / [Keys · 实时处理时限](#scope-keys-deadline) / [DSP · 实时播放时限](#scope-dsp-realtime))

**职责与范围**  H 宿主负责 **5** · — 范围之外 **2** ([PCM 审核与听感](#scope-pcm-quality) / [AAX 适配器](#scope-aax))

<a id="integration"></a>
## 各目标集成情况

[文件转换](#area-conversion) · [乐谱与工程](#area-files) · [钢琴卷帘与 MIDI 编辑](#area-midi-editing) · [记谱与编辑](#area-notation) · [音乐生成与各声部](#area-arrangement) · [多小节编曲与节奏](#area-composition) · [保留原演奏的局部再生成](#area-regeneration) · [生成方案的比较、试听与采纳](#area-generation-review) · [播放控制、速度与拍号](#area-transport) · [音源与 DSP](#area-sound) · [音高与音频编辑](#area-pitch) · [歌声合成、发音与配唱](#area-voice) · [演唱表现与听感评估](#area-voice-expression) · [歌声宿主集成、回放与重新合成](#area-voice-host) · [音频分析、语音与歌词](#area-analysis) · [噪声排查与降噪](#area-noise) · [音源分离与 WAV 导出](#area-separation) · [Tools 发现与协商](#area-tools) · [Tools 乐谱编辑与保存](#area-score-tools) · [Tools 工程同步](#area-project-sync) · [通过 Tools 控制插件](#area-plugin-control) · [各插件格式的宿主支持](#area-plugin-formats) · [网络协作](#area-network)

- **DAW · D 开发版 (24)**　[和弦与音阶分析](#scope-theory) · [OSTF Lite](#scope-lite) · [OSTFP 乐谱提取与打包](#scope-package-conversion) · [乐谱与 MIDI 互转 · SMF 0/1](#scope-score-midi) · [ChordPro 导出](#scope-chordpro) · [立体声导出 · 7 种格式](#scope-rendered-audio) · [音频素材互转 · WAV、AIFF、FLAC](#scope-pcm-exchange) · [MIDI 事件互转 · SMF 0/1](#scope-midi-events) · [DAWproject 音符双向转换](#scope-exchange-dawproject) · [MusicXML 双向转换](#scope-musicxml-roundtrip) · [MusicXML 4.0 · 部分导入](#scope-musicxml) · [压缩 MXL 互转](#scope-mxl) · [乐谱 PDF 导出 · OSTF → PDF](#scope-pdf-export) · [Core 速度与拍号图](#scope-core-tempo-meter-map) · [离线串联 DSP](#scope-serial) · [离线音高处理](#scope-pitch) · [音频时间变形渲染](#scope-warp-render) · [外部歌声引擎](#scope-singing-host) · [实际 DAW、插件和实时播放](#scope-singing-host-verification) · [歌声工程双向转换 · SVP](#scope-exchange-svp) · [歌声工程双向转换 · VSQX](#scope-exchange-vsqx) · [歌声工程双向转换 · USTX](#scope-exchange-ustx) · [音频片段裁剪与移动](#scope-native-audio-region-edit) · [单个演奏段的音频 Comp 选择](#scope-audio-visit-comp-selection)
- **DAW · ● 已接入 (6)**　[乐曲与工程读写](#scope-score-io) · [插件发现与加载](#scope-tools-runtime) · [音符力度编辑](#scope-tool-velocity) · [音符拆分](#scope-tool-split) · [添加音阶](#scope-tool-scale) · [VST3 宿主](#scope-hosts)
- **DAW · ✓ 实测 (4)**　[正弦波音源](#scope-sine) · [Portable DSP 分块处理](#scope-dsp) · [滤波与均衡](#scope-filters) · [动态处理](#scope-dynamics)
- **插件 · T 测试宿主 (21)**　[OSTF Synth · CLAP 乐器](#scope-instrument-clap) · [插件发现与加载](#scope-tools-runtime) · [音符力度编辑](#scope-tool-velocity) · [音符拆分](#scope-tool-split) · [添加音阶](#scope-tool-scale) · [Project Sync · 变更通知](#scope-sync-view) · [读取插件参数](#scope-param-list) · [实时修改参数](#scope-param-write) · [参数值与名称变更通知](#scope-param-notify) · [音频块内自动化](#scope-param-block) · [增改和删除自动化点](#scope-param-points) · [独立控制多个实例](#scope-param-pair) · [插件状态保存与恢复](#scope-param-state) · [查看与重排效果链](#scope-chain-order) · [插入效果](#scope-chain-add) · [删除效果](#scope-chain-remove) · [替换与缺失恢复](#scope-chain-replace) · [外部应用控制](#scope-tools-client) · [VST3 宿主](#scope-hosts) · [CLAP 宿主](#scope-clap) · [AUv3 宿主](#scope-au)
- **插件 · ✓ 实测 (4)**　[正弦波音源](#scope-sine) · [Portable DSP 分块处理](#scope-dsp) · [滤波与均衡](#scope-filters) · [动态处理](#scope-dynamics)
- **插件 · D 开发版 (2)**　[外部歌声引擎](#scope-singing-host) · [实际 DAW、插件和实时播放](#scope-singing-host-verification)
- **外部设备 · ◇ 规划中 (18)**　[OSTFP 乐谱提取与打包](#scope-package-conversion) · [乐谱与 MIDI 互转 · SMF 0/1](#scope-score-midi) · [ChordPro 导出](#scope-chordpro) · [立体声导出 · 7 种格式](#scope-rendered-audio) · [音频素材互转 · WAV、AIFF、FLAC](#scope-pcm-exchange) · [MIDI 事件互转 · SMF 0/1](#scope-midi-events) · [DAWproject 音符双向转换](#scope-exchange-dawproject) · [MusicXML 双向转换](#scope-musicxml-roundtrip) · [MusicXML 4.0 · 部分导入](#scope-musicxml) · [压缩 MXL 互转](#scope-mxl) · [MusicXML 4.0 · Python CLI 导出](#scope-xml-export) · [乐谱识别 · PDF / PNG → OSTF](#scope-recognition) · [乐谱 PDF 导出 · OSTF → PDF](#scope-pdf-export) · [歌声工程双向转换 · SVP](#scope-exchange-svp) · [歌声工程双向转换 · VSQX](#scope-exchange-vsqx) · [歌声工程双向转换 · VPR](#scope-exchange-vpr) · [歌声工程双向转换 · USTX](#scope-exchange-ustx) · [VSQ / UST](#scope-legacy-vocal-files)
- **外部设备 · O 系统输出 (8)**　[Keys · 分块合成](#scope-keys) · [Keys · 实时处理时限](#scope-keys-deadline) · [Portable DSP · 原生 C ABI](#scope-native-dsp) · [DSP · 实时播放时限](#scope-dsp-realtime) · [Portable DSP 分块处理](#scope-dsp) · [动态处理](#scope-dynamics) · [立体声延迟](#scope-delay) · [响度与频谱](#scope-meters)

- 在下方功能表中横向比较各个目标。链接指向相应路径与环境的依据。
- **实测**表示已在实际 DAW 中运行。**已接入**表示在公开应用代码中确认接入，**开发版**仅限开发构建。**测试宿主**表示已在参考宿主中验证插件加载或处理。
- **系统输出**指 Windows WASAPI 测量，含静音测试。具体外设型号、麦克风输入、实体 MIDI 连接及处理时限需单独验证。
- **已有组件**需要集成，**仅示例**供原型参考，**文件交换**仅传递数据。**需实现**由宿主负责，**未确认**表示证据不足，**不支持**表示当前无可用途径，**—** 表示不适用。
- 实测包括 VST3 正弦波音源、CLAP 增益与滤波器、压缩器侧链。插件栏也包括宿主加载插件的情况，仅涵盖所记录的配置。

<a id="daw"></a>
## DAW 各功能的 SDK 成熟度

评级仅涵盖各行所列的 SDK 处理，并列出宿主负责的部分。开发状态统计不重复计入本表。

[钢琴卷帘与 MIDI 编辑](#area-midi-editing) · [节奏量化](#scope-quantize)

[符号说明](#legend) · **状&#8288;态**　**◎** 稳定保证 · **◆** 已与 1.1.27 比对 · **◐** 有限支持 · **P** 预览版 · **△** 实验阶段 · **E** 参考示例 · **H** 宿主负责

**DAW / PLG / EXT**　**✓** 实测 · **●** 已接入 · **D** 开发版 · **T** 测试宿主 · **O** 系统输出 · **A** 已有组件 · **E** 仅示例 · **H** 需实现 · **?** 未确认 · **◇** 规划中 · **—** 不适用

**Tools**　**✓** 可提议修改 · **◐** 部分操作可用 · **H** 宿主负责 · **?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [读写 OSTFP](#scope-score-io) | **◎** | [●](../../docs/STUDIO_INTEGRATION.zh.md#ostfp) | ? | — | ? | **SDK**　打开支持的乐谱与工程，保留原始字节并打包乐谱。<br>**宿主**　文件选择与自动保存 |
| [播放、停止与循环（帧控制）](#scope-transport-frame-control) | **◐** | A | ? | — | ? | **SDK**　Python 计算播放、停止、定位及循环的读取区间。<br>**宿主**　音频设备时钟与音源及 DSP 的状态恢复 |
| [多轨录音](../../examples/sdk/effects-host/FEATURES.tsv) | **H** | H | ? | ? | H | **SDK**　WASAPI 示例验证输出，未确认多轨输入。<br>**宿主**　设备输入、录音待命、监听与写盘 |
| [实时 MIDI 录制](../reference/python/score.md#read_core_midi_event_window) | **H** | H | ? | ? | H | **SDK**　可读取 Core 已存事件，未确认实时采集。<br>**宿主**　MIDI 端口、时间戳与延迟补偿 |
| [MIDI 文件交换](#scope-score-midi) | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | **SDK**　通过 SDK 在 Core 音符和 PPQ 格式 SMF 0/1 间转换。<br>**宿主**　分配轨道并核对损失 |
| [速度与拍号图](#scope-core-tempo-meter-map) | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#studio-b) | ? | — | ? | **SDK**　读取 Core 的完整变速和拍号，并换算源 Tick 与音频帧。<br>**宿主**　节拍器、外部时钟和设备播放 |
| [音频片段编辑（裁剪与移动）](#scope-native-audio-region-edit) | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | ? | — | ? | **SDK**　在无设备的 OSTFP 中生成素材裁剪和时间轴移动候选，保留原始 WAV。<br>**宿主**　波形显示、交叉淡化编辑、确认与撤销 |
| [多遍录音选段（按演奏段选择）](#scope-audio-visit-comp-selection) | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | ? | — | ? | **SDK**　为一次反复选择现有 Comp、静音或恢复默认值，并保留其他反复与素材。<br>**宿主**　分层录制、试听与创建新 Comp |
| [音频时间伸缩与变形](#scope-warp-render) | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | ? | — | ? | **SDK**　导出 DAWproject 片段并保调伸缩<br>**宿主**　实时播放与变速标记编辑 |
| [离线单声道移调](#scope-pitch) | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | A | ◇ | ? | **SDK**　通过音高 ABI 渲染单声道 PCM16。<br>**宿主**　选择区间并提供音高数据 |
| [撤销与重做](#scope-arrangement) | **E** | E | ? | — | [H](#scope-tool-save) | **SDK**　SQLite 示例可在重启后恢复编曲历史。<br>**宿主**　跨编辑器的统一历史管理 |
| [键盘音源合成](#scope-keys) | **◎** | A | A | [O](effects.zh.md#keys) | ? | **SDK**　Windows x64 的 Keys ABI 1 可生成音频块并恢复状态。<br>**宿主**　MIDI 调度与设备时限管理 |
| [采样器与鼓垫](#scope-native-package) | **H** | H | ? | — | H | **SDK**　可读取包内素材，未确认通用采样器。<br>**宿主**　键域、力度分层与发声分配 |
| [通道混音台](#scope-dsp) | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　分块增益处理与平滑音量变化。<br>**宿主**　轨道求和、声像法则、独奏与静音 |
| [总线、发送与侧链](#scope-dynamics) | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　串联压缩器支持外部检测信号。<br>**宿主**　总线路由、返回与延迟补偿 |
| [串联插入效果](#scope-serial) | **◆** | [D](../../docs/STUDIO_INTEGRATION.zh.md#dsp) | ? | — | ? | **SDK**　已比对从初始状态离线处理的 Portable DSP 1.0.0 单声道和立体声效果链。<br>**宿主**　指定处理顺序并提供缓冲区 |
| [参数自动化](#scope-param-points) | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | [✓](#scope-param-points) | **SDK**　按 OSTFP 源时间刻度编辑设备阶梯控制点。<br>**宿主**　录制操作、曲线插值与回放调度 |
| [第三方插件](#scope-tools-runtime) | **△** | [●](../../docs/STUDIO_INTEGRATION.zh.md#tools) | [T](compatibility.zh.md#hosts) | — | [◐](#scope-param-list) | **SDK**　参考宿主已验证部分 VST3、CLAP 和 AUv3 配置。<br>**宿主**　扫描、故障隔离与逐个兼容验证 |
| [响度与频谱测量](#scope-meters) | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　C++17 仪表分析输入样本。<br>**宿主**　指定测量点并绘制仪表 |
| [轨道冻结](../reference/python/archive.md#stage_draft_track_freeze) | **△** | A | ? | — | ? | **SDK**　草案接口保存已验证的渲染音频并保留源素材。<br>**宿主**　轨道渲染与播放源切换 |
| [混缩与 WAV 导出](compatibility.zh.md#formats) | **E** | E | ? | — | ? | **SDK**　串联 DSP 生成 PCM，离线示例展示 WAV 写入。<br>**宿主**　渲染全部音轨、混合总线、处理尾音并编码 |
| [分轨导出](#scope-vocals) | **E** | E | ? | — | ? | **SDK**　Node 和 C# 示例可交换两个合成歌声分轨。<br>**宿主**　选择任意轨道或总线并批量导出 |
| [网络协作](#scope-network-standalone) | **E** | E | ? | ? | ? | **SDK**　批准 WAV 替换提案，通过双向 TLS 发送并导出已保存的工程。<br>**宿主**　宿主负责用户注册、证书签发与吊销及跨设备信任策略。 |
| [工程间音符交换](#scope-exchange-dawproject) | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | **SDK**　开发版 Python CLI 支持 DAWproject 音符和力度互转，并通过可选 LibreSVIP 在六种歌声格式之间转换音符和歌词。<br>**宿主**　检查损失并验证目标软件 |
| [歌手分配与歌声恢复](#scope-voice-binding) | **E** | E | ? | — | ? | **SDK**　双声部 IPA 示例支持选择性重合成和已验证 WAV 回放。<br>**宿主**　管理配唱、声库与回放策略 |

<a id="details"></a>
## 功能成熟度与依据

点击功能名称查看依据。评级仅适用于所列接口和环境。 本文使用机器辅助编写。

[文件转换](#area-conversion) · [乐谱与工程](#area-files) · [钢琴卷帘与 MIDI 编辑](#area-midi-editing) · [记谱与编辑](#area-notation) · [音乐生成与各声部](#area-arrangement) · [多小节编曲与节奏](#area-composition) · [保留原演奏的局部再生成](#area-regeneration) · [生成方案的比较、试听与采纳](#area-generation-review) · [播放控制、速度与拍号](#area-transport) · [音源与 DSP](#area-sound) · [音高与音频编辑](#area-pitch) · [歌声合成、发音与配唱](#area-voice) · [演唱表现与听感评估](#area-voice-expression) · [歌声宿主集成、回放与重新合成](#area-voice-host) · [音频分析、语音与歌词](#area-analysis) · [噪声排查与降噪](#area-noise) · [音源分离与 WAV 导出](#area-separation) · [Tools 发现与协商](#area-tools) · [Tools 乐谱编辑与保存](#area-score-tools) · [Tools 工程同步](#area-project-sync) · [通过 Tools 控制插件](#area-plugin-control) · [各插件格式的宿主支持](#area-plugin-formats) · [网络协作](#area-network)

<a id="legend"></a>
### 符号说明

**成熟度**

**◎** 稳定保证 · **◆** 已与 1.1.27 比对 · **R** 测试不一致 · **◐** 有限支持 · **P** 预览版 · **C** 候选版 · **△** 实验阶段 · **E** 参考示例 · **◇** 规划中 · **×** 暂不支持 · **?** 未验证 · **!** 无保证 · **H** 宿主负责 · **—** 范围之外

**集成情况**　DAW · PLG = 插件 · EXT = 外部设备

**✓** 实测 · **●** 已接入 · **D** 开发版 · **T** 测试宿主 · **O** 系统输出 · **A** 已有组件 · **E** 仅示例 · **F** 文件交换 · **H** 需实现 · **?** 未确认 · **◇** 规划中 · **×** 不支持 · **—** 不适用

**OSTF Tools**　**✓** 可提议修改 · **◐** 部分操作可用 · **E** 仅参考示例 · **H** 宿主负责 · **?** 路径未确认 · **×** 不可用 · **—** 不适用

Tools 列表示 OSTF Tool 可向宿主请求的操作。双方须协商操作，由宿主授权并决定是否采纳。仅确认 SDK API 时标为 ?，Tools 自身机制标为 —。

点击带链接的符号可查看验证依据。

- 稳定保证仅适用于所列输入和接口。有限支持表示已实现的扩展，预览版可能变更，候选版供评估。
- 实验阶段指原型，参考示例仅涵盖示例流程。规划中表示有明确计划，暂不支持表示没有符合条件的实现。
- 未验证表示缺乏验证记录。无保证表示即使已有测量结果也不承诺时限等特性。宿主职责和明确排除的范围不计入待开发任务。

<a id="area-conversion"></a>
## 文件转换

[◇ 外部设备和 LLM 通过宿主请求转换的设计方案（未实现）](../../examples/sdk/external-conversion.md#plan.zh)

[符号说明](#legend) · **状&#8288;态**　**◎** 稳定保证 · **P** 预览版 · **△** 实验阶段 · **?** 未验证

**DAW / PLG / EXT**　**D** 开发版 · **F** 文件交换 · **?** 未确认 · **◇** 规划中 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [OSTFP 乐谱提取与打包](../../examples/sdk/conversion-host/README.md#packaged.zh)<a id="scope-package-conversion"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64、C++20。1.4/2.0 单乐谱往返，17个1.1/1.2文件中乐谱字节一致。无会话迁移，Studio 开发版已验证转换。 已测5 MiB。 |
| [乐谱与 MIDI 互转 · SMF 0/1](../../examples/sdk/conversion-host/README.md#score-midi.zh)<a id="scope-score-midi"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 C++20。SMF 0/1 与 OSTFP 1.2/2.0 往返。FIFO 核对 8 轨 1914 音。支持补齐小节、再触发、单轨、无音符导出、组合选择、曲长计算、末尾延长和运行状态。通道 1/7 拆分后合并保留两个和弦，同时起音须等长。 |
| [ChordPro 导出](../../examples/sdk/conversion-host/README.md#chordpro.zh)<a id="scope-chordpro"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 C++20。55个和弦、32个短句。Core 6 和 OSTFP 2 的编辑中短句、已保存短句、8个歌词单元和读音一致。仅初始拍号与速度。未测界面。 |
| [立体声导出 · 7 种格式](../../examples/sdk/conversion-host/README.md#render.zh)<a id="scope-rendered-audio"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 · C++20 · PyAV 16.0.1 · WAV/AIFF/FLAC/Vorbis/Opus/MP3/AAC. 播放长度 4801 帧，AAC 报告 319 帧解码填充。混音由宿主完成，Studio 开发版已验证导出。 |
| [音频素材互转 · WAV、AIFF、FLAC](../../examples/sdk/conversion-host/README.md#pcm.zh)<a id="scope-pcm-exchange"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64、C++20。SoundFile 0.13.1 在六个方向核对PCM16/24采样。限4 MiB。无混音，Studio 开发版已验证转换。 可选16 MiB。 |
| [MIDI 事件互转 · SMF 0/1](../../examples/sdk/conversion-host/README.md#midi.zh)<a id="scope-midi-events"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 C++20、960 PPQ。SMF 0/1 往返绝对时刻、速度、拍号、歌词和控制事件。已测 5 MiB。编辑中的音符可导出为 SMF 1 单轨，核对同音重发顺序。识别音符与事件 JSON。导入时宿主配对音符。不支持 SMPTE。 |
| [DAWproject 音符双向转换](conversion.zh.md#dawproject)<a id="scope-exchange-dawproject"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 · OSTFP 1.2/2.0 往返音频、音符、混音。跨轨声像与音量，可选片段声像线性化、延长末尾、振幅和循环写入 PCM24。支持发送和鼓轨。Core 5.2/6 和 OSTFP 导出混音和音符循环。恢复循环、共享录音层级、伸缩点及子轨音符（秒限一组）及声像与增益。音频限256段。外部DAW未测。组合、尾静音、尾音、循环终点、混合引用、父子裁剪、拍秒混组、秒曲线及空片段。 |
| [MusicXML 双向转换](conversion.zh.md#musicxml-io)<a id="scope-musicxml-roundtrip"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 C++20。XML/MXL 经 OSTFP 1.2/2.0 往返。分轨查谱、选版、核对文件。38 次移调、30 种调、实音与记谱和弦、指法、弦号和品位。旋律与打击乐混排、错拍八分音符、第 10 通道及叉形符头。 1–2 声部双谱表及三和弦可配合调弦报告往返。可核对缩进和换行变化。验证 960 PPQ、188 个音符和休止符及变调夹省略。 分谱通道 1–16。 |
| [MusicXML 4.0 · 部分导入](conversion.zh.md#musicxml-import)<a id="scope-musicxml"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.zh.md#musicxml) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | 从未压缩文件将初始速度导入 Core，或按小节映射将一组有限反复导入 Core 或 OSTFP。 [SDK 1.0 · musicxml-opening-tempo / musicxml-repeat](../../docs/releases/SDK-1.1.27.md) · [验证](../python/tests/test_bytes.py) |
| [压缩 MXL 互转](conversion.zh.md#musicxml-io)<a id="scope-mxl"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Python CLI，单份乐谱，限 1 MiB。核对清单、CRC 和 XML，完成五例往返。 已核对符杠。 C++20 · XML/MXL · 无标记时支持 fallbackBpm |
| [MusicXML 4.0 · Python CLI 导出](../../examples/sdk/musicxml-playback/export.md#export.zh)<a id="scope-xml-export"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 Python CLI。XSD 和 Verovio 5.6.0 验证 118 种连音和 46 种休止弱起。往返验证 MXL、指法、弦号和品位及单行打击乐。未测 DAW 或音频。 1–2 声部双谱表及三和弦可配合调弦报告往返。 |
| [乐谱识别 · PDF / PNG → OSTF](conversion.zh.md#recognition)<a id="scope-recognition"></a> | **△** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | 仅限经复核的 PDF/PNG 样例。重新读取 Core 候选，核对音符标识、音高、起止时间及批准内容。 |
| [乐谱 PDF 导出 · OSTF → PDF](conversion.zh.md#pdf-export)<a id="scope-pdf-export"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 C++20，ReportLab 4.4.10。Core 6 和 OSTFP 1.2/2.0。高音谱号一至两个声部或单声部打击乐。3/4 或 4/4，1–64 小节。支持和弦、指板谱、延音线、指法和歌词。打击乐支持叉形符头、相邻符头、十六分音符及休止符、混合符杠和共用符干。未测界面。 |
| [扫描仪与 DAW 接入](conversion.zh.md#recognition)<a id="scope-recognition-verification"></a> | **?** | ? | ? | ? | ? | 使用随附文件和模拟扫描测试，尚未验证实际扫描仪及 DAW 接入。 |
| [歌声工程双向转换 · SVP](conversion.zh.md#svp)<a id="scope-exchange-svp"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 · SVP 113。往返主旋律194音及和声10音。核对8192声部的顺序、音高、时值、歌词和 ID。支持反复、选段、编辑中的歌声分类和轨道名称。不含调声。编辑器未测。100 仅导出。 取整前分配声部。 未指定声部可保留、排除或停止。 歌词可跨禁用片段和触发音。保留提前音和组合中超出片段的音符，核对 OSTFP 摘要。 |
| [歌声工程双向转换 · VSQX](conversion.zh.md#vsqx)<a id="scope-exchange-vsqx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 · VSQX 4。往返主旋律194音及和声10音。核对16声部的顺序、音高、时值、歌词和 ID。支持反复、选段、编辑中的歌声分类和轨道名称。不含调声。编辑器未测。已测日文长 ID。 取整前分配声部。 未指定声部可保留、排除或停止。 歌词可跨禁用片段和触发音。保留提前音和组合中超出片段的音符，核对 OSTFP 摘要。 |
| [歌声工程双向转换 · VPR](conversion.zh.md#vpr)<a id="scope-exchange-vpr"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | 开发版 Python CLI 和 LibreSVIP 2.9.3。核对三轨 24 音的音高、起止时间和歌词，验证四种格式间 12 个方向的直转。补全空轨名。 |
| [歌声工程双向转换 · USTX](conversion.zh.md#ustx)<a id="scope-exchange-ustx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | Windows x64 · USTX 0.6。往返主旋律194音及和声10音。核对8192声部的顺序、音高、时值、歌词和 ID。支持反复、选段、编辑中的歌声分类和轨道名称。不含调声。编辑器未测。 取整前分配声部。 未指定声部可保留、排除或停止。 歌词可跨禁用片段和触发音。保留提前音和组合中超出片段的音符，核对 OSTFP 摘要。 |
| [VSQ / UST](../../examples/sdk/vocal-cli.md#guide.zh)<a id="scope-legacy-vocal-files"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.zh) | ? | 开发版 Python CLI，Shift_JIS 假名。VSQ 三轨 24 音，UST 单轨 8 音。单声部验证六种格式间全部 30 个方向。 |
| [歌声编辑器内回放](../../examples/sdk/note-exchange.md#guide.zh)<a id="scope-vocal-editor-check"></a> | **?** | ? | ? | — | ? | 重读时核对了音符，未验证在目标产品中的加载和歌声合成。 |

<a id="area-files"></a>
## 乐谱与工程

[符号说明](#legend) · **状&#8288;态**　**◎** 稳定保证 · **◆** 已与 1.1.27 比对 · **◐** 有限支持 · **E** 参考示例 · **?** 未验证 · **!** 无保证 · **H** 宿主负责 · **—** 范围之外

**DAW / PLG / EXT**　**●** 已接入 · **D** 开发版 · **A** 已有组件 · **H** 需实现 · **?** 未确认 · **—** 不适用

**Tools**　**H** 宿主负责 · **?** 路径未确认 · **—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [乐曲与工程读写](../SCOPE.json)<a id="scope-score-io"></a> | **◎** | [●](../../docs/STUDIO_INTEGRATION.zh.md#ostfp) | ? | — | ? | TypeScript 和 Python 可打开支持的 Core 和 OSTFP，保留原始字节并打包乐谱。重复绑定的诊断单独评估。 [SDK 1.0 · project-byte-preservation](../../docs/releases/SDK-1.1.27.md) · [验证](../python/tests/test_bytes.py) |
| [Manifest 重复绑定诊断](../PROJECT_BINDING_DIAGNOSTICS.ja.md)<a id="scope-manifest-duplicate-diagnostic"></a> | **◎** | A | ? | — | ? | Windows 上 Python 和 JavaScript 的重复绑定错误码与位置和 SDK 1.1.27 一致。TypeScript 验证失败时还标出资源，并保留原始字节。 [OSTFP · duplicate binding diagnostic](../PROJECT_BINDING_DIAGNOSTICS.ja.md) · [验证](../python/tests/test_bytes.py) |
| [Package C · 读取预检](../FEATURES.tsv)<a id="scope-native-package"></a> | **◐** | A | ? | — | ? | ABI 1 核验原始文件和指定素材，返回经验证的乐谱摘要。 |
| [Package C · 扩展报告](../SCOPE.json)<a id="scope-package-report"></a> | **◐** | A | ? | — | ? | ABI 1 返回各操作的判断、已验证的外部素材与可解析的保留音频引用。播放需另行检查。 |
| [OSTFP 读取（C++）](../cpp/README.md#ostfp-stable-reading)<a id="scope-native-package-languages"></a> | **◐** | A | ? | — | ? | C++17 只读源码契约适用于支持的 ZIP32 版本组合及 ASCII 路径。 |
| [Rust · OSTFP 读取](../rust/README.md)<a id="scope-rust"></a> | **◐** | A | ? | — | ? | 仅验证支持的版本组合、ASCII 路径和 ZIP32 只读源码接口。 |
| [Rust · 通过 Package C 实现二进制兼容](../../examples/sdk/package-c-rust/README.md)<a id="scope-rust-package-c-binary"></a> | **E** | A | ? | — | ? | Windows x64 上，同一个 Rust 可执行文件可以使用不同的兼容 Package C ABI 1 DLL 预检 OSTFP。 |
| [Rust crate · 编译器 ABI](../rust/README.md#package-c-binary-boundary)<a id="scope-rust-abi"></a> | **!** | — | — | — | ? | Rust 1.85.1 和 1.86.0 会拒绝对方的 .rlib。用相同版本重新编译，或使用已验证的 DLL C ABI。 |
| [Rust 库 · 可替换的乐曲读取器](../rust/score-c-abi/README.md)<a id="scope-rust-score-c-abi"></a> | **◎** | A | ? | — | ? | 独立 Core 乐谱标题读取提供稳定的 C ABI v1。独立 C 客户端已在 Windows x64 / Linux x64 验证固定旧实现及 Rust 1.85.1 和 1.86.0 构建。 [Rust · Score C ABI v1](../rust/score-c-abi/README.md) · [验证](../rust/score-c-abi/check_toolchains.py) |
| [OSTF Lite](../reference/README.zh.md#lite-stable-scope)<a id="scope-lite"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-files) | ? | — | ? | TypeScript、JavaScript 和 Python 支持 Lite 1.0 转为 Core，以及约定范围内的 Core／OSTFP 转为 Lite。保存前可查看省略报告。 [SDK 1.0 · bounded-lite-conversion](../../docs/releases/SDK-1.1.27.md) · [验证](../typescript/tests/bytes.test.mjs) |
| [Lite 音符区间](../API_REFERENCE.md#read-a-lite-note-window)<a id="scope-lite-window"></a> | **◆** | A | ? | — | ? | TypeScript、JavaScript 和 Python 返回与 Lite 1.0.0 左闭右开区间重叠的音符，并保留原始起止 tick。 |
| [OSTFP 插件状态](../typescript/FEATURES.tsv)<a id="scope-plugin-state"></a> | **◆** | A | A | — | ? | 替换并重新读取独占绑定的本地 VST3、CLAP 或 AU 状态。 |
| [恢复预检](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-restore"></a> | **◆** | A | A | — | ? | 核对原件、设备、渲染器及状态，返回 blocked 或 requires-check 及原因。 |
| [插件状态应用与回放](../SCOPE.json)<a id="scope-restore-host"></a> | **H** | H | H | — | H | 宿主加载插件、应用状态并检查回读或回放，预检无法确认恢复成功。 |
| [PCM 核验](../typescript/FEATURES.tsv)<a id="scope-pcm"></a> | **◆** | A | ? | — | ? | TypeScript、JavaScript 和 Python 验证已保存的报告、素材的完整标识及包内外的来源。 |
| [PCM 审核与听感](../SCOPE.json)<a id="scope-pcm-quality"></a> | **—** | — | — | — | — | 核查已存证据的契约不包括听感评分或重新计算 PCM。 |
| [外部 MIDI 输入](maturity.zh.md#daw)<a id="scope-midi-device"></a> | **?** | H | ? | ? | ? | 文件交换和宿主发送的音符事件不能验证实体端口、时间戳或实时录制。 |

<a id="area-midi-editing"></a>
## 钢琴卷帘与 MIDI 编辑

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **P** 预览版

**DAW / PLG / EXT**　**●** 已接入 · **T** 测试宿主 · **A** 已有组件 · **E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**✓** 可提议修改 · **◐** 部分操作可用 · **—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [音符力度编辑](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-velocity"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.zh.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#compare-score-edits) | SDK 1.x Python 和 TypeScript 验证修订版 1。对单个片段直接包含的音符核对选中标识和原值，一次应用 1–127 的起音力度，保留未修改的乐谱字节。 |
| [音符拆分](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)<a id="scope-tool-split"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.zh.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | SDK 1.x Python 和 TypeScript 验证修订版 1。在单个片段内按原音符的时间范围分割所选音符。保留音高、启用状态和首个标识，其余标识由宿主分配。 |
| [钢琴卷帘音符区间](../reference/python/score.md#read_core_note_window)<a id="scope-piano-roll-note-read"></a> | **◐** | A | ? | — | [◐](#scope-midi-tool-value-transport) | Python 读取区间内重叠 Core 6 音符的音高与原始起止位置。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [在空片段中输入音符](../reference/python/score.md#stage_core_note_placements)<a id="scope-piano-roll-note-place"></a> | **◐** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 可在单个启用的空旋律片段中预备互不重叠的音符。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [控制变更（CC）](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-cc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 读取已存 Core 事件并预备 value 0–127 修改。在 Windows 无界面示例中验证保存、重开和撤销。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [音色变更（PC）](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-pc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 读取已存 Core 事件并预备 program 0–127 修改。在 Windows 无界面示例中验证保存、重开和撤销。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [弯音](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-bend"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 读取已存 Core 事件并预备 value14 0–16383 修改。在 Windows 无界面示例中验证保存、重开和撤销。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [通道触后](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-channel-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 读取已存 Core 事件并预备 value 0–127 修改。在 Windows 无界面示例中验证保存、重开和撤销。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [复音触后](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-poly-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 读取已存 Core 事件并预备 value 0–127 修改。在 Windows 无界面示例中验证保存、重开和撤销。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [移动、调整长度和删除音符](../HEADLESS_DAW.ja.md)<a id="scope-piano-roll-general-edit"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python 可在独立 Core 的单个片段中移动音符、调整长度和删除。含依赖的乐谱需另行审核。 Windows x64 已验证 Python 宿主与独立 Tool 进程的通用协议。 |
| [钢琴卷帘与 MIDI Tools 提案](../../examples/sdk/tools-editing/README.md#piano-roll-tools)<a id="scope-midi-tool-value-transport"></a> | **P** | E | ? | — | — | Windows x64 已安装 Python wheel 和独立 Tool 进程。验证五条 MIDI 控制通道、能力协商、保存、重新打开、逐字节撤销及 13 项拒绝。仅限独立 Core 6.0.0，未验证 DAW。 |

<a id="area-notation"></a>
## 记谱与编辑

[符号说明](#legend) · **状&#8288;态**　**◆** 已与 1.1.27 比对 · **P** 预览版 · **E** 参考示例 · **?** 未验证

**DAW / PLG / EXT**　**D** 开发版 · **A** 已有组件 · **E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [和弦与音阶分析](../theory/README.md)<a id="scope-theory"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-notation) | ? | E | ? | Windows x64 上 Studio 用 SDK Fit 按音长评估和弦与音阶。Node 24.24.0 的 Core 6 和 OSTFP 2 全曲报告一致。只读，不支持 Clip Choices。 |
| [乐谱布局](../score-layout/FEATURES.tsv)<a id="scope-layout"></a> | **P** | A | ? | ? | ? | 提供单谱表和小节坐标，不保证整谱排版。 |
| [单声部记谱](../../examples/sdk/notation-melody/stable.md#melody.zh)<a id="scope-melody"></a> | **◆** | A | ? | — | ? | TypeScript 和 Python，4/4 拍、PPQ 480、八分音符网格、1–64 小节。含休止与延音线的创建、替换和重读已在 Windows x64 验证 159 例。 |
| [扩展记谱](../../examples/sdk/notation-melody/voices.md#voices.zh)<a id="scope-notation-options"></a> | **◆** | A | ? | — | ? | Windows x64 TS/Python，两个声部，每和弦最多8音。1.1.27要求同时结束（72例）。开发版支持部分音在小节线处结束（117例）。分组连音往返118例，拒绝76例。未测试DAW。 |
| [钢琴谱跨谱表移动、符杠和休止符编辑](../../examples/sdk/notation-melody/staff.md#staff.zh)<a id="scope-piano-staff"></a> | **E** | E | ? | — | ? | 开发版 TS/Python，Windows x64。固定小节线的5/8、7/8符杠重组还原64例、冲突40例。弱起还原16例、冲突4例。提示性变音记号还原36例、拒绝16例。未测试 DAW。 |
| [节拍分组](../grouped-meter/FEATURES.tsv)<a id="scope-meter"></a> | **P** | A | ? | — | ? | Python 和 JavaScript 计算节拍分组，已在 Windows 命令行验证。 |
| [多小节休止符](../multi-rests/FEATURES.tsv)<a id="scope-notation"></a> | **P** | A | ? | — | ? | 显示和编辑多小节休止符。在单个分谱的固定演奏顺序中，可按播放位置展开或拆分。 |
| [多小节休止建议](../typescript/FEATURES.tsv)<a id="scope-rest-hints"></a> | **P** | A | ? | — | ? | TypeScript 和 Python 通过可选参数读取建议，不修改乐谱。 |
| [音符与和弦编辑](../FEATURES.tsv)<a id="scope-chords"></a> | **E** | E | ? | — | ? | Python 示例可编辑支持的 Core 乐谱中的音符及和弦组成音。 |
| [乐句编辑](notation.zh.md#delete)<a id="scope-phrase"></a> | **E** | E | ? | — | ? | 用于选定声部的 Python 示例，发布示例 ZIP 不扩大 SDK 稳定承诺。 |
| [节奏量化](notation.zh.md#swing-quantize)<a id="scope-quantize"></a> | **E** | E | ? | — | ? | 单声部可调力度与摇摆，位置须能用记谱网格表示。 |
| [演奏顺序与音符跟踪](notation.zh.md#playhead)<a id="scope-playback"></a> | **E** | E | ? | — | ? | 将反复段落的播放位置映射到单声部音符。 |
| [DAW 播放定位显示](notation.zh.md#playhead)<a id="scope-playback-verification"></a> | **?** | ? | ? | — | ? | 尚无在实际 DAW 中显示对应音符的验证记录。 |

<a id="area-arrangement"></a>
## 音乐生成与各声部

离线 SDK 在预设乐谱中提出和弦和音符方案。每个声部以一小节为单位，和弦进行以四小节为单位。示例长度不代表整曲长度上限。

[多小节编曲与节奏](#area-composition) · [保留原演奏的局部再生成](#area-regeneration) · [生成方案的比较、试听与采纳](#area-generation-review)

[SDK 测试](../python/tests/test_music_generation.py) · [四小节编曲](#scope-gen-four) · [文字生成整曲](#scope-gen-full-song)

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持

**DAW / PLG / EXT**　**A** 已有组件 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [四小节和弦进行](../reference/python/generation.md#generate_harmony)<a id="scope-gen-chords"></a> | **◐** | A | ? | — | ? | 指定调性和四个空小节，按大调、自然小调或和声小调每小节建议一个和弦。 |
| [终止式与进行变体](../../examples/sdk/offline-harmony.py)<a id="scope-gen-ending"></a> | **◐** | A | ? | — | ? | 可在主和弦结束、停在属和弦或用变格终止。C 大调可用 C–Am–Dm–G 衔接下句。种子从预设进行中选取。 |
| [单小节旋律](../reference/python/generation.md#generate_melody)<a id="scope-gen-lead"></a> | **◐** | A | ? | — | ? | 指定和弦和音区，在空旋律片段中生成单音。基本型在 4/4 为四个四分音符，在 6/8 为两个附点四分音符。 |
| [根音与五音低音线](../reference/python/generation.md#generate_bass)<a id="scope-gen-bass"></a> | **◐** | A | ? | — | ? | 指定根音和空低音片段。4/4 示例用一个二分音符和两个四分音符支撑和声，也支持 3/4 和 6/8。 |
| [底鼓、军鼓与踩镲](../reference/python/generation.md#generate_rhythm)<a id="scope-gen-drums"></a> | **◐** | A | ? | — | ? | 指定鼓组中的三个音色槽，生成一小节鼓点。6/8 测试分两组共八次击打，播放还需要音源。 |
| [同一小节的三个声部](../reference/python/generation.md#generate_phrase)<a id="scope-gen-phrase"></a> | **◐** | A | ? | — | ? | 基于同一预设小节生成旋律、低音和鼓。6/8 测试有两个旋律音、两个低音和八个鼓点。 |

<a id="area-composition"></a>
## 多小节编曲与节奏

[符号说明](#legend) · **状&#8288;态**　**△** 实验阶段 · **E** 参考示例

**DAW / PLG / EXT**　**E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**E** 仅参考示例 · **?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [两小节乐句](../../examples/sdk/offline-phrase-sequence.py)<a id="scope-gen-two"></a> | **E** | E | ? | — | ? | Python 示例逐小节生成，两个小节均通过检查后才写出。固定使用 3/4、4/4 或 6/8。 |
| [带和弦的四小节三声部编曲](../../examples/sdk/compose-offline.py)<a id="scope-gen-four"></a> | **E** | E | ? | — | ? | 在 Core 或 OSTFP 中准备四小节片段。3/4 示例生成 4 个和弦、12 个旋律音、8 个低音和 36 次击打。6/8 示例为 4 个和弦、8 个旋律音、8 个低音和 32 次击打。 |
| [从前奏后生成四小节](../../examples/sdk/composition-mixed-meter.ostf)<a id="scope-gen-intro"></a> | **E** | E | ? | — | ? | 使用 compose-offline.py 从 4/4 前奏后的第 1920 Tick 开始，生成四小节 6/8。若从零开始则跨越拍号变化，程序拒绝生成。 |
| [段落结构与轨道分配](../../examples/sdk/scoped-generation/README.md#staged)<a id="scope-gen-layout"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged) | 从宿主提供的模板选择段落顺序和轨道角色，再依次生成和声与各声部候选。需预先准备片段。 |
| [动机重复与变奏](../../examples/sdk/scoped-generation/README.md#motif)<a id="scope-gen-motif"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#motif) | 四小节示例前两小节重复 C–E–G–E，结尾变为 C–G–E–C。低音跟随和弦变化，鼓保持节拍。 |
| [休止、反拍与时值](../../examples/sdk/scoped-generation/README.md#timed-parts)<a id="scope-gen-gates"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#timed-parts) | 可将第二拍的音推迟半拍并延长至第三拍之后。四小节三声部示例的起音数从 50 减至 43。 |
| [变拍子与小节内和弦变化](../../examples/sdk/scoped-generation/README.md#group-chords)<a id="scope-gen-groups"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#group-chords) | 在 5/4 转 7/8 的片段中按已有 F–Dm–B♭ 编曲。指定拍组和和弦 ID，仅在拍组边界换和弦。 |
| [摇摆节奏与鼓过门](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#groove) | 480 PPQ 示例将反拍从第 240 Tick 推迟到第 288 Tick，仅在选定段落的最后一拍加鼓过门。 |

<a id="area-regeneration"></a>
## 保留原演奏的局部再生成

[符号说明](#legend) · **状&#8288;态**　**△** 实验阶段

**DAW / PLG / EXT**　**E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**E** 仅参考示例

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [保留原音并填补空隙](../../examples/sdk/scoped-generation/README.md#infill)<a id="scope-gen-infill"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#infill) | 保留 6/8 小节中的原有 A 音，比较前后空隙中的两个乐句方案。新音不能与保留音重叠。 |
| [保留长音重编旋律与低音](../../examples/sdk/scoped-generation/README.md#ensemble-infill)<a id="scope-gen-duet"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#ensemble-infill) | 跨越 5/4 与 7/8 时保留两个声部的 D 音，比较旋律 A 配低音 B 和相反组合。 |
| [只改写桥段旋律](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-gen-bridge"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | 指定可替换的音符 ID。桥段示例中选定的九个音符全部改变，改写仅限指定片段。 |
| [固定旋律只重写低音](../../examples/sdk/scoped-generation/README.md#retry-part)<a id="scope-gen-retry"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#retry-part) | 重新打开保存的二声部编曲，保留旋律并比较两个低音方案。可应用其中一个并撤销。 |

<a id="area-generation-review"></a>
## 生成方案的比较、试听与采纳

[符号说明](#legend) · **状&#8288;态**　**◆** 已与 1.1.27 比对 · **△** 实验阶段 · **E** 参考示例 · **?** 未验证 · **H** 宿主负责

**DAW / PLG / EXT**　**A** 已有组件 · **E** 仅示例 · **H** 需实现 · **?** 未确认 · **—** 不适用

**Tools**　**E** 仅参考示例 · **H** 宿主负责 · **?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [比较并应用两个编曲方案](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-arrangement"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | Python 与 JavaScript 比较两个三声部方案。50 个音中有 17 个旋律音不同。应用 B 后撤销可恢复原始字节。 |
| [准备试听生成的乐句](../../examples/sdk/preview-generated-phrase.py)<a id="scope-gen-audition"></a> | **E** | E | ? | — | ? | 将确认的音符转换为独立的试听 DSP 程序。成品音频还需渲染与混音。 |
| [按文字生成整首成品音频](../../examples/sdk/compose-offline.py)<a id="scope-gen-full-song"></a> | **?** | ? | ? | ? | ? | 四小节示例需要预设乐谱。尚未验证仅凭风格或情绪描述生成带人声和混音的整首录音。 |
| [调回旧方案比较](../../examples/sdk/scoped-generation/README.md#recall)<a id="scope-gen-recall"></a> | **E** | E | ? | — | ? | 比较只修改低音的版本和随后也修改旋律的版本。保留两轮历史，应用前不改变乐谱。 |
| [生成候选诊断](../../examples/sdk/generation-validation/README.md#validation.zh)<a id="scope-validation"></a> | **◆** | A | ? | — | ? | Python 和 TypeScript 验证已检查候选的七类诊断顺序、严重程度和证据引用。 |
| [候选采纳](../../examples/sdk/generation-validation/README.md#validation.zh)<a id="scope-adoption"></a> | **H** | H | H | — | H | 宿主根据诊断结果决定是否采纳候选。 |
| [外部 AI 与 DAW 编曲接入](score.zh.md#arrangement)<a id="scope-arrangement-verification"></a> | **?** | ? | ? | — | ? | 未验证外部 AI 实际连接及 DAW 内运行。 |
| [伴奏的 DAW 回放与听感](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove-verification"></a> | **?** | ? | ? | — | ? | 生成的伴奏尚未进行 DAW 回放和听感评估。 |

<a id="area-transport"></a>
## 播放控制、速度与拍号

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **△** 实验阶段 · **E** 参考示例 · **H** 宿主负责

**DAW / PLG / EXT**　**D** 开发版 · **A** 已有组件 · **E** 仅示例 · **H** 需实现 · **?** 未确认 · **—** 不适用

**Tools**　**H** 宿主负责 · **?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [播放、停止、定位与循环（帧控制）](../TRANSPORT.ja.md)<a id="scope-transport-frame-control"></a> | **◐** | A | ? | — | ? | Python 计算读取区间、末尾静音和下一位置。不同的块划分得到相同的循环帧顺序。 |
| [音频设备播放与定位后的状态恢复](../TRANSPORT.ja.md)<a id="scope-transport-device-playback"></a> | **H** | H | H | H | H | 宿主驱动音频设备，并在定位后恢复发声、MIDI 与 DSP 状态。 |
| [Core 速度与拍号图](../TEMPO_METER_MAP.ja.md)<a id="scope-core-tempo-meter-map"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#studio-b) | ? | — | ? | Python 读取 Core 5.4.0 和 6.0.0 中保存的全部变速与拍号点，保留精确 BPM 与拍组。 |
| [本地能力查询](hosts.zh.md#external-session)<a id="scope-external-session"></a> | **△** | ? | ? | E | ? | 查询宿主能力，生成候选工程、衰减音量或模拟演奏。 |
| [全局轨道试听路由](../../examples/sdk/candidate-production-host-extension.md#global-lane-audition)<a id="scope-global-lane-audition-routes"></a> | **E** | E | ? | — | ? | Python 示例通过 OSTFP 宿主扩展保存和恢复各轨道的乐器与有序效果链。设备由宿主解析。 |

<a id="area-sound"></a>
## 音源与 DSP

[符号说明](#legend) · **状&#8288;态**　**◎** 稳定保证 · **◆** 已与 1.1.27 比对 · **P** 预览版 · **?** 未验证 · **!** 无保证

**DAW / PLG / EXT**　**✓** 实测 · **D** 开发版 · **T** 测试宿主 · **O** 系统输出 · **A** 已有组件 · **H** 需实现 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Keys · 分块合成](effects.zh.md#keys)<a id="scope-keys"></a> | **◎** | A | A | [O](effects.zh.md#keys) | ? | Keys 0.27.0 在 Windows x64 保证 C ABI 1、分块渲染和 KeysState 1 恢复。 [Keys 0.27.0 · C ABI 1](../instrument-dsp/c-api/STABILITY.md) · [验证](../instrument-dsp/c-api/verify_abi.py) |
| [OSTF Synth · CLAP 乐器](../instrument-dsp/plugin/CLAP.md)<a id="scope-instrument-clap"></a> | **P** | ? | [T](../instrument-dsp/FEATURES.tsv) | ? | ? | Windows x64，MIDI 1.0、16 通道、96 个参数。参考宿主已验证自动化和状态恢复。实际 DAW 和外部 MIDI 输入尚未验证。 |
| [Keys · 实时处理时限](effects.zh.md#keys)<a id="scope-keys-deadline"></a> | **!** | ? | ? | [O](effects.zh.md#keys) | ? | 静音 WASAPI 测试中观察到两次队列空置，另一组 MMCSS Audio 测试在 7182 次补充中为零，结果取决于宿主。 |
| [正弦波音源](../portable-dsp/FEATURES.tsv)<a id="scope-sine"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | ? | ? | C++17 单音及多声部，已在 Windows 验证软件合成。 |
| [离线串联 DSP](../../examples/sdk/serial-dsp/stable.md#serial.zh)<a id="scope-serial"></a> | **◆** | [D](../../docs/STUDIO_INTEGRATION.zh.md#dsp) | ? | — | ? | TypeScript 和 Python 从初始状态处理 Portable DSP 1.0.0 单声道或立体声。Windows x64 上 SDK 1.1.27 与开发版各验证 50 例。 |
| [Portable DSP · 原生 C ABI](../portable-dsp/FEATURES.tsv)<a id="scope-native-dsp"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 需单独构建 C ABI 1，并在已安装库中逐项查询效果支持情况。 |
| [DSP · 实时播放时限](../../examples/sdk/effects-host/FEATURES.tsv)<a id="scope-dsp-realtime"></a> | **!** | ? | ? | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Windows WASAPI 参考测试出现输出队列空置，需在目标设备和缓冲长度下验证。 |
| [Portable DSP 分块处理](effects.zh.md#dsp-status)<a id="scope-dsp"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 查询已安装库。立体声 C ABI 示例支持分声道包拆分及停止后使用保留的音频和事件恢复状态。 DAW 实测为 CLAP 增益链。 |
| [滤波与均衡](compatibility.zh.md#dsp)<a id="scope-filters"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | ? | ? | 处理音频块前需准备滤波器系数。 DAW 实测为 CLAP 增益后的滤波器。 |
| [动态处理](compatibility.zh.md#dsp)<a id="scope-dynamics"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 联动压缩支持单声道或立体声侧链，通道限制因效果而异。 DAW 和插件实测仅涵盖压缩器侧链。 |
| [立体声延迟](effects.zh.md#delay)<a id="scope-delay"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | 左右交替延迟可调混合比与反馈量，已在 44.1 和 48 kHz 离线验证。 |
| [离线混响](../portable-dsp/FEATURES.tsv)<a id="scope-reverb"></a> | **P** | A | A | — | ? | 支持 Hall、Room、Plate 和反向混响，前三类 C ABI 方案限 48 kHz。 |
| [响度与频谱](../portable-dsp/FEATURES.tsv)<a id="scope-meters"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | C++17 也支持立体声分析，播放与离线测量范围不同。 |
| [外部设备多通道录音](maturity.zh.md#daw)<a id="scope-audio-device"></a> | **?** | H | ? | ? | ? | 输出与回环记录无法证明麦克风或外置音频接口录音可用。输入和监听由宿主负责。 |

<a id="area-pitch"></a>
## 音高与音频编辑

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **P** 预览版 · **△** 实验阶段 · **?** 未验证

**DAW / PLG / EXT**　**D** 开发版 · **A** 已有组件 · **E** 仅示例 · **?** 未确认 · **◇** 规划中 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [离线音高处理](../portable-dsp/FEATURES.tsv)<a id="scope-pitch"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | A | ◇ | ? | 单声道 PCM16 C ABI 和 C++ 单音测量示例。Studio 仅导出独立 WAV。 |
| [音频区间编辑](pitch.zh.md#audio-editing)<a id="scope-audio-editing"></a> | **△** | E | ? | ◇ | ? | Python 原型检查分析窗口和边界，52 个区间的 156 个 WAV 一致。 计划由宿主接收外设和 LLM 的编辑请求。 |
| [音频时间变形渲染](conversion.zh.md#dawproject)<a id="scope-warp-render"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | ? | — | ? | SDK 1.1.29 的 DAWproject 导出在 Windows x64 验证了 PCM24 保调伸缩与区间移调。需 clip_stretch，实时变速未验证。 |
| [音高曲线裁剪与延长](pitch.zh.md#audio-editing)<a id="scope-curve"></a> | **△** | E | ? | — | ? | Python 与 Node 在 12 个指定端点取整的裁剪和 48 个单音延长样本中得到一致的 WAV。 |
| [音高对比试听](pitch.zh.md#audition)<a id="scope-audition"></a> | **△** | E | ? | — | ? | 已验证浏览器静音播放和模拟回答。 |
| [音高编辑听感评估](pitch.zh.md#audition)<a id="scope-audition-verification"></a> | **?** | — | — | — | ? | 暂无听众音质评价记录。 |
| [音频片段裁剪与移动](../AUDIO_CLIP_EDITING.ja.md)<a id="scope-native-audio-region-edit"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | ? | — | ? | Python、TypeScript 和 JavaScript 为无设备的 OSTFP 2.0.0 中已绑定 PCM WAV 的片段生成编辑候选。在 Windows 验证保存、重开、PCM 和撤销。 |
| [单个演奏段的音频 Comp 选择](../TAKE_COMP_EDITING.ja.md)<a id="scope-audio-visit-comp-selection"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-pitch) | ? | — | ? | Python、TypeScript 和 JavaScript 可为单个有限演奏段选择现有 Comp、静音或保存的默认选择，并核对素材绑定。 |

<a id="area-voice"></a>
## 歌声合成、发音与配唱

Windows 参考示例按指定音符和音素离线合成，宿主为各声部选择歌手与引擎。已用二声部短句验证音频可复现，尚未评价歌声自然度与歌词清晰度。

[演唱表现与听感评估](#area-voice-expression) · [歌声宿主集成、回放与重新合成](#area-voice-host)

[符号说明](#legend) · **状&#8288;态**　**E** 参考示例 · **?** 未验证

**DAW / PLG / EXT**　**E** 仅示例 · **F** 文件交换 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [IPA 转 WAV 试听](singing.zh.md#ipa)<a id="scope-singing"></a> | **E** | E | ? | — | ? | Python 示例用于检查音符与发音位置。限定 IPA 音素、固定速度，最长 60 秒。时长限制仅适用于该示例。 |
| [日语二声部短句](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-phrase"></a> | **E** | E | ? | — | ? | 手工标注发音，每声部 15 个音，包含两处休止。互换歌手后，续合成的 PCM 仍与完整合成一致。 |
| [五种语言的手工 IPA](../../examples/sdk/offline-singing/voice-binding.md)<a id="scope-singing-ipa-languages"></a> | **E** | E | ? | — | ? | 日语、英语、西班牙语、汉语和法语短例均手工指定 IPA。按声部和事件报告不支持的符号。 |
| [歌词自动注音](../../examples/sdk/offline-singing/README.md)<a id="scope-singing-auto-pronunciation"></a> | **?** | ? | ? | — | ? | 参考宿主分别保留歌词文本与发音。尚未验证仅凭歌词自动生成演唱音素的路径。 |
| [各声部歌手与声源指定](singing.zh.md#voice-binding)<a id="scope-voice-binding"></a> | **E** | E | ? | — | ? | Node 和 CPython 测试了两种 ipa-formants/1 声源。更换低声部歌手只改变该声部 PCM。未验证商用音源库。 |
| [歌声 MIDI 交换](singing.zh.md#midi)<a id="scope-vocal-midi"></a> | **E** | F | ? | — | ? | 通过 SMF 1 交换单音歌声声部和速度、拍号变化。匹配导出报告可恢复两个片段，不保留音标和音色。 |
| [C++ 演奏 IPA 音节](singing.zh.md#native-vowels)<a id="scope-native-vowels"></a> | **E** | ? | E | E | ? | 独立 C++ 源码预览。由宿主提供音库并转换歌曲。每音符一个重音。CLAP 为接入示例。无稳定 ABI 或时限保证。 |

<a id="area-voice-expression"></a>
## 演唱表现与听感评估

[符号说明](#legend) · **状&#8288;态**　**△** 实验阶段 · **?** 未验证

**DAW / PLG / EXT**　**E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [音符间的音高过渡](../../examples/sdk/offline-singing/morning-pitch.md)<a id="scope-singing-pitch"></a> | **△** | E | ? | — | ? | 在二声部测试中，34 处音符边界前后 15 毫秒内的音高变化幅度均减小。这是声学测量结果。 |
| [按元音时长控制颤音](../../examples/sdk/offline-singing/nucleus-vibrato.md)<a id="scope-singing-vibrato"></a> | **△** | E | ? | — | ? | 命令行原型根据元音时长逐渐增加颤音深度。已检查 12 个片段。此模式不处理已指定音高曲线的音符。 |
| [休止前的元音衰减](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-release"></a> | **△** | E | ? | — | ? | 当元音至少持续 300 毫秒且后续间隔至少 120 毫秒时，末尾四分之一渐弱，最长 120 毫秒。已检查休止与下一次起音。 |
| [二声部重叠齿音抑制](../../examples/sdk/offline-singing/local-deess.md)<a id="scope-singing-deess"></a> | **△** | E | ? | — | ? | 只调节合成二声部中重叠的齿音。已检查四组配唱和 48 个频谱窗口，重叠区间外的 PCM 不变。 |
| [歌词清晰度与自然度](../../examples/sdk/offline-singing/blind-phrase.md)<a id="scope-singing-quality"></a> | **?** | ? | ? | — | ? | 已有盲听转写歌词及自然度五级评分材料。尚未确认听众评分。PCM 一致性不能说明歌声自然。 |

<a id="area-voice-host"></a>
## 歌声宿主集成、回放与重新合成

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **△** 实验阶段 · **E** 参考示例

**DAW / PLG / EXT**　**D** 开发版 · **E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Python 内部歌声引擎](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-singing-internal"></a> | **△** | E | ? | ? | ? | Windows 离线 PCM 内部实现，无公开 Python 接口。 |
| [外部歌声引擎](singing.zh.md#singing)<a id="scope-singing-host"></a> | **△** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-voice-host) | — | ? | 宿主与离线进程交换 JSON 和 PCM。CLAP 示例播放预备音频。Windows x64 上的 Studio VST3 在 44.1/48/96 kHz 分别验证两个声部的主输出。未提供通用插件 ABI。 |
| [OSTFP 歌声回放与重新合成](singing.zh.md#voice-archive)<a id="scope-voice-archive"></a> | **E** | E | ? | — | ? | Windows x64 · 双声部 ipa-voice-transfer/1。Node 和已构建的 TypeScript SDK 可在没有 Python 或声库时回放。三条路径的 C# 样本一致。包或配唱身份不符时停止。 |
| [回放已保存歌声的片段](../../examples/sdk/offline-singing/stored-ranges.md)<a id="scope-singing-stored-range"></a> | **E** | E | ? | — | ? | 从二声部 OSTFP 中读取指定范围，无需重新合成。Node 示例检查了 16 个区段和 8 种拒绝情况。 |
| [混合歌声回放](singing.zh.md#hybrid)<a id="scope-hybrid"></a> | **△** | E | ? | — | ? | Windows 下 C++17 与 CPython 可逐声部切换存储音频和离线合成。 |
| [编辑后局部重合成](singing.zh.md#refresh-host)<a id="scope-refresh-host"></a> | **E** | E | ? | — | ? | Windows x64 · Node、CPython 与 C# 双声部示例。未修改时调用零次，修改低声部音符一次，修改共同歌词两次。改变速度需全部重算。 |
| [声部分轨增量传输](singing.zh.md#stem-session)<a id="scope-stem-session"></a> | **E** | E | ? | — | ? | Windows x64 · singing-stem-edit/1。Node 向 C# 传输增量，两个声部均与完整合成一致。Python 到 Node 仍传输全部 PCM。仅限离线。 |
| [歌声分轨交换](../../examples/sdk/offline-singing/native-stems.md)<a id="scope-vocals"></a> | **E** | E | ? | — | ? | Windows 上 Node 与 C# 交换两个合成声部，仅验证离线音频块。 |
| [实际 DAW、插件和实时播放](singing.zh.md#singing)<a id="scope-singing-host-verification"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.zh.md#area-voice-host) | ? | ? | Windows x64 的 Studio VST3 恢复状态并跳转后，44.1/48/96 kHz 双声道输出与参考 PCM 误差≤1e-7。仅离线，硬件播放与实时期限未验证。 |

<a id="area-analysis"></a>
## 音频分析、语音与歌词

下表离线分析用于选择剪辑点、检查音准和估算网格。音频处理见后两表。

[噪声排查与降噪](#area-noise) · [音源分离与 WAV 导出](#area-separation)

[语音转文字](#scope-speech-text) · [歌声提词](#scope-singing-transcription) · [已有歌词对齐](#scope-lyrics-align) · [LRC 导出](#scope-lyrics-lrc)

语音和歌词功能为 Python 参考示例，未纳入 SDK 公共 API。可选取 8–48 kHz 单声道或立体声 PCM16 WAV 中的一个声道，最长 60 秒。

[符号说明](#legend) · **状&#8288;态**　**△** 实验阶段 · **E** 参考示例 · **◇** 规划中 · **?** 未验证

**DAW / PLG / EXT**　**E** 仅示例 · **F** 文件交换 · **?** 未确认 · **◇** 规划中 · **—** 不适用

**Tools**　**?** 路径未确认 · **×** 不可用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [按电平变化定位起音](../../examples/sdk/audio-analysis/README.md)<a id="scope-onset-level"></a> | **E** | E | ? | — | ? | 比较相邻 10 毫秒窗口的 RMS，标记剪辑候选位置。首窗作基准，不切割音频。 |
| [各乐器的起音偏差](analysis.zh.md#analysis)<a id="scope-onsets"></a> | **△** | E | ? | ◇ | ? | 在四种乐器的 16 个片段中对比检测与标注时间，检查标记提前或滞后，不自动对齐演奏。 |
| [同音重奏与余音](../../examples/sdk/audio-analysis/repeat.md)<a id="scope-onset-repeat"></a> | **△** | E | ? | — | ? | 离线检查前音衰减时的再次起音，查找重复标记和漏检。 |
| [按起音间隔估算速度](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tempo"></a> | **E** | E | ? | — | ? | 按起音间隔估计网格 BPM。假定每拍一次起音，需试听确认倍速或半速。 |
| [单音音高与周期性](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tone"></a> | **E** | E | ? | — | ? | 可检查长音音准或准备提取引导。周期性反映波形重复程度，不能识别混音中的歌手。 |
| [分析结果审阅层](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-guide"></a> | **E** | E | ? | — | ? | 把选定结果放入审阅层。提供乐谱和首帧映射后可按 Source Tick 定位，原音和乐谱保持不变。 |
| [长录音分块分析](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-blocks"></a> | **E** | E | ? | — | ? | audio-analysis/2 在同一请求的分块间保留音高窗口和起音历史，减少边界重复检测。新请求会重置历史。 |
| [WAV 语音转文字](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-text"></a> | **E** | F | ? | — | ? | Python 示例使用 Windows 已安装的对应语言识别器，无需原稿即可从日语合成语音中识别两句，输出待审文本。 |
| [按单词定位录音](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-words"></a> | **E** | F | ? | — | ? | 在 JSON 中搜索单词以定位录音。语句按原始帧记录，词边界和置信度是估计值。静音不产生文本。 |
| [从歌声自动提取歌词](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-singing-transcription"></a> | **?** | ? | ? | — | ? | 不提供歌词时可通过语音识别生成歌词候选。真实歌声及带伴奏歌曲的识别准确率尚未验证。 |
| [为已有歌词对齐时间](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-align"></a> | **E** | F | ? | — | ? | 按 10 毫秒音量窗口检测区段，依次匹配 UTF-8 歌词行。无需识别器，不能核对歌词，连续伴奏可能掩盖间隔。 |
| [导出带时间的 LRC 歌词](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-lrc"></a> | **E** | F | ? | — | ? | 将识别或提供的文本按行导出为 LRC，开始时间取整至 0.01 秒。结束时间和词信息保留在 JSON 中，不自动修改乐谱。 |
| [外部分析请求](../../examples/sdk/audio-analysis/external-analysis.md)<a id="scope-analysis-external"></a> | **◇** | ◇ | ? | ◇ | × | 计划由设备或大语言模型通过宿主请求 DSP 分析并接收测量值。尚未验证外部调用。 |

<a id="area-noise"></a>
## 噪声排查与降噪

手动衰减指定频段见[滤波器与均衡器](#scope-filters)。自动降噪尚未验证。

[符号说明](#legend) · **状&#8288;态**　**P** 预览版 · **△** 实验阶段 · **E** 参考示例 · **?** 未验证

**DAW / PLG / EXT**　**A** 已有组件 · **E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**?** 路径未确认

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [频谱峰值与嗡声排查](../portable-dsp/README.md#compare-a-take-with-background-noise)<a id="scope-spectrum-check"></a> | **P** | A | A | ? | ? | 用 SpectrumAnalyzer 检查 低频的持续峰值，选择试调 EQ 的频段。乐音也可能产生峰值，需试听判断。 |
| [以环境声为基准比较各频带](../portable-dsp/examples/noise_profile.cpp)<a id="scope-noise-profile"></a> | **E** | E | ? | — | ? | 在相同增益和采样率下比较环境声和演奏片段。C++ 示例显示各频带变化的分贝数，不能据此识别声源、计算信噪比或降噪。 |
| [降噪前后响度比较](../portable-dsp/README.md)<a id="scope-loudness-check"></a> | **P** | A | A | ? | ? | 外部处理前后测量同一区段的 LUFS，匹配响度后试听。仅凭 LUFS 无法量化降噪量。 |
| [立体声相关性与单声道兼容性](../portable-dsp/README.md)<a id="scope-stereo-check"></a> | **P** | A | A | ? | ? | 比较中侧电平和左右相关性，检查单声道合并时的抵消风险。中央声部也可能包含多种乐器。 |
| [白噪声下的音高误差](../../examples/sdk/audio-analysis/noise-grid.md)<a id="scope-white-noise-pitch"></a> | **△** | E | ? | — | ? | 用 44.1 kHz 合成单声道的 285 个窗口检查何时需复核音高引导，不输出降噪音频。 |
| [相关噪声下的音高估计修正](../../examples/sdk/audio-analysis/noise-covariance.md)<a id="scope-correlated-noise-pitch"></a> | **△** | E | ? | — | ? | 643例中5种方式均丢失1个长笛命中。范围内无可恢复例。仅离线。 [分乐器比较](../../examples/sdk/audio-analysis/period-transfer.md) |
| [自动降噪与音频输出](../../examples/sdk/audio-analysis/FEATURES.tsv)<a id="scope-noise-reduction"></a> | **?** | ? | ? | ? | ? | 尚未验证估计噪声特征并导出降噪音频的路径。滤波会同时削弱该频段的乐音。 |

<a id="area-separation"></a>
## 音源分离与 WAV 导出

HPSS 和 pitch-comb 可输出估算的音频。尚不支持按人声、贝斯和鼓等乐器分轨。

[符号说明](#legend) · **状&#8288;态**　**P** 预览版 · **E** 参考示例 · **×** 暂不支持

**DAW / PLG / EXT**　**A** 已有组件 · **E** 仅示例 · **F** 文件交换 · **?** 未确认 · **◇** 规划中 · **×** 不支持 · **—** 不适用

**Tools**　**?** 路径未确认 · **×** 不可用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [持续音与打击音分离（HPSS）](analysis.zh.md#separation)<a id="scope-hpss"></a> | **P** | A | A | ◇ | ? | 可分别试听打击成分和谐波成分，跟随节奏或持续音。钢琴起音也可能进入打击声轨，无法保证只保留鼓声。 |
| [按音高提取与残余信号](analysis.zh.md#attacks)<a id="scope-guided"></a> | **P** | A | A | ◇ | ? | 向 pitch-comb 提供音符区间和频率，对比提取的旋律与剩余声音。共享谐波的伴奏可能混入。 |
| [提取引导的音高校正](../source-separation/README.md#pitch-guided)<a id="scope-guide-refine"></a> | **E** | E | ? | — | ? | 当歌声与指定音高略有偏差时，Python 示例可按相位或谐波修正初始引导。仍需试听检查伴奏泄漏。 |
| [分离结果导出 WAV](../source-separation/FEATURES.tsv)<a id="scope-separation-wav"></a> | **E** | F | ? | — | ? | Python 示例输出 WAV 和 separation-result/1 清单。可分别导入 DAW 轨道试听。示例将完整片段保存在内存中。 |
| [分平面音频分离](../source-separation/FEATURES.tsv)<a id="scope-planar"></a> | **P** | A | A | — | ? | 原生离线处理按通道使用缓冲区，需暂存完整结果。 |
| [分块分离与会话恢复](analysis.zh.md#separation-blocks)<a id="scope-separation-host"></a> | **E** | E | ? | ◇ | ? | Python 宿主验证 8 kHz 分块，两种方法在 48 kHz 单声道及立体声下移动、重开并重存的 WAV 完全一致。 每个文件夹限一组。 |
| [按乐器分轨](../source-separation/README.md)<a id="scope-stems"></a> | **×** | × | × | ◇ | × | instrument-stems 暂无合格方法。 [外部设备与 LLM 分离请求计划](../../examples/sdk/separation-host/README.md#external) |

<a id="area-tools"></a>
## Tools 发现与协商

协商选择共同版本和可用操作。宿主授予权限并决定采纳哪些提案。 [草案](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

[Tools 乐谱编辑与保存](#area-score-tools) · [Tools 工程同步](#area-project-sync) · [通过 Tools 控制插件](#area-plugin-control) · [各插件格式的宿主支持](#area-plugin-formats)

[符号说明](#legend) · **状&#8288;态**　**◆** 已与 1.1.27 比对 · **△** 实验阶段 · **E** 参考示例 · **H** 宿主负责

**DAW / PLG / EXT**　**●** 已接入 · **T** 测试宿主 · **A** 已有组件 · **E** 仅示例 · **H** 需实现 · **?** 未确认 · **—** 不适用

**Tools**　**—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Tools 协商（TypeScript / JS）](../typescript/FEATURES.tsv)<a id="scope-negotiation"></a> | **◆** | A | ? | — | — | 验证选择最高共同版本、按目标和必需能力筛选操作、保留顺序及无结果时返回 null。 [API](../typescript/README.md#tools-negotiation) |
| [Tools 协商（Python）](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-python-tools"></a> | **◆** | A | ? | — | — | 验证选择最高共同版本、按目标和必需能力筛选操作、保留顺序及无结果时返回 None。 [API](../python/README.md#tools-negotiation) |
| [插件发现与加载](../../examples/sdk/tools-editing/README.md#find-vst3-and-clap-in-selected-folders)<a id="scope-tools-runtime"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.zh.md#tools) | [T](compatibility.zh.md#hosts) | — | — | Windows 从指定目录发现 VST3 和 CLAP，加载前复核已批准模块。DAW 接入仅验证 VST3 发现与提案。 |
| [Tools 编辑审批](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)<a id="scope-tools-approval"></a> | **H** | H | H | — | — | 协商后由宿主审核并授权编辑。 |
| [Tool 发现与启动](../../examples/sdk/tools-editing/README.md#initialize-a-tool-over-draft-framed-stdio)<a id="scope-tool-start"></a> | **E** | E | ? | — | — | 在指定目录扫描描述文件，解析已存 Tool 引用，核对本地许可后通过标准输入输出建立会话。 |

<a id="area-score-tools"></a>
## Tools 乐谱编辑与保存

Editing Profile r1 允许 Tool 提议修改工程中指定范围的数据。Core 与 OSTFP 的模式保持不变。 [草案](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **P** 预览版

**DAW / PLG / EXT**　**●** 已接入 · **T** 测试宿主 · **A** 已有组件 · **F** 文件交换 · **?** 未确认 · **—** 不适用

**Tools**　**—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [添加音阶](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-scale"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.zh.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | — | SDK 1.x Python 和 TypeScript 验证修订版 1。按保存顺序读取与选区相交的和弦和音阶，在选区内批量添加标识全新且不重叠的音阶。Studio 仅验证添加提案。 |
| [乐谱修改的应用、保存与撤销](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-save"></a> | **P** | F | ? | — | — | 开发版 Python CLI 支持预览 Core 6.0 或仅含乐谱的 OSTFP 的力度修改、音符拆分和音阶添加，确认后保存到 SQLite。Windows x64 已验证重开后单步撤销。不写回 DAW。 |
| [MIDI 试听与录音片段采纳](../../examples/sdk/tool-session/README.md#installed-midi-session)<a id="scope-tool-take"></a> | **P** | A | ? | — | — | 开发版 Python SDK 通过宿主回调试听所选音轨，不修改乐谱。在 Core 6.0 静态录音组中添加并采用新录音。Windows x64 已验证回调和撤销，未验证扬声器输出。 |

<a id="area-project-sync"></a>
## Tools 工程同步

Project Sync r1 将已提交的修改通知打开同一工程的各个 Tool。跨设备同步见[网络协作](#area-network)。 [草案](../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **P** 预览版 · **?** 未验证

**DAW / PLG / EXT**　**T** 测试宿主 · **A** 已有组件 · **?** 未确认 · **—** 不适用

**Tools**　**—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Project Sync · 变更通知](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)<a id="scope-sync-view"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding) | — | — | SDK 1.x 的 TypeScript 和 Python 进程内宿主支持包括发起方在内的所有订阅者在保存前查询最新提交。Windows x64 安装包已验证 24 种通知顺序及发布冲突。 |
| [读取授权与后台刷新](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-grants"></a> | **P** | A | ? | — | — | Windows Python 开发版 wheel 在提交后刷新授权视图，保留可见的已选 ID，权限变更时停用旧订阅。仅内存验证，未测试外部 DAW。 |
| [撤销与延迟通知](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-undo"></a> | **P** | A | ? | — | — | Windows Python 开发版 wheel 支持内存中单步撤销和重做，每次生成新修订。独立 JS 客户端拒绝迟到的响应。未验证外部 DAW 或磁盘恢复。 |
| [重开与保存冲突处理](../../examples/sdk/tools-editing/README.md#stored-project-sync)<a id="scope-sync-save"></a> | **P** | A | ? | — | — | Windows Python 开发版 wheel 通过两个 SQLite 连接验证。冲突时保留内存中的本地编辑，确认后重新加载，可按操作 ID 核对丢失的保存响应。不含自动合并或外部 DAW。 |
| [独立 DAW 同步验证](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)<a id="scope-sync-daw"></a> | **?** | ? | ? | — | — | 参考宿主和测试 VST3 已验证通知路径。独立 DAW 的保存、重开与撤销同步仍需单独验证。 |

<a id="area-plugin-control"></a>
## 通过 Tools 控制插件

Tool → 宿主 → 插件。宿主加载插件，公开获准的参数并检查请求。每行仅适用于所列路径。 [草案](../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **△** 实验阶段 · **E** 参考示例

**DAW / PLG / EXT**　**T** 测试宿主 · **A** 已有组件 · **E** 仅示例 · **?** 未确认 · **—** 不适用

**Tools**　**—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [读取插件参数](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)<a id="scope-param-list"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.x 按实例读取 Parameter Catalog 修订版 1 的名称、范围、单位、选项、当前值和权限。在 Windows x64 上使用 Python 和 TypeScript 验证了 3 种类型和 16 种权限组合。 |
| [实时修改参数](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)<a id="scope-param-write"></a> | **◐** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | Windows x64 参照宿主验证了 VST3 和 CLAP 的增益修改、音频及撤销。成功响应缺少值或值不符时须重新打开会话。Python 和 TypeScript 验证了 240 个即时修改提案。 |
| [参数值与名称变更通知](../../examples/sdk/tools-editing/README.md#multi-metadata-rescan)<a id="scope-param-notify"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | 接收 CLAP 值或元数据变更以及 VST3 名称变更，刷新对应设备目录。 |
| [音频块内自动化](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)<a id="scope-param-block"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.x 检查音频块中的阶梯和线性渐变提案。Windows x64 上的 Python 和 TypeScript 验证了 900 个边界用例，VST3 和 CLAP 测试模块验证了离线阶梯控制。 |
| [增改和删除自动化点](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)<a id="scope-param-points"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | — | SDK 1.x 按源时间刻度增改和删除 OSTFP 设备的数值阶梯控制点。在 Windows x64 上验证了 Python 与 TypeScript 输出字节一致、Project Sync 及精确撤销。 |
| [独立控制多个实例](../../examples/sdk/tools-editing/README.md#clap-pair)<a id="scope-param-pair"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#clap-pair) | — | — | 在同一通道的两个 CLAP 实例中指定一个，确认修改和撤销不会改变另一个的参数、音频及状态。 |
| [插件状态保存与恢复](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)<a id="scope-param-state"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances) | — | — | 将 VST3 和 CLAP 状态保存到 OSTFP，再在新实例中恢复。浏览预设属于独立功能。 |
| [Global Mix 批量修改](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)<a id="scope-param-mix"></a> | **E** | E | ? | — | — | 预览、确认、回读和撤销整批修改。参考宿主要求适配器可精确恢复状态。 |
| [查看与重排效果链](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp)<a id="scope-chain-order"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp) | — | — | 读取效果链，预览新顺序并保存到 OSTFP。宿主核对原顺序和工程修订号。 |
| [插入效果](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)<a id="scope-chain-add"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp) | — | — | 选择宿主提供的效果及插入位置。参考示例验证保存、重开及撤销。 |
| [删除效果](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect)<a id="scope-chain-remove"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect) | — | — | 删除前检查实例依赖。Windows 参考宿主验证删除后保存、撤销以及仅加载剩余 VST3 的重开。 |
| [替换与缺失恢复](../../examples/sdk/tools-editing/README.md#live-replacement)<a id="scope-chain-replace"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#live-replacement) | — | — | 替换 VST3 或 CLAP 工作进程、撤销原授权并重新查找和恢复缺失效果。 |
| [外部应用控制](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)<a id="scope-tools-client"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | 本地客户端通过 JSON 管道或 MCP 请求宿主执行已授权修改，仅限示例支持的操作和设备。 |

<a id="area-plugin-formats"></a>
## 各插件格式的宿主支持

↑ [通过 Tools 控制插件](#area-plugin-control)

[符号说明](#legend) · **状&#8288;态**　**△** 实验阶段 · **?** 未验证 · **—** 范围之外

**DAW / PLG / EXT**　**●** 已接入 · **T** 测试宿主 · **?** 未确认 · **×** 不支持 · **—** 不适用

**Tools**　**—** 不适用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [VST3 宿主](hosts.zh.md#mac-playback)<a id="scope-hosts"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.zh.md#tools) | [T](compatibility.zh.md#hosts) | — | — | Windows 和 macOS 参考宿主已验证双实例和恢复。Windows 已验证目录扫描。DAW 接入仅指 VST3 发现和提案接收。 [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [CLAP 宿主](compatibility.zh.md#hosts)<a id="scope-clap"></a> | **△** | ? | [T](compatibility.zh.md#hosts) | — | — | Windows 和 macOS 参考宿主验证双声道隔离、撤销、OSTFP 恢复及与 VST3 并用。Windows 还验证了目录扫描和恢复。 [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [AUv3 宿主](compatibility.zh.md#hosts)<a id="scope-au"></a> | **△** | ? | [T](compatibility.zh.md#hosts) | — | — | macOS 参考宿主已验证 AUv3 与 CLAP 共用。 |
| [AUv2 宿主](compatibility.zh.md#hosts)<a id="scope-auv2"></a> | **?** | ? | ? | — | — | 尚无 AUv2 加载或恢复记录，AUv3 的结果不适用于 AUv2。 |
| [AAX 适配器](../../docs/DEVELOPMENT_PLAN.ja.md)<a id="scope-aax"></a> | **—** | × | × | — | — | 不在 Tools 适配范围内，仍可记录已保存的设备格式名。 |

<a id="area-network"></a>
## 网络协作

[符号说明](#legend) · **状&#8288;态**　**◐** 有限支持 · **E** 参考示例 · **◇** 规划中 · **?** 未验证 · **H** 宿主负责

**DAW / PLG / EXT**　**A** 已有组件 · **E** 仅示例 · **H** 需实现 · **?** 未确认 · **◇** 规划中 · **—** 不适用

**Tools**　**H** 宿主负责 · **?** 路径未确认 · **×** 不可用

| 功能与范围 | 状&#8288;态 | DAW | PLG | EXT | Tools | 当前支持情况与依据 |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [工程分段传输](network.zh.md#exchange-ranges)<a id="scope-exchange-ranges"></a> | **◐** | A | ? | — | ? | Efficient Exchange 1.0.0。Windows 本机 HTTP 替换 60 秒合成 WAV，含乐曲和 Manifest 共 46 段，存入 SQLite。最终校验将整个工程读入内存。 |
| [编辑提案与冲突](network.zh.md#exchange-review)<a id="scope-exchange-review"></a> | **◐** | A | ? | — | ? | 仅限依赖完整的 5.4 音乐快照。宿主审批编辑范围并同时保存工程和回执。 |
| [断线后查询编辑结果](network.zh.md#network-recovery)<a id="scope-network-recovery"></a> | **E** | E | ? | — | ? | Windows 本机 HTTP。Python 在传输或提交时遇到 SQLite 空间不足，恢复容量后重试只产生一次修订。短编辑也测试了 Node.js。未验证 DAW。 |
| [Distributed Session 0.7 历史恢复](network.zh.md#session-history)<a id="scope-session-history"></a> | **◐** | A | ? | — | ? | 从可信快照校验事件并恢复音轨分配和演奏位置。SQLite 存储修订与演奏状态修订分开管理。 |
| [Distributed Session 0.8 读取](network.zh.md#session-read)<a id="scope-session-read"></a> | **◐** | A | ? | — | ? | Core 6.0.0 读取器检查快照和事件的文档角色与绑定。尚未实现全部事件的应用。 |
| [参与者身份和权限](../../examples/sdk/network/README.md)<a id="scope-network-access"></a> | **H** | H | ? | ? | H | 宿主负责用户注册、证书签发与吊销及跨设备信任策略。 |
| [跨设备协作](../../examples/sdk/network/README.md#standalone)<a id="scope-network-devices"></a> | **?** | ? | ? | ◇ | ? | 可指定私有 IPv4，尚未测量跨设备通信、网络延迟和丢包。 |
| [多设备同步播放](../../examples/sdk/network/README.md)<a id="scope-network-playback"></a> | **◇** | ? | ? | ◇ | × | 计划测量设备间时钟漂移和 Visit 对齐情况。尚无法保证远程合奏延迟。 |
| [使用双向 TLS 恢复编辑](network.zh.md#network-mtls)<a id="scope-network-mtls"></a> | **E** | E | ? | — | ? | Windows 本机 HTTPS，TLS 1.3。更换证书后由 Node.js 继续 Python 的 200 毫秒 WAV 传输并恢复回执。重启后拒绝旧证书和旧许可。 |
| [HTTPS 传输自动恢复](network.zh.md#network-delivery)<a id="scope-network-delivery"></a> | **E** | E | ? | — | ? | Windows 本机双向 TLS，Python 在延迟、消息丢失及旧响应下仅重发 200 毫秒 WAV 的一个分段。60 秒 WAV 的 46 段各发送一次，修订一次。未测跨设备丢包。 |
| [独立启动协作宿主与发送端](network.zh.md#network-standalone)<a id="scope-network-standalone"></a> | **E** | E | ? | ? | ? | Windows 本机双向 TLS，Python CLI 跨进程传输，导出文件逐字节一致。--recover-restart 核对库标识与权限代次后可自动恢复一次。未验证两台设备。 |
| [连接诊断与传输进度](network.zh.md#network-status)<a id="scope-network-status"></a> | **E** | E | ? | ? | ? | Windows 本机双向 TLS，Python CLI 只读核对事务并显示宿主实例、剩余字节及回执。耗时包含建立连接。 |
| [暂停和恢复参与者权限](network.zh.md#network-suspend)<a id="scope-network-suspend"></a> | **E** | E | ? | ? | ? | Windows 本机示例。SQLite 保存暂停状态，重启后仍有效。恢复后须获取新许可。证书吊销另行管理。 |
