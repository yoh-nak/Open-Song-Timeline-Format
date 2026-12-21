# Catálogo de funciones y compatibilidad del SDK

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[API](../reference/README.es.md) · [C ABI](../abi/README.es.md) · [SDK](../README.md)

Versión de desarrollo del 21-12-2026. Busca una tarea musical y comprueba cómo se distribuye y qué límites tiene. Algunos ejemplos requieren compilación aparte. Texto con asistencia automática.

1. [Catálogo de funciones](#features)
2. [Matriz de capacidades](#capabilities)
3. [Catálogo de DSP y efectos](#dsp)
4. [Compatibilidad de formatos](#formats)
5. [Compatibilidad de anfitriones y complementos](#hosts)
6. [Motores y dependencias](#engines)
7. [Integración y verificación](#integration)

<a id="features"></a>
## 1. Catálogo de funciones

| Tarea | Qué puedes hacer | Primeros pasos |
|---|---|---|
| Arreglo por etapas | Compara en JavaScript dos propuestas de Python, aplica una y deshazla. Cuatro casos en memoria en Windows con acordes nuevos o existentes, cambios de estructura y regeneración del puente. Ejemplo sin DAW ni IA en vivo. Ocho pruebas con SQLite incluyen tres niveles de deshacer y rehacer tras reinicios y la conservación de opciones anteriores. SDK 1.1.27 · CPython 3.12.14 · Node.js 24.19.0 | [Tools v1](../../examples/sdk/scoped-generation/README.md#staged-review) · [test_staged_review.py](../../examples/sdk/scoped-generation/test_staged_review.py) · [SQLite](../../examples/sdk/scoped-generation/README.md#saved-rounds) · [test_saved_session.py](../../examples/sdk/scoped-generation/test_saved_session.py) |
| MIDI / OSTF | Consulta notas y eventos MIDI por ticks y conserva los bytes originales del proyecto. | [MIDI](../../docs/guides/es/score.md#midi-messages) · [OSTFP](../cpp/include/ostf/package_c.h) |
| Notación y MusicXML | Revisa la disposición y prepara cambios de tempo inicial o repeticiones tras la vista previa. | [Layout](../score-layout/README.md) · [MusicXML](../../examples/sdk/musicxml-playback/README.md) |
| Borrar una frase | Borre un acorde y notas posteriores de una voz sin desplazar los compases ni las demás voces. Puede agrupar los compases vacíos en silencios de varios compases. 0.15.0-rc.1 · Candidato. Una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [stage_phrase_delete](../multi-rests/README.md#delete-phrase) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.15.0-rc.1.json) |
| Estirar o comprimir una frase | Ajuste las duraciones y los intervalos de tiempo sin mover el inicio de la selección. Se rechazan los ticks fraccionarios. 0.16.0-rc.1 · Candidato. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [stage_phrase_stretch](../multi-rests/README.md#stretch-phrase) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.16.0-rc.1.json) |
| Transportar una frase | Transporte los acordes y las notas siguientes de una voz por semitonos. Conserve las ligaduras de prolongación, los matices, las demás voces y la armadura. [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · Versión preliminar pública. Una voz de una parte. Sin pruebas en DAW ni de representación gráfica. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [stage_phrase_transpose](../multi-rests/README.md#transpose-phrase) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.17.0-rc.1.json) |
| Keys DSP · 0.26.0-rc.1 | Reproduce seis posiciones con retraso desde el estado y MIDI. Windows 11 x64, 48 kHz, 480 fotogramas. Coincidencia estéreo en 720 intervalos sin conexión. CPU en pasos de 15.625 ms. Esperas del sistema y DAW sin verificar. En 256 reinicios silenciosos WASAPI coincidieron 552960 fotogramas estéreo de origen. Start fue la etapa más larga en los 35 intervalos superiores a 10 ms. | [WASAPI](../../examples/sdk/keys-recovery/README.md#restart-stages) · [C++17](../../examples/sdk/keys-recovery/README.md#cpu-batch) · [TSV](../../examples/sdk/keys-recovery/cpu_batch.tsv) |
| Portable DSP | Ajusta nivel, timbre y espacio mediante bloques o ejemplos WAV. | [DSP](#dsp) · [WASAPI](../../examples/sdk/effects-host/README.md) |
| Síntesis de canto | Escucha sílabas alineadas en WAV o envía cada voz a un proceso externo. | [WAV / MIDI](../../examples/sdk/singing/README.md) · [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) |
| Edición de tono | Afina una frase monofónica medida con una curva en cents y conserva su duración. | [offline-pitch-v1](../abi/README.es.md#portable_dsp_c_pitch_render) |
| Separación y análisis | Separa ataques y sonido sostenido, extrae un tono guiado o estima inicios. | [HPSS](../source-separation/README.md) · [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| OSTF Tools | Descubre herramientas, negocia una revisión y confirma o deshaz cambios en el anfitrión. | [Tools](../../examples/sdk/tool-session/README.md) · [Undo](../../examples/sdk/tools-editing/README.md) |

<a id="capabilities"></a>
## 2. Matriz de capacidades

Implementado indica que existe la operación indicada. Preview puede cambiar. Experimental identifica ejemplos de prueba. Sin soporte indica una ruta no disponible. «—» indica que no se encontró evidencia.

| Operación | Madurez | Alcance |
|---|---|---|
| [Core / OSTFP / Lite](../reference/README.es.md) | Implementado | Lectura, cambios acotados y conversiones parciales. Revisa las pérdidas. |
| [Reconocimiento de partituras](../../examples/sdk/score-recognition/README.md#sloping-beams) | Experimental | CLI de Python en Windows. Cuatro inclinaciones en PDF y PNG sintético, 8 resultados Core idénticos y 32 bloqueos. Sin escáner físico ni DAW. |
| MusicXML | Implementado | Prepara tempo inicial y repeticiones para una partitura existente. |
| Portable DSP / HPSS / pitch-comb | Preview | Consulta las funciones de la biblioteca instalada. |
| WAV / IPA | Preview | Canto interno con tempo fijo, fonemas limitados y hasta 60 s. |
| singing-host/1 | Experimental | Node.js verifica singing-transfer/2 y regenera voces. C++17 reproduce el reparto confirmado sin intérprete. La síntesis requiere CPython. Solo fuentes experimentales. Kit receptor recompilado tras la extracción. |
| [OSTF Tools](../../examples/sdk/tool-session/README.md) / [audio-analysis](../../examples/sdk/audio-analysis/README.md) | Experimental | Los contratos opcionales y el análisis sin conexión tienen requisitos distintos. Windows x64, Python 3.12.14 sin conexión, mono a 44,1 kHz. Sin pruebas en DAW ni edición automática. [Nivel previo](../../examples/sdk/audio-analysis/prelevel.md) · 26 fragmentos de 13 grabaciones de piano. [Tiempo por instrumento](../../examples/sdk/audio-analysis/instruments.md) · Cuatro instrumentos solistas, 8 grabaciones, 16 fragmentos. [Adelanto en cuerdas](../../examples/sdk/audio-analysis/strings-advance.md) · −10 ms, 4 tomas de cuerda, 20 fragmentos distintos. [Diagnóstico de repeticiones](../../examples/sdk/audio-analysis/string-misses.md) · 24 repeticiones en 20 fragmentos de cuerda. |
| instrument-stems / AAX | Sin soporte | No hay método aprobado por instrumento. AAX queda fuera de los adaptadores Tools. |

<a id="dsp"></a>
## 3. Catálogo de DSP y efectos

Bloque procesa un flujo por partes. Comprueba los plazos de tiempo real en el anfitrión. Archivo indica un ejemplo sin conexión. M indica mono, S estéreo y N los canales configurados de esa ruta.

| Procesador | Canales | Ruta | Resultado y límite |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.es.md#portable_dsp_c_process_gain) | Float32 × N | Bloque | Modifica muestras directamente. La ganancia fija no recorta por sí sola. |
| [Gain ramp / Delay](../abi/README.es.md#portable_dsp_c_delay_create) | N | Bloque | Suaviza volumen o retrasa fotogramas fijos. Conserva el historial. [Ping Pong Delay](../../examples/sdk/effects-host/README.md#es) · [ping-mix.csv](../../examples/sdk/effects-host/ping-mix.csv) · rc.5 · Ejemplo estéreo sin conexión en Windows x64 a 44,1/48 kHz. Dry/Wet conserva la realimentación. Sin garantía de plazos en DAW. [ping-returns.csv](../../examples/sdk/effects-host/ping-returns.csv) · Realimentación variable con mezcla fija al 50 %, 36 posiciones y ecos siguientes. Sin limitador. [ping-both.csv](../../examples/sdk/effects-host/ping-both.csv) · Cambios simultáneos de Dry/Wet y realimentación, 72 comprobaciones y ecos siguientes. [ping-both-seek.csv](../../examples/sdk/effects-host/ping-both-seek.csv) · 36 saltos con el transporte detenido y ambas rampas reprodujeron el audio y el historial del medidor. |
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
## 4. Compatibilidad de formatos

Lectura y escritura operan sobre los datos. Importar y exportar conectan flujos de trabajo. Solo se cubren las rutas indicadas.

| Formato | Leer | Escribir | Importar | Exportar | Conversión y límites |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | Partitura | Cambios acotados | Lite | Lite | Comprueba la recuperación al expandir Lite. |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | Partitura y recursos | OSTFP | Guarda con el SDK. La comprobación de C solo informa. |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | Acordes, melodía y secciones. Revisa las omisiones al reducir Core. |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Eventos Core / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#es) | [.mid¹](../../examples/sdk/singing/import-smf.md#es) | ¹ Ejemplo vocal en Python. Voces monofónicas. Cambios de tempo y compás en ambos sentidos. Se recuperaron 24/12/36 pulsos por clic con el MIDI original compatible. Canales distintos del 1 al 16 por ID. Se recuperaron los canales 3 y 16 del MIDI original tras reordenar las pistas. Dos clips sin solapamiento recuperados con el informe. Solo MIDI produce un clip por voz. [Pruebas en Windows con Python 3.12.14](../../examples/sdk/singing/check_import_smf.py) con 4096 eventos de cada tipo por separado. Sin prueba en DAW. Sin fonética ni timbre. No se ha implementado la conversión directa de SVP, VSQ/VSQX, VPR ni UST/USTX. |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | Tempo y repeticiones | — | Core / OSTFP | — | Previsualiza y prepara repeticiones. Ida y vuelta completa sin verificar. |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | Ejemplo sin conexión. Comprueba frecuencia y canales por efecto. |

<a id="hosts"></a>
## 5. Compatibilidad de anfitriones y complementos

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

[Pruebas de ganancia, cambio inverso y restauración en hosts de referencia con Apple Silicon y Rosetta](../../docs/MAC_PLUGINS.md#es) [Core Audio](../../docs/MAC_PLUGINS.md#core-audio) · Se verificaron los cambios de tempo VST3 y la parada anticipada sin conexión a 44,1, 48 y 96 kHz. Ambos canales coincidieron antes de silenciar la salida predeterminada a 48 kHz. Sin pruebas en DAW externos ni altavoces.

<a id="engines"></a>
## 6. Motores y dependencias

| Ruta | Ejecución | Requisitos externos | Modelo |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | Ejemplo de síntesis interna | Ninguno |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | Windows x64. Dos voces, mezcla y seis bloques idénticos. Sin DAW ni tiempo real. | Según el motor |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | Biblioteca CPU independiente. El modo guiado requiere intervalos y Hz. Windows x64, rc.3 instalado y Python 3.12.14. [36 pruebas](../../tools/separation_attacks.md) con cuatro tomas de un cantante. Pérdida RMS de 2,18–10,33 dB en los primeros 40 ms. Sin pruebas de canto rápido. [Filtro experimental](../../tools/separation_attacks.md#filter) fuera del SDK. Ambas fugas bajaron en 29 de 36 casos. El nivel RMS bajó en 11. | Ninguno |
| [Portable DSP](../portable-dsp/README.md) | C++17 | Compila aparte y activa la ABI para C. | Ninguno |
| [Tools](../../examples/sdk/tool-session/README.md) | Anfitrión y adaptador | Módulo compatible, permiso y operaciones negociadas. | Según el complemento |

<a id="integration"></a>
## 7. Integración y verificación

[Integración de Studio por operación](../../docs/STUDIO_INTEGRATION.es.md) · La columna Studio enlaza con el análisis de main y el desarrollo local. Cada prueba de anfitrión solo acredita esa conexión.

| Tarea | Prueba aislada | ABI de C | Aplicación o anfitrión | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [SDK](../../docs/STUDIO_INTEGRATION.es.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | Comparación con MIDI exportado por un editor | [Propio y SDK (des.)](../../docs/STUDIO_INTEGRATION.es.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [SDK sin conexión (des.)](../../docs/STUDIO_INTEGRATION.es.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [Prueba de bordes C99](../../tools/pitch_edge_study.md#edge-native) · Windows x64, Node 24 con C ABI 1 instalado o C++17, 12 coincidencias por ruta. Un intervalo sonoro mono de 44,1 kHz. Ensayo externo sin DAW ni escucha. [A/B](../../tools/pitch_edge_study.md#edge-listen) · f2 +200 cents, Edge 159 sin sonido, 6 respuestas simuladas. [Desplazamientos](../../tools/pitch_edge_study.md#offsets) · 52 intervalos solapados, 156 reproducciones C99, 14 de 312 extremos ajustados. Edge sin sonido. | [Propio](../../docs/STUDIO_INTEGRATION.es.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64, anfitrión C independiente y módulo dinámico con biblioteca compartida o estática. HPSS y pitch-comb en mono y estéreo, progreso y cancelación sin conexión. Sin pruebas en DAW ni VST3. [Verificación pública](../../docs/releases/receipts/source-separation-v2026.12.21-rc.4.json) | [Sin confirmar](../../docs/STUDIO_INTEGRATION.es.md#separation) |
| Canto | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Propio](../../docs/STUDIO_INTEGRATION.es.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3](../../docs/STUDIO_INTEGRATION.es.md#tools) |
