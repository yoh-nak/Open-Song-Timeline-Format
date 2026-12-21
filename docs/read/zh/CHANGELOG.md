<a id="changelog"></a>
# 变更日志

[![English](../../images/nav/lang-en.svg)](../en/CHANGELOG.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/CHANGELOG.md) [![Español](../../images/nav/lang-es.svg)](../es/CHANGELOG.md) [![简体中文](../../images/nav/lang-zh.svg)](CHANGELOG.md)

[ostf_separation_planar_v1](sdk/source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64 独立 C 宿主加载动态模块，验证共享库和静态库的单声道及立体声 HPSS、pitch-comb、进度与取消。仅限离线处理，未测试实际 DAW 或 VST3。

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../CHANGELOG.md)

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · Python 示例 --refine-harmonics 在 64 种 80 至 200 毫秒合成混音中将误校正从 16 次减至 0 次。单独衰减音的 16 种 ±25 音分偏差均得到校正。

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · Python 示例 --refine-harmonics 在 32 种合成混音中将误校正从 16 次减至 0 次。另一位歌手的四次录音中，8 种偏调条件有 7 种比未校正时的目标误差更低。

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · Python 示例新增 --refine-harmonics。四段 VocalSet 元音的 24 种偏调条件下，目标误差均降低，伴奏泄漏最多增加 2.49 dB。

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · Python 示例 steady-phase/3 支持音高稳定且呈指数衰减的声音。对 220 Hz 合成音的 +25 音分偏差，12 种条件中的成功校正数从 6 增至 12。96 种近邻音条件均无误校正。

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · Python 示例采用 steady-phase/2 减少误校正。将 220 Hz 与 218 或 222 Hz 混合时，48 种条件中改动正确引导值的次数从 30 降至 0。

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Python 示例新增可选音高校正。混合 220 和 277 Hz 时，±25 和 ±50 音分的目标误差均降低。残差信号的瞬态峰值仍位于第 72000 帧，保留 95.83% 的幅度。四段 VocalSet 元音在 +25 音分时无变化。不支持连续跟踪或乐器识别。

[按音高引导提取](sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 预发布版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3)。Windows x64 动态及静态 C 宿主的三种分块结果一致。已测量四段 VocalSet 录音。同音及谐波会通过。未验证乐器分离、其他系统或实际 DAW。


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](docs/releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)


## SDK 1.1.26

统一各 SDK 实现对 OSTFP 保留音频和不透明文档绑定的诊断。 [释放笔记](docs/releases/SDK-1.1.26.md)

## SDK 1.1.25

改善 OSTFP 打开诊断，增加记谱预览和独立宿主上的 CLAP 跳转验证。 [释放笔记](docs/releases/SDK-1.1.25.md)

## SDK 1.1.24

新增经校验的 OSTFP 重新打包、迁移音频核验、双宿主 CLAP 回调核验及记谱编辑预览。 [释放笔记](docs/releases/SDK-1.1.24.md)

## SDK 1.1.23

新增 OSTFP 恢复诊断与验收重放、Notation 编辑预览和 CLAP 侧链播放证据。 [释放笔记](docs/releases/SDK-1.1.23.md)

## SDK 1.1.22

增加 OSTFP 外部素材核验、已保存试听的复核示例，以及独立的 Portable DSP 效果和分析预览。 [释放笔记](docs/releases/SDK-1.1.22.md)

## SDK 1.1.21

新增独立宿主之间的 OSTFP 预设恢复验证、Windows 等待诊断和独立 Portable DSP 效果预览。 [发布说明](docs/releases/SDK-1.1.21.md)

## SDK 1.1.20

新增必需预设的跨平台恢复验证、原生宿主中的 CLAP 播放证据及独立的参数均衡 WAV 示例。 [发布说明](docs/releases/SDK-1.1.20.md)

## SDK 1.1.19

