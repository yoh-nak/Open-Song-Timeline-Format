<a id="ostf-tools-parameter-catalog"></a>
# Catálogo de parámetros de OSTF Tools

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)



**Borrador de desarrollo.** La revisión 1 del catálogo describe la vista autorizada por el host de una instancia de plug-in cargada. Es un intercambio opcional en tiempo de ejecución que puede usarse junto con el [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) y [Project Sync](OSTF_TOOLS_PROJECT_SYNC.md). Su revisión es independiente de las versiones de Core y OSTFP. El descubrimiento y las solicitudes de edición de los Tools existentes conservan sus contratos.

<a id="identity-and-capabilities"></a>
## Identidad y capacidades

Los adaptadores nativos cubren VST3, CLAP y Audio Units (AU). AAX queda fuera de la especificación y las pruebas de conformidad de los adaptadores. Una Production Session puede conservar el identificador de formato `aax` existente como dato del proyecto. El anfitrión anuncia solo las operaciones disponibles para una instancia cargada y autorizada.

| Campo | Significado |
|---|---|
| `revision` | Revisión del contrato del catálogo. Este borrador acepta 1. |
| `projectId`, `instanceId` | El proyecto abierto actualmente y su instancia de plug-in cargada. El host controla su alcance. |
| `projectRevision`, `catalogRevision` | Enteros positivos seguros. El host avanza la revisión del proyecto al confirmar ediciones y la del catálogo cuando cambia su descripción o la asignación de capacidades. Antes de proponer una escritura, el cliente debe volver a leer y comprobar el permiso vigente. |
| `plugin.format`, `plugin.pluginId` | Identificadores opacos del formato y del producto. Los ID de parámetros son cadenas opacas únicas en este catálogo. |
| `parameters[].id`, `name`, `description` | ID de parámetro estable dentro del catálogo, nombre visible y descripción opcional. Los textos para personas pueden cambiar sin afectar a los ID. |
| `parameters[].semantic` | `id` y `source` opcionales. El origen puede ser `vendor`, `adapter` o `host` e indica de dónde procede la afirmación semántica. Su omisión indica que el significado es desconocido. Compartir un ID semántico por sí solo no demuestra equivalencia sonora ni autoriza una sustitución. |
| `parameters[].access` | Cuatro indicadores booleanos independientes en esta vista: `read`, `write`, `automate` y `modulate`. El permiso de lectura exige un valor actual; sin ese permiso, la vista omite el valor. El host calcula el acceso efectivo con los permisos vigentes y las operaciones implementadas. |

El canal de referencia publica un esquema JSON para `read-catalog`. El mismo esquema define la salida de la herramienta MCP `ostf_read_catalog`. El cliente puede distinguir un catálogo visible, `{"catalog":null}` para una instancia no disponible y un error de transporte. El esquema define la estructura de la respuesta. Antes de preparar una propuesta, use el analizador del SDK para comprobar los límites de los valores, la unicidad de los ID y la pertenencia a las opciones permitidas.

El canal de referencia y MCP también publican los esquemas de respuesta de Preview y Apply de edición inmediata, consulta de recibos y deshacer. `checked` indica que Preview se completó correctamente. `applied` incluye la revisión confirmada del proyecto y el valor verificado. `sync: "pending"` indica que la edición se confirmó y su publicación en Project Sync está pendiente.

El canal de referencia y MCP anuncian un esquema de respuesta para descubrir instancias. La lista incluye el ID de cada instancia visible, su formato nativo y el ID del complemento. Una lista vacía es una respuesta válida. El verificador externo también acepta anfitriones anteriores que omitan este esquema.

Antes de pedir una edición, la prueba de referencia comprueba que el ID de instancia, el formato nativo y el ID de complemento de cada catálogo coincidan con el descubrimiento. En la prueba con dos dispositivos, ambos catálogos iniciales deben describir el mismo proyecto y su misma revisión.

