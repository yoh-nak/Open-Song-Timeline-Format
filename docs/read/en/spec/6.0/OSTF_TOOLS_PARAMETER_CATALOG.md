# OSTF Tools parameter catalog

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**Development draft.** Catalog revision 1 describes a host's authorized view of one loaded plug-in instance. It is an optional runtime exchange alongside the [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) and [Project Sync](OSTF_TOOLS_PROJECT_SYNC.md). Its revision is independent of the Core and OSTFP versions. Existing Tool discovery and edit requests keep their existing contracts.

## Identity and capabilities

| Field | Meaning |
|---|---|
| `revision` | Catalog contract revision. This draft accepts 1. |
| `projectId`, `instanceId` | The current open project and its loaded plug-in instance. The host controls their scope. |
| `projectRevision`, `catalogRevision` | Positive safe integers. The host changes the project revision on committed edits and the catalog revision when its description or capability mapping changes. A client must re-read and validate against the current grant before proposing a write. |
| `plugin.format`, `plugin.pluginId` | Opaque format and product identifiers. Parameter IDs are opaque strings unique within this catalog. |
| `parameters[].id`, `name`, `description` | Stable parameter ID within its catalog, display name and optional description. Human-readable labels can change independently of IDs. |
| `parameters[].semantic` | Optional `id` and `source`. The source is `vendor`, `adapter` or `host`. The source describes the origin of the claim. Omission represents unknown semantics. A shared semantic ID alone does not establish equivalent sound or authorize substitution. |
| `parameters[].access` | Four independent boolean flags for this view, `read`, `write`, `automate` and `modulate`. A read grant requires a current value. A view without the read grant omits the value. The host computes effective access from current grants and implemented operations. |

## Values and conversion

| Parameter type | Value and domain |
|---|---|
| `number` | A finite number with finite inclusive `minimum` and `maximum` and a nonempty `unit`. The interval width must be finite. A fixed value may have equal minimum and maximum. |
| `boolean` | JSON `true` or `false`. |
| `choice` | One of the declared string IDs in `choices`. Each entry has an `id` and a display `label`. Duplicate labels are allowed and duplicate IDs are rejected. |

A numeric parameter may declare `conversion` with `kind: "linear"`, `nativeUnit`, `nativeMinimum` and `nativeMaximum`. The native endpoints must increase with finite width. They map to the increasing published interval `[minimum, maximum]`. For an interior native value, use its fraction along the native interval to find the same fraction along the published interval. Omission advertises only the exposed value domain. An adapter can expose an explicit subset of a native range. It supplies the actual conversion and checks native precision, bounds and current state when applying an edit.

The parser accepts at most 65,536 UTF-8 bytes and rejects duplicate JSON keys, duplicate IDs, unknown fields, invalid revisions and values that disagree with the declared type or grant. An empty parameter array is valid. Catalog data describes available operations. The host still checks authorization and freshness and reports the result of a native action.

