# OSTF Studio 与 SDK 集成状态及判定标准

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK 兼容表](../sdk/features/compatibility.zh.md#integration)

2026-12-26 · 根据源码和已有测试记录整理的应用报告，不规定 OSTF 合规或发布要求。本文使用机器辅助编写。

## Studio 操作与 SDK 结果

A 和 B 是使用 SDK 1.1.28 的两个本地分支。公开源码为 main。34 项操作只比较 main 与 A。B 与 A 有重叠，单独列出。未计入未提交的修改。

```mermaid
flowchart LR
    I0["main + A · 打开 OSTFP"] --> S0["SDK C++"] --> R0["提取乐谱和 WAV"]
    I1["main + A · VST3 编辑提案"] --> S1["OSTF Tools"] --> R1["核对选择范围"]
    I2["A · MusicXML"] --> S2["SDK Python"] --> R2["将速度和反复写入副本"]
    I3["B · 音频区域"] --> S3["SDK Python"] --> R3["在副本中移动或裁剪"]
    I4["B · Formant Singer"] --> S4["SDK render"] --> R4["VST3 → Master"]
    I5["B · SDK pitch"] --> S5["render_offline_pitch"] --> R5["WAV"]
```

[文件转换](#studio-files) · [B · SDK 歌声合成与音高校正](#studio-voice) · [↓ B · 时间线与项目副本](#studio-b)

## 公开 main 与开发版 A

| Studio | 已接入 SDK | 部分接入 | Studio 自有 | 未确认 |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| A · 本地开发版 | 21 | 1 | 7 | 5 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · 本地开发版 · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)

两列比较相同的 34 个操作。公开源码链接指向 main，本地文件名和行号对应未公开的开发快照，不能据此判断发行版是否包含这些功能。

A 在 OSTFP 2.0 预检中显示速度与拍号。Windows x64 记录包含 16 项 CTest、90.125 BPM 和分组的 5/8 拍。此项不计入 34 项。 · DEV `src/ui/sdk_writer.py:1791` · `HANDOFF.md:3`

## 判定标准

- **已接入 SDK**　该操作使用 SDK 或共用 Tools 协议。
- **部分接入**　仅接入所列步骤，其他步骤需单独核实。
- **Studio 自有**　确认了 Studio 自有实现。功能相似不能证明已调用 SDK。
- **未确认**　缺少该路径的直接证据，不能据此判定不支持。

已有 Windows x64 记录涉及侧链 WAV 渲染及 MusicXML 副本。本次未重新测试应用或硬件。验证运行时需记录应用构建、SDK 版本、系统、输入、操作和实测结果。

[OSTFP](#ostfp) · [MIDI 与乐曲](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [音高编辑](#pitch) · [HPSS / pitch-comb](#separation) · [歌声合成](#singing) · [OSTF Tools](#tools)

<a id="studio-files"></a>
## 文件转换

以下项目不计入 34 项。自行表示 Studio 自有实现，? 表示路径未确认。列出的限制不能证明技术上无法接入。

| 格式 | main | A | B | SDK 接入范围、限制与依据 |
|---|---|---|---|---|
| SVP | 自行导出 | 自行导出 | 自行导出 | 可选主唱、合唱或两者。导入未确认。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MainComponent.cpp#L1587) · [SDK](../sdk/features/conversion.zh.md#svp) |
| VSQX | ? | 自行导出 | ? | A 通过 SynthVExport.cpp 导出。导入未确认。 A · `MainComponent.cpp:1651` · [SDK](../sdk/features/conversion.zh.md#vsqx) |
| USTX | ? | 自行导出 | ? | A 可选主唱或合唱。导入未确认。 A · `MainComponent.cpp:1652` · [SDK](../sdk/features/conversion.zh.md#ustx) |
| VPR | ? | ? | ? | SDK 有转换示例。未找到 Studio 导入导出入口。 [SDK](../sdk/features/conversion.zh.md#vpr) |
| DAWproject | 自行导入导出 | 自行导入导出 | 自行导入导出 | Studio 也处理内嵌 WAV。SDK CLI 核对 1–8 轨音符与力度，音频保留未验证。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.zh.md#dawproject) |
| PDF → MXL | 本地识别 | 本地识别 | 本地识别 | Studio 需要 Audiveris 且只接受一个 MXL。SDK 示例从已审核的识别结果开始。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.zh.md#recognition) |
| → PDF | 自行导出 | 自行导出 | 自行导出 | Studio 导出主旋律谱和分谱。SDK 示例限 A4、高音谱号单声部、3/4 或 4/4、最多 64 小节。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/ScoreView.cpp#L433) · [SDK](../sdk/features/conversion.zh.md#pdf-export) |

SDK 通过 Python 与 LibreSVIP 2.9.3 核对四种格式的音高、时段和歌词。未确认 Studio 调用该 CLI。文件交换与歌声合成是不同的处理。

<a id="studio-voice"></a>
## B · SDK 歌声合成与音高校正

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)

● B 在以下离线步骤接入 SDK。常规 MIDI 歌唱、通用音高分析与 AudioPitchWarp 仍由 Studio 处理。

**Formant Singer VST3 → SDK render → OSTFPCM1 → PreviewTransport → Master**

选择带定时音素的乐谱，每个实例一个声部，音色为 extended 或 compact-wide。显示波形和播放区间，按绝对时间播放。修改音符或速度后需重新合成。

- 合成需要 Python、完整 SDK 工作进程及素材，仅内置 ZIP 不足。 `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94`
- Windows x64、Python 3.12.16 分别合成两个声部，逐字节一致。恢复 VST3 状态并跳转后，44.1/48/96 kHz 主输出左右声道误差不超过 1e-7。未验证硬件输出或实时期限。 `docs/SDK_SINGER.md` · `src/app/Main.cpp:276`

**SDK pitch / Export source note → measure_mono_note → render_offline_pitch → WAV**

右键选择单个持续音，测量音高曲线并按指定偏移量导出新 WAV。不会自动校正整段录音或覆盖原片段。

- 限能连续测得音高的单音 · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34`
- Windows x64 在 16/44.1/48 kHz 下 PCM 完全一致，音高中位数误差在 1e-8 Hz 以内。未验证听感与界面。 `HANDOFF.md` · `tests/sdk_pitch.py`

<a id="ostfp"></a>
## OSTFP

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 打开乐曲或工程，检查版本与概览 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| 提取乐曲原始字节 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| 按清单提取内嵌 WAV | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| 核对所选本地素材，不访问 URI | 未确认 | 已接入 SDK | DEV `README.md:5` |
| 不打开工程即可查看清单被拒原因 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:19` |
| 保存已核验的备用 WAV | 未确认 | 已接入 SDK | DEV `HANDOFF.md:25` |
| 评估设备与预设恢复，未确认实际应用与发声 | 未确认 | 部分接入 | DEV `SDK_REPLACEMENT_AUDIT.md:23` |
| 恢复候选工程检查点 | 未确认 | 已接入 SDK | DEV `README.md:39` |
| 通过文件交换单项资源，不含网络传输 | 未确认 | 已接入 SDK | DEV `README.md:25` |

<a id="score"></a>
## MIDI 与乐曲

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 查看片段、音符和帧位置 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · DEV `README.md:56` |
| 展开 Lite 并检查从 Core 转换的结果 | 未确认 | 已接入 SDK | DEV `README.md:29` |
| 检查 Visit 起点的 MIDI 状态，任意跳转未确认 | 未确认 | 已接入 SDK | DEV `README.md:35` |
| 检查已保存的录音轮次及片段选择 | 未确认 | 已接入 SDK | DEV `README.md:31` |
| 用选定片段生成乐句副本 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:77` |

<a id="musicxml"></a>
## MusicXML

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 用 Studio 的读取器导入乐谱 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L291) · DEV `MusicXmlImport.cpp:291` |
| 将起始速度写入独立 Core 6.0 副本 | 未确认 | 已接入 SDK | DEV `sdk_writer.py:703` |
| 按小节映射在 Core 6.0 或 OSTFP 2.0 副本中设置反复 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:89` |

<a id="dsp"></a>
## Portable DSP

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 用 Python 离线将已保存的串行处理图渲染为 WAV | 未确认 | 已接入 SDK | DEV `sdk_writer.py:361` |
| 用独立检测 WAV 进行离线侧链压缩 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:59` |
| Studio 实时效果与电平表 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| 实时混响，SDK 的 Room 和 Plate 方案使用其他路径 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:25` |
| 通过 Portable DSP C ABI 处理音频块 | 未确认 | 未确认 | 相关资料 · DEV `SDK_REPLACEMENT_AUDIT.md:65` |

<a id="pitch"></a>
## 音高编辑

**main / A** · [→ B · 离线歌声与单音导出](#studio-voice)

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 用 AudioPitchWarp 改变音高，未确认 offline-pitch-v1 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` |
| 使用 Studio 自有音高分析 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` |

<a id="separation"></a>
## HPSS / pitch-comb

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 使用 Studio 的 StemSeparator 分离乐器 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| 用 HPSS 分离谐波与打击成分 | 未确认 | 未确认 | 相关资料 · DEV `SDK_REPLACEMENT_AUDIT.md:28` |
| 用 pitch-comb 按指定音高提取 | 未确认 | 未确认 | 相关资料 · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## 歌声合成

**main / A** · [→ B · 离线歌声与单音导出](#studio-voice)

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 使用 Studio 的 Singer 合成歌声 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| 调用 SDK 的 IPA 示例或外部歌声工作进程 | 未确认 | 未确认 | 相关资料 · DEV `SDK_REPLACEMENT_AUDIT.md:38` |

<a id="tools"></a>
## OSTF Tools

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 发现 VST3 工具并请求编辑提案 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · DEV `README.md:62` |
| 验证选中音符的力度提案 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · DEV `README.md:60` |
| 验证 Note Split 提案并通过 Studio 撤销 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · DEV `README.md:57` |
| 为小节提议添加音阶，替换与删除由 Studio 处理 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · DEV `README.md:63` |
| 通过 CLAP 或 AUv3 接收提案 | 未确认 | 未确认 | 相关资料 · DEV `SdkToolProposals.cpp:23` |

DEV · `third_party/ostf-sdk/README.md` · `docs/SDK_REPLACEMENT_AUDIT.md` · `HANDOFF.md` · `src/ui/sdk_writer.py`

<a id="studio-b"></a>
## B · 时间线与项目副本

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28

每行表示 B 中的 SDK 调用。实时播放、录音和撤销由 Studio 负责。不支持的素材或设备依赖可能阻止生成副本。

| 操作 → 结果 | 调用位置 | SDK / Studio |
|---|---|---|
| 速度与拍号 → 精确 BPM 和拍组 | `sdk_writer.py:277` | `read_core_tempo_meter_map` |
| 查询 Core 5.4／6.0 的源区间或演奏区间。音符、MIDI、歌词和音素查询限 6.0。 | `sdk_writer.py:207` | `read_core_note_window` |
| 播放帧 → 对应反复轮次的精确源 Tick | `sdk_writer.py:123` | `inspect_plan_source_ticks` |
| 区域 ID 与 Tick → WAV 源帧（native／fit）。位置不能证明正在发声。 | `sdk_writer.py:143` | `inspect_native_audio_region_frames` |
| 选择本地文件 → 核对声明。无哈希时无法确认一致性。 | `SdkScoreOverview.cpp:659` | `inspectSuppliedCoreResource` |
| 提取 OSTFP 1.4 保存并核对的 Interchange 原件，不访问 URI | `sdk_writer.py:661` | `extract_ostfp_interchange_original` |
| OSTFP 1.4 → 显示检查结果，不自动修复 | `sdk_writer.py:231` | `validate_ostfp` |
| OSTFP 2.0 → 分别提示六项操作的准备情况 | `sdk_writer.py:293` | `preflight_edition_ostfp` |
| 项目交换 → 对照已检查的请求核对响应，按分段恢复文件 | `sdk_writer.py:605` | `inspect_efficient_blob_request` |
| Core／OSTFP → 保存 Lite 副本前查看损失或拒绝原因 | `sdk_writer.py:454` | `convert_core_to_lite_result` |
| 检查每轮反复的覆盖设置和侧链路径 | `sdk_writer.py:785` | `inspect_audio_visit_override_diagnostics` |
| 指定一次反复 → 在副本中选择 Comp、静音或恢复默认 | `sdk_writer.py:68` | `stage_ostfp_audio_visit_comp_selection` |
| 移动区域 → 在副本中更改起始 Tick | `sdk_writer.py:61` | `stage_ostfp_native_audio_region_move` |
| 裁剪区域 → 在副本中指定起始帧和长度 | `sdk_writer.py:63` | `stage_ostfp_native_audio_region_crop` |

依据为 B 的 src/ui。HANDOFF.md 记录了 Windows x64 上的 11 项 CTest 和单独的写入、MIDI、Lite 检查。未覆盖所有对话框和硬件播放。本次未重新构建或运行 Studio。

`tests/sdk_midi_entry.py` · `tests/sdk_project_history.py` · `tests/sdk_exchange.py` · `tests/sdk_lite.py`
