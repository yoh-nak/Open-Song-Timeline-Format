<a id="changelog"></a>
# Historial de cambios

[![English](../../images/nav/lang-en.svg)](../en/CHANGELOG.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/CHANGELOG.md) [![Español](../../images/nav/lang-es.svg)](CHANGELOG.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/CHANGELOG.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../CHANGELOG.md)


[SDK 1.1.29](docs/releases/SDK-1.1.29.md) · OSTF 6.0.0

[SDK 1.1.28](docs/releases/SDK-1.1.28.md) · OSTF 6.0.0

[ostf_separation_planar_v1](sdk/source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64, host offline C y módulo cargado dinámicamente con bibliotecas compartidas y estáticas. Mono/stereo HPSS y pitch-comb, progreso y cancelación. No hay prueba DAW o VST3.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · En el ejemplo Python --refine-harmonics, los falsos cambios cayeron de 16 a cero en 64 mezclas sintéticas de 80 a 200 ms. Los 16 controles de desintegración en solitario corrigieron ± 25 % de compensación.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · El ejemplo Python --refine-harmonics redujo cambios falsos de guía de 16 a 0 en 32 mezclas sintéticas. A través de cuatro tomas de otro cantante, el error objetivo cayó en 7 de 8 casos detubados en comparación con la guía no corregida.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · El ejemplo Python añade:refine-harmonics. El error objetivo cayó en todos 24 Casos de estudio en cuatro VocalSet vocales. Respaldo de las fugas aumentado hasta 2.49 dB.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 anteriores a la liberación](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · El ejemplo Python de fase estable/3 acepta parcelas estables con decadencia exponencial. Las correcciones de un offset de +25 % en un tono sintético de 220 Hz aumentaron de 6 a 12 de 12 casos. No se produjeron correcciones falsas en 96 pruebas vecinas.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · El ejemplo Python utiliza la fase 2 estable para reducir las falsas correcciones. Con un objetivo de 220 Hz y un vecino de 218 o 222 Hz, los cambios en la guía correcta cayeron de 30 a 0 a 48 casos.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Refinación de guía opcional en el ejemplo Python. Para un tono de 220 Hz con acompañamiento de 277 Hz, el error objetivo cayó en ±25 y ±50 centavos. La huelga residual se mantuvo en el marco 72000 con 95.83% de amplitud pico. Cuatro vocales VocalSet a los +25 centavos no cambiaron. No hay seguimiento continuo ni identificación de instrumentos.

[Extracción guiada por Pitch](sdk/source-separation/README.md#pitch-guided) · [Separación de la fuente 2026.12.20-rc.3](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). Tres particiones coinciden en hosts de Windows x64 C compartidos y estáticos. Medida cuatro VocalSet extractos. Unison and harmonics pass. No hay aislamiento de instrumentos, otro OS o DAW calificación.

[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](docs/releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)


## SDK 1.1.26

Unifica entre las implementaciones del SDK los diagnósticos de audio conservado y de vinculaciones opacas de OSTFP. [Liberación de notas](docs/releases/SDK-1.1.26.md)

## SDK 1.1.25

Mejora el diagnóstico de apertura de OSTFP y añade vistas previas de Notation y pruebas de saltos CLAP en hosts independientes. [Liberación de notas](docs/releases/SDK-1.1.25.md)

## SDK 1.1.24

Añade la reconstrucción verificada de OSTFP, la comprobación de audio trasladado, la comparación de callbacks CLAP en dos hosts y nuevas funciones de Notation en vista previa. [Liberación de notas](docs/releases/SDK-1.1.24.md)

## SDK 1.1.23

Añade diagnósticos y pruebas de recuperación de OSTFP, edición preliminar de Notation y evidencias de reproducción de cadena lateral CLAP. [Liberación de notas](docs/releases/SDK-1.1.23.md)

## SDK 1.1.22

Añade verificación de recursos externos OSTFP, ejemplos de revisión de preescucha guardada y vistas previas independientes de efectos y análisis con Portable DSP. [Liberación de notas](docs/releases/SDK-1.1.22.md)

## SDK 1.1.21

Añade comprobaciones independientes de recuperación de presets OSTFP, diagnóstico de esperas en Windows y ejemplos preliminares de efectos Portable DSP. [Notas de lanzamiento](docs/releases/SDK-1.1.21.md)

## SDK 1.1.20

Añade recuperación de presets obligatorios en varias plataformas, evidencia de reproducción CLAP y un ejemplo WAV independiente de ecualización paramétrica. [Notas de lanzamiento](docs/releases/SDK-1.1.20.md)

## SDK 1.1.19

Añade ejemplos de entrega de estado nativo y audio conservado de OSTFP, comprobaciones de orden y presets CLAP y un procesamiento de señales muy bajas más eficiente en el compresor. [Notas de lanzamiento](docs/releases/SDK-1.1.19.md)

## SDK 1.1.18

Localiza autorizaciones externas inválidas, colisiones de ID y hashes mal formados al abrir OSTFP y comprueba la recuperación de varios recursos. [Notas de lanzamiento](docs/releases/SDK-1.1.18.md)

## SDK 1.1.17

La vista previa de apertura mejora los diagnósticos del Comp guardado y verifica la recuperación de preajustes opcionales en C, Python y JavaScript. [Liberación de notas](docs/releases/SDK-1.1.17.md)

## SDK 1.1.16

Añade identidades del audio guardado a la apertura preliminar de Package C y mejora los diagnósticos del conversor. Incluye funciones preliminares de edición de melodías y separación de audio sin conexión. [Notas de la versión candidata](docs/releases/SDK-1.1.16.md)

## SDK 1.1.15

Añade la apertura verificada de OSTFP mediante Package C y diagnósticos de apertura coherentes en C, Python y JavaScript. [Liberación de notas](docs/releases/SDK-1.1.15.md)

## SDK 1.1.14

Añade la entrega revisada de audio conservado y estado nativo, una referencia de reproducción con revisión y Deshacer, y una captura independiente del DAW al aplicar, reabrir y deshacer. [Liberación de notas](docs/releases/SDK-1.1.14.md)

## SDK 1.1.13

Añade material reproducible de aceptación de reproducción en dos hosts para presets obligatorios de OSTFP, un control de activación tardía y observaciones acotadas de actividad del callback. [Liberación de notas](docs/releases/SDK-1.1.13.md)

## SDK 1.1.12

Añade pruebas de recuperación y retirada de presets OSTFP, comprobación DSP offline vinculada a los medios revisados y un paquete de aceptación para dos sesiones DAW guardadas. [Liberación de notas](docs/releases/SDK-1.1.12.md)

## SDK 1.1.11

Añade la verificación del archivo OSTFP revisado, la comprobación offline sin PCM en los SDK de scripts y la comprobación del compresor en la ABI C 1 de Portable DSP. [Liberación de notas](docs/releases/SDK-1.1.11.md)

## SDK 1.1.10

Añade un resumen verificado de la partitura en Package C, Python y JavaScript, con diagnósticos de audio conservado y restauración de instrumentos. [Liberación de notas](docs/releases/SDK-1.1.10.md).


## SDK 1.1.9

Mejora los diagnósticos de apertura OSTFP y renderizados conservados. Añade al informe de distribución las evidencias de edición, reapertura y deshacer entre hosts. [Liberación de notas](docs/releases/SDK-1.1.9.md).

## SDK 1.1.8

Los informes de apertura OSTFP incluyen las versiones declaradas y diagnósticos más precisos de recuperación. Los hosts independientes reproducen el WAV guardado y Portable DSP añade pruebas de la cadena estéreo preparada. [Liberación de notas](docs/releases/SDK-1.1.8.md).

## SDK 1.1.7

La vista previa de Package C mantiene disponible la vista general de la partitura verificada durante la recuperación de recursos externos y diagnostica referencias obsoletas a la partitura y a Production. Tras verificar el preajuste revisado, el anfitrión de referencia JavaScript escribe el mismo WAV guardado que el anfitrión Python. [Liberación de notas](docs/releases/SDK-1.1.7.md).

## SDK 1.1.6

La vista previa de apertura de Package C informa sobre las versiones de OSTFP, la identidad del archivo y la disponibilidad por operación. Las pruebas de referencia cubren la recuperación de presets obligatorios y opcionales, los hashes discordantes y los diagnósticos de partitura y canales de Production Session. [Liberación de notas](docs/releases/SDK-1.1.6.md).

## SDK 1.1.5

El host JavaScript de Tools aplica las ediciones de velocidad revisadas en OSTFP tras recuperar recursos. La aceptación entre hosts cubre guardar, volver a abrir y deshacer. El ejemplo de instrumento comprueba el audio tras reabrir y se conservan las pruebas de tiempo de CLAP rechazadas. [Liberación de notas](docs/releases/SDK-1.1.5.md).

## SDK 1.1.4

La vista previa de Tools prepara cambios de velocidad revisados después de recuperar los recursos de un OSTFP. El host Python demuestra la aceptación, el guardado, la reapertura y la operación de deshacer. Gain CLAP restaura la configuración de coma flotante del host tras procesar muestras subnormales. [Liberación de notas](docs/releases/SDK-1.1.4.md).

## SDK 1.1.3

Los lectores del alcance de edición de Tools admiten copias autorizadas de recursos externos en los paquetes de edición e informan las revisiones del paquete y sus documentos complementarios tras la recuperación.

Los hosts de referencia de Tools para JavaScript y Python verifican los archivos seleccionados por la aplicación e indican las revisiones pendientes antes de solicitar una propuesta.

## SDK 1.1.2

La herramienta de aceptación de audio conservado puede reproducir la recuperación de un preajuste obligatorio contra dos sesiones de DAW grabadas y avisar de un hash de archivo o registro obsoleto. [Liberación de notas](docs/releases/SDK-1.1.2.md).

## SDK 1.1.1

Los anfitriones de referencia de JavaScript y Python pueden revisar el OSTFP seleccionado tras recibir los archivos externos requeridos. La revisión verifica el hash del archivo original y actualiza cada decisión. [Liberación de notas](docs/releases/SDK-1.1.1.md).

## SDK 1.1.0

SDK 1.1.0 conserva las operaciones estables y añade ejemplos de adopción para verificar capacidades, transacciones provisionales de Tools, transferencia de recursos y preajustes y comprobaciones de Portable DSP. [Liberación de notas](docs/releases/SDK-1.1.0.md).

## SDK 1.0.0

El SDK 1.0.0 define nueve operaciones estables en TypeScript, JavaScript y Python y añade la importación de repeticiones finitas de MusicXML en proyectos OSTFP compatibles a TypeScript y JavaScript. Véanse las [notas de la versión](docs/releases/SDK-1.0.0.md).

## SDK 0.15.0

El SDK 0.15.0 incorpora la importación de repeticiones finitas de MusicXML en TypeScript y JavaScript y amplía los ejemplos WAV de Portable DSP. Consulta las [notas de la versión](docs/releases/SDK-0.15.0.md).

## SDK 0.14.0

El SDK 0.14.0 añade diseño de filtros de estantería de graves y agudos y amplía las comprobaciones de compatibilidad. Consulta las [notas de la versión](docs/releases/SDK-0.14.0.md).

## SDK 0.13.2

El SDK 0.13.2 añade comprobaciones de declaraciones TypeScript, valores predeterminados de métodos Python y registros de transacciones de OSTF Tools. Consulta las [notas de la versión](docs/releases/SDK-0.13.2.md).

## SDK 0.13.1

SDK 0.13.1 refuerza la verificación de distribución y compatibilidad de las interfaces públicas existentes. Consulta las [notas de la versión](docs/releases/SDK-0.13.1.md).

## SDK 0.13.0

Esta versión abarca las API agrupadas, la importación parcial de MusicXML, Project Sync, la recuperación de transacciones de edición y las pruebas de interoperabilidad de Portable DSP. Consulta las [Notas de la versión SDK 0.13.0](docs/releases/SDK-0.13.0.md).

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## Situar un límite de audio con el tempo guardado

Para alinear la onda con la versión guardada, pasa los bytes originales de Core a ostfElapsedSourceSampleFrames. A 480 ticks por negra, 120,1 BPM y 44 100 Hz, el primer tick dura exactamente 55125/1201 fotogramas de audio. En Rust, elapsed_sample_frames da la misma fracción. Si el editor C++ ya cambió el tempo en memoria, usa ostfElapsedSampleFrames con ese resumen para medir el valor editado.

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## Medir una selección en tramas de audio

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

<a id="save-a-lite-song-as-ostfl"></a>
## Guardar una canción Lite como .ostfl

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

[D6-112](spec/6.0/SPECIFICATION.md#lite-filename)

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Mostrar la duración de una selección en un editor Rust

El archivo usa 960 ticks por negra. El primer pulso a 62,5 BPM dura 0,96 segundos y el siguiente a 125 BPM dura 0,48 segundos. Al seleccionar ambos, la vista previa de Rust devuelve 1,44 segundos. El cálculo utiliza posiciones del score de origen. Las repeticiones del plan tienen posiciones de reproducción propias.

`elapsed_score_seconds(&score, start_tick, end_tick)`

Indica un ScoreOverview leído y los ticks de inicio y fin. El cambio de tempo en el inicio se aplica de inmediato y el del final corresponde a la siguiente selección. Un intervalo vacío dura cero. Si el intervalo tiene longitud, debe haber un tempo activo al inicio. Los intervalos invertidos, las tablas inválidas y los resultados no finitos producen un diagnóstico.

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs)

<a id="keep-the-source-uri-when-the-musician-switches-songs"></a>
## Conservar el URI de origen al cambiar de canción

En un editor JavaScript, el músico puede abrir otra canción durante una conversión a Lite. El informe conserva los URI de entrada y salida del inicio de la exportación, aunque el host los proporcione mediante getters. La huella de origen indica a qué canción corresponde la secuencia resultante.

<a id="choose-an-export-by-its-input-file"></a>
## Elegir la exportación según el archivo abierto

Antes de mostrar la opción de exportar, lee el perfil de capacidades del SDK instalado. Elige la oferta Core para un score independiente y la oferta OSTFP para un proyecto. Ambas tienen un alcance limitado. Comprueba la entrada seleccionada y el informe de conversión antes de compartir los acordes.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

<a id="keep-the-original-song-when-a-lite-export-is-refused"></a>
## Conservar la canción original si se rechaza la exportación Lite

JavaScript y Python exportaron los cuatro acordes del score en music/rehearsal.ostf y registraron cada omisión autorizada. Las pruebas rechazaron omitir idiomas sin permiso, un ID de proyecto distinto y un documento adicional. Cada implementación calcula la huella sobre sus propios bytes de salida. Los tipos de TypeScript permiten consultar las omisiones del informe en modo estricto.

`0.12.0-dev.0` · `0.12.0.dev0`

Si se rechaza la proyección, captura LiteCollapseError y lee su informe. La identidad de origen abarca todo el Core, incluidos los campos cuya omisión se autorizó. Las pérdidas señalan el contenido restante que no se puede representar. No se declara salida. Las selecciones de omisión inválidas y los límites de bytes o eventos conservan su propio diagnóstico.

[De Core a Lite](../../guides/es/score.md#lite-projection)

<a id="sdk-0110-release-candidate"></a>
## Versión candidata del SDK 0.11.0

[SDK 0.11.0](docs/releases/SDK-0.11.0.md)

El resultado incluye el error máximo absoluto o RMS en amplitud normalizada, las cantidades de cuadros y canales, y la frecuencia de muestreo. La comprobación de consistencia contrasta el valor, la unidad y el dominio de la observación registrada.

[PCM](../../guides/es/audio.md#pcm-depth) · [API](sdk/API_REFERENCE.md)

<a id="sdk-0100-release-candidate"></a>
## Versión candidata del SDK 0.10.0

[SDK 0.10.0](docs/releases/SDK-0.10.0.md)

Los hosts TypeScript/JavaScript y Python pueden elegir serial-dsp-tanh para procesar señales mono o estéreo. Con drive, ceiling y mix iguales a uno, la trama +1 y −1 produce aproximadamente +0,761594 y −0,761594. Se conservan la llamada y los formatos Portable DSP existentes.

[PCM](../../guides/es/audio.md#soft-saturation) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="sdk-090-in-development"></a>
## SDK 0.9.0 en desarrollo

El renderizador DSP en serie permite aplicar recorte duro estático a audio decodificado. Las llamadas de ganancia y retardo conservan su firma. El anfitrión puede consultar la nueva oferta antes de elegir el efecto.

[SDK 0.9.0](docs/releases/SDK-0.9.0.md) · [PCM](../../guides/es/audio.md#hard-clip) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="sdk-080-in-development"></a>
## SDK 0.8.0 en desarrollo

El SDK en desarrollo lee eventos MIDI en un intervalo del tiempo de origen, comprueba archivos elegidos por el anfitrión según el ID del recurso y migra archivos Core 5.4 admitidos a Core 6.0 con sus recursos. El límite de tamaño se aplica a la entrada y al resultado final. Daybreak conserva el archivo Core justo en el límite y el WAV original. Las aplicaciones existentes pueden seguir usando sus llamadas y archivos.

[SDK 0.8.0](docs/releases/SDK-0.8.0.md) · [Core](sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Core 5.4 → 6.0](sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Eficiente intercambio](../../guides/es/workshop.md#exchange)

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [API](sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

## OSTF SDK 0.7.0

El SDK 0.7.0 añade una consulta de fonemas y un tipo de evento en ambos lenguajes. Los archivos y las llamadas existentes no requieren migración. OSTF 6.0.0 y las versiones preliminares de C++ y Rust conservan su alcance publicado.

[Leer la consonante que precede a una nota](docs/releases/SDK-0.7.0.md)

## OSTF SDK 0.6.0

El SDK 0.6.0 añade una consulta y dos tipos de resultado a ambos lenguajes. Las llamadas existentes siguen funcionando. Se conservan los campos publicados de OSTF 6.0.0 y el alcance de las versiones preliminares de C++ y Rust.

[Leer la letra de un pasaje vocal](docs/releases/SDK-0.6.0.md)

## SDK 0.5.0

La consulta de ventana de rendimiento existente en TypeScript/JavaScript y Python ahora sigue las partes de visita fixas y silenciosas por pista. Los llamadores anteriores mantienen los mismos seis parámetros y el tipo de resultado. Los llamadores que tratan un default silencioso como no apoyados pueden ahora recibir una lista vacía exitosa. Utilice el `core-visit-part-note-window` Ofrece la detección de este comportamiento. El conjunto de símbolos públicos es inalterado. [Liberación de notas](docs/releases/SDK-0.5.0.md)

## SDK 0.4.0

Novedades `readCoreVisitNoteWindow` / `read_core_visit_note_window` Y el `CoreVisitNote` Tipo de resultado. Leer las barras repetidas y las notas de Comp materializadas específicas de Visit sobre el reloj de rendimiento. Las APIs existentes de fuente Core y Lite mantienen su comportamiento original. Los inmigrantes no necesitan migración. No se ha eliminado ni renombrado ninguna API pública. OSTF sigue siendo 6.0.0. [Liberación de notas](docs/releases/SDK-0.4.0.md)

## SDK 0.3.0

Añadió selección limitada de notas de fuente-tick a través de las pistas de Core 6.0.0 y Comps materializados activos en JavaScript/TypeScript y Python. Añadió las referencias de API públicas ilustradas para todas las cinco vistas lingüísticas, con un alcance de preview nativo. [Liberación de notas](docs/releases/SDK-0.3.0.md)

<a id="sdk-020--2026-11-30-japan"></a>
## SDK 0.2.0 · 2026-11-30 (Japón)

- Leer standalone Lite 1.0.0 melodía notas sobreplata un intervalo de canción-tick con `readLiteNoteWindow` o `read_lite_note_window`. El ejemplo y el diagrama de piano-roll utilizan la misma entrada de dos bares.
- OSTF 6.0.0 y todos los esquemas de intercambio conservan sus versiones publicadas. [SDK Noticias de Liberación](docs/releases/SDK-0.2.0.md)

<a id="ostf-600-and-sdk-010--2026-11-30-japan"></a>
## OSTF 6.0.0 y SDK 0.1.0 · 2026-11-30 (Japón)

- Core 6.0.0 es un par con OSTFP Manifest 2.0.0. La edición incluye la versión escrita 5.4.0, documentos de 19 familias y define nueve combinaciones de compañeros activos en seis roles. El catálogo offline contiene 18 esquemas y una referencia de campo.
- Los paquetes TypeScript y Python abren puntuaciones y proyectos independientes, mantienen bajos originales, resuelven activos declarados, crean proyectos de puntuación única y implementan editorias limitadas, validación y migración. Los perfiles de referencia y implementación de operaciones identifican el alcance apoyado. C++ y Rust tienen vínculos de preview separados.
- Generative Music 1.2.0 tiene como objetivo una snapshot musical sin historia. Reproducibilidad 1.1.0 y Sesión Distribuida 0.8 conservan el informe heredado, la autoridad y las estructuras de eventos para los nuevos datos 6.0. Las observaciones y eventos más antiguos conservan sus sujetos originales.
- Los archivos de fuentes incluyen una base pinada, comisión de fuentes, edición y versión independiente de SDK, lista de miembros y checksums. El archivo npm y la rueda de Python están disponibles desde el lanzamiento de GitHub. C++ y Rust como previstas de fuente.

[Descarga la liberación](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [Liberación de notas](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

[Specification](spec/6.0/SPECIFICATION.md) · [Operaciones de SDK apoyadas](sdk/API_REFERENCE.md) · [Migración y pérdida](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="development-history"></a>
## Historia del desarrollo

- Prepare y hash-match el árbol de referencia local OSTF 5.4.0.
- Añade metadatos de Core 5.4.0 limitados/inspección de bit original, inspección local-prefix de OSTFP y ejemplos de conservación de Core en ambos SDKs.
- Diseñar los límites de validación y conversión resultantes y registrar las lacunas de implementación M1.

- Añade el inventario de OSTFP Manifest 1.4.0 limitado, los bajos de miembro verificados por checksum y la resolución vinculante local en ambos SDKs.
- Añadir la validación de referencia de canción y la proyección solo de puntuación con una lista de omisión de miembro.
<a id="starter-010--2026-11-26"></a>
## Paquete inicial 0.1.0 — 2026-11-26

- Conservar el archivo de publicación exacto de OSTF 5.4.0 y registrar sus identidades de fuente/membro.
- Establecer un proyecto de OSTF 6.0 alcance, herencia, arquitectura, migración y decisiones de versión.
- Añade instrucciones concisas del proyecto Codex, promptos de inicio/resumen japoneses y un plan de implementación gradual.
- Añade una versión independiente de la plataforma de desarrollo de TypeScript/Python para la identidad y diagnósticos de byte limitados.
- Mapa de todas las 17 operaciones SDK conceptuales para el trabajo de implementación en etapa con un alcance explícito no apoyado.
- Define la integración gradual de OSTF Studio, el mantenimiento de la documentación y el informe separado de especificaciones/reporte de liberación de SDK.
- Ofrece una herramienta de extracción de base local y una herramienta de envasado de archivo de fuente.
- No grabar ninguna instalación de SDK, construcción, verificación de impresión, validación del esquema, pruebas, rendimiento, ejecución de la IA o publicación remota durante la preparación.

Esta entrada describe un starter de desarrollo, no una versión completa de OSTF 6.0.
