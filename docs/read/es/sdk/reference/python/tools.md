<a id="python--discover-tools-and-propose-edits"></a>
# Python · Descubrir herramientas y proponer ediciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/tools.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/tools.md)



Descubrir herramientas y proponer ediciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [check_draft_tool_parameter_proposal](#check_draft_tool_parameter_proposal) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](#draft_vst3_tool_discovery_id) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |
| [DraftCoreNoteSplitOutput](#draftcorenotesplitoutput) | Compara una partitura suelta antes y después de dividir una nota. | Examina el original, el resultado dividido y los datos de su relectura. |
| [DraftCoreVelocityOutput](#draftcorevelocityoutput) | Revisa una edición de velocidad MIDI antes de guardar una partitura suelta. | Compara los bytes originales y actualizados y examina la partitura releída. |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | Revisar los cambios de varios dispositivos antes de confirmarlos | Coteja las revisiones y los valores y muestra la decisión por destino y por lote. |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión | Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión. |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición | Obtener los ID coincidentes y sus revisiones de proyecto y catálogo. |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición | Obtener los ID coincidentes y sus revisiones de proyecto y catálogo. |
| [DraftOstfpScaleHost](#draftostfpscalehost) | Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión. | Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada. |
| [DraftOstfpScaleSelection](#draftostfpscaleselection) | Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión. | Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada. |
| [DraftOstfpScaleSnapshot](#draftostfpscalesnapshot) | Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión. | Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada. |
| [DraftScaleContext](#draftscalecontext) | Envía a una herramienta los acordes y escalas de los compases seleccionados. | Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta. |
| [DraftToolParameter](#drafttoolparameter) | Muestra los ajustes autorizados del plug-in con sus tipos y unidades. | Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición. |
| [DraftToolParameterBlock](#drafttoolparameterblock) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | Muestra los ajustes autorizados del plug-in con sus tipos y unidades. | Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición. |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DraftVelocityChange](#draftvelocitychange) | Comprueba qué notas cambiaría una propuesta de velocidad MIDI. | Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia. |
| [encode_draft_scale_context](#encode_draft_scale_context) | Envía a una herramienta los acordes y escalas de los compases seleccionados. | Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta. |
| [encode_draft_tool_proposal_request](#encode_draft_tool_proposal_request) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [inspect_draft_core_comp_note_links](#inspect_draft_core_comp_note_links) | Rastrea una nota del montaje hasta la toma original. | Usa la correspondencia entre toma y salida para identificar la nota que debes editar. |
| [negotiate_draft_tool](#negotiate_draft_tool) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [parse_draft_global_mix_inventory](#parse_draft_global_mix_inventory) | Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión | Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión. |
| [parse_draft_note_splits](#parse_draft_note_splits) | Recibe una propuesta para dividir una nota sostenida en varios ataques. | Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original. |
| [parse_draft_scale_additions](#parse_draft_scale_additions) | Comprueba dónde se colocaría una escala propuesta en los compases seleccionados. | Compara el ID, el inicio y la duración con las escalas existentes. |
| [parse_draft_tool_description](#parse_draft_tool_description) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [parse_draft_tool_parameter_catalog](#parse_draft_tool_parameter_catalog) | Muestra los ajustes autorizados del plug-in con sus tipos y unidades. | Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición. |
| [parse_draft_tool_proposal_request](#parse_draft_tool_proposal_request) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [parse_draft_velocity_changes](#parse_draft_velocity_changes) | Comprueba qué notas cambiaría una propuesta de velocidad MIDI. | Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia. |
| [plan_draft_velocity_clip_edits](#plan_draft_velocity_clip_edits) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |
| [preview_draft_global_mix_batch](#preview_draft_global_mix_batch) | Revisar los cambios de varios dispositivos antes de confirmarlos | Coteja las revisiones y los valores y muestra la decisión por destino y por lote. |
| [ProjectSyncClient](#projectsyncclient) | Para actualizar la vista de la parte trasera de la herramienta, desea eliminar las respuestas retrasadas. | Sólo se puede utilizar una vista completa que coincide con las últimas notificaciones y suscripciones, para desactivar la vista en el momento del corte. |
| [ProjectSyncHost](#projectsynchost) | Quiero informarle de la edición confirmada a varias herramientas que abren la misma canción. | Ofrece una vista permitida para cada suscripción y le informa de las últimas modificaciones. La edición y el lanzamiento de los huéspedes cuando se confirme que Undo. |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | Se trata de una revisión de la armonía fuera del alcance de muestra. | Obtenga una vista especial de lectura asociada con el ID de suscripción y la modificación. |
| [read_draft_scale_context](#read_draft_scale_context) | Envía a una herramienta los acordes y escalas de los compases seleccionados. | Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta. |
| [resolve_draft_core_comp_output_notes](#resolve_draft_core_comp_output_notes) | Rastrea una nota del montaje hasta la toma original. | Usa la correspondencia entre toma y salida para identificar la nota que debes editar. |
| [resolve_draft_core_velocity_comp_spans](#resolve_draft_core_velocity_comp_spans) | Edita velocidades MIDI en una selección que cambia de toma. | Asocia cada intervalo del montaje con su toma para delimitar la edición. |
| [resolve_draft_velocity_comp_spans](#resolve_draft_velocity_comp_spans) | Edita velocidades MIDI en una selección que cambia de toma. | Asocia cada intervalo del montaje con su toma para delimitar la edición. |
| [resolve_draft_velocity_owner_notes](#resolve_draft_velocity_owner_notes) | Separa una selección por la toma o pista propietaria. | Obtén las notas y los intervalos de cada propietario antes de editar. |
| [resolve_draft_velocity_owner_spans](#resolve_draft_velocity_owner_spans) | Separa una selección por la toma o pista propietaria. | Obtén las notas y los intervalos de cada propietario antes de editar. |
| [resolve_draft_velocity_scope](#resolve_draft_velocity_scope) | Determina qué notas se pueden editar en una pista, toma o selección. | Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI. |
| [resolve_draft_velocity_target_range](#resolve_draft_velocity_target_range) | Determina qué notas se pueden editar en una pista, toma o selección. | Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI. |
| [select_draft_global_mix_parameters](#select_draft_global_mix_parameters) | Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición | Obtener los ID coincidentes y sus revisiones de proyecto y catálogo. |
| [stage_draft_note_splits](#stage_draft_note_splits) | Asigna ID a las partes de una nota y comprueba conflictos antes de confirmar. | Obtén un plan que conserva el ID original en la primera nota y asigna ID nuevos a las restantes. |
| [stage_draft_scale_additions](#stage_draft_scale_additions) | Comprueba si hay conflictos con escalas o ediciones antes de insertar una escala. | Entrega al anfitrión una propuesta comprobada en cuanto a revisión, ID y solapamiento de intervalos. |
| [ToolAgreement](#toolagreement) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [ToolCapabilities](#toolcapabilities) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [ToolOperation](#tooloperation) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [ToolProposalRequest](#toolproposalrequest) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [write_draft_core_comp_output_velocities](#write_draft_core_comp_output_velocities) | Ajusta las velocidades de las notas de salida de un montaje aceptado. | Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas. |
| [write_draft_core_note_splits](#write_draft_core_note_splits) | Dividir una nota escrita en una partitura independiente. | Obtén Core con la nota del clip dividida. Define el inicio, el fin y la velocidad de cada ataque. |
| [write_draft_core_note_velocities](#write_draft_core_note_velocities) | Ajustar los acentos de las notas seleccionadas en una partitura independiente. | Obtén Core con las velocidades modificadas en las notas que pertenecen directamente al clip. Se conservan altura, inicio y duración. |
| [write_draft_core_scale_additions](#write_draft_core_scale_additions) | Guarda la escala acordada para que otra aplicación la lea sin la herramienta. | Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado. |
| [write_draft_core_velocity_batch](#write_draft_core_velocity_batch) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |

## check_draft_tool_parameter_proposal

[EN](../../../../en/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [JA](../../../../ja/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [ZH](../../../../zh/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Valida una propuesta inmediata o limitada a un bloque antes de confirmarla y enviarla al componente nativo.

~~~python
check_draft_tool_parameter_proposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block: DraftToolParameterBlock | None=None) -> DraftToolParameterDecision
~~~

**Llamada** `check_draft_tool_parameter_proposal(catalog, request, block)`

**Devuelve** `DraftToolParameterDecision`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L45) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L108)

## DRAFT_VST3_TOOL_DISCOVERY_ID

[EN](../../../../en/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [JA](../../../../ja/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [ZH](../../../../zh/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
DRAFT_VST3_TOOL_DISCOVERY_ID = '20fda269-4a56-44e5-9749-5ef691965433'
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftClipVelocityEdit

[EN](../../../../en/sdk/reference/python/tools.md#draftclipvelocityedit) · [JA](../../../../ja/sdk/reference/python/tools.md#draftclipvelocityedit) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftclipvelocityedit)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
DraftClipVelocityEdit
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `selected_note_ids: Sequence[str]` | — |
| `changes: Sequence[DraftVelocityChange]` | — |

**Usado por** [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) · [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22)

## DraftCoreNoteSplitOutput

[EN](../../../../en/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [JA](../../../../ja/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftcorenotesplitoutput)

**Cuándo usarla**　Compara una partitura suelta antes y después de dividir una nota.

**Qué se obtiene**　Examina el original, el resultado dividido y los datos de su relectura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
DraftCoreNoteSplitOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**Usado por** [write_draft_core_note_splits](tools.md#write_draft_core_note_splits)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14)

## DraftCoreVelocityOutput

[EN](../../../../en/sdk/reference/python/tools.md#draftcorevelocityoutput) · [JA](../../../../ja/sdk/reference/python/tools.md#draftcorevelocityoutput) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftcorevelocityoutput)

**Cuándo usarla**　Revisa una edición de velocidad MIDI antes de guardar una partitura suelta.

**Qué se obtiene**　Compara los bytes originales y actualizados y examina la partitura releída.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
DraftCoreVelocityOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**Usado por** [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50)

## DraftGlobalMixBatchPreview

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixbatchpreview)

**Cuándo usarla**　Revisar los cambios de varios dispositivos antes de confirmarlos.

**Qué se obtiene**　Coteja las revisiones y los valores y muestra la decisión por destino y por lote.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Decisión de solo lectura para un lote de mezcla y resultados individuales.

~~~python
DraftGlobalMixBatchPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `status: Literal['checked', 'unchanged', 'rejected', 'invalid-proposal', 'wrong-target', 'stale']` | — |
| `projectRevision: NotRequired[int]` | — |
| `targets: NotRequired[list[_TargetPreview]]` | — |

**Usado por** [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L28)

## DraftGlobalMixInventory

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixinventory) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixinventory)

**Cuándo usarla**　Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión.

**Qué se obtiene**　Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Una captura de mezcla autorizada por el anfitrión en una única revisión.

~~~python
DraftGlobalMixInventory
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `projectRevision: int` | — |
| `tracks: list[_Track]` | — |
| `routingGraph: _RoutingGraph` | — |

**Usado por** [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) · [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L86) · [Contrato de la operación](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixparameterquery)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Filtros de coincidencia exacta para los datos declarados por el host y los Parameter Catalog autorizados.

~~~python
DraftGlobalMixParameterQuery
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `trackId: str` | — |
| `trackType: _TrackType` | — |
| `roleId: str` | — |
| `routesToTrackId: str` | — |
| `instanceId: str` | — |
| `format: str` | — |
| `pluginId: str` | — |
| `pluginKind: Literal['effect', 'instrument', 'unknown']` | — |
| `manufacturer: str` | — |
| `productName: str` | — |
| `semanticId: str` | — |
| `semanticSource: Literal['vendor', 'adapter', 'host']` | — |
| `parameterType: Literal['number', 'boolean', 'choice']` | — |
| `unit: str` | — |
| `writableOnly: bool` | — |

**Usado por** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L261)

## DraftGlobalMixParameterSelection

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixparameterselection)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Identidades seleccionadas vinculadas a una revisión del proyecto y a la revisión del catálogo de cada instancia.

~~~python
DraftGlobalMixParameterSelection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `projectId: str` | — |
| `projectRevision: int` | — |
| `targets: list[_ParameterTarget]` | — |

**Usado por** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L290)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscalehost) · [JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscalehost)

**Cuándo usarla**　Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión.

**Qué se obtiene**　Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools) · [OSTFP](../../../../../OVERVIEW.es.md#project)

El estado de edición del propio proyecto. El cliente posee un almacenamiento duradero.

~~~python
DraftOstfpScaleHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool=False)` | — |
| `snapshot(self) -> DraftOstfpScaleSnapshot` | En la pantalla de edición se muestra el estado y la modificación que el anfitrión mantiene actualmente. |
| `select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection` | Selecciona el objeto de operación y obtenga la elección vinculada al estado del momento. |
| `stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction` | Examinar las propuestas para la elección y crear transacciones de edición antes de la confirmación. |
| `commit(self, transaction: object) -> DraftOstfpScaleSnapshot` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. |
| `discard(self, transaction: object) -> bool` | Descargar la edición previa. |
| `undo(self) -> DraftOstfpScaleSnapshot` | Se cancelan las ediciones antes de la confirmación y se recuperan después. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing)

## DraftOstfpScaleSelection

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscaleselection) · [JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscaleselection) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscaleselection)

**Cuándo usarla**　Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión.

**Qué se obtiene**　Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpScaleSelection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: int` | — |
| `context: DraftScaleContext` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20)

## DraftOstfpScaleSnapshot

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscalesnapshot)

**Cuándo usarla**　Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión.

**Qué se obtiene**　Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpScaleSnapshot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: int` | — |
| `archive: ByteSequence` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14)

## DraftScaleContext

[EN](../../../../en/sdk/reference/python/tools.md#draftscalecontext) · [JA](../../../../ja/sdk/reference/python/tools.md#draftscalecontext) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftscalecontext)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
DraftScaleContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `chords: tuple[dict, ...]` | — |
| `scales: tuple[dict, ...]` | — |

**Usado por** [encode_draft_scale_context](tools.md#encode_draft_scale_context) · [read_draft_scale_context](tools.md#read_draft_scale_context)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20)

## DraftToolParameter

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameter) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameter) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameter)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Parámetro expuesto por el permiso de lectura vigente del host.

~~~python
DraftToolParameter = _Number | _Boolean | _Choice
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L62)

## DraftToolParameterBlock

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameterblock) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameterblock) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameterblock)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Bloque de automatización emitido por el host, con un número de fotogramas positivo de tipo uint32.

~~~python
DraftToolParameterBlock
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `frameCount: int` | — |
| `linearParameterIds: NotRequired[list[str]]` | — |

**Usado por** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L11) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparametercatalog)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Instantánea tipada de un proyecto abierto, una instancia de plug-in y una revisión del catálogo.

~~~python
DraftToolParameterCatalog
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `instanceId: str` | — |
| `projectRevision: int` | — |
| `catalogRevision: int` | — |
| `plugin: _Plugin` | — |
| `parameters: list[DraftToolParameter]` | — |

**Usado por** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L70) · [Contrato de la operación](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameterdecision) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameterdecision) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameterdecision)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Resultado de validar una propuesta tipada antes de confirmarla y enviarla al componente nativo.

~~~python
DraftToolParameterDecision = Literal['checked', 'unchanged', 'invalid-proposal', 'wrong-target', 'denied', 'stale', 'catalog-changed', 'invalid-value', 'stale-block', 'invalid-point']
~~~

**Usado por** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L19) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftVelocityChange

[EN](../../../../en/sdk/reference/python/tools.md#draftvelocitychange) · [JA](../../../../ja/sdk/reference/python/tools.md#draftvelocitychange) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftvelocitychange)

**Cuándo usarla**　Comprueba qué notas cambiaría una propuesta de velocidad MIDI.

**Qué se obtiene**　Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
DraftVelocityChange
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `note_id: str` | — |
| `before: int \| None` | — |
| `after: int` | — |

**Usado por** [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) · [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) · [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encode_draft_scale_context

[EN](../../../../en/sdk/reference/python/tools.md#encode_draft_scale_context) · [JA](../../../../ja/sdk/reference/python/tools.md#encode_draft_scale_context) · [ZH](../../../../zh/sdk/reference/python/tools.md#encode_draft_scale_context)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo codifica los campos de solicitud de revisión pública 1 para IScaleProposal.

~~~python
encode_draft_scale_context(context: DraftScaleContext) -> bytes
~~~

**Llamada** `encode_draft_scale_context(context)`

**Devuelve** `bytes`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L38)

## encode_draft_tool_proposal_request

[EN](../../../../en/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [JA](../../../../ja/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [ZH](../../../../zh/sdk/reference/python/tools.md#encode_draft_tool_proposal_request)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Encode una operación acordada con los bajos de entrada JSON originales del llamador.

~~~python
encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str], operation: str, input_json: bytes) -> bytes
~~~

**Llamada** `encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)`

**Devuelve** `bytes`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L347)

## inspect_draft_core_comp_note_links

[EN](../../../../en/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [JA](../../../../ja/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [ZH](../../../../zh/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links)

**Cuándo usarla**　Rastrea una nota del montaje hasta la toma original.

**Qué se obtiene**　Usa la correspondencia entre toma y salida para identificar la nota que debes editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lea los enlaces declarados de fuente a salida de Comps seleccionados en orden.

~~~python
inspect_draft_core_comp_note_links(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str) -> dict
~~~

**Llamada** `inspect_draft_core_comp_note_links(source, max_byte_length, max_checks, group_id, comp_id)`

**Devuelve** `dict`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L312)

## negotiate_draft_tool

[EN](../../../../en/sdk/reference/python/tools.md#negotiate_draft_tool) · [JA](../../../../ja/sdk/reference/python/tools.md#negotiate_draft_tool) · [ZH](../../../../zh/sdk/reference/python/tools.md#negotiate_draft_tool)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Seleccione la revisión compartida más alta y las operaciones elegibles en el orden de declaración.

~~~python
negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None
~~~

**Llamada** `negotiate_draft_tool(host, tool, target, features)`

**Devuelve** `ToolAgreement | None`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_parameter_pipe.py#L72)

## parse_draft_global_mix_inventory

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_global_mix_inventory)

**Cuándo usarla**　Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión.

**Qué se obtiene**　Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Verifica el inventario del canal local o MCP antes de seleccionar pistas o dispositivos.

~~~python
parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory
~~~

**Llamada** `parse_draft_global_mix_inventory(source)`

**Devuelve** `DraftGlobalMixInventory`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L247) · [Contrato de la operación](../../API_REFERENCE.md#read-a-global-mix-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_parameter_mcp.py#L278)

## parse_draft_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_note_splits) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_note_splits)

**Cuándo usarla**　Recibe una propuesta para dividir una nota sostenida en varios ataques.

**Qué se obtiene**　Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Verifique los ataques propuestos contra los intervalos de nota seleccionados por el alojamiento.

~~~python
parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**Llamada** `parse_draft_note_splits(source, selected_notes)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.py#L125)

## parse_draft_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_scale_additions) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_scale_additions)

**Cuándo usarla**　Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.

**Qué se obtiene**　Compara el ID, el inicio y la duración con las escalas existentes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Validar una carga adicional limitada antes de que el alojamiento de host.

~~~python
parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**Llamada** `parse_draft_scale_additions(source, start_tick, end_tick)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L47)

## parse_draft_tool_description

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_description) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_description) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_description)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Descifrar el descriptor limitado UTF-8 antes de intentar negociar.

~~~python
parse_draft_tool_description(source: bytes) -> ToolCapabilities
~~~

**Llamada** `parse_draft_tool_description(source)`

**Devuelve** `ToolCapabilities`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) · [Contrato de la operación](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_native_velocity_edit.py#L44)

## parse_draft_tool_parameter_catalog

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Lee un catálogo de parámetros en borrador sujeto a límites y valida los valores según los dominios declarados.

~~~python
parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog
~~~

**Llamada** `parse_draft_tool_parameter_catalog(source)`

**Devuelve** `DraftToolParameterCatalog`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L172) · [Contrato de la operación](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L171)

## parse_draft_tool_proposal_request

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_proposal_request)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Validar el envase de solicitud común. Los adaptadores de operación validan la entrada.

~~~python
parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest
~~~

**Llamada** `parse_draft_tool_proposal_request(source)`

**Devuelve** `ToolProposalRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L116)

## parse_draft_velocity_changes

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_velocity_changes)

**Cuándo usarla**　Comprueba qué notas cambiaría una propuesta de velocidad MIDI.

**Qué se obtiene**　Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo los cambios propuestos. La selección y la identidad del proyecto pertenecen al anfitrión.

~~~python
parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]
~~~

**Llamada** `parse_draft_velocity_changes(source)`

**Devuelve** `tuple[DraftVelocityChange, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) · [Contrato de la operación](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_native_apply_interleave.py#L58)

## plan_draft_velocity_clip_edits

[EN](../../../../en/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [JA](../../../../ja/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [ZH](../../../../zh/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Binde a los candidatos de acogida validados a destinos de puntuación directos explícitos.

~~~python
plan_draft_velocity_clip_edits(candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]], proposals: Sequence[Mapping[str, object]]) -> tuple[DraftClipVelocityEdit, ...]
~~~

**Llamada** `plan_draft_velocity_clip_edits(candidates, targets, proposals)`

**Devuelve** `tuple[DraftClipVelocityEdit, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L162)

## preview_draft_global_mix_batch

[EN](../../../../en/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [JA](../../../../ja/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [ZH](../../../../zh/sdk/reference/python/tools.md#preview_draft_global_mix_batch)

**Cuándo usarla**　Revisar los cambios de varios dispositivos antes de confirmarlos.

**Qué se obtiene**　Coteja las revisiones y los valores y muestra la decisión por destino y por lote.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Comprueba los parámetros indicados frente a los valores y permisos actuales del catálogo antes de revisar el lote.

~~~python
preview_draft_global_mix_batch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest) -> DraftGlobalMixBatchPreview
~~~

**Llamada** `preview_draft_global_mix_batch(inventory, request)`

**Devuelve** `DraftGlobalMixBatchPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L51) · [Contrato de la operación](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/plugin_parameter_host.py#L1305)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/python/tools.md#projectsyncclient) · [JA](../../../../ja/sdk/reference/python/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsyncclient)

**Cuándo usarla**　Para actualizar la vista de la parte trasera de la herramienta, desea eliminar las respuestas retrasadas.

**Qué se obtiene**　Sólo se puede utilizar una vista completa que coincide con las últimas notificaciones y suscripciones, para desactivar la vista en el momento del corte.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Siga la última vista leible de una suscripción de herramientas.

~~~python
ProjectSyncClient
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, initial: ProjectSyncSnapshot)` | — |
| `snapshot: ProjectSyncSnapshot \| None (property)` | En la pantalla de edición se muestra el estado y la modificación que el anfitrión mantiene actualmente. Devolver una vista fresca, o None durante el refresco y después de desaconear. |
| `notify(self, notice: Mapping[str, object]) -> bool` | Invalida la vista sobre un nuevo aviso para esta suscripción. |
| `read_request(self) -> dict[str, str \| int] \| None` | Devolver la suscripción y la revisión mínima para el lector host snapshot. |
| `accept(self, snapshot: ProjectSyncSnapshot) -> bool` | El anfitrión acepta las propuestas que confirman los permisos y el alcance de la redacción. Sólo aceptar una respuesta completa que satisfaga el último refresco destacado. |
| `disconnect(self) -> None` | Esconde la vista y ignore todas las respuestas tardías; reconecta con un nuevo cliente. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L114) · [Contrato de la operación](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/python/tools.md#projectsynchost) · [JA](../../../../ja/sdk/reference/python/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsynchost)

**Cuándo usarla**　Quiero informar la edición confirmada a varias herramientas que abren la misma canción.

**Qué se obtiene**　Ofrece una vista permitida para cada suscripción y le informa de las últimas modificaciones. La edición y el lanzamiento de los huéspedes cuando se confirme que Undo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Serve vistas inmutables y autorizadas de un proyecto abierto únicamente identificado.

~~~python
ProjectSyncHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, instance_id: str, views: Mapping[str, ByteSequence])` | — |
| `project_revision: int (property)` | — |
| `subscribe(self, scope: str) -> ProjectSyncSnapshot` | Registrar un alcance autorizado por el anfitrión y capturar su visión inicial. |
| `replace_subscription(self, subscription_id: str, scope: str) -> ProjectSyncSnapshot` | Sustituye una suscripción activa y devuelve solo la vista recién autorizada de la revisión actual. |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | Devolver el último aviso de cable de carbón sin consumirlo. |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. Lea la visión autorizada completa en la actual revisión. |
| `publish_committed(self, expected_revision: int, views: Mapping[str, ByteSequence]) -> int` | Publica todas las proyecciones de un edit ya comprometido o Undo. |
| `unsubscribe(self, subscription_id: str) -> None` | Revoca una suscripción y descuida su aviso pendiente. |
| `close(self) -> None` | Se cierra la conexión con el archivo SQLite terminado. Terminar todas las suscripciones y rechazar las lecturas posteriores. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) · [Contrato de la operación](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[EN](../../../../en/sdk/reference/python/tools.md#projectsyncsnapshot) · [JA](../../../../ja/sdk/reference/python/tools.md#projectsyncsnapshot) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsyncsnapshot)

**Cuándo usarla**　En este caso, se recomienda revisar el armonio fuera de la línea de referencia.

**Qué se obtiene**　Obtenga una vista especial de lectura asociada con el ID de suscripción y la modificación.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
ProjectSyncSnapshot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `subscription_id: str` | — |
| `project_revision: int` | — |
| `view: ByteSequence` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) · [Contrato de la operación](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## read_draft_scale_context

[EN](../../../../en/sdk/reference/python/tools.md#read_draft_scale_context) · [JA](../../../../ja/sdk/reference/python/tools.md#read_draft_scale_context) · [ZH](../../../../zh/sdk/reference/python/tools.md#read_draft_scale_context)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Lea los placementos de armonía central interseccionados en su orden autorizado.

~~~python
read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext
~~~

**Llamada** `read_draft_scale_context(source, max_byte_length, start_tick, end_tick)`

**Devuelve** `DraftScaleContext`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L36)

## resolve_draft_core_comp_output_notes

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes)

**Cuándo usarla**　Rastrea una nota del montaje hasta la toma original.

**Qué se obtiene**　Usa la correspondencia entre toma y salida para identificar la nota que debes editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Localizar notas explicitamente seleccionadas en los Clips de salida autorizados de la Comp seleccionada.

~~~python
resolve_draft_core_comp_output_notes(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**Llamada** `resolve_draft_core_comp_output_notes(source, max_byte_length, max_checks, group_id, comp_id, note_ids)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L262)

## resolve_draft_core_velocity_comp_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los grupos de toma de núcleo antes de ver un Comp seleccionado por el anfitrión.

~~~python
resolve_draft_core_velocity_comp_spans(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**Llamada** `resolve_draft_core_velocity_comp_spans(source, max_byte_length, max_checks, group_id, comp_id, start_tick, end_tick)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L229)

## resolve_draft_velocity_comp_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de la lista de regiones seleccionadas por el alojamiento de Core Comp a espanas de propiedad editables.

~~~python
resolve_draft_velocity_comp_spans(track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**Llamada** `resolve_draft_velocity_comp_spans(track_id, regions, start_tick, end_tick)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L215)

## resolve_draft_velocity_owner_notes

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolver los candidatos de nota para cada intervalo de propiedad adoptado.

~~~python
resolve_draft_velocity_owner_notes(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]], owners: Sequence[Mapping[str, object]], default_velocity: int) -> tuple[dict, ...]
~~~

**Llamada** `resolve_draft_velocity_owner_notes(start_tick, end_tick, spans, owners, default_velocity)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L155)

## resolve_draft_velocity_owner_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Partición de un rango de edición utilizando la propiedad adoptada de Take/Clip del anfitrión.

~~~python
resolve_draft_velocity_owner_spans(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**Llamada** `resolve_draft_velocity_owner_spans(start_tick, end_tick, spans)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L148)

## resolve_draft_velocity_scope

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_scope)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resuelve un rango suministrado por host en el Active Take mientras conserva las velocidades perdidas.

~~~python
resolve_draft_velocity_scope(notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int, selected_note_ids: Sequence[str] | None=None) -> tuple[dict, ...]
~~~

**Llamada** `resolve_draft_velocity_scope(notes, start_tick, end_tick, default_velocity, selected_note_ids)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L151)

## resolve_draft_velocity_target_range

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_target_range)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolve un Córdoba Core o Sección por ID en los tics de puntuación.

~~~python
resolve_draft_velocity_target_range(source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None=None) -> dict[str, int] | None
~~~

**Llamada** `resolve_draft_velocity_target_range(source, max_byte_length, kind, identifier, bounds)`

**Devuelve** `dict[str, int] | None`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L184)

## select_draft_global_mix_parameters

[EN](../../../../en/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [JA](../../../../ja/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [ZH](../../../../zh/sdk/reference/python/tools.md#select_draft_global_mix_parameters)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Selecciona parámetros existentes de una captura validada sin editar el proyecto.

~~~python
select_draft_global_mix_parameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery | None=None) -> DraftGlobalMixParameterSelection
~~~

**Llamada** `select_draft_global_mix_parameters(inventory, query)`

**Devuelve** `DraftGlobalMixParameterSelection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L316) · [Contrato de la operación](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_global_batch.py#L19)

## stage_draft_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#stage_draft_note_splits) · [JA](../../../../ja/sdk/reference/python/tools.md#stage_draft_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#stage_draft_note_splits)

**Cuándo usarla**　Asigna ID a las partes de una nota y comprueba conflictos antes de confirmar.

**Qué se obtiene**　Obtén un plan que conserva el ID original en la primera nota y asigna ID nuevos a las restantes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Asignar los IDs proporcionados por el anfitrión a una propuesta en la misma revisión del proyecto.

~~~python
stage_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int, reserved_ids: Sequence[str], new_note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**Llamada** `stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L125)

## stage_draft_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#stage_draft_scale_additions) · [JA](../../../../ja/sdk/reference/python/tools.md#stage_draft_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#stage_draft_scale_additions)

**Cuándo usarla**　Comprueba si hay conflictos con escalas o ediciones antes de insertar una escala.

**Qué se obtiene**　Entrega al anfitrión una propuesta comprobada en cuanto a revisión, ID y solapamiento de intervalos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Adiciones de etapa contra la revisión actual del anfitrión y los placementos de escala existentes.

~~~python
stage_draft_scale_additions(source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int, existing: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**Llamada** `stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing)`

**Devuelve** `tuple[dict, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L447)

## ToolAgreement

[EN](../../../../en/sdk/reference/python/tools.md#toolagreement) · [JA](../../../../ja/sdk/reference/python/tools.md#toolagreement) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolagreement)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
ToolAgreement
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: int` | — |
| `operations: list[str]` | — |

**Usado por** [negotiate_draft_tool](tools.md#negotiate_draft_tool)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24)

## ToolCapabilities

[EN](../../../../en/sdk/reference/python/tools.md#toolcapabilities) · [JA](../../../../ja/sdk/reference/python/tools.md#toolcapabilities) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolcapabilities)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
ToolCapabilities
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revisions: Sequence[int]` | — |
| `operations: Sequence[ToolOperation]` | — |

**Usado por** [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) · [negotiate_draft_tool](tools.md#negotiate_draft_tool) · [parse_draft_tool_description](tools.md#parse_draft_tool_description)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19)

## ToolOperation

[EN](../../../../en/sdk/reference/python/tools.md#tooloperation) · [JA](../../../../ja/sdk/reference/python/tools.md#tooloperation) · [ZH](../../../../zh/sdk/reference/python/tools.md#tooloperation)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
ToolOperation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `operation: str` | — |
| `target: str` | — |
| `requiredHostFeatures: Sequence[str]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13)

## ToolProposalRequest

[EN](../../../../en/sdk/reference/python/tools.md#toolproposalrequest) · [JA](../../../../ja/sdk/reference/python/tools.md#toolproposalrequest) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolproposalrequest)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~python
ToolProposalRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: int` | — |
| `operation: str` | — |
| `target: str` | — |
| `input: object` | — |

**Usado por** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29)

## write_draft_core_comp_output_velocities

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities)

**Cuándo usarla**　Ajusta las velocidades de las notas de salida de un montaje aceptado.

**Qué se obtiene**　Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepare una velocidad-sólo editar a las fuentes autorizadas explicitamente seleccionadas de Comp.

~~~python
write_draft_core_comp_output_velocities(source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**Llamada** `write_draft_core_comp_output_velocities(source, expected, max_byte_length, max_checks, group_id, comp_id, selected_note_ids, changes)`

**Devuelve** `DraftCoreVelocityOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L240)

## write_draft_core_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_note_splits) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_note_splits)

**Cuándo usarla**　Divide una nota sostenida de una partitura .ostf y deja huecos para silencios.

**Qué se obtiene**　Obtén Core con la nota del clip dividida. Define el inicio, el fin y la velocidad de cada ataque.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![El piano roll divide el sonido de pitch 60 en dos sonidos de la misma altura.](../../../../../images/api/es/note-split.svg)

En este Core independiente, la nota sostenida de los ticks 800 a 1040 se divide en dos de la misma altura, de 800 a 900 y de 920 a 1040. Entre las dos quedan 20 ticks de silencio.

Prepare un edit para dirigir Notas en una base o nativa de puntuación de núcleo.

~~~python
write_draft_core_note_splits(source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str]) -> DraftCoreNoteSplitOutput
~~~

**Llamada** `write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids)`

**Devuelve** `DraftCoreNoteSplitOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.py#L70)

## write_draft_core_note_velocities

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_note_velocities)

**Cuándo usarla**　Ajusta los acentos de las notas seleccionadas en una partitura .ostf suelta.

**Qué se obtiene**　Obtén Core con las velocidades modificadas en las notas que pertenecen directamente al clip. Se conservan altura, inicio y duración.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comparar las velocidades de 3 sonidos. Sólo los dos sonidos que elegimos cambian.](../../../../../images/api/es/velocity.svg)

En este Core independiente, la velocidad de la primera nota pasa de 60 a 70. La segunda no tenía velocidad guardada y recibe 50. La nota fuera de la selección conserva 55.

Prepara la salida de núcleo independiente para las notas seleccionadas directamente propiedad de un clip.

~~~python
write_draft_core_note_velocities(source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**Llamada** `write_draft_core_note_velocities(source, max_byte_length, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes)`

**Devuelve** `DraftCoreVelocityOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.py#L120)

## write_draft_core_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_scale_additions)

**Cuándo usarla**　Guarda la escala acordada para que otra aplicación la lea sin la herramienta.

**Qué se obtiene**　Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Construye un puntuación independiente con sólo la línea de escala seleccionada extendida.

~~~python
write_draft_core_scale_additions(source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int, start_tick: int, end_tick: int, proposal: bytes) -> DraftCoreScaleOutput
~~~

**Llamada** `write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal)`

**Devuelve** `DraftCoreScaleOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L61)

## write_draft_core_velocity_batch

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_velocity_batch)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara un candidato para los propietarios directos distintivos de Clip en un punteado.

~~~python
write_draft_core_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int, edits: Sequence[DraftClipVelocityEdit]) -> DraftCoreVelocityOutput
~~~

**Llamada** `write_draft_core_velocity_batch(source, expected, max_byte_length, edits)`

**Devuelve** `DraftCoreVelocityOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L345)
