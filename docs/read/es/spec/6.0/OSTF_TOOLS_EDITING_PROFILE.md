<a id="ostf-tools-editing-interoperability"></a>
# OSTF herramientas para la editación de la interoperabilidad

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![Español](../../../../images/nav/lang-es.svg)](OSTF_TOOLS_EDITING_PROFILE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)



**Especificaciones de desarrollo.** Esto define el OSTF Tools Editing Profile, revisión 1, para DAWs y herramientas. extenderá la actual [Proyecto de herramientas de OSTF](OSTF_TOOLS_DRAFT.ja.md). Los archivos OSTF 6.0.0 Core y OSTFP utilizan los mismos esquemas y identificadores.

<a id="what-a-daw-promises"></a>
## ¿Qué promete un Daw?

Un DAW que reclama el Profilo de Editar debe implementar todas las operaciones de alojamiento requeridas a continuación y permitir que una herramienta de conformidad aplique sus operaciones apoyadas a un proyecto compatible. Una herramienta puede implementar una o más de esas operaciones y debe declarar exactamente qué es la que apoya. Un DAW puede implementar el contrato con el SDK OSTF compartido o una implementación independiente. La lectura y el almacenamiento de los archivos OSTF solo no hace ninguna reclamación del perfil de edición.

Dos DAW de conformidad que utilizan el mismo proyecto, selección, versión de herramientas y configuraciones de herramientas efectivas deben proporcionar las entradas equivalentes a la herramienta y realizar cambios musicales equivalentes para la misma propuesta válida. El efecto debe sobrevivir salvando y reabriendo. El anfitrión posee selección, autorización, confirmación y Undo. Las diferencias en la interfaz, el almacenamiento de pista nativa, los identificadores generados y la serializacin se permiten dentro de las reglas de equivalencia a continuación.

```mermaid
flowchart LR
  a["DAW A: Score + selection"] --> input["Same OSTF editing input"]
  b["DAW B: Score + selection"] --> input
  input --> tool["OSTF Tool"]
  tool --> proposal["Same edit proposal"]
  proposal --> ca["DAW A: validate and commit"]
  proposal --> cb["DAW B: validate and commit"]
  ca --> result["Equivalent saved musical edit"]
  cb --> result
```

Para visualizarse en múltiples herramientas abiertas, utilice el [Desarrollo de Project Sync](OSTF_TOOLS_PROJECT_SYNC.md).

<a id="required-operations"></a>
## Operaciones necesarias

Ambos hostes deben soportar el Core 6.0.0 solo y el Core 6.0.0 en OSTFP Manifest 2.0.0. El subset mínimo del proyecto es un paquete de puntuación individual o de puntuación única, con notas marcadas directamente autorizadas en un Clip seleccionado o una gama de armonía seleccionado. Los paquetes de referencia pueden incluir rasgos y notas no relacionados. Un anfitrión puede además soportar documentos de compañero compatibles, tomos activos o salidas de Comp cuando pueda resolver y preservar sus dependencias. Un ingreso no apoyado debe dejar el proyecto intacto y reportar la razón.

| Operation | Target | Entradas y resultados salvados |
|---|---|---|
| `edit-note-velocity` | `note-selection` | Pasar los identificadores de notas seleccionados y sus velocidades actuales de ataque. Utilice JSON null para un valor ausente. Sólo aplique los cambios de velocidad de ataque propuestos, preservando todos los demás valores de nota. |
| `split-notes` | `note-selection` | Pasar los IDs de nota seleccionados y sus rango de puntaje semi-abierto. Convertir devolvió los ataques a las posiciones y duraderas de la nota relacionada con el clip. Conserva el lugar y el estado permitido. Mantenga el ID de nota original en el primer accidente y reserve IDs únicos para los siguientes accidente. Deja notas sin ataques intactos. |
| `edit-scale` | `harmony-range` | Pass Score PPQ, el rango de escritura medio abierto, y los objetos autorizados Chord y Scale intersectan el rango en su orden salvado. Aplique aditivos de escala validados, no superlapping dentro del rango de escritura. No reemplazar ni borrar declaraciones existentes. |

El anfitrión mapeará su selección visible a un documento específico, rastrear, clipar y identificadores de notas directas, o a una gama de armonía. Cuando hay más de una fuente posible, requiere una selección indiscutible. Utilice las etiquetas de la fuente y el PPQ del proyecto. No utilice el tiempo de reproducción, segundos, un canal MIDI de hardware o un número de línea de UI como la dirección de edición. Para las entradas de notas, mantiene la orden de las notas seleccionadas como aparecen en el Clip de fuente; la orden de clic selectivo no cambia la solicitud.

<a id="shared-request-and-edit-transaction"></a>
## Comparte solicitud y edita transacción

