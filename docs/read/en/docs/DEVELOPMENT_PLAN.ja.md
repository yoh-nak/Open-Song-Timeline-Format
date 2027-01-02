<a id="ostf-60-開発計画"></a>
# OSTF 6.0 development plan

[![English](../../../images/nav/lang-en.svg)](DEVELOPMENT_PLAN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/DEVELOPMENT_PLAN.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/DEVELOPMENT_PLAN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/DEVELOPMENT_PLAN.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../DEVELOPMENT_PLAN.ja.md)



<a id="ostf-toolsの実装を優先"></a>
## Implementation of OSTF Tools.

SDK 0.13.0 was published after verifying backward compatibility with 0.12.0 and distribution in three environments. For SDK 1.0, finalize the operations and environments covered by stability guarantees, then check the public APIs and packages from the actual candidate commit. Independent DAW interoperability for OSTF Tools uses the DAW's own operation records. [SDK 0.13.0 publication record](../../../releases/receipts/SDK-0.13.0.json) · [Verification by API group](../sdk/API_ARCHITECTURE.ja.md#sdk-1-0-evidence)

OSTF Tools plug-in format adapters target VST3, CLAP and Audio Units (AU). The Audio Units reference tests use AUv3 on macOS.

AAX is outside the adapter specification, implementation and conformance scope. An existing `aax` value in a Production Session records the format of a saved device.

The Windows VST3 reference test confirmed that switching subscriptions discards old notifications and follows revisions within the new read scope. Next, reproduce that switch through an independent DAW's control path together with edit, Save and Undo. [Native test diagram](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

