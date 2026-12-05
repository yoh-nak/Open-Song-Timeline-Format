# Catálogo de parámetros de OSTF Tools

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**Borrador de desarrollo · Traducción asistida**

El host expone la vista autorizada de los parámetros de una instancia en un proyecto.

`revision` identifica el contrato del catálogo (1). `projectId` e `instanceId` identifican el destino. `projectRevision` y `catalogRevision` indican las revisiones actuales. `plugin.format` y `plugin.pluginId` identifican el formato y el producto.

Cada elemento de `parameters[]` tiene `id`, `name` y un `description` opcional. `semantic` puede indicar el ID semántico y su procedencia (`vendor`, `adapter`, `host`). `access` contiene permisos independientes `read`, `write`, `automate` y `modulate`. `value` aparece cuando se autoriza la lectura.

`number` tiene `minimum` y `maximum` finitos y `unit`. Una `conversion` opcional usa `kind: "linear"`, `nativeUnit`, `nativeMinimum` y `nativeMaximum` para describir la correspondencia lineal. `boolean` tiene un valor lógico. `choice` usa un `id` de `choices` y muestra su `label`.

El SDK lee hasta 65 536 bytes de JSON UTF-8 y rechaza claves o ID duplicados, campos desconocidos y valores incompatibles con el tipo o el permiso. Antes de aplicar el cambio, el host comprueba el destino, las revisiones y los permisos, y el adaptador comprueba el intervalo y la precisión nativos.

