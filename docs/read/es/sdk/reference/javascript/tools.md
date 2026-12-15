<a id="javascript--discover-tools-and-propose-edits"></a>
# JavaScript · Descubrir herramientas y proponer ediciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/tools.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/tools.md)



Descubrir herramientas y proponer ediciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo. | Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host. |
| [DraftOstfpScaleHost](#draftostfpscalehost) | Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión. | Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada. |
| [DraftVelocityHost](#draftvelocityhost) | Gestiona desde el anfitrión las vistas previas, confirmaciones y deshacer de cambios de velocidad MIDI. | Mantén cada propuesta vinculada a su proyecto y revisión desde la selección hasta deshacer. |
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
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | Ajusta las velocidades de las notas de salida de un montaje aceptado. | Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas. |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | Dividir una nota escrita en una partitura independiente. | Obtén Core con la nota del clip dividida. Define el inicio, el fin y la velocidad de cada ataque. |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | Ajustar los acentos de las notas seleccionadas en una partitura independiente. | Obtén Core con las velocidades modificadas en las notas que pertenecen directamente al clip. Se conservan altura, inicio y duración. |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | Guarda la escala acordada para que otra aplicación la lea sin la herramienta. | Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado. |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |

## checkDraftToolParameterProposal

[EN](../../../../en/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal) · [JA](../../../../ja/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal)

**Cuándo usarla**　Comprueba los permisos, el valor y el momento de un cambio de parámetro propuesto antes de aplicarlo.

**Qué se obtiene**　Indica si el catálogo autorizado vigente permite la vista previa y, si se rechaza, explica el motivo. Valida los puntos de automatización frente al bloque emitido por el host.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Valida una propuesta inmediata o limitada a un bloque con el catálogo autorizado vigente del host.

~~~js
checkDraftToolParameterProposal(catalog, request, block)
~~~

**Devuelve** `DraftToolParameterDecision`

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [Contrato de la operación](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/javascript/tools.md#draftostfpscalehost) · [JA](../../../../ja/sdk/reference/javascript/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftostfpscalehost)

**Cuándo usarla**　Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión.

**Qué se obtiene**　Conserva la revisión de la selección y el estado del proyecto para distinguir una propuesta de una edición guardada.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Host en memoria para un documento OSTFP. El cliente posee un almacenamiento duradero.

~~~js
DraftOstfpScaleHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new DraftOstfpScaleHost(source, limits, options)` | — |
| `instance.snapshot()` | En la pantalla de edición se muestra el estado y la modificación que el anfitrión mantiene actualmente. |
| `instance.select(startTick, endTick)` | Selecciona el objeto de operación y obtenga la elección vinculada al estado del momento. |
| `instance.stage(selection, proposal)` | Examinar las propuestas para la elección y crear transacciones de edición antes de la confirmación. |
| `instance.commit(transaction)` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. |
| `instance.discard(transaction)` | Descargar la edición previa. |
| `instance.undo()` | Se cancelan las ediciones antes de la confirmación y se recuperan después. |

[Declaración](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing)

## DraftVelocityHost

[EN](../../../../en/sdk/reference/javascript/tools.md#draftvelocityhost) · [JA](../../../../ja/sdk/reference/javascript/tools.md#draftvelocityhost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftvelocityhost)

**Cuándo usarla**　Gestiona desde el anfitrión las vistas previas, confirmaciones y deshacer de cambios de velocidad MIDI.

**Qué se obtiene**　Mantén cada propuesta vinculada a su proyecto y revisión desde la selección hasta deshacer.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

En memoria, la referencia de alojamiento para una instancia de proyecto y una toma editable.

~~~js
DraftVelocityHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new DraftVelocityHost(take)` | — |
| `instance.snapshot()` | En la pantalla de edición se muestra el estado y la modificación que el anfitrión mantiene actualmente. |
| `instance.select(noteIds)` | Selecciona el objeto de operación y obtenga la elección vinculada al estado del momento. |
| `instance.stage(selection, changes)` | Examinar las propuestas para la elección y crear transacciones de edición antes de la confirmación. |
| `instance.commit(transaction)` | La redacción que se está preparando se adaptará a la situación actual y obtendrá los resultados. |
| `instance.discard(transaction)` | Descargar la edición previa. |
| `instance.undo()` | Se cancelan las ediciones antes de la confirmación y se recuperan después. |

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## draftVst3ToolDiscoveryId

[EN](../../../../en/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid) · [JA](../../../../ja/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~js
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[EN](../../../../en/sdk/reference/javascript/tools.md#encodedraftscalecontext) · [JA](../../../../ja/sdk/reference/javascript/tools.md#encodedraftscalecontext) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#encodedraftscalecontext)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo codifica los campos de solicitud de revisión pública 1 para IScaleProposal.

~~~js
encodeDraftScaleContext(context)
~~~

**Devuelve** `Uint8Array`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

[EN](../../../../en/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest) · [JA](../../../../ja/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Encode una operación acordada con los bajos de entrada JSON originales del llamador.

~~~js
encodeDraftToolProposalRequest(host, tool, target, features, operation, input)
~~~

**Devuelve** `Uint8Array`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[EN](../../../../en/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks) · [JA](../../../../ja/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks)

**Cuándo usarla**　Rastrea una nota del montaje hasta la toma original.

**Qué se obtiene**　Usa la correspondencia entre toma y salida para identificar la nota que debes editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lea los enlaces declarados de fuente a salida de Comps seleccionados en orden.

~~~js
inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)
~~~

**Devuelve** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[EN](../../../../en/sdk/reference/javascript/tools.md#negotiatedrafttool) · [JA](../../../../ja/sdk/reference/javascript/tools.md#negotiatedrafttool) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#negotiatedrafttool)

**Cuándo usarla**　Muestra solo las herramientas que pueden editar la selección actual.

**Qué se obtiene**　Busca las coincidencias entre versiones, operaciones y destinos del anfitrión y de la herramienta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Seleccione el contrato compartido y las operaciones para el objetivo host actual.

~~~js
negotiateDraftTool(host, tool, target, features)
~~~

**Devuelve** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory)

**Cuándo usarla**　Consultar las conexiones de pistas y dispositivos en el inventario del anfitrión.

**Qué se obtiene**　Comprueba que los ID, las rutas y los catálogos coincidan en una única revisión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Verifica el inventario del canal local o MCP antes de seleccionar pistas o dispositivos.

~~~js
parseDraftGlobalMixInventory(source)
~~~

**Devuelve** `DraftGlobalMixInventory`

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [Contrato de la operación](../../API_REFERENCE.md#read-a-global-mix-inventory) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftnotesplits) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftnotesplits)

**Cuándo usarla**　Recibe una propuesta para dividir una nota sostenida en varios ataques.

**Qué se obtiene**　Lee el inicio, el final y la velocidad MIDI de cada fragmento de la nota original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Verifique los ataques propuestos contra la snapshot del anfitrión de los intervalos de nota seleccionados.

~~~js
parseDraftNoteSplits(source, selectedNotes)
~~~

**Devuelve** `readonly DraftNoteSplit[]`

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftscaleadditions) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftscaleadditions)

**Cuándo usarla**　Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.

**Qué se obtiene**　Compara el ID, el inicio y la duración con las escalas existentes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Decodificar las adiciones para una gama de puntuaciones semi-abiertas propiedad de host.

~~~js
parseDraftScaleAdditions(source, startTick, endTick)
~~~

**Devuelve** `readonly DraftScaleAddition[]`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedrafttooldescription) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedrafttooldescription) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttooldescription)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Descifrar el descriptor limitado UTF-8 antes de intentar negociar.

~~~js
parseDraftToolDescription(source)
~~~

**Devuelve** `ToolCapabilities`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog)

