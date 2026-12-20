<a id="javascript--read-scores-notes-timing-and-history"></a>
# JavaScript · Consultar partituras, notas, tiempos e historial

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/score.md) [![Español](../../../../../images/nav/lang-es.svg)](score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/score.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/score.md)



Consultar partituras, notas, tiempos e historial

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [addCoreSubtitle](#addcoresubtitle) | Añade un subtítulo a una partitura que aún no lo tiene. | Obtén los bytes de la partitura o del proyecto con el subtítulo añadido. |
| [evaluateDraftCoreTimeMap](#evaluatedraftcoretimemap) | Expresa una posición de una partitura o proyecto de borrador en otra base temporal. | Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete. |
| [evaluateDraftOstfpTimeMap](#evaluatedraftostfptimemap) | Expresa una posición de una partitura o proyecto de borrador en otra base temporal. | Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete. |
| [exportNotationMultiMeasureRests](#exportnotationmultimeasurerests) | Comprobar los grupos de silencios antes de exportar | Devuelve la partitura migrada y bloquea la salida con pérdida hasta que se autorice. |
| [inspectCore](#inspectcore) | Muestra la información básica de una partitura conservando sus bytes originales. | Lee el título, la versión, la resolución PPQ y los bytes originales de una partitura Core compatible. |
| [inspectCoreMigrationSource](#inspectcoremigrationsource) | Detecta impedimentos antes de migrar una partitura anterior. | Examina el original, su versión, los recursos declarados y los impedimentos. |
| [inspectNativeCoreCandidate](#inspectnativecorecandidate) | Abre una partitura suelta específicamente como Core 6.0.0. | Examina la cabecera y el alcance compatible y recupera los bytes originales y la información básica. |
| [inspectNativeCoreDraft](#inspectnativecoredraft) | Abre un documento Core experimental anterior. | Usa el lector del identificador de borrador para obtener los bytes originales y un resumen de la partitura. |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [previewCoreSubtitleAddition](#previewcoresubtitleaddition) | Revisa la adición de un subtítulo a una canción que no lo tiene. | Obtén una vista previa que puedes contrastar con la identidad del original. |
| [previewCoreSubtitleEdit](#previewcoresubtitleedit) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [previewCoreSubtitleRemoval](#previewcoresubtitleremoval) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [previewCoreTitleEdit](#previewcoretitleedit) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [readCoreLyricWindow](#readcorelyricwindow) | Mostrar la letra de la pista seleccionada junto a sus notas en un editor vocal. | Obtenga las notas del intervalo y siga los ID originales para ver cuáles comparten una sílaba. |
| [readCoreMidiEventWindow](#readcoremidieventwindow) | Mostrar en una pista de control los puntos de CC, presión y bend del clip elegido. | Obtén cada valor MIDI guardado con su posición original dentro del pasaje. |
| [readCoreNoteWindow](#readcorenotewindow) | Buscar las notas guardadas que suenan en una selección del piano roll. | Lee pista, clip, altura o ranura de percusión y ticks inicial y final de cada nota solapada, incluidas las iniciadas antes de la selección. |
| [readCorePhonemeWindow](#readcorephonemewindow) | Mostrar en un editor vocal dónde empieza una consonante antes de la nota. | Obtener el intervalo completo, el desplazamiento en el clip y la unidad de letra de cada fonema. |
| [readCoreVisitNoteWindow](#readcorevisitnotewindow) | Mostrar las notas elegidas en cada pasada por un compás repetido. | Para las notas solapadas, lee el ID de Visit, posición original, altura o ranura de percusión y ticks de inicio y fin de ejecución tras aplicar Parts fijas o silenciosas y sus cortes por pista. |
| [readNotationMultiMeasureRests](#readnotationmultimeasurerests) | Obtener los intervalos de silencios de varios compases | Devuelve el inicio y el fin exclusivo de cada intervalo en orden de escritura. |
| [removeCoreSubtitle](#removecoresubtitle) | Elimina un subtítulo guardado. | Obtén el resultado sin el campo de subtítulo. |
| [replaceCandidateCoreTitle](#replacecandidatecoretitle) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replaceCoreSubtitle](#replacecoresubtitle) | Corrige el texto de un subtítulo existente. | Obtén el resultado con el subtítulo sustituido. |
| [replaceCoreTitle](#replacecoretitle) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [setCandidateCoreSubtitle](#setcandidatecoresubtitle) | Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible. | Obtén el resultado editado por separado de la entrada original. |
| [stageCoreNotePlacements](#stagecorenoteplacements) | Preparar alturas y tiempos revisados en un clip melódico vacío | Comprueba el destino y el origen, rechaza solapamientos y devuelve un candidato que solo modifica la lista de notas. |
| [stageNotationBeams](#stagenotationbeams) | Agrupar las barras por pulso y separarlas antes de las notas seleccionadas | Registra barras y barras parciales por voz y devuelve una partitura candidata que conserva la reproducción. |
| [stageNotationCourtesyAccidentals](#stagenotationcourtesyaccidentals) | Añadir alteraciones de cortesía a notas principales o de adorno | Devuelve una partitura candidata con signos de cortesía en el formato elegido y conserva la altura. |
| [stageNotationEnding](#stagenotationending) | Acortar el último compás para completar la anacrusa y añadir una barra final | Devuelve una partitura candidata con el último compás, la barra derecha y los finales de los clips y de la canción actualizados sin cambiar las notas. |
| [stageNotationGraceNotes](#stagenotationgracenotes) | Colocar adornos antes o después de una nota y elegir su barra y figura | Devuelve una partitura candidata con adornos ordenados y conserva el inicio y la duración de la nota principal. |
| [stageNotationJump](#stagenotationjump) | Volver al inicio o al Segno y terminar en Fine o continuar en la Coda | Devuelve una partitura candidata con las indicaciones y destinos de D.C. o D.S. y el orden finito de reproducción con repeticiones. |
| [stageNotationMarks](#stagenotationmarks) | Añadir dinámicas y articulaciones a las notas y mostrar cambios de intensidad | Devuelve una partitura candidata con marcas y reguladores actualizados sin cambiar las notas de reproducción. |
| [stageNotationMelody](#stagenotationmelody) | Introducir una melodía que cruza barras de compás y guardar tanto su interpretación como su notación | Añade silencios y ligaduras por voz y guarda las voces superior e inferior del mismo pentagrama en pistas separadas. Cada voz admite acordes de hasta ocho notas, puntillos simples o dobles y tresillos o quintillos por tiempo. |
| [stageNotationMultiMeasureRests](#stagenotationmultimeasurerests) | Agrupar compases consecutivos de silencio | Devuelve una partitura candidata con las agrupaciones y conserva los compases y las posiciones de reproducción. |
| [stageNotationPhrasing](#stagenotationphrasing) | Marcar el fraseo con ligaduras y añadir trinos o calderones | Devuelve una partitura candidata con ligaduras, adornos y pausas actualizados sin cambiar las dinámicas ni las notas de reproducción. |
| [stageNotationRepeats](#stagenotationrepeats) | Escribir repeticiones y casillas y reproducirlas en orden | Devuelve una partitura candidata con las repeticiones y el orden finito actualizados sin duplicar las notas. |
| [stageNotationRests](#stagenotationrests) | Dividir o unir silencios en cada voz | Devuelve una partitura candidata con silencios en las posiciones y duraciones elegidas y conserva las notas de reproducción. |
| [stageNotationSpelling](#stagenotationspelling) | Editar la armadura y la escritura de las notas por compás conservando la reproducción | Calcula las alteraciones de cada pentagrama según la armadura y la escritura de las alturas solicitadas, y devuelve una partitura candidata editable. |
| [stageNotationSplits](#stagenotationsplits) | Dividir y ligar notas escritas sin cambiar la reproducción | Devuelve una partitura candidata con notas o acordes divididos y ligados en las posiciones elegidas. |
| [stageNotationTransposition](#stagenotationtransposition) | Crear una parte para un instrumento transpositor conservando las alturas reales en la reproducción | Fija el intervalo de la nota escrita a la real y devuelve una partitura candidata con la notación actualizada, incluidas las armaduras y las notas ligadas. |
| [stagePianoScore](#stagepianoscore) | Escribir ambas manos del piano en un sistema de dos pentagramas y mover notas al otro pentagrama conservando la mano que las toca | Reúne los pentagramas en clave de sol y de fa en una parte y devuelve una partitura candidata que cambia únicamente el pentagrama de las notas seleccionadas. Cada mano puede usar puntillos simples o dobles y distintos grupos irregulares. |
| [validateCandidateCoreTakeGroups](#validatecandidatecoretakegroups) | Comprueba las tomas y el montaje guardado antes de cambiar de toma. | Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos. |
| [validateCoreInterchange](#validatecoreinterchange) | Examina el material externo original y sus destinos en la partitura. | Coteja referencias, huellas y destinos para identificar recursos necesarios y destinos pendientes. |
| [validateCoreResourceStructure](#validatecoreresourcestructure) | Muestra dónde fallan las declaraciones de recursos en una partitura suelta. | Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos. |
| [validateCoreSongReferences](#validatecoresongreferences) | Comprueba la pista melódica o documento de letra referenciados por una canción. | Comprueba si se resuelven las referencias de Song examinadas. |
| [validateCoreSpecialTrackReferences](#validatecorespecialtrackreferences) | Revisa las referencias de una pista especializada antes de abrirla. | Determina si se pueden resolver la voz, el documento u otros destinos. |
| [validateCoreTakeGroups](#validatecoretakegroups) | Comprueba las tomas y el montaje guardado antes de cambiar de toma. | Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos. |
| [validateCoreVocalReferences](#validatecorevocalreferences) | Comprueba letras, voces y notas antes de entregarlas a un programa de canto. | Comprueba si las referencias vocales examinadas corresponden a sus destinos en la partitura. |
| [validateNativeOstfpHistory](#validatenativeostfphistory) | Examina el historial de cambios guardado en un paquete. | Sigue cada entrada hasta su objeto guardado para detectar incoherencias. |

## addCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#addcoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#addcoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/score.md#addcoresubtitle)

**Cuándo usarla**　Añade un subtítulo a una partitura que aún no lo tiene.

**Qué se obtiene**　Obtén los bytes de la partitura o del proyecto con el subtítulo añadido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Añade el subtítulo de la canción en su idioma original si el campo todavía no existe.

~~~js
await addCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L270) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## evaluateDraftCoreTimeMap

[EN](../../../../en/sdk/reference/javascript/score.md#evaluatedraftcoretimemap) · [JA](../../../../ja/sdk/reference/javascript/score.md#evaluatedraftcoretimemap) · [ZH](../../../../zh/sdk/reference/javascript/score.md#evaluatedraftcoretimemap)

**Cuándo usarla**　Expresa una posición de una partitura o proyecto de borrador en otra base temporal.

**Qué se obtiene**　Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Evaluar un diseño independiente verificado de la tarjeta no audio de Score.

~~~js
evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)
~~~

**Devuelve** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[Declaración](../../../../../../sdk/typescript/src/native-time-map.ts#L52) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4368)

## evaluateDraftOstfpTimeMap

[EN](../../../../en/sdk/reference/javascript/score.md#evaluatedraftostfptimemap) · [JA](../../../../ja/sdk/reference/javascript/score.md#evaluatedraftostfptimemap) · [ZH](../../../../zh/sdk/reference/javascript/score.md#evaluatedraftostfptimemap)

**Cuándo usarla**　Expresa una posición de una partitura o proyecto de borrador en otra base temporal.

**Qué se obtiene**　Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Evaluar un mapa con el contexto de propiedad de producción verificado del paquete.

~~~js
await evaluateDraftOstfpTimeMap(source, limits, mapId, input)
~~~

**Devuelve** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-time-map.ts#L57) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4408)

## exportNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/javascript/score.md#exportnotationmultimeasurerests) · [JA](../../../../ja/sdk/reference/javascript/score.md#exportnotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/javascript/score.md#exportnotationmultimeasurerests)

**Cuándo usarla**　Comprobar los grupos de silencios antes de exportar.

**Qué se obtiene**　Devuelve la partitura migrada y bloquea la salida con pérdida hasta que se autorice.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Exporta silencios de varios compases para la edición elegida e informa de la pérdida visual.

~~~js
exportNotationMultiMeasureRests(source, target, allowDisplayLoss)
~~~

**Devuelve** `readonly [ByteSequence | null, readonly string[]]`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1202) · [Contrato de la operación](../../API_REFERENCE.md#multi-measure-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/multi-rests.mjs#L18)

## inspectCore

[EN](../../../../en/sdk/reference/javascript/score.md#inspectcore) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectcore) · [ZH](../../../../zh/sdk/reference/javascript/score.md#inspectcore)

**Cuándo usarla**　Muestra la información básica de una partitura conservando sus bytes originales.

**Qué se obtiene**　Lee el título, la versión, la resolución PPQ y los bytes originales de una partitura Core compatible.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar los metadatos de la base y mantener los bajos exactos. El fracaso de los controles limitados.

~~~js
inspectCore(source, maxByteLength)
~~~

**Devuelve** `CoreInspection`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L25) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

[EN](../../../../en/sdk/reference/javascript/score.md#inspectcoremigrationsource) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectcoremigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/score.md#inspectcoremigrationsource)

**Cuándo usarla**　Detecta impedimentos antes de migrar una partitura anterior.

**Qué se obtiene**　Examina el original, su versión, los recursos declarados y los impedimentos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Conservar los bajos de núcleo independientes y inspeccionar la versión, los recursos y las referencias apoyadas.

~~~js
await inspectCoreMigrationSource(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L618) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L833)

## inspectNativeCoreCandidate

[EN](../../../../en/sdk/reference/javascript/score.md#inspectnativecorecandidate) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectnativecorecandidate) · [ZH](../../../../zh/sdk/reference/javascript/score.md#inspectnativecorecandidate)

**Cuándo usarla**　Abre una partitura suelta específicamente como Core 6.0.0.

**Qué se obtiene**　Examina la cabecera y el alcance compatible y recupera los bytes originales y la información básica.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar los metadatos de la base del candidato y las referencias de la canción, manteniendo los bajos de entrada exactos.

~~~js
inspectNativeCoreCandidate(source, maxByteLength)
~~~

**Devuelve** `CoreInspection<"6.0.0">`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L163) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

[EN](../../../../en/sdk/reference/javascript/score.md#inspectnativecoredraft) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectnativecoredraft) · [ZH](../../../../zh/sdk/reference/javascript/score.md#inspectnativecoredraft)

**Cuándo usarla**　Abre un documento Core experimental anterior.

**Qué se obtiene**　Usa el lector del identificador de borrador para obtener los bytes originales y un resumen de la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar el diseño de metadatos de núcleo y las referencias de canciones, manteniendo los bajos de entrada exactos.

~~~js
inspectNativeCoreDraft(source, maxByteLength)
~~~

**Devuelve** `CoreInspection<"6.0.0-draft.1">`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L159) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4325)

## inspectSuppliedCoreResource

[EN](../../../../en/sdk/reference/javascript/score.md#inspectsuppliedcoreresource) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectsuppliedcoreresource) · [ZH](../../../../zh/sdk/reference/javascript/score.md#inspectsuppliedcoreresource)

**Cuándo usarla**　Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core.

**Qué se obtiene**　Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Coteja los bytes aportados por el anfitrión con un recurso de Core sin abrir su URI.

~~~js
await inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)
~~~

**Devuelve** `Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L208) · [Contrato de la operación](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/inspect-resource.mjs#L6)

## previewCoreSubtitleAddition

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoresubtitleaddition) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/javascript/score.md#previewcoresubtitleaddition)

**Cuándo usarla**　Revisa la adición de un subtítulo a una canción que no lo tiene.

**Qué se obtiene**　Obtén una vista previa que puedes contrastar con la identidad del original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Introducción de un subtitulo perdido.

~~~js
await previewCoreSubtitleAddition(source, subtitle, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L229) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoresubtitleedit) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoresubtitleedit) · [ZH](../../../../zh/sdk/reference/javascript/score.md#previewcoresubtitleedit)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Substitución previa de un subtitulo de núcleo estándar existente.

~~~js
await previewCoreSubtitleEdit(source, subtitle, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<CoreSubtitleEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L222) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoresubtitleremoval) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/javascript/score.md#previewcoresubtitleremoval)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Eliminar el título de un subtitulo existente.

~~~js
await previewCoreSubtitleRemoval(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L237) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoretitleedit) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoretitleedit) · [ZH](../../../../zh/sdk/reference/javascript/score.md#previewcoretitleedit)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prevía los bajos de núcleo independientes exactos que produciría una edición de título.

~~~js
await previewCoreTitleEdit(source, title, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<CoreTitleEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L158) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreLyricWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorelyricwindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorelyricwindow) · [ZH](../../../../zh/sdk/reference/javascript/score.md#readcorelyricwindow)

**Cuándo usarla**　Mostrar la letra de la pista seleccionada junto a sus notas en un editor vocal.

**Qué se obtiene**　Obtenga las notas del intervalo y siga los ID originales para ver cuáles comparten una sílaba.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Una sílaba para dos notas](../../../../../images/api/es/lyric-window.svg)

Re4 y fa4 comparten «Ah». Mi4 no tiene letra.

Lee las notas guardadas y sus grupos de letra en un intervalo semiabierto de la pista en ticks de origen.

~~~js
readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**Devuelve** `CoreLyricWindow`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1811) · [Contrato de la operación](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/read-sync.mjs#L17)

## readCoreMidiEventWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcoremidieventwindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcoremidieventwindow) · [ZH](../../../../zh/sdk/reference/javascript/score.md#readcoremidieventwindow)

**Cuándo usarla**　Mostrar en una pista de control los puntos de CC, presión y bend del clip elegido.

**Qué se obtiene**　Obtén cada valor MIDI guardado con su posición original dentro del pasaje.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Mensajes MIDI durante un re4 sostenido](../../../../../images/api/es/midi-messages.svg)

La velocidad de ataque es 80. Durante la nota, CC11 pasa de 48 a 96, se aplica presión al canal y a re4, y el bend vuelve de 10240 al centro, 8192.

Lee los mensajes MIDI de un clip en los ticks de origen [startTick, endTick).

~~~js
readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**Devuelve** `CoreWindowMidiEvent[]`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1941) · [Contrato de la operación](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L23)

## readCoreNoteWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorenotewindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorenotewindow) · [ZH](../../../../zh/sdk/reference/javascript/score.md#readcorenotewindow)

**Cuándo usarla**　Dibuja en el piano roll las notas de una toma guardada que suenan en la selección.

**Qué se obtiene**　Lee pista, clip, altura o ranura de percusión y ticks inicial y final de cada nota solapada, incluidas las iniciadas antes de la selección.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![La melodía y la percusión en el piano roll](../../../../../images/api/es/core-note-window.svg)

La franja coloreada selecciona los ticks 360 a 600. Si una nota comienza antes del tick 360 y continúa dentro de la selección, se obtiene su inicio y duración originales.

Leer las notas de puntuación salvas elegibles en el reloj de fuente, en orden de pista/clip/note.

~~~js
readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)
~~~

**Devuelve** `CoreWindowNote[]`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1621) · [Contrato de la operación](../../API_REFERENCE.md#read-a-core-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/core-note-window/read.mjs#L4)

## readCorePhonemeWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorephonemewindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorephonemewindow) · [ZH](../../../../zh/sdk/reference/javascript/score.md#readcorephonemewindow)

**Cuándo usarla**　Mostrar en un editor vocal dónde empieza una consonante antes de la nota.

**Qué se obtiene**　Obtener el intervalo completo, el desplazamiento en el clip y la unidad de letra de cada fonema.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Leer la consonante que precede a una nota](../../../../../images/api/es/phoneme-window.svg)

En «Sa», la cantante inicia la s antes del primer pulso del estribillo. El clip empieza en el tick 3840. La s se adelanta 120 ticks y ocupa 3720–3880. La vocal a ocupa 3880–4440.

Lee los fonemas temporizados de una voz y un clip que se solapan con un intervalo semiabierto de ticks de origen.

~~~js
readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**Devuelve** `CoreWindowPhoneme[]`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1867) · [Contrato de la operación](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [Ejemplo de uso](../../../../../../examples/sdk/phoneme-window/read.mjs#L5)

## readCoreVisitNoteWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorevisitnotewindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorevisitnotewindow) · [ZH](../../../../zh/sdk/reference/javascript/score.md#readcorevisitnotewindow)

**Cuándo usarla**　Muestra en orden de ejecución las notas de la toma elegida en la segunda pasada.

**Qué se obtiene**　Para las notas solapadas, lee el ID de Visit, posición original, altura o ranura de percusión y ticks de inicio y fin de ejecución tras aplicar Parts fijas o silenciosas y sus cortes por pista.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Se utilizan en dos juegos, entre la toma y la zona de pronunciación](../../../../../images/api/es/visit-notes.svg)

En la misma posición escrita suena la altura MIDI 67 en la primera pasada y la 60 de otra toma en la segunda. El eje horizontal indica el orden de reproducción. La segunda nota termina en el límite de la Visit.

Encuentra puertas que cubren una ventana de rendimiento medio abierta para las pistas fixas en un plan finito resuelto.

~~~js
readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**Devuelve** `CoreVisitNote[]`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1715) · [Contrato de la operación](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L22)

## readNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/javascript/score.md#readnotationmultimeasurerests) · [JA](../../../../ja/sdk/reference/javascript/score.md#readnotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/javascript/score.md#readnotationmultimeasurerests)

**Cuándo usarla**　Obtener los intervalos de silencios de varios compases.

**Qué se obtiene**　Devuelve el inicio y el fin exclusivo de cada intervalo en orden de escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lee en orden de escritura los intervalos validados de silencios de varios compases.

~~~js
readNotationMultiMeasureRests(source, includeSuggestions)
~~~

**Devuelve** `readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1181) · [Contrato de la operación](../../API_REFERENCE.md#multi-measure-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L21)

## removeCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#removecoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#removecoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/score.md#removecoresubtitle)

**Cuándo usarla**　Elimina un subtítulo guardado.

**Qué se obtiene**　Obtén el resultado sin el campo de subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Eliminar un subtítulo de lenguaje original existente.

~~~js
await removeCoreSubtitle(source, expected, maxByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L277) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

[EN](../../../../en/sdk/reference/javascript/score.md#replacecandidatecoretitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#replacecandidatecoretitle) · [ZH](../../../../zh/sdk/reference/javascript/score.md#replacecandidatecoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Produce una revisión de núcleo del candidato con sólo el token /song/title cambiado.

~~~js
await replaceCandidateCoreTitle(source, expected, title, maxByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L194) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/shared-session-processes.mjs#L38)

## replaceCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#replacecoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#replacecoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/score.md#replacecoresubtitle)

**Cuándo usarla**　Corrige el texto de un subtítulo existente.

**Qué se obtiene**　Obtén el resultado con el subtítulo sustituido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Reemplazar un subtitulo de lenguaje original existente en un núcleo independiente.

~~~js
await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L263) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

[EN](../../../../en/sdk/reference/javascript/score.md#replacecoretitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#replacecoretitle) · [ZH](../../../../zh/sdk/reference/javascript/score.md#replacecoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Produce una revisión de núcleo independiente con sólo el token /song/title cambiado.

~~~js
await replaceCoreTitle(source, expected, title, maxByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L187) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#setcandidatecoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#setcandidatecoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/score.md#setcandidatecoresubtitle)

**Cuándo usarla**　Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.

**Qué se obtiene**　Obtén el resultado editado por separado de la entrada original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Configure el subtítulo de un candidato independiente Core, o eliminarlo con cero.

~~~js
await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/core.ts#L201) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stageCoreNotePlacements

[EN](../../../../en/sdk/reference/javascript/score.md#stagecorenoteplacements) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagecorenoteplacements) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagecorenoteplacements)

**Cuándo usarla**　Preparar alturas y tiempos revisados en un clip melódico vacío.

**Qué se obtiene**　Comprueba el destino y el origen, rechaza solapamientos y devuelve un candidato que solo modifica la lista de notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara hasta 64 notas con altura y sin solapamientos en un clip melódico vacío y activo.

~~~js
await stageCoreNotePlacements(source, notes, options)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/note-staging.ts#L32) · [Ejemplo de uso](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L134)

## stageNotationBeams

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationbeams) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationbeams) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationbeams)

**Cuándo usarla**　Agrupar las barras por pulso y separarlas antes de las notas seleccionadas.

**Qué se obtiene**　Registra barras y barras parciales por voz y devuelve una partitura candidata que conserva la reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Reagrupa por negras o negras con puntillo y permite separar antes de los eventos indicados.

~~~js
stageNotationBeams(source, breakBefore)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1080) · [Contrato de la operación](../../API_REFERENCE.md#beams-by-beat) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/beams.mjs#L11)

## stageNotationCourtesyAccidentals

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationcourtesyaccidentals) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationcourtesyaccidentals) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationcourtesyaccidentals)

**Cuándo usarla**　Añadir alteraciones de cortesía a notas principales o de adorno.

**Qué se obtiene**　Devuelve una partitura candidata con signos de cortesía en el formato elegido y conserva la altura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las alteraciones de cortesía de notas principales y de adorno sin modificar su altura.

~~~js
stageNotationCourtesyAccidentals(source, courtesy)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1146) · [Contrato de la operación](../../API_REFERENCE.md#courtesy-accidentals) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/courtesy.mjs#L9)

## stageNotationEnding

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationending) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationending) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationending)

**Cuándo usarla**　Acortar el último compás para completar la anacrusa y añadir una barra final.

**Qué se obtiene**　Devuelve una partitura candidata con el último compás, la barra derecha y los finales de los clips y de la canción actualizados sin cambiar las notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Define la duración del último compás y su barra derecha. Cero restaura la duración del compás vigente.

~~~js
stageNotationEnding(source, finalBarTicks, rightBarline)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1090) · [Contrato de la operación](../../API_REFERENCE.md#closing-measures-and-barlines) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/ending.mjs#L13)

## stageNotationGraceNotes

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationgracenotes) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationgracenotes) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationgracenotes)

**Cuándo usarla**　Colocar adornos antes o después de una nota y elegir su barra y figura.

**Qué se obtiene**　Devuelve una partitura candidata con adornos ordenados y conserva el inicio y la duración de la nota principal.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye los adornos en orden sin mover ni acortar las notas principales.

~~~js
stageNotationGraceNotes(source, graces)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1137) · [Contrato de la operación](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/grace.mjs#L10)

## stageNotationJump

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationjump) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationjump) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationjump)

**Cuándo usarla**　Volver al inicio o al Segno y terminar en Fine o continuar en la Coda.

**Qué se obtiene**　Devuelve una partitura candidata con las indicaciones y destinos de D.C. o D.S. y el orden finito de reproducción con repeticiones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Indica un retorno D.C. o D.S. con Fine o Coda opcional. Cero elimina el salto.

~~~js
stageNotationJump(source, jumpAfter, returnStop, segno, coda)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1109) · [Contrato de la operación](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/jump.mjs#L12)

## stageNotationMarks

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationmarks) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationmarks) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationmarks)

**Cuándo usarla**　Añadir dinámicas y articulaciones a las notas y mostrar cambios de intensidad.

**Qué se obtiene**　Devuelve una partitura candidata con marcas y reguladores actualizados sin cambiar las notas de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye dinámicas, articulaciones y reguladores por ID de nota sin cambiar la reproducción de las notas.

~~~js
stageNotationMarks(source, marks, hairpins)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1119) · [Contrato de la operación](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L22)

## stageNotationMelody

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationmelody) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationmelody) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationmelody)

**Cuándo usarla**　Introducir una melodía que cruza barras de compás y guardar tanto su interpretación como su notación.

**Qué se obtiene**　Añade silencios y ligaduras por voz y guarda las voces superior e inferior del mismo pentagrama en pistas separadas. Cada voz admite acordes de hasta ocho notas, puntillos simples o dobles y tresillos o quintillos por tiempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Crea una melodía con cambios de compás opcionales o sustituye toda la lista de notas de una salida anterior idéntica. PPQ 480, cuadrícula de corcheas o semicorcheas con puntillo. Admite acordes, una voz inferior y tresillos o quintillos dentro de un tiempo.

~~~js
stageNotationMelody(measureCount, notes, source, allowChords, lowerVoice, dotted, tuplets, meters, pickupTicks)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1033) · [Contrato de la operación](../../API_REFERENCE.md#native-melody-editing) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/beams.mjs#L10)

## stageNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationmultimeasurerests) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationmultimeasurerests) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationmultimeasurerests)

**Cuándo usarla**　Agrupar compases consecutivos de silencio.

**Qué se obtiene**　Devuelve una partitura candidata con las agrupaciones y conserva los compases y las posiciones de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las agrupaciones sin eliminar compases ni modificar la reproducción.

~~~js
stageNotationMultiMeasureRests(source, ranges)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1173) · [Contrato de la operación](../../API_REFERENCE.md#multi-measure-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L12)

## stageNotationPhrasing

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationphrasing) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationphrasing) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationphrasing)

**Cuándo usarla**　Marcar el fraseo con ligaduras y añadir trinos o calderones.

**Qué se obtiene**　Devuelve una partitura candidata con ligaduras, adornos y pausas actualizados sin cambiar las dinámicas ni las notas de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las ligaduras de expresión, los adornos, calderones, respiraciones y cesuras conservando dinámicas y notas de reproducción.

~~~js
stageNotationPhrasing(source, symbols, slurs)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1128) · [Contrato de la operación](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/phrasing.mjs#L10)

## stageNotationRepeats

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationrepeats) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationrepeats) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationrepeats)

**Cuándo usarla**　Escribir repeticiones y casillas y reproducirlas en orden.

**Qué se obtiene**　Devuelve una partitura candidata con las repeticiones y el orden finito actualizados sin duplicar las notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las repeticiones y el plan finito. Una lista vacía elimina las repeticiones y conserva el salto.

~~~js
stageNotationRepeats(source, repeats)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1099) · [Contrato de la operación](../../API_REFERENCE.md#repeats-and-alternate-endings) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L11)

## stageNotationRests

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationrests) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationrests) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationrests)

**Cuándo usarla**　Dividir o unir silencios en cada voz.

**Qué se obtiene**　Devuelve una partitura candidata con silencios en las posiciones y duraciones elegidas y conserva las notas de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye los grupos de silencios sin cambiar las notas de reproducción.

~~~js
stageNotationRests(source, rests)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1165) · [Contrato de la operación](../../API_REFERENCE.md#split-and-combine-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/rests.mjs#L10)

## stageNotationSpelling

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationspelling) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationspelling) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationspelling)

**Cuándo usarla**　Editar la armadura y la escritura de las notas por compás conservando la reproducción.

**Qué se obtiene**　Calcula las alteraciones de cada pentagrama según la armadura y la escritura de las alturas solicitadas, y devuelve una partitura candidata editable.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las armaduras y la escritura de las alturas en la partitura sin cambiar las notas reproducidas.

~~~js
stageNotationSpelling(source, keys, names)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1055) · [Contrato de la operación](../../API_REFERENCE.md#key-signatures-and-spelling) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/spelling.mjs#L13)

## stageNotationSplits

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationsplits) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationsplits) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationsplits)

**Cuándo usarla**　Dividir y ligar notas escritas sin cambiar la reproducción.

**Qué se obtiene**　Devuelve una partitura candidata con notas o acordes divididos y ligados en las posiciones elegidas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las divisiones manuales sin modificar las notas de reproducción.

~~~js
stageNotationSplits(source, splits)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1157) · [Contrato de la operación](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/splits.mjs#L9)

## stageNotationTransposition

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationtransposition) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationtransposition) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagenotationtransposition)

**Cuándo usarla**　Crear una parte para un instrumento transpositor conservando las alturas reales en la reproducción.

**Qué se obtiene**　Fija el intervalo de la nota escrita a la real y devuelve una partitura candidata con la notación actualizada, incluidas las armaduras y las notas ligadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Fija el intervalo absoluto de la nota escrita a la nota real. Conserva las alturas y la posición temporal de las notas de Core.

~~~js
stageNotationTransposition(source, diatonic, chromatic, octaveChange)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1064) · [Contrato de la operación](../../API_REFERENCE.md#transposing-instruments) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/transpose.mjs#L13)

## stagePianoScore

[EN](../../../../en/sdk/reference/javascript/score.md#stagepianoscore) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagepianoscore) · [ZH](../../../../zh/sdk/reference/javascript/score.md#stagepianoscore)

**Cuándo usarla**　Escribir ambas manos del piano en un sistema de dos pentagramas y mover notas al otro pentagrama conservando la mano que las toca.

**Qué se obtiene**　Reúne los pentagramas en clave de sol y de fa en una parte y devuelve una partitura candidata que cambia únicamente el pentagrama de las notas seleccionadas. Cada mano puede usar puntillos simples o dobles y distintos grupos irregulares.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Escribe una parte de piano con pentagramas en clave de sol y de fa. Los ID de notas cruzadas cambian solo el pentagrama donde se muestran. Admite valores con puntillo y tresillos o quintillos dentro de un tiempo.

~~~js
stagePianoScore(measureCount, right, left, crossStaffNoteIds, source, dotted, tuplets, meters, pickupTicks)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/notation-melody.ts#L1042) · [Contrato de la operación](../../API_REFERENCE.md#piano-grand-staff) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/piano.mjs#L18)

## validateCandidateCoreTakeGroups

[EN](../../../../en/sdk/reference/javascript/score.md#validatecandidatecoretakegroups) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecandidatecoretakegroups) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecandidatecoretakegroups)

**Cuándo usarla**　Comprueba las tomas y el montaje guardado antes de cambiar de toma.

**Qué se obtiene**　Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las semánticas heredadas de Take Group y Clip Choice en un candidato Core Score.

~~~js
validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**Devuelve** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1402) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L164)

## validateCoreInterchange

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoreinterchange) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoreinterchange) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecoreinterchange)

