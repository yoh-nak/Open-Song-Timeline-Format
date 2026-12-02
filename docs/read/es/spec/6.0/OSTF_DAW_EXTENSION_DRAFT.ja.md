# Interoperabilidad de OSTF para extensiones de DAW

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

**Guía de lectura del borrador de desarrollo.** Un instrumento de canto, un efecto o un dispositivo Max for Live puede importar archivos, leer una vista acotada del proyecto, seguir revisiones confirmadas o proponer ediciones. Estas capacidades se negocian por separado cuando corresponde. La lectura es necesaria para la sincronización y las propuestas. Cada extensión puede usar las capacidades que necesita sin declarar conformidad con el perfil de edición de OSTF Tools.

<a id="external-session"></a>

En un DAW sin integración con OSTF, cada extensión puede abrir o guardar archivos OSTF externos. Para compartir cambios en vivo entre productos se requiere un gestor de sesión común, participación explícita y conexiones compatibles. El gestor confirma cambios, notifica a los participantes autorizados y evita sobrescribir ediciones externas. El DAW y la sesión OSTF guardan por separado en este modo. [Borrador de archivos externos y sesiones compartidas](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

Los SDK de TypeScript/JavaScript y Python ya ofrecen un gestor de sesión dentro de un proceso, con lectura acotada, edición con control de revisión, deshacer y rehacer, y guardado condicional. Los ejemplos prueban un conflicto con otra conexión SQLite. Quedan pendientes la comunicación entre productos y las conexiones con extensiones reales. [Implementación y ejemplos](../../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

| Uso | Resultado |
| --- | --- |
| Importar un archivo | Trabajar con datos locales. Exportar de forma explícita para compartir cambios. |
| Leer o seguir el proyecto | Usar una vista autorizada de una revisión concreta. Con sincronización, actualizar tras confirmar, deshacer o rehacer. |
| Proponer una edición | El DAW valida el proyecto exacto, la revisión de partida, los permisos y la operación. El usuario aplica el cambio explícitamente. El DAW confirma la edición como una unidad y se encarga de guardar y deshacer. |

Un instrumento vocal elige una sola fuente de notas por parte y envía audio al mezclador. Un efecto usa el audio del DAW y datos autorizados, como el tempo o las secciones. Ambos preparan los datos fuera del procesamiento de audio en tiempo real. La salida de audio ordinaria no modifica el proyecto guardado. Instalar un VST3 o compartir JSON no garantiza la conexión en vivo. El borrador define el comportamiento en ejecución. Queda por verificar cada forma de conexión y la interoperabilidad independiente.

La revisión 1 del perfil de lectura y sincronización define el alcance, los intervalos en ticks de origen, el tamaño máximo de la respuesta, las vistas vinculadas a una revisión y la revocación de permisos. El ejemplo entrega la letra al instrumento vocal y la duración de la sección al efecto, y comprueba que ambos se actualicen después de editar y deshacer. [Borrador completo en japonés y diagrama](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) · [Ejemplo de referencia](../../../../../examples/sdk/daw-extensions/README.md)

El ejemplo de comunicación entre procesos en JavaScript conecta un editor y un efecto en procesos separados. Después de cambiar el título, el efecto actualiza solo los tiempos de las secciones. Al reabrir la sesión se requiere una suscripción nueva. [Diagrama y ejemplo](../../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

El gestor puede cambiar el permiso de un participante mientras su canal está conectado. Tras deshacer, el participante descarta una respuesta tardía de la suscripción anterior y actualiza solo la vista de secciones recién autorizada. [Diagrama del cambio de permisos](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

Un nuevo proceso gestor abre la partitura desde SQLite. Recupera los bytes guardados e inicia una nueva secuencia de revisiones. Los cambios sin guardar y las suscripciones anteriores pertenecen a la sesión previa. [Diagrama y ejemplo de reinicio](../../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

El ejemplo de SQLite compara las revisiones almacenadas para detectar conflictos al guardar, incluso si otro gestor restaura los mismos bytes. Si el guardado falla, se conservan los cambios locales. [Diagrama y ejemplo de conflicto](../../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

El adaptador de SQLite puede guardar la partitura y el comprobante de una operación concreta en la misma transacción. Si se pierde la respuesta, el gestor consulta el comprobante para confirmar qué operación se completó. [Diagrama de respuesta perdida](../../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

Los procesos de referencia de JavaScript y Python abren el mismo archivo SQLite y consultan los comprobantes guardados por el otro. [Ejemplo entre lenguajes](../../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

El gestor puede volver a cargar una partitura verificada del mismo almacenamiento si la sesión no tiene cambios sin guardar. Un cambio publica una revisión para los suscriptores actuales y reinicia el historial de deshacer y rehacer. [Diagrama de recarga](../../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

Antes de guardar, el gestor puede registrar el identificador de operación, la revisión base y la identidad exacta de los bytes. Tras reiniciar, puede usar ese registro para confirmar la operación original sin guardar los bytes de la partitura en el registro. [Diagrama de guardado interrumpido](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)
