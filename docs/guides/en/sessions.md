# Build collaborative and AI music workflows

[![English](../../images/nav/lang-en.svg)](sessions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/sessions.md) [![Español](../../images/nav/lang-es.svg)](../es/sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/sessions.md)

Playing together, committing concurrent edits and adopting an AI result require different state and authority. These examples show how a host or service can implement each workflow.

[![Score & vocals](../../images/nav/score-en.svg)](score.md) [![Audio editing](../../images/nav/audio-en.svg)](audio.md)

## Choose a task

- [Resume a distributed performance at the same cue](#session)
- [Let two musicians edit one arrangement](#coedit)
- [Load one take into a cloud DAW](#cloud)
- [Improvise a fill over the current chord](#adlib)
- [Ask AI to rearrange just the chorus bass](#arrange)
- [Start a complete song from a mood](#compose)

Install the SDK 0.1.0 npm archive or wheel, then run the examples from the root of this repository checkout. Run JavaScript as a Node.js ES module. [Install the SDK](score.md#setup)

Draft examples run against the versions named in those examples.

<a name="session"></a>

## Resume a distributed performance at the same cue

A player who reconnects can recover the song, visit and playback position the group is using.

![Players A and B follow authority H and replay events in the same order.](../../images/workflows/session.svg)

*Players A and B follow authority H and replay events in the same order.*

**Implementation**　Keep a session namespace per project, the pinned Score, roster, authority and clock anchor. Use `open_project` to read the Distributed Session 0.8 companion of a 6.0 project. `verifyBaselineSessionStateHistory` checks the supported fixed 0.7 history. The host transports events, synchronizes clocks and buffers playback. On reconnect, compare the checkpoint and event sequence before resuming.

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

<a name="coedit"></a>

## Let two musicians edit one arrangement

A bassist and an arranger can audition alternatives for the same bar while keeping the accepted take intact.

![Two bass edits start from S0. Accepting the first advances the project to S1.](../../images/workflows/coedit.svg)

*Two bass edits start from S0. Accepting the first advances the project to S1.*

**Implementation**　For two closed 5.4 snapshots, author a scoped proposal with `makeEfficientProposal`. Fetch missing assets, authorize the edit and compare the current inventory. Atomically persist the change, undo state and receipt. Show a conflict for the second edit against S0. Return the existing receipt if a client retries the committed transaction.

[efficient-inventory-request.md](../../../examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## Load one take into a cloud DAW

A browser can show a song outline immediately and fetch the audio for a take when a listener asks to hear it.

![For an 8 KiB blob, fetch the last 4096 bytes and check the assembled identity.](../../images/workflows/cloud.svg)

*For an 8 KiB blob, fetch the last 4096 bytes and check the assembled identity.*

**Implementation**　The service authorizes the user and project, then exposes a pinned inventory. Use `resolveEfficientFragment` for supported selections and `makeEfficientBlobChunk` for requested ranges of an authorized immutable blob. Verify the complete length and SHA-256 after assembly. The app supplies accounts, networking, storage and the browser editor. The Node.js binding can run on the server.

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../../examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## Improvise a fill over the current chord

A live host can audition a new melodic answer on each pass through a progression and keep the one the player likes.

![A generator proposes a phrase for G in bar four.](../../images/workflows/adlib.svg)

*A generator proposes a phrase for G in bar four.*

**Implementation**　Give an external rule engine or model the chord, beat window, key, register and target track. Check returned pitches, starts and lengths against that window. Audition from a temporary buffer. If the deadline passes, play the original. Turn the notes into an edit proposal against the pinned base only when the player asks to keep the fill.

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [draft-note-candidate-adoption.md](../../../examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## Ask AI to rearrange just the chorus bass

The brief can be as simple as “make the second half bounce” while protecting the melody and lyrics.

![One bass note becomes two inside the selected window. The surrounding notes stay in place.](../../images/workflows/arrange.svg)

*One bass note becomes two inside the selected window. The surrounding notes stay in place.*

**Implementation**　Bind the track ID, tick interval, protected parts and base snapshot to the request. An external engine proposes a candidate. Compare its changes to the allowed scope and current base, audition it, then accept. The linked SDK example demonstrates the request binding with a deterministic one-note edit. The app connects its own model.

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../../examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## Start a complete song from a mood

A listener might supply only “a quiet piano piece at dawn”. An app with a whole-song composition engine can turn that brief into a first draft.

![A 6/8 piano brief at 72 BPM becomes a candidate with sections and melody.](../../images/workflows/compose.svg)

*A 6/8 piano brief at 72 BPM becomes a candidate with sections and melody.*

**Implementation**　Wrap an empty Score with `packageScore` / `package_score`, retain its identity and prepare a whole-project request. The engine may return a Score with sections, harmony and melody, or an audio asset. Offer audio-only results as recordings. Check the candidate's base and output, then let the listener accept a new project.

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## Further reading

[![API reference](../../images/nav/api-en.svg)](../../../sdk/API_REFERENCE.md) [![Download](../../images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