Los hosts de referencia Python y JavaScript usan los mismos esquemas de respuesta. El verificador externo acepta `--require-reply-schemas` para cotejar las definiciones anunciadas y validar las respuestas reales.

<a id="values-and-conversion"></a>
## Valores y conversión

| Tipo de parámetro | Valor y dominio |
|---|---|
| `number` | Número finito con `minimum` y `maximum` finitos e inclusivos y un `unit` no vacío. La amplitud del intervalo debe ser finita. Para un valor fijo, el mínimo y el máximo pueden coincidir. |
| `boolean` | `true` o `false` de JSON. |
| `choice` | Uno de los ID de cadena declarados en `choices`. Cada entrada tiene un `id` y un `label` visible. Se admiten etiquetas repetidas y se rechazan ID duplicados. |

Un parámetro numérico puede declarar `conversion` con `kind: "linear"`, `nativeUnit`, `nativeMinimum` y `nativeMaximum`. Los extremos nativos deben estar en orden creciente y formar un intervalo de amplitud finita. Corresponden al intervalo publicado creciente `[minimum, maximum]`. Para un valor interior, se usa su proporción en el intervalo nativo para localizar la misma proporción en el publicado. Si se omite, solo se anuncia el dominio expuesto. El adaptador puede publicar un subconjunto explícito del rango nativo. Al aplicar un cambio, realiza la conversión y comprueba la precisión nativa, los límites y el estado actual.

El analizador acepta hasta 65,536 bytes UTF-8. Rechaza claves JSON o ID duplicados, campos desconocidos, revisiones inválidas y valores incompatibles con el tipo o permiso declarado. Una lista vacía de parámetros es válida. El catálogo describe las operaciones disponibles. El host comprueba la autorización y vigencia y devuelve el resultado de la operación nativa.

