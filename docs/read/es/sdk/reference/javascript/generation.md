<a id="javascript--track-generation-inputs-candidates-and-adoption"></a>
# JavaScript · Seguir las entradas, propuestas y adopciones de una generación

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/generation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/generation.md)



Seguir las entradas, propuestas y adopciones de una generación

[Índice del lenguaje](README.md)

## adoptDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement)

**Cuándo usarla**　Adopta un candidato generado que utiliza un render de respaldo de DSP.

**Qué se obtiene**　Comprueba el recurso de respaldo y su vínculo antes de efectuar la adopción compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Atomicamente adoptará una sustitución de retroceso de DSP portátil verificada y registrará su recepción.

~~~js
await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [Contrato de la operación](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate)

**Cuándo usarla**　Incorpora al proyecto un candidato de generación ya revisado.

**Qué se obtiene**　Verifica las condiciones de adopción y obtén el estado resultante. Para solo inspeccionar el candidato, usa la validación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~js
await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate)

**Cuándo usarla**　Sustituye un render antiguo por un candidato verificado.

**Qué se obtiene**　Obtén el estado de adopción del intercambio de render compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Adopción explícita para un paquete con una sustitución de un solo Render verificada.

~~~js
await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L808)

## attachBaselineGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext)

**Cuándo usarla**　Entrega el Context de generación 5.4 junto con el proyecto.

**Qué se obtiene**　Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Conexión de un contexto recientemente autorado y una snapshot independiente ZIP a un padre 5.4.

~~~js
await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3268)

## authorBaselineGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext)

**Cuándo usarla**　Identifica la canción de entrada para un servicio de generación 5.4.

**Qué se obtiene**　Crea un Context vinculado a la instantánea de canción indicada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Escribe un nuevo contexto de música generativa independiente para una snapshot musical cerrada de 5.4.

~~~js
await authorBaselineGenerationContext(source, limits, input)
~~~

**Devuelve** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3248)

## authorDraftGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#authordraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Empaquete un resultado propuesto y verifica su alcance de nota antes de devolver al candidato.

~~~js
await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)
~~~

**Devuelve** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[EN](../../../../en/sdk/reference/javascript/generation.md#authordraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationoutcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Enlazar una solicitud verificada a un proyecto de producción y contexto distinto.

~~~js
await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)
~~~

**Devuelve** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[EN](../../../../en/sdk/reference/javascript/generation.md#authordraftgenerationrequest) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationrequest)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Conexión de un solo intervalo de trayectoria y puntuación a los bajos de contexto exactos.

~~~js
await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)
~~~

**Devuelve** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## commitGenerationProviderCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate)

**Cuándo usarla**　Registra el candidato en el trabajo antes de devolverlo desde el servicio.

**Qué se obtiene**　Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete a un candidato verificado y su siguiente estado de trabajo en curso como una revisión.

~~~js
await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2185) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[EN](../../../../en/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate)

**Cuándo usarla**　Confirma avances o el estado terminal en un servicio de generación.

**Qué se obtiene**　Obtén la actualización confirmada para consultas posteriores.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Comprende una actualización de trabajadores confiables. Las banderas de publicación y cancelación utilizan sus operaciones dedicadas.

~~~js
await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2292) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L306)

## commitGenerationProviderSubmit

[EN](../../../../en/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit)

**Cuándo usarla**　Registra una solicitud aceptada por el servicio de generación.

**Qué se obtiene**　Obtén el resultado de recepción confirmado para consultar después el trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete una presentación aprobada antes de exponer su aceptación o respuesta replicada.

~~~js
await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2133) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L201)

## compareCandidateFrameDurationLimit

[EN](../../../../en/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un rango en el reloj de marco propio de la fuente PCM vinculada con un límite de oferta literal.

~~~js
await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)
~~~

**Devuelve** `Promise<"within-limit" | "incompatible">`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1417) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L99)

## compareCandidateSourceDurationLimit

[EN](../../../../en/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare el rango de puntaje de fuente de un candidato con el límite de oferta decimal literal.

~~~js
compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**Devuelve** `"within-limit" | "incompatible"`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1392) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L69)

## compareDraftVisitDurationLimit

[EN](../../../../en/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un proyecto de rango de visita final con el límite de duración decimal literal de una oferta.

~~~js
compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**Devuelve** `"within-limit" | "incompatible"`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1433) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L71)

## correlateGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#correlategenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#correlategenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#correlategenerationcandidate)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate entrega contra un trabajo retenido sin inventar un snapshot perdido.

~~~js
correlateGenerationCandidate(candidate, job, prior)
~~~

