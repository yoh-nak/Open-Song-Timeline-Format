<a id="open-song-timeline-format-sdk-for-python"></a>
# SDK de OSTF para Python

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/python/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/python/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/python/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/python/README.md)



[Leer puntos de control MIDI guardados](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Tiempos de los fonemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[El lenguaje ilustrado de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/python/README.md)

El Python SDK **1.1.29** se prepara en un wheel para GitHub Releases. Lee partituras Core y paquetes OSTFP, conserva los bytes originales y ofrece edición acotada, validación y conversión. Su ejecución utiliza la biblioteca estándar de Python. [Versiones del SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [Especificaciones y alcance de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

Para mostrar barras repetidas en orden de rendimiento, llame `read_core_visit_note_window`. Cada resultado mantiene su nota de fuente y la puerta se escucha en ese paso. [El ejemplo trabajado](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) Una pista ahora puede descansar explícitamente en sólo un paso. [Exemplos de Per-track](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-wheel"></a>
## Instalar y inspeccionar la rueda local

Utilice un entorno virtual de proyecto con Python 3.11 o más reciente. Instalar la rueda descargada.

```sh
python -m pip install --no-index ./ostf_sdk_development-1.1.29-py3-none-any.whl
```

Para probar un paquete construido desde develop, usa su nombre real en el comando de instalación. Consulta la versión y las capacidades del SDK instalado con el ejemplo siguiente. El enlace de descarga anterior abre la versión publicada.

El siguiente ejemplo lista las ofertas declaradas por la vinculación instalada.

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

Con el opcional `pdf` extra, corre `ostf-convert export-pdf melody.ostf melody.pdf` para imprimir [sola melodía treble](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/score-pdf/README.md#en). Estable para el perfil de desarrollo documentado.

Try `ostf-convert import-musicxml score.musicxml new.ostf` para crear una puntuación independiente de Core. El [desarrollo estable del contrato de exportación](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/export.md#en) cubiertas `ostf-convert export-musicxml melody.ostf melody.musicxml` para 1–8 partes SDK alineadas. El CLI reabre y compara al candidato antes de escribir un nuevo archivo. Uso `ostf-convert export-mxl melody.ostf melody.mxl` para una sola puntuación comprimida. El mismo comando de importación acepta MXL dentro del perfil documentado. [Ejemplo y límites](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/roundtrip.md)

Uso `ostf-validate --auto-core song.ostf` para validar una puntuación standalone. El informe JSON identifica los controles ejecutados. El SDK también proporciona `ostf-convert` y `ostf-lite`. Cada operación tiene sus propios ingresos, presupuestos y diagnósticos apoyados. [API de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="lite変換"></a>
### Un poco de conversión

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

Para la conversión y el informe se especifica un nuevo nombre de archivo. Si no se puede ejecutar una reducción estricta, se puede ver los elementos rechazados en el informe. El límite de uso que se debe dar. `--max-input-bytes`、`--max-output-bytes`、`--max-events` Y es.

<a id="develop-from-source"></a>
## Desarrollarse de la fuente

En el repositorio root run `python tools/bootstrap_baseline.py`Entonces `python -m unittest discover -s sdk/python/tests`. Para utilizar el enlace de fuente en un entorno virtual, `python -m pip install -e sdk/python`. El backend de la construcción está encendido a las herramientas de configuración 77.0.3.

El SDK está bajo la licencia MIT. Ver `LICENSE` y `UNICODE-LICENSE` para las notificaciones incluidas.

[SDK 0.2.0 ejemplo de ventana de nota y piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="scale-additions"></a>
<a id="adding-scales--sdk-1x"></a>
## Añadiendo escalas · SDK 1.x

Utilice la raíz del paquete para leer la armonía cruzando una selección y añadir una escala de tiempo
sin cambiar los acordes o escalas existentes.

```text
read_draft_scale_context(source, max_byte_length, start_tick, end_tick) -> DraftScaleContext
encode_draft_scale_context(context) -> bytes
parse_draft_scale_additions(source, start_tick, end_tick) -> tuple[dict, ...]
stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing) -> tuple[dict, ...]
write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal) -> DraftCoreScaleOutput
write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, *, candidate=False) -> ByteSequence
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
parse_draft_note_splits(source, selected_notes) -> tuple[dict, ...]
stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids) -> tuple[dict, ...]
write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids) -> DraftCoreNoteSplitOutput
write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, *, candidate=False) -> ByteSequence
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
parse_draft_velocity_changes(source) -> tuple[DraftVelocityChange, ...]
write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes) -> DraftCoreVelocityOutput
write_ostfp_note_velocities(source, expected, limits, *, track_id, clip_id, selected_note_ids, changes, candidate=False, external_assets=None, reviewed_score=None) -> ByteSequence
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

`negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None`

La misma función está disponible desde `ostf_sdk` y `ostf_sdk.tools`. Ambas importaciones, nombres de palabras clave y semántica de selección están cubiertas por el contrato SDK 1.x Python. Los llamados existentes mantienen el nombre del borrador.

```python
from ostf_sdk.tools import negotiate_draft_tool

target = "track-range"
row = dict(operation="listen", target=target, requiredHostFeatures=[])
host = dict(revisions=[1, 2], operations=[row])
tool = dict(revisions=[2, 3], operations=[dict(row, requiredHostFeatures=["start", "stop", "track-output"])])
features = {"start", "stop", "track-output"}
assert negotiate_draft_tool(host, tool, target, features) == {"revision": 2, "operations": ["listen"]}
features.remove("stop")
assert negotiate_draft_tool(host, tool, target, features) is None
```

Paso declaraciones descodificadas con nombres no vacíos. Utilice el entero positivo más alto compartido hasta 2**53 - 1. Los booleanos no califican. Todas las filas se aplican a cada revisión anunciada. Las filas anfitrionas identifican las operaciones soportadas y los pares de destino. Para el objetivo exacto, cada fila de herramientas requiere cada función lista. Las filas alternativas califican de forma independiente. Cada operación aparece una vez en el primer orden de herramientas elegibles. No hay revisiones comunes ni retornos de operación elegibles `None`. Los resultados son diccionarios frescos con listas mutables independientes.

Para un solo pase de características disponibles `{"stop"}` o `["stop"]`. Una cuerda desnuda o bytes ahora regresa `None` para evitar los partidos de subestring. Las listas de requisitos malformadas no pueden conceder una operación. Use una lista vacía para no tener requisitos. Validar declaraciones de alambre antes de negociar. Revise después de los cambios de host o selección. El descubrimiento, el transporte de propuestas, la autorización, la ejecución y el Deshacer tienen contratos separados.

<a id="immediate-parameter-changes"></a>
## Cambios del parámetro inmediato

`check_draft_tool_parameter_proposal(catalog, request)`

Utilice un catálogo nuevo tipo para comprobar un cambio de ganancia propuesto. El SDK verifica el objetivo, revisiones, lee y escribe subvenciones, valor actual y dominio. El anfitrión posee confirmación y envío nativo. Las firmas existentes de SDK no cambian.

Para Apply y Deshacer el adaptador de referencia sincronizado debe devolver el valor observado exacto con `applied`. Un valor perdido, mal tipo o diferente produce `reopen-required`. El escrito puede haber ocurrido ya. Reabrir e inspeccionar el dispositivo antes de reintentar. El anfitrión de referencia no emite un recibo de éxito ni adelanta la revisión en este caso. La sesión de Python también cierra Project Sync y revoca las manijas del cliente.

[Ejecute los cheques de referencia](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-automation-validation"></a>
## Validación de la automatización de bloques

`check_draft_tool_parameter_proposal(catalog, request, block)`

SDK 1.x comprueba una revisión 1 paso o propuesta de rampa lineal contra un catálogo autorizado y bloque host-issued. Los offsets de marcos deben aumentar estrictamente dentro de `[0, frameCount)`. Las lámparas requieren un parámetro numérico explícitamente habilitado. Las duraciónes son números enteros positivos hasta la longitud del bloque. Una rampa puede terminar en la siguiente cuadra. El anfitrión rastrea los acontecimientos pendientes a través de las solicitudes.

A `checked` el resultado permite un nuevo examen. El host de referencia requiere subvenciones booleanas, confirma por separado y vuelve a comprobar el acceso, bloquear la identidad y el catálogo después de la devolución de la mano. Retorno de una oferta vencida o sustituida `stale-block`. Revoked access returns `denied`. Ni envía audio. Las firmas y decisiones existentes de SDK no cambian.

[Ejecute los cheques emparejados](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="saved-device-automation-points"></a>
## Puntos de automatización de dispositivos guardados

`insert_ostfp_device_automation_point`, `replace_ostfp_device_automation_point`, `remove_ostfp_device_automation_point`

SDK 1.x admite un punto de paso del dispositivo numérico por edición en un OSTFP compatible con un compañero de sesión de producción. Dirija el carril por ID y utilice un integer Fuente no negativo seguro Tick. Insertar sólo en una garrapata vacía. Reemplazar o eliminar sólo un punto existente. Los valores varían de 0 a 1 inclusive. Retirar el último punto es rechazado. Después de eliminar el primer punto, la línea de referencia antes del siguiente punto no se resuelve.

Los escritores devuelven los bytes candidatos. Rechazan una identidad ZIP estable y preservan los bytes originales en un reemplazo sin cambios. El anfitrión de referencia comprueba la revisión guardada incluso después de un Deshacer exacto. Sólo booleano `true` confirma un permiso de ahorro o subvenciones. Los anfitriones que suministran cadenas o números deben pasar booleanos explícitos. Las firmas SDK no cambian.

[Ejecute el ejemplo pareado](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## Parameter Catalog reads

`parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog`

Leer un parámetro autorizado por host Revisión del catálogo 1 (hasta 65,536 UTF-8 bytes) para mostrar un control. Utilice el parámetro ID para la selección. Los nombres y las etiquetas de elección pueden repetirse. Mostrar el valor actual sólo con acceso de lectura. La escritura, la automatización y la modulación son donaciones independientes.

El SDK valida la estructura y los dominios. Revise la instancia devuelta y el producto contra el descubrimiento y el proyecto y la revisión contra la solicitud actual antes de mostrar los valores. Respuesta a la tubería denegada (en inglés)`null`) difiere de una lista válida de parámetro vacío. Se debe descartar una respuesta desajustada. Releer antes de proponer una edición. SDK 1.x conserva las firmas y diagnósticos existentes. No se necesita migración.

[Ejecute el ejemplo pareado](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="project-sync-notifications"></a>
## Notificaciones del proyecto Sync

SDK 1.x garantías serializadas in-process encuestas. Dar a cada proyecto abierto un único ID. Poll `notice` de la última **aceptadas** revisión, incluso para el remitente. Repita una encuesta perdida. On `notify`, ocultar la vieja instantánea y el uso `read` y `accept` para refrescar. Un nuevo aviso eleva la revisión mínima aceptable. Desconecte a los clientes de cerca.

Publicar puntos de vista autorizados completos después de la confirmación. Un compromiso o cierre compitiendo durante los aumentos de captura `SDK.STALE_ARTIFACT`. Un nuevo conjunto de alcances aumenta `SDK.INVALID_ARGUMENT`. Tampoco publica las opiniones rechazadas. No se necesita ninguna migración de firmas. Persistencia y exterior DAWs están fuera de esta garantía.

[Ejecute el ejemplo pareado](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="midi-session-preview"></a>
## MIDI sesión vista

Utilice la rueda Python de desarrollo para audir una propuesta sobre una pista melódica seleccionada y revisar una nueva toma antes de la adopción. Importar el módulo opcional directamente. La rueda publicada 1.1.27 lo precede. La revisión existente 1 Los IDs y el transporte de herramientas son inalterables.

```python
from ostf_sdk.midi_session import EDIT, LISTEN, Selection, Session, Snapshot

def audition(host, tool):
    session = Session(host, tool)
    scope = host.selection()  # Selection("melody", 0, 960)
    if LISTEN in session.available(scope):
        session.apply(session.prepare(LISTEN, scope))
    return session  # Call session.stop() when the listener finishes.

def adopt(host, tool, approve):
    session = Session(host, tool)
    group = host.selection()  # Selection("melody", 0, 960, "melody-takes")
    plan = session.prepare(EDIT, group)
    if approve(session.validate(plan)):
        return session.apply(plan)  # Retain this Snapshot for session.undo(receipt).
```

| Python llamada | Resultado y responsabilidad |
|---|---|
| `Snapshot(project, revision, score)` | Immutable project ID, nonnegative safe integer revision and original Core 6.0.0 bytes, at most 262,144 bytes. |
| `Selection(track, start, end, group=None)` | Gama de Tick Fuente medio abierto. Omitir al grupo para la audición. Una edición debe abarcar una propiedad entera Take Group. |
| `Session(host, tool).discover()` | Descriptor de `tool.describe() -> bytes`. El descubrimiento solo no puede autorizar la ejecución. |
| `available(scope)` | Tuple de operaciones. Requisitos `tool.propose(wire) -> bytes`, `host.snapshot()`, `host.selection()`, explícita `host.supports(feature, scope) is True` y métodos de enrutamiento. |
| `prepare(op, scope)` | Plan inmutable vinculado al proyecto, revisión, puntuación digest, selección y respuesta de la herramienta. Mantenga este opaco y local. |
| `validate(plan)` | Diccionarios de notas referentes de selección para LISTEN o candidatos Los bytes Core para EDIT. Sin compromiso. |
| `apply(plan)` | Revalidate después de la confirmación. LISTEN calls `host.start(base, scope) -> token`Entonces `host.output(token, track, notes)` y no devuelve a ninguno. EDIT llamadas `host.commit(base, scope, score) -> Snapshot`. |
| `stop()`, `disconnect()` | Llamada `host.stop(token)` una vez por audición activa. Desconectar retira la herramienta. Una parada fallida deja el mango disponible para reingresar. |
| `undo(receipt)` | Requiere la recepción actual y la concesión de undo, luego llame `host.undo(receipt) -> Snapshot`. |

Corre en el hilo de control de host serializado. El host debe comparar atómicamente la selección y la base exacta, guardar la nueva puntuación y registrar los bytes originales para Undo. Debe rechazar el estancamiento Deshacer dentro de su propia transacción. El SDK no posee persistencia, dispositivo de audio o transporte. Una respuesta de la herramienta se limita a 65.536 bytes y 1–128 notas obtenidas por entero. No hay selecciones dinámicas, opciones Clip, extensiones o datos de generación para la edición. Handle `ValueError` para los planes estancos o inválidos `SdkError` para el diagnóstico de SDK. Los errores de host y Tool se propagan.

[Ejecuta al consumidor aislado](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tool-session/README.md#installed-midi-session)

<a id="score-workspace--python-cli-preview"></a>
## Espacio de trabajo de puntuación · Python CLI vista

La rueda de desarrollo se instala `ostf-score-edit`. La rueda 1.1.27 publicada precede a este comando. Mantener el desarrollo construido en un entorno separado. Este CLI puede cambiar.

| Command | Effect |
|---|---|
| `ostf-score-edit init DB INPUT` | Copie una puntuación Core 6.0.0 o solo una puntuación OSTFP en un nuevo espacio de trabajo local SQLite. Regrese el primero `base`. |
| `ostf-score-edit status DB` | Lea la base actual, revisión, disponibilidad SHA-256 y Undo. |
| `ostf-score-edit preview DB OP PROPOSAL --base BASE SELECTION` | Compruebe el alcance seleccionado y mostrar los valores propuestos, candidatos digerir y aprobar ficha sin comprometer. |
| `ostf-score-edit apply DB OP PROPOSAL --base BASE SELECTION --approve TOKEN` | Recomputa la vista previa dentro de una transacción de escritura. Comunica los nuevos bytes y una instantánea Undo juntos. |
| `ostf-score-edit undo DB --base BASE` | Restaurar los bytes anteriores, consumir la instantánea Undo y avanzar la revisión. |
| `ostf-score-edit export DB OUTPUT --base BASE` | Escribe un nuevo archivo. Se rechazan los caminos existentes. |

`OP` Es `edit-note-velocity` o `split-notes` con `--track ID --clip ID --note ID` (repetidas) `--note` para múltiples notas). Para las divisiones, suministre uno `--new-id ID` por nota extra en orden de propuesta. Para `edit-scale`, uso `--ticks START END` con un extremo exclusivo. Pase la revisión correspondiente 1 UTF-8 JSON array de propuesta como archivo, hasta 65.536 bytes. El límite de entrada y paquete ampliado es 4 MiB. Sólo se encuentran en alcance notas soportadas directas y solo proyectos de puntaje.

Revise la vista previa antes de suministrar su ficha. El token vincula el espacio de trabajo, la revisión, la entrada, la selección, los bytes de propuestas y la producción. No autentica a un usuario. A no-op returns `unchanged` sin reemplazar a Undo. Una base de establos o diferentes retornos de edición aprobados `SDK.STALE_ARTIFACT`. Sobre rechazo leído `status` y revisar una propuesta nueva. Comandos emiten JSON y salida 0 sobre el éxito o 1 sobre el rechazo. Errores de argumento salida 2.

La base de datos es la copia de trabajo. Las ediciones posteriores al archivo importado son independientes. El CLI nunca escribe de nuevo a ese archivo o controla un DAW. Cada edición exitosa reemplaza la instantánea Undo. Mantenga los anfitriones de referencia existentes para el descubrimiento y transporte de herramientas externas.

[Ejemplo y verificación](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="dawproject-note-exchange--develop-preview"></a>
## Intercambio de notas de DAWproject · desarrollo de vista previa

Run `ostf-convert export-dawproject score.ostf --preview` o `ostf-convert import-dawproject notes.dawproject --preview`. Revisar las pérdidas y utilizar la aprobación devuelta para un nuevo archivo. [Ambas direcciones y límites](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/dawproject-cli.md#en).

<a id="vocal-files--develop-preview"></a>
## Archivo Vocal · desarrollo de previsualización

Con la [ambiente cerrado opcional](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/vocal-cli.md#guide)y Run `ostf-convert convert-vocal source.svp target.ustx --preview` en archivos de confianza. Revisa el informe antes de ahorrar. Core, SVP, VSQX, VPR, USTX, VST y UST usan el mismo comando.

<a id="piano-roll-tools-preview"></a>
### Previsualización de las herramientas Piano-roll

Uso `ostf-score-edit tool-describe` para descubrir cuatro operaciones opcionales y `tool-request` para enviar una vista de puntuación seleccionada a una herramienta. Con el mismo descriptor y selección, uso `preview` y `apply` para comprobar y guardar la colocación de Notas, Nota cambios de puerta o valores MIDI guardados. Las operaciones de herramientas en esta vista previa aceptan núcleo independiente 6.0.0. Ver el [formas de alambre, argumentos de comandos y repetición](../../examples/sdk/tools-editing/README.md#piano-roll-tools).

<a id="managed-project-sync-preview"></a>
## Gestionado proyecto sincronización vista previa

Rueda de desarrollo solamente. Importación de `ostf_sdk.project_sync`. Existencia
`ostf_sdk.tools.ProjectSyncHost` y `ProjectSyncClient` Los que llaman no necesitan migración.

```python
from ostf_sdk.project_sync import ProjectSession, ProjectView

def update(original, edited, note_id):
    def views(data):
        # This harmony-only edit retains the same note.
        return {"score": ProjectView(data, frozenset({note_id}))}

    host = ProjectSession("open-42", original, views)
    try:
        editor = host.subscribe("score")
        watcher = host.subscribe("score", (note_id,))
        reviewed = editor.snapshot
        host.commit(editor, reviewed, edited)
        assert watcher.selection == (note_id,)
        host.undo(editor, editor.snapshot)
        assert watcher.snapshot.view == original
    finally:
        host.close()
```

- `ProjectSession(instance_id: str, project: ByteSequence, project_views: Callable[[ByteSequence], Mapping[str, ProjectView]])` posee un proyecto abierto en un hilo de control serializado. Utilice un ID único por apertura. El callback puro devuelve cada alcance autorizado como `ProjectView(data: ByteSequence, visible_ids: frozenset[str] = frozenset())` en cada cambio. Los nombres de alcance están fijos. Sus excepciones se propagan antes de la publicación.
- `subscribe(scope: str, selection: tuple[str, ...] = ()) -> Subscription` conserva visibles distintas IDs en orden. Leer `Subscription.snapshot: ProjectSyncSnapshot | None` y `selection: tuple[str, ...]` de nuevo después de cambios. Suelto IDs Quedate sin ser elegido. `replace_grant(sub, scope) -> Subscription` retira el original sobre el éxito. Si el reemplazo es inválido, el original permanece activo. Uso `revoke(sub) -> None` para retirar el acceso inmediatamente. `close() -> None` retira a todos los lectores. Discutir cualquier dato copiado previamente sobre la jubilación.
- `commit(sub, base, project: ByteSequence) -> int`, `undo(sub, base) -> int` y `redo(sub, base) -> int` requiere la instantánea exacta revisada por el solicitante para esta suscripción. Un cambio aumenta la revisión, comenzando a 1. Los bytes iguales mantienen la historia y la revisión. One Undo y Redo están disponibles. Una nueva edición reemplaza a la rama de redo. `notice(sub, after_revision: int) -> dict[str, str | int] | None` coalesces actualizaciones sin reconocer la entrega.
- `SDK.STALE_ARTIFACT` requiere una nueva revisión o suscripción. `SDK.INVALID_ARGUMENT` cubre vistas malformadas, alcances desconocidos, selecciones inválidas e historia no disponible. Manténganse `host.project: ByteSequence`, escriba autorización, validación y confirmación en el host de confianza. Sólo envía vistas autorizadas a Herramientas. Este ayudante en memoria no ahorra, implementa un transporte o impone el aislamiento del proceso.

[Consumo instalado](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#managed-project-sync)

<a id="stored-project-sync-preview"></a>
## Proyección del proyecto almacenado

Uso `ostf_sdk.project_sync.StoredProjectSession` cuando dos ventanas de host pueden editar
el mismo proyecto guardado. Existiendo en memoria `ProjectSession` Los usuarios no necesitan migración.
En un hilo de host serializado, abre un callador `SqliteEfficientCheckpointStorage`
y reservar un espacio de nombres por proyecto. Inicia un nuevo espacio de nombres una vez con
`storage.replace(namespace, None, original, "create-id")` y comprobar el estado
`saved`. Nunca reutilizar el espacio de nombres para otro proyecto.

```python
from ostf_sdk.project_sync import StoredProjectSession

def prepare_edit(storage, views, edited):
    session = StoredProjectSession("window-42", storage, "song", views)
    editor = session.subscribe("score")
    session.commit(editor, editor.snapshot, edited)
    # Keep the session open in the host until the conflict is resolved.
    return session, editor

# session, editor = prepare_edit(storage, views, edited)
# revision = session.save(editor, editor.snapshot, "save-42")
```

- `StoredProjectSession(instance_id, storage, namespace: str, project_views)` lee los bytes existentes. Use el mismo contrato de proyección que [ProjectSession](#managed-project-sync-preview). Validar artefactos y autorizar escritos en el host. Una suscripción es un cheque de frescura, no escribir permiso.
- `save(sub, base: ProjectSyncSnapshot, operation_id: str) -> str` devuelve el nuevo `storage_revision`. La instantánea revisada debe ser actual. Guardar hojas Notificaciones de herramientas e historial de proyectos sin cambios. `saved_revision: int` seguimientos adoptados **período de sesiones** revisión. Retener el espacio de nombres, pre-save revisión de almacenamiento, identidad de byte exacta y operación única ID antes de escribir.
- En una respuesta perdida, reingrese el invariable pendiente ahorre con el mismo ID o llamada `storage.read_save_receipt(namespace, prior_revision, identity, operation_id)` después de la reapertura. Un recibo prueba que la escritura se cometió. Revise la cabeza por separado. Un recibo perdido no autoriza una sobreescritura incondicional. Utilice un nuevo ID de operación para un nuevo ahorro. Las excepciones SQLite se propagan.
- `reload(sub, base, reviewed: EfficientCheckpointRecord, *, discard_unsaved=False) -> int` toma el disco de `storage.read(namespace)`. Preserve/exportar bytes locales primero si es necesario. Establezca la bandera a True sólo después de la confirmación explícita de ambas versiones revisadas. La adopción refresca las vistas actuales y aclara Undo/Redo. Una carga limpia del mismo puesto de control es un no-op. Otros escritores pueden avanzar después de la lectura final. El siguiente ahorro comprueba la revisión adoptada.
- `SDK.STALE_ARTIFACT` requiere una nueva revisión para un puesto de control perdido, un mango establo, un conflicto o un descarte no confirmado. `SDK.IDEMPOTENCY_CONFLICT` indica un ID reutilizado con una base o contenido diferente. Rendimiento de IDs vacías `SDK.INVALID_ARGUMENT`. Rendimiento de límites de byte de almacenamiento `SDK.RESOURCE_LIMIT`. Cerrar el período de sesiones y el almacenamiento por separado.

[Prueba de conflictos y recuperación ejecutables](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#stored-project-sync)

<a id="conversion-worker-v1--branch-preview"></a>
## Conversor v1 · vista previa de rama

Run `python -m ostf_sdk.conversion_worker` en tubos binarios para intercambiar notas DAWproject o exportar pistas vocales seleccionadas. El paquete instalado incluye `conversion_example.cpp` y `python -m ostf_sdk.conversion_demo CLIENT`. [Protocolo, requisitos previos y repetición](../../examples/sdk/conversion-host/README.md#wire). Esta interfaz está ausente del paquete publicado 1.1.28.
