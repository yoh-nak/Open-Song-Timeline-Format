# Rust · preview · Retain bytes and inspect diagnostics

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/rust/bytes.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/rust/bytes.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/rust/bytes.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/rust/bytes.md)

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [ByteError](#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [sha256](#sha256) | 素材の原本をRustで照合するため、ダイジェストだけを計算したい | 指定したバイト列のSHA-256を32バイトで得る。既知のダイジェストと比較して、素材が一致するかを判定できる。 |

## ByteError

**使う場面 / When to use**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの / Outcome**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Stable diagnostic categories shared with the other SDKs.

~~~rust
pub enum ByteError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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
| `pub fn code(self) -> &'static str` | 処理に失敗した理由を、アプリから判別できるエラーコードで取得する。 |

**この型を使う操作 / Used by** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [elapsed_sample_frames](score.md#elapsed_sample_frames) · [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言 / Source](../../../sdk/rust/src/lib.rs#L60) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

**使う場面 / When to use**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの / Outcome**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

An owned snapshot of bytes captured before parsing or editing.

~~~rust
pub struct ByteSequence(Vec<u8>)
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError>` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 Capture an independent copy after checking the explicit byte limit. |
| `pub fn byte_length(&self) -> u64` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |
| `pub fn as_bytes(&self) -> &[u8]` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 Borrow the exact original bytes without granting mutable access. |
| `pub fn copy_range( &self, offset: u64, length: u64, max_result_bytes: u64, ) -> Result<Vec<u8>, ByteError>` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 Copy a half-open interval without clamping or truncation. |

**この型を使う操作 / Used by** [elapsed_sample_frames](score.md#elapsed_sample_frames) · [inspect_score_overview](score.md#inspect_score_overview) · [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) · [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[宣言 / Source](../../../sdk/rust/src/lib.rs#L100) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## sha256

**使う場面 / When to use**　素材の原本をRustで照合するため、ダイジェストだけを計算したい。

**得られるもの / Outcome**　指定したバイト列のSHA-256を32バイトで得る。既知のダイジェストと比較して、素材が一致するかを判定できる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Compute SHA-256 over the exact input bytes for OSTF artifact identity.

~~~rust
pub fn sha256(bytes: &[u8]) -> Result<[u8; 32], ByteError>
~~~

**戻り値 / Returns** `Result<[u8; 32], ByteError>`

[宣言 / Source](../../../sdk/rust/src/sha256.rs#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)
