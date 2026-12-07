<a id="typescript--interpret-expression-and-process-audio"></a>
# TypeScript · Interpretar la expresión y procesar audio

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/audio.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/audio.md)



Interpretar la expresión y procesar audio

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ExpressionVelocityReview](#expressionvelocityreview) | Usar la expresión para proponer una velocidad MIDI. | Evalúa la velocidad para las condiciones de Expression compatibles. Para editar la nota guardada, usa una operación de escritura. |
| [interpretExpressionVelocity](#interpretexpressionvelocity) | Usar la expresión para proponer una velocidad MIDI. | Evalúa la velocidad para las condiciones de Expression compatibles. Para editar la nota guardada, usa una operación de escritura. |
| [renderPortableDspSerial](#renderportabledspserial) | Aplicar ganancia, retardo, recorte duro o saturación suave guardados al audio | Aporta PCM en coma flotante con frecuencia y canales compatibles. Obtén el PCM procesado, la compensación, la cola y, en salidas parciales, los frames completados. |
| [sampleExpressionSourceLane](#sampleexpressionsourcelane) | Leer un carril de expresión en una posición de la partitura. | Evalúa la pista de automatización compatible según la interpolación guardada antes de aplicar el valor a su destino. |
| [SerialDspInvocation](#serialdspinvocation) | Define el formato PCM y los límites antes de ejecutar una cadena DSP en serie. | Especifica la frecuencia de muestreo, los canales, el tratamiento de la cola y los límites de frames procesados y retardo. |
| [verifyDraftDspFallbackReplacement](#verifydraftdspfallbackreplacement) | Revisa la sustitución de un render de respaldo de DSP obsoleto. | Compara el respaldo existente con la sustitución propuesta antes de decidir si la aceptas. |

## ExpressionVelocityReview

[EN](../../../../en/sdk/reference/typescript/audio.md#expressionvelocityreview) · [JA](../../../../ja/sdk/reference/typescript/audio.md#expressionvelocityreview) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#expressionvelocityreview)

**Cuándo usarla**　Determina la velocidad MIDI resultante a partir de las notas y la expresión escrita.

**Qué se obtiene**　Evalúa la velocidad para las condiciones de Expression compatibles. Para editar la nota guardada, usa una operación de escritura.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type ExpressionVelocityReview = Readonly<{ archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number; }>
~~~

**Usado por** [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)

[Declaración](../../../../../../sdk/typescript/src/expression.ts#L172)

## interpretExpressionVelocity

[EN](../../../../en/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [JA](../../../../ja/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#interpretexpressionvelocity)

**Cuándo usarla**　Determina la velocidad MIDI resultante a partir de las notas y la expresión escrita.

**Qué se obtiene**　Evalúa la velocidad para las condiciones de Expression compatibles. Para editar la nota guardada, usa una operación de escritura.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound) · [Core](../../../../../OVERVIEW.es.md#core)

![El aumento de la energía de la melodía y la velocidad del primer sonido.](../../../../../images/api/es/expression.svg)

El eje horizontal muestra el tiempo de la partitura en ticks. Los puntos son muestras de energía. Según la regla de esta canción, la primera muestra (0,25) propone una velocidad de 60. La nota conserva su valor guardado de 80.

Evaluar un mapa de velocidad de una sola fuente-horario con una revisión de host de los límites limitados.

~~~typescript
interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string, reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>
~~~

**Llamada** `await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)`

**Devuelve** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[Declaración](../../../../../../sdk/typescript/src/expression.ts#L177) · [Contrato de la operación](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L191)

## renderPortableDspSerial

[EN](../../../../en/sdk/reference/typescript/audio.md#renderportabledspserial) · [JA](../../../../ja/sdk/reference/typescript/audio.md#renderportabledspserial) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#renderportabledspserial)

**Cuándo usarla**　Aplicar ganancia, retardo, recorte duro o saturación suave guardados al audio.

**Qué se obtiene**　Aporta PCM en coma flotante con frecuencia y canales compatibles. Obtén el PCM procesado, la compensación, la cola y, en salidas parciales, los frames completados.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

![Ejemplo de entrada y salida del canal izquierdo a través de genes de línea recta y del diale](../../../../../images/api/es/serial-delay.svg)

El eje horizontal cuenta fotogramas. Las entradas +1 y +0,25 aparecen dos fotogramas después como −2 y −0,5. El diagrama muestra la salida sin compensar, incluida la cola.

Ejecutar una invocación de gráficos crudos frescos en la entrada float64le interleaved explicitamente suministrada.

~~~typescript
renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, inputF64le: Uint8Array, options: SerialDspInvocation): Promise<{ status: "partial" | "complete"; failure: { frame: number; channel: number; nodeId: string | null; } | null; archiveIdentity: Readonly<ArtifactIdentity>; ... 9 more ...; output: ByteSequence; }>
~~~

**Llamada** `await renderPortableDspSerial(project, graphId, inputF64le, options)`

**Devuelve** `Promise<{ status: "partial" | "complete"; failure: { frame: number; channel: number; nodeId: string | null; } | null; archiveIdentity: Readonly<ArtifactIdentity>; ... 9 more ...; output: ByteSequence; }>`

[Declaración](../../../../../../sdk/typescript/src/dsp-render.ts#L367) · [Contrato de la operación](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [Ejemplo de uso](../../../../../../examples/sdk/compare-high-pass-biquad.mjs#L57)

## sampleExpressionSourceLane

[EN](../../../../en/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [JA](../../../../ja/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#sampleexpressionsourcelane)

**Cuándo usarla**　Lee una curva de expresión en un tick concreto.

**Qué se obtiene**　Evalúa la pista de automatización compatible según la interpolación guardada antes de aplicar el valor a su destino.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

![El aumento de la energía de la melodía y la velocidad del primer sonido.](../../../../../images/api/es/expression.svg)

El eje horizontal muestra el tiempo de la partitura en ticks. Los puntos son muestras de energía. Según la regla de esta canción, la primera muestra (0,25) propone una velocidad de 60. La nota conserva su valor guardado de 80.

Mostrar una línea ligada en su reloj de fuente, antes de la selección o interpretación del destino.

~~~typescript
sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>
~~~

**Llamada** `await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)`

**Devuelve** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[Declaración](../../../../../../sdk/typescript/src/expression.ts#L50) · [Contrato de la operación](../../API_REFERENCE.md#sample-an-expression-source-lane) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L157)

## SerialDspInvocation

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdspinvocation) · [JA](../../../../ja/sdk/reference/typescript/audio.md#serialdspinvocation) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdspinvocation)

**Cuándo usarla**　Define el formato PCM y los límites antes de ejecutar una cadena DSP en serie.

**Qué se obtiene**　Especifica la frecuencia de muestreo, los canales, el tratamiento de la cola y los límites de frames procesados y retardo.

**Área de OSTF**　[Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

~~~typescript
SerialDspInvocation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sampleRateHz: number` | — |
| `channels: 1 \| 2` | — |
| `includeTail: boolean` | — |
| `maxFrames: number` | — |
| `maxNodeSamples: number` | — |
| `maxDelaySamples: number` | — |

**Usado por** [renderPortableDspSerial](audio.md#renderportabledspserial)

[Declaración](../../../../../../sdk/typescript/src/dsp-render.ts#L357)

## verifyDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement)

**Cuándo usarla**　Revisa la sustitución de un render de respaldo de DSP obsoleto.

**Qué se obtiene**　Compara el respaldo existente con la sustitución propuesta antes de decidir si la aceptas.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Validar una sustitución de fallback autorizada y devolver al candidato capturado para el comité de huésped.

~~~typescript
verifyDraftDspFallbackReplacement(source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>
~~~

**Llamada** `await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)`

**Devuelve** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [Contrato de la operación](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
