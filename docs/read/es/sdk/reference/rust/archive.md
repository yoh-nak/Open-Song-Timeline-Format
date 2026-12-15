<a id="rust--preview--open-packages-and-resolve-resources"></a>
# Rust · preliminar · Abrir proyectos y resolver recursos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/archive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/rust/archive.md)



Abrir proyectos y resolver recursos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [decode_ostfp_manifest_json](#decode_ostfp_manifest_json) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [inspect_ostfp_manifest_bindings](#inspect_ostfp_manifest_bindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspect_ostfp_stored_zip](#inspect_ostfp_stored_zip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_ostfp_zip](#inspect_ostfp_zip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspect_ostfp_zip32](#inspect_ostfp_zip32) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | Distinguir fallos de recursos obligatorios y ausencias de recursos opcionales | Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes. |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | Localizar un fallo de verificación de recursos externos | Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa. |
| [OstfpManifestProjection](#ostfpmanifestprojection) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpPreparedRoute](#ostfppreparedroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpPreparedRouteDetails](#ostfppreparedroutedetails) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpPreparedSegment](#ostfppreparedsegment) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfpPreparedVisit](#ostfppreparedvisit) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [OstfpStoredMember](#ostfpstoredmember) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpVerifiedBindings](#ostfpverifiedbindings) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [preflight_ostfp_external_assets](#preflight_ostfp_external_assets) | Comprobar recursos externos antes de reproducir el proyecto | Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest. |
| [verify_ostfp_manifest_members](#verify_ostfp_manifest_members) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |

## decode_ostfp_manifest_json

[EN](../../../../en/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [JA](../../../../ja/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [ZH](../../../../zh/sdk/reference/rust/archive.md#decode_ostfp_manifest_json)

**Cuándo usarla**　Localiza una partitura y sus recursos mediante el Manifest del ZIP.

**Qué se obtiene**　Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Decodificar la proyección de miembro local, rechazando las claves JSON duplicadas en todas las profundidades.

~~~rust
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError>
~~~

**Devuelve** `Result<OstfpManifestProjection, ByteError>`

[Declaración](../../../../../../sdk/rust/src/manifest_json.rs#L304)

## inspect_ostfp_manifest_bindings

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings)

**Cuándo usarla**　Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.

**Qué se obtiene**　Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los miembros Manifest y indexar los enlaces locales explícitos utilizando el decodificador y la digestión. Esta API verifica las referencias Manifest. El llamador es responsable de verificar las declaraciones de recursos en los documentos de fuente antes de utilizar sus vinculaciones.

~~~rust
pub fn inspect_ostfp_manifest_bindings( archive: &OstfpStoredZipInspection, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<OstfpVerifiedBindings<'_>, ByteError>
~~~

**Devuelve** `Result<OstfpVerifiedBindings<'_>, ByteError>`

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L385)

## inspect_ostfp_prefix

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_prefix)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reconocer un encabezado de mimotipo almacenado y el siguiente encabezado Manifiesto. Sólo se realiza la identificación de los header locales. La validación del miembro de archivo es separada.

~~~rust
pub fn inspect_ostfp_prefix( source: &[u8], max_byte_length: u64, ) -> Result<OstfpPrefixInspection, ByteError>
~~~

**Devuelve** `Result<OstfpPrefixInspection, ByteError>`

[Declaración](../../../../../../sdk/rust/src/ostfp.rs#L53) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_stored_zip

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona un disco único ZIP32 OSTFP con miembros de archivo ASCII almacenados y ordinarios.

~~~rust
pub fn inspect_ostfp_stored_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**Devuelve** `Result<OstfpStoredZipInspection, ByteError>`

[Declaración](../../../../../../sdk/rust/src/stored_zip.rs#L195) · [Ejemplo de uso](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L46)

## inspect_ostfp_zip

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_zip)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el disco único ZIP32 o ZIP64, utilizando el mismo contrato de llamamiento de deflación crudo que ZIP32.

~~~rust
pub fn inspect_ostfp_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**Devuelve** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[Declaración](../../../../../../sdk/rust/src/stored_zip.rs#L219)

## inspect_ostfp_zip32

[EN](../../../../en/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_zip32)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar los miembros almacenados y deflatar en disco único ZIP32. El inflator recibe bajos de deflación crudo y una capa de salida de tamaño fijo. Se vuelve verdadero sólo si el flujo terminó después de consumir todas las entradas y escribir toda la salida.

~~~rust
pub fn inspect_ostfp_zip32( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**Devuelve** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[Declaración](../../../../../../sdk/rust/src/stored_zip.rs#L208)

## OstfpExternalAssetAssessment

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpexternalassetassessment)

**Cuándo usarla**　Distingue fallos de recursos obligatorios y ausencias de recursos opcionales.

**Qué se obtiene**　Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Resultados acotados de la comprobación de recursos vinculados a los bytes exactos del OSTFP original.

~~~rust
pub struct OstfpExternalAssetAssessment
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `archive_sha256: [u8; 32]` | — |
| `archive_byte_length: u64` | — |
| `findings: Vec<OstfpExternalAssetFinding>` | — |
| `unresolved_optional_asset_ids: Vec<String>` | — |

**Usado por** [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L258) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpexternalassetfinding)

**Cuándo usarla**　Localiza un fallo de verificación de recursos externos.

**Qué se obtiene**　Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Fallo de verificación de un recurso externo con código estable y ubicación en el Manifest.

~~~rust
pub struct OstfpExternalAssetFinding
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `error: ByteError` | — |
| `target_id: String` | — |
| `pointer: String` | — |
| `cause: &'static str` | — |

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L249)

## OstfpManifestProjection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpmanifestprojection)

**Cuándo usarla**　Localiza una partitura y sus recursos mediante el Manifest del ZIP.

**Qué se obtiene**　Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

La parte de un manifiesto estrictamente host-decodado utilizado para verificar las identidades de los miembros.

~~~rust
pub struct OstfpManifestProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `package_format: String` | — |
| `package_version: String` | — |
| `score_format: String` | — |
| `score_version: String` | — |
| `score: OstfpMemberDeclaration` | — |
| `documents: Vec<OstfpMemberDeclaration>` | — |
| `assets: Vec<OstfpMemberDeclaration>` | — |
| `history: Vec<OstfpMemberDeclaration>` | — |

**Usado por** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L16)

## OstfpMemberDeclaration

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpmemberdeclaration)

**Cuándo usarla**　Localiza un miembro de un ZIP y consulta su tamaño.

**Qué se obtiene**　Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

La identidad de un miembro local declarada por un Manifiesto OSTFP.

~~~rust
pub struct OstfpMemberDeclaration
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `path: String` | — |
| `sha256: [u8; 32]` | — |
| `byte_length: Option<u64>` | — |

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L8)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpprefixinspection)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Bytes OSTFP originales después de comprobar los dos primeros header locales.

~~~rust
pub struct OstfpPrefixInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |

**Usado por** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[Declaración](../../../../../../sdk/rust/src/ostfp.rs#L8)

## OstfpPreparedRoute

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedroute) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedroute) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedroute)

