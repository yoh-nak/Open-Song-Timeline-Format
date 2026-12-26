# OSTF Tools editing interoperability

[![English](../../../../images/nav/lang-en.svg)](OSTF_TOOLS_EDITING_PROFILE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)



**Development specification.** This defines the OSTF Tools Editing Profile, revision 1, for DAWs and tools. It extends the existing [OSTF Tools draft](OSTF_TOOLS_DRAFT.ja.md). Published OSTF 6.0.0 Core and OSTFP files use the same schemas and identifiers.

## What a DAW promises

A DAW claiming the Editing Profile must implement every required host operation below and let a conforming tool apply its supported operations to a compatible project. A tool may implement one or more of those operations and must declare exactly which it supports. A DAW can implement the contract with the shared OSTF SDK or an independent implementation. Reading and saving OSTF files alone makes no Editing Profile claim.

Two conforming DAWs using the same project, selection, tool version and effective tool settings must give the tool equivalent inputs and commit equivalent musical changes for the same valid proposal. The effect must survive save and reopen. The host owns selection, authorization, confirmation and Undo. Differences in interface, native track storage, generated IDs and serialization are allowed within the equivalence rules below.

```mermaid
flowchart LR
  a["DAW A: Score + selection"] --> input["Same OSTF editing input"]
  b["DAW B: Score + selection"] --> input
  input --> tool["OSTF Tool"]
  tool --> proposal["Same edit proposal"]
  proposal --> ca["DAW A: validate and commit"]
  proposal --> cb["DAW B: validate and commit"]
  ca --> result["Equivalent saved musical edit"]
  cb --> result
```

For synchronized views across multiple open Tools, use the [Project Sync development specification](OSTF_TOOLS_PROJECT_SYNC.md).

## Required operations

Both hosts must support Core 6.0.0 standalone and Core 6.0.0 in OSTFP Manifest 2.0.0. The minimum project subset is a standalone Score or a Score-only package, with directly authored pitched notes in one selected Clip or a selected harmony range. The reference packages may include unrelated tracks and notes. A host may additionally support compatible companion documents, active Takes or Comp outputs when it can resolve and preserve their dependencies. An unsupported input must leave the project intact and report the reason.

| Operation | Target | Host input and saved result |
|---|---|---|
| `edit-note-velocity` | `note-selection` | Pass the selected Note IDs and their current attack velocities. Use JSON null for an absent value. Apply only the proposed attack-velocity changes, preserving all other Note values. |
| `split-notes` | `note-selection` | Pass selected Note IDs and their half-open Score Tick ranges. Convert returned strokes to Clip-relative Note positions and durations. Preserve pitch and enabled state. Keep the original Note ID on the first stroke and reserve unique IDs for later strokes. Leave Notes with no strokes intact. |
| `edit-scale` | `harmony-range` | Pass Score PPQ, the half-open write range, and authored Chord and Scale objects intersecting the range in their saved order. Apply validated, non-overlapping Scale additions within the write range. Do not replace or delete existing declarations. |

The host maps its visible selection to a specific document, Track, Clip and direct Note IDs, or to a harmony range. When there is more than one possible source, require an unambiguous selection. Use Source Score ticks and the project's PPQ. Do not use playback occurrence time, seconds, a hardware MIDI channel or a UI row number as the edit address. For note inputs, retain the order of selected notes as they appear in the source Clip; selection click order does not change the request.

## Shared request and edit transaction

1. **Negotiate.** Exchange the existing operation descriptors and use the revision 1 common proposal envelope for Editing Profile operations. Advertise and match revision 1 for this profile even if either side also implements other revisions. Require the host feature `edit-transaction`. Use the existing `revision`, `operation`, `target` and `input` fields and operation-specific input and output shapes. The contract is transport-neutral; the VST3 draft maps it to *IToolProposal*. Transport-specific discovery and packaging remain separate. Old tool-specific interfaces may still be supported outside the common profile path.
2. **Propose.** Bind the request to the exact project revision and captured selection. Use the same settings and musical input for the size probe and payload read where the transport has two calls. A conforming tool must return the same musical proposal for equivalent inputs at the same effective tool settings. It must not depend on the DAW brand, selection click order or host-specific state. A tool that uses randomness must control it within the reproducible settings. The tool returns a proposal to the host, which retains write authority.
3. **Validate.** Check operation and payload, ownership, selection, bounds and original values. Use the existing operation-specific rules, including duplicate ID and conflict checks. Reject stale revisions, unknown required features, references the host cannot safely update, and attempts to change unselected material. Never apply a valid subset of an invalid proposal. A declined proposal or a proposal producing no change creates no edit or Undo step.
4. **Commit and save.** Recheck freshness immediately before publishing one atomic edit. Save the same normalized changes into the actual Core Score. For OSTFP, update the Manifest Score identity and all affected supported bindings in the same commit, preserving untouched member bytes. Reopen to the same musical result without requesting a new proposal. If persistence fails, leave the original saved project intact.
5. **Undo.** One Undo reverts the entire accepted edit, including its affected bindings, to the previous saved state. Redo, if available, restores the committed edit without a new tool proposal. Cancellation, invalid proposals and stale requests leave data and Undo history intact.

