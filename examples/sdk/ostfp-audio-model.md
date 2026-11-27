# OSTFP 5.4 Audio Model validator

Use the same archive bytes and ZIP limits as the package reader.

```js
import { validateOstfpAudioModel } from "../../sdk/typescript/dist/index.js";
const { diagnostics, deferredRenders } = await validateOstfpAudioModel(source, limits);
```

```python
from ostf_sdk import validate_ostfp_audio_model

audit = validate_ostfp_audio_model(source, limits)
diagnostics, deferred_renders = audit.diagnostics, audit.deferred_renders
```

The audit reports Production member paths and JSON Pointers. A stale Score pin is reported at the Render's scoreSha256 field. A deferred Render carries its blocking diagnostic. ZIP and unrelated package opening errors can raise SDK errors.

## Checking saved Render selection across a Visit

On a draft OSTFP view, call the method with the authored plan and Visit IDs. For example, use a work limit of 1000 and an interval limit of 32.

```js
const { checkedIntervals, visitEndTick } =
  draft.validateVisitAudioModel("linear", "first", 1000, 32);
```

```python
checked_intervals, visit_end_tick = draft.validate_visit_audio_model("linear", "first", 1000, 32)
```

A Comp can activate a replacement after the Visit's first Tick. The interval check reports a conflict if the covered original still plays at the replacement's start.

For a replacement beginning at Visit Tick 1 and ending at Tick 2, an overlap with the original is reported as an AudioModelPlaybackError with reason selection-conflict and interval [1, 2). An inactive Comp may retain an unresolved edit plan output. If a Visit activates it over the same interval, the error reason is unresolved-plan.

If a step mute lane opens an ordinary saved Render output at Tick 1 and mutes it again at Tick 2, the interval audit reports participant-mute-automation for [1, 2). A lane that leaves the output muted throughout the Visit does not activate the Render.
