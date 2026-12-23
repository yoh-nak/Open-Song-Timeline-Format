# Madurez por función

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← Catálogo](README.es.md) · [Tablas de compatibilidad](compatibility.es.md)

<!-- Generated from sdk/features/daw.json, integration.json and maturity.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[Estado de integración](#integration) · [Cobertura de funciones de una DAW](#daw) · [Madurez y pruebas por función](#details)

<a id="status"></a>
## Resumen de estado

Cada fila evalúa un alcance. Una función estable puede tener extensiones experimentales. Las cifras incluyen límites separados y no miden el porcentaje completado.

**Implementación**  Contrato estable **19** · Soporte limitado **5** · Vista previa **18** · Experimental **20** · Ejemplo de referencia **16**

**Planes y carencias**  Previsto **3** ([Renderizado de deformación temporal](#scope-warp-render) / [Colaboración entre dos equipos](#scope-network-devices) / [Reproducción sincronizada](#scope-network-playback)) · Sin soporte **2** ([Lectura de MXL comprimido](#scope-mxl) / [Separación por instrumento](#scope-stems))

**Pruebas y garantías**  Sin verificar **10** ([Seguimiento visual en DAW](#scope-playback-verification) / [Escáner y conexión a DAW](#scope-recognition-verification) / [Conexión a IA externa y DAW](#scope-arrangement-verification) / [Escucha del acompañamiento en DAW](#scope-groove-verification) / [Evaluación auditiva de tono](#scope-audition-verification) / [Límites de verificación vocal](#scope-singing-host-verification) / [Entrada MIDI externa](#scope-midi-device) / [Grabación multicanal externa](#scope-audio-device) / [Anfitrión AUv2](#scope-auv2) / [Reproducción en editores vocales](#scope-vocal-editor-check)) · Sin garantía **3** ([Crate de Rust · ABI del compilador](#scope-rust-abi) / [Keys · plazos en tiempo real](#scope-keys-deadline) / [DSP · reproducción en tiempo real](#scope-dsp-realtime))

**Responsabilidad y alcance**  Responsabilidad del anfitrión **4** · Fuera de alcance **3** ([Auditoría PCM y calidad perceptiva](#scope-pcm-quality) / [Adaptador AAX](#scope-aax) / [VSQ / UST](#scope-legacy-vocal-files))

<a id="integration"></a>
## Estado de integración

[Conversión de archivos](#area-conversion) · [Partituras y proyectos](#area-files) · [Notación y edición](#area-notation) · [Arreglos y generación](#area-arrangement) · [Instrumentos y DSP](#area-sound) · [Tono y edición de audio](#area-pitch) · [Síntesis vocal](#area-voice) · [Análisis y separación](#area-analysis) · [Tools y anfitriones](#area-tools) · [Colaboración en red](#area-network)

- **DAW · Conectado (3)**　[Entrada y salida de partituras y proyectos](#scope-score-io) · [Detección y ejecución de Tools](#scope-tools-runtime) · [Anfitrión VST3](#scope-hosts)
- **DAW · En desarrollo (3)**　[OSTF Lite](#scope-lite) · [MusicXML 4.0 · importación](#scope-musicxml) · [DSP en serie sin conexión](#scope-serial)
- **DAW · Probado (4)**　[Sintetizador sinusoidal](#scope-sine) · [Procesamiento DSP por bloques](#scope-dsp) · [Filtros y ecualización](#scope-filters) · [Dinámica](#scope-dynamics)
- **Complemento · Host de prueba (5)**　[OSTF Synth · instrumento CLAP](#scope-instrument-clap) · [Detección y ejecución de Tools](#scope-tools-runtime) · [Anfitrión VST3](#scope-hosts) · [Anfitrión CLAP](#scope-clap) · [Anfitrión AUv3](#scope-au)
- **Complemento · Probado (4)**　[Sintetizador sinusoidal](#scope-sine) · [Procesamiento DSP por bloques](#scope-dsp) · [Filtros y ecualización](#scope-filters) · [Dinámica](#scope-dynamics)
- **Dispositivo externo · Salida SO (8)**　[Keys · síntesis por bloques](#scope-keys) · [Keys · plazos en tiempo real](#scope-keys-deadline) · [Portable DSP · ABI de C](#scope-native-dsp) · [DSP · reproducción en tiempo real](#scope-dsp-realtime) · [Procesamiento DSP por bloques](#scope-dsp) · [Dinámica](#scope-dynamics) · [Retardo estéreo](#scope-delay) · [Sonoridad y espectro](#scope-meters)

- Compara los destinos en cada fila. Los enlaces documentan la ruta y el entorno concretos.
- **Probado** indica procesamiento en una DAW real. **Conectado** identifica código público integrado. **En desarrollo** se limita a una compilación de desarrollo. **Host de prueba** indica carga o ejecución en un anfitrión de referencia.
- **Salida SO** indica mediciones WASAPI en Windows, incluso en silencio. El modelo físico, la entrada de micrófono, MIDI real y los plazos requieren pruebas propias.
- **Componente** requiere integración. **Solo ejemplo** ofrece un punto de partida. **Archivo** cubre intercambio. **Por integrar** corresponde al anfitrión. **Sin verificar** indica falta de pruebas. **No disponible** indica que no hay ruta actual. **—** significa que no aplica.
- Se probaron voces sinusoidales VST3, ganancia y filtros CLAP y compresión con cadena lateral. La columna de complementos incluye el alojamiento. Solo se cubren las configuraciones documentadas.

<a id="daw"></a>
## Cobertura de funciones de una DAW

**27 funciones** · Directo **5** · Parcial **10** · Ejemplo **8** · Anfitrión **4**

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
| [Mapas de tempo y compás](conversion.es.md#musicxml-import) | Parcial | Importación estable del tempo inicial de MusicXML 4.0. Los cambios de tempo y compás en SMF se muestran en un ejemplo. | Curvas, sincronización y metrónomo |
| [Edición de clips de audio](../reference/python/archive.md#stage_ostfp_native_audio_region_crop) | Parcial | Prepara movimientos y recortes sin modificar el WAV vinculado. | Forma de onda, fundidos cruzados y confirmación |
| [Selección de tomas](../reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) | Parcial | Propone una toma o silencio para una repetición sin alterar las demás. | Carriles, escucha y empalmes |
| [Estiramiento y ajuste temporal](pitch.es.md#audio-editing) | Anfitrión | El análisis de ventanas es experimental. El ajuste temporal está previsto. | Marcadores y motor de estiramiento |
| [Transposición mono sin conexión](../portable-dsp/FEATURES.tsv) | Directo | Procesa PCM16 mono mediante la ABI de tono. | Selección de intervalos y datos de tono |
| [Deshacer y rehacer](score.es.md#arrangement) | Ejemplo | El ejemplo SQLite recupera el historial de arreglos tras reiniciar. | Historial común de todos los editores |
| [Síntesis de teclado](effects.es.md#keys) | Directo | Keys ABI 1 genera bloques y restaura estado en Windows x64. | Programación MIDI y plazos del dispositivo |
| [Muestreador y pads](../FEATURES.tsv) | Anfitrión | Lee recursos del paquete. Sin muestreador general verificado. | Zonas, capas de velocidad y voces |
| [Mezclador de canales](effects.es.md#dsp-status) | Parcial | Aplica ganancia y suaviza cambios por bloques. | Suma, ley panorámica, solo y silencio |
| [Buses, envíos y cadenas laterales](../reference/python/audio.md#render_portable_dsp_serial) | Parcial | El compresor en serie admite una señal de detección externa. | Rutas de bus, retornos y compensación |
| [Efectos de inserción en serie](../../examples/sdk/serial-dsp/stable.md#serial.es) | Directo | Garantía para cadenas mono y estéreo sin conexión desde el estado inicial de Portable DSP 1.0.0. | Elegir la cadena y aportar búferes |
| [Automatización de parámetros](../reference/python/archive.md#insert_ostfp_device_automation_point) | Parcial | Edita puntos escalonados de dispositivos en ticks de OSTFP. | Grabar gestos, interpolar y programar |
| [Complementos externos](compatibility.es.md#hosts) | Ejemplo | Anfitriones de referencia para configuraciones VST3, CLAP y AUv3 concretas. | Exploración, aislamiento y pruebas por producto |
| [Medición de sonoridad y espectro](../portable-dsp/FEATURES.tsv) | Directo | Medidores C++17 analizan las muestras recibidas. | Elegir puntos de medida y dibujar indicadores |
| [Congelación de pistas](../reference/python/archive.md#stage_draft_track_freeze) | Parcial | La API en borrador guarda audio verificado y conserva el origen. | Renderizar y cambiar la fuente de reproducción |
| [Mezcla final y exportación WAV](compatibility.es.md#formats) | Parcial | El DSP en serie genera PCM. Hay ejemplos de escritura WAV sin conexión. | Renderizar pistas, mezclar buses, gestionar colas y codificar |
| [Exportación por pistas](../../examples/sdk/offline-singing/native-stems.md) | Ejemplo | Ejemplo Node y C# con dos pistas vocales sintetizadas. | Seleccionar y exportar pistas o buses por lotes |
| [Colaboración en red](network.es.md#network-delivery) | Ejemplo | Consulta los rangos guardados y el recibo antes de reenviar una edición WAV. | El anfitrión gestiona altas, emisión de certificados, revocación en vivo y confianza entre equipos. |
| [Intercambio de notas entre proyectos](conversion.es.md#dawproject) | Ejemplo | Ejemplo experimental entre Core, DAWproject y cuatro formatos vocales. Letra y velocidad dependen del formato. | Revisar pérdidas y probar el destino |
| [Reparto vocal y recuperación](singing.es.md#voice-binding) | Ejemplo | Ejemplo AFI de dos voces con resíntesis selectiva y WAV guardados verificados. | Gestionar reparto, fuentes y modo de reproducción |

<a id="details"></a>
## Madurez y pruebas por función

Cada función enlaza a sus pruebas. La clasificación solo cubre la interfaz y el entorno indicados. Texto con asistencia automática.

[Conversión de archivos](#area-conversion) · [Partituras y proyectos](#area-files) · [Notación y edición](#area-notation) · [Arreglos y generación](#area-arrangement) · [Instrumentos y DSP](#area-sound) · [Tono y edición de audio](#area-pitch) · [Síntesis vocal](#area-voice) · [Análisis y separación](#area-analysis) · [Tools y anfitriones](#area-tools) · [Colaboración en red](#area-network)

- El contrato estable solo cubre las interfaces y entradas indicadas. El soporte limitado corresponde a extensiones implementadas. La vista previa puede cambiar. Una versión candidata se prepara para evaluación.
- Experimental indica un prototipo. El ejemplo cubre el flujo mostrado. Previsto requiere un plan explícito. Sin soporte indica que falta una implementación apta.
- Sin verificar indica falta de pruebas. Sin garantía indica que una propiedad como el plazo no se garantiza incluso si se midió. Las tareas del anfitrión y las exclusiones no se cuentan como trabajo pendiente.

<a id="area-conversion"></a>
## Conversión de archivos

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Intercambio de notas DAWproject](conversion.es.md#dawproject)<a id="scope-exchange-dawproject"></a> | **Experimental** | Archivo | Sin verificar | — | Python, 4/4 fijo y un clip por pista. 24 notas con velocidad y ambos XML validados con XSD. Sin audio ni complementos. |
| [Intercambio MusicXML](conversion.es.md#musicxml-io)<a id="scope-musicxml-roundtrip"></a> | **Experimental** | Archivo | Sin verificar | — | CLI Python. 1–8 partes, 1–2 voces por parte. Dos estrofas e idiomas. Ligaduras con puntillo y doble puntillo y acordes de hasta 8 notas de igual duración. Sin extensiones ni repeticiones. |
| [MusicXML 4.0 · importación](conversion.es.md#musicxml-import)<a id="scope-musicxml"></a> | **Contrato estable** | [En desarrollo](../../docs/STUDIO_INTEGRATION.es.md#musicxml) | Sin verificar | — | Entrada sin comprimir. Tempo inicial a Core o una repetición finita con mapa de compases a Core u OSTFP. |
| [Lectura de MXL comprimido](../SCOPE.json)<a id="scope-mxl"></a> | **Sin soporte** | No disponible | No disponible | — | El importador solo acepta MusicXML sin comprimir. |
| [MusicXML 4.0 · Exportación CLI de Python](../../examples/sdk/musicxml-playback/roundtrip.md#guide.es)<a id="scope-xml-export"></a> | **Soporte limitado** | Archivo | Sin verificar | — | De 1 a 8 partes alineadas. Letra escrita o una unidad de texto por nota. Sin fonemas. |
| [Intercambio vocal · SVP](conversion.es.md#svp)<a id="scope-exchange-svp"></a> | **Experimental** | Archivo | Sin verificar | — | Python con LibreSVIP. Ida y vuelta de tres voces con 24 notas y letra. Sin validar afinación ni aplicación. |
| [Intercambio vocal · VSQX](conversion.es.md#vsqx)<a id="scope-exchange-vsqx"></a> | **Experimental** | Archivo | Sin verificar | — | Python con LibreSVIP. Ida y vuelta de tres voces con 24 notas y letra. Sin validar afinación ni aplicación. Especifique el idioma de salida. |
| [Intercambio vocal · VPR](conversion.es.md#vpr)<a id="scope-exchange-vpr"></a> | **Experimental** | Archivo | Sin verificar | — | Python con LibreSVIP. Ida y vuelta de tres voces con 24 notas y letra. Sin validar afinación ni aplicación. Se generan nombres de pista vacíos al leer y se sustituyen. |
| [Intercambio vocal · USTX](conversion.es.md#ustx)<a id="scope-exchange-ustx"></a> | **Experimental** | Archivo | Sin verificar | — | Python con LibreSVIP. Ida y vuelta de tres voces con 24 notas y letra. Sin validar afinación ni aplicación. |
| [VSQ / UST](../../examples/sdk/note-exchange.md#guide.es)<a id="scope-legacy-vocal-files"></a> | **Fuera de alcance** | No disponible | No disponible | — | VSQ y UST antiguos quedan fuera de este conversor. VSQX y USTX son formatos distintos. |
| [Reproducción en editores vocales](../../examples/sdk/note-exchange.md#guide.es)<a id="scope-vocal-editor-check"></a> | **Sin verificar** | Sin verificar | Sin verificar | — | Se cotejaron las notas al reabrir. Falta verificar la carga y síntesis en los productos de destino. |

<a id="area-files"></a>
## Partituras y proyectos

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Entrada y salida de partituras y proyectos](../SCOPE.json)<a id="scope-score-io"></a> | **Contrato estable** | [Conectado](../../docs/STUDIO_INTEGRATION.es.md#ostfp) | Sin verificar | — | TypeScript y Python. La garantía solo cubre los nueve contratos del SDK 1.0. |
| [Package C · comprobación previa](../FEATURES.tsv)<a id="scope-native-package"></a> | **Contrato estable** | Componente | Sin verificar | — | La ABI 1 verifica el archivo y los recursos aportados y devuelve un resumen validado. |
| [Package C · informe ampliado](../SCOPE.json)<a id="scope-package-report"></a> | **Contrato estable** | Componente | Sin verificar | — | ABI 1 informa del estado de cada operación, los recursos externos verificados y las referencias de audio conservado que pudo resolver. |
| [Lectura OSTFP · C++](../cpp/README.md#ostfp-stable-reading)<a id="scope-native-package-languages"></a> | **Contrato estable** | Componente | Sin verificar | — | Contrato de lectura C++17 para pares ZIP32 compatibles y rutas ASCII. |
| [Rust · lectura OSTFP](../rust/README.md)<a id="scope-rust"></a> | **Contrato estable** | Componente | Sin verificar | — | Contrato de código de solo lectura para pares de versiones admitidos en ZIP32 con rutas ASCII. |
| [Rust · compatibilidad binaria vía Package C](../../examples/sdk/package-c-rust/README.md)<a id="scope-rust-package-c-binary"></a> | **Contrato estable** | Componente | Sin verificar | — | En Windows x64, el mismo ejecutable puede verificar OSTFP con distintas DLL compatibles de Package C ABI 1. |
| [Crate de Rust · ABI del compilador](../rust/README.md#package-c-binary-boundary)<a id="scope-rust-abi"></a> | **Sin garantía** | — | — | — | Rust 1.85.1 y 1.86.0 rechazan el .rlib de la otra versión. Recompila con la misma versión o usa la ABI de C de la DLL. |
| [Biblioteca Rust · lector de partitura intercambiable](../rust/score-c-abi/README.md)<a id="scope-rust-score-c-abi"></a> | **Ejemplo de referencia** | Componente | Sin verificar | — | El cliente de la revisión fija y las bibliotecas actuales se verificaron mediante la ABI de C en Windows x64, Linux x64, macOS arm64. |
| [OSTF Lite](../reference/README.es.md#lite-stable-scope)<a id="scope-lite"></a> | **Contrato estable** | [En desarrollo](../../docs/STUDIO_INTEGRATION.es.md#score) | Sin verificar | — | Conversión de Lite 1.0 a Core y exportación acotada desde Core y OSTFP en TypeScript, JavaScript y Python. Revisa las omisiones antes de guardar. |
| [Intervalos de notas Lite](../API_REFERENCE.md#read-a-lite-note-window)<a id="scope-lite-window"></a> | **Contrato estable** | Componente | Sin verificar | — | TypeScript, JavaScript y Python devuelven las notas completas que se solapan con un intervalo semiabierto de ticks de Lite 1.0.0. |
| [Estado de complementos en OSTFP](../typescript/FEATURES.tsv)<a id="scope-plugin-state"></a> | **Contrato estable** | Componente | Componente | — | Sustituye y vuelve a leer un estado local VST3, CLAP o AU con vínculo exclusivo. |
| [Comprobación previa de restauración](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-restore"></a> | **Contrato estable** | Componente | Componente | — | Comprueba archivo, dispositivo, motor y estado. Devuelve blocked o requires-check y los motivos. |
| [Aplicación del estado del complemento](../SCOPE.json)<a id="scope-restore-host"></a> | **Responsabilidad del anfitrión** | Por integrar | Por integrar | — | El anfitrión carga el complemento, aplica el estado y verifica la lectura o reproducción. La comprobación previa no confirma el éxito. |
| [Verificación de PCM](../typescript/FEATURES.tsv)<a id="scope-pcm"></a> | **Contrato estable** | Componente | Sin verificar | — | TypeScript, JavaScript y Python verifican el informe guardado, la identidad íntegra de los recursos y su origen dentro o fuera del paquete. |
| [Auditoría PCM y calidad perceptiva](../SCOPE.json)<a id="scope-pcm-quality"></a> | **Fuera de alcance** | — | — | — | La comprobación de pruebas guardadas no califica el sonido ni recalcula PCM. |
| [Entrada MIDI externa](maturity.es.md#daw)<a id="scope-midi-device"></a> | **Sin verificar** | Por integrar | Sin verificar | Sin verificar | Los archivos y eventos simulados no acreditan puertos físicos, marcas de tiempo ni captura en vivo. |

<a id="area-notation"></a>
## Notación y edición

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Diseño de partituras](../score-layout/FEATURES.tsv)<a id="scope-layout"></a> | **Vista previa** | Componente | Sin verificar | Sin verificar | Coordenadas de un pentagrama y compás. Sin garantía de maquetación completa. |
| [Notación de una voz](../../examples/sdk/notation-melody/stable.md#melody.es)<a id="scope-melody"></a> | **Contrato estable** | Componente | Sin verificar | — | TypeScript y Python, 4/4, PPQ 480, corcheas, 1–64 compases. Creación, sustitución y lectura con silencios y ligaduras. 159 casos en Windows x64. |
| [Notación ampliada](../../examples/sdk/notation-melody/voices.md#voices.es)<a id="scope-notation-options"></a> | **Contrato estable** | Componente | Sin verificar | — | Un pentagrama, hasta dos voces y ocho notas por acorde. Cambios de compás, anacrusa, puntillos, tresillos y quintillos. TypeScript y Python, Windows x64, 72 casos. |
| [Pentagramas y barras de piano](../../examples/sdk/notation-melody/staff.md#staff.es)<a id="scope-piano-staff"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | CLI Python. TypeScript verificó barras parciales en 6/8, ligaduras, adornos y OSTFP. Sin DAW ni renderizado. Windows x64 · SDK 1.1.27 + develop |
| [Agrupación métrica](../grouped-meter/FEATURES.tsv)<a id="scope-meter"></a> | **Vista previa** | Componente | Sin verificar | — | Python y JavaScript calculan grupos métricos. Probado en consola de Windows. |
| [Silencios de varios compases](../multi-rests/FEATURES.tsv)<a id="scope-notation"></a> | **Vista previa** | Componente | Sin verificar | — | Silencios agrupados. Apertura y división por tick de reproducción con visitas fijas en una parte. |
| [Sugerencias de silencios múltiples](../typescript/FEATURES.tsv)<a id="scope-rest-hints"></a> | **Vista previa** | Componente | Sin verificar | — | Opción v1 en TypeScript y Python. Las sugerencias conservan la partitura. |
| [Edición de notas y acordes](../FEATURES.tsv)<a id="scope-chords"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Ejemplos de Python para notas y voces de acordes en partituras Core compatibles. |
| [Edición de frases](notation.es.md#delete)<a id="scope-phrase"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Ejemplos Python para una voz. Publicar el ZIP no amplía la garantía del SDK. |
| [Cuantización rítmica](notation.es.md#swing-quantize)<a id="scope-quantize"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Una voz con intensidad y swing. Las posiciones deben caber en la cuadrícula de notación. |
| [Seguimiento de la reproducción](notation.es.md#playhead)<a id="scope-playback"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Relaciona repeticiones con notas de una voz. |
| [Seguimiento visual en DAW](notation.es.md#playhead)<a id="scope-playback-verification"></a> | **Sin verificar** | Sin verificar | Sin verificar | — | No se verificó el seguimiento de notas en la pantalla de una DAW. |
| [Reconocimiento de partituras](notation.es.md#recognition)<a id="scope-recognition"></a> | **Experimental** | Componente | Sin verificar | Sin verificar | Los PDF y PNG producen propuestas y dejan pendientes los elementos ilegibles. [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |
| [Escáner y conexión a DAW](notation.es.md#recognition)<a id="scope-recognition-verification"></a> | **Sin verificar** | Sin verificar | Sin verificar | Sin verificar | Se usaron archivos y escaneos simulados. Faltan pruebas con escáner real y DAW. |

<a id="area-arrangement"></a>
## Arreglos y generación

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Diagnósticos de candidatos](../../examples/sdk/generation-validation/README.md#validation.es)<a id="scope-validation"></a> | **Contrato estable** | Componente | Sin verificar | — | Python y TypeScript conservan el orden, la gravedad y las referencias de siete diagnósticos de candidatos inspeccionados. |
| [Aceptación de candidatos](../../examples/sdk/generation-validation/README.md#validation.es)<a id="scope-adoption"></a> | **Responsabilidad del anfitrión** | Por integrar | Por integrar | — | El anfitrión decide si aplica la propuesta tras revisar los diagnósticos. |
| [Generación de arreglos](score.es.md#arrangement)<a id="scope-arrangement"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | Los anfitriones comparan propuestas y permiten aplicar en lote y deshacer. |
| [Conexión a IA externa y DAW](score.es.md#arrangement)<a id="scope-arrangement-verification"></a> | **Sin verificar** | Sin verificar | Sin verificar | — | Faltan pruebas con un proveedor real y una DAW. |
| [Acompañamiento rítmico](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | Ambos anfitriones verificaron ataques y deshacer con un compás de 6/8. |
| [Escucha del acompañamiento en DAW](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove-verification"></a> | **Sin verificar** | Sin verificar | Sin verificar | — | Sin pruebas de reproducción en DAW ni de escucha. |

<a id="area-sound"></a>
## Instrumentos y DSP

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Keys · síntesis por bloques](effects.es.md#keys)<a id="scope-keys"></a> | **Contrato estable** | Componente | Componente | [Salida SO](effects.es.md#keys) | Keys 0.27.0 en Windows x64 cubre ABI C 1, renderizado por bloques y restauración de KeysState 1. |
| [OSTF Synth · instrumento CLAP](../instrument-dsp/plugin/CLAP.md)<a id="scope-instrument-clap"></a> | **Vista previa** | Sin verificar | [Host de prueba](../instrument-dsp/FEATURES.tsv) | Sin verificar | Windows x64, MIDI 1.0, 16 canales y 96 controles. Automatización y estado en anfitrión de referencia. Sin prueba de DAW ni entrada física. |
| [Keys · plazos en tiempo real](effects.es.md#keys)<a id="scope-keys-deadline"></a> | **Sin garantía** | Sin verificar | Sin verificar | [Salida SO](effects.es.md#keys) | WASAPI en silencio registró dos colas vacías. En otra prueba MMCSS Audio hubo cero en 7182 recargas. Depende del anfitrión. |
| [Sintetizador sinusoidal](../portable-dsp/FEATURES.tsv)<a id="scope-sine"></a> | **Vista previa** | [Probado](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | [Probado](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | Sin verificar | Voces individuales y grupos en C++17. Síntesis por software probada en Windows. |
| [DSP en serie sin conexión](../../examples/sdk/serial-dsp/stable.md#serial.es)<a id="scope-serial"></a> | **Contrato estable** | [En desarrollo](../../docs/STUDIO_INTEGRATION.es.md#dsp) | Sin verificar | — | TypeScript y Python, Portable DSP 1.0.0 mono o estéreo desde el estado inicial. 50 casos por versión en SDK 1.1.27 y desarrollo, Windows x64. |
| [Portable DSP · ABI de C](../portable-dsp/FEATURES.tsv)<a id="scope-native-dsp"></a> | **Vista previa** | Componente | Componente | [Salida SO](../../examples/sdk/effects-host/FEATURES.tsv) | Compilación opcional de ABI C 1. Consulta cada efecto en la biblioteca instalada. |
| [DSP · reproducción en tiempo real](../../examples/sdk/effects-host/FEATURES.tsv)<a id="scope-dsp-realtime"></a> | **Sin garantía** | Sin verificar | Sin verificar | [Salida SO](../../examples/sdk/effects-host/FEATURES.tsv) | Se observó una cola vacía en WASAPI para Windows. Mide el equipo y el búfer de destino. |
| [Procesamiento DSP por bloques](effects.es.md#dsp-status)<a id="scope-dsp"></a> | **Vista previa** | [Probado](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [Probado](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [Salida SO](../../examples/sdk/effects-host/FEATURES.tsv) | Consulta la biblioteca instalada. El ejemplo estéreo con ABI C divide paquetes por planos y restaura el estado en pausa con audio y eventos guardados. En DAW se midió la cadena de ganancia CLAP. |
| [Filtros y ecualización](compatibility.es.md#dsp)<a id="scope-filters"></a> | **Vista previa** | [Probado](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [Probado](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | Sin verificar | Se preparan los coeficientes antes de procesar los bloques. En DAW se probó el filtro tras la ganancia CLAP. |
| [Dinámica](compatibility.es.md#dsp)<a id="scope-dynamics"></a> | **Vista previa** | [Probado](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [Probado](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [Salida SO](../../examples/sdk/effects-host/FEATURES.tsv) | Compresión enlazada con entrada lateral mono o estéreo. Los canales dependen del efecto. Las pruebas en DAW y complementos solo cubren la cadena lateral del compresor. |
| [Retardo estéreo](effects.es.md#delay)<a id="scope-delay"></a> | **Vista previa** | Componente | Componente | [Salida SO](../../examples/sdk/effects-host/FEATURES.tsv) | Retardo alternado con mezcla y realimentación variables. Pruebas a 44,1 y 48 kHz sin conexión. |
| [Reverberación sin conexión](../portable-dsp/FEATURES.tsv)<a id="scope-reverb"></a> | **Vista previa** | Componente | Componente | — | Hall, Room, Plate e inversa. Los planes de ABI C de los tres primeros usan 48 kHz. |
| [Sonoridad y espectro](../portable-dsp/FEATURES.tsv)<a id="scope-meters"></a> | **Vista previa** | Componente | Componente | [Salida SO](../../examples/sdk/effects-host/FEATURES.tsv) | C++17 también analiza estéreo. La cobertura varía entre reproducción y análisis sin conexión. |
| [Grabación multicanal externa](maturity.es.md#daw)<a id="scope-audio-device"></a> | **Sin verificar** | Por integrar | Sin verificar | Sin verificar | Las pruebas de salida y bucle no verifican grabación con micrófono o interfaz. El anfitrión gestiona la entrada y monitorización. |

<a id="area-pitch"></a>
## Tono y edición de audio

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Procesamiento de tono sin conexión](../portable-dsp/FEATURES.tsv)<a id="scope-pitch"></a> | **Vista previa** | Componente | Componente | — | Renderizado PCM16 mono mediante ABI de C. Las pruebas de escucha y edición son independientes. |
| [Edición de intervalos de audio](pitch.es.md#audio-editing)<a id="scope-audio-editing"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | Prototipo Python para ventanas y límites. Coincidieron 156 WAV en 52 intervalos. |
| [Renderizado de deformación temporal](pitch.es.md#audio-editing)<a id="scope-warp-render"></a> | **Previsto** | No disponible | No disponible | — | Se prevé modificar la duración del audio. Elegir la ventana de análisis conserva la duración. |
| [Recorte y extensión de curvas de tono](pitch.es.md#audio-editing)<a id="scope-curve"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | Python y Node coincidieron en 12 recortes WAV con redondeo explícito y 48 extensiones monofónicas. |
| [Escucha comparativa de tono](pitch.es.md#audition)<a id="scope-audition"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | Se probaron reproducción silenciada y respuestas simuladas. |
| [Evaluación auditiva de tono](pitch.es.md#audition)<a id="scope-audition-verification"></a> | **Sin verificar** | — | — | — | No constan evaluaciones de oyentes. |

<a id="area-voice"></a>
## Síntesis vocal

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Preescucha IPA en WAV](singing.es.md#ipa)<a id="scope-singing"></a> | **Vista previa** | Solo ejemplo | Sin verificar | — | WAV de hasta 60 segundos con tempo fijo e inventario IPA limitado. |
| [Motor interno de canto en Python](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-singing-internal"></a> | **Experimental** | Solo ejemplo | Sin verificar | Sin verificar | Implementación interna PCM sin conexión en Windows. Sin API pública de Python. |
| [Motores de canto externos](singing.es.md#singing)<a id="scope-singing-host"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | El anfitrión elige cantante y motor por voz. El ejemplo sintetiza con CPython sin conexión y reproduce audio guardado verificado. |
| [Asignación de cantantes y fuentes de voz](singing.es.md#voice-binding)<a id="scope-voice-binding"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Windows x64 · Node y CPython, ipa-formants/1. Dos fuentes sintéticas y una partitura con AFI manual en cinco idiomas. El cambio de la voz grave solo afectó a su PCM. Se notifican fonemas no admitidos. |
| [Reproducción vocal desde OSTFP](singing.es.md#voice-archive)<a id="scope-voice-archive"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Windows x64 · Dos voces. Node y el SDK TypeScript compilado reproducen audio guardado sin Python ni fuentes. Las muestras C# coincidieron en los tres modos. Se rechazan identidades incorrectas. |
| [Resíntesis vocal parcial](singing.es.md#refresh-host)<a id="scope-refresh-host"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Windows x64 · Node, CPython y C#, dos voces. Sin cambios, cero llamadas. Una al editar una nota grave y dos al cambiar texto común. El tempo obliga a regenerar todo. |
| [Transferencia parcial por voz](singing.es.md#stem-session)<a id="scope-stem-session"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Windows x64 · singing-stem-edit/1. Los parches de Node a C# reprodujeron ambas voces completas. Python sigue enviando el PCM íntegro a Node. Solo sin conexión. |
| [Límites de verificación vocal](singing.es.md#singing)<a id="scope-singing-host-verification"></a> | **Sin verificar** | Sin verificar | Sin verificar | Sin verificar | Dos fuentes sintéticas y AFI manual. Sin verificación de pronunciación automática, tiempo real, DAW o calidad auditiva. |
| [Reproducción vocal híbrida](singing.es.md#hybrid)<a id="scope-hybrid"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | C++17 y CPython en Windows alternan audio guardado y síntesis sin conexión por voz. |
| [Intercambio de pistas vocales](../../examples/sdk/offline-singing/native-stems.md)<a id="scope-vocals"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Node y C# intercambian dos voces sintetizadas en Windows. Solo se verificaron bloques sin conexión. |
| [Intercambio MIDI vocal](singing.es.md#midi)<a id="scope-vocal-midi"></a> | **Ejemplo de referencia** | Archivo | Sin verificar | — | Ejemplo Python SMF 1 para voces monofónicas. No incluye fonética ni timbre. |

<a id="area-analysis"></a>
## Análisis y separación

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Separación armónica y percusiva](analysis.es.md#separation)<a id="scope-hpss"></a> | **Vista previa** | Componente | Componente | — | HPSS estima dos componentes sin conexión. No identifica instrumentos. |
| [Extracción guiada por tono](analysis.es.md#attacks)<a id="scope-guided"></a> | **Vista previa** | Componente | Componente | — | pitch-comb requiere intervalos y frecuencias. Pueden pasar armónicos de otros sonidos. |
| [Separación con canales independientes](../source-separation/FEATURES.tsv)<a id="scope-planar"></a> | **Vista previa** | Componente | Componente | — | El proceso nativo sin conexión usa un búfer por canal y almacena el resultado completo. |
| [Separación por bloques y reapertura](analysis.es.md#separation-blocks)<a id="scope-separation-host"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Anfitrión Python con bloques a 8 kHz. A 48 kHz, ambos métodos conservaron el WAV al mover, reabrir y guardar en mono y estéreo. Un par por carpeta. |
| [Análisis de ataques](analysis.es.md#analysis)<a id="scope-onsets"></a> | **Experimental** | Solo ejemplo | Sin verificar | — | Análisis mono sin conexión, orden de picos y pruebas de tono sintético con ruido. Sin edición automática. [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [Separación por instrumento](../source-separation/README.md)<a id="scope-stems"></a> | **Sin soporte** | No disponible | No disponible | — | No hay métodos aprobados para instrument-stems. |

<a id="area-tools"></a>
## Tools y anfitriones

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Negociación Tools · TypeScript / JS](../typescript/FEATURES.tsv)<a id="scope-negotiation"></a> | **Contrato estable** | Componente | Sin verificar | — | Mayor revisión común, operaciones compatibles en orden o null. [API](../typescript/README.md#tools-negotiation) |
| [Negociación Tools · Python](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-python-tools"></a> | **Contrato estable** | Componente | Sin verificar | — | Mayor revisión común, operaciones compatibles en orden o None. [API](../python/README.md#tools-negotiation) |
| [Detección y ejecución de Tools](hosts.es.md#tools-status)<a id="scope-tools-runtime"></a> | **Experimental** | [Conectado](../../docs/STUDIO_INTEGRATION.es.md#tools) | [Host de prueba](compatibility.es.md#hosts) | — | Hosts de referencia de Windows y macOS verificaron sustitución y recuperación VST3/CLAP. Windows probó detección con módulos autorizados. La conexión DAW cubre propuestas VST3. |
| [Autorización de cambios de Tools](../../examples/sdk/tools-editing/README.md)<a id="scope-tools-approval"></a> | **Responsabilidad del anfitrión** | Por integrar | Por integrar | — | El anfitrión revisa y autoriza los cambios tras la negociación. |
| [Anfitrión VST3](hosts.es.md#mac-playback)<a id="scope-hosts"></a> | **Experimental** | [Conectado](../../docs/STUDIO_INTEGRATION.es.md#tools) | [Host de prueba](compatibility.es.md#hosts) | — | Pruebas en Windows/macOS con dos instancias y recuperación. Redetección en Windows. DAW: detección y propuestas VST3. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-discovery) |
| [Anfitrión CLAP](compatibility.es.md#hosts)<a id="scope-clap"></a> | **Experimental** | Sin verificar | [Host de prueba](compatibility.es.md#hosts) | — | Windows y macOS verificaron estéreo, deshacer, recuperación OSTFP y uso con VST3. Windows probó redetección. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-discovery) |
| [Anfitrión AUv3](compatibility.es.md#hosts)<a id="scope-au"></a> | **Experimental** | Sin verificar | [Host de prueba](compatibility.es.md#hosts) | — | El anfitrión de macOS probó AUv3 junto con CLAP. |
| [Anfitrión AUv2](compatibility.es.md#hosts)<a id="scope-auv2"></a> | **Sin verificar** | Sin verificar | Sin verificar | — | No constan pruebas de carga o restauración de AUv2. Los resultados de AUv3 solo cubren AUv3. |
| [Adaptador AAX](../../docs/DEVELOPMENT_PLAN.ja.md)<a id="scope-aax"></a> | **Fuera de alcance** | No disponible | No disponible | — | Fuera del alcance de Tools. Puede conservarse el identificador de formato. |

<a id="area-network"></a>
## Colaboración en red

| Función o alcance | Estado | DAW | Complemento | Dispositivo externo | Soporte actual y pruebas |
|---|---|---|---|---|---|
| [Transferencia por rangos](network.es.md#exchange-ranges)<a id="scope-exchange-ranges"></a> | **Soporte limitado** | Componente | Sin verificar | — | Efficient Exchange 1.0.0. HTTP local en Windows reemplaza un WAV sintético de 60 s en 46 rangos con Score y Manifest. SQLite guarda rangos. La revisión final carga todo el proyecto. |
| [Propuestas y conflictos](network.es.md#exchange-review)<a id="scope-exchange-review"></a> | **Soporte limitado** | Componente | Sin verificar | — | Solo instantáneas musicales cerradas de 5.4. El anfitrión autoriza los cambios y guarda el proyecto y el recibo juntos. |
| [Recuperar el resultado tras un corte](network.es.md#network-recovery)<a id="scope-network-recovery"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | HTTP local en Windows. Python reanuda al recuperar espacio en SQLite durante el envío o la confirmación. Una revisión tras reintentar. Node.js probó cambios cortos. Sin DAW. |
| [Historial de Distributed Session 0.7](network.es.md#session-history)<a id="scope-session-history"></a> | **Soporte limitado** | Componente | Sin verificar | — | Recupera eventos, pistas asignadas y posición a partir de una instantánea fiable. La revisión de SQLite se separa del estado musical. |
| [Lectura de Distributed Session 0.8](network.es.md#session-read)<a id="scope-session-read"></a> | **Soporte limitado** | Componente | Sin verificar | — | El lector de Core 6.0.0 valida funciones y vínculos de instantáneas y eventos. Falta la aplicación completa de eventos. |
| [Acceso de participantes](../../examples/sdk/network/README.md)<a id="scope-network-access"></a> | **Responsabilidad del anfitrión** | Por integrar | Sin verificar | Sin verificar | El anfitrión gestiona altas, emisión de certificados, revocación en vivo y confianza entre equipos. |
| [Colaboración entre dos equipos](../../examples/sdk/network/README.md)<a id="scope-network-devices"></a> | **Previsto** | Sin verificar | Sin verificar | Previsto | Se prevé comprobar recibos por HTTPS autenticado con retrasos, pérdidas y reintentos. |
| [Reproducción sincronizada](../../examples/sdk/network/README.md)<a id="scope-network-playback"></a> | **Previsto** | Sin verificar | Sin verificar | Previsto | Se medirán la deriva del reloj y la alineación de Visit entre equipos. Sin garantía de latencia para tocar en directo. |
| [Reanudar una edición con TLS mutuo](network.es.md#network-mtls)<a id="scope-network-mtls"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | HTTPS local en Windows, TLS 1.3. Python y Node.js reanudan un WAV de 200 ms tras rotar certificados y recuperan el recibo. Se rechazan certificados y permisos anteriores al reiniciar. |
| [Recuperación automática por HTTPS](network.es.md#network-delivery)<a id="scope-network-delivery"></a> | **Ejemplo de referencia** | Solo ejemplo | Sin verificar | — | Python y mTLS local en Windows. Con retrasos, pérdidas y respuestas antiguas se reenvió un rango del WAV de 200 ms. El WAV de 60 s usó 46 rangos y una revisión. Sin prueba entre equipos. |
