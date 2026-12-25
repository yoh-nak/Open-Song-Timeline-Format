<a id="python--retain-bytes-and-inspect-diagnostics"></a>
# Python · 保留原始字节并查看诊断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](bytes.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/bytes.md)



保留原始字节并查看诊断

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [ByteSequence](#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [Diagnostic](#diagnostic) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [identify_bytes](#identify_bytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [SDK_VERSION](#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/python/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/python/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/python/bytes.md#artifactidentity)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

完整的原始比特的身份。这不是权力来获得它们。

~~~python
ArtifactIdentity
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sha256: str` | — |
| `byte_length: int` | — |
| `as_dict(self) -> dict[str, str \| int]` | 将工作识别信息转换为与其他材料相匹配的词典。 返回一个新的可移动值与共享字节长度输入。 |

**使用的** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob)

[声明](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L90) · [操作约定](../../API_REFERENCE.md#identity-value)

## ByteSequence

[EN](../../../../en/sdk/reference/python/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/python/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/python/bytes.md#bytesequence)

**使用场景**　调用方修改输入缓冲区后仍可复用初次读取的原件。

**可以获得什么**　在指定上限内保留原始字节，以后可按区间读取。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

拥有不可变的比特,具有明确的捕获和复制限制。

这个有限的架子只接受比特和比特拉。一个召唤者不应该
在捕获期间,相互调整比特雷存储。共享记忆,
任意的内存视图出口商、I/O 和流媒体在此 API 之外。

~~~python
ByteSequence
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, source: bytes \| bytearray, max_byte_length: int) -> None` | — |
| `@classmethod capture(cls, source: bytes \| bytearray, max_byte_length: int) -> 'ByteSequence'` | 获得输入的字符在上限内,随后编辑保持独立的原文。 |
| `byte_length: int (property)` | 查看资产和原始字符的数量,并确定要阅读的范围。 |
| `copy_bytes(self) -> bytes` | 将保留的内容视为用于叙利亚列或比较的字符串。所有权遵守宣言。 返回不可变的比特。身份可以重复使用,因为比特不能转换。 |
| `copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes` | 取出原件指定范围,用来部分阅读和转让资产。 返回(折扣,折扣 + 长度),拒绝限制而不是粘贴。 |
| `identify(self) -> ArtifactIdentity` | 以便随后可以相同的原件或相同的长度和哈什。 |

**使用的** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [attach_draft_package_evidence](archive.md#attach_draft_package_evidence)

[声明](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L110) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[EN](../../../../en/sdk/reference/python/bytes.md#diagnostic) · [JA](../../../../ja/sdk/reference/python/bytes.md#diagnostic) · [ES](../../../../es/sdk/reference/python/bytes.md#diagnostic)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

地方SDK代码和有限的解释,而不是线路协议诊断。

~~~python
Diagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `message: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L75)

## identify_bytes

[EN](../../../../en/sdk/reference/python/bytes.md#identify_bytes) · [JA](../../../../ja/sdk/reference/python/bytes.md#identify_bytes) · [ES](../../../../es/sdk/reference/python/bytes.md#identify_bytes)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

查找完整的比特,没有解码、JSON分割或正常化。

~~~python
identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity
~~~

**调用方式** `identify_bytes(source, max_byte_length)`

**返回值** `ArtifactIdentity`

[声明](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L162) · [操作约定](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [调用示例](../../../../../../examples/sdk/tools-editing/check_native_note_split.py#L117)

## SDK_VERSION

[EN](../../../../en/sdk/reference/python/bytes.md#sdk_version) · [JA](../../../../ja/sdk/reference/python/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/python/bytes.md#sdk_version)

**使用场景**　确认当前安装并运行的 SDK 版本。

**可以获得什么**　读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

SDK的语法版本,也提到在这个强制性的实施资料。

~~~python
SDK_VERSION = '1.1.28'
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L7) · [操作约定](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/python/bytes.md#sdkerror) · [JA](../../../../ja/sdk/reference/python/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/python/bytes.md#sdkerror)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~python
SdkError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, code: str, message: str, *, pointer: str \| None=None) -> None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L82) · [操作约定](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
