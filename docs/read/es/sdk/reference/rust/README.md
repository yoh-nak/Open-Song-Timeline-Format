<a id="rust--preview-api"></a>
# API de Rust (preliminar)

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/rust/README.md)



[Todos los lenguajes del SDK](../../../../../../sdk/reference/README.es.md)

Publicar las declaraciones y los miembros publicados en la previsión. Se puede ver el alcance de respuesta de cada función en el manual del SDK nativo.

[Rust · manual de preview](../../rust/README.md)

[Mapa de OSTF](../../../../../OVERVIEW.es.md) · [Buscar por área](#by-area)

<a id="原本の範囲をコピーする--copy-a-bounded-range"></a>
## Copiar una gama limitada

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

Versión de la SORS. `sdk/rust` Se debe indicar la dependencia de Cargo.`?` Devolver el error de límite y alcance a la llamada.[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## Buscar por tarea

| Tarea | Primera API que conviene usar |
|---|---|
| Mostrar la duración de un pasaje seleccionado. | [elapsed_score_seconds](score.md#elapsed_score_seconds) |
| Muestra la estructura de una canción y las notas de sus pistas en Rust. | [inspect_score_overview](score.md#inspect_score_overview) |
| Consulta el orden de los compases en una canción con repeticiones o saltos. | [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) |
| Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### Todas las entradas por tema

- [Abrir proyectos y resolver recursos](archive.md) (17)
- [Consultar partituras, notas, tiempos e historial](score.md) (22)
- [Conservar los bytes originales y consultar diagnósticos](bytes.md) (3)

<a id="by-area"></a>
## Por área

Se puede encontrar en los documentos y contratos de interconexión tratados por API. Se publican varios temas relacionados con la transformación.

### Core

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#core)

- [elapsed_sample_frames](score.md#elapsed_sample_frames)
- [elapsed_score_seconds](score.md#elapsed_score_seconds)
- [inspect_score_overview](score.md#inspect_score_overview)
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [SampleFrameFraction](score.md#sampleframefraction)
- [ScoreClipOverview](score.md#scoreclipoverview)
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview)
- [ScoreKeyOverview](score.md#scorekeyoverview)
- [ScoreKeyState](score.md#scorekeystate)
- [ScoreMeterOverview](score.md#scoremeteroverview)
- [ScoreNoteOverview](score.md#scorenoteoverview)
- [ScoreNoteTarget](score.md#scorenotetarget)
- [ScoreOverview](score.md#scoreoverview)
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute)
- [ScoreSectionOverview](score.md#scoresectionoverview)
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview)
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget)
- [ScoreTempoOverview](score.md#scoretempooverview)
- [ScoreTrackOverview](score.md#scoretrackoverview)
- [ScoreVisitPart](score.md#scorevisitpart)
- [SuppliedCoreResource](score.md#suppliedcoreresource)

### OSTFP

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#project)

- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json)
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip)
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip)
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings)
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

<a id="distributed-session"></a>
### Sesión distribuida

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#session)

- [OstfpPreparedRoute](archive.md#ostfppreparedroute)
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails)

<a id="sdk-utilities"></a>
### Utilidades del SDK

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#sdk)

- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)
- [sha256](bytes.md#sha256)


<a id="公開名一覧--az"></a>
## Nombres públicos de la A a la Z

- [ByteError](bytes.md#byteerror) — Trata los errores de lectura según su causa.
- [ByteSequence](bytes.md#bytesequence) — Conservar los bytes originales al analizar o editar un documento.
- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) — Localiza una partitura y sus recursos mediante el Manifest del ZIP.
- [elapsed_sample_frames](score.md#elapsed_sample_frames) — Convertir un intervalo de partitura a la longitud de un búfer.
- [elapsed_score_seconds](score.md#elapsed_score_seconds) — Mostrar la duración de un pasaje seleccionado.
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) — Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) — Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspect_score_overview](score.md#inspect_score_overview) — Muestra la estructura de una canción y las notas de sus pistas en Rust.
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) — Consulta el orden de los compases en una canción con repeticiones o saltos.
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) — Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — Localiza una partitura y sus recursos mediante el Manifest del ZIP.
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — Localiza un miembro de un ZIP y consulta su tamaño.
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.
- [OstfpPreparedRoute](archive.md#ostfppreparedroute) — Elige una ruta de ejecución al preparar una sesión.
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) — Elige una ruta de ejecución al preparar una sesión.
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment) — Asocia el cursor de reproducción con la partitura antes y después de un salto.
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit) — Identifica la pasada actual cuando se toca dos veces el mismo compás.
- [OstfpStoredMember](archive.md#ostfpstoredmember) — Localiza un miembro de un ZIP y consulta su tamaño.
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) — Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.
- [SampleFrameFraction](score.md#sampleframefraction) — Convertir un intervalo de partitura a la longitud de un búfer.
- [ScoreClipOverview](score.md#scoreclipoverview) — Coloca un clip en la vista de arreglo y muestra sus notas.
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) — Muestra modulaciones de la canción en la línea temporal.
- [ScoreKeyOverview](score.md#scorekeyoverview) — Averigua cómo está definida la tonalidad de una canción.
- [ScoreKeyState](score.md#scorekeystate) — Averigua cómo está definida la tonalidad de una canción.
- [ScoreMeterOverview](score.md#scoremeteroverview) — Dibuja guías de pulsos y compases donde cambia el compás.
- [ScoreNoteOverview](score.md#scorenoteoverview) — Dibuja notas con altura y golpes de percusión en carriles distintos.
- [ScoreNoteTarget](score.md#scorenotetarget) — Dibuja notas con altura y golpes de percusión en carriles distintos.
- [ScoreOverview](score.md#scoreoverview) — Muestra la estructura de una canción y las notas de sus pistas en Rust.
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) — Consulta el orden de los compases en una canción con repeticiones o saltos.
- [ScoreSectionOverview](score.md#scoresectionoverview) — Muestra secciones como la introducción o el estribillo en la línea temporal.
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) — Distingue las pistas de letra o voz de las pistas de notas ordinarias.
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) — Distingue las pistas de letra o voz de las pistas de notas ordinarias.
- [ScoreTempoOverview](score.md#scoretempooverview) — Sitúa los cambios de tempo en la pista de tempo.
- [ScoreTrackOverview](score.md#scoretrackoverview) — Localiza los clips de una parte desde la lista de pistas.
- [ScoreVisitPart](score.md#scorevisitpart) — Examina una parte cuyas indicaciones cambian en la segunda pasada.
- [sha256](bytes.md#sha256) — Calcula una huella en Rust para comparar los bytes originales de un recurso.
- [SuppliedCoreResource](score.md#suppliedcoreresource) — Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) — Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.
