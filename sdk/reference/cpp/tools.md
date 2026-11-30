# C++ · preview · Discover tools and propose edits

ツールを発見し、編集を提案する。

[言語別索引 / Index](README.md)

## discovery_iid

![discovery_iid · value](../figures/cpp/api-discovery_iid.svg)

~~~cpp
inline constexpr Steinberg::TUID discovery_iid = INLINE_UID(0x20FDA269, 0x4A5644E5, 0x97495EF6, 0x91965433)
~~~

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L13)

## DiscoveryStage

![DiscoveryStage · enum class](../figures/cpp/api-DiscoveryStage.svg)

~~~cpp
enum class DiscoveryStage
~~~

**公開メンバー / Members**

- `queryInterface`
- `descriptionSize`
- `descriptionCopy`

**この型を使う操作 / Used by** [readToolDescription](tools.md#readtooldescription)

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L129)

## INoteSplitProposal

![INoteSplitProposal · class](../figures/cpp/api-INoteSplitProposal.svg)

~~~cpp
class INoteSplitProposal : public Steinberg::FUnknown
~~~

**公開メンバー / Members**

- `virtual Steinberg::tresult PLUGIN_API getNoteSplitProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` — Control-thread request with selected Note intervals in Score ticks.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![INoteSplitProposal.getNoteSplitProposal](../figures/cpp/api-INoteSplitProposal.getNoteSplitProposal.svg)

</details>

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L49)

## IScaleProposal

![IScaleProposal · class](../figures/cpp/api-IScaleProposal.svg)

~~~cpp
class IScaleProposal : public Steinberg::FUnknown
~~~

**公開メンバー / Members**

- `virtual Steinberg::tresult PLUGIN_API getScaleProposal( const char* context, Steinberg::uint32 contextSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` — Control-thread request. The host supplies a bounded harmony context.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![IScaleProposal.getScaleProposal](../figures/cpp/api-IScaleProposal.getScaleProposal.svg)

</details>

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing)

## IToolDiscovery

![IToolDiscovery · class](../figures/cpp/api-IToolDiscovery.svg)

~~~cpp
class IToolDiscovery : public Steinberg::FUnknown
~~~

**公開メンバー / Members**

- `virtual Steinberg::tresult PLUGIN_API getToolDescription( char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* written_or_required) = 0` — Control-thread call. A null buffer with zero capacity requests the size. The tool reports the byte length without a terminator in written_or_required.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![IToolDiscovery.getToolDescription](../figures/cpp/api-IToolDiscovery.getToolDescription.svg)

</details>

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L25) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## IToolProposal

![IToolProposal · class](../figures/cpp/api-IToolProposal.svg)

~~~cpp
class IToolProposal : public Steinberg::FUnknown
~~~

**公開メンバー / Members**

- `virtual Steinberg::tresult PLUGIN_API getProposal( const char* request, Steinberg::uint32 requestSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` — Shared control-thread transport. The adapter validates the JSON request.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![IToolProposal.getProposal](../figures/cpp/api-IToolProposal.getProposal.svg)

</details>

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L57)

## IVelocityProposal

![IVelocityProposal · class](../figures/cpp/api-IVelocityProposal.svg)

~~~cpp
class IVelocityProposal : public Steinberg::FUnknown
~~~

**公開メンバー / Members**

- `virtual Steinberg::tresult PLUGIN_API getVelocityProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` — Control-thread, pure request. Repeat identical input for sizing and copying.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![IVelocityProposal.getVelocityProposal](../figures/cpp/api-IVelocityProposal.getVelocityProposal.svg)

</details>

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L33)

## max_description_bytes

![max_description_bytes · value](../figures/cpp/api-max_description_bytes.svg)

~~~cpp
inline constexpr Steinberg::uint32 max_description_bytes = 65536
~~~

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L23)

## note_split_proposal_iid

