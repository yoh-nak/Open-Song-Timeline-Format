<a id="rust--preview--read-scores-notes-timing-and-history"></a>
# Rust · preliminar · Consultar partituras, notas, tiempos e historial

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/score.md) [![Español](../../../../../images/nav/lang-es.svg)](score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/score.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/rust/score.md)



Consultar partituras, notas, tiempos e historial

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [elapsed_sample_frames](#elapsed_sample_frames) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [elapsed_score_seconds](#elapsed_score_seconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [inspect_score_overview](#inspect_score_overview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [SampleFrameFraction](#sampleframefraction) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [ScoreClipOverview](#scoreclipoverview) | Coloca un clip en la vista de arreglo y muestra sus notas. | Lee el ID del clip, su inicio, duración y notas. |
| [ScoreKeyChangeOverview](#scorekeychangeoverview) | Muestra modulaciones de la canción en la línea temporal. | Consulta la posición de cada cambio y la tonalidad que entra en vigor. |
| [ScoreKeyOverview](#scorekeyoverview) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [ScoreKeyState](#scorekeystate) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [ScoreMeterOverview](#scoremeteroverview) | Dibuja guías de pulsos y compases donde cambia el compás. | Lee la posición de aplicación y el numerador y denominador del compás. |
| [ScoreNoteOverview](#scorenoteoverview) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [ScoreNoteTarget](#scorenotetarget) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [ScoreOverview](#scoreoverview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [ScorePerformancePlanRoute](#scoreperformanceplanroute) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [ScoreSectionOverview](#scoresectionoverview) | Muestra secciones como la introducción o el estribillo en la línea temporal. | Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo. |
| [ScoreSpecialTrackOverview](#scorespecialtrackoverview) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [ScoreSpecialTrackTarget](#scorespecialtracktarget) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [ScoreTempoOverview](#scoretempooverview) | Sitúa los cambios de tempo en la pista de tempo. | Lee el tick de inicio y los BPM vigentes desde ese punto. |
| [ScoreTrackOverview](#scoretrackoverview) | Localiza los clips de una parte desde la lista de pistas. | Consulta juntos el ID, el nombre y los clips de la pista. |
| [ScoreVisitPart](#scorevisitpart) | Examina una parte cuyas indicaciones cambian en la segunda pasada. | Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit. |
| [SuppliedCoreResource](#suppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |

## elapsed_sample_frames

[EN](../../../../en/sdk/reference/rust/score.md#elapsed_sample_frames) · [JA](../../../../ja/sdk/reference/rust/score.md#elapsed_sample_frames) · [ZH](../../../../zh/sdk/reference/rust/score.md#elapsed_sample_frames)

**Cuándo usarla**　Convierte un intervalo de la partitura en duración de búfer de audio.

**Qué se obtiene**　Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Dos pulsos en tramas a 44,1 kHz](../../../../../images/workflows/es/selection-time.svg)

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

Mide un intervalo semiabierto de ticks de origen a la frecuencia indicada usando los BPM decimales originales. Devuelve una fracción reducida de tramas de audio y el anfitrión elige el redondeo.

~~~rust
pub fn elapsed_sample_frames( score: &ByteSequence, start_tick: u64, end_tick: u64, sample_rate_hz: u32, ) -> Result<SampleFrameFraction, ByteError>
~~~

**Devuelve** `Result<SampleFrameFraction, ByteError>`

[Declaración](../../../../../../sdk/rust/src/score_frames.rs#L68) · [Contrato de la operación](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [Ejemplo de uso](../../../../../../sdk/rust/examples/selection_time.rs#L26)

## elapsed_score_seconds

[EN](../../../../en/sdk/reference/rust/score.md#elapsed_score_seconds) · [JA](../../../../ja/sdk/reference/rust/score.md#elapsed_score_seconds) · [ZH](../../../../zh/sdk/reference/rust/score.md#elapsed_score_seconds)

**Cuándo usarla**　Mostrar la duración de un pasaje seleccionado.

**Qué se obtiene**　Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Cambiar el tiempo de dos ramas del mismo 480 tick con el número de segundos antes de cambiar.](../../../../../images/api/es/tempo.svg)

Un pulso dura 0,5 segundos a 120 BPM y 1 segundo a 60 BPM. Los dos pulsos de la selección duran 1,5 segundos en total.

Calcula los segundos de la selección [start_tick, end_tick) con el tempo vigente en cada tick del original. Este reloj excluye las repeticiones del plan de interpretación.

~~~rust
pub fn elapsed_score_seconds(score: &ScoreOverview, start_tick: u64, end_tick: u64) -> Result<f64, ByteError>
~~~

**Devuelve** `Result<f64, ByteError>`

[Declaración](../../../../../../sdk/rust/src/score.rs#L280) · [Contrato de la operación](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor) · [Ejemplo de uso](../../../../../../sdk/rust/examples/selection_time.rs#L30)

## inspect_score_overview

[EN](../../../../en/sdk/reference/rust/score.md#inspect_score_overview) · [JA](../../../../ja/sdk/reference/rust/score.md#inspect_score_overview) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_score_overview)

**Cuándo usarla**　Muestra la estructura de una canción y las notas de sus pistas en Rust.

**Qué se obtiene**　Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lea una proyección de puntuación limitada para mostrar. Se conservan los bits originales suministrados.

~~~rust
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError>
~~~

**Devuelve** `Result<ScoreOverview, ByteError>`

[Declaración](../../../../../../sdk/rust/src/score.rs#L274) · [Ejemplo de uso](../../../../../../sdk/rust/examples/selection_time.rs#L29)

## inspect_score_performance_plan_route

[EN](../../../../en/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [JA](../../../../ja/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_score_performance_plan_route)

**Cuándo usarla**　Consulta el orden de los compases en una canción con repeticiones o saltos.

**Qué se obtiene**　Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspectar un plan finito desde los bajos exactos de standalone 5.4 o candidato 6.0. Esto verifica la hora, el pedido y las referencias de seguimiento sin aplicar el reproducción.

~~~rust
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError>
~~~

**Devuelve** `Result<ScorePerformancePlanRoute, ByteError>`

[Declaración](../../../../../../sdk/rust/src/score.rs#L27) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_supplied_core_resource

[EN](../../../../en/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [JA](../../../../ja/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [ZH](../../../../zh/sdk/reference/rust/score.md#inspect_supplied_core_resource)

**Cuándo usarla**　Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core.

**Qué se obtiene**　Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Comprueba los bytes elegidos por el host con el ID de recurso de Core 5.4.0 o 6.0.0. Se conservan los bytes originales de ambas instantáneas y el URI se devuelve tal como está escrito. El llamador decide si obtiene el archivo y cómo hacerlo. La comprobación no decodifica el audio.

~~~rust
pub fn inspect_supplied_core_resource( score: &ByteSequence, resource_id: &str, supplied: &ByteSequence, ) -> Result<SuppliedCoreResource, ByteError>
~~~

**Devuelve** `Result<SuppliedCoreResource, ByteError>`

[Declaración](../../../../../../sdk/rust/src/score_resource.rs#L23) · [Contrato de la operación](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Ejemplo de uso](../../../../../../sdk/rust/examples/check_recording.rs#L34)

## SampleFrameFraction

[EN](../../../../en/sdk/reference/rust/score.md#sampleframefraction) · [JA](../../../../ja/sdk/reference/rust/score.md#sampleframefraction) · [ZH](../../../../zh/sdk/reference/rust/score.md#sampleframefraction)

**Cuándo usarla**　Convierte un intervalo de la partitura en duración de búfer de audio.

**Qué se obtiene**　Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Duración en tramas de audio antes de que el anfitrión elija un límite entero.

~~~rust
pub struct SampleFrameFraction
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `numerator: u64` | — |
| `denominator: u64` | — |

**Usado por** [elapsed_sample_frames](score.md#elapsed_sample_frames)

[Declaración](../../../../../../sdk/rust/src/score_frames.rs#L7)

## ScoreClipOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoreclipoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoreclipoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreclipoverview)

**Cuándo usarla**　Coloca un clip en la vista de arreglo y muestra sus notas.

**Qué se obtiene**　Lee el ID del clip, su inicio, duración y notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreClipOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: String` | — |
| `name: Option<String>` | — |
| `enabled: bool` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `note_count: usize` | — |
| `notes: Vec<ScoreNoteOverview>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L244)

## ScoreKeyChangeOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorekeychangeoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorekeychangeoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeychangeoverview)

**Cuándo usarla**　Muestra modulaciones de la canción en la línea temporal.

**Qué se obtiene**　Consulta la posición de cada cambio y la tonalidad que entra en vigor.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreKeyChangeOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: String` | — |
| `at_tick: u64` | — |
| `key: ScoreKeyOverview` | — |
| `label: Option<String>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L192)

## ScoreKeyOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorekeyoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorekeyoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeyoverview)

**Cuándo usarla**　Averigua cómo está definida la tonalidad de una canción.

**Qué se obtiene**　Distingue los estados declarados y usa la tónica y el modo cuando estén indicados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreKeyOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `state: ScoreKeyState` | — |
| `label: Option<String>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L186)

## ScoreKeyState

[EN](../../../../en/sdk/reference/rust/score.md#scorekeystate) · [JA](../../../../ja/sdk/reference/rust/score.md#scorekeystate) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorekeystate)

**Cuándo usarla**　Averigua cómo está definida la tonalidad de una canción.

**Qué se obtiene**　Distingue los estados declarados y usa la tónica y el modo cuando estén indicados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub enum ScoreKeyState
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `Tonal { step: char, alter: i8, mode: String }` | — |
| `Atonal` | — |
| `Unspecified` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L179)

## ScoreMeterOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoremeteroverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoremeteroverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoremeteroverview)

**Cuándo usarla**　Dibuja guías de pulsos y compases donde cambia el compás.

**Qué se obtiene**　Lee la posición de aplicación y el numerador y denominador del compás.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreMeterOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `at_tick: u64` | — |
| `numerator: u8` | — |
| `denominator: u8` | — |
| `beat_groups: Option<Vec<u8>>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L220)

## ScoreNoteOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorenoteoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorenoteoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorenoteoverview)

**Cuándo usarla**　Dibuja notas con altura y golpes de percusión en carriles distintos.

**Qué se obtiene**　Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreNoteOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: String` | — |
| `relative_start_tick: i64` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `target: ScoreNoteTarget` | — |
| `velocity: Option<u8>` | — |
| `enabled: bool` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L261)

## ScoreNoteTarget

[EN](../../../../en/sdk/reference/rust/score.md#scorenotetarget) · [JA](../../../../ja/sdk/reference/rust/score.md#scorenotetarget) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorenotetarget)

**Cuándo usarla**　Dibuja notas con altura y golpes de percusión en carriles distintos.

**Qué se obtiene**　Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub enum ScoreNoteTarget
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `Pitch(u8)` | — |
| `SoundSlot(String)` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L255)

## ScoreOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoreoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoreoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreoverview)

**Cuándo usarla**　Muestra la estructura de una canción y las notas de sus pistas en Rust.

**Qué se obtiene**　Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `version: String` | — |
| `title: String` | — |
| `primary_melody_track_id: Option<String>` | — |
| `melody_track_ids: Option<Vec<String>>` | — |
| `primary_lyric_document_id: Option<String>` | — |
| `special_tracks: Vec<ScoreSpecialTrackOverview>` | — |
| `ppq: u32` | — |
| `tempos: Vec<ScoreTempoOverview>` | — |
| `meters: Vec<ScoreMeterOverview>` | — |
| `sections: Vec<ScoreSectionOverview>` | — |
| `initial_key: Option<ScoreKeyOverview>` | — |
| `key_changes: Vec<ScoreKeyChangeOverview>` | — |
| `duration_ticks: Option<u64>` | — |
| `bar_origin_tick: Option<u64>` | — |
| `tracks: Vec<ScoreTrackOverview>` | — |

**Usado por** [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_score_overview](score.md#inspect_score_overview)

[Declaración](../../../../../../sdk/rust/src/score.rs#L160) · [Contrato de la operación](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor)

## ScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/rust/score.md#scoreperformanceplanroute) · [JA](../../../../ja/sdk/reference/rust/score.md#scoreperformanceplanroute) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoreperformanceplanroute)

**Cuándo usarla**　Consulta el orden de los compases en una canción con repeticiones o saltos.

**Qué se obtiene**　Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

El itinerario horario de un plan de puntuación final ordenado, sin una anchura de sesión.

~~~rust
pub struct ScorePerformancePlanRoute
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `plan_id: String` | — |
| `default_realization: String` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |
| `visit_parts: Vec<Vec<ScoreVisitPart>>` | — |

**Usado por** [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[Declaración](../../../../../../sdk/rust/src/score.rs#L8)

## ScoreSectionOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoresectionoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoresectionoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoresectionoverview)

**Cuándo usarla**　Muestra secciones como la introducción o el estribillo en la línea temporal.

**Qué se obtiene**　Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreSectionOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `role: Option<String>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L228)

## ScoreSpecialTrackOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorespecialtrackoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorespecialtrackoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorespecialtrackoverview)

**Cuándo usarla**　Distingue las pistas de letra o voz de las pistas de notas ordinarias.

**Qué se obtiene**　Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreSpecialTrackOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `target: ScoreSpecialTrackTarget` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L200)

## ScoreSpecialTrackTarget

[EN](../../../../en/sdk/reference/rust/score.md#scorespecialtracktarget) · [JA](../../../../ja/sdk/reference/rust/score.md#scorespecialtracktarget) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorespecialtracktarget)

**Cuándo usarla**　Distingue las pistas de letra o voz de las pistas de notas ordinarias.

**Qué se obtiene**　Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub enum ScoreSpecialTrackTarget
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `Lyrics { document_id: String, voice_ids: Option<Vec<String>> }` | — |
| `Vocal { voice_id: String, track_id: String, document_id: String }` | — |
| `Chorus { member_track_ids: Vec<String> }` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L207)

## ScoreTempoOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoretempooverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoretempooverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoretempooverview)

**Cuándo usarla**　Sitúa los cambios de tempo en la pista de tempo.

**Qué se obtiene**　Lee el tick de inicio y los BPM vigentes desde ese punto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreTempoOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `at_tick: u64` | — |
| `bpm: f64` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L214)

## ScoreTrackOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoretrackoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoretrackoverview) · [ZH](../../../../zh/sdk/reference/rust/score.md#scoretrackoverview)

**Cuándo usarla**　Localiza los clips de una parte desde la lista de pistas.

**Qué se obtiene**　Consulta juntos el ID, el nombre y los clips de la pista.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~rust
pub struct ScoreTrackOverview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `clips: Vec<ScoreClipOverview>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L237)

## ScoreVisitPart

[EN](../../../../en/sdk/reference/rust/score.md#scorevisitpart) · [JA](../../../../ja/sdk/reference/rust/score.md#scorevisitpart) · [ZH](../../../../zh/sdk/reference/rust/score.md#scorevisitpart)

**Cuándo usarla**　Examina una parte cuyas indicaciones cambian en la segunda pasada.

**Qué se obtiene**　Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Una realización autorizada de la pista y un papel opcional para una visita final.

~~~rust
pub struct ScoreVisitPart
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: String` | — |
| `realization: String` | — |
| `role: Option<String>` | — |
| `replaces_direction_ids: Option<Vec<String>>` | — |

[Declaración](../../../../../../sdk/rust/src/score.rs#L18)

## SuppliedCoreResource

[EN](../../../../en/sdk/reference/rust/score.md#suppliedcoreresource) · [JA](../../../../ja/sdk/reference/rust/score.md#suppliedcoreresource) · [ZH](../../../../zh/sdk/reference/rust/score.md#suppliedcoreresource)

**Cuándo usarla**　Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core.

**Qué se obtiene**　Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Identidad de una grabación u otro archivo elegido expresamente para una canción independiente.

~~~rust
pub struct SuppliedCoreResource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `resource_id: String` | — |
| `kind: String` | — |
| `uri: String` | — |
| `declared_sha256: Option<[u8; 32]>` | — |
| `score_sha256: [u8; 32]` | — |
| `score_byte_length: u64` | — |
| `resource_sha256: [u8; 32]` | — |
| `resource_byte_length: u64` | — |

**Usado por** [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[Declaración](../../../../../../sdk/rust/src/score_resource.rs#L8)
