<a id="c--preview--discover-tools-and-propose-edits"></a>
# C++（プレビュー） · ツールを発見し、編集を提案する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/tools.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/cpp/tools.md)



ツールを発見し、編集を提案する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [discovery_iid](#discovery_iid) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DiscoveryStage](#discoverystage) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [INoteSplitProposal](#inotesplitproposal) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [IScaleProposal](#iscaleproposal) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [IToolDiscovery](#itooldiscovery) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [IToolProposal](#itoolproposal) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [IVelocityProposal](#ivelocityproposal) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [max_description_bytes](#max_description_bytes) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [note_split_proposal_iid](#note_split_proposal_iid) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [readNoteSplitProposal](#readnotesplitproposal) | VST3ツールに選択ノートの刻み方を提案してほしい。 | ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。 |
| [readScaleProposal](#readscaleproposal) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [readToolDescription](#readtooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [readToolProposal](#readtoolproposal) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [readVelocityProposal](#readvelocityproposal) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [scale_proposal_iid](#scale_proposal_iid) | VST3ツールにコード進行に合うスケールを提案してほしい。 | ホストが与えた和声区間に対するスケール案を受け取れる。 |
| [tool_proposal_iid](#tool_proposal_iid) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [velocity_proposal_iid](#velocity_proposal_iid) | VST3ツールに選択ノートの強弱変更を提案してほしい。 | 選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。 |
| [writeToolDescription](#writetooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |

## discovery_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#discovery_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#discovery_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#discovery_iid)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID discovery_iid = INLINE_UID(0x20FDA269, 0x4A5644E5, 0x97495EF6, 0x91965433)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L13)

## DiscoveryStage

[EN](../../../../en/sdk/reference/cpp/tools.md#discoverystage) · [ES](../../../../es/sdk/reference/cpp/tools.md#discoverystage) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#discoverystage)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
enum class DiscoveryStage
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `queryInterface` | — |
| `descriptionSize` | — |
| `descriptionCopy` | — |

**この型を使う操作** [readToolDescription](tools.md#readtooldescription)

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L132)

## INoteSplitProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#inotesplitproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#inotesplitproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#inotesplitproposal)

**使う場面**　VST3ツールに選択ノートの刻み方を提案してほしい。

**得られるもの**　ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class INoteSplitProposal : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getNoteSplitProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 選択したノートをどの打点に分割するか、プラグインの提案を取得する。 コントロール トレード リクエスト 選択された ノート インターバル で スコア ティック に 表示されます。 |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L49)

## IScaleProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#iscaleproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#iscaleproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#iscaleproposal)

**使う場面**　VST3ツールにコード進行に合うスケールを提案してほしい。

**得られるもの**　ホストが与えた和声区間に対するスケール案を受け取れる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IScaleProposal : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getScaleProposal( const char* context, Steinberg::uint32 contextSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 和声区間に対してプラグインが提案したスケール追加を取得する。 コントロール・トレードの要請ホストは、結びついた調和の文脈を提供します。 |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L41) · [操作の契約](../../API_REFERENCE.md#note-split-editing)

## IToolDiscovery

[EN](../../../../en/sdk/reference/cpp/tools.md#itooldiscovery) · [ES](../../../../es/sdk/reference/cpp/tools.md#itooldiscovery) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#itooldiscovery)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IToolDiscovery : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getToolDescription( char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* written_or_required) = 0` | ツールが公開した機能と対応版をホストで読み、表示する操作を決める。 コントロールトレード通話ゼロ容量を持つゼロバッファーは、サイズを要求します。ツールは、文字_or_required の terminator なしで byte の長さを報告します。 |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L25) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## IToolProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#itoolproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#itoolproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#itoolproposal)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IToolProposal : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getProposal( const char* request, Steinberg::uint32 requestSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 合意した操作について編集案を受け取り、ホストの検査に渡す。 コントロール・トレード・トラフィックJSON リクエストを有効にするアダプター |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L57)

## IVelocityProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#ivelocityproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#ivelocityproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#ivelocityproposal)

**使う場面**　VST3ツールに選択ノートの強弱変更を提案してほしい。

**得られるもの**　選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IVelocityProposal : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getVelocityProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 選択したノートの強弱について、プラグインが提案した変更を取得する。 コントロール・トレード、純粋な要求。サイズとコピーのために同じ入力を繰り返します。 |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L33)

## max_description_bytes

[EN](../../../../en/sdk/reference/cpp/tools.md#max_description_bytes) · [ES](../../../../es/sdk/reference/cpp/tools.md#max_description_bytes) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#max_description_bytes)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::uint32 max_description_bytes = 65536
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L23)

## note_split_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#note_split_proposal_iid)

**使う場面**　VST3ツールに選択ノートの刻み方を提案してほしい。

**得られるもの**　ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID note_split_proposal_iid = INLINE_UID(0xC05C4ED0, 0x50BE4BC6, 0x88BBB72A, 0x6FE8DAD0)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L19)

## readNoteSplitProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readnotesplitproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readnotesplitproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readnotesplitproposal)

**使う場面**　VST3ツールに選択ノートの刻み方を提案してほしい。

**得られるもの**　ノート分割用の要求を渡し、各打点の区間などを含む提案をホストで受け取れる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline Steinberg::tresult readNoteSplitProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**戻り値** `Steinberg::tresult`

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L113) · [実際の呼び出し](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L274)

## readScaleProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readscaleproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readscaleproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readscaleproposal)

**使う場面**　VST3ツールにコード進行に合うスケールを提案してほしい。

**得られるもの**　ホストが与えた和声区間に対するスケール案を受け取れる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline Steinberg::tresult readScaleProposal(Steinberg::FUnknown& component, std::string_view context, std::string& proposal)
~~~

**戻り値** `Steinberg::tresult`

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L107) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L268)

## readToolDescription

[EN](../../../../en/sdk/reference/cpp/tools.md#readtooldescription) · [ES](../../../../es/sdk/reference/cpp/tools.md#readtooldescription) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readtooldescription)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

コンポーネントの発見の説明を読む。呼び出し者はまだJSON宣言を有効にしています。

~~~cpp
inline Steinberg::tresult readToolDescription(Steinberg::FUnknown& component, std::string& description, DiscoveryStage* stage = nullptr)
~~~

**戻り値** `Steinberg::tresult`

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L135) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L86)

## readToolProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readtoolproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readtoolproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readtoolproposal)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline Steinberg::tresult readToolProposal(Steinberg::FUnknown& component, std::string_view request, std::string& proposal)
~~~

**戻り値** `Steinberg::tresult`

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L95) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../sdk/cpp/tests/tools_project_sync_vst3.cpp#L200)

## readVelocityProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readvelocityproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readvelocityproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readvelocityproposal)

**使う場面**　VST3ツールに選択ノートの強弱変更を提案してほしい。

**得られるもの**　選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline Steinberg::tresult readVelocityProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**戻り値** `Steinberg::tresult`

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L101) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L289)

## scale_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#scale_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#scale_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#scale_proposal_iid)

**使う場面**　VST3ツールにコード進行に合うスケールを提案してほしい。

**得られるもの**　ホストが与えた和声区間に対するスケール案を受け取れる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID scale_proposal_iid = INLINE_UID(0xB0C2B047, 0x58984963, 0xB3F84338, 0xBD236222)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L17)

## tool_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#tool_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#tool_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#tool_proposal_iid)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID tool_proposal_iid = INLINE_UID(0x3F0C1B63, 0x0C314662, 0x8D38F14A, 0xFC3E2453)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L21)

## velocity_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#velocity_proposal_iid)

**使う場面**　VST3ツールに選択ノートの強弱変更を提案してほしい。

**得られるもの**　選択ノートに対するベロシティ案を受け取り、保存前にホストで検査できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID velocity_proposal_iid = INLINE_UID(0x78219BE3, 0xBD454255, 0x8BA1A3C4, 0x39356FC8)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L15)

## writeToolDescription

[EN](../../../../en/sdk/reference/cpp/tools.md#writetooldescription) · [ES](../../../../es/sdk/reference/cpp/tools.md#writetooldescription) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#writetooldescription)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

プラグインによって作成された安定したUTF-8宣言を提供します。

~~~cpp
inline Steinberg::tresult writeToolDescription(std::string_view declaration, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) noexcept
~~~

**戻り値** `Steinberg::tresult`

[宣言](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L120) · [実際の呼び出し](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L66)
