<a id="rust--preview-api"></a>
# Rust API（プレビュー）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/rust/README.md)



[SDK言語一覧](../../../../../../sdk/reference/README.ja.md)

プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。

[ラスト · preview manual](../../rust/README.md)

[OSTFの全体図](../../../../../OVERVIEW.ja.md) · [仕様分野から探す](#by-area)

<a id="原本の範囲をコピーする--copy-a-bounded-range"></a>
## 原本の範囲をコピーする

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

ソース版の `sdk/rust` をCargoのpath依存に指定します。`?` は上限や範囲のエラーを呼び出し元に返します。[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## 目的から探す

| したいこと | 最初に呼ぶAPI |
|---|---|
| 選択した小節が再生時間にして何秒か、タイムラインに表示したい | [elapsed_score_seconds](score.md#elapsed_score_seconds) |
| Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。 | [inspect_score_overview](score.md#inspect_score_overview) |
| リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) |
| 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。 | [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 分野別の全項目

- [プロジェクトを開き、宣言・素材・参照をたどる](archive.md) (17)
- [譜面・ノート・時間軸・編集履歴を調べる](score.md) (22)
- [原本のバイト・版・診断を扱う](bytes.md) (3)

<a id="by-area"></a>
## 仕様分野から探す

APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。

### Core

[全体図での位置](../../../../../OVERVIEW.ja.md#core)

- [elapsed_sample_frames](score.md#elapsed_sample_frames)
- [elapsed_score_seconds](score.md#elapsed_score_seconds)
- [inspect_score_overview](score.md#inspect_score_overview)
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [SampleFrameFraction](score.md#sampleframefraction)
- [ScoreClipOverview](score.md#scoreclipoverview)
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview)
- [ScoreKeyOverview](score.md#scorekeyoverview)
- [ScoreKeyState](score.md#scorekeystate)
- [ScoreMeterOverview](score.md#scoremeteroverview)
- [ScoreNoteOverview](score.md#scorenoteoverview)
- [ScoreNoteTarget](score.md#scorenotetarget)
- [ScoreOverview](score.md#scoreoverview)
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute)
- [ScoreSectionOverview](score.md#scoresectionoverview)
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview)
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget)
- [ScoreTempoOverview](score.md#scoretempooverview)
- [ScoreTrackOverview](score.md#scoretrackoverview)
- [ScoreVisitPart](score.md#scorevisitpart)
- [SuppliedCoreResource](score.md#suppliedcoreresource)

### OSTFP

[全体図での位置](../../../../../OVERVIEW.ja.md#project)

- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json)
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip)
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip)
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings)
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

<a id="distributed-session"></a>
### 配布セッション

[全体図での位置](../../../../../OVERVIEW.ja.md#session)

- [OstfpPreparedRoute](archive.md#ostfppreparedroute)
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails)

<a id="sdk-utilities"></a>
### SDK共通機能

[全体図での位置](../../../../../OVERVIEW.ja.md#sdk)

- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)
- [sha256](bytes.md#sha256)


<a id="公開名一覧--az"></a>
## 公開名一覧

- [ByteError](bytes.md#byteerror) — 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい。
- [ByteSequence](bytes.md#bytesequence) — 編集で入力バッファーが変わっても、読込時の原本を再利用したい
- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) — ZIP内のManifestからScoreや素材の所在を取り出したい。
- [elapsed_sample_frames](score.md#elapsed_sample_frames) — 譜面の区間を音声バッファーの長さに換算したい
- [elapsed_score_seconds](score.md#elapsed_score_seconds) — 選択した小節が再生時間にして何秒か、タイムラインに表示したい
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) — 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) — ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [inspect_score_overview](score.md#inspect_score_overview) — Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) — リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) — 単体スコアに記録した素材IDと受け取ったファイルを照合したい
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — ZIP内のManifestからScoreや素材の所在を取り出したい。
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — ZIP内の1ファイルの所在や大きさを調べたい。
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい。
- [OstfpPreparedRoute](archive.md#ostfppreparedroute) — セッション準備時に、どの演奏経路を使うか知りたい。
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) — セッション準備時に、どの演奏経路を使うか知りたい。
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment) — ジャンプの前後で演奏カーソルを元の譜面に対応付けたい。
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit) — 同じ小節を2回通るときに、今回の通過を識別したい。
- [OstfpStoredMember](archive.md#ostfpstoredmember) — ZIP内の1ファイルの所在や大きさを調べたい。
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい。
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) — 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。
- [SampleFrameFraction](score.md#sampleframefraction) — 譜面の区間を音声バッファーの長さに換算したい
- [ScoreClipOverview](score.md#scoreclipoverview) — アレンジ画面にクリップを配置し、中のノートを一覧にしたい。
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) — 途中の転調をタイムラインに表示したい。
- [ScoreKeyOverview](score.md#scorekeyoverview) — 曲の調の情報が確定しているかを確認したい。
- [ScoreKeyState](score.md#scorekeystate) — 曲の調の情報が確定しているかを確認したい。
- [ScoreMeterOverview](score.md#scoremeteroverview) — 拍子変更に合わせて拍や小節のガイドを描きたい。
- [ScoreNoteOverview](score.md#scorenoteoverview) — ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。
- [ScoreNoteTarget](score.md#scorenotetarget) — ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。
- [ScoreOverview](score.md#scoreoverview) — Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) — リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。
- [ScoreSectionOverview](score.md#scoresectionoverview) — イントロやサビなどの区間をタイムラインに表示したい。
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) — 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) — 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。
- [ScoreTempoOverview](score.md#scoretempooverview) — テンポトラックに速度の切替点を置きたい。
- [ScoreTrackOverview](score.md#scoretrackoverview) — トラック一覧から特定パートのクリップをたどりたい。
- [ScoreVisitPart](score.md#scorevisitpart) — 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。
- [sha256](bytes.md#sha256) — 素材の原本をRustで照合するため、ダイジェストだけを計算したい。
- [SuppliedCoreResource](score.md#suppliedcoreresource) — 単体スコアに記録した素材IDと受け取ったファイルを照合したい
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) — 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい。
