# Inspect draft track freeze declarations

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/track-freeze/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/track-freeze/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/track-freeze/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/track-freeze/README.md)



When a DAW opens a project, it can show the channels that were saved as frozen and explain a stale Score or missing render declaration. This example uses a draft Production JSON and reads the active Score digest from the published-format mixer example.

```mermaid
flowchart LR
    Score["Active Score bytes"] --> Digest["SHA-256"]
    Production["Production JSON with trackFreezes"] --> Check["Inspect draft freeze declarations"]
    Digest --> Check
    Check --> State["Channel, render ID, end tick and issues"]
```

Build with `npm --prefix sdk/typescript run build` and run `node examples/sdk/track-freeze/inspect.mjs`. With the Python SDK installed or `sdk/python/src` on `PYTHONPATH`, run the following from the repository root.

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import inspect_draft_track_freezes

with ZipFile("examples/sdk/mixer-sends/two-sends.ostfp") as package:
    active_digest = sha256(package.read("score.ostf")).hexdigest()
production = Path("examples/sdk/track-freeze/production.draft.json").read_bytes()
inspection = inspect_draft_track_freezes(production, 65_536, active_digest)
print([(record.channel_id, record.end_tick, record.issues) for record in inspection.records])
# [('lead', 3840, ())]
```

The fixture illustrates a freeze declaration. Its asset metadata is borrowed from an existing recording for inspection. A host still needs to resolve the render through the Manifest and verify the audio and its duration before playback.

| Issue | Meaning |
|---|---|
| `stale-score` | The freeze digest or the Production Score binding differs from the supplied Score SHA-256. |
| `missing-channel` or `ambiguous-channel` | The owner does not resolve to exactly one Production channel. |
| `ineligible-channel` | The owner is outside the supported track kinds or lacks a positive declared channel count. |
| `missing-render-asset` or `ambiguous-render-asset` | The render ID does not resolve to exactly one Production asset declaration. |
| `invalid-render-declaration` | The declaration lacks the `audioSource` purpose, a valid digest, or positive channel, sample-rate or frame-count values. |
| `channel-count-mismatch` | The declared channel count differs between the mixer channel and render asset. |

Run `python examples/sdk/track-freeze/check.py` with the TypeScript build and Python SDK available to check the shared cases. [Draft specification](../../../spec/6.0/TRACK_FREEZE_DRAFT.md)

## Check an embedded render

```mermaid
flowchart LR
    Project["Draft OSTFP"] --> Binding["Manifest productionAsset binding"]
    Binding --> Wav["Embedded WAVE frame count"]
    Project --> Tempo["Saved tempo and exclusive endTick"]
    Tempo --> Frames["Exact duration × native rate, rounded up"]
    Wav --> Compare["Compare actual and expected frames"]
    Frames --> Compare
```

Call `inspectDraftOstfpTrackFreezes(archive, limits)` (JavaScript) or `inspect_draft_ostfp_track_freezes(archive, limits)` (Python) with the ZIP itself. The result carries `productionPath` / `production_path`, the original ZIP, and both declaration and render issues for each freeze. Run `python examples/sdk/track-freeze/check-bound.py` to build draft ZIP fixtures with the real embedded WAV and compare both SDKs. In the declared test interval at 128 BPM, 3,840 ticks at 960 PPQ correspond to 22,500 frames at 12 kHz. At 128.001 BPM the fractional result also rounds up to 22,500.

| Render issue | Meaning |
|---|---|
| `unbound-render` | The inspected Production render ID has no explicit Manifest binding. |
| `unsupported-pcm` | The bytes do not match the supported integer PCM WAVE subset. |
| `pcm-declaration-mismatch` | The actual channel count, sample rate or frame count disagrees with Production. |
| `timing-unavailable` | The saved timing cannot describe the interval under this check's bounds. |
| `render-length-mismatch` | The actual frame count differs from the rounded-up duration at the render rate. |

The draft API reports render checks only after the corresponding declaration passes. A malformed ZIP or mismatched member hash fails at package inspection. The ordinary package reader continues to use the published shape.

## Stage a render for conditional save

```mermaid
flowchart LR
    Current["Current OSTFP bytes"] --> Verify["Check render input SHA-256, channel and duration"]
    Render["Host-rendered pre-mixer WAVE"] --> Verify
    Source["Bound original asset, frame window, fades and supported PCM metadata"] --> Verify
    Verify --> Candidate["One draft ZIP with WAV, Manifest binding and freeze record"]
    Candidate --> Host["Host saves conditionally against the original ZIP"]
