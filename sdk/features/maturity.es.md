# Madurez por función

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← Catálogo](README.es.md) · [Tablas de compatibilidad](compatibility.es.md)

<!-- Generated from sdk/features/daw.json, integration.json, maturity.json and tools-access.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[Leyenda](#legend) · [Estado de integración](#integration) · [Madurez del SDK por función de la DAW](#daw) · [Madurez y pruebas por función](#details)

<a id="status"></a>
## Resumen de estado

◎ cubre compromisos publicados del SDK o una ABI versionada contrastada con un cliente anterior o implementación fija. ◆ indica comparación con SDK 1.1.27 en casos concretos. La fiabilidad en producción se evalúa aparte. R señala una prueba fallida.

Cada fila evalúa un alcance. Una función estable puede tener extensiones experimentales. Las cifras incluyen límites separados y no miden el porcentaje completado.

**Implementación**  ◎ Contrato estable **6** · ◆ Comparado con 1.1.27 **10** · ◐ Soporte limitado **29** · P Vista previa **50** · △ Experimental **34** · E Ejemplo de referencia **48**

**Planes y carencias**  ◇ Previsto **2** ([Solicitudes externas de análisis](#scope-analysis-external) / [Reproducción sincronizada](#scope-network-playback)) · × Sin soporte **1** ([Separación por instrumento](#scope-stems))

**Pruebas y garantías**  ? Sin verificar **16** ([Seguimiento visual en DAW](#scope-playback-verification) / [Escáner y conexión a DAW](#scope-recognition-verification) / [Canción completa a partir de texto](#scope-gen-full-song) / [Conexión a IA externa y DAW](#scope-arrangement-verification) / [Escucha del acompañamiento en DAW](#scope-groove-verification) / [Evaluación auditiva de tono](#scope-audition-verification) / [Pronunciación automática de la letra](#scope-singing-auto-pronunciation) / [Inteligibilidad y naturalidad](#scope-singing-quality) / [Entrada MIDI externa](#scope-midi-device) / [Grabación multicanal externa](#scope-audio-device) / [Reducción automática de ruido con salida de audio](#scope-noise-reduction) / [Extraer la letra del canto](#scope-singing-transcription) / [Pruebas en DAW independientes](#scope-sync-daw) / [Anfitrión AUv2](#scope-auv2) / [Colaboración entre dos equipos](#scope-network-devices) / [Reproducción en editores vocales](#scope-vocal-editor-check)) · ! Sin garantía **3** ([Crate de Rust · ABI del compilador](#scope-rust-abi) / [Keys · plazos en tiempo real](#scope-keys-deadline) / [DSP · reproducción en tiempo real](#scope-dsp-realtime))

**Responsabilidad y alcance**  H Responsabilidad del anfitrión **5** · — Fuera de alcance **2** ([Auditoría PCM y calidad perceptiva](#scope-pcm-quality) / [Adaptador AAX](#scope-aax))

<a id="integration"></a>
## Estado de integración

[Conversión de archivos](#area-conversion) · [Partituras y proyectos](#area-files) · [Piano roll y edición MIDI](#area-midi-editing) · [Notación y edición](#area-notation) · [Generación musical por parte](#area-arrangement) · [Arreglos de varios compases](#area-composition) · [Regeneración selectiva](#area-regeneration) · [Comparación, escucha y adopción](#area-generation-review) · [Transporte, tempo y compás](#area-transport) · [Instrumentos y DSP](#area-sound) · [Tono y edición de audio](#area-pitch) · [Síntesis vocal, pronunciación y reparto](#area-voice) · [Expresión vocal y pruebas de escucha](#area-voice-expression) · [Integración vocal, reproducción y resíntesis](#area-voice-host) · [Análisis de audio, voz y letras](#area-analysis) · [Detección y reducción de ruido](#area-noise) · [Separación de fuentes y exportación WAV](#area-separation) · [Detección y negociación de Tools](#area-tools) · [Edición y guardado con Tools](#area-score-tools) · [Sincronización del proyecto con Tools](#area-project-sync) · [Control de complementos desde Tools](#area-plugin-control) · [Compatibilidad por formato de complemento](#area-plugin-formats) · [Colaboración en red](#area-network)

- **DAW · D En desarrollo (24)**　[Análisis de acordes y escalas](#scope-theory) · [OSTF Lite](#scope-lite) · [Extracción y empaquetado de partituras OSTFP](#scope-package-conversion) · [Intercambio de partitura MIDI · SMF 0/1](#scope-score-midi) · [Exportación ChordPro](#scope-chordpro) · [Exportación estéreo · 7 formatos](#scope-rendered-audio) · [Audio · WAV, AIFF, FLAC](#scope-pcm-exchange) · [Eventos MIDI · SMF 0/1](#scope-midi-events) · [Intercambio de notas DAWproject](#scope-exchange-dawproject) · [Intercambio MusicXML](#scope-musicxml-roundtrip) · [MusicXML 4.0 · importación](#scope-musicxml) · [Intercambio MXL comprimido](#scope-mxl) · [Exportar partitura · OSTF → PDF](#scope-pdf-export) · [Mapas Core de tempo y compás](#scope-core-tempo-meter-map) · [DSP en serie sin conexión](#scope-serial) · [Procesamiento de tono sin conexión](#scope-pitch) · [Renderizado de deformación temporal](#scope-warp-render) · [Motores de canto externos](#scope-singing-host) · [DAW, complementos y tiempo real](#scope-singing-host-verification) · [Intercambio vocal · SVP](#scope-exchange-svp) · [Intercambio vocal · VSQX](#scope-exchange-vsqx) · [Intercambio vocal · USTX](#scope-exchange-ustx) · [Recorte y movimiento de clips de audio](#scope-native-audio-region-edit) · [Selección de Comp de audio para una visita](#scope-audio-visit-comp-selection)
- **DAW · ● Conectado (6)**　[Entrada y salida de partituras y proyectos](#scope-score-io) · [Detección y carga de complementos](#scope-tools-runtime) · [Edición de velocidad de notas](#scope-tool-velocity) · [División de notas](#scope-tool-split) · [Adición de escalas](#scope-tool-scale) · [Anfitrión VST3](#scope-hosts)
- **DAW · ✓ Probado (4)**　[Sintetizador sinusoidal](#scope-sine) · [Procesamiento DSP por bloques](#scope-dsp) · [Filtros y ecualización](#scope-filters) · [Dinámica](#scope-dynamics)
- **Complemento · T Host de prueba (21)**　[OSTF Synth · instrumento CLAP](#scope-instrument-clap) · [Detección y carga de complementos](#scope-tools-runtime) · [Edición de velocidad de notas](#scope-tool-velocity) · [División de notas](#scope-tool-split) · [Adición de escalas](#scope-tool-scale) · [Project Sync · avisos de cambios](#scope-sync-view) · [Lectura de parámetros](#scope-param-list) · [Cambios de parámetros en vivo](#scope-param-write) · [Avisos de cambios de parámetros](#scope-param-notify) · [Automatización por bloque](#scope-param-block) · [Edición de puntos guardados](#scope-param-points) · [Control de varias instancias](#scope-param-pair) · [Guardado y restauración del estado](#scope-param-state) · [Consulta y orden de efectos](#scope-chain-order) · [Inserción de efectos](#scope-chain-add) · [Eliminación de efectos](#scope-chain-remove) · [Sustitución y recuperación](#scope-chain-replace) · [Control desde aplicaciones externas](#scope-tools-client) · [Anfitrión VST3](#scope-hosts) · [Anfitrión CLAP](#scope-clap) · [Anfitrión AUv3](#scope-au)
- **Complemento · ✓ Probado (4)**　[Sintetizador sinusoidal](#scope-sine) · [Procesamiento DSP por bloques](#scope-dsp) · [Filtros y ecualización](#scope-filters) · [Dinámica](#scope-dynamics)
- **Complemento · D En desarrollo (2)**　[Motores de canto externos](#scope-singing-host) · [DAW, complementos y tiempo real](#scope-singing-host-verification)
- **Dispositivo externo · ◇ Previsto (18)**　[Extracción y empaquetado de partituras OSTFP](#scope-package-conversion) · [Intercambio de partitura MIDI · SMF 0/1](#scope-score-midi) · [Exportación ChordPro](#scope-chordpro) · [Exportación estéreo · 7 formatos](#scope-rendered-audio) · [Audio · WAV, AIFF, FLAC](#scope-pcm-exchange) · [Eventos MIDI · SMF 0/1](#scope-midi-events) · [Intercambio de notas DAWproject](#scope-exchange-dawproject) · [Intercambio MusicXML](#scope-musicxml-roundtrip) · [MusicXML 4.0 · importación](#scope-musicxml) · [Intercambio MXL comprimido](#scope-mxl) · [MusicXML 4.0 · Exportación CLI de Python](#scope-xml-export) · [Reconocimiento · PDF / PNG → OSTF](#scope-recognition) · [Exportar partitura · OSTF → PDF](#scope-pdf-export) · [Intercambio vocal · SVP](#scope-exchange-svp) · [Intercambio vocal · VSQX](#scope-exchange-vsqx) · [Intercambio vocal · VPR](#scope-exchange-vpr) · [Intercambio vocal · USTX](#scope-exchange-ustx) · [VSQ / UST](#scope-legacy-vocal-files)
- **Dispositivo externo · O Salida SO (8)**　[Keys · síntesis por bloques](#scope-keys) · [Keys · plazos en tiempo real](#scope-keys-deadline) · [Portable DSP · ABI de C](#scope-native-dsp) · [DSP · reproducción en tiempo real](#scope-dsp-realtime) · [Procesamiento DSP por bloques](#scope-dsp) · [Dinámica](#scope-dynamics) · [Retardo estéreo](#scope-delay) · [Sonoridad y espectro](#scope-meters)

- Compara los destinos en cada fila. Los enlaces documentan la ruta y el entorno concretos.
- **Probado** indica procesamiento en una DAW real. **Conectado** identifica código público integrado. **En desarrollo** se limita a una compilación de desarrollo. **Host de prueba** indica carga o ejecución en un anfitrión de referencia.
- **Salida SO** indica mediciones WASAPI en Windows, incluso en silencio. El modelo físico, la entrada de micrófono, MIDI real y los plazos requieren pruebas propias.
- **Componente** requiere integración. **Solo ejemplo** ofrece un punto de partida. **Archivo** cubre intercambio. **Por integrar** corresponde al anfitrión. **Sin verificar** indica falta de pruebas. **No disponible** indica que no hay ruta actual. **—** significa que no aplica.
- Se probaron voces sinusoidales VST3, ganancia y filtros CLAP y compresión con cadena lateral. La columna de complementos incluye el alojamiento. Solo se cubren las configuraciones documentadas.

<a id="daw"></a>
## Madurez del SDK por función de la DAW

La evaluación cubre la parte del SDK. El anfitrión aporta los demás pasos. Esta vista no se suma al recuento detallado.

[Piano roll y edición MIDI](#area-midi-editing) · [Cuantización rítmica](#scope-quantize)

[Leyenda](#legend) · **Estado**　**◎** Contrato estable · **◆** Comparado con 1.1.27 · **◐** Soporte limitado · **P** Vista previa · **△** Experimental · **E** Ejemplo de referencia · **H** Responsabilidad del anfitrión

**DAW / PLG / EXT**　**✓** Probado · **●** Conectado · **D** En desarrollo · **T** Host de prueba · **O** Salida SO · **A** Componente · **E** Solo ejemplo · **H** Por integrar · **?** Sin verificar · **◇** Previsto · **—** No aplica

**Tools**　**✓** Propuesta de edición · **◐** Operaciones concretas · **H** A cargo del anfitrión · **?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Abrir y guardar OSTFP](#scope-score-io) | **◎** | [●](../../docs/STUDIO_INTEGRATION.es.md#ostfp) | ? | — | ? | **SDK**　Abrir partituras y proyectos compatibles, conservar los bytes originales y empaquetar la partitura.<br>**Anfitrión**　Selector y guardado automático |
| [Transporte y bucles (control por fotogramas)](#scope-transport-frame-control) | **◐** | A | ? | — | ? | **SDK**　Python planifica bloques para reproducir, parar, saltar y repetir.<br>**Anfitrión**　Reloj de audio y restauración de instrumentos y DSP |
| [Grabación multipista](../../examples/sdk/effects-host/FEATURES.tsv) | **H** | H | ? | ? | H | **SDK**　El ejemplo WASAPI prueba salida. No consta captura multipista.<br>**Anfitrión**　Entrada, armado, monitorización y escritura |
| [Grabación MIDI en vivo](../reference/python/score.md#read_core_midi_event_window) | **H** | H | ? | ? | H | **SDK**　Lee eventos guardados en Core. Sin captura en vivo verificada.<br>**Anfitrión**　Puertos, marcas de tiempo y compensación |
| [Intercambio de archivos MIDI](#scope-score-midi) | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | **SDK**　Intercambiar notas Core y SMF 0/1 con PPQ mediante el SDK.<br>**Anfitrión**　Asignar pistas y revisar pérdidas |
| [Mapas de tempo y compás](#scope-core-tempo-meter-map) | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#studio-b) | ? | — | ? | **SDK**　Lee el mapa completo de Core y convierte pulsos de origen y fotogramas de audio.<br>**Anfitrión**　Metrónomo, reloj externo y reproducción en dispositivo |
| [Edición de clips de audio (recorte y movimiento)](#scope-native-audio-region-edit) | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | ? | — | ? | **SDK**　Prepara recortes de origen y movimientos en OSTFP sin dispositivos. Conserva el WAV original.<br>**Anfitrión**　Forma de onda, edición de fundidos cruzados, confirmación y deshacer |
| [Selección de tomas (por visita)](#scope-audio-visit-comp-selection) | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | ? | — | ? | **SDK**　Selecciona un Comp existente, silencio o el valor guardado en una repetición y conserva las demás y sus recursos.<br>**Anfitrión**　Grabación, escucha y creación de nuevos Comps |
| [Estiramiento y ajuste temporal](#scope-warp-render) | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | ? | — | ? | **SDK**　Exportar clips DAWproject conservando el tono<br>**Anfitrión**　Marcadores y reproducción en vivo |
| [Transposición mono sin conexión](#scope-pitch) | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | A | ◇ | ? | **SDK**　Procesa PCM16 mono mediante la ABI de tono.<br>**Anfitrión**　Selección de intervalos y datos de tono |
| [Deshacer y rehacer](#scope-arrangement) | **E** | E | ? | — | [H](#scope-tool-save) | **SDK**　El ejemplo SQLite recupera el historial de arreglos tras reiniciar.<br>**Anfitrión**　Historial común de todos los editores |
| [Síntesis de teclado](#scope-keys) | **◎** | A | A | [O](effects.es.md#keys) | ? | **SDK**　Keys ABI 1 genera bloques y restaura estado en Windows x64.<br>**Anfitrión**　Programación MIDI y plazos del dispositivo |
| [Muestreador y pads](#scope-native-package) | **H** | H | ? | — | H | **SDK**　Lee recursos del paquete. Sin muestreador general verificado.<br>**Anfitrión**　Zonas, capas de velocidad y voces |
| [Mezclador de canales](#scope-dsp) | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　Aplica ganancia y suaviza cambios por bloques.<br>**Anfitrión**　Suma, ley panorámica, solo y silencio |
| [Buses, envíos y cadenas laterales](#scope-dynamics) | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　El compresor en serie admite una señal de detección externa.<br>**Anfitrión**　Rutas de bus, retornos y compensación |
| [Efectos de inserción en serie](#scope-serial) | **◆** | [D](../../docs/STUDIO_INTEGRATION.es.md#dsp) | ? | — | ? | **SDK**　Se compararon cadenas mono y estéreo sin conexión desde el estado inicial de Portable DSP 1.0.0.<br>**Anfitrión**　Elegir la cadena y aportar búferes |
| [Automatización de parámetros](#scope-param-points) | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | [✓](#scope-param-points) | **SDK**　Edita puntos escalonados de dispositivos en ticks de OSTFP.<br>**Anfitrión**　Grabar gestos, interpolar y programar |
| [Complementos externos](#scope-tools-runtime) | **△** | [●](../../docs/STUDIO_INTEGRATION.es.md#tools) | [T](compatibility.es.md#hosts) | — | [◐](#scope-param-list) | **SDK**　Anfitriones de referencia para configuraciones VST3, CLAP y AUv3 concretas.<br>**Anfitrión**　Exploración, aislamiento y pruebas por producto |
| [Medición de sonoridad y espectro](#scope-meters) | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　Medidores C++17 analizan las muestras recibidas.<br>**Anfitrión**　Elegir puntos de medida y dibujar indicadores |
| [Congelación de pistas](../reference/python/archive.md#stage_draft_track_freeze) | **△** | A | ? | — | ? | **SDK**　La API en borrador guarda audio verificado y conserva el origen.<br>**Anfitrión**　Renderizar y cambiar la fuente de reproducción |
| [Mezcla final y exportación WAV](compatibility.es.md#formats) | **E** | E | ? | — | ? | **SDK**　El DSP en serie genera PCM. Hay ejemplos de escritura WAV sin conexión.<br>**Anfitrión**　Renderizar pistas, mezclar buses, gestionar colas y codificar |
| [Exportación por pistas](#scope-vocals) | **E** | E | ? | — | ? | **SDK**　Ejemplo Node y C# con dos pistas vocales sintetizadas.<br>**Anfitrión**　Seleccionar y exportar pistas o buses por lotes |
| [Colaboración en red](#scope-network-standalone) | **E** | E | ? | ? | ? | **SDK**　Aprueba un cambio de WAV, envíalo con TLS mutuo y exporta el proyecto guardado.<br>**Anfitrión**　El anfitrión gestiona altas, emisión y revocación de certificados y confianza entre equipos. |
| [Intercambio de notas entre proyectos](#scope-exchange-dawproject) | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | **SDK**　Vista previa de CLI Python para notas y velocidad DAWproject y seis formatos vocales con letra mediante LibreSVIP opcional.<br>**Anfitrión**　Revisar pérdidas y probar el destino |
| [Reparto vocal y recuperación](#scope-voice-binding) | **E** | E | ? | — | ? | **SDK**　Ejemplo AFI de dos voces con resíntesis selectiva y WAV guardados verificados.<br>**Anfitrión**　Gestionar reparto, fuentes y modo de reproducción |

<a id="details"></a>
## Madurez y pruebas por función

Cada función enlaza a sus pruebas. La clasificación solo cubre la interfaz y el entorno indicados. Texto con asistencia automática.

[Conversión de archivos](#area-conversion) · [Partituras y proyectos](#area-files) · [Piano roll y edición MIDI](#area-midi-editing) · [Notación y edición](#area-notation) · [Generación musical por parte](#area-arrangement) · [Arreglos de varios compases](#area-composition) · [Regeneración selectiva](#area-regeneration) · [Comparación, escucha y adopción](#area-generation-review) · [Transporte, tempo y compás](#area-transport) · [Instrumentos y DSP](#area-sound) · [Tono y edición de audio](#area-pitch) · [Síntesis vocal, pronunciación y reparto](#area-voice) · [Expresión vocal y pruebas de escucha](#area-voice-expression) · [Integración vocal, reproducción y resíntesis](#area-voice-host) · [Análisis de audio, voz y letras](#area-analysis) · [Detección y reducción de ruido](#area-noise) · [Separación de fuentes y exportación WAV](#area-separation) · [Detección y negociación de Tools](#area-tools) · [Edición y guardado con Tools](#area-score-tools) · [Sincronización del proyecto con Tools](#area-project-sync) · [Control de complementos desde Tools](#area-plugin-control) · [Compatibilidad por formato de complemento](#area-plugin-formats) · [Colaboración en red](#area-network)

<a id="legend"></a>
### Leyenda

**Madurez**

**◎** Contrato estable · **◆** Comparado con 1.1.27 · **R** Prueba fallida · **◐** Soporte limitado · **P** Vista previa · **C** Versión candidata · **△** Experimental · **E** Ejemplo de referencia · **◇** Previsto · **×** Sin soporte · **?** Sin verificar · **!** Sin garantía · **H** Responsabilidad del anfitrión · **—** Fuera de alcance

**Integración**　DAW · PLG = Complemento · EXT = Dispositivo externo

**✓** Probado · **●** Conectado · **D** En desarrollo · **T** Host de prueba · **O** Salida SO · **A** Componente · **E** Solo ejemplo · **F** Archivo · **H** Por integrar · **?** Sin verificar · **◇** Previsto · **×** No disponible · **—** No aplica

**OSTF Tools**　**✓** Propuesta de edición · **◐** Operaciones concretas · **E** Solo ejemplo · **H** A cargo del anfitrión · **?** Vía sin verificar · **×** No disponible · **—** No aplica

Tools indica qué puede solicitar una OSTF Tool al anfitrión. Se negocia la operación y el anfitrión autoriza el acceso y los cambios. Una API por sí sola se marca con ?. La infraestructura de Tools lleva —.

Los símbolos enlazados llevan a las pruebas.

- El contrato estable solo cubre las interfaces y entradas indicadas. El soporte limitado corresponde a extensiones implementadas. La vista previa puede cambiar. Una versión candidata se prepara para evaluación.
- Experimental indica un prototipo. El ejemplo cubre el flujo mostrado. Previsto requiere un plan explícito. Sin soporte indica que falta una implementación apta.
- Sin verificar indica falta de pruebas. Sin garantía indica que una propiedad como el plazo no se garantiza incluso si se midió. Las tareas del anfitrión y las exclusiones no se cuentan como trabajo pendiente.

<a id="area-conversion"></a>
## Conversión de archivos

[◇ Solicitudes de conversión desde dispositivos y LLM mediante un anfitrión · solo diseño](../../examples/sdk/external-conversion.md#plan.es)

[Leyenda](#legend) · **Estado**　**◎** Contrato estable · **P** Vista previa · **△** Experimental · **?** Sin verificar

**DAW / PLG / EXT**　**D** En desarrollo · **F** Archivo · **?** Sin verificar · **◇** Previsto · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Extracción y empaquetado de partituras OSTFP](../../examples/sdk/conversion-host/README.md#packaged.es)<a id="scope-package-conversion"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64, C++20. Ida y vuelta de partitura sola en 1.4/2.0. Extracción exacta en 17 archivos 1.1/1.2. Sin sesión. Studio en desarrollo. 5 MiB probado. |
| [Intercambio de partitura MIDI · SMF 0/1](../../examples/sdk/conversion-host/README.md#score-midi.es)<a id="scope-score-midi"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 C++20. SMF 0/1 y OSTFP 1.2/2.0. FIFO 1914 notas, 8 pistas. Compás, reataque, partes, tempo sin notas y fin ampliado. Dos acordes al separar y reunir canales 1/7 de igual duración. |
| [Exportación ChordPro](../../examples/sdk/conversion-host/README.md#chordpro.es)<a id="scope-chordpro"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 C++20. 55 acordes y 32 frases. Core 6 y OSTFP 2 coinciden en frases editadas y guardadas, 8 unidades y lecturas. Solo compás y tempo iniciales. Sin prueba de interfaz. |
| [Exportación estéreo · 7 formatos](../../examples/sdk/conversion-host/README.md#render.es)<a id="scope-rendered-audio"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 · C++20 · PyAV 16.0.1 · WAV/AIFF/FLAC/Vorbis/Opus/MP3/AAC. 4801 cuadros de presentación. AAC informa de 319 adicionales al decodificar. Mezcla del anfitrión. Studio en desarrollo. |
| [Audio · WAV, AIFF, FLAC](../../examples/sdk/conversion-host/README.md#pcm.es)<a id="scope-pcm-exchange"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64, C++20. SoundFile 0.13.1. PCM16/24 idéntico en seis direcciones. Límite 4 MiB. Sin mezcla. Studio en desarrollo. 16 MiB opcional. |
| [Eventos MIDI · SMF 0/1](../../examples/sdk/conversion-host/README.md#midi.es)<a id="scope-midi-events"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 C++20, 960 PPQ. SMF 0/1 tiempos, tempo, compás, letras y controles. 5 MiB. Notas temporales a una pista SMF 1 con reataque. El anfitrión empareja notas al importar. Sin SMPTE. |
| [Intercambio de notas DAWproject](conversion.es.md#dawproject)<a id="scope-exchange-dawproject"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 · OSTFP 1.2/2.0 audio, notas, envíos, batería, volumen por ID, panorama mixto a lineal y extensión opcional, bucles PCM24. Core 5.2/6 mezcla. 3 puntos, 256 tramos, WAV. DAW sin probar. |
| [Intercambio MusicXML](conversion.es.md#musicxml-io)<a id="scope-musicxml-roundtrip"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 C++20. XML/MXL, OSTFP 1.2/2.0. 38 transposiciones, 30 tonos, acordes, digitación, cuerda/traste, percusión sincopada (10, ×), TAB 1–2 voces, informe, 960 PPQ. Canal por parte. |
| [MusicXML 4.0 · importación](conversion.es.md#musicxml-import)<a id="scope-musicxml"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.es.md#musicxml) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Entrada sin comprimir. Tempo inicial a Core o una repetición finita con mapa de compases a Core u OSTFP. [SDK 1.0 · musicxml-opening-tempo / musicxml-repeat](../../docs/releases/SDK-1.1.27.md) · [Prueba](../python/tests/test_bytes.py) |
| [Intercambio MXL comprimido](conversion.es.md#musicxml-io)<a id="scope-mxl"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | CLI Python, una partitura de hasta 1 MiB. Cinco casos de ida y vuelta con control del índice, CRC y XML. Barras verificadas. C++20 · XML/MXL · fallbackBpm |
| [MusicXML 4.0 · Exportación CLI de Python](../../examples/sdk/musicxml-playback/export.md#export.es)<a id="scope-xml-export"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | CLI Python Windows x64. XSD y Verovio 5.6.0 en 118 grupos y 46 anacrusas. MXL, digitación, cuerda/traste y un pentagrama de percusión. Sin DAW ni audio. TAB 1–2 voces e informe. |
| [Reconocimiento · PDF / PNG → OSTF](conversion.es.md#recognition)<a id="scope-recognition"></a> | **△** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Solo casos PDF/PNG revisados. Se cotejan identificadores, alturas y tiempos al releer el candidato Core antes de aceptar la aprobación. |
| [Exportar partitura · OSTF → PDF](conversion.es.md#pdf-export)<a id="scope-pdf-export"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 C++20, ReportLab 4.4.10. Core 6, OSTFP 1.2/2.0. Sol 1–2 voces, TAB y acordes. Batería con cabezas contiguas, semicorcheas y barras mixtas. 3/4, 4/4, 1–64 compases. Sin GUI probada. |
| [Escáner y conexión a DAW](conversion.es.md#recognition)<a id="scope-recognition-verification"></a> | **?** | ? | ? | ? | ? | Se usaron archivos y escaneos simulados. Faltan pruebas con escáner real y DAW. |
| [Intercambio vocal · SVP](conversion.es.md#svp)<a id="scope-exchange-svp"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 · SVP 113. 194+10 notas. 8192 voces, ID, altura, duración, letra. Tomas y grupos. Sin ajuste. Editor no probado. 100 solo salida. Voces antes de redondear. Notas sin voz. Letra y clips. |
| [Intercambio vocal · VSQX](conversion.es.md#vsqx)<a id="scope-exchange-vsqx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 · VSQX 4. 194+10 notas. 16 voces, ID, altura, duración, letra. Tomas y grupos. Sin ajuste. Editor no probado. ID japonés largo. Voces antes de redondear. Notas sin voz. Letra y clips. |
| [Intercambio vocal · VPR](conversion.es.md#vpr)<a id="scope-exchange-vpr"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Vista previa de CLI Python con LibreSVIP 2.9.3. Se cotejaron altura, tiempos y letra en 3 pistas y 24 notas, incluidas 12 conversiones directas entre cuatro formatos. Se regeneran nombres vacíos. |
| [Intercambio vocal · USTX](conversion.es.md#ustx)<a id="scope-exchange-ustx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Windows x64 · USTX 0.6. 194+10 notas. 8192 voces, ID, altura, duración, letra. Tomas y grupos. Sin ajuste. Editor no probado. Voces antes de redondear. Notas sin voz. Letra y clips. |
| [VSQ / UST](../../examples/sdk/vocal-cli.md#guide.es)<a id="scope-legacy-vocal-files"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan.es) | ? | Vista previa CLI Python, kana Shift_JIS. VSQ 3 pistas/24 notas, UST 1 pista/8 notas. Se probaron las 30 direcciones entre seis formatos con una voz. |
| [Reproducción en editores vocales](../../examples/sdk/note-exchange.md#guide.es)<a id="scope-vocal-editor-check"></a> | **?** | ? | ? | — | ? | Se cotejaron las notas al reabrir. Falta verificar la carga y síntesis en los productos de destino. |

<a id="area-files"></a>
## Partituras y proyectos

[Leyenda](#legend) · **Estado**　**◎** Contrato estable · **◆** Comparado con 1.1.27 · **◐** Soporte limitado · **E** Ejemplo de referencia · **?** Sin verificar · **!** Sin garantía · **H** Responsabilidad del anfitrión · **—** Fuera de alcance

**DAW / PLG / EXT**　**●** Conectado · **D** En desarrollo · **A** Componente · **H** Por integrar · **?** Sin verificar · **—** No aplica

**Tools**　**H** A cargo del anfitrión · **?** Vía sin verificar · **—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Entrada y salida de partituras y proyectos](../SCOPE.json)<a id="scope-score-io"></a> | **◎** | [●](../../docs/STUDIO_INTEGRATION.es.md#ostfp) | ? | — | ? | TypeScript y Python abren Core y OSTFP compatibles, conservan los bytes originales y empaquetan la partitura. El diagnóstico de duplicados se evalúa aparte. [SDK 1.0 · project-byte-preservation](../../docs/releases/SDK-1.1.27.md) · [Prueba](../python/tests/test_bytes.py) |
| [Diagnóstico de vínculo duplicado](../PROJECT_BINDING_DIAGNOSTICS.ja.md)<a id="scope-manifest-duplicate-diagnostic"></a> | **◎** | A | ? | — | ? | Windows, Python y JavaScript. Código y ubicación del duplicado coinciden con SDK 1.1.27. TypeScript identifica el recurso al fallar y conserva los bytes. [OSTFP · duplicate binding diagnostic](../PROJECT_BINDING_DIAGNOSTICS.ja.md) · [Prueba](../python/tests/test_bytes.py) |
| [Package C · comprobación previa](../FEATURES.tsv)<a id="scope-native-package"></a> | **◐** | A | ? | — | ? | La ABI 1 verifica el archivo y los recursos aportados y devuelve un resumen validado. |
| [Package C · informe ampliado](../SCOPE.json)<a id="scope-package-report"></a> | **◐** | A | ? | — | ? | ABI 1 informa del estado de cada operación, los recursos externos verificados y las referencias de audio conservado que pudo resolver. |
| [Lectura OSTFP · C++](../cpp/README.md#ostfp-stable-reading)<a id="scope-native-package-languages"></a> | **◐** | A | ? | — | ? | Contrato de lectura C++17 para pares ZIP32 compatibles y rutas ASCII. |
| [Rust · lectura OSTFP](../rust/README.md)<a id="scope-rust"></a> | **◐** | A | ? | — | ? | Contrato de código de solo lectura para pares de versiones admitidos en ZIP32 con rutas ASCII. |
| [Rust · compatibilidad binaria vía Package C](../../examples/sdk/package-c-rust/README.md)<a id="scope-rust-package-c-binary"></a> | **E** | A | ? | — | ? | En Windows x64, el mismo ejecutable puede verificar OSTFP con distintas DLL compatibles de Package C ABI 1. |
| [Crate de Rust · ABI del compilador](../rust/README.md#package-c-binary-boundary)<a id="scope-rust-abi"></a> | **!** | — | — | — | ? | Rust 1.85.1 y 1.86.0 rechazan el .rlib de la otra versión. Recompila con la misma versión o usa la ABI de C de la DLL. |
| [Biblioteca Rust · lector de partitura intercambiable](../rust/score-c-abi/README.md)<a id="scope-rust-score-c-abi"></a> | **◎** | A | ? | — | ? | ABI C v1 estable para leer títulos Core. Un cliente C independiente verificó el productor fijado y las versiones Rust 1.85.1 y 1.86.0 en Windows x64, Linux x64 y macOS arm64. [Rust · Score C ABI v1](../rust/score-c-abi/README.md) · [Prueba](../rust/score-c-abi/check_toolchains.py) |
| [OSTF Lite](../reference/README.es.md#lite-stable-scope)<a id="scope-lite"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-files) | ? | — | ? | Conversión de Lite 1.0 a Core y exportación acotada desde Core y OSTFP en TypeScript, JavaScript y Python. Revisa las omisiones antes de guardar. [SDK 1.0 · bounded-lite-conversion](../../docs/releases/SDK-1.1.27.md) · [Prueba](../typescript/tests/bytes.test.mjs) |
| [Intervalos de notas Lite](../API_REFERENCE.md#read-a-lite-note-window)<a id="scope-lite-window"></a> | **◆** | A | ? | — | ? | TypeScript, JavaScript y Python devuelven las notas completas que se solapan con un intervalo semiabierto de ticks de Lite 1.0.0. |
| [Estado de complementos en OSTFP](../typescript/FEATURES.tsv)<a id="scope-plugin-state"></a> | **◆** | A | A | — | ? | Sustituye y vuelve a leer un estado local VST3, CLAP o AU con vínculo exclusivo. |
| [Comprobación previa de restauración](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-restore"></a> | **◆** | A | A | — | ? | Comprueba archivo, dispositivo, motor y estado. Devuelve blocked o requires-check y los motivos. |
| [Aplicación del estado del complemento](../SCOPE.json)<a id="scope-restore-host"></a> | **H** | H | H | — | H | El anfitrión carga el complemento, aplica el estado y verifica la lectura o reproducción. La comprobación previa no confirma el éxito. |
| [Verificación de PCM](../typescript/FEATURES.tsv)<a id="scope-pcm"></a> | **◆** | A | ? | — | ? | TypeScript, JavaScript y Python verifican el informe guardado, la identidad íntegra de los recursos y su origen dentro o fuera del paquete. |
| [Auditoría PCM y calidad perceptiva](../SCOPE.json)<a id="scope-pcm-quality"></a> | **—** | — | — | — | — | La comprobación de pruebas guardadas no califica el sonido ni recalcula PCM. |
| [Entrada MIDI externa](maturity.es.md#daw)<a id="scope-midi-device"></a> | **?** | H | ? | ? | ? | Los archivos y eventos simulados no acreditan puertos físicos, marcas de tiempo ni captura en vivo. |

<a id="area-midi-editing"></a>
## Piano roll y edición MIDI

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **P** Vista previa

**DAW / PLG / EXT**　**●** Conectado · **T** Host de prueba · **A** Componente · **E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**✓** Propuesta de edición · **◐** Operaciones concretas · **—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Edición de velocidad de notas](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-velocity"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.es.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#compare-score-edits) | SDK 1.x, Python y TypeScript, revisión 1. Para notas directas de un clip, valida selección y valores previos, aplica velocidades de ataque de 1 a 127 en bloque y conserva los demás bytes del score. |
| [División de notas](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)<a id="scope-tool-split"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.es.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | SDK 1.x, Python y TypeScript, revisión 1. Divide notas directas de un clip dentro de su intervalo. Conserva altura, activación e ID inicial. El anfitrión asigna los demás ID. |
| [Intervalos de notas en piano roll](../reference/python/score.md#read_core_note_window)<a id="scope-piano-roll-note-read"></a> | **◐** | A | ? | — | [◐](#scope-midi-tool-value-transport) | Python lee alturas y duraciones originales de las notas Core 6 que se solapan. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Inserción de notas en un clip vacío](../reference/python/score.md#stage_core_note_placements)<a id="scope-piano-roll-note-place"></a> | **◐** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python prepara notas sin solapamiento en un clip melódico vacío y activo. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Cambio de control (CC)](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-cc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python lee eventos Core guardados y prepara cambios de value 0–127. Prueba sin interfaz en Windows. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Cambio de programa (PC)](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-pc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python lee eventos Core guardados y prepara cambios de program 0–127. Prueba sin interfaz en Windows. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Inflexión de tono](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-bend"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python lee eventos Core guardados y prepara cambios de value14 0–16383. Prueba sin interfaz en Windows. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Presión de canal](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-channel-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python lee eventos Core guardados y prepara cambios de value 0–127. Prueba sin interfaz en Windows. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Presión polifónica](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-poly-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python lee eventos Core guardados y prepara cambios de value 0–127. Prueba sin interfaz en Windows. Windows x64: protocolo Tools probado con un anfitrión Python y una Tool en otro proceso. |
| [Mover, redimensionar y eliminar notas](../HEADLESS_DAW.ja.md)<a id="scope-piano-roll-general-edit"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python y Tools permiten mover, redimensionar y borrar en un clip Core independiente. Prueba en Windows x64 con una Tool en otro proceso. Las referencias requieren revisión. |
| [Propuestas Tools de piano roll y MIDI](../../examples/sdk/tools-editing/README.md#piano-roll-tools)<a id="scope-midi-tool-value-transport"></a> | **P** | E | ? | — | — | Windows x64, wheel de Python instalado y Tool independiente. Cinco pistas de control MIDI, negociación, guardado, reapertura, Undo exacto y 13 rechazos. Solo Core 6.0.0. Sin DAW. |

<a id="area-notation"></a>
## Notación y edición

[Leyenda](#legend) · **Estado**　**◆** Comparado con 1.1.27 · **P** Vista previa · **E** Ejemplo de referencia · **?** Sin verificar

**DAW / PLG / EXT**　**D** En desarrollo · **A** Componente · **E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Análisis de acordes y escalas](../theory/README.md)<a id="scope-theory"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-notation) | ? | E | ? | Windows x64 · Studio usa Fit para puntuar acordes y escalas. Node 24.24.0 genera informes iguales de Core 6 y OSTFP 2. Solo lectura, sin Clip Choices. |
| [Diseño de partituras](../score-layout/FEATURES.tsv)<a id="scope-layout"></a> | **P** | A | ? | ? | ? | Coordenadas de un pentagrama y compás. Sin garantía de maquetación completa. |
| [Notación de una voz](../../examples/sdk/notation-melody/stable.md#melody.es)<a id="scope-melody"></a> | **◆** | A | ? | — | ? | TypeScript y Python, 4/4, PPQ 480, corcheas, 1–64 compases. Creación, sustitución y lectura con silencios y ligaduras. 159 casos en Windows x64. |
| [Notación ampliada](../../examples/sdk/notation-melody/voices.md#voices.es)<a id="scope-notation-options"></a> | **◆** | A | ? | — | ? | Windows x64 TS/Python, dos voces, 8 notas por acorde. 1.1.27 exige finales iguales (72 casos). Develop permite soltar notas en barras de compás (117 casos). Grupos 118/76. Sin DAW. |
| [Pentagramas, barras y silencios de piano](../../examples/sdk/notation-melody/staff.md#staff.es)<a id="scope-piano-staff"></a> | **E** | E | ? | — | ? | TS/Python develop, Windows x64. Barras en 5/8 y 7/8 sin mover compases, 64 reversiones y 40 conflictos. Anacrusa 16/4. Accidentales 36/16. Sin DAW. |
| [Agrupación métrica](../grouped-meter/FEATURES.tsv)<a id="scope-meter"></a> | **P** | A | ? | — | ? | Python y JavaScript calculan grupos métricos. Probado en consola de Windows. |
| [Silencios de varios compases](../multi-rests/FEATURES.tsv)<a id="scope-notation"></a> | **P** | A | ? | — | ? | Silencios agrupados. Apertura y división por tick de reproducción con visitas fijas en una parte. |
| [Sugerencias de silencios múltiples](../typescript/FEATURES.tsv)<a id="scope-rest-hints"></a> | **P** | A | ? | — | ? | Opción v1 en TypeScript y Python. Las sugerencias conservan la partitura. |
| [Edición de notas y acordes](../FEATURES.tsv)<a id="scope-chords"></a> | **E** | E | ? | — | ? | Ejemplos de Python para notas y voces de acordes en partituras Core compatibles. |
| [Edición de frases](notation.es.md#delete)<a id="scope-phrase"></a> | **E** | E | ? | — | ? | Ejemplos Python para una voz. Publicar el ZIP no amplía la garantía del SDK. |
| [Cuantización rítmica](notation.es.md#swing-quantize)<a id="scope-quantize"></a> | **E** | E | ? | — | ? | Una voz con intensidad y swing. Las posiciones deben caber en la cuadrícula de notación. |
| [Seguimiento de la reproducción](notation.es.md#playhead)<a id="scope-playback"></a> | **E** | E | ? | — | ? | Relaciona repeticiones con notas de una voz. |
| [Seguimiento visual en DAW](notation.es.md#playhead)<a id="scope-playback-verification"></a> | **?** | ? | ? | — | ? | No se verificó el seguimiento de notas en la pantalla de una DAW. |

<a id="area-arrangement"></a>
## Generación musical por parte

El SDK propone acordes y notas sin conexión sobre una partitura preparada. Empieza con un compás por parte o cuatro de acordes. Las cifras describen ejemplos, no la duración máxima de una canción.

[Arreglos de varios compases](#area-composition) · [Regeneración selectiva](#area-regeneration) · [Comparación, escucha y adopción](#area-generation-review)

[Pruebas del SDK](../python/tests/test_music_generation.py) · [Cuatro compases](#scope-gen-four) · [Canción a partir de texto](#scope-gen-full-song)

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado

**DAW / PLG / EXT**　**A** Componente · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Progresión de cuatro compases](../reference/python/generation.md#generate_harmony)<a id="scope-gen-chords"></a> | **◐** | A | ? | — | ? | Indica la tonalidad y cuatro compases vacíos. Propone un acorde por compás en modo mayor, menor natural o menor armónico. |
| [Cadencias y variantes](../../examples/sdk/offline-harmony.py)<a id="scope-gen-ending"></a> | **◐** | A | ? | — | ? | Termina en la tónica, deja abierta la dominante o usa una cadencia plagal. En do mayor, C–Am–Dm–G prepara la continuación. La semilla selecciona patrones. |
| [Melodía de un compás](../reference/python/generation.md#generate_melody)<a id="scope-gen-lead"></a> | **◐** | A | ? | — | ? | Rellena un clip vacío según acorde y registro. El patrón básico usa cuatro negras en 4/4 o dos negras con puntillo en 6/8. |
| [Bajo de fundamental y quinta](../reference/python/generation.md#generate_bass)<a id="scope-gen-bass"></a> | **◐** | A | ? | — | ? | Elige la fundamental y un clip vacío. El ejemplo en 4/4 usa una blanca y dos negras. También admite 3/4 y 6/8. |
| [Bombo, caja y charles](../reference/python/generation.md#generate_rhythm)<a id="scope-gen-drums"></a> | **◐** | A | ? | — | ? | Asigna tres sonidos del kit para un compás de notas. La prueba en 6/8 tiene ocho golpes en dos grupos. Hace falta un instrumento para oírlos. |
| [Tres partes en un compás](../reference/python/generation.md#generate_phrase)<a id="scope-gen-phrase"></a> | **◐** | A | ? | — | ? | Propone melodía, bajo y batería para un mismo compás preparado. En la prueba de 6/8 hay dos notas de melodía, dos de bajo y ocho golpes. |

<a id="area-composition"></a>
## Arreglos de varios compases

[Leyenda](#legend) · **Estado**　**△** Experimental · **E** Ejemplo de referencia

**DAW / PLG / EXT**　**E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**E** Solo ejemplo · **?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Frase de dos compases](../../examples/sdk/offline-phrase-sequence.py)<a id="scope-gen-two"></a> | **E** | E | ? | — | ? | Genera un compás cada vez y escribe solo si ambos pasan la validación. El ejemplo Python mantiene 3/4, 4/4 o 6/8. |
| [Cuatro compases con acordes y tres partes](../../examples/sdk/compose-offline.py)<a id="scope-gen-four"></a> | **E** | E | ? | — | ? | Prepara cuatro compases en Core u OSTFP. Se generaron 4 acordes en ambos casos. En 3/4 hubo 12 notas de melodía, 8 de bajo y 36 golpes. En 6/8 fueron 8, 8 y 32. |
| [Cuatro compases tras la introducción](../../examples/sdk/composition-mixed-meter.ostf)<a id="scope-gen-intro"></a> | **E** | E | ? | — | ? | Con compose-offline.py, desde el tick 1920 tras la introducción en 4/4 se generan cuatro compases de 6/8. Empezar en cero cruza el cambio de compás y se rechaza. |
| [Secciones y reparto de pistas](../../examples/sdk/scoped-generation/README.md#staged)<a id="scope-gen-layout"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged) | Elige secciones y funciones de pista entre las plantillas del anfitrión. Después compara armonías y partes. Se necesitan clips preparados. |
| [Repetición y variación de motivos](../../examples/sdk/scoped-generation/README.md#motif)<a id="scope-gen-motif"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#motif) | En cuatro compases, los dos primeros repiten do–mi–sol–mi y el final cambia a do–sol–mi–do. El bajo sigue los acordes y la batería mantiene el pulso. |
| [Silencios, contratiempos y duración](../../examples/sdk/scoped-generation/README.md#timed-parts)<a id="scope-gen-gates"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#timed-parts) | Retrasa una nota medio pulso y sostenla más allá del tercer tiempo. El patrón redujo los ataques de 50 a 43 en cuatro compases y tres partes. |
| [Cambios de compás y acordes internos](../../examples/sdk/scoped-generation/README.md#group-chords)<a id="scope-gen-groups"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#group-chords) | Arregla sobre F–Dm–Si♭ al pasar de 5/4 a 7/8. Indica grupos e identificadores de acorde. Solo cambia el acorde entre grupos. |
| [Swing y redobles de batería](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#groove) | A 480 PPQ el contratiempo pasa del tick 240 al 288. Solo el último pulso de las secciones elegidas recibe un redoble. |

<a id="area-regeneration"></a>
## Regeneración selectiva

[Leyenda](#legend) · **Estado**　**△** Experimental

**DAW / PLG / EXT**　**E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**E** Solo ejemplo

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Relleno alrededor de una nota](../../examples/sdk/scoped-generation/README.md#infill)<a id="scope-gen-infill"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#infill) | Conserva el la original en un compás de 6/8 y compara dos frases en los huecos. Las notas nuevas no pueden solaparse con él. |
| [Melodía y bajo con notas sostenidas](../../examples/sdk/scoped-generation/README.md#ensemble-infill)<a id="scope-gen-duet"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#ensemble-infill) | Al pasar de 5/4 a 7/8 conserva el re de ambas voces. Compara melodía A con bajo B y la combinación inversa. |
| [Regenerar la melodía del puente](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-gen-bridge"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | Indica los identificadores de las notas que se pueden sustituir. En el ejemplo cambiaron las nueve notas elegidas del puente. |
| [Nuevo bajo para una melodía guardada](../../examples/sdk/scoped-generation/README.md#retry-part)<a id="scope-gen-retry"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#retry-part) | Reabre el dúo, conserva la melodía y compara dos bajos. El anfitrión aplica uno y puede deshacerlo. |

<a id="area-generation-review"></a>
## Comparación, escucha y adopción

[Leyenda](#legend) · **Estado**　**◆** Comparado con 1.1.27 · **△** Experimental · **E** Ejemplo de referencia · **?** Sin verificar · **H** Responsabilidad del anfitrión

**DAW / PLG / EXT**　**A** Componente · **E** Solo ejemplo · **H** Por integrar · **?** Sin verificar · **—** No aplica

**Tools**　**E** Solo ejemplo · **H** A cargo del anfitrión · **?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Comparar y aplicar dos arreglos](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-arrangement"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | Python y JavaScript comparan dos arreglos de tres partes. De 50 notas cambiaron 17 de melodía. Se aplicó B y se recuperaron los bytes originales al deshacer. |
| [Preparar la escucha de una frase](../../examples/sdk/preview-generated-phrase.py)<a id="scope-gen-audition"></a> | **E** | E | ? | — | ? | Convierte las notas revisadas en un programa DSP de escucha. El audio final requiere renderizado y mezcla posteriores. |
| [Canción completa a partir de texto](../../examples/sdk/compose-offline.py)<a id="scope-gen-full-song"></a> | **?** | ? | ? | ? | ? | El ejemplo parte de cuatro compases preparados. No se ha verificado la creación de audio completo con voz y mezcla solo a partir de un género o ambiente. |
| [Comparar una versión anterior](../../examples/sdk/scoped-generation/README.md#recall)<a id="scope-gen-recall"></a> | **E** | E | ? | — | ? | Compara el cambio de bajo con la versión posterior que también cambia la melodía. Se guardan ambas rondas y la comparación no modifica la partitura. |
| [Diagnósticos de candidatos](../../examples/sdk/generation-validation/README.md#validation.es)<a id="scope-validation"></a> | **◆** | A | ? | — | ? | Python y TypeScript conservan el orden, la gravedad y las referencias de siete diagnósticos de candidatos inspeccionados. |
| [Aceptación de candidatos](../../examples/sdk/generation-validation/README.md#validation.es)<a id="scope-adoption"></a> | **H** | H | H | — | H | El anfitrión decide si aplica la propuesta tras revisar los diagnósticos. |
| [Conexión a IA externa y DAW](score.es.md#arrangement)<a id="scope-arrangement-verification"></a> | **?** | ? | ? | — | ? | Faltan pruebas con un proveedor real y una DAW. |
| [Escucha del acompañamiento en DAW](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove-verification"></a> | **?** | ? | ? | — | ? | Sin pruebas de reproducción en DAW ni de escucha. |

<a id="area-transport"></a>
## Transporte, tempo y compás

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **△** Experimental · **E** Ejemplo de referencia · **H** Responsabilidad del anfitrión

**DAW / PLG / EXT**　**D** En desarrollo · **A** Componente · **E** Solo ejemplo · **H** Por integrar · **?** Sin verificar · **—** No aplica

**Tools**　**H** A cargo del anfitrión · **?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Reproducción, parada, búsqueda y bucle (control por fotogramas)](../TRANSPORT.ja.md)<a id="scope-transport-frame-control"></a> | **◐** | A | ? | — | ? | Python calcula tramos, silencio final y siguiente posición. La secuencia del bucle coincide con distintas divisiones de bloque. |
| [Salida de audio y restauración tras búsqueda](../TRANSPORT.ja.md)<a id="scope-transport-device-playback"></a> | **H** | H | H | H | H | El anfitrión controla el dispositivo y restaura voces, MIDI y DSP tras un salto. |
| [Mapas Core de tempo y compás](../TEMPO_METER_MAP.ja.md)<a id="scope-core-tempo-meter-map"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#studio-b) | ? | — | ? | Python lee los mapas completos de Core 5.4.0 y 6.0.0 con BPM exactos, cambios de compás y agrupaciones de pulsos. |
| [Consulta de capacidades locales](hosts.es.md#external-session)<a id="scope-external-session"></a> | **△** | ? | ? | E | ? | Consulta el host para crear un proyecto candidato, atenuar audio o simular notas. |
| [Rutas de escucha por carril global](../../examples/sdk/candidate-production-host-extension.md#global-lane-audition)<a id="scope-global-lane-audition-routes"></a> | **E** | E | ? | — | ? | Ejemplo Python que guarda y recupera instrumentos y efectos ordenados mediante una extensión OSTFP. El anfitrión resuelve los dispositivos. |

<a id="area-sound"></a>
## Instrumentos y DSP

[Leyenda](#legend) · **Estado**　**◎** Contrato estable · **◆** Comparado con 1.1.27 · **P** Vista previa · **?** Sin verificar · **!** Sin garantía

**DAW / PLG / EXT**　**✓** Probado · **D** En desarrollo · **T** Host de prueba · **O** Salida SO · **A** Componente · **H** Por integrar · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Keys · síntesis por bloques](effects.es.md#keys)<a id="scope-keys"></a> | **◎** | A | A | [O](effects.es.md#keys) | ? | Keys 0.27.0 en Windows x64 cubre ABI C 1, renderizado por bloques y restauración de KeysState 1. [Keys 0.27.0 · C ABI 1](../instrument-dsp/c-api/STABILITY.md) · [Prueba](../instrument-dsp/c-api/verify_abi.py) |
| [OSTF Synth · instrumento CLAP](../instrument-dsp/plugin/CLAP.md)<a id="scope-instrument-clap"></a> | **P** | ? | [T](../instrument-dsp/FEATURES.tsv) | ? | ? | Windows x64, MIDI 1.0, 16 canales y 96 controles. Automatización y estado en anfitrión de referencia. Sin prueba de DAW ni entrada física. |
| [Keys · plazos en tiempo real](effects.es.md#keys)<a id="scope-keys-deadline"></a> | **!** | ? | ? | [O](effects.es.md#keys) | ? | WASAPI en silencio registró dos colas vacías. En otra prueba MMCSS Audio hubo cero en 7182 recargas. Depende del anfitrión. |
| [Sintetizador sinusoidal](../portable-dsp/FEATURES.tsv)<a id="scope-sine"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | ? | ? | Voces individuales y grupos en C++17. Síntesis por software probada en Windows. |
| [DSP en serie sin conexión](../../examples/sdk/serial-dsp/stable.md#serial.es)<a id="scope-serial"></a> | **◆** | [D](../../docs/STUDIO_INTEGRATION.es.md#dsp) | ? | — | ? | TypeScript y Python, Portable DSP 1.0.0 mono o estéreo desde el estado inicial. 50 casos por versión en SDK 1.1.27 y desarrollo, Windows x64. |
| [Portable DSP · ABI de C](../portable-dsp/FEATURES.tsv)<a id="scope-native-dsp"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Compilación opcional de ABI C 1. Consulta cada efecto en la biblioteca instalada. |
| [DSP · reproducción en tiempo real](../../examples/sdk/effects-host/FEATURES.tsv)<a id="scope-dsp-realtime"></a> | **!** | ? | ? | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Se observó una cola vacía en WASAPI para Windows. Mide el equipo y el búfer de destino. |
| [Procesamiento DSP por bloques](effects.es.md#dsp-status)<a id="scope-dsp"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Consulta la biblioteca instalada. El ejemplo estéreo con ABI C divide paquetes por planos y restaura el estado en pausa con audio y eventos guardados. En DAW se midió la cadena de ganancia CLAP. |
| [Filtros y ecualización](compatibility.es.md#dsp)<a id="scope-filters"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | ? | ? | Se preparan los coeficientes antes de procesar los bloques. En DAW se probó el filtro tras la ganancia CLAP. |
| [Dinámica](compatibility.es.md#dsp)<a id="scope-dynamics"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Compresión enlazada con entrada lateral mono o estéreo. Los canales dependen del efecto. Las pruebas en DAW y complementos solo cubren la cadena lateral del compresor. |
| [Retardo estéreo](effects.es.md#delay)<a id="scope-delay"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Retardo alternado con mezcla y realimentación variables. Pruebas a 44,1 y 48 kHz sin conexión. |
| [Reverberación sin conexión](../portable-dsp/FEATURES.tsv)<a id="scope-reverb"></a> | **P** | A | A | — | ? | Hall, Room, Plate e inversa. Los planes de ABI C de los tres primeros usan 48 kHz. |
| [Sonoridad y espectro](../portable-dsp/FEATURES.tsv)<a id="scope-meters"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | C++17 también analiza estéreo. La cobertura varía entre reproducción y análisis sin conexión. |
| [Grabación multicanal externa](maturity.es.md#daw)<a id="scope-audio-device"></a> | **?** | H | ? | ? | ? | Las pruebas de salida y bucle no verifican grabación con micrófono o interfaz. El anfitrión gestiona la entrada y monitorización. |

<a id="area-pitch"></a>
## Tono y edición de audio

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **P** Vista previa · **△** Experimental · **?** Sin verificar

**DAW / PLG / EXT**　**D** En desarrollo · **A** Componente · **E** Solo ejemplo · **?** Sin verificar · **◇** Previsto · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Procesamiento de tono sin conexión](../portable-dsp/FEATURES.tsv)<a id="scope-pitch"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | A | ◇ | ? | ABI de C para PCM16 mono y ejemplo C++ de medición de una nota. Studio solo exporta un WAV aparte. |
| [Edición de intervalos de audio](pitch.es.md#audio-editing)<a id="scope-audio-editing"></a> | **△** | E | ? | ◇ | ? | Prototipo Python para ventanas y límites. Coincidieron 156 WAV en 52 intervalos. Se prevén solicitudes de dispositivos y LLM mediante el anfitrión. |
| [Renderizado de deformación temporal](conversion.es.md#dawproject)<a id="scope-warp-render"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | ? | — | ? | SDK 1.1.29 · DAWproject renderClips. Windows x64, PCM24 con conservación de tono y transposición por región. Requiere clip_stretch. Sin prueba en vivo. |
| [Recorte y extensión de curvas de tono](pitch.es.md#audio-editing)<a id="scope-curve"></a> | **△** | E | ? | — | ? | Python y Node coincidieron en 12 recortes WAV con redondeo explícito y 48 extensiones monofónicas. |
| [Escucha comparativa de tono](pitch.es.md#audition)<a id="scope-audition"></a> | **△** | E | ? | — | ? | Se probaron reproducción silenciada y respuestas simuladas. |
| [Evaluación auditiva de tono](pitch.es.md#audition)<a id="scope-audition-verification"></a> | **?** | — | — | — | ? | No constan evaluaciones de oyentes. |
| [Recorte y movimiento de clips de audio](../AUDIO_CLIP_EDITING.ja.md)<a id="scope-native-audio-region-edit"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | ? | — | ? | Python, TypeScript y JavaScript preparan cambios en clips PCM WAV de OSTFP 2.0.0 sin dispositivos. Guardado, reapertura, PCM y deshacer probados en Windows. |
| [Selección de Comp de audio para una visita](../TAKE_COMP_EDITING.ja.md)<a id="scope-audio-visit-comp-selection"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-pitch) | ? | — | ? | Python, TypeScript y JavaScript seleccionan un Comp existente, silencio o el ajuste guardado para una visita finita y verifican sus vínculos. |

<a id="area-voice"></a>
## Síntesis vocal, pronunciación y reparto

Los ejemplos de Windows sintetizan sin conexión a partir de notas y fonemas explícitos. El anfitrión elige cantante y motor por voz. Se comprobó la reproducción exacta de fragmentos a dos voces. Falta evaluar la naturalidad.

[Expresión vocal y pruebas de escucha](#area-voice-expression) · [Integración vocal, reproducción y resíntesis](#area-voice-host)

[Leyenda](#legend) · **Estado**　**E** Ejemplo de referencia · **?** Sin verificar

**DAW / PLG / EXT**　**E** Solo ejemplo · **F** Archivo · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Escucha de IPA en WAV](singing.es.md#ipa)<a id="scope-singing"></a> | **E** | E | ? | — | ? | El ejemplo Python comprueba notas y pronunciación con IPA limitado y tempo fijo. El límite de 60 segundos se aplica a este ejemplo. |
| [Frase japonesa a dos voces](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-phrase"></a> | **E** | E | ? | — | ? | El ejemplo usa fonemas manuales, 15 notas por voz y dos silencios. Incluso tras intercambiar cantantes, el PCM reanudado coincidió con la síntesis completa. |
| [IPA manual en cinco idiomas](../../examples/sdk/offline-singing/voice-binding.md)<a id="scope-singing-ipa-languages"></a> | **E** | E | ? | — | ? | Se especifica el IPA de ejemplos breves en japonés, inglés, español, chino y francés. Se indican los símbolos no admitidos por voz y evento. |
| [Pronunciación automática de la letra](../../examples/sdk/offline-singing/README.md)<a id="scope-singing-auto-pronunciation"></a> | **?** | ? | ? | — | ? | El anfitrión conserva por separado texto y pronunciación. No se ha verificado la obtención automática de fonemas a partir de la letra. |
| [Cantante y fuente de voz por parte](singing.es.md#voice-binding)<a id="scope-voice-binding"></a> | **E** | E | ? | — | ? | Node y CPython probaron dos fuentes ipa-formants/1. Al cambiar la voz grave solo cambió su PCM. No se validaron bancos comerciales. |
| [Intercambio MIDI vocal](singing.es.md#midi)<a id="scope-vocal-midi"></a> | **E** | F | ? | — | ? | Intercambia partes vocales monofónicas con cambios de tempo y compás por SMF 1. El informe permite recuperar dos clips. Se excluyen fonemas y timbre. |
| [Tocar sílabas IPA en C++](singing.es.md#native-vowels)<a id="scope-native-vowels"></a> | **E** | ? | E | E | ? | Vista previa independiente en C++. El anfitrión aporta bancos y convierte la partitura. Un acento por nota. CLAP es un ejemplo. Sin ABI estable ni garantía de plazos. |

<a id="area-voice-expression"></a>
## Expresión vocal y pruebas de escucha

[Leyenda](#legend) · **Estado**　**△** Experimental · **?** Sin verificar

**DAW / PLG / EXT**　**E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Transiciones de tono entre notas](../../examples/sdk/offline-singing/morning-pitch.md)<a id="scope-singing-pitch"></a> | **△** | E | ? | — | ? | Se redujo el cambio de tono en los 15 ms a cada lado de los 34 límites del ejemplo a dos voces. Es una medición acústica. |
| [Vibrato según la duración vocálica](../../examples/sdk/offline-singing/nucleus-vibrato.md)<a id="scope-singing-vibrato"></a> | **△** | E | ? | — | ? | El ejemplo CLI aumenta la profundidad del vibrato durante la vocal. Se probaron 12 fragmentos. Se excluyen las notas con curva de tono explícita. |
| [Final de vocal antes de un silencio](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-release"></a> | **△** | E | ? | — | ? | Para vocales de al menos 300 ms con pausa de 120 ms o más, atenúa el último cuarto hasta 120 ms. Se comprobó la pausa y la entrada siguiente. |
| [Sibilantes simultáneas en un dúo](../../examples/sdk/offline-singing/local-deess.md)<a id="scope-singing-deess"></a> | **△** | E | ? | — | ? | Ajusta las sibilantes simultáneas de dos voces sintéticas. Se comprobaron cuatro repartos y 48 ventanas espectrales. Solo cubre el dúo. |
| [Inteligibilidad y naturalidad](../../examples/sdk/offline-singing/blind-phrase.md)<a id="scope-singing-quality"></a> | **?** | ? | ? | — | ? | Hay material para transcribir la letra a ciegas y puntuar la naturalidad. No se han confirmado resultados de oyentes. |

<a id="area-voice-host"></a>
## Integración vocal, reproducción y resíntesis

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **△** Experimental · **E** Ejemplo de referencia

**DAW / PLG / EXT**　**D** En desarrollo · **E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Motor interno de canto en Python](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-singing-internal"></a> | **△** | E | ? | ? | ? | Implementación interna PCM sin conexión en Windows. Sin API pública de Python. |
| [Motores de canto externos](singing.es.md#singing)<a id="scope-singing-host"></a> | **△** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.es.md#area-voice-host) | — | ? | Proceso JSON y PCM sin conexión. CLAP reproduce audio preparado. Studio VST3 verificó dos voces por separado a 44,1/48/96 kHz en Windows x64. Sin ABI general de complementos. |
| [Reproducción vocal desde OSTFP](singing.es.md#voice-archive)<a id="scope-voice-archive"></a> | **E** | E | ? | — | ? | Windows x64 · Dos voces. Node y el SDK TypeScript compilado reproducen audio guardado sin Python ni fuentes. Las muestras C# coincidieron en los tres modos. Se rechazan identidades incorrectas. |
| [Reproducir un tramo guardado](../../examples/sdk/offline-singing/stored-ranges.md)<a id="scope-singing-stored-range"></a> | **E** | E | ? | — | ? | Lee un tramo de un OSTFP de dos voces sin volver a sintetizar. El ejemplo Node probó 16 selecciones y ocho rechazos. |
| [Reproducción vocal híbrida](singing.es.md#hybrid)<a id="scope-hybrid"></a> | **△** | E | ? | — | ? | C++17 y CPython en Windows alternan audio guardado y síntesis sin conexión por voz. |
| [Resíntesis vocal parcial](singing.es.md#refresh-host)<a id="scope-refresh-host"></a> | **E** | E | ? | — | ? | Windows x64 · Node, CPython y C#, dos voces. Sin cambios, cero llamadas. Una al editar una nota grave y dos al cambiar texto común. El tempo obliga a regenerar todo. |
| [Transferencia parcial por voz](singing.es.md#stem-session)<a id="scope-stem-session"></a> | **E** | E | ? | — | ? | Windows x64 · singing-stem-edit/1. Los parches de Node a C# reprodujeron ambas voces completas. Python sigue enviando el PCM íntegro a Node. Solo sin conexión. |
| [Intercambio de pistas vocales](../../examples/sdk/offline-singing/native-stems.md)<a id="scope-vocals"></a> | **E** | E | ? | — | ? | Node y C# intercambian dos voces sintetizadas en Windows. Solo se verificaron bloques sin conexión. |
| [DAW, complementos y tiempo real](singing.es.md#singing)<a id="scope-singing-host-verification"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.es.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.es.md#area-voice-host) | ? | ? | Windows x64 · Tras restaurar y buscar, el máster VST3 de Studio coincidió con PCM a 44.1/48/96 kHz con error ≤1e-7. Sin pruebas de dispositivo ni de plazos en vivo. |

<a id="area-analysis"></a>
## Análisis de audio, voz y letras

Las mediciones sin conexión sugieren cortes, afinación y rejilla. Para procesar audio, consulta las dos tablas siguientes.

[Detección y reducción de ruido](#area-noise) · [Separación de fuentes y exportación WAV](#area-separation)

[Transcripción](#scope-speech-text) · [Letra del canto](#scope-singing-transcription) · [Sincronizar la letra](#scope-lyrics-align) · [LRC](#scope-lyrics-lrc)

Los ejemplos Python de voz y letra usan un canal de WAV PCM16 mono o estéreo, de 8 a 48 kHz, hasta 60 segundos. No forman parte de la API pública.

[Leyenda](#legend) · **Estado**　**△** Experimental · **E** Ejemplo de referencia · **◇** Previsto · **?** Sin verificar

**DAW / PLG / EXT**　**E** Solo ejemplo · **F** Archivo · **?** Sin verificar · **◇** Previsto · **—** No aplica

**Tools**　**?** Vía sin verificar · **×** No disponible

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Ataques por cambios de nivel](../../examples/sdk/audio-analysis/README.md)<a id="scope-onset-level"></a> | **E** | E | ? | — | ? | Compara el nivel RMS en ventanas contiguas de 10 ms para sugerir cortes. La primera sirve de referencia. No corta el audio. |
| [Desfase de ataque por instrumento](analysis.es.md#analysis)<a id="scope-onsets"></a> | **△** | E | ? | ◇ | ? | Compara ataques detectados y anotados en 16 fragmentos de cuatro instrumentos. Permite revisar marcadores sin alinear el audio. |
| [Repetición de nota y resonancia](../../examples/sdk/audio-analysis/repeat.md)<a id="scope-onset-repeat"></a> | **△** | E | ? | — | ? | Examina nuevos ataques durante el decaimiento para detectar marcas duplicadas o repeticiones omitidas en pruebas sin conexión. |
| [Tempo por intervalos entre ataques](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tempo"></a> | **E** | E | ? | — | ? | Sugiere los BPM de la rejilla a partir de los ataques. Supone un ataque por pulso. Comprueba de oído el tempo doble o mitad. |
| [Altura y periodicidad de una nota](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tone"></a> | **E** | E | ? | — | ? | Permite revisar afinación o preparar una guía con una nota sostenida. La periodicidad mide la repetición de la señal. No identifica al cantante. |
| [Capa de revisión de propuestas](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-guide"></a> | **E** | E | ? | — | ? | Envía medidas a una capa de revisión. Con la partitura y el origen se ubican en Source Ticks. Se conservan audio y partitura. |
| [Análisis continuo por bloques](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-blocks"></a> | **E** | E | ? | — | ? | audio-analysis/2 conserva ventanas y ataques entre bloques de una solicitud para evitar duplicados. Cada solicitud nueva reinicia el historial. |
| [Transcripción de voz hablada en WAV](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-text"></a> | **E** | F | ? | — | ? | El ejemplo Python requiere el idioma instalado en Windows. Reconoció dos frases de voz sintética japonesa sin guion y devolvió texto para revisar. |
| [Localizar palabras en la grabación](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-words"></a> | **E** | F | ? | — | ? | Busca palabras en el JSON. Las frases usan posiciones de la grabación original. Los límites de palabra y la confianza son estimaciones. El silencio no produce texto. |
| [Extraer la letra del canto](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-singing-transcription"></a> | **?** | ? | ? | — | ? | Sin letra previa, el ejemplo propone texto con un reconocedor de voz. La precisión con canto real o música de fondo sigue sin verificarse. |
| [Sincronizar una letra existente](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-align"></a> | **E** | F | ? | — | ? | Asigna líneas UTF-8 a los pasajes según el nivel cada 10 ms. No requiere reconocimiento y no verifica la letra. La música de fondo puede ocultar pausas. |
| [Exportar texto sincronizado a LRC](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-lrc"></a> | **E** | F | ? | — | ? | Exporta las líneas reconocidas o aportadas con inicios redondeados a 0,01 s. El JSON conserva finales y palabras. La partitura queda intacta. |
| [Solicitudes externas de análisis](../../examples/sdk/audio-analysis/external-analysis.md)<a id="scope-analysis-external"></a> | **◇** | ◇ | ? | ◇ | × | Se prevé solicitar análisis DSP desde un dispositivo o un LLM a través del anfitrión. No se ha verificado la ejecución externa. |

<a id="area-noise"></a>
## Detección y reducción de ruido

Para atenuar una banda manualmente, consulta [filtros y EQ](#scope-filters). La limpieza automática no se ha verificado.

[Leyenda](#legend) · **Estado**　**P** Vista previa · **△** Experimental · **E** Ejemplo de referencia · **?** Sin verificar

**DAW / PLG / EXT**　**A** Componente · **E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**?** Vía sin verificar

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Picos espectrales y zumbido](../portable-dsp/README.md#compare-a-take-with-background-noise)<a id="scope-spectrum-check"></a> | **P** | A | A | ? | ? | Busca picos persistentes a bajas frecuencias con SpectrumAnalyzer para elegir bandas de EQ. Una nota también puede producir un pico. |
| [Potencia por banda frente al ruido de sala](../portable-dsp/examples/noise_profile.cpp)<a id="scope-noise-profile"></a> | **E** | E | ? | — | ? | Compara ambiente y toma con igual ganancia y frecuencia de muestreo. El ejemplo C++ indica cambios en dB por banda. No mide la relación señal/ruido ni elimina ruido. |
| [Sonoridad antes y después de la limpieza](../portable-dsp/README.md)<a id="scope-loudness-check"></a> | **P** | A | A | ? | ? | Mide los LUFS del mismo tramo antes y después del proceso externo para igualar niveles al escuchar. Los LUFS no miden por sí solos el ruido eliminado. |
| [Correlación estéreo y compatibilidad mono](../portable-dsp/README.md)<a id="scope-stereo-check"></a> | **P** | A | A | ? | ? | Compara niveles central y lateral y la correlación estéreo para detectar cancelaciones en mono. El centro puede contener varios instrumentos. |
| [Errores de tono con ruido blanco](../../examples/sdk/audio-analysis/noise-grid.md)<a id="scope-white-noise-pitch"></a> | **△** | E | ? | — | ? | 285 ventanas mono sintéticas a 44,1 kHz muestran cuándo conviene revisar la guía de tono. No se genera audio limpio. |
| [Corrección de tono estimado con ruido correlacionado](../../examples/sdk/audio-analysis/noise-covariance.md)<a id="scope-correlated-noise-pitch"></a> | **△** | E | ? | — | ? | 643 centros. Las cinco variantes perdieron un acierto de flauta. Sin casos recuperables en el grupo. Sin conexión. [Por instrumento](../../examples/sdk/audio-analysis/period-transfer.md) |
| [Reducción automática de ruido con salida de audio](../../examples/sdk/audio-analysis/FEATURES.tsv)<a id="scope-noise-reduction"></a> | **?** | ? | ? | ? | ? | No se ha verificado una vía que estime el perfil de ruido y exporte audio limpio. Un filtro atenúa también la música de la banda elegida. |

<a id="area-separation"></a>
## Separación de fuentes y exportación WAV

HPSS y pitch-comb generan audio estimado. Aún no se admite separar voces, bajo y batería por instrumento.

[Leyenda](#legend) · **Estado**　**P** Vista previa · **E** Ejemplo de referencia · **×** Sin soporte

**DAW / PLG / EXT**　**A** Componente · **E** Solo ejemplo · **F** Archivo · **?** Sin verificar · **◇** Previsto · **×** No disponible · **—** No aplica

**Tools**　**?** Vía sin verificar · **×** No disponible

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Sonidos sostenidos y ataques (HPSS)](analysis.es.md#separation)<a id="scope-hpss"></a> | **P** | A | A | ◇ | ? | Escucha la pista percusiva para seguir el ritmo o la armónica para oír las notas sostenidas. Los ataques del piano pueden mezclarse con la batería. |
| [Extracción por altura y señal residual](analysis.es.md#attacks)<a id="scope-guided"></a> | **P** | A | A | ◇ | ? | Indica intervalos y frecuencias a pitch-comb. Compara la melodía extraída con el resto. Pueden filtrarse instrumentos que comparten armónicos. |
| [Ajuste de la guía de extracción](../source-separation/README.md#pitch-guided)<a id="scope-guide-refine"></a> | **E** | E | ? | — | ? | El ejemplo Python usa fase o armónicos para ajustar una guía inicial si la voz se desvía. Comprueba de oído si se cuela acompañamiento. |
| [Exportación de estimaciones a WAV](../source-separation/FEATURES.tsv)<a id="scope-separation-wav"></a> | **E** | F | ? | — | ? | El ejemplo Python guarda WAV y un manifiesto separation-result/1. Importa ambos audios en pistas separadas para comparar. Se conserva el clip entero en memoria. |
| [Separación con canales independientes](../source-separation/FEATURES.tsv)<a id="scope-planar"></a> | **P** | A | A | — | ? | El proceso nativo sin conexión usa un búfer por canal y almacena el resultado completo. |
| [Separación por bloques y reapertura](analysis.es.md#separation-blocks)<a id="scope-separation-host"></a> | **E** | E | ? | ◇ | ? | Anfitrión Python con bloques a 8 kHz. A 48 kHz, ambos métodos conservaron el WAV al mover, reabrir y guardar en mono y estéreo. Un par por carpeta. |
| [Separación por instrumento](../source-separation/README.md)<a id="scope-stems"></a> | **×** | × | × | ◇ | × | No hay métodos aprobados para instrument-stems. [Plan para dispositivos y LLM](../../examples/sdk/separation-host/README.md#external) |

<a id="area-tools"></a>
## Detección y negociación de Tools

La negociación elige una versión común y las operaciones disponibles. El anfitrión concede permisos y decide qué propuestas aplicar. [Borrador](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

[Edición y guardado con Tools](#area-score-tools) · [Sincronización del proyecto con Tools](#area-project-sync) · [Control de complementos desde Tools](#area-plugin-control) · [Compatibilidad por formato de complemento](#area-plugin-formats)

[Leyenda](#legend) · **Estado**　**◆** Comparado con 1.1.27 · **△** Experimental · **E** Ejemplo de referencia · **H** Responsabilidad del anfitrión

**DAW / PLG / EXT**　**●** Conectado · **T** Host de prueba · **A** Componente · **E** Solo ejemplo · **H** Por integrar · **?** Sin verificar · **—** No aplica

**Tools**　**—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Negociación Tools · TypeScript / JS](../typescript/FEATURES.tsv)<a id="scope-negotiation"></a> | **◆** | A | ? | — | — | Mayor revisión común, operaciones compatibles en orden o null. [API](../typescript/README.md#tools-negotiation) |
| [Negociación Tools · Python](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-python-tools"></a> | **◆** | A | ? | — | — | Mayor revisión común, operaciones compatibles en orden o None. [API](../python/README.md#tools-negotiation) |
| [Detección y carga de complementos](../../examples/sdk/tools-editing/README.md#find-vst3-and-clap-in-selected-folders)<a id="scope-tools-runtime"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.es.md#tools) | [T](compatibility.es.md#hosts) | — | — | Windows busca VST3 y CLAP en carpetas elegidas y vuelve a comprobar los módulos antes de cargarlos. La DAW cubre detección y propuestas VST3. |
| [Autorización de cambios de Tools](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)<a id="scope-tools-approval"></a> | **H** | H | H | — | — | El anfitrión revisa y autoriza los cambios tras la negociación. |
| [Detección e inicio de Tools](../../examples/sdk/tools-editing/README.md#initialize-a-tool-over-draft-framed-stdio)<a id="scope-tool-start"></a> | **E** | E | ? | — | — | Busca descriptores en carpetas autorizadas, resuelve la referencia y comprueba el permiso local antes de iniciar la sesión por stdio. |

<a id="area-score-tools"></a>
## Edición y guardado con Tools

Editing Profile r1 permite proponer cambios en datos seleccionados del proyecto. Los esquemas de Core y OSTFP se mantienen. [Borrador](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **P** Vista previa

**DAW / PLG / EXT**　**●** Conectado · **T** Host de prueba · **A** Componente · **F** Archivo · **?** Sin verificar · **—** No aplica

**Tools**　**—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Adición de escalas](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-scale"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.es.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | — | SDK 1.x, Python y TypeScript, revisión 1. Lee acordes y escalas en orden guardado y añade escalas con ID nuevos sin solapamientos dentro del rango. Studio recibe propuestas de adición. |
| [Aplicación, guardado y deshacer](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-save"></a> | **P** | F | ? | — | — | CLI Python de desarrollo en Windows x64. Vista previa de velocidad, división o escala en Core 6.0 u OSTFP de solo partitura. Guardado en SQLite y un deshacer al reabrir. Sin escritura en DAW. |
| [Escucha MIDI y selección de toma](../../examples/sdk/tool-session/README.md#installed-midi-session)<a id="scope-tool-take"></a> | **P** | A | ? | — | — | SDK Python de desarrollo en Windows x64. La escucha usa la pista seleccionada sin editar. Añada y active una toma en un grupo fijo de Core 6.0 y deshaga con el anfitrión. Sin prueba de altavoces. |

<a id="area-project-sync"></a>
## Sincronización del proyecto con Tools

Project Sync r1 avisa de cambios confirmados a las Tools del mismo proyecto abierto. Para otros equipos, consulta [colaboración en red](#area-network). [Borrador](../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **P** Vista previa · **?** Sin verificar

**DAW / PLG / EXT**　**T** Host de prueba · **A** Componente · **?** Sin verificar · **—** No aplica

**Tools**　**—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Project Sync · avisos de cambios](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)<a id="scope-sync-view"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding) | — | — | SDK 1.x en Python y TypeScript dentro del proceso. Todo suscriptor consulta la revisión antes de guardar. Windows x64 cubre 24 órdenes de entrega y publicaciones en conflicto. |
| [Permisos y actualización en segundo plano](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-grants"></a> | **P** | A | ? | — | — | Wheel Python de desarrollo en Windows. Actualiza las vistas autorizadas, conserva los ID seleccionados visibles e invalida permisos sustituidos. En memoria, sin DAW externo. |
| [Deshacer y avisos tardíos](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-undo"></a> | **P** | A | ? | — | — | Wheel Python de desarrollo en Windows. Un nivel de deshacer y rehacer en memoria con nueva revisión. Cliente JS separado rechaza respuestas tardías. Sin DAW externo ni recuperación en disco. |
| [Reapertura y conflictos al guardar](../../examples/sdk/tools-editing/README.md#stored-project-sync)<a id="scope-sync-save"></a> | **P** | A | ? | — | — | Wheel Python de desarrollo en Windows, dos conexiones SQLite. Conserva cambios en memoria ante conflictos. Recarga confirmada y consulta por ID de operación. Sin fusión automática ni DAW externo. |
| [Pruebas en DAW independientes](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)<a id="scope-sync-daw"></a> | **?** | ? | ? | — | — | Se probó la notificación en el anfitrión de referencia y VST3. Faltan trazas propias de guardado, reapertura y deshacer en DAW independientes. |

<a id="area-plugin-control"></a>
## Control de complementos desde Tools

Tool → anfitrión → complemento. El anfitrión carga el complemento, expone los parámetros autorizados y comprueba las solicitudes. Cada fila cubre solo la vía indicada. [Borrador](../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **△** Experimental · **E** Ejemplo de referencia

**DAW / PLG / EXT**　**T** Host de prueba · **A** Componente · **E** Solo ejemplo · **?** Sin verificar · **—** No aplica

**Tools**　**—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Lectura de parámetros](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)<a id="scope-param-list"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.x lee Parameter Catalog revisión 1 por instancia. Windows x64 cubre números, booleanos, opciones y 16 combinaciones de permisos en Python y TypeScript. |
| [Cambios de parámetros en vivo](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)<a id="scope-param-write"></a> | **◐** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | En Windows x64 se verifican ganancia, audio y deshacer en VST3 y CLAP. Si el valor falta o difiere, se exige reabrir. Python y TypeScript comprueban 240 propuestas. |
| [Avisos de cambios de parámetros](../../examples/sdk/tools-editing/README.md#multi-metadata-rescan)<a id="scope-param-notify"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | Actualiza el catálogo del dispositivo tras cambios de valor o metadatos CLAP o del título VST3. |
| [Automatización por bloque](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)<a id="scope-param-block"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.x valida propuestas de pasos y rampas lineales en un bloque. Python y TypeScript cubren 900 casos límite en Windows x64. Pruebas VST3 y CLAP con pasos sin conexión. |
| [Edición de puntos guardados](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)<a id="scope-param-points"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | — | SDK 1.x edita puntos numéricos escalonados de dispositivos OSTFP en Source Ticks. En Windows x64 se verificaron bytes idénticos, Project Sync y deshacer en Python y TypeScript. |
| [Control de varias instancias](../../examples/sdk/tools-editing/README.md#clap-pair)<a id="scope-param-pair"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#clap-pair) | — | — | Se elige una de dos instancias CLAP y se comprueba que la otra conserva valores, audio y estado al editar o deshacer. |
| [Guardado y restauración del estado](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)<a id="scope-param-state"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances) | — | — | Guarda estados VST3 y CLAP en OSTFP y los restaura en instancias nuevas. La exploración de preajustes es independiente. |
| [Cambios por lotes en Global Mix](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)<a id="scope-param-mix"></a> | **E** | E | ? | — | — | Previsualiza, confirma, vuelve a leer y deshace el lote como una transacción. Requiere adaptadores con restauración exacta. |
| [Consulta y orden de efectos](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp)<a id="scope-chain-order"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp) | — | — | Lee la cadena, previsualiza el orden y lo guarda en OSTFP tras comprobar orden previo y revisión. |
| [Inserción de efectos](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)<a id="scope-chain-add"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp) | — | — | Selecciona un efecto ofrecido por el anfitrión y su posición. Se probaron guardado, reapertura y deshacer. |
| [Eliminación de efectos](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect)<a id="scope-chain-remove"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect) | — | — | Se comprueban dependencias antes de eliminar. En Windows se verificaron guardado, deshacer y reapertura con el VST3 restante. |
| [Sustitución y recuperación](../../examples/sdk/tools-editing/README.md#live-replacement)<a id="scope-chain-replace"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#live-replacement) | — | — | Sustituye el proceso VST3 o CLAP, invalida los permisos anteriores y recupera efectos ausentes. |
| [Control desde aplicaciones externas](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)<a id="scope-tools-client"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | Un cliente local solicita cambios autorizados al anfitrión por canales JSON o MCP. Solo se cubren las operaciones y dispositivos de ejemplo. |

<a id="area-plugin-formats"></a>
## Compatibilidad por formato de complemento

↑ [Control de complementos desde Tools](#area-plugin-control)

[Leyenda](#legend) · **Estado**　**△** Experimental · **?** Sin verificar · **—** Fuera de alcance

**DAW / PLG / EXT**　**●** Conectado · **T** Host de prueba · **?** Sin verificar · **×** No disponible · **—** No aplica

**Tools**　**—** No aplica

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Anfitrión VST3](hosts.es.md#mac-playback)<a id="scope-hosts"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.es.md#tools) | [T](compatibility.es.md#hosts) | — | — | Windows/macOS verificaron dos instancias y recuperación. Windows probó carpetas. El DAW detecta VST3 y recibe propuestas. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [Anfitrión CLAP](compatibility.es.md#hosts)<a id="scope-clap"></a> | **△** | ? | [T](compatibility.es.md#hosts) | — | — | Windows y macOS verificaron estéreo, deshacer, recuperación OSTFP y uso con VST3. Windows probó carpetas. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [Anfitrión AUv3](compatibility.es.md#hosts)<a id="scope-au"></a> | **△** | ? | [T](compatibility.es.md#hosts) | — | — | El anfitrión de macOS probó AUv3 junto con CLAP. |
| [Anfitrión AUv2](compatibility.es.md#hosts)<a id="scope-auv2"></a> | **?** | ? | ? | — | — | No constan pruebas de carga o restauración de AUv2. Los resultados de AUv3 solo cubren AUv3. |
| [Adaptador AAX](../../docs/DEVELOPMENT_PLAN.ja.md)<a id="scope-aax"></a> | **—** | × | × | — | — | Fuera del alcance de Tools. Puede conservarse el identificador de formato. |

<a id="area-network"></a>
## Colaboración en red

[Leyenda](#legend) · **Estado**　**◐** Soporte limitado · **E** Ejemplo de referencia · **◇** Previsto · **?** Sin verificar · **H** Responsabilidad del anfitrión

**DAW / PLG / EXT**　**A** Componente · **E** Solo ejemplo · **H** Por integrar · **?** Sin verificar · **◇** Previsto · **—** No aplica

**Tools**　**H** A cargo del anfitrión · **?** Vía sin verificar · **×** No disponible

| Función o alcance | Estado | DAW | PLG | EXT | Tools | Soporte actual y pruebas |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Transferencia por rangos](network.es.md#exchange-ranges)<a id="scope-exchange-ranges"></a> | **◐** | A | ? | — | ? | Efficient Exchange 1.0.0. HTTP local en Windows reemplaza un WAV sintético de 60 s en 46 rangos con Score y Manifest. SQLite guarda rangos. La revisión final carga todo el proyecto. |
| [Propuestas y conflictos](network.es.md#exchange-review)<a id="scope-exchange-review"></a> | **◐** | A | ? | — | ? | Solo instantáneas musicales cerradas de 5.4. El anfitrión autoriza los cambios y guarda el proyecto y el recibo juntos. |
| [Recuperar el resultado tras un corte](network.es.md#network-recovery)<a id="scope-network-recovery"></a> | **E** | E | ? | — | ? | HTTP local en Windows. Python reanuda al recuperar espacio en SQLite durante el envío o la confirmación. Una revisión tras reintentar. Node.js probó cambios cortos. Sin DAW. |
| [Historial de Distributed Session 0.7](network.es.md#session-history)<a id="scope-session-history"></a> | **◐** | A | ? | — | ? | Recupera eventos, pistas asignadas y posición a partir de una instantánea fiable. La revisión de SQLite se separa del estado musical. |
| [Lectura de Distributed Session 0.8](network.es.md#session-read)<a id="scope-session-read"></a> | **◐** | A | ? | — | ? | El lector de Core 6.0.0 valida funciones y vínculos de instantáneas y eventos. Falta la aplicación completa de eventos. |
| [Acceso de participantes](../../examples/sdk/network/README.md)<a id="scope-network-access"></a> | **H** | H | ? | ? | H | El anfitrión gestiona altas, emisión y revocación de certificados y confianza entre equipos. |
| [Colaboración entre dos equipos](../../examples/sdk/network/README.md#standalone)<a id="scope-network-devices"></a> | **?** | ? | ? | ◇ | ? | IPv4 privada configurable. Falta medir dos equipos físicos, latencia y pérdida de paquetes. |
| [Reproducción sincronizada](../../examples/sdk/network/README.md)<a id="scope-network-playback"></a> | **◇** | ? | ? | ◇ | × | Se medirán la deriva del reloj y la alineación de Visit entre equipos. Sin garantía de latencia para tocar en directo. |
| [Reanudar una edición con TLS mutuo](network.es.md#network-mtls)<a id="scope-network-mtls"></a> | **E** | E | ? | — | ? | HTTPS local en Windows, TLS 1.3. Python y Node.js reanudan un WAV de 200 ms tras rotar certificados y recuperan el recibo. Se rechazan certificados y permisos anteriores al reiniciar. |
| [Recuperación automática por HTTPS](network.es.md#network-delivery)<a id="scope-network-delivery"></a> | **E** | E | ? | — | ? | Python y mTLS local en Windows. Con retrasos, pérdidas y respuestas antiguas se reenvió un rango del WAV de 200 ms. El WAV de 60 s usó 46 rangos y una revisión. Sin prueba entre equipos. |
| [Anfitrión y remitente independientes](network.es.md#network-standalone)<a id="scope-network-standalone"></a> | **E** | E | ? | ? | ? | Python CLI con mTLS local en Windows. Exportación exacta. --recover-restart permite un reinicio con el mismo ID de base y generación de acceso. Sin segundo equipo. |
| [Consultar el progreso](network.es.md#network-status)<a id="scope-network-status"></a> | **E** | E | ? | ? | ? | CLI Python con mTLS local en Windows. Consulta de solo lectura con instancia del anfitrión, bytes pendientes y recibo. El tiempo incluye la conexión. |
| [Suspender y reanudar el acceso](network.es.md#network-suspend)<a id="scope-network-suspend"></a> | **E** | E | ? | ? | ? | Ejemplo local de Windows. La suspensión persiste en SQLite tras reiniciar. Al reanudar se necesita un permiso nuevo. La revocación del certificado es independiente. |
