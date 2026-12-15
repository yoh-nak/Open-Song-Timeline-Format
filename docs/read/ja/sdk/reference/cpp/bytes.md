<a id="c--preview--retain-bytes-and-inspect-diagnostics"></a>
# C++（プレビュー） · 原本のバイト・版・診断を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/bytes.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/cpp/bytes.md)



原本のバイト・版・診断を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 別の保存時点や転送先のデータが元のバイト列と同じか照合したい | SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。 |
| [ByteError](#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。 | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [IProjectSyncSource](#iprojectsyncsource) | VST3のToolから最新の許可済みビューを取得したい | 指定改訂以上の読み取り専用ビューを取得する。 |
| [IProjectSyncTool](#iprojectsynctool) | VST3のToolに購読を接続して改訂を知らせたい | 読み取り元を接続または解除し、確定後に改訂を通知できる。 |
| [IProjectSyncView](#iprojectsyncview) | 大きな同期ビューを複数回に分けて読みたい | 同じ改訂に固定されたビューからバイト範囲を読み取る。 |
| [project_sync_source_iid](#project_sync_source_iid) | 購読元のインターフェースを照会したい | 読み取り専用スナップショットの取得に使う試作用IDを得る。 |
| [project_sync_tool_iid](#project_sync_tool_iid) | VST3の実インスタンスで同期対応を発見したい | 同期インターフェースの照会に使う試作用IDを得る。 |
| [project_sync_view_iid](#project_sync_view_iid) | 改訂に固定したビューのインターフェースを照会したい | ビューの長さと範囲を読み取るための試作用IDを得る。 |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/cpp/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/cpp/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#artifactidentity)

**使う場面**　別の保存時点や転送先のデータが元のバイト列と同じか照合したい。

**得られるもの**　SHA-256を比較に使える。成果物の識別情報には全体のバイト長も含まれる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `std::uint64_t byteLength` | — |
| `std::string sha256` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [操作の契約](../../API_REFERENCE.md#identity-value)

## ByteError

[EN](../../../../en/sdk/reference/cpp/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/cpp/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#byteerror)

**使う場面**　読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。

**得られるもの**　安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `explicit ByteError(const char* code)` | — |
| `const char* code() const noexcept` | 処理に失敗した理由を、アプリから判別できるエラーコードで取得する。 |

[宣言](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[EN](../../../../en/sdk/reference/cpp/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/cpp/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#bytesequence)

**使う場面**　編集で入力バッファーが変わっても、読込時の原本を再利用したい。

**得られるもの**　上限内で元バイトを保持し、必要な範囲を後から読み出せる。

**関連する仕様分野**　[SDK共通機能](../../../../../OVERVIEW.ja.md#sdk)

コントロールトレードの読者や編集者向けのオリジナルビートスナップショット。

~~~cpp
class ByteSequence final
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `using Bytes = std::vector<std::uint8_t>` | — |
| `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 |
| `std::uint64_t byteLength() const noexcept` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |
| `Bytes copyBytes() const` | 保持した内容をシリアライズや比較に使うバイト列として参照する。所有権は宣言に従う。 |
| `ArtifactIdentity identify() const` | 同一の原本かを後で照合できるように、長さとハッシュを取得する。 完全なアイデンティティをリンクされたホストプラットフォームの実装を使用して計算します。 |
| `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 結末に空っぽの範囲を含む粘着なしで半開いた間隔をコピーします。 |
| `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | 原本の指定範囲を取り出し、素材の部分読み出しや転送に使う。 |

**この型を使う操作** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[宣言](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [操作の契約](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## IProjectSyncSource

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsyncsource)

**使う場面**　VST3のToolから最新の許可済みビューを取得したい。

**得られるもの**　指定改訂以上の読み取り専用ビューを取得する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IProjectSyncSource : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API capture( Steinberg::uint64 minimumRevision, IProjectSyncView** view) = 0` | 入力のバイトを上限内で取得し、以後の編集とは独立した原本を保持する。 成功は、一つの独自のスナップショット参照を返します。撤回された情報源は捕獲を拒否する。 |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L24)

## IProjectSyncTool

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsynctool) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsynctool) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsynctool)

**使う場面**　VST3のToolに購読を接続して改訂を知らせたい。

**得られるもの**　読み取り元を接続または解除し、確定後に改訂を通知できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IProjectSyncTool : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API setProjectSyncSource(IProjectSyncSource* source) = 0` | 成功した関連付けは源を保存し、ゼロはそれを解放し、リリースします。 |
| `virtual Steinberg::tresult PLUGIN_API projectChanged(Steinberg::uint64 revision) = 0` | 新たな改正が待っている。帰り後、コントロールパス上の視点を読む。 |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L31)

## IProjectSyncView

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsyncview) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsyncview) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsyncview)

**使う場面**　大きな同期ビューを複数回に分けて読みたい。

**得られるもの**　同じ改訂に固定されたビューからバイト範囲を読み取る。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
class IProjectSyncView : public Steinberg::FUnknown
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API describe( Steinberg::uint64* revision, Steinberg::uint64* byteLength) = 0` | 読まれたみ、変えられない許可された視点。通話者は出力バッファーを所有しています。 |
| `virtual Steinberg::tresult PLUGIN_API copy( Steinberg::uint64 offset, char* buffer, Steinberg::uint32 length) = 0` | — |

[宣言](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L15)

## project_sync_source_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_source_iid)

**使う場面**　購読元のインターフェースを照会したい。

**得られるもの**　読み取り専用スナップショットの取得に使う試作用IDを得る。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_source_iid = INLINE_UID(0x4989CF30, 0xE7E24DFA, 0xA912795D, 0x70123C11)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L10)

## project_sync_tool_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_tool_iid)

**使う場面**　VST3の実インスタンスで同期対応を発見したい。

**得られるもの**　同期インターフェースの照会に使う試作用IDを得る。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

実験レビュー 1 ABIIIDをライブコンポーネントで確認します。

~~~cpp
inline constexpr Steinberg::TUID project_sync_tool_iid = INLINE_UID(0xC1531D84, 0x9FA94391, 0x8EC71719, 0x05C48301)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L8)

## project_sync_view_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_view_iid)

**使う場面**　改訂に固定したビューのインターフェースを照会したい。

**得られるもの**　ビューの長さと範囲を読み取るための試作用IDを得る。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_view_iid = INLINE_UID(0x8F6737F4, 0x47A54AF3, 0x91CF36B9, 0xB940AF19)
~~~

[宣言](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L12)