```

In JavaScript, call `stageDraftTrackFreeze(source, limits, { channelId, renderAssetId, endTick, inputProjectSha256 }, render)`. In Python:

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import OstfpLimits, stage_draft_track_freeze

path = Path("examples/sdk/mixer-sends/two-sends.ostfp")
source = path.read_bytes()
with ZipFile(path) as package:
    test_render = package.read("assets/phrase.wav")
staged = stage_draft_track_freeze(
    source, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze", end_tick=3840,
    input_project_sha256=sha256(source).hexdigest(),
)
print(staged.freeze.expected_frame_count)  # 22500
```

The sample uses an existing fixture WAV to demonstrate staging. Supply your host's pre-mixer render in a production workflow. Use IDs containing ASCII letters, digits, underscores or hyphens. The initial staging path accepts linear projects without saved performance plans, take groups, sidechain routes or Audio Model. The endpoint must cover the selected channel's clips and audio regions. The host checks actual rendering and live dependencies and performs the conditional Save and Undo registration.

Both staging operations reject an original audio region whose `sourceStartFrame` plus `sourceFrameCount` exceeds the asset's declared `frameCount`, or whose fades exceed the region length. For example, a 22,500-frame source can supply 22,500 frames starting at frame 0. Moving the source start to frame 1 requires reducing the length to at most 22,499 frames. A changed range that exceeds the source is rejected before a candidate ZIP is returned.

For an original source recognized as supported integer PCM WAVE, both operations also compare the saved frame count, sample rate and channel count against the bound bytes. Declaring 22,501 frames for a WAV that actually contains 22,500 is rejected even when the region fits the declaration. The host confirms decodability for original assets outside this subset.

### Portable DSP dependencies

```mermaid
flowchart LR
    Controls["Saved flags and step automation"] --> Slot["Device active during the checked interval"]
    Slot --> Graph["Mapped graph and channel slot"]
    Graph --> Input["Resolve required graph resources"]
    Input --> Change["Stage the freeze or unfreeze in Production"]
    Change --> Pin["Update the DSP document's Production SHA-256"]
    Pin --> Manifest["Update both document digests in Manifest"]
```

The SDK checks a device if it is enabled with bypass off at any tick in the interval. It evaluates the saved flags and boolean `deviceControl` step automation together. A point at tick zero takes precedence over a saved flag. Points at the same tick take effect together. For an active Portable DSP device on the target channel, an unresolved graph, invalid slot mapping or missing graph resource blocks staging. A required coefficient file must have a matching resource declaration and Manifest binding. An active native device's saved state also needs its binding when a state asset was declared.

Freeze checks `[0, endTick)`. Unfreeze checks the full live timeline, or all authored control points when no positive duration is stored. In the test fixture, a device with a missing coefficient becomes enabled at tick 3840. A freeze ending at 3840 can be staged. Unfreeze requires the coefficient because the live timeline continues beyond that point.

When Production changes, the SDK updates the existing Portable DSP Production pin and the two document digests in the Manifest. The graph definition and coefficient bytes are preserved. The host performs the actual rendering and verifies device execution.

Run `python examples/sdk/track-freeze/check-stage.py` to compare the exact archives staged by JavaScript and Python. Its test-only MIDI render is synthetic PCM.

## Replace a saved freeze render

```mermaid
flowchart LR
    Current["Current frozen OSTFP and its SHA-256"] --> Stage["Stage a replacement for one channel"]
    Render["New pre-fader WAVE"] --> Stage
    Stage --> Next["Candidate selects the new WAVE"]
    Stage --> Keep["Retain the old WAVE, source and other freezes"]
    Next --> Save["Host compares current ZIP and saves once"]
```

