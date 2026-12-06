# Track freeze and unfreeze

[![English](../../../../images/nav/lang-en.svg)](TRACK_FREEZE_DRAFT.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/TRACK_FREEZE_DRAFT.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/TRACK_FREEZE_DRAFT.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/TRACK_FREEZE_DRAFT.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/TRACK_FREEZE_DRAFT.md)



**Development specification.** This contract is for a future Production Session revision. The release that adopts it assigns the profile version, schema URI and OSTFP binding. Use the existing published versions for projects that do not require this contract.

## What a frozen track plays

Production Session owns `trackFreezes`, an optional array of freeze records keyed by `channels[].id`. An absent record means **live**. A present record means **frozen**, even if playback of the saved render is unavailable. The record replaces the signal entering that channel's mixer with rendered PCM. It leaves the original clips, notes, device chain and audio sources available for unfreeze. It leaves track gain, pan, mute, solo, sends and downstream buses under the same mixer controls.

Before freeze, the source and ordered device chain feed the mixer. After freeze, the verified asset feeds the same point. Both pre-fader and post-fader sends take the replacement signal through their existing taps. The host must neither mix the live source with the render nor run the bypassed device chain again on the render.

```mermaid
flowchart LR
  original["Core tracks / Production audioRegions"] --> devices["Production deviceIds"]
  devices --> live["live"]
  record["Production trackFreezes"] --> asset["Manifest → PCM audioSource"]
  asset --> frozen["frozen"]
  live --> mode{"Choose one source"}
  frozen --> mode
  mode --> mixer["Channel mixer"]
  mixer --> routes["Sends → bus / master"]
```

## Saved JSON

The [draft JSON Schema fragment](../../../../../spec/6.0/track-freezes.draft-1.schema.json) validates the value of `trackFreezes`. Cross-file identities, timing and routing require the semantic checks below.

```json
{
  "trackFreezes": [
    {
      "channelId": "lead",
      "renderAssetId": "lead-freeze",
      "endTick": 3840,
      "scoreSha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
      "inputProjectSha256": "fedcba9876543210fedcba9876543210fedcba9876543210fedcba9876543210"
    }
  ]
}
```

| Field | Contract |
|---|---|
| `channelId` | Resolves once to an existing `track` or `audioTrack` Production channel. At most one record per channel. |
| `renderAssetId` | Resolves through Production `assets[]` and the existing OSTFP Manifest binding to an embedded `audioSource` PCM asset. Verify its exact bytes, declared sample rate, channel count and frame count. The channel count must match the target mixer channel. |
| `endTick` | Exclusive endpoint of the rendered interval `[0, endTick)` in Source Score ticks. The selected frames start at frame zero and use the saved tempo map at native rate. Store exactly the ceiling of the elapsed seconds multiplied by sample rate in frames, calculated with the adopted exact tempo arithmetic. The renderer includes any required tail inside the declared interval. The replacement is silent beyond that interval. |
| `scoreSha256` | SHA-256 of the exact Score bytes used to render. Must match the active Score and Production's Score binding to use the render. |
| `inputProjectSha256` | SHA-256 of the exact OSTFP ZIP used as the render input. For an explicit rerender this is the current frozen ZIP before replacement. Records provenance and is the transaction's freshness precondition. The containing ZIP has its own independent identity. |

## Freeze, reopen and unfreeze