The TypeScript and Python SDKs decode numeric, boolean and choice descriptors. The Windows reference compares catalogs for one live VST3 gain and one live CLAP gain. Both report percent in the shared domain. In the adapters, VST3 uses normalized values and CLAP uses linear gain ratios. The live reference applies only immediate numeric writes. [Reproduce the live gain catalog](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

[Source](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="typed-edit-proposal-reference"></a>

Use the TypeScript or Python SDK to run the same checks on the decoded proposal and current authorized catalog before dispatch. [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## Typed edit proposal reference

The optional draft operation `set-typed-plugin-parameter` on `plugin-parameter` uses proposal envelope revision 1. Its input contains `projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, and `after`. Numeric inputs also carry the exact exposed `unit`. Boolean and choice inputs omit `unit`. The existing `set-plugin-parameter` operation retains its original payload.

The reference checks the envelope and input, the target IDs, current read and write grants, and both revisions in that order. An unlisted or inaccessible ID yields `denied`. It then validates both values against the described domain, compares `before` with the current value and reports `unchanged` for an equal pair. A `checked` result means the input passed these checks. Apply still requires confirmation and an adapter-side compare-and-set that checks current native state before committing.

The CLAP signal switch fixture explicitly maps its known native values 0 and 1 to JSON Booleans. A two-value range alone carries no semantic claim. [Boolean replay](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

The adapter maps stable choice IDs to native values. Display names and presentation order are independent. [Choice replay](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="routing-edits-to-multiple-instances"></a>
### Routing edits to multiple instances

The reference host lists visible instances and checks the proposal against the selected instance ID. Both formats share the project revision. Undo rechecks the current read and write grants. [VST3 / CLAP](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Discovery and receipt recovery are scoped to each local client. A client may request Undo of its own latest eligible edit. Closing a client revokes its access while other clients keep the project and current revision.

The trusted host binds device grants to an authorized Project Sync subscription. Replacing or closing the subscription revokes the old handle. A fresh attachment has a separate receipt scope.

A new Apply or Undo publishes its revision once. Replay and rejected requests add no revision. View capture failures leave publication pending until the host retries it.

The shared-checkpoint reference saves each device independently in one project and restores the exact preceding ZIP on Undo. [OSTFP](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

Saved routes resolve the channel and device IDs before checking the plug-in format and product ID. Two instances of the same product can have different states.

On external reload the host validates all bindings and restores all devices before publication. A failed restore rolls back live devices and retains the previous view. [OSTFP](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

If a newer checkpoint replaces the one being restored, the host rolls back without publishing the older view. Reopen uses the latest saved revision.

If rollback fails, the closed reference session rejects discovery, reads, edits and historical receipt recovery. Reopen starts from the durable checkpoint.

<a id="block-scoped-automation-proposal-reference"></a>

## Block-scoped automation proposal reference

`automate-typed-plugin-parameter` · `plugin-parameter` · `blockId` · `points[{frameOffset, value}]`

The host binds the ID to one render block and its clock and scope. Offsets are sample-frame integers starting at zero, strictly increasing and less than the block length. A point remains active until the next point or the end of the block. The host checks read and automate privileges, current value, revisions and block identity, and rechecks before confirmed dispatch. [Reference test](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## Replace a saved device automation point

Pass the exact archive identity, lane ID, existing integer Source Tick and normalized value in [0, 1]. The writer changes one numeric step point and the Production digest. Other Production tokens, Score, state and asset bytes are preserved. [Replay](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

The development SDK can also insert one normalized point at an empty Source Tick in the same lane shape. An occupied tick is rejected and the host retains the base ZIP for Undo. [SDK API](../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

Removal stages one existing point and preserves the lane. The lane must retain at least one point. A position before the new first point of a device lane has an unresolved baseline. [SDK API](../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>

### Negotiating a persisted edit

`edit-saved-device-automation-point` · `saved-device-automation-point` · `edit-transaction` · `saved-automation-edit`

`projectId`, `baseRevision`, `baseSha256`, `laneId`, `atTick`, `before`, `after`

Both SDKs encode the same saved edit. The host checks the permitted lane and tick, revision, archive digest and previous value. Confirmation rechecks the grant and saves conditionally. A competing save wins without issuing an Undo receipt to the losing proposal.

Insertion uses `insert-saved-device-automation-point`, the same target, and the features `edit-transaction` and `saved-automation-insert`. Its `before` is JSON `null` for an unoccupied tick. The host verifies the reviewed ZIP and refuses a concurrent or already-occupied insertion. [Example](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

The Windows reference Tool also returns scoped insertion proposals through the native VST3 interface. The host checks that the tick is still empty before saving.

Removal uses `remove-saved-device-automation-point` and the `saved-automation-remove` feature. The proposal supplies the reviewed numeric `before` and JSON `null` as `after`. The host checks the revision and point before save. [Replay](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### Refreshing saved point views after commit

Both SDK hosts derive scoped points from committed SQLite checkpoints. Edit and Undo notify revisions 2 and 3. Preview, denial and stale rejection issue no notice. A competing save issues one notice for the winning checkpoint. Narrowing the editor's scope invalidates previous responses. [Sync saved automation after commit](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

On Windows append the two Sync probe paths to the edit command. Two VST3 Tool instances replay each SDK's seven stages and compare the exact views, late replies and revoked subscriptions.

<a id="vst3-proposal-round-trip"></a>

#### VST3 proposal round trip

The host sends the six selection fields through the proposal ABI. The fixture returns the proposal with an added value. Both SDKs and the native reply produce the same bytes. The host verifies the context, handles authorization and commits the accepted edit. [Request a saved point edit from VST3](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

A competing CLAP save advances the revision. A fresh native VST3 proposal preserves that save. Undo returns the exact ZIP for the CLAP save while advancing the revision again. The earlier proposal remains stale, even with the same digest.

The Windows probe also replays the seven-stage competing-save trace in two VST3 Tool instances. Revisions 2 through 5 refresh the view. The conflict and stale retry cause no snapshot reads.

The insertion view uses `normalizedValue: null` to show that the requested tick has no saved point. Committed insertion, Undo and the winning competing save publish their own values. [Replay](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)
