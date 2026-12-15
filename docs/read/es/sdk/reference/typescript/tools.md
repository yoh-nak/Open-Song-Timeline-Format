<a id="typescript--discover-tools-and-propose-edits"></a>
# TypeScript · Descubrir herramientas y proponer ediciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/tools.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/tools.md)



Descubrir herramientas y proponer ediciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | Revisar los cambios de varios dispositivos antes de confirmarlos | Coteja las revisiones y los valores y muestra la decisión por destino y por lote. |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión | Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión. |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición | Obtener los ID coincidentes y sus revisiones de proyecto y catálogo. |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición | Obtener los ID coincidentes y sus revisiones de proyecto y catálogo. |
| [DraftNoteSplit](#draftnotesplit) | Recibe una propuesta para dividir una nota sostenida en varios ataques. | Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original. |
| [DraftOstfpScaleHost](#draftostfpscalehost) | Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión. | Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada. |
| [DraftOwnedVelocityChange](#draftownedvelocitychange) | Comprueba qué notas cambiaría una propuesta de velocidad MIDI. | Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia. |
| [DraftScaleAddition](#draftscaleaddition) | Comprueba dónde se colocaría una escala propuesta en los compases seleccionados. | Compara el ID, el inicio y la duración con las escalas existentes. |
| [DraftScalePlacement](#draftscaleplacement) | Comprueba dónde se colocaría una escala propuesta en los compases seleccionados. | Compara el ID, el inicio y la duración con las escalas existentes. |
| [DraftSplitNote](#draftsplitnote) | Recibe una propuesta para dividir una nota sostenida en varios ataques. | Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original. |
| [DraftToolParameter](#drafttoolparameter) | Muestra los ajustes autorizados del plug-in con sus tipos y unidades. | Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición. |
| [DraftToolParameterBlock](#drafttoolparameterblock) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | Muestra los ajustes autorizados del plug-in con sus tipos y unidades. | Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición. |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DraftToolTake](#drafttooltake) | Edita velocidades MIDI en una selección que cambia de toma. | Asocia cada intervalo del montaje con su toma para delimitar la edición. |
| [DraftVelocityChange](#draftvelocitychange) | Comprueba qué notas cambiaría una propuesta de velocidad MIDI. | Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia. |
| [DraftVelocityCompRegion](#draftvelocitycompregion) | Edita velocidades MIDI en una selección que cambia de toma. | Asocia cada intervalo del montaje con su toma para delimitar la edición. |
| [DraftVelocityHost](#draftvelocityhost) | Gestiona desde el anfitrión las vistas previas, confirmaciones y deshacer de cambios de velocidad MIDI. | Mantén cada propuesta vinculada a su proyecto y revisión desde la selección hasta deshacer. |
| [DraftVelocityOwnerNotes](#draftvelocityownernotes) | Separa una selección por la toma o pista propietaria. | Obtén las notas y los intervalos de cada propietario antes de editar. |
| [DraftVelocityOwnerSpan](#draftvelocityownerspan) | Separa una selección por la toma o pista propietaria. | Obtén las notas y los intervalos de cada propietario antes de editar. |
| [DraftVelocityScopeNote](#draftvelocityscopenote) | Determina qué notas se pueden editar en una pista, toma o selección. | Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI. |
| [DraftVelocityWriteTarget](#draftvelocitywritetarget) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |
| [draftVst3ToolDiscoveryId](#draftvst3tooldiscoveryid) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [encodeDraftScaleContext](#encodedraftscalecontext) | Envía a una herramienta los acordes y escalas de los compases seleccionados. | Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta. |
| [encodeDraftToolProposalRequest](#encodedrafttoolproposalrequest) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [inspectDraftCoreCompNoteLinks](#inspectdraftcorecompnotelinks) | Rastrea una nota del montaje hasta la toma original. | Usa la correspondencia entre toma y salida para identificar la nota que debes editar. |
| [negotiateDraftTool](#negotiatedrafttool) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [parseDraftGlobalMixInventory](#parsedraftglobalmixinventory) | Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión | Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión. |
| [parseDraftNoteSplits](#parsedraftnotesplits) | Recibe una propuesta para dividir una nota sostenida en varios ataques. | Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original. |
| [parseDraftScaleAdditions](#parsedraftscaleadditions) | Comprueba dónde se colocaría una escala propuesta en los compases seleccionados. | Compara el ID, el inicio y la duración con las escalas existentes. |
| [parseDraftToolDescription](#parsedrafttooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [parseDraftToolParameterCatalog](#parsedrafttoolparametercatalog) | Muestra los ajustes autorizados del plug-in con sus tipos y unidades. | Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición. |
| [parseDraftToolProposalRequest](#parsedrafttoolproposalrequest) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [parseDraftVelocityChanges](#parsedraftvelocitychanges) | Comprueba qué notas cambiaría una propuesta de velocidad MIDI. | Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia. |
| [planDraftVelocityClipEdits](#plandraftvelocityclipedits) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |
| [previewDraftGlobalMixBatch](#previewdraftglobalmixbatch) | Revisar los cambios de varios dispositivos antes de confirmarlos | Coteja las revisiones y los valores y muestra la decisión por destino y por lote. |
| [ProjectSyncClient](#projectsyncclient) | Para actualizar la vista de la parte trasera de la herramienta, desea eliminar las respuestas retrasadas. | Sólo se puede utilizar una vista completa que coincide con las últimas notificaciones y suscripciones, para desactivar la vista en el momento del corte. |
| [ProjectSyncHost](#projectsynchost) | Quiero informarle de la edición confirmada a varias herramientas que abren la misma canción. | Ofrece una vista permitida para cada suscripción y le informa de las últimas modificaciones. La edición y el lanzamiento de los huéspedes cuando se confirme que Undo. |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | Se trata de una revisión de la armonía fuera del alcance de muestra. | Obtenga una vista especial de lectura asociada con el ID de suscripción y la modificación. |
| [readDraftScaleContext](#readdraftscalecontext) | Envía a una herramienta los acordes y escalas de los compases seleccionados. | Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta. |
| [resolveDraftCoreCompOutputNotes](#resolvedraftcorecompoutputnotes) | Rastrea una nota del montaje hasta la toma original. | Usa la correspondencia entre toma y salida para identificar la nota que debes editar. |
| [resolveDraftCoreVelocityCompSpans](#resolvedraftcorevelocitycompspans) | Edita velocidades MIDI en una selección que cambia de toma. | Asocia cada intervalo del montaje con su toma para delimitar la edición. |
| [resolveDraftVelocityCompSpans](#resolvedraftvelocitycompspans) | Edita velocidades MIDI en una selección que cambia de toma. | Asocia cada intervalo del montaje con su toma para delimitar la edición. |
| [resolveDraftVelocityOwnerNotes](#resolvedraftvelocityownernotes) | Separa una selección por la toma o pista propietaria. | Obtén las notas y los intervalos de cada propietario antes de editar. |
| [resolveDraftVelocityOwnerSpans](#resolvedraftvelocityownerspans) | Separa una selección por la toma o pista propietaria. | Obtén las notas y los intervalos de cada propietario antes de editar. |
| [resolveDraftVelocityScope](#resolvedraftvelocityscope) | Determina qué notas se pueden editar en una pista, toma o selección. | Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI. |
| [resolveDraftVelocityTargetRange](#resolvedraftvelocitytargetrange) | Determina qué notas se pueden editar en una pista, toma o selección. | Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI. |
| [selectDraftGlobalMixParameters](#selectdraftglobalmixparameters) | Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición | Obtener los ID coincidentes y sus revisiones de proyecto y catálogo. |
| [stageDraftNoteSplits](#stagedraftnotesplits) | Asigna ID a las partes de una nota y comprueba conflictos antes de confirmar. | Obtén un plan que conserva el ID original en la primera nota y asigna ID nuevos a las restantes. |
| [stageDraftScaleAdditions](#stagedraftscaleadditions) | Comprueba si hay conflictos con escalas o ediciones antes de insertar una escala. | Entrega al anfitrión una propuesta comprobada en cuanto a revisión, ID y solapamiento de intervalos. |
| [ToolCapabilities](#toolcapabilities) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [ToolOperation](#tooloperation) | Muestra solo las herramientas que pueden editar la selección actual. | Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta. |
| [ToolProposalRequest](#toolproposalrequest) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | Ajusta las velocidades de las notas de salida de un montaje aceptado. | Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas. |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | Dividir una nota escrita en una partitura independiente. | Obtén Core con la nota del clip dividida. Define el inicio, el fin y la velocidad de cada ataque. |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | Ajustar los acentos de las notas seleccionadas en una partitura independiente. | Obtén Core con las velocidades modificadas en las notas que pertenecen directamente al clip. Se conservan altura, inicio y duración. |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | Guarda la escala acordada para que otra aplicación la lea sin la herramienta. | Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado. |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |

## checkDraftToolParameterProposal

[EN](../../../../en/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [JA](../../../../ja/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Valida una propuesta inmediata o limitada a un bloque con el catálogo autorizado vigente del host.

~~~typescript
checkDraftToolParameterProposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block?: DraftToolParameterBlock): DraftToolParameterDecision
~~~

**Llamada** `checkDraftToolParameterProposal(catalog, request, block)`

**Devuelve** `DraftToolParameterDecision`

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftClipVelocityEdit

[EN](../../../../en/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftclipvelocityedit)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
DraftClipVelocityEdit
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `selectedNoteIds: readonly string[]` | — |
| `changes: readonly DraftVelocityChange[]` | — |

**Usado por** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) · [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) · [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L25)

## DraftGlobalMixBatchPreview

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview)

**Cuándo usarla**　Revisar los cambios de varios dispositivos antes de confirmarlos.

**Qué se obtiene**　Coteja las revisiones y los valores y muestra la decisión por destino y por lote.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Decisión de solo lectura para un lote de mezcla y resultados individuales.

~~~typescript
type DraftGlobalMixBatchPreview = { readonly status: "checked" | "unchanged" | "rejected"; readonly projectRevision: number; readonly targets: readonly TargetPreview[] } | { readonly status: "invalid-proposal" | "wrong-target" | "stale" }
~~~

**Usado por** [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[Declaración](../../../../../../sdk/typescript/src/tool-global-batch.ts#L19)

## DraftGlobalMixInventory

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixinventory)

**Cuándo usarla**　Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión.

**Qué se obtiene**　Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Una captura de mezcla autorizada por el anfitrión en una única revisión.

~~~typescript
DraftGlobalMixInventory
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `projectRevision: number` | — |
| `tracks: readonly Track[]` | — |
| `routingGraph: { readonly connections: readonly Connection[]; readonly externalEndpoints?: readonly ExternalEndpoint[] }` | — |

**Usado por** [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) · [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L46) · [Contrato de la operación](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixparameterquery)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Filtros de coincidencia exacta para los datos declarados por el host y los Parameter Catalog autorizados.

~~~typescript
DraftGlobalMixParameterQuery
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `trackId?: string` | — |
| `trackType?: Track["trackType"]` | — |
| `roleId?: string` | — |
| `routesToTrackId?: string` | — |
| `instanceId?: string` | — |
| `format?: string` | — |
| `pluginId?: string` | — |
| `pluginKind?: Plugin["kind"]` | — |
| `manufacturer?: string` | — |
| `productName?: string` | — |
| `semanticId?: string` | — |
| `semanticSource?: "vendor" \| "adapter" \| "host"` | — |
| `parameterType?: "number" \| "boolean" \| "choice"` | — |
| `unit?: string` | — |
| `writableOnly?: boolean` | — |

**Usado por** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L211)

## DraftGlobalMixParameterSelection

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixparameterselection)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Identidades seleccionadas vinculadas a una revisión del proyecto y a la revisión del catálogo de cada instancia.

~~~typescript
DraftGlobalMixParameterSelection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `projectId: string` | — |
| `projectRevision: number` | — |
| `targets: readonly { readonly trackId: string; readonly instanceId: string; readonly format: string; readonly pluginId: string; readonly catalogRevision: number; readonly parameterId: string; }[]` | — |

**Usado por** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L230)

## DraftNoteSplit

[EN](../../../../en/sdk/reference/typescript/tools.md#draftnotesplit) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftnotesplit) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftnotesplit)

**Cuándo usarla**　Recibe una propuesta para dividir una nota sostenida en varios ataques.

**Qué se obtiene**　Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
DraftNoteSplit
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `noteId: string` | — |
| `strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[]` | — |

**Usado por** [parseDraftNoteSplits](tools.md#parsedraftnotesplits)

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L14)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/typescript/tools.md#draftostfpscalehost) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftostfpscalehost)

**Cuándo usarla**　Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión.

**Qué se obtiene**　Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Host en memoria para un documento OSTFP. El cliente posee un almacenamiento duradero.

~~~typescript
DraftOstfpScaleHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): DraftOstfpScaleHost` | — |
| `snapshot(): { revision: number; archive: ByteSequence; }` | En la pantalla de edición se muestra el estado y la modificación que el anfitrión mantiene actualmente. |
| `select(startTick: number, endTick: number): Promise<ScaleSelection>` | Selecciona el objeto de operación y obtenga la elección vinculada al estado del momento. |
| `stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object>` | Examinar las propuestas para la elección y crear transacciones de edición antes de la confirmación. |
| `commit(transaction: object): { revision: number; archive: ByteSequence; }` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. |
| `discard(transaction: object): boolean` | Descargar la edición previa. |
| `undo(): { revision: number; archive: ByteSequence; }` | Se cancelan las ediciones antes de la confirmación y se recuperan después. |

[Declaración](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing)

## DraftOwnedVelocityChange

[EN](../../../../en/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftownedvelocitychange)

**Cuándo usarla**　Comprueba qué notas cambiaría una propuesta de velocidad MIDI.

**Qué se obtiene**　Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
DraftOwnedVelocityChange
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `change: DraftVelocityChange` | — |

**Usado por** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L204)

## DraftScaleAddition

[EN](../../../../en/sdk/reference/typescript/tools.md#draftscaleaddition) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftscaleaddition) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftscaleaddition)

**Cuándo usarla**　Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.

**Qué se obtiene**　Compara el ID, el inicio y la duración con las escalas existentes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
DraftScaleAddition
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `tonic: { readonly step: string; readonly alter: number }` | — |
| `intervals: readonly number[]` | — |

**Usado por** [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L7)

## DraftScalePlacement

[EN](../../../../en/sdk/reference/typescript/tools.md#draftscaleplacement) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftscaleplacement) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftscaleplacement)

**Cuándo usarla**　Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.

**Qué se obtiene**　Compara el ID, el inicio y la duración con las escalas existentes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
DraftScalePlacement
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |

**Usado por** [readDraftScaleContext](tools.md#readdraftscalecontext) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L15)

## DraftSplitNote

[EN](../../../../en/sdk/reference/typescript/tools.md#draftsplitnote) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftsplitnote) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftsplitnote)

**Cuándo usarla**　Recibe una propuesta para dividir una nota sostenida en varios ataques.

**Qué se obtiene**　Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
DraftSplitNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `noteId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |

**Usado por** [parseDraftNoteSplits](tools.md#parsedraftnotesplits) · [stageDraftNoteSplits](tools.md#stagedraftnotesplits)

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L8)

## DraftToolParameter

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameter) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameter) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameter)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Parámetro expuesto por el permiso de lectura vigente del host.

~~~typescript
type DraftToolParameter = ParameterFields & ( { readonly type: "number"; readonly value?: number; readonly minimum: number; readonly maximum: number; readonly unit: string; readonly conversion?: { readonly kind: "linear"; readonly nativeUnit: string; readonly nativeMinimum: number; readonly nativeMaximum: number } } | { readonly type: "boolean"; readonly value?: boolean } | { readonly type: "choice"; readonly value?: string; readonly choices: readonly { readonly id: string; readonly label: string }[] } )
~~~

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L18)

## DraftToolParameterBlock

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameterblock)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Bloque de automatización emitido por el host, con un número de fotogramas positivo de tipo uint32.

~~~typescript
DraftToolParameterBlock
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `frameCount: number` | — |
| `linearParameterIds?: readonly string[]` | — |

**Usado por** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L5) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparametercatalog)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Instantánea tipada de un proyecto abierto, una instancia de plug-in y una revisión del catálogo.

~~~typescript
DraftToolParameterCatalog
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `instanceId: string` | — |
| `projectRevision: number` | — |
| `catalogRevision: number` | — |
| `plugin: { readonly format: string; readonly pluginId: string }` | — |
| `parameters: readonly DraftToolParameter[]` | — |

**Usado por** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog)

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameterdecision)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Resultado de validar una propuesta tipada antes de confirmarla y enviarla al componente nativo.

~~~typescript
type DraftToolParameterDecision = "checked" | "unchanged" | "invalid-proposal" | "wrong-target" | "denied" | "stale" | "catalog-changed" | "invalid-value" | "stale-block" | "invalid-point"
~~~

**Usado por** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L12) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolTake

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttooltake) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttooltake) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttooltake)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
DraftToolTake
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |
| `notes: readonly { readonly id: string; readonly velocity?: number; readonly velocityDeviation?: number; readonly [field: string]: unknown; }[]` | — |

**Usado por** [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L7)

## DraftVelocityChange

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitychange) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitychange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitychange)

**Cuándo usarla**　Comprueba qué notas cambiaría una propuesta de velocidad MIDI.

**Qué se obtiene**　Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
DraftVelocityChange
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `noteId: string` | — |
| `before: number \| null` | — |
| `after: number` | — |

**Usado por** [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) · [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) · [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L19) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityCompRegion

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitycompregion)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type DraftVelocityCompRegion = | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number; readonly takeId: string; readonly clipId: string } | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number }
~~~

**Usado por** [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L80)

## DraftVelocityHost

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityhost) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityhost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityhost)

**Cuándo usarla**　Gestiona desde el anfitrión las vistas previas, confirmaciones y deshacer de cambios de velocidad MIDI.

**Qué se obtiene**　Mantén cada propuesta vinculada a su proyecto y revisión desde la selección hasta deshacer.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

En memoria, la referencia de alojamiento para una instancia de proyecto y una toma editable.

~~~typescript
DraftVelocityHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(take: DraftToolTake): DraftVelocityHost` | — |
| `snapshot(): { revision: number; take: DraftToolTake; }` | En la pantalla de edición se muestra el estado y la modificación que el anfitrión mantiene actualmente. |
| `select(noteIds: readonly string[]): Selection` | Selecciona el objeto de operación y obtenga la elección vinculada al estado del momento. |
| `stage(selection: Selection, changes: readonly DraftVelocityChange[]): object` | Examinar las propuestas para la elección y crear transacciones de edición antes de la confirmación. |
| `commit(transaction: object): { revision: number; take: DraftToolTake; }` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. |
| `discard(transaction: object): boolean` | Descargar la edición previa. |
| `undo(): { revision: number; take: DraftToolTake; }` | Se cancelan las ediciones antes de la confirmación y se recuperan después. |

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityownernotes)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
DraftVelocityOwnerNotes
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `notes: readonly DraftVelocityScopeNote[]` | — |
| `selectedNoteIds?: readonly string[]` | — |

**Usado por** [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L194)

## DraftVelocityOwnerSpan

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityownerspan)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
DraftVelocityOwnerSpan
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `startTick: number` | — |
| `endTick: number` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |

**Usado por** [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) · [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) · [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) · [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L72)

## DraftVelocityScopeNote

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityscopenote)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
DraftVelocityScopeNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `velocity?: number \| null` | — |

**Usado por** [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L66)

## DraftVelocityWriteTarget

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitywritetarget)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
DraftVelocityWriteTarget
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `targetTrackId: string` | — |
| `targetClipId: string` | — |

**Usado por** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L199)

## draftVst3ToolDiscoveryId

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[EN](../../../../en/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [JA](../../../../ja/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#encodedraftscalecontext)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo codifica los campos de solicitud de revisión pública 1 para IScaleProposal.

~~~typescript
encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array
~~~

**Llamada** `encodeDraftScaleContext(context)`

**Devuelve** `Uint8Array`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L280)

## encodeDraftToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [JA](../../../../ja/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Encode una operación acordada con los bajos de entrada JSON originales del llamador.

~~~typescript
encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array
~~~

**Llamada** `encodeDraftToolProposalRequest(host, tool, target, features, operation, input)`

**Devuelve** `Uint8Array`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[EN](../../../../en/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [JA](../../../../ja/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks)

**Cuándo usarla**　Rastrea una nota del montaje hasta la toma original.

**Qué se obtiene**　Usa la correspondencia entre toma y salida para identificar la nota que debes editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lea los enlaces declarados de fuente a salida de Comps seleccionados en orden.

~~~typescript
inspectDraftCoreCompNoteLinks(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string): Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>
~~~

**Llamada** `inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)`

**Devuelve** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[EN](../../../../en/sdk/reference/typescript/tools.md#negotiatedrafttool) · [JA](../../../../ja/sdk/reference/typescript/tools.md#negotiatedrafttool) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#negotiatedrafttool)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Seleccione el contrato compartido y las operaciones para el objetivo host actual.

~~~typescript
negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[]; }> | null
~~~

**Llamada** `negotiateDraftTool(host, tool, target, features)`

**Devuelve** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L176)

## parseDraftGlobalMixInventory

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory)

**Cuándo usarla**　Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión.

**Qué se obtiene**　Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Verifica el inventario del canal local o MCP antes de seleccionar pistas o dispositivos.

~~~typescript
parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory
~~~

**Llamada** `parseDraftGlobalMixInventory(source)`

**Devuelve** `DraftGlobalMixInventory`

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [Contrato de la operación](../../API_REFERENCE.md#read-a-global-mix-inventory) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftnotesplits)

**Cuándo usarla**　Recibe una propuesta para dividir una nota sostenida en varios ataques.

**Qué se obtiene**　Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Verifique los ataques propuestos contra la snapshot del anfitrión de los intervalos de nota seleccionados.

~~~typescript
parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[]
~~~

**Llamada** `parseDraftNoteSplits(source, selectedNotes)`

**Devuelve** `readonly DraftNoteSplit[]`

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L363)

## parseDraftScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftscaleadditions)

**Cuándo usarla**　Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.

**Qué se obtiene**　Compara el ID, el inicio y la duración con las escalas existentes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Decodificar las adiciones para una gama de puntuaciones semi-abiertas propiedad de host.

~~~typescript
parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[]
~~~

**Llamada** `parseDraftScaleAdditions(source, startTick, endTick)`

**Devuelve** `readonly DraftScaleAddition[]`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttooldescription)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Descifrar el descriptor limitado UTF-8 antes de intentar negociar.

~~~typescript
parseDraftToolDescription(source: Uint8Array): ToolCapabilities
~~~

**Llamada** `parseDraftToolDescription(source)`

**Devuelve** `ToolCapabilities`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Lee un catálogo de parámetros en borrador sujeto a límites y valida los valores según los dominios declarados.

~~~typescript
parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog
~~~

**Llamada** `parseDraftToolParameterCatalog(source)`

**Devuelve** `DraftToolParameterCatalog`

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [Contrato de la operación](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo valide el envase de solicitud común. Los adaptadores de operación validan la entrada.

~~~typescript
parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest
~~~

**Llamada** `parseDraftToolProposalRequest(source)`

**Devuelve** `ToolProposalRequest`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftvelocitychanges)

**Cuándo usarla**　Comprueba qué notas cambiaría una propuesta de velocidad MIDI.

**Qué se obtiene**　Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo los cambios propuestos. La selección y la identidad del proyecto pertenecen al anfitrión.

~~~typescript
parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[]
~~~

**Llamada** `parseDraftVelocityChanges(source)`

**Devuelve** `readonly DraftVelocityChange[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [Contrato de la operación](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L292)

## planDraftVelocityClipEdits

[EN](../../../../en/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#plandraftvelocityclipedits)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Binde a los candidatos de acogida validados a destinos de puntuación directos explícitos.

~~~typescript
planDraftVelocityClipEdits(candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[], proposals: readonly DraftOwnedVelocityChange[]): readonly DraftClipVelocityEdit[]
~~~

**Llamada** `planDraftVelocityClipEdits(candidates, targets, proposals)`

**Devuelve** `readonly DraftClipVelocityEdit[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[EN](../../../../en/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [JA](../../../../ja/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch)

**Cuándo usarla**　Revisar los cambios de varios dispositivos antes de confirmarlos.

**Qué se obtiene**　Coteja las revisiones y los valores y muestra la decisión por destino y por lote.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Comprueba los parámetros indicados frente a los valores y permisos actuales del catálogo antes de revisar el lote.

~~~typescript
previewDraftGlobalMixBatch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest): DraftGlobalMixBatchPreview
~~~

**Llamada** `previewDraftGlobalMixBatch(inventory, request)`

**Devuelve** `DraftGlobalMixBatchPreview`

[Declaración](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsyncclient) · [JA](../../../../ja/sdk/reference/typescript/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsyncclient)

**Cuándo usarla**　Para actualizar la vista de la parte trasera de la herramienta, desea eliminar las respuestas retrasadas.

**Qué se obtiene**　Sólo se puede utilizar una vista completa que coincide con las últimas notificaciones y suscripciones, para desactivar la vista en el momento del corte.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Siga la última vista leible para una suscripción de herramientas. Crear un nuevo cliente en la reconectada.

~~~typescript
ProjectSyncClient
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(initial: ProjectSyncSnapshot): ProjectSyncClient` | — |
| `get snapshot: ProjectSyncSnapshot \| undefined` | Una vista fresca, inaccesible mientras un refresco está pendiente o después de desconectarse. |
| `notify(notice: Omit<ProjectSyncSnapshot, "view">): boolean` | Aplique un aviso más nuevo y esconde la vista de la roca; ignore duplicados y otras suscripciones. |
| `readRequest(): Omit<ProjectSyncSnapshot, "view"> \| undefined` | La suscripción y la revisión mínima para pasar al lector de snapshot del anfitrión. |
| `accept(snapshot: ProjectSyncSnapshot): boolean` | El anfitrión acepta las propuestas que confirman los permisos y el alcance de la redacción. Aceptar una respuesta completa sólo si satisface el último refresco destacado. |
| `disconnect(): void` | Esconde la vista y ignore todas las respuestas tardías para esta conexión. |

[Declaración](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [Contrato de la operación](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsynchost) · [JA](../../../../ja/sdk/reference/typescript/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsynchost)

**Cuándo usarla**　Quiero informar la edición confirmada a varias herramientas que abren la misma canción.

**Qué se obtiene**　Ofrece una vista permitida para cada suscripción y le informa de las últimas modificaciones. La edición y el lanzamiento de los huéspedes cuando se confirme que Undo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Serio, en proceso Project Sync alojado para un proyecto abierto únicamente identificado.

~~~typescript
ProjectSyncHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(instanceId: string, views: ReadonlyMap<string, ByteSequence>): ProjectSyncHost` | — |
| `get projectRevision: number` | — |
| `subscribe(scope: string): ProjectSyncSnapshot` | Registrar un alcance autorizado por el anfitrión y devolver su snapshot inicial en una sola operación. |
| `replaceSubscription(subscriptionId: string, scope: string): ProjectSyncSnapshot` | Sustituye una suscripción activa y devuelve solo la vista recién autorizada de la revisión actual. |
| `notice(subscriptionId: string, afterRevision: number): Omit<ProjectSyncSnapshot, "view"> \| undefined` | Devolver el último aviso coalesado sin consumirlo; los llamadores sondeos fuera de audio y UI foco. |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. Lea la visión autorizada completa en la actual revisión. |
| `publishCommitted(expectedRevision: number, views: ReadonlyMap<string, ByteSequence>): number` | Publica todas las proyecciones de una edición comprometida o Undo. No-op y los editores rechazados no deben llamar esto. |
| `unsubscribe(subscriptionId: string): void` | Revoca una suscripción. La reinscripción es un nuevo identificador. |
| `close(): void` | Se cierra la conexión con el archivo SQLite terminado. Terminar todas las suscripciones y rechazar las lecturas posteriores. |

[Declaración](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [Contrato de la operación](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [JA](../../../../ja/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsyncsnapshot)

**Cuándo usarla**　En este caso, se recomienda revisar el armonio fuera de la línea de referencia.

**Qué se obtiene**　Obtenga una vista especial de lectura asociada con el ID de suscripción y la modificación.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
ProjectSyncSnapshot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `subscriptionId: string` | — |
| `projectRevision: number` | — |
| `view: ByteSequence` | — |

[Declaración](../../../../../../sdk/typescript/src/tool-project-sync.ts#L4) · [Contrato de la operación](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## readDraftScaleContext

[EN](../../../../en/sdk/reference/typescript/tools.md#readdraftscalecontext) · [JA](../../../../ja/sdk/reference/typescript/tools.md#readdraftscalecontext) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#readdraftscalecontext)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Lea los placementos de armonía central interseccionados en su orden autorizado.

~~~typescript
readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number): { original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }
~~~

**Llamada** `readDraftScaleContext(source, maxByteLength, startTick, endTick)`

**Devuelve** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L280)

## resolveDraftCoreCompOutputNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes)

**Cuándo usarla**　Rastrea una nota del montaje hasta la toma original.

**Qué se obtiene**　Usa la correspondencia entre toma y salida para identificar la nota que debes editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Localizar notas explicitamente seleccionadas en los Clips de salida autorizados de la Comp seleccionada.

~~~typescript
resolveDraftCoreCompOutputNotes(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[]): readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]
~~~

**Llamada** `resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)`

**Devuelve** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los grupos de toma de núcleo antes de ver un Comp seleccionado por el anfitrión.

~~~typescript
resolveDraftCoreVelocityCompSpans(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**Llamada** `resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)`

**Devuelve** `readonly DraftVelocityOwnerSpan[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de la lista de regiones seleccionadas por el alojamiento de Core Comp a espanas de propiedad editables.

~~~typescript
resolveDraftVelocityCompSpans(trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**Llamada** `resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)`

**Devuelve** `readonly DraftVelocityOwnerSpan[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolver los candidatos de nota para cada intervalo de propiedad adoptado.

~~~typescript
resolveDraftVelocityOwnerNotes(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[], owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number): readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]
~~~

**Llamada** `resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)`

**Devuelve** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Partición de un rango de edición utilizando la propiedad adoptada de Take/Clip del anfitrión.

~~~typescript
resolveDraftVelocityOwnerSpans(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[]): readonly DraftVelocityOwnerSpan[]
~~~

**Llamada** `resolveDraftVelocityOwnerSpans(startTick, endTick, spans)`

**Devuelve** `readonly DraftVelocityOwnerSpan[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityscope)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resuelve una gama de alojamiento en el Active Take sin materializar las velocidades perdidas.

~~~typescript
resolveDraftVelocityScope(notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number, selectedNoteIds?: readonly string[]): readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]
~~~

**Llamada** `resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)`

**Devuelve** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolve un Córdoba Core o Sección por ID en los tics de puntuación.

~~~typescript
resolveDraftVelocityTargetRange(source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string, bounds?: { readonly startTick: number; readonly endTick: number }): Readonly<{ startTick: number; endTick: number; }> | null
~~~

**Llamada** `resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)`

**Devuelve** `Readonly<{ startTick: number; endTick: number; }> | null`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[EN](../../../../en/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [JA](../../../../ja/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Selecciona parámetros existentes de una captura validada sin editar el proyecto.

~~~typescript
selectDraftGlobalMixParameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery = {}): DraftGlobalMixParameterSelection
~~~

**Llamada** `selectDraftGlobalMixParameters(inventory, query)`

**Devuelve** `DraftGlobalMixParameterSelection`

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [Contrato de la operación](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#stagedraftnotesplits)

**Cuándo usarla**　Asigna ID a las partes de una nota y comprueba conflictos antes de confirmar.

**Qué se obtiene**　Obtén un plan que conserva el ID original en la primera nota y asigna ID nuevos a las restantes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Asignar los IDs proporcionados por el anfitrión a una propuesta en la misma revisión del proyecto.

~~~typescript
stageDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number, reservedIds: readonly string[], newNoteIds: readonly string[]): readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]
~~~

**Llamada** `stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)`

**Devuelve** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [JA](../../../../ja/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#stagedraftscaleadditions)

**Cuándo usarla**　Comprueba si hay conflictos con escalas o ediciones antes de insertar una escala.

**Qué se obtiene**　Entrega al anfitrión una propuesta comprobada en cuanto a revisión, ID y solapamiento de intervalos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Adiciones de etapa contra la revisión actual del anfitrión y los placementos de escala existentes.

~~~typescript
stageDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number, existing: readonly DraftScalePlacement[]): readonly DraftScaleAddition[]
~~~

**Llamada** `stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)`

**Devuelve** `readonly DraftScaleAddition[]`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## ToolCapabilities

[EN](../../../../en/sdk/reference/typescript/tools.md#toolcapabilities) · [JA](../../../../ja/sdk/reference/typescript/tools.md#toolcapabilities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#toolcapabilities)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
ToolCapabilities
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revisions: readonly number[]` | — |
| `operations: readonly ToolOperation[]` | — |

**Usado por** [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) · [negotiateDraftTool](tools.md#negotiatedrafttool) · [parseDraftToolDescription](tools.md#parsedrafttooldescription)

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L19)

## ToolOperation

[EN](../../../../en/sdk/reference/typescript/tools.md#tooloperation) · [JA](../../../../ja/sdk/reference/typescript/tools.md#tooloperation) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#tooloperation)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
ToolOperation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `operation: string` | — |
| `target: string` | — |
| `requiredHostFeatures: readonly string[]` | — |

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L13)

## ToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#toolproposalrequest) · [JA](../../../../ja/sdk/reference/typescript/tools.md#toolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#toolproposalrequest)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~typescript
ToolProposalRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: number` | — |
| `operation: string` | — |
| `target: string` | — |
| `input: unknown` | — |

**Usado por** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L24)

## writeDraftCoreCompOutputVelocities

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities)

**Cuándo usarla**　Ajusta las velocidades de las notas de salida de un montaje aceptado.

**Qué se obtiene**　Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepare una velocidad-sólo editar a las fuentes autorizadas explicitamente seleccionadas de Comp.

~~~typescript
writeDraftCoreCompOutputVelocities(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Llamada** `await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorenotesplits)

**Cuándo usarla**　Divide una nota sostenida de una partitura .ostf y deja huecos para silencios.

**Qué se obtiene**　Obtén Core con la nota del clip dividida. Define el inicio, el fin y la velocidad de cada ataque.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![El piano roll divide el sonido de pitch 60 en dos sonidos de la misma altura.](../../../../../images/api/es/note-split.svg)

En este Core independiente, la nota sostenida de los ticks 800 a 1040 se divide en dos de la misma altura, de 800 a 900 y de 920 a 1040. Entre las dos quedan 20 ticks de silencio.

Prepare un edito para dirigir Notas en una base standalone Core 5.4 Score.

~~~typescript
writeDraftCoreNoteSplits(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Llamada** `await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L366)

## writeDraftCoreNoteVelocities

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorenotevelocities)

**Cuándo usarla**　Ajusta los acentos de las notas seleccionadas en una partitura .ostf suelta.

**Qué se obtiene**　Obtén Core con las velocidades modificadas en las notas que pertenecen directamente al clip. Se conservan altura, inicio y duración.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comparar las velocidades de 3 sonidos. Sólo los dos sonidos que elegimos cambian.](../../../../../images/api/es/velocity.svg)

En este Core independiente, la velocidad de la primera nota pasa de 60 a 70. La segunda no tenía velocidad guardada y recibe 50. La nota fuera de la selección conserva 55.

Prepara un edito de núcleo independiente para notas de clip directas explicitamente seleccionadas.

~~~typescript
writeDraftCoreNoteVelocities(source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>
~~~

**Llamada** `writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)`

**Devuelve** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L42)

## writeDraftCoreScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorescaleadditions)

**Cuándo usarla**　Guarda la escala acordada para que otra aplicación la lea sin la herramienta.

**Qué se obtiene**　Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Construye un puntuación independiente con sólo la línea de escala seleccionada extendida.

~~~typescript
writeDraftCoreScaleAdditions(source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number, startTick: number, endTick: number, proposal: Uint8Array): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Llamada** `await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L370)

## writeDraftCoreVelocityBatch

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara un candidato para los propietarios directos distintivos de Clip en un punteado.

~~~typescript
writeDraftCoreVelocityBatch(source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Llamada** `await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
