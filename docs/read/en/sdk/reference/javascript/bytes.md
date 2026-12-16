# JavaScript · Retain bytes and inspect diagnostics

[![English](../../../../../images/nav/lang-en.svg)](bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/bytes.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/bytes.md)



Retain bytes and inspect diagnostics

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [ByteSequence](#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [identifyBytes](#identifybytes) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [SDK_VERSION](#sdk_version) | Check which SDK distribution is installed. | Read the running SDK version. Inspect its capability declaration for supported OSTF document versions. |
| [SdkError](#sdkerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |

## ByteSequence

[JA](../../../../ja/sdk/reference/javascript/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/javascript/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#bytesequence)

**When to use**　Keep the original bytes after the caller changes its input buffer.

**What you get**　Retain the bytes within the specified limit and read ranges from them later.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

An owned byte snapshot, with an explicit per-capture resource bound.
Accepts local-realm Uint8Array views over ordinary ArrayBuffer only.
No source reference or mutable internal buffer is returned.

~~~js
ByteSequence
~~~

**Public members**

| Declaration | Description |
|---|---|
| `ByteSequence.capture(source, maxByteLength)` | Get the input bits within the upper limit and keep the original independent of the subsequent editing. |
| `instance.byteLength` | — |
| `instance.copyBytes()` | Refer to the content kept as a byte line used for series and comparisons. Property is in accordance with the Declaration. Returns a new caller-owned buffer, never the stored buffer. |
| `instance.copyRange(offset, length, maxResultBytes)` | Remove the specific range of the original and use it to read and transfer parts of the asset. Copies [offset, offset + length) without clamping or implicit truncation. A zero-length range at the end is permitted. This is local memory access, not the ResourceResolver or Efficient Exchange readBlobRange protocol. |
| `instance.identify()` | Get the length and hash so that you can later match the same original. |

**Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[Declaration](../../../../../../sdk/typescript/src/index.ts#L47) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## identifyBytes

[JA](../../../../ja/sdk/reference/javascript/bytes.md#identifybytes) · [ES](../../../../es/sdk/reference/javascript/bytes.md#identifybytes) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#identifybytes)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Copies the input before awaiting a digest, so later caller mutation is isolated.

~~~js
await identifyBytes(source, maxByteLength)
~~~

**Returns** `Promise<Readonly<ArtifactIdentity>>`

[Declaration](../../../../../../sdk/typescript/src/index.ts#L125) · [Operation contract](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [Usage example](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[JA](../../../../ja/sdk/reference/javascript/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/javascript/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#sdk_version)

**When to use**　Check which SDK distribution is installed.

**What you get**　Read the running SDK version. Inspect its capability declaration for supported OSTF document versions.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~js
SDK_VERSION: "1.1.18"
~~~

[Declaration](../../../../../../sdk/typescript/src/index.ts#L2) · [Operation contract](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[JA](../../../../ja/sdk/reference/javascript/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/javascript/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#sdkerror)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~js
SdkError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `instance.diagnostic` | — |
| `new SdkError(code, message, pointer)` | — |

[Declaration](../../../../../../sdk/typescript/src/errors.ts#L24) · [Operation contract](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
