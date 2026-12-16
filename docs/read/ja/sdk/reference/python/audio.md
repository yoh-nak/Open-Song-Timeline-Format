<a id="python--interpret-expression-and-process-audio"></a>
# Python · 演奏表現と信号処理を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/audio.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/audio.md)



演奏表現と信号処理を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [DraftDspFallbackReplacement](#draftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |
| [interpret_expression_velocity](#interpret_expression_velocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [preflight_portable_dsp_serial](#preflight_portable_dsp_serial) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [render_portable_dsp_serial](#render_portable_dsp_serial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [sample_expression_source_lane](#sample_expression_source_lane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [verify_draft_dsp_fallback_replacement](#verify_draft_dsp_fallback_replacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |

## DraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/python/audio.md#draftdspfallbackreplacement)

**使う場面**　古くなったDSPの代替音声を置き換える案を事前点検したい。

**得られるもの**　既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~python
DraftDspFallbackReplacement
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `alternative_id: str` | — |
| `previous_asset_id: str` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |

**この型を使う操作** [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12)

## interpret_expression_velocity

[EN](../../../../en/sdk/reference/python/audio.md#interpret_expression_velocity) · [ES](../../../../es/sdk/reference/python/audio.md#interpret_expression_velocity) · [ZH](../../../../zh/sdk/reference/python/audio.md#interpret_expression_velocity)

**使う場面**　譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい。

**得られるもの**　対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound) · [Core](../../../../../OVERVIEW.ja.md#core)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../../../../../images/api/ja/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。この曲の規則では最初の値0.25からベロシティ60を提案します。譜面に保存された値は80のままです。

ホストが制限をチェックした後、1 つのソース時刻の速度マッピングを評価します。

~~~python
interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict
~~~

**呼び出し方** `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)`

**戻り値** `dict`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L221) · [操作の契約](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity)

## preflight_portable_dsp_serial

[EN](../../../../en/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [ES](../../../../es/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [ZH](../../../../zh/sdk/reference/python/audio.md#preflight_portable_dsp_serial)

**使う場面**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

PCMの供給や処理を行わず、上限付きのオフライン実行を検証します。

~~~python
preflight_portable_dsp_serial(project, graph_id, options)
~~~

**呼び出し方** `preflight_portable_dsp_serial(project, graph_id, options)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L690) · [実際の呼び出し](../../../../../../examples/sdk/check-dsp-parameter-contract.py#L302)

## render_portable_dsp_serial

[EN](../../../../en/sdk/reference/python/audio.md#render_portable_dsp_serial) · [ES](../../../../es/sdk/reference/python/audio.md#render_portable_dsp_serial) · [ZH](../../../../zh/sdk/reference/python/audio.md#render_portable_dsp_serial)

**使う場面**　保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい。

**得られるもの**　サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

![直列ゲインとディレイを通した左チャンネルの入力・出力サンプル](../../../../../images/api/ja/serial-delay.svg)

横軸はフレーム番号です。入力の +1 と +0.25 が2フレーム後に −2 と −0.5 になります。図はテールを含む生のレンダー出力です。

Render raw interleaved float64le フレームと数値の故障で完全なフレームを維持します。

~~~python
render_portable_dsp_serial(project, graph_id, input_f64le, options)
~~~

**呼び出し方** `render_portable_dsp_serial(project, graph_id, input_f64le, options)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L713) · [操作の契約](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.py#L69)

## sample_expression_source_lane

[EN](../../../../en/sdk/reference/python/audio.md#sample_expression_source_lane) · [ES](../../../../es/sdk/reference/python/audio.md#sample_expression_source_lane) · [ZH](../../../../zh/sdk/reference/python/audio.md#sample_expression_source_lane)

**使う場面**　あるtickで表情カーブが指している値を読みたい。

**得られるもの**　対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../../../../../images/api/ja/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。この曲の規則では最初の値0.25からベロシティ60を提案します。譜面に保存された値は80のままです。

目的地の選択または解釈の前に結合線を示す。

~~~python
sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict
~~~

**呼び出し方** `sample_expression_source_lane(project, lane_id, at_tick, max_points)`

**戻り値** `dict`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L65) · [操作の契約](../../API_REFERENCE.md#sample-an-expression-source-lane) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L211)

## verify_draft_dsp_fallback_replacement

[EN](../../../../en/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement)

**使う場面**　古くなったDSPの代替音声を置き換える案を事前点検したい。

**得られるもの**　既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

著作権者1名の置き換えを有効にし、ホスト委員会への捕獲候補者を返します。

~~~python
verify_draft_dsp_fallback_replacement(source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> DraftDspFallbackReplacement
~~~

**呼び出し方** `verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)`

**戻り値** `DraftDspFallbackReplacement`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) · [操作の契約](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
