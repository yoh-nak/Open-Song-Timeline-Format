# Madurez por función

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← Catálogo](README.es.md) · [Tablas de compatibilidad](compatibility.es.md)

<!-- Generated from sdk/features/daw.json and maturity.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[Cobertura de funciones de una DAW](#daw) · [Madurez y pruebas por función](#details)

<a id="daw"></a>
## Cobertura de funciones de una DAW

**24 funciones** · Directo **5** · Parcial **10** · Ejemplo **5** · Anfitrión **4**

Se incluyen módulos de instrumentos y DSP compilados aparte. El SDK ofrece lectura y escritura de partituras y procesamiento de audio. El anfitrión gestiona la grabación, el reloj y la mezcla multipista.

Directo cubre el proceso principal bajo las condiciones indicadas. Parcial cubre una etapa. Ejemplo indica un flujo de referencia. Anfitrión indica que no se verificó la función principal en el SDK.

El recuento solo incluye las funciones elegidas. No mide esfuerzo ni porcentaje de desarrollo de una DAW. Cada función enlaza a sus pruebas.

| Función de la DAW | Cobertura | Qué ofrece el SDK | Qué aporta el anfitrión |
|---|---|---|---|
| [Abrir y guardar OSTFP](../SCOPE.json) | Directo | Lee partituras y recursos y guarda cambios compatibles. | Selector y guardado automático |
| [Transporte y bucles](../reference/python/sessions.md#inspect_score_performance_plan_route) | Parcial | Resuelve repeticiones y saltos guardados. | Reloj, búsqueda y control del bucle |
| [Grabación multipista](../../examples/sdk/effects-host/FEATURES.tsv) | Anfitrión | El ejemplo WASAPI prueba salida. No consta captura multipista. | Entrada, armado, monitorización y escritura |
| [Grabación MIDI en vivo](../reference/python/score.md#read_core_midi_event_window) | Anfitrión | Lee eventos guardados en Core. Sin captura en vivo verificada. | Puertos, marcas de tiempo y compensación |
| [Editor de piano](../reference/python/score.md#read_core_note_window) | Parcial | Lee tono e intervalos completos de las notas superpuestas. | Cuadrícula, edición con ratón y escucha |
| [Intercambio de archivos MIDI](singing.es.md#midi) | Ejemplo | Ejemplo Python de SMF 1 para voces monofónicas. | Importación polifónica general y asignación de pistas |
| [Cuantización y swing](notation.es.md#swing-quantize) | Ejemplo | Ejemplo de una voz con intensidad ajustable y límites de cuadrícula. | Selección multipista y preescucha |
| [Mapas de tempo y compás](notation.es.md#xml-status) | Parcial | Importa tempo inicial de MusicXML. El ejemplo SMF intercambia cambios de tempo y compás. | Curvas, sincronización y metrónomo |
| [Edición de clips de audio](../reference/python/archive.md#stage_ostfp_native_audio_region_crop) | Parcial | Prepara movimientos y recortes sin modificar el WAV vinculado. | Forma de onda, fundidos cruzados y confirmación |
| [Selección de tomas](../reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) | Parcial | Propone una toma o silencio para una repetición sin alterar las demás. | Carriles, escucha y empalmes |
| [Estiramiento y ajuste temporal](pitch.es.md#audio-editing) | Anfitrión | Hay ventanas de análisis. No se verificó un motor de ajuste general. | Marcadores y motor de estiramiento |
| [Transposición mono sin conexión](../portable-dsp/FEATURES.tsv) | Directo | Procesa PCM16 mono mediante la ABI de tono. | Selección de intervalos y datos de tono |
| [Deshacer y rehacer](score.es.md#arrangement) | Ejemplo | El ejemplo SQLite recupera el historial de arreglos tras reiniciar. | Historial común de todos los editores |
| [Síntesis de teclado](effects.es.md#keys) | Directo | Keys ABI 1 genera bloques y restaura estado en Windows x64. | Programación MIDI y plazos del dispositivo |
| [Muestreador y pads](../FEATURES.tsv) | Anfitrión | Lee recursos del paquete. Sin muestreador general verificado. | Zonas, capas de velocidad y voces |
| [Mezclador de canales](effects.es.md#dsp-status) | Parcial | Aplica ganancia y suaviza cambios por bloques. | Suma, ley panorámica, solo y silencio |
| [Buses, envíos y cadenas laterales](../reference/python/audio.md#render_portable_dsp_serial) | Parcial | El compresor en serie admite una señal de detección externa. | Rutas de bus, retornos y compensación |
| [Efectos de inserción en serie](../../examples/sdk/serial-dsp/stable.md#serial.es) | Directo | Procesa PCM compatible con una cadena de efectos admitidos. | Elegir la cadena y aportar búferes |
| [Automatización de parámetros](../reference/python/archive.md#insert_ostfp_device_automation_point) | Parcial | Edita puntos escalonados de dispositivos en ticks de OSTFP. | Grabar gestos, interpolar y programar |
| [Complementos externos](compatibility.es.md#hosts) | Ejemplo | Anfitriones de referencia para configuraciones VST3, CLAP y AUv3 concretas. | Exploración, aislamiento y pruebas por producto |
| [Medición de sonoridad y espectro](../portable-dsp/FEATURES.tsv) | Directo | Medidores C++17 analizan las muestras recibidas. | Elegir puntos de medida y dibujar indicadores |
| [Congelación de pistas](../reference/python/archive.md#stage_draft_track_freeze) | Parcial | La API en borrador guarda audio verificado y conserva el origen. | Renderizar y cambiar la fuente de reproducción |
| [Mezcla final y exportación WAV](compatibility.es.md#formats) | Parcial | El DSP en serie genera PCM. Hay ejemplos de escritura WAV sin conexión. | Renderizar pistas, mezclar buses, gestionar colas y codificar |
| [Exportación por pistas](../../examples/sdk/offline-singing/native-stems.md) | Ejemplo | Ejemplo Node y C# con dos pistas vocales sintetizadas. | Seleccionar y exportar pistas o buses por lotes |

<a id="details"></a>
## Madurez y pruebas por función

Cada función enlaza a sus pruebas. La clasificación solo cubre la interfaz y el entorno indicados. Texto con asistencia automática.

[Partituras y proyectos](#area-files) · [Notación y edición](#area-notation) · [Arreglos y generación](#area-arrangement) · [Instrumentos y DSP](#area-sound) · [Tono y edición de audio](#area-pitch) · [Síntesis vocal](#area-voice) · [Análisis y separación](#area-analysis) · [Tools y anfitriones](#area-tools)

- El alcance estable cubre contratos garantizados. El soporte limitado cubre extensiones implementadas con restricciones.
- La vista previa puede cambiar. La versión candidata se distribuye para evaluación. Experimental indica un prototipo. El ejemplo de referencia solo cubre la muestra.
- Sin soporte indica que falta una implementación apta. Fuera de alcance indica una exclusión expresa. Una raya (—) indica que faltan datos.

<a id="area-files"></a>
## Partituras y proyectos

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Entrada y salida de partituras y proyectos](../SCOPE.json) | Alcance estable | TypeScript y Python. La garantía solo cubre los nueve contratos del SDK 1.0. |
| [Lectura nativa de OSTFP (Package C)](../FEATURES.tsv) | Alcance estable | ABI 1 cubre la identidad del archivo, los recursos externos y el resumen verificado de la partitura. Las operaciones completas tienen contratos propios. |
| [Lectura OSTFP · C++](../cpp/README.md#ostfp-stable-reading) | Alcance estable | Compatibilidad de código para validar y leer partituras dentro del perfil admitido. |
| [Lectura OSTFP · Rust](../rust/README.md) | Alcance estable | Contrato de código de solo lectura para paquetes compatibles. Sin ABI binaria estable. |
| [OSTF Lite](../reference/README.es.md#lite-stable-scope) | Alcance estable | Conversión de Lite 1.0 a Core y exportación acotada desde Core y OSTFP en TypeScript, JavaScript y Python. Revisa las omisiones antes de guardar. |
| [Intervalos de notas Lite](../API_REFERENCE.md#read-a-lite-note-window) | Alcance estable | TypeScript, JavaScript y Python devuelven las notas completas que se solapan con un intervalo semiabierto de ticks de Lite 1.0.0. |
| [Estado del complemento en OSTFP](../typescript/FEATURES.tsv) | Alcance estable | Sustitución y reapertura estables de un estado VST3, CLAP o AU vinculado localmente en OSTFP. La restauración y reproducción son independientes. |
| [Evaluación de restauración nativa](../python/src/ostf_sdk/FEATURES.tsv) | Alcance estable | Comprueba el archivo, el dispositivo, el motor y el estado guardado antes de restaurar. El anfitrión aplica y verifica el estado. |
| [Verificación de PCM](../typescript/FEATURES.tsv) | Alcance estable | TypeScript, JavaScript y Python verifican el informe guardado, la identidad íntegra de los recursos y su origen dentro o fuera del paquete. |

<a id="area-notation"></a>
## Notación y edición

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Intercambio MusicXML](notation.es.md#xml-status) | Alcance estable | Tempo inicial en Core y una repetición finita con mapa de compases en Core u OSTFP. Sin MXL ni exportación. |
| [Diseño de partituras](../score-layout/FEATURES.tsv) | Vista previa | Coordenadas de un pentagrama y compás. Sin garantía de maquetación completa. |
| [Notación de melodías](../../examples/sdk/notation-melody/stable.md#melody.es) | Alcance estable | Una voz en 4/4 con rejilla de corcheas. Crear, sustituir y reabrir con ligaduras y silencios. TypeScript y Python, Windows x64, 159 casos. Opciones con alcance limitado. |
| [Agrupación métrica](../grouped-meter/FEATURES.tsv) | Vista previa | Python y JavaScript calculan grupos métricos. Probado en consola de Windows. |
| [Silencios de varios compases](../multi-rests/FEATURES.tsv) | Vista previa | Silencios agrupados. Apertura y división por tick de reproducción con visitas fijas en una parte. |
| [Sugerencias de silencios múltiples](../typescript/FEATURES.tsv) | Vista previa | Opción v1 en TypeScript y Python. Las sugerencias conservan la partitura. |
| [Edición de notas y acordes](../FEATURES.tsv) | Ejemplo de referencia | Ejemplos de Python para notas y voces de acordes en partituras Core compatibles. |
| [Edición de frases](notation.es.md#delete) | Ejemplo de referencia | Ejemplos Python para una voz. Publicar el ZIP no amplía la garantía del SDK. |
| [Cuantización rítmica](notation.es.md#swing-quantize) | Ejemplo de referencia | Una voz con intensidad y swing. Las posiciones deben caber en la cuadrícula de notación. |
| [Seguimiento de la reproducción](notation.es.md#playhead) | Ejemplo de referencia | Relaciona repeticiones con notas de una voz. Sin prueba visual en DAW. |
| [Reconocimiento de partituras](notation.es.md#recognition) | Experimental | Candidatos a partir de PDF y PNG. Sin verificar escáner ni DAW. [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |

<a id="area-arrangement"></a>
## Arreglos y generación

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Validación de propuestas generadas](../../examples/sdk/generation-validation/README.md#validation.es) | Alcance estable | Python y TypeScript garantizan el orden, la gravedad y las referencias de siete diagnósticos de propuestas inspeccionadas. El anfitrión decide si las aplica. |
| [Generación de arreglos](score.es.md#arrangement) | Experimental | Comparación y deshacer en anfitrión de referencia. Sin verificar IA externa ni DAW. |
| [Acompañamiento rítmico](../../examples/sdk/scoped-generation/README.md#groove) | Experimental | El receptor comprueba ataques de batería y permite deshacer. Sin DAW ni prueba auditiva. |

<a id="area-sound"></a>
## Instrumentos y DSP

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Instrumentos Keys](effects.es.md#keys) | Alcance estable | Windows (x64), C ABI 1, bloques y restauración KeysState 1. Se excluyen los plazos en tiempo real. |
| [Sintetizador sinusoidal](../portable-dsp/FEATURES.tsv) | Vista previa | Voces individuales y grupos en C++17. Síntesis por software probada en Windows. |
| [DSP en serie](../../examples/sdk/serial-dsp/stable.md#serial.es) | Alcance estable | TypeScript y Python · Portable DSP 1.0.0 desde cero, mono o estéreo sin conexión. Windows x64, 50 casos por versión en SDK 1.1.27 y desarrollo. Se excluyen la ABI nativa y el tiempo real. |
| [Procesamiento DSP por bloques](effects.es.md#dsp-status) | Vista previa | Consulta la biblioteca instalada. El ejemplo estéreo con ABI C divide paquetes por planos y restaura el estado en pausa con audio y eventos guardados. |
| [Filtros y ecualización](compatibility.es.md#dsp) | Vista previa | Se preparan los coeficientes antes de procesar los bloques. |
| [Dinámica](compatibility.es.md#dsp) | Vista previa | Compresión enlazada con entrada lateral mono o estéreo. Los canales dependen del efecto. |
| [Retardo estéreo](effects.es.md#delay) | Vista previa | Retardo alternado con mezcla y realimentación variables. Pruebas a 44,1 y 48 kHz sin conexión. |
| [Reverberación sin conexión](../portable-dsp/FEATURES.tsv) | Vista previa | Hall, Room, Plate e inversa. Los planes de ABI C de los tres primeros usan 48 kHz. |
| [Sonoridad y espectro](../portable-dsp/FEATURES.tsv) | Vista previa | C++17 también analiza estéreo. La cobertura varía entre reproducción y análisis sin conexión. |

<a id="area-pitch"></a>
## Tono y edición de audio

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Procesamiento de tono sin conexión](../portable-dsp/FEATURES.tsv) | Vista previa | Renderizado PCM16 mono mediante ABI de C. Las pruebas de escucha y edición son independientes. |
| [Edición de audio](pitch.es.md#audio-editing) | Experimental | Prototipo de selección y revisión de límites. Renderizado con deformación previsto. |
| [Edición de curvas de tono](pitch.es.md#audio-editing) | Experimental | Python y Node coinciden en 12 extractos WAV. Los extremos fraccionarios requieren redondeo explícito. |
| [Escucha comparativa de tono](pitch.es.md#audition) | Experimental | Solo reproducción silenciada y respuestas simuladas. Sin valoración auditiva. |

<a id="area-voice"></a>
## Síntesis vocal

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Preescucha IPA en WAV](singing.es.md#ipa) | Vista previa | WAV de hasta 60 segundos con tempo fijo e inventario IPA limitado. |
| [Motor interno de canto en Python](../python/src/ostf_sdk/FEATURES.tsv) | Experimental | Implementación interna PCM sin conexión en Windows. Sin API pública de Python. |
| [Motores de canto externos](singing.es.md#singing) | Experimental | Flujo de referencia sin conexión. Requiere CPython para sintetizar. Sin pruebas en tiempo real. |
| [Reproducción vocal híbrida](singing.es.md#hybrid) | Experimental | C++17 y CPython en Windows alternan audio guardado y síntesis sin conexión por voz. |
| [Intercambio de pistas vocales](../../examples/sdk/offline-singing/native-stems.md) | Ejemplo de referencia | Node y C# intercambian dos voces sintetizadas en Windows. Solo se verificaron bloques sin conexión. |
| [Intercambio MIDI vocal](singing.es.md#midi) | Ejemplo de referencia | Ejemplo Python SMF 1 para voces monofónicas. No incluye fonética ni timbre. |

<a id="area-analysis"></a>
## Análisis y separación

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Separación armónica y percusiva](analysis.es.md#separation) | Vista previa | HPSS estima dos componentes sin conexión. No identifica instrumentos. |
| [Extracción guiada por tono](analysis.es.md#attacks) | Vista previa | pitch-comb requiere intervalos y frecuencias. Pueden pasar armónicos de otros sonidos. |
| [Separación con canales independientes](../source-separation/FEATURES.tsv) | Vista previa | El proceso nativo sin conexión usa un búfer por canal y almacena el resultado completo. |
| [Anfitrión de separación por bloques](analysis.es.md#separation-blocks) | Ejemplo de referencia | Anfitrión Python sin conexión, mono y estéreo a 8 kHz. Sin garantía de tiempo real. |
| [Análisis de ataques](analysis.es.md#analysis) | Experimental | Análisis mono sin conexión, filtrado de picos débiles y clasificación de falsos positivos. Sin edición automática. [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [Separación por instrumento](../source-separation/README.md) | Sin soporte | No hay métodos aprobados para instrument-stems. |

<a id="area-tools"></a>
## Tools y anfitriones

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Tools · TypeScript / JavaScript](../typescript/FEATURES.tsv) | Alcance estable | TypeScript/JS · Revisión común más alta, operaciones aptas en orden o null. La ejecución en el anfitrión es independiente. [API](../typescript/README.md#tools-negotiation) |
| [Negociación de Tools · Python](../python/src/ostf_sdk/FEATURES.tsv) | Alcance estable | Revisión común más alta, operaciones aptas en orden o None. No implica autorización ni ejecución. [API](../python/README.md#tools-negotiation) |
| [Anfitrión VST3](hosts.es.md#mac-playback) | Experimental | Dos instancias del mismo producto en anfitriones de referencia de Windows y macOS. |
| [Anfitrión CLAP](compatibility.es.md#hosts) | Experimental | Anfitriones de referencia en Windows y macOS con restauración y uso junto a VST3. |
| [Anfitrión AUv3](compatibility.es.md#hosts) | Experimental | Anfitrión de referencia en macOS junto con CLAP. Sin pruebas registradas de AUv2. |
| [Adaptador AAX](../../docs/DEVELOPMENT_PLAN.ja.md) | Fuera de alcance | Fuera del alcance de Tools. Puede conservarse el identificador de formato. |
