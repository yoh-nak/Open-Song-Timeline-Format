# Rust · preview · Retain bytes and inspect diagnostics

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

## ByteError

![ByteError · enum](../figures/rust/api-ByteError.svg)

Stable diagnostic categories shared with the other SDKs.

~~~rust
pub enum ByteError
~~~

**公開メンバー / Members**

- `InvalidArgument`
- `ResourceLimit`
- `OutOfBounds`
- `InvalidPackageHeader`
- `UnsupportedFormat`
- `InvalidManifest`
- `InvalidStructure`
- `UnresolvedResource`
- `StaleArtifact`
- `CryptoUnavailable`
- `pub fn code(self) -> &'static str`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteError.code](../figures/rust/api-ByteError.code.svg)

</details>

**この型を使う操作 / Used by** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip)

[宣言 / Source](../../../sdk/rust/src/lib.rs#L27)

## ByteSequence

![ByteSequence · struct](../figures/rust/api-ByteSequence.svg)

An owned snapshot of bytes captured before parsing or editing.

~~~rust
pub struct ByteSequence(Vec<u8>)
~~~

**公開メンバー / Members**

- `pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError>` — Capture an independent copy after checking the explicit byte limit.
- `pub fn byte_length(&self) -> u64`
- `pub fn as_bytes(&self) -> &[u8]` — Borrow the exact original bytes without granting mutable access.
- `pub fn copy_range( &self, offset: u64, length: u64, max_result_bytes: u64, ) -> Result<Vec<u8>, ByteError>` — Copy a half-open interval without clamping or truncation.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteSequence.capture](../figures/rust/api-ByteSequence.capture.svg)
![ByteSequence.byte_length](../figures/rust/api-ByteSequence.byte_length.svg)
![ByteSequence.as_bytes](../figures/rust/api-ByteSequence.as_bytes.svg)
![ByteSequence.copy_range](../figures/rust/api-ByteSequence.copy_range.svg)

</details>

**この型を使う操作 / Used by** [inspect_score_overview](score.md#inspect_score_overview) · [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[宣言 / Source](../../../sdk/rust/src/lib.rs#L67) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## sha256

![sha256 · function](../figures/rust/api-sha256.svg)

Compute SHA-256 over the exact input bytes for OSTF artifact identity.

~~~rust
pub fn sha256(bytes: &[u8]) -> Result<[u8; 32], ByteError>
~~~

**戻り値 / Returns** `Result<[u8; 32], ByteError>`

[宣言 / Source](../../../sdk/rust/src/sha256.rs#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#identity-value)
