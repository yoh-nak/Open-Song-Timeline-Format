<a id="typescript--exchange-changes-and-persist-transactions"></a>
# TypeScript · Intercambiar cambios y guardar transacciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/exchange.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/exchange.md)



Intercambiar cambios y guardar transacciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [advanceEfficientProposalStatus](#advanceefficientproposalstatus) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [assembleEfficientBlob](#assembleefficientblob) | Reconstruye un recurso recibido por fragmentos. | Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción. |
| [checkEfficientProposalResources](#checkefficientproposalresources) | Comprueba que están disponibles los recursos necesarios para aceptar un cambio. | Coteja los recursos requeridos e identifica cuáles faltan. |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [EfficientCommitHost](#efficientcommithost) | Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión. | Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas. |
| [EfficientCommitReceipt](#efficientcommitreceipt) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [EfficientInventoryRequest](#efficientinventoryrequest) | Lee la solicitud de inventario de un colaborador. | Examina qué se solicitó para preparar la respuesta. |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | Consulta el estado de una transacción de edición anterior. | Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado. |
| [EfficientTransactionStore](#efficienttransactionstore) | Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión. | Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas. |
| [inspectBoundInventory](#inspectboundinventory) | Coteja el inventario recibido con los archivos locales. | Determina el alcance verificado al comparar el inventario con los materiales aportados. |
| [inspectEfficientBlobChunk](#inspectefficientblobchunk) | Examina los fragmentos transferidos de un recurso. | Lee la identidad y la posición de cada fragmento en el recurso. |
| [inspectEfficientBlobRequest](#inspectefficientblobrequest) | Consulta el intervalo de bytes de un recurso grande que necesita otro participante. | Usa la solicitud Blob para determinar qué bytes enviar. |
| [inspectEfficientCommitRequest](#inspectefficientcommitrequest) | Examina una solicitud de confirmación recibida por el anfitrión. | Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual. |
| [inspectEfficientCommitResult](#inspectefficientcommitresult) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [inspectEfficientFragmentRequest](#inspectefficientfragmentrequest) | Devuelve solo la parte de la partitura solicitada por otro participante. | Identifica el destino y las condiciones de selección del fragmento. |
| [inspectEfficientFragmentResponse](#inspectefficientfragmentresponse) | Comprueba la respuesta de un fragmento antes de usarlo. | Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores. |
| [inspectEfficientInventoryRequest](#inspectefficientinventoryrequest) | Lee la solicitud de inventario de un colaborador. | Examina qué se solicitó para preparar la respuesta. |
| [inspectEfficientInventoryResponse](#inspectefficientinventoryresponse) | Consulta qué abarca un inventario de proyecto recibido. | Lee los destinos de transferencia declarados antes de obtener los recursos. |
| [inspectEfficientProposal](#inspectefficientproposal) | Intercambia propuestas de edición de la canción con un colaborador. | Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas. |
| [inspectEfficientProposalStatus](#inspectefficientproposalstatus) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [inspectEfficientTransactionRequest](#inspectefficienttransactionrequest) | Consulta el estado de una transacción de edición anterior. | Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado. |
| [InventoryMemberAvailability](#inventorymemberavailability) | Decide qué recursos adquirir para una transferencia. | Consulta las identidades y la disponibilidad de los miembros para seleccionar los que faltan. |
| [makeEfficientBlobChunk](#makeefficientblobchunk) | Envía solo la parte necesaria de un recurso grande. | Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos. |
| [makeEfficientCommitResult](#makeefficientcommitresult) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [makeEfficientProposal](#makeefficientproposal) | Intercambia propuestas de edición de la canción con un colaborador. | Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas. |
| [makeEfficientProposalStatus](#makeefficientproposalstatus) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [makeFullProjectInventory](#makefullprojectinventory) | Enumera los archivos necesarios para entregar un proyecto. | Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario. |
| [makeMusicalSnapshotInventory](#makemusicalsnapshotinventory) | Comparte la composición de una instantánea musical para generación o colaboración. | Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos. |
| [readBlobRange](#readblobrange) | Envía solo la parte necesaria de un recurso grande. | Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos. |
| [reconstructEfficientBlobRecipe](#reconstructefficientblobrecipe) | Reconstruye un recurso recibido por fragmentos. | Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción. |
| [resolveEfficientFragment](#resolveefficientfragment) | Localiza los datos locales indicados en una solicitud de fragmento. | Resuelve el selector para preparar la respuesta. |
| [restoreEfficientBlobChunk](#restoreefficientblobchunk) | Accede a los bytes de un fragmento transferido. | Extrae los datos del fragmento recibido para reconstruir el recurso. |
| [saveEfficientCheckpoint](#saveefficientcheckpoint) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [verifyEfficientFragmentValues](#verifyefficientfragmentvalues) | Comprueba la respuesta de un fragmento antes de usarlo. | Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores. |

## advanceEfficientProposalStatus

[EN](../../../../en/sdk/reference/typescript/exchange.md#advanceefficientproposalstatus) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#advanceefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#advanceefficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Mantenga el último estado consistente de la misma transacción y propuesta.

~~~typescript
advanceEfficientProposalStatus(previous: ReturnType<typeof inspectEfficientProposalStatus>, incoming: ReturnType<typeof inspectEfficientProposalStatus>): ReturnType<typeof inspectEfficientProposalStatus>
~~~

**Llamada** `advanceEfficientProposalStatus(previous, incoming)`

**Devuelve** `ReturnType<typeof inspectEfficientProposalStatus>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5604)

## assembleEfficientBlob

[EN](../../../../en/sdk/reference/typescript/exchange.md#assembleefficientblob) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#assembleefficientblob) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#assembleefficientblob)

**Cuándo usarla**　Reconstruye un recurso recibido por fragmentos.

**Qué se obtiene**　Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Colocar piezas inspeccionadas sólo después de la cobertura exacta y la verificación del bloque completo.

~~~typescript
assembleEfficientBlob(blob: Readonly<{ sha256: string; byteLength: number }>, chunks: readonly Awaited<ReturnType<typeof inspectEfficientBlobChunk>>[], maxBlobBytes: number, maxChunks: number): Promise<ByteSequence>
~~~

**Llamada** `await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L430) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L26)

## checkEfficientProposalResources

[EN](../../../../en/sdk/reference/typescript/exchange.md#checkefficientproposalresources) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#checkefficientproposalresources) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#checkefficientproposalresources)

**Cuándo usarla**　Comprueba que están disponibles los recursos necesarios para aceptar un cambio.

**Qué se obtiene**　Coteja los recursos requeridos e identifica cuáles faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Verifique los recursos de la propuesta local y valida los miembros nativos exactos sin publicar o clasificar el estado.

~~~typescript
checkEfficientProposalResources(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[], localBlobs: ReadonlyMap<string, ByteSequence>, limits: OstfpLimits): Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>
~~~

**Llamada** `await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)`

**Devuelve** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L343)

## EfficientCheckpointRecord

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcheckpointrecord) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficientcheckpointrecord) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcheckpointrecord)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
EfficientCheckpointRecord
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: string` | Revisión generada por el almacenamiento, que nunca se reutiliza en el mismo espacio de nombres. |
| `bytes: ByteSequence` | — |

[Declaración](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L4)

## EfficientCheckpointStorage

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcheckpointstorage)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
EfficientCheckpointStorage
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `read(namespace: string): Promise<EfficientCheckpointRecord \| undefined>` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. |
| `replace(namespace: string, expectedRevision: string \| undefined, bytes: ByteSequence): Promise<{ readonly state: "saved"; readonly revision: string } \| { readonly state: "conflict" }>` | Después de la revisión actual, se cambia el punto de verificación completo. Compare de forma atómica la revisión y sustituye duradero el punto de control completo. |

**Usado por** [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) · [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate)

[Declaración](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L10) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcheckpointwrite) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficientcheckpointwrite) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcheckpointwrite)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
type EfficientCheckpointWrite = | Readonly<{ state: "saved"; revision: string; reconciled: boolean }> | Readonly<{ state: "conflict" }> | Readonly<{ state: "unknown" }>
~~~

**Usado por** [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) · [initializeDraftAdoption](generation.md#initializedraftadoption) · [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint)

[Declaración](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L17)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcommithost) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcommithost)

**Cuándo usarla**　Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.

**Qué se obtiene**　Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

In-memoria alojador de referencia para un proyecto y un alcance de llamador/servicio autenticado.

~~~typescript
EfficientCommitHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(initial: Inventory, readonly maxReceipts: number): EfficientCommitHost` | — |
| `current(): Inventory` | Para determinar la diferencia, obtendrá el catálogo actual de los huéspedes. |
| `recover(transactionId: string, proposalSha256: string, commitKey: string): Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" \| "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" \| "stale-base" \| "already-terminal"; }> \| Readonly<...>` | Se debe revisar el registro de recepción de las solicitudes de confirmación previas y verificar la situación en que no se ha recibido la respuesta. Una recepción desaparecida tiene un resultado desconocido y no autoriza una retirada con una nueva llave. |
| `checkpoint(transactions: EfficientTransactionStore, maxBytes: number): ByteSequence` | Retire el registro actual como punto de verificación y conservarlo para reapertura. |
| `static restore(source: Uint8Array, maxBytes: number, maxReceipts: number, maxTransactions: number, namespace: string, active: Inventory): Readonly<{ host: EfficientCommitHost; transactions: EfficientTransactionStore; }>` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. |
| `commit(transactions: EfficientTransactionStore, proposal: Proposal, commitKey: string, hostCheck: (current: Inventory, result: Inventory) => boolean): EfficientCommitReceipt` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. El control de host sincronizado debe reevaluar la autoridad y las dependencias actuales. |

[Declaración](../../../../../../sdk/typescript/src/efficient_commit.ts#L46) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcommitreceipt) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficientcommitreceipt) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcommitreceipt)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
type EfficientCommitReceipt = Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" | "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" | "stale-base" | "already-terminal"; }>
~~~

[Declaración](../../../../../../sdk/typescript/src/efficient_commit.ts#L11)

## EfficientInventoryRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientinventoryrequest) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientinventoryrequest)

**Cuándo usarla**　Lee la solicitud de inventario de un colaborador.

**Qué se obtiene**　Examina qué se solicitó para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
EfficientInventoryRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `messageId: string` | — |
| `inReplyTo?: string` | — |
| `projectId: string` | — |
| `inventorySha256?: string` | — |
| `limits: Readonly<Partial<Record<typeof limitKeys[number], number>>>` | — |

**Usado por** [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest)

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L18)

## EfficientTransactionSnapshot

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficienttransactionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficienttransactionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficienttransactionsnapshot)

**Cuándo usarla**　Consulta el estado de una transacción de edición anterior.

**Qué se obtiene**　Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
EfficientTransactionSnapshot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `transactionId: string` | — |
| `proposal: Readonly<ArtifactIdentity>` | — |
| `sequence: number` | — |
| `phase: Phase` | Fase local. awaiting-host no es un estado del protocolo de comunicación. |
| `missingBlobs: readonly Readonly<ArtifactIdentity>[]` | — |
| `reason?: string` | — |

**Usado por** [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus)

[Declaración](../../../../../../sdk/typescript/src/efficient_transactions.ts#L12)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficienttransactionstore) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficienttransactionstore)

**Cuándo usarla**　Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.

**Qué se obtiene**　Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Retención local para un nombre de llamador/servicio autenticado proporcionado por el anfitrión.

~~~typescript
EfficientTransactionStore
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(readonly maxTransactions: number, readonly namespace?: string): EfficientTransactionStore` | — |
| `retain(proposal: Proposal, preflight: Preflight): EfficientTransactionSnapshot` | Recuerda los resultados de las pruebas y los resultados de las pruebas previas para obtener el estado de uso para la consulta posterior. |
| `query(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` | Examinar el estado actual de la transacción que responde a una propuesta o su diálogo. |
| `queryDigest(transactionId: string, proposalSha256: string): EfficientTransactionSnapshot` | Examinar el estado actual de la transacción que responde a una propuesta o su diálogo. |
| `refresh(transactionId: string, preflight: Preflight): EfficientTransactionSnapshot` | Reiniciar la verificación previa y actualizar el estado de la transacción. |
| `accept(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` | El anfitrión acepta las propuestas que confirman los permisos y el alcance de la redacción. Convocado por el anfitrión sólo después de su propio alcance, semántico y controles de autoridad. |
| `end(transactionId: string, proposal: Readonly<ArtifactIdentity>, phase: "rejected" \| "discarded" \| "expired", reason: string): EfficientTransactionSnapshot` | Encuentra el estado de fin de la transacción y las razones. |
| `applyAccepted(transactionId: string, proposal: Readonly<ArtifactIdentity>, publish: () => void): boolean` | Se refleja la propuesta aceptada en el tratamiento de sincronización de la parte anfitriona. Frontería de alojamiento: publicar un resultado preparado en memoria mientras la transacción retenida es todavía listo. |
| `snapshots(): readonly EfficientTransactionSnapshot[]` | Listar el estado de las transacciones que se mantienen. |
| `checkpoint(maxBytes: number): ByteSequence` | Retire el registro actual como punto de verificación y conservarlo para reapertura. Exportar un punto de verificación de almacenamiento para este espacio de nombre asignado por host. |
| `static restore(source: Uint8Array, maxBytes: number, maxTransactions: number, namespace: string): EfficientTransactionStore` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. Restablecer todos los registros o fallos sin devolver una tienda parcial. |

[Declaración](../../../../../../sdk/typescript/src/efficient_transactions.ts#L31) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectboundinventory) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectboundinventory) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectboundinventory)

**Cuándo usarla**　Coteja el inventario recibido con los archivos locales.

**Qué se obtiene**　Determina el alcance verificado al comparar el inventario con los materiales aportados.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un registro de BoundInventory y inspecte su cierre declarado del archivo.

~~~typescript
inspectBoundInventory(source: Uint8Array, maxRecordBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**Llamada** `await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L186) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L438)

## inspectEfficientBlobChunk

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientblobchunk) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientblobchunk) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientblobchunk)

**Cuándo usarla**　Examina los fragmentos transferidos de un recurso.

**Qué se obtiene**　Lee la identidad y la posición de cada fragmento en el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una respuesta a una solicitud ya inspeccionada.

~~~typescript
inspectEfficientBlobChunk(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientBlobRequest>): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**Llamada** `await inspectEfficientBlobChunk(source, maxMessageBytes, request)`

**Devuelve** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L404) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5800)

## inspectEfficientBlobRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientblobrequest) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientblobrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientblobrequest)

**Cuándo usarla**　Consulta el intervalo de bytes de un recurso grande que necesita otro participante.

**Qué se obtiene**　Usa la solicitud Blob para determinar qué bytes enviar.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una solicitud limitada semiprevia sin obtener bajos.

~~~typescript
inspectEfficientBlobRequest(source: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**Llamada** `inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)`

**Devuelve** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L392) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5797)

## inspectEfficientCommitRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientcommitrequest) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientcommitrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientcommitrequest)

**Cuándo usarla**　Examina una solicitud de confirmación recibida por el anfitrión.

**Qué se obtiene**　Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una solicitud de compromiso sin aplicarla.

~~~typescript
inspectEfficientCommitRequest(source: Uint8Array, maxMessageBytes: number): Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**Llamada** `inspectEfficientCommitRequest(source, maxMessageBytes)`

**Devuelve** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5698)

## inspectEfficientCommitResult

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientcommitresult) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientcommitresult) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientcommitresult)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Correlación de un recibo con la transacción solicitada, la propuesta y el resultado exacto propuesto.

~~~typescript
inspectEfficientCommitResult(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientCommitRequest>, expectedResultSha256: string): Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>
~~~

**Llamada** `inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)`

**Devuelve** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5705)

## inspectEfficientFragmentRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientfragmentrequest) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientfragmentrequest)

**Cuándo usarla**　Devuelve solo la parte de la partitura solicitada por otro participante.

**Qué se obtiene**　Identifica el destino y las condiciones de selección del fragmento.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar la síntesis y los límites del selector sin resolver documentos o entidades.

~~~typescript
inspectEfficientFragmentRequest(source: Uint8Array, maxMessageBytes: number, maxSelectors: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>
~~~

**Llamada** `inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)`

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L548) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5483)

## inspectEfficientFragmentResponse

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientfragmentresponse) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientfragmentresponse)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspecciona la cubierta de respuesta y los envueltos de inventario, manteniendo el envuelto original.

~~~typescript
inspectEfficientFragmentResponse(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>
~~~

**Llamada** `inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)`

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L711) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5505)

## inspectEfficientInventoryRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientinventoryrequest) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientinventoryrequest)

**Cuándo usarla**　Lee la solicitud de inventario de un colaborador.

**Qué se obtiene**　Examina qué se solicitó para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una solicitud de inventario limitada y mantener los bajetas de la solicitud original.

~~~typescript
inspectEfficientInventoryRequest(source: Uint8Array, maxByteLength: number): EfficientInventoryRequest
~~~

**Llamada** `inspectEfficientInventoryRequest(source, maxByteLength)`

**Devuelve** `EfficientInventoryRequest`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L68) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientinventoryresponse) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientinventoryresponse) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientinventoryresponse)

**Cuándo usarla**　Consulta qué abarca un inventario de proyecto recibido.

**Qué se obtiene**　Lee los destinos de transferencia declarados antes de obtener los recursos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una publicación de inventario mientras se mantiene el completo envelope bytes.

~~~typescript
inspectEfficientInventoryResponse(source: Uint8Array, maxMessageBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**Llamada** `await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)`

**Devuelve** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L196) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5476)

## inspectEfficientProposal

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientproposal) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientproposal) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientproposal)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar un mensaje propuesto sin rastrear o aplicar su propuesta.

