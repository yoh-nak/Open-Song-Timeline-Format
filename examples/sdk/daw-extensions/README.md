# Read and follow a song from two DAW extensions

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

## Manage an external session

Two participant clients share an external Core score without using the DAW as an OSTF host. Both can propose a title edit, while a third client receives only section timings. One manager applies the explicitly confirmed operation by invoking the existing scoped Core title writer. The other editor reads the new title and cannot apply a proposal based on the previous revision. The manager can Undo to the original bytes and export them to a standalone score under a new name.

```sh
npm --prefix sdk/typescript run build
node examples/sdk/daw-extensions/shared-session.mjs
PYTHONPATH=sdk/python/src python examples/sdk/daw-extensions/shared_session.py
```

On PowerShell, set `$env:PYTHONPATH = "sdk/python/src"` on its own line before running the Python example. The save exercise uses SQLite as the bound storage adapter. A second database connection changes the row, and the manager's conditional update refuses to overwrite it. The example uses exclusive creation for its export and leaves the input Core file unchanged. External process transport and filesystem compare-and-replace adapters require separate integration.
