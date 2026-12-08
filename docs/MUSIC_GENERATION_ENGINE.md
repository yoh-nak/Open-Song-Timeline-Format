# Music Generation Engine proposal

[![English](images/nav/lang-en.svg)](MUSIC_GENERATION_ENGINE.md) [![日本語](images/nav/lang-ja.svg)](MUSIC_GENERATION_ENGINE.ja.md) [![Español](images/nav/lang-es.svg)](MUSIC_GENERATION_ENGINE.es.md) [![简体中文](images/nav/lang-zh.svg)](MUSIC_GENERATION_ENGINE.zh.md)

**Direction approved.** The initial SDK capability is available on develop. The first use case is to propose chords for four empty bars without a network connection and use the same candidate review and adoption workflow for external AI.

The approved first SDK slice implements offline four-bar Harmony on standalone Core 6.0.0 in TypeScript/JavaScript and Python. The same candidate check accepts a caller-supplied Provider and can produce a separate Score to review. A bounded existing OSTFP edit checks both input identities, updates compatible Production Session references and retains attachments. Live AI transport is a separate follow-up. [Offline Harmony API and examples](read/en/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Current contracts and proposed work

| Area | Existing behavior | Why change and estimated effort |
| --- | --- | --- |
| Core | `ppq` and `timeline` carry the clock, sections, tempo, meter and key changes. The shared score stores timed `harmony.chords[]` and `harmony.scales[]`. Arrangement notes live at `tracks[].clips[].notes[]`, with clip-local starts. | Chords already fit. Mapping and basic validation are small. |
| Generative Music | 6.0's 1.2.0 binds the base, requests, engines and offers, candidates, assessments and adoptions. TypeScript and Python check bindings and active contexts. The draft verification route covers a bounded Note diff within existing clips of one Track. | Add actual local generation and a verifier for Harmony differences. Medium. |
| Exchange and AI | Generation Exchange 1.1 binds the request, job and candidate to exact artifacts. The AI connection draft and adapters provide scoped submission, status, cancellation and reconnect. | Connect through an adapter. Preserve existing 1.1 artifact/version rules. A 6.0 wire path needs separately verified version bindings. Medium to large. |
| Analysis | The SDK inspects Audio Model analysis records, hypotheses and source bindings. PCM comparison and independent WAV inspection measure sample properties. | Treat future tempo/key estimates as optional bound analysis. Initial Harmony uses explicit context, with zero Analysis work required. |
| Portable DSP | The independent C++ runtime processes audio buffers. OSTFP graph processing in TypeScript and Python covers declared node subsets. | Connect it only through host rendering or preview. Keep source libraries independently buildable. |
| Validator and Converter | Validator reports checked structure, references and semantics. Converter reports outputs and losses. | Reuse validation and add a scoped candidate diff. Existing conversion can export an adopted Score where supported. Medium. |

[Overview](OVERVIEW.md#generation) · [6.0 specification](../spec/6.0/SPECIFICATION.md) · [Edition bindings](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [SDK coverage](SDK_COVERAGE_PLAN.md)

## Architecture

```mermaid
flowchart LR
    App["Host application"] --> Request["Generation Request + immutable context"]
    Analysis["Optional Analysis Engine"] -. observations .-> Request
    Request --> Provider{"Generation Provider"}
    Provider --> Local["Offline Harmony / Melody / Bass / Rhythm / Phrase"]
    Provider --> AI["External AI adapter"]
    Provider --> Custom["Third-party implementation"]
    Local --> Candidate["Candidate + exact artifact identity"]
    AI --> Candidate
    Custom --> Candidate
    Candidate --> Verify["Validator + scope, constraints and freshness"]
    Verify --> Adopt["Host adoption and Undo"]
    Adopt --> Core["Core / OSTFP"]
    Core --> Preview["Host preview and rendering"]
    DSP["Independent Portable DSP"] --> Preview
```

The pure SDK module depends on Core types, clocks and validation. Applications attach Exchange, authentication, optional analysis and DSP separately. The serializer creates reviewable results. The host adopts them in its own transaction and rechecks the expected revision at the write boundary.

## Specification integration

| Concept | Existing representation and proposed mapping |
| --- | --- |
| Request and Context | Use Generative Music `requests[]`, `contexts[]` and `baseContextId`. Distinguish writable `scope.target`, read-only `readContext` and `protected` scope. Use explicit Source Tick and PPQ. |
| Result and History | Use `candidates[]` and `adoptions[]`. Keep Exchange job history for transport. Core's optional `generation` tracks its own declared dependencies and processes. Avoid duplicating the same history. |
| Harmony Context and Constraints | Use the pinned Core and existing `conditioning` and `constraints[]`. Initially require explicit key and reject conflicting or ambiguous context. A versioned shared constraint resource is an option once an interoperability gap has a concrete witness. |
| Generator and Metadata | Use `engines[].engine.id` and `version`, candidate origin and assessments, and the optional reproducibility seed. Identify the actual engine and settings. A fixed recipe needs no seed. A later probabilistic engine specifies its own random sequence and reproducibility conditions. |

Return a symbolic `score-data` candidate. Core Chords have `id`, `start`, `duration` and `label`, with `root: {step, alter}` paired with `intervals`. Leave existing chords, notes, audio and protected material intact. Verify a Harmony-scoped diff and refuse stale base identities or colliding IDs. The existing Note-delta verifier rejects root changes. Verify the actual Harmony pointer and time selection, result selection and dependent package pins before claiming a supported wire route.

The initial SDK work needs no change to Core, OSTFP or frozen schemas. Evaluate a compatible versioned addition only if shared typed rules for key or cadence cannot be expressed with existing feature and parameter resources. Record migration and loss with a concrete example. Use exact 5.4 artifacts on the existing Exchange 1.1 route and explicitly convert supported editions.

## API and minimum implementation

Suggested SDK names follow current TypeScript/JavaScript and Python conventions.

| Operation | Suggested API | Outcome |
| --- | --- | --- |
| Discover | `GenerationProvider.describeCapabilities()` / `describe_capabilities()` | Select one applicable Offer with actual bounds. |
| Generate | `generateHarmony(request, provider, limits)` / `generate_harmony(...)` | Return a candidate or bounded diagnostic without editing the active project. |
| Verify | `verifyHarmonyCandidate(base, request, candidate, limits)` / `verify_harmony_candidate(...)` | Verify artifacts, clock, constraints, protected material and changed data. |
| Adopt | Existing host edit transaction, extended for Harmony | Recheck freshness and save the approved candidate as an undoable change. |

The app injects the Provider. Offline engines and external adapters share the result and verifier, while transport owns authentication, reconnect and asynchronous job status. A disconnect does not confirm a request was cancelled.

Start with one candidate for four contiguous empty bars in an explicit major key and fixed 4/4. Use the degree recipe I–IV–V–I, derive spelled roots and triad intervals and preserve tempo. For C major at PPQ 960 starting at tick 0, propose C–F–G–C with starts 0, 3840, 7680 and 11520 and four durations of 3840. These are expected test values. Return a diagnostic for unsupported meters, ambiguous context or unknown required conditions. Rule weights, probabilities, grammar libraries, substitutions and transformations can grow inside a Provider.

Set the optional `ending` to `tonic` (I), `dominant` (V) or `plagal` (IV–I, or iv–i in natural minor). The last option produces C–Am–F–C in C major and Am–F–Dm–Am in A natural minor with the built-in Provider. Try `--plagal-ending` in either example. The SDK checks the required degrees at generation and materialization for every Provider. A conflicting candidate returns `SDK.INVALID_STRUCTURE`. When omitted, the built-in recipe still gives C–F–G–C in C major and a custom Provider may end on any diatonic degree.

Use `--harmonic-minor --dominant-ending` with either `offline-harmony` example. In A, it gives Am–F–Bdim–E. The natural-minor version ends on Em. The raised seventh G♯ replaces G in the scale and gives the E chord the intervals [0, 4, 7]. Use `mode: "harmonic-minor"` in the request. The SDK retains the written minor Key and checks overlapping Harmony Scale intervals against [0, 2, 3, 5, 7, 8, 11]. A custom Provider can use the same mode and return chord degrees, including III+ and vii°. The candidate still goes through the existing validation before any Chord is written.

```mermaid
flowchart LR
    A["A natural minor · G"] --> B["Em · E G B"]
    C["A harmonic minor · G♯"] --> D["E · E G♯ B"]
```

Set `seed` to an integer from 0 to 4294967295 to select a repeatable recipe for the requested ending. In C major, `--plagal-ending --seed 4` gives C–Dm–F–C. The built-in seeded recipes identify themselves as engine version `2`. The SDK passes the seed to custom Providers and checks the same seed when preparing a candidate for adoption. It stores the resulting Chords through the existing Core fields.

<a name="local-harmony-provider"></a>

## Call a Harmony Provider in a local process

Run either the JavaScript or Python host example using a local Python worker. The SDK prepares a read-only Harmony context. The app sends the key, mode, ending, PPQ and Source Tick placement to the worker. The message leaves the original Score, its identity and protected ranges inside the host. The worker replies with the correlation ID, its engine ID and version, and four diatonic degrees.

```mermaid
flowchart LR
    Context["HarmonyGenerationContext"] --> Host["JavaScript / Python app"]
    Host -->|"JSON · stdin"| Worker["Python worker"]
    Worker -->|"4 degrees · stdout"| Host
    Host -->|"HarmonyProviderResult"| Sdk["generateHarmony → materializeHarmonyCandidate"]
    Sdk --> Core["Core"]
```

```sh
node examples/sdk/local-harmony-provider.mjs /path/to/python
python examples/sdk/local-harmony-provider.py
python examples/sdk/test_local_harmony_provider.py
```

The example’s version 1 message is specific to this adapter. The host limits the exchange to 4 KiB per stream and 3 seconds. On success it passes the degrees to the existing Harmony candidate verifier and then prepares a separate Core. Both Windows hosts produced C, F, Dm and G at Source Ticks 0, 3840, 7680 and 11520, and the resulting Core bytes matched. The same tests covered an incorrect reply ID, an incompatible final chord, oversized output and timeout.

Pass `--harmonic-minor --waltz --seed 9` to either host. The worker receives the harmonic-minor mode and a 2880-Tick bar. It returns four degrees including degree seven and reports engine version 3. Both hosts save Am, Bdim, G♯dim and E at Source Ticks 0, 2880, 5760 and 8640, with the same Core SHA-256.

This example reuses the existing Provider contract. No Core or Generation Exchange schema change is needed. Generation Exchange continues to manage submitted jobs and cancellation. A reusable binding for external model APIs would need explicit scope, authorization and lifecycle handling. The local example is a small adapter milestone. [JavaScript host](../examples/sdk/local-harmony-provider.mjs) · [Python host](../examples/sdk/local-harmony-provider.py) · [Worker](../examples/sdk/local-harmony-worker.py)

Add `--seed 9` to either host command to send a seed to the worker. The example worker's own seeded recipe returns C–Dm–F–G. Both hosts report the selected seed, engine version, chord positions and Core hash. The new field appears in the JSON request only when it was supplied.

Add `--waltz --seed 9` to either host command to pass fixed 3/4 to the local Provider. At 960 PPQ, the worker receives `ticksPerBar: 2880` and returns C, Dm, F and G via its degrees. The two hosts write the same Core with chord starts at 0, 2880, 5760 and 8640.

Use `--meter-context --six-eight` to send `context.meter: "6/8"` to the local worker with wire version 2. At 960 PPQ, `--waltz` sends `"3/4"` with the same `ticksPerBar: 2880`. A worker can choose a different progression using the explicit meter. Without `--meter-context`, the hosts use wire version 1 so existing workers still receive the original fields. Both wire versions produce the same Core with the bundled worker.

<a name="audition-generated-harmony"></a>

## Audition generated chords through Portable DSP

The application reads the reviewed Core chords and chooses a simple audition voicing from each written root and semitone interval list. It maps Source Ticks to integer sample frames by accumulating the duration of each tempo segment as an exact fraction. The note program holds only events for playback. Portable DSP receives that program and renders three voices to WAV.

```mermaid
flowchart LR
    Harmony["Harmony Provider"] --> Core["Reviewed Core · harmony.chords"]
    Core --> App["Audition app · Source Tick → sample frame"]
    App --> Program["JSON · note-on / note-off"]
    Program --> DSP["Independent Portable DSP · 3 voices"]
    DSP --> WAV["PCM16 WAV"]
```

```sh
python examples/sdk/preview-generated-harmony.py cadence.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so cadence.json cadence.wav --voice-pool 3 4096 --block-frames 4096
```

The Windows run used 120 BPM, PPQ 960 and 48 kHz. C, F, G and C start at frames 0, 96000, 192000 and 288000. Each chord leaves 2400 frames for release. The eight-second stereo WAV matched byte for byte at processing blocks of 257 and 4096 frames.

For a tempo change inside the second bar, run `python examples/sdk/preview-generated-harmony.py slower.json --tempo-change 5760 90`. The new chord starts are 0, 96000, 208000 and 336000, and the WAV has 464000 frames. The converter refuses a chord boundary that falls between samples.

Run `python examples/sdk/preview-generated-harmony.py plagal.json --ending plagal` to hear C–Am–F–C. Add `--mode minor` in a separate run for Am–F–Dm–Am. Pass the resulting program to the same Portable DSP renderer. At 48 kHz both examples produce eight seconds of stereo PCM16 and matched byte for byte at block sizes 257 and 4096. `--ending dominant` is also available when the phrase should end on the fifth degree.

Run `python examples/sdk/preview-generated-harmony.py waltz.json --waltz --tempo-change 4320 90` and pass `waltz.json` to the same standalone WAV renderer. At 48 kHz the measured chord starts are 0, 72000, 156000 and 252000, with 348000 stereo frames overall (7.25 seconds). On Windows, 257-frame and 4096-frame blocks produced identical WAV bytes.

<a name="first-melody-generator"></a>

## First Melody Generator proposal

An application selects one existing melodic Track and one empty Clip, identifies the source Score and requests a complete 4/4 bar. The request includes the bar’s Source Tick and a MIDI root pitch. The first generator requires one structured triad over the entire bar. It uses the four quarter-note steps root, third, fifth and third in the requested register.

The fixture selects `lead` → `lead-clip`. Its Clip starts at Source Tick 3360 and the selected bar starts at 3840. The SDK would subtract the Clip’s start before writing `notes[].start`.

| Source Tick | Clip-local Tick | MIDI pitch |
| ---: | ---: | ---: |
| 3840 | 480 | 60 |
| 4800 | 1440 | 64 |
| 5760 | 2400 | 67 |
| 6720 | 3360 | 64 |

The writer would insert only four Notes into the selected Clip’s empty `notes` array. It would preserve the backing Track, Chord, Key and Clip placement. Recheck the exact base identity, note IDs, legal pitches and bounds before applying. Reject overlapping melody Notes, protected ranges and unresolved Takes or Clip Choices. Leave `velocity` absent when the caller supplies none.

This addition would reuse the Core note window and byte-preserving JSON editor. The draft Generation Note-scope verifier already checks Track and time boundaries for a package candidate. The first local implementation would make the Clip and add-only constraints explicit and would keep the published schema unchanged. Estimated cost is medium for both bindings and shared tests.

The hand-authored output passed the Core Validator and both SDK note readers. The bounded melody API is now available in TypeScript/JavaScript and Python. It generates and revalidates the same note positions before returning a separate Core. [Core fixture](../examples/sdk/melody-clip.ostf)

The SDK can apply a Melody candidate inside an existing OSTFP with mixer routing and an attachment. The archive and embedded Score are checked before editing. The example writes four notes to `lead-clip` and retains the `lead-mixer` route to `master`. [OSTFP example](../examples/sdk/melody-routing.ostfp)

Melody also accepts fixed 3/4 when the existing Clip and one structured triad cover the requested bar. Pass `--waltz` to either `offline-melody` example. At 960 PPQ the bar begins at Source Tick 2880 and the Clip at 2400. C4, E4 and G4 start at 2880, 3840 and 4800, with Clip-local starts 480, 1440 and 2400. The Provider context supplies `beatsPerBar: 3` (`beats_per_bar` in Python) and requires three pitch indices. Four beats remain the default when the field is absent.

<a name="first-bass-generator"></a>

## First Bass Generator proposal

The application chooses a Track and an existing empty Clip by ID and supplies a Source Tick aligned to a 4/4 bar and its MIDI root pitch. Core represents the bass notes on a `melodic` Track. The host chooses that track’s role from its own arrangement.

The first pattern uses a half-note root, a quarter-note fifth from the written triad, and a quarter-note root. With 480 PPQ and the Clip starting at 1680, the values below are the ticks stored in the Clip and read on the song clock.

| Source Tick span | Clip-local start | Duration in ticks | MIDI pitch |
| --- | ---: | ---: | ---: |
| 1920–2880 | 240 | 960 | 36 |
| 2880–3360 | 1200 | 480 | 43 |
| 3360–3840 | 1680 | 480 | 36 |

The same scoped Core checks used by Melody can verify the proposed range, original identity, note IDs and collisions. A caller-supplied provider will choose from the authorized triad root and fifth in the same three slots. New timing patterns and package adoption are later work. The authored witness reopened in both SDKs with the lead Track preserved, and the Core Validator passed the input and the witness. Implementation cost is medium across the two SDKs and the shared vectors. [Bass Core input](../examples/sdk/bass-clip.ostf)

TypeScript/JavaScript and Python now generate and materialize this pattern in standalone Core. The built-in pattern produces byte-identical output. The tests also cover a caller-supplied Provider.

Use `--waltz` in either offline Bass example for fixed 3/4. At PPQ 480 the root plays from Source Tick 1440 to 2400 and the fifth from 2400 to 2880. Their Clip-local starts are 240 and 1200. A custom Provider receives a three-beat context and supplies two pitch indices.

<a name="first-rhythm-generator"></a>

## First Rhythm Generator proposal

Choose an existing `drum` Track and empty Clip by ID. Its `drumKitId` resolves to a declared Drum Kit. The application supplies three distinct global Sound Slot IDs belonging to that kit for kick, snare and closed hat. The names and MIDI mappings can be used for display or export.

The first 4/4 pattern uses kick on beats 1 and 3, snare on 2 and 4, and a closed hat on every eighth note. Notes can start together on different slots. The example uses 480 PPQ, an empty Clip starting at Tick 1680 and a bar starting at Tick 1920. Each event is 120 ticks long. Core stores each event as `soundSlotId` in `notes`.

```text
     1   &   2   &   3   &   4   &
bd   ×   ·   ·   ·   ×   ·   ·   ·
sd   ·   ·   ×   ·   ·   ·   ×   ·
hh   ×   ×   ×   ×   ×   ×   ×   ×
```

Both SDKs read all 12 manually authored gates, including coincident starts. The Core Validator accepted the source and output. The generator reuses the identity and scope checks and adds kit membership, exact subdivisions and duplicate-hit validation. The current Core schema covers these events. Estimated implementation cost is medium. [Rhythm Core input](../examples/sdk/rhythm-clip.ostf)

TypeScript/JavaScript and Python now implement this bounded Rhythm slice. Both built-in providers produce the same 12 Core events and identical Core bytes. Custom providers can choose valid step and slot pairs on the same grid.

Fixed 3/4 uses six eighth-note positions. The built-in Rhythm places kick on beats 1 and 3, snare on beat 2 and closed hat on each eighth note, for nine hits. Run either `offline-rhythm` example with `--waltz`. A custom Provider can use steps 0–5 and up to 18 distinct hits.

<a name="first-phrase-generator"></a>

## First Phrase Generator proposal

Run either `offline-phrase` example with `--mixed-meter` to generate two melody notes, two bass notes and eight drum hits in one 6/8 bar after a 4/4 intro. At 480 PPQ, the bar starts at Source Tick 1920 and ends at Tick 3360, where 3/4 begins. All three parts share the same starting tick. The active meter determines the bar grid, and the selected bar must fit before the next change.

A Phrase request chooses the Melody, Bass and Rhythm Clip IDs for one 4/4 bar on three different Tracks. The example uses one authored C triad, a drum kit with three slots and no network connection. All candidates reference the exact same original Core and the same bar.

The apply operation first checks each candidate against the original Core. It then combines only the three `notes` arrays in a new Core artifact, with each Clip’s own starting position. The host can use that complete artifact as one edit. A stale input, duplicated role target, or invalid part prevents the edit as a whole.

| Part | Clip start | First stored start | Events |
| --- | ---: | ---: | ---: |
| Melody | 1680 | 240 | 4 |
| Bass | 1440 | 480 | 3 |
| Rhythm | 1440 | 480 | 12 |

Both SDKs reopened the assembled witness and read 4 lead notes, 3 bass notes and 12 drum notes from Source Tick 1920. The Core Validator accepted both files. The design reuses the individual rules and adds a shared identity and atomic output. Estimated implementation cost is medium. Both SDKs now reuse the package edit path to apply the three parts to an OSTFP with routing-only Production. The resulting archive preserves the three mixer routes and the attachment. Transport to an external provider remains a later milestone. [Phrase Core input](../examples/sdk/phrase-clips.ostf) [OSTFP example](../examples/sdk/phrase-routing.ostfp)

Run either offline Phrase example with `--waltz --existing-project` to use the routed 3/4 sample. Both SDKs reopened the same 6219-byte project, preserved the three mixer routes to master and retained the bound attachment. [Routed 3/4 project](../examples/sdk/phrase-routing-waltz.ostfp)

With either language, add `--output-project reviewed.ostfp` to save the generated project to an unused path. To audition its generated second bar as PCM24, run the following commands. The rehearsal WAV uses the packaged Score's notes, while the saved OSTFP carries the production routing and attachment.

```sh
python examples/sdk/offline-phrase.py --waltz --existing-project --output-project reviewed.ostfp
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY reviewed.ostfp audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues --sample-bits 24
```

TypeScript/JavaScript and Python can now generate and apply the three candidates in one Core. The examples produce the same 2,891 bytes. The tests cover a rejected part, stale input and a byte-limit failure after the parts have been checked.

<a name="sequence-two-phrase-bars"></a>

### Sequence two arranged bars

The app generates a C bar into three empty Clips, reviews it in memory, then uses that exact intermediate Core as the input for an F bar in three other empty Clips. Both stages use the existing one-bar API. The app writes a single complete Core to standard output after both stages succeed. A disabled target in the second bar stops the sequence before any Core bytes are printed.

```sh
node examples/sdk/offline-phrase-sequence.mjs
python examples/sdk/offline-phrase-sequence.py
```

At PPQ 480 each bar is 1920 Source Ticks. The second lead Clip starts at 1680, so its first generated note is saved at Clip Tick 240 and plays at Source Tick 1920. The resulting Core contains 4 lead notes, 3 bass notes and 12 drum hits per bar. The input fixture and both SDK examples are included. [Core](../examples/sdk/phrase-two-bars.ostf) · [JavaScript](../examples/sdk/offline-phrase-sequence.mjs) · [Python](../examples/sdk/offline-phrase-sequence.py)

<a name="audition-generated-phrase"></a>

### Audition the lead and bass

The audition app reads the lead and bass Notes on the Source Tick clock, converts their positions to sample frames, and hands a two-voice program to the independent renderer. At 112 BPM it rounds each rational position to the nearest 48 kHz frame, with ties rounded to even. Bar 2 starts at frame 102857. The WAV contains 205714 stereo PCM16 frames.

```sh
python examples/sdk/offline-phrase-sequence.py > phrase.ostf
python examples/sdk/preview-generated-phrase.py phrase.ostf phrase.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so phrase.json phrase.wav --voice-pool 2 4096 --block-frames 4096
```

## Roadmap and tests

1. **A–D.** Inventory and propose module, wire and API boundaries. Verify Harmony selectors and preservation against actual package fixtures before advertising support. Small to medium.
2. **E.** After approval, build the shared offline Harmony fixture in JavaScript and Python. Save, validate and reopen an adopted Core. Prove offline execution and update the API index and examples. Medium.
3. Connect independent Providers through the same verifier. Check stale, changed and out-of-scope outputs, cancellation and late results. Validate any 6.0 Exchange binding separately. Medium to large.
4. Extend to Melody, Bass, Rhythm and multi-part Phrase. Use note ownership, explicit drum and beat mappings and one coherent adoption transaction. Split substitutions and meter changes into separate work. Medium to large.

Test non-default PPQ, starts on bar boundaries, enharmonic spelling, existing overlaps, protected ranges, ID collisions, safe-integer limits, unknown requirements and failure preservation. Keep current SDK compatibility tests and Validator/Converter smoke checks running. Include independent reference values and actual package bytes.

For this investigation, both existing SDK Validators accepted a hand-authored copy of the 6.0 empty Score with the four Chord rows above. They returned zero diagnostics and the same SHA-256 (09360225a9acaa24809b59e77fa3af65c1ad1a03293c1f3edf7bc09fb352d7a3). This checks the Core representation. Provider execution, the Harmony selector and package adoption remain to be validated.

## Overview addition

Place the proposed offline engine next to external AI under Generation. Both yield candidates. Show adopted chords moving to Core, optional measurements entering from Analysis, and DSP processing audio on the preview or render path. Keep the proposal label until SDK evidence supports a declared operation.

<a id="generation-bar-numbering"></a>

## Source Ticks and bar numbering

Generation starts use Source Ticks measured from tick 0. At 480 PPQ in 4/4, the first two bars start at 0 and 1920. Setting `timeline.barOrigin` to 1 changes the displayed bar numbers. Harmony, Melody, Bass, Rhythm and Phrase preserve both the positions and the saved numbering.

Fixed 3/4 is also supported for Harmony. A single meter declaration at tick 0 supplies the bar length. Run `node examples/sdk/offline-harmony.mjs --waltz` or `python examples/sdk/offline-harmony.py --waltz` with an installed SDK. At 960 PPQ, the examples reopen their project with chords C–F–G–C at ticks 0, 2880, 5760 and 8640. Existing 4/4 recipes remain valid.

Use `--six-eight` to keep the compound meter in the saved Core. Each chord covers six eighth notes. At 960 PPQ, the other inputs and output ticks match the 3/4 example. The standalone Bass and Phrase examples also accept `--six-eight`. At 480 PPQ, the two Bass notes start at Source Tick 1440 and 2160 and each lasts 720 ticks. Phrase combines two melody notes, two bass notes and eight drum hits.

Use `--mixed-meter` with either `offline-harmony` example to generate four 6/8 bars after a 4/4 intro at 480 PPQ. Reopening the OSTFP shows C–F–G–C at Source Ticks 1920, 3360, 4800 and 6240. Each chord lasts 1440 ticks. The following 3/4 starts at Tick 7680, the exclusive end. The four selected bars must fit within one meter span.

Run either `offline-melody` example with `--six-eight`. At 960 PPQ the provider receives two 1440-tick slots and chooses a chord pitch for each.

| Note | Source Tick · start | Source Tick · end |
| --- | ---: | ---: |
| C4 · root | 2880 | 4320 |
| G4 · fifth | 4320 | 5760 |

The Rhythm examples accept `--six-eight`. The built-in provider plays the kick at step 0 and snare at step 3, with hats on all six eighth notes. At 480 PPQ, the saved events begin at Source Ticks 1440 and 2160 for the kick and snare. The context supplies `meter: "6/8"` to custom Providers.

The SDK supplies the fixed source `meter` (`"3/4"`, `"4/4"`, or `"6/8"`) to HarmonyProvider. For example, at 960 PPQ the Provider can tell a 3/4 waltz from a 6/8 bar even though both report 2880 ticks per bar. Candidates from earlier SDKs may omit `meter`. A supplied value must agree with the source when the candidate is materialized.

Keep the same C–F–G–C and quarter-note tempo, then compare the pulse. Use `--waltz --meter-clicks` or `--six-eight --meter-clicks` and pass the resulting JSON to the independent renderer with `--voice-pool 4 4096`. At 120 BPM and 48 kHz, each bar takes 72000 frames. The 3/4 clicks start at 0, 24000 and 48000 within each bar. In 6/8 they start at 0 and 36000. The first click of each bar is stronger.


| Eighth-note grid | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 3/4 | **●** | · | ● | · | ● | · |
| 6/8 | **●** | · | · | ● | · | · |

Run either `offline-phrase` example with `--waltz` for one fixed 3/4 bar. At 480 PPQ, all three parts start at Source Tick 1440. The combined Core contains three Melody notes, two Bass notes and nine Rhythm hits. The verified score-only OSTFP edit reopens the same Score bytes.

Pass `examples/sdk/phrase-two-bars-waltz.ostf` to either sequence example to generate two 3/4 bars. The written C and F chords start at Source Ticks 0 and 1440. The example preserves display bar numbering and returns six Melody notes, four Bass notes and 18 Drum hits. The pitched-part preview starts bar two at sample frame 77143 and renders 154286 stereo frames at 48 kHz. The same installed renderer produced identical WAV bytes with 257- and 4096-frame blocks. [3/4 Core](../examples/sdk/phrase-two-bars-waltz.ostf)

Pass `examples/sdk/phrase-two-bars-six-eight.ostf` to the sequence example and use `--drum-cues` for the audition. At 120 BPM and 48 kHz, the lead and bass play together at frames 0, 36000, 72000 and 108000. The two bars contain four lead notes, four bass notes and 16 drum hits. The independent renderer produced identical three-second stereo WAVs with 257- and 4096-frame blocks. [6/8 Core](../examples/sdk/phrase-two-bars-six-eight.ostf)

<a id="audition-three-parts-with-drums"></a>

### Audition the three drum slots

Add `--drum-cues` to `preview-generated-phrase.py` and render the result with `--voice-pool 4 4096`. The app maps `bd` to 55 Hz, `sd` to 180 Hz and `hh` to 1600 Hz as cue sounds. The input Core still describes the three drum sounds by Sound Slot ID. On the two-bar 3/4 example the native renderer played six lead notes, four bass notes and 18 drum cues, with WAV bytes identical at block sizes 257 and 4096. [Preview script](../examples/sdk/preview-generated-phrase.py)

<a name="compose-four-bars-offline"></a>

## Compose four bars offline

The supplied 3/4 Core template has four empty clips in each of three tracks. Harmony proposes four chords. The app checks and materializes the chords in a new Core, then uses each written root and Source Tick in its Melody, Bass and Rhythm requests. It writes a complete Core only after all four bars pass the clip and range checks.

```mermaid
flowchart LR
    Template["Core · empty clips"] --> Harmony["Generate and check chords"]
    Harmony --> Phrase["Apply one Phrase per chord"]
    Phrase --> Core["Completed Core · four arranged bars"]
```


```sh
node examples/sdk/compose-offline.mjs > composed.ostf
python examples/sdk/compose-offline.py --seed 4 --ending plagal > seeded.ostf
```

The default progression is C–F–G–C. With `--seed 4 --ending plagal` the result is C–Dm–F–C. The three tracks contain 12 lead notes, 8 bass notes and 36 drum hits. [Core template](../examples/sdk/composition-four-bars.ostf)

The figure reads the four Chords and the three Tracks from the two saved Core files. Gold marks the chord change in bars 2 and 3. The drums keep the same rhythmic pattern.

![Four bars of default and seeded composition with chord names, melody and bass gates, and drum hits](images/compose-offline-four-bars.svg)

```sh
python examples/sdk/draw-composed-bars.py composed.ostf seeded.ostf compose-offline-four-bars.svg
```


Use `--key Db --ending plagal` for Db–Bbm–Gb–Db or `--key E --mode minor --ending plagal` for Em–C–Am–Em. The app uses the written semitone alteration in each chord root to choose MIDI pitch. A key already declared in the input is checked before any edits.

To hear the difference across the same arrangement, run either `compose-offline` example with `--mode minor` and with `--mode harmonic-minor`. Both default to A. In bar 3 the progression changes from Em to E, and the second lead note moves from G4 (MIDI 67) to G♯4 (68). The Bass and Rhythm tracks contain the same notes in both files. The standalone DSP preview differed only within that note's window, from sample frame 180002 through 205712 at 48 kHz.


<a name="compose-after-an-intro"></a>

Pass a prepared `.ostfp` to arrange four bars in an existing project. The example writes a complete OSTFP to standard output after all four bars succeed. It uses the SDK’s bounded Harmony and Phrase edits, rebinds compatible Production routing to the new Score, and retains attached asset bytes. This example accepts up to 32 members and 64 KiB each of archive and expanded data.

Use `--output` to write the completed Core or OSTFP to a new path. The examples refuse to overwrite an existing path. You can pass the resulting file directly to the Phrase audition command.

```sh
python examples/sdk/compose-offline.py prepared.ostfp --output arranged.ostfp
```

The routing regression composes a prepared 6/8 OSTFP, reopens the Score and Production document, and checks that the routing and attachment are preserved. It auditions bar 2 with drum cues from both the composed OSTFP and standalone Core and checks the PCM24 WAV bytes for equality.

### Compose after an existing intro

The sample score has an existing G chord and lead note in bar 1. Start the four-bar generation at Source Tick 1440, the beginning of bar 2 in its 3/4 meter at 480 PPQ. Bars 2–5 get C–F–G–C and the intro keeps its chord and note. The composer requires four prepared bars at the selected boundary. It emits no score if the target already contains a chord or the start falls inside a bar.

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-with-intro.ostf --start-tick 1440 > after-intro.ostf
python examples/sdk/preview-generated-phrase.py after-intro.ostf after-intro.json --start-bar 2 --bars 4 --drum-cues
```

Audition bars 2–5 with the same standalone renderer below. At 48 kHz and 112 BPM this selection produces 308,571 stereo frames. [Core with an intro](../examples/sdk/composition-with-intro.ostf)

### Generate four 6/8 bars after a 4/4 intro

At 480 PPQ, the template has a 4/4 intro ending at Source Tick 1920, four 6/8 bars, then 3/4 from Tick 7680. The seeded example places C, Dm, F and C at Ticks 1920, 3360, 4800 and 6240. Each bar receives two lead notes, two bass notes and eight drum hits. The intro chord and note, the outro section and all three meter declarations remain in the saved score. [Mixed-meter Core template](../examples/sdk/composition-mixed-meter.ostf)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-mixed-meter.ostf --start-tick 1920 --seed 4 --ending plagal --output mixed-meter.ostf
```

With the saved `mixed-meter.ostf`, request bars 2–5. The Source Tick interval 1920 to 7680 selects the same 96 events. On Windows the direct Core render and the local MCP render from an OSTFP containing that Core matched all 308,571 stereo PCM24 frames at 48 kHz. The waveform marker data starts with 6/8 at frame zero. The next 3/4 begins at the exclusive end of the excerpt.

```sh
python examples/sdk/preview-generated-phrase.py mixed-meter.ostf mixed-meter.json --start-bar 2 --bars 4 --drum-cues --include-score-clock
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY mixed-meter.json mixed-meter.wav --block-frames 4096 --voice-pool 4 65536 --sample-bits 24
```

To draw a waveform from the same selection, pass the current native WAV inspector to the local MCP example. The start marker shows 6/8 at frame 0. The final marker shows the end of the excerpt at frame 308,571.

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --start-bar 2 --bars 4 --drum-cues --sample-bits 24 --include-score-clock --measure-with WAV_INSPECTOR --measure-window-frames 24000 --measurement-svg mixed-meter.svg
```

<a name="prepare-portable-gain-events"></a>

### Prepare Portable DSP gain events from a saved project

The Production lane targets device `lead-gain` and graph parameter `level`. The graph maps that normalized parameter to linear gain from 0.25 to 1. The example reads the bound documents, carries the value at the excerpt start and converts later points from Source Ticks to local audio frames.

```mermaid
flowchart LR
    L["Production · deviceId / parameterId"] --> G["Portable DSP · parameters[]"]
    T["Core · tempo / Source Tick"] --> F["initialGain / frame / linearGain"]
    G --> F
    F --> D["Portable DSP C · GainEvent"]
```

[Download the example OSTFP](../examples/sdk/portable-gain-step.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-step.ostfp lead-gain-envelope --source-ticks 1 10
```

For `[1, 10)`, the plan starts at gain 0.25, changes to 0.625 at frame 54 and reaches 1 at frame 375. The point at Tick 10 is outside the excerpt. The reference test sends the plan to the installed C gain smoother as zero-ramp changes and compares the Float32 samples. This example handles one gain node with a numeric step lane and a continuous linear mapping.

The [linear-lane example](../examples/sdk/portable-gain-linear.ostfp) ramps gain across a tempo change. The client splits the ramp at tempo changes and automation points, evaluates each section at its first and last sample, and sends sample-frame gain events to the same C processor. The reference test compares 514 frames at 48 kHz against gains independently calculated from Source Tick.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-linear.ostfp lead-gain-envelope --source-ticks 0 11
```

Save the JSON output as `gain.json` and pass it to the [standalone WAV tool](../sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav) with a WAV matching the plan's sample rate, channel count and frame count.

To start inside the ramp, change the selection to `--source-ticks 3 9`. The exact excerpt origin is 1125/7 frames. The plan starts at gain 0.6875 and applies the new tempo from local frame 54 and the next point from frame 225. The 268-frame reference compares gains evaluated at the exact fractional origin. Rounding that origin before evaluation changes the sampled values.

After exporting that 268-frame plan as `gain.json`, give an external WAV tool the plan and a matching 48 kHz stereo WAV. Measure or save local frames `[48, 60)` to inspect the tempo change at local frame 54. These frame positions start at the exported excerpt's origin.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json --start-frame 48 --frame-count 12 --frames-per-window 5
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav excerpt.wav --gain-plan gain.json --start-frame 48 --frame-count 12
```

For MCP, pass the exported JSON as `gainPlan` to `portable_dsp_wav_preview_gain_plan` or `portable_dsp_wav_gain_plan`, with `startFrame: 48` and `frameCount: 12`. The reference test opens only the WAV in the separate adapter directory and checks the three preview windows and the saved PCM24 excerpt against the full render.

The distribution jobs retain this example as `portable-dsp-gain-excerpt-*`. The archive includes `gain-plan.json`, the source, full render and excerpt WAVs, the MCP reports and `input-identities.json`. The `capture.json` manifest records each file's SHA-256. Run the following command to reproduce the saved excerpt from an extracted `capture` directory.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY capture/source.wav replay.wav --gain-plan capture/gain-plan.json --start-frame 48 --frame-count 12 --expected-input-identities capture/input-identities.json --reject-clipping
```

Use `verify_gain_excerpt.py` to check the archive's file identities and recalculate the preview levels from the saved audio. Supplying `--library` also replays the preview and checks the WAV byte for byte.

```sh
python -S sdk/portable-dsp/examples/c-api/verify_gain_excerpt.py capture --library SHARED_LIBRARY
```

<a id="audition-a-track-with-its-saved-gain-lane"></a>

### Audition a track with its saved gain lane

Render the same lead track twice from the example OSTFP. The first command renders the dry track. The second applies the saved gain lane from a device on that track. The project stays unchanged. This example applies one gain stage and leaves general Production Session mixing to the host. Add `--describe-output` to inspect the gain plan without writing a WAV. [Example OSTFP](../examples/sdk/portable-gain-audition.ostfp)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-dry.wav --source-ticks 0 1920 --part lead --sample-bits 24
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-wet.wav --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope
```

For a saved gain lane, the audition client discovers gain measurement over local MCP before rendering. It passes the dry WAV, gain plan and frame-range identities from the preview to the writer. The savedGainPreview field contains before and after peak and RMS and the checked input identities.

Use preview-only mode to report peak and RMS from local MCP. Omit the output path. With a window size, the report includes absolute frames within the audition and a final short window when needed. The command uses a temporary dry WAV and saves no WAV. The same mode works with a low-pass plan.

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --preview-effect --measure-window-frames 6000
```

<a id="compare-a-tracks-saved-gain-levels"></a>

### Compare levels before and after saved gain

Measure the same rendered lead before and after applying its saved lane. The chart shows peak bars and RMS lines for 6,000-frame windows. The upper panel marks Score time, and the lower panel marks gain events at their actual sample frames. Hover over a marker in the SVG to read its exact frame. In this example, full-range RMS went from 0.128 to 0.087 on both channels.

![Measured peak and RMS before and after applying the saved lead gain lane](images/lead-saved-gain-comparison.svg)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --measure-with WAV_TOOL --measure-window-frames 6000 --measurement-svg lead-gain.svg --include-score-clock
```

<a id="apply-saved-gain-to-an-audio-region"></a>

### Apply saved gain to a recorded audio clip

This OSTFP binds a stereo WAV to two Audio Regions. Choose `recording-track-clip` to process the crop on the channel that owns `lead-gain-envelope`. The result is a 750-frame PCM16 WAV. Frame 0 in the exported WAV comes from frame 3 in the recording and plays at frame 375 on the Score timeline. Gain changes from 0.25 to 1.0 halfway through the crop (output frame 375, Score timeline frame 750).

```mermaid
flowchart LR
    source["Bound recording · start at source frame 3"] --> clip["Selected Audio Region · timeline frames 375–1125"]
    clip --> lane["Owning Audio Track · saved gain lane"]
    lane --> output["Output WAV · 750 frames"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-region.ostfp lead-gain-envelope --audio-region-id recording-track-clip --library SHARED_LIBRARY --output-wav recording-with-gain.wav
```

This isolated effect preview supports native PCM16/PCM24 Regions at the saved graph rate and channel width, with the saved clip gain and fades. Host mixing and other effects require separate rendering. The OSTFP and its bound recording are preserved. [Download the example OSTFP](../examples/sdk/portable-gain-audio-region.ostfp)

**Fractional placement.** In the second example, the clip starts at `3000/7` on the Score frame grid. The first output sample belongs to frame `429` and interpolates the recording `3/7` of a frame past the saved crop start. This reference holds the crop’s last sample at the end and samples gain on the same integer output frames. Use the command above with the fractional example file. [Fractional placement example](../examples/sdk/portable-gain-fractional-region.ostfp)

**Tempo change inside the clip** The third example keeps one straight gain ramp in Source Ticks. At Tick 4 the tempo moves from 112 to 140 BPM, so the same gain change per Tick takes fewer samples after the change. The WAV contains 375 frames. The first frame at the new tempo is Score frame 215, or output frame 161. [Tempo-change example](../examples/sdk/portable-gain-region-tempo-change.ostfp)

<a id="export-part-of-a-native-audio-region"></a>

### Export part of the clip

Add `--source-ticks START END` to export a half-open interval within the chosen Audio Region. In the tempo-change example, `[3, 8)` produces 225 frames. It starts at source frame 110 plus the original clip’s `3/7`-frame interpolation phase. The exported samples match frames 107 through 331 of the whole-clip WAV.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-tempo-change.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-ticks-3-8.wav
```

<a id="apply-the-recorded-clip-level-before-the-device"></a>

### Apply saved clip gain before the device

The level example stores `gainDb` on the Audio Region and a separate gain ramp on its track device. Playback interpolates the recording, applies the clip’s +6.02 dB, then runs the device gain. The floating-point signal retains values above full scale between the two gain stages. PCM limits apply when the result is written to WAV. [Download the clip-level example](../examples/sdk/portable-gain-region-level.ostfp)

```mermaid
flowchart LR
    crop["Read and interpolate the crop"] --> trim["Audio Region gainDb"]
    trim --> device["Track device gain lane"]
    device --> wav["Write the PCM WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-level.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-clip-level.wav
```

<a id="keep-clip-fades-when-exporting-a-selection"></a>

### Keep the original fades when exporting a selection

This reference applies `fadeInTicks` and `fadeOutTicks` as linear amplitude envelopes on the original clip’s Source Tick clock, before device gain. The example clip spans `[1, 9)`. Its fade-in runs from Tick 1 to 5 and crosses the tempo change at Tick 4. Its fade-out starts at Tick 6 and reaches zero at the exclusive end, Tick 9. Exporting `[3, 8)` starts inside the original fade-in and ends inside the original fade-out. [Clip with saved fades](../examples/sdk/portable-gain-region-fades.ostfp)

```mermaid
flowchart LR
    fadeIn["Fade in · Ticks 1–5"] --> level["Full clip level · Ticks 5–6"] --> fadeOut["Fade out · Ticks 6–9"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-fades.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-fades.wav
```

<a id="stop-at-the-earlier-native-clip-endpoint"></a>

### Stop at the earlier clip or source endpoint

A native clip plays at the recording's original rate. The WAV stops at the earlier of the saved timeline end and the end of the bound source crop. A selection extending beyond the crop stops at the same boundary. The saved fade stays anchored to the original clip. The receipt reports the actual end, the declared clip end and the source crop end separately.

| Earlier endpoint | Exported frames | Example |
| --- | ---: | --- |
| Timeline ends first | 696 | [OSTFP](../examples/sdk/portable-gain-region-short-timeline.ostfp) |
| Source crop ends first | 750 | [OSTFP](../examples/sdk/portable-gain-region-short-crop.ostfp) |

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-short-crop.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 21 23 --library SHARED_LIBRARY --output-wav recording-to-source-end.wav
```

<a id="mix-native-clips-before-the-track-device"></a>

### Mix native clips before the track device

Use the Production Audio Track channel ID to preview a range as PCM24. The example reads each active clip at its original source phase, applies its saved level and fades, then sums the clips in floating point before running the track’s saved device gain. It keeps silence in the selected range, including the 375-frame gap after the overlap. The result is a pre-fader preview of ordinary native clips. The DAW remains responsible for Take Groups, Audio Model, other devices and downstream routing. [Open the Audio Track example](../examples/sdk/portable-gain-audio-track-mix.ostfp)

```mermaid
flowchart LR
    a["Clip A · saved level"] --> mix["Float sum · gaps are silent"]
    b["Clip B · saved fade"] --> mix
    mix --> device["Saved device gain"] --> output["PCM24 WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-mix.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --library SHARED_LIBRARY --output-wav recording-track.wav
```

<a id="listen-after-the-saved-fader-and-pan"></a>

### Listen after the saved fader and pan

Add `--post-fader` to apply the Audio Track’s saved fader and pan after the device stage. The default export remains pre-fader. The stereo preview uses linear balance. In the example, the fader at −6.02 dB halves both channels and pan +0.5 halves the left again. The result is one-quarter of the left and one-half of the right signal at the device output. PCM limiting occurs when writing the WAV. [Fader and pan example](../examples/sdk/portable-gain-audio-track-controls.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-controls.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --post-fader --library SHARED_LIBRARY --output-wav recording-post-fader.wav
```

<a id="follow-saved-track-automation"></a>

### Follow saved track automation

The post-fader example reads the selected Audio Track’s gain, pan and mute lanes on the original Score clock. It interpolates gain in dB and pan as a numeric balance. Mute uses steps. The example changes from 112 BPM to 140 BPM at Tick 4. Its mute lane leaves the start silent, opens at Tick 2, mutes at Tick 7 and opens again at Tick 8. The pre-fader export continues to provide the device output. [Automation example](../examples/sdk/portable-gain-audio-track-automation.ostfp)

```mermaid
flowchart LR
    device["Track device output"] --> controls["Saved gain and pan"] --> mute["Saved mute"] --> wav["WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-automation.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --post-fader --library SHARED_LIBRARY --output-wav recording-automated.wav
```

<a id="preview-a-saved-send-at-the-bus-input"></a>

### Preview a saved Send at the Bus input

`--send-id` selects a saved Send from the Audio Track. The command uses its pre- or post-fader tap, its gain and enable automation, and the source track’s mute. The fixture keeps the direct output routed to `master` and sends a separate signal to `cue-bus`. `cue-pre` taps the device before the fader, `cue-post` taps after gain and pan, and the disabled `cue-off` exports silence. The WAV represents just the selected contribution at the Bus input. [Send example](../examples/sdk/portable-gain-audio-track-sends.ostfp)

```mermaid
flowchart LR
    device["Device output"] --> fader["Track fader and pan"] --> direct["Direct output · master"]
    device -->|preFader| send["Selected Send · gain, enable and source mute"]
    fader -->|postFader| send
    send --> bus["Bus input · cue-bus"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-id cue-pre --library SHARED_LIBRARY --output-wav cue-bus-input.wav
```

<a id="combine-sends-at-one-bus-input"></a>

### Combine the track’s Sends at one Bus input

Use `--send-bus-id` to add this Audio Track’s saved Sends to the selected Bus. In the example, `cue-pre` and `cue-post` contribute at their own tap points and times. The disabled `cue-off` contributes zero. The command adds the gains for the shared device signal in floating point and converts the sum to PCM24 once. The WAV is this track’s contribution at the Bus input. The direct track output and the Bus’s own processing belong to separate stages.

```mermaid
flowchart LR
    pre["cue-pre · pre-fader"] --> bus["Sum · cue-bus input"]
    post["cue-post · post-fader"] --> bus
    off["cue-off · disabled"] --> bus
    bus --> wav["One PCM24 export"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-bus-id cue-bus --library SHARED_LIBRARY --output-wav combined-cue-bus-input.wav
```

<a id="mix-sends-from-multiple-audio-tracks"></a>

### Mix Sends from multiple Audio Tracks

Select the Bus with `--bus-mix-id` and supply each incoming Audio Track and its saved device gain lane with `--bus-source`. Each source has an independent device processor. The command applies that track’s saved Send settings, aligns the results on the Score frame grid, and adds them in floating point before writing one PCM24 WAV. The export contains the selected contributions at the Bus input. [Multi-source Bus example](../examples/sdk/portable-gain-multi-source-bus.ostfp)

```mermaid
flowchart LR
    a["Recording track · first gain device"] -->|Sends| mix["Aligned Bus input"]
    b["Other track · second gain device"] -->|Sends| mix
    mix --> wav["One PCM24 WAV"]
    a --> direct["Saved direct output · post-fader"] --> mix
    mix --> device["Saved Bus gain device"] --> fader["Bus gain · balance · mute"] --> output["Post-fader PCM24 WAV"]
    mix -.-> fader
    fader --> masterSum["Sum of selected Bus outputs"]
    masterSum --> masterDevice["Optional saved master gain device"] --> master["Master gain · balance · mute"] --> masterWav["Master contribution WAV"]
    masterDirect["Audio Track direct output · post-fader"] --> masterSum
    second["Second Bus output"] --> masterSum
    second -.->|Saved route to parent| mix
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-multi-source-bus.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --source-ticks 1 100 --library SHARED_LIBRARY --output-wav cue-bus-mix.wav
```

Add `--post-fader` and use `portable-gain-bus-output.ostfp` to hear the same selected Sends through the Bus fader, stereo balance and mute automation. The Bus controls act on the floating-point sum before WAV conversion. The result stops at the Bus output. Use a Bus with an empty device chain. In the original fixture the Bus input is audible and the Bus output is silent because the Bus is muted. [Automated Bus output example](../examples/sdk/portable-gain-bus-output.ostfp)

Use the Bus device example and add `--bus-gain-lane cue-envelope` to the same command. The selected Sends are summed before one Portable DSP gain device processes them. The WAV captures the signal after that device. Add `--post-fader` to include the saved Bus fader, balance and mute. The saved device must be the only device on the selected Bus and use the same sample rate and channel width as the Sends. [Bus device example](../examples/sdk/portable-gain-bus-device.ostfp)

To include a saved direct output, use the direct-route example and add `--bus-direct-source recording-track lead-gain-envelope`. It takes the Audio Track signal after the fader, balance and mute and checks that the saved output points to this Bus. Select both source options to hear both saved routes from the same track with one gain processor. [Direct and Send routing example](../examples/sdk/portable-gain-bus-direct.ostfp)

To hear the selected contribution at the master, use the master example with the Send, direct-source and Bus gain options above and add `--master-output` in place of `--post-fader`. The command follows the Bus’s saved direct output to the master and applies the master’s saved gain, stereo balance and mute on the same Score clock. The WAV contains only the selected Bus contribution. This command uses a matching channel width and an empty master device chain. [Bus-to-master example](../examples/sdk/portable-gain-bus-master.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-bus-master.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --bus-direct-source recording-track lead-gain-envelope --bus-gain-lane cue-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav selected-bus-master.wav
```

For two Buses, use `--master-bus-source` or `--master-bus-direct-source` to identify the Bus and Audio Track for each selected route. Use `--master-bus-gain-lane` for each saved Bus gain device. The preview combines the processed Bus outputs on the same frame grid before applying the master mixer and exporting PCM24. [Two-Bus sample](../examples/sdk/portable-gain-master-two-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-two-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav two-buses-master.wav
```

In the nested example, the return Bus feeds the cue Bus through its saved output. The grouped master preview follows that route, adds the cue Bus’s selected local input, then applies the cue device and fader to the sum before it reaches the master. [Nested Bus example](../examples/sdk/portable-gain-nested-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-nested-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav nested-buses-master.wav
```

Use `--master-gain-lane master-envelope` with the master device sample. The selected Bus outputs are summed in floating point, passed through the single saved master gain device, then through the master fader, stereo balance and mute. The master device uses the same frame grid and channel width as the mix. [Master device sample](../examples/sdk/portable-gain-master-device.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-device.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-source parallel-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-device.wav
```

Add `--master-track-source other-track secondary-envelope` to that example to include the track’s saved direct output to the master alongside its Bus Sends. The direct signal includes the track’s fader, stereo balance and mute. To audition only the direct route, keep the track option and omit the Bus source and Bus gain options.

For a track with an empty device chain, use `-` in place of the lane ID and supply `--native-sample-rate` for its WAV rate. The preview uses saved clip levels, fades and mixer routes at that rate without resampling. This example combines the device-free track’s direct output and Send with a separate track that still uses its saved gain device. [Device-free track example](../examples/sdk/portable-gain-master-native-track.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-native-track.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-source parallel-bus other-track - --master-track-source other-track - --native-sample-rate 48000 --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-native-track.wav
```

If every selected track, Bus and master has an empty device chain, omit `--library`. This sample contains a Core score, a Production Session and audio assets. Its saved clip and mixer controls work without a Portable DSP document or shared library. [Production-only example](../examples/sdk/portable-gain-production-only.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --output-wav production-only-master.wav
```

Use `--list-mixer-routes` before choosing a preview. The JSON lists saved outputs, Send IDs, device gain lanes and candidate paths to the master. A route includes `sourceArguments` and any required `mixerArguments`. When combining routes, supply each shared mixer option once. Choose the Source Tick range and native sample rate separately. The render checks the actual clips and frame grid for that range.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --list-mixer-routes
```

To validate the selected interval before writing audio, replace `--output-wav FILE` in a Track, Bus or Master preview with `--check-mix`. It checks the same clip placements, PCM crops, rate, channel width and routes as the render. If the mix uses gain devices, supply the same library so the check can initialize them. The JSON reports the planned frames and device count. Processing blocks and writing a WAV happen during the render.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --check-mix
```

Each selected track reports `clipSpans`. For an included clip, `timelineFrameRange` gives its placed frames and `wavFrameRange` gives the source frames actually read, including any interpolation neighbor. Both ranges are zero-based and half-open. `firstWavFramePosition` preserves the exact fractional position as text. Muted clips and crops with no usable frames have their own states. `uncoveredTimelineFrameRanges` identifies gaps in clip placement before track and mixer processing.

The report also shows `mutedTimelineFrameRanges` where a selected channel mute applies, including the source channel of a pre-fader Send. A Send’s `disabledTimelineFrameRanges` shows when its own enable control is off. These are separate zero-based, half-open ranges on the same frame grid as `clipSpans`. An open route can still carry silence from a clip gap, zero level or an upstream stage.

`possibleSources` combines each track’s clip coverage with the mute and Send enable controls along its selected path. Each row identifies the route with `channelPath` and, for Sends, `sendId`. Its half-open `timelineFrameRanges` show where those controls allow a prepared clip to reach the selected tap. An empty range list means the route has no eligible frames. The intervals express routing eligibility. Audio samples and gain can still yield silence within an eligible interval.

When writing a Track, Bus or Master WAV, add `--measure-output` to report the PCM that was actually written. `pcmMeasurement` contains the absolute sample peak in each channel, the number of frames where every channel is zero, and the half-open extent from the first to the last nonzero frame. That extent can contain quiet gaps. It is `null` for an entirely silent export.

With `--measure-output`, `sourceRangeComparison` also merges the selected paths’ possible source ranges and compares them with the PCM actually written. It counts nonzero frames inside and outside the merged ranges, and zero frames inside. The merged ranges come from clip and routing controls. The counts come from quantized samples.

`audioResult.wavIdentity` records the SHA-256 and byte count of the complete WAV, including the RIFF header and any padding. Compare both values with a copied WAV to check whether the measurement report still matches it. The exporter hashes the finalized WAV in bounded chunks before placing it at the requested destination.

To verify a copy without opening the source project, run `python examples/sdk/mixer_output_measurement.py measurement.json production-only-master.wav` with the JSON printed by a measured export. The check compares file identity, WAV metadata and sample counts in the reported ranges. Recomputing route eligibility takes the source project.

External applications can run `python examples/sdk/mixer_output_measurement.py --describe` to get the positional argument order and the JSON schemas for input and successful output. Discovery opens neither file. Verification reads both inputs and writes its JSON to standard output. A failed check returns a nonzero exit status and a diagnostic on standard error.

An optional MCP stdio adapter exposes the verifier as `ostf_verify_mixer_wav_measurement`. In an environment with the pinned Portable DSP MCP dependencies, configure the client to launch `python examples/sdk/mixer_output_measurement_mcp.py measurement.json production-only-master.wav`. The local operator selects the two files at startup. The tool takes `{}` and returns the same structured result as the CLI. A mismatch returns `verification_failed`. [Optional dependencies](../sdk/portable-dsp/examples/standalone/requirements-mcp.txt)

To offer several exports in one MCP connection, repeat `--pair ID REPORT WAV` in the startup command. For example, use `--pair track track.json track.wav --pair master master.json master.wav`. Discovery lists the registered IDs in `pairId`, and a call such as `{"pairId":"master"}` selects the matching report and WAV. The filenames stay in the local startup configuration.

A `verification_failed` result includes a `reason`. `report_invalid` identifies a malformed report, `wav_identity_mismatch` a different file, and `wav_metadata_mismatch` a difference in sample rate, channels, sample width or frame count. `pcm_measurement_mismatch` and `source_range_comparison_mismatch` identify which measurements disagree. `wav_invalid` indicates unreadable or unsupported WAV audio, and `wav_changed` indicates a change detected during the read.

<a name="compare-a-filter-scheduled-in-score-time"></a>

### Compare the effect of a filter scheduled in Score time

Save this as `cutoffs.json`. The cutoff applies to the entire audition mix. Each change uses an absolute Source Tick, which the client converts to an excerpt-relative frame using the tempo map.

```json
{"cutoffHz":12000,"changes":[{"sourceTick":1920,"cutoffHz":100},{"sourceTick":3361,"cutoffHz":40}]}
```

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --source-ticks 0 7680 --drum-cues --sample-bits 24 --measure-with WAV_INSPECTOR --measure-window-frames 24000 --low-pass-plan cutoffs.json --measurement-svg mixed-meter-cutoffs.svg
```

The measured 6/8 entrance at Tick 1920 shares frame 102857 with the first cutoff. Tick 3361 rounds to frame 180054. The top panel labels Score time and the bottom labels the filter settings. The JSON output gives `lowPassPlan` and the measured peak and RMS comparison.

![Compare the effect of a filter scheduled in Score time](images/phrase-mixed-meter-cutoffs.svg)

<a name="save-the-filtered-audition-as-a-wav"></a>

#### Save the filtered audition as a WAV

Use the same `cutoffs.json` and give the command a new WAV path. It saves the filtered PCM at the selected bit depth, without replacing an existing file. The JSON receipt names the saved WAV and includes the resolved `lowPassPlan`. Add `--describe-output` to check the selection, WAV format and mapped frames before rendering.

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf mixed-meter-filtered.wav --source-ticks 0 7680 --drum-cues --sample-bits 24 --low-pass-plan cutoffs.json
```

The client discovers cutoff rendering and preview together. It measures the dry audition over the local MCP connection, then passes the WAV, cutoff plan and frame-range identities to the writer. The lowPassPreview field includes before and after peak and RMS. The output description checks capabilities without rendering audio. Older libraries can still save the unfiltered audition.

If another process creates the destination during rendering, the export reports a conflict and preserves that process's WAV.

The client subtracts the excerpt's start time before rounding to the nearest sample frame. An exact half-frame rounds to the even frame, so 2.5 becomes 2 and 7.5 becomes 8. If two changes round to the same frame, the diagnostic identifies both Source Ticks and that frame. A change that rounds to the exclusive end also fails before rendering.

In the reference test, a later excerpt starts at an exact frame position of 5/8. Changes at Source Ticks 1, 4 and 13 are applied at local frames 0, 2 and 8. Rounding the absolute positions first would shift the last two changes to frames 1 and 7 and produce different PCM.

The reference test also switches from 120 to 90 BPM during a 6/8 excerpt starting at Tick 1440. Changes at Ticks 1799, 1800 and 1801 map to frames 17950, 18000 and 18067 at 48 kHz. The measured levels and peak positions match the same filter run with those explicit frame numbers. Moving all three changes one frame later affects the RMS around the tempo boundary.

By default the example uses Tracks with IDs `lead`, `bass` and `drums`. It selects a preferred Clip such as `lead-1` when the Clip is enabled, empty and spans the complete requested bar. If that Clip is unavailable, the example selects the sole eligible Clip on the same Track. Multiple eligible alternatives require disambiguation. A Note already present on the selected Track within the requested bar blocks generation. If a selected Clip begins 120 ticks before the bar, the first generated Note is stored at Clip-local Tick 120.

To choose among several prepared Clips, pass `--clip-map clips.json`. Use `lead`, `bass` or `drums` as keys. Each supplied part takes four Clip IDs in bar order. Use `null` to select a Clip automatically for that bar. The explicit Clip must still be enabled, empty and cover its bar.

If the same Clip ID appears in two entries for one part, the examples report the part, Clip ID and both bar numbers before composing.

When a bar uses automatic selection, Clips explicitly assigned to later bars of the same part are reserved. If every eligible Clip is reserved, the example reports the current bar and Track ID and produces no output.

Run `python examples/sdk/compose-offline.py template.ostfp --list-clips` to print each bar's Source Tick range and eligible Clip IDs on the selected Tracks. The JavaScript example accepts the same option. `preferredClipId` is null when the default Clip is ineligible or absent. Eligibility describes the input for each bar independently. A Clip used for one bar will contain Notes and cannot be reused for a later bar. Run the listing before supplying `--clip-map` or `--output`.

```json
{"lead":["prepared-lead",null,null,null]}
```

To compose into other Tracks, pass `--lead-track`, `--bass-track` and `--drum-track` with three distinct Core IDs. The selected drum Track supplies the kit through `drumKitId`. Use `--kick-slot`, `--snare-slot` and `--hat-slot` for the three Sound Slot IDs in that kit. An unknown slot or a repeated Track ID stops composition before any score is output. Pass the same six ID options to `preview-generated-phrase.py` or `render-phrase-excerpt-mcp.py` to audition a custom mapping. Select drums with `--drum-cues` or `--part drums` to hear the assigned cues. The app reports the actual Track IDs and sends only the resulting note program to Portable DSP.

<a name="audition-four-composed-bars"></a>

## Audition the generated four bars

Use `--bars 4 --drum-cues` to pass the result to the independent four-voice renderer. The note program has 112 events for 12 lead notes, 8 bass notes and 36 drum cues. At 112 BPM and 48 kHz, the four bars start at sample frames 0, 77143, 154286 and 231429. The output contains 308571 stereo frames. Both the default and seeded compositions gave identical bytes across block sizes within each version.

```sh
python examples/sdk/preview-generated-phrase.py composed.ostf composed.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed.json composed.wav --voice-pool 4 4096
```

### Audition four bars in 6/8

Pass the fixed 6/8 template to either composer. At 480 PPQ, one bar covers 1440 Source Ticks. `--seed 4 --ending plagal` yields C–Dm–F–C with eight lead notes, eight bass notes and 32 drum hits. At 120 BPM and 48 kHz, the four bars start at frames 0, 72000, 144000 and 216000. The independent renderer produced the same six-second stereo WAV using blocks of 257 and 4096 frames. [6/8 Core template](../examples/sdk/composition-four-bars-six-eight.ostf)

![Four bars of fixed 6/8 showing default and seeded chords, two pitched notes per part in each bar, and drum hits](images/compose-offline-four-bars-six-eight.svg)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-four-bars-six-eight.ostf --seed 4 --ending plagal > composed-six-eight.ostf
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf composed-six-eight.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed-six-eight.json composed-six-eight.wav --voice-pool 4 4096
```

Use `--start-bar 2 --bars 1` to audition only the second bar. The count starts at Source Tick zero, regardless of the displayed bar numbering. The audition clock starts at sample zero for the selected bar and preserves tempo changes inside the selection. Notes that cross either boundary are rejected so their attacks and releases stay intact.

```sh
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf second-bar.json --start-bar 2 --bars 1 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY second-bar.json second-bar.wav --voice-pool 4 65536
```

The same selected-bar audition can render through the local MCP voice pool. Install the example’s MCP requirements in the Python environment that has the OSTF SDK. The command sends the audition program to Portable DSP, writes a new WAV to an existing audio directory, and prints a receipt with the selected bars and output frames.

```sh
python -m pip install -r sdk/portable-dsp/examples/standalone/requirements-mcp.txt
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY composed-six-eight.ostf audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues
```

Either audition command can open an OSTFP 2.0 project. The SDK verifies the declared Score and its digest, then the audition uses its notes, tempo and bar numbering with the sine voice pool. For example, pass `composed-six-eight.ostfp` in the same command after packaging the reviewed score. The example accepts up to 16 MiB of archive data and 16 MiB of expanded data, 256 members, and a 64 KiB Score.

For packed PCM24 audition output, add `--sample-bits 24` to the MCP command or the direct WAV renderer. The default is PCM16. The same bar selection and note events reach both renderers. The MCP result reports `audioResult.sampleBits: 24`.

Add `--describe-output` to the same MCP audition command to confirm the selected excerpt and predicted WAV format before rendering. The JSON contains `excerpt` and `outputAudio`. It reports the encoding, bit depth, format tag, sample rate and channel count. The query leaves the destination path untouched. Older adapters can use their `sampleBits` request schema, with PCM16 as the fallback when the schema has no width selection.

To measure a part without saving its audition WAV, omit the destination and add `--measure-with WAV_TOOL`, where `WAV_TOOL` is the built `portable_dsp_wav_gain` executable. The client renders the selected excerpt to a temporary WAV, measures it, and returns `durationSeconds` and `inspection.levels` with peak and RMS amplitude per channel. Pass the same `--part`, `--note-velocity` and `--sample-bits` options as for a saved render.

Add `--measure-window-frames 24000` with `--measure-with` to get half-second windows at 48 kHz. Each entry in `inspection.windows` contains the start and length in frames, peak and RMS per channel, and the frame of the peak. Frame positions start at the audition excerpt, and a silent window has a null peak position. The last window can be shorter. The client checks the inspector's advertised window limit before rendering.

Add `--measurement-svg bass-levels.svg` to save the measured windows as an SVG. The bars show peak amplitude and the lines show RMS. This example uses the bass part in the second bar of the generated 6/8 phrase at 48 kHz with 9600-frame windows (0.2 seconds).

![Peak bars and RMS lines for the second bar of the bass part](images/phrase-bass-levels.svg)

Add `--compare-score revised.ostf` to a windowed measurement to compare two versions of the same excerpt. Use the same bar and part options for both Core or OSTFP inputs. The sample rates, channel counts and total frame counts must match. JSON reports `comparison` with peak, RMS and peak-frame differences between the second and first renderings. An optional `--measurement-svg` puts both renderings on the same frame and amplitude scales. Both audition WAVs stay temporary.

Use `--compare-score revised.ostf --compare-summary-only --measure-with WAV_TOOL` to compare peak and RMS over the entire audition. The reply contains the versioned `comparisonSummary`, the two render receipts and both excerpt descriptions. The audition WAVs are temporary. For peak positions or an SVG, use windowed measurement. Both audition renders use one local MCP session. The client discovers the voice pool once and sends a separate program and output name for each audition.

Add `--include-score-clock` to the program preview or MCP audition to include `scoreClock` in the excerpt summary. It lists PPQ, ticks per bar, the sample rate, and exact excerpt-relative frame offsets at the starting Source Tick, each interior tempo change and the ending Source Tick. `frameNumerator` and `frameDenominator` are decimal strings. Between boundaries, interpolate on the same linear segment and round once to the nearest sample frame, with ties to even. A comparison includes the clock for each Score so the same audio position can be traced through either tempo map.

With `--measurement-svg`, the same flag marks the Source Tick boundaries in the SVG. In this measured bass comparison, both auditions last 90,000 frames at 48 kHz. The upper panel changes tempo at Tick 1,800 (frame 18,000) and the lower panel at Tick 2,160 (frame 36,000). The dashed markers follow each score while the panels share the same audio-frame scale. When labels are close, the marker still carries its tick and frame in the tooltip.

![Measured bass levels with each score's tempo change marked](images/phrase-tempo-comparison.svg)

When using `--include-score-clock` with windowed measurement, `peakScorePositions` pairs each channel's `sampleFrame` with `sourceTickNumerator` and `sourceTickDenominator` for the same point in the score. Silent channels have a null entry. In a comparison, `comparedPeakScorePositions` uses the second score's tempo map and the second render's measured peaks. These are positions of measured audio samples. A peak can fall between integer Source Ticks while a note is sounding.

To use the bar number written in an arrangement note, pass `--display-bar` instead of `--start-bar`. If the score says `timeline.barOrigin: 12`, `--display-bar 13 --bars 1` selects the same audio as `--start-bar 2 --bars 1`. Both audition commands accept it. Displayed selection requires an explicit bar origin in the Core.

Use `--source-ticks 1440 2880` in either audition command to select a half-open interval from the Core timeline, including on scores with meter changes. Give the tick interval on its own, without bar options. Tempo changes still determine the audio frame positions. Choose boundaries that contain each auditioned note in full.

Numbered selection also follows meter changes that fall on exact bar boundaries. At 480 PPQ, if 6/8 changes to 4/4 at Tick 1440, `--start-bar 2 --bars 1` selects Ticks 1440 through 3360, excluding the endpoint. For a meter change inside a bar, select the range with `--source-ticks`.

With `--include-score-clock`, an authored meter change inside the excerpt appears in `scoreClock.meterChanges` with its Source Tick, exact frame position and time signature. In the measurement SVG, its marker includes the new time signature. A tempo and meter change at the same Tick share one marker.

Add `--note-velocity` to either audition command to multiply the gain of each melody, bass or enabled drum cue by its saved `velocity / 127`. A note at 64 plays at about half its usual audition gain. A note without velocity uses its usual gain. Timing and pitch follow the same score positions shown above.

To hear just the bass, pass `--part bass`. To hear the melody and drum cues together, pass `--part lead --part drums`. Make an explicit part selection using only `--part`. The same bar selection and optional velocity scaling apply in both audition commands.

When a selected note is 2,400 frames or shorter at 48 kHz, the audition fits a shorter shared release to half the shortest note, rounded down, and caps the attack at the remaining frames. A 200-frame note uses 100 frames for the attack and 100 for release. Notes shorter than three frames are rejected. This envelope rule applies to the selected parts in both render paths.
