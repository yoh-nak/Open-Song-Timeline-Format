<a id="c--preview--retain-bytes-and-inspect-diagnostics"></a>
# C++（预览） · 保留原始字节并查看诊断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](bytes.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/cpp/bytes.md)



保留原始字节并查看诊断

[当前编程语言索引](README.md)

## ArtifactIdentity

[EN](../../../../en/sdk/reference/cpp/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/cpp/bytes.md#artifactidentity)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**公开成员**

- `std::uint64_t byteLength`
- `std::string sha256`

[声明](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [操作约定](../../API_REFERENCE.md#identity-value)

## ByteError

[EN](../../../../en/sdk/reference/cpp/bytes.md#byteerror) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/cpp/bytes.md#byteerror)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**公开成员**

- `explicit ByteError(const char* code)`
- `const char* code() const noexcept` — 通过应用程序识别错误代码获取处理失败的原因。

[声明](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13)

## ByteSequence

[EN](../../../../en/sdk/reference/cpp/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/cpp/bytes.md#bytesequence)

**使用场景**　调用方修改输入缓冲区后仍可复用初次读取的原件。

**可以获得什么**　在指定上限内保留原始字节，以后可按区间读取。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

一个独特的原始字符串截图为控制带读者和编辑。

~~~cpp
class ByteSequence final
~~~

**公开成员**

- `using Bytes = std::vector<std::uint8_t>`
- `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` — 获得输入的字符在上限内,随后编辑保持独立的原文。
- `std::uint64_t byteLength() const noexcept` — 查看资产和原始字符的数量,并确定要阅读的范围。
- `Bytes copyBytes() const` — 将保留的内容视为用于叙利亚列或比较的字符串。所有权遵守宣言。
- `ArtifactIdentity identify() const` — 以便随后可以相同的原件或相同的长度和哈什。 使用链接托管平台实施计算完整身份。
- `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — 取出原件指定范围,用来部分阅读和转让资产。 复制一个半开放间隔,没有粘贴,包括空的范围在结尾。
- `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — 取出原件指定范围,用来部分阅读和转让资产。

**使用的** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[声明](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [操作约定](../../API_REFERENCE.md#byte-and-identity-apis)