加入 OSTFP 原生状态与保留音频的交付示例、CLAP 增益顺序与预设核验，并降低原生压缩器处理极小信号的开销。 [发布说明](docs/releases/SDK-1.1.19.md)

## SDK 1.1.18

打开 OSTFP 时定位无效的外部授权、ID 冲突和格式错误的摘要，并验证多项素材问题的恢复。 [发布说明](docs/releases/SDK-1.1.18.md)

## SDK 1.1.17

打开预览改进了已保存 Comp 的诊断，并在 C、Python 和 JavaScript 中验证可选预设的恢复。 [释放笔记](docs/releases/SDK-1.1.17.md)

## SDK 1.1.16

Package C 打开预览新增已保存音频候选项的标识，并改善转换器输出诊断，同时收录独立旋律编辑和离线音频分离预览。 [候选版说明](docs/releases/SDK-1.1.16.md)

## SDK 1.1.15

通过 Package C 增加 OSTFP 审阅后打开功能，并统一 C、Python 和 JavaScript 的打开诊断。 [释放笔记](docs/releases/SDK-1.1.15.md)

## SDK 1.1.14

新增经审核的保留音频和原生状态交付、与修订绑定且支持撤销的播放参考，以及独立 DAW 应用、重新打开和撤销的录制。 [释放笔记](docs/releases/SDK-1.1.14.md)

## SDK 1.1.13

加入了两种宿主可复现的 OSTFP 必需预设播放验收素材、延迟启用对照和明确范围的回调资源观察。 [释放笔记](docs/releases/SDK-1.1.13.md)

## SDK 1.1.12

新增 OSTFP 预设恢复与撤回的参考检查、绑定已审核素材的离线 DSP 预检，以及两个已保存 DAW 会话的独立验收包。 [释放笔记](docs/releases/SDK-1.1.12.md)

## SDK 1.1.11

新增已审核的 OSTFP 归档检查、脚本 SDK 的无 PCM 离线预检，以及 Portable DSP C ABI 1 压缩器配置预检。 [释放笔记](docs/releases/SDK-1.1.11.md)

## SDK 1.1.10

在 Package C、Python 和 JavaScript 中加入已验证的乐谱概览，并提供保留渲染与乐器恢复诊断。 [释放笔记](docs/releases/SDK-1.1.10.md).


## SDK 1.1.9

改进 OSTFP 打开诊断和保留渲染的诊断，并在分发报告中加入跨宿主编辑、重新打开和撤销的验证证据。 [释放笔记](docs/releases/SDK-1.1.9.md).

## SDK 1.1.8

OSTFP 打开报告新增声明版本及更精确的恢复诊断。独立宿主可复现保存的 WAV，Portable DSP 新增已准备立体声处理链的检查。 [释放笔记](docs/releases/SDK-1.1.8.md).

## SDK 1.1.7

Package C 打开预览在恢复外部素材期间仍提供经过核验的乐曲概要，并诊断附属文档中已过期的乐曲或 Production 引用。独立 JavaScript 参考宿主核验预设后，写出的保存版 WAV 与 Python 参考宿主一致。 [释放笔记](docs/releases/SDK-1.1.7.md).

## SDK 1.1.6

Package C 打开预览报告 OSTFP 版本、归档标识及各操作的可用状态。参考测试覆盖必需和可选预设恢复、成员哈希不符、无效乐谱及 Production Session 通道诊断。 [释放笔记](docs/releases/SDK-1.1.6.md).

## SDK 1.1.5

JavaScript Tools 宿主可在恢复素材后应用已审核的 OSTFP 力度编辑。跨宿主验收涵盖保存、重新打开和撤销。乐器示例检查重开后的音频，并保留被拒绝的 CLAP 计时证据。 [释放笔记](docs/releases/SDK-1.1.5.md).

## SDK 1.1.4

恢复 OSTFP 素材后，Tools 预览功能可暂存已审核的力度编辑。Python 宿主示例演示接受、保存、重新打开和撤销。Gain CLAP 在处理次正规采样后恢复宿主的浮点设置。 [释放笔记](docs/releases/SDK-1.1.4.md).

