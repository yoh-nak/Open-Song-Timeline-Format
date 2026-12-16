<a id="python--retain-bytes-and-inspect-diagnostics"></a>
# Python · Conservar los bytes originales y consultar diagnósticos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/bytes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/bytes.md)



Conservar los bytes originales y consultar diagnósticos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [ByteSequence](#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [Diagnostic](#diagnostic) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [identify_bytes](#identify_bytes) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [SDK_VERSION](#sdk_version) | Comprueba qué versión del SDK está instalada. | Consulta la versión del SDK en ejecución. Las versiones de documentos OSTF admitidas se indican en su declaración de capacidades. |
| [SdkError](#sdkerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/python/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/python/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/python/bytes.md#artifactidentity)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Identificación de los bajetas originales completos. No es autoridad para obtenerlos.

~~~python
ArtifactIdentity
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sha256: str` | — |
| `byte_length: int` | — |
| `as_dict(self) -> dict[str, str \| int]` | Convertir la información de identificación del empleo en un diccionario fácil de combinar con otros materiales. Devolver un nuevo valor portátil con el parto del byteLongth. |

**Usado por** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L90) · [Contrato de la operación](../../API_REFERENCE.md#identity-value)

## ByteSequence

[EN](../../../../en/sdk/reference/python/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/python/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/python/bytes.md#bytesequence)

**Cuándo usarla**　Conserva los bytes originales aunque cambie el búfer de entrada.

**Qué se obtiene**　Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Bytes inmutables con límites de captura y copia explícitos.

Este barrio limitado acepta los bytes y los bytearray únicamente. El llamador no debe
Mutación del almacén de bytearray simultáneamente durante la captura. Memoria compartida,
Los exportadores arbitrarios de memoria, I/O y streaming están fuera de esta API.

~~~python
ByteSequence
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, source: bytes \| bytearray, max_byte_length: int) -> None` | — |
| `@classmethod capture(cls, source: bytes \| bytearray, max_byte_length: int) -> 'ByteSequence'` | Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior. |
| `byte_length: int (property)` | Examinar el número de activos y los bajos originales para determinar el alcance de la lectura. |
| `copy_bytes(self) -> bytes` | Consulte los contenidos conservados como líneas de bajos utilizadas para la serie o comparación. La propiedad se cumple con la Declaración. Retorno de los bajos inmutables. La identidad puede ser reutilizada porque los bytes no pueden mutarse. |
| `copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes` | Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. Retorno [offset, offset + longitud), rechazando los límites en lugar de clamping. |
| `identify(self) -> ArtifactIdentity` | Obtenga la longitud y el hash para que pueda conectarse más adelante con el mismo origen. |

**Usado por** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_core_subtitle](score.md#add_core_subtitle) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [attach_draft_package_evidence](archive.md#attach_draft_package_evidence)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L110) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[EN](../../../../en/sdk/reference/python/bytes.md#diagnostic) · [JA](../../../../ja/sdk/reference/python/bytes.md#diagnostic) · [ZH](../../../../zh/sdk/reference/python/bytes.md#diagnostic)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Código SDK local y explicación limitada, no un diagnóstico de protocolo de cable.

~~~python
Diagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `message: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L75)

## identify_bytes

[EN](../../../../en/sdk/reference/python/bytes.md#identify_bytes) · [JA](../../../../ja/sdk/reference/python/bytes.md#identify_bytes) · [ZH](../../../../zh/sdk/reference/python/bytes.md#identify_bytes)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Hash completos bytes sin decodificación, JSON parsing o normalización.

~~~python
identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity
~~~

**Llamada** `identify_bytes(source, max_byte_length)`

**Devuelve** `ArtifactIdentity`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L162) · [Contrato de la operación](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_native_note_split.py#L117)

## SDK_VERSION

[EN](../../../../en/sdk/reference/python/bytes.md#sdk_version) · [JA](../../../../ja/sdk/reference/python/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/python/bytes.md#sdk_version)

**Cuándo usarla**　Comprueba qué versión del SDK está instalada.

**Qué se obtiene**　Consulta la versión del SDK en ejecución. Las versiones de documentos OSTF admitidas se indican en su declaración de capacidades.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Versión semántica de SDK, también se ha informado en el perfil de implementación de este vinculo.

~~~python
SDK_VERSION = '1.1.20'
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L7) · [Contrato de la operación](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/python/bytes.md#sdkerror) · [JA](../../../../ja/sdk/reference/python/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/python/bytes.md#sdkerror)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

~~~python
SdkError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, code: str, message: str, *, pointer: str \| None=None) -> None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/__init__.py#L82) · [Contrato de la operación](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
