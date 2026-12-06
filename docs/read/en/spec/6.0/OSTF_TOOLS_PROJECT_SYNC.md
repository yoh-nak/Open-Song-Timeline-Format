# OSTF Tools project synchronization

[![English](../../../../images/nav/lang-en.svg)](OSTF_TOOLS_PROJECT_SYNC.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

**Development specification.** Project Sync revision 1 is an optional runtime capability alongside the [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md). Both host and Tool must support it before advertising synchronized operation. It defines a transport-neutral contract. The optional VST3 binding below uses a separate interface. Core, OSTFP and Plugin Context file formats are unchanged.

## Update every open Tool

The DAW owns the current project state. When it accepts an edit into the project, it must announce the new state to every active Project Sync subscription for that open project, including the originating Tool and Tools whose windows or selections do not include the changed material. The DAW must publish only after the whole edit is committed. Writing a project file to disk is unnecessary for notifying an accepted in-memory edit.

Tools must automatically refresh the complete project view that each is authorized to read. That view includes data used in the background, such as harmony used by a velocity editor, even when its window shows only selected Notes. The user's view, selection and editable scope remain unchanged by the notification. A Tool with a smaller granted read scope receives an update signal and refreshes that scope. The signal grants no additional read or edit permissions.

```mermaid
flowchart LR
  a["Tool A · edit harmony"] --> commit["DAW · commit project revision 42"]
  commit --> an["Tool A · refresh its view"]
  commit --> bn["Tool B · refresh authorized background data"]
  bn --> view["Tool B · keep selected notes on screen"]
```

## Runtime messages

The host assigns an opaque subscription ID to one Tool instance, one open project instance and one read grant. A new project open or changed read grant requires a new subscription. A song ID or filename cannot substitute for an open instance ID. The synchronization revision is a positive safe integer allocated by the host for the open instance. It increases by one for each committed update, including Undo or Redo, and never rolls back with the data. Before the revision range is exhausted, the host closes the revision domain and establishes a new open instance ID and subscriptions. This number is separate from the protocol revision and does not require a saved Core revision field.

| Exchange | Required data and behavior |
|---|---|
| Subscribe | Establish the grant and capture its initial snapshot atomically with registration, so a concurrent commit cannot be missed. |
| Project update | Send the subscription ID and new project revision. The notification invalidates the previously read view and carries no changed data or object IDs. |
| Read current snapshot | The Tool supplies its subscription ID and the minimum revision it has learned. The host returns a complete, consistent authorized view for that revision or a newer one, or signals that the request must be retried or the subscription has ended. |
| Close | Invalidate the subscription on Tool close, project close or read grant change. Ignore late messages; reacquire a snapshot under a new subscription to reconnect. |

The notice below identifies a committed revision, not the data itself. A transport must preserve the association between each view and its subscription and revision. Large views may be read in parts only from one pinned snapshot. There is no requirement to fit the project into the existing proposal buffer.

```json
{"subscriptionId":"sub.velocity","projectRevision":42}
```

## Ordering and pending proposals

1. The host may coalesce notices to the newest revision, but must deliver the latest revision even when the Tool is open in the background. The Tool marks its cached view stale when a newer revision arrives, schedules a refresh without waiting for UI focus, and ignores duplicate or older revisions. Even if intermediate notices are skipped, a complete snapshot repairs the cache. If the connection breaks, suspend project-dependent work until the view is refreshed.
2. Replace the old shared view atomically after receiving a complete authorized snapshot at least as new as the highest noticed revision. Discard an older or wrong-subscription snapshot. Resolve retained selections using stable IDs and clear or flag selections whose objects no longer exist. Tool-local controls and unpublished drafts may be kept.
3. Any pending proposal based on an older revision becomes stale, even if its own selection was unaffected. The host checks the exact project instance and revision at commit. A Tool may recompute only from the refreshed view under the existing edit confirmation rules. Refresh alone never applies a pending proposal.
4. Notify an accepted edit from a Tool, the DAW, or another source regardless of the displayed track. Undo and Redo follow the same path with new revisions. Previews, declines, rejected proposals, no-op edits and an unchanged save do not advance the revision or trigger an update. Serialize delivery on the host control path, outside the audio callback and after releasing edit locks.

### Using the SDK in the Tool

Create a ProjectSyncClient from the initial authorized snapshot. Feed it notices on the control path. When it reports a pending read, request the subscription and minimum revision that it supplies. Pass the completed reply back to the client. A newer notice supersedes an outstanding read. While the view is stale or disconnected, the client exposes no current snapshot. Local UI state may keep the last display but may not use that display as fresh project data.

A duplicate notice does not create additional work. A delayed reply may complete a read only if it belongs to the current subscription and meets the most recently observed revision. Create a new client after reconnecting with a new subscription and its initial snapshot. The SDK does not schedule I/O, handle timeouts, or replace the host's final edit revision check.

The TypeScript and Python hosts can replace an active subscription on the serialized control path. The host validates the new read scope before issuing its snapshot. Successful replacement ends the old subscription and leaves the project revision unchanged. The Tool creates a new client from the returned snapshot. [Grant replacement diagram and examples](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

## VST3 binding

The experimental [C++ declarations](../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp) expose one optional interface on the live Tool component. The host discovers this interface separately from editing support and provides a read-only source bound to a single subscription. Closing or revoking the subscription invalidates the source. The Tool replaces its source and drops all old snapshots when the host attaches a new source. A null source detaches.

Only the host control path calls attach and change notification. The Tool records the highest received revision and schedules capture after the callback returns, without waiting for UI focus. On attach it schedules an initial capture from revision 1 or newer. On success the source hands out a reference to an immutable UTF-8 JSON view, valid for multiple bounded reads at that same revision. The subscriber must discard the view if the subscription changes. The shape of the authorized view belongs to the read grant, and a whole-Score grant returns the original committed Core JSON bytes.

Attach success retains the non-null source. Detach releases it and must work even when the project closes. Capture success returns one owned view reference; retry or failure returns null. The host rejects capture on a revoked source. Each view reports a positive safe revision and a safe byte length. It must copy the entire requested span or fail without writing. Callers check lengths and reject oversized or incomplete views. The host associates queued notices with the current attachment and drops notices for an earlier attachment before invoking the Tool. The host serializes lifecycle, notifications and snapshot acquisition; neither side invokes this contract in the audio callback or lets exceptions cross the ABI. The host must detach before releasing its component.

## Implementation and conformance

Test two open Tools on the same project, plus a Tool on a different open project. With one Tool showing harmony and the other showing Notes, commit a scale edit. Verify the second Tool can read the updated harmony in its background view while keeping its selection. Also exercise Undo, a pending stale edit, coalesced and delayed messages, reconnect, and a narrow read grant. Verify that the unrelated project receives no notice and the narrow grant yields no additional data.

The TypeScript and Python SDKs provide an in-process Project Sync host. The DAW supplies immutable views per authorized scope, serializes the host calls and polls notices on its control path. A notice stays available until the subscriber advances its revision. The host does not commit the DAW edit or schedule the poll. The reference examples use the same scale edit and Undo in both SDKs. A Windows reference test loads two instances of the same native test VST3 and checks that both read the edited and undone views after control-path notification. This is an experimental binding. Independent DAW interoperability remains open.

### Read views from a saved edit and Undo

Use the [native build commands](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding) to build the Windows test, proposal loader and VST3 fixture. Build the TypeScript SDK, then run:

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

The reference host reads the selected harmony from Core and asks the VST3 fixture for an OSTF scale addition through the shared proposal interface. It applies that proposal and saves the Core score to SQLite. It opens that checkpoint through a separate connection, narrows one Tool to its selected note, and uses Undo to restore and save the original bytes. Two instances of the same VST3 module receive the resulting projections through the draft Project Sync binding. The proposal loader and synchronization test use separate instances.

Add `--ostfp` to run the same test with the [two-sends project](../../../../../examples/sdk/mixer-sends/two-sends.ostfp). The SDK updates the Score SHA-256 in the Manifest and Production Session, then updates the Production Session SHA-256 in the Manifest. The recording bytes, asset binding, audio region and mixer settings are preserved. Undo restores the complete OSTFP ZIP byte for byte. The VST3 instances receive only the authorized Score views.

Append a Python executable after `--ostfp` to run the Python reference host as well:

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

The Python host queries the same VST3 module and opens a separate SQLite database. The checker compares the requests, returned proposal bytes and the exact bytes of each saved archive member across both hosts. The Python and JavaScript hosts each restore the original ZIP in their own database on Undo. The native Project Sync run uses the JavaScript host's reloaded views.

The OSTFP run also exercises a competing SQLite writer. A Save after the other write fails and leaves the current artifact and saved revision unchanged in the first host. A repeated Save adds no notice. An in-memory Undo publishes one new revision as usual. A stale Save of that Undo leaves the other writer's package intact.

```mermaid
sequenceDiagram
    participant Host as SDK reference host
    participant P as VST3 proposal instance
    participant Store as SQLite
    participant A as Tool A
    participant B as Tool B
    Host->>P: Request edit for the selected harmony
    P-->>Host: Scale addition proposal
    Host->>Store: Save and reload Core with the added scale
    Host-->>A: Notify revision 2, then narrow to the selected note
    Host-->>B: Notify revision 2, read the saved harmony
    Host->>Store: Undo, save and reload the original Core
    Host-->>A: Revision 3, read the same selected note
    Host-->>B: Revision 3, read the restored harmony
```

### Reload an OSTFP and carry its storage revision forward

The same `--ostfp` run reloads a title change made by another SQLite connection. The manager adopts the storage revision from that exact read only after the SDK accepts the reload. When a read returns identical bytes at a newer storage revision, the adapter adopts that revision and the project does not publish a notice. If another writer saves after the reload, the next Save detects the conflict and preserves both the local edit and the newer OSTFP.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Writer as Other writer
    Manager->>Store: Read OSTFP bytes and storage revision
    Note over Manager: If view projection fails, keep the current view and save baseline
    Note over Manager: On successful retry, adopt the revision read with the package
    Writer->>Store: Commit a newer revision
    Manager->>Store: Save using the revision accepted at reload
    Store-->>Manager: Conflict, keep the newer OSTFP
    Note over Manager: Keep the unsaved local edit
```

Give the `--ostfp` run a Python executable to repeat the reload and competing-write sequence with the Python SDK. The reference run compares every ZIP member in four snapshots, including the intervening external Save, the manager's Save, the unsaved local edit and the final external Save.

Both examples make view projection fail on the first reload. The current project revision, subscribed view and conditional-save token survive the failure. The external package stays in SQLite, and the next Save uses the revision adopted by the successful reload retry.

The JavaScript and Python runs also compare every ZIP member of the saved package, the unsaved local version and the package saved by the competing writer.

If view projection fails, the project and storage revisions stay at the previous baseline until a reload succeeds.

### Recover a Save response after reload

In the JavaScript and Python examples, SQLite commits the first Save after reload and its direct response is discarded. Before the manager checks the receipt, another connection saves a different title. The manager looks up its operation ID, expected storage revision and exact written bytes. The receipt confirms the revision of that operation. The current storage revision and the newer song title remain in SQLite. An explicit reload makes that title visible to subscribers.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Save as SQLite write connection
    participant Other as Other SQLite connection
    Manager->>Save: Save the OSTFP against the revision read at reload
    Note over Save: Commit the package and receipt together
    Save--xManager: Save response lost
    Other->>Save: Save a different title at a newer revision
    Manager->>Other: Look up operation ID, prior revision and written bytes
    Other-->>Manager: Return the original operation's revision
    Manager->>Save: Read the latest package for explicit reload
    Save-->>Manager: Return the newer package and revision
```

The same reference tests a request that never reaches SQLite. Another writer commits the identical ZIP using a different operation ID. Looking up the original operation returns no receipt, and replay against the old storage revision reports a conflict. The session retains the pending edit and emits no sync notice for either attempt. Undo restores the previous bytes as a new project revision. The existing reload guard still requires a session anchored to its saved revision.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Other as Other writer
    Manager-xStore: Save operation A never arrives
    Other->>Store: Save identical OSTFP as operation B
    Manager->>Store: Read the receipt for operation A
    Store-->>Manager: No receipt for A
    Manager->>Store: Replay operation A with the old storage revision
    Store-->>Manager: Conflict
    Note over Manager: Keep the working version pending
```

### Recover after the OSTFP manager stops

In the independent process example, the manager records the operation ID, expected storage revision, SHA-256 and byte length in SQLite, then exits either before the conditional Save or after SQLite commits but before the session receives the result. A new manager reads the original receipt separately from the current package. A later writer may change the current ZIP even when the original receipt is present. If another writer saves the exact same ZIP but the original receipt is absent, the original operation stays unconfirmed. The reopened package retains the bound WAV in both cases.

```mermaid
sequenceDiagram
    participant First as First manager
    participant Store as SQLite
    participant New as Restarted manager
    First->>Store: Record operation ID, expected revision and ZIP identity
    opt Save reaches SQLite before the process exits
        First->>Store: Commit OSTFP and receipt together
    end
    New->>Store: Look up the original operation in the journal and receipts
    Store-->>New: Original save revision or unconfirmed
    New->>Store: Read the current OSTFP
    Note over New: Open the current title and check the bound WAV
```

With `--python`, JavaScript and Python each take a turn as the interrupted writer. Independent readers in both languages agree on the original receipt, current storage revision and title, current ZIP identity and bound WAV identity across all eight cases.

[Run the recovery example](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

With `--python`, both JavaScript and Python act as the writer that stops. Separate processes in both languages compare their reports before and after another manager saves.

### Retry with the retained OSTFP

When the manager has kept the exact proposed ZIP separately, it can compare its digest and byte length to the journal and explicitly replay the original operation. It passes the original expected storage revision and operation ID. If the proposal is missing or differs from the recorded identity, the manager stops before requesting a write. Independent JavaScript and Python processes agree on all five outcomes and verify the current ZIP and bound WAV.

```mermaid
sequenceDiagram
    participant Manager as Restarted manager
    participant Store as SQLite
    Note over Manager: Verify the retained ZIP against the journal
    alt Proposal missing or identity differs
        Note over Manager: Stop before requesting a write
    else Proposal matches
        Manager->>Store: Replay the original operation and expected storage revision
        alt Prior Save has a receipt
            Store-->>Manager: Original receipt, keep the current ZIP
        else Prior revision is still current
            Store-->>Manager: New receipt, commit the retained ZIP once
        else A different Save advanced the revision
            Store-->>Manager: Conflict, keep the newer ZIP
        end
    end
```

The reference also holds two pending operations with distinct IDs, separate journal records, the same base revision and byte-identical ZIPs. It tries both replay orders. The winning operation receives the receipt. The other operation conflicts, and repeating the winning operation returns the same receipt without advancing the storage revision.

When two pending operations hold identical ZIPs, the receipt belongs to the operation that committed first. The other operation conflicts.

Identical OSTFP bytes written by another operation leave the original save unconfirmed. Undo publishes a new project revision, so the current reload guard still applies.

### Discard local edits and reload the stored OSTFP

The manager first reviews the working project revision and explicitly confirms discarding its local history. It passes that revision and the verified OSTFP from the bound storage to `discardAndReloadSaved` or `discard_and_reload_saved`. Successful replacement publishes to the existing subscriptions, clears the previous Undo and Redo history, and takes the storage token from the same read. An older project revision or a projection failure leaves the session intact. The next Save uses the adopted storage token.

```mermaid
sequenceDiagram
    participant Admin as Session manager
    participant Store as SQLite
    participant Session as OSTF SDK session
    participant Clients as Subscribed tools
    Admin->>Store: Read and verify the externally saved OSTFP
    Admin->>Admin: Confirm discarding the reviewed local revision
    Admin->>Session: Discard and reload with that project revision and the stored bytes
    Session-->>Clients: New saved revision after successful replacement
    Admin->>Store: Save a later edit against the token from the accepted read
```

The `--ostfp` example verifies stale confirmation, failed view generation, replacement when working bytes already match the saved package, cleared history and the next conditional Save in both bindings.

The Windows native probe then uses the title and selected-note snapshots taken before and after the confirmed reload. Both fixture Tools reject replies tagged with an older revision and request the new revision through their original scoped sources. The title changes while the selected-note bytes stay the same. A repeated read uses the cached view.

At the reload revision, the reference host replaces the note Tool's grant with a section grant for the same Tool instance. It drops the notice queued under the old attachment, and the old source refuses new captures. The SDK client rejects a queued snapshot from the revoked subscription. The section grant has read access and cannot change the title.

The next title edit publishes one revision to the unchanged title subscription and the replacement section subscription. Both Tools capture once. The subsequent conditional Save leaves the project revision unchanged and emits no new sync notice. Reopening the stored OSTFP produces the same title and section views as the edit.

The section Tool then detaches and reconnects to the saved OSTFP in a fresh session. The new subscription starts at revision 1. The host discards the queued revision-9 notice from the old attachment. The previous source rejects captures, and the title Tool remains on its own connection.

```mermaid
sequenceDiagram
    participant Host as Windows reference host
    participant Title as Title Tool
    participant Notes as Note Tool
    Host-->>Title: Confirmed reload revision
    Host-->>Notes: Confirmed reload revision
    Note over Title,Notes: Earlier revision replies are rejected
    Title->>Host: Read the title at the new revision
    Notes->>Host: Read the selected notes at the new revision
    Host-->>Title: Restored title
    Host-->>Notes: Same notes, new revision
    Host-->>Notes: Replace the note grant with a section grant
    Note over Host,Notes: Drop the notice queued on the revoked attachment
    Host-->>Title: Send one new revision for the next edit
    Host-->>Notes: Send the next revision to the section grant
    Note over Host,Notes: Save persists that revision without a new notice
    Host-->>Notes: Reopen the saved OSTFP and attach a new subscription at revision 1
    Note over Host,Notes: Discard the old session's queued revision-9 notice
```

The separate Node.js IPC example uses an editor and an effect with independent subscriptions. Both update on the confirmed reload and discard queued views from the old project revision. A fresh manager reopens the package saved by the subsequent edit and issues new subscriptions.

```mermaid
sequenceDiagram
    participant Editor as Editor process
    participant Manager as Session manager
    participant Effect as Effect process
    participant Reopened as New manager process
    participant Python as Python manager process
    participant Competing as Competing JavaScript manager
    Editor->>Manager: Submit a title edit
    Note over Manager: Save conflicts, then manager confirms discard and reload
    Manager-->>Editor: New revision on the existing title subscription
    Manager-->>Effect: New revision on the existing timing subscription
    Note over Editor,Effect: Drop queued views from the previous revision
    Manager->>Reopened: Next edit saved, then new manager opens the same archive
    Note over Reopened: Issue fresh subscriptions at session revision 1
    opt Optional Python manager
        Reopened-->>Python: Same saved SQLite checkpoint
        Note over Python: Check the ZIP, WAV and original Save receipt
        Competing-->>Python: Save a newer revision to the shared SQLite file
        Note over Python: Stale Save fails, manager confirms discard and reload
        Note over Python: Save a new title against the reloaded revision
        Python-->>Reopened: A fresh JavaScript manager opens the Python save
        Note over Reopened: Check the new ZIP, unchanged WAV and receipts
    end
```

[Run the independent participant example](../../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

In the local IPC example, separate editor and effect processes keep their subscriptions after reload and reject old replies. A new manager reopens the exact package after the next Save.

After reload, the Windows VST3 reference replaces the note Tool's grant with a section grant. It drops queued notices from the old attachment, and the title Tool stays on its original grant. Saving causes no additional fetch.

Reopening the saved OSTFP starts a new subscription at revision 1. The Windows host drops the previous session's queued notice and the title Tool keeps its own connection.

### Route native notices by attachment

The C++ reference host keeps one router per Tool. When it queues a notice, it stamps the revision with the current attachment token. Delivery calls the Tool only if the stamp still matches. Another Tool's stamp, a retired stamp and a notice stamped while detached are all discarded. A refused attachment change preserves the existing token. The host owns the source grants, serializes this work on the control path and detaches before releasing the Tool.

```mermaid
sequenceDiagram
    participant Queue as Host control queue
    participant A as Tool A router
    participant B as Tool B router
    Queue->>A: Deliver a notice stamped before A changed grants
    A-->>Queue: Drop the old stamp
    Queue->>A: Deliver a notice stamped for B
    A-->>Queue: Drop the other Tool's stamp
    Queue->>B: Deliver B's notice on its unchanged grant
    B-->>Queue: Forward to Tool B
```

The audio-bearing OSTFP test also attaches a third VST3 Tool to a separate OSTFP session. Both sessions reach revision 3. The host mixes valid, delayed, duplicate and foreign notices. Each active Tool captures its own revision 3 once, even when its scope's bytes did not change. A delayed revision-2 notice after that capture causes no new read. The title Tool on the old attachment also keeps its current view.

```mermaid
sequenceDiagram
    participant Queue as Mixed control queue
    participant A as Reopened OSTFP Tool
    participant B as Unrelated OSTFP Tool
    Queue-->>A: Revision 3, then delayed revision 2
    Queue-->>B: Revision 3, then duplicate revision 3
    Note over Queue,B: Drop foreign and retired stamps
    A->>Queue: Capture own revision 3 once
    B->>Queue: Capture own revision 3 once
```

The test also holds the section source at revision 2 when its Tool requests revision 3. The early read returns no view and the other project continues to refresh. A delayed revision-2 notice leaves the pending minimum at 3. Once the section source reaches revision 3, the next read succeeds without another revision-3 notice.

The next read waits for revision 4 on the same source. This time the host detaches the Tool while the read is pending and opens a new title subscription at revision 1. The native host discards the old notice and the revoked source refuses new captures even after reaching revision 4. The JavaScript reference client rejects the delayed snapshot from the retired subscription while waiting for an edit in the new one.

The probe also reads the JavaScript manager's first edit on the replacement attachment. Its revision-2 view is captured once despite another delayed revision-4 notice from the old session. Neither of the other Tools captures again.

```mermaid
sequenceDiagram
    participant Tool
    participant Host as Reference host
    Tool->>Host: Request section view at revision 4
    Host-->>Tool: Current source is behind
    Host-->>Tool: Detach and open a new title subscription
    Note over Host,Tool: Drop retired notices and replies
    Tool->>Host: Read new title at revision 1
    Host-->>Tool: First edit on the new subscription at revision 2
    Tool->>Host: Read revision 2 once
```

[C++ reference host helper](../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp)

### Apply an edit proposal after reconnecting

The live Windows VST3 fixture returns the same scale proposal on the retired, read-only and writable attachments. Each request uses project revision 1 and the same harmonic context. The host associates each reply with the subscription used for that request. It refuses both the retired and read-only proposals without writing or publishing a revision. Adding edit permission issues a fresh grant, so the outstanding read-only proposal still fails. The host applies only the proposal acquired under the writable subscription.

Before approving the writable proposal, the reference host changes the song title and saves revision 2. Although the harmony view and the subscription ID still match, the revision-1 proposal is stale. The rejection leaves the saved checkpoint and notifications intact. A fresh VST3 request uses the current score and returns the same payload bytes, which the host can now apply with revision 2 as its base.

The reference submits the accepted proposal ID again at the current revision. It is rejected before and after Undo. Each Undo publishes a new project revision. The first saved Undo restores the title-only checkpoint, and the second restores the original OSTFP exactly. With a Python executable, both host bindings process the same native replies in independent SQLite files and compare every saved ZIP member.

The original ZIP at revision 5 has the same bytes as revision 1. The outstanding revision-1 proposal still expires because approval uses the current project revision. Redo publishes revisions 6 and 7 and restores the saved title and harmony views in order. Each Redo Save matches the bytes of its earlier checkpoint.

```mermaid
sequenceDiagram
    participant Tool as Windows VST3 Tool
    participant Host as Reference host
    participant Store as SQLite
    Host->>Tool: Request scale proposal under old subscription at revision 1
    Tool-->>Host: Return proposal bound to old subscription
    Host->>Tool: Reconnect with a read-only subscription
    Tool-->>Host: Return identical proposal bytes
    Note over Host: Reject proposals under the retired and read-only subscriptions
    Host->>Tool: Replace the grant and request a proposal under the writable subscription
    Tool-->>Host: Return proposal bound to the writable subscription
    Host->>Store: Change the title and save revision 2
    Note over Host: Reject the pending proposal from revision 1
    Host->>Tool: Request a new proposal from the revision 2 score
    Tool-->>Host: Return identical payload bytes for the fresh request
    Host->>Store: Apply and save the new scale with the edited title
    Note over Host: Reject repeated proposal application
    Host->>Store: Undo and save the exact title-only ZIP
    Host->>Store: Undo again and save the exact original ZIP
    Note over Host: Reject the never-applied revision 1 proposal at revision 5
    Host->>Store: Redo and save the exact title-only ZIP at revision 6
    Host->>Store: Redo and save the exact title and scale ZIP at revision 7
```

### Handle a competing save after Redo

After Undo and Save at revision 8, Redo restores the scale in working revision 9. An independent process conditionally saves a different title to the same SQLite key. Save and retry on the first host report a storage conflict. The host keeps the working package and both subscribed views at revision 9. The saved revision stays at 8, and the failed attempts emit no update. The newer stored package remains intact, with matching ZIP members in the JavaScript and Python runs.

The host rejects an ordinary reload of the unsaved project and a discard approval for revision 8. With explicit approval for revision 9, it adopts the stored package at project revision 10, keeps the subscriptions and clears the old Undo and Redo history. The host saves a fresh VST3 proposal against the adopted storage token and verifies that the external title and WAV survive. Undo and Save restore the exact external ZIP.

```mermaid
sequenceDiagram
    participant H as Original host
    participant S as SQLite
    participant W as Independent writer
    participant T as Both subscribed Tools
    H->>T: Redo publishes working revision 9
    W->>S: Conditionally save a different title
    H->>S: Save or retry with the old storage token
    S-->>H: Storage conflict
    Note over H,T: Keep working revision 9 and both current views
    H->>S: Read after explicit approval to discard revision 9
    S-->>H: Return the winning OSTFP and its storage token
    H->>T: Publish revision 10 on the existing subscriptions
    H->>T: Publish the fresh edit at revision 11
    H->>S: Save a fresh edit with the adopted storage token
```

In the Windows reference replay, separate VST3 instances follow views recorded independently by the JavaScript and Python hosts. All forty-four stages agree on the revision, notice and parsed JSON values. Each instance captures one view at attachment and one per committed Redo, confirmed reload, edit and Undo. Failed operations and Saves cause no additional capture in either instance.

The replay also queues the reload notice at revision 10 until the scale edit at revision 11 is ready. Each Tool receives revision 11 first and captures its own revision-11 view once. An older notice and repeats of the latest notice leave that view in place.

In another replay, the harmony source remains at revision 10 while the title source is ready at revision 11. The title Tool refreshes immediately. The harmony Tool waits for revision 11 even after another revision-10 notice. Once its source catches up, a pending read obtains revision 11 without a fresh notice.

The replay also removes the harmony attachment while its read is pending. The retired source refuses a read even after it catches up. Both SDK hosts provision a sections subscription at the same project revision 11 and record its view for the new attachment. The host refuses reads under the old subscription and the clients disregard its queued notice and response. The native router drops queued revision-10 and revision-11 notices from the old attachment. Undo still updates the sections and the existing title views at revision 12.

The references also exercise edit authorization at revision 10, before the recovery scale edit. A VST3 scale proposal is pending when its editable harmony grant is replaced with a read-only sections grant. Both hosts reject the old subscription and reject an edit submitted through the read-only subscription. The edit handler stays uncalled, the artifacts remain intact and no notice is published. The host requests the scale again under an authorized grant before applying it.

After Undo restores the external package at revision 12, the reference host attempts to replace an editable harmony grant with an unknown scope. Both SDKs reject the request and keep the original subscription and handler. The pending proposal applies once under that grant, Save preserves the external title and WAV, and Undo restores the exact previously saved package.

The Windows replay retains its existing attachments through the rejected switch. The edit at revision 13 and the Undo at revision 14 each trigger one capture for each authorized view. Rejected replacement and both Saves leave the capture count unchanged.

The alternate replay delivers Undo revision 14 before the queued edit notice for revision 13. Each attached Tool captures revision 14 once even though its view is byte-identical to revision 12. Repeated Undo notices and delayed edit notices cause no further capture.

The Windows replay supplies a delayed revision-13 view first, then a reply carrying revision 13 with the restored payload. The Tools reject both and keep revision 14 as the minimum. They accept the correctly labeled revision-14 view when it arrives.

In the JavaScript and Python client exercises, the title, harmony and sections clients also refuse a revision-14 reply from another subscription. The current snapshot stays unavailable while the read is pending. Only the reply for the current subscription at revision 14 completes the read.

#### Retry when an authorized view cannot be generated

The host holds a second, unapplied scale proposal from revision 12 across the edit and Undo. At revision 14 the saved OSTFP is byte-identical to revision 12 and the original subscription is still active. Both hosts reject the pending proposal by revision before applying it. A fresh VST3 request at revision 14 yields the same payload bytes. The host can save the newly requested edit at revision 15 and Undo back to the exact external ZIP.

During the first application of the new proposal, the reference projector omits the sections view. The host keeps revision 14, every existing view, both working and stored bytes, and the proposal remains uncommitted. When every scope can be projected, retrying the same proposal ID at revision 14 commits once. A subsequent replay is rejected.

```mermaid
sequenceDiagram
    participant H as Host
    participant V as Authorized view generator
    participant T as Both attached Tools
    H->>V: Prepare the edit against revision 14
    V-->>H: Sections view is missing
    Note over H,T: Keep revision 14, existing views and saved OSTFP
    H->>V: Retry the same proposal ID against revision 14
    V-->>H: All authorized views are ready
    H->>T: Publish revision 15 once
    H->>V: Prepare Undo of revision 15
    V-->>H: All Undo views are ready
    H->>T: Publish the restored views at revision 16
```

The two Windows VST3 instances retain their revision-14 views through the projection failure. They each read once after the successful retry at revision 15 and once after Undo at revision 16.

The reference examples inspect the candidate just before the edit handler returns. A JavaScript asynchronous handler and a Python synchronous reentry check confirm that reads still return the committed revision 14. A second edit, Save, grant replacement and Undo cannot run while the first edit is in progress. Once the first handler returns and all views are available, the host publishes revision 15 and may save it.

Undo and Redo must publish all authorized views before moving a history entry. The references omit the sections view during each action's first attempt. Both hosts preserve the working revision and saved OSTFP without a notice. The successful retries restore and save the previous ZIPs at revisions 16 and 17, and another Undo confirms that the inverse history entry remains available.

In the replay, each active VST3 Tool keeps its last view through the failed Undo and failed Redo. It captures once for each successful restoration at revisions 16, 17 and 18. Saving each restored package causes no additional capture.

The hosts also verify a new edit after Undo. At revision 18, a VST3 velocity proposal fails because the host cannot project all views. The previous scale still Redoes at revision 19. Undo returns to the same checkpoint at revision 20. A new velocity proposal then lowers the selected note from 100 to 90 at revision 21. The old scale can no longer be redone, and Undo of the velocity edit restores the exact checkpoint at revision 22.

The nine stages of this branch are replayed with one title Tool and one selected-note Tool. The selected note's view stays at velocity 100 until revision 21, shows 90 through the rejected scale Redo and Save, and returns to 100 at revision 22. The Tool captures once per committed revision, including scale Redo and Undo where the selected note's velocity happens to stay the same.

An independent reference host also opens the saved velocity edit directly from SQLite before the saving host undoes it. The reopened host starts its own title and note subscriptions at revision 1. It checks the saved note and resolved WAV, rejects the preceding project's subscription IDs, and keeps the SQLite revision unchanged.

The reciprocal cross-SDK run uses an independent Python reader for the JavaScript save and an independent JavaScript reader for the Python save. Both confirm the stored archive and resolved WAV identities and receive identical scoped title and note values.

The Windows replay attaches the title and note Tools to these independently recorded views at revision 1. It delivers the former attachment's queued revision-21 notice before and after the first capture, and the router drops it each time. Both Tools capture their new view once, and the old sources receive no new reads.

The reopened hosts also change the title in their working projects and report revision 2. The native Tools refresh on their new attachments once each. The title changes, the note stays at velocity 90 and the bound WAV remains identical. The hosts leave the saved SQLite checkpoint intact.

#### Verify which save committed after reopening

The conditional-save run restores the saved velocity edit, then has the reopened host save its local title edit against the observed SQLite revision. The original host's Undo creates a local revision 24. Its Save is rejected because the storage revision has advanced. The original host keeps that Undo in memory without an extra notice. A separate reader confirms the new title, the original velocity 90 and the identical WAV in the saved OSTFP.

The original host can explicitly discard its reviewed revision-24 Undo. It loads the winning OSTFP and adopts the storage revision from that read. Revision 25 reaches the existing title and note subscriptions, and the earlier Undo and Redo entries are cleared. A new title edit at revision 26 saves against the newly adopted storage revision. Both SDKs preserve the selected note and WAV.

The native replay checks the original attachments without reconnecting. Neither the competing Save nor the stale Save and rejected reload attempts trigger captures. The confirmed reload at revision 25 and the next title edit at revision 26 each refresh both views once. The note view reflects the local Undo until the confirmed reload restores velocity 90.

The reopened host's conditional Save records an operation receipt in the same SQLite transaction. After the original host saves another title, an independent process looks up the earlier receipt using its operation ID, expected storage revision and exact OSTFP identity. It reports the earlier committed storage revision separately from the current saved package. Substituting the current bytes into the earlier query fails the identity check and leaves storage intact.

The host first prepares the proposed OSTFP's exact identity without saving. The writer verifies that identity, saves the package and receipt, and exits without sending the response. The original host looks up the receipt using its retained identity, operation ID and expected storage revision. It confirms the commit without resubmitting the package, then adopts the saved checkpoint.

The before-write variant ends at the same response boundary before SQLite receives a conditional write. The original host's lookup returns no receipt, and the stored revision and bytes still match the previous checkpoint. The example explicitly retries with the same operation ID, proposed identity and expected revision.

A separate reference case starts from the same OSTFP. After the first writer exits before writing, another process saves the exact proposed bytes with its own operation ID. Only the second operation has a receipt. Retrying the first operation with its previous storage revision returns a conflict and preserves the winning revision and ZIP.

```mermaid
sequenceDiagram
    participant Host as Host awaiting Save A
    participant Store as SQLite
    participant Writer as Independent writer B
    Note over Host: Save A stops before writing
    Writer->>Store: Save byte-identical OSTFP using operation B
    Store-->>Writer: Commit the OSTFP and receipt B
    Host->>Store: Look up operation A
    Store-->>Host: No receipt for A
    Host->>Store: Retry A against the old storage revision
    Store-->>Host: Conflict
    Note over Store: Preserve the revision, OSTFP and receipt from B
```

The SQLite reference test holds an existing read transaction open while a separate writer tries to commit the changed OSTFP and its receipt. The reader still sees the previous saved bytes and no receipt for the pending operation. When the reader ends its transaction before the writer's timeout, a fresh read sees the new OSTFP and its receipt for the same storage revision. When the writer times out and rolls back, a fresh read sees the original OSTFP and no receipt. The test uses SQLite's rollback journal on Windows and runs both SDK writers.

The reference also starts two prepared processes with the same operation ID, expected storage revision and exact OSTFP. Whichever writer commits first advances the revision once. The other writer receives the committed revision from the receipt. Submitting a different valid OSTFP under that ID after the commit returns `SDK.IDEMPOTENCY_CONFLICT` and preserves the saved package and receipt.

```mermaid
sequenceDiagram
    participant A as Prepared writer A
    participant Store as SQLite
    participant B as Prepared writer B
    Note over A,B: Both submit operation X with the same OSTFP and expected revision N
    A->>Store: Commit operation X
    Store-->>A: Saved at N+1 and receipt recorded
    B->>Store: Submit the same operation X
    Store-->>B: Return saved revision N+1 from receipt X
    B->>Store: Submit a different OSTFP under X
    Store-->>B: SDK.IDEMPOTENCY_CONFLICT
    Note over Store: Preserve revision N+1, the saved OSTFP and receipt X
```

The fixture also releases two prepared writers with different valid OSTFPs and a previously unused shared operation ID. The first successful transaction binds the ID to its proposed bytes. The second writer receives `SDK.IDEMPOTENCY_CONFLICT`. The stored ZIP matches the winning request exactly, and receipt lookup with the other request's bytes returns the same conflict.

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite
    participant Writer as Independent writer
    Reader->>Store: Hold a read transaction at revision N
    Writer->>Store: Write edited OSTFP and receipt, then wait to commit
    Reader->>Store: Read again in the same transaction
    Store-->>Reader: Existing read sees revision N and no new receipt
    alt Reader finishes before the write timeout
        Reader->>Store: End the read transaction
        Store-->>Writer: Commit both at revision N+1
        Reader->>Store: Read the latest checkpoint and receipt
        Store-->>Reader: Fresh read sees the edited OSTFP and its receipt
    else Writer times out while the reader still holds its transaction
        Store-->>Writer: Commit fails and the writer rolls back
        Reader->>Store: End the read transaction and read again
        Store-->>Reader: Fresh read sees revision N and no new receipt
    end
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Store as SQLite
    participant Writer as Separate writer process
    participant Tools as Title and harmony Tools
    Host->>Store: Save the title-only checkpoint at project revision 8
    Note over Host: Redo the scale at working revision 9
    Writer->>Store: Save a different title against the same checkpoint
    Host->>Store: Try Save with the previous storage revision
    Store-->>Host: Conflict
    Note over Tools: Keep the two revision 9 views without capturing again
    Note over Host: Keep local title and scale views at revision 9
    Note over Store: Keep the external title and its WAV
    Host->>Store: With confirmation for revision 9, read the winning ZIP and adopt its storage token
    Note over Host: Publish revision 10 and request a fresh scale proposal
    Host-->>Tools: Notify revision 10
    Tools->>Host: Capture each current scoped view once
    Host->>Store: Apply the new proposal and save with the adopted token
    Host->>Store: Undo and save the exact external ZIP again
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tools as Title and harmony Tools
    Note over Host: Queue the reload notice for revision 10
    Host-->>Tools: Deliver scale edit notice for revision 11
    Host-->>Tools: Deliver delayed revision 10 and duplicate revision 11
    Tools->>Host: Request revision 11 for each scope
    alt Both sources are ready
        Host-->>Tools: Return both revision 11 views
    else Harmony is still at revision 10
        Host-->>Tools: Return title at revision 11 and keep harmony pending
        Host-->>Tools: Deliver another older notice
        Note over Host: Harmony source catches up
        Tools->>Host: Retry pending harmony read at revision 11
        Host-->>Tools: Return harmony at revision 11
    end
    Host-->>Tools: Deliver revision 10 again
    Note over Tools: Keep revision 11 without further reads
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Harmony as Tool waiting for harmony
    participant Title as Existing title Tool
    Host-->>Harmony: Notify revision 11 while harmony is at 10
    Host-->>Title: Return title at revision 11
    Host->>Harmony: Revoke the harmony read grant and disconnect
    Note over Host,Harmony: Refuse old reads and drop queued harmony notices
    Host->>Harmony: Attach a new sections grant at revision 11
    Harmony->>Host: Read the sections from the new grant
    Host-->>Harmony: Notify Undo at revision 12 under the new grant
    Host-->>Title: Notify Undo at revision 12 under the existing grant
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tool as VST3 Tool
    Host->>Tool: Request scale proposal under editable harmony grant
    Tool-->>Host: Pending scale proposal for revision 10
    Note over Host: Replace harmony grant with read-only sections at revision 10
    Tool->>Host: Submit captured proposal
    Host-->>Tool: Reject expired grant before edit handler
    Tool->>Host: Submit edit through the sections grant
    Host-->>Tool: Reject operation without edit permission
    Host->>Tool: Request a fresh proposal under an authorized grant
```

```mermaid
sequenceDiagram
    participant Tool as VST3 Tool
    participant Host as OSTF host
    participant Store as SQLite
    Tool-->>Host: Pending proposal under harmony at revision 12
    Note over Host: Reject unknown scope and keep harmony grant
    Note over Tool: Keep the existing view at revision 12
    Tool->>Host: Submit the proposal under the existing grant
    Host->>Store: Apply and save revision 13
    opt Edit notice arrives before Undo
        Host-->>Tool: Notify edit and refresh once
    end
    Host->>Store: Undo and save the exact external ZIP at revision 14
    Host-->>Tool: Notify Undo at revision 14
    opt Edit notice was delayed
        Host-->>Tool: Deliver queued revision 13 notice
        Host-->>Tool: Return late revision 13 replies
        Tool->>Host: Reject the replies and retry at revision 14
    end
    Host-->>Tool: Return the authorized revision 14 view
    Tool->>Host: Submit an unapplied proposal from revision 12
    Host-->>Tool: Reject the stale proposal
    Host->>Tool: Request a fresh proposal at revision 14
    Tool-->>Host: Return the same scale payload
    Note over Host: Incomplete sections view prevents applying the first attempt
    Note over Tool: Keep the revision 14 view
    Tool->>Host: Retry the same proposal at revision 14
    Note over Host: Candidate ready while published views stay at revision 14
    Tool->>Host: Read during the in-flight edit
    Host-->>Tool: Return the committed revision 14 view
    Note over Host: Refuse a second edit, Save, grant replacement and Undo
    Host->>Store: Save the fresh edit at revision 15
    Host-->>Tool: Publish edit revision 15 once
    Host->>Store: Undo and save revision 16
    Host-->>Tool: Publish Undo revision 16 once
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Views as Scope projector
    participant Store as SQLite
    participant Tools as VST3 Tools
    Host->>Views: Attempt Undo at revision 15
    Views-->>Host: Sections view is missing
    Note over Host: Keep revision 15 and the Undo entry
    Host->>Views: Retry Undo with every view available
    Host-->>Tools: Notify revision 16 and refresh each view once
    Host->>Store: Save the original ZIP at revision 16
    Host->>Views: Attempt Redo with a missing sections view
    Note over Host: Keep revision 16 and the Redo entry
    Host->>Views: Retry Redo with every view available
    Host-->>Tools: Notify revision 17 and refresh each view once
    Host->>Store: Save the edited ZIP at revision 17
    Host-->>Tools: Notify the next Undo at revision 18
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Tool as VST3 Tool
    participant History as Edit history
    Tool->>Host: Propose velocity edit after scale Undo
    Host-->>Tool: Reject edit because a view is missing
    Host->>History: Redo the scale, then Undo to the same checkpoint
    Tool->>Host: Propose the velocity edit again
    Host->>History: Commit new edit and clear previous Redo
    Host-->>Tool: Publish velocity 90
    Host->>History: Undo the velocity edit
    Host-->>Tool: Publish restored velocity 100
```

```mermaid
sequenceDiagram
    participant Editor as Saving host
    participant Store as SQLite
    participant Reader as Independent host
    Editor->>Store: Save OSTFP with note velocity 90
    Reader->>Store: Read the saved checkpoint
    Store-->>Reader: Return OSTFP and storage revision
    Note over Reader: Verify note and WAV, issue title and note grants at revision 1
    Editor-->>Reader: Deliver a notice from the original subscription
    Note over Reader: Reject the old subscription
    Note over Reader: The VST3 replay drops the old attachment notice and captures each new view once
    Note over Reader: Edit the title locally and publish revision 2 on the new grants
    Note over Store: The saved OSTFP remains unchanged
```

```mermaid
sequenceDiagram
    participant Original as Original host
    participant Store as SQLite
    participant Reopened as Reopened host
    participant Reader as Independent reader
    Note over Original,Reopened: Prepare and retain the exact proposed identity
    opt Writer exits before SQLite receives the write
        Original->>Store: Look up the retained operation
        Store-->>Original: No receipt, previous checkpoint intact
        Original->>Reopened: Explicitly retry the same operation
    end
    Reopened->>Store: Save title against the observed velocity checkpoint
    Note over Reopened: Exit without returning the Save response
    Original->>Store: Confirm the commit by read-only receipt lookup
    Note over Original: Undo locally at project revision 24
    Original->>Store: Attempt Save against the older storage revision
    Store-->>Original: Reject the stale Save
    Reader->>Store: Open the new saved checkpoint
    Store-->>Reader: Return new title, velocity 90 and the same WAV
    Original->>Store: With explicit discard approval, read the winning package and token
    Note over Original: Publish project revision 25 to the existing subscriptions
    Original->>Store: Save a later title at project revision 26
    Reader->>Store: Look up the reopened host's earlier Save receipt
    Store-->>Reader: Return the earlier storage revision
    Note over Reader: Read the latest OSTFP separately
```

#### Read WAL saves and follow Undo and Redo

In the WAL reference case, an independent writer commits while an existing SQLite read transaction is still open. That transaction keeps its previous OSTFP and has no new receipt in its view. A fresh SDK connection opens the committed OSTFP and verifies its receipt under the same storage revision. Once the existing reader ends its old transaction, its next read sees the committed state too.

The reference test injects a failure during receipt insertion. Both the existing reader and a fresh SDK connection see the original OSTFP and no new receipt after the failed transaction. The test removes the fault and retries the same operation against the same expected revision. The retry advances the revision once and records the matching receipt.

The writer later saves a second title without waiting for the original read transaction to end. A fresh SDK connection can read the latest OSTFP and verify both receipts by operation ID, expected revision and the identity of the respective exact ZIP. A query using the other package's identity fails. The existing read transaction continues to see the original OSTFP with neither receipt until it ends.

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite in WAL mode
    participant Writer as Independent writer
    participant Fresh as Fresh SDK connection
    Reader->>Store: Open a read transaction at revision N
    opt Inject a receipt-write failure
        Writer->>Store: Write the edited OSTFP and attempt to insert the receipt
        Store-->>Writer: Receipt insertion fails
        Writer->>Store: Roll back the transaction
        Fresh->>Store: Read the checkpoint and look up the receipt
        Store-->>Fresh: Previous OSTFP at N, no new receipt
        Note over Store,Writer: Remove the fault and retry the same operation
    end
    Writer->>Store: Save the edited OSTFP and receipt together
    Store-->>Writer: Saved at revision N+1
    Fresh->>Store: Read the checkpoint and look up the receipt
    Store-->>Fresh: Edited OSTFP and receipt at N+1
    Writer->>Store: Save a second title under a new operation ID
    Store-->>Writer: Saved at revision N+2
    Fresh->>Store: Read the latest OSTFP and verify each receipt by identity
    Store-->>Fresh: Latest OSTFP at N+2 and matching receipts at N+1 and N+2
    Reader->>Store: Read again in the original transaction
    Store-->>Reader: Previous OSTFP at N, neither new receipt
    Reader->>Store: End the transaction and read again
    Store-->>Reader: Latest OSTFP at N+2 and both receipts
```

The separate WAL Undo reference saves a title edit, then uses the same reopened host's Undo to restore the exact earlier OSTFP and its scoped views. The host saves the Undo using the latest storage revision and a new operation ID. The earlier Save and saved Undo now share the package identity. Their receipts still identify distinct operations and storage revisions. A write conditioned on the earlier revision conflicts and leaves the restored checkpoint intact.

Redo restores the second OSTFP exactly and publishes the title and note views at the next project revision. The host saves Redo with a fourth operation ID. The second Save and the saved Redo have the same package identity and their own storage revisions. The reference verifies all four receipts and rejects a new write against the second revision.

```mermaid
sequenceDiagram
    participant Host as Reopened host
    participant Store as SQLite in WAL mode
    Note over Store: OSTFP A saved at revision N with receipt A
    Host->>Store: Save revised title as OSTFP B
    Store-->>Host: Revision N+1 and receipt B
    Note over Host: Undo restores the exact OSTFP A and its scoped views
    Host->>Store: Save Undo against revision N+1 with a new operation ID
    Store-->>Host: Revision N+2 and Undo receipt for the same OSTFP A
    Host->>Store: Try a new write against revision N
    Store-->>Host: Conflict, keep revision N+2 and OSTFP A
    Note over Host: Redo restores the exact OSTFP B and its scoped views
    Host->>Store: Save Redo against revision N+2
    Store-->>Host: Revision N+3 and Redo receipt for the same OSTFP B
    Host->>Store: Try a new write against revision N+1
    Store-->>Host: Conflict, keep revision N+3 and OSTFP B
```

The Windows reference probe replays the seven recorded WAL stages from each SDK through two VST3 fixture instances. The title Tool displays the edited title, the original title on Undo, and the edited title again on Redo. The selected-note Tool reads its authorized view at each revision, even with unchanged note data. Each Tool captures once at attach, edit, Undo and Redo. Saving any of the three states leaves the capture count unchanged.

A second replay holds the Undo notice while the sources advance to project revision 3. Both Tools continue to display their revision-2 views. Redo arrives first and each Tool captures revision 4 once. The late Undo and a duplicate Redo leave those views and capture counts intact.

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Tools as Title and note Tools
    Note over Tools: Display revision 2
    Note over Host: Queue the Undo notice for revision 3
    Host-->>Tools: Deliver the Redo notice for revision 4
    Tools->>Host: Read their authorized views at revision 4 once
    Host-->>Tools: Deliver the delayed Undo and a duplicate Redo
    Note over Tools: Keep revision 4 without another read
```

A further replay holds the note source at Undo revision 3 while the title source can already serve Redo revision 4. The title Tool reads immediately. The note Tool requests revision 4, leaves its output unchanged while the source cannot satisfy the request, and captures once after the note source catches up. The host sends no additional notice.

The probe also returns a view labeled revision 3 with the same note bytes expected at revision 4. That view leaves the output untouched and the revision-4 request pending. A correctly labeled reply completes the read. The title Tool's capture count stays unchanged.

```mermaid
sequenceDiagram
    participant Title as Title Tool
    participant Host as VST3 reference host
    participant Notes as Note Tool
    Host-->>Title: Notify Redo at revision 4
    Host-->>Notes: Notify Redo at revision 4
    Title->>Host: Read title at revision 4
    Host-->>Title: Title at revision 4
    Notes->>Host: Request notes at revision 4
    Host-->>Notes: Note source is still at revision 3
    Note over Host: Note source advances to revision 4
    Notes->>Host: Retry and verify the returned revision
    Host-->>Notes: Revision 3 reply with identical note bytes
    Note over Notes: Keep the request for revision 4 pending
    Notes->>Host: Retry the pending read
    Host-->>Notes: Notes at revision 4
```

#### Narrow a subscription and keep editing after reopening

In the scope-replacement replay, the host replaces the pending full-note attachment with a pitch-only view at revision 4. The new view contains only the selected note's pitch. The router discards the old attachment's queued notice, and the Tool reads from the replacement source once. The retired source receives no further requests after catching up. The existing title Tool keeps revision 4 and its capture count.

The existing title grant remains editable. A later title edit publishes revision 5. Both active Tools read their authorized views once, and the narrowed view still contains only pitch. Save records the new OSTFP and receipt without another capture. The retired attachment remains isolated.

Before that edit, the reference sends the identical proposal under the retired note subscription and the active pitch-only read subscription. The host rejects both before dispatching the edit handler. It keeps the revision, views, exact stored OSTFP and earlier receipt. The native Tools do not capture an additional view on either refusal. The same proposal ID can then be applied once using the authorized title subscription.

After the authorized Save, both SDK hosts resubmit the applied proposal using the current project revision and the same title grant. The host returns `SDK.IDEMPOTENCY_CONFLICT` before dispatching the handler. The newer receipt and OSTFP stay intact, and neither Tool captures another view.

The same title grant then applies a different title with a fresh proposal ID and saves revision 6. Both active Tools capture their authorized views once. The pitch-only view stays within its scope, and the fresh Save records its own receipt while the earlier receipt remains available.

An independent process using the other SDK reopens the exact OSTFP, checks its bound WAV and verifies both recent receipts. The new title and pitch-only grants start at project revision 1. The former read IDs and revision-6 notices do not belong to these attachments. The native Tools each capture once from the new source, even when the reference host delivers the retired notices before and after that read.

The reopened host also receives a title proposal under the previous session's grant with the reopened session's current project revision. It refuses that request before dispatching a handler. The same proposal under the new title grant applies at project revision 2 and saves against the reopened storage revision. The title and pitch-only Tools each refresh once on the valid edit. Refusal and Save leave the capture counts unchanged.

A separate writer later saves a different OSTFP while the reopened host holds a local title edit. The reopened host's conditional Save conflicts and an ordinary reload refuses to discard that edit. On explicit discard and reload, the host adopts the winning OSTFP and its storage revision, keeps the pitch-only grant and clears earlier Undo history. The native Tools each capture the local edit and reload once. The refused Save adds no capture.

The existing title grant then publishes a fresh edit at project revision 5. The host saves against the storage revision adopted on reload. The committed OSTFP retains the exact WAV and the pitch-only view remains unchanged. The competing and resumed Saves have distinct receipts. The refused Save has no receipt, and the resumed Save causes no extra view capture.

The probe injects a receipt-insertion failure on the first resumed Save. The whole transaction rolls back, leaving the adopted OSTFP and its receipt intact. The current edit stays available at project revision 5, and no receipt exists for the failed attempt. Removing the fault and retrying the same operation saves once against the adopted storage revision. Neither attempt announces a new project revision.

On a separate checkpoint, another writer commits after the rollback and before the retry. The original operation still has no receipt. The retry uses its original storage revision and conflicts. The live edit stays at project revision 5, the other writer's OSTFP and receipt remain intact, and neither Tool captures another view.

Explicit discard and reload then adopts the intervening Save at project revision 6 and clears the superseded Undo history. A fresh title edit is published at revision 7 and saved against the newly adopted storage revision. The title and pitch-only views refresh once on reload and once on edit. The intervening and fresh receipts are independent, and the refused retry still has no receipt.

Undo of the revision-7 edit restores the intervening OSTFP byte for byte at project revision 8. Saving that Undo creates a separate receipt. The original receipt remains valid for the same bytes at its earlier storage revision, and a write conditioned on that earlier revision conflicts.

Redo restores the revision-7 edit's exact OSTFP, including the original WAV, at project revision 9. Saving Redo creates a separate receipt and preserves the earlier records. A write conditioned on the earlier edit's storage revision conflicts despite the matching OSTFP bytes. Both active Tools capture once on Redo and do not capture again on Save.

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Notes as Note Tool
    participant Title as Title Tool
    Note over Notes: Full-note read for revision 4 is pending
    Note over Title: Already displaying revision 4
    Host->>Notes: Replace the source with a pitch-only grant
    Host-->>Host: Discard queued notice from retired source
    Notes->>Host: Read the newly authorized view once
    Host-->>Notes: Only the selected pitch at revision 4
    Note over Title: Keep the existing view without another read
    Notes->>Host: Submit the title proposal under the retired grant and the pitch-only grant
    Host-->>Notes: Refuse both and keep revision 4
    Title->>Host: Submit the next authorized title edit
    Host-->>Title: Notify revision 5
    Host-->>Notes: Notify revision 5 for the pitch-only scope
    Note over Title,Notes: Each Tool reads once, and Save adds no read
    Title->>Host: Resend the applied proposal ID at revision 5
    Host-->>Title: SDK.IDEMPOTENCY_CONFLICT
    Title->>Host: Submit a different title with a fresh proposal ID
    Host-->>Title: Publish revision 6 and save under a new operation ID
    Host-->>Notes: Notify revision 6 for the pitch-only scope
    Note over Host: Reopen the saved OSTFP in an independent session
    Host->>Title: Attach a fresh title source at revision 1
    Host->>Notes: Attach a fresh pitch-only source at revision 1
    Host-->>Host: Discard revision-6 notices for the former attachments
    Title->>Host: Submit an edit at project revision 1 with the retired grant
    Host-->>Title: Refuse the retired grant
    Title->>Host: Submit the same edit through the fresh title grant
    Host-->>Title: Publish project revision 2 and save against the reopened storage revision
    Host-->>Notes: Notify revision 2 for the pitch-only scope
    Title->>Host: Edit the title again at project revision 3
    Note over Host: An independent writer saves a different title
    Title->>Host: Try saving with the previously bound storage revision
    Host-->>Title: Conflict, keep the local edit
    Title->>Host: Confirm discard and reload of revision 3
    Host-->>Title: Publish the winning title at revision 4
    Host-->>Notes: Publish the same pitch-only scope at revision 4
    Title->>Host: Submit a new title edit and save against the adopted storage revision
    Host-->>Title: Publish revision 5, then roll back the first Save on receipt failure
    Host-->>Notes: Publish revision 5 for the existing pitch-only scope
    alt Storage revision still matches
        Title->>Host: Retry the same Save after clearing the fault
        Host-->>Title: Record the resumed Save, keep project revision 5
    else Another writer commits first
        Title->>Host: Retry the same Save against the original storage revision
        Host-->>Title: Refuse the stale Save and keep the local edit
        Title->>Host: Confirm discard and reload of revision 5
        Host-->>Title: Publish the intervening title at revision 6
        Title->>Host: Apply a new title and save against the adopted storage revision
        Host-->>Title: Publish revision 7 and record the new Save
        Title->>Host: Undo and save the exact intervening OSTFP with a new operation ID
        Host-->>Title: Publish revision 8 and record the Undo Save
        Title->>Host: Redo and save the exact edited OSTFP with another operation ID
        Host-->>Title: Publish revision 9 and record the Redo Save
    end
```

#### Keep note editing separate from pitch-only views

A separate note editor then changes the selected note's velocity at project revision 10. The pitch-only Tool refreshes its authorized view, which contains only the same pitch. The editor reads the new velocity. The Save keeps the exact bound WAV and uses its own receipt against the storage revision from Redo.

The reference sends the same proposal through the pitch-only subscription first. Both hosts reject it before running the edit handler. Project revision 9, the saved checkpoint and the existing views stay intact. There is no new notice or receipt, and the same proposal ID remains usable by the authorized note editor.

A fresh process using the other SDK opens the saved velocity checkpoint. Its new subscriptions start at project revision 1. It ignores the previous process's notices and rejects the previous read IDs. The new note view contains the saved velocity, the pitch-only view contains the same pitch, and the WAV and both Save receipts still match.

The Windows VST3 replay connects two fixture instances to the reopened note and pitch-only views. Each reads revision 1 once. A queued revision-10 notice from the retired attachment is rejected before and after that read. The note instance receives the saved velocity and the pitch-only instance receives only pitch.

If the fresh note source has yet to make revision 1 available, the pitch-only Tool can already display its view. The note Tool keeps revision 1 pending and reads it on a later refresh when available. No new change notice is needed.

The reopened host then edits the title through its fresh title grant and saves against the velocity checkpoint. Both VST3 Tools read revision 2 once with their existing note and pitch values. A duplicate revision-2 notice causes no additional read. The saved OSTFP retains the WAV and the earlier velocity Save receipt.

Undo of the title edit restores the velocity checkpoint byte for byte. Both VST3 Tools read revision 3 once. Saving Undo creates a separate receipt and sends no new project notice. The earlier velocity Save and this Undo Save have the same bytes and distinct storage revisions.

Redo restores the exact title-edited OSTFP. Both Tools read revision 4 once and keep their cached views on Save. A conditional write based on the earlier title Save conflicts despite the matching checkpoint bytes. The title Save and Redo have distinct receipts.

After Redo, the reference asks the attached Windows VST3 for a proposal to change the selected note's velocity from 75 to 65. Both SDK hosts refuse the identical proposal through the pitch-only grant before running an editor. The note grant accepts it once, and the resulting OSTFP retains the WAV. On revision 5 the note Tool reads velocity 65 and the pitch-only Tool reads the same pitch as before. Refusal and Save emit no refresh.

```mermaid
sequenceDiagram
    participant Editor as Note editor
    participant Host as Reference host
    participant Pitch as Pitch-only Tool
    participant Store as SQLite checkpoint
    Pitch->>Host: Submit the velocity proposal at revision 9
    Host-->>Pitch: Reject the edit under the read-only grant
    Editor->>Host: Change the selected note velocity at revision 9
    Host-->>Editor: Revision 10 with the changed velocity
    Host-->>Pitch: Notify revision 10
    Pitch->>Host: Read the authorized view
    Host-->>Pitch: Same pitch
    Host->>Store: Save revised OSTFP with byte-identical WAV
    Store-->>Host: Separate receipt based on the saved Redo
    Note over Host,Store: The other SDK reopens the checkpoint
    Host-->>Pitch: New VST3 attachment reads only pitch at revision 1
    Note over Editor: The new note view is still pending
    Host-->>Editor: A later refresh reads the saved velocity at revision 1
    Note over Host: The reopened host edits the title
    Host-->>Editor: Read the same note at revision 2
    Host-->>Pitch: Read the same pitch at revision 2
    Host->>Store: Save the title edit against the velocity checkpoint
    Note over Host: Undo restores the original title and the saved velocity
    Host-->>Editor: Read revision 3 once
    Host-->>Pitch: Read revision 3 once
    Host->>Store: Save the restored OSTFP under a separate receipt
    Note over Host: Redo restores the title edit
    Host-->>Editor: Read revision 4 once
    Host-->>Pitch: Read revision 4 once
    Host->>Store: Save Redo under a separate receipt
    Editor-->>Host: Propose the new note velocity
    Host-->>Pitch: Refuse the same edit through the pitch-only grant
    Host-->>Editor: Accept through the note grant and publish revision 5
```

With `--python`, another JavaScript writer saves first while Python is editing the inherited checkpoint. After the rejected Save, Python explicitly discards and reloads, then saves against the newer revision. A fresh JavaScript manager verifies the resulting ZIP, the unchanged WAV, three successful receipts and the absent receipt for the rejected operation.

### Verify a queued notice across a subscription change

The Windows reference host tags a queued notice with the attachment that produced it. The test holds an immutable view at revision 4, revokes its source, and attaches a new project whose section view starts at revision 1. The host discards the queued revision-4 notice. The Tool reads the section view from the new project and refreshes it after the new project's revision 2 notice. [Build and run the native reference test](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

```mermaid
sequenceDiagram
    participant Host as Host control queue
    participant Tool as VST3 Tool
    Note over Host: Old attachment has a revision 4 notice waiting
    Host->>Tool: Attach the new project's section source
    Note over Host: Drop the queued notice for the old attachment
    Tool->>Host: Capture the new project's section view
    Host-->>Tool: New project revision 1
    Host->>Tool: Notify new project revision 2
    Tool->>Host: Refresh the section view
```

### Check an external DAW's Project Sync trace

The external-host checker supplies an audio-bearing OSTFP and the native Tool paths to the adapter. The adapter runs the staged edits and exports the DAW's observed trace and both saved and reopened packages. The checker compares notification recipients and revisions, full-note and pitch-only views, the retired subscription replay, and both ZIP exports with the reference scenario. Preserve the actual DAW-side records alongside the resulting report. [Run the external Project Sync checker](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```mermaid
flowchart LR
    Fixture["OSTFP with WAV and test selection"] --> DAW["DAW adapter and two VST3 instances"]
    DAW --> Trace["Notices and authorized reads"]
    DAW --> Packages["Saved and reopened OSTFP"]
    Trace --> Check["Check the evidence"]
    Packages --> Check
    Check --> Report["Report with trace and file hashes"]
```
