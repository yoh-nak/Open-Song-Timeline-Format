# Tablas de compatibilidad del SDK

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← Catálogo de funciones y compatibilidad del SDK](README.es.md) · Texto con asistencia automática.

<a id="capabilities"></a>
## Madurez por función

- El alcance estable cubre contratos garantizados. El soporte limitado cubre extensiones implementadas con restricciones.
- La vista previa puede cambiar. La versión candidata se distribuye para evaluación. Experimental indica un prototipo. El ejemplo de referencia solo cubre la muestra.
- Sin soporte indica que falta una implementación apta. Fuera de alcance indica una exclusión expresa. Una raya (—) indica que faltan datos.

| Función | Madurez | Alcance y límites |
|---|---|---|
| [Entrada y salida de partituras y proyectos](../SCOPE.json) | Alcance estable | TypeScript y Python. La garantía solo cubre los nueve contratos del SDK 1.0. |
| [Lectura nativa de OSTFP (Package C)](../FEATURES.tsv) | Alcance estable | ABI 1 cubre la identidad del archivo, los recursos externos y el resumen verificado de la partitura. Las operaciones completas tienen contratos propios. |
| [Lectores OSTFP en C++ y Rust](../cpp/README.md#ostfp-stable-reading) | Alcance estable | Lectura acotada del archivo y de la partitura. C++ y Rust tienen contratos de compatibilidad de código fuente propios. |
| [OSTF Lite](../reference/README.es.md#lite-stable-scope) | Alcance estable | Conversión de Lite 1.0 a Core y exportación acotada desde Core y OSTFP en TypeScript, JavaScript y Python. Revisa las omisiones antes de guardar. |
| [Intercambio MusicXML](notation.es.md#xml-status) | Soporte limitado | Tempo inicial y repeticiones en una partitura existente. Sin verificar la ida y vuelta completa. |
| [Diseño de partituras](../score-layout/FEATURES.tsv) | Vista previa | Coordenadas de un pentagrama y compás. Sin garantía de maquetación completa. |
| [Silencios de varios compases](../multi-rests/FEATURES.tsv) | Vista previa | Visualización y edición de silencios agrupados. La apertura por tick de reproducción admite visitas fijas en una parte. |
| [Edición de frases](notation.es.md#delete) | Ejemplo de referencia | Ejemplos Python para una voz. Publicar el ZIP no amplía la garantía del SDK. |
| [Reconocimiento de partituras](notation.es.md#recognition) | Experimental | Candidatos a partir de PDF y PNG. Sin verificar escáner ni DAW. [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |
| [Generación de arreglos](score.es.md#arrangement) | Experimental | Comparación y deshacer en anfitrión de referencia. Sin verificar IA externa ni DAW. |
| [Efectos Portable DSP](effects.es.md#dsp-status) | Vista previa | Consulta la biblioteca instalada. El ejemplo estéreo con ABI C divide paquetes por planos y restaura el estado en pausa con audio y eventos guardados. |
| [Instrumentos Keys](effects.es.md#keys) | Alcance estable | Windows (x64), C ABI 1, bloques y restauración KeysState 1. Se excluyen los plazos en tiempo real. |
| [Procesamiento de tono sin conexión](../portable-dsp/FEATURES.tsv) | Vista previa | Renderizado PCM16 mono mediante ABI de C. Las pruebas de escucha y edición son independientes. |
| [Edición de audio](pitch.es.md#audio-editing) | Experimental | Prototipo de selección y revisión de límites. Renderizado con deformación previsto. |
| [Síntesis de canto integrada](singing.es.md#ipa) | Vista previa | WAV de hasta 60 segundos con tempo fijo e inventario IPA limitado. |
| [Motores de canto externos](singing.es.md#singing) | Experimental | Flujo de referencia sin conexión. Requiere CPython para sintetizar. Sin pruebas en tiempo real. |
| [Intercambio MIDI vocal](singing.es.md#midi) | Ejemplo de referencia | Ejemplo Python SMF 1 para voces monofónicas. No incluye fonética ni timbre. |
| [Separación armónica y percusiva](analysis.es.md#separation) | Vista previa | HPSS estima dos componentes sin conexión. No identifica instrumentos. |
| [Extracción guiada por tono](analysis.es.md#attacks) | Vista previa | pitch-comb requiere intervalos y frecuencias. Pueden pasar armónicos de otros sonidos. |
| [Análisis de ataques](analysis.es.md#analysis) | Experimental | Análisis mono sin conexión y selección opcional de ataques. Sin edición automática. [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [Separación por instrumento](../source-separation/README.md) | Sin soporte | No hay métodos aprobados para instrument-stems. |
| [Negociación de OSTF Tools](../typescript/FEATURES.tsv) | Alcance estable | TypeScript/JS · Revisión común más alta, operaciones aptas en orden o null. La ejecución en el anfitrión es independiente. [API](../typescript/README.md#tools-negotiation) |
| [Integración de complementos](hosts.es.md#mac-playback) | Experimental | Anfitriones de referencia en formatos y sistemas concretos. Consulta la tabla de anfitriones. |
| [Adaptador AAX](../../docs/DEVELOPMENT_PLAN.ja.md) | Fuera de alcance | Fuera del alcance de Tools. Puede conservarse el identificador de formato. |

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
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Eventos Core / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#es) | [.mid¹](../../examples/sdk/singing/import-smf.md#es) | ¹ Ejemplo vocal en Python. Voces monofónicas, ataque y liberación, tempo y compás en ambos sentidos. Canal compartido opcional. Separe un tick las notas de igual altura entre voces. Sin fonética ni timbre. Sin conversión directa de SVP, VSQ/VSQX, VPR ni UST/USTX. El MIDI solo produce un clip por voz. Con el informe de exportación se recuperan clips sin solapamiento. [Estado](singing.es.md#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | Tempo y repeticiones | — | Core / OSTFP | — | Previsualiza y prepara repeticiones. Ida y vuelta completa sin verificar. |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | Ejemplo sin conexión. Comprueba frecuencia y canales por efecto. |

<a id="hosts"></a>
## Compatibilidad de anfitriones y complementos

Solo pruebas de referencia. Recuperar estado no demuestra navegación de preajustes, intercambio entre formatos ni compatibilidad universal.

| Formato | Detectar | Cargar | Leer parámetros | Cambiar | Ajustes y estado | Varias instancias |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Dos del mismo producto |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Junto con VST3 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Dos instancias y uso con CLAP |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Con VST3 o AUv3 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Guardar y reabrir | Junto con CLAP |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ Prueba de referencia · × Fuera de Tools. El identificador aax describe el dispositivo guardado. [Alcance](../../docs/DEVELOPMENT_PLAN.ja.md) · [Pruebas](../../docs/SDK_COVERAGE_PLAN.md) · [Procedimientos](../../docs/SDK_ADOPTION.md)

[macOS · Core Audio](hosts.es.md#mac-playback)

<a id="engines"></a>
## Motores y dependencias

| Ruta | Ejecución | Requisitos externos | Modelo |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | Ejemplo de síntesis interna | Ninguno |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | La síntesis requiere CPython. C++17 reproduce el reparto confirmado sin Python. | Según el motor |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | Biblioteca CPU independiente. El modo guiado requiere intervalos y Hz. [Estado](analysis.es.md#attacks) | Ninguno |
| [Portable DSP](../portable-dsp/README.md) | C++17 | Compila aparte y activa la ABI para C. | Ninguno |
| [Tools](../../examples/sdk/tool-session/README.md) | Anfitrión y adaptador | Módulo compatible, permiso y operaciones negociadas. | Según el complemento |

<a id="integration"></a>
## Integración y verificación

[Integración de Studio por operación](../../docs/STUDIO_INTEGRATION.es.md) · La columna Studio enlaza con el análisis de main y el desarrollo local. Cada prueba de anfitrión solo acredita esa conexión.

| Tarea | Prueba aislada | ABI de C | Aplicación o anfitrión | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [SDK](../../docs/STUDIO_INTEGRATION.es.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | Comparación con MIDI exportado por un editor | [Propio y SDK (des.)](../../docs/STUDIO_INTEGRATION.es.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [SDK sin conexión (des.)](../../docs/STUDIO_INTEGRATION.es.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [Estado](pitch.es.md#pitch) | [Propio](../../docs/STUDIO_INTEGRATION.es.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[Estado](analysis.es.md#separation) | [Sin confirmar](../../docs/STUDIO_INTEGRATION.es.md#separation) |
| Canto | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Propio](../../docs/STUDIO_INTEGRATION.es.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3](../../docs/STUDIO_INTEGRATION.es.md#tools) |
