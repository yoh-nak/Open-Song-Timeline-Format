<a id="入力検査と変換の境界ostf-60-開発草案"></a>
# Inspection and conversion limits in the 6.0 draft

[![English](../../../../images/nav/lang-en.svg)](INSPECTION_AND_CONVERSION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/INSPECTION_AND_CONVERSION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/INSPECTION_AND_CONVERSION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/INSPECTION_AND_CONVERSION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/INSPECTION_AND_CONVERSION.md)



<a id="d6-110--60採用"></a>
## D6-110 · 6.0 adoption

In the implementation that receives single Score and OSTFP at a common SDK entrance, keep the original bit and select the processed version based on the input declaration. Core 5.4.0 and 6.0.0, Manifest 1.4.0 and 2.0.0 do not require the original app or extensions to choose. The scope, limit and diagnosis for individual versions shall also apply when the version is specified and opened.[Comprehensive API.](../../sdk/API_REFERENCE.md)

5.4 of `docs/SDK_CONTRACT.md` 2–4 and 8–9 `docs/IMPLEMENTATION_PROFILES.md` § 3, § 7, § 9 distinguishes the original and analytical values, capacity and basis, conversion and loss. In M1, it allows you to identify what stage the result has been received from the same SDK client to Validator/Converter/DAW, from the only client to the same SDK.

| Processing | Meaning of the result. |
|---|---|
| The input test. | Returns the original and read scope. It shows the range according to the subject of the test, such as the core's song information, the physical structure of ZIP. Differentiate input limit, structural defects, and non-response forms by diagnosis. |
| Validator | Complete structure, reference and meaning testing. The package verification deals with physical ZIP, Manifest and real members' response, digest, and documentary references. If the necessary steps are not examined, the appropriate judgment shall be retained. |
| The original preservation. | Return the original full line. Hash and length correspond to the original bit line. |
| Converter | Input and output form and version, conversion direction, expressed items and similar, untransparent maintenance and loss. Really converted output gives new job identification. |

5.4 Structure, mandatory meaning and transition rules shall be ⁇ ined. Scheme changes by this rule, 6.0 format identificator, and the addition of native loss reports is zero at the moment. The future conversions will define the target direction rules individually and reuse if the default report for 5.4 Interchange or Lite can be applied.

The standards. `examples/02-expanded-song.ostf` For example, Core 5.4.0, the song name, PPQ, and`original` Save it in another file. The M1 source implemented this pathway and the OSTFP’s top local header testing in both languages. The limitations of the test are listed in the SDK API. This paragraph is the first example of M1. The current exam results.[The development progress.](../../docs/PROGRESS.md)to record it.

[SDK API](../../sdk/API_REFERENCE.md) · [Compatibility and Transition.](COMPATIBILITY_AND_MIGRATION.md)

<a id="musicxml冒頭テンポの読み取り案"></a>
## Draft extraction of the initial MusicXML tempo

Before importing the initial MusicXML tempo, extract the written beat unit and dots, its quarter-note equivalent, the explicit playback tempo, the selected value and its source. If a dotted quarter = 90 and `sound tempo="108"` share the initial direction, preserve the display and select 108 BPM for playback. Without a sound value, propose the converted 135 BPM. Report a diagnostic for later changes, competing directions, playback-pass restrictions or unsupported notation.

