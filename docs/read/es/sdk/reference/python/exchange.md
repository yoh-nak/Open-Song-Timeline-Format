<a id="python--exchange-changes-and-persist-transactions"></a>
# Python · Intercambiar cambios y guardar transacciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/exchange.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/exchange.md)



Intercambiar cambios y guardar transacciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [advance_efficient_proposal_status](#advance_efficient_proposal_status) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [assemble_efficient_blob](#assemble_efficient_blob) | Reconstruye un recurso recibido por fragmentos. | Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción. |
| [BoundInventoryInspection](#boundinventoryinspection) | Coteja el inventario recibido con los archivos locales. | Determina el alcance verificado al comparar el inventario con los materiales aportados. |
| [check_efficient_proposal_resources](#check_efficient_proposal_resources) | Comprueba que están disponibles los recursos necesarios para aceptar un cambio. | Coteja los recursos requeridos e identifica cuáles faltan. |
| [EfficientBlobChunk](#efficientblobchunk) | Examina los fragmentos transferidos de un recurso. | Lee la identidad y la posición de cada fragmento en el recurso. |
| [EfficientBlobRequest](#efficientblobrequest) | Consulta el intervalo de bytes de un recurso grande que necesita otro participante. | Usa la solicitud Blob para determinar qué bytes enviar. |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [EfficientCommitHost](#efficientcommithost) | Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión. | Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas. |
| [EfficientCommitReceipt](#efficientcommitreceipt) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [EfficientCommitRequest](#efficientcommitrequest) | Examina una solicitud de confirmación recibida por el anfitrión. | Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual. |
| [EfficientCommitResult](#efficientcommitresult) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [EfficientFragmentRequest](#efficientfragmentrequest) | Devuelve solo la parte de la partitura solicitada por otro participante. | Identifica el destino y las condiciones de selección del fragmento. |
| [EfficientFragmentResponse](#efficientfragmentresponse) | Comprueba la respuesta de un fragmento antes de usarlo. | Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores. |
| [EfficientInventoryRequest](#efficientinventoryrequest) | Lee la solicitud de inventario de un colaborador. | Examina qué se solicitó para preparar la respuesta. |
| [EfficientProposalInspection](#efficientproposalinspection) | Intercambia propuestas de edición de la canción con un colaborador. | Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas. |
| [EfficientProposalResources](#efficientproposalresources) | Comprueba que están disponibles los recursos necesarios para aceptar un cambio. | Coteja los recursos requeridos e identifica cuáles faltan. |
| [EfficientProposalStatus](#efficientproposalstatus) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [EfficientStatusDiagnostic](#efficientstatusdiagnostic) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [EfficientTransactionRequest](#efficienttransactionrequest) | Consulta el estado de una transacción de edición anterior. | Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado. |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | Consulta el estado de una transacción de edición anterior. | Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado. |
| [EfficientTransactionStore](#efficienttransactionstore) | Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión. | Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas. |
| [FragmentSelector](#fragmentselector) | Devuelve solo la parte de la partitura solicitada por otro participante. | Identifica el destino y las condiciones de selección del fragmento. |
| [FullProjectInventory](#fullprojectinventory) | Enumera los archivos necesarios para entregar un proyecto. | Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario. |
| [inspect_bound_inventory](#inspect_bound_inventory) | Coteja el inventario recibido con los archivos locales. | Determina el alcance verificado al comparar el inventario con los materiales aportados. |
| [inspect_efficient_blob_chunk](#inspect_efficient_blob_chunk) | Examina los fragmentos transferidos de un recurso. | Lee la identidad y la posición de cada fragmento en el recurso. |
| [inspect_efficient_blob_request](#inspect_efficient_blob_request) | Consulta el intervalo de bytes de un recurso grande que necesita otro participante. | Usa la solicitud Blob para determinar qué bytes enviar. |
| [inspect_efficient_commit_request](#inspect_efficient_commit_request) | Examina una solicitud de confirmación recibida por el anfitrión. | Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual. |
| [inspect_efficient_commit_result](#inspect_efficient_commit_result) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [inspect_efficient_fragment_request](#inspect_efficient_fragment_request) | Devuelve solo la parte de la partitura solicitada por otro participante. | Identifica el destino y las condiciones de selección del fragmento. |
| [inspect_efficient_fragment_response](#inspect_efficient_fragment_response) | Comprueba la respuesta de un fragmento antes de usarlo. | Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores. |
| [inspect_efficient_inventory_request](#inspect_efficient_inventory_request) | Lee la solicitud de inventario de un colaborador. | Examina qué se solicitó para preparar la respuesta. |
| [inspect_efficient_inventory_response](#inspect_efficient_inventory_response) | Consulta qué abarca un inventario de proyecto recibido. | Lee los destinos de transferencia declarados antes de obtener los recursos. |
| [inspect_efficient_proposal](#inspect_efficient_proposal) | Intercambia propuestas de edición de la canción con un colaborador. | Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas. |
| [inspect_efficient_proposal_status](#inspect_efficient_proposal_status) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [inspect_efficient_transaction_request](#inspect_efficient_transaction_request) | Consulta el estado de una transacción de edición anterior. | Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado. |
| [InventoryBindingEvidence](#inventorybindingevidence) | Coteja el inventario recibido con los archivos locales. | Determina el alcance verificado al comparar el inventario con los materiales aportados. |
| [InventoryMember](#inventorymember) | Decide qué recursos adquirir para una transferencia. | Consulta las identidades y la disponibilidad de los miembros para seleccionar los que faltan. |
| [InventoryMemberAvailability](#inventorymemberavailability) | Decide qué recursos adquirir para una transferencia. | Consulta las identidades y la disponibilidad de los miembros para seleccionar los que faltan. |
| [make_efficient_blob_chunk](#make_efficient_blob_chunk) | Envía solo la parte necesaria de un recurso grande. | Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos. |
| [make_efficient_commit_result](#make_efficient_commit_result) | Devuelve el resultado de una solicitud de confirmación de edición. | Crea o lee una respuesta con el resultado de la confirmación y su comprobante. |
| [make_efficient_proposal](#make_efficient_proposal) | Intercambia propuestas de edición de la canción con un colaborador. | Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas. |
| [make_efficient_proposal_status](#make_efficient_proposal_status) | Registra el estado de una propuesta de edición y comunícalo a otro participante. | Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas. |
| [make_full_project_inventory](#make_full_project_inventory) | Enumera los archivos necesarios para entregar un proyecto. | Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario. |
| [make_musical_snapshot_inventory](#make_musical_snapshot_inventory) | Comparte la composición de una instantánea musical para generación o colaboración. | Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos. |
| [ProjectTransferInventory](#projecttransferinventory) | Comparte la composición de una instantánea musical para generación o colaboración. | Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos. |
| [read_blob_range](#read_blob_range) | Envía solo la parte necesaria de un recurso grande. | Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos. |
| [reconstruct_efficient_blob_recipe](#reconstruct_efficient_blob_recipe) | Reconstruye un recurso recibido por fragmentos. | Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción. |
| [resolve_efficient_fragment](#resolve_efficient_fragment) | Localiza los datos locales indicados en una solicitud de fragmento. | Resuelve el selector para preparar la respuesta. |
| [restore_efficient_blob_chunk](#restore_efficient_blob_chunk) | Accede a los bytes de un fragmento transferido. | Extrae los datos del fragmento recibido para reconstruir el recurso. |
| [save_efficient_checkpoint](#save_efficient_checkpoint) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | Reanuda una transacción de edición interrumpida. | Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible. |
| [verify_efficient_fragment_values](#verify_efficient_fragment_values) | Comprueba la respuesta de un fragmento antes de usarlo. | Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores. |

## advance_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [JA](../../../../ja/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#advance_efficient_proposal_status)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Mantenga el último estado consistente para la misma transacción y propuesta.

~~~python
advance_efficient_proposal_status(previous: EfficientProposalStatus, incoming: EfficientProposalStatus) -> EfficientProposalStatus
~~~

**Llamada** `advance_efficient_proposal_status(previous, incoming)`

**Devuelve** `EfficientProposalStatus`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## assemble_efficient_blob

[EN](../../../../en/sdk/reference/python/exchange.md#assemble_efficient_blob) · [JA](../../../../ja/sdk/reference/python/exchange.md#assemble_efficient_blob) · [ZH](../../../../zh/sdk/reference/python/exchange.md#assemble_efficient_blob)

**Cuándo usarla**　Reconstruye un recurso recibido por fragmentos.

**Qué se obtiene**　Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Colocar piezas inspeccionadas sólo después de la cobertura exacta y la verificación del bloque completo.

~~~python
assemble_efficient_blob(blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...], max_blob_bytes: int, max_chunks: int) -> ByteSequence
~~~

**Llamada** `assemble_efficient_blob(blob, chunks, max_blob_bytes, max_chunks)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-pair.py#L25)

## BoundInventoryInspection

[EN](../../../../en/sdk/reference/python/exchange.md#boundinventoryinspection) · [JA](../../../../ja/sdk/reference/python/exchange.md#boundinventoryinspection) · [ZH](../../../../zh/sdk/reference/python/exchange.md#boundinventoryinspection)

**Cuándo usarla**　Coteja el inventario recibido con los archivos locales.

**Qué se obtiene**　Determina el alcance verificado al comparar el inventario con los materiales aportados.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
BoundInventoryInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `inventory_bytes: ByteSequence` | — |
| `inventory_identity: ArtifactIdentity` | — |
| `project_id: str` | — |
| `kind: str` | — |
| `members: tuple[InventoryMember, ...]` | — |
| `availability: tuple[InventoryMemberAvailability, ...]` | — |
| `binding_evidence: tuple[InventoryBindingEvidence, ...]` | — |
| `message_id: str \| None` | — |
| `in_reply_to: str \| None` | — |

**Usado por** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) · [inspect_bound_inventory](exchange.md#inspect_bound_inventory) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) · [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129)

## check_efficient_proposal_resources

[EN](../../../../en/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [JA](../../../../ja/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [ZH](../../../../zh/sdk/reference/python/exchange.md#check_efficient_proposal_resources)

**Cuándo usarla**　Comprueba que están disponibles los recursos necesarios para aceptar un cambio.

**Qué se obtiene**　Coteja los recursos requeridos e identifica cuáles faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Verifique los recursos locales y los miembros nativos sin publicar ni estancar el estado.

~~~python
check_efficient_proposal_resources(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection], local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits) -> EfficientProposalResources
~~~

**Llamada** `check_efficient_proposal_resources(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_blobs, limits)`

**Devuelve** `EfficientProposalResources`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L342)

## EfficientBlobChunk

[EN](../../../../en/sdk/reference/python/exchange.md#efficientblobchunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientblobchunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientblobchunk)

**Cuándo usarla**　Examina los fragmentos transferidos de un recurso.

**Qué se obtiene**　Lee la identidad y la posición de cada fragmento en el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientBlobChunk
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `chunk_sha256: str` | — |
| `chunk: ByteSequence` | — |

**Usado por** [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452)

## EfficientBlobRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientblobrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientblobrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientblobrequest)

**Cuándo usarla**　Consulta el intervalo de bytes de un recurso grande que necesita otro participante.

**Qué se obtiene**　Usa la solicitud Blob para determinar qué bytes enviar.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientBlobRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `blob: ArtifactIdentity` | — |
| `offset: int` | — |
| `byte_length: int` | — |

**Usado por** [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) · [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) · [read_blob_range](exchange.md#read_blob_range)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442)

## EfficientCheckpointRecord

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointrecord)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientCheckpointRecord
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: str` | — |
| `bytes: ByteSequence` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10)

## EfficientCheckpointStorage

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointstorage)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientCheckpointStorage
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence) -> EfficientCheckpointWrite` | Después de la revisión actual, se cambia el punto de verificación completo. Compare de forma atómica la revisión y sustituye duradero el punto de control completo. |

**Usado por** [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) · [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointwrite)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientCheckpointWrite
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `state: Literal['saved', 'conflict', 'unknown']` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |

**Usado por** [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) · [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommithost) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommithost)

**Cuándo usarla**　Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.

**Qué se obtiene**　Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

In-memoria alojador de referencia para un proyecto y alcance de llamador/servicio autenticado.

~~~python
EfficientCommitHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None` | — |
| `current(self) -> BoundInventoryInspection` | Para determinar la diferencia, obtendrá el catálogo actual de los huéspedes. |
| `recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt` | Se debe revisar el registro de recepción de las solicitudes de confirmación previas y verificar la situación en que no se ha recibido la respuesta. La ausencia es desconocida y no autoriza un retiro con una nueva llave. |
| `checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence` | Retire el registro actual como punto de verificación y conservarlo para reapertura. |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_receipts: int, max_transactions: int, namespace: str, active: BoundInventoryInspection) -> tuple['EfficientCommitHost', EfficientTransactionStore]` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. |
| `commit(self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str, host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool]) -> EfficientCommitReceipt` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. El control de host sincronizado debe reevaluar la autoridad y las dependencias actuales. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitreceipt) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitreceipt) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitreceipt)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientCommitReceipt
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `commit_key: str` | — |
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostic: CommitDiagnostic \| Literal['outcome-unknown'] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18)

## EfficientCommitRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitrequest)

**Cuándo usarla**　Examina una solicitud de confirmación recibida por el anfitrión.

**Qué se obtiene**　Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientCommitRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `idempotency_key: str` | — |

**Usado por** [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) · [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) · [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608)

## EfficientCommitResult

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitresult) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitresult) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitresult)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientCommitResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**Usado por** [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618)

## EfficientFragmentRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientfragmentrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientfragmentrequest)

**Cuándo usarla**　Devuelve solo la parte de la partitura solicitada por otro participante.

**Qué se obtiene**　Identifica el destino y las condiciones de selección del fragmento.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientFragmentRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `inventory: ArtifactIdentity` | — |
| `max_bytes: int` | — |
| `include_declared_dependencies: bool` | — |
| `selectors: tuple[FragmentSelector, ...]` | — |

**Usado por** [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633)

## EfficientFragmentResponse

[EN](../../../../en/sdk/reference/python/exchange.md#efficientfragmentresponse) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientfragmentresponse)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientFragmentResponse
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `entry_count: int` | — |
| `omission_count: int` | — |
| `selection_complete: bool` | — |
| `reported_dependency_closure: str` | — |

**Usado por** [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803)

## EfficientInventoryRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientinventoryrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientinventoryrequest)

**Cuándo usarla**　Lee la solicitud de inventario de un colaborador.

**Qué se obtiene**　Examina qué se solicitó para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientInventoryRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `project_id: str` | — |
| `inventory_sha256: str \| None` | — |
| `limits: Mapping[str, int]` | — |

**Usado por** [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31)

## EfficientProposalInspection

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalinspection) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalinspection) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalinspection)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientProposalInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `idempotency_key: str` | — |
| `proposal_id: str` | — |
| `proposal_bytes: ByteSequence` | — |
| `proposal_identity: ArtifactIdentity` | — |
| `base_inventory_present: bool` | — |
| `result_inventory_present: bool` | — |
| `recipe_outputs_checked: bool` | — |
| `member_changes_checked: bool` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |
| `base_inventory: BoundInventoryInspection \| None` | — |
| `result_inventory: BoundInventoryInspection \| None` | — |

**Usado por** [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) · [make_efficient_proposal](exchange.md#make_efficient_proposal)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034)

## EfficientProposalResources

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalresources) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalresources) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalresources)

**Cuándo usarla**　Comprueba que están disponibles los recursos necesarios para aceptar un cambio.

**Qué se obtiene**　Coteja los recursos requeridos e identifica cuáles faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientProposalResources
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `proposal_identity: ArtifactIdentity` | — |
| `state: Literal['waiting-resources', 'local-checks-passed']` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |

**Usado por** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399)

## EfficientProposalStatus

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalstatus) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalstatus) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalstatus)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientProposalStatus
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `sequence: int` | — |
| `state: str` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**Usado por** [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) · [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532)

## EfficientStatusDiagnostic

[EN](../../../../en/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientstatusdiagnostic)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientStatusDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `path: str \| None` | — |
| `pointer: str \| None` | — |

**Usado por** [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524)

## EfficientTransactionRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionrequest)

**Cuándo usarla**　Consulta el estado de una transacción de edición anterior.

**Qué se obtiene**　Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientTransactionRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `operation: Literal['statusRequest', 'discard']` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |

**Usado por** [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493)

## EfficientTransactionSnapshot

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionsnapshot)

**Cuándo usarla**　Consulta el estado de una transacción de edición anterior.

**Qué se obtiene**　Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
EfficientTransactionSnapshot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `transaction_id: str` | — |
| `proposal: ArtifactIdentity` | — |
| `sequence: int` | — |
| `phase: Phase` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `reason: str \| None` | — |

**Usado por** [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionstore) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionstore)

**Cuándo usarla**　Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.

**Qué se obtiene**　Conserva las transacciones y sus resultados para gestionar solicitudes reenviadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Retención en memoria para un nombre de llamador/servicio autenticado.

~~~python
EfficientTransactionStore
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, max_transactions: int, namespace: str \| None=None) -> None` | — |
| `retain(self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | Recuerda los resultados de las pruebas y los resultados de las pruebas previas para obtener el estado de uso para la consulta posterior. |
| `query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | Examinar el estado actual de la transacción que responde a una propuesta o su diálogo. |
| `query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot` | Examinar el estado actual de la transacción que responde a una propuesta o su diálogo. |
| `refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | Reiniciar la verificación previa y actualizar el estado de la transacción. |
| `accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | El anfitrión acepta las propuestas que confirman los permisos y el alcance de la redacción. Host-sólo transición después de controles independientes, semánticos y de autoridad. |
| `end(self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str) -> EfficientTransactionSnapshot` | Encuentra el estado de fin de la transacción y las razones. |
| `apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool` | Se refleja la propuesta aceptada en el tratamiento de sincronización de la parte anfitriona. Host límite para la publicación sincronizada en memoria de un resultado aceptado. |
| `snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]` | Listar el estado de las transacciones que se mantienen. |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | Retire el registro actual como punto de verificación y conservarlo para reapertura. Exportar un punto de verificación de almacenamiento para este espacio de nombre asignado por host. |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_transactions: int, namespace: str) -> 'EfficientTransactionStore'` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. Restablecer todos los registros o fallos sin devolver una tienda parcial. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## FragmentSelector

[EN](../../../../en/sdk/reference/python/exchange.md#fragmentselector) · [JA](../../../../ja/sdk/reference/python/exchange.md#fragmentselector) · [ZH](../../../../zh/sdk/reference/python/exchange.md#fragmentselector)

**Cuándo usarla**　Devuelve solo la parte de la partitura solicitada por otro participante.

**Qué se obtiene**　Identifica el destino y las condiciones de selección del fragmento.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
FragmentSelector
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `purpose: str` | — |
| `entity: Mapping[str, str] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624)

## FullProjectInventory

[EN](../../../../en/sdk/reference/python/exchange.md#fullprojectinventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#fullprojectinventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#fullprojectinventory)

**Cuándo usarla**　Enumera los archivos necesarios para entregar un proyecto.

**Qué se obtiene**　Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Un traslado de proyecto completo con su paquete original.

~~~python
FullProjectInventory
~~~

**Usado por** [make_full_project_inventory](exchange.md#make_full_project_inventory)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168)

## inspect_bound_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_bound_inventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_bound_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_bound_inventory)

**Cuándo usarla**　Coteja el inventario recibido con los archivos locales.

**Qué se obtiene**　Determina el alcance verificado al comparar el inventario con los materiales aportados.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un registro de BoundInventory y inspecte su cierre declarado del archivo.

~~~python
inspect_bound_inventory(source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**Llamada** `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes, local_members)`

**Devuelve** `BoundInventoryInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4173)

## inspect_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk)

**Cuándo usarla**　Examina los fragmentos transferidos de un recurso.

**Qué se obtiene**　Lee la identidad y la posición de cada fragmento en el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una respuesta a una solicitud ya inspeccionada.

~~~python
inspect_efficient_blob_chunk(source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest) -> EfficientBlobChunk
~~~

**Llamada** `inspect_efficient_blob_chunk(source, max_message_bytes, request)`

**Devuelve** `EfficientBlobChunk`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4321)

## inspect_efficient_blob_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_blob_request)

**Cuándo usarla**　Consulta el intervalo de bytes de un recurso grande que necesita otro participante.

**Qué se obtiene**　Usa la solicitud Blob para determinar qué bytes enviar.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una solicitud limitada semiprevia sin obtener bajos.

~~~python
inspect_efficient_blob_request(source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobRequest
~~~

**Llamada** `inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)`

**Devuelve** `EfficientBlobRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4317)

## inspect_efficient_commit_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_commit_request)

**Cuándo usarla**　Examina una solicitud de confirmación recibida por el anfitrión.

**Qué se obtiene**　Lee el destino y las condiciones solicitadas antes de cotejarlos con el estado actual.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una solicitud de compromiso sin aplicarla.

~~~python
inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest
~~~

**Llamada** `inspect_efficient_commit_request(source, max_message_bytes)`

**Devuelve** `EfficientCommitRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_commit_result

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_commit_result)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Correlación de un recibo con la transacción solicitada, la propuesta y el resultado exacto propuesto.

~~~python
inspect_efficient_commit_result(source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str) -> EfficientCommitResult
~~~

**Llamada** `inspect_efficient_commit_result(source, max_message_bytes, request, expected_result_sha256)`

**Devuelve** `EfficientCommitResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## inspect_efficient_fragment_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_fragment_request)

**Cuándo usarla**　Devuelve solo la parte de la partitura solicitada por otro participante.

**Qué se obtiene**　Identifica el destino y las condiciones de selección del fragmento.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar la síntesis y los límites del selector sin resolver documentos o entidades.

~~~python
inspect_efficient_fragment_request(source: bytes | bytearray, max_message_bytes: int, max_selectors: int) -> EfficientFragmentRequest
~~~

**Llamada** `inspect_efficient_fragment_request(source, max_message_bytes, max_selectors)`

**Devuelve** `EfficientFragmentRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4061)

## inspect_efficient_fragment_response

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_fragment_response)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspecciona la cubierta de respuesta y los envueltos de inventario, manteniendo el envuelto original.

~~~python
inspect_efficient_fragment_response(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection) -> EfficientFragmentResponse
~~~

**Llamada** `inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)`

**Devuelve** `EfficientFragmentResponse`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4079)

## inspect_efficient_inventory_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_inventory_request)

**Cuándo usarla**　Lee la solicitud de inventario de un colaborador.

**Qué se obtiene**　Examina qué se solicitó para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar una solicitud de inventario limitada y preservar sus bajetas de entrada exactas.

~~~python
inspect_efficient_inventory_request(source: bytes | bytearray, max_byte_length: int) -> EfficientInventoryRequest
~~~

**Llamada** `inspect_efficient_inventory_request(source, max_byte_length)`

**Devuelve** `EfficientInventoryRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_inventory_response

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_inventory_response)

**Cuándo usarla**　Consulta qué abarca un inventario de proyecto recibido.

**Qué se obtiene**　Lee los destinos de transferencia declarados antes de obtener los recursos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspecciona una publicación de inventario y mantiene el completo envelope bytes.

~~~python
inspect_efficient_inventory_response(source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**Llamada** `inspect_efficient_inventory_response(source, max_message_bytes, max_inventory_bytes, local_members)`

**Devuelve** `BoundInventoryInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4054)

## inspect_efficient_proposal

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_proposal)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspectar un mensaje propuesto sin rastrear o aplicar su propuesta.

~~~python
inspect_efficient_proposal(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection]=(), local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None=None) -> EfficientProposalInspection
~~~

**Llamada** `inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_documents)`

**Devuelve** `EfficientProposalInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L337)

## inspect_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_proposal_status)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar el estado de un cable sin cambiar la vista retenida del llamador.

~~~python
inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus
~~~

**Llamada** `inspect_efficient_proposal_status(source, max_message_bytes)`

**Devuelve** `EfficientProposalStatus`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_transaction_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_transaction_request)

**Cuándo usarla**　Consulta el estado de una transacción de edición anterior.

**Qué se obtiene**　Devuelve el estado de la transacción indicada mediante la solicitud y la instantánea de estado.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspeccionar una solicitud de lectura o descarga sin cambiar la tienda de transacciones.

~~~python
inspect_efficient_transaction_request(source: bytes | bytearray, max_message_bytes: int, operation: Literal['statusRequest', 'discard']) -> EfficientTransactionRequest
~~~

**Llamada** `inspect_efficient_transaction_request(source, max_message_bytes, operation)`

**Devuelve** `EfficientTransactionRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## InventoryBindingEvidence

[EN](../../../../en/sdk/reference/python/exchange.md#inventorybindingevidence) · [JA](../../../../ja/sdk/reference/python/exchange.md#inventorybindingevidence) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorybindingevidence)

**Cuándo usarla**　Coteja el inventario recibido con los archivos locales.

**Qué se obtiene**　Determina el alcance verificado al comparar el inventario con los materiales aportados.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
InventoryBindingEvidence
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `asset_id: str` | — |
| `status: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120)

## InventoryMember

[EN](../../../../en/sdk/reference/python/exchange.md#inventorymember) · [JA](../../../../ja/sdk/reference/python/exchange.md#inventorymember) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorymember)

**Cuándo usarla**　Decide qué recursos adquirir para una transferencia.

**Qué se obtiene**　Consulta las identidades y la disponibilidad de los miembros para seleccionar los que faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
InventoryMember
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `path: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |
| `media_type: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103)

## InventoryMemberAvailability

[EN](../../../../en/sdk/reference/python/exchange.md#inventorymemberavailability) · [JA](../../../../ja/sdk/reference/python/exchange.md#inventorymemberavailability) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorymemberavailability)

**Cuándo usarla**　Decide qué recursos adquirir para una transferencia.

**Qué se obtiene**　Consulta las identidades y la disponibilidad de los miembros para seleccionar los que faltan.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Verifique un registro de BoundInventory independiente y inspecte su cierre declarado del archivo.

~~~python
InventoryMemberAvailability
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `path: str` | — |
| `status: InventoryMemberStatus` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114)

## make_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_blob_chunk)

**Cuándo usarla**　Envía solo la parte necesaria de un recurso grande.

**Qué se obtiene**　Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Autor de una respuesta local blobChunk desde un blob exacto, suministrado por el llamador.

~~~python
make_efficient_blob_chunk(request: EfficientBlobRequest, original: ByteSequence, message_id: str, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**Llamada** `make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_efficient_commit_result

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_commit_result) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_commit_result) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_commit_result)

**Cuándo usarla**　Devuelve el resultado de una solicitud de confirmación de edición.

**Qué se obtiene**　Crea o lee una respuesta con el resultado de la confirmación y su comprobante.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Serializar y validar un resultado explicitamente suministrado sin aplicar la solicitud.

~~~python
make_efficient_commit_result(request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str, outcome: Literal['applied', 'not-applied', 'unknown'], diagnostics: tuple[EfficientStatusDiagnostic, ...]=(), result_inventory_sha256: str | None=None) -> ByteSequence
~~~

**Llamada** `make_efficient_commit_result(request, message_id, max_message_bytes, expected_result_sha256, outcome, diagnostics, result_inventory_sha256)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## make_efficient_proposal

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_proposal) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_proposal) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_proposal)

**Cuándo usarla**　Intercambia propuestas de edición de la canción con un colaborador.

**Qué se obtiene**　Crea la propuesta al enviarla y examina su destino y sus cambios al recibirla. El anfitrión confirma las ediciones aceptadas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Bind explicit write scaps to two closed 5.4 snapshots y autor una propuesta de mensaje.

~~~python
make_efficient_proposal(base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *, max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int) -> EfficientProposalInspection
~~~

**Llamada** `make_efficient_proposal(base_source, result_source, intent, limits, max_proposal_bytes=max_proposal_bytes, max_inventory_bytes=max_inventory_bytes, max_record_bytes=max_record_bytes, max_message_bytes=max_message_bytes)`

**Devuelve** `EfficientProposalInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L329)

## make_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_proposal_status)

**Cuándo usarla**　Registra el estado de una propuesta de edición y comunícalo a otro participante.

**Qué se obtiene**　Inicializa el estado, registra una transición o examina el estado recibido. Los diagnósticos señalan los problemas.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Serializar un estado de cable, excluyendo la evidencia de host-pending local.

~~~python
make_efficient_proposal_status(snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int, in_reply_to: str | None=None, diagnostic_code: str | None=None) -> ByteSequence
~~~

**Llamada** `make_efficient_proposal_status(snapshot, message_id, max_message_bytes, in_reply_to, diagnostic_code)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_full_project_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#make_full_project_inventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_full_project_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_full_project_inventory)

**Cuándo usarla**　Enumera los archivos necesarios para entregar un proyecto.

**Qué se obtiene**　Prepara el inventario del paquete completo y compáralo con lo que ya tiene el destinatario.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Autor de un inventario de intercambio efectivo de proyecto completo cerrado para un OSTFP fijo 5.4.

~~~python
make_full_project_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> FullProjectInventory
~~~

**Llamada** `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**Devuelve** `FullProjectInventory`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4160)

## make_musical_snapshot_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_musical_snapshot_inventory)

**Cuándo usarla**　Comparte la composición de una instantánea musical para generación o colaboración.

**Qué se obtiene**　Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Binde una snapshot 5.4 ya sin historia para una transacción de intercambio eficiente.

~~~python
make_musical_snapshot_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> ProjectTransferInventory
~~~

**Llamada** `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**Devuelve** `ProjectTransferInventory`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4111)

## ProjectTransferInventory

[EN](../../../../en/sdk/reference/python/exchange.md#projecttransferinventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#projecttransferinventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#projecttransferinventory)

**Cuándo usarla**　Comparte la composición de una instantánea musical para generación o colaboración.

**Qué se obtiene**　Crea un inventario de transferencia para el alcance seleccionado. La instantánea musical y el proyecto completo tienen alcances distintos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
ProjectTransferInventory
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: OstfpInspection` | — |
| `inventory: BoundInventoryInspection` | — |

**Usado por** [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162)

## read_blob_range

[EN](../../../../en/sdk/reference/python/exchange.md#read_blob_range) · [JA](../../../../ja/sdk/reference/python/exchange.md#read_blob_range) · [ZH](../../../../zh/sdk/reference/python/exchange.md#read_blob_range)

**Cuándo usarla**　Envía solo la parte necesaria de un recurso grande.

**Qué se obtiene**　Lee el intervalo de bytes indicado. Para intercambiarlo, utiliza la operación que crea fragmentos.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Servir una gama de intercambios eficientes a través del resuelto autorizado del host.

~~~python
read_blob_range(source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None], *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**Llamada** `read_blob_range(source, message_id, resolve, max_blob_bytes=max_blob_bytes, max_chunk_bytes=max_chunk_bytes, max_message_bytes=max_message_bytes)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-pair.py#L49)

## reconstruct_efficient_blob_recipe

[EN](../../../../en/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [JA](../../../../ja/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [ZH](../../../../zh/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe)

**Cuándo usarla**　Reconstruye un recurso recibido por fragmentos.

**Qué se obtiene**　Recupera los bytes verificados del recurso a partir de los fragmentos o de la receta de reconstrucción.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Reconstruir los bajos de producción exactos de una receta y fuentes inmutables explicitamente suministradas.

~~~python
reconstruct_efficient_blob_recipe(source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int, local_blobs: Mapping[str, ByteSequence]) -> ByteSequence
~~~

**Llamada** `reconstruct_efficient_blob_recipe(source, max_recipe_bytes, max_output_bytes, max_segments, local_blobs)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4364)

## resolve_efficient_fragment

[EN](../../../../en/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [JA](../../../../ja/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [ZH](../../../../zh/sdk/reference/python/exchange.md#resolve_efficient_fragment)

**Cuándo usarla**　Localiza los datos locales indicados en una solicitud de fragmento.

**Qué se obtiene**　Resuelve el selector para preparar la respuesta.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Construye bajos de carga de fragmentos limitados de los documentos locales suministrados, verificados por identidad.

~~~python
resolve_efficient_fragment(request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence], max_payload_bytes: int) -> ByteSequence
~~~

**Llamada** `resolve_efficient_fragment(request, inventory, local_documents, max_payload_bytes)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4070)

## restore_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#restore_efficient_blob_chunk)

**Cuándo usarla**　Accede a los bytes de un fragmento transferido.

**Qué se obtiene**　Extrae los datos del fragmento recibido para reconstruir el recurso.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Restablecer un chunk conservado verificando su solicitud original y responder de nuevo.

~~~python
restore_efficient_blob_chunk(request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobChunk
~~~

**Llamada** `restore_efficient_blob_chunk(request_bytes, reply_bytes, max_message_bytes, max_chunk_bytes)`

**Devuelve** `EfficientBlobChunk`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange-pair.py#L24)

## save_efficient_checkpoint

[EN](../../../../en/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [JA](../../../../ja/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [ZH](../../../../zh/sdk/reference/python/exchange.md#save_efficient_checkpoint)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Nunca reabastece una escritura después de un fracaso de almacenamiento incerto.

~~~python
save_efficient_checkpoint(storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None, data: ByteSequence, max_bytes: int) -> EfficientCheckpointWrite
~~~

**Llamada** `save_efficient_checkpoint(storage, namespace, expected_revision, data, max_bytes)`

**Devuelve** `EfficientCheckpointWrite`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage)

**Cuándo usarla**　Reanuda una transacción de edición interrumpida.

**Qué se obtiene**　Lee, escribe o guarda un punto de control. Para SQLite, elige el adaptador de almacenamiento compatible.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

~~~python
SqliteEfficientCheckpointStorage
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, path: str \| Path, max_bytes: int) -> None` | — |
| `close(self) -> None` | Se cierra la conexión con el archivo SQLite terminado. |
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence, operation_id: str \| None=None) -> EfficientCheckpointWrite` | Después de la revisión actual, se cambia el punto de verificación completo. Guarda al comprobar la revisión y permite registrar un comprobante de operación en la misma transacción. |
| `read_save_receipt(self, namespace: str, expected_revision: str \| None, data: ByteSequence \| ArtifactIdentity, operation_id: str) -> EfficientCheckpointWrite \| None` | Lee el comprobante original a partir de los bytes propuestos o de su identidad exacta conservada. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L12) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verify_efficient_fragment_values

[EN](../../../../en/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [JA](../../../../ja/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [ZH](../../../../zh/sdk/reference/python/exchange.md#verify_efficient_fragment_values)

**Cuándo usarla**　Comprueba la respuesta de un fragmento antes de usarlo.

**Qué se obtiene**　Lee la respuesta y pasa al validador la fuente con la que debe cotejar los valores.

**Área de OSTF**　[Eficiente intercambio](../../../../../OVERVIEW.es.md#exchange)

Inspección de respuesta de devolución y evidencia por entrada contra los documentos suministrados.

~~~python
verify_efficient_fragment_values(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence]) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]
~~~

**Llamada** `verify_efficient_fragment_values(source, max_message_bytes, request, inventory, local_documents)`

**Devuelve** `tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection)