Use `stageDraftTrackRerender(source, limits, request, render)` or `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)` when the channel already has a freeze. Render the original source and device chain from the current project snapshot, using the same pre-fader tap as for a first freeze. Pass that frozen ZIP's SHA-256 and a new render asset ID.

```python
from ostf_sdk import stage_draft_track_rerender

current = staged.output.copy_bytes()
replacement = stage_draft_track_rerender(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze-2", end_tick=3840,
    input_project_sha256=sha256(current).hexdigest(),
)
print(replacement.freeze.declaration.render_asset_id)  # source-freeze-2
```

This standalone example reuses the fixture PCM from the freeze example. A host supplies a newly rendered WAVE. The candidate replaces one freeze record in its original array position and adds a new WAVE binding. It retains the old WAVE and its binding, current mixer settings and other freezes. An undecodable prior WAVE can be replaced if the ZIP and its member hashes are valid and the original live inputs resolve. Use the candidate as one conditional Save and one Undo step.

## Stage an unfreeze

```mermaid
flowchart LR
    Saved["Frozen OSTFP with current mixer settings"] --> Review["Check current ZIP digest and saved live inputs"]
    Review --> Candidate["Remove only the selected freeze record"]
    Candidate --> Host["Apply through the host's conditional Save"]
    Candidate --> Retained["Keep render WAV, bindings and other freezes"]
```

Pass the current saved archive to `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)`. To extend the Python staging example above:

```python
from ostf_sdk import stage_draft_track_unfreeze

frozen = staged.output.copy_bytes()
restored = stage_draft_track_unfreeze(
    frozen, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    channel_id="source", expected_project_sha256=sha256(frozen).hexdigest(),
)
print(restored.removed.channel_id)  # source
```

The check uses the digest of the current reviewed ZIP, so mixer edits made after freezing can be kept. The output drops the entire optional `trackFreezes` field when the last record is removed. The render still has its Manifest binding. For an already-live channel the function returns the input unchanged with no removed record. Before applying the candidate, the host confirms that the source and device chain can be activated in its environment.

`check-stage.py` also checks that removing one record leaves the other intact, that missing original audio blocks unfreeze, and that an undecodable saved render can still be retained through unfreeze.

## Unfreeze all tracks in one save

```mermaid
flowchart LR
    Input["Current frozen OSTFP"] --> Check["Check the original inputs of every frozen track"]
    Check --> Candidate["One candidate ZIP with all freeze records removed"]
    Check --> Failure["A required input is missing: keep the current ZIP"]
    Candidate --> Save["Host's conditional Save and one Undo step"]
```

Use `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` or the equivalent Python API to reactivate every saved frozen track together. The candidate preserves the old render WAVs and the current mixer settings. It removes the `trackFreezes` field when it clears the records. If the project has no records, the candidate is the exact original ZIP and the list of removed records is empty.

```python
from ostf_sdk import stage_draft_track_unfreeze_all

current = staged.output.copy_bytes()
all_live = stage_draft_track_unfreeze_all(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    expected_project_sha256=sha256(current).hexdigest(),
)
print([row.channel_id for row in all_live.removed])  # ['source'] in the fixture
```

The test in `check-stage.py` freezes MIDI and audio in the same project. It verifies that both SDKs return the same ZIP and preserve the old WAVs and later mixer edits. If one track's original input is unavailable, there is no all-track candidate. The host verifies live playback availability and saves the successful candidate as one transaction.

## Save and Undo in a reference host

```mermaid
flowchart LR
    Edit["Confirm freeze or unfreeze"] --> Stage["Stage complete OSTFP"]
    Stage --> Save["Compare SQLite checkpoint revision and save"]
    Save --> Reopen["Reopen through another connection"]
    Reopen --> Select["Read either the original or the frozen pre-fader input"]
    Save --> Undo["Undo restores the preceding ZIP"]
```

