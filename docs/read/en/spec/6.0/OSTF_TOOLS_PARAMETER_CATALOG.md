# OSTF Tools parameter catalog

[![English](../../../../images/nav/lang-en.svg)](OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)



**Development draft.** Catalog revision 1 describes a host's authorized view of one loaded plug-in instance. It is an optional runtime exchange alongside the [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) and [Project Sync](OSTF_TOOLS_PROJECT_SYNC.md). Its revision is independent of the Core and OSTFP versions. Existing Tool discovery and edit requests keep their existing contracts.

## Identity and capabilities

The native adapter scope is VST3, CLAP and Audio Units (AU). AAX is outside the adapter specification and conformance scope. A Production Session can retain an existing `aax` device format identifier as saved project data. Hosts advertise only operations they can perform on an authorized loaded instance.

| Field | Meaning |
|---|---|
| `revision` | Catalog contract revision. This draft accepts 1. |
| `projectId`, `instanceId` | The current open project and its loaded plug-in instance. The host controls their scope. |
| `projectRevision`, `catalogRevision` | Positive safe integers. The host changes the project revision on committed edits and the catalog revision when its description or capability mapping changes. A client must re-read and validate against the current grant before proposing a write. |
| `plugin.format`, `plugin.pluginId` | Opaque format and product identifiers. Parameter IDs are opaque strings unique within this catalog. |
| `parameters[].id`, `name`, `description` | Stable parameter ID within its catalog, display name and optional description. Human-readable labels can change independently of IDs. |
| `parameters[].semantic` | Optional `id` and `source`. The source is `vendor`, `adapter` or `host`. The source describes the origin of the claim. Omission represents unknown semantics. A shared semantic ID alone does not establish equivalent sound or authorize substitution. |
| `parameters[].access` | Four independent boolean flags for this view, `read`, `write`, `automate` and `modulate`. A read grant requires a current value. A view without the read grant omits the value. The host computes effective access from current grants and implemented operations. |

The reference pipe advertises a JSON Schema for `read-catalog`. The same schema appears as the MCP tool `ostf_read_catalog` output schema. Clients can distinguish a visible catalog, `{"catalog":null}` for an unavailable instance, and a transport error. The schema describes the reply structure. Use the SDK parser to check value bounds, unique IDs and choice membership before preparing a proposal.

The reference pipe and MCP also publish reply schemas for immediate Preview, Apply, receipt lookup and Undo. `checked` describes a successful Preview. `applied` carries the committed project revision and verified value. `sync: "pending"` means the edit has committed and publication to Project Sync is pending.

The reference pipe and MCP advertise a reply schema for instance discovery. The list contains each visible instance ID, native format and plug-in ID. An empty list is a successful reply. The external checker also accepts earlier hosts that omit this schema.

Before the reference replay asks for an edit, it checks each catalog against the discovered instance ID, native format and plug-in ID. For the two-device fixture, both opening catalogs must describe the same project and project revision.

The Python and JavaScript reference hosts use the same reply schemas. The external checker accepts `--require-reply-schemas` to compare the advertised definitions and validate the actual replies.

## Values and conversion

| Parameter type | Value and domain |
|---|---|
| `number` | A finite number with finite inclusive `minimum` and `maximum` and a nonempty `unit`. The interval width must be finite. A fixed value may have equal minimum and maximum. |
| `boolean` | JSON `true` or `false`. |
| `choice` | One of the declared string IDs in `choices`. Each entry has an `id` and a display `label`. Duplicate labels are allowed and duplicate IDs are rejected. |

A numeric parameter may declare `conversion` with `kind: "linear"`, `nativeUnit`, `nativeMinimum` and `nativeMaximum`. The native endpoints must increase with finite width. They map to the increasing published interval `[minimum, maximum]`. For an interior native value, use its fraction along the native interval to find the same fraction along the published interval. Omission advertises only the exposed value domain. An adapter can expose an explicit subset of a native range. It supplies the actual conversion and checks native precision, bounds and current state when applying an edit.

The parser accepts at most 65,536 UTF-8 bytes and rejects duplicate JSON keys, duplicate IDs, unknown fields, invalid revisions and values that disagree with the declared type or grant. An empty parameter array is valid. Catalog data describes available operations. The host still checks authorization and freshness and reports the result of a native action.

