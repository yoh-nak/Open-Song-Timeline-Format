# Rust · preview · Read scores, notes, timing and history

[![English](../../../../../images/nav/lang-en.svg)](score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/score.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/rust/score.md)



Read scores, notes, timing and history

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [elapsed_sample_frames](#elapsed_sample_frames) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [elapsed_score_seconds](#elapsed_score_seconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [inspect_score_overview](#inspect_score_overview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [SampleFrameFraction](#sampleframefraction) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [ScoreClipOverview](#scoreclipoverview) | Place a clip in an arrangement view and list its notes. | Read the clip ID, start, length and contained notes. |
| [ScoreKeyChangeOverview](#scorekeychangeoverview) | Show mid-song key changes on a timeline. | Follow each change position and the key effective there. |
| [ScoreKeyOverview](#scorekeyoverview) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [ScoreKeyState](#scorekeystate) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [ScoreMeterOverview](#scoremeteroverview) | Draw beat and bar guides across meter changes. | Read the effective position and the time signature's numerator and denominator. |
| [ScoreNoteOverview](#scorenoteoverview) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [ScoreNoteTarget](#scorenotetarget) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [ScoreOverview](#scoreoverview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [ScorePerformancePlanRoute](#scoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [ScoreSectionOverview](#scoresectionoverview) | Display song sections such as an intro or chorus on the timeline. | Use the section ID, name, start and length to position its label and range. |
| [ScoreSpecialTrackOverview](#scorespecialtrackoverview) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [ScoreSpecialTrackTarget](#scorespecialtracktarget) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [ScoreTempoOverview](#scoretempooverview) | Place tempo changes on a tempo track. | Read the starting tick and BPM effective from that position. |
| [ScoreTrackOverview](#scoretrackoverview) | Find the clips belonging to one part in the track list. | Read the track ID, name and associated clips together. |
| [ScoreVisitPart](#scorevisitpart) | Inspect a part that changes playing instructions on the second pass. | Read the target track, playing method, declared role and overridden directions for that Visit. |
| [SuppliedCoreResource](#suppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |

## elapsed_sample_frames

[JA](../../../../ja/sdk/reference/rust/score.md#elapsed_sample_frames) · [ES](../../../../es/sdk/reference/rust/score.md#elapsed_sample_frames) · [ZH](../../../../zh/sdk/reference/rust/score.md#elapsed_sample_frames)

**When to use**　Convert a score interval into an audio-buffer duration.

**What you get**　Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Two beats in frames at 44.1 kHz](../../../../../images/workflows/selection-time.svg)

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

Measure a half-open source tick selection at a given sample rate using the original decimal BPM tokens. Returns a reduced fraction of sample frames. The host chooses how to round it.

~~~rust
pub fn elapsed_sample_frames( score: &ByteSequence, start_tick: u64, end_tick: u64, sample_rate_hz: u32, ) -> Result<SampleFrameFraction, ByteError>
~~~

**Returns** `Result<SampleFrameFraction, ByteError>`

[Declaration](../../../../../../sdk/rust/src/score_frames.rs#L68) · [Operation contract](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [Usage example](../../../../../../sdk/rust/examples/selection_time.rs#L26)

## elapsed_score_seconds

[JA](../../../../ja/sdk/reference/rust/score.md#elapsed_score_seconds) · [ES](../../../../es/sdk/reference/rust/score.md#elapsed_score_seconds) · [ZH](../../../../zh/sdk/reference/rust/score.md#elapsed_score_seconds)

**When to use**　Show a selected passage’s playing time.

**What you get**　Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![2 intervals of the same 480 tick tempo compared to the number of seconds before change](../../../../../../sdk/reference/music/tempo.svg)

One beat lasts 0.5 seconds at 120 BPM and 1 second at 60 BPM. The two beats fill the selection and take 1.5 seconds to play.

Elapsed seconds for a display selection over the half-open source-tick range [start_tick, end_tick). Uses the authored tempo in effect at each tick. Performance-plan repeats are outside this clock.

~~~rust
pub fn elapsed_score_seconds(score: &ScoreOverview, start_tick: u64, end_tick: u64) -> Result<f64, ByteError>
~~~

**Returns** `Result<f64, ByteError>`

[Declaration](../../../../../../sdk/rust/src/score.rs#L280) · [Operation contract](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor) · [Usage example](../../../../../../sdk/rust/examples/selection_time.rs#L30)

## inspect_score_overview

[JA](../../../../ja/sdk/reference/rust/score.md#inspect_score_overview) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_score_overview) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_score_overview)

**When to use**　List a song's structure and track notes in Rust.

**What you get**　Build a view from the title, PPQ, tempo, meter, sections, tracks and clips.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read a limited Score projection for display. The supplied original bytes are preserved.

~~~rust
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError>
~~~

**Returns** `Result<ScoreOverview, ByteError>`

[Declaration](../../../../../../sdk/rust/src/score.rs#L274) · [Usage example](../../../../../../sdk/rust/examples/selection_time.rs#L29)

## inspect_score_performance_plan_route

[JA](../../../../ja/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_score_performance_plan_route)

**When to use**　Find the order of bars when a song repeats or jumps.

**What you get**　Map score positions to playback order using the Visits and intervals in the saved finite plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect one finite plan from exact standalone 5.4 or candidate 6.0 Score bytes. This checks timing, ordering and Track references without applying playback.

~~~rust
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError>
~~~

**Returns** `Result<ScorePerformancePlanRoute, ByteError>`

[Declaration](../../../../../../sdk/rust/src/score.rs#L27) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_supplied_core_resource

[JA](../../../../ja/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_supplied_core_resource)

**When to use**　Check a received file against a standalone score resource by ID.

**What you get**　Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Compare two WAV files of the same length](../../../../../images/workshop/recording-identity.svg)

Both Daybreak takes run for 15 seconds. The fourth bar differs, and only the original matches the saved digest.

Check host-selected bytes against a Core 5.4.0 or 6.0.0 resource ID. Both snapshots retain their original bytes. The declared URI is returned verbatim. The caller chooses whether and how to obtain a file. No media decoding is performed.

~~~rust
pub fn inspect_supplied_core_resource( score: &ByteSequence, resource_id: &str, supplied: &ByteSequence, ) -> Result<SuppliedCoreResource, ByteError>
~~~

**Returns** `Result<SuppliedCoreResource, ByteError>`

[Declaration](../../../../../../sdk/rust/src/score_resource.rs#L23) · [Operation contract](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Usage example](../../../../../../sdk/rust/examples/check_recording.rs#L34)

## SampleFrameFraction

[JA](../../../../ja/sdk/reference/rust/score.md#sampleframefraction) · [ES](../../../../es/sdk/reference/rust/score.md#sampleframefraction) · [ZH](../../../../zh/sdk/reference/rust/score.md#sampleframefraction)

**When to use**　Convert a score interval into an audio-buffer duration.

**What you get**　Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Duration in sample frames before the host chooses an integer frame boundary.

~~~rust
pub struct SampleFrameFraction
~~~

**Public members**

| Declaration | Description |
|---|---|
| `numerator: u64` | — |
| `denominator: u64` | — |

**Used by** [elapsed_sample_frames](score.md#elapsed_sample_frames)

[Declaration](../../../../../../sdk/rust/src/score_frames.rs#L7)

## ScoreClipOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scoreclipoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoreclipoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreclipoverview)

**When to use**　Place a clip in an arrangement view and list its notes.

**What you get**　Read the clip ID, start, length and contained notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreClipOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: String` | — |
| `name: Option<String>` | — |
| `enabled: bool` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `note_count: usize` | — |
| `notes: Vec<ScoreNoteOverview>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L244)

## ScoreKeyChangeOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scorekeychangeoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeychangeoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeychangeoverview)

**When to use**　Show mid-song key changes on a timeline.

**What you get**　Follow each change position and the key effective there.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreKeyChangeOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: String` | — |
| `at_tick: u64` | — |
| `key: ScoreKeyOverview` | — |
| `label: Option<String>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L192)

## ScoreKeyOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scorekeyoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeyoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeyoverview)

**When to use**　Check how firmly a song's key is specified.

**What you get**　Distinguish the declared states and use any supplied tonic and mode.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreKeyOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `state: ScoreKeyState` | — |
| `label: Option<String>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L186)

## ScoreKeyState

[JA](../../../../ja/sdk/reference/rust/score.md#scorekeystate) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeystate) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeystate)

**When to use**　Check how firmly a song's key is specified.

**What you get**　Distinguish the declared states and use any supplied tonic and mode.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub enum ScoreKeyState
~~~

**Public members**

| Declaration | Description |
|---|---|
| `Tonal { step: char, alter: i8, mode: String }` | — |
| `Atonal` | — |
| `Unspecified` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L179)

## ScoreMeterOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scoremeteroverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoremeteroverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoremeteroverview)

**When to use**　Draw beat and bar guides across meter changes.

**What you get**　Read the effective position and the time signature's numerator and denominator.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreMeterOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `at_tick: u64` | — |
| `numerator: u8` | — |
| `denominator: u8` | — |
| `beat_groups: Option<Vec<u8>>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L220)

## ScoreNoteOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scorenoteoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorenoteoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorenoteoverview)

**When to use**　Draw pitched notes and drum hits on different lanes.

**What you get**　Read each note's position, duration and destination as a pitch or sound slot.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreNoteOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: String` | — |
| `relative_start_tick: i64` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `target: ScoreNoteTarget` | — |
| `velocity: Option<u8>` | — |
| `enabled: bool` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L261)

## ScoreNoteTarget

[JA](../../../../ja/sdk/reference/rust/score.md#scorenotetarget) · [ES](../../../../es/sdk/reference/rust/score.md#scorenotetarget) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorenotetarget)

**When to use**　Draw pitched notes and drum hits on different lanes.

**What you get**　Read each note's position, duration and destination as a pitch or sound slot.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub enum ScoreNoteTarget
~~~

**Public members**

| Declaration | Description |
|---|---|
| `Pitch(u8)` | — |
| `SoundSlot(String)` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L255)

## ScoreOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scoreoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoreoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreoverview)

**When to use**　List a song's structure and track notes in Rust.

**What you get**　Build a view from the title, PPQ, tempo, meter, sections, tracks and clips.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreOverview
~~~

**Public members**

| Declaration | Description |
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

**Used by** [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_score_overview](score.md#inspect_score_overview)

[Declaration](../../../../../../sdk/rust/src/score.rs#L160) · [Operation contract](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor)

## ScorePerformancePlanRoute

[JA](../../../../ja/sdk/reference/rust/score.md#scoreperformanceplanroute) · [ES](../../../../es/sdk/reference/rust/score.md#scoreperformanceplanroute) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreperformanceplanroute)

**When to use**　Find the order of bars when a song repeats or jumps.

**What you get**　Map score positions to playback order using the Visits and intervals in the saved finite plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

The timed route of an orderedFinite Score plan, without a session anchor.

~~~rust
pub struct ScorePerformancePlanRoute
~~~

**Public members**

| Declaration | Description |
|---|---|
| `plan_id: String` | — |
| `default_realization: String` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |
| `visit_parts: Vec<Vec<ScoreVisitPart>>` | — |

**Used by** [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[Declaration](../../../../../../sdk/rust/src/score.rs#L8)

## ScoreSectionOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scoresectionoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoresectionoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoresectionoverview)

**When to use**　Display song sections such as an intro or chorus on the timeline.

**What you get**　Use the section ID, name, start and length to position its label and range.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreSectionOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `role: Option<String>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L228)

## ScoreSpecialTrackOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scorespecialtrackoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorespecialtrackoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorespecialtrackoverview)

**When to use**　Distinguish lyrics and voice tracks from ordinary note tracks.

**What you get**　Identify the specialized track type and its referenced document, voice or track.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreSpecialTrackOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `target: ScoreSpecialTrackTarget` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L200)

## ScoreSpecialTrackTarget

[JA](../../../../ja/sdk/reference/rust/score.md#scorespecialtracktarget) · [ES](../../../../es/sdk/reference/rust/score.md#scorespecialtracktarget) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorespecialtracktarget)

**When to use**　Distinguish lyrics and voice tracks from ordinary note tracks.

**What you get**　Identify the specialized track type and its referenced document, voice or track.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub enum ScoreSpecialTrackTarget
~~~

**Public members**

| Declaration | Description |
|---|---|
| `Lyrics { document_id: String, voice_ids: Option<Vec<String>> }` | — |
| `Vocal { voice_id: String, track_id: String, document_id: String }` | — |
| `Chorus { member_track_ids: Vec<String> }` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L207)

## ScoreTempoOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scoretempooverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoretempooverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoretempooverview)

**When to use**　Place tempo changes on a tempo track.

**What you get**　Read the starting tick and BPM effective from that position.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreTempoOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `at_tick: u64` | — |
| `bpm: f64` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L214)

## ScoreTrackOverview

[JA](../../../../ja/sdk/reference/rust/score.md#scoretrackoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoretrackoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoretrackoverview)

**When to use**　Find the clips belonging to one part in the track list.

**What you get**　Read the track ID, name and associated clips together.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~rust
pub struct ScoreTrackOverview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `clips: Vec<ScoreClipOverview>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L237)

## ScoreVisitPart

[JA](../../../../ja/sdk/reference/rust/score.md#scorevisitpart) · [ES](../../../../es/sdk/reference/rust/score.md#scorevisitpart) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorevisitpart)

**When to use**　Inspect a part that changes playing instructions on the second pass.

**What you get**　Read the target track, playing method, declared role and overridden directions for that Visit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

An authored Track realization and optional role for one finite Visit.

~~~rust
pub struct ScoreVisitPart
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: String` | — |
| `realization: String` | — |
| `role: Option<String>` | — |
| `replaces_direction_ids: Option<Vec<String>>` | — |

[Declaration](../../../../../../sdk/rust/src/score.rs#L18)

## SuppliedCoreResource

[JA](../../../../ja/sdk/reference/rust/score.md#suppliedcoreresource) · [ES](../../../../es/sdk/reference/rust/score.md#suppliedcoreresource) · [ZH](../../../../zh/sdk/reference/rust/score.md#suppliedcoreresource)

**When to use**　Check a received file against a standalone score resource by ID.

**What you get**　Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Identity of a recording or other file explicitly supplied for one standalone score.

~~~rust
pub struct SuppliedCoreResource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `resource_id: String` | — |
| `kind: String` | — |
| `uri: String` | — |
| `declared_sha256: Option<[u8; 32]>` | — |
| `score_sha256: [u8; 32]` | — |
| `score_byte_length: u64` | — |
| `resource_sha256: [u8; 32]` | — |
| `resource_byte_length: u64` | — |

**Used by** [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[Declaration](../../../../../../sdk/rust/src/score_resource.rs#L8)