**Cuándo usarla**　Elige una ruta de ejecución al preparar una sesión.

**Qué se obtiene**　Consulta las rutas declaradas para decidir la posición inicial y el recorrido.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Ruta final verificada y el índice de la anchura de snapshot Visit.

~~~rust
pub struct OstfpPreparedRoute
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `anchor_index: usize` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L48)

## OstfpPreparedRouteDetails

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedroutedetails)

**Cuándo usarla**　Elige una ruta de ejecución al preparar una sesión.

**Qué se obtiene**　Consulta las rutas declaradas para decidir la posición inicial y el recorrido.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Ruta verificada con una lista de segmentos por Visit, en orden de reproducción.

~~~rust
pub struct OstfpPreparedRouteDetails
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `route: OstfpPreparedRoute` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L63)

## OstfpPreparedSegment

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedsegment) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedsegment) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedsegment)

**Cuándo usarla**　Asocia el cursor de reproducción con la partitura antes y después de un salto.

**Qué se obtiene**　Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Un intervalo de fuente proyectado en el reloj de rendimiento final.

~~~rust
pub struct OstfpPreparedSegment
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_start_tick: u64` | — |
| `performance_start_tick: u64` | — |
| `duration_ticks: u64` | — |

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L55)

## OstfpPreparedVisit

[EN](../../../../en/sdk/reference/rust/archive.md#ostfppreparedvisit) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedvisit) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedvisit)

**Cuándo usarla**　Identifica la pasada actual cuando se toca dos veces el mismo compás.

**Qué se obtiene**　Usa el ID de Visit para distinguir la aparición en el orden de ejecución.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Una visita preparada en orden de actuación. Las posiciones y la duración se encuentran en los puntuaciones.

~~~rust
pub struct OstfpPreparedVisit
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `visit_id: String` | — |
| `source_tick: u64` | — |
| `performance_tick: u64` | — |
| `duration_ticks: u64` | — |

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L39)

## OstfpStoredMember

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpstoredmember) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpstoredmember) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpstoredmember)

**Cuándo usarla**　Localiza un miembro de un ZIP y consulta su tamaño.

**Qué se obtiene**　Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~rust
pub struct OstfpStoredMember
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pub fn path(&self) -> &str` | Verificar los pases dentro del paquete almacenado por los miembros. |
| `pub fn byte_length(&self) -> u64` | Examinar el número de activos y los bajos originales para determinar el alcance de la lectura. |

