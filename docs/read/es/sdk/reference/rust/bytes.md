<a id="rust--preview--retain-bytes-and-inspect-diagnostics"></a>
# Rust · preliminar · Conservar los bytes originales y consultar diagnósticos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/bytes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/rust/bytes.md)



Conservar los bytes originales y consultar diagnósticos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ByteError](#byteerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [ByteSequence](#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [sha256](#sha256) | Calcula una huella en Rust para comparar los bytes originales de un recurso. | Obtén la huella SHA-256 de 32 bytes y compárala con una huella conocida. |

## ByteError

[EN](../../../../en/sdk/reference/rust/bytes.md#byteerror) · [JA](../../../../ja/sdk/reference/rust/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#byteerror)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Categorías de diagnóstico estables compartidas con los otros SDK.

~~~rust
pub enum ByteError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `InvalidArgument` | — |
| `ResourceLimit` | — |
| `OutOfBounds` | — |
| `InvalidPackageHeader` | — |
| `UnsupportedFormat` | — |
| `InvalidManifest` | — |
| `InvalidStructure` | — |
| `UnresolvedResource` | — |
| `StaleArtifact` | — |
| `CryptoUnavailable` | — |
| `pub fn code(self) -> &'static str` | Obtenga la razón por la que se ha fallado el procesamiento con un código de error que puede ser identificado por la aplicación. |

**Usado por** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [elapsed_sample_frames](score.md#elapsed_sample_frames) · [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[Declaración](../../../../../../sdk/rust/src/lib.rs#L60) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[EN](../../../../en/sdk/reference/rust/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/rust/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#bytesequence)

**Cuándo usarla**　Conserva los bytes originales aunque cambie el búfer de entrada.

**Qué se obtiene**　Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Una snapshot propiedad de bytes capturados antes de parse o editar.

~~~rust
pub struct ByteSequence(Vec<u8>)
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pub fn capture(source: &[u8], max_byte_length: u64) -> Result<Self, ByteError>` | Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior. Capturar una copia independiente después de comprobar el límite de byte explícito. |
| `pub fn byte_length(&self) -> u64` | Examinar el número de activos y los bajos originales para determinar el alcance de la lectura. |
| `pub fn as_bytes(&self) -> &[u8]` | Consulte los contenidos conservados como líneas de bajos utilizadas para la serie o comparación. La propiedad se cumple con la Declaración. Lea los bajos originales exactos sin dar acceso mutable. |
| `pub fn copy_range( &self, offset: u64, length: u64, max_result_bytes: u64, ) -> Result<Vec<u8>, ByteError>` | Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. Copiar un intervalo medio abierto sin clamping o truncation. |

**Usado por** [elapsed_sample_frames](score.md#elapsed_sample_frames) · [inspect_score_overview](score.md#inspect_score_overview) · [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) · [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[Declaración](../../../../../../sdk/rust/src/lib.rs#L100) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## sha256

[EN](../../../../en/sdk/reference/rust/bytes.md#sha256) · [JA](../../../../ja/sdk/reference/rust/bytes.md#sha256) · [ZH](../../../../zh/sdk/reference/rust/bytes.md#sha256)

**Cuándo usarla**　Calcula una huella en Rust para comparar los bytes originales de un recurso.

**Qué se obtiene**　Obtén la huella SHA-256 de 32 bytes y compárala con una huella conocida.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Computa SHA-256 sobre los bajos de entrada exactos para la identidad de artefacto de OSTF.

~~~rust
pub fn sha256(bytes: &[u8]) -> Result<[u8; 32], ByteError>
~~~

**Devuelve** `Result<[u8; 32], ByteError>`

[Declaración](../../../../../../sdk/rust/src/sha256.rs#L47) · [Contrato de la operación](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)
