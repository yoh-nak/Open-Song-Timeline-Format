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
| `inputProjectSha256` | SHA-256 of the exact OSTFP ZIP used to render. For an explicit rerender use the frozen ZIP before replacement. The digest records provenance and checks freshness at Save. |

## Freeze, reopen and unfreeze

1. **Freeze.** Select one live channel. Capture a consistent source project revision. Resolve its original notes or audio, instrument or source, ordered insert effects, device states and upstream automation. Render immediately after that chain and before track mixer controls. Include a complete finite interval that covers all applicable source material and the declared tail. The first draft covers saved linear playback of a channel with self-contained inputs. Projects that require alternate Visits or live input, cross-channel sidechains involving the target, or an unresolved upstream dependency are outside this first operation.
2. **Commit.** Compare the current ZIP SHA-256 with `inputProjectSha256` immediately before committing. Stage the asset, Manifest entries and Production record together. The existing track inputs and edits must remain intact. On a revision mismatch or failed validation, leave the project's previous revision intact. Artifacts from failed work are not a freeze.
3. **Reopen and edit.** Use the saved render only after validating the channel, Score binding, Manifest and resolved media. A supporting writer must reject changes to the render inputs while frozen, or atomically unfreeze or rerender affected channels as part of the edit. Inputs include the source timeline, selected takes and regions, upstream automation, instruments, inserts and dependency assets. Mixer changes downstream of the tap may be saved while frozen. If a binding is stale, the render is missing or ownership is ambiguous, keep the saved state and report why playback is unavailable. A missing plug-in alone does not prevent playback of a verified saved render. The input ZIP digest records provenance and by itself cannot verify the production edits of an external writer.
4. **Unfreeze.** After checking the current project revision and confirming that the original track and its saved inputs can be reactivated, remove the channel's record and restore evaluation of the original source and device chain in one commit. Preserve all current mixer controls. This operation does not require the rendered asset to be playable. If current prerequisites prevent reactivation, report them and leave saved state intact. Keep reusable render assets by default. A separate removal may delete an asset only after checking all remaining references, including history or shared bindings where applicable.

Treat freeze and unfreeze as one Undo step each. An already-live unfreeze produces no edit, and an already-frozen freeze requires an explicit rerender operation. With multiple frozen channels, validate affected references and commit every changed binding atomically. Hosts expose state inspection, freeze, unfreeze and saved-render playback as separate capabilities.

## Compatibility and implementation status

Core, Lite and published Production Session schemas are unchanged. This field requires the future Production revision so a reader can diagnose unsupported playback instead of silently playing the source. A compatibility export may explicitly render or flatten the audible result and report loss of reversible editing, or explicitly unfreeze before export and report the change in playback. Retain the original project in either route.

The development SDKs check the declarations and can read an embedded PCM WAVE through the draft project's Manifest. The SDK can stage a WAV supplied by the host as one complete draft OSTFP. It can also stage removal of one freeze record, retaining the WAV, current mixer settings and all other freezes. The host owns conditional Save, rendering and playback. [Runnable staging examples](../../../../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

The Node.js and Python reference hosts save and reopen through SQLite, retain the winning project on a save conflict, and restore the preceding ZIP with Undo. A single-region fixture checks which WAV supplies the pre-fader sample. [Reference host exercise](../../../../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

A MIDI reference run compares 360,000 PCM frames before and after freeze using a test instrument and insert. Lowering the fader while frozen changes the post-fader send and leaves the pre-fader send at the same level. Unfreeze restores the instrument and insert with the new fader level. Both SDKs expose the stored send taps. Actual DAW and plug-in playback awaits integration testing. [Signal flow and measurements](../../../../../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

The offline MIDI checker compares six OSTFP checkpoints and 24 WAV captures to verify saved state and signal flow. Automated tests use synthetic captures. The DAW adapter supplies actual mixer and project exports. The capture checker also supports one native audio region. It resolves the original WAV and uses the saved source offset and timeline position to check the captured signal and freeze WAV. [Capture and verification procedure](../../../../../examples/sdk/track-freeze/README.md#check-a-daw-capture)

The development SDK checks that the original audio region's frame window fits the bound asset and its fades fit the region before staging either operation. For supported integer PCM WAVE sources, the SDK also compares the actual frame count, sample rate and channel count with the declaration.

For a saved active Portable DSP device, staging checks graph mapping and resource bindings. The candidate updates the Production pin and Manifest digest while preserving the graph and its resources.

The device dependency check combines saved flags with enabled and bypass automation. It covers the render interval for freeze and the live timeline for unfreeze. Points at the same tick are evaluated together.

The reference host rejects a device automation edit on a frozen source and can combine unfreeze and the edit in one saved revision. One Undo restores the exact previous archive. [Reference host](../../../../../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

The extended DAW capture verifies archive bytes, mixer signals and reported revisions after a refused source edit, combined unfreeze and edit, Undo and Redo. [Extended DAW capture](../../../../../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

The checker can invoke a DAW adapter with a generated case file and then verify the exports. The current adapter tests use simulated captures. [Adapter interface](../../../../../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

Explicit rerender replaces one freeze record and adds a new bound WAVE while keeping the previous WAVE and other freezes. [Replacement staging](../../../../../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

The reference hosts reject an outdated render after a competing Save and verify the new WAV after reopening. Undo and Redo restore the exact ZIPs. [Replacement Save and Undo](../../../../../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

The rerender capture verifies a competing Save, refusal of the stale render, the replacement WAV selection and exact Undo and Redo. [Rerender capture procedure](../../../../../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

The all-track operation validates every saved frozen track and removes all freeze records in one staged project. It keeps the previous renders and mixer settings. [All-track unfreeze](../../../../../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

The reference hosts save the all-track unfreeze in one revision. A competing save retains both freezes, and Undo restores the exact frozen ZIP. [All-track Save and Undo](../../../../../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

The all-track capture checks both MIDI and audio, the competing Save and exact Undo and Redo. [All-track capture procedure](../../../../../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)