With the TypeScript build and Python SDK available, run `python examples/sdk/track-freeze/check-host.py`. The Node.js and Python reference hosts each open a temporary SQLite project and apply the draft operations through `ExternalOstfSession`. After each Save a separate connection reads the stored OSTFP and its receipt. The test changes the gain while frozen, then makes a second writer win a competing Save. The failed unfreeze creates no receipt and preserves that writer's stored project. After explicit reload, unfreeze retains the winning gain. One Undo restores the exact frozen ZIP.

The reference audio path covers the single region in `two-sends.ostfp`. The test render has a different PCM sample at the same frame. The reader selects one input before the mixer and reports that sample, the selected asset and the saved gain for each phase. The hosts compare these observations and the saved ZIP digests. This exercise runs against a stored audio fixture. Native DAW playback and real plug-in rendering remain separate integration work.

### Save all-track unfreeze and undo it

```mermaid
flowchart LR
    Both["MIDI and audio both frozen"] --> Stage["Stage all-track unfreeze as one revision"]
    Stage --> Conflict["Competing fader Save keeps both frozen"]
    Conflict --> Retry["Reload and apply to the current ZIP"]
    Retry --> Save["One Save: both tracks live"]
    Save --> Undo["One Undo: both tracks frozen again"]
    Undo --> Redo["One Redo: both tracks live again"]
```

The reference hosts add a fixture WAV for the MIDI channel while the audio channel is already frozen. They publish both removals in one project revision. Before Save, the separate SQLite reader still sees the previously saved pair of freezes. A competing fader Save wins and the failed all-track Save has no receipt. After reload, the SDK rejects the previous ZIP digest and accepts the digest of the winning project.

One successful Save advances storage by one revision. The published reader reopens the resulting OSTFP with both tracks live and resolves both retained WAVs. Undo restores the exact winning ZIP with both freeze records. Redo restores the exact all-live ZIP. JavaScript and Python compare all 16 saved checkpoints, including the four new all-track checkpoints.

### Save a replacement and undo it

```mermaid
flowchart LR
    Old["Saved freeze with its original WAV"] --> Stage["Stage a replacement using the current ZIP digest"]
    Stage --> Conflict["Competing fader Save wins"]
    Conflict --> Reload["Reload winner; refuse the old render digest"]
    Reload --> Save["Stage from the current ZIP and save once"]
    Save --> Reopen["Reopen and select the new WAV"]
    Reopen --> Undo["Undo restores the original WAV selection"]
    Undo --> Redo["Redo restores the replacement ZIP"]
```

The reference run first stages the replacement while a second connection saves a fader change. The replacement Save loses the comparison and produces no receipt. After reloading, a proposal carrying the previous ZIP digest is also rejected. The next proposal uses the reloaded ZIP digest and publishes one revision. A separate connection still reads the winning project until the host saves the replacement conditionally.

Reopening the saved project selects the new WAV before the fader, with the winning fader setting retained and both WAVs still bound. The fixture marks the same frame with opposite sample values so the test can distinguish the two inputs. Undo and Redo restore exactly the preceding and resulting ZIPs, respectively.

### Edit a frozen track

```mermaid
flowchart LR
    Frozen["Saved freeze"] --> Gain["Change the fader"]
    Gain --> Keep["Save with the same freeze WAV"]
    Frozen --> Device["Change pre-fader device automation"]
    Device --> Refuse["Refuse a device-only edit"]
    Device --> Confirm["Confirmed unfreeze and device edit"]
    Confirm --> Stage["Stage both changes in one OSTFP"]
    Stage --> Save["Publish one revision and save"]
    Stage --> Fail["Edit fails: keep the original freeze"]
    Save --> Undo["One Undo restores the frozen ZIP"]
```

The reference host grants separate operations for changing gain, editing the source device's enabled lane and unfreezing with the device edit. Its device-only handler rejects a change on the frozen source. The combined handler stages unfreeze, applies the device edit and returns one complete candidate to `ExternalOstfSession.apply`. If the lane edit fails, the staged unfreeze stays local to the handler. Both rejection cases preserve the current revision, persisted ZIP and notification state.