![note_split_proposal_iid · value](../figures/cpp/api-note_split_proposal_iid.svg)

~~~cpp
inline constexpr Steinberg::TUID note_split_proposal_iid = INLINE_UID(0xC05C4ED0, 0x50BE4BC6, 0x88BBB72A, 0x6FE8DAD0)
~~~

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L19)

## readNoteSplitProposal

![readNoteSplitProposal · function](../figures/cpp/api-readNoteSplitProposal.svg)

**用途**　Note Split Proposal — 指定した入力から保存済みの情報を読み取る。

~~~cpp
inline Steinberg::tresult readNoteSplitProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**戻り値 / Returns** `Steinberg::tresult`

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L110) · [実際の呼び出し / Example](../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L251)

## readScaleProposal

![readScaleProposal · function](../figures/cpp/api-readScaleProposal.svg)

**用途**　Scale Proposal — 指定した入力から保存済みの情報を読み取る。

~~~cpp
inline Steinberg::tresult readScaleProposal(Steinberg::FUnknown& component, std::string_view context, std::string& proposal)
~~~

**戻り値 / Returns** `Steinberg::tresult`

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L104) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L245)

## readToolDescription

![readToolDescription · function](../figures/cpp/api-readToolDescription.svg)

Read a component's discovery description. The caller still validates the JSON declaration.

**用途**　Tool Description — 指定した入力から保存済みの情報を読み取る。

~~~cpp
inline Steinberg::tresult readToolDescription(Steinberg::FUnknown& component, std::string& description, DiscoveryStage* stage = nullptr)
~~~

**戻り値 / Returns** `Steinberg::tresult`

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L132) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L62)

## readToolProposal

![readToolProposal · function](../figures/cpp/api-readToolProposal.svg)

**用途**　Tool Proposal — 指定した入力から保存済みの情報を読み取る。

~~~cpp
inline Steinberg::tresult readToolProposal(Steinberg::FUnknown& component, std::string_view request, std::string& proposal)
~~~

**戻り値 / Returns** `Steinberg::tresult`

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L92) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L257)

## readVelocityProposal

![readVelocityProposal · function](../figures/cpp/api-readVelocityProposal.svg)

**用途**　Velocity Proposal — 指定した入力から保存済みの情報を読み取る。

~~~cpp
inline Steinberg::tresult readVelocityProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**戻り値 / Returns** `Steinberg::tresult`

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L98) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L263)

## scale_proposal_iid

![scale_proposal_iid · value](../figures/cpp/api-scale_proposal_iid.svg)

~~~cpp
inline constexpr Steinberg::TUID scale_proposal_iid = INLINE_UID(0xB0C2B047, 0x58984963, 0xB3F84338, 0xBD236222)
~~~

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L17)

## tool_proposal_iid

![tool_proposal_iid · value](../figures/cpp/api-tool_proposal_iid.svg)

~~~cpp
inline constexpr Steinberg::TUID tool_proposal_iid = INLINE_UID(0x3F0C1B63, 0x0C314662, 0x8D38F14A, 0xFC3E2453)
~~~

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L21)

## velocity_proposal_iid

![velocity_proposal_iid · value](../figures/cpp/api-velocity_proposal_iid.svg)

~~~cpp
inline constexpr Steinberg::TUID velocity_proposal_iid = INLINE_UID(0x78219BE3, 0xBD454255, 0x8BA1A3C4, 0x39356FC8)
~~~

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L15)

## writeToolDescription

![writeToolDescription · function](../figures/cpp/api-writeToolDescription.svg)

Serve a stable UTF-8 declaration prepared by the plug-in.

**用途**　Tool Description — 指定範囲の編集結果を書き出す。

~~~cpp
inline Steinberg::tresult writeToolDescription(std::string_view declaration, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) noexcept
~~~

**戻り値 / Returns** `Steinberg::tresult`

[宣言 / Source](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L117) · [実際の呼び出し / Example](../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L49)
