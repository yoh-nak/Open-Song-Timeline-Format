<a id="ostf-toolsのマルチプラグイン操作設計"></a>
# OSTF Tools 多格式插件操作设计

[![English](../../../images/nav/lang-en.svg)](../../en/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)



**设计提案。** 调查基于 `develop` 的 `8506af22`。已发布的比较基线为 `ostf-v6.0.0` 与 `sdk-v0.6.0`。下列观察来自开发分支参考实现。公共宿主契约仍处于提案阶段。[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases)

<a id="1-現行実装"></a>
## 1. 当前实现

| 领域 | 当前进展 |
| --- | --- |
| Tool 发现与编辑请求 | C++ 头文件提供公共 VST3 IID 与提案传输。宿主确认选区及能力，管理采纳的编辑和撤销。[编辑配置](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) |
| 读值与核对 | TypeScript 和 Python 解析 Parameter Catalog 修订 1，涵盖数值、布尔、选项、范围、单位、带出处的语义 ID、当前值、权限及项目和目录修订。[参数目录](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) |
| 原生插件操作 | Windows 参考试验核对 VST3、CLAP 公开增益的即时编辑、读回、音频、撤销及块内阶跃。CLAP 也实测布尔和选项写入。范围限于各用例的插件与操作。[参考试验](../examples/sdk/tools-editing/README.md) |
| 持久化与同步 | 两套 SDK 核验 OSTFP 已有设备阶跃点替换。另有实时 VST3 Tool 提案、竞争后重新提交及提交和撤销后两个已打开 Tool 的刷新试验。[Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) |
| AI 与外部应用 | 参考实现通过本地 JSON 管道及 MCP 公开即时操作、结果查询、撤销及部分定时渲染。AI 连接、委托和断开另有契约。按自然语言意图选择参数及面向独立 DAW 的通用连接仍是提案。[AI 连接草案](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) · [MCP 参考](../../../../examples/sdk/tools-editing/parameter_mcp.py) |

