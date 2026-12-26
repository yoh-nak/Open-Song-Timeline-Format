<a id="ostf-sdkの機能別公開api設計"></a>
# OSTF SDK 功能 API 架构

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/API_ARCHITECTURE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/API_ARCHITECTURE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/API_ARCHITECTURE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](API_ARCHITECTURE.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/API_ARCHITECTURE.ja.md)



SDK 1.0 设计提案。第一步将各功能组链接到现有公开声明和示例。稳定化以语言、操作、输入版本和运行环境的组合为单位。

分发检查从已安装的 npm 包和 wheel 导入 Core、Conversion、Rendering、Audio Analysis、Plugin、Tools、Validation 和 Generation，并验证每个运行时导出都引用根入口中的同一个值。Audio Processing 使用独立的 Portable DSP C++ 和 C ABI 入口，另行验证。

<a id="現在の入口と10の候補"></a>
## 现有入口和 1.0 候选

| 分组 | 可用入口及覆盖 | 稳定化方向 | 未来候选 |
| --- | --- | --- | --- |
| [Core](reference/python/archive.md#open_project) | `openProject` / `open_project`、按范围读取音符、MIDI 事件、歌词和有限 Visit，以及限定编辑 | 原字节保留、Core、Lite 和 OSTFP 读取、ID 与 tick 及已验证编辑契约 | 扩展文档及编辑操作 |
| [Conversion](API_REFERENCE.md#core-to-lite-result) | Lite 转换、从 5.4 迁移到 6.0，以及有限范围的 MusicXML 起始速度和反复导入 | Lite 转换、版本迁移与诊断、起始速度及 Python 反复导入 | MIDI 文件双向转换、通用 MusicXML 转换、SVP 导出和 DAWproject |
| [Rendering](reference/python/audio.md#render_portable_dsp_serial) | `renderPortableDspSerial` / `render_portable_dsp_serial` 可将受支持的图渲染为 PCM，并提供 WAV 示例。 | 已验证的图、PCM 与 CLI 契约 | 乐谱 PDF 与图像、整曲渲染和导出 |
| [音频分析](../../../../examples/sdk/pcm-depth/compare.py) | PCM 比较与 WAV 帧和一致性检查 | PCM 指标和诊断 | 音高、音符、和弦、节奏估计与分轨特征 |
| [音频处理](portable-dsp/README.md) | 独立的 Portable DSP C++ 与 C ABI，包括增益、滤波和动态处理 | 缓冲区、单位、句柄生命周期和已测处理的兼容性 | 时间拉伸、音高处理与音轨分离 |
| [Plugin](reference/python/tools.md#parse_draft_tool_parameter_catalog) | `parseDraftToolParameterCatalog` / `parse_draft_tool_parameter_catalog`。参考宿主验证了 VST3、CLAP 和 AUv3 的参数操作及状态保存。 | 保留现有 API。根据独立宿主证据逐格式稳定化。 | 统一通用加载和状态恢复，并支持外部 AUv3 插件。AAX 不在范围内。 |
| [Tools](../examples/sdk/tools-editing/README.md) | 能力协商、目标和修订核对、提案、应用、撤销、同步及批量混音草案 | 保留编辑契约。通过独立宿主证据逐项稳定同步和操作。 | 扩展操作和标准化宿主能力 |
| [Validation](reference/python/archive.md#validate_ostfp) | `validateOstfp` / `validate_ostfp`、Core 引用和结构检查、`describeCapabilities` / `describe_capabilities` | 诊断代码、位置、已检查和待检查范围 | 更多格式和转换规则语义验证 |
| [生成](reference/python/generation.md#generate_harmony) | 离线和声、旋律、贝斯、节奏和乐句候选及外部 Provider 契约 | 候选与采用的边界及已验证的 Provider 契约 | 扩展约束、素材和分析输入 |

TypeScript 的 SDK 0.13.0 提供根入口、功能子路径和 SQLite 子路径。Python 提供 `ostf_sdk.__all__` 和按功能划分的模块。能力声明列出支持的操作及限制。Rust 和 C++ 格式 SDK 处于预览阶段，可通过公开函数和头文件执行已支持的读取和检查。Portable DSP 的 C ABI 提供 DSP 操作，并有独立的 ABI 版本。SDK、OSTF 规范和 ABI 分别管理版本。 [公开API指数](PUBLIC_API_INDEX.md) · [应对范围](../../../../sdk/SCOPE.json) · [Rust](rust/README.md) · [C++](cpp/README.md) · [Portable DSP C ABI](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [SDK 0.13.0](../docs/releases/SDK-0.13.0.md) · [公开照记录](../../../releases/receipts/SDK-0.13.0.json)

支持范围表按语言列出九项候选操作的输入范围与公开 API。1.0 候选版须针对各操作和运行时核对从该提交构建的分发包。 [SDK 1.0 稳定性候选操作列表](../docs/SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope) · [SDK 接收范围](../../../../sdk/SCOPE.json)

发布的 SDK 0.15.0 在 Windows、Ubuntu 和 macOS 上通过了九项候选操作测试，使用 Node.js 22.0.0 和 Python 3.11.0。Portable DSP C ABI 1 在各环境均提供 66 个函数和 37 个功能 ID。可选的 SQLite 存储在 Node.js 22 系列中需要 22.13 或以上版本，并且需要 node:sqlite。 [公开验证报告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json)

C++、Rust 格式读取器以及 OSTF Tools 和插件集成仍处于预览阶段。Portable DSP 的 C ABI 按操作系统、库构建和 ABI 版本独立于 OSTF 文档 SDK 验证。

<a id="sdk-1-0-evidence"></a>

<a id="安定化候補の検証記録"></a>
## 稳定化候选的验证记录

SDK 0.13.0 的发布提交在 Windows、Ubuntu 和 macOS 上通过分发验证，其中包括 Implementation Profile 的 offer 和能力声明。MusicXML 开头速度导入通过独立 offer 描述支持的输入和操作范围。表中的结果作为对比 1.0 候选版的基准。 [公开照记录](../../../releases/receipts/SDK-0.13.0.json)

| 分组 | 已验证范围 | 待验证条件 |
| --- | --- | --- |
| Core | 读取并保留 5.4 和 6.0 原始字节，读取音符、歌词、MIDI 事件和有限 Visit。两种已安装 SDK 均验证了源 tick 到帧的转换。 | SDK 0.13.0 的同一提交通过了三个环境的分发验证。应验证 1.0 候选版对应的提交，并分别测试 DAW 的读取和保存。 |
| Conversion | 核对了 Lite 转换以及携带媒体从 5.4 迁移到 6.0。MusicXML 的开头速度和反复结果在三个分发环境中一致，并在 Windows 最低支持运行时上得到相同结果。 | 在参考实现支持范围内比较 MusicXML 速度和反复的播放与保存。 |
| Rendering | 在支持的串行 DSP 图上核对 PCM 输出以及无效输入诊断。 | 为各处理环境指定图版本、PCM 格式和误差容限。 |
| 音频分析 | 核对 PCM16 和 PCM24 比较中的帧数与误差。 | 在各环境核对支持的 PCM 输入和拒绝条件。 |
| 音频处理 | 独立的客户端程序通过 Portable DSP C ABI 处理了 WAV。在 Windows x64 上，使用 C 可执行文件验证了 SDK 0.12.0 与 0.13.0 的 DLL 兼容性。 | 在各目标系统加载已安装的库，并检查 PCM 输出与 ABI 兼容性。 |
| Plugin | 参考宿主验证了 VST3 和 CLAP 状态保存及受支持的 AUv3 操作。 | 在独立宿主验证实例发现、参数生效和重新加载。 |
| Tools | 在 Windows 上，已发布 npm 包和 wheel 配合参考宿主及原生 VST3 测试模块，核对了 Project Sync 的 11 个阶段和 7 个 OSTFP 文件。 | 在独立 DAW 中执行同样的操作，并核对显示、保存、撤销和向其他工具发出的通知。 |
| Validation | 通过已安装的 CLI 检查 Core 和 OSTFP 的版本、引用和摘要不一致。 | 关联候选模式与 SDK 检查，并核对拒绝代码和输入位置。 |
| 生成 | 在隔离安装中执行了离线和声、乐句等候选生成。 | 核对受支持的拍号、约束和候选采用流程。逐个验证外部 Provider 连接。 |

即使 SDK 包的能力声明一致，也应通过独立 DAW 自身生成的记录核对保存、重新加载和撤销。 [分发验证说明](../docs/RELEASE_POLICY.ja.md) · [独立 DAW 验证说明](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision) · [SDK 相应表](../docs/SDK_COVERAGE_PLAN.md)

SDK 0.13.0 包含限定范围的 MusicXML 开头速度导入、Python 反复导入和 Lite 转换报告。Implementation Profile 声明 MusicXML 开头速度导入。反复导入可通过 Python 公开 API 调用。范围表记录首次发布版本以及哪些 MusicXML 操作有能力 ID。 [SDK 接收范围](../../../../sdk/SCOPE.json)

<a id="released-api-compatibility"></a>

<a id="正式配布の公開名を照合する"></a>
### 与正式发布包核对公开名称

按发布记录中的 SHA-256 验证本地保存的正式 npm 归档和 wheel，再与隔离安装的候选版比较。SDK 0.12.0 的检查涵盖 npm 根入口和 SQLite 入口、JavaScript 运行时名称、TypeScript 声明及 Python 公开名称。JSON 报告记录新增的入口和名称。签名、行为和支持的环境由各操作的测试验证。 [SDK 0.12.0 分发记录](../../../releases/receipts/SDK-0.12.0.json)

Python 检查会比较位置参数顺序、关键字名称、参数种类和可选性。数值、字符串、布尔值、字节串、None 以及包含这些值的元组均比较默认值和类型。JSON 报告记录核对数量和无法自动比较的参数。各操作的测试覆盖类型注解与行为。

对于 Python 公开类，兼容性比较涵盖 SDK 实现的公开方法，检查实例方法、类方法与静态方法的绑定以及调用者传入的参数。属性和运算符遵循各自的契约。

实时音频 Comp 的参数默认值必须与各版本 SDK 中的省略标记为同一对象。加权选择测试确认省略抽样值时回退到已保存的 Comp，并拒绝显式传入的 None。

使用正式版和候选版的 npm 根入口，对同一份 TypeScript 调用代码进行严格类型检查。代码打开独立 Core 文件和 OSTFP 项目，并将独立 Core 文件封装为 OSTFP。运行检查确认三条路径返回同一个音符，且封装后的歌曲文件保留原始字节。

除 TypeScript 公开名称和使用示例外，检查还会将 npm 包中的类型声明文件与已发布版本进行比较。统一换行符后，将修改、删除和新增文件的路径写入兼容性报告，供兼容性审查使用。

检查 TypeScript 改动时，同时查看声明文件清单以及各入口的改动名称和前后 SHA-256。通过文件差异和使用方类型检查核对声明所引用类型的间接改动。

对于包含 SDK 0.13.0 所新增分组入口的发布版，同一份 TypeScript 使用示例分别从两个安装中导入 Core、Conversion、Tools 和 Validation。它通过 Project Sync 接收应用了 MusicXML 开头速度的 Score，将其打包为 OSTFP 并验证内容。

对于包含 Core 5.4 文件的 OSTFP，检查编辑范围，更改指定音符的力度并重新打开编辑后的归档。验证原始归档保持完整，且只有指定的值发生变化。分别确认使用原归档标识或仍要求原力度值的请求均被拒绝。

SQLite 检查先用一个版本保存已编辑的 OSTFP 并关闭连接，再用另一个版本重新读取。正式版与候选版双向验证保存回执、拒绝针对过期修订的写入，以及按原始字节恢复。运行检查需要支持 node:sqlite 的 Node.js。

比较正式版与候选版时，同时验证用 npm 保存并用 wheel 读取，以及反向流程。Python 在独立进程中打开 SQLite，因此验证使用磁盘上保留的字节和保存回执。

为了模拟保存应答丢失，写入进程在 SQLite 提交后立即退出。另一进程根据保存前保留的操作 ID、修订号和字节标识查询保存回执。重试返回原先已保存的修订号。

```text
node tools/check_sdk_release_api.mjs TYPESCRIPT_JS PYTHON RELEASE_RECEIPT ASSETS INSTALLED_NPM_PACKAGE INSTALLED_PYTHON_SITE [RELEASED_INSTALLED_NPM_PACKAGE [CANDIDATE_DISTRIBUTION_DIRECTORY]]
```

安装 SDK 0.13.0 的 npm 包及其依赖，并将已安装的发布版包路径作为最后一个参数传入。检查器会将已安装的 SDK 文件与发布归档核对。它检查 JavaScript 和 TypeScript 的分组入口，也比较已发布 wheel 中各 Python 模块的公开名称和调用签名。

Ubuntu 分发作业按照发布记录核对 SDK 0.15.0 的 npm 包和 wheel 的散列，再与隔离安装的候选版比较。结果保存到分发证据文件 `released-api-compatibility.json` 。

从 SDK 0.13 开始作为比较基线的报告会核对八个功能入口的公开名称、各组的 Python 调用签名、TypeScript 声明数量及变更路径。

稳定候选的声明或调用形式发生变化时，在对应表的 `reviewedChanges` 中记录操作 ID、语言、导出名称以及发布版和候选版的 SHA-256。各记录通过 `reason` 给出兼容性依据，并通过 `evidence` 提供验证参考。分发检查拒绝未审查的变更以及重复或不匹配的记录，同时核对公开名称、Python 调用兼容性和调用方行为。 [SDK 接收范围](../../../../sdk/SCOPE.json)

若要将基准版尚未收录的 TypeScript API 纳入稳定性候选，请在相应操作的 `introducedTypeScript` 中记录名称。分发验证检查基准版之后是否在公开根入口与功能入口都新增了该 API，且两处的候选声明 SHA-256 一致。 [SDK 接收范围](../../../../sdk/SCOPE.json)

TypeScript 兼容性报告会区分声明本身的变化与它引用的已分发类型的变化。例如，收窄旋律允许的拍号，既会影响直接使用该类型的生成函数，也会影响经由其他音乐数据类型引用它的乐句生成等公开函数。

报告为每项稳定性候选操作记录公开 TypeScript 声明以及 Python 参数名称、种类和默认值的指纹。它核对根入口与功能入口的契约，并指出变化的操作和公开名称。结合差异与调用示例判断类型变化对现有调用的影响。

指定候选版分发目录后，检查器将已安装文件与 npm 和 wheel 的内容核对，并记录候选提交和两个 SHA-256。分发汇总会拒绝与候选版验证记录不一致的兼容性报告。

TypeScript 读取器返回 `OpenedOstfp` 可以作为 `OstfpInspection` 。检查音频帧或侧链时，请保留读取结果的推断类型。Python 构造函数继续接受原有的位置参数。

<a id="installed-functional-api-groups"></a>

<a id="機能別入口の配布検査"></a>
### 检查安装后的分组入口

在安装后的 JavaScript 和 Python 包中，检查各组的公开名称是否与包根入口指向同一对象。对 TypeScript，还会检查各组的公开声明（包括仅类型导出）是否与根入口引用同一声明。

Python API 分组逐组核对 wheel 和源码中的 `__all__` 。检查会报告 wheel 缺少的源码公开名称，以及仅出现在 wheel 中的名称。Python 0.12.0 正式版的比较范围是根入口的公开 API。分组入口在此后加入。

对于 TypeScript，检查同样逐组比对源码和发行包中的公开名称，也会报告运行时不可见的仅类型导出缺失。

JavaScript 检查从安装位置导入各个入口，将运行时导出的名称与源码模块逐项核对。即使类型声明中仍有该名称，运行时缺失也会被报告。

```text
node tools/check_installed_sdk_api_groups.mjs TYPESCRIPT_BIN_TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

<a id="責務と依存関係"></a>
## 职责与依赖

```mermaid
flowchart TD
    Apps["DAW / external apps / AI adapters"] --> Tools
    Apps --> Conversion
    Apps --> Rendering
    Apps --> Analysis["Audio Analysis"]
    Apps --> Generation
    Tools --> Plugin
    Tools --> Validation
    Conversion --> Validation
    Generation --> Validation
    Rendering --> Validation
    Validation --> Core
    Plugin --> Core
    Rendering --> DSP["Audio Processing / Portable DSP"]
    Analysis --> Audio["Shared PCM buffer contract"]
    DSP --> Audio
```

Core 定义音乐数据、时间、ID 和字节身份。PCM 类型在独立边界共享，无需 OSTF 文件也能调用 Portable DSP。Conversion 映射格式，Validation 检查目标和覆盖范围。Rendering 从已验证的乐曲或图生成输出。Plugin 通过宿主操作设备。Tools 检查意图、目标、权限和修订，再请求编辑。提交、保存和撤销由宿主负责。

<a id="共通の呼び出し契約"></a>
## 共通调用契约

| 項目 | 建议 |
| --- | --- |
| 命名 | 名称体现操作和对象。TypeScript 使用 camelCase，Python 和 Rust 使用 snake_case。C ABI 使用领域前缀和固定符号。现有名称继续可用。 |
| 数据 | 将 OSTF 原始字节与解析数据分开，并为位置标注时钟与单位。PCM 声明采样率、声道、帧数和布局。网络和文件访问由应用负责。 |
| 诊断 | 保留现有 `SdkError` 及其稳定错误码。新契约返回严重程度、实体 ID 或输入路径、位置和原因。AI 使用能力和代码选择操作。 |
| 同步和异步 | 保留短小内存操作的同步调用。按需为耗时转换、渲染和分析引入作业。通知阶段和可测进度，并支持未知总量。 |
| 取消 | 作业在阶段边界检查取消。提交前取消时不保存，提交后返回已保存结果。实时处理路径保持无等待和进度通知。 |
| 兼容性 | 分别管理 SDK、文档、适配器契约和 C ABI 版本。提供操作范围查询并显式协商附加能力。 |
| Rust 和 C ABI | 保留类型安全的 Rust API。需要 DSP 包装时，在独立边界添加 FFI。C ABI 使用定长值、带长度的缓冲区、不透明句柄和显式销毁函数。Rust 与 C++ 的内部布局保留在各自实现中。 |

新异步契约由宿主接收进度并控制取消。进度回调在处理线程之外运行。可返回部分结果的操作会标明有效输出范围。现有同步 API、Promise 和错误码沿用当前调用方式。

今后的长时间任务返回已受理、运行中、完成、失败或已取消状态。进度包含阶段、已处理数量或帧数及单位，总量未知时可省略。在输出定稿前检查调用方提出的取消请求。应用和持久化需要调用方明确操作。Rust 返回类型化结果和诊断。逐项选择 C ABI 操作并验证取值范围、所有权、释放和线程条件。

<a id="core-entry-points"></a>

<a id="coreの機能別入口"></a>
### Core 功能入口

| 语言 | 导入路径 |
| --- | --- |
| 字体 / JavaScript | `ostf-sdk-development/core` |
| Python | `ostf_sdk.core` |

| 目标 | 支持的输入与操作 |
| --- | --- |
| 打开 Score 或项目 | 可读取 5.4 和 6.0 的 Core 与 OSTFP。 |
| 将独立 Score 打包为项目 | 保留 Core 原始字节并创建对应的 Manifest。 |
| 读取包内文档的原始字节 | 核对 Manifest 中声明的路径及 SHA-256。 |
| 读取区间内的音符、MIDI 事件、歌词和发音 | 使用 Core 6.0 的 Source Tick。有限 Visit 的音符区间使用 Performance Tick。 |
| 计算音频帧位置 | 指定 Core 5.4 或 6.0 的 Source Tick 和采样率。 |

功能入口调用与根入口相同的函数。读取包和查询各个 Score 区间时分别设置上限。 [从项目读取音符的示例](API_REFERENCE.md#core-group-first-note)

<a id="conversion-entry-points"></a>

<a id="conversionの機能別入口"></a>
### Conversion 功能入口

开发版通过以下导入路径提供现有 Lite、Core 和 OSTFP 转换。根入口与功能入口引用同一公开声明。

| 语言 | 导入路径 |
| --- | --- |
| 字体 / JavaScript | `ostf-sdk-development/conversion` |
| Python | `ostf_sdk.conversion` |

| 操作 | 字体 / JavaScript | Python |
| --- | --- | --- |
| 将 Lite 转换为 Core | `convertLiteToCore` | `convert_lite_to_core` |
| 严格转换 Core 到 Lite | `convertCoreToLite` | `convert_core_to_lite` |
| 严格转换 OSTFP 到 Lite | `convertOstfpToLite` | `convert_ostfp_to_lite` |
| 转换 Core 到 Lite 并取得结果 | `convertCoreToLiteResult` | `convert_core_to_lite_result` |
| 转换 OSTFP 到 Lite 并取得结果 | `convertOstfpToLiteResult` | `convert_ostfp_to_lite_result` |
| 提取 OSTFP 乐曲并查看省略的成员以及未解析的外部素材 | `projectOstfpToScore` | `project_ostfp_to_score` |
| 读取 MusicXML 4.0 的起始速度并为现有 Core 乐曲生成候选结果 | `previewMusicXmlInitialTempo` / `stageMusicXmlInitialTempo` | `preview_musicxml_initial_tempo` / `stage_musicxml_initial_tempo` |
| 按小节映射将 MusicXML 反复导入独立 Core | — | `preview_musicxml_repeat` / `stage_musicxml_repeat` |
| 将 MusicXML 反复导入 OSTFP | — | `preview_musicxml_ostfp_repeat` / `stage_musicxml_ostfp_repeat` |
| 将独立 Core 5.4 文件迁移至 6.0 并保留录音 | `migrateCoreWithSuppliedResources` | `migrate_core_with_supplied_resources` |

提取操作返回 Core 乐曲的原始字节，并单独提供原始 OSTFP、省略的成员路径和未解析的外部素材 ID。DAW 可以在将候选结果保存为独立乐曲前，先显示项目中打包的素材。 [火灾合同](API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [JavaScript 示例](../../../../examples/sdk/inspect_ostfp.mjs) · [Python 的例子](../../../../examples/sdk/inspect_ostfp.py)

<a id="conversionresultの実装と拡張案"></a>
### ConversionResult 的实现与扩展提案

| Lite 转换实现 | 意义 |
| --- | --- |
| `status: complete` | 完整转换。 |
| `status: partial` | 包含获准省略项的转换。 |
| `status: rejected` | 结构性拒绝。 |
| `report` | 输入与输出标识、支持范围、丢失项或拒绝的位置。 |
| `candidate` | 完整或部分转换的输出字节。 |

无效参数、无效输入及超出限制的情况遵循现有 SDK 错误约定。 [Core 示例](API_REFERENCE.md#core-to-lite-result) · [OSTFP 示例](API_REFERENCE.md#ostfp-to-lite-result)

扩展到其他格式或任务时，可考虑下列数据结构。Lite 实现从现有报告的对应位置读取字段。

| 項目 | 意义 |
| --- | --- |
| `status` | `complete`、`partial`、`rejected`，以及可取消作业的 `cancelled`。 |
| `source` / `target` | 格式、版本和配置。提供源字节时，记录长度和 SHA-256。 |
| `candidate` | 可交付验证的候选。拒绝或取消时省略。 |
| `diagnostics[]` | 代码、严重程度、源位置、目标位置和原因。 |
| `losses[]` | 源 ID 或路径、原单位和值，以及无法表达、量化或主动省略等处理。若有替代，标注目标位置。 |
| `validation` | 使用的模式与引用检查、覆盖范围和待检查项。 |

默认严格转换。若 MIDI 导出配置无法表达读音歌词，则拒绝候选并报告位置和原因。允许损失的设置可返回部分候选和同样的损失报告。候选审查和项目采用分别进行。

TypeScript、JavaScript 和 Python 开发版可将 MusicXML 起始速度导入现有 Core。印刷速度对应 `notation.marks[]` ，播放速度对应 `timeline.tempoChanges[]` 分别与上述信息对应。Python 可使用明确的小节映射将反复导入独立 Core。反复预览与候选生成使用 SHA-256 核对 XML、Core 和小节映射。 [MusicXML 参考示例](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="validation-entry-points"></a>

<a id="validationの機能別入口"></a>
## Validation 功能入口

| 语言 | 导入路径 |
| --- | --- |
| 字体 / JavaScript | `ostf-sdk-development/validation` |
| Python | `ostf_sdk.validation` |

| 入口 | 检查项 | 字体 / JavaScript | Python |
| --- | --- | --- | --- |
| 核心 5.4 | 资源声明、Song 引用及选段选择 | `validateCoreResourceStructure`, `validateCoreSongReferences`, `validateCoreTakeGroups` | `validate_core_resource_structure`, `validate_core_song_references`, `validate_core_take_groups` |
| Core 5.4 / 6.0 | 歌词与声部引用 | `validateCoreVocalReferences` | `validate_core_vocal_references` |
| Core 6.0 | 选段选择 | `validateCandidateCoreTakeGroups` | `validate_candidate_core_take_groups` |
| OSTFP 5.4 | 分阶段检查、Manifest、资源及附属文档 | `validateOstfp`, `validateOstfpManifestStructure`, `validateOstfpResourceStructure` | `validate_ostfp`, `validate_ostfp_manifest_structure`, `validate_ostfp_resource_structure` |
| OSTFP 6.0 | 绑定成员、选段选择、Generation Context 和 Reproducibility 引用 | `validateEditionOstfp` | `validate_edition_ostfp` |

独立 Core 的诊断使用 Score 内的 JSON Pointer 定位问题。OSTFP 诊断在可识别时也会返回成员路径。各项操作沿用现有的限制与错误约定。 [可运行的诊断示例](../examples/sdk/validator-diagnostics.ja.md)

<a id="ostfpの検証とlite変換の対応範囲"></a>
### OSTFP 验证与 Lite 转换的范围

| 入口 | Validation | OSTFP 转换为 Lite |
| --- | --- | --- |
| 仅含乐曲数据且属于 Lite 支持范围的 5.4 OSTFP | 5.4 验证器检查包内数据。 | 显式指定的封装 ID 匹配时，返回 Lite 候选结果。 |
| 6.0 OSTFP | 6.0 验证器检查包内数据。 | 当前转换器拒绝此输入版本，并返回 `SDK.UNSUPPORTED_FORMAT` 我拒绝了。 |
| 包含无法按原始十进制值往返转换的速度的 5.4 OSTFP | 已保存的包仍可能通过验证。 | 无法保持数值精度时，转换返回 `SDK.NUMBER_RANGE` 返回。 |

分发检查确认各验证器接受对应版本的 OSTFP，并拒绝另一版本。通过验证后，依照 Conversion 契约判断转换结果和拒绝代码。

<a id="rustプレビューのcoreとvalidation"></a>
### Rust 预览版中的 Core 与 Validation

在 Rust 中，使用 `ostf_sdk_development::core` 可保留原始字节、读取 Core 和 OSTFP 并计算时间。使用`ostf_sdk_development::validation` 可核验清单绑定、支持的 ZIP 成员，以及调用方提供资源的 SHA-256。两个模块导出的声明与 crate 根模块相同。Rust Validation 的稳定性按各项检查评估。 [Rust API 与示例](reference/rust/README.md)

<a id="tools-plugin-entry-points"></a>

<a id="toolsとpluginの機能別入口"></a>
## Tools 和 Plugin 功能入口

| 分组 | 字体 / JavaScript | Python | 入口提供的功能 |
| --- | --- | --- | --- |
| Tools | `ostf-sdk-development/tools` | `ostf_sdk.tools` | 协商宿主和 Tool 的操作，准备音阶编辑或音符拆分并预览批量参数更改。Project Sync 处理已授权的视图和修订。 |
| Plugin | `ostf-sdk-development/plugin` | `ostf_sdk.plugin` | 读取宿主提供的参数目录，并根据当前权限、数值、修订号和自动化区块检查提案。 |

两个入口均调用与公开根入口相同的函数。插件发现与加载、应用与撤销、宿主间通知传输由兼容的 DAW 或适配器处理。 [执行例子](API_REFERENCE.md#tools-plugin-group-example)

<a id="rendering-entry-points"></a>

<a id="midi試聴とテイク採用のプレビュー"></a>
### 预览 MIDI▁听取

开发版本 Python 独立入口 [ostf_sdk.midi_session](python/README.md#midi-session-preview) 将6.0.0核心选择与《工具》修订1提案相挂钩。 查询开始、停止和选择轨道试镜。 保留已有的收录,并编写新的收录和编译输出。 ▁在保存前再次检查源和修订 。[实例和验证范围](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="renderingの機能別入口"></a>
## Rendering 功能入口

在 TypeScript／JavaScript 中使用 `ostf-sdk-development/rendering` ，在 Python 中使用 `ostf_sdk.rendering` ，即可调用现有的串行图渲染器。提供 PCM 和图 ID，即可获得输出 PCM 与已处理帧数。FIR 示例将一帧输入转换为三帧响应。 [参数、支持的图及可运行示例](API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="audio-analysis-entry-points"></a>

<a id="audio-analysisの機能別入口"></a>
## Audio Analysis 功能入口

在 TypeScript／JavaScript 中使用 `ostf-sdk-development/audio-analysis` ，在 Python 中使用 `ostf_sdk.audio_analysis` 比较 PCM 振幅并核验审计。对于采样率、声道数和比较帧数相同的 PCM16／PCM24 WAV，可计算最大绝对误差或 RMS 误差。审计可检查已记录素材与报告的标识以及 OSTFP 内的绑定关系。 [比较条件与可运行示例](API_REFERENCE.md#compare-bound-pcm-audio)

<a id="generation-entry-points"></a>

<a id="generationの機能別入口"></a>
## Generation 功能入口

在 TypeScript／JavaScript 中使用 `ostf-sdk-development/generation` ，在 Python 中使用 `ostf_sdk.generation` 生成和声、旋律、贝斯、节奏与乐句。省略 Provider 时，内置规则会生成候选。应用时会将候选与输入核对，并返回新的 Core。和声、旋律及乐句也可应用到受支持的 OSTFP。 [生成和应用候选的可运行示例](API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

<a id="studioで確認できた変換と移行順"></a>
## Studio 转换与迁移顺序

本地 Studio 检出 `dfbdc10` 已检查，涉及`ScoreImportData.h` 用于 MusicXML 读取、`SongMidi.cpp` 用于 SMF 导出、`DawProject.cpp` 用于 DAWproject 导出、`SynthVExport.cpp` 用于 SVP 导出，以及`Notation.cpp` 用于 PDF 导出、`AudioExport.cpp` 用于音频导出。以上是源码核对，每种输入、输出和保真度都需单独验证。Studio 设置、选择和界面保留在共通 SDK 契约之外。

`MediaImport.cpp` 支持读取 SMF，`DawProject.cpp` 支持读取 DAWproject。

Studio 的保存流程也支持导出 MusicXML。评估迁移到 SDK 时，应分别验证导入和导出能保留哪些音符、拍号、反复结构和记谱符号。

| 在 Studio 中检查的路径 | SDK 入口和迁移条件 |
| --- | --- |
| SMF 导入与导出、DAWproject 导入与导出及 SVP 导出 | Conversion。按转换方向规定支持的版本与损失。分别评估 SMF 和 MIDI 2.0。为 SVP 的音符、歌词和歌声引擎特有的表情分别测试。 |
| 导入 MusicXML／MXL 和导出 MusicXML | Conversion。从起始速度导入开始，分别验证其他音乐元素和压缩容器。 |
| 导出 PDF 乐谱与混音音频 | Rendering。规定乐谱排版的输入输出，以及音频处理图、素材和插件状态的复现条件。Studio 管理显示设置和保存对话框。 |
| 音高、音符和和弦估计及分轨 | 估计属于 Audio Analysis，返回分离音频属于 Audio Processing。逐个验证算法的输入和输出，现有 PCM 比较与独立 Portable DSP 另行评估。 |

1. 在正式参考中添加功能入口并链接现有声明和示例。此步骤仅修改资料。
2. 先利用现有 Lite 转换试做损失报告，对照 TypeScript 与 Python 的输入、输出和诊断。从保留名称和返回类型的增量修改开始。
3. 用限定的 MusicXML 转换验证共通契约中的源文档、候选和不一致诊断。通过独立示例核对记谱、演奏和损失，再逐项采用。
4. 为通过验证的操作添加功能入口，并确认它们与根入口使用相同的声明和对象。从 Core、Conversion、Validation、Tools、Plugin 和 Rendering 开始，在隔离安装中执行新增导入。
5. 为每项 SDK 1.0 候选记录公开名称、依赖、分发平台、ABI 和独立宿主验证证据。具备独立互操作要求和样例后，再评估 Studio 专用代码的迁移。

第一步更新资料和链接。共通结果需要类型与两种语言的测试。通用转换、渲染和插件连接需按格式独立验证，可与 1.0 必须项分别推进。

TypeScript 和 Python 支持独立 Core 的开头速度及反复导入。两者也可在向 OSTFP 导入反复时处理静态路由和显式录音区间审阅。分发测试依据 SCOPE.json 核对根入口与 Conversion 的导出函数。 [SDK 支持范围](../../../../sdk/SCOPE.json)

<a id="project-sync-の購読管理"></a>
### 工程同步

Python 版本 [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) 接收项目编辑器在ProjectView中允许的范围,并在项目会议更改时更新每次订阅。Undo和Redo使用当前权限。[实例](../examples/sdk/tools-editing/README.md#managed-project-sync) 处理存储器上的单阶段历史 。

<a id="project-sync-の条件付き保存"></a>
### 工程同步

Python 版本 [StoredProjectSession](python/README.md#stored-project-sync-preview) 管理订阅和SQLite的修订。[追回的示例](../examples/sdk/tools-editing/README.md#stored-project-sync) ▁随后,操作被保存了,并且当前丢失了响应的存储内容被紧密匹配.
