# C++ · preview · Discover tools and propose edits

[![English](../../../../../images/nav/lang-en.svg)](tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/tools.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/cpp/tools.md)



Discover tools and propose edits

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [discovery_iid](#discovery_iid) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [DiscoveryStage](#discoverystage) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [INoteSplitProposal](#inotesplitproposal) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [IScaleProposal](#iscaleproposal) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [IToolDiscovery](#itooldiscovery) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [IToolProposal](#itoolproposal) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [IVelocityProposal](#ivelocityproposal) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [max_description_bytes](#max_description_bytes) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [note_split_proposal_iid](#note_split_proposal_iid) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [readNoteSplitProposal](#readnotesplitproposal) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [readScaleProposal](#readscaleproposal) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [readToolDescription](#readtooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [readToolProposal](#readtoolproposal) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [readVelocityProposal](#readvelocityproposal) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [scale_proposal_iid](#scale_proposal_iid) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [tool_proposal_iid](#tool_proposal_iid) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [velocity_proposal_iid](#velocity_proposal_iid) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [writeToolDescription](#writetooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |

## discovery_iid

[JA](../../../../ja/sdk/reference/cpp/tools.md#discovery_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#discovery_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#discovery_iid)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID discovery_iid = INLINE_UID(0x20FDA269, 0x4A5644E5, 0x97495EF6, 0x91965433)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L13)

## DiscoveryStage

[JA](../../../../ja/sdk/reference/cpp/tools.md#discoverystage) · [ES](../../../../es/sdk/reference/cpp/tools.md#discoverystage) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#discoverystage)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
enum class DiscoveryStage
~~~

**Public members**

| Declaration | Description |
|---|---|
| `queryInterface` | — |
| `descriptionSize` | — |
| `descriptionCopy` | — |

**Used by** [readToolDescription](tools.md#readtooldescription)

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L132)

## INoteSplitProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#inotesplitproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#inotesplitproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#inotesplitproposal)

**When to use**　Ask a VST3 tool how to subdivide selected notes.

**What you get**　Send a note-split request and receive the proposed attack intervals in the host.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class INoteSplitProposal : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getNoteSplitProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | Divide the selected note to which point or get a plugin proposal. Control-thread request with selected Note intervals in Score ticks. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L49)

## IScaleProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#iscaleproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#iscaleproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#iscaleproposal)

**When to use**　Ask a VST3 tool for a scale that fits a chord progression.

**What you get**　Receive a scale proposal for the harmonic span supplied by the host.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IScaleProposal : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getScaleProposal( const char* context, Steinberg::uint32 contextSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | Get the add-on scale proposed by the plugin to the harmony area. Control-thread request. The host supplies a bounded harmony context. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L41) · [Operation contract](../../API_REFERENCE.md#note-split-editing)

## IToolDiscovery

[JA](../../../../ja/sdk/reference/cpp/tools.md#itooldiscovery) · [ES](../../../../es/sdk/reference/cpp/tools.md#itooldiscovery) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#itooldiscovery)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IToolDiscovery : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getToolDescription( char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* written_or_required) = 0` | The tool decides how to read and view the features and corresponding versions published by the host. Control-thread call. A null buffer with zero capacity requests the size. The tool reports the byte length without a terminator in written_or_required. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L25) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## IToolProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#itoolproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#itoolproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#itoolproposal)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IToolProposal : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getProposal( const char* request, Steinberg::uint32 requestSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | The agreed operations are received and submitted to the host's examination. Shared control-thread transport. The adapter validates the JSON request. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L57)

## IVelocityProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#ivelocityproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#ivelocityproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#ivelocityproposal)

**When to use**　Ask a VST3 tool to shape velocities for selected notes.

**What you get**　Receive proposed velocities for the host to inspect before saving.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
class IVelocityProposal : public Steinberg::FUnknown
~~~

**Public members**

| Declaration | Description |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getVelocityProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | For the weaknesses of the selected note, get the changes proposed by the plugin. Control-thread, pure request. Repeat identical input for sizing and copying. |

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L33)

## max_description_bytes

[JA](../../../../ja/sdk/reference/cpp/tools.md#max_description_bytes) · [ES](../../../../es/sdk/reference/cpp/tools.md#max_description_bytes) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#max_description_bytes)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::uint32 max_description_bytes = 65536
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L23)

## note_split_proposal_iid

[JA](../../../../ja/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#note_split_proposal_iid)

**When to use**　Ask a VST3 tool how to subdivide selected notes.

**What you get**　Send a note-split request and receive the proposed attack intervals in the host.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID note_split_proposal_iid = INLINE_UID(0xC05C4ED0, 0x50BE4BC6, 0x88BBB72A, 0x6FE8DAD0)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L19)

## readNoteSplitProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#readnotesplitproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readnotesplitproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readnotesplitproposal)

**When to use**　Ask a VST3 tool how to subdivide selected notes.

**What you get**　Send a note-split request and receive the proposed attack intervals in the host.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline Steinberg::tresult readNoteSplitProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**Returns** `Steinberg::tresult`

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L113) · [Usage example](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L274)

## readScaleProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#readscaleproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readscaleproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readscaleproposal)

**When to use**　Ask a VST3 tool for a scale that fits a chord progression.

**What you get**　Receive a scale proposal for the harmonic span supplied by the host.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline Steinberg::tresult readScaleProposal(Steinberg::FUnknown& component, std::string_view context, std::string& proposal)
~~~

**Returns** `Steinberg::tresult`

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L107) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L268)

