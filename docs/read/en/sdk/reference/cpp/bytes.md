# C++ · preview · Retain bytes and inspect diagnostics

[![English](../../../../../images/nav/lang-en.svg)](bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/bytes.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/cpp/bytes.md)



Retain bytes and inspect diagnostics

[Binding index](README.md)

## ArtifactIdentity

[JA](../../../../ja/sdk/reference/cpp/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/cpp/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#artifactidentity)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**Public members**

- `std::uint64_t byteLength`
- `std::string sha256`

[Declaration](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [Operation contract](../../API_REFERENCE.md#identity-value)

## ByteError

[JA](../../../../ja/sdk/reference/cpp/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/cpp/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#byteerror)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**Public members**

- `explicit ByteError(const char* code)`
- `const char* code() const noexcept` — Obtain the reason for failure in processing with error code that can be identified by the application.

[Declaration](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13)

## ByteSequence

[JA](../../../../ja/sdk/reference/cpp/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/cpp/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#bytesequence)

**When to use**　Keep the original bytes after the caller changes its input buffer.

**What you get**　Retain the bytes within the specified limit and read ranges from them later.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

An owned original-byte snapshot for control-thread readers and editors.

~~~cpp
class ByteSequence final
~~~

**Public members**

- `using Bytes = std::vector<std::uint8_t>`
- `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` — Get the input bits within the upper limit and keep the original independent of the subsequent editing.
- `std::uint64_t byteLength() const noexcept` — Check the asset and the original byte number and determine the scope to read.
- `Bytes copyBytes() const` — Refer to the content kept as a byte line used for series and comparisons. Property is in accordance with the Declaration.
- `ArtifactIdentity identify() const` — Get the length and hash so that you can later match the same original. Compute the full identity using the linked host platform implementation.
- `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — Remove the specific range of the original and use it to read and transfer parts of the asset. Copy a half-open interval without clamping, including empty ranges at the end.
- `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — Remove the specific range of the original and use it to read and transfer parts of the asset.

**Used by** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[Declaration](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [Operation contract](../../API_REFERENCE.md#byte-and-identity-apis)
