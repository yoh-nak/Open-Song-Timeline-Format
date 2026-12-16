<a id="python--interpret-expression-and-process-audio"></a>
# Python · 解释演奏表情与处理音频

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](audio.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/audio.md)



解释演奏表情与处理音频

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [DraftDspFallbackReplacement](#draftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [interpret_expression_velocity](#interpret_expression_velocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [preflight_portable_dsp_serial](#preflight_portable_dsp_serial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [render_portable_dsp_serial](#render_portable_dsp_serial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sample_expression_source_lane](#sample_expression_source_lane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [verify_draft_dsp_fallback_replacement](#verify_draft_dsp_fallback_replacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |

## DraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/python/audio.md#draftdspfallbackreplacement)

**使用场景**　事先检查替换过期 DSP 备用音频的提案。

**可以获得什么**　检查已有备用与替换候选的对应关系，辅助决定是否采纳。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~python
DraftDspFallbackReplacement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `alternative_id: str` | — |
| `previous_asset_id: str` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |

**使用的** [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement)

[声明](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12)

## interpret_expression_velocity

[EN](../../../../en/sdk/reference/python/audio.md#interpret_expression_velocity) · [JA](../../../../ja/sdk/reference/python/audio.md#interpret_expression_velocity) · [ES](../../../../es/sdk/reference/python/audio.md#interpret_expression_velocity)

**使用场景**　综合谱面力度和表情指定，确定音符发声时的力度。

**可以获得什么**　在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound) · [Core](../../../../../OVERVIEW.zh.md#core)

![旋律的能量列的上升和速度的第一声音的提议](../../../../../images/api/zh/expression.svg)

横轴是谱面上的 tick，点为能量采样值。按本曲的规则，首个采样值 0.25 产生力度 60 的建议，谱面上已保存的音符力度仍为 80。

评估一个源时刻记录速度地图后,主机检查限制。

~~~python
interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict
~~~

**调用方式** `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)`

**返回值** `dict`

[声明](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L221) · [操作约定](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity)

## preflight_portable_dsp_serial

[EN](../../../../en/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [JA](../../../../ja/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [ES](../../../../es/sdk/reference/python/audio.md#preflight_portable_dsp_serial)

**使用场景**　在加载音频之前检查已保存的 DSP 图。

**可以获得什么**　检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

在不提供或处理 PCM 的情况下验证有资源上限的离线调用。

~~~python
preflight_portable_dsp_serial(project, graph_id, options)
~~~

**调用方式** `preflight_portable_dsp_serial(project, graph_id, options)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L690) · [调用示例](../../../../../../examples/sdk/check-dsp-parameter-contract.py#L302)

## render_portable_dsp_serial

[EN](../../../../en/sdk/reference/python/audio.md#render_portable_dsp_serial) · [JA](../../../../ja/sdk/reference/python/audio.md#render_portable_dsp_serial) · [ES](../../../../es/sdk/reference/python/audio.md#render_portable_dsp_serial)

**使用场景**　用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号。

**可以获得什么**　从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

![通过直线基因和迪莱的左频道输入和输出样本](../../../../../images/api/zh/serial-delay.svg)

横轴为帧号。输入 +1 和 +0.25 在两帧后变为 −2 和 −0.5。图中为包含尾音的原始渲染输出。

Render 原料中间流动的 float64le 框架,并在数字故障上保持完整的框架。

~~~python
render_portable_dsp_serial(project, graph_id, input_f64le, options)
~~~

**调用方式** `render_portable_dsp_serial(project, graph_id, input_f64le, options)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L713) · [操作约定](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [调用示例](../../../../../../examples/sdk/check-adoption.py#L69)

## sample_expression_source_lane

[EN](../../../../en/sdk/reference/python/audio.md#sample_expression_source_lane) · [JA](../../../../ja/sdk/reference/python/audio.md#sample_expression_source_lane) · [ES](../../../../es/sdk/reference/python/audio.md#sample_expression_source_lane)

**使用场景**　读取指定 tick 的表情曲线值。

**可以获得什么**　按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

![旋律的能量列的上升和速度的第一声音的提议](../../../../../images/api/zh/expression.svg)

横轴是谱面上的 tick，点为能量采样值。按本曲的规则，首个采样值 0.25 产生力度 60 的建议，谱面上已保存的音符力度仍为 80。

在目的地选择或解释之前,展示一个线条。

~~~python
sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict
~~~

**调用方式** `sample_expression_source_lane(project, lane_id, at_tick, max_points)`

**返回值** `dict`

[声明](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L65) · [操作约定](../../API_REFERENCE.md#sample-an-expression-source-lane) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L211)

## verify_draft_dsp_fallback_replacement

[EN](../../../../en/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [JA](../../../../ja/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement)

**使用场景**　事先检查替换过期 DSP 备用音频的提案。

**可以获得什么**　检查已有备用与替换候选的对应关系，辅助决定是否采纳。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

确认一个被授权的替代,并将被捕的候选人返回主持人。

~~~python
verify_draft_dsp_fallback_replacement(source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> DraftDspFallbackReplacement
~~~

**调用方式** `verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)`

**返回值** `DraftDspFallbackReplacement`

[声明](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) · [操作约定](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
