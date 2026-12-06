# Catálogo de parámetros de OSTF Tools

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**Borrador de desarrollo · Traducción asistida**

**Borrador de desarrollo.** La revisión 1 del catálogo describe la vista autorizada por el host de una instancia de plug-in cargada. Es un intercambio opcional en tiempo de ejecución que puede usarse junto con el [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) y [Project Sync](OSTF_TOOLS_PROJECT_SYNC.md). Su revisión es independiente de las versiones de Core y OSTFP. El descubrimiento y las solicitudes de edición de los Tools existentes conservan sus contratos.

<a id="identity-and-capabilities"></a>
## Identidad y capacidades

| Campo | Significado |
|---|---|
| `revision` | Revisión del contrato del catálogo. Este borrador acepta 1. |
| `projectId`, `instanceId` | El proyecto abierto actualmente y su instancia de plug-in cargada. El host controla su alcance. |
| `projectRevision`, `catalogRevision` | Enteros positivos seguros. El host avanza la revisión del proyecto al confirmar ediciones y la del catálogo cuando cambia su descripción o la asignación de capacidades. Antes de proponer una escritura, el cliente debe volver a leer y comprobar el permiso vigente. |
| `plugin.format`, `plugin.pluginId` | Identificadores opacos del formato y del producto. Los ID de parámetros son cadenas opacas únicas en este catálogo. |
| `parameters[].id`, `name`, `description` | ID de parámetro estable dentro del catálogo, nombre visible y descripción opcional. Los textos para personas pueden cambiar sin afectar a los ID. |
| `parameters[].semantic` | `id` y `source` opcionales. El origen puede ser `vendor`, `adapter` o `host` e indica de dónde procede la afirmación semántica. Su omisión indica que el significado es desconocido. Compartir un ID semántico por sí solo no demuestra equivalencia sonora ni autoriza una sustitución. |
| `parameters[].access` | Cuatro indicadores booleanos independientes en esta vista: `read`, `write`, `automate` y `modulate`. El permiso de lectura exige un valor actual; sin ese permiso, la vista omite el valor. El host calcula el acceso efectivo con los permisos vigentes y las operaciones implementadas. |

<a id="values-and-conversion"></a>
## Valores y conversión

| Tipo de parámetro | Valor y dominio |
|---|---|
| `number` | Número finito con `minimum` y `maximum` finitos e inclusivos y un `unit` no vacío. La amplitud del intervalo debe ser finita. Para un valor fijo, el mínimo y el máximo pueden coincidir. |
| `boolean` | `true` o `false` de JSON. |
| `choice` | Uno de los ID de cadena declarados en `choices`. Cada entrada tiene un `id` y un `label` visible. Se admiten etiquetas repetidas y se rechazan ID duplicados. |

Un parámetro numérico puede declarar `conversion` con `kind: "linear"`, `nativeUnit`, `nativeMinimum` y `nativeMaximum`. Los extremos nativos deben estar en orden creciente y formar un intervalo de amplitud finita. Corresponden al intervalo publicado creciente `[minimum, maximum]`. Para un valor interior, se usa su proporción en el intervalo nativo para localizar la misma proporción en el publicado. Si se omite, solo se anuncia el dominio expuesto. El adaptador puede publicar un subconjunto explícito del rango nativo. Al aplicar un cambio, realiza la conversión y comprueba la precisión nativa, los límites y el estado actual.

El analizador acepta hasta 65,536 bytes UTF-8. Rechaza claves JSON o ID duplicados, campos desconocidos, revisiones inválidas y valores incompatibles con el tipo o permiso declarado. Una lista vacía de parámetros es válida. El catálogo describe las operaciones disponibles. El host comprueba la autorización y vigencia y devuelve el resultado de la operación nativa.

