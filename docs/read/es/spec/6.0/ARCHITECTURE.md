<a id="ostf-60-アーキテクチャ案--architecture-proposal"></a>
# Propuesta de arquitectura de OSTF 6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/ARCHITECTURE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/ARCHITECTURE.md) [![Español](../../../../images/nav/lang-es.svg)](ARCHITECTURE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/ARCHITECTURE.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/ARCHITECTURE.md)



**Status: propuesta de trabajo · No se emite ningún esquema nativo 6.0 por este iniciador**

<a id="1-日本語概要"></a>
## 1 Resumen de Japón

5.4 Los esquemas actuales 19 se fijan individualmente como objeto de herencia. El desarrollo de 6.0 divide el formato de archivo, el modelo interno de SDK, los motores de audio y generación reales y las autorizaciones operativas de la aplicación. El primer SDK trata los datos existentes de 5.4 para determinar si la implementación necesita un nuevo formato de almacenamiento de 6.0.

Esta organización no permite transferir información musical de forma indebida a otro propietario. Las reglas que dependen de las relaciones de propiedad, referencia, tiempo y hash de Core, Production y Companion serán tratadas como las versiones originales.

<a id="2-layers-and-responsibility"></a>
## 2 . Las capas y la responsabilidad

| Capa | Responsabilidad | Trabajo inicial | Explicar límites |
|---|---|---|---|
| Fuente y registro normativo | Identidad familiar/versión exacta, semántica, dependencias y registros de cambio | Indice todos los 19 esquemas actuales y textos normativos adoptados | Una versión planificada no es una versión de documento nativo aceptada |
| Bytes y paquetes I/O | Bytes originales, identidad de recursos inmutable, acceso ZIP/membro limitado | 5.4 `.ostf` y OSTFP 1.4 lectura/reservación | Parsing no desencadenará redes, plugins, modelos o playback |
| Adaptadores semánticos | ID/referencia/tempo/reglas de propiedad para las familias precisas apoyadas | Resolución básica, clara y limitada Producción/compañía | El contenido requerido no soportado permanece visible y conservado |
| Proyecto / Modelo de edición | Vista del proyecto congelada, ediciones de proyecto separadamente propiedad y resultado atómico coherente | Una edición limitada después de la lectura/reserva dependible | Los objetos de conveniencia interna no se convierten silenciosamente en un nuevo formato de cable |
| Operaciones opcionales | Conversión de Lite, interpretación de la expresión, intercambio, adaptadores de generación, ejecución de DSP | Añadir una acción declarada en un momento | La entrada, el plan, el resultado y la observación medida permanecen registros diferentes |
| Integración Host | Autoridad del usuario/proyecto, política de almacenamiento, entorno de ejecución, UI, reproducción y disponibilidad de modelo/plugin | Requisitos de host limitados y independientes | Un documento inmediato o de capacidad no puede ser fabricado por autoridad |

Una implementación puede utilizar cualquier estructura de clase interna. Los mismos significados observables, los datos de versión y las categorías de error deben sobrevivir a ambos vínculos lingüísticos. El contrato de base SDK es conceptual en lugar de un ABI fijo.

<a id="3-nineteen-current-schema-families"></a>
## 3 . 19 Familias actuales de esquema

Las siguientes líneas describen los significados de fuente conservados y el proyecto de trabajo 6.0. Ellos son **No se responden las reclamaciones de SDK**. Las URL de esquema conservan su significado identificador; la resolución local no implica que cada URL sea alojado públicamente. Los enlaces se vuelven disponibles después de la base bootstrap.