~~~typescript
inspectEfficientProposal(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[] = [], localDocuments?: Readonly<{ before: ReadonlyMap<string, ByteSequence>; after: ReadonlyMap<string, ByteSequence> }>): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**Llamada** `await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L944) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L336)

## inspectEfficientProposalStatus

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientproposalstatus) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccione el estado de un cable sin cambiar la vista retenida del llamador.

~~~typescript
inspectEfficientProposalStatus(source: Uint8Array, maxMessageBytes: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...
~~~

**Llamada** `inspectEfficientProposalStatus(source, maxMessageBytes)`

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5601)

## inspectEfficientTransactionRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficienttransactionrequest) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inspectefficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficienttransactionrequest)

**Cuándo usarla**　Consulta el estado de una transacción de edición anterior.

**Qué se obtiene**　Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una solicitud de lectura o descarga sin cambiar la tienda de transacciones.

~~~typescript
inspectEfficientTransactionRequest(source: Uint8Array, maxMessageBytes: number, operation: "statusRequest" | "discard"): Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>
~~~

**Llamada** `inspectEfficientTransactionRequest(source, maxMessageBytes, operation)`

**Devuelve** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5588)

## InventoryMemberAvailability

[EN](../../../../en/sdk/reference/typescript/exchange.md#inventorymemberavailability) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#inventorymemberavailability) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inventorymemberavailability)

**Cuándo usarla**　Decide qué recursos adquirir para una transferencia.

**Qué se obtiene**　Consulta las identidades y la disponibilidad de los miembros para seleccionar los que faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Verifique un registro de BoundInventory independiente y inspecte su cierre declarado del archivo.

~~~typescript
type InventoryMemberAvailability = "missing" | "verified" | "identity-mismatch" | "manifest-view-mismatch"
~~~

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L108)

## makeEfficientBlobChunk

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientblobchunk) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#makeefficientblobchunk) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientblobchunk)

**Cuándo usarla**　Envía solo la parte necesaria de un recurso grande.

**Qué se obtiene**　Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Autor de una respuesta local blobChunk desde un blob exacto, suministrado por el llamador.

~~~typescript
makeEfficientBlobChunk(request: ReturnType<typeof inspectEfficientBlobRequest>, original: ByteSequence, messageId: string, maxChunkBytes: number, maxMessageBytes: number): Promise<ByteSequence>
~~~

**Llamada** `await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L523) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientcommitresult) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#makeefficientcommitresult) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientcommitresult)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Serializar y validar un resultado explicitamente suministrado; no aplica la solicitud.

