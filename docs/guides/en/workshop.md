# Hear it, then build it: an OSTF workshop

[![English](../../images/nav/lang-en.svg)](../en/workshop.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/workshop.md) [![Español](../../images/nav/lang-es.svg)](../es/workshop.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/workshop.md)

[![Install SDK](../../images/nav/install-en.svg)](start.md) [![Build with AI](../../images/nav/build-en.svg)](build.md)

A composer sends a quiet piano piece. The bassist wants to change one bar. A web app needs just the bytes for the chosen take. Open the same six-bar song at each stage, or try a single audio or voice exercise on its own.

[Song and arrangement](#song) · [Resume and fetch](#exchange) · [Audio A/B](#sound) · [Vocal handoff](#voice)

Save the WAV files and play them in your usual player. You can listen and inspect the charts before installing an SDK.

<a name="song"></a>

## Pass on a song and change just one bar

The brief is “a quiet piano piece at dawn.” Daybreak is a human-authored, repeatable example of a complete candidate an external composer could return. It has three two-bar sections, A–B–A′, in 6/8 at quarter note = 72. No model call is needed for this exercise.

![Six-bar piano roll with chord labels and two bass takes; only the fourth bar of G differs.](../../images/workshop/daybreak.svg)

Start both recordings at 7.5 s. Take A holds G. In B the bass plays G–B–D–B, then rejoins A at 10 s. Horizontal lengths are note durations. A–B–A′ at the top are song sections.

[Listen to take A](../../../examples/sdk/workshop/song/base.wav) · [Listen to take B](../../../examples/sdk/workshop/song/variation.wav) · [Chord chart (Lite)](../../../examples/sdk/workshop/daybreak.ostfl.json) · [Original Score (OSTF)](../../../examples/sdk/workshop/song/base.ostf) · [Selected take (OSTFP)](../../../examples/sdk/workshop/song/variation.ostfp)

1. **Read just the chart.** Walk the Lite `sections[].name` and `chords` in order to display Am–F | C–G | F–Am. Guitar and piano can choose different voicings. Read `notes` as well to exchange the exact melody.
2. **Arrange a single part.** `arrange.py` expands and migrates Lite with the SDK, then adds a bass line in host code. The second take changes only the notes in `bass-bar-4`, covering song ticks `[8640, 11520)`. Use this same window to review an AI candidate before the player accepts it. For a fill played only during playback, see [automatic improvisation](sessions.md#adlib).
3. **Hand over the chosen take.** `package_score` stores the selected Score. `open_project` reopens its exact bytes so another editor can use the committed notes. Follow the diagrams for [full-song generation](sessions.md#compose), [scoped AI arrangement](sessions.md#arrange) and [concurrent edits](sessions.md#coedit).

With Python SDK 0.6.0 installed, run these commands at the repository root. Give each exercise a fresh output directory. [Install the SDK](score.md#setup) · [arrange.py](../../../examples/sdk/workshop/arrange.py)

```sh
python examples/sdk/workshop/arrange.py my-daybreak
ostf-validate --auto-core my-daybreak/base.ostf
ostf-validate --auto my-daybreak/variation.ostfp
```

**A harmony-only JavaScript app.** Read either file with Node.js and print each section, its start and end ticks, and the chords sounding in it. Both takes print these three rows, even though the bass differs. [read-chart.mjs](../../../examples/sdk/workshop/read-chart.mjs)

```sh
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/base.ostf
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/variation.ostfp
```

```text
A 0 5760 Am F
B 5760 11520 C G
A′ 11520 17280 F Am
```

<a name="exchange"></a>

## Resume a remote session and fetch the selected take

![A returning participant compares the current Score and revision with the last accepted event.](../../images/implementation/en/session.svg)

**Replay after a disconnect.** A resent edit must count once. Pass the same track-assignment event twice to the supplied Distributed Session 0.7 checkpoint. The SDK keeps one accepted event and advances to revision 1. The [distributed-session design](sessions.md#session) shows how a host would also share playback position and clocks.

![A cloud DAW requests permitted ranges and checks the reassembled asset.](../../images/implementation/en/cloud.svg)

**Fetch only the requested range.** The offline resolver authorizes just the Daybreak package. It serves the second half and then the first with `read_blob_range`. Check each response against its retained request. `assemble_efficient_blob` checks full length and SHA-256 before the consumer opens the result. See the [cloud DAW diagram](sessions.md#cloud) for authentication, storage and transport in a service.

```sh
python examples/sdk/workshop/exchange.py
```

Look for `prepared revision: 1 accepted events: 1` and the SHA-256 of the restored package. [exchange.py](../../../examples/sdk/workshop/exchange.py)

### Exchange one project between JavaScript and Python

![The last half arrives first. The two verified ranges cover the original file.](../../images/workshop/exchange-ranges.svg)

The receiver asks for bytes 3558–7115 first, then bytes 0–3557. Each response is matched to its request. The complete 7,116-byte Daybreak project has the same SHA-256 in both directions. Resending an identical range is safe. A missing range, a reply for the wrong request or a changed byte prevents the receiver from returning a project.

Install the npm archive and Python wheel in the same project. Put the workshop folder beneath the npm project, activate the Python environment and run this command there. The local pipe stands in for the transport.

```sh
python exchange-pair.py
```

[Python](../../../examples/sdk/workshop/exchange-pair.py) · [JavaScript](../../../examples/sdk/workshop/exchange-peer.mjs)

Before resuming, compare the SHA-256 and byte length in the selected project identity with those in the retained ranges. Changing the score title from Daybreak to Daylight gives another valid 7,116-byte project. Even if the offset and request ID match, each receiver rejects ranges from the previous revision. Request the missing ranges for the new identity to finish the transfer.

<a name="sound"></a>

## Listen for the effect of one audio operation

Choose one row for a single-purpose plug-in. The first three exercises use controlled 12 kHz signals. The stretch uses a 48 kHz sustained tone. Each task links to its implementation diagram for real recordings, including asset bindings, edit plans and the external engine.

![Measured component amplitudes before and after retuning, and waveforms across the repaired 480–520 ms dropout.](../../images/workshop/components.svg)

On the left, teal A has energy at E4 and amber B at F4. C4 and G4 remain. On the right, the 40 ms silence in A is filled in B. Both plots are measured from the linked WAVs.

| Task | Audition | What to check |
| --- | --- | --- |
| [Retune one note of a chord](audio.md#pitch) | [Original chord](../../../examples/sdk/workshop/sound/mix.wav) · [Middle note up one semitone](../../../examples/sdk/workshop/sound/retuned.wav) | A frequency-bank search finds 262, 330 and 392 Hz. Replace only the 330 Hz component with approximately 349.6 Hz. Listen for the two outer tones. |
| [Split a mix for audition](audio.md#stems) | [Middle tone](../../../examples/sdk/workshop/sound/middle.wav) · [Remaining pair](../../../examples/sdk/workshop/sound/remainder.wav) | Solo the estimated component and its residual. Real instruments have overlapping harmonics. Use a stem estimator on recordings and audition bleed from other parts. |
| [Repair from surrounding audio](audio.md#repair) | [Dropout](../../../examples/sdk/workshop/sound/damaged.wav) · [Repaired](../../../examples/sdk/workshop/sound/repaired.wav) | Locate the run of zeros and estimate a 40-frame period from intact context on both sides. The restored samples match the original for this periodic fixture. |
| [Stretch the sustain](audio.md#warp) | [A](../../../examples/sdk/anchored-sustain/source.wav) · [B](../../../examples/sdk/anchored-sustain/extended.wav) | Extend a 440 Hz tone from 0.5 to 0.75 s. Compare the unchanged attack and release (0.25 s each) and listen for the extra sustain. |

`components.py` uses only the Python standard library. The measurements cover controlled tones. Evaluate quality on recordings with the actual engine and source material. [components.py](../../../examples/sdk/workshop/components.py)

```sh
python examples/sdk/workshop/components.py my-components
```

<a name="voice"></a>

## Pass three sung syllables to an engine and soften one consonant

The Core Score aligns さ・い・う, IPA `/s a/ /i/ /u/`, to C4, E4 and G4. The receiver follows `lyrics.alignments` by ID and adds clip offsets to locate each note. The WAV excerpts begin 2.500 s into the song and last 1.875 s.

![Amplitude envelopes for three sung notes, with only the first /s/ changing between A and B.](../../images/workshop/syllables.svg)

Listen to the hiss in the first 85 ms of each file. In B the `/s/` gain is 0.18 of A. The following vowel, pitch and breath samples are identical.

[Score with pronunciation](../../../examples/sdk/workshop/syllables.ostf) · [Voice A](../../../examples/sdk/workshop/voice/base.wav) · [Softer consonant B](../../../examples/sdk/workshop/voice/consonant.wav) · [Voice adapter example](../../../examples/sdk/workshop/voice.py)

```sh
python examples/sdk/workshop/voice.py my-voice --control consonant
```

Use a fresh directory and change `--control` to `pitch`, `brightness` (harmonic tilt), `formants` (resonances), or `breath` (phrase-tail noise) to audition one choice at a time. These settings belong to the demonstration synthesizer. To produce natural singing, map pronunciation, dynamics and expression into a singing engine and audition diction and phrasing. [Independent controls](audio.md#timbre) · [Singing synthesis](audio.md#singing) · [Vocal handoff](score.md#handoff)