**Cuándo usarla**　Muestra los ajustes autorizados del plug-in con sus tipos y unidades.

**Qué se obtiene**　Devuelve los dominios de valores, opciones, conversiones, permisos y valores actuales validados para elegir una edición.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Lee un catálogo de parámetros en borrador sujeto a límites y valida los valores según los dominios declarados.

~~~js
parseDraftToolParameterCatalog(source)
~~~

**Devuelve** `DraftToolParameterCatalog`

[Declaración](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [Contrato de la operación](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo valide el envase de solicitud común. Los adaptadores de operación validan la entrada.

~~~js
parseDraftToolProposalRequest(source)
~~~

**Devuelve** `ToolProposalRequest`

[Declaración](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftvelocitychanges) · [JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftvelocitychanges) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftvelocitychanges)

**Cuándo usarla**　Comprueba qué notas cambiaría una propuesta de velocidad MIDI.

**Qué se obtiene**　Asocia cada nota con la velocidad propuesta y comprueba su selección y pertenencia.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Sólo los cambios propuestos. La selección y la identidad del proyecto pertenecen al anfitrión.

~~~js
parseDraftVelocityChanges(source)
~~~

**Devuelve** `readonly DraftVelocityChange[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [Contrato de la operación](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

[EN](../../../../en/sdk/reference/javascript/tools.md#plandraftvelocityclipedits) · [JA](../../../../ja/sdk/reference/javascript/tools.md#plandraftvelocityclipedits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#plandraftvelocityclipedits)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Binde a los candidatos de acogida validados a destinos de puntuación directos explícitos.

~~~js
planDraftVelocityClipEdits(candidates, targets, proposals)
~~~

**Devuelve** `readonly DraftClipVelocityEdit[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[EN](../../../../en/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch) · [JA](../../../../ja/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch)

**Cuándo usarla**　Revisar los cambios de varios dispositivos antes de confirmarlos.

**Qué se obtiene**　Coteja las revisiones y los valores y muestra la decisión por destino y por lote.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Comprueba los parámetros indicados frente a los valores y permisos actuales del catálogo antes de revisar el lote.

~~~js
previewDraftGlobalMixBatch(inventory, request)
~~~

**Devuelve** `DraftGlobalMixBatchPreview`

[Declaración](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/javascript/tools.md#projectsyncclient) · [JA](../../../../ja/sdk/reference/javascript/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#projectsyncclient)

**Cuándo usarla**　Para actualizar la vista de la parte trasera de la herramienta, desea eliminar las respuestas retrasadas.

**Qué se obtiene**　Sólo se puede utilizar una vista completa que coincide con las últimas notificaciones y suscripciones, para desactivar la vista en el momento del corte.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Siga la última vista leible para una suscripción de herramientas. Crear un nuevo cliente en la reconectada.

~~~js
ProjectSyncClient
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new ProjectSyncClient(initial)` | — |
| `instance.snapshot` | Una vista fresca, inaccesible mientras un refresco está pendiente o después de desconectarse. |
| `instance.notify(notice)` | Aplique un aviso más nuevo y esconde la vista de la roca; ignore duplicados y otras suscripciones. |
| `instance.readRequest()` | La suscripción y la revisión mínima para pasar al lector de snapshot del anfitrión. |
| `instance.accept(snapshot)` | El anfitrión acepta las propuestas que confirman los permisos y el alcance de la redacción. Aceptar una respuesta completa sólo si satisface el último refresco destacado. |
| `instance.disconnect()` | Esconde la vista y ignore todas las respuestas tardías para esta conexión. |

[Declaración](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [Contrato de la operación](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/javascript/tools.md#projectsynchost) · [JA](../../../../ja/sdk/reference/javascript/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#projectsynchost)

**Cuándo usarla**　Quiero informar la edición confirmada a varias herramientas que abren la misma canción.

**Qué se obtiene**　Ofrece una vista permitida para cada suscripción y le informa de las últimas modificaciones. La edición y el lanzamiento de los huéspedes cuando se confirme que Undo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Serio, en proceso Project Sync alojado para un proyecto abierto únicamente identificado.

~~~js
ProjectSyncHost
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new ProjectSyncHost(instanceId, views)` | — |
| `instance.projectRevision` | — |
| `instance.subscribe(scope)` | Registrar un alcance autorizado por el anfitrión y devolver su snapshot inicial en una sola operación. |
| `instance.replaceSubscription(subscriptionId, scope)` | Sustituye una suscripción activa y devuelve solo la vista recién autorizada de la revisión actual. |
| `instance.notice(subscriptionId, afterRevision)` | Devolver el último aviso coalesado sin consumirlo; los llamadores sondeos fuera de audio y UI foco. |
| `instance.read(subscriptionId, minimumRevision)` | Descarga los puntos de verificación almacenados en el espacio de nombre especificado. Lea la visión autorizada completa en la actual revisión. |
| `instance.publishCommitted(expectedRevision, views)` | Publica todas las proyecciones de una edición comprometida o Undo. No-op y los editores rechazados no deben llamar esto. |
| `instance.unsubscribe(subscriptionId)` | Revoca una suscripción. La reinscripción es un nuevo identificador. |
| `instance.close()` | Se cierra la conexión con el archivo SQLite terminado. Terminar todas las suscripciones y rechazar las lecturas posteriores. |

[Declaración](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [Contrato de la operación](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## readDraftScaleContext

[EN](../../../../en/sdk/reference/javascript/tools.md#readdraftscalecontext) · [JA](../../../../ja/sdk/reference/javascript/tools.md#readdraftscalecontext) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#readdraftscalecontext)

**Cuándo usarla**　Envía a una herramienta los acordes y escalas de los compases seleccionados.

**Qué se obtiene**　Lee los eventos armónicos que se solapan conservando sus intervalos y orden, y codifica ese contexto para solicitar una propuesta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Lea los placementos de armonía central interseccionados en su orden autorizado.

~~~js
readDraftScaleContext(source, maxByteLength, startTick, endTick)
~~~

**Devuelve** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes)

**Cuándo usarla**　Rastrea una nota del montaje hasta la toma original.

**Qué se obtiene**　Usa la correspondencia entre toma y salida para identificar la nota que debes editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Localizar notas explicitamente seleccionadas en los Clips de salida autorizados de la Comp seleccionada.

~~~js
resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)
~~~

**Devuelve** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los grupos de toma de núcleo antes de ver un Comp seleccionado por el anfitrión.

~~~js
resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)
~~~

**Devuelve** `readonly DraftVelocityOwnerSpan[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans)

**Cuándo usarla**　Edita velocidades MIDI en una selección que cambia de toma.

**Qué se obtiene**　Asocia cada intervalo del montaje con su toma para delimitar la edición.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de la lista de regiones seleccionadas por el alojamiento de Core Comp a espanas de propiedad editables.

~~~js
resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)
~~~

**Devuelve** `readonly DraftVelocityOwnerSpan[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolver los candidatos de nota para cada intervalo de propiedad adoptado.

~~~js
resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)
~~~

**Devuelve** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans)

**Cuándo usarla**　Separa una selección por la toma o pista propietaria.

**Qué se obtiene**　Obtén las notas y los intervalos de cada propietario antes de editar.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Partición de un rango de edición utilizando la propiedad adoptada de Take/Clip del anfitrión.

~~~js
resolveDraftVelocityOwnerSpans(startTick, endTick, spans)
~~~

**Devuelve** `readonly DraftVelocityOwnerSpan[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocityscope) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocityscope) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityscope)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resuelve una gama de alojamiento en el Active Take sin materializar las velocidades perdidas.

~~~js
resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)
~~~

**Devuelve** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange) · [JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange)

**Cuándo usarla**　Determina qué notas se pueden editar en una pista, toma o selección.

**Qué se obtiene**　Identifica el intervalo en ticks y las notas a las que se aplicará la propuesta de velocidad MIDI.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolve un Córdoba Core o Sección por ID en los tics de puntuación.

~~~js
resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)
~~~

**Devuelve** `Readonly<{ startTick: number; endTick: number; }> | null`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[EN](../../../../en/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters) · [JA](../../../../ja/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters)

**Cuándo usarla**　Filtrar un inventario de mezcla por pista y parámetro antes de proponer una edición.

**Qué se obtiene**　Obtener los ID coincidentes y sus revisiones de proyecto y catálogo.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Selecciona parámetros existentes de una captura validada sin editar el proyecto.

~~~js
selectDraftGlobalMixParameters(inventory, query)
~~~

**Devuelve** `DraftGlobalMixParameterSelection`

[Declaración](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [Contrato de la operación](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[EN](../../../../en/sdk/reference/javascript/tools.md#stagedraftnotesplits) · [JA](../../../../ja/sdk/reference/javascript/tools.md#stagedraftnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#stagedraftnotesplits)

**Cuándo usarla**　Asigna ID a las partes de una nota y comprueba conflictos antes de confirmar.

**Qué se obtiene**　Obtén un plan que conserva el ID original en la primera nota y asigna ID nuevos a las restantes.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Asignar los IDs proporcionados por el anfitrión a una propuesta en la misma revisión del proyecto.

~~~js
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)
~~~

**Devuelve** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[EN](../../../../en/sdk/reference/javascript/tools.md#stagedraftscaleadditions) · [JA](../../../../ja/sdk/reference/javascript/tools.md#stagedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#stagedraftscaleadditions)

**Cuándo usarla**　Comprueba si hay conflictos con escalas o ediciones antes de insertar una escala.

**Qué se obtiene**　Entrega al anfitrión una propuesta comprobada en cuanto a revisión, ID y solapamiento de intervalos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Adiciones de etapa contra la revisión actual del anfitrión y los placementos de escala existentes.

~~~js
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)
~~~

**Devuelve** `readonly DraftScaleAddition[]`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## writeDraftCoreCompOutputVelocities

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities) · [JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities)

**Cuándo usarla**　Ajusta las velocidades de las notas de salida de un montaje aceptado.

**Qué se obtiene**　Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepare una velocidad-sólo editar a las fuentes autorizadas explicitamente seleccionadas de Comp.

~~~js
await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorenotesplits) · [JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorenotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorenotesplits)

**Cuándo usarla**　Divide una nota sostenida de una partitura .ostf y deja huecos para silencios.

**Qué se obtiene**　Obtén Core con la nota del clip dividida. Define el inicio, el fin y la velocidad de cada ataque.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![El piano roll divide el sonido de pitch 60 en dos sonidos de la misma altura.](../../../../../images/api/es/note-split.svg)

En este Core independiente, la nota sostenida de los ticks 800 a 1040 se divide en dos de la misma altura, de 800 a 900 y de 920 a 1040. Entre las dos quedan 20 ticks de silencio.

Prepare un edito para dirigir Notas en una base standalone Core 5.4 Score.

~~~js
await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) · [JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorenotevelocities)

**Cuándo usarla**　Ajusta los acentos de las notas seleccionadas en una partitura .ostf suelta.

**Qué se obtiene**　Obtén Core con las velocidades modificadas en las notas que pertenecen directamente al clip. Se conservan altura, inicio y duración.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comparar las velocidades de 3 sonidos. Sólo los dos sonidos que elegimos cambian.](../../../../../images/api/es/velocity.svg)

En este Core independiente, la velocidad de la primera nota pasa de 60 a 70. La segunda no tenía velocidad guardada y recibe 50. La nota fuera de la selección conserva 55.

Prepara un edito de núcleo independiente para notas de clip directas explicitamente seleccionadas.

~~~js
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorescaleadditions) · [JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorescaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorescaleadditions)

**Cuándo usarla**　Guarda la escala acordada para que otra aplicación la lea sin la herramienta.

**Qué se obtiene**　Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Construye un puntuación independiente con sólo la línea de escala seleccionada extendida.

~~~js
await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch) · [JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara un candidato para los propietarios directos distintivos de Clip en un punteado.

~~~js
await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