**Devuelve** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1888) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[EN](../../../../en/sdk/reference/javascript/generation.md#correlategenerationoffer) · [JA](../../../../ja/sdk/reference/javascript/generation.md#correlategenerationoffer) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#correlategenerationoffer)

**Cuándo usarla**　Coteja las condiciones ofrecidas por un servicio con una solicitud.

**Qué se obtiene**　Usa el resultado de la comparación de capacidades para elegir el destino.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate la capacidad exata seleccionada y una oferta contra las pruebas de descubrimiento.

~~~js
correlateGenerationOffer(discovery, submit)
~~~

**Devuelve** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1297) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror) · [JA](../../../../ja/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror)

**Cuándo usarla**　Averigua por qué no se puede reemitir el informe del candidato de sustitución.

**Qué se obtiene**　Distingue en el cliente los errores que impidieron la reemisión.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~js
DraftCandidateReportReissueError
~~~

**Miembros públicos**

- `instance.documentPath`
- `instance.fields`
- `new DraftCandidateReportReissueError(documentPath, fields)`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/javascript/generation.md#generationsubmissionledger) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generationsubmissionledger)

**Cuándo usarla**　Gestiona una solicitud de generación reenviada.

**Qué se obtiene**　Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Ladrador local para las presentaciones autorizadas aprobadas en un solo nombre de servicio duradero.

~~~js
GenerationSubmissionLedger
~~~

**Miembros públicos**

- `new GenerationSubmissionLedger(serviceNamespace)`
- `instance.register(requester, submit, newJobId)` — Registrar las solicitudes de producción de clientes certificados y determinar si recibe repetidamente o un nuevo empleo. Registrar una presentación aprobada. La identidad del solicitante es suministrada por el anfitrión autenticado.
- `instance.expire(jobId)` — Se trata de un trabajo producido como terminado.
- `instance.markStateLost()` — Se registra en el registro de recepción la pérdida del estado de conservación del trabajo.
- `instance.activeJobIds()` — En la lista de recibos se incluyen los ID de trabajo actuales.
- `instance.verifyAdvancesFrom(previous)` — Verificar si los cambios de la antigua contabilidad a la actual contabilidad se unen con el historial.
- `instance.verifyRetainedJob(requester, submit, jobId)` — Asegúrese de que el trabajo guardado se vincula correctamente con el cliente y el contenido presentado.
- `instance.checkpoint(maxBytes)` — Retire el registro actual como punto de verificación y conservarlo para reapertura.
- `GenerationSubmissionLedger.restore(serviceNamespace, source, maxBytes)` — Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear.

**Usado por** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1085) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## initializeDraftAdoption

[EN](../../../../en/sdk/reference/javascript/generation.md#initializedraftadoption) · [JA](../../../../ja/sdk/reference/javascript/generation.md#initializedraftadoption) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#initializedraftadoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~js
await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)
~~~

**Devuelve** `Promise<EfficientCheckpointWrite>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectcandidategenerationinput) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectcandidategenerationinput) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectcandidategenerationinput)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el contexto de la generación del candidato activo y pin el paquete exacto examinado.

~~~js
await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)
~~~

**Devuelve** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpInspection<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies)

**Cuándo usarla**　Comprueba de qué recursos y documentos depende un render candidato.

**Qué se obtiene**　Enumera las dependencias referenciadas para elegir qué aportar a la verificación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Inspector salvó dependencias de Render de un resultado propuesto sin empaquetar a un candidato.

~~~js
await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2920)

## inspectEditionGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase el snapshot musical sin historia exacto declarado por un documento de generación de edición completa.

~~~js
await inspectEditionGenerationContext(project, snapshotLimits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de un reconocimiento de cancelación sin proyectar un resultado final.

~~~js
inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)
~~~

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1736) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una notificación de candidato y resolución de sus recursos de contexto almacenados.

~~~js
await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)
~~~

**Devuelve** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1835) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationcapabilities) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcapabilities) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcapabilities)

**Cuándo usarla**　Elige un servicio al que enviar la solicitud de generación.

**Qué se obtiene**　Lee las funciones y condiciones declaradas por el proveedor.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Leer un intercambio explícito de descubrimiento y conservar su solicitud y respuesta exacta.

~~~js
inspectGenerationCapabilities(request, reply, maxMessageBytes)
~~~

**Devuelve** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1266) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationclientjob) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationclientjob) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationclientjob)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Reconcilia las pruebas de trabajo suministradas localmente y mantiene las notificaciones de diagnóstico fuera del camino de transición estatal.

~~~js
inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)
~~~

**Devuelve** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2006) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Lea un diagnóstico de cable, y vincula cada identidad que el remitente realmente proporciona.

~~~js
inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1970) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationjobhistory) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationjobhistory) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationjobhistory)

**Cuándo usarla**　Rastrea los cambios de estado de un trabajo de generación.

**Qué se obtiene**　Lee las transiciones registradas, las actualizaciones intermedias y el resultado final.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar la historia disponible sin sintetizar secuencias desaparecidas.

~~~js
inspectGenerationJobHistory(submit, snapshots, publications)
~~~

**Devuelve** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1919) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationjobstate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationjobstate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationjobstate)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Mantenga el estado de trabajo más alto y distingue entre la entrega de acero y la reproducción.

~~~js
inspectGenerationJobState(message, maxMessageBytes, submit, previous)
~~~

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1688) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact)

**Cuándo usarla**　Examina los materiales de proyecto referenciados en un intercambio de generación.

**Qué se obtiene**　Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el descriptor de ProjectArtifact desde la presentación o la publicación del candidato.

~~~js
await inspectGenerationProjectArtifact(descriptor, source, limits)
~~~

**Devuelve** `Promise<GenerationProjectArtifactInspection>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationstatusreply) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationstatusreply) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationstatusreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una respuesta de encuesta a su solicitud real y el rescatado completo.

