<a id="python--interpret-expression-and-process-audio"></a>
# Python · Interpretar la expresión y procesar audio

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/audio.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/audio.md)



Interpretar la expresión y procesar audio

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [DraftDspFallbackReplacement](#draftdspfallbackreplacement) | Revisa la sustitución de un render de respaldo de DSP obsoleto. | Compara el respaldo existente con la sustitución propuesta antes de decidir si la aceptas. |
| [interpret_expression_velocity](#interpret_expression_velocity) | Usar la expresión para proponer una velocidad MIDI. | Evalúa la velocidad para las condiciones de Expression compatibles. Para editar la nota guardada, usa una operación de escritura. |
| [preflight_portable_dsp_serial](#preflight_portable_dsp_serial) | Comprobar un grafo DSP guardado antes de cargar el audio | Comprueba las entradas principal y de detección, los fotogramas y los límites de recursos, e identifica el archivo original y el documento DSP para el renderizado offline. |
| [render_portable_dsp_serial](#render_portable_dsp_serial) | Procesar audio con un grafo DSP guardado y suministrar al compresor una señal de detector independiente si hace falta | Obtiene PCM procesado, compensación y longitud de cola a partir de PCM flotante con la frecuencia y los canales del grafo. El detector externo se indica mediante el ID del puerto. |
| [sample_expression_source_lane](#sample_expression_source_lane) | Leer un carril de expresión en una posición de la partitura. | Evalúa la pista de automatización compatible según la interpolación guardada antes de aplicar el valor a su destino. |
| [verify_draft_dsp_fallback_replacement](#verify_draft_dsp_fallback_replacement) | Revisa la sustitución de un render de respaldo de DSP obsoleto. | Compara el respaldo existente con la sustitución propuesta antes de decidir si la aceptas. |

## DraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/python/audio.md#draftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/python/audio.md#draftdspfallbackreplacement)

**Cuándo usarla**　Revisa la sustitución de un render de respaldo de DSP obsoleto.

**Qué se obtiene**　Compara el respaldo existente con la sustitución propuesta antes de decidir si la aceptas.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

~~~python
DraftDspFallbackReplacement
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `alternative_id: str` | — |
| `previous_asset_id: str` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |

**Usado por** [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12)

## interpret_expression_velocity

[EN](../../../../en/sdk/reference/python/audio.md#interpret_expression_velocity) · [JA](../../../../ja/sdk/reference/python/audio.md#interpret_expression_velocity) · [ZH](../../../../zh/sdk/reference/python/audio.md#interpret_expression_velocity)

**Cuándo usarla**　Determina la velocidad MIDI resultante a partir de las notas y la expresión escrita.

**Qué se obtiene**　Evalúa la velocidad para las condiciones de Expression compatibles. Para editar la nota guardada, usa una operación de escritura.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound) · [Core](../../../../../OVERVIEW.es.md#core)

![El aumento de la energía de la melodía y la velocidad del primer sonido.](../../../../../images/api/es/expression.svg)

El eje horizontal muestra el tiempo de la partitura en ticks. Los puntos son muestras de energía. Según la regla de esta canción, la primera muestra (0,25) propone una velocidad de 60. La nota conserva su valor guardado de 80.

Evaluar una nota de la velocidad de la mapeo de un reloj de fuente después de que el anfitrión verifice las restricciones vinculadas.

~~~python
interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict
~~~

**Llamada** `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)`

**Devuelve** `dict`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L221) · [Contrato de la operación](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity)

## preflight_portable_dsp_serial

[EN](../../../../en/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [JA](../../../../ja/sdk/reference/python/audio.md#preflight_portable_dsp_serial) · [ZH](../../../../zh/sdk/reference/python/audio.md#preflight_portable_dsp_serial)

**Cuándo usarla**　Comprobar un grafo DSP guardado antes de cargar el audio.

**Qué se obtiene**　Comprueba las entradas principal y de detección, los fotogramas y los límites de recursos, e identifica el archivo original y el documento DSP para el renderizado offline.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Valida una ejecución offline acotada sin suministrar ni procesar PCM.

~~~python
preflight_portable_dsp_serial(project, graph_id, options)
~~~

**Llamada** `preflight_portable_dsp_serial(project, graph_id, options)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L690) · [Ejemplo de uso](../../../../../../examples/sdk/check-dsp-parameter-contract.py#L302)

## render_portable_dsp_serial

[EN](../../../../en/sdk/reference/python/audio.md#render_portable_dsp_serial) · [JA](../../../../ja/sdk/reference/python/audio.md#render_portable_dsp_serial) · [ZH](../../../../zh/sdk/reference/python/audio.md#render_portable_dsp_serial)

**Cuándo usarla**　Procesar audio con un grafo DSP guardado y suministrar al compresor una señal de detector independiente si hace falta.

**Qué se obtiene**　Obtiene PCM procesado, compensación y longitud de cola a partir de PCM flotante con la frecuencia y los canales del grafo. El detector externo se indica mediante el ID del puerto.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

![Ejemplo de entrada y salida del canal izquierdo a través de genes de línea recta y del diale](../../../../../images/api/es/serial-delay.svg)

El eje horizontal cuenta fotogramas. Las entradas +1 y +0,25 aparecen dos fotogramas después como −2 y −0,5. El diagrama muestra la salida sin compensar, incluida la cola.

Render los cuadros cruos interleaved float64le y mantener los cuadros completos en un fracaso numérico.

~~~python
render_portable_dsp_serial(project, graph_id, input_f64le, options)
~~~

**Llamada** `render_portable_dsp_serial(project, graph_id, input_f64le, options)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L713) · [Contrato de la operación](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.py#L69)

## sample_expression_source_lane

[EN](../../../../en/sdk/reference/python/audio.md#sample_expression_source_lane) · [JA](../../../../ja/sdk/reference/python/audio.md#sample_expression_source_lane) · [ZH](../../../../zh/sdk/reference/python/audio.md#sample_expression_source_lane)

**Cuándo usarla**　Lee una curva de expresión en un tick concreto.

**Qué se obtiene**　Evalúa la pista de automatización compatible según la interpolación guardada antes de aplicar el valor a su destino.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

![El aumento de la energía de la melodía y la velocidad del primer sonido.](../../../../../images/api/es/expression.svg)

El eje horizontal muestra el tiempo de la partitura en ticks. Los puntos son muestras de energía. Según la regla de esta canción, la primera muestra (0,25) propone una velocidad de 60. La nota conserva su valor guardado de 80.

Mostrar una línea ligada antes de la selección o interpretación del destino.

~~~python
sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict
~~~

**Llamada** `sample_expression_source_lane(project, lane_id, at_tick, max_points)`

**Devuelve** `dict`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_expression.py#L65) · [Contrato de la operación](../../API_REFERENCE.md#sample-an-expression-source-lane) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L232)

## verify_draft_dsp_fallback_replacement

[EN](../../../../en/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [JA](../../../../ja/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/audio.md#verify_draft_dsp_fallback_replacement)

**Cuándo usarla**　Revisa la sustitución de un render de respaldo de DSP obsoleto.

**Qué se obtiene**　Compara el respaldo existente con la sustitución propuesta antes de decidir si la aceptas.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Validar una sustitución autorizada y devolver al candidato capturado para el comité de huésped.

~~~python
verify_draft_dsp_fallback_replacement(source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> DraftDspFallbackReplacement
~~~

**Llamada** `verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)`

**Devuelve** `DraftDspFallbackReplacement`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) · [Contrato de la operación](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
