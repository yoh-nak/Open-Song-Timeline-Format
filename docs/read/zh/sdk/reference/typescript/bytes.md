<a id="typescript--retain-bytes-and-inspect-diagnostics"></a>
# TypeScript · 保留原始字节并查看诊断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](bytes.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/bytes.md)



保留原始字节并查看诊断

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [ByteSequence](#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [Diagnostic](#diagnostic) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [DiagnosticCode](#diagnosticcode) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [identifyBytes](#identifybytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [SDK_VERSION](#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/typescript/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/typescript/bytes.md#artifactidentity)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

身份描述了完整的原始字符;它不提供任何访问。

~~~typescript
ArtifactIdentity
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sha256: string` | — |
| `byteLength: number` | — |

**使用的** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)

[声明](../../../../../../sdk/typescript/src/index.ts#L28) · [操作约定](../../API_REFERENCE.md#identity-value)

## ByteSequence

[EN](../../../../en/sdk/reference/typescript/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/typescript/bytes.md#bytesequence)

**使用场景**　调用方修改输入缓冲区后仍可复用初次读取的原件。

**可以获得什么**　在指定上限内保留原始字节，以后可按区间读取。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

一张拥有比特的截图,具有明确的每捕获资源限制。
接受本地空间 Uint8Array 只对普通 ArrayBuffer 的观看。
没有来源参考或可变的内部布弗返回。

~~~typescript
ByteSequence
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `static capture(source: Uint8Array, maxByteLength: number): ByteSequence` | 获得输入的字符在上限内,随后编辑保持独立的原文。 |
| `get byteLength: number` | — |
| `copyBytes(): Uint8Array<ArrayBuffer>` | 将保留的内容视为用于叙利亚列或比较的字符串。所有权遵守宣言。 返回一个新的呼叫器所有的泡沫,永远不会存储的泡沫。 |
| `copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer>` | 取出原件指定范围,用来部分阅读和转让资产。 复制(折扣、折扣 + 长度)无粘贴或随机折叠。最终允许零长度范围。这是本地内存访问,而不是ResourceResolver 或 Efficient Exchange readBlobRange 协议。 |
| `identify(): Promise<Readonly<ArtifactIdentity>>` | 以便随后可以相同的原件或相同的长度和哈什。 |

**使用的** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[声明](../../../../../../sdk/typescript/src/index.ts#L47) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[EN](../../../../en/sdk/reference/typescript/bytes.md#diagnostic) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#diagnostic) · [ES](../../../../es/sdk/reference/typescript/bytes.md#diagnostic)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

地方SDK代码和有限的解释,而不是线路协议诊断。

~~~typescript
Diagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: DiagnosticCode` | — |
| `message: string` | — |

**使用的** [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) · [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) · [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) · [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) · [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)

[声明](../../../../../../sdk/typescript/src/errors.ts#L19)

## DiagnosticCode

[EN](../../../../en/sdk/reference/typescript/bytes.md#diagnosticcode) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#diagnosticcode) · [ES](../../../../es/sdk/reference/typescript/bytes.md#diagnosticcode)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

地方发展诊断;这些不是交换协议线代码。

~~~typescript
type DiagnosticCode = | "SDK.INVALID_ARGUMENT" | "SDK.RESOURCE_LIMIT" | "SDK.OUT_OF_BOUNDS" | "SDK.UNSUPPORTED_BUFFER" | "SDK.CRYPTO_UNAVAILABLE" | "SDK.INVALID_JSON" | "SDK.DUPLICATE_KEY" | "SDK.NUMBER_RANGE" | "SDK.INVALID_STRUCTURE" | "SDK.UNSUPPORTED_FORMAT" | "SDK.INVALID_PACKAGE_HEADER" | "SDK.INVALID_MANIFEST" | "SDK.UNRESOLVED_RESOURCE" | "SDK.STALE_ARTIFACT" | "SDK.IDEMPOTENCY_CONFLICT"
~~~

[声明](../../../../../../sdk/typescript/src/errors.ts#L2)

## identifyBytes

[EN](../../../../en/sdk/reference/typescript/bytes.md#identifybytes) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#identifybytes) · [ES](../../../../es/sdk/reference/typescript/bytes.md#identifybytes)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

在等待消化之前复制输入,以便随后呼叫器的突变被隔离。

~~~typescript
identifyBytes(source: Uint8Array, maxByteLength: number): Promise<Readonly<ArtifactIdentity>>
~~~

**调用方式** `await identifyBytes(source, maxByteLength)`

**返回值** `Promise<Readonly<ArtifactIdentity>>`

[声明](../../../../../../sdk/typescript/src/index.ts#L125) · [操作约定](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[EN](../../../../en/sdk/reference/typescript/bytes.md#sdk_version) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/typescript/bytes.md#sdk_version)

**使用场景**　确认当前安装并运行的 SDK 版本。

**可以获得什么**　读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

SDK的语法版本,也提到在这个强制性的实施资料。

~~~typescript
SDK_VERSION: "1.1.11"
~~~

[声明](../../../../../../sdk/typescript/src/index.ts#L2) · [操作约定](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/typescript/bytes.md#sdkerror) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/typescript/bytes.md#sdkerror)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~typescript
SdkError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `diagnostic: Readonly<Diagnostic>` | — |
| `constructor(code: DiagnosticCode, message: string, readonly pointer?: string): SdkError` | — |

[声明](../../../../../../sdk/typescript/src/errors.ts#L24) · [操作约定](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
