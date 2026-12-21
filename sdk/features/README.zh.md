# SDK 功能目录与支持情况

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[API](../reference/README.zh.md) · [C ABI](../abi/README.zh.md) · [SDK](../README.md)

在第 1 节按任务选择功能，点击**开发情况**栏的链接查看版本、验证结果和限制。部分示例需单独构建。本文使用机器辅助编写。

1. [功能目录](#features)
2. [开发与验证情况](#capabilities) · [验证记录](#development)
3. [DSP 与效果目录](#dsp)
4. [格式兼容性](#formats)
5. [宿主与插件兼容性](#hosts)
6. [引擎与外部依赖](#engines)
7. [集成与验证](#integration)

<a id="features"></a>
## 1. 功能目录

<!-- Keep usage here. Update versions, platforms, test results, limitations and evidence under #development. -->

| 功能 | 功能说明 | 使用方法 | 开发情况 |
|---|---|---|---|
| 分阶段编曲 | 在 JavaScript 中比较 Python 选出的两个方案，一次应用并撤销。 重复并变化动机，加入贝斯和鼓。 可指定休止、弱拍起音和时长。 | [Tools v1](../../examples/sdk/scoped-generation/README.md#staged-review) · [SQLite](../../examples/sdk/scoped-generation/README.md#saved-rounds) · [Motif](../../examples/sdk/scoped-generation/README.md#motif) · [Timing](../../examples/sdk/scoped-generation/README.md#timed-parts) | [状态](#arrangement) |
| MIDI / OSTF | 按 tick 范围查看音符及 MIDI 事件，并保留工程原始字节。 | [MIDI](../../docs/guides/zh/score.md#midi-messages) · [OSTFP](../cpp/include/ostf/package_c.h) | [OSTF](#core-status) · [MIDI](#midi) |
| 乐谱编辑与 MusicXML | 检查乐谱布局，预览起始速度或反复记号后生成候选修改。 | [Layout](../score-layout/README.md) · [MusicXML](../../examples/sdk/musicxml-playback/README.md) | [状态](#xml-status) |
| 乐谱识别 | 从 PDF 或 PNG 乐谱提取候选 Core 乐曲。 | [乐谱识别](../../examples/sdk/score-recognition/README.md#printed-spacing) | [状态](#recognition) |
| 删除乐句 | 删除一个声部的和弦与后续音符，保持后续小节和其他声部的位置。可将空小节合并为多小节休止符。 | [stage_phrase_delete](../multi-rests/README.md#delete-phrase) | [状态](#delete) |
| 伸缩乐句 | 固定选区起点，按相同比例调整音长与间隔。若出现非整数 Tick，则取消操作。 | [stage_phrase_stretch](../multi-rests/README.md#stretch-phrase) | [状态](#stretch) |
| 乐句移调 | 以半音为单位移动单个声部的和弦和后续音符，保留延音线、力度记号、其他声部和调号。 | [stage_phrase_transpose](../multi-rests/README.md#transpose-phrase) | [状态](#transpose) |
| 量化音符起点 | 将选定声部的起点对齐网格，保留音长与 ID。 | [stage_phrase_quantize](../multi-rests/README.md#phrase-quantize) | [已发布预览 0.19.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.19.0-rc.1) · [0.19.0-rc.1](../../docs/releases/receipts/multi-rests-v0.19.0-rc.1.json) Windows x64 · 候选 ZIP 已验证 · 仅限受支持的 Core 单声部 · 未验证外部 DAW 和音频。 |
| 量化强度 | 将选定声部的起点向网格移动一部分，保留演奏的时序变化。 | [strength_percent](../multi-rests/README.md#phrase-quantize-strength) | 已验证参考示例 · Windows x64 · 独立 Core。未验证 DAW 和音频。 · [候选 ZIP 已验证](../../docs/releases/receipts/multi-rests-v0.21.0-rc.1.json) |
| 检查反复演奏位置 | 按声部查看选中音符在演奏顺序中的位置，保留原音符 ID 和访问 ID。 0.18.0-rc.1 · 候选版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [inspect_phrase_visits](../multi-rests/README.md#phrase-visits) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.18.0-rc.1.json) |
| 定位正在演奏的音符 | 按播放位置查找指定声部的音符所在的小节、谱表和延音线连接的当前音符。 [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · 公开预览版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [inspect_playhead](../multi-rests/README.md#playhead) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.20.0-rc.1.json) |
| 跟踪多小节休止符 | 根据演奏 Tick 确定当前位于已保存的多小节休止符中的第几小节。 0.22.0-rc.1 · 候选版。仅限一个分谱及固定演奏顺序。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14) | [inspect_rest_playhead](../multi-rests/README.md#rest-playhead) · [check.py](../multi-rests/check.py) |
| Keys DSP | 根据保存的音源状态和 MIDI 重建音频，比较播放延迟处的声音。 | [C++17](../../examples/sdk/keys-recovery/README.md#cpu-batch) | [状态](#keys) |
| Portable DSP | 调整录音的音量、音色或添加混响。 | [DSP](#dsp) · [WASAPI](../../examples/sdk/effects-host/README.md) | [DSP](#dsp-status) · [Delay](#delay) |
| 歌声合成 | 用 WAV 试听已对齐的音节，或将各声部交给外部进程。 | [WAV / MIDI](../../examples/sdk/singing/README.md) · [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) | [IPA](#ipa) · [Host](#singing) |
| 音高编辑 | 根据单声部测量值用音分曲线调整音高，保持帧数。 | [offline-pitch-v1](../abi/README.zh.md#portable_dsp_c_pitch_render) | [状态](#pitch) |
| 音轨分离与分析 | 分离打击与持续成分、按音高提取声音或估计起音时间。 | [HPSS](../source-separation/README.md) · [audio-analysis](../../examples/sdk/audio-analysis/README.md) | [HPSS](#separation) · [分析](#analysis) |
| OSTF Tools | 发现工具、协商版本，由宿主确认或撤销编辑。 | [Tools](../../examples/sdk/tool-session/README.md) · [Undo](../../examples/sdk/tools-editing/README.md) | [Tools](#tools-status) · [宿主](#hosts) |

<a id="capabilities"></a>
## 2. 开发与验证情况

### 各操作的成熟度

已实现仅指所列操作。Preview 接口可能变化，Experimental 为实验示例。未支持指该路径不可用。表中“—”表示本次未找到相应证据。

| 操作 | 成熟度 | 适用范围 |
|---|---|---|
| <a id="core-status"></a>[Core / OSTFP / Lite](../reference/README.zh.md) | 已实现 | 读取、限定范围编辑及受支持的转换，采用前检查损失。 |
| [乐谱识别](../../examples/sdk/score-recognition/README.md#printed-spacing) | Experimental | [状态](#recognition) |
| <a id="xml-status"></a>MusicXML | 已实现 | 为现有乐曲准备起始速度及反复信息。 |
| <a id="dsp-status"></a>Portable DSP / HPSS / pitch-comb | Preview | 按已安装库查询 C ABI 和功能 ID。 |
| <a id="ipa"></a>WAV / IPA | Preview | 内置歌声合成限固定速度、部分音素及最长 60 秒。 |
| singing-host/1 | Experimental | Node.js 验证 singing-transfer/2 并可逐声部重新合成。C++17 无需解释器即可播放已确认的声部。合成另需 CPython。 [状态](#singing)  [逐声部重新合成或播放已存音频](../../examples/sdk/offline-singing/hybrid-duet.md#zh) · Windows x64 C++17 + CPython 3.12.14 · 13/13 · offline · continuous/1  [其他引擎离线试听](../../examples/sdk/offline-singing/audition-duet.md#zh) · Windows x64 · Node 24.19.0 · harmonic-mixed/1 |
| <a id="tools-status"></a>[OSTF Tools](../../examples/sdk/tool-session/README.md) / [audio-analysis](../../examples/sdk/audio-analysis/README.md) | Experimental | 可选宿主协议和离线分析示例的要求不同。 [audio-analysis](#analysis) |
| instrument-stems / AAX | 未支持 | 尚无合格的按乐器分轨方法。AAX 不在 Tools 适配范围内。 |

<a id="development"></a>
<!-- 2026-12-21. Keep each result with its tested version, OS, host, limits and evidence. -->
### 各功能的开发与验证记录

结果仅适用于所列版本、环境和示例。

#### 编曲与乐谱编辑

| 功能 | 版本、验证范围与限制 | 依据 |
|---|---|---|
| <a id="arrangement"></a>分阶段编曲 | 在 Windows 内存参考宿主上验证了新和弦、沿用和弦、结构变更及桥段重生成四例。未测试真实 DAW 或在线 AI。 八项 SQLite 测试覆盖跨进程重启的三级撤销与重做，以及分支后旧候选的保留。 SDK 1.1.27 · CPython 3.12.14 · Node.js 24.19.0 四小节示例进入桥段时的跳进从8个半音变为5个半音。未进行听感评测。 v2 四小节示例的起音数从 50 变为 43。未测试真实 DAW。 | [test_staged_review.py](../../examples/sdk/scoped-generation/test_staged_review.py) · [test_saved_session.py](../../examples/sdk/scoped-generation/test_saved_session.py) · [test_patterns.py](../../examples/sdk/scoped-generation/test_patterns.py) · [test_rhythm_demo.py](../../examples/sdk/scoped-generation/test_rhythm_demo.py) |
| <a id="delete"></a>删除乐句 | 0.15.0-rc.1 · 候选版。仅限单个分谱。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.15.0-rc.1.json) |
| <a id="stretch"></a>伸缩乐句 | 0.16.0-rc.1 · 候选版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.16.0-rc.1.json) |
| <a id="transpose"></a>乐句移调 | [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · 公开预览版。仅限一个分谱内的一个声部。未测试 DAW 或制谱渲染。 (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.17.0-rc.1.json) |
| <a id="recognition"></a>乐谱识别 | Windows Python CLI 验证了示例 PDF 和模拟 PNG 的上下符干与两种间距。16 个 Core 候选与基准一致，拦截 32 个异常样例。未测试实体扫描仪或 DAW。 | [乐谱识别](../../examples/sdk/score-recognition/README.md#printed-spacing) |

#### 音源与效果

| 功能 | 版本、验证范围与限制 | 依据 |
|---|---|---|
| <a id="keys"></a>Keys DSP · 0.26.0-rc.1 | Windows 11 x64，48 kHz，480 帧。常规恢复最多 8192 帧，停止播放后最多 32768 帧，失败时保留原始状态。24 次静音 WASAPI 填充源帧均一致。恢复有 8 次超过 10 毫秒。未验证实际出声和 DAW 兼容性。 | [--long-gap](../../examples/sdk/keys-recovery/README.md#long-gap) · [WASAPI](../../examples/sdk/keys-recovery/README.md#refill-pairs) · [Start](../../examples/sdk/keys-recovery/README.md#restart-stages) · [CPU](../../examples/sdk/keys-recovery/README.md#cpu-batch) |
| <a id="delay"></a>Ping Pong Delay | rc.5 · Windows x64 立体声示例。44.1/48 kHz 离线验证 Dry/Wet 变化期间的反馈。未验证 DAW 时限。 | [ping-mix.csv](../../examples/sdk/effects-host/ping-mix.csv) |
| <a id="feedback"></a>Feedback | 固定 50% 混合，核对 36 个反馈变化位置与后续回声。无限幅器。 | [ping-returns.csv](../../examples/sdk/effects-host/ping-returns.csv) |
| <a id="both"></a>Dry/Wet + Feedback | 同时调整 Dry/Wet 与反馈，核对 72 处及后续回声。 | [ping-both.csv](../../examples/sdk/effects-host/ping-both.csv) |
| <a id="seek"></a>播放定位 | 两条渐变曲线同时启用时，停止播放后跳转 36 处，波形和电平表历史与连续播放一致。 rc.5 · Windows x64 · 44.1/48 kHz · 两条固定延迟线采用 64 帧交叉淡化。离线跳转 44 处，波形和电平表历史一致。未验证实际 DAW 的处理时限。 交叉淡化途中改变方向，停止播放后跳转 50 处，波形和电平表历史与连续播放一致。 | [ping-both-seek.csv](../../examples/sdk/effects-host/ping-both-seek.csv) · [ping-time-seek.csv](../../examples/sdk/effects-host/ping-time-seek.csv) · [ping-time-reverse.csv](../../examples/sdk/effects-host/ping-time-reverse.csv) |
| <a id="pitch"></a>Pitch | [C99 边界测试](../../tools/pitch_edge_study.md#edge-native) · Windows x64，Node 24 配合已安装的 C ABI 1 或 C++17，每条路径 12 项一致。仅限 44.1 kHz 单声道的单个有声区间。SDK 外部实验，未验证实际 DAW 或听感。 [试听对比](../../tools/pitch_edge_study.md#edge-listen) · f2 升 200 音分，Edge 159 静音播放，仅 6 项模拟回答。 [编辑位置对比](../../tools/pitch_edge_study.md#offsets) · 52 个重叠区间，C99 重现 156 项，调整 312 个端点中的 14 个。Edge 仅静音播放。 [C99 平滑](../../tools/pitch_edge_study.md#smooth-native) · 156 个 WAV 与 Python 一致，4 端调整，308 端不变。 [Audio Editing](../../tools/audio_editing.md#zh) · Python 预览核对44和12个测量窗，重现12次。变速渲染处于规划阶段。 | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) |

#### 歌声合成与 MIDI

| 功能 | 版本、验证范围与限制 | 依据 |
|---|---|---|
| <a id="singing"></a>singing-host/1 | 仅提供实验源码。 接收端源码包已解压并重新构建。 Windows x64 已核对两个声部、混音和六个区块。未验证真实 DAW 或实时运行。 | [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) |
| <a id="midi"></a>MIDI · SMF 1 | 拆分片段、重排声部及修改歌词后恢复通道 3 和 16，拒绝 7 个不匹配的输入。使用匹配的原始 MIDI 恢复每次点击 24、12、36 个时钟脉冲的设置。按轨道 ID 指定不重复的 1–16 通道。重排后从原始 MIDI 恢复通道 3 和 16。使用导出报告恢复两个不重叠的片段。单独导入 MIDI 时每声部一个片段。Windows Python 3.12.14 测试分别验证了两类事件各 4096 条。未测试 DAW。 | [Windows Python 3.12.14 测试](../../examples/sdk/singing/check_import_smf.py) |

#### 音源分离与分析

| 功能 | 版本、验证范围与限制 | 依据 |
|---|---|---|
| <a id="analysis"></a>audio-analysis | Windows x64、Python 3.12.14，44.1 kHz 单声道离线验证。未验证 DAW，不自动编辑。 [起音前电平](../../examples/sdk/audio-analysis/prelevel.md) · 13 段钢琴录音、26 个片段。 [分乐器起音时间](../../examples/sdk/audio-analysis/instruments.md) · 4 种独奏乐器，8 段录音、16 个片段。 [弦乐起音提前](../../examples/sdk/audio-analysis/strings-advance.md) · 4 段弦乐录音，另选 20 个片段验证提前 10 ms。 onset-string-misses/1 · [同音再发音分析](../../examples/sdk/audio-analysis/string-misses.md) · 20 个弦乐片段中的 24 次同音再发音。 onset-string-ranking/1 · [弱峰筛选](../../examples/sdk/audio-analysis/string-ranking.md) · 每段增加 1、3、5 个候选，比较 4 种排名。 | [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| <a id="attacks"></a>pitch-comb | Windows x64，已安装的 rc.3 和 Python 3.12.14。对一名歌手的四次录音进行[36 项测试](../../tools/separation_attacks.md)。前 40 毫秒的人声有效值下降 2.18–10.33 dB。未测试快速演唱。 [实验滤波器](../../tools/separation_attacks.md#filter)在 36 项测试中有 29 项双向泄漏减少，11 项有效值下降。尚未集成到 SDK。 | [HPSS / pitch-comb](../source-separation/README.md) |
| <a id="separation"></a>HPSS / pitch-comb | [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64 独立 C 宿主加载动态模块，验证共享库和静态库的单声道及立体声 HPSS、pitch-comb、进度与取消。仅限离线处理，未测试实际 DAW 或 VST3。 [公开版验证](../../docs/releases/receipts/source-separation-v2026.12.21-rc.4.json) [separation-host/1](../../examples/sdk/separation-host/README.md#zh) · Windows x64 上使用 rc.4 的 C++17 离线示例。编辑、撤销、重新执行或重新打开后丢弃过期结果。复制整个片段，未测试实际 DAW。 [separation-host/2](../../examples/sdk/separation-host/README.md#blocks) · Windows x64 上的 rc.4 分块示例。8 kHz 下验证单声道 180 秒和立体声 90 秒，各加 37 帧。使用临时文件，仅供离线处理。 [separation-host/3](../../examples/sdk/separation-host/README.md#wav) · Windows x64、Python 3.12.14 和 rc.4。12 项验证中两路 PCM16 WAV 均与整段处理一致，另验证 8 项失败回滚。未验证导入 DAW。 | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) |

#### 宿主播放

| 功能 | 版本、验证范围与限制 | 依据 |
|---|---|---|
| <a id="mac-playback"></a>macOS · VST3 | [Core Audio](../../docs/MAC_PLUGINS.md#core-audio) · 停止后用同一 VST3 音源试听另一区间，双声道 PCM 与新实例完全一致。 在 48 kHz 静音输出下，停止和断开连接均保留了尾音，并取消了下一个音符。 已在 44.1、48 和 96 kHz 下验证 VST3 变速试听和离线提前停止。48 kHz 默认输出静音前的双声道 PCM 完全一致。尚未验证外部 DAW 和扬声器。 | [Mac 参考宿主在 Apple Silicon 和 Rosetta 下验证了增益修改、逆向操作及状态恢复](../../docs/MAC_PLUGINS.md#zh) |

<a id="dsp"></a>
## 3. DSP 与效果目录

分块表示按块处理连续音频，实时期限需在目标宿主验证。文件表示离线示例。声道数仅指所列路径。M 为单声道，S 为立体声，N 为配置的声道数。

| 处理器 | 声道 | 路径 | 效果及限制 |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.zh.md#portable_dsp_c_process_gain) | Float32 × N | 分块 | 原地缩放或失真，固定增益不会自动削波。 |
| [Gain ramp / Delay](../abi/README.zh.md#portable_dsp_c_delay_create) | N | 分块 | 平滑音量或固定帧延迟，跨块保持历史。 |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#zh) | S | 文件 | 让回声在左右声道交替，调节混合比例与反馈。 [状态](#delay) |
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
## 4. 格式兼容性

读写针对数据本身，导入导出针对不同工作流程之间的交换。仅覆盖所列路径。

| 格式 | 读取 | 写入 | 导入 | 导出 | 转换与限制 |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | 乐曲 | 限定编辑 | Lite | Lite | 缩减为 Lite 前检查展开后能否还原内容。 |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | 乐曲与素材 | OSTFP | 使用 SDK 保存。C 预检仅报告可用性。 |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | 和弦、旋律与段落。从 Core 缩减时核对省略项。 |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core 事件 / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#zh) | [.mid¹](../../examples/sdk/singing/import-smf.md#zh) | ¹ Python 歌声示例。每声部单音，双向支持速度及拍号变化。 按轨道 ID 指定不重复的 1–16 通道。 不含发音及音色。 尚未实现 SVP、VSQ/VSQX、VPR 和 UST/USTX 的直接导入导出。 单独使用 MIDI 时每声部一个片段。配合导出报告可恢复互不重叠的片段。 [状态](#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | 速度与反复 | — | Core / OSTFP | — | 预览后生成反复候选。未验证完整乐谱往返。 |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | 离线效果示例。按效果检查采样率和声道限制。 |

<a id="hosts"></a>
## 5. 宿主与插件兼容性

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

[macOS · Core Audio](#mac-playback)

<a id="engines"></a>
## 6. 引擎与外部依赖

| 路径 | 运行位置 | 外部要求 | 模型 |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | 内置合成示例 | 无需 |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | 合成需要 CPython。已确认的声部可用 C++17 独立播放。 | 取决于引擎 |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | 独立 CPU 库。引导模式需要音符区间及频率。 [状态](#attacks) | 无需 |
| [Portable DSP](../portable-dsp/README.md) | C++17 | 单独构建，C 调用方需启用 C ABI。 | 无需 |
| [Tools](../../examples/sdk/tool-session/README.md) | 宿主与适配器 | 需要兼容模块、宿主授权及协商操作。 | 取决于插件 |

<a id="integration"></a>
## 7. 集成与验证

[Studio 各操作集成情况](../../docs/STUDIO_INTEGRATION.zh.md) · Studio 栏链接到公开 main 与本地开发版的源码调查。参考宿主测试仅说明受测连接。

| 任务 | 单独测试 | C ABI | 外部应用或参考宿主 | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [已接入](../../docs/STUDIO_INTEGRATION.zh.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | 对照外部制谱软件导出的 MIDI 播放顺序 | [自有及开发版 SDK](../../docs/STUDIO_INTEGRATION.zh.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [开发版离线接入](../../docs/STUDIO_INTEGRATION.zh.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [状态](#pitch) | [自有](../../docs/STUDIO_INTEGRATION.zh.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[状态](#separation) | [未确认](../../docs/STUDIO_INTEGRATION.zh.md#separation) |
| 歌声 | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [自有](../../docs/STUDIO_INTEGRATION.zh.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3 接入](../../docs/STUDIO_INTEGRATION.zh.md#tools) |
