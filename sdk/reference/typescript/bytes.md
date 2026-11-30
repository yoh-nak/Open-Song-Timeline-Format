# TypeScript · Retain bytes and inspect diagnostics

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

## ArtifactIdentity

![ArtifactIdentity · interface](../figures/typescript/api-ArtifactIdentity.svg)

Identity describes the complete original bytes; it grants no access.

~~~typescript
ArtifactIdentity
~~~

**公開メンバー / Members**

- `sha256: string`
- `byteLength: number`

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)

[宣言 / Source](../../../sdk/typescript/src/index.ts#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#identity-value)

## ByteSequence

![ByteSequence · class](../figures/typescript/api-ByteSequence.svg)

An owned byte snapshot, with an explicit per-capture resource bound.
Accepts local-realm Uint8Array views over ordinary ArrayBuffer only.
No source reference or mutable internal buffer is returned.

~~~typescript
ByteSequence
~~~

**公開メンバー / Members**

- `static capture(source: Uint8Array, maxByteLength: number): ByteSequence`
- `get byteLength: number`
- `copyBytes(): Uint8Array<ArrayBuffer>` — Returns a new caller-owned buffer, never the stored buffer.
- `copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer>` — Copies [offset, offset + length) without clamping or implicit truncation. A zero-length range at the end is permitted. This is local memory access, not the ResourceResolver or Efficient Exchange readBlobRange protocol.
- `identify(): Promise<Readonly<ArtifactIdentity>>`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteSequence.capture](../figures/typescript/api-ByteSequence.capture.svg)
![ByteSequence.copyBytes](../figures/typescript/api-ByteSequence.copyBytes.svg)
![ByteSequence.copyRange](../figures/typescript/api-ByteSequence.copyRange.svg)
![ByteSequence.identify](../figures/typescript/api-ByteSequence.identify.svg)

</details>

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[宣言 / Source](../../../sdk/typescript/src/index.ts#L36) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## Diagnostic

![Diagnostic · interface](../figures/typescript/api-Diagnostic.svg)

Local SDK code and bounded explanation, not a wire-protocol diagnostic.

~~~typescript
Diagnostic
~~~

**公開メンバー / Members**

- `code: DiagnosticCode`
- `message: string`

**この型を使う操作 / Used by** [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) · [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) · [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) · [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) · [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L19)

## DiagnosticCode

![DiagnosticCode · type](../figures/typescript/api-DiagnosticCode.svg)

Local development diagnostics; these are not exchange-protocol wire codes.

~~~typescript
type DiagnosticCode = | "SDK.INVALID_ARGUMENT" | "SDK.RESOURCE_LIMIT" | "SDK.OUT_OF_BOUNDS" | "SDK.UNSUPPORTED_BUFFER" | "SDK.CRYPTO_UNAVAILABLE" | "SDK.INVALID_JSON" | "SDK.DUPLICATE_KEY" | "SDK.NUMBER_RANGE" | "SDK.INVALID_STRUCTURE" | "SDK.UNSUPPORTED_FORMAT" | "SDK.INVALID_PACKAGE_HEADER" | "SDK.INVALID_MANIFEST" | "SDK.UNRESOLVED_RESOURCE" | "SDK.STALE_ARTIFACT" | "SDK.IDEMPOTENCY_CONFLICT"
~~~

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L2)

## identifyBytes

![identifyBytes · function](../figures/typescript/api-identifyBytes.svg)

Copies the input before awaiting a digest, so later caller mutation is isolated.

~~~typescript
identifyBytes(source: Uint8Array, maxByteLength: number): Promise<Readonly<ArtifactIdentity>>
~~~

**呼び出し方 / Call** `await identifyBytes(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<ArtifactIdentity>>`

[宣言 / Source](../../../sdk/typescript/src/index.ts#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L227)

## SDK_VERSION

![SDK_VERSION · value](../figures/typescript/api-SDK_VERSION.svg)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~typescript
SDK_VERSION: "0.3.0"
~~~

[宣言 / Source](../../../sdk/typescript/src/index.ts#L2) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## SdkError

![SdkError · class](../figures/typescript/api-SdkError.svg)

~~~typescript
SdkError
~~~

**公開メンバー / Members**

- `diagnostic: Readonly<Diagnostic>`
- `constructor(code: DiagnosticCode, message: string, readonly pointer?: string): SdkError`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![SdkError.constructor](../figures/typescript/api-SdkError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L24) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#local-diagnostics)
