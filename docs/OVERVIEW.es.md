# Cómo encajan las piezas de OSTF

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

Para pasar cuatro compases de acordes a tu grupo, usa **Lite**. Para intercambiar la posición exacta de cada nota y sílaba, usa una partitura **Core**. Para abrir la canción con sus grabaciones y ajustes de mezcla en otro DAW, comparte un proyecto **OSTFP**. Con **OSTF Tools**, un anfitrión compatible puede descubrir un editor y acordar cambios en una selección.

![Documentos de canción, producción y contratos entre aplicaciones](images/ostf-overview-es.svg)

<a id="一つの曲で選ぶ--follow-one-song"></a>

## Una canción, cinco tareas

| Tarea | Qué usar |
|---|---|
| [Compartir Am–F–C–G](guides/es/score.md#lite) | Lite conserva los nombres y las posiciones de los acordes. Lite 1.0.0 se expande a Core 5.4.0. Si necesitas Core 6.0.0, migra el resultado. |
| [Usar otra toma en la repetición](guides/es/score.md#visit-note-window) | Core vincula cada visita a un compás con su posición de reproducción y la toma elegida. |
| [Abrir una grabación vocal en otro DAW](read/es/examples/README.md) | OSTFP reúne la partitura, los documentos de producción y los recursos declarados. El manifiesto indica dónde encontrarlos. |
| [Cambiar los acentos del estribillo](read/es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | La herramienta propone el cambio. El anfitrión comprueba el destino y su estado, confirma la edición y guarda la partitura. |
| [Pedir un arreglo de bajo para un pasaje](guides/es/sessions.md#arrange) | Envía el intervalo editable, compara las propuestas del motor de generación y adopta una. |

<a id="file-structure"></a>

## Archivos, ejecución y SDK

### Dos documentos JSON

![Dos documentos JSON](images/structure/es/song-json.svg)

La hoja Lite y la partitura Core son documentos JSON independientes. En el ejemplo Lite, `sections[0].chords[0]` contiene el acorde del primer compás (`"Am"`). En Core, `harmony.chords[0]` sitúa el acorde y expresa su duración en ticks. `tracks[0].clips[0].notes[0]` contiene la primera nota de la melodía. El SDK expande Lite 1.0.0 a Core 5.4.0. La migración a Core 6.0.0 es un paso posterior.

[four-bars.ostfl.json](../examples/sdk/four-bars.ostfl.json) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

### Archivos y carpetas dentro de un OSTFP

![Archivos y carpetas dentro de un OSTFP](images/structure/es/project-members.svg)

En el ejemplo 6.0, `score.path` en `manifest.json` apunta a `score.ostf`, y `score.sha256` permite cotejar su contenido. En el ejemplo 5.4, `documents[]` enumera los documentos de producción y DSP, `assets[]` el WAV y los coeficientes, y `bindings[]` vincula el ID de un recurso del documento con el archivo declarado. Sigue esas declaraciones al abrir otro proyecto.

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### Seguir una edición de nota y una renderización

![Seguir una edición de nota y una renderización](images/structure/es/host-and-storage.svg)

Imagina que una herramienta sube de 80 a 96 la velocidad de una nota. Durante la escucha cambia el evento de reproducción. Para guardar, el anfitrión verifica proyecto, selección y revisión, acepta la propuesta en una operación que se puede deshacer y escribe 96 en la partitura. Otro lector puede reproducir la nota guardada aunque no tenga la herramienta.

Al *reabrir la cadena de herramientas*, el borrador opcional de Tools reutiliza el orden, los ID de instancia, la anulación de efectos y los ajustes representables en Production Session. El anfitrión conserva el estado de los dispositivos ausentes e indica qué etapa no puede ejecutar. La representación de cadenas adicionales de notas anteriores al instrumento sigue en estudio. En el ejemplo DSP 5.4, `devices[0].portableDspGraphId` selecciona un grafo de `dsp.json`. El grafo describe el procesamiento. Un motor compatible recibe PCM y produce muestras que se pueden guardar como recurso de audio.

[Contrato de Tools (borrador)](read/es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/es/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/es/sdk/reference/python/audio.md#render_portable_dsp_serial)

### ¿Qué API conviene para cada tarea?

![¿Qué API conviene para cada tarea?](images/structure/es/sdk-operations.svg)

TypeScript y JavaScript comparten el paquete npm. Python ofrece las operaciones musicales correspondientes en su propio paquete. Las versiones preliminares de C++ y Rust cubren una selección de usos nativos. En la fila Tools, C++ descubre una interfaz VST3. TypeScript/JavaScript y Python negocian operaciones con una herramienta conocida. La fila DSP representa la renderización de grafos en serie compatibles.

[TypeScript · expandLite](read/es/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/es/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/es/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/es/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/es/sdk/reference/rust/score.md#inspect_score_overview)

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

Vincula los materiales de entrada, el intervalo editable y las propuestas recibidas. El registro de adopción identifica cuál se incorporó al proyecto. [Ver guía](read/es/sdk/reference/python/generation.md)

<a id="tools"></a>

### OSTF Tools

Este borrador opcional cubre el descubrimiento, la negociación de capacidades y las propuestas de edición. Los cambios confirmados quedan en la partitura. Plugin Context y el descubrimiento VST3 tienen contratos propios. [Ver guía](read/es/sdk/reference/python/tools.md#negotiate_draft_tool)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

Consulta las versiones y operaciones que declara una implementación. Las evidencias recogen lo observado con entradas concretas. [Ver guía](read/es/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

Conserva los bytes originales, calcula hashes y consulta diagnósticos. Cada operación indica sus versiones, límites y errores. [Ver guía](read/es/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/es/spec/6.0/SPECIFICATION.md) · [Familias de formatos y migración](read/es/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)
