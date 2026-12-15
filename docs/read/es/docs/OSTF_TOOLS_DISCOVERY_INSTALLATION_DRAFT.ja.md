<a id="ostf-toolsの発見インストール仕様案"></a>
# Borrador de descubrimiento e instalación de OSTF Tools

[![English](../../../images/nav/lang-en.svg)](../../en/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![Español](../../../images/nav/lang-es.svg)](OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)



Borrador para revisión. Un instalador de OSTF Tools y cualquier DAW pueden utilizar las mismas ubicaciones y descriptores para ejecutar el Editing Profile existente con las herramientas detectadas. El escaneo de complementos del DAW puede iniciar por separado la detección de VST3, AU, CLAP y OSTF Tools. Cada DAW decide la disposición y la ordenación. En la primera edición, el DAW detecta herramientas instaladas y ambas partes comprueban sus capacidades tras la selección del usuario. Para que una herramienta encuentre un DAW abierto, se propone una invitación al DAW que elija el usuario. La instalación, la conexión y la persistencia descritas a continuación son propuestas.

El borrador cubre la detección y el uso de herramientas de edición instaladas localmente. El transporte de audio y MIDI queda fuera de su alcance. Un DAW que lista instrumentos y efectos en una misma pantalla registra por separado el formato nativo del complemento y el tipo de conexión de OSTF Tools de cada candidato.

```mermaid
flowchart LR
    scan["Acción de escaneo del DAW"] --> native["Escáneres de VST3 / AU / CLAP"]
    scan --> manifest["Leer los descriptores de OSTF Tools"]
    manifest --> local["Listar candidatos locales"]
    local --> select["El usuario selecciona una herramienta"]
    select --> runtime["Conectar y comprobar las capacidades en ejecución"]
    runtime --> editing["Propuesta, vista previa, aplicación y deshacer según el Editing Profile"]
```

DAW lea el manual de instalación de OSTF Tools y la herramienta lea la versión correspondiente de DAW y las funciones de alojamiento durante la conexión. Los resultados de la búsqueda de VST3, AU y CLAP y el catálogo de los parámetros de los plugins ya cargados son diferentes de la información de registro. Si se unen en una pantalla común, los éxitos y fallos de cada escaneo pueden ser tratados independientemente.

<a id="現行契約と追加が必要な契約"></a>
## Contratos existentes y propuestos

| Área | Elementos reutilizados de los contratos existentes | Adiciones del borrador |
| --- | --- | --- |
| Consulta de capacidades | `ToolCapabilities` y `revisions` operaciones y objetos.`requiredHostFeatures`. El TypeScript `parseDraftToolDescription` / `negotiateDraftTool` Y en Python. `parse_draft_tool_description` / `negotiate_draft_tool` Verificar y acordar. | Descriptor de instalación previo al inicio, ID, versión, entorno de destino y punto de conexión. Comparar las capacidades en ejecución con la declaración previa al inicio. |
| Propuestas de edición | Revisión 1 `revision`y`operation`y`target`y`input` Introducción y salida de cada operación. de SDK. `encodeDraftToolProposalRequest` / `encode_draft_tool_proposal_request` y los escopes existentes con API de edición. | Fronteras de mensajes con procesos independientes, éxito, renuncia, fracaso, ID de solicitud, vida útil de la conexión. Si necesitas la entrega de la configuración permanente, coloque en el lado de la conexión. |
| Guardado y deshacer | DAW gestiona las selecciones, las autorizaciones, la previsión y la confirmación, revisando las modificaciones y guardando una sola edición. almacenar y recharger el Core/OSTFP, y Undo sigue el perfil actual | Ver las herramientas que se pueden seleccionar de nuevo en otro PC y los términos de almacenamiento que mantienen la configuración cuando la herramienta no está disponible |
| Verificación | JavaScript y Python, en común. `tool.mjs`, y casos de prueba existentes de éxito, error y guardado | Exámenes de plataformas cruzadas que pasan desde el escaneo preinicio a la conexión real con la configuración de instalación común |

JavaScript y Python albergan la herramienta Node que se especifica en el momento de ejecutar. `describe` Convocar a la presentación de propuestas. Esto es la prueba de que se puede reutilizar el contrato de redacción actual en un proceso diferente. El IID compartido de VST3 puede ser utilizado como otra forma de conexión. Los ejemplos de tubos locales/MCP en el catálogo de parámetros son ejemplos de referencia para los fuentes y efectos de sonido ya cargados, sin que se definen los puntos de búsqueda comunes de las herramientas de OSTF instaladas o las especificaciones preiniciales.

