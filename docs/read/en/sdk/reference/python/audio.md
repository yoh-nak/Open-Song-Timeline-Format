# Python · Interpret expression and process audio

[![English](../../../../../images/nav/lang-en.svg)](audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/audio.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/audio.md)



Interpret expression and process audio

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [DraftDspFallbackReplacement](#draftdspfallbackreplacement) | Preview replacing a stale DSP fallback render. | Compare the existing fallback with its proposed replacement before deciding on adoption. |
| [interpret_expression_velocity](#interpret_expression_velocity) | Use expression to propose a MIDI note velocity. | Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note. |
| [preflight_portable_dsp_serial](#preflight_portable_dsp_serial) | Check a saved DSP graph before loading audio | Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render. |
| [render_portable_dsp_serial](#render_portable_dsp_serial) | Process audio with a saved DSP graph and optionally give the compressor a separate detector signal | Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID. |
| [sample_expression_source_lane](#sample_expression_source_lane) | Read an expression lane at a score position. | Evaluate the supported lane with its saved interpolation rule before applying the value to its target. |
| [verify_draft_dsp_fallback_replacement](#verify_draft_dsp_fallback_replacement) | Preview replacing a stale DSP fallback render. | Compare the existing fallback with its proposed replacement before deciding on adoption. |

## DraftDspFallbackReplacement

[JA](../../../../ja/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/python/audio.md#draftdspfallbackreplacement)

**When to use**　Preview replacing a stale DSP fallback render.

**What you get**　Compare the existing fallback with its proposed replacement before deciding on adoption.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~python
DraftDspFallbackReplacement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `alternative_id: str` | — |
| `previous_asset_id: str` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |

**Used by** [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12)

## interpret_expression_velocity

[JA](../../../../ja/sdk/reference/python/audio.md#interpret_expression_velocity) · [ES](../../../../es/sdk/reference/python/audio.md#interpret_expression_velocity) · [ZH](../../../../zh/sdk/reference/python/audio.md#interpret_expression_velocity)

**When to use**　Determine sounding velocity from authored notes and expression.

**What you get**　Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound) · [Core](../../../../../OVERVIEW.md#core)

![Melody's energy rains rise and the speed to the first sound.](../../../../../../sdk/reference/music/expression.svg)

The horizontal axis is score time in ticks. Each point is an energy sample. Under this song’s rule, the first sample (0.25) proposes velocity 60, while the note’s saved velocity remains 80.

Evaluate one source-clock note velocity mapping after the host checks bound constraints.

~~~python
interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict
~~~

**Call** `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)`

**Returns** `dict`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L221) · [Operation contract](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity)

## preflight_portable_dsp_serial

[JA](../../../../ja/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [ES](../../../../es/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [ZH](../../../../zh/sdk/reference/python/audio.md#preflight_portable_dsp_serial)

**When to use**　Check a saved DSP graph before loading audio.

**What you get**　Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

Validate a bounded offline invocation without supplying or processing PCM.

~~~python
preflight_portable_dsp_serial(project, graph_id, options)
~~~

**Call** `preflight_portable_dsp_serial(project, graph_id, options)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L690) · [Usage example](../../../../../../examples/sdk/check-dsp-parameter-contract.py#L302)

## render_portable_dsp_serial

[JA](../../../../ja/sdk/reference/python/audio.md#render_portable_dsp_serial) · [ES](../../../../es/sdk/reference/python/audio.md#render_portable_dsp_serial) · [ZH](../../../../zh/sdk/reference/python/audio.md#render_portable_dsp_serial)

**When to use**　Process audio with a saved DSP graph and optionally give the compressor a separate detector signal.

**What you get**　Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

![Examples of input and output of the left channel through straight line genes and delays.](../../../../../../sdk/reference/music/serial-delay.svg)

The horizontal axis counts frames. The input values +1 and +0.25 appear two frames later as −2 and −0.5. The plot shows the raw render including the tail.

Render raw interleaved float64le frames and retain complete frames on a numerical failure.

~~~python
render_portable_dsp_serial(project, graph_id, input_f64le, options)
~~~

**Call** `render_portable_dsp_serial(project, graph_id, input_f64le, options)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L713) · [Operation contract](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [Usage example](../../../../../../examples/sdk/check-adoption.py#L69)

## sample_expression_source_lane

[JA](../../../../ja/sdk/reference/python/audio.md#sample_expression_source_lane) · [ES](../../../../es/sdk/reference/python/audio.md#sample_expression_source_lane) · [ZH](../../../../zh/sdk/reference/python/audio.md#sample_expression_source_lane)

**When to use**　Read an expression curve at a particular tick.

**What you get**　Evaluate the supported lane with its saved interpolation rule before applying the value to its target.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

![Melody's energy rains rise and the speed to the first sound.](../../../../../../sdk/reference/music/expression.svg)

The horizontal axis is score time in ticks. Each point is an energy sample. Under this song’s rule, the first sample (0.25) proposes velocity 60, while the note’s saved velocity remains 80.

Sample a bound lane before destination selection or interpretation.

~~~python
sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict
~~~

**Call** `sample_expression_source_lane(project, lane_id, at_tick, max_points)`

**Returns** `dict`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L65) · [Operation contract](../../API_REFERENCE.md#sample-an-expression-source-lane) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L211)

## verify_draft_dsp_fallback_replacement

[JA](../../../../ja/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement)

**When to use**　Preview replacing a stale DSP fallback render.

**What you get**　Compare the existing fallback with its proposed replacement before deciding on adoption.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

Validate one authored replacement and return the captured candidate for host commit.

~~~python
verify_draft_dsp_fallback_replacement(source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> DraftDspFallbackReplacement
~~~

**Call** `verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)`

**Returns** `DraftDspFallbackReplacement`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) · [Operation contract](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
