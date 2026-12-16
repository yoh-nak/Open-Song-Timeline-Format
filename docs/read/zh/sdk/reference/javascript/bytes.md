<a id="javascript--retain-bytes-and-inspect-diagnostics"></a>
# JavaScript · 保留原始字节并查看诊断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](bytes.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/bytes.md)



保留原始字节并查看诊断

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ByteSequence](#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [identifyBytes](#identifybytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [SDK_VERSION](#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |

## ByteSequence

[EN](../../../../en/sdk/reference/javascript/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/javascript/bytes.md#bytesequence)

**使用场景**　调用方修改输入缓冲区后仍可复用初次读取的原件。

**可以获得什么**　在指定上限内保留原始字节，以后可按区间读取。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

一张拥有比特的截图,具有明确的每捕获资源限制。
接受本地空间 Uint8Array 只对普通 ArrayBuffer 的观看。
没有来源参考或可变的内部布弗返回。

~~~js
ByteSequence
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `ByteSequence.capture(source, maxByteLength)` | 获得输入的字符在上限内,随后编辑保持独立的原文。 |
| `instance.byteLength` | — |
| `instance.copyBytes()` | 将保留的内容视为用于叙利亚列或比较的字符串。所有权遵守宣言。 返回一个新的呼叫器所有的泡沫,永远不会存储的泡沫。 |
| `instance.copyRange(offset, length, maxResultBytes)` | 取出原件指定范围,用来部分阅读和转让资产。 复制(折扣、折扣 + 长度)无粘贴或随机折叠。最终允许零长度范围。这是本地内存访问,而不是ResourceResolver 或 Efficient Exchange readBlobRange 协议。 |
| `instance.identify()` | 以便随后可以相同的原件或相同的长度和哈什。 |

**使用的** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[声明](../../../../../../sdk/typescript/src/index.ts#L47) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## identifyBytes

[EN](../../../../en/sdk/reference/javascript/bytes.md#identifybytes) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#identifybytes) · [ES](../../../../es/sdk/reference/javascript/bytes.md#identifybytes)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

在等待消化之前复制输入,以便随后呼叫器的突变被隔离。

~~~js
await identifyBytes(source, maxByteLength)
~~~

**返回值** `Promise<Readonly<ArtifactIdentity>>`

[声明](../../../../../../sdk/typescript/src/index.ts#L125) · [操作约定](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [调用示例](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[EN](../../../../en/sdk/reference/javascript/bytes.md#sdk_version) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/javascript/bytes.md#sdk_version)

**使用场景**　确认当前安装并运行的 SDK 版本。

**可以获得什么**　读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

SDK的语法版本,也提到在这个强制性的实施资料。

~~~js
SDK_VERSION: "1.1.19"
~~~

[声明](../../../../../../sdk/typescript/src/index.ts#L2) · [操作约定](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/javascript/bytes.md#sdkerror) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/javascript/bytes.md#sdkerror)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~js
SdkError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `instance.diagnostic` | — |
| `new SdkError(code, message, pointer)` | — |

[声明](../../../../../../sdk/typescript/src/errors.ts#L24) · [操作约定](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
