# Rust · preview · Read scores, notes, timing and history

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/rust/score.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/rust/score.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/rust/score.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/rust/score.md)

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [elapsed_sample_frames](#elapsed_sample_frames) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [elapsed_score_seconds](#elapsed_score_seconds) | 選択した小節が再生時間にして何秒か、タイムラインに表示したい | 譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。 |
| [inspect_score_overview](#inspect_score_overview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |
| [SampleFrameFraction](#sampleframefraction) | 譜面の区間を音声バッファーの長さに換算したい | 指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。 |
| [ScoreClipOverview](#scoreclipoverview) | アレンジ画面にクリップを配置し、中のノートを一覧にしたい | クリップの識別子、開始位置、長さと格納ノートを参照できる。 |
| [ScoreKeyChangeOverview](#scorekeychangeoverview) | 途中の転調をタイムラインに表示したい | 変更位置とそこで有効になる調を追える。 |
| [ScoreKeyOverview](#scorekeyoverview) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreKeyState](#scorekeystate) | 曲の調の情報が確定しているかを確認したい | 明示された状態を区別して、与えられている主音やモードを使える。 |
| [ScoreMeterOverview](#scoremeteroverview) | 拍子変更に合わせて拍や小節のガイドを描きたい | 適用位置と拍子の分子・分母を知ることができる。 |
| [ScoreNoteOverview](#scorenoteoverview) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreNoteTarget](#scorenotetarget) | ピアノロールと打楽器レーンに保存済みのノートを描き分けたい | ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。 |
| [ScoreOverview](#scoreoverview) | Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい | 曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。 |
| [ScorePerformancePlanRoute](#scoreperformanceplanroute) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [ScoreSectionOverview](#scoresectionoverview) | イントロやサビなどの区間をタイムラインに表示したい | セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。 |
| [ScoreSpecialTrackOverview](#scorespecialtrackoverview) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreSpecialTrackTarget](#scorespecialtracktarget) | 歌詞・声部などへの専用トラックを通常の音符トラックと区別したい | 専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。 |
| [ScoreTempoOverview](#scoretempooverview) | テンポトラックに速度の切替点を置きたい | 変更が始まるtickと、その位置からのBPMを読める。 |
| [ScoreTrackOverview](#scoretrackoverview) | トラック一覧から特定パートのクリップをたどりたい | トラックのID・名前と所属クリップをまとめて参照できる。 |
| [ScoreVisitPart](#scorevisitpart) | 繰り返しの2回目だけ違う演奏指示を使うパートを確認したい | そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。 |
| [SuppliedCoreResource](#suppliedcoreresource) | 単体スコアに記録した素材IDと受け取ったファイルを照合したい | 指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。 |

## elapsed_sample_frames

**使う場面 / When to use**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの / Outcome**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![Two beats in frames at 44.1 kHz](../../../docs/images/workflows/selection-time.svg)

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

Measure a half-open source tick selection at a given sample rate using the original decimal BPM tokens. Returns a reduced fraction of sample frames. The host chooses how to round it.

~~~rust
pub fn elapsed_sample_frames( score: &ByteSequence, start_tick: u64, end_tick: u64, sample_rate_hz: u32, ) -> Result<SampleFrameFraction, ByteError>
~~~

**戻り値 / Returns** `Result<SampleFrameFraction, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score_frames.rs#L68) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [実際の呼び出し / Example](../../../sdk/rust/examples/selection_time.rs#L26)

## elapsed_score_seconds

**使う場面 / When to use**　選択した小節が再生時間にして何秒か、タイムラインに表示したい。

**得られるもの / Outcome**　譜面のPPQと区間内のテンポ変更を使い、開始tickから終了tickの手前までに経過する秒数を返す。480 PPQで前半1拍が120 BPM、後半1拍が60 BPMなら、2拍の長さは1.5秒。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ480 tickの2区間をテンポ変更前後の秒数と比較](../music/tempo.svg)

120 BPMの1拍は0.5秒、60 BPMの1拍は1秒。選択範囲全体の再生時間は1.5秒です。 Two equal-length score beats take 0.5 and 1 second respectively.

Elapsed seconds for a display selection over the half-open source-tick range [start_tick, end_tick). Uses the authored tempo in effect at each tick. Performance-plan repeats are outside this clock.

~~~rust
pub fn elapsed_score_seconds(score: &ScoreOverview, start_tick: u64, end_tick: u64) -> Result<f64, ByteError>
~~~

**戻り値 / Returns** `Result<f64, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L280) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor) · [実際の呼び出し / Example](../../../sdk/rust/examples/selection_time.rs#L30)

## inspect_score_overview

**使う場面 / When to use**　Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。

**得られるもの / Outcome**　曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read a limited Score projection for display. The supplied original bytes are preserved.

~~~rust
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError>
~~~

**戻り値 / Returns** `Result<ScoreOverview, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L274) · [実際の呼び出し / Example](../../../sdk/rust/examples/selection_time.rs#L29)

## inspect_score_performance_plan_route

**使う場面 / When to use**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの / Outcome**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect one finite plan from exact standalone 5.4 or candidate 6.0 Score bytes. This checks timing, ordering and Track references without applying playback.

~~~rust
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError>
~~~

**戻り値 / Returns** `Result<ScorePerformancePlanRoute, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_supplied_core_resource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![同じ長さの2つのWAVを照合する](../../../docs/images/workshop/recording-identity.svg)

Daybreakの2つの録音はどちらも15秒。第4小節の演奏が異なり、スコアに記録されたハッシュと一致するのは元テイクです。

Check host-selected bytes against a Core 5.4.0 or 6.0.0 resource ID. Both snapshots retain their original bytes. The declared URI is returned verbatim. The caller chooses whether and how to obtain a file. No media decoding is performed.

~~~rust
pub fn inspect_supplied_core_resource( score: &ByteSequence, resource_id: &str, supplied: &ByteSequence, ) -> Result<SuppliedCoreResource, ByteError>
~~~

**戻り値 / Returns** `Result<SuppliedCoreResource, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score_resource.rs#L23) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [実際の呼び出し / Example](../../../sdk/rust/examples/check_recording.rs#L34)

## SampleFrameFraction

**使う場面 / When to use**　譜面の区間を音声バッファーの長さに換算したい。

**得られるもの / Outcome**　指定サンプルレートでの経過フレーム数を既約分数で扱える。端数の丸め方をホストで決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Duration in sample frames before the host chooses an integer frame boundary.

~~~rust
pub struct SampleFrameFraction
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `numerator: u64` | — |
| `denominator: u64` | — |

**この型を使う操作 / Used by** [elapsed_sample_frames](score.md#elapsed_sample_frames)

[宣言 / Source](../../../sdk/rust/src/score_frames.rs#L7)

## ScoreClipOverview

**使う場面 / When to use**　アレンジ画面にクリップを配置し、中のノートを一覧にしたい。

**得られるもの / Outcome**　クリップの識別子、開始位置、長さと格納ノートを参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreClipOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: String` | — |
| `name: Option<String>` | — |
| `enabled: bool` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `note_count: usize` | — |
| `notes: Vec<ScoreNoteOverview>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L244)

## ScoreKeyChangeOverview

**使う場面 / When to use**　途中の転調をタイムラインに表示したい。

**得られるもの / Outcome**　変更位置とそこで有効になる調を追える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreKeyChangeOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: String` | — |
| `at_tick: u64` | — |
| `key: ScoreKeyOverview` | — |
| `label: Option<String>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L192)

## ScoreKeyOverview

**使う場面 / When to use**　曲の調の情報が確定しているかを確認したい。

**得られるもの / Outcome**　明示された状態を区別して、与えられている主音やモードを使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreKeyOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `state: ScoreKeyState` | — |
| `label: Option<String>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L186)

## ScoreKeyState

**使う場面 / When to use**　曲の調の情報が確定しているかを確認したい。

**得られるもの / Outcome**　明示された状態を区別して、与えられている主音やモードを使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub enum ScoreKeyState
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `Tonal { step: char, alter: i8, mode: String }` | — |
| `Atonal` | — |
| `Unspecified` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L179)

## ScoreMeterOverview

**使う場面 / When to use**　拍子変更に合わせて拍や小節のガイドを描きたい。

**得られるもの / Outcome**　適用位置と拍子の分子・分母を知ることができる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreMeterOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `at_tick: u64` | — |
| `numerator: u8` | — |
| `denominator: u8` | — |
| `beat_groups: Option<Vec<u8>>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L220)

## ScoreNoteOverview

**使う場面 / When to use**　ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。

**得られるもの / Outcome**　ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreNoteOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: String` | — |
| `relative_start_tick: i64` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `target: ScoreNoteTarget` | — |
| `velocity: Option<u8>` | — |
| `enabled: bool` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L261)

## ScoreNoteTarget

**使う場面 / When to use**　ピアノロールと打楽器レーンに保存済みのノートを描き分けたい。

**得られるもの / Outcome**　ノートの位置・長さと発音先を読める。音高付きの音と、サウンドスロットを指定した音を区別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub enum ScoreNoteTarget
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `Pitch(u8)` | — |
| `SoundSlot(String)` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L255)

## ScoreOverview

**使う場面 / When to use**　Rustで譜面を開き、曲の構成と各トラックのノートを一覧にしたい。

**得られるもの / Outcome**　曲名・PPQ、テンポ、拍子、区間、トラックやクリップの概要から表示を組み立てられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_score_overview](score.md#inspect_score_overview)

[宣言 / Source](../../../sdk/rust/src/score.rs#L160) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor)

## ScorePerformancePlanRoute

**使う場面 / When to use**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの / Outcome**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

The timed route of an orderedFinite Score plan, without a session anchor.

~~~rust
pub struct ScorePerformancePlanRoute
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `plan_id: String` | — |
| `default_realization: String` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |
| `visit_parts: Vec<Vec<ScoreVisitPart>>` | — |

**この型を使う操作 / Used by** [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[宣言 / Source](../../../sdk/rust/src/score.rs#L8)

## ScoreSectionOverview

**使う場面 / When to use**　イントロやサビなどの区間をタイムラインに表示したい。

**得られるもの / Outcome**　セクションのID・名前・開始位置・長さで、見出しとその範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreSectionOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `role: Option<String>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L228)

## ScoreSpecialTrackOverview

**使う場面 / When to use**　歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。

**得られるもの / Outcome**　専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreSpecialTrackOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `target: ScoreSpecialTrackTarget` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L200)

## ScoreSpecialTrackTarget

**使う場面 / When to use**　歌詞・声部などへの専用トラックを通常の音符トラックと区別したい。

**得られるもの / Outcome**　専用トラックの種類と、対応する文書・声部・トラックの参照先を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub enum ScoreSpecialTrackTarget
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `Lyrics { document_id: String, voice_ids: Option<Vec<String>> }` | — |
| `Vocal { voice_id: String, track_id: String, document_id: String }` | — |
| `Chorus { member_track_ids: Vec<String> }` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L207)

## ScoreTempoOverview

**使う場面 / When to use**　テンポトラックに速度の切替点を置きたい。

**得られるもの / Outcome**　変更が始まるtickと、その位置からのBPMを読める。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreTempoOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `at_tick: u64` | — |
| `bpm: f64` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L214)

## ScoreTrackOverview

**使う場面 / When to use**　トラック一覧から特定パートのクリップをたどりたい。

**得られるもの / Outcome**　トラックのID・名前と所属クリップをまとめて参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~rust
pub struct ScoreTrackOverview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `clips: Vec<ScoreClipOverview>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L237)

## ScoreVisitPart

**使う場面 / When to use**　繰り返しの2回目だけ違う演奏指示を使うパートを確認したい。

**得られるもの / Outcome**　そのVisitで対象となるトラックと演奏方法、指定された役割や置き換える指示が分かる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

An authored Track realization and optional role for one finite Visit.

~~~rust
pub struct ScoreVisitPart
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `track_id: String` | — |
| `realization: String` | — |
| `role: Option<String>` | — |
| `replaces_direction_ids: Option<Vec<String>>` | — |

[宣言 / Source](../../../sdk/rust/src/score.rs#L18)

## SuppliedCoreResource

**使う場面 / When to use**　単体スコアに記録した素材IDと受け取ったファイルを照合したい。

**得られるもの / Outcome**　指定した素材のURIと実バイトのハッシュを取得できる。保存済みのハッシュと異なるファイルは診断で識別できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Identity of a recording or other file explicitly supplied for one standalone score.

~~~rust
pub struct SuppliedCoreResource
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `resource_id: String` | — |
| `kind: String` | — |
| `uri: String` | — |
| `declared_sha256: Option<[u8; 32]>` | — |
| `score_sha256: [u8; 32]` | — |
| `score_byte_length: u64` | — |
| `resource_sha256: [u8; 32]` | — |
| `resource_byte_length: u64` | — |

**この型を使う操作 / Used by** [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[宣言 / Source](../../../sdk/rust/src/score_resource.rs#L8)
