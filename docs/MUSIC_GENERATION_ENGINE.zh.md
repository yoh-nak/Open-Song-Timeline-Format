# Music Generation Engine 设计提案

[![English](images/nav/lang-en.svg)](MUSIC_GENERATION_ENGINE.md) [![日本語](images/nav/lang-ja.svg)](MUSIC_GENERATION_ENGINE.ja.md) [![Español](images/nav/lang-es.svg)](MUSIC_GENERATION_ENGINE.es.md) [![简体中文](images/nav/lang-zh.svg)](MUSIC_GENERATION_ENGINE.zh.md)

**方向已批准。** 首个 SDK 实现已在 develop 中提供。 首个用例是在没有网络连接时为四个空小节生成和弦，并使用同一套候选审查与采纳流程处理外部 AI 的结果。

首个获批的 SDK 实现已支持 TypeScript/JavaScript 和 Python 离线生成独立 Core 6.0.0 的四小节和声。调用者提供的 Provider 可使用相同的候选验证并生成供审核的独立 Core。现有 OSTFP 的有限编辑会核对两项身份、更新兼容制作会话的引用并保留附件。真实 AI 传输属于后续工作。 [离线和声 API 和示例](read/zh/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## 现有行为和新增范围

| 领域 | 现有行为 | 所需工作与成本 |
| --- | --- | --- |
| Core | `ppq` 和 `timeline` 定义时钟、段落、速度、拍号和调号变化。`harmony.chords[]` 与 `harmony.scales[]` 有各自的时段。音符位于 `tracks[].clips[].notes[]`，使用片段内的位置。 | 直接使用现有和弦结构。映射成本低。 |
| Generative Music | OSTF 6.0 的 1.2.0 连接上下文、请求、引擎和能力、候选、评估与采纳。TypeScript 和 Python 可检查绑定和活动上下文。草案差异验证覆盖单轨道现有片段内的音符。 | 增加实际离线生成和声差异验证。成本中等。 |
| Exchange 和 AI | Generation Exchange 1.1 针对精确字节绑定请求、任务与候选。AI 接入适配器处理范围授权、提交、查询和重连。 | 通过适配器维持已有版本绑定。单独验证可能新增的 6.0 交换。成本中等到高。 |
| Analysis | SDK 检查 Audio Model 分析记录、假设与素材绑定。WAV 工具和 PCM 比较可以测量采样。 | 将未来估计作为可选上下文。首版使用明确提供的拍号与调性。 |
| Portable DSP | 独立 C++ 库处理音频缓冲区。SDK 可执行已声明的 OSTFP 图节点子集。 | 由宿主接入预览与渲染。生成模块独立构建与运行。 |
| Validator 和 Converter | Validator 报告已检查的结构、引用和语义。Converter 报告转换结果和损失。 | 重用验证并增加候选差异检查。通过现有支持的路线导出已采纳结果。成本中等。 |

[全局概览](OVERVIEW.zh.md#generation) · [6.0 规范](../spec/6.0/SPECIFICATION.md) · [版本绑定](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [SDK 支持范围](read/zh/docs/SDK_COVERAGE_PLAN.md)

## 架构与依赖

```mermaid
flowchart LR
    App["应用"] --> Req["生成请求与不可变上下文"]
    A["可选 Analysis"] -. 观察结果 .-> Req
    Req --> P{"Generation Provider"}
    P --> Local["离线和声、旋律、贝斯、节奏与乐句"]
    P --> AI["外部 AI 适配器"]
    P --> Other["第三方实现"]
    Local --> C["候选与字节标识"]
    AI --> C
    Other --> C
    C --> V["验证范围、约束与版本新鲜度"]
    V --> H["宿主采纳和撤销"]
    H --> Core["Core / OSTFP"]
    Core --> R["预览和渲染"]
    DSP["独立 Portable DSP"] --> R
```

纯生成模块依赖 Core 数据类型、时钟和验证工具。应用注入交换、AI 认证、分析与 DSP 适配器。宿主提交已批准的候选时重新核对当前版本，并把修改写入可撤销的事务。

## 格式和 API 集成

- **请求与上下文。** 使用 Generative Music 的 `requests[]`、`contexts[]` 与 `baseContextId`。区分写入范围、只读上下文及保护范围，明确 Source Tick 与 PPQ。
- **结果与历史。** 使用 `candidates[]` 和 `adoptions[]`。Exchange 任务历史属于传输。Core 可选的 `generation` 记录自身依赖与过程，避免重复保存候选历史。
- **和声上下文与约束。** 使用已绑定的 Core、`conditioning` 和 `constraints[]`。首版明确选调，遇到矛盾、歧义或未知必需条件时返回诊断。需要跨引擎共享的调性或终止条件若有实际缺口，再提议带版本的条件资源。
- **生成器、元数据和随机种子。** 使用 `engines[].engine.id`、`version`、候选来源、评估和可选复现种子。固定配方无需种子。以后引入随机数时，种子与具体实现及设置绑定。

首个候选是 `symbolic` 模式的 `score-data`。和弦使用 `id`、`start`、`duration`、`label`，并把 `root: {step, alter}` 与 `intervals` 配对。保留已有和弦、音符、音频和受保护范围。现有草案的音符差异验证会拒绝 Core 根级修改。声明交换支持前，需要用真实包验证和声 JSON Pointer、时间选择、候选结果及从属摘要更新。首版沿用现有文件与模式，Exchange 1.1 继续使用既有绑定版本和原始字节。

API 提案。用 `GenerationProvider.describeCapabilities()` 或 `describe_capabilities()` 查询单个适用的 Offer。用 `generateHarmony(request, provider, limits)` 或 `generate_harmony(...)` 生成候选。用 `verifyHarmonyCandidate` 或 `verify_harmony_candidate` 验证离线和外部候选。宿主拥有采纳与撤销。传输层管理认证、重连和任务状态，断线不能充当取消的确认。

## 最小实现、路线图和测试

1. **A–D 调查与设计。** 审查契约、依赖、选择器与 API，声明支持前用真实 OSTFP 验证和声范围。成本从低到中等。
2. **E 批准后开发。** 用户明确指定大调，固定 4/4，四个连续空小节，只生成一个候选。使用 I–IV–V–I。C 大调、PPQ 960、起点 0 的预期是 C–F–G–C，起始 Tick 为 0、3840、7680、11520，每个和弦长 3840 Tick。在 JavaScript 和 Python 离线运行，保存、验证并重新打开 Core。成本中等。
3. 通过同一验证器比较独立的 Provider。测试陈旧版本、篡改、越界、取消及迟到结果。单独验证是否需要 6.0 Exchange。成本中等到高。
4. 分别扩展旋律、贝斯、节奏和多声部乐句。验证每个声部，并在一个事务中采纳整组变更。概率、文法、和弦替代和模式库由引擎选择。成本中等到高。

测试其他 PPQ、小节边界、等音拼写、重叠、保护范围、ID 冲突、安全整数上限、未知必需条件和失败时保留原始数据。保留现有 SDK、Validator 和 Converter 的回归测试。

将上述四个和弦手工填入 6.0 空乐曲的副本后，两个 SDK 的现有 Validator 均返回零诊断和相同 SHA-256（09360225a9acaa24809b59e77fa3af65c1ad1a03293c1f3edf7bc09fb352d7a3）。该试验验证了 Core 中的表示。生成器运行、和声选择和包采纳仍待验证。

可选字段 `ending` 支持主和弦结尾 `tonic`（I）、第五级结尾 `dominant`（V），以及从下属和弦到主和弦的 `plagal`（IV–I，自然小调中为 iv–i）。内置 Provider 的 `plagal` 在 C 大调中生成 C–Am–F–C，在 A 自然小调中生成 Am–F–Dm–Am。两个示例都可以使用 `--plagal-ending`。SDK 在生成和应用候选时核对所要求的级数，任何 Provider 的候选如果不符合要求，都会返回 `SDK.INVALID_STRUCTURE`。省略该字段时，C 大调内置走向仍为 C–F–G–C，自定义 Provider 可以在任意调内级数结束。

在任一 `offline-harmony` 示例中传入 `--harmonic-minor --dominant-ending`，即可在 A 和声小调中生成 Am–F–Bdim–E。自然小调的末尾是 Em。第七级从 G 升到 G♯，E 和弦的半音间隔为 [0, 4, 7]。API 请求使用 `mode: "harmonic-minor"`。SDK 保留写入的小调 Key，并核对重叠 Harmony Scale 的间隔是否为 [0, 2, 3, 5, 7, 8, 11]。外部 Provider 可接收同一调式并返回含 III+、vii° 在内的级数。候选仍需通过验证才能写入 Core。

```mermaid
flowchart LR
    A["A 自然小调 · G"] --> B["Em · E G B"]
    C["A 和声小调 · G♯"] --> D["E · E G♯ B"]
```

把 `seed` 设为 0 到 4294967295 之间的整数，即可为指定终止方式选择可重复的走向。在 C 大调中，`--plagal-ending --seed 4` 得到 C–Dm–F–C。使用种子的内置配方返回引擎版本 `2`。SDK 将种子传给自定义 Provider，并在准备采纳候选时核对种子是否相同。采用的和弦使用现有 Core 字段保存。

<a name="local-harmony-provider"></a>

## 在本地进程中调用和声 Provider

JavaScript 和 Python 宿主均可调用同一个本地 Python 工作进程。SDK 准备只读上下文，应用将调性、调式、结束和弦要求、PPQ 和 Source Tick 位置发给工作进程。原始乐曲、其标识及受保护区间由宿主保管。工作进程返回关联 ID、引擎 ID 和版本以及四个音阶级数。

```mermaid
flowchart LR
    Context["HarmonyGenerationContext"] --> Host["JavaScript / Python app"]
    Host -->|"JSON · stdin"| Worker["Python worker"]
    Worker -->|"4 degrees · stdout"| Host
    Host -->|"HarmonyProviderResult"| Sdk["generateHarmony → materializeHarmonyCandidate"]
    Sdk --> Core["Core"]
```

```sh
node examples/sdk/local-harmony-provider.mjs /path/to/python
python examples/sdk/local-harmony-provider.py
python examples/sdk/test_local_harmony_provider.py
```

版本 1 消息用于这个本地适配器示例。每个流限制为 4 KiB，等待上限为 3 秒。SDK 使用现有和声校验，再生成一个独立 Core。Windows 上的两个宿主均在 Source Tick 0、3840、7680 和 11520 得到 C、F、Dm、G，且生成的 Core 逐字节一致。两者都会拒绝错误关联 ID、末尾和弦不符、输出超限和超时。

两个宿主示例都可以使用 `--harmonic-minor --waltz --seed 9`。工作进程接收和声小调及 2880 Tick 的小节长度，返回包含第七级的四个级数和引擎版本 3。两个宿主都在 Source Tick 0、2880、5760、8640 写入 Am、Bdim、G♯dim、E，Core 的 SHA-256 一致。

这个小型适配器复用 Provider 契约。Core 和 Generation Exchange 模式沿用现有定义。Generation Exchange 管理作业提交和取消。连接外部模型还需要管理范围、授权和作业生命周期。 [JavaScript host](../examples/sdk/local-harmony-provider.mjs) · [Python host](../examples/sdk/local-harmony-provider.py) · [Worker](../examples/sdk/local-harmony-worker.py)

在任一宿主命令中加入 `--seed 9` 可将种子传给本地工作进程。该进程的种子配方返回 C–Dm–F–G。两个宿主都会显示种子、引擎版本、和弦位置和 Core 的哈希。JSON 请求在指定种子时才包含该字段。

在任一宿主命令中添加 `--waltz --seed 9`，即可将固定 3/4 传给本地 Provider。960 PPQ 时，工作进程收到 `ticksPerBar: 2880`。两个宿主生成相同的 Core，C、Dm、F、G 分别位于 0、2880、5760 和 8640。

使用 `--meter-context --six-eight` 通过通信协议第 2 版向本地工作进程发送 `context.meter: "6/8"`。在 960 PPQ 下，`--waltz` 会发送 `"3/4"`，而 `ticksPerBar` 同为 2880。工作进程可按明确的拍号选择不同的和弦进行。省略 `--meter-context` 时会使用协议第 1 版，以便旧工作进程继续接收原有字段。随附的工作进程在两个协议版本下生成相同的 Core。

<a name="audition-generated-harmony"></a>

## 用 Portable DSP 试听生成的和弦

应用从已审阅的 Core 读取和弦根音及半音间隔，选择用于试听的音高。应用以精确分数累计每个速度区间的时长，将 Source Tick 换算为整数采样帧。Portable DSP 接收音符程序并渲染三个声部，输出 WAV。

```mermaid
flowchart LR
    Harmony["Harmony Provider"] --> Core["已审阅的 Core · harmony.chords"]
    Core --> App["试听应用 · Source Tick → 采样帧"]
    App --> Program["JSON · note-on / note-off"]
    Program --> DSP["独立 Portable DSP · 3 声部"]
    DSP --> WAV["PCM16 WAV"]
```

```sh
python examples/sdk/preview-generated-harmony.py cadence.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so cadence.json cadence.wav --voice-pool 3 4096 --block-frames 4096
```

Windows 测试采用 120 BPM、PPQ 960 和 48 kHz。C、F、G、C 分别从第 0、96,000、192,000、288,000 帧开始，各留出 2,400 帧用于释放。使用 257 帧和 4,096 帧的处理块生成的八秒立体声 WAV 逐字节一致。

运行 `python examples/sdk/preview-generated-harmony.py slower.json --tempo-change 5760 90` 可在第二小节中途改为 90 BPM。和弦从第 0、96,000、208,000、336,000 帧开始，WAV 总长为 464,000 帧。若和弦边界落在采样之间则拒绝输出。

运行 `python examples/sdk/preview-generated-harmony.py plagal.json --ending plagal` 可试听 C–Am–F–C。换一个输出文件名并加上 `--mode minor` 可得到 Am–F–Dm–Am。生成的 JSON 可交给同一个 Portable DSP 渲染器输出 WAV。两个示例均生成 48 kHz、8 秒的立体声 PCM16，块大小为 257 和 4096 帧时，各自的输出字节完全一致。可选择 `--ending dominant` 让乐句在第五级和弦结束。

运行 `python examples/sdk/preview-generated-harmony.py waltz.json --waltz --tempo-change 4320 90`，再让同一个独立 WAV 渲染器处理 `waltz.json`。48 kHz 下，四个和弦从第 0、72000、156000 和 252000 帧开始，总长为 348000 个立体声帧（7.25 秒）。Windows 上的 257 帧和 4096 帧处理块输出完全一致。

<a name="first-melody-generator"></a>

## 首个旋律生成器提案

应用选择已有旋律轨道和一个空片段，标识源 Core，再请求完整的 4/4 小节。请求含小节的 Source Tick 和根音的 MIDI 音高。首个生成器需要一个覆盖整小节的结构化三和弦，按指定音区生成根音、三音、五音、三音四个四分音符。

示例选择 `lead` → `lead-clip`。片段从 Source Tick 3360 开始，小节从 3840 开始。写入 `notes[].start` 时减去片段起点。

| Source Tick | 片段内 Tick | MIDI 音高 |
| ---: | ---: | ---: |
| 3840 | 480 | 60 |
| 4800 | 1440 | 64 |
| 5760 | 2400 | 67 |
| 6720 | 3360 | 64 |

写入器只向所选片段的空 `notes` 数组追加四个音符。保留伴奏轨道、和弦、调性及片段位置。应用前重新核对源数据身份、ID、音高与边界。拒绝重叠旋律音符、保护范围和未解析的 Take 或 Clip Choice。请求未提供力度时省略 `velocity`。

复用 Core 的音符范围读取及保留字节的 JSON 编辑。Generation 草案的范围验证已可检查项目候选的轨道与时间边界。本地初版增加片段选择，将操作限定为追加音符。沿用已发布的模式，两个绑定及共享测试的成本为中等。

手工编写的输出已通过 Core Validator 和两个 SDK 的音符读取。有限范围内的旋律 API 已在 TypeScript/JavaScript 和 Python 实现。它生成并再次验证相同的音符位置，再返回独立 Core。 [Core 示例](../examples/sdk/melody-clip.ostf)

SDK 可以在带混音路由和附件的现有 OSTFP 中应用候选。编辑前核对档案和内嵌 Score。示例向 `lead-clip` 添加四个音符，并保留 `lead-mixer` 到 `master` 的路由。 [OSTFP 示例](../examples/sdk/melody-routing.ostfp)

当现有片段与一个结构化三和弦覆盖整个小节时，Melody 支持固定 3/4。运行 `offline-melody` 示例时加上 `--waltz`。在 960 PPQ 下，小节从 Source Tick 2880 开始，片段从 2400 开始。C4、E4、G4 分别从 2880、3840、4800 开始，在片段内对应 480、1440、2400。Provider 通过 `beatsPerBar: 3`（Python 为 `beats_per_bar`）读取拍数并返回三个音高索引。字段缺失时按四拍处理。

<a name="first-bass-generator"></a>

## 首个贝斯生成器提案

应用按 ID 选择轨道和已有空片段，传入对齐 4/4 小节的 Source Tick 和 MIDI 根音。Core 用 `melodic` 轨道的音符表示贝斯，轨道角色由应用在编曲中指定。

初始节奏为一个二分根音、一个所写三和弦的四分五度音、一个四分根音。PPQ 为 480，片段从 1680 开始，片段内部与全曲时间如下。

| Source Tick 区间 | 片段内起点 | 时长（Tick） | MIDI 音高 |
| --- | ---: | ---: | ---: |
| 1920–2880 | 240 | 960 | 36 |
| 2880–3360 | 1200 | 480 | 43 |
| 3360–3840 | 1680 | 480 | 36 |

可复用 Melody 的检查来核对原始标识、范围、音符 ID 和重叠。外部 Provider 可以在相同三个位置选择根音或五度音。其他节奏和应用到 OSTFP 留待后续。两个 SDK 均能重读手工制作的例子并保留主旋律轨道，Core Validator 接受了输入和例子。两个 SDK 与共享测试的开发成本为中等。 [贝斯 Core 输入](../examples/sdk/bass-clip.ostf)

TypeScript／JavaScript 与 Python 现可在独立 Core 中生成并应用此模式。两种 SDK 的输出逐字节一致，测试覆盖内置 Provider 和调用方提供的 Provider。

在任一 `offline-bass` 示例中使用 `--waltz` 可运行固定 3/4。在 480 PPQ 下，根音从 Source Tick 1440 持续到 2400，五度音从 2400 持续到 2880。片段内起点分别为 240 和 1200。Provider 收到三拍的上下文并返回两个音高索引。

<a name="first-rhythm-generator"></a>

## 首个节奏生成器提案

按 ID 选择已有 `drum` 轨道与空片段。轨道的 `drumKitId` 引用已声明的鼓组。应用为底鼓、军鼓和闭镲分别指定该鼓组中互不相同的全局 Sound Slot ID。

首个 4/4 节奏在第 1、3 拍放底鼓，第 2、4 拍放军鼓，每个八分音符位置放闭镲。不同槽位可同时开始。示例为 480 PPQ，片段起点 1680，小节起点 1920。每个事件长 120 Tick，通过 `notes` 内的 `soundSlotId` 保存。

```text
     1   &   2   &   3   &   4   &
bd   ×   ·   ·   ·   ×   ·   ·   ·
sd   ·   ·   ×   ·   ·   ·   ×   ·
hh   ×   ×   ×   ×   ×   ×   ×   ×
```

两个 SDK 都读出了手工样例的全部 12 个事件，包括同时开始的音符。Core Validator 接受了输入和输出。生成器复用标识和范围检查，并验证鼓组成员、精确细分及重复触发。当前 Core 结构即可保存这些事件。两个 SDK 和共享测试的成本为中等。 [节奏 Core 输入](../examples/sdk/rhythm-clip.ostf)

TypeScript／JavaScript 与 Python 已实现此节奏范围。两种 SDK 的内置 Provider 生成相同的 12 个 Core 事件，结果逐字节一致。自定义 Provider 可在同一网格选择位置与槽位。

固定 3/4 有六个八分位置。内置 Rhythm 在第 1、3 拍放底鼓，第 2 拍放军鼓，每个八分位置放闭镲，共九个鼓点。`offline-rhythm` 示例可加 `--waltz`。自定义 Provider 可以使用位置 0–5，最多 18 个不同的鼓点。

<a name="first-phrase-generator"></a>

## 首个乐句生成器提案

在任一 `offline-phrase` 示例中添加 `--mixed-meter`，即可在 4/4 前奏后的一个 6/8 小节中生成两个旋律音符、两个贝斯音符和八次鼓击。在 480 PPQ 下，三个声部都从 Source Tick 1920 开始。小节在 Tick 3360 结束，此处切换为 3/4。当前拍号决定小节网格，所选小节的终点不得越过下一次拍号变更。

乐句请求在三条不同轨道中选择同一 4/4 小节的旋律、贝斯和节奏片段。示例使用已有 C 三和弦和三个槽位的鼓组。所有候选都绑定同一原始 Core 和同一小节。

应用时首先基于原始 Core 验证各个候选。然后在新 Core 中仅更新三个 `notes` 数组，保留各片段自己的起点。宿主可将完整输出作为一次编辑。过期输入、重复目标或无效声部会使整体操作停止。

| 声部 | 片段起点 | 第一个保存 Tick | 事件数 |
| --- | ---: | ---: | ---: |
| Melody | 1680 | 240 | 4 |
| Bass | 1440 | 480 | 3 |
| Rhythm | 1440 | 480 | 12 |

两个 SDK 重读组合样例，在 Source Tick 1920 处开始读取 4 个主旋律音符、3 个贝斯音符和 12 个鼓点。Core Validator 接受了输入与结果。此设计复用各声部验证，并增加共同标识和原子输出。实现成本中等。两个 SDK 复用项目编辑流程，将三个声部一起写入只含路由配置的 Production 项目，并保留三条路由和附件。外部传输留待后续。 [乐句 Core 输入](../examples/sdk/phrase-clips.ostf) [OSTFP 示例](../examples/sdk/phrase-routing.ostfp)

在任一 `offline-phrase` 示例中加入 `--waltz --existing-project` 可使用带路由的 3/4 工程。两个 SDK 重新打开了相同的 6219 字节 OSTFP，保留了通往主输出的三条路由和附件。 [带路由的 3/4 工程](../examples/sdk/phrase-routing-waltz.ostfp)

两种语言的示例都可添加 `--output-project reviewed.ostfp`，将生成项目写入未使用的路径。以下命令以 PCM24 试听第二小节。试听 WAV 使用包内 Core 的音符，保存的 OSTFP 包含制作路由与附件。

```sh
python examples/sdk/offline-phrase.py --waltz --existing-project --output-project reviewed.ostfp
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY reviewed.ostfp audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues --sample-bits 24
```

TypeScript／JavaScript 与 Python 现可生成并将三个候选应用到同一个 Core。两个示例输出的 2,891 字节完全一致。测试覆盖拒绝无效声部、过期输入和超出输出限制的情况。

<a name="sequence-two-phrase-bars"></a>

### 依次生成两个小节的编配

应用先在三个空片段中生成 C 和弦小节，并在内存中验证。随后用这份中间 Core 作为输入，在另外三个空片段中生成 F 和弦小节。两个步骤都使用现有的单小节 API。两步均成功后，应用才向标准输出写入完整 Core。如果第二小节的目标片段被禁用，程序会在输出 Core 前停止。

```sh
node examples/sdk/offline-phrase-sequence.mjs
python examples/sdk/offline-phrase-sequence.py
```

PPQ 为 480 时，一小节有 1920 Source Tick。第二个主旋律片段从 1680 开始，因此首个生成音符保存在片段 Tick 240，并在 Source Tick 1920 播放。每个小节包含 4 个主旋律音符、3 个贝斯音符和 12 个鼓击。 [Core](../examples/sdk/phrase-two-bars.ostf) · [JavaScript](../examples/sdk/offline-phrase-sequence.mjs) · [Python](../examples/sdk/offline-phrase-sequence.py)

<a name="audition-generated-phrase"></a>

### 试听主旋律和贝斯

试听应用按 Source Tick 读取主旋律和贝斯的音符，把位置转换为采样帧，再将双声部程序交给独立渲染器。在 112 BPM 下，用分数计算位置，再舍入到 48 kHz 最近的采样帧；恰好居中时取偶数。第二小节从第 102857 帧开始，WAV 包含 205714 帧立体声 PCM16。

```sh
python examples/sdk/offline-phrase-sequence.py > phrase.ostf
python examples/sdk/preview-generated-phrase.py phrase.ostf phrase.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so phrase.json phrase.wav --voice-pool 2 4096 --block-frames 4096
```

## 概览展示建议

在 Generation 中把离线引擎和外部 AI 指向同一候选流程。采纳的和弦写入 Core，Analysis 提供可选观察，Portable DSP 在预览与渲染中处理音频。SDK 的能力通过实际验证后再标为可用。

<a id="generation-bar-numbering"></a>

## Source Tick 与小节编号

生成起点使用从 0 计算的 Source Tick。在 4/4、480 PPQ 下，前两个小节从 0 和 1920 开始。将 `timeline.barOrigin` 设为 1 会改变显示的小节编号。Harmony、Melody、Bass、Rhythm 和 Phrase 均会保留这些位置和已保存的编号设置。

Harmony 也支持固定 3/4，使用 Source Tick 0 的拍号计算小节长度。安装 SDK 后可运行 `node examples/sdk/offline-harmony.mjs --waltz` 或 `python examples/sdk/offline-harmony.py --waltz`。在 960 PPQ 的示例中，重新打开项目后，C、F、G、C 位于 0、2880、5760 和 8640。

使用 `--six-eight` 在 Core 中保留 6/8 复拍子。每个和弦覆盖六个八分音符。960 PPQ 时，和弦的位置与 3/4 示例一致。独立 Core 的 Bass 和 Phrase 示例也接受 `--six-eight`。480 PPQ 时，贝斯的两个音符分别从 Source Tick 1440 和 2160 开始，各持续 720 tick。Phrase 包含两个旋律音符、两个贝斯音符和八个鼓点。

两个 `offline-harmony` 示例都可加上 `--mixed-meter`，在 480 PPQ 下为 4/4 前奏后的四个 6/8 小节生成和弦。重新打开 OSTFP 后，C、F、G、C 从 Source Tick 1920、3360、4800 和 6240 开始，各持续 1440 tick。后续 3/4 从不包含在选区内的终点 Tick 7680 开始。所选四小节必须处于同一拍号区间。

使用 `offline-melody --six-eight`，在 960 PPQ 时将根音与五音放在 Source Tick 2880 和 4320。每个音符持续 1440 tick。

Rhythm 示例支持 `--six-eight`。内置模式在第 0 个八分位置放底鼓，在第 3 个位置放军鼓，六个位置都放闭镲。在 480 PPQ 时，底鼓与军鼓从 Source Tick 1440 和 2160 开始。Provider 接收 `meter: "6/8"`。

SDK 通过 `meter`（`"3/4"`、`"4/4"` 或 `"6/8"`）向 HarmonyProvider 提供固定拍号。在 960 PPQ 下，3/4 和 6/8 都是每小节 2880 tick，Provider 可用 `meter` 区分两者。旧候选可省略此字段。如果提供该字段，应用候选时会与源文件的拍号核对。

保留 C–F–G–C 和四分音符速度，试听两种拍组。选择 `--waltz --meter-clicks` 或 `--six-eight --meter-clicks`，然后将 JSON 传给独立渲染器并指定 `--voice-pool 4 4096`。120 BPM、48 kHz 下每小节为 72000 帧。3/4 的点击位于小节内 0、24000、48000 帧，6/8 位于 0、36000 帧。每小节首拍更强。


| 八分音符位置 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 3/4 | **●** | · | ● | · | ● | · |
| 6/8 | **●** | · | · | ● | · | · |

运行 `offline-phrase --waltz` 可生成固定 3/4 的一个小节。在 480 PPQ 下，三个声部从 Source Tick 1440 开始。合并后的 Core 包含三个旋律音符、两个贝斯音符和九个鼓点。编辑并重新打开只包含 Score 的 OSTFP 后，Core 的字节完全一致。

向任一小节序列示例传入 `examples/sdk/phrase-two-bars-waltz.ostf` 可生成两个 3/4 小节。C 和 F 和弦分别从 Source Tick 0 和 1440 开始。小节编号保留，输出六个旋律音符、四个贝斯音符和 18 个鼓点。在 48 kHz 的有音高声部试听中，第二小节从第 77143 帧开始，总长为 154286 个立体声帧。257 帧和 4096 帧分块生成的 WAV 完全一致。 [3/4 Core](../examples/sdk/phrase-two-bars-waltz.ostf)

向序列示例传入 `examples/sdk/phrase-two-bars-six-eight.ostf`，并在试听时使用 `--drum-cues`。在 120 BPM 和 48 kHz 下，主旋律和贝斯在第 0、36000、72000 和 108000 帧同时响起。两个小节包含四个主旋律音符、四个贝斯音符和十六个鼓点。独立渲染器以 257 帧和 4096 帧分块输出三秒立体声 WAV，文件字节完全一致。 [6/8 Core](../examples/sdk/phrase-two-bars-six-eight.ostf)

<a id="audition-three-parts-with-drums"></a>

### 试听三个鼓组槽位

在 `preview-generated-phrase.py` 中加入 `--drum-cues`，并用 `--voice-pool 4 4096` 渲染。试听程序分别将 `bd`、`sd`、`hh` 映射到 55、180、1600 Hz 的提示音。Core 保留 Sound Slot ID。在两个 3/4 小节中，六个旋律音符、四个贝斯音符及 18 个鼓点以 257 帧或 4096 帧分块渲染，所得 WAV 完全一致。 [Preview script](../examples/sdk/preview-generated-phrase.py)

<a name="compose-four-bars-offline"></a>

## 离线编配四个小节

3/4 Core 模板的三条轨道各有四个空片段。Harmony 提出四个和弦，应用确认后写入新的 Core，再将各和弦的根音和 Source Tick 交给 Melody、Bass 和 Rhythm。四小节全部通过范围和片段检查后才输出完整 Core。

```mermaid
flowchart LR
    Template["Core · 空片段"] --> Harmony["生成并核对和弦"]
    Harmony --> Phrase["逐个和弦应用乐句"]
    Phrase --> Core["Core · 编配后的四小节"]
```

```sh
node examples/sdk/compose-offline.mjs > composed.ostf
python examples/sdk/compose-offline.py --seed 4 --ending plagal > seeded.ostf
```

默认进行是 C–F–G–C。指定 `--seed 4 --ending plagal` 得到 C–Dm–F–C。三条轨道包含 12 个旋律音符、8 个贝斯音符和 36 个鼓点。 [Core 模板](../examples/sdk/composition-four-bars.ostf)

图中四个和弦和三条轨道均从生成的两个 Core 读取。金色标出了第 2 和第 3 小节的和弦变化。鼓组节奏保持一致。

![默认与指定种子生成的四小节和弦、旋律、贝斯和鼓点对比](images/compose-offline-four-bars.svg)

```sh
python examples/sdk/draw-composed-bars.py composed.ostf seeded.ostf compose-offline-four-bars.svg
```


使用 `--key Db --ending plagal` 得到 Db–Bbm–Gb–Db，或使用 `--key E --mode minor --ending plagal` 得到 Em–C–Am–Em。应用在选择 MIDI 音高时使用和弦根音记录的半音变化。输入声明了调性时，会在编辑前核对。

使用同一编配比较声音时，分别以 `--mode minor` 和 `--mode harmonic-minor` 运行任一 `compose-offline` 示例。两者的默认主音都是 A。第 3 小节的 Em 会变为 E，主旋律第二个音从 G4（MIDI 67）升为 G♯4（68）。贝斯与鼓的音符相同。独立 DSP 在 48 kHz 下生成的试听音频只在该音符覆盖的采样帧 180002 至 205712 之间存在差异。


<a name="compose-after-an-intro"></a>

传入准备好的 `.ostfp`，可在现有项目中编排四小节。四小节全部成功后，示例会将完整的 OSTFP 写入标准输出。它使用 SDK 的 Harmony 和 Phrase 局部编辑，将兼容的 Production 路由重新绑定到更新后的 Score，并保留附件字节。该示例最多支持 32 个成员，ZIP 和解压后的数据总量分别限制为 64 KiB。

使用 `--output` 将完成的 Core 或 OSTFP 写入新路径。示例会拒绝覆盖已有文件。生成的文件可直接传入乐句试听命令。

```sh
python examples/sdk/compose-offline.py prepared.ostfp --output arranged.ostfp
```

路由回归测试对准备好的 6/8 OSTFP 作曲，重新打开 Score 与 Production 文档并检查路由和附件是否保留。分别从生成的 OSTFP 和独立 Core 试听带鼓点提示的第 2 小节，逐字节核对 PCM24 WAV。

### 在已有前奏之后生成四小节

示例的第 1 小节已有 G 和弦与主旋律音符。在 3/4 拍、480 PPQ 下，从第 2 小节开头的 Source Tick 1440 开始生成。第 2 至 5 小节写入 C–F–G–C，前奏和弦与音符保持原样。选定的小节边界之后必须有四个已准备好的小节。若目标范围已有和弦，或起点位于小节内部，则不输出乐曲文件。

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-with-intro.ostf --start-tick 1440 > after-intro.ostf
python examples/sdk/preview-generated-phrase.py after-intro.ostf after-intro.json --start-bar 2 --bars 4 --drum-cues
```

用下文的同一个独立渲染器试听第 2 至 5 小节。48 kHz、112 BPM 下，该选段共输出 308,571 个立体声帧。 [带前奏的 Core](../examples/sdk/composition-with-intro.ostf)

### 在 4/4 前奏后生成四个 6/8 小节

模板采用 480 PPQ。4/4 前奏在 Source Tick 1920 结束，随后是四个 6/8 小节，从 Tick 7680 起切换到 3/4。此示例使用固定种子，在 Tick 1920、3360、4800 和 6240 放置 C、Dm、F 和 C。每小节包含两个主旋律音符、两个贝斯音符和八次鼓击。保存后的乐曲保留前奏的和弦与音符、尾奏段落及三处拍号设置。 [含拍号变化的 Core 模板](../examples/sdk/composition-mixed-meter.ostf)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-mixed-meter.ostf --start-tick 1920 --seed 4 --ending plagal --output mixed-meter.ostf
```

试听保存的 `mixed-meter.ostf` 时，选择第 2 至第 5 小节。指定 Source Tick 1920 至 7680 也会选中相同的 96 个事件。在 Windows 上，直接渲染 Core 与通过本地 MCP 渲染包含同一 Core 的 OSTFP，得到完全相同的 308,571 帧、48 kHz 立体声 PCM24。波形标记数据将 6/8 放在第 0 帧。下一处 3/4 拍号始于试听区间不包含的终点。

```sh
python examples/sdk/preview-generated-phrase.py mixed-meter.ostf mixed-meter.json --start-bar 2 --bars 4 --drum-cues --include-score-clock
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY mixed-meter.json mixed-meter.wav --block-frames 4096 --voice-pool 4 65536 --sample-bits 24
```

要绘制同一选段的波形，请将当前的原生 WAV 检查工具传给本地 MCP 示例。起始标记在第 0 帧显示 6/8，结束标记位于试听区间终点第 308,571 帧。

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --start-bar 2 --bars 4 --drum-cues --sample-bits 24 --include-score-clock --measure-with WAV_INSPECTOR --measure-window-frames 24000 --measurement-svg mixed-meter.svg
```

<a id="prepare-portable-gain-events"></a>

### 从已保存的工程准备 Portable DSP 增益事件

Production 自动化轨指向设备 `lead-gain` 和处理图参数 `level`。处理图将归一化值映射到 0.25 至 1 的线性增益。示例读取已绑定的文档，沿用片段起点的值，并把后续 Source Tick 换算为片段内音频帧。

```mermaid
flowchart LR
    L["Production · deviceId / parameterId"] --> G["Portable DSP · parameters[]"]
    T["Core · tempo / Source Tick"] --> F["initialGain / frame / linearGain"]
    G --> F
    F --> D["Portable DSP C · GainEvent"]
```

[下载示例 OSTFP](../examples/sdk/portable-gain-step.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-step.ostfp lead-gain-envelope --source-ticks 1 10
```

在区间 `[1, 10)` 中，初始增益为 0.25，到第 54 帧切换为 0.625，第 375 帧切换为 1。第 10 Tick 的点位于片段之外。参考测试将计划作为零斜坡的阶跃事件交给已安装的 C 增益平滑器，并比较 Float32 样本。示例覆盖单个增益节点、数值阶跃自动化和连续线性映射。

[线性插值示例](../examples/sdk/portable-gain-linear.ostfp)跨越速度变化调整增益。客户端在速度变化和自动化点处分段，计算各段首末样本的增益，并将帧级事件交给同一个 C 处理器。参考测试将 48 kHz 下的 514 帧与独立按 Source Tick 计算的增益进行对比。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-linear.ostfp lead-gain-envelope --source-ticks 0 11
```

将 JSON 保存为 `gain.json`，连同采样率、声道数和帧数均与计划相符的 WAV，交给[独立 WAV 工具](read/zh/sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav)。

要从斜坡中间开始试听，请将区间改为 `--source-ticks 3 9`。片段的精确起点为 1125/7 帧。计划从增益 0.6875 开始，在片段内第 54 帧应用新速度，第 225 帧应用下一个自动化点。268 帧的参考测试与基于这一精确分数起点计算的增益进行对比。先舍入起点会改变采样值。

将 268 帧计划保存到 `gain.json`，并和长度匹配的 48 kHz 立体声 WAV 一起交给外部工具。测量或保存本地帧 `[48, 60)` 可查看第 54 帧的速度变化。帧位置从导出片段的起点算起。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json --start-frame 48 --frame-count 12 --frames-per-window 5
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav excerpt.wav --gain-plan gain.json --start-frame 48 --frame-count 12
```

在 MCP 中，将导出的 JSON 作为 `gainPlan` 传给 `portable_dsp_wav_preview_gain_plan` 或 `portable_dsp_wav_gain_plan`，并指定 `startFrame: 48` 和 `frameCount: 12`。参考测试在单独的适配器目录中打开 WAV，并将三个预览区间及写出的 PCM24 片段与完整渲染结果比较。

发行测试将这个示例保存为 `portable-dsp-gain-excerpt-*`。归档包含计划、输入 WAV、完整渲染及片段 WAV、MCP 报告和 `input-identities.json`。`capture.json` 记录每个文件的 SHA-256。解压到 `capture` 后，可运行以下命令复现片段。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY capture/source.wav replay.wav --gain-plan capture/gain-plan.json --start-frame 48 --frame-count 12 --expected-input-identities capture/input-identities.json --reject-clipping
```

使用 `verify_gain_excerpt.py` 核对归档文件，并从保存的音频重新计算预览电平。指定 `--library` 时还会复现预览并逐字节比较 WAV。

```sh
python -S sdk/portable-dsp/examples/c-api/verify_gain_excerpt.py capture --library SHARED_LIBRARY
```

<a id="audition-a-track-with-its-saved-gain-lane"></a>

### 试听应用已保存增益曲线的轨道

从同一个 OSTFP 示例渲染两次主旋律轨道。第一条命令输出干声，第二条应用保存在该轨道设备中的增益曲线。项目内容保持原样。此示例只应用一级增益处理，完整的 Production Session 混音由宿主负责。添加 `--describe-output` 可查看增益计划而无需写入 WAV。 [OSTFP 示例](../examples/sdk/portable-gain-audition.ostfp)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-dry.wav --source-ticks 0 1920 --part lead --sample-bits 24
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-wet.wav --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope
```

应用已保存的增益曲线时，试听客户端会在渲染前通过本地 MCP 发现增益测量功能。客户端向写入程序传递预览中的原始 WAV、增益计划和帧区间标识。savedGainPreview 包含处理前后的峰值和均方根以及用于核对的输入标识。

仅预览模式通过本地 MCP 返回峰值和均方根。运行时省略输出路径。指定窗口长度后，报告按试听音频中的帧位置列出各窗口，末尾不足时会返回较短窗口。命令使用临时的未处理 WAV，且不会保存 WAV。截止频率计划也可用相同方式测量。

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --preview-effect --measure-window-frames 6000
```

<a id="compare-a-tracks-saved-gain-levels"></a>

### 比较应用已保存增益前后的电平

测量同一次主旋律渲染应用增益曲线前后的电平。柱形表示峰值，折线表示 RMS，测量窗口各为 6,000 帧。上图标记 Score 时间位置，下图标记增益事件的实际采样帧。将指针移到 SVG 的标记上即可查看精确帧号。本例中两个声道在完整区间内的 RMS 均从 0.128 降到 0.087。

![比较主旋律轨道应用已保存增益前后的峰值和 RMS](images/lead-saved-gain-comparison.svg)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --measure-with WAV_TOOL --measure-window-frames 6000 --measurement-svg lead-gain.svg --include-score-clock
```

<a id="apply-saved-gain-to-an-audio-region"></a>

### 对录音片段应用已保存的增益

此 OSTFP 将同一个立体声 WAV 绑定到两个 Audio Region。选择 `recording-track-clip`，即可使用其通道上的 `lead-gain-envelope` 处理裁剪片段，输出 750 帧 PCM16 WAV。输出的第 0 帧取自录音素材的第 3 帧，对应 Score 时间线的第 375 帧。增益在片段中点从 0.25 变为 1.0，对应输出第 375 帧和时间线第 750 帧。

```mermaid
flowchart LR
    source["绑定的录音 · 从素材第 3 帧开始"] --> clip["所选音频片段 · 时间线第 375–1125 帧"]
    clip --> lane["所属音频轨道 · 已保存的增益曲线"]
    lane --> output["输出 WAV · 750 帧"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-region.ostfp lead-gain-envelope --audio-region-id recording-track-clip --library SHARED_LIBRARY --output-wav recording-with-gain.wav
```

此单效果试听支持与 DSP 图采样率及声道数一致并应用已保存的片段增益和淡化的原生 PCM16 和 PCM24 Audio Region。完整混音和其他效果由宿主渲染。OSTFP 及绑定的录音保持原样。 [打开 OSTFP 示例](../examples/sdk/portable-gain-audio-region.ostfp)

**非整数帧位置。** 第二个示例的片段从 Score 的第 `3000/7` 帧开始。首个输出样本对应第 `429` 帧，在已保存裁剪的起点之后 `3/7` 帧处对录音做插值。示例在裁剪末尾保持最后一个样本的值，并在同一整数帧网格上计算增益。将上方命令中的 OSTFP 换成此示例即可重现。 [非整数帧位置示例](../examples/sdk/portable-gain-fractional-region.ostfp)

**片段内部的速度变化** 第三个示例在 Source Tick 上使用同一条线性增益曲线。速度在 Tick 4 从 112 BPM 提高到 140 BPM，因此变化后每个 Tick 的相同增益变化占用更少的采样。WAV 共 375 帧，新速度生效的首帧对应 Score 第 215 帧和输出第 161 帧。 [含速度变化的示例](../examples/sdk/portable-gain-region-tempo-change.ostfp)

<a id="export-part-of-a-native-audio-region"></a>

### 导出片段的一部分

添加 `--source-ticks START END` 可导出所选 Audio Region 内左闭右开的区间。含速度变化的示例中，`[3, 8)` 输出 225 帧。从录音素材第 110 帧加上原片段 `3/7` 帧的插值相位开始读取，结果与完整片段 WAV 的第 107 到 331 帧一致。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-tempo-change.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-ticks-3-8.wav
```

<a id="apply-the-recorded-clip-level-before-the-device"></a>

### 先应用片段增益，再进行设备处理

示例将 `gainDb` 保存在 Audio Region 中，并将另一条增益曲线保存在轨道设备中。处理时先对录音插值，应用片段的 +6.02 dB，再运行设备增益。两个增益阶段之间以浮点数保留超过满量程的信号，写入 WAV 时才应用 PCM 限幅。 [下载片段增益示例](../examples/sdk/portable-gain-region-level.ostfp)

```mermaid
flowchart LR
    crop["读取并插值裁剪范围"] --> trim["Audio Region 的 gainDb"]
    trim --> device["轨道设备的增益曲线"]
    device --> wav["写入 PCM WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-level.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-clip-level.wav
```

<a id="keep-clip-fades-when-exporting-a-selection"></a>

### 导出选区时保留原始淡化

此示例按原片段的 Source Tick 时钟，将 `fadeInTicks` 和 `fadeOutTicks` 作为线性幅度包络应用于设备增益之前。片段范围为 `[1, 9)`。淡入从 Tick 1 到 5，并经过 Tick 4 的速度变化。淡出从 Tick 6 开始，在不包含的结束位置 Tick 9 降为零。导出 `[3, 8)` 时，起点和终点分别位于原淡入与淡出期间。 [带已保存淡化的片段示例](../examples/sdk/portable-gain-region-fades.ostfp)

```mermaid
flowchart LR
    fadeIn["淡入 · Tick 1–5"] --> level["片段设定电平 · Tick 5–6"] --> fadeOut["淡出 · Tick 6–9"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-fades.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-fades.wav
```

<a id="stop-at-the-earlier-native-clip-endpoint"></a>

### 在片段或素材较早结束的位置停止

原生片段按录音原速播放。WAV 在已保存时间线的结束位置与绑定素材裁剪的结束位置之间，取较早者停止。选区超出素材时也在同一位置停止。淡化仍以原片段为基准。结果分别提供实际输出结束位置、声明的片段结束位置以及素材裁剪的结束位置。

| 先到达的结束位置 | 导出帧数 | 示例 |
| --- | ---: | --- |
| 时间线 | 696 | [OSTFP](../examples/sdk/portable-gain-region-short-timeline.ostfp) |
| 素材裁剪 | 750 | [OSTFP](../examples/sdk/portable-gain-region-short-crop.ostfp) |

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-short-crop.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 21 23 --library SHARED_LIBRARY --output-wav recording-to-source-end.wav
```

<a id="mix-native-clips-before-the-track-device"></a>

### 先混合原生片段，再处理轨道设备

使用 Production 音频轨道的通道 ID，即可将所选范围试听为 PCM24。示例按原始素材位置读取各个有效片段，应用已保存的电平和淡化，以浮点数混合后再处理保存的轨道设备增益。所选范围中的静音得以保留，包括重叠段之后的 375 帧空隙。这是普通原生片段的推子前试听。Take Groups、Audio Model、其他设备和下游路由由 DAW 负责。 [打开音频轨道示例](../examples/sdk/portable-gain-audio-track-mix.ostfp)

```mermaid
flowchart LR
    a["片段 A · 已保存电平"] --> mix["浮点混合 · 空隙保持静音"]
    b["片段 B · 已保存淡化"] --> mix
    mix --> device["已保存的设备增益"] --> output["PCM24 WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-mix.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --library SHARED_LIBRARY --output-wav recording-track.wav
```

<a id="listen-after-the-saved-fader-and-pan"></a>

### 试听应用已保存推子和声像后的输出

添加 `--post-fader`，即可在设备处理之后应用音频轨道保存的推子增益与声像。默认导出为推子前信号。立体声试听采用线性平衡。本例中，−6.02 dB 的推子使左右声道减半，+0.5 的声像再将左声道减半。因此，相对设备输出，左声道为四分之一，右声道为二分之一。PCM 限幅在写入 WAV 时应用。 [推子和声像示例](../examples/sdk/portable-gain-audio-track-controls.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-controls.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --post-fader --library SHARED_LIBRARY --output-wav recording-post-fader.wav
```

<a id="follow-saved-track-automation"></a>

### 应用已保存的轨道自动化

推子后试听按原始 Score 时钟计算所选音频轨道的增益、声像和静音轨道。增益以 dB 插值，声像以数值平衡插值，静音逐点切换。本例在 Tick 4 从 112 BPM 切换至 140 BPM。开始时静音，Tick 2 发声，Tick 7 静音，Tick 8 恢复发声。推子前导出仍提供设备的直接输出。 [自动化示例](../examples/sdk/portable-gain-audio-track-automation.ostfp)

```mermaid
flowchart LR
    device["轨道设备输出"] --> controls["已保存的增益和声像"] --> mute["已保存的静音"] --> wav["WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-automation.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --post-fader --library SHARED_LIBRARY --output-wav recording-automated.wav
```

<a id="preview-a-saved-send-at-the-bus-input"></a>

### 在总线输入处试听已保存的发送

`--send-id` 选择音频轨道上保存的发送。命令使用保存的推子前或推子后取样点、发送增益和启用自动化，以及源轨道静音。示例的直接输出通往 `master`，另一路发送通往 `cue-bus`。`cue-pre` 从推子前取样，`cue-post` 从增益与声像处理之后取样，禁用的 `cue-off` 导出静音。WAV 只包含所选发送对总线输入的贡献。 [已保存发送示例](../examples/sdk/portable-gain-audio-track-sends.ostfp)

```mermaid
flowchart LR
    device["设备输出"] --> fader["轨道推子与声像"] --> direct["直接输出 · master"]
    device -->|preFader| send["所选发送 · 增益、启用及源静音"]
    fader -->|postFader| send
    send --> bus["总线输入 · cue-bus"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-id cue-pre --library SHARED_LIBRARY --output-wav cue-bus-input.wav
```

<a id="combine-sends-at-one-bus-input"></a>

### 在同一个总线输入处合并轨道发送

使用 `--send-bus-id` 可合并此音频轨道发往所选总线的已保存发送。示例中，`cue-pre` 和 `cue-post` 在各自的取样点和有效区间贡献信号。禁用的 `cue-off` 贡献为零。命令以浮点数合并共用设备信号的各路增益，只在写入时将总和转换为 PCM24。WAV 包含此轨道对总线输入的贡献。轨道直接输出和总线内部处理属于独立阶段。

```mermaid
flowchart LR
    pre["cue-pre · 推子前"] --> bus["合并 · cue-bus 输入"]
    post["cue-post · 推子后"] --> bus
    off["cue-off · 已禁用"] --> bus
    bus --> wav["一次 PCM24 转换"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-bus-id cue-bus --library SHARED_LIBRARY --output-wav combined-cue-bus-input.wav
```

<a id="mix-sends-from-multiple-audio-tracks"></a>

### 合并多条音频轨道发往同一总线的发送

使用 `--bus-mix-id` 选择总线，再通过 `--bus-source` 指定各源音频轨道及其保存的设备增益曲线。各轨道独立处理设备，再应用保存的发送设置，将结果对齐到 Score 帧网格并以浮点数相加，最后写入一个 PCM24 WAV。导出内容为指定轨道对总线输入的贡献。 [多源总线示例](../examples/sdk/portable-gain-multi-source-bus.ostfp)

```mermaid
flowchart LR
    a["录音轨道 · 第一个增益设备"] -->|发送| mix["对齐的总线输入"]
    b["另一条轨道 · 第二个增益设备"] -->|发送| mix
    mix --> wav["一个 PCM24 WAV"]
    a --> direct["已保存的直接输出 · 推子后"] --> mix
    mix --> device["已保存的总线增益设备"] --> fader["总线电平 · 平衡 · 静音"] --> output["推子后的 PCM24 WAV"]
    mix -.-> fader
    fader --> masterSum["所选总线输出合计"]
    masterSum --> masterDevice["可选的已保存主控增益设备"] --> master["主控增益 · 平衡 · 静音"] --> masterWav["主控贡献 WAV"]
    masterDirect["音频轨直连输出 · 推子后"] --> masterSum
    second["第二条总线的输出"] --> masterSum
    second -.->|已保存的父总线路由| mix
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-multi-source-bus.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --source-ticks 1 100 --library SHARED_LIBRARY --output-wav cue-bus-mix.wav
```

换用 `portable-gain-bus-output.ostfp` 并添加 `--post-fader`，即可试听同一组发送信号经过总线推子、立体声平衡和静音自动化后的效果。总线控制作用于转换成 WAV 前的浮点合计信号。导出位置为总线输出，适用于设备链为空的总线。前一个示例的总线处于静音状态，因此总线输入可听，输出为静音。 [带自动化的总线输出示例](../examples/sdk/portable-gain-bus-output.ostfp)

使用带总线设备的示例，并在同一命令中加入 `--bus-gain-lane cue-envelope`。发送信号先合计，再由一个 Portable DSP 增益设备处理，WAV 导出设备处理后的信号。加入 `--post-fader` 可继续应用总线推子、平衡和静音。所选总线只包含这一个设备，设备的采样率和声道数须与发送信号一致。 [总线设备示例](../examples/sdk/portable-gain-bus-device.ostfp)

要纳入已保存的直接输出，可改用直接路由示例并加入 `--bus-direct-source recording-track lead-gain-envelope`。它在音频轨推子、平衡和静音之后取出信号，并检查已保存的输出是否指向选定总线。为同一轨道指定两种选项时，轨道增益设备只处理一次，然后合计直接输出与发送信号。 [直接输出与发送示例](../examples/sdk/portable-gain-bus-direct.ostfp)

如需在主控输出试听所选总线的贡献，请使用主控示例和上面的发送、直接输出及总线增益选项，并以 `--master-output` 替换 `--post-fader`。命令沿已保存的总线直接输出连接到主控，并在同一乐曲时间轴上应用主控的增益、立体声平衡和静音。WAV 仅包含所选总线的信号。此命令要求主控声道数与总线匹配，并使用空的设备链。 [总线至主控示例](../examples/sdk/portable-gain-bus-master.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-bus-master.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --bus-direct-source recording-track lead-gain-envelope --bus-gain-lane cue-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav selected-bus-master.wav
```

混合两条总线时，使用 `--master-bus-source` 或 `--master-bus-direct-source` 为每条路由选择总线和音频轨。使用 `--master-bus-gain-lane` 为各总线指定已保存的增益设备。同一帧网格上的总线处理结果先合计，再应用主控设置并导出 PCM24。 [双总线示例](../examples/sdk/portable-gain-master-two-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-two-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav two-buses-master.wav
```

在嵌套示例中，return 总线通过已保存的输出送入 cue 总线。主控试听沿这条路由，把子总线的输出与 cue 总线选定的本地输入相加，再应用 cue 总线设备和推子，最后送入主控。 [嵌套总线示例](../examples/sdk/portable-gain-nested-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-nested-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav nested-buses-master.wav
```

在主控设备示例中指定 `--master-gain-lane master-envelope`。选中的总线输出先以浮点数合计，再通过一个已保存的主控增益设备，最后应用主控推子、立体声平衡和静音。设备与混音使用同一帧网格和声道数。 [主控设备示例](../examples/sdk/portable-gain-master-device.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-device.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-source parallel-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-device.wav
```

在该示例中添加 `--master-track-source other-track secondary-envelope`，即可在总线发送之外加入轨道保存的主控直连输出。直连信号包含轨道推子、立体声平衡和静音设置。若只试听直连，请保留轨道选项并省略总线输入和增益选项。

若轨道的设备链为空，请用 `-` 代替增益轨道 ID，并用 `--native-sample-rate` 指定原始 WAV 的采样率。试听会应用已保存的片段电平、淡化和混音路由，不做重采样。示例将无设备轨道的直连和发送信号与另一条使用已保存增益设备的轨道混合。 [无设备轨道示例](../examples/sdk/portable-gain-master-native-track.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-native-track.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-source parallel-bus other-track - --master-track-source other-track - --native-sample-rate 48000 --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-native-track.wav
```

如果选中的轨道、总线和主控的设备链都为空，可以省略 `--library`。此示例包含 Core 乐曲、Production Session 和音频素材。即使没有 Portable DSP 文档或共享库，也会应用已保存的片段与混音设置。 [仅含 Production Session 的示例](../examples/sdk/portable-gain-production-only.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --output-wav production-only-master.wav
```

选择试听路径前，使用 `--list-mixer-routes` 查看已保存的输出、发送 ID、增益轨道及通往主控的候选路径。每条路径提供 `sourceArguments` 及所需的 `mixerArguments`。组合路径时，每个共用混音选项只传一次。另行选择 Source Tick 区间与原始采样率，导出时核查该区间的实际片段和帧网格。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --list-mixer-routes
```

要在写出前检查所选区间，请在轨道、总线或主控试听中用 `--check-mix` 替换 `--output-wav FILE`。它与渲染使用相同的片段位置、PCM 范围、采样率、声道数和路由检查。混音使用增益设备时，请指定相同的库以便检查初始化。JSON 返回计划帧数和设备数量，音频处理与 WAV 写入在渲染时完成。

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --check-mix
```

每条选定轨道的 `clipSpans` 提供片段的放置范围 `timelineFrameRange` 和实际读取的 WAV 范围 `wavFrameRange`，后者包含插值需要的邻帧。两个范围均从零计数且不含结束帧。`firstWavFramePosition` 用分数字符串记录精确起始位置。静音片段或没有可用帧的片段有独立状态，`uncoveredTimelineFrameRanges` 标出混音处理前没有片段覆盖的区间。

`mutedTimelineFrameRanges` 标记所选路由受到通道静音影响的区间，包括推子前发送的源通道。`disabledTimelineFrameRanges` 标记发送本身关闭的区间。两者与 `clipSpans` 使用同一帧网格，从零计数且不含结束帧。已开启的路由仍可能因片段空隙、电平为零或上游静音而没有声音。

`possibleSources` 将片段覆盖区间与所选路径上的静音和发送开关合并。`channelPath` 标识路由，发送还带有 `sendId`。`timelineFrameRanges` 给出片段可能到达所选试听点的半开区间。空列表表示此路由没有符合条件的帧。符合条件的区间仍可能因采样内容或增益而无声。

导出轨道、总线或主控 WAV 时加入 `--measure-output`，即可在 `pcmMeasurement` 中查看实际写入的 PCM。报告各声道的绝对整数峰值、所有声道均为零的帧数，以及从首个到末个非零帧的半开范围。范围内部可以有静音间隔。全段静音时，范围为 `null`。

启用 `--measure-output` 后，`sourceRangeComparison` 会合并所选路径的可能输入区间，并与实际写出的 PCM 对照。它统计区间内外的非零帧，以及区间内所有声道为零的帧数。区间由片段和路由设置推导，帧数则来自量化样本。

`audioResult.wavIdentity` 记录完整 WAV 的 SHA-256 和字节数，涵盖 RIFF 头及填充字节。复制文件后可比对这两个值，确认测量报告仍与文件对应。导出程序在将已完成的 WAV 放到指定位置前，分块读取并计算哈希。

无需打开源工程即可验证副本。运行 `python examples/sdk/mixer_output_measurement.py measurement.json production-only-master.wav`，使用启用测量时输出的 JSON。程序会核对文件身份、WAV 元数据以及报告区间内外的 PCM 统计。重新推导路由可达区间时需要源工程。

外部应用可运行 `python examples/sdk/mixer_output_measurement.py --describe` 获取参数顺序及输入和成功结果的 JSON Schema。查询时无需打开文件。验证会读取两个输入文件，并将 JSON 写到标准输出。验证失败时返回非零退出码，并将诊断写到标准错误。

可选的 MCP stdio 适配器将校验功能公开为 `ostf_verify_mixer_wav_measurement`。安装 Portable DSP 锁定的 MCP 依赖后，可在客户端设置启动命令 `python examples/sdk/mixer_output_measurement_mcp.py measurement.json production-only-master.wav`。两个文件均由本地操作者在启动时选择。工具以 `{}` 为输入，并返回与命令行相同的结构化结果。校验不一致时返回 `verification_failed`。 [可选依赖](../sdk/portable-dsp/examples/standalone/requirements-mcp.txt)

如需在同一个 MCP 连接中使用多组导出结果，可在启动命令中重复指定 `--pair ID REPORT WAV`，例如 `--pair track track.json track.wav --pair master master.json master.wav`。工具查询会列出 `pairId` 的可选值。传入 `{"pairId":"master"}` 即可校验对应的报告和 WAV。文件路径由本地启动配置管理。

`verification_failed` 结果包含 `reason`。`report_invalid` 表示报告无效，`wav_identity_mismatch` 表示文件身份不符，`wav_metadata_mismatch` 表示采样率、声道数、位深或帧数不符。`pcm_measurement_mismatch` 与 `source_range_comparison_mismatch` 分别标识不一致的统计项。`wav_invalid` 表示音频不可读取或不受支持，`wav_changed` 表示读取过程中检测到变化。

<a id="compare-a-filter-scheduled-in-score-time"></a>

### 按乐曲位置设置滤波并比较效果

将以下内容保存为 `cutoffs.json`。截止频率作用于整个试听混音。每次变化使用绝对 Source Tick，客户端根据速度图换算为相对片段起点的帧。

```json
{"cutoffHz":12000,"changes":[{"sourceTick":1920,"cutoffHz":100},{"sourceTick":3361,"cutoffHz":40}]}
```

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --source-ticks 0 7680 --drum-cues --sample-bits 24 --measure-with WAV_INSPECTOR --measure-window-frames 24000 --low-pass-plan cutoffs.json --measurement-svg mixed-meter-cutoffs.svg
```

第 1920 Tick 进入 6/8 拍，且第一次截止频率切换也发生在第 102857 帧。第 3361 Tick 四舍五入到第 180054 帧。上方面板标记乐曲位置，下方面板标记截止频率。JSON 输出包含 `lowPassPlan` 和峰值与 RMS 实测对比。

![按乐曲位置设置滤波并比较效果](images/phrase-mixed-meter-cutoffs.svg)

<a id="save-the-filtered-audition-as-a-wav"></a>

#### 将滤波后的试听保存为 WAV

使用同一个 `cutoffs.json`，为 WAV 指定一个新路径。命令按所选位深保存滤波后的 PCM，并保护已有文件。JSON 会返回已保存的 WAV 文件名和已换算帧位置的 `lowPassPlan`。添加 `--describe-output` 可在渲染前查看所选片段、WAV 格式和帧位置。

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf mixed-meter-filtered.wav --source-ticks 0 7680 --drum-cues --sample-bits 24 --low-pass-plan cutoffs.json
```

客户端同时发现截止频率计划的渲染和预览能力。它通过本地 MCP 测量试听音频，再将 WAV、截止频率计划和帧区间的标识传给写入程序。lowPassPreview 包含滤波前后的峰值和均方根。仅查询输出格式时会检查功能而不生成音频。旧版库仍可保存未滤波的试听文件。

若其他进程在渲染期间创建了目标文件，导出会报告冲突并保留该进程写入的 WAV。

客户端先减去片段起始时间，再舍入到最近的采样帧。恰好位于中点时选择偶数帧，例如 2.5 舍入为 2，7.5 舍入为 8。如果两个变更映射到同一帧，诊断会列出两个 Source Tick 和对应帧。舍入到片段排他结束帧的变更也会在渲染前被拒绝。

在参考测试中，片段从精确的 5/8 帧位置开始。第 1、4 和 13 Source Tick 的变更分别在片段内第 0、2 和 8 帧生效。如果先对绝对位置舍入，后两次变更会移到第 1 和 7 帧，并生成不同的 PCM。

参考测试还使用从第 1440 Tick 开始的 6/8 拍片段，速度从 120 BPM 变为 90 BPM。以 48 kHz 处理时，第 1799、1800 和 1801 Tick 分别对应第 17950、18000 和 18067 帧。测得的电平与峰值位置同直接指定这些帧号的结果一致。将三次切换各延迟一帧会改变速度边界附近的 RMS。

示例默认使用 `lead`、`bass` 和 `drums` 轨道。若 `lead-1` 等首选片段已启用、为空且覆盖整个目标小节，则选用该片段。首选片段不可用时，只在同一轨道恰有一个合格片段时选用它。若存在多个候选，需先明确目标。如果所选轨道在目标小节内已有音符，则停止生成。若片段比小节提前 120 个 tick 开始，首个生成音符保存在片段内第 120 个 tick。

如果有多个准备好的片段，可用 `--clip-map clips.json` 选择。键为 `lead`、`bass`、`drums`，每个指定声部按小节顺序提供四个片段 ID。某小节由程序自动选择时填 `null`。显式指定的片段仍须已启用、为空并覆盖整小节。

如果同一声部的两个小节指定了相同的片段 ID，示例会在作曲前报告声部、片段 ID 和两个小节编号。

小节自动选择片段时，会保留同一声部中已显式分配给后续小节的片段。如果所有符合条件的片段均已预留，示例会报告当前小节及轨道 ID，并停止输出。

运行 `python examples/sdk/compose-offline.py template.ostfp --list-clips`，可查看每小节的 Source Tick 范围和所选轨道上符合条件的片段 ID。JavaScript 示例接受相同选项。默认片段不在候选列表中时，`preferredClipId` 为 `null`。候选按输入文件的初始状态逐小节列出。片段在某个小节写入音符后，后续小节无法再次使用它。请先查看列表，再指定 `--clip-map` 或 `--output`。

```json
{"lead":["prepared-lead",null,null,null]}
```

要在其他音轨中生成，请通过 `--lead-track`、`--bass-track` 和 `--drum-track` 指定三个不同的 Core 音轨 ID。所选鼓音轨的 `drumKitId` 决定鼓组。使用 `--kick-slot`、`--snare-slot`、`--hat-slot` 指定该鼓组中的三个 Sound Slot ID。未知的槽位或重复音轨 ID 会使程序在输出乐曲前停止。试听自定义映射时，将相同的六个 ID 选项传给 `preview-generated-phrase.py` 或 `render-phrase-excerpt-mcp.py`。指定 `--drum-cues` 或 `--part drums` 即可听到映射的鼓提示音。结果会报告实际音轨 ID，Portable DSP 只接收转换后的音符程序。

<a name="audition-four-composed-bars"></a>

## 试听生成的四个小节

使用 `--bars 4 --drum-cues` 将音符程序送给独立四声部渲染器。12 个旋律音符、8 个贝斯音符和 36 个鼓点提示音共对应 112 个事件。112 BPM、48 kHz 时，四小节从 0、77143、154286 和 231429 帧开始，总长 308571 个立体声帧。默认与指定种子的两个版本各自在两种分块大小下获得完全相同的 WAV 字节。

```sh
python examples/sdk/preview-generated-phrase.py composed.ostf composed.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed.json composed.wav --voice-pool 4 4096
```

<a name="audition-four-bars-in-68"></a>

### 试听四个 6/8 小节

将固定 6/8 模板传入任一作曲示例。480 PPQ 时，每小节占 1440 Source Tick。`--seed 4 --ending plagal` 生成 C–Dm–F–C、八个主旋律音符、八个贝斯音符和 32 个鼓点。在 120 BPM、48 kHz 下，四个小节分别从第 0、72000、144000 和 216000 帧开始。独立渲染器以 257 帧和 4096 帧分块输出六秒立体声 WAV，文件字节完全相同。 [6/8 Core 模板](../examples/sdk/composition-four-bars-six-eight.ostf)

![对照四个固定 6/8 小节中的默认与带种子和弦、主旋律、贝斯和鼓点](images/compose-offline-four-bars-six-eight.svg)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-four-bars-six-eight.ostf --seed 4 --ending plagal > composed-six-eight.ostf
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf composed-six-eight.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed-six-eight.json composed-six-eight.wav --voice-pool 4 4096
```

使用 `--start-bar 2 --bars 1` 可以只试听第 2 小节。小节从 Source Tick 0 开始计数，与界面显示的小节编号无关。试听从所选小节的第 0 个采样开始，并保留片段内的速度变化。跨越片段边界的音符会被拒绝，以保留其起音和释放。

```sh
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf second-bar.json --start-bar 2 --bars 1 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY second-bar.json second-bar.wav --voice-pool 4 65536
```

所选小节也可以通过本地 MCP 复音渲染。请在安装了 OSTF SDK 的 Python 环境中安装示例的 MCP 依赖。命令将试听程序交给 Portable DSP，在现有音频目录写入新的 WAV，并返回所选小节和输出帧数。

```sh
python -m pip install -r sdk/portable-dsp/examples/standalone/requirements-mcp.txt
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY composed-six-eight.ostf audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues
```

两种试听命令都可打开 OSTFP 2.0 项目。SDK 验证清单中声明的 Core 和摘要，再将音符、速度和小节号用于正弦波试听。将已审核的 Core 打包后，可在同一命令中传入 `composed-six-eight.ostfp`。示例允许的上限为压缩包和展开数据各 16 MiB、256 个成员以及 64 KiB 的 Core。

如需输出紧凑 PCM24 试听文件，请在 MCP 命令或直接 WAV 渲染器中添加 `--sample-bits 24`。默认格式为 PCM16。两种方式使用相同的小节范围和音符事件。MCP 结果包含 `audioResult.sampleBits: 24`。

在同一个 MCP 试听命令后加上 `--describe-output`，可在渲染前确认所选片段和预期 WAV 格式。JSON 包含 `excerpt` 和 `outputAudio`，报告编码、位深、格式标签、采样率和声道数。查询不会创建或覆盖 WAV 文件。旧适配器使用 `sampleBits` 请求架构，缺少位深选项时采用 PCM16。

如需在不保存试听 WAV 的情况下测量某个声部，省略目标路径并添加 `--measure-with WAV_TOOL`。`WAV_TOOL` 是编译后的 `portable_dsp_wav_gain` 可执行文件。客户端将所选片段渲染为临时 WAV，返回时长 `durationSeconds` 以及各声道的峰值和 RMS 振幅 `inspection.levels`。可使用与保存试听相同的 `--part`、`--note-velocity` 和 `--sample-bits` 选项。

将 `--measure-window-frames 24000` 与 `--measure-with` 一起使用，可在 48 kHz 下按半秒测量。`inspection.windows` 的每项包含起始帧、帧数、各声道的峰值和 RMS，以及峰值所在帧。帧位置以试听片段开头为起点，静音声道的峰值位置为 null。最后一个窗口可能更短。客户端在渲染前检查分析工具公布的窗口数量上限。

添加 `--measurement-svg bass-levels.svg` 可将测量窗口保存为 SVG。柱形表示峰值，线条表示 RMS。示例测量生成的 6/8 乐句第 2 小节贝斯，采样率 48 kHz，每个窗口 9600 帧（0.2 秒）。

![贝斯第 2 小节的峰值柱与 RMS 线](images/phrase-bass-levels.svg)

在按窗口测量时添加 `--compare-score revised.ostf`，可比较同一片段的两个版本。两个 Core 或 OSTFP 输入共用小节和声部选项。采样率、声道数和总帧数必须一致。`comparison` 报告第二次渲染相对第一次的峰值、RMS 和峰值帧差。可选 `--measurement-svg` 使用同一帧轴和振幅尺度显示结果。两个试听 WAV 都是临时文件。

使用 `--compare-score revised.ostf --compare-summary-only --measure-with WAV_TOOL` 可比较整个试听范围的峰值和 RMS。响应包含带版本的 `comparisonSummary`、两次渲染报告和两个片段说明。试听 WAV 为临时文件。需要峰值位置或 SVG 时，请使用分窗测量。 两次试听渲染共用一个本地 MCP 会话。客户端只发现一次复音池，并为每次试听发送独立的程序与输出文件名。

在程序预览或 MCP 试听中添加 `--include-score-clock`，片段摘要会包含 `scoreClock`。它列出 PPQ、每小节 tick 数、采样率，以及起始 Source Tick、区间内各速度变化和结束 Source Tick 对应的精确相对帧位置。`frameNumerator` 和 `frameDenominator` 为十进制字符串。边界间采用线性插值，最后仅舍入一次到最近的样本帧，中间值取偶数。比较时两个曲谱分别提供时钟表，便于在各自速度图中追踪同一音频位置。

与 `--measurement-svg` 一起使用时，同一选项也会在 SVG 上标记 Source Tick 边界。这两次贝斯试听均为 48 kHz、90,000 帧。上方面板在 Tick 1,800（第 18,000 帧）改变速度，下方面板则在 Tick 2,160（第 36,000 帧）。两者共用音频帧尺度，虚线对应各自曲谱。标签距离较近时，仍可在标记提示中查看 tick 和帧。

![带有各自速度变化标记的贝斯电平实测图](images/phrase-tempo-comparison.svg)

将 `--include-score-clock` 与窗口测量一起使用时，`peakScorePositions` 将各声道的 `sampleFrame` 与曲谱同一位置的 `sourceTickNumerator` 和 `sourceTickDenominator` 配对。静音声道为 null。比较时，`comparedPeakScorePositions` 使用第二个曲谱的速度图及第二次试听实测的峰值。音符发声过程中的峰值可能落在两个整数 Source Tick 之间。

若要使用编曲备注中的显示小节号，请用 `--display-bar` 代替 `--start-bar`。Core 设置 `timeline.barOrigin: 12` 时，`--display-bar 13 --bars 1` 与 `--start-bar 2 --bars 1` 选择相同的音频。直接试听和 MCP 试听都支持此选项。按显示小节号选择时，Core 必须明确指定小节编号起点。

在任一试听命令中使用 `--source-ticks 1440 2880`，即可选取 Core 时间线上的半开区间，乐曲中有拍号变化时也适用。请单独指定这个选项。音频帧位置仍随速度变化计算。请选择能完整包含每个被试听音符的区间边界。

拍号在小节边界变化时，也可以按小节编号选择。在 480 PPQ 下，如果 6/8 拍在 Tick 1440 变为 4/4 拍，`--start-bar 2 --bars 1` 选择从 Tick 1440 到 Tick 3360 的区间，终点不包含在内。如果拍号在小节中途变化，请用 `--source-ticks` 指定区间。

使用 `--include-score-clock` 时，试听区间内的拍号变化记录在 `scoreClock.meterChanges` 中，包含 Source Tick、精确音频帧位置和新拍号。测量 SVG 的标记也会显示拍号。速度和拍号在同一个 Tick 变化时共用一个标记。

在任一试听命令中加上 `--note-velocity`，即可将旋律、贝斯或已启用的鼓点提示音的增益乘以音符保存的 `velocity / 127`。例如，力度为 64 时，增益约为通常的一半。没有保存力度的音符使用通常的增益。音高和发音位置仍沿用乐曲文件中的数值。

只听贝斯时使用 `--part bass`。同时听旋律和鼓点提示音时使用 `--part lead --part drums`。显式选择声部时只用 `--part` 指定声部。两种试听命令均可结合小节选择和可选的力度调整。

如果所选音符在 48 kHz 下的时长为 2,400 帧或更短，试听会把共用释放时间缩短至最短音符的一半并向下取整，同时将起音限制在剩余帧数内。200 帧的音符会使用 100 帧起音和 100 帧释放。少于三帧的音符会报错。两种试听命令对所选声部采用相同的规则。