1. **Negociación .** Intercambiar los descriptores de operaciones existentes y utilizar la revisión 1 envasado de propuesta común para las operaciones de edición de perfiles. Advertir y ajustar la revisión 1 para este perfil incluso si ambas partes también implementan otras revisións. Requiere la función de host `edit-transaction`. Utilice el existente `revision`, `operation`, `target` y `input` campos y formas de entrada y salida específicas de operación. El contrato es transporte-neutral; el proyecto de VST3 lo mapa a *IToolProposal*. El descubrimiento y el embalaje específicos de transporte permanecen separados. Las antiguas interfaces específicas de herramientas todavía pueden ser apoyadas fuera del camino de perfil común.
2. **Proponer →** vincular la solicitud a la revisión exacta del proyecto y la selección captada. Utilice las mismas configuraciones y la entrada musical para el tamaño de la sonda y la lectura de carga donde el transporte tiene dos llamadas. Una herramienta de conformidad debe devolver la misma propuesta musical para entradas equivalentes en las mismas configuraciones de herramienta efectivas. No debe depender de la marca DAW, el pedido de clic de selección o el estado específico del anfitrión. Una herramienta que utiliza la aleatoria debe controlarla dentro de las configuraciones reproducibles. La herramienta devolve una propuesta al anfitrión, que mantiene autoridad escrita.
3. **Validación .** Verificar la operación y la carga de pago, la propiedad, la selección, los límites y los valores originales. Utilice las reglas operativas existentes, incluidas las verificaciones duplicadas de identificación y conflicto. Rejee revisiones de acero, características necesarias desconocidas, referencias que el anfitrión no puede actualizar de forma segura, y intenta cambiar el material no seleccionado. Nunca aplicar un subsete válido de una propuesta invalida. Una propuesta rechazada o una propuesta que no produzca cambios no crea ningún paso editado o Undo.
4. **Compromiso y Salvación.** Recuerda la frescura inmediatamente antes de publicar una edición atómica. Salva los mismos cambios normalizados en el puntuación de núcleo actual. Para OSTFP, actualiza la identidad del Manifest Score y todos los vínculos apoyados afectados en el mismo compromiso, manteniendo los bytes de miembro no tocados. Reapertura al mismo resultado musical sin solicitar una nueva propuesta. Si la persistencia falló, deja intactos el proyecto salvado original.
5. **y en.** Un Undo reverte toda la edición aceptada, incluidas sus vinculaciones afectadas, al estado salvado anterior. Redo, si está disponible, restaura la edición comprometida sin una nueva propuesta de herramientas. La cancelación, las propuestas invalidas y las solicitudes de estantería dejan intactos los datos y la historia de Undo.

<a id="using-the-sdk-from-a-daw"></a>
### Usando el SDK de un DAW

Utilice la selección de DAW para construir la entrada, luego utilice el codificador de solicitud común del SDK. Transmitir la respuesta de la herramienta al escritor de Cuervo o OSTFP desbloqueado. El DAW comete el candidato resultante contra la revisión del proyecto capturado y lo conecta a Undo. La misma secuencia se aplica a un DAW con un modelo de pista interna diferente.

| Objetivo | Título / JavaScript | Python |
|---|---|---|
| El código de la solicitud negociada | `encodeDraftToolProposalRequest` | `encode_draft_tool_proposal_request` |
| Aplicar una propuesta de velocidad | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| Aplicar una propuesta dividida | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| Aplicar una propuesta de escala | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

Los autores tienen sus restricciones de entrada documentadas. Ver el [Título: SDK API](../../sdk/API_REFERENCE.md).

Si un DAW edita notas sustituyendo un clip nativo, el host debe conservar dentro de la transacción todas las referencias dependientes y las identidades existentes de la partitura. Si no puede establecer que la sustitución sea segura, debe usar una ruta que conserve las dependencias o rechazar la propuesta antes de escribir. Comprueba otra vez el destino y sus dependencias en el límite de la transacción. El ID del clip nativo y su inventario de dependencias forman parte del estado del host.

<a id="vst3-proposal-results-and-host-persistence"></a>
### Resultados de la propuesta VST3 y persistencia host

Para la interfaz de propuesta común VST3, sólo un declive durante la consulta de tamaño significa no una propuesta. Una consulta de interfaz fallida, una copia fallida después de una consulta de tamaño exitosa, o una longitud copiada diferente es un fracaso de transporte. Un anfitrión debe dejar el proyecto inalterado en todos estos casos. No debe retirar la misma edición a través de una interfaz de operación heredada después de que las llamadas comunes declinen o fallen.

Un alojador que utilice almacenamiento de proyecto comparado debe comparar y reemplazar la revisión esperada de forma atómica. Puede colocar el archivo editado completo primero. Undo debe comparar contra la revisión comprometida antes de restaurar el proyecto anterior; no debe sobreescribir una edición más nueva. Un fracaso de comparación y reemplazo deja la revisión actual intacta.

