# Rust · preview · Open packages and resolve resources

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/rust/archive.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/rust/archive.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/rust/archive.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/rust/archive.md)

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [decode_ostfp_manifest_json](#decode_ostfp_manifest_json) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [inspect_ostfp_manifest_bindings](#inspect_ostfp_manifest_bindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_stored_zip](#inspect_ostfp_stored_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip](#inspect_ostfp_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip32](#inspect_ostfp_zip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfpManifestProjection](#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedRoute](#ostfppreparedroute) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedRouteDetails](#ostfppreparedroutedetails) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedSegment](#ostfppreparedsegment) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfpPreparedVisit](#ostfppreparedvisit) | 同じ小節を2回通るときに、今回の通過を識別したい | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfpStoredMember](#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpVerifiedBindings](#ostfpverifiedbindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [preflight_ostfp_external_assets](#preflight_ostfp_external_assets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [verify_ostfp_manifest_members](#verify_ostfp_manifest_members) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

## decode_ostfp_manifest_json

**使う場面 / When to use**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの / Outcome**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Decode the local member projection, rejecting duplicate JSON keys at every depth.

~~~rust
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpManifestProjection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest_json.rs#L304)

## inspect_ostfp_manifest_bindings

**使う場面 / When to use**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの / Outcome**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Verify Manifest members and index explicit local bindings using the bundled decoder and digest.  This API checks Manifest references. The caller is responsible for verifying resource declarations in the source documents before using their bindings.

~~~rust
pub fn inspect_ostfp_manifest_bindings( archive: &OstfpStoredZipInspection, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<OstfpVerifiedBindings<'_>, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpVerifiedBindings<'_>, ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L385)

## inspect_ostfp_prefix

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Recognize a stored mimetype header and the following Manifest header.  Only local header identification is performed. Archive member validation is separate.

~~~rust
pub fn inspect_ostfp_prefix( source: &[u8], max_byte_length: u64, ) -> Result<OstfpPrefixInspection, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpPrefixInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/ostfp.rs#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_stored_zip

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Inspect a single-disk ZIP32 OSTFP with stored, ordinary ASCII file members.

~~~rust
pub fn inspect_ostfp_stored_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpStoredZipInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L195) · [実際の呼び出し / Example](../../../sdk/rust/examples/check_ostfp_external_assets.rs#L46)

## inspect_ostfp_zip

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate single-disk ZIP32 or ZIP64, using the same raw Deflate callback contract as ZIP32.

~~~rust
pub fn inspect_ostfp_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値 / Returns** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L219)

## inspect_ostfp_zip32

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Validate stored and Deflate members in single-disk ZIP32.  The inflater receives raw Deflate bytes and a fixed-size output slice. It returns true only if the stream ended after consuming all input and writing all output.

~~~rust
pub fn inspect_ostfp_zip32( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値 / Returns** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L208)

## OstfpExternalAssetAssessment

**使う場面 / When to use**　照合結果から必須素材の問題と任意素材の欠落を判別したい。

**得られるもの / Outcome**　元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Bounded asset check results tied to the exact original OSTFP bytes.

~~~rust
pub struct OstfpExternalAssetAssessment
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `archive_sha256: [u8; 32]` | — |
| `archive_byte_length: u64` | — |
| `findings: Vec<OstfpExternalAssetFinding>` | — |
| `unresolved_optional_asset_ids: Vec<String>` | — |

**この型を使う操作 / Used by** [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L258) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

**使う場面 / When to use**　外部素材の照合で失敗した箇所を表示したい。

**得られるもの / Outcome**　診断コード、対象ID、JSON Pointer、原因を取得できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

A failed external asset check with a stable code and Manifest location.

~~~rust
pub struct OstfpExternalAssetFinding
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `error: ByteError` | — |
| `target_id: String` | — |
| `pointer: String` | — |
| `cause: &'static str` | — |

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L249)

## OstfpManifestProjection

**使う場面 / When to use**　ZIP内のManifestからScoreや素材の所在を取り出したい。

**得られるもの / Outcome**　厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

The portion of a strict host-decoded Manifest used for verifying member identities.

~~~rust
pub struct OstfpManifestProjection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `package_format: String` | — |
| `package_version: String` | — |
| `score_format: String` | — |
| `score_version: String` | — |
| `score: OstfpMemberDeclaration` | — |
| `documents: Vec<OstfpMemberDeclaration>` | — |
| `assets: Vec<OstfpMemberDeclaration>` | — |
| `history: Vec<OstfpMemberDeclaration>` | — |

**この型を使う操作 / Used by** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L16)

## OstfpMemberDeclaration

**使う場面 / When to use**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの / Outcome**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

A local member's identity declared by an OSTFP Manifest.

~~~rust
pub struct OstfpMemberDeclaration
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `path: String` | — |
| `sha256: [u8; 32]` | — |
| `byte_length: Option<u64>` | — |

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L8)

## OstfpPrefixInspection

**使う場面 / When to use**　ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。

**得られるもの / Outcome**　先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Original OSTFP bytes after checking the first two local headers.

~~~rust
pub struct OstfpPrefixInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |

**この型を使う操作 / Used by** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言 / Source](../../../sdk/rust/src/ostfp.rs#L8)

## OstfpPreparedRoute

**使う場面 / When to use**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの / Outcome**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Verified finite route and the index of the snapshot's anchor Visit.

~~~rust
pub struct OstfpPreparedRoute
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `anchor_index: usize` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L48)

## OstfpPreparedRouteDetails

**使う場面 / When to use**　セッション準備時に、どの演奏経路を使うか知りたい。

**得られるもの / Outcome**　保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Verified route with one segment list per Visit, in playback order.

~~~rust
pub struct OstfpPreparedRouteDetails
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `route: OstfpPreparedRoute` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L63)