La referencia de Windows expresa en porcentaje el valor normalizado de VST3 y la ganancia lineal de CLAP. Los dos SDK cotejan los valores antes y después de aplicar el cambio y tras deshacerlo. Un JSON compartido cubre los tipos lógico y de selección. [Ejemplo ejecutable](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

[Texto original](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="typed-edit-proposal-reference"></a>

Los SDK de TypeScript y Python aplican estas comprobaciones sobre la propuesta decodificada y el catálogo autorizado vigente. [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## Comprobar las propuestas tipadas

`set-typed-plugin-parameter` · `plugin-parameter`

`projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, `after`.

Indique la unidad publicada para valores numéricos. Aplicar una propuesta comprobada requiere confirmación y una nueva comprobación en el adaptador. La operación numérica anterior sigue disponible. [`set-plugin-parameter`](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

El interruptor de prueba CLAP asigna explícitamente sus valores nativos 0 y 1 a valores booleanos JSON. Un intervalo de dos valores por sí solo carece de significado semántico. [Prueba booleana](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Los ID son independientes de los nombres y del orden de presentación. El adaptador asigna cada ID a su valor nativo. [Prueba de opciones](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="routing-edits-to-multiple-instances"></a>
### Dirigir ediciones a varias instancias

El host de referencia enumera instancias visibles y comprueba que la propuesta corresponde a la instancia seleccionada. Ambos formatos comparten la revisión del proyecto. Deshacer vuelve a comprobar los permisos de lectura y escritura. [VST3 / CLAP](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El listado y la recuperación de resultados se limitan a cada cliente local. El cliente puede deshacer su última edición elegible. Al cerrar la conexión, sus permisos caducan y los demás clientes conservan el proyecto y la revisión actual.

El host vincula los permisos de los dispositivos con una suscripción autorizada a Project Sync. Sustituir o cerrar la suscripción revoca la conexión anterior. Una conexión nueva tiene sus propios resultados de edición.

Una nueva aplicación o acción de Deshacer publica su revisión una vez. Los reintentos y las solicitudes rechazadas no publican otra revisión. Si falla la captura, el host reintenta la publicación.

La referencia guarda cada dispositivo en el mismo punto de control. Deshacer recupera exactamente el ZIP inmediatamente anterior. [OSTFP](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

La ruta guardada identifica primero el canal y el dispositivo. Luego valida el formato y el ID del producto antes de restaurar el estado.

En la recarga externa se validan todos los vínculos y se restauran todos los dispositivos antes de publicar. Si la restauración falla, se revierten los dispositivos y se conserva la vista anterior. [OSTFP](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Si un guardado más reciente reemplaza al que se estaba restaurando, el host revierte la restauración y no publica la vista superada. La reapertura usa la última revisión guardada.

Si también falla la reversión, se revocan los accesos y la recuperación de resultados de la sesión cerrada. La nueva sesión parte del punto de control guardado.

<a id="block-scoped-automation-proposal-reference"></a>

## Propuesta de automatización por bloque

`automate-typed-plugin-parameter` · `plugin-parameter` · `blockId` · `points[{frameOffset, value}]`

El host vincula el ID a un bloque de procesamiento, su reloj y su alcance. Los desplazamientos son enteros en muestras, empiezan en cero, aumentan estrictamente y son menores que la longitud del bloque. Cada valor dura hasta el siguiente punto o hasta el fin del bloque. El host comprueba los permisos de lectura y automatización, el valor actual, las revisiones y el ID del bloque, y vuelve a comprobarlos antes de aplicar un cambio confirmado. [Prueba compartida](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## Reemplazar un punto de automatización guardado

Indique la identidad exacta del ZIP, el ID de la pista, un tick de origen entero existente y un valor normalizado entre 0 y 1. El SDK cambia un punto escalonado y el resumen criptográfico de Production. Conserva el resto de Production, la partitura, el estado y los recursos. [Prueba](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

El SDK de desarrollo también puede insertar un punto normalizado en un Source Tick libre del mismo tipo de carril. Una posición ocupada se rechaza y el host conserva el ZIP base para Deshacer. [SDK API](../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

La eliminación retira un punto existente y conserva el carril. El carril debe retener al menos un punto. Antes del nuevo primer punto no se resuelve el valor base del dispositivo. [SDK API](../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>

### Negociar una edición persistente

`edit-saved-device-automation-point` · `saved-device-automation-point` · `edit-transaction` · `saved-automation-edit`

`projectId`, `baseRevision`, `baseSha256`, `laneId`, `atTick`, `before`, `after`

Ambos SDK codifican la misma edición. El host comprueba la pista y el tick autorizados, la revisión, el resumen del archivo y el valor anterior. Al confirmar, vuelve a comprobar el permiso y guarda de forma condicional. La propuesta que pierde un conflicto de guardado no obtiene un recibo para deshacer.

La inserción usa `insert-saved-device-automation-point`, el mismo destino y las funciones `edit-transaction` y `saved-automation-insert`. Su campo `before` es `null` cuando el tick está libre. El host verifica el ZIP revisado y rechaza un tick ocupado o una inserción que pierda la carrera. [Ejemplo](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

El Tool VST3 de referencia también devuelve propuestas de inserción por la interfaz nativa. El host comprueba que la posición siga libre antes del guardado.

La eliminación usa `remove-saved-device-automation-point` y `saved-automation-remove`. La propuesta incluye el valor revisado en `before` y JSON `null` en `after`. El host comprueba la revisión y el punto antes del guardado. [Reproducción](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### Actualizar los puntos después de confirmar

Los dos SDK extraen puntos con permisos limitados de los estados confirmados en SQLite. La edición y su reversión notifican las revisiones 2 y 3. Una vista previa, una denegación o una propuesta obsoleta no generan avisos. Si hay conflicto, solo se notifica el guardado ganador. Reducir el alcance invalida las respuestas anteriores. [Sincronizar la automatización tras guardar](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

En Windows añada las rutas del ejecutable de prueba y del módulo Sync. Dos instancias VST3 reproducen las siete etapas de cada SDK y comprueban los datos exactos, las respuestas tardías y las suscripciones revocadas.

<a id="vst3-proposal-round-trip"></a>

#### Intercambio de propuestas con VST3

El host envía los seis campos de selección por la ABI. El módulo devuelve una propuesta con el valor nuevo. Los dos SDK y la respuesta nativa producen los mismos bytes. El host verifica el contexto, autoriza y guarda la edición aceptada. [Solicitar una edición guardada a VST3](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

Un guardado competidor de CLAP avanza la revisión. La propuesta nueva de VST3 conserva ese guardado. Deshacer restaura el ZIP exacto de CLAP y vuelve a avanzar la revisión. La propuesta anterior sigue obsoleta aunque coincida el resumen.

La prueba de Windows también reproduce las siete etapas del guardado competidor en dos instancias VST3. Las revisiones 2 a 5 actualizan la vista. El conflicto y el reintento obsoleto no vuelven a leer datos.

La vista de inserción usa `normalizedValue: null` si el tick solicitado está libre. La inserción, Deshacer y el guardado concurrente ganador publican sus valores una vez confirmados. [Reproducción](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)
