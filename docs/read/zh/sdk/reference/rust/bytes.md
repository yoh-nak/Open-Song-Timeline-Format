<a id="rust--preview--retain-bytes-and-inspect-diagnostics"></a>
# Rust（预览） · 保留原始字节并查看诊断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](bytes.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/rust/bytes.md)



保留原始字节并查看诊断

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ByteError](#byteerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [ByteSequence](#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [sha256](#sha256) | 在 Rust 中计算摘要以核对原始素材。 | 取得 32 字节的 SHA-256 摘要，与已知摘要比较。 |

## ByteError

[EN](../../../../en/sdk/reference/rust/bytes.md#byteerror) · [JA](../../../../ja/sdk/reference/rust/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/rust/bytes.md#byteerror)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

稳定诊断类别与其他SDK共享。

~~~rust
pub enum ByteError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `InvalidArgument` | — |
| `ResourceLimit` | — |
| `OutOfBounds` | — |
| `InvalidPackageHeader` | — |
| `UnsupportedFormat` | — |
| `InvalidManifest` | — |
| `InvalidStructure` | — |
| `UnresolvedResource` | — |
| `StaleArtifact` | — |
| `CryptoUnavailable` | — |
| `pub fn code(self) -> &'static str` | 通过应用程序识别错误代码获取处理失败的原因。 |

**使用的** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [elapsed_sample_frames](score.md#elapsed_sample_frames) · [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[声明](../../../../../../sdk/rust/src/lib.rs#L60) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[EN](../../../../en/sdk/reference/rust/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/rust/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/rust/bytes.md#bytesequence)

**使用场景**　调用方修改输入缓冲区后仍可复用初次读取的原件。

**可以获得什么**　在指定上限内保留原始字节，以后可按区间读取。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

拍摄在编辑或编辑之前捕获的比特的独家截图。

~~~rust
pub struct ByteSequence(Vec<u8>)
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError>` | 获得输入的字符在上限内,随后编辑保持独立的原文。 查找一个独立的副本后检查明确的比特限制。 |
| `pub fn byte_length(&self) -> u64` | 查看资产和原始字符的数量,并确定要阅读的范围。 |
| `pub fn as_bytes(&self) -> &[u8]` | 将保留的内容视为用于叙利亚列或比较的字符串。所有权遵守宣言。 借用准确的原始比特,而无需提供可变的访问。 |
| `pub fn copy_range( &self, offset: u64, length: u64, max_result_bytes: u64, ) -> Result<Vec<u8>, ByteError>` | 取出原件指定范围,用来部分阅读和转让资产。 复制半开放间隔,无粘贴或折叠。 |

**使用的** [elapsed_sample_frames](score.md#elapsed_sample_frames) · [inspect_score_overview](score.md#inspect_score_overview) · [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) · [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[声明](../../../../../../sdk/rust/src/lib.rs#L100) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## sha256

[EN](../../../../en/sdk/reference/rust/bytes.md#sha256) · [JA](../../../../ja/sdk/reference/rust/bytes.md#sha256) · [ES](../../../../es/sdk/reference/rust/bytes.md#sha256)

**使用场景**　在 Rust 中计算摘要以核对原始素材。

**可以获得什么**　取得 32 字节的 SHA-256 摘要，与已知摘要比较。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

计算 SHA-256 在 OSTF 物品身份的准确输入比特上。

~~~rust
pub fn sha256(bytes: &[u8]) -> Result<[u8; 32], ByteError>
~~~

**返回值** `Result<[u8; 32], ByteError>`

[声明](../../../../../../sdk/rust/src/sha256.rs#L47) · [操作约定](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)
