<a id="javascript--retain-bytes-and-inspect-diagnostics"></a>
# JavaScript · Conservar los bytes originales y consultar diagnósticos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/bytes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/bytes.md)



Conservar los bytes originales y consultar diagnósticos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ByteSequence](#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [identifyBytes](#identifybytes) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [SDK_VERSION](#sdk_version) | Comprueba qué versión del SDK está instalada. | Consulta la versión del SDK en ejecución. Las versiones de documentos OSTF admitidas se indican en su declaración de capacidades. |
| [SdkError](#sdkerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |

## ByteSequence

[EN](../../../../en/sdk/reference/javascript/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#bytesequence)

**Cuándo usarla**　Conserva los bytes originales aunque cambie el búfer de entrada.

**Qué se obtiene**　Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Una snapshot de byte propiedad, con un límite de recursos explícito por captura.
Acepta las vistas de Uint8Array local-realm sobre ArrayBuffer ordinario sólo.
No se devuelve ninguna referencia de fuente o buffer interno mutible.

~~~js
ByteSequence
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `ByteSequence.capture(source, maxByteLength)` | Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior. |
| `instance.byteLength` | — |
| `instance.copyBytes()` | Consulte los contenidos conservados como líneas de bajos utilizadas para la serie o comparación. La propiedad se cumple con la Declaración. Devolve un nuevo buffer propiedad de caller, nunca el buffer almacenado. |
| `instance.copyRange(offset, length, maxResultBytes)` | Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. Copias [offset, offset + longitud) sin clamping o truncation implícito. Se permite un rango de longitud cero al final. Este es el acceso a la memoria local, no el ResourceResolver o el Protocolo Efficient Exchange readBlobRange. |
| `instance.identify()` | Obtenga la longitud y el hash para que pueda conectarse más adelante con el mismo origen. |

**Usado por** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[Declaración](../../../../../../sdk/typescript/src/index.ts#L47) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## identifyBytes

[EN](../../../../en/sdk/reference/javascript/bytes.md#identifybytes) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#identifybytes) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#identifybytes)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Copia la entrada antes de esperar una digestión, por lo que la mutación del llamador más tarde se isola.

~~~js
await identifyBytes(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<ArtifactIdentity>>`

[Declaración](../../../../../../sdk/typescript/src/index.ts#L125) · [Contrato de la operación](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[EN](../../../../en/sdk/reference/javascript/bytes.md#sdk_version) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#sdk_version)

**Cuándo usarla**　Comprueba qué versión del SDK está instalada.

**Qué se obtiene**　Consulta la versión del SDK en ejecución. Las versiones de documentos OSTF admitidas se indican en su declaración de capacidades.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Versión semántica de SDK, también se ha informado en el perfil de implementación de este vinculo.

~~~js
SDK_VERSION: "1.1.13"
~~~

[Declaración](../../../../../../sdk/typescript/src/index.ts#L2) · [Contrato de la operación](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/javascript/bytes.md#sdkerror) · [JA](../../../../ja/sdk/reference/javascript/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/javascript/bytes.md#sdkerror)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

~~~js
SdkError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `instance.diagnostic` | — |
| `new SdkError(code, message, pointer)` | — |

[Declaración](../../../../../../sdk/typescript/src/errors.ts#L24) · [Contrato de la operación](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