1. **Freeze.** Select one live channel. Capture a consistent source project revision. Resolve its original notes or audio, instrument or source, ordered insert effects, device states and upstream automation. Render immediately after that chain and before track mixer controls. Include a complete finite interval that covers all applicable source material and the declared tail. The first draft covers saved linear playback of a channel with self-contained inputs. Projects that require alternate Visits or live input, cross-channel sidechains involving the target, or an unresolved upstream dependency are outside this first operation.
2. **Commit.** Compare the current ZIP SHA-256 with `inputProjectSha256` immediately before committing. Stage the asset, Manifest entries and Production record together. The existing track inputs and edits must remain intact. On a revision mismatch or failed validation, leave the project's previous revision intact. Artifacts from failed work are not a freeze.
3. **Reopen and edit.** Use the saved render only after validating the channel, Score binding, Manifest and resolved media. A supporting writer must reject changes to the render inputs while frozen, or atomically unfreeze or rerender affected channels as part of the edit. Inputs include the source timeline, selected takes and regions, upstream automation, instruments, inserts and dependency assets. Mixer changes downstream of the tap may be saved while frozen. If a binding is stale, the render is missing or ownership is ambiguous, keep the saved state and report why playback is unavailable. A missing plug-in alone does not prevent playback of a verified saved render. The input ZIP digest records provenance and by itself cannot verify the production edits of an external writer.
4. **Unfreeze.** After checking the current project revision and confirming that the original track and its saved inputs can be reactivated, remove the channel's record and restore evaluation of the original source and device chain in one commit. Preserve all current mixer controls. This operation does not require the rendered asset to be playable. If current prerequisites prevent reactivation, report them and leave saved state intact. Keep reusable render assets by default. A separate removal may delete an asset only after checking all remaining references, including history or shared bindings where applicable.

Treat freeze and unfreeze as one Undo step each. An already-live unfreeze produces no edit, and an already-frozen freeze requires an explicit rerender operation. With multiple frozen channels, validate affected references and commit every changed binding atomically. Hosts expose state inspection, freeze, unfreeze and saved-render playback as separate capabilities.

## Compatibility and implementation status

Core, Lite and published Production Session schemas are unchanged. This field requires the future Production revision so a reader can diagnose unsupported playback instead of silently playing the source. A compatibility export may explicitly render or flatten the audible result and report loss of reversible editing, or explicitly unfreeze before export and report the change in playback. Retain the original project in either route.