| # | Familia actual | Versión Baseline | Esquema de fuente exacta | Significado conservado | 6.0 Tratamiento de desarrollo |
|---:|---|---|---|---|---|
| 1 | Puntuación Core | `5.4.0` | [ostf-5.4.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-5.4.0.schema.json) | Timeline de fuente, armonía, MIDI/notes, letras/Voices, entidades estables y propiedad existente de la extensión. | Mantener los propietarios/horarios existentes. Decidir un nuevo discriminador sólo después de que se especifique un cambio nativo real. |
| 2 | Sesión de producción | `0.7.0` | [Sesión de producción de ostf-0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-production-session-0.7.schema.json) | Los activos de fuente de audio, las regiones, el itinerario, los dispositivos, la automatización, las tomas/compas y la selección de renderes nativos/portables. | Preserva la orden del dispositivo y un render seleccionado. No hay motor automático ni implementación de la interfaz de audio. |
| 3 | Sesión distribuida | `0.7` | [OSTF-Distribuido-sesión 0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-distributed-session-0.7.schema.json) | Autoridad de sesión, revisiones, compromisos de desempeño y semánticos establecidos por mensaje/estado. | Los adaptadores de transporte y SDK no pueden sustituir a la autoridad de sesión. La nueva versión distribuida permanece indestructible. |
| 4 | El Manifiesto de OSTFP | `1.4.0` | [Página de la etiqueta 1.4.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-package-manifest-1.4.schema.json) | Combinaciones familiares precisas, papeles de documento nativo, bajetas de miembro y vinculaciones de recursos. | Mantenga estrictas reglas de miembro / camino / vinculación de ZIP nativo para 5.4. Decide cualquier nueva combinación explícitamente. |
| 5 | Plugin Contexto | `1.4.0` | [OSTF-PLUGIN-CONTEX 1.4.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-plugin-context-1.4.schema.json) | Contexto de plugins y permitientes de mutación heredados. | No ampliar el permiso de mutación a través de una nueva operación SDK genérica. |
| 6 | Primitivas comunes | `1.0.0` | [ostf-common-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-common-1.0.schema.json) | Tipos compartidos, identificadores estables y dominios EntityRef son el núcleo/modelo/notación/producción/audio. | Este es un recurso de esquema, no un documento de perfil nativo; no añade discriminadores de raíz. |
| 7 | Modelo musical | `1.0.0` | [OSTF-músico-modelo-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-model-1.0.schema.json) | Entidades musicales independientes y relaciones con sus propietarios de núcleo. | Preserva la ubicación incorporada actual; no duplicar los propietarios de notas autorizados. |
| 8 | Notación | `1.0.0` | [Noticias de la lista 1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-notation-1.0.schema.json) | tiempo de notación racional, voces, relaciones escritas / sonidas y enlaces a la música interpretada. | No reduce la notación a los tics MIDI o reclame gravar/OMR de pars. |
| 9 | Intercambio | `1.0.0` | [Título de la etiqueta 1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-interchange-1.0.schema.json) | Conversión de origen, mapas y pérdidas declaradas entre representaciones exactas. | Utilice las estructuras de informes existentes antes de proponer nuevos metadatos de migración. |
| 10 | Modelo de audio | `1.0.0` | [Modelo de audio 1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-audio-model-1.0.schema.json) | Representaciones de audio, objetos acústicos y semánticas no destructivas. | Plan de almacenamiento separado, edición ejecutable, aislamiento de fuentes y renderización real. |
| 11 | Tracciones especiales | `1.0.0` | [Páginas de la categoría: OSTF-Special-Tracks 1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-special-tracks-1.0.schema.json) | Lyric, vocal y chorus traces referencias a los propietarios canónicos de lyric/Voice. | Conserva la propiedad canónica y las proyecciones explícitas de 4.x; no duplicar la autoridad lírica. |
| 12 | Música Generativa | `1.1.0` | [Música de la generación 1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generative-music-1.1.schema.json) | Solicitudes congeladas, capacidades/oferta, contextos completos, candidatos, evaluaciones y historia de adopción. | Incluye Expresión/DSP en cierre de música activa; conservar la solicitud original y las identidades de historia. |
| 13 | Intercambio de generación | `1.1.0` | [Cambios de generación 1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generation-exchange-1.1.schema.json) | Cambios de empleo de diez operaciones con documentos de solicitud/proyecto exactos, estados terminales y reglas de cancelación. | Un cliente de transporte no es un modelo. La publicación de los candidatos permanece distinta de la adopción. |
| 14 | expresión musical | `1.0.0` | [OSTF-MUSICAL-EXPRESSION-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-expression-1.0.schema.json) | Vocabularios declarados, escalas/unidades, curvas despojadas, propuestas de interpretación y gestión de conflictos. | Preserva la distinción de propuesta/adopción y el significado vocabulario exacto; no hay medida emocional universal. |
| 15 | DSP portátil | `1.0.0` | [ostf-portable-dsp-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-portable-dsp-1.0.schema.json) | Quince primitivos, gráficos de procesamiento tipados, parámetros, reloj/estado/reseto, recursos y semántica numérica. | Los lectores de gráficos y los motores de procesamiento tienen capacidades separadas; el motor de referencia es trabajo posterior. |
| 16 | Reproducibility | `1.0.0` | [OSTF-REPRODUCCIBILIDAD-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-reproducibility-1.0.schema.json) | Descripciones de artefacto/ambiente/proceso, siete tipos independientes de reclamación y observaciones efectivas o no realizadas. | Mantenga las declaraciones, las fiestas y las mediciones esperadas separadas; evite los ciclos de historia/auto-hash. |
| 17 | El perfil de implementación | `1.0.0` | [OSTF-implementación-profil-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-implementation-profile-1.0.schema.json) | Siete módulos primarios, cinco módulos de extensión, ocho acciones independientes, versiones exactas y ofertas coherentes. | Utilice reivindicaciones verazes limitadas; un nombre de esquina o método no implementa una acción. |
| 18 | El OSTF Lite | `1.0.0` | [ostf-lite-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-lite-1.0.schema.json) | Introducción restringida, exacta expansión de núcleo / defectos / IDs / tiempo y pérdida explícita de colapso. | Current Lite se extiende a Core 5.4.0; un objetivo de expansión 6.0 necesita una regla separadamente identificada. |
| 19 | Eficiente intercambio | `1.0.0` | [OSTF-Eficiente de intercambio-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-efficient-exchange-1.0.schema.json) | Treinta operaciones inventario/chunk/fragment/delta/stage/commit protocolo con base de acero y semántica de retrio. | Mantenga los bajos de inventario/propuesta originales y la atomicidad del alojamiento; no trate fragmentos como proyectos completos. |