Los SDK de TypeScript y Python decodifican descriptores numéricos, booleanos y de selección. La referencia de Windows compara los catálogos de un control de ganancia VST3 activo y uno CLAP activo. Ambos expresan el valor compartido en porcentaje. Dentro de los adaptadores, VST3 utiliza valores normalizados y CLAP proporciones de ganancia lineal. Esta prueba de referencia aplica escrituras numéricas inmediatas. [Reproducir el catálogo de ganancia activo](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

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

<a id="linear-ramps-in-an-issued-block"></a>
## Rampas lineales en un bloque emitido

La operación opcional `ramp-typed-plugin-parameter` de revisión 1 usa el destino `plugin-parameter` y la función del host `offline-linear-render`. Se negocia por separado de los cambios por pasos para que el host pueda anunciar la interpolación garantizada para la instancia seleccionada. El host emite el bloque y lista los ID de parámetros numéricos elegibles en `linearParameterIds`. El catálogo exige `read` y `automate` para ese parámetro. Si falta un permiso, se devuelve `denied`.

La entrada conserva los ID, las revisiones, `before`, `unit` y `blockId` de la propuesta por pasos. Cada punto lleva `frameOffset`, `value` y `durationFrames`. La rampa parte del valor retenido en `frameOffset` y alcanza `value` en `frameOffset + durationFrames`. Los desplazamientos están dentro del bloque emitido y la duración es un número entero de frames de 1 a `frameCount`. Las rampas de una solicitud van ordenadas y sus intervalos pueden tocarse en un extremo. Un punto, una duración o un solapamiento inválidos devuelven `invalid-point`. Solo se ofrecen rampas que cruzan el límite cuando el adaptador puede continuarlas en el bloque siguiente.

Por ejemplo, en un bloque de 512 frames, la rampa puede empezar en el frame 508 y alcanzar el 25% después de 8 frames, ya en el bloque siguiente. La prueba AUv3 vuelve a comprobar los permisos tras la confirmación y consume el bloque al enviar la operación. El renderizado sin conexión deja intactas la automatización guardada y la pila de Undo. Los puntos por pasos conservan sus dos campos. Este borrador añade una operación en tiempo de ejecución y conserva el formato de archivo publicado. [Prueba de referencia](../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

Si una rampa se prolonga al bloque siguiente, el adaptador AUv3 de referencia reserva el intervalo hasta el final programado. Rechaza pasos o rampas que empiecen antes de ese final en el mismo parámetro, incluso si provienen de otra solicitud. Puede aceptar un evento que comience exactamente al final. Comprueba el lote completo antes de programarlo en el motor nativo. La validación individual del SDK no sigue la posición del adaptador ni sus eventos pendientes.

<a id="reference-timed-offer-discovery"></a>
### Descubrir ofertas de procesamiento programado

Un host local puede habilitar `read-timed-offer` para una conexión (`ostf_read_timed_offer` en MCP), con `instanceId` como argumento. `offer` contiene la operación, el destino, la revisión de propuesta, las funciones requeridas del host, los ID de proyecto e instancia, las revisiones vigentes del proyecto y catálogo, los ID de parámetros permitidos y el límite de puntos. `block` incluye un ID opaco, la cantidad de frames y la frecuencia de muestreo. El host emite el bloque y lo retira al cambiar el alcance del renderizado. Por ejemplo, el cliente descubre que la ganancia principal admite dos puntos de rampa en 512 frames a 48000 Hz. La referencia vincula la oferta a una conexión y devuelve `{"offer":null}` si no hay un bloque autorizado, incluso tras su expiración o envío. La consulta deja intactos el procesamiento nativo y el proyecto guardado.

La misma conexión puede enviar `instanceId` y la propuesta como cadena JSON a `preview-timed-render` y `render-timed` (`ostf_preview_timed_render` y `ostf_render_timed` en MCP). Tras la confirmación, el host vuelve a comprobar la identidad de la oferta, los permisos del cliente y del parámetro y la propuesta. Consume la oferta justo antes de enviar un renderizado autorizado y devuelve PCM acotado. Rechaza la misma propuesta desde otra conexión y devuelve `stale-block` al reenviar una oferta consumida. La cancelación observada antes del envío conserva la oferta mientras siga vigente su alcance. Se mantiene la compatibilidad de la edición inmediata y Undo.

La oferta y el renderizado correcto incluyen `audioFormat` con `sampleRate` en Hz, `frameCount`, `channelCount` y `layout`. El arreglo plano `samples` contiene valores PCM finitos. En `planar` el índice es `channel * frameCount + frame` y en `interleaved` es `frame * channelCount + channel`. Los índices empiezan en cero. En la prueba CLAP estéreo planar, primero van cuatro muestras del canal 0 y después cuatro del canal 1. El resultado conserva el orden del adaptador. Si la cantidad es inválida o una muestra no es numérica o finita, el host devuelve `invalid-render-result` sin publicar PCM. Tras el envío, la oferta permanece consumida.

Para las operaciones programadas, `describe` del canal de referencia y `tools/list` de MCP publican el mismo `outputSchema`. El cliente puede validar la estructura de las ofertas, decisiones y resultados PCM. El host comprueba además las relaciones que dependen del estado activo o de varios campos, como la cantidad de muestras, la vigencia de los permisos y el envío único.

<a id="pcm-that-exceeds-the-inline-limit"></a>
### PCM que supera el límite de la respuesta

Si un resultado programado excede el límite de la respuesta, `render-timed` conserva el PCM y devuelve `audioArtifact` en lugar de `samples`. `audioFormat` sigue describiendo el orden de las muestras. El descriptor incluye un ID opaco, `encoding: "f64le"`, longitud en bytes, SHA-256, tamaño máximo del fragmento y vigencia en segundos. Los datos son muestras IEEE 754 binary64 little-endian sin cabecera de contenedor. Un bloque estéreo de 48000 frames ocupa 768000 bytes.

La misma conexión puede llamar a `read-timed-audio` o `ostf_read_timed_audio` con `instanceId`, `artifactId`, `byteOffset` y `byteLength`. Una lectura correcta devuelve los bytes en `dataBase64` junto con el desplazamiento y la longitud. El cliente puede repetir lecturas, concatenar los fragmentos y cotejar el SHA-256. La referencia conserva una captura por conexión, de hasta 4 MiB y durante 60 segundos, con fragmentos de hasta 16 KiB. Una captura nueva reemplaza a la anterior. Si se cierra la conexión, expira la captura o se retira el permiso, se devuelve `not-found`. Leer no vuelve a renderizar. Las ofertas que exceden la capacidad PCM se rechazan antes de la confirmación.

Si se pierde la respuesta del renderizado completado, la misma conexión puede llamar a `read-timed-audio-result` u `ostf_read_timed_audio_result` con `instanceId` y `blockId` originales. El host usa ID de bloque distintos dentro de la conexión. Devuelve el descriptor retenido o `not-found` si ya no está disponible. Recuperar el descriptor y leer bytes aplican los mismos permisos y plazos. Una cancelación posterior a retener la captura puede suprimir la respuesta original y dejar disponible el descriptor. Cancelar antes del envío nativo no crea una captura.

<a id="editing-a-persisted-device-step-point"></a>
## Editar un punto escalonado guardado de un dispositivo

La API de preparación del paquete identifica un punto guardado por la identidad exacta del archivo, el ID del carril y un Source Tick existente. El valor está normalizado en el dominio de dispositivo de Production [0, 1]. Se actualizan el valor del punto y el resumen de Production en el Manifest. Se conservan el Score, el estado nativo, los demás carriles y el resto de los tokens de Production. Una transacción confirmada del host puede instalar el archivo preparado y conservar el ZIP original para Undo. La propuesta por bloques se limita a un bloque de renderizado. [Prueba de guardado y Undo](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

El SDK también prepara la inserción de un punto numérico normalizado en un Source Tick libre dentro del mismo tipo de carril. Conserva los puntos anteriores, inserta en orden de tick y devuelve `SDK.INVALID_ARGUMENT` si la posición ya está ocupada. El guardado condicional y el Undo que restaura el archivo exacto usan la misma transacción del host. [Ejemplo de inserción](../../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

La preparación de una eliminación recibe la misma identidad del archivo, el carril y un Source Tick existente. Conserva los puntos vecinos y el carril, que debe retener al menos un punto. Si existe un punto anterior, el tick vacío devuelve el valor retenido desde ese punto. Antes del nuevo primer punto de un carril de dispositivo, el valor base queda sin resolver. El host puede hacer Undo restaurando el archivo de referencia. [Ejemplo de eliminación](../../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>
### Negociar la sustitución de un punto guardado

La operación de referencia opcional `edit-saved-device-automation-point` usa un sobre de revisión 1, el destino `saved-device-automation-point` y las funciones del host `edit-transaction` y `saved-automation-edit`. La entrada tiene siete campos.

| Campo | Significado |
|---|---|
| `projectId` | ID opaco asignado por el host a este proyecto. |
| `baseRevision` | Cadena de revisión decimal positiva emitida por el host de referencia. |
| `baseSha256` | SHA-256 en minúsculas de los bytes del archivo base. |
| `laneId`, `atTick` | Carril guardado y Source Tick entero existente. |
| `before`, `after` | Valor actual y propuesto, normalizados en [0, 1]. |

El host comprueba el permiso para editar el carril y tick guardados, coteja la revisión activa, la identidad del archivo y el valor del punto, y prepara la edición sobre esos bytes exactos. Al confirmar vuelve a comprobar el permiso e instala el candidato solo si la revisión sigue coincidiendo. Una vista previa, un valor sin cambios, una denegación o una solicitud obsoleta conservan el punto de control activo. Undo requiere un comprobante de guardado confirmado y restaura el archivo original solo si la revisión guardada sigue activa. La referencia usa SQLite para este guardado condicional.

<a id="vst3-proposal-round-trip"></a>
#### Intercambio de propuestas con VST3

El módulo de prueba de Windows anuncia la operación persistente en su descriptor de descubrimiento. El host envía seis campos de contexto por la ABI existente de propuestas de Tool, sin `after`. El Tool devuelve el sobre y los siete campos. El host coteja el sobre y el contexto con su solicitud antes de comprobar el permiso activo, la revisión y la identidad del archivo. El Tool puede declinar la selección. El módulo de prueba propone la mitad del valor del punto seleccionado sin confirmar el cambio. [Prueba de la propuesta nativa](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

Tras un guardado en conflicto o un Undo, el host solicita una propuesta nueva con la revisión actual, la identidad del archivo y el valor del punto. Restaurar los mismos bytes conserva la identidad del archivo, pero avanza la revisión del host. La propuesta de la revisión anterior sigue obsoleta. La referencia vuelve a preparar la edición VST3 sobre un cambio de punto CLAP ya confirmado y conserva ese otro carril al aplicar o deshacer la edición VST3.

La prueba de Windows también reproduce las siete etapas del guardado competidor en dos instancias VST3. Las revisiones 2 a 5 actualizan la vista. El conflicto y el reintento obsoleto no vuelven a leer datos.

<a id="negotiating-a-persisted-insertion"></a>
### Negociar la inserción de un punto guardado

La operación opcional `insert-saved-device-automation-point` usa el mismo sobre de revisión 1 y destino `saved-device-automation-point`. Requiere las funciones del host `edit-transaction` y `saved-automation-insert`. Conserva los siete campos de la sustitución. Para insertar, `before` es `null` en JSON e indica que el Source Tick solicitado no contiene un punto guardado. `after` es un valor numérico normalizado en [0, 1]. Un valor retenido desde otro tick no ocupa la posición solicitada.

El host vincula la propuesta devuelta con el contexto emitido: operación de inserción, carril, tick, revisión base, hash del ZIP y ausencia esperada. Al confirmar, revisa de nuevo el permiso del carril y tick y guarda solo si coinciden la revisión actual y los bytes base exactos. Un tick ocupado en la revisión actual devuelve `occupied-point`. Un punto de control posterior devuelve `stale` durante la comprobación inicial, o `conflict` si gana el guardado condicional. Una inserción rechazada o en conflicto conserva el punto de control activo y el historial de Undo.

El host de referencia comprueba la inserción con solicitudes codificadas por TypeScript y Python y con la ABI de propuestas VST3. El Tool de prueba de Windows anuncia la inserción y devuelve una propuesta para su carril y tick permitidos al recibir `before: null`. Declina otro carril o un contexto de sustitución numérica. El host comprueba si ya hay un punto antes de preparar o guardar. [Prueba de la propuesta de inserción](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="negotiating-a-persisted-removal"></a>
### Negociar la eliminación de un punto guardado

La operación opcional `remove-saved-device-automation-point` usa el mismo sobre de revisión 1 y destino `saved-device-automation-point`. Requiere `edit-transaction` y `saved-automation-remove`. Entre los siete campos, `before` contiene el valor normalizado revisado y `after` es `null` en JSON. La solicitud al Tool omite `after` y la propuesta devuelta lo incluye.

El host vincula la propuesta al contexto emitido y comprueba de nuevo el permiso, la revisión, el hash del ZIP y el valor exacto del punto. Si no hay punto, devuelve `missing-point`; si es el último del carril, `last-point`. Si otro escritor confirma una edición durante la preparación, el guardado condicional devuelve `conflict` y conserva el punto ganador. Una propuesta nueva requiere la revisión y el ZIP ganadores, y el valor comprobado. Undo de una eliminación confirmada restaura el archivo original. [Prueba de eliminación nativa](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### Actualizar los puntos después de confirmar

Los dos SDK extraen puntos con permisos limitados de los estados confirmados en SQLite. La edición y su reversión notifican las revisiones 2 y 3. Una vista previa, una denegación o una propuesta obsoleta no generan avisos. Si hay conflicto, solo se notifica el guardado ganador. Reducir el alcance invalida las respuestas anteriores. [Sincronizar la automatización tras guardar](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

En Windows añada las rutas del ejecutable de prueba y del módulo Sync. Dos instancias VST3 reproducen las siete etapas de cada SDK y comprueban los datos exactos, las respuestas tardías y las suscripciones revocadas.

Para insertar, la vista autorizada de referencia usa `normalizedValue: null` si el tick solicitado está vacío. Describe si hay un punto guardado, incluso si el carril retiene un valor anterior. La prueba publica el punto nuevo tras guardar, `null` tras Undo y el punto ganador si hay conflicto en el mismo tick. Solo las revisiones confirmadas provocan lecturas de nuevas instantáneas. [Prueba de sincronización de inserción](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

La eliminación utiliza la misma vista de ocupación del punto. Tras confirmar la eliminación, la fila contiene `null` y Undo restaura el valor del punto. Una eliminación rechazada deja la vista en la última revisión confirmada, incluido el valor del guardado que haya ganado el conflicto. [Prueba de sincronización de eliminación](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)
