<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# SDK de OSTF para TypeScript y JavaScript

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/typescript/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/typescript/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/typescript/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/typescript/README.md)



[Leer puntos de control MIDI guardados](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Tiempos de los fonemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[El lenguaje ilustrado de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/typescript/README.md)

El Node.js SDK **1.1.28** se prepara en un archivo npm para GitHub Releases. Lee partituras Core y paquetes OSTFP, conserva los bytes originales y ofrece edición acotada, validación y conversión. Un host puede consultar qué operaciones de Lite, Expression, Portable DSP y Reproducibility admite el SDK en ejecución. [Versiones del SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [Especificaciones y alcance de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

<a id="scale-additions"></a>
<a id="adding-scales--sdk-1x"></a>
## Añadiendo escalas · SDK 1.x

Utilice la raíz del paquete para leer la armonía cruzando una selección y añadir una escala de tiempo
sin cambiar los acordes o escalas existentes.

```text
readDraftScaleContext(source, maxByteLength, startTick, endTick) → { original, ppq, startTick, endTick, chords, scales }
encodeDraftScaleContext(context) → Uint8Array
parseDraftScaleAdditions(source, startTick, endTick) → readonly DraftScaleAddition[]
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing) → readonly DraftScaleAddition[]
writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal) → Promise<{ original, output, inspection }>
writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options?) → Promise<ByteSequence>
```

Pase un rango medio abierto en los puntos de puntuación. La determinación de las necesidades de todos los puestos de escala existentes.
Proporcione la identidad original del artefacto al escritor. Usar el modo candidato para nativos
OSTFP. Los nombres existentes siguen siendo válidos. Los escritores ahora rechazan los IDs ya utilizados en otros lugares
en la partitura y colocaciones de acordes malformadas. Asignar un nuevo ID y refrescar el establo
selecciones antes de reintentar. See [revisión 1 ejemplos y errores](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="selected-split"></a>
<a id="splitting-selected-notes--sdk-1x"></a>
## Notas seleccionadas divididas · SDK 1.x

Utilice la raíz del paquete para convertir una nota sostenida en ataques repetidos. Mantener el primero
ID y proporcionar un nuevo ID para cada golpe posterior en el orden de la propuesta.

```text
parseDraftNoteSplits(source, selectedNotes) → readonly DraftNoteSplit[]
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds) → readonly groups
writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds) → Promise<{ original, output, inspection }>
writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options?) → Promise<ByteSequence>
```

El analizador comprueba la propuesta contra intervalos seleccionados de puntaje medio abierto.
El registro verifica la revisión y los IDs reservados. Los escritores requieren el artefacto original
identidad y validar toda la propuesta antes de devolver a un candidato. Usar candidato
modo para nativo OSTFP. Paso ID listas, nunca una cadena. Un solo golpe idéntico ahora
conserva los bytes de notas originales. Los nombres existentes y las firmas de llamadas no cambian.
See [revisión 1, ejemplos y errores](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison).

<a id="selected-velocity"></a>
<a id="selected-attack-velocity--sdk-1x"></a>
## Velocidad de ataque seleccionada · SDK 1.x

Utilice la raíz del paquete para suavizar las notas seleccionadas en un clip sin cambiar la velocidad de lanzamiento, tiempo o liberación.

```text
parseDraftVelocityChanges(source) → readonly DraftVelocityChange[]
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes) → { original, output, inspection }
writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options?) → Promise<ByteSequence>
```

Revisión 1 acepta un conjunto JSON de `{noteId, before, after}` hasta 65.536 UTF-8 bytes.
Use null sólo por un valor anterior ausente. Suministro de IDs seleccionados únicos y al menos un cambio.
Para notas directas Core 5.4.0 y 6.0.0, lea el candidato de `output`. Para una puntuación-sólo OSTFP
suministrar la identidad original del archivo y utilizar el modo candidato para la edición nativa.
Comprueba la frescura antes de comprometerse. Los nombres existentes siguen siendo válidos. Duplicar selecciones ahora
fallar antes de enviar y las fichas de velocidad sin cambios conservan su ortografía.
See [contrato, diagnóstico y ejemplos](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="tools-negotiation"></a>
<a id="stable-tools-negotiation--sdk-1x"></a>
## negociación de herramientas estables · SDK 1.x

`negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[] }> | null`

Tanto la raíz del paquete como `ostf-sdk-development/tools` exportar la misma función. Los calladores existentes mantienen el borrador de la ortografía. Este contrato de desarrollo conserva tanto las importaciones, la firma como el comportamiento debajo de SDK 1.x. No cambia las versiones pasadas.

```js
import { negotiateDraftTool } from "ostf-sdk-development/tools";
const target = "track-range";
const row = { operation: "listen", target, requiredHostFeatures: [] };
const host = { revisions: [1, 2], operations: [row] };
const tool = { revisions: [2, 3], operations: [
  { ...row, requiredHostFeatures: ["start", "stop", "track-output"] }
] };
const available = new Set(["start", "stop", "track-output"]);
negotiateDraftTool(host, tool, target, available); // { revision: 2, operations: ["listen"] }
available.delete("stop");
negotiateDraftTool(host, tool, target, available); // null
```

Use declaraciones decodificadas con identificadores no vacíos. Cada lista de operaciones se aplica a cada revisión anunciada por su propietario. Lista de filas anfitrionas soportan pares de operación/objetivo. El conjunto de características proporciona las capacidades de host actuales. Cada fila de herramientas requiere cada función lista. Las cuerdas coinciden exactamente. El entero positivo más alto compartido gana. La primera ocurrencia elegible de cada operación determina el orden. Las filas alternativas pueden calificarse independientemente. Las intersecciones vacías vuelven nulas. Los insumos no cambian y tanto el resultado como su lista están congelados.

Un identificador de características escaso o vacío en un requisito de herramienta ya no puede conceder acceso. Utilice un array vacío sólo para una operación que no requiere características. Validar datos de alambre antes de la negociación. Actualizar las capacidades cuando la selección o el estado anfitrión cambia. El acuerdo no proporciona ningún descubrimiento, autorización de edición, ejecución o garantía de deshacer.

Para mostrar barras repetidas en orden de rendimiento, llame `readCoreVisitNoteWindow`. Cada resultado mantiene su nota de fuente y la puerta se escucha en ese paso. [El ejemplo trabajado](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) Una pista ahora puede descansar explícitamente en sólo un paso. [Exemplos de Per-track](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-package"></a>
## Instalar y inspeccionar el paquete local

Instala el archivo descargado desde el directorio de tu aplicación. npm obtiene las dependencias del analizador MusicXML si faltan en la caché local.

```sh
npm install ./ostf-sdk-development-1.1.28.tgz
```

Para probar un paquete construido desde develop, usa su nombre real en el comando de instalación. Consulta la versión y las capacidades del SDK instalado con el ejemplo siguiente. El enlace de descarga anterior abre la versión publicada.

Ese ejemplo es como un módulo. Impresiona la versión SDK y los ID de oferta declarados por el enlace instalado.

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

Para validar una puntuación standalone, correr `npx --no-install ostf-validate --auto-core song.ostf`. El informe JSON identifica los controles ejecutados. Cada edición o conversión tiene sus propios ingresos, presupuestos y diagnósticos apoyados. Las declaraciones de TypeScript están incluidas en el archivo. [API de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="build-from-source"></a>
## Construido desde la fuente

En la raíz del repositorio, correr `python tools/bootstrap_baseline.py` para preparar las entradas de prueba fijas. En `sdk/typescript`y Run `npm ci`, `npm run typecheck`, `npm run build` y `npm test`. El archivo de lock pins TypeScript 5.9.3. El paquete está dirigido a Node.js 22 y más tarde. El almacenamiento opcional de SQLite requiere un tiempo de trabajo con `node:sqlite`. La ejecución del navegador no está identificada.

El SDK está bajo la licencia MIT. Ver `LICENSE` y `UNICODE-LICENSE` para las notificaciones incluidas.

[SDK 0.2.0 ejemplo de ventana de nota y piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="immediate-parameter-changes"></a>
## Cambios del parámetro inmediato

`checkDraftToolParameterProposal(catalog, request)`

Utilice un catálogo nuevo tipo para comprobar un cambio de ganancia propuesto. El SDK verifica el objetivo, revisiones, lee y escribe subvenciones, valor actual y dominio. El anfitrión posee confirmación y envío nativo. Las firmas existentes de SDK no cambian.

Para Apply y Deshacer el adaptador de referencia sincronizado debe devolver el valor observado exacto con `applied`. Un valor perdido, mal tipo o diferente produce `reopen-required`. El escrito puede haber ocurrido ya. Reabrir e inspeccionar el dispositivo antes de reintentar. El anfitrión de referencia no emite un recibo de éxito ni adelanta la revisión en este caso. La sesión de Python también cierra Project Sync y revoca las manijas del cliente.

[Ejecute los cheques de referencia](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-automation-validation"></a>
## Validación de la automatización de bloques

`checkDraftToolParameterProposal(catalog, request, block)`

SDK 1.x comprueba una revisión 1 paso o propuesta de rampa lineal contra un catálogo autorizado y bloque host-issued. Los offsets de marcos deben aumentar estrictamente dentro de `[0, frameCount)`. Las lámparas requieren un parámetro numérico explícitamente habilitado. Las duraciónes son números enteros positivos hasta la longitud del bloque. Una rampa puede terminar en la siguiente cuadra. El anfitrión rastrea los acontecimientos pendientes a través de las solicitudes.

A `checked` el resultado permite un nuevo examen. El host de referencia requiere subvenciones booleanas, confirma por separado y vuelve a comprobar el acceso, bloquear la identidad y el catálogo después de la devolución de la mano. Retorno de una oferta vencida o sustituida `stale-block`. Revoked access returns `denied`. Ni envía audio. Las firmas y decisiones existentes de SDK no cambian.

[Ejecute los cheques emparejados](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="saved-device-automation-points"></a>
## Puntos de automatización de dispositivos guardados

`insertOstfpDeviceAutomationPoint`, `replaceOstfpDeviceAutomationPoint`, `removeOstfpDeviceAutomationPoint`

SDK 1.x admite un punto de paso del dispositivo numérico por edición en un OSTFP compatible con un compañero de sesión de producción. Dirija el carril por ID y utilice un integer Fuente no negativo seguro Tick. Insertar sólo en una garrapata vacía. Reemplazar o eliminar sólo un punto existente. Los valores varían de 0 a 1 inclusive. Retirar el último punto es rechazado. Después de eliminar el primer punto, la línea de referencia antes del siguiente punto no se resuelve.

Los escritores devuelven los bytes candidatos. Rechazan una identidad ZIP estable y preservan los bytes originales en un reemplazo sin cambios. El anfitrión de referencia comprueba la revisión guardada incluso después de un Deshacer exacto. Sólo booleano `true` confirma un permiso de ahorro o subvenciones. Los anfitriones que suministran cadenas o números deben pasar booleanos explícitos. Las firmas SDK no cambian.

[Ejecute el ejemplo pareado](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## Parameter Catalog reads

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog`

Leer un parámetro autorizado por host Revisión del catálogo 1 (hasta 65,536 UTF-8 bytes) para mostrar un control. Utilice el parámetro ID para la selección. Los nombres y las etiquetas de elección pueden repetirse. Mostrar el valor actual sólo con acceso de lectura. La escritura, la automatización y la modulación son donaciones independientes.

El SDK valida la estructura y los dominios. Revise la instancia devuelta y el producto contra el descubrimiento y el proyecto y la revisión contra la solicitud actual antes de mostrar los valores. Respuesta a la tubería denegada (en inglés)`null`) difiere de una lista válida de parámetro vacío. Se debe descartar una respuesta desajustada. Releer antes de proponer una edición. SDK 1.x conserva las firmas y diagnósticos existentes. No se necesita migración.

[Ejecute el ejemplo pareado](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="project-sync-notifications"></a>
## Notificaciones del proyecto Sync

SDK 1.x garantías serializadas in-process encuestas. Dar a cada proyecto abierto un único ID. Poll `notice` de la última **aceptadas** revisión, incluso para el remitente. Repita una encuesta perdida. On `notify`, ocultar la vieja instantánea y el uso `read` y `accept` para refrescar. Un nuevo aviso eleva la revisión mínima aceptable. Desconecte a los clientes de cerca.

Publicar puntos de vista autorizados completos después de la confirmación. Un compromiso o cierre compitiendo durante los aumentos de captura `SDK.STALE_ARTIFACT`. Un nuevo conjunto de alcances aumenta `SDK.INVALID_ARGUMENT`. Tampoco publica las opiniones rechazadas. No se necesita ninguna migración de firmas. Persistencia y exterior DAWs están fuera de esta garantía.

[Ejecute el ejemplo pareado](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)
