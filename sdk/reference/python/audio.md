# Python · Interpret expression and process audio

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/audio.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/audio.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/audio.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/audio.md)

演奏表現と信号処理を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [DraftDspFallbackReplacement](#draftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [interpret_expression_velocity](#interpret_expression_velocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [preflight_portable_dsp_serial](#preflight_portable_dsp_serial) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [render_portable_dsp_serial](#render_portable_dsp_serial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [sample_expression_source_lane](#sample_expression_source_lane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [verify_draft_dsp_fallback_replacement](#verify_draft_dsp_fallback_replacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |

## DraftDspFallbackReplacement

**使う場面 / When to use**　古くなったDSPの代替音声を置き換える案を事前点検したい。

**得られるもの / Outcome**　既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

~~~python
DraftDspFallbackReplacement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `alternative_id: str` | — |
| `previous_asset_id: str` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |

**この型を使う操作 / Used by** [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12)

## interpret_expression_velocity

**使う場面 / When to use**　譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい。

**得られるもの / Outcome**　対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound) · [Core](../../../docs/OVERVIEW.md#core)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../music/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。最初の0.25をこの曲の規則で変換するとベロシティ案は60。譜面に保存された値は80です。 The sampled energy drives a velocity proposal while the original note keeps its saved velocity.

Evaluate one source-clock note velocity mapping after the host checks bound constraints.

~~~python
interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict
~~~

**呼び出し方 / Call** `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_expression.py#L221) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity)

## preflight_portable_dsp_serial

**使う場面 / When to use**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの / Outcome**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

Validate a bounded offline invocation without supplying or processing PCM.

~~~python
preflight_portable_dsp_serial(project, graph_id, options)
~~~

**呼び出し方 / Call** `preflight_portable_dsp_serial(project, graph_id, options)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_render.py#L690) · [実際の呼び出し / Example](../../../examples/sdk/check-dsp-parameter-contract.py#L302)

## render_portable_dsp_serial

**使う場面 / When to use**　保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい。

**得られるもの / Outcome**　サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

![直列ゲインとディレイを通した左チャンネルの入力・出力サンプル](../music/serial-delay.svg)

横軸はフレーム番号。入力の +1 と +0.25 が2フレーム後に −2 と −0.5 になります。図はテールを含む生のレンダー出力です。 The raw output inverts and doubles the input two frames later, including the tail.

Render raw interleaved float64le frames and retain complete frames on a numerical failure.

~~~python
render_portable_dsp_serial(project, graph_id, input_f64le, options)
~~~

**呼び出し方 / Call** `render_portable_dsp_serial(project, graph_id, input_f64le, options)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_render.py#L713) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.py#L69)

## sample_expression_source_lane

**使う場面 / When to use**　あるtickで表情カーブが指している値を読みたい。

**得られるもの / Outcome**　対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../music/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。最初の0.25をこの曲の規則で変換するとベロシティ案は60。譜面に保存された値は80です。 The sampled energy drives a velocity proposal while the original note keeps its saved velocity.

Sample a bound lane before destination selection or interpretation.

~~~python
sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict
~~~

**呼び出し方 / Call** `sample_expression_source_lane(project, lane_id, at_tick, max_points)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_expression.py#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sample-an-expression-source-lane) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L232)

## verify_draft_dsp_fallback_replacement

**使う場面 / When to use**　古くなったDSPの代替音声を置き換える案を事前点検したい。

**得られるもの / Outcome**　既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

Validate one authored replacement and return the captured candidate for host commit.

~~~python
verify_draft_dsp_fallback_replacement(source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> DraftDspFallbackReplacement
~~~

**呼び出し方 / Call** `verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)`

**戻り値 / Returns** `DraftDspFallbackReplacement`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
