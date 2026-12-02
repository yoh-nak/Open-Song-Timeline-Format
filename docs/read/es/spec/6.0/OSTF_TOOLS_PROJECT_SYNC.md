<a id="ostf-tools-project-synchronization"></a>
# OSTF Tools Sincronización del proyecto

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) [![Español](../../../../images/nav/lang-es.svg)](OSTF_TOOLS_PROJECT_SYNC.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)



**Especificaciones de desarrollo.** Project Sync Revision 1 es una capacidad de tiempo de trabajo opcional junto con el [Editar el perfil](OSTF_TOOLS_EDITING_PROFILE.md). Tanto el anfitrión como la herramienta deben apoyarlo antes de que la publicidad funcione sincronizado. Se define un contrato de transporte-neutral. La interfaz de propuesta VST3 existente no tiene ninguna obligación de notificación. Los formatos de archivo Core, OSTFP y Plugin Context están inalterados.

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

<a id="implementation-and-conformance"></a>
## Implementación y conformidad

Testar dos herramientas abiertas en el mismo proyecto, más una herramienta en un proyecto abierto diferente. Con una herramienta que muestra armonía y la otra que muestra Notas, comete un edito de escala. Verificar la segunda herramienta puede leer la armonía actualizada en su vista de fondo mientras mantiene su selección. También ejercitar Undo, una edición pendiente, mensajes congelados y retrasados, reconectar, y una concesión de lectura estrecha. Verifique que el proyecto no relacionado no reciba ningún aviso y que la concesión estrecha no proporciona datos adicionales.

Este documento define el comportamiento del runtime. Las suscripciones de SDK y un vinculante de notificación VST3 todavía requieren implementación y verificación cross-host.
