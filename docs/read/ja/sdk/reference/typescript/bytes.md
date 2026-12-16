<a id="typescript--retain-bytes-and-inspect-diagnostics"></a>
# TypeScript · 原本のバイト・版・診断を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/bytes.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/bytes.md)



原本のバイト・版・診断を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [Diagnostic](#diagnostic) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [DiagnosticCode](#diagnosticcode) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [identifyBytes](#identifybytes) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [SDK_VERSION](#sdk_version) | 配布パッケージを正しく導入できたか確認したい。 | 実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。 |
| [SdkError](#sdkerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/typescript/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/typescript/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#artifactidentity)

**使う場面**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

アイデンティティは、オリジナルのバイトを完全に記述し、アクセスがありません。

~~~typescript
ArtifactIdentity
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `sha256: string` | — |
| `byteLength: number` | — |

**この型を使う操作** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)

[宣言](../../../../../../sdk/typescript/src/index.ts#L28) · [操作の契約](../../API_REFERENCE.md#identity-value)

## ByteSequence

[EN](../../../../en/sdk/reference/typescript/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/typescript/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#bytesequence)

**使う場面**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

独自のバイトのスナップショットで、明確なキャプチャリソースリンクがあります。
通常の ArrayBuffer を超える Uint8Array ビューのみを受け入れる。
変換可能な内部バッファーまたはソース参照は返されません。

~~~typescript
ByteSequence
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `static capture(source: Uint8Array, maxByteLength: number): ByteSequence` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 |
| `get byteLength: number` | — |
| `copyBytes(): Uint8Array<ArrayBuffer>` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 新しい呼び出し所有のバッファー、決して保存されたバッファーを返す。 |
| `copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer>` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 コピー(オフセット、オフセット + 長さ)は、粘着または暗示的な曲がりなし。最後にゼロの長さの範囲が許可されます。これがローカルメモリアクセスであり、ResourceResolverまたはEfficient Exchange readBlobRangeプロトコルではありません。 |
| `identify(): Promise<Readonly<ArtifactIdentity>>` | 同一の原本かを後で照合できるように、長さとハッシュを取得する。 |

**この型を使う操作** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[宣言](../../../../../../sdk/typescript/src/index.ts#L47) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[EN](../../../../en/sdk/reference/typescript/bytes.md#diagnostic) · [ES](../../../../es/sdk/reference/typescript/bytes.md#diagnostic) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#diagnostic)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

地元のSDKコードと制限された説明ではなく、電線プロトコル診断です。

~~~typescript
Diagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: DiagnosticCode` | — |
| `message: string` | — |

**この型を使う操作** [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) · [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) · [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) · [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) · [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)

[宣言](../../../../../../sdk/typescript/src/errors.ts#L19)

## DiagnosticCode

[EN](../../../../en/sdk/reference/typescript/bytes.md#diagnosticcode) · [ES](../../../../es/sdk/reference/typescript/bytes.md#diagnosticcode) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#diagnosticcode)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

地元開発診断;これらは交換プロトコル線コードではありません。

~~~typescript
type DiagnosticCode = | "SDK.INVALID_ARGUMENT" | "SDK.RESOURCE_LIMIT" | "SDK.OUT_OF_BOUNDS" | "SDK.UNSUPPORTED_BUFFER" | "SDK.CRYPTO_UNAVAILABLE" | "SDK.INVALID_JSON" | "SDK.DUPLICATE_KEY" | "SDK.NUMBER_RANGE" | "SDK.INVALID_STRUCTURE" | "SDK.UNSUPPORTED_FORMAT" | "SDK.INVALID_PACKAGE_HEADER" | "SDK.INVALID_MANIFEST" | "SDK.UNRESOLVED_RESOURCE" | "SDK.STALE_ARTIFACT" | "SDK.IDEMPOTENCY_CONFLICT"
~~~

[宣言](../../../../../../sdk/typescript/src/errors.ts#L2)

## identifyBytes

[EN](../../../../en/sdk/reference/typescript/bytes.md#identifybytes) · [ES](../../../../es/sdk/reference/typescript/bytes.md#identifybytes) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#identifybytes)

**使う場面**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

消化を待つ前に入力をコピーするので、その後の呼び出し変異が隔離されます。

~~~typescript
identifyBytes(source: Uint8Array, maxByteLength: number): Promise<Readonly<ArtifactIdentity>>
~~~

**呼び出し方** `await identifyBytes(source, maxByteLength)`

**戻り値** `Promise<Readonly<ArtifactIdentity>>`

[宣言](../../../../../../sdk/typescript/src/index.ts#L125) · [操作の契約](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [実際の呼び出し](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[EN](../../../../en/sdk/reference/typescript/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/typescript/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#sdk_version)

**使う場面**　配布パッケージを正しく導入できたか確認したい。

**得られるもの**　実行中のSDKの版を表示できる。対応するOSTF文書の版は能力宣言から確認する。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

SDKのセマンティックバージョンは、この結びつきの実施プロファイルにも記載されています。

~~~typescript
SDK_VERSION: "1.1.20"
~~~

[宣言](../../../../../../sdk/typescript/src/index.ts#L2) · [操作の契約](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/typescript/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/typescript/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#sdkerror)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

~~~typescript
SdkError
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `diagnostic: Readonly<Diagnostic>` | — |
| `constructor(code: DiagnosticCode, message: string, readonly pointer?: string): SdkError` | — |

[宣言](../../../../../../sdk/typescript/src/errors.ts#L24) · [操作の契約](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