The TypeScript and Python SDKs decode numeric, boolean and choice descriptors. The Windows reference compares catalogs for one live VST3 gain and one live CLAP gain. Both report percent in the shared domain. In the adapters, VST3 uses normalized values and CLAP uses linear gain ratios. This gain comparison exercises immediate numeric edits. [Reproduce the live gain catalog](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

The shared Python reference host can apply and undo Boolean and choice edits. The native adapter translates values, so the client sends a JSON Boolean or the catalog choice ID without a unit. Windows VST3 and CLAP fixtures exercise both types through the JSON pipe dispatcher, including readback, receipt retries and Undo.

The AUv3 reference can exercise the same two discrete edit types by mapping known gain values in its adapter. Run the AU parameter-tree checker with `--discrete` and the compiled probe. The replay measures both instances, verifies Undo, and restores the edited state into a fresh instance.

The saved reference replays Boolean and choice edits with two instances of the same plug-in product. The host saves the edited device state in OSTFP, publishes the typed values through Project Sync, and reopens both devices on fresh instances. Undo restores the original OSTFP bytes. The second device, Score and source WAV retain their original bytes throughout the edit.

The saved reference also commits a peer-device edit from a second host while the first host is awaiting confirmation. The first proposal becomes stale and leaves no receipt or native write. After explicit reconciliation, the winning OSTFP and typed Project Sync view agree. An Undo with an old revision leaves the winning archive intact.

The reference also checks a conflict after a typed write reaches the live plug-in. If a second host saves first, the original host restores the exact prior plug-in state and keeps its current Project Sync view. The losing edit has no Apply receipt or usable Undo. Explicit reconciliation then loads the saved winner.

The reference simulates a plug-in adapter reporting failure after loading the saved state. The host restores the previous live state and keeps its published revision. A successful retry loads the saved state and publishes one new revision.

If a second save overtakes a typed checkpoint during native restore, the reference host restores its previous live state and keeps the current Project Sync revision. Reopen loads the latest saved archive and publishes the restored typed values in a fresh session.

If both native restore and its rollback fail, the reference closes the affected project session. Existing catalog and edit clients lose access, and existing Project Sync subscriptions can no longer read it. A new session can load the last committed OSTFP.

After the session closes, a previously attached JSON-pipe client receives an empty instance list, a null catalog, and denied replies for preview, Apply, receipt lookup and Undo. These replies use the existing published output schemas.

A failed saved Apply or Undo can leave a staged native change. If the native device cannot be rolled back, the reference host returns reopen-required, closes client and Project Sync access, and lets a new session load the last committed OSTFP.

Revoking a client's write grant after native staging can also require rollback. The same session closure and reopen-required reply apply if that rollback fails.

The saved MCP replay restarts the host process after an interrupted Apply that cannot roll back. The reopened session reads the last committed OSTFP, finds no success receipt for the interrupted write, and rejects proposals addressed to the closed session. A proposal created for the reopened session can save and Undo against the same committed archive.

An interrupted Undo has its own durable receipt identity. When Undo never commits, the reopened host retains the preceding Apply and its saved checkpoint. The Apply receipt remains in storage, while both request IDs from the closed MCP session are absent from the new connection.

A saved Apply can be overtaken before its reply arrives. The MCP reference preserves the exact durable receipts for both saves. If rollback of the stale live device also fails, the client must reopen. The older Apply cannot Undo over the newer checkpoint.

When recovery requires reopening the project and native rollback succeeds, the reference retains the last published catalog and refuses new writes and previews on every instance in that project. The client can reopen to read the latest checkpoint and build proposals against its current revision.

## Typed edit proposal reference

The TypeScript and Python SDKs expose the reference checks for immediate and block-scoped proposals. They accept a decoded request and the current authorized catalog. They return a decision before native dispatch. [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

The optional draft operation `set-typed-plugin-parameter` on `plugin-parameter` uses proposal envelope revision 1. Its input contains `projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, and `after`. Numeric inputs also carry the exact exposed `unit`. Boolean and choice inputs omit `unit`. The existing `set-plugin-parameter` operation retains its original payload.

The reference checks the envelope and input, the target IDs, current read and write grants, and both revisions in that order. An unlisted or inaccessible ID yields `denied`. It then validates both values against the described domain, compares `before` with the current value and reports `unchanged` for an equal pair. A `checked` result means the input passed these checks. Apply still requires confirmation and an adapter-side compare-and-set that checks current native state before committing.

The CLAP signal switch fixture explicitly maps its known native values 0 and 1 to JSON Booleans. A two-value range alone carries no semantic claim. The fixture compares edited and restored audio and reopens the saved switch in a fresh instance. [Boolean replay](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

For an enumerated parameter, the adapter maps each advertised choice ID to the native value. Keep these IDs independent of the display labels and their order. The CLAP reference uses three distinct gains and checks the native labels and values before accepting proposals. [Choice replay](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

### Routing edits to multiple instances

The reference project session lists only instances visible to the client. A client routes a typed proposal by the opaque instance ID and the host verifies that the request names the same instance. Both native formats share one project revision. An edit or Undo advances that revision and invalidates old proposals for either device. Undo uses the host's recorded edit and rechecks the current read and write grant. The reference supports immediate numeric edits for local clients. [Two-instance example](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

A local client handle limits both discovery and parameter access. Receipt recovery is scoped to the client and target instance. A client Undo request may only refer to that client's own latest eligible edit, and it still requires the current grant. Closing a handle removes its receipts and access. Other clients keep the same project and revision. The trusted host can still manage its own Undo history.

When the trusted host binds a multi-device client to a Project Sync subscription, the host selects its authorized view and device grants together. Replacing, ending or closing the subscription revokes the old handle. A fresh handle starts with a separate receipt scope. Unrelated subscriptions and their grants remain available.

In the synchronized in-process reference, a new Apply or Undo publishes its committed revision on the serialized control path. Receipt replay and refused edits leave publication unchanged. A failed view capture returns an applied result with publication pending. The host retries the view before a further confirmed edit may commit.

The Windows shared-checkpoint reference stages one device state per Apply, preserves the companion device state and publishes the saved view. The latest Undo restores the exact preceding archive. Reopening restores both devices and starts a fresh sync revision while retaining the durable save baseline. [Shared OSTFP checkpoint](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

For identical products on a chain, a saved route resolves the channel and device IDs before checking the format and product ID. Those product fields confirm compatibility for restore and do not identify a particular saved device. [Same-product restore](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

The shared saved reference reloads a single external successor checkpoint on the serialized control path. It validates all device bindings, restores all live states and rechecks the checkpoint before publishing. If restore fails, it rolls back the live states and retains the prior view. If rollback cannot be confirmed, it closes the subscriptions and requires reopen. [Multi-device reload example](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

A writer that saves while the device states are being restored supersedes the open host's prepared checkpoint. The host rolls back the staged live values and issues no notice for the overtaken archive. When multiple storage revisions were missed, reopen the latest checkpoint under a fresh Project Sync identity.

When rollback fails, the closed reference session rejects catalog reads and proposal receipt recovery as well as new edits. This applies to all clients of that session, including trusted local routes. The next valid session opens the current durable checkpoint.

## Cross-format immediate edit profile

This optional development profile uses catalog revision 1 and the existing typed proposal. It applies to a host that can inspect and control a loaded instrument or effect through its native adapter. The host adapter maps native identity, values, flags and readback into the shared contract. The plug-in may expose its usual native controls. Hosting a plug-in and offering the common edit are separate capabilities.

A host offering this profile must advertise the typed operation before accepting an edit. It must publish only instances visible to the connection and omit current values without a read grant. Preview must leave native state and project revision intact. On confirmed Apply the host must recheck the grant, target, revisions and current value at dispatch. It must report success only after verifying the native result in the advertised value domain and recording the commit. If the adapter cannot represent the requested value exactly in that domain, the host must reject the edit under this profile.

The committed project revision must be visible from both devices in the same session. A connection retry with the same request ID and content must recover the original receipt without a second write. A changed request under that ID must be refused. Undo must verify the current revision and grant, restore the recorded value, and leave the other device unchanged. The host is responsible for its edit and Undo history. Automation, persistence after restart and sample-accurate audio behavior require separate evidence.

For a conformance run, use two visible devices and replay discovery, preview, Apply, receipt recovery, stale and cross-target rejection, and Undo for each device. Record the host build, platform, each native format and the controls exercised. A protocol replay establishes client-visible behavior. A native claim also needs readback or measured output and confirmation that the peer device did not change. Reference replays cover VST3 and CLAP on Windows and AUv3 on macOS. Independent DAW execution remains open. [Reproduce the common test](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## Block-scoped automation proposal reference

The optional draft operation `automate-typed-plugin-parameter` uses revision 1 and target `plugin-parameter`. Its input carries the same project, instance, revisions, parameter ID, `before` and numeric `unit` as the immediate edit. Instead of `after`, it carries an opaque `blockId` and a nonempty `points` array of `{frameOffset, value}` records.

The host binds the block ID to a specific render block with its clock, frame count, and scope. The Tool supplies integer sample offsets measured from the beginning of that block. Frame 0 is the first sample frame. Offsets are strictly increasing and must be less than the host's frame count. A value takes effect at its offset and remains in effect through the next point or the end of the block. The reference checks explicit `read` and `automate` grants. The `write` and `modulate` grants remain independent.

The host uses the same target, project revision, catalog revision, and current-value checks as for an immediate edit. An unavailable or different block yields `stale-block`. A malformed point, an invalid offset or a duplicate yields `invalid-point`. Unsupported values or units yield `invalid-value`. A checked proposal still requires confirmation. A dispatching host must recheck the active grant, block identity and current state at handoff, and accept a block ID at most once for this operation in the reference. The draft covers a single playback or render block. Persistent DAW automation lanes and modulation have separate requirements. [Shared reference test](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

The Windows reference renders the same gain plan through a CLAP event list and a VST3 fixture parameter queue. Both fixtures implement step changes at the supplied offsets. A host advertises this operation for an adapter and plug-in combination with the required behavior. The native queue format alone does not establish the processor's interpolation behavior.

The saved-lane reference uses Production device targets with native parameter IDs. It evaluates persisted normalized step points in Source Ticks and resolves their sample positions with the Score tempo map. Each adapter maps the saved normalized value to the catalog unit. The example uses nearest-even integer frames and refuses collisions. The current gain derives from the explicit initial value and the points strictly before the block. Points in the half-open render interval are converted to block-relative offsets. A point at the left boundary remains a change at offset zero. The host omits a proposal when there are no changes in the block. [Saved-lane replay](../../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

For adjacent render blocks, compare the planned starting value with the gain actually held by the same processor. An event at offset zero changes the first sample only after this check. An empty native event list allows rendering to continue with the held value.

A discontinuity requires explicit host preparation. In the saved gain reference, the host derives the held value strictly before the destination, prepares the known fixture using its native parameter and captures the state. A fresh playback instance restores it before processing. A state from a different native format or a state with the wrong starting gain must be refused before rendering the seek block. The prepared state is specific to the fixture and destination. A single held parameter value does not establish the history required by a stateful processor.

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

### Negotiating a persisted insertion

The optional reference operation `insert-saved-device-automation-point` uses the same envelope revision 1 and target `saved-device-automation-point`. Its required host features are `edit-transaction` and `saved-automation-insert`. It keeps the same seven fields as the replacement operation. For insertion, `before` is JSON `null`, meaning that the requested Source Tick has no saved point. `after` is one normalized number in [0, 1]. A held value from another tick does not occupy the requested tick.

The host binds a returned proposal to its issued context, including the insertion operation, lane, tick, base revision, ZIP hash and expected absence. The confirmation path rechecks the grant for that lane and tick and saves only against the current revision and exact base bytes. At the current revision, an occupied tick yields `occupied-point`. A newer checkpoint yields `stale` at initial verification or `conflict` if it wins the conditional save. A refused or conflicting insertion leaves the active checkpoint and Undo history intact.

The reference host checks the insertion operation through TypeScript and Python request encodings and the native VST3 proposal ABI. The Windows Tool fixture advertises insertion and returns one proposal for its allowed lane and tick after receiving `before: null`. It declines a different lane or a numeric replacement context. The host independently checks actual point occupancy before staging or saving. [Insertion proposal replay](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

### Negotiating a persisted removal

The optional `remove-saved-device-automation-point` operation uses the same envelope revision 1 and target `saved-device-automation-point`. It requires `edit-transaction` and `saved-automation-remove`. The seven fields carry the reviewed normalized value as `before` and JSON `null` as `after`. A request to the Tool omits `after`, and the returned proposal includes it.

The host binds the proposal to the issued context and rechecks the grant, revision, ZIP hash and exact point value. A missing point yields `missing-point` and the last point of a lane yields `last-point`. If another writer commits during staging, conditional save returns `conflict` and preserves the winning point. A new proposal needs the winning revision, ZIP and reviewed value. Undo restores the original archive for the confirmed removal. [Native removal replay](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

### Refreshing saved point views after commit

A host using Project Sync derives the scoped point view from the committed checkpoint. The notice contains only the subscription ID and revision. A Tool reads the authorized view after invalidating its cached snapshot. Publishing the Undo checkpoint restores the prior value in the refreshed view. A failed edit adds no revision notice. If a competing edit commits, only that checkpoint generates an update.

The reference compares both SDKs on an editor displaying CLAP and a separate VST3 watcher. The editor can refresh the VST3 value in its background view while retaining the CLAP selection. After its scope narrows to the score title, it refuses late responses and notices from the former subscription. [Reference replay](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

For insertion, the reference scoped view uses `normalizedValue: null` when the requested tick is empty. That value describes point occupancy even if the lane holds a value from a previous tick. The insertion replay publishes the new point after save, `null` after Undo and the winning point after a same-tick conflict. Only committed checkpoint revisions trigger new snapshot reads. [Insertion synchronization replay](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Removal uses the same occupancy view. After a removal commits the row contains `null`, and Undo restores the point value. A rejected removal leaves the view at the last committed revision, including a concurrent winner's value. [Removal synchronization replay](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

On Windows the VST3 Project Sync ABI probe replays two seven-stage traces from each SDK with two real Tool instances. One covers save, scope narrowing and Undo. The other covers a competing save, refreshed edits and Undo. The probe compares exact view bytes and checks that stale or duplicate notices cause no extra snapshot reads. It checks the scope of the read view separately from the host's persisted-edit authorization.