El adaptador OSTFP incrustado ofrece una declaración opcional en borrador para el anfitrión que comprueba la revisión nativa esperada dentro de la misma transacción serializada que guarda la edición musical y el archivo vinculado. Declare la capacidad para la ruta del DAW que realiza esa comparación. La vista previa que exige esta capacidad conserva el requisito hasta Apply, donde el adaptador verifica la declaración vigente y pasa la revisión esperada a la transacción nativa. Una revisión obsoleta hace que se rechace toda la edición antes de modificar el proyecto. El siguiente ejemplo recoge el nombre de la capacidad local, los diagnósticos y la evidencia registrada del anfitrión. [ejemplo de edición incrustada con control de revisión](../../docs/SDK_ADOPTION.md#require-a-revision-check-inside-native-apply) .

<a id="what-must-match-across-daws"></a>
## Lo que debe coincidir en los DAWs

Compare el contenido básico después de iniciar y después de reabrir. Los mismos IDs existentes estábles deben identificar los mismos Notas, con las mismas posiciones, longitudes, plazas, velocidades y estados activados después de la edición. Las adiciones de escala deben conservar las mismas IDs, límites, tonos y intervalos. Los identificadores de notas recientemente asignados pueden diferir entre los anfitriones si hay un mapeo uno a uno que conserva cada referencia y el ID original en el primer golpe. Compare datos musicales no relacionados y verifica la preservación de los miembros del paquete no tocado. La compresión ZIP, el espacio blanco JSON y el comportamiento de UI están fuera de esta comparación. El resultado es un equivalente redigido; la reproducción de audio depende del instrumento y el entorno de rendimiento.

El [Figura de velocidad](../../../../../sdk/fixtures/tool-velocity-core-cases.json) Demostra sustituir 60 con 70 y añadir 50 a una nota sin velocidad anterior. El [Ficción dividida](../../../../../sdk/fixtures/tool-note-split-cases.json) divide una nota en dos columnas con una franja y deja una segunda nota seleccionada inalterada. Utilice las mismas entradas, las configuraciones efectivas y la construcción de herramientas en ambos hosts.

<a id="conformance-and-rollout"></a>
## Conformidad y rollout

Antes de reclamar el perfil, implementar independientemente el límite de alojamiento en dos DAWs o alojamientos de prueba y ejecutar la misma construcción de herramientas con cada operación, tanto los formatos de almacenamiento como el subset requerido. Check commit, reopen, Undo, no-op, revisión de acero, una propuesta conflictiva y ediciones fuera de la selección. Confirmar que no se ofrece ninguna operación incompatible como aplicable. Recordar el alojador, la herramienta, SDK si se utiliza, las versiones aplicables y los resultados de operación. El ejercicio debe verificar los datos de puntuación cambiados en realidad, no sólo la descubrimiento o una llamada de plug-in exitosa.

El [Exercicio de referencia de dos huéspedes](../../examples/sdk/tools-editing/README.md) implemente solicitudes de preparación, validación, compromiso, reabertura y Undo separadamente contra los SDKs JavaScript y Python. Ambos ejecutan el mismo instrumento de prueba sobre el contrato de propuesta de revisión común 1. El orden de miembro y el espacio blanco del objeto JSON no afectan a la equivalencia; el orden de array sigue siendo significativo. Se utiliza una disminución del nivel de transporte cuando una herramienta de escala no tiene aditivos, ya que el contrato de respuesta de escala requiere al menos una adición.

El curso de referencia de Windows también carga un nativo VST3 a través de la propuesta compartida IID. El alojador de JavaScript utiliza un archivo local y el alojador de Python utiliza el almacenamiento SQLite revisado. Ambos verifiquen los mismos resultados musicales guardados y restaurar los bajetas originales con Undo. Las entradas verificadas son solo de puntuación. La integración de DAW en la producción y las dependencias de proyectos más amplias todavía necesitan evidencias independientes. Se conservan las interfaces de herencia y los bajos de proyectos publicados.

<a id="independent-daw-integration-evidence"></a>
### Indicaciones independientes de la integración DAW

Para una reclamación independiente de DAW, ejecuta la referencia en comparación con un adaptador al modelo de proyecto real de DAW, las operaciones persistentes Save and reopen, y el estadio Undo. El adaptador puede automatizar estas operaciones. No debe sustituir el alojador de referencia para dichos pasos. Un curso de referencia-loopback sólo verifica la interfaz de prueba.

Mantenga el proyecto y la herramienta construyendo identidades, las observaciones de solicitud y propuesta, los resultados salvados y reabiertos, y los números de la caja Undo observados. Una comparación de humo pasada se aplica a las operaciones e subsetos de proyectos ejercidos. Ofrece casos separados para propuestas malformadas y fuera de selección, y para cualquier ámbito adicional de dependencia reclamado por la DAW. Ver el [Procedimiento de alojamiento externo](../../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter).

<a id="optional-piano-roll-and-midi-editing-preview"></a>
## Previsualización de edición de piano opcional y MIDI

El [contrato de alambre de rueda de piano](../../examples/sdk/tools-editing/README.md#piano-roll-tools) define cuatro operaciones opcionales sobre el sobre de revisión 1 existente. Descubra el soporte por operación y destino. Los requisitos existentes de Editar Perfil, esquemas Core y esquemas OSTFP conservan sus significados publicados.
