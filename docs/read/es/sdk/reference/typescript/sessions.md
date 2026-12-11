<a id="typescript--inspect-and-resume-sessions"></a>
# TypeScript · Inspeccionar y reanudar sesiones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/sessions.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/sessions.md)



Inspeccionar y reanudar sesiones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [attachDraftSessionSnapshot](#attachdraftsessionsnapshot) | Prepara el mismo material inicial para todos los músicos. | Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros. |
| [authorBaselinePreparedSession](#authorbaselinepreparedsession) | Prepara una partitura común para participantes que usan 5.4. | Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial. |
| [authorDraftSessionSnapshot](#authordraftsessionsnapshot) | Prepara el mismo material inicial para todos los músicos. | Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros. |
| [BaselineSessionEventEvidence](#baselinesessioneventevidence) | Decide si se puede aceptar un cambio de estado de un participante. | Coteja el evento 0.7 con la revisión que conserva el anfitrión. |
| [BaselineSessionParticipant](#baselinesessionparticipant) | Prepara una partitura común para participantes que usan 5.4. | Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial. |
| [commitBaselineSessionStateEvent](#commitbaselinesessionstateevent) | Registra los cambios de sesión para recuperarlos al reiniciar. | Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados. |
| [DraftSessionInput](#draftsessioninput) | Prepara el mismo material inicial para todos los músicos. | Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros. |
| [ExternalOstfSession](#externalostfsession) | Compartir una canción entre varias extensiones de un DAW sin integración OSTF. | Usar un gestor para las vistas acotadas, las ediciones con control de revisión, deshacer y guardar con condición. |
| [initializeBaselineSessionHistory](#initializebaselinesessionhistory) | Registra los cambios de sesión para recuperarlos al reiniciar. | Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados. |
| [inspectBaselineSessionStateEvent](#inspectbaselinesessionstateevent) | Decide si se puede aceptar un cambio de estado de un participante. | Coteja el evento 0.7 con la revisión que conserva el anfitrión. |
| [inspectScorePerformancePlanRoute](#inspectscoreperformanceplanroute) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [projectDraftSessionLifecycleToBaseline](#projectdraftsessionlifecycletobaseline) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [readBaselineSessionHistory](#readbaselinesessionhistory) | Registra los cambios de sesión para recuperarlos al reiniciar. | Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados. |
| [verifyBaselineSessionStateHistory](#verifybaselinesessionstatehistory) | Verifica el estado de una sesión con los registros de inicio y parada. | En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión. |
| [verifyDraftSessionLifecycle](#verifydraftsessionlifecycle) | Verifica el estado de una sesión con los registros de inicio y parada. | En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión. |
| [verifyDraftSessionSnapshot](#verifydraftsessionsnapshot) | Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo. | Verifica su vínculo con los materiales aportados. |

## attachDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot)

**Cuándo usarla**　Prepara el mismo material inicial para todos los músicos.

**Qué se obtiene**　Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Añadir una imagen preparada sin cambiar el puntuación, fuentes o historiadores.

~~~typescript
attachDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number, id: string, path: string): Promise<ByteSequence>
~~~

**Llamada** `await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L266) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3868)

## authorBaselinePreparedSession

[EN](../../../../en/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession)

**Cuándo usarla**　Prepara una partitura común para participantes que usan 5.4.

**Qué se obtiene**　Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Autor de una imagen de 0.7 sin posición preparada encendida a la puntuación proyectada.

~~~typescript
authorBaselinePreparedSession(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array, participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**Llamada** `await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L678) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4238)

## authorDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot)

**Cuándo usarla**　Prepara el mismo material inicial para todos los músicos.

**Qué se obtiene**　Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
authorDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number): Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>
~~~

**Llamada** `await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L48) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3866)

## BaselineSessionEventEvidence

[EN](../../../../en/sdk/reference/typescript/sessions.md#baselinesessioneventevidence) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#baselinesessioneventevidence) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#baselinesessioneventevidence)

**Cuándo usarla**　Decide si se puede aceptar un cambio de estado de un participante.

**Qué se obtiene**　Coteja el evento 0.7 con la revisión que conserva el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
BaselineSessionEventEvidence
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `eventId: string` | — |
| `uncertaintyMs?: number` | — |
| `effectivePerformanceTick?: number` | — |

**Usado por** [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline)

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L383)

## BaselineSessionParticipant

[EN](../../../../en/sdk/reference/typescript/sessions.md#baselinesessionparticipant) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#baselinesessionparticipant) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#baselinesessionparticipant)

**Cuándo usarla**　Prepara una partitura común para participantes que usan 5.4.

**Qué se obtiene**　Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
BaselineSessionParticipant
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `participantId: string` | — |
| `kind: "human" \| "softwareAgent" \| "physicalRobot"` | — |
| `assignedTrackIds: readonly string[]` | — |

**Usado por** [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) · [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle)

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L377)

## commitBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent)

**Cuándo usarla**　Registra los cambios de sesión para recuperarlos al reiniciar.

**Qué se obtiene**　Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
commitBaselineSessionStateEvent(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, event: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>
~~~

**Llamada** `await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[Declaración](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2225)

## DraftSessionInput

[EN](../../../../en/sdk/reference/typescript/sessions.md#draftsessioninput) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#draftsessioninput) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#draftsessioninput)

**Cuándo usarla**　Prepara el mismo material inicial para todos los músicos.

**Qué se obtiene**　Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
DraftSessionInput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sessionId: string` | — |
| `authorityParticipantId: string` | — |
| `performancePlanId: string` | — |
| `visitId: string` | — |
| `participants?: readonly BaselineSessionParticipant[]` | — |

**Usado por** [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot)

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L8)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/typescript/sessions.md#externalostfsession) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#externalostfsession) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#externalostfsession)

**Cuándo usarla**　Compartir una canción entre varias extensiones de un DAW sin integración OSTF.

**Qué se obtiene**　Usar un gestor para las vistas acotadas, las ediciones con control de revisión, deshacer y guardar con condición.

**Área de OSTF**　[Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

Gestiona un documento OSTF externo en un proceso de control serializado.

~~~typescript
ExternalOstfSession
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(instanceId: string, original: ByteSequence, project: Projector, compareAndReplace?: Replace): ExternalOstfSession` | — |
| `get revision: number` | — |
| `get savedRevision: number` | — |
| `join(scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | El gestor solo pasa el alcance autorizado y los controladores de operación validados. |
| `replaceSubscription(subscriptionId: string, scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | Cambia el permiso de lectura y los manejadores de edición en una sola operación y emite una nueva suscripción. |
| `notice(subscriptionId: string, afterRevision: number): ReturnType<ProjectSyncHost["notice"]>` | — |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | Leer la vista autorizada para la suscripción en la revisión solicitada o en una posterior. |
| `leave(subscriptionId: string): void` | — |
| `apply(subscriptionId: string, revision: number, proposalId: string, operation: string, payload: ByteSequence): Promise<number>` | Aplica una propuesta confirmada mediante el controlador autorizado por el gestor. |
| `undo(): number` | Se cancelan las ediciones antes de la confirmación y se recuperan después. Deshace la última edición confirmada y crea una nueva revisión. Solo para el gestor. |
| `redo(): number` | Rehace una edición deshecha como nueva revisión. Solo para el gestor. |
| `exportSnapshot(): Readonly<{ revision: number; artifact: ByteSequence }>` | Devuelve la revisión actual completa para una exportación explícita. Solo para el gestor. |
| `save(): Promise<number>` | Guarda mediante el adaptador de almacenamiento enlazado que compara y reemplaza de forma atómica. Solo para el gestor. |
| `reloadSaved(expectedRevision: number, artifact: ByteSequence): number` | Carga un artefacto guardado y verificado en una sesión limpia con la revisión esperada. Solo el gestor. |
| `discardAndReloadSaved(expectedRevision: number, artifact: ByteSequence): number` | Tras la confirmación explícita, sustituye la revisión de trabajo comprobada por un artefacto guardado y verificado. Solo para el gestor. |
| `close(): void` | Detener el gestor y revocar todas las suscripciones. |

[Declaración](../../../../../../sdk/typescript/src/external-session.ts#L10) · [Contrato de la operación](../../API_REFERENCE.md#share-an-external-ostf-session)

## initializeBaselineSessionHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory)

**Cuándo usarla**　Registra los cambios de sesión para recuperarlos al reiniciar.

**Qué se obtiene**　Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
initializeBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, score: Uint8Array, snapshot: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<EfficientCheckpointWrite>
~~~

**Llamada** `await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)`

**Devuelve** `Promise<EfficientCheckpointWrite>`

[Declaración](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2223)

## inspectBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent)

**Cuándo usarla**　Decide si se puede aceptar un cambio de estado de un participante.

**Qué se obtiene**　Coteja el evento 0.7 con la revisión que conserva el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Véase el envase fijo de eventos de estado 0.7 contra la revisión actual del anfitrión.

~~~typescript
inspectBaselineSessionStateEvent(baselineScore: Uint8Array, snapshot: Uint8Array, event: Uint8Array, maxScoreBytes: number, maxDocumentBytes: number, authenticatedParticipantId: string, currentRevision: number, acceptedEvent?: Uint8Array): Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>
~~~

**Llamada** `await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)`

**Devuelve** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L390) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4491)

## inspectScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute)

**Cuándo usarla**　Consulta el orden de los compases en una canción con repeticiones o saltos.

**Qué se obtiene**　Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspeccionar el horario de visita final sin una sesión preparada.

~~~typescript
inspectScorePerformancePlanRoute(source: Uint8Array, maxBytes: number, planId: string): Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>
~~~

**Llamada** `inspectScorePerformancePlanRoute(source, maxBytes, planId)`

**Devuelve** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L109) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

[EN](../../../../en/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Reescribe un proyecto de ciclo de vida autenticado como una sesión distinta de 0.7.

~~~typescript
projectDraftSessionLifecycleToBaseline(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], baselineScore: Uint8Array, maxDocumentBytes: number, authenticatedParticipantId: string, sessionId: string, evidence: readonly BaselineSessionEventEvidence[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>
~~~

**Llamada** `await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L605) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4476)

## readBaselineSessionHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#readbaselinesessionhistory) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#readbaselinesessionhistory) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#readbaselinesessionhistory)

**Cuándo usarla**　Registra los cambios de sesión para recuperarlos al reiniciar.

**Qué se obtiene**　Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
readBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...
~~~

**Llamada** `await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)`

**Devuelve** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[Declaración](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2238)

## verifyBaselineSessionStateHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory)

**Cuándo usarla**　Verifica el estado de una sesión con los registros de inicio y parada.

**Qué se obtiene**　En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Estado derivado de una posición sin confianza preparada y los eventos recibidos.

~~~typescript
verifyBaselineSessionStateHistory(baselineScore: Uint8Array, snapshot: Uint8Array, events: readonly Uint8Array[], limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>
~~~

**Llamada** `await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)`

**Devuelve** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L476) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4514)

## verifyDraftSessionLifecycle

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle)

**Cuándo usarla**　Verifica el estado de una sesión con los registros de inicio y parada.

**Qué se obtiene**　En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Validar los registros de ciclo de vida explicitamente suministrados utilizando la identidad de autoridad autenticada del llamador.

~~~typescript
verifyDraftSessionLifecycle(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>
~~~

**Llamada** `await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)`

**Devuelve** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L291) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4436)

## verifyDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot)

**Cuándo usarla**　Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo.

**Qué se obtiene**　Verifica su vínculo con los materiales aportados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
verifyDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...
~~~

**Llamada** `await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[Declaración](../../../../../../sdk/typescript/src/native-session.ts#L258) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4233)
