<a id="open-song-timeline-format-sdk-for-python"></a>
# OSTF SDK for Python

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/python/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/python/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/python/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/python/README.md)



[Read recorded MIDI control points](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Phoneme timing](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[Illustrated language reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/python/README.md)

The Python SDK **1.1.29** is packaged as a wheel for GitHub Releases. It reads Core Scores and OSTFP packages, retains original bytes, and provides scoped editing, validation and conversion. Runtime operations use the Python standard library. [SDK releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [Specification and SDK scope](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

To display repeated bars in performance order, call `read_core_visit_note_window`. Each result keeps its source note and the gate heard on that pass. [Worked example](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) A track can now explicitly rest on just one pass. [Per-track example](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

## Install and inspect the local wheel

Use a project virtual environment with Python 3.11 or later. Install the downloaded wheel.

```sh
python -m pip install --no-index ./ostf_sdk_development-1.1.29-py3-none-any.whl
```

To test a package built from develop, use its actual filename in the installation command. Read the installed SDK version and offers with the example below. The download link above opens the published release.

The following example lists the offers declared by the installed binding.

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

With the optional `pdf` extra, run `ostf-convert export-pdf melody.ostf melody.pdf` to print a [single treble melody](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/score-pdf/README.md#en). Stable for the documented develop profile.

Try `ostf-convert import-musicxml score.musicxml new.ostf` to create a standalone Core score. The [stable develop export contract](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/export.md#en) covers `ostf-convert export-musicxml melody.ostf melody.musicxml` for 1–8 aligned SDK parts. The CLI reopens and compares the candidate before writing a new file. Use `ostf-convert export-mxl melody.ostf melody.mxl` for a single compressed score. The same import command accepts MXL within the documented profile. [Example and limits](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/roundtrip.md)

Use `ostf-validate --auto-core song.ostf` to validate a standalone score. The JSON report identifies the executed checks. The SDK also provides `ostf-convert` and `ostf-lite`. Each operation has its own supported inputs, budgets and diagnostics. [API reference](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="lite変換"></a>
### a little conversion.

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

In the conversion and report, specify a new file name. If you can't perform a rigorous cutting, you can check the items rejected in the report. The maximum limit to be used. `--max-input-bytes`、`--max-output-bytes`、`--max-events` is .

## Develop from source

At the repository root run `python tools/bootstrap_baseline.py`, then `python -m unittest discover -s sdk/python/tests`. To use the source binding in a virtual environment, run `python -m pip install -e sdk/python`. The build backend is pinned to setuptools 77.0.3.

The SDK is under the MIT license. See `LICENSE` and `UNICODE-LICENSE` for the included notices.

[SDK 0.2.0 note-window example and piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="scale-additions"></a>
## Adding scales · SDK 1.x

Use the package root to read the harmony crossing a selection and add a timed scale
without changing existing chords or scales.

```text
read_draft_scale_context(source, max_byte_length, start_tick, end_tick) -> DraftScaleContext
encode_draft_scale_context(context) -> bytes
parse_draft_scale_additions(source, start_tick, end_tick) -> tuple[dict, ...]
stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing) -> tuple[dict, ...]
write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal) -> DraftCoreScaleOutput
write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, *, candidate=False) -> ByteSequence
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
parse_draft_note_splits(source, selected_notes) -> tuple[dict, ...]
stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids) -> tuple[dict, ...]
write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids) -> DraftCoreNoteSplitOutput
write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, *, candidate=False) -> ByteSequence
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
parse_draft_velocity_changes(source) -> tuple[DraftVelocityChange, ...]
write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes) -> DraftCoreVelocityOutput
write_ostfp_note_velocities(source, expected, limits, *, track_id, clip_id, selected_note_ids, changes, candidate=False, external_assets=None, reviewed_score=None) -> ByteSequence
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

`negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None`

The same function is available from `ostf_sdk` and `ostf_sdk.tools`. Both imports, keyword names and selection semantics are covered by the SDK 1.x Python contract. Existing callers keep the draft name.

```python
from ostf_sdk.tools import negotiate_draft_tool

target = "track-range"
row = dict(operation="listen", target=target, requiredHostFeatures=[])
host = dict(revisions=[1, 2], operations=[row])
tool = dict(revisions=[2, 3], operations=[dict(row, requiredHostFeatures=["start", "stop", "track-output"])])
features = {"start", "stop", "track-output"}
assert negotiate_draft_tool(host, tool, target, features) == {"revision": 2, "operations": ["listen"]}
features.remove("stop")
assert negotiate_draft_tool(host, tool, target, features) is None
```

Pass decoded declarations with nonempty names. Use the highest shared positive integer up to 2**53 - 1. Booleans do not qualify. All rows apply to every advertised revision. Host rows identify supported operation and target pairs. For the exact target, each tool row requires every listed feature. Alternative rows qualify independently. Each operation appears once in first eligible tool order. No common revision or eligible operation returns `None`. Results are fresh dictionaries with independent mutable lists.

For a single available feature pass `{"stop"}` or `["stop"]`. A bare string or bytes now returns `None` to prevent substring matches. Malformed requirement lists cannot grant an operation. Use an empty list for no requirements. Validate wire declarations before negotiating. Recheck after host or selection changes. Discovery, proposal transport, authorization, execution and Undo have separate contracts.

## Immediate parameter changes

`check_draft_tool_parameter_proposal(catalog, request)`

Use a fresh typed catalog to check a proposed gain change. The SDK checks the target, revisions, read and write grants, current value and domain. The host owns confirmation and native dispatch. Existing SDK signatures are unchanged.

For Apply and Undo the synchronous reference adapter must return the exact observed value with `applied`. A missing, mistyped or different value produces `reopen-required`. The write may already have occurred. Reopen and inspect the device before retrying. The reference host does not issue a success receipt or advance the revision in this case. The Python session also closes Project Sync and revokes client handles.

[Run the reference checks](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## Block automation validation

`check_draft_tool_parameter_proposal(catalog, request, block)`

SDK 1.x checks one revision 1 step or linear ramp proposal against an authorized catalog and host-issued block. Frame offsets must increase strictly within `[0, frameCount)`. Ramps require an explicitly enabled numeric parameter. Durations are positive integers up to the block length. A ramp may finish in the next block. The host tracks outstanding events across requests.

A `checked` result permits further review. The reference host requires boolean grants, confirms separately and rechecks access, block identity and catalog after the handoff callback. An expired or replaced offer returns `stale-block`. Revoked access returns `denied`. Neither dispatches audio. Existing SDK signatures and decisions are unchanged.

[Run the paired checks](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## Saved device automation points

`insert_ostfp_device_automation_point`, `replace_ostfp_device_automation_point`, `remove_ostfp_device_automation_point`

SDK 1.x supports one numeric device step point per edit in a supported OSTFP with one Production Session companion. Address the lane by ID and use a nonnegative safe integer Source Tick. Insert only at an empty tick. Replace or remove only an existing point. Values range from 0 to 1 inclusive. Removing the last point is refused. After removing the first point, the baseline before the next point is unresolved.

The writers return candidate bytes. They reject a stale ZIP identity and preserve the original bytes on an unchanged replacement. The reference host checks the saved revision even after an exact Undo. Only boolean `true` confirms a save or grants permission. Hosts that supplied strings or numbers must pass explicit booleans. SDK signatures are unchanged.

[Run the paired example](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## Parameter Catalog reads

`parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog`

Read one host-authorized Parameter Catalog revision 1 (up to 65,536 UTF-8 bytes) to display a control. Use the parameter ID for selection. Names and choice labels may repeat. Show the current value only with read access. Write, automation and modulation are independent grants.

The SDK validates structure and domains. Check the returned instance and product against discovery and the project and revision against the current request before displaying values. A denied pipe reply (`null`) differs from a valid empty parameter list. A mismatched reply must be discarded. Re-read before proposing an edit. SDK 1.x retains the existing signatures and diagnostics. No migration is needed.

[Run the paired example](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

## Project Sync notifications

SDK 1.x guarantees serialized in-process polling. Give each open project a unique ID. Poll `notice` from the last **accepted** revision, even for the sender. Repeat a missed poll. On `notify`, hide the old snapshot and use `read` and `accept` to refresh. A newer notice raises the minimum acceptable revision. Disconnect clients on close.

Publish complete authorized views after commit. A competing commit or closure during capture raises `SDK.STALE_ARTIFACT`. A changed set of scopes raises `SDK.INVALID_ARGUMENT`. Neither failure publishes the rejected views. No signature migration is needed. Persistence and external DAWs are outside this guarantee.

[Run the paired example](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

## MIDI session preview

Use the development Python wheel to audition a proposal on a selected melodic track and review a new take before adoption. Import the optional module directly. The published 1.1.27 wheel predates it. The existing revision 1 Tool IDs and transport are unchanged.

```python
from ostf_sdk.midi_session import EDIT, LISTEN, Selection, Session, Snapshot

def audition(host, tool):
    session = Session(host, tool)
    scope = host.selection()  # Selection("melody", 0, 960)
    if LISTEN in session.available(scope):
        session.apply(session.prepare(LISTEN, scope))
    return session  # Call session.stop() when the listener finishes.

def adopt(host, tool, approve):
    session = Session(host, tool)
    group = host.selection()  # Selection("melody", 0, 960, "melody-takes")
    plan = session.prepare(EDIT, group)
    if approve(session.validate(plan)):
        return session.apply(plan)  # Retain this Snapshot for session.undo(receipt).
```

| Python call | Result and responsibility |
|---|---|
| `Snapshot(project, revision, score)` | Immutable project ID, nonnegative safe integer revision and original Core 6.0.0 bytes, at most 262,144 bytes. |
| `Selection(track, start, end, group=None)` | Half-open Source Tick range. Omit the group for audition. An edit must span one entire owned Take Group. |
| `Session(host, tool).discover()` | Descriptor from `tool.describe() -> bytes`. Discovery alone cannot authorize execution. |
| `available(scope)` | Tuple of operations. Requires `tool.propose(wire) -> bytes`, `host.snapshot()`, `host.selection()`, explicit `host.supports(feature, scope) is True` and callable routing methods. |
| `prepare(op, scope)` | Immutable plan bound to the project, revision, score digest, selection and Tool reply. Keep this opaque and local. |
| `validate(plan)` | Selection-relative note dictionaries for LISTEN or candidate Core bytes for EDIT. No commit. |
| `apply(plan)` | Revalidate after confirmation. LISTEN calls `host.start(base, scope) -> token`, then `host.output(token, track, notes)` and returns None. EDIT calls `host.commit(base, scope, score) -> Snapshot`. |
| `stop()`, `disconnect()` | Call `host.stop(token)` once per active audition. Disconnect retires the Tool. A failed stop leaves the handle available for retry. |
| `undo(receipt)` | Require current receipt and Undo grant, then call `host.undo(receipt) -> Snapshot`. |

Run on the serialized host control thread. The host must atomically compare the selection and exact base, save the new score and record the original bytes for Undo. It must reject stale Undo inside its own transaction. The SDK does not own persistence, the audio device or transport. A Tool reply is limited to 65,536 bytes and 1–128 integer-gated notes. No dynamic selections, Clip Choices, extensions or generation data for editing. Handle `ValueError` for stale or invalid plans and `SdkError` for SDK diagnostics. Host and Tool errors propagate.

[Run the isolated consumer](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tool-session/README.md#installed-midi-session)

## Score workspace · Python CLI preview

The develop wheel installs `ostf-score-edit`. The published 1.1.27 wheel predates this command. Keep the development build in a separate environment. This CLI may change.

| Command | Effect |
|---|---|
| `ostf-score-edit init DB INPUT` | Copy a Core 6.0.0 score or score-only OSTFP into a new local SQLite workspace. Return the first `base`. |
| `ostf-score-edit status DB` | Read the current base, revision, SHA-256 and Undo availability. |
| `ostf-score-edit preview DB OP PROPOSAL --base BASE SELECTION` | Check the selected scope and show the proposed values, candidate digest and approval token without committing. |
| `ostf-score-edit apply DB OP PROPOSAL --base BASE SELECTION --approve TOKEN` | Recompute the preview inside a write transaction. Commit the new bytes and one Undo snapshot together. |
| `ostf-score-edit undo DB --base BASE` | Restore the previous bytes, consume the Undo snapshot and advance the revision. |
| `ostf-score-edit export DB OUTPUT --base BASE` | Write a new file. Existing paths are refused. |

`OP` is `edit-note-velocity` or `split-notes` with `--track ID --clip ID --note ID` (repeat `--note` for multiple notes). For splits, supply one `--new-id ID` per extra note in proposal order. For `edit-scale`, use `--ticks START END` with an exclusive end. Pass the corresponding revision 1 UTF-8 JSON proposal array as a file, up to 65,536 bytes. The input and expanded package limit is 4 MiB. Only direct supported notes and score-only projects are in scope.

Review the preview before supplying its token. The token binds the workspace, revision, input, selection, proposal bytes and output. It does not authenticate a user. A no-op returns `unchanged` without replacing Undo. A stale base or different approved edit returns `SDK.STALE_ARTIFACT`. On rejection read `status` and review a fresh proposal. Commands emit JSON and exit 0 on success or 1 on rejection. Argument errors exit 2.

The database is the working copy. Later edits to the imported file are independent. The CLI never writes back to that file or controls a DAW. Each successful edit replaces the single Undo snapshot. Keep the existing reference hosts for external Tool discovery and transport.

[Example and verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#compare-score-edits)

## DAWproject note exchange · develop preview

Run `ostf-convert export-dawproject score.ostf --preview` or `ostf-convert import-dawproject notes.dawproject --preview`. Review losses and use the returned approval for a new file. [Both directions and limits](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/dawproject-cli.md#en).

## Vocal files · develop preview

With the [optional locked environment](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/vocal-cli.md#guide), run `ostf-convert convert-vocal source.svp target.ustx --preview` on trusted files. Review the report before saving. Core, SVP, VSQX, VPR, USTX, VSQ and UST use the same command.

### Piano-roll Tools preview

Use `ostf-score-edit tool-describe` to discover four optional operations and `tool-request` to send a selected score view to a Tool. With the same descriptor and selection, use `preview` and `apply` to check and save Note placement, Note gate changes or saved MIDI values. Tools operations in this preview accept standalone Core 6.0.0. See the [wire shapes, command arguments and replay](../../examples/sdk/tools-editing/README.md#piano-roll-tools).

## Managed Project Sync preview

Development wheel only. Import from `ostf_sdk.project_sync`. Existing
`ostf_sdk.tools.ProjectSyncHost` and `ProjectSyncClient` callers need no migration.

```python
from ostf_sdk.project_sync import ProjectSession, ProjectView

def update(original, edited, note_id):
    def views(data):
        # This harmony-only edit retains the same note.
        return {"score": ProjectView(data, frozenset({note_id}))}

    host = ProjectSession("open-42", original, views)
    try:
        editor = host.subscribe("score")
        watcher = host.subscribe("score", (note_id,))
        reviewed = editor.snapshot
        host.commit(editor, reviewed, edited)
        assert watcher.selection == (note_id,)
        host.undo(editor, editor.snapshot)
        assert watcher.snapshot.view == original
    finally:
        host.close()
```

- `ProjectSession(instance_id: str, project: ByteSequence, project_views: Callable[[ByteSequence], Mapping[str, ProjectView]])` owns one open project on a serialized control thread. Use a unique ID per opening. The pure callback returns every authorized scope as `ProjectView(data: ByteSequence, visible_ids: frozenset[str] = frozenset())` on each change. The scope names are fixed. Its exceptions propagate before publication.
- `subscribe(scope: str, selection: tuple[str, ...] = ()) -> Subscription` retains distinct visible IDs in order. Read `Subscription.snapshot: ProjectSyncSnapshot | None` and `selection: tuple[str, ...]` again after changes. Dropped IDs stay unselected. `replace_grant(sub, scope) -> Subscription` retires the original on success. If the replacement is invalid the original stays active. Use `revoke(sub) -> None` to withdraw access immediately. `close() -> None` retires all readers. Discard any previously copied data on retirement.
- `commit(sub, base, project: ByteSequence) -> int`, `undo(sub, base) -> int` and `redo(sub, base) -> int` require the exact snapshot reviewed by the caller for this subscription. A change increments the revision, starting at 1. Equal bytes keep history and revision. One Undo and Redo are available. A new edit replaces the redo branch. `notice(sub, after_revision: int) -> dict[str, str | int] | None` coalesces updates without acknowledging delivery.
- `SDK.STALE_ARTIFACT` requires a fresh review or subscription. `SDK.INVALID_ARGUMENT` covers malformed views, unknown scopes, invalid selections and unavailable history. Keep `host.project: ByteSequence`, write authorization, validation and confirmation on the trusted host. Only send authorized views to Tools. This in-memory helper does not save, implement a transport or enforce process isolation.

[Installed consumer](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#managed-project-sync)

## Stored Project Sync preview

Use `ostf_sdk.project_sync.StoredProjectSession` when two host windows can edit
the same saved project. Existing in-memory `ProjectSession` users need no migration.
On a serialized host thread, open a caller-owned `SqliteEfficientCheckpointStorage`
and reserve one namespace per project. Initialize a new namespace once with
`storage.replace(namespace, None, original, "create-id")` and check for state
`saved`. Never reuse the namespace for another project.

```python
from ostf_sdk.project_sync import StoredProjectSession

def prepare_edit(storage, views, edited):
    session = StoredProjectSession("window-42", storage, "song", views)
    editor = session.subscribe("score")
    session.commit(editor, editor.snapshot, edited)
    # Keep the session open in the host until the conflict is resolved.
    return session, editor

# session, editor = prepare_edit(storage, views, edited)
# revision = session.save(editor, editor.snapshot, "save-42")
```

- `StoredProjectSession(instance_id, storage, namespace: str, project_views)` reads existing bytes. Use the same projection contract as [ProjectSession](#managed-project-sync-preview). Validate artifacts and authorize writes in the host. A subscription is a freshness check, not write permission.
- `save(sub, base: ProjectSyncSnapshot, operation_id: str) -> str` returns the new `storage_revision`. The reviewed snapshot must be current. Save leaves Tool notifications and project history unchanged. `saved_revision: int` tracks the adopted **session** revision. Retain the namespace, pre-save storage revision, exact byte identity and unique operation ID before writing.
- On a lost response, retry the unchanged pending save with the same ID or call `storage.read_save_receipt(namespace, prior_revision, identity, operation_id)` after reopening. A receipt proves that write committed. Check the head separately. A missing receipt does not authorize an unconditional overwrite. Use a new operation ID for a new save. SQLite exceptions propagate.
- `reload(sub, base, reviewed: EfficientCheckpointRecord, *, discard_unsaved=False) -> int` takes the record from `storage.read(namespace)`. Preserve/export local bytes first if needed. Set the flag to True only after explicit confirmation for both reviewed versions. Adoption refreshes current views and clears Undo/Redo. A clean reload of the same checkpoint is a no-op. Other writers may advance after the final read. The next save checks the adopted revision.
- `SDK.STALE_ARTIFACT` requires fresh review for a missing checkpoint, stale handle, conflict or unconfirmed discard. `SDK.IDEMPOTENCY_CONFLICT` indicates a reused ID with a different base or content. Empty IDs yield `SDK.INVALID_ARGUMENT`. Storage byte limits yield `SDK.RESOURCE_LIMIT`. Close the session and storage separately.

[Runnable conflict and recovery test](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#stored-project-sync)

## Conversion worker v1 · branch preview

Run `python -m ostf_sdk.conversion_worker` on binary pipes to exchange DAWproject notes or export selected vocal tracks. The installed package includes `conversion_example.cpp` and `python -m ostf_sdk.conversion_demo CLIENT`. [Protocol, prerequisites and replay](../../examples/sdk/conversion-host/README.md#wire). This interface is absent from the published 1.1.28 package.