后续 macOS 参考试验在 AudioToolbox 的 Apple Multichannel Mixer 上核验查询和编辑输出增益、向新实例重新应用及撤销。离线重放样本与编辑后相同，撤销恢复初值。仅加载原生状态未恢复保存时的增益。独立 DAW、第三方 AU、AAX 和通用宿主 API 尚未验证。SDK 的 VST3 Tool ABI 传输 OSTF 编辑提案；普通乐器及效果器参数由宿主经各自原生 API 取得。[macOS 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

<a id="2-共通仕様とアダプターの境界"></a>
## 2. 公共契约与适配器的边界

AU 定时试验中，已保存的 25% 增益点对应样本 375，苹果混音器接受调度。PCM 首次变化在样本 376；从 1536 到结束连续匹配 25% 的预期波形。目录即时写入和逐样本阶跃播放分别验证。[macOS 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

```mermaid
flowchart LR
    Client["DAW UI / 外部アプリ / AI"] -->|"許可された照会・提案"| Core["OSTF Tools 共通契約<br/>カタログ・値・権限・結果"]
    Core --> Host["DAWホスト<br/>対象解決・確定・Undo"]
    Host --> V["VST3"]
    Host --> U["AU"]
    Host --> A["AAX<br/>利用条件の確認後"]
    Host --> C["CLAP"]
    Host --> D["Portable DSP<br/>明示的に選択した処理"]
```

宿主用稳定的轨道和设备 ID 解析已加载实例。客户端收到已授权的 `projectId`、`instanceId`、标识提示、操作及参数目录。厂商 ID 保存在格式命名空间内。不能仅凭厂商名、显示名或旋钮顺序操作另一实例。复合地址与 64 位 ID 均按不透明字符串往返。

VST3 与 CLAP 测试适配器在同一参数目录中提供线性增益说明、语义 ID 及来源。客户端搜索获准视图，用返回的 ID 和单位生成编辑提案。此语义 ID 属于测试映射，新增共享词汇需单独设计。[原生重放](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

订阅客户端可读取目录增量。宿主将可见参数、值及权限与该连接的上一视图对比。即使 Project Sync 修订不变，也可检测 VST3 与 CLAP 更名。替换订阅或断开会结束旧连接访问。[元数据重扫重放](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

| 目录信息 | 方针 |
| --- | --- |
| ID、名称、说明及语义 | 复用修订 1 并标明语义来源，以原生 ID 处理厂商特有参数。用实际用例确认 EQ、压缩、混响、延迟和乐器含义，再加入共享词汇。 |
| 类型、当前值、范围、单位及选项 | 使用数值、布尔值和稳定的选项 ID。只用确认明确对应的单位计算。显示字符串用于界面，不用于推断值或单位。 |
| 转换 | 只在适用处复用修订 1 的线性转换。适配器负责对数、非线性和枚举转换及读回。结果显示实际值和转换精度。 |
| 操作能力 | 分别查询读取、即时写入、写入时间轴、块内定时、调制及状态恢复。先用现有权限和操作协商。若粒度等信息无法纳入现有严格目录，则使用独立版本化契约。 |

<a id="共通契約をどこまで定めるか"></a>
### 公共契约涵盖哪些职责

| 层 | 共同职责 |
| --- | --- |
| OSTF Tools Core | 定义目录、操作能力与版本、提案判定和提交结果。以现有 TypeScript/Python 校验作为共同入口。 |
| 宿主 | 管理项目目标、用户和连接权限、确认、撤销、保存及 Project Sync 发布顺序。 |
| 格式适配器 | 处理原生 ID、值转换、插件限制、执行线程、变更通知、读回和恢复。按实例计算可执行操作。 |
| 客户端连接 | DAW 界面、外部应用、AI 调用同一宿主操作。本地管道和 MCP 是连接示例。不能按连接方式推断插件权限。 |

公共接口的值附带类型和单位。将 `% wet`、`dB` 与归一化值视为不同域，厂商旋钮仍可通过原 ID 查询。语义 ID 需要说明目标与效果的文档或实测。语义未经确认时，用户可明确指定参数 ID 和值。范围、选项或权限变化后重新读取目录。原生状态继续走既有保存路径，公开值清单无法重建完整插件状态。

<a id="3-各形式で見込める範囲と制約"></a>
## 3. 各格式的预期支持范围与限制

| 格式 | 原生支持候选 | SDK 与实现条件 |
| --- | --- | --- |
| VST3 | 从 `IEditController` 取得 ParamID、归一化值、显示值和标记，并向处理器发送变更队列。仅在公开元数据与转换已知的范围内统一。Windows 已核验相应数值操作。 | 根据所引许可，Steinberg SDK 自 3.8 起使用 MIT。核对所选版本和商标条件。现有 OSTF IID 契约继续保留。[参数与自动化](https://steinbergmedia.github.io/vst3_dev_portal/pages/Technical%2BDocumentation/Parameters%2BAutomation/Index.html) · [Steinberg 许可](https://steinbergmedia.github.io/vst3_dev_portal/pages/VST%2B3%2BLicensing/VST3%2BLicense) |
| CLAP | 从 `clap.params` 取得 ID、原始值、范围及标记。处理中用事件，处理外按条件用 `flush`。存在 `clap.state` 时可保存和恢复状态。重扫反映到目录修订。 | 官方头文件使用 MIT。运行时检查扩展、线程和目标粒度。Windows 已验证范围见第 1 节。[参数](https://github.com/free-audio/clap/blob/main/include/clap/ext/params.h) · [状态](https://github.com/free-audio/clap/blob/main/include/clap/ext/state.h) · [许可](https://github.com/free-audio/clap/blob/main/LICENSE) |
| AU | AudioToolbox C API 操作标准混音器输出增益。另一个 AUv3 参考单元核验了 `AUAudioUnit.parameterTree` 64 位 ID、即时编辑与撤销、`fullStateForDocument` 保存与重开，以及离线阶跃和线性斜坡。第三方 AU 和动态重构尚未验证。 | 使用 macOS 和 Xcode macOS SDK。苹果也有 iOS 宿主示例。分别核对目标 OS、AU 世代、签名及分发条件。[Apple 宿主示例](https://developer.apple.com/documentation/audiotoolbox/incorporating-audio-effects-and-instruments) · [AUv3 迁移](https://developer.apple.com/documentation/audiotoolbox/migrating-your-audio-unit-host-to-the-auv3-api) · [Apple 条款](https://developer.apple.com/support/terms/) |
| AAX | 若确认 Avid 允许的宿主侧接入，再考虑公开参数、变更通知与状态恢复。独立 DAW 内的加载、查询和编辑仍不支持。 | 调查的公开页面介绍插件开发 SDK，要求注册及商业点击协议。Pro Tools Developer 验证需 iLok 许可，常规版使用的分发插件需 PACE 签名。该页未确认独立宿主 SDK、授权或分发权，须向 Avid 核实。[Avid AAX SDK](https://developer.avid.com/aax/) |

AUv3 公开资料描述 macOS、iOS、tvOS 扩展；此处 OSTF 参考结果仅涵盖 macOS。分别在所用 Xcode 兼容表核对构建和运行环境，并按 Apple SDK 条款和分发路径操作。Avid 单独协议提供的 Pro Tools Scripting SDK 能力不能证明独立 DAW 有权或能够加载 AAX。[AU 支持系统](https://developer.apple.com/documentation/AudioUnit) · [Xcode 兼容表](https://developer.apple.com/xcode/system-requirements/) · [Avid Scripting SDK](https://developer.avid.com/scripting/)

<a id="4-ai外部アプリ共通の操作入口"></a>
## 4. AI 与外部应用共用的操作入口

下方名称是宿主操作示例，是否加入现有 SDK 将在实现阶段决定。

1. 用 `listInstances` 获取乐曲与轨道上的已授权目标，通过 `readCatalog` 查询当前类型、语义与获准操作。
2. `previewChange` 复用 `set-typed-plugin-parameter`，校验 `projectId`、`instanceId`、`projectRevision`、`catalogRevision`、`parameterId`、`before`、`after` 和数值单位。显示的理由与操作数据分开。权限失效或目标改变时拒绝旧提案。
3. `applyChange` 由宿主接收已确认提案，并在提交前再次核对权限、修订和原生值。适配器将值传给处理线程。初始范围是单次即时数值编辑。写入后读回成功，才返回提交修订与撤销 ID。
4. 返回 `applied`、`unchanged`、`denied`、`unsupported`、`stale`、`invalid-value` 或 `native-failure` 等机器可读代码。若失败后无法恢复且值未确定，报告状态未知并重新查询实例。重试时校验请求 ID 与输入，防止重复应用。
5. `undoChange` 调用宿主撤销，检查目标修订及其他手动编辑。宿主事先确认恢复能力，仅发布能够完整恢复的范围。

在确认界面显示所选实例、当前值与提议值、理由及所依据的语义 ID。宿主逐目标确认并在提交前复核。结果包含读回的实际值。已应用但未收到响应时，在同一连接查询回执。若读回或恢复失败导致状态未知，报告后暂停新编辑并重新打开目标。初期一项提案仅改一个参数，跨插件批量提交另作独立能力。

例如“减少混响”，只有当实例和公开 Wet 参数均唯一确定时才显示从 30% 到 20% 的提案。缺少匹配语义或单位则返回 `unsupported`，存在多个候选则确认目标。“让合成器更饱满”或“加强贝司起音”也须确认参数与意图相符。对外 AI 发送由 AI 连接管理，插件参数读取与更改权限相互独立。

<a id="別プロセスから即時変更を再現する"></a>
### 从独立进程重放即时编辑

本地 JSON 管道参考实现每行 UTF-8 JSON 对应一个请求。`describe` 返回操作及请求架构。宿主按连接管理读写范围，并负责确认及原生操作。独立宿主可从以下最小往返开始。

| 操作 | 客户端输入 | 宿主观测结果 |
| --- | --- | --- |
| `list-instances` / `read-catalog` | 列表请求或名单上的 `instanceId` | 公开目录和当前值，未授权实例返回 `null`。 |
| `preview-change` | `instanceId` 与带类型的提案 JSON 字符串 | 目标和修订匹配返回 `checked`；预览不写入，也不触发确认。 |
| `apply-change` | 同一预览提案及连接内重试使用的 `requestId` | 宿主确认与原生读回后返回 `applied`、项目修订及实际值。同一请求重试不重复确认或写入。 |
| `read-change-receipt` | 同一个 `instanceId` 和 `requestId` | 已提交的 Apply 或撤销结果。对不同目标查询同一 ID 返回 `not-found`。 |
| `undo-change` | `instanceId`、提交后的 `projectRevision` 及撤销专用 `requestId` | 核对当前授权及修订，返回原值和新修订。未收到响应可重新提交原修订及请求 ID。其他目标没有可用撤销时返回 `no-undo`。 |

Windows 上独立 Python 客户端与参考宿主通过原生 VST3、CLAP 核对该顺序。每个目标仅确认和写入两次，即 Apply 和撤销，并恢复原生状态。AUv3 同流程在确认前和客户端退出后比较两个实例的 PCM。增益地址以十进制字符串往返。[管道重放](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [AUv3 PCM 比较](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

受管理客户端在确认期间退出时，参考宿主撤销该连接，并结束回复循环，避免写入已退出的进程。VST3 和 CLAP 测试确认没有生成提交回执或更改原生状态。

验证器用 `--host-adapter` 启动另一宿主。用仅含两个目标的测试项目检查目录、错误目标拒绝、Apply、撤销与重试。百分比增益按 `gain.linearMultiplier` 或指定公开 ID 查找。以宿主观测核对 PCM 与保存、恢复状态。[运行方法](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

独立 JavaScript 测试宿主用 TypeScript SDK 校验目录和提案，管理修订、撤销及重试结果。Python 检查器向公开 ID 不同的两个设备发出修改，宿主核对应用和撤销后的 Float32 PCM。各设备写入两次。此用例运行软件增益，无需启动 DAW 或原生插件。[JavaScript 测试宿主](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs)

保存测试先将下一修订写入测试 JSON，再返回 Apply 或撤销结果。重启后可重现已保存增益及 PCM。结果查询和撤销历史按连接管理，不继承前一连接。保存失败保持修订及增益。这是测试宿主契约，DAW 存储须单独核验。[重启重放](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

外部重启适配器用 `--checkpoint PATH` 接收专用保存位置，重开接受 `--reopen`。测试项目公开 `lead`、`backing`，初始增益分别为 75% 和 50%。从目录读取公开增益 ID、项目 ID 和修订。PCM 输入分别为 `[0.5, -0.25, 0.125, 0]` 与 `[-0.5, 0.125, 0, 0.25]`。宿主将各四个实测样本作为带 `OSTF_PCM ` 前缀的 JSON 行写入 stderr，包含 `phase`（`open`、`apply-change`、`undo-change`）、`revision` 和以两 ID 为键的 `pcm` 数组。父目录不存在时返回测试用 `checkpoint-failed`。适配器决定存储格式。

AUv3 适配器的两个设备均使用 `[0.5, -0.25, 0.125, -0.5]`，将插件状态打包至 OSTFP 并写入 SQLite。每次重开时 Project Sync 使用新标识及修订 1，存储修订继续保留。旧连接提案因目标不符而被拒。测试确认保存失败保留初值，且撤销逐字节恢复之前的 OSTFP。[AUv3 重启适配器](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py)

Windows VST3、CLAP 参考适配器使用同一 OSTFP 保存路径。`--vst3-clap-fixture` 观测行的 `pcm.lead` 为 VST3 单声道，`pcm.backing` 为 CLAP 左右声道。探针保留以首样本核对的既有响应，并通过 `render-pcm` 返回每声道四个样本。[VST3 与 CLAP 重启适配器](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

指定 `--evidence` 与 `--host-build` 时，所有检查通过后才写新 JSON。包括五阶段请求与响应、实测 PCM、可执行文件及指定输入的 SHA-256，以及退出后读取的保存文件摘要。原生适配器在 `OSTF_SAVED ` 行报告 SQLite 内部 OSTFP 标识。验证器将它与存储文件标识分开，并比较重开与撤销后的 OSTFP 标识。不记录文件内容或命令行。[输出证据](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

用 `--verify-evidence FILE` 离线核验，无需启动宿主。根据已记录目录重建每个变更请求，核对五阶段请求与响应、修订、PCM 和记录的 OSTFP 标识。若有原始可执行文件或模块，用原标签传入 `--identify LABEL FILE` 核对实际文件。运行来源应与 CI 日志或宿主记录对照。

<a id="時刻を指定する操作の公開"></a>
### 公开定时操作

当前参考管道和 MCP 的 `describe` 发布带类型的即时编辑。支持的宿主可将已保存阶跃点连接到保存路径。AUv3 已验证的离线线性斜坡需在宿主签发块上单独协商。目录中的 `automate` 本身不足以确定外部客户端是否能访问块或使用斜坡。[线性斜坡运行契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

宿主为连接启用定时时，JSON 管道 `read-timed-offer` 和 MCP 的 `ostf_read_timed_offer` 返回操作、参数、块 ID、采样率及帧数。仅返回同时允许读取和自动化的参数。同连接经 `preview-timed-render` 和 `render-timed` 核验提案，获批且复查通过后只离线渲染一次。其他连接、过期块或确认期间撤销的权限均遭拒。参考路径返回一块 PCM；实际 DAW 播放与已保存自动化需单独接入和核验。

| 格式 | 由独立 MCP 进程核验的操作 | 验证范围 |
| --- | --- | --- |
| VST3 | 阶跃 | Windows，48 kHz，4 帧单声道。帧 1、3 的输出以及保持的 25% 增益。 |
| CLAP | 阶跃 | Windows，48 kHz，4 帧立体声。双声道帧 1、3 输出及保持的 25% 增益。 |
| AUv3 | 线性斜坡 | macOS，48 kHz，512 帧单声道。确认后的 PCM、另一实例与重放被拒。 |
| AAX | 未实现、未验证 | Avid 公开列表分别说明 AAX 插件开发和 Pro Tools 脚本。调查未找到可证明独立宿主集成条件的公开资料。 |

[VST3 与 CLAP 重放](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [AUv3 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [Avid SDK 列表](https://developer.avid.com/audio/)

MCP 渲染响应通过 `audioFormat` 提供采样率、帧数、声道数及 PCM 排列。CLAP 参考插件为 `planar`，声道 0 的四样本后接声道 1 的四样本。样本数或数值不符合格式时宿主返回错误。[PCM 响应契约](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery)

参考管道每个响应小于 128 KiB。返回 1 秒 48 kHz 立体声时提供临时音频 ID、格式、长度和 SHA-256；同连接依次读取不超过 16 KiB 的范围，合并后核对哈希。若丢失渲染响应，可在同连接用原块 ID 查询音频 ID。其他连接及失效 ID 被拒。重试范围读取返回同样字节，不增加渲染次数。[分块获取和响应恢复](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit)

<a id="5-portable-dspとの関係"></a>
## 5. 与 Portable DSP 的关系

Portable DSP 独立处理音频。宿主可将支持的节点目录作为独立目标公开。原插件不可用时，提供对比试听、候选节点、参数对应与未迁移项，由用户选定后才应用其他处理。保留原始状态及引用，同名同单位不保证同音色。也可使用已有渲染或冻结音频来保留原声。[独立 Portable DSP](../sdk/portable-dsp/README.md)

OSTF Tools 参考宿主接入独立 C ABI 固定增益。Windows 的独立 MCP 进程渲染 48 kHz 立体声 48000 帧，确认两个声道在绝对帧 1 和 47997 改变增益。取消原响应后查询音频 ID，按 SHA-256 核对交错的 768000 字节。宿主适配器按阶跃位置分段并签发 ID。固定增益 C ABI 可继续独立使用。[MCP 重放](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [固定增益 C ABI 示例](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain.py)

独立 C++ 示例 `GainTimeline` 和 `GainSmoother` 可处理线性斜坡。OSTF Tools 的起始帧仍使用原增益，宿主把首个变化推迟一帧。例如从 OSTF 帧 508 起、长度 8 的斜坡，在 Portable DSP 从帧 509 插值并在 516 达到目标。Windows MCP 测试取消响应后核对全部 768000 个立体声字节，含后一斜坡从前一斜坡终帧开始的情形。[独立斜坡示例](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp)

C ABI 也提供按流划分且保有 C++ `GainSmoother` 的句柄。创建时传入声道数、最大块宽、最大事件数；处理使用预分配事件区。C ABI 采用 Portable DSP 帧规则，参考宿主负责换算 OSTF 起始帧。Windows 已在新旧库运行固定增益，并在新库解析新增斜坡符号。[C ABI 声明](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

<a id="6-移行実装順"></a>
## 6. 迁移与实现顺序

即时增益共用试验查询两个已授权实例，将所选增益改为 25% 后撤销。各适配器映射原生 ID，客户端使用公开目录中的 ID。向另一实例发送同一提案会被拒，重发同一请求返回已提交结果。Windows VST3、CLAP 与 macOS AUv3 共用流程。[重放步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [共用客户端测试](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py)

| 阶段 | 变更范围与验证 |
| --- | --- |
| 1. 公共最小入口 | 复用 Parameter Catalog 修订 1 与带类型提案，将查询、协商、即时数值编辑、读回、撤销通过适配器统一。将相同 TypeScript/Python 请求交给 Windows 原生 VST3、CLAP，核对非公开 ID、权限不足、旧修订、舍入、手动编辑竞争、重试及撤销。低至中成本。下一步识别现有实时参考用例可共用的回调边界。 |
| 2. 实现兼容性 | 保留当前 VST3 Tool IID、提案修订、已保存自动化及 Project Sync 测试。公共契约无需迁移 Core 或 OSTFP。宿主可保存原生状态时使用现有 Production 与素材机制；目录与授权作为运行时信息。 |
| 3. 扩大支持范围 | 分别验证选项、布尔、已保存点插入与替换、块内事件和状态恢复。在 macOS 实插件上核验 AU 枚举、修改、恢复及树更新。AAX 依据从 Avid 确认的条件决定设计。中至高成本。 |
| 4. 外部连接 | 设计可选适配器，以同一宿主契约接入外部应用及 AI。MCP、REST 为候选。验证项目及操作授权、用户确认、重试与断开恢复。中等成本。 |

阶段 1 的即时增益已有参考实现。下一步用 `--host-adapter`，在独立 DAW 测试项目中重放同一请求序列。比较目标及另一实例的读回、PCM、变更后保存与重启、撤销和重试。采集外部 DAW 证据需要宿主测试适配器和运行环境。阶段 4 也已有本地 MCP 与 JSON 管道参考。采用网络连接时，另行验证连接和项目授权对应关系、撤销授权，以及各断开时点的提交结果。

按格式记录适配器和插件组合、目标 OS、支持操作、读回精度、保存与重开、实测范围。在不同宿主用同一插件，与在不同插件上重放同一公共步骤，是两种独立的一致性测试。
