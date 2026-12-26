# Integración del SDK en OSTF Studio

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[Compatibilidad del SDK](../sdk/features/compatibility.es.md#integration)

26-12-2026 · Informe de aplicación basado en código y pruebas existentes. No define requisitos de conformidad ni de publicación de OSTF. Texto con asistencia automática.

## Acciones de Studio y resultados del SDK

A y B son ramas locales distintas con SDK 1.1.28. Solo main es público aquí. Las 34 operaciones comparan main y A. B se solapa con A y se presenta aparte. Se excluyen cambios sin confirmar.

```mermaid
flowchart LR
    I0["main + A · Abrir OSTFP"] --> S0["SDK C++"] --> R0["Extraer partitura y WAV"]
    I1["main + A · Propuesta VST3"] --> S1["OSTF Tools"] --> R1["Verificar selección"]
    I2["A · MusicXML"] --> S2["SDK Python"] --> R2["Tempo y repeticiones en copia"]
    I3["B · Región de audio"] --> S3["SDK Python"] --> R3["Mover o recortar copia"]
    I4["B · Formant Singer"] --> S4["SDK render"] --> R4["VST3 → Master"]
    I5["B · SDK pitch"] --> S5["render_offline_pitch"] --> R5["WAV"]
```

[Conversión de archivos](#studio-files) · [B · Voz SDK y corrección de tono](#studio-voice) · [↓ B · Línea de tiempo y copias del proyecto](#studio-b)

## main público y desarrollo A

| Studio | SDK conectado | Parcial | Propio de Studio | Sin confirmar |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| A · Desarrollo local | 21 | 1 | 7 | 5 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · Desarrollo local · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)

Las columnas comparan las mismas 34 operaciones. Los enlaces públicos corresponden a main. Los archivos y líneas locales identifican una revisión sin publicar. No implican disponibilidad en paquetes.

A también muestra tempo y compás al revisar OSTFP 2.0. El registro de Windows x64 incluye 16 CTests, 90.125 BPM y 5/8 agrupado. Queda fuera de las 34 filas. · DEV `src/ui/sdk_writer.py:1791` · `HANDOFF.md:3`

## Criterios de evaluación

- **SDK conectado**　La aplicación usa el SDK o el contrato común de Tools en esta operación.
- **Parcial**　Solo se conecta la etapa indicada. Verifica por separado el resto.
- **Propio de Studio**　Studio dispone de una implementación propia. La similitud no acredita una llamada al SDK.
- **Sin confirmar**　Falta evidencia directa. No se descarta compatibilidad.

Hay pruebas previas en Windows x64 de WAV con cadena lateral y copias MusicXML. No se repitieron pruebas de aplicación o hardware. Registra compilación, SDK, sistema, entrada, acción y resultado observado.

[OSTFP](#ostfp) · [MIDI y partituras](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [Edición de tono](#pitch) · [HPSS / pitch-comb](#separation) · [Canto](#singing) · [OSTF Tools](#tools)

<a id="studio-files"></a>
## Conversión de archivos

Estas comprobaciones quedan fuera de las 34 operaciones. Propia indica código de Studio. ? indica una ruta sin verificar. Los límites observados no demuestran imposibilidad técnica.

| Formato | main | A | B | Alcance del SDK y evidencia |
|---|---|---|---|---|
| SVP | Exportación propia | Exportación propia | Exportación propia | Voz principal, coro o ambos. Lectura sin verificar. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MainComponent.cpp#L1587) · [SDK](../sdk/features/conversion.es.md#svp) |
| VSQX | ? | Exportación propia | ? | A exporta con SynthVExport.cpp. Lectura sin verificar. A · `MainComponent.cpp:1651` · [SDK](../sdk/features/conversion.es.md#vsqx) |
| USTX | ? | Exportación propia | ? | A ofrece la misma selección vocal. Lectura sin verificar. A · `MainComponent.cpp:1652` · [SDK](../sdk/features/conversion.es.md#ustx) |
| VPR | ? | ? | ? | Hay conversión en el SDK. No se identificó entrada ni salida en Studio. [SDK](../sdk/features/conversion.es.md#vpr) |
| DAWproject | Entrada y salida propias | Entrada y salida propias | Entrada y salida propias | Studio incluye WAV incrustado. La CLI del SDK comprueba notas y velocidad en 1–8 pistas. No se verificó la conservación del audio. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.es.md#dawproject) |
| PDF → MXL | Reconocimiento local | Reconocimiento local | Reconocimiento local | Studio requiere Audiveris y un único MXL. El ejemplo del SDK parte de resultados revisados. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.es.md#recognition) |
| → PDF | Exportación propia | Exportación propia | Exportación propia | Studio imprime guías y partes. El SDK cubre una voz en clave de sol, A4, 3/4 o 4/4 y hasta 64 compases. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/ScoreView.cpp#L433) · [SDK](../sdk/features/conversion.es.md#pdf-export) |

La CLI vocal usa Python y LibreSVIP 2.9.3 para cotejar tono, intervalos y letra en cuatro formatos. No se encontró una llamada desde Studio. El intercambio no sintetiza voz.

<a id="studio-voice"></a>
## B · Voz SDK y corrección de tono

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)

● B conecta el SDK en estos procesos sin conexión. El canto MIDI, el análisis general y AudioPitchWarp siguen en Studio.

**Formant Singer VST3 → SDK render → OSTFPCM1 → PreviewTransport → Master**

Seleccione una partitura con fonemas temporizados y una voz por instancia, extended o compact-wide. La reproducción usa tiempo absoluto. Vuelva a sintetizar al editar notas o tempo.

- Se requieren Python, el proceso del SDK y sus recursos. El ZIP integrado no basta. `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94`
- Windows x64 y Python 3.12.16. Dos voces por separado coincidieron byte a byte. Tras restaurar VST3 y desplazar la reproducción, ambos canales coincidieron con error de hasta 1e-7 a 44.1/48/96 kHz. Sin prueba física ni de plazos. `docs/SDK_SINGER.md` · `src/app/Main.cpp:276`

**SDK pitch / Export source note → measure_mono_note → render_offline_pitch → WAV**

Pulse con el botón derecho sobre una nota sostenida. Se mide su contorno y se exporta una copia con desplazamiento fijo. No afina la toma completa.

- Requiere una nota con tono continuo · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34`
- Windows x64 a 16/44.1/48 kHz. PCM idéntico y diferencia de mediana de hasta 1e-8 Hz. Sin prueba auditiva ni de interfaz. `HANDOFF.md` · `tests/sdk_pitch.py`

<a id="ostfp"></a>
## OSTFP

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Abrir partitura o paquete y consultar versiones y resumen | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| Extraer los bytes originales de la partitura | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| Extraer un WAV incluido según el manifiesto | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| Verificar un recurso local elegido sin acceder a su URI | Sin confirmar | SDK conectado | DEV `README.md:5` |
| Consultar manifiestos rechazados sin abrir el proyecto | Sin confirmar | SDK conectado | DEV `HANDOFF.md:19` |
| Guardar una alternativa WAV verificada | Sin confirmar | SDK conectado | DEV `HANDOFF.md:25` |
| Evaluar la restauración del dispositivo y el preajuste. Aplicación y reproducción sin verificar | Sin confirmar | Parcial | DEV `SDK_REPLACEMENT_AUDIT.md:23` |
| Recuperar un punto de control de un proyecto candidato | Sin confirmar | SDK conectado | DEV `README.md:39` |
| Intercambiar elementos mediante archivos, sin transporte de red | Sin confirmar | SDK conectado | DEV `README.md:25` |

<a id="score"></a>
## MIDI y partituras

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Consultar clips, notas y posiciones en fotogramas | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · DEV `README.md:56` |
| Expandir Lite y revisar la conversión desde Core | Sin confirmar | SDK conectado | DEV `README.md:29` |
| Consultar el estado MIDI al iniciar una visita. Saltos arbitrarios sin verificar | Sin confirmar | SDK conectado | DEV `README.md:35` |
| Revisar tomas y clips elegidos | Sin confirmar | SDK conectado | DEV `README.md:31` |
| Crear una copia de frase con clips seleccionados | Sin confirmar | SDK conectado | DEV `HANDOFF.md:77` |

<a id="musicxml"></a>
## MusicXML

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Importar notación con el lector de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L291) · DEV `MusicXmlImport.cpp:291` |
| Preparar el tempo inicial en una copia de Core 6.0 | Sin confirmar | SDK conectado | DEV `sdk_writer.py:703` |
| Preparar repeticiones con un mapa de compases en Core 6.0 u OSTFP 2.0 | Sin confirmar | SDK conectado | DEV `HANDOFF.md:89` |

<a id="dsp"></a>
## Portable DSP

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Renderizar un grafo en serie a WAV sin conexión con Python | Sin confirmar | SDK conectado | DEV `sdk_writer.py:361` |
| Comprimir sin conexión con otro WAV como detector | Sin confirmar | SDK conectado | DEV `HANDOFF.md:59` |
| Procesar efectos y medidores en tiempo real en Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| Reverberación en vivo. Los planes Room y Plate del SDK usan otra ruta | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:25` |
| Procesar bloques mediante la ABI de C de Portable DSP | Sin confirmar | Sin confirmar | Referencia · DEV `SDK_REPLACEMENT_AUDIT.md:65` |

<a id="pitch"></a>
## Edición de tono

**main / A** · [→ B · Voz sin conexión y exportación de una nota](#studio-voice)

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Cambiar tono con AudioPitchWarp. offline-pitch-v1 sin confirmar | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` |
| Analizar el tono con el detector de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` |

<a id="separation"></a>
## HPSS / pitch-comb

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Separar instrumentos con StemSeparator de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| Separar componentes armónicos y percusivos con HPSS | Sin confirmar | Sin confirmar | Referencia · DEV `SDK_REPLACEMENT_AUDIT.md:28` |
| Extraer un tono guiado con pitch-comb | Sin confirmar | Sin confirmar | Referencia · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## Canto

**main / A** · [→ B · Voz sin conexión y exportación de una nota](#studio-voice)

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Sintetizar canto con Singer de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| Invocar el ejemplo IPA o un proceso externo de canto del SDK | Sin confirmar | Sin confirmar | Referencia · DEV `SDK_REPLACEMENT_AUDIT.md:38` |

<a id="tools"></a>
## OSTF Tools

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Descubrir herramientas VST3 y solicitar propuestas de edición | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · DEV `README.md:62` |
| Validar propuestas de velocidad para notas seleccionadas | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · DEV `README.md:60` |
| Validar Note Split y deshacer en Studio | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · DEV `README.md:57` |
| Proponer una escala para un compás. Studio gestiona sustitución y borrado | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · DEV `README.md:63` |
| Recibir propuestas por CLAP o AUv3 | Sin confirmar | Sin confirmar | Referencia · DEV `SdkToolProposals.cpp:23` |

DEV · `third_party/ostf-sdk/README.md` · `docs/SDK_REPLACEMENT_AUDIT.md` · `HANDOFF.md` · `src/ui/sdk_writer.py`

<a id="studio-b"></a>
## B · Línea de tiempo y copias del proyecto

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28

Cada fila indica una llamada en B. Studio controla reproducción en vivo, grabación y deshacer. Los medios incompatibles o las dependencias de dispositivos pueden impedir la copia.

| Acción → resultado | Origen | SDK / Studio |
|---|---|---|
| Tempo y compás → BPM exactos y grupos de pulsos | `sdk_writer.py:277` | `read_core_tempo_meter_map` |
| Consultar intervalos de origen o interpretación en Core 5.4 y 6.0. Notas, MIDI, letra y fonemas requieren 6.0. | `sdk_writer.py:207` | `read_core_note_window` |
| Fotograma de reproducción → tick exacto de origen según la repetición | `sdk_writer.py:123` | `inspect_plan_source_ticks` |
| ID de región y tick → posición en el WAV (native o fit). No confirma que suene. | `sdk_writer.py:143` | `inspect_native_audio_region_frames` |
| Verificar archivo local → comparar los bytes elegidos. Sin hash no se confirma la identidad. | `SdkScoreOverview.cpp:659` | `inspectSuppliedCoreResource` |
| Extraer el original Interchange verificado de OSTFP 1.4 sin abrir una URI | `sdk_writer.py:661` | `extract_ostfp_interchange_original` |
| OSTFP 1.4 → diagnóstico sin reparación automática | `sdk_writer.py:231` | `validate_ostfp` |
| OSTFP 2.0 → seis comprobaciones orientativas por operación | `sdk_writer.py:293` | `preflight_edition_ostfp` |
| Intercambio → cotejar respuestas con la solicitud verificada y reconstruir un archivo por rangos | `sdk_writer.py:605` | `inspect_efficient_blob_request` |
| Core u OSTFP → revisar pérdidas o rechazo antes de guardar la copia Lite | `sdk_writer.py:454` | `convert_core_to_lite_result` |
| Revisar cambios por repetición y rutas de cadena lateral | `sdk_writer.py:785` | `inspect_audio_visit_override_diagnostics` |
| Una repetición → elegir Comp, silencio o selección predeterminada en una copia | `sdk_writer.py:68` | `stage_ostfp_audio_visit_comp_selection` |
| Mover región → cambiar el tick inicial en una copia | `sdk_writer.py:61` | `stage_ostfp_native_audio_region_move` |
| Recortar región → fijar primer fotograma y longitud en una copia | `sdk_writer.py:63` | `stage_ostfp_native_audio_region_crop` |

Fuentes de B en src/ui. HANDOFF.md documenta 11 CTests en Windows x64 y comprobaciones de escritura, MIDI y Lite por separado. No cubren todos los diálogos ni la reproducción física. No se recompiló ni probó Studio de nuevo.

`tests/sdk_midi_entry.py` · `tests/sdk_project_history.py` · `tests/sdk_exchange.py` · `tests/sdk_lite.py`
