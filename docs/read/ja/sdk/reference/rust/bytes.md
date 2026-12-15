<a id="rust--preview--retain-bytes-and-inspect-diagnostics"></a>
# Rust（プレビュー） · 原本のバイト・版・診断を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/bytes.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/rust/bytes.md)



原本のバイト・版・診断を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ByteError](#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [sha256](#sha256) | 素材の原本をRustで照合するため、ダイジェストだけを計算したい。 | 指定したバイト列のSHA-256を32バイトで得る。既知のダイジェストと比較して、素材が一致するかを判定できる。 |

## ByteError

[EN](../../../../en/sdk/reference/rust/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/rust/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#byteerror)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

安定した診断カテゴリは他のSDKと共有されます。

~~~rust
pub enum ByteError
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [elapsed_sample_frames](score.md#elapsed_sample_frames) · [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言](../../../../../../sdk/rust/src/lib.rs#L60) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[EN](../../../../en/sdk/reference/rust/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/rust/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#bytesequence)

**使う場面**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

パルシングまたは編集前に捕獲されたバイトの独自のスナップショット。

~~~rust
pub struct ByteSequence(Vec<u8>)
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError>` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 明確なバイト制限を確認した後、独立したコピーを記録します。 |
| `pub fn byte_length(&self) -> u64` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |
| `pub fn as_bytes(&self) -> &[u8]` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 正確なオリジナルのバイトを貸し出し、変動可能なアクセスを提供しない。 |
| `pub fn copy_range( &self, offset: u64, length: u64, max_result_bytes: u64, ) -> Result<Vec<u8>, ByteError>` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 半開いた間隔をコピーし、粘着や振り回しなしに。 |

**この型を使う操作** [elapsed_sample_frames](score.md#elapsed_sample_frames) · [inspect_score_overview](score.md#inspect_score_overview) · [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) · [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[宣言](../../../../../../sdk/rust/src/lib.rs#L100) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## sha256

[EN](../../../../en/sdk/reference/rust/bytes.md#sha256) · [ES](../../../../es/sdk/reference/rust/bytes.md#sha256) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#sha256)

**使う場面**　素材の原本をRustで照合するため、ダイジェストだけを計算したい。

**得られるもの**　指定したバイト列のSHA-256を32バイトで得る。既知のダイジェストと比較して、素材が一致するかを判定できる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

SHA-256 を OSTF アイデンティティの正確な入力バイト上に計算します。

~~~rust
pub fn sha256(bytes: &[u8]) -> Result<[u8; 32], ByteError>
~~~

**戻り値** `Result<[u8; 32], ByteError>`

[宣言](../../../../../../sdk/rust/src/sha256.rs#L47) · [操作の契約](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)
