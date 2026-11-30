# C++ · preview · Retain bytes and inspect diagnostics

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

## ArtifactIdentity

![ArtifactIdentity · struct](../figures/cpp/api-ArtifactIdentity.svg)

~~~cpp
struct ArtifactIdentity final
~~~

**公開メンバー / Members**

- `std::uint64_t byteLength`
- `std::string sha256`

[宣言 / Source](../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#identity-value)

## ByteError

![ByteError · class](../figures/cpp/api-ByteError.svg)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**公開メンバー / Members**

- `explicit ByteError(const char* code)`
- `const char* code() const noexcept`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteError.ByteError](../figures/cpp/api-ByteError.ByteError.svg)
![ByteError.code](../figures/cpp/api-ByteError.code.svg)

</details>

[宣言 / Source](../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13)

## ByteSequence

![ByteSequence · class](../figures/cpp/api-ByteSequence.svg)

An owned original-byte snapshot for control-thread readers and editors.

~~~cpp
class ByteSequence final
~~~

**公開メンバー / Members**

- `using Bytes = std::vector<std::uint8_t>`
- `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)`
- `std::uint64_t byteLength() const noexcept`
- `Bytes copyBytes() const`
- `ArtifactIdentity identify() const` — Compute the full identity using the linked host platform implementation.
- `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — Copy a half-open interval without clamping, including empty ranges at the end.
- `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteSequence.capture](../figures/cpp/api-ByteSequence.capture.svg)
![ByteSequence.byteLength](../figures/cpp/api-ByteSequence.byteLength.svg)
![ByteSequence.copyBytes](../figures/cpp/api-ByteSequence.copyBytes.svg)
![ByteSequence.identify](../figures/cpp/api-ByteSequence.identify.svg)
![ByteSequence.copyRange](../figures/cpp/api-ByteSequence.copyRange.svg)
![ByteSequence.snapshotRange](../figures/cpp/api-ByteSequence.snapshotRange.svg)

</details>

**この型を使う操作 / Used by** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[宣言 / Source](../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)
