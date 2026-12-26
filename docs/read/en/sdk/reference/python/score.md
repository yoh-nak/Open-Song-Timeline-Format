# Python · Read scores, notes, timing and history

[![English](../../../../../images/nav/lang-en.svg)](score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/score.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/score.md)



Read scores, notes, timing and history

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [add_core_subtitle](#add_core_subtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [CoreInspection](#coreinspection) | Display a score's basic information while retaining its original bytes. | Read a supported Core score's title, version, PPQ and unmodified byte sequence. |
| [CoreInterchangeInspection](#coreinterchangeinspection) | Inspect external source material and its targets in a score. | Check original references, digests and targets to identify required resources and deferred targets. |
| [CoreLyricWindow](#corelyricwindow) | Send a selected vocal passage to another editor with its lyrics. | Read the notes, including those with no lyrics, the alignment groups and a lookup from unit ID to text. |
| [CoreMeterPoint](#coremeterpoint) | I want to show a group of beats and beats | Get the original Tick, spur and saved spur group. |
| [CoreMigrationSource](#coremigrationsource) | Find blockers before migrating an older score. | Inspect the original, its version, declared assets and migration blockers. |
| [CoreNotePlacement](#corenoteplacement) | Specify a pitch and song-wide start and end positions | Pass a MIDI pitch, an integer Source Tick range and a Note ID. |
| [CoreResourceStructureDiagnostic](#coreresourcestructurediagnostic) | Show where resource declarations in a standalone score are invalid. | Inspect the resource entries and locate structural issues using their diagnostics. |
| [CoreResourceStructureInspection](#coreresourcestructureinspection) | Show where resource declarations in a standalone score are invalid. | Inspect the resource entries and locate structural issues using their diagnostics. |
| [CoreSongReferenceInspection](#coresongreferenceinspection) | Check the melody track or lyrics document referenced by a song. | See whether the inspected Song references resolve. |
| [CoreSpecialTrackReferenceInspection](#corespecialtrackreferenceinspection) | Check a specialized track's references before opening it. | Determine whether its voice, document or other targets resolve. |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [CoreTakeGroupInspection](#coretakegroupinspection) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [CoreTempoMeterMap](#coretempometermap) | I want to list the tempo and spur point in the same time axis | Read PPQ, two independent maps and the start and length of each measure. |
| [CoreTempoPoint](#coretempopoint) | I want to get the BPM of the saved tempo point without error | You can get the default number of original Tick and quarter note BPM. |
| [CoreTitleEditPreview](#coretitleeditpreview) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [CoreVisitNote](#corevisitnote) | Distinguish repeated appearances of one written note. | Use Visit ID and playback position for each occurrence. Trace its source clip, note ID and original interval through the note. |
| [CoreVocalReferenceInspection](#corevocalreferenceinspection) | Check lyrics, voices and notes before handing data to a singing application. | See whether the inspected vocal references match their targets in the score. |
| [CoreWindowAlignment](#corewindowalignment) | Show where a singer sustains one syllable across several notes. | Read the original lists of note and lyric-unit IDs, including notes outside the window, and the voice ID when present. |
| [CoreWindowMidiEvent](#corewindowmidievent) | Inspect simultaneous messages by type, authored channel and target note. | Read the source tick, clip offset, raw fields for the message type and any authored channel, order and target note ID. |
| [CoreWindowNote](#corewindownote) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [CoreWindowPhoneme](#corewindowphoneme) | Pass a timed phoneme to another editor without guessing its pronunciation. | Inspect the symbol and alphabet alongside the unit ID, optional note ID, timing and authored tie order. |
| [DraftTimeMapEvaluation](#drafttimemapevaluation) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [evaluate_draft_core_time_map](#evaluate_draft_core_time_map) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [evaluate_draft_ostfp_time_map](#evaluate_draft_ostfp_time_map) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [export_notation_multi_measure_rests](#export_notation_multi_measure_rests) | Check rest grouping before export | Return a migrated score and withhold lossy output until approved. |
| [inspect_core](#inspect_core) | Display a score's basic information while retaining its original bytes. | Read a supported Core score's title, version, PPQ and unmodified byte sequence. |
| [inspect_core_migration_source](#inspect_core_migration_source) | Find blockers before migrating an older score. | Inspect the original, its version, declared assets and migration blockers. |
| [inspect_native_core_candidate](#inspect_native_core_candidate) | Open a standalone score specifically as Core 6.0.0. | Inspect the header and supported scope, and retrieve the original bytes and basic information. |
| [inspect_native_core_draft](#inspect_native_core_draft) | Open an early experimental Core document. | Use the reader for the draft identifier to obtain the original bytes and a score overview. |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [NativeHistoryEntry](#nativehistoryentry) | Inspect the edit history stored in a package. | Trace each history entry to its saved target to find inconsistencies. |
| [NativeHistoryValidation](#nativehistoryvalidation) | Inspect the edit history stored in a package. | Trace each history entry to its saved target to find inconsistencies. |
| [plan_transport_block](#plan_transport_block) | I want to specify the reading section of the playback block, including stops, seeks and loops. | It does not depend on the audio device, you can get the playback section and the following position. |
| [preview_core_subtitle_addition](#preview_core_subtitle_addition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [preview_core_subtitle_edit](#preview_core_subtitle_edit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [preview_core_subtitle_removal](#preview_core_subtitle_removal) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [preview_core_title_edit](#preview_core_title_edit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [read_core_lyric_window](#read_core_lyric_window) | Display the selected track’s lyrics alongside its notes in a vocal editor. | Find overlapping notes and follow the original IDs to see which notes share a syllable. |
| [read_core_midi_event_window](#read_core_midi_event_window) | Show CC, aftertouch and bend points for a selected clip in a controller lane. | Read each saved MIDI value and its original position within the selected passage. |
| [read_core_note_window](#read_core_note_window) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [read_core_phoneme_window](#read_core_phoneme_window) | Show where a singer starts a consonant before the note. | Get each written phoneme with its complete score interval, clip offset and lyric unit. |
| [read_core_tempo_meter_map](#read_core_tempo_meter_map) | I want to display DAW temporal and meter markers in the middle of the song | You can get all core tempo points and spur points with original Source Tick. |
| [read_core_visit_note_window](#read_core_visit_note_window) | Show the notes selected on each pass through a repeated bar. | For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts. |
| [read_notation_multi_measure_rests](#read_notation_multi_measure_rests) | Get multi-measure rest ranges for display | Return the start and exclusive end of each multi-measure rest in written order. |
| [remove_core_subtitle](#remove_core_subtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [replace_candidate_core_title](#replace_candidate_core_title) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replace_core_subtitle](#replace_core_subtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replace_core_title](#replace_core_title) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [set_candidate_core_subtitle](#set_candidate_core_subtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [stage_core_midi_event_values](#stage_core_midi_event_values) | I want to edit the selected MIDI event value without screen |Stage selected MIDI values in a reviewed Core score.|
| [stage_core_note_edits](#stage_core_note_edits) | I want to move, stretch, and delete the above notes in the same clip. | Identifiers and selections of the original can be confirmed and saved candidates can be obtained. |
| [stage_core_note_placements](#stage_core_note_placements) | Stage reviewed pitches and times in an empty melodic Clip | Verify the destination and original bytes, reject overlaps and return a candidate with only the Note array changed. |
| [stage_notation_beams](#stage_notation_beams) | Group beams by beat and split them before selected notes | Records beams and partial beams per voice and returns a score candidate with playback preserved. |
| [stage_notation_courtesy_accidentals](#stage_notation_courtesy_accidentals) | Add courtesy accidentals to principal or grace notes | Return a candidate score with courtesy signs in the selected enclosures while preserving pitch. |
| [stage_notation_ending](#stage_notation_ending) | Shorten the last measure to complement a pickup and add a final barline | Return a candidate with the final measure, right barline, clip ends and song end updated while keeping playback notes intact. |
| [stage_notation_grace_notes](#stage_notation_grace_notes) | Place grace notes before or after a note and choose their slash and displayed value | Return a candidate score with ordered grace notes, preserving principal note timing and duration. |
| [stage_notation_jump](#stage_notation_jump) | Return to the beginning or Segno, then stop at Fine or continue to the Coda | Return a candidate with D.C. or D.S. directions, targets and an updated finite order including repeats. |
| [stage_notation_marks](#stage_notation_marks) | Attach dynamics and articulations to notes and show changes in intensity | Return a candidate with updated note markings and hairpins while preserving playback notes. |
| [stage_notation_melody](#stage_notation_melody) | Enter a melody that crosses barlines and save both its performance and notation | Adds rests and ties per voice and records the upper and lower voices on the same staff in separate tracks. Each voice can specify chords of up to eight notes, single and double dots, and triplets or quintuplets per beat. |
| [stage_notation_multi_measure_rests](#stage_notation_multi_measure_rests) | Group consecutive silent measures into one multi-measure rest | Return a candidate score with rest display ranges, preserving measures and playback positions. |
| [stage_notation_phrasing](#stage_notation_phrasing) | Shape phrases with slurs and add trills or fermatas | Return a candidate with updated slurs, ornaments and pauses while preserving dynamics and playback notes. |
| [stage_notation_repeats](#stage_notation_repeats) | Write repeats and first and second endings and play them in order | Return a score candidate with updated repeats and finite playback order without duplicating the source notes. |
| [stage_notation_rests](#stage_notation_rests) | Split or combine rests in each voice | Return a candidate score with rests at the chosen positions and durations while preserving playback notes. |
| [stage_notation_spelling](#stage_notation_spelling) | Edit the key signature and note spelling in each measure while preserving playback | Calculates accidentals for each staff from the key signature and requested pitch spellings, and returns an editable score candidate. |
| [stage_notation_splits](#stage_notation_splits) | Split and tie written notes while preserving playback | Return a candidate score with notes or chords split and tied at the selected positions. |
| [stage_notation_transposition](#stage_notation_transposition) | Create a part for a transposing instrument while preserving the sounding pitches in playback | Sets the written-to-sounding interval and returns a score candidate with updated notation, including key signatures and tied notes. |
| [stage_piano_score](#stage_piano_score) | Enter both piano hands on the grand staff and move notes to another staff while keeping the same playing hand | Combines treble and bass staves in one part and returns a score candidate with only the display staff changed for the selected notes. Each hand can use single and double dots and different tuplets. |
| [TransportBlock](#transportblock) | I want to receive the processing result of the playback block | You can check the number of reading sections and silent frames, and the following playback status. |
| [validate_candidate_core_take_groups](#validate_candidate_core_take_groups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validate_core_interchange](#validate_core_interchange) | Inspect external source material and its targets in a score. | Check original references, digests and targets to identify required resources and deferred targets. |
| [validate_core_resource_structure](#validate_core_resource_structure) | Show where resource declarations in a standalone score are invalid. | Inspect the resource entries and locate structural issues using their diagnostics. |
| [validate_core_song_references](#validate_core_song_references) | Check the melody track or lyrics document referenced by a song. | See whether the inspected Song references resolve. |
| [validate_core_special_track_references](#validate_core_special_track_references) | Check a specialized track's references before opening it. | Determine whether its voice, document or other targets resolve. |
| [validate_core_take_groups](#validate_core_take_groups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validate_core_vocal_references](#validate_core_vocal_references) | Check lyrics, voices and notes before handing data to a singing application. | See whether the inspected vocal references match their targets in the score. |
| [validate_native_ostfp_history](#validate_native_ostfp_history) | Inspect the edit history stored in a package. | Trace each history entry to its saved target to find inconsistencies. |

## add_core_subtitle

[JA](../../../../ja/sdk/reference/python/score.md#add_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#add_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#add_core_subtitle)

**When to use**　Add a subtitle to a score that has none.

**What you get**　Get the bytes of the score or project with the subtitle added.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Insert an original-language subtitle when the field is absent.

~~~python
add_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**Call** `add_core_subtitle(source, expected, subtitle, max_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L275) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

[JA](../../../../ja/sdk/reference/python/score.md#coreinspection) · [ES](../../../../es/sdk/reference/python/score.md#coreinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coreinspection)

**When to use**　Display a score's basic information while retaining its original bytes.

**What you get**　Read a supported Core score's title, version, PPQ and unmodified byte sequence.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `format: str` | — |
| `version: str` | — |
| `title: str` | — |
| `ppq: int` | — |

**Used by** [inspect_core](score.md#inspect_core) · [inspect_native_core_candidate](score.md#inspect_native_core_candidate) · [inspect_native_core_draft](score.md#inspect_native_core_draft) · [open_project](archive.md#open_project)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L20) · [Operation contract](../../API_REFERENCE.md#open-a-score-or-project)

## CoreInterchangeInspection

[JA](../../../../ja/sdk/reference/python/score.md#coreinterchangeinspection) · [ES](../../../../es/sdk/reference/python/score.md#coreinterchangeinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coreinterchangeinspection)

**When to use**　Inspect external source material and its targets in a score.

**What you get**　Check original references, digests and targets to identify required resources and deferred targets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreInterchangeInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `core: CoreInspection` | — |
| `required_resource_ids: tuple[str, ...]` | — |
| `deferred_targets: tuple[str, ...]` | — |

**Used by** [validate_core_interchange](score.md#validate_core_interchange)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L17)

## CoreLyricWindow

[JA](../../../../ja/sdk/reference/python/score.md#corelyricwindow) · [ES](../../../../es/sdk/reference/python/score.md#corelyricwindow) · [ZH](../../../../zh/sdk/reference/python/score.md#corelyricwindow)

**When to use**　Send a selected vocal passage to another editor with its lyrics.

**What you get**　Read the notes, including those with no lyrics, the alignment groups and a lookup from unit ID to text.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Selected gates, complete intersecting lyric groups and authored unit texts.

~~~python
CoreLyricWindow
~~~

**Public members**

| Declaration | Description |
|---|---|
| `notes: list[CoreWindowNote]` | — |
| `alignments: list[CoreWindowAlignment]` | — |
| `unit_text: dict[str, str]` | — |

**Used by** [read_core_lyric_window](score.md#read_core_lyric_window)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2026)

## CoreMeterPoint

[JA](../../../../ja/sdk/reference/python/score.md#coremeterpoint) · [ES](../../../../es/sdk/reference/python/score.md#coremeterpoint) · [ZH](../../../../zh/sdk/reference/python/score.md#coremeterpoint)

**When to use**　I want to show a group of spur and spur.

**What you get**　Get the original Tick, spur and saved spur group.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Source Tick, time signature and optional authored denominator-unit groups.

~~~python
CoreMeterPoint
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_tick: int` | — |
| `numerator: int` | — |
| `denominator: int` | — |
| `beat_groups: tuple[int, ...] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L21) · [Operation contract](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreMigrationSource

[JA](../../../../ja/sdk/reference/python/score.md#coremigrationsource) · [ES](../../../../es/sdk/reference/python/score.md#coremigrationsource) · [ZH](../../../../zh/sdk/reference/python/score.md#coremigrationsource)

**When to use**　Find blockers before migrating an older score.

**What you get**　Inspect the original, its version, declared assets and migration blockers.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreMigrationSource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `format: str` | — |
| `version: str` | — |
| `inventory_status: str` | — |
| `inspection: CoreInspection \| None` | — |
| `song_reference_diagnostic: Diagnostic \| None` | — |
| `resources: tuple[CoreMigrationResource, ...]` | — |
| `blockers: tuple[CoreMigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**Used by** [inspect_core_migration_source](score.md#inspect_core_migration_source)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L756)

## CoreNotePlacement

[JA](../../../../ja/sdk/reference/python/score.md#corenoteplacement) · [ES](../../../../es/sdk/reference/python/score.md#corenoteplacement) · [ZH](../../../../zh/sdk/reference/python/score.md#corenoteplacement)

**When to use**　Specify a pitch and song-wide start and end positions.

**What you get**　Pass a MIDI pitch, an integer Source Tick range and a Note ID.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

A pitched Note with caller-assigned ID and integer Source Tick boundaries.

~~~python
CoreNotePlacement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick_exclusive: int` | — |
| `pitch: int` | — |

**Used by** [stage_core_note_placements](score.md#stage_core_note_placements) · [stage_notation_melody](score.md#stage_notation_melody) · [stage_piano_score](score.md#stage_piano_score)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_note_staging.py#L13) · [Operation contract](../../API_REFERENCE.md#native-melody-editing)

## CoreResourceStructureDiagnostic

[JA](../../../../ja/sdk/reference/python/score.md#coreresourcestructurediagnostic) · [ES](../../../../es/sdk/reference/python/score.md#coreresourcestructurediagnostic) · [ZH](../../../../zh/sdk/reference/python/score.md#coreresourcestructurediagnostic)

**When to use**　Show where resource declarations in a standalone score are invalid.

**What you get**　Inspect the resource entries and locate structural issues using their diagnostics.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreResourceStructureDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pointer: str` | — |
| `keyword: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L231)

## CoreResourceStructureInspection

[JA](../../../../ja/sdk/reference/python/score.md#coreresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/score.md#coreresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coreresourcestructureinspection)

**When to use**　Show where resource declarations in a standalone score are invalid.

**What you get**　Inspect the resource entries and locate structural issues using their diagnostics.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreResourceStructureInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_core_resource_structure](score.md#validate_core_resource_structure)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L237)

## CoreSongReferenceInspection

[JA](../../../../ja/sdk/reference/python/score.md#coresongreferenceinspection) · [ES](../../../../es/sdk/reference/python/score.md#coresongreferenceinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coresongreferenceinspection)

**When to use**　Check the melody track or lyrics document referenced by a song.

**What you get**　See whether the inspected Song references resolve.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreSongReferenceInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**Used by** [validate_core_song_references](score.md#validate_core_song_references)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L32)

## CoreSpecialTrackReferenceInspection

[JA](../../../../ja/sdk/reference/python/score.md#corespecialtrackreferenceinspection) · [ES](../../../../es/sdk/reference/python/score.md#corespecialtrackreferenceinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#corespecialtrackreferenceinspection)

**When to use**　Check a specialized track's references before opening it.

**What you get**　Determine whether its voice, document or other targets resolve.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreSpecialTrackReferenceInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**Used by** [validate_core_special_track_references](score.md#validate_core_special_track_references)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L92)

## CoreSubtitleEditPreview

[JA](../../../../ja/sdk/reference/python/score.md#coresubtitleeditpreview) · [ES](../../../../es/sdk/reference/python/score.md#coresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/score.md#coresubtitleeditpreview)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreSubtitleEditPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str` | — |
| `next_subtitle: str` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**Used by** [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L213)

## CoreSubtitlePresenceEditPreview

[JA](../../../../ja/sdk/reference/python/score.md#coresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/python/score.md#coresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/python/score.md#coresubtitlepresenceeditpreview)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreSubtitlePresenceEditPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str \| None` | — |
| `next_subtitle: str \| None` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**Used by** [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) · [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L222)

## CoreTakeGroupDiagnostic

[JA](../../../../ja/sdk/reference/python/score.md#coretakegroupdiagnostic) · [ES](../../../../es/sdk/reference/python/score.md#coretakegroupdiagnostic) · [ZH](../../../../zh/sdk/reference/python/score.md#coretakegroupdiagnostic)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreTakeGroupDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: Literal['invalid-id', 'duplicate-id', 'unresolved-track', 'unresolved-active-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1526)

## CoreTakeGroupInspection

[JA](../../../../ja/sdk/reference/python/score.md#coretakegroupinspection) · [ES](../../../../es/sdk/reference/python/score.md#coretakegroupinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coretakegroupinspection)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreTakeGroupInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) · [validate_core_take_groups](score.md#validate_core_take_groups)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1532)

## CoreTempoMeterMap

[JA](../../../../ja/sdk/reference/python/score.md#coretempometermap) · [ES](../../../../es/sdk/reference/python/score.md#coretempometermap) · [ZH](../../../../zh/sdk/reference/python/score.md#coretempometermap)

**When to use**　I want to list the tempo and spur point in the same time axis.

**What you get**　Read PPQ, two independent maps and the start and length of each measure.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

The two independent maps on one original Score Tick clock.

~~~python
CoreTempoMeterMap
~~~

**Public members**

| Declaration | Description |
|---|---|
| `ppq: int` | — |
| `duration_ticks: int \| None` | — |
| `bar_origin: int \| None` | — |
| `tempos: tuple[CoreTempoPoint, ...]` | — |
| `meters: tuple[CoreMeterPoint, ...]` | — |

**Used by** [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L31) · [Operation contract](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTempoPoint

[JA](../../../../ja/sdk/reference/python/score.md#coretempopoint) · [ES](../../../../es/sdk/reference/python/score.md#coretempopoint) · [ZH](../../../../zh/sdk/reference/python/score.md#coretempopoint)

**When to use**　I want to get the BPM of the saved tempo point without any error.

**What you get**　You can get the default number of original Tick and quarter note BPM.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Source Tick and exact reduced quarter-note BPM fraction.

~~~python
CoreTempoPoint
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_tick: int` | — |
| `bpm_numerator: str` | — |
| `bpm_denominator: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L12) · [Operation contract](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTitleEditPreview

[JA](../../../../ja/sdk/reference/python/score.md#coretitleeditpreview) · [ES](../../../../es/sdk/reference/python/score.md#coretitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/score.md#coretitleeditpreview)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreTitleEditPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_title: str` | — |
| `next_title: str` | — |
| `changed_pointers: tuple[Literal['/song/title'], ...]` | — |

**Used by** [preview_core_title_edit](score.md#preview_core_title_edit)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L157)

## CoreVisitNote

[JA](../../../../ja/sdk/reference/python/score.md#corevisitnote) · [ES](../../../../es/sdk/reference/python/score.md#corevisitnote) · [ZH](../../../../zh/sdk/reference/python/score.md#corevisitnote)

**When to use**　Distinguish repeated occurrences of the same source note in a piano roll.

**What you get**　Use Visit ID and playback position for each occurrence. Trace its source clip, note ID and original interval through the note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![The second time I'm going to play with two track games.](../../../../../../sdk/reference/music/visit-parts.svg)

The first pass includes both rhythm notes. On the second pass the rhythm part rests and only the melody remains.

An authored note occurrence in one finite Visit. The source note keeps its full gate.

~~~python
CoreVisitNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `visit_id: str` | — |
| `note: CoreWindowNote` | — |
| `performance_start_tick: int` | — |
| `performance_end_tick: int` | — |

**Used by** [read_core_visit_note_window](score.md#read_core_visit_note_window)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1926) · [Operation contract](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreVocalReferenceInspection

[JA](../../../../ja/sdk/reference/python/score.md#corevocalreferenceinspection) · [ES](../../../../es/sdk/reference/python/score.md#corevocalreferenceinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#corevocalreferenceinspection)

**When to use**　Check lyrics, voices and notes before handing data to a singing application.

**What you get**　See whether the inspected vocal references match their targets in the score.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreVocalReferenceInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `core: CoreInspection` | — |
| `document_ids: tuple[str, ...]` | — |
| `voice_ids: tuple[str, ...]` | — |
| `scope: str` | — |

**Used by** [validate_core_vocal_references](score.md#validate_core_vocal_references)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L72)

## CoreWindowAlignment

[JA](../../../../ja/sdk/reference/python/score.md#corewindowalignment) · [ES](../../../../es/sdk/reference/python/score.md#corewindowalignment) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindowalignment)

**When to use**　Show where a singer sustains one syllable across several notes.

**What you get**　Read the original lists of note and lyric-unit IDs, including notes outside the window, and the voice ID when present.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![One syllable across two notes](../../../../../../sdk/reference/music/lyric-window.svg)

D4 and F4 share “Ah”. E4 is unassigned.

An authored lyric link with complete ID lists in stored order.

~~~python
CoreWindowAlignment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `unit_ids: tuple[str, ...]` | — |
| `note_ids: tuple[str, ...]` | — |
| `voice_id: str \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2016)

## CoreWindowMidiEvent

[JA](../../../../ja/sdk/reference/python/score.md#corewindowmidievent) · [ES](../../../../es/sdk/reference/python/score.md#corewindowmidievent) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindowmidievent)

**When to use**　Inspect simultaneous messages by type, authored channel and target note.

**What you get**　Read the source tick, clip offset, raw fields for the message type and any authored channel, order and target note ID.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![MIDI messages on a held D4](../../../../../../sdk/reference/music/midi-messages.svg)

The attack velocity is 80. During the note, CC11 rises from 48 to 96, channel and key pressure are applied, and bend returns from 10240 to its center of 8192.

One saved point in a MIDI editor, including the message's original wire values.

~~~python
CoreWindowMidiEvent
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `type: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `order: int \| None` | — |
| `channel: int \| None` | — |
| `target_note_id: str \| None` | — |
| `controller: int \| None` | — |
| `value: int \| None` | — |
| `program: int \| None` | — |
| `value14: int \| None` | — |
| `pitch: int \| None` | — |

**Used by** [read_core_midi_event_window](score.md#read_core_midi_event_window)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2150)

## CoreWindowNote

[JA](../../../../ja/sdk/reference/python/score.md#corewindownote) · [ES](../../../../es/sdk/reference/python/score.md#corewindownote) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindownote)

**When to use**　Draw the notes sounding in a piano-roll selection from a saved take.

**What you get**　Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
CoreWindowNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int \| None` | — |
| `sound_slot_id: str \| None` | — |
| `velocity: int \| None` | — |
| `probability: float` | — |

**Used by** [read_core_note_window](score.md#read_core_note_window)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1827) · [Operation contract](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

[JA](../../../../ja/sdk/reference/python/score.md#corewindowphoneme) · [ES](../../../../es/sdk/reference/python/score.md#corewindowphoneme) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindowphoneme)

**When to use**　Pass a timed phoneme to another editor without guessing its pronunciation.

**What you get**　Inspect the symbol and alphabet alongside the unit ID, optional note ID, timing and authored tie order.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Read the consonant before a note](../../../../../../sdk/reference/music/phoneme-window.svg)

A singer starts the s of “Sa” before the chorus downbeat. The clip starts at tick 3840. The written s starts 120 ticks earlier, at 3720, and ends at 3880. The vowel a follows from 3880 to 4440.

A written phoneme gate with its original clip offset and complete interval on the score.

~~~python
CoreWindowPhoneme
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `unit_id: str` | — |
| `alphabet: str` | — |
| `symbol: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `note_id: str \| None` | — |
| `namespace: str \| None` | — |
| `order: int \| None` | — |

**Used by** [read_core_phoneme_window](score.md#read_core_phoneme_window)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2074)

## DraftTimeMapEvaluation

[JA](../../../../ja/sdk/reference/python/score.md#drafttimemapevaluation) · [ES](../../../../es/sdk/reference/python/score.md#drafttimemapevaluation) · [ZH](../../../../zh/sdk/reference/python/score.md#drafttimemapevaluation)

**When to use**　Convert a position in a draft score or project to another clock.

**What you get**　Evaluate the stored time map. Select the entry point for a standalone score or a package.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
DraftTimeMapEvaluation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `map_id: str` | — |
| `from_clock_id: str` | — |
| `to_clock_id: str` | — |
| `coordinate: Fraction` | — |

**Used by** [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) · [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15)

## evaluate_draft_core_time_map

[JA](../../../../ja/sdk/reference/python/score.md#evaluate_draft_core_time_map) · [ES](../../../../es/sdk/reference/python/score.md#evaluate_draft_core_time_map) · [ZH](../../../../zh/sdk/reference/python/score.md#evaluate_draft_core_time_map)

**When to use**　Convert a position in a draft score or project to another clock.

**What you get**　Evaluate the stored time map. Select the entry point for a standalone score or a package.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Evaluate a verified standalone draft Score's non-audio map.

~~~python
evaluate_draft_core_time_map(source: bytes | bytearray, max_byte_length: int, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**Call** `evaluate_draft_core_time_map(source, max_byte_length, map_id, numerator, denominator)`

**Returns** `DraftTimeMapEvaluation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## evaluate_draft_ostfp_time_map

[JA](../../../../ja/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map) · [ES](../../../../es/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map) · [ZH](../../../../zh/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map)

**When to use**　Convert a position in a draft score or project to another clock.

**What you get**　Evaluate the stored time map. Select the entry point for a standalone score or a package.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Evaluate a map with the package's verified Production ownership context.

~~~python
evaluate_draft_ostfp_time_map(source: bytes | bytearray, limits: OstfpLimits, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**Call** `evaluate_draft_ostfp_time_map(source, limits, map_id, numerator, denominator)`

**Returns** `DraftTimeMapEvaluation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## export_notation_multi_measure_rests

[JA](../../../../ja/sdk/reference/python/score.md#export_notation_multi_measure_rests) · [ES](../../../../es/sdk/reference/python/score.md#export_notation_multi_measure_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#export_notation_multi_measure_rests)

**When to use**　Check rest grouping before export.

**What you get**　Return a migrated score and withhold lossy output until approved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Export multi-measure rests for a selected edition and report display loss.

~~~python
export_notation_multi_measure_rests(source: bytes | bytearray, target: str, allow_display_loss: bool=False) -> tuple[ByteSequence | None, tuple[str, ...]]
~~~

**Call** `export_notation_multi_measure_rests(source, target, allow_display_loss)`

**Returns** `tuple[ByteSequence | None, tuple[str, ...]]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1393) · [Operation contract](../../API_REFERENCE.md#multi-measure-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/multi-rests.py#L25)

## inspect_core

[JA](../../../../ja/sdk/reference/python/score.md#inspect_core) · [ES](../../../../es/sdk/reference/python/score.md#inspect_core) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_core)

**When to use**　Display a score's basic information while retaining its original bytes.

**What you get**　Read a supported Core score's title, version, PPQ and unmodified byte sequence.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect Core metadata and retain exact bytes, or raise SdkError.

~~~python
inspect_core(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**Call** `inspect_core(source, max_byte_length)`

**Returns** `CoreInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L28) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../examples/sdk/preserve_core.py#L16)

## inspect_core_migration_source

[JA](../../../../ja/sdk/reference/python/score.md#inspect_core_migration_source) · [ES](../../../../es/sdk/reference/python/score.md#inspect_core_migration_source) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_core_migration_source)

**When to use**　Find blockers before migrating an older score.

**What you get**　Inspect the original, its version, declared assets and migration blockers.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preserve standalone Core bytes and inspect version, resources and supported references.

~~~python
inspect_core_migration_source(source: bytes | bytearray, max_byte_length: int) -> CoreMigrationSource
~~~

**Call** `inspect_core_migration_source(source, max_byte_length)`

**Returns** `CoreMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L769) · [Operation contract](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L893)

## inspect_native_core_candidate

[JA](../../../../ja/sdk/reference/python/score.md#inspect_native_core_candidate) · [ES](../../../../es/sdk/reference/python/score.md#inspect_native_core_candidate) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_native_core_candidate)

**When to use**　Open a standalone score specifically as Core 6.0.0.

**What you get**　Inspect the header and supported scope, and retrieve the original bytes and basic information.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

~~~python
inspect_native_core_candidate(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**Call** `inspect_native_core_candidate(source, max_byte_length)`

**Returns** `CoreInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L193) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.py#L37)

## inspect_native_core_draft

[JA](../../../../ja/sdk/reference/python/score.md#inspect_native_core_draft) · [ES](../../../../es/sdk/reference/python/score.md#inspect_native_core_draft) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_native_core_draft)

**When to use**　Open an early experimental Core document.

**What you get**　Use the reader for the draft identifier to obtain the original bytes and a score overview.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect draft Core metadata and Song references, retaining exact input bytes.

~~~python
inspect_native_core_draft(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**Call** `inspect_native_core_draft(source, max_byte_length)`

**Returns** `CoreInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L188) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L3730)

## inspect_supplied_core_resource

[JA](../../../../ja/sdk/reference/python/score.md#inspect_supplied_core_resource) · [ES](../../../../es/sdk/reference/python/score.md#inspect_supplied_core_resource) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_supplied_core_resource)

**When to use**　Check a received file against a standalone score resource by ID.

**What you get**　Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Compare two WAV files of the same length](../../../../../images/workshop/recording-identity.svg)

Both Daybreak takes run for 15 seconds. The fourth bar differs, and only the original matches the saved digest.

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~python
inspect_supplied_core_resource(source: bytes | bytearray, resource_id: str, supplied: bytes | bytearray, max_score_bytes: int, max_resource_bytes: int) -> dict[str, object]
~~~

**Call** `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L253) · [Operation contract](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Usage example](../../../../../../examples/sdk/workshop/inspect-resource.py#L7)

## NativeHistoryEntry

[JA](../../../../ja/sdk/reference/python/score.md#nativehistoryentry) · [ES](../../../../es/sdk/reference/python/score.md#nativehistoryentry) · [ZH](../../../../zh/sdk/reference/python/score.md#nativehistoryentry)

**When to use**　Inspect the edit history stored in a package.

**What you get**　Trace each history entry to its saved target to find inconsistencies.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
NativeHistoryEntry
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `path: str` | — |
| `kind: str` | — |
| `format_version: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L17)

## NativeHistoryValidation

[JA](../../../../ja/sdk/reference/python/score.md#nativehistoryvalidation) · [ES](../../../../es/sdk/reference/python/score.md#nativehistoryvalidation) · [ZH](../../../../zh/sdk/reference/python/score.md#nativehistoryvalidation)

**When to use**　Inspect the edit history stored in a package.

**What you get**　Trace each history entry to its saved target to find inconsistencies.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
NativeHistoryValidation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `entries: tuple[NativeHistoryEntry, ...]` | — |
| `source_history_id: str \| None` | — |

**Used by** [validate_native_ostfp_history](score.md#validate_native_ostfp_history)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L27)

## plan_transport_block

[JA](../../../../ja/sdk/reference/python/score.md#plan_transport_block) · [ES](../../../../es/sdk/reference/python/score.md#plan_transport_block) · [ZH](../../../../zh/sdk/reference/python/score.md#plan_transport_block)

**When to use**　I want to specify the reading section of the playback block, including stops, seeks and loops.

**What you get**　It does not depend on the audio device, you can get the playback section and the following position.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Plan a finite block starting at a host-selected playback frame.

~~~python
plan_transport_block(position_frame: int, total_frames: int, block_frames: int, *, playing: bool, loop: tuple[int, int] | None=None, max_spans: int) -> TransportBlock
~~~

**Call** `plan_transport_block(position_frame, total_frames, block_frames, playing=playing, loop=loop, max_spans=max_spans)`

**Returns** `TransportBlock`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_transport.py#L18) · [Operation contract](../../API_REFERENCE.md#plan-a-playback-frame-block) · [Usage example](../../../../../../examples/sdk/check_transport_block.py#L42)

## preview_core_subtitle_addition

[JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_addition) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_subtitle_addition) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_subtitle_addition)

**When to use**　Preview adding a subtitle to a song that has none.

**What you get**　Get a preview that can be compared with the original identity.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview insertion of a missing subtitle.

~~~python
preview_core_subtitle_addition(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**Call** `preview_core_subtitle_addition(source, subtitle, max_byte_length)`

**Returns** `CoreSubtitlePresenceEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L237) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_edit

[JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_edit) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_subtitle_edit) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_subtitle_edit)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview replacement of an existing standalone Core subtitle.

~~~python
preview_core_subtitle_edit(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitleEditPreview
~~~

**Call** `preview_core_subtitle_edit(source, subtitle, max_byte_length)`

**Returns** `CoreSubtitleEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L230) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_removal

[JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_removal) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_subtitle_removal) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_subtitle_removal)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview deletion of an existing subtitle.

~~~python
preview_core_subtitle_removal(source: bytes | bytearray, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**Call** `preview_core_subtitle_removal(source, max_byte_length)`

**Returns** `CoreSubtitlePresenceEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L246) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_title_edit

[JA](../../../../ja/sdk/reference/python/score.md#preview_core_title_edit) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_title_edit) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_title_edit)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview the exact standalone Core bytes that a title edit would produce.

~~~python
preview_core_title_edit(source: bytes | bytearray, title: str, max_byte_length: int) -> CoreTitleEditPreview
~~~

**Call** `preview_core_title_edit(source, title, max_byte_length)`

**Returns** `CoreTitleEditPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L165) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## read_core_lyric_window

[JA](../../../../ja/sdk/reference/python/score.md#read_core_lyric_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_lyric_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_lyric_window)

**When to use**　Display the selected track’s lyrics alongside its notes in a vocal editor.

**What you get**　Find overlapping notes and follow the original IDs to see which notes share a syllable.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![One syllable across two notes](../../../../../../sdk/reference/music/lyric-window.svg)

D4 and F4 share “Ah”. E4 is unassigned.

Read saved note gates and lyric groups for a half-open Source Tick interval on one track.

~~~python
read_core_lyric_window(source: bytes | bytearray, track_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> CoreLyricWindow
~~~

**Call** `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Returns** `CoreLyricWindow`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2034) · [Operation contract](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [Usage example](../../../../../../examples/sdk/lyric-window/read.py#L5)

## read_core_midi_event_window

[JA](../../../../ja/sdk/reference/python/score.md#read_core_midi_event_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_midi_event_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_midi_event_window)

**When to use**　Show CC, aftertouch and bend points for a selected clip in a controller lane.

**What you get**　Read each saved MIDI value and its original position within the selected passage.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![MIDI messages on a held D4](../../../../../../sdk/reference/music/midi-messages.svg)

The attack velocity is 80. During the note, CC11 rises from 48 to 96, channel and key pressure are applied, and bend returns from 10240 to its center of 8192.

Read saved MIDI control messages in one clip at source positions in [start_tick, end_tick).

~~~python
read_core_midi_event_window(source: bytes | bytearray, track_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowMidiEvent]
~~~

**Call** `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Returns** `list[CoreWindowMidiEvent]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2177) · [Operation contract](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [Usage example](../../../../../../examples/sdk/check-clap-note-adoption.py#L24)

## read_core_note_window

[JA](../../../../ja/sdk/reference/python/score.md#read_core_note_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_note_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_note_window)

**When to use**　Draw the notes sounding in a piano-roll selection from a saved take.

**What you get**　Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Meloody and percussion in the selection range of piano roll](../../../../../images/workshop/core-note-window.svg)

The shaded area selects ticks 360–600. For a note that starts before tick 360 and continues into the selection, you still receive its original start and duration.

Read eligible saved Score notes on the source clock, in track/clip/note order.

~~~python
read_core_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int, track_id: str | None=None, clip_id: str | None=None) -> list[CoreWindowNote]
~~~

**Call** `read_core_note_window(source, start_tick, end_tick, max_input_bytes, max_checks, track_id, clip_id)`

**Returns** `list[CoreWindowNote]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1839) · [Operation contract](../../API_REFERENCE.md#read-a-core-note-window) · [Usage example](../../../../../../examples/sdk/check-mpe-adoption.py#L72)

## read_core_phoneme_window

[JA](../../../../ja/sdk/reference/python/score.md#read_core_phoneme_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_phoneme_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_phoneme_window)

**When to use**　Show where a singer starts a consonant before the note.

**What you get**　Get each written phoneme with its complete score interval, clip offset and lyric unit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Read the consonant before a note](../../../../../../sdk/reference/music/phoneme-window.svg)

A singer starts the s of “Sa” before the chorus downbeat. The clip starts at tick 3840. The written s starts 120 ticks earlier, at 3720, and ends at 3880. The vowel a follows from 3880 to 4440.

Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window.

~~~python
read_core_phoneme_window(source: bytes | bytearray, voice_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowPhoneme]
~~~

**Call** `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Returns** `list[CoreWindowPhoneme]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2089) · [Operation contract](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [Usage example](../../../../../../examples/sdk/phoneme-window/check_candidates.py#L54)

## read_core_tempo_meter_map

[JA](../../../../ja/sdk/reference/python/score.md#read_core_tempo_meter_map) · [ES](../../../../es/sdk/reference/python/score.md#read_core_tempo_meter_map) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_tempo_meter_map)

**When to use**　I want to display DAW temporane and meter markers until the middle of the song.

**What you get**　You can get all core tempo points and spur points with original Source Tick.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the ordered step tempos and meters authored in a Core 5.4 or 6.0 score.

~~~python
read_core_tempo_meter_map(source: bytes | bytearray, max_input_bytes: int, max_points: int) -> CoreTempoMeterMap
~~~

**Call** `read_core_tempo_meter_map(source, max_input_bytes, max_points)`

**Returns** `CoreTempoMeterMap`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L45) · [Operation contract](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [Usage example](../../../../../../examples/sdk/check_core_tempo_meter_map.py#L41)

## read_core_visit_note_window

[JA](../../../../ja/sdk/reference/python/score.md#read_core_visit_note_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_visit_note_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_visit_note_window)

**When to use**　Show the chosen take's notes on the second pass through a bar.

**What you get**　For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Two games are used in take and pronunciation areas.](../../../../../../sdk/reference/music/visit-notes.svg)

At the same written position the first pass plays MIDI pitch 67 and the second plays 60 from a different take. The horizontal axis shows playback order. The second note ends at the Visit boundary.

Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan.

~~~python
read_core_visit_note_window(source: bytes | bytearray, plan_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreVisitNote]
~~~

**Call** `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Returns** `list[CoreVisitNote]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1934) · [Operation contract](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [Usage example](../../../../../../examples/sdk/check-clap-note-adoption.py#L22)

## read_notation_multi_measure_rests

[JA](../../../../ja/sdk/reference/python/score.md#read_notation_multi_measure_rests) · [ES](../../../../es/sdk/reference/python/score.md#read_notation_multi_measure_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#read_notation_multi_measure_rests)

**When to use**　Get multi-measure rest ranges for display.

**What you get**　Return the start and exclusive end of each multi-measure rest in written order.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the validated multi-measure rest ranges for display in written order.

~~~python
read_notation_multi_measure_rests(source: bytes | bytearray, include_suggestions: bool=False) -> tuple[tuple[int, int], ...]
~~~

**Call** `read_notation_multi_measure_rests(source, include_suggestions)`

**Returns** `tuple[tuple[int, int], ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1386) · [Operation contract](../../API_REFERENCE.md#multi-measure-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.py#L83)

## remove_core_subtitle

[JA](../../../../ja/sdk/reference/python/score.md#remove_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#remove_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#remove_core_subtitle)

**When to use**　Remove a saved subtitle.

**What you get**　Get output with the subtitle field removed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Delete an existing original-language subtitle.

~~~python
remove_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int) -> ByteSequence
~~~

**Call** `remove_core_subtitle(source, expected, max_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L282) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_core_title

[JA](../../../../ja/sdk/reference/python/score.md#replace_candidate_core_title) · [ES](../../../../es/sdk/reference/python/score.md#replace_candidate_core_title) · [ZH](../../../../zh/sdk/reference/python/score.md#replace_candidate_core_title)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Produce a candidate Core revision with only the /song/title token changed.

~~~python
replace_candidate_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**Call** `replace_candidate_core_title(source, expected, title, max_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L197) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/daw-extensions/shared_session.py#L28)

## replace_core_subtitle

[JA](../../../../ja/sdk/reference/python/score.md#replace_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#replace_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#replace_core_subtitle)

**When to use**　Correct the wording of an existing subtitle.

**What you get**　Get output containing the replacement subtitle.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace an existing original-language subtitle in standalone Core.

~~~python
replace_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**Call** `replace_core_subtitle(source, expected, subtitle, max_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L268) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_core_title

[JA](../../../../ja/sdk/reference/python/score.md#replace_core_title) · [ES](../../../../es/sdk/reference/python/score.md#replace_core_title) · [ZH](../../../../zh/sdk/reference/python/score.md#replace_core_title)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Produce a standalone Core revision with only the /song/title token changed.

~~~python
replace_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**Call** `replace_core_title(source, expected, title, max_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L190) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## set_candidate_core_subtitle

[JA](../../../../ja/sdk/reference/python/score.md#set_candidate_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#set_candidate_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#set_candidate_core_subtitle)

**When to use**　Set a subtitle in a standalone 6.0 score or supported package.

**What you get**　Receive the edited output separately from the original input.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set the subtitle of a standalone candidate Core, or remove it with None.

~~~python
set_candidate_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str | None, max_byte_length: int) -> ByteSequence
~~~

**Call** `set_candidate_core_subtitle(source, expected, subtitle, max_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core.py#L204) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stage_core_midi_event_values

[JA](../../../../ja/sdk/reference/python/score.md#stage_core_midi_event_values) · [ES](../../../../es/sdk/reference/python/score.md#stage_core_midi_event_values) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_core_midi_event_values)

**When to use**　I want to edit the selected MIDI event value without screen.

**What you get**Stage selected MIDI values in a reviewed Core score.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Stage MIDI value changes as event ID to (before, after) pairs within a reviewed selection.

~~~python
stage_core_midi_event_values(source: bytes | bytearray, changes: Mapping[str, tuple[int, int]], *, track_id: str, clip_id: str, start_tick: int, end_tick: int, selected_event_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**Call** `stage_core_midi_event_values(source, changes, track_id=track_id, clip_id=clip_id, start_tick=start_tick, end_tick=end_tick, selected_event_ids=selected_event_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_midi_edit.py#L20) · [Operation contract](../../API_REFERENCE.md#stage-existing-core-midi-event-values) · [Usage example](../../../../../../examples/sdk/tools-editing/check_headless_midi_edit.py#L81)

## stage_core_note_edits

[JA](../../../../ja/sdk/reference/python/score.md#stage_core_note_edits) · [ES](../../../../es/sdk/reference/python/score.md#stage_core_note_edits) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_core_note_edits)

**When to use**　I want to move, stretch, and delete the above notes in the same clip.

**What you get**　Identifiers and selections of the original can be confirmed and saved candidates can be obtained.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage selected Notes in one standalone Core Clip. A Source Tick pair replaces the gate, None deletes.

~~~python
stage_core_note_edits(source: bytes | bytearray, changes: Mapping[str, tuple[int, int] | None], *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**Call** `stage_core_note_edits(source, changes, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_note_edit.py#L41) · [Operation contract](../../API_REFERENCE.md#stage-direct-core-note-edits) · [Usage example](../../../../../../examples/sdk/tools-editing/check_direct_note_edits.py#L48)

## stage_core_note_placements

[JA](../../../../ja/sdk/reference/python/score.md#stage_core_note_placements) · [ES](../../../../es/sdk/reference/python/score.md#stage_core_note_placements) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_core_note_placements)

**When to use**　Stage reviewed pitches and times in an empty melodic Clip.

**What you get**　Verify the destination and original bytes, reject overlaps and return a candidate with only the Note array changed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip.

~~~python
stage_core_note_placements(source: bytes | bytearray, notes: Sequence[CoreNotePlacement], *, track_id: str, clip_id: str, expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**Call** `stage_core_note_placements(source, notes, track_id=track_id, clip_id=clip_id, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_note_staging.py#L22) · [Usage example](../../../../../../examples/sdk/preview-audio-note-alignment.py#L116)

## stage_notation_beams

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_beams) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_beams) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_beams)

**When to use**　Group beams by beat and split them before selected notes.

**What you get**　Records beams and partial beams per voice and returns a score candidate with playback preserved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events.

~~~python
stage_notation_beams(source: bytes | bytearray, break_before: Sequence[str]=()) -> ByteSequence
~~~

**Call** `stage_notation_beams(source, break_before)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1283) · [Operation contract](../../API_REFERENCE.md#beams-by-beat) · [Usage example](../../../../../../examples/sdk/notation-melody/beams.py#L14)

## stage_notation_courtesy_accidentals

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_courtesy_accidentals) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_courtesy_accidentals) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_courtesy_accidentals)

**When to use**　Add courtesy accidentals to principal or grace notes.

**What you get**　Return a candidate score with courtesy signs in the selected enclosures while preserving pitch.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace courtesy accidentals on principal and grace notes without changing pitch.

~~~python
stage_notation_courtesy_accidentals(source: bytes | bytearray, courtesy: Sequence[tuple[str, str, str] | tuple[str, str, str, int] | tuple[str, str, str, int, int]]) -> ByteSequence
~~~

**Call** `stage_notation_courtesy_accidentals(source, courtesy)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1351) · [Operation contract](../../API_REFERENCE.md#courtesy-accidentals) · [Usage example](../../../../../../examples/sdk/notation-melody/courtesy.py#L16)

## stage_notation_ending

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_ending) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_ending) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_ending)

**When to use**　Shorten the last measure to complement a pickup and add a final barline.

**What you get**　Return a candidate with the final measure, right barline, clip ends and song end updated while keeping playback notes intact.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set the final measure length and right barline. Zero restores the active meter length.

~~~python
stage_notation_ending(source: bytes | bytearray, final_bar_ticks: int, right_barline: str='light-heavy') -> ByteSequence
~~~

**Call** `stage_notation_ending(source, final_bar_ticks, right_barline)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1294) · [Operation contract](../../API_REFERENCE.md#closing-measures-and-barlines) · [Usage example](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py#L50)

## stage_notation_grace_notes

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_grace_notes) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_grace_notes) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_grace_notes)

**When to use**　Place grace notes before or after a note and choose their slash and displayed value.

**What you get**　Return a candidate score with ordered grace notes, preserving principal note timing and duration.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace ordered grace notes without moving or shortening the principal notes.

~~~python
stage_notation_grace_notes(source: bytes | bytearray, graces: Sequence[tuple[str, str, str, int, str, bool]]) -> ByteSequence
~~~

**Call** `stage_notation_grace_notes(source, graces)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1342) · [Operation contract](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [Usage example](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L513)

## stage_notation_jump

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_jump) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_jump) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_jump)

**When to use**　Return to the beginning or Segno, then stop at Fine or continue to the Coda.

**What you get**　Return a candidate with D.C. or D.S. directions, targets and an updated finite order including repeats.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump.

~~~python
stage_notation_jump(source: bytes | bytearray, jump_after: int, return_stop: int=0, segno: int | None=None, coda: int | None=None) -> ByteSequence
~~~

**Call** `stage_notation_jump(source, jump_after, return_stop, segno, coda)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1312) · [Operation contract](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [Usage example](../../../../../../examples/sdk/notation-melody/jump.py#L17)

## stage_notation_marks

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_marks) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_marks) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_marks)

**When to use**　Attach dynamics and articulations to notes and show changes in intensity.

**What you get**　Return a candidate with updated note markings and hairpins while preserving playback notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace dynamics, articulations and hairpins by note ID without changing playback notes.

~~~python
stage_notation_marks(source: bytes | bytearray, marks: Sequence[tuple[str, str]], hairpins: Sequence[tuple[str, str, str]]) -> ByteSequence
~~~

**Call** `stage_notation_marks(source, marks, hairpins)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1324) · [Operation contract](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.py#L86)

## stage_notation_melody

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_melody) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_melody) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_melody)

**When to use**　Enter a melody that crosses barlines and save both its performance and notation.

**What you get**　Adds rests and ties per voice and records the upper and lower voices on the same staff in separate tracks. Each voice can specify chords of up to eight notes, single and double dots, and triplets or quintuplets per beat.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets.

~~~python
stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement], source: bytes | bytearray | None=None, *, allow_chords: bool=False, lower_voice: Sequence[CoreNotePlacement] | None=None, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**Call** `stage_notation_melody(measure_count, notes, source, allow_chords=allow_chords, lower_voice=lower_voice, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1234) · [Operation contract](../../API_REFERENCE.md#native-melody-editing) · [Usage example](../../../../../../examples/sdk/notation-melody/edit.py#L16)

## stage_notation_multi_measure_rests

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_multi_measure_rests) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_multi_measure_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_multi_measure_rests)

**When to use**　Group consecutive silent measures into one multi-measure rest.

**What you get**　Return a candidate score with rest display ranges, preserving measures and playback positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace multi-measure rest display ranges without removing measures or changing playback.

~~~python
stage_notation_multi_measure_rests(source: bytes | bytearray, ranges: Sequence[tuple[int, int]]) -> ByteSequence
~~~

**Call** `stage_notation_multi_measure_rests(source, ranges)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1378) · [Operation contract](../../API_REFERENCE.md#multi-measure-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.py#L85)

## stage_notation_phrasing

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_phrasing) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_phrasing) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_phrasing)

**When to use**　Shape phrases with slurs and add trills or fermatas.

**What you get**　Return a candidate with updated slurs, ornaments and pauses while preserving dynamics and playback notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes.

~~~python
stage_notation_phrasing(source: bytes | bytearray, symbols: Sequence[tuple[str, str]], slurs: Sequence[tuple[str, str, str, str]]) -> ByteSequence
~~~

**Call** `stage_notation_phrasing(source, symbols, slurs)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1333) · [Operation contract](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [Usage example](../../../../../../examples/sdk/notation-melody/phrasing.py#L17)

## stage_notation_repeats

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_repeats) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_repeats) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_repeats)

**When to use**　Write repeats and first and second endings and play them in order.

**What you get**　Return a score candidate with updated repeats and finite playback order without duplicating the source notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump.

~~~python
stage_notation_repeats(source: bytes | bytearray, repeats: Sequence[tuple[int, int, int] | tuple[int, int, int, int, int]]) -> ByteSequence
~~~

**Call** `stage_notation_repeats(source, repeats)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1303) · [Operation contract](../../API_REFERENCE.md#repeats-and-alternate-endings) · [Usage example](../../../../../../examples/sdk/notation-melody/repeats.py#L17)

## stage_notation_rests

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_rests) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_rests)

**When to use**　Split or combine rests in each voice.

**What you get**　Return a candidate score with rests at the chosen positions and durations while preserving playback notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace written rest groups without changing playback notes.

~~~python
stage_notation_rests(source: bytes | bytearray, rests: Sequence[tuple[str, int, int, int]]) -> ByteSequence
~~~

**Call** `stage_notation_rests(source, rests)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1370) · [Operation contract](../../API_REFERENCE.md#musicxml-interchange-documented-develop-profile) · [Usage example](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L31)

## stage_notation_spelling

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_spelling) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_spelling) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_spelling)

**When to use**　Edit the key signature and note spelling in each measure while preserving playback.

**What you get**　Calculates accidentals for each staff from the key signature and requested pitch spellings, and returns an editable score candidate.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace printed key signatures and pitch spellings without changing any playback note.

~~~python
stage_notation_spelling(source: bytes | bytearray, keys: Sequence[tuple[int, int]], names: Sequence[tuple[str, str]]) -> ByteSequence
~~~

**Call** `stage_notation_spelling(source, keys, names)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1259) · [Operation contract](../../API_REFERENCE.md#key-signatures-and-spelling) · [Usage example](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L228)

## stage_notation_splits

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_splits) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_splits) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_splits)

**When to use**　Split and tie written notes while preserving playback.

**What you get**　Return a candidate score with notes or chords split and tied at the selected positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace manual notation splits while keeping each playback note intact.

~~~python
stage_notation_splits(source: bytes | bytearray, splits: Sequence[tuple[str, int]]) -> ByteSequence
~~~

**Call** `stage_notation_splits(source, splits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1361) · [Operation contract](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [Usage example](../../../../../../examples/sdk/notation-melody/move_staff.py#L510)

## stage_notation_transposition

[JA](../../../../ja/sdk/reference/python/score.md#stage_notation_transposition) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_transposition) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_transposition)

**When to use**　Create a part for a transposing instrument while preserving the sounding pitches in playback.

**What you get**　Sets the written-to-sounding interval and returns a score candidate with updated notation, including key signatures and tied notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged.

~~~python
stage_notation_transposition(source: bytes | bytearray, diatonic: int, chromatic: int, octave_change: int=0) -> ByteSequence
~~~

**Call** `stage_notation_transposition(source, diatonic, chromatic, octave_change)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1267) · [Operation contract](../../API_REFERENCE.md#transposing-instruments) · [Usage example](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L278)

## stage_piano_score

[JA](../../../../ja/sdk/reference/python/score.md#stage_piano_score) · [ES](../../../../es/sdk/reference/python/score.md#stage_piano_score) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_piano_score)

**When to use**　Enter both piano hands on the grand staff and move notes to another staff while keeping the same playing hand.

**What you get**　Combines treble and bass staves in one part and returns a score candidate with only the display staff changed for the selected notes. Each hand can use single and double dots and different tuplets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets.

~~~python
stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement], cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None=None, *, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**Call** `stage_piano_score(measure_count, right, left, cross_staff_note_ids, source, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1244) · [Operation contract](../../API_REFERENCE.md#piano-grand-staff) · [Usage example](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py#L22)

## TransportBlock

[JA](../../../../ja/sdk/reference/python/score.md#transportblock) · [ES](../../../../es/sdk/reference/python/score.md#transportblock) · [ZH](../../../../zh/sdk/reference/python/score.md#transportblock)

**When to use**　I want to receive the processing result of the playback block.

**What you get**　You can check the number of reading sections and silent frames, and the following playback status.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Playback spans (start frame, frame count), then silence and the next state.

~~~python
TransportBlock
~~~

**Public members**

| Declaration | Description |
|---|---|
| `spans: tuple[tuple[int, int], ...]` | — |
| `silence_frames: int` | — |
| `next_frame: int` | — |
| `playing: bool` | — |

**Used by** [plan_transport_block](score.md#plan_transport_block)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_core_transport.py#L9) · [Operation contract](../../API_REFERENCE.md#plan-a-playback-frame-block)

## validate_candidate_core_take_groups

[JA](../../../../ja/sdk/reference/python/score.md#validate_candidate_core_take_groups) · [ES](../../../../es/sdk/reference/python/score.md#validate_candidate_core_take_groups) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_candidate_core_take_groups)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

~~~python
validate_candidate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**Call** `validate_candidate_core_take_groups(source, max_byte_length, max_checks)`

**Returns** `CoreTakeGroupInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1617) · [Operation contract](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Usage example](../../../../../../examples/sdk/tool-session/session.py#L76)

## validate_core_interchange

[JA](../../../../ja/sdk/reference/python/score.md#validate_core_interchange) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_interchange) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_interchange)

**When to use**　Inspect external source material and its targets in a score.

**What you get**　Check original references, digests and targets to identify required resources and deferred targets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Interchange references and declared digests without opening source URIs.

~~~python
validate_core_interchange(source: bytes | bytearray, max_byte_length: int) -> CoreInterchangeInspection
~~~

**Call** `validate_core_interchange(source, max_byte_length)`

**Returns** `CoreInterchangeInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L23) · [Operation contract](../../API_REFERENCE.md#interchange元資料の参照) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1036)

## validate_core_resource_structure

[JA](../../../../ja/sdk/reference/python/score.md#validate_core_resource_structure) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_resource_structure) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_resource_structure)

**When to use**　Show where resource declarations in a standalone score are invalid.

**What you get**　Inspect the resource entries and locate structural issues using their diagnostics.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Report structural findings for the pinned Core 5.4 resource rows.

~~~python
validate_core_resource_structure(source: bytes | bytearray, max_byte_length: int) -> CoreResourceStructureInspection
~~~

**Call** `validate_core_resource_structure(source, max_byte_length)`

**Returns** `CoreResourceStructureInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L276) · [Operation contract](../../API_REFERENCE.md#core-54-資源行の構造診断) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L928)

## validate_core_song_references

[JA](../../../../ja/sdk/reference/python/score.md#validate_core_song_references) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_song_references) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_song_references)

**When to use**　Check the melody track or lyrics document referenced by a song.

**What you get**　See whether the inspected Song references resolve.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core song-to-melody and song-to-lyric-document references.

~~~python
validate_core_song_references(source: bytes | bytearray, max_byte_length: int) -> CoreSongReferenceInspection
~~~

**Call** `validate_core_song_references(source, max_byte_length)`

**Returns** `CoreSongReferenceInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L63) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../examples/sdk/inspect_ostfp.py#L23)

## validate_core_special_track_references

[JA](../../../../ja/sdk/reference/python/score.md#validate_core_special_track_references) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_special_track_references) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_special_track_references)

**When to use**　Check a specialized track's references before opening it.

**What you get**　Determine whether its voice, document or other targets resolve.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate local Special Tracks targets in a baseline Core.

~~~python
validate_core_special_track_references(source: bytes | bytearray, max_byte_length: int) -> CoreSpecialTrackReferenceInspection
~~~

**Call** `validate_core_special_track_references(source, max_byte_length)`

**Returns** `CoreSpecialTrackReferenceInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L97) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L3488)

## validate_core_take_groups

[JA](../../../../ja/sdk/reference/python/score.md#validate_core_take_groups) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_take_groups) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_take_groups)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

~~~python
validate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**Call** `validate_core_take_groups(source, max_byte_length, max_checks)`

**Returns** `CoreTakeGroupInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1611) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validate_core_vocal_references

[JA](../../../../ja/sdk/reference/python/score.md#validate_core_vocal_references) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_vocal_references) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_vocal_references)

**When to use**　Check lyrics, voices and notes before handing data to a singing application.

**What you get**　See whether the inspected vocal references match their targets in the score.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core lyric and voice references independently of Special Tracks.

~~~python
validate_core_vocal_references(source: bytes | bytearray, max_byte_length: int) -> CoreVocalReferenceInspection
~~~

**Call** `validate_core_vocal_references(source, max_byte_length)`

**Returns** `CoreVocalReferenceInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L79) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../examples/sdk/offline-singing/accent_host.py#L24)

## validate_native_ostfp_history

[JA](../../../../ja/sdk/reference/python/score.md#validate_native_ostfp_history) · [ES](../../../../es/sdk/reference/python/score.md#validate_native_ostfp_history) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_native_ostfp_history)

**When to use**　Inspect the edit history stored in a package.

**What you get**　Trace each history entry to its saved target to find inconsistencies.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate history fields against bounded members and resolved active paths.

~~~python
validate_native_ostfp_history(manifest: object, members: Mapping[str, ByteSequence], active_paths: Sequence[str]) -> NativeHistoryValidation
~~~

**Call** `validate_native_ostfp_history(manifest, members, active_paths)`

**Returns** `NativeHistoryValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L42) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
