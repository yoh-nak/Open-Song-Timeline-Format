# Tablas de compatibilidad del SDK

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← Catálogo de funciones y compatibilidad del SDK](README.es.md) · Texto con asistencia automática.

<a id="capabilities"></a>
**[Madurez por función](maturity.es.md) · [Estado de integración](maturity.es.md#integration)**

<a id="dsp"></a>
## Catálogo de DSP y efectos

Bloque procesa un flujo por partes. Comprueba los plazos de tiempo real en el anfitrión. Archivo indica un ejemplo sin conexión. M indica mono, S estéreo y N los canales configurados de esa ruta.

| Procesador | Canales | Ruta | Resultado y límite |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.es.md#portable_dsp_c_process_gain) | Float32 × N | Bloque | Modifica muestras directamente. La ganancia fija no recorta por sí sola. |
| [Gain ramp / Delay](../abi/README.es.md#portable_dsp_c_delay_create) | N | Bloque | Suaviza volumen o retrasa fotogramas fijos. Conserva el historial. |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#es) | S | Archivo | Alterna ecos entre izquierda y derecha y ajusta la mezcla y la realimentación. [Estado](effects.es.md#delay) |
| [LPF / Biquad / FIR](../abi/README.es.md#portable_dsp_c_biquad_create) | N | Bloque | Moldea el timbre. Prepara coeficientes de estante, rechazo o paso de banda. |
| [Compressor](../abi/README.es.md#portable_dsp_c_compressor_process_sidechain) | N + M/S | Bloque | Ganancia vinculada. El bombo externo puede atenuar el bajo. |
| [Limiter](../abi/README.es.md#portable_dsp_c_sample_peak_limiter_drain) | N | Bloque | Limita picos de muestra. Compensa la anticipación y recupera la cola. |
| [Sine](../abi/README.es.md#portable_dsp_c_sine_voice_pool_render) | N | Bloque | Genera notas o acordes hasta el límite de voces. |
| [Pitch](../abi/README.es.md#portable_dsp_c_pitch_render) | M | Archivo | PCM16, 16–48 kHz, hasta 2 s. Indica segmentos sonoros y mediciones. |
| [Room / Hall / Plate / Reverse](../abi/README.es.md#portable_dsp_c_reverb_inspect) | M/S → S | Archivo | Reverberación a 48 kHz. Consulta la cola y aporta una señal de control para atenuarla. |
| [Overdrive / Fuzz](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | M/S | Archivo | Compara distorsiones en PCM16/24 de 16–96 kHz. |
| [Dynamic EQ](../portable-dsp/README.md#dynamic-eq-for-one-band) · [3-band](../portable-dsp/README.md#three-band-compressor) | M/S | Archivo | Ajusta una banda o comprime tres. Separa los cruces al menos 200 Hz en el segundo caso. |
| [Chorus](../portable-dsp/README.md#stereo-chorus) · [Flanger](../portable-dsp/README.md#stereo-flanger) · [Phaser](../portable-dsp/README.md#stereo-phaser) | S | Archivo | Compara la modulación estéreo y verifica aparte la mezcla mono. |
| [Imager](../portable-dsp/README.md#stereo-imager) · [Ducker](../portable-dsp/README.md#sidechain-ducker) | S / M,S | Archivo | Ajusta la anchura o atenúa la base. Para atenuar, iguala duración y frecuencia de muestreo. |

<a id="formats"></a>
## Compatibilidad de formatos

Lectura y escritura operan sobre los datos. Importar y exportar conectan flujos de trabajo. Solo se cubren las rutas indicadas.

| Formato | Leer | Escribir | Importar | Exportar | Conversión y límites |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | Partitura | Cambios acotados | Lite | Lite | Comprueba la recuperación al expandir Lite. |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | Partitura y recursos | OSTFP | Guarda con el SDK. La comprobación de C solo informa. |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | Acordes, melodía y secciones. Revisa las omisiones al reducir Core. |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Eventos Core / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#es) | [.mid¹](../../examples/sdk/singing/import-smf.md#es) | ¹ Ejemplo vocal en Python. Voces monofónicas, ataque y liberación, tempo, compás y running status. Canal compartido opcional. Separe un tick las notas de igual altura entre voces. Sin fonética ni timbre. El MIDI solo produce un clip por voz. Con el informe de exportación se recuperan clips sin solapamiento. [Estado](singing.es.md#midi) |
| [SVP · Synthesizer V](conversion.es.md#svp) | Notas y letra | Notas y letra | → Core | Core → SVP | Vista previa de CLI Python con LibreSVIP 2.9.3. Se cotejaron altura, tiempos y letra en 3 pistas y 24 notas, incluidas 12 conversiones directas entre cuatro formatos. |
| [VSQ / UST · Formatos anteriores](../../examples/sdk/vocal-cli.md#guide.es) | VSQ / UST | VSQ / UST | → Core | Core → VSQ / UST | Vista previa CLI Python, kana Shift_JIS. VSQ 3 pistas/24 notas, UST 1 pista/8 notas. Se probaron las 30 direcciones entre seis formatos con una voz. |
| [VSQX · VOCALOID](conversion.es.md#vsqx) | Notas y letra | Notas y letra | → Core | Core → VSQX | Vista previa de CLI Python con LibreSVIP 2.9.3. Se cotejaron altura, tiempos y letra en 3 pistas y 24 notas, incluidas 12 conversiones directas entre cuatro formatos. Idioma 0. |
| [VPR · VOCALOID](conversion.es.md#vpr) | Notas y letra | Notas y letra | → Core | Core → VPR | Vista previa de CLI Python con LibreSVIP 2.9.3. Se cotejaron altura, tiempos y letra en 3 pistas y 24 notas, incluidas 12 conversiones directas entre cuatro formatos. Se regeneran nombres vacíos. |
| [USTX · OpenUtau](conversion.es.md#ustx) | Notas y letra | Notas y letra | → Core | Core → USTX | Vista previa de CLI Python con LibreSVIP 2.9.3. Se cotejaron altura, tiempos y letra en 3 pistas y 24 notas, incluidas 12 conversiones directas entre cuatro formatos. |
| [DAWproject 1.0](conversion.es.md#dawproject) | Notas y velocidad | Notas y velocidad | → Core | Core → DAWproject | Vista previa CLI Python. Tempo fijo, 4/4, un clip completo por pista, canal 0. Sin audio, dispositivos ni automatización. |
| [MusicXML 4.0 · Importación parcial](conversion.es.md#musicxml-import) | .musicxml | — | Core / OSTFP | — | Estable · Entrada sin comprimir. Tempo inicial a Core o una repetición finita con mapa de compases a Core u OSTFP. |
| [MusicXML 4.0 · Python CLI](conversion.es.md#musicxml-io) | .musicxml / .mxl | .musicxml / .mxl | → Core | Core → MusicXML | Vista previa · XML / MXL · CLI Python, 1–8 partes alineadas de 1–2 voces. Verifica notas, ligaduras, silencios, acordes de hasta ocho notas y dos estrofas. |
| [Reconocimiento · PDF / PNG → OSTF](conversion.es.md#recognition) | PDF / PNG | — | → Core | — | Experimental · Solo casos PDF/PNG revisados. Se cotejan identificadores, alturas y tiempos al releer el candidato Core antes de aceptar la aprobación. |
| [Exportar partitura · OSTF → PDF](conversion.es.md#pdf-export) | Core | PDF | — | Core → PDF | Vista previa · CLI Python, Windows, ReportLab 4.4.9. Una voz en clave de sol, 3/4 o 4/4, 1–64 compases. Paginación y dos casos de reconocimiento verificados. Sin acordes ni grupos irregulares. |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | Ejemplo sin conexión. Comprueba frecuencia y canales por efecto. |

<a id="hosts"></a>
## Compatibilidad de anfitriones y complementos

Solo pruebas de referencia. Recuperar estado no demuestra navegación de preajustes, intercambio entre formatos ni compatibilidad universal.

| Formato | Detectar | Cargar | Leer parámetros | Cambiar | Ajustes y estado | Varias instancias |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Dos del mismo producto |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Dos instancias del mismo producto y uso con VST3 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Dos instancias y uso con CLAP |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Dos instancias del mismo producto y uso con VST3 o AUv3 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Junto con CLAP |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ Prueba de referencia · × Fuera de Tools. El identificador aax describe el dispositivo guardado. [Alcance](../../docs/DEVELOPMENT_PLAN.ja.md) · [Pruebas](../../docs/SDK_COVERAGE_PLAN.md) · [Procedimientos](../../docs/SDK_ADOPTION.md)

[macOS · Core Audio](hosts.es.md#mac-playback)

<a id="engines"></a>
## Motores y dependencias

| Ruta | Ejecución | Requisitos externos | Modelo |
|---|---|---|---|
| [ipa-formants/1](singing.es.md#voice-binding) | Node.js + CPython | El anfitrión aporta identificadores, versiones y hash de la fuente. Se sintetiza con CPython. | Datos de formantes sintéticos |
| [ipa-voice-transfer/1](singing.es.md#voice-archive) | Node.js + TypeScript SDK | Verifica el paquete y el reparto. stored usa WAV sin Python, auto elige por voz y fresh exige resíntesis. | Fuentes solo para resíntesis |
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | Ejemplo de síntesis interna | Ninguno |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | La síntesis requiere CPython. C++17 reproduce el reparto confirmado sin Python. | Según el motor |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | Biblioteca CPU independiente. El modo guiado requiere intervalos y Hz. [Estado](analysis.es.md#attacks) | Ninguno |
| [Portable DSP](../portable-dsp/README.md) | C++17 | Compila aparte y activa la ABI para C. | Ninguno |
| [Tools](../../examples/sdk/tool-session/README.md) | Anfitrión y adaptador | Módulo compatible, permiso y operaciones negociadas. | Según el complemento |

<a id="integration"></a>
## Integración y verificación

[Integración de Studio por operación](../../docs/STUDIO_INTEGRATION.es.md) · La columna Studio enlaza con el análisis de main y el desarrollo local. Cada prueba de anfitrión solo acredita esa conexión.

Studio indica **main / A** para la ruta indicada. ● SDK · ◆ código de Studio · ? sin verificar. A y B son ramas de desarrollo distintas.

[Conversión de archivos · SVP / VSQX / USTX / VPR / DAWproject / PDF](../../docs/STUDIO_INTEGRATION.es.md#studio-files) · [B · Voz SDK y corrección de tono](../../docs/STUDIO_INTEGRATION.es.md#studio-voice)

[B · Línea de tiempo y copias del proyecto](../../docs/STUDIO_INTEGRATION.es.md#studio-b) · Consulta de rangos y fotogramas, verificación de archivos, selección de Comp, movimiento y recorte

| Tarea | Prueba aislada | ABI de C | Aplicación o anfitrión | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [● / ●](../../docs/STUDIO_INTEGRATION.es.md#ostfp) Abrir |
| [MusicXML](conversion.es.md#musicxml-io) | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | Comparación con MIDI exportado por un editor | [? / ●](../../docs/STUDIO_INTEGRATION.es.md#musicxml) Tempo y repeticiones |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | ? / ? Keys |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [? / ●](../../docs/STUDIO_INTEGRATION.es.md#dsp) WAV sin conexión |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [Estado](pitch.es.md#pitch) | [◆ / ◆](../../docs/STUDIO_INTEGRATION.es.md#pitch) Cambio de tono · [B ●](../../docs/STUDIO_INTEGRATION.es.md#studio-voice) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[Estado](analysis.es.md#separation) | [? / ?](../../docs/STUDIO_INTEGRATION.es.md#separation) HPSS / pitch-comb |
| Canto | [Python](../../examples/sdk/singing/README.md) | — | [Node → C#](singing.es.md#stem-session) · [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [◆ / ◆](../../docs/STUDIO_INTEGRATION.es.md#singing) Singer · [B ●](../../docs/STUDIO_INTEGRATION.es.md#studio-voice) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [● / ●](../../docs/STUDIO_INTEGRATION.es.md#tools) VST3 |
