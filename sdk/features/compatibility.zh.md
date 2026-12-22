# SDK 兼容性表

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← SDK 功能目录与支持情况](README.zh.md) · 本文使用机器辅助编写。

<a id="capabilities"></a>
## 各功能的成熟度

- 稳定范围指有兼容性保证的契约。有限支持指已实现但有使用条件的扩展功能。
- 预览版的接口可能变化。候选版是供评估的待发布软件包。实验阶段指原型。参考示例仅涵盖示例中的用法。
- 暂不支持表示没有符合条件的实现。范围之外表示明确排除的功能。表中的“—”表示暂无验证记录。

| 功能 | 成熟度 | 适用范围与限制 |
|---|---|---|
| [乐曲与工程读写](../SCOPE.json) | 稳定范围 | TypeScript 和 Python。稳定承诺仅覆盖 SDK 1.0 规定的九项契约。 |
| [OSTFP 原生读取（Package C）](../FEATURES.tsv) | 稳定范围 | ABI 1 支持验证原始文件、核对外部素材和读取经验证的乐曲概要。完整工程操作使用各自的契约。 |
| [OSTFP C++ 与 Rust 读取](../cpp/README.md#ostfp-stable-reading) | 稳定范围 | 稳定范围覆盖有界的工程包验证和乐曲读取，C++ 与 Rust 各有源码兼容契约。 |
| [OSTF Lite](../reference/README.zh.md#lite-stable-scope) | 稳定范围 | TypeScript、JavaScript 和 Python 支持 Lite 1.0 转为 Core，以及约定范围内的 Core／OSTFP 转为 Lite。保存前可查看省略报告。 |
| [MusicXML 交换](notation.zh.md#xml-status) | 有限支持 | 支持现有乐曲的初始速度和反复，未确认完整乐谱往返。 |
| [乐谱布局](../score-layout/FEATURES.tsv) | 预览版 | 提供单谱表和小节坐标，不保证整谱排版。 |
| [多小节休止符](../multi-rests/FEATURES.tsv) | 预览版 | 显示和编辑多小节休止符。按演奏位置展开小节仅支持一个分谱及固定演奏顺序。 |
| [乐句编辑](notation.zh.md#delete) | 参考示例 | 用于选定声部的 Python 示例，发布示例 ZIP 不扩大 SDK 稳定承诺。 |
| [乐谱识别](notation.zh.md#recognition) | 实验阶段 | 从 PDF、PNG 生成候选乐曲，未验证扫描仪及 DAW。 [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |
| [编曲生成](score.zh.md#arrangement) | 实验阶段 | 已在参考宿主验证候选比较与撤销，未验证外部 AI 或 DAW。 |
| [Portable DSP 效果](effects.zh.md#dsp-status) | 预览版 | 查询已安装库。立体声 C ABI 示例支持分声道包拆分及停止后使用保留的音频和事件恢复状态。 |
| [Keys 键盘音源](effects.zh.md#keys) | 稳定范围 | Windows (x64) 的 C ABI 1、分块渲染和 KeysState 1 恢复。不保证实时期限。 |
| [离线音高处理](../portable-dsp/FEATURES.tsv) | 预览版 | 仅指 C ABI 单声道 PCM16 渲染，试听与编辑原型另计。 |
| [音频编辑](pitch.zh.md#audio-editing) | 实验阶段 | 选区与边界检查处于原型阶段，时间变形渲染尚在规划中。 |
| [内置歌声合成](singing.zh.md#ipa) | 预览版 | 使用部分 IPA 音素及固定速度生成最长 60 秒的 WAV。 |
| [外部歌声引擎](singing.zh.md#singing) | 实验阶段 | 离线参考流程，合成需要 CPython，未验证实时运行。 |
| [歌声 MIDI 交换](singing.zh.md#midi) | 参考示例 | 单音声部的 Python SMF 1 示例，不含音标及音色。 |
| [谐波与打击成分分离](analysis.zh.md#separation) | 预览版 | HPSS 离线估计两种成分，不能据此识别乐器。 |
| [音高引导提取](analysis.zh.md#attacks) | 预览版 | pitch-comb 需要音符区间和频率，可能保留其他声音的重叠谐波。 |
| [起音分析](analysis.zh.md#analysis) | 实验阶段 | 离线分析单声道起音时间，可筛选新增候选，不自动编辑。 [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [按乐器分轨](../source-separation/README.md) | 暂不支持 | instrument-stems 暂无合格方法。 |
| [OSTF Tools 功能协商](../typescript/FEATURES.tsv) | 稳定范围 | TypeScript/JS 保证选择最高共同版本、按目标和必需能力筛选操作、保留顺序及无结果时返回 null。宿主执行另行约定。 [API](../typescript/README.md#tools-negotiation) |
| [插件宿主集成](hosts.zh.md#mac-playback) | 实验阶段 | 仅在指定格式与平台的参考宿主验证，详见宿主表。 |
| [AAX 适配器](../../docs/DEVELOPMENT_PLAN.ja.md) | 范围之外 | 不在 Tools 适配范围内，仍可记录已保存的设备格式名。 |

<a id="dsp"></a>
## DSP 与效果目录

分块表示按块处理连续音频，实时期限需在目标宿主验证。文件表示离线示例。声道数仅指所列路径。M 为单声道，S 为立体声，N 为配置的声道数。

| 处理器 | 声道 | 路径 | 效果及限制 |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.zh.md#portable_dsp_c_process_gain) | Float32 × N | 分块 | 原地缩放或失真，固定增益不会自动削波。 |
| [Gain ramp / Delay](../abi/README.zh.md#portable_dsp_c_delay_create) | N | 分块 | 平滑音量或固定帧延迟，跨块保持历史。 |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#zh) | S | 文件 | 让回声在左右声道交替，调节混合比例与反馈。 [状态](effects.zh.md#delay) |
| [LPF / Biquad / FIR](../abi/README.zh.md#portable_dsp_c_biquad_create) | N | 分块 | 调整音色，预先准备搁架、陷波或带通等系数。 |
| [Compressor](../abi/README.zh.md#portable_dsp_c_compressor_process_sidechain) | N + M/S | 分块 | 各声道联动，可用外部底鼓信号压低贝斯。 |
| [Limiter](../abi/README.zh.md#portable_dsp_c_sample_peak_limiter_drain) | N | 分块 | 限制采样峰值，前瞻时补偿延迟并取出尾部。 |
| [Sine](../abi/README.zh.md#portable_dsp_c_sine_voice_pool_render) | N | 分块 | 合成单音或和弦，受预设复音数限制。 |
| [Pitch](../abi/README.zh.md#portable_dsp_c_pitch_render) | M | 文件 | PCM16，16–48 kHz，最长 2 秒。需提供有声区间和测量值。 |
| [Room / Hall / Plate / Reverse](../abi/README.zh.md#portable_dsp_c_reverb_inspect) | M/S → S | 文件 | 生成 48 kHz 混响，先查询尾长，压低湿声时需要控制信号。 |
| [Overdrive / Fuzz](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | M/S | 文件 | 在 16–96 kHz PCM16/24 上比较失真。 |
| [Dynamic EQ](../portable-dsp/README.md#dynamic-eq-for-one-band) · [3-band](../portable-dsp/README.md#three-band-compressor) | M/S | 文件 | 控制单频段均衡或三频段压缩，后者分频点至少相隔 200 Hz。 |
| [Chorus](../portable-dsp/README.md#stereo-chorus) · [Flanger](../portable-dsp/README.md#stereo-flanger) · [Phaser](../portable-dsp/README.md#stereo-phaser) | S | 文件 | 比较立体声调制，另行检查单声道兼容性。 |
| [Imager](../portable-dsp/README.md#stereo-imager) · [Ducker](../portable-dsp/README.md#sidechain-ducker) | S / M,S | 文件 | 调整声场宽度或压低伴奏。后者要求输入等长、采样率一致且对齐。 |

<a id="formats"></a>
## 格式兼容性

读写针对数据本身，导入导出针对不同工作流程之间的交换。仅覆盖所列路径。

| 格式 | 读取 | 写入 | 导入 | 导出 | 转换与限制 |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | 乐曲 | 限定编辑 | Lite | Lite | 缩减为 Lite 前检查展开后能否还原内容。 |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | 乐曲与素材 | OSTFP | 使用 SDK 保存。C 预检仅报告可用性。 |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | 和弦、旋律与段落。从 Core 缩减时核对省略项。 |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core 事件 / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#zh) | [.mid¹](../../examples/sdk/singing/import-smf.md#zh) | ¹ Python 歌声示例。每声部单音，分别保留起音和离键力度，双向支持速度及拍号变化。 共享通道需显式启用。不同声部的同音高音符若重叠或首尾处于同一 Tick，则拒绝共享导出。 不含发音及音色。 尚未实现 SVP、VSQ/VSQX、VPR 和 UST/USTX 的直接导入导出。 单独使用 MIDI 时每声部一个片段。配合导出报告可恢复互不重叠的片段。 [状态](singing.zh.md#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | 速度与反复 | — | Core / OSTFP | — | 预览后生成反复候选。未验证完整乐谱往返。 |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | 离线效果示例。按效果检查采样率和声道限制。 |

<a id="hosts"></a>
## 宿主与插件兼容性

仅列参考测试。状态恢复不能证明可浏览预设、跨格式交换预设或兼容任意第三方插件。

| 格式 | 检测 | 加载 | 读取参数 | 修改 | 预设与状态 | 多实例 |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 同产品两个实例 |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 与 VST3 并用 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 同一产品两个实例，也与 CLAP 并用 |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 与 VST3 或 AUv3 并用 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 与 CLAP 并用 |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ 参考测试，× 不在 Tools 范围内。保存的 aax 仅描述设备格式。[范围](../../docs/DEVELOPMENT_PLAN.ja.md) · [原生测试](../../docs/SDK_COVERAGE_PLAN.md) · [宿主步骤](../../docs/SDK_ADOPTION.md)

[macOS · Core Audio](hosts.zh.md#mac-playback)

<a id="engines"></a>
## 引擎与外部依赖

| 路径 | 运行位置 | 外部要求 | 模型 |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | 内置合成示例 | 无需 |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | 合成需要 CPython。已确认的声部可用 C++17 独立播放。 | 取决于引擎 |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | 独立 CPU 库。引导模式需要音符区间及频率。 [状态](analysis.zh.md#attacks) | 无需 |
| [Portable DSP](../portable-dsp/README.md) | C++17 | 单独构建，C 调用方需启用 C ABI。 | 无需 |
| [Tools](../../examples/sdk/tool-session/README.md) | 宿主与适配器 | 需要兼容模块、宿主授权及协商操作。 | 取决于插件 |

<a id="integration"></a>
## 集成与验证

[Studio 各操作集成情况](../../docs/STUDIO_INTEGRATION.zh.md) · Studio 栏链接到公开 main 与本地开发版的源码调查。参考宿主测试仅说明受测连接。

| 任务 | 单独测试 | C ABI | 外部应用或参考宿主 | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [已接入](../../docs/STUDIO_INTEGRATION.zh.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | 对照外部制谱软件导出的 MIDI 播放顺序 | [自有及开发版 SDK](../../docs/STUDIO_INTEGRATION.zh.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [开发版离线接入](../../docs/STUDIO_INTEGRATION.zh.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [状态](pitch.zh.md#pitch) | [自有](../../docs/STUDIO_INTEGRATION.zh.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[状态](analysis.zh.md#separation) | [未确认](../../docs/STUDIO_INTEGRATION.zh.md#separation) |
| 歌声 | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [自有](../../docs/STUDIO_INTEGRATION.zh.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3 接入](../../docs/STUDIO_INTEGRATION.zh.md#tools) |
