# Build collaborative and AI music workflows

[![English](../../images/nav/lang-en.svg)](sessions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/sessions.md) [![Español](../../images/nav/lang-es.svg)](../es/sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/sessions.md)

[![Install SDK](../../images/nav/install-en.svg)](start.md) [![Build with AI](../../images/nav/build-en.svg)](build.md)

Playing together, committing concurrent edits and adopting an AI result require different state and authority. These examples show how a host or service can implement each workflow.

When a song already exists, collaborators need to agree where to play and which take to keep. When all you have is a mood, a composing engine can return a first version for the group. Choose the part your app will handle below.

[![Score & vocals](../../images/nav/score-en.svg)](score.md) [![Audio editing](../../images/nav/audio-en.svg)](audio.md) [![Listening lab](../../images/nav/lab-en.svg)](workshop.md#exchange)

## Choose a task

- [Resume a distributed performance at the same cue](#session)
- [Let two musicians edit one arrangement](#coedit)
- [Load one take into a cloud DAW](#cloud)
- [Improvise a fill over the current chord](#adlib)
- [Ask AI to rearrange just the chorus bass](#arrange)
- [Start a complete song from a mood](#compose)

Install the SDK 0.6.0 npm archive or wheel, then run the examples from the root of this repository checkout. Run JavaScript as a Node.js ES module. [Install the SDK](score.md#setup)

Draft examples run against the versions named in those examples.

<a name="session"></a>

## Resume a distributed performance at the same cue

A player who reconnects can recover the song, visit and playback position the group is using.

![Players A and B follow authority H and replay events in the same order.](../../images/workflows/session.svg)

*Players A and B follow authority H and replay events in the same order.*

**Implementation**　Keep a session namespace per project, the pinned Score, roster, authority and clock anchor. Use `open_project` to read the Distributed Session 0.8 companion of a 6.0 project. `verifyBaselineSessionStateHistory` checks the supported fixed 0.7 history. The host transports events, synchronizes clocks and buffers playback. On reconnect, compare the checkpoint and event sequence before resuming.

![Host supplies Score identity and authority + Returning player supplies last confirmed event → Replay later events against the same revision → Join on the next agreed beat using the host clock](../../images/implementation/en/session.svg)

[Replay a resent event locally](workshop.md#exchange)

### Try it · Python

Create an independent fixture at an unused filename, then read the member path declared by this example to find its authority.

```sh
python examples/sdk/full_companions.py session-demo.ostfp
ostf-validate --auto session-demo.ostfp
```

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_members=100,
                     max_expanded_bytes=4_000_000)
project = open_project(Path("session-demo.ostfp").read_bytes(), limits)
state = json.loads(project.read_member("distributedSession.json").copy_bytes())
print(state["sessionId"], state["sessionStatus"], state["authorityParticipantId"])
```

`ensemble prepared lead`

[full_companions.py](../../../examples/sdk/full_companions.py) · [baseline-session-checkpoint.json](../../../sdk/fixtures/baseline-session-checkpoint.json)

<a name="session-save-recovery"></a>

### Recover a save after losing its response

The fixed Distributed Session 0.7 checkpoint example uses SQLite. After reconnecting, read the saved history and retry the same event ID with the same JSON content. Changing only JSON whitespace still counts as the same event. Changing the assignment under the same ID causes `SDK.IDEMPOTENCY_CONFLICT` and leaves the saved bytes and revision intact. If two writers submit different checkpoints against the same revision, SQLite saves one and the losing writer reloads the recorded state before preparing another edit.

[Installed SDK checkpoint example](../../../tools/check_installed_session_checkpoint.mjs)

<a name="coedit"></a>

## Let two musicians edit one arrangement

A bassist and an arranger can audition alternatives for the same bar while keeping the accepted take intact.

![Two bass edits start from S0. Accepting the first advances the project to S1.](../../images/workflows/coedit.svg)

*Two bass edits start from S0. Accepting the first advances the project to S1.*

**Implementation**　For two closed 5.4 snapshots, author a scoped proposal with `makeEfficientProposal`. Fetch missing assets, authorize the edit and compare the current inventory. Atomically persist the change, undo state and receipt. Show a conflict for the second edit against S0. Return the existing receipt if a client retries the committed transaction.

![Both musicians propose edits against S0 → Host checks scope and current revision → On match, commit and store undo and receipt / On conflict, compare again against the new take](../../images/implementation/en/coedit.svg)

[Listen to the base and alternate takes](workshop.md#song)

[efficient-inventory-request.md](../../read/en/examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../read/en/sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## Load one take into a cloud DAW

A browser can show a song outline immediately and fetch the audio for a take when a listener asks to hear it.

![For an 8 KiB blob, fetch the last 4096 bytes and check the assembled identity.](../../images/workflows/cloud.svg)

*For an 8 KiB blob, fetch the last 4096 bytes and check the assembled identity.*

**Implementation**　The service authorizes the user and project, then exposes a pinned inventory. Use `resolveEfficientFragment` for supported selections and `makeEfficientBlobChunk` for requested ranges of an authorized immutable blob. Verify the complete length and SHA-256 after assembly. The app supplies accounts, networking, storage and the browser editor. The Node.js binding can run on the server.

![Select a take in the browser → Server checks access and asset identity → Fetch only the missing byte ranges → Verify total length and SHA-256 before playback](../../images/implementation/en/cloud.svg)

[Retrieve the selected package in two parts](workshop.md#exchange)

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../read/en/examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## Improvise a fill over the current chord

A live host can audition a new melodic answer on each pass through a progression and keep the one the player likes.

![A generator proposes a phrase for G in bar four.](../../images/workflows/adlib.svg)

*A generator proposes a phrase for G in bar four.*

**Implementation**　Give an external rule engine or model the chord, beat window, key, register and target track. Check returned pitches, starts and lengths against that window. Audition from a temporary buffer. If the deadline passes, play the original. Turn the notes into an edit proposal against the pinned base only when the player asks to keep the fill.

![SDK reads G and the available beats in bar four → Generator proposes five notes inside the window → On time, play from the preview buffer / On timeout, play the original accompaniment](../../images/implementation/en/adlib.svg)

[Hear a bass fill in context](workshop.md#song)

### Try a fill in the fourth bar

This small generator reads Lite with the SDK. It offers G–B–D–B–G only when the fourth bar is four beats of G. Each preview event carries the tick from song start, duration and MIDI pitch. The chart stays available for the original accompaniment.

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

source = Path("examples/sdk/four-bars.ostfl").read_bytes()
score = expand_lite_bytes(source, 65536, 128).core
beat = score["ppq"]
bar_start = 12 * beat  # fourth bar of the example in 4/4
chord = next((c for c in score["harmony"]["chords"] if c["start"] == bar_start), None)
preview = []
if chord and chord["label"] == "G" and chord["duration"] == 4 * beat:
    offset = bar_start
    for pitch, duration in [(67, beat), (71, beat), (74, beat // 2),
                            (71, beat // 2), (67, beat)]:
        preview.append((offset, duration, pitch))
        offset += duration
print(preview)
```

```text
[(11520, 960, 67), (12480, 960, 71), (13440, 480, 74), (13920, 480, 71), (14400, 960, 67)]
```

The final note ends at tick 15360, exactly at the bar boundary. Change the last chord from G to F in a copy of the input and the G-only example returns an empty preview.

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [draft-note-candidate-adoption.md](../../read/en/examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## Ask AI to rearrange just the chorus bass

The brief can be as simple as “make the second half bounce” while protecting the melody and lyrics.

![One bass note becomes two inside the selected window. The surrounding notes stay in place.](../../images/workflows/arrange.svg)

*One bass note becomes two inside the selected window. The surrounding notes stay in place.*

**Implementation**　Bind the track ID, tick interval, protected parts and base snapshot to the request. An external engine proposes a candidate. Compare its changes to the allowed scope and current base, audition it, then accept. The linked SDK example demonstrates the request binding with a deterministic one-note edit. The app connects its own model.

![Pinned chorus bass and written instruction + Protected vocals, other tracks and notes outside the window → Compare the AI candidate with the base Score → Audition in-scope changes and commit the chosen take](../../images/implementation/en/arrange.svg)

[Compare both takes of the fourth bar](workshop.md#song)

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../read/en/examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## Start a complete song from a mood

A listener might supply only “a quiet piano piece at dawn”. An app with a whole-song composition engine can turn that brief into a first draft.

![A 6/8 piano brief at 72 BPM becomes a candidate with sections and melody.](../../images/workflows/compose.svg)

*A 6/8 piano brief at 72 BPM becomes a candidate with sections and melody.*

**Implementation**　Wrap an empty Score with `packageScore` / `package_score`, retain its identity and prepare a whole-project request. The engine may return a Score with sections, harmony and melody, or an audio asset. Offer audio-only results as recordings. Check the candidate's base and output, then let the listener accept a new project.

![One mood description and a blank Score → Host requests a song from an external composer → Score output allows edits to form, chords and melody / Audition and adopt audio output as an asset](../../images/implementation/en/compose.svg)

[Open the full candidate for the dawn brief](workshop.md#song)

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## Further reading

[![API reference](../../images/nav/api-en.svg)](../../read/en/sdk/API_REFERENCE.md) [![Download](../../images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/en/spec/6.0/SPECIFICATION.md) · [SDK coverage in this checkout](../../../sdk/SCOPE.json)
