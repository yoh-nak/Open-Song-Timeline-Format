<a id="ostf-60-開発計画"></a>
# OSTF 6.0 开发计划

[![English](../../../images/nav/lang-en.svg)](../../en/docs/DEVELOPMENT_PLAN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/DEVELOPMENT_PLAN.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/DEVELOPMENT_PLAN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](DEVELOPMENT_PLAN.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../DEVELOPMENT_PLAN.ja.md)



<a id="ostf-toolsの実装を優先"></a>
## OSTF Tools 优先执行

SDK 0.13.0 已正式发布，验证了与 0.12.0 的向后兼容性和三个环境的分发。SDK 1.0 将确定稳定性保证覆盖的操作和环境，并在候选版自身的提交上验证公开 API 和分发包。OSTF Tools 在独立 DAW 中的互操作性依据该 DAW 自身的操作记录验证。 [SDK 0.13.0 发布核验记录](../../../releases/receipts/SDK-0.13.0.json) · [按 API 分组的验证记录](../sdk/API_ARCHITECTURE.ja.md#sdk-1-0-evidence)

OSTF Tools 的插件格式适配器面向 VST3、CLAP 和 Audio Units（AU）。Audio Units 参考测试在 macOS 上使用 AUv3。

AAX 不属于适配器规范、实现或一致性测试的范围。Production Session 中已有的 `aax` 值用于记录已保存设备的格式。

Windows 上的 VST3 参考测试确认，切换订阅时宿主会丢弃旧通知，并跟踪新读取范围内的修订。下一步是在独立 DAW 的控制路径中结合编辑、保存和撤销复现该切换。 [原生测试图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

Windows WAL 模式参考测试覆盖了保存力度后重新打开、VST3 重连、修改曲名、撤销与重做，以及重做后应用 VST3 提案和拒绝越权提案。 [示意图与参考代码](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

同步还剩一组第三方 DAW 互操作测试。检查器可将真实 DAW 中两组订阅的通知和读取结果与保存并重新打开的 OSTFP 比对。当前环境没有兼容适配器，运行需要 DAW 侧集成。如发现问题，修复后复测相关项目。 [在外部 DAW 中验证同步](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="audio-analysis"></a>
## 音频分析

为效果器、分析插件、轨道、混音器和乐器提供独立的电平和频谱测量。音高检测和音源分离均为可选功能。

修复、录音诊断和效果比较共用参考测量。分别评估交流嗡声、爆点、削波、齿音、单声道兼容性和频带掩蔽，独立验证修复处理。

将语句候选关联到原声道和图层。分别评估说话人识别、歌词对齐、片段搜索和审核后的字幕导出。

将持续背景中的起音和静音边界分开验证。用作编辑点前，与已审核的打击声、呼吸及辅音标记核对。

分频带比较单声道抵消与平滑电平。分别测量 PCM 输入和实时读数开销，并测试可变块长。

将 Audio Analysis 开发为 SDK 的共用组件。先定义 PCM 窗口、时间基准和缺失估计的处理方式。音高编辑和音源分离分别与所需的专用分析同步开发。复用结果前核对源音频的身份。

对先前643例应用相同的固定周期、独立搜索和共同偏移判定，按乐器统计可修正例数和命中增减。

未来插件显示可复用现有DSP分析。`examples/sdk/audio-analysis/display-data.md` 区分可读取的数据与缺口，讨论如何安全交给宿主。本次不实现GUI或新API，继续当前分析开发。

规划外部设备及LLM工具通过核验权限的宿主发起只读请求，由本地分析DSP返回限定范围的结果。建议与批准后的应用分离。连接尚未实现。

<a id="オーディオ解析の分類と開発順の根拠"></a>
### 音频分析的开发顺序与依据

输入与时间轴。共用 PCM 检查、声道选择、帧范围及哈希。仅在采样和参数一致时复用缓存。原音独立保存。

声学测量。乐器、效果器和电平表共用峰值、均方根及复数频谱。利用同步窗口开发立体声相关性、响度和瞬态检测。自动编辑前用独立信号验证电平与相位。

区间与修复。将活动边界和参考频谱用于歌词定位、片段导航与噪声诊断。频带差值不能判定嗡声或爆点。抑制前评估呼吸、鼓声和轻辅音的误检。

音乐与语言分析可并行。由单音音高和候选音符扩展至颤音、节拍与和弦。先用独立人声生成带时间的歌词候选。用核对过的歌词分别测量字错率、漏行和边界误差。语音测试无法验证演唱识别精度。

按需分离音源。现有 HPSS 估计谐波与打击成分。持续伴奏会掩盖歌词间隙。比较同一演唱的独唱、混音和分离版本，分别测量串音与识别损失。

审核与乐曲对齐。保留源帧和重复歌词。Core 示例的一个音节对应两个音符。先指定音频与乐曲的时间映射并审核音节分组。保存前验证反复、变速和一字多音。

<a id="portable-dspを独立して開発配布する"></a>
## 独立开发与分发 Portable DSP

Portable DSP 是 OSTF SDK 的长期组件，适用于 DAW、独立音频应用、插件、音频分析、离线和实时处理、实验及 AI 辅助处理。成功标准是 OSTF 生态之外的开发者可以获取独立发行包，用 C++ 创建并分发效果器和乐器。

```mermaid
flowchart RL
    Apps[Standalone apps] --> API[Public developer API]
    Hosts[VST3 / CLAP / AU] --> Adapters[Optional format adapters]
    Adapters --> API
    Studio[OSTF Studio] --> Integration[OSTF document integration]
    Integration --> API
    Documents[Portable DSP graph specification] --> Integration
    API --> Runtime[Host-independent runtime]
    Runtime --> Algorithms[DSP algorithms]
```

| 层 | 负责的契约 |
| --- | --- |
| 规范 | 定义图、基础算子、单位、连接和数值约束。已发布的 OSTF 图包含对 Score 和 Production 的现有引用。独立运行时无需这些文档即可使用，通用图的存储格式将另行设计。 |
| 运行时 | 负责缓冲区处理、准备、重置和处理状态。明确准备阶段允许分配内存的范围，以及处理回调的限制。 |
| 算法 | 让滤波器、延迟和振荡器等独立于宿主。分别验证各算法的数值容差、采样率、状态、延迟和尾音。 |
| 公共 C++ API | 研究效果处理器与乐器共用的处理生命周期。候选契约包括缓冲区、稳定的参数 ID 和单位、带采样偏移的事件，以及预设状态的版本与迁移。 |
| 插件适配器 | 将 VST3、CLAP、AU 及未来格式的总线、事件、宿主状态保存和调用顺序映射到通用 API。各格式专用 SDK 和构建留在适配器中。 |
| OSTF 集成 | 宿主从项目中解析图、素材和自动化，并将它们交给公共 API。OSTF Studio 同时作为使用方和参考实现。 |

首阶段实现了可独立构建的 C++17 库、原位固定增益和链接到已安装库的独立应用。当前预览已包括有状态处理的准备和重置、延迟与滤波器，以及可选 C ABI。独立正弦波乐器和可选 CLAP 示例展示了宿主接入方式。在宣称支持前，需在各目标宿主验证兼容性和实时性能。

Studio 与外部开发者可以通过相同流程提供许可明确的算法、独立测试输入和误差容限。迁移现有 Studio 处理前，先采集涵盖预设、自动化及分块方式的音频，再比较迁移前后的结果。分发时应包含共享代码的 MIT 声明，并单独核对导入资源和外部 SDK 的条款。预览期间 C++ ABI 可能变化。稳定版将定义兼容范围和变更流程。 [独立 C++ 构建和 API](../sdk/portable-dsp/README.md)

<a id="aiへの接続切断"></a>
## 连接和断开 AI

[AI 连接草案](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)指导使用 SQLite 参考提供方验证恢复、状态查询和取消。如果保存取消操作后立即丢失响应，两种 SDK 均可在重连后查询状态以确认已受理。真实服务和 DAW 的验证取决于相应集成。

<a id="daw拡張機能のostf連携"></a>
## DAW 扩展的 OSTF 集成

[不支持 OSTF 的 DAW 中的外部文件和共享会话](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)指导实现和验证 SQLite 保存与操作记录的原子提交、跨语言查询及协调方停止后的恢复。下一步回到原生读取与同步测试，确认替换读取授权后客户端舍弃旧订阅取得的视图。普通文件的条件替换需按存储目标分别验证。

[互操作草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)定义了在同进程歌唱乐器和效果器示例中验证的读取与同步配置第 1 版。下一步在 VST3 中复现授权范围、过期响应和订阅失效，并确认 M4L 连接可提供的能力。针对各连接验证播放位置同步，以及编辑提案的保存和撤销。

<a id="フリーズの保存往復"></a>
## 冻结、保存与重新打开

[轨道冻结规范](../spec/6.0/TRACK_FREEZE_DRAFT.md)指导验证保存候选的创建、参考宿主的条件保存、重新打开和撤销，以及单个音频区段的音频选择。MIDI 用例通过测试乐器和插入效果生成 PCM，并实测冻结期间的处理切换与推子前后发送。 [核对保存状态和音频](../examples/sdk/track-freeze/README.md#check-a-daw-capture)覆盖 MIDI 和单个音频区段。下一步经 DAW 适配器采集并比较两者的保存和音频输出。真实宿主完成往返验证后确定版本绑定。

生成保存候选前，检查原音频区段的源帧和淡入淡出范围。对 SDK 能读取的整数 PCM WAVE，将实际帧数、采样率和声道数与保存的素材信息比对。检查 Portable DSP 图与素材，并在冻结和解冻候选中更新指向 Production 的哈希引用。还需检查因启用或旁路自动化而在中途使用的素材。参考宿主验证了推子变更、拒绝编辑原设备，以及在一次保存中解冻并编辑后执行撤销。 [独立 DAW 适配器入口](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)可采集并比对同一组操作的输出。下一步是通过兼容的 DAW 适配器采集 MIDI 和音频输出。

[通过重新渲染替换冻结音频](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)替换所选轨道的记录，同时保留旧 WAV。 [参考宿主](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)复现了条件保存冲突，重新打开后选用新 WAV，并确认撤销和重做能精确恢复各自的 ZIP。 [采集替换渲染结果](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)也可核对这些结果。下一步是获取兼容 DAW 适配器的输出。

[解除所有轨道的冻结](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)检查所有目标，并在同一个候选版本中解除冻结。 [参考宿主](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)确认一次保存可解冻两条轨道，撤销和重做可精确恢复各自的 ZIP。 [采集所有轨道解除冻结的结果](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)也可检查保存冲突和两条轨道的信号。核对真实 DAW 的输出后再确定版本绑定。

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## 图解 MIDI、乐谱转换与插件状态

六张图说明 MIDI 2.0、表情、DAWproject、MusicXML、乐谱标记与插件状态。提案保留原标记并记录生成播放值的决策。

我们核对了 MusicXML 4.0 示例中的三种记谱符号，并在两种 SDK 中测试了独立 Core 和使用静态路由的 OSTFP 的条件保存。Python 与 JavaScript 在单段或多段录音的保存冲突、重新应用、撤销和重做方面结果一致。DAW 验证可同时复核 12 kHz 和 48 kHz 音频、保存的 ZIP、保存历史和验收记录。develop 分支的 SDK 检查会比对六类 JSON 诊断结果。48 kHz 验证仍需独立 DAW 提供输出。 [四语 DAW 诊断指南](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)

[转换与播放设计](../../../guides/zh/score.md#format-exchange)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## 按保存的速度计算音频边界

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

<a id="選択区間の長さをオーディオのフレーム数で読む"></a>
## 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

C++ 概览以 double 保存 BPM，帧数分数精确对应此存储值。在 480 PPQ 和 44100 Hz 下，120.1 BPM 的一个 tick 在 C++ 概览中为 64651283713228800/1408547695956241，Rust 从源文件读取则为 55125/1201。120 BPM 时两者都是 735/16。

<a id="liteの曲を-ostfl-で保存する"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## 在 Rust 预览版中计算选区时长

Rust 预览版测得跨越 62.5 和 125 BPM 的两拍共 1.44 秒。Windows 库测试通过 20 项，跳过 10 项需要外部测试样本的用例。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## 试用两个 3/4 拍小节

两种安装后的 SDK 均展开了图示的两个 3/4 拍小节，并还原了相同的音乐数据。Python CLI 报告与实际输入输出字节一致。每种 SDK 还验证了九个用例，涉及重复键、数值舍入、修改 ID、超出段落的音符时值，以及歌曲语言与歌词语言的区别。

下一步在原生预览中比较所选 Score 区间的秒数。C++ 参考用例包括三个速度和空区间。Rust 将检查相同区间、起点无可用速度、速度顺序错误和数值边界。

<a id="曲を切り替えても変換元を特定する"></a>
## 切换歌曲后仍可识别转换来源

验证了五种公开 JavaScript 转换操作和一次项目导出拒绝。通过继承的 getter 提供 URI，并在调用后切换文件。每份报告仍记录初始选择和项目中的 Score 路径。

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## 根据打开的文件选择导出操作

显示导出操作前，先读取已安装 SDK 的能力声明。独立 Score 使用 Core 对应的声明，项目使用 OSTFP 对应的声明。两者均有输入条件。实际转换文件并检查报告后，再分享和弦进行。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## 从仅含 Score 的项目导出四个和弦

`projectOstfpToLite` · `project_ostfp_to_lite`

JavaScript 和 Python 从 music/rehearsal.ostf 中导出四个和弦，逐项记录允许省略的字段。测试覆盖语言列表未经授权、项目 ID 不符和存在附属文档三种拒绝情形。输出指纹按各 SDK 实际生成的字节计算。TypeScript 严格类型检查下可以访问完成报告中的省略项。

<a id="liteに書き出せないときに元の曲を残す"></a>
## Lite 导出被拒绝时保留原曲

只允许省略副标题时，原先两种 SDK 仅返回语言列表的位置，没有拒绝报告。开发版现在记录完整输入的身份、请求的策略和剩余的拒绝原因。JavaScript 和 Python 各通过三项针对性回归测试。四种语言的指南复用相同和弦进行图。下一步将该投影扩展到仅含乐曲的可省略封装，同时验证原始项目身份和乐曲成员路径。

[OSTF Lite 第 9–10 节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/OSTF_LITE.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## 保留微弱差异并固定 SDK 候选版范围

从干净提交验证 SDK 0.11.0 候选版。在三个 CI 环境核对安装包身份、能力声明、两个 PCM 示例和双向审计交换，检查源码 ZIP 及校验和。固定候选版内容后继续开发计划内的下一项通用操作。

[SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="24ビット録音と参照用pcmを比較する"></a>
## 比较 24 位录音与有符号 PCM 参考数据

即使波形看起来相同，录音与参考信号仍可能相差一个最低有效位。准备比较有符号 24 位 RIFF/WAVE，涵盖 16 位参考音频、正负极值、奇数长度的单声道数据块和指定帧窗口。用归一化振幅求最大误差及均方根。解码器声明与 WAVE 头不符时应拒绝比较。

[JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="sdk-0100候補版の配布物を検証する"></a>
## 验证 SDK 0.10.0 候选分发包

包元数据现已标记候选版本。安装 npm 包和 wheel，核对运行版本与 DSP 能力并重新测量立体声精度。重新打开源代码 ZIP，检查示例、测试数据、手册和 API 索引。已发布的基准版为 SDK 0.6.0。

[SDK 0.10.0](releases/SDK-0.10.0.md)

<a id="固定設定のソフトサチュレーションを検証する"></a>
## 测量静态软饱和曲线

使用含静音、小振幅和超过上限振幅的短信号，独立于两个 SDK 计算基准采样。检查两个 DSP 版本、立体声、干湿混合、数值出错时的完整帧以及 tanh 绝对误差。对特定版本的字节一致性结论需要在具体环境中测量。

[Portable DSP 第 5 节和第 8.3 节](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) · `docs/PORTABLE_DSP.md`

<a id="sdk-090の検証範囲"></a>
## SDK 0.9.0 验证范围

在每个 CI 平台用安装后的 JavaScript 和 Python 包渲染同一个立体声示例并核对图中的数值。核对 npm 包和 wheel 与各平台记录的哈希，并确认源码 ZIP 包含处理图、测试向量、示例、图解和各语言手册。

[SDK 0.9.0](releases/SDK-0.9.0.md) · [PCM](../../../guides/zh/audio.md#hard-clip)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## 连同 WAV 迁移 Daybreak 歌曲文件

开发版 JavaScript、TypeScript 和 Python SDK 支持按素材 ID 提供完整字节，将独立 Core 5.4 文件迁移到 Core 6.0。转换后宿主仍可使用原素材 URI。

[Daybreak](../../../OVERVIEW.zh.md#edition-and-file-versions) · [JSON](../../../../sdk/fixtures/standalone-media-migration.json)

<a id="単体coreと録音の受け渡し"></a>
## 传递独立 Core 和录音文件

将宿主选定的字节与可选的资源哈希比较，并在修改曲名后保留声明。两个 SDK 使用相同的原始及替代录音测试。下一步检查宿主如何通过 ID 从多个资源中选择一个，包括无哈希、未知 ID 和重复 ID。

[Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="クリップに記録されたmidiメッセージを読む"></a>
## 读取片段中写入的 MIDI 消息

读取指定音轨与片段中保存的六种消息。用同一段持续 D4 在两个 SDK 中核对控制器、压力、程序编号、14 位弯音、提前事件、左闭右开区间及通道和顺序。

[Core](../../../../examples/sdk/score-expression/hold-the-d.ostf) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

<a id="sdk-070の開発範囲"></a>
## SDK 0.7.0 开发范围

按 Core 源时间轴读取指定声部和片段中已记录时刻的音素，保留片段偏移、歌词单元与可选音符引用、音标体系和同刻排序。在两种语言中核对提前发音、区间边界、无时间信息以及无效引用。

<a id="sdk-060公開後の開発計画"></a>
## SDK 0.6.0 发布后的开发计划

下一版将研究如何把歌词单元中已记录的音素事件传给歌唱编辑器。先按规范核对各时间轴及换算规则，再用同一组样例验证跨边界事件、缺失引用以及未填写音素的情况。发音推断和音频渲染另行开发。

[SDK 0.6.0](../../../releases/receipts/SDK-0.6.0.json)

<a id="sdk-060-の開発範囲"></a>
## SDK 0.6.0 开发范围

按源 tick 区间读取单轨保存的音符和歌词对应关系。保留完整时长、多对多关系及无歌词音符。复用音符、引用及上限检查，以同一示例和图核对两个语言包。发音、合成及演奏访问顺序留待后续。

<a id="sdk-050-公開後の次期開発"></a>
## SDK 0.5.0 发布后的下一步开发

歌曲软件指定的 track 和 score 区域中提取 lyrics 和相应 note 的用途是下列候选人。基于现有语音传输例子和参考测试,如果一个语音曲转到多个声音中,则决定如何返回窗口的笔记、没有语音的声音以及缺乏参考的原始ID和时间。合成发动机在呼叫侧选择。TypeScript/JavaScript 和 Python 将相同的字母和音频列与共享分数相结合,并添加图表显示歌曲的位置。 [现有歌曲软件传输例子](../../../guides/zh/score.md) · [SDK 0.5.0 公开记录](../../../releases/receipts/SDK-0.5.0.json)

<a id="sdk-050-の開発範囲"></a>
## SDK 0.5.0 的开发范围

保持游戏顺序搜索的现有信号,有限Visit的 track 别 `fixed`・`silent` 处理它。指定部分优先于计划的默认值,并将默认值 `unspecified` 在此情况下,我们将检查每个轨道的实现方式。需要外部实现。 `open` 包括未确定的轨道的计划将被诊断,而不会返回部分结果。只剩下第二次重复的伴奏休息的分数,将笔记、Comp、播放时间、SDK的诊断、图解和安装的分配相匹配。標準是OSTF 6.0.0。

<a id="sdk-040-公開後の次期開発"></a>
## SDK 0.4.0 发布后的下一步开发

重复相同的栏,使用第二次随伴 track 无声的 score,将 Visit 的 track 分区固定和无声时的优先顺序、原始笔记 ID 和播放区域与 TypeScript/JavaScript 和 Python 相匹配。需要外部输入的开放部分的诊断,以及结果部分返回的条件也先决定。SDK 0.4.0 引入的所有 track 固定图像作为回归例子。 [公开记录](../../../releases/receipts/SDK-0.4.0.json)

<a id="sdk-040-の開発範囲"></a>
## SDK 0.4.0 的开发范围

对于单一Core 6.0.0 的有限Performance Plan,在Performance Tick 的 half-open 间隔中显示固定播放笔记。Source Tick、实门、Visit ID 兼容,并在同一区域重新访问时将无音选项、连续Section 和硬件切割与 TypeScript/JavaScript 和 Python 相结合。目标是使用固定值在整个轨道的计划。部分不同实现方式、直播、Clip Choices、音频处理将随后处理。保持标准 6.0.0 和现有 Source Tick API。

<a id="sdk-030-公開後の次期開発"></a>
## SDK 0.3.0 发布后的下一步开发

从保存时的Source Tick,将有限Visit 转到按游戏顺序进行的笔记图。同一栏播放两次,单一的Visit 更改Comp 的共用分数,先确定输出顺序、原始笔记 ID、播放位置、上限和不符合条件。 [0.3.0 公开记录](../../../releases/receipts/SDK-0.3.0.json)

<a id="sdk-030-の公開範囲"></a>
## SDK 0.3.0 的公开范围

对于单一的 Core 6.0.0 存储状态,在 Source Tick 的 half-open 间隔和任何 track 剪辑中查看笔记。与招聘中的Comp输出和常规剪辑相结合,除非候选人、未招聘输出和无效的笔记。兩個 SDK 都會閱讀相同的分數、選項範圍、異常输入,並將安裝的分配和圖形與結果相匹配。Performance Visit 的交换和直播选项适用于后期。

从公开声明中产生单语指数、论点和结果的图和成员列表,并通过SDK分布验证检查与声明一致。

<a id="sdk-020-公開後の次期開発"></a>
## SDK 0.2.0 发布后的下一步开发

0.2.0 分发包验证[公开记录](../../../releases/receipts/SDK-0.2.0.json)参见。接下来,在 Core 6.0.0 中指定 track、clip 中的Take 以确定笔记的阅读范围。首先,定义共通的分数和预期值,包括同时音频、剪辑界限和招聘外Take,并在两种语言中验证对目的笔记的属性、区域和上限。随后的音频处理、AI、分散会议的对象将在SDK响应表中跟踪。

<a id="sdk-020-の対象と完了条件"></a>
## SDK 0.2.0 的对象和完成条件

将固定Lite 1.0.0 旋律在指定区域中显示的阅读 API 添加到 TypeScript 和 Python。使用 Source Tick(PPQ 960)的半开放间隔,以检查部分界限、同时发音、无声、虚假输入和保持输入的共例和两种分配。標準 6.0.0 的本文和計劃將繼承。所有19系列和SDK合同的现状都将承担应对表。下次,我们将考虑Core的多个 track、clip 和 Take 的有效范围。

每个功能可运行的样本、从输入和输出中可播放的轻量级图形、日英操作描述、API指数同时更新。如果在内部修正案中图表不变,则将原因留在进展记录中。

**2026 - 11 - 30 点**　OSTF 6.0.0 和 SDK 0.1.0 在 GitHub Releases 上正式发布。19系列的继承、公开API、方案和使用例相结合,发行的npm 轮子通过了3个环境分布考试。

**首頁 〉外文書 〉歌曲 〉時間表格** 固定 5.4 文件的标准,管理 6.0 文本和每个语言的 SDK 在相同的存储库。实施范围和执行结果应按操作跟踪。

<a id="1-開発の到達点"></a>
## 1、发展进展点

第一個成果是“無需失去真正的 5.4 數據,可以開啟、參閱和儲存內容的有限 SDK”。将从实施中获取的问题反映在6.0设计中。现有文件 `version` 把它放在一边 `6.0.0` 更改工作不包括在转会中。

标准的拖拉机、SDK代码、响应范围和执行记录将平行更新。SDK 不符合的标准区域说明了如何保持、理解、编辑和执行。需要无法使用的发动机的功能将分类和存储结构的阶段与可运行的阶段。

<a id="2-進捗の正本"></a>
## 二、进展的原文

- [首頁 〉外文書 〉西洋文學 〉Status.json](../../../../STATUS.json)目前的对象版本、阶段、工作状态、未执行事项。
- [SDK 功能目录](../../../../sdk/features/README.zh.md)：各功能的状态、验证范围、限制及证据。
- [`SDK_COVERAGE_PLAN.md` 的内容](SDK_COVERAGE_PLAN.md)概念API和模块的实施计划。没有真正的能力声明。
- `spec/6.0/`6.0的设计和兼容性和变更判断。

`STATUS.json` 这是工作状态记录。它不被解释为 OSTF Implementation Profile 或公共项目的一部分。请不要将计划完成条件和实际实现的内容混合在同一个字段中。

<a id="3-段階別の作業"></a>
## 3、工作阶段不同

| 阶段 | 具体成果 | 对声明的批评材料 |
|---|---|---|
| **M0 標準資料固定** | 同包 5.4 存档,了解原本、版和依赖关系。阅读现有工作和变更历史。 | 可识别实施引用的斯基马标准文件版本。 |
| **M1 可存储的 SDK** | 使用 TypeScript/JavaScript 和 Python,实现 5.4 Core 和 OSTFP 的有限下载、参考、保存和输出。 | 对象、限制、原始保存方式、错误可以通过公开API解释。 |
| **M2 含义和限制编辑** | 实施参考关系、时间单位、编辑范围、变更前状态的合并、相关黑客更新。 | 可以拒绝支持范围之外的更改,并将允许的编辑保持一致。 |
| **M3 Lite 和小用例** | 按照Lite的规则进行扩展,并实施明确损失的缩小。使用小型CLI样品。 | 沉默的量子化、歌声生成、代码解释不加,指向不同的反应范围。 |
| **M4 交换与生产合作** | 从本地交换状态机开始,逐步实施部分采购、提议、应用、生产请求和候选人的交付。 | 部分数据、整体状态、生成候选人、招聘区分,可处理重试和旧状态。 |
| **M5 6.0 的格式确认和转换** | 通过实施,决定采取所需的变更,并将6.0标准本文、计划、从5x转移到旧版本的投影。 | 可以跟踪变更的原因、兼容性影响以及SDK的实施范围。 |
| **M6 使用前的整合** | 建立多用途共享操作和相互操作的界限。添加所需的语言和转换器和发动机。 | 使用点依赖的SDK版本、操作、对象格式以及实际执行情况将明确。 |

M5的审查从M0继续。表的顺序并不意味着“此前不要考虑6.0”。6.0 的电缆格式作为符合的发布时间,从设计驱动开始时分开。

<a id="60とsdk-010の発行準備結果"></a>
### 6.0 和 SDK 0.1.0 的发布准备结果

| 目标 | 實驗的內容 |
|---|---|
| 標準 計劃 | Core 6.0.0 和 Manifest 2.0.0 版本的结合,19 系列的继承,固定 5.4 原始89 文件,目录版 7 的 18 个图表。 |
| 兼容性和SDK | 对应表中列出的输入,原始保留、资产解决、限制编辑、转移、投影、未响应操作的诊断都以两种语言进行。 |
| 引入和重复性 | Windows Server 2022、Ubuntu 24.04 和 macOS 15 采用了 0.1.0 npm 和 wheel 隔离。源 ZIP 由同一委托的两次生成一致。 |
| 扩展 | C++ 和 Rust 是预览。对于一般主机,额外的DSP、外部发动机、实际产品中的任何OSTF Tools的相互操作是连续的。 |

发行目标命令和验证的文件的哈什[准备记录](../../../../STATUS.json)答案范围和验证方法[公开政策](RELEASE_POLICY.ja.md#1-現在の状態)是的。未来的目标包括额外的DSP、先进的音频编辑、外部发动机协作和原始SDK扩展。 [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

<a id="m0基準資料の固定"></a>
### M0:标准文件固定

在存储库的路径中,Codex 会执行以下操作:

```text
python tools/bootstrap_baseline.py
```

以 Python 的名称为环境。 `python3` 是的 `py` 在这种情况下,使用可用的东西。展开前 `reference/ostf-5.4.0/` 是的。这是包装材料的部署,而不是规格兼容性验证或SDK操作测试。

第一個順序是路由。 `AGENTS.md` 和 `START_HERE.ja.md`、`STATUS.json` 和 [SDK 功能目录](../../../../sdk/features/README.zh.md)標準版本 `docs/SPECIFICATION.md`、`docs/SDK_CONTRACT.md`、`docs/IMPLEMENTATION_PROFILES.md`、`docs/PACKAGE_AND_MIGRATION.md` 是的。详细信息将转到对象功能的文档和计划样本。你不需要从一开始就每次重新阅读一个巨大的所有项目参考。

原始的 ZIP 和采用 5.4 标准不编辑。如果有疑问,请记录文件名、节点、JSON Pointer 和例子,并区分 6.0 的修正案和 5.4 的兼容性。

<a id="m1最初に実装する範囲"></a>
### M1:首先实施的范围

实施顺序是共同的数据类型和字符串的所有权,核心的严格输入处理,包装内容参考,保存和写出,能力和诊断的公开。您不需要在 TypeScript 和 Python 中将内部的类配置相同。从外面看见的结果、损失和失败的意义。

| 目标 | M1 所需的操作 |
|---|---|
| 入口所有 | 呼叫源的可变泡格的变化不会改变开放的项目或请求的同一性。 |
| UTF-8 和 JSON | 保持原始工作列。重复密钥、无限数、对象形式的数字范围等,应当明确处理。分析的对象的重序列不与原始字符串相同。 |
| 核心 5.4 | 处理准确的版本和必备的结构。不可理解的必然含义不回应,不假装可以阅读。 |
| OSTFP | 首部不压缩 `mimetype`处理第二名成员的Manifest,其版本,宣布的成员和实际数据的反应。首页文件内容符合规则的固定数量。 |
| 發展範圍 | 设置入口大小、会员数量、部署总量、名称重复、路线外的通道等上限和诊断。资产不行。 |
| 保持 | 保持未修改的原始文件、未知扩展、非活跃资产、ID、音源和插件的不透明状态。 |
| 保存 | 不可改变的原文重写与故意重组的区别。如果新的 ZIP 或 JSON 的实用工作变化,则使用新的黑客。 |
| 能力 | `basic/read`、`preserve`、`write` 以其定位为记录。未宣布所有模块的响应或所有形式编辑。 |

“可以复制工作”和“理解所有核心项目的含义”是不同的能力。虽然包装的原始保存可能,但不能宣布可以播放内部音频。如果 SDK 可以写下新的最小核心,则会创建一个实用的结构,包括必需的集合、时间单位和 ID。不要用空 JSON 或成功旗帜替代未实施的字体。

M1 的使用例子是打开输入文件,显示曲名、版本、配置和保留的资产,并将其存储到另一个输出点。您不需要上传原始文件。在整个包装的保存未实施的阶段,我们将报告核心单元的完成范围,然后继续下一步。

<a id="m2意味の検査と限定編集"></a>
### M2:意义测试和限制编辑

第一個編輯對象僅限於追蹤意義影響的核心單位的小操作。如果您更改核心的ID、时间、笔记和字母,则将解决实际影响的参考和手表。如果您在包中更改核心,则可能会更新产品、Expression 和 DSP 等连接。如果无法处理相关所有者,则将其编辑作为未回应的返回。

将变更前状态、变更后状态、允许的 JSON Pointer、保护范围和所需资产分开管理。将制作建议的处理与反映在实际项目中的处理分开。如果现有歌曲在提议创建后改变,则将被视为旧状态的应用。

这个阶段的本地编辑API不被称为Efficient Exchange的完整实施。如果提议和交易的名称,则将实施该版本的条款,包括工作组合、状态转移、重试和永久性。

<a id="m3liteと変換"></a>
### M3:Lite和转换

Lite 的部署使用标准版本所规定的PPQ、默认值、区域、时间、ID 和忽略规则。根据 lyrics 的存在,我们不会认为歌曲合成,也不会从代码名称中添加任何声音。

缩写作为一个独立的功能实施,并说明无法表达的乐器、音频、制作状态和扩展。只保留了原始文件作为附件,不会报告转换是无损的。MIDI、MusicXML等的实际相互转换,决定对象方向和相应文本,并分开工作。

SDK 和 Converter 都处理了固定Lite 部署、单核心和明确拉普OSTFP 的严格缩短、单核心指定曲材的转换。两方向的固定例子、拒绝报告和重定向到原来的Score也被隔离包装验证。单个转换的功能ID和限制在与 SDK 联系的 Implementation Profile 中列出。通用音乐信息和OSTFP的损失可接受转换是持续的挑战。[火焰及范围](../sdk/API_REFERENCE.md#describe-this-implementation)

<a id="m4交換生成連携"></a>
### M4:交换与生产合作

首先,我们将实施本地资产解决和状态机器。外部服务或AI模型的合同不会成为初步设置的条件。处理数据交换的客户端和产生音频和笔记的发动机是独立的实施。

在 Efficient Exchange 中,13个操作被定义为标准版本,而在Generation Exchange 1.1 中,10个操作被定义为标准版本。未完成所有操作一次,列出已处理的操作和状态路径。即使候选人的接收完成,则不认为主持人招聘过程已完成。

<a id="m5m660の確定と利用先"></a>
### M5、M6:6.0 确认和使用前

修正案应对影响的文件、方案、API 样本、5.4 的含义差异、采购原因、写入版和转换损失。SDK 修复只能解决的问题,不一定需要将其扩展到 6.0 格式变更。

6.0 的正式结构和版本连接确定为止,SDK 的实施对象将显示为 5.4。如果您试图使用 6.0 拖拉机,则使用可与公开 5.4 数据区分的开发识别和明确限制。没有正式6.0的文件作为样本分发。


<a id="m5の移行適合性"></a>
#### M5的转移合适性

每篇文章中留下下列内容。在草案中确认的案件将重新执行到正式版本的候选人计划和分发SDK。

| 案例 | 确认结果 | 草案中的证据 |
|---|---|---|
| 固定 5.4 的OSTFP 转移 | 可以符合分配对象的版本和角色,可恢复保留对象的资产和原件。返回对外的活跃文件的诊断。 | 固定案例03至05和生成案例的转移,黑客和历史验证 |
| 转移后编辑的OSTFP | 在原始恢复之前的ZIP完全一致。5.4 的现状投影反映了编辑,并报告投影中错过的历史。 | 独立的历史阅读上限、原始恢复、现状投影的两SDK考试 |
| 版与角色相矛盾的OSTFP | 如果 Manifest 和 Payout 不符合,则可以拒绝,并与不符合的版本区分。 | 6 角色播放版,历史宣言版,Manifest的不一致性检查 |
| 从现有6.0草案转向候选版 | 保持旧工作,并适用所采用的变更。独立检查恢复和旧版本的投影。 | Core `6.0.0`宣言 `2.0.0` 候选人转换在两SDK中实施。固定例子和有限配置的候选人转移、原始恢复、 5.4 的投影已验证。版本连接和识别器在D6-101中采用 |

项目中的入口。 [分布式Skyma验证程序](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md) 请参见。

<a id="m6任意のostf-tools相互運用"></a>
### M6:任何OSTF Tools相互操作

先在模拟后端对照单个乐器或效果器公开参数的共通请求，再接入 VST3、CLAP 和 macOS AU。 [参考测试](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

[跨格式插件操作提案](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)记录当前适配范围、各格式的条件、AI 操作接口和最小实现的验证条件。

[OSTF Tools 编辑档案](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)以共同的接收标准为基础。SDK 将从选择到确认、Undo 重新阅读连接的参考程序安排,并通过两个独立主机验证相同工具。

DAW 和 OSTF Tools 的开发资料,请参见相同存储库的 SDK 样品兼容测试。 [AI开发工具开发指南](AI_DEVELOPMENT_GUIDE.ja.md) 从用途分开引导,一旦配送SDK集合,则将添加在该版本中执行的获取、安装、运行样本的图像与程序。

OSTF SDK 是 DAW、插件、AI 合作和 Web 应用中共享的音乐制作SDK。优先事项由标准的需要和可重复使用的音乐操作的需求决定。现有实施将被视为使用案例的基础。整個標準的閱讀、維持、檢查、轉移、AI協調、分散會議、音訊和歌唱資料的發展也將同時進行。

| 目前的功能 | 作为一个共同的API。 | 产品及使用前处理范围 |
|---|---|---|
| 编辑代码和规模 | Harmony 背景获取、Scale 提议的测试、范围添加和保存 | 尺寸选择算法,听力,编辑设置 |
| 速度编辑 | 对象笔记的解决、原值、修改、 velocity 编辑和保存 | 碳生成、UI、预定和产品计算的默认值 |
| 注意分割 | 分区间检查、稳定ID分配、参考更新、保存 | 发音分布模式生成,预览,产品设置 |
| OSTF 工具 | 能力交谈、编辑操作和对象、提案和交易的界限 | VST3等适配器、单个产品设置恢复和任何集成测试 |

产品独特的API、适配器和接收程序在每个产品的存储库中进行管理。SDK 的公开API、使用条款、分配验证和初始发布条款不依赖产品。API 的采用和优先级是基于标准合同和共同的相互操作要求。特定产品的实施顺序或内部规格不包括在采购条件中。新API定义共享操作和兼容条件,并通过独立输入和主机进行验证。如果采用使用前的要求,则记录了共同的 I/O 和其他可重复使用前的适用条件。SDK的响应表列出了确认实施和验证的普及操作、版本和环境。产品名称冠冕的API、产品单位的兼容表或发布条件不设置。

新操作优先于在通用提议转移上添加版本操作ID和付款合同的方式。保持现有发现的IID和每个提议的IID,新的共同路径与独立主机和多个不同的操作相结合,然后逐步转移使用地点。[OSTF Tools 的扩展政策](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)


1. [OSTF Tools 测试规格](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) 在能力交谈,编辑和播放的路径,定义兼容性,并验证非依赖产品的参考代码。
2. 具体化符合 VST3 试用 IID 的 ABI 和 C++ 标题,并通过与最小主机相同的试用 VST3 验证发现。
3. 将音层添加和选择笔记的速度变化提议连接到编辑交易,并验证确认、Undo、竞争、项目分离。在 Production Session 中可以表达的连锁范围。
4. 使用独立主机和公共合同的工具来验证编辑结果的保存、重新阅读和OSTFP的工具配置恢复。

<a id="4-言語の優先順位"></a>
## 4、语言优先

初步工作是针对TypeScript/JavaScript和Python。一旦在一个语言中实现功能,将相同可观察的含义转移到另一个语言,使共享案例可用。不需要先进行大规模抽象化,以统一所有语言的内部结构。

C++ 和 Rust 逐步根据共同合同需求和 I/O 实时音频处理的界限进行调整。

<a id="5-検証と記録"></a>
## 5、检查和记录

在这个启动器的准备中,我们没有进行SDK的构建、测试、图表验证、音频处理和AI处理。创建的样品和预期值不是实验结果。

在未来的Codex工作中,您将遵循该会议的用户指示。如果执行被允许,我们将确认与变更相关的下载、维护、转换和状态转移的具体风险。如果有指示不进行验证,请继续执行、编写文件、记录。 `not-run` 我会留下来。不采用需要重复批准验证的操作,或者将未执行转换为成功的操作。

推荐案例包括保存未知数据、重复JSON密钥、输入泡沫的外部变更、序列化的JSON、重新压缩相同内容的ZIP、资产缺陷、更新后旧建议、保护的字体和笔记、在路上失败的保存、兼容范围之外的转换。没有必要增加测试,只检查一个相关名单存在。

<a id="sdkの確認用コマンド"></a>
### SDK的确认命令

固定 5.4 的 SDK 合同 17 操作,每个操作都有限制输入、输出和执行条件的实施。图书馆记录了每个操作的验证范围和剩余工作。[SDK 合同](SDK_COVERAGE_PLAN.md)・[机械可读的反应范围](../../../../sdk/SCOPE.json)

在里约热内卢的路线上,我们将进行下列操作。使用的编辑器和Python版本,隔离安装的审查程序[SDK的程序](../sdk/README.md)请参见。

```text
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
npm --prefix sdk/typescript test
python -m unittest discover -s sdk/python/tests -p "test_*.py"
```

TypeScript 测试实际上使用已构建的输出。记录依赖安装时产生的锁文件,并在运行之前不提供无缝依赖黑客或合格结果。如果 SDK 范围扩大,则将添加相应的案例。

<a id="6-各作業の終了時"></a>
## 6、工作结束时

记录已改变、已使用的标准、可实施范围、未符合范围、已执行的确认、未执行的确认、下列最小任务。将编写代码和在目标环境中进行的操作分别报告。常规的局部执行判断继续工作,仅以例子和选项为基础处理不相互意义的重大规格判断。

<a id="7-参照元"></a>
## 7、参见

该计划将作为实施目标,在同包标准版部署后使用下列文件。

- [OSTF 5.4 SDK 合同](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [OSTF 5.4 实施资料](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [OSTF 5.4 包和移民](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [OSTF 5.4 示例指南](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md)

如果在参照先部署之前没有打开链接,请进行M0扩展。该计划不会改变 5.4 的规则。
