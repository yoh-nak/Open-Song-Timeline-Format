# Integración del SDK en OSTF Studio

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[Compatibilidad del SDK](../sdk/features/compatibility.es.md) · [Madurez por función](../sdk/features/maturity.es.md)

main es público. A y B son ramas locales independientes. Cada función enlaza con su alcance en el SDK. ↳ indica una operación específica.

**● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance**

● exige una llamada al SDK o al contrato Tools. × solo describe la ruta observada. ? indica falta de evidencia sin causa conocida salvo indicación. Sin nuevas pruebas. Texto asistido por máquina.

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · Desarrollo local · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)
- B · `codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)

`README.md` = `third_party/ostf-sdk/README.md` · `sdk_writer.py` = `src/ui/sdk_writer.py` · `SDK_REPLACEMENT_AUDIT.md` = `docs/SDK_REPLACEMENT_AUDIT.md`

[Madurez del SDK por función de la DAW](#daw) · [Conversión de archivos](#area-conversion) · [Partituras y proyectos](#area-files) · [Piano roll y edición MIDI](#area-midi-editing)

[Notación y edición](#area-notation) · [Generación musical por parte](#area-arrangement) · [Arreglos de varios compases](#area-composition) · [Regeneración selectiva](#area-regeneration)

[Comparación, escucha y adopción](#area-generation-review) · [Transporte, tempo y compás](#area-transport) · [Instrumentos y DSP](#area-sound) · [Tono y edición de audio](#area-pitch)

[Síntesis vocal, pronunciación y reparto](#area-voice) · [Expresión vocal y pruebas de escucha](#area-voice-expression) · [Integración vocal, reproducción y resíntesis](#area-voice-host) · [Análisis de audio, voz y letras](#area-analysis)

[Detección y reducción de ruido](#area-noise) · [Separación de fuentes y exportación WAV](#area-separation) · [Detección y negociación de Tools](#area-tools) · [Edición y guardado con Tools](#area-score-tools)

[Sincronización del proyecto con Tools](#area-project-sync) · [Control de complementos desde Tools](#area-plugin-control) · [Compatibilidad por formato de complemento](#area-plugin-formats) · [Colaboración en red](#area-network)

<a id="daw"></a>
## Madurez del SDK por función de la DAW

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Abrir y guardar OSTFP](../sdk/features/maturity.es.md#daw) | ◐ | ◐ | ◐ | Abrir partitura o paquete y consultar versiones y resumen [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Abrir no garantiza editar todos los campos. |
| [Transporte y bucles (control por fotogramas)](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Grabación multipista](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Grabación MIDI en vivo](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio de archivos MIDI](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Mapas de tempo y compás](../sdk/features/maturity.es.md#daw) | ? | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo y compás → BPM exactos y grupos de pulsos · B `sdk_writer.py:277` | Solo mapa guardado |
| [Edición de clips de audio (recorte y movimiento)](../sdk/features/maturity.es.md#daw) | ? | ? | ◐ | Mover región → cambiar el tick inicial en una copia · B `sdk_writer.py:61`<br>Recortar región → fijar primer fotograma y longitud en una copia · B `sdk_writer.py:63` | Solo copia. Los medios o dispositivos pueden impedirla. |
| [Selección de tomas (por visita)](../sdk/features/maturity.es.md#daw) | ? | ? | ◐ | Una repetición → elegir Comp, silencio o selección predeterminada en una copia · B `sdk_writer.py:68`<br>Revisar cambios por repetición y rutas de cadena lateral · B `sdk_writer.py:785` | Solo la operación indicada |
| [Estiramiento y ajuste temporal](../sdk/features/maturity.es.md#daw) | × | × | × | Cambiar tono con AudioPitchWarp. offline-pitch-v1 sin confirmar [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` · B AudioPitchWarp | Warp del SDK en planificación. Exportación de nota aparte. |
| [Transposición mono sin conexión](../sdk/features/maturity.es.md#daw) | ? | ? | ● | B · Una nota → copia WAV<br>Windows x64 a 16/44.1/48 kHz. PCM idéntico y diferencia de mediana de hasta 1e-8 Hz. Sin prueba auditiva ni de interfaz. `HANDOFF.md` · `tests/sdk_pitch.py` | Requiere una nota con tono continuo · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| [Deshacer y rehacer](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Síntesis de teclado](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Muestreador y pads](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Mezclador de canales](../sdk/features/maturity.es.md#daw) | × | × | × | Procesar efectos y medidores en tiempo real en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Implementación de Studio |
| [Buses, envíos y cadenas laterales](../sdk/features/maturity.es.md#daw) | ? | ◐ | ? | Comprimir sin conexión con otro WAV como detector A `HANDOFF.md:59` | Solo cadena lateral |
| [Efectos de inserción en serie](../sdk/features/maturity.es.md#daw) | ? | ◐ | ? | Renderizar un grafo en serie a WAV sin conexión con Python A `sdk_writer.py:361` | Solo WAV sin conexión |
| [Automatización de parámetros](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Complementos externos](../sdk/features/maturity.es.md#daw) | ◐ | ◐ | ◐ | Descubrir herramientas VST3 y solicitar propuestas de edición [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Solo recepción de propuestas. |
| [Medición de sonoridad y espectro](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Congelación de pistas](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Mezcla final y exportación WAV](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Exportación por pistas](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Colaboración en red](../sdk/features/maturity.es.md#daw) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio de notas entre proyectos](../sdk/features/maturity.es.md#daw) | × | × | × | Studio · readDawProject / writeDawProject | Studio incluye WAV incrustado. La CLI del SDK comprueba notas y velocidad en 1–8 pistas. No se verificó la conservación del audio. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.es.md#dawproject) Sin llamada confirmada a la CLI |
| [Reparto vocal y recuperación](../sdk/features/maturity.es.md#daw) | ? | ? | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | Una voz por instancia. Dos voces probadas por separado. |

<a id="studio-files"></a><a id="musicxml"></a><a id="area-conversion"></a>
## Conversión de archivos

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Extracción y empaquetado de partituras OSTFP](../sdk/features/maturity.es.md#scope-package-conversion) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#packaged.es) · Solo el proceso independiente. |
| [Intercambio de partitura MIDI · SMF 0/1](../sdk/features/maturity.es.md#scope-score-midi) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#score-midi.es) · Solo el proceso independiente. |
| [Exportación ChordPro](../sdk/features/maturity.es.md#scope-chordpro) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#chordpro.es) · Solo el proceso independiente. |
| [Exportación estéreo · 7 formatos](../sdk/features/maturity.es.md#scope-rendered-audio) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#render.es) · Solo el cliente independiente. |
| [Audio · WAV, AIFF, FLAC](../sdk/features/maturity.es.md#scope-pcm-exchange) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#pcm.es) · Solo el proceso independiente. |
| [Eventos MIDI · SMF 0/1](../sdk/features/maturity.es.md#scope-midi-events) | ? | ? | ? | MIDI | [Worker v1](../examples/sdk/conversion-host/README.md#midi.es) · Solo se probó el cliente C++20. Studio sin verificar. |
| [Intercambio de notas DAWproject](../sdk/features/maturity.es.md#scope-exchange-dawproject) | × | × | × | Studio · readDawProject / writeDawProject | En Windows x64 la prueba aislada de Studio guardó la salida del SDK y se cotejaron 2 y 2049 notas y un WAV. Invocación desde la aplicación sin verificar. [Coinciden niveles, panorama y 3 tramos del bucle.](../examples/sdk/conversion-host/README.md#mix-loop) [WAV procesado · PCM24 · 9000](../examples/sdk/conversion-host/README.md#clip-render) [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.es.md#dawproject) Sin llamada confirmada a la CLI [Proceso v1](../examples/sdk/conversion-host/README.md#es) [Comparación DSP, tono con diferencia máxima de 0,125 LSB y estiramiento idéntico](../examples/sdk/conversion-host/README.md#clip-warp) [Warps compartidos con diferencia ≤1 LSB y 3 bucles de notas coincidentes](../examples/sdk/conversion-host/README.md#clip-timing) |
| [Intercambio MusicXML](../sdk/features/maturity.es.md#scope-musicxml-roundtrip) | × | × | × | Implementación de Studio · MusicXmlImport.cpp / ScoreView.cpp [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L291) · A `MusicXmlImport.cpp:291` | Entrada y salida propias. Ida y vuelta SDK sin verificar. |
| [MusicXML 4.0 · importación](../sdk/features/maturity.es.md#scope-musicxml) | ? | ● | ? | Preparar el tempo inicial en una copia de Core 6.0 A `sdk_writer.py:703`<br>Preparar repeticiones con un mapa de compases en Core 6.0 u OSTFP 2.0 A `HANDOFF.md:89` | Solo datos de reproducción. Lectura propia de la partitura. |
| [Intercambio MXL comprimido](../sdk/features/maturity.es.md#scope-mxl) | × | × | × | MXL → Studio · `MediaImport.cpp:285–287` | Lectura propia. Exportación comprimida y uso del SDK sin verificar. |
| [MusicXML 4.0 · Exportación CLI de Python](../sdk/features/maturity.es.md#scope-xml-export) | × | × | × | Studio → writePartXml · `ScoreView.cpp:434` | Escritor propio. Uso de la CLI sin verificar. |
| [Reconocimiento · PDF / PNG → OSTF](../sdk/features/maturity.es.md#scope-recognition) | × | × | × | Audiveris → MXL → MusicXML | Studio requiere Audiveris y un único MXL. El ejemplo del SDK parte de resultados revisados. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.es.md#recognition) Sin llamada confirmada a la CLI |
| [Exportar partitura · OSTF → PDF](../sdk/features/maturity.es.md#scope-pdf-export) | × | × | × | Studio · writeSheetPdf | Studio imprime guías y partes. El SDK cubre una voz en clave de sol, A4, 3/4 o 4/4 y hasta 64 compases. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/ScoreView.cpp#L433) · [SDK](../sdk/features/conversion.es.md#pdf-export) Sin llamada confirmada a la CLI |
| [Escáner y conexión a DAW](../sdk/features/maturity.es.md#scope-recognition-verification) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio vocal · SVP](../sdk/features/maturity.es.md#scope-exchange-svp) | × | × | × | Studio · Exportación propia (SynthVExport) | Voz principal, coro o ambos. Lectura sin verificar. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MainComponent.cpp#L1587) · [SDK](../sdk/features/conversion.es.md#svp) Sin llamada confirmada a la CLI [Proceso v1](../examples/sdk/conversion-host/README.md#es) · Solo se probó el ejemplo C++20. La integración con Studio no está verificada. [194 notas solistas y 10 de coro coinciden con SVP separados](../examples/sdk/conversion-host/README.md#voice-parts) |
| [Intercambio vocal · VSQX](../sdk/features/maturity.es.md#scope-exchange-vsqx) | ? | × | ? | Studio · Exportación propia (SynthVExport) | A exporta con SynthVExport.cpp. Lectura sin verificar. A · `MainComponent.cpp:1651` · [SDK](../sdk/features/conversion.es.md#vsqx) Sin llamada confirmada a la CLI [Proceso v1](../examples/sdk/conversion-host/README.md#es) · Solo se probó el ejemplo C++20. La integración con Studio no está verificada. [194 notas solistas y 10 de coro cotejadas con el archivo conjunto](../examples/sdk/conversion-host/README.md#voice-parts) |
| [Intercambio vocal · VPR](../sdk/features/maturity.es.md#scope-exchange-vpr) | ? | ? | ? | Sin verificar | Hay conversión en el SDK. No se identificó entrada ni salida en Studio. [SDK](../sdk/features/conversion.es.md#vpr) Sin llamada confirmada a la CLI |
| [Intercambio vocal · USTX](../sdk/features/maturity.es.md#scope-exchange-ustx) | ? | × | ? | Studio · Exportación propia (SynthVExport) | A ofrece la misma selección vocal. Lectura sin verificar. A · `MainComponent.cpp:1652` · [SDK](../sdk/features/conversion.es.md#ustx) Sin llamada confirmada a la CLI [Proceso v1](../examples/sdk/conversion-host/README.md#es) · Solo se probó el ejemplo C++20. La integración con Studio no está verificada. [194 notas solistas y 10 de coro cotejadas con el archivo conjunto](../examples/sdk/conversion-host/README.md#voice-parts) |
| [VSQ / UST](../sdk/features/maturity.es.md#scope-legacy-vocal-files) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Reproducción en editores vocales](../sdk/features/maturity.es.md#scope-vocal-editor-check) | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="ostfp"></a><a id="area-files"></a>
## Partituras y proyectos

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Entrada y salida de partituras y proyectos](../sdk/features/maturity.es.md#scope-score-io) | ● | ● | ● | Abrir partitura o paquete y consultar versiones y resumen [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Abrir no garantiza editar todos los campos. |
| ↳ Recurso local | ? | ● | ● | Verificar un recurso local elegido sin acceder a su URI A `README.md:5`<br>Verificar archivo local → comparar los bytes elegidos. Sin hash no se confirma la identidad. · B `SdkScoreOverview.cpp:659` | Solo la operación indicada |
| ↳ WAV guardado | ? | ● | ? | Guardar una alternativa WAV verificada A `HANDOFF.md:25` | Solo la operación indicada |
| ↳ Punto de control | ? | ● | ● | Recuperar un punto de control de un proyecto candidato A `README.md:39` · B README.md:28 | Solo la operación indicada |
| ↳ Interchange | ? | ? | ● | Extraer el original Interchange verificado de OSTFP 1.4 sin abrir una URI · B `sdk_writer.py:661` | Solo la operación indicada |
| ↳ OSTFP 1.4 | ? | ? | ● | OSTFP 1.4 → diagnóstico sin reparación automática · B `sdk_writer.py:231` | Solo la operación indicada |
| ↳ OSTFP 2.0 | ? | ? | ● | OSTFP 2.0 → seis comprobaciones orientativas por operación · B `sdk_writer.py:293` | Solo la operación indicada |
| [Diagnóstico de vínculo duplicado](../sdk/features/maturity.es.md#scope-manifest-duplicate-diagnostic) | ? | ? | ? | Consultar manifiestos rechazados sin abrir el proyecto A `HANDOFF.md:19` | Solo diagnóstico general. Duplicados sin verificar. |
| [Package C · comprobación previa](../sdk/features/maturity.es.md#scope-native-package) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Package C · informe ampliado](../sdk/features/maturity.es.md#scope-package-report) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Lectura OSTFP · C++](../sdk/features/maturity.es.md#scope-native-package-languages) | ● | ● | ● | Extraer los bytes originales de la partitura [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · A `README.md:43`<br>Extraer un WAV incluido según el manifiesto [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · A `README.md:46` · B README.md:32,35 | C++ · ZIP32 |
| [Rust · lectura OSTFP](../sdk/features/maturity.es.md#scope-rust) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Rust · compatibilidad binaria vía Package C](../sdk/features/maturity.es.md#scope-rust-package-c-binary) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Crate de Rust · ABI del compilador](../sdk/features/maturity.es.md#scope-rust-abi) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Biblioteca Rust · lector de partitura intercambiable](../sdk/features/maturity.es.md#scope-rust-score-c-abi) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [OSTF Lite](../sdk/features/maturity.es.md#scope-lite) | ? | ● | ● | Expandir Lite y revisar la conversión desde Core A `README.md:29`<br>Core u OSTFP → revisar pérdidas o rechazo antes de guardar la copia Lite · B `sdk_writer.py:454` | Revisar pérdidas al guardar |
| [Intervalos de notas Lite](../sdk/features/maturity.es.md#scope-lite-window) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Estado de complementos en OSTFP](../sdk/features/maturity.es.md#scope-plugin-state) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Comprobación previa de restauración](../sdk/features/maturity.es.md#scope-restore) | ? | ◐ | ? | Evaluar la restauración del dispositivo y el preajuste. Aplicación y reproducción sin verificar A `SDK_REPLACEMENT_AUDIT.md:23` | Aplicación física sin verificar |
| [Aplicación del estado del complemento](../sdk/features/maturity.es.md#scope-restore-host) | — | — | — | A cargo del host | Responsabilidad del host |
| [Verificación de PCM](../sdk/features/maturity.es.md#scope-pcm) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Auditoría PCM y calidad perceptiva](../sdk/features/maturity.es.md#scope-pcm-quality) | — | — | — | SDK | Fuera del contrato SDK |
| [Entrada MIDI externa](../sdk/features/maturity.es.md#scope-midi-device) | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="score"></a><a id="area-midi-editing"></a>
## Piano roll y edición MIDI

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Edición de velocidad de notas](../sdk/features/maturity.es.md#scope-tool-velocity) | ● | ● | ● | Validar propuestas de velocidad para notas seleccionadas [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` · B README.md:46 | VST3 · Solo la operación indicada |
| [División de notas](../sdk/features/maturity.es.md#scope-tool-split) | ● | ● | ● | Validar Note Split y deshacer en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` · B README.md:43 | VST3 · Solo la operación indicada |
| [Intervalos de notas en piano roll](../sdk/features/maturity.es.md#scope-piano-roll-note-read) | ◐ | ◐ | ● | Consultar clips, notas y posiciones en fotogramas [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · A `README.md:56`<br>Consultar intervalos de origen o interpretación en Core 5.4 y 6.0. Notas, MIDI, letra y fonemas requieren 6.0. · B `sdk_writer.py:207` | Consulta de rango solo en B |
| [Inserción de notas en un clip vacío](../sdk/features/maturity.es.md#scope-piano-roll-note-place) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Cambio de control (CC)](../sdk/features/maturity.es.md#scope-midi-edit-cc) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Cambio de programa (PC)](../sdk/features/maturity.es.md#scope-midi-edit-pc) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Inflexión de tono](../sdk/features/maturity.es.md#scope-midi-edit-bend) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Presión de canal](../sdk/features/maturity.es.md#scope-midi-edit-channel-pressure) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Presión polifónica](../sdk/features/maturity.es.md#scope-midi-edit-poly-pressure) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Mover, redimensionar y eliminar notas](../sdk/features/maturity.es.md#scope-piano-roll-general-edit) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Propuestas Tools de piano roll y MIDI](../sdk/features/maturity.es.md#scope-midi-tool-value-transport) | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |

<a id="area-notation"></a>
## Notación y edición

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Análisis de acordes y escalas](../sdk/features/maturity.es.md#scope-theory) | ? | ? | ? | Código fuente preliminar independiente | Sin verificar en Studio |
| [Diseño de partituras](../sdk/features/maturity.es.md#scope-layout) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Notación de una voz](../sdk/features/maturity.es.md#scope-melody) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Notación ampliada](../sdk/features/maturity.es.md#scope-notation-options) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Pentagramas, barras y silencios de piano](../sdk/features/maturity.es.md#scope-piano-staff) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Agrupación métrica](../sdk/features/maturity.es.md#scope-meter) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Silencios de varios compases](../sdk/features/maturity.es.md#scope-notation) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Sugerencias de silencios múltiples](../sdk/features/maturity.es.md#scope-rest-hints) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Edición de notas y acordes](../sdk/features/maturity.es.md#scope-chords) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Edición de frases](../sdk/features/maturity.es.md#scope-phrase) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| ↳ Copia de frase | ? | ● | ● | Crear una copia de frase con clips seleccionados A `HANDOFF.md:77` · B README.md:21 | Solo la operación indicada |
| [Cuantización rítmica](../sdk/features/maturity.es.md#scope-quantize) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Seguimiento de la reproducción](../sdk/features/maturity.es.md#scope-playback) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Seguimiento visual en DAW](../sdk/features/maturity.es.md#scope-playback-verification) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-arrangement"></a>
## Generación musical por parte

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Progresión de cuatro compases](../sdk/features/maturity.es.md#scope-gen-chords) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cadencias y variantes](../sdk/features/maturity.es.md#scope-gen-ending) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Melodía de un compás](../sdk/features/maturity.es.md#scope-gen-lead) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Bajo de fundamental y quinta](../sdk/features/maturity.es.md#scope-gen-bass) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Bombo, caja y charles](../sdk/features/maturity.es.md#scope-gen-drums) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Tres partes en un compás](../sdk/features/maturity.es.md#scope-gen-phrase) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-composition"></a>
## Arreglos de varios compases

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Frase de dos compases](../sdk/features/maturity.es.md#scope-gen-two) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cuatro compases con acordes y tres partes](../sdk/features/maturity.es.md#scope-gen-four) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cuatro compases tras la introducción](../sdk/features/maturity.es.md#scope-gen-intro) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Secciones y reparto de pistas](../sdk/features/maturity.es.md#scope-gen-layout) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Repetición y variación de motivos](../sdk/features/maturity.es.md#scope-gen-motif) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Silencios, contratiempos y duración](../sdk/features/maturity.es.md#scope-gen-gates) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cambios de compás y acordes internos](../sdk/features/maturity.es.md#scope-gen-groups) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Swing y redobles de batería](../sdk/features/maturity.es.md#scope-groove) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-regeneration"></a>
## Regeneración selectiva

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Relleno alrededor de una nota](../sdk/features/maturity.es.md#scope-gen-infill) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Melodía y bajo con notas sostenidas](../sdk/features/maturity.es.md#scope-gen-duet) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Regenerar la melodía del puente](../sdk/features/maturity.es.md#scope-gen-bridge) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Nuevo bajo para una melodía guardada](../sdk/features/maturity.es.md#scope-gen-retry) | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-generation-review"></a>
## Comparación, escucha y adopción

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Comparar y aplicar dos arreglos](../sdk/features/maturity.es.md#scope-arrangement) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Preparar la escucha de una frase](../sdk/features/maturity.es.md#scope-gen-audition) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Canción completa a partir de texto](../sdk/features/maturity.es.md#scope-gen-full-song) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Comparar una versión anterior](../sdk/features/maturity.es.md#scope-gen-recall) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Diagnósticos de candidatos](../sdk/features/maturity.es.md#scope-validation) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Aceptación de candidatos](../sdk/features/maturity.es.md#scope-adoption) | — | — | — | A cargo del host | Responsabilidad del host |
| [Conexión a IA externa y DAW](../sdk/features/maturity.es.md#scope-arrangement-verification) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Escucha del acompañamiento en DAW](../sdk/features/maturity.es.md#scope-groove-verification) | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |

<a id="studio-b"></a><a id="area-transport"></a>
## Transporte, tempo y compás

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Reproducción, parada, búsqueda y bucle (control por fotogramas)](../sdk/features/maturity.es.md#scope-transport-frame-control) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| ↳ Inicio MIDI | ? | ● | ● | Consultar el estado MIDI al iniciar una visita. Saltos arbitrarios sin verificar A `README.md:35` · B README.md:24 | Solo la operación indicada |
| [Salida de audio y restauración tras búsqueda](../sdk/features/maturity.es.md#scope-transport-device-playback) | — | — | — | A cargo del host · B README.md:50 | Consultar el estado MIDI al iniciar una visita. Saltos arbitrarios sin verificar A `README.md:35` |
| [Mapas Core de tempo y compás](../sdk/features/maturity.es.md#scope-core-tempo-meter-map) | ? | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo y compás → BPM exactos y grupos de pulsos · B `sdk_writer.py:277` | Solo mapa guardado |
| ↳ Fotograma → Tick | ? | ? | ● | Fotograma de reproducción → tick exacto de origen según la repetición · B `sdk_writer.py:123` | Solo la operación indicada |
| [Consulta de capacidades locales](../sdk/features/maturity.es.md#scope-external-session) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Rutas de escucha por carril global](../sdk/features/maturity.es.md#scope-global-lane-audition-routes) | ? | ? | ? | Ejemplo de referencia | Sin verificar en Studio |

<a id="dsp"></a><a id="area-sound"></a>
## Instrumentos y DSP

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Keys · síntesis por bloques](../sdk/features/maturity.es.md#scope-keys) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [OSTF Synth · instrumento CLAP](../sdk/features/maturity.es.md#scope-instrument-clap) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Keys · plazos en tiempo real](../sdk/features/maturity.es.md#scope-keys-deadline) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Sintetizador sinusoidal](../sdk/features/maturity.es.md#scope-sine) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [DSP en serie sin conexión](../sdk/features/maturity.es.md#scope-serial) | ? | ● | ? | Renderizar un grafo en serie a WAV sin conexión con Python A `sdk_writer.py:361` | Solo WAV sin conexión |
| [Portable DSP · ABI de C](../sdk/features/maturity.es.md#scope-native-dsp) | ? | ? | ? | Referencia · A `SDK_REPLACEMENT_AUDIT.md:65` | Procesar bloques mediante la ABI de C de Portable DSP |
| [DSP · reproducción en tiempo real](../sdk/features/maturity.es.md#scope-dsp-realtime) | × | × | × | Procesar efectos y medidores en tiempo real en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Implementación de Studio |
| [Procesamiento DSP por bloques](../sdk/features/maturity.es.md#scope-dsp) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Filtros y ecualización](../sdk/features/maturity.es.md#scope-filters) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Dinámica](../sdk/features/maturity.es.md#scope-dynamics) | ? | ◐ | ? | Comprimir sin conexión con otro WAV como detector A `HANDOFF.md:59` | Solo cadena lateral |
| [Retardo estéreo](../sdk/features/maturity.es.md#scope-delay) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Reverberación sin conexión](../sdk/features/maturity.es.md#scope-reverb) | × | × | × | Reverberación en vivo. Los planes Room y Plate del SDK usan otra ruta [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · A `SDK_REPLACEMENT_AUDIT.md:25` | Implementación de Studio |
| [Sonoridad y espectro](../sdk/features/maturity.es.md#scope-meters) | × | × | × | Procesar efectos y medidores en tiempo real en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Implementación de Studio |
| [Grabación multicanal externa](../sdk/features/maturity.es.md#scope-audio-device) | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="pitch"></a><a id="area-pitch"></a>
## Tono y edición de audio

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Procesamiento de tono sin conexión](../sdk/features/maturity.es.md#scope-pitch) | ? | ? | ● | B · Una nota → copia WAV<br>Windows x64 a 16/44.1/48 kHz. PCM idéntico y diferencia de mediana de hasta 1e-8 Hz. Sin prueba auditiva ni de interfaz. `HANDOFF.md` · `tests/sdk_pitch.py` | Requiere una nota con tono continuo · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| ↳ Cambio de tono habitual | × | × | × | Cambiar tono con AudioPitchWarp. offline-pitch-v1 sin confirmar [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` | Implementación de Studio |
| [Edición de intervalos de audio](../sdk/features/maturity.es.md#scope-audio-editing) | ? | ? | ? | B · SDK pitch | Exportar no modifica el clip original. |
| [Renderizado de deformación temporal](../sdk/features/maturity.es.md#scope-warp-render) | × | × | × | Cambiar tono con AudioPitchWarp. offline-pitch-v1 sin confirmar [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` · B AudioPitchWarp | Warp del SDK en planificación. Exportación de nota aparte. |
| [Recorte y extensión de curvas de tono](../sdk/features/maturity.es.md#scope-curve) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Escucha comparativa de tono](../sdk/features/maturity.es.md#scope-audition) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Evaluación auditiva de tono](../sdk/features/maturity.es.md#scope-audition-verification) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Recorte y movimiento de clips de audio](../sdk/features/maturity.es.md#scope-native-audio-region-edit) | ? | ? | ● | Mover región → cambiar el tick inicial en una copia · B `sdk_writer.py:61`<br>Recortar región → fijar primer fotograma y longitud en una copia · B `sdk_writer.py:63` | Solo copia. Los medios o dispositivos pueden impedirla. |
| ↳ Posición WAV | ? | ? | ● | ID de región y tick → posición en el WAV (native o fit). No confirma que suene. · B `sdk_writer.py:143` | Solo la operación indicada |
| [Selección de Comp de audio para una visita](../sdk/features/maturity.es.md#scope-audio-visit-comp-selection) | ? | ? | ● | Una repetición → elegir Comp, silencio o selección predeterminada en una copia · B `sdk_writer.py:68`<br>Revisar cambios por repetición y rutas de cadena lateral · B `sdk_writer.py:785` | Solo la operación indicada |

<a id="singing"></a><a id="studio-voice"></a><a id="area-voice"></a>
## Síntesis vocal, pronunciación y reparto

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Escucha de IPA en WAV](../sdk/features/maturity.es.md#scope-singing) | ? | ? | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 | B reproduce PCM preparado. Vista WAV sin verificar. |
| ↳ Canto MIDI | × | × | × | Sintetizar canto con Singer de Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · A `Singer.cpp:17` | Implementación de Studio · B `docs/SDK_SINGER.md` |
| ↳ Síntesis SDK | ? | ? | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Requiere fonemas temporizados y Python. Una voz por instancia. |
| [Frase japonesa a dos voces](../sdk/features/maturity.es.md#scope-singing-phrase) | ? | ? | ? | B · mixed.ostf | Dos voces por separado no verifican este ejemplo. |
| [IPA manual en cinco idiomas](../sdk/features/maturity.es.md#scope-singing-ipa-languages) | ? | ? | ? | B · mixed.ostf | Dos voces por separado no verifican este ejemplo. |
| [Pronunciación automática de la letra](../sdk/features/maturity.es.md#scope-singing-auto-pronunciation) | ? | ? | ? | B · render_voice.py | Requiere fonemas temporizados. Pronunciación automática sin verificar. |
| [Cantante y fuente de voz por parte](../sdk/features/maturity.es.md#scope-voice-binding) | ? | ? | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | Una voz por instancia. Dos voces probadas por separado. |
| [Intercambio MIDI vocal](../sdk/features/maturity.es.md#scope-vocal-midi) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Tocar sílabas IPA en C++](../sdk/features/maturity.es.md#scope-native-vowels) | ? | ? | ? | Ejemplo de referencia | Sin verificar en Studio |

<a id="area-voice-expression"></a>
## Expresión vocal y pruebas de escucha

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Transiciones de tono entre notas](../sdk/features/maturity.es.md#scope-singing-pitch) | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Vibrato según la duración vocálica](../sdk/features/maturity.es.md#scope-singing-vibrato) | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Final de vocal antes de un silencio](../sdk/features/maturity.es.md#scope-singing-release) | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Sibilantes simultáneas en un dúo](../sdk/features/maturity.es.md#scope-singing-deess) | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Inteligibilidad y naturalidad](../sdk/features/maturity.es.md#scope-singing-quality) | ? | ? | ? | B · PCM | La coincidencia PCM no determina la inteligibilidad. |

<a id="area-voice-host"></a>
## Integración vocal, reproducción y resíntesis

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Motor interno de canto en Python](../sdk/features/maturity.es.md#scope-singing-internal) | ? | ? | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 · render_voice.py | B usa el proceso externo. API interna directa sin verificar. |
| [Motores de canto externos](../sdk/features/maturity.es.md#scope-singing-host) | ? | ? | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 · `src/plugins/instruments/SdkSinger.h:94` | Se requieren Python, el proceso del SDK y sus recursos. El ZIP integrado no basta. `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94` |
| [Reproducción vocal desde OSTFP](../sdk/features/maturity.es.md#scope-voice-archive) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Reproducir un tramo guardado](../sdk/features/maturity.es.md#scope-singing-stored-range) | ? | ? | ◐ | B · OSTFPCM1 · `docs/SDK_SINGER.md` | Posición absoluta y salto. API de intervalos sin verificar. |
| [Reproducción vocal híbrida](../sdk/features/maturity.es.md#scope-hybrid) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Resíntesis vocal parcial](../sdk/features/maturity.es.md#scope-refresh-host) | ? | ? | ? | B · SDK render · `docs/SDK_SINGER.md` | Cambiar notas o tempo requiere resíntesis. Actualización parcial sin verificar. |
| [Transferencia parcial por voz](../sdk/features/maturity.es.md#scope-stem-session) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio de pistas vocales](../sdk/features/maturity.es.md#scope-vocals) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [DAW, complementos y tiempo real](../sdk/features/maturity.es.md#scope-singing-host-verification) | ? | ? | ◐ | B · VST3 → PreviewTransport → Master<br>Windows x64 y Python 3.12.16. Dos voces por separado coincidieron byte a byte. Tras restaurar VST3 y desplazar la reproducción, ambos canales coincidieron con error de hasta 1e-7 a 44.1/48/96 kHz. Sin prueba física ni de plazos. `docs/SDK_SINGER.md` · `src/app/Main.cpp:276` | Solo prueba sin conexión. Sin salida física ni plazos verificados. |

<a id="area-analysis"></a>
## Análisis de audio, voz y letras

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Ataques por cambios de nivel](../sdk/features/maturity.es.md#scope-onset-level) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Desfase de ataque por instrumento](../sdk/features/maturity.es.md#scope-onsets) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Repetición de nota y resonancia](../sdk/features/maturity.es.md#scope-onset-repeat) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Tempo por intervalos entre ataques](../sdk/features/maturity.es.md#scope-analysis-tempo) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Altura y periodicidad de una nota](../sdk/features/maturity.es.md#scope-analysis-tone) | × | × | ◐ | Analizar el tono con el detector de Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · A `AudioPitchAnalysis.h:10` · B `SdkPitch.cpp:28` | B mide una nota sostenida para exportar. |
| [Capa de revisión de propuestas](../sdk/features/maturity.es.md#scope-analysis-guide) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Análisis continuo por bloques](../sdk/features/maturity.es.md#scope-analysis-blocks) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Transcripción de voz hablada en WAV](../sdk/features/maturity.es.md#scope-speech-text) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Localizar palabras en la grabación](../sdk/features/maturity.es.md#scope-speech-words) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Extraer la letra del canto](../sdk/features/maturity.es.md#scope-singing-transcription) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Sincronizar una letra existente](../sdk/features/maturity.es.md#scope-lyrics-align) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Exportar texto sincronizado a LRC](../sdk/features/maturity.es.md#scope-lyrics-lrc) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Solicitudes externas de análisis](../sdk/features/maturity.es.md#scope-analysis-external) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |

<a id="area-noise"></a>
## Detección y reducción de ruido

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Picos espectrales y zumbido](../sdk/features/maturity.es.md#scope-spectrum-check) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Potencia por banda frente al ruido de sala](../sdk/features/maturity.es.md#scope-noise-profile) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Sonoridad antes y después de la limpieza](../sdk/features/maturity.es.md#scope-loudness-check) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Correlación estéreo y compatibilidad mono](../sdk/features/maturity.es.md#scope-stereo-check) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Errores de tono con ruido blanco](../sdk/features/maturity.es.md#scope-white-noise-pitch) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Corrección de tono estimado con ruido correlacionado](../sdk/features/maturity.es.md#scope-correlated-noise-pitch) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Reducción automática de ruido con salida de audio](../sdk/features/maturity.es.md#scope-noise-reduction) | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |

<a id="separation"></a><a id="area-separation"></a>
## Separación de fuentes y exportación WAV

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Sonidos sostenidos y ataques (HPSS)](../sdk/features/maturity.es.md#scope-hpss) | ? | ? | ? | Referencia · A `SDK_REPLACEMENT_AUDIT.md:28` | Separar componentes armónicos y percusivos con HPSS |
| [Extracción por altura y señal residual](../sdk/features/maturity.es.md#scope-guided) | ? | ? | ? | Referencia · A `LocalStemAnalysis.h:8` | Extraer un tono guiado con pitch-comb |
| [Ajuste de la guía de extracción](../sdk/features/maturity.es.md#scope-guide-refine) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Exportación de estimaciones a WAV](../sdk/features/maturity.es.md#scope-separation-wav) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Separación con canales independientes](../sdk/features/maturity.es.md#scope-planar) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Separación por bloques y reapertura](../sdk/features/maturity.es.md#scope-separation-host) | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Separación por instrumento](../sdk/features/maturity.es.md#scope-stems) | × | × | × | Separar instrumentos con StemSeparator de Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · A `StemSeparator.cpp:6` | HPSS separa componentes, no instrumentos. |

<a id="tools"></a><a id="area-tools"></a>
## Detección y negociación de Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Negociación Tools · TypeScript / JS](../sdk/features/maturity.es.md#scope-negotiation) | ● | ● | ● | main README.md:18 · A README.md:61 · B README.md:47 · negotiateDraftTool | VST3 · Solo la operación indicada |
| [Negociación Tools · Python](../sdk/features/maturity.es.md#scope-python-tools) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Detección y carga de complementos](../sdk/features/maturity.es.md#scope-tools-runtime) | ● | ● | ● | Descubrir herramientas VST3 y solicitar propuestas de edición [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | VST3 · Solo la operación indicada |
| [Autorización de cambios de Tools](../sdk/features/maturity.es.md#scope-tools-approval) | — | — | — | A cargo del host | Validar propuestas de velocidad para notas seleccionadas [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` |
| [Detección e inicio de Tools](../sdk/features/maturity.es.md#scope-tool-start) | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="area-score-tools"></a>
## Edición y guardado con Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Adición de escalas](../sdk/features/maturity.es.md#scope-tool-scale) | ● | ● | ● | Proponer una escala para un compás. Studio gestiona sustitución y borrado [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · A `README.md:63` · B README.md:49 | VST3 · Solo la operación indicada |
| [Aplicación, guardado y deshacer](../sdk/features/maturity.es.md#scope-tool-save) | ◐ | ◐ | ◐ | Validar Note Split y deshacer en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` | Solo deshacer Note Split. Guardado general sin verificar. |
| [Escucha MIDI y selección de toma](../sdk/features/maturity.es.md#scope-tool-take) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| ↳ Tomas guardadas | ? | ● | ● | Revisar tomas y clips elegidos A `README.md:31` · B README.md:20 | Solo la operación indicada |

<a id="area-project-sync"></a>
## Sincronización del proyecto con Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Project Sync · avisos de cambios](../sdk/features/maturity.es.md#scope-sync-view) | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Permisos y actualización en segundo plano](../sdk/features/maturity.es.md#scope-sync-grants) | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Deshacer y avisos tardíos](../sdk/features/maturity.es.md#scope-sync-undo) | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Reapertura y conflictos al guardar](../sdk/features/maturity.es.md#scope-sync-save) | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Pruebas en DAW independientes](../sdk/features/maturity.es.md#scope-sync-daw) | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |

<a id="area-plugin-control"></a>
## Control de complementos desde Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Lectura de parámetros](../sdk/features/maturity.es.md#scope-param-list) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Cambios de parámetros en vivo](../sdk/features/maturity.es.md#scope-param-write) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Avisos de cambios de parámetros](../sdk/features/maturity.es.md#scope-param-notify) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Automatización por bloque](../sdk/features/maturity.es.md#scope-param-block) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Edición de puntos guardados](../sdk/features/maturity.es.md#scope-param-points) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Control de varias instancias](../sdk/features/maturity.es.md#scope-param-pair) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Guardado y restauración del estado](../sdk/features/maturity.es.md#scope-param-state) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Cambios por lotes en Global Mix](../sdk/features/maturity.es.md#scope-param-mix) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Consulta y orden de efectos](../sdk/features/maturity.es.md#scope-chain-order) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Inserción de efectos](../sdk/features/maturity.es.md#scope-chain-add) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Eliminación de efectos](../sdk/features/maturity.es.md#scope-chain-remove) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Sustitución y recuperación](../sdk/features/maturity.es.md#scope-chain-replace) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Control desde aplicaciones externas](../sdk/features/maturity.es.md#scope-tools-client) | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |

<a id="area-plugin-formats"></a>
## Compatibilidad por formato de complemento

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Anfitrión VST3](../sdk/features/maturity.es.md#scope-hosts) | ◐ | ◐ | ◐ | Descubrir herramientas VST3 y solicitar propuestas de edición [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Solo recepción de propuestas. |
| [Anfitrión CLAP](../sdk/features/maturity.es.md#scope-clap) | ? | ? | ? | Referencia · A `SdkToolProposals.cpp:23` | Recibir propuestas por CLAP o AUv3 |
| [Anfitrión AUv3](../sdk/features/maturity.es.md#scope-au) | ? | ? | ? | Referencia · A `SdkToolProposals.cpp:23` | Recibir propuestas por CLAP o AUv3 |
| [Anfitrión AUv2](../sdk/features/maturity.es.md#scope-auv2) | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Adaptador AAX](../sdk/features/maturity.es.md#scope-aax) | — | — | — | SDK | Fuera del contrato SDK |

<a id="area-network"></a>
## Colaboración en red

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|---|---|
| [Transferencia por rangos](../sdk/features/maturity.es.md#scope-exchange-ranges) | ? | ● | ● | Intercambiar elementos mediante archivos, sin transporte de red A `README.md:25`<br>Intercambio → cotejar respuestas con la solicitud verificada y reconstruir un archivo por rangos · B `sdk_writer.py:605` | Intercambio por archivos. Red sin verificar. |
| [Propuestas y conflictos](../sdk/features/maturity.es.md#scope-exchange-review) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Recuperar el resultado tras un corte](../sdk/features/maturity.es.md#scope-network-recovery) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Historial de Distributed Session 0.7](../sdk/features/maturity.es.md#scope-session-history) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Lectura de Distributed Session 0.8](../sdk/features/maturity.es.md#scope-session-read) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Acceso de participantes](../sdk/features/maturity.es.md#scope-network-access) | — | — | — | A cargo del host | Responsabilidad del host |
| [Colaboración entre dos equipos](../sdk/features/maturity.es.md#scope-network-devices) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Reproducción sincronizada](../sdk/features/maturity.es.md#scope-network-playback) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Reanudar una edición con TLS mutuo](../sdk/features/maturity.es.md#scope-network-mtls) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Recuperación automática por HTTPS](../sdk/features/maturity.es.md#scope-network-delivery) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Anfitrión y remitente independientes](../sdk/features/maturity.es.md#scope-network-standalone) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Consultar el progreso](../sdk/features/maturity.es.md#scope-network-status) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Suspender y reanudar el acceso](../sdk/features/maturity.es.md#scope-network-suspend) | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