[Declaración](../../../../../../sdk/rust/src/stored_zip.rs#L11)

## OstfpStoredZipInspection

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpstoredzipinspection)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~rust
pub struct OstfpStoredZipInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pub fn original(&self) -> &ByteSequence` | Reutilizar el ZIP utilizado para la prueba. |
| `pub fn members(&self) -> &[OstfpStoredMember]` | Lista los miembros dentro de ZIP y seleccione el archivo que se extrae. |
| `pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError>` | Lea los archivos dentro del paquete en el paso especificado. |

**Usado por** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) · [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) · [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[Declaración](../../../../../../sdk/rust/src/stored_zip.rs#L28)

## OstfpVerifiedBindings

[EN](../../../../en/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [JA](../../../../ja/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpverifiedbindings)

**Cuándo usarla**　Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.

**Qué se obtiene**　Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Los enlaces de Manifest locales están apoyados por miembros de archivos verificados por byte.

~~~rust
pub struct OstfpVerifiedBindings<'a>
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pub fn score(&self) -> &'a [u8]` | Ver los resultados del proyecto que se ha probado. |
| `pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError>` | Mostrar el resumen de las líneas de tiempo y track en la puntuación del paquete. Lea la revisión de los miembros de puntuación verificados del llamador. |
| `pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError>` | Siga un plan de juego limitado y vea cuáles son las zonas de la puntuación que se jugarán en qué orden. Lea un plan finito directamente desde el miembro del paquete de puntuación verificado. |
| `pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]>` | Retirar los activos incorporados en el paquete. |
| `pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]>` | Identificar y utilizar los activos que se refieren a los documentos. Resolver un manifiesto exacto vinculante de una identidad de fuente de documento. |
| `pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Result<Option<&'a [u8]>, ByteError>` | Examinar la información de referencia de los activos declarados. También verifique la declaración de los recursos y, para 5.4 Reproducibilidad, su gráfico de dependencia. |
| `pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str) -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>` | Buscar los materiales que se utilizan para verificar la reproductividad en el proyecto. Ver la raíz y sus dependencias transitivas 5.4 Reproductividad. La raíz viene primero, seguido por dependencias en orden de declaración profunda-primera. Una dependencia compartida aparece una vez. Una raíz de ausencia de retorno vinculante `None`. Una vinculación de dependencia ausente o equivocada fracasará toda la búsqueda. |
| `pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError>` | Se trata de un activo que se presenta en el proyecto. Verifique cada vinculación explícita contra su documento de posesión. Los perfiles de fuente no apoyados producen un error. Las declaraciones sin límite y las semánticas de todo el documento están fuera de este control. |
| `pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError>` | Asegúrese de que el resultado y el resultado del paquete que se refiere a los documentos anexos coinciden. Véase los pinos de puntuación y cualquier pino de sesión de producción en el documento de sesión de producción, expresión y DSP del candidato. Para la sesión distribuida preparada, verifique la identidad de puntuación y la referencia de plan/visit. |
| `pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError>` | Verificar las condiciones de inicio y los caminos de juego almacenados en la sesión preparada. Verifique los pines de compañero del candidato y devolva la ruta preparada, si está presente. |
| `pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError>` | Verificar las condiciones de inicio y los caminos de juego almacenados en la sesión preparada. Verifique los pines de compañero del candidato y proyecte todos los intervalos de fuente en orden de reproducción. |
| `pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError>` | Verificar la base y la respuesta de los documentos objeto en el paquete. Véase los dos papeles de la prueba del paquete del candidato contra la proyección activa del Manifiesto. El orden del objeto JSON se ignora y los valores decimales se comparan sin rotación binaria. |

**Usado por** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L69)

## preflight_ostfp_external_assets

[EN](../../../../en/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [JA](../../../../ja/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [ZH](../../../../zh/sdk/reference/rust/archive.md#preflight_ostfp_external_assets)

**Cuándo usarla**　Comprueba recursos externos antes de reproducir el proyecto.

**Qué se obtiene**　Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Comprueba los miembros locales del Manifest y coteja por ID los bytes autorizados por el host. Los hallazgos de recursos declarados siguen el orden del Manifest. Los demás siguen el orden de entrada. Los recursos opcionales ausentes se informan por separado. Los archivos inválidos, declaraciones mal formadas, ID duplicados y límites excedidos devuelven `ByteError`. La comprobación evita acceder a las URI y resolver los vínculos entre documentos.

~~~rust
pub fn preflight_ostfp_external_assets( archive: &OstfpStoredZipInspection, supplied: &[(&str, &[u8])], max_manifest_bytes: u64, max_member_bytes: u64, max_supplied_bytes: u64, ) -> Result<OstfpExternalAssetAssessment, ByteError>
~~~

**Devuelve** `Result<OstfpExternalAssetAssessment, ByteError>`

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L271) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L56)

## verify_ostfp_manifest_members

[EN](../../../../en/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [JA](../../../../ja/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [ZH](../../../../zh/sdk/reference/rust/archive.md#verify_ostfp_manifest_members)

**Cuándo usarla**　Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.

**Qué se obtiene**　Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Véase el par de versiones apoyadas, la cubierta de miembro local, las longitudes y SHA-256. El llamado JSON debe rechazar las entradas malformadas y duplicar las claves JSON. Las longitudes son necesarias para las declaraciones de activos y historias. Devolver los bajos de puntuación exactos sólo después de que todos los miembros declarados sean verificados.

~~~rust
pub fn verify_ostfp_manifest_members( archive: &OstfpStoredZipInspection, decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>
~~~

**Devuelve** `Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>`

[Declaración](../../../../../../sdk/rust/src/manifest.rs#L234)
