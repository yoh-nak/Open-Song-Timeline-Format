# Read and follow a song from two DAW extensions

[![English](../../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/guides/ja/external-ostf.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/guides/es/external-ostf.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/guides/zh/external-ostf.md)

## Connect to a mock AI provider

A plug-in requests an arrangement for the bass part in the chorus. The application passes only the approved bytes to the provider adapter. The example rejects an out-of-scope request and a second plug-in's attempt to look up the job. It then disconnects before the response, discards that response, and reconnects to check the same job. The cancellation request remains unconfirmed until the provider reports `cancelled`.

```sh
npm --prefix sdk/typescript run build
node examples/sdk/daw-extensions/ai-connection.mjs
PYTHONPATH=sdk/python/src python examples/sdk/daw-extensions/ai_connection.py
```

In PowerShell set `$env:PYTHONPATH = "sdk/python/src"` before running the Python command. The provider is simulated. The script contacts no network service and uses no credentials. [Connection draft and diagram](../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram)

The reference process projects the same Core 6.0 score into two independently authorized views. A singing instrument consumes the note and lyric associations for `lead`. An effect consumes the chorus section's timing. The sample uses the TypeScript SDK's lyric-window and Project Sync APIs. The application constructs each projection and owns the open project's revisions.

```mermaid
sequenceDiagram
    participant H as Host · Core score
    participant V as Vocal · notes and lyrics
    participant E as Effect · section timing
    H-->>V: Rev 1 · Ah
    H-->>E: Rev 1 · 3840 ticks
    H-->>V: Rev 2 notice · read Oh
    H-->>E: Rev 2 notice · read 1920 ticks
    H-->>V: Undo · Rev 3 · read Ah
    H-->>E: Undo · Rev 3 · read 3840 ticks
```

From the repository root, with the [SDK's local build prerequisites](../../../sdk/typescript/README.md) available, run the following.

```sh
npm --prefix sdk/typescript run build
node examples/sdk/daw-extensions/read-sync.mjs
```

The script checks that a local file import keeps its edits private, the effect receives no lyrics, another open project receives no notice, and both views refresh after the commit and Undo. It also exercises a delayed reply, a revoked subscription, reconnection with a different scope and a valid empty view after the section is removed. These are in-process reference observations. Real-time audio, VST3 or M4L transport, and host edit transactions are outside this run. [Development draft](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## Exercise Generation Exchange with a local provider

These examples connect the shared AI manager to the repository's Generation Exchange 1.1 provider using SQLite. The provider commits the frozen Submit and the example drops the response. After reconnecting, the client reads the durable Submission without sending the original request again. The examples reject altered Submit bytes, an unrelated reply ID and requests under another provider-side requester. They also distinguish denied cancellation, accepted cancellation and the worker's terminal state.

```mermaid
sequenceDiagram
    participant Client as DAW or plug-in
    participant Adapter as Connection manager and adapter
    participant Provider as Generation Exchange provider
    Client->>Adapter: Approve the exact arrangement request
    Adapter->>Provider: Submit
    Note over Provider: Commit the job to SQLite
    Provider--xAdapter: Submission reply is lost
    Client->>Adapter: Disconnect, then reconnect
    Adapter->>Provider: Read-only lookup by requester and exact Submit
    Provider-->>Adapter: Replayed Submission for the same job
    Adapter->>Provider: Status Request for the accepted job
    Provider-->>Adapter: Job State
    Adapter->>Provider: Cancel
    Provider-->>Adapter: Cancellation · requested
    Note over Provider: Worker records cancelled
    Adapter->>Provider: Status Request
    Provider-->>Adapter: Job State · cancelled
    Adapter-->>Client: Verified cancellation
```

```sh
python tools/bootstrap_baseline.py
npm --prefix sdk/typescript run build
node examples/sdk/daw-extensions/generation-ai.mjs
PYTHONPATH=sdk/python/src python examples/sdk/daw-extensions/generation_ai.py
```

The mock route uses the pinned OSTFP and a local provider checkpoint. It exercises real protocol messages without external network or account access. The fixture already makes the authorized OSTFP available to the reference provider. [Adapter API contract](../../../sdk/API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange)

## Resume after a client process restart

The first client process reserves the attempt in SQLite before sending the approved request. The provider commits the job and the client loses the acknowledgement. A second client process opens the same storage, obtains a fresh grant and restores the original job through read-only recovery. Tests check that a different principal, changed payload, and duplicate submission are rejected. No provider or client journal revision advances during recovery.

```mermaid
sequenceDiagram
    participant First as First client
    participant Journal as Trusted client journal
    participant Provider as Provider checkpoint
    participant Second as Restarted client
    First->>Journal: Atomically reserve approved attempt
    First->>Provider: Submit exact approved bytes
    Provider--xFirst: Acceptance is lost after commit
    Second->>Journal: Load the approved request identity
    Second->>Provider: Read existing job after fresh authorization
    Provider-->>Second: Verified snapshot of the same job
```

```sh
npm --prefix sdk/typescript run build
node examples/sdk/daw-extensions/generation-ai-restart.mjs
PYTHONPATH=sdk/python/src python examples/sdk/daw-extensions/generation_ai_restart.py
```

Prepare the pinned baseline as above. On PowerShell, set `$env:PYTHONPATH = "sdk/python/src"` before running the Python example. [Restart recovery contract](../../../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

### Authenticated recovery over HTTP

The JavaScript restart example also opens a loopback HTTP route for recovery. The first process saves the request identity and loses the acceptance reply. The second uses a fresh in-memory grant to recover the accepted job from the same SQLite checkpoint.

```mermaid
sequenceDiagram
    participant Client as Restarted client
    participant Route as Provider recovery route
    participant Store as SQLite checkpoint
    Client->>Route: Fresh grant and exact approved Submit
    Route->>Route: Check provider, score scope and grant
    Route->>Store: Read and match requester and original bytes
    Store-->>Route: Accepted job snapshot
    alt Grant still active
        Route-->>Client: Replayed Submission for the same job
    else Grant revoked during lookup
        Route-->>Client: 401 with empty body
    end
```

The route takes the requester from the grant and uses the original Submit only as a lookup key. A different requester or altered bytes yields an empty 404. No second Submit is sent and the journal and provider revisions stay the same. The Python example calls the provider directly and tests authorization before the lookup and before the receipt returns. The reference grant is kept in process memory and the HTTP listener uses the local machine only. [Provider lookup contract](../../../sdk/API_REFERENCE.md#resume-an-ai-job-after-restarting-the-client)

### Check and cancel the recovered job

The same example sends status and cancellation through the authenticated control route. The status grant is enough to read the job. Cancellation requires a grant with cancellation permission. The provider checks the grant again in the storage adapter immediately before the synchronous SQLite compare-and-write. If the grant was revoked while the cancellation was pending, the stored revision remains unchanged.

```mermaid
sequenceDiagram
    participant Client as DAW client
    participant Provider as Provider
    participant Store as SQLite checkpoint
    Client->>Provider: Cancel with a current grant
    Provider->>Store: Check grant and save cancellation request
    Provider-->>Client: Cancellation requested
    Provider->>Store: Worker confirms cancellation
    Client->>Provider: Read current job state
    Provider-->>Client: Cancelled
```

For an asynchronous or distributed storage system, the application needs an equivalent authorization check at the commit boundary. This example uses one in-memory grant authority and synchronous SQLite. [Shared AI connection contract](../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

### Recover after losing the cancellation reply

Run the restart examples above. JavaScript drops the HTTP response after committing the cancellation request. Python drops the reply in the local adapter. Both clients reconnect and read the recorded request using status permission. Neither the Submit nor the cancellation request is sent again.

```mermaid
sequenceDiagram
    participant Client as DAW client
    participant Provider as Generation Exchange provider
    participant Store as SQLite checkpoint
    Client->>Provider: Request cancellation
    Provider->>Store: Save cancellationRequested = true
    Provider--xClient: Cancellation reply is lost
    Client->>Provider: Read status with fresh authorization
    Provider->>Store: Read the same job
    Provider-->>Client: queued with cancellationRequested = true
```

Display **Cancellation requested** when the flag is true and the job is still active. Display **Cancelled** when the state is `cancelled`. The TypeScript/JavaScript field is `cancellationRequested` and the Python field is `cancellation_requested`. [API reference](../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

## Manage an external session

Two participant clients share an external Core score without using the DAW as an OSTF host. Both can propose a title edit, while a third client receives only section timings. One manager applies the explicitly confirmed operation by invoking the existing scoped Core title writer. The other editor reads the new title and cannot apply a proposal based on the previous revision. The manager can Undo to the original bytes and export them to a standalone score under a new name.

```sh
npm --prefix sdk/typescript run build
node examples/sdk/daw-extensions/shared-session.mjs
PYTHONPATH=sdk/python/src python examples/sdk/daw-extensions/shared_session.py
```

On PowerShell, set `$env:PYTHONPATH = "sdk/python/src"` on its own line before running the Python example. The save exercise uses SQLite as the bound storage adapter. A second database connection changes the row, and the manager's conditional update refuses to overwrite it. The example uses exclusive creation for its export and leaves the input Core file unchanged. A conditional writer for a regular filesystem requires separate integration.

### Replace the read and edit grant

The examples above save a title edit at revision 2 and reopen the score to check the saved title. The manager then changes the editor to a section-timing viewer. The replacement returns only section timing at revision 2 and gives it a fresh subscription. Undo advances the project to revision 3. The new client rejects the delayed title reply, then reads the section timing at revision 3.

```mermaid
sequenceDiagram
    participant H as Session manager
    participant DB as SQLite
    participant C as Extension
    H->>DB: Save and reopen the title edit
    H-->>C: Replace title editing with section reading at revision 2
    H-->>C: Undo, notify new subscription at revision 3
    Note over C: Drop the delayed title reply from the old subscription
    C->>H: Read section timing at revision 3
    H-->>C: Section timing only
```

While replacing the grant, the manager supplies the new edit handlers explicitly. A read-only replacement cannot apply the old title operation. A failed scope check leaves the old subscription in place. [Project Sync API](../../../sdk/API_REFERENCE.md#replace-a-project-sync-subscription)

### Reload an externally saved score

The JavaScript and Python exercises also take a clean session through an external SQLite write. The manager reads the stored score, verifies the same session revision and explicitly reloads it. Participants refresh their permitted views through their existing subscriptions. The next Save uses the reloaded bytes as its expected baseline.

An identical save can be loaded without refreshing subscribers. The TypeScript/JavaScript session compares the exact bytes in chunks of up to 64 KiB when deciding whether a reload or edit changes the artifact. This also applies to OSTFP containing WAV assets.

```mermaid
sequenceDiagram
    participant Other as Another writer
    participant Storage as SQLite score
    participant Manager as Session manager
    participant Client as Authorized participant
    Other->>Storage: Save an updated title
    Manager->>Storage: Read the confirmed artifact
    alt Expected revision is saved
        Manager-->>Client: New revision, refresh the authorized view
    else Local revision is unsaved or changed
        Note over Manager: Keep the working score and Undo history
    end
```

An accepted reload with changed bytes starts a new Undo history for the now-current score. A rejected reload or identical bytes leaves the existing state untouched. The sample uses a byte-comparing SQLite writer. A revision-token adapter must also adopt the matching token for its next conditional save. [API reference](../../../sdk/API_REFERENCE.md#reload-a-saved-artifact)

After a conflict, a manager can explicitly discard the reviewed local revision with `discardAndReloadSaved(revision, stored.bytes)` or `discard_and_reload_saved(revision, stored.bytes)`. The OSTFP example passes the verified package bytes, resumes the session at the externally saved state and saves the next edit against the storage revision from that read. [OSTFP sequence and runnable example](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

### Connect independent participants

Run `node examples/sdk/daw-extensions/shared-session-processes.mjs` after building the TypeScript SDK. The manager launches an editor and an effect in separate Node.js processes and assigns each process a scope on its own IPC channel. The editor can change the title. The effect receives section timing and can refresh after the same edit, even though its timing view still contains the same data.

```mermaid
sequenceDiagram
    participant Editor as Editor process
    participant Manager as Session manager
    participant Effect as Effect process
    Manager-->>Editor: Song view and title edit grant
    Manager-->>Effect: Timing view grant
    Editor->>Manager: Approved title edit at revision 1
    Manager-->>Editor: Revision 2, refresh the title
    Manager-->>Effect: Revision 2, refresh the section timing
    Effect->>Manager: Read with the effect subscription
    Manager-->>Effect: Section timing at revision 2
```

The manager rejects an edit from the effect and a read using the editor's subscription on the effect channel. Each check uses local Node.js IPC. [Shared session draft](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

The same run changes the editor to a section-timing viewer while its process stays connected. The manager changes the subscription bound to that channel. Requests using the old ID and requests from the effect channel using the new ID are rejected. After Undo, the editor process discards the outstanding title reply from its old subscription and reads section timing through the new one. [Grant replacement diagram](#replace-the-read-and-edit-grant)

### Recover an OSTFP with independent participants

The same command also opens an OSTFP containing a WAV. A second manager saves a title change while the first manager has a pending local edit. Only the first manager can confirm discarding its reviewed revision. The separate editor and effect clients retain their subscriptions, reject queued views from the previous revision and refresh their assigned title or timing view. The next edit uses the reloaded SQLite token for a conditional Save. A new manager then reopens the exact ZIP, preserving the saved title, timing and audio. [Sequence diagram](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

To verify editing across SDK bindings, run `node examples/sdk/daw-extensions/shared-session-processes.mjs --python python`. The Python manager opens the same SQLite file. A competing JavaScript manager saves first, so Python's attempt against the inherited revision fails. Python retains its pending edit until the manager confirms discarding and reloading. It then saves a new title against the reloaded revision. A fresh JavaScript manager verifies the title and timing, the ZIP and WAV by SHA-256 and byte length, and the three successful Save receipts. It also checks that the rejected attempt has no receipt.

### Reopen a saved score after restarting the manager

The same command launches a first manager, saves the edited title to SQLite at session revision 2 and makes a further edit at revision 3 without saving it. After the first manager exits, a separate manager process opens the SQLite checkpoint. The example compares the recovered score bytes with the expected saved edit and checks that the checkpoint revision is unchanged by reopening.

```mermaid
sequenceDiagram
    participant Old as First manager
    participant Store as SQLite checkpoint
    participant New as New manager
    participant Client as New participant connection
    Old->>Store: Save the score at session revision 2
    Note over Old: Edit revision 3 in memory, then exit
    New->>Store: Open the saved score
    Store-->>New: Exact saved bytes
    Client->>New: Explicitly join with a fresh grant
    New-->>Client: New subscription and revision 1
```

The reopened document starts a fresh session at revision 1. Earlier subscription IDs are rejected. The SQLite checkpoint contains the score bytes. Undo history and uncommitted views belong to the former manager's memory. Native plug-in transport is a separate verification step. [Save and reopen draft](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

### Detect a save conflict between managers

The same command exercises two additional manager processes. One saves a different title. The other restores the exact bytes of the first saved title. The SQLite adapter compares the stored revision at each save and rejects both attempts by the first manager to overwrite the newer checkpoint. The first manager keeps its local unsaved edit and can still export it as a separate score.

```mermaid
sequenceDiagram
    participant A as Manager with an unsaved edit
    participant DB as SQLite checkpoint
    participant B as Other managers
    B->>DB: Save a different title at storage revision 3
    A->>DB: Try to save against storage revision 2
    DB-->>A: Conflict, keep revision 3
    B->>DB: Restore the original bytes at storage revision 4
    A->>DB: Try again against storage revision 2
    DB-->>A: Conflict, keep revision 4
```

The revision here belongs to the SQLite checkpoint. Each open session separately counts its own edits. [External session save API](../../../sdk/API_REFERENCE.md#share-an-external-ostf-session)

### Confirm a save when the reply is lost

The same command drops the response after the first SQLite save commits. The manager keeps the operation ID and the original save inputs. It asks SQLite for the stored receipt and marks the session revision saved after confirming that receipt. The example counts one write attempt and one receipt lookup. After later saves, an independent process still reads the first receipt with its original storage revision.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite adapter
    Manager->>Store: Conditional save with operation ID
    Note over Store: Save score and receipt in one transaction
    Store--xManager: Save reply is lost
    Manager->>Store: Look up receipt for the same operation
    Store-->>Manager: Confirm the original stored revision
```

With no matching receipt, the outcome remains unconfirmed. The adapter records receipts only for committed operations and binds them to the namespace, base revision, SHA-256 and byte length of the proposed content. [Storage API contract](../../../sdk/API_REFERENCE.md#sqlite-save-receipts)

### Recover a save after the manager stops

The same process example writes a small journal to SQLite before requesting the save. The journal retains the operation ID, base storage revision, SHA-256 and byte length. A separate manager starts after an interruption, looks up the receipt by that identity and reads the current checkpoint independently. The original proposed score buffer can be gone.

```mermaid
sequenceDiagram
    participant Old as First manager
    participant DB as SQLite
    participant New as Restarted manager
    Old->>DB: Record save identity and operation ID
    Old->>DB: Attempt the conditional save
    Note over Old: Stop before processing the result
    New->>DB: Read the journal and look up the operation receipt
    alt Matching receipt
        DB-->>New: Original storage revision
    else No receipt
        DB-->>New: Outcome unconfirmed
    end
```

The example stops the first manager both before and after committing a standalone Core score or an OSTFP containing audio. A later operation saving the same bytes leaves the first operation unconfirmed if its receipt is missing. An existing receipt still confirms the original Save after a later edit becomes current. Each lookup leaves storage unchanged. The restarted manager checks the bound WAV against the original fixture and opens the current title in a fresh session. [SQLite save receipt API](../../../sdk/API_REFERENCE.md#sqlite-save-receipts)

Run the same command with `--python python` to exercise both languages as the interrupted OSTFP writer. Independent JavaScript and Python processes read each journal and compare reports for the original operation and the current package before and after a later manager saves.

The exercise retains the proposed OSTFP in a separate SQLite checkpoint and verifies it against the journal before replaying the original operation. A missing ZIP or a different valid OSTFP leaves the saved checkpoint and receipt unchanged. With `--python python`, Python replays separate databases prepared by JavaScript and reports the same outcome, revision, ZIP and WAV for all five cases. [Replay diagram](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

The exercise also records two pending operations with the same ZIP and expected storage revision. Retrying either one first confirms only that operation. Retrying the other reports a conflict. [Two pending saves](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

### Read receipts across JavaScript and Python

After building the TypeScript SDK, run `PYTHONPATH=sdk/python/src python examples/sdk/daw-extensions/sqlite_save_receipt.py`. On PowerShell, set `$env:PYTHONPATH = "sdk/python/src"` before running the Python script. Each binding opens the same temporary SQLite file in a separate process and verifies the receipt written by the other.

```mermaid
sequenceDiagram
    participant JS as JavaScript process
    participant DB as SQLite file
    participant Py as Python process
    JS->>DB: Save the score as operation save-js
    Py->>DB: Read the save-js receipt at revision 1
    Py->>DB: Save the same score as operation save-python
    JS->>DB: Read the save-python receipt at revision 2
    JS->>DB: Read the original save-js receipt at revision 1
```

The score bytes are identical in both saves. The receipts remain distinct, and repeating either operation with identical inputs leaves the stored revision at 2. [Storage API contract](../../../sdk/API_REFERENCE.md#sqlite-save-receipts)