## SDK 1.1.3

Tools 编辑范围读取器支持规范版包中的已授权外部素材，并在恢复后报告包及附属文档的审查要求。

JavaScript 和 Python 的 Tools 参考宿主会校验调用方选择的文件，并在请求编辑提案之前报告尚待审核的项目。

## SDK 1.1.2

保留音频验收工具可以对照两个已录制的 DAW 会话重放必需预设恢复，并报告过期的归档或记录哈希。 [释放笔记](docs/releases/SDK-1.1.2.md).

## SDK 1.1.1

用户提供必需的外部文件后，JavaScript 和 Python 参考宿主可以重新检查所选 OSTFP。重新检查核对原始归档哈希并刷新各项操作的判定。 [释放笔记](docs/releases/SDK-1.1.1.md).

## SDK 1.1.0

SDK 1.1.0 延续稳定操作，新增能力检查、Tools 草案事务、素材和预设交接及 Portable DSP 对照等宿主采用示例。 [释放笔记](docs/releases/SDK-1.1.0.md).

## SDK 1.0.0

SDK 1.0.0 定义 TypeScript、JavaScript 和 Python 的九项稳定操作，并为 TypeScript 和 JavaScript 增加将 MusicXML 有限反复导入受支持 OSTFP 项目的能力。参阅 [发行说明](docs/releases/SDK-1.0.0.md).

## SDK 0.15.0

SDK 0.15.0 为 TypeScript 和 JavaScript 添加 MusicXML 有限反复导入，并扩展独立的 Portable DSP WAV 示例。参见 [发行说明](docs/releases/SDK-0.15.0.md).

## SDK 0.14.0

SDK 0.14.0 新增低架和高架滤波器设计，并扩展分发兼容性检查。参见 [发行说明](docs/releases/SDK-0.14.0.md).

## SDK 0.13.2

SDK 0.13.2 新增 TypeScript 声明、Python 方法默认值及 OSTF Tools 事务日志的检查。参见 [发行说明](docs/releases/SDK-0.13.2.md).

## SDK 0.13.1

SDK 0.13.1 加强了现有公开接口的分发和兼容性验证。请参阅 [发行说明](docs/releases/SDK-0.13.1.md).

## SDK 0.13.0

此版涵盖功能分组 API、限定范围的 MusicXML 导入、Project Sync、编辑事务恢复和 Portable DSP 互操作检查。请参阅 [SDK 0.13.0 发布说明](docs/releases/SDK-0.13.0.md).

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## 按保存的速度计算音频边界

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

<a id="save-a-lite-song-as-ostfl"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

