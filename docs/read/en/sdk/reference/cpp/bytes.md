# C++ · preview · Retain bytes and inspect diagnostics

[![English](../../../../../images/nav/lang-en.svg)](bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/bytes.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/cpp/bytes.md)



Retain bytes and inspect diagnostics

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [ByteError](#byteerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [ByteSequence](#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [IProjectSyncSource](#iprojectsyncsource) | I want to get the latest permitted views from VST3 Tools. | Read more than specified modifications. |
| [IProjectSyncTool](#iprojectsynctool) | I want to connect your subscription to VST3 Tools and notify you of the modification. | You can connect or disconnect the reader and notify the modification after confirmation. |
| [IProjectSyncView](#iprojectsyncview) | I want to share the big synchronic view in several times. | Read the bits range from a view fixed on the same modification. |
| [project_sync_source_iid](#project_sync_source_iid) | I want to see the subscriber interface. | Get the test ID used to obtain a special snapshot. |
| [project_sync_tool_iid](#project_sync_tool_iid) | I want to find a real response in the VST3 instance. | Get the test ID used for the synchronization of the interface. |
| [project_sync_view_iid](#project_sync_view_iid) | I want to see a fixed view interface for modification. | Get a test action ID to read the length and range of the view. |

## ArtifactIdentity

[JA](../../../../ja/sdk/reference/cpp/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/cpp/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#artifactidentity)

**When to use**　Check that saved or transferred bytes match the original.

**What you get**　Compare SHA-256 digests. An artifact identity also includes the total byte length.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint64_t byteLength` | — |
| `std::string sha256` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [Operation contract](../../API_REFERENCE.md#identity-value)

## ByteError

[JA](../../../../ja/sdk/reference/cpp/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/cpp/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#byteerror)

**When to use**　Handle read errors according to their cause.

**What you get**　Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**Public members**

| Declaration | Description |
|---|---|
| `explicit ByteError(const char* code)` | — |
| `const char* code() const noexcept` | Obtain the reason for failure in processing with error code that can be identified by the application. |

[Declaration](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[JA](../../../../ja/sdk/reference/cpp/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/cpp/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#bytesequence)

**When to use**　Keep the original bytes after the caller changes its input buffer.

**What you get**　Retain the bytes within the specified limit and read ranges from them later.

**Relevant part of OSTF**　[SDK utilities](../../../../../OVERVIEW.md#sdk)

An owned original-byte snapshot for control-thread readers and editors.

~~~cpp
class ByteSequence final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `using Bytes = std::vector<std::uint8_t>` | — |
| `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` | Get the input bits within the upper limit and keep the original independent of the subsequent editing. |
| `std::uint64_t byteLength() const noexcept` | Check the asset and the original byte number and determine the scope to read. |
| `Bytes copyBytes() const` | Refer to the content kept as a byte line used for series and comparisons. Property is in accordance with the Declaration. |
| `ArtifactIdentity identify() const` | Get the length and hash so that you can later match the same original. Compute the full identity using the linked host platform implementation. |
| `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | Remove the specific range of the original and use it to read and transfer parts of the asset. Copy a half-open interval without clamping, including empty ranges at the end. |
| `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | Remove the specific range of the original and use it to read and transfer parts of the asset. |

**Used by** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[Declaration](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## IProjectSyncSource

[JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsyncsource)

**When to use**　I want to get the latest permitted views from VST3 Tools.

**What you get**　Read more than specified modifications.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IProjectSyncSource : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API capture( Steinberg::uint64 minimumRevision, IProjectSyncView** view) = 0` | Get the input bits within the upper limit and keep the original independent of the subsequent editing. Success returns one owned snapshot reference. A revoked source rejects capture. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L24)

## IProjectSyncTool

[JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsynctool) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsynctool) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsynctool)

**When to use**　I want to connect your subscription to the VST3 Tool and notify you of the modification.

**What you get**　You can connect or disconnect the reader and notify the modification after confirmation.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IProjectSyncTool : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API setProjectSyncSource(IProjectSyncSource* source) = 0` | A successful attach retains the source; null detaches and releases it. |
| `virtual Steinberg::tresult PLUGIN_API projectChanged(Steinberg::uint64 revision) = 0` | Mark a newer revision pending. Read the view on the control path after returning. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L31)

## IProjectSyncView

[JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsyncview) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsyncview) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsyncview)

**When to use**　I would like to share the big synchronic view in several times.

**What you get**　Read the bits range from a view fixed on the same modification.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IProjectSyncView : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API describe( Steinberg::uint64* revision, Steinberg::uint64* byteLength) = 0` | Read-only, immutable authorized view. The caller owns the output buffer. |
| `virtual Steinberg::tresult PLUGIN_API copy( Steinberg::uint64 offset, char* buffer, Steinberg::uint32 length) = 0` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L15)

## project_sync_source_iid

[JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_source_iid)

**When to use**　I want to see the subscriber interface.

**What you get**　Get the test ID used to obtain a special snapshot.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_source_iid = INLINE_UID(0x4989CF30, 0xE7E24DFA, 0xA912795D, 0x70123C11)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L10)

## project_sync_tool_iid

[JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_tool_iid)

**When to use**　I want to find a real-time response in the VST3 instance.

**What you get**　Get the test ID used for the synchronization of the interface.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Experimental revision 1 ABI. Confirm the IID on the live component.

~~~cpp
inline constexpr Steinberg::TUID project_sync_tool_iid = INLINE_UID(0xC1531D84, 0x9FA94391, 0x8EC71719, 0x05C48301)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L8)

## project_sync_view_iid

[JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_view_iid)

**When to use**　I want to see the fixed view interface for modification.

**What you get**　Get a test action ID to read the length and range of the view.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_view_iid = INLINE_UID(0x8F6737F4, 0x47A54AF3, 0x91CF36B9, 0xB940AF19)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L12)
