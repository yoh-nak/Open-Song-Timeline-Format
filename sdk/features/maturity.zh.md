# 各功能的成熟度

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← 功能目录](README.zh.md) · [兼容性表](compatibility.zh.md)

<!-- Generated from sdk/features/daw.json and maturity.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[DAW 功能覆盖范围](#daw) · [功能成熟度与依据](#details)

<a id="daw"></a>
## DAW 功能覆盖范围

**共 24 项** · 直接支持 **5** · 部分支持 **10** · 参考示例 **5** · 宿主为主 **4**

此处 SDK 包含需单独构建的音源和 DSP 模块。SDK 提供乐谱读写和音频处理，宿主负责录音设备控制、播放定时及多轨混音。

直接支持表示在所列条件下可执行主要处理。部分支持仅覆盖部分流程。参考示例表示在示例中验证。宿主为主表示尚未确认 SDK 已实现核心处理。

数量仅统计本表选取的功能，不代表开发工作量或整套 DAW 的完成度。点击功能名称可查看依据。

| DAW 功能 | 覆盖范围 | SDK 提供的能力 | 宿主需要提供的能力 |
|---|---|---|---|
| [读写 OSTFP](../SCOPE.json) | 直接支持 | 读取乐谱和素材，保存支持的编辑。 | 文件选择与自动保存 |
| [播放、停止与循环](../reference/python/sessions.md#inspect_score_performance_plan_route) | 部分支持 | 解析已保存的反复与跳转顺序。 | 播放时钟、定位与循环调度 |
| [多轨录音](../../examples/sdk/effects-host/FEATURES.tsv) | 宿主为主 | WASAPI 示例验证输出，未确认多轨输入。 | 设备输入、录音待命、监听与写盘 |
| [实时 MIDI 录制](../reference/python/score.md#read_core_midi_event_window) | 宿主为主 | 可读取 Core 已存事件，未确认实时采集。 | MIDI 端口、时间戳与延迟补偿 |
| [钢琴卷帘](../reference/python/score.md#read_core_note_window) | 部分支持 | 读取区间内重叠音符的音高和完整起止时间。 | 网格绘制、拖动编辑与试听 |
| [MIDI 文件交换](singing.zh.md#midi) | 参考示例 | Python 示例可读写单音歌声声部的 SMF 1。 | 通用复音导入与轨道映射 |
| [量化与摇摆](notation.zh.md#swing-quantize) | 参考示例 | 单声部示例可调强度，受记谱网格限制。 | 多轨选择与预览 |
| [速度与拍号图](notation.zh.md#xml-status) | 部分支持 | 导入 MusicXML 初始速度，SMF 示例可交换变速和拍号变化。 | 速度曲线、同步与节拍器 |
| [音频片段编辑](../reference/python/archive.md#stage_ostfp_native_audio_region_crop) | 部分支持 | 生成已绑定区域的移动与裁剪候选，保留 WAV 原件。 | 波形显示、交叉淡化与确认 |
| [多遍录音选段](../reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) | 部分支持 | 为一次反复选择录音或静音，保留其他选择。 | 分层录制、试听与拼接 |
| [音频时间伸缩与变形](pitch.zh.md#audio-editing) | 宿主为主 | 支持分析窗口，未确认通用变速渲染器。 | 变形标记与时间伸缩引擎 |
| [离线单声道移调](../portable-dsp/FEATURES.tsv) | 直接支持 | 通过音高 ABI 渲染单声道 PCM16。 | 选择区间并提供音高数据 |
| [撤销与重做](score.zh.md#arrangement) | 参考示例 | SQLite 示例可在重启后恢复编曲历史。 | 跨编辑器的统一历史管理 |
| [键盘音源合成](effects.zh.md#keys) | 直接支持 | Windows x64 的 Keys ABI 1 可生成音频块并恢复状态。 | MIDI 调度与设备时限管理 |
| [采样器与鼓垫](../FEATURES.tsv) | 宿主为主 | 可读取包内素材，未确认通用采样器。 | 键域、力度分层与发声分配 |
| [通道混音台](effects.zh.md#dsp-status) | 部分支持 | 分块增益处理与平滑音量变化。 | 轨道求和、声像法则、独奏与静音 |
| [总线、发送与侧链](../reference/python/audio.md#render_portable_dsp_serial) | 部分支持 | 串联压缩器支持外部检测信号。 | 总线路由、返回与延迟补偿 |
| [串联插入效果](../../examples/sdk/serial-dsp/stable.md#serial.zh) | 直接支持 | 对采样率和通道数匹配的 PCM 应用支持的效果链。 | 指定处理顺序并提供缓冲区 |
| [参数自动化](../reference/python/archive.md#insert_ostfp_device_automation_point) | 部分支持 | 按 OSTFP 源时间刻度编辑设备阶梯控制点。 | 录制操作、曲线插值与回放调度 |
| [第三方插件](compatibility.zh.md#hosts) | 参考示例 | 参考宿主已验证部分 VST3、CLAP 和 AUv3 配置。 | 扫描、故障隔离与逐个兼容验证 |
| [响度与频谱测量](../portable-dsp/FEATURES.tsv) | 直接支持 | C++17 仪表分析输入样本。 | 指定测量点并绘制仪表 |
| [轨道冻结](../reference/python/archive.md#stage_draft_track_freeze) | 部分支持 | 草案接口保存已验证的渲染音频并保留源素材。 | 轨道渲染与播放源切换 |
| [混缩与 WAV 导出](compatibility.zh.md#formats) | 部分支持 | 串联 DSP 生成 PCM，离线示例展示 WAV 写入。 | 渲染全部音轨、混合总线、处理尾音并编码 |
| [分轨导出](../../examples/sdk/offline-singing/native-stems.md) | 参考示例 | Node 和 C# 示例可交换两个合成歌声分轨。 | 选择任意轨道或总线并批量导出 |

<a id="details"></a>
## 功能成熟度与依据

点击功能名称查看依据。评级仅适用于所列接口和环境。 本文使用机器辅助编写。

[乐谱与工程](#area-files) · [记谱与编辑](#area-notation) · [编曲与生成](#area-arrangement) · [音源与 DSP](#area-sound) · [音高与音频编辑](#area-pitch) · [歌声合成](#area-voice) · [分析与分离](#area-analysis) · [Tools 与宿主](#area-tools)

- 稳定范围指有兼容性保证的契约。有限支持指已实现但有使用条件的扩展功能。
- 预览版的接口可能变化。候选版是供评估的待发布软件包。实验阶段指原型。参考示例仅涵盖示例中的用法。
- 暂不支持表示没有符合条件的实现。范围之外表示明确排除的功能。表中的“—”表示暂无验证记录。

<a id="area-files"></a>
## 乐谱与工程

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [乐曲与工程读写](../SCOPE.json) | 稳定范围 | TypeScript 和 Python。稳定承诺仅覆盖 SDK 1.0 规定的九项契约。 |
| [OSTFP 原生读取（Package C）](../FEATURES.tsv) | 稳定范围 | ABI 1 支持验证原始文件、核对外部素材和读取经验证的乐曲概要。完整工程操作使用各自的契约。 |
| [OSTFP 读取（C++）](../cpp/README.md#ostfp-stable-reading) | 稳定范围 | 保证支持范围内的 OSTFP 验证与乐谱读取源码兼容。 |
| [OSTFP 读取（Rust）](../rust/README.md) | 稳定范围 | 仅保证支持范围内的只读源码接口，无稳定二进制 ABI。 |
| [OSTF Lite](../reference/README.zh.md#lite-stable-scope) | 稳定范围 | TypeScript、JavaScript 和 Python 支持 Lite 1.0 转为 Core，以及约定范围内的 Core／OSTFP 转为 Lite。保存前可查看省略报告。 |
| [Lite 音符区间](../API_REFERENCE.md#read-a-lite-note-window) | 稳定范围 | TypeScript、JavaScript 和 Python 返回与 Lite 1.0.0 左闭右开区间重叠的音符，并保留原始起止 tick。 |
| [插件状态存储](../typescript/FEATURES.tsv) | 稳定范围 | 稳定支持替换并重新读取 OSTFP 内本地绑定的 VST3、CLAP 或 AU 状态。实际插件恢复和播放使用独立契约。 |
| [原生恢复评估](../python/src/ostf_sdk/FEATURES.tsv) | 稳定范围 | 在恢复前核对归档、设备、渲染器和保存状态。应用状态与验证运行结果由宿主负责。 |
| [PCM 核验](../typescript/FEATURES.tsv) | 稳定范围 | TypeScript、JavaScript 和 Python 验证已保存的报告、素材的完整标识及包内外的来源。 |

<a id="area-notation"></a>
## 记谱与编辑

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [MusicXML 交换](notation.zh.md#xml-status) | 稳定范围 | 将起始速度导入 Core，按小节映射将一组有限反复导入 Core 或 OSTFP。不含 MXL 和导出。 |
| [乐谱布局](../score-layout/FEATURES.tsv) | 预览版 | 提供单谱表和小节坐标，不保证整谱排版。 |
| [旋律记谱](../../examples/sdk/notation-melody/stable.md#melody.zh) | 稳定范围 | 4/4 拍、八分音符网格的单声部旋律。可创建、替换和重新打开，含延音线与休止符。Windows x64 上的 TypeScript 和 Python 已验证 159 例。附加选项仍为有限支持。 |
| [节拍分组](../grouped-meter/FEATURES.tsv) | 预览版 | Python 和 JavaScript 计算节拍分组，已在 Windows 命令行验证。 |
| [多小节休止符](../multi-rests/FEATURES.tsv) | 预览版 | 显示和编辑多小节休止符。在单个分谱的固定演奏顺序中，可按播放位置展开或拆分。 |
| [多小节休止建议](../typescript/FEATURES.tsv) | 预览版 | TypeScript 和 Python 通过可选参数读取建议，不修改乐谱。 |
| [音符与和弦编辑](../FEATURES.tsv) | 参考示例 | Python 示例可编辑支持的 Core 乐谱中的音符及和弦组成音。 |
| [乐句编辑](notation.zh.md#delete) | 参考示例 | 用于选定声部的 Python 示例，发布示例 ZIP 不扩大 SDK 稳定承诺。 |
| [节奏量化](notation.zh.md#swing-quantize) | 参考示例 | 单声部可调力度与摇摆，位置须能用记谱网格表示。 |
| [演奏顺序与音符跟踪](notation.zh.md#playhead) | 参考示例 | 将反复段落的播放位置映射到单声部音符，未验证 DAW 显示。 |
| [乐谱识别](notation.zh.md#recognition) | 实验阶段 | 从 PDF、PNG 生成候选乐曲，未验证扫描仪及 DAW。 [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |

<a id="area-arrangement"></a>
## 编曲与生成

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [生成候选验证](../../examples/sdk/generation-validation/README.md#validation.zh) | 稳定范围 | Python 和 TypeScript 保证已检查候选的七类诊断的顺序、严重程度和证据引用。是否采纳由宿主决定。 |
| [编曲生成](score.zh.md#arrangement) | 实验阶段 | 已在参考宿主验证候选比较与撤销，未验证外部 AI 或 DAW。 |
| [节奏伴奏生成](../../examples/sdk/scoped-generation/README.md#groove) | 实验阶段 | 参考宿主已验证鼓点位置和撤销，未做 DAW 或听感测试。 |

<a id="area-sound"></a>
## 音源与 DSP

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [Keys 键盘音源](effects.zh.md#keys) | 稳定范围 | Windows (x64) 的 C ABI 1、分块渲染和 KeysState 1 恢复。不保证实时期限。 |
| [正弦波音源](../portable-dsp/FEATURES.tsv) | 预览版 | C++17 单音及多声部，已在 Windows 验证软件合成。 |
| [串联 DSP 渲染](../../examples/sdk/serial-dsp/stable.md#serial.zh) | 稳定范围 | TypeScript 和 Python 从初始状态离线处理 Portable DSP 1.0.0 单声道或立体声。在 Windows x64 上验证 SDK 1.1.27 和开发版，各 50 例。不含原生 ABI 和实时宿主。 |
| [Portable DSP 分块处理](effects.zh.md#dsp-status) | 预览版 | 查询已安装库。立体声 C ABI 示例支持分声道包拆分及停止后使用保留的音频和事件恢复状态。 |
| [滤波与均衡](compatibility.zh.md#dsp) | 预览版 | 处理音频块前需准备滤波器系数。 |
| [动态处理](compatibility.zh.md#dsp) | 预览版 | 联动压缩支持单声道或立体声侧链，通道限制因效果而异。 |
| [立体声延迟](effects.zh.md#delay) | 预览版 | 左右交替延迟可调混合比与反馈量，已在 44.1 和 48 kHz 离线验证。 |
| [离线混响](../portable-dsp/FEATURES.tsv) | 预览版 | 支持 Hall、Room、Plate 和反向混响，前三类 C ABI 方案限 48 kHz。 |
| [响度与频谱](../portable-dsp/FEATURES.tsv) | 预览版 | C++17 也支持立体声分析，播放与离线测量范围不同。 |

<a id="area-pitch"></a>
## 音高与音频编辑

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [离线音高处理](../portable-dsp/FEATURES.tsv) | 预览版 | 仅指 C ABI 单声道 PCM16 渲染，试听与编辑原型另计。 |
| [音频编辑](pitch.zh.md#audio-editing) | 实验阶段 | 选区与边界检查处于原型阶段，时间变形渲染尚在规划中。 |
| [音高曲线编辑](pitch.zh.md#audio-editing) | 实验阶段 | Python 与 Node 的 12 个 WAV 片段一致，非整数端点需指定取整方式。 |
| [音高对比试听](pitch.zh.md#audition) | 实验阶段 | 仅验证浏览器静音播放和模拟回答，无听众评分。 |

<a id="area-voice"></a>
## 歌声合成

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [IPA 歌声 WAV 试听](singing.zh.md#ipa) | 预览版 | 使用部分 IPA 音素及固定速度生成最长 60 秒的 WAV。 |
| [Python 内部歌声引擎](../python/src/ostf_sdk/FEATURES.tsv) | 实验阶段 | Windows 离线 PCM 内部实现，无公开 Python 接口。 |
| [外部歌声引擎](singing.zh.md#singing) | 实验阶段 | 离线参考流程，合成需要 CPython，未验证实时运行。 |
| [混合歌声回放](singing.zh.md#hybrid) | 实验阶段 | Windows 下 C++17 与 CPython 可逐声部切换存储音频和离线合成。 |
| [歌声分轨交换](../../examples/sdk/offline-singing/native-stems.md) | 参考示例 | Windows 上 Node 与 C# 交换两个合成声部，仅验证离线音频块。 |
| [歌声 MIDI 交换](singing.zh.md#midi) | 参考示例 | 单音声部的 Python SMF 1 示例，不含音标及音色。 |

<a id="area-analysis"></a>
## 分析与分离

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [谐波与打击成分分离](analysis.zh.md#separation) | 预览版 | HPSS 离线估计两种成分，不能据此识别乐器。 |
| [音高引导提取](analysis.zh.md#attacks) | 预览版 | pitch-comb 需要音符区间和频率，可能保留其他声音的重叠谐波。 |
| [分平面音频分离](../source-separation/FEATURES.tsv) | 预览版 | 原生离线处理按通道使用缓冲区，需暂存完整结果。 |
| [分块分离宿主](analysis.zh.md#separation-blocks) | 参考示例 | Python 离线参考宿主已验证 8 kHz 单声道与立体声，无实时保证。 |
| [起音分析](analysis.zh.md#analysis) | 实验阶段 | 离线单声道起音分析、弱峰筛选与误检分类。无自动编辑。 [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [按乐器分轨](../source-separation/README.md) | 暂不支持 | instrument-stems 暂无合格方法。 |

<a id="area-tools"></a>
## Tools 与宿主

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [Tools · TypeScript / JavaScript](../typescript/FEATURES.tsv) | 稳定范围 | TypeScript/JS 保证选择最高共同版本、按目标和必需能力筛选操作、保留顺序及无结果时返回 null。宿主执行另行约定。 [API](../typescript/README.md#tools-negotiation) |
| [Tools 协商（Python）](../python/src/ostf_sdk/FEATURES.tsv) | 稳定范围 | 保证最高共同版本、按目标和必需能力筛选、返回顺序及协商失败时的 None。不包含授权和执行。 [API](../python/README.md#tools-negotiation) |
| [VST3 宿主](hosts.zh.md#mac-playback) | 实验阶段 | Windows 与 macOS 参考宿主已验证同一产品的两个实例。 |
| [CLAP 宿主](compatibility.zh.md#hosts) | 实验阶段 | Windows 和 macOS 参考宿主验证了状态恢复及与 VST3 共用。 |
| [AUv3 宿主](compatibility.zh.md#hosts) | 实验阶段 | macOS 参考宿主已验证与 CLAP 共用，AUv2 暂无验证记录。 |
| [AAX 适配器](../../docs/DEVELOPMENT_PLAN.ja.md) | 范围之外 | 不在 Tools 适配范围内，仍可记录已保存的设备格式名。 |