### Using the SDK from a DAW

Use the DAW's selection to build the input, then use the SDK's common request encoder. Pass the tool's reply to the scoped Core or OSTFP writer. The DAW commits the resulting candidate against the captured project revision and connects it to Undo. The same sequence applies to a DAW with a different internal track model.

| Purpose | TypeScript / JavaScript | Python |
|---|---|---|
| Encode the negotiated request | `encodeDraftToolProposalRequest` | `encode_draft_tool_proposal_request` |
| Apply a velocity proposal | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| Apply a split proposal | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| Apply a scale proposal | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

The writers have their documented input restrictions. See the [SDK API reference](../../sdk/API_REFERENCE.md).

If a DAW implements a note edit by replacing a native clip object, the host must preserve every dependent reference and the existing Score identities within the edit transaction. If the host cannot establish safety, it must use a path that preserves the dependencies or refuse the proposal before issuing the native write. Recheck the target and dependencies at the transaction boundary. A native clip ID and the inventory of its dependents are host state.

### VST3 proposal results and host persistence

For the common VST3 proposal interface, only a decline during the size query means no proposal. A failed interface query, a failed copy after a successful size query, or a different copied length is a transport failure. A host must leave the project unchanged in all of these cases. It must not retry the same edit through a legacy operation interface after the common call declines or fails.

A host using shared project storage must compare and replace the expected revision atomically. It may stage the complete edited file first. Undo must compare against the committed revision before restoring the previous project; it must not overwrite a newer edit. A failed compare-and-replace leaves the current revision intact.

The embedded OSTFP adapter has an optional draft capability declaration for hosts that compare the expected native revision within the same serialized transaction that writes the musical edit and its bound archive. Declare the capability for the DAW path that performs this comparison. A preview that requires the capability carries that requirement into Apply, where the adapter checks the current declaration and passes the expected revision to the native transaction. An obsolete revision refuses the complete edit before mutation. See the [guarded embedded-edit example](../../docs/SDK_ADOPTION.md#require-a-revision-check-inside-native-apply) for the local capability name, diagnostics and recorded host evidence.

## What must match across DAWs

Compare Core content after commit and after reopen. The same stable existing IDs must identify the same Notes, with the same positions, lengths, pitches, velocities and enabled states after editing. Scale additions must retain the same IDs, boundaries, tonic and intervals. Newly allocated Note IDs may differ across hosts if there is a one-to-one mapping that preserves every reference and the original ID on the first stroke. Compare unrelated musical data and verify preservation of untouched package members. ZIP compression, JSON whitespace and UI behavior are outside this comparison. The result is an equivalent saved edit; audio playback depends on the instrument and rendering environment.

The [velocity fixture](../../../../../sdk/fixtures/tool-velocity-core-cases.json) demonstrates replacing 60 with 70 and adding 50 to a Note with no previous velocity. The [split fixture](../../../../../sdk/fixtures/tool-note-split-cases.json) splits one Note into two strokes with a gap and leaves a second selected Note unchanged. Use the same inputs, effective settings and tool build in both hosts.

## Conformance and rollout

Before claiming the profile, independently implement the host boundary in two DAWs or test hosts and run the same tool build with each operation, both save formats and the required subset. Check commit, reopen, Undo, no-op, stale revision, a conflicting proposal and out-of-selection edits. Confirm that no incompatible operation is offered as applicable. Record the host, tool, SDK if used, applicable versions and operation results. The exercise must verify actual changed Score data, not just discovery or a successful plug-in call.

The [two-host reference exercise](../../examples/sdk/tools-editing/README.md) implements request preparation, validation, commit, reopen and Undo separately against the JavaScript and Python SDKs. Both run the same test tool over the common revision 1 proposal contract. JSON object member order and whitespace do not affect equivalence; array order remains significant. A transport-level decline is used when a Scale tool has no additions, because the Scale reply contract requires at least one addition.

The Windows reference run also loads a native VST3 through the shared proposal IID. The JavaScript host uses a local file and the Python host uses revision-checked SQLite storage. Both check the same saved musical results and restore the original bytes with Undo. The checked inputs are Score-only. Production DAW integration and broader project dependencies still need independent evidence. Legacy interfaces and published project bytes are kept.

### Independent DAW integration evidence

For an independent DAW claim, run the reference comparison with an adapter to the DAW's actual project model, persistent Save and reopen operations, and Undo stack. The adapter may automate those operations. It must not substitute the reference host for those steps. A reference-loopback run checks the test interface only.

Retain the project and tool build identities, the request and proposal observations, the saved and reopened results, and the observed Undo stack counts. A passed smoke comparison applies to the exercised operations and project subset. Supply separate cases for malformed and out-of-selection proposals, and for any additional dependency scope claimed by the DAW. See the [external host procedure](../../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter).

## Optional piano-roll and MIDI editing preview

The [piano-roll wire contract](../../examples/sdk/tools-editing/README.md#piano-roll-tools) defines four optional operations over the existing revision 1 envelope. Discover support by operation and target. Existing Editing Profile requirements, Core schemas and OSTFP schemas retain their published meanings.
