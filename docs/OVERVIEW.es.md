# Cómo encajan las piezas de OSTF

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

Para pasar cuatro compases de acordes a tu grupo, usa **Lite**. Para intercambiar la posición exacta de cada nota y sílaba, usa una partitura **Core**. Puedes compartir un archivo **Core (.ostf)** con una carpeta de grabaciones. Core guarda la ruta relativa. Un proyecto **OSTFP** permite reunir la canción, los documentos de producción y los archivos de audio en un solo archivo. Con **OSTF Tools**, un anfitrión compatible puede descubrir un editor y acordar cambios en una selección.

![Documentos de canción, producción y contratos entre aplicaciones](images/ostf-overview-es.svg)

[Generar música y editar complementos](#generation-and-plugin-control)

[Ver cómo se conectan los DAW y plugins a la IA](read/es/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram)

[Plugins OSTF en un DAW sin integración](#daw-extensions)

[De los carriles del DAW a los datos guardados](#daw-tracks) · [De la entrada de la pista a su salida](#track-connections) · [Dónde se guardan los datos de la canción y del DAW](#song-storage) · [Consultar el diagrama de todos los parámetros JSON](#schema-trees) · [Intercambio con MIDI 2.0, DAWproject y MusicXML](guides/es/score.md#format-exchange) · [Cómo representa OSTF un arreglo vocal](guides/es/score.md#vocal-arrangement) · [Qué guardan Lite y Core](#lite-or-core) · [Dónde se guarda la producción y la colaboración](#storage-owners) · [SDK para web, escritorio y servidores](#choose-sdk)

## Estado del SDK y de la especificación

El SDK usa la especificación publicada OSTF 6.0.0. El SDK 0.15.0 permite importar repeticiones de MusicXML a Core independiente en TypeScript y JavaScript. Los ejemplos de Portable DSP muestran cómo previsualizar el procesamiento WAV y cotejar la entrada y la configuración al exportar. [Notas de la versión](read/es/docs/releases/SDK-0.15.0.md) · [Ejemplo de MusicXML](read/es/examples/sdk/musicxml-playback/README.md#repeat-order-core-stage) · [Ejemplo de Portable DSP](read/es/sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="generation-and-plugin-control"></a>

## Generar música y editar complementos

![Generar música y editar complementos](images/overview-generation-tools-es.svg)

Los SDK de TypeScript y Python generan candidatos sin conexión. La aplicación decide cuáles adopta. Por ejemplo, la frase en 3/4 fijo guarda notas de melodía, bajo y batería en Core y se puede escuchar como WAV. [Ejemplos de generación musical](MUSIC_GENERATION_ENGINE.es.md#first-phrase-generator)

El DAW carga el complemento en su formato nativo. Su adaptador expone la instancia seleccionada mediante el catálogo común. El catálogo identifica la instancia y su revisión, e indica el tipo, valor disponible, rango u opciones y permisos de cada control visible. El cliente puede previsualizar un cambio. El anfitrión comprueba los permisos y la revisión antes de aplicarlo y gestiona el guardado y la acción de deshacer. [Ejemplo de catálogo tipado](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Las pruebas de referencia cubren VST3 y CLAP en Windows, y AUv3 y CLAP en macOS. Verifican la lectura autorizada, la aplicación, el guardado, la reapertura y la acción de deshacer. En un DAW, el soporte depende de la integración y las capacidades del anfitrión. [Pruebas del anfitrión nativo](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="daw-tracks"></a>

## De los carriles del DAW a los datos guardados

En estos dos compases, el carril de acordes muestra **Am** y el de disposición muestra **la, do y mi**. Si un pianista toca esas alturas, su interpretación se guarda como tres notas. Varias filas de la pantalla pueden corresponder al mismo objeto del archivo.

![Melodía / Coros / Letra en pantalla / Pronunciación](images/structure/es/daw-lanes-and-storage.svg)

La parte superior usa dos compases ilustrativos. «Global» agrupa los ajustes de la canción en el DAW y «Arreglo» reúne sus carriles MIDI y de audio. En Core, `timeline`, `harmony` y `tracks` están al mismo nivel en la raíz; cada pista contiene clips y cada clip puede contener notas. La parte inferior sigue los identificadores reales del proyecto descargable.

| Vista del DAW | Lite (.ostfl) | Core (.ostf) | Production Session y anfitrión |
|---|---|---|---|
| Global | Tempo, compás y tonalidad de la canción. Nombre, duración en compases y acordes por sección. | `timeline` guarda secciones y cambios de tempo, compás y tonalidad. `harmony.chords[]` y `harmony.scales[]` sitúan los acordes y escalas. | El DAW puede dibujar varios carriles globales. |
| Disposición del acorde | Solo el nombre del acorde. | Cada acorde puede guardar las alturas ordenadas en `voicing.pitches` y sus intensidades en `voicing.velocities`. La reproducción requiere notas o una interpretación del anfitrión. | El DAW puede dibujar la disposición en un carril propio. |
| Arreglo · MIDI | Una melodía opcional en `sections[].notes[]`. | Varias partes en `tracks[] → clips[] → notes[]`; cada clip admite `midiEvents[]`, como CC o pitch bend. | Un canal de mezcla de tipo `track` identifica la pista Core mediante `trackId`. |
| Melodía | Una melodía opcional en `sections[].notes[]`. | La melodía principal es una pista Core. `song.primaryMelodyTrackId` permite señalarla. | El DAW puede resaltarla. |
| Coros | — | Cada voz puede tener notas y Voice. Una entrada `chorus` de `specialTracks` agrupa pistas Vocal con `memberTrackIds`. | El DAW puede mostrar el grupo junto. La ruta de audio se guarda por separado. |
| Letra en pantalla | Texto opcional en `lyrics`. | `lyrics.units[].text` contiene la letra visible y `lyrics.alignments[]` enlaza sus unidades a notas. | La letra puede seguir la reproducción. |
| Pronunciación | — | `lyrics.units[].pronunciation` o `phonetics` indican la lectura. Los eventos temporizados se guardan en `clips[].vocalPerformances[].phonemeEvents[]`. | Un motor de canto puede usarlos. |
| Arreglo · audio | Sin campo de grabación. | `resources[].uri` puede apuntar a un WAV junto al archivo Core. Así se localiza la grabación. | `audioRegions[]` elige el canal mediante `channelId` y el material mediante `sourceAssetId`, y sitúa un fragmento de la grabación en la canción. Un `audioTrack` carece de trackId de Core. |
| Salida / máster | Sin mezclador. | Core puede describir buses y canales MIDI. Production Session guarda las salidas del mezclador de audio. | `channels[].outputChannelId` indica el siguiente canal lógico. La señal puede pasar por un `bus` o ir directamente al `master`. El anfitrión conecta el máster a los altavoces, la interfaz o el destino de renderizado. |

**Escala común de la canción.** Core guarda el inicio, la duración, la tónica y los intervalos en `harmony.scales[]`. Omite `targets` para indicar un contexto compartido. Una escala de la menor natural puede cubrir toda la canción. Lite guarda la tonalidad (`Am`) y los nombres de acordes.

**¿Cuántas pistas se pueden guardar?** Lite admite una melodía como máximo. Core admite varias pistas MIDI o melódicas y permite identificar una como principal. Un coro agrupa varias pistas Vocal. Se puede mostrar la letra y la pronunciación de cada voz. El carril global muestra datos compartidos y cada acorde guarda su disposición. Production Session admite varias pistas de audio y buses, y un único máster lógico.

**Edición de altura del audio grabado.** Audio Model vincula el análisis con la grabación usada por una región de audio. Puede guardar la altura estimada de un objeto dentro de un rango de muestras y aplicar a ese objeto un plan `pitch-shift` de +100 cents. La detección y el renderizado del cambio requieren un motor compatible. El SDK actual aún no ejecuta esas operaciones.

[Ejemplo de edición de altura con Audio Model](guides/es/audio.md#pitch)

[Letra alineada con notas](guides/es/score.md#lyric-window) · [Fonemas temporizados](guides/es/score.md#phoneme-window)

**¿Todos los OSTFP incluyen una salida?** Una Production Session conforme contiene exactamente un canal de tipo `master`. Es el destino lógico final y omite `outputChannelId`. El Manifest enumera los documentos incluidos. En el ejemplo con mezcla, el canal `melody` toma la pista Core `lite.melody`; tanto `melody` como el canal de audio `source` envían su señal a `master`. El paquete que solo contiene el archivo Core carece de Production Session y de salida guardada. El DAW puede reproducirlo con su propio mezclador.

[Proyecto con máster guardado](../examples/5.4/10-generative-portable-project.ostfp) · [Proyecto con solo Core](../examples/6.0/a-path-into-the-chorus.ostfp) · [Especificación OSTF](read/es/spec/6.0/SPECIFICATION.md)

<a id="track-connections"></a>

### De la entrada de la pista a su salida

![De la entrada de la pista a su salida](images/structure/es/track-connections.svg)

En el esquema, la pista de melodía tiene el ID `lead`. El canal de Production Session la referencia por `trackId`. Core puede guardar el instrumento previsto en `instrument` y `soundSource`. Production Session guarda la cadena ordenada de dispositivos, incluido el instrumento de software si se declara. El anfitrión selecciona cualquier entrada MIDI o de micrófono en directo.

Program Change selecciona un sonido en un instante de la canción. CC7 indica volumen de canal MIDI y CC11 indica expresión. Aftertouch comunica presión por tecla o canal. El mezclador guarda el nivel del fader en `gainDb` y la posición estéreo en `pan`. Ambos admiten automatización.

En el proyecto descargable `lite.melody` apunta al canal `melody`. La salida principal va a `master`. Su envío posfader activo va al bus `parallel` a −12 dB y el bus alimenta `master`. El envío del canal de grabación `source` al mismo bus está desactivado.

[Ejemplo de mensajes MIDI](guides/es/score.md#midi-messages) · [Ejemplo de fonemas temporizados](guides/es/score.md#phoneme-window) · [Proyecto OSTFP con rutas](../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="song-storage"></a>

### Dónde se guardan los datos de la canción y del DAW

![Dónde se guardan los datos de la canción y del DAW](images/structure/es/song-storage.svg)

**Transporte y orden.** Core guarda `ppq`, `timeline.tempoChanges[]` y `timeline.meterChanges[]`. Las visitas de `performancePlans[].visits[]` guardan el orden de las secciones y sus repeticiones. El anfitrión puede comunicar reproducción, cursor, tempo y activación del bucle al plugin mediante `transport` de Plug-in Context.

**MIDI y notas.** Cada parte está en `tracks[]`. Su `clips[]` contiene `notes[]` y, opcionalmente, `midiEvents[]`. El inicio de la nota se mide desde el clip. En el ejemplo su posición en la canción es 30 720 + 1 920 = 32 640 ticks. `duration` indica el tiempo de pulsación, `pitch` el número MIDI y `velocity` la intensidad de ataque opcional. `midi` puede indicar bus y canal.

**Audio grabado.** `audioRegions[]` guarda los clips de audio. `channelId` identifica la pista y `sourceAssetId` el recurso. `startTick` y `durationTicks` sitúan el clip en la canción. `sourceStartFrame` y `sourceFrameCount` seleccionan el fragmento de la grabación. El Manifest vincula el recurso al archivo WAV dentro del ZIP.

**Tomas y automatización.** Core guarda las tomas MIDI y su comp. Production Session guarda las tomas de audio y su comp, además de la automatización por canal del mezclador.

[Abrir el OSTFP del diagrama](../examples/sdk/mixer-sends/two-sends.ostfp) · [Ejemplo de sección repetida](guides/es/score.md#visit-note-window)

<a id="schema-trees"></a>

### Consultar el diagrama de todos los parámetros JSON

El esquema de Core conecta pistas, clips y notas. Cada diagrama completo muestra campos, JSON Pointer, tipos, reglas y explicaciones. Las referencias indican el diagrama y número de destino.

![Consultar el diagrama de todos los parámetros JSON](images/schema-diagrams/es/core-notes-preview.svg)

[Abrir todos los diagramas](images/schema-diagrams/es/README.md) · [Ver referencias entre archivos](images/schema-diagrams/es/schema-map.md) · [Ver todos los campos de Core](images/schema-diagrams/es/core.md)

<a id="lite-or-core"></a>

## Qué pueden guardar Lite y Core

La introducción dura un compás. En el siguiente, la voz sostiene un re (D4) durante cuatro pulsos sobre Dm y canta «Ah». Lite transmite la estructura, los acordes y la melodía. Core conserva también lo que ocurre después de pulsar la tecla y cómo se canta la sílaba.

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

| Contenido | OSTF Lite (.ostfl) | OSTF Core (.ostf) |
|---|---|---|
| Estructura y tiempo | Secciones con nombre, orden y número de compases. Un tempo y un compás globales | Posición y duración de secciones, cambios de tempo y compás, orden de ejecución |
| Armonía | Una etiqueta de acorde por compás. Una tonalidad mayor o menor, como `Dm`. Sin campo para modos locales o sus notas | Acordes dentro del compás. En `harmony.scales[]` se guardan inicio, duración, tónica e intervalos para usar re dórico solo en el estribillo |
| Notas | Una pista melódica con altura, inicio, duración y velocidad opcional. D4 empieza con velocidad 80 | Varias pistas y clips, velocidad por nota y controles durante la nota |
| Control MIDI | Sin eventos CC, aftertouch ni bend | En `midiEvents[]`, el ejemplo sube CC11 (expresión) de 48 a 96, aplica presión al canal o solo a D4 y mueve el bend desde el centro 8192 hasta 10240 y de vuelta. El instrumento define el intervalo |
| Voz | Texto y lengua de la letra, sin tiempos | Asocia la sílaba con la nota. En `vocalPerformances[]` se pueden situar la vocal, el vibrato final y la inhalación. Un motor de canto produce la voz |
| Grabación | Sin referencias a archivos de audio | `resources[].uri` guarda la ruta relativa del WAV. Copia el audio manteniendo la estructura de carpetas |

Compara la misma frase en los dos archivos. [Lite](../examples/sdk/score-expression/hold-the-d.ostfl) · [Core](../examples/sdk/score-expression/hold-the-d.ostf)

Escucha cómo un Pitch Bend guardado de 14 bits cambia una nota durante un cambio de tempo. [Prueba sonora](read/es/sdk/portable-dsp/README.md#score-pitch-bend-audition) · [Core](../examples/sdk/pitch-bend-audition.ostf)

<a id="storage-owners"></a>

### Dónde se guarda cada elemento del mapa

Core guarda la canción. Los documentos asociados guardan la producción y la colaboración. OSTFP puede reunirlos con el audio. Para enviar una canción con una carpeta de audio, consulta [canción y carpeta de audio](#standalone-media).

| Área | Qué se guarda y dónde |
|---|---|
| Production Session / Audio Model | El mezclador, las rutas, las tomas, la posición de los clips de audio y sus planes de edición van en Production. La referencia WAV en Core solo da su ubicación |
| Musical Expression / Portable DSP | Core puede guardar afinación vocal y respiraciones. Los carriles de expresión independientes y sus interpretaciones van en Expression. Los grafos de señal van en DSP. El audio renderizado es un recurso aparte |
| OSTF Tools (borrador) | El descubrimiento y la negociación ocurren durante la ejecución. Las velocidades o escalas confirmadas van en Core. Production guarda el orden, el bypass y los ajustes que puede representar |
| Session / Exchange | Documentos y mensajes específicos intercambian participantes y sincronización. Los cambios aceptados se guardan en Core o en el documento de producción afectado |
| Generation | Las solicitudes, propuestas y decisiones de adopción van en Generative Music. Las notas adoptadas van en Core y el audio se guarda como recurso. El campo opcional `generation` de Core describe procesos vinculados a la canción |

Cuando la aplicación usa documentos por separado, debe gestionar también la canción y los recursos referenciados. Para enviarlos en un solo OSTFP, declara los documentos y los recursos en el manifiesto.

<a id="一つの曲で選ぶ--follow-one-song"></a>

## Una canción, cinco tareas

| Tarea | Qué usar |
|---|---|
| [Compartir Am–F–C–G](guides/es/score.md#lite) | Lite conserva los nombres y las posiciones de los acordes. |
| [Usar otra toma en la repetición](guides/es/score.md#visit-note-window) | Core vincula cada visita a un compás con su posición de reproducción y la toma elegida. |
| [Compartir la canción y una grabación](#standalone-media) | Indica en Core la ruta relativa al audio y copia ambos con la misma estructura. |
| [Cambiar los acentos del estribillo](read/es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | La herramienta propone el cambio. El anfitrión comprueba el destino y su estado, confirma la edición y guarda la partitura. |
| [Pedir un arreglo de bajo para un pasaje](guides/es/sessions.md#arrange) | Envía el intervalo editable, compara las propuestas del motor de generación y adopta una. |

[Usar archivos anteriores y sus carpetas de audio](#edition-and-file-versions)

<a id="file-structure"></a>

## Archivos, ejecución y SDK

### Dos documentos JSON

![Dos documentos JSON](images/structure/es/song-json.svg)

La hoja Lite y la partitura Core son documentos JSON independientes. En el ejemplo Lite, `sections[0].chords[0]` contiene el acorde del primer compás (`"Am"`). En Core, `harmony.chords[0]` sitúa el acorde y expresa su duración en ticks. `tracks[0].clips[0].notes[0]` contiene la primera nota de la melodía.

[four-bars.ostfl](../examples/sdk/four-bars.ostfl) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

<a id="standalone-media"></a>

### Compartir un .ostf con una carpeta de audio

En este ejemplo, `resources[0].uri` contiene `"song/base.wav"`. La aplicación abre el audio de Daybreak siguiendo esa ruta desde la carpeta que contiene el archivo Core. Para enviarlo a otro equipo, copia ambos elementos con esta estructura.

```text
workshop/
├── daybreak-with-audio.ostf
└── song/
    └── base.wav
```

El WAV permanece en su carpeta. La referencia indica la ubicación. El momento de reproducción se define por separado.

[Archivo Core](../examples/sdk/workshop/daybreak-with-audio.ostf) · [WAV de referencia](../examples/sdk/workshop/song/base.wav)

**¿Recibiste la toma que esperaba el autor?**

Las dos grabaciones de Daybreak duran 15 segundos y ocupan 360 044 bytes. Sus muestras PCM difieren entre los segundos 8,326 y 10,000. El archivo Core identifica la toma original mediante el SHA-256 del WAV completo. En el ejemplo eliges el archivo de audio que quieres cotejar.

![Los dos WAV tienen la misma longitud. Cambia el audio del cuarto compás y los hashes son distintos.](images/workshop/es/recording-identity.svg)

Copia la carpeta workshop a un proyecto con el SDK instalado. Ejecuta uno de los ejemplos desde esa carpeta. Para probar la otra toma, cambia el último argumento a `song/variation.wav`.

```sh
node check-recording.mjs daybreak-with-audio.ostf daybreak.preview song/base.wav
python check-recording.py daybreak-with-audio.ostf daybreak.preview song/base.wav
```

La toma original devuelve `match`. La alternativa devuelve `mismatch` y el código de salida 1. Si el archivo Core omite el hash opcional, `unpinned` indica que se calculó el hash del WAV pero falta la referencia para comprobar la identidad. Si falta el archivo, se produce un error de lectura.

[JavaScript](../examples/sdk/workshop/check-recording.mjs) · [Python](../examples/sdk/workshop/check-recording.py) · [C++](read/es/sdk/cpp/README.md) · [Rust](read/es/sdk/rust/README.md)

Para cambiar el título y conservar la misma grabación, guarda un nuevo archivo Core junto al original. Ejecuta uno de estos comandos y repite la comprobación anterior con `night.ostf`. El resultado sigue siendo `match`. Solo cambia el título. Si ya existe el archivo de destino, el ejemplo da un error.

```sh
node rename-score.mjs daybreak-with-audio.ostf "Night take" night.ostf
python rename-score.py daybreak-with-audio.ostf "Night take" night.ostf
```

[JavaScript](../examples/sdk/workshop/rename-score.mjs) · [Python](../examples/sdk/workshop/rename-score.py)

El SDK en desarrollo permite elegir la declaración por ID y cotejar el WAV en una llamada. Con la grabación original los ejemplos muestran la URI guardada, el tamaño y el resultado de la comprobación.

`song/base.wav 360044 match` · [JavaScript](../examples/sdk/workshop/inspect-resource.mjs) · [Python](../examples/sdk/workshop/inspect-resource.py)

### Archivos y carpetas dentro de un OSTFP

![Archivos y carpetas dentro de un OSTFP](images/structure/es/project-members.svg)

Los dos archivos ZIP tienen contenidos distintos. Un .ostf independiente también puede referenciar audio externo.

En el ejemplo que solo contiene la partitura, `score.path` en `manifest.json` apunta a `score.ostf`, y `score.sha256` permite cotejar su contenido. En el ejemplo histórico con recursos, `documents[]` enumera los documentos de producción y DSP, `assets[]` el WAV y los coeficientes, y `bindings[]` vincula el ID de un recurso del documento con el archivo declarado. Sigue esas declaraciones al abrir otro proyecto.

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### Seguir una edición de nota y una renderización

![Seguir una edición de nota y una renderización](images/structure/es/host-and-storage.svg)

Imagina que una herramienta sube de 80 a 96 la velocidad de una nota. Durante la escucha cambia el evento de reproducción. Para guardar, el anfitrión verifica proyecto, selección y revisión, acepta la propuesta en una operación que se puede deshacer y escribe 96 en la partitura. Otro lector puede reproducir la nota guardada aunque no tenga la herramienta.

Al *reabrir la cadena de herramientas*, el borrador opcional de Tools reutiliza el orden, los ID de instancia, la anulación de efectos y los ajustes representables en Production Session. El anfitrión conserva el estado de los dispositivos ausentes e indica qué etapa no puede ejecutar. La representación de cadenas adicionales de notas anteriores al instrumento sigue en estudio. En el ejemplo DSP 5.4, `devices[0].portableDspGraphId` selecciona un grafo de `dsp.json`. El grafo describe el procesamiento. Un motor compatible recibe PCM y produce muestras que se pueden guardar como recurso de audio.

[Contrato de Tools (borrador)](read/es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/es/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/es/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="choose-sdk"></a>

### Elige el SDK según la aplicación que desarrollas

**Los SDK de TypeScript/JavaScript y Python devuelven las mismas notas para la misma selección.** La aplicación decide si dibujarlas, listarlas o analizarlas. Elige según el proceso que abre el archivo y la operación que necesita.

![Elige el SDK según la aplicación que desarrollas](images/structure/es/sdk-operations.svg)

| Aplicación | Dónde se ejecuta el código y qué API llama |
|---|---|
| Cliente web | Con JS o TS en el navegador se dibuja el piano roll. El botón «ver estribillo» puede llamar a tu API HTTP y dibujar altura, inicio y duración. El SDK JS distribuido está destinado a Node.js. Su uso directo en el navegador requiere soporte específico |
| Servidor web (Node.js o Python) | Llama a `readCoreNoteWindow` en Node.js o a `read_core_note_window` en Python. Ambos pueden enviar las notas a la misma interfaz. La aplicación gestiona el almacenamiento, las rutas HTTP y el acceso |
| Servidor o proceso en segundo plano | Un servicio C++ puede enlazar la versión preliminar C++ y abrir un proyecto recibido con `ostf::inspectOstfpReadOnly`. Un servicio Rust puede leer un archivo Core con `inspect_score_overview`. Ambos pueden devolver el título y los nombres de pista al navegador o indexarlos sin interfaz durante la noche. La aplicación gestiona HTTP, acceso y almacenamiento. |
| Escritorio o script local | Un editor de escritorio con Node.js puede llamar al SDK JS en el propio equipo. Un programa Python puede leer una carpeta de canciones y procesar sus notas. Ambos pueden funcionar sin servidor |
| DAW, plugin o herramienta nativa | La vista previa C++ se integra en un anfitrión C++ y ofrece la interfaz preliminar de descubrimiento VST3. Un programa, servicio o herramienta de consola Rust puede usar Cargo para consultar metadatos e inspeccionar un proyecto. Ambas vistas previas leen títulos. Comprueba cada operación por separado |

Para editar y guardar notas del estribillo, consulta primero las operaciones admitidas en TypeScript/JS y Python. Elige una vista previa nativa si ofrece la operación necesaria. El lenguaje del SDK nativo indicado aquí es C++.

[Leer las notas de un intervalo en JavaScript](../examples/sdk/core-note-window/read.mjs) · [La misma operación en Python](../examples/sdk/core-note-window/read.py)

#### Abre la misma canción en C++ y Rust

La carpeta de la demo incluye una partitura `.ostf` y un proyecto `.ostfp` que contiene esa partitura. Los dos ejemplos obtienen el mismo título y nombre de pista a partir de esas entradas. Ambas versiones preliminares también permiten verificar los archivos del proyecto con el manifiesto. Ejecuta los comandos desde la raíz de una copia actual de este repositorio.

**C++: leer los datos para un selector de proyectos**

Prepara un compilador C++17, CMake 3.20 o posterior, zlib y las cabeceras de jsoncons. Windows usa el proveedor criptográfico del sistema. macOS y Linux también requieren OpenSSL 3 Crypto. Sustituye `PATH_TO_JSONCONS_INCLUDE` por el directorio que contiene `jsoncons/json.hpp`.

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR="PATH_TO_JSONCONS_INCLUDE"
cmake --build artifacts/cpp-host --config Release --target inspect_ostfp_read_only
```

Pasa el proyecto al ejecutable compilado. Con un generador de varias configuraciones como Visual Studio, la ruta en Windows es `artifacts/cpp-host/Release/inspect_ostfp_read_only.exe`.

```sh
./artifacts/cpp-host/inspect_ostfp_read_only examples/6.0/a-path-into-the-chorus.ostfp
```

En la salida JSON, `status` vale `read-only-overview`, `title` vale `A path into the chorus` y `tracks[0].name` vale `Lead melody`. En tu aplicación C++, obtén esos nombres de `overview`, devuelto por `ostf::inspectOstfpReadOnly`. [Ejemplo en C++](../examples/sdk/inspect_ostfp_read_only.cpp)

**Rust: crear una entrada del catálogo**

Con Rust y Cargo instalados, ejecuta el siguiente comando. El ejemplo llama a `inspect_score_overview` para leer el `.ostf` e imprime el título seguido del nombre de cada pista.

```sh
cargo run --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/6.0/a-path-into-the-chorus.ostf
```

```text
A path into the chorus
  Lead melody
```

[Ejemplo en Rust](../sdk/rust/examples/song_summary.rs) · [inspect_score_overview](read/es/sdk/reference/rust/score.md#inspect_score_overview)

#### Cuándo decide la función

Para cambiar la intensidad de las notas del estribillo y guardar la partitura, usa las operaciones de edición y guardado admitidas en TypeScript/JavaScript o Python. Los dos lectores nativos del ejemplo entregan información para mostrar e inspeccionar. Para descubrir herramientas, un anfitrión C++ puede consultar la interfaz VST3 en borrador y obtener la descripción de operaciones de un componente. El anfitrión acepta y guarda la edición. [Borrador de descubrimiento VST3](read/es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<details>
<summary>Comparar operaciones de Lite, Core, OSTFP, Tools y DSP</summary>

![Operaciones de ejemplo por SDK](images/structure/es/sdk-operations-matrix.svg)

[TypeScript · expandLite](read/es/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/es/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/es/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/es/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/es/sdk/reference/rust/score.md#inspect_score_overview)

</details>

<a id="apiを仕様分野から引く--find-apis-by-area"></a>

## Buscar API por área

Los índices agrupan las API por los datos que manejan. Una operación puede figurar en varias áreas. C++ y Rust tienen cobertura preliminar. La conformidad se declara por familia de formatos, versión y operación.

[TypeScript](read/es/sdk/reference/typescript/README.md#by-area) · [JavaScript](read/es/sdk/reference/javascript/README.md#by-area) · [Python](read/es/sdk/reference/python/README.md#by-area) · [C++](read/es/sdk/reference/cpp/README.md#by-area) · [Rust](read/es/sdk/reference/rust/README.md#by-area)

<a id="lite"></a>

### Lite

Intercambia compases, acordes y melodías breves en JSON. Un visor de acordes puede leer Lite directamente. [Ver guía](read/es/sdk/reference/python/migrate.md#read_lite_note_window)

<a id="core"></a>

### Core

La partitura guarda notas, armonía, tempo, notación, letra, pistas de voz y coro, y orden de ejecución. Los ticks de la partitura sitúan la nota escrita; los de ejecución, cada aparición. [Ver guía](read/es/sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

Abre el ZIP y localiza la partitura, los documentos asociados y los medios mediante el manifiesto. Extraer solo la partitura deja fuera los demás archivos. [Ver guía](read/es/sdk/reference/python/archive.md#open_project)

<a id="production"></a>

### Production Session · Audio Model

Describe equipos, rutas, tomas y regiones de audio. Audio Model vincula los recursos con planes de edición no destructiva. Consulta qué operaciones admite el motor antes de renderizar. [Ver guía](guides/es/audio.md)

[Congelar y descongelar pistas](read/es/spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="sound"></a>

### Musical Expression · Portable DSP

Lee una curva de expresión en la partitura o procesa PCM decodificado con un grafo DSP compatible. El grafo describe el proceso y el renderizador produce las muestras. [Ver guía](read/es/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="session"></a>

### Distributed Session

Identifica la canción, la posición y el estado compartidos, así como los permisos de cada participante. El anfitrión elige el transporte de red y audio. [Ver guía](guides/es/sessions.md#session)

<a id="exchange"></a>

### Efficient Exchange

Solicita intervalos ausentes de un recurso e intercambia propuestas de edición y confirmaciones sin reenviar todo el proyecto. [Ver guía](read/es/sdk/reference/python/exchange.md)

<a id="generation"></a>

### Generation

[Borrador ilustrado de conexión y desconexión de IA](read/es/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

Vincula los materiales de entrada, el intervalo editable y las propuestas recibidas. El registro de adopción identifica cuál se incorporó al proyecto. [Ver guía](read/es/sdk/reference/python/generation.md)

Los SDK de TypeScript y Python pueden generar candidatos de armonía y frases sin conexión. El anfitrión revisa los candidatos e incorpora al proyecto los cambios aceptados. [Diseño y plan de implementación](MUSIC_GENERATION_ENGINE.es.md)

La primera fase aprobada del SDK genera cuatro compases de armonía fuera de línea en un Core 6.0.0 independiente mediante TypeScript/JavaScript y Python. La misma validación admite un proveedor del llamador y devuelve un Core para revisión. La edición acotada de un OSTFP existente verifica ambas identidades, actualiza las referencias compatibles y conserva los adjuntos. El transporte de IA real se tratará por separado. [API y ejemplos de armonía fuera de línea](read/es/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="tools"></a>

### OSTF Tools

Este borrador opcional cubre el descubrimiento, la negociación de capacidades y las propuestas de edición. Los cambios confirmados quedan en la partitura. Plugin Context y el descubrimiento VST3 tienen contratos propios. [Ver guía](read/es/sdk/reference/python/tools.md#negotiate_draft_tool)

[Perfil de interoperabilidad de edición](read/es/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[Cómo funciona OSTF Tools](guides/es/tools.md)

<a id="daw-extensions"></a>

### OSTF en extensiones de DAW

En un DAW sin integración OSTF, el **plugin compatible con OSTF** puede abrir y guardar archivos Core u OSTFP externos en los formatos que admite. Un instrumento vocal, por ejemplo, lee la melodía y la letra y devuelve audio al mezclador. Cuando varios plugins comparten la canción, se unen explícitamente al mismo gestor compatible. El gestor confirma ediciones, permite deshacer y guarda OSTF por separado del proyecto del DAW.

| Entorno | Quién gestiona la canción y confirma cambios |
| --- | --- |
| OSTF Tools con un anfitrión compatible | El DAW gestiona la canción abierta, confirma los cambios y se encarga de guardar y deshacer. |
| Plugin OSTF en un DAW sin integración | El plugin gestiona su copia individual. En una sesión compartida, el gestor controla el OSTF común y el DAW recibe el audio. |

El borrador define el comportamiento durante la ejecución. El SDK incluye un gestor dentro de un proceso. Quedan por verificar las conexiones con DAW reales y el intercambio entre plugins independientes.

[Interoperabilidad de OSTF para instrumentos, efectos y otras extensiones de DAW](read/es/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

[Guía ilustrada para DAW sin integración OSTF](guides/es/external-ostf.md)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

Consulta las versiones y operaciones que declara una implementación. Las evidencias recogen lo observado con entradas concretas. [Ver guía](read/es/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

Conserva los bytes originales, calcula hashes y consulta diagnósticos. Cada operación indica sus versiones, límites y errores. [Ver guía](read/es/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/es/spec/6.0/SPECIFICATION.md) · [Familias de formatos y migración](read/es/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="edition-and-file-versions"></a>

## Compatibilidad con versiones anteriores

**OSTF 6.0 es el nombre de la edición completa.** Para compartir música, elige Lite, Core u OSTFP según lo que necesite el destinatario. Los números de cada documento sirven al implementar la lectura o escritura y al intercambiar archivos con aplicaciones anteriores.

- **Añadido o ampliado en OSTF 6.0** — Por ejemplo, la edición define cuándo dos nombres de archivo entran en conflicto al resolver sus rutas dentro del proyecto (D6-111). Aquí se agrupan los cambios adoptados en 6.0.
- **Heredado de OSTF 5.4** — Por ejemplo, se puede seguir enviando una progresión de acordes con Lite. Se conserva su significado anterior. Una aplicación antigua puede realizar esa operación y aun así carecer de soporte para un proyecto 6.0 completo.

Las propuestas pendientes de adopción, como OSTF Tools, se indican como borradores.

OSTF 5.4 introdujo Lite y 6.0 lo conserva. Core es el formato .ostf que ya estaba documentado en 5.3.

Core 5.3, 5.4 y 6.0 incluyen este campo. Para migrar un archivo Core independiente, el SDK de Python indica que 5.3 no es una versión de origen admitida y detiene la conversión desde 5.4 si hay recursos externos sin verificar. Se conservan el archivo original y su carpeta de audio.

Comprobar el WAV y migrar el archivo Core son operaciones independientes. Para un Core 5.4 que declara una grabación, el conversor que solo recibe el archivo Core informa de `standalone-resource-unverified` en `/resources/0`, incluso si el anfitrión ya comprobó el WAV. El archivo original y su carpeta siguen abriéndose juntos. Los archivos sin recursos declarados pueden seguir la ruta de migración admitida.

El SDK en desarrollo también puede migrar un archivo Core independiente junto con sus grabaciones. Para Daybreak, pasa el archivo 5.4 y los bytes del WAV elegido bajo el ID `daybreak.preview`. El archivo Core 6.0 conserva la URI `song/base.wav`. Guarda el nuevo archivo junto al original o copia tanto el archivo como la carpeta de audio a su nuevo destino. El ejemplo muestra el resultado en memoria.

[Daybreak · Core 5.4](../examples/sdk/workshop/daybreak-legacy.ostf) · [JavaScript](../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../examples/sdk/workshop/upgrade-with-media.py)

<details>
<summary>Para implementar la lectura y escritura: identificadores y migración</summary>

| Archivo o tarea | Valores que se leen del archivo | Qué decide el lector |
|---|---|---|
| Acordes en Lite | `format: "OSTF-Lite"`, `version: "1.0.0"` | Cómo leer la hoja de acordes |
| Partitura Core independiente | `format: "OSTF"`, `version: "6.0.0"` | Qué estructura y significado aplicar a la partitura |
| Proyecto OSTFP de 6.0 | `packageVersion: "2.0.0"`, `score.version: "6.0.0"` | Cómo leer la lista de archivos y la partitura declarada |
| Abrir un proyecto antiguo de 5.4 | `packageVersion: "1.4.0"`, `score.version: "5.4.0"` | Cómo leer un proyecto existente con sus reglas originales |

Los identificadores independientes permiten que la lista de archivos evolucione sin cambiar cómo se interpreta la partitura. Para llevar una hoja Lite 1.0.0 a un proyecto 6.0, expándela a Core 5.4.0 y migra después la partitura a Core 6.0.0. Cambiar solo el número haría que se aplicaran reglas equivocadas al contenido. La versión del SDK identifica la biblioteca. [Norma publicada](read/es/spec/6.0/SPECIFICATION.md) · [Tabla de compatibilidad](read/es/spec/6.0/CONFORMANCE_AND_VERSIONING.md)

</details>

<details>
<summary>Versiones de estos dos ejemplos</summary>

`a-path-into-the-chorus.ostfp` usa Core 6.0.0 y Manifest 2.0.0. `04-portable-dsp.ostfp` usa Core 5.4.0 y Manifest 1.4.0.

</details>
