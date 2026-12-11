# 认识 OSTF 的整体结构

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

把四小节的和弦进行发给乐队成员，可以从 **Lite** 开始。要交换每个音符和歌词的准确位置，请使用 **Core** 乐谱。独立的 **Core（.ostf）** 文件可以和录音文件夹一起传递。Core 记录音频的相对路径。要把歌曲、制作文档和素材打成一个文件，可以使用 **OSTFP**。 通过 **OSTF Tools**，兼容的宿主可以发现外部编辑器，并就选区内的编辑操作达成一致。

![乐曲文档、制作信息与应用间约定的关系](images/ostf-overview-zh.svg)

[生成音乐与编辑插件参数](#generation-and-plugin-control)

[查看 DAW 和插件如何连接 AI](read/zh/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram)

[未集成 OSTF 的 DAW 中的 OSTF 插件](#daw-extensions)

[从 DAW 轨道找到保存的数据](#daw-tracks) · [从轨道输入到混音输出](#track-connections) · [作品与 DAW 信息在 JSON 的什么位置？](#song-storage) · [查看全部 JSON 参数图](#schema-trees) · [与 MIDI 2.0、DAWproject 和 MusicXML 交换](guides/zh/score.md#format-exchange) · [OSTF 如何描述主旋律、和声、歌词与唱法](guides/zh/score.md#vocal-arrangement) · [Lite 和 Core 的保存范围](#lite-or-core) · [制作与协作数据的保存位置](#storage-owners) · [网页、桌面和服务器如何选 SDK](#choose-sdk)

## 当前 SDK 与规范

SDK 使用已发布的 OSTF 6.0.0 规范。SDK 0.15.0 支持用 TypeScript 和 JavaScript 将 MusicXML 反复导入独立 Core。Portable DSP 示例演示如何预览 WAV 处理，并在导出时核对输入和设置。 [发行说明](read/zh/docs/releases/SDK-0.15.0.md) · [MusicXML 示例](read/zh/examples/sdk/musicxml-playback/README.md#repeat-order-core-stage) · [Portable DSP 示例](read/zh/sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="generation-and-plugin-control"></a>

## 生成音乐与编辑插件参数

![生成音乐与编辑插件参数](images/overview-generation-tools-zh.svg)

TypeScript 和 Python SDK 可以离线生成音乐候选，由调用应用决定是否采纳。例如，固定 3/4 拍的乐句示例将旋律、低音和鼓组音符写入 Core，也可渲染为 WAV 试听。 [音乐生成示例](MUSIC_GENERATION_ENGINE.zh.md#first-phrase-generator)

DAW 以原生格式加载插件，适配器通过通用目录公开选中的实例。目录给出实例及修订号，以及可见参数的类型、可读取的值、范围或选项和访问权限。客户端可预览修改建议，宿主在校验权限与修订号后应用，并负责保存和撤销。 [有类型的参数目录示例](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

参考测试覆盖 Windows 的 VST3 与 CLAP，以及 macOS 的 AUv3 与 CLAP，验证授权读取、应用、保存、重新打开和撤销。各 DAW 可用的功能取决于宿主的集成和公开的能力。 [原生宿主验证步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="daw-tracks"></a>

## 从 DAW 轨道找到保存的数据

在这两小节中，和弦轨道显示 **Am**，和弦排列轨道显示 **A、C、E**。如果钢琴实际奏出这三个音，就要记录三个音符事件。屏幕上的多条轨道可能来自文件中的同一个对象。

![主旋律 / 和声人声 / 显示歌词 / 发音歌词](images/structure/zh/daw-lanes-and-storage.svg)

图的上半部用两小节示意。“全局”与“编曲”是 DAW 界面的分组，前者汇集全曲设置，后者汇集 MIDI 和录音轨道。在 Core 的 JSON 根节点下，`timeline`、`harmony`、`tracks` 三者并列；演奏数据按轨道 → 片段 → 音符分层。下半部按可下载项目中的真实 ID 追踪信号。

| DAW 视图 | Lite（.ostfl） | Core（.ostf） | Production Session 与宿主 |
|---|---|---|---|
| 全局轨道 | 全曲速度、拍号和调性；各段名称、小节数和和弦名。 | `timeline` 保存段落及速度、拍号和调性变化。`harmony.chords[]` 与 `harmony.scales[]` 定位和弦与音阶。 | DAW 可将它们显示为多条全局标尺。 |
| 和弦排列轨道 | 仅和弦名。 | 和弦可用 `voicing.pitches` 保存有序音高，并以 `voicing.velocities` 保存可选力度。要听到该和弦，需要演奏音符或宿主解释。 | DAW 可单独显示和弦排列。 |
| 编曲 · MIDI | `sections[].notes[]` 中的一条可选旋律。 | 多个声部使用 `tracks[] → clips[] → notes[]`。片段的 `midiEvents[]` 可含 CC、弯音等事件。 | 类型为 `track` 的调音通道通过 `trackId` 关联 Core 轨道。 |
| 主旋律 | `sections[].notes[]` 中的一条可选旋律。 | 主旋律使用普通 Core 轨道，可用 `song.primaryMelodyTrackId` 指定。 | DAW 可突出显示主旋律。 |
| 和声人声 | — | 各人声声部可有独立音符和 Voice。`specialTracks` 的 `chorus` 条目通过 `memberTrackIds` 对 Vocal 轨道分组。 | 界面可成组显示，音频路由独立保存。 |
| 显示歌词 | 可选的 `lyrics` 文本。 | `lyrics.units[].text` 保存显示文字，`lyrics.alignments[]` 将歌词单元关联到音符。 | 可随播放进度显示歌词。 |
| 发音歌词 | — | `lyrics.units[].pronunciation` 或 `phonetics` 描述读法。`clips[].vocalPerformances[].phonemeEvents[]` 保存带时间的音素。 | 歌声引擎可据此处理发音。 |
| 编曲 · 音频 | 无录音字段。 | `resources[].uri` 可通过相对路径指向旁边的 WAV，用于定位录音。 | `audioRegions[]` 通过 `channelId` 选择录音轨道，通过 `sourceAssetId` 选择素材，并记录播放位置和源片段范围。`audioTrack` 不带 Core 的 trackId。 |
| 输出／主通道 | 无调音台。 | 可描述 MIDI 总线和通道。音频混音输出保存在 Production Session 中。 | `channels[].outputChannelId` 指向下一个逻辑通道。信号可经过 `bus` 或直接进入 `master`。宿主将主通道连接至本机扬声器、接口端口或渲染目标。 |

**全曲共用的音阶。** Core 在 `harmony.scales[]` 中保存起点、时长、主音和音程。省略 `targets` 表示该时段的共用音阶，例如用 A 自然小调覆盖全曲。Lite 可保存全曲调性（如 `Am`）和和弦名。

**可保存多少条轨道？** Lite 最多保存一条旋律。Core 可保存多条 MIDI 或旋律轨道，并指定一条为主旋律。合唱可组织多条 Vocal 轨道，显示歌词和发音可按声部分别显示。全局轨道显示共用数据，和弦排列保存在各和弦内。Production Session 支持多条音频轨道和总线，逻辑主通道只有一个。

**编辑录音音高。** Audio Model 可把分析关联到音频片段所用的录音素材，保存源帧区间内某个对象的估计音高，并记录针对该对象上移 100 音分的 `pitch-shift` 编辑计划。当前 SDK 尚未实现该音符的检测和变调渲染，这两步需要兼容的处理引擎。

[Audio Model 音高编辑示例](guides/zh/audio.md#pitch)

[与音符对齐的歌词](guides/zh/score.md#lyric-window) · [带时间的音素](guides/zh/score.md#phoneme-window)

**每个 OSTFP 都有输出轨道吗？** 符合规范的 Production Session 恰有一个 `kind: "master"` 通道。它是逻辑输出终点，自身省略 `outputChannelId`。Manifest 列出随包的文档。在含混音的示例中，通道 `melody` 指向 Core 轨道 `lite.melody`，录音通道 `source` 和 `melody` 都送往 `master`。仅含 Core 的示例包没有 Production Session，也没有保存的输出通道。DAW 仍可通过自己的调音台播放。

[保存主输出的项目](../examples/5.4/10-generative-portable-project.ostfp) · [仅含 Core 的项目](../examples/6.0/a-path-into-the-chorus.ostfp) · [OSTF 规范正文](read/zh/spec/6.0/SPECIFICATION.md)

<a id="track-connections"></a>

### 从轨道输入到混音输出

![从轨道输入到混音输出](images/structure/zh/track-connections.svg)

图中使用 `lead` 作为旋律轨道 ID。Production Session 的通道通过 `trackId` 引用它。Core 可用 `instrument` 和 `soundSource` 描述预期音源。Production Session 按顺序保存实际配置的设备，包括已声明的软件音源及效果器。宿主选择实时 MIDI 和麦克风等输入设备。

Program Change 在指定时刻切换音色。CC7 传递 MIDI 通道音量，CC11 传递表情控制。触后可以传递单键或整个通道的压力。混音器另用 `gainDb` 保存推子电平，用 `pan` 保存声像，并可对两者设置自动化。

配套项目中，Core 的 `lite.melody` 对应混音通道 `melody`。主输出直达 `master`，启用的推子后发送以 −12 dB 进入 `parallel` 总线，总线也输出至 `master`。录音通道 `source` 连接同一总线的发送处于禁用状态。

[MIDI 消息示例](guides/zh/score.md#midi-messages) · [音素时序示例](guides/zh/score.md#phoneme-window) · [带路由的 OSTFP 示例](../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="song-storage"></a>

### 作品与 DAW 信息在 JSON 的什么位置？

![作品与 DAW 信息在 JSON 的什么位置？](images/structure/zh/song-storage.svg)

**走带与演奏顺序。** Core 用 `ppq` 定义四分音符的 tick 数，使用 `timeline.tempoChanges[]` 与 `timeline.meterChanges[]` 保存速度和拍号。可用 `performancePlans[].visits[]` 保存含重复的段落顺序。宿主通过 Plug-in Context 的 `transport` 向插件发送播放状态、光标、当前速度和循环开关。

**MIDI 轨道、片段与音符。** 各声部保存在 `tracks[]`，其 `clips[]` 包含 `notes[]` 和可选的 `midiEvents[]`。音符的 `start` 相对于片段起点。图中音符在作品中的位置是 30,720 + 1,920 = 32,640 tick。`duration` 记录按住音符的时长，`pitch` 保存 MIDI 音符编号，`velocity` 可选保存起音力度。轨道的 `midi` 可指定总线和通道。

**音频轨道和录音片段。** Production Session 的 `audioRegions[]` 保存录音片段。`channelId` 指定轨道，`sourceAssetId` 指定素材。`startTick` 和 `durationTicks` 给出作品中的位置和长度。`sourceStartFrame` 和 `sourceFrameCount` 指定从原录音中截取的范围。Manifest 将素材 ID 绑定至 ZIP 中的 WAV 文件。

**录制选段与自动化。** Core 保存 MIDI 的候选录制和采用的 comp，Production Session 保存音频候选与采用的 comp，并按混音通道 ID 保存推子和声像自动化。

[打开图中的 OSTFP](../examples/sdk/mixer-sends/two-sends.ostfp) · [重复段落示例](guides/zh/score.md#visit-note-window)

<a id="schema-trees"></a>

### 查看全部 JSON 参数图

Core 摘图串联轨道、片段与音符。各完整图包含字段、JSON Pointer、类型、约束与源说明。跨文件引用注明目标图和节点编号。

![查看全部 JSON 参数图](images/schema-diagrams/zh/core-notes-preview.svg)

[打开全部 JSON 图](images/schema-diagrams/zh/README.md) · [查看跨文件引用](images/schema-diagrams/zh/schema-map.md) · [查看 Core 完整图](images/schema-diagrams/zh/core.md)

<a id="lite-or-core"></a>

## Lite 和 Core 分别能保存什么？

两个示例的前奏都是一小节。到了副歌，歌手在 Dm 和弦上用 D4 唱四拍「Ah」。Lite 用于分享曲式、和弦和旋律。Core 还可以记录按下琴键之后的动作，以及这个音节的具体唱法。

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

| 音乐内容 | OSTF Lite（.ostfl） | OSTF Core（.ostf） |
|---|---|---|
| 曲式与节拍 | 段落名称、顺序、小节数，全曲共用一个速度和拍号 | 段落位置和长度、曲中速度与拍号变化、演奏顺序 |
| 和声 | 每小节一个和弦标签。全曲可指定一个大调或小调，如 `Dm`。没有分段音阶或组成音字段 | 和弦可以从小节中途开始。`harmony.scales[]` 记录起点、时长、主音和音程，可表达「仅在副歌用 D 多利亚调式」 |
| 音符 | 一条旋律轨，记录音高、起点、时长和可选力度。本例 D4 的起奏力度为 80 | 多轨、多片段，分别保存起奏力度和持续音期间的控制动作 |
| MIDI 演奏控制 | 无 CC、触后或弯音事件 | 片段的 `midiEvents[]` 可记录带时间的控制动作。本例将 CC11（表情）从 48 调至 96，加入通道触后及 D4 单键触后，再将弯音从中央值 8192 提至 10240 后归中。实际弯音幅度取决于音源设置 |
| 歌唱 | 未对齐时间的歌词文本及其语言 | 将歌词音节关联到音符，在 `vocalPerformances[]` 指定元音的时机、尾音颤音和吸气。兼容的歌声引擎据此发声 |
| 录音素材 | 没有音频文件引用字段 | `resources[].uri` 保存 WAV 的相对路径。复制时保持音频文件和歌曲的相对位置 |

可以打开两个文件对照同一句旋律。[Lite](../examples/sdk/score-expression/hold-the-d.ostfl) · [Core](../examples/sdk/score-expression/hold-the-d.ostf)

试听速度变化时，保存的 14 位 Pitch Bend 怎样改变一个持续音。 [试听示例](read/zh/sdk/portable-dsp/README.md#score-pitch-bend-audition) · [Core](../examples/sdk/pitch-bend-audition.ostf)

<a id="storage-owners"></a>

### 图中其他内容各自保存在哪里？

Core 保存歌曲，附属文档记录制作与协作信息，OSTFP 可以将这些文档和素材打包在一起。只需传递歌曲与 WAV 文件夹时，请参阅 [独立歌曲文件和素材文件夹](#standalone-media)。

| 项目 | 保存位置及内容 |
|---|---|
| Production Session／Audio Model | 混音设置、路由、音频录制片段及选用的录音、音频片段位置与编辑计划保存在 Production。Core 中的 WAV 引用仅指明文件位置 |
| Musical Expression／Portable DSP | Core 能保存歌声音高与呼吸。独立表情轨及其解释属于 Expression 文档。信号处理图属于 DSP 文档。渲染的音频单独保存为素材 |
| OSTF Tools（草案） | 工具发现在运行时进行。确认后的力度或音阶保存在 Core。Production 文档可保存其支持表示的工具顺序、旁通及设置 |
| Session／Exchange | 通过专用文档和消息交换参与者及同步状态。采纳的编辑结果保存到 Core 或受影响的制作文档 |
| Generation | 请求、候选和采纳记录属于 Generative Music。采用的音符保存到 Core，采用的音频保存为素材。Core 的可选 `generation` 字段也可描述与歌曲关联的生成过程 |

单独处理附属文档的应用还须管理它们引用的歌曲和素材。要把整套工程作为一个 OSTFP 交给其他 DAW，请在清单中登记文档和素材。

<a id="一つの曲で選ぶ--follow-one-song"></a>

## 用一首歌理解五种用途

| 目标 | 选择与原因 |
|---|---|
| [分享 Am–F–C–G](guides/zh/score.md#lite) | Lite 保存和弦名称及位置。 |
| [反复时选用另一条录制片段](guides/zh/score.md#visit-note-window) | Core 将对同一小节的每次访问与演奏位置及选中的录制片段关联起来。 |
| [一起传递歌曲和录音](#standalone-media) | 在 Core 中用相对路径引用录音，再将文件和录音文件夹按原有结构一起复制。 |
| [修改副歌的重音](read/zh/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | 工具提交编辑建议，宿主检查目标与当前状态，确认编辑并保存乐谱。 |
| [让 AI 只改编一个段落的贝斯](guides/zh/sessions.md#arrange) | 发送允许编辑的区间，比较生成引擎返回的候选结果，并选择一个采用。 |

[使用旧版歌曲文件和素材文件夹](#edition-and-file-versions)

<a id="file-structure"></a>

## 文件结构、运行时与 SDK

### 两种 JSON 文档

![两种 JSON 文档](images/structure/zh/song-json.svg)

Lite 和弦表与 Core 乐谱各有独立的 JSON 根对象。在 Lite 示例中，`sections[0].chords[0]` 是第一小节的和弦（`"Am"`）。Core 示例的 `harmony.chords[0]` 以 tick 表示和弦起点和时长，`tracks[0].clips[0].notes[0]` 则是第一枚旋律音符。

[four-bars.ostfl](../examples/sdk/four-bars.ostfl) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

<a id="standalone-media"></a>

### 一起传递独立 .ostf 文件和音频文件夹

本例中 Core 的 `resources[0].uri` 为 `"song/base.wav"`。应用从 .ostf 所在的文件夹沿这条路径即可打开 Daybreak 的试听录音。复制到另一台电脑时，请保持以下目录结构。

```text
workshop/
├── daybreak-with-audio.ostf
└── song/
    └── base.wav
```

WAV 文件保存在文件夹中。引用给出文件位置，播放时机另行指定。

[独立 Core 文件](../examples/sdk/workshop/daybreak-with-audio.ostf) · [引用的 WAV](../examples/sdk/workshop/song/base.wav)

**收到的是指定的录音吗？**

Daybreak 的两个 WAV 都长 15 秒，大小均为 360,044 字节，但两者在第 8.326 至 10.000 秒之间的 PCM 采样不同。Core 文件记录了原始录音整个 WAV 的 SHA-256。下面的示例会核对你选定的音频文件。

![两个 WAV 长度相同。第四小节的录音有差异，整个文件的哈希也不同。](images/workshop/zh/recording-identity.svg)

将 workshop 文件夹复制到已安装 SDK 的项目中，在该文件夹中运行以下任一示例。要检查另一个录音，请把最后一个参数换成 `song/variation.wav`。

```sh
node check-recording.mjs daybreak-with-audio.ostf daybreak.preview song/base.wav
python check-recording.py daybreak-with-audio.ostf daybreak.preview song/base.wav
```

原始录音返回 `match`。另一个录音返回 `mismatch`，退出码为 1。若 Core 文件省略可选的哈希值，示例会返回 `unpinned`，表示已计算 WAV 的哈希，但无法与作者指定的录音核对。找不到文件时会报告读取错误。

[JavaScript](../examples/sdk/workshop/check-recording.mjs) · [Python](../examples/sdk/workshop/check-recording.py) · [C++](read/zh/sdk/cpp/README.md) · [Rust](read/zh/sdk/rust/README.md)

要修改曲名并继续使用原录音，可在原 Core 文件旁另存一个文件。运行以下任一命令，再用上面的核对命令检查 `night.ostf`，结果仍为 `match`。只有曲名发生变化；如目标文件已存在，示例会报错。

```sh
node rename-score.mjs daybreak-with-audio.ostf "Night take" night.ostf
python rename-score.py daybreak-with-audio.ostf "Night take" night.ostf
```

[JavaScript](../examples/sdk/workshop/rename-score.mjs) · [Python](../examples/sdk/workshop/rename-score.py)

开发版 SDK 可在一次调用中按资源 ID 选择声明并核对给定 WAV。传入原始录音时，示例会输出保存的 URI、文件大小和匹配状态。

`song/base.wav 360044 match` · [JavaScript](../examples/sdk/workshop/inspect-resource.mjs) · [Python](../examples/sdk/workshop/inspect-resource.py)

### OSTFP 包内的文件与文件夹

![OSTFP 包内的文件与文件夹](images/structure/zh/project-members.svg)

这两个 ZIP 的内容不同。独立 .ostf 也可以通过相对路径引用外部素材文件夹。

在仅含乐谱的示例中，`manifest.json` 的 `score.path` 指向 `score.ostf`，可用 `score.sha256` 核对内容。在包含素材的旧版示例中，`documents[]` 列出制作及 DSP 文档，`assets[]` 列出 WAV 和滤波系数，`bindings[]` 将文档内的资源 ID 与声明的素材关联起来。打开其他项目时，也应按清单中的声明定位文件。

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### 跟踪一次音符编辑与音频渲染

![跟踪一次音符编辑与音频渲染](images/structure/zh/host-and-storage.svg)

假设工具将一个音符的力度从 80 调为 96。试听只改变播放事件。保存编辑时，宿主核对项目、选区和修订版本，以可撤销的事务接受提案，将 96 写入乐谱。接收方即使没有安装该工具，也可以按保存的力度播放。

*恢复工具链*时，可选的 Tools 草案复用 Production Session 可表达的设备顺序、实例 ID、旁通和设置。宿主保留缺失设备的状态，并报告无法执行的环节。对于乐器之前的附加音符处理链，部分表示方式仍在讨论中。在 DSP 示例中，`devices[0].portableDspGraphId` 指向 `dsp.json` 中的图。图中保存的是处理步骤。兼容的渲染器接收 PCM 并输出采样，可按需将结果保存为音频素材。

[Tools 契约（草案）](read/zh/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/zh/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/zh/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="choose-sdk"></a>

### 按要开发的应用选择 SDK

**给定同一段小节，TypeScript／JavaScript 和 Python SDK 读到的音符相同。** 显示在钢琴卷帘、列成清单还是用于分析，由应用决定。请选择与打开文件的进程和所需操作相对应的 SDK。

![按要开发的应用选择 SDK](images/structure/zh/sdk-operations.svg)

| 开发目标 | 在哪里调用什么 |
|---|---|
| Web 客户端 | 用浏览器中的 JS 或 TS 绘制钢琴卷帘。用户点击「显示副歌」时，界面可调用应用自己的 HTTP 接口，按返回的音高、开始和时长绘图。当前分发的 JS SDK 面向 Node.js，直接在浏览器使用需要单独确认支持 |
| Web 服务器（Node.js 或 Python） | Node.js 后端调用 `readCoreNoteWindow`，Python 后端调用 `read_core_note_window`。两种后端都能把同样的音符返回给同一界面。存储、HTTP 路由和登录由应用提供 |
| 原生服务或后台任务 | C++ 服务可链接 C++ 预览版，用 `ostf::inspectOstfpReadOnly` 打开上传的项目。Rust 服务可用 `inspect_score_overview` 读取作品。两者都能将曲名和轨道名返回浏览器，或在没有界面的情况下夜间建立索引。HTTP、访问控制和存储由应用提供。 |
| 桌面软件或本地脚本 | 有本地 Node.js 进程的桌面编辑器可在该进程中调用 JS SDK。Python 程序可读取整个歌曲文件夹，直接分析返回的音符。两者均可离线工作 |
| 原生 DAW、插件或工具 | C++ 宿主可集成 C++ 预览版，其中提供 VST3 工具发现接口草案。Rust 的 CLI、应用或服务可通过 Cargo 使用 Rust 预览版，读取歌曲信息并检查项目成员。两者都能读取曲名，其他操作需逐项核对 |

要编辑并保存副歌音符，可先查 TypeScript／JS 或 Python 的编辑 API。原生预览版适合已经实现目标操作的场景。这一仓库中所列的原生 SDK 语言是 C++。

[用 JavaScript 读取指定区间的音符](../examples/sdk/core-note-window/read.mjs) · [用 Python 完成相同操作](../examples/sdk/core-note-window/read.py)

#### 用 C++ 和 Rust 打开同一首歌

演示目录中有独立的 `.ostf` 乐谱，以及包含该乐谱的 `.ostfp` 项目。两个示例通过不同的输入读取相同的曲名和轨道名。两种预览版也都提供将项目内文件与清单声明进行核对的 API。 请获取本仓库的当前版本，在仓库根目录执行以下命令。

**C++：为项目选择器读取信息**

请准备 C++17 编译器、CMake 3.20 或更新版本、zlib 和 jsoncons 头文件。Windows 使用系统加密服务，macOS 和 Linux 还需要 OpenSSL 3 Crypto。将 `PATH_TO_JSONCONS_INCLUDE` 替换为包含 `jsoncons/json.hpp` 的目录。

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR="PATH_TO_JSONCONS_INCLUDE"
cmake --build artifacts/cpp-host --config Release --target inspect_ostfp_read_only
```

向编译好的程序传入项目路径。若使用 Visual Studio 等按配置生成目录的工具，Windows 可执行文件路径为 `artifacts/cpp-host/Release/inspect_ostfp_read_only.exe`。

```sh
./artifacts/cpp-host/inspect_ostfp_read_only examples/6.0/a-path-into-the-chorus.ostfp
```

输出 JSON 中的 `status` 为 `read-only-overview`，`title` 为 `A path into the chorus`，`tracks[0].name` 为 `Lead melody`。在自己的 C++ 应用中，可从 `ostf::inspectOstfpReadOnly` 返回的 `overview` 读取这些名称。 [C++ 示例](../examples/sdk/inspect_ostfp_read_only.cpp)

**Rust：为曲库建立一条记录**

安装好 Rust 和 Cargo 后，运行以下命令。示例用 `inspect_score_overview` 读取 `.ostf`，先输出曲名，再逐行输出轨道名。

```sh
cargo run --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/6.0/a-path-into-the-chorus.ostf
```

```text
A path into the chorus
  Lead melody
```

[Rust 示例](../sdk/rust/examples/song_summary.rs) · [inspect_score_overview](read/zh/sdk/reference/rust/score.md#inspect_score_overview)

#### 什么时候要按功能选语言

要修改副歌音符的力度并保存乐谱，可使用 TypeScript/JavaScript 或 Python 版已支持的编辑和保存 API。上面的两个原生读取示例提供可用于显示和检查的数据。发现外部工具时，C++ 宿主可通过 VST3 草案接口查询组件的操作描述；采纳编辑并保存结果由宿主负责。 [VST3 发现接口草案](read/zh/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<details>
<summary>查看 Lite、Core、OSTFP、Tools 和 DSP 的操作对照表</summary>

![各 SDK 支持的操作示例](images/structure/zh/sdk-operations-matrix.svg)

[TypeScript · expandLite](read/zh/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/zh/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/zh/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/zh/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/zh/sdk/reference/rust/score.md#inspect_score_overview)

</details>

<a id="apiを仕様分野から引く--find-apis-by-area"></a>

## 按规范领域查找 API

各编程语言的索引按处理的数据分类；跨领域的操作可以出现在多个分类中。C++ 与 Rust 为预览版。符合性按格式系列、版本和操作分别声明。

[TypeScript](read/zh/sdk/reference/typescript/README.md#by-area) · [JavaScript](read/zh/sdk/reference/javascript/README.md#by-area) · [Python](read/zh/sdk/reference/python/README.md#by-area) · [C++](read/zh/sdk/reference/cpp/README.md#by-area) · [Rust](read/zh/sdk/reference/rust/README.md#by-area)

<a id="lite"></a>

### Lite

用轻量 JSON 交换小节、和弦与短旋律。和弦谱查看器可以直接读取 Lite。 [查看指南](read/zh/sdk/reference/python/migrate.md#read_lite_note_window)

<a id="core"></a>

### Core

乐谱记录音符、和声、速度、记谱、歌词、歌唱与合唱轨道及演奏顺序。乐谱 tick 定位书写位置，演奏 tick 定位每一次实际经过的位置。 [查看指南](read/zh/sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

打开 ZIP，通过清单定位乐谱、附属文档和媒体。只提取乐谱时，其余成员不会包含在结果中。 [查看指南](read/zh/sdk/reference/python/archive.md#open_project)

<a id="production"></a>

### Production Session · Audio Model

记录设备、路由、录制片段与音频区域。Audio Model 把素材与非破坏性编辑计划关联起来。渲染前应检查引擎支持的操作。 [查看指南](guides/zh/audio.md)

[轨道冻结与解冻](read/zh/spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="sound"></a>

### Musical Expression · Portable DSP

在乐谱指定位置读取表情曲线，或对解码后的 PCM 运行受支持的 DSP 图。图描述处理流程，渲染器输出采样值。 [查看指南](read/zh/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="session"></a>

### Distributed Session

确定共享歌曲、位置、状态及各参与者的操作权限。网络通信与音频传输方式由宿主选择。 [查看指南](guides/zh/sessions.md#session)

<a id="exchange"></a>

### Efficient Exchange

请求缺少的素材区段，或交换编辑建议和提交结果，无须每次重新传输整个工程。 [查看指南](read/zh/sdk/reference/python/exchange.md)

<a id="generation"></a>

### Generation

[AI 连接与断开草案及示意图](read/zh/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

关联输入素材、可编辑范围和返回的候选结果。采用记录说明哪个候选结果已并入工程。 [查看指南](read/zh/sdk/reference/python/generation.md)

TypeScript 和 Python SDK 可以在本地生成和声及乐句候选。宿主审核候选后，将采纳的更改应用到工程。 [架构图和实现计划](MUSIC_GENERATION_ENGINE.zh.md)

首个获批的 SDK 实现已支持 TypeScript/JavaScript 和 Python 离线生成独立 Core 6.0.0 的四小节和声。调用者提供的 Provider 可使用相同的候选验证并生成供审核的独立 Core。现有 OSTFP 的有限编辑会核对两项身份、更新兼容制作会话的引用并保留附件。真实 AI 传输属于后续工作。 [离线和声 API 和示例](read/zh/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="tools"></a>

### OSTF Tools

这一可选草案涵盖工具发现、能力协商与编辑建议。已确认的编辑保存为常规乐谱数据。Plugin Context 与 VST3 发现流程各有自己的约定。 [查看指南](read/zh/sdk/reference/python/tools.md#negotiate_draft_tool)

[跨 DAW 编辑互操作配置](read/zh/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[OSTF Tools 如何工作](guides/zh/tools.md)

<a id="daw-extensions"></a>

### DAW 扩展的 OSTF 互操作

在未集成 OSTF 的 DAW 中，**支持 OSTF 的插件**可以独立打开和保存其支持的外部 Core 或 OSTFP 文件。例如，歌声乐器读取旋律和歌词，并将歌声送至 DAW 混音器。多个插件要编辑同一首歌时，须明确加入同一兼容的会话管理器。管理器负责确认编辑、撤销和保存外部 OSTF，DAW 工程另行保存。

| 运行环境 | 谁管理歌曲并确认编辑 |
| --- | --- |
| 兼容宿主中的 OSTF Tools | DAW 管理已打开的歌曲，确认工具提案并负责工程的保存和撤销。 |
| 未集成 OSTF 的 DAW 中的 OSTF 插件 | 单独使用时插件管理自己的导入副本。共享时，会话管理器管理 OSTF，DAW 接收插件输出的音频。 |

此处是运行时互操作草案。SDK 已提供进程内会话管理器。独立插件间的通信和实际 DAW 接入仍待验证。

[乐器、效果器及其他 DAW 扩展的 OSTF 互操作](read/zh/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

[未集成 OSTF 的 DAW 使用图解](guides/zh/external-ostf.md)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

检查实现声明支持的文档版本与操作。验证记录描述特定输入下实际观察到的结果。 [查看指南](read/zh/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

保留原始字节、计算哈希并读取诊断。各项操作的支持版本、限制和错误条件见对应参考条目。 [查看指南](read/zh/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/zh/spec/6.0/SPECIFICATION.md) · [格式系列与迁移](read/zh/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="edition-and-file-versions"></a>

## 与旧文件的兼容性

**OSTF 6.0 是整套规范的版本。** 交换音乐时，按对方需要的内容选择 Lite、Core 或 OSTFP。编写读写程序或与旧软件交换文件时，才需要查看各个文档的版本字段。

- **OSTF 6.0 新增或扩展** — 例如，本版规定如何判定项目中两个文件名解析后是否发生路径冲突（D6-111）。6.0 正式采纳的变更归入这一类。
- **继承自 OSTF 5.4** — 例如，在 6.0 中仍可用 Lite 传递和弦进行，并保留原有含义。旧应用可能支持这一操作，但不能因此推定它能打开整个 6.0 项目。

OSTF Tools 等尚待正式采纳的提案标记为“草案”。

OSTF 5.4 加入了 Lite，6.0 继续沿用。Core 是原有的 .ostf 格式，5.3 的正式规范已对它作出说明。

Core 5.3、5.4 和 6.0 都有这个引用字段。 在迁移独立 Core 文件时，Python SDK 会提示不支持以 5.3 为源版本；对于 5.4，若外部素材未经验证，也会停止转换。原文件和素材文件夹仍可使用。

核对 WAV 与迁移 Core 是两项独立操作。若独立 Core 5.4 声明了录音，即使宿主已经核对 WAV，只接收 Core 字节的迁移 API 仍会在 `/resources/0` 报告 `standalone-resource-unverified`。原文件与音频文件夹仍可一起打开。没有资源声明的文件可按已支持的路径迁移。

开发版 SDK 也可以同时接收旧版独立歌曲文件和录音并执行迁移。以 Daybreak 为例，传入 5.4 文件及素材 ID `daybreak.preview` 对应的 WAV 字节。返回的 Core 6.0 文件仍引用 `song/base.wav`。可将新歌曲文件保存在原文件旁边，或将歌曲和录音文件夹一起复制到新位置。示例在内存中检查结果。

[Daybreak · Core 5.4](../examples/sdk/workshop/daybreak-legacy.ostf) · [JavaScript](../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../examples/sdk/workshop/upgrade-with-media.py)

<details>
<summary>供读写程序开发者查阅：文件标识和迁移步骤</summary>

| 文件或用途 | 从文件读取的值 | 读取程序据此决定什么 |
|---|---|---|
| Lite 和弦表 | `format: "OSTF-Lite"`, `version: "1.0.0"` | 如何读取和弦表 |
| 独立 Core 乐谱 | `format: "OSTF"`, `version: "6.0.0"` | 采用哪套乐谱结构与语义 |
| 6.0 的 OSTFP 项目 | `packageVersion: "2.0.0"`, `score.version: "6.0.0"` | 如何分别读取打包清单及其声明的乐谱 |
| 打开旧版 5.4 项目 | `packageVersion: "1.4.0"`, `score.version: "5.4.0"` | 按原有规则读取既有项目 |

使用独立标识后，打包清单可以更新，而乐谱本身的解释方式仍能保留。要把 Lite 1.0.0 和弦表放入 6.0 项目，先展开为 Core 5.4.0，再显式迁移到 Core 6.0.0。只改版本字符串会让读取规则与实际内容不符。SDK 的版本号标识软件库的发行版。 [正式规范](read/zh/spec/6.0/SPECIFICATION.md) · [文档兼容性对照表](read/zh/spec/6.0/CONFORMANCE_AND_VERSIONING.md)

</details>

<details>
<summary>查看这两个示例的版本</summary>

`a-path-into-the-chorus.ostfp` 使用 Core 6.0.0 和 Manifest 2.0.0。`04-portable-dsp.ostfp` 使用 Core 5.4.0 和 Manifest 1.4.0。

</details>
