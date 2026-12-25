# TypeScript · Read scores, notes, timing and history

[![English](../../../../../images/nav/lang-en.svg)](score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/score.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/score.md)



Read scores, notes, timing and history

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [addCoreSubtitle](#addcoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [CoreInspection](#coreinspection) | Display a score's basic information while retaining its original bytes. | Read a supported Core score's title, version, PPQ and unmodified byte sequence. |
| [CoreLyricWindow](#corelyricwindow) | Send a selected vocal passage to another editor with its lyrics. | Read the notes, including those with no lyrics, the alignment groups and a lookup from unit ID to text. |
| [CoreNotePlacement](#corenoteplacement) | Specify a pitch and song-wide start and end positions | Pass a MIDI pitch, an integer Source Tick range and a Note ID. |
| [CoreNotePlacementOptions](#corenoteplacementoptions) | Specify the destination Clip and the reviewed source | Pass the target IDs, original SHA-256 and processing bounds. |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [CoreTitleEditPreview](#coretitleeditpreview) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [CoreVisitNote](#corevisitnote) | Distinguish repeated appearances of one written note. | Use Visit ID and playback position for each occurrence. Trace its source clip, note ID and original interval through the note. |
| [CoreWindowAlignment](#corewindowalignment) | Show where a singer sustains one syllable across several notes. | Read the original lists of note and lyric-unit IDs, including notes outside the window, and the voice ID when present. |
| [CoreWindowMidiEvent](#corewindowmidievent) | Inspect simultaneous messages by type, authored channel and target note. | Read the source tick, clip offset, raw fields for the message type and any authored channel, order and target note ID. |
| [CoreWindowNote](#corewindownote) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [CoreWindowPhoneme](#corewindowphoneme) | Pass a timed phoneme to another editor without guessing its pronunciation. | Inspect the symbol and alphabet alongside the unit ID, optional note ID, timing and authored tie order. |
| [DraftTimeCoordinate](#drafttimecoordinate) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [evaluateDraftCoreTimeMap](#evaluatedraftcoretimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [evaluateDraftOstfpTimeMap](#evaluatedraftostfptimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [exportNotationMultiMeasureRests](#exportnotationmultimeasurerests) | Check rest grouping before export | Return a migrated score and withhold lossy output until approved. |
| [inspectCore](#inspectcore) | Display a score's basic information while retaining its original bytes. | Read a supported Core score's title, version, PPQ and unmodified byte sequence. |
| [inspectCoreMigrationSource](#inspectcoremigrationsource) | Find blockers before migrating an older score. | Inspect the original, its version, declared assets and migration blockers. |
| [inspectNativeCoreCandidate](#inspectnativecorecandidate) | Open a standalone score specifically as Core 6.0.0. | Inspect the header and supported scope, and retrieve the original bytes and basic information. |
| [inspectNativeCoreDraft](#inspectnativecoredraft) | Open an early experimental Core document. | Use the reader for the draft identifier to obtain the original bytes and a score overview. |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [previewCoreSubtitleAddition](#previewcoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewCoreSubtitleEdit](#previewcoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewCoreSubtitleRemoval](#previewcoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewCoreTitleEdit](#previewcoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [readCoreLyricWindow](#readcorelyricwindow) | Display the selected track’s lyrics alongside its notes in a vocal editor. | Find overlapping notes and follow the original IDs to see which notes share a syllable. |
| [readCoreMidiEventWindow](#readcoremidieventwindow) | Show CC, aftertouch and bend points for a selected clip in a controller lane. | Read each saved MIDI value and its original position within the selected passage. |
| [readCoreNoteWindow](#readcorenotewindow) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [readCorePhonemeWindow](#readcorephonemewindow) | Show where a singer starts a consonant before the note. | Get each written phoneme with its complete score interval, clip offset and lyric unit. |
| [readCoreVisitNoteWindow](#readcorevisitnotewindow) | Show the notes selected on each pass through a repeated bar. | For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts. |
| [readNotationMultiMeasureRests](#readnotationmultimeasurerests) | Get multi-measure rest ranges for display | Return the start and exclusive end of each multi-measure rest in written order. |
| [removeCoreSubtitle](#removecoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [replaceCandidateCoreTitle](#replacecandidatecoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceCoreSubtitle](#replacecoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceCoreTitle](#replacecoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [setCandidateCoreSubtitle](#setcandidatecoresubtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [stageCoreNotePlacements](#stagecorenoteplacements) | Stage reviewed pitches and times in an empty melodic Clip | Verify the destination and original bytes, reject overlaps and return a candidate with only the Note array changed. |
| [stageNotationBeams](#stagenotationbeams) | Group beams by beat and split them before selected notes | Records beams and partial beams per voice and returns a score candidate with playback preserved. |
| [stageNotationCourtesyAccidentals](#stagenotationcourtesyaccidentals) | Add courtesy accidentals to principal or grace notes | Return a candidate score with courtesy signs in the selected enclosures while preserving pitch. |
| [stageNotationEnding](#stagenotationending) | Shorten the last measure to complement a pickup and add a final barline | Return a candidate with the final measure, right barline, clip ends and song end updated while keeping playback notes intact. |
| [stageNotationGraceNotes](#stagenotationgracenotes) | Place grace notes before or after a note and choose their slash and displayed value | Return a candidate score with ordered grace notes, preserving principal note timing and duration. |
| [stageNotationJump](#stagenotationjump) | Return to the beginning or Segno, then stop at Fine or continue to the Coda | Return a candidate with D.C. or D.S. directions, targets and an updated finite order including repeats. |
| [stageNotationMarks](#stagenotationmarks) | Attach dynamics and articulations to notes and show changes in intensity | Return a candidate with updated note markings and hairpins while preserving playback notes. |
| [stageNotationMelody](#stagenotationmelody) | Enter a melody that crosses barlines and save both its performance and notation | Adds rests and ties per voice and records the upper and lower voices on the same staff in separate tracks. Each voice can specify chords of up to eight notes, single and double dots, and triplets or quintuplets per beat. |
| [stageNotationMultiMeasureRests](#stagenotationmultimeasurerests) | Group consecutive silent measures into one multi-measure rest | Return a candidate score with rest display ranges, preserving measures and playback positions. |
| [stageNotationPhrasing](#stagenotationphrasing) | Shape phrases with slurs and add trills or fermatas | Return a candidate with updated slurs, ornaments and pauses while preserving dynamics and playback notes. |
| [stageNotationRepeats](#stagenotationrepeats) | Write repeats and first and second endings and play them in order | Return a score candidate with updated repeats and finite playback order without duplicating the source notes. |
| [stageNotationRests](#stagenotationrests) | Split or combine rests in each voice | Return a candidate score with rests at the chosen positions and durations while preserving playback notes. |
| [stageNotationSpelling](#stagenotationspelling) | Edit the key signature and note spelling in each measure while preserving playback | Calculates accidentals for each staff from the key signature and requested pitch spellings, and returns an editable score candidate. |
| [stageNotationSplits](#stagenotationsplits) | Split and tie written notes while preserving playback | Return a candidate score with notes or chords split and tied at the selected positions. |
| [stageNotationTransposition](#stagenotationtransposition) | Create a part for a transposing instrument while preserving the sounding pitches in playback | Sets the written-to-sounding interval and returns a score candidate with updated notation, including key signatures and tied notes. |
| [stagePianoScore](#stagepianoscore) | Enter both piano hands on the grand staff and move notes to another staff while keeping the same playing hand | Combines treble and bass staves in one part and returns a score candidate with only the display staff changed for the selected notes. Each hand can use single and double dots and different tuplets. |
| [validateCandidateCoreTakeGroups](#validatecandidatecoretakegroups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validateCoreInterchange](#validatecoreinterchange) | Inspect external source material and its targets in a score. | Check original references, digests and targets to identify required resources and deferred targets. |
| [validateCoreResourceStructure](#validatecoreresourcestructure) | Show where resource declarations in a standalone score are invalid. | Inspect the resource entries and locate structural issues using their diagnostics. |
| [validateCoreSongReferences](#validatecoresongreferences) | Check the melody track or lyrics document referenced by a song. | See whether the inspected Song references resolve. |
| [validateCoreSpecialTrackReferences](#validatecorespecialtrackreferences) | Check a specialized track's references before opening it. | Determine whether its voice, document or other targets resolve. |
| [validateCoreTakeGroups](#validatecoretakegroups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validateCoreVocalReferences](#validatecorevocalreferences) | Check lyrics, voices and notes before handing data to a singing application. | See whether the inspected vocal references match their targets in the score. |
| [validateNativeOstfpHistory](#validatenativeostfphistory) | Inspect the edit history stored in a package. | Trace each history entry to its saved target to find inconsistencies. |

## addCoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/score.md#addcoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#addcoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#addcoresubtitle)

**When to use**　Add a subtitle to a score that has none.

**What you get**　Get the bytes of the score or project with the subtitle added.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Insert an original-language subtitle when the field is absent.

~~~typescript
addCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number): Promise<ByteSequence>
~~~

**Call** `await addCoreSubtitle(source, expected, subtitle, maxByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L270) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

[JA](../../../../ja/sdk/reference/typescript/score.md#coreinspection) · [ES](../../../../es/sdk/reference/typescript/score.md#coreinspection) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coreinspection)

**When to use**　Display a score's basic information while retaining its original bytes.

**What you get**　Read a supported Core score's title, version, PPQ and unmodified byte sequence.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
CoreInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `format: "OSTF"` | — |
| `version: Version` | — |
| `title: string` | — |
| `ppq: number` | — |

**Used by** [inspectCore](score.md#inspectcore) · [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) · [inspectNativeCoreDraft](score.md#inspectnativecoredraft) · [materializeBassCandidate](generation.md#materializebasscandidate) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate)

[Declaration](../../../../../../sdk/typescript/src/core.ts#L16) · [Operation contract](../../API_REFERENCE.md#open-a-score-or-project)

## CoreLyricWindow

[JA](../../../../ja/sdk/reference/typescript/score.md#corelyricwindow) · [ES](../../../../es/sdk/reference/typescript/score.md#corelyricwindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corelyricwindow)

**When to use**　Send a selected vocal passage to another editor with its lyrics.

**What you get**　Read the notes, including those with no lyrics, the alignment groups and a lookup from unit ID to text.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Selected gates, the full lyric groups touching them and the text of their authored units.

~~~typescript
CoreLyricWindow
~~~

**Public members**

| Declaration | Description |
|---|---|
| `notes: readonly CoreWindowNote[]` | — |
| `alignments: readonly CoreWindowAlignment[]` | — |
| `unitText: Readonly<Record<string, string>>` | — |

**Used by** [readCoreLyricWindow](score.md#readcorelyricwindow)

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1804)

## CoreNotePlacement

[JA](../../../../ja/sdk/reference/typescript/score.md#corenoteplacement) · [ES](../../../../es/sdk/reference/typescript/score.md#corenoteplacement) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corenoteplacement)

**When to use**　Specify a pitch and song-wide start and end positions.

**What you get**　Pass a MIDI pitch, an integer Source Tick range and a Note ID.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

A pitched Note with caller-assigned ID and integer Source Tick boundaries.

~~~typescript
CoreNotePlacement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `endTickExclusive: number` | — |
| `pitch: number` | — |

**Used by** [stageCoreNotePlacements](score.md#stagecorenoteplacements) · [stageNotationMelody](score.md#stagenotationmelody) · [stagePianoScore](score.md#stagepianoscore)

[Declaration](../../../../../../sdk/typescript/src/note-staging.ts#L7) · [Operation contract](../../API_REFERENCE.md#native-melody-editing)

## CoreNotePlacementOptions

[JA](../../../../ja/sdk/reference/typescript/score.md#corenoteplacementoptions) · [ES](../../../../es/sdk/reference/typescript/score.md#corenoteplacementoptions) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corenoteplacementoptions)

**When to use**　Specify the destination Clip and the reviewed source.

**What you get**　Pass the target IDs, original SHA-256 and processing bounds.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Select an existing Clip and bind the edit to the exact reviewed Core bytes.

~~~typescript
CoreNotePlacementOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `expectedSha256: string` | — |
| `maxInputBytes: number` | — |
| `maxChecks: number` | — |

**Used by** [stageCoreNotePlacements](score.md#stagecorenoteplacements)

[Declaration](../../../../../../sdk/typescript/src/note-staging.ts#L15)

## CoreSubtitleEditPreview

[JA](../../../../ja/sdk/reference/typescript/score.md#coresubtitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/score.md#coresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coresubtitleeditpreview)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
CoreSubtitleEditPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `originalIdentity: Readonly<ArtifactIdentity>` | — |
| `resultIdentity: Readonly<ArtifactIdentity>` | — |
| `previousSubtitle: string` | — |
| `nextSubtitle: string` | — |
| `changedPointers: readonly "/song/subtitle"[]` | — |

**Used by** [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit)

[Declaration](../../../../../../sdk/typescript/src/core.ts#L208)

## CoreSubtitlePresenceEditPreview

[JA](../../../../ja/sdk/reference/typescript/score.md#coresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/typescript/score.md#coresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coresubtitlepresenceeditpreview)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
CoreSubtitlePresenceEditPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `previousSubtitle: string \| null` | — |
| `nextSubtitle: string \| null` | — |

**Used by** [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) · [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval)

[Declaration](../../../../../../sdk/typescript/src/core.ts#L216)

## CoreTakeGroupDiagnostic

[JA](../../../../ja/sdk/reference/typescript/score.md#coretakegroupdiagnostic) · [ES](../../../../es/sdk/reference/typescript/score.md#coretakegroupdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coretakegroupdiagnostic)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
CoreTakeGroupDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: "invalid-id" \| "duplicate-id" \| "unresolved-track" \| "unresolved-active-comp" \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: string` | — |

**Used by** [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) · [validateCoreTakeGroups](score.md#validatecoretakegroups)

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1325)

## CoreTitleEditPreview

[JA](../../../../ja/sdk/reference/typescript/score.md#coretitleeditpreview) · [ES](../../../../es/sdk/reference/typescript/score.md#coretitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/score.md#coretitleeditpreview)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
CoreTitleEditPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `originalIdentity: Readonly<ArtifactIdentity>` | — |
| `resultIdentity: Readonly<ArtifactIdentity>` | — |
| `previousTitle: string` | — |
| `nextTitle: string` | — |
| `changedPointers: readonly "/song/title"[]` | — |

**Used by** [previewCoreTitleEdit](score.md#previewcoretitleedit)

[Declaration](../../../../../../sdk/typescript/src/core.ts#L149)

## CoreVisitNote

[JA](../../../../ja/sdk/reference/typescript/score.md#corevisitnote) · [ES](../../../../es/sdk/reference/typescript/score.md#corevisitnote) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corevisitnote)

**When to use**　Distinguish repeated occurrences of the same source note in a piano roll.

**What you get**　Use Visit ID and playback position for each occurrence. Trace its source clip, note ID and original interval through the note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![The second time I'm going to play with two track games.](../../../../../../sdk/reference/music/visit-parts.svg)

The first pass includes both rhythm notes. On the second pass the rhythm part rests and only the melody remains.

An authored note occurrence in one finite Visit. The source note keeps its full gate.

~~~typescript
CoreVisitNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `visitId: string` | — |
| `note: CoreWindowNote` | — |
| `performanceStartTick: number` | — |
| `performanceEndTick: number` | — |

**Used by** [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow)

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1707) · [Operation contract](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowAlignment

[JA](../../../../ja/sdk/reference/typescript/score.md#corewindowalignment) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindowalignment) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindowalignment)

**When to use**　Show where a singer sustains one syllable across several notes.

**What you get**　Read the original lists of note and lyric-unit IDs, including notes outside the window, and the voice ID when present.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![One syllable across two notes](../../../../../../sdk/reference/music/lyric-window.svg)

D4 and F4 share “Ah”. E4 is unassigned.

An authored many-to-many lyric link. IDs retain their full stored order even at a window boundary.

~~~typescript
CoreWindowAlignment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `unitIds: readonly string[]` | — |
| `noteIds: readonly string[]` | — |
| `voiceId?: string` | — |

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1796)

## CoreWindowMidiEvent

[JA](../../../../ja/sdk/reference/typescript/score.md#corewindowmidievent) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindowmidievent) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindowmidievent)

**When to use**　Inspect simultaneous messages by type, authored channel and target note.

**What you get**　Read the source tick, clip offset, raw fields for the message type and any authored channel, order and target note ID.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![MIDI messages on a held D4](../../../../../../sdk/reference/music/midi-messages.svg)

The attack velocity is 80. During the note, CC11 rises from 48 to 96, channel and key pressure are applied, and bend returns from 10240 to its center of 8192.

A point on the score and the MIDI data an editor can display at that point.

~~~typescript
type CoreWindowMidiEvent = { readonly id: string; readonly clipOffsetTick: number; readonly startTick: number; readonly order?: number; readonly channel?: number; } & ( | { readonly type: "controlChange"; readonly controller: number; readonly value: number; readonly targetNoteId?: string } | { readonly type: "channelMode"; readonly controller: number; readonly value: number } | { readonly type: "programChange"; readonly program: number } | { readonly type: "pitchBend"; readonly value14: number; readonly targetNoteId?: string } | { readonly type: "channelPressure"; readonly value: number; readonly targetNoteId?: string } | { readonly type: "polyPressure"; readonly pitch: number; readonly value: number; readonly targetNoteId?: string } )
~~~

**Used by** [readCoreMidiEventWindow](score.md#readcoremidieventwindow)

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1925)

## CoreWindowNote

[JA](../../../../ja/sdk/reference/typescript/score.md#corewindownote) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindownote) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindownote)

**When to use**　Draw the notes sounding in a piano-roll selection from a saved take.

**What you get**　Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
CoreWindowNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `id: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `pitch?: number` | — |
| `soundSlotId?: string` | — |
| `velocity?: number` | — |
| `probability: number` | — |

**Used by** [readCoreNoteWindow](score.md#readcorenotewindow)

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1608) · [Operation contract](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

[JA](../../../../ja/sdk/reference/typescript/score.md#corewindowphoneme) · [ES](../../../../es/sdk/reference/typescript/score.md#corewindowphoneme) · [ZH](../../../../zh/sdk/reference/typescript/score.md#corewindowphoneme)

**When to use**　Pass a timed phoneme to another editor without guessing its pronunciation.

**What you get**　Inspect the symbol and alphabet alongside the unit ID, optional note ID, timing and authored tie order.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Read the consonant before a note](../../../../../../sdk/reference/music/phoneme-window.svg)

A singer starts the s of “Sa” before the chorus downbeat. The clip starts at tick 3840. The written s starts 120 ticks earlier, at 3720, and ends at 3880. The vowel a follows from 3880 to 4440.

A written phoneme gate with its original clip offset and complete interval on the score.

~~~typescript
CoreWindowPhoneme
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `unitId: string` | — |
| `noteId?: string` | — |
| `alphabet: "ipa" \| "xsampa" \| "arpabet" \| "other"` | — |
| `namespace?: string` | — |
| `symbol: string` | — |
| `clipOffsetTick: number` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `order?: number` | — |

**Used by** [readCorePhonemeWindow](score.md#readcorephonemewindow)

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1853)

## DraftTimeCoordinate

[JA](../../../../ja/sdk/reference/typescript/score.md#drafttimecoordinate) · [ES](../../../../es/sdk/reference/typescript/score.md#drafttimecoordinate) · [ZH](../../../../zh/sdk/reference/typescript/score.md#drafttimecoordinate)

**When to use**　Convert a position in a draft score or project to another clock.

**What you get**　Evaluate the stored time map. Select the entry point for a standalone score or a package.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftTimeCoordinate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `numerator: number` | — |
| `denominator: number` | — |

**Used by** [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) · [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap)

[Declaration](../../../../../../sdk/typescript/src/native-time-map.ts#L9)

## evaluateDraftCoreTimeMap

[JA](../../../../ja/sdk/reference/typescript/score.md#evaluatedraftcoretimemap) · [ES](../../../../es/sdk/reference/typescript/score.md#evaluatedraftcoretimemap) · [ZH](../../../../zh/sdk/reference/typescript/score.md#evaluatedraftcoretimemap)

**When to use**　Convert a position in a draft score or project to another clock.

**What you get**　Evaluate the stored time map. Select the entry point for a standalone score or a package.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Evaluate a verified standalone draft Score's non-audio map.

~~~typescript
evaluateDraftCoreTimeMap(source: Uint8Array, maxByteLength: number, mapId: string, input: DraftTimeCoordinate): Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>
~~~

**Call** `evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)`

**Returns** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[Declaration](../../../../../../sdk/typescript/src/native-time-map.ts#L52) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4410)

## evaluateDraftOstfpTimeMap

[JA](../../../../ja/sdk/reference/typescript/score.md#evaluatedraftostfptimemap) · [ES](../../../../es/sdk/reference/typescript/score.md#evaluatedraftostfptimemap) · [ZH](../../../../zh/sdk/reference/typescript/score.md#evaluatedraftostfptimemap)

**When to use**　Convert a position in a draft score or project to another clock.

**What you get**　Evaluate the stored time map. Select the entry point for a standalone score or a package.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Evaluate a map with the package's verified Production ownership context.

~~~typescript
evaluateDraftOstfpTimeMap(source: Uint8Array, limits: OstfpLimits, mapId: string, input: DraftTimeCoordinate): Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>
~~~

**Call** `await evaluateDraftOstfpTimeMap(source, limits, mapId, input)`

**Returns** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-time-map.ts#L57) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4450)

## exportNotationMultiMeasureRests

[JA](../../../../ja/sdk/reference/typescript/score.md#exportnotationmultimeasurerests) · [ES](../../../../es/sdk/reference/typescript/score.md#exportnotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#exportnotationmultimeasurerests)

**When to use**　Check rest grouping before export.

**What you get**　Return a migrated score and withhold lossy output until approved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Export multi-measure rests for a selected edition and report display loss.

~~~typescript
exportNotationMultiMeasureRests(source: Uint8Array, target: "d6-113" | "ostf-6.0.0", allowDisplayLoss = false): readonly [ByteSequence | null, readonly string[]]
~~~

**Call** `exportNotationMultiMeasureRests(source, target, allowDisplayLoss)`

**Returns** `readonly [ByteSequence | null, readonly string[]]`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1271) · [Operation contract](../../API_REFERENCE.md#multi-measure-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/multi-rests.mjs#L18)

## inspectCore

[JA](../../../../ja/sdk/reference/typescript/score.md#inspectcore) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectcore) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectcore)

**When to use**　Display a score's basic information while retaining its original bytes.

**What you get**　Read a supported Core score's title, version, PPQ and unmodified byte sequence.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect Core metadata and retain exact bytes. Throws on failure of the bounded checks.

~~~typescript
inspectCore(source: Uint8Array, maxByteLength: number): CoreInspection
~~~

**Call** `inspectCore(source, maxByteLength)`

**Returns** `CoreInspection`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L25) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

[JA](../../../../ja/sdk/reference/typescript/score.md#inspectcoremigrationsource) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectcoremigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectcoremigrationsource)

**When to use**　Find blockers before migrating an older score.

**What you get**　Inspect the original, its version, declared assets and migration blockers.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preserve standalone Core bytes and inspect version, resources and supported references.

~~~typescript
inspectCoreMigrationSource(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**Call** `await inspectCoreMigrationSource(source, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L618) · [Operation contract](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L833)

## inspectNativeCoreCandidate

[JA](../../../../ja/sdk/reference/typescript/score.md#inspectnativecorecandidate) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectnativecorecandidate) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectnativecorecandidate)

**When to use**　Open a standalone score specifically as Core 6.0.0.

**What you get**　Inspect the header and supported scope, and retrieve the original bytes and basic information.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

~~~typescript
inspectNativeCoreCandidate(source: Uint8Array, maxByteLength: number): CoreInspection<"6.0.0">
~~~

**Call** `inspectNativeCoreCandidate(source, maxByteLength)`

**Returns** `CoreInspection<"6.0.0">`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L163) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Usage example](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

[JA](../../../../ja/sdk/reference/typescript/score.md#inspectnativecoredraft) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectnativecoredraft) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectnativecoredraft)

**When to use**　Open an early experimental Core document.

**What you get**　Use the reader for the draft identifier to obtain the original bytes and a score overview.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect draft Core metadata and Song references, retaining the exact input bytes.

~~~typescript
inspectNativeCoreDraft(source: Uint8Array, maxByteLength: number): CoreInspection<"6.0.0-draft.1">
~~~

**Call** `inspectNativeCoreDraft(source, maxByteLength)`

**Returns** `CoreInspection<"6.0.0-draft.1">`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L159) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4367)

## inspectSuppliedCoreResource

[JA](../../../../ja/sdk/reference/typescript/score.md#inspectsuppliedcoreresource) · [ES](../../../../es/sdk/reference/typescript/score.md#inspectsuppliedcoreresource) · [ZH](../../../../zh/sdk/reference/typescript/score.md#inspectsuppliedcoreresource)

**When to use**　Check a received file against a standalone score resource by ID.

**What you get**　Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Compare two WAV files of the same length](../../../../../images/workshop/recording-identity.svg)

Both Daybreak takes run for 15 seconds. The fourth bar differs, and only the original matches the saved digest.

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~typescript
inspectSuppliedCoreResource(source: Uint8Array, resourceId: string, supplied: Uint8Array, maxScoreBytes: number, maxResourceBytes: number): Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>
~~~

**Call** `await inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)`

**Returns** `Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L208) · [Operation contract](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Usage example](../../../../../../examples/sdk/workshop/inspect-resource.mjs#L6)

## previewCoreSubtitleAddition

[JA](../../../../ja/sdk/reference/typescript/score.md#previewcoresubtitleaddition) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoresubtitleaddition)

**When to use**　Preview adding a subtitle to a song that has none.

**What you get**　Get a preview that can be compared with the original identity.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview insertion of a missing subtitle.

~~~typescript
previewCoreSubtitleAddition(source: Uint8Array, subtitle: string, maxByteLength: number): Promise<Readonly<CoreSubtitlePresenceEditPreview>>
~~~

**Call** `await previewCoreSubtitleAddition(source, subtitle, maxByteLength)`

**Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L229) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

[JA](../../../../ja/sdk/reference/typescript/score.md#previewcoresubtitleedit) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoresubtitleedit) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoresubtitleedit)

**When to use**　Preview replacing an existing subtitle.

**What you get**　Compare the original score with the preview of the replacement.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview replacement of an existing standalone Core subtitle.

~~~typescript
previewCoreSubtitleEdit(source: Uint8Array, subtitle: string, maxByteLength: number): Promise<Readonly<CoreSubtitleEditPreview>>
~~~

**Call** `await previewCoreSubtitleEdit(source, subtitle, maxByteLength)`

**Returns** `Promise<Readonly<CoreSubtitleEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L222) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

[JA](../../../../ja/sdk/reference/typescript/score.md#previewcoresubtitleremoval) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoresubtitleremoval)

**When to use**　Preview adding or removing the score subtitle.

**What you get**　Compare the field before and after the proposed change.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview deletion of an existing subtitle.

~~~typescript
previewCoreSubtitleRemoval(source: Uint8Array, maxByteLength: number): Promise<Readonly<CoreSubtitlePresenceEditPreview>>
~~~

**Call** `await previewCoreSubtitleRemoval(source, maxByteLength)`

**Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L237) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

[JA](../../../../ja/sdk/reference/typescript/score.md#previewcoretitleedit) · [ES](../../../../es/sdk/reference/typescript/score.md#previewcoretitleedit) · [ZH](../../../../zh/sdk/reference/typescript/score.md#previewcoretitleedit)

**When to use**　Preview a title change before committing the edit.

**What you get**　Compare the before and after identities. For a package, also check the impact on related documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview the exact standalone Core bytes that a title edit would produce.

~~~typescript
previewCoreTitleEdit(source: Uint8Array, title: string, maxByteLength: number): Promise<Readonly<CoreTitleEditPreview>>
~~~

**Call** `await previewCoreTitleEdit(source, title, maxByteLength)`

**Returns** `Promise<Readonly<CoreTitleEditPreview>>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L158) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreLyricWindow

[JA](../../../../ja/sdk/reference/typescript/score.md#readcorelyricwindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorelyricwindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorelyricwindow)

**When to use**　Display the selected track’s lyrics alongside its notes in a vocal editor.

**What you get**　Find overlapping notes and follow the original IDs to see which notes share a syllable.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![One syllable across two notes](../../../../../../sdk/reference/music/lyric-window.svg)

D4 and F4 share “Ah”. E4 is unassigned.

Read saved note gates and lyric groups for one track and a half-open interval on the source clock.

~~~typescript
readCoreLyricWindow(source: Uint8Array, trackId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreLyricWindow
~~~

**Call** `readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)`

**Returns** `CoreLyricWindow`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1811) · [Operation contract](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [Usage example](../../../../../../examples/sdk/daw-extensions/read-sync.mjs#L17)

## readCoreMidiEventWindow

[JA](../../../../ja/sdk/reference/typescript/score.md#readcoremidieventwindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcoremidieventwindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcoremidieventwindow)

**When to use**　Show CC, aftertouch and bend points for a selected clip in a controller lane.

**What you get**　Read each saved MIDI value and its original position within the selected passage.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![MIDI messages on a held D4](../../../../../../sdk/reference/music/midi-messages.svg)

The attack velocity is 80. During the note, CC11 rises from 48 to 96, channel and key pressure are applied, and bend returns from 10240 to its center of 8192.

Read saved MIDI control messages in one clip at source positions in [startTick, endTick).

~~~typescript
readCoreMidiEventWindow(source: Uint8Array, trackId: string, clipId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowMidiEvent[]
~~~

**Call** `readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)`

**Returns** `CoreWindowMidiEvent[]`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1941) · [Operation contract](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L23)

## readCoreNoteWindow

[JA](../../../../ja/sdk/reference/typescript/score.md#readcorenotewindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorenotewindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorenotewindow)

**When to use**　Draw the notes sounding in a piano-roll selection from a saved take.

**What you get**　Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Meloody and percussion in the selection range of piano roll](../../../../../images/workshop/core-note-window.svg)

The shaded area selects ticks 360–600. For a note that starts before tick 360 and continues into the selection, you still receive its original start and duration.

Read eligible saved Score notes on the source clock, in track/clip/note order.

~~~typescript
readCoreNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number, trackId: string | null = null, clipId: string | null = null): CoreWindowNote[]
~~~

**Call** `readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)`

**Returns** `CoreWindowNote[]`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1621) · [Operation contract](../../API_REFERENCE.md#read-a-core-note-window) · [Usage example](../../../../../../examples/sdk/core-note-window/read.mjs#L4)

## readCorePhonemeWindow

[JA](../../../../ja/sdk/reference/typescript/score.md#readcorephonemewindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorephonemewindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorephonemewindow)

**When to use**　Show where a singer starts a consonant before the note.

**What you get**　Get each written phoneme with its complete score interval, clip offset and lyric unit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Read the consonant before a note](../../../../../../sdk/reference/music/phoneme-window.svg)

A singer starts the s of “Sa” before the chorus downbeat. The clip starts at tick 3840. The written s starts 120 ticks earlier, at 3720, and ends at 3880. The vowel a follows from 3880 to 4440.

Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window.

~~~typescript
readCorePhonemeWindow(source: Uint8Array, voiceId: string, clipId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreWindowPhoneme[]
~~~

**Call** `readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)`

**Returns** `CoreWindowPhoneme[]`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1867) · [Operation contract](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [Usage example](../../../../../../examples/sdk/phoneme-window/read.mjs#L5)

## readCoreVisitNoteWindow

[JA](../../../../ja/sdk/reference/typescript/score.md#readcorevisitnotewindow) · [ES](../../../../es/sdk/reference/typescript/score.md#readcorevisitnotewindow) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readcorevisitnotewindow)

**When to use**　Show the chosen take's notes on the second pass through a bar.

**What you get**　For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Two games are used in take and pronunciation areas.](../../../../../../sdk/reference/music/visit-notes.svg)

At the same written position the first pass plays MIDI pitch 67 and the second plays 60 from a different take. The horizontal axis shows playback order. The second note ends at the Visit boundary.

Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan.

~~~typescript
readCoreVisitNoteWindow(source: Uint8Array, planId: string, startTick: number, endTick: number, maxInputBytes: number, maxChecks: number): CoreVisitNote[]
~~~

**Call** `readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)`

**Returns** `CoreVisitNote[]`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1715) · [Operation contract](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.mjs#L22)

## readNotationMultiMeasureRests

[JA](../../../../ja/sdk/reference/typescript/score.md#readnotationmultimeasurerests) · [ES](../../../../es/sdk/reference/typescript/score.md#readnotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#readnotationmultimeasurerests)

**When to use**　Get multi-measure rest ranges for display.

**What you get**　Return the start and exclusive end of each multi-measure rest in written order.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the validated multi-measure rest ranges for display in written order.

~~~typescript
readNotationMultiMeasureRests(source: Uint8Array, includeSuggestions = false): readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]
~~~

**Call** `readNotationMultiMeasureRests(source, includeSuggestions)`

**Returns** `readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1250) · [Operation contract](../../API_REFERENCE.md#multi-measure-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L21)

## removeCoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/score.md#removecoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#removecoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#removecoresubtitle)

**When to use**　Remove a saved subtitle.

**What you get**　Get output with the subtitle field removed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Delete an existing original-language subtitle.

~~~typescript
removeCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, maxByteLength: number): Promise<ByteSequence>
~~~

**Call** `await removeCoreSubtitle(source, expected, maxByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L277) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

[JA](../../../../ja/sdk/reference/typescript/score.md#replacecandidatecoretitle) · [ES](../../../../es/sdk/reference/typescript/score.md#replacecandidatecoretitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#replacecandidatecoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Produce a candidate Core revision with only the /song/title token changed.

~~~typescript
replaceCandidateCoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number): Promise<ByteSequence>
~~~

**Call** `await replaceCandidateCoreTitle(source, expected, title, maxByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L194) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/daw-extensions/shared-session-processes.mjs#L38)

## replaceCoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/score.md#replacecoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#replacecoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#replacecoresubtitle)

**When to use**　Correct the wording of an existing subtitle.

**What you get**　Get output containing the replacement subtitle.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace an existing original-language subtitle in standalone Core.

~~~typescript
replaceCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, maxByteLength: number): Promise<ByteSequence>
~~~

**Call** `await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L263) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

[JA](../../../../ja/sdk/reference/typescript/score.md#replacecoretitle) · [ES](../../../../es/sdk/reference/typescript/score.md#replacecoretitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#replacecoretitle)

**When to use**　Change the song title stored in a score.

**What you get**　Get the updated score in a supported format. An OSTFP package has a separate title.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Produce a standalone Core revision with only the /song/title token changed.

~~~typescript
replaceCoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, maxByteLength: number): Promise<ByteSequence>
~~~

**Call** `await replaceCoreTitle(source, expected, title, maxByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L187) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

[JA](../../../../ja/sdk/reference/typescript/score.md#setcandidatecoresubtitle) · [ES](../../../../es/sdk/reference/typescript/score.md#setcandidatecoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/score.md#setcandidatecoresubtitle)

**When to use**　Set a subtitle in a standalone 6.0 score or supported package.

**What you get**　Receive the edited output separately from the original input.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set the subtitle of a standalone candidate Core, or remove it with null.

~~~typescript
setCandidateCoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string | null, maxByteLength: number): Promise<ByteSequence>
~~~

**Call** `await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/core.ts#L201) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stageCoreNotePlacements

[JA](../../../../ja/sdk/reference/typescript/score.md#stagecorenoteplacements) · [ES](../../../../es/sdk/reference/typescript/score.md#stagecorenoteplacements) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagecorenoteplacements)

**When to use**　Stage reviewed pitches and times in an empty melodic Clip.

**What you get**　Verify the destination and original bytes, reject overlaps and return a candidate with only the Note array changed.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip.

~~~typescript
stageCoreNotePlacements(source: Uint8Array, notes: readonly CoreNotePlacement[], options: CoreNotePlacementOptions): Promise<ByteSequence>
~~~

**Call** `await stageCoreNotePlacements(source, notes, options)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/note-staging.ts#L32) · [Usage example](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L134)

## stageNotationBeams

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationbeams) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationbeams) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationbeams)

**When to use**　Group beams by beat and split them before selected notes.

**What you get**　Records beams and partial beams per voice and returns a score candidate with playback preserved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events.

~~~typescript
stageNotationBeams(source: Uint8Array, breakBefore: readonly string[] = []): ByteSequence
~~~

**Call** `stageNotationBeams(source, breakBefore)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1148) · [Operation contract](../../API_REFERENCE.md#beams-by-beat) · [Usage example](../../../../../../examples/sdk/notation-melody/beams.mjs#L11)

## stageNotationCourtesyAccidentals

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationcourtesyaccidentals) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationcourtesyaccidentals) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationcourtesyaccidentals)

**When to use**　Add courtesy accidentals to principal or grace notes.

**What you get**　Return a candidate score with courtesy signs in the selected enclosures while preserving pitch.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace courtesy accidentals on principal and grace notes without changing pitch.

~~~typescript
stageNotationCourtesyAccidentals(source: Uint8Array, courtesy: readonly ( readonly [target: "note" | "grace", id: string, enclosure: "plain" | "parentheses" | "bracket"] | readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number] | readonly [target: "tie", id: string, enclosure: "plain" | "parentheses" | "bracket", measure: number, offsetTicks: number])[]): ByteSequence
~~~

**Call** `stageNotationCourtesyAccidentals(source, courtesy)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1214) · [Operation contract](../../API_REFERENCE.md#courtesy-accidentals) · [Usage example](../../../../../../examples/sdk/notation-melody/courtesy.mjs#L9)

## stageNotationEnding

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationending) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationending) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationending)

**When to use**　Shorten the last measure to complement a pickup and add a final barline.

**What you get**　Return a candidate with the final measure, right barline, clip ends and song end updated while keeping playback notes intact.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set the final measure length and right barline. Zero restores the active meter length.

~~~typescript
stageNotationEnding(source: Uint8Array, finalBarTicks: number, rightBarline: "regular" | "light-light" | "light-heavy" = "light-heavy"): ByteSequence
~~~

**Call** `stageNotationEnding(source, finalBarTicks, rightBarline)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1158) · [Operation contract](../../API_REFERENCE.md#closing-measures-and-barlines) · [Usage example](../../../../../../examples/sdk/notation-melody/ending.mjs#L13)

## stageNotationGraceNotes

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationgracenotes) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationgracenotes) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationgracenotes)

**When to use**　Place grace notes before or after a note and choose their slash and displayed value.

**What you get**　Return a candidate score with ordered grace notes, preserving principal note timing and duration.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace ordered grace notes without moving or shortening the principal notes.

~~~typescript
stageNotationGraceNotes(source: Uint8Array, graces: readonly (readonly [id: string, principal: string, placement: "before" | "after", pitch: number, value: "quarter" | "eighth" | "16th" | "32nd", slash: boolean])[]): ByteSequence
~~~

**Call** `stageNotationGraceNotes(source, graces)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1205) · [Operation contract](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [Usage example](../../../../../../examples/sdk/notation-melody/grace.mjs#L10)

## stageNotationJump

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationjump) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationjump) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationjump)

**When to use**　Return to the beginning or Segno, then stop at Fine or continue to the Coda.

**What you get**　Return a candidate with D.C. or D.S. directions, targets and an updated finite order including repeats.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump.

~~~typescript
stageNotationJump(source: Uint8Array, jumpAfter: number, returnStop = 0, segno: number | null = null, coda: number | null = null): ByteSequence
~~~

**Call** `stageNotationJump(source, jumpAfter, returnStop, segno, coda)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1177) · [Operation contract](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [Usage example](../../../../../../examples/sdk/notation-melody/jump.mjs#L12)

## stageNotationMarks

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationmarks) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationmarks) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationmarks)

**When to use**　Attach dynamics and articulations to notes and show changes in intensity.

**What you get**　Return a candidate with updated note markings and hairpins while preserving playback notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace dynamics, articulations and hairpins by note ID without changing playback notes.

~~~typescript
stageNotationMarks(source: Uint8Array, marks: readonly (readonly [noteId: string, code: string])[], hairpins: readonly (readonly [from: string, to: string, direction: "crescendo" | "diminuendo"])[]): ByteSequence
~~~

**Call** `stageNotationMarks(source, marks, hairpins)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1187) · [Operation contract](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L22)

## stageNotationMelody

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationmelody) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationmelody) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationmelody)

**When to use**　Enter a melody that crosses barlines and save both its performance and notation.

**What you get**　Adds rests and ties per voice and records the upper and lower voices on the same staff in separate tracks. Each voice can specify chords of up to eight notes, single and double dots, and triplets or quintuplets per beat.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets.

~~~typescript
stageNotationMelody(measureCount: number, notes: readonly CoreNotePlacement[], source?: Uint8Array, allowChords = false, lowerVoice?: readonly CoreNotePlacement[], dotted?: boolean, tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[], meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[], pickupTicks?: number): ByteSequence
~~~

**Call** `stageNotationMelody(measureCount, notes, source, allowChords, lowerVoice, dotted, tuplets, meters, pickupTicks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1101) · [Operation contract](../../API_REFERENCE.md#native-melody-editing) · [Usage example](../../../../../../examples/sdk/notation-melody/beams.mjs#L10)

## stageNotationMultiMeasureRests

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationmultimeasurerests) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationmultimeasurerests)

**When to use**　Group consecutive silent measures into one multi-measure rest.

**What you get**　Return a candidate score with rest display ranges, preserving measures and playback positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace multi-measure rest display ranges without removing measures or changing playback.

~~~typescript
stageNotationMultiMeasureRests(source: Uint8Array, ranges: readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]): ByteSequence
~~~

**Call** `stageNotationMultiMeasureRests(source, ranges)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1242) · [Operation contract](../../API_REFERENCE.md#multi-measure-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L12)

## stageNotationPhrasing

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationphrasing) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationphrasing) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationphrasing)

**When to use**　Shape phrases with slurs and add trills or fermatas.

**What you get**　Return a candidate with updated slurs, ornaments and pauses while preserving dynamics and playback notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes.

~~~typescript
stageNotationPhrasing(source: Uint8Array, symbols: readonly (readonly [noteId: string, code: string])[], slurs: readonly (readonly [id: string, from: string, to: string, placement: "auto" | "above" | "below"])[]): ByteSequence
~~~

**Call** `stageNotationPhrasing(source, symbols, slurs)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1196) · [Operation contract](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [Usage example](../../../../../../examples/sdk/notation-melody/phrasing.mjs#L10)

## stageNotationRepeats

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationrepeats) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationrepeats) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationrepeats)

**When to use**　Write repeats and first and second endings and play them in order.

**What you get**　Return a score candidate with updated repeats and finite playback order without duplicating the source notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump.

~~~typescript
stageNotationRepeats(source: Uint8Array, repeats: readonly (readonly [start: number, stop: number, passes: number] | readonly [start: number, stop: number, passes: 2, first: number, after: number])[]): ByteSequence
~~~

**Call** `stageNotationRepeats(source, repeats)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1167) · [Operation contract](../../API_REFERENCE.md#repeats-and-alternate-endings) · [Usage example](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L11)

## stageNotationRests

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationrests) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationrests) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationrests)

**When to use**　Split or combine rests in each voice.

**What you get**　Return a candidate score with rests at the chosen positions and durations while preserving playback notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace written rest groups without changing playback notes.

~~~typescript
stageNotationRests(source: Uint8Array, rests: readonly (readonly [track: "melody" | "lower", measure: number, offsetTicks: number, durationTicks: number])[]): ByteSequence
~~~

**Call** `stageNotationRests(source, rests)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1234) · [Operation contract](../../API_REFERENCE.md#split-and-combine-rests) · [Usage example](../../../../../../examples/sdk/notation-melody/rests.mjs#L10)

## stageNotationSpelling

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationspelling) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationspelling) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationspelling)

**When to use**　Edit the key signature and note spelling in each measure while preserving playback.

**What you get**　Calculates accidentals for each staff from the key signature and requested pitch spellings, and returns an editable score candidate.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace printed key signatures and pitch spellings without changing any playback note.

~~~typescript
stageNotationSpelling(source: Uint8Array, keys: readonly (readonly [measure: number, fifths: number])[], names: readonly (readonly [noteId: string, step: string])[]): ByteSequence
~~~

**Call** `stageNotationSpelling(source, keys, names)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1123) · [Operation contract](../../API_REFERENCE.md#key-signatures-and-spelling) · [Usage example](../../../../../../examples/sdk/notation-melody/spelling.mjs#L13)

## stageNotationSplits

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationsplits) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationsplits) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationsplits)

**When to use**　Split and tie written notes while preserving playback.

**What you get**　Return a candidate score with notes or chords split and tied at the selected positions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Replace manual notation splits while keeping each playback note intact.

~~~typescript
stageNotationSplits(source: Uint8Array, splits: readonly (readonly [noteId: string, offsetTicks: number])[]): ByteSequence
~~~

**Call** `stageNotationSplits(source, splits)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1225) · [Operation contract](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [Usage example](../../../../../../examples/sdk/notation-melody/splits.mjs#L9)

## stageNotationTransposition

[JA](../../../../ja/sdk/reference/typescript/score.md#stagenotationtransposition) · [ES](../../../../es/sdk/reference/typescript/score.md#stagenotationtransposition) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagenotationtransposition)

**When to use**　Create a part for a transposing instrument while preserving the sounding pitches in playback.

**What you get**　Sets the written-to-sounding interval and returns a score candidate with updated notation, including key signatures and tied notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged.

~~~typescript
stageNotationTransposition(source: Uint8Array, diatonic: number, chromatic: number, octaveChange = 0): ByteSequence
~~~

**Call** `stageNotationTransposition(source, diatonic, chromatic, octaveChange)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1132) · [Operation contract](../../API_REFERENCE.md#transposing-instruments) · [Usage example](../../../../../../examples/sdk/notation-melody/transpose.mjs#L13)

## stagePianoScore

[JA](../../../../ja/sdk/reference/typescript/score.md#stagepianoscore) · [ES](../../../../es/sdk/reference/typescript/score.md#stagepianoscore) · [ZH](../../../../zh/sdk/reference/typescript/score.md#stagepianoscore)

**When to use**　Enter both piano hands on the grand staff and move notes to another staff while keeping the same playing hand.

**What you get**　Combines treble and bass staves in one part and returns a score candidate with only the display staff changed for the selected notes. Each hand can use single and double dots and different tuplets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets.

~~~typescript
stagePianoScore(measureCount: number, right: readonly CoreNotePlacement[], left: readonly CoreNotePlacement[], crossStaffNoteIds: readonly string[], source?: Uint8Array, dotted?: boolean, tuplets?: readonly (readonly [track: "melody" | "lower", startTick: number, actual: 3 | 5])[], meters?: readonly (readonly [measure: number, numerator: number, denominator: number, groups?: readonly number[]])[], pickupTicks?: number): ByteSequence
~~~

**Call** `stagePianoScore(measureCount, right, left, crossStaffNoteIds, source, dotted, tuplets, meters, pickupTicks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/notation-melody.ts#L1110) · [Operation contract](../../API_REFERENCE.md#piano-grand-staff) · [Usage example](../../../../../../examples/sdk/notation-melody/piano.mjs#L18)

## validateCandidateCoreTakeGroups

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecandidatecoretakegroups) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecandidatecoretakegroups) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecandidatecoretakegroups)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

~~~typescript
validateCandidateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number): Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>
~~~

**Call** `validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)`

**Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1402) · [Operation contract](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L164)

## validateCoreInterchange

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecoreinterchange) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoreinterchange) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoreinterchange)

**When to use**　Inspect external source material and its targets in a score.

**What you get**　Check original references, digests and targets to identify required resources and deferred targets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Interchange references and declared digests without opening source URIs.

~~~typescript
validateCoreInterchange(source: Uint8Array, maxByteLength: number): Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>
~~~

**Call** `validateCoreInterchange(source, maxByteLength)`

**Returns** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L10) · [Operation contract](../../API_REFERENCE.md#interchange元資料の参照) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1284)

## validateCoreResourceStructure

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecoreresourcestructure) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoreresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoreresourcestructure)

**When to use**　Show where resource declarations in a standalone score are invalid.

**What you get**　Inspect the resource entries and locate structural issues using their diagnostics.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Report structural findings for the pinned Core 5.4 resource rows.

~~~typescript
validateCoreResourceStructure(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>
~~~

**Call** `validateCoreResourceStructure(source, maxByteLength)`

**Returns** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L230) · [Operation contract](../../API_REFERENCE.md#core-54-資源行の構造診断) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1183)

## validateCoreSongReferences

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecoresongreferences) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoresongreferences) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoresongreferences)

**When to use**　Check the melody track or lyrics document referenced by a song.

**What you get**　See whether the inspected Song references resolve.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core song-to-melody and song-to-lyric-document references.

~~~typescript
validateCoreSongReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>
~~~

**Call** `validateCoreSongReferences(source, maxByteLength)`

**Returns** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L47) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../examples/sdk/inspect_ostfp.mjs#L17)

## validateCoreSpecialTrackReferences

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecorespecialtrackreferences) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecorespecialtrackreferences) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecorespecialtrackreferences)

**When to use**　Check a specialized track's references before opening it.

**What you get**　Determine whether its voice, document or other targets resolve.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate the local targets of Special Tracks declarations in a baseline Core.

~~~typescript
validateCoreSpecialTrackReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>
~~~

**Call** `validateCoreSpecialTrackReferences(source, maxByteLength)`

**Returns** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L69) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2557)

## validateCoreTakeGroups

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecoretakegroups) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecoretakegroups) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecoretakegroups)

**When to use**　Check takes and the saved comp before switching takes.

**What you get**　Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

~~~typescript
validateCoreTakeGroups(source: Uint8Array, maxByteLength: number, maxChecks: number): Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>
~~~

**Call** `validateCoreTakeGroups(source, maxByteLength, maxChecks)`

**Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L1396) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

[JA](../../../../ja/sdk/reference/typescript/score.md#validatecorevocalreferences) · [ES](../../../../es/sdk/reference/typescript/score.md#validatecorevocalreferences) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatecorevocalreferences)

**When to use**　Check lyrics, voices and notes before handing data to a singing application.

**What you get**　See whether the inspected vocal references match their targets in the score.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core lyric and voice references independently of Special Tracks.

~~~typescript
validateCoreVocalReferences(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>
~~~

**Call** `validateCoreVocalReferences(source, maxByteLength)`

**Returns** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/validation.ts#L55) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2535)

## validateNativeOstfpHistory

[JA](../../../../ja/sdk/reference/typescript/score.md#validatenativeostfphistory) · [ES](../../../../es/sdk/reference/typescript/score.md#validatenativeostfphistory) · [ZH](../../../../zh/sdk/reference/typescript/score.md#validatenativeostfphistory)

**When to use**　Inspect the edit history stored in a package.

**What you get**　Trace each history entry to its saved target to find inconsistencies.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate native history fields against bounded ZIP members and previously resolved active paths.

~~~typescript
validateNativeOstfpHistory(manifest: unknown, members: ReadonlyMap<string, ByteSequence>, activePaths: readonly string[]): Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>
~~~

**Call** `await validateNativeOstfpHistory(manifest, members, activePaths)`

**Returns** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-history.ts#L20) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4501)
