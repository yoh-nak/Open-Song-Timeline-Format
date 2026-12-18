# JavaScript API

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/README.md)



[All SDK bindings](../../../../../../sdk/reference/README.md)

ES modules · Node.js 22+. This list contains the names that can be imported when running. Type information can be checked on the page of TypeScript.

[OSTF ecosystem map](../../../../../OVERVIEW.md) · [Browse by area](#by-area) · [A–Z](#公開名一覧--az)

<a id="譜面の選択範囲を読む--read-a-score-selection"></a>
## Read a score selection

~~~js
import { readFile } from "node:fs/promises";
import { readCoreNoteWindow } from "ostf-sdk-development";
const score = await readFile("examples/sdk/core-note-window/selection.ostf");
const notes = readCoreNoteWindow(score, 360, 600, 65536, 2000);
console.log(notes.map(n => n.id)); // ["second-out-note", "pickup", "hit"]
~~~

Run from the Routes of Repository. The SDK returns the start and end of the original note.[area search.](score.md#readcorenotewindow) · [The entry score.](../../../../../../examples/sdk/core-note-window/selection.ostf)

<a id="目的から探す--by-task"></a>
## Find an API by task

| API | When to use | What you get |
|---|---|---|
| [readCorePhonemeWindow](score.md#readcorephonemewindow) | Show where a singer starts a consonant before the note. | Get each written phoneme with its complete score interval, clip offset and lyric unit. |
| [readCoreLyricWindow](score.md#readcorelyricwindow) | Display the selected track’s lyrics alongside its notes in a vocal editor. | Find overlapping notes and follow the original IDs to see which notes share a syllable. |
| [readCoreNoteWindow](score.md#readcorenotewindow) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) | Show the notes selected on each pass through a repeated bar. | For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts. |
| [readLiteNoteWindow](migrate.md#readlitenotewindow) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |
| [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) | Split an authored note in a standalone score. | Get Core with the selected clip note split. Specify start, end and velocity for each attack. |
| [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) | Adjust the accents of selected notes in a standalone score. | Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved. |
| [renderPortableDspSerial](audio.md#renderportabledspserial) | Process audio with a saved DSP graph and optionally give the compressor a separate detector signal | Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID. |
| [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) | Read an expression lane at a score position. | Evaluate the supported lane with its saved interpolation rule before applying the value to its target. |
| [expandLite](migrate.md#expandlite) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [openProject](archive.md#openproject) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [generateHarmony](generation.md#generateharmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |

<a id="分野別の全項目--all-entries-by-topic"></a>
### All entries by topic

| Topic | API |
|---|---|
| [Discover tools and propose edits](tools.md) | 35 |
| [Exchange changes and persist transactions](exchange.md) | 30 |
| [Inspect and resume sessions](sessions.md) | 13 |
| [Track generation inputs, candidates and adoption](generation.md) | 60 |
| [Interpret expression and process audio](audio.md) | 5 |
| [Check capabilities and reproducibility](evidence.md) | 21 |
| [Read Lite and convert formats](migrate.md) | 57 |
| [Open packages and resolve resources](archive.md) | 81 |
| [Read scores, notes, timing and history](score.md) | 48 |
| [Retain bytes and inspect diagnostics](bytes.md) | 4 |


## By area

You can find in the documents and interoperability contracts that the API deals with. A number of subjects involving the conversion are published in each.

### Lite

[See this area on the map](../../../../../OVERVIEW.md#lite)

| API | When to use | What you get |
|---|---|---|
| [collapseToLite](migrate.md#collapsetolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convertCoreToLite](migrate.md#convertcoretolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convertLiteToCore](migrate.md#convertlitetocore) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [convertOstfpToLite](migrate.md#convertostfptolite) | Check whether a packaged score can be exchanged as Lite. | Try conversion with explicit wrapper handling and retain the source project's identity. |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | Inspect what an OSTFP-to-Lite conversion cannot retain | Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score. |
| [expandLite](migrate.md#expandlite) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [expandLiteBytes](migrate.md#expandlitebytes) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [LiteCollapseError](migrate.md#litecollapseerror) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [projectCoreToLite](migrate.md#projectcoretolite) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [projectOstfpToLite](migrate.md#projectostfptolite) | Export a score-only project as a Lite chart for the band | Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion. |
| [readLiteNoteWindow](migrate.md#readlitenotewindow) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |

### Core

[See this area on the map](../../../../../OVERVIEW.md#core)

| API | When to use | What you get |
|---|---|---|
| [addCoreSubtitle](score.md#addcoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [collapseToLite](migrate.md#collapsetolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convertCoreToLite](migrate.md#convertcoretolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convertLiteToCore](migrate.md#convertlitetocore) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | Inspect what an OSTFP-to-Lite conversion cannot retain | Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score. |
| [encodeDraftScaleContext](tools.md#encodedraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [expandLite](migrate.md#expandlite) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [expandLiteBytes](migrate.md#expandlitebytes) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [exportNotationMultiMeasureRests](score.md#exportnotationmultimeasurerests) | Check rest grouping before export | Return a migrated score and withhold lossy output until approved. |
| [generateBass](generation.md#generatebass) | Propose one bar of bass in the selected Clip | Get one half note and two quarter notes from the requested root and the written fifth. |
| [generateHarmony](generation.md#generateharmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |
| [generateMelody](generation.md#generatemelody) | I want to propose a bar of melody in an existing empty clip | Receive four quarter-note candidates from the chosen chord and register. |
| [generatePhrase](generation.md#generatephrase) | Propose three parts together in one bar | Receive Melody, Bass and Rhythm candidates tied to the same original Core. |
| [generateRhythm](generation.md#generaterhythm) | Generate a one-bar beat for the selected Drum Kit | Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes. |
| [inspectCore](score.md#inspectcore) | Display a score's basic information while retaining its original bytes. | Read a supported Core score's title, version, PPQ and unmodified byte sequence. |
| [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) | Find blockers before migrating an older score. | Inspect the original, its version, declared assets and migration blockers. |
| [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) | Open a standalone score specifically as Core 6.0.0. | Inspect the header and supported scope, and retrieve the original bytes and basic information. |
| [inspectNativeCoreDraft](score.md#inspectnativecoredraft) | Open an early experimental Core document. | Use the reader for the draft identifier to obtain the original bytes and a score overview. |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | Check companion documents before requesting velocity, scale or note split edits | Get the OSTFP identity and the path, role and reason for each document that needs review. |
| [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) | Use expression to propose a MIDI note velocity. | Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note. |
| [materializeBassCandidate](generation.md#materializebasscandidate) | Verify the bass candidate and create a separate Core | Check the original Score and selection and receive Core with Notes added only in the target Clip. |
| [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) | Check a chord candidate against the base Score and prepare a Core for review | Verify scope, candidate and source bytes to obtain a Core with only its chord array extended. |
| [materializeMelodyCandidate](generation.md#materializemelodycandidate) | I want to verify a melody proposal and prepare a Core for review | Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip. |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | I want to apply a chord candidate to a copy of an existing OSTFP | Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes. |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | Apply a Melody candidate to a clip in an existing project | Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments. |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | Apply a three-part Phrase to an existing project in one edit | Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments. |
| [materializePhraseCandidate](generation.md#materializephrasecandidate) | Apply three reviewed parts to the Score in one edit | Check all parts against the same original bytes and receive a separate Core with notes in all three Clips. |
| [materializeRhythmCandidate](generation.md#materializerhythmcandidate) | Verify the beat candidate and apply it to the selected Clip | Check the original Core and get a separate Core with slot Notes added only to the chosen Clip. |
| [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) | Migrate a standalone 5.4 score to a supported 6.0 draft format. | Identify and retain both migrated Core and original 5.4 materials. |
| [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) | Upgrade an older score together with locally supplied recordings | Match every resource by ID and recover the converted score with its original relative URIs and the checked files. |
| [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | Identify why a MusicXML tempo import failed | Use the code to distinguish invalid inputs, changes after preview, and tempo conflicts. |
| [openProject](archive.md#openproject) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [packageScore](archive.md#packagescore) | Give someone a standalone score as a project. | Get an OSTFP that preserves the original score, adds a Manifest and has been read back. |
| [parseDraftNoteSplits](tools.md#parsedraftnotesplits) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewCoreTitleEdit](score.md#previewcoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo) | Review MusicXML opening tempo before importing it into Core | Review playback and printed tempos, both artifact identities, and the locations of omitted elements. |
| [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, visit order and changed members. |
| [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat) | Review a MusicXML repeat before importing it into an existing Core score | Inspect the measure map, Visit order and SHA-256 values of all three inputs. |
| [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [projectCoreToLite](migrate.md#projectcoretolite) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [projectOstfpToLite](migrate.md#projectostfptolite) | Export a score-only project as a Lite chart for the band | Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion. |
| [projectOstfpToScore](migrate.md#projectostfptoscore) | Send only a project's score to another app. | Extract the current score and retain the original OSTFP separately. |
| [readCoreLyricWindow](score.md#readcorelyricwindow) | Display the selected track’s lyrics alongside its notes in a vocal editor. | Find overlapping notes and follow the original IDs to see which notes share a syllable. |
| [readCoreMidiEventWindow](score.md#readcoremidieventwindow) | Show CC, aftertouch and bend points for a selected clip in a controller lane. | Read each saved MIDI value and its original position within the selected passage. |
| [readCoreNoteWindow](score.md#readcorenotewindow) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [readCorePhonemeWindow](score.md#readcorephonemewindow) | Show where a singer starts a consonant before the note. | Get each written phoneme with its complete score interval, clip offset and lyric unit. |
| [readCoreSourceFramePositions](archive.md#readcoresourceframepositions) | Map Score events through tempo changes to audio sample positions | Integrates frames from the original BPM values and returns exact fractions and rounded positions. |
| [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions) | Place WAV note candidates on the score from the WAV origin | Convert audio frame positions to reduced Source Tick fractions through tempo changes. |
| [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) | Show the notes selected on each pass through a repeated bar. | For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts. |
| [readDraftScaleContext](tools.md#readdraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [readNotationMultiMeasureRests](score.md#readnotationmultimeasurerests) | Get multi-measure rest ranges for display | Return the start and exclusive end of each multi-measure rest in written order. |
| [removeCoreSubtitle](score.md#removecoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceCoreSubtitle](score.md#replacecoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceCoreTitle](score.md#replacecoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [stageCoreNotePlacements](score.md#stagecorenoteplacements) | Stage reviewed pitches and times in an empty melodic Clip | Verify the destination and original bytes, reject overlaps and return a candidate with only the Note array changed. |
| [stageDraftNoteSplits](tools.md#stagedraftnotesplits) | Assign IDs to a note split and check conflicts before committing. | Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes. |
| [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) | Check for clashes with existing scales or edits before inserting a scale. | Pass the host a proposal checked for revision, IDs and overlapping intervals. |
| [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo) | Stage a Core candidate from reviewed MusicXML with its opening tempo | Check both inputs and return a candidate and conversion report according to the omission policy. |
| [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat) | Apply a reviewed MusicXML repeat to OSTFP | Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact. |
| [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat) | Apply a reviewed MusicXML repeat to Core playback order | Checks all three inputs and returns a candidate containing the new repeat plan and the original score data. |
| [stageNotationBeams](score.md#stagenotationbeams) | Group beams by beat and split them before selected notes | Records beams and partial beams per voice and returns a score candidate with playback preserved. |
| [stageNotationCourtesyAccidentals](score.md#stagenotationcourtesyaccidentals) | Add courtesy accidentals to principal or grace notes | Return a candidate score with courtesy signs in the selected enclosures while preserving pitch. |
| [stageNotationEnding](score.md#stagenotationending) | Shorten the last measure to complement a pickup and add a final barline | Return a candidate with the final measure, right barline, clip ends and song end updated while keeping playback notes intact. |
| [stageNotationGraceNotes](score.md#stagenotationgracenotes) | Place grace notes before or after a note and choose their slash and displayed value | Return a candidate score with ordered grace notes, preserving principal note timing and duration. |
| [stageNotationJump](score.md#stagenotationjump) | Return to the beginning or Segno, then stop at Fine or continue to the Coda | Return a candidate with D.C. or D.S. directions, targets and an updated finite order including repeats. |
| [stageNotationMarks](score.md#stagenotationmarks) | Attach dynamics and articulations to notes and show changes in intensity | Return a candidate with updated note markings and hairpins while preserving playback notes. |
| [stageNotationMelody](score.md#stagenotationmelody) | Enter a melody that crosses barlines and save both its performance and notation | Adds rests and ties per voice and records the upper and lower voices on the same staff in separate tracks. Each voice can specify chords of up to eight notes, single and double dots, and triplets or quintuplets per beat. |
| [stageNotationMultiMeasureRests](score.md#stagenotationmultimeasurerests) | Group consecutive silent measures into one multi-measure rest | Return a candidate score with rest display ranges, preserving measures and playback positions. |
| [stageNotationPhrasing](score.md#stagenotationphrasing) | Shape phrases with slurs and add trills or fermatas | Return a candidate with updated slurs, ornaments and pauses while preserving dynamics and playback notes. |
| [stageNotationRepeats](score.md#stagenotationrepeats) | Write repeats and first and second endings and play them in order | Return a score candidate with updated repeats and finite playback order without duplicating the source notes. |
| [stageNotationRests](score.md#stagenotationrests) | Split or combine rests in each voice | Return a candidate score with rests at the chosen positions and durations while preserving playback notes. |
| [stageNotationSpelling](score.md#stagenotationspelling) | Edit the key signature and note spelling in each measure while preserving playback | Calculates accidentals for each staff from the key signature and requested pitch spellings, and returns an editable score candidate. |
| [stageNotationSplits](score.md#stagenotationsplits) | Split and tie written notes while preserving playback | Return a candidate score with notes or chords split and tied at the selected positions. |
| [stageNotationTransposition](score.md#stagenotationtransposition) | Create a part for a transposing instrument while preserving the sounding pitches in playback | Sets the written-to-sounding interval and returns a score candidate with updated notation, including key signatures and tied notes. |
| [stagePianoScore](score.md#stagepianoscore) | Enter both piano hands on the grand staff and move notes to another staff while keeping the same playing hand | Combines treble and bass staves in one part and returns a score candidate with only the display staff changed for the selected notes. Each hand can use single and double dots and different tuplets. |
| [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validateCoreInterchange](score.md#validatecoreinterchange) | Inspect external source material and its targets in a score. | Check original references, digests and targets to identify required resources and deferred targets. |
| [validateCoreResourceStructure](score.md#validatecoreresourcestructure) | Show where resource declarations in a standalone score are invalid. | Inspect the resource entries and locate structural issues using their diagnostics. |
| [validateCoreSongReferences](score.md#validatecoresongreferences) | Check the melody track or lyrics document referenced by a song. | See whether the inspected Song references resolve. |
| [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) | Check a specialized track's references before opening it. | Determine whether its voice, document or other targets resolve. |
| [validateCoreTakeGroups](score.md#validatecoretakegroups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validateCoreVocalReferences](score.md#validatecorevocalreferences) | Check lyrics, voices and notes before handing data to a singing application. | See whether the inspected vocal references match their targets in the score. |
| [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) | Split an authored note in a standalone score. | Get Core with the selected clip note split. Specify start, end and velocity for each attack. |
| [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) | Adjust the accents of selected notes in a standalone score. | Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved. |
| [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) | Save note splits in an OSTFP project that also contains assets. | Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated. |
| [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) | Save note velocity edits inside an OSTFP project. | Get a ZIP with the selected velocities and affected bindings updated for a supported package layout. |
| [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

### OSTFP

[See this area on the map](../../../../../OVERVIEW.md#project)

| API | When to use | What you get |
|---|---|---|
| [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) | Save new host-extension settings in an existing production session. | Get a package with the extension added to a supported Production document. |
| [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) | Adopt a reviewed generation candidate into a project. | Check adoption conditions and obtain the resulting state. Use validation for inspection alone. |
| [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) | Check the requirements before restoring saved plug-in state in another host | Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check. |
| [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) | Deliver a generated 5.4 Context with the project. | Get a package that contains the specified Context and can be read by another app. |
| [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) | Show a third party where a 5.4 projection came from. | Reproduce the projection and create an external report linking it to the source bytes. |
| [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) | Use a migrated song as input to another generation request. | Create a new Context checked against the earlier snapshot. |
| [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) | Issue a generation request for the migrated Context. | Retain the new Request and its link to the earlier request separately. |
| [bindOstfpProductionWave](archive.md#bindostfpproductionwave) | Use the original WAV that is unbound in the package again | Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references. |
| [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) | Return a Visit to the default Take Group Comp | Stage a candidate that removes one Visit override and keeps the selections for other Visits. |
| [convertOstfpToLite](migrate.md#convertostfptolite) | Check whether a packaged score can be exchanged as Lite. | Try conversion with explicit wrapper handling and retain the source project's identity. |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | Inspect what an OSTFP-to-Lite conversion cannot retain | Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score. |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) | Retain sidecar documents that a 5.4 projection cannot represent. | Extract those members along with the identity of the original ZIP. |
| [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) | Recover the original external file retained during import. | Get the bytes and identity of the selected source in its original media format. |
| [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) | Keep sidecars that need human review after migration. | Extract the relevant 5.4 members as original bytes before rebinding references. |
| [insertOstfpDeviceAutomationPoint](archive.md#insertostfpdeviceautomationpoint) | Add a device step automation point at an unoccupied Source Tick. | Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points. |
| [inspectBoundInventory](exchange.md#inspectboundinventory) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) | Inspect a 5.4 package saved in project history. | Read the historical ZIP with a separate size bound. |
| [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) | Reopen a draft project from immediately before an edit. | Select and inspect the desired snapshot. |
| [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) | Check which sidecar documents can be projected to 5.4. | Identify documents that block projection and the reasons. |
| [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [inspectEditionOstfp](archive.md#inspecteditionostfp) | Open a released 6.0 project with its associated documents. | Access the project after checking Manifest 2.0.0 and its bindings to supported documents. |
| [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspectOstfp](archive.md#inspectostfp) | Explore the score and resources inside a project. | Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes. |
| [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) | List documents and assets a host must handle before loading. | List the package contents. The host retrieves external assets. |
| [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) | Assess an older project before migration. | Inspect the original, score and package versions, documents, assets and blockers. |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) | Pass production host-extension data to a compatible adapter. | Identify the extension payload and its document. The adapter interprets its internal format. |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | Check companion documents before requesting velocity, scale or note split edits | Get the OSTFP identity and the path, role and reason for each document that needs review. |
| [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) | Check whether a separately obtained audio asset is the one a project requires. | Compare bytes already obtained by the host with the declaration. The caller controls retrieval. |
| [makeFullProjectInventory](exchange.md#makefullprojectinventory) | List the files required to hand over a project. | Build a whole-package inventory and compare it with what the recipient already has. |
| [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) | Share the contents of a musical snapshot for generation or collaboration. | Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes. |
| [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) | Verify that a history file is the recorded original. | Compare the declared identity with the actual bytes. |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | I want to apply a chord candidate to a copy of an existing OSTFP | Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes. |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | Apply a Melody candidate to a clip in an existing project | Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments. |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | Apply a three-part Phrase to an existing project in one edit | Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments. |
| [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) | Create a draft-format package from a 5.4 project. | Get a migrated ZIP for a supported version and trace it back to its source. |
| [openProject](archive.md#openproject) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [packageScore](archive.md#packagescore) | Give someone a standalone score as a project. | Get an OSTFP that preserves the original score, adds a Manifest and has been read back. |
| [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) | Check whether a 5.4 project meets migration requirements. | Assess eligibility and coverage while preserving the original ZIP. |
| [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) | Prepare to rebind old generation requests or Context documents after migration. | Review request history and its associated materials to select items for reissue. |
| [preflightEditionOstfp](archive.md#preflighteditionostfp) | Check available operations and required checks before opening an OSTFP | Assess exact retention, reading, preview, editing, rendering and real-time execution individually. |
| [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, visit order and changed members. |
| [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [projectOstfpToLite](migrate.md#projectostfptolite) | Export a score-only project as a Lite chart for the band | Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion. |
| [projectOstfpToScore](migrate.md#projectostfptoscore) | Send only a project's score to another app. | Extract the current score and retain the original OSTFP separately. |
| [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) | Extract a specific score or sidecar exactly as stored. | Get the document bytes after checking the declared path and digest. |
| [recomputePackagedObservation](evidence.md#recomputepackagedobservation) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) | Record whether local assets match in the current observation. | Run the comparison under the supported fixed-version conditions and record its result. |
| [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) | Remove one specified host extension from a project. | Get the package with the uniquely identified extension removed. |
| [removeOstfpDeviceAutomationPoint](archive.md#removeostfpdeviceautomationpoint) | Remove one point from a device's step automation. | Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points. |
| [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpDeviceAutomationPoint](archive.md#replaceostfpdeviceautomationpoint) | Edit one saved step automation point for a device. | Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash. |
| [replaceOstfpPluginState](archive.md#replaceostfppluginstate) | Save an edited state in an existing plug-in slot. | Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot. |
| [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpSidechainGain](archive.md#replaceostfpsidechaingain) | Save the static signal gain into a compressor or other detector | Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest. |
| [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [stageDraftTrackRerender](archive.md#stagedrafttrackrerender) | Switch a frozen track to a new render | Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks. |
| [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat) | Apply a reviewed MusicXML repeat to OSTFP | Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact. |
| [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) | Use another take or silence for one repeat of a section | Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices. |
| [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) | Change the starting frame and length played from a bound WAV | Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo. |
| [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove) | Move a bound Audio Region to another position in the song | Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved. |
| [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [validateEditionOstfp](archive.md#validateeditionostfp) | Open a 6.0 project and find issues in takes or companion documents | Use the report to find the package member and JSON Pointer. |
| [validateNativeOstfpHistory](score.md#validatenativeostfphistory) | Inspect the edit history stored in a package. | Trace each history entry to its saved target to find inconsistencies. |
| [validateOstfp](archive.md#validateostfp) | Explain which step failed when opening a project. | Use diagnostics to see how far ZIP, Manifest and reference inspection progressed. |
| [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) | Catch errors in asset lists and resource bindings before loading them. | Locate structural errors in Manifest asset and binding entries. |
| [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) | Validate the Manifest document on its own. | Locate structural issues in the Manifest independently of package validation. |
| [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) | Check resource entries across score and DSP documents. | Get structural issues grouped by supported document. |
| [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) | Verify the provenance of a render migrated to a candidate format. | Repeat migration from historical draft materials and compare the target ZIP byte for byte. |
| [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) | Save note splits in an OSTFP project that also contains assets. | Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated. |
| [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) | Save note velocity edits inside an OSTFP project. | Get a ZIP with the selected velocities and affected bindings updated for a supported package layout. |
| [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

### Production

[See this area on the map](../../../../../OVERVIEW.md#production)

| API | When to use | What you get |
|---|---|---|
| [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) | Save new host-extension settings in an existing production session. | Get a package with the extension added to a supported Production document. |
| [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) | Replace an older render with a verified candidate. | Get the adoption state of the supported render exchange. |
| [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) | Check the requirements before restoring saved plug-in state in another host | Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check. |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [bindOstfpProductionWave](archive.md#bindostfpproductionwave) | Use the original WAV that is unbound in the package again | Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references. |
| [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) | Return a Visit to the default Take Group Comp | Stage a candidate that removes one Visit override and keeps the selections for other Visits. |
| [insertOstfpDeviceAutomationPoint](archive.md#insertostfpdeviceautomationpoint) | Add a device step automation point at an unoccupied Source Tick. | Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points. |
| [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) | Pass production host-extension data to a compatible adapter. | Identify the extension payload and its document. The adapter interprets its internal format. |
| [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) | Remove one specified host extension from a project. | Get the package with the uniquely identified extension removed. |
| [removeOstfpDeviceAutomationPoint](archive.md#removeostfpdeviceautomationpoint) | Remove one point from a device's step automation. | Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points. |
| [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [replaceOstfpDeviceAutomationPoint](archive.md#replaceostfpdeviceautomationpoint) | Edit one saved step automation point for a device. | Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash. |
| [replaceOstfpPluginState](archive.md#replaceostfppluginstate) | Save an edited state in an existing plug-in slot. | Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot. |
| [replaceOstfpSidechainGain](archive.md#replaceostfpsidechaingain) | Save the static signal gain into a compressor or other detector | Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest. |
| [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [stageDraftTrackRerender](archive.md#stagedrafttrackrerender) | Switch a frozen track to a new render | Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks. |
| [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) | Use another take or silence for one repeat of a section | Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices. |
| [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) | Change the starting frame and length played from a bound WAV | Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo. |
| [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove) | Move a bound Audio Region to another position in the song | Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved. |
| [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validateDraftAudioModel](archive.md#validatedraftaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) | Verify the provenance of a render migrated to a candidate format. | Repeat migration from historical draft materials and compare the target ZIP byte for byte. |
| [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) | Preview replacing a stale DSP fallback render. | Compare the existing fallback with its proposed replacement before deciding on adoption. |
| [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |

### Expression & DSP

[See this area on the map](../../../../../OVERVIEW.md#sound)

| API | When to use | What you get |
|---|---|---|
| [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) | Adopt a generated candidate that uses a DSP fallback render. | Check the fallback asset and binding before proceeding with supported adoption. |
| [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) | Use expression to propose a MIDI note velocity. | Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note. |
| [preflightPortableDspSerial](audio.md#preflightportabledspserial) | Check a saved DSP graph before loading audio | Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render. |
| [renderPortableDspSerial](audio.md#renderportabledspserial) | Process audio with a saved DSP graph and optionally give the compressor a separate detector signal | Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID. |
| [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) | Read an expression lane at a score position. | Evaluate the supported lane with its saved interpolation rule before applying the value to its target. |
| [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) | Preview replacing a stale DSP fallback render. | Compare the existing fallback with its proposed replacement before deciding on adoption. |

### Distributed Session

[See this area on the map](../../../../../OVERVIEW.md#session)

| API | When to use | What you get |
|---|---|---|
| [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) | Prepare the same starting material for all musicians. | Create a prepared session snapshot and attach it to a package while preserving the other members. |
| [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) | Prepare a shared score for session participants using 5.4. | Create a prepared 0.7 snapshot linking participants and score, without specifying a start position. |
| [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) | Prepare the same starting material for all musicians. | Create a prepared session snapshot and attach it to a package while preserving the other members. |
| [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) | Decide whether to accept a participant's state change. | Check the 0.7 event against the revision held by the host. |
| [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) | Verify session state from start and stop records. | For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host. |
| [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) | Verify session state from start and stop records. | For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host. |
| [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) | Check that a session snapshot refers to this project before playing. | Verify its binding against the supplied materials. |

### Efficient Exchange

[See this area on the map](../../../../../OVERVIEW.md#exchange)

| API | When to use | What you get |
|---|---|---|
| [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [assembleEfficientBlob](exchange.md#assembleefficientblob) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) | Check that the assets required to accept a change are available. | Match the required resources and identify what still needs to be obtained. |
| [EfficientCommitHost](exchange.md#efficientcommithost) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [inspectBoundInventory](exchange.md#inspectboundinventory) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) | Inspect chunks of a transferred asset. | Read each chunk's identity and position in the target asset. |
| [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) | Read the byte range a peer needs from a large asset. | Use the Blob request to determine which bytes to send. |
| [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) | Inspect an incoming commit request in the host. | Read the requested target and conditions before comparing them with current state. |
| [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) | Return only the portion of a score requested by a peer. | Identify the request target and fragment-selection conditions. |
| [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |
| [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) | Read a collaborator's inventory request. | Inspect what was requested to prepare the response. |
| [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) | Inspect what a received project inventory covers. | Read the declared transfer targets before fetching assets. |
| [inspectEfficientProposal](exchange.md#inspectefficientproposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) | Query the state of an earlier edit transaction. | Return the specified transaction's state using the request and its state snapshot. |
| [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [makeEfficientProposal](exchange.md#makeefficientproposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [makeFullProjectInventory](exchange.md#makefullprojectinventory) | List the files required to hand over a project. | Build a whole-package inventory and compare it with what the recipient already has. |
| [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) | Share the contents of a musical snapshot for generation or collaboration. | Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes. |
| [readBlobRange](exchange.md#readblobrange) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [resolveEfficientFragment](exchange.md#resolveefficientfragment) | Locate the local data requested in a fragment request. | Resolve the selector to prepare the response. |
| [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) | Use a transferred chunk's payload as bytes. | Extract data from the received fragment for reconstruction. |
| [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |

### Generation

[See this area on the map](../../../../../OVERVIEW.md#generation)

| API | When to use | What you get |
|---|---|---|
| [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) | Adopt a generated candidate that uses a DSP fallback render. | Check the fallback asset and binding before proceeding with supported adoption. |
| [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) | Adopt a reviewed generation candidate into a project. | Check adoption conditions and obtain the resulting state. Use validation for inspection alone. |
| [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) | Replace an older render with a verified candidate. | Get the adoption state of the supported render exchange. |
| [AiConnectionManager](generation.md#aiconnectionmanager) | Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting. | Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions. |
| [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) | Deliver a generated 5.4 Context with the project. | Get a package that contains the specified Context and can be read by another app. |
| [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) | Specify the input song for a 5.4 generation service. | Create a Context bound to the specified song snapshot. |
| [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) | Use a migrated song as input to another generation request. | Create a new Context checked against the earlier snapshot. |
| [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) | Issue a generation request for the migrated Context. | Retain the new Request and its link to the earlier request separately. |
| [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) | Record a candidate on the job before returning it from a service. | Obtain the commit result and hand over the candidate linked to its request. |
| [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) | Commit progress or termination on a generation service. | Get the committed state update for later queries. |
| [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) | Record a request accepted by a generation service. | Get the committed intake result for subsequent job queries. |
| [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [correlateGenerationCandidate](generation.md#correlategenerationcandidate) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [correlateGenerationOffer](generation.md#correlategenerationoffer) | Check a service's offer against a request. | Use the capability match to decide where to send the request. |
| [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) | Send an approved Generation Exchange request through a shared AI connection. | Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request. |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | Find why a replacement candidate's report cannot be reissued. | Distinguish the errors that blocked reissue in the caller. |
| [generateBass](generation.md#generatebass) | Propose one bar of bass in the selected Clip | Get one half note and two quarter notes from the requested root and the written fifth. |
| [generateHarmony](generation.md#generateharmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |
| [generateMelody](generation.md#generatemelody) | I want to propose a bar of melody in an existing empty clip | Receive four quarter-note candidates from the chosen chord and register. |
| [generatePhrase](generation.md#generatephrase) | Propose three parts together in one bar | Receive Melody, Bass and Rhythm candidates tied to the same original Core. |
| [generateRhythm](generation.md#generaterhythm) | Generate a one-bar beat for the selected Drum Kit | Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes. |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | Handle a resubmitted generation request. | Use intake history and its decision to relate the new submission to an earlier one. |
| [initializeDraftAdoption](generation.md#initializedraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) | Choose a generation service for a request. | Read the features and conditions declared by the provider. |
| [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) | Trace a generation job's state changes. | Read recorded transitions, intermediate updates and the terminal result. |
| [inspectGenerationJobState](generation.md#inspectgenerationjobstate) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) | Inspect project materials referenced by a generation exchange. | Inspect supplied materials for comparison with candidate or request references. |
| [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [materializeBassCandidate](generation.md#materializebasscandidate) | Verify the bass candidate and create a separate Core | Check the original Score and selection and receive Core with Notes added only in the target Clip. |
| [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) | Check a chord candidate against the base Score and prepare a Core for review | Verify scope, candidate and source bytes to obtain a Core with only its chord array extended. |
| [materializeMelodyCandidate](generation.md#materializemelodycandidate) | I want to verify a melody proposal and prepare a Core for review | Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip. |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | I want to apply a chord candidate to a copy of an existing OSTFP | Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes. |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | Apply a Melody candidate to a clip in an existing project | Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments. |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | Apply a three-part Phrase to an existing project in one edit | Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments. |
| [materializePhraseCandidate](generation.md#materializephrasecandidate) | Apply three reviewed parts to the Score in one edit | Check all parts against the same original bytes and receive a separate Core with notes in all three Clips. |
| [materializeRhythmCandidate](generation.md#materializerhythmcandidate) | Verify the beat candidate and apply it to the selected Clip | Check the original Core and get a separate Core with slot Notes added only to the chosen Clip. |
| [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) | Prepare to rebind old generation requests or Context documents after migration. | Review request history and its associated materials to select items for reissue. |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [readDraftAdoption](generation.md#readdraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [readGenerationProviderSubmission](generation.md#readgenerationprovidersubmission) | Recover a generation reply lost after the provider accepted the request. | Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job. |
| [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [validateGenerationCandidate](generation.md#validategenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) | Compare a separately received request with the one stored in a package. | Check the Request bytes at the explicitly supplied member path. |

### OSTF Tools

[See this area on the map](../../../../../OVERVIEW.md#tools)

| API | When to use | What you get |
|---|---|---|
| [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftVelocityHost](tools.md#draftvelocityhost) | Manage velocity previews, commits and Undo in a host. | Keep proposals bound to their project and revision from selection through Undo. |
| [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [encodeDraftScaleContext](tools.md#encodedraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | Check companion documents before requesting velocity, scale or note split edits | Get the OSTFP identity and the path, role and reason for each document that needs review. |
| [negotiateDraftTool](tools.md#negotiatedrafttool) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) | Inspect track and device connections in a mix inventory from the host | Check that IDs, routes and individual catalogs agree at one project revision. |
| [parseDraftNoteSplits](tools.md#parsedraftnotesplits) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [parseDraftToolDescription](tools.md#parsedrafttooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) | Review proposed changes to several devices before committing | Check revisions and values and see the decision for each target and for the batch. |
| [ProjectSyncClient](tools.md#projectsyncclient) | Updated the back view of the tool, I want to destroy the delayed response. | Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting. |
| [ProjectSyncHost](tools.md#projectsynchost) | I want to inform you of the confirmed editing to multiple tools that open the same song. | Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed. |
| [readDraftScaleContext](tools.md#readdraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [stageDraftNoteSplits](tools.md#stagedraftnotesplits) | Assign IDs to a note split and check conflicts before committing. | Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes. |
| [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) | Check for clashes with existing scales or edits before inserting a scale. | Pass the host a proposal checked for revision, IDs and overlapping intervals. |

### DAW extensions

[See this area on the map](../../../../../OVERVIEW.md#daw-extensions)

| API | When to use | What you get |
|---|---|---|
| [AiConnectionManager](generation.md#aiconnectionmanager) | Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting. | Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions. |
| [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) | Send an approved Generation Exchange request through a shared AI connection. | Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request. |
| [ExternalOstfSession](sessions.md#externalostfsession) | Share a song among several extensions in a DAW without OSTF integration. | Use one manager for scoped views, revision-checked edits, Undo and conditional saving. |

### Profiles & evidence

[See this area on the map](../../../../../OVERVIEW.md#assurance)

| API | When to use | What you get |
|---|---|---|
| [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) | Show a third party where a 5.4 projection came from. | Reproduce the projection and create an external report linking it to the source bytes. |
| [authorDraftEvidence](evidence.md#authordraftevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) | Carry reproducibility records forward after changing a file version. | Keep the old observation in history and issue a new claim marked unverified. |
| [checkImplementationOffer](evidence.md#checkimplementationoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [describeCapabilities](evidence.md#describecapabilities) | Discover SDK capabilities when an application starts. | Read this binding's declared operations and conditions as UTF-8. |
| [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [inspectImplementationProfile](evidence.md#inspectimplementationprofile) | Find out what another app declares it supports. | Inspect its profile and local references to identify candidate capabilities. |
| [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | Explain why two recordings cannot be compared | Inspect the mismatched sample rates, channel counts or frame counts of the two operands. |
| [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) | Recheck a reproducibility report against actual data. | Evaluate the match conditions using verified references. |
| [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) | Measure the difference between recordings of different bit depths | Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error. |
| [recomputePackagedObservation](evidence.md#recomputepackagedobservation) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) | Record whether local assets match in the current observation. | Run the comparison under the supported fixed-version conditions and record its result. |
| [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [selectOffer](evidence.md#selectoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [verifyDraftEvidence](evidence.md#verifydraftevidence) | Verify that external evidence describes the intended material. | Compare material identities to identify the evidence target. |
| [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |
| [verifyPcmAuditScope](evidence.md#verifypcmauditscope) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |

### SDK utilities

[See this area on the map](../../../../../OVERVIEW.md#sdk)

| API | When to use | What you get |
|---|---|---|
| [ByteSequence](bytes.md#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [identifyBytes](bytes.md#identifybytes) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [SDK_VERSION](bytes.md#sdk_version) | Check which SDK distribution is installed. | Read the running SDK version. Inspect its capability declaration for supported OSTF document versions. |
| [SdkError](bytes.md#sdkerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |

<a id="公開名一覧--az"></a>
## All public names (A–Z)

| API | When to use | What you get |
|---|---|---|
| [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) | Save new host-extension settings in an existing production session. | Get a package with the extension added to a supported Production document. |
| [addCoreSubtitle](score.md#addcoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) | Add a subtitle to a score that has none. | Get the bytes of the score or project with the subtitle added. |
| [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) | Adopt a generated candidate that uses a DSP fallback render. | Check the fallback asset and binding before proceeding with supported adoption. |
| [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) | Adopt a reviewed generation candidate into a project. | Check adoption conditions and obtain the resulting state. Use validation for inspection alone. |
| [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) | Replace an older render with a verified candidate. | Get the adoption state of the supported render exchange. |
| [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [AiConnectionManager](generation.md#aiconnectionmanager) | Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting. | Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions. |
| [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [assembleEfficientBlob](exchange.md#assembleefficientblob) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) | Check the requirements before restoring saved plug-in state in another host | Checks the original OSTFP, device, renderer and saved state, then reports a refusal reason or the next required check. |
| [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) | Deliver a generated 5.4 Context with the project. | Get a package that contains the specified Context and can be read by another app. |
| [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) | Prepare the same starting material for all musicians. | Create a prepared session snapshot and attach it to a package while preserving the other members. |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) | Specify the input song for a 5.4 generation service. | Create a Context bound to the specified song snapshot. |
| [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) | Prepare a shared score for session participants using 5.4. | Create a prepared 0.7 snapshot linking participants and score, without specifying a start position. |
| [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) | Show a third party where a 5.4 projection came from. | Reproduce the projection and create an external report linking it to the source bytes. |
| [authorDraftEvidence](evidence.md#authordraftevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) | Prepare the same starting material for all musicians. | Create a prepared session snapshot and attach it to a package while preserving the other members. |
| [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) | Use a migrated song as input to another generation request. | Create a new Context checked against the earlier snapshot. |
| [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) | Issue a generation request for the migrated Context. | Retain the new Request and its link to the earlier request separately. |
| [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) | Carry reproducibility records forward after changing a file version. | Keep the old observation in history and issue a new claim marked unverified. |
| [bindOstfpProductionWave](archive.md#bindostfpproductionwave) | Use the original WAV that is unbound in the package again | Get an OSTFP with a new Manifest binding after checking the source ZIP and WAV and retaining the Production references. |
| [ByteSequence](bytes.md#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) | Check that the assets required to accept a change are available. | Match the required resources and identify what still needs to be obtained. |
| [checkImplementationOffer](evidence.md#checkimplementationoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) | Return a Visit to the default Take Group Comp | Stage a candidate that removes one Visit override and keeps the selections for other Visits. |
| [collapseToLite](migrate.md#collapsetolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) | Record a candidate on the job before returning it from a service. | Obtain the commit result and hand over the candidate linked to its request. |
| [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) | Commit progress or termination on a generation service. | Get the committed state update for later queries. |
| [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) | Record a request accepted by a generation service. | Get the committed intake result for subsequent job queries. |
| [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [convertCoreToLite](migrate.md#convertcoretolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convertLiteToCore](migrate.md#convertlitetocore) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [convertOstfpToLite](migrate.md#convertostfptolite) | Check whether a packaged score can be exchanged as Lite. | Try conversion with explicit wrapper handling and retain the source project's identity. |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | Inspect what an OSTFP-to-Lite conversion cannot retain | Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score. |
| [correlateGenerationCandidate](generation.md#correlategenerationcandidate) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [correlateGenerationOffer](generation.md#correlategenerationoffer) | Check a service's offer against a request. | Use the capability match to decide where to send the request. |
| [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) | Send an approved Generation Exchange request through a shared AI connection. | Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request. |
| [describeCapabilities](evidence.md#describecapabilities) | Discover SDK capabilities when an application starts. | Read this binding's declared operations and conditions as UTF-8. |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | Find why a replacement candidate's report cannot be reissued. | Distinguish the errors that blocked reissue in the caller. |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftVelocityHost](tools.md#draftvelocityhost) | Manage velocity previews, commits and Undo in a host. | Keep proposals bound to their project and revision from selection through Undo. |
| [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [EfficientCommitHost](exchange.md#efficientcommithost) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [encodeDraftScaleContext](tools.md#encodedraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) | Convert a position in a draft score or project to another clock. | Evaluate the stored time map. Select the entry point for a standalone score or a package. |
| [expandLite](migrate.md#expandlite) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [expandLiteBytes](migrate.md#expandlitebytes) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [exportNotationMultiMeasureRests](score.md#exportnotationmultimeasurerests) | Check rest grouping before export | Return a migrated score and withhold lossy output until approved. |
| [ExternalOstfSession](sessions.md#externalostfsession) | Share a song among several extensions in a DAW without OSTF integration. | Use one manager for scoped views, revision-checked edits, Undo and conditional saving. |
| [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) | Retain sidecar documents that a 5.4 projection cannot represent. | Extract those members along with the identity of the original ZIP. |
| [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) | Recover the original external file retained during import. | Get the bytes and identity of the selected source in its original media format. |
| [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) | Keep sidecars that need human review after migration. | Extract the relevant 5.4 members as original bytes before rebinding references. |
| [generateBass](generation.md#generatebass) | Propose one bar of bass in the selected Clip | Get one half note and two quarter notes from the requested root and the written fifth. |
| [generateHarmony](generation.md#generateharmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |
| [generateMelody](generation.md#generatemelody) | I want to propose a bar of melody in an existing empty clip | Receive four quarter-note candidates from the chosen chord and register. |
| [generatePhrase](generation.md#generatephrase) | Propose three parts together in one bar | Receive Melody, Bass and Rhythm candidates tied to the same original Core. |
| [generateRhythm](generation.md#generaterhythm) | Generate a one-bar beat for the selected Drum Kit | Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes. |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | Handle a resubmitted generation request. | Use intake history and its decision to relate the new submission to an earlier one. |
| [identifyBytes](bytes.md#identifybytes) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [initializeDraftAdoption](generation.md#initializedraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [insertOstfpDeviceAutomationPoint](archive.md#insertostfpdeviceautomationpoint) | Add a device step automation point at an unoccupied Source Tick. | Returns an OSTFP after checking the original ZIP and adding a normalized value at the specified position while retaining existing points. |
| [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) | Decide whether to accept a participant's state change. | Check the 0.7 event against the revision held by the host. |
| [inspectBoundInventory](exchange.md#inspectboundinventory) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspectCore](score.md#inspectcore) | Display a score's basic information while retaining its original bytes. | Read a supported Core score's title, version, PPQ and unmodified byte sequence. |
| [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) | Find blockers before migrating an older score. | Inspect the original, its version, declared assets and migration blockers. |
| [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) | Inspect a 5.4 package saved in project history. | Read the historical ZIP with a separate size bound. |
| [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) | Reopen a draft project from immediately before an edit. | Select and inspect the desired snapshot. |
| [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) | Check which sidecar documents can be projected to 5.4. | Identify documents that block projection and the reasons. |
| [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes) | Check whether a saved freeze matches its playback interval | Compare Manifest references, embedded PCM frame counts and tempo-derived frame counts, and report mismatches. |
| [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes) | Show saved freeze status in a DAW and check broken references | Read the frozen track, asset ID, end tick and issues with stale Score or asset declarations. |
| [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspectEditionOstfp](archive.md#inspecteditionostfp) | Open a released 6.0 project with its associated documents. | Access the project after checking Manifest 2.0.0 and its bindings to supported documents. |
| [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) | Inspect chunks of a transferred asset. | Read each chunk's identity and position in the target asset. |
| [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) | Read the byte range a peer needs from a large asset. | Use the Blob request to determine which bytes to send. |
| [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) | Inspect an incoming commit request in the host. | Read the requested target and conditions before comparing them with current state. |
| [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) | Return only the portion of a score requested by a peer. | Identify the request target and fragment-selection conditions. |
| [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |
| [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) | Read a collaborator's inventory request. | Inspect what was requested to prepare the response. |
| [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) | Inspect what a received project inventory covers. | Read the declared transfer targets before fetching assets. |
| [inspectEfficientProposal](exchange.md#inspectefficientproposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) | Query the state of an earlier edit transaction. | Return the specified transaction's state using the request and its state snapshot. |
| [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) | Choose a generation service for a request. | Read the features and conditions declared by the provider. |
| [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) | Trace a generation job's state changes. | Read recorded transitions, intermediate updates and the terminal result. |
| [inspectGenerationJobState](generation.md#inspectgenerationjobstate) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) | Inspect project materials referenced by a generation exchange. | Inspect supplied materials for comparison with candidate or request references. |
| [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [inspectImplementationProfile](evidence.md#inspectimplementationprofile) | Find out what another app declares it supports. | Inspect its profile and local references to identify candidate capabilities. |
| [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) | Open a standalone score specifically as Core 6.0.0. | Inspect the header and supported scope, and retrieve the original bytes and basic information. |
| [inspectNativeCoreDraft](score.md#inspectnativecoredraft) | Open an early experimental Core document. | Use the reader for the draft identifier to obtain the original bytes and a score overview. |
| [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) | Open a project written in a specific candidate or early draft version. | Inspect supported content and access the original package and embedded documents. |
| [inspectOstfp](archive.md#inspectostfp) | Explore the score and resources inside a project. | Open with the version-specific entry point to inspect embedded scores, members and resource references while retaining the original bytes. |
| [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) | Identify renders affected by choosing another vocal take. | Find the saved comp ID and the render references to review. |
| [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) | List documents and assets a host must handle before loading. | List the package contents. The host retrieves external assets. |
| [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) | Assess an older project before migration. | Inspect the original, score and package versions, documents, assets and blockers. |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) | Pass production host-extension data to a compatible adapter. | Identify the extension payload and its document. The adapter interprets its internal format. |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | Check companion documents before requesting velocity, scale or note split edits | Get the OSTFP identity and the path, role and reason for each document that needs review. |
| [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) | Check whether a separately obtained audio asset is the one a project requires. | Compare bytes already obtained by the host with the declaration. The caller controls retrieval. |
| [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) | Use expression to propose a MIDI note velocity. | Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note. |
| [LiteCollapseError](migrate.md#litecollapseerror) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [makeEfficientProposal](exchange.md#makeefficientproposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [makeFullProjectInventory](exchange.md#makefullprojectinventory) | List the files required to hand over a project. | Build a whole-package inventory and compare it with what the recipient already has. |
| [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) | Share the contents of a musical snapshot for generation or collaboration. | Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes. |
| [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) | Verify that a history file is the recorded original. | Compare the declared identity with the actual bytes. |
| [materializeBassCandidate](generation.md#materializebasscandidate) | Verify the bass candidate and create a separate Core | Check the original Score and selection and receive Core with Notes added only in the target Clip. |
| [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) | Check a chord candidate against the base Score and prepare a Core for review | Verify scope, candidate and source bytes to obtain a Core with only its chord array extended. |
| [materializeMelodyCandidate](generation.md#materializemelodycandidate) | I want to verify a melody proposal and prepare a Core for review | Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip. |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | I want to apply a chord candidate to a copy of an existing OSTFP | Check both OSTFP and Core identities and return bytes with updated production references and Manifest hashes. |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | Apply a Melody candidate to a clip in an existing project | Check the original OSTFP and Core identities and receive a new OSTFP that preserves supported mixer routing and attachments. |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | Apply a three-part Phrase to an existing project in one edit | Check the original OSTFP and Core, then adopt all three candidates together. Return a separate OSTFP that preserves supported mixer routing and bound attachments. |
| [materializePhraseCandidate](generation.md#materializephrasecandidate) | Apply three reviewed parts to the Score in one edit | Check all parts against the same original bytes and receive a separate Core with notes in all three Clips. |
| [materializeRhythmCandidate](generation.md#materializerhythmcandidate) | Verify the beat candidate and apply it to the selected Clip | Check the original Core and get a separate Core with slot Notes added only to the chosen Clip. |
| [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) | Migrate a standalone 5.4 score to a supported 6.0 draft format. | Identify and retain both migrated Core and original 5.4 materials. |
| [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) | Upgrade an older score together with locally supplied recordings | Match every resource by ID and recover the converted score with its original relative URIs and the checked files. |
| [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) | Create a draft-format package from a 5.4 project. | Get a migrated ZIP for a supported version and trace it back to its source. |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | Identify why a MusicXML tempo import failed | Use the code to distinguish invalid inputs, changes after preview, and tempo conflicts. |
| [negotiateDraftTool](tools.md#negotiatedrafttool) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [openProject](archive.md#openproject) | Open a score or project while retaining its original bytes. | Detect format and version from the bytes. Access the standalone score or use a package handle to reach its score and assets. |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | Identify dependent package documents before changing note velocities. | Read the package identity and see which documents need review and why. |
| [packageScore](archive.md#packagescore) | Give someone a standalone score as a project. | Get an OSTFP that preserves the original score, adds a Manifest and has been read back. |
| [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) | Inspect track and device connections in a mix inventory from the host | Check that IDs, routes and individual catalogs agree at one project revision. |
| [parseDraftNoteSplits](tools.md#parsedraftnotesplits) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [parseDraftToolDescription](tools.md#parsedrafttooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | Explain why two recordings cannot be compared | Inspect the mismatched sample rates, channel counts or frame counts of the two operands. |
| [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) | Check whether a 5.4 project meets migration requirements. | Assess eligibility and coverage while preserving the original ZIP. |
| [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) | Prepare to rebind old generation requests or Context documents after migration. | Review request history and its associated materials to select items for reissue. |
| [preflightEditionOstfp](archive.md#preflighteditionostfp) | Check available operations and required checks before opening an OSTFP | Assess exact retention, reading, preview, editing, rendering and real-time execution individually. |
| [preflightPortableDspSerial](audio.md#preflightportabledspserial) | Check a saved DSP graph before loading audio | Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render. |
| [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewCoreTitleEdit](score.md#previewcoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) | Review proposed changes to several devices before committing | Check revisions and values and see the decision for each target and for the batch. |
| [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo) | Review MusicXML opening tempo before importing it into Core | Review playback and printed tempos, both artifact identities, and the locations of omitted elements. |
| [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, visit order and changed members. |
| [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat) | Review a MusicXML repeat before importing it into an existing Core score | Inspect the measure map, Visit order and SHA-256 values of all three inputs. |
| [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) | Preview adding a subtitle to a song that has none. | Get a preview that can be compared with the original identity. |
| [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) | Preview replacing an existing subtitle. | Compare the original score with the preview of the replacement. |
| [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) | Preview adding or removing the score subtitle. | Compare the field before and after the proposed change. |
| [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) | Preview a title change before committing the edit. | Compare the before and after identities. For a package, also check the impact on related documents. |
| [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [projectCoreToLite](migrate.md#projectcoretolite) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [projectOstfpToLite](migrate.md#projectostfptolite) | Export a score-only project as a Lite chart for the band | Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion. |
| [projectOstfpToScore](migrate.md#projectostfptoscore) | Send only a project's score to another app. | Extract the current score and retain the original OSTFP separately. |
| [ProjectSyncClient](tools.md#projectsyncclient) | Updated the back view of the tool, I want to destroy the delayed response. | Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting. |
| [ProjectSyncHost](tools.md#projectsynchost) | I want to inform you of the confirmed editing to multiple tools that open the same song. | Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed. |
| [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [readBlobRange](exchange.md#readblobrange) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [readCoreLyricWindow](score.md#readcorelyricwindow) | Display the selected track’s lyrics alongside its notes in a vocal editor. | Find overlapping notes and follow the original IDs to see which notes share a syllable. |
| [readCoreMidiEventWindow](score.md#readcoremidieventwindow) | Show CC, aftertouch and bend points for a selected clip in a controller lane. | Read each saved MIDI value and its original position within the selected passage. |
| [readCoreNoteWindow](score.md#readcorenotewindow) | Find saved notes sounding in a piano-roll selection. | Read each overlapping note's track, clip, pitch or drum slot and original start and end ticks, including notes that began before the selection. |
| [readCorePhonemeWindow](score.md#readcorephonemewindow) | Show where a singer starts a consonant before the note. | Get each written phoneme with its complete score interval, clip offset and lyric unit. |
| [readCoreSourceFramePositions](archive.md#readcoresourceframepositions) | Map Score events through tempo changes to audio sample positions | Integrates frames from the original BPM values and returns exact fractions and rounded positions. |
| [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions) | Place WAV note candidates on the score from the WAV origin | Convert audio frame positions to reduced Source Tick fractions through tempo changes. |
| [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) | Show the notes selected on each pass through a repeated bar. | For overlapping notes, read the Visit ID, source position, pitch or drum slot and playback start/end ticks after per-track fixed or silent Parts and cuts. |
| [readDraftAdoption](generation.md#readdraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [readDraftScaleContext](tools.md#readdraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [readGenerationProviderSubmission](generation.md#readgenerationprovidersubmission) | Recover a generation reply lost after the provider accepted the request. | Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job. |
| [readLiteNoteWindow](migrate.md#readlitenotewindow) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |
| [readNotationMultiMeasureRests](score.md#readnotationmultimeasurerests) | Get multi-measure rest ranges for display | Return the start and exclusive end of each multi-measure rest in written order. |
| [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) | Extract a specific score or sidecar exactly as stored. | Get the document bytes after checking the declared path and digest. |
| [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) | Recheck a reproducibility report against actual data. | Evaluate the match conditions using verified references. |
| [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) | Measure the difference between recordings of different bit depths | Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error. |
| [recomputePackagedObservation](evidence.md#recomputepackagedobservation) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) | Record whether local assets match in the current observation. | Run the comparison under the supported fixed-version conditions and record its result. |
| [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) | Remove one specified host extension from a project. | Get the package with the uniquely identified extension removed. |
| [removeCoreSubtitle](score.md#removecoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [removeOstfpDeviceAutomationPoint](archive.md#removeostfpdeviceautomationpoint) | Remove one point from a device's step automation. | Returns an OSTFP after checking the original ZIP and removing the point at the specified Source Tick while retaining other points. |
| [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) | Remove a saved subtitle. | Get output with the subtitle field removed. |
| [renderPortableDspSerial](audio.md#renderportabledspserial) | Process audio with a saved DSP graph and optionally give the compressor a separate detector signal | Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID. |
| [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceCoreSubtitle](score.md#replacecoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceCoreTitle](score.md#replacecoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) | Keep evidence linked to the current Manifest after renaming a project. | Get the renamed package with the affected evidence bindings updated. |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpDeviceAutomationPoint](archive.md#replaceostfpdeviceautomationpoint) | Edit one saved step automation point for a device. | Returns an OSTFP after checking the original ZIP and updating the normalized value at the specified Source Tick and the Production document hash. |
| [replaceOstfpPluginState](archive.md#replaceostfppluginstate) | Save an edited state in an existing plug-in slot. | Returns an OSTFP after checking the original ZIP and device identity and replacing only the state asset bound exclusively to that slot. |
| [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) | Correct the wording of an existing subtitle. | Get output containing the replacement subtitle. |
| [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) | Change the song title stored in a score. | Get the updated score in a supported format. An OSTFP package has a separate title. |
| [replaceOstfpSidechainGain](archive.md#replaceostfpsidechaingain) | Save the static signal gain into a compressor or other detector | Check the base ZIP, connection ID and target device ID to obtain an OSTFP with the updated connection gain and Production document digest. |
| [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [resolveEfficientFragment](exchange.md#resolveefficientfragment) | Locate the local data requested in a fragment request. | Resolve the selector to prepare the response. |
| [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) | Use a transferred chunk's payload as bytes. | Extract data from the received fragment for reconstruction. |
| [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) | Read an expression lane at a score position. | Evaluate the supported lane with its saved interpolation rule before applying the value to its target. |
| [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [SDK_VERSION](bytes.md#sdk_version) | Check which SDK distribution is installed. | Read the running SDK version. Inspect its capability declaration for supported OSTF document versions. |
| [SdkError](bytes.md#sdkerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [selectOffer](evidence.md#selectoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) | Set a subtitle in a standalone 6.0 score or supported package. | Receive the edited output separately from the original input. |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | Change a draft score title or subtitle and keep dependent documents consistent. | Apply supported metadata edits and reissue evidence. Edit options govern associated renders. |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [stageCoreNotePlacements](score.md#stagecorenoteplacements) | Stage reviewed pitches and times in an empty melodic Clip | Verify the destination and original bytes, reject overlaps and return a candidate with only the Note array changed. |
| [stageDraftNoteSplits](tools.md#stagedraftnotesplits) | Assign IDs to a note split and check conflicts before committing. | Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes. |
| [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) | Check for clashes with existing scales or edits before inserting a scale. | Pass the host a proposal checked for revision, IDs and overlapping intervals. |
| [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) | Save a verified render as freeze audio | Keep the original assets and get an OSTFP candidate with the audio, Manifest references and Production record. |
| [stageDraftTrackRerender](archive.md#stagedrafttrackrerender) | Switch a frozen track to a new render | Get an OSTFP save candidate with a replacement freeze for the selected track, keeping the old WAV and other tracks. |
| [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze) | Unfreeze a track while keeping the current mixer settings | Get an OSTFP save candidate with one freeze record removed and renders and other freezes preserved. |
| [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall) | Unfreeze every track in the project at once | Check all original inputs and get an unfreeze candidate and track list with renders and mixer settings preserved. |
| [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo) | Stage a Core candidate from reviewed MusicXML with its opening tempo | Check both inputs and return a candidate and conversion report according to the omission policy. |
| [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat) | Apply a reviewed MusicXML repeat to OSTFP | Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact. |
| [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat) | Apply a reviewed MusicXML repeat to Core playback order | Checks all three inputs and returns a candidate containing the new repeat plan and the original score data. |
| [stageNotationBeams](score.md#stagenotationbeams) | Group beams by beat and split them before selected notes | Records beams and partial beams per voice and returns a score candidate with playback preserved. |
| [stageNotationCourtesyAccidentals](score.md#stagenotationcourtesyaccidentals) | Add courtesy accidentals to principal or grace notes | Return a candidate score with courtesy signs in the selected enclosures while preserving pitch. |
| [stageNotationEnding](score.md#stagenotationending) | Shorten the last measure to complement a pickup and add a final barline | Return a candidate with the final measure, right barline, clip ends and song end updated while keeping playback notes intact. |
| [stageNotationGraceNotes](score.md#stagenotationgracenotes) | Place grace notes before or after a note and choose their slash and displayed value | Return a candidate score with ordered grace notes, preserving principal note timing and duration. |
| [stageNotationJump](score.md#stagenotationjump) | Return to the beginning or Segno, then stop at Fine or continue to the Coda | Return a candidate with D.C. or D.S. directions, targets and an updated finite order including repeats. |
| [stageNotationMarks](score.md#stagenotationmarks) | Attach dynamics and articulations to notes and show changes in intensity | Return a candidate with updated note markings and hairpins while preserving playback notes. |
| [stageNotationMelody](score.md#stagenotationmelody) | Enter a melody that crosses barlines and save both its performance and notation | Adds rests and ties per voice and records the upper and lower voices on the same staff in separate tracks. Each voice can specify chords of up to eight notes, single and double dots, and triplets or quintuplets per beat. |
| [stageNotationMultiMeasureRests](score.md#stagenotationmultimeasurerests) | Group consecutive silent measures into one multi-measure rest | Return a candidate score with rest display ranges, preserving measures and playback positions. |
| [stageNotationPhrasing](score.md#stagenotationphrasing) | Shape phrases with slurs and add trills or fermatas | Return a candidate with updated slurs, ornaments and pauses while preserving dynamics and playback notes. |
| [stageNotationRepeats](score.md#stagenotationrepeats) | Write repeats and first and second endings and play them in order | Return a score candidate with updated repeats and finite playback order without duplicating the source notes. |
| [stageNotationRests](score.md#stagenotationrests) | Split or combine rests in each voice | Return a candidate score with rests at the chosen positions and durations while preserving playback notes. |
| [stageNotationSpelling](score.md#stagenotationspelling) | Edit the key signature and note spelling in each measure while preserving playback | Calculates accidentals for each staff from the key signature and requested pitch spellings, and returns an editable score candidate. |
| [stageNotationSplits](score.md#stagenotationsplits) | Split and tie written notes while preserving playback | Return a candidate score with notes or chords split and tied at the selected positions. |
| [stageNotationTransposition](score.md#stagenotationtransposition) | Create a part for a transposing instrument while preserving the sounding pitches in playback | Sets the written-to-sounding interval and returns a score candidate with updated notation, including key signatures and tied notes. |
| [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) | Use another take or silence for one repeat of a section | Stage a candidate that saves one Visit's Comp choice and keeps the Take Group default and other Visit choices. |
| [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) | Change the starting frame and length played from a bound WAV | Check the source identity and frame range to prepare an OSTFP candidate. The host controls commit and Undo. |
| [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove) | Move a bound Audio Region to another position in the song | Prepare an OSTFP candidate starting at the selected Source Tick. The region duration and WAV crop are preserved. |
| [stagePianoScore](score.md#stagepianoscore) | Enter both piano hands on the grand staff and move notes to another staff while keeping the same playing hand | Combines treble and bass staves in one part and returns a score candidate with only the display staff changed for the selected notes. Each hand can use single and double dots and different tuplets. |
| [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) | Apply reviewed host-extension settings to a project. | Get a package with the extension payload updated. The host interprets it and decides compatibility. |
| [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validateCoreInterchange](score.md#validatecoreinterchange) | Inspect external source material and its targets in a score. | Check original references, digests and targets to identify required resources and deferred targets. |
| [validateCoreResourceStructure](score.md#validatecoreresourcestructure) | Show where resource declarations in a standalone score are invalid. | Inspect the resource entries and locate structural issues using their diagnostics. |
| [validateCoreSongReferences](score.md#validatecoresongreferences) | Check the melody track or lyrics document referenced by a song. | See whether the inspected Song references resolve. |
| [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) | Check a specialized track's references before opening it. | Determine whether its voice, document or other targets resolve. |
| [validateCoreTakeGroups](score.md#validatecoretakegroups) | Check takes and the saved comp before switching takes. | Inspect take references, ranges and selections. Choose the function for the document version and use diagnostics to find errors. |
| [validateCoreVocalReferences](score.md#validatecorevocalreferences) | Check lyrics, voices and notes before handing data to a singing application. | See whether the inspected vocal references match their targets in the score. |
| [validateDraftAudioModel](archive.md#validatedraftaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [validateEditionOstfp](archive.md#validateeditionostfp) | Open a 6.0 project and find issues in takes or companion documents | Use the report to find the package member and JSON Pointer. |
| [validateGenerationCandidate](generation.md#validategenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [validateNativeOstfpHistory](score.md#validatenativeostfphistory) | Inspect the edit history stored in a package. | Trace each history entry to its saved target to find inconsistencies. |
| [validateOstfp](archive.md#validateostfp) | Explain which step failed when opening a project. | Use diagnostics to see how far ZIP, Manifest and reference inspection progressed. |
| [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) | Check a saved Audio Model and its render references before replaying nondestructive edits. | Find the inspected scope, diagnostic locations and deferred renders. Inspection does not generate a waveform. |
| [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) | Catch broken take group or comp references before playback. | Locate membership and selection problems in a supported Production document. |
| [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) | Find invalid resource declarations in an embedded score. | Use the member and diagnostic location to find the declaration to correct. |
| [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) | Catch errors in asset lists and resource bindings before loading them. | Locate structural errors in Manifest asset and binding entries. |
| [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) | Validate the Manifest document on its own. | Locate structural issues in the Manifest independently of package validation. |
| [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) | Check resource entries across score and DSP documents. | Get structural issues grouped by supported document. |
| [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) | Verify session state from start and stop records. | For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host. |
| [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) | Verify the provenance of a render migrated to a candidate format. | Repeat migration from historical draft materials and compare the target ZIP byte for byte. |
| [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) | Preview replacing a stale DSP fallback render. | Compare the existing fallback with its proposed replacement before deciding on adoption. |
| [verifyDraftEvidence](evidence.md#verifydraftevidence) | Verify that external evidence describes the intended material. | Compare material identities to identify the evidence target. |
| [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) | Verify session state from start and stop records. | For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host. |
| [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) | Check that a session snapshot refers to this project before playing. | Verify its binding against the supplied materials. |
| [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |
| [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) | Compare a separately received request with the one stored in a package. | Check the Request bytes at the explicitly supplied member path. |
| [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |
| [verifyPcmAuditScope](evidence.md#verifypcmauditscope) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |
| [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) | Split an authored note in a standalone score. | Get Core with the selected clip note split. Specify start, end and velocity for each attack. |
| [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) | Adjust the accents of selected notes in a standalone score. | Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved. |
| [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) | Change which audio comp will be selected when the project reopens. | Get a package with the saved selection updated. The playback engine assembles the audio for that selection. |
| [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) | Save note splits in an OSTFP project that also contains assets. | Check the input ZIP identity and supported layout, then get a ZIP with the clip edits and related bindings updated. |
| [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) | Save note velocity edits inside an OSTFP project. | Get a ZIP with the selected velocities and affected bindings updated for a supported package layout. |
| [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
