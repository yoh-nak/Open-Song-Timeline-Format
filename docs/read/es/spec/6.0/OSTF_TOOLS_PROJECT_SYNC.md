<a id="ostf-tools-project-synchronization"></a>
# OSTF Tools Sincronización del proyecto

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![Español](../../../../images/nav/lang-es.svg)](OSTF_TOOLS_PROJECT_SYNC.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

**Especificación en desarrollo.** La revisión 1 de Project Sync es una capacidad opcional en tiempo de ejecución que acompaña al [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md). Tanto el host como el Tool deben admitirla antes de anunciar operación sincronizada. El contrato es independiente del transporte. La integración opcional VST3 usa una interfaz separada. Los formatos de archivo Core, OSTFP y Plugin Context se mantienen.

<a id="update-every-open-tool"></a>
## Actualiza cada herramienta abierta

La DAW es propiedad del estado actual del proyecto. Cuando acepta un editar en el proyecto, deberá anunciar el nuevo estado para cada suscripción activa de Project Sync para ese proyecto abierto, incluido la herramienta y las herramientas originales cuyas ventanas o selecciones no incluyen el material modificado. El DAW debe publicarlo sólo después de que se cumpla toda la edición. Escribir un archivo de proyecto al disco es innecesario para notificar una edición aceptada en memoria.

Las herramientas deben actualizar automáticamente la vista completa del proyecto que cada uno tiene autorización para leer. Esta vista incluye los datos utilizados en el fondo, como la armonía utilizada por un editor de velocidad, incluso cuando su ventana muestra sólo Notas seleccionadas. La visión del usuario, la selección y el alcance editable permanecen inalterados por la notificación. Una herramienta con un menor alcance de lectura concedido recibe un señal de actualización y refresca que alcanza. La señal no concede permiso adicional de lectura o edición.

```mermaid
flowchart LR
  a["Tool A · edit harmony"] --> commit["DAW · commit project revision 42"]
  commit --> an["Tool A · refresh its view"]
  commit --> bn["Tool B · refresh authorized background data"]
  bn --> view["Tool B · keep selected notes on screen"]
```

<a id="runtime-messages"></a>
## Mensaje de Runtime

El anfitrión asigna un ID de suscripción opaco a una instancia de herramientas, una instancia de proyecto abierta y una subvención de lectura. Un nuevo proyecto abierto o cambiado leyendo subvención requiere una nueva suscripción. Un ID de canción o nombre de archivo no puede sustituir por un ID de instancia abierta. La revisión de sincronización es un integrador seguro positivo asignado por el anfitrión para la instancia abierta. Se incrementa por uno para cada actualización comprometida, incluyendo Undo o Redo, y nunca vuelve con los datos. Antes de que el rango de revisión se exhauste, el anfitrión cierra el dominio de revisión y establece un nuevo ID de instancia abierta y suscripciones. Este número es separado de la revisión del protocolo y no requiere un campo de revisión de núcleo salvado.

| Exchange | Datos y comportamiento requeridos |
|---|---|
| Subscribe | Establecer la subvención y capturar su snapshot inicial de forma atómica con la inscripción, así que un compromiso concurrencial no puede ser perdido. |
| Actualización del proyecto | Envíe el ID de suscripción y la nueva revisión del proyecto. La notificación invalida la vista de lectura anterior y no lleva datos o IDs modificados. |
| Leer el actual snapshot | La herramienta proporciona su ID de suscripción y la revisión mínima que ha aprendido. El anfitrión devolverá una visión autorizada completa y consistente para esa revisión o una nueva, o señales de que la solicitud debe ser retirada o la suscripción ha terminado. |
| Close | Invalidar la suscripción a Tool close, Project close o leer el cambio de subvención. Ignore mensajes tardados; recibe una snapshot bajo una nueva suscripción para reconectarse. |

El aviso a continuación identifica una revisión realizada, no los datos en sí. Un transporte debe preservar la asociación entre cada visión y su suscripción y revisión. Las grandes vistas se pueden leer en partes sólo desde una sola imagen de vista. No hay necesidad de adaptar el proyecto al buffer de propuesta existente.

```json
{"subscriptionId":"sub.velocity","projectRevision":42}
```

<a id="ordering-and-pending-proposals"></a>
## Ordenar y presentar propuestas

1. El anfitrión puede confirmar las notificaciones a la última revisión, pero debe entregar la última revisión incluso cuando la herramienta está abierta en el fondo. La herramienta marca su visualización cache cuando llega una revisión más reciente, planifica un refresco sin esperar el foco de UI, y ignora revisiones duplicadas o mayores. Incluso si los avisos intermedio son descuidados, un snapshot completo repara el cache. Si la conexión se rompe, suspende el trabajo dependiente del proyecto hasta que la vista sea refrescada.
2. Reemplazar la vista compartida antigua de forma atómica después de recibir una snapshot autorizada completa, al menos tan nueva como la revisión más alta observada. Descarga un snapshot más antiguo o incorrecto de suscripción. Resuelve selecciones retenidas utilizando IDs estables y selecciones claras o de bandera cuyos objetos ya no existen. Los controles de localización de herramientas y los diseños no publicados pueden ser mantenidos.
3. Cualquier propuesta pendiente basada en una revisión anterior se vuelve estable, incluso si su propia selección no fue afectada. El anfitrión verifica la instancia exacta del proyecto y la revisión en el comité. Una herramienta sólo puede recomputar desde la vista refrescada bajo las reglas de confirmación de edición existentes. Refrigerar solo nunca aplica una propuesta pendiente.
4. Notificar una edición aceptada de una herramienta, DAW o otra fuente, independientemente de la pista que se muestra. Undo y Redo siguen el mismo camino con nuevas revisiones. Las previsiones, los declinos, las propuestas rechazadas, las editorias no-op y una reserva sin cambios no avanzan la revisión o desencadenan una actualización. Serializar la entrega en el camino de control del anfitrión, fuera de la llamada de audio y después de liberar los bloqueos de edición.

<a id="using-the-sdk-in-the-tool"></a>
### Usar el SDK en la herramienta

Crea un ProjectSyncClient desde la imagen inicial autorizada. La alimentación que se observa en el camino de control. Cuando informa de una lectura pendiente, solicite la suscripción y la revisión mínima que proporciona. Deja la respuesta completa de vuelta al cliente. Una nota más nueva supera una lectura extraordinaria. Mientras la vista es estancada o desconectada, el cliente no exponerá ninguna imagen de vista actual. El estado de UI local puede mantener la última pantalla, pero no puede usar esa pantalla como datos de proyecto frescos.

Un duplicado no crea trabajo adicional. Una respuesta retardada sólo puede completar una lectura si pertenece a la suscripción actual y cumple con la revisión más reciente observada. Crea un nuevo cliente después de conectarse con una nueva suscripción y su snapshot inicial. El SDK no planifica I/O, mantiene temporadas o reemplaza el control de revisión de edición final del anfitrión.

Los hosts de TypeScript y Python pueden reemplazar una suscripción activa en la ruta de control serializada. El host valida el nuevo alcance de lectura antes de emitir su instantánea. Si el reemplazo se completa, termina la suscripción anterior y conserva la revisión del proyecto. El Tool crea un cliente nuevo a partir de la instantánea recibida. [Diagrama y ejemplos de reemplazo de permisos](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="vst3-binding"></a>

## VST3 de vinculación

Las [declaraciones experimentales de C++](../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp) exponen una interfaz opcional en el componente Tool cargado. El host la descubre por separado del soporte de edición y proporciona una fuente de solo lectura vinculada a una suscripción. Cerrar o revocar la suscripción invalida la fuente. Al conectar una fuente nueva, el Tool reemplaza la anterior y descarta todas sus instantáneas. Una fuente nula desconecta el Tool.

Sólo la vía de control del anfitrión llama a añadir y cambiar la notificación. La herramienta registra la revisión más alta recibida y los horarios se captan después de que el llamamiento vuelva, sin esperar por el foco de UI. En el anexo se planifica una captura inicial de la revisión 1 o más reciente. En éxito, la fuente emite una referencia a una vista UTF-8 JSON inmutable, válida para múltiples lecturas limitadas en la misma revisión. El suscriptor debe rechazar la opinión si la suscripción cambia. La forma de la vista autorizada pertenece a la licencia de lectura, y una licencia de puntuación entera devuelve los bajos JSON core originales comprometidos.

El éxito de Attach mantiene la fuente no nula. Detach lo libera y debe funcionar incluso cuando el proyecto se cierre. El éxito de la captura devolve una referencia de vista propiedad; el retiro o el fracaso devolve cero. El anfitrión rechaza la captura en una fuente revocada. Cada vista presenta una revisión segura positiva y una longitud de byte segura. Debe copiar todo el espacio solicitado o fallar sin escribir. Los llamadores revisan las longitudes y rechazan vistas excesivas o incompletas. El anfitrión asocia las notificaciones queudadas con el anexo actual y cae las notificaciones para un anexo anterior antes de invocar la herramienta. El anfitrión serializará el ciclo de vida, las notificaciones y la adquisición de snapshot; ninguna parte invoca este contrato en la llamada de audio o permite que las excepciones cruzan el ABI. El anfitrión debe deshacerse antes de liberar su componente.

<a id="implementation-and-conformance"></a>
## Implementación y conformidad

Testar dos herramientas abiertas en el mismo proyecto, más una herramienta en un proyecto abierto diferente. Con una herramienta que muestra armonía y la otra que muestra Notas, comete un edito de escala. Verificar la segunda herramienta puede leer la armonía actualizada en su vista de fondo mientras mantiene su selección. También ejercitar Undo, una edición pendiente, mensajes congelados y retrasados, reconectar, y una concesión de lectura estrecha. Verifique que el proyecto no relacionado no reciba ningún aviso y que la concesión estrecha no proporciona datos adicionales.

Los SDK de TypeScript y Python proporcionan un alojamiento de Project Sync en el proceso. El DAW proporciona vistas inmutables por alcance autorizado, serializan las llamadas de alojamiento y los avisos de encuentro en su ruta de control. Un aviso permanece disponible hasta que el abogado avance su revisión. El anfitrión no se compromete a editar o planificar la encuesta. Los ejemplos de referencia utilizan la misma escala edit y Undo en ambos SDKs. Un test de referencia de Windows carga dos instantes del mismo test nativo VST3 y verifica que tanto las vistas editadas como las vistas no editadas después de la notificación de control-path. Es una obligación experimental. La interoperabilidad independiente de DAW permanece abierta.

<a id="read-views-from-a-saved-edit-and-undo"></a>
### Leer las vistas de una edición guardada y su Undo

Usa los [comandos de compilación nativa](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding) para compilar la prueba de Windows, el cargador de propuestas y el VST3 de prueba. Compila el SDK de TypeScript y ejecuta lo siguiente.

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

El host de referencia lee la armonía seleccionada desde Core y pide al VST3 de prueba añadir una escala OSTF mediante la interfaz de propuestas compartida. Aplica la propuesta y guarda la partitura Core en SQLite. Abre ese punto de control mediante otra conexión, restringe un Tool a su nota seleccionada y usa Undo para restaurar y guardar los bytes originales. Dos instancias del mismo módulo VST3 reciben las vistas mediante el enlace experimental de Project Sync. El cargador de propuestas y la prueba de sincronización usan instancias distintas.

Añade `--ostfp` para ejecutar la misma prueba con el [proyecto de dos envíos](../../../../../examples/sdk/mixer-sends/two-sends.ostfp). El SDK actualiza el SHA-256 de la partitura en el Manifest y en Production Session y, después, el SHA-256 de Production Session en el Manifest. Se conservan los bytes de la grabación, su enlace, la región de audio y los ajustes de mezcla. Undo restaura todo el ZIP de OSTFP byte a byte. Las instancias VST3 reciben solo las vistas autorizadas de la partitura.

Añade el ejecutable de Python después de `--ostfp` para ejecutar también el host de referencia de Python.

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

El host Python consulta el mismo módulo VST3 y abre una base SQLite separada. La prueba compara las solicitudes, los bytes de las propuestas devueltas y los bytes exactos de cada miembro guardado entre ambos hosts. Con Undo, Python y JavaScript restauran el ZIP original en sus respectivas bases. La ejecución nativa de Project Sync usa las vistas recargadas por el host JavaScript.

La ejecución con OSTFP también prueba otro escritor SQLite. Guardar después de la escritura ajena falla y deja intactos el artefacto y la revisión guardada que mantiene el primer host. Repetir el guardado no añade avisos. Un Undo en memoria publica una revisión nueva como de costumbre. Guardar ese Undo con una revisión obsoleta conserva el paquete del otro escritor.

```mermaid
sequenceDiagram
    participant Host as SDK reference host
    participant P as VST3 proposal instance
    participant Store as SQLite
    participant A as Tool A
    participant B as Tool B
    Host->>P: Request edit for the selected harmony
    P-->>Host: Scale addition proposal
    Host->>Store: Save and reload Core with the added scale
    Host-->>A: Notify revision 2, then narrow to the selected note
    Host-->>B: Notify revision 2, read the saved harmony
    Host->>Store: Undo, save and reload the original Core
    Host-->>A: Revision 3, read the same selected note
    Host-->>B: Revision 3, read the restored harmony
```

<a id="reload-an-ostfp-and-carry-its-storage-revision-forward"></a>
### Recargar un OSTFP y conservar su revisión de almacenamiento

La misma prueba con `--ostfp` recarga un cambio de título guardado por otra conexión SQLite. El gestor adopta la revisión de almacenamiento obtenida en esa lectura exacta solo después de que el SDK acepte la recarga. Si los bytes son idénticos y la revisión de almacenamiento es posterior, el adaptador la adopta y el proyecto no publica un aviso. Si otro escritor guarda después de la recarga, el siguiente guardado detecta el conflicto y conserva tanto la edición local como el OSTFP más reciente.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Writer as Other writer
    Manager->>Store: Read OSTFP bytes and storage revision
    Note over Manager: If view projection fails, keep the current view and save baseline
    Note over Manager: On successful retry, adopt the revision read with the package
    Writer->>Store: Commit a newer revision
    Manager->>Store: Save using the revision accepted at reload
    Store-->>Manager: Conflict, keep the newer OSTFP
    Note over Manager: Keep the unsaved local edit
```

Pasa un ejecutable de Python a la prueba `--ostfp` para repetir la recarga y la escritura en conflicto con el SDK de Python. La referencia compara cada miembro del ZIP en cuatro instantáneas: el guardado externo intermedio, el guardado del gestor, la edición local sin guardar y el guardado externo final.

En ambos ejemplos falla la proyección de la vista durante la primera recarga. Se conservan la revisión del proyecto, la vista suscrita y el token para el guardado condicional. El paquete externo permanece en SQLite. El siguiente guardado usa la revisión adoptada cuando la recarga se completa en un reintento.

Las pruebas de JavaScript y Python comparan cada miembro ZIP del paquete guardado, la versión local sin guardar y el paquete guardado por la otra conexión.

Si falla la creación de una vista, las revisiones del proyecto y del almacenamiento se conservan hasta que la recarga se complete.

<a id="recover-a-save-response-after-reload"></a>
### Recuperar la respuesta de un guardado después de recargar

En los ejemplos JavaScript y Python, SQLite confirma el primer guardado tras recargar y se descarta su respuesta directa. Antes de que el gestor consulte el comprobante, otra conexión guarda un título distinto. El gestor busca el ID de su operación, la revisión de almacenamiento esperada y los bytes exactos que escribió. El comprobante confirma la revisión de esa operación. La revisión de almacenamiento actual y el título posterior permanecen en SQLite. Una recarga explícita muestra ese título a los suscriptores.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Save as SQLite write connection
    participant Other as Other SQLite connection
    Manager->>Save: Save the OSTFP against the revision read at reload
    Note over Save: Commit the package and receipt together
    Save--xManager: Save response lost
    Other->>Save: Save a different title at a newer revision
    Manager->>Other: Look up operation ID, prior revision and written bytes
    Other-->>Manager: Return the original operation's revision
    Manager->>Save: Read the latest package for explicit reload
    Save-->>Manager: Return the newer package and revision
```

La referencia también prueba una solicitud que nunca llega a SQLite. Otro escritor confirma el ZIP idéntico con un ID de operación distinto. No hay comprobante para la operación original y repetirla con la revisión de almacenamiento antigua devuelve un conflicto. La sesión conserva la edición pendiente y no emite avisos de sincronización en ninguno de los dos intentos. Undo restaura los bytes anteriores como una revisión nueva del proyecto. La condición de recarga sigue exigiendo que la sesión esté anclada a su revisión guardada.

```mermaid
sequenceDiagram
    participant Manager as Session manager
    participant Store as SQLite
    participant Other as Other writer
    Manager-xStore: Save operation A never arrives
    Other->>Store: Save identical OSTFP as operation B
    Manager->>Store: Read the receipt for operation A
    Store-->>Manager: No receipt for A
    Manager->>Store: Replay operation A with the old storage revision
    Store-->>Manager: Conflict
    Note over Manager: Keep the working version pending
```

<a id="recover-after-the-ostfp-manager-stops"></a>
### Recuperar el guardado tras detenerse el gestor de OSTFP

En el ejemplo con procesos independientes, el gestor registra en SQLite el ID de operación, la revisión de almacenamiento esperada, el SHA-256 y la longitud en bytes. Luego termina antes del guardado condicional o después de que SQLite confirme pero antes de que la sesión reciba el resultado. Un gestor nuevo lee por separado el comprobante original y el paquete actual. Un escritor posterior puede cambiar el ZIP actual aunque exista el comprobante original. Si otro escritor guarda el mismo ZIP y el comprobante original no aparece, aquella operación sigue sin confirmarse. En ambos casos, el paquete reabierto conserva el WAV vinculado.

```mermaid
sequenceDiagram
    participant First as First manager
    participant Store as SQLite
    participant New as Restarted manager
    First->>Store: Record operation ID, expected revision and ZIP identity
    opt Save reaches SQLite before the process exits
        First->>Store: Commit OSTFP and receipt together
    end
    New->>Store: Look up the original operation in the journal and receipts
    Store-->>New: Original save revision or unconfirmed
    New->>Store: Read the current OSTFP
    Note over New: Open the current title and check the bound WAV
```

Con `--python`, JavaScript y Python se turnan como escritor interrumpido. En los ocho casos, los lectores independientes de ambos lenguajes coinciden en el comprobante original, la revisión y el título actuales, la identidad del ZIP actual y la identidad del WAV vinculado.

[Ejecutar el ejemplo de recuperación](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

Con `--python`, tanto JavaScript como Python actúan como el gestor que guarda y se detiene. Procesos independientes de ambos lenguajes comparan el resultado antes y después de otro guardado.

<a id="retry-with-the-retained-ostfp"></a>
### Reintentar el guardado con el OSTFP conservado

Si el gestor conserva por separado el ZIP exacto propuesto, puede cotejar su resumen y longitud en bytes con el registro previo y repetir explícitamente la operación original. Envía el ID de operación y la revisión de almacenamiento esperada originales. Si falta la propuesta o su identidad difiere de la registrada, se detiene antes de solicitar una escritura. Los procesos independientes de JavaScript y Python coinciden en los cinco resultados y verifican el ZIP actual y el WAV vinculado.

```mermaid
sequenceDiagram
    participant Manager as Restarted manager
    participant Store as SQLite
    Note over Manager: Verify the retained ZIP against the journal
    alt Proposal missing or identity differs
        Note over Manager: Stop before requesting a write
    else Proposal matches
        Manager->>Store: Replay the original operation and expected storage revision
        alt Prior Save has a receipt
            Store-->>Manager: Original receipt, keep the current ZIP
        else Prior revision is still current
            Store-->>Manager: New receipt, commit the retained ZIP once
        else A different Save advanced the revision
            Store-->>Manager: Conflict, keep the newer ZIP
        end
    end
```

La referencia también conserva dos operaciones pendientes con ID distintos y registros separados, la misma revisión base y ZIP idénticos byte por byte. Prueba ambos órdenes de reintento. La operación ganadora obtiene un comprobante y la otra devuelve un conflicto. Repetir la ganadora devuelve el mismo comprobante sin avanzar la revisión de almacenamiento.

Si dos operaciones pendientes guardan ZIP idénticos, el comprobante corresponde solo a la que se confirma primero. La otra devuelve un conflicto.

Una escritura idéntica de otra operación deja el guardado original sin confirmar. Deshacer publica una revisión nueva y sigue sujeto a la condición de recarga.

<a id="discard-local-edits-and-reload-the-stored-ostfp"></a>
### Descartar las ediciones locales y recargar el OSTFP guardado

El gestor revisa primero la revisión del proyecto en curso y confirma explícitamente el descarte del historial local. Pasa esa revisión y el OSTFP verificado del almacenamiento vinculado a `discardAndReloadSaved` o `discard_and_reload_saved`. Si el reemplazo se completa, publica las vistas en las suscripciones existentes, borra el historial anterior de Undo y Redo y adopta el token de almacenamiento de la misma lectura. Una revisión anterior o un fallo al generar la vista deja intacta la sesión. El siguiente guardado usa el token adoptado.

```mermaid
sequenceDiagram
    participant Admin as Session manager
    participant Store as SQLite
    participant Session as OSTF SDK session
    participant Clients as Subscribed tools
    Admin->>Store: Read and verify the externally saved OSTFP
    Admin->>Admin: Confirm discarding the reviewed local revision
    Admin->>Session: Discard and reload with that project revision and the stored bytes
    Session-->>Clients: New saved revision after successful replacement
    Admin->>Store: Save a later edit against the token from the accepted read
```

El ejemplo `--ostfp` comprueba en ambos SDK la confirmación con una revisión obsoleta, un fallo al generar la vista, el reemplazo cuando los bytes de trabajo ya coinciden con el paquete guardado, el borrado del historial y el siguiente guardado condicional.

La sonda nativa de Windows usa instantáneas del título y las notas seleccionadas tomadas antes y después de confirmar la recarga. Ambos Tools de prueba rechazan respuestas con revisiones anteriores y solicitan la nueva revisión a sus fuentes originales de alcance limitado. Cambia el título y se conservan los bytes de las notas seleccionadas. Una lectura repetida usa la vista en caché.

En la revisión de recarga, el host de referencia reemplaza el permiso de notas por uno de secciones en la misma instancia de Tool. Descarta el aviso pendiente del vínculo anterior y la fuente anterior rechaza nuevas capturas. El cliente SDK rechaza una instantánea en cola de la suscripción revocada. El permiso de secciones permite leer y no autoriza cambiar el título.

La siguiente edición del título publica una revisión en la suscripción de título que se mantuvo y en la suscripción de secciones de reemplazo. Los dos Tools capturan una vez. El guardado condicional posterior conserva la revisión del proyecto y no emite otro aviso. Al reabrir el OSTFP guardado se obtienen las mismas vistas de título y secciones que después de editar.

Después, el Tool de secciones se desconecta y se vuelve a conectar al OSTFP guardado en una sesión nueva. La nueva suscripción empieza en la revisión 1. El host descarta el aviso de revisión 9 en cola del vínculo anterior. La fuente anterior rechaza capturas y el Tool de título conserva su propia conexión.

```mermaid
sequenceDiagram
    participant Host as Windows reference host
    participant Title as Title Tool
    participant Notes as Note Tool
    Host-->>Title: Confirmed reload revision
    Host-->>Notes: Confirmed reload revision
    Note over Title,Notes: Earlier revision replies are rejected
    Title->>Host: Read the title at the new revision
    Notes->>Host: Read the selected notes at the new revision
    Host-->>Title: Restored title
    Host-->>Notes: Same notes, new revision
    Host-->>Notes: Replace the note grant with a section grant
    Note over Host,Notes: Drop the notice queued on the revoked attachment
    Host-->>Title: Send one new revision for the next edit
    Host-->>Notes: Send the next revision to the section grant
    Note over Host,Notes: Save persists that revision without a new notice
    Host-->>Notes: Reopen the saved OSTFP and attach a new subscription at revision 1
    Note over Host,Notes: Discard the old session's queued revision-9 notice
```

El ejemplo IPC de Node.js usa un editor y un efecto con suscripciones independientes. Ambos se actualizan cuando se confirma la recarga y descartan las vistas en cola de la revisión anterior del proyecto. Un gestor nuevo vuelve a abrir el paquete guardado tras la siguiente edición y emite suscripciones nuevas.

```mermaid
sequenceDiagram
    participant Editor as Editor process
    participant Manager as Session manager
    participant Effect as Effect process
    participant Reopened as New manager process
    participant Python as Python manager process
    participant Competing as Competing JavaScript manager
    Editor->>Manager: Submit a title edit
    Note over Manager: Save conflicts, then manager confirms discard and reload
    Manager-->>Editor: New revision on the existing title subscription
    Manager-->>Effect: New revision on the existing timing subscription
    Note over Editor,Effect: Drop queued views from the previous revision
    Manager->>Reopened: Next edit saved, then new manager opens the same archive
    Note over Reopened: Issue fresh subscriptions at session revision 1
    opt Optional Python manager
        Reopened-->>Python: Same saved SQLite checkpoint
        Note over Python: Check the ZIP, WAV and original Save receipt
        Competing-->>Python: Save a newer revision to the shared SQLite file
        Note over Python: Stale Save fails, manager confirms discard and reload
        Note over Python: Save a new title against the reloaded revision
        Python-->>Reopened: A fresh JavaScript manager opens the Python save
        Note over Reopened: Check the new ZIP, unchanged WAV and receipts
    end
```

[Ejecutar el ejemplo de participantes independientes](../../../../../examples/sdk/daw-extensions/README.md#recover-an-ostfp-with-independent-participants)

En el ejemplo de IPC local, el editor y el efecto funcionan en procesos separados y conservan sus suscripciones tras recargar. Ambos rechazan respuestas anteriores. Un nuevo gestor abre el paquete exacto después del siguiente guardado.

Tras recargar, la prueba VST3 de Windows cambia el acceso de un Tool de notas a secciones. Descarta los avisos pendientes de la conexión anterior. El Tool de título conserva su suscripción y guardar no provoca otra consulta.

El OSTFP guardado se vuelve a abrir en una nueva suscripción a partir de la revisión 1. El anfitrión descarta el aviso pendiente de la sesión anterior y el Tool de título conserva su conexión.

<a id="route-native-notices-by-attachment"></a>
### Dirigir los avisos nativos según la conexión

El host de referencia C++ mantiene un enrutador por Tool. Al encolar un aviso, marca la revisión con el token de la conexión vigente. Solo llama al Tool si la marca aún coincide al entregar el aviso. Descarta marcas de otro Tool, de una conexión retirada o del estado desconectado. Si rechaza un cambio de conexión, conserva el token existente. El host gestiona los permisos de la fuente, serializa el trabajo en la ruta de control y desconecta antes de liberar el Tool.

```mermaid
sequenceDiagram
    participant Queue as Host control queue
    participant A as Tool A router
    participant B as Tool B router
    Queue->>A: Deliver a notice stamped before A changed grants
    A-->>Queue: Drop the old stamp
    Queue->>A: Deliver a notice stamped for B
    A-->>Queue: Drop the other Tool's stamp
    Queue->>B: Deliver B's notice on its unchanged grant
    B-->>Queue: Forward to Tool B
```

La prueba con OSTFP y audio conecta un tercer Tool VST3 a una sesión OSTFP aparte. Las dos sesiones alcanzan la revisión 3. El host mezcla avisos válidos, retrasados, duplicados y de otra sesión. Cada Tool activo captura su propia revisión 3 una vez, aunque los bytes de su alcance no cambien. Una notificación tardía de revisión 2 no provoca otra lectura. El Tool de título en la conexión anterior conserva su vista actual.

```mermaid
sequenceDiagram
    participant Queue as Mixed control queue
    participant A as Reopened OSTFP Tool
    participant B as Unrelated OSTFP Tool
    Queue-->>A: Revision 3, then delayed revision 2
    Queue-->>B: Revision 3, then duplicate revision 3
    Note over Queue,B: Drop foreign and retired stamps
    A->>Queue: Capture own revision 3 once
    B->>Queue: Capture own revision 3 once
```

La prueba también mantiene la fuente de secciones en revisión 2 cuando su Tool solicita la 3. La lectura prematura no devuelve una vista y el otro proyecto sigue actualizándose. Un aviso tardío de revisión 2 mantiene en 3 el mínimo pendiente. Al alcanzar la fuente la revisión 3, la siguiente lectura se completa sin otro aviso de revisión 3.

La lectura siguiente espera la revisión 4 de la misma fuente. Mientras está pendiente, el host desconecta el Tool y abre una suscripción de título en revisión 1. El host nativo descarta el aviso antiguo y la fuente revocada rechaza nuevas capturas incluso al alcanzar la revisión 4. El cliente JavaScript de referencia rechaza la instantánea tardía de la suscripción retirada mientras espera una edición en la nueva.

La sonda también lee la primera edición del gestor JavaScript en la conexión sustitutiva. La vista de revisión 2 se captura una vez, pese a otro aviso tardío de revisión 4 de la sesión anterior. Los otros dos Tools no vuelven a capturar.

```mermaid
sequenceDiagram
    participant Tool
    participant Host as Reference host
    Tool->>Host: Request section view at revision 4
    Host-->>Tool: Current source is behind
    Host-->>Tool: Detach and open a new title subscription
    Note over Host,Tool: Drop retired notices and replies
    Tool->>Host: Read new title at revision 1
    Host-->>Tool: First edit on the new subscription at revision 2
    Tool->>Host: Read revision 2 once
```

[Código auxiliar del host de referencia C++](../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp)

<a id="apply-an-edit-proposal-after-reconnecting"></a>
### Aplicar una propuesta de edición después de reconectar

El módulo VST3 real de Windows devuelve la misma propuesta de escala en las conexiones retirada, de solo lectura y de escritura. Todas las solicitudes usan la revisión 1 y el mismo contexto armónico. El host vincula cada respuesta a la suscripción usada al solicitarla. Rechaza las propuestas retirada y de solo lectura sin escribir ni publicar una revisión. Añadir permiso de edición crea una concesión nueva; la propuesta pendiente de solo lectura sigue sin poder aplicarse. El host solo aplica la obtenida con la suscripción de escritura.

Antes de aprobar la propuesta de escritura, el host cambia el título y guarda la revisión 2. Aunque la vista armónica y el ID de suscripción sigan coincidiendo, la propuesta de la revisión 1 queda obsoleta. Rechazarla conserva el punto de control y el estado de las notificaciones. Una solicitud VST3 nueva usa el Score actual y devuelve los mismos bytes de propuesta, que el host puede aplicar con la revisión 2 como base.

La referencia vuelve a enviar el ID de propuesta ya aceptado con la revisión actual. Se rechaza tanto antes como después de Undo. Cada Undo publica una revisión nueva del proyecto. El primer Undo guardado restaura el punto de control que solo cambia el título y el segundo restaura exactamente el OSTFP original. Con un ejecutable de Python, los dos hosts procesan los mismos mensajes nativos en archivos SQLite independientes y comparan cada miembro ZIP guardado.

El ZIP original restaurado en la revisión 5 tiene los mismos bytes que en la revisión 1. La propuesta pendiente de revisión 1 sigue caducada porque la aprobación usa la revisión actual del proyecto. Redo publica las revisiones 6 y 7 y restaura en orden las vistas de título y armonía. Cada guardado de Redo coincide con los bytes de su punto de control anterior.

```mermaid
sequenceDiagram
    participant Tool as Windows VST3 Tool
    participant Host as Reference host
    participant Store as SQLite
    Host->>Tool: Request scale proposal under old subscription at revision 1
    Tool-->>Host: Return proposal bound to old subscription
    Host->>Tool: Reconnect with a read-only subscription
    Tool-->>Host: Return identical proposal bytes
    Note over Host: Reject proposals under the retired and read-only subscriptions
    Host->>Tool: Replace the grant and request a proposal under the writable subscription
    Tool-->>Host: Return proposal bound to the writable subscription
    Host->>Store: Change the title and save revision 2
    Note over Host: Reject the pending proposal from revision 1
    Host->>Tool: Request a new proposal from the revision 2 score
    Tool-->>Host: Return identical payload bytes for the fresh request
    Host->>Store: Apply and save the new scale with the edited title
    Note over Host: Reject repeated proposal application
    Host->>Store: Undo and save the exact title-only ZIP
    Host->>Store: Undo again and save the exact original ZIP
    Note over Host: Reject the never-applied revision 1 proposal at revision 5
    Host->>Store: Redo and save the exact title-only ZIP at revision 6
    Host->>Store: Redo and save the exact title and scale ZIP at revision 7
```

<a id="handle-a-competing-save-after-redo"></a>
### Resolver un guardado en conflicto después de Redo

Tras deshacer y guardar en la revisión 8, Redo recupera la escala en la revisión de trabajo 9. Otro proceso guarda condicionalmente un título distinto en la misma clave SQLite. El guardado y el reintento del primer host devuelven un conflicto de almacenamiento. El host conserva el paquete de trabajo y las dos vistas suscritas en la revisión 9. Su última revisión guardada sigue siendo la 8 y los intentos fallidos no emiten avisos. El paquete más reciente del almacén queda intacto y sus miembros ZIP coinciden en las pruebas de JavaScript y Python.

El host rechaza recargar un proyecto con cambios sin guardar y rechaza una autorización de descarte para la revisión 8. Tras la autorización explícita para descartar la revisión 9, adopta el paquete guardado como revisión 10 del proyecto, conserva las suscripciones y borra el historial anterior de Undo y Redo. Guarda una propuesta VST3 nueva contra el token de almacenamiento adoptado y comprueba que se conservan el título externo y el WAV. Undo y el guardado restauran el ZIP externo byte a byte.

```mermaid
sequenceDiagram
    participant H as Original host
    participant S as SQLite
    participant W as Independent writer
    participant T as Both subscribed Tools
    H->>T: Redo publishes working revision 9
    W->>S: Conditionally save a different title
    H->>S: Save or retry with the old storage token
    S-->>H: Storage conflict
    Note over H,T: Keep working revision 9 and both current views
    H->>S: Read after explicit approval to discard revision 9
    S-->>H: Return the winning OSTFP and its storage token
    H->>T: Publish revision 10 on the existing subscriptions
    H->>T: Publish the fresh edit at revision 11
    H->>S: Save a fresh edit with the adopted storage token
```

En la prueba de referencia en Windows, instancias VST3 separadas siguen las vistas registradas de forma independiente por los hosts JavaScript y Python. Las 44 etapas coinciden en revisión, aviso y valores JSON analizados. Cada instancia captura una vista al conectarse y otra por cada Redo, recarga confirmada, edición y Undo confirmados. Las operaciones fallidas y los guardados no producen capturas adicionales.

La prueba también retiene el aviso de recarga de la revisión 10 hasta que se confirma la edición de escala en la 11. Cada Tool recibe primero la revisión 11 y captura una sola vez su propia vista. Un aviso anterior o una repetición del más reciente dejan la vista intacta.

En otra prueba, la fuente armónica sigue en la revisión 10 mientras la del título ya ofrece la 11. El Tool del título se actualiza de inmediato. El Tool de armonía espera la revisión 11 incluso después de otro aviso de la 10. Cuando la fuente alcanza la revisión 11, el Tool completa la lectura pendiente sin recibir otro aviso.

La prueba también retira la conexión armónica durante una lectura pendiente. La fuente retirada rechaza la lectura incluso cuando alcanza la revisión requerida. Ambos hosts SDK crean una suscripción de secciones en la misma revisión 11 y registran su vista para la conexión nueva. El host rechaza lecturas de la suscripción anterior y los clientes ignoran sus avisos y respuestas pendientes. El enrutador nativo descarta avisos de las revisiones 10 y 11 de la conexión retirada. Undo actualiza las vistas de secciones y del título existente a la revisión 12.

Antes de la edición de escala de recuperación, las referencias comprueban la autorización en la revisión 10. Hay una propuesta VST3 de escala pendiente cuando se sustituye el permiso de armonía editable por una suscripción de secciones de solo lectura. Ambos hosts rechazan la suscripción anterior y cualquier edición enviada por la nueva. El controlador de edición no se ejecuta, los artefactos quedan intactos y no se publica un aviso. Para aplicar la escala, el host solicita otra propuesta mediante una suscripción con permiso de edición.

Después de que Undo restaura el paquete externo en la revisión 12, el host intenta sustituir el permiso de armonía editable por un ámbito desconocido. Ambos SDK rechazan la solicitud y conservan la suscripción y su controlador. La propuesta pendiente se aplica una sola vez con el permiso original, el guardado conserva el título externo y el WAV, y Undo restaura byte a byte el paquete guardado previamente.

La prueba en Windows conserva las conexiones existentes tras rechazarse el cambio. La edición en la revisión 13 y Undo en la revisión 14 generan una captura cada uno para cada vista autorizada. El cambio rechazado y ambos guardados dejan intacto el número de capturas.

En una variante, el aviso de Undo de la revisión 14 llega antes que el aviso pendiente de edición de la 13. Cada Tool conectado captura la revisión 14 una sola vez, aunque su vista coincida byte a byte con la revisión 12. Las repeticiones del aviso de Undo y los avisos de edición retrasados no causan más capturas.

La prueba en Windows entrega primero una vista retrasada de la revisión 13 y después una respuesta marcada como revisión 13 con los datos restaurados. Los Tools rechazan ambas y conservan la revisión 14 como mínimo. Aceptan la vista etiquetada correctamente como revisión 14 cuando llega.

En las pruebas de cliente JavaScript y Python, los clientes de título, armonía y secciones también rechazan una respuesta de revisión 14 de otra suscripción. La vista actual no está disponible mientras la lectura sigue pendiente. Solo la respuesta de revisión 14 para la suscripción vigente completa la lectura.

<a id="retry-when-an-authorized-view-cannot-be-generated"></a>
#### Reintentar cuando falta una vista autorizada

El host conserva una segunda propuesta de escala de la revisión 12 sin aplicar durante la edición y Undo. En la revisión 14, el OSTFP guardado coincide byte a byte con la revisión 12 y la suscripción original sigue activa. Ambos hosts rechazan la propuesta pendiente antes de aplicarla por su revisión anterior. Una nueva solicitud VST3 en la revisión 14 devuelve los mismos bytes de propuesta. El host puede guardar la edición recién solicitada en la revisión 15 y recuperar exactamente el ZIP externo con Undo.

Al aplicar por primera vez la propuesta nueva, el generador de vistas de referencia omite la vista de secciones. El host conserva la revisión 14, todas las vistas vigentes y los bytes de trabajo y guardados. La propuesta sigue sin confirmar. Cuando se pueden generar todas las vistas, reintentar el mismo ID de propuesta contra la revisión 14 confirma una sola edición. Un reenvío posterior se rechaza.

```mermaid
sequenceDiagram
    participant H as Host
    participant V as Authorized view generator
    participant T as Both attached Tools
    H->>V: Prepare the edit against revision 14
    V-->>H: Sections view is missing
    Note over H,T: Keep revision 14, existing views and saved OSTFP
    H->>V: Retry the same proposal ID against revision 14
    V-->>H: All authorized views are ready
    H->>T: Publish revision 15 once
    H->>V: Prepare Undo of revision 15
    V-->>H: All Undo views are ready
    H->>T: Publish the restored views at revision 16
```

Las dos instancias VST3 de Windows conservan sus vistas de revisión 14 mientras falla la generación. Cada una lee una vez tras el reintento exitoso en la revisión 15 y una vez tras Undo en la revisión 16.

Las referencias inspeccionan la edición candidata justo antes de que termine el controlador. Un controlador asíncrono en JavaScript y una comprobación de reentrada síncrona en Python confirman que las lecturas siguen devolviendo la revisión confirmada 14. Durante la primera edición quedan bloqueados otra edición, el guardado, el cambio de permiso y Undo. Cuando termina el controlador y están disponibles todas las vistas, el host publica la revisión 15 y puede guardarla.

Undo y Redo deben publicar todas las vistas autorizadas antes de mover una entrada del historial. Las referencias omiten la vista de secciones en el primer intento de cada operación. Ambos hosts conservan la revisión de trabajo y el OSTFP guardado sin emitir avisos. Los reintentos exitosos restauran y guardan los ZIP correspondientes en las revisiones 16 y 17. Otro Undo confirma que la entrada inversa sigue disponible.

En la prueba, cada Tool VST3 activo conserva su última vista tras un Undo o un Redo fallidos. Lee una vez por cada restauración exitosa en las revisiones 16, 17 y 18. Guardar los paquetes restaurados no produce lecturas adicionales.

Los hosts comprueban también una nueva edición después de Undo. En la revisión 18 falla una propuesta VST3 de velocidad porque no se pueden generar todas las vistas. La escala anterior todavía puede rehacerse en la revisión 19, y Undo vuelve al mismo punto de control en la 20. Otra propuesta reduce la velocidad de la nota seleccionada de 100 a 90 en la revisión 21. Ya no se puede rehacer la escala anterior. Undo de la velocidad restaura exactamente el punto de control en la revisión 22.

Las nueve etapas de esta rama se reproducen con un Tool de título y otro para la nota seleccionada. La vista de la nota mantiene la velocidad 100 hasta la revisión 21. Después muestra 90 durante el Redo de escala rechazado y el guardado, y vuelve a 100 en la revisión 22. El Tool lee una vez por revisión confirmada, incluidos Redo y Undo de la escala aunque la velocidad se mantenga.

Un host de referencia independiente abre directamente desde SQLite la edición de velocidad guardada antes de que el primer host la deshaga. El host que reabre inicia sus propias suscripciones de título y nota en la revisión 1. Comprueba la nota guardada y el WAV resuelto, rechaza los ID de suscripción del proyecto anterior y conserva la revisión de SQLite.

La prueba cruzada usa un lector Python independiente para el guardado de JavaScript y un lector JavaScript independiente para el de Python. Ambos comprueban las identidades del archivo guardado y del WAV resuelto y reciben los mismos valores autorizados de título y nota.

La prueba en Windows conecta los Tools de título y nota a las vistas registradas independientemente en la revisión 1. Entrega el aviso pendiente de revisión 21 de la conexión anterior antes y después de la primera captura, y el enrutador descarta ambos. Cada Tool captura su vista nueva una vez y las fuentes antiguas no reciben nuevas lecturas.

Los hosts reabiertos también cambian el título de trabajo y anuncian la revisión 2. Los Tools nativos se actualizan una vez a través de sus nuevas conexiones. Cambia el título, la velocidad se mantiene en 90 y el WAV vinculado sigue siendo idéntico. Los hosts dejan intacto el punto de control guardado en SQLite.

<a id="verify-which-save-committed-after-reopening"></a>
#### Comprobar qué guardado se confirmó tras reabrir

La prueba de guardado condicional restaura la edición de velocidad guardada. El host reabierto guarda su cambio local de título contra la revisión SQLite que leyó. El Undo del host original crea la revisión local 24. Su guardado se rechaza porque avanzó la revisión de almacenamiento. El host conserva ese Undo en memoria sin emitir otro aviso. Un lector separado confirma el nuevo título, la velocidad original de 90 y el WAV idéntico en el OSTFP guardado.

El host original puede descartar explícitamente su Undo revisado en la revisión 24. Carga el OSTFP ganador y adopta la revisión de almacenamiento de esa lectura. La revisión 25 llega a las suscripciones existentes de título y nota, y se borran las entradas anteriores de Undo y Redo. Una nueva edición de título en la revisión 26 se guarda contra la revisión adoptada. Ambos SDK conservan la nota seleccionada y el WAV.

La prueba nativa comprueba las conexiones originales sin reconectar. El guardado competidor, el guardado obsoleto y los intentos de recarga rechazados no generan lecturas. La recarga confirmada en la revisión 25 y la siguiente edición de título en la 26 actualizan cada vista una vez. La vista de nota refleja el Undo local hasta que la recarga confirmada restituye la velocidad 90.

El guardado condicional del host reabierto registra un recibo en la misma transacción SQLite. Aunque el host original guarde otro título después, un proceso independiente puede consultar el recibo anterior con su ID de operación, la revisión esperada y la identidad exacta de aquel OSTFP. El proceso informa por separado de la revisión confirmada anteriormente y del paquete guardado actual. Usar los bytes actuales en la consulta anterior falla por identidad y deja intacto el almacén.

El host prepara primero la identidad exacta del OSTFP propuesto sin guardarlo. El escritor verifica esa identidad, guarda el paquete y su recibo y termina sin enviar respuesta. El host original consulta el recibo con la identidad conservada, el ID de operación y la revisión esperada. Confirma el guardado sin reenviar el paquete y adopta el punto de control guardado.

En la variante anterior a la escritura, el escritor termina en el mismo punto sin respuesta, antes de que SQLite reciba una escritura condicional. La consulta del host original no encuentra recibo, y la revisión y los bytes siguen correspondiendo al punto de control anterior. El ejemplo reintenta explícitamente con el mismo ID de operación, la identidad propuesta y la revisión esperada.

Otro caso de referencia parte del mismo OSTFP. El primer escritor termina antes de escribir y otro proceso guarda exactamente los bytes propuestos con su propio ID de operación. Solo la segunda operación tiene recibo. Reintentar la primera con su revisión anterior devuelve un conflicto y conserva la revisión y el ZIP ganadores.

```mermaid
sequenceDiagram
    participant Host as Host awaiting Save A
    participant Store as SQLite
    participant Writer as Independent writer B
    Note over Host: Save A stops before writing
    Writer->>Store: Save byte-identical OSTFP using operation B
    Store-->>Writer: Commit the OSTFP and receipt B
    Host->>Store: Look up operation A
    Store-->>Host: No receipt for A
    Host->>Store: Retry A against the old storage revision
    Store-->>Host: Conflict
    Note over Store: Preserve the revision, OSTFP and receipt from B
```

La referencia SQLite mantiene abierta una transacción de lectura mientras otro escritor intenta confirmar el OSTFP modificado y su recibo. El lector sigue viendo los bytes guardados anteriores y ningún recibo de la operación pendiente. Si cierra la transacción antes del tiempo límite del escritor, una lectura nueva ve el OSTFP y el recibo de la nueva revisión de almacenamiento. Si el escritor agota el tiempo y revierte, una nueva lectura ve el OSTFP original y ningún recibo. La prueba usa el diario de reversión SQLite en Windows y ejecuta escritores con ambos SDK.

La referencia también inicia dos procesos preparados con el mismo ID de operación, revisión esperada y OSTFP exacto. El primero que confirma avanza la revisión una sola vez. El otro recibe del recibo esa revisión ya confirmada. Tras la confirmación, enviar otro OSTFP válido bajo el mismo ID devuelve `SDK.IDEMPOTENCY_CONFLICT` y conserva el paquete guardado y su recibo.

```mermaid
sequenceDiagram
    participant A as Prepared writer A
    participant Store as SQLite
    participant B as Prepared writer B
    Note over A,B: Both submit operation X with the same OSTFP and expected revision N
    A->>Store: Commit operation X
    Store-->>A: Saved at N+1 and receipt recorded
    B->>Store: Submit the same operation X
    Store-->>B: Return saved revision N+1 from receipt X
    B->>Store: Submit a different OSTFP under X
    Store-->>B: SDK.IDEMPOTENCY_CONFLICT
    Note over Store: Preserve revision N+1, the saved OSTFP and receipt X
```

Otra prueba pone en marcha dos escritores preparados con OSTFP válidos distintos y un ID de operación compartido que todavía no se ha usado. La primera transacción exitosa vincula el ID a sus bytes. El otro escritor recibe `SDK.IDEMPOTENCY_CONFLICT`. El ZIP guardado coincide byte a byte con la solicitud ganadora, y consultar el recibo con los bytes de la otra solicitud devuelve el mismo conflicto.

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite
    participant Writer as Independent writer
    Reader->>Store: Hold a read transaction at revision N
    Writer->>Store: Write edited OSTFP and receipt, then wait to commit
    Reader->>Store: Read again in the same transaction
    Store-->>Reader: Existing read sees revision N and no new receipt
    alt Reader finishes before the write timeout
        Reader->>Store: End the read transaction
        Store-->>Writer: Commit both at revision N+1
        Reader->>Store: Read the latest checkpoint and receipt
        Store-->>Reader: Fresh read sees the edited OSTFP and its receipt
    else Writer times out while the reader still holds its transaction
        Store-->>Writer: Commit fails and the writer rolls back
        Reader->>Store: End the read transaction and read again
        Store-->>Reader: Fresh read sees revision N and no new receipt
    end
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Store as SQLite
    participant Writer as Separate writer process
    participant Tools as Title and harmony Tools
    Host->>Store: Save the title-only checkpoint at project revision 8
    Note over Host: Redo the scale at working revision 9
    Writer->>Store: Save a different title against the same checkpoint
    Host->>Store: Try Save with the previous storage revision
    Store-->>Host: Conflict
    Note over Tools: Keep the two revision 9 views without capturing again
    Note over Host: Keep local title and scale views at revision 9
    Note over Store: Keep the external title and its WAV
    Host->>Store: With confirmation for revision 9, read the winning ZIP and adopt its storage token
    Note over Host: Publish revision 10 and request a fresh scale proposal
    Host-->>Tools: Notify revision 10
    Tools->>Host: Capture each current scoped view once
    Host->>Store: Apply the new proposal and save with the adopted token
    Host->>Store: Undo and save the exact external ZIP again
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tools as Title and harmony Tools
    Note over Host: Queue the reload notice for revision 10
    Host-->>Tools: Deliver scale edit notice for revision 11
    Host-->>Tools: Deliver delayed revision 10 and duplicate revision 11
    Tools->>Host: Request revision 11 for each scope
    alt Both sources are ready
        Host-->>Tools: Return both revision 11 views
    else Harmony is still at revision 10
        Host-->>Tools: Return title at revision 11 and keep harmony pending
        Host-->>Tools: Deliver another older notice
        Note over Host: Harmony source catches up
        Tools->>Host: Retry pending harmony read at revision 11
        Host-->>Tools: Return harmony at revision 11
    end
    Host-->>Tools: Deliver revision 10 again
    Note over Tools: Keep revision 11 without further reads
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Harmony as Tool waiting for harmony
    participant Title as Existing title Tool
    Host-->>Harmony: Notify revision 11 while harmony is at 10
    Host-->>Title: Return title at revision 11
    Host->>Harmony: Revoke the harmony read grant and disconnect
    Note over Host,Harmony: Refuse old reads and drop queued harmony notices
    Host->>Harmony: Attach a new sections grant at revision 11
    Harmony->>Host: Read the sections from the new grant
    Host-->>Harmony: Notify Undo at revision 12 under the new grant
    Host-->>Title: Notify Undo at revision 12 under the existing grant
```

```mermaid
sequenceDiagram
    participant Host as OSTF host
    participant Tool as VST3 Tool
    Host->>Tool: Request scale proposal under editable harmony grant
    Tool-->>Host: Pending scale proposal for revision 10
    Note over Host: Replace harmony grant with read-only sections at revision 10
    Tool->>Host: Submit captured proposal
    Host-->>Tool: Reject expired grant before edit handler
    Tool->>Host: Submit edit through the sections grant
    Host-->>Tool: Reject operation without edit permission
    Host->>Tool: Request a fresh proposal under an authorized grant
```

```mermaid
sequenceDiagram
    participant Tool as VST3 Tool
    participant Host as OSTF host
    participant Store as SQLite
    Tool-->>Host: Pending proposal under harmony at revision 12
    Note over Host: Reject unknown scope and keep harmony grant
    Note over Tool: Keep the existing view at revision 12
    Tool->>Host: Submit the proposal under the existing grant
    Host->>Store: Apply and save revision 13
    opt Edit notice arrives before Undo
        Host-->>Tool: Notify edit and refresh once
    end
    Host->>Store: Undo and save the exact external ZIP at revision 14
    Host-->>Tool: Notify Undo at revision 14
    opt Edit notice was delayed
        Host-->>Tool: Deliver queued revision 13 notice
        Host-->>Tool: Return late revision 13 replies
        Tool->>Host: Reject the replies and retry at revision 14
    end
    Host-->>Tool: Return the authorized revision 14 view
    Tool->>Host: Submit an unapplied proposal from revision 12
    Host-->>Tool: Reject the stale proposal
    Host->>Tool: Request a fresh proposal at revision 14
    Tool-->>Host: Return the same scale payload
    Note over Host: Incomplete sections view prevents applying the first attempt
    Note over Tool: Keep the revision 14 view
    Tool->>Host: Retry the same proposal at revision 14
    Note over Host: Candidate ready while published views stay at revision 14
    Tool->>Host: Read during the in-flight edit
    Host-->>Tool: Return the committed revision 14 view
    Note over Host: Refuse a second edit, Save, grant replacement and Undo
    Host->>Store: Save the fresh edit at revision 15
    Host-->>Tool: Publish edit revision 15 once
    Host->>Store: Undo and save revision 16
    Host-->>Tool: Publish Undo revision 16 once
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Views as Scope projector
    participant Store as SQLite
    participant Tools as VST3 Tools
    Host->>Views: Attempt Undo at revision 15
    Views-->>Host: Sections view is missing
    Note over Host: Keep revision 15 and the Undo entry
    Host->>Views: Retry Undo with every view available
    Host-->>Tools: Notify revision 16 and refresh each view once
    Host->>Store: Save the original ZIP at revision 16
    Host->>Views: Attempt Redo with a missing sections view
    Note over Host: Keep revision 16 and the Redo entry
    Host->>Views: Retry Redo with every view available
    Host-->>Tools: Notify revision 17 and refresh each view once
    Host->>Store: Save the edited ZIP at revision 17
    Host-->>Tools: Notify the next Undo at revision 18
```

```mermaid
sequenceDiagram
    participant Host as Reference host
    participant Tool as VST3 Tool
    participant History as Edit history
    Tool->>Host: Propose velocity edit after scale Undo
    Host-->>Tool: Reject edit because a view is missing
    Host->>History: Redo the scale, then Undo to the same checkpoint
    Tool->>Host: Propose the velocity edit again
    Host->>History: Commit new edit and clear previous Redo
    Host-->>Tool: Publish velocity 90
    Host->>History: Undo the velocity edit
    Host-->>Tool: Publish restored velocity 100
```

```mermaid
sequenceDiagram
    participant Editor as Saving host
    participant Store as SQLite
    participant Reader as Independent host
    Editor->>Store: Save OSTFP with note velocity 90
    Reader->>Store: Read the saved checkpoint
    Store-->>Reader: Return OSTFP and storage revision
    Note over Reader: Verify note and WAV, issue title and note grants at revision 1
    Editor-->>Reader: Deliver a notice from the original subscription
    Note over Reader: Reject the old subscription
    Note over Reader: The VST3 replay drops the old attachment notice and captures each new view once
    Note over Reader: Edit the title locally and publish revision 2 on the new grants
    Note over Store: The saved OSTFP remains unchanged
```

```mermaid
sequenceDiagram
    participant Original as Original host
    participant Store as SQLite
    participant Reopened as Reopened host
    participant Reader as Independent reader
    Note over Original,Reopened: Prepare and retain the exact proposed identity
    opt Writer exits before SQLite receives the write
        Original->>Store: Look up the retained operation
        Store-->>Original: No receipt, previous checkpoint intact
        Original->>Reopened: Explicitly retry the same operation
    end
    Reopened->>Store: Save title against the observed velocity checkpoint
    Note over Reopened: Exit without returning the Save response
    Original->>Store: Confirm the commit by read-only receipt lookup
    Note over Original: Undo locally at project revision 24
    Original->>Store: Attempt Save against the older storage revision
    Store-->>Original: Reject the stale Save
    Reader->>Store: Open the new saved checkpoint
    Store-->>Reader: Return new title, velocity 90 and the same WAV
    Original->>Store: With explicit discard approval, read the winning package and token
    Note over Original: Publish project revision 25 to the existing subscriptions
    Original->>Store: Save a later title at project revision 26
    Reader->>Store: Look up the reopened host's earlier Save receipt
    Store-->>Reader: Return the earlier storage revision
    Note over Reader: Read the latest OSTFP separately
```

<a id="read-wal-saves-and-follow-undo-and-redo"></a>
#### Leer los guardados WAL y seguir Undo y Redo

En la prueba de referencia con WAL, un escritor independiente confirma el guardado mientras sigue abierta una transacción de lectura SQLite. Esa transacción conserva el OSTFP anterior y no ve el nuevo recibo. Una conexión nueva del SDK abre el OSTFP confirmado y comprueba el recibo de la misma revisión de almacenamiento. Cuando el lector anterior termina su transacción, su siguiente lectura también ve el estado confirmado.

La prueba de referencia introduce un fallo al insertar el recibo. Tras fallar la transacción, tanto el lector existente como una conexión nueva del SDK ven el OSTFP original y ningún recibo nuevo. La prueba elimina el fallo y reintenta la misma operación con la misma revisión esperada. El reintento avanza una sola revisión y registra el recibo correspondiente.

El escritor guarda después otro título sin esperar a que termine la transacción de lectura original. Una conexión nueva del SDK puede leer el OSTFP más reciente y verificar ambos recibos con su ID de operación, revisión esperada e identidad exacta de cada ZIP. La consulta falla si se usa la identidad del otro paquete. Hasta terminar, la transacción de lectura anterior sigue viendo el OSTFP original y ninguno de los dos recibos.

```mermaid
sequenceDiagram
    participant Reader as Existing read connection
    participant Store as SQLite in WAL mode
    participant Writer as Independent writer
    participant Fresh as Fresh SDK connection
    Reader->>Store: Open a read transaction at revision N
    opt Inject a receipt-write failure
        Writer->>Store: Write the edited OSTFP and attempt to insert the receipt
        Store-->>Writer: Receipt insertion fails
        Writer->>Store: Roll back the transaction
        Fresh->>Store: Read the checkpoint and look up the receipt
        Store-->>Fresh: Previous OSTFP at N, no new receipt
        Note over Store,Writer: Remove the fault and retry the same operation
    end
    Writer->>Store: Save the edited OSTFP and receipt together
    Store-->>Writer: Saved at revision N+1
    Fresh->>Store: Read the checkpoint and look up the receipt
    Store-->>Fresh: Edited OSTFP and receipt at N+1
    Writer->>Store: Save a second title under a new operation ID
    Store-->>Writer: Saved at revision N+2
    Fresh->>Store: Read the latest OSTFP and verify each receipt by identity
    Store-->>Fresh: Latest OSTFP at N+2 and matching receipts at N+1 and N+2
    Reader->>Store: Read again in the original transaction
    Store-->>Reader: Previous OSTFP at N, neither new receipt
    Reader->>Store: End the transaction and read again
    Store-->>Reader: Latest OSTFP at N+2 and both receipts
```

En otra prueba WAL, el host reabierto guarda un cambio de título y después aplica Undo para restaurar exactamente el OSTFP anterior y sus vistas autorizadas. Guarda Undo con la revisión de almacenamiento más reciente y un ID de operación nuevo. El primer guardado y el Undo guardado tienen la misma identidad de paquete, pero sus recibos identifican operaciones y revisiones distintas. Una escritura condicionada a la revisión anterior produce un conflicto y conserva el punto de control restaurado.

Redo restaura exactamente el segundo OSTFP y publica las vistas de título y nota en la siguiente revisión del proyecto. El host guarda Redo con un cuarto ID de operación. El segundo guardado y el guardado de Redo comparten la identidad de paquete y tienen revisiones de almacenamiento propias. La referencia verifica los cuatro recibos y rechaza una nueva escritura contra la segunda revisión.

```mermaid
sequenceDiagram
    participant Host as Reopened host
    participant Store as SQLite in WAL mode
    Note over Store: OSTFP A saved at revision N with receipt A
    Host->>Store: Save revised title as OSTFP B
    Store-->>Host: Revision N+1 and receipt B
    Note over Host: Undo restores the exact OSTFP A and its scoped views
    Host->>Store: Save Undo against revision N+1 with a new operation ID
    Store-->>Host: Revision N+2 and Undo receipt for the same OSTFP A
    Host->>Store: Try a new write against revision N
    Store-->>Host: Conflict, keep revision N+2 and OSTFP A
    Note over Host: Redo restores the exact OSTFP B and its scoped views
    Host->>Store: Save Redo against revision N+2
    Store-->>Host: Revision N+3 and Redo receipt for the same OSTFP B
    Host->>Store: Try a new write against revision N+1
    Store-->>Host: Conflict, keep revision N+3 and OSTFP B
```

La prueba de referencia de Windows reproduce las siete etapas WAL registradas por cada SDK con dos instancias VST3. El Tool del título muestra el título editado, el original después de Undo y el editado de nuevo después de Redo. El Tool de la nota seleccionada lee su vista autorizada en cada revisión, incluso si la nota sigue igual. Cada Tool lee una vez al conectar, editar, deshacer y rehacer. Guardar cualquiera de los tres estados no aumenta el número de lecturas.

Otra variante retiene el aviso de Undo mientras las fuentes avanzan a la revisión 3. Ambos Tools siguen mostrando la revisión 2. Redo llega primero y cada Tool captura la revisión 4 una sola vez. El Undo retrasado y un Redo duplicado dejan intactas las vistas y el número de capturas.

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Tools as Title and note Tools
    Note over Tools: Display revision 2
    Note over Host: Queue the Undo notice for revision 3
    Host-->>Tools: Deliver the Redo notice for revision 4
    Tools->>Host: Read their authorized views at revision 4 once
    Host-->>Tools: Deliver the delayed Undo and a duplicate Redo
    Note over Tools: Keep revision 4 without another read
```

Otra prueba mantiene la fuente de la nota en la revisión 3 de Undo mientras la del título ya puede servir la revisión 4 de Redo. El Tool de título lee de inmediato. El Tool de nota solicita la revisión 4, conserva su salida hasta que la fuente pueda responder y captura una sola vez cuando la fuente alcanza esa revisión. El host no envía otro aviso.

El probe devuelve también una vista marcada como revisión 3 con los mismos bytes de nota esperados para la revisión 4. La respuesta deja intacta la salida y pendiente la petición de revisión 4. Una respuesta con la revisión correcta completa la lectura. El número de capturas del Tool del título no cambia.

```mermaid
sequenceDiagram
    participant Title as Title Tool
    participant Host as VST3 reference host
    participant Notes as Note Tool
    Host-->>Title: Notify Redo at revision 4
    Host-->>Notes: Notify Redo at revision 4
    Title->>Host: Read title at revision 4
    Host-->>Title: Title at revision 4
    Notes->>Host: Request notes at revision 4
    Host-->>Notes: Note source is still at revision 3
    Note over Host: Note source advances to revision 4
    Notes->>Host: Retry and verify the returned revision
    Host-->>Notes: Revision 3 reply with identical note bytes
    Note over Notes: Keep the request for revision 4 pending
    Notes->>Host: Retry the pending read
    Host-->>Notes: Notes at revision 4
```

<a id="narrow-a-subscription-and-keep-editing-after-reopening"></a>
#### Restringir una suscripción y seguir editando tras reabrir

En la prueba de sustitución, el host reemplaza la conexión de nota completa que estaba pendiente por una vista de solo altura en la revisión 4. La vista nueva contiene únicamente la altura de la nota seleccionada. El enrutador descarta el aviso pendiente de la conexión retirada y el Tool lee una vez desde la fuente nueva. La fuente anterior no recibe nuevas solicitudes cuando se pone al día. El Tool de título conserva la revisión 4 y el mismo número de lecturas.

El permiso de título existente sigue permitiendo editar. Una edición posterior del título publica la revisión 5. Los dos Tools activos leen una vez sus vistas autorizadas y la vista restringida sigue mostrando solo la altura. El guardado registra el nuevo OSTFP y su recibo sin otra lectura. La conexión retirada sigue aislada.

Antes de esa edición, la referencia envía la propuesta idéntica con la suscripción de nota retirada y con la suscripción activa de solo lectura de altura. El host rechaza ambas antes de ejecutar el controlador. Conserva la revisión, las vistas, el OSTFP guardado exacto y el recibo anterior. Los Tools nativos no realizan otra lectura por ninguno de los rechazos. El mismo ID de propuesta puede aplicarse después una vez con la suscripción de título autorizada.

Tras el guardado autorizado, ambos hosts SDK reenvían la propuesta aplicada con la revisión actual y el mismo permiso de título. El host devuelve `SDK.IDEMPOTENCY_CONFLICT` antes de ejecutar el controlador. El recibo más reciente y el OSTFP quedan intactos y ninguno de los Tools vuelve a leer.

El mismo permiso de título aplica después un título distinto con un ID de propuesta nuevo y guarda la revisión 6. Ambos Tools activos leen una vez sus vistas autorizadas. La vista de solo altura mantiene su ámbito y el guardado nuevo genera su propio recibo. El recibo anterior sigue disponible.

Un proceso independiente con el otro SDK reabre el OSTFP exacto y verifica el WAV vinculado y los dos recibos recientes. Los permisos nuevos de título y solo altura empiezan en la revisión 1 del proyecto. Los ID de lectura anteriores y los avisos de la revisión 6 pertenecen a conexiones antiguas. Cada Tool nativo lee una vez desde la fuente nueva, aunque el host entregue los avisos retirados antes y después de esa lectura.

El host reabierto también recibe una propuesta de título con la revisión actual, pero con el permiso de la sesión anterior. La rechaza antes de ejecutar el controlador. La misma propuesta mediante el permiso nuevo se aplica en la revisión 2 y se guarda contra la revisión de almacenamiento leída al reabrir. Los Tools de título y solo altura se actualizan una vez con la edición válida. El rechazo y el guardado no añaden lecturas.

Otro escritor guarda después un OSTFP distinto mientras el host reabierto conserva una edición de título local. El guardado condicional produce un conflicto y una recarga normal se niega a descartar la edición. Con descarte y recarga explícitos, el host adopta el OSTFP ganador y su revisión, conserva el permiso de solo altura y borra el historial de Undo anterior. Cada Tool nativo lee una vez con la edición local y una vez con la recarga. El guardado rechazado no añade lecturas.

El permiso de título existente publica entonces una edición nueva en la revisión 5. El host guarda contra la revisión de almacenamiento adoptada al recargar. El OSTFP confirmado conserva el WAV exacto y la vista de solo altura no cambia. El guardado competidor y el guardado reanudado tienen recibos distintos. El guardado rechazado carece de recibo y el reanudado no provoca otra lectura.

La prueba provoca un fallo al insertar el recibo en el primer guardado tras reanudar. Se revierte toda la transacción y se conservan el OSTFP adoptado y su recibo. La edición actual permanece en la revisión 5 y no existe recibo del intento fallido. Al eliminar el fallo y reintentar la misma operación contra la revisión adoptada, se guarda una vez. Ninguno de los intentos anuncia otra revisión del proyecto.

En otro punto de control, un escritor distinto confirma un guardado entre la reversión y el reintento. La operación original sigue sin recibo. El reintento usa su revisión de almacenamiento original y produce un conflicto. La edición en vivo permanece en la revisión 5, el OSTFP y el recibo del otro escritor quedan intactos y ningún Tool vuelve a leer.

El descarte y la recarga explícitos adoptan el guardado intermedio en la revisión 6 y borran el historial de Undo anterior. Una edición nueva del título se publica en la revisión 7 y se guarda contra la revisión de almacenamiento adoptada. Las vistas de título y solo altura se actualizan una vez con la recarga y otra con la edición. Los recibos intermedio y nuevo son independientes y el reintento rechazado sigue sin recibo.

Undo de la edición de la revisión 7 restaura byte a byte el OSTFP intermedio en la revisión 8. Guardar Undo genera un recibo separado. El recibo original sigue siendo válido para esos mismos bytes en su revisión anterior de almacenamiento. Una escritura condicionada a esa revisión anterior produce un conflicto.

Redo restaura exactamente el OSTFP de la edición de la revisión 7, incluido el WAV original, en la revisión 9. Guardar Redo crea un recibo independiente y conserva los anteriores. Una escritura contra la revisión de almacenamiento de la edición anterior produce un conflicto aunque coincidan los bytes del OSTFP. Ambos Tools leen una vez con Redo y no vuelven a leer al guardar.

```mermaid
sequenceDiagram
    participant Host as VST3 reference host
    participant Notes as Note Tool
    participant Title as Title Tool
    Note over Notes: Full-note read for revision 4 is pending
    Note over Title: Already displaying revision 4
    Host->>Notes: Replace the source with a pitch-only grant
    Host-->>Host: Discard queued notice from retired source
    Notes->>Host: Read the newly authorized view once
    Host-->>Notes: Only the selected pitch at revision 4
    Note over Title: Keep the existing view without another read
    Notes->>Host: Submit the title proposal under the retired grant and the pitch-only grant
    Host-->>Notes: Refuse both and keep revision 4
    Title->>Host: Submit the next authorized title edit
    Host-->>Title: Notify revision 5
    Host-->>Notes: Notify revision 5 for the pitch-only scope
    Note over Title,Notes: Each Tool reads once, and Save adds no read
    Title->>Host: Resend the applied proposal ID at revision 5
    Host-->>Title: SDK.IDEMPOTENCY_CONFLICT
    Title->>Host: Submit a different title with a fresh proposal ID
    Host-->>Title: Publish revision 6 and save under a new operation ID
    Host-->>Notes: Notify revision 6 for the pitch-only scope
    Note over Host: Reopen the saved OSTFP in an independent session
    Host->>Title: Attach a fresh title source at revision 1
    Host->>Notes: Attach a fresh pitch-only source at revision 1
    Host-->>Host: Discard revision-6 notices for the former attachments
    Title->>Host: Submit an edit at project revision 1 with the retired grant
    Host-->>Title: Refuse the retired grant
    Title->>Host: Submit the same edit through the fresh title grant
    Host-->>Title: Publish project revision 2 and save against the reopened storage revision
    Host-->>Notes: Notify revision 2 for the pitch-only scope
    Title->>Host: Edit the title again at project revision 3
    Note over Host: An independent writer saves a different title
    Title->>Host: Try saving with the previously bound storage revision
    Host-->>Title: Conflict, keep the local edit
    Title->>Host: Confirm discard and reload of revision 3
    Host-->>Title: Publish the winning title at revision 4
    Host-->>Notes: Publish the same pitch-only scope at revision 4
    Title->>Host: Submit a new title edit and save against the adopted storage revision
    Host-->>Title: Publish revision 5, then roll back the first Save on receipt failure
    Host-->>Notes: Publish revision 5 for the existing pitch-only scope
    alt Storage revision still matches
        Title->>Host: Retry the same Save after clearing the fault
        Host-->>Title: Record the resumed Save, keep project revision 5
    else Another writer commits first
        Title->>Host: Retry the same Save against the original storage revision
        Host-->>Title: Refuse the stale Save and keep the local edit
        Title->>Host: Confirm discard and reload of revision 5
        Host-->>Title: Publish the intervening title at revision 6
        Title->>Host: Apply a new title and save against the adopted storage revision
        Host-->>Title: Publish revision 7 and record the new Save
        Title->>Host: Undo and save the exact intervening OSTFP with a new operation ID
        Host-->>Title: Publish revision 8 and record the Undo Save
        Title->>Host: Redo and save the exact edited OSTFP with another operation ID
        Host-->>Title: Publish revision 9 and record the Redo Save
    end
```

<a id="keep-note-editing-separate-from-pitch-only-views"></a>
#### Mantener separadas la edición de notas y las vistas de solo altura

Otro editor de notas cambia la velocidad de la nota seleccionada en la revisión 10. El Tool de solo altura actualiza su vista autorizada, que contiene únicamente la misma altura. El editor lee la nueva velocidad. El guardado conserva el WAV vinculado exacto y crea su propio recibo contra la revisión de almacenamiento del Redo.

La referencia envía primero la misma propuesta por la suscripción de solo altura. Ambos hosts la rechazan antes de ejecutar el controlador. La revisión 9, el punto de control guardado y las vistas actuales quedan intactos. No hay aviso ni recibo nuevo, y el editor de notas autorizado aún puede usar el mismo ID de propuesta.

Un proceso nuevo con el otro SDK abre el punto de control de velocidad guardado. Las suscripciones nuevas empiezan en la revisión 1 del proyecto. El proceso ignora avisos anteriores y rechaza los ID de lectura previos. La vista de nota contiene la velocidad guardada, la vista de solo altura conserva la misma altura y el WAV y los dos recibos coinciden.

La reproducción en Windows conecta dos instancias VST3 de prueba a las vistas reabiertas de nota y de solo altura. Cada una lee una vez la revisión 1. El aviso pendiente de la revisión 10 de la conexión retirada se rechaza antes y después de la lectura. La instancia de nota recibe la velocidad guardada y la otra recibe solo la altura.

Si la fuente nueva de nota aún no ofrece la revisión 1, el Tool de solo altura puede mostrar su vista primero. El Tool de nota mantiene pendiente la revisión 1 y la lee al actualizar más tarde, cuando esté disponible. No hace falta otro aviso de cambio.

El host reabierto edita el título con el nuevo permiso y guarda contra el punto de control de velocidad. Ambos Tools VST3 leen una vez la revisión 2 con los valores de nota y altura que ya tenían. Repetir el aviso de revisión 2 no añade lecturas. El OSTFP guardado conserva el WAV y el recibo anterior del guardado de velocidad.

Undo de la edición del título restaura byte a byte el punto de control de velocidad. Ambos Tools VST3 leen una vez la revisión 3. Guardar Undo crea un recibo separado y no envía otro aviso de proyecto. El guardado de velocidad anterior y este guardado de Undo tienen los mismos bytes y revisiones de almacenamiento distintas.

Redo restaura exactamente el OSTFP con el título editado. Ambos Tools leen una vez la revisión 4 y conservan sus vistas en caché al guardar. Una escritura condicional basada en el guardado anterior del título entra en conflicto aunque los bytes coincidan. El guardado del título y el de Redo tienen recibos distintos.

Después de Redo, la referencia pide al VST3 de Windows conectado que proponga cambiar la velocidad de la nota seleccionada de 75 a 65. Ambos hosts SDK rechazan la propuesta idéntica con el permiso de solo altura antes de ejecutar el editor. El permiso de nota la acepta una sola vez y el OSTFP resultante conserva el WAV. En la revisión 5, el Tool de nota lee la velocidad 65 y el Tool de solo altura conserva la misma altura. El rechazo y el guardado no generan actualizaciones.

```mermaid
sequenceDiagram
    participant Editor as Note editor
    participant Host as Reference host
    participant Pitch as Pitch-only Tool
    participant Store as SQLite checkpoint
    Pitch->>Host: Submit the velocity proposal at revision 9
    Host-->>Pitch: Reject the edit under the read-only grant
    Editor->>Host: Change the selected note velocity at revision 9
    Host-->>Editor: Revision 10 with the changed velocity
    Host-->>Pitch: Notify revision 10
    Pitch->>Host: Read the authorized view
    Host-->>Pitch: Same pitch
    Host->>Store: Save revised OSTFP with byte-identical WAV
    Store-->>Host: Separate receipt based on the saved Redo
    Note over Host,Store: The other SDK reopens the checkpoint
    Host-->>Pitch: New VST3 attachment reads only pitch at revision 1
    Note over Editor: The new note view is still pending
    Host-->>Editor: A later refresh reads the saved velocity at revision 1
    Note over Host: The reopened host edits the title
    Host-->>Editor: Read the same note at revision 2
    Host-->>Pitch: Read the same pitch at revision 2
    Host->>Store: Save the title edit against the velocity checkpoint
    Note over Host: Undo restores the original title and the saved velocity
    Host-->>Editor: Read revision 3 once
    Host-->>Pitch: Read revision 3 once
    Host->>Store: Save the restored OSTFP under a separate receipt
    Note over Host: Redo restores the title edit
    Host-->>Editor: Read revision 4 once
    Host-->>Pitch: Read revision 4 once
    Host->>Store: Save Redo under a separate receipt
    Editor-->>Host: Propose the new note velocity
    Host-->>Pitch: Refuse the same edit through the pitch-only grant
    Host-->>Editor: Accept through the note grant and publish revision 5
```

Con `--python`, otro gestor de JavaScript guarda primero mientras Python edita. Tras el rechazo, Python descarta los cambios y recarga explícitamente, luego guarda con la revisión nueva. Un gestor nuevo de JavaScript comprueba el ZIP, el WAV intacto, tres comprobantes y la ausencia de un comprobante para el intento rechazado.

<a id="verify-a-queued-notice-across-a-subscription-change"></a>
### Verificar un aviso en cola al cambiar de suscripción

El host de referencia Windows etiqueta cada aviso en cola con el vínculo que lo originó. La prueba conserva una vista inmutable en revisión 4, revoca su fuente y conecta otro proyecto cuya vista de secciones empieza en revisión 1. El host descarta el aviso anterior de revisión 4. El Tool lee las secciones del proyecto nuevo y las actualiza al recibir su aviso de revisión 2. [Compilar y ejecutar la prueba nativa](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

```mermaid
sequenceDiagram
    participant Host as Host control queue
    participant Tool as VST3 Tool
    Note over Host: Old attachment has a revision 4 notice waiting
    Host->>Tool: Attach the new project's section source
    Note over Host: Drop the queued notice for the old attachment
    Tool->>Host: Capture the new project's section view
    Host-->>Tool: New project revision 1
    Host->>Tool: Notify new project revision 2
    Tool->>Host: Refresh the section view
```

<a id="check-an-external-daws-project-sync-trace"></a>
### Verificar el registro de Project Sync de un DAW externo

El verificador externo proporciona al adaptador un OSTFP con audio y las rutas de los Tools nativos. El adaptador ejecuta las ediciones de la prueba y exporta el registro observado por el DAW y los paquetes guardado y reabierto. El verificador coteja con el escenario de referencia los destinatarios y revisiones de los avisos, las vistas de nota completa y de solo altura, la repetición de una suscripción retirada y ambas exportaciones ZIP. Conserva los registros reales del DAW junto con el informe. [Ejecutar el verificador externo de Project Sync](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```mermaid
flowchart LR
    Fixture["OSTFP with WAV and test selection"] --> DAW["DAW adapter and two VST3 instances"]
    DAW --> Trace["Notices and authorized reads"]
    DAW --> Packages["Saved and reopened OSTFP"]
    Trace --> Check["Check the evidence"]
    Packages --> Check
    Check --> Report["Report with trace and file hashes"]
```
