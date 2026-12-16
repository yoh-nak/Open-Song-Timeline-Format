# Python · Retain bytes and inspect diagnostics

[![English](../../../../../images/nav/lang-en.svg)](bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/bytes.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/bytes.md)



Retain bytes and inspect diagnostics

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [ByteSequence](#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [Diagnostic](#diagnostic) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [identify_bytes](#identify_bytes) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [SDK_VERSION](#sdk_version) | Check which SDK distribution is installed. | Read the running SDK version. Inspect its capability declaration for supported OSTF document versions. |
| [SdkError](#sdkerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |

## ArtifactIdentity

[JA](../../../../ja/sdk/reference/python/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/python/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/python/bytes.md#artifactidentity)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Identity of complete original bytes. This is not authority to obtain them.

~~~python
ArtifactIdentity
~~~

**Public members**

| Declaration | Description |
|---|---|
| `sha256: str` | — |
| `byte_length: int` | — |
| `as_dict(self) -> dict[str, str \| int]` | Convert job identification information into a dictionary that is easily compatible with other materials. Return a new portable value with the shared byteLength spelling. |

**Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L90) · [Operation contract](../../API_REFERENCE.md#identity-value)

## ByteSequence

[JA](../../../../ja/sdk/reference/python/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/python/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/python/bytes.md#bytesequence)

**When to use**　Keep the original bytes after the caller changes its input buffer.

**What you get**　Retain the bytes within the specified limit and read ranges from them later.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Owned immutable bytes with explicit capture and copy limits.

This bounded scaffold accepts bytes and bytearray only. A caller must not
mutate bytearray storage concurrently during capture. Shared memory,
arbitrary memoryview exporters, I/O and streaming are outside this API.

~~~python
ByteSequence
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, source: bytes \| bytearray, max_byte_length: int) -> None` | — |
| `@classmethod capture(cls, source: bytes \| bytearray, max_byte_length: int) -> 'ByteSequence'` | Get the input bits within the upper limit and keep the original independent of the subsequent editing. |
| `byte_length: int (property)` | Check the asset and the original byte number and determine the scope to read. |
| `copy_bytes(self) -> bytes` | Refer to the content kept as a byte line used for series and comparisons. Property is in accordance with the Declaration. Return immutable bytes. Identity may be reused because bytes cannot mutate. |
| `copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes` | Remove the specific range of the original and use it to read and transfer parts of the asset. Return [offset, offset + length), rejecting bounds rather than clamping. |
| `identify(self) -> ArtifactIdentity` | Get the length and hash so that you can later match the same original. |

**Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [attach_draft_package_evidence](archive.md#attach_draft_package_evidence)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L110) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[JA](../../../../ja/sdk/reference/python/bytes.md#diagnostic) · [ES](../../../../es/sdk/reference/python/bytes.md#diagnostic) · [ZH](../../../../zh/sdk/reference/python/bytes.md#diagnostic)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Local SDK code and bounded explanation, not a wire-protocol diagnostic.

~~~python
Diagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `message: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L75)

## identify_bytes

[JA](../../../../ja/sdk/reference/python/bytes.md#identify_bytes) · [ES](../../../../es/sdk/reference/python/bytes.md#identify_bytes) · [ZH](../../../../zh/sdk/reference/python/bytes.md#identify_bytes)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

Hash complete bytes without decoding, JSON parsing or normalization.

~~~python
identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity
~~~

**Call** `identify_bytes(source, max_byte_length)`

**Returns** `ArtifactIdentity`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L162) · [Operation contract](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [Usage example](../../../../../../examples/sdk/tools-editing/check_native_note_split.py#L117)

## SDK_VERSION

[JA](../../../../ja/sdk/reference/python/bytes.md#sdk_version) · [ES](../../../../es/sdk/reference/python/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/python/bytes.md#sdk_version)

**When to use**　Check which SDK distribution is installed.

**What you get**　Read the running SDK version. Inspect its capability declaration for supported OSTF document versions.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

SDK semantic version, also reported in this binding's Implementation Profile.

~~~python
SDK_VERSION = '1.1.11'
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L7) · [Operation contract](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[JA](../../../../ja/sdk/reference/python/bytes.md#sdkerror) · [ES](../../../../es/sdk/reference/python/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/python/bytes.md#sdkerror)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~python
SdkError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, code: str, message: str, *, pointer: str \| None=None) -> None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L82) · [Operation contract](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
