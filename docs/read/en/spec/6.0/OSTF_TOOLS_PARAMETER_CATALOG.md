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

## Linear ramps in an issued block

The optional revision 1 operation `ramp-typed-plugin-parameter` uses target `plugin-parameter` and the host feature `offline-linear-render`. Negotiate it separately from steps so the host can advertise the interpolation it can guarantee for the selected instance. The host supplies the block and lists eligible numeric parameter IDs in `linearParameterIds`. The catalog still requires `read` and `automate` for that parameter. A missing grant returns `denied`.

The input uses the same IDs, revisions, `before`, `unit` and `blockId` as the step proposal. Each point has `frameOffset`, `value` and `durationFrames`. A ramp starts at the value held at `frameOffset` and reaches `value` at `frameOffset + durationFrames`. Offsets are in the issued block and durations are whole sample frames from 1 through `frameCount`. Ramps in one request are ordered and their intervals may touch at an endpoint. An invalid point, duration or overlap returns `invalid-point`. A host offers ramps that cross the boundary only when its adapter can carry the active ramp into a following block.

For example, a 512-frame block can start a ramp at frame 508 to 25 percent with duration 8, reaching the target in the following block. The AUv3 fixture rechecks the grant after confirmation and consumes the block on dispatch. This offline render leaves saved automation and the Undo stack untouched. Existing step points keep their two-field shape. This draft adds a runtime operation without changing the published file format. [Reference fixture](../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

The AUv3 reference adapter reserves the interval through the scheduled end when a ramp extends into a following block. It refuses new scheduled steps or ramps on that parameter before the end, including when they come from another request. A new event at the end is eligible. The adapter checks the whole batch before native scheduling. The SDK's single-request validation does not track the adapter's render position or pending events.

### Reference timed offer discovery

A local host may opt a connection into `read-timed-offer` (`ostf_read_timed_offer` in MCP) with an `instanceId` argument. The reply contains `offer` with the operation, target, proposal revision, required host features, project and instance IDs, current project and catalog revisions, permitted parameter IDs, and point limit. Its `block` includes the opaque ID, frame count and sample rate. The host issues the block and withdraws it when the render scope changes. For example, a client can discover that lead gain allows two linear ramp points in a 512-frame block at 48000 Hz. The reference binds successful discovery to one connection and returns `{"offer":null}` when no authorized block is available, including after expiration or dispatch. Reading an offer leaves native processing and the saved project untouched.

The same connection can pass an `instanceId` and a proposal JSON string to `preview-timed-render` and `render-timed` (`ostf_preview_timed_render` and `ostf_render_timed` in MCP). The host rechecks the offer identity, client and parameter grants, and proposal after confirmation. An authorized render consumes the offer immediately before dispatch and returns bounded PCM from the reference processor. The same proposal from a different connection is denied. Resending a consumed offer returns `stale-block`. Cancellation observed before dispatch leaves the offer available while its original scope is still valid. The existing immediate edit and Undo operations keep their behavior and compatibility.

The offer and a successful render both carry `audioFormat` with `sampleRate` in Hz, `frameCount`, `channelCount` and `layout`. The flat `samples` array contains finite PCM numbers. With `planar`, the index is `channel * frameCount + frame`. With `interleaved`, it is `frame * channelCount + channel`. Indices start at zero. For the stereo CLAP fixture the samples are planar, so four samples from channel 0 precede four from channel 1. Successful results preserve the adapter's sample order. If the adapter returns an invalid sample count or a nonnumeric or nonfinite sample, the host reports `invalid-render-result` without publishing PCM. The offer remains consumed after dispatch.

For the timing methods, the reference pipe's `describe` and MCP's `tools/list` publish the same `outputSchema`. Clients can validate the shape of offers, decisions, and PCM results using those schemas. The host also enforces relationships that depend on live state or on multiple fields, including sample count, grant freshness, and one-time dispatch.

### PCM that exceeds the inline limit

When a timed result exceeds the inline limit, `render-timed` retains its PCM and returns `audioArtifact` in place of `samples`. The existing `audioFormat` still describes the sample ordering. The descriptor gives an opaque ID, `encoding: "f64le"`, byte length, SHA-256 digest, maximum chunk size and lifetime in seconds. The bytes are little-endian IEEE 754 binary64 samples without a container header. For example, a 48000-frame stereo block occupies 768000 bytes.

The same connection can use `read-timed-audio` or `ostf_read_timed_audio` with `instanceId`, `artifactId`, `byteOffset` and `byteLength`. Successful reads return the requested bytes as `dataBase64` together with the offset and length. Clients can repeat a range read, concatenate the ranges, and verify the SHA-256 digest of the result. The reference allows one retained snapshot per connection, up to 4 MiB, with a 60-second lifetime and chunks up to 16 KiB. A newly retained snapshot replaces the previous one. A closed connection, expired snapshot, or dropped parameter grant yields `not-found`. A read never repeats the render. Offers exceeding the reference PCM capacity are refused before confirmation.

If the completed render response is lost, the same connection can call `read-timed-audio-result` or `ostf_read_timed_audio_result` with the original `instanceId` and `blockId`. Hosts issue distinct block IDs within a connection. The reply is the retained render descriptor, or `not-found` when it is unavailable. The same grant and lifetime checks apply to descriptor recovery and byte reads. Cancellation after the snapshot has been retained can suppress the original reply while leaving the descriptor available. Cancellation before native dispatch does not create a snapshot.

## Editing a persisted device step point

The package staging API identifies one stored point by the exact archive identity, lane ID and existing Source Tick. Its value is normalized in the Production device domain [0, 1]. The stage updates the point's value and the Manifest's Production digest. The Score, native state, other lanes and remaining Production tokens are preserved. A confirmed host transaction can install the staged archive and retain the original ZIP for Undo. The block proposal remains scoped to a render block. [Save and Undo replay](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

The SDK also stages insertion of one normalized numeric point at an unoccupied Source Tick in the same lane shape. It preserves the existing points, inserts in tick order, and returns `SDK.INVALID_ARGUMENT` for an occupied tick. Conditional save and exact-archive Undo use the same host transaction. [Insertion example](../../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

The removal stage takes the same archive identity, lane and an existing Source Tick. It preserves the neighboring points and the lane. The lane must retain at least one point. With a preceding point, the empty tick reports its held value. Before the new first point of a device lane it reports an unresolved baseline. The host can Undo by restoring the pinned archive. [Removal example](../../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

### Negotiating a persisted edit

The optional reference operation `edit-saved-device-automation-point` uses envelope revision 1, target `saved-device-automation-point` and host features `edit-transaction` and `saved-automation-edit`. The input has seven fields.

| Field | Meaning |
|---|---|
| `projectId` | The host's opaque ID for this project. |
| `baseRevision` | Positive decimal revision string emitted by the reference host. |
| `baseSha256` | Lowercase SHA-256 of the base archive bytes. |
| `laneId`, `atTick` | The persisted lane and an existing integer Source Tick. |
| `before`, `after` | Current and proposed normalized values in [0, 1]. |

The host verifies the saved edit grant for the lane and tick, compares the active revision, archive identity and point value, and stages against those exact bytes. On confirmation it checks the grant again and installs the candidate only if the revision still matches. A preview, unchanged value, denial or stale request leaves the active checkpoint unchanged. Undo requires a committed save receipt and restores the original archive only while the saved revision is still active. The reference uses SQLite for this conditional save.

#### VST3 proposal round trip

The Windows profile fixture advertises the persisted operation in its discovery descriptor. The host uses the existing Tool proposal ABI to send the six context fields without `after`. The Tool returns the proposal envelope and all seven input fields. The host compares the returned envelope and context fields with its request before checking the active grant, revision and archive identity. A Tool may decline a selection. The fixture halves the value of its selected test point and never commits the result. [Native proposal replay](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

After a conflicting save or an Undo, the host must use the current revision, archive identity and point value to request a fresh proposal. Restoring the same archive bytes keeps that archive identity but advances the host revision. A proposal issued for the earlier revision remains stale. The reference rebases a VST3 edit onto a committed CLAP point change and preserves that other lane when applying or undoing the VST3 edit.

The Windows probe also replays the seven-stage competing-save trace in two VST3 Tool instances. Revisions 2 through 5 refresh the view. The conflict and stale retry cause no snapshot reads.

### Negotiating a persisted insertion

The optional reference operation `insert-saved-device-automation-point` uses the same envelope revision 1 and target `saved-device-automation-point`. Its required host features are `edit-transaction` and `saved-automation-insert`. It keeps the same seven fields as the replacement operation. For insertion, `before` is JSON `null`, meaning that the requested Source Tick has no saved point. `after` is one normalized number in [0, 1]. A held value from another tick does not occupy the requested tick.

The host binds a returned proposal to its issued context, including the insertion operation, lane, tick, base revision, ZIP hash and expected absence. The confirmation path rechecks the grant for that lane and tick and saves only against the current revision and exact base bytes. At the current revision, an occupied tick yields `occupied-point`. A newer checkpoint yields `stale` at initial verification or `conflict` if it wins the conditional save. A refused or conflicting insertion leaves the active checkpoint and Undo history intact.

The reference host checks the insertion operation through TypeScript and Python request encodings and the native VST3 proposal ABI. The Windows Tool fixture advertises insertion and returns one proposal for its allowed lane and tick after receiving `before: null`. It declines a different lane or a numeric replacement context. The host independently checks actual point occupancy before staging or saving. [Insertion proposal replay](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

### Negotiating a persisted removal

The optional `remove-saved-device-automation-point` operation uses the same envelope revision 1 and target `saved-device-automation-point`. It requires `edit-transaction` and `saved-automation-remove`. The seven fields carry the reviewed normalized value as `before` and JSON `null` as `after`. A request to the Tool omits `after`, and the returned proposal includes it.

The host binds the proposal to the issued context and rechecks the grant, revision, ZIP hash and exact point value. A missing point yields `missing-point` and the last point of a lane yields `last-point`. If another writer commits during staging, conditional save returns `conflict` and preserves the winning point. A new proposal needs the winning revision, ZIP and reviewed value. Undo restores the original archive for the confirmed removal. [Native removal replay](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### Refreshing saved point views after commit

Both SDK hosts derive scoped points from committed SQLite checkpoints. Edit and Undo notify revisions 2 and 3. Preview, denial and stale rejection issue no notice. A competing save issues one notice for the winning checkpoint. Narrowing the editor's scope invalidates previous responses. [Sync saved automation after commit](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

On Windows append the two Sync probe paths to the edit command. Two VST3 Tool instances replay each SDK's seven stages and compare the exact views, late replies and revoked subscriptions.

For insertion, the reference scoped view uses `normalizedValue: null` when the requested tick is empty. That value describes point occupancy even if the lane holds a value from a previous tick. The insertion replay publishes the new point after save, `null` after Undo and the winning point after a same-tick conflict. Only committed checkpoint revisions trigger new snapshot reads. [Insertion synchronization replay](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Removal uses the same occupancy view. After a removal commits the row contains `null`, and Undo restores the point value. A rejected removal leaves the view at the last committed revision, including a concurrent winner's value. [Removal synchronization replay](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)
