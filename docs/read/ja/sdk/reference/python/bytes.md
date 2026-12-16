<a id="python--retain-bytes-and-inspect-diagnostics"></a>
# Python · 原本のバイト・版・診断を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/bytes.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/bytes.md)



原本のバイト・版・診断を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [Diagnostic](#diagnostic) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [identify_bytes](#identify_bytes) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [SDK_VERSION](#sdk_version) | 配布パッケージを正しく導入できたか確認したい。 | 実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。 |
| [SdkError](#sdkerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/python/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/python/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/python/bytes.md#artifactidentity)

**使う場面**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

オリジナルバイトの完全なアイデンティティこれらを取得する権限はない。

~~~python
ArtifactIdentity
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `sha256: str` | — |
| `byte_length: int` | — |
| `as_dict(self) -> dict[str, str \| int]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 新しいポータブル値を共有バイトで返信します長さスプレー。 |

**この型を使う操作** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob)

[宣言](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L90) · [操作の契約](../../API_REFERENCE.md#identity-value)

## ByteSequence

[EN](../../../../en/sdk/reference/python/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/python/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/python/bytes.md#bytesequence)

**使う場面**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

明確なキャプチャとコピー制限を有する無変なバイトを所有する。

この限られたスケールは、ビットとバイターレイだけを受け入れる。呼び出しは必要ない。
キャプチャの間にバイトレイの保存を同時に変換する。共通の記憶、
任意のメモリビューエクスポート、I/Oおよびストリーミングは、このAPIの外にあります。

~~~python
ByteSequence
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, source: bytes \| bytearray, max_byte_length: int) -> None` | — |
| `@classmethod capture(cls, source: bytes \| bytearray, max_byte_length: int) -> 'ByteSequence'` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 |
| `byte_length: int (property)` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |
| `copy_bytes(self) -> bytes` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 変えられないバイトを返す。アイデンティティは、バイトが変換できないため再利用することができます。 |
| `copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 返し(オフセット、オフセット+長さ)は、粘着の代わりに限界を拒否する。 |
| `identify(self) -> ArtifactIdentity` | 同一の原本かを後で照合できるように、長さとハッシュを取得する。 |

**この型を使う操作** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [attach_draft_package_evidence](archive.md#attach_draft_package_evidence)

[宣言](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L110) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[EN](../../../../en/sdk/reference/python/bytes.md#diagnostic) · [ES](../../../../es/sdk/reference/python/bytes.md#diagnostic) · [ZH](../../../../zh/sdk/reference/python/bytes.md#diagnostic)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

地元のSDKコードと制限された説明ではなく、電線プロトコル診断です。

~~~python
Diagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `message: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L75)

## identify_bytes

[EN](../../../../en/sdk/reference/python/bytes.md#identify_bytes) · [ES](../../../../es/sdk/reference/python/bytes.md#identify_bytes) · [ZH](../../../../zh/sdk/reference/python/bytes.md#identify_bytes)

**使う場面**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

解読、JSONパーシング、または標準化なしで完全なバイトをハッシュします。

~~~python
identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity
~~~

**呼び出し方** `identify_bytes(source, max_byte_length)`

**戻り値** `ArtifactIdentity`

[宣言](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L162) · [操作の契約](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_native_note_split.py#L117)

## SDK_VERSION

[EN](../../../../en/sdk/reference/python/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/python/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/python/bytes.md#sdk_version)

**使う場面**　配布パッケージを正しく導入できたか確認したい。

**得られるもの**　実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

SDKのセマンティックバージョンは、この結びつきの実施プロファイルにも記載されています。

~~~python
SDK_VERSION = '1.1.10'
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L7) · [操作の契約](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/python/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/python/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/python/bytes.md#sdkerror)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

~~~python
SdkError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, code: str, message: str, *, pointer: str \| None=None) -> None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L82) · [操作の契約](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
