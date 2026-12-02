<a id="rust--preview--read-scores-notes-timing-and-history"></a>
# Rust（プレビュー） · 譜面・ノート・時間軸・編集履歴を調べる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/score.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/rust/score.md)



譜面・ノート・時間軸・編集履歴を調べる

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [elapsed_sample_frames](#elapsed_sample_frames) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [elapsed_score_seconds](#elapsed_score_seconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [inspect_score_overview](#inspect_score_overview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。 | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [SampleFrameFraction](#sampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ScoreClipOverview](#scoreclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい。 | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [ScoreKeyChangeOverview](#scorekeychangeoverview) | 途中の転調をタイムラインに表示したい。 | 変更位置とそこで有効になる調を追える。 |
| [ScoreKeyOverview](#scorekeyoverview) | 曲の調の情報が確定しているかを確認したい。 | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreKeyState](#scorekeystate) | 曲の調の情報が確定しているかを確認したい。 | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreMeterOverview](#scoremeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい。 | 適用位置と拍子の分子・分母を知ることができる。 |
| [ScoreNoteOverview](#scorenoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。 | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreNoteTarget](#scorenotetarget) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。 | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreOverview](#scoreoverview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。 | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [ScorePerformancePlanRoute](#scoreperformanceplanroute) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [ScoreSectionOverview](#scoresectionoverview) | イントロやサビなどの区間をタイムラインに表示したい。 | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [ScoreSpecialTrackOverview](#scorespecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。 | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreSpecialTrackTarget](#scorespecialtracktarget) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。 | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreTempoOverview](#scoretempooverview) | テンポトラックに速度の切替点を置きたい。 | 変更が始まるtickと、その位置からのBPMを読める。 |
| [ScoreTrackOverview](#scoretrackoverview) | トラック一覧から特定パートのクリップをたどりたい。 | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [ScoreVisitPart](#scorevisitpart) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。 | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [SuppliedCoreResource](#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |

## elapsed_sample_frames

[EN](../../../../en/sdk/reference/rust/score.md#elapsed_sample_frames) · [ES](../../../../es/sdk/reference/rust/score.md#elapsed_sample_frames) · [ZH](../../../../zh/sdk/reference/rust/score.md#elapsed_sample_frames)

**使う場面**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![44.1 kHzで2拍の長さをフレーム数に換算](../../../../../images/workflows/ja/selection-time.svg)

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

元のJSONの十進BPMと指定したサンプルレートを使い、開始tickから終了tickの手前までのフレーム数を既約分数で返します。丸め方はホストが選べます。

~~~rust
pub fn elapsed_sample_frames( score: &ByteSequence, start_tick: u64, end_tick: u64, sample_rate_hz: u32, ) -> Result<SampleFrameFraction, ByteError>
~~~

**戻り値** `Result<SampleFrameFraction, ByteError>`

[宣言](../../../../../../sdk/rust/src/score_frames.rs#L68) · [操作の契約](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [実際の呼び出し](../../../../../../sdk/rust/examples/selection_time.rs#L26)

## elapsed_score_seconds

[EN](../../../../en/sdk/reference/rust/score.md#elapsed_score_seconds) · [ES](../../../../es/sdk/reference/rust/score.md#elapsed_score_seconds) · [ZH](../../../../zh/sdk/reference/rust/score.md#elapsed_score_seconds)

**使う場面**　選択した小節が再生時間にして何秒か、タイムラインに表示したい。

**得られるもの**　譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ480 tickの2区間をテンポ変更前後の秒数と比較](../../../../../images/api/ja/tempo.svg)

120 BPMの1拍は0.5秒、60 BPMの1拍は1秒です。この2拍を選んだ範囲の再生時間は合計1.5秒です。

選択したスコア区間 [start_tick, end_tick) の秒数を、各tickで有効なテンポから求めます。演奏プランの反復は含みません。

~~~rust
pub fn elapsed_score_seconds(score: &ScoreOverview, start_tick: u64, end_tick: u64) -> Result<f64, ByteError>
~~~

**戻り値** `Result<f64, ByteError>`

[宣言](../../../../../../sdk/rust/src/score.rs#L280) · [操作の契約](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor) · [実際の呼び出し](../../../../../../sdk/rust/examples/selection_time.rs#L30)

## inspect_score_overview

[EN](../../../../en/sdk/reference/rust/score.md#inspect_score_overview) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_score_overview) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_score_overview)

**使う場面**　Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。

**得られるもの**　曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ディスプレイのための限定スコアプロジェクションを読む。オリジナルのバイトが保存されています。

~~~rust
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError>
~~~

**戻り値** `Result<ScoreOverview, ByteError>`

[宣言](../../../../../../sdk/rust/src/score.rs#L274) · [実際の呼び出し](../../../../../../sdk/rust/examples/selection_time.rs#L29)

## inspect_score_performance_plan_route

[EN](../../../../en/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_score_performance_plan_route)

**使う場面**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

正確なスタンダード 5.4 または候補 6.0 スコア バイトから 1 つの最終計画をチェックします。これは、プレイバックを適用せずにタイミング、オーダー、およびトラックの参照をチェックします。

~~~rust
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError>
~~~

**戻り値** `Result<ScorePerformancePlanRoute, ByteError>`

[宣言](../../../../../../sdk/rust/src/score.rs#L27) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_supplied_core_resource

[EN](../../../../en/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_supplied_core_resource)

**使う場面**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![同じ長さの2つのWAVを照合する](../../../../../images/workshop/ja/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

ホストが選んだファイルの実バイトを、Core 5.4.0または6.0.0の素材IDと照合します。スコアと素材の両方で元のバイトを保持し、URIは記録どおりに返します。ファイルの取得は呼び出し側が行います。照合時に音声のデコードは行いません。

~~~rust
pub fn inspect_supplied_core_resource( score: &ByteSequence, resource_id: &str, supplied: &ByteSequence, ) -> Result<SuppliedCoreResource, ByteError>
~~~

**戻り値** `Result<SuppliedCoreResource, ByteError>`

[宣言](../../../../../../sdk/rust/src/score_resource.rs#L23) · [操作の契約](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し](../../../../../../sdk/rust/examples/check_recording.rs#L34)

## SampleFrameFraction

[EN](../../../../en/sdk/reference/rust/score.md#sampleframefraction) · [ES](../../../../es/sdk/reference/rust/score.md#sampleframefraction) · [ZH](../../../../zh/sdk/reference/rust/score.md#sampleframefraction)

**使う場面**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストが整数の境界に丸める前の長さをオーディオのフレーム数で表します。

~~~rust
pub struct SampleFrameFraction
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `numerator: u64` | — |
| `denominator: u64` | — |

**この型を使う操作** [elapsed_sample_frames](score.md#elapsed_sample_frames)

[宣言](../../../../../../sdk/rust/src/score_frames.rs#L7)

## ScoreClipOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoreclipoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoreclipoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreclipoverview)

**使う場面**　アレンジ画面にクリップを配置し、中のノートを一覧にしたい。

**得られるもの**　クリップの識別子、開始位置、長さと格納ノートを参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreClipOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: String` | — |
| `name: Option<String>` | — |
| `enabled: bool` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `note_count: usize` | — |
| `notes: Vec<ScoreNoteOverview>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L244)

## ScoreKeyChangeOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorekeychangeoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeychangeoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeychangeoverview)

**使う場面**　途中の転調をタイムラインに表示したい。

**得られるもの**　変更位置とそこで有効になる調を追える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreKeyChangeOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: String` | — |
| `at_tick: u64` | — |
| `key: ScoreKeyOverview` | — |
| `label: Option<String>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L192)

## ScoreKeyOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorekeyoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeyoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeyoverview)

**使う場面**　曲の調の情報が確定しているかを確認したい。

**得られるもの**　明示された状態を区別して、与えられている主音やモードを使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreKeyOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `state: ScoreKeyState` | — |
| `label: Option<String>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L186)

## ScoreKeyState

[EN](../../../../en/sdk/reference/rust/score.md#scorekeystate) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeystate) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeystate)

**使う場面**　曲の調の情報が確定しているかを確認したい。

**得られるもの**　明示された状態を区別して、与えられている主音やモードを使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub enum ScoreKeyState
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `Tonal { step: char, alter: i8, mode: String }` | — |
| `Atonal` | — |
| `Unspecified` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L179)

## ScoreMeterOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoremeteroverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoremeteroverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoremeteroverview)

**使う場面**　拍子変更に合わせて拍や小節のガイドを描きたい。

**得られるもの**　適用位置と拍子の分子・分母を知ることができる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreMeterOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `at_tick: u64` | — |
| `numerator: u8` | — |
| `denominator: u8` | — |
| `beat_groups: Option<Vec<u8>>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L220)

## ScoreNoteOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorenoteoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorenoteoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorenoteoverview)

**使う場面**　ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。

**得られるもの**　ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreNoteOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: String` | — |
| `relative_start_tick: i64` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `target: ScoreNoteTarget` | — |
| `velocity: Option<u8>` | — |
| `enabled: bool` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L261)

## ScoreNoteTarget

[EN](../../../../en/sdk/reference/rust/score.md#scorenotetarget) · [ES](../../../../es/sdk/reference/rust/score.md#scorenotetarget) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorenotetarget)

**使う場面**　ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。

**得られるもの**　ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub enum ScoreNoteTarget
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `Pitch(u8)` | — |
| `SoundSlot(String)` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L255)

## ScoreOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoreoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoreoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreoverview)

**使う場面**　Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。

**得られるもの**　曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `version: String` | — |
| `title: String` | — |
| `primary_melody_track_id: Option<String>` | — |
| `melody_track_ids: Option<Vec<String>>` | — |
| `primary_lyric_document_id: Option<String>` | — |
| `special_tracks: Vec<ScoreSpecialTrackOverview>` | — |
| `ppq: u32` | — |
| `tempos: Vec<ScoreTempoOverview>` | — |
| `meters: Vec<ScoreMeterOverview>` | — |
| `sections: Vec<ScoreSectionOverview>` | — |
| `initial_key: Option<ScoreKeyOverview>` | — |
| `key_changes: Vec<ScoreKeyChangeOverview>` | — |
| `duration_ticks: Option<u64>` | — |
| `bar_origin_tick: Option<u64>` | — |
| `tracks: Vec<ScoreTrackOverview>` | — |

**この型を使う操作** [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_score_overview](score.md#inspect_score_overview)

[宣言](../../../../../../sdk/rust/src/score.rs#L160) · [操作の契約](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor)

## ScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/rust/score.md#scoreperformanceplanroute) · [ES](../../../../es/sdk/reference/rust/score.md#scoreperformanceplanroute) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreperformanceplanroute)

**使う場面**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

注文されたFinite Score プランのタイムルート、セッションアンカーなし。

~~~rust
pub struct ScorePerformancePlanRoute
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `plan_id: String` | — |
| `default_realization: String` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |
| `visit_parts: Vec<Vec<ScoreVisitPart>>` | — |

**この型を使う操作** [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[宣言](../../../../../../sdk/rust/src/score.rs#L8)

## ScoreSectionOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoresectionoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoresectionoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoresectionoverview)

**使う場面**　イントロやサビなどの区間をタイムラインに表示したい。

**得られるもの**　セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreSectionOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `role: Option<String>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L228)

## ScoreSpecialTrackOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorespecialtrackoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorespecialtrackoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorespecialtrackoverview)

**使う場面**　歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。

**得られるもの**　専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreSpecialTrackOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `target: ScoreSpecialTrackTarget` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L200)

## ScoreSpecialTrackTarget

[EN](../../../../en/sdk/reference/rust/score.md#scorespecialtracktarget) · [ES](../../../../es/sdk/reference/rust/score.md#scorespecialtracktarget) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorespecialtracktarget)

**使う場面**　歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。

**得られるもの**　専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub enum ScoreSpecialTrackTarget
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `Lyrics { document_id: String, voice_ids: Option<Vec<String>> }` | — |
| `Vocal { voice_id: String, track_id: String, document_id: String }` | — |
| `Chorus { member_track_ids: Vec<String> }` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L207)

## ScoreTempoOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoretempooverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoretempooverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoretempooverview)

**使う場面**　テンポトラックに速度の切替点を置きたい。

**得られるもの**　変更が始まるtickと、その位置からのBPMを読める。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreTempoOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `at_tick: u64` | — |
| `bpm: f64` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L214)

## ScoreTrackOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoretrackoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoretrackoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoretrackoverview)

**使う場面**　トラック一覧から特定パートのクリップをたどりたい。

**得られるもの**　トラックのID・名前と所属クリップをまとめて参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~rust
pub struct ScoreTrackOverview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `clips: Vec<ScoreClipOverview>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L237)

## ScoreVisitPart

[EN](../../../../en/sdk/reference/rust/score.md#scorevisitpart) · [ES](../../../../es/sdk/reference/rust/score.md#scorevisitpart) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorevisitpart)

**使う場面**　繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。

**得られるもの**　そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

著名なトラック実現と1つの最終訪問のための選択的な役割。

~~~rust
pub struct ScoreVisitPart
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `track_id: String` | — |
| `realization: String` | — |
| `role: Option<String>` | — |
| `replaces_direction_ids: Option<Vec<String>>` | — |

[宣言](../../../../../../sdk/rust/src/score.rs#L18)

## SuppliedCoreResource

[EN](../../../../en/sdk/reference/rust/score.md#suppliedcoreresource) · [ES](../../../../es/sdk/reference/rust/score.md#suppliedcoreresource) · [ZH](../../../../zh/sdk/reference/rust/score.md#suppliedcoreresource)

**使う場面**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

単体スコアの素材として選択された録音やファイルの識別情報です。

~~~rust
pub struct SuppliedCoreResource
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `resource_id: String` | — |
| `kind: String` | — |
| `uri: String` | — |
| `declared_sha256: Option<[u8; 32]>` | — |
| `score_sha256: [u8; 32]` | — |
| `score_byte_length: u64` | — |
| `resource_sha256: [u8; 32]` | — |
| `resource_byte_length: u64` | — |

**この型を使う操作** [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[宣言](../../../../../../sdk/rust/src/score_resource.rs#L8)
