# Integración del SDK en OSTF Studio

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[Catálogo del SDK](../sdk/features/README.es.md#integration)

21-12-2026 · Informe de aplicación basado en código y pruebas existentes. No define requisitos de conformidad ni de publicación de OSTF. Texto con asistencia automática.

| Studio | SDK conectado | Parcial | Propio de Studio | Sin confirmar |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| Desarrollo local | 22 | 3 | 5 | 4 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- Desarrollo local · `codex/sdk-1-compatibility` · `87b637c83ce4f78d70f940496534361d1e202200` · SDK [1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/3c0c143b745afa5e3158a67bd0100c90a3409611)
- 2026-12-26 · [Studio / Pitch](#pitch) · `codex/sdk-1-1-28` · SDK 1.1.28 + `codex/studio-singer-128`

Las columnas comparan las mismas 34 operaciones. Los enlaces públicos corresponden a main. Los archivos y líneas locales identifican una revisión sin publicar. No implican disponibilidad en paquetes.

## Criterios de evaluación

- **SDK conectado**　La aplicación usa el SDK o el contrato común de Tools en esta operación.
- **Parcial**　Solo se conecta la etapa indicada. Verifica por separado el resto.
- **Propio de Studio**　Studio dispone de una implementación propia. La similitud no acredita una llamada al SDK.
- **Sin confirmar**　Falta evidencia directa. No se descarta compatibilidad.

Hay pruebas previas en Windows x64 de WAV con cadena lateral y copias MusicXML. No se repitieron pruebas de aplicación o hardware. Registra compilación, SDK, sistema, entrada, acción y resultado observado.

[OSTFP](#ostfp) · [MIDI y partituras](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [Edición de tono](#pitch) · [HPSS / pitch-comb](#separation) · [Canto](#singing) · [OSTF Tools](#tools)

<a id="ostfp"></a>
## OSTFP

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Abrir partitura o paquete y consultar versiones y resumen | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| Extraer los bytes originales de la partitura | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| Extraer un WAV incluido según el manifiesto | SDK conectado | SDK conectado | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| Verificar un recurso local elegido sin acceder a su URI | Sin confirmar | SDK conectado | DEV `README.md:5` |
| Consultar manifiestos rechazados sin abrir el proyecto | Sin confirmar | SDK conectado | DEV `HANDOFF.md:13` |
| Guardar una alternativa WAV verificada | Sin confirmar | SDK conectado | DEV `HANDOFF.md:19` |
| Evaluar la restauración del dispositivo y el preajuste. Aplicación y reproducción sin verificar | Sin confirmar | Parcial | DEV `SDK_REPLACEMENT_AUDIT.md:10` |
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
| Crear una copia de frase con clips seleccionados | Sin confirmar | SDK conectado | DEV `HANDOFF.md:71` |

<a id="musicxml"></a>
## MusicXML

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Importar notación con el lector de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L13) · DEV `MusicXmlImport.cpp:13` |
| Preparar el tempo inicial en una copia de Core 6.0 | Sin confirmar | SDK conectado | DEV `sdk_writer.py:703` |
| Preparar repeticiones con un mapa de compases en Core 6.0 u OSTFP 2.0 | Sin confirmar | SDK conectado | DEV `HANDOFF.md:83` |

<a id="dsp"></a>
## Portable DSP

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Renderizar un grafo en serie a WAV sin conexión con Python | Sin confirmar | SDK conectado | DEV `sdk_writer.py:361` |
| Comprimir sin conexión con otro WAV como detector | Sin confirmar | SDK conectado | DEV `HANDOFF.md:53` |
| Procesar efectos y medidores en tiempo real en Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| Reverberación en vivo. Los planes Room y Plate del SDK usan otra ruta | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:12` |
| Procesar bloques mediante la ABI de C de Portable DSP | Sin confirmar | Sin confirmar | Referencia · DEV `SDK_REPLACEMENT_AUDIT.md:52` |

<a id="pitch"></a>
## Edición de tono

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| AudioPitchWarp en reproducción y SDK al exportar una nota | Propio de Studio | Parcial | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` · `SdkPitch.cpp` |
| Guía de Studio y ejemplo C++ del SDK al exportar una nota | Propio de Studio | Parcial | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` · `SdkPitch.cpp` |

2026-12-26 · `codex/sdk-1-1-28` · Clic derecho en una nota para guardar el intervalo original por separado. WAV PCM16 mono, 16–48 kHz, unos 50 ms a 2 s, voz continua de 80–1000 Hz, ±600 cents. En Windows coincidieron la mediana y el PCM exacto en tres casos. Sin verificar interfaz, escucha ni macOS.

`ostf_pitch_probe --sdk-note` · [C++](../sdk/portable-dsp/examples/mono_pitch.hpp) · [Python / PCM](../sdk/portable-dsp/examples/check_studio_pitch.py)

<a id="separation"></a>
## HPSS / pitch-comb

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Separar instrumentos con StemSeparator de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| Separar componentes armónicos y percusivos con HPSS | Sin confirmar | Sin confirmar | Referencia · DEV `SDK_REPLACEMENT_AUDIT.md:15` |
| Extraer un tono guiado con pitch-comb | Sin confirmar | Sin confirmar | Referencia · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## Canto

| Operación | main | Desarrollo local | Evidencia |
|---|---|---|---|
| Sintetizar canto con Singer de Studio | Propio de Studio | Propio de Studio | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| Invocar el proceso IPA sin conexión del SDK desde Formant Singer | Sin confirmar | SDK conectado | DEV `SdkSinger.h` · `singing_tests.cpp --sdk-voice` · [check_studio.py](../examples/sdk/offline-singing/clap/check_studio.py) |

2026-12-26 · DEV · Windows x64, CPython 3.12.16. Dos voces idénticas al SDK. Studio cargó Formant Singer VST3, restauró el estado y reprodujo cada voz desde otra posición y desde el inicio. Error máximo de 1e-7 en ambos canales a 44,1/48/96 kHz. Sin prueba de interfaz, dispositivo ni síntesis en vivo. El canto MIDI sigue siendo propio.

- Studio `codex/sdk-1-1-28` · `918f4211ac23f4d252060d13301989319d54a456` · SDK 1.1.28 `79bc4952583accfb0d1d65a9db8c9f11f8637ecc` + `codex/studio-singer-128`
- `python -I -B -X utf8 examples/sdk/offline-singing/clap/check_studio.py --processor <ostf_singing_tests> --studio <Studio> --singer <Singer.vst3>`
- [launch_studio.py](../examples/sdk/offline-singing/clap/launch_studio.py) · `python -I -B -X utf8 examples/sdk/offline-singing/clap/launch_studio.py --studio <Studio>` · **SDK render...** → **SDK voice ready** → **Play**
- `mixed.ostf` · `voice.lead / extended` + `voice.lower / compact-wide` · `OSTFPCM1` · 48 kHz · start 21000 · 231480 frames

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
