<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# OSTF SDK for TypeScript and JavaScript

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/typescript/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/typescript/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/typescript/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/typescript/README.md)



[Read recorded MIDI control points](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Phoneme timing](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[Illustrated language reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/typescript/README.md)

The Node.js SDK **1.1.28** is packaged as an npm tarball for GitHub Releases. It reads Core Scores and OSTFP packages, retains original bytes, and provides scoped editing, validation and conversion. A host can query the running SDK for its supported Lite, Expression, Portable DSP and Reproducibility operations. [SDK releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [Specification and SDK scope](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

<a id="scale-additions"></a>
## Adding scales · SDK 1.x

Use the package root to read the harmony crossing a selection and add a timed scale
without changing existing chords or scales.

```text
readDraftScaleContext(source, maxByteLength, startTick, endTick) → { original, ppq, startTick, endTick, chords, scales }
encodeDraftScaleContext(context) → Uint8Array
parseDraftScaleAdditions(source, startTick, endTick) → readonly DraftScaleAddition[]
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing) → readonly DraftScaleAddition[]
writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal) → Promise<{ original, output, inspection }>
writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options?) → Promise<ByteSequence>
```

Pass a half-open range in Score Ticks. Staging needs all existing scale placements.
Supply the original artifact identity to the writer. Use candidate mode for native
OSTFP. Existing draft names remain valid. Writers now reject IDs already used elsewhere
in the score and malformed chord placements. Allocate a fresh ID and refresh stale
selections before retrying. See [revision 1 examples and errors](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="selected-split"></a>
## Splitting selected notes · SDK 1.x

Use the package root to turn one sustained note into repeated attacks. Keep the first
ID and provide a fresh ID for every subsequent stroke in proposal order.

```text
parseDraftNoteSplits(source, selectedNotes) → readonly DraftNoteSplit[]
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds) → readonly groups
writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds) → Promise<{ original, output, inspection }>
writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options?) → Promise<ByteSequence>
```

The parser checks the proposal against selected half-open Score Tick intervals.
Staging checks the revision and reserved IDs. Writers require the original artifact
identity and validate the entire proposal before returning a candidate. Use candidate
mode for native OSTFP. Pass ID lists, never a string. A single identical stroke now
preserves the original note bytes. Existing names and call signatures are unchanged.
See [revision 1, examples and errors](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison).

<a id="selected-velocity"></a>
## Selected attack velocity · SDK 1.x

Use the package root to soften selected notes in one clip without changing pitch, timing or release velocity.

```text
parseDraftVelocityChanges(source) → readonly DraftVelocityChange[]
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes) → { original, output, inspection }
writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options?) → Promise<ByteSequence>
```

Revision 1 accepts a JSON array of `{noteId, before, after}` up to 65,536 UTF-8 bytes.
Use null only for an absent prior value. Supply unique selected IDs and at least one change.
For direct Core 5.4.0 and 6.0.0 notes, read the candidate from `output`. For a score-only OSTFP
supply the original archive identity and use candidate mode for the native edition.
Check freshness before committing. Existing draft names remain valid. Duplicate selections now
fail before dispatch and unchanged velocity tokens retain their spelling.
See [contract, diagnostics and examples](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="tools-negotiation"></a>
## Stable Tools negotiation · SDK 1.x

`negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[] }> | null`

Both the package root and `ostf-sdk-development/tools` export the same function. Existing callers keep the Draft spelling. This development contract preserves both imports, the signature and the behavior below across SDK 1.x. It does not change past releases.

```js
import { negotiateDraftTool } from "ostf-sdk-development/tools";
const target = "track-range";
const row = { operation: "listen", target, requiredHostFeatures: [] };
const host = { revisions: [1, 2], operations: [row] };
const tool = { revisions: [2, 3], operations: [
  { ...row, requiredHostFeatures: ["start", "stop", "track-output"] }
] };
const available = new Set(["start", "stop", "track-output"]);
negotiateDraftTool(host, tool, target, available); // { revision: 2, operations: ["listen"] }
available.delete("stop");
negotiateDraftTool(host, tool, target, available); // null
```

Use decoded declarations with nonempty identifiers. Each list of operations applies to every revision advertised by its owner. Host rows list supported operation/target pairs. The feature set provides the current host capabilities. Each tool row requires every listed feature. Strings match exactly. The highest shared positive safe integer wins. The first eligible occurrence of each operation determines order. Alternative rows may qualify independently. Empty intersections return null. Inputs are unchanged and both the result and its list are frozen.

A sparse or empty feature identifier in a tool requirement can no longer grant access. Use an empty array only for an operation requiring no features. Validate wire data before negotiation. Refresh capabilities when selection or host state changes. Agreement provides no discovery, edit authorization, execution or Undo guarantee.

To display repeated bars in performance order, call `readCoreVisitNoteWindow`. Each result keeps its source note and the gate heard on that pass. [Worked example](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) A track can now explicitly rest on just one pass. [Per-track example](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

## Install and inspect the local package

From your application directory, install the downloaded archive. npm fetches the MusicXML parser dependencies if they are absent from the local cache.

```sh
npm install ./ostf-sdk-development-1.1.28.tgz
```

To test a package built from develop, use its actual filename in the installation command. Read the installed SDK version and offers with the example below. The download link above opens the published release.

Run this example as an ES module. It prints the SDK version and the offer IDs declared by the installed binding.

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

To validate a standalone score, run `npx --no-install ostf-validate --auto-core song.ostf`. The JSON report identifies the executed checks. Each edit or conversion has its own supported inputs, budgets and diagnostics. The TypeScript declarations are included in the archive. [API reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

## Build from source

At the repository root, run `python tools/bootstrap_baseline.py` to prepare the fixed test inputs. In `sdk/typescript`, run `npm ci`, `npm run typecheck`, `npm run build` and `npm test`. The lockfile pins TypeScript 5.9.3. The package targets Node.js 22 and later. The optional SQLite store requires a runtime with `node:sqlite`. Browser execution is unverified.

The SDK is under the MIT license. See `LICENSE` and `UNICODE-LICENSE` for the included notices.

[SDK 0.2.0 note-window example and piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

## Immediate parameter changes

`checkDraftToolParameterProposal(catalog, request)`

Use a fresh typed catalog to check a proposed gain change. The SDK checks the target, revisions, read and write grants, current value and domain. The host owns confirmation and native dispatch. Existing SDK signatures are unchanged.

For Apply and Undo the synchronous reference adapter must return the exact observed value with `applied`. A missing, mistyped or different value produces `reopen-required`. The write may already have occurred. Reopen and inspect the device before retrying. The reference host does not issue a success receipt or advance the revision in this case. The Python session also closes Project Sync and revokes client handles.

[Run the reference checks](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## Block automation validation

`checkDraftToolParameterProposal(catalog, request, block)`

SDK 1.x checks one revision 1 step or linear ramp proposal against an authorized catalog and host-issued block. Frame offsets must increase strictly within `[0, frameCount)`. Ramps require an explicitly enabled numeric parameter. Durations are positive integers up to the block length. A ramp may finish in the next block. The host tracks outstanding events across requests.

A `checked` result permits further review. The reference host requires boolean grants, confirms separately and rechecks access, block identity and catalog after the handoff callback. An expired or replaced offer returns `stale-block`. Revoked access returns `denied`. Neither dispatches audio. Existing SDK signatures and decisions are unchanged.

[Run the paired checks](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## Saved device automation points

`insertOstfpDeviceAutomationPoint`, `replaceOstfpDeviceAutomationPoint`, `removeOstfpDeviceAutomationPoint`

SDK 1.x supports one numeric device step point per edit in a supported OSTFP with one Production Session companion. Address the lane by ID and use a nonnegative safe integer Source Tick. Insert only at an empty tick. Replace or remove only an existing point. Values range from 0 to 1 inclusive. Removing the last point is refused. After removing the first point, the baseline before the next point is unresolved.

The writers return candidate bytes. They reject a stale ZIP identity and preserve the original bytes on an unchanged replacement. The reference host checks the saved revision even after an exact Undo. Only boolean `true` confirms a save or grants permission. Hosts that supplied strings or numbers must pass explicit booleans. SDK signatures are unchanged.

[Run the paired example](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## Parameter Catalog reads

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog`

Read one host-authorized Parameter Catalog revision 1 (up to 65,536 UTF-8 bytes) to display a control. Use the parameter ID for selection. Names and choice labels may repeat. Show the current value only with read access. Write, automation and modulation are independent grants.

The SDK validates structure and domains. Check the returned instance and product against discovery and the project and revision against the current request before displaying values. A denied pipe reply (`null`) differs from a valid empty parameter list. A mismatched reply must be discarded. Re-read before proposing an edit. SDK 1.x retains the existing signatures and diagnostics. No migration is needed.

[Run the paired example](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

## Project Sync notifications

SDK 1.x guarantees serialized in-process polling. Give each open project a unique ID. Poll `notice` from the last **accepted** revision, even for the sender. Repeat a missed poll. On `notify`, hide the old snapshot and use `read` and `accept` to refresh. A newer notice raises the minimum acceptable revision. Disconnect clients on close.

Publish complete authorized views after commit. A competing commit or closure during capture raises `SDK.STALE_ARTIFACT`. A changed set of scopes raises `SDK.INVALID_ARGUMENT`. Neither failure publishes the rejected views. No signature migration is needed. Persistence and external DAWs are outside this guarantee.

[Run the paired example](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)
