<a id="javascript--check-capabilities-and-reproducibility"></a>
# JavaScript · Comprobar capacidades y reproducibilidad

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/evidence.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/evidence.md)



Comprobar capacidades y reproducibilidad

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | Adjunta pruebas al proyecto e identifica el material al que se refieren. | Vincula la evidencia a su fuente e indica su función al añadirla al paquete. |
| [checkImplementationOffer](#checkimplementationoffer) | Elige una implementación que admita la operación y cumpla las condiciones. | Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado. |
| [describeCapabilities](#describecapabilities) | Descubre las capacidades del SDK al iniciar la aplicación. | Lee en UTF-8 las operaciones y condiciones declaradas por esta implementación. |
| [inspectImplementationProfile](#inspectimplementationprofile) | Averigua qué funciones declara admitir otra aplicación. | Examina su perfil y las referencias locales para identificar capacidades candidatas. |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | Comprueba la estructura y las referencias de las pruebas de una capacidad declarada. | La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas. |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | Comprueba que están disponibles los recursos usados en una observación de reproducibilidad. | Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete. |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | Explicar por qué no se pueden comparar dos grabaciones | Consulta qué difiere entre la frecuencia de muestreo, el número de canales o la cantidad de cuadros, junto con ambos valores. |
| [pcmWaveS16leDecoder](#pcmwaves16ledecoder) | Identificar el decodificador usado para una grabación WAVE | Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente. |
| [pcmWaveS24leDecoder](#pcmwaves24ledecoder) | Identificar el decodificador usado para una grabación WAVE | Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente. |
| [recomputeImplementationObservationEquality](#recomputeimplementationobservationequality) | Contrasta un informe de reproducibilidad con datos reales. | Evalúa las condiciones de coincidencia con las referencias verificadas. |
| [recomputeImplementationObservationPcm](#recomputeimplementationobservationpcm) | Medir la diferencia entre grabaciones de distinta profundidad de bits | Compara archivos WAVE de 16 y 24 bits en una misma escala de amplitud para calcular el error máximo o RMS. |
| [recomputePackagedObservation](#recomputepackagedobservation) | Reproduce una observación del paquete con las pruebas indicadas. | Obtén el resultado recalculado con las referencias del paquete y las fuentes externas aportadas. |
| [recordPackagedEqualityObservation](#recordpackagedequalityobservation) | Registra si los recursos locales coinciden en la observación actual. | Ejecuta la comparación con las condiciones de la versión fijada y registra el resultado. |
| [selectOffer](#selectoffer) | Elige una implementación que admita la operación y cumpla las condiciones. | Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado. |
| [validateReproducibilityGraph](#validatereproducibilitygraph) | Comprueba la estructura y las referencias de las pruebas de una capacidad declarada. | La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas. |
| [verifyDraftEvidence](#verifydraftevidence) | Verifica que las pruebas externas corresponden al material indicado. | Compara las identidades de los materiales para confirmar el destino de las pruebas. |
| [verifyImplementationObservationBindings](#verifyimplementationobservationbindings) | Comprueba que están disponibles los recursos usados en una observación de reproducibilidad. | Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete. |
| [verifyPackagedPcmAudit](#verifypackagedpcmaudit) | Examina la auditoría PCM recibida junto con un proyecto. | Verifica los registros de auditoría y su procedencia con el paquete de destino. |
| [verifyPackagedPcmAuditOrigins](#verifypackagedpcmauditorigins) | Examina la auditoría PCM recibida junto con un proyecto. | Verifica los registros de auditoría y su procedencia con el paquete de destino. |
| [verifyPcmAuditRecord](#verifypcmauditrecord) | Verifica el destino y las condiciones de una auditoría de comparación de audio. | Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente. |
| [verifyPcmAuditScope](#verifypcmauditscope) | Verifica el destino y las condiciones de una auditoría de comparación de audio. | Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente. |

## authorDraftEvidence

[EN](../../../../en/sdk/reference/javascript/evidence.md#authordraftevidence) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#authordraftevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#authordraftevidence)

**Cuándo usarla**　Adjunta pruebas al proyecto e identifica el material al que se refieren.

**Qué se obtiene**　Vincula la evidencia a su fuente e indica su función al añadirla al paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Escribir un proyecto de arte vinculante a un proyecto exacto sin ejecutar una solicitud o hacer una observación.

~~~js
await authorDraftEvidence(source, limits, input)
~~~

**Devuelve** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-evidence.ts#L14) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

[EN](../../../../en/sdk/reference/javascript/evidence.md#checkimplementationoffer) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#checkimplementationoffer) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#checkimplementationoffer)

**Cuándo usarla**　Elige una implementación que admita la operación y cumpla las condiciones.

**Qué se obtiene**　Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Compare las condiciones declaradas para una oferta explicitamente nombrada.

~~~js
checkImplementationOffer(source, maxByteLength, offerId, request)
~~~

**Devuelve** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1307) · [Contrato de la operación](../../API_REFERENCE.md#selecting-a-declared-offer) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1158)

## describeCapabilities

[EN](../../../../en/sdk/reference/javascript/evidence.md#describecapabilities) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#describecapabilities) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#describecapabilities)

**Cuándo usarla**　Descubre las capacidades del SDK al iniciar la aplicación.

**Qué se obtiene**　Lee en UTF-8 las operaciones y condiciones declaradas por esta implementación.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Devolver un nuevo resumen de UTF-8 de las ofertas de operación limitadas de este vinculo.

~~~js
describeCapabilities()
~~~

**Devuelve** `Uint8Array`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L16) · [Contrato de la operación](../../API_REFERENCE.md#describe-this-implementation) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1152)

## inspectImplementationProfile

[EN](../../../../en/sdk/reference/javascript/evidence.md#inspectimplementationprofile) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#inspectimplementationprofile) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectimplementationprofile)

**Cuándo usarla**　Averigua qué funciones declara admitir otra aplicación.

**Qué se obtiene**　Examina su perfil y las referencias locales para identificar capacidades candidatas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Inspectar las referencias de declaración y conservar los bytes exactos sin resolver elementos de evidencia.

~~~js
inspectImplementationProfile(source, maxByteLength)
~~~

**Devuelve** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L193) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1153)

## inspectImplementationProfileEvidence

[EN](../../../../en/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence)

**Cuándo usarla**　Comprueba la estructura y las referencias de las pruebas de una capacidad declarada.

**Qué se obtiene**　La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Verifique un artefact de evidencia suministrada y resuelve sólo los tipos de registro de informes nativos apoyados.

~~~js
await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)
~~~

**Devuelve** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L268) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1394)

## inspectPackagedObservationAvailability

[EN](../../../../en/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability)

**Cuándo usarla**　Comprueba que están disponibles los recursos usados en una observación de reproducibilidad.

**Qué se obtiene**　Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Sólo inspecciona los vínculos de recursos Manifest de la observación seleccionada.

~~~js
await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)
~~~

**Devuelve** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L356) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1447)

## PcmComparisonUnavailableError

[EN](../../../../en/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror)

**Cuándo usarla**　Explicar por qué no se pueden comparar dos grabaciones.

**Qué se obtiene**　Consulta qué difiere entre la frecuencia de muestreo, el número de canales o la cantidad de cuadros, junto con ambos valores.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Un error de comparación después de la evidencia y ambos operadores de PCM fueron verificados.

~~~js
PcmComparisonUnavailableError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new PcmComparisonUnavailableError(message, verifiedEvidence, mismatch, externallySuppliedResourceIds, packageIdentity)` | — |
| `instance.toAuditRecord({ includePackageIdentity = true })` | Las condiciones que no pudieron efectuar la comparación sonora se dejan en el registro de auditoría. Describe este cheque local sin incorporar informes originales o bytes de recursos. |

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L944) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

[EN](../../../../en/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder)

**Cuándo usarla**　Identificar el decodificador usado para una grabación WAVE.

**Qué se obtiene**　Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~js
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L928) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

[EN](../../../../en/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder)

**Cuándo usarla**　Identificar el decodificador usado para una grabación WAVE.

**Qué se obtiene**　Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Identifica PCM lineal de 24 bits con signo empaquetado en un archivo RIFF/WAVE de formato 1.

~~~js
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L930) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

[EN](../../../../en/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality)

**Cuándo usarla**　Contrasta un informe de reproducibilidad con datos reales.

**Qué se obtiene**　Evalúa las condiciones de coincidencia con las referencias verificadas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Recomputar un criterio de igualdad nativa sobre los vínculos de recursos verificados.

~~~js
await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**Devuelve** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L817) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1487)

## recomputeImplementationObservationPcm

[EN](../../../../en/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm)

**Cuándo usarla**　Medir la diferencia entre grabaciones de distinta profundidad de bits.

**Qué se obtiene**　Compara archivos WAVE de 16 y 24 bits en una misma escala de amplitud para calcular el error máximo o RMS.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

![Muestras del canal derecho en la misma escala de amplitud](../../../../../images/workshop/es/pcm-depth.svg)

En la escala de 24 bits solo cambia la muestra derecha del segundo cuadro, de −256 a −255. La segunda muestra del canal derecho difiere en un paso de 24 bits.

Compara las amplitudes decodificadas de grabaciones WAVE vinculadas de 16 o 24 bits con signo en sus posiciones de cuadro declaradas.

~~~js
await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**Devuelve** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1159) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

[EN](../../../../en/sdk/reference/javascript/evidence.md#recomputepackagedobservation) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#recomputepackagedobservation) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputepackagedobservation)

**Cuándo usarla**　Reproduce una observación del paquete con las pruebas indicadas.

**Qué se obtiene**　Obtén el resultado recalculado con las referencias del paquete y las fuentes externas aportadas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Recomponer una comparación nativa utilizando enlaces de paquete y pruebas externas explicitamente suministradas.

~~~js
await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**Devuelve** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L754) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

[EN](../../../../en/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation)

**Cuándo usarla**　Registra si los recursos locales coinciden en la observación actual.

**Qué se obtiene**　Ejecuta la comparación con las condiciones de la versión fijada y registra el resultado.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Ejecutar una reivindicación de igualdad de reproductividad sin condiciones fija contra sus vínculos locales Manifest.

~~~js
await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)
~~~

**Devuelve** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L853) · [Contrato de la operación](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [Ejemplo de uso](../../../../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

[EN](../../../../en/sdk/reference/javascript/evidence.md#selectoffer) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#selectoffer) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#selectoffer)

**Cuándo usarla**　Elige una implementación que admita la operación y cumpla las condiciones.

**Qué se obtiene**　Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Seleccione la primera declaración totalmente correspondiente en orden de documento.

~~~js
selectOffer(source, maxByteLength, request)
~~~

**Devuelve** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1316) · [Contrato de la operación](../../API_REFERENCE.md#selecting-a-declared-offer) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1190)

## validateReproducibilityGraph

[EN](../../../../en/sdk/reference/javascript/evidence.md#validatereproducibilitygraph) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#validatereproducibilitygraph) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#validatereproducibilitygraph)

**Cuándo usarla**　Comprueba la estructura y las referencias de las pruebas de una capacidad declarada.

**Qué se obtiene**　La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Validar las declaraciones documentales sin seleccionar o ejecutar una observación.

~~~js
validateReproducibilityGraph(source, maxBytes, maxFindings)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L509) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1287)

## verifyDraftEvidence

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifydraftevidence) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#verifydraftevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifydraftevidence)

**Cuándo usarla**　Verifica que las pruebas externas corresponden al material indicado.

**Qué se obtiene**　Compara las identidades de los materiales para confirmar el destino de las pruebas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Verifique un vinculante externo JSON limitado contra el paquete de proyecto exacto que afirma.

~~~js
await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[Declaración](../../../../../../sdk/typescript/src/native-evidence.ts#L44) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L602)

## verifyImplementationObservationBindings

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings)

**Cuándo usarla**　Comprueba que están disponibles los recursos usados en una observación de reproducibilidad.

**Qué se obtiene**　Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Verificar los vínculos de artefactos directos de una observación reportados como metidos o no metidos.

~~~js
await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)
~~~

**Devuelve** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L314) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1420)

## verifyPackagedPcmAudit

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit)

**Cuándo usarla**　Examina la auditoría PCM recibida junto con un proyecto.

**Qué se obtiene**　Verifica los registros de auditoría y su procedencia con el paquete de destino.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los pinos de archivo, la procedencia y los bytes de evidencia seleccionados sin perturbar la comparación.

~~~js
await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**Devuelve** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1094) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1817)

## verifyPackagedPcmAuditOrigins

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins)

**Cuándo usarla**　Examina la auditoría PCM recibida junto con un proyecto.

**Qué se obtiene**　Verifica los registros de auditoría y su procedencia con el paquete de destino.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Recuerda el paquete salvado/clasificación externa de los recursos listados.

~~~js
await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)
~~~

**Devuelve** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1057) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1811)

## verifyPcmAuditRecord

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypcmauditrecord) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypcmauditrecord) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypcmauditrecord)

**Cuándo usarla**　Verifica el destino y las condiciones de una auditoría de comparación de audio.

**Qué se obtiene**　Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Recoge el informe y los recursos explicitamente listados en una versión 1 de la auditoría local.

~~~js
await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1029) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1743)

## verifyPcmAuditScope

[EN](../../../../en/sdk/reference/javascript/evidence.md#verifypcmauditscope) · [JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypcmauditscope) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypcmauditscope)

**Cuándo usarla**　Verifica el destino y las condiciones de una auditoría de comparación de audio.

**Qué se obtiene**　Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Recoge todas las pruebas requeridas por el alcance de observación seleccionado del llamador.

~~~js
await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**Devuelve** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[Declaración](../../../../../../sdk/typescript/src/implementation-profile.ts#L1112) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1746)
