# SDK 兼容性表

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← SDK 功能目录与支持情况](README.zh.md) · 本文使用机器辅助编写。

<a id="capabilities"></a>
**[各功能的成熟度](maturity.zh.md) · [各目标集成情况](maturity.zh.md#integration)**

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
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core 事件 / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#zh) | [.mid¹](../../examples/sdk/singing/import-smf.md#zh) | ¹ Python 歌声示例。每声部单音，分别保留起音和离键力度，双向支持速度、拍号变化及运行状态（running status）。 共享通道需显式启用。不同声部的同音高音符若重叠或首尾处于同一 Tick，则拒绝共享导出。 不含发音及音色。 单独使用 MIDI 时每声部一个片段。配合导出报告可恢复互不重叠的片段。 [状态](singing.zh.md#midi) |
| [SVP · Synthesizer V](conversion.zh.md#svp) | 音符与歌词 | 音符与歌词 | → Core | Core → SVP | 开发版 Python CLI 和 LibreSVIP 2.9.3。核对三轨 24 音的音高、起止时间和歌词，验证四种格式间 12 个方向的直转。 |
| [VSQ / UST · 旧格式](../../examples/sdk/vocal-cli.md#guide.zh) | VSQ / UST | VSQ / UST | → Core | Core → VSQ / UST | 开发版 Python CLI，Shift_JIS 假名。VSQ 三轨 24 音，UST 单轨 8 音。单声部验证六种格式间全部 30 个方向。 |
| [VSQX · VOCALOID](conversion.zh.md#vsqx) | 音符与歌词 | 音符与歌词 | → Core | Core → VSQX | 开发版 Python CLI 和 LibreSVIP 2.9.3。核对三轨 24 音的音高、起止时间和歌词，验证四种格式间 12 个方向的直转。输出语言编号 0。 |
| [VPR · VOCALOID](conversion.zh.md#vpr) | 音符与歌词 | 音符与歌词 | → Core | Core → VPR | 开发版 Python CLI 和 LibreSVIP 2.9.3。核对三轨 24 音的音高、起止时间和歌词，验证四种格式间 12 个方向的直转。补全空轨名。 |
| [USTX · OpenUtau](conversion.zh.md#ustx) | 音符与歌词 | 音符与歌词 | → Core | Core → USTX | 开发版 Python CLI 和 LibreSVIP 2.9.3。核对三轨 24 音的音高、起止时间和歌词，验证四种格式间 12 个方向的直转。 |
| [DAWproject 1.0](conversion.zh.md#dawproject) | 音符与力度 | 音符与力度 | → Core | Core → DAWproject | Python CLI 预览。固定速度、4/4 拍、每轨一个全长片段、通道 0。不转移音频、设备和自动化。 |
| [MusicXML 4.0 · 部分导入](conversion.zh.md#musicxml-import) | .musicxml | — | Core / OSTFP | — | 稳定保证 · 从未压缩文件将初始速度导入 Core，或按小节映射将一组有限反复导入 Core 或 OSTFP。 |
| [MusicXML 4.0 · Python CLI](conversion.zh.md#musicxml-io) | .musicxml / .mxl | .musicxml / .mxl | → Core | Core → MusicXML | 预览版 · XML / MXL · Python CLI，1–8 个小节对齐的乐部，每部 1–2 声部。核对音符、延音线、休止符、最多八音的等长和弦和两段歌词。 |
| [乐谱识别 · PDF / PNG → OSTF](conversion.zh.md#recognition) | PDF / PNG | — | → Core | — | 实验阶段 · 仅限经复核的 PDF/PNG 样例。重新读取 Core 候选，核对音符标识、音高、起止时间及批准内容。 |
| [乐谱 PDF 导出 · OSTF → PDF](conversion.zh.md#pdf-export) | Core | PDF | — | Core → PDF | 预览版 · Windows Python CLI，ReportLab 4.4.9。高音谱号单声部，3/4 或 4/4 拍，1 至 64 小节。已验证分页和两个识别样例的重新排版。不支持和弦、连音组。 |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | 离线效果示例。按效果检查采样率和声道限制。 |

<a id="hosts"></a>
## 宿主与插件兼容性

仅列参考测试。状态恢复不能证明可浏览预设、跨格式交换预设或兼容任意第三方插件。

| 格式 | 检测 | 加载 | 读取参数 | 修改 | 预设与状态 | 多实例 |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 同产品两个实例 |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 同一产品两个实例及与 VST3 并用 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 同一产品两个实例，也与 CLAP 并用 |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 同一产品两个实例及与 VST3 或 AUv3 并用 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | 保存与重开 | 与 CLAP 并用 |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ 参考测试，× 不在 Tools 范围内。保存的 aax 仅描述设备格式。[范围](../../docs/DEVELOPMENT_PLAN.ja.md) · [原生测试](../../docs/SDK_COVERAGE_PLAN.md) · [宿主步骤](../../docs/SDK_ADOPTION.md)

[macOS · Core Audio](hosts.zh.md#mac-playback)

<a id="engines"></a>
## 引擎与外部依赖

| 路径 | 运行位置 | 外部要求 | 模型 |
|---|---|---|---|
| [ipa-formants/1](singing.zh.md#voice-binding) | Node.js + CPython | 宿主提供歌手与声库 ID、版本和声库哈希，使用 CPython 合成。 | 合成共振峰数据 |
| [ipa-voice-transfer/1](singing.zh.md#voice-archive) | Node.js + TypeScript SDK | 验证包与配唱。stored 无需 Python 即可回放 WAV，auto 逐声部切换，fresh 必须重合成。 | 仅重新合成需要声库 |
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | 内置合成示例 | 无需 |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | 合成需要 CPython。已确认的声部可用 C++17 独立播放。 | 取决于引擎 |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | 独立 CPU 库。引导模式需要音符区间及频率。 [状态](analysis.zh.md#attacks) | 无需 |
| [Portable DSP](../portable-dsp/README.md) | C++17 | 单独构建，C 调用方需启用 C ABI。 | 无需 |
| [Tools](../../examples/sdk/tool-session/README.md) | 宿主与适配器 | 需要兼容模块、宿主授权及协商操作。 | 取决于插件 |

<a id="integration"></a>
## 集成与验证

[Studio 各操作集成情况](../../docs/STUDIO_INTEGRATION.zh.md) · Studio 栏链接到公开 main 与本地开发版的源码调查。参考宿主测试仅说明受测连接。

Studio 列按 **公开 main / 开发版 A** 显示指定路径。● SDK 接入 · ◆ Studio 自有 · ? 未确认。A 与 B 是不同的开发分支。

[文件转换 · SVP / VSQX / USTX / VPR / DAWproject / PDF](../../docs/STUDIO_INTEGRATION.zh.md#studio-files) · [B · SDK 歌声合成与音高校正](../../docs/STUDIO_INTEGRATION.zh.md#studio-voice)

[B · 时间线与项目副本](../../docs/STUDIO_INTEGRATION.zh.md#studio-b) · 区间与帧查询、素材核对、Comp 选择、移动和裁剪

| 任务 | 单独测试 | C ABI | 外部应用或参考宿主 | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [● / ●](../../docs/STUDIO_INTEGRATION.zh.md#ostfp) 打开 |
| [MusicXML](conversion.zh.md#musicxml-io) | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | 对照外部制谱软件导出的 MIDI 播放顺序 | [? / ●](../../docs/STUDIO_INTEGRATION.zh.md#musicxml) 速度与反复 |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | ? / ? Keys |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [? / ●](../../docs/STUDIO_INTEGRATION.zh.md#dsp) 离线 WAV |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [状态](pitch.zh.md#pitch) | [◆ / ◆](../../docs/STUDIO_INTEGRATION.zh.md#pitch) 移调 · [B ●](../../docs/STUDIO_INTEGRATION.zh.md#studio-voice) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[状态](analysis.zh.md#separation) | [? / ?](../../docs/STUDIO_INTEGRATION.zh.md#separation) HPSS / pitch-comb |
| 歌声 | [Python](../../examples/sdk/singing/README.md) | — | [Node → C#](singing.zh.md#stem-session) · [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [◆ / ◆](../../docs/STUDIO_INTEGRATION.zh.md#singing) Singer · [B ●](../../docs/STUDIO_INTEGRATION.zh.md#studio-voice) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [● / ●](../../docs/STUDIO_INTEGRATION.zh.md#tools) VST3 |
