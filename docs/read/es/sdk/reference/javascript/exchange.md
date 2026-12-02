<a id="javascript--exchange-changes-and-persist-transactions"></a>
# JavaScript · Intercambiar cambios y guardar transacciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/exchange.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/exchange.md)



Intercambiar cambios y guardar transacciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [advanceEfficientProposalStatus](#advanceefficientproposalstatus) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [assembleEfficientBlob](#assembleefficientblob) | Reconstruye un recurso recibido por fragmentos. | Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción. |
| [checkEfficientProposalResources](#checkefficientproposalresources) | Comprueba que están disponibles los recursos necesarios para aceptar un cambio. | Coteja los recursos requeridos e identifica cuáles faltan. |
| [EfficientCommitHost](#efficientcommithost) | Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión. | Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas. |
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

[EN](../../../../en/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Mantenga el último estado consistente de la misma transacción y propuesta.

~~~js
advanceEfficientProposalStatus(previous, incoming)
~~~

**Devuelve** `ReturnType<typeof inspectEfficientProposalStatus>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5590)

## assembleEfficientBlob

[EN](../../../../en/sdk/reference/javascript/exchange.md#assembleefficientblob) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#assembleefficientblob) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#assembleefficientblob)

**Cuándo usarla**　Reconstruye un recurso recibido por fragmentos.

**Qué se obtiene**　Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Colocar piezas inspeccionadas sólo después de la cobertura exacta y la verificación del bloque completo.

~~~js
await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L430) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L26)

## checkEfficientProposalResources

[EN](../../../../en/sdk/reference/javascript/exchange.md#checkefficientproposalresources) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#checkefficientproposalresources) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#checkefficientproposalresources)

**Cuándo usarla**　Comprueba que están disponibles los recursos necesarios para aceptar un cambio.

**Qué se obtiene**　Coteja los recursos requeridos e identifica cuáles faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Verifique los recursos de la propuesta local y valida los miembros nativos exactos sin publicar o clasificar el estado.

~~~js
await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)
~~~

**Devuelve** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L340)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/javascript/exchange.md#efficientcommithost) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#efficientcommithost)

**Cuándo usarla**　Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.

**Qué se obtiene**　Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

In-memoria alojador de referencia para un proyecto y un alcance de llamador/servicio autenticado.

~~~js
EfficientCommitHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new EfficientCommitHost(initial, maxReceipts)` | — |
| `instance.current()` | Para determinar la diferencia, obtendrá el catálogo actual de los huéspedes. |
| `instance.recover(transactionId, proposalSha256, commitKey)` | Se debe revisar el registro de recepción de las solicitudes de confirmación previas y verificar la situación en que no se ha recibido la respuesta. Una recepción desaparecida tiene un resultado desconocido y no autoriza una retirada con una nueva llave. |
| `instance.checkpoint(transactions, maxBytes)` | Retire el registro actual como punto de verificación y conservarlo para reapertura. |
| `EfficientCommitHost.restore(source, maxBytes, maxReceipts, maxTransactions, namespace, active)` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. |
| `instance.commit(transactions, proposal, commitKey, hostCheck)` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. El control de host sincronizado debe reevaluar la autoridad y las dependencias actuales. |

[Declaración](../../../../../../sdk/typescript/src/efficient_commit.ts#L46) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/javascript/exchange.md#efficienttransactionstore) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#efficienttransactionstore)

**Cuándo usarla**　Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.

**Qué se obtiene**　Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Retención local para un nombre de llamador/servicio autenticado proporcionado por el anfitrión.

~~~js
EfficientTransactionStore
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new EfficientTransactionStore(maxTransactions, namespace)` | — |
| `instance.retain(proposal, preflight)` | Recuerda los resultados de las pruebas y los resultados de las pruebas previas para obtener el estado de uso para la consulta posterior. |
| `instance.query(transactionId, proposal)` | Examinar el estado actual de la transacción que responde a una propuesta o su diálogo. |
| `instance.queryDigest(transactionId, proposalSha256)` | Examinar el estado actual de la transacción que responde a una propuesta o su diálogo. |
| `instance.refresh(transactionId, preflight)` | Reiniciar la verificación previa y actualizar el estado de la transacción. |
| `instance.accept(transactionId, proposal)` | El anfitrión acepta las propuestas que confirman los permisos y el alcance de la redacción. Convocado por el anfitrión sólo después de su propio alcance, semántico y controles de autoridad. |
| `instance.end(transactionId, proposal, phase, reason)` | Encuentra el estado de fin de la transacción y las razones. |
| `instance.applyAccepted(transactionId, proposal, publish)` | Se refleja la propuesta aceptada en el tratamiento de sincronización de la parte anfitriona. Frontería de alojamiento: publicar un resultado preparado en memoria mientras la transacción retenida es todavía listo. |
| `instance.snapshots()` | Listar el estado de las transacciones que se mantienen. |
| `instance.checkpoint(maxBytes)` | Retire el registro actual como punto de verificación y conservarlo para reapertura. Exportar un punto de verificación de almacenamiento para este espacio de nombre asignado por host. |
| `EfficientTransactionStore.restore(source, maxBytes, maxTransactions, namespace)` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. Restablecer todos los registros o fallos sin devolver una tienda parcial. |

[Declaración](../../../../../../sdk/typescript/src/efficient_transactions.ts#L31) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectboundinventory) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectboundinventory) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectboundinventory)

**Cuándo usarla**　Coteja el inventario recibido con los archivos locales.

**Qué se obtiene**　Determina el alcance verificado al comparar el inventario con los materiales aportados.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un registro de BoundInventory y inspecte su cierre declarado del archivo.

~~~js
await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L186) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L435)

## inspectEfficientBlobChunk

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientblobchunk) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientblobchunk) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientblobchunk)

**Cuándo usarla**　Examina los fragmentos transferidos de un recurso.

**Qué se obtiene**　Lee la identidad y la posición de cada fragmento en el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una respuesta a una solicitud ya inspeccionada.

~~~js
await inspectEfficientBlobChunk(source, maxMessageBytes, request)
~~~

**Devuelve** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L404) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5786)

## inspectEfficientBlobRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientblobrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientblobrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientblobrequest)

**Cuándo usarla**　Consulta el intervalo de bytes de un recurso grande que necesita otro participante.

**Qué se obtiene**　Usa la solicitud Blob para determinar qué bytes enviar.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una solicitud limitada semiprevia sin obtener bajos.

~~~js
inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)
~~~

**Devuelve** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L392) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5783)

## inspectEfficientCommitRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest)

**Cuándo usarla**　Examina una solicitud de confirmación recibida por el anfitrión.

**Qué se obtiene**　Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una solicitud de compromiso sin aplicarla.

~~~js
inspectEfficientCommitRequest(source, maxMessageBytes)
~~~

**Devuelve** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5684)

## inspectEfficientCommitResult

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientcommitresult) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientcommitresult) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientcommitresult)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Correlación de un recibo con la transacción solicitada, la propuesta y el resultado exacto propuesto.

~~~js
inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)
~~~

**Devuelve** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5691)

## inspectEfficientFragmentRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest)

**Cuándo usarla**　Devuelve solo la parte de la partitura solicitada por otro participante.

**Qué se obtiene**　Identifica el destino y las condiciones de selección del fragmento.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar la síntesis y los límites del selector sin resolver documentos o entidades.

~~~js
inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L548) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5469)

## inspectEfficientFragmentResponse

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspecciona la cubierta de respuesta y los envueltos de inventario, manteniendo el envuelto original.

~~~js
inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L711) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5491)

## inspectEfficientInventoryRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest)

**Cuándo usarla**　Lee la solicitud de inventario de un colaborador.

**Qué se obtiene**　Examina qué se solicitó para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una solicitud de inventario limitada y mantener los bajetas de la solicitud original.

~~~js
inspectEfficientInventoryRequest(source, maxByteLength)
~~~

**Devuelve** `EfficientInventoryRequest`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L68) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse)

**Cuándo usarla**　Consulta qué abarca un inventario de proyecto recibido.

**Qué se obtiene**　Lee los destinos de transferencia declarados antes de obtener los recursos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una publicación de inventario mientras se mantiene el completo envelope bytes.

~~~js
await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)
~~~

**Devuelve** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L196) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5462)

## inspectEfficientProposal

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientproposal) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientproposal) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientproposal)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar un mensaje propuesto sin rastrear o aplicar su propuesta.

~~~js
await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L944) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L333)

## inspectEfficientProposalStatus

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccione el estado de un cable sin cambiar la vista retenida del llamador.

~~~js
inspectEfficientProposalStatus(source, maxMessageBytes)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5587)

## inspectEfficientTransactionRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest)

**Cuándo usarla**　Consulta el estado de una transacción de edición anterior.

**Qué se obtiene**　Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una solicitud de lectura o descarga sin cambiar la tienda de transacciones.

~~~js
inspectEfficientTransactionRequest(source, maxMessageBytes, operation)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5574)

## makeEfficientBlobChunk

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientblobchunk) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientblobchunk) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientblobchunk)

**Cuándo usarla**　Envía solo la parte necesaria de un recurso grande.

**Qué se obtiene**　Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Autor de una respuesta local blobChunk desde un blob exacto, suministrado por el llamador.

~~~js
await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L523) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientcommitresult) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientcommitresult) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientcommitresult)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Serializar y validar un resultado explicitamente suministrado; no aplica la solicitud.

~~~js
makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5689)

## makeEfficientProposal

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientproposal) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientproposal) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientproposal)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Bind declaró que escribe espadas a dos snapshots musicales fijos completos de 5.4.

~~~js
await makeEfficientProposal(baseSource, resultSource, intent, limits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L900) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L325)

## makeEfficientProposalStatus

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientproposalstatus) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Serializar un estado de cable retenido; la evidencia host-pending no puede ser enviada como un estado de propuesta.

~~~js
makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/typescript/src/efficient_transactions.ts#L192) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5550)

## makeFullProjectInventory

[EN](../../../../en/sdk/reference/javascript/exchange.md#makefullprojectinventory) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makefullprojectinventory) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makefullprojectinventory)

**Cuándo usarla**　Enumera los archivos necesarios para entregar un proyecto.

**Qué se obtiene**　Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Autor de un inventario de intercambio efectivo de proyecto completo cerrado para un OSTFP fijo 5.4.

~~~js
await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**Devuelve** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L111) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L427)

## makeMusicalSnapshotInventory

[EN](../../../../en/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory)

**Cuándo usarla**　Comparte la composición de una instantánea musical para generación o colaboración.

**Qué se obtiene**　Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Binde una snapshot 5.4 ya sin historia para una transacción de intercambio eficiente.

~~~js
await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**Devuelve** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L120) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

[EN](../../../../en/sdk/reference/javascript/exchange.md#readblobrange) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#readblobrange) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#readblobrange)

**Cuándo usarla**　Envía solo la parte necesaria de un recurso grande.

**Qué se obtiene**　Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Servir una gama de intercambios eficientes a través del resuelto autorizado del host.

~~~js
await readBlobRange(source, messageId, resolve, limits)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L503) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L16)

## reconstructEfficientBlobRecipe

[EN](../../../../en/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe)

**Cuándo usarla**　Reconstruye un recurso recibido por fragmentos.

**Qué se obtiene**　Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Reconstruir los bajos de producción exactos de un standalone BlobRecipe y fuentes inmutables explicitamente suministradas.

~~~js
await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L834) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5830)

## resolveEfficientFragment

[EN](../../../../en/sdk/reference/javascript/exchange.md#resolveefficientfragment) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#resolveefficientfragment) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#resolveefficientfragment)

**Cuándo usarla**　Localiza los datos locales indicados en una solicitud de fragmento.

**Qué se obtiene**　Resuelve el selector para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Construir bajos de carga de fragmentos limitados de documentos locales explicitamente suministrados, verificados por identidad.

~~~js
await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L597) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5482)

## restoreEfficientBlobChunk

[EN](../../../../en/sdk/reference/javascript/exchange.md#restoreefficientblobchunk) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#restoreefficientblobchunk) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#restoreefficientblobchunk)

**Cuándo usarla**　Accede a los bytes de un fragmento transferido.

**Qué se obtiene**　Extrae los datos del fragmento recibido para reconstruir el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Restablecer un chunk conservado verificando su solicitud original y responder de nuevo.

~~~js
await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)
~~~

**Devuelve** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L422) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L25)

## saveEfficientCheckpoint

[EN](../../../../en/sdk/reference/javascript/exchange.md#saveefficientcheckpoint) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#saveefficientcheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#saveefficientcheckpoint)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Nunca repite una escritura después de un fracaso de transporte / almacenamiento incerto.

~~~js
await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)
~~~

**Devuelve** `Promise<EfficientCheckpointWrite>`

[Declaración](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5851)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~js
SqliteEfficientCheckpointStorage
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new SqliteEfficientCheckpointStorage(path, maxBytes)` | — |
| `instance.close()` | Se cierra la conexión con el archivo SQLite terminado. |
| `instance.read(namespace)` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. |
| `instance.replace(namespace, expectedRevision, data, operationId)` | Después de la revisión actual, se cambia el punto de verificación completo. Guarda al comprobar la revisión. Un identificador opcional registra un comprobante persistente en la misma transacción. |
| `instance.readSaveReceipt(namespace, expectedRevision, data, operationId)` | Lee el comprobante original a partir de los bytes propuestos o de su identidad exacta conservada. |

[Declaración](../../../../../../sdk/typescript/storage/sqlite.mjs#L4) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

[EN](../../../../en/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Compare cada valor devuelto con su documento local exacto cuando se entrega ese documento.

~~~js
await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)
~~~

**Devuelve** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[Declaración](../../../../../../sdk/typescript/src/efficient_exchange.ts#L785) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5495)