~~~typescript
makeEfficientCommitResult(request: ReturnType<typeof inspectEfficientCommitRequest>, messageId: string, maxMessageBytes: number, expectedResultSha256: string, receipt: Readonly<{ outcome: "applied" | "not-applied" | "unknown"; resultInventorySha256?: string; diagnostics: readonly Readonly<{ code: string; message: string; path?: string; pointer?: string }>[]; }>): ByteSequence
~~~

**Llamada** `makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5703)

## makeEfficientProposal

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientproposal) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#makeefficientproposal) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientproposal)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Bind declaró que escribe espadas a dos snapshots musicales fijos completos de 5.4.

~~~typescript
makeEfficientProposal(baseSource: Uint8Array, resultSource: Uint8Array, intent: Uint8Array, limits: OstfpLimits & { maxProposalBytes: number; maxInventoryBytes: number; maxRecordBytes: number; maxMessageBytes: number; }): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**Llamada** `await makeEfficientProposal(baseSource, resultSource, intent, limits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L900) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L328)

## makeEfficientProposalStatus

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientproposalstatus) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#makeefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Serializar un estado de cable retenido; la evidencia host-pending no puede ser enviada como un estado de propuesta.

~~~typescript
makeEfficientProposalStatus(snapshot: EfficientTransactionSnapshot, messageId: string, maxMessageBytes: number, inReplyTo?: string, diagnosticCode?: string): ByteSequence
~~~