The Python reference tool verifies the distinction between notation and playback in §6 of the pinned 5.4 MusicXML Mapping. Core writing, general conversion and retention of the original in a project are separate work. The caller retains the MusicXML source. The specification and schema have no change from this exercise. [Supported inputs, diagnostics and examples](../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

The authored Core fixture stores 108.125 BPM in `timeline.tempoChanges[0]` at tick 0 and dotted quarter = 90 in `notation.marks[0].tempo`. The Notation anchor identifies the measure start. Preview checks tick 0 and the explicitly mapped measure to distinguish exact reuse, insertion and conflict. Staging rechecks both input digests and conditions and preserves unrelated JSON bytes. If both values can be reused it returns the original Core bytes. Saving to the original path is a separate operation. [Staging and diagnostics](../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

In the conditional Save example, the host checks the proposal's project revision and Core byte identity. SQLite replaces the saved revision conditionally. After reload, restage from the new Core. A proposal from an old revision remains stale even when Undo restores identical bytes. Both reference hosts compare revisions, saved SHA-256 and both tempo values at each step. [Save conflict, Undo and Redo](../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

The OSTFP prototype supports bundled Core, local assets and a Production Session limited to static routing. It updates Core SHA-256 in Manifest and Production and applies the changed Production SHA-256 to its Manifest declaration. Media bytes and bindings stay intact. Because tempo affects playback time, automation, audio placement, renders and sessions require review rather than digest updates alone. Core with document and revision IDs likewise requires separate revision handling and review of companions. The example follows the pinned 5.4 §26 distinction between Score revisions and document rebinding, with no adopted format or schema change. [OSTFP staging and rebinding](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

Conditional OSTFP Save rejects a stale proposal if the initiating ZIP differs from the current ZIP, even when bundled Core SHA-256 matches. Both reference hosts reproduce a competing Manifest title edit and check Save after reload, exact ZIP Undo and Redo, WAV bindings, routing and reference hashes. [OSTFP Save and restore](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

The pinned 5.4 Production Session `native` example preserves both start tick and selected WAV frames. From 120 to 108.125 BPM, tick 480 moves from 1/2 to 96/173 seconds. Both read from source frame 2000 and preserve the source bytes. At the slower tempo the window ends before the region. The import prototype requires Production review for this change. [Recording region timeline](../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

During native Visit frame and Comp crop inspection, the SDK integrates the original decimal BPM as exact fractions. At 480 PPQ, 120.1 BPM and 9,608 Hz, one tick advances ten frames exactly. The inherited rules govern exhaustion of the selected window.

Before applying a tempo change to a recording, compare the time in seconds, source-frame boundary and silent tail under unchanged tick and source-frame anchors. The prototype covers static routing and one native region without fades with a resolvable PCM WAVE. Later tempos remain. Applying the change requires explicit acceptance of the time and silent tail. The review is read-only and identifies the OSTFP, Core, MusicXML and WAV by digest. Rebinding other time-dependent data such as multiple regions or Comp is separate. [Preview before applying](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

The acceptance record retains `reviewSha256` and the four input SHA-256s. The verifier recalculates from the same files and compares the complete report identity, including times and source-frame windows. Changing only the Manifest or reserializing MusicXML invalidates the record. The host owns user identity and authorization. Staging an OSTFP and saving are separate from verifying the accepted review. [Create and verify acceptance](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

Staging checks the acceptance and updates only the initial playback tempo token and necessary hashes. It preserves WAVs, region ticks and frames, later tempos and printed tempo. It reopens the candidate ZIP to verify the accepted seconds and silent tail. A no-op returns the original ZIP. [Stage from the accepted recording review](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)

Even a Manifest-only change makes the acceptance stale. Review the new ZIP and save a newly accepted candidate. Undo restores the other writer's exact ZIP and pre-import recording positions. Redo restores the imported ZIP and accepted positions. [Conditional Save and restore](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

The read-only example compares multiple native recordings by channel. A recording wholly beyond the changed tempo interval may move in seconds while its duration and source frames stay the same. Acceptance binds the full comparison and WAV digests in report order. Reopen the candidate OSTFP to verify each region's channel, source frame range, WAV and placement against the review. [Stage several recordings](../../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

The Python and JavaScript reference hosts independently save from the same original ZIP and candidate. JavaScript derives seconds and silent tails from native Visit frame positions and compares them with the accepted review. The hosts compare saved ZIP identities and reread the other's SQLite Save receipts.

<a id="54-audio-modelの検査範囲"></a>
## 5.4 Audio Model testing range

Fixed 5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 requires all dependency pins. Additional Source Pins that match the known and digest are also accepted. §9.1 For the AUDIO-PLAY-01 delta, the range and channel sample line 1 to 1 correspondence is tested as indicated in the trial. For example, the layout matching that divides one original area into multiple output regions is ⁇  as unresponse. The original job storage and transfer treatment is as usual, and no scheme changes.

<a id="performance-visit全区間への拡張案"></a>
### Expansion of Performance Visit to all areas

The subject of the test is specified in a limited Visit and its half-open interval, and divided by a Tick where the start, end and storage options of the region change. Each part of the area matchs the target range and the choice of original and output. For example, if the output region is selected from Tick 240, the same conformity assessment does not apply to both sides of the range [0, 480]. If the change point is not determined, the test will be kept and the testable range will be returned. 5.4 AUDIO-PLAY-01 and stored format are standard. Both SDK's 6.0 testing also includes the shift points of Step Mutation Automation in the participating region. The number of areas and the number of boundary comparisons are limited by the calling side. The area testing error includes the Visit relative half-open interval, the starting point score tick, Render and Edit Plan ID. The output of the unresolved plan can be kept in the unselected Comp. The area where the output is selected on Visit does not meet the reproduction conditions. There is no change in hereditary data or scheme.

Select SaveComp and differentiate the StepMut of the normal region. In accordance with AUDIO-PLAY-01, if there is a mutter train in the participating region of the valid Render storage, it will report participant-mute-automation within the valid zone. For example, the diagnostic zone where the output is disabled with Tick 1 and remute with Tick 2 is [1, 2) . Unselected areas will continue the testing. It also ⁇ ins hereditary rules that refuse automation to the controlled region.
