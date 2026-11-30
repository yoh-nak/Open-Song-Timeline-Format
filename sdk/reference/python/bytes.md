# Python · Retain bytes and inspect diagnostics

原本のバイト・版・診断を扱う。

[言語別索引 / Index](README.md)

## ArtifactIdentity

![ArtifactIdentity · class](../figures/python/api-ArtifactIdentity.svg)

Identity of complete original bytes. This is not authority to obtain them.

~~~python
ArtifactIdentity
~~~

**公開メンバー / Members**

- `sha256: str`
- `byte_length: int`
- `as_dict(self) -> dict[str, str | int]` — Return a new portable value with the shared byteLength spelling.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ArtifactIdentity.as_dict](../figures/python/api-ArtifactIdentity.as_dict.svg)

</details>

**この型を使う操作 / Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L86) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#identity-value)

## ByteSequence

![ByteSequence · class](../figures/python/api-ByteSequence.svg)

Owned immutable bytes with explicit capture and copy limits.

This bounded scaffold accepts bytes and bytearray only. A caller must not
mutate bytearray storage concurrently during capture. Shared memory,
arbitrary memoryview exporters, I/O and streaming are outside this API.

~~~python
ByteSequence
~~~

**公開メンバー / Members**

- `__init__(self, source: bytes | bytearray, max_byte_length: int) -> None`
- `@classmethod capture(cls, source: bytes | bytearray, max_byte_length: int) -> 'ByteSequence'`
- `byte_length: int (property)`
- `copy_bytes(self) -> bytes` — Return immutable bytes. Identity may be reused because bytes cannot mutate.
- `copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes` — Return [offset, offset + length), rejecting bounds rather than clamping.
- `identify(self) -> ArtifactIdentity`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![ByteSequence.capture](../figures/python/api-ByteSequence.capture.svg)
![ByteSequence.copy_bytes](../figures/python/api-ByteSequence.copy_bytes.svg)
![ByteSequence.copy_range](../figures/python/api-ByteSequence.copy_range.svg)
![ByteSequence.identify](../figures/python/api-ByteSequence.identify.svg)

</details>

**この型を使う操作 / Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [attach_draft_package_evidence](archive.md#attach_draft_package_evidence)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L106) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## Diagnostic

![Diagnostic · class](../figures/python/api-Diagnostic.svg)

Local SDK code and bounded explanation, not a wire-protocol diagnostic.

~~~python
Diagnostic
~~~

**公開メンバー / Members**

- `code: str`
- `message: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L71)

## identify_bytes

![identify_bytes · function](../figures/python/api-identify_bytes.svg)

Hash complete bytes without decoding, JSON parsing or normalization.

~~~python
identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity
~~~

**呼び出し方 / Call** `identify_bytes(source, max_byte_length)`

**戻り値 / Returns** `ArtifactIdentity`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L158) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3112)

## SDK_VERSION

![SDK_VERSION · value](../figures/python/api-SDK_VERSION.svg)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~python
SDK_VERSION = '0.3.0'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L7) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#byte-and-identity-apis)

## SdkError

![SdkError · class](../figures/python/api-SdkError.svg)

~~~python
SdkError
~~~

**公開メンバー / Members**

- `__init__(self, code: str, message: str, *, pointer: str | None=None) -> None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/__init__.py#L78) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#local-diagnostics)
