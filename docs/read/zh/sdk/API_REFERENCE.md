<a id="ostf-sdk-api-reference"></a>
# SDK 操作约定

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/API_REFERENCE.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/API_REFERENCE.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/API_REFERENCE.md) [![简体中文](../../../images/nav/lang-zh.svg)](API_REFERENCE.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/API_REFERENCE.md)



[生态系统地图和API区域](../../../OVERVIEW.zh.md)

<a id="manage-a-shared-ai-connection"></a>
## 管理共用的 AI 连接

用途 `AiConnectionManager` 应在 DAW、插件宿主或辅助应用的可信控制进程中使用。一个管理器可服务多个调用方，为每个调用方使用独立授权。先获得同意并协商提供方能力。适配器负责认证、网络或本地运行以及 Generation Exchange 消息和产物验证。

| Method | 必需输入与结果 |
| --- | --- |
| `connect` | 传入已授权的客户端、提供方、端点、主体、范围、操作、字节上限、到期时间（Unix 毫秒）和适配器。返回新的本地连接 ID，无音乐数据发送。 |
| `submit` | 调用方、活动连接、已批准的请求 ID、范围 ID、操作与不可变的 [自有字节快照](#byte-and-identity-apis)。返回包含请求 ID、任务 ID、序号与状态的提供方快照。调用方只能提供为此范围和目的地批准的字节。 |
| `disconnect` | 传入连接所有者和连接 ID。撤销本地连接及仍在途中的响应。提供方上的任务可能继续。 |
| `status` | 传入所有者、与原提供方和范围匹配的有效授权连接及已知请求 ID。若任务 ID 已知则一并传入，让适配器定位现有任务。不会再次提交。 |
| `cancel` | 身份输入与 `status`，并使用支持取消的适配器。状态 `cancelled` 可确认取消。其他状态均不表示取消已确认。 |

提供方回调是异步的。TypeScript/JavaScript 的输入字段为 `clientId`, `providerId`, `endpointId`, `principalId`, `scopeId`, `operations`, `maxBytes` 和 `expiresAtMs`。Python 使用相应的 snake_case 字段。 `submit(request)` 接收已批准的请求字段及字节。可选函数 `status(requestId, knownJobId)` 和 `cancel(requestId, knownJobId)` 仅对现有任务操作。适配器在返回规范化快照前必须验证消息身份、调用权限以及错误。若没有任务 ID 就无法定位请求，应报告失败而不重新提交。

任务快照可以包含布尔字段 `cancellationRequested` / `cancellation_requested`。Generation Exchange 适配器返回提供方记录的值。true 表示提供方已记录取消请求。请使用任务状态 `cancelled` 来显示取消已确认。无法确认是否记录取消请求的适配器可以省略此字段。如果取消响应丢失，请使用新的授权重新连接并调用 `status` ，即可读取记录的值，无需重新发出取消请求。 [取消响应丢失示例](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

应用提供已认证的调用方身份，不应将管理器对象直接暴露为插件能力。范围 ID 表示应用定义的工程实例和授权数据范围。管理器检查身份与字节上限。应用准备范围内数据并请求批准。过期、外部、陈旧或冲突的响应以 `SDK.STALE_ARTIFACT`；重复提交返回 `SDK.IDEMPOTENCY_CONFLICT`；适配器未提供的操作返回 `SDK.UNSUPPORTED_FORMAT`。无效请求或响应返回 `SDK.INVALID_ARGUMENT` 或 `SDK.INVALID_STRUCTURE`。状态和任务查询记录保存在管理器生命周期内的内存中。候选字节、持久恢复和提供方认证由相应集成负责。 [草案及示意图](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram) · [模拟提供方示例](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="bind-an-ai-connection-to-generation-exchange"></a>
### 将 AI 连接绑定到 Generation Exchange

用途 `createGenerationExchangeAiAdapter` / `create_generation_exchange_ai_adapter` 为 AI 连接管理器提供一个已检查的 Generation Exchange 1.1 Submit 和一个授权范围。传入 [已检查的 Submit 绑定](#generation-exchange-11-project-artifacts)、消息大小上限、已绑定到认证连接的异步交换回调，以及新消息 ID 的分配函数。范围与已批准的不可变字节必须和已检查的 Submit 完全一致。管理器接收完整的 Submit 消息。操作名称须在协商好的授权内。

适配器只发送一次消息，并检查 Submission、状态和取消响应是否与请求哈希及任务 ID 相符。重连后保留同一适配器查询已接受的任务。取消可能一直处于待确认状态，直到后续状态返回 `cancelled`。取消被拒绝时返回 `SDK.INVALID_ARGUMENT` ；没有任务快照的有效诊断返回 `SDK.UNRESOLVED_RESOURCE`。响应不匹配时返回 `SDK.STALE_ARTIFACT`.

如果尝试 Submit 后本地没有确认记录，可选回调 `recoverSubmission` / `recover_submission` 会在执行以下操作时收到原始 Submit： `status`。返回已保存或重建的 Submission；没有匹配项时返回空结果。使用 `readGenerationProviderSubmission` / `read_generation_provider_submission` 在提供方端查找已持久化的快照，作为重放的 Submission 返回。查找键是已认证的请求者及完全相同的 Submit 字节。该函数只读检查点。客户端对照原消息验证确认响应，确认任务后才允许正常查询或取消。无匹配时返回 `SDK.UNRESOLVED_RESOURCE`。将恢复与正常 Submit 路径分开，避免创建新任务。

提供方认证、准备获准的 OSTFP、候选发布和客户端重启后的恢复由应用或提供方负责。 [可运行的参考提供方](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="resume-an-ai-job-after-restarting-the-client"></a>
### 客户端重启后恢复 AI 任务

传入可选的异步回调 `recordAttempt` / `record_attempt` ，传给 `submit` 用于需要跨重启保留的任务。在返回 true 之前有条件地保存记录。使用客户端 ID 和请求 ID 作为日志唯一键。返回 false 或抛出错误时不会提交。记录包含连接路径、范围、操作和负载的精确标识，不含凭据、连接 ID 或音乐字节。

重启后，为同一连接路径取得新授权并取回获准的原始字节。调用 `resume` ，并传入请求和可信日志记录。适配器须支持只读恢复。范围、主体或负载不同则拒绝。如果找不到任务，请保留待核查状态。使用以下方法重新查询 `status`。请勿自动创建第二个任务。

应用负责可信持久存储、新授权和获准字节的保留。需要防止跨进程重复提交的请求都应使用此日志。 [重启示例](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

在提供方的恢复路由中，根据经过身份验证的授权确定请求者。将 `authorize` 传给提供方的查询函数，以便在读取存储前和返回结果前检查授权。TypeScript/JavaScript 支持异步回调，Python 接收仅限关键字的同步回调。只有返回 true 才继续查询。如果授权过期或被撤销，则返回 `SDK.STALE_ARTIFACT`。传输层必须验证授权范围，并在发送回执前再次确认授权。 [认证恢复示例](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="generate-four-bars-of-harmony-offline"></a>
## 离线生成四小节和声

`generateHarmony` 和 `generate_harmony` 接收单独的 Core 6.0.0 字节、最多 120 个字符的请求 ID、小节对齐的 Source Tick、带明确拼写的主音和字节上限。请求最多可指定 128 个保护区间。选区由同一 3/4、4/4 或 6/8 拍号区间内的四个完整小节组成，每小节放置一个和弦。任一离线 Harmony 示例可加上 `--waltz` 在 960 PPQ 下显示每个和弦占 2880 Source Tick。C 大调的默认方案是 C、F、G、C。可选的 HarmonyProvider 接收调性、PPQ、范围和输入身份，并返回四个自然音级与引擎身份。

若 480 PPQ 的 4/4 前奏后在 Tick 1920 开始 6/8， `--mixed-meter` 会在 1920、3360、4800 和 6240 开始四个和弦。下一个拍号可从不包含在选区的 Tick 7680 开始。选区起点及之前的拍号变化应落在完整小节边界。Provider 接收 6/8 与每小节 1440 tick。应用候选时保留所有速度与拍号声明。

`--six-eight` 示例保存固定 6/8 拍。每个和弦覆盖六个八分音符，960 PPQ 时为 2880 Source Tick。

SDK 将固定 `meter`（`"3/4"`、`"4/4"` 或 `"6/8"`）传给 HarmonyProvider。在 960 PPQ 下，即使 3/4 和 6/8 每小节均为 2880 tick，也可加以区分。旧 SDK 候选可省略 `meter`，如有提供，应用时须与源数据一致。

`materializeHarmonyCandidate` 与 `materialize_harmony_candidate` 重新核对精确输入和授权请求，返回新乐曲数据、原始字节、检查结果和已验证候选。仅修改 `harmony.chords`。受保护区间、区间内已有和弦、无效调或拍号、重复 ID、过期输入及未经复核的 `generation` 或 `extensions` 都会阻止应用。调用方负责发布文件。示例用 `packageScore` 或 `package_score` 打包新 Core 后重新打开。

![960 PPQ 时，C 大调的四个和弦占据 Source Tick 0 到 15360。](../../../images/workshop/zh/offline-harmony.svg)

[JavaScript](../../../../examples/sdk/offline-harmony.mjs) · [Python](../../../../examples/sdk/offline-harmony.py)

可选 `ending` 支持 `tonic`（I）、`dominant`（V）或 `plagal`（IV–I，自然小调为 iv–i）。内置 Provider 在 C 大调返回 C–Am–F–C，在 A 自然小调返回 Am–F–Dm–Am，可用 `--plagal-ending` 试验。SDK 在生成及应用时核对每种 Provider 的必要音级，冲突时返回 `SDK.INVALID_STRUCTURE`。省略时内置配方在 C 大调生成 C–F–G–C，自定义 Provider 可以任一自然音级结束。

将 `seed` 设为 0 到 4294967295 的整数，可为所需终止式选择可重复配方。C 大调中 `--plagal-ending --seed 4` 生成 C–Dm–F–C。内置带种子配方的引擎版本为 `2`。SDK 向自定义 Provider 传递种子，并在准备采纳候选时核对种子。生成的和弦保存到现有 Core 字段。

| 请求 | C 大调内置和弦进行 | 用途 |
| --- | --- | --- |
| `ending: "tonic"` | C · F · G · C | 结束乐句 |
| `ending: "dominant"` | C · Am · Dm · G | 引向下一乐句 |

加入 `--dominant-ending` 可显示最后一个和弦导向 C 的进行及各和弦的 Source Tick 位置。

`mode: "minor"` 使用自然小调，`mode: "harmonic-minor"` 将第七级升高。两者使用拼写的主音并保留已写入的小调。相交的 Harmony Scale 须匹配所选音程。`--minor --dominant-ending` 生成 Am–F–Bdim–Em；`--harmonic-minor --dominant-ending` 生成 Am–F–Bdim–E。

要把已批准候选应用到含 Core 6.0 的 OSTFP 2.0，将 ZIP 字节、SHA-256、字节长度、请求、候选和限额传给 `materializeOstfpHarmonyCandidate` 或 `materialize_ostfp_harmony_candidate`。SDK 核对 ZIP 和乐曲数据的标识，更新乐曲与 Manifest 摘要以及兼容 Production Session 的乐曲引用。附件字节保持不变。过期输入返回 `SDK.STALE_ARTIFACT`；活动 Audio Model 或需要单独复核的配套文档返回 `SDK.UNSUPPORTED_FORMAT`。宿主保存前可检查返回的 `ByteSequence`。

```mermaid
flowchart LR
    ZIP["Original OSTFP SHA-256 + byte length"] --> Score["Update harmony.chords"]
    Candidate["Candidate with source Core identity"] --> Score
    Score --> Pins["Refresh Production and Manifest hashes"]
    Pins --> New["New OSTFP bytes · same attachments"]
```

两个示例均可用 `--existing-project` 选择[带路由的项目](../../../../examples/sdk/harmony-routing.ostfp)。

<a id="generate-a-melody-in-an-existing-clip"></a>
## 在已有片段中生成旋律

使用 `generateMelody` 或 `generate_melody` 时传入 Core 6.0 字节、已有旋律轨和空片段 ID、小节对齐的 Source Tick、MIDI 根音及字节上限。一个结构化三和弦须覆盖所选的3/4、4/4 或 6/8 小节。内置 Provider 用四分音符演奏根音、三音、五音，4/4 时再演奏三音。自定义 Provider 每拍返回一个 `chordPitches` 索引。3/4 的上下文为 `beatsPerBar: 3`（Python 为 `beats_per_bar`）。任一独立示例都可用 `--waltz`。

使用 `--six-eight` 时，内置 Provider 以两个附点四分音符演奏根音和五音。PPQ 必须为偶数。自定义 Provider 接收 `meter: "6/8"`、`beatsPerBar: 2` 和 `beatTicks`（Python 为 `beats_per_bar`、`beat_ticks`），返回两个音高索引。

`materializeMelodyCandidate` 或 `materialize_melody_candidate` 复核精确输入、所选片段、候选和保护区间，仅在所选 `notes` 添加条目并返回独立 Core。过期 Core 返回 `SDK.STALE_ARTIFACT`；已占用、不受支持或需要复核的片段返回 `SDK.UNSUPPORTED_FORMAT`。示例在 Source 时钟上重新读取生成的音符。

[JavaScript](../../../../examples/sdk/offline-melody.mjs) · [Python](../../../../examples/sdk/offline-melody.py) · [输入与时间示意图](../../../MUSIC_GENERATION_ENGINE.zh.md#first-melody-generator)

从 `melody-routing.ostfp` 内嵌 Core 生成候选，将精确 ZIP 标识、限额、请求和候选传给 `materializeOstfpMelodyCandidate` 或 `materialize_ostfp_melody_candidate`。保存前重新打开新包。SDK 核对两种标识，更新仅含路由的 Production Session 乐曲引用及 Manifest 摘要，逐字节保留附件。Expression、DSP、Audio Model 和插件状态需单独复核。使用 `--existing-project` 运行。[OSTFP 示例](../../../../examples/sdk/melody-routing.ostfp)

<a id="generate-a-bass-phrase-in-an-existing-clip"></a>
## 在已有片段中生成贝司乐句

向 `generateBass` 或 `generate_bass` 传入 Core 6.0、空旋律片段、对齐到3/4、4/4 或 6/8 小节的 Source Tick 及 MIDI 根音。内置 Provider 演奏根音两拍、五音一拍，4/4 再加一拍根音。3/4 上下文为 `beatsPerBar: 3`（Python 为 `beats_per_bar`），要求两个音高索引。自定义 Provider 为每个时槽选择根音或五音。`materializeBassCandidate` 或 `materialize_bass_candidate` 检查原始字节和候选，返回仅改变所选 `notes` 的独立 Core。过期输入、保护和音符重叠的错误与 Melody 相同。

用 `--six-eight` 时贝司以两个附点四分音符演奏根音及五音。PPQ 必须为偶数。自定义 Provider 接收 `meter`、`beatsPerBar: 2` 和 `beatTicks`（Python 为 `beats_per_bar`、`beat_ticks`）。

[JavaScript](../../../../examples/sdk/offline-bass.mjs) · [Python](../../../../examples/sdk/offline-bass.py) · [贝司输入与时间](../../../MUSIC_GENERATION_ENGINE.zh.md#first-bass-generator)

<a id="generate-a-drum-pattern-in-an-existing-clip"></a>
## 在已有片段中生成鼓型

向 `generateRhythm` 或 `generate_rhythm` 提供独立 Core 6.0、鼓轨和空片段 ID、已分配的 `kitId`、三个不同的 Sound Slot ID，以及3/4、4/4 或 6/8 小节起点的 Source Tick。PPQ 必须能被四整除。内置 Provider 生成反拍和八分音符闭镲。自定义 Provider 选择互异的八分音符步进和槽索引（0–2）组合。3/4 上下文为 `beatsPerBar: 3`（Python 为 `beats_per_bar`），步进为 0–5，最多 18 击；4/4 步进为 0–7，最多 24 击。结果使用 `soundSlotId`。`materializeRhythmCandidate` 或 `materialize_rhythm_candidate` 检查原始字节、鼓组、范围及候选，返回独立 Core。

固定 6/8 时，底鼓置于八分音符步进 0，军鼓置于 3，闭镲覆盖六步。Provider 接收 `meter: "6/8"`，使用步进 0–5。可用 `--six-eight` 执行示例。

[JavaScript](../../../../examples/sdk/offline-rhythm.mjs) · [Python](../../../../examples/sdk/offline-rhythm.py) · [节奏网格与输入](../../../MUSIC_GENERATION_ENGINE.zh.md#first-rhythm-generator)

<a id="generate-and-apply-one-three-part-phrase"></a>
## 生成并应用三声部乐句

生成与应用函数的导入路径为 `ostf-sdk-development/generation` 或 `ostf_sdk.generation`。示例使用 Core 读取生成后的音符。

用 `generatePhrase` 或 `generate_phrase` 在同一3/4、4/4 或 6/8 小节的不同轨道上提交三项请求。`--waltz` 重新读出三个旋律音、两个贝司音和九次敲击。每声部有自己的请求 ID，可用 Melody、Bass 或 Rhythm Provider 单独替换。候选将三项结果绑定同一原始 Core。`materializePhraseCandidate` 或 `materialize_phrase_candidate` 核验全部三项，返回一个独立 Core。过期输入、任一声部被拒或输出超限都会停止整个编辑。

独立示例 `--six-eight` 和 `--mixed-meter` 均重新读取两个旋律音符、两个贝斯音符和八次鼓击。PPQ 必须是 4 的倍数。使用 `--mixed-meter` 时，三个声部都从 4/4 前奏之后的 6/8 小节开始，起点为 Source Tick 1920。所选小节须从当前拍号对应的小节线开始。允许在不包含的终点切换拍号，本例的终点为 Tick 3360。

用 `--existing-project` 将候选应用到 `phrase-routing.ostfp`。向 `materializeOstfpPhraseCandidate` 或 `materialize_ostfp_phrase_candidate` 传入原始 ZIP 标识、限额、请求和候选。SDK 核对 Core 与 ZIP，更新 Production 和 Manifest 摘要，返回独立压缩包。三条混音路由和绑定附件均保留。有 Audio Model、Expression、DSP 或插件状态的项目需要单独复核。[OSTFP 示例](../../../../examples/sdk/phrase-routing.ostfp)

用 `--waltz --existing-project` 选择带路由的 3/4 示例。两套 SDK 均重新打开同一个 6219 字节项目，并保留通往主输出的三条路由及绑定附件。[带路由的 3/4 项目](../../../../examples/sdk/phrase-routing-waltz.ostfp)

[JavaScript](../../../../examples/sdk/offline-phrase.mjs) · [Python](../../../../examples/sdk/offline-phrase.py) · [乐句输入与时间](../../../MUSIC_GENERATION_ENGINE.zh.md#first-phrase-generator)

<a id="share-an-external-ostf-session"></a>
## 共享外部 OSTF 会话

用途 `ExternalOstfSession` 应在可信管理器中使用，适用于多个 DAW 扩展需直接查看和更新外部 Core。为各参与者提供单独的订阅和授权范围内的视图。调用方在打开时验证格式，并提供按范围投影的函数和验证目标与范围且保留完整产物的操作处理函数。管理器分配唯一实例 ID，授权参与，并向客户端发送失效或断开通知。

| API | 输入与结果 |
| --- | --- |
| Constructor | 传入唯一会话实例 ID、不可变的已打开产物、同步投影函数及可选的绑定存储写入器。当前修订和已保存修订均从 1 开始。 |
| `join`, `read`, `notice`, `leave` | 管理器分配范围与可信处理函数。采用相同的 Project Sync 快照和通知约定。撤销订阅会终止访问。 |
| `apply` | 明确确认后传入订阅、准确基准修订、唯一提案 ID、操作名和受限字节。操作成功且返回完整修改后的字节后才发布新视图。 |
| `undo`, `redo`, `exportSnapshot` / `export_snapshot` | 撤销与重做发布新修订。导出返回当前确切字节与修订，供显式另存为，且不更改存储目标。 |
| `save`, `savedRevision` / `saved_revision` | 保存会将上次持久化的确切字节和新产物交给绑定的写入器。只有原子条件替换成功才返回 true。失败时保留基准字节与已保存修订。 |
| `close` | 结束会话、撤销订阅并丢弃撤销历史。重新打开需要新的会话 ID。 |

状态保存在单个进程内。Python 调用方串行执行调用。TypeScript/JavaScript 支持异步操作和存储，并在运行时拒绝重叠的状态变更。请在音频回调之外执行 I/O。陈旧修订、已结束的订阅或条件保存失败返回 `SDK.STALE_ARTIFACT`。在当前修订上重放已应用的提案 ID 会返回 `SDK.IDEMPOTENCY_CONFLICT`。未配置条件写入器时返回 `SDK.UNSUPPORTED_FORMAT`。不允许的操作、无变化操作或无撤销历史时返回 `SDK.INVALID_ARGUMENT`。导入或另存为可使用已有文件读写器。更改输出位置时应保留独立文件的资源路径与 OSTFP 绑定。 [约定与示意图](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [可行的例子](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

<a id="reload-a-saved-artifact"></a>
### 重新加载已保存的数据

用途 `reloadSaved` / `reload_saved` 来处理另一写入方已保存新数据且会话没有未保存更改的情况。管理器从同一存储读取并验证数据，同时传入它确认过的会话修订。对于过期或未保存的修订，SDK 返回 `SDK.STALE_ARTIFACT`。适配器负责读取存储并管理存储侧的版本令牌。

数据变化时，将其同时设为工作修订和已保存修订，发布新的授权视图并清除旧的撤销和重做记录。会话没有未保存修改且字节一致时，修订和历史保持不变。重载不会写存储或更改订阅 ID。[图和可运行示例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="discard-local-edits-and-reload"></a>
### 丢弃本地编辑并重新加载

管理器明确确认丢弃已审查的本地修订后，在 TypeScript/JavaScript 使用 `discardAndReloadSaved(expectedRevision, artifact)`，或在 Python 使用 `discard_and_reload_saved(expected_revision, artifact)`。传入当前精确项目修订及从绑定存储验证的数据。替换工作历史时清除撤销和重做，并返回新的已保存修订。即使未保存修订与外部副本字节一致也会替换。管理器只在成功后采纳存储令牌。过期修订返回 `SDK.STALE_ARTIFACT`；参数不是自行拥有的字节序列时返回 `SDK.INVALID_ARGUMENT`。创建视图失败时保留本地编辑和已保存修订。[图和 OSTFP 示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="replace-a-project-sync-subscription"></a>
### 替换 Project Sync 订阅

用途 `replaceSubscription` / `replace_subscription` 来更改参与者的授权读取范围。 `ProjectSyncHost` 和 `ExternalOstfSession` 都接收有效的订阅 ID 和新范围，并返回新订阅及其当前快照。会话管理器还可接收新授权的编辑处理程序。省略这些处理程序时，新订阅仅有读取权限。

替换成功后，丢弃旧客户端视图，并用返回的快照初始化新客户端。旧订阅无法继续读取、轮询通知或应用编辑。如果范围无法识别，则返回 `SDK.INVALID_ARGUMENT` ，旧订阅仍然有效。如果订阅已终止，则返回 `SDK.STALE_ARTIFACT`。如需无论替换结果如何都撤销访问，请显式撤销旧订阅。权限切换不会改变工程修订或已保存修订。 [流程图和示例](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

请用字符串指定范围。传入数组或对象会收到相同的参数无效诊断，原有读取和编辑授权继续有效。

<a id="read-after-a-project-sync-notice"></a>
### 收到 Project Sync 通知后读取

Project Sync 通知是一个包含非空订阅 ID 的对象。当前订阅的通知还必须带有正的安全整数修订号。无效参数会保留当前快照或待处理的读取，并返回 `SDK.INVALID_ARGUMENT`。客户端会忽略其他订阅的通知，以及断开连接后收到的所有通知。 [Project Sync 示例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

读取尚未完成时，向 `ProjectSyncClient.accept` 传入宿主快照。Python 要求 `ProjectSyncSnapshot`，TypeScript 则接收对应的对象。响应封装格式错误，或待处理快照的修订号或视图无效时，返回 `SDK.INVALID_ARGUMENT` 并保留待处理读取。针对其他订阅或修订号早于所需版本的响应返回 false。读取完成或客户端断开后收到的响应也返回 false。

<a id="send-two-channels-to-one-bus"></a>
## 将两个通道发送到同一总线

旋律和录音都发送到同一并行总线。整个混音器的发送 ID 须唯一，停用的发送也遵守此规则。报告用 duplicate-send-id 标出后出现的重复项。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## 按保存的速度计算音频边界

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

对于 Core 5.4.0 或 6.0.0，指定起点 startTick（含）、终点 endTick（不含）和采样率 sampleRateHz（1–768000 Hz）。有效空区间返回 0/1。C++ 预览版检查从 tick 0 开始的整个速度表。选区内各速度的规范化十进制系数须能用 128 位无符号整数表示，十进制指数须介于 −38 和 38 之间。各段及累加结果的既约分子、分母各须能用 64 位无符号整数表示。超限时返回 SDK.RESOURCE_LIMIT。

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

传入 Core 原始字节、起始 tick（含）、结束 tick（不含）和采样率（1–768000 Hz）。Rust 预览版直接读取 Core 5.4.0 和 6.0.0 中原始的十进制速度值。约分后的分子和分母各须在 64 位无符号整数内；十进制系数、十的幂和中间乘积受 128 位无符号运算限制。此计算检查乐曲时钟，并使用源位置，即使演奏计划重复该段也是如此。

有效空区间返回 0/1。反向区间或无效采样率返回 SDK.INVALID_ARGUMENT。速度位置无序或速度超出 (0,1000] 返回 SDK.INVALID_STRUCTURE。超出运算范围返回 SDK.RESOURCE_LIMIT。

C++ 概览以 double 保存 BPM，帧数分数精确对应此存储值。在 480 PPQ 和 44100 Hz 下，120.1 BPM 的一个 tick 在 C++ 概览中为 64651283713228800/1408547695956241，Rust 从源文件读取则为 55125/1201。120 BPM 时两者都是 735/16。

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## 在 Rust 编辑器中显示选区时长

示例文件每四分音符有 960 tick。第一拍为 62.5 BPM，时长 0.96 秒；下一拍为 125 BPM，时长 0.48 秒。Rust 预览中选择这两拍会得到 1.44 秒。计算使用源 Score 的 tick。演奏计划中反复段落每次播放的位置单独计算。

`elapsed_score_seconds(&score, start_tick, end_tick)`

传入解析后的 ScoreOverview 和起止 tick。起点的速度变更立即生效，终点的变更属于下一个区间。空区间返回零秒。非空区间的起点需要有已生效的速度。区间颠倒、速度表无效或秒数超出有限浮点数范围时返回错误。

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="migrate-a-standalone-score-with-its-recordings"></a>
## 连同录音迁移独立 Core 文件

编辑器打开旧歌曲时，可以把原录音保留在新文件旁边。此开发版 API 对转换器支持的独立 Core 5.4.0 歌曲返回 Core 6.0.0。

可从以下入口导入同一个迁移函数 `ostf-sdk-development/conversion` 或 `ostf_sdk.conversion`.

`migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)` · `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

传入完整的歌曲文件，以及从每个声明的素材 ID 到对应文件全部字节的映射。最后三个必填参数依次限制歌曲、单个素材和全部素材的字节数。共用 URI 的各个 ID 分别计入总数。

歌曲大小上限适用于完整输入和最终输出。输入恰好达到上限时，只要输出也能容纳便可迁移。每个素材文件有单独上限，全部声明的素材还共享总量上限。

迁移结果保留原文件与新文件的字节及二者的标识。素材按声明顺序排列，每项包含原 URI、可选的声明 SHA-256、实测标识和收到的字节快照。未声明哈希时，计算值标识本次收到的录音。宿主负责选择文件并将结果保存到能保持相对 URI 的位置。

`migration`, `resources[]` · `resourceId`, `uri`, `declaredSha256`, `identity`, `bytes`

缺少素材、多出 ID、超限或录音与声明的哈希不符都会中止迁移。两个 ID 的 URI 字符串完全相同时，提供的内容必须一致。歌曲文件本身仍须通过原有迁移检查。

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_ARGUMENT` — `suppliedResources`
- `SDK.STALE_ARTIFACT` — `sha256`, `uri`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`, `maxTotalResourceBytes`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.UNSUPPORTED_FORMAT` — `version`

[JavaScript](../../../../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../../../../examples/sdk/workshop/upgrade-with-media.py) · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## 按 ID 核对独立 Core 引用的资源

DAW 可在替换录音前确认所选文件是否为曲中指定的录音。按已保存的 ID 选择资源，并传入所选文件的完整字节。支持独立 Core 5.4.0 和 6.0.0 的四类资源。URI 按原文返回，由宿主管理文件及网络访问。

`inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)` · `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

参数依次为 Core 字节、资源 ID、所选文件字节、Core 大小上限和资源大小上限。两个上限都以字节为单位。结果分别包含 Core 与所选资源的 SHA-256 和字节数。调用方之后修改输入缓冲区，也不会改变返回的资源快照。

结果包含所选 ID、类型和 URI。声明哈希非空时，表明所供字节已经匹配。未声明哈希时仍返回实测哈希，但无法判断文件是否符合作者原意。哈希不符、缺失或重复的 ID、声明无效、版本不支持和超过大小上限分别对应下列诊断。

`resourceId`, `kind`, `uri`, `declaredSha256`, `scoreIdentity`, `identity`, `bytes`

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.STALE_ARTIFACT` — `sha256`
- `SDK.UNSUPPORTED_FORMAT` — `format`, `version`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`

[JavaScript](../../../../examples/sdk/workshop/inspect-resource.mjs) · [Python](../../../../examples/sdk/workshop/inspect-resource.py) · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

[C++](cpp/README.md) · [check_recording.cpp](../../../../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](../../../../sdk/rust/examples/check_recording.rs)

<a id="inspect-draft-track-freeze-declarations"></a>
## 检查轨道冻结状态（草案）

用 `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)` 或 `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)` 列出有冻结记录的通道。传入 Production JSON 字节、读取字节上限，以及单独取得的当前乐曲数据的小写 SHA-256。结果保留原始 Production 字节，以及各记录的 `[0, endTick)`、素材 ID、乐曲数据和输入 ZIP 的摘要及声明问题。通道和素材 ID 必须能唯一解析。记录为空表示没有已保存的冻结。

输入摘要无效时返回 `SDK.INVALID_ARGUMENT`，超过读取上限返回 `SDK.RESOURCE_LIMIT`，不支持的配置文件返回 `SDK.UNSUPPORTED_FORMAT`，格式错误或重复的记录返回带 JSON Pointer 的 `SDK.INVALID_STRUCTURE`。问题列表为空表示已核对的声明一致。要检查内嵌媒体和时序，请使用下方草案 OSTFP 检查器。[可运行示例和问题列表](../examples/sdk/track-freeze/README.md)

<a id="check-the-embedded-render-in-a-draft-freeze-project"></a>
## 检查草案冻结项目中的内嵌渲染

`inspectDraftOstfpTrackFreezes(source, limits)` 和 `inspect_draft_ostfp_track_freezes(source, limits)` 显式读取含 Core 6.0.0 的 OSTFP 2.0.0 项目中的草案字段。传入原始 ZIP 字节和常规 `OstfpLimits`。结果保留原包，从 Manifest 找到 Production，分别报告声明及渲染检查。

当前检查范围为内嵌单声道或立体声的 8、16、24、32 位 RIFF 整数 PCM WAVE。将声明与 WAVE 头比较，并将已保存的阶跃速度所对应的精确时长按本机采样率换算为帧、向上取整，再与实际帧数比较。区间从 Source Tick 零起，不得超过已保存 Timeline 时长。缺少绑定、PCM 无法解码或时序不一致按冻结记录报告。无效包或成员哈希不一致会导致包检查失败。播放、渲染、恢复运行和上游输入有效性另行检查。[运行绑定渲染用例](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="stage-an-externally-rendered-track-freeze"></a>
## 暂存宿主渲染的轨道冻结

在 TypeScript/JavaScript 调用 `stageDraftTrackFreeze(source, limits, request, render)`，Python 调用 `stage_draft_track_freeze(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)`。传入当前 OSTFP 快照、渲染所用 ZIP 摘要、一个混音器通道、未使用的 ASCII 渲染 ID、不包含终点的 Source Tick 结束位置，以及宿主在混音器正前方渲染的 WAV 字节。结果包含原始 ZIP、完整草案输出及重新打开后的检查结果。

输入摘要不匹配返回 `SDK.STALE_ARTIFACT`；终点不可用、ID 已占用或通道已冻结返回 `SDK.INVALID_ARGUMENT`；渲染时长或声道数无效返回 `SDK.INVALID_STRUCTURE`。候选 ZIP 仍受解压字节、归档字节和成员数上限约束。宿主应以同一原始输入 ZIP 为条件，保存完整输出。[能力、示例和限额](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="replace-an-existing-freeze-render"></a>
## 替换已有冻结渲染

使用 `stageDraftTrackRerender(source, limits, request, render)` 或 `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)`，请求和结果形状与首次冻结相同。输入摘要标识用于渲染实时源链的精确当前冻结 ZIP。结果就地替换所选记录，绑定新 WAVE，并保留旧 WAVE 和其他冻结。

通道必须已冻结，且替换须使用未占用的素材 ID，否则返回 `SDK.INVALID_ARGUMENT`。输入 ZIP 变更返回 `SDK.STALE_ARTIFACT`。渲染、原始输入和包的检查与首次冻结相同。宿主通过条件式保存应用完整替换结果。[替换示例](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

参考宿主应用提案时使用已采集的输入摘要，保存时再次检查存储修订。重新打开选择新 WAV。撤销和重做精确恢复替换前后的 ZIP。[参考宿主中的条件式替换](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="stage-an-unfreeze-without-deleting-the-render"></a>
## 暂存解除冻结并保留渲染

用 `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)` 或 `stage_draft_track_unfreeze(source, limits, *, channel_id, expected_project_sha256)`，摘要取当前已复核的 ZIP。输出移除一条冻结记录，重新绑定 Production 摘要，并保留渲染素材、绑定、当前混音器设置及其他记录。通道已实时运行时 `removed` 为 `null` / `None`，输出与输入 ZIP 完全相同。

ZIP 已变更返回 `SDK.STALE_ARTIFACT`；缺少归属通道、原始音频绑定或已启用设备的状态不可用时返回 `SDK.UNRESOLVED_RESOURCE`；通道不符合条件或不明确时返回 `SDK.INVALID_STRUCTURE`。包和哈希有效时仍可保留损坏的渲染。宿主确认可恢复通道后执行条件式保存。[解除冻结和媒体保留](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

两个暂存 API 均以 `SDK.INVALID_STRUCTURE` 拒绝声明范围或淡变无效的原始音频区域。检查区域偏移、长度、淡变 tick 和绑定素材声明的帧数。若支持其整数 PCM WAVE，还会核对实际帧数、采样率及声道数。宿主核验其他原始音频可解码且实时设备链可运行。

目标通道的设备槽在区间内任一 tick 启用且未旁通时，需要所选渲染器已存储的依赖。检查叠加布尔 `deviceControl` 控制点与保存标志，同时应用同一 tick 的变更并排除终点。冻结检查渲染区间，解除检查实时时间轴，无正时长则检查所有已编写控制点。Portable DSP 图或资源绑定不可用，或已声明原生状态不可用时返回 `SDK.UNRESOLVED_RESOURCE`。成功后候选更新 Production、已有 Portable DSP `productionSha256` 及对应 Manifest 摘要。[Portable DSP 依赖](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

宿主可在一次授权的 `ExternalOstfSession.apply` 中合并解除与原始源编辑。处理器用当前 ZIP 暂存解除，对候选应用并验证源编辑，返回完整结果。一次撤销精确恢复编辑前的冻结 ZIP。[参考宿主操作及失败用例](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="unfreeze-all-tracks-in-one-candidate"></a>
## 在单个候选中解除全轨冻结

对含 Core 6.0.0 的 OSTFP 使用 `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` 或 `stage_draft_track_unfreeze_all(source, limits, *, expected_project_sha256)`。返回候选前像单轨解除一样检查每条冻结的原始输入。结果包含 `original`、`output` 及保存顺序的全部 `removed` 记录。无记录时返回精确输入 ZIP 和空列表或元组。

实时输入不可用或输入摘要过期时，整个调用失败。成功的输出保留早期渲染及混音调整。通过一次条件式保存应用输出。[全轨解除示例](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

参考宿主以单个修订应用完整候选，保存时核对已持久化修订，并通过一次撤销恢复两条冻结记录。[条件式保存与撤销](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="check-a-wav-delivered-with-a-core-file"></a>
## 核对随 Core 文件收到的 WAV

对宿主选定的 WAV 字节计算 SHA-256，并与 Core 中选定音频资源的哈希比较。未声明哈希时没有可用于核对的基准。Daybreak 示例展示了文件大小相同但音频不同的两段录音。

`identifyBytes(source, maxByteLength)` · `identify_bytes(source, max_byte_length)` · [Daybreak](../../../OVERVIEW.zh.md#standalone-media) · [JavaScript](../../../../examples/sdk/workshop/check-recording.mjs) · [Python](../../../../examples/sdk/workshop/check-recording.py)

<a id="read-the-midi-messages-under-a-held-note"></a>
## 读取持续音期间的 MIDI 消息

开发版 SDK 可绘出指定 Core 片段中保存的控制点。CC11 控制表情，通道压力作用于整个通道，复音键压带有键号。弯音的中点为 8192，具体音程由接收音源决定。

`readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

传入单个 Core 6.0.0 的字节、音轨 ID、片段 ID、起止位置、字节上限和遍历预算。位置以非负安全整数源 tick 表示，左闭右开，空区间返回空列表。每行包含片段内有符号偏移、绝对位置、ID、类型及原始 MIDI 值；已写入的通道、目标音符和顺序也会返回。

支持 controlChange（CC 0–119）、channelMode（120–127）、programChange（0–127）、channelPressure、带键号的 polyPressure，以及 pitchBend（value14 为 0–16383）。按源 tick 和 order 排序，未填写的 order 按 1 比较。两者相同则按保存顺序显示，也可读取静音片段中的点。不读取选区之前的保持值，不执行 MIDI 路由、演奏顺序展开或 Clip Choices。

诊断可区分参数或保存字段无效、引用缺失、超出上限和不支持 Clip Choices。

[Core](../../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../../examples/sdk/score-expression/read-midi.py)

<a id="map-core-source-ticks-to-sample-frames"></a>

<a id="map-saved-source-ticks-to-sample-frames"></a>
## 将已保存的 Source Tick 映射到采样帧

`readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)` / `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

传入 Core 5.4.0 或 6.0.0 字节、非递减 Source Tick、1 至 768000 Hz 采样率、字节及工作上限。速度从 Tick 零起，SDK 使用原始十进制 BPM 标记积分阶跃速度。每项输出源 Tick、用十进制字符串表示的精确约分分数，以及就近取偶的整数采样帧。重复 Tick 保持其结果位置。所有 Tick 使用源时间轴时钟。

请求参数无效与速度数据无效具有不同诊断。超过检查、精度或安全帧上限返回 `SDK.RESOURCE_LIMIT`，不返回部分结果。

C++ 与 Rust 预览将经过的帧数返回为既约分数，分子和分母均为无符号 64 位整数。以 tick 0 开始的选区与这些位置 API 计算相同区间。预览返回 `SDK.RESOURCE_LIMIT` ，表示既约分数的分子或分母超出位宽。TypeScript 和 Python 可在精度与工作量限制内以十进制字符串返回这些分数，并返回需要处于安全整数范围内的舍入索引。预览由调用方决定整数舍入。 [共用用例](../../../../sdk/fixtures/core-source-frame-interop.json)

[JavaScript](../../../../examples/sdk/preview-pitch-bend.mjs) · [Python](../../../../examples/sdk/preview-pitch-bend.py)

<a id="read-the-consonant-before-a-note"></a>
## 读取提前进入的辅音

SDK 0.7.0 为两种语言新增一个音素查询和一种事件类型。现有文件与调用无需迁移。规范沿用 OSTF 6.0.0，C++ 和 Rust 保持已发布的预览范围。

`readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

依次传入独立 Core 6.0.0 的字节、声部 ID、所属轨道中的片段 ID、源时间轴起止 tick、字节上限和遍历预算。查询读取选定的已保存片段，包括未启用的备选录音。

选择 [3800, 3960) 可找到两个事件。每行保留完整区间、相对片段的有符号偏移、音标体系、符号、歌词单元 ID，以及已写入的音符 ID、命名空间和顺序。片段起点加偏移量即为源时间轴上的起点。

结果按源时间轴起点排序。同刻事件只要有一个指定顺序，其余也必须指定且互不重复。全部省略时保留文件顺序供显示，实际发音顺序未定。即使歌词有读音，片段未写入定时音素时也返回空列表。

区间和两项上限均须为非负安全整数，且起点不晚于终点。SDK 区分参数无效、数据无效或同刻排序矛盾、缺失引用、超过上限及不支持的 Clip Choices。查询仅读取作者写入的音素时刻。

[JavaScript](../../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../../examples/sdk/phoneme-window/read.py)

<a id="read-the-lyrics-for-a-selected-vocal-passage"></a>
## 读取所选唱段的音符和歌词

歌唱编辑器可以显示副歌中哪些音符共用一个音节。示例中的“Ah”从 D4 延续到 F4，接下来的 E4 没有歌词。

`readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

依次传入独立 Core 6.0.0 文件的字节、轨道 ID、源时间轴上的起止 tick、输入字节上限与遍历预算。区间含起点、不含终点。相交的音符保留原始起止位置。

选择 4800–6720 tick 会得到 F4 和 E4。对齐组仍包含 D4 和 F4，因此能看出 F4 在延唱“Ah”。用单元 ID 查找歌词文本。单元数和音符数可能不同。

此只读查询使用源时间轴中保存的 Comp，暂不支持 Clip Choices。区间无效、引用缺失和超限会返回各自的 SDK 诊断。发音推断和歌声生成由歌唱引擎负责。

SDK 0.6.0 为两种语言新增一个读取操作和两个结果类型。现有调用可继续使用。OSTF 6.0.0 的已发布字段及 C++ 和 Rust 预览版的支持范围均保持不变。

[JavaScript](../../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../../examples/sdk/lyric-window/read.py)

<a id="read-a-finite-visit-note-window"></a>
## 阅读完整的访问笔记窗口

**SDK 0.4.0 以此为准。** 使用此查询来列出表演命令钢琴滚,包括使用另一个保存的 Comp 的重复部分。使用现有源窗 API 以显示笔记在其书面顺序中。 [描述的例子](../../../../examples/sdk/visit-note-window/repeat.ostf) · [演奏顺序图](../../../images/api/zh/visit-notes.svg)

`readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)` 和 `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)` 提出六个必要的论点。提供单独的核心 6.0.0 位元,独特的计划 ID,非负面安全集成性能标签与开始 ≤ 结束,输入比特限制和跨预算。没有随机选择或默认限制。计划必须订单完成,每次访问至少有一次访问和一部分序列。SDK 0.5.0 添加了轨道特定的实现。一个明确的部分在计划缺陷上占据了先决。A `fixed` 路径使用合格的笔记和保存或访问选定的 Comp。A `silent` 路径不会发出任何笔记,而访问仍消耗其全期。一个 `unspecified` 默认情况是可用的,当每个 Score 轨道在每个访问中都有一个已解决的部分。

每个 CoreVisitNote 都包含 Visit ID、原始源标签的 CoreWindowNote 和性能开始/结束标签。结果超越了半开放的查询,并保持其完整的门。他们按执行攻击分类,然后在链接上授权轨道/剪辑/笔记命令。附近的源部分在一个访问支持。一个差距、向后跳跃或新访问将切断前门。在不停的入口中保持尾巴不会产生新的攻击。条件笔记保留其概率,而无需随机绘图。一个访问选项超越了保存的 Comp,明确的零沉默,该组,并使用其保存的输出剪辑的缺席超越。速度和墙时钟秒不会影响任何点协调。

空的选项和歌曲之前的选项返回一个空的列表后检查输入。无效的论点、错误的笔记、ID、访问常规或点过流、耗尽的比特/工作限制和未支持的版本、计划或剪辑选项会提高SDK诊断。一个开放的部分或未透露的轨道,在所选择的计划中任何地方都出现了不确定的默认情况。 `SDK.UNSUPPORTED_FORMAT`即使在所要求的窗口外。没有部分列表返回。失落的路线上涨 `SDK.UNRESOLVED_RESOURCE`是的双重连接、无效模式和不一致的播放Role 替代增加 `SDK.INVALID_STRUCTURE`. [Track-rest 例子](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [Diagram](../../../images/api/zh/visit-parts.svg)

结果是有限的阅读投影。它不执行序列,应用生产路由或修改提供的比特。 [字体 / JavaScript](reference/typescript/score.md#readcorevisitnotewindow) · [Python](reference/python/score.md#read_core_visit_note_window)

[描述的语言参考](../../../../sdk/reference/README.zh.md)

<a id="read-a-core-note-window"></a>
## 阅读一个核心笔记窗口

通过独立的核心 6.0.0 得分比特 `readCoreNoteWindow` 或 `read_core_note_window`是的使用 Score 的自己的 PPQ 和订购的半开源标签范围。提供独立的比特和工作限制,然后可选的跟踪和剪辑 ID。一个剪辑过滤器需要它的持有轨道。未解决的过滤器 `SDK.UNRESOLVED_RESOURCE`是的一个空白间隔仍然证实了输入。

阅读器检查已保存的 MIDI Take 组,并使用启用轨道、剪辑和笔记,包括活跃 Comp 的实质化输出。一个有零概率的笔记被错过了。其他概率将返回,而不提取随机值。结果保留轨道/剪辑/笔记订单和全门,包括 pickups。一行标识一个MIDI字段或音频插槽。Live Take 选择、单独的 Clip 选项和性能命令发布不在此查询之外。 [得分和可行例子](../../../../examples/sdk/core-note-window) · [描述的选择](../../../../sdk/reference/README.zh.md)

<a id="read-a-lite-note-window"></a>
## 阅读小笔记窗口

TypeScript, JavaScrippt 和 Python 的稳定性. ▁此查询是一份单独的SDK合同,与Lite转换并列. 编辑器可以在保留原始输入的同时,读取每个完整的音符门与一个钢琴-卷轴取景口相重叠. [SDK 兼容范围](../../../../sdk/SCOPE.json)

`readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)` / `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)` （SDK 0.2.0）。输入为独立 Lite 1.0.0 文档的 UTF-8 字节。返回结果前，整个文档必须通过现有的有限额 Lite 展开检查。事件额度统计全曲的段落、输出的和弦事件和音符。

被限制的 `lite-note-window` 报价宣言 `org.ostf.sdk.lite-note-window.v1`是的主机在使用之前检查其限制。通用报价检查员返回 `unknown` 对于这项强制性要求和 `unsupported` 以核心请求。

订购的非负数供应 safe-integer 来源勾选到 960 PPQ. ▁当一个非空窗口的起始时间在窗口结束之前,▁而它的结尾时间在窗口开始之后时, 便条匹配该窗口. 注释开头或结尾的窗口在只触摸其门时不包含该注释. 空窗口、 静声的跨度和歌曲以外的窗口, 之后返回空列表 full-input 验证. ▁每个匹配行都带有其完全绝对起始和排他性结尾,扩展音符和剪辑 IDs, MIDI 投出和可选速度( 缺席) JavaScript, `None` 在Python。结果保留著作笔记命令。ID 是本地的这个特定的扩展。操作在性能处理之前阅读存储的门。使用范围错误 `SDK.INVALID_ARGUMENT`错误或过度的文件保留了Lite读者的诊断。

[JavaScript 例子](../../../../examples/sdk/note-window/read.mjs) · [Python 例子](../../../../examples/sdk/note-window/read.py) · [描述的例子](../../../guides/zh/score.md#note-window)

**SDK 0.1.0** · [操作验证](../docs/SDK_COVERAGE_PLAN.md)

[所有公共名称和来源声明的字母指数](PUBLIC_API_INDEX.md)

<a id="standalone-core-migration-and-transaction-receipts"></a>
### Standalone Core 移民和交易收入

`inspectNativeCoreCandidate` / `inspect_native_core_candidate` 阅读一个单独的6.0分数在比特限制下。 `migrateDraftCoreToCandidate` / `migrate_draft_core_to_candidate` 转换一个支持的第一张图点,并保存原始字节。对于现有承诺请求的交易, `makeEfficientCommitResult` / `make_efficient_commit_result` 写一个有限的接收。 `inspectEfficientCommitResult` / `inspect_efficient_commit_result` 检查其相互关系、结果和预期的存储身份。主持人提供实际承诺的结果。

<a id="inspect-the-active-generation-snapshot"></a>
### 查看活跃一代的Snapshot

通过 OSTFP 2.0.0 手册 `inspectEditionOstfp` / `inspect_edition_ostfp` 和独立的限制为Nested ZIP `inspectEditionGenerationContext` / `inspect_edition_generation_context`是的结果报告 `match`, `absent`或 `invalid`是的一场比赛识别了ZIP的截图,并比较了实际的分数、生产、表达、DSP和所有资源连接。未支持所需的序列或与会员路径和JSON指标的固定截图返回诊断。可再生性图表检查接受 1.0.0 和 1.1.0.

<a id="edition-companion-resources"></a>
### 版公司资源

返回的包装 `openProject` 或 `open_project` 可以阅读分布式会议 0.8 截图和事件,生成音乐 1.2.0 和播放性 1.1.0.通过持有会员路径、资源类型和本地ID `resolveResource` 或 `resolve_resource`是的使用 `readMember` 或 `read_member` 具体的来源文件。一般读者检查 Manifest 所有权和 Pins。更紧的编辑支持返回操作 `SDK.UNSUPPORTED_FORMAT` 对于这些资料。 [可行多业主例子](../../../../examples/sdk/full_companions.py)

<a id="open-a-score-or-project"></a>
### 打开一个分数或项目

`await openProject(source, limits)` 和 `open_project(source, limits)` 接收呼叫提供的比特和OSTFP限制。他们返回A `CoreInspection` 一个单独的分数或一个 `OstfpInspection` 一个包。兩個手<unk>保留完整的入口 `original`是的对于一个包,请阅读通过 `score` 并通过包处理解决资源。

在版本 6.0 包中,一般读者将第三方的附加文件和代数据文件展出。 `opaqueDocumentPaths` / `opaque_document_paths`是的通过返回手册阅读一个已宣布的会员,以获得其准确的比特。咨询 `requiredOpaqueDocumentPaths` / `required_opaque_document_paths` 请求支持水平之前。专门的移民和编辑输入点接受更紧的文件组合,并可能返回 `SDK.UNSUPPORTED_FORMAT`.

`await packageScore(source, limits, projectId, title)` 和 `package_score(source, limits, project_id, title)` 将一个单独的分数插入一个新的存储 ZIP32 项目中。提供一个 Manifest 项目 ID 和一个不空的项目标题,包括当歌曲标题是空的时。结果的 `OstfpInspection` 将完整的档案通过 `original` 未改进的输入比特 `score.original`是的三个成员是 `mimetype`, `manifest.json` 和 `score.ostf`。写入器为 Core 5.4.0 选择 Manifest 1.4.0，为 Core 6.0.0 选择 Manifest 2.0.0，并按调用方的限额重新打开输出。附加文档、素材和绑定初始为空。Score 资源引用保留原有含义，未绑定的资源由包读取器报告。 [白色分数](../../../../examples/sdk/empty-score.ostf)

比特限制在格式选择之前适用。输入开始于两个ZIP签名比特 `PK` 通过有限的 ZIP 阅读器。剩余的输入通过核心 JSON 阅读器。核心 5.4.0 和 6.0.0,以及其 Manifest 1.4.0 和 2.0.0 组合,选择现有版本特定的检查。错误的内容、未支持的版本、缺乏数据或耗尽的限制会提高相应的SDK诊断。明确版本的草案读者仍然可用于实验文件。

<a id="core-group-first-note"></a>

<a id="read-the-first-note-through-the-core-imports"></a>
### 通过 Core 入口读取第一个音符

打开示例 OSTFP 并查询其中的 Core 6.0 Score。半开区间包含 tick 0，终点为 tick 960，因此两个示例都会输出 MIDI 音高 69。使用包读取器保留的 Score 原始字节。

```javascript
import { readFile } from "node:fs/promises";
import { openProject, readCoreNoteWindow } from "ostf-sdk-development/core";

const input = await readFile("examples/6.0/a-path-into-the-chorus.ostfp");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const project = await openProject(input, limits);
if (!("score" in project)) throw new Error("Expected an OSTFP package");
const notes = readCoreNoteWindow(project.score.original.copyBytes(), 0, 960, 65536, 1000);
console.log(notes.map(note => note.pitch));
```

```python
from pathlib import Path
from ostf_sdk.core import OstfpInspection, OstfpLimits, open_project, read_core_note_window

data = Path("examples/6.0/a-path-into-the-chorus.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
project = open_project(data, limits)
if not isinstance(project, OstfpInspection):
    raise ValueError("Expected an OSTFP package")
notes = read_core_note_window(project.score.original.copy_bytes(), 0, 960, 65536, 1000)
print([note.pitch for note in notes])
```

<a id="render-a-serial-portable-dsp-graph"></a>
### 播放一系列可携带 DSP 图表

渲染函数的导入路径为 `ostf-sdk-development/rendering` 或 `ostf_sdk.rendering`。包的根入口也提供同一个渲染函数。

[稳定离线范围和软件包重放](../examples/sdk/serial-dsp/stable.md#serial) 便携式DSP 1.0.0。 1.1.0版本仍为范围。

`renderPortableDspSerial(project, graphId, inputF64le, options)` (ASINC) 和 `render_portable_dsp_serial(project, graph_id, input_f64le, options)` 执行从活跃的 Portable DSP 1.0.0 或 1.1.0 伴侣中明确选择的图表。每个呼叫都以重新设置、启用和未过渡开始。供應中間浮動64小<unk>比特,正確的 `sampleRateHz`一或两 `channels`和Bolean `includeTail`。请按图的采样率为主输入提供已解码的帧。串行节点支持静态增益、整数延时、硬削波和 tanh 饱和、双二阶滤波、FIR、限制器和压缩器。

检查增益、延迟长度和单个双二阶系数时， `SdkError.pointer` 使用原始图和节点索引指向保存的 DSP 字段。延迟历史超限也会指向导致超限的延迟长度。若不稳定性取决于两个分母系数的组合，则指向整个双二阶节点。可在当前 Portable DSP 文档中读取包含该字段的节点 ID。缺失字段的指针仍表示该字段应在的位置。拒绝仍保留原有诊断代码和消息。

验证侧链与串行路由时，指针可定位到所选 Portable DSP 文档中保存的输入字段或连接。缺失连接时，指针指向相应的连接数组。传入的检测流出现错误时，指针指向调用参数。省略可选检测流时，向已连接的检测器输入静音。

离线渲染器拒绝已保存的结构时，会返回指向相应图、输入、节点或连接的 JSON Pointer。诊断涵盖无效节点 ID、重复节点、通道宽度不匹配和不受支持的字段。只有一个未知字段时使用转义后的字段名，有多个时则指向包含它们的对象。

检测器矩阵要求使用数字类型的单位增益系数和输入宽度。严格检查包含两处误用布尔值的情况。

可选错误指针相对于渲染请求。它可指向图 ID、请求的采样率或通道数，也可指向侧链输入或其端口 ID。记录诊断时，调用方可附上请求的图 ID 与包成员标识。

`algorithm: "hard-clip"` · `drive` · `ceiling` · `mix`

drive 将输入振幅乘以 0 至 64 的系数。ceiling 限制处理后信号的振幅，大于 0 且不超过 16。mix 决定处理信号占输出的比例，0 为原始信号，1 为全削波信号。混合原始信号后，输出可能超过上限。即使 mix 为零，发生数值溢出也仅返回之前的完整帧。

[PCM](../../../guides/zh/audio.md#hard-clip) · [OSTFP](../../../../examples/sdk/serial-hard-clip.ostfp) · [JavaScript](../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../examples/sdk/render-hard-clip.py) · [Portable DSP 第 8.3 节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PORTABLE_DSP.md#83-saturator)

`algorithm: "tanh"` · `serial-dsp-tanh`

静态 tanh 饱和的湿声为 ceiling 乘以 tanh，其自变量是经 drive 放大的输入除以 ceiling。drive 范围为 0 至 64，ceiling 大于 0 且不超过 16，mix 范围为 0 至 1。即使全干混合，非有限商也会导致对应帧及声道失败。tanh 函数的绝对误差上限为 2⁻⁴⁸，准确的 PCM 字节取决于数学运行库。

[PCM](../../../guides/zh/audio.md#soft-saturation) · [OSTFP](../../../../examples/sdk/serial-tanh.ostfp) · [JavaScript](../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../examples/sdk/render-tanh.py)

`kind: "biquad"` · `b0` · `b1` · `b2` · `a1` · `a2`

用五个有限的归一化系数过滤解码后的 PCM。分母极点必须位于单位圆内。每个声道从全零历史开始，按规定顺序执行 float64 递推，将次正规乘积和中间结果置为正零。系数无效时返回 `SDK.INVALID_STRUCTURE`。数值错误会报告首次失败的帧、声道和节点，并返回该帧之前的完整帧。 `includeTail` 会处理声明的 `tailFrames` 帧零输入。

[脉冲响应](../../../guides/zh/audio.md#biquad) · [OSTFP](../../../../examples/sdk/serial-biquad.ostfp) · [图 JSON](../../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../../examples/sdk/render-biquad.mjs) · [Python](../../../../examples/sdk/render-biquad.py)

`kind: "fir"` · `kernel.kind: "inline"` · `kernel.coefficients`

FIR 按延迟升序应用 1 至 262,144 个有限系数，各声道分别从全零历史开始。内联及系数资源卷积核为各声道共用。当 `kernel.kind: "resource"` 时，渲染器沿 DSP 文档的显式清单绑定恰好读取 `coefficientCount` 个小端 binary64 值。缺少绑定时返回 `SDK.UNRESOLVED_RESOURCE`。资源类型或长度不符或系数非有限时返回 `SDK.INVALID_STRUCTURE`.

工作量按每个输出采样的每个 FIR 抽头计一次，包括尾部，其他节点每采样计一次。延迟存储按每个 FIR 抽头每声道计一个采样，包括当前输入。直接累加遵循 float64 舍入及次正规数规则。

[FIR 脉冲响应](../../../guides/zh/audio.md#inline-fir) · [OSTFP](../../../../examples/sdk/serial-inline-fir.ostfp) · [图 JSON](../../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../../examples/sdk/render-inline-fir.py)

[资源绑定图](../../../guides/zh/audio.md#resource-fir) · [使用 binary64 系数的 OSTFP](../../../../examples/sdk/serial-resource-fir.ostfp) · [资源图 JSON](../../../../examples/sdk/serial-resource-fir.dsp.json)

`kernel.kind: "audioAsset"` · `assetId` · `startFrame` · `frameCount` · `channelMapping`

串联渲染器从固定 Production Session 读取本地 OSTFP 绑定的无符号 PCM8、有符号 PCM16、紧凑 PCM24、PCM32 或 IEEE Float32 WAV 区间。采样率、声道数和范围必须符合声明。mono-shared 共用单声道区间，parallel 分别使用对应声道的核。PCM8 解码公式为 `(value - 128) / 128`。有符号整数的振幅除数为 `2 ** (bits - 1)`。IEEE Float32 有限值直接提升，即使幅度大于一。选定区间包含 NaN 或无穷大时返回 `SDK.INVALID_STRUCTURE`。扩展 WAV 的有效位数必须等于存储位数。不支持的编码返回 `SDK.UNSUPPORTED_FORMAT`.

[WAV 读取窗口示意图](../../../guides/zh/audio.md#wav-fir) · [含 WAV 源的 OSTFP](../../../../examples/sdk/serial-wav-fir.ostfp) · [处理图 JSON](../../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../../examples/sdk/render-wav-fir.py)

[PCM24 示例与比较](../../../guides/zh/audio.md#wav24-fir) · [含 PCM24 素材的 OSTFP](../../../../examples/sdk/serial-wav24-fir.ostfp)

[整数 PCM32 示例](../../../guides/zh/audio.md#wav32-fir) · [含 PCM32 素材的 OSTFP](../../../../examples/sdk/serial-wav32-fir.ostfp)

[IEEE Float32 示例](../../../guides/zh/audio.md#float32-fir) · [含 Float32 素材的 OSTFP](../../../../examples/sdk/serial-wav-float-fir.ostfp)

[PCM8 示例](../../../guides/zh/audio.md#pcm8-fir) · [含 PCM8 素材的 OSTFP](../../../../examples/sdk/serial-wav8-fir.ostfp)

`maxFrames` 限制原料结果,包括所选择的尾巴。 `maxNodeSamples` 限制帧数 × 声道数 × 各节点工作量之和。 `maxDelaySamples` 限制延迟和 FIR 的合计历史采样。输入、输出及历史各自最多 8,388,608 个标量采样。超出上限或不受支持的图在渲染前报错。结果含输入和包标识、DSP 摘要、帧数、补偿及不可变的 float64le `output`是的将原料框 n 在介绍框 n−补偿框中放置。数字失败回归 `status: "partial"`,失败的框架/频道和节点(输入零),只有完成的框架。此操作将所选择的图表独立于生产混合或设备自动化。 [约束项目](../../../../examples/sdk/serial-delay.ostfp) 和 [可读的图形](../../../../examples/sdk/serial-delay.dsp.json)

串行样本峰值限制器对两声道应用相同增益。样本最大绝对值决定衰减，释放时逐步回到单位增益。需即时响应时将 lookaheadFrames 设为 0，并提供 ceilingDb 和 releaseFrames。上限针对样本值。[对两个立体声声道应用相同增益](../../../guides/zh/audio.md#sample-peak-limiter)

当前瞻为正整数 L 时，限幅器输出 n−L 的采样，并检测 n−L 到 n 期间所有声道的峰值。每个正前瞻限幅器占用 maxDelaySamples 中的 L × channels + 2 × (L + 1) 个单位。零前瞻无需历史缓冲。在图中明确声明 tailFrames 和 compensationFrames。includeTail 对声明的尾音使用零输入。

串行压缩器使用检测声道中绝对值最大的样本。压缩器的检测端口无连线时使用自身输入。它按 attackFrames 与 releaseFrames 平滑振幅，再根据 thresholdDb、ratio、kneeDb 与 makeupDb 施加统一增益。时间以图的帧数计，增益以 dB 计。 [用联动压缩器控制立体声动态](../../../guides/zh/audio.md#linked-compressor)

将图中声明的侧链输入接入压缩器检测端口。保存的单声道侧链接入立体声压缩器时，应显式使用单位增益复制矩阵。在两种 SDK 中均用下列选项提供准确的端口 ID 和交错小端 Float64 字节。检测器必须使用声明的通道数，可为单声道或与主输入等宽，帧数和采样率须与主输入一致。宿主在调用渲染器之前解析 Production 路由。

```javascript
const result = await renderPortableDspSerial(project, "key-comp", mainF64le, {
  sampleRateHz: 48000, channels: 1, includeTail: false,
  maxFrames: 110, maxNodeSamples: 220, maxDelaySamples: 0,
  sidechain: { portId: "detector", inputF64le: detectorF64le },
});
```

缺少可选侧链时使用零。缺少必需侧链时返回 `SDK.UNRESOLVED_RESOURCE`。端口 ID 或帧字节数错误时返回 `SDK.INVALID_ARGUMENT`。尾段期间两个输入均使用零。每个连接到侧链的压缩器会为每个声道的每个输出帧额外计入一单位，计入 `maxNodeSamples`。检测流含非有限样本时会报告压缩器节点、帧与声道，并且只返回此前完整的输出帧。已提供的检测流的端口、SHA-256 和字节数记录在 `sidechainIdentity`.

[JavaScript 参考实现](../../../../tools/check_production_wave_binding.mjs) · [Python 参考实现](../../../../tools/check_production_wave_binding.py)

[用于独立 Float32 音频缓冲区的 C++ 压缩器](portable-dsp/README.md#stereo-compression) · [立体声压缩的 C ABI](portable-dsp/README.md#c-abi-compressor) · [压缩 PCM16 WAV](portable-dsp/README.md#compress-pcm16-wav)

<a id="record-a-packaged-equality-observation"></a>
### 记录包装平等观察

`recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)` (ASINC) 和 `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)` 测量一个活跃的再生性 1.0.0 要求在固定 OSTFP。供应新鲜 `observationId` 和 `environmentId`事实上, `observer`, `operatingSystem` 和 `architecture` 在 `actor`是的SDK 记录了当前 UTC 时间、其自己的名称和版本、布莱恩测量和检查资源的 ID。比特预算覆盖了在选择者申请之前所需的完整区别的本地运营商和资源。

该操作接受无条件的存储比特保存和JSON种子平等。它使用由平等验证器支持的本地选择器。缺乏证据或不受支持的条件、依赖和程序相关的索赔,阻止测量结果。返回值包含输入档案身份、报告路径和消化,以及分离的原住民身份。 `environment` 和 `observation` 主持人要保存的记录。一个比特差异是测量 `unmet` 结果。 [Node 例子](../../../../examples/sdk/observe_equality.mjs) 和 [Python 例子](../../../../examples/sdk/observe_equality.py)

<a id="sample-an-expression-source-lane"></a>
### 示一个表达源线

`sampleExpressionSourceLane(project, laneId, atTick, maxPoints)` (ASINC) 和 `sample_expression_source_lane(project, lane_id, at_tick, max_points)` 阅读一个检查的 OSTFP 的活跃表达伴侣。结果识别了档案,表达会员和SHA-256,路线,尺寸名称空间和版本,单位,作者目标和源点。他的 `value` 是二进制64曲线样本在路径范围内,或外部零(Python) `None`) )目标选择器仍然属于作者。样品先检查是否属于该选项器的特定笔记。

读者检查整个选择曲线,包括点在请求的点后。点数必须符合召唤者的预算(`SDK.RESOURCE_LIMIT`) )缺席的路线提供 `SDK.UNRESOLVED_RESOURCE`是的不一致的基本尺寸和扭曲曲曲线提供 `SDK.INVALID_STRUCTURE`是的性能手表、自定义或外部编程的词汇、合并词汇身份和无情表达扩展需要额外支持。 [共享测试 vectors](../../../../sdk/fixtures/expression-source-lanes.json)

<a id="interpret-a-source-tick-note-velocity"></a>
### 解释一个源点记速度

`interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)` (ASINC) 和 `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)` 评估一张带有音乐表达解释的地图。它必须在其有效起点时以 Clip 和 Note ID 针对核心笔记。提供新报告 ID。选择最多16个单维的基本语音线,分为歌曲或称为核心轨道。点预算适用于所有单一选择的线路。所有三个冲突政策,需要的线路先例,步骤和线性节点,拒绝和粘贴,甚至圆形应用。额外的目的地、手表和词汇含义需要单独实施。

同步托管接收回复 `archiveSha256`, `trackId`, `clipId`, `noteId`, `atTick` 提出的 `velocity`是的只在检查保护和硬核心、生产和世代限制后返回真实,这些限制适用于该值,并在此项目和会议中进行。否认收益 `protected-or-strict-constraint`是的冲突没有数字价值。返回对象识别档案和表达会员,并包含一个分开的 `report` 基于 `implementation-report`是的保存报告或采用笔记编辑是一个单独的托管操作。 [跨界案件](../../../../sdk/fixtures/expression-velocity.json)

<a id="inspect-an-active-generation-input"></a>
### 检查一个活跃的世代输入

`inspectCandidateGenerationInput(source, limits, contextId, expectedArchive?)` 和 `inspect_candidate_generation_input(source, limits, context_id, expected_archive=None)` 打开一个候选人 OSTFP,验证其活跃的世代包证明 0.1.0 并检查已知的包资源依赖性。他们返回项目,背景的准确比特,ID和路径,以及完整的比特身份和范围。 `candidate-generation-input`是的缺乏活跃背景、无线资源或未解决的外部资产 `SDK.UNRESOLVED_RESOURCE`是的在后续检查中提供返回的档案身份,以检测变更输入(`SDK.STALE_ARTIFACT`) )检查是本地进行的。

<a id="read-a-retained-dsp-alternative"></a>
### 阅读保存的 DSP 替代品

5.4 固定包与生产, `inspectOstfp` / `inspect_ostfp` 也展示了被拯救的 `relationship` 和 `basis` 在每个检查的移动 DSP 提供替代品。例如, `approximation` 与 `author-declaration` 描述作者与图形和保存音频之间的联系。同一行的 `savedRegionIds` / `saved_region_ids` 由保存的播放选项。未知的关系或基本收益 `SDK.INVALID_MANIFEST`.

<a id="read-a-declared-ostfp-document"></a>
### 阅读声明的OSTFP文件

`readOstfpDocumentBytes(source, limits, path)` 和 `read_ostfp_document_bytes(source, limits, path)` 返回不变的档案(`original`) ,精确选择的文件字符串(`member`其宣言 `declaration`,包和分数版本,以及范围 `declared-document-bytes`。路径必须与 Score 或文档声明完全相符。ZIP 读取器检查常规限额、文件头一致性和 CRC，提取器核对所选声明的 SHA-256。支持的 Manifest/Score 配对为 1.4.0/5.4.0、2.0.0-draft.1/6.0.0-draft.1 及候选 2.0.0/6.0.0。

未透露的路径 `SDK.UNRESOLVED_RESOURCE`是的缺席的会员,消化混合或争议的所有者为所选择的路径提供 `SDK.INVALID_MANIFEST`是的结果可能包含未解释的扩展。在编辑或重新链接文档之前使用相应的语法检查。

此引用涵盖比特所有权和有限的核心和OSTFP检查API。它不宣布 OSTF 6.0 的序列化或完成第 17 个概念 SDK 合同操作。公共名称和签名可能在 SDK 1.0 之前更改。

<a id="describe-this-implementation"></a>
## 描述此实施

`describeCapabilities(): Uint8Array` 和Python `describe_capabilities() -> bytes` 返回 UTF-8 比特的实施文件 1.0.0 为运行连接。每个通话都为同一声明提供相同的内容。一个呼叫者可以保持比特和它们的消化,当连接转换请求。两个连接具有不同的实施ID,并使用SDK的语法版本。

报价 `standalone-lite` 宣言限制 `convert` 对于Lite 1.0.0和Core 5.4.0。其特色ID是 `lite.expand` 和 `lite.collapse`是的限制描述了支持的单独输入和呼叫者提供的预算。主张的根源是 `self-declared`是的主持人可以阅读 `moduleVersion`, `featureIds` 和 `limitations` 在个人资料检查员返回的索赔上。 [两种语言的例子](DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

下列提供,每人都有一个自我宣布的有限索赔。功能 ID 使用预定 `org.ostf.sdk.`是的在提起相应的SDK操作之前,检查索赔的限制。

| 提供的能力 | 预定后的功能 | 家庭及版本 | 行动和可观察的产量 |
|---|---|---|---|
| `lite-note-window` | `lite-note-window.v1` | OSTF - 小型 1.0.0 | 阅读在源字符中的旋律笔记。 |
| `expression-source` | `source-lane.v1` | Musical Expression 1.0.0, 1.1.0 | 阅读一个源时钟线值在一个点。 |
| `expression-velocity` | `velocity-proposal.v1` | Musical Expression 1.0.0, 1.1.0 | 提交分离速度提议或冲突报告。 |
| `serial-dsp` | `serial-gain-delay.v1` | 移动 DSP 1.0.0, 1.1.0 | 一个静态的利润链和完整的延迟的租赁样品。 |
| `serial-dsp-hard-clip` | `serial-hard-clip.v1` | 移动 DSP 1.0.0, 1.1.0 | 单独渲染静态硬削波，或将其与增益和延迟串联。 |
| `serial-dsp-tanh` | `serial-tanh.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用静态 tanh 饱和器渲染，并将湿声与原始信号混合。 |
| `serial-dsp-biquad` | `serial-biquad.v1` | 移动 DSP 1.0.0, 1.1.0 | 按归一化系数和各声道独立的历史状态渲染固定二阶滤波器。 |
| `serial-dsp-inline-fir` | `serial-inline-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用共享的内联卷积核和各声道独立的历史执行 FIR 直接卷积。 |
| `serial-dsp-resource-fir` | `serial-resource-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用清单绑定的有限小端 binary64 系数渲染 FIR。 |
| `serial-dsp-pcm16-fir` | `serial-pcm16-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用已绑定的 PCM16 WAV 区间进行 mono-shared 或 parallel FIR。 |
| `serial-dsp-pcm24-fir` | `serial-pcm24-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用绑定的紧凑 PCM24 WAV 渲染 FIR，包括全有效位宽的扩展 PCM。 |
| `serial-dsp-pcm32-fir` | `serial-pcm32-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用绑定的有符号整数 PCM32 WAV 渲染 FIR，包括全有效位宽的扩展 PCM。 |
| `serial-dsp-float32-fir` | `serial-float32-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 从绑定的 WAV 区间读取有限的 IEEE Float32 FIR 系数，包括扩展浮点子类型。 |
| `serial-dsp-zero-lookahead-limiter` | `serial-zero-lookahead-limiter.v1` | 移动 DSP 1.0.0, 1.1.0 | 以前瞻为零的设置处理立体声采样峰值。 |
| `serial-dsp-lookahead-limiter` | `serial-lookahead-limiter.v1` | 移动 DSP 1.0.0, 1.1.0 | 使用有界正前瞻进行多声道联动采样峰值限幅渲染。 |
| `serial-dsp-internal-detector-compressor` | `serial-internal-detector-compressor.v1` | 移动 DSP 1.0.0, 1.1.0 | 用自身输入触发检测的固定参数联动压缩器进行渲染。 |
| `serial-dsp-pcm8-fir` | `serial-pcm8-fir.v1` | 移动 DSP 1.0.0, 1.1.0 | 从绑定的 WAV 区间读取无符号 PCM8 FIR 系数。 |
| `observed-equality` | `equality-observation.v1` | 可再生性 1.0.0 | 在固定 OSTFP 上写一个独立的存储比特或 JSON 值平等观察。 |

<a id="selecting-a-declared-offer"></a>
## 选择宣布的报价

`selectOffer(source, maxByteLength, request)` 和 `select_offer(source, max_byte_length, request)` 阅读一个不可变的个人资料,并在文档顺序中查看其报价。结果包括被捕的 `original`但是,The `selectedOfferId` (或 `null` / `None`( ) ,以及 `assessments` 对审查的报价。选择在第一站停止 `declared-match`是的每个评估都包含报价ID、状态和位置相关的发现。

依赖诊断使用 targetId 表示依赖 ID，使用 profilePointer 表示原始配置 JSON 中 availability 字段的位置。调整依赖数组顺序时，现有 path 保持稳定。例如，索引 1 的位置是 /dependencies/1/availability。

每个需要供应 `module`, `family`, `version` 和 `action`是的可选 `moduleVersion` 继承模块合同的缺陷 `1.0.0`是的可选 `featureIds` 它是不同无情识别者的组合。这些领域也适用于 `checkImplementationOffer` 和 `check_implementation_offer` 单一的名称报价一个完整的固定Lite转换声明覆盖了两个标准方向。一个有限的要求保持范围未解决。未经翻译的私人特征 `feature-semantics-unchecked`是的主机可以检查这些发现并在执行之前应用自己的域名知识。 [四位例子](../../../../examples/sdk/implementation-offers.json)

<a id="candidate-midi-take-group-validation"></a>
## 候选人 MIDI Take Group 认证

`validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)` (TypeScript) 和 `validate_candidate_core_take_groups(source, max_byte_length, max_checks)` (Python) 检查一个候选人 Core 6.0.0 得分。结果包含所捕获的核心比特,范围 `core-take-group-identities` 与固定 5.4 验证器相同的 Take Group 和 Clip Choice 诊断。每個發現都包含一個代碼和JSON Pointer。检查限度耗尽率上升 `SDK.RESOURCE_LIMIT`· 输入声明另一个版本上传 `SDK.UNSUPPORTED_FORMAT`.

例如,一 `activeCompId` 其名称 其组中未生产的 Comp `unresolved-active-comp` 在这个领域。候选人 Validator CLI 对单独分数和由 OSTFP Manifest 确定的分数进行检查。其 JSON 包含 Score 的会员路径,用于包装输入和 `null` 单独输入。 [候选人点数例](../../../../examples/sdk/midi-take-selection.candidate.ostf)

如果 OSTFP 2.0 验证器读取了 Manifest 指定的乐曲文件，但拒绝其内容，则会将该成员路径写入 `errorMemberPath`中。声部引用缺失时，报告还会将该字段的 JSON Pointer 写入 `errorPointer`。在 Python API 中， `error_member_path` 表示成员路径， `error_pointer` 表示 JSON Pointer。

固定 5.4.0 转移存储将这些检查应用到一个分数 `takeGroups` 或 `clipChoices`是的检查 `blockers` 在 `inspectCoreMigrationSource` / `inspect_core_migration_source`是的对于 OSTFP 1.4.0 输入, `planNativeOstfpMigration` / `plan_native_ostfp_migration` 它携带得分成员路径和字段指标。一个未解决的保存 Comp 阻止草案写作。一个解决的沉默的 Comp 通过移民保留其身份证。

<a id="candidate-ostfp-history-snapshot"></a>
## 候选人 OSTFP 历史截图

`restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)` / `restore_candidate_history_snapshot(source, limits, history_id, history_limits)` 批准外部候选人档案,并在独立历史限制下重新开放选定的候选人ZIP。它返回原始外部比特、选择的历史 ID、准确存储的 ZIP 和其比特身份。

`appendCandidateHistorySnapshot(source, limits, historyId, path)` / `append_candidate_history_snapshot(source, limits, history_id, path)` 构建一个验证的候选人 OSTFP 与存储在新历史 ID 和会员路径的输入档案。它返回原始档案、输出档案及其身份以及历史ID。包含内置证据的包,使用 `appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)` / `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`是的为每个活跃的证据角色提供一个新的 ID。结果包括取代的证据比特和验证的产量。恢复检查点将返回输入档案,包括其原始证据。

<a id="candidate-ostfp-manifest-title-and-evidence"></a>
## 候选人 OSTFP Manifest 标题和证据

`replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)` / `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)` 改变一个候选人的Manifest标题。提供一个新的,独特的 ID 为每个嵌入的证据角色。文件比特限制适用于每个重新发放的证据成员。

结果包含原始和验证的输出档案。每一个 `reissued` 输入包括角色、会员路径、旧和新 ID、新比特身份和原始证据比特。得分和其他成员保留他们的准确比特。一个未改变的标题或不完整的身份证被拒绝。拯救回来的 `output` 比特持續編輯。

<a id="byte-and-identity-apis"></a>
## 比特和身份 APIs

| TypeScript | Python | 含义 |
|---|---|---|
| `SDK_VERSION` | `SDK_VERSION` | `0.1.0`是的Python 展示分布版本为 `__version__ = "0.1.0"`. |
| `ByteSequence.capture(source, maxByteLength)` | `ByteSequence.capture(source, max_byte_length)` | 使用明确的比特限制后保留不可变的原始内容。 |
| `sequence.byteLength` | `sequence.byte_length` | 完整的比特数,无论文本长度或音频框数。 |
| `sequence.copyBytes()` | `sequence.copy_bytes()` | TypeScript 返回新鲜可变的比特序列; Python 返回不可变的 `bytes`是的也不允许转换的访问存储内容。 |
| `sequence.copyRange(offset, length, maxResultBytes)` | `sequence.copy_range(offset, length, max_result_bytes)` | 定位限制比特复制,间隔 `[offset, offset + length)`. |
| `await sequence.identify()` | `sequence.identify()` | SHA-256 和保留的截图的准确完整比特数。 |
| `await identifyBytes(source, maxByteLength)` | `identify_bytes(source, max_byte_length)` | 抓住输入,然后识别它。 |

TypeScript 输入是一个本地空间 `Uint8Array` 视图 由普通支持 `ArrayBuffer`,包括视图的比特折扣和长度。一个节点泡沫满足这些条件,当由普通的本地存储支持。共享或外国空间存储是故意在这个初始范围之外。原始内容在返回的消化等待之前被同步捕获。

Python 正確接受 `bytes` 和 `bytearray`它不默认地编码文本,也不接受任意的泡沫出口商。 `bytes` 内容可以内部重复使用,因为它是不可变的。一个字符串被转换为不可变的字符串。呼叫器在捕获期间防止相同的修改;此 API 不提供共享内存同步原始。

算法必须是整合的 `0..9007199254740991`是的Python Booleans 被拒绝作为计算,符合 JavaScript 的实际数字安全集成要求。请求的捕获限制在复制之前进行检查。完全源外的范围被拒绝; Python/JavaScript 滑动行为不应该沉默地粘贴它。最终允许一个零长度范围。范围输出限制限制了返回的副本,而不是已经保留的完整截图。

这些习惯分配完整的比特副本,操作系统分配故障仍然可能。它们不是流媒体阅读器、包解决器或无限资源保证。JavaScript Web Crypto 和 Python hashlib 实施 hashing; 在这里没有重新实施加密原始性。

<a id="identity-value"></a>
## 身份价值

TypeScript 结果是一个冷冻的对象:

```json
{
  "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
  "byteLength": 3
}
```

这个例子确定了准确的比特 `61 62 63` 以 hexadecimal。这不是STF项目。

Python 返回冷冻 `ArtifactIdentity(sha256, byte_length)` 数据对象。 `identity.as_dict()` 返回一个新的平坦词典使用 `byteLength` 与 TypeScript 结果交换。任何媒体类型、位置、所有权、权威、格式有效性或音频编辑性都不会从消化中得出。

JSON 白色空间、顺序和逃避播放仍然是原始比特的一部分。相同的 JSON 值可能有不同的身份。未来的高级API必须保留原始比特身份,不分于种族平等和任何明确确定的可奈代表性。

<a id="core-and-ostfp-inspection"></a>
## 核心和OSTFP检查

| TypeScript | Python | 适用范围 |
|---|---|---|
| `replaceOstfpScoreTitle(source, expected, title, limits)` | `replace_ostfp_score_title(source, expected, title, limits)` | 取代得分标题和显明得分消化,保留所宣布的本地资产比特和强制性描述。支持无外部资产或模糊的 Manifest 数据的包装,以及支持的 Production 0.7, Expression 1.0 和 Portable DSP 1.0 同行。更新他们的分数点,宣布的表达和DSP生产点,并显示文件消化。生产音频模型数据,主机扩展,表达报告,DSP显示替代品和模糊的扩展需要审查。返回存储的 ZIP32 或原始字节为未改变的标题。TypeScript 是无同步的。 |
| `replaceOstfpScoreSubtitle(source, expected, subtitle, limits)` | `replace_ostfp_score_subtitle(source, expected, subtitle, limits)` | 在 OSTFP 中取代现有 Score 字幕,在与标题作者相同的伴侣和输出限制之下。需要原始包的身份,并保留本地资产和承包。TypeScript 是无同步的。 |
| `previewOstfpScoreSubtitleEdit(source, subtitle, limits)` | `preview_ostfp_score_subtitle_edit(source, subtitle, limits)` | 返回 Score 标题预览与相同的受影响的消化指标、审查路径和存储的 ZIP32 输出评估与包标题预览相同。需要一个现有标题。TypeScript 是无同步的。 |
| `replaceMinimalOstfpScoreTitle(source, expected, title, limits)` | `replace_minimal_ostfp_score_title(source, expected, title, limits)` | 产品存储在 ZIP32 为一个更改的标题在一个三人 OSTFP 没有文件,资产,链接或模糊的 Manifest 数据。包的身份必须匹配。取代得分标题标志和显明得分消化。一个未改变的标题将返回原始比特。TypeScript 是无同步的。 |
| `previewOstfpScoreTitleEdit(source, title, limits)` | `preview_ostfp_score_title_edit(source, title, limits)` | 返回包的身份、分数预览、受影响的消化指标和需要审查的路径。No-op 预览有空白影响和评论列表。每個影響都包括結果的目標消化(結果Sha256 / resulting_sha256)當評論不必要時。否则,属性不在 TypeScript 和 None 在 Python 中。对于没有评论路径的编辑,预览报告存储的 ZIP32 位长度以及它是否超过 ZIP32 或配置输出限制(存储Zip32Byte 长度 / 存储Zip32Exceeds 限制,存储_zip32_byte_长度 / 存储_zip32_exceeds_限制)。ZIP分配和CRC计算仅在写作时发生。TypeScript 是无同步的。 |
| `previewCoreTitleEdit(source, title, limit)` | `preview_core_title_edit(source, title, limit)` | 返回原始和结果比特身份,以前和提议的标题,并改变JSON指标。No-op 预测返回平等身份和空白指标列表。TypeScript 是无同步的。 |
| `replaceCoreTitle(source, expected, title, limit)` | `replace_core_title(source, expected, title, limit)` | 返回新的独立核心 5.4.0 位元,只取代 `/song/title` 值代币。 `expected` 它是原始的SHA-256和比特长度。混乱升高 `SDK.STALE_ARTIFACT`是的TypeScript 呼叫是无同步的。 |
| `replaceCoreSubtitle(source, expected, subtitle, maxByteLength)` | `replace_core_subtitle(source, expected, subtitle, max_byte_length)` | 替换独立 Core 5.4.0 中 /song/subtitle 处的现有字符串。需要原始标识，不支持缺少副标题字段的情况。TypeScript 版本为异步调用。 |
| `addCoreSubtitle(source, expected, subtitle, maxByteLength)` | `add_core_subtitle(source, expected, subtitle, max_byte_length)` | 在标题标志后输入一个缺席的子标题。需要原始身份。现有字幕会导致错误。 |
| `removeCoreSubtitle(source, expected, maxByteLength)` | `remove_core_subtitle(source, expected, max_byte_length)` | 删除现有字符串子标题和一个附属的 comma。需要原始身份。缺席的标题不受支持。 |
| `previewCoreSubtitleAddition(source, subtitle, maxByteLength)` | `preview_core_subtitle_addition(source, subtitle, max_byte_length)` | 提前添加一个缺失的字幕。报告前值为零/无。 |
| `previewCoreSubtitleRemoval(source, maxByteLength)` | `preview_core_subtitle_removal(source, max_byte_length)` | 预测删除现有子标题。报告零 / 没有为结果值。 |
| `addOstfpScoreSubtitle(source, expected, subtitle, limits)` | `add_ostfp_score_subtitle(source, expected, subtitle, limits)` | 添加一个失去的分类和更新支持 OSTFP 消化链接。 |
| `removeOstfpScoreSubtitle(source, expected, limits)` | `remove_ostfp_score_subtitle(source, expected, limits)` | 删除现有 Score 子标题和更新支持 OSTFP 消化链接。 |
| `previewOstfpScoreSubtitleAddition(source, subtitle, limits)` | `preview_ostfp_score_subtitle_addition(source, subtitle, limits)` | 报告输入失踪的分数子标题的包效应,包括受影响的消化,审查路径和ZIP32输出大小和可用的限制。 |
| `previewOstfpScoreSubtitleRemoval(source, limits)` | `preview_ostfp_score_subtitle_removal(source, limits)` | 报告相同的包效应,以删除现有 Score 子标题。结果的子标题是零 / 无。 |
| `previewCoreSubtitleEdit(source, subtitle, maxByteLength)` | `preview_core_subtitle_edit(source, subtitle, max_byte_length)` | 返回以前和提议的值,原始和结果的身份,以及当值不同时的变更指标。与作者共享替代规则。TypeScript 是无同步的。 |
| `inspectCore(source, maxByteLength)` | `inspect_core(source, max_byte_length)` | Standalone OSTF 核心 5.4.0。返回 `format`, `version`, `title`, `ppq` 和 `original`. |
| `inspectOstfpPrefix(source, maxByteLength)` | `inspect_ostfp_prefix(source, max_byte_length)` | 根据名称识别前两个 ZIP 地点记录,并检查存储的模型。返回 `scope: "local-header-prefix"` 和 `original`. |

两家公司都将返回不可变的检查记录。 `original` 是A `ByteSequence` 超越全部供应的输入。核心检查严格检查 UTF-8、JSON 合成、解码双重键、关闭根、标题类型、PPQ 和所需序列类型。其他字段,包括扩展内容,仍然留在原始字节中。没有被曝光的物体。检查限制了JSON的粘贴到64个容器和数字标志到128个字符。它拒绝过流、非零下流、超越安全集成界限的大小,并转向一个整体。计划细节、音乐语法和资源参考需要进一步检查。

ZIP 预定检查从零开始,支持存储的模型,其长度在其本地标题中。显著的付费负载、中央目录、CRC、会员路线、扩张界限和资源连接不在本入口点范围之外。此结果不承载任何宣言版本或完整性声明。

| 代码 | 含义 |
|---|---|
| `SDK.INVALID_JSON` | 不合格的 UTF-8、JSON 合成或领先的 BOM。 |
| `SDK.DUPLICATE_KEY` | JSON 对象重复一个解码的会员名称。 |
| `SDK.NUMBER_RANGE` | 数字范围或整体准确性检查失败。 |
| `SDK.INVALID_STRUCTURE` | 检查的核心字段是缺失的,在根上不明确,或者错误地打字或排序。 |
| `SDK.UNSUPPORTED_FORMAT` | 不同核心家庭/版本或未支持的模型旗帜。 |
| `SDK.INVALID_PACKAGE_HEADER` | 已检查的 OSTFP 预定被扭曲或扭曲。 |

[开发者手册](DEVELOPER_GUIDE.ja.md)

<a id="manifest-and-member-inspection-scoped-validation-and-projection"></a>
## 示威和会员检查,发现的验证和投影

| TypeScript | Python | 结果 |
|---|---|---|
| `await inspectOstfp(source, limits)` | `inspect_ostfp(source, limits)` | 适用范围 `manifest-member-bindings` 对于 Manifest 1.4.0 与活性核心 5.4.0。 |
| `inspection.inspectPreparedSessionRoute()` | `inspection.inspect_prepared_session_route()` | 返回已验证的预备的Snapshot的计划 ID、Visit ID、零基的 anchor index 和终点 Score 路线。返回零或无,如果包没有支持的准备截图。 |
| `inspection.readMember(path)` | `inspection.read_member(path)` | 不可改变的确切字节的验证文件成员,包括 `mimetype` 或 `manifest.json`. |
| `inspection.resolveResource(documentPath, resourceKind, resourceId)` | `inspection.resolve_resource(document_path, resource_kind, resource_id)` | 准确的本地资产比特为明确的强制性。缺席的成员或强制性升级 `SDK.UNRESOLVED_RESOURCE`. |

例如,解决所指定的比例。 `dsp.json` 与Tuple `("dsp.json", "dspResource", "coefficients")`是的所有三个值都选择了“宣言强制性”。阅读资产会员直接使用其ZIP路径,并且仍然可以成功,当双胞胎没有绑定。如果对 SHA-256 的成员的强制性点不同于对比声明,则候选人包检查拒绝与其成员相同。 `SDK.INVALID_MANIFEST`.
| `validateCandidateAudioTakeGroups(source, limits, maxChecks?)` | `validate_candidate_audio_take_groups(source, limits, max_checks=100000)` | 运行 Audio Take Group 选项和收获审计,以 OSTFP 2.0.0 与 Core 6.0.0 进行。使用相同的诊断形状和限制与固定阅读器。 |
| `validateOstfpAudioTakeGroups(source, limits, maxChecks?)` | `validate_ostfp_audio_take_groups(source, limits, max_checks=100000)` | 适用范围 `ostfp-audio-take-group-selection`是的报告 生产文件路径, JSON 指标,诊断代码和主题 ID,与一个单独的生产存在旗。可选工作限制缺陷到100,000。验证员还报告了 Audio Comp 的第一次过渡、输出超越或故障,或者如果不合格地图的代数据阻止检查,则预先诊断。每个管理区域的第一段或框架数据输出指向其受影响的领域,或宣布资产框架。共享资产领域的诊断被推翻。有限的种植差异指向输出区域或其获益Db字段,并携带cropCheck(Python:crop_check)。一个阶段差异可能会反映分裂框架旋转。存储的超线报告双重对,未解决的终端访问或组合,不合格的源选项和非交叉列。存储的直播政策、历史、分区轴、父母接收、接收间隔、计算地图和实质化输出诊断使用相同的工作限制。结构包错误和工作限制错误仍然是SDK错误。 |
| `validateCoreTakeGroups(source, byteLimit, maxChecks)` | `validate_core_take_groups(source, byte_limit, max_checks)` | 适用范围 `core-take-group-identities`是的返回核心检查和诊断代码与JSON指标的组ID,所有者跟踪参考,本地 Comp ID,存储活跃选择,现场政策,选择历史,部分 anchors,父母 Takes,采取间隔所有权,并计算地图分区,来源选择,和物质化输出存在,所有权和存储旗帜,注明链接,合格的输出门交叉明确的沉默,存储终端访问过渡,和Clip Choice选择和所有权冲突。跨组Clip会员被称为未解决的解释,并保留无缝或未经记录的参考。范围和重复依赖的参考对所有 Clip Choice 状态进行检查。目前的对象依赖是通过保存的类型和所有核心 5.4 ref 类型的 ID 解决,包括资源、音频插槽、鼓套件、信用、贡献者、句子图书馆、发明、起源和集体互动。结构和资源限制错误会导致SDK错误。 |
| `validateCoreSongReferences(source, limit)` | `validate_core_song_references(source, limit)` | 适用范围 `core-song-references`是的检查主/订购的旋律跟踪ID,主语文档,目标ID的独特性和主会员资格。 |
| `validateCoreVocalReferences(source, limit)` | `validate_core_vocal_references(source, limit)` | 适用范围 `core-vocal-references`。不论是否存在 Special Tracks，都会检查 Core 5.4.0、6.0.0-draft.1 和候选 6.0.0 中的本地 Lyrics 文档、Voice、Voice 的归属及 VocalPerformance 引用。按声明顺序返回文档与 Voice ID，并保留原始字节。即使没有 Special Tracks 配置，候选 Core 和 OSTFP 读取器也会拒绝未解析的歌唱引用。 |
| `validateCoreSpecialTrackReferences(source, limit)` | `validate_core_special_track_references(source, limit)` | 适用范围 `core-special-track-references`是的检查本地语音、语音和语音参考、语音所有权和语音性能目标在 5.4 核心。检查特殊轨道 ID 对索引的核心声明,包括笔记和访问。保持准确的核心比特。 |

步骤 OSTFP 验证器和单独的核心 CLI 报告 特殊轨道失败 `special-tracks` 接下来的检查。对于基线 5.4.0,在没有特殊轨道的分数中,有害的核心语音参考报告在 `core-vocal-references`是的成功的验证继续到交换。失败的 OSTFP 报告保留了准确的输入档案和检查的项目。

ID 碰撞消息识别 JSON Pointer 的核心声明。检查的声明包括句子模板和实例,演示角色,Clip Choice组和候选人。模板本地笔记和参考不会输入核心范围的声明。
| `projectOstfpToScore(inspection)` | `project_ostfp_to_score(inspection)` | 一个明确的分数 - 仅提供准确的输出分数,单独的原始包,错过的文件会员路径和未解决的外部资产 ID。 |

必需 `OstfpLimits` 田野是 `maxArchiveBytes`, `maxMembers`, `maxExpandedBytes` (Python 使用 Snake_case )会员数量包括目录、模型和宣言。扩展限额是所有成员的声明大小,并且每个受膨胀的成员必须产生其确定的声明长度。这些预算在呼叫者提供比特泡沫后适用。TypeScript 需要 Web Crypto 和主机原始 Deflate 解码器为压缩会员。

结果列出无链接资源声明为无链接资源(Python: unbound_resources)。每个不可变的输入都命名了文档路径、资源类型和资源ID。这些输入没有明确的包装强制性。他们的住民从来没有被抓住,而他们的缺席本身并不确定任何操作是否需要他们。读者还检查资源声明 ID 为每个文档中的独特性, URI 存在,家庭特定的类型或目的,所需的比特金属数据和可再生性资源依赖图为缺失的目标,复制和周期。

结果还报告资源使用(Python: resource_uses)为所选的表达和移动DSP参考网站。输入显示源文件和 JSON 指标,目标文件(或零),资源类型/ID 和状态:有限、无限、不明确、错误、缺失生产或缺失生产点。这些都是参考观察。一个具有明显矛盾的生产板的输入仍然失败了检查。强制性意味着目标具有明确确认的宣言强制性。DSP 引用还包括 dspGraphId 和 metadataIssues (Python: dsp_graph_id 和 metadata_issues)。在 dspGraphIds / dsp_graph_ids 中通过明确选择的 ID 过滤,以检查图表的直接资源需求,包括没有资源参考的图表。表达式和转换式转换带有零图形 ID。数据输出代码是比特长度、样品速度、音频频和源框范围和样品路径范围。这些比较支持的使用网站上的声明与匹配的目标声明,即使比特无限。它们不证实对比内容、解码媒体、图形选择、过渡关闭或处理准备。所有编写的图表都被扫描,包括不活跃的图表。

结果包括 portableDeviceDependencies(Python: portable_device_dependencies)为生产设备,明确选择移动。每个项目都有设备 ID、图形 ID、作者启用/过渡旗帜、状态、图形资源使用和输出先驱节点 ID。地图的意思是图表、角色、生产点和有限的终点轨道同意。故障设备没有报告处理依赖性。已过时的启用设备保留所有记录的图形资源使用。失去的图表、角色不匹配、失去的生产点,无效连接和即时周期分别报告。检查检查输入和节点信号类型和宽度,命名和要求的端口,终点独特性,单一的音频输出,并在切断进入边缘后,以明确有效的延迟节点进行审查。此检查包括从输出中分开的节点。此前列表从未提交选定的图表的资源使用。没有执行时间表或临时自动化。一个地图图带有路由报告。它通过频道设备ID和效应/用途插槽宽检查独特的所有权。它报告每个作者侧链按准确的目标PortId,拒绝未提供的终点,双重目标,同频道或主来源,非效应目标,并在路由结果中错误地表示宽度。缺乏有效的启用连接的需要图形侧链端口显示在缺失的RequiredSidechainPortIds(Python: missing_required_sidechain_port_ids)。可选不连接的侧链不会出现。路由仅检查声明,并且不评估旋转、触摸信号、路由周期或自动化。

当当前的生产文件存在时,生产路由(Python:production_routing)报告声明频道依赖图。边缘区分正常输出、发送和侧链;每一个包含其终点和作者允许的旗帜,适当。问题携带生产相关的 JSON 指标和代码。图表包含残疾发送和侧链,因为底部的托波学是作者。解决边缘的确认循环需要先例;如果没有循环被发现,但路由问题存在,则循环状态是无限的。没有本地港口验证、点击评估、延迟补偿、频道自动化评估或直播计划进行。

播放报告直接列出保存默认选项的 Production Audio Region 前提条件;当 Production 缺席时,它是零。常规不变的区域和保存的 Comp 的材料化输出被检查为轨道频道所有权、音频源类型、声明源框范围和明确包装绑定。混合普通区域,采取候选人和不活跃的计算结果保持并报告不需要这个有限视图。选举冲突或缺席声明被报告。阅读此处与 portableDeviceDependencies 为所选的 DSP 资源。访问/现场播放,频道和区域自动化,有效的路由,解码的比特和所有过渡播放依赖仍然不在报告中。

当生产存在时,存储Renderers(Python: stored_renderers)报告宣布插入国家资产和保留的租赁协会。原住民状态检查了插件描述器和资产的目的以及明确的包装内约束。 要求BySavedSelection 适用于启用原住民设备的声明状态,包括启用过渡设备; 可携带选择的设备的保留原住民状态是从其 DSP 依赖性中分开报告的。没有 plug-in 加载。保留的替代品查看生产点,设备/图形/源频道参考点,安全覆盖坐标,音频源连接和区域源ID。替代记录永远不会允许,抑制或取代播放,并且报告不证实时间覆盖,音效等级或真实的播放器的可用性。

inspectAudioVisit(planId, visitId, maxChecks) (Python: inspect_audio_visit) 检查一个准确的订单Finite Score Visit with Production。它返回交叉的 Take Group ID,所选择的 Comp ID 或 null 和选项来源(保存或访问),以及可选普通区域的源点列和所选择的物质化输出。每个列都命名其区域、源资产、基于零的源部分指数和半开源点间隔。呼叫器将组/部分和区域/部分交叉点和速度集成步骤与 maxChecks 限制。通话将保存的旗帜和原始包留下不变。它拒绝不一致保存的区域选择,未解决或过度覆盖的源部分和对所需访问的双重或非干扰的过度。它不适用于免费直播政策、核心轨道实现、生产自动化、框/框转换或DSP。

inspectLiveAudioComp(groupId,选项) (Python: inspect_live_audio_comp(group_id, **选项))解决一个免费发射,没有持久状态。支持的模式是固定、手动、循环、随机和重量。默认或缺席的 LiveSelection 已固定。按政策适当,请输入手动 Comp ID(或零/无),以零为基础的启动Index,或由呼叫器提供的单一单元Draw in [0,1]。一个失去的启动指数/下载或不提供的手册 Comp 返回已保存的选择,有落后原因。残疾的作者候选人,残疾的呼叫者值和不一致的保存区域选择提高诊断。返回的物质化区域 ID 不允许或启动它们。API 不会创建随机引导,也不会改变终端访问选项。

有限 Visit 报告还包括原始边界、从零开始的 Visit 相对边界，以及 visit-entry、continuous 或 hard-cut 进入标记。continuous 仅表示同一 Visit 内源数据相邻。每个 Region 切片含 Visit 相对边界及原 Region 内的偏移和时长，以保留淡变的输入坐标。fit 模式的 phase 用起止分子字符串和共享分母字符串表示精确解码帧坐标。native 模式从 Region 起点积分原乐曲速度，包含 Visit 跳过的源时间。有已声明的 Production audioSource 采样率及可用速度图时，返回两坐标的约分分数和窗口耗尽状态。native phase 与 Comp 裁切检查使用原 Core JSON 中精确的十进制 BPM 标记，中间约分的分子与分母上限为 4096 位。元数据或起始速度缺失、图无效或无序、精度上限分别有独立状态。耗尽仅按声明的 Region 窗口评估，不解码或裁剪返回切片，也不产生包络增益、实际采样舍入、拉伸或音频。

inspectProductionAutomation(sourceTick) (Python: inspect_production_automation(source_tick)) 评估每个作者在一个原始 Score Tick 生产线。结果行标识路线和准确的目标,静态、点、线性、持有、未解决的基线或外部区域状态。在第一点之前,在可用时使用标记静态属性;不透明的设备参数值保持零/未解决。一个区域路线在其半开放寿命之外不活跃。管理的 Take/Comp 区域不能被针对。错误的线条、双重目标、域外值和双重点/目标引起了诊断。一个明确的设备点是正常的声明,插入参数可用性留给主机。请求不会在 Ticks 之间携带状态,也不会发出事件或修改区域。

inspectPlaybackAt(sourceTick) (Python: inspect_playback_at) 将源点自动化放在保存的 Comp 选项上,而不会修改存储的旗帜。它列出其作者寿命包含Tick,其有效的区域和持有频道模特旗帜的地区,以及直接音频源检查可选不模特地区。频道变量被告知是单独的,因为一个侧链可能仍然消耗源。它还返回有效的设备启用/过渡旗帜和重新评估的移动DSP和宣布的原住民国家前提条件。可用的过渡设备保持其前提条件。路由子报告保留了声明的允许旗帜和标签,每个解决的边缘通过,残疾,混乱,或未解决在所需的点。它适用于向可听的边缘发送启用自动化和源头,并适用于跟踪和目标设备启用侧链。可携带的侧链门需要地图和港口;本地港口可用性未解决。Sidechains 永远不会为 masterPathChannelIds 做出贡献,该项目列出了当地门后可能的主路线,并为无效或循环声明提供零。路由报告包含一个单独的子报告,当声明路由可用时。它列出所选的源渠道,其子组,具有可听的路径,以便在潮流后掌握,并与可能选择的上流源的本地通行侧链。单人公交车可用性使用输出和启用发送,而侧链从未选择来源。该报告不评估实际的触摸信号、访问/直播过渡、源框耗尽、显示器可用性或输出听力。

通过发送边的 `tapPoint`（Python 为 `tap_point`）确定推子是否影响发送。该值源自保存的 `preFader`，即使发送停用也可读取。输出边没有发送抽头。[MIDI 冻结与发送示例](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

inspectVisitPlayback(planId, visitId, visitTick, maxChecks) (Python: inspect_visit_playback) 将一个最终的访问相关的 Tick 与生产播放检查相结合。所需的点必须在访问中,除非其结束。访问结果包含分区地图、跨组选项和单点列在所需位置。播放结果使用地图的原始来源Tick,包括自动化和本地路由。一个明确的 Visit Comp 超级取代了仅管理的输出不适当资格为此查询。区域选择标签仍然确定保存的分类;有效的模糊和来源前提状态反映了过度。常规区域模具仍然受自动化。scoreTracks (Python: score_tracks) 存储报告 Track enablement, explicit Visit Part or Plan fallback realization, optional Production track-channel binding, and the channel Solo/master-path flags when known. fixed-input identifies Track-level eligibility only; open requires external realization and unspecified remains unresolved. 固定输入仅识别 Track-level 可选性; 需要外部实现,而未确定的则不解决。故障的核心轨道不会改变生产音频区域。固定事件 / 固定事件报告包含活跃的作者笔记门和 MIDI 引用,准确地在所需的来源点击支持的固定轨道。门包括源攻击/释放,起点,切割和条件旗帜。缺陷的剪辑/笔记和概率零笔记被排除;概率永远不会被样本。针对的 MIDI 事件识别活跃、条件或不活跃的目标门。固定核心轨道使用从保存的选项或准确的计划/访问过渡中进行实质化计算剪辑,包括明确的零对沉默。取候选人剪辑仍然被排除,存储的旗帜保留。查询检查会员的所有权、间隔、保存旗帜和输出存在,以便源持有组合。它检查了在一个带内超越候选人剪辑,在一个计算机内超越输出剪辑,在同一轨道上超越群体,以及不受管理的剪辑跨越一个群体。允许接近半开放间隔。一个可选的 Section anchor 必须单独解决并跨越 Take Group。可选的父母必须在同一组中解决问题,其祖先必须是阿西克利。对于检查固定轨道,所有保存的 Core Take Group 超级字符必须指定独特的终端计划/访问对,将组范围与实际选择的源部分交叉,并在同一组中指定一个 Comp 或指定零。只有所需的夫妇会影响所报告的事件。Core Visit Inspection 还检查所有 Core Take Group 的独特集体 ID、有效的所有者轨道和集体本地存储的活跃组合或明确零。生产音频播放存储诊断不效的Take Group频道和未解决的存储活跃的 Comp ID在音频访问或直播分辨率之前。获取的现场政策候选人必须分别参考当前的本地组合,并满足模式特定的重量规则。选择历史需要严格增加序列值,并可能保留已删除的 Comp ID。无论是直播政策还是历史都不会提供最终的访问选择。Audio Visit 检查还验证了所有存储的 Production Audio Take Group 超级,包括其集体本地 Audio Comp ID。另一个访问中的过度排序不会影响所需的音频滑板。Audio Take Group Section Anchors 必须独特地解决并交叉组。父母接收必须在同一音频接收组内解决,没有周期。候选人区域间隔在一个音频带内必须分开。在同一频道上,Audio Take Group 列必须分离,而未管理的区域必须在这些列之外,即使是混乱。Audio Visit 检查还检查了所有 Production Audio Take Group 的订购、完整的 Audio Comp 地图,包括不活跃的 Comps。源部分必须匹配所谓的带的音频区域,并匹配其间隔。一个完全沉默的 Comp 必须有空白的产量,没有过渡。过渡窗口必须严格包含不同来源候选人之间的联系,适合候选人和邻近的选择范围,并且不加入。只有 rendered output 允许 equalPower 或 customRendered 过渡。对于区域输出,每个过渡必须匹配一个确认的线性过渡,出发的过渡和入门的过渡等于过渡长度。每個宣告的窗口都需要相匹配的超層。计算候选人和输出区域,包括显示输出,必须匹配 Take Group,保持区域内的总节奏时间,并在声明的 audioSource frameCount 中选择一个积极的框架窗口。这些检查使用甲状数据。Audio Visit cropChecks (Python:crop_checks) 报告对区域模式计算输出的准确、不同或未解决。一个源选中包含的过渡免费输出与该候选人进行比较:适合使用准确的阶段和速度比例,原住民使用集成框位置和耗尽限制。不同报告与理想比较的差异,包括可能的分裂环节。 gainStatus(Python: gain_status)分别比较存储的候选人和输出收益Db. idealFrameRange(Python: ideal_frame_range)展示了理想的开始和结束作为准确的数字和名称线,当可计算时,如TypeScript中的名称字段和Python中的订单对。一个名称不同于 1 显示一个分裂的终点. fadeStatus (Python: fade_status) 报告准确或不同,当候选人的完整拉姆或平面范围可以由输出区域字段代表。该报告不授予旋转规则或证实 rendered output 或音频解码。每个受检查的核心MIDI Comp地图必须以经典顺序覆盖其组,无缺陷或过渡。每个源区都必须符合所谓的Take中提到的Clip。沉默的地区没有来源参考。可选的笔记链接必须与候选人和输出笔记在相关组和 Comp 分别,与独特的来源/输出对。可启用的输出笔记门与非零概率不应跨越明确的沉默。这些支票共享现有活动过渡预算。目前的 Clip Choice 只允许在已保存的 Clip 旗帜下启用选定的候选人中的 Clips。明确零排除所有会员。共享单组中的剪辑跟随选定的候选人。由非当前选项、未解决的Clip Choice依赖或多组会员关系影响的轨道在未支持的TrackIds(Python: unsupported_track_ids)中报告。Clip、Note、MIDI、Clip Choice 和 Core Take Group 扫描共享事件通行预算,与音频通行分开. midiEntryWarnings (Python:midi_entry_warnings) 报告未针对的控制变更、程序变更和 Pitch Bend 在适当的剪辑上,在当前连续源运行开始之前。每個警告都會識別以前的事件、執行入口 Tick 和作者渠道,或零,如果渠道被忽略。警告表明潜在未解决的外部 MIDI 状态. busId 和 busStatus (Python: bus_id 和 bus_status) 报告逻辑 Bus 参考和声明状态: 已解决, 未解释, 缺少, 或 双重. 有效频道(Python: effective_channel) 使用作者事件频道, 继承一个错过的频道在单频道模式, 并是零 如果事件和单频道跟踪不同意或没有可用的频道. midiEntryOrder (Python: midi_entry_order) 报告不针对 CC,程序变更和Pitch Bend存储在当前连续运行输入时。每个行都包含事件路由、适用的CC号、存储的MIDI值以及有效订单密钥(默认1)。在同一解决的公交车和频道上重复的密钥是连接密钥。缺少的巴士分辨率或频道是未解决的路径,单一关键在这个检查的子组内是独特的。midiEntryState (Python: midi_entry_state) 报告最高订单密钥的值,每个解决的巴士、频道和参数。每个控制器都有一个单独的参数。如果多人写到相同的参数共享最高的密钥,其状态是附密钥,其值为零。该报告仅限于支持的子组中的输入事件。在 midiEntryState 中,程序更改显示存储的程序号码。单独的 midiEntryPrograms (Python: midi_entry_programs) 报告每个支持的输入在解决路线上的 Program Change 和其最新先前 CC 0 和 CC 32 在同一路线上在输入 Tick 上。缺少的比特是零。同一关键的银行写作,同一银行比特的最新写作,或同一关键的计划变更产生双重命令。没有这样的冲突的缺席比特产生失踪的银行。物理港口地图、状态过渡、设备启动和MIDI传输仍在请求之外。

参观播放报告中的每个行都包含玩Role和玩RoleSource(Python: play_role和 play_role_source)。源是访问部分、方向、轨道或零。Role override validation 使用当前 Visit 源间隔。本报告将现有笔记和MIDI事件留下无关。

结果保留 `original`, `score`得分路径、文件会员路径、无形和必要的无形文档路径以及未解决的外部资产ID。使用原始 ZIP 截图,以保存未修改的档案。可选的模糊文件及其标题仍然留在原件中。所需的无形文件分开表面,以便召唤者可以阻止需要他们的语法的操作。外部资产从未被征收。外部 `warn` 被描述为未解决的; `fail` 描述者上升 `SDK.UNRESOLVED_RESOURCE`.

ZIP 支持涵盖单磁盘 ZIP32 和有限的 ZIP64,存储和原料 Deflate, ASCII 或明确标志 UTF-8 NFC 会员名称,无百分比标志,可选目录输入,以及未签署或签署的数据描述器。ZIP64 支持包括固定终端记录和成员额外字段 0x0001 用于终端值。CRC 和尺寸必须符合目录。其他额外的字段,一个可扩展的 ZIP64 数据部门,非 ASCII 代码遗产和 Unicode 路径额外的字段,加密输入和多磁盘档案仍然在这个有限的阅读器之外。轻量级预定仅的API仍然需要一个大小的本地模型标题。Unicode 路径仅限于 Unicode 15.0.0 直播。Python SDK 还支持 Python 3.11 中的 Unicode 14 标准化数据库,并提供 Unicode 15 的组合类的附加功能。碰撞密钥是 NFD 路径的完整默认 Unicode 15.0.0 案例文件夹的 NFC。Manifest lookup 使用准确的解码路径,而本地名称必须匹配中央地址字节。不安全的路径、标题不一致、CRC错误和缺席或额外文件会员被拒绝。已验证的活跃伴侣版本和可用的 Score/Production 插件以及明确的资产链接。Manifest 阅读器检查关闭的根和描述物体,所需的字段,可选的字段类型,角色/版本和支持的组合的本地链接。它接受自愿的会员在对象评估的代数据和扩展。对于Generation Exchange 1.0/1.1、Efficient Exchange 1.0、Implementation Profile 1.0 和 Lite 1.0,它检查了所宣布的补充角色/版本以及准确的付费差异配对。这些支付负担在结果中仍然是模糊的。一般 JSON Schema 通过旧组合的验证,完整伴随/补充方案,音乐语法和完整依赖关闭仍然开放。

`SDK.INVALID_MANIFEST` 覆盖被拒绝的描述形式和协议检查,包括SHA-256,长度,尾巴和强制性错误。 `SDK.INVALID_PACKAGE_HEADER` 它还覆盖了故障的中央/局部ZIP结构和CRC故障。 `SDK.UNSUPPORTED_FORMAT` 覆盖本阅读器之外的有效或未识别的物理变量和版本。

<a id="local-diagnostics"></a>
## 地方诊断

`SdkError` 展示 `diagnostic.code` 和 `diagnostic.message` 在两条线上。消息包含有限的论点描述和错过资源内容。这些代码是本地SDK代码,而不是OSTF线条协议代码。

| 代码 | 现有意义 |
|---|---|
| `SDK.INVALID_ARGUMENT` | 无效输入类型、无效/不可携带数或不可复制输入视图。 |
| `SDK.RESOURCE_LIMIT` | 输入、输出、JSON 深度或数点长度超过检查限制。 |
| `SDK.OUT_OF_BOUNDS` | 所要求的间隔在保留的完整输入之外。 |
| `SDK.UNSUPPORTED_BUFFER` | TypeScript 源在支持的本地 ArrayBuffer 范围之外使用备份存储。 |
| `SDK.CRYPTO_UNAVAILABLE` | 所选择的主机 SHA-256 API 不可用或未完成。 |

Python 拒绝未支持的 Buffer 出口商 `SDK.INVALID_ARGUMENT`它从来不接受一般的记忆视图,然后假装保证共享记忆的原子性。这些强制性特定的输入差异不会改变接受相同的比特的身份。

<a id="sdk-contract-coverage"></a>
## SDK 合同覆盖

表描述了在 TypeScript 和 Python 中可用的可观察的工作。行动团体在 [SCOPE.json](../../../../sdk/SCOPE.json) 区分部分支持与需要批准或执行路径的操作。适用于每个 API 的文档和版本限制。

| 5.4 SDK 合同的概念操作 | 可用的路径或剩余的工作 |
|---|---|
| `openProject` | Core 和 OSTFP 读者保留原始字节,并检查已宣布的会员、支持的角色和联系。支持的版本组合和验证深度因输入点而异。 |
| `describeCapabilities` | 宣布六个有限的 Lite、Expression、Portable DSP 和 Reproductibility 优惠。其他操作需要单独的能力证据。 |
| `selectOffer` | 检查在一个报价中确定的要求。运行时间依赖、私人词典和世代报价解决仍然是主办责任。 |
| `makeInventory` | 作者 关闭 `full-project` 或 `musical-snapshot` 相应的固定 5.4 OSTFP 的存储。 |
| `readBlobRange` | 实施 Efficient Exchange 1.0.0 请求/回复路径,使用主机授权的不可变的完整泡沫。主机提供其访问政策和存储适配器。 |
| `readFragment` | `resolveEfficientFragment` 返回本地选项和明确的错误,以便对一个包装的存储。直接依赖可以报告为链接核心资源。过渡关闭仍然不完整。 |
| `makeProposal` | `makeEfficientProposal` 作者固定 1.0.0 提供包装,并检查两个关闭的截图的实际文档。发送者将两份已验证的存储单独交付,并将失踪的完整布局转移。 |
| `stageProposal` | `checkEfficientProposalResources` 和 `EfficientTransactionStore.retain/refresh/accept` 重建和检查本地输入,报告错过的巴特,并保留主机决策。主机提供存储、能力和权威政策。 |
| `queryTransaction` | 交易商店查询保留了准确的身份或消化状态。缺席或错误的记录产生 `SDK.STALE_ARTIFACT`是的终止可以作为终端状态保持。 |
| `commitProposal` | `EfficientCommitHost.commit` 比较现有存储,并重复保存的收件。主持人提供权威和原子写到其项目的现场存储。 |
| `discardProposal` | 主持人可以按被拒绝的方式结束一个准确的保留交易。应用和其他终端结果保留。布洛布的寿命属于主持人。 |
| `expandLite` | 对所选 Lite/Core 版本的准确时间/默认/ID 扩展。 |
| `collapseToLite` | 明确的项目和损失报告,数据超越Lite子组。 |
| `interpretExpression` | 评估一个笔记速度地图在得分时钟。返回与评估项目相关的实施报告,包括贡献线条和未解决的冲突。 |
| `renderPortableDsp` | 从复位状态开始按图的采样率串联处理单声道或立体声 float64le 帧。支持固定增益、整数延迟、硬削波、tanh 饱和、二阶滤波和内联 FIR。 |
| `submitGeneration` | Fixed Generation Exchange 1.1 提交检查和供应商检查点 APIs 承认,重新播放和取消工作,并发布候选人。主机提供验证的运输和发电机。 |
| `recordObservation` | 作者为无条件固定 1.0.0 索赔与本地资源链接的原生测量比特保存和 JSON 等级观察。 |

现有6.0要求将由决策草案和实施工作确定。继承的概念名称提供追踪性;它们不规则单一的阶级层格,也不要求每个语言同时执行每个功能。

<a id="future-verification-supplied-here"></a>
## 未来的验证在这里提供

兩個固定已知反應比特 vectors 由連結分配。TypeScript 测试来源还涵盖视图外套、突变隔离,并拒绝共享支持。兩個測試來源都覆蓋了呼叫器的突變,JSON改變後有意義的比特差異,錯誤的限制,零長度終端範圍,資源超過和外限副本。

在创建此启动器时,这些测试文件、示例、示例或构建指示中没有命令执行。他们不确定方案符合性、包装保存、终端互动性、音频行为或生产准备。在适用的开发任务执行时记录项目进展/证据文件中的实际未来的结果。

<a id="lite-expansion"></a>
## 稍微扩展

`expandLite(value, maxEvents)` (TypeScript) 和 `expand_lite(value, max_events)` (Python) 验证并扩展一片 JSON 逻辑值的 Lite 1.0.0 到新鲜的 Core 5.4.0 对象。事件限制计算部分、发行集会活动和笔记。残疾值报告路径。使用 byte API 查看原始 JSON 编码和数码传说。

`expandLiteBytes(source, maxByteLength, maxEvents)` 和 `expand_lite_bytes(source, max_byte_length, max_events)` 保留精确的Lite bytes `original` 并将扩展的逻辑文件返回 `core`是的重复使用限制 UTF-8 JSON 阅读器,包括双重关键检查,并拒绝数值传说,其十数值在旋转时会改变,包括节奏和笔记时间。宣布的Lite时间网单独检查。在需要核心比特时使用单独的转换输入点。

`convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents)` 和 `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events)` 返回原始和输出比特序列与其 SHA-256 和比特长度。TypeScript 是无同步的。输出 JSON 切割可以区分连接。身份描述了实际返回的比特。通过报告位置请求转换报告。

`collapseToLite(value, maxEvents)` 和 `collapse_to_lite(value, max_events)` 接受一个单独的核心 5.4.0 逻辑值。它们只返回Canonical Lite 1.0.0,当重新扩展播放所有 JSON 数据,包括 ID 和序列命令时。使用单个比特转换输入点为艺术品身份或下面的 OSTFP输入点为包装的分数。

`convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents)` 和 `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events)` 返回原始核心比特、序列化 Lite 比特以及 SHA-256 和 byte 长度身份。核心数字必须在不改变十数值的情况下生存和序列化。TypeScript 是无同步的。

严格的崩溃上升 `LiteCollapseError` 其结构性拒绝。它保留 `SDK.UNSUPPORTED_FORMAT` 和展览 `pointer` (RFC 6901源位置,根空) 和 `reason` (外部子组、源成员、缺席成员、序列长度或不同值)。现有领域描述了第一个问题。问题收集报告高达64个发现,并被挖掘表明,已发现额外的发现。早期转换故障可以阻止完整的比较。JSON 折叠、候选人验证和资源限制错误保持其现有 SDK 错误。

对于一个候选人得分,首先将其设计到固定核心,然后将该项目的 URI 交付到严格的 Lite 转换器。项目中的一个子标题产生了一个 `unsupported-field` 找到了 `/song/subtitle` 在一份被拒绝的报告中它的源头标记识别了预定的 5.4.0 位元。投标结果分别保留编辑候选人。 [工作周围之旅](DEVELOPER_GUIDE.ja.md#lite-100から候補coreへ楽曲を渡す)

`convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents)` 和 `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events)` 严格崩溃一个确认的分数 - 仅是STFP与匹配的Manifest和分数标题。护照 `null` 以 TypeScript 或 `None` 在 Python 中,项目 ID 必须生存。转换器随后报告 `identity-change` 在 `manifest.json`'s `/projectId`是的提供匹配 ID 只有当呼叫者知道它是可分配的插件代数据时。拒绝者识别示范、分数或个人伴侣使用 `documentPath` / `document_path`是的源身份包含原始档案。

所有三个 Lite 比特转换器都接受可选报告位置。护照 `{sourceUri, outputUri}` 作为最后一个TypeScript论点或 `locations=LiteConversionLocations(source_uri, output_uri)` 在Python。成功的结果包括 `report`, OSTF-Lite-Conversion-Report 1.0.0 实施报告。SDK 记录了 URI 线与实际身份相结合,而无需访问这些位置。在任何比特崩溃输入点的结构拒绝情况下,LiteCollapseError在提供源 URI 时会携带一个拒绝的报告。它识别了准确的来源,地图观察到失去输入的问题,并忽略了输出论文。

OSTFP拒绝问题,每一个可以携带文件路径。该报告可以列出来自同一档案的 Manifest 和 Score 发现,现有顶级错误字段描述了第一个问题。一个失败Lite验证的候选人在源根中被报告,当更具体的源位置不适用时。一个分数与两个旋律轨道的报告 `multiple-tracks` 在 `/tracks`是的当严格重新扩展时,文本、句子、单位或调整序列的长度会改变,则发现使用 `lyrics-structure` 在那条路的指标上。

在严格的崩溃期间,候选人检查提供速度、测量器、部分范围、板位置和标签以及时间、地点和速度的源位置。缺少的值位于其包含物体上。

如果固定 OSTFP 存储与其分数标题不同的 Manifest 标题,则被拒绝的报告包括 `unsupported-field` 為 `manifest.json` 在 `/title`是的音乐损失使用真正的得分成员路径。写作部分记录 `notation-data` 在 `/notation`是的剪辑局部MIDI控制事件记录 `midi-expression` 在他们的 `midiEvents` 阿里。该报告确定了完整的输入档案,并忽略了输出论文。

`projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)` 和 `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)` 接受现有歌曲数据字段的明确无情选择:字幕、描述或语言。歌曲级别的语言序列与任何文档语言分开。每个被遗忘的字段都记录在所需的许可损失报告中。剩余的核心值必须通过严格的圆圈比较。结果保留了原始源字节。

投影被拒绝时，捕获 LiteCollapseError 并读取报告。源标识覆盖完整 Core，包括允许省略的字段。损失项指出仍无法表示的内容，未声明输出产物。无效的省略请求以及超出字节或事件上限各有独立诊断。

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。

[从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection)

`projectOstfpToLite` · `project_ostfp_to_lite`

传入项目字节、归档限制、允许舍弃的包装项目 ID、输出字节与事件数上限、允许省略的 Song 字段和输入输出 URI。指定的字段必须存在。成功报告标识归档与 Lite 输出，并逐项给出 Score 成员路径和 JSON 指针。项目 ID 或标题不符，或含有额外的素材、绑定或制作文档时，转换将被拒绝。

[rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp)

显示导出操作前，先读取已安装 SDK 的能力声明。独立 Score 使用 Core 对应的声明，项目使用 OSTFP 对应的声明。两者均有输入条件。实际转换文件并检查报告后，再分享和弦进行。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="core-to-lite-result"></a>

<a id="handle-a-core-to-lite-result"></a>
### 处理 Core 到 Lite 的转换结果

`convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields?)` 和 `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, *, omit_song_fields=None)` 复用独立 Core 到 Lite 的转换操作。默认执行严格往返检查。使用非空列表授权省略指定 Song 字段。完整或部分结果包含 Lite 候选和现有转换报告。拒绝结果仅含拒绝报告。无效参数、损坏输入和资源超限仍使用对应的 SDK 错误。报告中的位置供调用方识别制品。 [JavaScript 例子](../../../../examples/sdk/lite-projection/result.mjs) · [Python 例子](../../../../examples/sdk/lite-projection/result.py)

两个 SDK 生成等价的 Lite 数据，但数字序列化形式可能不同。请将报告中的输出摘要与对应 SDK 返回的字节核对。

<a id="ostfp-to-lite-result"></a>

<a id="handle-an-ostfp-to-lite-result"></a>
### 处理 OSTFP 到 Lite 的转换结果

`convertOstfpToLiteResult` 和 `convert_ostfp_to_lite_result` 对项目归档应用同一结果契约。传入归档字节、归档限制、可省略封装的项目 ID、输出字节和事件上限以及制品位置。未指定封装 ID 时，严格操作检查能否保留项目身份。授权省略 Song 字段时必须提供封装 ID。拒绝项包含成员路径与 JSON Pointer。源身份覆盖整个原始归档。 [JavaScript 例子](../../../../examples/sdk/lite-projection/result.mjs) · [Python 例子](../../../../examples/sdk/lite-projection/result.py)

<a id="conversion-worker"></a>
<a id="host-conversion-worker-v1--branch-preview"></a>
## ▁主机转换工作人 v1 分机预览

Run `python -m ostf_sdk.conversion_worker` 超过私人二进制管道,用于一个能力查询或一个预览和决定. 使用 `exchange::call(std::istream&, std::ostream&, const std::string&, const Bytes&) -> Reply` ▁从捆绑的 C++20 示例中交换 UTF-8 元数据和生分数字节。 ▁主机在采用相同结果之前会选择音轨并批准损失. [框架、选项、出错代码、限制和取消](../examples/sdk/conversion-host/README.md#wire) · [已安装客户端](../examples/sdk/conversion-host/README.md#en) · [Cases](../../../../examples/sdk/conversion-host/cases.json). ▁没有现有的 CLI 语法变化 。 独立于 SDK 版本字符串的 Probe 协议可用性 。 用于可编辑相声分数 [语音- 导入- v1](../examples/sdk/conversion-host/README.md#voice-input) ▁从SVP 113, VS-Q 4 或 USTX 0.6▁到 Core 6.0.0,空选项。 ▁审查 `report.notPreserved` ▁在接受之前, 匹配路由配置以选择内置 `voices-v1` 以可选方式导出 `voiceIds` 或 [部分选择](../examples/sdk/conversion-host/README.md#voice-parts) ▁通过 `parts` 可选的 `primaryTrackId`是的使用 `report.lanes` 将输出行映射到源音轨和声音。 ▁为 DAW▁项目选择 [▁可编辑安排 JSON](../../../../examples/sdk/conversion-host/arrangement.json) ▁通过 `arrangement@1` ↔ `dawproject@1.0`. 导入选项 `resolveNotes: true` 扩展音符循环和共享音符. 用于 [混音器和音频循环规划](../examples/sdk/conversion-host/README.md#mix-loop)检查 `report.mixer` 请求 `resolveAudioLoops: true` 与 `normalizeAudio: true` 用于重复 `report.audioWindows` ▁每个片段的条目。 原环被保留. [resolveClipTiming](../examples/sdk/conversion-host/README.md#clip-timing) 扩展共享音频引用并计算播放的回放范围,用于播放Stop和基于第二位的放入. ▁可编辑的 WARPS▁通过的 Omit 选项 。 检查 `report.clipTiming` 选项 `warp` ▁每个正常的源窗口。 DAW项目出口用途 [renderClips](../examples/sdk/conversion-host/README.md#clip-render) 以增益、循环和淡出的方式嵌入已修饰的音频,作为PCM24 WAV。 将每个剪辑索引与源 WAV 文摘和审查捆绑 `report.renderedClips` ▁在接受之前。 选择选项会保存普通导出 。 用于 [▁基于拍取速率的曲速、相位、投出幅度和投出保存](../examples/sdk/conversion-host/README.md#clip-warp) ▁先探测导出路线. ▁每个选中的编辑可以包含 `warp` 和 `pitchRanges`. 缺少可选处理器返回 `unsupported` 与 `STRETCH_REQUIRED`. 同一协议支持 `musicxml@4.0` 和 `mxl@4.0` ↔ `ostf@6.0.0`,仅打印 `score-pdf@1` 输出,和 [SMF 0/1 事件交换](../examples/sdk/conversion-host/README.md#midi). 新的工人简介支助 [分数级 SMF](../examples/sdk/conversion-host/README.md#score-midi) 带有可选择的重叠政策, [和弦Pro▁导出](../examples/sdk/conversion-host/README.md#chordpro) 和 [音频资产转换](../examples/sdk/conversion-host/README.md#pcm) 带有可选的 DAW▁项目音频规范化。 [OSTFP▁只记分的操作](../examples/sdk/conversion-host/README.md#packaged) 使用宣布的版本对,可选的直接转换和全存档的新鲜度检查. 密码 [大型媒体简介](../examples/sdk/conversion-host/README.md#large) 添加 C++ 超载 `exchange::call(in, out, json, bytes, true)` 和单独的ZIP,带有SHA-256检查嵌入式音频. ▁对寄件者的立体标本,使用 [被制成- adio- v1](../examples/sdk/conversion-host/README.md#render) 专用管线 `python -m ostf_sdk.render_worker`. 提供修订,帧计数,取样率,目标,质量和相接相接的活浮32块. 工人返回已检查的编码预览、警告、散列和决定状态。 比较 `presentationFrames` 和 `decodedFrames` ▁在重播前进行记账 `trailingFrames`.

<a id="convert-vocal"></a>
<a id="vocal-project-exchange--python-cli-preview"></a>
## Vocal▁项目交换 ^ Python CLI 预览

用途 `ostf-convert convert-vocal SOURCE TARGET --preview`检查JSON,然后运行 `ostf-convert convert-vocal SOURCE TARGET --approve TOKEN` 使用它的 `approval` 数值。 ▁例如,将带有歌词的旋律从SVP转移到USTX,而无需中间Core文件. [安装和重放](../examples/sdk/vocal-cli.md#guide). 现有 `note_exchange.py` 实例保留其论点。 其输出选项不适用于新命令 。

使用两个不同的扩展名 `.ostf` (单位: 6.0.0), `.svp`, `.vsqx`, `.vpr`, `.ustx`, `.vsq` 和 `.ust`. 安装 LibreSVIP 2.9.3 单独使用信任输入和 plug-ins 仅限. ▁每个文件最多 4 MiB. ZIP 最多允许输入 128 成员名单 16 MiB 已扩大. 使用 1–8 单声道 1–2048 ▁每个音符,每个音符一个音符, 恒定节奏到 1000 BPM, 4/4,最多为 10 百万分点 480 PPQ. UST 实值 single-track. VSQ 财务报告和已审计财务报表 UST 出口要求 Shift_JIS 歌词. VSQX 产出用途 default_lang_id 0.

报告v1 (`vocal-notes/1`) 识别格式,代码版本,音轨,音符,节奏,仪表, `ppq`, `generatedSourceNames` 和 `generatedTargetNames` （轨道从 1 开始编号）， `notPreserved`, `projectionChecked` 和 `written`. 批准有约束力 `sourceSha256`,两种格式,报告范围、损失和 `projectionSha256` 超节奏 计分器和命令 per-track 音符开始、结束、投出和歌词. 解码后检查时间和语言平等. 无法检测出原始代码遗漏. 随机 IDs 财务报告和已审计财务报表 ZIP 时间戳可能因呼叫而改变. 使用保存报表 `outputSha256` 用于实际文件。 预览会使用临时文件,并让目的地未受影响.

0出局返回JSON,2表示语法不正确,1报告诊断. `SDK.INVALID_ARGUMENT` 覆盖格式配对或呆滞审批. `SDK.UNSUPPORTED_FORMAT` 覆盖不可用的编码器,不支持的输入和失败的重放. `SDK.RESOURCE_LIMIT` 覆盖过大输入。 `CLI.OUTPUT_EXISTS` 和 `CLI.IO` 信号保存冲突或 I/O 错误。 永远不要替换一个已有的目的地。

<a id="dawproject"></a>
<a id="score-workspace--python-cli-preview"></a>
## 分数工作空间 ^ Python CLI 预览

`ostf-score-edit init|status|preview|apply|undo|export` 工作于一个私人的 SQLite 复制一个Core 6.0.0 或只得分的 OSTFP▁项目上. 开发轮对选择、修订、提议和核准产出进行核查,然后再承诺。 重启后, 上一字节仍可用于一个 Undo 。 [论据和诊断](python/README.md#score-workspace--python-cli-preview) · [Example](../examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="dawproject-10-notes--python-cli-preview"></a>
## DAWproject 1.0 ▁注- Python 键 CLI 预览

使用开发 SDK 移动核心 6.0.0 A. 新的安排 DAWproject 文档,或从注释片段创建新的核心分数。 [双向运行](../examples/sdk/dawproject-cli.md#en). 先前的例子仍然有其自己的论据。 ▁不隐含放出轮子或主机集成.

- `ostf-convert export-dawproject FILE.ostf --preview`
- `ostf-convert export-dawproject FILE.ostf OUTPUT.dawproject --approve TOKEN`
- `ostf-convert import-dawproject FILE.dawproject --preview`
- `ostf-convert import-dawproject FILE.dawproject OUTPUT.ostf --approve TOKEN`

▁审查JSON报告,然后通过 `approval` 字段为 TOKEN。 ▁它约束来源,候选人和报告,而不是用户身份. ▁这两个步骤都重新开放候选人,并比较标题、音轨顺序和名称、节奏、仪表、持续时间、投球、音符边界和速度。 报告v1包括: `profile` (`dawproject-notes/1`), `sourceSha256`, `outputSha256`, `projectionChecked`, `written`,跟踪和笔记数, `durationTicks`, `ppq`, `tempo`, `meter`, `notPreserved` ▁在出口方面, `defaultedVelocityCount` (默认) 100). 剪贴布局, 原版 IDs,歌词,调音,发布速度,音频和自动化不 round-trip.

▁每个文件以及每个未压缩的XML成员限为4 MiB. 仅接受存储或被分解的ZIP中的Project.xml和元数据.xmL. 使用0频道,每道1个全拍片段,1-8个1–2048个音符的中音音轨,4/4,恒定节奏可达1000 BPM,以480 PPQ最高可达1000万分滴. ▁比特小数可能与勾克网格不同,在小数点后18位最多为半个单位. 导入默认为已导入的笔记时缺少标题 。

输出 0 返回 JSON 。 退出 2 表示参数差 。 退出 1 报告关于▁stderr 的诊断,包括 `SDK.INVALID_ARGUMENT` 更改核准, `SDK.UNSUPPORTED_FORMAT` ▁对无根据的预测, `SDK.RESOURCE_LIMIT` ▁因输入量过大, `CLI.OUTPUT_EXISTS` 或 `CLI.IO`. ▁只有已核准的命令创建了新文件 。

<a id="import-musicxml"></a>
<a id="musicxml-interchange-documented-develop-profile"></a>
## MusicXML 交换( 已记录的开发配置)

`ostf-convert import-musicxml FILE.musicxml OUTPUT.ostf` ▁从未压缩的UTF-8分数分数为4.0的文档中创建独立的Core 6.0.0,其中分数为1-8对齐而未提供现有分数. 使用该 [钢琴实例](../examples/sdk/musicxml-playback/roundtrip.md) 以双手交换一个带跨工作人员显示的短语。 编辑到已存在的分数的现有预览/阶段操作保持其单独的相容范围.

使用 1–64 量度,每个部分一个固定正分值,初始度量和节奏,完整的声音,以便 full-measure 语音备份 2,双倍或 treble/bass 钢琴,和 SDK 节奏网格. 初接使用隐含的量度 0. 期限必须准确转换为 480 PPQ. 投入和产出仅限于: 1 MiB. 重生成 IDs, 剪辑布局, 部分 ID 财务报告和已审计财务报表 XML 格式可能有所不同. 检查过 re-export 必须与已规范化的匹配 XML 结构. 进口商可在某一计量范围内将一个不附带条件的单一投出点或最多由8个不同投出点组成的和弦分出一个带附带条件的数值。 SDK 网格. 第八、季度和半个笔记和 double-dotted 支持季度和半个笔记. 分司,每个 `dot` 必须是空的,▁没有属性, 紧接着 `type` 或前一点. 点数和基值必须与确切持续时间相匹配. ▁它检查了确切的总持续时间,发音,语音,工作人员,干词和攻击歌词. 进口报告补充: `splitNoteCount`,原始音符的数量在所有部分相分(现有音符为零). ▁这并不能保留原刻. 和弦成员必须处于上升的投出顺序,发音和持续时间相同. ▁每个成员分别计算在 `splitNoteCount`. 歌词在他们自己的投出点的起步段上保持. 拒绝不平等的大门或不一致的书面价值。 明确的休息时间可以为每个声音分别保留分组。 进口商使用 `stage_notation_rests` 仅用于拼写与自动分数不同的空隙. 高达1024个习惯 每一部分必须从120克的网格开始 在一个量度 拖曳节外。 ▁现在可以输出经审查的休息组的现有分数。 ▁图纸和现有关系仍然需要相匹配的标记。 前后不一致的休息类型,点和不支持的标识被拒绝. 替代的注解,活字扩展,重复,布局或相冲突的部分时钟甚至会对有效的MusicXML造成拒绝.

[唱诗班交流](../../../../examples/sdk/musicxml-playback/choir-input.musicxml) 将每个笔记攻击的平面词组映射到书面事件 `notation.lyrics` 和一个匹配 `lyrics` 单位、对齐和语音。 ▁每个音轨和诗句生成一个单独的文档,语音和调音短语. 默认的分数为 1 . ▁一个非空白文本组件可能有一个音节值和一个简单的语言标记. ▁行名及上/下置为可选. 编辑时统一更新两种观点。 攻击时重复的段落数,平分线上接续的歌词,扩展行,通电话的超接和前后不一致的引用拒绝转换.

▁没有书面歌词,出口商也接受 SDK 音乐简介,每张明确的声音 lyric-bearing 音轨,每个声音一个文档和一个平面短语,每个对齐音符一个平面单位. ▁按音轨顺序提供声音 units/alignments ▁按注序排列. 输出使用诗文 1. 重新导入再生成 IDs 并添加书面歌词. 单独的发音和计时字段不能在此子集中被表示.

适用于 [综艺交流](../../../../examples/sdk/musicxml-playback/ensemble-input.musicxml)中,列出 score-part 顺序和顺序 IDs. 使用相同的公尺地图、取取和测量长度. 第一部分提供节奏. ▁其他部分可能重复同样的标记. ▁导出一次. 报告增加了多个部分。 `parts`,按部分计数,并汇总声音和导入的栏杆. 生成核心 IDs 使用情况 `p1:`, `p2:` 音轨、剪辑、笔记和注解参考文献等. 保留组顺序和 IDs (单位:千美元) re-export. 不一致的绑定或时钟停止了转换.

▁关于成功与否,JSON报告包括下面的导出身份和计数字段, `operation` = `import-musicxml`, `staves`, `regenerated` 和 `projectionChecked`. 同样的退出代码和无覆盖行为适用. ▁不支持的标记返回 `SDK.UNSUPPORTED_FORMAT` 或撰写诊断书,例如: `SDK.INVALID_ARGUMENT`. ▁此导入命令和被绑定的写入器只进行开发 。

<a id="single-score-mxl"></a>
### 单分MXL

`ostf-convert export-mxl FILE.ostf OUTPUT.mxl` 包裹已检查的 MusicXML▁导出 。 `ostf-convert import-musicxml FILE.mxl OUTPUT.ostf` 探测器 ZIP ▁按内容. 两种版本都保留 1 报告, `container` 依次设为 `mxl` 和 `musicXmlSha256` 内在的 XML. 源代码和输出摘要总是识别实际文件. 密码 ZIP 和分数各限于 1 MiB. 使用已存储或已减缩的条目, a UTF-8 `META-INF/container.xml` 最多16 KiB,▁一个本地根分和可选 `mimetype`. 追加资源、不安全路径、重复条目、糟糕的CRCs和不支持的压缩失败 `SDK.UNSUPPORTED_FORMAT`. CLI只写出新的文件. ▁见 [重放大小写](../../../../sdk/python/tests/test_musicxml_container.py).

<a id="export-pdf"></a>
<a id="export-a-treble-melody-to-pdf-documented-develop-profile"></a>
## ▁导出一个三重旋律到 PDF(▁文件化的开发配置)

`ostf-convert export-pdf FILE.ostf OUTPUT.pdf` ▁在为打印和报告撰写新的 A4 向量分数之前, 检查页面数、 交叉引用偏移和 EOF `structureChecked: true`. 使用带有可选选项的开发 Python 软件包 `pdf` 额外。 [分数、产出和限制](../examples/sdk/score-pdf/README.md#en). 原始输入未变.

输入最多为 1 MiB. ▁在 SDK 场序中提供一首 SDK旋律,单调语音 A3–C6, 480 PPQ, 1–64 条, 3/4或 4/4. 匹配识别桥单道4/4剖面图的无标注候选者,只有在与原始核心数据进行比较后再重建. ▁它的拼写,休息和分页可以改变. ▁这不能证实或批准承认。 和弦,小调,重复,十六和不支持的文本或布局被拒绝. 使用本地嵌入的▁TrueType 字体通过 `OSTF_PDF_FONT` 用于非 ASCII 文本(如果存在默认 Windows Meirio)。

退出 0 打印 JSON 与 `reportVersion` 1, `operation` = `export-pdf`, `pages`, `measures`, `notationRebuilt`, `sourceSha256` 和 `outputSha256`. 退出 1 报告 SDK 诊断,包括 `SDK.UNSUPPORTED_FORMAT` 用于缺失 PDF 支持,或 `CLI.IO` / `CLI.OUTPUT_EXISTS`. 退出 2 表示不正确的参数 。 不得覆写. 现有的转换命令不需要额外命令 。

<a id="export-musicxml"></a>
<a id="export-an-sdk-score-to-musicxml-stable-python-cli-contract"></a>
## ▁导出 SDK 分数到 MusicXML (稳定 Python CLI 合同)

`ostf-convert export-musicxml FILE.ostf OUTPUT.musicxml` (开发Python CLI. 使用此来打开注音编辑器中的 SDK 旋律. [示例和移徙说明](../examples/sdk/musicxml-playback/export.md)

命令接受SDK场序中Core 6.0.0 SDK旋律或钢琴剖面,可达一米B,一至64个度量衡,480个PPQ,一至八个对齐部分各有一至二个声音,MIDI投出12-127. 保持SDK的布局和标记绑定. ▁自定义非空白标题( 最多 256 个字符,▁无控件) ( 0, 1000) 和单个初始 BPM] 最多可有6个小数位被接受。 音符,和弦,领带,点,休息,被击-局部三重奏和五重奏,接车和仪表变化跟随SDK旋律网格. [组合小块和梁](../examples/sdk/musicxml-playback/roundtrip.md#grouped-beams) ▁在开发中Python CLI支持编号为一级和二级束,包括前向和后向钩. 和弦所携带的梁子上是他们的第一位成员. 进口重建初级间断,并在再出口时检查两级。 无法复制的束和清晰的OSTF手取平分符请求在保存前返回 SDK. UNSUPPORTED_FORMAT. 自动链接仍然支持 。 [静悄悄的皮卡](../examples/sdk/musicxml-playback/roundtrip.md#pickup-reader) 写成有明确的值来保留 第一次攻击的读者 跳过隐含的度量 停留。 早期SDK皮卡在再出口时被接受并正常化。 ▁在导入-▁musicml(▁XML 或 MXL) 上, [省略了抓取声音](../examples/sdk/musicxml-playback/roundtrip.md#mixed-pickup) ▁只完成初始隐含度量中一个明确编号的声音,没有备份或转发,以及每个后期度量中两个声音。 ▁可选添加的PickupRes数组列出每完成一个条目,其中包含基于1个部分的编号,语音(1或2)和持续时间Ticks (480 PPQ). 跨声音或部分的不均匀接取时间在保存前返回 SDK.UNSUPPORTED_FORMAT 。 用于 [▁对一个工作人员发出两个声音](../examples/sdk/musicxml-playback/roundtrip.md#tied-pickup), import-musicxml 填充在布置的笔记上缺失的干线方向 SDK 预测. ▁可选 addedStemCount 在所有部分插入干分数(零时输入). 无法复制的明确根或回结 SDK.UNSUPPORTED_FORMAT ▁在保存前. 命令创建了节拍标记和音速. 内部 IDs 财务报告和已审计财务报表 JSON 格式不交换。

保存前,请检查url=值 (帮助) CLI 重新打开生成的字节, 并比较歌曲, 时间轴, per-voice 投出和出入口、事件顺序、休息、工作人员任务、联系、小提琴和每起攻击的文字. 来源 IDs 属于本地到核心. 输出和重构的分数都必须符合 1 MiB. 无法验证的候选人在创建目的地前被拒绝. ▁这可能会拒绝先前没有重放检查而写入的输入. XSD 验证是一个开发测试,而不是运行时间依赖.

退出( E) 0 写出新的 UTF-8 MusicXML 4.0 文档和 a JSON 报告与 `reportVersion` 1, `operation`, `musicXmlVersion`, `measures`, `voices`, `sourceSha256`, `outputSha256` 和添加剂 `projectionChecked: true`. ▁多部分报告也载有: `parts`. 消费者应忽略未知的报告栏目。 退出 1 个报告无效输入 , `SDK.RESOURCE_LIMIT`, `SDK.UNSUPPORTED_FORMAT`, `CLI.IO` 或 `CLI.OUTPUT_EXISTS` 而不替换已有文件。 退出 2 表示参数不正确 。 现有指令不变. 已公布的1.1.27包中没有这个命令.

<a id="import-an-opening-tempo-from-musicxml"></a>
## 导入 MusicXML 起始速度

[稳定的进口合同和移徙](../examples/sdk/musicxml-playback/stable-import.md). 开发检查所选的季度笔记 BPM 和每个保存的回放节奏,然后启动 。 数值必须是数字和单位 (0, 1000)]. 超过最大升起量的选定节奏 `tempo-out-of-range`. 缺失、▁非数字或远程保存的 BPM 升起 `invalid-tempo-map`.

使用 TypeScript、JavaScript 或 Python 的 Conversion 组。输入为不超过 1 MiB 的未压缩 UTF-8 MusicXML 4.0 score-partwise 和不超过 8 MiB 的现有 OSTF Core 6.0.0。存在印刷节拍器标记时，请提供对应的起始 Notation 小节 ID。插入标记还需要未使用的标记 ID。

```ts
import { previewMusicXmlInitialTempo, stageMusicXmlInitialTempo } from "ostf-sdk-development/conversion";

const location = { measureId: "opening-measure", markId: "imported-tempo" };
const preview = await previewMusicXmlInitialTempo(xmlBytes, coreBytes, location);
const result = await stageMusicXmlInitialTempo(xmlBytes, coreBytes, {
  ...location,
  expectedSourceSha256: preview.sourceSha256,
  expectedBaseSha256: preview.baseSha256,
});
```

```python
from ostf_sdk.conversion import preview_musicxml_initial_tempo, stage_musicxml_initial_tempo

location = {"measure_id": "opening-measure", "mark_id": "imported-tempo"}
preview = preview_musicxml_initial_tempo(xml_bytes, core_bytes, **location)
result = stage_musicxml_initial_tempo(
    xml_bytes, core_bytes,
    expected_source_sha256=preview["sourceSha256"],
    expected_base_sha256=preview["baseSha256"],
    **location,
)
```

两个哈希分别标识预览所用的 XML 与待编辑的 Core。生成候选时请沿用小节和标记 ID。操作保留输入，并返回供应用审阅和保存的候选。播放 BPM 位于源 tick 0，印刷速度位于 Notation。候选保留精确的十进制表示。

所选指示中的 `sound` 元素还带有播放力度或踏板等其他指示时，会报告 `sound-content-not-imported`。当 `typeChild` 为零时，位置指向元素本身。严格暂存拒绝这些省略。允许省略时，返回部分转换的速度候选结果及相同的省略报告。

TypeScript 和 JavaScript 实现使用 Web Crypto 计算 SHA-256。已安装软件包的示例在 Node.js 中运行。

Implementation Profile 列出 `musicxml-opening-tempo` ，功能 ID 为 `org.ostf.sdk.musicxml-opening-tempo.v1`。限定声明列出 MusicXML 4.0 和 OSTF Core 6.0.0，其中 `maxProjectBytes` 表示基础 Core 的上限，声明文本另列 XML 上限。识别该功能的应用可以提供起始速度导入。通用查询对限定范围返回 `unknown` ，Core 超限时返回 `unsupported`.

| Outcome | 含义 |
| --- | --- |
| `complete` | 起始速度范围内生成了候选，且无已报告的省略。 |
| `rejected` | 选定的速度指示有省略，严格模式不返回候选。 |
| `partial` | `allowOmissions: true` 用于 TypeScript 和 JavaScript，或将 `allow_omissions=True` 在 Python 中允许返回候选，并在报告中保留相同的损失位置。 |

`MusicXmlTempoError.code` 标识格式限制、上限、输入变更和编辑冲突。示例包括 `unsupported-document`, `tempo-outside-scope`, `source-changed`, `base-changed`, `playback-conflict`,和 `notation-conflict`。Core 输入无效时可能引发已有的 `SdkError`. [可运行示例和测试数据](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="import-one-finite-repeat-from-musicxml"></a>
### 从 MusicXML 导入一段有限的反复

预览读取 MusicXML 4.0 和已有的独立 Core 6.0 Score。提供 JSON 映射，将每个 MusicXML 小节对应到 Notation 小节和 Core 段落。MusicXmlRepeatPreview 包含核对后的时间范围、拟议 Performance Plan 和三项输入的标识。

```python
from ostf_sdk.conversion import preview_musicxml_repeat, stage_musicxml_repeat

preview = preview_musicxml_repeat(xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml")
result = stage_musicxml_repeat(
    xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml", accepted=preview,
)
```

TypeScript 与 JavaScript 使用 `previewMusicXmlRepeat(xml, score, mapping, { planId })` 和 `stageMusicXmlRepeat(xml, score, mapping, { planId, accepted })` ，通过 Conversion 入口调用。输入为 Uint8Array。预览支持最多 1 MiB 的 XML、1 MiB 的小节映射和 8 MiB 的 Core。

暂存前请检查小节范围与 Visit 顺序。操作会重新计算已批准的预览。出现格式诊断时，默认返回拒绝结果，不提供候选。检查诊断后设置 `allowOmissions: true` 使用 TypeScript 或 JavaScript,或 `allow_omissions=True` （Python）以取得带相同损失记录的部分转换结果。设置前请先审阅诊断。已有相同计划时会保留 Core 字节。输入或确认内容变动以及不支持的演奏顺序会触发带诊断代码的 MusicXmlTempoError。 [小节映射与可运行示例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="import-one-finite-repeat-into-ostfp"></a>
### 将一处有限反复导入 OSTFP

两种 SDK 均接受含 Core 6.0 的 OSTFP 2.0。归档及解压后的上限均为 16 MiB，最多 256 个成员。可插入仅含 Score 的项目包，或包含一个静态路由 Production Session 的项目包。TypeScript 和 JavaScript 提供 `previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId })` 和 `stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions })` 可从 Conversion 和根入口调用。暂存前请核对成员列表及归档标识。候选项目包保留所有已绑定素材的原始字节。

传入 `reviewRecordings: true` 用于 TypeScript 和 JavaScript，或将 `review_recordings=True` 在 Python 的两次调用中传入该设置可审阅绑定的原生 PCM WAVE 录音。TypeScript 和 JavaScript 接受单声道或立体声 PCM WAVE。审阅内容包括各 Visit 的源帧区间及其位置。Fit 播放、淡入淡出、音高策略、Comp、自动化和其他附属文档需另行审阅。

```python
from ostf_sdk.conversion import preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat

preview = preview_musicxml_ostfp_repeat(
    xml_bytes, package_bytes, mapping_bytes, plan_id="from-musicxml", review_recordings=True,
)
# Review the member changes and recording windows before staging.
result = stage_musicxml_ostfp_repeat(
    xml_bytes, package_bytes, mapping_bytes, plan_id="from-musicxml",
    review_recordings=True, accepted=preview,
)
```

ConversionResult 记录归档、内嵌 Core 的路径和标识、XML、小节映射以及计划修改的成员。如果存在候选，output 会记录其标识。此操作使用同一省略策略。如果已有相同计划且可返回候选，则返回原始归档字节。 [可运行的 OSTFP 示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="efficient-exchange-request-inspection"></a>
## 有效的交换请求检查

`projectOstfpMusicalSnapshot(source, limits)` 和 `project_ostfp_musical_snapshot(source, limits)` 返回不变的父母 `original`被检查的 `snapshot` OSTFP,以及被遗忘的会员路径。固定 5.4 投影将删除生成和可重复性记录、存储的交换信息、其链接以及专门与这些记录相关的资产。音乐强制性保留资产,即使历史使用相同的资产ID。SDK在返回之前检查结果包和所有音乐链接。已关闭、支持的历史免费输入保留其准确的 ZIP 字节。未拥有的资产、外部资产和额外的伴侣角色需要审查。Nonempty Manifest 或未知的音乐扩展需要在剪辑历史之前进行审查。

`makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)` 和 `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)` 将现有历史无固定 OSTFP 连接到本地交易主机。结果包括检查者 `project` 和验证的 `inventory`是的每个资产都必须有与分数相关的联系人或支持的生产、表达或 DSP 所有者。一个历史的父母,额外的伴侣或一个未拥有的资产需要一个单独的投影。在检查期间,收到一张声明出生、可再生或交换历史的截图记录被拒绝。

`makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)` 和 `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)` 返回 `project` 和 `inventory` 关闭的 Manifest 1.4.0 / Score 5.4.0 包。原始 OSTFP 可通过 `project.original`是的发行的 BoundInventory 巴特在 `inventory.original` 而嵌入的存储比特有自己的身份。这两个限制适用于内部存储和整个封锁记录,分别。每条路由其原始成员支持。可选的无形文件使用 `application/octet-stream`是的所需的不透明文件、外部资产声明和未解决的承诺阻止了这一操作。

`readBlobRange(requestBytes, replyId, resolve, { maxBlobBytes, maxChunkBytes, maxMessageBytes })` 和 `read_blob_range(request_bytes, reply_id, resolve, *, max_blob_bytes, max_chunk_bytes, max_message_bytes)` 回归准确 `blobChunk` 回复巴特。主机呼叫回收了检查的请求,包括其原始包装和比特范围。将呼叫回归到确认的呼叫器和其允许的资源。返回不可变的 `ByteSequence` 一个全方位的许可,或 `null` / `None` 不提供或未经授权的内容。TypeScript 也接受了无同步的呼叫反馈。

请求限制、全尺寸和编码回复大小在提交解决方案之前进行检查。被拒绝的观察 `SDK.UNRESOLVED_RESOURCE`超越的限制是 `SDK.RESOURCE_LIMIT`,和不符合所要求的完整身份的比特提供 `SDK.INVALID_STRUCTURE`是的一个单独匹配的<unk>子<unk>子不能授权或识别完整的泡沫。查看返回的消息与原始请求相反 `restoreEfficientBlobChunk` / `restore_efficient_blob_chunk`.

`inspectEfficientInventoryRequest(source, maxByteLength)` 和 `inspect_efficient_inventory_request(source, max_byte_length)` 检查一个有限的有效转换 1.0.0 存储库请求并返回其保留的源字节、相关和项目 ID、可选存储库消耗和声明限制。扩展存储在原始比特中。其他操作不受本入门点支持。它不进行存储搜索、出版或运输活动。

`inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes)` 和 `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes)` 检查一个单独的有效交换限制记录。他们检查了Canonical Base64,长度,消化和可读的JSON等级,保存了原始记录和解码存储比特,并检查了声明的会员路径和描述身份。TypeScript 函数是无同步的。可选地图的准确会员路径到 ByteSequence 值允许当地可用性检查。相匹配的 Manifest 身份由 JSON 视图比较跟随。结果报告缺席、验证、身份错误或显而易见错误的成员。显明强端点和双重强密钥被检查;身份验证的本地文件也为原住民资源类型、ID和代数据提供各个强密证据。相匹配的声明并不意味着资产比特交付;会员可用性单独报告。

`inspectEfficientInventoryResponse` 和 `inspect_efficient_inventory_response` 接受完整的存储回复包,包含相同的消息/解码比特限制和可选的本地成员。他们保留包装在原始和分开的解码库存在库存Bytes / inventory_bytes。答案显示其消息 ID 和可选的 inReplyTo 相互关系。

`inspectEfficientBlobRequest` / `inspect_efficient_blob_request` 检查一个半开放的比特间隔,在呼叫者提供的消息和点击限制下。 `inspectEfficientBlobChunk` / `inspect_efficient_blob_chunk` 确认准确的要求范围和 blob 身份,可选回复关系,Canonical Base64 和 Chunk Digest。TypeScript chunk 检测器是无同步的。两者都保留了原始包装;切割检查还返回解码的比特。使用 assembleEfficientBlob / assemble_efficient_blob 将检查的碎片集成到全比特和切割计算限制之下。排除订单的零件和相同的包装被接受。缺陷、冲突、错误的身份和错误的最终消化被拒绝,而无需返回一部分泡沫。一个空白的泡沫仍然需要检查的空白泡沫。

`makeEfficientBlobChunk` / `make_efficient_blob_chunk` 作者一个来自呼叫者提供的不可替代的完整封面和检查请求的回复。请求范围复制之前,必须匹配完整的 blob 身份。通话提供的点击和消息比特限制适用,答案记录了请求 ID 和实际范围消化。没有运输或缓存搜索进行。

`inspectEfficientFragmentRequest` / `inspect_efficient_fragment_request` 检查信息和选择器计算限制,粘贴的存储身份,JSON Pointer 合成,选择目的和可选 EntityRef 结构。将检查的请求转移到当地选项的解决者。

`resolveEfficientFragment` / `resolve_efficient_fragment` 返回有限的 UTF-8 碎片支付负载比特,从本地评分或伴侣 JSON 被检查的存储所识别。每個選擇器都會提供一個正確的價值或錯誤。实体和依赖性列表仍在等待;所要求的依赖性几乎不完整。

`inspectEfficientFragmentResponse` / `inspect_efficient_fragment_response` 检查答案包的相互关系,准确的付负比特长度,存储和会员连接,并每选手单输入或错误。依赖性关闭如发送者的声明状态所报告。可在本地分辨率下,在其准确的收集位置上查找未拥有的 Core 5.4.0 Track 和 Section ID。

`verifyEfficientFragmentValues` / `verify_efficient_fragment_values` 将答案输入与准确的本地文件进行比较,并报告每选项证据,包括未提供的文件和错误值。當地生產可以列出所選的核心資源物品的直接資產依賴性,並提供相匹配的存储強制證據。该机构继续报告所要求的依赖关闭为不完整。

`reconstructEfficientBlobRecipe` / `reconstruct_efficient_blob_recipe` 采取独立的 BlobRecipe JSON 比特,输入/输出 比特和分区的限制,以及 SHA-256 密钥地图的不可变的本地泡沫。他们检查完整的复制源身份,字面部分身份,总长度和最终SHA-256之前返回准确重建的比特。TypeScript 是无同步的。没有提议,也没有提议。

`inspectEfficientProposal` / `inspect_efficient_proposal` 保留一个提议包和其单独解码的 BoundProposal 比特。他们检查准确的提议长度,SHA-256和可读的值,匹配提供的截图与提议点,并检查食谱输出身份与结果存储在现有时。虚假可用性旗帜意味着相应的检查无法进行。入门点不证实变形范围、重建食谱、阶段或应用建议。

建议的检查验证了改变描述器角色、旧/新消化要求、独特路径以及允许/保护的指标合成。当两份包装存储都可用时,会员会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计会计。会员ChangesChecked / 会员_changes_checked 字段记录了此覆盖。可选之前/之后的本地文档地图允许实体 JSON 范围检查. documentScopes/document_scopes 报告不存在的输入。显而易见的强制性变更必须归因于申报文件或资产变更;产生的本地强制性变更的种族性验证仍在等待。

`checkEfficientProposalResources` / `check_efficient_proposal_resources` 进行本地预测。提供明确保留的存储库,一张无可变的泡沫和OSTFP限制的哈希密钥地图。缺乏准确的身份产生等待资源。完整的输入在有限的内存 OSTFP 验证和文件范围检查中重新使用。當地檢查所通過的結果,僅是當地證據。失去的结果泡沫可以从精确保存的复制来源和字母重建。缺少的复制来源是根据准确的身份报告的;重建的输出在同一提议中不被重新使用为复制来源。主持人接受和持久的步行仍在等待。

`EfficientTransactionStore` 保留一个单个主机选择的验证呼叫器和服务名称空间的有限内存记录。相同的直播返回保存的截图。 `refresh` 记录新的证据,并仅在当地截图变化时进行序列。當地完成使用等待主機;主機明確呼籲接受轉移到準備。终端截图保留了他们的身份,并对保留限制进行计算。该商店没有可持续的持久性,运输或承诺运营。

`makeEfficientProposal(baseArchive, resultArchive, intentBytes, limits)` 和 `make_efficient_proposal(base_archive, result_archive, intent_bytes, limits, *, max_proposal_bytes, max_inventory_bytes, max_record_bytes, max_message_bytes)` 完成同一项目的固定 5.4 音乐截图。在 TypeScript 中,将四个 camelCase 限制添加到 ZIP 限制对象中。SDK 将 UTF-8 意图和解码的提议与提议限制。意图需要 `messageId`, `transactionId`, `idempotencyKey`提议 `id`, `origin`, `documents` 和 `assets`允许一个可选 `description`是的每個變化都會指定其正確的成員 `path` 和 `operation` (添加、删除或替换)文件变更也需要 `allowedPointers` 和 `protectedPointers`是的SDK从提供的截图中获取旧和新黑塞,并检查原来的存储和JSON变更。返回的检查包含不可变的提议包装 `original`,附带的提议比特和两者验证的存储。向收件人交付两份存储记录,或者重复使用相同的存储记录。该项目包含一个空白的食谱列表。按请求转移缺席的完整布局。主持人正在行事和承诺。 [示例意图](../../../../examples/sdk/score-proposal-intent.json)

`inspectEfficientTransactionRequest` / `inspect_efficient_transaction_request` 检查状态请求并删除包装。使用 queryDigest / query_digest 查找正确的保留提案。只有主持人批准的分配人应引用商店过渡。 `makeEfficientProposalStatus` / `make_efficient_proposal_status` 以可选的回复关系进行序列化保存的电线状态。當地等待主機階段並不可序列,被拒絕的截圖需要線診斷代碼。

`inspectEfficientProposalStatus` / `inspect_efficient_proposal_status` 保存和验证收到的状态包。 `advanceEfficientProposalStatus` / `advance_efficient_proposal_status` 比较两个检查的状态与同一交易和提案有关。他们保持更新的视图,忽略旧的反应和相同的传输,并拒绝在同一序列或从终端状态的过渡中发生冲突内容。

在使用明确的托管名称空间时,EfficientTransactionStore 出口一个有限的检查点并通过匹配预期的名称空间来恢复它。恢复保留了准确的提议身份、身份密钥、状态序列和终端状态。早已准备的记录需要新鲜的预告片和接受,然后返回准备。主机负责原子存储检查点,并加载其最新可靠副本。

`EfficientCommitHost` 是同步的内存参考主机,为一个项目和验证的名称空间。它比较解码的音乐截图会员和承诺之前,需要主机权威 / 依赖检查,并在记忆中发布完整的结果和可靠的接收。使用的状态是终端。此参考主机不提供可持续事故的收入。单独的承诺线API检查请求,并检查或审查收件,而无需申请任何提议。

`inspectEfficientCommitRequest` / `inspect_efficient_commit_request` 保留承诺请求及其交易、提议和能力密钥。相应的承诺结果检查员和序列化人员需要预期的结果存储消化。所应用的食谱必须确定确切的结果;未知的食谱必须包含未知的结果诊断。接收的处理不会改变生活状态。

EfficientCommitHost 检查点和恢复包将保留的交易、收件和活跃存储身份列入有限存储记录。恢复需要准确的活跃存储和预期的交易名称空间,并在两方向检查适用的收费覆盖。恢复返回一个明确的未知结果,缺席的密钥。坚持并在主机中原子上加载最新的可靠检查点;SDK不会将其写入磁盘。

`saveEfficientCheckpoint` / `save_efficient_checkpoint` 根据名称空间和以前的存储修订,条件上发布一个联合检查点。以不确定的承认,他们重新阅读一次,并只接受一个新的修订与准确的提议比特。否则,他们报告未知,没有退休。具体的 SQLite 适配器作为可选的 Node 子路 `./storage/sqlite` 如Python `SqliteEfficientCheckpointStorage`.

<a id="sqlite-save-receipts"></a>
### SQLite 保存回执

保存回复丢失后，TypeScript 和 JavaScript 在核对结果时会保留同一次读取的修订号与字节。字节一致可确认当前保存的内容。要确认某次操作，请按该操作 ID 查找保存回执。

如需确认某一次 SQLite 保存，请将操作 ID 作为第四个参数传给 `replace`。SQLite 同时提交检查点及其回执。请保留命名空间、先前的存储修订、拟保存的不可变字节和操作 ID，以便稍后查询。

SQLite 适配器在提交前重新读取回执。如果回执缺失或其修订与保存的修订不符，适配器会回滚并返回`SDK.INVALID_STRUCTURE` 我将返回。

如果管理器可能在收到结果前停止，请在写入前记录命名空间、存储基准修订、操作 ID 和拟保存字节的确切标识。查询回执时可使用此标识代替原字节。标识包含 SHA-256 和完整字节长度。 [管理器重启示例](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

调用 `readSaveReceipt` / `read_save_receipt` 并传入这四个值。匹配的回执会返回该次保存的原始修订，即使之后又进行了保存。找不到回执时，结果仍未确认。如果已提交的操作 ID 与传入的基准修订或字节标识不匹配，则返回 `SDK.IDEMPOTENCY_CONFLICT`。以相同的参数重复已提交的操作会返回其回执，无需再次写入。回执标识过去的提交。要获取当前修订，请另行读取检查点。 [流程图和可运行示例](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

在 Node.js 22.x 行中,此可选适配器的默认引用需要 22.13.0 或更晚。 `node:sqlite` 允许。Python 适配器需要一个 Python 构建 `sqlite3`是的文件包运行时间目标和分销检查所执行的准确运行时间记录在 [SDK 范围](../../../../sdk/SCOPE.json). [Node.js SQLite 模块历史](https://nodejs.org/download/release/latest-jod/docs/api/sqlite.html)

<a id="python-midi-session-preview"></a>
### Python MIDI▁会话预览

`ostf_sdk.midi_session` 出口 `Session`, `Snapshot`, `Selection`, `LISTEN` 和 `EDIT`是的使用 `Session.prepare` 和 `Session.validate` 检查工具回复。 用户确认后, `Session.apply` 路径试镜事件或返回主机承诺的快照 `Session.undo`. [签署、召回和限制](python/README.md#midi-session-preview) · [独立消费者](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="optional-ostf-tools-discovery-draft"></a>
### 可选 OSTF 工具探测草案

 [Python谈判合同](python/README.md#tools-negotiation) 保证新的词典和列表,或 `None` 双向 `ostf_sdk` 和 `ostf_sdk.tools`.

 [稳定类型脚本谈判合同](typescript/README.md#tools-negotiation) 覆盖两个导入路径的纯选择功能。 保留现有的拼写草稿. 发现、运输和执行都保持了自身的成熟。

`draftVst3ToolDiscoveryId` / `DRAFT_VST3_TOOL_DISCOVERY_ID` 识别实验发现界面。 `negotiateDraftTool` / `negotiate_draft_tool` 接受解密能力声明,并以独特可用的操作 ID 返回最高的共享审查;或 `null` / `None` 如果两个交叉点是空的。适配器在接口发现后提供解码声明。原生VST3发现需要进一步实施。 [工具草案](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

TypeScript 的 `DraftVelocityHost` 这是一个单持在内存交易的参考。呼叫 `select(noteIds)`然后, `stage(selection, changes)` 与 `{noteId, before, after}` 价值。使用 `null` 以未确定的原始速度。呼叫 `commit(transaction)` 使用完整的包装, `discard(transaction)` 放弃它,或者 `undo()` 恢复最后的承诺。主持人拥有手套,拒绝钢铁修订。可持续存储、项目文件编写和本地插件集成需要主机适配器。

C++ 草案标题声明 `IToolDiscovery` 和 `readToolDescription`是的主机在谈判前交付组件并验证返回的 JSON。C++ 测试将执行一个在过程中的组件模具。 [C++ 构建指示](cpp/README.md)

`writeDraftCoreNoteVelocities(source, maxByteLength, {trackId, clipId}, selectedNoteIds, changes)` / `write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes)` 准备独立的核心 5.4.0、6.0.0-draft.1 或 6.0.0 候选人输出直接剪辑笔记。Python 接受 `DraftVelocityChange(note_id, before, after)`是的SDK 检查原始值,返回原始和编辑的比特序列并重新打开结果。主机提供所需的基地,并节省产量。TakeGroup 分辨率和包 pin 更新是单独的操作。

候选人OSTFP的单个Clip编辑到TypeScript的终端论点 `{ candidate: true }`在Python上 `candidate=True` 我要指定。在候选人Reader中重新打开的 ZIP 返回。在多个剪辑中,将相同的候选人指定转移到一个保存API。Comp 输出存储也将同样的候选人指定。您只能更新所指定的Take Group和Comp所有的输出Clip的笔记。

`writeOstfpNoteVelocities` / `write_ostfp_note_velocities` 接收 OSTFP 1.4 档案,其预期的完整身份, ZIP 限制和相同的直接剪辑选择和变更。包路径接受了本地资产和可选生产 0.7.0 的分数,配有设备免费的轨道、音频轨道、公交车和大师通道以及<unk>输出/发送路线。无效的路线参考或周期需要有理由的审查 `production-routing-invalid`是的它在现有时更新了Score hash、生产依赖和它的Manifest消化,并在返回其比特之前重新打开结果的ZIP。同样的范围接受频道和发送混合器自动化与无可争议的所有者,有效线条和有效点。自动化、免费文本制作笔记和明确空白的设备列表保持其字节。用途的生产资产 `other` 或 `audioSource` 保留,如果每个人都有一个明确的地方 `productionAsset` 由包装检查员验证。对于音频来源,作者检查未解码会员的申报样品字段。Track 或 Audio Track 频道的常规音频区域保持其 Tick 位置、源框窗口、fades 和 playback 设置。作者还保留了有限的模拟音频组,带有空白的 Comp 列表和零活跃选项的候选人。它检查候选人的所有权和间隔。它还保留了保存的区域模式组合,包括线性过渡与准确的来源比较。输出间隔必须准确地覆盖所有源选项,并让沉默被揭露。每个输出都必须符合其候选人的框架、利润和缺点。保存的 rendered-mode Comps 可以保留与有效的输出参考和单独连接候选人和 rendered 资产。这条路径保留了现有的音频,而不会再生它。存储的终端访问过渡将保留,当计划、访问和选择的计算解决时,访问将跨越组。一个零过度仍然是明确的沉默。直播选项政策和保存的选项历史记录在其结构、当前候选人参考、重量和日益增长的历史序列进行检查后保存。历史的 Comp ID 可以引用已删除的记录。Audio Take Group Section Anchors 必须独特地解决并交叉组。父母接收参考必须在没有循环的组内解决;起源和评级数据在结构和评级范围检查后保存。存储不会启动播放,也不会添加历史。音频收集集团验证报告 `rendered-output-reuses-source-asset` 当一个转让的 Comp 输出命名其组中的候选资产时。双重的过渡任务或不准确的框架、收益或折叠比较会阻止储蓄。音频收集集团验证报告 `transition-output-coverage` 当一个区域模式的转换计算器有漏洞或扩展到其源选项之外。一个源选项内的外部输出转换窗口仍然被检查为框架相应性、获利和损失。窗口覆盖的结果也被比较,当线路和声明扩展单独识别左或右候选人时。其他目的或缺陷的承诺需要审查。其他伴侣配置需要单独审查。

當同伴評論阻止寫作時, `OstfpVelocityEditReviewError` 保留了 `SDK.UNSUPPORTED_FORMAT` 诊断和添加 `reviews` 以示命令。每篇文章都包含文件路径(`documentPath` / `document_path`)角色和审查原因。固定示例中的保留的折扣 05 添加 `dsp-retained-render` 旁边 `dsp-graph`是的封锁的写作不会产生编辑包。

`inspectOstfpVelocityEditScope(source, limits)` / `inspect_ostfp_velocity_edit_scope(source, limits)` 进行有限、仅阅读的 OSTFP 1.4 检查。护照 `{ candidate: true }` 作为第三个 TypeScript 论点或 `candidate=True` 在Python中为候选人 OSTFP。它返回了准确的档案身份,宣言级别 `packageReviewRequired` / `package_review_required` 旗帜和同样的订购伴侣评论由作家使用。将身份转移到写作操作中。作者独立检查选项、原始速度值和当前档案比特。

请求调整力度、添加音阶或拆分音符前，请使用以下通用包检查。它返回与力度专用 API 相同的包标识、审查标记和逐文档原因。选择与写入器相同的包读取选项。准备更改时提供返回的标识，以便写入器拒绝已变化的项目。写入器分别检查选区和具体提案。

```text
TypeScript / JavaScript  inspectOstfpToolsEditScope(source, limits, { candidate: true })
Python                   inspect_ostfp_tools_edit_scope(source, limits, candidate=True)
```

对于收集已提议编辑的主机,保守储蓄流是:

```ts
const scope = await inspectOstfpVelocityEditScope(openedBytes, limits);
if (scope.packageReviewRequired || scope.reviews.length > 0) {
  showReview(scope);
} else {
  const edited = await writeOstfpNoteVelocities(
    currentBytes, scope.archiveIdentity, limits, target, selection, changes,
  );
  persistEditedArchive(edited);
}
```

使用主持人的审查检查,当继续返回的档案处理后相应的变更 `currentBytes` 被阅读了。

TypeScript 和 JavaScript 会在 `writeOstfpNoteVelocities` 开始时保存目标、选中的音符 ID、力度值和 ZIP 限制。Promise 等待期间对调用方对象的修改会在后续调用中生效。

<a id="generation-exchange-11-project-artifacts"></a>
### 世代交换 1.1 项目档案

`inspectGenerationProjectArtifact(descriptor, source, limits)` / `inspect_generation_project_artifact(descriptor, source, limits)` 验证一个 ProjectArtifact 描述器,并在限制包检查之前检查完整的 OSTFP ZIP 原始身份。结果分别展示档案身份和包检查。URI是无效的。 `verifyGenerationRequestMember(artifact, path, sha256, byteLength)` / `verify_generation_request_member(artifact, path, sha256, byte_length)` 保留的会员在其独立准确检查后返回。使用形式错误 `SDK.INVALID_STRUCTURE`错误使用 `SDK.STALE_ARTIFACT`是的这些 API 涵盖档案和选定的会员身份。提交批准和候选人依赖关闭等待。

`inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)` 和 `inspect_generation_submit_binding` 在独立获得的请求项目中,检查解码的请求身份、内线请求 JSON 值和准确选择的会员。结果保留了原始消息和解码请求字节。完整的请求计划验证、伴侣选择和依赖关闭仍在等待。

`inspectGenerationCandidateBinding` / `inspect_generation_candidate_binding` 与已验证的提交和预期工作身份相关联,检查结果档案和存储的候选人/请求,并返回原始出版物,结果档案检查,序列和两个存储的背景比特序列。序列进展、粘着的截图关闭和采用仍然是单独的操作。

候选人强制性也展示 `baseContext` 和 `outputContext` (`base_context`, `output_context` 在Python)作为限制的OSTFP检查。它验证了无缝的分数和可选的生产线,拒绝了原生生/可再生性伴侣,并拒绝了未解决的已知音乐资源使用,外部资产和所需的模糊文件。输出选项、历史仅是模糊的数据和完整的过渡关闭仍需要验证。

候选人强制性报告 `outputSelections` 和 `missingRequiredOutputIds` (`output_selections`, `missing_required_output_ids` 在Python。选择状态描述了全项目或纯粹的 JSON Pointer 选项的分辨率,在输出背景下。需要的身份证在没有候选人输出名称时特别缺少。覆盖和接受需要额外的检查。

候选人强制性展览 `activeContextStatus` (`active_context_status` 在Python。比较涵盖得分、生产、表达和可携带DSP描述和直接逻辑资产联系;报告 `match`, `mismatch` 或 `unsupported`是的它不规定过渡关闭或可接受的采用。

提交强制性解决了存储的请求、选择的能力/报价和基础背景以及曝光 `baseContext` 和 `activeContextStatus`是的候选人强制性也展示 `baseContextStatus`与 Submit 基础相比,音乐状态比较。Python 使用 Snake_case 名称。

结果选择的证据包括 `coverageStatus` (`coverage_status` 在Python。 `corroborated` 覆盖一个完整的索赔与相匹配的粒子性,没有差距和平等解决的选择组,选择,宇宙和覆盖联盟。其他要求是 `unverified`是的这种证据并不代表音乐质量或接受。

出口选择证据包括 `entities`是的Core Track 和 Section 无所有者的参考仅解决,当相应 ID 是独一无二的点数集合中。缺失/双重参考未解决;其他实体类型或所有者口号未支持。覆盖可以证实指标和支持实体的平等分解混合物。

出口选择证据包括 `ranges`是的积极的源点间隔对已宣布的时间线持续时间进行检查。性能标签间隔必须符合所谓的“访问”在全球规定的计划时钟内。框域和点 anchors 不支持。

源框范围支持连接RIFF/WAVE集成PCM音源资产,格式标签1、一个或两个频道和每个样品8/16/24/32位。SDK 将框架范围从切割尺寸中取出,并阻止调整,并检查生产声明。此操作不会解码或显示样品值。其他格式和点 anchors 仍然不支持。

提交展览 `scopeAnchors` (`scope_anchors` 在Python中)与零长范围输入的证据。源标签、性能标签和支持的全集 PCM WAV 框架外套仅在可写入/持续目标上解决,与基础背景以及其协调范围内。最终框架边界作为一个点被支持。零长度候选人出口仍未解决。

核心和生产实体注册表支持候选人输出选择证据。Nested Core 引用需要注册所有者;双重实体 ID 仍然未解决。生产参考使用存储的伴侣在同一背景下。模型、笔记和音频域仍然不受支持。

候选人选择证据也解决了注册的模型、笔记和音频实体类型在其 1.0.0 边缘配置文件中。Notation 使用共享 ID 名称空间和可选的 notation 文件所有者。音频操作身份被分配到编辑计划。决议规定存在和所有者协议;过渡依赖和执行分开。

提交和候选人展示 `resourceBindings` (`resource_bindings` 在 Python 中) 支持明确的 Generation 资源字段。每個發現都會提供其 JSON 指標和 ID,報告有關、無關或未解釋,並暴露有關的入口不可轉變的比特。结果涵盖了直接参考和他们的宣言强制性。

资源连接包括限制参数、连续状态以及所选择的发动机的配置和环境。是的, `source` 字段识别每个指标的根,如 `request`, `candidate` 或 `companion`.

候选人选择展出 `audioDependencies` (`audio_dependencies` 在Python中)通过注册的音频模型链接。发现识别源、领域、目标和分辨率状态,包括对操作的编辑计划 ID 的持有。旅行包括所选择的交易和注册的流源和资产链接。Snapshot lookup 是本地的,重复的分裂节点一次访问。证据链接和跨档案依赖仍然不完整。

出口选择展示 `scoreDependencies` (`score_dependencies` 在 Python 中) 支持模型和笔记链接。每个输入都会识别源、字段、可选序列指数和标记的目标分辨率。一个重复的模型或笔记节点每输出一次经过。这些发现涵盖了由SDK实施的注册领域。

得分依赖证据也跟随注册的纳米分数字段。字段名称包括地点,如 `grace.anchorEventId` 和 `harmony.coreRefs`.

音频依赖的发现包括 `targetDomain` (`target_domain` 在Python。音频对象 `relatedEntities` 和 `musicalObjectId` 解决相同的产量背景。解决的模型和评分链接有助于评分依赖性发现。

音频依赖证据还将声明源、雷德输入、雷德分数和发动机配置 SHA-256 英寸与 Manifest-bound 身份进行比较。结果可以携带预期的和实际的 SHA-256 值和回报 `digest-mismatch` 关于分歧。没有进行波形分析或重建测量。

支持的分数和音频依赖的链接在两条方向上经过。参观的识别器和持有操作 ID 按输出保留在整个通道,因此跨档案周期结束,发现保持源边缘。

`validateGenerationCandidate(binding)` / `validate_generation_candidate(binding)` 返回被检查候选人的本地诊断。 其中包括缺失的必要产出、背景预测问题、资源约束、产出选择和覆盖面调查结果以及尚未解决的依赖性。 密码 [稳定的诊断合同](../examples/sdk/generation-validation/README.md#validation) 修正代码、严重程度、所有者、顺序和零证据参考。 证据指数涉及所储存的相应调查结果。 诊断性无结果的范围仅限于这些检查,不允许收养。

`inspectGenerationSubmission` / `inspect_generation_submission` 将提交回复与其审查的提交相关。 `inspectGenerationJobState` / `inspect_generation_job_state` 比较一个完整的状态与保留的当前截图,返回先进,固定或重演,并保存比特。候选人对象的纠正和历史序列冲突跟踪仍在等待。

`correlateGenerationCandidate` / `correlate_generation_candidate` 比较检查的候选人与保留的就业状态。它返回列表或等待工作状态,并检测工作,准确的请求和出版冲突。同一候选人的提前交付可以为不可变的候选人值和结果档案检查提供。

`inspectGenerationStatusReply` / `inspect_generation_status_reply` 与状态请求和工作状态回复相连,保存原始请求并收到一张照片。工作截图显示可选的验证进展;在同一阶段连续提供的记录必须保持单位和总,不能减少完成单位。

`inspectGenerationCancellationReply` / `inspect_generation_cancellation_reply` 与取消和取消有关。它保留了请求和收到的截图,验证了请求,已经终端和被拒绝,并使用与工作状态相同的进展、固定和重演规则。

`inspectGenerationJobHistory` / `inspect_generation_job_history` 验证连续订单中保留的截图,平等交货崩溃,检查阶段历史,并与提供的出版物相关联。该报告未提供出版证据的现有候选人身份证,并保留保存的原始包。

`inspectGenerationCapabilities` / `inspect_generation_capabilities` 保留和相关发现包装。 `correlateGenerationOffer` / `correlate_generation_offer` 将广告的能力与冷冻提交进行比较,并检查所选择的报价的运行、模式和计算。过滤缺陷未确认。广告与招聘分开。

`compareDraftVisitDurationLimit` / `compare_draft_visit_duration_limit` 显式选择草案中的十进制比较。传入 OSTF 5.4.0、6.0.0-draft.1 或候选 6.0.0 的 Score JSON 原始字节，以及所选 Offer 对象的 JSON 原始字节，其中包含 `maxDurationSeconds`是的比特天花板适用于两份文件。选择的半开放范围必须位于单个终端访问中。它的起点是在全程的 Performance Tick 轴上,并包括之前的访问的长度在常规顺序。当点数错过时 `timeline.duration`,最终的访问源序列定义比较窗口。申报的期限必须有效,并将源线连接。当一个访问选出多个部分时,比较使用作者 `sourceSectionIds` 订单,并在每个部分独立应用源节奏。结果是 `within-limit` 或 `incompatible`是的此 API 只评估寿命。发现、能力身份和提交信号使用上面的世代交换检查API。

`compareCandidateSourceDurationLimit(scoreBytes, offerBytes, maxDocumentBytes, { startTick, durationTicks })` 和 `compare_candidate_source_duration_limit(score_bytes, offer_bytes, max_document_bytes, *, start_tick, duration_ticks)` 使用候选人 6.0.0 得分的源点轴。一个积极的长度半开放范围必须符合其明确的范围 `timeline.duration`是的BPM 在此范围内的变化分裂了准确的十数值。缺失的限制或缺乏有效的速度收益 `SDK.UNRESOLVED_RESOURCE`是的128 间隔和 2048 位数学界限也适用于 Source Tick 范围。

`await compareCandidateFrameDurationLimit(archiveBytes, limits, offerBytes, maxDocumentBytes, { assetId, startFrame, frameCount })` 和 `compare_candidate_frame_duration_limit(archive_bytes, limits, offer_bytes, max_document_bytes, *, asset_id, start_frame, frame_count)` 使用候选人 OSTFP 2.0.0 生产资产的时钟。输入其文档地点ID和无空半开放范围。包阅读器检查了绑定和消化。RIFF/WAVE 阅读器对生产声明进行框架计算、频道和样品率检查。比较使用框数与源样品率的减少比例,以及字面十数限制。未解决的 ID、矛盾的 PCM 数据或超级终点结果 `SDK.UNRESOLVED_RESOURCE`是的未支持的音频编码结果 `SDK.UNSUPPORTED_FORMAT`是的包检查错误传播。

```ts
const status = compareDraftVisitDurationLimit(scoreBytes, offerBytes, 100_000, {
  performancePlanId: "plan", visitId: "visit", startTick: 0, durationTicks: 960,
});
```

```python
status = compare_draft_visit_duration_limit(
    score_bytes, offer_bytes, 100_000,
    performance_plan_id="plan", visit_id="visit", start_tick=0, duration_ticks=960,
)
```

其他分数格式或版本升级 `SDK.UNSUPPORTED_FORMAT`是的未解决的访问范围或缺乏开始速度上升 `SDK.UNRESOLVED_RESOURCE`是的缺席或不合格的限制 `SDK.INVALID_STRUCTURE`是的超越比特或间隔计算限制上升 `SDK.RESOURCE_LIMIT`,超越准确的算法限制上升 `SDK.NUMBER_RANGE`是的使用原始数字代币来保存其十数值。

`inspectGenerationDiagnostic` / `inspect_generation_diagnostic` 阅读一代交换诊断通知。 `inspectGenerationClientJob` / `inspect_generation_client_job` 返回合并的历史和提供的诊断通知,同时保留原始字节。没有工作身份证的通知仍然不被隐藏在任何工作中,国家进展需要提供的截图。

报价相关性包括 JSON Pointer 发现不符合条件类型、输出类型、大小性、准确的音频格式、编辑方法和功能版本以及限制类型。所需的成果成果 `incompatible`偏好保持独立可见。它检查了声明的功能,而不是发动机的满足。

提供相应性回报 `resourceIds` (`resource_ids` 在 Python 中) 广告发动机配置和环境资源在冷冻提交中连接。发现拒绝缺乏参考描述。相互关系比较类型、媒体类型、消化和比特长度,允许不同的位置相同的身份。

提供的结果区分不一致的未确认的声明。语言使用一个明确的案例不敏感标签匹配。长度比较支持现有全项目、单源标签、终端访问和连接完整的PCM WAV框架,有足够的时间证据。自定义的限制支持,留下一个名为功能不确认。

`GenerationSubmissionLedger` 登记主持批准的提交承诺,以便进行验证申请。它通过原始请求返回本地接受、重新播放或争议的决定,并要求存档身份。其内存状态不应用于在国家损失后代表持久的名称空间。

主持人Ledger展示 `checkpoint`, `restore`, `expire` 和 `markStateLost` (Python) `mark_state_lost`) )检查点比特包含名称空间、指纹、联盟、终止标记和国家损失旗帜。主机提供可持续的存储和恢复;仅此检查点不包含工作截图或候选比特。

`saveGenerationProviderCheckpoint` / `save_generation_provider_checkpoint` 确认并发布一份包含列表和所有活跃工作证据的单一修订记录。 `restoreGenerationProviderCheckpoint` / `restore_generation_provider_checkpoint` 拒绝准确的源消息和ZIP,并拒绝缺少列出的出版物。更换还检查单调的历史,保留的身份,不可变的出版物和终止对准确的预期的持续审查。

`commitGenerationProviderSubmit` / `commit_generation_provider_submit` 记录批准的提交对预期的存储修订,并仅在确认的写作后返回接受或重复包。拒绝带有无线反应,没有新的工作。冲突和未知的结果不会带来任何回应。缺席的修订是为一个明确的新存储名称空间。

`commitGenerationProviderCandidate` / `commit_generation_provider_candidate` 承诺一个候选人和下一个执行工作状态在一个预期的审查。可以重新播放未变的提名人。新出版物仅在写作确认后返回电线比特。

`respondGenerationProviderJob` / `respond_generation_provider_job` 处理状态请求和取消由主机验证的请求。它服务于保留状态,诊断先受试者,并在承认之前完成了第一个允许的取消请求。重复的请求保持其序列。

`commitGenerationProviderJobState` / `commit_generation_provider_job_state` 确认和承诺一个可靠的工人的下一个完整的截图。它保留现有取消和候选人会员资格,拒绝无效增加和终端重写,并仅为确认的书面或同等重演展示原始工作状态。

状态回复检查展览 `replyBinding` (`reply_binding` 在Python。提供的匹配回复 ID 提供 `message-id`· 错过的回复 ID 提供 `job-and-cursor` 工作后,请求消化和审查器。提供的不符合身份证被拒绝。

`inspectOstfpMigrationSource` / `inspect_ostfp_migration_source` 保留准确的ZIP及其身份、物理会员路径、个人资料和资产声明以及移民阻碍器。它标签支持Manifest 1.4.0 / Score 5.4.0 会员约束证据,单独从申报的存储。此 API 不会产生目标格式的架构。

`planNativeOstfpMigration` / `plan_native_ostfp_migration` 接受该检查报告,并返回草案1的可用性,原始档案,其历史身份,提出的目标版本和任何阻塞器。例如,基于例子10产生 `draft-companion-unsupported` 每份额外的宣言文件。可选性仅适用于草案编程器,并且不会产生转换的比特。

`matchesMigrationHistoryMember` / `matches_migration_history_member` 比较一个有限的 `ByteSequence` 使用 SHA-256 和 byte 长度的预期身份。TypeScript 返回承诺。显而易见的结构、路径碰撞和历史参考需要单独的验证。

`validateNativeOstfpHistory` / `validate_native_ostfp_history` 采取一项模糊的草案1宣言,ZIP成员名称与比特的有限地图,以及以前解决的活跃成员路径。它返回已验证的历史输入和可选的源代码。它检查备份名称, Unicode 碰撞密钥,准确的会员身份,并引用来源到一个 `project` 入口。呼叫者提供 ZIP 和活跃的 Manifest 验证。API 不打开嵌入式项目。

`inspectNativeOstfpDraft` / `inspect_native_ostfp_draft` 将这些检查与有限的ZIP检查、草案核心数据检查以及继承的本地资产和强制性检查相结合。接受支持的生产 `0.8.0-draft.1`, 表达式和可携带 DSP `1.1.0-draft.1` 同伴。迁移更新 Score pin、任何 Production pin 和 Manifest 描述器。检查保留了准确的外部、分数和历史比特,并展示了历史报告。

`migrateOstfpToNativeDraft` / `migrate_ostfp_to_native_draft` 接受原始 5.4 包比特和 OSTFP 限制。它检查可选性和评分歌曲参考,保留本地资产比特,保存原始ZIP的历史,并重新打开存储的ZIP32输出。它返回计划,准确的输出比特和身份,以及草案检查。使用計劃器獲得個別阻塞器及其位置,在申請移民之前。

基线 DSP 示例 04 和 05 使用此 API 的可选作者示例文件,以 byte-for-byte 进行操作。Example 05 还保留了所选择的保存音频组合,并在转移后解决了相同的音频字节。

基线表达例子03保留了作者提议和冲突报告。移民检查了《解释》、《地图》和《线条》的参考,同时留下了《评分》的音乐价值观和报告内容无关。

`inspectDraftHistoryProject` / `inspect_draft_history_project` 接收一个检查的草案包,一个历史 ID 和独立的 ZIP 限制。对于一个历史性的 OSTFP 1.4.0 项目,它返回历史输入、基导移民源存储和生成音乐或播放性个人资料声明。获取文档比特和资产链接通过返回的历史检查,当可用时。此操作不重复请求,接受候选人,或重新提交证据。

`authorDraftEvidence` / `author_draft_evidence` 采取草案 OSTFP 比特, ZIP 限制,一个新的 ID,类型和可选的项目历史 ID。返回 JSON 兼容的外部连接,包含当前包和分数身份,并在要求时单独的历史身份。A `reproducibility-claim` 开始与 `assertion: "unknown"`.

`attachDraftPackageEvidence` / `attach_draft_package_evidence` 作为 OSTFP 成员添加一代背景或未知的可再生性声明,并重新打开结果。嵌入物体在删除两种证据描述后被对现行宣言进行检查。在添加内置证据之前设置其他活跃文件、资产和附件。

`replaceDraftPackageTitleAndReissueEvidence` / `replace_draft_package_title_and_reissue_evidence` 只有改变《宣言》的标题和其所影响的内置证据。根据现有证据角色提供一个新的,独特的文件 ID。结果包括原始的ZIP,重新开放的输出ZIP,旧的证据比特和每个替代身份。

`replaceDraftScoreTitleAndReissueEvidence` / `replace_draft_score_title_and_reissue_evidence` 代替编辑 `song.title`,更新支持的伴侣插槽和旅行影响证据。报告了回归路线。提供一个空 ID 地图,当包没有内置的证据。一个活跃的会议或持有证据的伴侣,需要单独的审查阻止操作。

`setDraftScoreSubtitleAndReissueEvidence` / `set_draft_score_subtitle_and_reissue_evidence` 接受与标题编辑器相同的论点,具有字符串或零 / 无。一个字符串添加或取代子标题,而 null / None 将其删除。得分标题和子标题编辑保存一个音频模型,没有存储的传输器。对于包含存储的转换器的包,Manifest标题编辑器保留得分和生产字节,并使证据不完整。它也接受一个空 ID 地图,当没有嵌入的证据。

点数标题或子标题编辑与合格的存储转换器,明确通过 `{ reissueAudioRenders: true }` 以 TypeScript 或 `reissue_audio_renders=True` 在Python。结果是 `renderHistoryId` 确定了预编制的准确草案 OSTFP。新列表记录链接到这个历史,并保持输出比特。使用 `inspectDraftHistorySnapshot(view, historyId, limits)` / `inspect_draft_history_snapshot(view, history_id, limits)` 以单独的 ZIP 限制打开它。

`verifyDraftAudioRenderScoreEdit(view, renderId, historyLimits)` / `verify_draft_audio_render_score_edit(view, render_id, history_limits)` 验证已选择的 Score 数据重新发布,反对其预编辑的截图。它返回 render ID 和历史和输出 byte 身份。 `validateDraftAudioRenderScoreEdits(source, limits, historyLimits)` / `validate_draft_audio_render_score_edits(source, limits, history_limits)` 审查已宣布的回报,单一有限历史阅读和报告会员路径和JSON指标。这些APIs审查一个编辑步骤。

`inspectDraftAudioRenderProvenance(view, renderId, limits)` / `inspect_draft_audio_render_provenance(view, render_id, limits)` 跟随所选择的序列,通过连续的分数编辑和转移。提供每日 ZIP 限制,加上集成 hop、存档-byte 和扩展-byte 限制。结果报告验证的漏洞,历史比特使用,以及一个状态 `baseline`, `unlinked` 或 `incomplete`是的一个不完整的结果包括失败的霍普指数,显示身份证和诊断位置。累积档案比特计算已接受的历史 ZIP,累积扩展的比特计算已开放的历史会员比特。已经开放的开始包在这些历史预算之外。

`verifyDraftEvidence` / `verify_draft_evidence` 接收草案包比特,ZIP限制,接收的UTF-8证据比特和独立的证据比特限制。它返回收到的准确文件和包装中恢复的粘贴。一个不符合的包、分数、历史身份或声明无法验证。

`authorDraftGenerationRequest` / `author_draft_generation_request` 接受草案包比特,准确的生成背景 JSON,文档限制,一个新的请求 ID,一个指示和一个核心跟踪与半开放的分数点击间隔。 `verifyDraftGenerationRequest` / `verify_draft_generation_request` 返回收到的准确请求比特和验证的约束。改变背景比特或时钟会导致验证失败。

`authorDraftGenerationOutcome` / `author_draft_generation_outcome` 将验证的请求连接到一个单独的输出包和背景。 `verifyDraftGenerationOutcome` / `verify_draft_generation_outcome` 返回收到的结果比特和重定义的约束。APIs需要包/背景对和准确的请求比特。他们的验证范围是艺术身份。编辑范围验证和采用需要单独的操作。

`verifyDraftGenerationNoteScope` / `verify_draft_generation_note_scope` 确认限制结果,然后检查分数差异。它报告在所要求的跟踪和点击间隔内添加、删除和更新简单的笔记。笔记的延伸 `[320,560)` 被拒绝的A `[0,480)` 请求。结果不会证实其他包成员的差异,也不会接受候选人。

`verifyDraftGenerationPackageScope` / `verify_draft_generation_package_scope` 还检查包成员组,显现值,准确的伴侣消化回归,以及未改变的会员身份。它返回笔记的变化,重新启动路径,结果比特,以及准确的基础和候选人的身份,以便进行随后的条件接收操作。

`initializeDraftAdoption` / `initialize_draft_adoption` 将检查的当前项目仅输入未使用的检查点名称空间。 `readDraftAdoption` / `read_draft_adoption` 返回现有 ZIP 和收件。 `adoptDraftGenerationCandidate` / `adopt_draft_generation_candidate` 采取稳定的采用身份证,与包范围验证器和有限的检查点商店相同的输入。它原始地发布ZIP和接收,重复相同的预先接收或报告。 `conflict` 或 `unknown`是的现有 SQLite 检查点适配器可以提供商店。

 [采纳案例](../examples/sdk/draft-adoption.md) 使用 TypeScript 创建一个检查点,并使用发行的 ZIP 和 JSON 字节重复同样的 Python 采用。

`authorDraftSessionSnapshot` / `author_draft_session_snapshot` 作者准备的修订零截图从一个OSTFP草案,一个权威参与者ID,一个最终的性能计划和一个选择的访问。 `verifyDraftSessionSnapshot` / `verify_draft_session_snapshot` 验证了 Score 和 Visit 连接,并保留收到的 snapshot 比特。验证结果包括访问Segments(Python: visit_segments),由 Visit ordinal 订购。每个行列出 Visit ID 以及所有源和性能的起点标签和分区时间,以经授权的源命令。Snapshot 和 Event Wire 字段不变。APIs不会开始播放或验证参与者。

读取 `anchor` 选择的访问的起点。使用 `visitSegments` 或 `visit_segments` 在性能时钟中地图一个点,返回得分,包括在部分之间跳跃后。一部分覆盖了半开放间隔 `performanceStartTick` 通过 `performanceStartTick + durationTicks` (仅限 )对于部分内的一点点,添加其折扣 `performanceStartTick` 到 `sourceStartTick`.

对于单独的分数比特,使用 `inspectScorePerformancePlanRoute(source, maxBytes, planId)` 或 `inspect_score_performance_plan_route(source, max_bytes, plan_id)`是的结果包括计划 ID、默认实现、访问开始、所有项目的部分和 `visitParts`是的兩個入門點都支持核心 5.4.0 和候選核心 6.0.0。每一部分列表按照其访问中所作的命令。一个角色过度只能取代时间 `playingRole` 同一轨道的方向,跨越一个访问源部分。查询保留了被遗忘和明确空白的替代列表。

在确认 5.4 或候选人 OSTFP 检查时,请求 `inspectPerformancePlanRoute(planId)` 或 `inspect_performance_plan_route(plan_id)` 同样的报告对验证的分数成员。包含的包装仍然不变。召唤者不需要提供生产或准备会议。

```ts
const verified = await verifyDraftSessionSnapshot(packageBytes, zipLimits, snapshotBytes, 4096);
const visit = verified.visitSegments.find(row => row.visitId === verified.anchor.visitId);
for (const segment of visit?.segments ?? []) {
  console.log(segment.sourceStartTick, segment.performanceStartTick, segment.durationTicks);
}
```

```python
verified = verify_draft_session_snapshot(package_bytes, zip_limits, snapshot_bytes, 4096)
visit = next(row for row in verified.visit_segments if row["visitId"] == verified.anchor["visitId"])
for segment in visit["segments"]:
    print(segment["sourceStartTick"], segment["performanceStartTick"], segment["durationTicks"])
```

`attachDraftSessionSnapshot` / `attach_draft_session_snapshot` 添加一个准备好的Snapshot描述器和准确的Snapshot成员到一个OSTFP草案。提供新的文档 ID 和未使用的 ZIP 路径,如 `session/prepared.json`是的函数在重新打开后返回修订的 ZIP 并重新验证内置的截图。

原生草案包阅读器检查了继承的生产、表达和DSP根和得分点板字段集。它还需要一个无休止的生产频道序列和文档ID为表达和DSP。

原始草案核心阅读检查时间表字段集、部分点限制、节奏范围、测量值和附加比特组金额。包阅读器还检查生产频道并发送字段,并为轨道频道解决核心轨道连接。这些检查适用于通过共享核心阅读器的单独和包装设计分数。

该草案核心阅读器还检查基本的轨道、剪辑和笔记字段、专门的字段/音频插槽选项、音频插槽参考和笔记MIDI列。消极的Clip-local笔记和MIDI事件起点保持在他们的绝对分数起点不负时。读者检查逻辑的MIDI巴士,语音和语音所有权,语音和曲线目标,以及语音,语音和语音声明。完整的 MIDI 消息验证和语音曲线评估仍然分开。

该草案的读者还检查了 Notation 所有权和选择的交叉参考,以及 Interchange 源图和资源输入。包装保留的资源和模糊的碎片需要准确的核心资源连接。阅读不会捕捉引用的URI或评估源地点。

地图或估计的交换目标和 Notation 配置目标由域、类型、 ID 和适用的所有者解决。单独检查将生产实体交给包装读者。评分事件列和准确的合理测量轴被检查,而无需播放或编辑评分。

该草案读者还检查了 Notation 事件的范围和恩典 - 恩典周期,并解决了提议或确认的音乐模型关系终点。时钟所有权、PPQ、样品率、终端计划事件和严格增加的合理时间地图压缩被检查。被拒绝、坚定和冲突的关系保留了原始比特。检查不评估或超越时间地图。

对于 OSTFP 5.4 使用验证OstfpAudioModel(源、限制)或验证_ostfp_audio_model(源、限制)。结果范围为ostfp-5.4 音频模型。附加有效的租赁源点可能伴随着所需的依赖关闭。使用 SDK.STALE_ARTIFACT 的 Pin 消化错误。某些原型检查限制,包括支持的配对外的德拉布,使用SDK.UNSUPPORTED_FORMAT。一个空白列表意味着实施的检查没有产生任何发现。看《 [OSTFP 音频模型](../examples/sdk/ostfp-audio-model.md).

草案包阅读器检查音频模型来源、对象、波形、曲线、STFT面具和模糊的代表性子组。它将源 SHA-256 与连接的生产资产进行比较,并检查框架和频道范围。底部准确的音频资产仍然可用通过 `resolveResource`是的使用 validateDraftAudioModel(源、限制)或 validate_draft_audio_model(源、限制)以报告音频模型发现,使用生产成员路径和JSON指标。对于Core 6.0.0 在候选人 OSTFP 2.0.0 中,使用 `validateCandidateAudioModel(source, limits)` 或 `validate_candidate_audio_model(source, limits)`是的STFT 支付负载的发现指向代表团的 `assetId` 用面具或 `stft/windowAssetId` 一个窗口。验证器会收集独立的经纪、分解和编辑操作故障。一个不合格的源、分析、对象、代表或编辑操作的代理人检查依赖的代理人。验证器继续检查独立发送者。每个输入的 deferredRenders(Python中的deferred_renders)都识别了 deferred render,并在blockedBy(blocked_by)中进行了第一个阻止诊断。直播失败在诊断中出现。其他包检查错误会引起 SDK 错误。分析范围、假设选项、估计对象链接、标记相关实体和对象线性进行检查。音频操作在其所谓的编辑计划中解决。循环或缺失的对象、分析或编辑计划的先驱将取代依赖的传递器。超级会议链接保留历史身份,并明确地留下活跃计划输入声明。准备的计划支持获胜、地板转换、形成变换、逆转、时间战、替换、地板曲线、获胜曲线、光谱面具和发动机操作声明的验证。读者保留处理器声明和行动特定的要求,并检查保存的参数和发动机配置点。未支持的阅读要求仅在保留政策下被接受。它检查曲线源和单位,STFT紧张器尺寸,负载比特,同步界限和相应的数据传输点。读者验证了目标假设、瓦尔普轴承、替代样品率和保存源依赖。未解决的计划保留明确列出的缺失对象ID。未解决的计划的收购者需要没有区域转换自动化的混合普通产地。活跃保存的替代输出需要沉默的覆盖区域和完整的,连接的输出选择。德尔塔输出需要在申报样品网上匹配原始,单位输出收益,没有输出损失。Playback 和 Performance Visit 检查 回收 显示在请求的 Tick 上进行选择。信号摘要和全访问验证仍在等待。对现行分数、计划的音频输入依赖和生产区域进行审查。读者检查了本地引用的发动机配置的连接和声明的哈希。Render dataInputs 必须使用 render 引擎和其计划所提到的分析的配置。读者检查表示相同的经纪坐标,直接的母线和频道矩阵尺寸。要做到分析,必须把两种来源分开。解体检查涵盖解释和波形参考,样品率,选择频道矩阵,残留独特性,制造商重建证据和连接非线性过程资产。设计迁移支持基线音频模型文件,当原型检查通过时没有存储的传输器。它保留了音频模型代币、链接资产和准确的来源ZIP。存储的转换器需要默认审查。在 TypeScript 中输入 { reissueAudioRenders: true } 或 reissue_audio_renders=True 在 Python 中要求重新解除兼容的记录。新的登录记录将图表分数,仅存储输出声明,并在准确的历史ZIP中引用原始记录。使用 verifyDraftAudioRenderMigration(视图, renderId, historyLimits)或 verify_draft_audio_render_migration(视图, render_id, history_limits)来检查所选择的转移与准确的转移来源。验证员将移民产量和生产身份与检查的生产联系进行比较。它返回旧和新 render ID 以及历史和输出比特身份。使用 validateDraftAudioRenderMigrations(源、限制、历史限制)或 validate_draft_audio_render_migrations(源、限制、历史限制)来审查所有在一个通话中宣布的旅行。结果列出已验证的记录和诊断与会员路径和JSON指标。结构错误打开活跃的 OSTFP 会引起 SDK 错误。对解码PCM、代理处理、操作执行和播放的重建测量仍在等待。

`evaluateDraftCoreTimeMap` / `evaluate_draft_core_time_map` 和 `evaluateDraftOstfpTimeMap` / `evaluate_draft_ostfp_time_map` 通过减少合理输入来评估明确选择的有效地图。他们返回源和目标时钟 ID 和一个准确的坐标作为一个 TypeScript `bigint` 双或Python `Fraction`是的两个终点都包括。地图和外线坐标被拒绝。通过包 API 评估包含音频时钟的地图。

`verifyDraftSessionLifecycle` / `verify_draft_session_lifecycle` 验证准备的截图,随后是有限的启动,订购的访问变更和停止事件。它需要呼叫者认证的权威身份,确认准确的先驱比特,并使用每个位置的终端计划。一个访问更改可以针对任何后续访问,并使用其准确的启动轴,一个时钟 ID 和增加 UTC 轴。接受的事件比特的准确退款是无效的,包括停车后。重复使用不同比特返回的已接受 ID `SDK.IDEMPOTENCY_CONFLICT`是的结果包含衍生状态和每次接受的原始事件一次,以接受命令。数量和比特限制适用于所有提供的活动,包括退休活动。

Snapshot 作者接受可选的 `participants` 玫瑰用一根<unk>的<unk>, `assignmentChanged` 取代一名被宣布参与者的完整 `assignedTrackIds` 在准备或玩状态。它没有位置或访问字段。生命周期的结果包括更新的草坪。准备的基线投影需要相同的初始<unk>,当草案截图声明一个时。

`inspectNativeCoreDraft` / `inspect_native_core_draft` 检查图1核心甲数据和歌曲参考,并保留准确的输入比特。 `migrateCoreToNativeDraft` / `migrate_core_to_native_draft` 接收带有独立 5.4.0 核心与验证的歌曲参考和空白资源列表。结果包括准确的比特序列,其SHA-256和比特长度,以及重新开放的草案检查。例如,将一个单独的分数转换为一个模糊的分数。 `extensions` 值保留了这个值和其原始编码。

`inspectCoreMigrationSource` / `inspect_core_migration_source` 保留单独的核心比特,识别所宣布的版本,并报告资源声明和阻塞器。支持的 5.4.0 输入获得 meta 数据检查和解密的歌曲参考验证。资源的位置被保留,而不会解决或抓住它们。

<a id="saved-audio-model-selection-across-a-finite-visit"></a>
### 通过终端访问保存的音频模型选择

在 OSTFP 视图上,请拨打VisitAudioModel(planId、visitId、maxChecks、maxIntervals)或 validate_visit_audio_model(plan_id、visit_id、max_checks、max_intervals)。结果提供了检查的间隔计算和独家访问终端标签,如 TypeScript 中的名称字段,以及 Python 中的双重字段。检查使用访问区的边界,以及参与区域的开始和结束。 maxChecks 适用于边界比较和每个基础访问检查。间隔线限制点评估。參與者步驟滑點有助於間隔限制。一个活跃的投票者与参与者的滑路失败了选择检查。选择冲突引发了 AudioModelPlaybackError,一个 SDK.INVALID_STRUCTURE 错误与原因选择冲突、未解决计划或参与者转换自动化。它包括 renderId、editPlanId、 sourceTick 和 TypeScript 的间隔以及 Python 的相应 snake_case 字段。在Python中间隔是(plan_id、visit_id、start_tick、end_tick)。直接点检查报告相同的发现,没有间隔。检查覆盖了保存的选择和资源可用性。看《 [参观例子](../examples/sdk/ostfp-audio-model.md).

<a id="standalone-draft-core-to-54"></a>
### Standalone 草案 Core 到 5.4

打电话项目DraftCoreToBaseline(源, maxByteLength)或 project_draft_core_to_baseline(源, max_byte_length)。输出是由现有前进移民检查所接受的有限核心 5.4 候选人,并且能够重复项目输入比特每比特。结果包括艺术品身份证和 5.4 输出的检查。不可重复的草案提起 SDK.UNSUPPORTED_FORMAT。

<a id="draft-ostfp-to-54"></a>
### 草案 OSTFP 到 5.4

使用 projectDraftOstfpToBaseline(源、限制)或 project_draft_ostfp_to_baseline(源、限制)。支持的合作伙伴是生产、表达、移动 DSP 和经授权的 DSP 补充。资产保留准确的比特。结果包括原始和输出物品身份,基线检查和遗忘的历史ID(遗忘的历史ID)。可选的存储音频模型雷达器以新 ID、基线分数点和存储输出仅重新发布。该 org.ostf.render-baseline-projection 扩展器确定了准确的来源草案、生产成员、前 Render 和前 Score 消化。未知的扩展或未完成的计划的图表和Render 会提起 SDK.UNSUPPORTED_FORMAT。看《 [预测例子](../examples/sdk/draft-core-baseline-projection.md).

使用 verifyBaselineAudioRenderProjection(baselineBytes,baselineLimits, renderId, draftBytes, draftLimits)或 verify_baseline_audio_render_projection(baseline_bytes, baseline_limits, render_id, draft_bytes, draft_limits)重新播放所选的Render投影。重演将所有基层成员身份与Manifest进行比较,无论ZIP成员顺序如何。结果包括ZIP身份证和Render ID。会员差异增加 SDK.STALE_ARTIFACT 与受影响的会员路径。对于候选人 OSTFP 来源,请将候选人转到真实(TypeScript)或 candidate_source=True(Python)到单个Render 验证器或集合验证器。对于嵌入的证据,也可以通过投影证据比特限制。

使用 validateBaselineAudioRenderProjections(baselineBytes,baselineLimits, draftBytes, draftLimits)或 validate_baseline_audio_render_projections(baseline_bytes, baseline_limits, draft_bytes, draft_limits)来审查所有投标声明,以对一个提交的 ZIP 草案进行审查。结果包括验证记录和诊断。重复和成员比较是共享的。包不匹配阻止其登记记录的验证。

使用 inspectDraftOstfpBaselineCompanions(源、限制)或 inspect_draft_ostfp_baseline_companions(源、限制)在投影前列出未支持的活跃伴侣角色。每个阻塞器都包含代码、角色、版本、会员路径和示范指标。一个空白的列表表表明,伴侣角色通过了这个检查。作者仍在检查其余的项目。

使用 extractDraftOstfpBaselineBlockedCompanions(源、限制、 maxExtractedBytes)或 extract_draft_ostfp_baseline_blocked_companions(源、限制、 max_extracted_bytes)以保留与源 ZIP 身份和每个成员身份的封锁会员比特。收集的提取会员比特限制与ZIP限制分开。一个限制故障会增加 SDK.RESOURCE_LIMIT。结果代表了档案提取。

使用作者BaselinePreparedSession(源、限制、截图、baselineScore、参与者、maxDocumentBytes)或 author_baseline_prepared_session(源、限制、截图、baseline_score、参与者、max_document_bytes)来制作一个单独的分配 0.7 准备截图。參與者記錄使用參與者ID,類型和授予TrackIds。包括草案权威,并使用从准确的预定得分的轨道 ID。结果保留输入身份和源 Visit anchor 与无位置输出分开。要在基线投影期间重新发布的截图,请在TypeScript中输入 { 准备 会议: { 参与者, maxDocumentBytes } } 或准备_session=BaselinePreparedSessionProjection(参与者, max_document_bytes) 在 Python中。这需要附件草案准备的会议。投影结果包括重新发布的会议和其源 anchor。

`projectDraftSessionLifecycleToBaseline` / `project_draft_session_lifecycle_to_baseline` 接受草案包、限制、注明参与者截图、事件序列、准确预定得分、文档限制、认证权威、新会议ID和证据记录。供应 `{eventId, uncertaintyMs}` 開始和訪問的變化,以及 `{eventId, effectivePerformanceTick}` 任命和停止。每個被接受的事件都會獲得其原始比特和一個獨立的 0.7 紀錄。准确退休带来了一个输出事件。缺失的证据失败 `SDK.UNRESOLVED_RESOURCE`未知事件的证据是无效的。

`inspectBaselineSessionStateEvent` / `inspect_baseline_session_state_event` 检查固定 0.7 状态事件包装和负载对准确的分数,可靠的权威截图,验证的权威身份证,以及主机的当前审查。时光检查支持 RFC 3339 日历时间,配备预订和常规秒。对于重演,主机可以在其接受事件日志中提供相同会议和事件 ID 下出现的原始事件比特。验证和 pin 检查后,返回相同的 JSON 值 `replayed: true`,未改变的当前审查和两次事件比特序列。不同 JSON 内容在接受 ID 返回下 `SDK.IDEMPOTENCY_CONFLICT`是的召唤者拥有国家申请和可持续存储。

`verifyBaselineSessionStateHistory` / `verify_baseline_session_state_history` 采取准确的分数比特,一个可靠的位置无准备的截图,订购的接收事件,限制,一份文件比特封面,以及验证的权威身份证。它产生的生命周期状态,审查,最后已知的位置,跟踪任务。它返回原始截图、分数和每个事件的第一次接受比特,以接受顺序。相同的重演可以跟随停止。停止后的新状态事件、回归访问变更和时钟域变更被拒绝。该功能不适用于供应状态或外部存储的变化。

`initializeBaselineSessionHistory`, `readBaselineSessionHistory`,和 `commitBaselineSessionStateEvent` (Python snake_case) 使用一个 `EfficientCheckpointStorage` 名称空间和明确的存储比特限制。启动捕获准确的分数和准备的截图比特。一个承诺检查保存的历史以及即将到来的事件,然后在其存储审查时条件地取代检查点。认同的 JSON 返回 `replayed` 没有写作。失去的比较和交换回归 `conflict`• 一个双重的写作结果回来 `unknown` 除非准确的阅读证明了成功。读者重新审查保存的记录,并将音乐状态审查与存储审查分开展示。

破碎的框架、空白的记录、未知的检查点版本和复制接受的记录失败 `SDK.INVALID_STRUCTURE`是的一个存储的 Score 与 snapshot pin 不同意的检查点失败 `SDK.STALE_ARTIFACT`是的读者和承诺在写作之前都拒绝了这些检查点。

操作后 `unknown`,重新打开相同的名称空间,并在报告承诺之前检查保存的历史。如果需要,请退回原始事件比特。确切接受的转换回报 `replayed` 并让检查点比特和存储修订都无关。不同事件或新加密的退款是单独输入,必须通过适当的事件和审查检查。召唤者提供已验证的参与者和时钟证据。产品特定的验证、手表同步和交付保证需要单独的证据。看 [分布式会议合规](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#distributed-sessionのホスト境界と適合証拠).

使用 verifyBaselinePreparedSessionProjection(baselineBytes,baselineLimits, draftBytes, draftLimits, preparedSession)或 verify_baseline_prepared_session_projection(baseline_bytes, baseline_limits, draft_bytes, draft_limits, prepared_session)以以独立供应的 roster 重新播放包。结果提供了源和预定会议身份,以及ZIP身份,预定得分身份和源访问 anchor。会员差异确定受影响的路径。

使用作者BaselineProjectionProvenance(baselineBytes, baselineLimits, draftBytes, draftLimits, input) 或 author_baseline_projection_provenance 与相同的两个档案和名称报告 ID,草案 URI,基线 URI,比特限制和可选准备会议选项。外部报告包含预定的 Score pin 和准确的 ZIP 资源;重演差异增加 SDK.STALE_ARTIFACT。

使用作者BaselineGenerationContext(源、限制、输入)或作者_baseline_generation_context(源、限制等)发行一个单独的 Generative Music 1.1 背景。指定文档 ID、背景 ID、Snapshot URI 和输出比特限制。接受的下套仅包含分数、制作、表达和可携带DSP音乐所有者,已解决的资源。结果保留了准确的截图和其身份。

使用 attachBaselineGenerationContext(parentBytes, parentLimits, snapshotBytes, snapshotLimits, input) 或 attach_baseline_generation_context 与相同的两个档案和界限。除了背景作者输入之外,还提供文档会员路径、截图会员路径和 Manifest 资产 ID。SDK拒绝现有世代伴侣,并确认截图与写作前和重新打开后相匹配。

使用 validateBaselineActiveGenerationContext(源、限制、SnapshotLimits)或 validate_baseline_active_generation_context(源、限制、Snapshot_limits)来检查现有 5.4 包。结果区分比赛,缺席和无效。未有效的结果包括文档路径和JSON指标。档案开启错误,父母会升级SDK错误。

步行 OSTFP Validator 运行相同的检查 `generation-context` 经过Interchange检查,当Manifest宣布一代伴侣时。它将呼叫者的 ZIP 限制单独应用到粘贴的截图,并返回结果如: `memberPath`, `pointer`,和 `keyword` (SDK诊断代码)固定 5.4.0 示例 10 和 12 练习这个阶段。包装没有一代伴侣结束 `interchange` 如果没有先前阶段报告发现。

未解決的父母宣言描述者與 `onMissing: "warn"` 在包装检查中保持可见。比较使用得分、制作、表达和DSP所有者的联系来建立音乐依赖。这些所有者需要内部比特。与 Generation Exchange 共享的截图检查需要缺席或空白 `externalAssets` 对所有声明的截图资源,包括没有活跃图形使用的资源的序列和内部连接。

关于本地证据, `verifyDraftEvidence` / `verify_draft_evidence` 检查艺术品身份。请求和结果授权和验证,此外还需要内部资源分辨率在基础和输出包,分别。未解决的可选外部描述器在身份证明中被允许,并被拒绝 `SDK.UNRESOLVED_RESOURCE` 当同一包用于请求或结果时。

在逆向投影时,提供 maxArchivedEvidenceBytes in TypeScript 或 max_archived_evidence_bytes in Python。设计生成和可再生性证据则被排除在 5.4 ZIP 中,并保留其原始比特和阻止器的代数据存档或存档。将同样的限制转移到外部投影来源,允许重复这种转变。

选择并包装的 Render 投影验证器接受与作者相同的投影选项。准备会议投影验证员也接受证据档案比特限制,并与其明确的参与者彩票相结合。在添加新一代背景之前,请检查基线投影,因为附件会改变父母成员组。

使用作者DraftGenerationCandidate(基础,限制,请求,提议得分,输入)或 author_draft_generation_candidate与相同的基文件,请求和提议得分。提供新鲜的输出背景和输出ID以及文档比特限制。结果包括候选人ZIP、背景和结果比特以及包范围验证。呼叫器提供得分编辑,可以将返回的对象转移到单独的采用API。

与存储的音频模型转换器或保存的报告进行分数更改需要单独重新审查。支持的笔记更新包含包中的证据,在Python中输入TypeScript中的证据ID或Python中的证据_ids,将每个现有证据角色地图到一个新的文档 ID。结果保留了证据成员的路径,并将新主题绑在一起。对于支持的笔记更新,作者将准备好的会话与新分数身份重新联系起来,同时保留其权威、计划、访问和文档/审查身份证。包范围验证器重新创建相同的截图。候选人编辑报告 SDK.UNSUPPORTED_FORMAT 与受影响的会员路线,当重新提交是必要和不可用。通过,将候选人 ZIP 和背景作为输出文件和返回结果转移到现有检查点 API。

使用 inspectDraftCandidateRenderDependencies(源、限制、提议Score)或 inspect_draft_candidate_render_dependencies在授权一个注明候选人之前。对于一个更改的分数,结果列表保存了分数 ID、点位置、预先输出资产身份和分数身份。原始档案在结果中仍然可用。

使用 verifyDraftCandidateRenderReplacement(源、源、候选人、候选人、提议的Score、以前的RenderId、替代RenderId)或 verify_draft_candidate_render_replacement来检查一个独立提供的替代Render。两个档案必须打开,候选人必须包含准确改变的分数,而替代者必须保留一个单独的输出资产和比特的计划、输入点和覆盖范围。结果记录了比较物品的身份。

使用 verifyDraftRenderReplacementPackageScope(基础、输出、限制、请求、结果、 maxDocumentBytes、前RenderId、替代RenderId)或 verify_draft_render_replacement_package_scope 进一步验证有限的笔记和 Render包。一个成功的结果包括替代强制性,笔记变化和准确的结果身份。验证器支持Expression and Portable DSP中的准确 Score and Production pin 更新,并在 rebound 中返回会员路径。同事报告的重新提交和采纳是该操作之外的。

使用 adoptDraftRenderReplacementCandidate 或 adopt_draft_render_replacement_candidate 与常规候选人采用相同的检查点论点,加上以前和替代的 Render ID。收件中添加了 renderReplacement 和所选择的 ID。出版重新使用相同的条件检查点写作和退出规则。

<a id="保存済みチャンクの再検査"></a>
### 保存的查克重新检查

TypeScript 的 restoreEfficientBlobChunk 和 Python 的 restore_efficient_blob_chunk 接收已保存的请求比特、回复比特、消息上限、查克上限,并返回已验证的查克。与现有要求和答案测试相同的诊断适用。如果需要完整的blob,将恢复的范围和新衣服范围集成并转移到API。

<a id="core-54-資源行の構造診断"></a>
### Core 5.4 资源线结构诊断

validateCoreResourceStructure 和 validate_core_resource_structure 接收了 Core 的完整比特和比特上限。结果返回 core.original 的原始字符、diagnostics 的 JSON Pointer 和结构规则。如果诊断件数为零,则表明Core资源线的结构已经通过。要获得外部资产,并确定整个核心的合适性,需要另一个确认。

<a id="ostfpのscore資源行の構造診断"></a>
### OSTFP的Score资源线结构诊断

validateOstfpCoreResourceStructure 和 validate_ostfp_core_resource_structure 接收OSTFP 的完整比特和 ZIP 测试上限。如果通过了包装测试,除了包括原始ZIP和Score的测试结果之外,Manifest的ScorePass、JSON Pointer和规则名称都将返回每项诊断。例如,在 music/main.ostf 的第一个资源行中写入 byteLength 时, /resources/0/byteLength 将添加 additionalProperties。

<a id="ostfpのcoreとportable-dsp資源行の構造診断"></a>
### OSTFP的核心和可携带DSP资源线的结构诊断

validateOstfpResourceStructure 和 validate_ostfp_resource_structure 适用于固定 5.4.0 OSTFP 的Score、Portable DSP 1.0.0、Musical Expression 1.0.0、Reproducibility 1.0.0、Generative Music 1.1.0、Production Session 0.7.0,并返回包含原始档案的测试结果以及每个观看的会员路径、JSON Pointer 结构规则。固定例04 的 DSP 资源行中添加 name 的衍生例中,dsp.json 的 /resources/0/name 包含 additionalProperties。如果 ZIP 或 Manifest 连接的现有测试失败,则将返回错误。

在分阶段验证的资源阶段，如果 dependencies 中的字符串 ID 重复，就在数组位置报告 uniqueItems。对于非字符串值，则在各元素位置报告 type。

Reproducibility 的 decodedAudio 会检查必需信息和数字范围。Reproducibility 和 Generative Music 扩展器检查了每个项目的名称空间和版本数据。数据中的经销商独特的项目将保持在原始工作中。

在 Production asset 行中,我们将 /assets 诊断为:根据固定版本的定义,对 audioSource 所需的样品和其他用途不允许的相同项目进行检查。

<a id="ostfp-manifest-140-素材束縛の構造診断"></a>
### OSTFP Manifest 1.4.0 资产 结构诊断

validateOstfpManifestAssetStructure 和 validate_ostfp_manifest_asset_structure 以 ZIP 限制返回资产、承诺和外部资产的结构视图。结果包括原始 ZIP 和 manifest.json 的完整工作和诊断点。哈什 束縛解決 路径的意義限制在常規包裝檢查中確認。外部 URI 无法访问。

<a id="ostfp-manifest-140の構造診断"></a>
### OSTFP Manifest 1.4.0 的结构诊断

validateOstfpManifestStructure 和 validate_ostfp_manifest_structure 将路径的基本结构、Score 和伴随文档的描述子、Score 版本相应的Production/Distributed 组合、资产和绑定的观点集成。返回元 ZIP 和manifest.json 的完整字符。同伴文件的作用和版本,Score版的使用条件,对象的同伴文件所需的束缚也被诊断。与包中的实体成员相遇,使用常规OSTFP测试。

<a id="ostfpの段階別validator"></a>
### OSTFP的步骤Validator

validateOstfp 和 validate_ostfp 按 ZIP、Manifest、Members 和 Resources 的顺序进行测试。stage 显示到达的最后阶段,结构观测到诊断,测试中SDK错误返回错误。ZIP、Manifest 和包装测试结果可从原始、manifest 和 project 中查看。如果输入失败或论点不正确,则发送错误。如果您无法访问资源,则显示该API 处理的范围已完成。

在 Validator 中添加 take-groups。Core Take Group 的现有测试将以最多 100,000 件进行,并返回Score 通道、指标和诊断代码。

<a id="interchange元資料の参照"></a>
### Interchange 原文 查看

validateCoreInterchange 和 validate_core_interchange 会检查固定Core 5.4.0 的 Interchange 1.0.0 声明参考,并返回原始Core 和保留的资源 ID。URI 没有得到。步骤OSTFP Validator 确认在 interchange 阶段保留的 coreResource 连接。

如果没有交换片段的束缚,步骤Validator错误包含资源ID和Score通道。即使未保留原文工作声明,也需要将作为碎片注册的资源绑定。

Interchange 的 Mapped/estimated 转换方式包括类型和所有权的扫描。单一核心结果的 deferredTargets(Python 称为 deferred_targets)列出需要生产背景的指标。单个CLI将此报告为 requires-production-context。Stale Unresolved 存储记录。

Interchange 测试路由器结构和数字坐标。OSTFP 将可获得的原件的字段长与现有有效的字段范围相匹配。没有评论或阅读MIDI事件的评论。

在Interchange 中,SemanticSubset 表示的特性和损失和回应记录的一致性、损失记录的原件资料ID、存储输出资源ID和连接性进行检查。byteIdentical 的存储输出必须符合保存原始SHA-256。

<a id="ostfp-interchange原本の抽出"></a>
### OSTFP Interchange 原始提取

extractOstfpInterchangeOriginal 和 extract_ostfp_interchange_original 接收OSTFP 的完整字母、ZIP 最高限度、源 ID 以及保留声明和附属性。结果包括原始工作,资源ID,媒体型,SHA-256和长度。输出由通话源管理。损失记录的 mapped·approximated 解决了现有模型转换点。

extractOstfpMigrationEvidence 和 extract_ostfp_migration_evidence 返回固定 5.4.0 OSTFP 的转移计划和需要重新发布的Generation·Reproducibility 文件的路径、元工作、身份证。resources 列出声明的 URI、类型、识别人、依赖ID。每个 binding 包含已确认的资产 ID、通道和完整的字符,如果不被绑定,则将是 null。URI 没有得到。

planOstfpGenerationReissue 和 plan_ostfp_generation_reissue 返回了转移前的Context ID、过去的活跃指定和连接的扫描图的识别和诊断。指定外部OSTFP和内部Snapshot的单独ZIP上限。过去的指定将作为历史回归。

重新发布的准备请求和候选人将参见历史中的要求标准Context和候选人的标准和出口Context。斯纳普肖特的诊断也反映了相关要求和候选人。候选人的要求和背景应对,将被视为即将到来的记录。

authorMigratedGenerationContext 和 author_migrated_generation_context 接收旧OSTFP、选择的历史内容、新ID,将受试的音乐幻灯片转移到试用版并返回外部内容。历史 ZIP 的完整字符将被列入转换结果中。独立指定外部文件的工作限制。

inspectMigratedGenerationLineage 和 inspect_migrated_generation_lineage 可以区分旧OSTFP、试用OSTFP、新文档、过去候选人ID和标准/输出。检查外部Context的所有字符,然后从原来的SnapShot重新运行试用转移,并将识别符合并。结果包括过去和新识别的未来历史,与候选人招聘操作独立。

authorMigratedGenerationRequest 和 author_migrated_generation_request 将与前候选人和新试用文档的历史相结合,然后在指定的Track、Tick 范围和指示中创建新的请求。未來的要求 ID 無法重新使用。结果包括要求的完整工作和识别,外部历史。

DraftCandidateReportReissueError 是一种 SDK.UNSUPPORTED_FORMAT 在创建候选人时,返回需要重新发布的文档通道和报告或 renderAlternatives 相关字段。候选人和招聘结果不会产生。

在创建候选人的archiveExpressionReports(Python是archive_expression_reports)中指定文档路径时,只有在Expression文档中可以确认同样的 authored-fixture 报告的试用转换的原始 ZIP,才能将旧的报告从现有候选人集中删除。检查结果将返回相关护照。保留旧的ZIP,不会产生新的报告。

authorMigratedReproducibilitySubject 和 author_migrated_reproducibility_subject 将您所选择的旧 Reproducibility 文件与旧 ZIP 相结合,并创建新的 ID 的外部试用证据。此分類上一篇: Unknown旧观测将留在旧ZIP中,其他文件使用的资产将留在现有集合中。

restoreDraftMigrationSource 和 restore_draft_migration_source 将固定的 5.4.0 转换器OSTFP 重新检查,以便在独立的 ZIP 顶限内返回完整的字符和标识符。不同于反转,反映编辑到试用包,恢复ZIP记录在历史记录时。

restoreDraftHistorySnapshot 和 restore_draft_history_snapshot 指定了测试OSTFP 历史 ID,并返回了测试的测试历史 ZIP 和 ID。呼叫方可以指定外部和内部的ZIP上限。

例如,`restoreDraftHistorySnapshot(currentBytes, limits, historyId, historyLimits)` 因此,您可以在您所选择的编辑之前获得OSTFP 2.0.0-draft.1 的完整字母。单核心的历史,宣言版本的历史为1.4.0,试用版宣布实际上包含标准版本的ZIP的历史 `SDK.UNSUPPORTED_FORMAT` 要是。

内部的ZIP,档案的长度,会员部署后拜特的总数,会员数量分别。 `historyLimits` 和合并。如果每个值等于上限,则允许,如果一个值超过 `SDK.RESOURCE_LIMIT` 返回。外面的ZIP继续。 `limits` 應用它。
<a id="implementation-profile-10-declarations"></a>
### 实施资料 1.0 声明

`validateReproducibilityGraph(bytes, maxBytes)` / `validate_reproducibility_graph(bytes, max_bytes)` 检查本地参考和依赖图在单独的复制性 1.0.0 报告中。例如,固定示例 09 可以通过此 API 进行检查,同时保持其作者固定和准确的原始字节。结果包括记录计算和解决的过程参考。呼叫者可以单独检查完整的资产比特或重新计算所选择的观察。

`validateOstfp` / `validate_ostfp` 此检查也适用于资源结构验证后包装报告。对于未解决的第一次观察的索赔参考,结果确定了 `reproducibility-graph` 路线,报告的成员路线和 `/observations/0/claimId`是的图形范围的故障可以使用整个会员的空点指标。原始档案和开放项目仍然可用。

将一个积极的第三个论点转移到单独的图形验证器,以收集这些许多发现。它设置 `truncated` 当它遇到另一个发现超越边界时。故障会释放第一个错误。JSON 故障,未支持的个人资料版本和错误的记录仍在扔掉。包装验证器收集到 32 个结果,并添加一个 `SDK.RESOURCE_LIMIT` 诊断,如果发现更多。

示例1.4允许一个活跃的生殖性报告。该报告的资源周期发现使用与其他图表发现相同的包预算。严格的包阅读器在充电时拒绝循环资源图表。

在成功的包验证后,TypeScript返回 `evidenceAvailability.unbound` 和 `truncated`Python 返回 `unbound_evidence` 和 `unbound_evidence_truncated`是的这些字段描述最多 32 个声明的可再生性资源,没有 Manifest 义务。CLI 发行 `evidenceAvailability` 当有输入时咨询输入保持成功的输出代码。验证器不会打开资源 URI。

`inspectPackagedObservationAvailability(profileBytes, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, options?)` / `inspect_packaged_observation_availability` 报告 `bound` 或 `unbound` 每个选择的资源。它使用所命名的包成员的粘贴观察,并默认情况下跟踪资源依赖。只需直接检查使用 `{ includeDependencies: false }` 以 TypeScript 或 `include_dependencies=False` 在Python。过程和观测环境资源仍然保持入口。A `bound` 结果确定了解决的宣言强制性。

`recomputePackagedObservation` / `recompute_packaged_observation` 接收同一项目和报告选择，以及单个资源和合计字节上限。支持比较字节、JSON 值，或计算有符号 16 位及紧凑 24 位 PCM WAVE 录音的最大绝对误差和均方根误差。两份输入可分别采用受支持的位深。比较 PCM 时须指定正数帧上限。若清单未绑定所选资源，请使用以下参数提供完整字节 `externalResources` 在 TypeScript 选项或 `external_resources` 作为Python的关键词。地图仅接受选定的,无链接的资源ID。包和外部字节共享两种限制,并对报告的保存身份进行检查。结果列出消耗的外部ID `externallySuppliedResourceIds`是的直接比较,设置 `includeDependencies: false` 或 `include_dependencies=False`.

收集模式报告每个不合格依赖输入的位置,如: `/resources/0/dependencies/0` 和 `/processes/1/dependsOnProcessIds/0`是的有效的边缘仍在为周期进行检查。包含一个循环的每个密切连接的组件都会产生一个发现,最多有16个会员ID。周期结果与参考结果相同的预算。返回的过程行只涵盖本地检查成功的输入。一个不满的发现列表仍然表明一个无效的图表。

`inspectImplementationProfile(source, maxByteLength)` / `inspect_implementation_profile(source, max_byte_length)` 返回准确的输入比特和当地索赔、报价和依赖的总结。它检查每个集合内独特的ID,本地链接,准确的家庭版本,有限的限制以及对特定观察的观察或外部报告参考的存在。证据按记录类型返回。完整的计划验证、证据论文解析和能力谈判在本API范围之外。

每份报价都包括 `effectiveLimits`, `emptyLimitIntersections`,和 `requiredDependencies`是的数字界限使用最低声明的上限。样品率和音频频计算使用分类集交叉。一个被遗忘的尺寸在任何地方都缺席。列出的任何尺寸 `emptyLimitIntersections` 它没有合适的价值。依赖是报价本身的依赖,以及其提及的索赔的依赖,由ID分倍。其可用性值来自提供的文件。报价分析是约为一百万支票每输入。

`inspectImplementationProfileEvidence(profileBytes, maxProfileBytes, claimId, evidenceIndex, reportBytes, maxReportBytes)` / `inspect_implementation_profile_evidence` 检查所选择的参考对呼叫提供的比特。可再生性 1.0 索赔收益 `claim-reference`· 观察成果 `observation-reference` 其声明基础、状态和链接的索赔身份证。外部报告成果 `artifact-only` 因为它的记录名称空间需要一个单独的读者。两个输入比特序列都保留。此 API 可验证 Artifact Byte 身份和本地记录分辨率。观察的状态仍然是一个报告声明。

`verifyImplementationObservationBindings` / `verify_implementation_observation_bindings` 采取相同的证据选择,一个地图的资源ID到原始比特,并根据资源和集成比特限制。对于所提到的观察,如 `met` 或 `unmet`,检查直接主题、可选参考、索赔要求和观察证据资源,分复相同的ID。它检查了每个SHA-256和长度,并保留了比特。它还检查观察员,时间表的存在和环境参考。选择器评估、过渡依赖、测量计算和观察员信任在这个API范围之外。

`recomputeImplementationObservationEquality` / `recompute_implementation_observation_equality` 相同的论点,独立评估。 `bytes-equal` 或 `json-value-equal`是的比特比较支持整个艺术品和比特范围。JSON 比较支持整体值、JSON 指标和本地 ID。它回来 `computedStatus` 单独从 `observedStatus`更多 `matchesReportedStatus`是的保留的结果比特索赔可以将提供的对象与其无二资源的完整身份进行比较。不支持的标准或双重选择器产生SDK错误。

平等和PCM计算可以要求在比较工作者之前进行额外的证据验证。通过终端 TypeScript 选项对象,例如 `{ includeDependencies: true, includeObservationEnvironmentResources: true }`,或相应的Python关键词论点,例如 `include_dependencies=True, include_observation_environment_resources=True`是的过程资源选项可以独立选择。所有所选择的资源均共享相同的比特预算。

结果是 `measurementConsistency` 检查观测的匹配尺寸分别从 `matchesReportedStatus`是的一个波莱恩测量可以产生 `match` 或 `mismatch` 其具体价值。其它结果是 `missing` (不符合地图) `invalid` (错误收集或错误单位或值类型),以及 `ambiguous` (多重相匹配的尺寸)相匹配的测量可以与矛盾的 ⁇ 状态相结合。

<a id="compare-bound-pcm-audio"></a>

`recomputeImplementationObservationPcm` / `recompute_implementation_observation_pcm`

比较与 PCM 审计 API 的导入路径为 `ostf-sdk-development/audio-analysis` 或 `ostf_sdk.audio_analysis`. [JavaScript 例子](../../../../examples/sdk/pcm-depth/compare.mjs) · [Python 例子](../../../../examples/sdk/pcm-depth/compare.py)

传入绑定校验参数和正帧预算。提供完整 RIFF/WAVE 文件，分别声明有符号 16 位或打包 24 位小端解码。支持标准 PCM，以及有效位数与容器位数相同的整数 PCM 子型 WAVE_FORMAT_EXTENSIBLE。两个操作数位深可不同。以相同帧数、采样率和声道数比较。可用共享条件窗口或两个明确帧选择器限制比较。

`wave-pcm-comparison` · `decodedAudio.decoderDescription` · `pcmWaveS16leDecoder` / `PCM_WAVE_S16LE_DECODER` · `pcmWaveS24leDecoder` / `PCM_WAVE_S24LE_DECODER`

结果给出归一化振幅的最大绝对误差或均方根误差、比较的帧数、声道数和采样率。一致性检查还会核对观测记录中的值、单位和比较范围。

峰值误差给出最大的样本差。均方根误差也计入响亮片段之后的微弱差异。两种输入均转换到有符号 24 位整数刻度。SDK 精确累加差值的平方，将总和转换为 binary64，除以样本数，取平方根，再除以 8,388,608。将相同的样本对重排不会改变结果。

`computedValue` · `measurementConsistency` · [PCM](../../../guides/zh/audio.md#pcm-depth)

共享的Stereo样本 `sdk/fixtures/pcm-observation-comparison.json` 两条框在48000Hz上比较。最大绝对错误为 0.5 和 RMS 错误约为 0.3535533905932738.最大错误宽容 0.5 个收益 `met`.

相同的固定 `mixedPackage` 案例链接 `reference-a` 在包装中,并提供完整的WAVE比特 `reference-b` 通过外部资源地图。共享比特限制为104和框架限制为2允许最大错误计算。一个比特限制为103,一个框限制为1或一个变化的参考会产生SDK错误。

 `mixedPackage.offsetRms` 案例比较主体框1与外部参考框0。一个框架的 RMS 错误为 0.375,相当于报告的测量。比较需要 1 个框架限制和 104 个字节限制,因为在选择框架之前,两个完整的 WAVE 文件都被验证。

兩個有效的窗口與不同長度的收益 `SDK.UNSUPPORTED_FORMAT`是的超越验证流产的窗口 `SDK.UNRESOLVED_RESOURCE` 与报告关系错误指标。例如, `/claims/0/reference/selector/window` 确定第一个索赔的参考选择者。

经过验证的PCM运营商也必须有相同的样品率和频道计算。一个48kHz的类固态主题与44.1kHz的类固态参考报告两率相匹配。48 kHz 单重参考报告频道错误。二、诊断使用 `SDK.UNSUPPORTED_FORMAT`.

对不同率、频道计算或选定的框架计算的验证运营商,捕获 `PcmComparisonUnavailableError`一种子类的 `SdkError`是的它保留 `verifiedEvidence` (`verified_evidence` 在Python),其中包含原始比特和声明的观察状态。是的, `mismatch` 田野持有 `field`, `subject`,和 `reference`是的包 API 还列出外部 ID 在 `externallySuppliedResourceIds` (`externally_supplied_resource_ids`) )例外没有计算的比较状态或值。

调用 `error.toAuditRecord()` 以 TypeScript 或 `error.to_audit_record()` 在Python中,您可以获得 JSON 兼容的本地记录。版本 1 保留报告身份、索赔和观察 ID、原始报告状态和基础、验证资源身份、外部资源 ID 和错误相匹配。它不包含内置的源比特或计算的测量,并将原始观察保持不变。

`verifyPcmAuditRecord` / `verify_pcm_audit_record` 接收的审计,原始报告比特和报告比特限制,然后一个资源比特地图和个别和集成限制。它检查报告的身份和观察数据。列出的每个资源都必须符合审计身份和上传报告的声明。结果使用范围 `pcm-audit-listed-identities`是的审计的资源列表的错误和完整性在本检查之外。

要准确的资源组检查,使用 `verifyPcmAuditScope` / `verify_pcm_audit_scope` 与对比审计,个人资料比特和限制,个人资料索赔ID和证据指数,然后原始报告和资源验证论点。可选版本1 `evidenceScope` 领域记录是否依赖,过程和观测环境资源被包含。验证人使用这些保存的旗帜,并拒绝冲突明确的选项。对于没有字段的旧记录,请通过原始选项,如: `includeDependencies: true` 对于包 API 的默认依赖范围。结果使用 `pcm-audit-selected-identities` 包括有效的 `evidenceScope`是的比较本身仍然在这个检查之外。

`verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)` / `verify_packaged_pcm_audit_origins` 检查报告身份和列出的资源声明符合包,并且记录的外部 ID 正是没有 Manifest 承诺的列出的资源。返回范围 `pcm-audit-package-origins` 每个列出的资源的强制性状态。如果审计内容 `packageIdentity`,它还检查了完整的档案的SHA-256和长度。包装的比较错误包括此 pin 默认情况下。要保存对同等重包的连接检查的审计,请忽略 `toAuditRecord({ includePackageIdentity: false })` 或 `to_audit_record(include_package_identity=False)`是的使用其他审计验证器来检查外部比特或选择范围的完整性。

<a id="verify-packaged-pcm-audit"></a>

TypeScript,JavaScribt和Python的稳定包装PCM审计合同. ▁一个工程师重新打开一个交接的OSTFP可以检查为保存的比较而提供的音频文件是原始报告所指明的同一件文物. [SDK 范围](../../../../sdk/SCOPE.json)

`verifyPackagedPcmAudit` / `verify_packaged_pcm_audit` 结合起源和选择范围检查。通过审计,个人资料比特和个人资料比特限制,个人资料索赔ID和证据指数,开放项目,报告会员路径和报告比特限制,然后为资源和集成比特限制。提供无限资源通过 `externalResources` 或 `external_resources`是的结果使用范围 `pcm-audit-package-evidence` 并包括经核实的身份、有效证据范围和来源细节。 ▁这一操作使得比较结果没有被计算出来. ▁用存档针进行的审计 拒绝用字节不同的重包装 `SDK.STALE_ARTIFACT`. ▁如果报告、装订和完整的资源身份都同意,没有这种标记的审计可以核实重新包装。

验证器 CLI 展示相同的检查 `--pcm-audit`是的放下 `--scope direct` 或单独选择的 `dependencies`, `process`,和 `environment` 在审计文件之前,明确指定范围。保存范围必须同意任何明确的选择。CLI 只从明确提供的本地文件论点中阅读外部比特。成功的 JSON 输出包含 SDK 结果 `auditVerification`.

共享的PCM固定 `mixedPackage.auditScope` 但是,这三个旗帜都存在。它包括比较过程的参数资源,其依赖性,以及属于观测环境的配置资源。删除任何这些 ID 产生 `SDK.UNRESOLVED_RESOURCE` 检查保存范围。

适用于 `identified-method` 或 `human-protocol`,在召唤强制性验证员时,根据其标准资源 ID 提供完整的方法或协议文件。返回的 `externalCriterion` 它携带了方法单位、比较和边界,或者是人类问题。一个人的协议需要一个 `human-decision` 基地。关于方法报告, `reportedMethodMeasurement` 只描述内部计算。例如,一个3点的报告值满足了3点以下的边界。 `greater-or-equal`是的此检查使用已报告的值,并使方法不透明。

通过一个结局 `true` 以 TypeScript 或 `include_dependencies=True` 在Python中,检查可访问的资源依赖图表。结果的范围变成 `implementation-observation-transitive-bindings`是的它包括 `directResourceIds` 每一个约束的 `dependencies`是的例如,当主体和协议都依赖于一个保存状态时,在该 ID 下一次提供状态字节。验证者将其长度计算一次,对总限,并报告两种依赖性链接。

如果声明或观察命名一个过程,验证人也会返回 `provenance` 序列与过程、环境和软件 ID、参考随机流、依赖过程 ID 和资源 ID。只有在另一个环境中可用的软件 ID 无法解决。这些行中的资源输入证实了本地声明的解决方案。完整的结果仍在 `bindings`.

以 TypeScript, Pass `includeDependencies` 跟随的 `true` 為 `includeProcessResources`是的在Python,通过 `include_process_resources=True`是的返回的 `processResourceIds` 列出所包含的过程衍生ID `bindings`是的由参考过程所使用的种子必须在其声明资源ID下供应。如果两种选项都被启用,则种子和其他流程产生的资产也作为依赖通道的根源。共享资产计算一次相同的比特预算。使用 TypeScript 的第三个可选 boolean 独立选择观察环境,或者在 Python 中包含_observation_environment_resources=True。例如,没有过程的报告可以验证保存的环境配置和其依赖于TypeScript旗帜(真实、虚假、真实)。结果列出观察EnvironmentResourceIds。一个没有环境的人类决策有一个空白的列表。

`checkImplementationOffer(source, maxByteLength, offerId, request)` / `check_implementation_offer` 接收一个报价 ID 和一个或多个请求 `{module, family, version, action}` 序列和可选 `limits`是的每个行必须符合该报价中的一个索赔。数字请求值需要计算;请求列出必须支持的每个值。结果报告 `unsupported`, `unavailable`, `unknown`或 `declared-match`,与此事先例的结论为集体状态。一个单纯的文本限制的要求,一个错过的要求限制,或一代需要解决的报价,产生了一个未知的发现。宣布的比赛不确定运行时间可用性、验证的证据或执行许可。

```js
const profile = inspectImplementationProfile(profileBytes, 16_384);
const declaredOffer = profile.offers.find(offer => offer.id === "basic-reader-offer");
```
<a id="vst3-ostf-tools-descriptor-decoding"></a>
### VST3 OSTF 工具描述器解码

`parseDraftToolDescription(bytes)` / `parse_draft_tool_description(bytes)` 将从发现界面中获取的 UTF-8 位数解除,限量为 65,536 位。它检查 JSON 以及审查、操作、目标和要求功能字段。将返回的能力转移到 `negotiateDraftTool` / `negotiate_draft_tool` 与主机的能力,目标和可用的功能。

`parseDraftVelocityChanges(bytes)` / `parse_draft_velocity_changes(bytes)` 解除一个有限的 JSON 序列,如 `[{"noteId":"n1","before":60,"after":72}]`是的将解码的变更转移到主机的步骤或保存路径以及其现有选择和审查信息。

<a id="共通のツール提案要求"></a>
### 共用工具要求

`encodeDraftToolProposalRequest(host, tool, target, features, operation, inputBytes)` / `encode_draft_tool_proposal_request(...)` 将符合当前对象和可用的功能的操作转换为UTF-8 JSON要求。输入 JSON 由呼叫侧准备,并保持其工作。如果谈判不进行 `SDK.INVALID_ARGUMENT`如果包含包围的要求超过65,536个字节 `SDK.RESOURCE_LIMIT` 返回。

`parseDraftToolProposalRequest(bytes)` / `parse_draft_tool_proposal_request(...)` 检查修改、操作ID、对象类型、输入的四个字段。操作独特的输入验证、权限验证、编辑确认,应处理使用前。生成的字符是C++。 `readToolProposal` 可以交给。[共通建议 转移测试规格](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

<a id="note-split-editing"></a>
### 分布编辑

`parseDraftNoteSplits(bytes, selectedNotes)` / `parse_draft_note_splits(...)` 检查一项草案笔记分裂提案对主持人 `{noteId,startTick,endTick}` 间隔。它检查订单,不超越,限制和速度,并留下空白的冲击列表作为无关紧要。它返回主持人的审查和编辑处理的提议数据。 [共享例子](../../../../sdk/fixtures/tool-note-split-cases.json)

`stageDraftNoteSplits(bytes, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)` / `stage_draft_note_splits(...)` 检查审查,并分配笔记 ID。提供现有和持久的ID `reservedIds` 每次发作后,在一组中第一次发作后,只有一个新 ID。返回的计划保留了源代码在其第一次冲击时,并忽略了无-op 组。主持人仍然验证参考,并继续编辑。

`writeDraftCoreNoteSplits(source, expectedIdentity, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_draft_core_note_splits(...)` prepares an edited standalone Core 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate for the basic direct-Note subset. 编辑的单一核心 5.4.0, 6.0.0-draft.1 或 6.0.0 候选人为基本直接笔记子组。It derives the selected intervals from the pinned Score, checks new IDs against Score Notes, and updates the selected Note rows and any Harmony Scale targets that refer to them. 它将从所选择的分数中取出,检查新的 IDs against Score Notes,并更新所选择的分数行和任何与它们有关的 Harmony Scale 目标。Finite Performance Plans with valid source selectors and Track parts are retained; a Visit Part may replace an explicitly named playingRole Direction on the same Track if it intersects the Visit. 有有效的源选项和轨道部分的终端性能计划被保留; 如果它跨越访问,则可以取代一个明确命名的角色方向。Conflicting timed roles must be explicitly replaced。Valid pitchRange Directions are retained without transposing the selected notes; the writer checks interval overlap, pitch bounds and any declared instrument range. 有效的字符串指南保持,而不会转移所选的笔记; 作者检查过渡间隔,字符串界限和任何声明的工具范围。It also preserves improvisation Directions that use an explicit scale, the declared Song scale, or a recognized effective tonal Key throughout the direction interval. 它还保留了使用一个明确的尺寸,声明的歌曲尺寸,或在整个方向间隔中认可的有效的音频密钥。独家终端的关键变化不会影响合格性。Timed Harmony Scales are preserved if their references resolve and referenced scales do not overlap within the Direction. 时间和谐的尺寸保留,如果其参考分解,并且参考尺寸不超过方向。A Scale targeting a split Note retains the original target and gains each additional fragment ID immediately after it, in stroke order. 一个分裂笔记的目标保持原始目标,并在其之后立即获得每个额外的分裂ID。The Scale Timing is unchanged。It does not quantize pitches to that scale。每個發生的衝擊都繼承了明確的釋放速度,概率0或1,以及相對速度偏差。Omitted attributes stay omitted 被遗忘的属性。Fractional probability and any resulting velocity endpoint outside 1–127 are outside the supported scope. 失败的概率和任何结果速度终点在支持范围之外。The host still owns its revision guard and persistence。Companions and richer Note or Score references are outside this write path. 同行和丰富的笔记或分数参考是此写道之外。Core 5.4.0 的 Chord 会检查并保持单一的 ID、Tick 区域、标签、指定路径、半音间隔、基于声音。指 Chord 的 Scale 对象 ID 保持。Core 5.4.0 扩展指南检查并保持点的at 或 start 和 duration 区域,以及名称空间的参数。数据中的单独参考不被解释或转换,在单独的工具方面判断分配后应用。

对于候选人 OSTFP,通过 `{ candidate: true }` 以 TypeScript 或 `candidate=True` 在Python。候选读者根据同一伴侣审查规则重新打开保存的ZIP。看《 [候选人分裂例子](../examples/sdk/candidate-note-split.md) 对于TypeScript和Python。

`writeOstfpNoteSplits(source, expectedIdentity, limits, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_ostfp_note_splits(...)` 适用于 OSTFP 1.4 的相同子设置,使用原始档案身份。它新鲜化得分的消化,并保留当地资产。只有路由生产会议 0.7.0,它还更新了生产分数强制性和宣言文件消化。其他伴侣国家需要单独的审查。

在 Core 和 OSTFP 中，TypeScript 和 JavaScript 的音符拆分与音阶添加均使用调用时的方案字节。音符拆分还会保存选区与新的音符 ID，保存 OSTFP 时也会保存 ZIP 限制。方案上限为 65,536 字节。

`resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds?)` / `resolve_draft_velocity_scope(...)` 接收来自活跃采取的笔记,与 `id`绝对得分 `startTick` 可选的 `velocity`是的提供解决的半开放范围为一个字符,部分或采取。明确的选择缩短了范围,可能是空的。结果保留了缺乏的作者价值,如 `before: null` 和供应 `effectiveVelocity` 单独处理。

`resolveDraftVelocityTargetRange(bytes, maxBytes, kind, id, bounds?)` / `resolve_draft_velocity_target_range(...)` 在 Core 5.4.0、6.0.0-draft.1 或候选 6.0.0 中，按 ID 将一个 Chord 或 Section 解析为 Score tick 范围。可选边界与该范围取交集（TypeScript 使用 `{startTick, endTick}`Python 使用一对。一个不合并的范围回来 `null` / `None`是的主持人单独提供活跃的接收。

`resolveDraftVelocityOwnerSpans(startTick, endTick, spans)` / `resolve_draft_velocity_owner_spans(...)` 将主持人提供的所有权交叉与所需范围,并返回订购分配。例如,西班牙 `[0,480)` 以 A 和 `[480,960)` 在 Take B 收益 `[240,480)` 和 `[480,720)` 对于一个请求 `[240,720)`是的每個區域都包括 `trackId`, `clipId` 和 `takeId`是的请求内部的漏洞和漏洞被拒绝。

`resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)` / `resolve_draft_velocity_comp_spans(...)` 主持人选择的 Core Comp 的地图 `compRegions` 这些财产的所有权。包含一个沉默区域的请求范围返回 `SDK.UNRESOLVED_RESOURCE`是的主机在呼叫此 API 之前选择并检查 Comp 及其源参考。

`resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)` / `resolve_draft_core_velocity_comp_spans(...)` 接受 Core 5.4.0 和继承的 Core 5.2.0 Take Group 布局。它在预测明确选择的 Comp 之前进行有限的 Take Group 验证。未解决的 Take/Clip 引用阻止一个范围被返回。对于Core 5.2.0来说,这是一个单纯阅读的 Comp搜索。Core 和 OSTFP 写 APIs 保留其文档支持的版本。

`inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)` / `inspect_draft_core_comp_note_links(...)` 返回已选定的 Comp 的验证 `noteLinks` 顺序,跟踪,采取组和 Comp ID。链接明确识别 `sourceNoteId` 和 `outputNoteId` 夫妻。使用主机的所有者和审查检查,在排序变更之前。

`resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)` / `resolve_draft_core_comp_output_notes(...)` 发现明确选择的笔记在 Comp's `outputClipIds` 和返回Track,Clip,Note ID和作者速度(`before`) )它接受与 Comp 检查相同的核心版本,并将所选择的输出剪辑与任何链接源剪辑分开。

`writeDraftCoreCompOutputVelocities(source, expectedIdentity, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_draft_core_comp_output_velocities(...)` 准备一个单独的核心 5.4.0 候选人,仅限于所选择的 Comp 的输出笔记。它保留了存储的活跃计算,输出允许旗帜,链接源笔记和所有其他得分比特。主持人承诺返回的候选人。

`writeOstfpCompOutputVelocities(source, expectedIdentity, limits, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_ostfp_comp_output_velocities(...)` 使用原始 OSTFP 1.4 档案身份和相同的 Comp 选择合同。它适用于现有的速度伴侣评论,并更新了支持的路由 - 仅生产和宣言的分数点。

`resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)` / `resolve_draft_velocity_owner_notes(...)` 将每个分区与其匹配笔记来源相结合。每个源头都有 `trackId`, `clipId`, `takeId`, `notes` 可选的 `selectedNoteIds`是的结果保留了该所有权和间隔,并与分散的笔记。主机在编辑可写的剪辑时使用这些身份。

`planDraftVelocityClipEdits(candidates, targets, proposals)` / `plan_draft_velocity_clip_edits(...)` 团体将提议分散到核心和OSTFP集合作家接受的编辑记录中。每个托管提供的目标地图,一个主人 `targetTrackId` 和 `targetClipId`是的每個提議都與所有者相結合 `change`是的注明 ID 必须与目的地共享。一个失去的目标,一个超越范围的笔记,一个钢值或一个重复的目的地笔记块的规划。

 [采用的固定](../../../../sdk/fixtures/tool-adopted-velocity-cases.json) 模型一个分区与主机范围跨越一个带交换器在点480。第二张剪辑从480点开始,所以其本地笔记本在320点开始,转移到分辨率范围为800点。TypeScript 和 Python 工具测试使用此固定器连接范围分辨率、所有者选择、编辑规划和 OSTFP 重新打开。

`writeDraftCoreVelocityBatch(source, expectedIdentity, maxBytes, edits)` / `write_draft_core_velocity_batch(...)` 编制一个单独的核心候选人,使用每个特定的Track/Clip所有者的一个编辑。每个编辑都提供其所选择的笔记 ID 和更改。一个失败的Clip编辑没有候选人。

`writeOstfpVelocityBatch(source, expectedIdentity, limits, edits)` / `write_ostfp_velocity_batch(...)` 接受与 OSTFP 1.4 档案身份相同的编辑。候选人 OSTFP Pass `{ candidate: true }` 以 TypeScript 或 `candidate=True` 在Python。作者重新审查单片伴侣,检查每个编辑,并与选择的读者重新打开结果的ZIP。任何剪辑中的钢档案身份或钢值拒绝了完整的集合。

TypeScript 和 JavaScript 的 Core 和 OSTFP 批量编辑以及 Comp 输出编辑在调用时固定输入标识、选区和变更方案，OSTFP 还会固定 ZIP 限制。Promise 等待期间，应用可以更改下一次选区或方案，当前保存结果保持一致。

对于 VST3 主机,C++ SDK `readVelocityProposal` 收取这些比特从 IID 草案中。在谈判操作后,提供一张像 `[{"noteId":"n1","before":60}]`. [Windows 固定和分配检查](cpp/README.md)

`parseDraftScaleAdditions(bytes, startTick, endTick)` / `parse_draft_scale_additions(bytes, start_tick, end_tick)` 检查一个有限的,仅添加的 Scale 支付负载对一个主持的半开放的 Score 点数范围。主持人在承诺之前仍然检查当前的分数和修订。

`stageDraftScaleAdditions(bytes, startTick, endTick, expectedRevision, currentRevision, existing)` / `stage_draft_scale_additions(...)` 接受目前的 Score 的完整列表(`id`, `start`, `duration`) )它拒绝对现有尺寸进行修订,对现有尺寸进行双重识别,以及过度加载的附件。操作返回已检查的补充,以便主机在其审查监护下进行。

在创建确认候选人之前,拒绝现有Scale的空、缺、重复ID和错误时刻作为结构错误。

 `DraftOstfpScaleHost` 建筑师接受相同的候选人选项。它使用一个格式,以便在整个交易历史上进行选择和排序,而 Undo 则恢复了准确的原始档案。

对于一个6.0.0候选人,Scale背景读者和独立作家直接接受候选人核心。要坚持同样的提议在候选人OSTFP,通过 `{ candidate: true }` 到 `writeOstfpScaleAdditions` 或 `candidate=True` 到 `write_ostfp_scale_additions`.

`writeDraftCoreScaleAdditions(source, expectedIdentity, maxBytes, startTick, endTick, proposal)` / `write_draft_core_scale_additions(...)` 检查所选择的分数的准确身份,并附加验证的附件到 `harmony.scales` 适用于独立 Core 5.4.0、6.0.0-draft.1 或候选 6.0.0 文档。返回原件、编辑后的字节和重新打开后的检查结果。宿主负责在保存前检查修订版本。

`writeOstfpScaleAdditions(source, expectedIdentity, limits, startTick, endTick, proposal)` / `write_ostfp_scale_additions(...)` 使用整个 OSTFP 1.4 档案的身份。它添加了 Scales,更新了 Manifest Score 消化器,保留了本地资产比特,并重新打开结果。可选路由 - 仅生产 0.7.0 使用相同的狭窄伴随范围,速度节省。作者更新了其得分消化和相应的 Manifest 文档消化。其他同行、外部资产、显明的代数据和扩展范围不属于此范围。

`inspectOstfpProductionHostExtension(source, limits, namespace, version)` / `inspect_ostfp_production_host_extension(...)` 阅读相匹配的生产 `hostExtensions` 付费。呼叫器提供应用所属的名称空间和版本,如: `org.example.host` 和 `1.0`是的结果包括分配的付费负载和生产成员和档案的准确比特。失落的比赛回归 `null` / `None`是的支付负载是应用属的数据。护照 `{ candidate: true }` 以 TypeScript 或 `candidate=True` 在Python检查候选人生产。候选读者确认继承的扩展包,并保留会员比特。

`replaceCandidateProductionHostExtension(source, expectedIdentity, limits, namespace, version, payload)` 其 Python 等式 `replace_candidate_production_host_extension` 将 JSON 对象替换为现有,独特识别的候选人扩展。呼叫器提供准确的基档案身份和UTF-8 JSON 字节。作者只会改变数据和 Manifest Production 消化,然后重新打开包。 `addCandidateProductionHostExtension` / `add_candidate_production_host_extension` 添加一个新的名称空间/版本对,并拒绝复制。 `removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` 除去一个现有夫妇,而不承担付费负担。最后一件物品被删除时,留下一个空的序列。生产消化依赖、内置证据和存储的音频模型排放器需要单独审查。得分变化的写作和投影需要在付费负载时进行单独的审查。

`transferReviewedProductionHostExtension` / `transfer_reviewed_production_host_extension` 接收固定 OSTFP 1.4 源、其审查身份、候选人目标、其审查身份、限制、名称空间、版本以及主持审查的 JSON 比特。兩個 ZIP 必須匹配他們的相應身份。消息来源必须宣布延长,候选人必须接受作为新入口。主持人确定了付费负载及其可行性。

结果是 `inspectionScope` / `inspection_scope` 是 `package` 批准 OSTFP 1.4 和候选人路径。看《 [主持扩展编辑例子](../examples/sdk/candidate-production-host-extension.md)是的对于 OSTFP 1.1.0 与核心 5.1.0 和生产 0.4.0 它是 `legacy-production`是的此路径检查了有限的 ZIP 和 Score 和 Production 排泄物、版本和 Score 连接。完整的包验证和编辑/保存支持仍然分开。




阅读“readDraftScaleContext” /“read_draft_scale_context”的和谐范围。Harmony 背景的阅读结果包括原始、PPQ、要求区和半开放间隔交叉的 Chord Scale。保持原始顺序和各个项目的所有字段。拒绝重复同类ID和不合法时刻,包括区域外。确认时的ID测试适用于整个Score。


在 Production Session 0.7.0 中,无论是有效、无效或Bipass状态,在原始VST3的utility或instrument中,可保留无可携带DSP、专用自动化的设备列,每个ID都有单一的所有权频道,并且经过路线检查时可存储。按顺序、启用、交换、插件描述和指定的onUnavailable 保持。与 Score 编辑相关的工具不会重新运行或重新生成列表。如果有 stateAssetId,则将明确绑定的本地pluginState 保持在原始字符中。如果状态参考未解决,则报告 production-plugin-state-unresolved。SDK 不会加载插件,发现是在主机侧的 IID 查询中进行的。


重新打开时保存的设备列按 channel.deviceIds 顺序获取。可以返回 enabled、bypass、plugin 描述器、onUnavailable 和状态资产的解决状态,并仅以原始资产获得已解决的本地资产。这是存储时间的值,自动化应用后的状态将单独评估。TypeScript 使用 project.inspectProductionDeviceChain(channelId),Python 使用 project.inspect_production_device_chain(channel_id)。


velocity 提议的空序列表示没有变更。主持人不会写出或登记Undo,也不会继续修改号码。

VST3 主持人提供 Scale 提议,C++ `readScaleProposal` 和 `IScaleProposal` 使用它。要求的 `readDraftScaleContext` 又是 `read_draft_scale_context` 通过获得的PPQ,区域,代码和规模。`encodeDraftScaleContext` 又是 `encode_draft_scale_context` 只将这些5个项目转换为UTF-8 JSON,拒绝超过65,536位元。返回的字段在主持人中进行,Score存储分开,与原始识别符和修改相匹配。 [VST3 协调程序](cpp/README.md)

TypeScript 和 Python `DraftOstfpScaleHost` 这是一个单一OSTFP的内存参考实施。`select` 以和谐的背景为主,`stage` 要检查提议,准备保留候选人。`commit` 我将采用。`discard` 可取消保留候选人。`undo` 将恢复整个档案,并继续修改。在Python `select` 其结果。 `context` 在和谐的背景下,`commit` 是的 `undo` 其结果。 `archive` 这里有档案。永久存储的输入和恢复由呼叫方管理。


<a id="portable-dspフォールバック置換の候補検査"></a>
### Portable DSP 跟踪替代的候选人测试

verifyDraftDspFallbackReplacement/verify_draft_dsp_fallback_replacement 接收原始OSTFP、原始SHA-256和长度、创建的候选OSTFP、阅读上限、替代ID。接收的候选人,仅更新了对象替代,相应的生产区域,新的本地声音和明确的束缚,相关的黑客。新旧资产的媒体类型、样品率、框架数量、频道数量和宣言长度相匹配。成功时,返回候选人工作和新资产的标识符。永久化前的竞争和保存由主持人管理。

可使用 adoptDraftDspFallbackReplacement/adopt_draft_dsp_fallback_replacement。启动现有 Draft Adoption 检查点后,将与确认 ID 相同的原件和候选人交付。经过验证后,与存储的改造进行比较,并将项目和确认接收记录同时保存。返回时,同一接收记录将返回,使用相同的ID给不同的候选人则将返回 SDK.IDEMPOTENCY_CONFLICT。接收记录中的 dspFallbackReplacement.alternativeId 表示替代对象。生產採用的結果不存在於此操作中。

<a id="ostfp-host-inventory"></a>
## OSTFP 主持人存档

`await inspectOstfpHostInventory(project)` / `inspect_ostfp_host_inventory(project)` 接收符合 5.4 的结果,本地草案或候选人包检查。该报告包括原始的ZIP身份,保存的Manifest和伴侣版本,资产描述器,以及与准确的会员路径和身份的本地联系。与比賽結合 `documentPath`, `resourceKind`,和 `resourceId` 一起。无线资源、未解决的外部资产ID和所需的虚假文件仍然可见。 `externalAssets` 列出存储的外部描述,包括 URI 和可选消化,并将默认列入空白列表。检查不向这些 URI 转移。缺少的外部描述器 `onMissing: fail` 在此 API 可以运行之前,由包检查拒绝。对于本地包与历史,该报告还包括 history.sourceHistoryId 和 history.entries。每个输入都包含保存的路径、类型、版本、SHA-256 和比特长度。存储库不会打开被纳入的ZIP。API 描述保存状态,并将主机支持决策和媒体解码给呼叫者。

已检查的清单在无关元数据中包含高精度值时，仍可获取清单信息并核验调用方提供的外部素材。调用方仍可访问原始归档字节。

`preflightEditionOstfp` / `preflight_edition_ostfp` 会把多个外部素材阻塞项列在 `findings`，并附上目标素材 ID 和 Manifest 中的位置。宿主可以在重试前一起显示缺失文件、哈希不匹配和未声明的 ID。素材检查失败时，读取和试听会被阻止。原始字节仍可保留。 `inspectEditionOstfp` / `inspect_edition_ostfp` 和版本验证器仍返回首个拒绝原因。 [共用交接示例](../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

`validateEditionOstfp` / `validate_edition_ostfp` 显示第一个错误的已识别目标为 `errorTargetId` (可选)或 `error_target_id` (`None` (在无法提供时)。 打开飞行前使用此值与 `findings[].targetId`. 重复的具有明确约束力的报告 `SDK.INVALID_MANIFEST` ▁在后面的一行中, `/bindings/<index>` 指针,以资源ID为目标. ▁以前公布的拒绝和原始档案保存仍然适用。 [具有约束力的诊断合同](PROJECT_BINDING_DIAGNOSTICS.ja.md)

若外部素材的授权标记缺失或无效，打开预检会返回 SDK.INVALID_MANIFEST，并指出素材 ID 和 /externalAssets/<index>/authorizationRequired。即使提供字节的校验值匹配，声明仍无效。宿主可读取已验证的乐谱概要并保留原始归档。

外部素材 ID 重复或与内嵌素材 ID 冲突时，打开预检会在外部声明的 id 字段报告 SDK.INVALID_MANIFEST。诊断原因会区分外部 ID 重复与内嵌素材冲突，并保留已验证的乐谱概要及原始归档字节。

`ostf::preflightOstfpExternalAssets(archive, supplied, maxManifestBytes, maxMemberBytes, maxSuppliedBytes)` 返回 C++ 预览中的 `OstfpExternalAssetAssessment`。请传入 ZIP 检查结果和由宿主选择的字节快照。评估会验证本地成员标识，按 Manifest 顺序报告外部素材诊断，再按输入顺序报告未声明的 ID。宿主可在提供外部素材播放前使用此结果。此预览检查素材的标识。 [C++ 读取 API](../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp)

`validation::preflight_ostfp_external_assets(archive, supplied, max_manifest_bytes, max_member_bytes, max_supplied_bytes)` 在 Rust 预览中返回 `Result<OstfpExternalAssetAssessment, ByteError>` 。宿主传入 ZIP 检查结果以及素材 ID 与字节切片的配对。评估沿用相同的诊断顺序，并在解析素材绑定前检查归档和提供素材的 SHA-256。 [Rust 读取 API](../../../../sdk/rust/src/manifest.rs)

`ostf_package_c_abi_version()` 用于识别可选 C 包库的 ABI 版本。 `ostf_package_preflight_external_assets_v1` 接收有上限的归档、调用方授权的素材字节区间以及宿主限制，并将 UTF-8 报告写入调用方的缓冲区。缓冲区不足时返回所需的字节数并保留原有字节。OK 表示报告已可用。宿主在提供播放前检查报告中的诊断。 [C 头文件](../../../../sdk/cpp/include/ostf/package_c.h)

Package C ABI 1 的可选函数 `ostf_package_check_archive_sha256_v1` 在宿主打开所选素材前，用前次报告的小写 SHA-256 核对原始字节。它返回 `OSTF_PACKAGE_C_OK` 表示完全匹配，或返回 `OSTF_PACKAGE_C_STALE_ARTIFACT` 表示字节不同，无需解析 ZIP 成员。匹配后宿主将同一份不可变字节传给打开预检。 [C 头文件](../../../../sdk/cpp/include/ostf/package_c.h)

<a id="recheck-a-reviewed-archive-in-package-c"></a>
#### 在 Package C 中重新检查已评估存档

如果已通过哈希校验的乐谱头部不兼容，Package C 的打开函数会在实际乐谱成员内的 /version 或 /format 返回 SDK.UNSUPPORTED_FORMAT。此前通过 manifest.json 的 /score/version 和 SDK.INVALID_MANIFEST 识别嵌入乐谱版本不一致的客户端，应支持新的诊断位置和代码。清单中声明的版本发生冲突时，仍报告清单内的位置。

可选函数 ostf_package_preflight_reviewed_opening_v1 在一次 Package C ABI 1 调用中完成存档 SHA-256 核对和打开评估。请传入已审核的 64 字节小写摘要。匹配时返回原有的打开报告。不匹配时在 /originalIdentity/sha256 报告 SDK.STALE_ARTIFACT 并保持可保留原始字节。不匹配时跳过 ZIP 解析和素材内容检查。

[C 头文件](../../../../sdk/cpp/include/ostf/package_c.h) · [验收示例](../../../../examples/sdk/test_package_c_reviewed_opening.py)

<a id="package-c-detailed-report"></a>

▁马厩 `ostf_package_preflight_opening_v1` 和 `ostf_package_preflight_reviewed_opening_v1` 报告共享软件包 C ABI 1 缓冲和出错合同。 ▁对于每项行动,请使用其 `status` 和 `reason` 以决定接下来的宿主必须核实什么。 [稳定报告字段](../../../../sdk/SCOPE.json) · [独立重播](../../../../examples/sdk/test_package_c_reviewed_opening.py) 其版本的JSON报告增加了已申报的OSTFP和分数版本,以及每次操作的状态和理由. `preserve: ready` 表示调用方可以逐字节保留原始归档。 `readScore: ready` 覆盖设定的分数概览。 完整版的读取,编辑,保留-音频预览,下线渲染和实时执行都需要自己的检查. ▁不支持的版本配对和封锁资产发现可以阻止这些操作。 来电者只提供授权字节并保存原始档案进行再试. ▁当缺少可选外部资产时,开盘报告包括: `unresolved-external-asset` ，并给出 Manifest 路径及 JSON Pointer。该警告仍允许读取限定范围内的乐谱概览。即使素材为可选项，提供的字节与声明的 SHA-256 不符也会阻止打开。

软件包 C ABI 1▁可包含 `retainedAudioCandidates` 在其开幕报告中,当受限阅读器能够在经过核实的生产会话和可移植性中确定所有替代品时 DSP 文档. 条目识别替代设备、 设备、 图表、 绑定音频资产和保存区域 IDs. 已保存区域 IDs 包括当Take Group成员和哑旗同意时,保存的已激活Comp的已实现产出. ▁未解决的成员或未知的描述文件会离开这个领域. 压缩段段时间和访问覆盖要求 edition-level 检查. 一份候选人报告 `assetStatus: bound` 和 `relationship: unassessed`. ▁确认保留渲染的输入对象,并在使用之前解码音频. 遗漏的清单意味着C没有建立完整的清单。 操作状态管理下一次主机检查 。

打开预检可以说明无法根据已保存选段组成员关系列出保留渲染候选项的原因。重复引用报告 conflicting-region，引用的片段缺失报告 missing-region，已保存的活动 Comp 缺失报告 missing-active-comp，通道无法承载该组选段时报告 invalid-take-group-channel。诊断包括已校验的 Production 成员、引用的 JSON Pointer，以及片段或选段组 ID。完整版本读取与渲染仍各自执行检查。

片段重复引用、片段所属通道不一致，或静音标志与已保存的选择冲突时，报告 conflicting-region。诊断指向相应引用或片段的 mute 字段。

保留渲染引用的片段缺少 mute 字段或其值不是布尔值时，C、Python 和 JavaScript 会在相同的 Production 成员和字段处返回 SDK.INVALID_MANIFEST，并报告相同的片段 ID。版本读取、编辑、试听和渲染会被阻止。经过校验的乐谱概览和原始归档仍可使用。

宿主可以用 JavaScript 的 expectedArchiveSha256 或 Python 的 expected_archive_sha256 传入审核 OSTFP 时记录的 SHA-256。SDK 在解析 ZIP 或读取提供的素材之前对捕获的原始归档进行哈希校验。如果归档已变化，报告会保留观察到的归档标识，并在 /originalIdentity/sha256 返回 SDK.STALE_ARTIFACT。宿主重新审核新归档前，打开操作保持阻止。

软件包 C 报告在读取分数准备就绪时都会得到总览。 ▁此字段包含已验证的分数成员路径,格式版本,歌曲标题,PPQ和字节身份. ▁当分数无法校验时, 字段就不存在 。

缺少外部素材或其哈希不匹配时，Package C 可以在阻止完整打开 OSTFP 的同时提供范围受限的乐曲概要。乐曲概要仍要求版本组合受支持、嵌入字节通过核验，并且乐曲检查成功。如果乐曲本身也未通过检查，报告会指出两个问题并保留原始归档。

其他本地成员校验失败时，C 打开预检仍可提供已核对的谱面概要。宿主只使用 SHA-256 和结构均已验证的谱面字节。谱面有误时会阻止读取概要；在 ZIP 成员错误修复前，完整读取、编辑、试听与渲染保持阻止。

归档及其成员的哈希值通过验证后，如果限定范围的读取器拒绝某份乐谱，报告会在其声明的成员路径处给出阻止操作的诊断。报告保留原始归档标识，使调用方可以保留原始字节，并在修复后重试。 如果某个声明的成员未通过 SHA-256 校验，打开报告会给出它在 ZIP 中的路径、不匹配诊断和原始归档标识。宿主打开修正后的归档之前，读取和执行仍处于阻止状态。

ZIP 结构通过验证后，若成员内容与声明的 SHA-256 不一致，manifestPointer 指向 manifest.json 中的哈希字段，memberPath 指向 ZIP 内的成员。文档或素材声明了 ID 时，targetId 返回该 ID。

嵌入素材的 sizeBytes 声明合法但与实际成员长度不符时，报告返回长度不匹配，并给出素材 ID、ZIP 内的路径以及清单中 sizeBytes 字段的位置。sizeBytes 和 SHA-256 都不匹配时，报告优先指出 sizeBytes。

不透明的附属文档或元数据被标为必需时，opaque-required-document 返回文档 ID、成员路径以及清单中的 required 字段。仍可检查乐曲并保留原始归档。编辑、试听已保存音频、离线渲染和实时运行如果需要进一步检查，将返回 required-companion-semantics-required。宿主须先确认操作所需的文档语义。

原生打开预检还会检查 Production Session 0.8.0 的配置标识及其通道列表是否为非空数组。制作文档检查失败时会阻止项目级操作，已经单独验证的乐谱概览仍可读取。配套文档的完整校验由版本读取器执行。

如果 Production Session 0.8.0 引用了过时的乐谱版本或哈希，预览会定位制作文档及具体的乐谱引用字段。它保留原始字节，并允许单独读取已验证的乐谱概览。

对于 OSTFP 2.0.0 中的 Portable DSP 1.1.0，原生打开预检会将文档中记录的 Production SHA-256 引用与已验证的 Production 成员比较。不匹配时会指出 DSP 文档、其 ID 及引用字段。完整的图和执行验证另行进行。

原生打开预览也会核对 Musical Expression 1.1.0 中声明的 Production SHA-256。过期引用会阻止完整打开，并标明 Expression 文档的路径、ID 及引用字段。仍可查看乐曲概要并保留原始归档。

原生打开预览会将 Portable DSP 和 Musical Expression 的乐曲引用与已核验的乐曲版本及 SHA-256 进行比对。不匹配时会报告附属文档 ID、成员路径和具体引用字段，同时保留原始归档，仍可单独查看乐曲概要。

如果附属文档声明了乐曲文档 ID 或修订 ID，打开报告会将其与归档中的乐曲进行比对。发生不匹配时会报告附属文档 ID、成员路径和具体的乐曲标识字段。仍可单独查看原生乐曲概要并保留原始归档。

`inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)` / `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)` 接受已由主持人在授权后获得的比特。它返回包身份、资产身份、捕获的比特和其身份。SHA-256 必须匹配或呼叫升高 `SDK.STALE_ARTIFACT`是的一个零 `declaredSha256` 这意味着马尼菲特没有提供任何消化来检查。包装内容、链接和未解决的 ID 保留其保存值。

<a id="archive-baseline-generation-during-migration"></a>
## 移民期间的基因基因

传入 `{ archiveGenerationPath: "generation.json" }` 到 `planNativeOstfpMigration` 和 `migrateOstfpToNativeDraft`或过渡 `archive_generation_path="generation.json"` 与其Python等级相同路径必须在检查的宣言中选择一份世代文件。草案项目将ZIP作为历史的准确基线保持,并将所选择的声明、其承诺和仅归档文件的资产从活跃包中删除。共享的活跃资产保留。使用现有历史恢复 API 重新打开原始基线项目。

<a id="author-a-request-from-an-archived-generation-candidate"></a>
### 作者 由存档的世代候选人提出请求

恢复从移民历史的原始包。迁移所选择的连接截图,以创建新鲜的背景,然后写下对该截图的请求。例如,在恢复的包中输出历史候选人:

```ts
const restored = await restoreDraftMigrationSource(archive, archiveLimits, baselineLimits);
const source = restored.output.copyBytes();
const fresh = await authorMigratedGenerationContext(source, baselineLimits, snapshotLimits, {
  sourceContextId: historicalOutputContextId,
  contextId: "fresh-output",
  maxDocumentBytes: 4096,
});
const issued = await authorMigratedGenerationRequest(
  source, baselineLimits, fresh.migration.output.copyBytes(), snapshotLimits,
  fresh.context.copyBytes(), 4096,
  { candidateId: historicalCandidateId, contextRole: "output", snapshotLimits },
  { id: "fresh-request", trackId, startTick, durationTicks, instruction },
);
```

提供一个轨道和范围从新迁移的Snapshot。SDK 返回新请求及其明确的历史线性。固定示例 12 检查验证了新的背景身份,并在 TypeScript 中重复使用历史请求 ID 被拒绝的检查。

抽出固定基线并构建 TypeScript SDK 后,运行 [全日制历史候选人例子](../../../../examples/sdk/generation_from_history.mjs) 与 `node examples/sdk/generation_from_history.mjs`是的它检查恢复的档案和请求强制性,向候选人编写API提交一个定义式一笔编辑,并打印了文档身份和存档的表达报告路径。候选人仍然可供主持人明确的接受决定。

可选的论点选择安装的 SDK 输入点。离线分销检查器使用这个论点来运行相同的例子,反对新安装的npm档案,并存储其输出。 `verification.json`.

Direct Clip 速度表示,更改值拒绝当前文档编写的核心扩展 `SDK.UNSUPPORTED_FORMAT`是的错误指向扩展名称空间。同样的检查适用于包作家向直接剪辑作家分配时。对于当前的对象扩展,每一个参考单独解决到未受影响的笔记、剪辑或跟踪时都会支持写作。更改的笔记和它们包含的剪辑和跟踪引发相同的审查诊断,如未解决或未支持的参考。有限的核心 5.4 笔记分裂编辑器使用相同的检查,每个源笔记分裂,包括笔记,其 ID 被重新使用的第一个碎片。

<a id="extract-baseline-companions-for-migration-review"></a>
## 提取基线伴侣移民评论

用途 `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)` 或 `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` 通过基线迁移预标,包括未支持的补充剂,要求不透明的文件,以及标记为生产或伴侣评论的准确会员。 `vocal-references-unverified`是的结果包括原始的 ZIP 和其身份,每个阻塞器和成员的准确比特和身份,以及提取的会员总长度。抽取限制是独立于ZIP检查限制。超越的限制上升 `SDK.RESOURCE_LIMIT`是的证据重复的决定仍然通过现有证据API可用。移民规划者和作者接受archiveOptionalSupplementPath(TypeScript)或archive_optional_supplement_path(Python)以明确保留一个可选补充在准确的来源ZIP历史。所需的补充剂是不可用的。
候选人OSTFP的公开读者 `inspectNativeOstfpCandidate` / `inspect_native_ostfp_candidate`是的。Core 6.0.0、Manifest 2.0.0 和候选版的Production、Expression、DSP 相匹配的随机补充,并将 ZIP、资产、历史与现有上限相匹配。输入 ZIP 和会员的原始工作可以从测试结果中查看。
候选人转换 `migrateDraftOstfpToCandidate` / `migrate_draft_ostfp_to_candidate`是的。相应的草案OSTFP和ZIP接收,并返回原件、候选人输出力、两者识别器和候选人阅读器的测试结果。答案范围是生产、表达、DSP和随意补充的重新连接。保存Render `reissueAudioRenders: true` / `reissue_audio_renders=True` 因此,将旧 ZIP 保存到历史上,作为存储输出重新发行。
保存Render的重新发行。 `verifyCandidateAudioRenderMigration` / `verify_candidate_audio_render_migration` 向候选人交付ZIP,外部上限,草案历史ID,内部上限。重新转换所选择的草案,并与候选人ZIP的整体SHA-256相匹配。包含重新包装和后编辑的输出,完全不一致。
候选人OSTFP的Reader和转移API `OSTF-Prepared-Distributed-Session` 处理 0.1.0 的已准备的滑雪。在转移时,将计划、Visit、Score的文档ID和修改ID合并并到候选人Score的比特识别器中更新。
候选人OSTFP的转移API提供了Generation和Reproducibility的嵌入证据 `OSTF-Package-Evidence` 以 0.1.0 重新签发。将原始草案 ZIP 保存在历史记录中，并将新证据绑定到已移除证据描述符的候选 Manifest。可复现性声明 `unknown` 要做。
单一候选人Core的副主题 `setCandidateCoreSubtitle(source, expectedIdentity, subtitle, maxByteLength)` / `set_candidate_core_subtitle(source, expected_identity, subtitle, max_byte_length)` 可以添加或更换。`null` /`None` 指定已有的副标题的删除。处理前输入的SHA-256与长度相匹配。

单一候选人Core的标题编辑 `replaceCandidateCoreTitle(source, expectedIdentity, title, maxByteLength)` / `replace_candidate_core_title(source, expected_identity, title, max_byte_length)`是的。明確檢查候選人Core的版本,如果與以前的SHA-256相匹配的長度 `/song/title` 只换了值。在同一名称中,返回旧工作,另一个重定向 `SDK.STALE_ARTIFACT` 我拒绝了。

候选人OSTFP的Score标题更改 `replaceCandidateScoreTitle(source, limits, title)` / `replace_candidate_score_title(source, limits, title)` 使用。返回原始、重新保存的候选人ZIP、重新绑定的会员护照。更新SHA-256的分数和依赖文件,并保持资产历史的完整工作。此编辑对候选人,包括嵌入式证据、准备会议和保存Render,不符合。
候选人OSTFP的旧ZIP恢复 `restoreCandidateMigrationSource(source, limits, historyLimits)` / `restore_candidate_migration_source(source, limits, history_limits)`是的。在独立的ZIP上限检查已宣布的转换元,并返回原来的ZIP的完整字符、识别器和历史ID。

单一候选人Core 5.4 投影 `projectCandidateCoreToBaseline(source, maxByteLength)` / `project_candidate_core_to_baseline(source, max_byte_length)`是的。固定 5.4 的回应范围,如果通过草案可以重新转换为候选人,以便完全重复原件,则将返回 5.4 的输出和原件识别。CLI 是 `ostf-convert project-candidate-core CANDIDATE.ostf OUTPUT`。
候选人OSTFP的副主题 `setCandidateScoreSubtitle(source, limits, subtitle)` / `set_candidate_score_subtitle(source, limits, subtitle)` 添加或更换。`null` /`None` 指定取消。曲名编辑相同依赖文件的重束和资产·历史保留条件适用。

修改曲名或副标题时，清单中编辑范围以外的 JSON 保留原始写法。例如，更新 SHA-256 时会原样保留元数据中的十进制数值。

指定保存的同一曲名/副标题后,检查后返回原始ZIP。`rebound` 把它空了。缺少副标题的单一OSTF 或候选人OSTFP 指定删除 `SDK.UNSUPPORTED_FORMAT` 返回。

单一OSTF 候选人OSTFP 既有现有有效的文档依赖的核心扩展,则要改变曲名、副标题的值。 `SDK.UNSUPPORTED_FORMAT` 我拒绝了。

已嵌入证据、已准备的分布式会议、保存音频模型登机的候选人更改副标题,`SDK.UNSUPPORTED_FORMAT` 返回。在这种情况下,转换器不会创建存储站,并保持输入和现有连接。

候选人OSTFP的全部 5.4 投票 `projectCandidateOstfpToBaseline(source, limits)` / `project_candidate_ostfp_to_baseline(source, limits)`是的。将与现有Score相匹配的Production、Expression、DSP转换为固定 5.4 版本,并将资产保持在完整的比特中。如果有对得分的资产参考,则应解决候选人OSTFP中的本地关联,并且Score 宣布的 SHA-256 也应遵守。从输出中丢失的历史ID和包含历史的候选人原件返回。嵌入的证据 `maxArchivedEvidenceBytes` / `max_archived_evidence_bytes` 如果指定,在上限内与 5.4 输出不同,将返回原始工作和识别信息。准备好会议。 `preparedSession` / `prepared_session` 如果指定参与者名单和文档上限,将投影为0.7。保存的Render 将从共享的草案历史中投影,如果候选人能够完全重复 ZIP。5.4 侧 Render ID 和 Score Pin 更新,保存音频保持在完整的字符串。

计划 OSTFP 转移到 6.0 候选人解决了核心资源通过检查包的明确 Manifest 联系在验证得分时。Standalone Core 迁移仍需要一个自我包含的分数来实现此转换。


<a id="保存済みaudio-compの選択"></a>
### 已保存的Audio Comp的选择

为OSTFP提名 `writeCandidateAudioCompSelection(source, expected, limits, groupId, compId)` 和 `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id)` 更新了档案。 `ByteSequence` 然后返回。对象、版、依赖关系的限制 [保存规则](../spec/6.0/PACKAGE_READER_BOUNDARIES.md#候補ostfpの保存済みaudio-compを選択する) 参见。

例如,保持已确认的候选人OSTFP `project` 从,团体 `group` 取消你的选择。直到保存结果之前,原始文件不会被更改。

```ts
const updated = await writeCandidateAudioCompSelection(
  project.original.copyBytes(), await project.original.identify(), limits, "group", null,
);
```

保存之前 `inspectCandidateAudioCompSelection(source, limits, groupId, compId)` 又是
`inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)` 打电话,您可以获得原来的ZIP ID、生产路径、当前的Comp ID、受影响的Render参考。每個引用都包含 Render ID、Region ID 和 JSON Pointer。写作必须是空的Render参考列表,而Manifest和附件的个人评论的旗帜是虚假的。已收到的 ZIP ID 已写入 `expected` 可以交给。

如果您将受影响的保存Render 取消使用,则在 TypeScript 中将第 6 条引用 `{ renderIds: ["saved-render"], historyId: "comp-review" }`在Python `retire_render_ids=("saved-render",), retirement_history_id="comp-review"` 要指定。对象应一次指定在测试中报告的所有Render ID。保持原始 ZIP 和音频资产。出力限制[退休程序](../spec/6.0/PACKAGE_READER_BOUNDARIES.md#影響を受ける保存renderの明示的な退役)参见。

固定OSTFP 1.4.0/Core 5.4.0 `writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)` 又是 `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)` 使用它。返回值是同一版本的OSTFP。 `ByteSequence`是的。如果包含音频模型,则将 I/O 与固定版本 Validator 相匹配。保存 Render 影响的更改和 Render 退出不属于此 API 的适用范围。

要在固定版本保存之前进行检查,`inspectOstfpAudioCompSelection(source, limits, groupId, compId)` 又是 `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)` 使用它。返回的Render参考和旧ZIP识别符符合固定版本的书面判断。就像候选版本一样,这项测试不会改变保存的包装。

<a id="identify-a-recording-chosen-by-the-user"></a>
## 核对用户选定的录音

`auto info = ostf::inspectSuppliedCoreResource(score, resourceId, supplied);`

`let info = inspect_supplied_core_resource(&score, resource_id, &supplied)?;`

分别按各自的字节上限创建两个 ByteSequence 快照，再传入准确的资源 ID。调用方保留快照。结果给出歌曲和选定文件各自的字节数及 SHA-256（各 32 字节），以及声明中的 ID、类型、URI 原文和可选摘要。ID 缺失返回 SDK.UNRESOLVED_RESOURCE，声明格式错误或 ID 重复返回 SDK.INVALID_STRUCTURE，摘要不符返回 SDK.STALE_ARTIFACT。

C++ 以两个 ArtifactIdentity 值返回各自的字节数及小写十六进制摘要。声明中缺少的摘要表示为 std::nullopt。调用前应按各自的上限读取两个输入。

[C++](cpp/README.md) · [check_recording.cpp](../../../../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](../../../../sdk/rust/examples/check_recording.rs)

<a id="replace-saved-vst3-or-clap-state"></a>

<a id="replace-saved-plug-in-state"></a>
## 替换已保存的插件状态

TypeScript,JavaScribt和Python的Stable OSTFP状态存储合同. ▁主机可以设置一个预设编辑的字节,重新打开候选人并保留Undo的上一个归档. 原生的状态应用和回放都有自己的检查. [SDK 范围](../../../../sdk/SCOPE.json)

`replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)` 返回 `Promise<ByteSequence>`；Python 的 `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)` 返回 `ByteSequence`。传入基准 ZIP 的精确标识、已保存的通道和设备 ID、`vst3`、`clap` 或 `au` 格式、精确的插件 ID，以及宿主采集的非空原生状态字节。

写入器暂存只有一个 Production 配套文档的 OSTFP 2.0.0。设备必须具有独占的本地 `pluginState` 绑定，并声明摘要和长度。写入器更新状态成员、两处摘要和长度声明及 Manifest 的 Production 摘要，再重新打开结果。其他成员字节和绑定描述保留。状态相同则返回原始 ZIP 字节。

原始 ZIP 已更改时返回 `SDK.STALE_ARTIFACT`. 不同的插件 ID 或空状态输出 `SDK.INVALID_ARGUMENT`. 缺少设备或状态绑定值 `SDK.UNRESOLVED_RESOURCE`. 共有状态、其他附属关系、历史、外部资产或不透明的生产附属关系需要分别审查并产生收益 `SDK.UNSUPPORTED_FORMAT`. ▁主机授权写入,抓取本土状态,并拥有承诺和撤销. [存档重放和本地参考示例](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

已有 AAX 设备仍可作为已保存的 Production 数据读取。编辑同一包中的其他受支持设备时，AAX 设备的格式声明和已绑定状态字节会得到保留。通过此 API 替换 AAX 状态会返回 SDK.INVALID_ARGUMENT。 [保留验证](../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

<a id="assess-native-restore"></a>

<a id="assess-native-restoration-before-applying-state"></a>
## ▁在应用状态前评估本地恢复

稳定插件 API `assessOstfpNativeRestore(project, request)` 和 `assess_ostfp_native_restore(project, request)` ▁让 DAW 显示保存的乐器为何无法恢复或主机需要检查什么 。 ▁通过一个已检查的OSTFP和一项请求 `expectedArchiveSha256`, `channelId`, `deviceId` 和观察者 `renderer`. 完成的无匹配扫描明确使用 `null` 或 Python 键 `None`.

- `blocked` 报告失败的归档、设备、渲染器或状态检查,其中理由和发现包含 `code`, `pointer`, `targetId` 和 `cause`.
- `requires-check` ▁请主机应用和验证本地状态,或者在声明的版本不同或缺失时先审查渲染器版本. ▁结果包含存档身份和任何经过核实的渲染器并保存了状态身份.
- 请求格式不正确 `SDK.INVALID_ARGUMENT`. ▁在返回已保存状态元数据之前拒绝保存▁stale 存档 。

▁主机通过应用状态并检查回放或回放来提供渲染器观察并验证还原. [兼容范围](../../../../sdk/SCOPE.json) · [独立重播](../../../../examples/sdk/check-native-restore-preflight.py)

<a id="read-saved-sidechain-controls"></a>
## 读取保存的侧链控制值

用途 `project.inspectProductionSidechain(connectionId)` ，Python 中使用 `project.inspect_production_sidechain(connection_id)` 来获取 `OstfpProductionSidechain`。不可变结果提供来源声道及其保存的声道数、增益、声像和静音状态，目标声道、设备和端口，以及连接增益、取样点、静音跟随和启用状态。

要填充设备的侧链面板，请调用 `project.inspectProductionSidechains(deviceId)` ，Python 中使用 `project.inspect_production_sidechains(device_id)`。不可变列表按 Production 文档中的顺序返回，包含已禁用的连接。已知设备没有保存的连接时返回空列表或空元组。ID 无效时会返回 `SDK.INVALID_ARGUMENT`。设备未知或无法解析 Production 路由时会返回 `SDK.UNRESOLVED_RESOURCE`。每条连接均按单条连接读取接口的相同规则进行检查。

准备推子后的检测信号时，使用保存的源增益和声像。读取 TypeScript 字段 `sourcePan` 或 Python 字段 `source_pan`。保存的声像范围为 −1 至 +1。来源未声明声像时，TypeScript 省略该字段，Python 返回 `None`。两个取样点均在来源设备链之后。仅推子后取样按宿主的声像规则应用声道增益和声像。播放自动化与实际使用的原生端口由宿主单独核对。ID 无效时返回 `SDK.INVALID_ARGUMENT`。路由无法解析或包含环路时返回 `SDK.UNRESOLVED_RESOURCE`。保存的控制值无效时，读取返回 `SDK.INVALID_STRUCTURE` 。 [参考宿主测试](../../../../tools/check_production_wave_binding.py)

<a id="read-a-saved-native-audio-region-placement"></a>
## 读取保存的原生 Audio Region 位置

调用 `project.inspectNativeAudioRegionPlacement(regionId, maxChecks)` ，Python 中使用 `project.inspect_native_audio_region_placement(region_id, max_checks)` 来获取 `OstfpNativeAudioRegionPlacement`。返回所属通道和 Production 文档、绑定的音频素材、声明的采样率以及源帧偏移和数量。精确的起点和不含在区间内的终点按该采样率使用源 Score 时钟。每个端点包含其源 Tick、精确分子和分母字符串，以及按最接近偶数规则舍入的采样索引。

例如，在 128 BPM、960 PPQ 的 Score 中，检测区域从 Tick 33 开始。在 48 kHz 下，精确起点为 12375/16 帧。宿主可用该分数确定插值位置，并用文档路径和源素材 ID 解析音频字节。查询会读取原生模式区域的保存位置，也包含静音区域。实际选择、静音和淡入淡出由宿主应用。

预算涵盖区域查找和速度积分。参数无效时返回 `SDK.INVALID_ARGUMENT`；找不到区域或绑定的音频素材时返回 `SDK.UNRESOLVED_RESOURCE`；使用适配时长播放的区域会返回 `SDK.UNSUPPORTED_FORMAT`。时间、采样率元数据或裁剪范围无效时返回 `SDK.INVALID_STRUCTURE`。达到工作量或精度上限时返回 `SDK.RESOURCE_LIMIT`.

用途 `project.inspectNativeAudioRegionPlacements(regionIds, maxChecks)` ，Python 中使用 `project.inspect_native_audio_region_placements(region_ids, max_checks)` 可用于安排多个原生区域。不可变的结果按请求顺序返回，包括重复 ID。SDK 只遍历一次查找区域，在统一检查预算内，按采样率对每个不同的端点积分一次。空输入返回空结果。如果有区域无法解析或不受支持，则整个请求失败。

用途 `project.inspectNativeAudioRegionFrames(regionId, sourceTicks, maxChecks)` 或 `project.inspect_native_audio_region_frames(region_id, source_ticks, max_checks)` 可查询已绑定的原生裁剪中的精确帧。输入可以是整数 Tick、分数组合或 Plan 输出帧查询返回的精确分数。结果按输入顺序返回并保留重复项。时钟从区域保存的裁剪起始帧开始，以素材自身的采样率对乐曲速度图积分。在半开区域范围外、裁剪终点处或之后返回 `null` （JavaScript）或 `None` （Python）。播放选区、淡入淡出、增益和重采样仍由宿主应用。

在参考示例中，48 kHz 的 Plan 输出帧 79 对应 44.1 kHz 原生裁剪的素材帧 143483/2560。输出帧 31 已超出裁剪。重复 Visit 从原来的 Source Tick 重新读取。两个 API 将分数的分子和分母各限制为 4096 位，并以调用方指定的检查上限处理区域查找、查询和速度积分。

从指定位置播放或渲染一个区块时，将其绝对输出帧编号传给 Plan 查询，再将返回的 Source Tick 用于原生裁剪查询。PCM16 参考实现对分数位置读取前一个素材采样，空位置则写入静音。乱序请求的区块与连续读取的对应区间具有相同的采样。 [可运行的 PCM 对照](../../../../tools/check_production_wave_binding.py)

<a id="read-the-source-frame-of-a-fit-audio-region"></a>
## 读取 fit 音频区段的素材帧

用途 `project.inspectFitAudioRegionFrame(regionId, sourceTick, maxChecks)` 或 `project.inspect_fit_audio_region_frame(region_id, source_tick, max_checks)` 来定位已保存 fit 区段的波形游标或重采样器。请传入不含结束点的区段范围内的整数源节拍。如果从素材第 5 帧开始裁剪 62 帧并分配到 3 个 Tick，区段开始后 1 Tick 对应 77/3 帧。

不可变的 `OstfpFitAudioRegionFrame` 返回区段和通道 ID、Production 文档路径、已绑定素材 ID、查询的源节拍以及作为十进制字符串的最简分子和分母。已保存的 `pitchPolicy` 为 `followRate` 或 `preserve`。采样与音高处理由宿主决定。查询原样保留包的字节。

```ts
const phase = project.inspectFitAudioRegionFrame("take-region", 2, 64);
console.log(phase.sourceFrame.numerator, phase.sourceFrame.denominator);
```

```python
phase = project.inspect_fit_audio_region_frame("take-region", 2, 64)
print(phase.source_frame.numerator, phase.source_frame.denominator)
```

检查上限限制区段查找。参数无效或源节拍超出范围时返回 `SDK.INVALID_ARGUMENT`。区段不存在或素材未绑定时返回 `SDK.UNRESOLVED_RESOURCE`。native 区段返回 `SDK.UNSUPPORTED_FORMAT`。时间或音高策略无效、裁剪超出素材时返回 `SDK.INVALID_MANIFEST`。用尽查找预算时返回 `SDK.RESOURCE_LIMIT`. [可运行的参考测试](../../../../tools/check_production_wave_binding.py)

<a id="map-several-fit-playback-positions-in-one-lookup"></a>
### 一次查找映射多个 fit 播放位置

调用 `project.inspectFitAudioRegionFrames(regionId, sourceTicks, maxChecks)` 或 `project.inspect_fit_audio_region_frames(region_id, source_ticks, max_checks)`。每个 Source Tick 可以是非负安全整数、一对安全整数，或 Plan 输出帧查询返回的精确分数。对同一裁剪示例查询 3/2、2 和 3/2 时，依次返回源帧 46/3、77/3 和 46/3。

传入 `point.sourceTick` （JavaScript）或 `point.source_tick` （Python）直接传入 fit 区域批量查询。精确分数用规范 ASCII 十进制字符串表示非负分子和正分母，每个值最多 4096 位。无效输入返回 `SDK.INVALID_ARGUMENT`。约分后的源帧分数超出该精度时返回 `SDK.RESOURCE_LIMIT`.

```ts
const frames = project.inspectFitAudioRegionFrames("take-region", [[3, 2], 2, [3, 2]], 64);
```

```python
frames = project.inspect_fit_audio_region_frames("take-region", [(3, 2), 2, (3, 2)], 64)
```

不可变的结果为每个位置返回最简分数的分子和分母字符串。共享预算包含查找过的区段数和请求的位置数。空请求返回空结果。分数对无效或任何位置超出区段范围都会使整个请求失败。如果还需要已保存的音高策略和素材标识，请使用单位置查询。

<a id="map-plan-output-frames-to-source-positions"></a>
## 将 Plan 输出帧映射到源位置

用途 `project.inspectPlanSourceTicks(planId, outputFrames, sampleRateHz, maxChecks)` 或 `project.inspect_plan_source_ticks(plan_id, output_frames, sample_rate_hz, max_checks)`。传入从有序有限 Performance Plan 开始、从零计数的安全整数帧编号。SDK 按 Visit 序号与源区段顺序处理，并按所选采样率对已保存的速度映射积分。恰好落在边界的位置属于下一区段。Plan 结束点不计入。

每个不可变的 `OstfpPlanSourceTick` 返回输出帧、Visit ID、从零开始的区段索引以及原始源节拍的最简分子与分母字符串。结果保留请求顺序和重复项。Visit 时长在区段间累加且不取整。宿主可用这些分数映射 fit 区段或计算自动化。

```ts
const positions = project.inspectPlanSourceTicks("fade-plan", [24, 55], 48_000, 128);
```

```python
positions = project.inspect_plan_source_ticks("fade-plan", [24, 55], 48_000, 128)
```

在参考测试中，两个输出帧分别对应首次 Visit 的 1009/500 和重复 Visit 的 1/75 源节拍。参数无效或帧超出范围时返回 `SDK.INVALID_ARGUMENT`。有限 Plan 或速度映射不存在或无效时返回 `SDK.INVALID_STRUCTURE`。超出工作量或精度上限时返回 `SDK.RESOURCE_LIMIT`。空帧列表返回空结果。 [可运行的参考测试](../../../../tools/check_production_wave_binding.py)

时间查询可用于仅包含乐谱的 OSTFP。它读取 Score 中保存的精确十进制 BPM 值。即使 JSON 数组以不同顺序保存，播放仍按 Visit 序号进行。

<a id="check-a-saved-sidechain-against-a-live-native-input"></a>
## 将已保存侧链与实际原生输入进行核对

调用 `project.inspectNativeSidechainBinding(connectionId, port)` ，Python 中使用 `project.inspect_native_sidechain_binding(connection_id, port)`。请传入 `OstfpNativeSidechainPort` ，其内容来自已加载设备上观察到的一条侧链输入。提供项目设备 ID、原生格式、插件 ID、端口 ID 和正整数声道数。宿主提供与所观察端口对应的保存标识，并在设备或总线配置改变后重新检查。请使用精确标识进行比较。

结果为 `matched`, `disabled`, `device-mismatch`, `port-mismatch` 或 `width-mismatch`。依次检查保存的原生渲染器和插件标识、端口 ID 与源声道数，以及保存的启用标志。输入无效时返回 `SDK.INVALID_ARGUMENT`。未找到发往该设备的连接、Production 路由不可用或存在环路时返回 `SDK.UNRESOLVED_RESOURCE`。SDK 比较传入的元数据。端口发现、激活、音频转换和处理由宿主负责。

参考测试使用实际的 CLAP、VST3 和 AUv3 输入。各格式的端口映射均由宿主适配器提供。 [CLAP 回放](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor) · [VST3 回放](../examples/sdk/tools-editing/README.md#check-a-live-vst3-auxiliary-input) · [AUv3 回放](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

<a id="edit-a-saved-sidechain-connection-gain"></a>
## 编辑已保存的侧链连接增益

`replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)` 返回 `Promise<ByteSequence>`。在 Python 中， `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)` 返回 `ByteSequence`。请传入原始 ZIP 的确切标识、已保存的 `sidechainConnections[].id` 和 `targetDeviceId`，以及 −120 至 +24 dB（含上下限）的有限增益值。

例如，将压缩器检测输入的增益降低约 6.02 dB，信号振幅就会减半。此函数暂存 `gainDb` 和 Manifest 中的 Production 摘要，再重新打开候选压缩包。连接的启用状态、取样位置和设备状态均保留，其他成员的字节也保持原样。如果增益等于已保存的值，则返回原始 ZIP。保存和撤销由宿主管理。 [参考回放](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor)

原始 ZIP 已更改时返回 `SDK.STALE_ARTIFACT`。增益无效或目标设备不匹配时返回 `SDK.INVALID_ARGUMENT`。连接不存在或不唯一、路由无法解析或存在环路时返回 `SDK.UNRESOLVED_RESOURCE`。此函数支持仅包含一个 Production 附属文档的 OSTFP 2.0.0。存在其他附属文档、历史记录、外部素材、Audio Model 或不透明的宿主扩展时返回 `SDK.UNSUPPORTED_FORMAT`.

所选连接保存的增益无效时返回 `SDK.INVALID_STRUCTURE`.

<a id="bind-the-original-production-wav"></a>
## 绑定原始 Production WAV

TypeScript 与 JavaScript 使用 `bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav)` ，返回 `Promise<ByteSequence>`。Python 使用 `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav)` ，返回 `ByteSequence`。传入已审查的 ZIP 标识、保存的 Production 资源 ID、新的 Manifest 素材 ID 和成员路径，以及原始 PCM WAVE 字节。

写入器核对保存的 SHA-256、长度、采样率、帧数和通道数。将 WAV 及其 Manifest 绑定加入含 Production 以及可选 Musical Expression 和 Portable DSP 的 OSTFP 2.0.0。现有成员和绑定保留原始字节。预览、条件保存和撤销由宿主管理。

对于 OSTF Package Evidence 附属文档，在最后传入可选的 `ProductionWaveEvidenceReview` 对象（TypeScript）或使用 Python 关键字参数 `review=ProductionWaveEvidenceReview(...)`。提供新的历史 ID 和路径、每种证据角色的新 ID 以及每份证据文档的字节上限。候选将编辑前的档案原样存入历史，只重新签发包级证据声明。可复现性断言为未知。已有生成结果和实测复现声明不在本操作范围内。未提供审查信息时拒绝活动证据。

参考示例将绑定后的 OSTFP 和编辑前的快照写入不同路径。使用审核文件，其中的 `historyId` 是 `before-bind`，构建 TypeScript SDK 后在仓库根目录运行以下命令。请提供与包中 Production 素材元数据相符的 WAV。

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs original.ostfp bound.ostfp take pkg-take recordings/recovered.wav take.wav review.json
node examples/sdk/tools-editing/bind-production-wave.mjs --restore-history bound.ostfp restored.ostfp before-bind
```

两条命令均要求新的输出路径。恢复的文件包含原始 OSTFP 字节。在 DAW 中，应将恢复接入宿主现有的检查修订号的保存和撤销事务。

档案发生变化时返回 `SDK.STALE_ARTIFACT`。资源不存在或已绑定时返回 `SDK.UNRESOLVED_RESOURCE`。音频不匹配、包内素材 ID 重复或成员路径冲突时返回 `SDK.INVALID_ARGUMENT`。包路径和限制错误使用现有的 ZIP 诊断。 [参考示例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-a-native-audio-region-crop"></a>
## 准备原生音频区段裁剪

`stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review?)` 返回 `Promise<ByteSequence>`。在 Python 中， `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, *, review=None)` 返回 `ByteSequence`。使用用户已审核的 OSTFP 标识。起点从零计数且帧数为正，均以源 WAV 帧为单位。ZIP 限制适用于输入和候选包，位置检查上限适用于每次检查。

此操作适用于无设备的 Production 中已绑定的原生 PCM WAV。它会更新仅含资源声明且词汇、轨道或图列表为空的 Expression 和 Portable DSP 文档中的现有 Production 摘要。其他配套内容、音频分组、Audio Model、自动化和宿主扩展需要更广的编辑契约。时间线位置和 WAV 字节保持不变。裁剪未变化时返回源字节。若存在活动证据，使用与 WAV 绑定相同的审核契约。编辑前归档进入历史，新证据描述候选包。

裁剪、移动和 Visit Comp 编辑在更新 Production 的 SHA-256 时，会保留清单中无关元数据的原始十进制写法。

源标识过期时返回 `SDK.STALE_ARTIFACT`。无法解析区段或绑定时返回 `SDK.UNRESOLVED_RESOURCE`。裁剪无效或越界时返回 `SDK.INVALID_ARGUMENT`，存在不支持的依赖时返回 `SDK.UNSUPPORTED_FORMAT`，超过限制时返回 `SDK.RESOURCE_LIMIT`。宿主可重新打开候选包预览位置，核对当前修订后保存，并将撤销关联到已确认的修改。

两位编辑都将绑定的PCM WAV与被保存的制作音频布局相提并论,然后再返回一个候选,包括用于禁用. 相冲突帧计数或宣布的频道计数收益率 `SDK.INVALID_STRUCTURE` 并带有指向生产资产领域的指针。 具有不同样本率的WAV使用现有的不支持格式诊断. [编辑和重播合同](AUDIO_CLIP_EDITING.ja.md)

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --crop bound.ostfp cropped.ostfp room-region 3 3 crop-review.json
```

[参考示例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-a-native-audio-region-move"></a>
## 准备原生音频区段移动

`stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review?)` 返回 `Promise<ByteSequence>`。在 Python 中， `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, *, review=None)` 返回 `ByteSequence`。传入经审核的 OSTFP 标识和新的非负源 Tick。此操作保留区段时长、通道、源帧窗口和 WAV 字节，并沿用裁剪暂存的依赖项、审核与限制策略。

起点为负数、非整数或超出安全范围，或区段终点超出安全源 Tick 范围时，返回 `SDK.INVALID_ARGUMENT`。移动到当前起点时返回原始字节。重新打开候选包以预览新采样帧位置，随后由宿主核对已审核修订、确认保存并记录撤销。

普通音频区段可以重叠。保留已保存的淡变长度和源范围。无效淡变返回 `SDK.INVALID_STRUCTURE` 并附相关字段指针。音频分组超出此次编辑范围，候选包不会添加交叉淡变。

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --move bound.ostfp moved.ostfp room-region 240 move-review.json
```

[参考示例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-or-clear-an-audio-take-group-selection-for-one-visit"></a>
## 为指定 Visit 设置或清除 Audio Take Group 选择

`stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review?)` 和 `clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review?)` 返回 `Promise<ByteSequence>`。在 Python 中， `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, *, review=None)` 和 `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, *, review=None)` 返回 `ByteSequence`.

传入已审阅的 OSTFP 字节及其标识、Audio Take Group ID、有限 Performance Plan ID 和 Visit ID。组的 Source Tick 范围必须与 Visit 重合。传入同组的 Comp ID 即可选择其已生成的输出。显式静音在 JavaScript 中传入 `null` ，在 Python 中传入 `None` 。清除 API 删除对应的行，Visit 播放时采用该组已保存的选择。编辑一项 Visit 会保留其他 Visit 项、组的已保存选择、Score 和 WAV。再次指定相同的显式值，或清除不存在的设置，都会返回原始归档字节。

▁当被更改的覆盖选择一个可调取的相容性时,SDK确认它在所选访问中输出的切片已经解决了音频绑定. ▁这还包括清除一个显示所保存的Comp的覆盖 。 缺少绑定值 `SDK.UNRESOLVED_RESOURCE` 带有信件中的资产ID,以及Comp输出区域列表中的指针。 ▁在其他Comp媒体缺席的情况下,可以进行明确的静默选择. ▁在绑定正确的WAV后,用新的归档身份重试. [编辑和重播合同](TAKE_COMP_EDITING.ja.md)

这些写入器适用于包含一份 Production Session 并可附带 Portable DSP 和 Expression 文档的 OSTFP。Expression 可包含以 Source Tick 表示、采用内联基本维度且以整首曲目或现有 Core 轨道为目标的轨道。SDK 核对轨道范围并保留已编写的数据。Portable DSP 可含增益、硬削波饱和或固定核 FIR 效果或工具，仅有一个必需的主输入且无图参数。Production 可将受支持的图作为已启用的便携效果，绑定到具有唯一映射的 Audio Track 插槽。原生插件状态不受支持。SDK 保留已保存的设备顺序和旁路状态，并在无需执行图的情况下核对路由和已绑定的核依赖。现有的 Production 引用摘要和相应的 Manifest 摘要会更新。未引用 Production 的文档和已绑定资源保留原始字节。Expression 的解释、报告或 Production 目标、不支持的 DSP 路由或图类型、不支持的附属文档、Audio Model、其他自动化和宿主扩展会导致 `SDK.UNSUPPORTED_FORMAT`。已审阅文件的标识过期时返回 `SDK.STALE_ARTIFACT`。Comp 不存在、组与 Visit 范围不重合或 DSP 核依赖无法解析时返回 `SDK.UNRESOLVED_RESOURCE`。参数或已保存结构无效时返回 `SDK.INVALID_ARGUMENT` 或 `SDK.INVALID_STRUCTURE`。ZIP 限制适用于两个归档文件， `maxChecks` 限制每次验证或 Visit 查询的工作量。超过限制时返回 `SDK.RESOURCE_LIMIT`。候选文件可用于预览。应用负责核对修订后保存及撤销。

检测器信号源及支持路径上的音轨与总线均支持阶梯和线性增益及声像自动化。编辑器保留自动化轨道，并将每条轨道和控制点计入检查预算。各输出位置按原始 Source Tick 求值。首个控制点之前使用保存的通道值，保持值包含略过的 Source Tick 上的阶梯变化。参考宿主在各帧的分数 Source Tick 处对整数 Tick 之间的连续斜坡进行插值。上游通道控制在下一条总线求和之前应用，影响检测器总线的两种取样。检测器总线自身的增益和声像仅进入推子后取样。编辑器会拒绝其他自动化目标。

Visit 编辑器会保留受支持的检测器路径中总线的阶跃静音自动化。在每个 Source Tick，上游总线的有效静音控制其混音器输出路由。连接到检测端口的总线按有效静音控制普通输出，而检测信号仅在 `followMute` 为真时受静音控制。每次跳转和重复都按原始 Source Tick 计算静音。

例如，两条音轨输入上游总线，第三条音轨直接输入检测器总线时，上游总线静音会将前两条音轨移出检测混音。禁用 `followMute` 后，即使检测器总线本身静音，检测器仍收到第三条音轨的信号。 [可运行的参考测试](../../../../tools/check_production_wave_binding.py) 会在源位置跳转和 Visit 重复时验证这一结果。

受支持的阶跃静音也可作用于检测器路径中的源音轨。静音生效时，该音轨的普通输出与发送不再输入混音。如果音轨直接连接检测端口，检测信号遵循该连接的静音策略。清除或更改 Visit 选择时，编辑器会保留自动化轨道。

连续 Visit 内的静音点与区段入口一样，按 Source Tick 查找。参考宿主从所映射的源位置到达该点的第一帧起应用新的阶跃值。重复时重新使用原始源位置，即使重复起点位于两个输出采样时刻之间也是如此。

检测器源音轨上绑定音频素材的普通原生音频区段可以保留区段增益和静音自动化。应在不含结束点的区段范围内，于通道效果和混音控制之前应用这些控制，直接连接检测器时也一样。Visit 编辑会保留区段、自动化点和原始素材。Comp 输出和候选 Take 不允许区段自动化。

对于时变的区段增益与源音轨的 FIR 效果，应按每帧映射到的原始节拍位置计算增益，再送入效果。线性自动化以分贝插值，宿主随后转换为振幅比例。参考宿主对比了源位置跳转和重复时的检测器输入。

Visit 编辑还会保留已绑定素材、采用 fit 模式且音高策略为 followRate 的普通区段的自动化。宿主将区段的源节拍范围线性映射到所选素材帧范围，区段结束点不计入，并在同一源节拍位置应用增益。测试中的参考宿主对小数素材帧向下取整。采样与重采样方式由宿主决定。本编辑范围排除保留音高的 fit。

普通区段在检测器源音轨上重叠时，分别将每个区段的控制应用于自己的信号，再混合后送入共享的通道效果。静音单个区段会停止其新输入。通道效果仍可能输出过去输入所产生的信号，其他区段也继续提供信号。

仅含一个压缩器的图可通过显式的单位增益复制矩阵，将单声道侧链送入立体声检测端口。宽度相同的检测输入可以直接连接。没有混音或检测器输入路由的独立音轨可以供给任一种取样。每个启用的设备图可包含一个固定增益、硬削波或固定系数 FIR 节点。单声道或立体声检测器总线可以通过主输出、保存时已启用的发送或由自动化启用的发送接收两路或更多音轨或总线信号。每条上游总线也接收两路或更多信号。混音器可将单声道或立体声信号输入单声道或立体声总线。源音轨没有混音或检测器输入路由。该路径排除反馈和输入侧链。各通道均可在检查预算内串联支持的源效果器。各总线在输入求和后运行效果器。上游总线将推子后信号送往输出路由。编辑器保留设备顺序、旁通、检测连接、取样位置和静音策略。两种检测取样都在源效果之后，推子后还含检测器通道的推子和声像。不支持的路由返回 `SDK.UNSUPPORTED_FORMAT`。必需的检测器没有已启用的连接时返回 `SDK.UNRESOLVED_RESOURCE`。参考宿主从选中的 Visit 组装检测器 PCM，再传给串行渲染器。 [可运行的参考测试](../../../../tools/check_production_wave_binding.py)

对于通道数不同的混音路由，编辑器保留通道数、增益和声像意图。宿主应用自身的通道映射、下混和声像规则，并报告渲染不兼容。Production Session §22.3 将声像规则交由宿主确定。直接连接检测器时，信号与图输入的通道数仍须一致。 [继承的规范](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)

当发送开启与源通道静音发生在同一个 Source Tick 时，两项控制同时生效。源通道解除静音前，该发送不向检测器提供信号。检测器总线的其他路由继续提供信号。

发送从保存的推子前或推子后位置分出信号，应用自身增益，并保持主输出独立。将源静音或禁用发送会移除其贡献。对于进入检测器源路径的发送，编辑器保留阶梯和线性增益以及阶梯启用自动化。播放使用原始 Source Tick。保存时禁用但可能启用的发送会作为依赖在生成候选文件前检查。始终禁用的发送保留在会话中，不计作输入。

FIR 系数计入 Visit 的依赖检查预算。检测信号来源可以使用内联 FIR 系数、Manifest 绑定资源中的小端 binary64 系数，或已绑定 Production WAV 的显式窗口。使用 WAV 的图必须固定其 Production Session 摘要。采样率、声道映射和帧窗口必须与已保存资源和 WAV 文件头一致。缺少绑定时返回 `SDK.UNRESOLVED_RESOURCE`。字节数与声明的抽头数不符、WAV 窗口不一致或系数为非有限值时返回 `SDK.INVALID_STRUCTURE`。在单次调用中，参考宿主在相邻输出帧之间保留 FIR 状态，包括播放源位置跳转或 Visit 边界。单独启动的渲染以零历史开始。

总线输入使用并行立体声 WAV 内核时，两个通道都计入 DSP 依赖检查预算。在参考测试中，FIR 位于该音轨的推子与总线求和之前。如果编辑后的 Visit 将第一条音轨设为显式静音，另一条总线输入仍有信号。

存在有效的包证据时，传入与绑定 WAV 相同的审阅信息。须为历史记录提供新的 ID 和成员路径，为每种有效证据角色提供新的 ID，并指定每份证据文档的字节上限。候选文件在历史中保存原始 OSTFP，并为更新后的 Manifest 重新签发证据。缺少审阅信息时返回 `SDK.UNSUPPORTED_FORMAT`。ID 缺失或重复使用时返回 `SDK.INVALID_ARGUMENT`。确认后的编辑若没有变化，则返回原始字节。命令行示例接受审阅 JSON 作为最后一个参数。

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-comp bound.ostfp alternate.ostfp room-group fade-plan fade-repeat alternate-comp
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-silence alternate.ostfp silent.ostfp room-group fade-plan fade-repeat
node examples/sdk/tools-editing/bind-production-wave.mjs --clear-visit-comp silent.ostfp restored.ostfp room-group fade-plan fade-repeat
```

[参考示例](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="tools-plugin-group-example"></a>

<a id="inspect-tool-operations-and-plug-in-parameters"></a>
## 查看 Tool 操作和插件参数

安装 SDK 后，从仓库根目录读取共用测试数据。Tools 入口为音符力度编辑选择修订版 2。Plugin 入口从 CLAP 测试数据读取 25.5% 的湿声混合值。

```javascript
import { readFileSync } from "node:fs";
import { negotiateDraftTool } from "ostf-sdk-development/tools";
import { parseDraftToolParameterCatalog } from "ostf-sdk-development/plugin";

const fixture = name => JSON.parse(readFileSync("sdk/fixtures/" + name + ".json", "utf8"));
const { host, tool } = fixture("tool-negotiation-cases");
const agreement = negotiateDraftTool(host, tool, "note-selection", new Set(["edit-transaction"]));
const catalog = parseDraftToolParameterCatalog(Buffer.from(JSON.stringify(fixture("tool-parameter-catalog").catalog)));
console.log(agreement?.revision, catalog.parameters[0].value);
```

```python
import json
from pathlib import Path
from ostf_sdk.plugin import parse_draft_tool_parameter_catalog
from ostf_sdk.tools import negotiate_draft_tool

def fixture(name):
    return json.loads(Path("sdk/fixtures", name + ".json").read_bytes())

roles = fixture("tool-negotiation-cases")
agreement = negotiate_draft_tool(roles["host"], roles["tool"], "note-selection", {"edit-transaction"})
catalog = parse_draft_tool_parameter_catalog(json.dumps(fixture("tool-parameter-catalog")["catalog"]).encode())
print(agreement["revision"], catalog["parameters"][0]["value"])
```

<a id="read-a-typed-plug-in-parameter-catalog"></a>
## 读取带类型的插件参数目录

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog` 和 `parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog` 验证宿主提供的一个草案目录。各行含 ID、名称、能力与数值、布尔或选项域。可读行提供当前值。数值行包含单位，可声明原生线性区间。语义元数据可选，并标识其来源。

输入是最大 65,536 字节的 UTF-8 JSON 对象。无效的域、访问标记、值、修订或重复 ID 返回带 JSON Pointer 的 `SDK.INVALID_STRUCTURE`。超限、JSON 键重复或数字表示错误使用共用 JSON 诊断。解析器读取说明与当前值。应用值或安排自动化需要宿主授权和适配器。

[运行时契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [实时与共享测试示例](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="read-a-global-mix-inventory"></a>
## 读取 Global Mix 清单

将管道或 MCP 成功响应中的 inventory 对象编码为 UTF-8 JSON，并传给 `parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory`。例如，混音检查器可以在同一项目修订下展示人声轨、已加载的均衡器和通往主轨的路由。

解析器接受最多 131,072 字节，检查轨道和实例 ID 的唯一性、目录标识和值，以及轨道与外部路由引用。快照不一致时返回带 JSON Pointer 的 SDK.INVALID_STRUCTURE。共享 JSON 解析器报告键重复与无效数字。解析器接受宿主授权的部分视图，编辑时由宿主检查访问权限及修订是否仍有效。

`parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory` 是对应的 Python API。两个 SDK 都在清单整体的 131,072 字节限制内验证嵌入目录。独立目录解析器继续使用 65,536 字节的上限。

[共享测试数据](../../../../sdk/fixtures/tool-global-inventory.json) · [TypeScript 示例](../../../../sdk/typescript/tests/tool-global-inventory.test.mjs) · [Python 例子](../../../../sdk/python/tests/test_tool_global_inventory.py)

<a id="select-global-mix-parameter-targets"></a>
## 选择 Global Mix 参数目标

在 TypeScript 中使用 selectDraftGlobalMixParameters，或在 Python 中使用 select_draft_global_mix_parameters，并传入已验证的清单。所有筛选条件都需要精确匹配。可指定轨道 ID、类型和声明角色，直连目标轨道、实例 ID、格式、产品、插件类别、参数语义 ID 和来源、类型与单位。空筛选条件会列出授权目录中的参数。

例如，选择直接路由到主混音的人声轨中以 dB 为单位的增益控件。设置 writableOnly 可要求同时具备读取与写入权限。结果包含目标 ID、项目修订和目录修订。宿主在后续编辑时须重新确认权限和修订是否有效。

```ts
const selection = selectDraftGlobalMixParameters(inventory, {
  trackType: "audio", roleId: "vocal", routesToTrackId: "main",
  semanticId: "gain.level", unit: "dB", writableOnly: true,
});
```

缺少声明的条目无法满足筛选条件。路由筛选匹配可见的轨道间直接连线。无匹配时返回空数组。未知条件或无效值返回 SDK.INVALID_ARGUMENT。

[共享筛选测试数据](../../../../sdk/fixtures/tool-global-inventory.json)

<a id="preview-global-mix-batch-changes"></a>
## 预览 Global Mix 批量变更

在 TypeScript 中调用 previewDraftGlobalMixBatch，或在 Python 中调用 preview_draft_global_mix_batch，检查已解码的修订 1 提案，其操作为 set-global-mix-parameters，目标为 global-mix。提供项目 ID 和修订、理由、可选证据字符串及 1 至 256 项变更。每项指定轨道、实例、格式、插件、参数、目录修订和变更前后的值。数值使用参数公布的单位。重复的实例与参数组合会被拒绝。

结果按请求顺序返回批次判定和各目标的判定。被拒绝的批次仍可能包含校验通过的目标，也可能包含无权限、已过期或不兼容的目标。失败目标省略变更前后的值。宿主基于当前授权快照预览，且不修改值或撤销记录。校验通过的结果可供将来应用之前审阅。

[TypeScript 批量示例](../../../../sdk/typescript/tests/tool-global-batch.test.mjs) · [Python 批量示例](../../../../sdk/python/tests/test_tool_global_batch.py) · [参考传输方式](../examples/sdk/tools-editing/README.md#preview-a-global-mix-batch)

<a id="check-a-typed-plug-in-parameter-proposal"></a>
## 检查带类型的插件参数提案

`checkDraftToolParameterProposal(catalog, request, block?): DraftToolParameterDecision` 和 `check_draft_tool_parameter_proposal(catalog, request, block=None) -> DraftToolParameterDecision` 使用宿主当前授权的目录检查已解码提案。用 `parseDraftToolParameterCatalog`、`parseDraftToolProposalRequest` 或对应的 Python API 解码。目标 `plugin-parameter` 支持即时编辑 `set-typed-plugin-parameter`、阶跃 `automate-typed-plugin-parameter` 和线性斜坡 `ramp-typed-plugin-parameter`。

宿主直接构造请求时，修订号必须是数值 1。两个 SDK 都会对布尔修订号返回 `invalid-proposal`。

自动化须传入 `DraftToolParameterBlock`，其 `id` 由宿主签发，`frameCount` 为不超过 4,294,967,295 的正数。偏移为从零到小于 `frameCount` 的整数采样帧，严格递增。数值必须使用目录单位；布尔值和选项 ID 采用目录类型并省略单位。

线性斜坡须协商 `offline-linear-render` 并在块上传入宿主的 `linearParameterIds`。仅允许位于列表且获准读和自动化的数值参数。`{"frameOffset":508,"durationFrames":8,"value":25}` 在帧 516 达到目录单位的 25。用于 512 帧块时宿主必须支持跨块延续。持续时间须为 `[1, frameCount]` 内的整数帧，各斜坡不得重叠。检查提案不会暂存渲染或文件更改。[线性斜坡契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

| 结果 | Condition |
| --- | --- |
| `invalid-proposal`, `wrong-target` | 操作、输入形状或目标无效，或属于另一打开的项目或插件实例。 |
| `denied` | 参数缺失、无法读取，或缺少所需的写入或自动化授权。宿主先检查这一点，再报告修订。 |
| `stale`, `catalog-changed` | 项目或目录修订不再匹配，或 `before` 与当前值不同。 |
| `invalid-value`, `stale-block`, `invalid-point` | 单位或值超出声明域，自动化块不存在或不匹配，或控制点的形状或偏移无效。 |
| `checked`, `unchanged` | 提案通过验证，或即时编辑将保持当前值。 |

`checked` 结果为只读。宿主仍须确认编辑、派发前核对当前授权及原生值，并管理提交和撤销。[草案契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference) · [可运行检查](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="replace-a-saved-device-automation-point"></a>
## 替换已保存的设备自动化控制点

`replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` 和 `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` 暂存数值阶跃设备轨道中一个已有点的编辑。传入基准 ZIP 精确标识、轨道 ID、整数 Source Tick 和 [0, 1] 的归一化值。

保留其他 Production 标记、乐曲数据和成员字节，更新 Manifest 的 Production 摘要并重新打开 OSTFP。值相同则返回原 ZIP。无效参数返回 `SDK.INVALID_ARGUMENT`，基准 ZIP 不同返回 `SDK.STALE_ARTIFACT`，缺少轨道或点返回 `SDK.UNRESOLVED_RESOURCE`，不支持的轨道形状、配套文档或 Production 依赖返回 `SDK.UNSUPPORTED_FORMAT`。宿主负责授权、提交和撤销。[保存、音频和撤销示例](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="insert-a-saved-device-automation-point"></a>
## 向已保存的设备自动化中插入点

`insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` 和 `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` 在数值阶跃轨道暂存一个新控制点。传入精确基准 OSTFP ZIP 标识、轨道 ID、非负整数 Source Tick 和 [0, 1] 的归一化值。按 tick 升序插入，保留现有 Production 标记及其他成员，更新 Manifest 的 Production 摘要并重开核对控制点。

已占用 tick 或无效参数返回 `SDK.INVALID_ARGUMENT`；不同基准 ZIP 返回 `SDK.STALE_ARTIFACT`；轨道缺失返回 `SDK.UNRESOLVED_RESOURCE`；不支持的轨道、配套结构或依赖返回 `SDK.UNSUPPORTED_FORMAT`。包和 JSON 上限仍适用。空 tick 即使值等于当前保持值也会插入点。宿主负责条件式保存和撤销。[原生播放和撤销示例](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

<a id="remove-a-saved-device-automation-point"></a>
## 删除已保存的设备自动化点

`removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick): Promise<ByteSequence>` 和 `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick) -> ByteSequence` 暂存从数值阶跃轨道移除一个已有点。传入精确基准 OSTFP ZIP 标识、轨道 ID 和非负整数 Source Tick。删除控制点及一个分隔符，更新 Manifest 的 Production 摘要并重新打开包。其余控制点标记及包成员保留。

在已清空 tick，播放保持上一个点的值直至下一个点。若移除首点，则到新首点之前报告 `unresolved-baseline`。移除唯一点或传入无效参数返回 `SDK.INVALID_ARGUMENT`；缺少轨道或点返回 `SDK.UNRESOLVED_RESOURCE`；基准 ZIP 不同返回 `SDK.STALE_ARTIFACT`；不支持的结构、配套关系或依赖返回 `SDK.UNSUPPORTED_FORMAT`。宿主管理条件式保存及撤销。[原生删除重放](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

<a id="native-melody-editing"></a>
## 单声部乐谱编辑

新建 OSTF 6.0.0 单文件工程，或替换与上次输出逐字节一致的完整旋律。未列出的音符将被删除。请保留原始字节以便撤销，并在保存前检查冲突。不接受其他工程、重新排版的 JSON 或手工修改。

单行高音谱表，默认为 4/4 拍，1 至 64 小节，120 BPM，480 PPQ。每个声部按 240 tick 网格最多输入 512 个 MIDI 音符（0 至 127）。创建和重新打开时启用和弦，可将同一声部中起止时间相同的 2 至 8 个不同音高组成和弦。指定下声部后，两条音轨可以使用独立的节奏。每次编辑都需提交两个声部的完整音符列表。省略已有的下声部会报错，传入空列表则将下声部改为休止符。不支持直接编辑现有 OSTFP。

[稳定单笔发票合同](../examples/sdk/notation-melody/stable.md) 默认 4/4, 第八网格。 [平稳的和弦、声音、仪表和节奏](../examples/sdk/notation-melody/voices.md). 开发添加 [部分和弦连接](../examples/sdk/notation-melody/voices.md#partial-chord) 两种语言。 ▁如果启用了和弦,从一起开始的不同投出点可能会在最长的成员之前结束,但只能以出行点结束。 更早的关机释放和重叠攻击 声音返回 SDK.INVALID_ARGUMENT。 SDK 1.1.27 需要等效的端滴.

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/edit.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/edit.py)

~~~javascript
const notes = [60, 64, 67].map((pitch, i) => ({
  id: ["root", "third", "fifth"][i], pitch, startTick: 1440, endTickExclusive: 2400
}));
const major = stageNotationMelody(2, notes, undefined, true).copyBytes();
notes[1].pitch = 63;
const minor = stageNotationMelody(2, notes, major, true).copyBytes();
~~~

~~~python
notes = [CoreNotePlacement(name, 1440, 2400, pitch)
         for name, pitch in [("root", 60), ("third", 64), ("fifth", 67)]]
major = stage_notation_melody(2, notes, allow_chords=True).copy_bytes()
notes[1] = CoreNotePlacement("third", 1440, 2400, 63)
minor = stage_notation_melody(2, notes, major, allow_chords=True).copy_bytes()
~~~

~~~javascript
const upper = [{ id: "lead", startTick: 1440, endTickExclusive: 1920, pitch: 77 }];
const lower = [{ id: "pedal", startTick: 960, endTickExclusive: 2880, pitch: 55 }];
const duet = stageNotationMelody(2, upper, undefined, false, lower).copyBytes();
const rests = stageNotationMelody(2, upper, duet, false, []).copyBytes();
~~~

~~~python
upper = [CoreNotePlacement("lead", 1440, 1920, 77)]
lower = [CoreNotePlacement("pedal", 960, 2880, 55)]
duet = stage_notation_melody(2, upper, lower_voice=lower).copy_bytes()
rests = stage_notation_melody(2, upper, duet, lower_voice=[]).copy_bytes()
~~~

~~~text
voices.ostf   0               1920            3840
voice         | C5  D5  E5  F5 | E5  D5  C5------ |
lower-voice   | rest--- G3---- ⌒ G3---- C4------ |
voice       → melody / clip
lower-voice → lower / lower-clip
lowerVoice? / lower_voice = CoreNotePlacement[]
IDs: unique across both voices. Reserved in two-voice mode: lower, lower-clip.

node examples/sdk/notation-melody/voices.mjs
python examples/sdk/notation-melody/voices.py

triad.ostf     1440       1920       2400
Notation         [ G4   ] ⌒ [ G4   ]
                 [ E4   ] ⌒ [ E4   ]
                 [ C4   ] ⌒ [ C4   ]
Core             [======= 67 =======)
                 [======= 64 =======)
                 [======= 60 =======)

allowChords / allow_chords = false → true

measureCount / measure_count = 1..64
notes = CoreNotePlacement[]   [startTick, endTickExclusive)
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   unique, except melody / clip
source? = exact previous bytes (<= 1 MiB)
-> ByteSequence
SDK.INVALID_ARGUMENT = grid / range / ID / overlap
SDK.UNSUPPORTED_FORMAT = nonmatching score

node sdk/typescript/node_modules/typescript/bin/tsc -p sdk/typescript
python examples/sdk/notation-melody/edit.py
~~~

<a id="piano-grand-staff"></a>
## 钢琴大谱表

在钢琴大谱表中为左右手各记录一个声部。每次都要传入双手的完整音符列表，以及需要显示在另一行谱表上的全部音符 ID。空 ID 列表可恢复默认位置。延音线连接的所有音符片段一起移动，演奏的手、音轨、音高和时间保持不变。双手均可按旋律编辑的时间网格输入和弦。仅支持重新打开与 SDK 旋律或钢琴功能输出逐字节一致的文件。返回独立文件，不渲染乐谱或直接编辑已有 OSTFP。

[`stagePianoScore`](../../../../examples/sdk/notation-melody/piano.mjs) · [`stage_piano_score`](../../../../examples/sdk/notation-melody/piano.py)

[移动所选的钢琴音符或拆分并重新加入一束](../examples/sdk/notation-melody/staff.md) ▁有经过审查的分数散列. 工作人员调动接受回放 IDs 或包括优待在内的书面活动. 密码 `inspect_beams(source)` 帮助者和 `inspect` 命令列出每个事件的源代码、语音、工作人员、可用的动作或拒绝理由以及经过审查的分数散列。 额外措施阵列报告半开源滴入量范围、活度名义长度、取货量、最后措施短和右条线。 [计量上下文](../examples/sdk/notation-melody/staff.md#rest-meter) 也可作为衡量标准,载于: inspect_rest_splits 财务报告和已审计财务报表 inspect_rest_joins. ▁它的测量对象报告数字,分母, printedBeats 和有效来源计数(at)。 [已写出密钥和固定的管子](../examples/sdk/notation-melody/staff.md#rest-key) 每项计量中显示为 keySignature (无或签了五分之一和)和 clefsByStaff (工作人员) ID 以签名和行为单位). 分数回报中分数的变化 UNSUPPORTED_SOURCE. [Transposition](../examples/sdk/notation-melody/staff.md#rest-transposition) 添加 writtenToSounding (无线或有线步骤, chromaticSemitones 财务报告和已审计财务报表 octaveChange和 soundingKeySignature 每项措施. 双节间距都固定. 声音五等于正写五等分 + 7 × chromaticSemitones − 12 ▁•▁二音,没有调和正常化. 两种密钥在未指定时都是无效的,▁在 Dick 时使用相同键。 [铁丝网和人员调动](../examples/sdk/notation-melody/staff.md#rest-linked-notes) 出现在链接注中,用于两个声音的整个度量,不包括优雅。 ▁每个被绑定或被丢弃的片段报告事件Id,播放回放符Id,语音Id,homeStaffId,显示staffId和相邻的从EventId起的平分带和平分带(在开端为倒数). 空列表表示没有这样的片段 。 [和弦选择](../examples/sdk/notation-melody/staff.md#chord-selection) 使用概览中的度量.和弦组和其余的询问。 ▁每个主和弦部分都报告和弦组, sourceTick, voiceId, homeStaffId, 混合Staves和所有成员(eventId, noteId,staffId). 并相相声相相相相住相相相. 空数组表示无和弦. [手动链接](../examples/sdk/notation-melody/staff.md#manual-ties) 使用情况 edit_tie(资料来源, expected_sha256, note_id, source_tick字节或 preview_tie 与同样的论点 {命令}. 递回播放 ID,绝对源选项和 split-note ▁或者说 join-note. 检查 manualSplits 所有权. 预览报告 tieBefore, tieAfter 和两道散开的车,. ▁删除一个请求可能会留下一个平局. 重新检查已写入 IDs 编辑后。 [inspect_ties(资料来源, event_id) 命令:](../examples/sdk/notation-melody/staff.md#inspect-ties) 列表已校验的分音符或相加音符预览,并排除选定栏中一个主音符的位置。startTick和endTickExclusive将重播音符绑定。StartTick和SendTickexclustive将扫描绑定。手动NoteIds列出和弦成员当前的请求。 ▁没有要求的平局是自动的。 [光和优雅的保护](../examples/sdk/notation-melody/staff.md#tie-attachments) 适用于 Python 示例的领带检查、预览和编辑。 失落的一级断梁产生 BEAM_BREAK_CONFLICT. 改变的优雅附件生成 GRACE_ANCHOR_CONFLICT 。 开发SDK现在直接保留了初级断裂. Python的例子还检查了优等所有权,并支持了SDK 1.1.27. Beam编辑使用一个书面事件并保留不相关的剪接. [拆分一个已写入的休息](../examples/sdk/notation-melody/staff.md#split-rest) 与 `split_rest` 或 `preview_rest_split` 绝对的源头滴答。 [连接相邻的暂停](../examples/sdk/notation-melody/staff.md#join-rests) 与 `join_rests` 或 `preview_rest_join` 使用两个或多个事件 IDs 在一个声音和量度。 [检查分出的职位](../examples/sdk/notation-melody/staff.md#inspect-rest-splits) 与 `inspect_rest_splits(source, event_id)` 以获取命令的源选项,既包括休息值、点数,也包括排除。 [检查可用的休息 加入](../examples/sdk/notation-melody/staff.md#inspect-rest-joins) 与 `inspect_rest_joins(source, event_id)`. ▁经核实的候选人、排除和经审查的修订,仅休一息. 其它的被停放和被割断的梁柱被保留下来. 密码 preview_beam 助手和 -- preview 选项报告更改了组、 钩键方向和 source/candidate 散开. Python 参考示例,▁无新 SDK 输出。

~~~javascript
const score = stagePianoScore(2, right, left, ["inner:c"], source).copyBytes();
~~~

~~~python
score = stage_piano_score(2, right, left, ["inner:c"], source).copy_bytes()
~~~

~~~text
piano.ostf      0               1920            3840
G2   right      | E4 G4 C5 B4   | A4 G4 [E4 G4] |
     inner:c    |       C4----- ⌒ C4---         |  left / lower
F4   left       | C3--- G2----- ⌒ G2--- C3----- |

measureCount / measure_count = 1..64  (default 4/4, 120 BPM, 480 PPQ)
right / left = CoreNotePlacement[]   0..512 per hand, 240 / 120 ticks, 1..8 pitches
crossStaffNoteIds / cross_staff_note_ids = string[]   unique, 0..1024
source? = exact previous score bytes, 1 MiB limit
-> ByteSequence
SDK.INVALID_ARGUMENT = duplicate or unknown ID, overlap within a hand, range or grid
SDK.UNSUPPORTED_FORMAT = nonmatching source

node examples/sdk/notation-melody/piano.mjs
python examples/sdk/notation-melody/piano.py
~~~

<a id="dotted-rhythms"></a>
## 附点与复附点

旋律和钢琴编辑启用附点后，可按 120 tick 输入。仅当小节内剩余音长与附点时值完全相符时才合并。附点八分音符从八分音符边界开始，附点和复附点四分及二分音符从拍头开始。休止符不加附点。重新打开时如有附点或十六分音符则沿用此模式，否则默认使用 240 tick。关闭后，符合原网格的音符恢复延音线写法，不符合的输入将被拒绝。

~~~javascript
const notes = [{ id: "held", startTick: 0, endTickExclusive: 1440, pitch: 60 }];
const tied = stageNotationMelody(1, notes).copyBytes();
const dotted = stageNotationMelody(1, notes, tied, false, undefined, true).copyBytes();
const piano = stagePianoScore(1, notes, [], [], undefined, true).copyBytes();
~~~

~~~python
notes = [CoreNotePlacement("held", 0, 1440, 60)]
tied = stage_notation_melody(1, notes).copy_bytes()
dotted = stage_notation_melody(1, notes, tied, dotted=True).copy_bytes()
piano = stage_piano_score(1, notes, [], [], dotted=True).copy_bytes()
~~~

~~~text
Source Tick    0          480         960       1440
dotted=false   [        half         ]⌒[quarter  )
dotted=true    [             half ·              )
Core           [             C4                  )

dots     eighth    quarter     half
1           360        720     1440
2             —        840     1680

node examples/sdk/notation-melody/rhythm.mjs
python examples/sdk/notation-melody/rhythm.py
~~~

<a id="triplets-and-quintuplets"></a>
## 三连音和五连音

每条音轨所选的一拍为 480 tick。八分音符三连音以三个代替两个，十六分音符五连音以五个代替四个，每格分别为 160 或 96 tick。空格自动补休止符，和弦各音共用同一格。持续音以延音线连接，不重复发音。省略连音组列表会保留已有设置。修改时提交完整列表，空列表表示全部移除。不接受偏离新网格的音符、同轨同拍重复设置、嵌套或其他比例。

~~~javascript
const beats = [["melody", 0, 3], ["lower", 0, 5]];
const data = stagePianoScore(1, right, left, [], undefined, false, beats).copyBytes();
~~~

~~~python
beats = [("melody", 0, 3), ("lower", 0, 5)]
data = stage_piano_score(1, right, left, [], tuplets=beats).copy_bytes()
~~~

~~~text
tuplets = [(track, startTick, actual), ...]   0..512
track = melody (upper / right) | lower (lower / left)
startTick = 480 × beatIndex    actual = 3 | 5
SDK.INVALID_ARGUMENT = track / beat / duplicate / ratio / off-grid
SDK.UNSUPPORTED_FORMAT = changed source

tuplets.ostf        0                             480
melody    3:2       | C5+E5   | rest    | G5      | E5
lower     5:4       | C3  | E3  | G3  | B3  | C4  | C3

node examples/sdk/notation-melody/tuplets.mjs
python examples/sdk/notation-melody/tuplets.py
~~~

<a id="key-signatures-and-spelling"></a>
## 调号与音名编辑

在 SDK 乐谱编辑功能生成的原始文件中整体替换调号和音名。从第 0 小节开始，按升序列出调号变化。正数表示升号数量，负数表示降号数量。只为需要指定写法的音符提供字母。八度和变化量由 MIDI 音高确定。临时记号在同一小节、谱表、八度和音名内跨声部生效。延音线连接的后续音符保留音名，不重复临时记号。以后编辑音符时，ID 和音高均未改变的音符保留原写法。传入两个空列表可恢复原始规则。

[`stageNotationSpelling`](../../../../examples/sdk/notation-melody/spelling.mjs) · [`stage_notation_spelling`](../../../../examples/sdk/notation-melody/spelling.py)

~~~javascript
const score = stageNotationSpelling(source, [[0, 1], [1, -1]], [["held", "D"]]).copyBytes();
~~~

~~~python
score = stage_notation_spelling(source, [(0, 1), (1, -1)], [("held", "D")]).copy_bytes()
~~~

~~~text
spelling.ostf        0     480   960   1440   1920   2400   2880   3360
fifths               +1                     | -1
written              F♯    F♮    F     D♭   ⌒ D      D♭     B♭     B♮
MIDI                 66    65    65    61─────────   61     70     71

source = SDK .ostf bytes (<= 1 MiB)
keys = [(measure, fifths)]  0-based, -7..7
names = [(noteId, step)]  A..G, double flat .. natural .. double sharp
-> ByteSequence
SDK.INVALID_ARGUMENT = unknown ID, duplicate, impossible spelling or invalid key order
SDK.UNSUPPORTED_FORMAT = nonmatching score
node examples/sdk/notation-melody/spelling.mjs
python examples/sdk/notation-melody/spelling.py
~~~

<a id="meter-changes-in-notation"></a>
## 乐谱中的拍号变化

▁对于旋律和钢琴,通过点出从"零"开始的三相计量指数,数字和分母. ▁在 4/4 中创建或保留上一张地图的 Omit meters 。 记着绝对的滴答声 将分数缩短过一个音符失败 。 Tuplets在3/4或4/4分出四分之一拍. 开发 SDKs 也接受 [完成二个第八组](../examples/sdk/notation-melody/voices.md#grouped-tuplets) 满条的八分音符 指定绝对组开始。 分区内部的偏差是相对于该组的. ▁三八组和缩短了的八米长的栏杆返回SDK.INVALID_ARGUMENT. 已公布的SDK 1.1.27不接受这些新的投放. 用于 [5/8和7/8重新组合](../examples/sdk/notation-melody/staff.md#beam-regroup) ▁有固定的铁条, stageNotationMelody / stage_notation_melody 财务报告和已审计财务报表 stagePianoScore / stage_piano_score 自动重新组合现有主梁. Within-beat 音效和源选项. 无法描述的断开返回 SDK.INVALID_ARGUMENT 时值 /notation/spans. ▁没有现有的梁或手工分取,则明确要求自动取取梁.

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/meters.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/meters.py)

~~~javascript
const meters = [[0, 3, 4], [1, 6, 8]];
const score = stageNotationMelody(2, notes, undefined, false, undefined, false, [], meters);
~~~

~~~python
score = stage_notation_melody(2, notes, meters=[(0, 3, 4), (1, 6, 8)])
~~~

~~~text
meters.ostf   3/4        6/8       9/8          12/8            4/4
tick          0          1440      2880         5040            7920       9840
1/8           [••][••][••] [•••][•••] [•••][•••][•••] [•••][•••][•••][•••] [••][••][••][••]
meters = [(measure, numerator, denominator), ...]  0 <= measure < measureCount
stageNotationMelody / stagePianoScore  meters?, pickupTicks?
stage_notation_melody / stage_piano_score  keyword argument
SDK.INVALID_ARGUMENT = invalid order, unsupported meter, incompatible tuplet or note range
node examples/sdk/notation-melody/meters.mjs
python examples/sdk/notation-melody/meters.py
~~~

<a id="pickups-and-additive-meters"></a>
## 弱起小节与加法节拍

旋律和钢琴谱中，5/8 默认分为 3+2，7/8 默认为 2+2+3。对于 5/8、6/8、7/8、9/8 或 12/8，可按两个或三个八分音符一组指定顺序，总和须等于分子。分组会显示在拍号中，并用于自动连接符杠。

弱起计为第 0 小节。其长度须为 240 tick 的正整数倍，且短于首个完整小节，按该小节末尾的拍位对齐。首个完整小节标为 1。再次编辑时省略长度可保留弱起，传入零可取消。弱起内不支持连音。

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/pickup.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/pickup.py)

~~~javascript
const meters = [[0, 5, 8, [2, 3]], [2, 7, 8, [3, 2, 2]]];
const score = stageNotationMelody(3, notes, undefined, false, undefined, false, [], meters, 480);
~~~

~~~python
meters = [(0, 5, 8, [2, 3]), (2, 7, 8, [3, 2, 2])]
score = stage_notation_melody(3, notes, meters=meters, pickup_ticks=480)
~~~

~~~text
pickup.ostf   0      1            2
tick          0      480          1680           3360
1/8           [••] | [••][•••]  | [•••][••][••] |
meters = [(measure, numerator, denominator, groups?), ...]
pickupTicks / pickup_ticks = 0 | 240 × k
SDK.INVALID_ARGUMENT = invalid groups, pickup length or tuplet in pickup
node examples/sdk/notation-melody/pickup.mjs
python examples/sdk/notation-melody/pickup.py
~~~

<a id="multi-measure-rests"></a>
## 多小节休止符

将所有声部均为全小节休止符的两个或更多完整小节合并显示。范围从零开始，含起点、不含终点，按顺序排列且不能重叠。调号、拍号或反复跳转位置需分组，不含弱起或缩短的末小节。加入音符或手动休止符前先取消分组。

开发版 SDK 可以建议添加多小节休止符。默认仅读取已保存的分组。传入 true 后，会加入所有声部连续休止至少两个完整小节的最长可用区间，保留原有分组边界。请先检查合并列表再应用。读取不会更改乐谱。

OSTF 6.0.0 不保证多小节休止符的显示。已发布的 SDK 1.1.25 可读取开发规范 D6-113，编辑时会迁移旧扩展。SDK 1.1.26 开发工作版保留旧编码，直到显式迁移。按公开规范导出时，只有允许丢失分组显示才会恢复逐小节休止符。

[`exportNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`export_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py) · [`stageNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`readNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`stage_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py) · [`read_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py)

~~~javascript
const proposal = readNotationMultiMeasureRests(source, true);
const part = stageNotationMultiMeasureRests(source, proposal).copyBytes();
const groups = readNotationMultiMeasureRests(part);
~~~

~~~python
proposal = read_notation_multi_measure_rests(source, include_suggestions=True)
part = stage_notation_multi_measure_rests(source, proposal).copy_bytes()
groups = read_notation_multi_measure_rests(part)
~~~

~~~text
native-multi-rests.ostf
                   0  | 1    2    3    4 | 5
                   C4 |        4         | G4
                      |  ├────────────┤  |
source = exact SDK notation melody or piano score bytes
ranges = [(startMeasure, endMeasureExclusive), ...]  0..32
0 <= startMeasure < endMeasureExclusive <= measureCount <= 64
includeSuggestions = false / include_suggestions = False
SDK.INVALID_ARGUMENT = non-boolean suggestion option
stage → ByteSequence     read → ordered ranges (empty when absent)
notation.spans[]   kind = other    code = ostf:multi-measure-rest
start = bar:1 @ 0/1   end = bar:4 @ 4/1
exportNotationMultiMeasureRests(source, target, allowDisplayLoss = false)
export_notation_multi_measure_rests(source, target, allow_display_loss = False)
target = "d6-113" (explicit migration) | "ostf-6.0.0" (ungroup)
result = [ByteSequence | null (Python None), diagnostics]
diagnostics = [] | ["OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"] even when approved
SDK.INVALID_ARGUMENT = unknown target or non-boolean consent
multi-rests.ostf (legacy) → native-multi-rests.ostf (D6-113)
SDK.INVALID_ARGUMENT = invalid range, nonempty or partial bar, hidden change or navigation
SDK.UNSUPPORTED_FORMAT = noncanonical score or unsupported extension
node examples/sdk/notation-melody/multi-rests.mjs
python examples/sdk/notation-melody/multi-rests.py
~~~

<a id="split-and-combine-rests"></a>
## 拆分与合并休止符

选择声部和从零开始的小节编号，再用 tick 指定小节内的起点和长度。每行写入一个休止符。用相邻的多行拆分休止符，或用较长的一行合并。分母为八的拍号要求每个休止符都位于同一拍组内。

整体替换手动指定的休止符。空列表恢复自动分组和全小节休止符。插入音符或连音组前先清除相应区间的指定。已有乐谱无需转换。旧版 SDK 编辑器可能拒绝含手动休止符的乐谱。

[`stageNotationRests`](../../../../examples/sdk/notation-melody/rests.mjs) · [`stage_notation_rests`](../../../../examples/sdk/notation-melody/rests.py)

~~~javascript
const part = stageNotationRests(source, [["lower",0,0,720], ["lower",0,720,720]]).copyBytes();
~~~

~~~python
part = stage_notation_rests(source, [("lower", 0, 0, 720), ("lower", 0, 720, 720)]).copy_bytes()
~~~

~~~text
rests.ostf    6/8   1   2   3   4   5   6
lower               𝄽·          𝄽·
offsetTicks         0           720         1440
source = exact SDK notation melody or piano score bytes
rests = [(track, measure, offsetTicks, durationTicks), ...]  0..1024
track = melody | lower     measure = 0..63
offsetTicks = 0, 120, 240, ...   480 PPQ
durationTicks = 120 | 240 | 360 | 480 | 720 | 840 | 960 | 1440 | 1680 | 1920
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid row, duration, grid, target, overlap, tuplet or group crossing
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/rests.mjs
python examples/sdk/notation-melody/rests.py
~~~

<a id="split-a-written-note-without-another-attack"></a>
## 拆分记谱音符而不再次起音

指定 Core 音符 ID 和从起音算起的 tick 数，每四分音符 480 tick。在音符内部选择十六分音符网格点或现有连音组的分界点。同一声部的整个和弦一起拆分。SDK 可按拍号补充延音线。

[发展SDK行为和1.1.27比较](../examples/sdk/notation-melody/staff.md#direct-tie-beams). ▁主梁接通声道和绝对出声道段重新编号 手动拆分, [平米和接取编辑](../examples/sdk/notation-melody/staff.md#beam-rebar) ▁通过 stageNotationMelody / stage_notation_melody 财务报告和已审计财务报表 stagePianoScore / stage_piano_score ▁在已更改的节拍上重新组合, 保存可观察到的 within-beat 间断. ▁如果有人不能出席的话, SDK.INVALID_ARGUMENT 时值 /notation/spans 识别最早相冲突的勾选和声音. 无法幸存于请求的分割列表收益的间断 SDK.INVALID_ARGUMENT 带有指针 /notation/spans. ▁在恩典之前和之后 追随主攻击和释放. 分头走 API 签名不变. ▁关于发展, [编辑部分和弦](../examples/sdk/notation-melody/staff.md#partial-chord-beams) 与 stageNotationMelody / stage_notation_melody ▁或者说 stagePianoScore / stage_piano_score ▁从幸存的书面事件保留初级梁成员 IDs ▁当他们发现一个群体时,. 新的第一头不再断开连接. 手动分拆抵消必须严格保留在选定的回放说明内,包括成员提前结束(SDK.INVALID_ARGUMENT).

整体替换手动拆分位置。空列表恢复自动分组。移除延续音位置之前请先取消对应的提示性临时记号。已有乐谱无需转换。旧版 SDK 编辑器可能拒绝含手动拆分的乐谱。

[`stageNotationSplits`](../../../../examples/sdk/notation-melody/splits.mjs) · [`stage_notation_splits`](../../../../examples/sdk/notation-melody/splits.py)

~~~javascript
const part = stageNotationSplits(source, [["held:0", 480], ["held:0", 1440]]).copyBytes();
~~~

~~~python
part = stage_notation_splits(source, [("held:0", 480), ("held:0", 1440)]).copy_bytes()
~~~

~~~text
splits.ostf       0      480      960     1440     1920
Core              F♯4 ──────────────────────────────┤
Notation          ♩ ───── ♩ ────── ♩ ────── ♩
source = exact SDK notation melody or piano score bytes
splits = [(noteId, offsetTicks), ...]  0..1024
0 < offsetTicks < durationTicks    integer, 480 PPQ
result = ByteSequence
SDK.INVALID_ARGUMENT = missing note, duplicate split, invalid grid, range, row or dependent target
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/splits.mjs
python examples/sdk/notation-melody/splits.py
~~~

<a id="courtesy-accidentals"></a>
## 提示性临时记号

使用 Core 音符 ID 指定延音线的首音，或使用倚音 ID 指定单个倚音。临时记号可不带括号、带圆括号或带方括号。记号随音名拼写和移调更新，播放音高不变。

跨小节延音线使用 Core 音符 ID 和延续音所在小节的索引，从零开始计数，弱起小节也计为零。即使前面的音符重新拆分，记号仍保留在指定小节开头。删除延续音前请先取消指定。原有的三字段写法仍然有效。

要标记小节内的延续音，请在末尾添加从小节起点算起的 tick 数。四分音符为 480 tick，省略时指定小节起点。该位置必须已有指定音符的延续音。若重新分组会移除该延续音，请先取消记号。

把所有的礼仪都换掉 空列表恢复自动显示 。 ▁在清除目标之前清除出一个标记 。 开发时,缺少一个绑定的续作,用于有效音符ID返回SDK.INVALID_ARGUMENT at/notion/events 与回放ID,零基度量并被该度量中480个PPQ勾选所抵消. 密码 [钢琴实例](../examples/sdk/notation-melody/staff.md#partial-chord-anchors) 报告 COURTESY_ANCHOR_CONFLICT ▁在领带检查或申请时. 重复请求仍然无效. 开发 [平米和接取编辑](../examples/sdk/notation-melody/staff.md#courtesy-rebar) ▁通过 stageNotationMelody / stage_notation_melody 财务报告和已审计财务报表 stagePianoScore / stage_piano_score ▁通过播放注释解析已保存的领带符号 ID 和绝对源选项. 缺少续作或超出已编辑分数返回的目标 SDK.INVALID_ARGUMENT 时值 /notation/events. 明确礼遇请求仍在使用 zero-based 度量衡和本地勾选. ▁无计划或签名更改. 现有的分数不需要转换.

[`stageNotationCourtesyAccidentals`](../../../../examples/sdk/notation-melody/courtesy.mjs) · [`stage_notation_courtesy_accidentals`](../../../../examples/sdk/notation-melody/courtesy.py)

~~~javascript
const courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]];
const part = stageNotationCourtesyAccidentals(source, courtesy).copyBytes();
~~~

~~~python
courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]]
part = stage_notation_courtesy_accidentals(source, courtesy).copy_bytes()
~~~

~~~text
courtesy.ostf    n0        run2 → n3    | n4
                 ♮C4       (♯)F4 → G4   | [♮]F4
source = exact SDK notation melody or piano score bytes
tied-courtesy.ostf    F♯4 ── | (♯)F4 ──── | [♯]F4
measure                0     | 1          | 2
courtesy = [["tie","held:0","parentheses",1], ["tie","held:0","bracket",2]]
node examples/sdk/notation-melody/tied-courtesy.mjs
python examples/sdk/notation-melody/tied-courtesy.py
within-bar-courtesy.ostf   F♯4 ─── (♯)F4 ─── [♯]F4
offsetQuarter              0/1      1/3       2/3
offsetTicks                0        160       320
courtesy = [["tie","held:0","parentheses",0,160], ["tie","held:0","bracket",0,320]]
node examples/sdk/notation-melody/within-bar-courtesy.mjs
python examples/sdk/notation-melody/within-bar-courtesy.py
courtesy = [(target, id, enclosure) | ("tie", coreNoteId, enclosure, measure[, offsetTicks]), ...]  0..1536
measure = 0..63, offsetTicks = nonnegative integer (default 0), existing tied continuation only
target = note | grace     enclosure = plain | parentheses | bracket
result = ByteSequence
SDK.INVALID_ARGUMENT = missing or duplicate target, invalid row, enclosure or list size
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/courtesy.mjs
python examples/sdk/notation-melody/courtesy.py
~~~

<a id="grace-notes-before-and-after-a-note"></a>
## 前倚音与后倚音

使用 Core 音符 ID 在延音线连接的首个音符前或末个音符后添加倚音。每个主音前后分别按输入顺序排列，沿用所依附音符的谱表、声部和小节内位置。

整体替换倚音列表，或用空列表清除。显示时值和斜线不占用节拍。Core 播放音符保持不变，倚音的演奏时间由宿主决定。

含倚音的乐谱在每小节开始时以调号为准，按谱表和八度判断记谱音的临时记号。同一时刻先处理上一音的后倚音，再处理下一音的前倚音和主音。延音线的延续音不重新标记。旧版乐谱仍可读取，下次编辑时采用新显示。

[`stageNotationGraceNotes`](../../../../examples/sdk/notation-melody/grace.mjs) · [`stage_notation_grace_notes`](../../../../examples/sdk/notation-melody/grace.py)

~~~javascript
const graces = [["lead","n0","before",62,"eighth",false], ["run1","n3","before",64,"16th",true],
  ["run2","n3","before",66,"16th",true], ["tail","n6","after",59,"32nd",false]];
const part = stageNotationGraceNotes(source, graces).copyBytes();
~~~

~~~python
graces = [["lead","n0","before",62,"eighth",False], ["run1","n3","before",64,"16th",True],
  ["run2","n3","before",66,"16th",True], ["tail","n6","after",59,"32nd",False]]
part = stage_notation_grace_notes(source, graces).copy_bytes()
~~~

~~~text
grace-accidentals.ostf
              D4 → C4(n0)    E4 F♯4 → G4(n3)    C4(n6) → B3
order         0              0  1                        0
source = exact SDK notation melody or piano score bytes
graces = [(id, principalCoreNoteId, placement, soundingMidi, value, slash), ...]  0..512
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   placement = before | after
soundingMidi = integer 0..127    slash = boolean
value = quarter | eighth | 16th | 32nd    durationQuarter = 0/1
result = ByteSequence
SDK.INVALID_ARGUMENT = missing principal, duplicate grace ID, invalid fields or list size
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/grace.mjs
python examples/sdk/notation-melody/grace.py
~~~

<a id="slurs-ornaments-and-pauses"></a>
## 连奏线、装饰音与停顿记号

在 SDK 创建的旋律或钢琴谱中使用 Core 音符 ID。每条连奏线具有独立 ID，从首音起点延伸至同一声部后一个音符的终点。可嵌套或跨谱表，延音线单独保留。位置可选自动、上方或下方。

装饰记号附着于起音处。延长记号、换气和休止记号附着于延音线连接的最后一段末尾。同时替换两份列表，传入两个空列表仅清除本操作的记号和连奏线。保留力度记号、渐强渐弱线及演奏音符。装饰音的演奏方式和停顿时长由宿主决定。

[`stageNotationPhrasing`](../../../../examples/sdk/notation-melody/phrasing.mjs) · [`stage_notation_phrasing`](../../../../examples/sdk/notation-melody/phrasing.py)

~~~javascript
const part = stageNotationPhrasing(source, [["n2", "trill"], ["n6", "fermata"]],
  [["rise", "n0", "n3", "above"], ["fall", "n4", "n6", "auto"]]).copyBytes();
~~~

~~~python
part = stage_notation_phrasing(source, [("n2", "trill"), ("n6", "fermata")],
    [("rise", "n0", "n3", "above"), ("fall", "n4", "n6", "auto")]).copy_bytes()
~~~

~~~text
phrasing.ostf   n0    n1    n2    n3  | n4    n5    n6
                ╭──────────────────╮  | ╭────────────╮
                            tr      , |       ∽     𝄐
                C4    D4    E4    G4  | F4    E4    C4
                p     <────────── f   ──────>       mp

source = exact SDK notation bytes
symbols = [(noteId, code), ...]  0..2048
code = trill | turn | inverted-turn | mordent | inverted-mordent | shake | fermata | breath | caesura
slurs = [(id, from, to, placement), ...]  0..1024
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   placement = auto | above | below
result = ByteSequence
SDK.INVALID_ARGUMENT = missing notes, duplicate symbols, IDs or endpoint pairs, invalid code, placement or range
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/phrasing.mjs
python examples/sdk/notation-melody/phrasing.py
~~~

<a id="dynamics-articulations-and-hairpins"></a>
## 力度记号、演奏法与渐强渐弱线

在 SDK 创建的旋律或钢琴谱中，用 Core 音符 ID 替换两份列表。力度记号和演奏法附着于首次起音。渐强渐弱线延伸至同一声部中指定的后一个音符的起点。两端使用相同 ID 时，延伸至该音符的末尾，包括所有延音线连接的部分。

每个声部在同一起音位置只能有一个力度记号。同一声部的渐强渐弱线可共用端点，但不能重叠。删除音符前先清除相关记号。传入两个空列表仅清除力度记号、演奏法和渐强渐弱线。SDK 保留演奏力度与时间，由宿主决定如何解释记谱。

[`stageNotationMarks`](../../../../examples/sdk/notation-melody/marks.mjs) · [`stage_notation_marks`](../../../../examples/sdk/notation-melody/marks.py)

~~~javascript
const part = stageNotationMarks(source, [["n0", "p"], ["n3", "f"], ["n3", "accent"]],
  [["n0", "n3", "crescendo"]]).copyBytes();
~~~

~~~python
part = stage_notation_marks(source, [("n0", "p"), ("n3", "f"), ("n3", "accent")],
                            [("n0", "n3", "crescendo")]).copy_bytes()
~~~

~~~text
marks.ostf     n0    n1    n2    n3  | n4    n5    n6
                      ·           >  |              —
               C4    D4    E4    G4  | F4    E4    C4
               p     <────────── f   ──────>       mp
tick           0     480   960   1440  1920  2400  2880
source = exact SDK notation bytes
marks = [(noteId, code), ...]   0..2048
dynamic = pppp ppp pp p mp mf f ff fff ffff sfz fp
articulation = staccato staccatissimo tenuto accent strong-accent detached-legato
hairpins = [(from, to, crescendo | diminuendo), ...]   0..1024
result = ByteSequence
SDK.INVALID_ARGUMENT = unknown note or code, duplicate, reversed, cross-voice or overlapping span
SDK.UNSUPPORTED_FORMAT = noncanonical source
node examples/sdk/notation-melody/marks.mjs
python examples/sdk/notation-melody/marks.py
~~~

<a id="dc-ds-fine-and-coda"></a>
## D.C.、D.S.、Fine 与 Coda

在 SDK 创建的旋律或钢琴谱中设置一次小节线处的跳转。小节从零开始编号，包含弱起。跳转与返回后的停止位置使用不含终点的边界，Segno 和 Coda 使用目标小节索引。省略 Segno 则回到曲首，省略停止位置则奏到结尾。仅指定停止位置表示 Fine，同时指定 Coda 表示 To Coda。

跳转前须结束所有反复。返回后跳过第一结尾，不再反复。Fine 和 To Coda 仅在返回后生效。清除跳转会保留反复，清除反复也会保留跳转。

[`stageNotationJump`](../../../../examples/sdk/notation-melody/jump.mjs) · [`stage_notation_jump`](../../../../examples/sdk/notation-melody/jump.py)

~~~javascript
const part = stageNotationJump(source, 5, 3, 1, 5).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 15360, 200000, 10000);
~~~

~~~python
part = stage_notation_jump(source, 5, 3, 1, 5).copy_bytes()
fine = stage_notation_jump(part, 6, 2).copy_bytes()
original = stage_notation_jump(part, 0).copy_bytes()
~~~

~~~text
jump.ostf       1    2       3        4    5             6
index           0    1       2        3    4             5
                     Segno   To Coda       D.S. al Coda  Coda
notation-repeat 1 → 2 → 3 → 4 → 5 → 2 → 3 → 6

source = exact SDK notation bytes
jumpAfter / jump_after = 1..measureCount   (0 alone clears)
returnStop / return_stop = 0 | segno < stop < jumpAfter
segno = null / None (D.C.) | 0..jumpAfter-1 (D.S.)
coda = null / None | jumpAfter..measureCount-1 (requires stop)
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid bounds, repeat after jump or return point in skipped ending
SDK.UNSUPPORTED_FORMAT = noncanonical navigation or playback plan
node examples/sdk/notation-melody/jump.mjs
python examples/sdk/notation-melody/jump.py
~~~

<a id="repeats-and-alternate-endings"></a>
## 反复记号与第一、第二结尾

替换 SDK 旋律或钢琴谱中的全部反复段。小节从零编号，不包含结束索引对应的小节。按顺序指定互不重叠的区间，共演奏两至八遍。使用两个结尾时，第一遍演奏至第一结尾，第二遍从共同部分跳到第二结尾。

使用有限演奏计划播放反复段。源音符按谱面顺序保留。连续小节共用一次 Visit。跳转会截断延音，不会重新触发跳转目标之前的起音。不支持嵌套反复。

[`stageNotationRepeats`](../../../../examples/sdk/notation-melody/repeats.mjs) · [`stage_notation_repeats`](../../../../examples/sdk/notation-melody/repeats.py)

~~~javascript
const part = stageNotationRepeats(source, [[1, 3, 2, 2, 4]]).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 11520, 200000, 10000);
~~~

~~~python
part = stage_notation_repeats(source, [(1, 3, 2, 2, 4)]).copy_bytes()
gates = read_core_visit_note_window(part, "notation-repeat", 0, 11520, 200000, 10000)
~~~

~~~text
repeats.ostf       1  |: 2  [1. 3 :| [2. 4 ] 5
source index       0     1      2        3   4
notation-repeat    1 → 2 → 3 → 2 → 4 → 5
performance tick   0  1920 3840 5760 7680 9600

source = exact SDK notation bytes
repeats = [(start, stop, passes), ...] | [(start, stop, 2, first, after), ...]
common [start, first)   1. [first, stop)   2. [stop, after)
result = ByteSequence   64 measures × 8 passes maximum
SDK.INVALID_ARGUMENT = overlap, invalid bounds or pass count
SDK.UNSUPPORTED_FORMAT = noncanonical score, inconsistent navigation or plan
node examples/sdk/notation-melody/repeats.mjs
python examples/sdk/notation-melody/repeats.py
~~~

<a id="closing-measures-and-barlines"></a>
## 末小节与小节线

对于 SDK 创建的旋律或钢琴谱，从末小节第一拍起指定长度。输入短于完整小节的 240 tick 正整数倍，或输入零恢复完整小节。弱起和末小节必须分开。默认使用终止线。片段和时间线的终点同步更新，音符位置和时长不变。

连音须位于单拍子的完整拍内。若音符或连音超出新终点，编辑将被拒绝。后续编辑保留末小节的长度和小节线。现有乐谱无需迁移。

[`stageNotationEnding`](../../../../examples/sdk/notation-melody/ending.mjs) · [`stage_notation_ending`](../../../../examples/sdk/notation-melody/ending.py)

~~~javascript
const closed = stageNotationEnding(source, 720).copyBytes();
const restored = stageNotationEnding(closed, 0, "regular").copyBytes();
~~~

~~~python
closed = stage_notation_ending(source, 720).copy_bytes()
restored = stage_notation_ending(closed, 0, "regular").copy_bytes()
~~~

~~~text
ending.ostf   5/8 (3+2)   PPQ 480
tick          0       480          1680    2400
1/8           [••]  | [•••][••]  | [•••]  ║
source = exact SDK notation bytes
finalBarTicks / final_bar_ticks = 0 | 240 × k
rightBarline / right_barline = regular | light-light | light-heavy (default)
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid length, barline, overlapping pickup, note or tuplet beyond end
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/ending.mjs
python examples/sdk/notation-melody/ending.py
~~~

<a id="beams-by-beat"></a>
## 按拍分组的符杠

在 3/4 和 4/4 中按四分音符拍，在 6/8、9/8 和 12/8 中按附点四分音符拍连接八分音符和十六分音符。休止符或声部变化会断开符杠。和弦算一个位置。指定不重复的记谱事件 ID，在这些位置前断开。空列表恢复自动分组。Core 演奏音符保持不变。

[`stageNotationBeams`](../../../../examples/sdk/notation-melody/beams.mjs) · [`stage_notation_beams`](../../../../examples/sdk/notation-melody/beams.py)

~~~javascript
const split = stageNotationBeams(source, ["event:n2:0"]).copyBytes();
const auto = stageNotationBeams(split).copyBytes();
~~~

~~~python
split = stage_notation_beams(source, ["event:n2:0"]).copy_bytes()
auto = stage_notation_beams(split).copy_bytes()
~~~

~~~text
beams.ostf      0    120  240  360     480   840   (PPQ 480)
auto            [n0   n1   n2   n3]    [n4    n5]
event:n2:0      [n0   n1] [n2   n3]    [n4    n5]
beamLevel 2     [n0   n1] [n2   n3]          ←n5

source = exact SDK notation score bytes
breakBefore / break_before = 0..4096 distinct event IDs inside automatic groups
result = ByteSequence, OSTF 6.0.0, Notation 1.0.0
SDK.INVALID_ARGUMENT = unknown, duplicate or redundant break
SDK.UNSUPPORTED_FORMAT = noncanonical notation
node examples/sdk/notation-melody/beams.mjs
python examples/sdk/notation-melody/beams.py
~~~

<a id="transposing-instruments"></a>
## 移调乐器

为整个声部设置从记谱音到实音的音程，新设置替换旧设置。音级数和半音数均不含另行指定的八度。已有调号与延音线连接的音符会一并更新，不推断缺失的调号，Core 演奏音符不变。后续音名编辑使用记谱音名和调号。全部设为零可恢复实音记谱。支持指定重升和重降。调号超过七个升号或降号，或需要三重及以上变音记号时会拒绝操作。

[`stageNotationTransposition`](../../../../examples/sdk/notation-melody/transpose.mjs) · [`stage_notation_transposition`](../../../../examples/sdk/notation-melody/transpose.py)

~~~javascript
const bb = stageNotationTransposition(source, -1, -2).copyBytes();
const concert = stageNotationTransposition(bb, 0, 0).copyBytes();
~~~

~~~python
bb = stage_notation_transposition(source, -1, -2).copy_bytes()
concert = stage_notation_transposition(bb, 0, 0).copy_bytes()
~~~

~~~text
transpose.ostf   0     480   960   1440   1920   2400   2880   3360
written          D4    F♯4   A4    B4    ⌒ B4     C5     A4     G4
sounding         C4    E4    G4    A4    ⌒ A4     B♭4    G4     F4
Core MIDI        60    64    67    69─────────    70     67     65

source = exact SDK notation score bytes (<= 1 MiB)
diatonic = -6..6    chromatic = -11..11    octaveChange / octave_change = -2..2 (0)
sounding MIDI = written MIDI + chromatic + 12 × octaveChange
abs(7 × chromatic - 12 × diatonic) <= 7
B♭ = (-1, -2, 0)   E♭ alto = (-5, -9, 0)   B♭ tenor = (-1, -2, -1)
-> ByteSequence
SDK.INVALID_ARGUMENT = unsupported interval, signature or spelling
SDK.UNSUPPORTED_FORMAT = nonmatching score
node examples/sdk/notation-melody/transpose.mjs
python examples/sdk/notation-melody/transpose.py
~~~

<a id="stage-existing-core-midi-event-values"></a>
## 阶段现有核心 MIDI 事件值

使用 Python 语句 `ostf_sdk.core.stage_core_midi_event_values` 读取已保存的控制器道后。 SDK 返回候选人 `ByteSequence` 独立核心数据 6.0.0. ▁主机提供审查分数 SHA-256音轨和剪贴板 IDs, a half-open 源勾选范围, 选定事件 IDs 价值和拟议价值. Python 能力快照将此编辑与读取操作分开列出为 `core-midi-value-staging`.

`changes` 映射稳定事件 IDs 改为: `(before, after)` 整数的Tuples。 调用者限制来源和候选人大小 `max_input_bytes` 并用 `max_checks`. 行动最多可以接受 1024 选中 IDs 财务报告和已审计财务报表 1024 在一个片段中更改。

| 已保存的核心事件类型 | 字段已更改 | Range |
|---|---|---|
| `controlChange` | `value` | 0–127 |
| `programChange` | `program` | 0–127 |
| `pitchBend` | `value14` | 0-16383,以8192为中心 |
| `channelPressure`, `polyPressure` | `value` | 0–127 |

▁只有数字值符被替换 。 事件的位置,频道,顺序,控制器号码,投出和音符链接保持完整. 银行选择值可以作为 CC 值来更改,▁因此在进行这样的编辑时审查相关的程序更改 。 ▁这一行动是针对现有事件进行的。 ▁对路由或注释身份的更改,事件插入和删除,Channel Mode编辑和包更新都有不同的要求.

写入器拒绝编辑超出选择或范围,无效的值,▁stale 字节或旧的值,以及未审查的宣布依赖性的当前扩展. 主办方在保存候选者之前验证同一项目修改. ▁见 [▁无头工作流程和可运行实例](HEADLESS_DAW.ja.md).

<a id="plan-a-playback-frame-block"></a>
## 计划一个回放框块

使用 Python 语句 `ostf_sdk.core.plan_transport_block` 以计算命令的重播跨度,以填充下一个块。 ▁每个跨度都是一对起站架和起站架计数. `TransportBlock` ▁还给出了后方的无声相框计数,下个相框和下个播放旗. 横跨和沉默一起填补了请求的块.

帧使用主机的回放时钟在任何分数重复并跳出后被扩展. ▁为了寻找,提供新的位置。 ▁随着回放的停止,整个块是静默的,光标停留在所提供位置. 播放光标在项目端停止, 任何剩余输出都无动于衷 。 ▁一个半开环圈在到达其终点后会被包裹,包括当终点与块边界相接时. 循环端运行到项目端时或之后的明确起始位置。

▁该方法接受安全的非负整数框架和1至4096年的所需跨度上限. 错误的间隔或输入增加 `SDK.INVALID_ARGUMENT`. 超越了跨度上限 `SDK.RESOURCE_LIMIT` ▁在返回一个部分块之前。 音频 I/O,仪器注释生命周期和DSP状态恢复属于主机.

[日语设计和回放](TRANSPORT.ja.md) · [▁可运行的 Python 固定](../../../../examples/sdk/check_transport_block.py)

<a id="read-the-core-tempo-and-meter-map"></a>
## 读取 Core 节奏和测量图

Python `ostf_sdk.core.read_core_tempo_meter_map(source, max_input_bytes, max_points)` 返回不可移动的 `CoreTempoMeterMap` ▁从独立的5.4.0或 6.0.0 字节。 两次订购的地图都从出自"出自零"开始. ▁每个点在记录的勾点时生效。 ▁两幅地图中的改变时间是独立的.

- `CoreTempoPoint` 暴露出准确的 减少的季度笔记 BPM。 数字和分母为十进制整数字符串,因此所保存的十进制不会成为二进制浮点相近.
- `CoreMeterPoint` 曝光数字组,分母组和可选节拍组. 组分按分母和和和数的相和单位来计量. 仪表变化和组不转换已保存的音符时间戳 。
- ▁该地图包括PPQ和作者的可选持续时间和条码出处. 使用 `read_core_source_frame_positions` 和 `read_core_source_tick_positions` ▁在同一个写出节奏的时钟上进行精确转换。

点数限制将两个地图一起覆盖. API 返回诊断结果后, 返回结果为错误或超限输入 。 ▁对于打包分数,检查OSTFP并传出其原始分数字节. ▁见 [节奏和测量地图指南](TEMPO_METER_MAP.ja.md) 和The [▁可移动固定器](../../../../examples/sdk/check_core_tempo_meter_map.py).

<a id="stage-direct-core-note-edits"></a>
## 阶段直接核心注释编辑

Python `ostf_sdk.core.stage_core_note_edits` 绘制选中的注释 IDs 改为替换 half-open 源选项闸门 `(start, end)` 或 `None` 供删除. 呼叫者通过经过审查的核心 SHA-256,音轨和剪辑 IDs、 授权的注释选择、字节限制和检查预算. 最多一点 64 注释可以选择. 结果是没有应用 `ByteSequence` 6.0.0. 独立核心候选人。

新的闸门必须符合原始 Clip 和任何已保存的时间线持续时间 。 编辑保存了其他Note数据及其作者顺序. ▁无操作返回原字节 。 ▁主机拥有承诺和撤销. 改变的文摘升起 `SDK.STALE_ARTIFACT`中,未选的注释会提高 `SDK.UNRESOLVED_RESOURCE`,且不支持的分数依赖性提高 `SDK.UNSUPPORTED_FORMAT`. 歌词,MIDI事件道,天平,Take Groups,注音和性能计划在编辑前需要自己进行依赖性检查.

[▁无头工作流程](HEADLESS_DAW.ja.md#direct-note-edits) · [▁可运行测试](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="piano-roll-tools"></a>

<a id="piano-roll-tools--python-cli-preview"></a>
## Python CLI 预览

分数工作空间曝光 `tool-describe` 和 `tool-request` 用于谈判阅读和不可改变的请求快照。 其产地 `preview` 和 `apply` 接受有修订约束力的建议 `place-notes`, `edit-note-gates` 和 `edit-midi-event-values`. [业务合同和参考工具](../examples/sdk/tools-editing/README.md#piano-roll-tools)

<a id="managed-project-sync"></a>
### 管理项目同步

Python 开发预览 [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) 显示项目会议、项目查看和订阅,以更新范围背景和一个模拟倒置/重置级别。 [安装了主机和 JS 重放](../examples/sdk/tools-editing/README.md#managed-project-sync). 持久性和独立性 DAWs 继续分开。

<a id="stored-project-sync"></a>
### 存储的工程同步

Python 开发预览 [StoredProjectSession](python/README.md#stored-project-sync-preview) 将有条件的 SQLite 保存和确认的重新装入到项目会议 。 [两次连接和失联反应](../examples/sdk/tools-editing/README.md#stored-project-sync). ▁没有自动合并,处理未保存编辑的崩溃恢复或独立的 DAW 验证.