**Cuándo usarla**　Examina el material externo original y sus destinos en la partitura.

**Qué se obtiene**　Coteja referencias, huellas y destinos para identificar recursos necesarios y destinos pendientes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las referencias de intercambio y digestiones declaradas sin URIs de fuente abierta.

~~~js
validateCoreInterchange(source, maxByteLength)
~~~

**Devuelve** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L10) · [Contrato de la operación](../../API_REFERENCE.md#interchange元資料の参照) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1284)

## validateCoreResourceStructure

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoreresourcestructure) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoreresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecoreresourcestructure)

**Cuándo usarla**　Muestra dónde fallan las declaraciones de recursos en una partitura suelta.

**Qué se obtiene**　Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Reporta los hallazgos estructurales para las líneas de recursos de Core 5.4.

~~~js
validateCoreResourceStructure(source, maxByteLength)
~~~

**Devuelve** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L230) · [Contrato de la operación](../../API_REFERENCE.md#core-54-資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1183)

## validateCoreSongReferences

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoresongreferences) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoresongreferences) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecoresongreferences)

**Cuándo usarla**　Comprueba la pista melódica o documento de letra referenciados por una canción.

**Qué se obtiene**　Comprueba si se resuelven las referencias de Song examinadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las referencias de canción a melodía y canción a lírica.

