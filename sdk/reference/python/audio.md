# Python · Interpret expression and process audio

演奏表現と信号処理を扱う。

[言語別索引 / Index](README.md)

## DraftDspFallbackReplacement

![DraftDspFallbackReplacement · class](../figures/python/api-DraftDspFallbackReplacement.svg)

~~~python
DraftDspFallbackReplacement
~~~

**公開メンバー / Members**

- `base_identity: ArtifactIdentity`
- `alternative_id: str`
- `previous_asset_id: str`
- `asset_id: str`
- `output_identity: ArtifactIdentity`
- `output: ByteSequence`

**この型を使う操作 / Used by** [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12)

## interpret_expression_velocity

![interpret_expression_velocity · function](../figures/python/api-interpret_expression_velocity.svg)

Evaluate one source-clock note velocity mapping after the host checks bound constraints.

~~~python
interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict
~~~

**呼び出し方 / Call** `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_expression.py#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

## render_portable_dsp_serial

![render_portable_dsp_serial · function](../figures/python/api-render_portable_dsp_serial.svg)

Render raw interleaved float64le frames and retain complete frames on a numerical failure.

**用途**　portable dsp serial — 指定した入力と処理条件から出力を計算する。

~~~python
render_portable_dsp_serial(project, graph_id, input_f64le, options)
~~~

**呼び出し方 / Call** `render_portable_dsp_serial(project, graph_id, input_f64le, options)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_render.py#L109) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L213)

## sample_expression_source_lane

![sample_expression_source_lane · function](../figures/python/api-sample_expression_source_lane.svg)

Sample a bound lane before destination selection or interpretation.

**用途**　expression source lane — 指定した位置で値を求める。

~~~python
sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict
~~~

**呼び出し方 / Call** `sample_expression_source_lane(project, lane_id, at_tick, max_points)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_expression.py#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sample-an-expression-source-lane) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L126)

## verify_draft_dsp_fallback_replacement

![verify_draft_dsp_fallback_replacement · function](../figures/python/api-verify_draft_dsp_fallback_replacement.svg)

Validate one authored replacement and return the captured candidate for host commit.

**用途**　draft dsp fallback replacement — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_dsp_fallback_replacement(source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> DraftDspFallbackReplacement
~~~

**呼び出し方 / Call** `verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)`

**戻り値 / Returns** `DraftDspFallbackReplacement`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
