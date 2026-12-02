# Read and follow a song from two DAW extensions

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