## readToolDescription

[JA](../../../../ja/sdk/reference/cpp/tools.md#readtooldescription) · [ES](../../../../es/sdk/reference/cpp/tools.md#readtooldescription) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readtooldescription)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Read a component's discovery description. The caller still validates the JSON declaration.

~~~cpp
inline Steinberg::tresult readToolDescription(Steinberg::FUnknown& component, std::string& description, DiscoveryStage* stage = nullptr)
~~~

**Returns** `Steinberg::tresult`

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L135) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L86)

## readToolProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#readtoolproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readtoolproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readtoolproposal)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline Steinberg::tresult readToolProposal(Steinberg::FUnknown& component, std::string_view request, std::string& proposal)
~~~

**Returns** `Steinberg::tresult`

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L95) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../sdk/cpp/tests/tools_project_sync_vst3.cpp#L200)

## readVelocityProposal

[JA](../../../../ja/sdk/reference/cpp/tools.md#readvelocityproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readvelocityproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readvelocityproposal)

**When to use**　Ask a VST3 tool to shape velocities for selected notes.

**What you get**　Receive proposed velocities for the host to inspect before saving.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline Steinberg::tresult readVelocityProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**Returns** `Steinberg::tresult`

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L101) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L289)

## scale_proposal_iid

[JA](../../../../ja/sdk/reference/cpp/tools.md#scale_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#scale_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#scale_proposal_iid)

**When to use**　Ask a VST3 tool for a scale that fits a chord progression.

**What you get**　Receive a scale proposal for the harmonic span supplied by the host.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID scale_proposal_iid = INLINE_UID(0xB0C2B047, 0x58984963, 0xB3F84338, 0xBD236222)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L17)

## tool_proposal_iid

[JA](../../../../ja/sdk/reference/cpp/tools.md#tool_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#tool_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#tool_proposal_iid)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID tool_proposal_iid = INLINE_UID(0x3F0C1B63, 0x0C314662, 0x8D38F14A, 0xFC3E2453)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L21)

## velocity_proposal_iid

[JA](../../../../ja/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#velocity_proposal_iid)

**When to use**　Ask a VST3 tool to shape velocities for selected notes.

**What you get**　Receive proposed velocities for the host to inspect before saving.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~cpp
inline constexpr Steinberg::TUID velocity_proposal_iid = INLINE_UID(0x78219BE3, 0xBD454255, 0x8BA1A3C4, 0x39356FC8)
~~~

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L15)

## writeToolDescription

[JA](../../../../ja/sdk/reference/cpp/tools.md#writetooldescription) · [ES](../../../../es/sdk/reference/cpp/tools.md#writetooldescription) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#writetooldescription)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Serve a stable UTF-8 declaration prepared by the plug-in.

~~~cpp
inline Steinberg::tresult writeToolDescription(std::string_view declaration, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) noexcept
~~~

**Returns** `Steinberg::tresult`

[Declaration](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L120) · [Usage example](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L66)