Los cinco perfiles nativos incorporados (Modelo musical, Notation, Interchange, Modelo de audio y Tracks especiales) conservan a sus propietarios incorporados. Los nombres de familia de su perfil de implementación no añaden una raíz `profile` campo a estos objetos. El común es un recurso de esquema compartido. El distribuido utiliza su exacto existente `OSTF-Distributed-Session-0.7` identificación; no se reescrita en un par de perfiles/versiones generales para su conveniencia.

<a id="4-three-identities-stay-separate"></a>
## 4. Tres identidades permanecen separadas

| Identidad | Lo que identifica | Consecuencia |
|---|---|---|
| Identidad de la entidad | Una nota particular, unidad lírica, clip, toma, declaración de recursos u otra entidad propiedad | Valores iguales o bajetas idénticas no fusionan entidades separadas |
| identidad artística | Documento original exacto, activo, solicitud, inventario o bytes ZIP | Reformar JSON o recomprimir ZIP cambia su identidad de byte |
| identidad del Estado-Music | Propietarios activos completos, identidades de descriptores y cierre de recursos genuinos bajo las reglas nativas de snapshot | Los cambios de expresión/DSP pueden hacer que una solicitud se apague incluso cuando el puntuación no está cambiado. |

Un proyecto completo puede conservar una historia de generación, transferencia y reproducción. Un retrato musical sin historia nativa incluye el Real Score, la Producción opcional, la Expresión activa/DSP y los recursos musicales auténticos, con la historia nativa removida bajo las reglas de proyección existentes. Un fragmento de inspección no es ni un proyecto completo ni un snapshot musical completo.

El SDK debe modelar explícitamente estos puntos de vista. No debe reutilizar un antiguo archivo para un nuevo proyecto equivalente, y no debe tratar la historia-sólo los apendices como cambios musicales donde el contrato nativo los excluye. Las dependencias necesarias desconocidas no pueden ser desviadas para fabricar un snapshot completo.

<a id="5-time-and-value-representation"></a>
## 5 . El tiempo y el valor de la representación

Retain Core integer ticks y PPQ, clip-local versus source-global coordenadas, visitas del plan de rendimiento, notation rational durations y audio sample frames. Las conversiones requieren mapas explícitos y políticas de rotación donde el contrato de fuente permite uno. No normalizes todos los relojes a segundos de punto flotante o una línea global de 4/4 de tiempo.

Mantener unidades y escalas anexadas a valores expresivos y DSP. Una dimensión de intención normalizada no es automáticamente una velocidad, ganancia o medida física. Los plazos MIDI, tuning, acústico F0, la placa de notas y escritos que se muestran requieren una conversión explícita y un alcance. No hay un genérico `pitch` La propiedad se introduce por este starter.

Las declaraciones estructurales de JSON Schema solo quedan una parte del contrato. Los pinos de documento cruzado, el cierre, el alcance, los metadatos de marco y las transiciones de estado requieren la lógica semántica. Un error en una capa no debe ser descuidado como un resultado vacío exitoso en otra.

<a id="6-native-package-preservation"></a>
## 6. Conservación del paquete nativo

