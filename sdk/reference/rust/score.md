# Rust · preview · Read scores, notes, timing and history

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

## inspect_score_overview

![inspect_score_overview · function](../figures/rust/api-inspect_score_overview.svg)

Read a limited Score projection for display. The supplied original bytes are preserved.

**用途**　score overview — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError>
~~~

**戻り値 / Returns** `Result<ScoreOverview, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L274)

## inspect_score_performance_plan_route

![inspect_score_performance_plan_route · function](../figures/rust/api-inspect_score_performance_plan_route.svg)

Inspect one finite plan from exact standalone 5.4 or candidate 6.0 Score bytes. This checks timing, ordering and Track references without applying playback.

**用途**　score performance plan route — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError>
~~~

**戻り値 / Returns** `Result<ScorePerformancePlanRoute, ByteError>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## ScoreClipOverview

![ScoreClipOverview · struct](../figures/rust/api-ScoreClipOverview.svg)

~~~rust
pub struct ScoreClipOverview
~~~

**公開メンバー / Members**

- `id: String`
- `name: Option<String>`
- `enabled: bool`
- `start_tick: u64`
- `duration_ticks: u64`
- `note_count: usize`
- `notes: Vec<ScoreNoteOverview>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L244)

## ScoreKeyChangeOverview

![ScoreKeyChangeOverview · struct](../figures/rust/api-ScoreKeyChangeOverview.svg)

~~~rust
pub struct ScoreKeyChangeOverview
~~~

**公開メンバー / Members**

- `id: String`
- `at_tick: u64`
- `key: ScoreKeyOverview`
- `label: Option<String>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L192)

## ScoreKeyOverview

![ScoreKeyOverview · struct](../figures/rust/api-ScoreKeyOverview.svg)

~~~rust
pub struct ScoreKeyOverview
~~~

**公開メンバー / Members**

- `state: ScoreKeyState`
- `label: Option<String>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L186)

## ScoreKeyState

![ScoreKeyState · enum](../figures/rust/api-ScoreKeyState.svg)

~~~rust
pub enum ScoreKeyState
~~~

**公開メンバー / Members**

- `Tonal { step: char, alter: i8, mode: String }`
- `Atonal`
- `Unspecified`

[宣言 / Source](../../../sdk/rust/src/score.rs#L179)

## ScoreMeterOverview

![ScoreMeterOverview · struct](../figures/rust/api-ScoreMeterOverview.svg)

~~~rust
pub struct ScoreMeterOverview
~~~

**公開メンバー / Members**

- `at_tick: u64`
- `numerator: u8`
- `denominator: u8`
- `beat_groups: Option<Vec<u8>>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L220)

## ScoreNoteOverview

![ScoreNoteOverview · struct](../figures/rust/api-ScoreNoteOverview.svg)

~~~rust
pub struct ScoreNoteOverview
~~~

**公開メンバー / Members**

- `id: String`
- `relative_start_tick: i64`
- `start_tick: u64`
- `duration_ticks: u64`
- `target: ScoreNoteTarget`
- `velocity: Option<u8>`
- `enabled: bool`