The test then changes the lane successfully in the combined operation and verifies that the new revision precedes the conditional Save. The live path now applies a fixture polarity effect to the sample, with the saved fader value retained. Undo once restores the exact frozen ZIP, and Redo restores the edited live ZIP. Both device-edit rejection cases run in JavaScript and Python. The host handlers in this example enforce the edit policy for the operations they own.

## Follow a MIDI freeze through two sends

```mermaid
flowchart LR
    Notes["Core notes"] --> Instrument["Test instrument"]
    Instrument --> Insert["Test insert"]
    Insert --> Pick{"One pre-fader input"}
    WAV["Bound freeze WAV"] --> Pick
    Pick --> Pre["Pre-fader send"]
    Pick --> Fader["Track fader"]
    Fader --> Post["Post-fader send"]
    Pre --> Bus["Parallel bus"]
    Post --> Bus
    Bus --> Master["Master"]
    Fader --> Master
```

Run `python examples/sdk/track-freeze/check-signal.py` with the same TypeScript build and Python SDK. A reference host turns the saved notes into PCM with a deterministic oscillator and a one-sample echo insert. It freezes the selected MIDI track, decodes the bound WAV and compares all 360,000 pre-fader samples. The frozen path runs neither fixture processor. Unfreeze restores both processors in their saved order and preserves the lowered fader.

At frame 1, the example measures the selected track's contribution in PCM sample units. Both sends have fixed gain. The bus and master are at unity.

| Stage | Pre-fader send | Post-fader send | Master contribution |
|---|---:|---:|---:|
| Live | 1920 | 1920 | 7680 |
| Frozen | 1920 | 1920 | 7680 |
| Frozen, fader halved | 1920 | 960 | 4800 |
| Unfrozen, fader still halved | 1920 | 960 | 4800 |

The example also checks that the JavaScript SDK reports the same saved send taps, including the disabled audio send, while output edges have no tap. The signal model is a Python reference host. The separate SQLite example above covers revision-checked Save and Undo.

## Check a DAW capture

Use `check-daw-capture.py` to verify files exported from a DAW or its automation adapter. Choose a deterministic MIDI track with one active instrument and one insert, or an audio track with one native region and no devices. Route the track directly to a unity master and through two active sends to a unity bus feeding the same master. Each send uses half gain (about −6.0206 dB). Put one send before the fader and the other after. Use centered pan and isolate the selected track's contribution.

```mermaid
flowchart LR
    Live["live: save original"] --> Freeze["frozen: freeze, save, reopen"]
    Freeze --> Mix["mixed: halve fader and save"]
    Mix --> Stale["stale: reject unfreeze based on frozen ZIP"]
    Stale --> Unfreeze["unfrozen: reload, unfreeze and save"]
    Unfreeze --> Undo["undo: undo unfreeze and save"]
```

Capture `<stage>.ostfp` and four WAV files for each of the six stages in the diagram. Use the names `<stage>-pre-fader.wav`, `<stage>-pre-send.wav`, `<stage>-post-send.wav`, and `<stage>-master.wav`. Capture the mixer input after the source chain or freeze selection, each send after its send gain, and the resulting contribution at the master. Use the same frame-zero origin and interval for each file. Disable dither, normalization, additional processing on the tested routes and unrelated audio. Choose a live peak between 128 and 16,000 PCM units to keep the measured signals away from silence and clipping.

| Track | Source Score interval | Capture size at 12 kHz, mono PCM16 |
|---|---|---:|
| MIDI (default) | `[0, 61440)` | 360,000 frames |
| Audio (`--track-kind audio`) | `[0, 3840)` at fixed 128 BPM and 960 PPQ | 22,500 frames |