[Editar el perfil](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [API de TypeScript](../../../../sdk/typescript/src/tool-negotiation.ts) · [API de Python](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py) · [Hosting y herramientas.](../examples/sdk/tools-editing/README.md) · [Catálogo de Parámetros](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

El actual TypeScript y Python SDK se reutilizan para las capacidades de los descritores, los acuerdos, la simulación de las propuestas y los escritores con escopes. Tipo de archivo. `host.mjs` Puedes elegir SQL. `host.py` Se llama la herramienta especificada en el test. La exploración de directorios estándares, la combinación de las capacidades pre-start y el tiempo de ejecución, la conexión estdio permanente y las referencias de herramientas transplantables dentro del proyecto serán los contratos que se añaden a esta ruta de referencia.

develop tiene una implementación de referencia de escaneos, soluciones de candidatos, aprobación local y conexiones estdio con un marco para probar estos contratos adicionales. En el momento de la adopción, se verifica el comportamiento observado en la ejecución de referencia a la luz de las condiciones de conformidad de las especificaciones.[Descubrimiento y conexión.](../examples/sdk/tools-editing/README.md#plan-search-roots-for-the-discovery-draft)

| operaciones | Escribir de nuevo en TypeScript / JavaScript | Reutilización de los escritores en Python |
| --- | --- | --- |
| Cambiar la velocidad de la nota | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| Dividir notas | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| Añadir escalas | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

Estos escritores crean candidatos de conservación. El anfitrión de referencia crea una previsión de su candidato y revisará la modificación del proyecto después de que el usuario haya confirmado, para guardar y gestionar el Undo. En otro DAW, la responsabilidad de este host se realiza de acuerdo con su propio modelo de proyecto.

En la declaración de conformidad se muestran individualmente “Editing Profile revision 1” y “Descubrimiento y especificaciones de conexión”. Los huéspedes y herramientas existentes que utilizan el anterior a través de VST3 muestran la gama de adecuación de las operaciones de edición. La nueva forma de conexión lleva la misma solicitud de edición y no añade nuevos elementos necesarios a los datos musicales de Core/OSTFP ni a las interfaces existentes de VST3.

<a id="配置と探索順"></a>
## Instalación y orden de búsqueda

A continuación se presentan los subdirectores recomendados para OSTF Tools. El installer soluciona la ruta estándar de la plataforma,`<toolId>/<version>/ostf-tool.json` Descargar los archivos en el mismo paquete. Las actualizaciones habituales proporcionan una nueva versión y publican los paquetes cerrados en un solo momento. Las versiones existentes no actualizan el interior del mismo paso y no se aplican a la conexión en curso, incluso si es necesario reemplazar.

Las escaneas se limitan a esta profundidad de cada ruta. El nombre y la descripción de la folla. `toolId`、`version` Los elementos que no coincidan con los nombres temporales o las reglas de configuración en el curso de la instalación no serán nominados. Los valores predeterminados XDG de Linux se utilizan cuando las variables ambientales correspondientes no están configuradas o vacías. Si se especifica, verifica cada elemento individualmente y no se trata de elementos vacíos o directorios relativos de creación.

Una raíz inexistente no produce candidatos. Las raíces ilegibles y los descriptores inválidos tampoco producen candidatos y generan diagnósticos separados. En cada caso se continúa con las otras raíces. Se aplican las mismas reglas de comparación entre el descriptor y los nombres de directorio aunque el sistema de archivos no distinga mayúsculas. Se rechaza la instalación de versiones con nombres que colisionen en la misma raíz.

En la primera versión, el instalador prepara las distribuciones en el mismo sistema de archivos que la ruta de destino y publica el directorio de la versión después de la verificación. También se pueden encontrar las versiones existentes. Cuando se desinstala, se eliminará primero del candidato y, si no se puede eliminar los archivos que se utilizan, se procesará después de la conexión. Ninguna operación puede tocar las referencias o configuraciones de herramientas dentro del proyecto.

| OS | Por usuario | Para todo el sistema |
| --- | --- | --- |
| Windows | `%LOCALAPPDATA%\OSTF\Tools` | `%ProgramData%\OSTF\Tools` |
| macOS | `~/Library/Application Support/OSTF/Tools` | `/Library/Application Support/OSTF/Tools` |
| Linux | `$XDG_DATA_HOME/ostf/tools`. Cuando no se establece `~/.local/share/ostf/tools` | `$XDG_DATA_DIRS` Cada pasaporte absoluto. `ostf/tools` y ponerlo. Cuando no se establece `/usr/local/share/ostf/tools`、`/usr/share/ostf/tools` |

Windows funciona con la API Know Folder. El folleto común permite que el instalador escriba solo por los administradores, y la DAW de los usuarios generales establece las autorizaciones de lectura y ejecución. MacOS utiliza el soporte de aplicaciones en las áreas de usuario y locales. En Linux, se usa la orden de XDG y se ignora la designación relativa. Los instaladores comunes del sistema de Linux están en configuración estándar para los administradores. `/usr/local/share/ostf/tools`En el control del paquete. `/usr/share/ostf/tools` Utilice el . Si el ambiente de usuario en el que se ejecuta el installer y la DAW es diferente, incluir las distribuciones seleccionadas por el administrador en la configuración de búsqueda del usuario. Las páginas de búsqueda añadidas por los usuarios en cada DAW se almacenan en la configuración local. No se permite la adición de los documentos de proyecto o las descripciones recibidas. [Windows Known Folders](https://learn.microsoft.com/en-us/windows/win32/shell/knownfolderid) · [Apple File System Programming Guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html) · [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir/latest/)

El ID que se utiliza en este sistema de Windows `FOLDERID_LocalAppData` y `FOLDERID_ProgramData`. Se dividen las configuraciones de la herramienta y las configuraciones variables y no se cambian las configuraciones del sistema común o los archivos de ejecución por usuario. El paso adicional es el paso absoluto elegido por el usuario, y las rutas de búsqueda que indican la misma entidad se reunirán en la posición que aparece primero. Si un conjunto de edificaciones para varios sistemas operativos y CPU se combina con un directorio de versión, la misma descripción `entryPoints` Elegir y dividir. Aplicar claramente las prioridades y la comparación de versiones para que los resultados no cambien en el orden de seguimiento de las rutas de búsqueda y las listas de directorios.

1. Conserva los candidatos compatibles con el sistema, la CPU, la versión y el formato de configuración solicitados y con un tipo de conexión admitido. La última versión utilizada es informativa. La selección sigue las condiciones de compatibilidad guardadas. Antes del uso, coteja la operación, el destino, la revisión del contrato y las funciones requeridas del host con la declaración estática. El resultado del escaneo distingue los candidatos reconocidos de los utilizables.
2. Usa el paquete seleccionado localmente si es compatible con el ID requerido y su identidad coincide con la selección del usuario. La selección local también permite resolver conflictos. La selección automática busca en la raíz estándar del usuario, en las raíces añadidas por orden de registro y finalmente en las raíces estándar del sistema.
3. Usa la versión estable compatible más alta de la raíz admisible de mayor prioridad. Solo se consideran versiones preliminares si se solicitan expresamente. Si el ID y la versión elegidos aparecen en varias raíces con contenidos distintos para el entorno actual, se informa de un conflicto. El inicio automático queda pendiente hasta que el usuario elija una copia verificada. Las copias idénticas de la misma cadena de versión completa cuentan como una sola. Si no se puede verificar su identidad, se consideran en conflicto. El alcance y el formato de la huella del paquete se decidirán al adoptar el borrador.
4. La operación falla si el ID o la versión en ejecución difieren del candidato seleccionado, si las capacidades en ejecución exceden la declaración estática o si no se puede acordar la operación requerida. Para probar otro paquete tras una conexión fallida, el usuario elige otro candidato y crea una propuesta mediante una nueva conexión.

Para la comparación de las versiones, se utilizan las prioridades de SemVer 2.0.0. El mismo `toolId` Comparar las versiones seleccionadas con los candidatos de la misma clasificación en todas las páginas de búsqueda. Por ejemplo, `1.2.0+build.1` y `1.2.0+build.2` Se trata en el mismo nivel y como una distribución diferente. diferentes `toolId` Se trata de una herramienta independiente. [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)

Para la determinación de la misma distribución, se presentará un catálogo de distribución, que incluirá los archivos de ejecución, las librerías de paquete, las configuraciones estándar, etc. de la descripción y el entorno objeto. Cada elemento del catálogo se identifica con el paso relativo dentro del paquete y SHA-256 . Hasta que se adopte un formato de catálogo común, la implementación de referencia devolverá como competencia a los candidatos de la misma categoría que no pueden confirmar la identidad. Las impresións se utilizan para la conformidad de los contenidos, y la confirmación del emisor se trata con la firma o el permiso local.

La coherencia total del proyecto comparará toda la línea de letras de la versión, incluidas las letras grandes y pequeñas, así como la información de la construcción. Las especificaciones de zonas utilizan la prioridad de SemVer, y en la versión inicial sólo se refiere a la versión estable. Se puede elegir la versión previa con una especificación totalmente coherente. Si no hay una versión compatible en la búsqueda superior, vamos a la siguiente búsqueda.

<a id="起動前記述子"></a>
## Descriptor previo al inicio

`ostf-tool.json` Es el UTF-8 JSON. La primera versión de la propuesta tiene un límite máximo de 64 KiB, clave de repetición, falta de valor obligatorio, inadecuado `manifestVersion` rechazar a ellos. El nombre de archivo y el paso se muestran en la UI y se utiliza el ID de la herramienta para la identificación mecánica. El siguiente ejemplo muestra el paquete para Windows x86-64. Otros distribuidores también tienen el mismo ID de herramientas y la versión del producto.

```json
{
  "manifestVersion": 1,
  "toolId": "org.example.velocity-editor",
  "version": "1.2.0",
  "displayName": "Velocity Editor",
  "capabilities": {
    "revisions": [1],
    "operations": [
      {
        "operation": "edit-note-velocity",
        "target": "note-selection",
        "requiredHostFeatures": ["edit-transaction"]
      }
    ]
  },
  "settingsSchemas": ["velocity-style/1"],
  "entryPoints": [
    {
      "os": "windows",
      "arch": "x86_64",
      "transport": "framed-json-stdio-v1",
      "executable": "bin/velocity-editor.exe"
    }
  ]
}
```

- `toolId` Es un formato de dominio reverso con letras pequeñas ASCII que el editor gestiona. La primera versión tiene tres o más etiquetas divididas en puntos, y en el primer y último de cada etiqueta se utilizan letras o números en inglés, y en el camino se utilizan letras o cifras en inglés. Modificar el nombre del producto o trasladarlo a otro sistema operativo. El IID compartido, el ID de clase VST3 y el ID de instancia al almacenar tienen diferentes funciones.
- `version` La versión distribuida de las herramientas.`manifestVersion` Es la versión de la escritura de installación.`capabilities.revisions` La versión del contrato de operación. No se sustituye por diferentes versiones.
- `entryPoints` Candidatos para el sistema operativo y el modo de conexión de CPU. El archivo de ejecución se indica en el paso relativo dentro del paquete. El anfitrión resuelve los pases y elimina las referencias fuera del paquete y las incompatibilidades de OS y CPU de los candidatos. Durante el escaneo, sólo lea las descripciones, no carga los archivos de ejecución y no inicia el proceso.
- La primera versión de la identificación ambiental. `windows`、`macos`、`linux` y `x86_64`、`arm64` Proponer la propuesta. Si se colocan varios puntos de entrada en el mismo entorno y en la misma forma de conexión, la selección se vuelve descuidada, por lo que los grupos se unen. La emulación se inicia solo cuando el anfitrión considere que el entorno es explícitamente disponible.
- La coherencia entre el sistema operativo y el CPU es la condición de ser un candidato inicial. La versión mínima del sistema operativo, el entorno de ejecución de Linux, las bibliotecas compartidas y los límites de ejecución de las aplicaciones no permiten iniciar los candidatos. La primera versión de los exámenes se realizará con una distribución auto-completada con un entorno de respuesta explicado. El grado de distribución que se puede describir en la letra se determina con base en los resultados del examen.
- Vuelve a comprobar la identidad del descriptor y del ejecutable seleccionados inmediatamente antes de iniciar. La confianza en el editor queda pendiente de revisión. La primera edición aplica la autorización local del DAW y las restricciones de ejecución del sistema. Un ID de dominio inverso no demuestra la identidad del editor.

`executable` El pasaporte se divide entre las letras. `/` Utilice el . El elemento vacío,`.`、`..`Se rechaza la designación de conductor, la designación de UNC. Las entidades que han solucionado los enlaces y las junkciones de Windows también deben estar dentro del directorio de versiones. El punto de entrada de la versión inicial es un archivo que se puede iniciar directamente y, si se incluye en el paquete de aplicaciones en macOS, la descripción indica que `Contents/MacOS` Entra en el archivo de ejecución.

<a id="接続と編集"></a>
## Conexión y edición

```mermaid
sequenceDiagram
    participant Host as DAW
    participant Manifest as Descriptor de instalación
    participant Tool as Proceso de OSTF Tool
    Host->>Manifest: Registrar candidatos del escaneo estático
    Note over Host,Tool: El usuario selecciona una herramienta
    Host->>Tool: Iniciar el proceso y enviar initialize
    Tool-->>Host: ID, versión y capacidades en ejecución
    Host->>Tool: Enviar propose para la operación acordada
    Tool-->>Host: Propuesta de edición o rechazo
    opt La herramienta declara que responde al cierre
        Host->>Tool: shutdown
        Tool-->>Host: Mismo ID de solicitud y status ok
    end
    Note over Host,Tool: El host cierra la entrada estándar y comprueba que el proceso termina correctamente
    Note over Host: Gestiona la validación, la vista previa, la aplicación, el guardado y deshacer
```

En la primera edición, el DAW ejecuta directamente el archivo elegido con un vector de argumentos y se comunica por la entrada y salida estándar del proceso hijo. No envía contenido del proyecto antes de inicializar. Una trama contiene una longitud de 4 bytes en orden de red y un objeto JSON UTF-8. La versión 1 de la conexión fija límites y tiempos de espera, usa stdout para mensajes y stderr para diagnósticos. El escaneo, la comunicación y la lectura de diagnósticos se realizan fuera del hilo de audio. Mantener varias solicitudes pendientes es opcional y cada respuesta devuelve el ID de solicitud. Una desconexión, un tiempo de espera agotado o un mensaje malformado hacen fallar la propuesta. El proyecto y la herramienta no eligen los argumentos de inicio, el entorno ni los permisos.

| El método | Preguntas y respuestas de la primera versión. |
| --- | --- |
| `initialize` | DAW envía la versión de conexión, la versión de contrato de operación correspondiente, el conjunto de operaciones y objetos, y la función de alojamiento. El dispositivo tiene la misma versión de conexión. `toolId`、`version`El actual `capabilities` y devolver el formato de configuración. Si no hay una versión de conexión compatible, la inicialización será devuelta como un fracaso. |
| `propose` | `request` En el caso de los 4 campos existentes. Si es necesario, otro. `settings` Deja la configuración de la instancia al campo. La respuesta es `proposal`、`declined`、`error` ¿Alguna de ellas? La propuesta utiliza el formato JSON existente de operación. |
| `shutdown` | El fin de las herramientas para responder a la respuesta. `params` Envío a enviar. El dispositivo tiene la misma solicitud de ID. `status: "ok"` Devolveré |

La respuesta final. `initialize` y `result.shutdownAcknowledgement` Pero `true` Utilice en el momento. Descuidado o `false` Se utilizan los procedimientos tradicionales para cerrar la entrada estándar. Debido a la compatibilidad con los anfitriones existentes, las herramientas compatibles también pueden terminar con EOF de entrada estándar. El anfitrión de referencia que reciba una propuesta, si necesita una respuesta final, la acompaña, cierra la entrada estándar y verifica el término normal, luego transmite la propuesta a la previsión o aplicación. Se establece un plazo de dos segundos para el proceso completo. La discrepancia, el rechazo, la expiración y el término irregular son fallos de conexión y, si es necesario, el subproceso termina.

En el caso de que el usuario se muestre,`not-installed`、`incompatible`、`package-conflict`、`approval-required`、`connection-failed` Proponer la propuesta. La renuncia a una propuesta después de la conexión se trata de una respuesta normal. Si el anfitrión rechaza la verificación de la propuesta y no puede conectarse debido a las capacidades de comunicación o de ejecución, se distingue y se registra.

La herramienta `initialize` Conocer las versiones de conexión y las funciones del anfitrión y devolver la conexión a los anfitriones no compatibles. En la primera versión, DAW comienza a detectar y conectar. La forma de listar los DAW en marcha de la herramienta o de conectarse a cualquier proyecto se considerará como un perfil de conexión diferente.

La autenticación reciproca en esta versión inicial se realiza hasta que la DAW coincida con el ID de la herramienta y la versión distribuida en el momento de su ejecución, y la herramienta confirma la función de host de la persona conectada. La determinación de la compatibilidad no depende del nombre de DAW. Si los procedimientos de trabajo para iniciar la herramienta están sujetos también, se recomienda la forma en que el usuario transmita a la herramienta las invitaciones de conexión de corta vida emitidas por DAW. Las invitaciones se vinculan a los instantes de ejecución de DAW, el proyecto objeto y el ID de la herramienta permitido. Para que los usuarios puedan revisar el DAW y los objetos que han emitido la invitación. El examen de adecuación garantiza que se puede negar la incorrecta conexión con otro DAW o con otro proyecto que se inicia simultáneamente, el uso por otro instrumento, la expiración, la reutilización y la cancelación de la conexión.

En el modo de invitación, la DAW seleccionada por el usuario proporciona una conexión local temporal. La herramienta iniciada presenta una invitación y, después de que DAW confirme su objeto y permiso, se dirige a la misma inicialización y contrato de edición. La conexión con el proceso ya iniciado no puede usar el subproceso de estdio, por lo que la entrega de invitaciones y la confirmación de los participantes se colocan en un perfil de conexión diferente. Cuando se adopta la primera versión, se decide hasta qué punto se puede llamar "conectar desde la herramienta a DAW".

| Manipulación de los usuarios. | El contrato necesario. | Tratamiento en el proyecto. |
| --- | --- | --- |
| Elegir las herramientas en DAW. | Descripción de instalación, conexión del punto de inicio del anfitrión, capacidad de doble dirección | La primera versión es obligatoria. |
| Iniciar la herramienta primero y conectarse a la DAW que el usuario ha elegido. | Las invitaciones locales de una sola vez emitidas por DAW, la conexión entre los procesos existentes y la reciprocidad. | Hay que ver en la primera versión. |
| Abre la lista de DAW en el inicio de la herramienta. | Registro arbitrario de los anfitriones, obtención de una lista de usuarios en uso, permiso de conexión individual | Después de comprobar la lista de los usos necesarios. |

Cuando se acepta una invitación, la conexión se limitará a la conexión local del usuario y sólo se sustituirá una vez por parte de DAW. La posibilidad de obtener una conexión y la autorización de la edición del proyecto es una condición diferente. Desactivar la invitación en el momento de cerrar el proyecto. Las invitaciones y la información de conexión no se almacenan en el proyecto.

En el caso de que la herramienta se abre primero, la conexión es la siguiente: Para que los DAW y las herramientas de terceros puedan ser implementados por separado, es necesario compartir la expresión de conexión temporal y la entrega de invitaciones. En la versión inicial, no se incluye automáticamente el DAW en el inicio y se recomienda la propuesta que se refiere únicamente al DAW especificado por el usuario.

```mermaid
sequenceDiagram
    actor User as Usuario
    participant Host as DAW seleccionado
    participant Tool as OSTF Tool en ejecución
    User->>Host: Seleccionar un proyecto y una herramienta y emitir una invitación
    User->>Tool: Entregar la invitación a la herramienta
    Tool->>Host: Abrir una conexión local y presentar la invitación
    Host->>Host: Comprobar destino, caducidad y autorización del usuario
    Host->>Tool: Declarar funciones del host en initialize
    Tool-->>Host: ID de la herramienta, versión de distribución y capacidades en ejecución
    Host->>Tool: Solicitar una propuesta tras acordar las capacidades
```

El ID que declara un proceso tras recibir una invitación no demuestra la identidad del editor. La definición del transporte de cada plataforma verificará cómo establecer una conexión local del mismo usuario y cómo comprobar el paquete invitado. Comprueba por separado el proyecto de destino y la selección actual. El DAW controla la aplicación y la operación de deshacer.

Sólo después del éxito inicial. `propose` Envío a enviar. Si el ID de respuesta no coincide, se cierra la conexión si el marco se termina en el camino y se excede el límite superior. Cuando se conecta de nuevo, confirmar las capacidades y preparar propuestas con nuevas opciones y modificaciones de proyectos. La herramienta sólo transmite la entrada de la operación seleccionada y la configuración de su instancia. Las autorizaciones de acceso al archivo obtenidas por un subproceso a partir del sistema operativo se manejan separadamente de la gama de datos transmitidos por la comunicación.

En la fase de apertura del proyecto se resolverá la referencia de la lista de candidatos locales. La inicialización requiere la elección de las herramientas por parte del usuario y el permiso de la distribución por parte del anfitrión. Si se recuerda la aprobación local, se vincula a la distribución. Cuando la distribución se actualice o sustituya, se aplicará la política de confianza del emisor especificado o la nueva autorización. La separación de los subprocesos establece límites de comunicación y obstáculos, y los límites de acceso a los archivos y redes se aplican en el lado del sistema operativo.

En el exterior de la demanda. `{id, method, params}`La respuesta de éxito. `{id, status, result}` Proyecto de hacer.`id` Una línea de letras dentro de la conexión. El éxito inicial. `status` y `ok`. La propuesta es exitosa `proposal` La operación es inherente. `result`La renuncia `declined`Y el fracaso `error` Las máquinas pueden leer. `error.code` y devolverlo. Es decir, el primer ejemplo mínimo.`transportVersion` En la versión de los mensajes,`hostRevisions` y `capabilities.revisions` Edición del contrato de edición. Los primeros cuatro miembros de la organización se han perdido.

```jsonl
{"id":"r1","method":"initialize","params":{"transportVersion":1,"hostRevisions":[1],"hostOperations":[{"operation":"edit-note-velocity","target":"note-selection"}],"hostFeatures":["edit-transaction"]}}
{"id":"r1","status":"ok","result":{"transportVersion":1,"toolId":"org.example.velocity-editor","version":"1.2.0","capabilities":{"revisions":[1],"operations":[{"operation":"edit-note-velocity","target":"note-selection","requiredHostFeatures":["edit-transaction"]}]},"settingsSchemas":["velocity-style/1"]}}
```

Con la operación acordada, el ejemplo de comunicación que transmite una nota de velocidad 60 seleccionada.

```jsonl
{"id":"r2","method":"propose","params":{"request":{"revision":1,"operation":"edit-note-velocity","target":"note-selection","input":[{"noteId":"note.1","before":60}]},"settings":{"schema":"velocity-style/1","value":{"delta":10}}}}
{"id":"r2","status":"proposal","result":[{"noteId":"note.1","before":60,"after":70}]}
```

El límite de encendido de marco es de 1 MiB como la propuesta de la versión inicial, y el requisito interno común se aplica al límite de 65,536 bytes existente. La longitud es 0, la UTF-8 es falsa, la clave duplicada y el campo obligatorio del método objeto no existe. La inicialización de 5 segundos, la propuesta de 30 segundos y la finalización de 2 segundos son los valores iniciales del anfitrión de referencia y se determinará después de la prueba si se fijará como condición de compatibilidad de la forma. El contexto de las entradas y de las respuestas se vincula a su conexión, ID de solicitud, operación, selección y modificación del proyecto en el lado del anfitrión. La capacidad de ejecución puede limitar la declaración estática, pero no puede agregar operaciones y objetos no declarados o aliviar las condiciones obligatorias estáticas. Sólo los candidatos que cumplen los requisitos adicionales de la ejecución. Si se ejecuta como Editing Profile, la respuesta de ambos lados se limitará a revisión 1 para llamar al Negociador existente. El Negociador multiplicado de SDK se mantiene y elige la versión más común, por lo que esta limitación se hace en el lado del perfil.

En la primera versión se propone limitar las solicitudes no respondidas en una sola conexión. Las respuestas sólo se aceptan una vez a las solicitudes que responden y no se conservan hasta que la propuesta sea confirmada por el usuario. En el interior `request` El límite superior se verifica por el número de bytes UTF-8 de ese objeto JSON en el marco receptor. Cuando se mide la longitud después de la serie, el sistema de procesamiento cambia el trato de los vacíos y escape. El anfitrión insertará las líneas de bajos que el codificador de SDK devolverá, y el receptor puede transferir las líneas de bajos cortadas a la partera de SDK. Declaración de la capacidad en el momento de la acción. `(operation, target)` Compararlo después de que lo compares. Si se permite la repetición, incluso si hay otra condición obligatoria en la misma operación, puede resultar en que solo una de las condiciones se cumpla con el Negociador existente.

Requisitos iniciales. `hostOperations` Representa el conjunto de operaciones y objetos que DAW ofrece. El servidor de SDK existente `ToolCapabilities` Cuando se entrega a cada grupo. `requiredHostFeatures: []` En este caso, la DAW tiene las funciones que ofrece. `hostFeatures` Deja lo como argumento. Por el lado de la herramienta. `requiredHostFeatures` Utilizar el valor de la declaración estática y en el momento de la ejecución.

El DAW valida la respuesta antes de crear la vista previa. Al aplicar, vuelve a comprobar la selección y la revisión del proyecto y aplica la edición una sola vez. Solo el host escribe en el proyecto. Una propuesta sin confirmar no crea una entrada de deshacer. Tras aplicar, el Editing Profile rige las operaciones de deshacer, guardar y reabrir. La conexión por sí sola no otorga acceso a otros dispositivos o complementos. Si el host envía avisos de revisión a varias herramientas, declara por separado su conformidad con Project Sync.

En relación con la declaración estática y la declaración de ejecución, la versión del contrato de operación y el formato de configuración sólo admiten la limitación. Por ejemplo, una instancia que se conserva. `velocity-style/1` Cuando sea necesario, la misma versión distribuida no puede tratar su formato en el momento de ejecutar, terminará la conexión antes de enviar la configuración. Si se convierte en otro formato, se trata de una transición de configuración.

[Transacciones de editing Profile](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md#shared-request-and-edit-transaction) · [Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="プロジェクトとの互換性"></a>
## Compatibilidad con el proyecto

Conserva la referencia. `instanceId`、`toolId`Incluye el rango de compatibilidad de la versión de herramientas, la versión de contrato de operación necesaria, el formato de configuración y el original de la configuración. La versión está en la primera edición. `versionRange.exact` total de conformidad, o `versionRange.minInclusive`y`versionRange.maxExclusive` Se recomienda que las zonas superiores o inferiores a la baja. Las mezclas de dos formas y el rango de vacío se reportan como fraudulento, y la referencia de entrada se mantiene. En los proyectos que requieren reproductividad, se puede utilizar la total coherencia para registrar las impresiones de dedos de las versiones y distribuciones utilizadas por último. En otros PCs, buscan candidatos que se ajusten a las reglas de búsqueda. No se sustituye automáticamente por un ID distinto o un formato de configuración no compatible del mismo nombre. El paso absoluto, la búsqueda y el permiso local de los archivos de ejecución se mantienen en la configuración del lado DAW.

La forma de referencia de conservación se propone como sigue.`instanceId` Puede ser unidad dentro del proyecto y, al abrir varias herramientas de la misma, puede mantener las configuraciones cada una.`requiredOperations` Indica las operaciones y los objetos necesarios para la reutilización de esta referencia.`settings` Se trata de un conjunto de ID de esquema y valores de configuración que se mantienen unidos durante el tiempo que no se ha resuelto.

```json
{
  "instanceId": "vocal.velocity",
  "toolId": "org.example.velocity-editor",
  "versionRange": {"minInclusive": "1.2.0", "maxExclusive": "2.0.0"},
  "profileRevision": 1,
  "requiredOperations": [{"operation": "edit-note-velocity", "target": "note-selection"}],
  "settings": {"schema": "velocity-style/1", "value": {"delta": 10}}
}
```

Trata la referencia como no resuelta si la herramienta falta, no es de confianza o es incompatible. Mantén la edición, la reproducción y el guardado en la medida permitida y conserva en el guardado la referencia sin resolver y la configuración original. Resuelve las referencias al abrir el proyecto y ejecuta la herramienta cuando el usuario decida utilizarla. Las ediciones confirmadas se guardan en Core. La visualización y la reapertura usan esos valores guardados.

Si la herramienta no se ha introducido, DAW puede mostrar que el ID de la herramienta que está buscando, las condiciones de la versión compatible y se puede revisar después de la implementación. Los objetos de la primera versión se limitan a las distribuciones introducidas en local. No hay acceso al distribuidor o el instalar desde la operación de apertura del proyecto.

`lastUsedVersion` Cuando se conservan las huellas de los dedos, se consigue un registro de reproducción. Se distingue entre la especificación de la gama que permite la versión compatible y la total conformidad que requiere una versión específica. Si la configuración no se puede leer, no se escribe en los resultados de la transición y se mantiene el original de la configuración y las referencias para mantener la ejecución de la instancia correspondiente.

Los archivos de almacenamiento, en OSTFP, se refiere al Manifest como documento JSON acompañado. `.ostf` Por lo tanto, proponemos una forma de transportar el mismo documento de referencia como un archivo vecino. Los documentos utilizados en OSTFP se adoptarán después de comprobar los resultados de registro y almacenamiento en el lector existente y las reglas de conexión, cambio de nombre y transporte en un solo core. Hasta que se realice el movimiento completo de la configuración, el anfitrión que muestra la respuesta informará si pierde la configuración al escribir en su formato.

En las primeras etapas de la implementación de referencias, lea los referencias anteriores JSON como una ficción de prueba y asegúrese de que todos los campos se mantienen, aunque se editan y almacenan sin resolver. Las inscripciones publicadas en Core/Manifest se verifican a partir de la etapa en que se adoptan las especificaciones de almacenamiento. Los valores de configuración no incluyen información de autenticación o permiso de ejecución local, y se manejan en la configuración de alojamiento por dispositivo.

El mantenimiento de la configuración y la entrega de la configuración se llevará a otro paso. Si no se puede verificar el formato de la configuración almacenada, mantendrá la referencia de almacenamiento y lo eliminará del objeto de inicio de esa instancia. Una instancia que no tiene ninguna configuración se limita a utilizar el valor estándar. `settings` Proyectos que se pueden descuidar. Si intenta cambiar la configuración, crea un candidato en copia y se almacena en el momento en que el usuario se ha empleado, y la configuración original se mantiene hasta ese momento. A pesar de que las configuraciones afectan a la visualización de la previsión, los propietarios de almacenamiento o de Ondo siguen siendo DAW.

<a id="独立した参考実装と適合試験の案"></a>
## Implementaciones de referencia independientes y pruebas de conformidad propuestas

El desarrollo `5e5b1c6b8d946eacbaa929e7ef1b1fd4aaffff4b` Construcción de un SDK TypeScript en Windows en el estándar y la comparación existente. `examples/sdk/tools-editing/check.py` Se realizó. El archivo de referencia de JavaScript y el archivo de referencia SQLite de Python se unieron sin VST3 y 58 grupos y 116 resultados de host coincidieron. En la ruta de entrada estándar actual, se ha verificado que hay una modificación diferente entre la cancelación y la aplicación de la previsión, el almacenamiento y la reutilización, y entre Undo y Undo. Las pruebas almacenadas, incluidas los puntos de verificación de SQLite, también coincidieron con todos los 58 grupos sin reiniciar a ambos anfitriones. [Procedimiento de ejecución en CI.](../../../../.github/workflows/sdk-distribution.yml)

El desarrollo `287309a3f7b9d0f6edfecf53bbce53993e46ce6c` Sin embargo, la siguiente herencia existente se ha vuelto a funcionar en Windows, con un total de 58 grupos y 116 resultados de host. Se han analizado seis ejemplos JSON y nueve enlaces locales en este artículo, y se ha comprobado que TipoScript y Python SDK generan la misma solicitud de Proyecto de Edición de 115 bits de las especificaciones preiniciales y de la solicitud de inicialización del ejemplo. Este examen se registra como resultado de la comparación de las rutas de Editing Profile existentes.

Los CI de distribución SDK existentes incluyen pruebas de previsión de Editing Profile con entrada estándar en Linux y macOS. Las pruebas de descubrimiento y instalación se pueden verificar por separado en las siguientes aplicaciones de referencia: La introducción a los pases estándar por parte del instalador real y el almacenamiento de un tercero independiente en DAW y Undo se verifican individualmente.

| Objetivo | Se puede comprobar el desarrollo. |
| --- | --- |
| Descubrimiento y elección. | Lea la descripción de las rutas temporales y seleccione a los candidatos de la capacidad de ID y condiciones de edición almacenadas y el anfitrión.[Exploración y prueba de elección.](../../../../examples/sdk/tools-editing/test_select_discovered_tool.py) |
| Desde la conexión hasta la edición. | Los anfitriones de referencia de JavaScript y Python se conectan a las herramientas en un estdio con un marco, y experimentan Preview, Apply, Re-download y Undo en Core y OSTFP.[Test de conexión y edición.](../../../../examples/sdk/tools-editing/test_draft_stdio.py) |
| Si no se encuentra la herramienta. | Recuperar y reinserir los documentos de referencia de un solo core y vecindario. Hay pruebas que leyen las referencias existentes dentro de la OSTFP y pruebas que rechazan la escritura de la prueba. Las condiciones de conservación de los documentos acompañados permanecerán en el punto de la adopción.[Testo de mantenimiento de referencia.](../../../../examples/sdk/tools-editing/test_saved_reference_persistence.py) |

Reproducir las comparaciones actuales desde la ruta de repositorios.

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --require-undo-conflict
```

Instalar las mismas herramientas de prueba y las descripciones en la configuración de usuario dedicada a la prueba. El archivo de referencia JavaScript y el archivo de referencia SQLite de Python implementan la búsqueda y el inicio de forma independiente y reutilizan las demandas, respuestas y expectativas comunes de la ficción actual. La lógica de las herramientas. `tool.mjs` Transmite la ficción y se puede iniciar desde el punto de entrada instalado. La misma herramienta construida se transmite a ambos huéspedes en cada sistema operativo sin distinciones para determinar el nombre de host. Las pruebas de búsqueda de cada sistema operativo utilizan rutas temporales y no dependen de la configuración del sistema real ni de las autorizaciones del administrador. OSTF Studio, VST3 host y audio no dependen de los dispositivos Windows, MacOS y Linux.

Los registros de los exámenes de adecuación incluyen la versión de los huéspedes y herramientas utilizados, el sistema operativo y el CPU, la clasificación de búsqueda y diagnóstico por candidato, el número de inicios en el momento de la escaneamiento y después de la elección, la versión de contrato de operación acordada, la operación y el objeto, la versión previa y posterior a la aplicación, la recopilación y la puntuación posterior a Undo, y el número de Undo en cada momento. Permite realizar el examen de escaneamiento, el examen de conexión y el examen de Editing Profile individualmente. Si sólo la conexión es exitosa, puede dejar un registro, por lo que se puede separar la diferencia entre el resultado de la elección y el resultado de la reserva.

En el mínimo de los exámenes, vea. `org.example.velocity-editor` Establecer la extensión de la versión anterior. Versión compatible con el área de usuario. `1.2.0`Versión compatible con el sistema. `1.3.0` La versión no compatible. `2.0.0` Dejo lo . Los dos huéspedes tienen un número de comienzos. `1.2.0` Descubriendo lo. Después de la elección se conecta y proporciona 70 en las notas de velocidad 60. El valor de almacenamiento en la previsión es de 60, después de la verificación, la conservación y la reutilización de 70 y después de la descarga de 60. Asegúrese de que todos los paquetes se quitan y se vuelven a descargar y almacenar, así como de que se mantengan las notas y las referencias de almacenamiento. La comparación de los hechos existentes. `check.py`. Los casos confirmados en la implementación de referencia y las expectativas de los exámenes que se proponen aquí. [La comparación actual de Hernández.](../../../../examples/sdk/tools-editing/check.py)

60 a 70 de este examen, la nueva herramienta de referencia está configurada para guardar `delta: 10` La esperanza de recibir y de comprobar. El existente `tool.mjs` Los casos normales reducen la beta 10. El código actual reutilizará la forma de la propuesta y el procedimiento de comparación. Los informes de prueba dejan el número de comienzos después de la conexión de cada host, la versión seleccionada, la capacidad estática y de ejecución, el valor de almacenamiento durante la previsión, el valor de almacenamiento después de la confirmación y el valor de almacenamiento después de la Undo.

| El examen | Condiciones de cumplimiento |
| --- | --- |
| Descubrimiento y prioridad. | Reproducir tres clasificaciones, adicional de precursores, versiones introducidas en paralelo, repeticiones y competiciones, y los dueños de los anfitriones elegirán el mismo candidato. Número de comienzos antes de escanear. |
| Medio ambiente y pasaporte. | El sistema operativo y CPU tienen diferentes candidatos, las referencias relativas fuera del paquete y los enlaces que pasan fuera del paquete a excepción de los candidatos que inician. Los resultados de la búsqueda de XDG se ignoran. |
| La reunión y el acuerdo. | Obtenga el mismo ID y la versión en el momento de la ejecución y acepta las funciones necesarias con revisión 1. El candidato que sólo responde a la apariencia, la versión desconocida de la conexión, rechaza la incompatibilidad de las capacidades en el momento de la ejecución |
| Implementación independiente de DAW. | Los archivos de ejecución de la misma herramienta se inician por ambos lados. Compare las solicitudes de operación que cada anfitrión compone con las sugerencias recibidas y asegúrese de que el nombre de DAW y el número de tracto interno no influyen en la conexión o en los resultados de la sugerencia. |
| Editar | `edit-note-velocity`、`split-notes`、`edit-scale` Probar con Core y OSTFP. Antes de la previsión, los archivos originales y los números de Undo coinciden, así como el mismo resultado musical en la confirmación y almacenamiento, el mismo resultado en la recopilación, y de vuelta al contenido original en Undo. Los documentos y los materiales no editados también se reúnen. |
| La anormalidad | No se producen aplicaciones parciales o adicionales en la no introducción, falsificación, corte, desistimiento, competición de modificación, propuestas no seleccionadas, reinserción de la misma solicitud. No se puede instalar, pero se puede restaurar. |
| Fronteras de la comunicación | Si se divide un mensaje en varias lecturas, lo lee como un marco completo. 0 bits, superando el límite superior, terminando en el camino, ID de solicitud errónea, JSON falso se niega antes de la edición y después de la comunicación, el proyecto y el número de subtipos coinciden |
| Actualización y restauración. | No se detecta la versión en el momento de la implementación, y una nueva versión aparece en el escáner después de la actualización. Si la distribución se ha sustituido después de la elección, se conservará el inicio hasta su reaprobación. Si se reinstala en otra ruta de búsqueda, puede resolverlo con el mismo ID y condiciones de compatibilidad y volver a leer las configuraciones sin ningún paso absoluto. |
| El conjunto de escaneos | Si el escaneo de VST3, AU y CLAP fracasó parcialmente, se puede obtener una descripción y un diagnóstico de OSTF Tools. Las etiquetas ilegales de la parte de OSTF Tools no pierden los candidatos de los plugins nativos y otras herramientas. |
| Independiente DAW | Después de lo anterior, el proyecto real de terceros DAW, el procesamiento de almacenamiento, se verifique en los estancos de Undo. Diferenciar los resultados de los hostes de referencia y los resultados reales de DAW. |

Para comparar la implementación de las reglas de exploración, se añade el siguiente vector de verificación al mínimo de los ejemplos anteriores. La versión de la tabla es la misma. `toolId` Tiene un entorno de respuesta. En cada vector, el número de inicios inmediatamente después de la escaneamiento es 0.

| Usuario estándar | Adicionalmente registrado. | Sistema estándar. | Conserva los resultados y expectativas. |
| --- | --- | --- | --- |
| `1.2.0` | `1.4.0` | `1.3.0` | `[1.2.0, 2.0.0)` El usuario estándar. `1.2.0` |
| `2.0.0` | Antes de registrarse. `1.2.1`Y después de `1.4.0` | `1.3.0` | En la misma línea se registraron más adelante. `1.2.1` |
| `1.2.0+build.1` | No hay | `1.2.0+build.2` | La competencia en el mismo nivel. Completamente coherente `1.2.0+build.2` Entonces, elegir el candidato del sistema estándar. |
| `1.3.0-rc.1` | No hay | `1.2.0` | En el mismo alcance. `1.2.0`. Completamente coherente `1.3.0-rc.1` Seleccione el candidato de usuario estándar. |

Para verificar los límites de distribución y configuración, los siguientes casos también se probarán con el mismo procedimiento en ambos anfitriones.

| Condiciones | El resultado esperado. |
| --- | --- |
| Transmitir la misma herramienta a una ruta de búsqueda equivalente a otro PC. | Sólo copiar los resultados y los documentos de referencia para resolver el mismo ID y la configuración. No hay permiso de copia local. |
| La herramienta seleccionada no puede tratar el formato de configuración de almacenamiento cuando se ejecuta | Terminar sin enviar las configuraciones, y guardar de nuevo mantendrá los valores de referencia y de configuración. |
| Antes de iniciar `edit-transaction` Es obligatorio, pero la declaración se descuida. | No se trata de una declaración estatisticamente incoherente. |
| La misma operación y el objeto se declararán doble en otras condiciones obligatorias. | Declaración de capacidad ilícita y no comienza la redacción en ninguna de las condiciones. |
| Después de ver la previsión, otra operación cambia el proyecto. | La aplicación de las propuestas antiguas fallará. Se mantendrá una nueva modificación del proyecto y no se aumentará la oferta de Undo. |
| Después de abrir una herramienta, un nuevo candidato de inicio de la misma paquete estará disponible. | No reenviar las propuestas actuales a otro proceso y comenzar una nueva conexión con la elección del usuario. |

<a id="採択前に判断する点"></a>
## Decisiones antes de adoptar el borrador

1. **Lugar de distribución y confianza.**. El área común de Windows es el candidato de la versión inicial de ProgramData, que solo puede actualizar el administrador, y también confirma la necesidad de configurar el archivo de ejecución en los archivos de programa. La primera versión utiliza la aprobación local de los anfitriones y la verificación de los sistemas operativos, y la adopción del formato de firma común se decide después de probar la distribución independiente en cada sistema operativo. Para la comparación de identidad, se decide hasta cuánto incluirán las bibliotecas y las configuraciones predefinidas, además de los archivos de ejecución.
2. **Conservación transplantable.**. El tipo de documento acompañado de OSTFP y la forma de conectar de manera estable los documentos adyacentes de un solo core. Mantener el original de la configuración como valor JSON o como barra de bytes. La transición de configuración se expresa como operación del usuario y se propone dejar las configuraciones antiguas hasta que la reversibilidad sea verificada.
3. **Conectividad y condiciones de compatibilidad.**. La primera versión recomienda una línea de versión continua con el método local de STDIO del punto de partida de DAW. Si hay un requisito para conectarse a la DAW iniciada en el punto de inicio de la herramienta, se añaden las autorizaciones de descubrimiento y conexión como otro contrato. Seleccione si varios DAW se inician simultáneamente, identificar el proyecto que permitió la aceptación, determinar primero la fecha de invitación y la cancelación. Las conexiones de red y la gama de versiones se evalúan a partir de los ejemplos de interoperabilidad necesarios.
4. **Condiciones públicas del examen.**. El examen de especificaciones por parte de los anfitriones de referencia independientes es la condición de la modificación del proyecto y la condición de la respuesta a la DAW de terceros se añade el examen de almacenamiento/Undo en la DAW real.

En el momento de la adopción, se utilizan los test de exploración, conexión y edición existentes para comprobar que las condiciones de calificación no son suficientes para el vector de comparación anterior. En DAW de terceros se observa el almacenamiento real y Undo. Si se incluye el punto de inicio de la herramienta en la versión inicial, se debe elegir las condiciones adicionales, desde el DAW y la invitación para el proyecto que el usuario ha elegido, hasta la misma previsión, confirmación y Undo.