~~~js
validateCoreSongReferences(source, maxByteLength)
~~~

**Devuelve** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L47) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp.mjs#L17)

## validateCoreSpecialTrackReferences

[EN](../../../../en/sdk/reference/javascript/score.md#validatecorespecialtrackreferences) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecorespecialtrackreferences) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecorespecialtrackreferences)

**Cuándo usarla**　Revisa las referencias de una pista especializada antes de abrirla.

**Qué se obtiene**　Determina si se pueden resolver la voz, el documento u otros destinos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los objetivos locales de las declaraciones de Tracks Especiales en un núcleo de base.

~~~js
validateCoreSpecialTrackReferences(source, maxByteLength)
~~~

**Devuelve** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L69) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2551)

## validateCoreTakeGroups

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoretakegroups) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoretakegroups) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecoretakegroups)

**Cuándo usarla**　Comprueba las tomas y el montaje guardado antes de cambiar de toma.

**Qué se obtiene**　Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los ID de grupo, las referencias de propietario, los ID de Comp locales y las selecciones salvas en un puntuación OSTF 5.4.

~~~js
validateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**Devuelve** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L1396) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

[EN](../../../../en/sdk/reference/javascript/score.md#validatecorevocalreferences) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecorevocalreferences) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatecorevocalreferences)

**Cuándo usarla**　Comprueba letras, voces y notas antes de entregarlas a un programa de canto.

**Qué se obtiene**　Comprueba si las referencias vocales examinadas corresponden a sus destinos en la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las referencias líricas y vocales centrales independientemente de los rasgos especiales.

~~~js
validateCoreVocalReferences(source, maxByteLength)
~~~

**Devuelve** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/validation.ts#L55) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2529)

## validateNativeOstfpHistory

[EN](../../../../en/sdk/reference/javascript/score.md#validatenativeostfphistory) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatenativeostfphistory) · [ZH](../../../../zh/sdk/reference/javascript/score.md#validatenativeostfphistory)

**Cuándo usarla**　Examina el historial de cambios guardado en un paquete.

**Qué se obtiene**　Sigue cada entrada hasta su objeto guardado para detectar incoherencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar los campos de historia nativa contra los miembros ZIP limitados y los caminos activos previamente resueltos.

~~~js
await validateNativeOstfpHistory(manifest, members, activePaths)
~~~

**Devuelve** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-history.ts#L20) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4459)
