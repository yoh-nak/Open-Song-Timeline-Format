# TypeScript · Retain bytes and inspect diagnostics

[![English](../../../../../images/nav/lang-en.svg)](bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/bytes.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/bytes.md)



Retain bytes and inspect diagnostics

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [ByteSequence](#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [Diagnostic](#diagnostic) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [DiagnosticCode](#diagnosticcode) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [identifyBytes](#identifybytes) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [SDK_VERSION](#sdk_version) | Check which SDK distribution is installed. | Read the running SDK version. Inspect its capability declaration for supported OSTF document versions. |
| [SdkError](#sdkerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |

## ArtifactIdentity

[JA](../../../../ja/sdk/reference/typescript/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/typescript/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#artifactidentity)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Identity describes the complete original bytes; it grants no access.

~~~typescript
ArtifactIdentity
~~~

**Public members**

| Declaration | Description |
|---|---|
| `sha256: string` | — |
| `byteLength: number` | — |

**Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)

[Declaration](../../../../../../sdk/typescript/src/index.ts#L28) · [Operation contract](../../API_REFERENCE.md#identity-value)

## ByteSequence

[JA](../../../../ja/sdk/reference/typescript/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/typescript/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#bytesequence)

**When to use**　Keep the original bytes after the caller changes its input buffer.

**What you get**　Retain the bytes within the specified limit and read ranges from them later.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

An owned byte snapshot, with an explicit per-capture resource bound.
Accepts local-realm Uint8Array views over ordinary ArrayBuffer only.
No source reference or mutable internal buffer is returned.

~~~typescript
ByteSequence
~~~

**Public members**

| Declaration | Description |
|---|---|
| `static capture(source: Uint8Array, maxByteLength: number): ByteSequence` | Get the input bits within the upper limit and keep the original independent of the subsequent editing. |
| `get byteLength: number` | — |
| `copyBytes(): Uint8Array<ArrayBuffer>` | Refer to the content kept as a byte line used for series and comparisons. Property is in accordance with the Declaration. Returns a new caller-owned buffer, never the stored buffer. |
| `copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer>` | Remove the specific range of the original and use it to read and transfer parts of the asset. Copies [offset, offset + length) without clamping or implicit truncation. A zero-length range at the end is permitted. This is local memory access, not the ResourceResolver or Efficient Exchange readBlobRange protocol. |
| `identify(): Promise<Readonly<ArtifactIdentity>>` | Get the length and hash so that you can later match the same original. |

**Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[Declaration](../../../../../../sdk/typescript/src/index.ts#L47) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[JA](../../../../ja/sdk/reference/typescript/bytes.md#diagnostic) · [ES](../../../../es/sdk/reference/typescript/bytes.md#diagnostic) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#diagnostic)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Local SDK code and bounded explanation, not a wire-protocol diagnostic.

~~~typescript
Diagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: DiagnosticCode` | — |
| `message: string` | — |

**Used by** [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) · [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) · [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) · [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) · [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)

[Declaration](../../../../../../sdk/typescript/src/errors.ts#L19)

## DiagnosticCode

[JA](../../../../ja/sdk/reference/typescript/bytes.md#diagnosticcode) · [ES](../../../../es/sdk/reference/typescript/bytes.md#diagnosticcode) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#diagnosticcode)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Local development diagnostics; these are not exchange-protocol wire codes.

~~~typescript
type DiagnosticCode = | "SDK.INVALID_ARGUMENT" | "SDK.RESOURCE_LIMIT" | "SDK.OUT_OF_BOUNDS" | "SDK.UNSUPPORTED_BUFFER" | "SDK.CRYPTO_UNAVAILABLE" | "SDK.INVALID_JSON" | "SDK.DUPLICATE_KEY" | "SDK.NUMBER_RANGE" | "SDK.INVALID_STRUCTURE" | "SDK.UNSUPPORTED_FORMAT" | "SDK.INVALID_PACKAGE_HEADER" | "SDK.INVALID_MANIFEST" | "SDK.UNRESOLVED_RESOURCE" | "SDK.STALE_ARTIFACT" | "SDK.IDEMPOTENCY_CONFLICT"
~~~

[Declaration](../../../../../../sdk/typescript/src/errors.ts#L2)

## identifyBytes

[JA](../../../../ja/sdk/reference/typescript/bytes.md#identifybytes) · [ES](../../../../es/sdk/reference/typescript/bytes.md#identifybytes) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#identifybytes)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Copies the input before awaiting a digest, so later caller mutation is isolated.

~~~typescript
identifyBytes(source: Uint8Array, maxByteLength: number): Promise<Readonly<ArtifactIdentity>>
~~~

**Call** `await identifyBytes(source, maxByteLength)`

**Returns** `Promise<Readonly<ArtifactIdentity>>`

[Declaration](../../../../../../sdk/typescript/src/index.ts#L125) · [Operation contract](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[JA](../../../../ja/sdk/reference/typescript/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/typescript/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#sdk_version)

**When to use**　Check which SDK distribution is installed.

**What you get**　Read the running SDK version. Inspect its capability declaration for supported OSTF document versions.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~typescript
SDK_VERSION: "1.1.17"
~~~

[Declaration](../../../../../../sdk/typescript/src/index.ts#L2) · [Operation contract](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[JA](../../../../ja/sdk/reference/typescript/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/typescript/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#sdkerror)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~typescript
SdkError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `diagnostic: Readonly<Diagnostic>` | — |
| `constructor(code: DiagnosticCode, message: string, readonly pointer?: string): SdkError` | — |

[Declaration](../../../../../../sdk/typescript/src/errors.ts#L24) · [Operation contract](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
