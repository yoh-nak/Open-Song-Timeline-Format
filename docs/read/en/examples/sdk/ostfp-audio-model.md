<a id="ostfp-audio-model-validator"></a>
# Validate the Audio Model in an OSTFP project

[![English](../../../../images/nav/lang-en.svg)](ostfp-audio-model.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-audio-model.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-audio-model.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-audio-model.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/ostfp-audio-model.md)



## Fixed OSTFP 5.4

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

## Candidate OSTFP 2.0.0

Run the CLI from an installed SDK environment.

```sh
ostf-validate --audio-model --auto candidate.ostfp
```

In a host that already holds the archive bytes, pass them to the candidate SDK API. The TypeScript example uses the built SDK in a checkout.

```js
import { validateCandidateAudioModel } from "../../sdk/typescript/dist/index.js";

const audit = await validateCandidateAudioModel(source, limits);
for (const { documentPath, pointer, code } of audit.diagnostics) {
  console.log(documentPath, pointer, code);
}
for (const { renderId, blockedBy } of audit.deferredRenders) {
  console.log(renderId, blockedBy.pointer);
}
```

```python
from ostf_sdk import validate_candidate_audio_model

audit = validate_candidate_audio_model(source, limits)
for finding in audit.diagnostics:
    print(finding.document_path, finding.pointer, finding.code)
for render in audit.deferred_renders:
    print(render.render_id, render.blocked_by.pointer)
```

For a structurally valid STFT representation with neither local binding, the report lists two `SDK.UNRESOLVED_RESOURCE` findings. The JSON Pointers end in `/assetId` and `/stft/windowAssetId`, in that order. The dependent Render's `blockedBy` entry refers to the first finding. The CLI returns exit code 1. ZIP and Manifest errors can stop inspection before Audio Model diagnostics are collected.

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