Los SDK de TypeScript y Python decodifican descriptores numéricos, booleanos y de selección. La referencia de Windows compara los catálogos de un control de ganancia VST3 activo y uno CLAP activo. Ambos expresan el valor compartido en porcentaje. Dentro de los adaptadores, VST3 utiliza valores normalizados y CLAP proporciones de ganancia lineal. Esta comparación de ganancia verifica la edición numérica inmediata. [Reproducir el catálogo de ganancia activo](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

El anfitrión común de referencia en Python aplica y deshace cambios de booleanos y opciones. El adaptador nativo convierte los valores. El cliente envía un booleano JSON o el ID de la opción del catálogo, sin unidad. En Windows las pruebas VST3 y CLAP ejercitan ambos tipos por el canal JSON, con relectura, reintentos de recibos y reversión.

La referencia AUv3 puede probar los mismos dos tipos discretos asignando valores de ganancia conocidos en su adaptador. Ejecuta el comprobador del árbol de parámetros AU con `--discrete` y la sonda compilada. La secuencia mide las dos instancias, comprueba la reversión y restaura el estado editado en una instancia nueva.

La prueba de guardado reproduce cambios de booleanos y opciones con dos instancias del mismo producto. El anfitrión guarda el estado editado en OSTFP, publica los valores tipados mediante Project Sync y reabre ambos dispositivos en instancias nuevas. Deshacer restaura los bytes del OSTFP original. Los bytes del otro dispositivo, la partitura y el WAV fuente se conservan durante la edición.

La prueba de guardado también confirma un cambio en el otro dispositivo desde un segundo anfitrión mientras el primero espera confirmación. La primera propuesta caduca sin dejar recibo ni escritura nativa. Tras la conciliación explícita, el OSTFP guardado y la vista tipada de Project Sync coinciden. Una reversión con una revisión antigua conserva el archivo que ganó el guardado.

La referencia también comprueba un conflicto después de escribir un valor tipado en el plug-in. Si otro anfitrión guarda primero, el anfitrión original restaura el estado exacto del plug-in y conserva la vista actual de Project Sync. La edición rechazada carece de recibo y no se puede deshacer. Una conciliación explícita carga el estado guardado.

La referencia simula que el adaptador del plug-in informa de un fallo tras cargar el estado guardado. El anfitrión restaura el estado activo anterior y conserva la revisión publicada. Un reintento correcto carga el estado guardado y publica una sola revisión nueva.

Si un segundo guardado adelanta al punto de control tipado durante la restauración nativa, el anfitrión de referencia restaura el estado activo anterior y conserva la revisión actual de Project Sync. Al reabrir, carga el archivo guardado más reciente y publica los valores tipados restaurados en una nueva sesión.

Si fallan tanto la restauración nativa como su reversión, la referencia cierra la sesión del proyecto afectado. Los clientes de catálogo y edición pierden el acceso, y las suscripciones de Project Sync existentes dejan de leerla. Una nueva sesión puede cargar el último OSTFP confirmado.

Tras cerrar la sesión, un cliente ya conectado por tubería JSON recibe una lista de instancias vacía, un catálogo nulo y denegaciones para vista previa, aplicación, consulta de recibos y reversión. Las respuestas usan los esquemas de salida publicados.

Una aplicación o reversión cuyo guardado falla puede dejar un cambio provisional en el plug-in nativo. Si no se puede revertir, el anfitrión de referencia devuelve reopen-required, cierra el acceso de clientes y Project Sync y permite que una sesión nueva cargue el último OSTFP confirmado.

Revocar el permiso de escritura de un cliente tras preparar el cambio nativo también puede requerir una reversión. Si falla, se cierra la sesión y se devuelve reopen-required.

La prueba de guardado por MCP reinicia el proceso anfitrión tras una aplicación interrumpida que no se puede revertir. La sesión reabierta carga el último OSTFP confirmado, comprueba que la escritura interrumpida carece de recibo de éxito y rechaza propuestas destinadas a la sesión cerrada. Una propuesta dirigida a la nueva sesión puede guardarse y deshacerse tomando como base el mismo archivo confirmado.

Una reversión interrumpida tiene su propia identidad de recibo persistente. Si nunca se confirma, el anfitrión reabierto conserva la aplicación anterior y su punto de control. El recibo de la aplicación permanece en el almacenamiento, mientras que los dos ID de solicitud de la sesión MCP cerrada no aparecen en la conexión nueva.

Un guardado posterior puede adelantar a una aplicación confirmada antes de que llegue su respuesta. La referencia MCP conserva los recibos persistentes exactos de ambos guardados. Si falla también la restauración del dispositivo nativo, el cliente debe reabrir. La reversión de la aplicación anterior no puede sobrescribir el punto de control más reciente.

Si la recuperación exige reabrir el proyecto y la restauración nativa se completa, la referencia conserva el último catálogo publicado y rechaza escrituras y vistas previas nuevas en todas las instancias del proyecto. Al reabrir se puede leer el último punto de control y crear propuestas para su revisión actual.

<a id="typed-edit-proposal-reference"></a>
## Propuestas de edición tipadas

Los SDK de TypeScript y Python ofrecen las comprobaciones de referencia para propuestas inmediatas y por bloques. Reciben la solicitud decodificada y el catálogo autorizado vigente, y devuelven una decisión antes del envío nativo. [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

La operación opcional `set-typed-plugin-parameter` para `plugin-parameter` usa un sobre de revisión 1. La entrada contiene `projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before` y `after`. Los valores numéricos incluyen la `unit` expuesta exacta. Los booleanos y las selecciones omiten `unit`. La operación existente `set-plugin-parameter` conserva su entrada original.

La referencia comprueba, por orden, el sobre y la entrada, los ID de destino, los permisos vigentes de lectura y escritura y ambas revisiones. Un ID ausente o inaccesible devuelve `denied`. Valida ambos valores con el dominio declarado, coteja `before` con el valor actual y devuelve `unchanged` si no hay cambio. `checked` indica que la entrada superó esas comprobaciones. Aplicar requiere confirmación y una operación de comparación y actualización en el adaptador que compruebe el estado nativo actual antes de confirmar.

La prueba del conmutador CLAP asigna los valores nativos conocidos 0 y 1 a booleanos JSON. Un rango de dos valores por sí solo no expresa su significado. La prueba compara el audio editado y restaurado y vuelve a abrir el conmutador guardado en una instancia nueva. [Prueba booleana](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

Para un parámetro enumerado, el adaptador asigna cada ID de opción publicado a su valor nativo. Los ID son independientes de las etiquetas visibles y su orden. La referencia CLAP usa tres ganancias distintas y coteja las etiquetas y valores nativos antes de aceptar propuestas. [Prueba de selección](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="routing-edits-to-multiple-instances"></a>
### Dirigir ediciones a varias instancias

La sesión de referencia lista solo las instancias visibles para el cliente. El cliente dirige la propuesta tipada mediante el ID opaco de instancia y el host comprueba que coincide con el de la solicitud. Ambos formatos comparten una revisión del proyecto. Una edición o Undo avanza esa revisión e invalida las propuestas anteriores para ambos dispositivos. Undo usa el registro del host y vuelve a comprobar los permisos de lectura y escritura vigentes. La referencia admite ediciones numéricas inmediatas para clientes locales. [Ejemplo con dos instancias](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

El identificador de un cliente local limita el descubrimiento y el acceso a parámetros. La recuperación de comprobantes se limita al cliente y a la instancia de destino. El cliente solo puede solicitar Undo de su propia última edición elegible y necesita el permiso vigente. Cerrar el identificador elimina sus comprobantes y acceso. Los demás clientes conservan el mismo proyecto y revisión. El host de confianza puede seguir gestionando su propio historial de Undo.

Al vincular un cliente multidispositivo a una suscripción de Project Sync, el host de confianza selecciona conjuntamente la vista autorizada y los permisos de dispositivo. Reemplazar, terminar o cerrar la suscripción revoca el identificador anterior. Un identificador nuevo tiene un ámbito de comprobantes independiente. Las demás suscripciones y sus permisos siguen disponibles.

En la referencia sincronizada dentro del mismo proceso, una aplicación nueva o Undo publica su revisión confirmada por la ruta de control serializada. Recuperar un comprobante o rechazar una edición conserva el estado de publicación. Si falla la captura de la vista, se devuelve que la edición se aplicó y que la publicación está pendiente. El host reintenta publicar la vista antes de admitir otra edición confirmada.

La referencia de punto de control compartido en Windows prepara un estado de dispositivo por aplicación, conserva el del otro dispositivo y publica la vista guardada. El último Undo restaura exactamente el archivo anterior. Reabrir recupera ambos dispositivos e inicia una revisión de sincronización nueva sin perder el estado guardado de base. [Punto de control OSTFP compartido](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

Si hay productos idénticos en una cadena, la ruta guardada resuelve los ID de canal y dispositivo antes de comprobar el formato y el ID de producto. Esos campos de producto comprueban la compatibilidad para restaurar; el dispositivo guardado concreto se identifica por la ruta. [Restauración de productos idénticos](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

La referencia de guardado compartido vuelve a cargar un único punto de control sucesor externo por la ruta de control serializada. Valida todos los vínculos, restaura los estados activos y vuelve a comprobar el punto de control antes de publicar. Si falla la restauración, revierte los estados activos y conserva la vista anterior. Si no puede confirmar la reversión, cierra las suscripciones y exige reabrir. [Ejemplo de recarga multidispositivo](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

Si otro escritor guarda mientras se restauran los estados de dispositivo, su guardado sustituye al punto de control preparado por el host abierto. El host revierte los valores activos preparados y no notifica el archivo superado. Si se han omitido varias revisiones de almacenamiento, se vuelve a abrir el último punto de control con una identidad nueva de Project Sync.

Si falla la reversión, la sesión cerrada rechaza lecturas del catálogo, recuperación de comprobantes y nuevas ediciones. Esto afecta a todos sus clientes, incluidas las rutas locales de confianza. La siguiente sesión válida abre el punto de control persistente actual.

<a id="cross-format-immediate-edit-profile"></a>
## Perfil de edición inmediata entre formatos

Este perfil de desarrollo opcional utiliza la revisión 1 del catálogo y la propuesta tipada existente. Se aplica a un host que puede consultar y controlar un instrumento o efecto cargado mediante su adaptador nativo. El adaptador traduce la identidad nativa, los valores, los indicadores y la lectura posterior al contrato común. El plug-in puede exponer sus controles nativos habituales. Cargar un plug-in y ofrecer la edición común son capacidades distintas.

El host que ofrece este perfil debe anunciar la operación tipada antes de aceptar una edición. Solo debe publicar las instancias visibles para la conexión y omitir los valores actuales sin permiso de lectura. La vista previa debe conservar el estado nativo y la revisión del proyecto. Al ejecutar una aplicación confirmada, el host vuelve a comprobar el permiso, el objetivo, las revisiones y el valor actual. Solo informa de éxito tras verificar el resultado nativo en el dominio publicado y registrar la confirmación. Si el adaptador no puede representar exactamente el valor solicitado en ese dominio, el host debe rechazar la edición bajo este perfil.

La revisión confirmada del proyecto debe verse en ambos dispositivos de la sesión. Si la conexión reintenta el mismo ID con el mismo contenido, debe recuperar el recibo original sin repetir la escritura. Debe rechazarse otro contenido con ese ID. Al deshacer, el host verifica la revisión y el permiso vigentes, restaura el valor registrado y conserva el otro dispositivo. El host administra su historial de edición y reversión. La automatización, la persistencia tras reiniciar y la precisión de audio a nivel de muestra requieren pruebas propias.

Para una prueba de conformidad, usa dos dispositivos visibles y repite descubrimiento, vista previa, aplicación, recuperación del recibo, rechazo de revisiones obsoletas o destinos incorrectos y reversión para cada dispositivo. Registra la compilación del host, la plataforma, cada formato nativo y los controles probados. La repetición del protocolo verifica el comportamiento visible para el cliente. Para confirmar el comportamiento nativo también se necesita una lectura posterior o una salida medida y comprobar que el otro dispositivo se mantuvo. Las pruebas de referencia cubren VST3 y CLAP en Windows y AUv3 en macOS. Queda pendiente la ejecución en DAW independientes. [Reproducir la prueba común](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-scoped-automation-proposal-reference"></a>
## Propuestas de automatización por bloque

La operación opcional `automate-typed-plugin-parameter` usa la revisión 1 y el destino `plugin-parameter`. La entrada contiene el mismo proyecto, instancia, revisiones, ID de parámetro, `before` y `unit` numérica que una edición inmediata. En lugar de `after`, lleva un `blockId` opaco y un arreglo `points` no vacío con registros `{frameOffset, value}`.

El host vincula el ID del bloque a un bloque de renderizado concreto, con su reloj, cantidad de frames y alcance. El Tool envía desplazamientos enteros de muestra medidos desde el inicio. El frame 0 es el primero. Los desplazamientos deben estar en orden estrictamente creciente y ser menores que el total de frames. El valor se aplica desde su desplazamiento hasta el punto siguiente o el final del bloque. La referencia verifica permisos explícitos `read` y `automate`. Los permisos `write` y `modulate` son independientes.

El host comprueba el destino, las revisiones de proyecto y catálogo y el valor vigente igual que en una edición inmediata. Un bloque distinto o no disponible devuelve `stale-block`; un punto incorrecto, desplazamiento inválido o duplicado, `invalid-point`; valores o unidades no admitidos, `invalid-value`. Una propuesta comprobada aún requiere confirmación. Al enviarla al procesamiento, el host vuelve a verificar el permiso activo, la identidad del bloque y el estado actual, y en la referencia admite esta operación como máximo una vez por ID de bloque. El borrador abarca un solo bloque de reproducción o renderizado. La automatización persistente del DAW y la modulación tienen requisitos propios. [Prueba de referencia compartida](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

La referencia Windows renderiza el mismo plan de ganancia mediante una lista de eventos CLAP y una cola de parámetros VST3 de prueba. Ambos módulos cambian el valor por pasos en los desplazamientos indicados. El host anuncia la operación para las combinaciones de adaptador y plug-in que cumplen el comportamiento requerido. El formato de la cola nativa por sí solo no determina la interpolación del procesador.

La referencia del carril guardado usa destinos de dispositivo Production con ID de parámetro nativo. Evalúa puntos escalonados normalizados en Source Ticks y resuelve su posición de muestra con el mapa de tempo del Score. Cada adaptador convierte el valor normalizado guardado a la unidad del catálogo. El ejemplo redondea al frame entero más cercano, al par en caso de empate, y rechaza colisiones. La ganancia actual se deriva del valor inicial explícito y de los puntos estrictamente anteriores al bloque. Los puntos del intervalo semiabierto de renderizado se convierten en desplazamientos relativos al bloque. El punto del extremo izquierdo sigue siendo un cambio en el desplazamiento cero. El host omite la propuesta si el bloque no tiene cambios. [Prueba del carril guardado](../../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

En bloques contiguos, se compara el valor inicial previsto con la ganancia que mantiene el mismo procesador. Un evento en el desplazamiento cero cambia la primera muestra solo tras esta comprobación. Una lista nativa de eventos vacía permite renderizar con el valor retenido.

Una discontinuidad requiere preparación explícita del host. En la referencia de ganancia guardada, el host deriva el valor retenido estrictamente anterior al destino, prepara el módulo conocido con su parámetro nativo y captura el estado. Una instancia nueva de reproducción lo restaura antes de procesar. Se rechaza antes de renderizar el bloque de destino un estado de otro formato nativo o con ganancia inicial incorrecta. El estado preparado corresponde al módulo y al destino concretos. Un único valor retenido no establece el historial que necesita un procesador con estado.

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

El host que usa Project Sync deriva la vista acotada del punto a partir del punto de control confirmado. El aviso contiene solo el ID de suscripción y la revisión. El Tool invalida la instantánea en caché y después lee la vista autorizada. Publicar el punto de control de Undo restaura el valor anterior en la vista actualizada. Una edición fallida no genera aviso de revisión. Si una edición concurrente se confirma, solo su punto de control genera una actualización.

La referencia compara ambos SDK con un editor que muestra CLAP y un observador VST3 separado. El editor puede actualizar el valor VST3 en la vista de fondo sin perder la selección CLAP. Tras reducir el alcance al título del Score, rechaza respuestas y avisos tardíos de la suscripción anterior. [Prueba de referencia](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Para insertar, la vista autorizada de referencia usa `normalizedValue: null` si el tick solicitado está vacío. Describe si hay un punto guardado, incluso si el carril retiene un valor anterior. La prueba publica el punto nuevo tras guardar, `null` tras Undo y el punto ganador si hay conflicto en el mismo tick. Solo las revisiones confirmadas provocan lecturas de nuevas instantáneas. [Prueba de sincronización de inserción](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

La eliminación utiliza la misma vista de ocupación del punto. Tras confirmar la eliminación, la fila contiene `null` y Undo restaura el valor del punto. Una eliminación rechazada deja la vista en la última revisión confirmada, incluido el valor del guardado que haya ganado el conflicto. [Prueba de sincronización de eliminación](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

En Windows, la sonda ABI de VST3 Project Sync reproduce dos secuencias de siete etapas por SDK con dos instancias Tool reales. Una abarca guardado, reducción de alcance y Undo. La otra abarca un guardado en conflicto, ediciones renovadas y Undo. La sonda coteja los bytes de las vistas y comprueba que los avisos obsoletos o duplicados no provocan lecturas adicionales. El alcance de lectura de la vista se verifica por separado de la autorización del host para editar el proyecto guardado.
