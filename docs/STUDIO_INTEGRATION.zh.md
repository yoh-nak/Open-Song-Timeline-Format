# OSTF Studio 与 SDK 集成状态及判定标准

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK 功能目录](../sdk/features/README.zh.md#integration)

2026-12-21 · 根据源码和已有测试记录整理的应用报告，不规定 OSTF 合规或发布要求。本文使用机器辅助编写。

| Studio | 已接入 SDK | 部分接入 | Studio 自有 | 未确认 |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| 本地开发版 | 22 | 3 | 5 | 4 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- 本地开发版 · `codex/sdk-1-compatibility` · `87b637c83ce4f78d70f940496534361d1e202200` · SDK [1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/3c0c143b745afa5e3158a67bd0100c90a3409611)
- 2026-12-26 · [Studio / Pitch](#pitch) · `codex/sdk-1-1-28` · SDK 1.1.28 + `codex/studio-singer-128`

两列比较相同的 34 个操作。公开源码链接指向 main，本地文件名和行号对应未公开的开发快照，不能据此判断发行版是否包含这些功能。

## 判定标准

- **已接入 SDK**　该操作使用 SDK 或共用 Tools 协议。
- **部分接入**　仅接入所列步骤，其他步骤需单独核实。
- **Studio 自有**　确认了 Studio 自有实现。功能相似不能证明已调用 SDK。
- **未确认**　缺少该路径的直接证据，不能据此判定不支持。

已有 Windows x64 记录涉及侧链 WAV 渲染及 MusicXML 副本。本次未重新测试应用或硬件。验证运行时需记录应用构建、SDK 版本、系统、输入、操作和实测结果。

[OSTFP](#ostfp) · [MIDI 与乐曲](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [音高编辑](#pitch) · [HPSS / pitch-comb](#separation) · [歌声合成](#singing) · [OSTF Tools](#tools)

<a id="ostfp"></a>
## OSTFP

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 打开乐曲或工程，检查版本与概览 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| 提取乐曲原始字节 | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| 按清单提取内嵌 WAV | 已接入 SDK | 已接入 SDK | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| 核对所选本地素材，不访问 URI | 未确认 | 已接入 SDK | DEV `README.md:5` |
| 不打开工程即可查看清单被拒原因 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:13` |
| 保存已核验的备用 WAV | 未确认 | 已接入 SDK | DEV `HANDOFF.md:19` |
| 评估设备与预设恢复，未确认实际应用与发声 | 未确认 | 部分接入 | DEV `SDK_REPLACEMENT_AUDIT.md:10` |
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
| 用选定片段生成乐句副本 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:71` |

<a id="musicxml"></a>
## MusicXML

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 用 Studio 的读取器导入乐谱 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L13) · DEV `MusicXmlImport.cpp:13` |
| 将起始速度写入独立 Core 6.0 副本 | 未确认 | 已接入 SDK | DEV `sdk_writer.py:703` |
| 按小节映射在 Core 6.0 或 OSTFP 2.0 副本中设置反复 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:83` |

<a id="dsp"></a>
## Portable DSP

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 用 Python 离线将已保存的串行处理图渲染为 WAV | 未确认 | 已接入 SDK | DEV `sdk_writer.py:361` |
| 用独立检测 WAV 进行离线侧链压缩 | 未确认 | 已接入 SDK | DEV `HANDOFF.md:53` |
| Studio 实时效果与电平表 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| 实时混响，SDK 的 Room 和 Plate 方案使用其他路径 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:12` |
| 通过 Portable DSP C ABI 处理音频块 | 未确认 | 未确认 | 相关资料 · DEV `SDK_REPLACEMENT_AUDIT.md:52` |

<a id="pitch"></a>
## 音高编辑

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 常规播放使用 AudioPitchWarp，单音导出使用 SDK | Studio 自有 | 部分接入 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` · `SdkPitch.cpp` |
| 常规分析使用 Studio，单音导出使用 SDK 的 C++ 测量示例 | Studio 自有 | 部分接入 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` · `SdkPitch.cpp` |

2026-12-26 · `codex/sdk-1-1-28` · 右键单击一个音符，将源音频选区另存。单声道 PCM16 WAV，16–48 kHz，约 50 毫秒至 2 秒，80–1000 Hz 连续有声音，±600 音分。Windows 适配器的三项测试中音高中位数吻合，PCM 完全一致。界面、听感和 macOS 尚未验证。

`ostf_pitch_probe --sdk-note` · [C++](../sdk/portable-dsp/examples/mono_pitch.hpp) · [Python / PCM](../sdk/portable-dsp/examples/check_studio_pitch.py)

<a id="separation"></a>
## HPSS / pitch-comb

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 使用 Studio 的 StemSeparator 分离乐器 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| 用 HPSS 分离谐波与打击成分 | 未确认 | 未确认 | 相关资料 · DEV `SDK_REPLACEMENT_AUDIT.md:15` |
| 用 pitch-comb 按指定音高提取 | 未确认 | 未确认 | 相关资料 · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## 歌声合成

| 操作与范围 | main | 本地开发版 | 依据 |
|---|---|---|---|
| 使用 Studio 的 Singer 合成歌声 | Studio 自有 | Studio 自有 | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| 从 Formant Singer 调用 SDK 的离线 IPA 歌声工作进程 | 未确认 | 已接入 SDK | DEV `SdkSinger.h` · `singing_tests.cpp --sdk-voice` · [check_studio.py](../examples/sdk/offline-singing/clap/check_studio.py) |

2026-12-26 · DEV · Windows x64、CPython 3.12.16 上两个声部与 SDK 逐字节一致。Studio 加载 Formant Singer VST3，恢复状态、跳转并分别从头播放两个声部。44.1/48/96 kHz 下主输出左右声道误差均不超过 1e-7。未验证界面、实际设备和实时合成。原有 MIDI 歌声仍由 Studio 独立实现。

- Studio `codex/sdk-1-1-28` · `918f4211ac23f4d252060d13301989319d54a456` · SDK 1.1.28 `79bc4952583accfb0d1d65a9db8c9f11f8637ecc` + `codex/studio-singer-128`
- `python -I -B -X utf8 examples/sdk/offline-singing/clap/check_studio.py --processor <ostf_singing_tests> --studio <Studio> --singer <Singer.vst3>`
- [launch_studio.py](../examples/sdk/offline-singing/clap/launch_studio.py) · `python -I -B -X utf8 examples/sdk/offline-singing/clap/launch_studio.py --studio <Studio>` · **SDK render...** → **SDK voice ready** → **Play**
- `mixed.ostf` · `voice.lead / extended` + `voice.lower / compact-wide` · `OSTFPCM1` · 48 kHz · start 21000 · 231480 frames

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
