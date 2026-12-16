# Python · Retain bytes and inspect diagnostics

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/bytes.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/bytes.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/bytes.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/bytes.md)

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [Diagnostic](#diagnostic) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [identify_bytes](#identify_bytes) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [SDK_VERSION](#sdk_version) | 配布パッケージを正しく導入できたか確認したい | 実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。 |
| [SdkError](#sdkerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |

## ArtifactIdentity

**使う場面 / When to use**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの / Outcome**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Identity of complete original bytes. This is not authority to obtain them.

~~~python
ArtifactIdentity
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sha256: str` | — |
| `byte_length: int` | — |
| `as_dict(self) -> dict[str, str \| int]` | バイトの識別情報を、他の資料と照合しやすい辞書に変換する。 Return a new portable value with the shared byteLength spelling. |

**この型を使う操作 / Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L90) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#identity-value)

## ByteSequence

**使う場面 / When to use**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの / Outcome**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Owned immutable bytes with explicit capture and copy limits.

This bounded scaffold accepts bytes and bytearray only. A caller must not
mutate bytearray storage concurrently during capture. Shared memory,
arbitrary memoryview exporters, I/O and streaming are outside this API.

~~~python
ByteSequence
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, source: bytes \| bytearray, max_byte_length: int) -> None` | — |
| `@classmethod capture(cls, source: bytes \| bytearray, max_byte_length: int) -> 'ByteSequence'` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 |
| `byte_length: int (property)` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |
| `copy_bytes(self) -> bytes` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 Return immutable bytes. Identity may be reused because bytes cannot mutate. |
| `copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 Return [offset, offset + length), rejecting bounds rather than clamping. |
| `identify(self) -> ArtifactIdentity` | 同一の原本かを後で照合できるように、長さとハッシュを取得する。 |

**この型を使う操作 / Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [attach_draft_package_evidence](archive.md#attach_draft_package_evidence)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

**使う場面 / When to use**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの / Outcome**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Local SDK code and bounded explanation, not a wire-protocol diagnostic.

~~~python
Diagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `message: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L75)

## identify_bytes

**使う場面 / When to use**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの / Outcome**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Hash complete bytes without decoding, JSON parsing or normalization.

~~~python
identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity
~~~

**呼び出し方 / Call** `identify_bytes(source, max_byte_length)`

**戻り値 / Returns** `ArtifactIdentity`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L162) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_native_note_split.py#L117)

## SDK_VERSION

**使う場面 / When to use**　配布パッケージを正しく導入できたか確認したい。

**得られるもの / Outcome**　実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~python
SDK_VERSION = '1.1.17'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L7) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## SdkError

**使う場面 / When to use**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの / Outcome**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

~~~python
SdkError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, code: str, message: str, *, pointer: str \| None=None) -> None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L82) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)
