# Open Song Timeline Format 6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/SPECIFICATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/SPECIFICATION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/SPECIFICATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SPECIFICATION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/SPECIFICATION.md)


**正式规范 · OSTF 6.0.0**

本规范从 `d64393976ac76e5874f2ac4789f5e077de8994b3` 发布。发行记录标明目录和源文件的确切字节。[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

Core 6.0.0 · OSTFP Manifest 2.0.0

本版继承 OSTF 5.4.0 的书面规范，并纳入下述变更。所有模式均可在本地解析。SDK 或宿主分别声明所实现的文档系列、版本与操作。规范版本标识交换约定，独立于 SDK 版本。

<a id="lite-filename"></a>

<a id="単体liteの拡張子developで採用した改訂"></a>
## 独立 Lite 文件扩展名（develop 分支修订）

新建的 OSTF Lite 歌曲只用一个扩展名，例如 `song.ostfl`。应用为新的 Lite 文件命名时必须使用 `.ostfl`。文件内容是 UTF-8 JSON，含 `format: "OSTF-Lite"` 和 `version: "1.0.0"`。Core 使用 `.ostf`，打包项目使用 `.ostfp`。

OSTF 5.4.0 的发行样例名为 `01-song.ostfl.json`。Lite 阅读器必须继续接受这种旧命名。对于名为 `song.ostf.json` 的文件，如果内容确实是受支持的 Lite 歌曲，也可以读取。三种名称都须检查格式标识、版本和歌曲结构。

要采用新扩展名，只需重命名独立 Lite 文件，无需重新序列化。字节、SHA-256 和展开规则均相同。如有路径引用，请相应更新。打开已有文件时应保留原名，除非用户要求重命名或另存副本。

<a id="トラックのフリーズと解除developの追加仕様"></a>
## track 的冷却和解除(开发的额外规格)

在 Production Session 中保存 track 的冷冻状态,保持原始播放和录音,将播放输入转换为排序的音频。解除后,将返回原始 track 处理。保存形式、操作和兼容性[特拉克的冷冻特征](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/spec/6.0/TRACK_FREEZE_DRAFT.md)请参见。

<a id="適用する規則"></a>
## 适用规则

1. 对独立 Score 核对 `format` 和 `version`。对 OSTFP 核对 Manifest 中的 `packageFormat`、`packageVersion`、Score 声明及实际成员。按输入分别应用固定版 5.4.0、早期草案或 6.0.0 的版本绑定。6.0 采用的模式 URI 与附属文档版本见[版本绑定表](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)。
2. 5.4.0 的结构以原版带版本号的模式为准，语义以原始 ZIP 内的 `docs/SPECIFICATION.md` 及其采纳的规范正文为准。5.3 及更早版本中采纳且未被后续版本修改的条款继续适用。6.0 的[结构差异与语义规则](NATIVE_MIGRATION_DRAFT.md)仅适用于明确列出的对象。第一版草案独有的限制不适用于 6.0 输入。
3. 使用[19 个系列的对应表](COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)选择文档所属者、嵌入方式、迁移来源和投影目标。各系列固定模式及 SHA-256 见[规范登记表](../../../../../registry/specification-plan.json)的 `families`；原规范章节路径见[符合性清单](../../../../../registry/conformance-inventory.json)中同名的系列键。`witnessPaths` 和 `nextWitness` 是开发测试记录和待办事项。
4. 分别记录完整字节保留、结构检查、引用检查、编辑、演奏或渲染、生成候选采纳的观测结果。若无法解析的必需语义会影响编辑或转换，暂缓该操作并说明对象与原因。跳过的检查不能记为成功。[检查与转换结果](INSPECTION_AND_CONVERSION.md)

<a id="実装時の読み方"></a>
## 实现者阅读指南

<a id="継承と適合性の判断"></a>
### 继承与符合性判定

6.0 采纳下列决定。各实现可声明的操作取决于其实际读写的文档、版本、操作及限制。

| 决定 | 实现者适用的规则 | 判定示例 |
|---|---|---|
| D6-102 | 用登记表中的版本、标识及原始 ZIP 路径确定所含的 19 个 5.4 系列。仅对采纳的角色和组合重新绑定到 6.0。 | 固定版 Lite 1.0.0 展开为 Core 5.4.0。若需 6.0，展开后显式迁移。 |
| D6-103 | 对 Manifest 2.0.0 的每个活动角色，仅选择版本绑定表中的一种格式。按所属文档路径、资源类型及资源 ID 解析生成和可复现性资源。 | 一个 ZIP 可同时保存新会话、生成快照和可复现性记录。共享素材可只声明一次，但需为每个所属者建立绑定。 |
| D6-104 | 在声明的所属者与域内解析引用。区分 Source Tick、Performance Tick 和 Source Frame。跨时钟转换使用速度、有限 Visit 或绑定素材。6.0 上限比较按原文十进制数计算，区间含起点、不含终点。 | 同为 480 tick，演奏路径不同则经过的秒数可不同。既有 5.4 交换仍使用原有比较规则。 |
| D6-105 | 扩展的位置、命名空间、版本、依赖及必需性由其所属文档定义。保留未知可选数据。若无法判定操作对未知必需语义或受保护范围的影响，应说明对象和原因并暂缓。 | 修改曲名时可保留独立 Core 扩展的字节。若未知扩展依赖当前整份文档，应暂缓更名。 |
| D6-106 | 按上述顺序核对版本、结构和语义，只应用明确记载的 6.0 差异。通过所附原始 ZIP 与带版本号的清单确定来源。 | 即使 Manifest 的 Score 声明相符，实际乐谱 SHA-256 不同也不能接受。 |
| D6-107 | 按可观测的输入、输出与失败继承固定 SDK 合同的 17 项操作。声明支持时需列明版本、操作、依赖与限制。函数名称、宿主产品或一次实现全部操作不构成条件。 | 部分 DSP 渲染器需说明支持的图及实际输出。接收生成候选后的提交需要宿主权限并核对当前状态。 |
| D6-110 | 为各结果记录读取和符合性判定的范围、原件完整字节、转换后标识与损失。 | 从 OSTFP 仅提取乐谱时，应报告省略的附属文档和素材，另行保留原 ZIP 的标识。 |
| D6-111 | Manifest 2.0.0 的路径用 UTF-8 NFC 表示，仅使用 Unicode 15.0.0 已分配的标量值。检查冲突时去掉目录末尾的 `/` 并使用 `NFC(full-default-case-fold(NFD(path)))`。隐式父目录亦不得与文件冲突。解析引用时须精确匹配原名。 | `assets/Straße.wav` 与 `assets/STRASSE.wav` 不能并存。若迁移发现旧名称冲突或无法处理的字符，应报告目标并保留原 ZIP。 |

将 6.0 演奏时间与秒数上限比较时，按速度变化边界分段并累加各段 `60 × ticks / (PPQ × BPM)`。Performance Tick 按指定有限 Visit 的演奏顺序计算；Source Frame 使用所绑定素材的 `frames / sampleRateHz`。若所需引用或时钟无法解析，暂缓判定。时长等于上限时仍属范围内。[有限 Visit 的顺序](NATIVE_MIGRATION_DRAFT.md#有限visitの順序)

扩展与路径示例见[保留扩展的迁移](NATIVE_MIGRATION_DRAFT.md#独立したcore拡張を保持する限定編集)和[项目包读取规则](PACKAGE_READER_BOUNDARIES.md)。5.4 固定模式与标识沿用原件，这些决定不会为其添加必需字段。

<a id="操作別の入口"></a>
### 按操作查阅

| 操作 | 输入及核对事项 |
|---|---|
| 打开乐谱 | 保留音符、乐谱、歌词、Voice、合唱、和声与 take 的所属者、稳定 ID、原始时钟及单位。分别核对各个内嵌 Profile 的版本。 |
| 打开项目 | 核对 ZIP 中央目录、本地头、路径和大小。将 Manifest 所指的实际字节与声明长度和摘要比对，从声明绑定的所属者解析素材。[项目包读取规则](PACKAGE_READER_BOUNDARIES.md) |
| 编辑并保存项目 | 将变更范围与当前的 Score、附属文档和素材核对。保存时同步更新指向已改字节的固定引用和绑定。分别标识保留的原件和当前音乐状态的 5.4 投影。[迁移与损失](COMPATIBILITY_AND_MIGRATION.md) |
| 处理声音 | Expression 提案需提交到目标音符才生效。将 Production 的选择、Portable DSP 图、非破坏性编辑计划、已存音频和实际渲染分别关联至各自对象的标识。 |
| 处理生成与会话 | 保留 5.4 中发布的请求、候选、事件与观测，维持其与原对象的绑定。创建新的准备会话或 Package Evidence 时应明确指出新状态。不得声称继承的进行中会话、生成及可复现性文档的完整语义已自动迁移到新证据文档。 |
| 与工具交换 | 根据实现声明选择版本、操作及限制，由宿主核对目标项目和获准范围。另附的[OSTF Tools 互操作草案](OSTF_TOOLS_DRAFT.ja.md)是开发中的可选约定。 |

6.0 的 Manifest 可包含第三方补充文档和元数据文档。对未解释的文档，保留声明和完整字节；如属必需，须告知使用方。配发目录第 6 版收录该描述符的结构。[附加文档规则](NATIVE_MIGRATION_DRAFT.md#任意補足文書)

<a id="オフライン資料"></a>
## 离线资料

从目录第 5 版起，`referenceEntryPoint` 指向 `reference/index.html`。对收录的所有模式（目录第 7 版共 18 项），均可按 JSON Pointer 检索字段、定义和条件分支，并离线打开引用。`referenceFiles` 记录各页面的字节数和 SHA-256。

在配发目录第 4 版中，`specificationEntryPoint` 指向本正文。根目录的 `public-schema-catalog.json` 列出模式路径、标识、字节数和 SHA-256。用[原始 ZIP](../../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)与[文件明细清单](../../../../../baseline.lock.json)核对固定版 5.4 的资料。在解压后的 ZIP 中打开以下路径。

| 原始 ZIP 内的路径 | 用途 |
|---|---|
| `docs/SPECIFICATION.md`、`docs/COMPLETE_MANUAL.md` | 主规范与综合规范正文，包括从旧版采纳的条款。 |
| `docs/PARAMETER_REFERENCE.md`、`docs/COMPLETE_MANUAL.ja.md` | 5.4 参数索引与日语实现指南。6.0 中变更的版本和角色见上表。 |
| `docs/EXAMPLES_GUIDE.md`、`docs/EXAMPLE_CATALOG.json`、`examples/` | 固定输入、记录的预期值和相关示例。记录验证结果时标明实际输入与环境。 |
| `docs/SDK_CONTRACT.md`、`docs/IMPLEMENTATION_PROFILES.md` | SDK 17 项操作的可观测含义及声明操作支持范围的格式。 |