## OstfpPreparedSegment

**使う場面 / When to use**　ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。

**得られるもの / Outcome**　区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

One source interval projected into the finite performance clock.

~~~rust
pub struct OstfpPreparedSegment
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `source_start_tick: u64` | — |
| `performance_start_tick: u64` | — |
| `duration_ticks: u64` | — |

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L55)

## OstfpPreparedVisit

**使う場面 / When to use**　同じ小節を2回通るときに、今回の通過を識別したい。

**得られるもの / Outcome**　VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTFP](../../../docs/OVERVIEW.md#project)

One prepared Visit in performance order. Positions and duration are in Score ticks.

~~~rust
pub struct OstfpPreparedVisit
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `visit_id: String` | — |
| `source_tick: u64` | — |
| `performance_tick: u64` | — |
| `duration_ticks: u64` | — |

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L39)

## OstfpStoredMember

**使う場面 / When to use**　ZIP内の1ファイルの所在や大きさを調べたい。

**得られるもの / Outcome**　対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~rust
pub struct OstfpStoredMember
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pub fn path(&self) -> &str` | メンバーが格納されたパッケージ内のパスを調べる。 |
| `pub fn byte_length(&self) -> u64` | 素材や原本のバイト数を調べて、読み出す範囲を決める。 |

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L11)

## OstfpStoredZipInspection

**使う場面 / When to use**　ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。

**得られるもの / Outcome**　検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

~~~rust
pub struct OstfpStoredZipInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pub fn original(&self) -> &ByteSequence` | 検査に使ったZIPそのもののバイトを再利用する。 |
| `pub fn members(&self) -> &[OstfpStoredMember]` | ZIP内のメンバーを列挙し、取り出すファイルを選ぶ。 |
| `pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError>` | パッケージ内のファイルを指定パスで読み出す。 |

**この型を使う操作 / Used by** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) · [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) · [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L28)

## OstfpVerifiedBindings

**使う場面 / When to use**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの / Outcome**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Local Manifest bindings backed by byte-verified archive members.

~~~rust
pub struct OstfpVerifiedBindings<'a>
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `pub fn score(&self) -> &'a [u8]` | 検査したプロジェクトから譜面を参照する。 |
| `pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError>` | パッケージの譜面からタイムラインやトラックの概要を表示する。 Read the overview from the caller's verified Score member. |
| `pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError>` | 有限の演奏プランをたどり、譜面のどの区間がどの順番で演奏されるか調べる。 Read one finite plan directly from the verified package Score member. |
| `pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]>` | パッケージに同梱された素材を取り出す。 |
| `pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]>` | 文書が参照する素材を特定して利用する。 Resolve an exact Manifest binding from a document resource identity. |
| `pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Result<Option<&'a [u8]>, ByteError>` | 宣言された素材の参照情報を調べる。 Also verify the resource declaration and, for 5.4 Reproducibility, its dependency graph. |
| `pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str) -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>` | 再現性の確認に使う資料をプロジェクト内で探す。 Look up the root and its transitive 5.4 Reproducibility dependencies. The root comes first, followed by dependencies in depth-first declaration order. A shared dependency appears once. An absent root binding returns `None`. A missing or mismatched dependency binding fails the entire lookup. |
| `pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError>` | プロジェクトが宣言した素材の対応を一括で照合する。 Check every explicit binding against its owning document. Unsupported source profiles produce an error. Unbound declarations and whole-document semantics are outside this check. |
| `pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError>` | 付随文書が参照している譜面とパッケージのScoreが一致するか確認する。 Check Score pins and any Production Session pins in the candidate Production Session, Expression and DSP documents. For Prepared Distributed Session, check the Score identity and the plan/Visit reference. |
| `pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError>` | 準備済みセッションに保存された開始条件や演奏経路を確認する。 Check candidate companion pins and return the prepared route, if present. |
| `pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError>` | 準備済みセッションに保存された開始条件や演奏経路を確認する。 Check candidate companion pins and project all source intervals in playback order. |
| `pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError>` | パッケージに付いた根拠と対象資料の対応を点検する。 Check both candidate Package Evidence roles against the active Manifest projection. JSON object order is ignored and decimal values are compared without binary rounding. |

**この型を使う操作 / Used by** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L69)

## preflight_ostfp_external_assets

**使う場面 / When to use**　外部素材をプロジェクトで再生する前に照合したい。

**得られるもの / Outcome**　ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Verify local Manifest members and compare host-authorized external bytes by ID.  Findings for declared assets follow Manifest order, then undeclared inputs follow supplied order. Optional missing assets are reported separately. Bad archives, malformed declarations, duplicate input IDs and limit failures return a `ByteError`. The check performs no URI access or document binding.

~~~rust
pub fn preflight_ostfp_external_assets( archive: &OstfpStoredZipInspection, supplied: &[(&str, &[u8])], max_manifest_bytes: u64, max_member_bytes: u64, max_supplied_bytes: u64, ) -> Result<OstfpExternalAssetAssessment, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpExternalAssetAssessment, ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L271) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../sdk/rust/examples/check_ostfp_external_assets.rs#L56)

## verify_ostfp_manifest_members

**使う場面 / When to use**　抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。

**得られるもの / Outcome**　保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。

**仕様分野 / Area**　[OSTFP](../../../docs/OVERVIEW.md#project)

Check the supported version pair, local member coverage, lengths and SHA-256.  The JSON callback must reject malformed input and duplicate JSON keys. Lengths are required for asset and history declarations. Return exact Score bytes only after all declared members are verified.

~~~rust
pub fn verify_ostfp_manifest_members( archive: &OstfpStoredZipInspection, decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>
~~~

**戻り値 / Returns** `Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L234)
