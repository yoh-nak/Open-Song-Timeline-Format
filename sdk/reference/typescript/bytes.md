# TypeScript · Retain bytes and inspect diagnostics

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/bytes.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/bytes.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/bytes.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/bytes.md)

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [Diagnostic](#diagnostic) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [DiagnosticCode](#diagnosticcode) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [identifyBytes](#identifybytes) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [SDK_VERSION](#sdk_version) | 配布パッケージを正しく導入できたか確認したい | 実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。 |
| [SdkError](#sdkerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |

## ArtifactIdentity

**使う場面 / When to use**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの / Outcome**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Identity describes the complete original bytes; it grants no access.

~~~typescript
ArtifactIdentity
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sha256: string` | — |
| `byteLength: number` | — |

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)

[宣言 / Source](../../../sdk/typescript/src/index.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#identity-value)

## ByteSequence

**使う場面 / When to use**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの / Outcome**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

An owned byte snapshot, with an explicit per-capture resource bound.
Accepts local-realm Uint8Array views over ordinary ArrayBuffer only.
No source reference or mutable internal buffer is returned.

~~~typescript
ByteSequence
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `static capture(source: Uint8Array, maxByteLength: number): ByteSequence` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 |
| `get byteLength: number` | — |
| `copyBytes(): Uint8Array<ArrayBuffer>` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 Returns a new caller-owned buffer, never the stored buffer. |
| `copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer>` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 Copies [offset, offset + length) without clamping or implicit truncation. A zero-length range at the end is permitted. This is local memory access, not the ResourceResolver or Efficient Exchange readBlobRange protocol. |
| `identify(): Promise<Readonly<ArtifactIdentity>>` | 同一の原本かを後で照合できるように、長さとハッシュを取得する。 |

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[宣言 / Source](../../../sdk/typescript/src/index.ts#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

**使う場面 / When to use**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの / Outcome**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Local SDK code and bounded explanation, not a wire-protocol diagnostic.

~~~typescript
Diagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: DiagnosticCode` | — |
| `message: string` | — |

**この型を使う操作 / Used by** [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) · [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) · [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) · [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) · [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L19)

## DiagnosticCode

**使う場面 / When to use**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの / Outcome**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Local development diagnostics; these are not exchange-protocol wire codes.

~~~typescript
type DiagnosticCode = | "SDK.INVALID_ARGUMENT" | "SDK.RESOURCE_LIMIT" | "SDK.OUT_OF_BOUNDS" | "SDK.UNSUPPORTED_BUFFER" | "SDK.CRYPTO_UNAVAILABLE" | "SDK.INVALID_JSON" | "SDK.DUPLICATE_KEY" | "SDK.NUMBER_RANGE" | "SDK.INVALID_STRUCTURE" | "SDK.UNSUPPORTED_FORMAT" | "SDK.INVALID_PACKAGE_HEADER" | "SDK.INVALID_MANIFEST" | "SDK.UNRESOLVED_RESOURCE" | "SDK.STALE_ARTIFACT" | "SDK.IDEMPOTENCY_CONFLICT"
~~~

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L2)

## identifyBytes

**使う場面 / When to use**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの / Outcome**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

Copies the input before awaiting a digest, so later caller mutation is isolated.

~~~typescript
identifyBytes(source: Uint8Array, maxByteLength: number): Promise<Readonly<ArtifactIdentity>>
~~~

**呼び出し方 / Call** `await identifyBytes(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<ArtifactIdentity>>`

[宣言 / Source](../../../sdk/typescript/src/index.ts#L125) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [実際の呼び出し / Example](../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

**使う場面 / When to use**　配布パッケージを正しく導入できたか確認したい。

**得られるもの / Outcome**　実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~typescript
SDK_VERSION: "1.1.21"
~~~

[宣言 / Source](../../../sdk/typescript/src/index.ts#L2) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## SdkError

**使う場面 / When to use**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの / Outcome**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**仕様分野 / Area**　[SDK utilities](../../../docs/OVERVIEW.md#sdk)

~~~typescript
SdkError
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `diagnostic: Readonly<Diagnostic>` | — |
| `constructor(code: DiagnosticCode, message: string, readonly pointer?: string): SdkError` | — |

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L24) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)