Para OSTFP 1.4, mantenga el primer sin compresión `mimetype` Miembro con bajos exactos `application/vnd.ostf-project+zip`Entonces `manifest.json`, con cada carga de pago posterior declarada una vez. Resolver el resultado activo y todos los vínculos de descriptor/resource desde sus caminos reales; los filenames convencionales no son autoridad.

Una operación de conservación mantiene bajos originales no tocados y datos opacos. Una reescritura deliberada crea nuevos bytes y actualiza cada pin nativo afectado. Los archivos de fuente y los nuevos resultados permanecen distinguibles. La semántica desconocida requerida puede impedir una edición completa fiel, incluso si sus bytes pueden ser conservados.

Un futuro cambio en la versión del paquete debe especificar todas las combinaciones familiares nativas, las reglas de los miembros, los roles de recursos y el comportamiento de los ancianos. No se selecciona ninguna nueva versión del paquete.

<a id="7-sdk-api-organization"></a>
## 7. Organización de API SDK

Los 17 puntos de entrada conceptual básico forman cinco grupos de trabajo:

| Grupo | Puntos de entrada | Orden de Ejecución |
|---|---|---|
| Proyecto / Capacidad | `openProject`, `describeCapabilities`, `selectOffer` | Primero, el camino de lectura/reservación limitado, luego las afirmaciones precisas |
| Inventario / Inspección | `makeInventory`, `readBlobRange`, `readFragment` | Después de la gestión exacta de los recursos nativos y la identidad byte |
| Cambiar las transacciones | `makeProposal`, `stageProposal`, `queryTransaction`, `commitProposal`, `discardProposal` | Después de los snapshots coherentes y las reglas de alcance |
| Conversión / Interpretación | `expandLite`, `collapseToLite`, `interpretExpression` | Primero; interpretación de la expresión sólo para los mapas especificados |
| Motores / Evidencias | `renderPortableDsp`, `submitGeneration`, `recordObservation` | Separar módulos opcionales con dependencias reales y registros honestos |

Un paquete TypeScript/Python sólo puede exponer las operaciones que implementa. No generar 17 retorno de éxito. La semántica observable equivalente es el objetivo; no se requiere un método idéntico o una máquina excepcional. Los datos de estado específico vinculante, la cancelación asíntica y el error deben conservar los mismos resultados.

<a id="8-proposed-source-layout"></a>
## 8. Layout de fuente propuesto

El opcional [Proyecto de herramientas de OSTF](OSTF_TOOLS_DRAFT.ja.md) utiliza las capacidades de negociación y cambio de límites de transacciones anteriormente. Su primer vínculo es la descubrimiento de componentes VST3. La adopción y el cumplimiento de archivos de host pueden avanzar independientemente.

Uso `spec/6.0/` para las decisiones autorizadas y el nuevo texto, `registry/` para el desarrollo de metadatos, `sdk/` para las implementaciones lingüísticas, y `reference/ostf-5.4.0/` Sólo para la extracción de base generada. Mantener los ensayos/exemplos vinculados a su versión de fuente declarada. No edite los archivos de base generados para corregir un error SDK.

Las versiones de paquetes independientes permiten la extracción posterior de SDK en un repositorio separado. Nada en esta arquitectura requiere un nuevo repositorio remoto, una cuenta separada, un IDE específico o una reescritura de cualquier aplicación consumida.

<a id="9-first-architecture-decision-checkpoint"></a>
## 9. Primer punto de verificación de decisiones arquitectónicas

Después de que existe la primera capa de lectura/reserva/editar soportada 5.4, se registran ambigüedades concretas o limitaciones representativas en [DECISIONS.md](DECISIONS.md). Para cada cambio de cable propuesto, identifique a los propietarios afectados, los significados antiguos/nuevos exactos, la dirección de conversión, los datos que no se pueden representar, los recursos requeridos y el ejemplo más pequeño útil.

Una carpeta de fuente renombrada o reorganizada no es suficiente para demostrar que el formato nativo debe cambiar. Si todas las mejoras necesarias son de implementación-solo, mantener el almacenamiento 5.4 válido y grabar esa conclusión explícitamente mientras se continúa el programa de desarrollo 6.0.

<a id="10-baseline-sources"></a>
## 10 . Fuentes de base

- [5.4 Especificaciones maestras](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SPECIFICATION.md)
- [Contrato de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [Pacto y migración](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [Conformance](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/CONFORMANCE.md)
- [Plano de lectura máquina](../../../../../registry/specification-plan.json)
