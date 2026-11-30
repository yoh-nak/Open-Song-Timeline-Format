# JavaScript · Retain bytes and inspect diagnostics

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

## ByteSequence

![ByteSequence · class](../figures/typescript/api-ByteSequence.svg)

An owned byte snapshot, with an explicit per-capture resource bound.
Accepts local-realm Uint8Array views over ordinary ArrayBuffer only.
No source reference or mutable internal buffer is returned.

~~~js
ByteSequence
~~~

**公開メンバー / Members**

- `ByteSequence.capture(source, maxByteLength)`
- `instance.byteLength`
- `instance.copyBytes()` — Returns a new caller-owned buffer, never the stored buffer.
- `instance.copyRange(offset, length, maxResultBytes)` — Copies [offset, offset + length) without clamping or implicit truncation. A zero-length range at the end is permitted. This is local memory access, not the ResourceResolver or Efficient Exchange readBlobRange protocol.
- `instance.identify()`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteSequence.capture](../figures/typescript/api-ByteSequence.capture.svg)
![ByteSequence.copyBytes](../figures/typescript/api-ByteSequence.copyBytes.svg)
![ByteSequence.copyRange](../figures/typescript/api-ByteSequence.copyRange.svg)
![ByteSequence.identify](../figures/typescript/api-ByteSequence.identify.svg)

</details>

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[宣言 / Source](../../../sdk/typescript/src/index.ts#L36) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## identifyBytes

![identifyBytes · function](../figures/typescript/api-identifyBytes.svg)

Copies the input before awaiting a digest, so later caller mutation is isolated.

~~~js
await identifyBytes(source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<ArtifactIdentity>>`

[宣言 / Source](../../../sdk/typescript/src/index.ts#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L227)

## SDK_VERSION

![SDK_VERSION · value](../figures/typescript/api-SDK_VERSION.svg)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~js
SDK_VERSION: "0.3.0"
~~~

[宣言 / Source](../../../sdk/typescript/src/index.ts#L2) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## SdkError

![SdkError · class](../figures/typescript/api-SdkError.svg)

~~~js
SdkError
~~~

**公開メンバー / Members**

- `instance.diagnostic`
- `new SdkError(code, message, pointer)`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![SdkError.constructor](../figures/typescript/api-SdkError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/errors.ts#L24) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#local-diagnostics)
