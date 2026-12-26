<a id="python--read-scores-notes-timing-and-history"></a>
# Python · Consultar partituras, notas, tiempos e historial

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/score.md) [![Español](../../../../../images/nav/lang-es.svg)](score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/score.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/score.md)



Consultar partituras, notas, tiempos e historial

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [add_core_subtitle](#add_core_subtitle) | Añade un subtítulo a una partitura que aún no lo tiene. | Obtén los bytes de la partitura o del proyecto con el subtítulo añadido. |
| [CoreInspection](#coreinspection) | Muestra la información básica de una partitura conservando sus bytes originales. | Lee el título, la versión, la resolución PPQ y los bytes originales de una partitura Core compatible. |
| [CoreInterchangeInspection](#coreinterchangeinspection) | Examina el material externo original y sus destinos en la partitura. | Coteja referencias, huellas y destinos para identificar recursos necesarios y destinos pendientes. |
| [CoreLyricWindow](#corelyricwindow) | Enviar un pasaje vocal con su letra a otro editor. | Obtenga todas las notas, incluso las que carecen de letra, los grupos de alineación y el texto por ID de unidad. |
| [CoreMeterPoint](#coremeterpoint) | Quiero mostrar un grupo de ritmos y ritmos | Consigue el Tick original, espúrate y guarda el grupo de esppur. |
| [CoreMigrationSource](#coremigrationsource) | Detecta impedimentos antes de migrar una partitura anterior. | Examina el original, su versión, los recursos declarados y los impedimentos. |
| [CoreNotePlacement](#corenoteplacement) | Indicar una altura y los límites de inicio y fin en el score | Indica la altura MIDI, el rango de ticks de origen enteros y el ID de la nota. |
| [CoreResourceStructureDiagnostic](#coreresourcestructurediagnostic) | Muestra dónde fallan las declaraciones de recursos en una partitura suelta. | Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos. |
| [CoreResourceStructureInspection](#coreresourcestructureinspection) | Muestra dónde fallan las declaraciones de recursos en una partitura suelta. | Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos. |
| [CoreSongReferenceInspection](#coresongreferenceinspection) | Comprueba la pista melódica o documento de letra referenciados por una canción. | Comprueba si se resuelven las referencias de Song examinadas. |
| [CoreSpecialTrackReferenceInspection](#corespecialtrackreferenceinspection) | Revisa las referencias de una pista especializada antes de abrirla. | Determina si se pueden resolver la voz, el documento u otros destinos. |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | Comprueba las tomas y el montaje guardado antes de cambiar de toma. | Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos. |
| [CoreTakeGroupInspection](#coretakegroupinspection) | Comprueba las tomas y el montaje guardado antes de cambiar de toma. | Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos. |
| [CoreTempoMeterMap](#coretempometermap) | Quiero enumerar el punto tempo y el punto de escape en el mismo eje del tiempo | Lea PPQ, dos mapas independientes y el inicio y la longitud de cada medida. |
| [CoreTempoPoint](#coretempopoint) | Quiero conseguir el BPM del punto de tempo ahorrado sin error | Usted puede obtener el número predeterminado de Tick original y la nota trimestral BPM. |
| [CoreTitleEditPreview](#coretitleeditpreview) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [CoreVisitNote](#corevisitnote) | Distinguir las apariciones de una misma nota escrita. | Usa el ID de Visit y la posición de ejecución para cada aparición. Desde la nota, rastrea el clip, el ID original y el intervalo previo. |
| [CoreVocalReferenceInspection](#corevocalreferenceinspection) | Comprueba letras, voces y notas antes de entregarlas a un programa de canto. | Comprueba si las referencias vocales examinadas corresponden a sus destinos en la partitura. |
| [CoreWindowAlignment](#corewindowalignment) | Mostrar dónde se sostiene una sílaba durante varias notas. | Recupere los ID originales de notas y unidades, incluidas las notas fuera de la ventana, y el ID de voz si existe. |
| [CoreWindowMidiEvent](#corewindowmidievent) | Examinar mensajes simultáneos por tipo, canal escrito y nota de destino. | Consulta el tick de origen, el desplazamiento del clip, los campos MIDI y, si se guardaron, el canal, el orden y el ID de la nota. |
| [CoreWindowNote](#corewindownote) | Buscar las notas guardadas que suenan en una selección del piano roll. | Lee pista, clip, altura o ranura de percusión y ticks inicial y final de cada nota solapada, incluidas las iniciadas antes de la selección. |
| [CoreWindowPhoneme](#corewindowphoneme) | Pasar un fonema escrito a otro editor con su tiempo original. | Leer símbolo, alfabeto, ID de unidad, nota opcional, tiempo y orden en caso de empate. |
| [DraftTimeMapEvaluation](#drafttimemapevaluation) | Expresa una posición de una partitura o proyecto de borrador en otra base temporal. | Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete. |
| [evaluate_draft_core_time_map](#evaluate_draft_core_time_map) | Expresa una posición de una partitura o proyecto de borrador en otra base temporal. | Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete. |
| [evaluate_draft_ostfp_time_map](#evaluate_draft_ostfp_time_map) | Expresa una posición de una partitura o proyecto de borrador en otra base temporal. | Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete. |
| [export_notation_multi_measure_rests](#export_notation_multi_measure_rests) | Comprobar los grupos de silencios antes de exportar | Devuelve la partitura migrada y bloquea la salida con pérdida hasta que se autorice. |
| [inspect_core](#inspect_core) | Muestra la información básica de una partitura conservando sus bytes originales. | Lee el título, la versión, la resolución PPQ y los bytes originales de una partitura Core compatible. |
| [inspect_core_migration_source](#inspect_core_migration_source) | Detecta impedimentos antes de migrar una partitura anterior. | Examina el original, su versión, los recursos declarados y los impedimentos. |
| [inspect_native_core_candidate](#inspect_native_core_candidate) | Abre una partitura suelta específicamente como Core 6.0.0. | Examina la cabecera y el alcance compatible y recupera los bytes originales y la información básica. |
| [inspect_native_core_draft](#inspect_native_core_draft) | Abre un documento Core experimental anterior. | Usa el lector del identificador de borrador para obtener los bytes originales y un resumen de la partitura. |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [NativeHistoryEntry](#nativehistoryentry) | Examina el historial de cambios guardado en un paquete. | Sigue cada entrada hasta su objeto guardado para detectar incoherencias. |
| [NativeHistoryValidation](#nativehistoryvalidation) | Examina el historial de cambios guardado en un paquete. | Sigue cada entrada hasta su objeto guardado para detectar incoherencias. |
| [plan_transport_block](#plan_transport_block) | Quiero especificar la sección de lectura del bloque de reproducción, incluyendo paradas, busca y bucles. | No depende del dispositivo de audio, puede obtener la sección de reproducción y la siguiente posición. |
| [preview_core_subtitle_addition](#preview_core_subtitle_addition) | Revisa la adición de un subtítulo a una canción que no lo tiene. | Obtén una vista previa que puedes contrastar con la identidad del original. |
| [preview_core_subtitle_edit](#preview_core_subtitle_edit) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [preview_core_subtitle_removal](#preview_core_subtitle_removal) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [preview_core_title_edit](#preview_core_title_edit) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [read_core_lyric_window](#read_core_lyric_window) | Mostrar la letra de la pista seleccionada junto a sus notas en un editor vocal. | Obtenga las notas del intervalo y siga los ID originales para ver cuáles comparten una sílaba. |
| [read_core_midi_event_window](#read_core_midi_event_window) | Mostrar en una pista de control los puntos de CC, presión y bend del clip elegido. | Obtén cada valor MIDI guardado con su posición original dentro del pasaje. |
| [read_core_note_window](#read_core_note_window) | Buscar las notas guardadas que suenan en una selección del piano roll. | Lee pista, clip, altura o ranura de percusión y ticks inicial y final de cada nota solapada, incluidas las iniciadas antes de la selección. |
| [read_core_phoneme_window](#read_core_phoneme_window) | Mostrar en un editor vocal dónde empieza una consonante antes de la nota. | Obtener el intervalo completo, el desplazamiento en el clip y la unidad de letra de cada fonema. |
| [read_core_tempo_meter_map](#read_core_tempo_meter_map) | Quiero mostrar los marcadores temporales de DAW y estimular en medio de la canción | Usted puede conseguir todos los puntos de tempo núcleo y puntos de estimulación con el Tick Fuente original. |
| [read_core_visit_note_window](#read_core_visit_note_window) | Mostrar las notas elegidas en cada pasada por un compás repetido. | Para las notas solapadas, lee el ID de Visit, posición original, altura o ranura de percusión y ticks de inicio y fin de ejecución tras aplicar Parts fijas o silenciosas y sus cortes por pista. |
| [read_notation_multi_measure_rests](#read_notation_multi_measure_rests) | Obtener los intervalos de silencios de varios compases | Devuelve el inicio y el fin exclusivo de cada intervalo en orden de escritura. |
| [remove_core_subtitle](#remove_core_subtitle) | Elimina un subtítulo guardado. | Obtén el resultado sin el campo de subtítulo. |
| [replace_candidate_core_title](#replace_candidate_core_title) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replace_core_subtitle](#replace_core_subtitle) | Corrige el texto de un subtítulo existente. | Obtén el resultado con el subtítulo sustituido. |
| [replace_core_title](#replace_core_title) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [set_candidate_core_subtitle](#set_candidate_core_subtitle) | Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible. | Obtén el resultado editado por separado de la entrada original. |
| [stage_core_midi_event_values](#stage_core_midi_event_values) | Quiero editar el valor seleccionado del evento MIDI sin pantalla |Valores seleccionados de MIDI en una puntuación Core revisada.|
| [stage_core_note_edits](#stage_core_note_edits) | Quiero mover, estirar y eliminar las notas anteriores en el mismo clip. | Los identificadores y selecciones del original pueden ser confirmados y se pueden obtener candidatos guardados. |
| [stage_core_note_placements](#stage_core_note_placements) | Preparar alturas y tiempos revisados en un clip melódico vacío | Comprueba el destino y el origen, rechaza solapamientos y devuelve un candidato que solo modifica la lista de notas. |
| [stage_notation_beams](#stage_notation_beams) | Agrupar las barras por pulso y separarlas antes de las notas seleccionadas | Registra barras y barras parciales por voz y devuelve una partitura candidata que conserva la reproducción. |
| [stage_notation_courtesy_accidentals](#stage_notation_courtesy_accidentals) | Añadir alteraciones de cortesía a notas principales o de adorno | Devuelve una partitura candidata con signos de cortesía en el formato elegido y conserva la altura. |
| [stage_notation_ending](#stage_notation_ending) | Acortar el último compás para completar la anacrusa y añadir una barra final | Devuelve una partitura candidata con el último compás, la barra derecha y los finales de los clips y de la canción actualizados sin cambiar las notas. |
| [stage_notation_grace_notes](#stage_notation_grace_notes) | Colocar adornos antes o después de una nota y elegir su barra y figura | Devuelve una partitura candidata con adornos ordenados y conserva el inicio y la duración de la nota principal. |
| [stage_notation_jump](#stage_notation_jump) | Volver al inicio o al Segno y terminar en Fine o continuar en la Coda | Devuelve una partitura candidata con las indicaciones y destinos de D.C. o D.S. y el orden finito de reproducción con repeticiones. |
| [stage_notation_marks](#stage_notation_marks) | Añadir dinámicas y articulaciones a las notas y mostrar cambios de intensidad | Devuelve una partitura candidata con marcas y reguladores actualizados sin cambiar las notas de reproducción. |
| [stage_notation_melody](#stage_notation_melody) | Introducir una melodía que cruza barras de compás y guardar tanto su interpretación como su notación | Añade silencios y ligaduras por voz y guarda las voces superior e inferior del mismo pentagrama en pistas separadas. Cada voz admite acordes de hasta ocho notas, puntillos simples o dobles y tresillos o quintillos por tiempo. |
| [stage_notation_multi_measure_rests](#stage_notation_multi_measure_rests) | Agrupar compases consecutivos de silencio | Devuelve una partitura candidata con las agrupaciones y conserva los compases y las posiciones de reproducción. |
| [stage_notation_phrasing](#stage_notation_phrasing) | Marcar el fraseo con ligaduras y añadir trinos o calderones | Devuelve una partitura candidata con ligaduras, adornos y pausas actualizados sin cambiar las dinámicas ni las notas de reproducción. |
| [stage_notation_repeats](#stage_notation_repeats) | Escribir repeticiones y casillas y reproducirlas en orden | Devuelve una partitura candidata con las repeticiones y el orden finito actualizados sin duplicar las notas. |
| [stage_notation_rests](#stage_notation_rests) | Dividir o unir silencios en cada voz | Devuelve una partitura candidata con silencios en las posiciones y duraciones elegidas y conserva las notas de reproducción. |
| [stage_notation_spelling](#stage_notation_spelling) | Editar la armadura y la escritura de las notas por compás conservando la reproducción | Calcula las alteraciones de cada pentagrama según la armadura y la escritura de las alturas solicitadas, y devuelve una partitura candidata editable. |
| [stage_notation_splits](#stage_notation_splits) | Dividir y ligar notas escritas sin cambiar la reproducción | Devuelve una partitura candidata con notas o acordes divididos y ligados en las posiciones elegidas. |
| [stage_notation_transposition](#stage_notation_transposition) | Crear una parte para un instrumento transpositor conservando las alturas reales en la reproducción | Fija el intervalo de la nota escrita a la real y devuelve una partitura candidata con la notación actualizada, incluidas las armaduras y las notas ligadas. |
| [stage_piano_score](#stage_piano_score) | Escribir ambas manos del piano en un sistema de dos pentagramas y mover notas al otro pentagrama conservando la mano que las toca | Reúne los pentagramas en clave de sol y de fa en una parte y devuelve una partitura candidata que cambia únicamente el pentagrama de las notas seleccionadas. Cada mano puede usar puntillos simples o dobles y distintos grupos irregulares. |
| [TransportBlock](#transportblock) | Quiero recibir el resultado de procesamiento del bloque de reproducción | Puede comprobar el número de secciones de lectura y marcos silenciosos, y el siguiente estado de reproducción. |
| [validate_candidate_core_take_groups](#validate_candidate_core_take_groups) | Comprueba las tomas y el montaje guardado antes de cambiar de toma. | Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos. |
| [validate_core_interchange](#validate_core_interchange) | Examina el material externo original y sus destinos en la partitura. | Coteja referencias, huellas y destinos para identificar recursos necesarios y destinos pendientes. |
| [validate_core_resource_structure](#validate_core_resource_structure) | Muestra dónde fallan las declaraciones de recursos en una partitura suelta. | Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos. |
| [validate_core_song_references](#validate_core_song_references) | Comprueba la pista melódica o documento de letra referenciados por una canción. | Comprueba si se resuelven las referencias de Song examinadas. |
| [validate_core_special_track_references](#validate_core_special_track_references) | Revisa las referencias de una pista especializada antes de abrirla. | Determina si se pueden resolver la voz, el documento u otros destinos. |
| [validate_core_take_groups](#validate_core_take_groups) | Comprueba las tomas y el montaje guardado antes de cambiar de toma. | Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos. |
| [validate_core_vocal_references](#validate_core_vocal_references) | Comprueba letras, voces y notas antes de entregarlas a un programa de canto. | Comprueba si las referencias vocales examinadas corresponden a sus destinos en la partitura. |
| [validate_native_ostfp_history](#validate_native_ostfp_history) | Examina el historial de cambios guardado en un paquete. | Sigue cada entrada hasta su objeto guardado para detectar incoherencias. |

## add_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#add_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#add_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#add_core_subtitle)

**Cuándo usarla**　Añade un subtítulo a una partitura que aún no lo tiene.

**Qué se obtiene**　Obtén los bytes de la partitura o del proyecto con el subtítulo añadido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Añade el subtítulo de la canción en su idioma original si el campo todavía no existe.

~~~python
add_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**Llamada** `add_core_subtitle(source, expected, subtitle, max_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L275) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

[EN](../../../../en/sdk/reference/python/score.md#coreinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coreinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coreinspection)

**Cuándo usarla**　Muestra la información básica de una partitura conservando sus bytes originales.

**Qué se obtiene**　Lee el título, la versión, la resolución PPQ y los bytes originales de una partitura Core compatible.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `format: str` | — |
| `version: str` | — |
| `title: str` | — |
| `ppq: int` | — |

**Usado por** [inspect_core](score.md#inspect_core) · [inspect_native_core_candidate](score.md#inspect_native_core_candidate) · [inspect_native_core_draft](score.md#inspect_native_core_draft) · [open_project](archive.md#open_project)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L20) · [Contrato de la operación](../../API_REFERENCE.md#open-a-score-or-project)

## CoreInterchangeInspection

[EN](../../../../en/sdk/reference/python/score.md#coreinterchangeinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coreinterchangeinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coreinterchangeinspection)

**Cuándo usarla**　Examina el material externo original y sus destinos en la partitura.

**Qué se obtiene**　Coteja referencias, huellas y destinos para identificar recursos necesarios y destinos pendientes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreInterchangeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `core: CoreInspection` | — |
| `required_resource_ids: tuple[str, ...]` | — |
| `deferred_targets: tuple[str, ...]` | — |

**Usado por** [validate_core_interchange](score.md#validate_core_interchange)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L17)

## CoreLyricWindow

[EN](../../../../en/sdk/reference/python/score.md#corelyricwindow) · [JA](../../../../ja/sdk/reference/python/score.md#corelyricwindow) · [ZH](../../../../zh/sdk/reference/python/score.md#corelyricwindow)

**Cuándo usarla**　Enviar un pasaje vocal con su letra a otro editor.

**Qué se obtiene**　Obtenga todas las notas, incluso las que carecen de letra, los grupos de alineación y el texto por ID de unidad.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Notas del pasaje, grupos de alineación completos que las incluyen y texto original de sus unidades.

~~~python
CoreLyricWindow
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `notes: list[CoreWindowNote]` | — |
| `alignments: list[CoreWindowAlignment]` | — |
| `unit_text: dict[str, str]` | — |

**Usado por** [read_core_lyric_window](score.md#read_core_lyric_window)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2026)

## CoreMeterPoint

[EN](../../../../en/sdk/reference/python/score.md#coremeterpoint) · [JA](../../../../ja/sdk/reference/python/score.md#coremeterpoint) · [ZH](../../../../zh/sdk/reference/python/score.md#coremeterpoint)

**Cuándo usarla**　Quiero mostrar un grupo de esprés y espúsculo.

**Qué se obtiene**　Consigue el Tick original, espúrate y guarda el grupo de esppur.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Fuente Tick, firma de tiempo y grupos de denominación-unidad autorizados opcionales.

~~~python
CoreMeterPoint
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_tick: int` | — |
| `numerator: int` | — |
| `denominator: int` | — |
| `beat_groups: tuple[int, ...] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L21) · [Contrato de la operación](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreMigrationSource

[EN](../../../../en/sdk/reference/python/score.md#coremigrationsource) · [JA](../../../../ja/sdk/reference/python/score.md#coremigrationsource) · [ZH](../../../../zh/sdk/reference/python/score.md#coremigrationsource)

**Cuándo usarla**　Detecta impedimentos antes de migrar una partitura anterior.

**Qué se obtiene**　Examina el original, su versión, los recursos declarados y los impedimentos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreMigrationSource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `format: str` | — |
| `version: str` | — |
| `inventory_status: str` | — |
| `inspection: CoreInspection \| None` | — |
| `song_reference_diagnostic: Diagnostic \| None` | — |
| `resources: tuple[CoreMigrationResource, ...]` | — |
| `blockers: tuple[CoreMigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**Usado por** [inspect_core_migration_source](score.md#inspect_core_migration_source)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L756)

## CoreNotePlacement

[EN](../../../../en/sdk/reference/python/score.md#corenoteplacement) · [JA](../../../../ja/sdk/reference/python/score.md#corenoteplacement) · [ZH](../../../../zh/sdk/reference/python/score.md#corenoteplacement)

**Cuándo usarla**　Indicar una altura y los límites de inicio y fin en el score.

**Qué se obtiene**　Indica la altura MIDI, el rango de ticks de origen enteros y el ID de la nota.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Una nota con altura, ID asignado por el llamante y límites enteros en ticks de origen.

~~~python
CoreNotePlacement
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick_exclusive: int` | — |
| `pitch: int` | — |

**Usado por** [stage_core_note_placements](score.md#stage_core_note_placements) · [stage_notation_melody](score.md#stage_notation_melody) · [stage_piano_score](score.md#stage_piano_score)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_note_staging.py#L13) · [Contrato de la operación](../../API_REFERENCE.md#native-melody-editing)

## CoreResourceStructureDiagnostic

[EN](../../../../en/sdk/reference/python/score.md#coreresourcestructurediagnostic) · [JA](../../../../ja/sdk/reference/python/score.md#coreresourcestructurediagnostic) · [ZH](../../../../zh/sdk/reference/python/score.md#coreresourcestructurediagnostic)

**Cuándo usarla**　Muestra dónde fallan las declaraciones de recursos en una partitura suelta.

**Qué se obtiene**　Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreResourceStructureDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pointer: str` | — |
| `keyword: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L231)

## CoreResourceStructureInspection

[EN](../../../../en/sdk/reference/python/score.md#coreresourcestructureinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coreresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coreresourcestructureinspection)

**Cuándo usarla**　Muestra dónde fallan las declaraciones de recursos en una partitura suelta.

**Qué se obtiene**　Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreResourceStructureInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_core_resource_structure](score.md#validate_core_resource_structure)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L237)

## CoreSongReferenceInspection

[EN](../../../../en/sdk/reference/python/score.md#coresongreferenceinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coresongreferenceinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coresongreferenceinspection)

**Cuándo usarla**　Comprueba la pista melódica o documento de letra referenciados por una canción.

**Qué se obtiene**　Comprueba si se resuelven las referencias de Song examinadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreSongReferenceInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**Usado por** [validate_core_song_references](score.md#validate_core_song_references)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L32)

## CoreSpecialTrackReferenceInspection

[EN](../../../../en/sdk/reference/python/score.md#corespecialtrackreferenceinspection) · [JA](../../../../ja/sdk/reference/python/score.md#corespecialtrackreferenceinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#corespecialtrackreferenceinspection)

**Cuándo usarla**　Revisa las referencias de una pista especializada antes de abrirla.

**Qué se obtiene**　Determina si se pueden resolver la voz, el documento u otros destinos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreSpecialTrackReferenceInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**Usado por** [validate_core_special_track_references](score.md#validate_core_special_track_references)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L92)

## CoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/python/score.md#coresubtitleeditpreview) · [JA](../../../../ja/sdk/reference/python/score.md#coresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/score.md#coresubtitleeditpreview)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreSubtitleEditPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str` | — |
| `next_subtitle: str` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**Usado por** [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L213)

## CoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/python/score.md#coresubtitlepresenceeditpreview) · [JA](../../../../ja/sdk/reference/python/score.md#coresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/python/score.md#coresubtitlepresenceeditpreview)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreSubtitlePresenceEditPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str \| None` | — |
| `next_subtitle: str \| None` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**Usado por** [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) · [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L222)

## CoreTakeGroupDiagnostic

[EN](../../../../en/sdk/reference/python/score.md#coretakegroupdiagnostic) · [JA](../../../../ja/sdk/reference/python/score.md#coretakegroupdiagnostic) · [ZH](../../../../zh/sdk/reference/python/score.md#coretakegroupdiagnostic)

**Cuándo usarla**　Comprueba las tomas y el montaje guardado antes de cambiar de toma.

**Qué se obtiene**　Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreTakeGroupDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: Literal['invalid-id', 'duplicate-id', 'unresolved-track', 'unresolved-active-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1526)

## CoreTakeGroupInspection

[EN](../../../../en/sdk/reference/python/score.md#coretakegroupinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coretakegroupinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#coretakegroupinspection)

**Cuándo usarla**　Comprueba las tomas y el montaje guardado antes de cambiar de toma.

**Qué se obtiene**　Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreTakeGroupInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) · [validate_core_take_groups](score.md#validate_core_take_groups)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1532)

## CoreTempoMeterMap

[EN](../../../../en/sdk/reference/python/score.md#coretempometermap) · [JA](../../../../ja/sdk/reference/python/score.md#coretempometermap) · [ZH](../../../../zh/sdk/reference/python/score.md#coretempometermap)

**Cuándo usarla**　Quiero enumerar el punto tempo y el punto de escape en el mismo eje del tiempo.

**Qué se obtiene**　Lea PPQ, dos mapas independientes y el inicio y la longitud de cada medida.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Los dos mapas independientes en un reloj Tick de Puntuación original.

~~~python
CoreTempoMeterMap
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `ppq: int` | — |
| `duration_ticks: int \| None` | — |
| `bar_origin: int \| None` | — |
| `tempos: tuple[CoreTempoPoint, ...]` | — |
| `meters: tuple[CoreMeterPoint, ...]` | — |

**Usado por** [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L31) · [Contrato de la operación](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTempoPoint

[EN](../../../../en/sdk/reference/python/score.md#coretempopoint) · [JA](../../../../ja/sdk/reference/python/score.md#coretempopoint) · [ZH](../../../../zh/sdk/reference/python/score.md#coretempopoint)

**Cuándo usarla**　Quiero conseguir el BPM del punto de tempo guardado sin ningún error.

**Qué se obtiene**　Usted puede obtener el número predeterminado de Tick original y la nota trimestral BPM.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Fuente Tick y fracción BPM reducida exacta.

~~~python
CoreTempoPoint
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_tick: int` | — |
| `bpm_numerator: str` | — |
| `bpm_denominator: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L12) · [Contrato de la operación](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTitleEditPreview

[EN](../../../../en/sdk/reference/python/score.md#coretitleeditpreview) · [JA](../../../../ja/sdk/reference/python/score.md#coretitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/score.md#coretitleeditpreview)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreTitleEditPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_title: str` | — |
| `next_title: str` | — |
| `changed_pointers: tuple[Literal['/song/title'], ...]` | — |

**Usado por** [preview_core_title_edit](score.md#preview_core_title_edit)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L157)

## CoreVisitNote

[EN](../../../../en/sdk/reference/python/score.md#corevisitnote) · [JA](../../../../ja/sdk/reference/python/score.md#corevisitnote) · [ZH](../../../../zh/sdk/reference/python/score.md#corevisitnote)

**Cuándo usarla**　Distingue en el piano roll las apariciones repetidas de la misma nota de origen.

**Qué se obtiene**　Usa el ID de Visit y la posición de ejecución para cada aparición. Desde la nota, rastrea el clip, el ID original y el intervalo previo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![En la segunda parte de la temporada, solo hay dos playgrounds.](../../../../../images/api/es/visit-parts.svg)

La primera pasada incluye las dos notas de la parte rítmica. En la segunda esa parte queda en silencio y solo se oye la melodía.

Una nota autorizada ocurre en una visita final. La nota de fuente mantiene su puerta completa.

~~~python
CoreVisitNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `visit_id: str` | — |
| `note: CoreWindowNote` | — |
| `performance_start_tick: int` | — |
| `performance_end_tick: int` | — |

**Usado por** [read_core_visit_note_window](score.md#read_core_visit_note_window)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1926) · [Contrato de la operación](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreVocalReferenceInspection

[EN](../../../../en/sdk/reference/python/score.md#corevocalreferenceinspection) · [JA](../../../../ja/sdk/reference/python/score.md#corevocalreferenceinspection) · [ZH](../../../../zh/sdk/reference/python/score.md#corevocalreferenceinspection)

**Cuándo usarla**　Comprueba letras, voces y notas antes de entregarlas a un programa de canto.

**Qué se obtiene**　Comprueba si las referencias vocales examinadas corresponden a sus destinos en la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreVocalReferenceInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `core: CoreInspection` | — |
| `document_ids: tuple[str, ...]` | — |
| `voice_ids: tuple[str, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_core_vocal_references](score.md#validate_core_vocal_references)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L72)

## CoreWindowAlignment

[EN](../../../../en/sdk/reference/python/score.md#corewindowalignment) · [JA](../../../../ja/sdk/reference/python/score.md#corewindowalignment) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindowalignment)

**Cuándo usarla**　Mostrar dónde se sostiene una sílaba durante varias notas.

**Qué se obtiene**　Recupere los ID originales de notas y unidades, incluidas las notas fuera de la ventana, y el ID de voz si existe.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Una sílaba para dos notas](../../../../../images/api/es/lyric-window.svg)

Re4 y fa4 comparten «Ah». Mi4 no tiene letra.

Grupo de alineación original. Conserva todos los ID en el orden guardado incluso al cruzar un límite.

~~~python
CoreWindowAlignment
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `unit_ids: tuple[str, ...]` | — |
| `note_ids: tuple[str, ...]` | — |
| `voice_id: str \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2016)

## CoreWindowMidiEvent

[EN](../../../../en/sdk/reference/python/score.md#corewindowmidievent) · [JA](../../../../ja/sdk/reference/python/score.md#corewindowmidievent) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindowmidievent)

**Cuándo usarla**　Examinar mensajes simultáneos por tipo, canal escrito y nota de destino.

**Qué se obtiene**　Consulta el tick de origen, el desplazamiento del clip, los campos MIDI y, si se guardaron, el canal, el orden y el ID de la nota.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Mensajes MIDI durante un re4 sostenido](../../../../../images/api/es/midi-messages.svg)

La velocidad de ataque es 80. Durante la nota, CC11 pasa de 48 a 96, se aplica presión al canal y a re4, y el bend vuelve de 10240 al centro, 8192.

Un punto guardado y los valores MIDI originales del mensaje.

~~~python
CoreWindowMidiEvent
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `type: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `order: int \| None` | — |
| `channel: int \| None` | — |
| `target_note_id: str \| None` | — |
| `controller: int \| None` | — |
| `value: int \| None` | — |
| `program: int \| None` | — |
| `value14: int \| None` | — |
| `pitch: int \| None` | — |

**Usado por** [read_core_midi_event_window](score.md#read_core_midi_event_window)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2150)

## CoreWindowNote

[EN](../../../../en/sdk/reference/python/score.md#corewindownote) · [JA](../../../../ja/sdk/reference/python/score.md#corewindownote) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindownote)

**Cuándo usarla**　Dibuja en el piano roll las notas de una toma guardada que suenan en la selección.

**Qué se obtiene**　Lee pista, clip, altura o ranura de percusión y ticks inicial y final de cada nota solapada, incluidas las iniciadas antes de la selección.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
CoreWindowNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int \| None` | — |
| `sound_slot_id: str \| None` | — |
| `velocity: int \| None` | — |
| `probability: float` | — |

**Usado por** [read_core_note_window](score.md#read_core_note_window)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1827) · [Contrato de la operación](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

[EN](../../../../en/sdk/reference/python/score.md#corewindowphoneme) · [JA](../../../../ja/sdk/reference/python/score.md#corewindowphoneme) · [ZH](../../../../zh/sdk/reference/python/score.md#corewindowphoneme)

**Cuándo usarla**　Pasar un fonema escrito a otro editor con su tiempo original.

**Qué se obtiene**　Leer símbolo, alfabeto, ID de unidad, nota opcional, tiempo y orden en caso de empate.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Leer la consonante que precede a una nota](../../../../../images/api/es/phoneme-window.svg)

En «Sa», la cantante inicia la s antes del primer pulso del estribillo. El clip empieza en el tick 3840. La s se adelanta 120 ticks y ocupa 3720–3880. La vocal a ocupa 3880–4440.

Evento fonético escrito, con su desplazamiento original en el clip y su intervalo completo en el score.

~~~python
CoreWindowPhoneme
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `unit_id: str` | — |
| `alphabet: str` | — |
| `symbol: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `note_id: str \| None` | — |
| `namespace: str \| None` | — |
| `order: int \| None` | — |

**Usado por** [read_core_phoneme_window](score.md#read_core_phoneme_window)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2074)

## DraftTimeMapEvaluation

[EN](../../../../en/sdk/reference/python/score.md#drafttimemapevaluation) · [JA](../../../../ja/sdk/reference/python/score.md#drafttimemapevaluation) · [ZH](../../../../zh/sdk/reference/python/score.md#drafttimemapevaluation)

**Cuándo usarla**　Expresa una posición de una partitura o proyecto de borrador en otra base temporal.

**Qué se obtiene**　Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
DraftTimeMapEvaluation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `map_id: str` | — |
| `from_clock_id: str` | — |
| `to_clock_id: str` | — |
| `coordinate: Fraction` | — |

**Usado por** [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) · [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15)

## evaluate_draft_core_time_map

[EN](../../../../en/sdk/reference/python/score.md#evaluate_draft_core_time_map) · [JA](../../../../ja/sdk/reference/python/score.md#evaluate_draft_core_time_map) · [ZH](../../../../zh/sdk/reference/python/score.md#evaluate_draft_core_time_map)

**Cuándo usarla**　Expresa una posición de una partitura o proyecto de borrador en otra base temporal.

**Qué se obtiene**　Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Evaluar un diseño independiente verificado de la tarjeta no audio de Score.

~~~python
evaluate_draft_core_time_map(source: bytes | bytearray, max_byte_length: int, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**Llamada** `evaluate_draft_core_time_map(source, max_byte_length, map_id, numerator, denominator)`

**Devuelve** `DraftTimeMapEvaluation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## evaluate_draft_ostfp_time_map

[EN](../../../../en/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map) · [JA](../../../../ja/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map) · [ZH](../../../../zh/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map)

**Cuándo usarla**　Expresa una posición de una partitura o proyecto de borrador en otra base temporal.

**Qué se obtiene**　Evalúa el mapa temporal guardado. Elige la operación para una partitura suelta o un paquete.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Evaluar un mapa con el contexto de propiedad de producción verificado del paquete.

~~~python
evaluate_draft_ostfp_time_map(source: bytes | bytearray, limits: OstfpLimits, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**Llamada** `evaluate_draft_ostfp_time_map(source, limits, map_id, numerator, denominator)`

**Devuelve** `DraftTimeMapEvaluation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## export_notation_multi_measure_rests

[EN](../../../../en/sdk/reference/python/score.md#export_notation_multi_measure_rests) · [JA](../../../../ja/sdk/reference/python/score.md#export_notation_multi_measure_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#export_notation_multi_measure_rests)

**Cuándo usarla**　Comprobar los grupos de silencios antes de exportar.

**Qué se obtiene**　Devuelve la partitura migrada y bloquea la salida con pérdida hasta que se autorice.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Exporta silencios de varios compases para la edición elegida e informa de la pérdida visual.

~~~python
export_notation_multi_measure_rests(source: bytes | bytearray, target: str, allow_display_loss: bool=False) -> tuple[ByteSequence | None, tuple[str, ...]]
~~~

**Llamada** `export_notation_multi_measure_rests(source, target, allow_display_loss)`

**Devuelve** `tuple[ByteSequence | None, tuple[str, ...]]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1393) · [Contrato de la operación](../../API_REFERENCE.md#multi-measure-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/multi-rests.py#L25)

## inspect_core

[EN](../../../../en/sdk/reference/python/score.md#inspect_core) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_core) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_core)

**Cuándo usarla**　Muestra la información básica de una partitura conservando sus bytes originales.

**Qué se obtiene**　Lee el título, la versión, la resolución PPQ y los bytes originales de una partitura Core compatible.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar los metadatos de núcleo y mantener los bajos exactos, o elevar SdkError.

~~~python
inspect_core(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**Llamada** `inspect_core(source, max_byte_length)`

**Devuelve** `CoreInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L28) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/preserve_core.py#L16)

## inspect_core_migration_source

[EN](../../../../en/sdk/reference/python/score.md#inspect_core_migration_source) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_core_migration_source) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_core_migration_source)

**Cuándo usarla**　Detecta impedimentos antes de migrar una partitura anterior.

**Qué se obtiene**　Examina el original, su versión, los recursos declarados y los impedimentos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Conservar los bajos de núcleo independientes y inspeccionar la versión, los recursos y las referencias apoyadas.

~~~python
inspect_core_migration_source(source: bytes | bytearray, max_byte_length: int) -> CoreMigrationSource
~~~

**Llamada** `inspect_core_migration_source(source, max_byte_length)`

**Devuelve** `CoreMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L769) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L893)

## inspect_native_core_candidate

[EN](../../../../en/sdk/reference/python/score.md#inspect_native_core_candidate) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_native_core_candidate) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_native_core_candidate)

**Cuándo usarla**　Abre una partitura suelta específicamente como Core 6.0.0.

**Qué se obtiene**　Examina la cabecera y el alcance compatible y recupera los bytes originales y la información básica.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar los metadatos de la base del candidato y las referencias de la canción, manteniendo los bajos de entrada exactos.

~~~python
inspect_native_core_candidate(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**Llamada** `inspect_native_core_candidate(source, max_byte_length)`

**Devuelve** `CoreInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L193) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.py#L37)

## inspect_native_core_draft

[EN](../../../../en/sdk/reference/python/score.md#inspect_native_core_draft) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_native_core_draft) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_native_core_draft)

**Cuándo usarla**　Abre un documento Core experimental anterior.

**Qué se obtiene**　Usa el lector del identificador de borrador para obtener los bytes originales y un resumen de la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar el proyecto de metadatos de núcleo y las referencias de canciones, manteniendo los bajos de entrada exactos.

~~~python
inspect_native_core_draft(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**Llamada** `inspect_native_core_draft(source, max_byte_length)`

**Devuelve** `CoreInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L188) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L3730)

## inspect_supplied_core_resource

[EN](../../../../en/sdk/reference/python/score.md#inspect_supplied_core_resource) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_supplied_core_resource) · [ZH](../../../../zh/sdk/reference/python/score.md#inspect_supplied_core_resource)

**Cuándo usarla**　Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core.

**Qué se obtiene**　Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Coteja los bytes aportados por el anfitrión con un recurso de Core sin abrir su URI.

~~~python
inspect_supplied_core_resource(source: bytes | bytearray, resource_id: str, supplied: bytes | bytearray, max_score_bytes: int, max_resource_bytes: int) -> dict[str, object]
~~~

**Llamada** `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L253) · [Contrato de la operación](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/inspect-resource.py#L7)

## NativeHistoryEntry

[EN](../../../../en/sdk/reference/python/score.md#nativehistoryentry) · [JA](../../../../ja/sdk/reference/python/score.md#nativehistoryentry) · [ZH](../../../../zh/sdk/reference/python/score.md#nativehistoryentry)

**Cuándo usarla**　Examina el historial de cambios guardado en un paquete.

**Qué se obtiene**　Sigue cada entrada hasta su objeto guardado para detectar incoherencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
NativeHistoryEntry
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `path: str` | — |
| `kind: str` | — |
| `format_version: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L17)

## NativeHistoryValidation

[EN](../../../../en/sdk/reference/python/score.md#nativehistoryvalidation) · [JA](../../../../ja/sdk/reference/python/score.md#nativehistoryvalidation) · [ZH](../../../../zh/sdk/reference/python/score.md#nativehistoryvalidation)

**Cuándo usarla**　Examina el historial de cambios guardado en un paquete.

**Qué se obtiene**　Sigue cada entrada hasta su objeto guardado para detectar incoherencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
NativeHistoryValidation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `entries: tuple[NativeHistoryEntry, ...]` | — |
| `source_history_id: str \| None` | — |

**Usado por** [validate_native_ostfp_history](score.md#validate_native_ostfp_history)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L27)

## plan_transport_block

[EN](../../../../en/sdk/reference/python/score.md#plan_transport_block) · [JA](../../../../ja/sdk/reference/python/score.md#plan_transport_block) · [ZH](../../../../zh/sdk/reference/python/score.md#plan_transport_block)

**Cuándo usarla**　Quiero especificar la sección de lectura del bloque de reproducción, incluyendo paradas, busca y bucles.

**Qué se obtiene**　No depende del dispositivo de audio, puede obtener la sección de reproducción y la siguiente posición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Planifique un bloque finito comenzando en un marco de reproducción seleccionado por el host.

~~~python
plan_transport_block(position_frame: int, total_frames: int, block_frames: int, *, playing: bool, loop: tuple[int, int] | None=None, max_spans: int) -> TransportBlock
~~~

**Llamada** `plan_transport_block(position_frame, total_frames, block_frames, playing=playing, loop=loop, max_spans=max_spans)`

**Devuelve** `TransportBlock`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_transport.py#L18) · [Contrato de la operación](../../API_REFERENCE.md#plan-a-playback-frame-block) · [Ejemplo de uso](../../../../../../examples/sdk/check_transport_block.py#L42)

## preview_core_subtitle_addition

[EN](../../../../en/sdk/reference/python/score.md#preview_core_subtitle_addition) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_addition) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_subtitle_addition)

**Cuándo usarla**　Revisa la adición de un subtítulo a una canción que no lo tiene.

**Qué se obtiene**　Obtén una vista previa que puedes contrastar con la identidad del original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Introducción de un subtitulo perdido.

~~~python
preview_core_subtitle_addition(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**Llamada** `preview_core_subtitle_addition(source, subtitle, max_byte_length)`

**Devuelve** `CoreSubtitlePresenceEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L237) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_edit

[EN](../../../../en/sdk/reference/python/score.md#preview_core_subtitle_edit) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_edit) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_subtitle_edit)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Substitución previa de un subtitulo de núcleo estándar existente.

~~~python
preview_core_subtitle_edit(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitleEditPreview
~~~

**Llamada** `preview_core_subtitle_edit(source, subtitle, max_byte_length)`

**Devuelve** `CoreSubtitleEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L230) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_removal

[EN](../../../../en/sdk/reference/python/score.md#preview_core_subtitle_removal) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_removal) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_subtitle_removal)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Eliminar el título de un subtitulo existente.

~~~python
preview_core_subtitle_removal(source: bytes | bytearray, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**Llamada** `preview_core_subtitle_removal(source, max_byte_length)`

**Devuelve** `CoreSubtitlePresenceEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L246) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_title_edit

[EN](../../../../en/sdk/reference/python/score.md#preview_core_title_edit) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_title_edit) · [ZH](../../../../zh/sdk/reference/python/score.md#preview_core_title_edit)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prevía los bajos de núcleo independientes exactos que produciría una edición de título.

~~~python
preview_core_title_edit(source: bytes | bytearray, title: str, max_byte_length: int) -> CoreTitleEditPreview
~~~

**Llamada** `preview_core_title_edit(source, title, max_byte_length)`

**Devuelve** `CoreTitleEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L165) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## read_core_lyric_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_lyric_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_lyric_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_lyric_window)

**Cuándo usarla**　Mostrar la letra de la pista seleccionada junto a sus notas en un editor vocal.

**Qué se obtiene**　Obtenga las notas del intervalo y siga los ID originales para ver cuáles comparten una sílaba.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Una sílaba para dos notas](../../../../../images/api/es/lyric-window.svg)

Re4 y fa4 comparten «Ah». Mi4 no tiene letra.

Lee las notas guardadas y sus grupos de letra en un intervalo semiabierto de la pista en ticks de origen.

~~~python
read_core_lyric_window(source: bytes | bytearray, track_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> CoreLyricWindow
~~~

**Llamada** `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Devuelve** `CoreLyricWindow`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2034) · [Contrato de la operación](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [Ejemplo de uso](../../../../../../examples/sdk/lyric-window/read.py#L5)

## read_core_midi_event_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_midi_event_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_midi_event_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_midi_event_window)

**Cuándo usarla**　Mostrar en una pista de control los puntos de CC, presión y bend del clip elegido.

**Qué se obtiene**　Obtén cada valor MIDI guardado con su posición original dentro del pasaje.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Mensajes MIDI durante un re4 sostenido](../../../../../images/api/es/midi-messages.svg)

La velocidad de ataque es 80. Durante la nota, CC11 pasa de 48 a 96, se aplica presión al canal y a re4, y el bend vuelve de 10240 al centro, 8192.

Lee los mensajes MIDI de un clip en los ticks de origen [start_tick, end_tick).

~~~python
read_core_midi_event_window(source: bytes | bytearray, track_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowMidiEvent]
~~~

**Llamada** `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Devuelve** `list[CoreWindowMidiEvent]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2177) · [Contrato de la operación](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [Ejemplo de uso](../../../../../../examples/sdk/check-clap-note-adoption.py#L24)

## read_core_note_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_note_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_note_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_note_window)

**Cuándo usarla**　Dibuja en el piano roll las notas de una toma guardada que suenan en la selección.

**Qué se obtiene**　Lee pista, clip, altura o ranura de percusión y ticks inicial y final de cada nota solapada, incluidas las iniciadas antes de la selección.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![La melodía y la percusión en el piano roll](../../../../../images/api/es/core-note-window.svg)

La franja coloreada selecciona los ticks 360 a 600. Si una nota comienza antes del tick 360 y continúa dentro de la selección, se obtiene su inicio y duración originales.

Leer las notas de puntuación salvas elegibles en el reloj de fuente, en orden de pista/clip/note.

~~~python
read_core_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int, track_id: str | None=None, clip_id: str | None=None) -> list[CoreWindowNote]
~~~

**Llamada** `read_core_note_window(source, start_tick, end_tick, max_input_bytes, max_checks, track_id, clip_id)`

**Devuelve** `list[CoreWindowNote]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1839) · [Contrato de la operación](../../API_REFERENCE.md#read-a-core-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/check-mpe-adoption.py#L72)

## read_core_phoneme_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_phoneme_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_phoneme_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_phoneme_window)

**Cuándo usarla**　Mostrar en un editor vocal dónde empieza una consonante antes de la nota.

**Qué se obtiene**　Obtener el intervalo completo, el desplazamiento en el clip y la unidad de letra de cada fonema.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Leer la consonante que precede a una nota](../../../../../images/api/es/phoneme-window.svg)

En «Sa», la cantante inicia la s antes del primer pulso del estribillo. El clip empieza en el tick 3840. La s se adelanta 120 ticks y ocupa 3720–3880. La vocal a ocupa 3880–4440.

Lee los fonemas temporizados de una voz y un clip que se solapan con un intervalo semiabierto de ticks de origen.

~~~python
read_core_phoneme_window(source: bytes | bytearray, voice_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowPhoneme]
~~~

**Llamada** `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Devuelve** `list[CoreWindowPhoneme]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2089) · [Contrato de la operación](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [Ejemplo de uso](../../../../../../examples/sdk/phoneme-window/check_candidates.py#L54)

## read_core_tempo_meter_map

[EN](../../../../en/sdk/reference/python/score.md#read_core_tempo_meter_map) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_tempo_meter_map) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_tempo_meter_map)

**Cuándo usarla**　Quiero mostrar los marcadores de temporane y de estimulación de DAW hasta el centro de la canción.

**Qué se obtiene**　Usted puede conseguir todos los puntos de tempo núcleo y puntos de estimulación con el Tick Fuente original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lea los tempos de paso ordenados y los metros autorizados en una puntuación Core 5.4 o 6.0.

~~~python
read_core_tempo_meter_map(source: bytes | bytearray, max_input_bytes: int, max_points: int) -> CoreTempoMeterMap
~~~

**Llamada** `read_core_tempo_meter_map(source, max_input_bytes, max_points)`

**Devuelve** `CoreTempoMeterMap`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L45) · [Contrato de la operación](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [Ejemplo de uso](../../../../../../examples/sdk/check_core_tempo_meter_map.py#L41)

## read_core_visit_note_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_visit_note_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_visit_note_window) · [ZH](../../../../zh/sdk/reference/python/score.md#read_core_visit_note_window)

**Cuándo usarla**　Muestra en orden de ejecución las notas de la toma elegida en la segunda pasada.

**Qué se obtiene**　Para las notas solapadas, lee el ID de Visit, posición original, altura o ranura de percusión y ticks de inicio y fin de ejecución tras aplicar Parts fijas o silenciosas y sus cortes por pista.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Se utilizan en dos juegos, entre la toma y la zona de pronunciación](../../../../../images/api/es/visit-notes.svg)

En la misma posición escrita suena la altura MIDI 67 en la primera pasada y la 60 de otra toma en la segunda. El eje horizontal indica el orden de reproducción. La segunda nota termina en el límite de la Visit.

Encuentra puertas que cubren una ventana de rendimiento medio abierta para las pistas fixas en un plan finito resuelto.

~~~python
read_core_visit_note_window(source: bytes | bytearray, plan_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreVisitNote]
~~~

**Llamada** `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)`

**Devuelve** `list[CoreVisitNote]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1934) · [Contrato de la operación](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/check-clap-note-adoption.py#L22)

## read_notation_multi_measure_rests

[EN](../../../../en/sdk/reference/python/score.md#read_notation_multi_measure_rests) · [JA](../../../../ja/sdk/reference/python/score.md#read_notation_multi_measure_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#read_notation_multi_measure_rests)

**Cuándo usarla**　Obtener los intervalos de silencios de varios compases.

**Qué se obtiene**　Devuelve el inicio y el fin exclusivo de cada intervalo en orden de escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lee en orden de escritura los intervalos validados de silencios de varios compases.

~~~python
read_notation_multi_measure_rests(source: bytes | bytearray, include_suggestions: bool=False) -> tuple[tuple[int, int], ...]
~~~

**Llamada** `read_notation_multi_measure_rests(source, include_suggestions)`

**Devuelve** `tuple[tuple[int, int], ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1386) · [Contrato de la operación](../../API_REFERENCE.md#multi-measure-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.py#L83)

## remove_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#remove_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#remove_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#remove_core_subtitle)

**Cuándo usarla**　Elimina un subtítulo guardado.

**Qué se obtiene**　Obtén el resultado sin el campo de subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Eliminar un subtítulo de lenguaje original existente.

~~~python
remove_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int) -> ByteSequence
~~~

**Llamada** `remove_core_subtitle(source, expected, max_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L282) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_core_title

[EN](../../../../en/sdk/reference/python/score.md#replace_candidate_core_title) · [JA](../../../../ja/sdk/reference/python/score.md#replace_candidate_core_title) · [ZH](../../../../zh/sdk/reference/python/score.md#replace_candidate_core_title)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Produce una revisión de núcleo del candidato con sólo el token /song/title cambiado.

~~~python
replace_candidate_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**Llamada** `replace_candidate_core_title(source, expected, title, max_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L197) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/shared_session.py#L28)

## replace_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#replace_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#replace_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#replace_core_subtitle)

**Cuándo usarla**　Corrige el texto de un subtítulo existente.

**Qué se obtiene**　Obtén el resultado con el subtítulo sustituido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Reemplazar un subtitulo de lenguaje original existente en un núcleo independiente.

~~~python
replace_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**Llamada** `replace_core_subtitle(source, expected, subtitle, max_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L268) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_core_title

[EN](../../../../en/sdk/reference/python/score.md#replace_core_title) · [JA](../../../../ja/sdk/reference/python/score.md#replace_core_title) · [ZH](../../../../zh/sdk/reference/python/score.md#replace_core_title)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Produce una revisión de núcleo independiente con sólo el token /song/title cambiado.

~~~python
replace_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**Llamada** `replace_core_title(source, expected, title, max_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L190) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## set_candidate_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#set_candidate_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#set_candidate_core_subtitle) · [ZH](../../../../zh/sdk/reference/python/score.md#set_candidate_core_subtitle)

**Cuándo usarla**　Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.

**Qué se obtiene**　Obtén el resultado editado por separado de la entrada original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Configure el subtítulo de un candidato independiente Core, o eliminarlo con None.

~~~python
set_candidate_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str | None, max_byte_length: int) -> ByteSequence
~~~

**Llamada** `set_candidate_core_subtitle(source, expected, subtitle, max_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core.py#L204) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stage_core_midi_event_values

[EN](../../../../en/sdk/reference/python/score.md#stage_core_midi_event_values) · [JA](../../../../ja/sdk/reference/python/score.md#stage_core_midi_event_values) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_core_midi_event_values)

**Cuándo usarla**　Quiero editar el valor seleccionado del evento MIDI sin pantalla.

**Qué se obtiene**Valores seleccionados de MIDI en una puntuación Core revisada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Estadio cambios de valor MIDI como ID de evento a (antes, después) pares dentro de una selección revisada.

~~~python
stage_core_midi_event_values(source: bytes | bytearray, changes: Mapping[str, tuple[int, int]], *, track_id: str, clip_id: str, start_tick: int, end_tick: int, selected_event_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**Llamada** `stage_core_midi_event_values(source, changes, track_id=track_id, clip_id=clip_id, start_tick=start_tick, end_tick=end_tick, selected_event_ids=selected_event_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_midi_edit.py#L20) · [Contrato de la operación](../../API_REFERENCE.md#stage-existing-core-midi-event-values) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_headless_midi_edit.py#L81)

## stage_core_note_edits

[EN](../../../../en/sdk/reference/python/score.md#stage_core_note_edits) · [JA](../../../../ja/sdk/reference/python/score.md#stage_core_note_edits) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_core_note_edits)

**Cuándo usarla**　Quiero mover, estirar y eliminar las notas anteriores en el mismo clip.

**Qué se obtiene**　Los identificadores y selecciones del original pueden ser confirmados y se pueden obtener candidatos guardados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Notas seleccionadas en un solo Clip de núcleo. Un par de Tick Fuente reemplaza la puerta, Ninguno elimina.

~~~python
stage_core_note_edits(source: bytes | bytearray, changes: Mapping[str, tuple[int, int] | None], *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**Llamada** `stage_core_note_edits(source, changes, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_note_edit.py#L41) · [Contrato de la operación](../../API_REFERENCE.md#stage-direct-core-note-edits) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_direct_note_edits.py#L48)

## stage_core_note_placements

[EN](../../../../en/sdk/reference/python/score.md#stage_core_note_placements) · [JA](../../../../ja/sdk/reference/python/score.md#stage_core_note_placements) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_core_note_placements)

**Cuándo usarla**　Preparar alturas y tiempos revisados en un clip melódico vacío.

**Qué se obtiene**　Comprueba el destino y el origen, rechaza solapamientos y devuelve un candidato que solo modifica la lista de notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara hasta 64 notas con altura y sin solapamientos en un clip melódico vacío y activo.

~~~python
stage_core_note_placements(source: bytes | bytearray, notes: Sequence[CoreNotePlacement], *, track_id: str, clip_id: str, expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**Llamada** `stage_core_note_placements(source, notes, track_id=track_id, clip_id=clip_id, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_note_staging.py#L22) · [Ejemplo de uso](../../../../../../examples/sdk/preview-audio-note-alignment.py#L116)

## stage_notation_beams

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_beams) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_beams) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_beams)

**Cuándo usarla**　Agrupar las barras por pulso y separarlas antes de las notas seleccionadas.

**Qué se obtiene**　Registra barras y barras parciales por voz y devuelve una partitura candidata que conserva la reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Reagrupa por negras o negras con puntillo y permite separar antes de los eventos indicados.

~~~python
stage_notation_beams(source: bytes | bytearray, break_before: Sequence[str]=()) -> ByteSequence
~~~

**Llamada** `stage_notation_beams(source, break_before)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1283) · [Contrato de la operación](../../API_REFERENCE.md#beams-by-beat) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/beams.py#L14)

## stage_notation_courtesy_accidentals

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_courtesy_accidentals) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_courtesy_accidentals) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_courtesy_accidentals)

**Cuándo usarla**　Añadir alteraciones de cortesía a notas principales o de adorno.

**Qué se obtiene**　Devuelve una partitura candidata con signos de cortesía en el formato elegido y conserva la altura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las alteraciones de cortesía de notas principales y de adorno sin modificar su altura.

~~~python
stage_notation_courtesy_accidentals(source: bytes | bytearray, courtesy: Sequence[tuple[str, str, str] | tuple[str, str, str, int] | tuple[str, str, str, int, int]]) -> ByteSequence
~~~

**Llamada** `stage_notation_courtesy_accidentals(source, courtesy)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1351) · [Contrato de la operación](../../API_REFERENCE.md#courtesy-accidentals) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/courtesy.py#L16)

## stage_notation_ending

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_ending) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_ending) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_ending)

**Cuándo usarla**　Acortar el último compás para completar la anacrusa y añadir una barra final.

**Qué se obtiene**　Devuelve una partitura candidata con el último compás, la barra derecha y los finales de los clips y de la canción actualizados sin cambiar las notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Define la duración del último compás y su barra derecha. Cero restaura la duración del compás vigente.

~~~python
stage_notation_ending(source: bytes | bytearray, final_bar_ticks: int, right_barline: str='light-heavy') -> ByteSequence
~~~

**Llamada** `stage_notation_ending(source, final_bar_ticks, right_barline)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1294) · [Contrato de la operación](../../API_REFERENCE.md#closing-measures-and-barlines) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py#L50)

## stage_notation_grace_notes

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_grace_notes) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_grace_notes) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_grace_notes)

**Cuándo usarla**　Colocar adornos antes o después de una nota y elegir su barra y figura.

**Qué se obtiene**　Devuelve una partitura candidata con adornos ordenados y conserva el inicio y la duración de la nota principal.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye los adornos en orden sin mover ni acortar las notas principales.

~~~python
stage_notation_grace_notes(source: bytes | bytearray, graces: Sequence[tuple[str, str, str, int, str, bool]]) -> ByteSequence
~~~

**Llamada** `stage_notation_grace_notes(source, graces)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1342) · [Contrato de la operación](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L513)

## stage_notation_jump

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_jump) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_jump) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_jump)

**Cuándo usarla**　Volver al inicio o al Segno y terminar en Fine o continuar en la Coda.

**Qué se obtiene**　Devuelve una partitura candidata con las indicaciones y destinos de D.C. o D.S. y el orden finito de reproducción con repeticiones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Indica un retorno D.C. o D.S. con Fine o Coda opcional. Cero elimina el salto.

~~~python
stage_notation_jump(source: bytes | bytearray, jump_after: int, return_stop: int=0, segno: int | None=None, coda: int | None=None) -> ByteSequence
~~~

**Llamada** `stage_notation_jump(source, jump_after, return_stop, segno, coda)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1312) · [Contrato de la operación](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/jump.py#L17)

## stage_notation_marks

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_marks) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_marks) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_marks)

**Cuándo usarla**　Añadir dinámicas y articulaciones a las notas y mostrar cambios de intensidad.

**Qué se obtiene**　Devuelve una partitura candidata con marcas y reguladores actualizados sin cambiar las notas de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye dinámicas, articulaciones y reguladores por ID de nota sin cambiar la reproducción de las notas.

~~~python
stage_notation_marks(source: bytes | bytearray, marks: Sequence[tuple[str, str]], hairpins: Sequence[tuple[str, str, str]]) -> ByteSequence
~~~

**Llamada** `stage_notation_marks(source, marks, hairpins)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1324) · [Contrato de la operación](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.py#L86)

## stage_notation_melody

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_melody) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_melody) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_melody)

**Cuándo usarla**　Introducir una melodía que cruza barras de compás y guardar tanto su interpretación como su notación.

**Qué se obtiene**　Añade silencios y ligaduras por voz y guarda las voces superior e inferior del mismo pentagrama en pistas separadas. Cada voz admite acordes de hasta ocho notas, puntillos simples o dobles y tresillos o quintillos por tiempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Crea una melodía con cambios de compás opcionales o sustituye toda la lista de notas de una salida anterior idéntica. PPQ 480, cuadrícula de corcheas o semicorcheas con puntillo. Admite acordes, una voz inferior y tresillos o quintillos dentro de un tiempo.

~~~python
stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement], source: bytes | bytearray | None=None, *, allow_chords: bool=False, lower_voice: Sequence[CoreNotePlacement] | None=None, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**Llamada** `stage_notation_melody(measure_count, notes, source, allow_chords=allow_chords, lower_voice=lower_voice, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1234) · [Contrato de la operación](../../API_REFERENCE.md#native-melody-editing) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/edit.py#L16)

## stage_notation_multi_measure_rests

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_multi_measure_rests) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_multi_measure_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_multi_measure_rests)

**Cuándo usarla**　Agrupar compases consecutivos de silencio.

**Qué se obtiene**　Devuelve una partitura candidata con las agrupaciones y conserva los compases y las posiciones de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las agrupaciones sin eliminar compases ni modificar la reproducción.

~~~python
stage_notation_multi_measure_rests(source: bytes | bytearray, ranges: Sequence[tuple[int, int]]) -> ByteSequence
~~~

**Llamada** `stage_notation_multi_measure_rests(source, ranges)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1378) · [Contrato de la operación](../../API_REFERENCE.md#multi-measure-rests) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/compatibility.py#L85)

## stage_notation_phrasing

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_phrasing) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_phrasing) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_phrasing)

**Cuándo usarla**　Marcar el fraseo con ligaduras y añadir trinos o calderones.

**Qué se obtiene**　Devuelve una partitura candidata con ligaduras, adornos y pausas actualizados sin cambiar las dinámicas ni las notas de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las ligaduras de expresión, los adornos, calderones, respiraciones y cesuras conservando dinámicas y notas de reproducción.

~~~python
stage_notation_phrasing(source: bytes | bytearray, symbols: Sequence[tuple[str, str]], slurs: Sequence[tuple[str, str, str, str]]) -> ByteSequence
~~~

**Llamada** `stage_notation_phrasing(source, symbols, slurs)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1333) · [Contrato de la operación](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/phrasing.py#L17)

## stage_notation_repeats

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_repeats) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_repeats) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_repeats)

**Cuándo usarla**　Escribir repeticiones y casillas y reproducirlas en orden.

**Qué se obtiene**　Devuelve una partitura candidata con las repeticiones y el orden finito actualizados sin duplicar las notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las repeticiones y el plan finito. Una lista vacía elimina las repeticiones y conserva el salto.

~~~python
stage_notation_repeats(source: bytes | bytearray, repeats: Sequence[tuple[int, int, int] | tuple[int, int, int, int, int]]) -> ByteSequence
~~~

**Llamada** `stage_notation_repeats(source, repeats)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1303) · [Contrato de la operación](../../API_REFERENCE.md#repeats-and-alternate-endings) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/repeats.py#L17)

## stage_notation_rests

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_rests) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_rests) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_rests)

**Cuándo usarla**　Dividir o unir silencios en cada voz.

**Qué se obtiene**　Devuelve una partitura candidata con silencios en las posiciones y duraciones elegidas y conserva las notas de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye los grupos de silencios sin cambiar las notas de reproducción.

~~~python
stage_notation_rests(source: bytes | bytearray, rests: Sequence[tuple[str, int, int, int]]) -> ByteSequence
~~~

**Llamada** `stage_notation_rests(source, rests)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1370) · [Contrato de la operación](../../API_REFERENCE.md#musicxml-interchange-documented-develop-profile) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L31)

## stage_notation_spelling

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_spelling) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_spelling) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_spelling)

**Cuándo usarla**　Editar la armadura y la escritura de las notas por compás conservando la reproducción.

**Qué se obtiene**　Calcula las alteraciones de cada pentagrama según la armadura y la escritura de las alturas solicitadas, y devuelve una partitura candidata editable.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las armaduras y la escritura de las alturas en la partitura sin cambiar las notas reproducidas.

~~~python
stage_notation_spelling(source: bytes | bytearray, keys: Sequence[tuple[int, int]], names: Sequence[tuple[str, str]]) -> ByteSequence
~~~

**Llamada** `stage_notation_spelling(source, keys, names)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1259) · [Contrato de la operación](../../API_REFERENCE.md#key-signatures-and-spelling) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L228)

## stage_notation_splits

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_splits) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_splits) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_splits)

**Cuándo usarla**　Dividir y ligar notas escritas sin cambiar la reproducción.

**Qué se obtiene**　Devuelve una partitura candidata con notas o acordes divididos y ligados en las posiciones elegidas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Sustituye las divisiones manuales sin modificar las notas de reproducción.

~~~python
stage_notation_splits(source: bytes | bytearray, splits: Sequence[tuple[str, int]]) -> ByteSequence
~~~

**Llamada** `stage_notation_splits(source, splits)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1361) · [Contrato de la operación](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/move_staff.py#L510)

## stage_notation_transposition

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_transposition) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_transposition) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_notation_transposition)

**Cuándo usarla**　Crear una parte para un instrumento transpositor conservando las alturas reales en la reproducción.

**Qué se obtiene**　Fija el intervalo de la nota escrita a la real y devuelve una partitura candidata con la notación actualizada, incluidas las armaduras y las notas ligadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Fija el intervalo absoluto de la nota escrita a la nota real. Conserva las alturas y la posición temporal de las notas de Core.

~~~python
stage_notation_transposition(source: bytes | bytearray, diatonic: int, chromatic: int, octave_change: int=0) -> ByteSequence
~~~

**Llamada** `stage_notation_transposition(source, diatonic, chromatic, octave_change)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1267) · [Contrato de la operación](../../API_REFERENCE.md#transposing-instruments) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L278)

## stage_piano_score

[EN](../../../../en/sdk/reference/python/score.md#stage_piano_score) · [JA](../../../../ja/sdk/reference/python/score.md#stage_piano_score) · [ZH](../../../../zh/sdk/reference/python/score.md#stage_piano_score)

**Cuándo usarla**　Escribir ambas manos del piano en un sistema de dos pentagramas y mover notas al otro pentagrama conservando la mano que las toca.

**Qué se obtiene**　Reúne los pentagramas en clave de sol y de fa en una parte y devuelve una partitura candidata que cambia únicamente el pentagrama de las notas seleccionadas. Cada mano puede usar puntillos simples o dobles y distintos grupos irregulares.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Escribe una parte de piano con pentagramas en clave de sol y de fa. Los ID de notas cruzadas cambian solo el pentagrama donde se muestran. Admite valores con puntillo y tresillos o quintillos dentro de un tiempo.

~~~python
stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement], cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None=None, *, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**Llamada** `stage_piano_score(measure_count, right, left, cross_staff_note_ids, source, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1244) · [Contrato de la operación](../../API_REFERENCE.md#piano-grand-staff) · [Ejemplo de uso](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py#L22)

## TransportBlock

[EN](../../../../en/sdk/reference/python/score.md#transportblock) · [JA](../../../../ja/sdk/reference/python/score.md#transportblock) · [ZH](../../../../zh/sdk/reference/python/score.md#transportblock)

**Cuándo usarla**　Quiero recibir el resultado de procesamiento del bloque de reproducción.

**Qué se obtiene**　Puede comprobar el número de secciones de lectura y marcos silenciosos, y el siguiente estado de reproducción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Tapas de Playback (marca de inicio, conteo de marcos), luego silencio y el siguiente estado.

~~~python
TransportBlock
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `spans: tuple[tuple[int, int], ...]` | — |
| `silence_frames: int` | — |
| `next_frame: int` | — |
| `playing: bool` | — |

**Usado por** [plan_transport_block](score.md#plan_transport_block)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_core_transport.py#L9) · [Contrato de la operación](../../API_REFERENCE.md#plan-a-playback-frame-block)

## validate_candidate_core_take_groups

[EN](../../../../en/sdk/reference/python/score.md#validate_candidate_core_take_groups) · [JA](../../../../ja/sdk/reference/python/score.md#validate_candidate_core_take_groups) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_candidate_core_take_groups)

**Cuándo usarla**　Comprueba las tomas y el montaje guardado antes de cambiar de toma.

**Qué se obtiene**　Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las semánticas heredadas de Take Group y Clip Choice en un candidato Core Score.

~~~python
validate_candidate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**Llamada** `validate_candidate_core_take_groups(source, max_byte_length, max_checks)`

**Devuelve** `CoreTakeGroupInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1617) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../examples/sdk/tool-session/session.py#L76)

## validate_core_interchange

[EN](../../../../en/sdk/reference/python/score.md#validate_core_interchange) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_interchange) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_interchange)

**Cuándo usarla**　Examina el material externo original y sus destinos en la partitura.

**Qué se obtiene**　Coteja referencias, huellas y destinos para identificar recursos necesarios y destinos pendientes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las referencias de intercambio y digestiones declaradas sin URIs de fuente abierta.

~~~python
validate_core_interchange(source: bytes | bytearray, max_byte_length: int) -> CoreInterchangeInspection
~~~

**Llamada** `validate_core_interchange(source, max_byte_length)`

**Devuelve** `CoreInterchangeInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L23) · [Contrato de la operación](../../API_REFERENCE.md#interchange元資料の参照) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1036)

## validate_core_resource_structure

[EN](../../../../en/sdk/reference/python/score.md#validate_core_resource_structure) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_resource_structure) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_resource_structure)

**Cuándo usarla**　Muestra dónde fallan las declaraciones de recursos en una partitura suelta.

**Qué se obtiene**　Examina las entradas de recursos y localiza fallos estructurales mediante los diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Reporta los hallazgos estructurales para las líneas de recursos de Core 5.4.

~~~python
validate_core_resource_structure(source: bytes | bytearray, max_byte_length: int) -> CoreResourceStructureInspection
~~~

**Llamada** `validate_core_resource_structure(source, max_byte_length)`

**Devuelve** `CoreResourceStructureInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L276) · [Contrato de la operación](../../API_REFERENCE.md#core-54-資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L928)

## validate_core_song_references

[EN](../../../../en/sdk/reference/python/score.md#validate_core_song_references) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_song_references) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_song_references)

**Cuándo usarla**　Comprueba la pista melódica o documento de letra referenciados por una canción.

**Qué se obtiene**　Comprueba si se resuelven las referencias de Song examinadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las referencias de canción a melodía y canción a lírica.

~~~python
validate_core_song_references(source: bytes | bytearray, max_byte_length: int) -> CoreSongReferenceInspection
~~~

**Llamada** `validate_core_song_references(source, max_byte_length)`

**Devuelve** `CoreSongReferenceInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L63) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp.py#L23)

## validate_core_special_track_references

[EN](../../../../en/sdk/reference/python/score.md#validate_core_special_track_references) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_special_track_references) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_special_track_references)

**Cuándo usarla**　Revisa las referencias de una pista especializada antes de abrirla.

**Qué se obtiene**　Determina si se pueden resolver la voz, el documento u otros destinos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los objetivos locales de las líneas especiales en un núcleo de base.

~~~python
validate_core_special_track_references(source: bytes | bytearray, max_byte_length: int) -> CoreSpecialTrackReferenceInspection
~~~

**Llamada** `validate_core_special_track_references(source, max_byte_length)`

**Devuelve** `CoreSpecialTrackReferenceInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L97) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L3488)

## validate_core_take_groups

[EN](../../../../en/sdk/reference/python/score.md#validate_core_take_groups) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_take_groups) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_take_groups)

**Cuándo usarla**　Comprueba las tomas y el montaje guardado antes de cambiar de toma.

**Qué se obtiene**　Examina las referencias, intervalos y selecciones de tomas. Elige la función de la versión del documento y localiza los errores con sus diagnósticos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los ID de grupo, las referencias de propietario, los ID de Comp locales y las selecciones salvas en un puntuación OSTF 5.4.

~~~python
validate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**Llamada** `validate_core_take_groups(source, max_byte_length, max_checks)`

**Devuelve** `CoreTakeGroupInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1611) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validate_core_vocal_references

[EN](../../../../en/sdk/reference/python/score.md#validate_core_vocal_references) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_vocal_references) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_core_vocal_references)

**Cuándo usarla**　Comprueba letras, voces y notas antes de entregarlas a un programa de canto.

**Qué se obtiene**　Comprueba si las referencias vocales examinadas corresponden a sus destinos en la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar las referencias líricas y vocales centrales independientemente de los rasgos especiales.

~~~python
validate_core_vocal_references(source: bytes | bytearray, max_byte_length: int) -> CoreVocalReferenceInspection
~~~

**Llamada** `validate_core_vocal_references(source, max_byte_length)`

**Devuelve** `CoreVocalReferenceInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L79) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../examples/sdk/offline-singing/accent_host.py#L24)

## validate_native_ostfp_history

[EN](../../../../en/sdk/reference/python/score.md#validate_native_ostfp_history) · [JA](../../../../ja/sdk/reference/python/score.md#validate_native_ostfp_history) · [ZH](../../../../zh/sdk/reference/python/score.md#validate_native_ostfp_history)

**Cuándo usarla**　Examina el historial de cambios guardado en un paquete.

**Qué se obtiene**　Sigue cada entrada hasta su objeto guardado para detectar incoherencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar los campos de historia contra los miembros limitados y los caminos activos resueltos.

~~~python
validate_native_ostfp_history(manifest: object, members: Mapping[str, ByteSequence], active_paths: Sequence[str]) -> NativeHistoryValidation
~~~

**Llamada** `validate_native_ostfp_history(manifest, members, active_paths)`

**Devuelve** `NativeHistoryValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L42) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
