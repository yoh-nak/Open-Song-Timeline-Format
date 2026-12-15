# Rust · preview · Retain bytes and inspect diagnostics

[![English](../../../../../images/nav/lang-en.svg)](bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/bytes.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/rust/bytes.md)



Retain bytes and inspect diagnostics

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [ByteError](#byteerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [ByteSequence](#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [sha256](#sha256) | Compute a digest in Rust to compare original asset bytes. | Get the 32-byte SHA-256 digest and compare it with a known digest. |

## ByteError

[JA](../../../../ja/sdk/reference/rust/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/rust/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#byteerror)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Stable diagnostic categories shared with the other SDKs.

~~~rust
pub enum ByteError
~~~

**Public members**

| Declaration | Description |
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
| `pub fn code(self) -> &'static str` | Obtain the reason for failure in processing with error code that can be identified by the application. |

**Used by** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [elapsed_sample_frames](score.md#elapsed_sample_frames) · [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[Declaration](../../../../../../sdk/rust/src/lib.rs#L60) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[JA](../../../../ja/sdk/reference/rust/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/rust/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#bytesequence)

**When to use**　Keep the original bytes after the caller changes its input buffer.

**What you get**　Retain the bytes within the specified limit and read ranges from them later.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

An owned snapshot of bytes captured before parsing or editing.

~~~rust
pub struct ByteSequence(Vec<u8>)
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError>` | Get the input bits within the upper limit and keep the original independent of the subsequent editing. Capture an independent copy after checking the explicit byte limit. |
| `pub fn byte_length(&self) -> u64` | Check the asset and the original byte number and determine the scope to read. |
| `pub fn as_bytes(&self) -> &[u8]` | Refer to the content kept as a byte line used for series and comparisons. Property is in accordance with the Declaration. Borrow the exact original bytes without granting mutable access. |
| `pub fn copy_range( &self, offset: u64, length: u64, max_result_bytes: u64, ) -> Result<Vec<u8>, ByteError>` | Remove the specific range of the original and use it to read and transfer parts of the asset. Copy a half-open interval without clamping or truncation. |

**Used by** [elapsed_sample_frames](score.md#elapsed_sample_frames) · [inspect_score_overview](score.md#inspect_score_overview) · [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) · [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[Declaration](../../../../../../sdk/rust/src/lib.rs#L100) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## sha256

[JA](../../../../ja/sdk/reference/rust/bytes.md#sha256) · [ES](../../../../es/sdk/reference/rust/bytes.md#sha256) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#sha256)

**When to use**　Compute a digest in Rust to compare original asset bytes.

**What you get**　Get the 32-byte SHA-256 digest and compare it with a known digest.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Compute SHA-256 over the exact input bytes for OSTF artifact identity.

~~~rust
pub fn sha256(bytes: &[u8]) -> Result<[u8; 32], ByteError>
~~~

**Returns** `Result<[u8; 32], ByteError>`

[Declaration](../../../../../../sdk/rust/src/sha256.rs#L47) · [Operation contract](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)