For MIDI, set the tempo and PPQ to match the capture duration, for example 128 BPM at 960 PPQ. For audio, use an unmuted region at unity gain with whole-frame boundaries and a bound mono PCM16 source at 12 kHz. The checker resolves `sourceAssetId` through the Manifest, reads `sourceFrameCount` samples from `sourceStartFrame` and places them at `startTick`. The frames before and after the region are silent. It checks this reconstructed signal against the captured mixer input and the bound freeze WAV. For example, a region at tick 640 with a duration of 2560 ticks occupies frames `[3750, 18750)` even when it reads from frame 1500 of the original WAV.

```mermaid
flowchart LR
    Region["Audio region · sourceAssetId"] --> Binding["Manifest binding"]
    Binding --> Slice["Original WAV · frames 1500–16499"]
    Slice --> Timeline["Pre-fader frames 3750–18749"]
    Silence["Silence before and after region"] --> Reference["22,500-frame reference"]
    Timeline --> Reference
    Reference --> Compare["Compare captured PCM"]
    FreezeWav["Bound freeze WAV"] --> Compare
    Captures["Live, frozen and unfrozen captures"] --> Compare
```

At the stale step, attempt to commit unfreeze using the revision from `frozen.ostfp` after the fader change has already been saved. Capture the unchanged persisted project. Then reload and unfreeze using the current revision. Undo once. The `stale` and `undo` archives must match the preceding `mixed` archive byte for byte. This evidence profile checks exact restoration of the captured archive.

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel melody --host-build "DAW and adapter build" --evidence verification.json
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --host-build "DAW and adapter build" --evidence audio-verification.json
```

The checker verifies the freeze revision, bound WAV, Score and original members, expected mixer edit, and both send signals and the master across all frames. Independently rounded signals may differ by up to two PCM16 units. It writes SHA-256 identities of the checked files only after every check passes. The adapter is responsible for recording these files from real host operations. The checker tests file consistency and cannot establish capture provenance from the files alone. Its automated tests use synthetic files.

To replay the verification, supply the saved report and the same channel and profile options. The checker repeats the audio and project checks and compares each checked file with its recorded SHA-256. It also checks the recorded adapter request when present.

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --verify-evidence audio-verification.json
```

To associate the captures with a DAW build, pass `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` when writing the report and again on replay. The checker records and compares the SHA-256 of both supplied files. Use `--source-commit COMMIT` with a full Git SHA to record the source revision and require that revision and the same checker on replay. The operator supplies the relationship between the DAW, transaction log and captures.

### Capture device edits while frozen

Add `--device-edit DEVICE_ID` to extend either track profile. Configure the selected device as the last insert, a polarity inversion effect with no latency. Start with the device disabled and bypass off. Give it one boolean `deviceControl.enabled` step point set to `false` at tick zero. In this profile the MIDI chain starts with its active instrument and the audio chain contains just the polarity insert.

```mermaid
flowchart LR
    Base["undo · saved frozen ZIP"] --> Denied["Device-only edit rejected"]
    Denied --> Failed["Unfreeze + invalid edit rejected"]
    Failed --> Edit["Unfreeze + enable insert saved"]
    Edit --> Undo["One Undo restores frozen ZIP"]
    Undo --> Redo["One Redo restores edited ZIP"]
```

Continue after the base procedure's `undo` checkpoint. Capture an OSTFP and the same four WAVs for each additional stage. The extended procedure checks 11 OSTFPs and 44 WAVs in total.

| Additional stage | What to capture |
|---|---|
| `edit-denied` | Attempt to enable the insert without unfreezing. Capture the unchanged frozen project. |
| `compound-failed` | Confirm a combined operation with an invalid lane edit, such as a string in place of the boolean. Capture the unchanged frozen project. |
| `compound-edit` | Unfreeze and set the existing enabled point to `true` in one operation. Save and capture the live project and its inverted signal. |
| `compound-undo` | Undo once and save. Capture the restored frozen ZIP and its original signal. |
| `compound-redo` | Redo once and save. Capture the restored live ZIP and its inverted signal. |

