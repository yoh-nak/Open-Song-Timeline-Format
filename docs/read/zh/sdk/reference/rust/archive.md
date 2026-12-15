<a id="rust--preview--open-packages-and-resolve-resources"></a>
# Rust（预览） · 打开工程并解析资源

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](archive.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/rust/archive.md)



打开工程并解析资源

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [decode_ostfp_manifest_json](#decode_ostfp_manifest_json) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [inspect_ostfp_manifest_bindings](#inspect_ostfp_manifest_bindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspect_ostfp_stored_zip](#inspect_ostfp_stored_zip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_ostfp_zip](#inspect_ostfp_zip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_ostfp_zip32](#inspect_ostfp_zip32) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | 区分必需素材错误与可选素材缺失 | 获取原始归档标识、诊断及尚未解析的可选素材 ID。 |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | 定位外部素材核对失败 | 获取诊断代码、目标 ID、JSON Pointer 和原因。 |
| [OstfpManifestProjection](#ostfpmanifestprojection) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpPreparedRoute](#ostfppreparedroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpPreparedRouteDetails](#ostfppreparedroutedetails) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpPreparedSegment](#ostfppreparedsegment) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfpPreparedVisit](#ostfppreparedvisit) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [OstfpStoredMember](#ostfpstoredmember) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpVerifiedBindings](#ostfpverifiedbindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [preflight_ostfp_external_assets](#preflight_ostfp_external_assets) | 在播放工程前核对外部素材 | 将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。 |
| [verify_ostfp_manifest_members](#verify_ostfp_manifest_members) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |

## decode_ostfp_manifest_json

[EN](../../../../en/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [JA](../../../../ja/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [ES](../../../../es/sdk/reference/rust/archive.md#decode_ostfp_manifest_json)

**使用场景**　从 ZIP 的 Manifest 找到乐谱与素材。

**可以获得什么**　使用严格解析的声明核对包成员与资源绑定。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

消除本地会员投影,在每个深度都拒绝复制JSON密钥。

~~~rust
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError>
~~~

**返回值** `Result<OstfpManifestProjection, ByteError>`

[声明](../../../../../../sdk/rust/src/manifest_json.rs#L304)

## inspect_ostfp_manifest_bindings

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings)

**使用场景**　提取或复用前核对 Manifest 声明与实际文件。

**可以获得什么**　根据成员与声明的核对结果读取乐谱或显式绑定的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查 Manifest 会员并使用包装的 decoder 和 digest 明确地索引本地连接。此 API 检查 Manifest 引用。呼叫者负责在使用其链接之前在源文件中验证资源声明。

~~~rust
pub fn inspect_ostfp_manifest_bindings( archive: &OstfpStoredZipInspection, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<OstfpVerifiedBindings<'_>, ByteError>
~~~

**返回值** `Result<OstfpVerifiedBindings<'_>, ByteError>`

[声明](../../../../../../sdk/rust/src/manifest.rs#L385)

## inspect_ostfp_prefix

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_prefix)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

识别存储的模型标题和下一个宣言标题。只有本地标题识别才能进行。档案会员认证是单独的。

~~~rust
pub fn inspect_ostfp_prefix( source: &[u8], max_byte_length: u64, ) -> Result<OstfpPrefixInspection, ByteError>
~~~

**返回值** `Result<OstfpPrefixInspection, ByteError>`

[声明](../../../../../../sdk/rust/src/ostfp.rs#L53) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_stored_zip

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查单磁盘 ZIP32 OSTFP 与存储的,普通 ASCII 文件成员。

~~~rust
pub fn inspect_ostfp_stored_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**返回值** `Result<OstfpStoredZipInspection, ByteError>`

[声明](../../../../../../sdk/rust/src/stored_zip.rs#L195) · [调用示例](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L46)

## inspect_ostfp_zip

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_zip)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

有效单磁盘 ZIP32 或 ZIP64 使用相同的原始 Deflate 呼叫合同,如 ZIP32.

~~~rust
pub fn inspect_ostfp_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**返回值** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[声明](../../../../../../sdk/rust/src/stored_zip.rs#L219)

## inspect_ostfp_zip32

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_zip32)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

在单磁盘中验证存储和分解会员的ZIP32.通货膨胀器接收了原始的 Deflate 比特和固定尺寸的输出滑板。它只有当流量消耗所有输入并写出全部输出后结束时才会恢复真实。

~~~rust
pub fn inspect_ostfp_zip32( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**返回值** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[声明](../../../../../../sdk/rust/src/stored_zip.rs#L208)

## OstfpExternalAssetAssessment

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpexternalassetassessment)

**使用场景**　区分必需素材错误与可选素材缺失。

**可以获得什么**　获取原始归档标识、诊断及尚未解析的可选素材 ID。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

有界素材检查结果与原始 OSTFP 的确切字节绑定。

~~~rust
pub struct OstfpExternalAssetAssessment
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `archive_sha256: [u8; 32]` | — |
| `archive_byte_length: u64` | — |
| `findings: Vec<OstfpExternalAssetFinding>` | — |
| `unresolved_optional_asset_ids: Vec<String>` | — |

**使用的** [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[声明](../../../../../../sdk/rust/src/manifest.rs#L258) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpexternalassetfinding)

**使用场景**　定位外部素材核对失败。

**可以获得什么**　获取诊断代码、目标 ID、JSON Pointer 和原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

外部素材检查失败的稳定代码及其在 Manifest 中的位置。

~~~rust
pub struct OstfpExternalAssetFinding
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `error: ByteError` | — |
| `target_id: String` | — |
| `pointer: String` | — |
| `cause: &'static str` | — |

[声明](../../../../../../sdk/rust/src/manifest.rs#L249)

## OstfpManifestProjection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpmanifestprojection)

**使用场景**　从 ZIP 的 Manifest 找到乐谱与素材。

**可以获得什么**　使用严格解析的声明核对包成员与资源绑定。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

一个严格的主机编码的宣言的部分用于验证会员身份。

~~~rust
pub struct OstfpManifestProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `package_format: String` | — |
| `package_version: String` | — |
| `score_format: String` | — |
| `score_version: String` | — |
| `score: OstfpMemberDeclaration` | — |
| `documents: Vec<OstfpMemberDeclaration>` | — |
| `assets: Vec<OstfpMemberDeclaration>` | — |
| `history: Vec<OstfpMemberDeclaration>` | — |

**使用的** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[声明](../../../../../../sdk/rust/src/manifest.rs#L16)

## OstfpMemberDeclaration

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpmemberdeclaration)

**使用场景**　查找 ZIP 中某个文件的位置和大小。

**可以获得什么**　按路径识别成员，以便读取或与声明比对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

一个地方成员的身份由OSTFP宣言宣布。

~~~rust
pub struct OstfpMemberDeclaration
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `path: String` | — |
| `sha256: [u8; 32]` | — |
| `byte_length: Option<u64>` | — |

[声明](../../../../../../sdk/rust/src/manifest.rs#L8)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpprefixinspection)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

原始 OSTFP 字节在检查前两个本地字节后。

~~~rust
pub struct OstfpPrefixInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |

**使用的** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[声明](../../../../../../sdk/rust/src/ostfp.rs#L8)

## OstfpPreparedRoute

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedroute) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedroute) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedroute)

**使用场景**　准备会话时选择演奏路径。

**可以获得什么**　读取已保存的路径声明，为确定起始位置和路径提供依据。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

确认终端路线和Snapshot的Anchor Visit指数。

~~~rust
pub struct OstfpPreparedRoute
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `anchor_index: usize` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |

[声明](../../../../../../sdk/rust/src/manifest.rs#L48)

## OstfpPreparedRouteDetails

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedroutedetails)

**使用场景**　准备会话时选择演奏路径。

**可以获得什么**　读取已保存的路径声明，为确定起始位置和路径提供依据。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

经过验证的路线,每次访问单个部分列表,以播放顺序。

~~~rust
pub struct OstfpPreparedRouteDetails
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `route: OstfpPreparedRoute` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |

[声明](../../../../../../sdk/rust/src/manifest.rs#L63)

## OstfpPreparedSegment

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedsegment) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedsegment) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedsegment)

**使用场景**　在跳转前后将播放光标对应回原谱位置。

**可以获得什么**　用区间在原谱和演奏上的起点及长度换算位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

一个源间隔预测到最终性能时钟。

~~~rust
pub struct OstfpPreparedSegment
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_start_tick: u64` | — |
| `performance_start_tick: u64` | — |
| `duration_ticks: u64` | — |

[声明](../../../../../../sdk/rust/src/manifest.rs#L55)

## OstfpPreparedVisit

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedvisit) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedvisit) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedvisit)

**使用场景**　同一小节经过两次时，识别当前是哪一次。

**可以获得什么**　根据 Visit ID 判断演奏顺序中的当前通次。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

一次在表演顺序中进行的访问。位置和长度在 Score ticks 中。

~~~rust
pub struct OstfpPreparedVisit
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `visit_id: String` | — |
| `source_tick: u64` | — |
| `performance_tick: u64` | — |
| `duration_ticks: u64` | — |

[声明](../../../../../../sdk/rust/src/manifest.rs#L39)

## OstfpStoredMember

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpstoredmember) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpstoredmember) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpstoredmember)

**使用场景**　查找 ZIP 中某个文件的位置和大小。

**可以获得什么**　按路径识别成员，以便读取或与声明比对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~rust
pub struct OstfpStoredMember
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pub fn path(&self) -> &str` | 会员检查存储的包装中的路径。 |
| `pub fn byte_length(&self) -> u64` | 查看资产和原始字符的数量,并确定要阅读的范围。 |

[声明](../../../../../../sdk/rust/src/stored_zip.rs#L11)

## OstfpStoredZipInspection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpstoredzipinspection)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~rust
pub struct OstfpStoredZipInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pub fn original(&self) -> &ByteSequence` | 使用的ZIP重复测试工作。 |
| `pub fn members(&self) -> &[OstfpStoredMember]` | 在 ZIP 中列出会员并选择提取的文件。 |
| `pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError>` | 将包中的文件列入指定的路径。 |

**使用的** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) · [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) · [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[声明](../../../../../../sdk/rust/src/stored_zip.rs#L28)

## OstfpVerifiedBindings

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpverifiedbindings)

**使用场景**　提取或复用前核对 Manifest 声明与实际文件。

**可以获得什么**　根据成员与声明的核对结果读取乐谱或显式绑定的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

由巴特验证的档案会员支持的本地宣言链接。

~~~rust
pub struct OstfpVerifiedBindings<'a>
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pub fn score(&self) -> &'a [u8]` | 查看所测试的项目的评分。 |
| `pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError>` | 在包中的 score 中显示时间线和 track 的概述。 阅读来自呼叫者的验证得分成员的概述。 |
| `pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError>` | 遵循有限的播放计划,看看得分的哪个区域将以哪个顺序播放。 阅读一个完整的计划直接从验证的包 Score 会员。 |
| `pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]>` | 将包装中的资产提取出来。 |
| `pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]>` | 使用文档参考的资产。 解决一个准确的宣言,从文件资源身份。 |
| `pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Result<Option<&'a [u8]>, ByteError>` | 查看已宣布的资产的参考信息。 此外,请检查资源声明,并在 5.4 可再生性情况下查看其依赖性图。 |
| `pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str) -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>` | 在项目中寻找用于重复性确认的资料。 看看根及其过渡性 5.4 生殖性依赖。根首先来,随后依赖在深度第一声明顺序。共享依赖的出现一次。缺席的根束力回归 `None`是的缺失或错误的依赖性强制性,整个视图都失败了。 |
| `pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError>` | 项目宣布的资产应对一致。 检查对其持有文件的任何明确义务。未支持的源档案产生错误。无限的声明和完整的文档语法在此检查之外。 |
| `pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError>` | 确保附件所引用的分数和包中的分数相匹配。 查看分数点和任何生产会议点在候选人生产会议、表达和DSP文件中。准备分布式会议,请检查分数身份和计划/访问参考。 |
| `pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError>` | 查看已准备的会议保存的开始条件和游戏路径。 检查候选人伴侣的线条,并返回准备的路线,如果有。 |
| `pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError>` | 查看已准备的会议保存的开始条件和游戏路径。 查看候选人伴侣的插槽,并在播放顺序中项目所有源间隔。 |
| `pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError>` | 检查包装中的基础和对象资料的响应。 查看候选人包证据的两个角色,反对活跃的 Manifest 投影。JSON 对象顺序被忽视,而无二轮值的十数值则被比较。 |

**使用的** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)

[声明](../../../../../../sdk/rust/src/manifest.rs#L69)

## preflight_ostfp_external_assets

[EN](../../../../en/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [JA](../../../../ja/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [ES](../../../../es/sdk/reference/rust/archive.md#preflight_ostfp_external_assets)

**使用场景**　在播放工程前核对外部素材。

**可以获得什么**　将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查 Manifest 的本地成员，并按 ID 核对宿主授权的外部字节。声明项的诊断按 Manifest 顺序排列，未声明项按输入顺序排列。缺少的可选素材单独报告。归档错误、声明格式错误、ID 重复或超限时返回 `ByteError`。该检查无需访问 URI 或解析文档绑定。

~~~rust
pub fn preflight_ostfp_external_assets( archive: &OstfpStoredZipInspection, supplied: &[(&str, &[u8])], max_manifest_bytes: u64, max_member_bytes: u64, max_supplied_bytes: u64, ) -> Result<OstfpExternalAssetAssessment, ByteError>
~~~

**返回值** `Result<OstfpExternalAssetAssessment, ByteError>`

[声明](../../../../../../sdk/rust/src/manifest.rs#L271) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L56)

## verify_ostfp_manifest_members

[EN](../../../../en/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [JA](../../../../ja/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [ES](../../../../es/sdk/reference/rust/archive.md#verify_ostfp_manifest_members)

**使用场景**　提取或复用前核对 Manifest 声明与实际文件。

**可以获得什么**　根据成员与声明的核对结果读取乐谱或显式绑定的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

查看支持的版本对,本地会员覆盖,长度和SHA-256。JSON 呼叫回复必须拒绝错误的输入和重复 JSON 密钥。资产和历史声明的长度是必要的。返回准确的分数比特,仅在所有已宣布的会员被验证后。

~~~rust
pub fn verify_ostfp_manifest_members( archive: &OstfpStoredZipInspection, decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>
~~~

**返回值** `Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>`

[声明](../../../../../../sdk/rust/src/manifest.rs#L234)
