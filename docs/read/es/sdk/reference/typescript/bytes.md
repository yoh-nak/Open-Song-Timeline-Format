<a id="typescript--retain-bytes-and-inspect-diagnostics"></a>
# TypeScript · Conservar los bytes originales y consultar diagnósticos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/bytes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/bytes.md)



Conservar los bytes originales y consultar diagnósticos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [ByteSequence](#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [Diagnostic](#diagnostic) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [DiagnosticCode](#diagnosticcode) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [identifyBytes](#identifybytes) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [SDK_VERSION](#sdk_version) | Comprueba qué versión del SDK está instalada. | Consulta la versión del SDK en ejecución. Las versiones de documentos OSTF admitidas se indican en su declaración de capacidades. |
| [SdkError](#sdkerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/typescript/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#artifactidentity)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

La identidad describe los bytes originales completos; no proporciona acceso.

~~~typescript
ArtifactIdentity
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sha256: string` | — |
| `byteLength: number` | — |

**Usado por** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)

[Declaración](../../../../../../sdk/typescript/src/index.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#identity-value)

## ByteSequence

[EN](../../../../en/sdk/reference/typescript/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#bytesequence)

**Cuándo usarla**　Conserva los bytes originales aunque cambie el búfer de entrada.

**Qué se obtiene**　Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Una snapshot de byte propiedad, con un límite de recursos explícito por captura.
Acepta las vistas de Uint8Array local-realm sobre ArrayBuffer ordinario sólo.
No se devuelve ninguna referencia de fuente o buffer interno mutible.

~~~typescript
ByteSequence
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `static capture(source: Uint8Array, maxByteLength: number): ByteSequence` | Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior. |
| `get byteLength: number` | — |
| `copyBytes(): Uint8Array<ArrayBuffer>` | Consulte los contenidos conservados como líneas de bajos utilizadas para la serie o comparación. La propiedad se cumple con la Declaración. Devolve un nuevo buffer propiedad de caller, nunca el buffer almacenado. |
| `copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer>` | Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. Copias [offset, offset + longitud) sin clamping o truncation implícito. Se permite un rango de longitud cero al final. Este es el acceso a la memoria local, no el ResourceResolver o el Protocolo Efficient Exchange readBlobRange. |
| `identify(): Promise<Readonly<ArtifactIdentity>>` | Obtenga la longitud y el hash para que pueda conectarse más adelante con el mismo origen. |

**Usado por** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addCoreSubtitle](score.md#addcoresubtitle) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) · [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)

[Declaración](../../../../../../sdk/typescript/src/index.ts#L47) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diagnostic

[EN](../../../../en/sdk/reference/typescript/bytes.md#diagnostic) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#diagnostic) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#diagnostic)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Código SDK local y explicación limitada, no un diagnóstico de protocolo de cable.

~~~typescript
Diagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: DiagnosticCode` | — |
| `message: string` | — |

**Usado por** [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) · [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) · [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) · [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) · [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)

[Declaración](../../../../../../sdk/typescript/src/errors.ts#L19)

## DiagnosticCode

[EN](../../../../en/sdk/reference/typescript/bytes.md#diagnosticcode) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#diagnosticcode) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#diagnosticcode)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Diagnósticos de desarrollo local; estos no son códigos de cable de protocolo de intercambio.

~~~typescript
type DiagnosticCode = | "SDK.INVALID_ARGUMENT" | "SDK.RESOURCE_LIMIT" | "SDK.OUT_OF_BOUNDS" | "SDK.UNSUPPORTED_BUFFER" | "SDK.CRYPTO_UNAVAILABLE" | "SDK.INVALID_JSON" | "SDK.DUPLICATE_KEY" | "SDK.NUMBER_RANGE" | "SDK.INVALID_STRUCTURE" | "SDK.UNSUPPORTED_FORMAT" | "SDK.INVALID_PACKAGE_HEADER" | "SDK.INVALID_MANIFEST" | "SDK.UNRESOLVED_RESOURCE" | "SDK.STALE_ARTIFACT" | "SDK.IDEMPOTENCY_CONFLICT"
~~~

[Declaración](../../../../../../sdk/typescript/src/errors.ts#L2)

## identifyBytes

[EN](../../../../en/sdk/reference/typescript/bytes.md#identifybytes) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#identifybytes) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#identifybytes)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Copia la entrada antes de esperar una digestión, por lo que la mutación del llamador más tarde se isola.

~~~typescript
identifyBytes(source: Uint8Array, maxByteLength: number): Promise<Readonly<ArtifactIdentity>>
~~~

**Llamada** `await identifyBytes(source, maxByteLength)`

**Devuelve** `Promise<Readonly<ArtifactIdentity>>`

[Declaración](../../../../../../sdk/typescript/src/index.ts#L125) · [Contrato de la operación](../../API_REFERENCE.md#check-a-wav-delivered-with-a-core-file) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L178)

## SDK_VERSION

[EN](../../../../en/sdk/reference/typescript/bytes.md#sdk_version) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#sdk_version) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#sdk_version)

**Cuándo usarla**　Comprueba qué versión del SDK está instalada.

**Qué se obtiene**　Consulta la versión del SDK en ejecución. Las versiones de documentos OSTF admitidas se indican en su declaración de capacidades.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Versión semántica de SDK, también se ha informado en el perfil de implementación de este vinculo.

~~~typescript
SDK_VERSION: "1.1.23"
~~~

[Declaración](../../../../../../sdk/typescript/src/index.ts#L2) · [Contrato de la operación](../../API_REFERENCE.md#byte-and-identity-apis)

## SdkError

[EN](../../../../en/sdk/reference/typescript/bytes.md#sdkerror) · [JA](../../../../ja/sdk/reference/typescript/bytes.md#sdkerror) · [ZH](../../../../zh/sdk/reference/typescript/bytes.md#sdkerror)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

~~~typescript
SdkError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `diagnostic: Readonly<Diagnostic>` | — |
| `constructor(code: DiagnosticCode, message: string, readonly pointer?: string): SdkError` | — |

[Declaración](../../../../../../sdk/typescript/src/errors.ts#L24) · [Contrato de la operación](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph)