[D6-112](spec/6.0/SPECIFICATION.md#lite-filename)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## 在 Rust 编辑器中显示选区时长

示例文件每四分音符有 960 tick。第一拍为 62.5 BPM，时长 0.96 秒；下一拍为 125 BPM，时长 0.48 秒。Rust 预览中选择这两拍会得到 1.44 秒。计算使用源 Score 的 tick。演奏计划中反复段落每次播放的位置单独计算。

`elapsed_score_seconds(&score, start_tick, end_tick)`

传入解析后的 ScoreOverview 和起止 tick。起点的速度变更立即生效，终点的变更属于下一个区间。空区间返回零秒。非空区间的起点需要有已生效的速度。区间颠倒、速度表无效或秒数超出有限浮点数范围时返回错误。

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## 切换歌曲后仍可识别转换来源

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。

<a id="choose-an-export-by-its-input-file"></a>
## 根据打开的文件选择导出操作

显示导出操作前，先读取已安装 SDK 的能力声明。独立 Score 使用 Core 对应的声明，项目使用 OSTFP 对应的声明。两者均有输入条件。实际转换文件并检查报告后，再分享和弦进行。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Lite 导出被拒绝时保留原曲

JavaScript 和 Python 从 music/rehearsal.ostf 中导出四个和弦，逐项记录允许省略的字段。测试覆盖语言列表未经授权、项目 ID 不符和存在附属文档三种拒绝情形。输出指纹按各 SDK 实际生成的字节计算。TypeScript 严格类型检查下可以访问完成报告中的省略项。

`0.12.0-dev.0` · `0.12.0.dev0`

投影被拒绝时，捕获 LiteCollapseError 并读取报告。源标识覆盖完整 Core，包括允许省略的字段。损失项指出仍无法表示的内容，未声明输出产物。无效的省略请求以及超出字节或事件上限各有独立诊断。

[从 Core 转为 Lite](../../guides/zh/score.md#lite-projection)

<a id="sdk-0110-release-candidate"></a>
## SDK 0.11.0 候选版

[SDK 0.11.0](docs/releases/SDK-0.11.0.md)

结果给出归一化振幅的最大绝对误差或均方根误差、比较的帧数、声道数和采样率。一致性检查还会核对观测记录中的值、单位和比较范围。

[PCM](../../guides/zh/audio.md#pcm-depth) · [API](sdk/API_REFERENCE.md)

<a id="sdk-0100-release-candidate"></a>
## SDK 0.10.0 候选版本

[SDK 0.10.0](docs/releases/SDK-0.10.0.md)

TypeScript/JavaScript 和 Python 宿主可选择 serial-dsp-tanh 处理单声道及立体声信号。drive、ceiling 和 mix 均为 1 时，+1 与 −1 的一帧输出约为 +0.761594 和 −0.761594。沿用已有的调用方式及 Portable DSP 文档格式。

[PCM](../../guides/zh/audio.md#soft-saturation) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="sdk-090-in-development"></a>
## 开发中的 SDK 0.9.0

串行 DSP 渲染器可以对解码音频应用固定参数硬削波。已有的增益与延迟调用方式保持不变。主机可以先检查新的能力声明再选择该效果。

[SDK 0.9.0](docs/releases/SDK-0.9.0.md) · [PCM](../../guides/zh/audio.md#hard-clip) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="sdk-080-in-development"></a>
## SDK 0.8.0 开发中

开发版 SDK 支持读取源时间区间内的 MIDI 事件，按 Core 素材 ID 核对宿主选取的文件，以及携带素材将符合条件的独立 Core 5.4 歌曲迁移到 Core 6.0。歌曲大小上限适用于输入和最终输出。Daybreak 在恰好达到上限时仍能保留歌曲文件和原始 WAV。现有应用可继续使用原有调用和文件。

[SDK 0.8.0](docs/releases/SDK-0.8.0.md) · [Core](sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Core 5.4 → 6.0](sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [有效交换](../../guides/zh/workshop.md#exchange)

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [API](sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

## OSTF SDK 0.7.0

SDK 0.7.0 为两种语言新增一个音素查询和一种事件类型。现有文件与调用无需迁移。规范沿用 OSTF 6.0.0，C++ 和 Rust 保持已发布的预览范围。

[读取提前进入的辅音](docs/releases/SDK-0.7.0.md)

## OSTF SDK 0.6.0

SDK 0.6.0 为两种语言新增一个读取操作和两个结果类型。现有调用可继续使用。OSTF 6.0.0 的已发布字段及 C++ 和 Rust 预览版的支持范围均保持不变。

[读取所选唱段的音符和歌词](docs/releases/SDK-0.6.0.md)

## SDK 0.5.0

现有的性能窗口查询在TypeScript/JavaScript和Python现在跟随固定和沉默的每条路径访问部分。早期通话者保持相同的六个参数和结果类型。那些将沉默的故障视为未支持的通话者现在可以获得一个成功的空白列表。使用 The `core-visit-part-note-window` 他们试图检测这种行为。公共符号组不变。 [释放笔记](docs/releases/SDK-0.5.0.md)

## SDK 0.4.0

新增内容 `readCoreVisitNoteWindow` / `read_core_visit_note_window` 和The `CoreVisitNote` 结果类型。在性能时钟上阅读重复的行和访问特定的物质化 Comp 笔记。现有核心和小型源窗API保持其原始行为。现有呼叫者不需要移民。没有任何公共 API 被删除或重新命名。OSTF 仍然是 6.0.0。 [释放笔记](docs/releases/SDK-0.4.0.md)

## SDK 0.3.0

添加了在核心 6.0.0 轨道和 JavaScript/TypeScript 和 Python 中的活性材料化 Comps 的有限源标记选项。添加了五种语言视图的图形公开API参考,具有原住民预览范围。 [释放笔记](docs/releases/SDK-0.3.0.md)

<a id="sdk-020--2026-11-30-japan"></a>
## SDK 0.2.0 · 2026-11-30 (日本)

- 阅读 standalone Lite 1.0.0 旋律笔记,超越一曲-tick 间隔 `readLiteNoteWindow` 或 `read_lite_note_window`是的示例和钢琴角色图表使用相同的两条线输入。
- OSTF 6.0.0 和所有交换方案保持其发布版本。 [SDK 发布笔记](docs/releases/SDK-0.2.0.md)

<a id="ostf-600-and-sdk-010--2026-11-30-japan"></a>
## OSTF 6.0.0 和 SDK 0.1.0 · 2026-11-30 (日本)

- 核心 6.0.0 与 OSTFP Manifest 2.0.0 相结合。该版本包含了 5.4.0 编写版,文档 19 个家庭,并在六个角色中定义了 9 个活跃伴侣组合。离线目录包含18个图表和一个字段参考。
- TypeScript 和 Python 包将单独打开分数和项目,保留原始比特,解决声明资产,创建分数仅的项目,并实施有限编辑、验证和迁移。操作参考和实施配置文件确定支持范围。C++ 和 Rust 有单独的预览连接。
- Generative Music 1.2.0 是以历史无历史的音乐拍摄为目标。可再生性 1.1.0 和分布式会议 0.8 为新 6.0 数据保留继承的报告、权威和事件结构。老年观察和事件保持其原始主题。
- 源档案包括一个粘贴的基线,源承诺,版和独立的SDK版本,会员列表和检查。npm 档案和 Python 轮子从 GitHub 发布中可用。C++ 和 Rust 船作为源预测。

[下载释放](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [释放笔记](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

[Specification](spec/6.0/SPECIFICATION.md) · [支持 SDK 操作](sdk/API_REFERENCE.md) · [移民与损失](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="development-history"></a>
## 发展史

- 准备和匹配本地 OSTF 5.4.0 参考树。
- 将有限的核心 5.4.0 数据/原始比特检查、 OSTFP 局部预定检查和核心保存示例添加到两个 SDK 中。
- 制定验证和转换结果的边界,并记录M1实施漏洞。

- 添加有限的 OSTFP Manifest 1.4.0 存储库,通过支票确认会员比特和两个 SDK 的本地强制性分辨率。
- 添加分散的核心歌曲参考验证和一个成员遗弃列表的仅分数投影。
<a id="starter-010--2026-11-26"></a>
## 入门包 0.1.0 — 2026-11-26

- 保留正确的 OSTF 5.4.0 发布档案,并记录其来源/会员身份。
- 制定 OSTF 6.0 范围、遗产、建筑、移民和版本决策草案。
- 添加简要的 Codex 项目指南、日本开始/退出提示和阶段实施计划。
- 添加独立版本的TypeScript/Python开发插槽,以限制比特身份和诊断。
- 地图所有 17 个概念 SDK 操作到实行阶段工作,具有明确未支持的范围。
- 定义 OSTF Studio 的逐步整合、文档维护和单独规格/SDK 发布报告。
- 提供一个本地基线提取工具和源档案包装工具。
- 记录没有 SDK 安装、构建、打印检查、时间表验证、测试、传输、人工智能执行或远程发布。

本文描述了一个开发启动器,而不是一个完成的OSTF 6.0发布。