**Llamada** `makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/efficient_transactions.ts#L192) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5564)

## makeFullProjectInventory

[EN](../../../../en/sdk/reference/typescript/exchange.md#makefullprojectinventory) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#makefullprojectinventory) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makefullprojectinventory)

**Cuándo usarla**　Enumera los archivos necesarios para entregar un proyecto.

**Qué se obtiene**　Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Autor de un inventario de intercambio efectivo de proyecto completo cerrado para un OSTFP fijo 5.4.

~~~typescript
makeFullProjectInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**Llamada** `await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**Devuelve** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L111) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L430)

## makeMusicalSnapshotInventory

[EN](../../../../en/sdk/reference/typescript/exchange.md#makemusicalsnapshotinventory) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#makemusicalsnapshotinventory) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makemusicalsnapshotinventory)

**Cuándo usarla**　Comparte la composición de una instantánea musical para generación o colaboración.

**Qué se obtiene**　Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Binde una snapshot 5.4 ya sin historia para una transacción de intercambio eficiente.

~~~typescript
makeMusicalSnapshotInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**Llamada** `await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**Devuelve** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L120) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

[EN](../../../../en/sdk/reference/typescript/exchange.md#readblobrange) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#readblobrange) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#readblobrange)

**Cuándo usarla**　Envía solo la parte necesaria de un recurso grande.

**Qué se obtiene**　Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Servir una gama de intercambios eficientes a través del resuelto autorizado del host.

~~~typescript
readBlobRange(source: Uint8Array, messageId: string, resolve: (request: ReturnType<typeof inspectEfficientBlobRequest>) => ByteSequence | null | Promise<ByteSequence | null>, limits: { readonly maxBlobBytes: number; readonly maxChunkBytes: number; readonly maxMessageBytes: number }): Promise<ByteSequence>
~~~

**Llamada** `await readBlobRange(source, messageId, resolve, limits)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L503) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L16)