~~~js
inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)
~~~

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1768) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationsubmission) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationsubmission) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationsubmission)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de la presentación aceptada, rejuvenecida o rechazada a la presentación exacta.

~~~js
inspectGenerationSubmission(message, maxMessageBytes, submit)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1654) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase los bajos de envío congelados y el proyecto de solicitud obtenido independientemente.

~~~js
await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OstfpInspection<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindin...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L17)

## projectOstfpMusicalSnapshot

[EN](../../../../en/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot) · [JA](../../../../ja/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot)

**Cuándo usarla**　Envía a una IA el estado musical de la producción actual.

**Qué se obtiene**　Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de un 5.4 OSTFP fijo a un puntuación independiente sin historia y sus dependencias musicales.

~~~js
await projectOstfpMusicalSnapshot(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; snapshot: OstfpInspection<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[EN](../../../../en/sdk/reference/javascript/generation.md#readdraftadoption) · [JA](../../../../ja/sdk/reference/javascript/generation.md#readdraftadoption) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#readdraftadoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~js
await readDraftAdoption(storage, namespace, maxBytes)
~~~

**Devuelve** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## respondGenerationProviderJob

[EN](../../../../en/sdk/reference/javascript/generation.md#respondgenerationproviderjob) · [JA](../../../../ja/sdk/reference/javascript/generation.md#respondgenerationproviderjob) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#respondgenerationproviderjob)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Responde a una solicitud de control de trabajo utilizando el alcance de la solicitud del anfitrión autenticado.

~~~js
await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2231) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L279)

## restoreGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Restaurar y recuperar los mensajes y archivos originales en un punto de verificación del proveedor conjunto.

~~~js
await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2040) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L249)

## saveGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar y publicar de forma atómica un punto de verificación completo del proveedor a través del almacenamiento revisado.

~~~js
await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2082) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L172)

## validateBaselineActiveGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext)

**Cuándo usarla**　Comprueba que el Context de generación guardado sigue correspondiendo a la canción.

**Qué se obtiene**　Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el contexto activo seleccionado sin requerir una solicitud de intercambio.

~~~js
await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2425)

## validateGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#validategenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#validategenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#validategenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Informar los diagnósticos locales de un candidato inspeccionado mientras conserva sus pruebas originales.

~~~js
validateGenerationCandidate(binding)
~~~

**Devuelve** `readonly GenerationCandidateDiagnostic[]`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1795) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique los vínculos de Render de reemplazo suministrados independientemente sin admitir a un candidato nota-solo.

~~~js
await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2945)

## verifyDraftGenerationNoteScope

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado-sólo notar las diferencias después de vincular el resultado a los artefactos exactos.

~~~js
await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4569)

## verifyDraftGenerationOutcome

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado recibido sin solicitar o adoptar al candidato.

~~~js
await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4554)

## verifyDraftGenerationPackageScope

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verifique el delta del paquete limitado, incluyendo las actualizaciones exactas de la digestión dependiente.

~~~js
await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4155)

## verifyDraftGenerationRequest

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationrequest) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationrequest)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar una solicitud de generación externa con el contexto suministrado y ZIP.

~~~js
await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique un único delta del paquete Render de reemplazo y el resultado exacto de la generación vinculada.

~~~js
await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**Devuelve** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2970)

## verifyGenerationRequestMember

[EN](../../../../en/sdk/reference/javascript/generation.md#verifygenerationrequestmember) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifygenerationrequestmember) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifygenerationrequestmember)

**Cuándo usarla**　Compara una solicitud recibida por separado con la guardada en el paquete.

**Qué se obtiene**　Coteja los bytes de Request en la ruta de miembro indicada expresamente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate los bajetas de solicitud exactos en un camino de miembro del paquete seleccionado por el llamador.

~~~js
await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
