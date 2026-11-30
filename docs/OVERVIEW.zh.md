# 认识 OSTF 的整体结构

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

把四小节的和弦进行发给乐队成员，可以从 **Lite** 开始。要交换每个音符和歌词的准确位置，请使用 **Core** 乐谱。若要在另一款 DAW 中连同录音和混音设置一起打开歌曲，请发送 **OSTFP** 工程。通过 **OSTF Tools**，兼容的宿主可以发现外部编辑器，并就选区内的编辑操作达成一致。

![乐曲文档、制作信息与应用间约定的关系](images/ostf-overview-zh.svg)

<a id="一つの曲で選ぶ--follow-one-song"></a>

## 用一首歌理解五种用途

| 目标 | 选择与原因 |
|---|---|
| [分享 Am–F–C–G](guides/zh/score.md#lite) | Lite 保存和弦名称及位置。Lite 1.0.0 展开为 Core 5.4.0；需要 Core 6.0.0 时再显式迁移。 |
| [反复时选用另一条录制片段](guides/zh/score.md#visit-note-window) | Core 将对同一小节的每次访问与演奏位置及选中的录制片段关联起来。 |
| [在另一款 DAW 中打开人声录音](read/zh/examples/README.md) | OSTFP 封装乐谱、制作文档和已声明的素材，接收方可从清单中查找其位置。 |
| [修改副歌的重音](read/zh/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | 工具提交编辑建议，宿主检查目标与当前状态，确认编辑并保存乐谱。 |
| [让 AI 只改编一个段落的贝斯](guides/zh/sessions.md#arrange) | 发送允许编辑的区间，比较生成引擎返回的候选结果，并选择一个采用。 |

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

关联输入素材、可编辑范围和返回的候选结果。采用记录说明哪个候选结果已并入工程。 [查看指南](read/zh/sdk/reference/python/generation.md)

<a id="tools"></a>

### OSTF Tools

这一可选草案涵盖工具发现、能力协商与编辑建议。已确认的编辑保存为常规乐谱数据。Plugin Context 与 VST3 发现流程各有自己的约定。 [查看指南](read/zh/sdk/reference/python/tools.md#negotiate_draft_tool)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

检查实现声明支持的文档版本与操作。验证记录描述特定输入下实际观察到的结果。 [查看指南](read/zh/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

保留原始字节、计算哈希并读取诊断。各项操作的支持版本、限制和错误条件见对应参考条目。 [查看指南](read/zh/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/zh/spec/6.0/SPECIFICATION.md) · [格式系列与迁移](read/zh/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)
