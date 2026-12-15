<a id="rust--preview-api"></a>
# API de Rust (preliminar)

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/rust/README.md)



[Todos los lenguajes del SDK](../../../../../../sdk/reference/README.es.md)

Publicar las declaraciones y los miembros publicados en la previsión. Se puede ver el alcance de respuesta de cada función en el manual del SDK nativo.

[Rust · manual de preview](../../rust/README.md)

[Mapa de OSTF](../../../../../OVERVIEW.es.md) · [Buscar por área](#by-area) · [A–Z](#公開名一覧--az)

<a id="coreとvalidationから呼び出す"></a>
## Importar desde Core y Validation

| Ruta de importación | operaciones |
| --- | --- |
| `ostf_sdk_development::core` | Conservar los bytes originales, leer Core y OSTFP y calcular tiempos |
| `ostf_sdk_development::validation` | Verificar las vinculaciones del manifiesto, los miembros ZIP y los recursos facilitados |

Las funciones y los tipos se pueden seguir importando desde la raíz del crate. El ejemplo usa Core para conservar los bytes originales de la partitura y la grabación, y Validation para cotejarlos mediante el ID de recurso. [Argumentos y diagnósticos de la comprobación de recursos](score.md#inspect_supplied_core_resource)

~~~rust
use ostf_sdk_development::{
    core::ByteSequence,
    validation::{inspect_supplied_core_resource, ByteError, SuppliedCoreResource},
};

fn check_take(score: &[u8], wav: &[u8], max_bytes: u64) -> Result<SuppliedCoreResource, ByteError> {
    let score = ByteSequence::capture(score, max_bytes)?;
    let recording = ByteSequence::capture(wav, max_bytes)?;
    inspect_supplied_core_resource(&score, "daybreak.preview", &recording)
}
~~~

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

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [inspect_score_overview](score.md#inspect_score_overview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |

<a id="分野別の全項目--all-entries-by-topic"></a>
### Todas las entradas por tema

| Tema | API |
|---|---|
| [Abrir proyectos y resolver recursos](archive.md) | 20 |
| [Consultar partituras, notas, tiempos e historial](score.md) | 22 |
| [Conservar los bytes originales y consultar diagnósticos](bytes.md) | 3 |


<a id="by-area"></a>
## Por área

Se puede encontrar en los documentos y contratos de interconexión tratados por API. Se publican varios temas relacionados con la transformación.

### Core

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#core)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [inspect_score_overview](score.md#inspect_score_overview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [SampleFrameFraction](score.md#sampleframefraction) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [ScoreClipOverview](score.md#scoreclipoverview) | Coloca un clip en la vista de arreglo y muestra sus notas. | Lee el ID del clip, su inicio, duración y notas. |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | Muestra modulaciones de la canción en la línea temporal. | Consulta la posición de cada cambio y la tonalidad que entra en vigor. |
| [ScoreKeyOverview](score.md#scorekeyoverview) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [ScoreKeyState](score.md#scorekeystate) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [ScoreMeterOverview](score.md#scoremeteroverview) | Dibuja guías de pulsos y compases donde cambia el compás. | Lee la posición de aplicación y el numerador y denominador del compás. |
| [ScoreNoteOverview](score.md#scorenoteoverview) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [ScoreNoteTarget](score.md#scorenotetarget) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [ScoreOverview](score.md#scoreoverview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [ScoreSectionOverview](score.md#scoresectionoverview) | Muestra secciones como la introducción o el estribillo en la línea temporal. | Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo. |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [ScoreTempoOverview](score.md#scoretempooverview) | Sitúa los cambios de tempo en la pista de tempo. | Lee el tick de inicio y los BPM vigentes desde ese punto. |
| [ScoreTrackOverview](score.md#scoretrackoverview) | Localiza los clips de una parte desde la lista de pistas. | Consulta juntos el ID, el nombre y los clips de la pista. |
| [ScoreVisitPart](score.md#scorevisitpart) | Examina una parte cuyas indicaciones cambian en la segunda pasada. | Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit. |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |

### OSTFP

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#project)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguir fallos de recursos obligatorios y ausencias de recursos opcionales | Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Localizar un fallo de verificación de recursos externos | Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | Comprobar recursos externos antes de reproducir el proyecto | Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest. |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |

<a id="distributed-session"></a>
### Sesión distribuida

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#session)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |

<a id="sdk-utilities"></a>
### Utilidades del SDK

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#sdk)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ByteError](bytes.md#byteerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [ByteSequence](bytes.md#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [sha256](bytes.md#sha256) | Calcula una huella en Rust para comparar los bytes originales de un recurso. | Obtén la huella SHA-256 de 32 bytes y compárala con una huella conocida. |

<a id="公開名一覧--az"></a>
## Nombres públicos de la A a la Z

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ByteError](bytes.md#byteerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [ByteSequence](bytes.md#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_score_overview](score.md#inspect_score_overview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguir fallos de recursos obligatorios y ausencias de recursos opcionales | Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Localizar un fallo de verificación de recursos externos | Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | Comprobar recursos externos antes de reproducir el proyecto | Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest. |
| [SampleFrameFraction](score.md#sampleframefraction) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [ScoreClipOverview](score.md#scoreclipoverview) | Coloca un clip en la vista de arreglo y muestra sus notas. | Lee el ID del clip, su inicio, duración y notas. |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | Muestra modulaciones de la canción en la línea temporal. | Consulta la posición de cada cambio y la tonalidad que entra en vigor. |
| [ScoreKeyOverview](score.md#scorekeyoverview) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [ScoreKeyState](score.md#scorekeystate) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [ScoreMeterOverview](score.md#scoremeteroverview) | Dibuja guías de pulsos y compases donde cambia el compás. | Lee la posición de aplicación y el numerador y denominador del compás. |
| [ScoreNoteOverview](score.md#scorenoteoverview) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [ScoreNoteTarget](score.md#scorenotetarget) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [ScoreOverview](score.md#scoreoverview) | Muestra la estructura de una canción y las notas de sus pistas en Rust. | Construye la vista con el título, PPQ, tempo, compás, secciones, pistas y clips. |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [ScoreSectionOverview](score.md#scoresectionoverview) | Muestra secciones como la introducción o el estribillo en la línea temporal. | Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo. |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [ScoreTempoOverview](score.md#scoretempooverview) | Sitúa los cambios de tempo en la pista de tempo. | Lee el tick de inicio y los BPM vigentes desde ese punto. |
| [ScoreTrackOverview](score.md#scoretrackoverview) | Localiza los clips de una parte desde la lista de pistas. | Consulta juntos el ID, el nombre y los clips de la pista. |
| [ScoreVisitPart](score.md#scorevisitpart) | Examina una parte cuyas indicaciones cambian en la segunda pasada. | Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit. |
| [sha256](bytes.md#sha256) | Calcula una huella en Rust para comparar los bytes originales de un recurso. | Obtén la huella SHA-256 de 32 bytes y compárala con una huella conocida. |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
