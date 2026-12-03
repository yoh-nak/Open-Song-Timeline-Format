# Inspect draft track freeze declarations

When a DAW opens a project, it can show the channels that were saved as frozen and explain a stale Score or missing render declaration. This example uses a draft Production JSON and reads the active Score digest from the published-format mixer example.

```mermaid
flowchart LR
    Score["Active Score bytes"] --> Digest["SHA-256"]
    Production["Production JSON with trackFreezes"] --> Check["Inspect draft freeze declarations"]
    Digest --> Check
    Check --> State["Channel, render ID, end tick and issues"]
```

Build with `npm --prefix sdk/typescript run build` and run `node examples/sdk/track-freeze/inspect.mjs`. With the Python SDK installed or `sdk/python/src` on `PYTHONPATH`, run the following from the repository root.

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import inspect_draft_track_freezes

with ZipFile("examples/sdk/mixer-sends/two-sends.ostfp") as package:
    active_digest = sha256(package.read("score.ostf")).hexdigest()
production = Path("examples/sdk/track-freeze/production.draft.json").read_bytes()
inspection = inspect_draft_track_freezes(production, 65_536, active_digest)
print([(record.channel_id, record.end_tick, record.issues) for record in inspection.records])
# [('lead', 3840, ())]
```

The fixture illustrates a freeze declaration. Its asset metadata is borrowed from an existing recording for inspection. A host still needs to resolve the render through the Manifest and verify the audio and its duration before playback.

| Issue | Meaning |
|---|---|
| `stale-score` | The freeze digest or the Production Score binding differs from the supplied Score SHA-256. |
| `missing-channel` or `ambiguous-channel` | The owner does not resolve to exactly one Production channel. |
| `ineligible-channel` | The owner is outside the supported track kinds or lacks a positive declared channel count. |
| `missing-render-asset` or `ambiguous-render-asset` | The render ID does not resolve to exactly one Production asset declaration. |
| `invalid-render-declaration` | The declaration lacks the `audioSource` purpose, a valid digest, or positive channel, sample-rate or frame-count values. |
| `channel-count-mismatch` | The declared channel count differs between the mixer channel and render asset. |

Run `python examples/sdk/track-freeze/check.py` with the TypeScript build and Python SDK available to check the shared cases. [Draft specification](../../../spec/6.0/TRACK_FREEZE_DRAFT.md)