Write `device-edits.json` with a `stages` array starting at `undo`, followed by the five rows above in order. Each row records `stage`, `outcome`, `projectRevision`, `storageRevision` and `projectSha256` for the saved ZIP. Use outcome `baseline` for `undo`, `rejected` for the next two rows and `saved` for the final three. The revision counters may start at any nonnegative integer. Each stays unchanged for a rejection and advances once for each successful operation and Save. The adapter records these revisions and outcomes from the host's actual operations.

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel source --track-kind audio --device-edit polarity --host-build "DAW and adapter build" --evidence edit-verification.json
```

The checker confirms that the compound edit changes only the existing enabled point and removes the freeze record, while retaining the fader level and render asset. It compares both sends and the master with the expected polarity for every frame. The extended procedure writes evidence version 2 and includes the SHA-256 of the revision trace. The original six-stage procedure continues to produce evidence version 1.

### Run a DAW capture adapter

The checker can start a DAW adapter and verify its exports in the same run. Choose an empty capture directory or a new directory beneath an existing parent. Use a separate trial project in the DAW.

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-audio --track-kind audio --channel source --device-edit polarity --host-adapter adapter.py --host-build "DAW and adapter build" --evidence audio-verification.json
```

```mermaid
flowchart LR
    Checker["Checker writes case.json"] --> Adapter["Adapter runs the DAW's operations"]
    Adapter --> Export["OSTFP checkpoints, WAVs and optional trace"]
    Export --> Verify["Checker verifies the captures"]
    Verify --> Evidence["Evidence with file hashes"]
```

The checker invokes the executable, or uses the current Python interpreter for a `.py` adapter. Each `--adapter-arg` is passed as a separate argument, followed by the absolute path to the generated `case.json` and then the absolute output directory. The adapter writes the files directly to that directory and exits successfully after all exports are ready. For failures use a nonzero exit status. The default timeout is 900 seconds and can be set with `--adapter-timeout`.

| Case field | What the adapter receives |
|---|---|
| `mode`, `captureVersion` | `track-freeze`, plus the base, device-edit, rerender or all-track capture version |
| `trackKind`, `channelId`, optional `deviceId` | Which fixture to prepare and which Production channel and insert to exercise |
| `sourceInterval`, `pcm` | Score tick interval, clock and PCM capture settings |
| `stages`, `stems` | Ordered checkpoint names and the four output names per checkpoint |
| `deviceEditTrace` | Filename for the extended revision trace |
| `rerenderTrace`, `rerenderWinnerGain` | Revision trace filename and winning linear fader gain for the rerender profile |
| `allTrackUnfreeze` | MIDI channel, independent MIDI capture interval and stem, trace filename and winning audio fader gain |

An adapter implements the documented operations in the actual DAW and exports each observed checkpoint and signal. The checker retains the exports and records the adapter and request hashes in verified evidence. An adapter failure or a failed capture check produces no evidence report. The offline mode continues to accept already captured directories.

### Capture a replacement freeze render

Use `--rerender` with the base MIDI or audio profile. Run the device-edit profile separately. Continue from `undo`, where the original frozen WAV is selected and the fader is at half gain. Prepare a new render from that ZIP. Before trying to save it, use a separate writer to lower the fader to quarter gain and save.

```mermaid
flowchart LR
    Base["Original frozen ZIP · half gain"] --> Winner["Competing Save · quarter gain"]
    Winner --> Refuse["Old Save and old input digest rejected"]
    Refuse --> Replace["Save replacement based on winning ZIP"]
    Replace --> Undo["Undo restores winning ZIP"]
    Undo --> Redo["Redo restores replacement ZIP"]
```

Keep the source deterministic throughout. Both renders can contain identical PCM because the fader is downstream. The checker compares all four recorded signals and uses the reported selected asset ID to distinguish the two bound WAVs.

| Additional stage | What to capture |
|---|---|
| `rerender-winner` | The separately saved quarter-gain project, with the original freeze. |
| `rerender-save-conflict` | The winning project after the first replacement Save is refused. |
| `rerender-stale` | The same project after reload and rejection of the old input digest. |
| `rerender-saved` | The replacement based on the winning ZIP, with a new render ID and both WAVs retained. |
| `rerender-undo` | The winning ZIP after one Undo and Save. |
| `rerender-redo` | The replacement ZIP after one Redo and Save. |