[宣言 / Source](../../../sdk/rust/src/score.rs#L261)

## ScoreNoteTarget

![ScoreNoteTarget · enum](../figures/rust/api-ScoreNoteTarget.svg)

~~~rust
pub enum ScoreNoteTarget
~~~

**公開メンバー / Members**

- `Pitch(u8)`
- `SoundSlot(String)`

[宣言 / Source](../../../sdk/rust/src/score.rs#L255)

## ScoreOverview

![ScoreOverview · struct](../figures/rust/api-ScoreOverview.svg)

~~~rust
pub struct ScoreOverview
~~~

**公開メンバー / Members**

- `version: String`
- `title: String`
- `primary_melody_track_id: Option<String>`
- `melody_track_ids: Option<Vec<String>>`
- `primary_lyric_document_id: Option<String>`
- `special_tracks: Vec<ScoreSpecialTrackOverview>`
- `ppq: u32`
- `tempos: Vec<ScoreTempoOverview>`
- `meters: Vec<ScoreMeterOverview>`
- `sections: Vec<ScoreSectionOverview>`
- `initial_key: Option<ScoreKeyOverview>`
- `key_changes: Vec<ScoreKeyChangeOverview>`
- `duration_ticks: Option<u64>`
- `bar_origin_tick: Option<u64>`
- `tracks: Vec<ScoreTrackOverview>`

**この型を使う操作 / Used by** [inspect_score_overview](score.md#inspect_score_overview)

[宣言 / Source](../../../sdk/rust/src/score.rs#L160)

## ScorePerformancePlanRoute

![ScorePerformancePlanRoute · struct](../figures/rust/api-ScorePerformancePlanRoute.svg)

The timed route of an orderedFinite Score plan, without a session anchor.

~~~rust
pub struct ScorePerformancePlanRoute
~~~

**公開メンバー / Members**

- `plan_id: String`
- `default_realization: String`
- `visits: Vec<OstfpPreparedVisit>`
- `visit_segments: Vec<Vec<OstfpPreparedSegment>>`
- `visit_parts: Vec<Vec<ScoreVisitPart>>`

**この型を使う操作 / Used by** [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[宣言 / Source](../../../sdk/rust/src/score.rs#L8)

## ScoreSectionOverview

![ScoreSectionOverview · struct](../figures/rust/api-ScoreSectionOverview.svg)

~~~rust
pub struct ScoreSectionOverview
~~~

**公開メンバー / Members**

- `id: String`
- `name: String`
- `start_tick: u64`
- `duration_ticks: u64`
- `role: Option<String>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L228)

## ScoreSpecialTrackOverview

![ScoreSpecialTrackOverview · struct](../figures/rust/api-ScoreSpecialTrackOverview.svg)

~~~rust
pub struct ScoreSpecialTrackOverview
~~~

**公開メンバー / Members**

- `id: String`
- `name: String`
- `target: ScoreSpecialTrackTarget`

[宣言 / Source](../../../sdk/rust/src/score.rs#L200)

## ScoreSpecialTrackTarget

![ScoreSpecialTrackTarget · enum](../figures/rust/api-ScoreSpecialTrackTarget.svg)

~~~rust
pub enum ScoreSpecialTrackTarget
~~~

**公開メンバー / Members**

- `Lyrics { document_id: String, voice_ids: Option<Vec<String>> }`
- `Vocal { voice_id: String, track_id: String, document_id: String }`
- `Chorus { member_track_ids: Vec<String> }`

[宣言 / Source](../../../sdk/rust/src/score.rs#L207)

## ScoreTempoOverview

![ScoreTempoOverview · struct](../figures/rust/api-ScoreTempoOverview.svg)

~~~rust
pub struct ScoreTempoOverview
~~~

**公開メンバー / Members**

- `at_tick: u64`
- `bpm: f64`

[宣言 / Source](../../../sdk/rust/src/score.rs#L214)

## ScoreTrackOverview

![ScoreTrackOverview · struct](../figures/rust/api-ScoreTrackOverview.svg)

~~~rust
pub struct ScoreTrackOverview
~~~

**公開メンバー / Members**

- `id: String`
- `name: String`
- `clips: Vec<ScoreClipOverview>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L237)

## ScoreVisitPart

![ScoreVisitPart · struct](../figures/rust/api-ScoreVisitPart.svg)

An authored Track realization and optional role for one finite Visit.

~~~rust
pub struct ScoreVisitPart
~~~

**公開メンバー / Members**

- `track_id: String`
- `realization: String`
- `role: Option<String>`
- `replaces_direction_ids: Option<Vec<String>>`

[宣言 / Source](../../../sdk/rust/src/score.rs#L18)