The development SDKs inspect draft freeze records in Production JSON and retain each well-formed record when a referenced declaration fails a check. The opt-in OSTFP reader resolves the explicit Manifest binding and checks embedded mono or stereo integer PCM WAVE against its declaration and the exact rounded-up duration. It supports endpoints within the saved Timeline duration and up to 128 step-tempo intervals. A passing inspection verifies the stored media and timing under these conditions. It still takes a host operation to establish render provenance, play the saved render, or commit freeze and unfreeze. [Runnable inspection examples](../../examples/sdk/track-freeze/README.md#check-an-embedded-render)

The SDK also stages one externally rendered freeze for a linear project. It compares the input ZIP digest and checks the channel, source coverage and render. The output ZIP contains the WAV, its binding and the freeze record together. The original bytes remain available for conditional Save or Undo. The host still renders the track, controls playback and rechecks the ZIP identity at actual commit. [Stage a render](../../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

Explicit rerender uses the same structure and an unused render asset ID. The new freeze record takes the place of the selected channel's saved record in one candidate. The old WAVE and its binding are retained for reuse and Undo. Existing readers of the draft use the new record in the usual way. A host renders the original live chain from the frozen input snapshot and saves the replacement conditionally. [Replace a saved freeze render](../../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

The draft unfreeze staging operation checks the current ZIP digest and the saved channel inputs in the same linear subset. It removes only the chosen record and retains render bytes and bindings, the current mixer settings and other freezes. A live channel returns the exact original ZIP. The host confirms device availability and applies the complete candidate through its conditional Save. [Stage an unfreeze](../../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

An all-track unfreeze can validate every saved frozen track and remove all records in one candidate. Existing render assets and bindings are retained. Failure to reactivate any target prevents the candidate from being returned. A host can use this to prepare a project for live playback by a host that uses the published Production format, after checking the target's capabilities and reporting the change from frozen to live playback. [All-track unfreeze](../../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

The JavaScript and Python reference hosts verify a single saved revision for two frozen tracks, contention with a mixer Save, reopening with the published reader and exact ZIP restoration on Undo and Redo. [All-track Save and Undo](../../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

The Node.js and Python reference hosts save freeze and unfreeze through revision-checked SQLite checkpoints and verify each reopened ZIP and receipt. In the single-region audio fixture they select the original WAV or the frozen WAV before the mixer and read a distinct sample from the selected input. Undo restores the exact previous ZIP. A competing Save preserves the winner. After reload the next unfreeze retains the winner's gain. [Run the reference host](../../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

For rerender, the reference hosts verify both the input ZIP digest and a conditional storage Save. After a competing mixer Save, they reload the winner and reject the old render digest. They reopen the successful replacement, select the new bound fixture WAV and observe exact ZIP restoration through Undo and Redo. [Replacement Save and Undo](../../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

The reference host also rejects a source device-control edit on a frozen channel and accepts a fader edit. A combined operation publishes unfreeze and the source edit as one revision. Failure of the second step preserves the frozen project. The combined success uses one conditional Save and one Undo step. [Frozen edit and combined operation](../../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

The independent capture procedure can include a refused device edit, a failed combined operation and a successful combined operation with Undo and Redo. The checker compares the archive bytes, isolated mixer signals and reported revision transitions. The current results use synthetic captures. [Extended DAW capture](../../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

An optional command-line adapter entry point supplies the capture requirements, runs the adapter and verifies the exported files. Its tests exercise a mock subprocess. Evidence from an independent DAW requires an adapter connected to that DAW's actual mixer and project operations. [Adapter interface](../../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

The rerender capture profile verifies a competing mixer Save, refusal of the old storage revision and render digest, both WAV bindings, and exact Undo and Redo. It checks the captured signals against the corresponding bound render and records the reported selected asset. [Rerender capture procedure](../../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

The all-track capture profile checks competing Save and stale digest refusal with one MIDI track and one audio track frozen. It verifies both inputs after unfreeze and the exact ZIPs after Undo and Redo. [All-track capture procedure](../../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

A MIDI reference run compares 360,000 PCM frames before and after freeze using a test instrument and insert. Lowering the fader while frozen changes the post-fader send and leaves the pre-fader send at the same level. Unfreeze restores the instrument and insert with the new fader level. Both SDKs expose the stored send taps. Actual DAW and plug-in playback awaits integration testing. [Signal flow and measurements](../../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

Initial playback and transaction acceptance should use one MIDI channel and one audio channel, verify absence of double playback, preserve the original chain and bytes, exercise mixer edits while frozen, and reject stale or incomplete commits.

The development SDK checks the original audio regions before staging freeze or unfreeze. The declared source frame window must fit the bound asset, and the fade durations must fit the region. For recognized integer PCM WAVE sources, the SDK also checks the frame count, sample rate and channel count against the bound bytes. A failed check prevents a candidate from being staged. [Staging and source-bound example](../../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

For Portable DSP devices active on the target channel, staging checks graph and slot mapping and stored resource bindings. It checks boolean `deviceControl.enabled` and `deviceControl.bypass` together over the freeze interval or the full live playback timeline on unfreeze. Points at the same tick apply together and the endpoint is exclusive. A change to Production updates the existing Portable DSP Production pin and its Manifest digest in the same candidate. The graph and resources remain available for unfreeze. The host verifies execution. [Portable DSP dependency example](../../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

The capture procedure accepts six exported OSTFP checkpoints and four PCM stems per checkpoint for a MIDI track or a single native audio region. For the audio region, the verifier resolves the original WAV and checks the source offset and timeline placement. It compares the saved state and each captured signal, including the rejected stale operation and Undo snapshots. This procedure is exercised with synthetic captures. Independent DAW evidence requires exports from the DAW's actual mixer and project operations. [Capture procedure and verification command](../../examples/sdk/track-freeze/README.md#check-a-daw-capture)
