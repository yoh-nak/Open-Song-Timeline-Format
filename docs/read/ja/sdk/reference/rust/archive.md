<a id="rust--preview--open-packages-and-resolve-resources"></a>
# Rust（プレビュー） · プロジェクトを開き、宣言・素材・参照をたどる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/archive.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/rust/archive.md)



プロジェクトを開き、宣言・素材・参照をたどる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [decode_ostfp_manifest_json](#decode_ostfp_manifest_json) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [inspect_ostfp_manifest_bindings](#inspect_ostfp_manifest_bindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_stored_zip](#inspect_ostfp_stored_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip](#inspect_ostfp_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip32](#inspect_ostfp_zip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfpManifestProjection](#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい。 | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。 | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedRoute](#ostfppreparedroute) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedRouteDetails](#ostfppreparedroutedetails) | セッション準備時に、どの演奏経路を使うか知りたい。 | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedSegment](#ostfppreparedsegment) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。 | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfpPreparedVisit](#ostfppreparedvisit) | 同じ小節を2回通るときに、今回の通過を識別したい。 | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfpStoredMember](#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい。 | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。 | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpVerifiedBindings](#ostfpverifiedbindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [preflight_ostfp_external_assets](#preflight_ostfp_external_assets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [verify_ostfp_manifest_members](#verify_ostfp_manifest_members) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

## decode_ostfp_manifest_json

[EN](../../../../en/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [ES](../../../../es/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [ZH](../../../../zh/sdk/reference/rust/archive.md#decode_ostfp_manifest_json)

**使う場面**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

地元のメンバープロジェクションを解除し、あらゆる深さで複数のJSONキーを拒否します。

~~~rust
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError>
~~~

**戻り値** `Result<OstfpManifestProjection, ByteError>`

[宣言](../../../../../../sdk/rust/src/manifest_json.rs#L304)

## inspect_ostfp_manifest_bindings

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings)

**使う場面**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

マニフェストメンバーを確認し、バックアップデコーダーと消化器を使用して明確な地元の結合をインデックスします。この API は Manifest 参照をチェックします。呼び出し者は、その結合を使用する前に、ソース文書にリソース宣言を確認する責任があります。

~~~rust
pub fn inspect_ostfp_manifest_bindings( archive: &OstfpStoredZipInspection, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<OstfpVerifiedBindings<'_>, ByteError>
~~~

**戻り値** `Result<OstfpVerifiedBindings<'_>, ByteError>`

[宣言](../../../../../../sdk/rust/src/manifest.rs#L385)

## inspect_ostfp_prefix

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_prefix)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

保存されたミメタイプヘッダーと次のマニフェストヘッダーを認識します。地元のヘッダーのみの識別が行われます。アーカイブメンバーの有効性は別々です。

~~~rust
pub fn inspect_ostfp_prefix( source: &[u8], max_byte_length: u64, ) -> Result<OstfpPrefixInspection, ByteError>
~~~

**戻り値** `Result<OstfpPrefixInspection, ByteError>`

[宣言](../../../../../../sdk/rust/src/ostfp.rs#L53) · [操作の契約](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_stored_zip

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

シングルディスク ZIP32 OSTFP を保存され、通常の ASCII ファイルメンバーで検証します。

~~~rust
pub fn inspect_ostfp_stored_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値** `Result<OstfpStoredZipInspection, ByteError>`

[宣言](../../../../../../sdk/rust/src/stored_zip.rs#L195) · [実際の呼び出し](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L46)

## inspect_ostfp_zip

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_zip)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

単一ディスク ZIP32 または ZIP64 を有効にし、ZIP32 と同様の原料 Deflate 通話契約を使用します。

~~~rust
pub fn inspect_ostfp_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[宣言](../../../../../../sdk/rust/src/stored_zip.rs#L219)

## inspect_ostfp_zip32

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_zip32)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

ZIP32 シングルディスクで保存されたメンバーを有効化し、デフラットします。インフレターは原油デフライトバイトと固定サイズの出力スライスを受け取ります。それは、すべての入力を消費し、すべての出力を書いた後に流れが終了した場合にのみ真実に戻ります。

~~~rust
pub fn inspect_ostfp_zip32( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[宣言](../../../../../../sdk/rust/src/stored_zip.rs#L208)

## OstfpExternalAssetAssessment

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpexternalassetassessment)

**使う場面**　照合結果から必須素材の問題と任意素材の欠落を判別したい。

**得られるもの**　元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

元のOSTFPの正確なバイト列に結び付いた、上限付き素材照合の結果。

~~~rust
pub struct OstfpExternalAssetAssessment
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `archive_sha256: [u8; 32]` | — |
| `archive_byte_length: u64` | — |
| `findings: Vec<OstfpExternalAssetFinding>` | — |
| `unresolved_optional_asset_ids: Vec<String>` | — |

**この型を使う操作** [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[宣言](../../../../../../sdk/rust/src/manifest.rs#L258) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpexternalassetfinding)

**使う場面**　外部素材の照合で失敗した箇所を表示したい。

**得られるもの**　診断コード、対象ID、JSON Pointer、原因を取得できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

外部素材の照合失敗を示す安定コードとManifest内の位置。

~~~rust
pub struct OstfpExternalAssetFinding
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `error: ByteError` | — |
| `target_id: String` | — |
| `pointer: String` | — |
| `cause: &'static str` | — |

[宣言](../../../../../../sdk/rust/src/manifest.rs#L249)

## OstfpManifestProjection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpmanifestprojection)

**使う場面**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

メンバーのアイデンティティを確認するために使用された厳密にホストデコードされたマニフェストの一部。

~~~rust
pub struct OstfpManifestProjection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `package_format: String` | — |
| `package_version: String` | — |
| `score_format: String` | — |
| `score_version: String` | — |
| `score: OstfpMemberDeclaration` | — |
| `documents: Vec<OstfpMemberDeclaration>` | — |
| `assets: Vec<OstfpMemberDeclaration>` | — |
| `history: Vec<OstfpMemberDeclaration>` | — |

**この型を使う操作** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[宣言](../../../../../../sdk/rust/src/manifest.rs#L16)

## OstfpMemberDeclaration

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpmemberdeclaration)

**使う場面**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

地元のメンバーのアイデンティティは、OSTFPマニフェストによって宣言された。

~~~rust
pub struct OstfpMemberDeclaration
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `path: String` | — |
| `sha256: [u8; 32]` | — |
| `byte_length: Option<u64>` | — |

[宣言](../../../../../../sdk/rust/src/manifest.rs#L8)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpprefixinspection)

**使う場面**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナル OSTFP バイトは、最初の 2 つの地元のヘッダーをチェックした後です。

~~~rust
pub struct OstfpPrefixInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |

**この型を使う操作** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言](../../../../../../sdk/rust/src/ostfp.rs#L8)

## OstfpPreparedRoute

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedroute) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedroute) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedroute)

**使う場面**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

確認された終了ルートとスナップショットのアンカーのインデックス Visit。

~~~rust
pub struct OstfpPreparedRoute
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `anchor_index: usize` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |

[宣言](../../../../../../sdk/rust/src/manifest.rs#L48)

## OstfpPreparedRouteDetails

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedroutedetails)

**使う場面**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

訪問ごとに1セグメントリストで確認されたルート、プレイバックの順序で。

~~~rust
pub struct OstfpPreparedRouteDetails
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `route: OstfpPreparedRoute` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |

[宣言](../../../../../../sdk/rust/src/manifest.rs#L63)

## OstfpPreparedSegment

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedsegment) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedsegment) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedsegment)

**使う場面**　ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。

**得られるもの**　区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

1 ソース インターバルが最終パフォーマンス 時計にプロジェクトされます。

~~~rust
pub struct OstfpPreparedSegment
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `source_start_tick: u64` | — |
| `performance_start_tick: u64` | — |
| `duration_ticks: u64` | — |

[宣言](../../../../../../sdk/rust/src/manifest.rs#L55)

## OstfpPreparedVisit

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedvisit) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedvisit) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedvisit)

**使う場面**　同じ小節を2回通るときに、今回の通過を識別したい。

**得られるもの**　VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

1 実行順序で準備された訪問ポジションと期間はスコアティックにあります。

~~~rust
pub struct OstfpPreparedVisit
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `visit_id: String` | — |
| `source_tick: u64` | — |
| `performance_tick: u64` | — |
| `duration_ticks: u64` | — |

[宣言](../../../../../../sdk/rust/src/manifest.rs#L39)

## OstfpStoredMember

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpstoredmember) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpstoredmember) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpstoredmember)

**使う場面**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~rust
pub struct OstfpStoredMember
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `pub fn path(&self) -> &str` | メンバーが格納されたパッケージ内のパスを調べる。 |
| `pub fn byte_length(&self) -> u64` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |

[宣言](../../../../../../sdk/rust/src/stored_zip.rs#L11)

## OstfpStoredZipInspection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpstoredzipinspection)

**使う場面**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~rust
pub struct OstfpStoredZipInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `pub fn original(&self) -> &ByteSequence` | 検査に使ったZIPそのもののバイトを再利用する。 |
| `pub fn members(&self) -> &[OstfpStoredMember]` | ZIP内のメンバーを列挙し、取り出すファイルを選ぶ。 |
| `pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError>` | パッケージ内のファイルを指定パスで読み出す。 |

**この型を使う操作** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) · [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) · [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[宣言](../../../../../../sdk/rust/src/stored_zip.rs#L28)

## OstfpVerifiedBindings

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpverifiedbindings)

**使う場面**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

バイテ確認されたアーカイブメンバーによってサポートされる地元のマニフェストリンク。

~~~rust
pub struct OstfpVerifiedBindings<'a>
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `pub fn score(&self) -> &'a [u8]` | 検査したプロジェクトから譜面を参照する。 |
| `pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError>` | パッケージの譜面からタイムラインやトラックの概要を表示する。 通話者の確認されたスコアメンバーから概要を読み取る。 |
| `pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError>` | 有限の演奏プランをたどり、譜面のどの区間がどの順番で演奏されるか調べる。 最終計画を、確認されたパッケージのスコアメンバーから直接読む。 |
| `pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]>` | パッケージに同梱された素材を取り出す。 |
| `pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]>` | 文書が参照する素材を特定して利用する。 文書資源アイデンティティから正確なマニフェストを結びつける。 |
| `pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Result<Option<&'a [u8]>, ByteError>` | 宣言された素材の参照情報を調べる。 また、リソース宣言を確認し、再生可能性 5.4 の場合、その依存度グラフを確認します。 |
| `pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str) -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>` | 再現性の確認に使う資料をプロジェクト内で探す。 根とその移行性 5.4 生殖性依存症を調べる。根はまず来て、次に深い最初の宣言の順序で依存症が続きます。共通の依存性が一度現れる。欠席の根結びつきが戻ってくる `None`」欠けているか不適切な依存性の結びつきは、全体の見通しを失敗させます。 |
| `pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError>` | プロジェクトが宣言した素材の対応を一括で照合する。 持っている文書に対するあらゆる明確な義務を確認する。サポートされていないソースプロファイルはエラーを引き起こします。無制限の宣言と全文書セマンティックは、このチェックの外にあります。 |
| `pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError>` | 付随文書が参照している譜面とパッケージのScoreが一致するか確認する。 スコアピンと生産セッションピンは、候補生産セッション、表現およびDSP文書でチェックします。準備済み配布セッションの場合は、スコアアイデンティティとプラン/訪問参照を確認してください。 |
| `pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError>` | 準備済みセッションに保存された開始条件や演奏経路を確認する。 候補者同伴のピンをチェックし、準備されたルートを返します。 |
| `pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError>` | 準備済みセッションに保存された開始条件や演奏経路を確認する。 候補者同伴のピンをチェックし、プレイバックの順序ですべてのソースインターバルをプロジェクトします。 |
| `pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError>` | パッケージに付いた根拠と対象資料の対応を点検する。 候補者パッケージ証拠の両方の役割を、アクティブなマニフェストプロジェクションに対してチェックします。JSON オブジェクトの順序は無視され、二重回転なしで十数値が比較されます。 |

**この型を使う操作** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)

[宣言](../../../../../../sdk/rust/src/manifest.rs#L69)

## preflight_ostfp_external_assets

[EN](../../../../en/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [ES](../../../../es/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [ZH](../../../../zh/sdk/reference/rust/archive.md#preflight_ostfp_external_assets)

**使う場面**　外部素材をプロジェクトで再生する前に照合したい。

**得られるもの**　ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

Manifestのローカルメンバーと、ホストが承認した外部バイト列を素材IDで照合します。宣言済みの素材はManifest順、未宣言の素材は入力順に診断を返します。任意素材の欠落は別に報告します。不正なアーカイブや宣言、重複ID、上限超過の場合に返すのは `ByteError`。URIへのアクセスと文書の束縛解決は別の操作で行います。

~~~rust
pub fn preflight_ostfp_external_assets( archive: &OstfpStoredZipInspection, supplied: &[(&str, &[u8])], max_manifest_bytes: u64, max_member_bytes: u64, max_supplied_bytes: u64, ) -> Result<OstfpExternalAssetAssessment, ByteError>
~~~

**戻り値** `Result<OstfpExternalAssetAssessment, ByteError>`

[宣言](../../../../../../sdk/rust/src/manifest.rs#L271) · [操作の契約](../../API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L56)

## verify_ostfp_manifest_members

[EN](../../../../en/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [ES](../../../../es/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [ZH](../../../../zh/sdk/reference/rust/archive.md#verify_ostfp_manifest_members)

**使う場面**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**関連する仕様分野**　[OSTFP](../../../../../OVERVIEW.ja.md#project)

サポートされたバージョンカップル、地元のメンバーカバー、長さ、SHA-256をチェックします。JSONの呼び出しは、誤った入力を拒否し、JSONキーを複製する必要があります。長さは、資産および歴史申告のために必要です。正確なスコアバイトを返すのは、すべての宣言されたメンバーが確認された後にのみです。

~~~rust
pub fn verify_ostfp_manifest_members( archive: &OstfpStoredZipInspection, decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>
~~~

**戻り値** `Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>`

[宣言](../../../../../../sdk/rust/src/manifest.rs#L234)