The Windows WAL reference test covered reopening after saving velocity, reconnecting VST3, editing the song title, Undo and Redo, and applying a VST3 proposal after Redo while rejecting a proposal outside the grant. [Diagram and reference code](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

One synchronization interoperability suite remains on a third-party DAW. The checker compares notifications and reads for two real DAW subscriptions against the saved and reopened OSTFP. Running it requires a DAW-side integration because the current environment has no compatible adapter. If it reveals a defect, rerun the relevant checks after fixing it. [Verify synchronization in an external DAW](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Audio Analysis

Support effects, analysis plug-ins, tracks, mixers and instruments with independent level and spectrum measurements. Keep pitch detection and source separation optional.

Use reference measurements for restoration, recording diagnostics and effect comparisons. Evaluate hum, clicks, clipping, sibilance, stereo compatibility and masking separately from corrective processing.

Keep spoken cues tied to their source channel and layer. Evaluate speaker attribution, lyric alignment, searchable regions and reviewed subtitle export independently.

Test attacks on sustained backgrounds separately from silence boundaries. Compare the detected windows with reviewed drum, breath and consonant markers before using them as edit points.

Compare mono cancellation and smoothed levels by band. Separate the cost of ingesting PCM from reading live meters and test variable block lengths.

Develop Audio Analysis as a shared SDK component. Define PCM windows, clocks and missing estimates first. Develop pitch editing and source separation alongside their specialized analyses. Check source identity before reusing observations.

Verify waveform summaries by band marker ID without exporting PCM.
Verify saved band marker proposals before selecting candidates for audition by ID.
Verify read-only marker proposals for simultaneous ranges with exact Source Tick endpoints and band evidence.
Verify synchronized stereo and mono PCM extraction for simultaneous ranges from pinned band history.
Verify re-evaluation of band correlation thresholds from saved history without reading audio again.
Verify the duration of simultaneous negative correlation in source frames without double-counting overlapping bands.
Verify grouping overlapping negative-correlation intervals for review while retaining individual band evidence.
Verify contiguous negative-correlation intervals by band with level floors and explicit frame boundaries.
Verify optional per-channel level floors for flagging weak band correlations while preserving measurements.
Verify per-band zero-lag L/R correlation alongside energy balance for in-phase, inverted and silent channels.
Verify left/right energy balance and level differences by band, including one-sided and silent inputs.
Verify separate left and right band RMS and dBFS against independent channel samples.
Verify band RMS levels normalized to actual source frames, including partial final points.
Verify optional Source Tick conversion for all band history boundaries across tempo changes using the pinned score.
Verify time-resolved band retention with source frame ranges and agreement with selection totals.
Verify band retention for a whole selection without requiring a detected loss interval, including silence and in-phase material.
Compare input and retained mono energy within each frequency band, including silent bands.
Verify frequency-band evidence for high-energy mono losses against independent synthetic tones.
Check ranking of mono loss intervals by lost energy for prioritized comparison.
Verify a single WAV snapshot for comparing multiple selected loss intervals with independent margins.
Verify optional pre/post audition frames clipped to the measured selection.
Verify synchronized stereo and mono PCM extraction from a loss interval in a saved direct selection without a prior marker.
Verify repeatable threshold changes on saved direct stereo measurements without reading audio again. Reject modified evidence and stale selection IDs.
Verify mono loss interval detection directly on arbitrary stereo selections without prior alerts, including silent gaps and short tails.
Verify full-band stereo and mono retention measurements for arbitrary source frame selections without a prior alert candidate.
Compare the original stereo interval with a synchronized half-sum mono preview and verify its power against the saved measurements.
Verify exact PCM audition of one mono loss interval against original frames, rejecting changed source bytes.
Resolve a selected mono loss interval to its original evidence windows and reject modified ranges or stale references.
Compare interval-only output with full mono loss review, retaining frame ranges, Source Ticks and evidence links. Measure JSON size for both.
Re-evaluate mono loss thresholds on verified saved window measurements without repeating PCM analysis. Check parity with a fresh replay.
Check optional minimum input power and minimum run length for mono loss review, preserving short final windows and gaps.
Identify contiguous windows below a caller-selected mono retention threshold, excluding silence and preserving source frames.
Check mono fold-down level change against direct half-sum PCM, distinguishing silence from complete cancellation.
Compare stereo measurements of marker spans alone with audition spans including context and verify their respective source ranges.
Verify aggregate stereo measurements across selected auditions without counting overlapping frames twice or including gaps.
Check existing stereo correlation and Mid/Side measurements for full audition windows against original PCM, including silence and one silent channel.
Verify bounded synchronous L/R sample pairs for stereo scope displays against original audio frames.
Check saved waveform views against the current proposal and detect stale or modified summaries before reuse.
Compare merged waveform windows with direct PCM at coarser resolutions, including ties and short tails.
Check existing waveform summaries for selected clips and verify per-channel extrema against original frame ranges.
Verify ordered batch retrieval of multiple marker IDs in one replay and reject duplicates.
Verify source PCM retrieval by marker candidate ID and reject stale selections after remapping or reanalysis.
Derive read-only stereo review marker candidates with exact source frames, Source Tick ranges and evidence, without applying edits.
Map rechecked stereo audition ranges to Source Tick using explicit frame-zero placement and the existing unwarped score clock.
Recompute stereo review groups from the bound WAV and settings to check saved evidence before audition.
Verify bounded audition ranges against source PCM frames with stereo WAV fixtures and reject mismatched source identities.
Check audition context padding in source frames while respecting measured ranges, pending tails and seek boundaries.
Group overlapping review intervals for audition while retaining band evidence and separating source and seek boundaries.
Build read-only alert intervals from source transitions, keeping interrupted and unavailable endings distinct.
Map per-band alert transitions to source frames across variable stereo blocks, seeks and unavailable readings.
Compare separate entry and release thresholds for stereo alerts, including silent and below-floor intervals.
Compare false reversal events and detection delay for consecutive sign thresholds on weakly correlated noise.
Measure steady correlation variability and polarity response on nonrepeating noise across history durations.
Verify stereo correlation response to abrupt polarity changes across history durations at both rates.
Compare stereo correlation over requested time spans at both sample rates and report rounding to whole windows.
Expose exact analyzed bin frequencies and window durations for stereo correlation at both rates and verify their mapping.
Check 48 kHz support for local stereo correlation against direct DFT while preserving 44.1 kHz results.
Test variable stereo input blocks for rolling correlation, including seeks and incomplete tails.
Check pooled stereo correlation across windows with changing gain, polarity and silent channels.
Compare mono retention under shared, independent and inverted background noise at matched power.
Check mono retention under unequal gains and background noise, including near-silent bands.
Measure Mid/Side local noise under interchannel sample delays and check band-dependent cancellation.
Compare Mid/Side local noise with L/R under correlated and opposite-polarity inputs and verify power normalization.
Check independent stereo channel noise tracking under unequal levels, silence and seeks.
Compare causal estimates across variable input block sizes and verify source positions after reset and unprocessed tails.
Measure causal noise smoothing without lookahead on rising and falling noise, including settling time and steady variability.

Future plugin displays can reuse existing DSP analysis. The proposal in `examples/sdk/audio-analysis/display-data.md` separates available readings from missing data and considers safe handoff to a host. It adds no GUI or API and leaves the current analysis work in place.

Plan read-only requests from devices and LLM tools through a permission-checking host. Run local analysis DSP and return bounded results. Keep proposals and approved edits separate. No connection is implemented.

<a id="オーディオ解析の分類と開発順の根拠"></a>
### Audio Analysis delivery order and evidence

Source and timing. Reuse PCM validation, channel selection, exact frame ranges and hashes across all analyses. A cache hit requires matching samples and settings. Keep the original recording independent of its analysis.

Measurements. Peak, RMS and the complex spectrum serve instruments, effects and meters. Build stereo correlation, loudness and transient detection on synchronized windows. Check level and phase against independent signals before using them for automatic edits.

Regions and repair. Reuse activity boundaries and reference spectra for lyric cues, clip navigation and noise inspection. A band difference cannot identify hum or clicks. Test false detections on breaths, drums and quiet consonants before suppression.

Musical analysis and language can proceed independently. Extend dominant pitch and note candidates to vibrato, beat and chord analysis. In parallel, use isolated vocals for timed lyric candidates. Test a singing recognizer against reviewed lyrics using character errors, missed lines and boundary errors. A speech test cannot establish singing accuracy.

Separation is needed only for workflows that require isolated sources. HPSS separates harmonic and percussive estimates. Compare a clean vocal with the same performance in a mix and after separation to measure leakage and recognition loss separately. Continuous accompaniment can hide every lyric gap.

Review and score alignment. Retain exact source frames and repeated lines. The Core lyric example maps one syllable to two notes. Require an explicit frame-to-score map and reviewed syllable groups before proposing alignments. Test repeats, tempo changes and multiple notes per syllable before saving.

<a id="portable-dspを独立して開発配布する"></a>
## Develop and distribute Portable DSP independently

Portable DSP is a long-term OSTF SDK component for DAWs, standalone audio apps, plug-ins, audio analysis, offline and real-time processing, experiments and AI-assisted processing. Success means developers outside the OSTF ecosystem can obtain a standalone distribution, build effects and instruments in C++, and distribute them.

```mermaid
flowchart RL
    Apps[Standalone apps] --> API[Public developer API]
    Hosts[VST3 / CLAP / AU] --> Adapters[Optional format adapters]
    Adapters --> API
    Studio[OSTF Studio] --> Integration[OSTF document integration]
    Integration --> API
    Documents[Portable DSP graph specification] --> Integration
    API --> Runtime[Host-independent runtime]
    Runtime --> Algorithms[DSP algorithms]
```

| Layer | Contract owned by the layer |
| --- | --- |
| Specification | Define graphs, primitives, units, connections and numeric constraints. Published OSTF graphs contain existing references to Score and Production. The standalone runtime works without these documents. A storage format for general-purpose graphs is a separate design task. |
| Runtime | Own buffer processing, preparation, reset and processing state. Document where setup can allocate memory and which constraints apply to the processing callback. |
| Algorithms | Keep filters, delays and oscillators independent of the host. Verify numeric tolerances, sample rates, state, latency and tails for each algorithm. |
| Public C++ API | Explore a processing lifecycle shared by effect processors and instruments. Candidate contracts include buffers, stable parameter IDs and units, sample-offset events, and versioning and migration of preset state. |
| Plug-in adapters | Map buses, events, host state saves and call order for VST3, CLAP, AU and future formats to the common API. Keep format-specific SDKs and builds in the adapters. |
| OSTF integration | The host resolves graphs, assets and automation from the project and passes them to the public API. OSTF Studio serves as both consumer and reference implementation. |

The first implementation delivered a separately buildable C++17 library, in-place fixed gain and a standalone app linked to the installed library. The preview now includes setup and reset for stateful processing, delay and filters, and an optional C ABI. The standalone sine instrument and optional CLAP examples show how to connect a host. Verify compatibility and real-time performance in each target host before publishing support claims.

Studio and external developers can contribute algorithms with clear licensing, independent test inputs and tolerances through the same process. Before migrating existing Studio processing, capture audio across presets, automation and block splits, then compare before and after. Include the shared code's MIT notice in distributions and check the terms for imported assets and external SDKs separately. The C++ ABI may change during preview. A stable release will define the compatibility scope and process for changes. [Standalone C++ build and API](../sdk/portable-dsp/README.md)

<a id="aiへの接続切断"></a>
## Connect to and disconnect from AI

[AI connection draft](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) guided tests of recovery, status queries and cancellation with the SQLite reference provider. If a response is lost just after cancellation is saved, both SDKs can confirm acceptance by querying status after reconnecting. Tests with a live service and DAW depend on the respective integrations.

<a id="daw拡張機能のostf連携"></a>
## OSTF integration for DAW extensions

[External files and shared sessions in a DAW without OSTF support](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) guided implementation and verification of atomic SQLite saves and operation records, cross-language queries and recovery after the coordinator stopped. Next, return to native read and sync tests and verify that after replacing a read grant, clients discard views obtained under the old subscription. Verify conditional replacement separately for each ordinary file store.

[Interoperability draft](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) defines the read/sync profile revision 1 tested with in-process vocal instrument and effect examples. Next, exercise the VST3 grant scope, stale replies and subscription expiry, and determine which capabilities an M4L connection can expose. Verify playback position sync and Save and Undo of edit proposals for each applicable connection.

<a id="フリーズの保存往復"></a>
## Freeze, save and reopen

[Track Freeze specification](../spec/6.0/TRACK_FREEZE_DRAFT.md) guided checks of save candidate creation, conditional Save, reopen and Undo in the reference host, and audio selection for a single audio region. For MIDI, the fixture generated PCM using a test instrument and insert, and measured processing switches during freeze and pre- and post-fader sends. [Verify saved state and audio](../examples/sdk/track-freeze/README.md#check-a-daw-capture) covers MIDI and a single audio region. Next, capture and compare saves and audio output for both through a DAW adapter. Decide version binding after verifying the round trip in a real host.

Before staging a save, inspect the original audio region's source frames and fade ranges. For integer PCM WAVE supported by the SDK, compare actual frame count, sample rate and channels with the saved asset metadata. Check the Portable DSP graph and assets, and update hash references to Production in the freeze and unfreeze candidates. Check assets brought into use partway through by enable or bypass automation. The reference host checks covered fader changes, refusal to edit the original device, and unfreezing and editing in one save followed by Undo. [Independent DAW adapter entry point](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter) captures and compares output from the same operations. Next, use a compatible DAW adapter to capture MIDI and audio output.

[Replace frozen audio with a new render](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render) replaces the selected track's record and retains the old WAV. [The reference host](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it) reproduced a conditional save conflict, selected the new WAV after reopening and confirmed that Undo and Redo restored the respective ZIP archives exactly. [Capture the replacement render](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render) also verifies these observations. Next, obtain output from a compatible DAW adapter.

[Unfreeze all tracks](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save) checks all targets and unfreezes them in one candidate. [The reference host](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it) confirmed that one save unfroze both tracks and that Undo and Redo restored their respective ZIP archives exactly. [Capture an all-track unfreeze](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze) also checks save conflicts and both track signals. Decide version binding after comparing the outputs of a real DAW.

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagram MIDI, notation exchange and plug-in state

Six illustrations cover MIDI 2.0, expression, DAWproject, MusicXML, notation marks and plug-in state. The proposed notation adapter preserves printed marks and reports derived playback decisions.

We checked three kinds of notation marks in a MusicXML 4.0 sample and tested conditional saves for standalone Core and OSTFP with static routing in both SDKs. Python and JavaScript agreed on save conflicts, reapplication, Undo and Redo for one or multiple recordings. The DAW check can verify audio at 12 and 48 kHz together with the saved ZIP, save history and acceptance record. The develop SDK checks compare six kinds of JSON diagnostics. The 48 kHz check is pending output from an independent DAW. [DAW diagnostics guide in four languages](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)

[Conversion and playback design](../../../guides/en/score.md#format-exchange)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Match an audio boundary to the tempo saved in the score

When aligning a waveform with the saved score, pass the original Core bytes to ostfElapsedSourceSampleFrames. At 480 ticks per quarter note, 120.1 BPM and 44,100 Hz, the first tick lasts exactly 55125/1201 sample frames. Rust returns the same fraction from elapsed_sample_frames. If your C++ editor has already changed the tempo in memory, use ostfElapsedSampleFrames on that overview to measure the edited value.

<a id="選択区間の長さをオーディオのフレーム数で読む"></a>
## Place a selection on the audio sample grid

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

The C++ overview stores BPM as a double. Its frame fraction is exact for that stored value. At 480 PPQ and 44100 Hz, one tick at 120.1 BPM gives 64651283713228800/1408547695956241 through the C++ overview and 55125/1201 through the Rust source-byte query. At 120 BPM both give 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Save a Lite song as .ostfl

The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Time a selection in the Rust preview

The Rust preview measured 1.44 seconds across two beats at 62.5 and 125 BPM. The Windows library suite passed 20 tests and skipped ten that require external fixtures.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Try a two-bar song in 3/4

Both installed SDKs expanded the illustrated 3/4 practice chart and recovered the same musical values. The Python CLI report matched the actual input and output bytes. Nine additional checks in each binding covered duplicate input keys, rounded numbers, edited IDs, timing beyond a section, and the distinction between song and lyric language.

Compare the elapsed time of a selected score range in the native previews. The C++ reference covers three tempo changes and an empty range. For Rust, verify the same ranges, an unresolved first tempo, invalid order and numerical limits before exposing a display-time helper.

<a id="曲を切り替えても変換元を特定する"></a>
## Keep the source URI when the musician switches songs

A JavaScript regression covers five public conversion operations and a rejected package export. A mutable host selection and inherited getters supplied both locations. After switching to a second file, every report kept the original selection and the unchanged score member path.

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Choose an export by its input file

Before showing an export action, read the local SDK capability profile. Choose the Core offer for a standalone score and the OSTFP offer for a project. Both offers are bounded. Inspect the selected input and the converter report before treating a chart as shareable.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Export four chords from a score-only project

`projectOstfpToLite` · `project_ostfp_to_lite`

The JavaScript and Python bindings exported the four chords from a score stored under music/rehearsal.ostf, with a loss entry for each authorized omission. Tests rejected an unapproved language list, a different project ID and an extra companion. Each binding uses its own emitted bytes for the output fingerprint. The TypeScript declaration now exposes the completed report to consumers using strict type checking.

<a id="liteに書き出せないときに元の曲を残す"></a>
## Keep the original song when a Lite export is refused

With only subtitle authorized, the earlier SDKs returned the languages pointer without a rejection report. The development SDKs now preserve the input artifact identity, requested policy and remaining loss in a rejected report. JavaScript passed three focused conversion regressions and Python passed the corresponding three. The four manuals use the existing diagram of this same chord progression. Next extend the same explicit projection to an otherwise dispensable score-only package, retaining the package identity and the exact score member path.

[OSTF Lite §9–10](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/OSTF_LITE.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Preserve quiet errors in RMS and freeze the SDK candidate

Verify SDK 0.11.0 as a candidate against the clean source commit. Compare installed package identities, capability declarations, both PCM examples and both audit directions on the three CI systems. Inspect the release source ZIP and its checksums. The next development milestone will use a remaining documented operation after the candidate contents are pinned.

[SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="24ビット録音と参照用pcmを比較する"></a>
## Compare 24-bit recordings with signed PCM references

A recording can differ from a reference by one low bit, even when the waveforms look alike. Prepare a signed 24-bit RIFF/WAVE comparison, including a 16-bit reference, signed extremes, an odd-length mono chunk and a selected frame window. Derive peak and RMS from normalized amplitudes. A decoder description that conflicts with the WAVE header must fail.

[JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="sdk-0100候補版の配布物を検証する"></a>
## Verify the SDK 0.10.0 candidate packages

The package metadata now identifies the candidate. Install the npm archive and wheel, check the runtime versions and DSP offers, repeat the stereo measurement and reopen the source ZIP with its examples, fixtures, manuals and API index. The published baseline is SDK 0.6.0.

[SDK 0.10.0](releases/SDK-0.10.0.md)

<a id="固定設定のソフトサチュレーションを検証する"></a>
## Measure a static soft-saturation curve

Use a short signal with silence, small amplitudes and levels above the ceiling. Calculate reference samples independently of either SDK. Check both DSP editions, stereo channels, dry/wet mixing, complete-frame failure and the absolute error bound for tanh. Version-specific byte identity needs a measured runtime.

[Portable DSP §5, §8.3](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) · `docs/PORTABLE_DSP.md`

<a id="sdk-090の検証範囲"></a>
## SDK 0.9.0 verification scope

The candidate must render the same documented stereo example with the installed JavaScript and Python packages on each CI platform. Check the archived npm and wheel identities against their platform reports and verify that the source ZIP contains the graph, vectors, examples, diagram and localized guides.

[SDK 0.9.0](releases/SDK-0.9.0.md) · [PCM](../../../guides/en/audio.md#hard-clip)

<a id="daybreakのスコアと録音を一緒に移行する"></a>
## Migrate the Daybreak score with its WAV

In the development SDK, JavaScript, TypeScript and Python can migrate a standalone Core 5.4 file to Core 6.0 with complete resource bytes supplied by ID. The resource URI remains available to the host after conversion.

[Daybreak](../../../OVERVIEW.md#edition-and-file-versions) · [JSON](../../../../sdk/fixtures/standalone-media-migration.json)

<a id="単体coreと録音の受け渡し"></a>
## Standalone Core media handoff

Compare caller-selected bytes with the optional resource digest and preserve the declaration through a title edit. Verify both SDKs with the same original and alternate recordings. Next, review how a host can request one resource by ID when several are declared, including missing and duplicate IDs and unpinned content.

[Daybreak](../../../OVERVIEW.md#standalone-media)

<a id="クリップに記録されたmidiメッセージを読む"></a>
## Read authored MIDI messages in one clip

Read six stored message types in one track and clip. Verify controller, pressure, program and 14-bit bend values, offsets before the clip, half-open source windows, stored channels and explicit order. Compare both SDKs on a held D4.

[Core](../../../../examples/sdk/score-expression/hold-the-d.ostf) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

<a id="sdk-070の開発範囲"></a>
## SDK 0.7.0 scope

Read explicitly timed phonemes in one saved clip and voice on the Core source timeline. Preserve their clip offsets, unit and optional note links, alphabets and same-tick order. Verify pickups, interval boundaries, missing timing and invalid references in both bindings.

<a id="sdk-060公開後の開発計画"></a>
## After SDK 0.6.0: authored phonemes

For the next SDK, evaluate reading the phoneme events already written for a vocal unit. First check each clock and its conversion rules against the specification. Use the same examples in both bindings for a clipped interval, a missing reference and a unit with no phonemes. Pronunciation inference and audio rendering remain separate work.

[SDK 0.6.0](../../../releases/receipts/SDK-0.6.0.json)

<a id="sdk-060-の開発範囲"></a>
## Development scope for SDK 0.6.0

Read saved notes and their lyric alignments on one track over a source-tick window. Keep complete note durations, many-to-many groups and notes without lyrics. Reuse note, reference and limit checks and compare both bindings with one score and diagram. Pronunciation, synthesis and Visit order are outside this milestone.

<a id="sdk-050-公開後の次期開発"></a>
## SDK 0.5.0 Next development after publication

The application to extract lyrics and corresponding notes from the track and score areas specified by the song software is the following candidate. Based on the existing lyrics transfer examples and reference tests, if one sound beats into multiple sounds, you decide how to return the original ID and time for window-breaking note, no lyrics sound, and lack of reference. The synthetic engine is selected on the call side. TypeScript/JavaScript and Python are shared score to get the same lyrics and soundtrack and add a chart to see where you sing. [Examples of existing transfer to the song software.](../../../guides/en/score.md) · [SDK 0.5.0 Public Record](../../../releases/receipts/SDK-0.5.0.json)

<a id="sdk-050-の開発範囲"></a>
## SDK 0.5.0 development range

Keep the existing signals of play order search, limited Visit track `fixed`and`silent` to deal with. The priority of the part is the default value of the plan, and the default value of the plan. `unspecified` In this case, we will see how each track is performed. It requires external realization. `open` Plans, including uncertain track, are diagnosed without returning partial results. The score, which only repeats the second time to rest with the accompaniment, combines note, comp, play time, both SDK diagnosis, drawings, and installed distribution. The standard is OSTF 6.0.0.

<a id="sdk-040-公開後の次期開発"></a>
## SDK 0.4.0 Next development after publication

Repeat the same bar and use the score to make the accompanying track unnoticed for the second time, and match the priority when the Visit's track separate part is fixed and unnoticed, the original note ID, and the play area with TypeScript/JavaScript and Python. The diagnosis of the open part that requires external input and the condition where the result is partially returned will also be determined first. All track fixed images introduced in SDK 0.4.0 are left as a return example. [The public record.](../../../releases/receipts/SDK-0.4.0.json)

<a id="sdk-040-の開発範囲"></a>
## SDK 0.4.0 development range

For the limited Performance Plan in single Core 6.0.0, the fixed play note is viewed in the half-open interval of the Performance Tick. If you match the Source Tick, real gate, Visit ID and re-visit the same area, comp write on, no-sound choices, sequential Section and hardcuts in TypeScript/JavaScript and Python. The target is a plan that uses a fixed standard for all track. Parts different realization methods, live play, clip choices, and audio processing will be treated afterwards. Maintain the standard 6.0.0 and existing Source Tick API.

<a id="sdk-030-公開後の次期開発"></a>
## SDK 0.3.0 Next development after publication

From the Source Tick when saved, move to the note view that follows the play order of limited visits. Play the same bar twice and only one Visit changes the Comp with a common score, first determining output order, original note ID, play location, upper limit, and unreserved conditions. [0.3.0 Public record](../../../releases/receipts/SDK-0.3.0.json)

<a id="sdk-030-の公開範囲"></a>
## Public range of SDK 0.3.0

For a single Core 6.0.0 storage status, the note is viewed in the half-open interval of Source Tick and any track clip. Combined with the output of the Comp in recruitment and the usual clip, except for candidate, non-recruitment output and invalid notes. In both SDKs, you read the same score, selection range, unusual input and match the results of the distribution and drawings installed. Performance Visit changes and live choices are subject to the following period.

The public declaration generates a list of language-indications, arguments and results charts and members, and tests the conformity with the declaration by SDK’s distribution verification.

<a id="sdk-020-公開後の次期開発"></a>
## SDK 0.2.0 Next development after publication

Distribution checks for 0.2.0[The public record.](../../../releases/receipts/SDK-0.2.0.json)to see. In Core 6.0.0, specify the track, clip and take in use to determine the range of note reading. First, define the common score and expectations, including simultaneous sound, clip limits, and out-of-take, and verify the entry, range and top limits of the target note in both languages. The subsequent audio processing, AI and distribution sessions will be traced in the SDK response table.

<a id="sdk-020-の対象と完了条件"></a>
## SDK 0.2.0 subject and completion conditions

Add a reading API to TypeScript and Python that shows the melodies of fixed Lite 1.0.0 within the specified areas. Use the half-open interval of Source Tick (PPQ 960) to verify section boundaries, simultaneous pronunciation, no sound, false input and input retention in common cases and both distribution. The text scheme of Standard 6.0.0 is inherited. All 19 series and SDK Contracts are in the current state of the corresponding table. The next time we will consider the validity range of multiple track, clip and Take in Core.

Examples that can be executed for each function, light graphs that can be reproduced from input and output, Japanese operating description, and API index at the same time. If the chart does not change with internal amendments, the reasons will be left in the progress record.

**2026-11-30 hours**　OSTF 6.0.0 and SDK 0.1.0 were officially released on GitHub Releases. 19 series of inheritance, public API, scheme and use cases, the issue subject npm wheel passed the 3 environmental distribution test.

**Open Song Timeline Format** The standard of fixed 5.4 documents, 6.0 text and SDKs of each language are managed in the same repository. The scope of implementation and the results of implementation are traced by each operation.

<a id="1-開発の到達点"></a>
## 1 The point of development.

The first result is “a limited SDK that can open, refer and save content without losing real 5.4 data.” It reflects the problems arising from implementation in the 6.0 design. The existing files. `version` in one line. `6.0.0` The work to change does not include the transition.

Standard drawings, SDK codes, response range and execution records are updated parallelly. The standard areas that the SDK does not comply will clarify how far it is possible to maintain, understand, edit and execute. Features that require unavailable engines divide the stages of type or storage structure and the stages that can be executed.

<a id="2-進捗の正本"></a>
## The original progress.

- [`../STATUS.json`](../../../../STATUS.json)Current target version, stage, work status, unrealized things.
- [SDK feature catalog](../../../../sdk/features/README.md). Feature status, verification scope, limits and evidence.
- [`SDK_COVERAGE_PLAN.md`](SDK_COVERAGE_PLAN.md)Concept API and module implementation plan. No real capacity declaration.
- `spec/6.0/`6.0 design draft and compatibility and change judgment.

`STATUS.json` It is a record of work status. It is not interpreted as part of OSTF Implementation Profile or public projects. Do not mix the planned completion conditions with what you actually achieved in the same field.

<a id="3-段階別の作業"></a>
## Third stage of work.

| The stage | Specific results. | Extending the Declaration of Resolution. |
|---|---|---|
| **M0 standard document fixed.** | 5.4 To develop the archives and understand the original, version and dependence. Read the existing work and change history. | You can identify the version of the Schema Standard document referred to by the implementation. |
| **M1 can be stored by SDK** | In TypeScript/JavaScript and Python, 5.4 Core and OSTFP are limited to download, reference, retention and writing. | Objects, limits, original retention methods and errors can be explained by public API. |
| **M2 Meaning and Limited Editing** | Implement reference relationships, time units, editing range, pre-modification status matchings, related hash updates. | You can refuse changes outside the support range and keep permitted editions consistently. |
| **M3 Lite and a small example of use.** | Implementing the implementation of the Lite according to the regulations and the explanation of losses. Make a small CLI sample. | It adds no quantification, no sound generation and no code interpretation, and shows a different direction response range. |
| **M4 exchange and production coordination** | Starting from local exchange state machines, the partial acquisition, proposal, application, production request and candidate receipt will be implemented gradually. | It distinguishes part data, total state, production candidate and recruitment, and deals with re-testing and old state. |
| **M5 6.0 form confirmation and transition** | Decide to adopt the necessary changes found in implementation, and the 6.0 standard text, scheme, transition from 5.x, and projections to the old version. | The reasons for the change, the effects of compatibility and the implementation range of SDK can be traced. |
| **M6 is integrated.** | Establish the boundaries of operations and interoperations that can be shared in multiple uses. Add the required language and converter and engine. | The SDK version, operations, the subject format and the actual implementation conditions depending on the destination of use are explained. |

The M5 consideration continues from M0. The order of the table does not mean "Do not think about 6.0 before that." The time of publishing the 6.0 wire format as compatible is divided from the starting point of the design draft.

<a id="60とsdk-010の発行準備結果"></a>
### 6.0 and SDK 0.1.0 release preparation results

| Objective | The content tested. |
|---|---|
| The standard scheme. | Core 6.0.0 and Manifest 2.0.0 combined version, 19 series inheritance, fixed 5.4 original 89 files, and catalogue 7 18 schemes. |
| Compatibility and SDK | On the input listed in the response table, the original retention, asset solution, limited editing, transition and projections, and diagnosis of non-response operations were complied in both languages. |
| Implementation and Reproduction. | Windows Server 2022, Ubuntu 24.04 and macOS 15 introduced 0.1.0 npm and wheel isolation. Source ZIP was consistent with two generations from the same committee. |
| Extension | C++ and Rust are a preview. Additional DSP and external engines for the general host, any OSTF Tools interoperation on the actual product is continued. |

The authorized committees and verified files have been[Prepared record.](../../../../STATUS.json)The scope and method of verification.[Public Policy](RELEASE_POLICY.ja.md#1-現在の状態)is there. The future objectives include additional DSPs, advanced audio editing, external engine cooperation and extension of native SDKs. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

<a id="m0基準資料の固定"></a>
### M0: Standards of document fixed

In the repository routes, Codex runs the following.

```text
python tools/bootstrap_baseline.py
```

The name of the Python environment. `python3` and `py` In this case, use what is available. advance is `reference/ostf-5.4.0/` is . This is the implementation of co-packed materials and not the conformity verification of specifications or the SDK operation test.

The first order to read is the root. `AGENTS.md` and `START_HERE.ja.md`、`STATUS.json` and [SDK feature catalog](../../../../sdk/features/README.md)The standard version. `docs/SPECIFICATION.md`、`docs/SDK_CONTRACT.md`、`docs/IMPLEMENTATION_PROFILES.md`、`docs/PACKAGE_AND_MIGRATION.md` is . For more information, go to the document scheme sample of the target function. You don’t need to read the huge all-item references every time from the beginning.

The original ZIP and the adopted 5.4 standards are not edited. If any doubt is found, record the file name, section, JSON Pointer, and examples and distinguish the correction in 6.0 and 5.4 compatibility.

<a id="m1最初に実装する範囲"></a>
### M1: the range to be implemented first

The order of implementation is the common data type and byte line ownership, Core’s rigorous input processing, package content reference, maintenance and writing, ability and diagnosis publicity. You do not need to make the internal class configuration identical with TypeScript and Python. The result, losses and failures can be seen from the outside.

| Objective | Required behavior in M1. |
|---|---|
| Property of entrance. | Changes in the call source variable buffer do not change the identity of the open project or request. |
| UTF-8 and JSON | Keep the original job line. Repeat keys, unlimited numbers, the number range of the target form, etc. Re-series from analyzed objects are not treated as the original byte line. |
| Core 5.4 | Precise version and necessary structure. The necessary meaning that is not understood must be returned as unreacted and does not pretend to be read. |
| OSTFP | Uncompressed first. `mimetype`The 2nd Member Manifest, its version, the declared members and the real data response. The first file content follows the standard number. |
| The extent. | Set up the maximum and diagnosis on the input size, members number, the total volume of deployment, the repeat of the name, the path to the outside of the route, etc. Asset does not run. |
| Keep it. | Keep unchanged original files, unknown extensions, inactive assets, IDs, audio sources and plugins in untransparent state. |
| preserved | Difference between unchanged original rewrite and intentional reconfiguration. If the real job of the new ZIP or JSON changes, use a new hash. |
| Capacity | `basic/read`、`preserve`、`write` and recording the scope. No all modules are adjusted or all forms are edited. |

“You can copy the job as well” and “I understand the meaning of all core items” are different abilities. Even if the original package can be retained, we do not declare that it is possible to play internal sound. If the SDK can write a new minimum core, it creates a real effective structure including required collection, time units and IDs. Do not replace unimplemented writing with an empty JSON or successful flag.

The use of M1 is to open the input file, display the asset that is called, edited, composed and kept, and save it to another output point. You don’t need to write the original file. In the unimplemented stage of storing the entire package, we report the completion range of the core unit and then move to the following.

<a id="m2意味の検査と限定編集"></a>
### M2: Testing of meaning and limited editing

The first edited object is limited to the small operations of the core units that pursue the impact of meaning. If you change your core ID, time, note, or lyrics, you will solve the references and clock that actually affect. If you change the core within the package, connections such as Production, Expression, and DSP may be updated. If you cannot deal with the relevant owner, we will return the editing as unreasonable.

Manage and divide the status prior to change, status after change, permitted JSON Pointer, protection range, and necessary assets. Divide the processing of making proposals and the processing that reflects into the actual project. If the existing song has changed after the proposal was created, it is treated as an application to the old state.

This stage of local editing API is not called the complete implementation of Efficient Exchange. If you name the proposal and transaction of the protocol, the rules on the bits association, state transfer, re-testing, and sustainability of the version will also be implemented.

<a id="m3liteと変換"></a>
### M3: Lite and Conversion

Lite’s implementation uses PPQ, default values, intervals, time, IDs and neglect rules set by the standard version. We do not judge that the lyrics are synthesized or add any voice from the code name.

The cuts are implemented as an independent function and indicate the unexpressed spacecraft, audio, production status, and extension. Just keeping the original file as an attachment does not report that the conversion was lost. Real mutual conversions to MIDI, MusicXML, etc. determine the direction of the target and corresponding text and work separately.

Both SDKs and Converter deal with fixed Lite deployment, the strict cutting of single core and clear rapperOSTFPs, and the conversion to ignore the song metadata specified in single core. Fixed cases in both directions, refusal reports, and re-implementation to the original score are also verified in the isolated package. The unique conversion function ID and limitations are listed in the Implementation Profile obtained by contacting the SDK. General music information and the loss-acceptable conversion of OSTFP are continuous challenges.[API and range.](../sdk/API_REFERENCE.md#describe-this-implementation)

<a id="m4交換生成連携"></a>
### M4: Exchange and Production Coordination

First, implement local asset solution and state machine. No external services or AI models contracts are conditioned for the initial setup. The client that deals with data exchange and the engine that generates audio and note are independent implementations.

Efficient Exchange defines 13 operations, and Generation Exchange 1.1 defines 10 operations as standard. Not all operations have been implemented at a time, list the operations and state routes that have been implemented. Until the candidate receipt is completed, the host’s recruitment process is not considered complete.

<a id="m5m660の確定と利用先"></a>
### M5 and M6: 6.0 to be identified and used.

The amendments will address the impacted document, scheme, API sample, 5.4 meaning differences, reason for acceptance, written version, and loss of conversion. It is not necessary to expand the problem that can be solved only by SDK correction to 6.0 format changes.

Until the official structure and version combination of 6.0 is determined, the SDK implementation object is displayed as 5.4. If you’re trying 6.0 draft, use development identification and clear limitations that can be distinguished from published 5.4 data. It does not distribute any files that have a formal 6.0 as sample.


<a id="m5の移行適合性"></a>
#### M5 transitional compatibility.

I leave the following results for each edition. The cases confirmed in the draft will be re-executed to the formal edition of the candidate scheme and distributed SDK.

| The Case | confirm the result. | Evidence in the draft. |
|---|---|---|
| Transition from fixed 5.4 OSTFP | Compatible with the version and role of the distributed object and can recover the asset and original of the retained object. Active documents are returned to the diagnosis. | Fixed cases 03 to 05 and the transition of generated cases, hash and history verification |
| Edited after the transition. | The ZIP prior to transfer is fully consistent with the original recovery. 5.4 The current state projections reflect the editing and report the history missed in the projections. | Independent history reading upper limit, original restoration, and current state projection both SDK exam |
| Version and role contradictory OSTFP | Refuse if the Manifest and the Payload do not match and can be distinguished from the non-compatible version. | 6 Role Payload Version, History Declaration Version, Manifest Disconformity Testing |
| Transition from existing 6.0 draft to candidate version | Keep your previous job and apply the changes you have adopted. Repair and screening to the old version independently. | Core `6.0.0`Manifest `2.0.0` The candidate conversion was implemented in both SDKs. Fixed examples and limited configurations have verified candidate transfer, original restoration, and projections to 5.4. The edition and identificator are adopted in D6-101. |

The entrance to the project. [Distribution schema verification procedure](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md) Please see it.

<a id="m6任意のostf-tools相互運用"></a>
### M6: Any OSTF Tools interoperate

Compare the common request for one exposed instrument or effect parameter on a simulated backend before connecting VST3, CLAP and AU on macOS. [Reference tests](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

[Multi-format plug-in control proposal](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) records current conformance scope, format-specific conditions, the AI operation interface and tests for the minimum implementation.

[OSTF Tools Profile Editing](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)It is a common receipt standard. In SDK, make a reference procedure that connects from choice to confirmation, endowing and re-read, and verify the same tool with two separate hosts.

The DAW and OSTF Tools development materials are referred to in the SDK sample and conformity test of the same repository. [AI Development Tools Development Guide](AI_DEVELOPMENT_GUIDE.ja.md) From use to use, and when the SDK for distribution is set, add the image-based procedure for obtaining, installing and running samples performed in that version.

OSTF SDK is a music-producing SDK shared in DAW, plugins, AI co-operations and web applications. Priorities are determined by the need for standards and the need for re-use music operations. The existing implementation is referred to as a basis for the use case. Read, maintain, verify and transfer the entire standard, AI coordination, distributed sessions, audio and song data development will also progress parallelly.

| The current function. | It is considered as a common API. | The product and the extent of use. |
|---|---|---|
| Code reference and scale editing. | Harmony Context Obtaining, Scale Proposal Testing, Adding and Save With Range | Scale Selection Algorithm, Hearing, Editor Settings |
| The speed editing. | Solution of target notes, original values and modifications, speed editing and storing | Carb production, UI, pre-set, and product calculation standard |
| Notes Divided | Testing between divisions, allocation of stable IDs, update of references, save | Distribution patterns of pronunciation generate, preview, product settings |
| OSTF Tools | Capacity negotiations, copying operations and objects, proposals and transactions | VST3 and other adapters, individual product setup recovery and any integration test |

Product-indicated API Adapter receipt procedures are managed in each product repository. SDK’s public API, terms of use, distribution verification and initial release conditions are not product-dependent. The adoption and priority of APIs are determined on the basis of standard contracts and common interoperability requirements. The implementation order or internal specifications of specific products are not included in the application conditions. The new API defines shared operations and compliance conditions and is verified by independent entries and hosts. If the request is accepted from the use place, it will record the common I/O and the appropriate conditions that can be repeated in another use place. The SDK response tables list the broad operations, versions and environments that have confirmed implementation and verification. APIs with product names, product units corresponding tables or release conditions are not set.

The new operations will prioritize the way to add a version-based operating ID and payload agreement on the common proposed transfer. Maintain the existing discovery IID and each proposed IID, and the new common routes are combined with several different operations and then step-by-step shift the use.[Extension of OSTF Tools](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)


1. [OSTF Tools Testing](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) In capacity negotiations, editing and playing pathways, defining compatibility and verifying non-dependent product reference codes.
2. Specificate the ABI and C++ header that match VST3 test IID and verify the discoveries with the same test VST3 for the minimum host.
3. Add the sound layer and select note to link the speed change proposals to the editing transaction and verify the confirmation/Undo/concurrent/project separation. The range of chains that can be expressed in the Production Session.
4. Use tools that match independent hosts and public contracts to save and re-read editing results and verify the restore of the tool configuration of OSTFP.

<a id="4-言語の優先順位"></a>
## Priority of language.

The initial work is aimed at TypeScript/JavaScript and Python. Once the function is implemented in one language, the same observable meaning will be transferred to the other and the common case can be used. There is no need to first create massive abstraction to unite the internal structure of all languages.

C++ and Rust are gradually arranged based on the common contractual demand and the boundaries of I/O and real-time audio processing.

<a id="5-検証と記録"></a>
## 5 Verification and recording.

In the preparation of this starter, we do not carry out SDK build, testing, schema verification, audio processing, and AI processing. Created samples and expectations are not the results of the test.

In the future Codex work, you will follow the user instructions for that session. If the implementation is permitted, we will check the specific risks of the download, maintenance, conversion and status transfer associated with changes. If you have no instructions to verify, make the implementation, document and record. `not-run` I will leave it. Operations that repeatedly require additional approval of the verification or transcribe unrealized to successful operations are not accepted.

Recommended cases include the retention of unknown data, replicating JSON key, external changes in the input buffer, JSON seriesed in separate order, ZIP recompressed the same content, asset missing, old after-update suggestions, protected lyrics and notes, failure storage on the way, and non-reaction conversions. There is no need to increase the test to only check that the number of reference names exist.

<a id="sdkの確認用コマンド"></a>
### Confirmation of the SDK Command.

Fixed 5.4 SDK Contract 17 operations have implementation with a limited input, output and execution conditions each. The book contains the scope of verification and remaining work for each operation.[The SDK agreement.](SDK_COVERAGE_PLAN.md)and[Machine readability range.](../../../../sdk/SCOPE.json)

Follow the following in the Route of Repository. The compiler and Python versions that you use, isolated installation audit procedure[The SDK procedure.](../sdk/README.md)Please see it.

```text
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
npm --prefix sdk/typescript test
python -m unittest discover -s sdk/python/tests -p "test_*.py"
```

TypeScript testing actually uses built-in output. Record the lock files generated during dependency installation, and do not provide an exhausted dependency hash or passing results from before running. If the SDK range has expanded, add the case that corresponds to the change.

<a id="6-各作業の終了時"></a>
## At the end of each work.

The changes, the standards used, the extent to be implemented, the extent to not respond, the verification carried out, the verification not carried out, and the following minimum tasks are recorded. Report separately what you have written the code and what has been done in the target environment. Ordinary local implementation judgment continues to work, and only serious specification judgments that do not match meaning, are treated with examples and options.

<a id="7-参照元"></a>
## 7 – Reference to

This plan will be used as a implementation objective after the implementation of the standard version of the same package.

- [OSTF 5.4 SDK Contract](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [OSTF 5.4 Implementation Profiles](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)
- [OSTF 5.4 Package and Migration](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [OSTF 5.4 Example Guide](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md)

If the link does not open before the reference spread, please do the M0 spread. This plan does not change the standard of 5.4.