## reconstructEfficientBlobRecipe

[EN](../../../../en/sdk/reference/typescript/exchange.md#reconstructefficientblobrecipe) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#reconstructefficientblobrecipe) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#reconstructefficientblobrecipe)

**Cuándo usarla**　Reconstruye un recurso recibido por fragmentos.

**Qué se obtiene**　Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Reconstruir los bajos de producción exactos de un standalone BlobRecipe y fuentes inmutables explicitamente suministradas.

~~~typescript
reconstructEfficientBlobRecipe(source: Uint8Array, maxRecipeBytes: number, maxOutputBytes: number, maxSegments: number, localBlobs: ReadonlyMap<string, ByteSequence>): Promise<ByteSequence>
~~~

**Llamada** `await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L834) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5844)

## resolveEfficientFragment

[EN](../../../../en/sdk/reference/typescript/exchange.md#resolveefficientfragment) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#resolveefficientfragment) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#resolveefficientfragment)

**Cuándo usarla**　Localiza los datos locales indicados en una solicitud de fragmento.

**Qué se obtiene**　Resuelve el selector para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Construir bajos de carga de fragmentos limitados de documentos locales explicitamente suministrados, verificados por identidad.

~~~typescript
resolveEfficientFragment(request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>, maxPayloadBytes: number): Promise<ByteSequence>
~~~

**Llamada** `await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L597) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5496)

