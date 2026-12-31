# Integración del SDK en OSTF Studio

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[Compatibilidad del SDK](../sdk/features/compatibility.es.md) · [Madurez por función](../sdk/features/maturity.es.md)

Consulte main para la versión pública y C para el desarrollo actual. A y B son versiones anteriores incorporadas a C. Cada función enlaza con su madurez. ↳ indica una operación concreta.

**● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance**

● exige una llamada al SDK o al contrato Tools. × solo describe la ruta observada. ? indica falta de evidencia sin causa conocida salvo indicación. Sin nuevas pruebas. Texto asistido por máquina.

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · Desarrollo local · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)
- B · `codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)
- **C** · `codex/track-inspector` · `bd9b403132d62eec9b331ce71bb7d23f9d2858bd` · [SDK 1.1.29](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/6cd49f4faa445822ec61a1b247a1bd70b5685dbe)

A/B identifican el origen de las rutas conservadas en C. Evidencia de C en HANDOFF.md y docs/SDK_REPLACEMENT_AUDIT.md (Windows x64).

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

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Abrir y guardar OSTFP](../sdk/features/maturity.es.md#daw) | ◐ | ◐ | ◐ | ◐ | Abrir partitura o paquete y consultar versiones y resumen [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Abrir no garantiza editar todos los campos. |
| [Transporte y bucles (control por fotogramas)](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Grabación multipista](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Grabación MIDI en vivo](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio de archivos MIDI](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | Solo PPQ. Revisar pérdidas. |
| [Mapas de tempo y compás](../sdk/features/maturity.es.md#daw) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo y compás → BPM exactos y grupos de pulsos · B `sdk_writer.py:277` | Solo mapa guardado |
| [Edición de clips de audio (recorte y movimiento)](../sdk/features/maturity.es.md#daw) | ? | ? | ◐ | ◐ | Mover región → cambiar el tick inicial en una copia · B `sdk_writer.py:61`<br>Recortar región → fijar primer fotograma y longitud en una copia · B `sdk_writer.py:63` | Solo copia. Los medios o dispositivos pueden impedirla. |
| [Selección de tomas (por visita)](../sdk/features/maturity.es.md#daw) | ? | ? | ◐ | ◐ | Una repetición → elegir Comp, silencio o selección predeterminada en una copia · B `sdk_writer.py:68`<br>Revisar cambios por repetición y rutas de cadena lateral · B `sdk_writer.py:785` | Solo la operación indicada |
| [Estiramiento y ajuste temporal](../sdk/features/maturity.es.md#daw) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | Solo exportación DAWproject. Conservar tono requiere clip_stretch. Sin prueba en vivo. |
| [Transposición mono sin conexión](../sdk/features/maturity.es.md#daw) | ? | ? | ● | ● | B · Una nota → copia WAV<br>Windows x64 a 16/44.1/48 kHz. PCM idéntico y diferencia de mediana de hasta 1e-8 Hz. Sin prueba auditiva ni de interfaz. `HANDOFF.md` · `tests/sdk_pitch.py` | Requiere una nota con tono continuo · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| [Deshacer y rehacer](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Síntesis de teclado](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Muestreador y pads](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Mezclador de canales](../sdk/features/maturity.es.md#daw) | × | × | × | × | Procesar efectos y medidores en tiempo real en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Implementación de Studio |
| [Buses, envíos y cadenas laterales](../sdk/features/maturity.es.md#daw) | ? | ◐ | ? | ◐ | Comprimir sin conexión con otro WAV como detector A `HANDOFF.md:59` | Solo cadena lateral |
| [Efectos de inserción en serie](../sdk/features/maturity.es.md#daw) | ? | ◐ | ? | ◐ | Renderizar un grafo en serie a WAV sin conexión con Python A `sdk_writer.py:361` | Solo WAV sin conexión |
| [Automatización de parámetros](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Complementos externos](../sdk/features/maturity.es.md#daw) | ◐ | ◐ | ◐ | ◐ | Descubrir herramientas VST3 y solicitar propuestas de edición [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Solo recepción de propuestas. |
| [Medición de sonoridad y espectro](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Congelación de pistas](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Mezcla final y exportación WAV](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Exportación por pistas](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Colaboración en red](../sdk/features/maturity.es.md#daw) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio de notas entre proyectos](../sdk/features/maturity.es.md#daw) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | Copia SDK separada. Escritura predeterminada sin cambios. DAW externo sin verificar. |
| [Reparto vocal y recuperación](../sdk/features/maturity.es.md#daw) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | Una voz por instancia. Dos voces probadas por separado. |

<a id="studio-files"></a><a id="musicxml"></a><a id="area-conversion"></a>
## Conversión de archivos

**C · Convert → SDK file conversion** · Revisar pérdidas, aceptar y guardar una copia. 78 rutas con Python básico y 87 en total con códecs opcionales. Sin prueba manual ni reproducción en otros productos. `tests/sdk_conversion.py --all-routes`

**Prueba local · Windows x64** · Con Studio `9db97165` se reconstruyó el ZIP desde Git con una copia temporal de `tools/bundle_sdk_python.py`. Tanto el ZIP como la rueda con el módulo aparte `sdk/theory/ostf_theory.py` completaron las 87 rutas de copia con códecs opcionales. La rueda sola no incluye el módulo de teoría. La prueba envió JSON al elegir el destino. No se verificaron la interfaz de `src/ui/SdkConversion.cpp` ni macOS arm64. En `src/ui/MainComponent.cpp` siguen las rutas propias para DAWproject y la exportación vocal. Se mantienen las versiones y valoraciones de la tabla.

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Extracción y empaquetado de partituras OSTFP](../sdk/features/maturity.es.md#scope-package-conversion) | ? | ? | ? | ● | C · OSTFP ↔ Core | Paquete solo de partitura. No reconstruye recursos omitidos. |
| [Intercambio de partitura MIDI · SMF 0/1](../sdk/features/maturity.es.md#scope-score-midi) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | Solo PPQ. Revisar pérdidas. 20 comparaciones de eventos con b12365a, canción y pista, y 9 copias con conexión temporal. Guardado habitual y arrastre sin cambios. 23 acordes × 2 diseños coinciden con el lector b12365a. El host temporal recuperó acordes vía MIDI desde OSTF y OSTFP. 8 casos coinciden con b12365a en reataque, batería y cinco controles, salvo ID y velocidad de apagado. El host temporal guardó ambas importaciones. El host temporal guardó cuatro proyectos. El lector devolvió dos pistas editables en 1.2 y solo resumen en 2.0. Interfaz sin probar. 00ecea0 con Core 5.2 coincidió en SMF 0, SMF 1 y una pista sin interpretación. Interfaz y macOS sin verificar. Una nota sin guardar coincidió en el canal 1 del evento o el 7 de pista en tres diseños. Script 7fbdaec y C++20 coincidieron en seis casos de endTick para Core 6 y OSTFP 2. Arrastre sin probar. Script 7fbdaec y C++20 coincidieron en siete rutas con marcadores y canales 1/7. Interfaz sin probar. Script 7fbdaec y C++20 coincidieron al reagrupar seis partes vía Core 6 y OSTFP 1.2/2.0. Interfaz sin probar. [Windows x64, 48 archivos idénticos con duración calculada y estado omitido. Python y C++20 coincidieron en 10 casos cada uno. Interfaz y macOS sin probar.](../examples/sdk/conversion-host/README.md#midi-extent) [Windows x64, dos combinaciones y finales editados. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-comps) |
| [Exportación ChordPro](../sdk/features/maturity.es.md#scope-chordpro) | ? | ? | ? | ● | C · Core → ChordPro | El script aislado de 7fbdaec coincidió con Core 6 y OSTFP 2 en edición. La interfaz conserva el código nativo. |
| [Exportación estéreo · 7 formatos](../sdk/features/maturity.es.md#scope-rendered-audio) | ? | ? | ? | ● | C · render_worker · PyAV 16.0.1 | Estéreo, 44.1/48 kHz, ≤16 MiB y ≤4 millones de cuadros. Opus requiere 48 kHz. Según códecs. |
| [Audio · WAV, AIFF, FLAC](../sdk/features/maturity.es.md#scope-pcm-exchange) | ? | ? | ? | ● | C · WAV / AIFF / FLAC | Requiere SoundFile 0.13.1 |
| [Eventos MIDI · SMF 0/1](../sdk/features/maturity.es.md#scope-midi-events) | ? | ? | ? | ● | C · SMF 0/1 ↔ MIDI events | Intercambio de eventos, sin grabación en vivo. C++20 comprobó notas temporales a SMF 1. Arrastre de pistas añadidas sin verificar. |
| [Intercambio de notas DAWproject](../sdk/features/maturity.es.md#scope-exchange-dawproject) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | Conversión a una copia con grabaciones, notas con mezcla o ambas. Apertura y guardado habituales siguen usando código nativo. [Pruebas de integración de DAWproject](#dawproject-tests) Funciones nativas 00ecea0 con percusión GM en el canal 10 y notas melódicas en 10 y 3. Interfaz y macOS sin verificar. Lectura y escritura nativas 00ecea0 con volumen cero y mute independiente en dos pistas y máster con zeroGainAtMinus100Db en ambos sentidos. 00ecea0 coincidió en nota sin guardar, nivel, panorama, mute, solo y canal MIDI. Core 5.2/6 y OSTFP 1.2/2.0 con anfitrión temporal. Guardado normal sin cambios. Panorama cotejado con 3 puntos de salto y 2 lineales. 00ecea0 coincidió en tres notas, período 1920 de 4800 ticks y última nota de 480. El anfitrión temporal y C++20 recuperaron el período con el mapa en Core 6 y ambas versiones OSTFP. Aplicación sin probar. El anfitrión temporal y C++20 intercambiaron tres tramos en ambas versiones. Ambas versiones recuperaron bucles de audio y notas con mapas ligados a los bytes sin cambios. Ambas versiones conservaron tramos WAV compartidos e inicios anidados. El anfitrión temporal y C++20 recuperaron jerarquía WAV, ID compartido y playStop en ambas versiones con mapas y archivos sin cambios. Tres puntos y WAV verificados en ambas versiones, cuatro puntos en 2.0. Sonido en las uniones sin verificar. Ambas versiones conservaron 8 puntos de panorama escalonado y 11 lineales, 4 de volumen con cambio de tempo y el WAV. Curvas trasladadas a la pista. 7000 fotogramas PCM24 coinciden en ambas versiones. Volumen aplicado y panorama editable. Tres curvas por ID en dos pistas del mismo nombre. Verificados 7000 fotogramas del bucle y el otro WAV intacto. Ambas versiones linealizaron una curva mixta y mantuvieron otra escalonada. Punto 4800 y duración 4801 al reabrir. [Inicio local −480, absoluto 0 y 120.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, duración omitida y notas largas. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, dos combinaciones y finales editados. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-comps) [Una entrada y tres ataques, WAV idéntico en dos ciclos.](../examples/sdk/conversion-host/README.md#daw-loop-window) [Inicio dentro de una nota y extremos recortados.](../examples/sdk/conversion-host/README.md#daw-loop-cursor) [Fin, silencio y duración del bucle.](../examples/sdk/conversion-host/README.md#daw-note-stop) [Notas compartidas con finales distintos.](../examples/sdk/conversion-host/README.md#shared-note-stops) [Un segundo con cambio de tempo ocupa 1530 ticks a 960 PPQ.](../examples/sdk/conversion-host/README.md#seconds-note-placement) [Notas anidadas en otra pista.](../examples/sdk/conversion-host/README.md#nested-note-seconds) [Tres notas de 0,25 s ocupan 480, 415 y 350 ticks.](../examples/sdk/conversion-host/README.md#note-content-seconds) [Carril y referencia verificados con 415 y 350 pulsos.](../examples/sdk/conversion-host/README.md#lane-seconds) [Notas anidadas verificadas con 830 y 700 pulsos.](../examples/sdk/conversion-host/README.md#nested-second-gates) [18 pruebas de ida y vuelta con listas compartidas.](../examples/sdk/conversion-host/README.md#shared-second-lists) [18 pruebas de herencia de unidades y fundidos WAV.](../examples/sdk/conversion-host/README.md#lane-clocks) [8 pruebas de panorama y ganancia en segundos.](../examples/sdk/conversion-host/README.md#seconds-automation) [8 pruebas de automatización en clips compartidos.](../examples/sdk/conversion-host/README.md#local-seconds-automation) [12 pruebas de panorama mixto.](../examples/sdk/conversion-host/README.md#mixed-clip-pan) [18 pruebas con distintas unidades de tiempo.](../examples/sdk/conversion-host/README.md#shared-lane-clocks) [36 pruebas con WAV compartido.](../examples/sdk/conversion-host/README.md#shared-audio-clocks) [Referencias anidadas a notas](../examples/sdk/conversion-host/README.md#nested-lane-references) [Grabación y curvas compartidas](../examples/sdk/conversion-host/README.md#shared-placement-clocks) [Grabación y curvas locales](../examples/sdk/conversion-host/README.md#mixed-seconds) [Ajuste temporal relativo](../examples/sdk/conversion-host/README.md#relative-warp-placement) [Duración del bucle de audio](../examples/sdk/conversion-host/README.md#audio-loop-stops) [Bucles WAV anidados](../examples/sdk/conversion-host/README.md#placed-loops) [Jerarquía de grabaciones compartidas](../examples/sdk/conversion-host/README.md#shared-wav-layout) [Mapas de ajuste compartidos](../examples/sdk/conversion-host/README.md#shared-warp-layout) [Automatización local](../examples/sdk/conversion-host/README.md#shared-automation-layout) [Automatización de pista y clip](../examples/sdk/conversion-host/README.md#track-automation-layout) [Curvas anidadas](../examples/sdk/conversion-host/README.md#nested-track-layout) [Curvas de pistas de notas](../examples/sdk/conversion-host/README.md#note-envelope-layout) [Notas y curvas](../examples/sdk/conversion-host/README.md#mixed-note-layout) [Varias listas](../examples/sdk/conversion-host/README.md#split-note-layout) [Referencias a notas](../examples/sdk/conversion-host/README.md#linked-note-layout) [Referencias anidadas](../examples/sdk/conversion-host/README.md#placed-note-layout) [Reproducción del contenedor](../examples/sdk/conversion-host/README.md#parent-note-windows) [Referencias hermanas](../examples/sdk/conversion-host/README.md#branched-note-layout) [Notas mixtas](../examples/sdk/conversion-host/README.md#mixed-reference-branches) [Pasadas parciales](../examples/sdk/conversion-host/README.md#partial-note-visits) [Intervalos de clips hijos](../examples/sdk/conversion-host/README.md#inline-note-windows) [Separar pasadas](../examples/sdk/conversion-host/README.md#split-branch-windows) [Clips independientes](../examples/sdk/conversion-host/README.md#standalone-note-windows) [Vueltas posteriores](../examples/sdk/conversion-host/README.md#later-note-loop-visits) [Fuentes en bucle](../examples/sdk/conversion-host/README.md#shared-note-loop-sources) [Fuentes anidadas](../examples/sdk/conversion-host/README.md#nested-shared-sources) [Pista heredada o explícita, 48 casos por modo coinciden a 960 PPQ](../examples/sdk/conversion-host/README.md#nested-shared-lanes) [Dos destinos con pistas vacías, 96 casos coincidentes](../examples/sdk/conversion-host/README.md#empty-note-destinations) [Panorama igual en 12 casos. El SDK conservó ocho curvas de volumen omitidas en la salida nativa.](../examples/sdk/conversion-host/README.md#note-destination-layouts) [Notas y panorama coincidieron en 48 casos anidados. El SDK conservó las 48 curvas de volumen omitidas por la salida nativa.](../examples/sdk/conversion-host/README.md#nested-note-destinations) [Grupos padre e hijo, 96 comparaciones en Windows, 2272 notas iguales. La reescritura nativa perdió 96 curvas de volumen.](../examples/sdk/conversion-host/README.md#mixed-depth-groups) [Sin curvas, 72 comparaciones en Windows coincidieron en 1032 clips y 1704 notas.](../examples/sdk/conversion-host/README.md#plain-note-groups) [Un grupo, 48 comparaciones en Windows, 688 clips y 1136 notas coincidentes.](../examples/sdk/conversion-host/README.md#single-note-group) [Segundos heredados, 24 casos en Windows, 344 clips y 568 notas iguales.](../examples/sdk/conversion-host/README.md#nested-seconds) [Un clip vacío recuperado en 48 casos en Windows.](../examples/sdk/conversion-host/README.md#routed-tail) [144 clips vacíos en 48 casos de Windows coincidieron en posición y duración.](../examples/sdk/conversion-host/README.md#routed-markers) [48 casos en Windows, 144 nombres y estados coincidentes.](../examples/sdk/conversion-host/README.md#routed-attributes) [144 nombres largos conservados en 48 casos en Windows.](../examples/sdk/conversion-host/README.md#compact-tail) [1152 nombres repetidos coincidieron en 48 casos en Windows.](../examples/sdk/conversion-host/README.md#repeated-tail) [324 clips vacíos locales en 24 casos de Windows.](../examples/sdk/conversion-host/README.md#local-markers) [Dos grupos en pulsos por pista en 24 casos de Windows.](../examples/sdk/conversion-host/README.md#local-groups) [72 puntos de panorama en 24 casos de Windows. Ganancia solo en SDK.](../examples/sdk/conversion-host/README.md#local-curves) [96 puntos de panorama en pulsos o segundos en 24 casos de Windows.](../examples/sdk/conversion-host/README.md#local-clocks) [Clips en segundos, 192 notas y 96 puntos de panorama en 48 casos de Windows.](../examples/sdk/conversion-host/README.md#local-clip-clocks) [Windows x64, fbc263ee. 48 casos mixtos, 192 notas y 96 puntos de panorama coincidentes. La prueba original se detiene en midi-notes. Con formatKinds y 15 casos añadidos en memoria, el host Python guardó 93 de 102 rutas. Con LibreSVIP y SoundFile se guardaron las 102. JSON de notas MIDI probado aparte en C++20. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#format-kinds) [Windows x64, fbc263ee. Una copia temporal añadió midi-notes, identifyJson e identifiedSha256. Con ejemplos y códecs adicionales se guardaron las 103 rutas. Un proceso independiente escribió el SMF previsto de 45 bytes. El host original aún confunde el JSON de notas. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#identify-json) [Host temporal, Windows x64. Las nueve salidas de la segunda parte coincidieron. Adopción en el editor sin verificar.](../examples/sdk/conversion-host/README.md#notation-parts) [Windows x64, ambas pistas de una parte a dos voces. 18 exportaciones idénticas por cliente (C++20 y script Python). Interfaz gráfica y macOS sin verificar.](../examples/sdk/conversion-host/README.md#notation-track) [6 consultas MSVC y 18 exportaciones con resumen del archivo. Se detectó el reempaquetado antes de la vista previa.](../examples/sdk/conversion-host/README.md#notation-source) Coincidieron otros 48 casos con clips padre consecutivos. En 96 casos de envío parcial y total, el orden coincide en la partitura intermedia y al releer. Windows x64, el lector nativo coincidió en 844 clips y 1456 notas de 80 casos a 960 PPQ. Windows x64, el lector nativo coincidió en 296 clips y 496 notas de 48 casos a 960 PPQ. Windows x64, el lector nativo coincidió en 292 clips y 428 notas de 48 casos a 960 PPQ. Windows x64, 248 clips y 360 notas coinciden con el lector nativo en 56 casos. Windows x64, lector nativo y SDK coinciden en 156 clips y 220 notas de 28 casos a 960 PPQ. Interfaz sin verificar. Windows x64, 8 conversiones coincidentes por conexión temporal y por cliente C++20. Apertura y guardado habituales sin verificar. [Windows x64, conexión temporal, Core 5.2 y OSTFP 1.2. Con otro bucle, la relectura dio 3300 ticks con SDK y 960 por la ruta nativa. Interfaz y macOS sin probar.](../examples/sdk/conversion-host/README.md#loop-tail) |
| [Intercambio MusicXML](../sdk/features/maturity.es.md#scope-musicxml-roundtrip) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | Se exige tempo por defecto. Prueba sin interfaz con SDK temporal y fallbackBpm=120 si falta. Se conservan 96 BPM escritos. Edición nativa sin cambios. El host temporal coincidió en ocho conversiones de coro. El lector devolvió dos pistas editables en 1.2 y solo resumen en 2.0. Interfaz sin probar. a0ea243 guardó cuatro partituras con y sin edición de la primera nota. Host temporal y C++20 verificaron letra, altura y tiempo en 16 salidas XML/MXL. Interfaz sin probar. a0ea243 guardó 12 cambios en cuatro partituras. Inicio tardío, duración menor y cambio simultáneo de altura. Host temporal y C++20 verificaron letra, notas y tiempos en 24 salidas XML/MXL. Interfaz sin probar. a0ea243 guardó cuatro inserciones, un borrado y una sustitución sin letra. Host temporal y C++20 verificaron notas, vínculos de letra y tiempos en 12 salidas XML/MXL. Interfaz sin probar. a0ea243 guardó tres cambios y cuatro notas nuevas con letra. Host temporal y C++20 cotejaron letra, notas y tiempo en 14 salidas XML/MXL. El host rechazó editar notas con varias estrofas. Interfaz sin probar. a0ea243 guardó seis frases editadas y tres lecturas. Host temporal y C++20 cotejaron texto, voces, notas y tiempos en 30 salidas XML/MXL. Interfaz sin probar. readMusicXml en a0ea243 coincidió en tempo, notas y duración en 24 casos. Ocho conversiones en host temporal y C++20. MXL se verificó tras descomprimir. Interfaz sin probar. El lector a0ea243 coincidió en cuatro posiciones y tempos. Ocho conversiones XML/MXL con anfitrión temporal y C++20. Sin verificar interfaz ni macOS. El lector a0ea243 coincidió en 16 acordes con bajo. El SDK verificó secciones en ocho conversiones. Studio omite marcas de ensayo al leer. Interfaz y macOS sin verificar. El lector a0ea243 coincidió en 30 tonalidades y un cambio en el tick 1920. Ocho conversiones con anfitrión temporal y C++20.  Interfaz y macOS sin verificar. El lector a0ea243 coincidió en 38 intervalos y ocho conversiones. Studio lee la tonalidad escrita y el SDK conserva la de concierto en la canción. Interfaz y macOS sin verificar. El lector a0ea243 mantiene las etiquetas, por lo que se usa concert. El SDK convierte con written a tono de concierto. Interfaz y macOS sin verificar. Script 7fbdaec y C++20 coincidieron en seis ciclos XML/MXL con digitación. Interfaz sin probar. Script 7fbdaec y C++20 coincidieron en seis ciclos de percusión. Interfaz sin probar. El script aislado 7fbdaec y C++20 coincidieron en la segunda parte adoptada. Interfaz sin probar. Seis pruebas de ida y vuelta exactas. Afinación y cejilla solo en el informe. C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) · [TAB 1–2 voces](../examples/sdk/conversion-host/check_adopted_tab_voices.py) Seis importaciones con sangría modificada. [188 figuras a 960 PPQ sin cejilla indicada.](../examples/sdk/conversion-host/README.md#duration-only) [Un instrumento melódico, canal 16 compartido.](../examples/sdk/conversion-host/README.md#pitched-instrument) [8 partes con y sin canal.](../examples/sdk/conversion-host/README.md#assigned-parts) [Melodía y percusión en ambos órdenes.](../examples/sdk/conversion-host/README.md#mixed-percussion) [136 golpes, 8 barras parciales por sentido.](../examples/sdk/conversion-host/README.md#kit-offbeat) |
| [MusicXML 4.0 · importación](../sdk/features/maturity.es.md#scope-musicxml) | ? | ● | ? | ● | Preparar el tempo inicial en una copia de Core 6.0 A `sdk_writer.py:703`<br>Preparar repeticiones con un mapa de compases en Core 6.0 u OSTFP 2.0 A `HANDOFF.md:89` | Solo datos de reproducción. Lectura propia de la partitura. |
| [Intercambio MXL comprimido](../sdk/features/maturity.es.md#scope-mxl) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | Se exige tempo por defecto. Prueba sin interfaz con SDK temporal y fallbackBpm=120 si falta. Se conservan 96 BPM escritos. Edición nativa sin cambios. |
| [MusicXML 4.0 · Exportación CLI de Python](../sdk/features/maturity.es.md#scope-xml-export) | × | × | × | ? | Studio → writePartXml · `ScoreView.cpp:434` | C usa el proceso, sin confirmar la CLI directa. Digitación y cuerda/traste verificados. |
| [Reconocimiento · PDF / PNG → OSTF](../sdk/features/maturity.es.md#scope-recognition) | × | × | × | × | Audiveris → MXL → MusicXML | Studio requiere Audiveris y un único MXL. El ejemplo del SDK parte de resultados revisados. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.es.md#recognition) Sin llamada confirmada a la CLI |
| [Exportar partitura · OSTF → PDF](../sdk/features/maturity.es.md#scope-pdf-export) | × | × | × | ● | C · SDK → score-pdf@1 | Una parte con ReportLab 4.4.9 o 4.4.10. Reconocimiento aparte. El script aislado 7fbdaec y C++20 coincidieron en la segunda parte adoptada. Interfaz sin probar. 16 compases con digitación, cuerda y traste en una página. Seis cuerdas, cejilla 2, 16 compases en dos páginas. C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) [Dos voces con TAB, 16 compases y 62 columnas.](../examples/sdk/score-pdf/README.md#two-voices) Dos líneas de letra y tres ligaduras en el bajo. [9 ligaduras de acorde, 3 sílabas.](../examples/sdk/score-pdf/README.md#paired-chords) 9 digitaciones y 9 sílabas en acordes. [8 compases, 20 aspas.](../examples/sdk/conversion-host/README.md#percussion-print) [16 cabezas desplazadas y 16 grupos de doble barra.](../examples/sdk/conversion-host/README.md#kit-sixteenths) [32 acordes con barra y 8 barras parciales.](../examples/sdk/conversion-host/README.md#kit-mixed-beams) |
| [Escáner y conexión a DAW](../sdk/features/maturity.es.md#scope-recognition-verification) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio vocal · SVP](../sdk/features/maturity.es.md#scope-exchange-svp) | × | × | × | ● | C · SVP 113 / 100 · voices-v1 / trackIds | 100 solo salida. Exportar pistas requiere LibreSVIP. Editores sin verificar. En ad382e1 coincidieron dos asignaciones de letra y tres selecciones de voces con la exportación nativa. Prueba temporal de activeLyrics. Guardado habitual sin cambios. Conexión temporal b12365a con dos combinaciones desde Core 6.0 y OSTFP 1.2/2.0. Coinciden la voz principal y todas las voces con la salida nativa. Guardado habitual sin cambios. Conexión temporal b12365a con dos pasadas. Core 6.0 y OSTFP 2.0 dieron 16 notas, 1.2 dio cuatro con distintas tomas. Guardado habitual sin cambios. 00ecea0 coincidió en 513 y 8192 voces. Ida y vuelta con anfitrión temporal y C++20. Interfaz y macOS sin verificar. Exportación nativa cotejada con 1100 y 8192 voces en orden inverso. Coincidieron la salida y los ID de Core 6 y OSTFP 2.0. Se reabrieron melodía y coro añadido con nombre japonés. Interfaz sin probar. [Un tick de solapamiento a 960 PPQ da dos voces.](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [Dos voces comparten una nota y se puede omitir otra sin voz.](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64, lectura y escritura nativas de Core 5.2 y OSTFP 1.2. 16 casos por formato con cambios de nombre. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#vocal-package) [Orden de enlace en clips desactivados.](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [Letra sin voz y disparadores. Seis comparaciones por formato en Windows x64 con melodía y coro. Sin prueba gráfica ni macOS.](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [Inicio local −480, absoluto 0 y 120.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, duración omitida y notas largas. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, dos combinaciones y finales editados. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-comps) |
| [Intercambio vocal · VSQX](../sdk/features/maturity.es.md#scope-exchange-vsqx) | ? | × | ? | ● | C · VSQX 4 · voices-v1 / trackIds | Exportar pistas requiere LibreSVIP. Editores sin verificar. En ad382e1 coincidieron dos asignaciones de letra y tres selecciones de voces con la exportación nativa. Prueba temporal de activeLyrics. Guardado habitual sin cambios. Conexión temporal b12365a con dos combinaciones desde Core 6.0 y OSTFP 1.2/2.0. Coinciden la voz principal y todas las voces con la salida nativa. Guardado habitual sin cambios. Conexión temporal b12365a con dos pasadas. Core 6.0 y OSTFP 2.0 dieron 16 notas, 1.2 dio cuatro con distintas tomas. Guardado habitual sin cambios. El exportador 00ecea0 coincidió en 16 voces. El SDK rechazó 17. Interfaz y macOS sin verificar. Se reabrieron melodía y coro añadido con nombre japonés. Interfaz sin probar. [Un tick de solapamiento a 960 PPQ da dos voces.](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [Dos voces comparten una nota y se puede omitir otra sin voz.](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64, lectura y escritura nativas de Core 5.2 y OSTFP 1.2. 16 casos por formato con cambios de nombre. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#vocal-package) [Orden de enlace en clips desactivados.](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [Letra sin voz y disparadores. Seis comparaciones por formato en Windows x64 con melodía y coro. Sin prueba gráfica ni macOS.](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [Inicio local −480, absoluto 0 y 120.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, duración omitida y notas largas. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, dos combinaciones y finales editados. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-comps) |
| [Intercambio vocal · VPR](../sdk/features/maturity.es.md#scope-exchange-vpr) | ? | ? | ? | ? | SDK CLI · LibreSVIP | Solo CLI independiente. Fuera del proceso v1. |
| [Intercambio vocal · USTX](../sdk/features/maturity.es.md#scope-exchange-ustx) | ? | × | ? | ● | C · USTX 0.6 · voices-v1 / trackIds | Exportar pistas requiere LibreSVIP. Editores sin verificar. En ad382e1 coincidieron dos asignaciones de letra y tres selecciones de voces con la exportación nativa. Prueba temporal de activeLyrics. Guardado habitual sin cambios. Conexión temporal b12365a con dos combinaciones desde Core 6.0 y OSTFP 1.2/2.0. Coinciden la voz principal y todas las voces con la salida nativa. Guardado habitual sin cambios. Conexión temporal b12365a con dos pasadas. Core 6.0 y OSTFP 2.0 dieron 16 notas, 1.2 dio cuatro con distintas tomas. Guardado habitual sin cambios. 00ecea0 coincidió en 513 y 8192 voces. Ida y vuelta con anfitrión temporal y C++20. Interfaz y macOS sin verificar. Exportación nativa cotejada con 1100 y 8192 voces en orden inverso. Coincidieron la salida y los ID de Core 6 y OSTFP 2.0. Se reabrieron melodía y coro añadido con nombre japonés. Interfaz sin probar. [Un tick de solapamiento a 960 PPQ da dos voces.](../examples/sdk/conversion-host/README.md#vocal-source-overlap) USTX verificado con JSON compacto. [Dos voces comparten una nota y se puede omitir otra sin voz.](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64, lectura y escritura nativas de Core 5.2 y OSTFP 1.2. 16 casos por formato con cambios de nombre. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#vocal-package) [Orden de enlace en clips desactivados.](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [Letra sin voz y disparadores. Seis comparaciones por formato en Windows x64 con melodía y coro. Sin prueba gráfica ni macOS.](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [Inicio local −480, absoluto 0 y 120.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, duración omitida y notas largas. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, dos combinaciones y finales editados. Interfaz y macOS sin verificar.](../examples/sdk/conversion-host/README.md#score-comps) |
| [VSQ / UST](../sdk/features/maturity.es.md#scope-legacy-vocal-files) | ? | ? | ? | ? | SDK CLI · LibreSVIP | Solo CLI independiente. Fuera del proceso v1. |
| [Reproducción en editores vocales](../sdk/features/maturity.es.md#scope-vocal-editor-check) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |

Entradas para las 15 rutas añadidas solo en la prueba en memoria. Se usaron el coro de musicxml-playback, el MXL de la prueba y estos ejemplos.

| # | Input → Output | [SDK](../examples/sdk/conversion-host/README.md#format-kinds) |
|---|---|---|
| 4 | SMF 0/1 → OSTFP 1.2/2.0 | [check_midi_project.py](../examples/sdk/conversion-host/check_midi_project.py) · `fixture(fmt)`, `request(fmt, target)` |
| 4 | MusicXML/MXL → OSTFP 1.2/2.0 | [check_notation_project.py](../examples/sdk/conversion-host/check_notation_project.py) · `projectId` |
| 2 | DAWproject → OSTFP 1.2/2.0 | [check_production_daw.py](../examples/sdk/conversion-host/check_production_daw.py) · `local_clip_clock_fixture(content=("beats","seconds"), inherited=True, inline=True)`, `production-daw-v1`, 960 PPQ, `resolveNotes`, `resolveClipTiming`, `preserveEmptyClips` |
| 2 | OSTFP 1.2 / Core 5.2 → DAWproject | `production-daw-v1` / `score-daw-v1` |
| 2 | OSTFP 1.2 → MusicXML/MXL | `notation-project-v1` |
| 1 | OSTFP 1.2 → PDF | [check_adopted_part.py](../examples/sdk/conversion-host/check_adopted_part.py) · `adoptedPart=choice(embedded)` |


<a id="dawproject-tests"></a>
### Pruebas de integración de DAWproject

**Windows x64 · d14e19e1 · OSTFP 1.2 → DAWproject 1.0 → OSTFP 2.0**

Se cambió la primera nota de 60 a 61 en un paquete 1.2 sin grabaciones. Tras guardarlo con código nativo y convertirlo a 2.0 vía DAWproject con el SDK, coincidieron la edición, las otras tres notas, seis puntos de panorama, los niveles y el silencio. Al guardar solo grabaciones en 1.2 se conservaron ambas regiones y el WAV. Sin verificar interfaz, macOS arm64 ni reproducción en DAW externos.

Copia SDK separada. Escritura predeterminada sin cambios. DAW externo sin verificar. Windows x64 · c18a4dd6 sin interfaz, SDK temporal. Coinciden tiempos de notas anidadas y bucles Warps. Relectura de cola vacía. En ambas rutas coinciden los desplazamientos y fundidos de seis regiones a 120/90 BPM. Reapertura nativa de dos pistas con capas anidadas (6 notas) o notas directas (7 en total). Coinciden pista, altura, inicio y duración. 9db97165 sin interfaz, SDK temporal. La reescritura nativa conservó 8 puntos escalonados y 11 lineales de panorama vía JSON y ZIP. 81ffa203 sin interfaz, ZIP temporal. Coincidieron todas las muestras de 8 archivos PCM24 tras volver a guardar. La lectura nativa omite las curvas de volumen. Prueba temporal score-daw-v1 en 81ffa203. Al guardar de nuevo con el código nativo coincidieron 960 PPQ, dos pistas, cuatro clips, cambios de tempo y compás, secciones, cola y velocidades de liberación. Conexión temporal en 81ffa203. Tras guardar de nuevo con el código nativo coincidieron tres pistas, dos cortes, bytes WAV, fundidos, niveles y panorama. Cambiaron los nombres de región. Una copia temporal con dos casos adicionales guardó las 89 rutas. El lector nativo abrió 1.2 para editar tres pistas y dos regiones. Para 2.0 mostró el resumen. Conexión temporal en d14e19e1. Con tres casos nuevos se probaron 90 rutas. Tras editar y guardar 1.2 con el lector nativo se conservaron el cambio 60→61, seis puntos de panorama, el WAV y dos regiones vía DAWproject. Las acciones habituales siguen siendo nativas. Conexión temporal en d14e19e1 con 90 rutas. Tras editar una nota en 1.2, el SDK conservó el bus silenciado a −3 dB, el retorno a −7 dB y dos envíos. El guardado nativo de DAWproject perdió buses y envíos. Conexión temporal d14e19e1, 90 rutas. Con Stretch local, diferencia máxima de una unidad PCM24 respecto a la exportación nativa en 26 400 muestras por modo de tono. Guardado habitual sin cambios. La exportación nativa imprimió silencio en regiones editadas y silenciadas. El silencio del SDK es reversible. No cambiar automáticamente para ocultar audio. `silenceMutedPrints` El silencio opcional coincidió con la salida nativa en 26 400 muestras por modo de tono. Pueden quedar WAV compartidos y regiones sin procesar. No garantiza eliminar audio. Solo audio: 1 pista, 2 regiones, 0 notas. Al guardar DAWproject de forma nativa se conservaron WAV, panorama, reloj y silencio hasta el tick 7680. 1.2 editable. Conexión temporal de 90 rutas. Guardado habitual sin cambios. Con allowNoteOnly, al guardar DAWproject de forma nativa se conservaron 4 notas, 2 curvas de panorama, niveles y silencio. 1.2 editable. Conexión temporal d14e19e1 de 90 rutas. Guardado habitual sin cambios.

<a id="ostfp"></a><a id="area-files"></a>
## Partituras y proyectos

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Entrada y salida de partituras y proyectos](../sdk/features/maturity.es.md#scope-score-io) | ● | ● | ● | ● | Abrir partitura o paquete y consultar versiones y resumen [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Abrir no garantiza editar todos los campos. |
| ↳ Recurso local | ? | ● | ● | ● | Verificar un recurso local elegido sin acceder a su URI A `README.md:5`<br>Verificar archivo local → comparar los bytes elegidos. Sin hash no se confirma la identidad. · B `SdkScoreOverview.cpp:659` | Solo la operación indicada |
| ↳ WAV guardado | ? | ● | ? | ● | Guardar una alternativa WAV verificada A `HANDOFF.md:25` | Solo la operación indicada |
| ↳ Punto de control | ? | ● | ● | ● | Recuperar un punto de control de un proyecto candidato A `README.md:39` · B README.md:28 | Solo la operación indicada |
| ↳ Interchange | ? | ? | ● | ● | Extraer el original Interchange verificado de OSTFP 1.4 sin abrir una URI · B `sdk_writer.py:661` | Solo la operación indicada |
| ↳ OSTFP 1.4 | ? | ? | ● | ● | OSTFP 1.4 → diagnóstico sin reparación automática · B `sdk_writer.py:231` | Solo la operación indicada |
| ↳ OSTFP 2.0 | ? | ? | ● | ● | OSTFP 2.0 → seis comprobaciones orientativas por operación · B `sdk_writer.py:293` | Solo la operación indicada |
| [Diagnóstico de vínculo duplicado](../sdk/features/maturity.es.md#scope-manifest-duplicate-diagnostic) | ? | ? | ? | ? | Consultar manifiestos rechazados sin abrir el proyecto A `HANDOFF.md:19` | Solo diagnóstico general. Duplicados sin verificar. |
| [Package C · comprobación previa](../sdk/features/maturity.es.md#scope-native-package) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Package C · informe ampliado](../sdk/features/maturity.es.md#scope-package-report) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Lectura OSTFP · C++](../sdk/features/maturity.es.md#scope-native-package-languages) | ● | ● | ● | ● | Extraer los bytes originales de la partitura [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · A `README.md:43`<br>Extraer un WAV incluido según el manifiesto [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · A `README.md:46` · B README.md:32,35 | C++ · ZIP32 |
| [Rust · lectura OSTFP](../sdk/features/maturity.es.md#scope-rust) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Rust · compatibilidad binaria vía Package C](../sdk/features/maturity.es.md#scope-rust-package-c-binary) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Crate de Rust · ABI del compilador](../sdk/features/maturity.es.md#scope-rust-abi) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Biblioteca Rust · lector de partitura intercambiable](../sdk/features/maturity.es.md#scope-rust-score-c-abi) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [OSTF Lite](../sdk/features/maturity.es.md#scope-lite) | ? | ● | ● | ● | Expandir Lite y revisar la conversión desde Core A `README.md:29`<br>Core u OSTFP → revisar pérdidas o rechazo antes de guardar la copia Lite · B `sdk_writer.py:454` | Revisar pérdidas al guardar |
| [Intervalos de notas Lite](../sdk/features/maturity.es.md#scope-lite-window) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Estado de complementos en OSTFP](../sdk/features/maturity.es.md#scope-plugin-state) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Comprobación previa de restauración](../sdk/features/maturity.es.md#scope-restore) | ? | ◐ | ? | ◐ | Evaluar la restauración del dispositivo y el preajuste. Aplicación y reproducción sin verificar A `SDK_REPLACEMENT_AUDIT.md:23` | Aplicación física sin verificar |
| [Aplicación del estado del complemento](../sdk/features/maturity.es.md#scope-restore-host) | — | — | — | — | A cargo del host | Responsabilidad del host |
| [Verificación de PCM](../sdk/features/maturity.es.md#scope-pcm) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Auditoría PCM y calidad perceptiva](../sdk/features/maturity.es.md#scope-pcm-quality) | — | — | — | — | SDK | Fuera del contrato SDK |
| [Entrada MIDI externa](../sdk/features/maturity.es.md#scope-midi-device) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="score"></a><a id="area-midi-editing"></a>
## Piano roll y edición MIDI

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Edición de velocidad de notas](../sdk/features/maturity.es.md#scope-tool-velocity) | ● | ● | ● | ● | Validar propuestas de velocidad para notas seleccionadas [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` · B README.md:46 | VST3 · Solo la operación indicada |
| [División de notas](../sdk/features/maturity.es.md#scope-tool-split) | ● | ● | ● | ● | Validar Note Split y deshacer en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` · B README.md:43 | VST3 · Solo la operación indicada |
| [Intervalos de notas en piano roll](../sdk/features/maturity.es.md#scope-piano-roll-note-read) | ◐ | ◐ | ● | ● | Consultar clips, notas y posiciones en fotogramas [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · A `README.md:56`<br>Consultar intervalos de origen o interpretación en Core 5.4 y 6.0. Notas, MIDI, letra y fonemas requieren 6.0. · B `sdk_writer.py:207` | Consulta de rango solo en B |
| [Inserción de notas en un clip vacío](../sdk/features/maturity.es.md#scope-piano-roll-note-place) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Cambio de control (CC)](../sdk/features/maturity.es.md#scope-midi-edit-cc) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Cambio de programa (PC)](../sdk/features/maturity.es.md#scope-midi-edit-pc) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Inflexión de tono](../sdk/features/maturity.es.md#scope-midi-edit-bend) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Presión de canal](../sdk/features/maturity.es.md#scope-midi-edit-channel-pressure) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Presión polifónica](../sdk/features/maturity.es.md#scope-midi-edit-poly-pressure) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Mover, redimensionar y eliminar notas](../sdk/features/maturity.es.md#scope-piano-roll-general-edit) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |
| [Propuestas Tools de piano roll y MIDI](../sdk/features/maturity.es.md#scope-midi-tool-value-transport) | ? | ? | ? | ? | Por verificar · Studio → SDK → MIDI | Sin llamada documentada |

<a id="area-notation"></a>
## Notación y edición

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Análisis de acordes y escalas](../sdk/features/maturity.es.md#scope-theory) | ? | ? | ? | ● | C · Fit · SDK scale plan · `tests/sdk_conversion.py` | Node 24.24.0. Informe de solo lectura Core 6 / OSTFP 2. Sin Clip Choices. |
| [Diseño de partituras](../sdk/features/maturity.es.md#scope-layout) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Notación de una voz](../sdk/features/maturity.es.md#scope-melody) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Notación ampliada](../sdk/features/maturity.es.md#scope-notation-options) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Pentagramas, barras y silencios de piano](../sdk/features/maturity.es.md#scope-piano-staff) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Agrupación métrica](../sdk/features/maturity.es.md#scope-meter) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Silencios de varios compases](../sdk/features/maturity.es.md#scope-notation) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Sugerencias de silencios múltiples](../sdk/features/maturity.es.md#scope-rest-hints) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Edición de notas y acordes](../sdk/features/maturity.es.md#scope-chords) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Edición de frases](../sdk/features/maturity.es.md#scope-phrase) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| ↳ Copia de frase | ? | ● | ● | ● | Crear una copia de frase con clips seleccionados A `HANDOFF.md:77` · B README.md:21 | Solo la operación indicada |
| [Cuantización rítmica](../sdk/features/maturity.es.md#scope-quantize) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Seguimiento de la reproducción](../sdk/features/maturity.es.md#scope-playback) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Seguimiento visual en DAW](../sdk/features/maturity.es.md#scope-playback-verification) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-arrangement"></a>
## Generación musical por parte

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Progresión de cuatro compases](../sdk/features/maturity.es.md#scope-gen-chords) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cadencias y variantes](../sdk/features/maturity.es.md#scope-gen-ending) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Melodía de un compás](../sdk/features/maturity.es.md#scope-gen-lead) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Bajo de fundamental y quinta](../sdk/features/maturity.es.md#scope-gen-bass) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Bombo, caja y charles](../sdk/features/maturity.es.md#scope-gen-drums) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Tres partes en un compás](../sdk/features/maturity.es.md#scope-gen-phrase) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-composition"></a>
## Arreglos de varios compases

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Frase de dos compases](../sdk/features/maturity.es.md#scope-gen-two) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cuatro compases con acordes y tres partes](../sdk/features/maturity.es.md#scope-gen-four) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cuatro compases tras la introducción](../sdk/features/maturity.es.md#scope-gen-intro) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Secciones y reparto de pistas](../sdk/features/maturity.es.md#scope-gen-layout) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Repetición y variación de motivos](../sdk/features/maturity.es.md#scope-gen-motif) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Silencios, contratiempos y duración](../sdk/features/maturity.es.md#scope-gen-gates) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Cambios de compás y acordes internos](../sdk/features/maturity.es.md#scope-gen-groups) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Swing y redobles de batería](../sdk/features/maturity.es.md#scope-groove) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-regeneration"></a>
## Regeneración selectiva

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Relleno alrededor de una nota](../sdk/features/maturity.es.md#scope-gen-infill) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Melodía y bajo con notas sostenidas](../sdk/features/maturity.es.md#scope-gen-duet) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Regenerar la melodía del puente](../sdk/features/maturity.es.md#scope-gen-bridge) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |
| [Nuevo bajo para una melodía guardada](../sdk/features/maturity.es.md#scope-gen-retry) | ? | ? | ? | ? | Por verificar · Studio → SDK → Core | Sin llamada documentada |

<a id="area-generation-review"></a>
## Comparación, escucha y adopción

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Comparar y aplicar dos arreglos](../sdk/features/maturity.es.md#scope-arrangement) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Preparar la escucha de una frase](../sdk/features/maturity.es.md#scope-gen-audition) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Canción completa a partir de texto](../sdk/features/maturity.es.md#scope-gen-full-song) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Comparar una versión anterior](../sdk/features/maturity.es.md#scope-gen-recall) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Diagnósticos de candidatos](../sdk/features/maturity.es.md#scope-validation) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Aceptación de candidatos](../sdk/features/maturity.es.md#scope-adoption) | — | — | — | — | A cargo del host | Responsabilidad del host |
| [Conexión a IA externa y DAW](../sdk/features/maturity.es.md#scope-arrangement-verification) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |
| [Escucha del acompañamiento en DAW](../sdk/features/maturity.es.md#scope-groove-verification) | ? | ? | ? | ? | Por verificar · Studio → SDK → Apply / Undo | Sin llamada documentada |

<a id="studio-b"></a><a id="area-transport"></a>
## Transporte, tempo y compás

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Reproducción, parada, búsqueda y bucle (control por fotogramas)](../sdk/features/maturity.es.md#scope-transport-frame-control) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| ↳ Inicio MIDI | ? | ● | ● | ● | Consultar el estado MIDI al iniciar una visita. Saltos arbitrarios sin verificar A `README.md:35` · B README.md:24 | Solo la operación indicada |
| [Salida de audio y restauración tras búsqueda](../sdk/features/maturity.es.md#scope-transport-device-playback) | — | — | — | — | A cargo del host · B README.md:50 | Consultar el estado MIDI al iniciar una visita. Saltos arbitrarios sin verificar A `README.md:35` |
| [Mapas Core de tempo y compás](../sdk/features/maturity.es.md#scope-core-tempo-meter-map) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo y compás → BPM exactos y grupos de pulsos · B `sdk_writer.py:277` | Solo mapa guardado |
| ↳ Fotograma → Tick | ? | ? | ● | ● | Fotograma de reproducción → tick exacto de origen según la repetición · B `sdk_writer.py:123` | Solo la operación indicada |
| [Consulta de capacidades locales](../sdk/features/maturity.es.md#scope-external-session) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Rutas de escucha por carril global](../sdk/features/maturity.es.md#scope-global-lane-audition-routes) | ? | ? | ? | ? | Ejemplo de referencia | Sin verificar en Studio |

<a id="dsp"></a><a id="area-sound"></a>
## Instrumentos y DSP

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Keys · síntesis por bloques](../sdk/features/maturity.es.md#scope-keys) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [OSTF Synth · instrumento CLAP](../sdk/features/maturity.es.md#scope-instrument-clap) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Keys · plazos en tiempo real](../sdk/features/maturity.es.md#scope-keys-deadline) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Sintetizador sinusoidal](../sdk/features/maturity.es.md#scope-sine) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [DSP en serie sin conexión](../sdk/features/maturity.es.md#scope-serial) | ? | ● | ? | ● | Renderizar un grafo en serie a WAV sin conexión con Python A `sdk_writer.py:361` | Solo WAV sin conexión |
| [Portable DSP · ABI de C](../sdk/features/maturity.es.md#scope-native-dsp) | ? | ? | ? | ? | Referencia · A `SDK_REPLACEMENT_AUDIT.md:65` | Procesar bloques mediante la ABI de C de Portable DSP |
| [DSP · reproducción en tiempo real](../sdk/features/maturity.es.md#scope-dsp-realtime) | × | × | × | × | Procesar efectos y medidores en tiempo real en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Implementación de Studio |
| [Procesamiento DSP por bloques](../sdk/features/maturity.es.md#scope-dsp) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Filtros y ecualización](../sdk/features/maturity.es.md#scope-filters) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Dinámica](../sdk/features/maturity.es.md#scope-dynamics) | ? | ◐ | ? | ◐ | Comprimir sin conexión con otro WAV como detector A `HANDOFF.md:59` | Solo cadena lateral |
| [Retardo estéreo](../sdk/features/maturity.es.md#scope-delay) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Reverberación sin conexión](../sdk/features/maturity.es.md#scope-reverb) | × | × | × | × | Reverberación en vivo. Los planes Room y Plate del SDK usan otra ruta [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · A `SDK_REPLACEMENT_AUDIT.md:25` | Implementación de Studio |
| [Sonoridad y espectro](../sdk/features/maturity.es.md#scope-meters) | × | × | × | × | Procesar efectos y medidores en tiempo real en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Implementación de Studio |
| [Grabación multicanal externa](../sdk/features/maturity.es.md#scope-audio-device) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="pitch"></a><a id="area-pitch"></a>
## Tono y edición de audio

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Procesamiento de tono sin conexión](../sdk/features/maturity.es.md#scope-pitch) | ? | ? | ● | ● | B · Una nota → copia WAV<br>Windows x64 a 16/44.1/48 kHz. PCM idéntico y diferencia de mediana de hasta 1e-8 Hz. Sin prueba auditiva ni de interfaz. `HANDOFF.md` · `tests/sdk_pitch.py` | Requiere una nota con tono continuo · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| ↳ Cambio de tono habitual | × | × | × | × | Cambiar tono con AudioPitchWarp. offline-pitch-v1 sin confirmar [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` | Implementación de Studio |
| [Edición de intervalos de audio](../sdk/features/maturity.es.md#scope-audio-editing) | ? | ? | ? | ? | B · SDK pitch | Exportar no modifica el clip original. |
| [Renderizado de deformación temporal](../sdk/features/maturity.es.md#scope-warp-render) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | Solo exportación DAWproject. Conservar tono requiere clip_stretch. Sin prueba en vivo. |
| [Recorte y extensión de curvas de tono](../sdk/features/maturity.es.md#scope-curve) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Escucha comparativa de tono](../sdk/features/maturity.es.md#scope-audition) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Evaluación auditiva de tono](../sdk/features/maturity.es.md#scope-audition-verification) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Recorte y movimiento de clips de audio](../sdk/features/maturity.es.md#scope-native-audio-region-edit) | ? | ? | ● | ● | Mover región → cambiar el tick inicial en una copia · B `sdk_writer.py:61`<br>Recortar región → fijar primer fotograma y longitud en una copia · B `sdk_writer.py:63` | Solo copia. Los medios o dispositivos pueden impedirla. |
| ↳ Posición WAV | ? | ? | ● | ● | ID de región y tick → posición en el WAV (native o fit). No confirma que suene. · B `sdk_writer.py:143` | Solo la operación indicada |
| [Selección de Comp de audio para una visita](../sdk/features/maturity.es.md#scope-audio-visit-comp-selection) | ? | ? | ● | ● | Una repetición → elegir Comp, silencio o selección predeterminada en una copia · B `sdk_writer.py:68`<br>Revisar cambios por repetición y rutas de cadena lateral · B `sdk_writer.py:785` | Solo la operación indicada |

<a id="singing"></a><a id="studio-voice"></a><a id="area-voice"></a>
## Síntesis vocal, pronunciación y reparto

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Escucha de IPA en WAV](../sdk/features/maturity.es.md#scope-singing) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 | B reproduce PCM preparado. Vista WAV sin verificar. |
| ↳ Canto MIDI | × | × | × | × | Sintetizar canto con Singer de Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · A `Singer.cpp:17` | Implementación de Studio · B `docs/SDK_SINGER.md` |
| ↳ Síntesis SDK | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Requiere fonemas temporizados y Python. Una voz por instancia. |
| [Frase japonesa a dos voces](../sdk/features/maturity.es.md#scope-singing-phrase) | ? | ? | ? | ? | B · mixed.ostf | Dos voces por separado no verifican este ejemplo. |
| [IPA manual en cinco idiomas](../sdk/features/maturity.es.md#scope-singing-ipa-languages) | ? | ? | ? | ? | B · mixed.ostf | Dos voces por separado no verifican este ejemplo. |
| [Pronunciación automática de la letra](../sdk/features/maturity.es.md#scope-singing-auto-pronunciation) | ? | ? | ? | ? | B · render_voice.py | Requiere fonemas temporizados. Pronunciación automática sin verificar. |
| [Cantante y fuente de voz por parte](../sdk/features/maturity.es.md#scope-voice-binding) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | Una voz por instancia. Dos voces probadas por separado. |
| [Intercambio MIDI vocal](../sdk/features/maturity.es.md#scope-vocal-midi) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Tocar sílabas IPA en C++](../sdk/features/maturity.es.md#scope-native-vowels) | ? | ? | ? | ? | Ejemplo de referencia | Sin verificar en Studio |

<a id="area-voice-expression"></a>
## Expresión vocal y pruebas de escucha

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Transiciones de tono entre notas](../sdk/features/maturity.es.md#scope-singing-pitch) | ? | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Vibrato según la duración vocálica](../sdk/features/maturity.es.md#scope-singing-vibrato) | ? | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Final de vocal antes de un silencio](../sdk/features/maturity.es.md#scope-singing-release) | ? | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Sibilantes simultáneas en un dúo](../sdk/features/maturity.es.md#scope-singing-deess) | ? | ? | ? | ? | Por verificar · Studio → render_voice.py | Sin llamada documentada |
| [Inteligibilidad y naturalidad](../sdk/features/maturity.es.md#scope-singing-quality) | ? | ? | ? | ? | B · PCM | La coincidencia PCM no determina la inteligibilidad. |

<a id="area-voice-host"></a>
## Integración vocal, reproducción y resíntesis

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Motor interno de canto en Python](../sdk/features/maturity.es.md#scope-singing-internal) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 · render_voice.py | B usa el proceso externo. API interna directa sin verificar. |
| [Motores de canto externos](../sdk/features/maturity.es.md#scope-singing-host) | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 · `src/plugins/instruments/SdkSinger.h:94` | Se requieren Python, el proceso del SDK y sus recursos. El ZIP integrado no basta. `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94` |
| [Reproducción vocal desde OSTFP](../sdk/features/maturity.es.md#scope-voice-archive) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Reproducir un tramo guardado](../sdk/features/maturity.es.md#scope-singing-stored-range) | ? | ? | ◐ | ◐ | B · OSTFPCM1 · `docs/SDK_SINGER.md` | Posición absoluta y salto. API de intervalos sin verificar. |
| [Reproducción vocal híbrida](../sdk/features/maturity.es.md#scope-hybrid) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Resíntesis vocal parcial](../sdk/features/maturity.es.md#scope-refresh-host) | ? | ? | ? | ? | B · SDK render · `docs/SDK_SINGER.md` | Cambiar notas o tempo requiere resíntesis. Actualización parcial sin verificar. |
| [Transferencia parcial por voz](../sdk/features/maturity.es.md#scope-stem-session) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Intercambio de pistas vocales](../sdk/features/maturity.es.md#scope-vocals) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [DAW, complementos y tiempo real](../sdk/features/maturity.es.md#scope-singing-host-verification) | ? | ? | ◐ | ◐ | B · VST3 → PreviewTransport → Master<br>Windows x64 y Python 3.12.16. Dos voces por separado coincidieron byte a byte. Tras restaurar VST3 y desplazar la reproducción, ambos canales coincidieron con error de hasta 1e-7 a 44.1/48/96 kHz. Sin prueba física ni de plazos. `docs/SDK_SINGER.md` · `src/app/Main.cpp:276` | Solo prueba sin conexión. Sin salida física ni plazos verificados. |

<a id="area-analysis"></a>
## Análisis de audio, voz y letras

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Ataques por cambios de nivel](../sdk/features/maturity.es.md#scope-onset-level) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Desfase de ataque por instrumento](../sdk/features/maturity.es.md#scope-onsets) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Repetición de nota y resonancia](../sdk/features/maturity.es.md#scope-onset-repeat) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Tempo por intervalos entre ataques](../sdk/features/maturity.es.md#scope-analysis-tempo) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Altura y periodicidad de una nota](../sdk/features/maturity.es.md#scope-analysis-tone) | × | × | ◐ | ◐ | Analizar el tono con el detector de Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · A `AudioPitchAnalysis.h:10` · B `SdkPitch.cpp:28` | B mide una nota sostenida para exportar. |
| [Capa de revisión de propuestas](../sdk/features/maturity.es.md#scope-analysis-guide) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Análisis continuo por bloques](../sdk/features/maturity.es.md#scope-analysis-blocks) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Transcripción de voz hablada en WAV](../sdk/features/maturity.es.md#scope-speech-text) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Localizar palabras en la grabación](../sdk/features/maturity.es.md#scope-speech-words) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Extraer la letra del canto](../sdk/features/maturity.es.md#scope-singing-transcription) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Sincronizar una letra existente](../sdk/features/maturity.es.md#scope-lyrics-align) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Exportar texto sincronizado a LRC](../sdk/features/maturity.es.md#scope-lyrics-lrc) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Solicitudes externas de análisis](../sdk/features/maturity.es.md#scope-analysis-external) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |

<a id="area-noise"></a>
## Detección y reducción de ruido

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Picos espectrales y zumbido](../sdk/features/maturity.es.md#scope-spectrum-check) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Potencia por banda frente al ruido de sala](../sdk/features/maturity.es.md#scope-noise-profile) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Sonoridad antes y después de la limpieza](../sdk/features/maturity.es.md#scope-loudness-check) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Correlación estéreo y compatibilidad mono](../sdk/features/maturity.es.md#scope-stereo-check) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Errores de tono con ruido blanco](../sdk/features/maturity.es.md#scope-white-noise-pitch) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Corrección de tono estimado con ruido correlacionado](../sdk/features/maturity.es.md#scope-correlated-noise-pitch) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |
| [Reducción automática de ruido con salida de audio](../sdk/features/maturity.es.md#scope-noise-reduction) | ? | ? | ? | ? | Por verificar · Studio → SDK → PCM | Sin llamada documentada |

<a id="separation"></a><a id="area-separation"></a>
## Separación de fuentes y exportación WAV

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Sonidos sostenidos y ataques (HPSS)](../sdk/features/maturity.es.md#scope-hpss) | ? | ? | ? | ? | Referencia · A `SDK_REPLACEMENT_AUDIT.md:28` | Separar componentes armónicos y percusivos con HPSS |
| [Extracción por altura y señal residual](../sdk/features/maturity.es.md#scope-guided) | ? | ? | ? | ? | Referencia · A `LocalStemAnalysis.h:8` | Extraer un tono guiado con pitch-comb |
| [Ajuste de la guía de extracción](../sdk/features/maturity.es.md#scope-guide-refine) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Exportación de estimaciones a WAV](../sdk/features/maturity.es.md#scope-separation-wav) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Separación con canales independientes](../sdk/features/maturity.es.md#scope-planar) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Separación por bloques y reapertura](../sdk/features/maturity.es.md#scope-separation-host) | ? | ? | ? | ? | Por verificar · Studio → SDK | Sin llamada documentada |
| [Separación por instrumento](../sdk/features/maturity.es.md#scope-stems) | × | × | × | × | Separar instrumentos con StemSeparator de Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · A `StemSeparator.cpp:6` | HPSS separa componentes, no instrumentos. |

<a id="tools"></a><a id="area-tools"></a>
## Detección y negociación de Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Negociación Tools · TypeScript / JS](../sdk/features/maturity.es.md#scope-negotiation) | ● | ● | ● | ● | main README.md:18 · A README.md:61 · B README.md:47 · negotiateDraftTool | VST3 · Solo la operación indicada |
| [Negociación Tools · Python](../sdk/features/maturity.es.md#scope-python-tools) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Detección y carga de complementos](../sdk/features/maturity.es.md#scope-tools-runtime) | ● | ● | ● | ● | Descubrir herramientas VST3 y solicitar propuestas de edición [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | VST3 · Solo la operación indicada |
| [Autorización de cambios de Tools](../sdk/features/maturity.es.md#scope-tools-approval) | — | — | — | — | A cargo del host | Validar propuestas de velocidad para notas seleccionadas [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` |
| [Detección e inicio de Tools](../sdk/features/maturity.es.md#scope-tool-start) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |

<a id="area-score-tools"></a>
## Edición y guardado con Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Adición de escalas](../sdk/features/maturity.es.md#scope-tool-scale) | ● | ● | ● | ● | Proponer una escala para un compás. Studio gestiona sustitución y borrado [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · A `README.md:63` · B README.md:49 | VST3 · Solo la operación indicada |
| [Aplicación, guardado y deshacer](../sdk/features/maturity.es.md#scope-tool-save) | ◐ | ◐ | ◐ | ◐ | Validar Note Split y deshacer en Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` | Solo deshacer Note Split. Guardado general sin verificar. |
| [Escucha MIDI y selección de toma](../sdk/features/maturity.es.md#scope-tool-take) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| ↳ Tomas guardadas | ? | ● | ● | ● | Revisar tomas y clips elegidos A `README.md:31` · B README.md:20 | Solo la operación indicada |

<a id="area-project-sync"></a>
## Sincronización del proyecto con Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Project Sync · avisos de cambios](../sdk/features/maturity.es.md#scope-sync-view) | ? | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Permisos y actualización en segundo plano](../sdk/features/maturity.es.md#scope-sync-grants) | ? | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Deshacer y avisos tardíos](../sdk/features/maturity.es.md#scope-sync-undo) | ? | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Reapertura y conflictos al guardar](../sdk/features/maturity.es.md#scope-sync-save) | ? | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |
| [Pruebas en DAW independientes](../sdk/features/maturity.es.md#scope-sync-daw) | ? | ? | ? | ? | Por verificar · Studio → Project Sync | Sin llamada documentada |

<a id="area-plugin-control"></a>
## Control de complementos desde Tools

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Lectura de parámetros](../sdk/features/maturity.es.md#scope-param-list) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Cambios de parámetros en vivo](../sdk/features/maturity.es.md#scope-param-write) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Avisos de cambios de parámetros](../sdk/features/maturity.es.md#scope-param-notify) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Automatización por bloque](../sdk/features/maturity.es.md#scope-param-block) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Edición de puntos guardados](../sdk/features/maturity.es.md#scope-param-points) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Control de varias instancias](../sdk/features/maturity.es.md#scope-param-pair) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Guardado y restauración del estado](../sdk/features/maturity.es.md#scope-param-state) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Cambios por lotes en Global Mix](../sdk/features/maturity.es.md#scope-param-mix) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Consulta y orden de efectos](../sdk/features/maturity.es.md#scope-chain-order) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Inserción de efectos](../sdk/features/maturity.es.md#scope-chain-add) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Eliminación de efectos](../sdk/features/maturity.es.md#scope-chain-remove) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Sustitución y recuperación](../sdk/features/maturity.es.md#scope-chain-replace) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |
| [Control desde aplicaciones externas](../sdk/features/maturity.es.md#scope-tools-client) | ? | ? | ? | ? | Por verificar · Studio → OSTF Tools → plug-in | Sin llamada documentada |

<a id="area-plugin-formats"></a>
## Compatibilidad por formato de complemento

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Anfitrión VST3](../sdk/features/maturity.es.md#scope-hosts) | ◐ | ◐ | ◐ | ◐ | Descubrir herramientas VST3 y solicitar propuestas de edición [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Solo recepción de propuestas. |
| [Anfitrión CLAP](../sdk/features/maturity.es.md#scope-clap) | ? | ? | ? | ? | Referencia · A `SdkToolProposals.cpp:23` | Recibir propuestas por CLAP o AUv3 |
| [Anfitrión AUv3](../sdk/features/maturity.es.md#scope-au) | ? | ? | ? | ? | Referencia · A `SdkToolProposals.cpp:23` | Recibir propuestas por CLAP o AUv3 |
| [Anfitrión AUv2](../sdk/features/maturity.es.md#scope-auv2) | ? | ? | ? | ? | Sin verificar | Sin llamada documentada |
| [Adaptador AAX](../sdk/features/maturity.es.md#scope-aax) | — | — | — | — | SDK | Fuera del contrato SDK |

<a id="area-network"></a>
## Colaboración en red

● SDK conectado · ◐ parcial · × sin SDK en esta ruta · ? sin verificar · — fuera del alcance

| Función | main | A | B | C | Ruta y evidencia | Motivo o límite |
|---|:---:|:---:|:---:|:---:|---|---|
| [Transferencia por rangos](../sdk/features/maturity.es.md#scope-exchange-ranges) | ? | ● | ● | ● | Intercambiar elementos mediante archivos, sin transporte de red A `README.md:25`<br>Intercambio → cotejar respuestas con la solicitud verificada y reconstruir un archivo por rangos · B `sdk_writer.py:605` | Intercambio por archivos. Red sin verificar. |
| [Propuestas y conflictos](../sdk/features/maturity.es.md#scope-exchange-review) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Recuperar el resultado tras un corte](../sdk/features/maturity.es.md#scope-network-recovery) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Historial de Distributed Session 0.7](../sdk/features/maturity.es.md#scope-session-history) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Lectura de Distributed Session 0.8](../sdk/features/maturity.es.md#scope-session-read) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Acceso de participantes](../sdk/features/maturity.es.md#scope-network-access) | — | — | — | — | A cargo del host | Responsabilidad del host |
| [Colaboración entre dos equipos](../sdk/features/maturity.es.md#scope-network-devices) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Reproducción sincronizada](../sdk/features/maturity.es.md#scope-network-playback) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Reanudar una edición con TLS mutuo](../sdk/features/maturity.es.md#scope-network-mtls) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Recuperación automática por HTTPS](../sdk/features/maturity.es.md#scope-network-delivery) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Anfitrión y remitente independientes](../sdk/features/maturity.es.md#scope-network-standalone) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Consultar el progreso](../sdk/features/maturity.es.md#scope-network-status) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
| [Suspender y reanudar el acceso](../sdk/features/maturity.es.md#scope-network-suspend) | ? | ? | ? | ? | Por verificar · Studio → Distributed Session | Sin llamada documentada |