Write one OSTFP and the four standard WAVs per stage. Write `rerender.json` with a `stages` array containing `undo` and the six rows above in order. Use the same revision and project SHA-256 fields as in the device-edit trace and add `selectedRenderAssetId` to each row. Use outcome `baseline` for `undo`, `rejected` for the two rejected stages, and `saved` for the other rows. Report the revision counters of the persisted checkpoints. The competing Save and each successful Save advance both counters once. Rejections leave those counters unchanged. Include `inputProjectSha256` for the two rejections and for `rerender-saved`. The former two use the ZIP digest from `undo`, and the latter uses the digest from `rerender-winner`.

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-rerender --track-kind audio --channel source --rerender --host-adapter adapter.py --host-build "DAW and adapter build" --evidence rerender-verification.json
```

This profile produces evidence version 3 after verifying 12 OSTFP checkpoints, 48 WAVs and the rerender trace. The existing profiles continue to produce versions 1 and 2.

### Capture all-track unfreeze

Use `--all-track-unfreeze MIDI_CHANNEL_ID` with `--track-kind audio`. Start with the base audio procedure in a project that also has a deterministic mono MIDI track. Continue from its final `undo` checkpoint, where the audio channel is frozen and the MIDI channel is live.

```mermaid
flowchart LR
    Audio["Audio freeze saved"] --> Both["Add the MIDI freeze"]
    Both --> Conflict["Competing mixer Save keeps both freezes"]
    Conflict --> Live["Reload and save both tracks live"]
    Live --> Undo["Undo restores both freezes"]
    Undo --> Redo["Redo restores the all-live ZIP"]
```

| Additional stage | What to capture |
|---|---|
| `batch-frozen` | Freeze the MIDI track from `undo.ostfp` and save both freezes. Keep the audio fader at half gain. |
| `batch-winner` | Stage all-track unfreeze, then let a separate writer save the audio fader at quarter gain with both freezes still present. |
| `batch-conflict` | Capture the winning ZIP after the staged all-track Save is refused. |
| `batch-stale` | Reload, submit the old ZIP digest again and capture the unchanged winning ZIP. |
| `batch-live` | Apply all-track unfreeze against the winning ZIP and save. Capture both tracks live. Retain both render assets in the package. |
| `batch-undo` | Undo once and save the restored two-track frozen ZIP. |
| `batch-redo` | Redo once and save the restored all-live ZIP. |

At each additional stage, export the OSTFP and the four standard WAVs for the isolated audio track. Also export `<stage>-midi-pre-fader.wav` from the MIDI channel. The MIDI span is `[0, 61440)` Source Score ticks at 128 BPM and 960 PPQ, or 360,000 mono PCM16 frames at 12 kHz. The audio capture remains 22,500 frames. Keep the MIDI instrument deterministic so the live and frozen paths can be compared.

Write `all-track-unfreeze.json` with `stages` starting at `undo`, followed by the seven checkpoints. Use the usual outcome, revision and project SHA-256 fields. Add `selectedRenderAssetIds` as an object mapping each frozen channel ID to its selected asset ID. It contains only the audio channel at `undo`, both channels when frozen, and is empty when both are live. Use `rejected` for `batch-conflict` and `batch-stale`, `baseline` for `undo`, and `saved` for the other rows. Include `expectedProjectSha256` for the two rejections and for `batch-live`. The rejected operations use the digest from `batch-frozen`; the successful operation uses the digest from `batch-winner`.

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-all --track-kind audio --channel source --all-track-unfreeze melody --host-adapter adapter.py --host-build "DAW and adapter build" --evidence all-track-verification.json
```

This option verifies 13 OSTFPs, 59 WAVs and the trace before producing evidence version 4. It reopens the all-live archive through the published package reader, checks the two retained WAVs and compares exact saved ZIPs after Undo and Redo. The other capture profiles remain available.