## restoreEfficientBlobChunk

[EN](../../../../en/sdk/reference/typescript/exchange.md#restoreefficientblobchunk) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#restoreefficientblobchunk) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#restoreefficientblobchunk)

**Cuándo usarla**　Accede a los bytes de un fragmento transferido.

**Qué se obtiene**　Extrae los datos del fragmento recibido para reconstruir el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Restablecer un chunk conservado verificando su solicitud original y responder de nuevo.

~~~typescript
restoreEfficientBlobChunk(requestBytes: Uint8Array, replyBytes: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**Llamada** `await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)`

**Devuelve** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L422) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L25)

## saveEfficientCheckpoint

[EN](../../../../en/sdk/reference/typescript/exchange.md#saveefficientcheckpoint) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#saveefficientcheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#saveefficientcheckpoint)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Nunca repite una escritura después de un fracaso de transporte / almacenamiento incerto.

~~~typescript
saveEfficientCheckpoint(storage: EfficientCheckpointStorage, namespace: string, expectedRevision: string | undefined, bytes: ByteSequence, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**Llamada** `await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)`

**Devuelve** `Promise<EfficientCheckpointWrite>`

[Declaración](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5865)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/typescript/exchange.md#sqliteefficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#sqliteefficientcheckpointstorage)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~typescript
SqliteEfficientCheckpointStorage
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(path, maxBytes)` | — |
| `close()` | Se cierra la conexión con el archivo SQLite terminado. |
| `read(namespace)` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. |
| `replace(namespace, expectedRevision, data, operationId)` | Después de la revisión actual, se cambia el punto de verificación completo. Guarda al comprobar la revisión. Un identificador opcional registra un comprobante persistente en la misma transacción. |
| `readSaveReceipt(namespace, expectedRevision, data, operationId)` | Lee el comprobante original a partir de los bytes propuestos o de su identidad exacta conservada. |

[Declaración](../../../../../../sdk/typescript/storage/sqlite.mjs#L4) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

[EN](../../../../en/sdk/reference/typescript/exchange.md#verifyefficientfragmentvalues) · [JA](../../../../ja/sdk/reference/typescript/exchange.md#verifyefficientfragmentvalues) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#verifyefficientfragmentvalues)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Compare cada valor devuelto con su documento local exacto cuando se entrega ese documento.

~~~typescript
verifyEfficientFragmentValues(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>
~~~

**Llamada** `await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)`

**Devuelve** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L785) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5509)
