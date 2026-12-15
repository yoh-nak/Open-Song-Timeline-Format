# Rust · preview API

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/rust/README.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/rust/README.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/rust/README.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/rust/README.md)

[全言語 / All languages](../README.md)

プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。

[Rust · preview manual](../../rust/README.md)

[OSTFの全体図 / Ecosystem map](../../../docs/OVERVIEW.md) · [仕様分野から探す / By area](#by-area) · [A–Z](#公開名一覧--az)

## CoreとValidationから呼び出す

| インポート先 | 操作 |
| --- | --- |
| `ostf_sdk_development::core` | 原本バイトの保持、CoreとOSTFPの読取、時間計算 |
| `ostf_sdk_development::validation` | Manifestの束縛とZIPメンバーの照合、指定された素材の照合 |

各関数・型はクレートルートからも引き続きインポートできる。次の例では、スコアと録音の原本をCoreで保持し、Validationで指定した資源IDと照合する。 [素材照合の引数と診断](score.md#inspect_supplied_core_resource)

~~~rust
use ostf_sdk_development::{
    core::ByteSequence,
    validation::{inspect_supplied_core_resource, ByteError, SuppliedCoreResource},
};

fn check_take(score: &[u8], wav: &[u8], max_bytes: u64) -> Result<SuppliedCoreResource, ByteError> {
    let score = ByteSequence::capture(score, max_bytes)?;
    let recording = ByteSequence::capture(wav, max_bytes)?;
    inspect_supplied_core_resource(&score, "daybreak.preview", &recording)
}
~~~

## 原本の範囲をコピーする / Copy a bounded range

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

ソース版の `sdk/rust` をCargoのpath依存に指定します。`?` は上限や範囲のエラーを呼び出し元に返します。[ByteSequence](bytes.md#bytesequence)

## 目的から探す / By task

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [inspect_score_overview](score.md#inspect_score_overview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

### 分野別の全項目 / All entries by topic

| 分野 / Topic | API |
|---|---|
| [プロジェクトを開き、宣言・素材・参照をたどる / Open packages and resolve resources](archive.md) | 20 |
| [譜面・ノート・時間軸・編集履歴を調べる / Read scores, notes, timing and history](score.md) | 22 |
| [原本のバイト・版・診断を扱う / Retain bytes and inspect diagnostics](bytes.md) | 3 |


## By area

APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。

### Core

[全体図での位置 / Role](../../../docs/OVERVIEW.md#core)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [inspect_score_overview](score.md#inspect_score_overview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | 同じ小節を2回通るときに、今回の通過を識別したい | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [SampleFrameFraction](score.md#sampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ScoreClipOverview](score.md#scoreclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | 途中の転調をタイムラインに表示したい | 変更位置とそこで有効になる調を追える。 |
| [ScoreKeyOverview](score.md#scorekeyoverview) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreKeyState](score.md#scorekeystate) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreMeterOverview](score.md#scoremeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい | 適用位置と拍子の分子・分母を知ることができる。 |
| [ScoreNoteOverview](score.md#scorenoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreNoteTarget](score.md#scorenotetarget) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreOverview](score.md#scoreoverview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [ScoreSectionOverview](score.md#scoresectionoverview) | イントロやサビなどの区間をタイムラインに表示したい | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreTempoOverview](score.md#scoretempooverview) | テンポトラックに速度の切替点を置きたい | 変更が始まるtickと、その位置からのBPMを読める。 |
| [ScoreTrackOverview](score.md#scoretrackoverview) | トラック一覧から特定パートのクリップをたどりたい | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [ScoreVisitPart](score.md#scorevisitpart) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |

### OSTFP

[全体図での位置 / Role](../../../docs/OVERVIEW.md#project)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | 同じ小節を2回通るときに、今回の通過を識別したい | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |

### Distributed Session

[全体図での位置 / Role](../../../docs/OVERVIEW.md#session)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |

### SDK utilities

[全体図での位置 / Role](../../../docs/OVERVIEW.md#sdk)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [ByteError](bytes.md#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](bytes.md#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [sha256](bytes.md#sha256) | 素材の原本をRustで照合するため、ダイジェストだけを計算したい | 指定したバイト列のSHA-256を32バイトで得る。既知のダイジェストと比較して、素材が一致するかを判定できる。 |

## 公開名一覧 / A–Z

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [ByteError](bytes.md#byteerror) | 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい | 安定した診断コードで失敗を分類し、利用者への説明や再試行の条件に使える。 |
| [ByteSequence](bytes.md#bytesequence) | 編集で入力バッファーが変わっても、読込時の原本を再利用したい | 上限内で元バイトを保持し、必要な範囲を後から読み出せる。 |
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [inspect_score_overview](score.md#inspect_score_overview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 照合結果から必須素材の問題と任意素材の欠落を判別したい | 元のアーカイブの識別情報と診断、未解決の任意素材IDが得られる。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 外部素材の照合で失敗した箇所を表示したい | 診断コード、対象ID、JSON Pointer、原因を取得できる。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | ZIP内のManifestからScoreや素材の所在を取り出したい | 厳密に読み取った宣言を、メンバーと資源束縛の照合に使える。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい | 先頭のmimetypeとManifestに関する認識結果を得る。全メンバーの整合性検査は後段で行う。 |
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | セッション準備時に、どの演奏経路を使うか知りたい | 保存済みのルート宣言を読み、開始位置や経路を決める材料にできる。 |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | ジャンプの前後で演奏カーソルを元の譜面に対応付けたい | 区間の譜面上の開始、演奏上の開始、長さを使って位置を換算できる。 |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | 同じ小節を2回通るときに、今回の通過を識別したい | VisitのIDを手掛かりに、演奏順のどの通過を扱っているか判断できる。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | ZIP内の1ファイルの所在や大きさを調べたい | 対象メンバーをパスで識別し、読み取りや宣言との照合に利用できる。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | ZIPに収まった譜面や素材を、ヘッダーとデータの対応を確かめて読みたい | 検査済みのメンバーを参照できる。格納のみのZIP32、Deflate対応のZIP32、対応範囲のZIP64などアーカイブに合う入口を選ぶ。 |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | 外部素材をプロジェクトで再生する前に照合したい | ホストが提供した素材のID・バイト数・SHA-256をManifestの宣言と照合する。 |
| [SampleFrameFraction](score.md#sampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ScoreClipOverview](score.md#scoreclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | 途中の転調をタイムラインに表示したい | 変更位置とそこで有効になる調を追える。 |
| [ScoreKeyOverview](score.md#scorekeyoverview) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreKeyState](score.md#scorekeystate) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreMeterOverview](score.md#scoremeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい | 適用位置と拍子の分子・分母を知ることができる。 |
| [ScoreNoteOverview](score.md#scorenoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreNoteTarget](score.md#scorenotetarget) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreOverview](score.md#scoreoverview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [ScoreSectionOverview](score.md#scoresectionoverview) | イントロやサビなどの区間をタイムラインに表示したい | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreTempoOverview](score.md#scoretempooverview) | テンポトラックに速度の切替点を置きたい | 変更が始まるtickと、その位置からのBPMを読める。 |
| [ScoreTrackOverview](score.md#scoretrackoverview) | トラック一覧から特定パートのクリップをたどりたい | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [ScoreVisitPart](score.md#scorevisitpart) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [sha256](bytes.md#sha256) | 素材の原本をRustで照合するため、ダイジェストだけを計算したい | 指定したバイト列のSHA-256を32バイトで得る。既知のダイジェストと比較して、素材が一致するかを判定できる。 |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | 抽出や再利用の前に、Manifestの宣言が実ファイルに合うか確認したい | 保存メンバーと宣言の照合結果を使って、譜面や明示的に束縛された資源を安全に参照できる。 |
