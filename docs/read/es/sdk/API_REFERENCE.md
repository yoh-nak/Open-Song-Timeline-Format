<a id="ostf-sdk-api-reference"></a>
# Contratos de las operaciones del SDK

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/API_REFERENCE.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/API_REFERENCE.md) [![Español](../../../images/nav/lang-es.svg)](API_REFERENCE.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/API_REFERENCE.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/API_REFERENCE.md)



[Mapa de Ecosistemas y áreas de API](../../../OVERVIEW.es.md)

<a id="manage-a-shared-ai-connection"></a>
## Gestionar una conexión de IA compartida

Uso `AiConnectionManager` en el proceso de control de confianza de un DAW, un anfitrión de plugins o una aplicación auxiliar. Un gestor puede servir a varios llamadores, cada uno con su permiso. Primero obtén el consentimiento y negocia las capacidades. El adaptador gestiona la autenticación, la red o la ejecución local y la validación de mensajes y artefactos de Generation Exchange.

| Method | Entradas obligatorias y resultado |
| --- | --- |
| `connect` | Cliente, proveedor, punto de acceso, titular, alcance, operaciones, límite de bytes, caducidad en milisegundos Unix y adaptador autorizados. Devuelve un ID local de conexión nuevo sin enviar música. |
| `submit` | El llamador, la conexión activa, el ID de solicitud, el ID de alcance, la operación aprobada y el [copia inmutable de los bytes](#byte-and-identity-apis). Devuelve el ID de solicitud, el ID de trabajo, la secuencia y el estado del proveedor. Solo se pueden enviar bytes aprobados para este alcance y destino. |
| `disconnect` | El llamador propietario y el ID de conexión. Revoca la conexión local y sus respuestas pendientes. Los trabajos pueden continuar en el proveedor. |
| `status` | El llamador propietario, una conexión activa y autorizada al proveedor y alcance originales, y el ID de solicitud. El adaptador busca el trabajo existente con su ID cuando se conoce. No vuelve a enviar la solicitud. |
| `cancel` | Las mismas entradas de identidad que en `status`, además de un adaptador que admita cancelación. El estado `cancelled` confirma la cancelación. Los demás estados no la confirman. |

Las funciones del proveedor son asíncronas. Los campos de entrada de TypeScript/JavaScript son `clientId`, `providerId`, `endpointId`, `principalId`, `scopeId`, `operations`, `maxBytes` y `expiresAtMs`. Python usa los campos equivalentes en snake_case. `submit(request)` recibe los campos y bytes ya aprobados. Las funciones opcionales `status(requestId, knownJobId)` y `cancel(requestId, knownJobId)` solo actúan sobre trabajos existentes. Los adaptadores validan la identidad del mensaje, los permisos y los errores antes de devolver un estado normalizado. Si no pueden localizar una solicitud sin ID de trabajo, devuelven un fallo sin volver a enviarla.

Las instantáneas del trabajo pueden incluir el campo booleano `cancellationRequested` / `cancellation_requested`. El adaptador de Generation Exchange devuelve el valor registrado por el proveedor. Si es true, el proveedor registró la solicitud. Usa el estado `cancelled` para mostrar la cancelación confirmada. Los adaptadores que no disponen de esta información pueden omitir el campo. Si se pierde la respuesta de cancelación, vuelve a conectarte con una autorización nueva y llama a `status` para recuperar el valor registrado sin emitir otra solicitud de cancelación. [Ejemplo de pérdida de la respuesta de cancelación](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

La aplicación aporta las identidades autenticadas y conserva el gestor dentro de su proceso de confianza. El ID de alcance representa la instancia de proyecto y los datos autorizados que define la aplicación. El gestor comprueba la identidad y el límite de bytes. La aplicación prepara los datos acotados y solicita aprobación. Las respuestas antiguas, ajenas, caducadas o incompatibles se rechazan con `SDK.STALE_ARTIFACT`; los envíos duplicados devuelven `SDK.IDEMPOTENCY_CONFLICT`; las operaciones que el adaptador no ofrece devuelven `SDK.UNSUPPORTED_FORMAT`. Las solicitudes y respuestas inválidas devuelven `SDK.INVALID_ARGUMENT` o `SDK.INVALID_STRUCTURE`. El estado y el registro de consultas permanecen en memoria mientras vive el gestor. Los datos de candidatos, la recuperación persistente y la autenticación se resuelven en las integraciones correspondientes. [Borrador y diagrama](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram) · [Ejemplos con proveedor simulado](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="bind-an-ai-connection-to-generation-exchange"></a>
### Vincular una conexión de IA a Generation Exchange

Uso `createGenerationExchangeAiAdapter` / `create_generation_exchange_ai_adapter` para conectar un Submit 1.1 inspeccionado y un alcance autorizado con el gestor de IA. Proporciona una [vinculación de Submit inspeccionada](#generation-exchange-11-project-artifacts), el tamaño máximo del mensaje, una función asíncrona vinculada a la conexión autenticada y un generador de IDs nuevos. El alcance y los bytes aprobados deben coincidir con el Submit inspeccionado. El gestor recibe el mensaje Submit completo. La operación figura en el permiso negociado.

El adaptador envía el mensaje una vez y verifica que el Submission, el estado y la cancelación corresponden al hash y al ID de trabajo correctos. Conserva el mismo adaptador para consultar el trabajo tras reconectar. La cancelación puede quedar pendiente hasta que el estado indique `cancelled`. Si se deniega la cancelación, devuelve `SDK.INVALID_ARGUMENT` y un diagnóstico válido sin vista del trabajo devuelve `SDK.UNRESOLVED_RESOURCE`. Una respuesta que no coincide devuelve `SDK.STALE_ARTIFACT`.

Si se intentó el Submit y falta la confirmación local, la función opcional `recoverSubmission` / `recover_submission` recibe el Submit original durante `status`. Devuelve el Submission guardado o reconstruido, o un resultado vacío si no hay coincidencia. Usa `readGenerationProviderSubmission` / `read_generation_provider_submission` en el proveedor para leer la vista duradera como un Submission reproducido, asociado al solicitante autenticado y a los bytes exactos de Submit. Solo lee el punto de control. El cliente coteja el recibo con el mensaje original e identifica el trabajo antes de permitir consultas o cancelaciones. Si no coincide, devuelve `SDK.UNRESOLVED_RESOURCE`. Mantén la recuperación fuera de la ruta normal de Submit para evitar crear trabajos.

La aplicación o el proveedor se encargan de autenticar al proveedor, preparar el OSTFP aprobado, publicar candidatos y recuperar el estado tras reiniciar el cliente. [Proveedores de referencia ejecutables](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="resume-an-ai-job-after-restarting-the-client"></a>
### Reanudar un trabajo de IA tras reiniciar el cliente

Pasa la función asíncrona opcional `recordAttempt` / `record_attempt` a `submit` para trabajos que deban sobrevivir a un reinicio. Guarda el registro de forma condicional antes de devolver true. Usa el ID de cliente y el ID de solicitud como clave única. Si devuelve false o produce un error, no se envía la solicitud. El registro incluye la ruta, el alcance, la operación y la identidad exacta de los datos. Se excluyen las credenciales, los IDs de conexión y la música.

Tras reiniciar, obtén una autorización nueva para la misma ruta y recupera los bytes originales aprobados. Llama a `resume` con la solicitud y el registro de confianza. El adaptador debe permitir la recuperación de solo lectura. Si cambia el alcance, el titular o los datos, la solicitud se rechaza. Si no se encuentra, déjala pendiente para revisión. Vuelve a consultar con `status`. No crees un segundo trabajo automáticamente.

La aplicación se encarga del almacenamiento duradero y de confianza, de obtener una autorización nueva y de conservar los bytes aprobados. Usa el registro en cada envío que deba resistir reintentos entre procesos. [Ejemplo de reinicio](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

En la ruta de recuperación del proveedor, identifica al solicitante a partir de la autorización autenticada. Pasa `authorize` a la consulta del proveedor para comprobar la autorización antes de leer el almacenamiento y antes de devolver el resultado. La función de TypeScript/JavaScript puede ser asíncrona. En Python es síncrona y se pasa por nombre. La consulta continúa solo si devuelve true. Si la autorización caduca o se revoca, se devuelve `SDK.STALE_ARTIFACT`. El transporte debe verificar el ámbito permitido y volver a comprobar la autorización justo antes de enviar la confirmación. [Ejemplo de recuperación autenticada](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="generate-four-bars-of-harmony-offline"></a>
## Generar cuatro compases de armonía sin conexión

`generateHarmony` y `generate_harmony` reciben los bytes de un Core 6.0.0 independiente, un ID de solicitud de hasta 120 caracteres, un Source Tick en un límite de compás, una tónica escrita y un límite de bytes. La solicitud puede proteger hasta 128 intervalos. Cada acorde ocupa un compás de una selección de cuatro compases completos dentro de un mismo tramo en 3/4, 4/4 o 6/8. Ejecuta cualquiera de los ejemplos de Harmony sin conexión con `--waltz` para mostrar 2880 Source Ticks por acorde a 960 PPQ. La receta predeterminada propone C, F, G y C en do mayor. Un HarmonyProvider opcional recibe tonalidad, PPQ, intervalo e identidad de entrada, y devuelve cuatro grados diatónicos y la identidad de su motor.

Con una introducción en 4/4 a 480 PPQ y una declaración de 6/8 en el tick 1920, `--mixed-meter` coloca los cuatro acordes en 1920, 3360, 4800 y 6240. El siguiente compás puede comenzar en el extremo final excluido, el tick 7680. Los cambios previos hasta el inicio seleccionado deben caer en límites de compás completos. El proveedor recibe 6/8 y 1440 ticks por compás. Al aplicar la propuesta se conservan todas las declaraciones de tempo y compás.

El ejemplo `--six-eight` guarda un compás fijo de 6/8. Cada acorde ocupa seis corcheas, es decir, 2880 Source Ticks a 960 PPQ.

El SDK pasa al HarmonyProvider el `meter` fijo (`"3/4"`, `"4/4"` o `"6/8"`). A 960 PPQ distingue un vals de 3/4 de un compás de 6/8 aunque ambos midan 2880 ticks. Los candidatos antiguos pueden omitir `meter`. Si lo incluyen, debe coincidir con la fuente al materializar.

`materializeHarmonyCandidate` y `materialize_harmony_candidate` vuelven a comprobar la entrada exacta y la solicitud autorizada, y devuelven la nueva partitura, los bytes originales, la inspección y el candidato verificado. Solo cambia `harmony.chords`. Los intervalos protegidos, acordes existentes en el intervalo, tonalidad o compás inválidos, ID duplicados, entrada obsoleta y `generation` o `extensions` sin revisar impiden la materialización. El llamador publica el archivo. El ejemplo empaqueta el Core con `packageScore` o `package_score` y lo reabre.

![Cuatro acordes en do mayor entre los Source Tick 0 y 15360 a 960 PPQ.](../../../images/workshop/es/offline-harmony.svg)

[JavaScript](../../../../examples/sdk/offline-harmony.mjs) · [Python](../../../../examples/sdk/offline-harmony.py)

El campo opcional `ending` acepta `tonic` (I), `dominant` (V) o `plagal` (IV–I, o iv–i en menor natural). El proveedor integrado da C–Am–F–C en do mayor y Am–F–Dm–Am en la menor natural con `--plagal-ending`. El SDK comprueba los grados al generar y materializar con cualquier proveedor. Un conflicto devuelve `SDK.INVALID_STRUCTURE`. Si omites la opción, la receta integrada devuelve C–F–G–C en do mayor y un proveedor personalizado puede terminar en cualquier grado diatónico.

Usa un entero de 0 a 4294967295 en `seed` para elegir una receta repetible para la cadencia solicitada. En do mayor, `--plagal-ending --seed 4` da C–Dm–F–C. Las recetas integradas con semilla usan la versión de motor `2`. El SDK pasa la semilla a proveedores personalizados y la comprueba al preparar la adopción. Los acordes se guardan en campos Core existentes.

| Solicitud | Progresión integrada en do mayor | Uso |
| --- | --- | --- |
| `ending: "tonic"` | C · F · G · C | Cerrar la frase |
| `ending: "dominant"` | C · Am · Dm · G | Enlazar la frase siguiente |

Añade `--dominant-ending` para ver una progresión cuyo último acorde conduce a C y las posiciones en Source Tick.

Usa `mode: "minor"` para menor natural o `mode: "harmonic-minor"` para elevar el séptimo grado. Ambos usan la tónica escrita y conservan la tonalidad menor existente. Una Harmony Scale que se solape debe tener los intervalos elegidos. `--minor --dominant-ending` da Am–F–Bdim–Em y `--harmonic-minor --dominant-ending` da Am–F–Bdim–E.

Para aplicar un candidato aprobado a un OSTFP 2.0 con Core 6.0, pasa los bytes, SHA-256 y longitud del ZIP, la solicitud, el candidato y los límites a `materializeOstfpHarmonyCandidate` o `materialize_ostfp_harmony_candidate`. El SDK comprueba identidades de ZIP y partitura, actualiza los hashes de la partitura y el Manifest y la referencia en una Production Session compatible. Conserva los bytes adjuntos. La entrada obsoleta devuelve `SDK.STALE_ARTIFACT`. Audio Model activo o un documento que requiera revisión devuelve `SDK.UNSUPPORTED_FORMAT`. El host puede revisar el `ByteSequence` antes de guardar.

```mermaid
flowchart LR
    ZIP["Original OSTFP SHA-256 + byte length"] --> Score["Update harmony.chords"]
    Candidate["Candidate with source Core identity"] --> Score
    Score --> Pins["Refresh Production and Manifest hashes"]
    Pins --> New["New OSTFP bytes · same attachments"]
```

Ejecuta cualquiera de los ejemplos con `--existing-project` para usar el [proyecto con rutas](../../../../examples/sdk/harmony-routing.ostfp).

<a id="generate-a-melody-in-an-existing-clip"></a>
## Generar una melodía en un clip existente

Usa `generateMelody` o `generate_melody` con bytes Core 6.0, IDs de pista melódica y clip vacío, Source Tick alineado a compás, raíz MIDI y límite en bytes. Una tríada estructurada debe cubrir todo el compás de 3/4, 4/4 o 6/8. El proveedor integrado toca raíz, tercera y quinta en negras, y repite la tercera en 4/4. Uno personalizado devuelve un índice de `chordPitches` por pulso. En 3/4, el contexto indica `beatsPerBar: 3` (`beats_per_bar` en Python). Usa `--waltz` en cualquiera de los ejemplos independientes.

Con `--six-eight`, toca raíz y quinta en dos negras con puntillo. El PPQ debe ser par. Un proveedor personalizado recibe `meter: "6/8"`, `beatsPerBar: 2` y `beatTicks` (`beats_per_bar` y `beat_ticks` en Python), y devuelve dos índices de altura.

`materializeMelodyCandidate` o `materialize_melody_candidate` comprueba la entrada exacta, el clip, el candidato y los intervalos protegidos. Devuelve un Core separado y solo añade entradas al `notes` elegido. Un Core obsoleto devuelve `SDK.STALE_ARTIFACT`. Un clip ocupado o incompatible, o que requiera revisión, devuelve `SDK.UNSUPPORTED_FORMAT`. Los ejemplos reabren las notas con el reloj Source.

[JavaScript](../../../../examples/sdk/offline-melody.mjs) · [Python](../../../../examples/sdk/offline-melody.py) · [Diagrama de entrada y tiempo](../../../MUSIC_GENERATION_ENGINE.es.md#first-melody-generator)

Abre `melody-routing.ostfp` y genera un candidato desde su Core. Pasa identidad exacta del ZIP, límites, solicitud y candidato a `materializeOstfpMelodyCandidate` o `materialize_ostfp_melody_candidate`. Reabre el ZIP antes de guardar. El SDK comprueba ambas identidades, actualiza la referencia de partitura en Production Session con solo ruteo y los hashes del Manifest, y conserva los bytes adjuntos. Expression, DSP, Audio Model y el estado de plug-ins requieren revisión aparte. Usa `--existing-project`. [Ejemplo OSTFP](../../../../examples/sdk/melody-routing.ostfp)

<a id="generate-a-bass-phrase-in-an-existing-clip"></a>
## Generar una frase de bajo en un clip existente

Usa `generateBass` o `generate_bass` con un Core 6.0, un clip melódico vacío, un Source Tick al principio de un compás de 3/4, 4/4 o 6/8 y la raíz MIDI. El proveedor integrado toca dos pulsos de raíz y uno de quinta; en 4/4 añade otro de raíz. En 3/4 usa `beatsPerBar: 3` (`beats_per_bar` en Python) y espera dos índices. Un proveedor propio elige raíz o quinta en cada hueco. `materializeBassCandidate` o `materialize_bass_candidate` valida los bytes y el candidato, y devuelve un Core separado. Solo cambia `notes`. Los errores por obsolescencia, protección o solapamiento son los de Melody.

Con `--six-eight`, toca raíz y quinta en dos negras con puntillo. El PPQ debe ser par. Un proveedor propio recibe `meter`, `beatsPerBar: 2` y `beatTicks` (`beats_per_bar` y `beat_ticks` en Python).

[JavaScript](../../../../examples/sdk/offline-bass.mjs) · [Python](../../../../examples/sdk/offline-bass.py) · [Entrada y tiempo del bajo](../../../MUSIC_GENERATION_ENGINE.es.md#first-bass-generator)

<a id="generate-a-drum-pattern-in-an-existing-clip"></a>
## Generar un patrón de batería en un clip existente

Usa `generateRhythm` o `generate_rhythm` con Core 6.0 independiente, IDs de pista de batería y clip vacío, `kitId` asignado, tres ID de Sound Slot distintos y el Source Tick inicial de un compás de 3/4, 4/4 o 6/8. El PPQ es múltiplo de cuatro. El proveedor integrado genera un contratiempo y charles cerrado en corcheas. Un proveedor propio elige pares distintos de paso de corchea e índice de ranura (0–2). En 3/4, `beatsPerBar: 3` (`beats_per_bar` en Python), pasos 0–5 y hasta 18 golpes. En 4/4, pasos 0–7 y hasta 24 golpes. El resultado usa `soundSlotId`. `materializeRhythmCandidate` o `materialize_rhythm_candidate` valida los bytes, kit, ámbito y candidato, y devuelve un Core separado.

En 6/8 fijo, el bombo va en el paso 0, la caja en el 3 y el charles cerrado en los seis pasos. El proveedor recibe `meter: "6/8"` y usa 0–5. Ejecuta el ejemplo con `--six-eight`.

[JavaScript](../../../../examples/sdk/offline-rhythm.mjs) · [Python](../../../../examples/sdk/offline-rhythm.py) · [Rejilla y entrada rítmica](../../../MUSIC_GENERATION_ENGINE.es.md#first-rhythm-generator)

<a id="generate-and-apply-one-three-part-phrase"></a>
## Generar y aplicar una frase de tres partes

Importe las funciones de generación y materialización desde `ostf-sdk-development/generation` o `ostf_sdk.generation`. El ejemplo usa Core para leer las notas resultantes.

Usa `generatePhrase` o `generate_phrase` con tres solicitudes en pistas distintas del mismo compás de 3/4, 4/4 o 6/8. `--waltz` relee tres notas de melodía, dos de bajo y nueve golpes. Cada parte tiene su ID y puede usar un proveedor Melody, Bass o Rhythm propio. El candidato vincula las tres al mismo Core original. `materializePhraseCandidate` o `materialize_phrase_candidate` verifica las tres antes de devolver un Core separado. Una entrada obsoleta, una parte rechazada o el exceso de bytes detiene toda la edición.

Los ejemplos independientes `--six-eight` y `--mixed-meter` releen dos notas de melodía, dos de bajo y ocho golpes de batería cada uno. El PPQ debe ser múltiplo de cuatro. Con `--mixed-meter`, las tres partes comienzan en el Source Tick 1920 en un compás de 6/8 tras una introducción en 4/4. La selección debe comenzar al inicio de un compás según el compás activo. Puede haber un cambio justo en el límite final excluido, el tick 3360 en este ejemplo.

Usa `--existing-project` para aplicar el candidato a `phrase-routing.ostfp`. Pasa identidad del ZIP original, límites, solicitud y candidato a `materializeOstfpPhraseCandidate` o `materialize_ostfp_phrase_candidate`. El SDK comprueba Core y ZIP, actualiza los hashes de Production y Manifest y devuelve un ZIP separado. Conserva tres rutas del mezclador y el adjunto. Audio Model, Expression, DSP y el estado de plug-ins requieren revisión aparte. [Ejemplo OSTFP](../../../../examples/sdk/phrase-routing.ostfp)

Usa `--waltz --existing-project` para probar el proyecto de 3/4 con rutas. Ambos SDK reabrieron el mismo proyecto de 6219 bytes, con las tres rutas al máster y el adjunto conservados. [Proyecto de 3/4 con rutas](../../../../examples/sdk/phrase-routing-waltz.ostfp)

[JavaScript](../../../../examples/sdk/offline-phrase.mjs) · [Python](../../../../examples/sdk/offline-phrase.py) · [Entrada y tiempo de la frase](../../../MUSIC_GENERATION_ENGINE.es.md#first-phrase-generator)

<a id="share-an-external-ostf-session"></a>
## Compartir una sesión OSTF externa

Uso `ExternalOstfSession` en el gestor de confianza cuando varias extensiones deben revisar y actualizar un Core externo en un DAW. Asigna a cada participante su propia suscripción y una vista limitada a los datos autorizados. El llamador valida el formato al abrir y proporciona proyecciones y controladores que verifican alcance y destino, y devuelven un artefacto completo. El gestor asigna una instancia única, autoriza a los participantes y notifica invalidaciones o desconexiones.

| API | Entrada y resultado |
| --- | --- |
| Constructor | ID único de instancia, artefacto abierto inmutable, proyector síncrono y escritor opcional vinculado al objeto de almacenamiento. La revisión actual y la guardada empiezan en 1. |
| `join`, `read`, `notice`, `leave` | El gestor asigna el alcance y los controladores de confianza. Rigen los mismos contratos de vistas y avisos de Project Sync. Revocar la suscripción corta el acceso. |
| `apply` | Tras confirmar, pasa la suscripción, la revisión de partida exacta, el ID único de propuesta, la operación y sus bytes acotados. Publica nuevas proyecciones cuando la operación devuelve un artefacto completo modificado. |
| `undo`, `redo`, `exportSnapshot` / `export_snapshot` | Deshacer y rehacer publican nuevas revisiones. Exportar devuelve los bytes exactos y la revisión actual para guardar una copia sin cambiar el destino. |
| `save`, `savedRevision` / `saved_revision` | Guardar envía al escritor los últimos bytes persistidos y el nuevo artefacto. Devuelve true solo tras el reemplazo condicional atómico. Un fallo conserva la base y la revisión guardada. |
| `close` | Cierra la sesión, revoca las suscripciones y elimina el historial de deshacer. Al volver a abrir hace falta otro ID de sesión. |

El estado reside en un proceso. En Python se serializan las llamadas. TypeScript/JavaScript admite operaciones y almacenamiento asíncronos, y bloquea cambios solapados. Mantén la E/S fuera del procesamiento de audio. Una revisión antigua, una suscripción cerrada o un guardado condicional fallido devuelve `SDK.STALE_ARTIFACT`. Repetir un ID de propuesta ya aplicado en la revisión actual devuelve `SDK.IDEMPOTENCY_CONFLICT`. Sin escritor condicional, devuelve `SDK.UNSUPPORTED_FORMAT`. Una operación denegada, sin efecto o sin historial para deshacer devuelve `SDK.INVALID_ARGUMENT`. Para importar o guardar con otro nombre, usa los lectores y escritores existentes. Al cambiar el destino, conserva las rutas de recursos del archivo y los enlaces de OSTFP. [Contrato y diagrama](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [Ejemplos Runnable](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

<a id="reload-a-saved-artifact"></a>
### Recargar un artefacto guardado

Uso `reloadSaved` / `reload_saved` cuando otro gestor haya guardado un nuevo artefacto y la sesión no tenga cambios sin guardar. El gestor lee y valida el artefacto del mismo almacenamiento y lo pasa con la revisión de sesión que comprobó. Si la revisión es obsoleta o no se ha guardado, el SDK devuelve `SDK.STALE_ARTIFACT`. El adaptador se encarga de leer el almacenamiento y de gestionar sus identificadores de revisión.

Si cambió, el artefacto pasa a ser la revisión de trabajo y la guardada. Se publican vistas autorizadas nuevas y se borra el historial anterior de Undo y Redo. En una sesión limpia, los mismos bytes conservan la revisión y el historial. La recarga no escribe en el almacenamiento ni cambia los ID de suscripción. [Diagrama y ejemplo ejecutable](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="discard-local-edits-and-reload"></a>
### Descartar los cambios locales y recargar

Tras confirmar el descarte de la revisión local revisada, usa `discardAndReloadSaved(expectedRevision, artifact)` en TypeScript/JavaScript o `discard_and_reload_saved(expected_revision, artifact)` en Python. Pasa la revisión de proyecto exacta y el artefacto validado del almacenamiento vinculado. Devuelve la revisión guardada resultante y borra Undo y Redo al sustituir el historial de trabajo. Una revisión sin guardar se sustituye incluso si coincide byte por byte. Adopta el token de almacenamiento solo si la operación tiene éxito. Una revisión obsoleta devuelve `SDK.STALE_ARTIFACT`; un argumento que no sea una secuencia de bytes en propiedad devuelve `SDK.INVALID_ARGUMENT`. Un error al crear las vistas conserva la edición local y la revisión guardada. [Diagrama y ejemplo OSTFP](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="replace-a-project-sync-subscription"></a>
### Cambiar una suscripción de Project Sync

Uso `replaceSubscription` / `replace_subscription` cuando cambie el ámbito de lectura autorizado para el participante. Tanto `ProjectSyncHost` y `ExternalOstfSession` reciben el identificador de la suscripción activa y el ámbito nuevo. Devuelven una suscripción nueva y su instantánea actual. El gestor de sesiones también recibe los manejadores de edición recién autorizados. Omítelos para conceder solo lectura.

Tras un cambio de suscripción, descarta la vista del cliente anterior e inicia un cliente nuevo a partir de la instantánea devuelta. La suscripción anterior ya no puede leer, consultar avisos ni aplicar ediciones. Un ámbito desconocido produce `SDK.INVALID_ARGUMENT` y conserva activa la suscripción anterior. Si la suscripción ya terminó, devuelve `SDK.STALE_ARTIFACT`. Para retirar el acceso con independencia del cambio, revoca expresamente la suscripción anterior. Las revisiones actuales y guardadas no cambian al modificar los permisos. [Diagrama y ejemplo](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

Pasa el ámbito como una cadena. Una lista o un objeto provoca el mismo diagnóstico de argumento inválido y conserva los permisos de lectura y edición anteriores.

<a id="read-after-a-project-sync-notice"></a>
### Leer tras un aviso de Project Sync

Un aviso de Project Sync es un objeto con un ID de suscripción no vacío. Un aviso para la suscripción activa también requiere una revisión expresada como un entero seguro positivo. Los argumentos inválidos conservan la vista actual o la lectura pendiente y devuelven `SDK.INVALID_ARGUMENT`. El cliente ignora los avisos de otras suscripciones y todos los que recibe después de desconectarse. [Ejemplo de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

Mientras la lectura está pendiente, llame a `ProjectSyncClient.accept` con la instantánea del host. Python espera un `ProjectSyncSnapshot`. TypeScript admite el objeto correspondiente. Un sobre malformado o una revisión o vista no válida para la lectura pendiente produce `SDK.INVALID_ARGUMENT`  y la lectura pendiente se conserva. Una respuesta para otra suscripción o con una revisión anterior a la requerida devuelve falso. Las respuestas posteriores al fin de la lectura o a la desconexión también devuelven falso.

<a id="send-two-channels-to-one-bus"></a>
## Enviar dos canales al mismo bus

La melodía y la grabación tienen un envío al mismo bus paralelo. Usa un ID único en todo el mezclador, también para envíos desactivados. El informe indica la entrada repetida con duplicate-send-id.

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## Situar un límite de audio con el tempo guardado

Para alinear la onda con la versión guardada, pasa los bytes originales de Core a ostfElapsedSourceSampleFrames. A 480 ticks por negra, 120,1 BPM y 44 100 Hz, el primer tick dura exactamente 55125/1201 fotogramas de audio. En Rust, elapsed_sample_frames da la misma fracción. Si el editor C++ ya cambió el tempo en memoria, usa ostfElapsedSampleFrames con ese resumen para medir el valor editado.

En Core 5.4.0 o 6.0.0, indica startTick (incluido), endTick (excluido) y sampleRateHz (1–768000 Hz). Un intervalo vacío válido da 0/1. La versión preliminar de C++ comprueba todo el mapa de tempo, que comienza en el tick cero. El coeficiente decimal normalizado de cada tempo seleccionado debe caber en 128 bits sin signo y su exponente decimal debe estar entre −38 y 38. El numerador y el denominador reducidos de cada segmento y de la suma deben caber en 64 bits sin signo. Superar esos límites produce SDK.RESOURCE_LIMIT.

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## Medir una selección en tramas de audio

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

Pasa los bytes originales de Core, el tick inicial inclusivo, el tick final exclusivo y la frecuencia en Hz (1–768000). La versión preliminar de Rust lee los tempos decimales originales de Core 5.4.0 y 6.0.0. El numerador y el denominador reducidos deben caber en enteros sin signo de 64 bits. Coeficientes decimales, potencias de diez y productos intermedios se limitan a 128 bits sin signo. Se comprueba el reloj de la partitura y se usan posiciones de origen, incluso si el plan de interpretación repite el pasaje.

Una selección vacía válida da 0/1. Un intervalo invertido o una frecuencia inválida da SDK.INVALID_ARGUMENT. Un mapa desordenado o un tempo fuera de (0,1000] da SDK.INVALID_STRUCTURE. Si se superan los límites aritméticos se obtiene SDK.RESOURCE_LIMIT.

El resumen de C++ guarda el tempo como double y calcula la fracción exacta para ese valor. A 480 PPQ y 44100 Hz, un tick a 120.1 BPM da 64651283713228800/1408547695956241 con el resumen de C++ y 55125/1201 al leer los bytes originales en Rust. A 120 BPM ambos dan 735/16.

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Mostrar la duración de una selección en un editor Rust

El archivo usa 960 ticks por negra. El primer pulso a 62,5 BPM dura 0,96 segundos y el siguiente a 125 BPM dura 0,48 segundos. Al seleccionar ambos, la vista previa de Rust devuelve 1,44 segundos. El cálculo utiliza posiciones del score de origen. Las repeticiones del plan tienen posiciones de reproducción propias.

`elapsed_score_seconds(&score, start_tick, end_tick)`

Indica un ScoreOverview leído y los ticks de inicio y fin. El cambio de tempo en el inicio se aplica de inmediato y el del final corresponde a la siguiente selección. Un intervalo vacío dura cero. Si el intervalo tiene longitud, debe haber un tempo activo al inicio. Los intervalos invertidos, las tablas inválidas y los resultados no finitos producen un diagnóstico.

[selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

<a id="migrate-a-standalone-score-with-its-recordings"></a>
## Migrar un archivo Core junto con sus grabaciones

Un editor que abre una canción antigua puede conservar la toma junto al archivo actualizado. Esta API en desarrollo convierte archivos Core 5.4.0 independientes a Core 6.0.0 dentro del alcance del conversor.

Importa la misma función de migración desde `ostf-sdk-development/conversion` o `ostf_sdk.conversion`.

`migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)` · `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

Pasa el archivo Core completo y un mapa de cada ID de recurso a los bytes de su archivo. Los tres límites obligatorios, en bytes, corresponden al archivo Core, a cada recurso y a la suma de todos. Cada ID cuenta en el total, incluso si comparte URI.

El límite del archivo Core se aplica a la entrada completa y al resultado final. Una entrada justo en el límite puede migrar si el resultado también cabe. Los archivos de recursos tienen límites individuales y un límite total compartido.

El resultado conserva los bytes y las identidades del archivo original y del convertido. Los recursos siguen el orden de declaración. Cada fila conserva la URI, el SHA-256 declarado si existe, la identidad medida y una copia de los bytes recibidos. Sin hash declarado, el calculado identifica la toma recibida. El anfitrión elige los archivos y guarda el resultado respetando las URI relativas.

`migration`, `resources[]` · `resourceId`, `uri`, `declaredSha256`, `identity`, `bytes`

La migración se detiene si falta un recurso, sobra un ID, se supera un límite o cambia una grabación con hash declarado. Dos ID con la misma URI literal deben aportar el mismo contenido. También se comprueban las condiciones de migración del archivo Core.

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_ARGUMENT` — `suppliedResources`
- `SDK.STALE_ARTIFACT` — `sha256`, `uri`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`, `maxTotalResourceBytes`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.UNSUPPORTED_FORMAT` — `version`

[JavaScript](../../../../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../../../../examples/sdk/workshop/upgrade-with-media.py) · [Daybreak](../../../OVERVIEW.es.md#standalone-media)

<a id="check-a-supplied-core-resource-by-id"></a>
## Comprobar por ID un recurso recibido con un archivo Core

Una DAW puede comprobar la grabación elegida antes de asociarla a una canción. Selecciona el recurso por su ID y proporciona todos los bytes del archivo. Se admiten los cuatro tipos de recurso de Core 5.4.0 y 6.0.0. La URI se devuelve tal como está escrita. El anfitrión controla el acceso a los archivos y a la red.

`inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)` · `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

Los parámetros son los bytes de Core, el ID, los bytes del archivo elegido, el límite del archivo Core y el límite del recurso. Ambos límites se expresan en bytes. El resultado incluye el SHA-256 y la longitud de cada archivo. Los bytes devueltos se conservan aunque el llamador modifique el búfer de entrada.

El resultado incluye ID, tipo y URI. Un hash declarado no nulo indica que se comprobó la coincidencia. Sin hash declarado se calcula la identidad del archivo, pero no se puede confirmar que sea el previsto. Si el hash difiere, la operación falla. Los diagnósticos siguientes distinguen los problemas de ID, declaración, versión y tamaño.

`resourceId`, `kind`, `uri`, `declaredSha256`, `scoreIdentity`, `identity`, `bytes`

- `SDK.UNRESOLVED_RESOURCE` — `resourceId`
- `SDK.INVALID_STRUCTURE` — `resources[]`
- `SDK.STALE_ARTIFACT` — `sha256`
- `SDK.UNSUPPORTED_FORMAT` — `format`, `version`
- `SDK.RESOURCE_LIMIT` — `maxScoreBytes`, `maxResourceBytes`

[JavaScript](../../../../examples/sdk/workshop/inspect-resource.mjs) · [Python](../../../../examples/sdk/workshop/inspect-resource.py) · [Daybreak](../../../OVERVIEW.es.md#standalone-media)

[C++](cpp/README.md) · [check_recording.cpp](../../../../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](../../../../sdk/rust/examples/check_recording.rs)

<a id="inspect-draft-track-freeze-declarations"></a>
## Inspeccionar el estado de congelación de pistas (borrador)

Usa `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)` o `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)` para listar los canales con un registro guardado. Pasa los bytes de Production JSON, el límite en bytes y el SHA-256 en minúsculas de la partitura activa, obtenido por separado. El resultado conserva los bytes originales y, por registro, `[0, endTick)`, ID del recurso, hashes de partitura y ZIP de entrada, y problemas de declaración. Cada ID de canal y recurso debe resolverse de forma única. Una lista vacía indica que no hay congelaciones guardadas.

Un hash inválido usa `SDK.INVALID_ARGUMENT`, un límite excedido `SDK.RESOURCE_LIMIT`, un perfil inesperado `SDK.UNSUPPORTED_FORMAT` y un registro inválido o duplicado `SDK.INVALID_STRUCTURE` con JSON Pointer. Si la lista de problemas está vacía, las declaraciones comprobadas coinciden. Para verificar audio incluido y tiempo, usa el inspector OSTFP en borrador de la siguiente sección. [Ejemplos y lista de problemas](../examples/sdk/track-freeze/README.md)

<a id="check-the-embedded-render-in-a-draft-freeze-project"></a>
## Comprobar el render incluido en un proyecto congelado en borrador

`inspectDraftOstfpTrackFreezes(source, limits)` e `inspect_draft_ostfp_track_freezes(source, limits)` habilitan la lectura del campo en borrador en OSTFP 2.0.0 con Core 6.0.0. Pasa el ZIP original y `OstfpLimits`. El resultado conserva el archivo exacto, encuentra Production mediante el Manifest e informa por separado sobre la declaración y su render.

El subconjunto comprueba RIFF WAVE PCM entero incluido, mono o estéreo, de 8, 16, 24 o 32 bits. Compara los metadatos con el encabezado y los fotogramas reales con la duración exacta del tempo escalonado guardado, convertida a fotogramas a la frecuencia nativa y redondeada hacia arriba. El intervalo comienza en Source Tick cero y cabe en el Timeline guardado. Se registra por congelación un vínculo ausente, PCM ilegible o discrepancia temporal. Un archivo inválido o un hash incoherente falla en la inspección del paquete. Reproducción, renderizado, reactivación y validez de las entradas requieren otras comprobaciones. [Casos de render vinculado](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="stage-an-externally-rendered-track-freeze"></a>
## Preparar la congelación renderizada por el host

Usa `stageDraftTrackFreeze(source, limits, request, render)` en TypeScript/JavaScript o `stage_draft_track_freeze(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)` en Python. Pasa el OSTFP actual, el hash del ZIP usado para el render, un canal de mezclador, un ID ASCII libre, el Source Tick final exclusivo y el WAV renderizado justo antes del mezclador. Devuelve el ZIP original, la salida completa en borrador y su inspección tras reabrir.

Un hash distinto devuelve `SDK.STALE_ARTIFACT`; un final inválido, un ID ocupado o un canal congelado devuelve `SDK.INVALID_ARGUMENT`; y una longitud o cantidad de canales inválida devuelve `SDK.INVALID_STRUCTURE`. El ZIP candidato respeta los límites de bytes expandidos, bytes del archivo y miembros. Guarda la salida completa de forma condicional contra el ZIP de entrada original. [Capacidades, ejemplo y límites](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="replace-an-existing-freeze-render"></a>
## Reemplazar un render congelado existente

Usa `stageDraftTrackRerender(source, limits, request, render)` o `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)`. Usan la misma solicitud y resultado que la primera congelación. El hash identifica el ZIP congelado exacto usado para renderizar la cadena original. El resultado sustituye el registro en su posición, vincula el WAVE nuevo y conserva el anterior y las otras congelaciones.

El canal debe estar congelado y el ID de recurso debe estar libre. Si no, devuelve `SDK.INVALID_ARGUMENT`. Un ZIP cambiado devuelve `SDK.STALE_ARTIFACT`. Las comprobaciones de render, entrada original y archivo son las mismas que al congelar. El host guarda el reemplazo completo de forma condicional. [Ejemplo de reemplazo](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

El host de referencia usa el hash capturado al aplicar la propuesta y vuelve a comprobar la revisión al guardar. Al reabrir, selecciona el WAV nuevo. Undo y Redo restauran los ZIP exactos antes y después. [Reemplazo condicional en el host de referencia](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="stage-an-unfreeze-without-deleting-the-render"></a>
## Preparar la descongelación conservando el render

Usa `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)` o `stage_draft_track_unfreeze(source, limits, *, channel_id, expected_project_sha256)` con el hash del ZIP actual revisado. Quita un registro y actualiza el hash de Production, conservando el render, su vínculo, el mezclador y otros registros. Si el canal ya está activo, `removed` es `null` / `None` y se devuelve el ZIP exacto de entrada.

Un ZIP cambiado devuelve `SDK.STALE_ARTIFACT`; un canal ausente, vínculo de audio original no disponible o estado inaccesible de un dispositivo habilitado devuelve `SDK.UNRESOLVED_RESOURCE`; un canal ambiguo o no elegible devuelve `SDK.INVALID_STRUCTURE`. Un render dañado puede conservarse si el paquete y sus hashes son válidos. El host comprueba que puede reactivar el canal y guarda condicionalmente. [Descongelación y conservación de medios](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

Ambas API rechazan con `SDK.INVALID_STRUCTURE` las regiones originales con límites o fundidos inválidos. Comprueban desplazamiento, longitud, ticks de fundido y fotogramas declarados del recurso vinculado. Para WAVE PCM entero compatible también cotejan fotogramas reales, frecuencia y canales. El host comprueba que los otros orígenes se pueden decodificar y que la cadena activa funciona.

Una ranura necesita las dependencias guardadas del renderizador si está habilitada y sin bypass en algún tick del intervalo. La comprobación superpone `deviceControl` booleano a los indicadores guardados, aplica juntos los cambios simultáneos y excluye el final. Congelar usa el intervalo de render; descongelar usa la línea de tiempo activa o todos los puntos si no hay duración positiva. Un grafo o vínculo Portable DSP no disponible, o estado nativo declarado inaccesible, devuelve `SDK.UNRESOLVED_RESOURCE`. Si tiene éxito, actualiza Production, el `productionSha256` existente de Portable DSP y el hash correspondiente del Manifest. [Dependencias de Portable DSP](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

El host puede combinar la descongelación y la edición del origen en una operación autorizada de `ExternalOstfSession.apply`. El manejador prepara la descongelación desde el ZIP actual, aplica y valida la edición en el candidato y devuelve el resultado completo. Un Undo recupera el ZIP congelado exacto. [Operación y fallos del host de referencia](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="unfreeze-all-tracks-in-one-candidate"></a>
## Preparar la descongelación total en un candidato

Usa `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` o `stage_draft_track_unfreeze_all(source, limits, *, expected_project_sha256)` en OSTFP con Core 6.0.0. El SDK comprueba las entradas de todas las congelaciones como en la operación individual. Devuelve `original`, `output` y los registros `removed` en su orden guardado. Sin registros, devuelve el ZIP exacto y una lista o tupla vacía.

Si falta una entrada activa o el hash es obsoleto, falla toda la operación. Una salida correcta conserva los renders y ajustes del mezclador. Aplica la salida en un único guardado condicional. [Ejemplo de descongelación total](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

El host de referencia aplica el candidato en una revisión, comprueba la revisión persistida al guardar y restaura las dos congelaciones con un Undo. [Guardado condicional y Undo](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="check-a-wav-delivered-with-a-core-file"></a>
## Comprobar un WAV recibido con un archivo Core

Calcula la identidad de los bytes del WAV elegido por el anfitrión y compara su SHA-256 con el del recurso de audio seleccionado en el archivo Core. Si falta el hash declarado, no hay identidad de referencia. El ejemplo de Daybreak compara dos grabaciones del mismo tamaño cuyo audio es diferente.

`identifyBytes(source, maxByteLength)` · `identify_bytes(source, max_byte_length)` · [Daybreak](../../../OVERVIEW.es.md#standalone-media) · [JavaScript](../../../../examples/sdk/workshop/check-recording.mjs) · [Python](../../../../examples/sdk/workshop/check-recording.py)

<a id="read-the-midi-messages-under-a-held-note"></a>
## Leer los mensajes MIDI durante una nota sostenida

Con el SDK en desarrollo se pueden dibujar los puntos de control de un clip Core. CC11 controla la expresión, la presión de canal se aplica al canal y la presión polifónica incluye el número de tecla. El centro del bend es 8192. El receptor fija el intervalo de afinación.

`readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

Se pasan los bytes de un archivo Core 6.0.0, los ID de pista y clip, el intervalo semiabierto en ticks de origen enteros seguros y no negativos, el límite de bytes y el presupuesto de recorrido. Una ventana vacía devuelve una lista vacía. Cada fila incluye el desplazamiento con signo, el tick absoluto, el ID, el tipo, sus valores MIDI y, si se escribieron, canal, nota de destino y orden.

Los tipos son controlChange (CC 0–119), channelMode (120–127), programChange (0–127), channelPressure, polyPressure (con tecla) y pitchBend (value14 entre 0 y 16383). Se ordena por tick y por order, con 1 como valor implícito. Los empates conservan el orden guardado para su visualización. También se leen clips silenciados. El estado previo a la selección, el envío MIDI, las repeticiones y Clip Choices quedan fuera del alcance.

Los diagnósticos distinguen argumentos o campos no válidos, referencias ausentes, límites excedidos y Clip Choices no admitido.

[Core](../../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../../examples/sdk/score-expression/read-midi.py)

<a id="map-core-source-ticks-to-sample-frames"></a>

<a id="map-saved-source-ticks-to-sample-frames"></a>
## Convertir Source Ticks guardados en fotogramas de muestra

`readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)` / `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

Pasa bytes de Core 5.4.0 o 6.0.0, Source Ticks en orden no decreciente, frecuencia de 1 a 768000 Hz y límites de bytes y trabajo. El tempo empieza en el tick cero. El SDK integra los cambios escalonados con los tokens decimales BPM originales. Cada resultado contiene el Source Tick, una fracción exacta reducida en cadenas decimales y un fotograma entero redondeado al par más cercano. Los ticks duplicados conservan su posición. Todos usan el reloj de la línea de tiempo de origen.

Los argumentos y los datos de tempo inválidos tienen diagnósticos distintos. Superar el límite de comprobación, precisión o fotograma seguro devuelve `SDK.RESOURCE_LIMIT` sin resultado parcial.

Las vistas previas C++ y Rust devuelven los fotogramas transcurridos como fracción reducida con componentes de 64 bits sin signo. Una selección que empieza en el tick cero mide el mismo intervalo que estas API de posición. Las vistas previas devuelven `SDK.RESOURCE_LIMIT` si el numerador o el denominador reducido supera ese ancho. TypeScript y Python pueden devolver esas fracciones como cadenas decimales dentro de sus límites de precisión y trabajo. También devuelven un índice redondeado, que debe caber en un entero seguro. En las vistas previas el llamador decide cómo redondear a entero. [Casos compartidos](../../../../sdk/fixtures/core-source-frame-interop.json)

[JavaScript](../../../../examples/sdk/preview-pitch-bend.mjs) · [Python](../../../../examples/sdk/preview-pitch-bend.py)

<a id="read-the-consonant-before-a-note"></a>
## Leer la consonante que precede a una nota

El SDK 0.7.0 añade una consulta de fonemas y un tipo de evento en ambos lenguajes. Los archivos y las llamadas existentes no requieren migración. OSTF 6.0.0 y las versiones preliminares de C++ y Rust conservan su alcance publicado.

`readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

Indique los bytes de Core 6.0.0, el ID de voz, el ID de un clip de su pista, inicio y fin en ticks de origen, límite de bytes y presupuesto de recorrido. Se lee el clip guardado elegido, incluso si es una toma inactiva.

Seleccione [3800, 3960) para encontrar ambos eventos. Cada fila conserva el intervalo completo, el desplazamiento con signo, el alfabeto, el símbolo, el ID de unidad y los datos opcionales de nota, espacio de nombres y orden. La posición en el score es el inicio del clip más el desplazamiento.

Los eventos se ordenan por su inicio. En un mismo tick, todos deben indicar órdenes distintos si alguno los indica. Si todos omiten el orden, se conserva la secuencia del archivo para mostrarla y el orden de pronunciación queda indeterminado. Sin eventos temporizados se recibe una lista vacía, aunque la letra tenga pronunciación escrita.

El intervalo requiere enteros seguros no negativos con inicio ≤ fin, al igual que los límites de trabajo y bytes. Los diagnósticos distinguen argumentos o datos inválidos, órdenes contradictorios, referencias ausentes, límites agotados y Clip Choices no admitidas. Solo se leen tiempos escritos.

[JavaScript](../../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../../examples/sdk/phoneme-window/read.py)

<a id="read-the-lyrics-for-a-selected-vocal-passage"></a>
## Leer la letra de un pasaje vocal

Un editor de canto puede mostrar qué notas comparten una sílaba en el estribillo. En el ejemplo, «Ah» abarca re4 y fa4. El mi4 siguiente no tiene letra.

`readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)` / `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

Indique los bytes de Core 6.0.0, la pista, el inicio y fin en ticks de origen, el límite de bytes y el presupuesto de recorrido. El inicio se incluye y el fin se excluye. Las notas que se solapan conservan sus límites originales.

Al seleccionar los ticks 4800–6720 se obtienen fa4 y mi4. La alineación conserva re4 y fa4, de modo que el editor puede mostrar que fa4 prolonga «Ah». Busque el texto por ID de unidad. Las listas de unidades y notas pueden tener longitudes distintas.

La consulta lee la Comp guardada en la línea temporal de origen. No admite Clip Choices. El SDK distingue límites de intervalo erróneos, referencias ausentes y presupuestos agotados. La pronunciación y el audio corresponden al motor de canto.

El SDK 0.6.0 añade una consulta y dos tipos de resultado a ambos lenguajes. Las llamadas existentes siguen funcionando. Se conservan los campos publicados de OSTF 6.0.0 y el alcance de las versiones preliminares de C++ y Rust.

[JavaScript](../../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../../examples/sdk/lyric-window/read.py)

<a id="read-a-finite-visit-note-window"></a>
## Leer una finita ventana de nota de visita

**Desde SDK 0.4.0.** Utilice esta consulta para localizar una rolla de piano de orden de rendimiento, incluyendo una sección repetida que utiliza otro Comp salvado. Utilice la API de la ventana de fuente existente para mostrar notas en su orden escrito. [El ejemplo ilustrado](../../../../examples/sdk/visit-note-window/repeat.ostf) · [Descripción del juego.](../../../images/api/es/visit-notes.svg)

`readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)` y `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)` Se han presentado seis argumentos necesarios. Ofrece un solo core de 6.0.0 bytes, un único ID de plan, tics de rendimiento no negativos de seguridad-integración con inicio ≤ final, un límite de entrada-byte y un presupuesto a través. No hay selecciones implicitas ni límites de default. El plan debe ser ordenadoFinite con al menos una Visita y un Array de partes en cada Visita. SDK 0.5.0 añade una realización específica de la pista. Una parte explícita toma precedencia sobre el defecto del plan. A `fixed` La pista utiliza las notas elegibles y la Comp salvada o seleccionada por Visit. A `silent` La pista no emite notas y la Visita todavía consume su duración completa. Una `unspecified` La configuración está usable cuando cada pista de puntuación tiene una parte resuelta en cada visita.

Cada CoreVisitNote contiene el ID de Visit, un CoreWindowNote con tics de fuente originales y tics de comienzo/fin de rendimiento. Los resultados superan la consulta semi-abierta y mantienen sus puertas completas. Se clasifican por ataque realizado, luego se autoriza la orden de pista/clip/note en los enlaces. Secciones de fuente adyacentes en una visita sustituida. Una distancia, un salto hacia atrás o un nuevo Visit cortará la puerta anterior. Un cuello en una entrada descontinua no produce ningún nuevo ataque. Las notas condicionales conservan su probabilidad, sin hacer un dibujo aleatorio. Una selección de Visit supera el Comp salvado, explicitamente null silencias que grupo, y absente supera utilizan sus clips de salida salvados. Tempo y segundos de pared-horario no afectan a la coordinación de los tick.

Selecciones vacías y selecciones anteriores a la canción devolver una lista vacía después de comprobar las entradas. Argumentos invalidos, notas malformadas, IDs, visitas ordinales o sobreflor de tick, límites de byte/trabajo exhaustiados y ediciones no apoyadas, planes o Clip Choices elevan los diagnósticos SDK. Una parte abierta o una pista descoberta con un defecto no especificado en cualquier lugar del plan seleccionado se eleva `SDK.UNSUPPORTED_FORMAT`Además, incluso fuera de la ventana solicitada. No se devuelve ninguna lista parcial. Una parte desaparecida de la pista sube `SDK.UNRESOLVED_RESOURCE`. Duplicados enlaces, modos invalidos y juego inconsistenteRole reemplaces aumenta `SDK.INVALID_STRUCTURE`. [El ejemplo de Track-Rest](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [Diagram](../../../images/api/es/visit-parts.svg)

El resultado es una proyección de lectura limitada. No ejecuta un secuenciador, aplica la ruta de producción o modifica los bytes suministrados. [Título / JavaScript](reference/typescript/score.md#readcorevisitnotewindow) · [Python](reference/python/score.md#read_core_visit_note_window)

[El lenguaje ilustrado de referencia](../../../../sdk/reference/README.es.md)

<a id="read-a-core-note-window"></a>
## Lea una ventana de nota central

Cuerpo standalone Core 6.0.0 Bytes de puntuación `readCoreNoteWindow` o `read_core_note_window`. Utilice el PPQ propio de Score y una gama de billetes de fuente medio abierta ordenada. Ofrece límites de byte y trabajo independientes, luego track opcional y clip IDs. Un filtro de clip requiere su trayectoria. Los filtros no resolvidos aumentan `SDK.UNRESOLVED_RESOURCE`. Un intervalo vacío todavía valida la entrada.

El lector verifica los MIDI Take Groups salvados y utiliza las pistas, clips y notas activadas, incluyendo el rendimiento materializado de la Comp activa. Una nota con probabilidad cero se pasa. Otras probabilidades se devuelven sin dibujar un valor aleatorio. Los resultados conservan la orden de pista/clip/note y la puerta completa, incluidos los pickups. Una línea identifica un MIDI pitch o un slot de sonido. Live Take selección, Clip Choices separados y rendimiento de orden de rendimiento están fuera de esta consulta. [Resultados y ejemplos corrientes](../../../../examples/sdk/core-note-window) · [Selección ilustrada](../../../../sdk/reference/README.es.md)

<a id="read-a-lite-note-window"></a>
## Leer una pequeña ventana de nota

Stable for TypeScript, JavaScript and Python. Esta consulta es un contrato SDK separado junto con la conversión de Lite. Los editores pueden leer cada puerta de notas completas superando un mirador de piano-roll mientras conservan la entrada original. [Alcance de compatibilidad SDK](../../../../sdk/SCOPE.json)

`readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)` / `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)` (SDK 0.2.0). La entrada son los bytes UTF-8 de un documento Lite 1.0.0 independiente. Antes de devolver un resultado se verifica todo el documento mediante la expansión de Lite con límites. El límite de eventos cuenta las secciones, los eventos de acordes emitidos y las notas de toda la canción.

El limitado `lite-note-window` Ofrece declaraciones `org.ostf.sdk.lite-note-window.v1`. Los anfitriones inspeccionan sus límites antes de usarlos. El checker de oferta genérica regresa `unknown` por esta reivindicación limitada y `unsupported` Para una solicitud básica.

Suministro ordenado, no negativo safe-integer las garrapatas de la fuente en 960 PPQ. Una nota coincide con una ventana no vacía cuando su inicio es antes del final de la ventana y su final es después de la ventana de inicio. Windows al principio o al final de una nota excluye esa nota cuando sólo tocan su puerta. Ventanas vacías, lapsos silenciosos y ventanas más allá de la canción devuelven una lista vacía después de full-input validación. Cada fila de juego lleva su inicio absoluto completo y extremo exclusivo, nota ampliada y clip IDs, MIDI tono y velocidad opcional (absente en JavaScript, `None` en Python). Los resultados conservan la orden de nota autorizada. Los IDs son locales para esta expansión específica. La operación lee las puertas almacenadas antes de la procesamiento de los rendimientos. El uso de errores de rango `SDK.INVALID_ARGUMENT`Los documentos malformados o exagerados conservan los diagnósticos del lector Lite.

[El ejemplo de JavaScript](../../../../examples/sdk/note-window/read.mjs) · [El ejemplo de Python](../../../../examples/sdk/note-window/read.py) · [El ejemplo ilustrado](../../../guides/es/score.md#note-window)

**SDK 0.1.0** · [Verificación por operación](../docs/SDK_COVERAGE_PLAN.md)

[Indice alfabético de todos los nombres públicos y declaraciones de fuente](PUBLIC_API_INDEX.md)

<a id="standalone-core-migration-and-transaction-receipts"></a>
### Receitas de migración y transacciones Standalone Core

`inspectNativeCoreCandidate` / `inspect_native_core_candidate` Leer un standalone 6.0 puntuación bajo un límite de byte. `migrateDraftCoreToCandidate` / `migrate_draft_core_to_candidate` Convertir un resultado de primer gráfico apoyado y conservar los bytes originales. Para una transacción con una solicitud de compromiso existente, `makeEfficientCommitResult` / `make_efficient_commit_result` Escribe una recepción limitada. `inspectEfficientCommitResult` / `inspect_efficient_commit_result` Verificar su correlación, resultado y identidad de inventario esperado. El anfitrión proporciona el resultado del compromiso real.

<a id="inspect-the-active-generation-snapshot"></a>
### Inspeccion de la generación activa snapshot

Pasar un manual OSTFP 2.0.0 de `inspectEditionOstfp` / `inspect_edition_ostfp` y los límites independientes para el ZIP `inspectEditionGenerationContext` / `inspect_edition_generation_context`. Los resultados informados `match`, `absent`o `invalid`. Un encuentro identifica el snapshot ZIP y compara los vínculos de puntuación, producción, expresión, DSP y recursos propiedad. No se apoya la semántica necesaria o un diagnóstico de retorno de la imagen de la señal con el camino de miembro y JSON Pointer. La inspección del gráfico de reproductividad acepta 1.0.0 y 1.1.0.

<a id="edition-companion-resources"></a>
### Edición Compañía Recursos

El paquete devuelto por `openProject` o `open_project` puede leer Sesión Distribuida 0.8 snapshots y eventos, Música Generativa 1.2.0 y Reproducibilidad 1.1.0. Transmitir la ruta de miembro, tipo de recurso y ID local a `resolveResource` o `resolve_resource`. Uso `readMember` o `read_member` para el documento de fuente exacto. El lector general verifica la propiedad de Manifest y los pinos. Operaciones con retorno de soporte de edición más estrecho `SDK.UNSUPPORTED_FORMAT` para estos perfiles. [Exemplos multi-propietarios](../../../../examples/sdk/full_companions.py)

<a id="open-a-score-or-project"></a>
### Obtener un puntuación o proyecto

`await openProject(source, limits)` y `open_project(source, limits)` Tomar bajas de llamador y límites de OSTFP. Volverán a `CoreInspection` para un puntuación independiente o un `OstfpInspection` para un paquete. Ambas maneras conservan la entrada completa en `original`. Para un paquete, lea el Punto a través `score` y resolver los recursos a través de la gestión del paquete.

En un paquete de edición 6.0, el lector general expone documentos complementarios y metadatos de terceros en `opaqueDocumentPaths` / `opaque_document_paths`. Leer a un miembro declarado a través del manual devolucionado para obtener sus bajetas exactos. Consultado `requiredOpaqueDocumentPaths` / `required_opaque_document_paths` antes de reclamar el nivel de apoyo solicitado. Los puntos de entrada de migración y edición especializados aceptan combinaciones de documentos más estrechos y pueden regresar `SDK.UNSUPPORTED_FORMAT`.

`await packageScore(source, limits, projectId, title)` y `package_score(source, limits, project_id, title)` Incorporar una puntuación independiente en un nuevo proyecto almacenado ZIP32. Ofrece un ID de proyecto Manifest y un título de proyecto no vacío, incluso cuando el título de la canción está vacío. El resultado `OstfpInspection` Exponer el archivo completo a través de `original` y los bajos de entrada inmuebles a través de `score.original`. Los tres miembros son `mimetype`, `manifest.json` y `score.ostf`El escritor usa Manifest 1.4.0 para Core 5.4.0 y Manifest 2.0.0 para Core 6.0.0, y vuelve a abrir la salida con los límites indicados. Los documentos adicionales, recursos y vínculos empiezan vacíos. Las referencias de Score conservan su significado y el lector informa de los recursos sin vincular. [Escorpión Blanco](../../../../examples/sdk/empty-score.ostf)

El límite de byte se aplica antes de la selección de formato. Una entrada que comienza con los dos bytes de firma ZIP `PK` Se encuentra en el lector ZIP. Las entradas restantes se mueven a través del lector JSON Core. Core 5.4.0 y 6.0.0, y sus combinaciones Manifest 1.4.0 y 2.0.0, seleccione las inspecciones existentes específicas de edición. El contenido malformado, una versión no soportada, los datos perdidos o los límites exhaustados elevan el diagnóstico correspondiente de SDK. Los lectores del proyecto explicitamente publicado permanecen disponibles para los archivos experimentales.

<a id="core-group-first-note"></a>

<a id="read-the-first-note-through-the-core-imports"></a>
### Leer la primera nota mediante las importaciones de Core

Abra el OSTFP de ejemplo y consulte su Score Core 6.0. El intervalo semiabierto incluye el tick 0 y termina en el tick 960, por lo que ambos ejemplos imprimen la altura MIDI 69. Use los bytes del Score conservados por el lector del paquete.

```javascript
import { readFile } from "node:fs/promises";
import { openProject, readCoreNoteWindow } from "ostf-sdk-development/core";

const input = await readFile("examples/6.0/a-path-into-the-chorus.ostfp");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const project = await openProject(input, limits);
if (!("score" in project)) throw new Error("Expected an OSTFP package");
const notes = readCoreNoteWindow(project.score.original.copyBytes(), 0, 960, 65536, 1000);
console.log(notes.map(note => note.pitch));
```

```python
from pathlib import Path
from ostf_sdk.core import OstfpInspection, OstfpLimits, open_project, read_core_note_window

data = Path("examples/6.0/a-path-into-the-chorus.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
project = open_project(data, limits)
if not isinstance(project, OstfpInspection):
    raise ValueError("Expected an OSTFP package")
notes = read_core_note_window(project.score.original.copy_bytes(), 0, 960, 65536, 1000)
print([note.pitch for note in notes])
```

<a id="render-a-serial-portable-dsp-graph"></a>
### Render un gráfico portátil DSP

Importe la función de renderizado desde `ostf-sdk-development/rendering` o `ostf_sdk.rendering`. La raíz del paquete también expone la misma función de renderizado.

[Estable alcance sin conexión y replay paquete](../examples/sdk/serial-dsp/stable.md#serial) · Portable DSP 1.0.0. La versión 1.1.0 sigue siendo ampliada.

`renderPortableDspSerial(project, graphId, inputF64le, options)` (Async) y `render_portable_dsp_serial(project, graph_id, input_f64le, options)` ejecutar un gráfico explicitamente elegido del compañero activo Portable DSP 1.0.0 o 1.1.0. Cada llamada comienza con reset, activado y inadecuado. suministro interleaved float64 pequeños bajos, la exacta `sampleRateHz`Una o dos `channels`y el boolean `includeTail`. Proporcione cuadros decodificados a la frecuencia del grafo para su entrada principal. La cadena admite ganancia estática, retardo entero, saturación por recorte duro y tanh, biquad, FIR, limitador y compresor.

Para la validación de la ganancia, la longitud de retardo y los coeficientes biquad individuales, `SdkError.pointer` identifica el campo DSP guardado mediante los índices originales del grafo y del nodo. El rechazo por el límite de historial también señala la longitud de retardo que lo provoca. Si la inestabilidad depende de ambos coeficientes del denominador, identifica el nodo biquad. Lea el ID del nodo que contiene el campo en el documento Portable DSP activo. Si falta el campo, el puntero indica dónde debería estar. Los rechazos conservan sus códigos y mensajes.

Durante la validación de la cadena lateral y del enrutamiento en serie, el puntero identifica un campo de entrada guardado o una conexión dentro del documento Portable DSP seleccionado. Una conexión ausente señala la lista de conexiones que debería contenerla. Los errores de la señal de detección suministrada señalan la ubicación en los argumentos de la llamada. Si se omite la señal opcional, el detector conectado recibe silencio.

Cuando el renderizador sin conexión rechaza una estructura, devuelve un JSON Pointer al grafo, la entrada, el nodo o la conexión guardados. Esto incluye ID de nodo incorrectos, nodos duplicados, anchos de canal incompatibles y campos no admitidos. Un solo campo desconocido se identifica por su nombre escapado. Si hay varios, el puntero identifica el objeto que los contiene.

La matriz del detector requiere coeficientes numéricos de ganancia unitaria y un ancho de entrada numérico. La comprobación estricta incluye valores booleanos incorrectos en ambos casos.

La ruta opcional del error se refiere a la solicitud de renderizado. Puede señalar el ID del grafo, la frecuencia o el número de canales solicitados, o la entrada de cadena lateral y su ID de puerto. Al registrar el diagnóstico, el llamador puede adjuntar el ID del grafo solicitado y la identidad del miembro del paquete.

`algorithm: "hard-clip"` · `drive` · `ceiling` · `mix`

Drive multiplica la amplitud de entrada (de 0 a 64). El techo limita la señal procesada (mayor que 0 y hasta 16). La mezcla define su proporción en la salida (0 para el original y 1 para la señal recortada). La suma puede superar el techo. Un desbordamiento detiene el renderizado en el último fotograma completo incluso si la mezcla vale cero.

[PCM](../../../guides/es/audio.md#hard-clip) · [OSTFP](../../../../examples/sdk/serial-hard-clip.ostfp) · [JavaScript](../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../examples/sdk/render-hard-clip.py) · [Portable DSP, sección 8.3](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PORTABLE_DSP.md#83-saturator)

`algorithm: "tanh"` · `serial-dsp-tanh`

En la saturación tanh estática, la señal procesada es el techo por la tanh de la entrada amplificada dividida por el techo. Drive va de 0 a 64, ceiling es positivo y como máximo 16, y mix va de 0 a 1. Un cociente no finito falla en su trama y canal aunque la mezcla sea totalmente seca. El límite de error absoluto de tanh es 2⁻⁴⁸. Los bytes exactos dependen de la biblioteca matemática.

[PCM](../../../guides/es/audio.md#soft-saturation) · [OSTFP](../../../../examples/sdk/serial-tanh.ostfp) · [JavaScript](../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../examples/sdk/render-tanh.py)

`kind: "biquad"` · `b0` · `b1` · `b2` · `a1` · `a2`

Filtra el PCM decodificado con cinco coeficientes normalizados finitos. Los polos del denominador deben quedar dentro del círculo unitario. Cada canal parte con historial en cero y sigue la recurrencia float64 en el orden especificado. Los productos y resultados intermedios subnormales pasan a cero positivo. Un coeficiente inválido produce `SDK.INVALID_STRUCTURE`. Un fallo numérico identifica la primera trama, el canal y el nodo afectados y devuelve las tramas completas anteriores. `includeTail` procesa las `tailFrames` declaradas con entrada cero.

[Respuesta al impulso](../../../guides/es/audio.md#biquad) · [OSTFP](../../../../examples/sdk/serial-biquad.ostfp) · [JSON del grafo](../../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../../examples/sdk/render-biquad.mjs) · [Python](../../../../examples/sdk/render-biquad.py)

`kind: "fir"` · `kernel.kind: "inline"` · `kernel.coefficients`

FIR aplica entre 1 y 262.144 coeficientes finitos por retardo ascendente y parte de un historial en cero por canal. Los kernels en línea y de recursos de coeficientes son comunes. Para `kernel.kind: "resource"`, el renderizador sigue el vínculo explícito del manifiesto y lee exactamente `coefficientCount` valores binary64 little-endian. Si falta el vínculo, devuelve `SDK.UNRESOLVED_RESOURCE`. Un tipo o tamaño incorrecto, o un coeficiente no finito, devuelve `SDK.INVALID_STRUCTURE`.

El límite de trabajo cuenta una unidad por coeficiente FIR y muestra de salida, incluida la cola, y una por muestra en los demás nodos. El almacenamiento de retardo incluye una muestra por coeficiente y canal del FIR, incluida la entrada actual. Se acumula directamente con las reglas float64 de redondeo y subnormales.

[Respuesta al impulso FIR](../../../guides/es/audio.md#inline-fir) · [OSTFP](../../../../examples/sdk/serial-inline-fir.ostfp) · [JSON del grafo](../../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../../examples/sdk/render-inline-fir.py)

[Diagrama del vínculo del recurso](../../../guides/es/audio.md#resource-fir) · [OSTFP con coeficientes binary64](../../../../examples/sdk/serial-resource-fir.ostfp) · [JSON del grafo con recurso](../../../../examples/sdk/serial-resource-fir.dsp.json)

`kernel.kind: "audioAsset"` · `assetId` · `startFrame` · `frameCount` · `channelMapping`

El renderizador lee intervalos WAV PCM8 sin signo, PCM16 con signo, PCM24 compacto, PCM32 o IEEE Float32 desde vínculos locales OSTFP de audioSource en la Production Session fijada. La frecuencia, los canales y el intervalo deben corresponder al recurso. mono-shared usa una ventana mono común y parallel usa un kernel por canal. PCM8 se decodifica con `(value - 128) / 128`. El divisor entero con signo es `2 ** (bits - 1)`. Los valores IEEE Float32 se convierten directamente, incluso por encima de uno. NaN o infinito dentro del intervalo devuelve `SDK.INVALID_STRUCTURE`. En WAV extensible, el ancho válido debe coincidir con el almacenado. Otras codificaciones devuelven `SDK.UNSUPPORTED_FORMAT`.

[Diagrama de la ventana WAV](../../../guides/es/audio.md#wav-fir) · [OSTFP con WAV](../../../../examples/sdk/serial-wav-fir.ostfp) · [JSON del grafo](../../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../../examples/sdk/render-wav-fir.py)

[Ejemplo y comparación PCM24](../../../guides/es/audio.md#wav24-fir) · [OSTFP con fuentes PCM24](../../../../examples/sdk/serial-wav24-fir.ostfp)

[Ejemplo PCM32 entero](../../../guides/es/audio.md#wav32-fir) · [OSTFP con fuentes PCM32](../../../../examples/sdk/serial-wav32-fir.ostfp)

[Ejemplo IEEE Float32](../../../guides/es/audio.md#float32-fir) · [OSTFP con fuentes Float32](../../../../examples/sdk/serial-wav-float-fir.ostfp)

[Ejemplo PCM8](../../../guides/es/audio.md#pcm8-fir) · [OSTFP con fuente PCM8](../../../../examples/sdk/serial-wav8-fir.ostfp)

`maxFrames` Limita el resultado crudo, incluido el cuello seleccionado. `maxNodeSamples` limita tramas × canales × suma del trabajo de cada nodo. `maxDelaySamples` limita el historial total de retardo y FIR. Entrada, salida e historial se limitan a 8.388.608 muestras cada uno. Los grafos incompatibles y los excesos de presupuesto se rechazan antes de procesar. El resultado incluye identidades, hash DSP, tramas, compensación y los datos float64le inmutables `output`. Coloca el marco n en el marco de presentación n−compensaciónFrames. Los fallos numéricos regresan `status: "partial"`, el marco / canal y nodo fallido (nulo para la entrada), y sólo los cuadros completados. Esta operación hace que el gráfico seleccionado sea independiente de la mezcla de producción o de la automatización del dispositivo. [Proyecto vinculado](../../../../examples/sdk/serial-delay.ostfp) y [gráfico leído](../../../../examples/sdk/serial-delay.dsp.json)

El limitador serial de pico de muestra aplica la misma ganancia a ambos canales. La máxima amplitud absoluta determina la atenuación y la recuperación tiende a ganancia unitaria. Para respuesta inmediata, usa lookaheadFrames igual a 0 y proporciona ceilingDb y releaseFrames. El techo se aplica a los valores de muestra. [Aplicar una ganancia a ambos canales estéreo](../../../guides/es/audio.md#sample-peak-limiter)

Con anticipación positiva L, se emite la muestra n−L y se detecta el pico de n−L a n en todos los canales. maxDelaySamples contabiliza L × channels + 2 × (L + 1) por limitador con anticipación positiva. La anticipación cero no requiere historial. Declara tailFrames y compensationFrames en el grafo. includeTail procesa la cola declarada con entrada cero.

El compresor en serie toma el mayor valor absoluto entre los canales del detector. Si no hay conexión al detector, usa su propia entrada. Suaviza la amplitud mediante attackFrames y releaseFrames y aplica una sola ganancia determinada por thresholdDb, ratio, kneeDb y makeupDb. Los tiempos se expresan en cuadros a la frecuencia del grafo y la ganancia en dB. [Controlar la dinámica estéreo con un compresor enlazado](../../../guides/es/audio.md#linked-compressor)

Conecta la entrada de cadena lateral declarada al puerto detector del compresor. Si la cadena lateral guardada es mono y el compresor es estéreo, usa una matriz explícita de duplicación con ganancia unitaria. En ambos SDK, proporciona su ID exacto y bytes Float64 intercalados en orden little-endian con las opciones de abajo. El ancho del detector es el declarado, que puede ser mono o igual al programa, con la misma cantidad de fotogramas y frecuencia que la entrada principal. El host resuelve el enrutamiento de Production antes de llamar al renderizador.

```javascript
const result = await renderPortableDspSerial(project, "key-comp", mainF64le, {
  sampleRateHz: 48000, channels: 1, includeTail: false,
  maxFrames: 110, maxNodeSamples: 220, maxDelaySamples: 0,
  sidechain: { portId: "detector", inputF64le: detectorF64le },
});
```

Una cadena lateral opcional ausente se sustituye por ceros. Si es obligatoria y falta, se produce `SDK.UNRESOLVED_RESOURCE`. Un ID de puerto o un número de bytes incorrecto produce `SDK.INVALID_ARGUMENT`. Ambas entradas usan ceros durante la cola. Cada compresor conectado a la cadena lateral consume una unidad adicional por canal y cuadro de salida del presupuesto `maxNodeSamples`. Una muestra no finita del detector identifica el nodo del compresor, el cuadro y el canal, y devuelve solo los cuadros completos previos. El puerto, SHA-256 y longitud en bytes de una entrada de detector explícita aparecen en `sidechainIdentity`.

[Referencia de JavaScript](../../../../tools/check_production_wave_binding.mjs) · [Referencia de Python](../../../../tools/check_production_wave_binding.py)

[Compresor C++ para búferes Float32 independientes](portable-dsp/README.md#stereo-compression) · [ABI de C para compresión estéreo](portable-dsp/README.md#c-abi-compressor) · [Comprimir un WAV PCM16](portable-dsp/README.md#compress-pcm16-wav)

<a id="record-a-packaged-equality-observation"></a>
### Recuerda un paquete de observación de igualdad

`recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)` (Async) y `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)` mide una reivindicación de reproductividad activa 1.0.0 en un OSTFP fijo. suministrar fresco `observationId` y `environmentId`El actual `observer`, `operatingSystem` y `architecture` En `actor`. El SDK registra el tiempo UTC actual, su propio nombre y versión, la medición booleana, y los ID de los recursos inspeccionados. El presupuesto de byte cubre las operaciones locales y los recursos necesarios antes de la solicitud del selector.

La operación acepta la preservación incondicional de los bits almacenados y la igualdad semántica JSON. Utiliza los selectores nativos apoyados por el verificador de igualdad. La falta de evidencia o las condiciones, dependencias y reclamaciones vinculadas al proceso impiden un resultado medido. El valor de retorno contiene la identidad del archivo de entrada, el recorrido de informe y el digesto, además del nativo separado. `environment` y `observation` Los registros para un anfitrión para conservar. Una diferencia de byte es una medida `unmet` El resultado . [El ejemplo de Node](../../../../examples/sdk/observe_equality.mjs) y [El ejemplo de Python](../../../../examples/sdk/observe_equality.py)

<a id="sample-an-expression-source-lane"></a>
### Mostrar una línea de fuente de la expresión

`sampleExpressionSourceLane(project, laneId, atTick, maxPoints)` (Async) y `sample_expression_source_lane(project, lane_id, at_tick, max_points)` Lea el acompañante de la expresión activa de un OSTFP inspeccionado. El resultado identifica el archivo, el miembro de la expresión y SHA-256, la línea, el espacio de nombre de dimensión y la versión, la unidad, el objetivo autorizado y el Tic de fuente. Y su `value` es una muestra de curva binaria64 dentro del rango de la línea, o nulo fuera de ella (Python `None`) El selector objetivo pertenece al autor. La muestra prevé verificar si una nota específica pertenece a ese selector.

El lector verifica toda la curva seleccionada, incluidos los puntos después del tico solicitado. El número de puntos debe corresponder al presupuesto del llamador (`SDK.RESOURCE_LIMIT`) Una línea ausente da `SDK.UNRESOLVED_RESOURCE`. Escalas básicas inconsistentes y curvas malformadas dan `SDK.INVALID_STRUCTURE`. Los relojes de rendimiento, vocabularios personalizados o externamente calibrados, identidades vocabularias aliadas y extensiones de expresión no vacío requieren soporte adicional. [Vector de prueba compartida](../../../../sdk/fixtures/expression-source-lanes.json)

<a id="interpret-a-source-tick-note-velocity"></a>
### Interpretar una velocidad de nota de fuente Tick

`interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)` (Async) y `interpret_expression_velocity(project, interpretation_id, report_id, max_points, permits)` Evaluar un mapa de una interpretación vinculada de la expresión musical. Debe dirigir una nota de núcleo por Clip y Note ID en su inicio efectivo. Ofrece un nuevo ID de informe. Seleccione hasta 16 líneas vocabularias básicas de una dimensión en línea, desviadas a la canción o llamadas líneas core. El presupuesto de punto se aplica a todas las líneas seleccionadas conjuntamente. Todas las tres políticas de conflicto, precedencia de la línea requerida, nódulos de paso y lineal, rechazo y clamp, e incluso rodaje se aplican. Destinos adicionales, relojes y significados vocabularios requieren una implementación separada.

El host sincrónico recibe el llamado de vuelta `archiveSha256`, `trackId`, `clipId`, `noteId`, `atTick` y propuesto `velocity`. Retorno válido sólo después de comprobar la protección y las restricciones de Cuerpo duro, Producción y Generación que se aplican a este valor en el proyecto y sesión encendido. Denegación de rendimientos `protected-or-strict-constraint`. Los conflictos no tienen valor numérico. El objeto de devolución identifica el archivo y el miembro de la expresión y contiene un `report` con base `implementation-report`. Salvar un informe o adoptar una edición de notas es una operación de alojamiento separada. [Casos cruzados](../../../../sdk/fixtures/expression-velocity.json)

<a id="inspect-an-active-generation-input"></a>
### Inspeccionar una entrada de generación activa

`inspectCandidateGenerationInput(source, limits, contextId, expectedArchive?)` y `inspect_candidate_generation_input(source, limits, context_id, expected_archive=None)` Abre un candidato OSTFP, verifique su Evidencia de Package Generation 0.1.0 activa y verifique las dependencias conocidas de los recursos del paquete. Devuelven el proyecto, los bytes exactos del contexto, ID y ruta, tanto las identidades de byte completas como el alcance. `candidate-generation-input`. Un contexto activo ausente, un recurso indebido o un activo externo no resuelto `SDK.UNRESOLVED_RESOURCE`. Entrega la identidad del archivo devuelto en una inspección posterior para detectar un cambio de entrada (`SDK.STALE_ARTIFACT`) La inspección se realiza localmente.

<a id="read-a-retained-dsp-alternative"></a>
### Lea una alternativa de DSP retenida

Para un paquete fijo 5.4 con Producción, `inspectOstfp` / `inspect_ostfp` También exponen a los salvos `relationship` y `basis` En cada DSP portátil inspectado, se ofrece una alternativa. Por ejemplo, `approximation` con `author-declaration` Describe la asociación del autor entre el gráfico y el audio conservado. La misma línea de `savedRegionIds` / `saved_region_ids` Se trata de una selección de playback salvada. Una relación desconocida o un rendimiento básico `SDK.INVALID_MANIFEST`.

<a id="read-a-declared-ostfp-document"></a>
### Leer un documento declarado de OSTFP

`readOstfpDocumentBytes(source, limits, path)` y `read_ostfp_document_bytes(source, limits, path)` devolución del archivo inmutable (`original`bits de documentos seleccionados (`member`y su manifiesto `declaration`, el paquete y las versiones de puntuación, y el alcance `declared-document-bytes`La ruta debe coincidir exactamente con la declaración de Score o del documento. El lector ZIP verifica límites, coherencia de cabeceras y CRC. El extractor comprueba el SHA-256 de la declaración seleccionada. Se admiten los pares Manifest/Score 1.4.0/5.4.0, 2.0.0-draft.1/6.0.0-draft.1 y el candidato 2.0.0/6.0.0.

Un camino inexplicable `SDK.UNRESOLVED_RESOURCE`. Un miembro desaparecido, digestado o conflicto propietario para el camino seleccionado da `SDK.INVALID_MANIFEST`. El resultado puede contener extensiones no interpretadas. Utilice la inspección semántica correspondiente antes de editar o reincorporar un documento.

Esta referencia cubre la propiedad de byte y las APIs de inspección de núcleo y OSTFP vinculadas. No declara una serificación o finalización de la OSTF 6.0 de las operaciones del contrato SDK conceptual 17. Los nombres públicos y las firmas pueden cambiar antes de SDK 1.0.

<a id="describe-this-implementation"></a>
## Describe esta implementación

`describeCapabilities(): Uint8Array` y Python `describe_capabilities() -> bytes` Retorno de UTF-8 bytes de un perfil de implementación 1.0.0 para la vinculación de funcionamiento. Cada llamado da el mismo contenido para la misma declaración. Un llamador puede mantener los bytes y su digestión al vincular una solicitud de conversión. Los dos enlaces tienen distintos ID de implementación y utilizan la versión semántica del SDK.

La oferta `standalone-lite` Declaración limitada `convert` Para las aplicaciones Lite 1.0.0 y Core 5.4.0. Su identidad personal es `lite.expand` y `lite.collapse`. Las limitaciones describen las entradas individuales apoyadas y los presupuestos suministrados por el llamador. La base de la reclamación es `self-declared`. Los anfitriones pueden leer `moduleVersion`, `featureIds` y `limitations` de la reclamación devuelta por el inspector de perfil. [Exemplos en ambos idiomas](DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

Las siguientes ofertas cada uno lleva una reivindicación limitada autodeclarada. Los IDs de la función utilizan el prefixo `org.ostf.sdk.`. Verificar las limitaciones de la reclamación antes de invocar la correspondiente operación SDK.

| Capacidad ofrecida | La función después del prefixo | Familia y versiones | Acción y rendimiento observable |
|---|---|---|---|
| `lite-note-window` | `lite-note-window.v1` | OSTF-Lite 1.0.0 | Lea las notas de melodia en las etiquetas de fuente. |
| `expression-source` | `source-lane.v1` | Musical Expression 1.0.0, 1.1.0 | Lea un valor de la línea de la fuente-horario en un Tick. |
| `expression-velocity` | `velocity-proposal.v1` | Musical Expression 1.0.0, 1.1.0 | Enviar una propuesta de velocidad desactivada o un informe de conflicto. |
| `serial-dsp` | `serial-gain-delay.v1` | DSP portátil 1.0.0, 1.1.0 | Render muestras para una cadena estática de ganancias y retraso integral. |
| `serial-dsp-hard-clip` | `serial-hard-clip.v1` | DSP portátil 1.0.0, 1.1.0 | Renderiza un recorte duro fijo, solo o en serie con ganancia y retardo. |
| `serial-dsp-tanh` | `serial-tanh.v1` | DSP portátil 1.0.0, 1.1.0 | Procesar con un saturador tanh estático y mezclar la salida con la señal original. |
| `serial-dsp-biquad` | `serial-biquad.v1` | DSP portátil 1.0.0, 1.1.0 | Aplica un filtro fijo de segundo orden con coeficientes normalizados e historial independiente por canal. |
| `serial-dsp-inline-fir` | `serial-inline-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Aplica convolución FIR directa con un kernel en línea compartido e historial independiente por canal. |
| `serial-dsp-resource-fir` | `serial-resource-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Procesa FIR con coeficientes binary64 little-endian finitos vinculados en el manifiesto. |
| `serial-dsp-pcm16-fir` | `serial-pcm16-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Aplica FIR a un intervalo WAV PCM16 vinculado en modo mono-shared o parallel. |
| `serial-dsp-pcm24-fir` | `serial-pcm24-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Aplica FIR a WAV PCM24 compacto vinculado, incluido PCM extensible de ancho completo. |
| `serial-dsp-pcm32-fir` | `serial-pcm32-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Aplica FIR a WAV PCM32 entero con signo vinculado, incluido PCM extensible de ancho completo. |
| `serial-dsp-float32-fir` | `serial-float32-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Lee coeficientes FIR IEEE Float32 finitos de un intervalo WAV vinculado, incluido el subtipo flotante extensible. |
| `serial-dsp-zero-lookahead-limiter` | `serial-zero-lookahead-limiter.v1` | DSP portátil 1.0.0, 1.1.0 | Limita los picos de muestra estéreo sin anticipación. |
| `serial-dsp-lookahead-limiter` | `serial-lookahead-limiter.v1` | DSP portátil 1.0.0, 1.1.0 | Renderiza con limitación enlazada de picos de muestras y anticipación positiva acotada. |
| `serial-dsp-internal-detector-compressor` | `serial-internal-detector-compressor.v1` | DSP portátil 1.0.0, 1.1.0 | Procesa un compresor enlazado con su propia entrada como detector. |
| `serial-dsp-pcm8-fir` | `serial-pcm8-fir.v1` | DSP portátil 1.0.0, 1.1.0 | Lee coeficientes FIR PCM8 sin signo desde un intervalo WAV vinculado. |
| `observed-equality` | `equality-observation.v1` | Reproducibilidad 1.0.0 | Escribe una observación independiente de los bajos almacenados o la igualdad de valor JSON en un OSTFP fijo. |

<a id="selecting-a-declared-offer"></a>
## Elegir una oferta declarada

`selectOffer(source, maxByteLength, request)` y `select_offer(source, max_byte_length, request)` Lea un perfil inmutable y vea sus ofertas en orden de documento. El resultado incluye los capturados. `original`Y el `selectedOfferId` (o `null` / `None`), y el `assessments` para las ofertas examinadas. La selección se detiene en la primera `declared-match`. Cada evaluación contiene el ID de la oferta, el estado y los hallazgos de ubicación.

Los diagnósticos de dependencias incluyen targetId con el identificador y profilePointer con la ubicación de availability en el JSON original. El campo path existente se mantiene al reordenar la lista. Por ejemplo, el índice 1 se indica como /dependencies/1/availability.

Cada requisito de suministro `module`, `family`, `version` y `action`. Opcional `moduleVersion` devoluciones del contrato de módulo heredado `1.0.0`. Opcional `featureIds` Es un conjunto de identificadores distintivos de no-empleo. Estos campos también se aplican a `checkImplementationOffer` y `check_implementation_offer` Por una sola oferta nombrada. Un requisito de conversión Lite fijo completo cubre ambas direcciones estándar. Una reclamación limitada mantiene el alcance indefinido. Una característica privada declarada sin rendimientos de intérprete `feature-semantics-unchecked`. Los anfitriones pueden inspeccionar estos hallazgos y aplicar sus propios conocimientos de dominio antes de la ejecución. [El ejemplo de cuatro](../../../../examples/sdk/implementation-offers.json)

<a id="candidate-midi-take-group-validation"></a>
## Candidato MIDI toma la validación del grupo

`validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)` (en el caso de los TIC) y `validate_candidate_core_take_groups(source, max_byte_length, max_checks)` (Python) inspecciona un candidato con el resultado Core 6.0.0. El resultado contiene los bytes de núcleo capturados, el alcance `core-take-group-identities` y las mismas diagnósticas de Take Group y Clip Choice como el validador fijo 5.4. Cada encuentro lleva un código y JSON Pointer. La exhausción del límite de control aumenta `SDK.RESOURCE_LIMIT`· Inputs declarando una versión diferente `SDK.UNSUPPORTED_FORMAT`.

Por ejemplo, un `activeCompId` que el nombre no comp en su grupo produce `unresolved-active-comp` en ese campo. El candidato Validator CLI realiza el cheque en los puntuaciones independientes y en los puntuaciones identificados por un Manifiesto OSTFP. Su JSON incluye el camino de miembro de Score para las entradas envasadas y `null` para la entrada estandarizada. [Exemplos de los candidatos](../../../../examples/sdk/midi-take-selection.candidate.ostf)

Si el validador OSTFP 2.0 puede identificar y leer la partitura indicada por el manifiesto pero rechaza su contenido, informa de la ruta del miembro como `errorMemberPath`en el informe. Si falta la voz referenciada, también incluye el JSON Pointer del campo en `errorPointer`del mismo informe. La API de Python expone las ubicaciones como `error_member_path` para la ruta del miembro y `error_pointer` para el JSON Pointer.

El inventario de migración fijo 5.4.0 aplica estos cheques a un puntuación con `takeGroups` o `clipChoices`. Inspección `blockers` En `inspectCoreMigrationSource` / `inspect_core_migration_source`. Para una entrada OSTFP 1.4.0, `planNativeOstfpMigration` / `plan_native_ostfp_migration` lleva tanto el camino de miembro de la puntuación como el indicador de campo. Un Comp salvado no resuelto impide que el proyecto se escriba. Una Comp silenciosa resuelta mantiene su ID a través de la migración.

<a id="candidate-ostfp-history-snapshot"></a>
## Candidato OSTFP historia snapshot

`restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)` / `restore_candidate_history_snapshot(source, limits, history_id, history_limits)` Valida el archivo de candidatos externos y reabre el candidato elegido ZIP bajo los límites históricos independientes. Devolve los bajos externos originales, el ID de historia seleccionado, el ZIP exactamente almacenado y su identidad de byte.

`appendCandidateHistorySnapshot(source, limits, historyId, path)` / `append_candidate_history_snapshot(source, limits, history_id, path)` construye un candidato validado OSTFP con el archivo de entrada almacenado en el nuevo ID de historia y la ruta de miembro. Devolve el archivo original, el archivo de salida y su identidad, y el ID de historia. Para un paquete con pruebas incorporadas, utilizar `appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)` / `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`. Ofrece un nuevo ID para cada función de prueba activa. El resultado incluye los bytes de prueba sustituidos y el rendimiento validado. La restauración del punto de verificación devuelve el archivo de entrada, incluyendo su evidencia original.

<a id="candidate-ostfp-manifest-title-and-evidence"></a>
## Candidato OSTFP Manifiesto título y evidencia

`replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)` / `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)` Cambiar el título del Manifiesto de un candidato OSTFP. Ofrece un nuevo ID único para cada papel de prueba incorporado. El límite de byte del documento se aplica a cada miembro de la prueba reexpreso.

El resultado contiene los archivos de salida originales y validados. Cada uno `reissued` La entrada incluye el papel, la ruta de miembro, los antiguos y nuevos IDs, la identidad de byte nueva y los bytes de evidencia originales. El Score y otros miembros mantienen sus bajos exactos. Se rechaza un título inalterado o una tarjeta de identificación incompleta. Salva los devueltos `output` Batas para persistir la edición.

<a id="byte-and-identity-apis"></a>
## Bite y identidad APIs

| TypeScript | Python | Significado |
|---|---|---|
| `SDK_VERSION` | `SDK_VERSION` | `0.1.0`. Python expone la versión de distribución como `__version__ = "0.1.0"`. |
| `ByteSequence.capture(source, maxByteLength)` | `ByteSequence.capture(source, max_byte_length)` | Retenir contenido original inmutable después de aplicar un límite de byte explícito. |
| `sequence.byteLength` | `sequence.byte_length` | Completa cuantía de bytes, independientemente de la longitud del texto o de la cuantía de frame audio. |
| `sequence.copyBytes()` | `sequence.copy_bytes()` | TypeScript devuelve una nueva array de bytes mutibles; Python devuelve inmutable `bytes`. Tampoco permite el acceso mutable a los contenidos almacenados. |
| `sequence.copyRange(offset, length, maxResultBytes)` | `sequence.copy_range(offset, length, max_result_bytes)` | Copia de byte limitada local, intervalo `[offset, offset + length)`. |
| `await sequence.identify()` | `sequence.identify()` | SHA-256 y el número de bytes completo exacto de la imagen de fotos retrasadas. |
| `await identifyBytes(source, maxByteLength)` | `identify_bytes(source, max_byte_length)` | Capturar la entrada y luego identificarla. |

La entrada de TypeScript es un espacio local `Uint8Array` Vista de la red, apoyada por ordinario `ArrayBuffer`, incluido el descuento y la longitud de la vista. Un Node Buffer satisface esas condiciones cuando se apoya por el almacenamiento local ordinario. El almacenamiento compartido o extranjero está deliberadamente fuera de este alcance inicial. El contenido original se captura de forma sincronizada antes de que se espera la digestión devuelta.

Python acepta con exactitud `bytes` y `bytearray`· no codifica implicitamente el texto o acepta los exportadores de buffer arbitrarios. `bytes` El contenido puede ser reutilizado internamente porque es inmutable. Un bytearray se convierte en bytes inmutables. El llamador impide la modificación concurrente durante la captura; esta API no proporciona una sincronización de memoria compartida primitiva.

Las cuentas deben ser integradas en `0..9007199254740991`. Los booleanos de Python se rechazan como cuentas, que coinciden con el requisito de JavaScript para integradores seguros numéricos reales. El límite de captura solicitado se verifica antes de copiar. Se rechaza un rango fuera de la fuente completa; el comportamiento de deslizamiento de Python/JavaScript no debe silenciosamente acercarlo. Se permite un rango de longitud cero exactamente al final. El límite de rango de salida limita la copia devuelta, no la imagen completa ya conservada.

Estas rutinas asignan copias de byte completas, y las fallas de asignación del sistema operativo permanecen posibles. No son lectores de streaming, solucionadores de paquetes o garantías de recursos ilimitados. JavaScript Web Crypto y Python hashlib implementan hashing; los primitivos criptográficos no se reimplementan aquí.

<a id="identity-value"></a>
## Valor de identidad

El resultado de TypeScript es un objeto congelado:

```json
{
  "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
  "byteLength": 3
}
```

Este ejemplo identifica los bajos exactos `61 62 63` en el hexadecimal. No es un proyecto de OSTF.

Python devuelve un congelado `ArtifactIdentity(sha256, byte_length)` Objeto de datos. `identity.as_dict()` devolver un nuevo diccionario plano utilizando `byteLength` para intercambiar con el resultado de TypeScript. Ningún tipo de medios, locador, propiedad, autoridad, validez de formato o la editabilidad de audio se deriva de un digesto.

El espacio blanco JSON, el orden y el escape de la grabación permanecen parte de los bytes originales. Los valores JSON parsed iguales pueden tener diferentes identidades. Una futura API de nivel superior debe conservar la identidad de byte original separadamente de la igualdad semántica y de cualquier representación canónica explicitamente especificada.

<a id="core-and-ostfp-inspection"></a>
## Inspección Cuerpo y OSTFP

| TypeScript | Python | Ámbito |
|---|---|---|
| `replaceOstfpScoreTitle(source, expected, title, limits)` | `replace_ostfp_score_title(source, expected, title, limits)` | Reemplaza el título de la puntuación y la digestión de la puntuación Manifest, preservando los bajos de activos locales declarados y los descriptores vinculantes. Apoya los paquetes sin activos externos o metadatos opacos de Manifest, y con compañeros apoyados Production 0.7, Expression 1.0 y Portable DSP 1.0. Actualizan sus pines de puntuación, declarados pines de expresión y producción de DSP, y digestiones de documento Manifest. Los datos del modelo de producción de audio, las extensiones de alojamiento, los informes de expresión, las alternativas de renderización de DSP y las extensiones opacas requieren una revisión. Retorno almacenado ZIP32 o los bajos originales para un título inalterado. El tipo es asíncrono. |
| `replaceOstfpScoreSubtitle(source, expected, subtitle, limits)` | `replace_ostfp_score_subtitle(source, expected, subtitle, limits)` | Reemplaza un subtitulo de puntuación existente en OSTFP bajo los mismos límites de compañero y de producción que el autor de título. Requiere la identidad del paquete original y conserva los activos locales y los vínculos. El tipo es asíncrono. |
| `previewOstfpScoreSubtitleEdit(source, subtitle, limits)` | `preview_ostfp_score_subtitle_edit(source, subtitle, limits)` | Devolve la previsión de subtitulos de los resultados con los mismos indicadores de digestión afectados, los caminos de revisión y la evaluación de salida de ZIP32 almacenada como la previsión del título del paquete. Requiere un subtigo existente. El tipo es asíncrono. |
| `replaceMinimalOstfpScoreTitle(source, expected, title, limits)` | `replace_minimal_ostfp_score_title(source, expected, title, limits)` | Produce almacenado ZIP32 para un título cambiado en un OSTFP de tres miembros sin documentos, activos, vinculaciones o datos opacos Manifest. La identidad del paquete debe coincidir. Reemplaza el token de título de la puntuación y la digestión de la puntuación Manifest. Un título inalterado devuelve los bytes originales. El tipo es asíncrono. |
| `previewOstfpScoreTitleEdit(source, title, limits)` | `preview_ostfp_score_title_edit(source, title, limits)` | Retorna la identidad del paquete, la previsión de los resultados, los indicadores digestivos afectados y los caminos que requieren revisión. No-op previstas tienen impactos vacíos y listas de revisión. Cada impacto incluye la digestión objetivo resultante (resultandoSha256 / resultando_sha256) cuando la revisión es innecesaria. De lo contrario, la propiedad está ausente en TypeScript y None en Python. Para un editor que no tiene caminos de revisión, la previsión informa de la longitud de byte ZIP32 almacenada y si excede ZIP32 o los límites de salida configurados (enregistradoZip32ByteLongth / storedZip32ExceedsLimits, stored_zip32_byte_length / stored_zip32_exceeds_limits). La asignación de ZIP y la computación CRC sólo ocurren cuando se escribe. El tipo es asíncrono. |
| `previewCoreTitleEdit(source, title, limit)` | `preview_core_title_edit(source, title, limit)` | Devolve las identidades de byte originales y resultantes, el título anterior y propuesto, y cambia JSON Pointers. No-op previstas de retorno identidades iguales y una lista vacía de indicadores. El tipo es asíncrono. |
| `replaceCoreTitle(source, expected, title, limit)` | `replace_core_title(source, expected, title, limit)` | Retorna nuevos standalone Core 5.4.0 bytes, reemplazando solo el `/song/title` Valor del token. `expected` Es el original SHA-256 y la longitud de byte. Incrementar las diferencias `SDK.STALE_ARTIFACT`. La llamada de TypeScript es asíncrona. |
| `replaceCoreSubtitle(source, expected, subtitle, maxByteLength)` | `replace_core_subtitle(source, expected, subtitle, max_byte_length)` | Sustituye la cadena existente en /song/subtitle en un Core 5.4.0 independiente. Requiere la identidad original. No admite la ausencia de subtítulo. La versión TypeScript es asíncrona. |
| `addCoreSubtitle(source, expected, subtitle, maxByteLength)` | `add_core_subtitle(source, expected, subtitle, max_byte_length)` | Insertar un subtítulo ausente después del token de título. Requiere la identidad original. Un subtítulo existente causa un error. |
| `removeCoreSubtitle(source, expected, maxByteLength)` | `remove_core_subtitle(source, expected, max_byte_length)` | Elimina un subtitulo de la línea existente y una comma adyacente. Requiere la identidad original. Un subtítulo ausente no está apoyado. |
| `previewCoreSubtitleAddition(source, subtitle, maxByteLength)` | `preview_core_subtitle_addition(source, subtitle, max_byte_length)` | Previsiones añadiendo un subtítulo perdido. Reportaje nulo / Nuno para el valor anterior. |
| `previewCoreSubtitleRemoval(source, maxByteLength)` | `preview_core_subtitle_removal(source, max_byte_length)` | Eliminar un subtítulo existente. Reportaje nulo/no por el valor resultante. |
| `addOstfpScoreSubtitle(source, expected, subtitle, limits)` | `add_ostfp_score_subtitle(source, expected, subtitle, limits)` | Adiciona un subtítulo de puntuación perdido y actualizaciones que soportan los vínculos digestivos de OSTFP. |
| `removeOstfpScoreSubtitle(source, expected, limits)` | `remove_ostfp_score_subtitle(source, expected, limits)` | Elimina un subtitulo de puntuación existente y actualiza los vínculos digestivos de OSTFP apoyados. |
| `previewOstfpScoreSubtitleAddition(source, subtitle, limits)` | `preview_ostfp_score_subtitle_addition(source, subtitle, limits)` | Reporta el impacto del paquete de la inserción de un subtitulo de puntuación ausente, incluidos los digestivos afectados, los caminos de revisión y el tamaño de la salida de ZIP32 y los límites donde esté disponible. |
| `previewOstfpScoreSubtitleRemoval(source, limits)` | `preview_ostfp_score_subtitle_removal(source, limits)` | Reporta el mismo impacto del paquete para eliminar un subtitulo de puntuación existente. El subtitulo resultante es null / None. |
| `previewCoreSubtitleEdit(source, subtitle, maxByteLength)` | `preview_core_subtitle_edit(source, subtitle, max_byte_length)` | Retorna valores anteriores y propuestos, identidades originales y resultantes, y el indicador cambiado cuando el valor difiera. Comparte las reglas de sustitución con el escritor. El tipo es asíncrono. |
| `inspectCore(source, maxByteLength)` | `inspect_core(source, max_byte_length)` | Estándalo OSTF Core 5.4.0. regreso `format`, `version`, `title`, `ppq` y `original`. |
| `inspectOstfpPrefix(source, maxByteLength)` | `inspect_ostfp_prefix(source, max_byte_length)` | Reconoce los dos primeros registros locales ZIP por nombre y verifica el mimetipo almacenado. regreso `scope: "local-header-prefix"` y `original`. |

Ambos APIs devuelven registros de inspección inmutables. `original` Es una `ByteSequence` sobre la entrada suministrada completa. La inspección del núcleo verifica estrictamente la sintáctica UTF-8, JSON, las claves duplicadas decodadas, la raíz cerrada, el tipo de título, PPQ y los tipos de array requeridos. Otros campos, incluido el contenido de la extensión, permanecen en los bytes originales. No se exponen objetos parsados. La inspección limita a 64 contenedores JSON y a 128 caracteres. Rejee el sobreflujo, el subflujo no cero, la magnitud por encima del límite de integrador seguro y la rotación a un ente. Los detalles del esquema, las semánticas de la música y las referencias de los recursos requieren controles adicionales.

La inspección de prefixo ZIP comienza a cero y soporta un mimípio almacenado cuyas longitudes están en su cabeza local. La carga de pago manifiesta, el directorio central, el CRC, los caminos de miembro, los límites de expansión y los vínculos de recursos están fuera del alcance de este punto de entrada. Este resultado no lleva ninguna versión Manifest o reclamación de complemento.

| Código | Significado |
|---|---|
| `SDK.INVALID_JSON` | Invalida UTF-8, síntesis JSON o BOM líder. |
| `SDK.DUPLICATE_KEY` | Un objeto JSON repite un nombre de miembro descifrado. |
| `SDK.NUMBER_RANGE` | El control de gama numérica o exactitud integral no ha sido realizado. |
| `SDK.INVALID_STRUCTURE` | El campo de núcleo comprobado está ausente, desaclarado en la raíz, o incorrectamente grabado o clasificado. |
| `SDK.UNSUPPORTED_FORMAT` | Diferencias de familia/versión de núcleo o banderas de mimípio no apoyadas. |
| `SDK.INVALID_PACKAGE_HEADER` | El prefixo de OSTFP verificado es malformado o truncado. |

[Manual de desarrollador](DEVELOPER_GUIDE.ja.md)

<a id="manifest-and-member-inspection-scoped-validation-and-projection"></a>
## Manifiesto y inspección de los miembros, validación y proyección descoberta

| TypeScript | Python | Resultado |
|---|---|---|
| `await inspectOstfp(source, limits)` | `inspect_ostfp(source, limits)` | Ámbito `manifest-member-bindings` para Manifest 1.4.0 con el Core 5.4.0 activo. |
| `inspection.inspectPreparedSessionRoute()` | `inspection.inspect_prepared_session_route()` | Retorna el ID de plan de la snapshot preparada, Visit ID, índice de anchor basado en cero y ruta de puntuación final. Volverá nulo o Nuno cuando el paquete no tiene una snapshot preparada. |
| `inspection.readMember(path)` | `inspection.read_member(path)` | bits inmutables exactos de un miembro de archivo verificado, incluidos `mimetype` o `manifest.json`. |
| `inspection.resolveResource(documentPath, resourceKind, resourceId)` | `inspection.resolve_resource(document_path, resource_kind, resource_id)` | Bytes de activos locales exactos para una vinculación explícita. Un miembro ausente o un ascenso vinculante `SDK.UNRESOLVED_RESOURCE`. |

Por ejemplo, el coeficiente declarado por `dsp.json` Con el Tuple `("dsp.json", "dspResource", "coefficients")`. Todos los tres valores seleccionan el Manifiesto vinculante. La lectura del miembro de los activos utiliza directamente su camino ZIP y todavía puede tener éxito cuando el tuple no tiene ninguna vinculación. Si los puntos vinculantes a un miembro cuyo SHA-256 se distingue de la declaración de coeficiente, la inspección del paquete del candidato lo rechaza con `SDK.INVALID_MANIFEST`.
| `validateCandidateAudioTakeGroups(source, limits, maxChecks?)` | `validate_candidate_audio_take_groups(source, limits, max_checks=100000)` | Race la selección de Audio Take Group y auditoría de cultivo en el candidato OSTFP 2.0.0 con Core 6.0.0. Utiliza la misma forma de diagnóstico y límites que el lector fijo. |
| `validateOstfpAudioTakeGroups(source, limits, maxChecks?)` | `validate_ostfp_audio_take_groups(source, limits, max_checks=100000)` | Ámbito `ostfp-audio-take-group-selection`. Página de documento de producción, JSON Pointer, código de diagnóstico y ID del sujeto, con una bandera de presencia de producción separada. El trabajo opcional limita los déficits a 100.000. El Validador también informa de la primera transición, sobrecarga de salida o fracaso de fade por Audio Comp, o un diagnóstico predecesivo si los metadatos de mapa invalidos impiden la verificación. La primera emisión de metadatos de fado o marco por Región gestionada indica su campo afectado, o el marco declarado del activo. Los diagnósticos del campo de activos compartidos se deduplican. Las discrepancias de cultivo limitadas apuntan a la Región de salida o su gananciaDb campo y llevar cropCheck (Python: crop_check). Una diferencia de fase puede reflejar el círculo fracional-frame. Salvar sobrerides report duplicados pares, visitas o compos finitos no resueltos, selectores de fuente inadecuados y ramas no interseccionadas. La política en vivo, el historial, el ancho de sección, la toma parental, el intervalo de toma, el mapa comp y los diagnósticos de rendimiento materializados utilizan el mismo límite de trabajo. Los errores de paquete estructural y los fallos de límite de trabajo permanecen errores de SDK. |
| `validateCoreTakeGroups(source, byteLimit, maxChecks)` | `validate_core_take_groups(source, byte_limit, max_checks)` | Ámbito `core-take-group-identities`. Retorna los códigos de inspección y diagnóstico del núcleo con JSON Pointers para los IDs de grupo, los referencias de tracción del propietario, los IDs de Comp locales, la selección activa salvada, las políticas en vivo, la historia de la selección, los anchores de la sección, las tomas parciales, la separación de intervalo de propiedad y la partición de mapa de Comp, la selección de fuentes, y la presencia de salida materializada, la propiedad y las banderas salvas, los enlaces de nota, las puertas de salida elegibles que intersectan silencio explícito, los límites de visita finitos salvados, y los conflictos de selección y propiedad de Clip Choice. La adhesión a Clip de grupo se informa como una interpretación no resuelta, y se conservan las referencias estales o inofensivas. Las referencias de dependencia de alcance y duplicado se verifican para todos los estados de Clip Choice. Las dependencias de objetos actuales se resuelven por el tipo y la identificación salvados para todos los tipos de core 5.4 ref, incluyendo recursos, slots sonoros, kites de tambor, créditos, contribuyentes, biblioteca de frases, generación, origen y interacciones conjuntas. Los fallos estructurales y de límite de recursos provocan errores de SDK. |
| `validateCoreSongReferences(source, limit)` | `validate_core_song_references(source, limit)` | Ámbito `core-song-references`. Verifica los nombres de seguimiento de la melodía primaria/ordenada, el documento lírico primario, la unicidad del ID del objetivo y la adhesión primaria. |
| `validateCoreVocalReferences(source, limit)` | `validate_core_vocal_references(source, limit)` | Ámbito `core-vocal-references`Comprueba documentos Lyrics y Voices locales, propietarios de Voice y referencias de VocalPerformance en Core 5.4.0, 6.0.0-draft.1 y el candidato 6.0.0, independientemente de Special Tracks. Devuelve los ID en orden de declaración y conserva los bytes originales. Los lectores candidatos de Core y OSTFP rechazan referencias vocales sin resolver incluso si no hay perfil Special Tracks. |
| `validateCoreSpecialTrackReferences(source, limit)` | `validate_core_special_track_references(source, limit)` | Ámbito `core-special-track-references`. Verifica las referencias locales de vocales, vocales y chorales, vocales y vocales en 5.4 core. Verifica los ID de los rasgos especiales contra las declaraciones centrales indexadas, incluidas Notas y Visitas. Retenen los bajos ciertos. |

El estándar OSTFP Validator y standalone Core CLI reportan fallos de tracciones especiales en `special-tracks` Después de tomar los controles de grupo. Para la línea de base 5.4.0, se reportan referencias vocales de núcleo peligroso en los puntuaciones sin rasgos especiales en `core-vocal-references`. La validación exitosa continúa a Interchange. Un informe fallido de OSTFP mantiene el archivo de entrada exacto y el proyecto inspeccionado.

Los mensajes de colisión de identidad identifican la declaración básica de JSON Pointer. Las declaraciones verificadas incluyen Templates de frases y instantes, roles de presentación y grupos y candidatos de Clip Choice. Las notas y las referencias de la localidad del modelo no introducen declaraciones de todo el núcleo.
| `projectOstfpToScore(inspection)` | `project_ostfp_to_score(inspection)` | Una proyección de puntuación explícita-sólo con puntuación de salida exacta, paquete original separado, caminos omitidos de archivo-membro y IDs de activos externos no resueltos. |

Obligatorio `OstfpLimits` Los campos son `maxArchiveBytes`, `maxMembers`, `maxExpandedBytes` (Python utiliza el Snake_case) El número de miembros incluye directorios, mimetipo y Manifiesto. El límite ampliado suma los tamaños declarados de todos los miembros y cada miembro inflatado debe producir exactamente su longitud declarada. Estos presupuestos se aplican después de que el llamador haya suministrado el buffer de byte. TypeScript necesita Web Crypto y un decodificador de deflación crudo alojado para los miembros comprimidos.

El resultado lista las declaraciones de recursos no vinculados como unboundResources (Python: unbound_resources). Cada entrada inmutable denomina la ruta del documento, el tipo de recurso y el ID de recurso. Estas entradas no tienen un vínculo explícito en el paquete. Sus locadores nunca son capturados, y su ausencia sola no determina si cualquier operación los requiere. El lector también verifica los ID de declaración de recursos para la unicidad dentro de cada documento, la presencia de URI, el tipo o propósito específico de la familia, los metadatos de byte requeridos y el gráfico de dependencia de la fuente de reproducción para los objetivos, duplicados y ciclos desaparecidos.

El resultado también informa de recursosUses (Python: resource_uses) para los sitios de referencia Expresión y DSP portátil seleccionados. Las entradas exponen el documento de fuente y JSON Pointer, documento objetivo (o nulo), tipo de recurso/ID y un estado: limitado, indefinido, inexplicado, mal-kind, falta-producción o falta-producción-pin. Estas son observaciones por referencia. Una entrada con un pin de producción explícitamente contradictorio todavía fracasará la inspección. La vinculación significa que el objetivo tiene una vinculación Manifest explicitamente verificada. Las referencias de DSP también incluyen dspGraphId y metadataIssues (Python: dsp_graph_id y metadata_issues). Filtrar por un ID explicitamente elegido en dspGraphIds / dsp_graph_ids para inspeccionar que el gráfico necesita recursos directos, incluidos los gráficos sin referencias de recursos. Los refs de expresión y los refs alternativos de rendimiento tienen un ID gráfico nulo. Los códigos de emisión de metadatos son coeficiente-bit-longitud, tasa de muestra, canales de audio y rango de marco fuente y rango de muestreo. Estos comparan las declaraciones en los sitios de uso apoyados contra las declaraciones de destino que coinciden, incluso cuando los bytes son indefinidos. No certifican contenido coeficiente, medios decodados, selección de gráficos, cierre transitiva o disponibilidad de procesamiento. Todos los gráficos escritos son escaneados, incluyendo gráficos inactivos.

El resultado incluye portableDeviceDependencies (Python: portable_device_dependencies) para los dispositivos de producción que seleccionan explícitamente el portátil. Cada elemento tiene el ID del dispositivo, el ID de gráfico, las banderas autorizadas activadas/bypass, el estado, los usos de recursos gráficos y los ID de nodo de la salida-predecesor. Mapped significa que el gráfico, el rol, la pino de producción y la pista del punto final limitado están de acuerdo. Los dispositivos con discapacidad no reportan dependencias de procesamiento. Los dispositivos habilitados actualizados mantienen todos los usos de recursos gráficos registrados. Los gráficos perdidos, los errores de rol, la falta de pin de producción, las conexiones inadecuadas y los ciclos instantáneos se reportan por separado. La inspección verifica los tipos y anchoes de señal de entrada y nodo, los puertos nombrados y requeridos, la unicidad del punto final, una única salida de audio y la acíclicidad después de cortar los lados entrantes a los nódulos de retraso válidos explícitos. Este control incluye nodos desconectados de la salida. La lista de predecesores nunca envía los usos de recursos de un gráfico seleccionado. No se produce ningún horario de ejecución o automatización temporal. Un gráfico mapeado lleva un informe de rotación. Verifica la propiedad única a través de los dispositivos de canalIds y la anchura de slot efecto/utilidad. Se informa de cada cadena lateral autorizada por el objetivo exactoPortId, rechazando puntos finales inaccesibles, objetivos duplicados, fuentes del mismo canal o principal, objetivos no efectivos, y amplitudes declaradas equivocadas en el resultado de la ruta. Los portos de la cadena lateral gráfica requeridos que carecen de una conexión activada válida aparecen en los portos de la cadena lateral requeridos (Python: missing_required_sidechain_port_ids). No aparecen las cadenas laterales no conectadas opcionales. Routing sólo inspecta las declaraciones y no evalúa mute, señal de tap, ciclos de rotación o automatización.

Cuando un documento de producción actual está presente, la producciónRouting (Python: production_routing) informa el gráfico de dependencia del canal declarado. Los edges distinguen la salida normal, el envío y la cadena lateral; cada uno incluye sus puntos finales y la bandera autorizada en su caso. Problemas que llevan a los punteros y códigos JSON relacionados con la producción. El gráfico incluye los mensajes discapacitados y las cadenas laterales porque se escribe la topología subyacente. Un ciclo confirmado en los lados resueltos toma precedencia; si no se encuentra ningún ciclo pero existen problemas de ruta, el cicloStatus es indeterminado. No se realiza verificación portuaria nativa, evaluación de tapas, compensación del retraso, evaluación de la automatización de los canales o plan de reproducción en vivo.

El informe de reproducción lista los requisitos directos de Production Audio Region para la selección por defecto salvada; es cero cuando Production está ausente. Las regiones ordinarias no mutadas y las fuentes materializadas del Comp salvado se verifican para la propiedad de canal de pista, tipo audioSource, rango de marco de fuente declarado y vinculación de paquete explícita. Rexión ordinaria mutada, los candidatos tomados y las entradas de Comp inactivas se mantienen y se reportan como no es necesario para esta visión limitada. Se reportan conflictos de selección o declaraciones ausentes. Lea esto junto a portableDeviceDependencias para los recursos DSP seleccionados. Visit/live sobreplays, la automatización de canales y regiones, la rotación efectiva, los bytes descodificados y todas las dependencias de reproducción transitorias permanecen fuera del informe.

Cuando la Producción está presente, almacenadosRenderers (Python: stored_renderers) informó de los activos estatales declarados y las asociaciones retenidas-render. El estado nativo verifica el descriptor de plug-in y el propósito del activo y la vinculación explícita en el paquete. requeridoBySavedSelection es válido para un estado declarado de un dispositivo nativo activado, incluido un dispositivo bypass activado; el estado nativo conservado de un dispositivo seleccionado por portátil se informa separadamente de sus dependencias DSP. No se carga ningún plug-in. Las alternativas retenidas verán el pin de producción, las referencias del dispositivo/graf/channel-source, las coordenadas de cobertura seguras, el audioSource binding y los ID de fuente de la región. salvadoRegionIds indica elegibilidad bajo la selección de Región/Comp salvada solo. Los registros alternativos nunca permiten, suprimen o sustituyen la reproducción, y el informe no certifica la cobertura de tiempo, la equivalencia acústica o la disponibilidad de un real render.

inspectAudioVisit(planId, visitId, maxChecks) (Python: inspect_audio_visit) inspecta uno exactamente ordenadoFinite Score Visit con Producción. Devuelve los IDs de Grupo Take, el ID Comp seleccionado o null y la fuente de selección (salvo o visita), más las líneas de Tick de fuente para las Regiones ordinarias elegibles y la salida materializada seleccionada. Cada esquina denomina su Región, activo de fuente, índice de segmento de fuente basado en cero y intervalo Tick de fuente medio abierta. El llamador limita las intersecciones de grupo/segmento y región/segmento y los pasos de integración del ritmo con maxChecks. La llamada deja las banderas salvas y el paquete original sin cambios. Se rechaza la selección de regiones salvas inconsistentemente, los segmentos de fuente no resueltos o superlápidos y las superridas ambiguas o no intersectantes para la visita solicitada. No se aplica a la política en vivo libre, implementación de pista de núcleo, automatización de producción, conversión de marco/fade, o DSP.

inspectLiveAudioComp(groupId, opciones) (Python: inspect_live_audio_comp(group_id, **Opciones)) resuelve un lanzamiento libre sin estado persistente. Los modos apoyados son fijos, manuales, ciclos, aleatorios y pesados. Default o faltando LiveSelection está fijado. Dale un ID de Comp manual (o null/None para silencio), un Índice de lanzamiento basado en cero, o una unidad uniforme que ofrece el llamadorDraw en [0,1], conforme a la política. Un índice de lanzamiento / descenso o un manual que no está disponible Comp devuelve la selección salvada con una razón de retroceso. Los candidatos autorizados invalidos, los valores de los llamadores invalidos y las selecciones regionales salvas inconsistentemente aumentan los diagnósticos. Los ID de la Región materializados devueltos no los permiten ni los lanzan. La API no crea capturas aleatorias ni modifica las opciones de Visit finitas.

Los informes de Visit finitos incluyen tramos con límites de origen, límites relativos a Visit desde cero y marcadores visit-entry, continuous o hard-cut. continuous solo indica adyacencia en el origen dentro del mismo Visit. Cada corte conserva límites relativos al Visit, desplazamientos y duración originales de la Region para mantener la coordenada del fundido. En fit, phase da la coordenada exacta de fotograma decodificado como numeradores inicial y final y denominador común, en cadenas. En native integra el tempo original de Score desde el comienzo de la Region, incluido el tiempo saltado. Con la frecuencia audioSource de Production y un mapa válido, devuelve dos fracciones reducidas y un estado de agotamiento. El cálculo native y el recorte Comp integran los tokens BPM decimales exactos del Core original. Numeradores y denominadores reducidos intermedios tienen un máximo de 4096 bits. Metadatos o tempo inicial ausentes, mapas inválidos o desordenados y límites de precisión tienen estados separados. El agotamiento se coteja con la ventana declarada sin decodificar ni recortar el tramo. No se produce ganancia de envolvente, redondeo de muestras, estiramiento ni audio.

inspectProductionAutomation(sourceTick) (Python: inspect_production_automation(source_tick)) evalúa cada línea de producción autorizada en un único Tico de puntuación original. Las líneas de resultados identifican el hilo y el objetivo exacto, con estado estático, punto, lineal, mantenido, sin solución-baseline o fuera-región. Antes del primer punto, se utiliza una propiedad estática tipificada cuando está disponible; los valores de parámetros del dispositivo opaco permanecen nulos/inresolvidos. Una línea de la Región es inactiva fuera de su vida medio abierta. Las Regiones de Take/Comp gestionadas no pueden ser dirigidas. Las líneas malformadas, los objetivos ambiguos, los valores fuera del dominio y los puntos/targets duplicados hacen que se diagnostique. Un punto de dispositivo explícito es una declaración normalizada, con la disponibilidad de los parámetros de plug-in que se deja al anfitrión. Las solicitudes no llevan estado entre Ticks y no emiten eventos ni modifican Regiones.

inspectPlaybackAt(sourceTick) (Python: inspect_playback_at) sobrepasa la automatización boolean Source-Tick en la selección de Comp salvado sin modificar las banderas almacenadas. En la lista se encuentran las Regiones cuya vida de autor contiene el Tick, su Región efectiva y las banderas mute de los canales de posesión, y las verificaciones directas de audioSource para las Regiones no mutidas elegibles. El mute de canal se informa por separado porque una cadena lateral puede seguir consumindo la fuente. También devuelve las banderas activadas/bypass del dispositivo efectivo y las DSP portátiles reevaluadas y los requisitos declarados del país nativo. Los dispositivos activados de los parados conservan sus requisitos. El subreporte de itinerancia conserva la bandera y etiquetas declaradas que pasan cada extremo resolto, discapacitado, mutado o no resolto en el Tick solicitado. Se aplica a enviar automatización activada y fuente mute a los lados audibles, y se aplica a seguimientoMute y dispositivo de destino habilitar a las cadenas laterales. Las puertas laterales portátiles requieren un slot y un puerto mapeado; la disponibilidad del puerto nativo no está resuelta. Sidechains nunca contribuye a masterPathChannelIds, que lista posibles caminos principales después de las puertas locales y es cero para declaraciones invalidas o ciclicas. El informe de ruta incluye un subreporte solo cuando la ruta declarada es usable. Se lista los canales de fuente seleccionados, su subset con un camino audible para dominar después de mute, y las cadenas laterales que pasan localmente con una posible fuente de corriente superior seleccionada. Solo bus accesibilidad utiliza la salida y habilita los envíos antes de mute; las cadenas laterales nunca seleccionan fuentes. El informe no evalúa los señales de tap real, visitas/surridas en vivo, exhausción del marco de fuente, disponibilidad del render o audibilidad de la salida.

Para saber si el fader afecta al envío, lee `tapPoint` (`tap_point` en Python). Proviene del indicador guardado `preFader` y está disponible aunque el envío esté deshabilitado. Una ruta de salida no tiene punto de toma. [Ejemplo de congelación MIDI y envíos](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

inspectVisitPlayback(planId, visitId, visitTick, maxChecks) (Python: inspect_visit_playback) combina un finito Visit-relative Tick con Inspección de reproducción de producción. El Tick solicitado debe estar dentro de la Visita, excluyendo su final. El resultado de la visita contiene el mapa del segmento, las opciones de grupo interseccionadas y las líneas de un clic en la posición deseada. El resultado de reproducción utiliza la fuente original Tick, incluida la automatización y la ruta local. Un explicado Visit Comp override reemplaza sólo la elegibilidad de mute de salida gestionada para esta consulta. Las etiquetas de selección de la región todavía identifican las clasificaciones salvas; el estado efectivo de mute y predecesor de fuente refleja el sobreplato. El mute de la Región Ordinaria permanece sujeto a la automatización. Los scoreTracks (Python: score_tracks) informan el inventario de la habilitación del rastro, la realización explícita de la parte de la visita o del plan, la vinculación opcional del canal de rastro de producción y las banderas del canal Solo/master-path cuando se conoce. entrada fija identifica sólo la elegibilidad del nivel de rastro; abierta requiere la realización externa y no especificada permanece sin solución. Los rasgos de núcleo desactivados no cambian las Regiones de Producción de Audio. El informe de eventos fija / eventos fija incluye puertas de notas autorizadas activas y referencias MIDI exactamente en la fuente solicitada Tick para las pistas fijas apoyadas. Las puertas incluyen fuentes de ataque / lanzamiento, inicio, corte y banderas condicionales. Se excluyen Clips/Notes con discapacidad y notas de probabilidad cero; las probabilidades nunca se muestran. Los eventos MIDI dirigidos identifican puertas de destino activas, condicionales o inactivas. Las pistas de núcleo fija utilizan los Clips de Comp materializados de la selección salvada o el plan/visit exacto, incluyendo un cero explícito para silencio. Los Clips de candidato permanecen excluidos, y las banderas almacenadas se conservan. La consulta verifica la propiedad de los miembros, los intervalos, las banderas salvadas y la presencia de salida para los Comps de fuente. Se verifica para superlapping Clips candidate dentro de un Take, superlapping Clips de salida dentro de un Comp, superlapping grupos en el mismo Track, y Clips no gestionados intersectando un grupo. Se permiten intervalos medio abiertos. Un anchor de sección opcional debe resolver de forma única y intersectar el grupo Take. Un padre opcional Take debe resolver en el mismo grupo y su ancestración debe ser acíclico. Para los rasgos fijos inspeccionados, todos los rasgos del grupo de toma de núcleo salvos deben nombrar pares de Plan/Visit finitos únicos, intersectar el rango del grupo con un segmento de fuente seleccionado real y nombrar un Comp en el mismo grupo o especificar cero. Sólo la pareja deseada afecta a los eventos reportados. La Inspección de Visitas Core también verifica todos los Grupos de Tomada de Core para IDs de grupo únicos, Tracks de propietario válidos y Comps activos o nulo explícito. El inventario de reproducción de audio de producción diagnostica canales de grupo de toma inadecuados y los IDs comp activos salvos no resueltos antes de la visita de audio o la resolución en vivo. Los candidatos de política en vivo salvos deben referirse a los Comps locales actuales y cumplir con las reglas de peso específicas de modo. El historial de selección requiere un aumento estricto de los valores de secuencia y puede conservar los ID de Comp eliminados. Ni la política en vivo ni la historia proporcionan una selección final de Visit. La inspección de Audio Visit también valida todas las superridas de Production Audio Take Group salvadas, incluyendo sus IDs de Audio Comp local en grupo. Un sobrepase en otro Visit no afecta a los discos de audio solicitados. Los anchores de la sección de Audio Take Group deben resolver de manera única y intersectar el grupo. Los tomos parentescos deben resolver dentro del mismo grupo de tomos de audio, sin ciclos. Los intervalos de la Región del candidato dentro de un Audio Take deben ser desajustados. En el mismo canal, las ramas de Audio Take Group deben ser desjuntas, y las Regiones no gestionadas deben permanecer fuera de esas ramas incluso si son mutadas. La inspección de Audio Visit también verifica los mapas de Audio Comp completos y ordenados para todos los Grupos de Producción de Audio Take, incluidos los Comps inactivos. Los segmentos de fuente deben corresponder a una Región de audio del llamado Take y ajustar su intervalo. Una Comp totalmente silenciosa debe tener un rendimiento vacío y no hay transiciones. Las ventanas de transición deben contener estrictamente una unión entre los diferentes candidatos de fuente, se ajustan a ambos candidatos y a su espacio de selección vecino, y sean desajustados. Sólo la salida renderizada permite las transiciones igualPower o personalizadasRendered. Para las regiones de salida, cada sobrelap debe corresponder exactamente a una transición lineal declarada, con el fade-out y el fade-in que sale equivale a la longitud de la sobrelap. Cada ventana declarada necesita una cubierta de encendido. Las Regiones de Candidato y Despuesto Comp, incluyendo las Regiones de Despuesto, deben adaptarse al Grupo Take, mantener la duración total de la fade dentro de la Región y seleccionar una ventana de marco positiva dentro del anuncio de audioSource frameCount. Estos controles utilizan metadatos. Audio Visit cropChecks (Python: crop_checks) informa exactamente, diferente o no resuelto para los resultados de la Comp en modo regional. Las salida sin transición contenidas en una selección de fuentes se comparan con ese candidato: se usa las razas exactas de fase y tasa, y los nativos utilizan posiciones de marco integradas y límites de exhausción. diferios reportan una diferencia de la comparación ideal, incluyendo posible redondeo fraccional. gainStatus (Python: gain_status) comparará separadamente el candidato almacenado y el resultado ganadoDb. idealFrameRange (Python: ideal_frame_range) expone el inicio y fin ideales como números exactos y líneas denominadores cuando se pueden calcular, como los campos nombrados en TypeScript y un par ordenado en Python. Un denominador distinto de 1 expone un punto final fraccional. fadeStatus (Python: fade_status) informes exactos o diferentes cuando los rampas completos del candidato o el espacio plano pueden ser representados por los campos de la región de salida. no representable significa que la cosecha incluye sólo una parte de un rampo original. no resuelto significa que la cosecha se encuentra fuera del espacio único-candidato, libre de transición inspeccionado. El informe no asigna una regla de redondeo o certifica la salida renderizada o la decodificación de audio. Cada mapa de MIDI Comp Core inspectado debe cubrir su grupo en orden autorizado sin lacunas o sobreclaves. Cada región de fuente debe encajar el Clip referido dentro del llamado Take. Las regiones silenciosas no tienen referencias de fuente. Los enlaces opcionales de notas deben resolver a los candidatos y notas de salida en el grupo y Comp correspondiente, con pares de fuente/output únicos. Las puertas de entrada de nota con probabilidad no cero no deben intersectar silencio explícito. Estos cheques comparten el presupuesto existente de los paseos de eventos. Un actual Clip Choice admite sólo los Clips en su candidato seleccionado que están activados bajo las banderas de Clip salvadas. Explicit null excluye a todos los miembros. Compartir Clips en un grupo sigue al candidato seleccionado. Los rasgos afectados por una elección no actual, las dependencias de Clip Choice no resueltas, o la adhesión a varios grupos se reportan en los TrackIds no apoyados (Python: unsupported_track_ids). clipChoiceDependencyDiagnostics (Python: clip_choice_dependency_diagnostics) lleva códigos de diagnóstico Core y Pointers JSON. Las escaneas de Clip, Note, MIDI, Clip Choice y Core Take Group comparten el presupuesto del pasaporte del evento, separado del pasaporte de audio. midiEntryWarnings (Python: midi_entry_warnings) informa sobre el cambio de control no dirigido, el cambio de programa y el Pitch Bend en los Clips elegibles antes del inicio del curso de la fuente continua actual. Cada advertencia identifica el evento anterior, ejecuta la entrada Tick y el canal autorizado, o nulo si el canal se omitió. El aviso indica el estado de MIDI externo potencialmente no resuelto. busId y busStatus (Python: bus_id y bus_status) reportan la referencia lógica del Bus y su estado de declaración: resuelto, inexplicado, ausente o ambigüo. efectivoChannel (Python: efectivo_channel) utiliza el canal de evento autorizado, heredará un canal omitido en modo singleChannel, y es nulo si el evento y un solo canal Track no se acuerdan o no hay ningún canal disponible. midiEntryOrder (Python: midi_entry_order) reportan CC no dirigido, El programa Change y Pitch Bend se almacenan en la entrada del curso continuo actual. Cada línea incluye la ruta de eventos, el número CC cuando se aplique, el valor MIDI almacenado y la clave de pedido efectiva (default 1). Una llave repetida en el mismo Bus y canal resuelto es la llave ligada. Una resolución o canal de autobús ausente es una ruta no resuelta. clave única significa única dentro de este subset inspeccionado. La orden de ronda no especifica la orden de cable. midiEntryState (Python: midi_entry_state) informa el valor en la clave de orden más alta por Bus, canal y parámetro resuelto. Cada controlador es un parámetro separado. Si múltiples escriben a la misma parámetro comparte la clave más alta, su estado es clave ligada y su valor es cero. El informe se limita a los eventos de entrada en el subset apoyado. Cambios de programa en midiEntryState da el número de programa almacenado. Los separados midiEntryPrograms (Python: midi_entry_programs) reportan cada entrada apoyada Programa Cambio en una ruta resuelta y su última anterior CC 0 y CC 32 en la misma ruta en la entrada Tick. Los bajetas perdidos son nulos. Un banco de la misma clave escribe, un último escrito ligado del mismo byte bancario, o los cambios del programa ligados producen una orden ambigua. Los bytes ausentes sin tal conflicto producen bancos desaparecidos. El mapeo físico del puerto, las sobrecargas de estado, la iniciación del dispositivo y la transmisión MIDI permanecen fuera de la consulta.

Cada pista en el informe de reproducción Visit incluye jugarRole y jugarRoleSource (Python: play_role y play_role_source). La fuente es parte de visita, dirección, pista o cero. La validación de roles sobre rango utiliza los intervalos actuales de fuente de Visit. Este informe deja intactas las Notas y los eventos MIDI existentes.

El resultado se conserva `original`, `score`, el camino de puntuación, los caminos de archivo-membro, los caminos de documento opaco y opaco requeridos, y los IDs de activos externos no resueltos. Utilice la snapshot ZIP original para ahorrar archivos no modificados. Los documentos opcionales y sus títulos permanecen en el original. Los documentos opacos necesarios se superfiquen por separado para que los llamadores puedan detener las operaciones que requieren su semántica. Los activos externos nunca se capturan. Exteriores `warn` los descriptores se superfiere como no resuelto; `fail` Descriptores Aumentan `SDK.UNRESOLVED_RESOURCE`.

El soporte de ZIP cubre el disco único ZIP32 y el ZIP64, almacenado y crudo Deflate, ASCII o los nombres de miembros del UTF-8 NFC expresamente marcados sin signos porcentuales, las entradas de directorio opcionales, y los descriptores de datos no firmados o firmados. El soporte ZIP64 incluye registros de final fija y campo adicional de miembro 0x0001 para valores de sentinel. CRC y tamaños deben estar de acuerdo con el directorio. Otros campos adicionales, un sector de datos extensible ZIP64, codificaciones no-ASCII hereditarias y campos adicionales de Unicode-path, entradas cifradas y archivos multi-discos permanecen fuera de este lector limitado. La API de prefixo de peso ligero sólo requiere todavía un tamaño de un título de mimípodo local. Los caminos de Unicode están limitados al repertorio de Unicode 15.0.0. El SDK de Python también soporta la base de datos de normalización de Unicode 14 en Python 3.11 al suministrar las adiciones de clase combinada de Unicode 15. La clave de colisión es el NFC de la fila de caso Unicode 15.0.0 completa por defecto del camino NFD. Manifest lookup utiliza el camino decodido exacto, y los nombres locales deben corresponder a los bytes de la dirección central. Los caminos inseguras, los desacuerdos de los titulares, los errores de CRC y los miembros de archivo desaparecidos o adicionales se rechazan. Se verifican las versiones de compañero activas y los pinos disponibles Score/Production y los vínculos de activo explícitos. El lector del Manifiesto verifica objetos cerrados de raíz y descriptor, campos requeridos, tipos de campos opcionales, rol/versión y vinculaciones locales para la combinación apoyada. Se acepta a los miembros arbitrarios dentro de los metadatos y extensiones objeto-valorados. Para Generation Exchange 1.0/1.1, Efficient Exchange 1.0, Implementation Profile 1.0 y Lite 1.0, verifica el papel/versión declarado del complemento y el par de discriminadores de carga exacto. Estos pagos permanecen opacos en el resultado. La validación general del esquema JSON en las combinaciones más antiguas, los esquemas de compañero/suplemento completo, la semántica musical y el cierre total de la dependencia permanecen abiertos.

`SDK.INVALID_MANIFEST` cubre las formas de descriptor rechazadas y los controles de acuerdo, incluyendo SHA-256, longitudes, pines y errores vinculantes. `SDK.INVALID_PACKAGE_HEADER` También cubre malformadas estructuras ZIP centrales/locales y fallos de CRC. `SDK.UNSUPPORTED_FORMAT` cubre variantes físicas válidas o no identificadas y versiones más allá de este lector.

<a id="local-diagnostics"></a>
## Diagnóstico local

`SdkError` Exposiciones `diagnostic.code` y `diagnostic.message` en ambos vínculos. Los mensajes contienen descripciones de argumentos limitadas y los contenidos de recursos omit. Estos códigos son códigos SDK locales, no códigos de protocolo de cable OSTF.

| Código | Significado actual |
|---|---|
| `SDK.INVALID_ARGUMENT` | Tipo de entrada invalido, cuota invalida/nonportable, o una vista de entrada no copiable. |
| `SDK.RESOURCE_LIMIT` | La entrada, la salida, la profundidad de JSON o la longitud del tono número supera un límite de inspección. |
| `SDK.OUT_OF_BOUNDS` | El intervalo solicitado está fuera del total de la entrada retenida. |
| `SDK.UNSUPPORTED_BUFFER` | La fuente TypeScript utiliza almacenamiento de backup fuera del alcance local ArrayBuffer apoyado. |
| `SDK.CRYPTO_UNAVAILABLE` | La API de host SHA-256 seleccionada no está disponible o no se completa. |

Python rechaza a los exportadores de buffer no apoyados `SDK.INVALID_ARGUMENT`Nunca acepta una visión general de la memoria y luego pretende garantizar la atomicidad de la memoria compartida. Estas diferencias de entrada específicas vinculantes no alteran las identidades de los bajos idénticos aceptados.

<a id="sdk-contract-coverage"></a>
## SDK Contratamiento de cobertura

La tabla describe el trabajo observable disponible en TypeScript y Python. Los grupos de operaciones en [SCOPE.json](../../../../sdk/SCOPE.json) Distinguir el apoyo parcial de las operaciones que todavía requieren un camino de autorización o ejecución. Se aplican los límites de artefact y versión de cada API.

| Conceptual operación del contrato 5.4 SDK | Paseo disponible o trabajo restante |
|---|---|
| `openProject` | Los lectores Core y OSTFP conservan bajetas originales y inspeccionan a los miembros declarados, los papeles apoyados y los vínculos. Las combinaciones de versiones apoyadas y la profundidad de validación varían según el punto de entrada. |
| `describeCapabilities` | Declaran seis ofertas limitadas para Lite, Expresión, DSP Portable y Reproducibilidad. Otras operaciones requieren pruebas separadas de capacidad. |
| `selectOffer` | Verifica los requisitos declarados exactamente dentro de una oferta. Las dependencias del tiempo de trabajo, los vocabularios privados y la resolución de las ofertas de generación siguen siendo responsabilidades anfitrionas. |
| `makeInventory` | Los autores están cerrados `full-project` o `musical-snapshot` El inventario de la correspondiente fija 5.4 OSTFP. |
| `readBlobRange` | Implementa la ruta de solicitud/respuesta de Eficiente Exchange 1.0.0 con bloques completos inmutables autorizados por host. El alojador proporciona su política de acceso y adaptador de almacenamiento. |
| `readFragment` | `resolveEfficientFragment` devuelve selecciones locales y omisiones explícitas para un inventario pintado. Las dependencias directas se pueden reportar para los Recursos Core vinculados. El cierre transitivo sigue siendo incompleto. |
| `makeProposal` | `makeEfficientProposal` Los autores de un 1.0.0 fijo proponen envueltas y comprobar los objetos del documento real de dos snapshots cerrados. El remitente suministra los dos inventarios verificados por separado y transmite los blocos completos desaparecidos. |
| `stageProposal` | `checkEfficientProposalResources` y `EfficientTransactionStore.retain/refresh/accept` reconstruir y comprobar las entradas locales, reportar los bajos perdidos y mantener las decisiones de alojamiento. El alojador proporciona almacenamiento, capacidad y política de autoridad. |
| `queryTransaction` | Las consultas de la tienda de transacciones mantienen el estado por identidad exacta o digestión. Un registro ausente o incorrecto produce `SDK.STALE_ARTIFACT`. La expiración puede ser conservada como un estado terminal. |
| `commitProposal` | `EfficientCommitHost.commit` Compare el inventario actual y repite un recibo retenido. El anfitrión suministra a la autoridad y la escritura atómica a su almacenamiento de proyecto en vivo. |
| `discardProposal` | El anfitrión puede terminar una transacción exacta retenida como descartada. Se conservan los resultados aplicados y otros terminales. La vida de Blob pertenece al host. |
| `expandLite` | Exacta extensión de tiempo/default/ID para las versiones Lite/Core seleccionadas. |
| `collapseToLite` | Explicar los informes de proyección y pérdida para los datos más allá del subset Lite. |
| `interpretExpression` | Evalua una nota-vélabilidad que se mapeó en el reloj de puntuación. Retorna un informe de ejecución vinculado al proyecto evaluado, incluyendo las líneas contribuyentes y los conflictos no resueltos. |
| `renderPortableDsp` | Procesa tramas mono o estéreo float64le a la frecuencia del grafo desde el estado inicial. Admite ganancia fija, retardo entero, recorte duro, tanh, biquad y FIR en línea. |
| `submitGeneration` | Fixed Generation Exchange 1.1 Submit inspección y proveedor punto de verificación APIs admitir, replay y cancelar empleos y publicar candidatos. El alojador proporciona transporte autenticado y el generador. |
| `recordObservation` | Los autores tienen observaciones nativas de conservación de byte y equivalencia JSON para reclamaciones 1.0.0 fixas incondicionales con vinculaciones de recursos locales. |

Los requisitos actuales 6.0 se determinarán por el proyecto de decisiones y el trabajo de ejecución. Los nombres conceptuales heredados proporcionan rastreabilidad; no prescriben una jerarquía de clase única o requieren que cada lengua realice cada función a la vez.

<a id="future-verification-supplied-here"></a>
## Verificación futura presentada aquí

Dos vectores de byte conocido-responder fija se comparten por los enlaces. La fuente de prueba de TypeScript también cubre los offset de visualización, la isolación de mutaciones a través de una digestión pendiente, y el rechazo de apoyo compartido. Ambas fuentes de prueba cubren la mutación del llamador, las diferencias de byte significativas después de la reforma de JSON, los límites malformados, las ramas finales de longitud cero, las ramas de recursos y las copias de out-of-bounds.

No se ejecutó ningún comando en estos archivos de prueba, ejemplos, manifestos o instrucciones de construcción al crear este starter. No establecen conformidad de esquema, conservación de paquetes, interoperabilidad de fin a fin, comportamiento de audio o disponibilidad de producción. Recordar los resultados futuros reales en los archivos de progreso/evidencia del proyecto cuando la tarea de desarrollo aplicable los ejecuta.

<a id="lite-expansion"></a>
## Un poco de expansión

`expandLite(value, maxEvents)` (en el caso de los TIC) y `expand_lite(value, max_events)` (Python) valida y extiende un valor lógico JSON parsed de Lite 1.0.0 en un objeto fresco Core 5.4.0. El límite de eventos cuenta las secciones, los acontecimientos y las notas emitidos. Los valores de invalidez reportan un camino. Utilice la API de byte para comprobar el codificación JSON original y las lexemas numéricos.

`expandLiteBytes(source, maxByteLength, maxEvents)` y `expand_lite_bytes(source, max_byte_length, max_events)` Mantener los bajos pequeños exactos en `original` y devolver el documento lógico ampliado en `core`. Reutiliza el lector limitado UTF-8 JSON, incluidos los controles de clave duplicada, y rechaza las lexemas numéricas cuyo valor decimal cambiaría en la ruta redonda, incluyendo el ritmo y la hora de nota. La red de tiempo Lite declarada se verifica por separado. Utilice el punto de entrada de conversión separado cuando se necesitan bajos de núcleo.

`convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents)` y `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events)` devolver las secuencias de byte originales y de salida con sus SHA-256 y longitudes de byte. El tipo es asíncrono. La salida de JSON puede diferir entre los enlaces. Las identidades describen los bytes realmente devueltos. Pasar las ubicaciones de informe para solicitar un informe de conversión.

`collapseToLite(value, maxEvents)` y `collapse_to_lite(value, max_events)` Acceptar un valor lógico de Core 5.4.0. Reembolsan el canónico Lite 1.0.0 sólo cuando la reexpansión reproduce todos los datos JSON, incluidos los IDs y la orden de array. Utilice el punto de entrada de conversión de byte independiente para las identidades de artefact o el punto de entrada OSTFP abajo para un puntuación en paquete.

`convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents)` y `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events)` devolver los bajos Core originales, los bajos Lite serializados y las identidades SHA-256 y de longitud de bajos. Los números básicos deben sobrevivir a la parsura y serialización sin cambiar sus valores decimales. El tipo es asíncrono.

El estricto colapso aumenta `LiteCollapseError` por sus rechazas estructurales. Se mantiene `SDK.UNSUPPORTED_FORMAT` y exposiciones `pointer` (una ubicación de fuente RFC 6901, vacío para la raíz) y `reason` (subset exterior, miembro de fuente, miembro ausente, longitud de array o valor diferente). Los campos existentes describen el primer tema. Los datos de la colección de cuestiones reportan hasta 64 hallazgos y truncados indican que se detectaron más hallazgos. Los fracasos de conversión temprana pueden evitar una comparación completa. JSON parsing, validación de candidatos y fallos de límite de recursos conservan sus errores SDK existentes.

Para un candidato de puntuación, primero proyectarlo para el núcleo fijo, luego suministrar el URI del artefato al convertidor Lite estricto. Un subtitulo en el proyectado Score produce un `unsupported-field` Encontrar en `/song/subtitle` En un informe rechazado. Su hash de fuente identifica los proyectados 5.4.0 bytes. El resultado de la proyección se mantiene separadamente al candidato editado. [Trabajando en un viaje redondo](DEVELOPER_GUIDE.ja.md#lite-100から候補coreへ楽曲を渡す)

`convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents)` y `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events)` estrictamente colapsar un Score validado-sólo OSTFP con los títulos de Manifest y Score. pasaporte `null` en el tipo de texto o `None` en Python cuando el ID del proyecto debe sobrevivir. El convertidor informó `identity-change` En el `manifest.json`'s `/projectId`. Sólo proporcione el ID de correspondencia cuando el llamador sepa que es dispensable los metadatos de la carcasa. Los rechazados identifican el Manifiesto, el Punto o el compañero individual utilizando `documentPath` / `document_path`. La identidad de fuente cubre el archivo original.

Todos los tres convertidores de byte Lite aceptan ubicaciones de informes opcionales. pasaporte `{sourceUri, outputUri}` como el último argumento de TypeScript o `locations=LiteConversionLocations(source_uri, output_uri)` En Python. Un resultado exitoso incluye `report`, un informe de implementación OSTF-Lite-Conversion-Report 1.0.0. El SDK registra las líneas URI junto a las identidades reales sin acceder a esos lugares. Para las rechazas estructurales de cualquier punto de entrada de colapso de byte, LiteCollapseError lleva un informe rechazado cuando se suministra un URI de fuente. Identifica la fuente exacta, mapa los problemas observados a las entradas de pérdida, y omita el artefacto de salida.

Las cuestiones de rechazo de OSTFP pueden llevar cada uno un camino de documento. El informe puede listar los resultados de Manifest y Score desde el mismo archivo, con los campos de error de nivel superior existentes que describen el primer problema. Un candidato que fallece la validación Lite se informa en la raíz de la fuente cuando no está disponible una ubicación de fuente más específica. Un puntuación con dos relatos de pistas melodicas `multiple-tracks` En el `/tracks`. Cuando la estricta re-expansión cambia la longitud de un documento, frase, unidad o array de alineación, el hallazgo utiliza `lyrics-structure` en el punto de referencia de ese array.

Durante el estricto colapso, los cheques de candidatos proporcionan ubicaciones de fuente para el ritmo, la medición, las ramas de Sección, las posiciones y las etiquetas del cordón, y la hora de nota, el punto y la velocidad. Un valor perdido se encuentra en su objeto contenente.

Si un OSTFP fijo almacena un título de Manifest que difiera de su título de Punto, el informe rechazado incluye `unsupported-field` Para `manifest.json` En el `/title`. Las pérdidas musicales utilizan el camino de miembro real de los resultados. Una parte escrita de los registros `notation-data` En el `/notation`. Clip-Local MIDI Control Eventos de registro `midi-expression` En su `midiEvents` en array. El informe identifica el archivo de entrada completo y omita el artefacto de salida.

`projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)` y `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)` aceptar una selección explícita sin permiso de los campos de metadatos existentes de la canción: subtitulos, descripciones o idiomas. El array de lenguas de nivel de canción es separado de cualquier lenguaje de documento lírico. Cada campo omitido se registra en un informe de permiso de pérdida requerido. El resto del valor de la base debe pasar una estricta comparación redonda. El resultado conserva los bajos de fuente originales.

Si se rechaza la proyección, captura LiteCollapseError y lee su informe. La identidad de origen abarca todo el Core, incluidos los campos cuya omisión se autorizó. Las pérdidas señalan el contenido restante que no se puede representar. No se declara salida. Las selecciones de omisión inválidas y los límites de bytes o eventos conservan su propio diagnóstico.

En un editor JavaScript, el músico puede abrir otra canción durante una conversión a Lite. El informe conserva los URI de entrada y salida del inicio de la exportación, aunque el host los proporcione mediante getters. La huella de origen indica a qué canción corresponde la secuencia resultante.

[De Core a Lite](../../../guides/es/score.md#lite-projection)

`projectOstfpToLite` · `project_ostfp_to_lite`

Proporciona los bytes del proyecto, los límites del archivo, el ID de la envoltura que se puede descartar, los límites de bytes de salida y eventos, los campos Song que se omiten y los URI de origen y salida. Cada campo indicado debe existir. El informe identifica el archivo original y la salida Lite y da la ruta del score y el puntero JSON por omisión. Un ID o título distinto, recursos, enlaces o documentos de producción adicionales impiden la conversión.

[rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp)

Antes de mostrar la opción de exportar, lee el perfil de capacidades del SDK instalado. Elige la oferta Core para un score independiente y la oferta OSTFP para un proyecto. Ambas tienen un alcance limitado. Comprueba la entrada seleccionada y el informe de conversión antes de compartir los acordes.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="core-to-lite-result"></a>

<a id="handle-a-core-to-lite-result"></a>
### Gestionar un resultado de Core a Lite

`convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields?)` y `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, *, omit_song_fields=None)` reutilizan la conversión de Core independiente a Lite. De forma predeterminada se comprueba la ida y vuelta estricta. Autorice omisiones de Song con una lista no vacía. El resultado completo o parcial incluye un candidato Lite y el informe existente. El rechazo incluye el informe sin candidato. Los argumentos inválidos, la entrada malformada y los límites conservan sus errores SDK. Las ubicaciones del informe permiten identificar los artefactos. [El ejemplo de JavaScript](../../../../examples/sdk/lite-projection/result.mjs) · [El ejemplo de Python](../../../../examples/sdk/lite-projection/result.py)

Los dos SDK producen datos Lite equivalentes y pueden serializar los números de forma distinta. Compare el resumen de salida con los bytes devueltos por cada SDK.

<a id="ostfp-to-lite-result"></a>

<a id="handle-an-ostfp-to-lite-result"></a>
### Gestionar un resultado de OSTFP a Lite

`convertOstfpToLiteResult` y `convert_ostfp_to_lite_result` aplican el mismo contrato a un archivo de proyecto. Pase sus bytes, los límites del archivo, el ID de la envoltura prescindible, los límites de salida y las ubicaciones. Sin ID de envoltura, la operación estricta comprueba si puede conservar la identidad del proyecto. Autorizar omisiones de Song requiere el ID. Cada rechazo indica la ruta del miembro y el puntero JSON. La identidad de origen abarca todo el archivo original. [El ejemplo de JavaScript](../../../../examples/sdk/lite-projection/result.mjs) · [El ejemplo de Python](../../../../examples/sdk/lite-projection/result.py)

<a id="conversion-worker"></a>
<a id="host-conversion-worker-v1--branch-preview"></a>
## Rehabilitador de conversión de host v1 · vista previa de rama

Run `python -m ostf_sdk.conversion_worker` sobre tubos binarios privados para una consulta de la capacidad o una vista previa y decisión. Uso `exchange::call(std::istream&, std::ostream&, const std::string&, const Bytes&) -> Reply` del ejemplo de C++20 agrupado para intercambiar metadatos UTF-8 y bytes de puntuación crudas. El host selecciona pistas y aprueba pérdidas antes de adoptar un resultado idéntico. [Marcos, opciones, códigos de error, límites y cancelación](../examples/sdk/conversion-host/README.md#wire) · [Cliente instalado](../examples/sdk/conversion-host/README.md#en) · [Cases](../../../../examples/sdk/conversion-host/cases.json). No hay cambios de sintaxis CLI existentes. Probe la disponibilidad de protocolo independientemente de la cadena de versión SDK. Para un uso de puntaje vocal editable [voces-import-v1](../examples/sdk/conversion-host/README.md#voice-input) desde SVP 113, VSQX 4 o USTX 0.6 a Core 6.0.0 con opciones vacías. Examen `report.notPreserved` antes de aceptar. Coincide con el perfil de ruta para seleccionar incorporado `voices-v1` exportación con opción `voiceIds` o [selección de piezas](../examples/sdk/conversion-host/README.md#voice-parts) via `parts` y opcional `primaryTrackId`. Uso `report.lanes` para mapear líneas de salida a las pistas y voces de origen. Para DAWproject elegir [arreglo editable JSON](../../../../examples/sdk/conversion-host/arrangement.json) via `arrangement@1` ↔ `dawproject@1.0`. La opción de importación `resolveNotes: true` amplía los bucles de notas y las notas compartidas. Para [mezclador y planificación de bucles de audio](../examples/sdk/conversion-host/README.md#mix-loop), inspectiva `report.mixer` y solicitud `resolveAudioLoops: true` con `normalizeAudio: true` repetidas `report.audioWindows` entradas por clip. El bucle original se mantiene. [resolveClipTiming](../examples/sdk/conversion-host/README.md#clip-timing) expande referencias de audio compartidas y calcula límites de reproducción para playStop y colocación de segunda base. Omitir opciones para pasar Warps editable. Inspección `report.clipTiming` y la opción `warp` en cada ventana de fuente normalizada. Para uso de exportación de DAWproject [renderClips](../examples/sdk/conversion-host/README.md#clip-render) para incrustar audio trimmed con ganancia, bucles y fades como PCM24 WAV. Ajustar cada índice de clip a su fuente de WAV digest y revisión `report.renderedClips` antes de la aceptación. Omitir la opción preserva la exportación ordinaria. Para [warps de velocidad, fases, rangos de lanzamiento y conservación del campo](../examples/sdk/conversion-host/README.md#clip-warp) sonda la ruta de exportación primero. Cada edición seleccionada puede incluir `warp` y `pitchRanges`. Un procesador opcional desaparecido devuelve `unsupported` con `STRETCH_REQUIRED`. El mismo protocolo admite `musicxml@4.0` y `mxl@4.0` ↔ `ostf@6.0.0`, sólo imprenta `score-pdf@1` producción y [SMF 0/1 intercambio de eventos](../examples/sdk/conversion-host/README.md#midi). Nuevos perfiles de trabajadores apoyan [nivel de puntuación SMF](../examples/sdk/conversion-host/README.md#score-midi) con política de superposición seleccionable, [ChordPro export](../examples/sdk/conversion-host/README.md#chordpro) y [conversión de activos de audio](../examples/sdk/conversion-host/README.md#pcm) con normalización de audio opcional DAWproject. [Operaciones únicas de la OSTFP](../examples/sdk/conversion-host/README.md#packaged) utilizar el par de edición declarado, conversión directa opcional y cheques de frescura de todo el alcance. El [gran perfil mediático](../examples/sdk/conversion-host/README.md#large) añade la sobrecarga C++ `exchange::call(in, out, json, bytes, true)` y un ZIP separado con cheques SHA-256 para audio incrustado. Para las muestras de estéreo reenviadas por host, use [renderizado-audio-v1](../examples/sdk/conversion-host/README.md#render) en tuberías dedicadas a `python -m ostf_sdk.render_worker`. Suministrar la revisión, recuento de marcos, tasa de muestra, objetivo, calidad y bloques flotantes contiguos32. El trabajador devuelve una vista previa codificada, advertencias, hahes y un estado de decisión. Compare `presentationFrames` y `decodedFrames` antes de la reproducción para contabilizar `trailingFrames`.

<a id="convert-vocal"></a>
<a id="vocal-project-exchange--python-cli-preview"></a>
## Cambio de proyecto Vocal · Python CLI vista previa

Uso `ostf-convert convert-vocal SOURCE TARGET --preview`, revisa el JSON, y luego corre `ostf-convert convert-vocal SOURCE TARGET --approve TOKEN` utilizando su `approval` valor. Por ejemplo, transfiera una melodía con letras de SVP a USTX sin un archivo Core intermedio. [Instala y vuelve a reproducir](../examples/sdk/vocal-cli.md#guide). Las existentes `note_exchange.py` ejemplo conserva sus argumentos. Sus opciones de salida no se aplican al nuevo comando.

Use dos extensiones distintas de `.ostf` (Core 6.0.0), `.svp`, `.vsqx`, `.vpr`, `.ustx`, `.vsq` y `.ust`. Instala LibreSVIP 2.9.3 por separado y utiliza sólo entradas y complementos de confianza. Cada archivo es en la mayoría de 4 MiB. Las entradas de ZIP permiten a la mayoría de 128 miembros y 16 MiB expandidos. Use 1–8 pistas monofónicas con 1–2048 notas cada una, una letra por nota, tempo constante hasta 1000 BPM, 4/4, a la mayoría de 10 millones de garrapatas en 480 PPQ. UST es una sola pista. Las exportaciones VSQ y UST requieren letras Shift_JIS. La salida VSQX utiliza default_lang_id 0.

Informe v1 (en inglés)`vocal-notes/1`) identifica formatos, versión codec, pistas, notas, tempo, metro, `ppq`, `generatedSourceNames` y `generatedTargetNames` (pistas numeradas desde 1), `notPreserved`, `projectionChecked` y `written`. Cargos de aprobación `sourceSha256`, los dos formatos, alcance de informe, pérdidas y `projectionSha256` sobre tempo, medidor y pedido por pista comienza, termina, lanza y letras. El tiempo y la igualdad lírica se verifican después de la decodificación. No se pueden detectar omisiones códec originales. Los IDs aleatorios y los horarios ZIP pueden cambiar a través de llamadas. Use el informe de ahorro `outputSha256` para el archivo real. Vista previa utiliza archivos temporales y deja el destino intacto.

La salida 0 devuelve JSON, 2 indica sintaxis incorrecta, 1 reporta un diagnóstico. `SDK.INVALID_ARGUMENT` cubre los pares de formato o la aprobación de estalla. `SDK.UNSUPPORTED_FORMAT` cubre codecs no disponibles, entrada sin soporte y reproducción fallida. `SDK.RESOURCE_LIMIT` cubre la entrada oversized. `CLI.OUTPUT_EXISTS` y `CLI.IO` señal ahorra conflictos o errores I/O. Nunca sustituya un destino existente.

<a id="dawproject"></a>
<a id="score-workspace--python-cli-preview"></a>
## Espacio de trabajo de puntuación · Python CLI vista

`ostf-score-edit init|status|preview|apply|undo|export` trabaja en una copia SQLite privada de un proyecto Core 6.0.0 o solo de OSTFP. La rueda de desarrollo comprueba la selección, revisión, propuesta y salida aprobada antes de comprometerse. Los bytes anteriores permanecen disponibles para un Deshacer después de reiniciar. [Argumentos y diagnósticos](python/README.md#score-workspace--python-cli-preview) · [Example](../examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="dawproject-10-notes--python-cli-preview"></a>
## DAWproject 1.0 notas · Python CLI vista previa

Utilice el SDK de desarrollo para mover un arreglo Core 6.0.0 a un nuevo archivo DAWproject o crear una nueva puntuación Core de sus clips de notas. [Ejecute ambas direcciones](../examples/sdk/dawproject-cli.md#en). El ejemplo anterior sigue disponible con sus propios argumentos. No es implícita la integración de la rueda lanzada o el anfitrión.

- `ostf-convert export-dawproject FILE.ostf --preview`
- `ostf-convert export-dawproject FILE.ostf OUTPUT.dawproject --approve TOKEN`
- `ostf-convert import-dawproject FILE.dawproject --preview`
- `ostf-convert import-dawproject FILE.dawproject OUTPUT.ostf --approve TOKEN`

Revisar el informe JSON antes de pasar su `approval` campo como TOKEN. Se une a la fuente, al candidato y al informe, no a una identidad de usuario. Ambos pasos reabrir el candidato y comparar el título, orden de pista y nombres, tempo, metro, duración, campo, nota límites y velocidad. El informe v1 incluye `profile` (`dawproject-notes/1`), `sourceSha256`, `outputSha256`, `projectionChecked`, `written`, cuenta de pista y nota, `durationTicks`, `ppq`, `tempo`, `meter`, `notPreserved` y, sobre la exportación, `defaultedVelocityCount` (por defecto 100). Diseño de clips, IDs originales, letras, afinación, velocidad de liberación, audio y automatización no ida y vuelta.

Cada archivo y cada miembro XML sin comprimir se limita a 4 MiB. Únicamente se aceptan proyectos.xml y metadata.xmL en un ZIP almacenado o deflado. Utilice el canal 0, un clip completo por pista, 1–8 pistas melódicas de 1–2048 notas, 4/4, un tempo constante hasta 1000 BPM, y hasta 10 millones de garrapatas en 480 PPQ. Beat decimals puede diferir de la cuadrícula de garrapata por la mayoría de la media unidad en el lugar 18 decimal. Falta de títulos en defecto de importación a notas importadas.

La salida 0 devuelve a JSON. La salida 2 indica malos argumentos. La salida 1 reporta un diagnóstico sobre stderr, incluyendo `SDK.INVALID_ARGUMENT` para la aprobación cambiada, `SDK.UNSUPPORTED_FORMAT` para proyecciones sin apoyo, `SDK.RESOURCE_LIMIT` para insumos de gran tamaño, `CLI.OUTPUT_EXISTS` o `CLI.IO`. Sólo el comando aprobado crea un nuevo archivo.

<a id="import-musicxml"></a>
<a id="musicxml-interchange-documented-develop-profile"></a>
## Intercambio MusicXML (perfil de desarrollo documentado)

`ostf-convert import-musicxml FILE.musicxml OUTPUT.ostf` crea standalone Core 6.0.0 de un documento UTF-8 de puntaje-partwise 4.0 sin igual con 1–8 partes alineadas sin proporcionar una puntuación existente. Usar el [Ejemplo de piano](../examples/sdk/musicxml-playback/roundtrip.md) para intercambiar una frase de dos manos con pantalla de cross-staff. Las operaciones de previsualización/etapa existentes para ediciones a una partitura existente mantienen su margen de compatibilidad separado.

Use 1–64 medidas, una división positiva fija valor por parte, medidor inicial y tempo, voces completas con una copia de seguridad completa para el piano de voz 2, treble o treble/bass, y la red de ritmo SDK. La recogida inicial utiliza la medida implícita 0. Duración debe convertir exactamente a 480 PPQ. La entrada y la salida se limitan a 1 MiB. Los IDs regenerados, el diseño de clips, el ID de parte y el formato XML pueden diferir. La reexportación comprobada debe coincidir con la estructura XML normalizada. El importador puede dividir un lanzamiento único sin fiar o un acorde de hasta ocho parcelas distintas dentro de una medida en valores atados en la red SDK. Se admiten notas de octavo, cuarto y medio puntos y notas de doble puntos y media. Para la subdivisión, cada uno `dot` debe estar vacío, sin atributos, inmediatamente después `type` o un punto anterior. El número de puntos y el valor base debe coincidir con la duración exacta. Comproba la duración total exacta, el tono, la voz, el personal, el tallo y las letras de ataque. El informe de importación añade `splitNoteCount`, el número de notas originales se divide en todas las partes (cero para los lazos existentes). Esto no preserva el grabado original. Los miembros del coro deben estar en orden ascendente de lanzamiento con el mismo inicio y duración. Cada miembro cuenta por separado en `splitNoteCount`. Las letras permanecen en el segmento inicial de su propio lanzamiento. Se rechazan las puertas inigualables o los valores escritos inconsistentes. Los restos explícitos pueden retener su agrupación por separado para cada voz. El importador utiliza `stage_notation_rests` sólo para brechas cuyo deletreo difiere de la partitura automática. Hasta 1024 descansos personalizados por parte deben comenzar en la red de 120-tick dentro de una medida de los golpes de tupleto externos. Ahora se pueden exportar puntuaciones existentes con grupos de descanso revisados. Los tuplets y los lazos existentes todavía requieren notación coincidente. Se rechazan los tipos de descanso, puntos y marcas no soportadas. La notación alternativa, las extensiones líricas, las repeticiones, el diseño o los relojes parciales conflictivos pueden causar rechazo incluso para la MusicXML válida.

[Intercambio de coro](../../../../examples/sdk/musicxml-playback/choir-input.musicxml) mapas cada letra simple en un ataque de nota a un evento escrito en `notation.lyrics` y una coincidencia `lyrics` unidad, alineación y voz. Un documento separado, la voz y la frase concatenada se generan por pista y versículo. El número de versículo predeterminado es 1. Un componente de texto no negro puede tener un valor silbico y una simple etiqueta de idioma. El nombre de línea y la colocación superior/bajo son opcionales. Actualice ambas vistas de forma consistente al editar. Números de verso duplicados en un ataque, letras de continuación en una corbata, líneas de extensión, teléfono anula y referencias inconsistentes rechazan la conversión.

Sin letras escritas, el exportador también acepta el perfil musical SDK con una voz vocal explícita por pista de lyric-bearing, un documento y una frase concatenada por voz, y una unidad simple por nota alineada. Suministro de voces en orden de pista y unidades/alineamientos en orden de notas. La salida utiliza el versículo 1. Reimport regenera IDs y añade letras escritas. En este subconjunto no se pueden representar campos separados de pronunciación y cronometría.

Para [ensemble exchange](../../../../examples/sdk/musicxml-playback/ensemble-input.musicxml), lista de partes en score-part orden con orden distinto IDs. Use el mismo medidor de mapa, recoger y medir longitudes. La primera parte suministra el tempo. Otras partes pueden repetir la misma marcación. Exportar lo escribe una vez. Para múltiples partes el informe añade `parts`, cuenta las medidas por parte y resume las voces y los puestos importados. Generado en el núcleo IDs uso `p1:`, `p2:` y así sucesivamente para pistas, clips, notas y referencias de notación. Preserve el pedido agrupado y los IDs para la reexportación. Las fijaciones o relojes inconsistentes detienen la conversión.

En cuanto al éxito, el informe de JSON incluye la identidad de exportación y los campos de recuento a continuación, `operation` = `import-musicxml`, `staves`, `regenerated` y `projectionChecked`. Se aplican los mismos códigos de salida y comportamiento de no sobreescritura. Devoluciones de notación no apoyadas `SDK.UNSUPPORTED_FORMAT` o un diagnóstico autoritario, como `SDK.INVALID_ARGUMENT`. Este comando de importación y el escritor atado están en desarrollo solamente.

<a id="single-score-mxl"></a>
### MXL de un solo núcleo

`ostf-convert export-mxl FILE.ostf OUTPUT.mxl` Envuelve la exportación MusicXML revisada. `ostf-convert import-musicxml FILE.mxl OUTPUT.ostf` detecta ZIP por contenido. Ambos guardan los informes de la versión 1 con `container` con los valores `mxl` y `musicXmlSha256` para el XML interno. La fuente y la salida digiere siempre identifican los archivos reales. El ZIP y la puntuación se limitan a 1 MiB. Utilizar entradas almacenadas o desinfladas, un UTF-8 `META-INF/container.xml` de la mayoría de 16 KiB, un marcador de raíz local y opcional `mimetype`. Otros recursos, caminos inseguros, entradas duplicadas, malas CRCs y compresión no apoyada fallan con `SDK.UNSUPPORTED_FORMAT`. El CLI sólo escribe nuevos archivos. See [casos de repetición](../../../../sdk/python/tests/test_musicxml_container.py).

<a id="export-pdf"></a>
<a id="export-a-treble-melody-to-pdf-documented-develop-profile"></a>
## Exportar una melodía treble a PDF (perfil de desarrollo documentado)

`ostf-convert export-pdf FILE.ostf OUTPUT.pdf` checks page count, cross-reference offset and EOF before writing a new A4 vector score for printing and reports `structureChecked: true`. Utilice el paquete Python de desarrollo con el opcional `pdf` extra. [Puntaje, salida y límites](../examples/sdk/score-pdf/README.md#en). La entrada original sigue sin cambios.

La entrada es a la mayoría de 1 MiB. Suministrar una melodía SDK en el orden de campo SDK, una sola voz treble A3–C6, 480 PPQ, 1–64 barras, 3/4 o 4/4. Un candidato libre de notación que coincida con el perfil 4/4 de la única pista del puente de reconocimiento se reconstruye sólo después de la comparación con los datos Core originales. Su deletreo, descansos y pausas de página pueden cambiar. Esto no valida ni aprueba el reconocimiento. Se rechazan corchos, tuplets, repeticiones, 16 y texto o trazado sin soporte. Utilice una fuente de TrueType incrustable local a través de `OSTF_PDF_FONT` para texto no-ASCII (predeterminado Windows Meiryo si está presente).

Salida 0 impresiones JSON con `reportVersion` 1, `operation` = `export-pdf`, `pages`, `measures`, `notationRebuilt`, `sourceSha256` y `outputSha256`. La salida 1 reporta un diagnóstico SDK, incluyendo `SDK.UNSUPPORTED_FORMAT` por falta de soporte PDF, o `CLI.IO` / `CLI.OUTPUT_EXISTS`. La salida 2 indica argumentos incorrectos. No hay sobreescritura. Los comandos de conversión existentes no necesitan el extra.

<a id="export-musicxml"></a>
<a id="export-an-sdk-score-to-musicxml-stable-python-cli-contract"></a>
## Exportar una puntuación SDK a MusicXML (contrato estable Python CLI)

`ostf-convert export-musicxml FILE.ostf OUTPUT.musicxml` (develop Python CLI). Utilice esto para abrir una melodía SDK en un editor de notación. [Ejemplo y notas de migración](../examples/sdk/musicxml-playback/export.md)

El comando acepta la melodía Core 6.0.0 SDK o perfil de piano en el campo SDK, hasta 1 MiB, 1–64 medidas, 480 PPQ, 1–8 partes alineadas con 1–2 voces cada una, MIDI lanza 12–127. Mantenga el diseño de SDK y los enlaces de notación. Un título no negro personalizado (hasta 256 caracteres, sin controles) y un solo BPM inicial en (0, 1000] con hasta seis lugares decimales son aceptados. Notas, acordes, lazos, puntos, descansos, tripletes y quintuplets, pastillas y cambios de medidor siguen la red de melodía SDK. [Tubos y vigas agrupados](../examples/sdk/musicxml-playback/roundtrip.md#grouped-beams) en el desarrollo Python CLI soporte numerado vigas primarias y secundarias, incluyendo ganchos hacia adelante y hacia atrás. Los corchos llevan vigas en su primer miembro. Importar reconstruye las interrupciones primarias y comprueba ambos niveles en la reexportación. Las vigas no reproducibles y las solicitudes explícitas de división manual OSTF devuelven SDK.UNSUPPORTED_FORMAT antes de guardar. Se mantienen los lazos automáticos. [Requisitos silenciosos](../examples/sdk/musicxml-playback/roundtrip.md#pickup-reader) se escribe como descansa con valores explícitos para preservar el primer ataque en lectores que saltan la medida implícita descansa. Los descansos anteriores de recogida de SDK son aceptados y normalizados en la reexportación. En importación-musicxml (XML o MXL), [omitted pickup voices](../examples/sdk/musicxml-playback/roundtrip.md#mixed-pickup) se completan sólo para una voz numerada explícitamente en la medida implícita inicial sin respaldo o hacia adelante y dos voces en cada medida posterior. El agregado opcionalPickupRests array enumera una entrada por finalización con pieza de 1 baseNúmero, voz (1 o 2) y duraciónTicks (480 PPQ). Duración inigualable de la recogida a través de voces o partes devuelve SDK.UNSUPPORTED_FORMAT antes de guardar. Para [dos voces en un personal](../examples/sdk/musicxml-playback/roundtrip.md#tied-pickup), importación-musicxml llena las direcciones de tallo que faltan en las notas lanzadas de la proyección SDK. El campo opcional añadidoStemCount cuenta con elementos de tallo insertados en todas las partes (omitidos cuando cero). Los tallos o lazos explícitos no reproductibles devuelven SDK.UNSUPPORTED_FORMAT antes de guardar. El comando crea una marca de metronomo y tempo de sonido. No se intercambian IDs internos y formato JSON.

Antes de guardar, el CLI vuelve a abrir los bytes generados y compara la canción, la línea de tiempo, las parcelas y las puertas por voz, el orden de eventos, descansos, asignaciones de personal, lazos, tuplets y texto en cada ataque. Los IDs de origen son locales para Core. Tanto la salida como la puntuación reconstruida deben ajustarse a 1 MiB. Un candidato que no puede ser verificado es rechazado antes de crear el destino. Esto puede rechazar los insumos previamente escritos sin un cheque de repetición. La validación XSD es una prueba de desarrollo, no una dependencia de tiempo de ejecución.

Exit 0 escribe un nuevo archivo UTF-8 MusicXML 4.0 y un informe JSON con `reportVersion` 1, `operation`, `musicXmlVersion`, `measures`, `voices`, `sourceSha256`, `outputSha256` y aditivos `projectionChecked: true`. Los informes multiparte también contienen `parts`. Los consumidores deben ignorar los campos de reporte desconocidos. Exit 1 reports invalid input, `SDK.RESOURCE_LIMIT`, `SDK.UNSUPPORTED_FORMAT`, `CLI.IO` o `CLI.OUTPUT_EXISTS` sin reemplazar los archivos existentes. La salida 2 significa argumentos incorrectos. Los comandos existentes no cambian. Este comando está ausente de los paquetes publicados 1.1.27.

<a id="import-an-opening-tempo-from-musicxml"></a>
## Importar el tempo inicial de MusicXML

[Contrato de importación estable y migración](../examples/sdk/musicxml-playback/stable-import.md). El desarrollo comprueba el BPM de cuarto seleccionado y cada tempo de reproducción guardado antes de la puesta en escena. Los valores deben ser numéricos y en (0, 1000]. Un tempo seleccionado por encima de los aumentos máximos `tempo-out-of-range`. Un BPM salvado desaparecido, no numérico o fuera de rango aumenta `invalid-tempo-map`.

Usa el grupo Conversion en TypeScript, JavaScript o Python. Proporciona un MusicXML 4.0 score-partwise UTF-8 sin comprimir de hasta 1 MiB y un Core 6.0.0 existente de hasta 8 MiB. Si hay una marca de metrónomo impresa, indica el ID del compás inicial en Notation. Para insertarla, indica también un ID de marca libre.

```ts
import { previewMusicXmlInitialTempo, stageMusicXmlInitialTempo } from "ostf-sdk-development/conversion";

const location = { measureId: "opening-measure", markId: "imported-tempo" };
const preview = await previewMusicXmlInitialTempo(xmlBytes, coreBytes, location);
const result = await stageMusicXmlInitialTempo(xmlBytes, coreBytes, {
  ...location,
  expectedSourceSha256: preview.sourceSha256,
  expectedBaseSha256: preview.baseSha256,
});
```

```python
from ostf_sdk.conversion import preview_musicxml_initial_tempo, stage_musicxml_initial_tempo

location = {"measure_id": "opening-measure", "mark_id": "imported-tempo"}
preview = preview_musicxml_initial_tempo(xml_bytes, core_bytes, **location)
result = stage_musicxml_initial_tempo(
    xml_bytes, core_bytes,
    expected_source_sha256=preview["sourceSha256"],
    expected_base_sha256=preview["baseSha256"],
    **location,
)
```

Los hashes identifican el XML previsualizado y el Core que se editará. Usa los mismos IDs de compás y marca al preparar el candidato. La operación conserva las entradas y devuelve un candidato que la aplicación puede revisar y guardar. El BPM de reproducción queda en el tick de origen cero y el tempo impreso en Notation. El candidato conserva los decimales exactos.

Las demás instrucciones de un elemento `sound` del pasaje seleccionado, como dinámica de reproducción u órdenes de pedal, se señalan con `sound-content-not-imported`. La ubicación señala el propio elemento cuando `typeChild` es cero. La preparación estricta rechaza estas omisiones. La política permisiva devuelve un candidato parcial de tempo con el mismo informe de omisión.

La implementación TypeScript y JavaScript usa Web Crypto para SHA-256. El ejemplo del paquete instalado se ejecuta en Node.js.

El Implementation Profile incluye la oferta `musicxml-opening-tempo` con el identificador de función `org.ostf.sdk.musicxml-opening-tempo.v1`Su declaración acotada enumera MusicXML 4.0 y OSTF Core 6.0.0, con `maxProjectBytes` para la base Core y un límite XML separado en el texto de la declaración. Las aplicaciones que reconocen la función pueden ofrecer la importación del tempo inicial. La comprobación general devuelve `unknown` y marca un Core que exceda el límite como `unsupported`.

| Outcome | Significado |
| --- | --- |
| `complete` | Hay un candidato sin omisiones dentro del alcance del tempo inicial. |
| `rejected` | Hay omisiones en la indicación elegida y el modo estricto no devuelve candidato. |
| `partial` | `allowOmissions: true` en TypeScript y JavaScript o `allow_omissions=True` en Python permite devolver un candidato que conserva las mismas ubicaciones de pérdida en su informe. |

`MusicXmlTempoError.code` identifica restricciones, límites, entradas modificadas y conflictos de edición. Algunos códigos son `unsupported-document`, `tempo-outside-scope`, `source-changed`, `base-changed`, `playback-conflict`y `notation-conflict`Un Core no válido puede producir `SdkError`. [Ejemplo ejecutable y datos de prueba](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="import-one-finite-repeat-from-musicxml"></a>
### Importar una repetición finita desde MusicXML

La vista previa lee MusicXML 4.0 y un Score Core 6.0 independiente existente. Proporciona un mapa JSON que vincule cada compás escrito con un compás Notation y una sección Core. MusicXmlRepeatPreview incluye los rangos verificados, el Performance Plan propuesto y las identidades de las tres entradas.

```python
from ostf_sdk.conversion import preview_musicxml_repeat, stage_musicxml_repeat

preview = preview_musicxml_repeat(xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml")
result = stage_musicxml_repeat(
    xml_bytes, score_bytes, mapping_bytes, plan_id="from-musicxml", accepted=preview,
)
```

TypeScript y JavaScript usan `previewMusicXmlRepeat(xml, score, mapping, { planId })` y `stageMusicXmlRepeat(xml, score, mapping, { planId, accepted })` desde la entrada Conversion. Las entradas son Uint8Array. La vista previa admite hasta 1 MiB para XML y 1 MiB para el mapa, y 8 MiB para Core.

Revisa los intervalos de compases y el orden de los Visit antes de preparar el candidato. La operación recalcula la vista previa aprobada. Si hay diagnósticos de formato, el resultado predeterminado es un rechazo sin candidato. Indica `allowOmissions: true` en TypeScript o JavaScript, o `allow_omissions=True` en Python tras revisar los diagnósticos para obtener un resultado parcial con las mismas pérdidas. Un plan guardado idéntico conserva los bytes de Core. Los cambios en la entrada o la aprobación, y la navegación no admitida, emiten MusicXmlTempoError con un código. [Mapa de compases y ejemplo ejecutable](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="import-one-finite-repeat-into-ostfp"></a>
### Importar una repetición finita en OSTFP

Ambos SDK aceptan OSTFP 2.0 con Core 6.0 y límites de 16 MiB para el archivo, 16 MiB descomprimidos y 256 miembros. Se admite un paquete con solo el Score o con una Production Session de enrutamiento estático. TypeScript y JavaScript exponen `previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId })` y `stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions })` mediante Conversion y la entrada raíz. Revisa la lista de miembros y la identidad del archivo antes de preparar el candidato. El candidato conserva los bytes exactos de todos los recursos vinculados.

Pasar `reviewRecordings: true` en TypeScript y JavaScript o `review_recordings=True` en Python para revisar grabaciones PCM WAVE nativas vinculadas en ambas llamadas. TypeScript y JavaScript aceptan PCM WAVE mono o estéreo. La revisión incluye las ventanas de tramas de origen y su posición en cada Visit. La reproducción ajustada, los fundidos, la política de tono, el comping, la automatización y otros documentos adjuntos requieren revisión aparte.

```python
from ostf_sdk.conversion import preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat

preview = preview_musicxml_ostfp_repeat(
    xml_bytes, package_bytes, mapping_bytes, plan_id="from-musicxml", review_recordings=True,
)
# Review the member changes and recording windows before staging.
result = stage_musicxml_ostfp_repeat(
    xml_bytes, package_bytes, mapping_bytes, plan_id="from-musicxml",
    review_recordings=True, accepted=preview,
)
```

ConversionResult registra el archivo, la ruta y la identidad de Core, el XML, la correspondencia de compases y los cambios previstos en los miembros. Si hay un candidato, output registra su identidad. Se aplica la misma política de omisión. Si el plan ya existe y hay un candidato, se devuelven los bytes del archivo original. [Ejemplo ejecutable de OSTFP](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="efficient-exchange-request-inspection"></a>
## Eficiente inspección de solicitudes de intercambio

`projectOstfpMusicalSnapshot(source, limits)` y `project_ostfp_musical_snapshot(source, limits)` devolver a los padres inmutables `original`Los inspectores `snapshot` OSTFP, y los caminos de miembro omitidos. La proyección fija 5.4 elimina los registros de generación y reproductividad, los mensajes de intercambio almacenados, sus vínculos y los activos vinculados exclusivamente a estos registros. Un vínculo musical mantiene el activo incluso cuando la historia utiliza el mismo ID de activo. El SDK verifica el paquete resultante y todos los vínculos musicales antes de devolverlo. Una entrada ya cerrada y sin historias que se apoya mantiene sus bajos ZIP exactos. Los activos no propietarios, los activos externos y los roles de compañero adicionales requieren una revisión. Los metadatos o extensiones musicales desconocidos requieren una revisión antes de la historia de la cinta.

`makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)` y `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)` vincular un OSTFP fijo sin historia existente para su uso con el alojador de transacciones local. El resultado incluye los inspectores `project` y la comprobada `inventory`. Cada activo debe tener un vinculante a la puntuación o un propietario de Producción, Expresión o DSP apoyado. Un padre histórico, compañeros adicionales o un activo no propiedad requieren una proyección separada. Un inventario recibido que declara la generación nativa, la reproductividad o la historia del intercambio se rechaza durante la inspección.

`makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)` y `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)` regreso `project` y `inventory` para un paquete cerrado Manifest 1.4.0 / Score 5.4.0. El OSTFP original está disponible a través de `project.original`. Los bajos de BoundInventory emitidos están en `inventory.original` y los bajetas de inventario incorporados tienen su propia identidad. Los dos límites se aplican al inventario interno y a todo el registro vinculado, respectivamente. Cada ruta es respaldada por su miembro original. El uso opcional de documentos opacos `application/octet-stream`. Los documentos opacos necesarios, las declaraciones de activos externos y los vínculos no resueltos impiden esta operación.

`readBlobRange(requestBytes, replyId, resolve, { maxBlobBytes, maxChunkBytes, maxMessageBytes })` y `read_blob_range(request_bytes, reply_id, resolve, *, max_blob_bytes, max_chunk_bytes, max_message_bytes)` Retorno exacto `blobChunk` Responder a los bajetas. La llamada de host recibe la solicitud inspeccionada, incluida su envelope original y el rango de byte. Conexión de la llamada al llamador autenticado y sus recursos permitidos. devolver un inmutable `ByteSequence` para un bloque entero autorizado, o `null` / `None` Contenidos no disponibles o no autorizados. TypeScript también acepta un llamamiento sin síntesis.

Los límites de solicitud, el tamaño entero y el tamaño de la respuesta codificada se verifican antes de invocar al resuelto. Una búsqueda negada se da `SDK.UNRESOLVED_RESOURCE`Un límite excedido se da `SDK.RESOURCE_LIMIT`, y los bytes inconsistentes con la identidad completa solicitada `SDK.INVALID_STRUCTURE`. Un hash de chunk que se ajusta solo no puede autorizar o identificar el blob completo. Verificar el mensaje devuelto contra la solicitud original con `restoreEfficientBlobChunk` / `restore_efficient_blob_chunk`.

`inspectEfficientInventoryRequest(source, maxByteLength)` y `inspect_efficient_inventory_request(source, max_byte_length)` inspecciona un inventario limitado de Exchange 1.0.0 de eficaciaRequest y devolve sus bajos de fuente conservados, identificadores de correlación y proyecto, digestión de inventario opcional y límites declarados. Las extensiones se conservan en los bajos originales. Otras operaciones no están apoyadas por este punto de entrada. No realiza ninguna actividad de búsqueda de inventario, publicación o transporte.

`inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes)` y `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes)` Inspecciona un registro independiente de Exchange BoundInventory. Verifican la base canónica 64, la longitud, la digestión y la igualdad de JSON que se puede leer, conservan el registro original y los bytes de inventario descodificados, e inspeccionan los caminos declarados del miembro y las identidades del descriptor. La función TypeScript es asíncrona. Un mapa opcional de los caminos de miembro exactos a los valores de ByteSequence permite los controles de disponibilidad locales. Una identidad de Manifest que se ajusta se sigue con la comparación de visión JSON. Los resultados reportan desaparecidos, verificados, identidad-mismatch o manifest-view-mismatch por miembro. Se inspeccionan los puntos finales vinculantes de manifiesto y las claves vinculantes duplicadas; los documentos locales verificados por identidad también proporcionan pruebas per-binding para los tipos de recursos nativos, los IDs y los metadatos. Una declaración comparada no implica que los bajos de activos se suministran; la disponibilidad del miembro se informa por separado.

`inspectEfficientInventoryResponse` y `inspect_efficient_inventory_response` acepta el envase de respuesta de inventario completo con los mismos límites de mensaje/bits descodificados y miembros locales opcionales. Conservan el envase en el original y el inventario decodido distinto en inventoryBytes / inventory_bytes. La respuesta expone su ID de mensaje y la correlacin opcional inReplyTo.

`inspectEfficientBlobRequest` / `inspect_efficient_blob_request` inspecciona un intervalo de byte medio abierto bajo los límites de mensajes y chunk suministrados por el llamador. `inspectEfficientBlobChunk` / `inspect_efficient_blob_chunk` Verificar el rango exacto solicitado y la identidad de blob, corelación de respuesta opcional, canónico Base64 y digestión chunk. El inspector de tipografía es asíncrono. Ambos conservan el envelope original; la inspección de chunk también devuelve los bytes decodados. Utilice assembleEfficientBlob / assemble_efficient_blob para asamblar fragmentos inspeccionados bajo los límites de total-byte y chunk-count. Se aceptan piezas fuera de orden y sobrecubiertas idénticas. Los errores, los conflictos, las identidades incorrectas y la digestión final equivocada se rechazan sin devolver un blobo parcial. Un blobo vacío todavía requiere un chunk vacío inspectado.

`makeEfficientBlobChunk` / `make_efficient_blob_chunk` autor una respuesta de un llamador-suportado inmutable blob completo y una solicitud inspeccionada. La identidad completa del blob debe coincidir antes de que se copie el rango solicitado. Se aplican los límites de chunk y byte de mensaje suministrados por el llamador, y la respuesta registra el ID de solicitud y el digesto de rango real. No se realiza ninguna búsqueda de transporte o cache.

`inspectEfficientFragmentRequest` / `inspect_efficient_fragment_request` Inspectar los límites de la mensaje y el número del selector, la identidad de inventario pintada, la síntese de JSON Pointer, el propósito de selección y la estructura opcional de EntityRef. Transmitir la solicitud inspeccionada al resuelto para selecciones locales.

`resolveEfficientFragment` / `resolve_efficient_fragment` devolución de bajos de carga de fragmentos UTF-8 limitados seleccionados desde el local Score o compañero JSON identificados por un inventario inspeccionado. Cada selector proporciona un valor exacto o una omisión. La incorporación de la entidad y la lista de dependencias permanecen pendentes; las dependencias solicitadas son casi incompletas.

`inspectEfficientFragmentResponse` / `inspect_efficient_fragment_response` inspectar la correlación de la cubierta de respuesta, la longitud exacta del byte de carga, el inventario y los vínculos de miembro, y una entrada o omisión por selector. El cierre de la dependencia se informa como el estado declarado del remitente. La resolución local puede corroborar los identificadores de secuencias y secciones no propiedad de Core 5.4.0 en sus posiciones de recogida exactas.

`verifyEfficientFragmentValues` / `verify_efficient_fragment_values` Compare las entradas de respuesta con los documentos locales exactos y reportar la evidencia por selector, incluidos los documentos no disponibles y los valores incorrectos. La generación local puede listar las dependencias directas de activos para objetos de Recursos Core seleccionados con evidencia vinculante de inventario correspondiente. Continúa reportando el cierre de la dependencia solicitada como incompleta.

`reconstructEfficientBlobRecipe` / `reconstruct_efficient_blob_recipe` Tomar los bajos JSON de BlobRecipe independientes, los límites para los bajos de entrada y salida y los segmentos, así como un mapa clave SHA-256 de los bajos locales inmutables. Verifican las identidades de código de copia completas, las identidades del segmento literales, la longitud total y el SHA-256 final antes de devolver los bajos reconstruidos exactamente. El tipo es asíncrono. No se apliquen ni se apliquen ninguna propuesta.

`inspectEfficientProposal` / `inspect_efficient_proposal` Mantenga un envuelto proposto y sus bytes de BoundProposal decodados por separado. Verifican la longitud exacta de la propuesta, el SHA-256 y el valor leible, coinciden los snapshots suministrados con los pines de la propuesta, y verifican las identidades de la salida de la receta contra el inventario de resultados cuando esté presente. Una falsa bandera de disponibilidad significa que las verificaciones correspondientes no pudieron ser realizadas. El punto de entrada no valida el alcance de la mutación, reconstruye recetas, etapa o aplica propuestas.

La inspección propuesta valida el cambio de roles de descriptor, los requisitos de digestión antigua/nuevas, los caminos únicos y la síntese de indicadores permitida/protegida. Cuando ambos inventarios pinados están disponibles, verifica la contabilidad de cambio de miembro y protege los metadatos Manifest. El campo ChangeChecked / member_changes_checked registra esta cobertura. Los mapas de documentos locales opcionales antes/después permiten verificaciones de alcance JSON. documentScopes / document_scopes reportan entradas no disponibles. Los cambios vinculantes manifestados deben ser atribuibles a los documentos declarados o a los cambios en los activos; la validación semántica de los vínculos nativos resultantes permanece pendiente.

`checkEfficientProposalResources` / `check_efficient_proposal_resources` Prefiguración local. Ofrece explicitamente inventarios conservados, un mapa hash-key de blobs inmutables y límites de OSTFP. La falta de identidad exacta produce recursos de espera. Las entradas completas se reutilizan en la validación de OSTFP limitada en memoria y las verificaciones del alcance de documento. El resultado de los controles locales es sólo evidencia local. Los blobs resultantes perdidos se pueden reconstruir desde fuentes de copias y literales exactamente conservadas. Se informa de una fuente de copia ausente por identidad exacta; las fuentes reconstruidas no se reutilizan como fuentes de copia en la misma propuesta. La aceptación de los huéspedes y el estadio duradero permanecen pendentes.

`EfficientTransactionStore` Conserva registros limitados, en memoria para un solo alojamiento seleccionado llamador autenticado y nombre de servicio. Las retransmisiones idénticas devuelven el snapshot retenido. `refresh` registrar nuevas evidencias y avanzar la secuencia sólo cuando el snapshot local cambia. La finalización local utiliza la espera-host; el anfitrión expresa expresamente la aceptación de la transición a la preparación. Los snapshots terminales conservan su identidad y cuentan contra el vínculo de retención. Esta tienda no tiene persistencia duradera, transporte o operación de compromiso.

`makeEfficientProposal(baseArchive, resultArchive, intentBytes, limits)` y `make_efficient_proposal(base_archive, result_archive, intent_bytes, limits, *, max_proposal_bytes, max_inventory_bytes, max_record_bytes, max_message_bytes)` Tomar completos fijos 5.4 snapshots musicales del mismo proyecto. En TypeScript, añade los cuatro límites de camelCase al objeto de límites ZIP. El SDK limita la intención de UTF-8 y la propuesta decodificada con el límite de la propuesta. La intención requiere `messageId`, `transactionId`, `idempotencyKey`La propuesta `id`, `origin`, `documents` y `assets`y permiten una opción `description`. Cada cambio especifica su miembro exacto. `path` y `operation` (Añadir, eliminar o reemplazar) Los cambios en el documento también requieren `allowedPointers` y `protectedPointers`. El SDK obtiene hashes antiguos y nuevos de los snapshots suministrados y verifica los inventarios nativos y los cambios JSON. La inspección devuelta contiene el inmutable envasado propuesto en `original`bits de la propuesta vinculada y ambos inventarios verificados. Entregar ambos registros de inventario al destinatario o reutilizar los mismos inventarios retenidos. La propuesta contiene una lista vacía de recetas. Transferencia de los bloques completos perdidos a petición. El anfitrión actúa en estación y se compromete. [Intento de ejemplo](../../../../examples/sdk/score-proposal-intent.json)

`inspectEfficientTransactionRequest` / `inspect_efficient_transaction_request` Verificar el estadoRequest y descargar los envueltos. Utilice queryDigest / query_digest para encontrar la propuesta exacta que se mantiene. Sólo un discard aprobado por el anfitrión debe invocar la transición de la tienda. `makeEfficientProposalStatus` / `make_efficient_proposal_status` serializar un estado de cable retenido con corelación de respuesta opcional. La fase de espera-host local no es serializable, y las capturas rechazadas requieren un código de diagnóstico de cable.

`inspectEfficientProposalStatus` / `inspect_efficient_proposal_status` Conservar y validar un envase de estado recibido. `advanceEfficientProposalStatus` / `advance_efficient_proposal_status` Comparación de dos estados inspeccionados vinculados a la misma transacción y propuesta. Retenen la visión más nueva, ignoran las respuestas más antiguas y las retransmisiones idénticas, y rechazan contenidos conflictivos en la misma secuencia o una transición de un estado terminal.

Cuando se construye con un espacio de nombre de host explícito, EfficientTransactionStore exporta un punto de control limitado y lo restaura al ajustarse al espacio de nombre esperado. La restauración conserva las identidades exactas de la propuesta, las claves de identidad, la secuencia de estado y el estado terminal. Los registros previamente preparados requieren un fresco prefixo y aceptación antes de volver a estar listos. Los anfitriones son responsables de almacenar el punto de verificación atómicamente y cargar su última copia confiada.

`EfficientCommitHost` es un anfitrión de referencia sincronizado en memoria para un proyecto y un espacio de nombre autenticado. Compara los miembros de snapshot musicales decodificados y los vínculos antes de comenzar, requiere un control de autoridad/dependencia de host y publica un resultado completo y una recepción idempotente en la memoria. El estado aplicado es terminal. Este alojador de referencia no proporciona ingresos duraderos. La APIs separada de comisión inspecta las solicitudes y inspecta o serializan los ingresos sin aplicar una propuesta.

`inspectEfficientCommitRequest` / `inspect_efficient_commit_request` Conservar una solicitud de compromiso y su clave de transacción, propuesta y idempotencia. Los correspondientes inspectores y serializadores de resultados de compromiso requieren la digestión del inventario de resultados esperados. Las recetas aplicadas deben identificar ese resultado exacto; las recetas desconocidas deben contener un diagnóstico de resultado desconocido. El tratamiento recibido no cambia el estado de vida.

EfficientCommitHost punto de verificación y restablecimiento pacote las transacciones retenidas, los ingresos y la identidad de inventario activo en un registro de almacenamiento limitado. La restauración requiere el inventario activo exacto y el espacio de nombre de transacción esperado, y verifica la cobertura de ingresos aplicados en ambas direcciones. Recuperar devolverá un resultado explícito desconocido para una clave ausente. Persiste y cargue el último punto de verificación confiado atómicamente en el alojador; el SDK no lo escribe en el disco.

`saveEfficientCheckpoint` / `save_efficient_checkpoint` Publica condicionalmente un único punto de verificación conjunto por nomespace y revisión de almacenamiento anterior. Por reconocimiento incerto, re-lean una vez y aceptan sólo una nueva revisión con los bytes exactos propuestos. De lo contrario, se reportan desconocidos sin retiro. Un adaptador de SQLite concreto está disponible como la subpasta Node opcional `./storage/sqlite` Y como Python `SqliteEfficientCheckpointStorage`.

<a id="sqlite-save-receipts"></a>
### Comprobantes de guardado de SQLite

Al conciliar un guardado tras perder la respuesta, TypeScript y JavaScript conservan la revisión y los bytes de la misma lectura. La coincidencia de los bytes acredita el contenido guardado actual. Para confirmar una operación concreta, consultar el recibo correspondiente a su ID.

Para confirmar una operación concreta de guardado en SQLite, pasa un identificador de operación como cuarto argumento de `replace`. SQLite confirma el punto de control y su comprobante juntos. Conserva el espacio de nombres, la revisión de almacenamiento anterior, los bytes inmutables propuestos y el identificador para consultar el comprobante más tarde.

El adaptador SQLite vuelve a leer el recibo antes de confirmar. Si falta el recibo o su revisión difiere de la revisión guardada, el adaptador revierte el guardado y devuelve`SDK.INVALID_STRUCTURE` Devolveremos el.

Si el gestor puede detenerse antes de recibir el resultado, registra antes de escribir el espacio de nombres, la revisión base de almacenamiento, el identificador de operación y la identidad exacta de los bytes propuestos. Para consultar el comprobante, puedes usar esa identidad en lugar de los bytes originales. Incluye SHA-256 y la longitud completa en bytes. [Ejemplo de reinicio del gestor](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

Llamada `readSaveReceipt` / `read_save_receipt` con esos cuatro valores si se pierde la respuesta. Un comprobante coincidente devuelve la revisión original, aunque se haya guardado después. Si no hay comprobante, el resultado sigue sin confirmar. Si se usa el mismo identificador confirmado con otra revisión base u otra identidad de bytes, se devuelve `SDK.IDEMPOTENCY_CONFLICT`. La repetición exacta de una operación ya confirmada devuelve su comprobante sin escribir de nuevo. El comprobante identifica una confirmación anterior. Lee el punto de control por separado para obtener la revisión actual. [Diagrama y ejemplo ejecutable](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

En la línea Node.js 22.x, la invocación por defecto de este adaptador opcional requiere 22.13.0 o más tarde con `node:sqlite` permiten . El adaptador de Python requiere una construcción de Python con `sqlite3`. Los objetivos de tiempo de trabajo de los paquetes documentados y los tiempos de trabajo exactos ejercidos por los controles de distribución se registran en [SDK alcance](../../../../sdk/SCOPE.json). [Node.js Historia de los módulos SQLite](https://nodejs.org/download/release/latest-jod/docs/api/sqlite.html)

<a id="python-midi-session-preview"></a>
### Python MIDI sesión vista previa

`ostf_sdk.midi_session` exportaciones `Session`, `Snapshot`, `Selection`, `LISTEN` y `EDIT`. Uso `Session.prepare` y `Session.validate` para inspeccionar una respuesta de la herramienta. Después de la confirmación del usuario, `Session.apply` o rutas eventos de audición o devuelve la instantánea comprometida del anfitrión para `Session.undo`. [Firmas, callbacks y límites](python/README.md#midi-session-preview) · [consumidores independientes](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="optional-ostf-tools-discovery-draft"></a>
### Proyecto Opcional de Objetos de Descubrimiento OSTF

El [Python negotiation contract](python/README.md#tools-negotiation) garantiza un nuevo diccionario y una lista o `None` a través de ambos `ostf_sdk` y `ostf_sdk.tools`.

El [contrato de negociación de TipoScript](typescript/README.md#tools-negotiation) cubre la función de selección pura en ambos caminos de importación. Mantenga el borrador existente. El descubrimiento, el transporte y la ejecución conservan su propia madurez.

`draftVst3ToolDiscoveryId` / `DRAFT_VST3_TOOL_DISCOVERY_ID` Identifica la interfaz de descubrimiento experimental. `negotiateDraftTool` / `negotiate_draft_tool` acepta las declaraciones de capacidad decodificadas y devolve la mayor revisión compartida con ID de operación único usable, o `null` / `None` Cuando la intersección es vacía. El adaptador proporciona la declaración decodificada después de la descoberta de la interfaz. El descubrimiento nativo de VST3 requiere una implementación adicional. [Proyecto de herramientas](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

Tipos de tipografía `DraftVelocityHost` Es una referencia de transacción en memoria. llamadas `select(noteIds)`Entonces `stage(selection, changes)` con `{noteId, before, after}` los valores. Uso `null` de una velocidad original no especificada. llamadas `commit(transaction)` para aplicar el conjunto completo, `discard(transaction)` para abandonarlo, o `undo()` para restaurar el último estado comprometido. El anfitrión posee las maneras y rechaza las revisiones de acero. El almacenamiento duradero, la escritura de archivos de proyecto y la integración nativa de plug-in requieren un adaptador de alojamiento.

El proyecto C++ header declara `IToolDiscovery` y `readToolDescription`. El anfitrión suministra el componente y valida el JSON devuelto antes de la negociación. El test C++ ejerce un mock de componentes en proceso. [C++ construye instrucciones](cpp/README.md)

`writeDraftCoreNoteVelocities(source, maxByteLength, {trackId, clipId}, selectedNoteIds, changes)` / `write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes)` Preparar una salida de Cuervo 5.4.0, 6.0.0-draft.1 o 6.0.0 candidato para notas de Clip directas. Python acepta `DraftVelocityChange(note_id, before, after)`. Ambos SDKs comprobar los valores originales, devolver las secuencias de byte originales y editadas y reabrir el resultado. El anfitrión suministra la base prevista y ahorra la producción. La resolución TakeGroup y las actualizaciones de pin de paquete son operaciones separadas.

La edición de un solo clip de la OSTFP es el argumento final de TypeScript. `{ candidate: true }`En Python. `candidate=True` Dejo que se especifique. Devolver el ZIP que se abre de nuevo en el candidato Reader. En varios clips, el mismo candidato se entrega a una API de almacenamiento simultáneo. El mismo nombre de candidato se entrega también a la conservación de la salida comp. Sólo se puede actualizar las notas de los clips de salida que pertenecen a Take Group y Comp.

`writeOstfpNoteVelocities` / `write_ostfp_note_velocities` toma un archivo OSTFP 1.4, su esperada identidad completa, límites ZIP y la misma selección y cambios directos de Clip. El camino de paquete acepta un puntuación con activos locales y la producción opcional 0.7.0 con tracción gratuita, tracción de audio, canales de autobús y maestro y rutas de salida/envio acílico. Las referencias o ciclos de ruta invalidas requieren una revisión con razón `production-routing-invalid`. Refría el hash de los resultados, la dependencia de la producción y su digestión Manifest cuando está presente, y reabre el ZIP resultante antes de devolver sus bytes. El mismo alcance acepta la automatización del mixer de canal y envío con dueños indiscutibles, líneas válidas y puntos válidos. Automatización, notas de producción de texto libre y listas de dispositivos explícitamente vacíos conservan sus bajetas. Actividades de producción con propósito `other` o `audioSource` que se conservan si cada uno tiene una localidad explícita `productionAsset` La validación de los paquetes por parte del inspector. Para una fuente de audio, el autor verifica los campos de muestra declarados sin decodificar al miembro. Las regiones de audio ordinarias en los canales Track o Audio Track conservan sus posiciones Tick, ventanas de marco de fuente, fadas y configuraciones de reproducción. El escritor también conserva grupos limitados de audio mutado Tomar candidatos con una lista Comp vacía y selección activa cero. Verifica la propiedad del candidato y los intervalos. También conserva los Comps de modo regional salvos, incluyendo transiciones lineales con comparaciones exactas de fuente. Los intervalos de salida deben cubrir con exactitud todas las selecciones de fuente y dejar el silencio descuberto. Cada resultado debe corresponder a sus cuadros, ganancias y fallas del candidato. Los Comps de modo renderizado salvos se pueden conservar con referencias de salida válidas y vinculados separadamente a los candidatos y a los activos renderizados. Este camino mantiene el audio existente sin regenerarlo. Las sobreridas de Visita final salvas se conservan cuando el plan, Visita y Comp seleccionado se resuelven y la Visita intersecte el grupo. Un nulo de sobredos sigue siendo silencio explícito. Las políticas de selección en vivo y el historial de selección salvado se conservan después de comprobar su estructura, las referencias actuales de los candidatos, los pesos y la creciente secuencia de historias. Los ID de Comp históricos pueden referirse a los registros eliminados. Los anchores de la sección de Audio Take Group deben resolver de manera única y intersectar el grupo. Las referencias deben ser resueltas dentro del grupo sin ciclos; los metadatos de origen y calificación se conservan después de las verificaciones estructurales y de rango de calificación. El ahorro no lanza el playback ni apunta la historia. El audio Take Group Validator reportes `rendered-output-reuses-source-asset` Cuando una rendida de la renta Comp designa un activo candidato de su grupo. Las tareas de transición ambiguas o las comparaciones inexactas, ganancias o fadas impiden ahorrar. El audio Take Group Validator reportes `transition-output-coverage` Cuando un Comp de modo regional con transiciones tiene escasos o se extiende más allá de sus selecciones de fuente. Una salida fuera de las ventanas de transición dentro de una selección de fuentes todavía se verifica para la correspondencia de marco, ganancias y fadas. Las conclusiones que sobrepongan una ventana también se comparan cuando las direcciones fadas y las extensiones declaradas identifican únicamente a su candidato izquierdo o derecho. Otros fines o falta de vinculaciones requieren revisión. Otras configuraciones de compañero requieren una revisión separada.

Cuando la revisión de compañero bloquea la escritura, `OstfpVelocityEditReviewError` Mantener el `SDK.UNSUPPORTED_FORMAT` Diagnóstico y adiciones `reviews` en orden manifiesto. Cada entrada contiene la ruta del documento (`documentPath` / `document_path`2) El papel y la revisión de las razones. Un rendimiento retenido en el ejemplo fijo 05 ads `dsp-retained-render` junto a `dsp-graph`. Una escritura bloqueada no produce ningún paquete editado.

`inspectOstfpVelocityEditScope(source, limits)` / `inspect_ostfp_velocity_edit_scope(source, limits)` Se realiza una inspección limitada, leída-sólo de OSTFP 1.4. pasaporte `{ candidate: true }` como el tercer argumento de TypeScript o `candidate=True` en Python para el candidato OSTFP. Devuelve la identidad de archivo exacta, el nivel del Manifiesto `packageReviewRequired` / `package_review_required` bandera y las mismas reseñas de compañeros ordenados utilizadas por el escritor. Transmitir la identidad a la operación escrita. El autor verifica de forma independiente la selección, los valores de velocidad originales y los bytes de archivo actuales.

Usa la inspección común de paquetes antes de solicitar cambios de velocidad, adiciones de escala o divisiones de notas. Devuelve la misma identidad del archivo, el indicador de revisión del paquete y los motivos por documento que la API de velocidad. Selecciona el lector con la misma opción que usa el escritor. Al preparar el cambio, pasa la identidad devuelta para que el escritor pueda rechazar un proyecto modificado. El escritor comprueba por separado la selección y la propuesta.

```text
TypeScript / JavaScript  inspectOstfpToolsEditScope(source, limits, { candidate: true })
Python                   inspect_ostfp_tools_edit_scope(source, limits, candidate=True)
```

Para un anfitrión que ha recogido una edición propuesta, un flujo de ahorro conservador es:

```ts
const scope = await inspectOstfpVelocityEditScope(openedBytes, limits);
if (scope.packageReviewRequired || scope.reviews.length > 0) {
  showReview(scope);
} else {
  const edited = await writeOstfpNoteVelocities(
    currentBytes, scope.archiveIdentity, limits, target, selection, changes,
  );
  persistEditedArchive(edited);
}
```

Utilice el control de revisión del anfitrión cuando persiste el archivo devuelto para gestionar los cambios concurrentes después de `currentBytes` Se ha leído.

TypeScript y JavaScript capturan el objetivo, los ID de las notas seleccionadas, los valores de velocidad y los límites ZIP cuando `writeOstfpNoteVelocities` empieza. Los cambios en los objetos del llamante mientras la Promise está pendiente afectan a una llamada posterior.

<a id="generation-exchange-11-project-artifacts"></a>
### Generation Exchange 1.1 Proyectos de artefacto

`inspectGenerationProjectArtifact(descriptor, source, limits)` / `inspect_generation_project_artifact(descriptor, source, limits)` Valida un descriptor de ProjectArtifact y verifica la identidad original completa de OSTFP ZIP antes de la inspección del paquete limitado. El resultado expone la identidad del archivo y la inspección del paquete por separado. La URI es inerte. `verifyGenerationRequestMember(artifact, path, sha256, byteLength)` / `verify_generation_request_member(artifact, path, sha256, byte_length)` devolverá al miembro conservado después de su verificación exacta independiente. El uso de errores de forma `SDK.INVALID_STRUCTURE`, uso incorrecto `SDK.STALE_ARTIFACT`. Estos APIs cubren archivos y identidad de miembro seleccionada. La validación de la presentación y el cierre de la dependencia del candidato están pendentes.

`inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)` y `inspect_generation_submit_binding` comprobar la identidad de solicitud decodificada, el valor JSON de la solicitud en línea y el miembro exactamente seleccionado en el proyecto de solicitud obtido independientemente. El resultado conserva el mensaje original y los bajos de solicitud descodificados. La validación completa del esquema de solicitud, la selección de compañeros y el cierre de la dependencia permanecen pendentes.

`inspectGenerationCandidateBinding` / `inspect_generation_candidate_binding` Correlación de una publicación con un Sitio verificado y ID de trabajo esperado, verifica el archivo de resultados y almacenado Candidato/Request, y devolve la publicación original, inspección de archivos de resultados, secuencia y ambos secuencias de context byte almacenados. La progresión de la secuencia, el cierre y la adopción de las imágenes de fotos de nieve permanecen operaciones separadas.

Los candidatos también se exponen `baseContext` y `outputContext` (`base_context`, `output_context` en Python) como las inspecciones OSTFP limitadas. Verifica los puntuaciones de puntuación y pino de producción opcional, rechaza los compañeros de generación/reproducibilidad nativos, y rechaza los usos desconocidos de los recursos musicales, los activos externos y los documentos opacos requeridos. Las selecciones de salida, los datos históricos únicamente opacos y el cierre transitivo completo todavía requieren validación.

Candidatos informes obligatorios `outputSelections` y `missingRequiredOutputIds` (`output_selections`, `missing_required_output_ids` en Python). El estado de selección describe la resolución de las selecciones de todo el proyecto o puras JSON Pointer en el contexto de salida. Los IDs requeridos son particularmente ausentes cuando no hay nombre de salida del candidato. La cobertura y la aceptación requieren controles adicionales.

Exposiciones obligatorias de candidatos `activeContextStatus` (`active_context_status` en Python). La comparación cubre los descriptores Score, Production, Expression y Portable DSP y los vínculos de activos lógicos directos; informa `match`, `mismatch` o `unsupported`. No establece cierre transitorio ni elegibilidad para la adopción.

La solicitud de envío obliga a resolver la solicitud almacenada, la capacidad/oferta seleccionada y el contexto de base y las exposiciones `baseContext` y `activeContextStatus`. Los candidatos también se exponen `baseContextStatus`, la comparación de estado-música desencadenada contra la base Submit. Python usa los nombres de la especie.

La prueba de selección de la salida incluye `coverageStatus` (`coverage_status` en Python). `corroborated` cubre una reclamación completa con granularidad correspondiente, sin escasez y conjuntos de selectores iguales resueltos para la selección, el universo y la unión cubierta. Otras reivindicaciones son `unverified`. Esta evidencia no representa la calidad musical ni la aceptación.

El resultado de la selección incluye `entities`. Las referencias Core Track y Sección sin un propietario solo se resuelven cuando el ID correspondiente es único en la colección de puntuaciones. Las referencias perdidas/ambiguas no se resuelven; otros tipos de entidad o espotas del propietario no se apoyan. La cobertura puede corroborar mezclas iguales de indicadores y entidades apoyadas.

El resultado de la selección incluye `ranges`. Los intervalos positivos de fuente-tick se verifican frente a la duración del horario declarado. Los intervalos de rendimiento-tick deben encajarse dentro del llamado Visit en el horario global ordenado planificado. Los dominios de marco y los anchores de punto permanecen sin soporte.

Frama de fuente rango de soporte vinculado RIFF/WAVE integral PCM audioSource activos con etiqueta de formato 1, uno o dos canales y 8/16/24/32 bits por muestra. El SDK derive el alcance del marco de los tamaños de los chunk y bloquea la alineación y verifica la declaración de producción. Esta operación no decodifica ni proporciona valores de muestreo. Otros formatos y anchores de punto permanecen sin soporte.

Presentación de exposiciones `scopeAnchors` (`scope_anchors` en Python) con evidencia para las entradas de alcance de longitud cero. Los tics de fuente, los tics de rendimiento y los offsetes integrados de PCM WAV se resuelven únicamente en una insert/continua meta escrita vinculada al contexto básico y dentro de su límite coordinado. El límite marco final se apoya como punto. Los resultados de los candidatos de longitud cero siguen sin resolver.

Los registros de las entidades nucleares y de producción se apoyan para la evidencia de selección de la producción del candidato. Las referencias de Nested Core requieren del propietario registrado; los ID de entidad duplicados permanecen no resueltos. Las referencias de producción utilizan el compañero almacenado en el mismo contexto. Los dominios de modelo, notación y audio permanecen no apoyados.

La prueba de selección del candidato también resuelve los tipos de entidades registrados Model, Notation y Audio en sus perfiles limitados 1.0.0. La notación utiliza un espacio de nombre de identificación compartido y un titular de documento de notación opcional. La identidad de la operación de audio se desciende a su plan de edición. La resolución establece la presencia y el acuerdo de propietario; las dependencias transitorias y la ejecución son separadas.

Presentación y exhibición del candidato `resourceBindings` (`resource_bindings` en Python) para los campos de recursos de generación explicit apoyados. Cada hallazgo da su JSON Pointer y ID, informes vinculados, no vinculados o indeclarados, y exponen bajos inmutables para las entradas limitadas. El resultado cubre las referencias directas y su Manifiesto vinculante.

Los vínculos de recursos incluyen los parámetros de restricción, el estado de continuidad y la configuración y el entorno del motor seleccionado. El `source` El campo identifica la raíz de cada indicador como `request`, `candidate` o `companion`.

Selección de candidatos expuestas `audioDependencies` (`audio_dependencies` en Python) para los enlaces registrados de Audio Model. Los hallazgos identifican la fuente, el campo, el objetivo y el estado de resolución, incluyendo tener IDs de Plan Edit para las operaciones. El itinerario incluye operaciones seleccionadas y enlaces registradas de fuentes y activos. Snapshot lookup es local y los nodos repetientes se visitan una vez. Los enlaces de evidencia y las dependencias de perfil cruzado permanecen incompletos.

Selecciones de salida expuestas `scoreDependencies` (`score_dependencies` en Python) para los enlaces de modelo y notación apoyados. Cada entrada identifica la fuente, el campo, el índice de array opcional y la resolución del objetivo tipada. Un modelo repetido o nodo de notación se cruza una vez por salida. Los hallazgos abarcan los campos registrados implementados por el SDK.

La evidencia de dependencia de puntuación también sigue los campos de notas registrados. Los nombres de campos incluyen la ubicación neta, como `grace.anchorEventId` y `harmony.coreRefs`.

Los resultados de la dependencia de audio incluyen `targetDomain` (`target_domain` en Python). Audio Objeto `relatedEntities` y `musicalObjectId` que se resuelven contra el mismo contexto de producción. Los enlaces de modelo y notación resueltos contribuyen a la puntuación de los resultados de dependencia.

La evidencia de dependencia del áudio también compara la fuente declarada, la entrada de Render, el rendimiento y la configuración del motor SHA-256 pines con identidades Manifest-bound. Los hallazgos pueden llevar valores esperados y reales de SHA-256 y retorno `digest-mismatch` en el desacuerdo. No se realizan análisis de forma de onda ni mediciones de reconstrucción.

Los enlaces de dependencia de puntuación y audio apoyados se cruzan en ambas direcciones. Los identificadores visitados y los ID de operación que poseen se mantienen por salida a lo largo de la traversa, por lo que los ciclos de perfil cruzados terminan y las hallazgos mantienen el borde de fuente.

`validateGenerationCandidate(binding)` / `validate_generation_candidate(binding)` devuelve el diagnóstico local del candidato inspeccionado. Incluyen los productos necesarios desaparecidos, las cuestiones relativas a la proyección de contextos, las vinculaciones de recursos, la selección de productos y las conclusiones de la cobertura, y las dependencias no resueltas. El [contrato de diagnóstico estable](../examples/sdk/generation-validation/README.md#validation) fija código, severidad, propietario, orden y referencias de evidencia cero. Los índices de evidencia abordan los hallazgos almacenados correspondientes. Un resultado libre de diagnóstico se ve abarcado por estos cheques y no concede ninguna adopción.

`inspectGenerationSubmission` / `inspect_generation_submission` Correlación de una respuesta de presentación a su Submit inspeccionado. `inspectGenerationJobState` / `inspect_generation_job_state` Compare un estado completo con el retrato actual conservado, devolviendo avanzados, estallados o reproducidos y preservando bytes. La corroborización del artefato de los candidatos y el rastreamiento histórico de conflictos de secuencia siguen pendiente.

`correlateGenerationCandidate` / `correlate_generation_candidate` comparar a un candidato inspectado con un estado de trabajo retenido. Devolve el estado de trabajo listado o esperado, y detecta los conflictos de trabajo, solicitud exacta y publicación. Una entrega previa del mismo candidato puede ser suministrada para el valor inmutable del candidato y los cheques de archivo resultantes.

`inspectGenerationStatusReply` / `inspect_generation_status_reply` Correlación de una solicitud de estado y respuesta de estado de trabajo, preservando la solicitud original y recibiendo una imagen de fotos. Los snapshots de trabajo exponen el progreso validado opcional; los registros suministrados sucesivos en la misma fase deben mantener unidad y total y no pueden disminuir las unidades completadas.

`inspectGenerationCancellationReply` / `inspect_generation_cancellation_reply` Cancelación y cancelación. Conserva la solicitud y recibe una imagen, valida la solicitud, ya terminada y rechazada, y utiliza las mismas reglas de avance, estreno y reproducción como el estado del trabajo.

`inspectGenerationJobHistory` / `inspect_generation_job_history` Valida los snapshots retenidos en orden de secuencia, colapsa entregas iguales, verifica la historia de la fase y correlaciona las publicaciones suministradas. Se informa de los IDs actuales del candidato sin la evidencia de publicación suministrada y conserva los envueltos originales conservados.

`inspectGenerationCapabilities` / `inspect_generation_capabilities` Conserva y correlaciona los envueltos de descubrimiento. `correlateGenerationOffer` / `correlate_generation_offer` Compare la capacidad anunciada con el Submit congelado y verifica el funcionamiento, el modo y el número de la oferta seleccionada. Las omisiones filtradas no están confirmadas. La publicidad es separada de la aceptación del trabajo.

`compareDraftVisitDurationLimit` / `compare_draft_visit_duration_limit` selecciona explícitamente la comparación decimal del borrador. Proporciona los bytes JSON originales del Score OSTF 5.4.0, 6.0.0-draft.1 o candidato 6.0.0 y los bytes JSON originales del objeto Offer elegido que contiene `maxDurationSeconds`. El techo de byte se aplica por separado a ambos documentos. La gama semi-abierta seleccionada debe estar dentro de una única visita finita. Su comienzo se encuentra en el ácido de Performance Tick plano y incluye las longitudes de las visitas anteriores en orden ordinario. Cuando el resultado se omita `timeline.duration`, las ramas finitas de fuente Visit definen la ventana de comparación. Una duración declarada debe ser válida y vincular las ramas de fuente. Cuando un Visit selecciona varias Secciones, la comparación utiliza el autor `sourceSectionIds` ordenar y aplicar el ritmo de fuente independientemente en cada sección. El resultado es `within-limit` o `incompatible`. Esta API evalúa sólo la duración. Descubrimiento, identidad de capacidad y corroboration de envío utilizan las APIs de inspección de intercambio de generación anteriormente.

`compareCandidateSourceDurationLimit(scoreBytes, offerBytes, maxDocumentBytes, { startTick, durationTicks })` y `compare_candidate_source_duration_limit(score_bytes, offer_bytes, max_document_bytes, *, start_tick, duration_ticks)` Utilice el ácido Source Tick del candidato 6.0.0. Un rango positivo de longitud medio abierto debe adaptarse a su explícito `timeline.duration`. Los cambios de BPM dentro de ese rango dividen la suma decimal exacta. Un límite ausente o un rendimiento de ritmo efectivo ausente `SDK.UNRESOLVED_RESOURCE`. Los límites aritméticos de 128 y 2048 bits también se aplican a las ramas de Source Tick.

`await compareCandidateFrameDurationLimit(archiveBytes, limits, offerBytes, maxDocumentBytes, { assetId, startFrame, frameCount })` y `compare_candidate_frame_duration_limit(archive_bytes, limits, offer_bytes, max_document_bytes, *, asset_id, start_frame, frame_count)` Utilice el reloj de un candidato OSTFP 2.0.0 Activo de producción. Pasar su ID de documento-local y un rango semi-abierto no vacío. El lector del paquete verifica la vinculación y digestiona. El lector RIFF/WAVE verifica el número de cuadros, los canales y la tasa de muestra contra la declaración de producción. La comparación utiliza la proporción reducida de cuento de marco a la tasa de muestra de fuente y el límite decimal literal. Un ID no resuelto, metadatos de PCM conflictivos o resultados de punto final fuera de rango `SDK.UNRESOLVED_RESOURCE`. Desaportaciones de codificación de audio `SDK.UNSUPPORTED_FORMAT`. Los errores de inspección de paquetes se propagan.

```ts
const status = compareDraftVisitDurationLimit(scoreBytes, offerBytes, 100_000, {
  performancePlanId: "plan", visitId: "visit", startTick: 0, durationTicks: 960,
});
```

```python
status = compare_draft_visit_duration_limit(
    score_bytes, offer_bytes, 100_000,
    performance_plan_id="plan", visit_id="visit", start_tick=0, duration_ticks=960,
)
```

Otros formatos de puntuación o versiones aumentan `SDK.UNSUPPORTED_FORMAT`. Un rango de visitas no resuelto o un ritmo de inicio ausente aumenta `SDK.UNRESOLVED_RESOURCE`. Un límite ausente o invalidado `SDK.INVALID_STRUCTURE`. Excedir el bajto o el límite de cuota de intervalos aumenta `SDK.RESOURCE_LIMIT`, y superando el límite aritmético exacto `SDK.NUMBER_RANGE`. Utilice los tokens numéricos originales para preservar sus significados decimais.

`inspectGenerationDiagnostic` / `inspect_generation_diagnostic` Lea un aviso de diagnóstico de cambio de generación. `inspectGenerationClientJob` / `inspect_generation_client_job` devolve la historia reconciliada y los avisos de diagnóstico suministrados mientras conserva los bajos originales. Un aviso sin un ID de empleo permanece descuidado para cualquier trabajo, y los avances estatales requieren snapshots suministrados.

La correlación de ofertas incluye los hallazgos de JSON Pointer para los tipos de condicionamiento incorrectos, los tipos de salida, la granularidad, los formatos de audio exactos, los métodos de edición y las versiones de características, y los tipos de restricciones. Los resultados necesarios son `incompatible`Las preferencias permanecen visibles independientemente. Esto verifica las características declaradas, no el cumplimiento por un motor.

Ofrece la correlacin de retorno `resourceIds` (`resource_ids` en Python) para la configuración de motores publicitados y los recursos ambientales vinculados en el suministro congelado. Descubrimiento rechaza los descriptores que faltan. La correlación compara tipo, tipo de medios, digestión y longitud de byte, permitiendo diferentes locadores para la misma identidad.

Los hallazgos de oferta distinguen incompatibles de declaraciones no confirmadas. El lenguaje utiliza una combinación de etiquetas explicita-insensible. La comparación de duración soporta un proyecto entero existente, un único ticket de fuente, Visit finito y un conjunto integrado de cuadros WAV de PCM con suficiente evidencia de tiempo. El soporte de restricción personalizado por tipo deja una función denominada sin confirmar.

`GenerationSubmissionLedger` registros host-approved Submit bendiciones para una solicitud autenticada. Devolve las decisiones de aceptación, reproducción o conflicto locales utilizando la solicitud original y solicita identidades de archivo. Su estado en memoria no debe ser utilizado para representar un espacio de nombre duradero después de la pérdida del estado.

La presentación de la exposición `checkpoint`, `restore`, `expire` y `markStateLost` • Python `mark_state_lost`) Los bytes del punto de verificación contienen el espacio de nombre, las huellas digitales, las alias, los marcadores de expiración y la bandera de la pérdida estatal. El anfitrión proporciona almacenamiento y recuperación duraderos; este punto de verificación solo no incluye snapshots de trabajo o bajetas de candidato.

`saveGenerationProviderCheckpoint` / `save_generation_provider_checkpoint` verifica y publica un único registro revisado que contiene el listado y todos los datos de trabajo activos. `restoreGenerationProviderCheckpoint` / `restore_generation_provider_checkpoint` Recoge mensajes de fuente exactos y ZIPs y rechaza publicaciones listadas que faltan. La reemplazo también verifica la historia monotónica, las identidades conservadas, las publicaciones inmutables y la expiración contra la exacta revisión duradera esperada.

`commitGenerationProviderSubmit` / `commit_generation_provider_submit` registrar una presentación aprobada contra una revisión de almacenamiento esperada y devolver un envase de aceptación o reproducción sólo después de una escritura confirmada. Las rechazas llevan una respuesta de cable sin un nuevo trabajo. Los conflictos y los resultados desconocidos no traen respuesta. Una revisión ausente es para un nombre de almacenamiento explícitamente nuevo.

`commitGenerationProviderCandidate` / `commit_generation_provider_candidate` comete un candidato y el siguiente estado de trabajo en una revisión esperada. Se puede reproducir un candidato inmutable anteriormente publicado. Una publicación reciente devolve bajetas de cable sólo después de que la escritura sea confirmada.

`respondGenerationProviderJob` / `respond_generation_provider_job` Gestionar la solicitud de estado y cancelar la solicitud autenticada por el anfitrión. Se sirve de estado conservado, diagnostica ante los cursores, y cumple la primera solicitud de cancelación permitida antes de reconocerla. Una solicitud repetida mantiene su secuencia.

`commitGenerationProviderJobState` / `commit_generation_provider_job_state` Valida y comete el siguiente snapshot completo de un trabajador confiado. Conserva la cancelación existente y la adhesión del candidato, rechaza los incrementos no-op y las revistas terminales, y exponga el estado de trabajo original sólo para escritos confirmados o reproducción equivalente.

Respuesta de la Inspección Exposición `replyBinding` (`reply_binding` en Python). Un identificador de respuesta que se ajusta a la entrega `message-id`· una respuesta omitida ID se da `job-and-cursor` Después del trabajo, la demanda digest y los controles de cursor. Se rechaza una identificación incorrecta proporcionada.

`inspectOstfpMigrationSource` / `inspect_ostfp_migration_source` Conserva el ZIP exacto y su identidad, los caminos físicos de miembro, las declaraciones de perfil y activos, y los bloqueadores de migración. Las etiquetas apoyaron el Manifiesto 1.4.0 / Score 5.4.0 evidencia vinculante de los miembros separadamente de los inventarios declarados. Esta API no produce ningún artefacto de formato objetivo.

`planNativeOstfpMigration` / `plan_native_ostfp_migration` acepta que el informe de inspección y devolve el proyecto 1 elegibilidad, el archivo original, su identidad de historia, tanto las versiones de destino propuestas como cualquier bloqueador. Por ejemplo, el ejemplo de base 10 produce `draft-companion-unsupported` para cada documento adicional. La elegibilidad sólo se aplica al planador de proyecto y no produce bajos convertidos.

`matchesMigrationHistoryMember` / `matches_migration_history_member` Comparar un límite `ByteSequence` con una identidad esperada utilizando SHA-256 y longitud de byte. El Tito devolverá una promesa. La estructura manifestada, las colisiones de caminos y las referencias históricas requieren validación separada.

`validateNativeOstfpHistory` / `validate_native_ostfp_history` toma un proyecto parsed-1 Manifiesto, un mapa limitado de los nombres de miembros de ZIP a bajetas, y los caminos de miembros activos previamente resueltos. Devolve las entradas de historia validadas y el ID de fuente opcional. Verifica los nombres reservados, las claves de colisión de Unicode, las identidades exactas de los miembros y la referencia de fuente a un `project` Entrada de entrada. El llamador proporciona la validación ZIP y Manifest activa. La API no abre proyectos incorporados.

`inspectNativeOstfpDraft` / `inspect_native_ostfp_draft` Combina estos controles con inspección ZIP vinculada, inspección de metadatos de base de proyecto y inspección de activos locales heredados y controles vinculantes. Se acepta la producción apoyada `0.8.0-draft.1`, Expresión y DSP portátil `1.1.0-draft.1` compañeros . Migración actualiza el pin Score, cualquier pin Production, y el Descriptor Manifest para cada uno. La inspección mantiene los bajos exatos, el resultado y la historia y expone el informe de la historia.

`migrateOstfpToNativeDraft` / `migrate_ostfp_to_native_draft` acepta los bajos de paquete originales 5.4 y los límites de OSTFP. Verifica la elegibilidad y las referencias de la canción de puntuación, conserva los bytes de activos locales, salva el ZIP original en la historia y reabre la salida de ZIP32 almacenada. Devuelve el plan, los bajos de producción exactos y la identidad, y un proyecto de inspección. Utilice el planificador para obtener bloqueadores individuales y sus ubicaciones antes de solicitar la migración.

Exemplos DSP de base 04 y 05 ejercen esta API con un documento de ejemplo autorizado opcional llevado byte-for-byte. El ejemplo 05 también conserva la asociación de audio retenido seleccionada y resuelve los mismos bytes de audio después de la migración.

Expresión de base ejemplo 03 conserva la propuesta autorizada y los informes de conflicto. La migración verifica las referencias de Interpretación, Mapping y Lane mientras deja intactos los valores musicales y el contenido de los informes del Score.

`inspectDraftHistoryProject` / `inspect_draft_history_project` toma un paquete de proyecto inspectado, un ID de historia y límites ZIP independientes. Para un proyecto histórico OSTFP 1.4.0, devuelve la entrada de historia, el inventario de fuentes de migración de base y las declaraciones de perfil de la Música Generativa o Reproducibilidad. Bytes de documento de acceso y vinculaciones de activos a través de la inspección histórica devuelta cuando esté disponible. Esta operación no reproduzca solicitudes, adopta candidatos o reitera evidencia.

`authorDraftEvidence` / `author_draft_evidence` toma un proyecto de bajos OSTFP, límites ZIP, un nuevo ID, un tipo y opcional un ID de historia del proyecto. Devuelve un vínculo externo JSON compatible que contiene el paquete actual y las identidades de puntuación, y la identidad histórica separada cuando se solicite. A `reproducibility-claim` Comienza con `assertion: "unknown"`.

`attachDraftPackageEvidence` / `attach_draft_package_evidence` añade un contexto de generación o una afirmación desconocida de reproductividad como miembro de la OSTFP y reabre el resultado. El sujeto incorporado se verifica contra el actual Manifiesto después de eliminar los dos descriptores de la evidencia. Configure otros documentos activos, activos y vinculaciones antes de agregar pruebas incorporadas.

`replaceDraftPackageTitleAndReissueEvidence` / `replace_draft_package_title_and_reissue_evidence` solo cambia el título del Manifiesto y las evidencias incorporadas que afecta. Ofrece un nuevo ID de documento único por función de prueba existente. El resultado incluye el ZIP original, el ZIP de salida reabierto, los antiguos bytes de evidencia y cada identidad de sustitución.

`replaceDraftScoreTitleAndReissueEvidence` / `replace_draft_score_title_and_reissue_evidence` En lugar de editar `song.title`Las actualizaciones apoyadas por los pinos de compañero y las pruebas afectadas. Se informó de los caminos de rebound. Ofrece un mapa de ID vacío cuando el paquete no tiene evidencia incorporada. Una sesión activa o un compañero de evidencia que requiere una revisión separada bloquea la operación.

`setDraftScoreSubtitleAndReissueEvidence` / `set_draft_score_subtitle_and_reissue_evidence` acepta los mismos argumentos que el editor de título, con una rama de subtitulos o null / None. Una línea añade o reemplaza el subtitulo y null / None lo remove. Los titulares de puntuación y las ediciones de subtitulos conservan un modelo de audio sin renders almacenados. Para los paquetes con renders almacenados, el editor de título del Manifest mantiene los bytes de puntuación y producción y hace que las pruebas sean intactas. También acepta un mapa de ID vacío cuando no hay evidencias incorporadas.

Para el título de puntuación o las ediciones de subtitulos con renders almacenados elegibles, pasa explícitamente `{ reissueAudioRenders: true }` en el tipo de texto o `reissue_audio_renders=True` En Python. El resultado es `renderHistoryId` Identifica el proyecto exacto pre-editado de OSTFP. Nuevos registros de rendimiento enlazan a esa historia y conservan los bajos de salida. Uso `inspectDraftHistorySnapshot(view, historyId, limits)` / `inspect_draft_history_snapshot(view, history_id, limits)` Para abrirlos con límites ZIP separados.

`verifyDraftAudioRenderScoreEdit(view, renderId, historyLimits)` / `verify_draft_audio_render_score_edit(view, render_id, history_limits)` verifica una reentrada de metadatos seleccionados de los resultados contra su snapshot pre-edit. Devuelve las identidades de rendimiento y las identidades históricas y de salida. `validateDraftAudioRenderScoreEdits(source, limits, historyLimits)` / `validate_draft_audio_render_score_edits(source, limits, history_limits)` auditoría de los registros declarados con un único historial limitado de lectura y informes de los caminos miembros y JSON Pointers. Estos APIs auditan un paso de edición.

`inspectDraftAudioRenderProvenance(view, renderId, limits)` / `inspect_draft_audio_render_provenance(view, render_id, limits)` Se sigue el rendimiento seleccionado a través de editaciones consecutivas de puntuación y migración. Suministrar límites per-history ZIP más límites agregados, archivo-byte y ampliado-byte. Los resultados informan de los hops verificados, el uso del byte histórico y un estado de `baseline`, `unlinked` o `incomplete`. Un resultado incompleto incluye el índice de hop fallido, la identificación de render y la ubicación diagnóstica. Las bajas de archivo cumulativas cuentan las historias admitidas ZIPs, y las bajas ampliadas cumulativas cuentan las historias abiertas de los bajas de miembro. El paquete ya abierto está fuera de estos presupuestos históricos.

`verifyDraftEvidence` / `verify_draft_evidence` toma el proyecto de paquete de bytes, límites ZIP, recibiendo UTF-8 pruebas y un límite independiente de pruebas bytes. Devuelve el documento exacto recibido y la vinculación regenerada del paquete. Un paquete, puntuación, identidad de la historia o afirmación no se verifica.

`authorDraftGenerationRequest` / `author_draft_generation_request` acepta los bajos de paquete de diseño, el contexto de generación JSON exacto, los límites de documento, un nuevo ID de solicitud, una instrucción y una pista de núcleo con un intervalo de puntaje medio abierto. `verifyDraftGenerationRequest` / `verify_draft_generation_request` devolver los bajos de solicitud recibidos y la vinculación verificada. Cambiar los bajos de contexto o el reloj provoca que la verificación fallece.

`authorDraftGenerationOutcome` / `author_draft_generation_outcome` vincula una solicitud verificada a un paquete de producción y contexto distinto. `verifyDraftGenerationOutcome` / `verify_draft_generation_outcome` devuelve los bajos de resultado recibidos y la vinculación recomputada. Los APIs requieren tanto los pares de paquetes/contexto como los bajos de solicitud exactos. Su ámbito de verificación es la identidad de artefacto. La verificación y la adopción de Edit-scope requieren operaciones separadas.

`verifyDraftGenerationNoteScope` / `verify_draft_generation_note_scope` Verifica el resultado limitado y luego verifica las diferencias de puntuación. Se informa añadiendo, removiendo y actualizando Notas sencillas dentro del intervalo de seguimiento y Tick solicitado. Una nota de espantamiento `[320,560)` Se rechaza con una `[0,480)` La solicitud. El resultado no valida diferencias en otros miembros del paquete o adopta al candidato.

`verifyDraftGenerationPackageScope` / `verify_draft_generation_package_scope` También verifica el conjunto de miembro del paquete, los valores Manifest, la conexión digestiva exacta del compañero y las identidades de miembro inalteradas. Devuelve los cambios de nota, los caminos de rebound, los bajos de resultado y la base exacta y las identidades del candidato para una operación de adopción condicional posterior.

`initializeDraftAdoption` / `initialize_draft_adoption` insertar el proyecto actual inspectado sólo en un espacio de nombre de punto de control no utilizado. `readDraftAdoption` / `read_draft_adoption` devolver el ZIP y los recibos de adopción actuales. `adoptDraftGenerationCandidate` / `adopt_draft_generation_candidate` toma un ID de adopción estable, las mismas entradas que el verificador del alcance del paquete y una tienda de puntos de control limitada. Publica atómicamente el ZIP y recibe, repite una recepción previa idéntica, o informes `conflict` o `unknown`. Los adaptadores de puntos de verificación SQLite existentes pueden proporcionar la tienda.

El [Proyecto de adopción](../examples/sdk/draft-adoption.md) Crea un punto de verificación con TypeScript y repite la misma adopción de Python utilizando los bytes ZIP y JSON emitidos.

`authorDraftSessionSnapshot` / `author_draft_session_snapshot` autoriza una revisión preparada-zero snapshot de un proyecto de OSTFP, un ID de participante de la autoridad, un plan de rendimiento finito y una visita seleccionada. `verifyDraftSessionSnapshot` / `verify_draft_session_snapshot` Valida los vínculos de puntuación y visita y mantiene los bajos de snapshot recibidos. El resultado de la verificación incluye VisitSegments (Python: visit_segments), ordenado por Visit ordinal. Cada línea lista el ID Visit y todos los tics de inicio de fuente y rendimiento y las duraderas de segmento, en orden autorizado de fuente. Los campos de Snapshot y el cable de eventos están inalterados. Las APIs no empiezan a reproducir o autentificar a los participantes.

Leer `anchor` para la posición de inicio de la visita seleccionada. Uso `visitSegments` o `visit_segments` para mapear un Tick en el reloj de rendimiento de vuelta a la puntuación, incluso después de un salto entre Secciones. Un segmento cubre el intervalo medio abierto de `performanceStartTick` A través `performanceStartTick + durationTicks` y exclusivamente). Para un Tick dentro del segmento, añade su descuento de `performanceStartTick` para `sourceStartTick`.

Para los bajos de puntuación standalone, utilizar `inspectScorePerformancePlanRoute(source, maxBytes, planId)` o `inspect_score_performance_plan_route(source, max_bytes, plan_id)`. El resultado incluye el ID del plan, la realización por defecto, los comienzos de Visit, todos los segmentos proyectados y `visitParts`. Ambos puntos de entrada apoyan el Core 5.4.0 y el candidato Core 6.0.0. Cada lista de partes sigue la orden autorizada dentro de su Visita. Un rol sobrerido sólo puede reemplazar el tiempo `playingRole` Direcciones en la misma pista que intersectan un segmento de fuentes Visit. La consulta conserva listas de reemplazo omitidas y explícitamente vacías.

En una inspección verificada 5.4 o candidato OSTFP, llame `inspectPerformancePlanRoute(planId)` o `inspect_performance_plan_route(plan_id)` para el mismo informe sobre el miembro de la puntuación verificada. El paquete que contiene permanece inalterado. El llamador no necesita suministrar Producción o una sesión preparada.

```ts
const verified = await verifyDraftSessionSnapshot(packageBytes, zipLimits, snapshotBytes, 4096);
const visit = verified.visitSegments.find(row => row.visitId === verified.anchor.visitId);
for (const segment of visit?.segments ?? []) {
  console.log(segment.sourceStartTick, segment.performanceStartTick, segment.durationTicks);
}
```

```python
verified = verify_draft_session_snapshot(package_bytes, zip_limits, snapshot_bytes, 4096)
visit = next(row for row in verified.visit_segments if row["visitId"] == verified.anchor["visitId"])
for segment in visit["segments"]:
    print(segment["sourceStartTick"], segment["performanceStartTick"], segment["durationTicks"])
```

`attachDraftSessionSnapshot` / `attach_draft_session_snapshot` Apende un descriptor de snapshot preparado y el miembro de snapshot exacto a un proyecto de OSTFP. Proporcionar un nuevo ID de documento y una ruta ZIP no utilizada como: `session/prepared.json`. La función devuelve el ZIP revisado después de reabrirlo y revalidar la imagen de inicio incorporada.

El lector del paquete de diseño nativo verifica los conjuntos de campos heredados de la producción, la expresión y la raíz DSP y el punteo de punteo. También requiere una serie de canales de producción no vacío y IDs de documento para Expresión y DSP.

El diseño nativo de la lectura básica verifica el conjunto de campos de Timeline, los límites de la sección Tick, el rango de ritmo, los valores de medición y las sumas adicionales de grupo beat. El lector del paquete también verifica el canal de producción y envía campos y resolve los enlaces Core Track para los canales de pista. Estos cheques se aplican a los resultados de diseño individuales y envasados a través del lector de núcleo compartido.

El lector de diseño de la base también verifica los campos básicos Track, Clip y Note, la selección exclusiva de la pista/Sound Slot, las referencias de la pista de sonido y las ramas MIDI de la nota. Los inicios negativos de los eventos Clip-local y MIDI se mantienen cuando sus inicios absolutos de los resultados son no negativos. El lector verifica los buses MIDI lógicos, la propiedad lírica y vocal, los objetivos fonémicos y curvos, y las declaraciones líricas, vocales y coros. La validación completa de mensajes MIDI y la evaluación de la curva vocal permanecen separados.

Los lectores del proyecto también revisan la propiedad de Notation y las referencias cruzadas seleccionadas, así como el gráfico de fuente Interchange y los digestos de recursos. Las fuentes almacenadas y los fragmentos opacos requieren un enlace de fuente básico exacto. La lectura no captura URIs referenciados o evalúa los locadores de fuentes.

Los objetivos de intercambio y los objetivos de layout de notas, mapados o estimados, se resuelven por dominio, tipo, ID y propietario aplicable. La inspección permanente entrega las entidades de producción al lector envasado. Los ancores de eventos de notación y la medida racional exacta se verifican sin reproducir o editar notas de puntuación.

El lector del proyecto también verifica el alcance de los eventos de Notation y los ciclos de gracia-anchor, y resuelve los puntos finales propuestos o confirmados de la relación Musical Model. Se verifican la propiedad del reloj, el PPQ, la tasa de muestra, los acontecimientos del plan finito y los ancores racionales reducidos en el mapa del tiempo estrictamente aumentados. Las relaciones rechazadas, estaladas y conflictas conservan sus bajos originales. La Inspección no evalúa ni extrapolará los mapas de tiempo.

Para OSTFP 5.4 use validateOstfpAudioModel(source, limites) o validate_ostfp_audio_model(source, limites). El alcance del resultado es el modelo de audio ostfp-5.4. Los pinos de fuente Render adicionales válidos pueden acompañar el cierre de la dependencia requerido. Pin digest es un error que utiliza SDK.STALE_ARTIFACT. Algunos límites de inspección de prototipos, incluidos los layouts del delta fuera de la pareja apoyada, utilizan SDK.UNSUPPORTED_FORMAT. Una lista vacía significa que los controles implementados no produjeron resultados. Ver el [El modelo de audio OSTFP](../examples/sdk/ostfp-audio-model.md).

El lector del paquete de proyecto verifica la fuente del modelo de audio, objeto, forma de onda, curva, máscara STFT y subset de representación opaca. Compara la fuente SHA-256 con los activos de producción vinculados y verifica las ramas y canales. El activo de audio exacto subyacente permanece disponible a través de `resolveResource`. Utilice validateDraftAudioModel(fonte, límites) o validate_draft_audio_model(fonte, límites) para reportar los hallazgos del modelo de audio con los caminos de miembro de la producción y los Pointers JSON. Para el Cuerpo 6.0.0 en el candidato OSTFP 2.0.0, usar `validateCandidateAudioModel(source, limits)` o `validate_candidate_audio_model(source, limits)`. Los resultados de la carga de pago de STFT apuntan a la representación `assetId` para una máscara o `stft/windowAssetId` por una ventana. El validador recoge proxy independiente, descomposición y editar fallos de operación. Una operación de fuente, análisis, objeto, representación o edición defrauda verifica los rendidores dependientes. El validador sigue verificando los rendidores independientes. Cada entrada en deferredRenders (deferred_renders en Python) identifica el render deferred y lleva el primer diagnóstico de bloqueo en blockedBy (blocked_by). Los fallos de rendimiento directo aparecen en los diagnósticos. Otros errores de inspección de paquetes aumentan errores SDK. Se inspeccionan las ramas de análisis, las opciones de hipótesis, los enlaces de objetos estimados, las entidades relacionadas tipadas y la linealidad de objetos. Las operaciones de audio se resolven dentro de su llamado plan de edición. Los predecesores de objetos ciclicos o desaparecidos, análisis o planes de edición defienden los rendidores dependientes. Los enlaces de supersesión conservan identidades históricas y dejan expresamente las declaraciones de entrada del plan activo. Los planes preparados soportan la validación de ganancias, cambio de piezas, cambio de formante, reverso, tiempo-warp, reemplazo, curva de piezas, curva de ganancias, máscara de espectro y declaraciones de operación del motor. El lector conserva las declaraciones del procesador y los requisitos específicos de acción y verifica los parámetros y pines de configuración del motor conservados. Un requisito de lectura no respaldado sólo se acepta bajo la política conservada. Verifica la fuente de curva y las unidades, las dimensiones del tensor STFT, los bajos de carga, los límites de coeficiente y los correspondientes pines de datos de rendimiento. El lector valida las hipótesis de destino, los ancoros de varpa, las tasas de muestras de sustitución y las dependencias de la fuente conservadas. Los planes no resueltos conservan expresamente listados los ID de objetos desaparecidos. Los rendidores de planes no resueltos requieren regiones de producción ordinarias mutadas sin automatización regional mutada. Las fuentes de reemplazo activas que se ahorran requieren regiones cubiertas silenciosas y selecciones completas y vinculadas de salida. Las salida del Delta requieren un original nativo que se ajusta a la red de muestras declarada, ganancias de salida de unidad y no hay pérdidas de salida. Playback y Performance Visit inspección recheck rendir selección en el Tick solicitado. La suma de los señales y la verificación de Visit completo permanecen pendentes. Se verifica un registro de rendimiento contra el actual puntuación, las dependencias de entrada de audio del plan y las regiones de producción. El lector verifica los vínculos y hashes declarados de las configuraciones de motores referenciadas localmente. Render dataInputs debe pinar las configuraciones utilizadas por el motor de rendimiento y por los análisis referidos por su plan. Los lectores comprobaron las coordenadas de proxy afines, la linealidad materna directa y las dimensiones de la matrícula del canal. Un rendimiento que consume el análisis debe pinar ambas fuentes. La inspección de descomposición cubre las referencias de interpretación y forma de onda, las tasas de muestra, las matrices seleccionadas-canales, la unicidad residual, la evidencia de reconstrucción del productor y los activos de proceso no lineal vinculados. La migración de diseño soporta documentos de modelo de audio de base con ningún retransmitter almacenado cuando el prototipo verifica el paso. Conserva los tokens de Audio Model, los activos vinculados y la fuente exacta de ZIP. Los renders almacenados requieren revisión por defecto. Pasar { reissueAudioRenders: true } en TypeScript o reissue_audio_renders=True en Python para solicitar la revisión de registros compatibles. Nuevos registros de rendimiento vinculan el proyecto de puntuación, declaran almacenado-output-sólo y se refiere al registro original en el ZIP histórico exacto. Utilice verifyDraftAudioRenderMigration(ver, renderId, historyLimits) o verify_draft_audio_render_migration(ver, render_id, history_limits) para comprobar una salida seleccionada contra la fuente de migración exacta. El verificador compara las identidades de rendimiento de migración y de producción y los vínculos de producción verificados. Devolve los antiguos y nuevos IDs de rendimiento, así como la historia y las identidades de byte de salida. Utilice validateDraftAudioRenderMigrations(fonte, límites, historiasLimites) o validate_draft_audio_render_migrations(fonte, límites, historias_limites) para revisar todos los viajes declarados en una llamada. El resultado lista registros verificados y diagnósticos con los caminos de miembro y JSON Pointers. Los errores estructurales que abren el OSTFP activo aumentan un error SDK. La medición de la reconstrucción contra el PCM descifrado, el procesamiento de proxy, la ejecución de operaciones y la reproducción permanecen pendentes.

`evaluateDraftCoreTimeMap` / `evaluate_draft_core_time_map` y `evaluateDraftOstfpTimeMap` / `evaluate_draft_ostfp_time_map` evaluar un mapa válido explicitamente seleccionado utilizando una entrada racional reducida. Devuelven la fuente y los IDs de reloj y un coordinado exacto como un TypeScript `bigint` Pioneer o Python `Fraction`. Ambos puntos finales son incluidos. Se rechazan los mapas estales y las coordenadas fuera de la rango. Evaluar mapas que involucran relojes de audio con la API del paquete.

`verifyDraftSessionLifecycle` / `verify_draft_session_lifecycle` verifica un snapshot preparado seguido por el comienzo limitado, el cambio de visita ordenado y los eventos de parada. Requiere el ID de autoridad autenticado por el llamador, verifica los bytes precarios del predecesor y utiliza el plan finito para cada posición. Un cambio de Visit puede dirigir a cualquier Visit posterior del plan pinado y utiliza su anchor de inicio exacto, ID de un reloj y aumentando los anchores UTC. Las retrasas exactas de los bajos de eventos aceptados son idempotentes, incluso después de la parada. Reutilizar un ID aceptado con diferentes bajetas devoluciones `SDK.IDEMPOTENCY_CONFLICT`. El resultado contiene el estado derivado y cada evento original aceptado una vez, en orden de aceptación. Los límites de cuota y byte se aplican a todos los eventos suministrados, incluidas las retrasas.

El autor de Snapshot acepta una opción `participants` El Rosario. con un rosario de la tierra, `assignmentChanged` reemplaza a uno de los participantes declarados `assignedTrackIds` en estado preparado o jugado. No lleva ninguna posición ni campo de visita. El resultado del ciclo de vida incluye el roster actualizado. La proyección de base preparada requiere el mismo roster inicial cuando el proyecto de snapshot declaró uno.

`inspectNativeCoreDraft` / `inspect_native_core_draft` verifica los metadatos de diseño-1 y las referencias de la canción y mantiene los bajos de entrada exactos. `migrateCoreToNativeDraft` / `migrate_core_to_native_draft` Accepta un standalone 5.4.0 Core vinculado con referencias de canción verificadas y una lista de recursos vacíos. El resultado contiene tanto secuencias de byte exactas, sus SHA-256 y longitudes de byte, y la revisión del proyecto abierto. Por ejemplo, convertir un puntuación standalone con un opaco `extensions` El valor conserva ese valor y su codificación original.

`inspectCoreMigrationSource` / `inspect_core_migration_source` Conserva los bajos de núcleo independientes, identifica la versión declarada y informa las declaraciones de fuente y los bloqueadores. Las entradas de 5.4.0 que se apoyan reciben inspección de metadatos y validación de referencia de la canción. Los locadores de recursos se mantienen sin resolverlos o capturarlos.

<a id="saved-audio-model-selection-across-a-finite-visit"></a>
### Selección de modelos de audio salvados a través de una visita finita

En un proyecto de vista OSTFP, llame validateVisitAudioModel(planId, visitId, maxChecks, maxIntervals) o validate_visit_audio_model(plan_id, visit_id, max_checks, max_intervals). El resultado da el número de intervalos verificados y el exclusivo Visit end Tick como los campos nombrados en TypeScript y un duplo en Python. El control utiliza los límites del segmento Visit y el comienzo y fin de las regiones participantes. maxChecks se aplica a las comparaciones fronterizas y cada inspección subyacente Visit. El intervalo limite las evaluaciones de puntos. Los puntos mute de paso participantes contribuyen a los límites de intervalo. Un Render activo con una línea muta participante fracasará el control de selección. Un conflicto de selección provoca AudioModelPlaybackError, un error SDK.INVALID_STRUCTURE con razón de selección-conflicto, plan no resuelto o automatización participante-mute. Incluye renderId, editPlanId, sourceTick y intervalos en TypeScript y los correspondientes campos snake_case en Python. En Python el intervalo es (plan_id, visit_id, start_tick, end_tick). La inspección del punto directo informa el mismo hallazgo sin un intervalo. El cheque cubre la selección y disponibilidad de recursos salvados. Ver el [Visita ejemplo](../examples/sdk/ostfp-audio-model.md).

<a id="standalone-draft-core-to-54"></a>
### Proyecto Standalone Core a 5.4

Conoce el proyectoDraftCoreToBaseline (fonte, maxByteLength) o project_draft_core_to_baseline (fonte, max_byte_length). La salida es un candidato de núcleo 5.4 vinculado aceptado por los cheques de migración avanzada existentes y capaz de reproducir el proyecto de entrada byte por byte. El resultado incluye tanto las identidades de artefactos y una inspección de la salida 5.4. Un proyecto no reproducible se alza SDK.UNSUPPORTED_FORMAT.

<a id="draft-ostfp-to-54"></a>
### Proyecto OSTFP a 5.4

Use projectDraftOstfpToBaseline(fonte, límites) o project_draft_ostfp_to_baseline(fonte, límites). Los compañeros apoyados son Producción, Expresión, DSP Portable y el suplemento DSP autorizado. Los activos conservan bajos exactos. El resultado incluye identidades de artefact original y de salida, inspección de base y omittedHistoryIds (omitted_history_ids). Los Renders de Modelo de Audio salvados elegibles se reeditan con un nuevo ID, pin de puntuación de base y solo la salida almacenada. La extensión org.ostf.render-baseline-projeción identifica el diseño de fuente exacto, miembro de producción, anterior Render y anterior digestión de puntuación. Proyecto de evidencia y Renders con extensiones desconocidas o planes no listos alza SDK.UNSUPPORTED_FORMAT. Ver el [Exemplos de proyección](../examples/sdk/draft-core-baseline-projection.md).

Utilice verifyBaselineAudioRenderProjection(baselineBytes, baselineLimits, renderId, draftBytes, draftLimits) o verify_baseline_audio_render_projection(baseline_bytes, baseline_limits, render_id, draft_bytes, draft_limits) para reproducir una proyección Render seleccionada. La reproducción compara todas las identidades de los miembros de la base y el Manifiesto, independientemente del orden de los miembros de ZIP. El resultado incluye tanto las identidades ZIP y las identidades Render. Las diferencias de miembro aumentan SDK.STALE_ARTIFACT con el camino de miembro afectado. Para una fuente de OSTFP, pasa el candidatoFonte: verdadero (TypeScript) o candidate_source=True (Python) al verificador de un Render o al validador de batch. Para las pruebas incorporadas, también pasa el límite de byte de la prueba de proyección.

Utilice validateBaselineAudioRenderProjections(baselineBytes, baselineLimits, draftBytes, draftLimits) o validate_baseline_audio_render_projections(baseline_bytes, baseline_limits, draft_bytes, draft_limits) para revisar todas las declaraciones de proyección contra un proyecto ZIP suministrado. Los resultados incluyen registros verificados y diagnósticos. Replay y comparación de miembros se comparan. Un mal acuerdo de paquete impide la verificación de sus registros de Render.

Utilice inspectDraftOstfpBaselineCompanions(fonte, límites) o inspect_draft_ostfp_baseline_companions(fonte, límites) antes de la proyección para listar roles de compañero activos no apoyados. Cada bloqueador incluye código, rol, versión, camino de miembro y indicador Manifest. Una lista vacía indica que los roles de compañero pasaron este cheque. El autor sigue comprobando el resto de la proyección.

Utilice extractDraftOstfpBaselineBlockedCompanions(fonte, límites, maxExtractedBytes) o extract_draft_ostfp_baseline_blocked_companions(fonte, límites, max_extracted_bytes) para mantener los bytes de miembro bloqueados con la identidad ZIP de fuente y cada identidad de miembro. El límite de byte de miembro agregado extraído se separa de los límites ZIP. Un error de límite aumenta SDK.RESOURCE_LIMIT. El resultado representa la extracción de archivos.

Utilice el autorBaselinePreparedSession(fonte, límites, snapshot, baselineScore, participantes, maxDocumentBytes) o autor_baseline_prepared_session(fonte, límites, snapshot, baseline_score, participantes, max_document_bytes) para producir un standalone Distributed 0.7 preparado snapshot. Los registros de los participantes utilizan los participantesId, tipo y asignadosTrackIds. Incluye la autoridad del proyecto y utilice los ID de seguimiento desde el puntuación proyectada exacta. El resultado mantiene las identidades de entrada y el anchor de fuente Visit separadamente de la salida sin posición. Para envasar el resumen de la proyección de base, pasa { preparadoSesión: { participantes, maxDocumentBytes } } en TypeScript o preparado_sesión=BaselinePreparadoSesiónProjection(participantes, max_document_bytes) en Python. Esto requiere un proyecto adjunto de sesión preparada. El resultado de la proyección incluye la sesión reeditada y su anchor de fuente.

`projectDraftSessionLifecycleToBaseline` / `project_draft_session_lifecycle_to_baseline` acepta el paquete de proyecto, los límites, las fotos de espectadores, la secuencia de eventos, el puntuación proyectada exacta, el límite del documento, la autoridad autenticada, el nuevo ID de sesión y los registros de evidencia. suministro `{eventId, uncertaintyMs}` para iniciar y visitar los cambios, y `{eventId, effectivePerformanceTick}` para la asignación y el paro. Cada evento aceptado produce sus bajetas originales y un récord separado de 0.7. Las retrasas exactas producen un evento de salida. La falta de evidencia no se `SDK.UNRESOLVED_RESOURCE`La evidencia de los acontecimientos desconocidos es invalida.

`inspectBaselineSessionStateEvent` / `inspect_baseline_session_state_event` verifica el envase de evento de estado fijo 0.7 y la carga de pago contra el puntuación exacto, snapshot de autoridad confiada, ID de autoridad autenticada, y la revisión actual del anfitrión. La inspección de timestamp soporta los tiempos de calendario RFC 3339 con descuentos y segundos ordinarios. Para la reproducción, el anfitrión puede proporcionar los bajetas de evento originales que se vieron bajo la misma sesión y ID de evento en su log de evento aceptado. Después de la autenticación y las verificaciones de pin, los valores JSON iguales regresan `replayed: true`, la revisión actual inalterada y ambas secuencias de byte de eventos. Diferentes contenidos JSON bajo las devoluciones de ID aceptadas `SDK.IDEMPOTENCY_CONFLICT`. El llamador posee la solicitud estatal y el almacenamiento duradero.

`verifyBaselineSessionStateHistory` / `verify_baseline_session_state_history` toma los bajos de puntuación exactos, una snapshot preparada sin posición confiable, los eventos recibidos por orden, los límites, un capo de byte por documento y el ID de autoridad autenticado. Se deriva del estado de ciclo de vida, la revisión, la última posición conocida y las tareas de seguimiento. Devuelve la snapshot original, el puntuación y los primeros bajos aceptados de cada evento, en orden de aceptación. Una reproducción equivalente puede seguir la parada. Se rechazan nuevos eventos de estado después de la parada, los cambios de visita hacia atrás y los cambios de dominio del reloj. La función no se aplica a cambios en el estado o almacenamiento externo suministrado.

`initializeBaselineSessionHistory`, `readBaselineSessionHistory`y `commitBaselineSessionStateEvent` (Python snake_case) utiliza un `EfficientCheckpointStorage` El nombre y el límite del byte de almacenamiento. La iniciación capta el puntuación exacto y los bajos de snapshot preparados. Un comité verifica la historia conservada más el evento que llega, luego reemplaza el punto de control condicionalmente en su revisión del almacenamiento. Regresos JSON aceptados `replayed` Sin una escritura. Una comparación y cambio perdidos regresa `conflict`• Un resultado escrito ambigüo regresa `unknown` A menos que una lectura exacta demuestre el éxito. Los lectores revisan los registros conservados y exponen la revisión del estado musical separadamente de la revisión del almacenamiento.

Framework truncado, registros vacíos, versiones desconocidas de puntos de verificación y duplicados registros aceptados fallan con `SDK.INVALID_STRUCTURE`. Un punto de verificación cuyo escorregimiento almacenado no está de acuerdo con el pin snapshot fracasará con `SDK.STALE_ARTIFACT`. Tanto los lectores como los compromisos rechazan estos puntos de control antes de escribir.

Después `unknown`, reabrir el mismo espacio de nombre y inspeccionar la historia conservada antes de reportar un compromiso. Retire los bajetas de evento originales si es necesario. Retorno de retransmisión exacta aceptada `replayed` y deja intactos tanto los bytes del punto de verificación como la revisión del almacenamiento. Un retiro con un evento diferente o una carga de pago recientemente codificada es una entrada separada y debe pasar los controles de evento y revisión adecuados. El llamador proporciona el participante autenticado y la prueba del reloj. La autenticación específica del producto, la sincronización del reloj y las garantías de entrega requieren evidencias separadas. Ver [Conformidad de sesión distribuida](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#distributed-sessionのホスト境界と適合証拠).

Use verifyBaselinePreparedSessionProjection(baselineBytes, baselineLimits, draftBytes, draftLimits, preparadoSession) o verify_baseline_prepared_session_projection(baseline_bytes, baseline_limits, draft_bytes, draft_limits, preparado_session) para reproducir el paquete con un roster suministrado independientemente. El resultado da la identidad de la sesión de fuente y proyectada, tanto las identidades de ZIP, la identidad de la puntuación proyectada y el anchor de la sesión de fuente Visit. Las diferencias de miembros identifican el camino afectado.

Utilice el autorBaselineProjectionProvenance(baselineBytes, baselineLimits, draftBytes, draftLimits, input) o autor_baseline_projection_provenance con los mismos dos archivos y nombrado ID de informe, proyecto URI, base line URI, límite de byte y opciones de sesión preparadas opcionales. El informe externo contiene el proyectado pin de puntuación y los recursos ZIP exactos; las diferencias de reproducción aumentan SDK.STALE_ARTIFACT.

Utilice el autorBaselineGenerationContext(source, limites, input) o el autor_baseline_generation_context(source, limites, ...) para emitir un contexto independiente Generative Music 1.1. Especifique el ID de documento, el ID de contexto, la URI de snapshot y el límite de byte de salida. El subset de snapshot aceptado contiene solo los propietarios de música Score, Producción, Expresión y Portable DSP con recursos resueltos. El resultado mantiene el snapshot exacto y su identidad.

Utilice attachBaselineGenerationContext(parentBytes, parentLimits, snapshotBytes, snapshotLimits, entrada) o attach_baseline_generation_context con los mismos dos archivos y límites. Además de las entradas de autorización del contexto, proporciona un camino de miembro de documento, un camino de miembro de snapshot y un ID de activo Manifest. El SDK rechaza los compañeros existentes de la generación y verifica que el snapshot coincide con el estado musical parental tanto antes de escribir como después de reabrir.

Utilice validateBaselineActiveGenerationContext(fonte, límites, snapshotLimits) o validate_baseline_active_generation_context(fonte, límites, snapshot_limits) para inspeccionar un paquete existente de 5.4. Los resultados distinguen el partido, ausente y invalido. Los resultados invalidos incluyen un camino de documento y JSON Pointer. Archivo de los errores de apertura para el padre aumenta los errores SDK.

El estándar OSTFP Validator realiza el mismo control en `generation-context` Después de Interchange, los controles cuando el Manifiesto declara una generación compañera. Aplica los límites ZIP del llamador por separado a la snapshot nesto y devolve las conclusiones como `memberPath`, `pointer`y `keyword` (Código de diagnóstico SDK) Fijo 5.4.0 ejemplos 10 y 12 ejercicio en esta etapa. Los paquetes sin una generación de compañero terminan en `interchange` Cuando no hay una etapa anterior se informa de un hallazgo.

Un descritor no resuelto de los padres Manifiesto con `onMissing: "warn"` permanece visible en la inspección del paquete. La comparación utiliza las vinculaciones de los titulares de Score, Producción, Expresión y DSP para establecer dependencias musicales. Estos propietarios requieren bajos internos. El control de snapshot compartido con Generation Exchange requiere un ausente o vacío `externalAssets` array y enlaces internos para todos los recursos de snapshot declarados, incluidos los recursos sin uso de gráficos activos.

Para el proyecto de evidencia nativa, `verifyDraftEvidence` / `verify_draft_evidence` Verificar las identidades de artefactos. La autorización de la solicitud y el resultado y la verificación, además, requieren resolución de recursos internos en los paquetes de base y de salida, respectivamente. Un descriptor externo opcional no resuelto se permite en la prueba de identidad y se rechaza con `SDK.UNRESOLVED_RESOURCE` Cuando el mismo paquete se utiliza para una solicitud o resultado.

Para el archivo explícito durante la proyección reversa, suministra maxArchivedEvidenceBytes en TypeScript o max_archived_evidence_bytes en Python. La prueba de generación y reproductividad del proyecto se excluye de la 5.4 ZIP y se mantiene con sus bits originales y metadatos de bloqueo en archivadoEvidence o archivado_evidence. Pasar el mismo límite a la proyección de origen externo autorizando para reproducir esa transformación.

Los verificadores de proyección Render seleccionados y batch aceptan las mismas opciones de proyección que el autor. El verificador de proyección de sesión preparada también acepta el límite de byte de evidencia junto con su rótulo participante explícito. Verifique la proyección de base antes de agregar un contexto de nueva generación, porque el anexo cambia el conjunto de miembro madre.

Utilice autorDraftGenerationCandidate(base, límites, solicitud, proposedScore, entrada) o autor_draft_generation_candidate con los mismos elementos de base, solicitud y proposed Score. Ofrece nuevos contextos de salida y IDs de salida más un límite de byte de documento. El resultado incluye el ZIP del candidato, los bytes de contexto y de resultado y la verificación del conjunto de paquetes. El llamador proporciona la edición de puntuación y puede pasar los artefactos devueltos a la API de adopción separada.

Un cambio de puntuación con los Renders de Modelo de Audio almacenados o los informes retenidos requiere una reescisión separada. Para las actualizaciones de notas compatibles con evidencia de paquete incorporada, pasar evidenciaIds en TypeScript o evidencia_ids en Python, mapeando cada papel de evidencia existente a un nuevo ID de documento. El resultado mantiene los caminos de la prueba y vincula al nuevo sujeto. Para una actualización de notas apoyada, el autor reúne una sesión preparada a la nueva identidad de puntuación mientras conserva su autoridad, plan, Visit y IDs de documento/revisión. El verificador de alcance del paquete recrea el mismo snapshot. El candidato autoriza informando SDK.UNSUPPORTED_FORMAT con el camino de miembro afectado cuando la reescisión es necesaria y no está disponible. Para la adopción, pasa el candidato ZIP y contexto como artefactos de salida y el resultado devuelto a la API del punto de verificación existente.

Utilice inspectDraftCandidateRenderDependencies(fonte, límites, propuestoScore) o inspect_draft_candidate_render_dependencies antes de autorizar a un candidato Nota. Para un cambio de puntuación, las listas de resultados han salvado ID de Render, ubicaciones de pin, identidades de activos de salida previas y ambos identidades de puntuación. El archivo original permanece disponible en el resultado.

Utilice verifyDraftCandidateRenderReplacement(source, sourceLimites, candidato, candidatoLimites, propuestoScore, anteriorRenderId, reemplazoRenderId) o verify_draft_candidate_render_replacement para comprobar uno de los reemplazos Render suministrados independientemente. Ambos archivos deben abrirse, el candidato debe contener el puntuación exactamente cambiado, y la sustitución debe preservar el plan, los pinos de entrada y el alcance cubierto con un activo de salida y bytes distinto. El resultado registra las identidades de los artefactos comparados.

Utilice verifyDraftRenderReplacementPackageScope(base, salida, límites, solicitud, resultado, maxDocumentBytes, anteriorRenderId, reemplazoRenderId) o verify_draft_render_replacement_package_scope para verificar además el delta del paquete de nota y Render vinculado. Un resultado exitoso incluye la vinculación de sustitución, los cambios de nota y la identidad exacta del resultado. El verificador soporta las actualizaciones exactas de la puntuación Score y Production en Expresión y DSP Portable y devuelve sus caminos de miembro en rebound. La revisión y la adopción del informe de compañía están fuera de esta operación.

Utilice adoptDraftRenderReplacementCandidate o adopt_draft_render_replacement_candidate con los mismos argumentos de punto de verificación que la adopción ordinaria del candidato, además de los IDs de Render anteriores y de reemplazo. La recepción añade renderReplación y los IDs seleccionados. La publicación reutiliza las mismas reglas de checkpoint condicional para escribir y retirar.

<a id="保存済みチャンクの再検査"></a>
### Reexaminar el chancro conservado.

El restoreEfficientBlobChunk en TypeScript y el restore_efficient_blob_chunk en Python reciben los bajos de solicitud, los bajos de respuesta, los límites de mensajes y los límites de chancos almacenados y devuelven los chancos probados. Se aplican las mismas pruebas de diagnóstico y respuesta existentes. Si es necesario un blob completo, se recompila el rango restaurado y el rango de la nueva ropa y se transmite a la API.

<a id="core-54-資源行の構造診断"></a>
### 5.4 Diagnóstico estructural de la línea de recursos

ValidateCoreResourceStructure y validate_core_resource_structure reciben los límites de bits completos y de bits de Core. El resultado de core.original devuelve el nombre original y el JSON Pointer y el nombre de reglas estructurales de la sección correspondiente a Diagnostics. Si el número de diagnósticos es cero, indica que se ha pasado por la estructura de la línea de recursos core. La adquisición de un activo externo y la determinación de la conformidad de Core en su conjunto requieren una confirmación diferente.

<a id="ostfpのscore資源行の構造診断"></a>
### Diagnóstico estructural de la línea de recursos de puntuación de OSTFP

ValidateOstfpCoreResourceStructure y validate_ostfp_core_resource_structure reciben los bajos completos de OSTFP y los límites de prueba ZIP. Si se ha pasado el test de paquete, además de los resultados de los test, incluyendo el ZIP y el Score original, los pases de puntuación de Manifest, JSON Pointer, y el nombre de regla de cada diagnóstico. Por ejemplo, cuando escribe byteLength en la primera línea de recursos en music/main.ostf, /resources/0/byteLength incluye additionalProperties.

<a id="ostfpのcoreとportable-dsp資源行の構造診断"></a>
### Diagnóstico estructural de la línea de recursos DSP core y portátil de OSTFP

ValidateOstfpResourceStructure y validate_ostfp_resource_structure están sujetos a los puntuaciones de OSTFP fija 5.4.0, DSP 1.0.0 Portable, Expresión Musical 1.0.0, Reproducibility 1.0.0, Música Generativa 1.1.0 y Sesión de Producción 0.7.0, y devuelven los resultados de la prueba, incluidos los archivos anteriores y las reglas de estructura del pasaporte de miembro JSON Pointer que se ve. En el caso de derivados que añaden un nombre a la línea de recursos DSP en el ejemplo fijo 04, /resources/0/name en dsp.json incluye additionalProperties. Si el test de ZIP/Manifest/Binding no funciona, se devuelve el error.

En la etapa de recursos, el validador informa de uniqueItems en el array dependencies cuando hay ID de texto duplicados. Para cada elemento que no sea texto, informa de type en su posición.

Reproducibility decodedAudio verifica la información necesaria y el rango de números. Reproducibility y las extensiones de la música generativa examinan el espacio de nombre y los datos de versión de cada elemento. Los objetos de vendedor dentro de los datos se mantienen en el trabajo original.

En la línea Production asset se diagnostica /assets: Los elementos de muestreo necesarios para audioSource y los mismos que no son permitidos para otros fines se examinan de acuerdo con la definición de la versión fija.

<a id="ostfp-manifest-140-素材束縛の構造診断"></a>
### OSTFP Manifesto 1.4.0 Estructura de la Diagnóstico de los Ativos

validateOstfpManifestAssetStructure y validate_ostfp_manifest_asset_structure regresan la visión de la estructura de los activos, los vínculos y los externos. Los resultados incluyen el ZIP original y el bito completo y el punto de diagnóstico de manifest.json. Los límites de significado de los pases de Hash-Binding Solution se confirman en un examen de paquete habitual. No se puede acceder a URI externo.

<a id="ostfp-manifest-140の構造診断"></a>
### Diagnóstico estructural de OSTFP Manifest 1.4.0

ValidateOstfpManifestStructure y validate_ostfp_manifest_structure recopilan la estructura básica de la ruta, el descriptor de los documentos asociados y el conjunto de Production/Distributed que corresponde a la versión de los resultados, y el aspecto de los activos y la vinculación. Devolver el bit completo de los ZIP y Manifest.json. También se diagnostica el papel y la versión de los documentos asociados, las condiciones de uso de cada versión de puntuación, y las vinculaciones que requieren los documentos asociados del objeto. Para el encuentro con los miembros reales del paquete, se utilizan los exámenes OSTFP habituales.

<a id="ostfpの段階別validator"></a>
### Fase de Validator de OSTFP

ValidateOstfp y validate_ostfp se verifican por orden de Zip, Manifest, Members y Resources. La etapa muestra la fase final que se ha alcanzado, la diagnosticización de la estructura y el error SDK en el proceso de prueba. Los resultados obtenidos por ZIP, Manifest y paquetes pueden ser consultados en original, Manifest y Project. En caso de fracaso en la obtención de las entradas o si el argumento es incorrecto, se envía un error. Si el recurso llega y no se ve, indica que la verificación de la extensión que esta API trata está completa.

A continuación, se añaden los take-groups a Validator. El grupo core take llama a los exámenes existentes en un límite de 100.000, y devuelve los pasaportes de punta, los indicadores y los códigos de diagnóstico.

<a id="interchange元資料の参照"></a>
### Ver los documentos de intercambio.

ValidateCoreInterchange y validate_core_interchange revisan las referencias de declaración de Interchange 1.0.0 en FixedCore 5.4.0 y devolverán el antiguo Core y el ID de la fuente de retención. URI no se puede obtener. El STFP Validator verifica la vinculación de coreResource que se mantiene en la etapa de intercambio.

Si el interchange no está vinculado, el Validator de paso incluye el ID de la fuente y los pases de puntuación en el error. Incluso la declaración que no conserva el trabajo de los documentos originales requiere la vinculación de los recursos registrados como fragmentos.

Las conversiones mapped/estimated de Interchange se solucionan, incluido el tipo y el escopes de propiedad. DeferredTargets (Python es deferred_targets) en los resultados de un solo core lista los indicadores que requieren el contexto de producción. El CLI individual lo informa como requires-production-context. Los registros de Stale Unresolved se mantienen.

Interchange examina la estructura del roketar y las coordenadas numéricas. OSTFP combina el mayor de bytes de los documentos originales que se pueden obtener con el actual byteRange. No hay evaluaciones de los seleccionadores ni lectura de eventos MIDI.

Interchange verifica las características y la conformidad de los registros de pérdidas y respuestas declarados por semanticSubset, el ID original de los registros de pérdidas, el ID de los recursos de la salida de almacenamiento y la vinculación. La fuente de almacenamiento de byteIdentical debe estar de acuerdo con la fuente de almacenamiento original SHA-256 .

<a id="ostfp-interchange原本の抽出"></a>
### OSTFP Interchange de la versión original.

extractOstfpInterchangeOriginal y extract_ostfp_interchange_original reciben el bit completo de OSTFP, el límite ZIP, el ID de la fuente y confirman la declaración de mantenimiento y la vinculación. Los resultados incluyen el bit original, el ID de recursos, el tipo de medios, SHA-256 y la longitud. La salida es controlada por el llamador. Los registros de pérdidas mapped/approximated resuelven la actual variable de tipo.

ExtractOstfpMigrationEvidence y extract_ostfp_migration_evidence devolverán el paso, el antiguo empleo y el identificador del plan de transición de OSTFP 5.4.0 y el documento de reproducción de la generación que se necesita para ser reeditado. En resource se listan los URI, tipo, identificador y ID de dependencia de la declaración. Cada binding incluye un ID de activo confirmado, el paso y el bit completo, y si no está vinculado, será null. URI no se puede obtener.

PlanOstfpGenerationReissue y plan_ostfp_generation_reissue devolverán el identificador y el diagnóstico del ID de Contexto antes de la transición, las especificaciones activas pasadas y los snapshots vinculados. Indicar los límites de ZIP separados en la OSTFP externa y en los snapshots internos. Los datos de los pasados se vuelven como historias.

Reemitir solicitudes de preparación y candidatos se verá el Contexto de los criterios requeridos en el historial y el Contexto de los criterios de los candidatos y la salida. El diagnóstico de snapshot también se refleja en las demandas y candidatos relevantes. La respuesta a las demandas y contextos de los candidatos se trata como un registro de la historia.

autorMigratedGenerationContext y author_migrated_generation_context reciben el antiguo OSTFP, el historial seleccionado y el nuevo ID de Contexto, y trasladan las snapshots de música probadas a la versión de prueba para devolver el Contexto externo. El bit completo del ZIP de la historia se incluye en los resultados de la transición. El límite de trabajo de los documentos externos se especifica independientemente.

InspectMigratedGenerationLineage y inspect_migrated_generation_lineage reciben la distinción entre el OSTFP antiguo, el OSTFP experimental, el documento Contexto nuevo, el ID del candidato pasado y el estándar/a salida. Examinar todos los bajos del Contexto externo, ejecutar de nuevo la transición de prueba desde el anterior snapshot para conectar el identificador. El resultado es una historia que incluye los identificadores anteriores y nuevos, y es independiente de las operaciones de contratación de los candidatos.

autorMigratedGenerationRequest y author_migrated_generation_request, al mismo tiempo que el antiguo candidato y el nuevo Contexto de prueba, crean nuevas solicitudes en el rango y las instrucciones de seguimiento especificadas. No se puede reutilizar el ID de la solicitud anterior. El resultado incluye el trabajo completo y el identificador de la solicitud, y el historial externo.

DraftCandidateReportReissueError es un tipo de SDK.UNSUPPORTED_FORMAT en el momento de la creación de una candidatura, que devolve los pases de documentos y reportes o los campos correspondientes a renderAlternatives que necesitan ser reeditados. No se generan candidatos ni resultados de contratación.

Cuando se especifica un paso de documento en archiveExpressionReports (Python es archive_expression_reports), el documento de Expression puede eliminar los informes antiguos de la colección actual del candidato, con el mismo informe authored-fixture en el ZIP original de la transición de prueba. Para los resultados de la verificación se devolve el paso. Los ZIP antiguos se mantienen y no se generan nuevos informes.

authorMigratedReproducibilitySubject y author_migrated_reproducibility_subject logran el documento de Reproducibilidad antiguo seleccionado junto con el ZIP antiguo y crean pruebas externas de prueba de un nuevo ID. La nueva aserción es un desconocido. Las antiguas observaciones se mantienen en el ZIP original y los activos utilizados por otros documentos se mantienen en la colección actual.

restoreDraftMigrationSource y restore_draft_migration_source reexaminan el transitor OSTFP de 5.4.0 fijo, que se indica en el paquete de prueba, con un límite ZIP independiente para devolver los bites completos y los identificadores. A diferencia de la conversión inversa que refleja la edición en el paquete de prueba, restaurar ZIP en el momento en que se ha registrado en el historial.

RestoreDraftHistorySnapshot y restore_draft_history_snapshot especifican el ID de la historia de la OSTFP de prueba y devolven el ZIP y el identificador de la historia de la prueba probada. El lado de la llamada puede especificar los límites de ZIP externos y internos.

Por ejemplo,`restoreDraftHistorySnapshot(currentBytes, limits, historyId, historyLimits)` Se puede obtener un bit completo de OSTFP 2.0.0-draft.1 antes de la edición seleccionada. El historial de un solo core, el historial de la versión declarada 1.4.0, el historial de la versión de prueba y, en realidad, el historial que incluye la versión estándar ZIP. `SDK.UNSUPPORTED_FORMAT` Serán los.

El ZIP interno es la longitud del archivo, el número total de bajos después de la implantación de los miembros y el número de miembros cada uno. `historyLimits` y se unen. Si cada valor es igual a la máxima, se acepta, y si una de ellas supera `SDK.RESOURCE_LIMIT` devolverlo . Continúa con el ZIP. `limits` Aplicar la .
<a id="implementation-profile-10-declarations"></a>
### Implementación del perfil 1.0 declaraciones

`validateReproducibilityGraph(bytes, maxBytes)` / `validate_reproducibility_graph(bytes, max_bytes)` verifica las referencias locales y los gráficos de dependencia en un informe de reproductividad 1.0.0. Por ejemplo, el ejemplo fijo 09 se puede inspeccionar con esta API mientras se mantiene su fijación autorizada y los bytes originales exactos. El resultado incluye los cuentos de registro y las referencias procesales resueltas. El llamador puede comprobar separadamente los bytes completos de activos o recomputar una observación seleccionada.

`validateOstfp` / `validate_ostfp` También se aplica este control a los informes envasados después de la validación de la estructura de los recursos. Para una primera referencia no resuelta, el resultado identifica la `reproducibility-graph` la etapa, el camino de los miembros del informe y `/observations/0/claimId`. Los fallos gráficos pueden usar el indicador vacío para todo el miembro. El archivo original y el proyecto abierto permanecen disponibles.

Pasar un tercer argumento positivo al validador de gráficos independiente para recoger que muchos hallazgos. Se establece `truncated` Cuando se encuentra otro hallazgo más allá del límite. El defecto arroja el primer error. JSON invalido, versiones de perfiles no apoyadas y registros malformados todavía se lanzan. El validador envasado recoge hasta 32 hallazgos y añade un `SDK.RESOURCE_LIMIT` diagnóstico si se detecta más.

El Manifiesto 1.4 permite un informe de reproductividad activo. Los hallazgos del ciclo de recursos de ese informe utilizan el mismo presupuesto de paquete que otros hallazgos gráficos. El lector de paquetes estricto rechaza los gráficos de recursos ciclicos durante el cargamiento.

En caso de validación de paquete exitosa, TypeScript vuelve `evidenceAvailability.unbound` y `truncated`Python vuelve `unbound_evidence` y `unbound_evidence_truncated`. Estos campos describen hasta 32 recursos declarados de reproductividad sin Manifest obligatorios. El CLI emite `evidenceAvailability` Cuando hay entradas. Las entradas de asesoramiento mantienen el código de salida exitoso. El Validador no abre los URIs de recursos.

`inspectPackagedObservationAvailability(profileBytes, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, options?)` / `inspect_packaged_observation_availability` Los informes `bound` o `unbound` para cada recurso seleccionado. Utilice la observación pinada del llamado miembro del paquete y sigue las dependencias de los recursos por defecto. Para un uso directo-sólo verificación `{ includeDependencies: false }` en el tipo de texto o `include_dependencies=False` En Python. Los recursos medioambientales de proceso y observación permanecen opt-in. A `bound` El resultado identifica un Manifiesto vinculante resuelto.

`recomputePackagedObservation` / `recompute_packaged_observation` recibe la misma selección de proyecto e informe, con límites por recurso y totales. Compara bytes, valores JSON o el error máximo absoluto o RMS de grabaciones WAVE PCM con signo de 16 o 24 bits empaquetados. Cada archivo puede usar una profundidad distinta. Para PCM indica un límite positivo de cuadros. Si el manifiesto no vincula un recurso seleccionado, entrega sus bytes completos mediante `externalResources` en las opciones de TypeScript o `external_resources` como una palabra clave de Python. El mapa sólo acepta los identificadores de recursos seleccionados, no vinculados. El paquete y los bytes externos comparten ambos límites y se verifican contra la identidad salvada del informe. El resultado de la lista de los identificadores externos consumidos en `externallySuppliedResourceIds`. Para comparaciones directas, se `includeDependencies: false` o `include_dependencies=False`.

El modo de recogida informa la ubicación de cada entrada de dependencia invalida, como: `/resources/0/dependencies/0` y `/processes/1/dependsOnProcessIds/0`. Los límites válidos todavía están verificados para los ciclos. Cada componente fortemente conectado que contiene un ciclo produce una encuesta con hasta 16 IDs de miembro. Los hallazgos de ciclo comparte el mismo presupuesto que los hallazgos de referencia. Las líneas de Proceso devueltas solo cubren las entradas cuyas verificaciones locales han logrado. Una lista de hallazgos no vacíos todavía indica un gráfico invalido.

`inspectImplementationProfile(source, maxByteLength)` / `inspect_implementation_profile(source, max_byte_length)` devuelve los bajos de entrada exactos y un resumen de reclamaciones, ofertas y dependencias locales. Verifica los identificadores únicos dentro de cada colección, enlaces locales, versiones familiares exactas, limitaciones limitadas y la presencia de una observación o referencia de informe externo para observaciones específicas. La evidencia se devuelve por tipo de registro. La validación completa del esquema, la resolución de elementos de evidencia y la negociación de capacidades están fuera del alcance de esta API.

Cada oferta incluye `effectiveLimits`, `emptyLimitIntersections`y `requiredDependencies`. Los límites numéricos utilizan el límite superior más bajo declarado. Las tasas de muestra y los canales de audio cuentan utilizando intersecciones de conjunto ordenadas. Una dimensión perdida en todas partes sigue ausente. Todas las dimensiones enumeradas en `emptyLimitIntersections` No tiene valor compatible. Las dependencias son las propias dependencias de la oferta y las de sus reclamaciones referidas, deduplicadas por ID. Sus valores de disponibilidad provienen del documento suministrado. El análisis de ofertas está vinculado a un millón de cheques por entrada.

`inspectImplementationProfileEvidence(profileBytes, maxProfileBytes, claimId, evidenceIndex, reportBytes, maxReportBytes)` / `inspect_implementation_profile_evidence` verifica la referencia seleccionada contra los bytes suministrados por el llamador. Reproducibilidad 1.0 Requisitos de rendimiento `claim-reference`• Los resultados de una observación `observation-reference` con su base declarada, estado y ID de reclamación vinculado. Un informe externo de resultados `artifact-only` Porque su espacio de registro requiere un lector separado. Se conservan ambas secuencias de entradas byte. Esta API verifica la identidad del byte de artefact y la resolución de registro local. El estado de la observación sigue siendo una afirmación de informe.

`verifyImplementationObservationBindings` / `verify_implementation_observation_bindings` toma la misma selección de pruebas, un mapa de IDs de recursos a bajos originales, y límites por recurso y agregado de bajos. Para las observaciones reportadas como `met` o `unmet`, verifica el sujeto directo, la referencia opcional, los recursos requeridos y las pruebas de observación, deduplicando identidades ID. Verifica cada SHA-256 y su longitud y mantiene los bytes. También verifica los observadores, la presencia de timestamp y las referencias ambientales. La evaluación del selector, las dependencias transitivas, la recomputación de mediciones y la confianza de los observadores están fuera del alcance de esta API.

`recomputeImplementationObservationEquality` / `recompute_implementation_observation_equality` que toman los mismos argumentos y evalúan independientemente `bytes-equal` o `json-value-equal`. Las comparaciones de byte soportan artefactos enteros y ramas de byte. Las comparaciones JSON soportan valores enteros, JSON Pointer y ID local. que regresa `computedStatus` Separadamente de `observedStatus`y más `matchesReportedStatus`. Una demanda de byte conservada-resultado puede comparar el sujeto suministrado con su identidad completa pendiente sin un segundo recurso. Los criterios no respaldados o los selectores ambiguos producen un error SDK.

La igualdad y la recomputación de PCM pueden requerir verificación adicional de pruebas antes de comparar los operandos. Pasar un objeto de opciones de TypeScript final, por ejemplo `{ includeDependencies: true, includeObservationEnvironmentResources: true }`, o argumentos de palabras clave Python correspondientes, por ejemplo `include_dependencies=True, include_observation_environment_resources=True`. La opción de recurso de proceso es selectable independientemente. Todos los recursos seleccionados comparten el mismo presupuesto de byte.

El resultado es `measurementConsistency` comprobar la metrica de la observación de acuerdo separadamente de `matchesReportedStatus`. Una medida de boolean puede dar `match` o `mismatch` con su valor particular. Los otros resultados son `missing` (No se puede utilizar la metáfora) `invalid` (colección malformada o unidad o tipo de valor equivocado), y `ambiguous` (Múltiplos métodos de combinación) Una medición que se ajusta puede coexistir con un estado informado contradictorio.

<a id="compare-bound-pcm-audio"></a>

`recomputeImplementationObservationPcm` / `recompute_implementation_observation_pcm`

Importe las API de comparación y auditoría PCM desde `ostf-sdk-development/audio-analysis` o `ostf_sdk.audio_analysis`. [El ejemplo de JavaScript](../../../../examples/sdk/pcm-depth/compare.mjs) · [El ejemplo de Python](../../../../examples/sdk/pcm-depth/compare.py)

Pasa los argumentos de verificación del vínculo y un límite positivo de fotogramas. Da los dos RIFF/WAVE completos y declara decodificación little endian con signo de 16 bits o empaquetada de 24. Admite PCM estándar y WAVE_FORMAT_EXTENSIBLE con subtipo PCM entero y bits válidos iguales a los del contenedor. Las profundidades pueden diferir. Compara igual número de fotogramas, igual frecuencia y canales. Una ventana compartida o dos selectores explícitos pueden limitar la comparación.

`wave-pcm-comparison` · `decodedAudio.decoderDescription` · `pcmWaveS16leDecoder` / `PCM_WAVE_S16LE_DECODER` · `pcmWaveS24leDecoder` / `PCM_WAVE_S24LE_DECODER`

El resultado incluye el error máximo absoluto o RMS en amplitud normalizada, las cantidades de cuadros y canales, y la frecuencia de muestreo. La comprobación de consistencia contrasta el valor, la unidad y el dominio de la observación registrada.

El error de pico indica la mayor diferencia. El RMS también incluye diferencias pequeñas después de un pasaje fuerte. Ambos decodificadores usan una escala entera común de 24 bits con signo. Para el RMS, el SDK suma exactamente los cuadrados, convierte la suma a binary64, divide por el número de muestras, extrae la raíz y divide por 8 388 608. Cambiar el orden de los pares conserva el resultado.

`computedValue` · `measurementConsistency` · [PCM](../../../guides/es/audio.md#pcm-depth)

La muestra estereó compartida en `sdk/fixtures/pcm-observation-comparison.json` Comparar dos cuadros en 48000 Hz. El resultado es el máximo error absoluto 0.5 y el error RMS aproximadamente 0.3535533905932738. Una tolerancia de error máxima de 0.5 rendimientos `met`.

La misma ficha de `mixedPackage` El caso de los vínculos `reference-a` en el paquete y suministra los bajos WAVE completos para `reference-b` a través del mapa de recursos externos. Un límite de byte compartido de 104 y un límite de marco de 2 permiso de recomputación de error máximo. Un límite de byte de 103, un límite de marco de 1 o una referencia alterada produce un error SDK.

El `mixedPackage.offsetRms` El caso compara el marco subjetivo 1 contra el marco de referencia externo 0. El error RMS de un marco es 0.375, que corresponde a la medición del informe. La comparación requiere un límite de marco de 1 y un límite de byte de 104 porque ambos objetos WAVE completos se verifican antes de seleccionar los límites.

Dos ventanas válidas con diferentes longitudes de rendimiento `SDK.UNSUPPORTED_FORMAT`. Una ventana que corre más allá de los rendimientos de flujo verificados `SDK.UNRESOLVED_RESOURCE` con un indicador de error relativo al informe. Por ejemplo, `/claims/0/reference/selector/window` Identifica el selector de referencia de la primera reclamación.

Los operadores de PCM verificados también deben tener las tasas de muestras y los cuentos de canales iguales. Un sujeto estereotipo de 48 kHz parado con un 44.1 kHz estereotipo de referencia informó ambas tasas. Una referencia mono de 48 kHz informa el error del canal. Ambos diagnósticos `SDK.UNSUPPORTED_FORMAT`.

Para operandos verificados con diferentes tasas, cuentas de canales o cuentas de cadros seleccionados, captura `PcmComparisonUnavailableError`Una subclasse de `SdkError`. Se mantiene `verifiedEvidence` (`verified_evidence` en Python), que incluye los bytes originales y el estado de observación declarado. El `mismatch` El campo tiene `field`, `subject`y `reference`. El paquete API también lista los ID externos en `externallySuppliedResourceIds` (`externally_supplied_resource_ids`) La excepción no tiene estado o valor comparativo calculado.

Llamada `error.toAuditRecord()` en el tipo de texto o `error.to_audit_record()` en Python para obtener un registro local JSON-compatible. La versión 1 conserva la identidad del informe, los IDs de reclamación y observación, el estado y la base de los informes originales, las identidades de los recursos verificados, los IDs de los recursos externos y la incorporación. No contiene bajos de fuente incorporados ni medición calculada y deja la Observación original inalterada.

`verifyPcmAuditRecord` / `verify_pcm_audit_record` toma la auditoría parsed, los bajos de informe originales y el límite de byte de informe, luego un mapa de byte de recursos y los límites individuales y agregados. Verifica la identidad del informe y los metadatos de observación. Cada fuente enumerada debe corresponder tanto a la identidad de auditoría como a la declaración del informe. El resultado utiliza el alcance `pcm-audit-listed-identities`. La incompatibilidad y la completencia de la lista de recursos de la auditoría están fuera de este cheque.

Para una verificación exacta del conjunto de recursos, el uso `verifyPcmAuditScope` / `verify_pcm_audit_scope` con la auditoría parsed, los bytes de perfil y el límite, el ID de reclamación del perfil y el índice de evidencia, luego el informe original y los argumentos de verificación de recursos. La versión opcional 1 `evidenceScope` Los registros de campo si dependencia, proceso y recursos ambientales de observación fueron incluidos. El verificador utiliza estas banderas salvas y rechaza opciones explícitas que contradicen. Para un registro más antiguo sin el campo, pasar las opciones originales, como `includeDependencies: true` para el alcance de dependencia de la API del paquete. El resultado utiliza `pcm-audit-selected-identities` Incluye la eficacia `evidenceScope`. La comparación en sí misma queda fuera de este cheque.

`verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)` / `verify_packaged_pcm_audit_origins` verifica que la identidad del informe y las declaraciones de fuentes listadas coinciden con el paquete y que las ID externas registradas son exactamente las fuentes listadas sin vinculaciones Manifest. Devolverá el alcance `pcm-audit-package-origins` y el estado vinculante de cada recurso listado. Si la auditoría contiene `packageIdentity`, también verifica el archivo completo de SHA-256 y la longitud. Los fallos de comparación en el paquete incluyen este pin por defecto. Para ahorrar una auditoría para comprobar los enlaces a través de repacks equivalentes, omite el pin con `toAuditRecord({ includePackageIdentity: false })` o `to_audit_record(include_package_identity=False)`. Utilice los otros verificadores de auditoría para comprobar los bajos externos o la completación del alcance seleccionado.

<a id="verify-packaged-pcm-audit"></a>

Stable paquete PCM contrato de auditoría para TipoScript, JavaScript y Python. Un ingeniero reabriendo un OSTFP de entrega puede comprobar que los archivos de audio suministrados para una comparación guardada son los mismos artefactos identificados por el informe original. [SDK alcance](../../../../sdk/SCOPE.json)

`verifyPackagedPcmAudit` / `verify_packaged_pcm_audit` Combina las verificaciones de origen y escopo seleccionado. Pasar la auditoría, los bytes de perfil y el límite de byte de perfil, ID de reclamación de perfil y índice de evidencia, proyecto abierto, ruta de miembro de informe y límite de byte de informe, luego los límites de byte por recurso y agregado. El suministro de recursos ininterrumpidos a través `externalResources` o `external_resources`. El resultado utiliza el alcance `pcm-audit-package-evidence` e incluye las identidades verificadas, el alcance efectivo de las pruebas y los detalles de origen. Esta operación deja que el resultado de comparación no se computa. Una auditoría con el pasador del archivo rechaza una mochila byte-different con `SDK.STALE_ARTIFACT`. Una auditoría sin ese pin puede verificar una rembalaje cuando el informe, los enlaces y las identidades completas de los recursos están de acuerdo.

El Validator CLI expone el mismo control a través de `--pcm-audit`. Punto `--scope direct` o una selección separada de `dependencies`, `process`y `environment` antes del archivo de auditoría para especificar un alcance explícitamente. Un alcance salvado debe estar de acuerdo con cualquier selección explícita. El CLI lee los bytes externos únicamente de los argumentos de archivo local explicitamente suministrados. La salida JSON exitosa incluye el resultado SDK en `auditVerification`.

La ficha de PCM compartida `mixedPackage.auditScope` El caso persiste con todas las tres banderas. Incluye el recurso de parámetros del proceso de comparación, su dependencia y un recurso de configuración que pertenece al entorno de observación. Eliminar cualquiera de estos IDs produce `SDK.UNRESOLVED_RESOURCE` Verificar el alcance salvado.

Para `identified-method` o `human-protocol`, proporcionar el método completo o protocolo artefato bajo su criterio ID de fuente al llamar al verificador vinculante. El devuelto `externalCriterion` lleva la unidad de método, comparación y límite, o la cuestión humana. Un protocolo humano requiere una `human-decision` La base . Para un informe de métodos, `reportedMethodMeasurement` Sólo se describe el cálculo interno. Por ejemplo, un valor referido de 3 puntos cumple con un límite de 3 puntos por debajo `greater-or-equal`. Este cheque utiliza el valor reportado y deja el método artefact opaco.

Pasar una final `true` en el tipo de texto o `include_dependencies=True` en Python para verificar el gráfico de dependencia de recursos alcanzable. El alcance del resultado se convierte en `implementation-observation-transitive-bindings`. Incluye `directResourceIds` Cada un de los vínculos `dependencies`. Por ejemplo, cuando el sujeto y el protocolo dependen tanto de un estado salvado, proporcione los bytes del estado una vez bajo ese ID. El verificador cuenta su longitud una vez contra el límite agregado y informa ambos enlaces de dependencia.

Si la reclamación o observación denomina un Proceso, el verificador también devolve `provenance` líneas con IDs de proceso, entorno y software, flujos aleatorios referenciados, IDs de proceso de dependencia y IDs de recursos. Un ID de software disponible sólo en otro entorno falló la resolución. Las entradas de recursos en estas líneas confirman la resolución de declaración local. Los resultados completos permanecen en `bindings`.

En el Título, Paso `includeDependencies` Seguido por `true` Para `includeProcessResources`. En Python, el paso `include_process_resources=True`. El devuelto `processResourceIds` lista de los IDs derivados del proceso incluidos en `bindings`. Una semilla utilizada por un proceso referenciado debe ser suministrada bajo su ID de fuente declarado. Si ambas opciones son activadas, la semilla y otros activos derivados del Proceso también sirven como raíces para el cruce de dependencia. Los activos comparados cuentan una vez contra el mismo presupuesto byte. Seleccione el entorno de observación independientemente utilizando el tercer boolean opcional en TypeScript, o incluye_observation_environment_resources=True en Python. Por ejemplo, un informe sin un Proceso puede verificar una configuración del entorno salvada y sus dependencias con las banderas de TypeScript (verdadera, falsa, verdadera). El resultado de la observaciónEnvironmentResourceIds. Una decisión humana libre del medio ambiente tiene una lista vacía.

`checkImplementationOffer(source, maxByteLength, offerId, request)` / `check_implementation_offer` toma una oferta ID y una solicitud con uno o más `{module, family, version, action}` Las líneas y opcional `limits`. Cada línea debe corresponder a una reclamación en esa oferta. Los valores de la solicitud numérica son los cálculos requeridos; la solicitud es una lista de todos los valores que deben ser apoyados. Los resultados informados `unsupported`, `unavailable`, `unknown`o `declared-match`, con los hallazgos en ese orden anterior para el estado agregado. Una reclamación limitada por texto, un límite solicitado omitido, o una oferta de generación que todavía necesita resolver los resultados de una hallazgo desconocida. Un partido declarado no establece disponibilidad de tiempo de trabajo, pruebas verificadas o permiso de ejecución.

```js
const profile = inspectImplementationProfile(profileBytes, 16_384);
const declaredOffer = profile.offers.find(offer => offer.id === "basic-reader-offer");
```
<a id="vst3-ostf-tools-descriptor-decoding"></a>
### VST3 OSTF herramientas descriptor decodificación

`parseDraftToolDescription(bytes)` / `parse_draft_tool_description(bytes)` Decode los bajos UTF-8 obtenidos de la interfaz de descubrimiento, con un límite de 65,536 bytes. Verifica JSON y los campos de revisión, operación, objetivo y características requeridas. de las capacidades devueltas a `negotiateDraftTool` / `negotiate_draft_tool` con las capacidades, los objetivos y las características disponibles del host.

`parseDraftVelocityChanges(bytes)` / `parse_draft_velocity_changes(bytes)` decode un array JSON limitado como `[{"noteId":"n1","before":60,"after":72}]`. Pasar los cambios decodificados a la pista del anfitrión o salvar el camino junto con su información de selección y revisión existente.

<a id="共通のツール提案要求"></a>
### Requisitos de herramientas comunes.

`encodeDraftToolProposalRequest(host, tool, target, features, operation, inputBytes)` / `encode_draft_tool_proposal_request(...)` Se requiere que la operación de UTF-8 JSON sea compatible con las funciones actuales y disponibles. La entrada JSON está preparada por el lado de la llamada y mantiene su trabajo. Si la negociación no se realiza. `SDK.INVALID_ARGUMENT`Si el requisito incluye un círculo superior a 65,536 bytes `SDK.RESOURCE_LIMIT` devolverlo .

`parseDraftToolProposalRequest(bytes)` / `parse_draft_tool_proposal_request(...)` Verificar los 4 campos de modificación, ID de operación, tipo de objeto y entrada. La verificación de entrada, autorización y confirmación de la redacción se encargan de su uso. El trabajo que generamos es C++. `readToolProposal` Puedes entregarlo a ellos.[Proyecto de envío de propuestas comunes.](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

<a id="note-split-editing"></a>
### La edición dividida

`parseDraftNoteSplits(bytes, selectedNotes)` / `parse_draft_note_splits(...)` verifica un proyecto de nota propuesta dividida contra el propietario `{noteId,startTick,endTick}` los intervalos. Verifica el pedido, no sobrepasado, límites y velocidades, y deja listas vacías de ataques como no-ops. Devolve los datos de propuesta para la revisión del anfitrión y el manejo editado. [Exemplo compartido](../../../../sdk/fixtures/tool-note-split-cases.json)

`stageDraftNoteSplits(bytes, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)` / `stage_draft_note_splits(...)` verifica la revisión y asigna los ID de nota. El envío de datos existentes y pendentes en `reservedIds` y exactamente un nuevo ID para cada accidente después del primero en un grupo. El plan devuelto conserva el ID de fuente en su primer ataque y omite los grupos no-op. El anfitrión sigue validando las referencias y persiste la edición.

`writeDraftCoreNoteSplits(source, expectedIdentity, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_draft_core_note_splits(...)` Prepares un standalone edited Core 5.4.0, 6.0.0-draft.1 o 6.0.0 candidate para el subset directo básico de la nota. It derives the selected intervals from the pinned Score, checks new IDs against Score Notes, and updates the selected Note rows and any Harmony Scale targets that refer to them. Finite Performance Plans with valid source selectors and Track parts are retained; a Visit Part may replace an explicitly named playingRole Direction on the same Track if it intersects the Visit. Los roles temporales de conflicto deben ser explicitamente reemplazados. Las direcciones de pitchRange válidas se mantienen sin transponer las notas seleccionadas; el escritor verifica los intervalos de sobrelap, los límites de pitch y cualquier rango de instrumentos declarados. También preserva direcciones de improvisación que utilizan una escala explícita, la escala de la canción declarada, o una clave de tonal eficaz reconocida a lo largo del intervalo de dirección. Los cambios clave en el final exclusivo no afectan a la elegibilidad. Las escalas de harmonía temporal se conservan si sus referencias resuelven y las escalas de referencia no sobrepongan dentro de la dirección. A Scale targeting a split Note retiene el objetivo original y gana cada ID de fragmentos adicionales inmediatamente después de ello, en orden de golpe. El tiempo de escala no está cambiado. No se quantiza los picos a esa escala. Cada ataque generado heredará la velocidad de liberación explícita, probabilidad 0 o 1, y la desviación de la velocidad relativa. Los atributos perdidos permanecen perdidos. La probabilidad de fracción y cualquier punto final de velocidad resultante fuera de 1-127 están fuera del alcance apoyado. El anfitrión todavía posee su guardia de revisión y persistencia. Companions and richer Note or Score references are outside this write path. El Chord de Core 5.4.0 tiene un identificador único, una zona de Tick, una etiqueta y una distancia de raíz y medio sonido especificada y una votación de base. El ID de la escala que indica Chord se mantiene. La dirección de extensión de Core 5.4.0 verifica y mantiene los parámetros con un punto de at o start y duration, así como el espacio de nombre. Las referencias individuales dentro de los datos no se interpretan ni se converten, y se evalúa la aplicación después de la división en el lado de las herramientas individuales.

Para el candidato OSTFP, pasa `{ candidate: true }` en el tipo de texto o `candidate=True` En Python. El lector candidato reabre el ZIP salvado bajo las mismas reglas de revisión de compañero. Ver el [Candidato por ejemplo dividido](../examples/sdk/candidate-note-split.md) para el TypeScript y Python.

`writeOstfpNoteSplits(source, expectedIdentity, limits, trackId, clipId, selectedIds, proposal, newNoteIds)` / `write_ostfp_note_splits(...)` aplica el mismo subset a OSTFP 1.4 utilizando la identidad de archivo original. Refrigera el digestión de los puntos y conserva los activos locales. Con la sola sesión de producción de ruta 0.7.0, también refresca el vinculo de puntuación de producción y el digesto del documento Manifiesto. Otros estados compañeros requieren una revisión separada.

La división de notas y la adición de escalas en TypeScript y JavaScript usan los bytes de la propuesta recibida al inicio tanto en Core como en OSTFP. También se capturan la selección y los nuevos ID para la división, y los límites ZIP al guardar OSTFP. El límite de la propuesta es de 65 536 bytes.

`resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds?)` / `resolve_draft_velocity_scope(...)` acepta las notas de la toma activa, con `id`El resultado absoluto `startTick` y opcional `velocity`. Entrega el rango separado abierto resuelto para un Chord, Sección o Take. Una selección explícita abre el rango y puede ser vacía. El resultado mantiene un valor autorizado ausente como `before: null` y los suministros `effectiveVelocity` por separado para el tratamiento.

`resolveDraftVelocityTargetRange(bytes, maxBytes, kind, id, bounds?)` / `resolve_draft_velocity_target_range(...)` resuelve por ID un Chord o una Section a ticks del Score en Core 5.4.0, 6.0.0-draft.1 o el candidato 6.0.0. Los límites opcionales acotan el resultado a la intersección (TypeScript usa `{startTick, endTick}`Python usa una pareja. Un rango desjunto regresa `null` / `None`. El alojador suministra el activo tomando por separado.

`resolveDraftVelocityOwnerSpans(startTick, endTick, spans)` / `resolve_draft_velocity_owner_spans(...)` intersecte los espanos de propiedad proporcionados por el anfitrión con la gama solicitada y devolve una partitura ordenada. Por ejemplo, los españoles `[0,480)` en tomar A y `[480,960)` en tomar B rendimiento `[240,480)` y `[480,720)` Para una solicitud de `[240,720)`. Cada espacio incluye `trackId`, `clipId` y `takeId`. Las carencias y las carencias dentro de la solicitud se rechazan.

`resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)` / `resolve_draft_velocity_comp_spans(...)` Mapa de los host-selectados Core Comp's ordenado `compRegions` de las españolas de la propiedad. Un rango solicitado que contiene una región silenciosa devuelve `SDK.UNRESOLVED_RESOURCE`. El anfitrión selecciona y verifica el Comp y sus referencias de fuente antes de llamar esta API.

`resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)` / `resolve_draft_core_velocity_comp_spans(...)` Accepta el layout de Core 5.4.0 y el heredado Core 5.2.0 Take Group. Se lleva a cabo la validación limitada de Take Group antes de proyectar el Comp explicitamente seleccionado. Una referencia no resuelta Take/Clip impide que un alcance se devuelva. Para el Core 5.2.0 este es un lookup comp solo leído. El Core y OSTFP escriben APIs que mantienen sus versiones documentadas.

`inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)` / `inspect_draft_core_comp_note_links(...)` devolver el Comp validado seleccionado `noteLinks` en orden, con Track, Take Group y Comp IDs. Identificar los enlaces de forma explícita `sourceNoteId` y `outputNoteId` Las parejas. Utilice los controles de revisión del propietario del anfitrión antes de realizar cambios.

`resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)` / `resolve_draft_core_comp_output_notes(...)` Encontrar notas explicitamente seleccionadas en los Comp's `outputClipIds` y devolver Track, Clip, Note ID y velocidad autorizada (`before`) Se acepta las mismas versiones de núcleo que Comp Inspection y mantiene el Clip de salida seleccionado distinto de cualquier Clip de fuente vinculado.

`writeDraftCoreCompOutputVelocities(source, expectedIdentity, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_draft_core_comp_output_velocities(...)` Preparar un candidato independiente Core 5.4.0 restringido a las notas de producción seleccionadas de Comp. Conserva el Comp activo salvado, la salida permite las banderas, las notas de fuente vinculadas y todos los demás bytes de puntuación. El invitado se encarga del candidato devuelto.

`writeOstfpCompOutputVelocities(source, expectedIdentity, limits, maxChecks, groupId, compId, selectedNoteIds, changes)` / `write_ostfp_comp_output_velocities(...)` utiliza la identidad de archivo original OSTFP 1.4 y el mismo contrato de selección Comp. Aplica la actual revisión de compañero de velocidad y refresca las pintas de puntuación de rotación apoyadas, sólo Producción y Manifiesto.

`resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)` / `resolve_draft_velocity_owner_notes(...)` Combina cada parteción con su fuente de nota correspondiente. Cada fuente lleva `trackId`, `clipId`, `takeId`, `notes` y opcional `selectedNoteIds`. El resultado mantiene esa propiedad y el intervalo junto a las notas descuidadas. El anfitrión utiliza estas identidades al preparar ediciones para Clips escritas.

`planDraftVelocityClipEdits(candidates, targets, proposals)` / `plan_draft_velocity_clip_edits(...)` Los grupos dispersaron propuestas en los registros editados aceptados por los autores de la banda Core y OSTFP. Cada host-supply target maps un propietario para `targetTrackId` y `targetClipId`. Cada propuesta se asocia al propietario con una `change`. Las notas deben ser compartidas con el destino. Un objetivo ausente, una nota fuera de alcance, un valor de acero o una planificación repetida de los bloques de nota de destino.

El [Adoptar la ficha](../../../../sdk/fixtures/tool-adopted-velocity-cases.json) Modelos de una sección intersecida con un rango de alojamiento a través de un switch Take en el punto 480. El segundo clip comienza en el punto 480, por lo que su inicio de nota local en el punto 320 se pasa a la resolución de alcance como el punto 800. Las pruebas de herramientas TypeScript y Python utilizan esta ficha para conectar la resolución de rango, la selección del propietario, la planificación de edición y la reapertura de OSTFP.

`writeDraftCoreVelocityBatch(source, expectedIdentity, maxBytes, edits)` / `write_draft_core_velocity_batch(...)` Preparar un candidato de un solo núcleo utilizando una edición por propietario distinto de Track/Clip. Cada edición proporciona sus identificadores y cambios de notas seleccionados. Un Clip edit fallido no da ningún candidato.

`writeOstfpVelocityBatch(source, expectedIdentity, limits, edits)` / `write_ostfp_velocity_batch(...)` acepta las mismas ediciones con la identidad de archivo original OSTFP 1.4. Para el candidato OSTFP pas `{ candidate: true }` en el tipo de texto o `candidate=True` En Python. El escritor reutiliza la revisión de compañero de single-Clip, verifica cada edición y reabre el resultado ZIP con el lector seleccionado. Una identidad de archivo de acero o valor de acero en cualquier Clip rechaza el conjunto completo.

En TypeScript y JavaScript, las ediciones por lotes de Core y OSTFP y las ediciones de salidas Comp fijan al inicio la identidad de entrada, la selección y los cambios propuestos, además de los límites ZIP para OSTFP. La aplicación puede cambiar la próxima selección o propuesta mientras espera la Promise sin alterar el guardado en curso.

Para un host VST3, el C++ SDK `readVelocityProposal` Recibe estos bytes del proyecto de propuesta IID. Después de negociar la operación, proporcionar un snapshot como `[{"noteId":"n1","before":60}]`. [Windows Fiksura y control de distribución](cpp/README.md)

`parseDraftScaleAdditions(bytes, startTick, endTick)` / `parse_draft_scale_additions(bytes, start_tick, end_tick)` verifica una carga limitada, ad-only de escala contra una gama de puntaje semi-abierta de escala host. El anfitrión todavía verifica el puntuación y la revisión actuales antes de cometer.

`stageDraftScaleAdditions(bytes, startTick, endTick, expectedRevision, currentRevision, existing)` / `stage_draft_scale_additions(...)` Se trata de una lista completa de plazas de escalera (`id`, `start`, `duration`) Rejee revisiones de acero, duplican los IDs contra las Escales actuales y las adiciones de sobrecambio. La operación devuelve las adiciones verificadas para que el anfitrión se comprometa bajo su guardia de revisión.

Antes de crear un candidato confirmado, rechaza el ID vacío, ausente o repetido de la escala existente y el momento incorrecto como error estructural.

El `DraftOstfpScaleHost` El constructor acepta la misma opción de candidato. Utiliza un formato para seleccionar y escalar durante todo el historial de la transacción, y Undo restaura el archivo original exacto.

Para un candidato 6.0.0, el lector de contexto de escala y el escritor independiente aceptan el candidato Core directamente. Para persistir la misma propuesta en el candidato OSTFP, pasa `{ candidate: true }` para `writeOstfpScaleAdditions` o `candidate=True` para `write_ostfp_scale_additions`.

`writeDraftCoreScaleAdditions(source, expectedIdentity, maxBytes, startTick, endTick, proposal)` / `write_draft_core_scale_additions(...)` verifica la identidad exacta de los resultados seleccionados y añade las adiciones validadas a `harmony.scales` en un documento Core independiente 5.4.0, 6.0.0-draft.1 o candidato 6.0.0. Devuelve el original, los bytes editados y la inspección al volver a abrirlos. El anfitrión comprueba la revisión antes de guardar.

`writeOstfpScaleAdditions(source, expectedIdentity, limits, startTick, endTick, proposal)` / `write_ostfp_scale_additions(...)` utiliza la identidad de todo el archivo OSTFP 1.4. Añade Scales, actualiza el digestión del Manifest Score, conserva los bytes de activos locales y reabre el resultado. Opcional routing-sólo Producción 0.7.0 utiliza el mismo estrecho alcance de compañero como la velocidad salva. El escritor actualiza su digestión de puntuación y el correspondiente digestión de documento Manifest. Otros compañeros, activos externos, metadatos Manifest y extensiones están fuera de este alcance.

`inspectOstfpProductionHostExtension(source, limits, namespace, version)` / `inspect_ostfp_production_host_extension(...)` Lea la Producción Matching `hostExtensions` El pago. El llamador proporciona el espacio de nombre y versión de la aplicación, como `org.example.host` y `1.0`. El resultado incluye la carga de pago parsed y los bytes exactos del miembro de la Producción y el archivo. Un partido perdido regresa `null` / `None`. La carga de pago es los datos de aplicación. pasaporte `{ candidate: true }` en el tipo de texto o `candidate=True` en Python para inspeccionar la producción de candidatos. El lector candidato valida el envelope de extensión heredado y conserva los bytes de miembro.

`replaceCandidateProductionHostExtension(source, expectedIdentity, limits, namespace, version, payload)` y su equivalente de Python `replace_candidate_production_host_extension` reemplazar el objeto JSON en una extensión de candidato existente, únicamente identificada. El llamador proporciona la identidad de archivo de base exacta y los bytes UTF-8 JSON. El escritor sólo cambia los datos y la digestión de la Producción Manifest, luego reabre el paquete. `addCandidateProductionHostExtension` / `add_candidate_production_host_extension` Apende una nueva pareja de nombre/versión y rechaza duplicados. `removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` Elimina una pareja existente sin tomar una carga de pago. Se mantiene un array vacío cuando se elimina el elemento final. Las dependencias digestivas de la producción, las pruebas incorporadas y los renders del modelo de audio almacenados requieren una revisión separada. Los escritos y proyecciones que cambian el resultado requieren una revisión separada cuando la carga de pago está presente.

`transferReviewedProductionHostExtension` / `transfer_reviewed_production_host_extension` toma la fuente de OSTFP 1.4 fija, su identidad revisada, el objetivo del candidato, su identidad revisada, límites, espacio de nombre, versión y los bytes JSON revisados por host. Ambos ZIPs deben corresponder a sus respectivas identidades. La fuente debe declarar la extensión y el candidato debe aceptarla como nueva entrada. El anfitrión determina la carga de pago y su aplicabilidad.

El resultado es `inspectionScope` / `inspection_scope` Es `package` para el OSTFP 1.4 validado y los caminos candidatos. Ver el [Exemplos de extension Editar](../examples/sdk/candidate-production-host-extension.md). Para OSTFP 1.1.0 con Core 5.1.0 y Producción 0.4.0 es `legacy-production`. Este camino verifica el ZIP vinculado y los digestos de puntuación y producción, las versiones y la vinculación de puntuación. La validación completa del paquete y el soporte de edición/salva permanecen separados.




La línea de armonía se encuentra en el "readDraftScaleContext" / "read_draft_scale_context". Los resultados de la lectura en el contexto de armonía incluyen el original, PPQ, la zona de solicitud y la escala de Chord que cruza el intervalo medio abierto. Mantener el orden original y todos los campos de cada elemento. Rejeitar el mismo tipo de repetición de identidad y momentos ilegales, incluyendo fuera de la zona. La prueba de identificación se refiere a todo el Score.


En Production Session 0.7.0, en utilidad o instrumento de VST3 nativo, independientemente de su estado de activación, inactividad o bypass, se puede mantener una columna de dispositivos sin DSP portátil y automatización especial, con un canal de propiedad única en cada ID y se puede pasar la prueba de ruta. Se mantiene la orden, enabled-bypass, y el descriptor de plugins especificados y onUnavailable. No se realiza la reexecución de las herramientas con la edición de puntuaciones ni la reproducción de los renderes. Si tiene stateAssetId, mantendrá un pluginState local claramente vinculado en el byte original. En caso de que no se resuelva la referencia de estado, se reportará la producción-plugin-state-unresolved. El SDK no cargará los plugins, y la detección se realiza en el IID de la parte del anfitrión.


Las columnas de dispositivos almacenados se obtienen en la orden de channel.deviceIds. Enabled, bypass, plugins, onUnavailable, y los activos de estado pueden devolver el estado de solución y sólo los activos locales resueltos pueden ser obtenidos con el bito original. Este es el valor del momento de almacenamiento y se evalúa por separado el estado después de la aplicación de la automatización. En TypeScript se utiliza project.inspectProductionDeviceChain (channelId) y en Python se utiliza project.inspect_production_device_chain (channel_id).


Las líneas vacías de la propuesta de velocity representan no cambios. Los anfitriones no hacen registro o subida y no pueden seguir con el número de modificación.

Para obtener una propuesta de escalera de VST3 Host, C++ `readScaleProposal` y `IScaleProposal` Se usa. Para la demanda `readDraftScaleContext` O el `read_draft_scale_context` El PPQ, el código y la escala que recibe.`encodeDraftScaleContext` O el `encode_draft_scale_context` Sólo los cinco elementos se convertirán en UTF-8 JSON y rechazan 65,536 bits más. El bit de devolución se pone en escena en el anfitrión, y el salario de puntuación se divide, coincidiendo con el identificador original y la modificación. [VST3 Procedimiento de coordinación](cpp/README.md)

Tipo de escritorio y Python. `DraftOstfpScaleHost` Se trata de una única referencia de memoria para OSTFP.`select` Con el contexto de la armonía,`stage` A la hora de revisar las propuestas y preparar los candidatos.`commit` Y lo adoptaremos.`discard` Puede ser eliminado el candidato de reserva.`undo` Recuperar el archivo completo antes de la contratación y continuar la modificación. En Python. `select` El resultado de `context` en el contexto de la armonía,`commit` Y `undo` El resultado de `archive` Tiene un archivo. La entrada y la recuperación en el almacenamiento permanente se manejan por la parte de la llamada.


<a id="portable-dspフォールバック置換の候補検査"></a>
### Testimonios de candidaturas para la sustitución por DSP portátil

verifyDraftDspFallbackReplacement/verify_draft_dsp_fallback_replacement recibe el OSTFP original, el SHA-256 original y la longitud, el OSTFP candidato creado, el límite de lectura y el ID alternativo. Se aceptan los candidatos que han actualizado las alternativas, la zona de producción correspondiente, el nuevo sonido local y la vinculación de expresión, y sólo el hash relacionado. El tipo de medios, la tasa de muestra, el número de cuadros, el número de canales y la longitud anunciada de los nuevos activos se ajustan. En caso de éxito, se devuelve el candidato y el identificador del nuevo activo. La concorrencia y la conservación inmediatamente antes de la permanencia serán gestionadas por el anfitrión.

Para confirmar el almacenamiento, use adopDraftDspFallbackReplacement/adopt_draft_dsp_fallback_replacement. Inicializar el punto de verificación de Draft Adoption existente y luego entregar el mismo ID de confirmación original y candidato. Después de la verificación, intercambiar las comparaciones con la modificación del almacenamiento y guardar el proyecto y los registros de recibo confirmados. En el reenvio, se devolve el mismo registro de recepción y se utiliza el mismo ID para diferentes candidatos y se devolve SDK.IDEMPOTENCY_CONFLICT. El registro de recepción dspFallbackReplacement.alternativeId representa el objeto sustituido. El resultado de la producción no existe en esta operación.

<a id="ostfp-host-inventory"></a>
## OSTFP Inventario de Hostes

`await inspectOstfpHostInventory(project)` / `inspect_ostfp_host_inventory(project)` toma el resultado de la correspondencia 5.4, el proyecto nativo o la inspección del paquete de candidato. El informe incluye la identidad ZIP original, las versiones salvadas de Manifest y compañeros, los descriptores de activos y los vínculos locales con los caminos y identidades de miembros exactos. Los vínculos de juego por `documentPath`, `resourceKind`y `resourceId` Juntos . Los recursos indefinidos, los ID de activos externos no resueltos y los documentos opacos requeridos permanecen visibles en el informe. `externalAssets` lista los descriptores externos guardados, incluyendo el URI y digestión opcional, y defectos a una lista vacía. La inspección no dirige estos URIs. Un descriptor externo perdido con `onMissing: fail` se rechaza por la inspección del paquete antes de que esta API pueda funcionar. Para los paquetes nativos con historia, el informe también incluye history.sourceHistoryId y history.entries. Cada entrada lleva el camino salvado, tipo, versión, SHA-256 y longitud de byte. El inventario no abre el ZIP nido. La API describe el estado salvado y deja las decisiones de soporte de host y la decodificación de los medios al llamador.

El inventario y la comprobación del recurso externo recibido aceptan un manifiesto inspeccionado con valores de mayor precisión en metadatos ajenos a esas operaciones. Los bytes originales del archivo siguen a disposición de quien llama a la API.

`preflightEditionOstfp` / `preflight_edition_ostfp` informan de varios problemas de recursos externos en `findings`, con el ID del recurso afectado y su puntero en el manifiesto. Antes de reintentar, el anfitrión puede mostrar juntos los archivos ausentes, los hashes que no coinciden y los ID sin declarar. La lectura y la preescucha se bloquean si falla la comprobación. Los bytes originales siguen disponibles para su conservación. `inspectEditionOstfp` / `inspect_edition_ostfp` y el validador de la edición siguen devolviendo el primer rechazo. [Ejemplo compartido de transferencia](../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

`validateEditionOstfp` / `validate_edition_ostfp` exponer el objetivo identificado del primer error como `errorTargetId` (opcional) o `error_target_id` (`None` cuando no está disponible). El preluz de apertura utiliza este mismo valor `findings[].targetId`. Un duplicado de informes vinculantes Manifest `SDK.INVALID_MANIFEST` en la fila posterior `/bindings/<index>` pointer, con el ID de recursos como el objetivo. El rechazo previamente publicado y la preservación original de archivos todavía se aplican. [Contrato de diagnóstico vinculante](PROJECT_BINDING_DIAGNOSTICS.ja.md)

La comprobación de apertura devuelve SDK.INVALID_MANIFEST para una autorización externa ausente o inválida e indica el ID del recurso y /externalAssets/<index>/authorizationRequired. El suministro de bytes con el hash correcto no valida esa declaración. El anfitrión puede leer el resumen de la partitura verificada y conservar el archivo original.

Si un ID externo se repite o también pertenece a un recurso incluido, la comprobación de apertura devuelve SDK.INVALID_MANIFEST en el campo id de la declaración externa. La causa distingue los ID externos duplicados de las colisiones con recursos incluidos. Se conservan el resumen verificado de la partitura y los bytes exactos del archivo.

`ostf::preflightOstfpExternalAssets(archive, supplied, maxManifestBytes, maxMemberBytes, maxSuppliedBytes)` devuelve el resultado de la vista previa de C++ en `OstfpExternalAssetAssessment` . Pase una inspección ZIP y las copias de bytes seleccionadas por el anfitrión. La evaluación verifica la identidad de los miembros locales y devuelve los diagnósticos externos en el orden del manifiesto, seguidos de los ID sin declarar en el orden de entrada. El anfitrión usa el resultado antes de ofrecer la reproducción. Esta vista previa verifica la identidad de los recursos. [API de lectura en C++](../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp)

`validation::preflight_ostfp_external_assets(archive, supplied, max_manifest_bytes, max_member_bytes, max_supplied_bytes)` devuelve `Result<OstfpExternalAssetAssessment, ByteError>` en la vista previa de Rust. El anfitrión pasa la inspección ZIP y una vista de pares de ID y bytes. La evaluación conserva el orden de los diagnósticos y verifica el archivo y los valores SHA-256 de los recursos antes de resolver los vínculos. [API de lectura en Rust](../../../../sdk/rust/src/manifest.rs)

`ostf_package_c_abi_version()` identifica la ABI de la biblioteca opcional de paquetes en C. `ostf_package_preflight_external_assets_v1` recibe un archivo acotado, secuencias de bytes autorizadas y límites del anfitrión. Escribe un informe UTF-8 en un búfer del cliente. Si el búfer se queda corto, devuelve el tamaño necesario y conserva sus bytes. El estado OK indica que el informe está disponible. El anfitrión comprueba los diagnósticos antes de ofrecer reproducción. [Cabecera de C](../../../../sdk/cpp/include/ostf/package_c.h)

La función opcional de Package C ABI 1 `ostf_package_check_archive_sha256_v1` compara los bytes del OSTFP con el SHA-256 en minúsculas del informe anterior antes de abrir los archivos seleccionados. Devuelve `OSTF_PACKAGE_C_OK` si coinciden o `OSTF_PACKAGE_C_STALE_ARTIFACT` si difieren, sin analizar los miembros ZIP. El host conserva los mismos bytes para la comprobación de apertura. [Cabecera de C](../../../../sdk/cpp/include/ostf/package_c.h)

<a id="recheck-a-reviewed-archive-in-package-c"></a>
#### Reevaluar un archivo revisado en Package C

Si el hash de la partitura se ha verificado pero su cabecera es incompatible, las funciones de apertura de Package C devuelven SDK.UNSUPPORTED_FORMAT en /version o /format dentro del miembro real. Los clientes que detectaban la discrepancia con SDK.INVALID_MANIFEST en /score/version de manifest.json deben aceptar la nueva ubicación y el nuevo código. Si el conflicto está en la versión declarada en el manifiesto, se sigue indicando la ubicación del manifiesto.

La función opcional ostf_package_preflight_reviewed_opening_v1 combina la comprobación SHA-256 y la evaluación de apertura en una llamada de Package C ABI 1. Usa un hash revisado de 64 bytes en minúsculas. Si coincide, devuelve el mismo informe de apertura. Si difiere, informa de SDK.STALE_ARTIFACT en /originalIdentity/sha256 y permite conservar los bytes originales. No lee el contenido del ZIP ni de los recursos cuando difiere.

[Cabecera de C](../../../../sdk/cpp/include/ostf/package_c.h) · [Ejemplo de aceptación](../../../../examples/sdk/test_package_c_reviewed_opening.py)

<a id="package-c-detailed-report"></a>

El establo `ostf_package_preflight_opening_v1` y `ostf_package_preflight_reviewed_opening_v1` los informes comparten el paquete C ABI 1 buffer y el contrato de error. Para cada operación, utilice su `status` y `reason` para decidir lo que el anfitrión debe verificar después. [Esferas de los informes estables](../../../../sdk/SCOPE.json) · [Repetición independiente](../../../../examples/sdk/test_package_c_reviewed_opening.py) Su informe JSON versionado añade las versiones OSTFP y Score declaradas y un estado y razón de cada operación. `preserve: ready` indica que el llamador puede conservar los bytes exactos del archivo original. `readScore: ready` cubre el resumen de puntuación consolidado. Lectura de edición completa, edición, previsualización retenida-audio, renderizado sin conexión y ejecución en tiempo real cada uno requiere sus propios cheques. Los pares de versiones sin soporte y los hallazgos de activos de bloqueo evitan esas operaciones. El callador sólo suministra bytes autorizados y mantiene el archivo original para la reentrada. Cuando falta un activo externo opcional, el informe de apertura incluye `unresolved-external-asset` con la ruta al manifiesto y el JSON Pointer. La advertencia permite consultar la vista general acotada de la partitura. Si los bytes proporcionados no coinciden con el SHA-256 declarado, la apertura se bloquea aunque el recurso sea opcional.

Paquete C ABI 1 puede incluir `retainedAudioCandidates` en su informe de apertura cuando el lector vinculado puede identificar todas las alternativas en la sesión de producción verificada y documentos DSP portátiles. Las entradas identifican la alternativa, el dispositivo, el gráfico, el activo de audio enlazado y los IDs de Región guardados. Los ID de Región guardadas incluyen la salida materializada de la Comp activa guardada cuando tome la membresía del Grupo y las banderas mudas están de acuerdo. La membresía sin resolver o un perfil desconocido puede dejar el campo ausente. Compar tiempo de segmento y las anulaciones de Visita requieren cheques de nivel de edición. Un candidato reporta `assetStatus: bound` y `relationship: unassessed`. Confirme los temas de entrada del render retenido y decodifica el audio antes de utilizarlo. Una lista omitida significa que C no estableció un inventario completo. El estado de operación rige el próximo cheque de host.

La comprobación de apertura puede explicar por qué la pertenencia guardada al grupo de tomas impide mostrar candidatos conservados. Una referencia duplicada devuelve conflicting-region y una región ausente devuelve missing-region. Un Comp activo guardado ausente devuelve missing-active-comp. Un canal que no puede alojar el grupo devuelve invalid-take-group-channel. El hallazgo identifica el miembro Production verificado, el JSON Pointer de la referencia y el ID de la región o del grupo de tomas. La lectura completa y el renderizado conservan sus propias comprobaciones.

Una referencia de región duplicada, una región en otro canal o un indicador de silencio incompatible con la selección guardada devuelve conflicting-region. El diagnóstico señala la referencia o el indicador de silencio de la región.

Si el campo mute de una región de un render conservado falta o no es booleano, C, Python y JavaScript devuelven SDK.INVALID_MANIFEST para el mismo miembro Production, campo e ID de región. La lectura de la edición, la edición, la preescucha y el renderizado se bloquean. La vista general de la partitura verificada y el archivo original siguen disponibles.

El host puede pasar el SHA-256 registrado al revisar el OSTFP con expectedArchiveSha256 en JavaScript o expected_archive_sha256 en Python. El SDK calcula el hash del archivo capturado antes de analizar el ZIP o consultar los recursos proporcionados. Si el archivo ha cambiado, el informe conserva su identidad observada y devuelve SDK.STALE_ARTIFACT en /originalIdentity/sha256. La apertura queda bloqueada hasta que el host revise el archivo nuevo.

Paquete C reporta puntuaciónOverview cada vez que readScore está listo. Este campo contiene la ruta de miembro de Score verificada, versión de formato, título de canción, PPQ y identidad de byte. El campo está ausente cuando el Score falla la verificación.

El informe de apertura de Package C puede dejar disponible la vista general de la partitura aunque falte un recurso externo o su hash impida abrir el OSTFP completo. La vista general requiere versiones compatibles, bytes internos verificados y una inspección correcta. Si la partitura también falla, el informe identifica ambos problemas y conserva el archivo original.

La vista previa de C permite consultar el resumen de la partitura si falla otro miembro local. Utiliza solo los bytes de la partitura cuyo SHA-256 y estructura han sido verificados. Una partitura inválida bloquea su propio resumen. La lectura completa, la edición, la escucha de la vista previa y el renderizado permanecen bloqueados mientras exista el error.

Tras verificar el archivo y los hashes de sus miembros, si el lector acotado rechaza la partitura, el informe contiene un diagnóstico bloqueante con la ruta declarada del miembro. El informe conserva la identidad del archivo original para que el llamador pueda conservar la entrada exacta y reintentar tras repararla. Si un miembro declarado no supera la comprobación SHA-256, el informe de apertura indica la ruta del miembro ZIP, el diagnóstico y la identidad del archivo original. La lectura y la ejecución quedan bloqueadas hasta que el anfitrión abra un archivo corregido.

Si el ZIP supera la comprobación estructural pero un miembro no coincide con el SHA-256 declarado, manifestPointer señala el campo del hash en manifest.json y memberPath identifica el miembro del ZIP. Si el documento o recurso declara un ID, targetId lo devuelve.

Si una declaración válida de sizeBytes de un recurso incrustado difiere del tamaño real del miembro, el informe indica una discrepancia de longitud. Indica el ID del recurso, su ruta en el ZIP y la ubicación del campo sizeBytes en el manifiesto. Si también difiere el SHA-256, el informe indica primero el campo sizeBytes.

Si un suplemento o un documento de metadatos opaco es obligatorio, opaque-required-document indica su ID, la ruta del miembro y el campo required del manifiesto. Todavía se puede inspeccionar el score y conservar el archivo original. Si la edición, la escucha de audio guardado, el renderizado sin conexión o la ejecución en tiempo real requieren comprobaciones, indican required-companion-semantics-required. El anfitrión debe comprobar la semántica del documento requerida para la operación antes de continuar.

La vista previa nativa también comprueba el perfil Production Session 0.8.0 y que la lista de canales sea un arreglo no vacío. Un fallo bloquea las operaciones de la edición y permite consultar la vista general de la partitura que se verificó por separado. El lector de la edición realiza la validación completa de los documentos adjuntos.

Si Production Session 0.8.0 apunta a una versión o un hash obsoleto de la partitura, la vista previa identifica el documento de producción y el campo exacto de referencia. Conserva los bytes originales y permite consultar la vista general de la partitura por separado.

Para Portable DSP 1.1.0 en OSTFP 2.0.0, la vista previa nativa compara la referencia SHA-256 declarada de Production con el miembro Production verificado. Si difieren, indica el documento DSP, su ID y el campo de referencia. La validación del grafo y de la ejecución se realiza por separado.

La vista previa nativa de apertura también comprueba el SHA-256 de Production declarado en Musical Expression 1.1.0. Una referencia obsoleta impide la apertura completa e identifica el documento Expression, su ID y el campo de referencia. La vista general de la partitura y el archivo original siguen disponibles.

La vista previa nativa de apertura compara las referencias a la partitura de Portable DSP y Musical Expression con la versión y el SHA-256 de la partitura verificada. El diagnóstico identifica el ID del documento complementario, su ruta y el campo de referencia. El archivo original y la vista general de la partitura siguen disponibles.

Si un documento complementario declara un ID de documento o de revisión de la partitura, el informe de apertura lo compara con la partitura incluida. El diagnóstico indica el ID del documento, su ruta y el campo de identidad correspondiente. La vista general nativa de la partitura y el archivo original siguen disponibles.

`inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)` / `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)` acepta los bajos ya obtenidos por el anfitrión después de la autorización. Devolve la identidad del paquete, el ID del activo, los bytes capturados y su identidad. Un declarado SHA-256 debe coincidir o la llamada se alza `SDK.STALE_ARTIFACT`. Un nulo `declaredSha256` significa que el Manifiesto no proporcionó digestión para comprobar. Los contenidos de los paquetes, los enlaces y los IDs no resueltos conservan sus valores guardados.

<a id="archive-baseline-generation-during-migration"></a>
## Archivo de la generación durante la migración

Pasar `{ archiveGenerationPath: "generation.json" }` para `planNativeOstfpMigration` y `migrateOstfpToNativeDraft`o pas `archive_generation_path="generation.json"` de los equivalentes de Python. El camino debe seleccionar un documento de generación en el manifiesto verificado. El proyecto de proyecto mantiene la base exacta de ZIP como historia y elimina la declaración seleccionada, sus vinculaciones y los activos vinculados únicamente a los documentos archivados del paquete activo. Se conservan activos compartidos. Utilice la actual historia de restauración de API para reabrir el proyecto de base original.

<a id="author-a-request-from-an-archived-generation-candidate"></a>
### Autor una solicitud de un candidato de generación archivado

Restablecer el paquete original de la historia de la migración. Migra el snapshot vinculado seleccionado para crear un Contexto fresco, luego escribe una solicitud contra ese snapshot. Por ejemplo, para la producción de un candidato histórico en el paquete restaurado:

```ts
const restored = await restoreDraftMigrationSource(archive, archiveLimits, baselineLimits);
const source = restored.output.copyBytes();
const fresh = await authorMigratedGenerationContext(source, baselineLimits, snapshotLimits, {
  sourceContextId: historicalOutputContextId,
  contextId: "fresh-output",
  maxDocumentBytes: 4096,
});
const issued = await authorMigratedGenerationRequest(
  source, baselineLimits, fresh.migration.output.copyBytes(), snapshotLimits,
  fresh.context.copyBytes(), 4096,
  { candidateId: historicalCandidateId, contextRole: "output", snapshotLimits },
  { id: "fresh-request", trackId, startTick, durationTicks, instruction },
);
```

Ofrece un trayecto y una gama desde la nueva imagen de fotos migratorias. El SDK devuelve la nueva solicitud y su linealidad histórica explícita. El ejemplo fijo 12 verifica la nueva identidad de Contexto y verifica que reutiliza el ID de solicitud histórico se rechaza en TypeScript.

Después de extraer la base fija y construir el SDK TypeScript, ejecutar el [Exemplos de historia-a-candidato](../../../../examples/sdk/generation_from_history.mjs) con `node examples/sdk/generation_from_history.mjs`. Verifica el archivo restaurado y solicita la vinculación, presenta una edición determinista de una nota a la API de autorización del candidato, y imprime las identidades de artefact y el camino de informe de la expresión archivada. El candidato permanece disponible para una decisión de adopción explícita por parte del anfitrión.

Un argumento opcional selecciona un punto de entrada de SDK instalado. El checker de distribución offline utiliza este argumento para ejecutar el mismo ejemplo contra el archivo npm fresco instalado y almacena su salida en `verification.json`.

Direct Clip velocity escribe que cambia un valor rechaza una extensión de núcleo actualizada documentada con `SDK.UNSUPPORTED_FORMAT`. El error indica la extensión del nombre. El mismo cheque se aplica cuando un escritor de paquete delega al escritor de clip directo. Para las actualizaciones objeto-coped, se apoya una escritura cuando cada referencia se resuelve únicamente a una nota no afectada, Clip o Track. Las notas cambiadas y su contenido en Clip y Track desencadenan el mismo diagnóstico de revisión, como hacen las referencias no resueltas o no apoyadas. El confinado escritor de notas Core 5.4 utiliza el mismo cheque para cada nota de fuente que se divide, incluyendo la nota cuyo ID es reutilizado por el primer fragmento.

<a id="extract-baseline-companions-for-migration-review"></a>
## Extracto de compañeros de base para la revisión de la migración

Uso `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)` o `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` para recuperar los miembros exactos marcados para la revisión de Producción o compañero por el prefixo de migración de la base, incluidos los suplementos no apoyados, los documentos opacos requeridos, y un puntual marcado con `vocal-references-unverified`. El resultado incluye el ZIP original y su identidad, los bytes exactos y la identidad de cada bloqueador y miembro, y la longitud total del miembro extraído. El límite de extracción es independiente de los límites de inspección ZIP. Un límite superado aumenta `SDK.RESOURCE_LIMIT`. La decisión de revisión de pruebas permanece disponible a través de la API de pruebas existente. El planificador de migración y el autor aceptan archiveOptionalSupplementPath (TypeScript) o archive_optional_supplement_path (Python) para mantener explícitamente un suplemento opcional en la historia ZIP de la fuente exacta. Los suplementos necesarios son inelegibles.
El candidato de la OSTFP es el lector. `inspectNativeOstfpCandidate` / `inspect_native_ostfp_candidate`y Core 6.0.0, Manifest 2.0.0 y la versión candidata de Production, Expression y DSP están sujetos a complementos arbitrarios que coinciden con los límites de ZIP y de la historia de los activos existentes. Los ingresos ZIP y los trabajos originales de los miembros se pueden ver en los resultados del examen.
El cambio de candidato. `migrateDraftOstfpToCandidate` / `migrate_draft_ostfp_to_candidate`y El proyecto correspondiente recibe los límites de OSTFP y ZIP y devolve el original, la salida del candidato, ambos identificadores y los resultados de la prueba del candidato Reader. El rango de respuesta se refiere a Production, Expression, DSP y complementos arbitrarios. Conserva el render. `reissueAudioRenders: true` / `reissue_audio_renders=True` De hecho, el ZIP original se retoma como fuente de almacenamiento.
Para comprobar la redistribución de Render. `verifyCandidateAudioRenderMigration` / `verify_candidate_audio_render_migration` Candidato ZIP, el límite superior exterior, el ID de la historia del proyecto, el límite superior interior. Reconvertir el proyecto elegido y combinar la longitud con SHA-256 de todo el ZIP candidato. Las fuentes de salida, incluidas la reembalación y la posterior edición, no están totalmente coherentes.
El lector de OSTFP y la API de transición. `OSTF-Prepared-Distributed-Session` 0.1.0 Tratar de los snapshots preparados. En el momento de la transición, unir el ID de documento de planificación, Visit, Score y el ID modificado para actualizar al identificador de bit del candidato Score.
La API de transición del candidato OSTFP muestra la prueba de la integración de la generación y la reproductividad `OSTF-Package-Evidence` Vuelve a emitirla como 0.1.0. Conserva el ZIP original en el historial y vincula la nueva evidencia al Manifest candidato tras excluir sus descriptores de evidencia. La afirmación de reproducibilidad `unknown` Se hará.
El candidato de la Cuerra es el único. `setCandidateCoreSubtitle(source, expectedIdentity, subtitle, maxByteLength)` / `set_candidate_core_subtitle(source, expected_identity, subtitle, max_byte_length)` Se puede añadir y reemplazar.`null` /`None` Eliminar los subtipos existentes. Se ajusta la longitud del SHA-256 de entrada antes del tratamiento.

El título de la lista de los candidatos es `replaceCandidateCoreTitle(source, expectedIdentity, title, maxByteLength)` / `replace_candidate_core_title(source, expected_identity, title, max_byte_length)`y Examinar claramente la versión de Core del candidato y si la longitud corresponde a la SHA-256 del antiguo trabajo. `/song/title` Sólo cambiamos el valor. En el mismo título de la misma obra, se devuelve el trabajo anterior y otra revisión. `SDK.STALE_ARTIFACT` y se rechaza.

Cambios en el título de la OSTF. `replaceCandidateScoreTitle(source, limits, title)` / `replace_candidate_score_title(source, limits, title)` Utilice el . El ZIP de los candidatos originales, reabastecidos y el pasaporte de miembro reembolsado. Actualizar el SHA-256 de los documentos de puntuación y dependencia para mantener el historial del activo en un tiempo completo. Esta edición para los candidatos, incluidas las pruebas de entrada, las sesiones preparadas y el Render de almacenamiento, no se responde.
El nuevo ZIP de la OSTFP. `restoreCandidateMigrationSource(source, limits, historyLimits)` / `restore_candidate_migration_source(source, limits, history_limits)`y Verificar los trasladores declarados en un ZIP superior independiente y devolver el bit completo, el identificador y el ID de la historia del ZIP anterior.

5.4 Proyectos de la Cuerre. `projectCandidateCoreToBaseline(source, maxByteLength)` / `project_candidate_core_to_baseline(source, max_byte_length)`y Si se encuentra en el rango de respuesta de 5.4 fijo y se puede convertir de nuevo en candidato a través del proyecto para reproducir completamente el original, la salida de 5.4 y el identificador original se devolverán. CLI es `ostf-convert project-candidate-core CANDIDATE.ostf OUTPUT`。
El candidato de la OFP. `setCandidateScoreSubtitle(source, limits, subtitle)` / `set_candidate_score_subtitle(source, limits, subtitle)` Se añade y se sustituye.`null` /`None` Dice la eliminación. Aplicar las condiciones de retención de los documentos de la misma dependencia que la edición del nombre de la canción y el patrimonio histórico.

Las ediciones del título y del subtítulo conservan la escritura JSON original fuera de los campos modificados del manifiesto. Por ejemplo, al actualizar los SHA-256, los decimales de los metadatos se conservan sin redondeo.

Si se especifica el mismo nombre de la canción y el título secundario que se ha guardado, vuelve el ZIP original después del examen.`rebound` Dejarlo vacío. Si no existe un subtitulo, el único OSTF/Candidato OSTFP debe ser eliminado. `SDK.UNSUPPORTED_FORMAT` devolverlo .

OSTF único y OSTFP candidato, y si hay una extensión de core que depende de todo el documento en vigor, cambiar los valores de la canción y subtitulo. `SDK.UNSUPPORTED_FORMAT` y se rechaza.

Al cambiar el título secundario con una de las candidaturas que tienen la prueba incorporada, la sesión distribuida preparada o uno de los Render de Modelo de audio guardado,`SDK.UNSUPPORTED_FORMAT` devolverlo . El convertidor no crea archivos en este caso y mantiene las entradas y los vínculos existentes.

5.4 Proyectos de la OSTFP total. `projectCandidateOstfpToBaseline(source, limits)` / `project_candidate_ostfp_to_baseline(source, limits)`y Convertir Production, Expression y DSP compatibles con el actual Score en una versión fija de 5.4 y la vinculación para mantener el activo en un bit completo. Si hay una referencia de activo en Score, el candidato resolverá la vinculación local dentro de la OSTFP y también se ajusta a SHA-256 declarado por Score. Devuelve el ID de la historia perdida y el original del candidato, incluido el historial. La evidencia incorporada. `maxArchivedEvidenceBytes` / `max_archived_evidence_bytes` En caso de que se especifique, en el límite superior 5.4 se devuelve la información original y identificación a diferencia de la salida. Preparación de la sesión. `preparedSession` / `prepared_session` Si se especifica la lista de participantes y el límite superior de los documentos, proyectar a 0.7. El Render de almacenamiento se proyecta cuando el candidato puede reproducir completamente el ZIP de la historia del proyecto compartido. 5.4 Render ID y pin de puntuación de la parte actualización, y el sonido de almacenamiento se mantiene en un bit completo.

El proyecto de migración de OSTFP al candidato 6.0 resolve los recursos fundamentales a través de los vínculos Manifest explícitos del paquete inspeccionado al verificar el Punto. La migración de un núcleo estándar sigue requiriendo un puntuación de contenido propio para esta conversión.


<a id="保存済みaudio-compの選択"></a>
### Selección de Audio Comp.

Candidato a la OSTF. `writeCandidateAudioCompSelection(source, expected, limits, groupId, compId)` y `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id)` Actualizar el archivo. `ByteSequence` y devolverlo. Objetivo, edición y límite de la dependencia [Reglas de conservación](../spec/6.0/PACKAGE_READER_BOUNDARIES.md#候補ostfpの保存済みaudio-compを選択する) Ver el .

Por ejemplo, mantener un candidato confirmado OSTFP. `project` Desde el grupo `group` Desactivar la elección. No se cambiará el archivo original hasta que se salve los resultados.

```ts
const updated = await writeCandidateAudioCompSelection(
  project.original.copyBytes(), await project.original.identify(), limits, "group", null,
);
```

Antes de guardar `inspectCandidateAudioCompSelection(source, limits, groupId, compId)` O el
`inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)` Al llamar, se puede obtener el identificador de ZIP original, el pasaporte de producción, el ID de comp actual y las referencias de rendimiento afectadas. Cada referencia incluye Render ID, Region ID y JSON Pointer. La inscripción debe tener una lista de referencias Render vacía y la bandera de las revistas individuales sobre los Manifest y los documentos anexos es falsa. La identificación ZIP que recibe está escrita. `expected` Puedes entregarlo a ellos.

Si se desactivan los Render de almacenamiento afectados, en TypeScript, el argumento 6 `{ renderIds: ["saved-render"], historyId: "comp-review" }`En Python. `retire_render_ids=("saved-render",), retirement_history_id="comp-review"` que se designan. Se especifican todos los ID de rendimiento que se reportan en el examen una vez por una. Mantener el ZIP y el activo de voz. Limitación de la salida.[Procedimiento de jubilación](../spec/6.0/PACKAGE_READER_BOUNDARIES.md#影響を受ける保存renderの明示的な退役)Ver el .

OSTFP 1.4.0/Core 5.4.0 para `writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)` O el `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)` Se usa. El valor de retorno es de la misma versión de OSTFP. `ByteSequence`y Si incluye un modelo de audio, el I/O se combina con la versión fija de Validator. Los cambios que afectan al Render de almacenamiento y la retirada del Render están fuera del alcance de esta API.

Para realizar una prueba previa a la versión fija,`inspectOstfpAudioCompSelection(source, limits, groupId, compId)` O el `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)` Se usa. Las referencias Render devueltas y los antiguos identificadores ZIP corresponden a las opiniones escritas de la versión fija. Al igual que la versión candidata, este test no cambia el paquete almacenado.

<a id="identify-a-recording-chosen-by-the-user"></a>
## Identificar una grabación elegida por el usuario

`auto info = ostf::inspectSuppliedCoreResource(score, resourceId, supplied);`

`let info = inspect_supplied_core_resource(&score, resource_id, &supplied)?;`

Pasa dos instantáneas ByteSequence con límites de bytes independientes y el ID exacto del recurso. El llamador conserva ambas. El resultado identifica la canción y el archivo por longitud y SHA-256 (32 bytes cada uno), e incluye el ID, el tipo, el URI literal y el resumen opcional. Un ID ausente da SDK.UNRESOLVED_RESOURCE, una declaración incorrecta o duplicada da SDK.INVALID_STRUCTURE y una discrepancia de resumen da SDK.STALE_ARTIFACT.

C++ devuelve las longitudes y los resúmenes hexadecimales en minúscula en dos valores ArtifactIdentity. Un resumen ausente se representa con std::nullopt. Captura cada entrada con su propio límite antes de llamar a la operación.

[C++](cpp/README.md) · [check_recording.cpp](../../../../examples/sdk/check_recording.cpp) · [Rust](rust/README.md) · [check_recording.rs](../../../../sdk/rust/examples/check_recording.rs)

<a id="replace-saved-vst3-or-clap-state"></a>

<a id="replace-saved-plug-in-state"></a>
## Reemplazar el estado guardado del plug-in

Stable OSTFP contrato de almacenamiento estatal para TipoScript, JavaScript y Python. Un host puede establecer los bytes de una edición predefinida, reabrir al candidato y retener el archivo anterior para Undo. La aplicación y reproducción del estado nativo tienen sus propios cheques. [SDK alcance](../../../../sdk/SCOPE.json)

`replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)` devuelve `Promise<ByteSequence>`. En Python, `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)` devuelve `ByteSequence`. Pasa la identidad exacta del ZIP base, los ID guardados de canal y dispositivo, el formato `vst3`, `clap` o `au`, el ID exacto guardado del plug-in y los bytes no vacíos del estado nativo capturado por el host.

El escritor prepara un OSTFP 2.0.0 con un solo documento Production. El dispositivo requiere un vínculo local exclusivo `pluginState` con hash y longitud declarados. Actualiza el miembro de estado, ambas declaraciones de hash y longitud, y el hash de Production en el Manifest. Reabre el resultado. Conserva los bytes de los demás miembros y los descriptores de vínculos. Un estado idéntico devuelve el ZIP original.

Si el ZIP de origen ha cambiado, se devuelve `SDK.STALE_ARTIFACT`. Un ID de plug-in diferente o rendimientos del estado vacío `SDK.INVALID_ARGUMENT`. Un dispositivo perdido o rendimientos de unión estatal `SDK.UNRESOLVED_RESOURCE`. Estado compartido, otras dependencias asociadas, historia, activos externos o dependencias de producción opaca requieren revisión y rendimiento separados `SDK.UNSUPPORTED_FORMAT`. El anfitrión autoriza la escritura, captura el estado nativo, y posee el compromiso y Deshacer. [Replay de archivos y ejemplo de referencia nativo](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

Los datos de Production guardados de un dispositivo AAX existente pueden leerse. Su declaración de formato y los bytes de estado vinculados se conservan al editar otro dispositivo compatible del mismo paquete. La sustitución de estado AAX mediante esta API devuelve SDK.INVALID_ARGUMENT. [Prueba de conservación](../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

<a id="assess-native-restore"></a>

<a id="assess-native-restoration-before-applying-state"></a>
## Evaluar la restauración nativa antes de aplicar el estado

La API de Plugin estable `assessOstfpNativeRestore(project, request)` y `assess_ostfp_native_restore(project, request)` permite que un DAW muestre por qué un instrumento guardado no puede ser restaurado o lo que el anfitrión necesita para comprobar a continuación. Pase un OSTFP inspeccionado y una solicitud con `expectedArchiveSha256`, `channelId`, `deviceId` y el observado `renderer`. Un escaneo completado sin ningún partido utiliza explícitamente `null` o Python `None`.

- `blocked` reporta un archivo, dispositivo, renderizador o cheque de estado que falló, con una razón y un hallazgo que contiene `code`, `pointer`, `targetId` y `cause`.
- `requires-check` pide al anfitrión que aplique y verifique el estado nativo, o que revise la versión del renderizador primero si la versión declarada difiere o está desaparecida. El resultado lleva la identidad de archivo y cualquier renderizador verificado y salva las identidades estatales.
- Una solicitud malformada aumenta `SDK.INVALID_ARGUMENT`. Se rechaza un archivo básico antes de devolver metadatos de estado salvado.

El host suministra la observación del renderizador y verifica la restauración aplicando el estado y comprobando el readback o la reproducción. [Alcance de compatibilidad](../../../../sdk/SCOPE.json) · [Repetición independiente](../../../../examples/sdk/check-native-restore-preflight.py)

<a id="read-saved-sidechain-controls"></a>
## Leer los controles guardados de una cadena lateral

Uso `project.inspectProductionSidechain(connectionId)` o, en Python, `project.inspect_production_sidechain(connection_id)` para obtener un `OstfpProductionSidechain`. El resultado inmutable indica el canal de origen, su anchura, ganancia, panorama y silencio guardados, el canal, el dispositivo y el puerto de destino, y la ganancia, la toma, el seguimiento de silencio y el indicador de activación de la conexión.

Para completar el panel de cadena lateral de un dispositivo, llama a `project.inspectProductionSidechains(deviceId)` o, en Python, `project.inspect_production_sidechains(device_id)`. La lista inmutable sigue el orden del documento Production e incluye las conexiones desactivadas. Un dispositivo conocido sin conexiones guardadas devuelve una lista o tupla vacía. Un ID no válido devuelve `SDK.INVALID_ARGUMENT`. Un dispositivo desconocido o un enrutamiento de Production sin resolver devuelve `SDK.UNRESOLVED_RESOURCE`. Cada conexión se comprueba con las mismas reglas que en la lectura individual.

Usa la ganancia y el panorama guardados de origen al preparar la señal del detector posterior al fader. Lee el campo de TypeScript `sourcePan` o el campo de Python `source_pan`. El panorama guardado va de −1 a +1. Si la fuente no declara panorama, TypeScript omite el campo y Python devuelve `None`. Ambas tomas siguen a la cadena de dispositivos de la fuente. Solo la toma posterior al fader incorpora la ganancia y el panorama del canal según la ley del anfitrión. El anfitrión evalúa por separado la automatización y comprueba el puerto nativo en uso. Un ID no válido produce `SDK.INVALID_ARGUMENT`. Una ruta sin resolver o cíclica produce `SDK.UNRESOLVED_RESOURCE`. El lector devuelve `SDK.INVALID_STRUCTURE` si los controles guardados no son válidos. [Prueba del anfitrión de referencia](../../../../tools/check_production_wave_binding.py)

<a id="read-a-saved-native-audio-region-placement"></a>
## Leer la posición guardada de una región de audio nativa

Llamada `project.inspectNativeAudioRegionPlacement(regionId, maxChecks)` o, en Python, `project.inspect_native_audio_region_placement(region_id, max_checks)` para obtener un `OstfpNativeAudioRegionPlacement`. Identifica el canal propietario, el documento Production, el recurso de audio vinculado, su frecuencia de muestreo declarada y el desplazamiento y número de tramas de origen. El inicio y el final exclusivo usan el reloj del Score de origen a esa frecuencia. Cada extremo incluye su tick de origen, el numerador y denominador exactos como cadenas y el índice de muestra redondeado al par más cercano.

Por ejemplo, un anfitrión puede colocar una región del detector que empieza en el tick 33 de un Score a 128 BPM y 960 PPQ. A 48 kHz el inicio exacto es 12375/16 tramas. Puede usar la fracción para posicionar su interpolador y la ruta del documento y el ID del origen para resolver los bytes de audio. La consulta lee las posiciones guardadas de regiones nativas, incluso silenciadas. El anfitrión aplica la selección efectiva, el silencio y los fundidos.

El presupuesto cubre la búsqueda de la región y la integración del tempo. Un argumento no válido devuelve `SDK.INVALID_ARGUMENT`, si falta la región o el origen de audio vinculado se devuelve `SDK.UNRESOLVED_RESOURCE`, y una región con ajuste de duración devuelve `SDK.UNSUPPORTED_FORMAT`. Los tiempos, los metadatos de frecuencia o el intervalo de recorte no válidos devuelven `SDK.INVALID_STRUCTURE`. Al alcanzar el límite de trabajo o precisión, devuelve `SDK.RESOURCE_LIMIT`.

Uso `project.inspectNativeAudioRegionPlacements(regionIds, maxChecks)` o, en Python, `project.inspect_native_audio_region_placements(region_ids, max_checks)` para programar varias regiones nativas. El resultado inmutable respeta el orden solicitado, incluidos los ID repetidos. El SDK busca las regiones en una pasada e integra una vez cada extremo distinto por frecuencia de muestreo con un presupuesto compartido. Una entrada vacía devuelve un resultado vacío. Una región sin resolver o sin compatibilidad hace fallar toda la petición.

Uso `project.inspectNativeAudioRegionFrames(regionId, sourceTicks, maxChecks)` o `project.inspect_native_audio_region_frames(region_id, source_ticks, max_checks)` para localizar el cuadro exacto dentro de un recorte nativo vinculado. Pase ticks enteros, pares racionales o las fracciones exactas devueltas por la consulta de cuadros de salida del Plan. Los resultados respetan el orden y conservan los duplicados. El reloj parte del desplazamiento guardado e integra el mapa de tempo de la partitura a la frecuencia del recurso. Una posición fuera del intervalo semiabierto de la región o en el final del recorte o después devuelve `null` en JavaScript o `None` en Python. El anfitrión sigue aplicando la selección de reproducción, los fundidos, la ganancia y el remuestreo.

En el ejemplo de referencia, el cuadro de salida 79 del Plan a 48 kHz corresponde al cuadro 143483/2560 de un recorte nativo a 44,1 kHz. El cuadro de salida 31 queda fuera de ese recorte. La Visit repetida vuelve a leer desde su Source Tick original. Ambas API limitan cada parte de la fracción exacta a 4096 bits y aplican el presupuesto indicado a la búsqueda de la región, las consultas y la integración del tempo.

Para un bloque de búsqueda o renderizado, pase sus índices absolutos de salida a la consulta del Plan y use los Source Ticks devueltos en la consulta del recorte nativo. La referencia PCM16 lee la muestra de origen anterior en cada posición fraccionaria y escribe silencio para las posiciones vacías. Los bloques solicitados fuera de orden reproducen las mismas muestras que los tramos correspondientes de la lectura continua. [Comparación PCM ejecutable](../../../../tools/check_production_wave_binding.py)

<a id="read-the-source-frame-of-a-fit-audio-region"></a>
## Leer el fotograma de origen de una región de audio fit

Uso `project.inspectFitAudioRegionFrame(regionId, sourceTick, maxChecks)` o `project.inspect_fit_audio_region_frame(region_id, source_tick, max_checks)` para colocar el cursor de una forma de onda o el remuestreador de una región fit guardada. Pase un Source Tick entero del intervalo que excluye el final de la región. Para un recorte de 62 fotogramas a partir del fotograma 5 que abarca 3 Ticks, un Tick después del inicio corresponde a 77/3.

El tipo inmutable `OstfpFitAudioRegionFrame` devuelve los ID de región y canal, la ruta del documento Production, el ID del recurso enlazado, el Source Tick consultado y el numerador y denominador reducidos como cadenas decimales. También muestra el `pitchPolicy` como `followRate` o `preserve`. El host elige el muestreo y el procesamiento de tono. La consulta conserva los bytes del paquete.

```ts
const phase = project.inspectFitAudioRegionFrame("take-region", 2, 64);
console.log(phase.sourceFrame.numerator, phase.sourceFrame.denominator);
```

```python
phase = project.inspect_fit_audio_region_frame("take-region", 2, 64)
print(phase.source_frame.numerator, phase.source_frame.denominator)
```

El límite de comprobación acota la búsqueda de la región. Los argumentos inválidos y los Ticks fuera del intervalo devuelven `SDK.INVALID_ARGUMENT`. Las regiones ausentes o los medios sin enlace devuelven `SDK.UNRESOLVED_RESOURCE`. Una región nativa devuelve `SDK.UNSUPPORTED_FORMAT`. Una temporización o política de tono inválida, o un recorte que supera el recurso, devuelve `SDK.INVALID_MANIFEST`. Al agotar el límite de búsqueda se devuelve `SDK.RESOURCE_LIMIT`. [Prueba de referencia ejecutable](../../../../tools/check_production_wave_binding.py)

<a id="map-several-fit-playback-positions-in-one-lookup"></a>
### Convertir varias posiciones de reproducción fit con una sola búsqueda

Llamada `project.inspectFitAudioRegionFrames(regionId, sourceTicks, maxChecks)` o `project.inspect_fit_audio_region_frames(region_id, source_ticks, max_checks)`. Cada Source Tick puede ser un entero seguro no negativo, un par de enteros seguros o la fracción exacta devuelta por la consulta de cuadros de salida del Plan. En el mismo recorte, las posiciones 3/2, 2 y 3/2 devuelven los cuadros de origen 46/3, 77/3 y 46/3 en ese orden.

Pasar `point.sourceTick` en JavaScript o `point.source_tick` en Python directamente a la consulta por lotes de la región fit. La fracción exacta usa cadenas decimales ASCII canónicas para un numerador no negativo y un denominador positivo. Cada parte admite hasta 4096 bits. Una entrada no válida devuelve `SDK.INVALID_ARGUMENT`. Una fracción reducida de cuadros que supera esa precisión devuelve `SDK.RESOURCE_LIMIT`.

```ts
const frames = project.inspectFitAudioRegionFrames("take-region", [[3, 2], 2, [3, 2]], 64);
```

```python
frames = project.inspect_fit_audio_region_frames("take-region", [(3, 2), 2, (3, 2)], 64)
```

El resultado inmutable contiene cadenas con el numerador y denominador reducidos de cada posición. El límite común cuenta las regiones examinadas y las posiciones solicitadas. Una solicitud vacía devuelve un resultado vacío. Un par inválido o cualquier posición fuera de la región hace fallar toda la solicitud. Use la consulta de una posición cuando también necesite la política de tono guardada y los identificadores de origen.

<a id="map-plan-output-frames-to-source-positions"></a>
## Asignar fotogramas de salida del Plan a posiciones de origen

Uso `project.inspectPlanSourceTicks(planId, outputFrames, sampleRateHz, maxChecks)` o `project.inspect_plan_source_ticks(plan_id, output_frames, sample_rate_hz, max_checks)`. Pase índices de fotograma enteros seguros desde cero, medidos desde el inicio de un Performance Plan finito ordenado. El SDK sigue los ordinales de Visit y el orden de los segmentos de origen e integra el mapa de tempo guardado a la frecuencia elegida. Los límites exactos pertenecen al segmento siguiente. El final del Plan queda excluido.

Cada resultado inmutable `OstfpPlanSourceTick` indica el fotograma de salida, el ID de Visit, el índice de segmento desde cero y el Source Tick original como numerador y denominador reducidos en cadenas. El resultado conserva el orden y los duplicados. Las duraciones de las Visit se acumulan sin redondear entre segmentos. Use las fracciones para ubicar una región fit o evaluar la automatización en el host.

```ts
const positions = project.inspectPlanSourceTicks("fade-plan", [24, 55], 48_000, 128);
```

```python
positions = project.inspect_plan_source_ticks("fade-plan", [24, 55], 48_000, 128)
```

En la prueba, esos fotogramas corresponden a Source Ticks 1009/500 en la primera Visit y 1/75 en su repetición. Los argumentos inválidos y los fotogramas fuera del intervalo devuelven `SDK.INVALID_ARGUMENT`. Los planes finitos y mapas de tempo ausentes o inválidos devuelven `SDK.INVALID_STRUCTURE`. Superar los límites de trabajo o precisión devuelve `SDK.RESOURCE_LIMIT`. Una lista de fotogramas vacía devuelve un resultado vacío. [Prueba de referencia ejecutable](../../../../tools/check_production_wave_binding.py)

La consulta temporal funciona en un OSTFP que solo contiene la partitura. Lee el valor decimal exacto de BPM guardado en el Score. El ordinal de Visit determina el orden de reproducción aunque el arreglo JSON se guarde en otro orden.

<a id="check-a-saved-sidechain-against-a-live-native-input"></a>
## Comprobar una cadena lateral guardada frente a una entrada nativa activa

Llamada `project.inspectNativeSidechainBinding(connectionId, port)` o, en Python, `project.inspect_native_sidechain_binding(connection_id, port)`. Pase un `OstfpNativeSidechainPort` creado a partir de una entrada de cadena lateral que el anfitrión observó en el dispositivo cargado. Incluya el ID del dispositivo del proyecto, el formato nativo, el ID del plug-in, el ID del puerto y el número entero positivo de canales. El anfitrión proporciona el identificador guardado que corresponde al puerto observado y lo vuelve a comprobar al cambiar el dispositivo o la configuración de los buses. Compare los identificadores exactos. El nombre visible no determina la identidad del puerto.

El resultado es `matched`, `disabled`, `device-mismatch`, `port-mismatch` o `width-mismatch`. La comparación comprueba el procesador nativo guardado y la identidad del plug-in, luego el ID del puerto y el número de canales de origen, y al final el indicador de conexión activa. Una entrada inválida produce `SDK.INVALID_ARGUMENT`. Una conexión ausente para ese dispositivo, un enrutamiento de Production no disponible o un ciclo producen `SDK.UNRESOLVED_RESOURCE`. El SDK compara los metadatos suministrados. El anfitrión sigue a cargo del descubrimiento y la activación de puertos, la conversión de audio y el procesamiento.

Las pruebas de referencia usan entradas reales de CLAP, VST3 y AUv3. El adaptador del anfitrión proporciona la asignación de puertos en cada caso. [Reproducción CLAP](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor) · [Reproducción VST3](../examples/sdk/tools-editing/README.md#check-a-live-vst3-auxiliary-input) · [Reproducción AUv3](../examples/sdk/tools-editing/README.md#check-an-au-auxiliary-input)

<a id="edit-a-saved-sidechain-connection-gain"></a>
## Editar la ganancia guardada de una conexión de cadena lateral

`replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)` devuelve `Promise<ByteSequence>`. En Python, `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)` devuelve `ByteSequence`. Proporcione la identidad exacta del ZIP de origen, los valores guardados de `sidechainConnections[].id` y `targetDeviceId`, y una ganancia finita entre −120 y +24 dB, ambos incluidos.

Por ejemplo, reducir unos 6.02 dB la señal que llega al detector de un compresor reduce su amplitud a la mitad. La función prepara una actualización de `gainDb` y del hash de Production en Manifest y vuelve a abrir el resultado. Se conservan la activación de la conexión, su punto de toma y el estado del dispositivo, así como los bytes de todos los demás miembros. Si el valor coincide con el guardado, se devuelve el ZIP original. El anfitrión se encarga de guardar y deshacer. [Reproducción de referencia](portable-dsp/README.md#try-the-optional-clap-sidechain-compressor)

Si el ZIP de origen ha cambiado, se devuelve `SDK.STALE_ARTIFACT`. Una ganancia no válida o un destino distinto producen `SDK.INVALID_ARGUMENT`. Una conexión ausente o ambigua, el enrutamiento sin resolver o un ciclo producen `SDK.UNRESOLVED_RESOURCE`. Esta función admite un único documento Production adjunto en OSTFP 2.0.0. Otros documentos adjuntos, el historial, los recursos externos, Audio Model o las extensiones opacas del anfitrión producen `SDK.UNSUPPORTED_FORMAT`.

Una ganancia no válida en la conexión guardada seleccionada produce `SDK.INVALID_STRUCTURE`.

<a id="bind-the-original-production-wav"></a>
## Vincular el WAV original de Production

TypeScript y JavaScript usan `bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav)` y reciben `Promise<ByteSequence>`. Python usa `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav)` y recibe `ByteSequence`. Pasa la identidad del ZIP revisado, el ID guardado del recurso Production, un nuevo ID y ruta de miembro de Manifest y los bytes PCM WAVE originales.

El escritor comprueba el SHA-256 y la longitud, frecuencia de muestreo y recuentos de tramas y canales guardados. Añade el WAV y su vínculo al Manifest de un OSTFP 2.0.0 con Production y, opcionalmente, Musical Expression y Portable DSP. Los miembros y vínculos existentes conservan sus bytes originales. El anfitrión controla la vista previa, el guardado condicional y Deshacer.

Para un documento OSTF Package Evidence, pasa al final un `ProductionWaveEvidenceReview` como objeto en TypeScript o el argumento de palabra clave de Python `review=ProductionWaveEvidenceReview(...)`. Indica un ID y una ruta nuevos para el historial, un ID nuevo por cada rol de evidencia y un límite de bytes por documento. El candidato conserva el archivo previo exacto en el historial y reemite solo las declaraciones de evidencia del paquete. La afirmación de reproducibilidad queda como desconocida. Los resultados de generación y las afirmaciones de reproducción observada quedan fuera de esta operación. Sin revisión se rechaza la evidencia activa.

El ejemplo guarda el OSTFP enlazado y recupera la instantánea anterior a la edición en rutas separadas. Usa un archivo de revisión cuyo `historyId` Es `before-bind`, ejecuta estos comandos desde la raíz del repositorio después de compilar el SDK de TypeScript. Usa un WAV que coincida con los metadatos del recurso de Production.

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs original.ostfp bound.ostfp take pkg-take recordings/recovered.wav take.wav review.json
node examples/sdk/tools-editing/bind-production-wave.mjs --restore-history bound.ostfp restored.ostfp before-bind
```

Ambos comandos requieren una ruta de salida nueva. El archivo recuperado conserva los bytes originales del OSTFP. En un DAW, conecta la recuperación a la transacción existente de guardado y deshacer con control de revisión.

Si el archivo cambió, devuelve `SDK.STALE_ARTIFACT`. Si el recurso falta o ya está vinculado, devuelve `SDK.UNRESOLVED_RESOURCE`. Si el audio no coincide, el ID de recurso se repite o la ruta entra en conflicto, devuelve `SDK.INVALID_ARGUMENT`. Los errores de ruta y límites usan los diagnósticos ZIP existentes. [Ejemplo de referencia](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-a-native-audio-region-crop"></a>
## Preparar el recorte de una región de audio nativa

`stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review?)` devuelve `Promise<ByteSequence>`. En Python, `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, *, review=None)` devuelve `ByteSequence`. Usa la identidad del OSTFP revisado por el usuario. El inicio cuenta desde cero y la longitud es positiva, ambos en cuadros del WAV de origen. Los límites ZIP se aplican a la entrada y al candidato, y el límite de comprobaciones se aplica a cada inspección.

La operación gestiona un WAV PCM nativo enlazado en Production sin dispositivos. Actualiza las huellas de referencias a Production de Expression y Portable DSP cuando solo contienen recursos y listas vacías de vocabularios, pistas o grafos. El resto del contenido adjunto, grupos de tomas, Audio Model, automatización y extensiones requieren un contrato más amplio. Se conservan la ubicación temporal y los bytes WAV. Si el recorte no varía, devuelve los bytes originales. Para evidencia activa aplica la misma revisión que al enlazar el WAV. El archivo previo queda en el historial y la nueva evidencia describe el candidato.

El recorte, el desplazamiento y las ediciones de Comp por Visit conservan la representación decimal original de los metadatos del manifiesto ajenos a la edición al actualizar el SHA-256 de Production.

Una identidad obsoleta devuelve `SDK.STALE_ARTIFACT`. Si no se puede resolver la región o su enlace, devuelve `SDK.UNRESOLVED_RESOURCE`. Si el recorte es inválido o está fuera de rango, devuelve `SDK.INVALID_ARGUMENT`, las dependencias no admitidas devuelven `SDK.UNSUPPORTED_FORMAT`, y si se supera un límite, devuelve `SDK.RESOURCE_LIMIT`. El anfitrión puede volver a abrir el candidato para previsualizar su posición, guardarlo si coincide la revisión actual y vincular la acción de deshacer al cambio confirmado.

Ambos editores comparan el PCM WAV con el diseño de audio de Producción guardado antes de devolver a un candidato, incluso para un no-op. Un marco conflictivo cuenta o cuenta de canales declarados rendimientos `SDK.INVALID_STRUCTURE` con un puntero al campo de activos de producción. Un WAV a una tasa de muestra diferente utiliza el diagnóstico de formato no soportado existente. [Edición de contrato y repetición](AUDIO_CLIP_EDITING.ja.md)

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --crop bound.ostfp cropped.ostfp room-region 3 3 crop-review.json
```

[Ejemplo de referencia](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-a-native-audio-region-move"></a>
## Preparar un movimiento de región de audio nativa

`stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review?)` devuelve `Promise<ByteSequence>`. En Python, `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, *, review=None)` devuelve `ByteSequence`. Proporciona la identidad del OSTFP revisado y el nuevo Tick de origen no negativo. Se conservan la duración, el canal, la ventana de cuadros del origen y los bytes WAV. Se aplica la misma política de dependencias, revisión y límites que al preparar un recorte.

Un inicio negativo, no entero o inseguro, o un final fuera del rango seguro de Ticks de origen, devuelve `SDK.INVALID_ARGUMENT`. Mover a la posición actual devuelve los bytes originales. Vuelve a abrir el candidato para previsualizar su nueva posición en cuadros de muestra. El anfitrión confirma el guardado con la revisión inspeccionada y registra la acción de deshacer.

Las regiones de audio ordinarias pueden solaparse. Se conservan las duraciones de sus fundidos y las ventanas de origen. Un fundido guardado inválido devuelve `SDK.INVALID_STRUCTURE` con un puntero al campo pertinente. Los grupos de tomas quedan fuera de este ámbito de edición y el candidato no añade un fundido cruzado.

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --move bound.ostfp moved.ostfp room-region 240 move-review.json
```

[Ejemplo de referencia](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="stage-or-clear-an-audio-take-group-selection-for-one-visit"></a>
## Preparar o quitar la selección de un Audio Take Group para una Visit

`stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review?)` y `clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review?)` regreso `Promise<ByteSequence>`. En Python, `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, *, review=None)` y `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, *, review=None)` regreso `ByteSequence`.

Pase los bytes del OSTFP revisado y su identidad, el ID del Audio Take Group, el ID del Performance Plan finito y el ID de la Visit. El intervalo de Source Tick del grupo debe cruzarse con la Visit. Para seleccionar la salida materializada, indique un ID de Comp del mismo grupo. Para guardar silencio explícito, use `null` en JavaScript y `None` en Python. La API de eliminación quita la fila correspondiente para que la Visit use la selección guardada del grupo. Editar una Visit conserva las otras filas, la selección guardada del grupo, el Score y los WAV. Repetir el mismo valor explícito o quitar una selección ausente devuelve los bytes originales del archivo.

Cuando una anulación cambiada selecciona un comp audible, el SDK confirma que sus rodajas de salida en la visita seleccionada han resuelto los acoplamientos de audio. Esto también cubre la limpieza de una anulación para revelar el Comp. Un rendimiento de unión perdido `SDK.UNRESOLVED_RESOURCE` con el ID de activos en el mensaje y un puntero a la lista de salida de la Región de Comp. Una selección explícita de silencio puede ser escenificada mientras que otros medios de Comp están ausentes. Después de encuadernar el WAV correcto, reingrese con la nueva identidad de archivo. [Edición de contrato y repetición](TAKE_COMP_EDITING.ja.md)

Estos escritores admiten OSTFP con un documento Production Session y documentos adjuntos opcionales Portable DSP y Expression. Expression puede incluir pistas en Source Ticks con dimensiones básicas en línea y destino en la canción o pistas Core existentes. El SDK verifica su alcance y conserva los datos escritos. Portable DSP puede incluir ganancia, saturación por recorte duro o FIR de núcleo fijo con una entrada principal requerida y sin parámetros de grafo. Production puede dirigir grafos admitidos a efectos portátiles activos en ranuras con asignación única en un Audio Track. El estado de complementos nativos no está admitido. El SDK conserva el orden y el bypass de los dispositivos y verifica el enrutamiento y los recursos vinculados del núcleo sin ejecutar los grafos. Actualiza los hashes que fijan Production y los correspondientes del Manifest. Los documentos sin esa referencia y los recursos vinculados conservan los bytes originales. Las interpretaciones, los informes o los destinos de Production en Expression, los grafos o el enrutamiento DSP no admitidos, las funciones adjuntas no admitidas, Audio Model, otros tipos de automatización y las extensiones del anfitrión producen `SDK.UNSUPPORTED_FORMAT`. Una identidad de archivo obsoleta produce `SDK.STALE_ARTIFACT`. Un Comp desconocido, un grupo fuera de la Visit o una dependencia del núcleo DSP sin resolver produce `SDK.UNRESOLVED_RESOURCE`. Los argumentos o la estructura guardada no válidos producen `SDK.INVALID_ARGUMENT` o `SDK.INVALID_STRUCTURE`. Los límites ZIP se aplican a ambos archivos y `maxChecks` limita cada validación o consulta de Visit. Superar el límite produce `SDK.RESOURCE_LIMIT`. El candidato se puede previsualizar. La aplicación gestiona el guardado con control de revisión y la operación de deshacer.

La automatización escalonada y lineal de ganancia y paneo es compatible con la fuente del detector y con las pistas y buses de su ruta admitida. El editor conserva las líneas y cuenta cada línea y punto en el límite de comprobaciones. Cada posición de salida usa el Source Tick original. Los valores guardados rigen antes de los primeros puntos. Un valor mantenido refleja cambios escalonados en ticks omitidos. Los hosts interpolan las rampas continuas entre ticks enteros en el Source Tick fraccionario de cada fotograma. Los controles de los canales anteriores se aplican antes de la suma en el siguiente bus y llegan a ambas tomas del detector. Solo la toma posterior al fader incluye la ganancia y el paneo del propio bus detector. Se rechazan otros destinos de automatización.

El editor de Visit conserva la automatización escalonada de silencio en los buses de la ruta de detección compatible. En cada Source Tick, el silencio efectivo de un bus anterior condiciona sus salidas del mezclador. En el bus conectado a un puerto detector, el silencio efectivo corta la salida ordinaria y la señal de detección solo se corta cuando `followMute` es verdadero. Cada salto y repetición resuelve el silencio a partir del Source Tick original.

Por ejemplo, si dos pistas alimentan un bus anterior y una tercera pista alimenta directamente el bus detector, silenciar el bus anterior elimina las dos primeras pistas de la mezcla de detección. Con `followMute` desactivado, el detector sigue recibiendo la tercera pista aunque su propio bus esté silenciado. La [prueba de referencia ejecutable](../../../../tools/check_production_wave_binding.py) comprueba el resultado durante un salto de origen y una Visit repetida.

El silencio escalonado compatible también puede aplicarse a una pista de audio de origen en la ruta de detección. Cuando entra en vigor, la salida ordinaria y los envíos dejan de contribuir a la mezcla. Si la pista alimenta directamente un puerto detector, esa señal sigue la política de silencio de la conexión. El editor conserva la pista de automatización al borrar o cambiar una selección de Visit.

Un punto de silencio dentro de una Visit continua usa la misma consulta de Source Tick que la entrada del segmento. Los hosts de referencia aplican el valor escalonado nuevo en el primer fotograma de salida cuya posición de origen alcanza el punto. Al repetir, vuelven a usar la posición original aunque el comienzo caiga entre dos muestras de salida.

Se pueden conservar las pistas de ganancia y silencio de las regiones de audio nativas ordinarias con una fuente enlazada en las pistas que alimentan al detector. Se aplican dentro del intervalo que excluye el final de la región, antes de los efectos de canal y los controles del mezclador, incluso para una conexión directa al detector. La edición de Visit conserva la región, sus puntos de automatización y el audio original. Las salidas de Comp y las tomas candidatas no admiten automatización de región.

Con ganancia variable de región y un efecto FIR en el origen, evalúe la ganancia en el Source Tick de cada fotograma antes de alimentar el efecto. La automatización lineal interpola en decibelios antes de convertir a un multiplicador de amplitud. Los hosts de referencia comparan la entrada del detector al saltar y al repetir.

La edición de Visit también conserva la automatización de regiones ordinarias enlazadas en modo fit con la política de tono followRate. El host asigna linealmente el intervalo de Source Ticks que excluye el final a la ventana elegida de fotogramas de origen y aplica la ganancia de región en el mismo Source Tick. En la prueba, los hosts de referencia redondean hacia abajo los fotogramas fraccionarios. El formato deja el muestreo y remuestreo al host. Esta edición excluye el fit que conserva el tono.

Cuando las regiones ordinarias se superponen en una pista de origen del detector, aplique los controles de cada región a su propia señal antes de sumarlas y enviarlas a los efectos compartidos. Silenciar una región corta su nueva entrada. Los efectos del canal aún pueden devolver audio de entradas anteriores y las demás regiones siguen aportando.

Un grafo con un solo compresor puede alimentar un detector estéreo desde una cadena lateral mono mediante una matriz explícita de duplicación con ganancia unitaria. Un detector de la misma anchura se puede conectar directamente. Una pista de audio aislada sin entradas de mezcla ni detector puede alimentar cualquiera de las tomas. Sus ranuras admiten grafos habilitados de un solo nodo de ganancia fija, recorte duro o FIR de coeficientes fijos. Un bus detector mono o estéreo puede recibir dos o más rutas de pistas o buses mediante salidas principales o envíos habilitados en el estado guardado o por automatización. Cada bus anterior también recibe dos o más rutas. Las entradas del mezclador pueden conectar fuentes mono o estéreo a buses mono o estéreo. Las pistas de origen carecen de entradas de mezcla o detector. Esta ruta excluye la realimentación y las cadenas laterales entrantes. Sus canales admiten efectos compatibles en serie dentro del límite de comprobaciones. Cada bus procesa sus efectos tras sumar las entradas. Un bus anterior envía la señal posterior al fader por su salida. El editor preserva el orden, bypass, conexión, toma y política de silencio. Ambas tomas del detector siguen a los efectos. La toma posterior incluye además el fader y paneo del canal detector. Una ruta no admitida devuelve `SDK.UNSUPPORTED_FORMAT`. Un detector obligatorio sin conexión habilitada devuelve `SDK.UNRESOLVED_RESOURCE`. Los hosts de referencia componen el PCM del detector a partir de la Visit seleccionada y lo pasan al renderizador en serie. [Prueba de referencia ejecutable](../../../../tools/check_production_wave_binding.py)

En las rutas de mezclador con distinto número de canales, el editor conserva los canales, la ganancia y la intención de paneo. El host aplica su asignación, mezcla descendente y ley de paneo e informa de incompatibilidades. Production Session §22.3 deja la ley de paneo al host. La conexión directa al detector requiere el mismo número de canales que la entrada del grafo. [Especificación heredada](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)

Si un envío se activa en el mismo Source Tick en que se silencia el canal de origen, ambos controles se aplican. El envío no aporta señal al detector hasta que se levanta el silencio. Las demás rutas al bus detector siguen aportando señal.

Un envío deriva la señal de la toma guardada antes o después del fader, aplica su propia ganancia y mantiene separada la salida principal. Silenciar su fuente o deshabilitarlo quita su contribución. Para los envíos a la ruta de origen del detector, el editor conserva la ganancia escalonada y lineal y la activación escalonada. La reproducción usa los Source Ticks originales. Un envío que se guarda deshabilitado pero puede activarse cuenta como dependencia y se comprueba antes de preparar la edición. Los que siguen deshabilitados se conservan y no cuentan como entradas.

Los coeficientes FIR cuentan para el límite de verificación de dependencias de la Visit. La fuente del detector acepta coeficientes en línea, coeficientes binary64 little-endian en un recurso enlazado por el Manifest o una ventana explícita de un WAV Production enlazado. El grafo que usa WAV debe fijar la Production Session por su huella. La frecuencia, el mapeo de canales y la ventana de cuadros deben coincidir con el recurso guardado y la cabecera WAV. Un enlace ausente produce `SDK.UNRESOLVED_RESOURCE`. Un tamaño en bytes incompatible con el número de coeficientes declarado, una ventana WAV incoherente o un coeficiente no finito produce `SDK.INVALID_STRUCTURE`. Los anfitriones de referencia conservan el estado FIR entre cuadros de salida adyacentes de una sola llamada, incluso ante un salto en la fuente o un límite entre Visits. Una nueva llamada de renderizado empieza con historial cero.

Un kernel WAV estéreo paralelo en una entrada del bus consume el presupuesto de comprobación DSP para ambos canales. En la prueba de referencia, el FIR precede al fader de la pista y a la suma del bus. La otra entrada sigue contribuyendo si la Visit editada selecciona silencio explícito para la primera pista.

Si hay evidencia activa del paquete, pase la misma revisión que se usa para vincular un WAV. Indique un ID y ruta nuevos para el historial, un ID nuevo por cada función activa de evidencia y un límite de bytes por documento de evidencia. El candidato conserva el OSTFP original en el historial y vuelve a emitir evidencia para el Manifest actualizado. La falta de revisión produce `SDK.UNSUPPORTED_FORMAT`. Los ID incompletos o reutilizados producen `SDK.INVALID_ARGUMENT`. Una edición revisada que no cambia el contenido devuelve los bytes originales. El ejemplo de línea de comandos acepta el JSON de revisión como último argumento.

```sh
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-comp bound.ostfp alternate.ostfp room-group fade-plan fade-repeat alternate-comp
node examples/sdk/tools-editing/bind-production-wave.mjs --visit-silence alternate.ostfp silent.ostfp room-group fade-plan fade-repeat
node examples/sdk/tools-editing/bind-production-wave.mjs --clear-visit-comp silent.ostfp restored.ostfp room-group fade-plan fade-repeat
```

[Ejemplo de referencia](../../../../examples/sdk/tools-editing/bind-production-wave.mjs)

<a id="tools-plugin-group-example"></a>

<a id="inspect-tool-operations-and-plug-in-parameters"></a>
## Consultar las operaciones de Tools y los parámetros del complemento

Tras instalar el SDK, lea los archivos de prueba compartidos desde la raíz del repositorio. La entrada de Tools selecciona la revisión 2 para editar la velocidad de nota. La de Plugin lee el valor de mezcla húmeda del 25,5 % del archivo de CLAP.

```javascript
import { readFileSync } from "node:fs";
import { negotiateDraftTool } from "ostf-sdk-development/tools";
import { parseDraftToolParameterCatalog } from "ostf-sdk-development/plugin";

const fixture = name => JSON.parse(readFileSync("sdk/fixtures/" + name + ".json", "utf8"));
const { host, tool } = fixture("tool-negotiation-cases");
const agreement = negotiateDraftTool(host, tool, "note-selection", new Set(["edit-transaction"]));
const catalog = parseDraftToolParameterCatalog(Buffer.from(JSON.stringify(fixture("tool-parameter-catalog").catalog)));
console.log(agreement?.revision, catalog.parameters[0].value);
```

```python
import json
from pathlib import Path
from ostf_sdk.plugin import parse_draft_tool_parameter_catalog
from ostf_sdk.tools import negotiate_draft_tool

def fixture(name):
    return json.loads(Path("sdk/fixtures", name + ".json").read_bytes())

roles = fixture("tool-negotiation-cases")
agreement = negotiate_draft_tool(roles["host"], roles["tool"], "note-selection", {"edit-transaction"})
catalog = parse_draft_tool_parameter_catalog(json.dumps(fixture("tool-parameter-catalog")["catalog"]).encode())
print(agreement["revision"], catalog["parameters"][0]["value"])
```

<a id="read-a-typed-plug-in-parameter-catalog"></a>
## Leer un catálogo tipado de parámetros de plug-ins

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog` y `parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog` validan un catálogo en borrador del host. Las filas contienen ID, nombre, capacidades y dominio numérico, booleano o de opciones. Una fila legible incluye su valor actual. Las numéricas incluyen unidad y pueden declarar un intervalo lineal nativo. La semántica es opcional e indica su procedencia.

La entrada es un objeto JSON UTF-8 de hasta 65 536 bytes. Dominios, accesos, valores, revisiones e ID duplicados inválidos devuelven `SDK.INVALID_STRUCTURE` con JSON Pointer. El exceso de tamaño, claves repetidas y errores de representación numérica usan los diagnósticos JSON comunes. El analizador lee descripciones y valores actuales. Aplicar valores o programar automatización requiere autorización y un adaptador.

[Contrato de ejecución](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [Ejemplos en vivo y compartidos](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="read-a-global-mix-inventory"></a>
## Leer un inventario de Global Mix

Pasa el objeto inventory de una respuesta correcta del canal o de MCP como JSON UTF-8 a `parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory`. Un inspector de mezcla puede mostrar una pista vocal, su ecualizador y la ruta al máster en la misma revisión del proyecto.

El analizador admite hasta 131.072 bytes. Comprueba los ID únicos de pistas e instancias, la identidad y los valores de los catálogos y las referencias a pistas y extremos externos. Un inventario incoherente produce SDK.INVALID_STRUCTURE con un puntero JSON. El analizador JSON compartido informa de claves duplicadas y números inválidos. Se admiten vistas parciales autorizadas. El anfitrión comprueba el acceso y la vigencia de la revisión en el momento de editar.

`parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory` es la API correspondiente en Python. Ambos SDK validan los catálogos incorporados dentro del límite de 131.072 bytes del inventario. Los analizadores de catálogos independientes conservan su límite de 65.536 bytes.

[Caso de prueba compartido](../../../../sdk/fixtures/tool-global-inventory.json) · [Ejemplo de TypeScript](../../../../sdk/typescript/tests/tool-global-inventory.test.mjs) · [El ejemplo de Python](../../../../sdk/python/tests/test_tool_global_inventory.py)

<a id="select-global-mix-parameter-targets"></a>
## Seleccionar parámetros de Global Mix

Usa selectDraftGlobalMixParameters en TypeScript o select_draft_global_mix_parameters en Python con un inventario validado. Los filtros exigen que todos los criterios coincidan exactamente. Permiten especificar identidad, tipo y rol declarado de pista, conexión directa, identidad y formato de instancia, producto, clase de plug-in, ID semántico y fuente, tipo y unidad. Un filtro vacío devuelve los parámetros de los catálogos autorizados.

Por ejemplo, selecciona los controles de ganancia en dB de las pistas vocales conectadas directamente al máster. Configura writableOnly para exigir los permisos de lectura y escritura observados. La selección devuelve los ID de los destinos y las revisiones del proyecto y del catálogo. El anfitrión debe volver a comprobar el acceso y la vigencia de la revisión cuando tramite una edición.

```ts
const selection = selectDraftGlobalMixParameters(inventory, {
  trackType: "audio", roleId: "vocal", routesToTrackId: "main",
  semanticId: "gain.level", unit: "dB", writableOnly: true,
});
```

Las declaraciones ausentes no cumplen un filtro. Una ruta coincide mediante una conexión visible y directa entre pistas. Si no hay coincidencias, devuelve una matriz vacía. Los filtros desconocidos o valores inválidos generan SDK.INVALID_ARGUMENT.

[Casos compartidos de filtrado](../../../../sdk/fixtures/tool-global-inventory.json)

<a id="preview-global-mix-batch-changes"></a>
## Previsualizar cambios por lotes de Global Mix

Usa previewDraftGlobalMixBatch en TypeScript o preview_draft_global_mix_batch en Python para verificar una propuesta decodificada de revisión 1 con la operación set-global-mix-parameters y el destino global-mix. Indica el ID y la revisión del proyecto, un motivo, textos de evidencia opcionales y de uno a 256 cambios. Cada cambio identifica pista, instancia, formato, plug-in, parámetro, revisión del catálogo y valores anterior y posterior. Los números usan la unidad del parámetro. Los pares repetidos de instancia y parámetro se rechazan.

El resultado incluye una decisión del lote y otra por destino, en el orden de la solicitud. Un lote rechazado puede contener destinos válidos junto a destinos denegados, obsoletos o incompatibles. Se omiten los valores anterior y posterior de los destinos fallidos. El anfitrión consulta una captura autorizada y actual sin modificar valores ni Deshacer. Una respuesta válida está disponible para revisión antes de una futura aplicación.

[Ejemplo de lote en TypeScript](../../../../sdk/typescript/tests/tool-global-batch.test.mjs) · [Ejemplo de lote en Python](../../../../sdk/python/tests/test_tool_global_batch.py) · [Transporte de referencia](../examples/sdk/tools-editing/README.md#preview-a-global-mix-batch)

<a id="check-a-typed-plug-in-parameter-proposal"></a>
## Comprobar una propuesta tipada de parámetros

`checkDraftToolParameterProposal(catalog, request, block?): DraftToolParameterDecision` y `check_draft_tool_parameter_proposal(catalog, request, block=None) -> DraftToolParameterDecision` cotejan una propuesta decodificada con el catálogo autorizado actual. Decodifica con `parseDraftToolParameterCatalog` y `parseDraftToolProposalRequest` o sus equivalentes de Python. El objetivo `plugin-parameter` admite `set-typed-plugin-parameter` para cambios inmediatos, `automate-typed-plugin-parameter` para pasos y `ramp-typed-plugin-parameter` para rampas lineales.

Si el anfitrión construye la solicitud directamente, la revisión debe ser el número 1. Ambos SDK devuelven `invalid-proposal` si es un booleano.

Para automatización, pasa un `DraftToolParameterBlock` con `id` emitido por el host y un `frameCount` positivo de hasta 4 294 967 295. Los desplazamientos son fotogramas enteros, desde cero hasta uno menos que `frameCount`, estrictamente crecientes. Los valores numéricos exigen la unidad del catálogo. Los booleanos e ID de opción usan el tipo de catálogo y omiten la unidad.

Para una rampa lineal, negocia `offline-linear-render` y pasa `linearParameterIds` del host en el bloque. Solo es elegible un parámetro numérico listado que permita lectura y automatización. `{"frameOffset":508,"durationFrames":8,"value":25}` llega a 25 en el fotograma 516, en la unidad del catálogo. En un bloque de 512 el host debe continuar en el siguiente. Las duraciones son fotogramas enteros en `[1, frameCount]` y las rampas no se solapan. La comprobación no prepara un render ni cambia archivos. [Contrato de rampas lineales](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

| Resultado | Condition |
| --- | --- |
| `invalid-proposal`, `wrong-target` | La operación, entrada u objetivo es inválido o pertenece a otro proyecto abierto o instancia. |
| `denied` | El parámetro no existe, no se puede leer o falta permiso de escritura o automatización. El host lo comprueba antes de devolver revisiones. |
| `stale`, `catalog-changed` | La revisión del proyecto o del catálogo ha cambiado, o `before` difiere del valor actual. |
| `invalid-value`, `stale-block`, `invalid-point` | Unidad o valor fuera del dominio, bloque ausente o distinto, o punto con forma o desplazamiento inválidos. |
| `checked`, `unchanged` | La propuesta es válida o el cambio inmediato conservaría el valor actual. |

El resultado `checked` es de solo lectura. El host confirma el cambio, comprueba permisos y valor nativo vigentes antes de enviarlo, y gestiona confirmación y Undo. [Contrato en borrador](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference) · [Comprobaciones ejecutables](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="replace-a-saved-device-automation-point"></a>
## Reemplazar un punto de automatización guardado

`replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` y `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` preparan la edición de un punto existente del carril numérico por pasos. Pasa la identidad exacta del ZIP base, el ID del carril, un Source Tick entero y un valor normalizado en [0, 1].

Conserva los demás tokens de Production, la partitura y los bytes de otros miembros. Actualiza el hash y reabre el OSTFP. Un valor igual devuelve el ZIP original. Devuelve `SDK.INVALID_ARGUMENT` para argumentos inválidos, `SDK.STALE_ARTIFACT` para un ZIP distinto, `SDK.UNRESOLVED_RESOURCE` si falta el carril o punto y `SDK.UNSUPPORTED_FORMAT` si no admite el carril, la configuración de documentos o la dependencia. El host gestiona autorización, confirmación y Undo. [Guardado, audio y Undo](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="insert-a-saved-device-automation-point"></a>
## Insertar un punto de automatización guardado

`insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value): Promise<ByteSequence>` e `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value) -> ByteSequence` preparan un punto nuevo en el carril numérico por pasos. Pasa la identidad exacta del ZIP OSTFP base, el ID del carril, un Source Tick entero no negativo y un valor normalizado en [0, 1]. Inserta en orden ascendente, conserva tokens de Production y otros miembros, actualiza el hash de Production y verifica el punto al reabrir.

Un tick ocupado o argumento inválido devuelve `SDK.INVALID_ARGUMENT`; otro ZIP, `SDK.STALE_ARTIFACT`; un carril ausente, `SDK.UNRESOLVED_RESOURCE`; y una estructura o dependencia no admitida, `SDK.UNSUPPORTED_FORMAT`. Rigen los límites ZIP y JSON. Se inserta en un tick vacío aunque su valor coincida con el retenido. El host gestiona guardado condicional y Undo. [Reproducción nativa y Undo](../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

<a id="remove-a-saved-device-automation-point"></a>
## Eliminar un punto de automatización guardado

`removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick): Promise<ByteSequence>` y `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick) -> ByteSequence` preparan la retirada de un punto del carril numérico por pasos. Pasa la identidad exacta del ZIP OSTFP base, el ID del carril y un Source Tick entero no negativo. Quita el punto y un separador, actualiza el hash de Production y reabre el ZIP; conserva los demás tokens y miembros.

En el tick liberado se mantiene el valor anterior hasta el siguiente punto. Si se quitó el primero, se informa `unresolved-baseline` hasta el nuevo primer punto. Quitar el único punto o pasar un argumento inválido devuelve `SDK.INVALID_ARGUMENT`; ausencia de carril o punto, `SDK.UNRESOLVED_RESOURCE`; ZIP base distinto, `SDK.STALE_ARTIFACT`; y estructura o dependencia no compatible, `SDK.UNSUPPORTED_FORMAT`. El host controla el guardado condicional y Undo. [Prueba de eliminación nativa](../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

<a id="native-melody-editing"></a>
## Edición de una melodía

Crea un archivo OSTF 6.0.0 o sustituye la melodía completa de un resultado anterior idéntico byte a byte. Se eliminan las notas omitidas. Conserva el original para deshacer y comprueba los conflictos antes de guardar. Se rechazan otros archivos, JSON reformateado y cambios manuales.

Un pentagrama en clave de sol, de 1 a 64 compases de 4/4 por defecto, 120 BPM y 480 PPQ. Cada voz admite hasta 512 notas MIDI (0–127) en una rejilla de 240 ticks. Activa los acordes al crear y volver a abrir para agrupar de 2 a 8 alturas distintas con idénticos extremos en una voz. Añade la voz inferior para superponer ritmos independientes en dos pistas. Entrega ambas listas completas en cada edición. Omitir la voz inferior existente da error. Una lista inferior vacía escribe silencios. No se admite la edición directa de OSTFP.

[Stable single-voice contract](../examples/sdk/notation-melody/stable.md) · Predeterminado 4/4, octava rejilla. [acordes estables, voces, metros y ritmo](../examples/sdk/notation-melody/voices.md). Desarrollar adiciones [corbatas parciales](../examples/sdk/notation-melody/voices.md#partial-chord) en ambos idiomas. Con los acordes habilitados, los distintos lanzamientos que comienzan juntos pueden terminar antes de que el miembro más largo sólo en barlines. versiones anteriores y ataques superpuestos en esa voz devuelven SDK.INVALID_ARGUMENT. SDK 1.1.27 requiere las garrapatas de extremo iguales.

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/edit.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/edit.py)

~~~javascript
const notes = [60, 64, 67].map((pitch, i) => ({
  id: ["root", "third", "fifth"][i], pitch, startTick: 1440, endTickExclusive: 2400
}));
const major = stageNotationMelody(2, notes, undefined, true).copyBytes();
notes[1].pitch = 63;
const minor = stageNotationMelody(2, notes, major, true).copyBytes();
~~~

~~~python
notes = [CoreNotePlacement(name, 1440, 2400, pitch)
         for name, pitch in [("root", 60), ("third", 64), ("fifth", 67)]]
major = stage_notation_melody(2, notes, allow_chords=True).copy_bytes()
notes[1] = CoreNotePlacement("third", 1440, 2400, 63)
minor = stage_notation_melody(2, notes, major, allow_chords=True).copy_bytes()
~~~

~~~javascript
const upper = [{ id: "lead", startTick: 1440, endTickExclusive: 1920, pitch: 77 }];
const lower = [{ id: "pedal", startTick: 960, endTickExclusive: 2880, pitch: 55 }];
const duet = stageNotationMelody(2, upper, undefined, false, lower).copyBytes();
const rests = stageNotationMelody(2, upper, duet, false, []).copyBytes();
~~~

~~~python
upper = [CoreNotePlacement("lead", 1440, 1920, 77)]
lower = [CoreNotePlacement("pedal", 960, 2880, 55)]
duet = stage_notation_melody(2, upper, lower_voice=lower).copy_bytes()
rests = stage_notation_melody(2, upper, duet, lower_voice=[]).copy_bytes()
~~~

~~~text
voices.ostf   0               1920            3840
voice         | C5  D5  E5  F5 | E5  D5  C5------ |
lower-voice   | rest--- G3---- ⌒ G3---- C4------ |
voice       → melody / clip
lower-voice → lower / lower-clip
lowerVoice? / lower_voice = CoreNotePlacement[]
IDs: unique across both voices. Reserved in two-voice mode: lower, lower-clip.

node examples/sdk/notation-melody/voices.mjs
python examples/sdk/notation-melody/voices.py

triad.ostf     1440       1920       2400
Notation         [ G4   ] ⌒ [ G4   ]
                 [ E4   ] ⌒ [ E4   ]
                 [ C4   ] ⌒ [ C4   ]
Core             [======= 67 =======)
                 [======= 64 =======)
                 [======= 60 =======)

allowChords / allow_chords = false → true

measureCount / measure_count = 1..64
notes = CoreNotePlacement[]   [startTick, endTickExclusive)
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   unique, except melody / clip
source? = exact previous bytes (<= 1 MiB)
-> ByteSequence
SDK.INVALID_ARGUMENT = grid / range / ID / overlap
SDK.UNSUPPORTED_FORMAT = nonmatching score

node sdk/typescript/node_modules/typescript/bin/tsc -p sdk/typescript
python examples/sdk/notation-melody/edit.py
~~~

<a id="piano-grand-staff"></a>
## Doble pentagrama de piano

Escribe un sistema de piano con una voz por mano. Indica todas las notas de ambas manos y la lista completa de identificadores que se mostrarán en el pentagrama opuesto. Una lista vacía restablece la posición original. Se mueven todos los segmentos ligados sin cambiar la mano, la pista, la altura ni el tiempo. Cada mano admite acordes en la misma rejilla que la melodía. Solo se reabren resultados exactos de las funciones de melodía y piano del SDK. Se devuelve un archivo independiente. No se dibuja la partitura ni se modifica un OSTFP existente.

[`stagePianoScore`](../../../../examples/sdk/notation-melody/piano.mjs) · [`stage_piano_score`](../../../../examples/sdk/notation-melody/piano.py)

[Mover notas de piano seleccionadas o dividir y rejoinar una viga](../examples/sdk/notation-melody/staff.md) con un hash de puntuación revisado. El personal se mueve acepta la reproducción IDs o eventos escritos incluyendo gracias. El `inspect_beams(source)` helper and `inspect` lista de comandos de cada evento Fuente Tick, voz, personal, acción disponible o razón de rechazo y el hash de puntuación revisado. Las medidas adicionales de matriz reportan rangos de Tick Fuente medio abierto, longitud nominal activa, pickup, medida final corta y barline derecho independientemente. [Contexto de medición](../examples/sdk/notation-melody/staff.md#rest-meter) también está disponible como medida inspect_rest_splits y inspect_rest_joins. Su objeto medidor reporta numerador, denominador, printedBeats y el Tick Fuente (a) eficaz. [Clave escrita y rótulos fijos](../examples/sdk/notation-melody/staff.md#rest-key) aparecen en cada medida como claveSignature (null or signed fifths and at) y clefsByStaff (staff ID to sign and line). Cambios de rótulo dentro de la puntuación devuelve UNSUPPORTED_SOURCE. [Transposition](../examples/sdk/notation-melody/staff.md#rest-transposition) añade escritoToSounding (núcleos o diatónicos, cromáticosSemitones y octaveChange) y sonidoKeySignature a cada medida. Ambos puestos utilizan un intervalo integral fijo. Sonando quintos iguales escritos quintos + 7 × cromáticoSemitones − 12 × diatónico, sin normalización enharmónica. Ambas teclas son nulas cuando no se especifican y comparten lo mismo en Tick de lo contrario. [Ties y movimientos del personal](../examples/sdk/notation-melody/staff.md#rest-linked-notes) aparece en enlaceNotas para toda la medida a través de ambas voces, excluyendo las gracias. Cada segmento atado o desplazado reporta eventId, noteId de reproducción, voiceId, homeStaffId, display staffId y link adyacenteDesdeEventId y empateToEventID (null at open end). Una lista vacía no significa tales segmentos. [Selección de acordes](../examples/sdk/notation-melody/staff.md#chord-selection) usa measure.chordGroups en la vista general y ambas consultas de descanso. Cada segmento principal de acordes reporta chordGroup, sourceTick, voiceId, homeStaffId, mixedStaves y todos los miembros (eventId, noteId, staffId). Las voces simultáneas permanecen separadas. Un array vacío indica que no hay acordes. [Armaduras manuales](../examples/sdk/notation-melody/staff.md#manual-ties) uso edit_tie(fuente, expected_sha256, note_id, source_tick, acción) → bytes o preview_tie con los mismos argumentos → dict. Pase la reproducción ID, Tick Fuente absoluta y split-note o join-note. Inspección manualSplits para la propiedad. Informes de evaluación previa tieBefore, tieAfter y ambos hashes. La eliminación de una solicitud puede dejar una corbata. Reinspecto escrito IDs después de la edición. [inspect_ties(source, event_id) → dict](../examples/sdk/notation-melody/staff.md#inspect-ties) listas verificados de notas divididas o entradas de notas y posiciones excluidas para una nota principal en la barra seleccionada. startTick y endTickExclusive vinculan la nota de reproducción. measureStartTick y measureEndTickEclusive vincula el escaneo. manualNoteIds lista las solicitudes actuales de los miembros de acordes. Una corbata sin solicitudes es automática. [Salvación del haz y la gracia](../examples/sdk/notation-melody/staff.md#tie-attachments) se aplica a la inspección de corbata del ejemplo Python, previsualización y edición. Un rayo primario perdido produce BEAM_BREAK_CONFLICT. Un apego de gracia cambiado produce GRACE_ANCHOR_CONFLICT. El SDK de desarrollo ahora preserva las interrupciones primarias directamente. El ejemplo Python también comprueba la propiedad de la gracia y soporta SDK 1.1.27. Beam edits usan un evento escrito y conservan cortes no relacionados. [Dividir un descanso escrito](../examples/sdk/notation-melody/staff.md#split-rest) con `split_rest` o `preview_rest_split` en un Tick Fuente absoluto. [Únete a los descansos adyacentes](../examples/sdk/notation-melody/staff.md#join-rests) con `join_rests` o `preview_rest_join` usando dos o más eventos IDs en una voz y medida. [Inspección de posiciones divididas](../examples/sdk/notation-melody/staff.md#inspect-rest-splits) con `inspect_rest_splits(source, event_id)` para obtener Ticks Fuente ordenados, ambos valores de descanso, puntos contados y exclusiones. [Inspeccione los nuevos descansos disponibles](../examples/sdk/notation-melody/staff.md#inspect-rest-joins) con `inspect_rest_joins(source, event_id)`. Esto devuelve candidatos verificados, exclusiones y la revisión revisada para un solo descanso. Otros descansos y cortes de vigas se conservan. El preview_beam helper y --previsualizar el informe de opciones cambiar grupos, direcciones de gancho y source/candidate hashe. Ejemplo de referencia Python, no nuevo SDK exportación.

~~~javascript
const score = stagePianoScore(2, right, left, ["inner:c"], source).copyBytes();
~~~

~~~python
score = stage_piano_score(2, right, left, ["inner:c"], source).copy_bytes()
~~~

~~~text
piano.ostf      0               1920            3840
G2   right      | E4 G4 C5 B4   | A4 G4 [E4 G4] |
     inner:c    |       C4----- ⌒ C4---         |  left / lower
F4   left       | C3--- G2----- ⌒ G2--- C3----- |

measureCount / measure_count = 1..64  (default 4/4, 120 BPM, 480 PPQ)
right / left = CoreNotePlacement[]   0..512 per hand, 240 / 120 ticks, 1..8 pitches
crossStaffNoteIds / cross_staff_note_ids = string[]   unique, 0..1024
source? = exact previous score bytes, 1 MiB limit
-> ByteSequence
SDK.INVALID_ARGUMENT = duplicate or unknown ID, overlap within a hand, range or grid
SDK.UNSUPPORTED_FORMAT = nonmatching source

node examples/sdk/notation-melody/piano.mjs
python examples/sdk/notation-melody/piano.py
~~~

<a id="dotted-rhythms"></a>
## Ritmos con puntillo

En la edición de melodía y piano, activa el puntillo para usar pasos de 120 ticks. La duración restante en el compás debe coincidir exactamente con la figura. La corchea con puntillo comienza en una división de corchea. Las negras y blancas con uno o dos puntillos comienzan en un pulso. Los silencios no llevan puntillo. Al reabrir se mantiene este modo si hay puntillos o semicorcheas. En otro caso se usan 240 ticks. Desactivarlo recupera las ligaduras de la rejilla original y rechaza posiciones fuera de ella.

~~~javascript
const notes = [{ id: "held", startTick: 0, endTickExclusive: 1440, pitch: 60 }];
const tied = stageNotationMelody(1, notes).copyBytes();
const dotted = stageNotationMelody(1, notes, tied, false, undefined, true).copyBytes();
const piano = stagePianoScore(1, notes, [], [], undefined, true).copyBytes();
~~~

~~~python
notes = [CoreNotePlacement("held", 0, 1440, 60)]
tied = stage_notation_melody(1, notes).copy_bytes()
dotted = stage_notation_melody(1, notes, tied, dotted=True).copy_bytes()
piano = stage_piano_score(1, notes, [], [], dotted=True).copy_bytes()
~~~

~~~text
Source Tick    0          480         960       1440
dotted=false   [        half         ]⌒[quarter  )
dotted=true    [             half ·              )
Core           [             C4                  )

dots     eighth    quarter     half
1           360        720     1440
2             —        840     1680

node examples/sdk/notation-melody/rhythm.mjs
python examples/sdk/notation-melody/rhythm.py
~~~

<a id="triplets-and-quintuplets"></a>
## Tresillos y quintillos

Cada pulso seleccionado abarca 480 ticks en una pista. Escribe tres corcheas en lugar de dos o cinco semicorcheas en lugar de cuatro. Cada división dura 160 o 96 ticks, respectivamente. Los huecos se rellenan con silencios. Las notas de un acorde comparten posición y las sostenidas se ligan sin nuevos ataques. Omite la lista para mantener los grupos o entrega la lista completa para sustituirlos. Una lista vacía los elimina. Se rechazan notas fuera de la nueva rejilla, pulsos duplicados en una pista, grupos anidados y otras proporciones.

~~~javascript
const beats = [["melody", 0, 3], ["lower", 0, 5]];
const data = stagePianoScore(1, right, left, [], undefined, false, beats).copyBytes();
~~~

~~~python
beats = [("melody", 0, 3), ("lower", 0, 5)]
data = stage_piano_score(1, right, left, [], tuplets=beats).copy_bytes()
~~~

~~~text
tuplets = [(track, startTick, actual), ...]   0..512
track = melody (upper / right) | lower (lower / left)
startTick = 480 × beatIndex    actual = 3 | 5
SDK.INVALID_ARGUMENT = track / beat / duplicate / ratio / off-grid
SDK.UNSUPPORTED_FORMAT = changed source

tuplets.ostf        0                             480
melody    3:2       | C5+E5   | rest    | G5      | E5
lower     5:4       | C3  | E3  | G3  | B3  | C4  | C3

node examples/sdk/notation-melody/tuplets.mjs
python examples/sdk/notation-melody/tuplets.py
~~~

<a id="key-signatures-and-spelling"></a>
## Armaduras y escritura de notas

Reemplaza las armaduras y los nombres de notas en un archivo exacto del editor del SDK. Empieza en el compás cero y ordena los cambios de forma ascendente. Los valores positivos indican sostenidos y los negativos bemoles. Indica una letra solo para las notas que quieras escribir de una forma concreta. La altura MIDI determina la octava y la alteración. Las alteraciones se comparten entre voces en el mismo compás, pentagrama, octava y letra. Una ligadura conserva la escritura sin repetir la alteración. Las ediciones posteriores conservan el nombre si se mantienen el identificador y la altura. Dos listas vacías restauran las reglas originales.

[`stageNotationSpelling`](../../../../examples/sdk/notation-melody/spelling.mjs) · [`stage_notation_spelling`](../../../../examples/sdk/notation-melody/spelling.py)

~~~javascript
const score = stageNotationSpelling(source, [[0, 1], [1, -1]], [["held", "D"]]).copyBytes();
~~~

~~~python
score = stage_notation_spelling(source, [(0, 1), (1, -1)], [("held", "D")]).copy_bytes()
~~~

~~~text
spelling.ostf        0     480   960   1440   1920   2400   2880   3360
fifths               +1                     | -1
written              F♯    F♮    F     D♭   ⌒ D      D♭     B♭     B♮
MIDI                 66    65    65    61─────────   61     70     71

source = SDK .ostf bytes (<= 1 MiB)
keys = [(measure, fifths)]  0-based, -7..7
names = [(noteId, step)]  A..G, double flat .. natural .. double sharp
-> ByteSequence
SDK.INVALID_ARGUMENT = unknown ID, duplicate, impossible spelling or invalid key order
SDK.UNSUPPORTED_FORMAT = nonmatching score
node examples/sdk/notation-melody/spelling.mjs
python examples/sdk/notation-melody/spelling.py
~~~

<a id="meter-changes-in-notation"></a>
## Cambios de compás en la partitura

Para melodía y piano, pasar triples ordenados de índice de medida, numerador y denominador comenzando en la medida cero. Omitir metros para crear en 4/4 o retener el mapa anterior. Las notas guardan sus garrapatas absolutas. Acortar la puntuación más allá de una nota falla. Los tuplets dividen un cuarto de latido en 3/4 o 4/4. Development SDKs también acepta [completos de dos octavos grupos](../examples/sdk/notation-melody/voices.md#grouped-tuplets) en barras completas de metros de octavo nota apoyados. Especifique el inicio del grupo absoluto. Los ataques dentro de la subdivisión son relativos a ese grupo. Los tres octavos de grupos y las barras acortadas de ocho metros devuelven SDK.INVALID_ARGUMENT. Publicado SDK 1.1.27 no acepta estas nuevas colocaciones. Para [5/8 y 7/8 reagrupación](../examples/sdk/notation-melody/staff.md#beam-regroup) con barlines fijos, stageNotationMelody / stage_notation_melody and stagePianoScore / stage_piano_score on develop regroup existing primary rayos automatically. Las pausas en el interior de la carne siguen la voz y el Tick Fuente. Un descanso no representativo devuelve SDK.INVALID_ARGUMENT a /notation/spans. Sin las vigas existentes o las divisiones manuales, solicite explícitamente la viga automática.

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/meters.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/meters.py)

~~~javascript
const meters = [[0, 3, 4], [1, 6, 8]];
const score = stageNotationMelody(2, notes, undefined, false, undefined, false, [], meters);
~~~

~~~python
score = stage_notation_melody(2, notes, meters=[(0, 3, 4), (1, 6, 8)])
~~~

~~~text
meters.ostf   3/4        6/8       9/8          12/8            4/4
tick          0          1440      2880         5040            7920       9840
1/8           [••][••][••] [•••][•••] [•••][•••][•••] [•••][•••][•••][•••] [••][••][••][••]
meters = [(measure, numerator, denominator), ...]  0 <= measure < measureCount
stageNotationMelody / stagePianoScore  meters?, pickupTicks?
stage_notation_melody / stage_piano_score  keyword argument
SDK.INVALID_ARGUMENT = invalid order, unsupported meter, incompatible tuplet or note range
node examples/sdk/notation-melody/meters.mjs
python examples/sdk/notation-melody/meters.py
~~~

<a id="pickups-and-additive-meters"></a>
## Anacrusas y compases aditivos

En melodías y partituras de piano, 5/8 se agrupa por defecto en 3+2 y 7/8 en 2+2+3. Para 5/8, 6/8, 7/8, 9/8 o 12/8, añade grupos de dos o tres corcheas que sumen el numerador. Se muestran en la indicación de compás y guían las barras automáticas.

Cuenta la anacrusa como compás cero. Su duración debe ser un múltiplo positivo de 240 ticks menor que el compás inicial completo. Ocupa los últimos pulsos de ese compás. El primer compás completo lleva el número 1. Omite la duración para conservarla o indica cero para quitarla. No se admiten grupos irregulares en la anacrusa.

[`stageNotationMelody`](../../../../examples/sdk/notation-melody/pickup.mjs) · [`stage_notation_melody`](../../../../examples/sdk/notation-melody/pickup.py)

~~~javascript
const meters = [[0, 5, 8, [2, 3]], [2, 7, 8, [3, 2, 2]]];
const score = stageNotationMelody(3, notes, undefined, false, undefined, false, [], meters, 480);
~~~

~~~python
meters = [(0, 5, 8, [2, 3]), (2, 7, 8, [3, 2, 2])]
score = stage_notation_melody(3, notes, meters=meters, pickup_ticks=480)
~~~

~~~text
pickup.ostf   0      1            2
tick          0      480          1680           3360
1/8           [••] | [••][•••]  | [•••][••][••] |
meters = [(measure, numerator, denominator, groups?), ...]
pickupTicks / pickup_ticks = 0 | 240 × k
SDK.INVALID_ARGUMENT = invalid groups, pickup length or tuplet in pickup
node examples/sdk/notation-melody/pickup.mjs
python examples/sdk/notation-melody/pickup.py
~~~

<a id="multi-measure-rests"></a>
## Silencios de varios compases

Agrupe al menos dos compases completos con silencios de compás en todas las voces. Use intervalos ordenados sin solapamiento, desde cero y con fin exclusivo. Separe los cambios de armadura, compás y navegación. Excluya anacrusas y compases finales abreviados. Quite la agrupación antes de insertar notas o silencios manuales.

El SDK en desarrollo puede proponer más silencios de varios compases. Por defecto solo devuelve grupos guardados. Con true añade los tramos máximos de al menos dos compases completos en silencio en todas las voces. Mantiene los límites guardados. Revise la lista conjunta antes de aplicarla. La lectura no modifica la partitura.

OSTF 6.0.0 no garantiza la agrupación de silencios. El SDK publicado 1.1.25 lee D6-113 en desarrollo y migra los grupos antiguos al editar. La copia de desarrollo del SDK 1.1.26 conserva la codificación hasta la migración explícita. La exportación a la edición publicada exige permiso para perder la agrupación visual.

[`exportNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`export_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py) · [`stageNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`readNotationMultiMeasureRests`](../../../../examples/sdk/notation-melody/multi-rests.mjs) · [`stage_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py) · [`read_notation_multi_measure_rests`](../../../../examples/sdk/notation-melody/multi-rests.py)

~~~javascript
const proposal = readNotationMultiMeasureRests(source, true);
const part = stageNotationMultiMeasureRests(source, proposal).copyBytes();
const groups = readNotationMultiMeasureRests(part);
~~~

~~~python
proposal = read_notation_multi_measure_rests(source, include_suggestions=True)
part = stage_notation_multi_measure_rests(source, proposal).copy_bytes()
groups = read_notation_multi_measure_rests(part)
~~~

~~~text
native-multi-rests.ostf
                   0  | 1    2    3    4 | 5
                   C4 |        4         | G4
                      |  ├────────────┤  |
source = exact SDK notation melody or piano score bytes
ranges = [(startMeasure, endMeasureExclusive), ...]  0..32
0 <= startMeasure < endMeasureExclusive <= measureCount <= 64
includeSuggestions = false / include_suggestions = False
SDK.INVALID_ARGUMENT = non-boolean suggestion option
stage → ByteSequence     read → ordered ranges (empty when absent)
notation.spans[]   kind = other    code = ostf:multi-measure-rest
start = bar:1 @ 0/1   end = bar:4 @ 4/1
exportNotationMultiMeasureRests(source, target, allowDisplayLoss = false)
export_notation_multi_measure_rests(source, target, allow_display_loss = False)
target = "d6-113" (explicit migration) | "ostf-6.0.0" (ungroup)
result = [ByteSequence | null (Python None), diagnostics]
diagnostics = [] | ["OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"] even when approved
SDK.INVALID_ARGUMENT = unknown target or non-boolean consent
multi-rests.ostf (legacy) → native-multi-rests.ostf (D6-113)
SDK.INVALID_ARGUMENT = invalid range, nonempty or partial bar, hidden change or navigation
SDK.UNSUPPORTED_FORMAT = noncanonical score or unsupported extension
node examples/sdk/notation-melody/multi-rests.mjs
python examples/sdk/notation-melody/multi-rests.py
~~~

<a id="split-and-combine-rests"></a>
## Dividir y combinar silencios

Elija una voz y un compás contado desde cero. Indique la posición dentro del compás y la duración en ticks. Cada fila escribe un silencio. Use filas contiguas para dividirlo o una fila más larga para unir varios. En compases con denominador ocho cada silencio debe caber en un grupo de pulsos.

Sustituya todos los silencios manuales a la vez. Una lista vacía restaura la agrupación automática y los silencios de compás completo. Quite las filas afectadas antes de insertar notas o grupos irregulares. No hace falta convertir las partituras existentes. Los editores anteriores pueden rechazar silencios manuales.

[`stageNotationRests`](../../../../examples/sdk/notation-melody/rests.mjs) · [`stage_notation_rests`](../../../../examples/sdk/notation-melody/rests.py)

~~~javascript
const part = stageNotationRests(source, [["lower",0,0,720], ["lower",0,720,720]]).copyBytes();
~~~

~~~python
part = stage_notation_rests(source, [("lower", 0, 0, 720), ("lower", 0, 720, 720)]).copy_bytes()
~~~

~~~text
rests.ostf    6/8   1   2   3   4   5   6
lower               𝄽·          𝄽·
offsetTicks         0           720         1440
source = exact SDK notation melody or piano score bytes
rests = [(track, measure, offsetTicks, durationTicks), ...]  0..1024
track = melody | lower     measure = 0..63
offsetTicks = 0, 120, 240, ...   480 PPQ
durationTicks = 120 | 240 | 360 | 480 | 720 | 840 | 960 | 1440 | 1680 | 1920
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid row, duration, grid, target, overlap, tuplet or group crossing
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/rests.mjs
python examples/sdk/notation-melody/rests.py
~~~

<a id="split-a-written-note-without-another-attack"></a>
## Dividir una nota escrita sin repetir el ataque

Indique el ID de nota de Core y la distancia desde su inicio a 480 ticks por negra. Elija una posición interior en la rejilla de semicorcheas o una división de un grupo irregular existente. Se divide todo el acorde de esa voz. El SDK puede añadir ligaduras según el compás.

[Desarrollo comportamiento SDK y comparación 1.1.27](../examples/sdk/notation-melody/staff.md#direct-tie-beams). Las roturas de haz primario siguen la voz y la fuente absoluta Tick a través del segmento renumerando. Con las divisiones manuales presentes, [computador y montajes](../examples/sdk/notation-melody/staff.md#beam-rebar) via stageNotationMelody / stage_notation_melody and stagePianoScore / stage_piano_score regroup on changed beats, preservation observable within-beat breaks. Si uno no puede ser representado, SDK.INVALID_ARGUMENT en /notation/spans identifica la primera garrapata y voz conflictiva. Un descanso que no puede sobrevivir la lista de división solicitada produce SDK.INVALID_ARGUMENT con puntero /notación/spans. Antes y después de las gracias siguen el principal ataque y liberación. Las firmas de API divididas no cambian. Sobre el desarrollo, [edición de un acorde parcial](../examples/sdk/notation-melody/staff.md#partial-chord-beams) con stageNotationMelody / stage_notation_melody or stagePianoScore / stage_piano_score retiene la membresía principal de vigas de los IDs de eventos escritos sobrevivientes cuando identifican un grupo. Una nueva primera cabeza ya no rompe esa conexión. Un offset de división manual debe permanecer estrictamente dentro de la nota de reproducción seleccionada, incluyendo un miembro que termina temprano (SDK.INVALID_ARGUMENT).

Sustituya todas las divisiones manuales a la vez. Una lista vacía restaura la agrupación automática. Quite las alteraciones de cortesía antes de eliminar sus posiciones. Las partituras existentes no requieren conversión. Los editores anteriores pueden rechazar las divisiones manuales.

[`stageNotationSplits`](../../../../examples/sdk/notation-melody/splits.mjs) · [`stage_notation_splits`](../../../../examples/sdk/notation-melody/splits.py)

~~~javascript
const part = stageNotationSplits(source, [["held:0", 480], ["held:0", 1440]]).copyBytes();
~~~

~~~python
part = stage_notation_splits(source, [("held:0", 480), ("held:0", 1440)]).copy_bytes()
~~~

~~~text
splits.ostf       0      480      960     1440     1920
Core              F♯4 ──────────────────────────────┤
Notation          ♩ ───── ♩ ────── ♩ ────── ♩
source = exact SDK notation melody or piano score bytes
splits = [(noteId, offsetTicks), ...]  0..1024
0 < offsetTicks < durationTicks    integer, 480 PPQ
result = ByteSequence
SDK.INVALID_ARGUMENT = missing note, duplicate split, invalid grid, range, row or dependent target
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/splits.mjs
python examples/sdk/notation-melody/splits.py
~~~

<a id="courtesy-accidentals"></a>
## Alteraciones de cortesía

Seleccione el ID de nota de Core para el primer segmento ligado o el ID de un adorno individual. Muestre la alteración sola, entre paréntesis o entre corchetes. El signo sigue la escritura y la transposición sin cambiar la reproducción.

Para una ligadura de prolongación entre compases, indique el ID de nota de Core y el índice del compás de llegada desde cero. La anacrusa cuenta como cero. El signo permanece al inicio de ese compás aunque cambien las divisiones anteriores. Quite el signo antes de eliminar la continuación. Las filas de tres campos siguen siendo válidas.

Para marcar una continuación ligada dentro del compás, añada su posición en ticks desde el inicio del compás. Una negra equivale a 480 ticks. Si omite la posición, se usa el inicio del compás. Debe existir una continuación de esa nota en dicha posición. Quite el signo antes de reagrupar si la continuación va a desaparecer.

Reemplazar todos los signos de cortesía juntos. Una lista vacía restaura la pantalla automática. Limpiar una señal antes de eliminar su objetivo. En desarrollo, una continuación atada desaparecida para un ID de nota válido devuelve SDK.INVALID_ARGUMENT a /notation/events con el ID de reproducción, medida cero y offset en 480 PPQ garrapatas dentro de esa medida. El [Ejemplo de piano](../examples/sdk/notation-melody/staff.md#partial-chord-anchors) reporta COURTESY_ANCHOR_CONFLICT durante la inspección o aplicación de corbatas. Las solicitudes duplicadas siguen siendo inválidas. Desarrollo [computador y montajes](../examples/sdk/notation-melody/staff.md#courtesy-rebar) via stageNotationMelody / stage_notation_melody and stagePianoScore / stage_piano_score resuelven los signos de corbata guardados mediante el ID de la nota de reproducción y el Tick Fuente absoluto. Una continuación perdida o un objetivo más allá de la puntuación editada devuelve SDK.INVALID_ARGUMENT a /notation/events. Las solicitudes de cortesía explícita siguen utilizando medidas basadas en cero y garrapatas locales. No hay cambio de esquema o firma. Las puntuaciones existentes no necesitan conversión.

[`stageNotationCourtesyAccidentals`](../../../../examples/sdk/notation-melody/courtesy.mjs) · [`stage_notation_courtesy_accidentals`](../../../../examples/sdk/notation-melody/courtesy.py)

~~~javascript
const courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]];
const part = stageNotationCourtesyAccidentals(source, courtesy).copyBytes();
~~~

~~~python
courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]]
part = stage_notation_courtesy_accidentals(source, courtesy).copy_bytes()
~~~

~~~text
courtesy.ostf    n0        run2 → n3    | n4
                 ♮C4       (♯)F4 → G4   | [♮]F4
source = exact SDK notation melody or piano score bytes
tied-courtesy.ostf    F♯4 ── | (♯)F4 ──── | [♯]F4
measure                0     | 1          | 2
courtesy = [["tie","held:0","parentheses",1], ["tie","held:0","bracket",2]]
node examples/sdk/notation-melody/tied-courtesy.mjs
python examples/sdk/notation-melody/tied-courtesy.py
within-bar-courtesy.ostf   F♯4 ─── (♯)F4 ─── [♯]F4
offsetQuarter              0/1      1/3       2/3
offsetTicks                0        160       320
courtesy = [["tie","held:0","parentheses",0,160], ["tie","held:0","bracket",0,320]]
node examples/sdk/notation-melody/within-bar-courtesy.mjs
python examples/sdk/notation-melody/within-bar-courtesy.py
courtesy = [(target, id, enclosure) | ("tie", coreNoteId, enclosure, measure[, offsetTicks]), ...]  0..1536
measure = 0..63, offsetTicks = nonnegative integer (default 0), existing tied continuation only
target = note | grace     enclosure = plain | parentheses | bracket
result = ByteSequence
SDK.INVALID_ARGUMENT = missing or duplicate target, invalid row, enclosure or list size
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/courtesy.mjs
python examples/sdk/notation-melody/courtesy.py
~~~

<a id="grace-notes-before-and-after-a-note"></a>
## Notas de adorno anteriores y posteriores

Use los ID de nota de Core para colocar adornos antes del primer segmento ligado o después del último. Se respeta el orden de entrada a cada lado de cada nota. Cada adorno hereda el pentagrama, la voz y la posición de su ancla.

Sustituya todos los adornos o elimínelos con una lista vacía. La figura y la barra no consumen tiempo. Las notas de reproducción de Core se conservan. El anfitrión decide cuándo tocar los adornos.

En partituras con adornos, las alteraciones siguen la altura escrita por pentagrama y octava, partiendo de la armadura en cada compás. En un mismo instante se leen los adornos posteriores de la nota anterior, los anteriores de la siguiente y luego su ataque. Las prolongaciones ligadas no reinician la alteración. Las partituras anteriores se actualizan al editarlas.

[`stageNotationGraceNotes`](../../../../examples/sdk/notation-melody/grace.mjs) · [`stage_notation_grace_notes`](../../../../examples/sdk/notation-melody/grace.py)

~~~javascript
const graces = [["lead","n0","before",62,"eighth",false], ["run1","n3","before",64,"16th",true],
  ["run2","n3","before",66,"16th",true], ["tail","n6","after",59,"32nd",false]];
const part = stageNotationGraceNotes(source, graces).copyBytes();
~~~

~~~python
graces = [["lead","n0","before",62,"eighth",False], ["run1","n3","before",64,"16th",True],
  ["run2","n3","before",66,"16th",True], ["tail","n6","after",59,"32nd",False]]
part = stage_notation_grace_notes(source, graces).copy_bytes()
~~~

~~~text
grace-accidentals.ostf
              D4 → C4(n0)    E4 F♯4 → G4(n3)    C4(n6) → B3
order         0              0  1                        0
source = exact SDK notation melody or piano score bytes
graces = [(id, principalCoreNoteId, placement, soundingMidi, value, slash), ...]  0..512
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   placement = before | after
soundingMidi = integer 0..127    slash = boolean
value = quarter | eighth | 16th | 32nd    durationQuarter = 0/1
result = ByteSequence
SDK.INVALID_ARGUMENT = missing principal, duplicate grace ID, invalid fields or list size
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/grace.mjs
python examples/sdk/notation-melody/grace.py
~~~

<a id="slurs-ornaments-and-pauses"></a>
## Ligaduras de expresión, adornos y pausas

Usa los ID de notas de Core en una melodía o partitura de piano del SDK. Cada ligadura de expresión con ID va desde el primer ataque hasta el final de una nota posterior de la misma voz. Puede anidarse o cruzar pentagramas. Las ligaduras de prolongación se conservan por separado. Elige la posición automática, superior o inferior.

Los adornos se anclan al ataque. Los calderones, las respiraciones y las cesuras se sitúan al final del último segmento ligado. Sustituye ambas listas juntas. Dos listas vacías eliminan solo el fraseo. Se conservan las dinámicas, los reguladores y las notas de reproducción. La aplicación decide cómo tocar los adornos y cuánto duran las pausas.

[`stageNotationPhrasing`](../../../../examples/sdk/notation-melody/phrasing.mjs) · [`stage_notation_phrasing`](../../../../examples/sdk/notation-melody/phrasing.py)

~~~javascript
const part = stageNotationPhrasing(source, [["n2", "trill"], ["n6", "fermata"]],
  [["rise", "n0", "n3", "above"], ["fall", "n4", "n6", "auto"]]).copyBytes();
~~~

~~~python
part = stage_notation_phrasing(source, [("n2", "trill"), ("n6", "fermata")],
    [("rise", "n0", "n3", "above"), ("fall", "n4", "n6", "auto")]).copy_bytes()
~~~

~~~text
phrasing.ostf   n0    n1    n2    n3  | n4    n5    n6
                ╭──────────────────╮  | ╭────────────╮
                            tr      , |       ∽     𝄐
                C4    D4    E4    G4  | F4    E4    C4
                p     <────────── f   ──────>       mp

source = exact SDK notation bytes
symbols = [(noteId, code), ...]  0..2048
code = trill | turn | inverted-turn | mordent | inverted-mordent | shake | fermata | breath | caesura
slurs = [(id, from, to, placement), ...]  0..1024
id = [A-Za-z0-9][A-Za-z0-9._:-]{0,95}   placement = auto | above | below
result = ByteSequence
SDK.INVALID_ARGUMENT = missing notes, duplicate symbols, IDs or endpoint pairs, invalid code, placement or range
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/phrasing.mjs
python examples/sdk/notation-melody/phrasing.py
~~~

<a id="dynamics-articulations-and-hairpins"></a>
## Dinámicas, articulaciones y reguladores

Sustituye ambas listas en una melodía o partitura de piano del SDK mediante los ID de notas de Core. Las dinámicas y articulaciones se anclan al primer ataque escrito. El regulador llega hasta el ataque posterior indicado en la misma voz. Repite el mismo ID para llegar al final de una nota con todas sus ligaduras de prolongación.

Usa una dinámica por voz en cada inicio. Los reguladores de una voz pueden compartir extremos sin solaparse. Quita las marcas antes de eliminar sus notas. Dos listas vacías eliminan solo las dinámicas, articulaciones y reguladores. El SDK conserva la velocidad y los tiempos de las notas. La aplicación decide cómo interpretar la notación.

[`stageNotationMarks`](../../../../examples/sdk/notation-melody/marks.mjs) · [`stage_notation_marks`](../../../../examples/sdk/notation-melody/marks.py)

~~~javascript
const part = stageNotationMarks(source, [["n0", "p"], ["n3", "f"], ["n3", "accent"]],
  [["n0", "n3", "crescendo"]]).copyBytes();
~~~

~~~python
part = stage_notation_marks(source, [("n0", "p"), ("n3", "f"), ("n3", "accent")],
                            [("n0", "n3", "crescendo")]).copy_bytes()
~~~

~~~text
marks.ostf     n0    n1    n2    n3  | n4    n5    n6
                      ·           >  |              —
               C4    D4    E4    G4  | F4    E4    C4
               p     <────────── f   ──────>       mp
tick           0     480   960   1440  1920  2400  2880
source = exact SDK notation bytes
marks = [(noteId, code), ...]   0..2048
dynamic = pppp ppp pp p mp mf f ff fff ffff sfz fp
articulation = staccato staccatissimo tenuto accent strong-accent detached-legato
hairpins = [(from, to, crescendo | diminuendo), ...]   0..1024
result = ByteSequence
SDK.INVALID_ARGUMENT = unknown note or code, duplicate, reversed, cross-voice or overlapping span
SDK.UNSUPPORTED_FORMAT = noncanonical source
node examples/sdk/notation-melody/marks.mjs
python examples/sdk/notation-melody/marks.py
~~~

<a id="dc-ds-fine-and-coda"></a>
## D.C., D.S., Fine y Coda

Indica un retorno en una barra de compás de una melodía o partitura de piano del SDK. Cuenta desde cero, incluida la anacrusa. El salto y la parada indican límites exclusivos. Segno y Coda indican compases de destino. Sin Segno se vuelve al inicio. Sin parada se continúa hasta el final. Una parada sola indica Fine y con Coda indica To Coda.

Completa las repeticiones antes del salto. Al volver, omite las primeras casillas y no repitas de nuevo. Fine y To Coda solo se aplican al volver. Eliminar un salto conserva las repeticiones y viceversa.

[`stageNotationJump`](../../../../examples/sdk/notation-melody/jump.mjs) · [`stage_notation_jump`](../../../../examples/sdk/notation-melody/jump.py)

~~~javascript
const part = stageNotationJump(source, 5, 3, 1, 5).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 15360, 200000, 10000);
~~~

~~~python
part = stage_notation_jump(source, 5, 3, 1, 5).copy_bytes()
fine = stage_notation_jump(part, 6, 2).copy_bytes()
original = stage_notation_jump(part, 0).copy_bytes()
~~~

~~~text
jump.ostf       1    2       3        4    5             6
index           0    1       2        3    4             5
                     Segno   To Coda       D.S. al Coda  Coda
notation-repeat 1 → 2 → 3 → 4 → 5 → 2 → 3 → 6

source = exact SDK notation bytes
jumpAfter / jump_after = 1..measureCount   (0 alone clears)
returnStop / return_stop = 0 | segno < stop < jumpAfter
segno = null / None (D.C.) | 0..jumpAfter-1 (D.S.)
coda = null / None | jumpAfter..measureCount-1 (requires stop)
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid bounds, repeat after jump or return point in skipped ending
SDK.UNSUPPORTED_FORMAT = noncanonical navigation or playback plan
node examples/sdk/notation-melody/jump.mjs
python examples/sdk/notation-melody/jump.py
~~~

<a id="repeats-and-alternate-endings"></a>
## Repeticiones y casillas de primera y segunda vez

Sustituye las repeticiones de una melodía o partitura de piano del SDK. Numera desde cero y excluye el compás de fin. Ordena los intervalos sin solaparlos y elige de dos a ocho pasadas. Con casillas, la primera pasada incluye la primera casilla y la segunda salta de la parte común a la segunda casilla.

Usa el plan finito para escuchar las repeticiones. Las notas originales conservan el orden escrito. Los compases continuos comparten una Visit. Un salto corta las notas sostenidas sin repetir ataques anteriores. No se admiten repeticiones anidadas.

[`stageNotationRepeats`](../../../../examples/sdk/notation-melody/repeats.mjs) · [`stage_notation_repeats`](../../../../examples/sdk/notation-melody/repeats.py)

~~~javascript
const part = stageNotationRepeats(source, [[1, 3, 2, 2, 4]]).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 11520, 200000, 10000);
~~~

~~~python
part = stage_notation_repeats(source, [(1, 3, 2, 2, 4)]).copy_bytes()
gates = read_core_visit_note_window(part, "notation-repeat", 0, 11520, 200000, 10000)
~~~

~~~text
repeats.ostf       1  |: 2  [1. 3 :| [2. 4 ] 5
source index       0     1      2        3   4
notation-repeat    1 → 2 → 3 → 2 → 4 → 5
performance tick   0  1920 3840 5760 7680 9600

source = exact SDK notation bytes
repeats = [(start, stop, passes), ...] | [(start, stop, 2, first, after), ...]
common [start, first)   1. [first, stop)   2. [stop, after)
result = ByteSequence   64 measures × 8 passes maximum
SDK.INVALID_ARGUMENT = overlap, invalid bounds or pass count
SDK.UNSUPPORTED_FORMAT = noncanonical score, inconsistent navigation or plan
node examples/sdk/notation-melody/repeats.mjs
python examples/sdk/notation-melody/repeats.py
~~~

<a id="closing-measures-and-barlines"></a>
## Compases finales y barras de compás

Acorta el último compás de una melodía o partitura de piano creada por el SDK desde su primer pulso. Indica un múltiplo positivo de 240 ticks inferior al compás completo o cero para restaurarlo. La anacrusa y el compás final deben ser distintos. Por defecto se dibuja una barra final. Los clips y la línea de tiempo terminan en el nuevo punto. Las notas conservan sus ticks.

Coloca los grupos irregulares en pulsos completos de compás simple. Se rechaza el cambio si una nota o un grupo irregular sobrepasa el nuevo final. Las ediciones posteriores conservan la duración y la barra final. No hace falta migrar partituras existentes.

[`stageNotationEnding`](../../../../examples/sdk/notation-melody/ending.mjs) · [`stage_notation_ending`](../../../../examples/sdk/notation-melody/ending.py)

~~~javascript
const closed = stageNotationEnding(source, 720).copyBytes();
const restored = stageNotationEnding(closed, 0, "regular").copyBytes();
~~~

~~~python
closed = stage_notation_ending(source, 720).copy_bytes()
restored = stage_notation_ending(closed, 0, "regular").copy_bytes()
~~~

~~~text
ending.ostf   5/8 (3+2)   PPQ 480
tick          0       480          1680    2400
1/8           [••]  | [•••][••]  | [•••]  ║
source = exact SDK notation bytes
finalBarTicks / final_bar_ticks = 0 | 240 × k
rightBarline / right_barline = regular | light-light | light-heavy (default)
result = ByteSequence
SDK.INVALID_ARGUMENT = invalid length, barline, overlapping pickup, note or tuplet beyond end
SDK.UNSUPPORTED_FORMAT = noncanonical score
node examples/sdk/notation-melody/ending.mjs
python examples/sdk/notation-melody/ending.py
~~~

<a id="beams-by-beat"></a>
## Barras por pulso

Agrupa corcheas y semicorcheas por negras en 3/4 y 4/4 o por negras con puntillo en 6/8, 9/8 y 12/8. Los silencios y cambios de voz cortan el grupo. Cada acorde ocupa una posición. Indica los ID de eventos de notación sin repetir para cortar antes de esas posiciones. Una lista vacía restablece los grupos automáticos. Las notas de Core se conservan.

[`stageNotationBeams`](../../../../examples/sdk/notation-melody/beams.mjs) · [`stage_notation_beams`](../../../../examples/sdk/notation-melody/beams.py)

~~~javascript
const split = stageNotationBeams(source, ["event:n2:0"]).copyBytes();
const auto = stageNotationBeams(split).copyBytes();
~~~

~~~python
split = stage_notation_beams(source, ["event:n2:0"]).copy_bytes()
auto = stage_notation_beams(split).copy_bytes()
~~~

~~~text
beams.ostf      0    120  240  360     480   840   (PPQ 480)
auto            [n0   n1   n2   n3]    [n4    n5]
event:n2:0      [n0   n1] [n2   n3]    [n4    n5]
beamLevel 2     [n0   n1] [n2   n3]          ←n5

source = exact SDK notation score bytes
breakBefore / break_before = 0..4096 distinct event IDs inside automatic groups
result = ByteSequence, OSTF 6.0.0, Notation 1.0.0
SDK.INVALID_ARGUMENT = unknown, duplicate or redundant break
SDK.UNSUPPORTED_FORMAT = noncanonical notation
node examples/sdk/notation-melody/beams.mjs
python examples/sdk/notation-melody/beams.py
~~~

<a id="transposing-instruments"></a>
## Instrumentos transpositores

Define para toda la parte el intervalo que se suma a la nota escrita para obtener el sonido real. El intervalo sustituye al anterior. Separa los pasos diatónicos y los semitonos de las octavas. Se actualizan las armaduras existentes y las notas ligadas sin deducir armaduras ausentes ni cambiar la reproducción. Las ediciones posteriores usan nombres y armaduras escritos. Los ceros restauran el sonido real. Se admiten dobles sostenidos y dobles bemoles. Se rechazan armaduras con más de siete alteraciones y notas que requieran alteraciones triples o mayores.

[`stageNotationTransposition`](../../../../examples/sdk/notation-melody/transpose.mjs) · [`stage_notation_transposition`](../../../../examples/sdk/notation-melody/transpose.py)

~~~javascript
const bb = stageNotationTransposition(source, -1, -2).copyBytes();
const concert = stageNotationTransposition(bb, 0, 0).copyBytes();
~~~

~~~python
bb = stage_notation_transposition(source, -1, -2).copy_bytes()
concert = stage_notation_transposition(bb, 0, 0).copy_bytes()
~~~

~~~text
transpose.ostf   0     480   960   1440   1920   2400   2880   3360
written          D4    F♯4   A4    B4    ⌒ B4     C5     A4     G4
sounding         C4    E4    G4    A4    ⌒ A4     B♭4    G4     F4
Core MIDI        60    64    67    69─────────    70     67     65

source = exact SDK notation score bytes (<= 1 MiB)
diatonic = -6..6    chromatic = -11..11    octaveChange / octave_change = -2..2 (0)
sounding MIDI = written MIDI + chromatic + 12 × octaveChange
abs(7 × chromatic - 12 × diatonic) <= 7
B♭ = (-1, -2, 0)   E♭ alto = (-5, -9, 0)   B♭ tenor = (-1, -2, -1)
-> ByteSequence
SDK.INVALID_ARGUMENT = unsupported interval, signature or spelling
SDK.UNSUPPORTED_FORMAT = nonmatching score
node examples/sdk/notation-melody/transpose.mjs
python examples/sdk/notation-melody/transpose.py
~~~

<a id="stage-existing-core-midi-event-values"></a>
## Valores actuales de eventos Core MIDI

Use Python `ostf_sdk.core.stage_core_midi_event_values` después de leer un carril de controlador guardado. El SDK devuelve al candidato `ByteSequence` datos para el núcleo independiente 6.0.0. El host suministra el marcador revisado SHA-256, IDs de seguimiento y Clip, un rango de Tick Fuente medio abierto, los identificadores de eventos seleccionados y los valores antiguos y propuestos. El snapshot de la capacidad de Python lista esta edición por separado de la operación de lectura como `core-midi-value-staging`.

`changes` mapas evento estable IDs a `(before, after)` Tuples enteros. El callador limita el tamaño de fuente y candidato con `max_input_bytes` y ata la consulta del evento con `max_checks`. La operación acepta en la mayoría de 1024 IDs seleccionadas y 1024 cambios en un clip.

| Tipo de evento básico ahorrado | Cambios en el campo | Range |
|---|---|---|
| `controlChange` | `value` | 0–127 |
| `programChange` | `program` | 0–127 |
| `pitchBend` | `value14` | 0–16383, centrado en 8192 |
| `channelPressure`, `polyPressure` | `value` | 0–127 |

Sólo se reemplazan las fichas de valor numérico. La posición, el canal, el orden, el número de controlador, el lanzamiento y el enlace de la nota permanecen intactos. Los valores de Bank Select pueden cambiarse como valores de CC, por lo que revise el cambio de programa asociado al establecer tal edición. Esta operación funciona en eventos existentes. Los cambios en la identidad de la routa o la nota, la inserción y eliminación de eventos, la edición del modo de canal y las actualizaciones de paquetes tienen requisitos separados.

El escritor rechaza las ediciones más allá de la selección o rango, valores inválidos, bytes estancales o valores antiguos, y extensiones actuales sin revisión que declaran dependencias. El anfitrión verifica la misma revisión del proyecto antes de salvar al candidato. Ver el [flujo de trabajo sin cabeza y ejemplo ejecutable](HEADLESS_DAW.ja.md).

<a id="plan-a-playback-frame-block"></a>
## Planifique un bloque de marco de reproducción

Use Python `ostf_sdk.core.plan_transport_block` para calcular los intervalos de reproducción ordenados que llenan el siguiente bloque. Cada lazo es un par de marcos de inicio y recuento de marcos. `TransportBlock` también da el recuento de marco silencioso, siguiente marco y siguiente bandera de juego. Los lazos y el silencio juntos llenan el bloque solicitado.

Los marcos usan el reloj de reproducción del host después de que se repita cualquier puntuación y se expandan los saltos. Para buscar, suministrar la nueva posición. Con la reproducción parada, todo el bloque es silencioso y el cursor permanece en la posición suministrada. Un cursor de juego se detiene al final del proyecto y cualquier salida restante es silenciosa. Un bucle medio abierto se envuelve al llegar a su fin, incluso cuando el final coincide con un límite de bloque. Una posición de inicio explícita en o después del extremo del bucle juega hasta el final del proyecto.

El método acepta marcos de enteros no negativos seguros y una tapa de lapso necesaria de 1 a 4096. Un intervalo malformado o aumentos de entrada `SDK.INVALID_ARGUMENT`. Exceeding the span cap raises `SDK.RESOURCE_LIMIT` antes de devolver un bloque parcial. Audio I/O, nota de instrumentos ciclo de vida y restauración del estado DSP pertenecen al host.

[Diseño y repetición en japonés](TRANSPORT.ja.md) · [Correble Python fixture](../../../../examples/sdk/check_transport_block.py)

<a id="read-the-core-tempo-and-meter-map"></a>
## Lea el tempo Core y el mapa del medidor

Python `ostf_sdk.core.read_core_tempo_meter_map(source, max_input_bytes, max_points)` devuelve un inmutable `CoreTempoMeterMap` desde el núcleo independiente 5.4.0 o 6.0.0 bytes. Ambos mapas ordenados comienzan en Fuente Tick cero. Cada punto tiene efecto en su garrapata grabada. Los tiempos de cambio en los dos mapas son independientes.

- `CoreTempoPoint` expone la reducción exacta del cuarto de nota BPM. El numerador y el denominador son cadenas de enteros decimales, por lo que el decimal guardado no se convierte en una aproximación binaria de punto flotante.
- `CoreMeterPoint` expone el numerador, denominador y grupos de ritmo opcional. Los grupos se miden en unidades del denominador y suma al numerador. Los cambios de medidor y los grupos no cambian los horarios de notas guardados.
- El mapa incluye PPQ y la duración opcional autorizada y el origen bar-número. Uso `read_core_source_frame_positions` y `read_core_source_tick_positions` para la conversión exacta en el mismo reloj tempo escrito.

El límite de puntos cubre ambos mapas juntos. La API devuelve un diagnóstico antes de devolver un resultado para entradas malformadas o de límites. Para un marcador empaquetado, inspeccionar el OSTFP y pasar sus bytes de puntuación original. Ver el [tempo y guía de mapa de metro](TEMPO_METER_MAP.ja.md) Y el [fijación ejecutable](../../../../examples/sdk/check_core_tempo_meter_map.py).

<a id="stage-direct-core-note-edits"></a>
## Edición de la nota básica directa de la etapa

Python `ostf_sdk.core.stage_core_note_edits` toma una asignación de la nota seleccionada IDs o bien un reemplazo half-open Fuente de la puerta del Tick `(start, end)` o `None` para la eliminación. El callador pasa el Core SHA-256, los IDs Track y Clip revisados, la selección de Nota autorizada, un límite de byte y un presupuesto de verificación. En la mayoría de 64 Notas se puede seleccionar. El resultado es un no multiplicado `ByteSequence` candidato para standalone Core 6.0.0.

Las nuevas puertas deben ajustarse al Clip original y a cualquier duración de Timeline guardada. La edición conserva otros datos de Nota y su orden autorizado. Un no-op devuelve los bytes originales. El anfitrión se compromete y deshacer. Un cambio de la digestión aumenta `SDK.STALE_ARTIFACT`, un ausente de los aumentos de la Nota seleccionada `SDK.UNRESOLVED_RESOURCE`, y las dependencias de puntuación sin apoyo aumentan `SDK.UNSUPPORTED_FORMAT`. Letras, carriles de eventos MIDI, escalas, Take Groups, notation y planes de rendimiento requieren sus propios controles de dependencia antes de editar.

[Flujo de trabajo sin cabeza](HEADLESS_DAW.ja.md#direct-note-edits) · [Prueba ejecutable](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="piano-roll-tools"></a>

<a id="piano-roll-tools--python-cli-preview"></a>
## Herramientas de Piano-roll · Previsión de Python CLI

El espacio de trabajo de la partitura expone `tool-describe` y `tool-request` para lecturas negociadas e instantáneas de solicitud inmutable. Es... `preview` y `apply` aceptar propuestas de revisión `place-notes`, `edit-note-gates` y `edit-midi-event-values`. [Contratos de operación y herramienta de referencia](../examples/sdk/tools-editing/README.md#piano-roll-tools)

### Managed Project Sync

Python desarrollo de previsualización [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) expone ProjectSession, ProjectView y Subscription para el refresco de fondo y un nivel de Undo/Redo en memoria. [Instalación de host y JS replay](../examples/sdk/tools-editing/README.md#managed-project-sync). Persistencia e independencia DAWs permanecer separado.

### Stored Project Sync

Python desarrollo de previsualización [StoredProjectSession](python/README.md#stored-project-sync-preview) añade SQLite condicional ahorra y confirma la recarga a ProjectSession. [Dos conexiones y respuestas perdidas](../examples/sdk/tools-editing/README.md#stored-project-sync). Ninguna fusión automática, proceso de recuperación de fallos de ediciones no salvadas o verificación independiente DAW.
