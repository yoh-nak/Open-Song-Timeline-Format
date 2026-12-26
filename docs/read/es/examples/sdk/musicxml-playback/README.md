<a id="musicxml-notation-and-playback-fixture"></a>
# Ejemplo de notación y reproducción de MusicXML

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/musicxml-playback/README.md)


[MusicXML ↔ OSTF · Intercambio · Múltiples Conversiones](roundtrip.md)

[Exportar una melodía](export.md)

[Compatibilidad con la importación · Compatibilidad de importación](stable-import.md)


[Guía de MusicXML, notación y reproducción](../../../../../guides/es/score.md#exchange-notation-control)

[Dos finales](../../../../../../examples/sdk/musicxml-playback/two-endings.musicxml) es una partitura MusicXML 4.0 de tres compases para flauta y violonchelo. Los [resultados esperados](../../../../../../examples/sdk/musicxml-playback/expected.json) registran las distinciones que debe preservar el importador. Consúltalos junto a la partitura.

```mermaid
flowchart LR
    T["Dotted quarter = 90"] --> M["Notation mark: quarter, one dot, 90"]
    T --> Q["Calculated: 90 × 3/2 = 135"]
    S["MusicXML sound tempo = 135"] --> B["Core playback: 135 quarter-note BPM"]
    H["Flute wedge: first beat only"] --> N["Notation span: flute, staff 1, voice 1"]
    N --> A["Playback intensity pending a mapping"]
    R["Written measures: common bar, 1st ending, 2nd ending"] --> V["Core Visits: 1 → 2 → 1 → 3"]
```

| Entrada MusicXML | Correspondencia que se comprueba en OSTF |
| --- | --- |
| `metronome` y `sound tempo` | Conserva el pulso mostrado en `notation.marks[].tempo`. Usa el tempo explícito en `timeline.tempoChanges[].bpm`. Registra por separado la conversión a negras por minuto. |
| Inicio y fin del `wedge` de la flauta | Conserva `notation.spans[]` con anclajes de voz y pentagrama. El violonchelo queda fuera del ámbito. La intensidad de reproducción queda sin resolver hasta definir los extremos y el destino. |
| `repeat` y `ending` numerado | Conserva las barras escritas en `notation.navigation[]`, incluido el segundo corchete abierto. Usa `performancePlans[].visits[]` para el orden desplegado y conserva el origen de cada Visit. |

El verificador ejecuta dos variantes adicionales en memoria. Las tres conservan la indicación de negra con puntillo = 90, equivalente a 135 negras por minuto. La propuesta usa el `sound tempo` positivo explícito si existe y, si falta, la conversión de la indicación impresa.

| Instrucción de reproducción MusicXML | BPM en negras seleccionado | Primer compás en 2/4 |
| --- | ---: | ---: |
| `sound tempo="135"` | 135 | 8/9 s |
| `sound tempo="108"` | 108 | 10/9 s |
| Sin elemento `sound` | 135 | 8/9 s |

Ejecuta la comprobación tras instalar el SDK de Python del repositorio.

```sh
python examples/sdk/musicxml-playback/check.py
```

El cheque lee el XML de este dispositivo y lo compara con las expectativas autorizadas. También compara las puertas de notas representativas de un plan Core construido a partir de la orden de reproducción derivada. El [Python export command](export.md) escribe partituras SDK de una sola planta y grandes para piano. Conversión de puntuación general y reproducción de renderización siguen siendo trabajo futuro. [Referencia W3C de MusicXML 4.0](https://www.w3.org/2021/06/musicxml40/musicxml-reference/)

<a id="notation-app-export"></a>

<a id="replay-a-notation-application-export"></a>
## Reproducir una exportación de una aplicación de notación

El [archivo de entrada](../../../../../../examples/sdk/musicxml-playback/notation-app-input.musicxml) contiene siete negras y dos casillas de repetición. El [MusicXML capturado](../../../../../../examples/sdk/musicxml-playback/notation-app-export.musicxml) es la salida intacta de MuseScore Studio 4.7.8 en Windows x64, generada con la opción `-o` para convertir. El archivo exportado contiene la declaración Partwise estándar. Su SHA-256 es `f544ad5ce1b39a031d796ab3488cb49f577bc423708d9ceeee69f552dd7b500e`.

Las comprobaciones de conversión en Python y Node.js verifican 108 negras por minuto y el orden de compases 0, 1, 2, 3, 1, 4, 5, 6. La preparación estricta se detiene si se perdería la disposición del metrónomo o el formato de las casillas en los compases 2 y 4. Con la aprobación explícita de las omisiones, la conversión escribe el tempo inicial o el plan de repetición finito. El informe registra el hash del archivo exportado sin cambios.

La [Exportación MIDI](../../../../../../examples/sdk/musicxml-playback/notation-app-playback.mid) tras reabrir el MusicXML capturado permite comprobar la reproducción por separado. A 480 PPQ contiene ocho inicios de nota, uno por negra, con alturas 60, 62, 64, 65, 62, 67, 69 y 71. El tempo inicial es de 555 556 microsegundos por negra, el valor MIDI redondeado para 108 BPM.

```sh
python -m unittest discover -s examples/sdk/musicxml-playback -p "test_*.py" -k notation_app_export
```

<a id="notation-multipart-export"></a>

<a id="compare-repeats-across-two-parts"></a>
### Comparar las repeticiones de dos partes

MuseScore Studio 4.7.8 exportó una partitura para piano y violonchelo con las mismas indicaciones de repetición y casillas en ambas partes. Tras importar en una copia de la partitura Core preparada, ambos SDK coinciden con las alturas y los ticks de inicio de las 16 notas del MIDI exportado por la aplicación. La conversión de la repetición conserva el tempo guardado en Core. Las pruebas quitan las marcas del violonchelo o adelantan su inicio de repetición un compás. En ambos casos se devuelve `navigation-conflict` y se identifica P2. [Archivo de entrada](../../../../../../examples/sdk/musicxml-playback/notation-multipart/input.musicxml) · [MusicXML capturado](../../../../../../examples/sdk/musicxml-playback/notation-multipart/export.musicxml) · [MIDI capturado](../../../../../../examples/sdk/musicxml-playback/notation-multipart/playback.mid) · [Partitura Core preparada](../../../../../../examples/sdk/musicxml-playback/notation-multipart/score.ostf) · [Inicios de nota medidos y hashes](../../../../../../examples/sdk/musicxml-playback/notation-multipart/expected.json)

```sh
python -m unittest discover -s examples/sdk/musicxml-playback -p test_stage_repeat_plan.py -k multipart_notation_export
```

<a id="notation-dawproject-handoff"></a>

<a id="hand-off-expanded-visit-notes-in-dawproject"></a>
### Transferir las notas de las visitas expandidas con DAWproject

El exportador de referencia admite un OSTFP con solo la partitura, un plan finito fijo, un único tempo inicial y un único compás inicial. Propone un clip MIDI medido en pulsos por cada pista con nombre. La vista previa identifica el archivo original, calcula el inicio y fin de las notas, indica las velocidades predeterminadas y enumera la estructura omitida. Aprueba la vista previa antes de escribir un DAWproject nuevo. Conserva el OSTFP original para editar las repeticiones y la partitura escrita.

```sh
python examples/sdk/export-visit-dawproject.py two-part-repeat.ostfp --plan-id from-musicxml > visit-preview.json
python examples/sdk/export-visit-dawproject.py two-part-repeat.ostfp --plan-id from-musicxml --accept visit-preview.json --output two-part-repeat.dawproject
```

Antes de guardar, revise en la salida estándar el rechazo estructurado de eventos MIDI o campos de nota no admitidos. Incluye el ID y el puntero JSON de la partitura original. Una vista previa válida señala las notas solapadas de la misma altura por pista y posición de ejecución. DAWproject conserva ambas duraciones. La reproducción independiente debe verificarse en el receptor.

Use isolate-overlaps tanto en la vista previa como al exportar para separar notas de igual altura en pistas editables adicionales. La vista previa enumera las pistas añadidas. Asigne a cada pista una instancia de instrumento separada con el mismo sonido. En Transit para Windows, una sola pista guardó ambas duraciones, pero apagó la primera nota en el fotograma 6667. Tras separar las pistas, los apagados llegaron en los fotogramas 26667 y 20000. Los eventos y cada WAV estéreo se reprodujeron al reabrir.

Dos hosts independientes para Windows x64 importaron, guardaron y reabrieron el mismo DAWproject con las notas de igual altura separadas. Ambos conservaron las 17 notas de las tres pistas a 108 BPM y en compás de 1/4. A 480 PPQ, las notas C4 superpuestas van de 0 a 480 y de 120 a 360 ticks en pistas distintas. La comprobación rechaza un cambio de un tick en el segundo final. La comparación abarca los datos musicales guardados. La entrega de eventos al instrumento y el audio se midieron por separado en un host.

Use el verificador de entrega de notas después de comprobar el guardado y la reapertura en dos hosts. Compara los eventos de la altura superpuesta seleccionada con la partitura revisada, convirtiendo ticks a fotogramas según la frecuencia de muestreo de cada host. La captura asocia cada traza con una pista y comprueba los hashes de los proyectos guardados antes de comparar identificadores de nota, posiciones y velocidades. CLAP se verificó con eventos registrados y VST3 con datos sintéticos. La comprobación abarca la entrega de eventos.

Coloque capture.json en el directorio de entrega. Incluya dawprojectSha256, sourceTrackId, pitch y un objeto hosts con claves primary o peer. Cada host declara protocol, sampleRate, instrumentSha256, tracks en el orden revisado y nativeSha256 con claves before y after. Coloque una traza por pista y fase en el subdirectorio del host. Para la primera pista se usan before-0.json y after-0.json.

```sh
python examples/sdk/check-dawproject-note-delivery.py REOPEN_CAPTURE DELIVERY_CAPTURE
```

El manifiesto VST3 puede exigir un modo con requiredProcessMode. Use 0 para tiempo real, 1 para prelectura o 2 para procesamiento fuera de línea. Cada traza registra los modos observados. La exportación usó el modo 0 y terminó ambos C4 en los fotogramas esperados. El primer Note On llegó un fotograma tarde antes y después de reabrir, y el pulso renderizado quedó en ese mismo fotograma. La comprobación exacta informó de la diferencia de posición independientemente del modo solicitado.

El verificador también admite hosts CLAP que omiten identificadores de nota. Use isolated-instance en addressing cuando cada pista tenga su propia instancia. Cada nota requiere un Note On y un Note Off coincidentes con el puerto, canal y altura esperados. Los identificadores y la expresión por nota son capacidades separadas.

Para la comparación PCM opcional, use el mismo binario CLAP y la misma frecuencia en ambos hosts. Coloque las mezclas estéreo Float32 del host principal en primary/before.wav y primary/after.wav. Guarde la salida Float32 de cada instancia del segundo host junto a su traza JSON con extensión .f32. El verificador alinea las salidas con el reloj del proyecto y las suma. Silencie las demás pistas. Coincidieron exactamente la mezcla sin conexión y la suma de salidas durante 30000 fotogramas a 48 kHz antes y después de reabrir. El segundo host usó un puente de importación DAWproject. El control con un instrumento adicional produjo una discrepancia.

```sh
python examples/sdk/check-dawproject-note-delivery.py REOPEN_CAPTURE DELIVERY_CAPTURE --compare-pcm
```

El paquete de aceptación de notas DAWproject puede incluir los mismos SDK usados al repetir las pruebas. Comprueba la coincidencia de eventos CLAP y PCM y el rechazo esperado por la posición y el modo VST3. La repetición instala los SDK incluidos sin conexión y lee las capturas sin iniciar los hosts originales. El resultado incluye dawprojectNoteReplay junto con las demás comprobaciones del SDK.

```sh
python tools/package_adoption_acceptance.py SDK_ADOPTION_RUN OUTPUT.zip --dawproject-note-evidence MATRIX
python -B examples/sdk/replay-adoption-bundle.py
```

Para comprobar el audio por separado, conecte las dos pistas enrutadas a los instrumentos de pulsos izquierdo y derecho. Silencie el resto, desactive la normalización y exporte toda la interpretación como WAV estéreo Float32 o PCM24 a la frecuencia de la sesión. Vuelva a exportar tras reabrir. En el segundo host Windows x64, los dos C4 comenzaron en los fotogramas 0 y 6125 a 44,1 kHz. Coincidieron los nueve pulsos y los 196000 fotogramas PCM tras reabrir. Los pulsos miden los inicios. Use una traza de instrumento para comprobar finales y velocidades.

```sh
python examples/sdk/check-dawproject-pulse-render.py REOPEN_CAPTURE BEFORE.wav AFTER.wav --sample-rate 44100 --left-track piano --right-track piano.overlap.2
```

Use el modo de partitura revisada para comparar el guardado y la reapertura de una exportación dividida en dos anfitriones. La repetición regenera el DAWproject y compara altura, velocidad e inicio y fin en cada pista. También reúne las pistas para verificar todas las notas originales. Comprueba las duraciones guardadas. Los eventos del receptor se registran por separado para comprobar la reproducción.

```sh
python examples/sdk/check-dawproject-reopen.py CAPTURE --reviewed-score
```

El exportador rechaza campos de nota incompatibles, material adjunto y posiciones de pulso que no puedan representarse exactamente. Transit 0.7.6 importó el archivo de dos pistas y volvió a abrir el proyecto guardado en otro proceso. Se conservaron las 16 alturas, los inicios y finales de las notas, los 108 BPM y el compás de 1/4. La prueba abarca clips MIDI editables y la referencia temporal del proyecto. [Formato y esquemas DAWproject](https://github.com/bitwig/dawproject#format-specification)

En Windows x64, Fender Studio Pro 8.0.0.110141 abrió exactamente el mismo DAWproject. Guardarlo, cerrarlo, reabrirlo en el mismo proceso y guardar una segunda copia conservó los dos clips con sus nombres. Las dos DAW coincidieron en alturas, inicios, finales y velocidades de 7 bits de las 16 notas, y en el reloj del proyecto. El MIDI exportado independientemente por la aplicación de notación coincidió en inicios y alturas. El proyecto se abrió inicialmente con ambos instrumentos sin asignar.

En Transit asignamos instrumentos CLAP de pulsos a las dos pistas importadas. Piano produjo pulsos a la izquierda y Cello a la derecha. El guardado nativo y el proyecto reabierto en un proceso nuevo produjeron los mismos 213 333 fotogramas de PCM24 estéreo a 48 kHz. Los 16 inicios coincidieron con el MIDI de notación y el verificador rechazó un WAV retrasado un fotograma. Es una renderización sin conexión con instrumentos de prueba asignados explícitamente. El DAWproject exportado contiene las notas editables y sus tiempos.

<a id="measure-onsets-with-a-vst3-test-instrument"></a>
#### Medir los inicios con un instrumento VST3 de prueba

La compilación opcional de VST3 para Windows genera OSTF Test Pulse Left y OSTF Test Pulse Right. En la partitura de prueba, asigna el instrumento izquierdo a Piano y el derecho a Cello, con ganancia unitaria y balance estéreo centrado. Cada Note On produce una muestra en su posición dentro del bloque con una amplitud igual a la altura MIDI dividida entre 128. El instrumento de prueba está pensado para una nota por pista en cada inicio. Guarda, vuelve a abrir y exporta un WAV PCM24 estéreo con la normalización y el tramado desactivados. El verificador compara los pulsos con el MIDI de notación.

Indica la raíz de cabeceras del SDK VST3 y el directorio del paquete CMake de una compilación instalada de Portable DSP.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CMAKE -DVST3_SDK_ROOT=VST3_SDK -DPORTABLE_DSP_VST3_TEST_PULSES=ON
cmake --build BUILD --config Release
ctest --test-dir BUILD -C Release --output-on-failure
```

El host de referencia verificó los desplazamientos 0 y 3 a 44,1 y 48 kHz. Al renderizar en Transit 0.7.6 el proyecto importado directamente con los instrumentos VST3, los pulsos iniciales de ambos canales aparecieron en el fotograma 1. Con CLAP aparecieron en el fotograma 0. Coincidieron los otros 14 inicios y todas las muestras desde el fotograma 2. La diferencia persistió al reabrir el proyecto y falló la verificación exacta. El registro de entrada VST3 mostró que el anfitrión envió el primer Note On con desplazamiento 1 en el bloque del fotograma 0 del proyecto en ambas pistas. Todos los inicios recibidos coincidieron con la salida medida.

Fender Studio Pro renderizó el proyecto importado directamente con los mismos instrumentos VST3 de pulsos a 44,1 kHz. Ambos pulsos iniciales aparecieron en el fotograma 0. Las alturas y los inicios de las 16 notas coincidieron con el MIDI de notación. El guardado inicial y la reapertura en el mismo proceso produjeron 196 000 fotogramas de PCM estéreo Float32 idénticos. Tras la conversión exacta a PCM24, los valores coincidieron con la renderización existente de Transit mediante CLAP y el puente MIDI a 44,1 kHz. La importación directa de Transit con VST3 descrita arriba se midió a 48 kHz.

Para esta prueba, el verificador de reproducción admite WAVE estéreo IEEE Float32 o PCM24. Compara las posiciones de los pulsos en fotogramas y sus amplitudes como valores PCM24 exactos. Rechaza las muestras Float32 que requieren redondeo o recorte, exige la frecuencia WAV solicitada y registra por separado la identidad del WAV original. Para comparar la temporización del anfitrión, use la misma frecuencia nativa de sesión y de exportación en ambas capturas. La copia de prueba de Studio Pro solo ofrecía 44,1 kHz en la configuración de sesión. Sigue pendiente la comparación a una frecuencia nativa común de las dos rutas VST3 de importación directa.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py SCORE.ostfp CAPTURE --sample-rate 44100 --peer-capture PEER
```

Activa el registro de entrada en la compilación de diagnóstico con la opción de CMake e indica al proceso anfitrión un directorio de captura existente y escribible con la variable de entorno siguiente. El instrumento almacena temporalmente los eventos durante el procesamiento y escribe archivos JSON separados para izquierda y derecha al desactivarse. Usa un directorio de captura distinto para cada ejecución.

```text
PORTABLE_DSP_VST3_NOTE_TRACE=ON
OSTF_VST3_NOTE_TRACE_DIR=CAPTURE_DIR
```

<a id="replay-saved-observations"></a>
#### Verificar las observaciones guardadas

Usa la siguiente estructura de directorios. Conserva el OSTFP original, el DAWproject exportado y la salida JSON del comando de exportación en la raíz. Los proyectos nativos se usan para comparar sus hashes. El host o la herramienta de captura registra las observaciones musicales en JSON.

```text
CAPTURE/
  source.ostfp
  handoff.dawproject
  review.json
  primary/
    before.project
    after.project
    observation.json
  peer/
    before.project
    after.project
    observation.json
```

```json
{
  "implementation": "Host Name and version, OS and architecture",
  "dawprojectSha256": "<imported file SHA-256>",
  "ppq": 960,
  "phases": {
    "before": {
      "nativeSha256": "<before.project SHA-256>",
      "tempoBpm": 108,
      "meter": [1, 4],
      "noteGates": { "Piano": [[0, 960, 60, 80]], "Cello": [[0, 960, 48, 80]] }
    }
  }
}
```

El fragmento muestra el guardado inicial y una nota por pista. Incluye todas las notas de ambas fases, before para el guardado inicial y after para el guardado tras volver a abrir. Cada fila contiene el tick de inicio, el tick de fin, la altura MIDI y la velocidad de 7 bits. Usa el PPQ de cada captura y los mismos nombres de pista de la exportación. Para regenerar los mismos bytes, usa la versión del SDK de la exportación original.

```sh
python examples/sdk/check-dawproject-reopen.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dawproject-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La verificación compara los bytes de la exportación revisada, los hashes de los archivos nativos y todas las observaciones normalizadas con la vista previa del SDK y los inicios del MIDI de notación. Para probar el rechazo, cambia el tick de fin de una nota en una copia de la observación de la segunda DAW. La verificación se ejecuta sin abrir las DAW y comprueba las observaciones registradas y la identidad de los archivos. Una nueva captura requiere cada host o su herramienta de captura.

<a id="notation-daw-playback"></a>

<a id="check-daw-playback-after-reopening-a-project"></a>
### Comprobar la reproducción al reabrir un proyecto del DAW

Empaqueta la partitura Core preparada y ejecuta la preparación de la repetición finita con el MusicXML capturado y la [asignación de compases](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json). Importa en el DAW las notas resueltas de las visitas en dos pistas MIDI con nombre a 108 BPM. Guarda el proyecto y vuelve a abrirlo en otro proceso. Antes y después de reabrirlo, exporta las filas de inicio y fin de notas como CSV en ticks a 480 PPQ con los campos `track,pitch,start,end`.

Usa un instrumento de prueba que emita una muestra de amplitud `pitch / 128` al inicio de cada nota. Envía el piano al canal izquierdo y el violonchelo al derecho. Exporta ocho pulsos como PCM24 estéreo a 48 kHz. Guarda las capturas en un mismo directorio con los nombres `before.csv`, `after.csv`, `before.wav` y `after.wav`.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py two-part-repeat.ostfp capture
```

El verificador comprueba el inicio y el fin de las notas guardadas, compara 16 inicios audibles con el MIDI de la aplicación de notación y calcula por separado los hashes de los WAV y de su PCM. En Windows x64, la ejecución de referencia produjo PCM idéntico en los 213 333 cuadros antes y después de reabrir el proyecto. Al cambiar la última nota del violonchelo en un proyecto aparte, las comprobaciones de notas y audio rechazaron la captura.

`--peer-capture` toma el directorio de capturas del segundo DAW. El verificador comprueba cada reapertura por separado y compara el PCM de los dos DAW. En Windows x64, REAPER 7.86 y Transit 0.7.6 coincidieron en el inicio y fin de las 16 notas y en los 213 333 cuadros estéreo antes y después de reabrir cada proyecto. La captura usó el mismo puente de OSTFP a MIDI y un instrumento de pulsos en cada DAW. El informe conjunto conserva la identidad de cada WAV por separado.

Para capturas a 44,1 kHz, usa `--sample-rate 44100`. Las mismas 16 notas produjeron PCM idéntico en ambos DAW antes y después de reabrir, con 196 000 cuadros estéreo. El verificador rechaza una captura con una frecuencia incorrecta y compara PCM dentro de la frecuencia seleccionada.

Para conservar ambas frecuencias, coloca el archivo `two-part-repeat.ostfp` en la raíz del conjunto. Guarda las capturas del primer y segundo DAW en `44100/primary`, `44100/peer`, `48000/primary` y `48000/peer`. Cada directorio de captura contiene dos CSV, dos WAV y los proyectos nativos guardados como `before.project` y `after.project`. La matriz de adopción puede conservar este conjunto y volver a verificarlo sin abrir los DAW.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py --suite CAPTURE_SET
python examples/sdk/check-sdk-adoption.py OUTPUT --notation-repeat-evidence CAPTURE_SET --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="repeat-order-reader"></a>

<a id="inspect-the-playback-order-of-written-measures"></a>
## Consultar el orden de reproducción de los compases escritos

Ejecute el lector en una partitura MusicXML 4.0. El ejemplo incluye una introducción, un compás común, dos voltas de dos compases y un compás final.

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml
```

El resultado conserva las etiquetas escritas y devuelve el orden 0, 1, 2, 3, 1, 4, 5, 6. Solo se vuelve a tocar el compás común. El lector admite partituras lineales, una repetición con apertura y cierre explícitos, y dos voltas sucesivas. Sin voltas, la repetición se toca dos veces de forma predeterminada, o de 1 a 16 veces si el signo de retorno lo especifica. La salida se limita a 4096 visitas de compás. Las partes deben coincidir en etiquetas e instrucciones de navegación.

El lector rechaza las repeticiones anidadas o implícitas, los saltos, las partes en conflicto y las voltas fuera del patrón compatible. Determina cada pasada por el número de volta. El ejemplo publicado two-endings.musicxml tiene un atributo times en el signo de retorno de la primera volta. La comprobación lo elimina en una copia en memoria antes de calcular el orden y lo usa para probar la API de reproducción de visitas de Core. [Repeticiones de MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [Voltas de MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-core-visits"></a>

<a id="derive-core-visit-source-ranges"></a>
### Calcular los rangos de origen de las visitas de Core

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml --ppq 480
```

Con un PPQ de 480, la segunda visita al compás 1 apunta al mismo rango de origen, que comienza en el tick 480 y dura 480 ticks. En el ejemplo comienza en el tick 1920 de reproducción. El resultado añade el rango de origen de cada compás, ambas duraciones totales y un plan de interpretación orderedFinite candidato de Core. Úselo con una partitura de Core que tenga la misma línea de tiempo de origen.

El lector usa los valores divisions y duration de MusicXML para realizar cálculos exactos. Las notas, los silencios y forward avanzan el cursor. Backup lo retrocede, y la posición más lejana determina la duración del compás. Las notas adicionales de un acorde y las notas de adorno no añaden duración escrita. Las divisiones pueden cambiar entre compases. Todas las partes deben coincidir en los rangos de compás. Cada rango debe poder expresarse en ticks enteros con el PPQ seleccionado. Las líneas de compás independientes, los cambios de divisiones dentro de un compás y las duraciones fuera de la cuadrícula producen diagnósticos. [Duración de MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/duration/) · [Divisiones de MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/divisions/)

<a id="repeat-order-core-stage"></a>

<a id="preview-and-stage-a-repeat-in-an-existing-core-score"></a>
### Previsualizar y preparar una repetición en una partitura de Core existente

Siga el orden escrito en MusicXML para asociar cada compás con su ID estable de Notation y el ID de sección de la línea de tiempo de Core. La vista previa compara las tres duraciones y comprueba el inicio de cada sección en ticks de Core. El tramo comienza después de una introducción de 480 ticks. Cada visita usa el rango absoluto de origen en Core.

```sh
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-preview.json
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-preview.json > repeat-candidate.ostf
```

Revise los rangos, las visitas y la acción antes de preparar el resultado. La herramienta verifica los tres resúmenes de entrada y recalcula la vista previa. Añade el plan de interpretación aprobado o reutiliza el plan idéntico, vuelve a abrir el resultado y verifica que el SDK pueda leer el recorrido. Escribe el resultado en la salida estándar. Use otra ruta para conservar la partitura de entrada. [Correspondencia de compases](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json) · [Partitura de Core de destino](../../../../../../examples/sdk/musicxml-playback/repeat-target.ostf)

Los comandos llaman a la API Conversion de Python instalada para Core independiente. Una aplicación puede usar la vista previa y el ConversionResult sin ejecutar el comando de referencia. [Contrato de la API de Python](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

La entrada Conversion de TypeScript y JavaScript también permite previsualizar y preparar la repetición de un Core independiente. En el directorio de ejemplos, carga los tres archivos como bytes y pasa la vista previa revisada. El candidato queda en memoria para que el llamador lo guarde. [Referencia de repeticiones en TypeScript](../../../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

```javascript
import { readFile } from "node:fs/promises";
import { previewMusicXmlRepeat, stageMusicXmlRepeat } from "ostf-sdk-development/conversion";

const [xml, score, mapping] = await Promise.all(
  ["repeat-order.musicxml", "repeat-target.ostf", "repeat-measure-map.json"].map(path => readFile(path)),
);
const planId = "from-musicxml";
const accepted = await previewMusicXmlRepeat(xml, score, mapping, { planId });
const result = await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted });
console.log(result.status, accepted.performanceDurationTicks);
```

Un signo de repetición con alas o un texto personalizado de primera casilla genera un diagnóstico que indica la parte, el compás y la posición en la barra de compás. El Performance Plan conserva el orden de reproducción. Por defecto, las API de preparación de Core y OSTFP rechazan la conversión si hay estos diagnósticos. Revísalos e indica `allow_omissions=True` para recibir un candidato parcial con los mismos diagnósticos en el informe de pérdidas. [Repeticiones de MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [Voltas de MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-ostfp-stage"></a>

<a id="stage-a-repeat-in-an-ostfp-project"></a>
### Preparar una repetición en un proyecto OSTFP

[Contrato de API](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

Use la misma correspondencia de compases con la partitura de Core incluida en OSTFP. La vista previa enumera los miembros modificados y el resumen del archivo. En proyectos con Production dedicado a enrutamiento, el resultado actualiza el resumen de Score en Manifest y Production y conserva los bytes del audio vinculado. Los demás tipos de documento adjunto y Production con datos dependientes del tiempo requieren una revisión separada.

Con enrutamiento estático, la API Conversion de TypeScript y JavaScript devuelve la misma vista previa y el mismo ZIP candidato que Python. Carga las tres entradas como bytes y guarda el candidato después de revisar los miembros afectados.

```js
import { readFile } from "node:fs/promises";
import { previewMusicXmlOstfpRepeat, stageMusicXmlOstfpRepeat } from "ostf-sdk-development/conversion";

const xml = await readFile("repeat-order.musicxml");
const project = await readFile("your-project.ostfp");
const map = await readFile("repeat-measure-map.json");
const planId = "from-musicxml";
const accepted = await previewMusicXmlOstfpRepeat(xml, project, map, { planId });
console.log(accepted.changedMembers, accepted.plan.visits);
// In an app, confirm the preview before staging.
const result = await stageMusicXmlOstfpRepeat(xml, project, map, { planId, accepted });
```

```sh
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-package-preview.json
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-package-preview.json > repeat-candidate.ostfp
```

Si el XML o el mapa de compases cambia después de la vista previa, la preparación indica qué entrada cambió y no devuelve un candidato. La verificación de distribución crea candidatos Core y OSTFP con el wheel de Python. El SDK de JavaScript instalado vuelve a abrir ambos y comprueba el orden de las notas al repetir, los bytes del WAV y los hashes actualizados.

Al preparar el resultado, se comprueba el hash del archivo original antes de abrir el proyecto. Si el archivo ha cambiado o la vista previa contiene valores que no se pueden representar en JSON, se devuelve un diagnóstico sin generar un candidato. Si el plan aprobado ya existe, se devuelven los bytes originales del archivo.

Para un proyecto con grabaciones PCM WAVE en reproducción nativa, añada `reviewRecordings: true` en ambas llamadas de JavaScript o `--review-recordings` en ambos comandos de Python. La vista previa indica la ventana de tramas de origen, las posiciones ideales y si un Visit alcanza el final de la ventana. La preparación recalcula la revisión y exige una coincidencia exacta con la vista previa aceptada. La reproducción ajustada, los fundidos, la política de tono, Comp y la automatización quedan fuera de esta revisión.

En el ejemplo de grabación, dos visitas usan el mismo segmento de origen y los mismos fotogramas WAV. Las posiciones de interpretación indican cuándo suena cada pasada.

| Visit | Ticks de origen | Ticks de interpretación | Fotogramas WAV ideales |
| --- | --- | --- | --- |
| Primera pasada | 960–1440 | 480–960 | 4000–8000 |
| Pasada repetida | 960–1440 | 1920–2400 | 4000–8000 |

<a id="initial-tempo-reader"></a>

<a id="inspect-the-initial-tempo-before-importing"></a>
## Inspeccionar el tempo inicial antes de importar

El lector Python de referencia extrae el tempo en el tick de origen 0 e indica qué instrucción MusicXML produjo el resultado. Requiere Python 3.11 o posterior y el SDK de OSTF para Python instalado.

```sh
python examples/sdk/musicxml-playback/read_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml
python examples/sdk/musicxml-playback/test_initial_tempo.py
```

El resultado JSON identifica parte, compás y posición del elemento hijo desde uno. `printedMark` conserva unidad, puntillos y texto decimal. `soundQuarterBpm` conserva el tempo explícito si existe. `quarterBpmFromPrintedMark` y `selectedQuarterBpm` son cadenas racionales exactas, como `"135"` o `"865/8"`. `selectedFrom` indica si el valor procede de `sound` o del cálculo de metrónomo. El llamador puede conservar el XML y trasladar los valores a Notation y Core después.

El ejemplo acepta un documento MusicXML 4.0 sin comprimir ni espacio de nombres `score-partwise` codificado en UTF-8, de hasta 1 MiB. Admite una sola dirección de tempo en el primer compás de la primera parte, antes de la primera nota o elemento backup o forward. La dirección puede contener un único `sound tempo`, una indicación visible de `metronome` o ambos. La figura del metrónomo puede ser redonda, blanca, negra, corchea o semicorchea, con hasta tres puntillos. Los tempos son valores decimales positivos de hasta 32 caracteres. Textos como «Allegro» se conservan en el XML de entrada. La maquetación, el resto de la partitura y la validación integral del esquema MusicXML quedan fuera de esta extracción.

El SDK en desarrollo acepta la declaración opcional de MusicXML 4.0 Partwise `PUBLIC` antes de la raíz, justo después de la declaración XML opcional y del espacio en blanco. Las vistas previas de tempo y repetición calculan el hash de todo el XML original. El analizador omite la declaración reconocida y no consulta la DTD. Las demás declaraciones, los subconjuntos internos y las entidades personalizadas generan `unsupported-document`. SDK 1.0.0 acepta en estas operaciones archivos sin esa declaración. [Ejemplo de MusicXML 4.0](https://www.w3.org/2021/06/musicxml40/tutorial/hello-world/)

| Diagnóstico | Cuándo se aplica |
| --- | --- |
| `input-limit`, `input-read` | La entrada supera el límite o no se puede leer el archivo. |
| `unsupported-document`, `invalid-xml` | Codificación, raíz, versión o declaración fuera del ámbito, o error de análisis XML. |
| `tempo-absent` | No hay marca metronómica ni tempo de reproducción explícito. |
| `tempo-outside-scope` | Hay tempo en otra posición, o la dirección especifica desplazamiento, voz, pentagrama o pasada. Un `sound` independiente en el compás también queda fuera. |
| `tempo-multiple` | Hay instrucciones iniciales en conflicto o varias declaraciones del mismo tipo en la dirección inicial. |
| `invalid-location` | Falta el ID de parte o el número de compás del tempo. |
| `unsupported-metronome`, `unsupported-sound-tempo` | El lector no puede aplicar el tempo. Por ejemplo, un rango metronómico, una modulación métrica o `sound tempo="0"` para una pausa. |

Si falla, termina con código 2 y escribe un diagnóstico JSON en la salida de error. El lector informa sobre un tempo; un adaptador posterior se encarga de escribir el proyecto. [MusicXML direction](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/direction/) · [Metronome](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="tempo-placement"></a>

<a id="see-where-the-two-values-live-in-core"></a>
## Dónde se guardan los dos valores en Core

La [partitura de colocación del tempo](../../../../../../examples/sdk/musicxml-playback/tempo-placement.ostf) es un Core preparado para la variante explícita de 108.125 BPM. El verificador lo compara con el informe del lector y lo abre con el SDK de Python.

| Propósito | Dónde buscar | Valor |
| --- | --- | --- |
| Tempo de reproducción en el origen | `timeline.tempoChanges[0]` | `at: 0`, `bpm: 108.125` (exactamente 865/8) |
| Pulso y velocidad impresos | `notation.marks[0].tempo` | Negra con un puntillo, 90 por minuto |
| Posición escrita | `notation.marks[0].anchor` | Inicio de `opening-measure`, desplazamiento de 0/1 negras |

```sh
python examples/sdk/musicxml-playback/check_tempo_placement.py
```

El informe lleva la ubicación MusicXML y la razón para elegir 108.125 BPM. El Core de ejemplo muestra los dos campos de destino.

<a id="tempo-import-preview"></a>

<a id="preview-an-import-into-an-existing-score"></a>
## Previsualizar la importación en una partitura existente

La vista previa muestra `direction-element-not-imported` para otros elementos `direction-type` de la indicación de tempo inicial seleccionada, como `words` o `dynamics` Cada diagnóstico indica la parte, el compás y las posiciones de los hijos en el XML, numeradas desde uno. Estos elementos se conservan en el MusicXML original. Al preparar el candidato se exige el mismo SHA-256 de origen para que la aplicación pueda mostrar los diagnósticos sobre la entrada exacta. La lista abarca la indicación seleccionada.

La vista previa informa `sound-content-not-imported` cuando un elemento `sound` del pasaje seleccionado incluye otras instrucciones, como dinámica de reproducción o una orden de pedal de resonancia. La ubicación apunta al propio elemento `sound` y especifica `typeChild: 0`. La preparación estricta rechaza producir un candidato. Si se permiten omisiones, devuelve un candidato parcial de tempo con el mismo diagnóstico.

La vista previa informa `metronome-content-not-imported` en la indicación seleccionada si incluye detalles como paréntesis o una fuente específica en `per-minute`con formato propio. El modo estricto rechaza la conversión. Con omisiones autorizadas, devuelve una conversión parcial con el tempo numérico y la indicación básica. Los valores predeterminados explícitos `parentheses="no"` y `print-object="yes"` conservan la indicación básica sin pérdidas por sí mismos. [Atributos del metrónomo en MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [Atributos de per-minute en MusicXML](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/per-minute/)

Ejecuta la vista previa de Python con MusicXML de origen y Core 6.0.0 de destino. Si el origen tiene un tempo impreso, pasa el ID del compás inicial correspondiente en Notation. Para insertar una marca, indica un ID de Notation libre.

```sh
python examples/sdk/musicxml-playback/plan_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml examples/sdk/musicxml-playback/tempo-placement.ostf --measure-id opening-measure --mark-id imported-tempo
python examples/sdk/musicxml-playback/test_tempo_plan.py
```

El primer comando demuestra un conflicto entre 135 BPM de origen y 108.125 BPM ya guardados en el tick 0. Termina con código 2 y emite `playback-conflict` en JSON en la salida de error. Las pruebas también verifican reutilización e inserción cuando el tempo coincide.

```mermaid
flowchart LR
    X["MusicXML: playback value and printed mark"] --> P["Preview reads the two values"]
    C["Existing Core: tick 0 and mapped measure ID"] --> P
    P --> N["Missing → propose insertion"]
    P --> S["Equivalent → reuse"]
    P --> F["Different or ambiguous → diagnose"]
```

| Destino | Resultado de la propuesta |
| --- | --- |
| Core en el tick 0 | Reutiliza un BPM exactamente igual e inserta si falta. Diagnostica un BPM distinto o varios eventos en el tick 0. Los tempos posteriores quedan fuera. |
| Notation del compás inicial asignado | Reutiliza una sola marca visible equivalente, sin limitar el ámbito y con el mismo anclaje de compás y desplazamiento. Diagnostica una marca inicial distinta, acotada o anclada a un evento. Si falta, inserta con el ID libre indicado. |
| MusicXML con tempo solo de reproducción | Planifica el tempo Core y omite Notation. |

El llamador aporta la correspondencia de compás. La vista previa verifica su ID y que sea primero en su parte. No infiere identidad por nombres, etiquetas ni orden del array. Conserva la procedencia, registra SHA-256 de ambas entradas y emite decimales exactos. El JSON describe el plan. Abrir el Core y simular las inserciones son comprobaciones separadas. El comando no escribe las entradas ni un Core nuevo.

<a id="tempo-import-staging"></a>

<a id="generate-and-reopen-a-core-candidate"></a>
## Generar y reabrir un candidato Core

Ejecuta la preparación en el repositorio con su SDK de Python disponible. Pasa `sourceSha256` y `baseSha256` de una vista previa correcta y los mismos ID de compás y marca. El comando emite los bytes UTF-8 del candidato por la salida estándar.

```sh
python examples/sdk/musicxml-playback/stage_initial_tempo.py SOURCE.musicxml BASE.ostf \
  --source-sha256 SOURCE_SHA256 --base-sha256 BASE_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_tempo_stage.py
```

La preparación verifica ambas secuencias originales, repite la detección de conflictos e inserta solo lo que falta. Escribe el BPM y el tempo impreso como tokens JSON decimales exactos. Conserva eventos, notación y demás bytes JSON. Si reutiliza ambos valores, devuelve exactamente los bytes originales de Core.

El comando reabre el candidato con el SDK de Python antes de emitirlo. Si cambió el origen o la base, devuelve `source-changed` o `base-changed`, termina con código 2 y deja vacía la salida estándar. El candidato es una partitura Core independiente.

La función Python de referencia `stage_initial_tempo_result` vincula el candidato a un informe `ConversionResult`  . El modo estricto rechaza el candidato que contiene omisiones. Usa `allow_omissions=True` para obtener un candidato parcial con las mismas ubicaciones de pérdida. La conversión completa se refiere al tempo inicial. El informe registra el SHA-256 y la longitud en bytes del XML de entrada, el Core de base y el Core de salida si existe. Los cambios en las entradas y los conflictos de tempo siguen produciendo errores. El ejemplo usa la implementación interna del paquete Python instalado.

La prueba de distribución usa el paquete Python instalado para generar cinco resultados de tempo inicial. JavaScript lee los mismos bytes XML y prepara las mismas entradas con la API Conversion. Se comparan las vistas previas, las posiciones de las omisiones, los informes y los bytes exactos de los candidatos. Un caso parte de un score Core válido a 108.125 BPM, reutiliza ese tempo de reproducción y añade una marca de negra con puntillo a 90. Si se proporciona el paquete de esquemas, se validan esa entrada y todos los candidatos Core obtenidos. También se comprueban decimales que perderían precisión al convertirse en números de coma flotante. Un proyecto NodeNext verifica las declaraciones de Conversion instaladas. [API de tempo inicial](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

El lector TypeScript usa saxes 6.0.0 y su dependencia xmlchars 2.2.0. El archivo de bloqueo registra ambas versiones y el SDK de npm incluye sus licencias. La prueba de distribución sin red empaqueta las dependencias instaladas desde el archivo de bloqueo. [Avisos de dependencias](../../../../../../sdk/typescript/THIRD-PARTY-NOTICES)

```sh
python examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py > outcomes.json
node examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs sdk/typescript/dist/index.js outcomes.json
```

<a id="tempo-import-save"></a>

<a id="follow-a-competing-save-then-undo-and-redo"></a>
## Seguir un guardado concurrente, Undo y Redo

El host Python abre dos conexiones a una base SQLite temporal. Prepara el tempo inicial y la marca impresa como una única edición. La segunda conexión guarda un cambio de título entre la lectura preliminar y la actualización condicional de la primera.

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py
```

```mermaid
sequenceDiagram
    participant A as Tempo editor
    participant S as SQLite checkpoint
    participant B as Second editor
    A->>A: Stage the tempo and mark against the current Core
    A->>S: Read saved revision 1
    B->>S: Save the title at revision 2
    A->>S: Check revision 1 and attempt Save
    S-->>A: Reject the outdated Save
    A->>S: Reload revision 2 and stage a fresh candidate
    A->>S: Save tempo and mark together at revision 3
    A->>S: Undo and save exact title-only bytes at revision 4
    A->>S: Redo and save exact imported bytes at revision 5
```

La prueba verifica que el guardado perdedor no crea recibo y que, al recargar, se rechaza la propuesta anterior incluso con la revisión nueva. Undo recupera los bytes exactos guardados por el segundo editor. Aunque vuelvan a coincidir con la base de importación, una propuesta con revisión antigua sigue obsoleta. Redo recupera los bytes importados, incluido el título del segundo editor y el tempo posterior. Otra conexión SQLite reabre el punto final. El ejemplo usa Core independiente y una base temporal.

Tras compilar el SDK de TypeScript, ejecuta la secuencia en el host JavaScript con una versión de Node.js que incluya `node:sqlite`. Python aporta los bytes del candidato. El host JavaScript realiza por separado el cambio de título, el conflicto, la recarga, Undo y Redo. El ejecutor coteja las trazas y reabre con Python la base JavaScript para verificar los recibos.

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py --compare-javascript
```

<a id="tempo-import-ostfp"></a>

<a id="stage-the-import-inside-an-ostfp"></a>
## Preparar la importación en un OSTFP

El comando Python acepta un OSTFP 2.0 con Core 6.0 incluido. Usa `--preview` para obtener el SHA-256 del ZIP completo, del Core y del MusicXML, y las rutas que cambiarían. Pasa esos tres hashes y los mismos ID de compás y marca para emitir un candidato OSTFP.

```sh
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp --preview \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp \
  --package-sha256 PACKAGE_SHA256 --base-sha256 CORE_SHA256 --source-sha256 MUSICXML_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_ostfp_tempo_stage.py
```

```mermaid
flowchart LR
    C["Core: initial tempo and Notation mark"] --> H["New Score SHA-256"]
    H --> M["Manifest score.sha256"]
    H --> P["Routing-only Production score.sha256"]
    P --> D["Manifest documents[].sha256"]
    A["Local WAV and its resource binding"] --> K["Same member bytes and binding"]
```

| Contenido del paquete | Resultado |
| --- | --- |
| Core, recursos locales y, opcionalmente, una Production Session con solo ruteo estático | Prepara los cambios de Core, actualiza los hashes compatibles, conserva los recursos locales y vínculos, y reabre el ZIP nuevo. |
| Se pueden reutilizar todos los valores | Devuelve los bytes del ZIP original. |
| Arreglos de audio, automatización, estado de plug-ins usado por Production, otros documentos, identidad de Core con versión, historial del Manifest, miembros sin declarar o recursos externos | Si se solicita un cambio, detiene el proceso e identifica la dependencia que requiere revisión. |

El ZIP de salida usa miembros sin comprimir. Los miembros sin cambios conservan sus bytes exactos aunque cambie el empaquetado. El comando emite el candidato por la salida estándar y conserva las entradas.

<a id="tempo-import-ostfp-save"></a>

<a id="save-the-ostfp-candidate-and-restore-it-with-undo"></a>
## Guardar el candidato OSTFP y restaurarlo con Undo

Ejecuta el host de referencia de Python con dos conexiones independientes a una base SQLite temporal.

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py
```

```mermaid
flowchart LR
    A["Stage tempo against the original ZIP"] --> B["Peer saves a new Manifest title"]
    B --> C["Reject the old ZIP candidate"]
    C --> D["Reload and stage against the peer's ZIP"]
    D --> E["Save tempo and mark together"]
    E --> F["Undo restores the peer's exact ZIP"]
    F --> G["Redo restores the imported ZIP"]
```

La edición concurrente cambia el Manifest y conserva los bytes de Core. La propuesta antigua se rechaza porque está ligada al ZIP anterior. Tras importar, deshacer y rehacer, se abre el paquete guardado y se resuelven el mismo WAV y la misma ruta de flauta al máster. Se contrastan los hashes de Core y Production con el Manifest y el enlace de partitura de Production. La prueba usa almacenamiento temporal y ruteo estático. La integración DAW y los documentos dependientes del tiempo requieren comprobaciones aparte.

Tras compilar el SDK de TypeScript, ejecuta ambos hosts con una versión de Node.js que incluya `node:sqlite`.

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py --compare-javascript
```

El host JavaScript edita el título del Manifest por separado y guarda los candidatos preparados en Python en otra base. El ejecutor compara revisiones, hashes de ZIP, Core, Production y WAV y la ruta de salida. Python también lee la base de JavaScript y comprueba los cuatro recibos correctos y que el guardado rechazado no tenga recibo.

<a id="native-region-tempo"></a>

<a id="compare-tempo-changes-with-a-native-audio-region"></a>
## Comparar cambios de tempo en una región de audio nativa

Los ejemplos OSTFP colocan la misma región WAV de 8000 Hz en `[480, 1440)` ticks a 480 ticks por negra. Seleccionan los fotogramas `[2000, 10400)` y reproducen a la frecuencia nativa. El tempo fija la apertura y el cierre en el arreglo; la ventana del origen determina qué parte del WAV está disponible.

```mermaid
flowchart LR
    T["Saved region: ticks 480–1440"] --> S["120 BPM: 0.500–1.500 s"]
    T --> R["108.125 BPM: 0.555–1.665 s"]
    W["Same WAV: frames 2000–10399"] --> S
    W --> R
    R --> E["Source window runs out before the region ends"]
```

| Tempo guardado | Inicio en arreglo | Fin en arreglo | Fotograma ideal al final | Ventana de origen |
| --- | ---: | ---: | ---: | --- |
| 120 BPM | 1/2 s | 3/2 s | 10 000 | La reproducción termina antes de agotar los fotogramas. |
| 108.125 BPM | 96/173 s | 288/173 s | 1 882 000/173 | La ventana termina en 10 400. Según la reproducción nativa, los últimos 207/3460 s son silencio. |
| 120.1 BPM | 600/1201 s | 1800/1201 s | 12 002 000/1201 | La reproducción termina antes de agotar los fotogramas. |

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

La prueba lee coordenadas ideales de fotograma mediante el SDK y calcula aparte los segundos exactos del arreglo. La fase de Visit nativo y el recorte Comp usan el tempo decimal del Core original. Otro caso a 9608 Hz y 120.1 BPM avanza diez fotogramas exactos por tick: el recorte de 720 a 840 corresponde a `[4400, 5600)`. La comparación usa el SDK de TypeScript compilado. Verifica que un OSTFP con Audio Region requiera revisión tanto en vista previa como en preparación. Usa archivos temporales y calcula el comportamiento previsto sin renderizar audio.

<a id="native-region-tempo-review"></a>

<a id="review-timing-before-changing-a-project-with-a-recording"></a>
## Revisar los tiempos antes de cambiar un proyecto con una grabación

La revisión de solo lectura compara el tempo inicial guardado con el elegido de MusicXML. Supone que la región conserva sus ticks y su ventana de fotogramas de origen. Los cambios guardados posteriores permanecen, incluso dentro de la región.

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp
python examples/sdk/musicxml-playback/test_native_region_tempo_review.py
```

El informe identifica con SHA-256 el OSTFP original, el Core, el MusicXML y el WAV. Da el BPM anterior y propuesto, los ticks de la región y la ventana declarada. Informa antes y después, con racionales exactos, de los segundos de inicio y fin, el límite de fotograma alcanzado, la duración con audio de origen y la cola silenciosa. Son tiempos ideales antes de mezclar.

| Qué revisar | Ejemplo de 120 → 108.125 BPM |
| --- | --- |
| Ubicación en el arreglo | La primera muestra pasa de 1/2 s a 96/173 s. |
| Ventana de origen | El intervalo declarado sigue siendo `[2000, 10400)`. Antes se alcanza el fotograma 10 000 al final. Después se agota en 10 400 y deja una cola de 207/3460 s. |

La revisión cubre una región nativa sin silenciar, un PCM WAVE local vinculado, ruteo estático y tempo válido en tick 0. Fundidos, políticas de afinación, automatización, tomas o comps, documentos adicionales y referencias de origen sin resolver se revisan por separado. Se cotejan frecuencia, canales y fotogramas disponibles con la declaración. Para continuar, hay que aceptar expresamente los anclajes de tick y fotograma, la ubicación y la cola calculada. El informe no prepara un proyecto ni cambia las entradas.

<a id="native-region-tempo-acceptance"></a>

<a id="record-acceptance-of-the-reviewed-timing"></a>
## Registrar la aceptación de los tiempos revisados

Tras revisar la ubicación y la cola silenciosa, pasa el `reviewSha256` mostrado para registrar la decisión. Verifica el registro con los mismos archivos antes de otra operación.

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --accept-review-sha256 REVIEW_SHA256 > acceptance.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --verify-acceptance acceptance.json
```

El registro fija la revisión completa y los bytes del OSTFP, Core, MusicXML y WAV. La comprobación recalcula el informe desde los archivos actuales. Si cambia solo el Manifest o se vuelve a serializar el MusicXML, se exige otra revisión aunque coincida el BPM. La decisión queda vinculada al contenido revisado, y la aplicación controla identidad y autorización. La herramienta valida la aceptación sin escribir un OSTFP ni publicar un candidato.

<a id="native-region-tempo-candidate"></a>

<a id="stage-the-accepted-recording-tempo"></a>
## Preparar el tempo de grabación aceptado

Usa el comando separado de preparación con los archivos originales y el registro de aceptación. Emite el candidato OSTFP por la salida estándar.

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py SOURCE.musicxml BASE.ostfp acceptance.json
python examples/sdk/musicxml-playback/test_reviewed_native_region_tempo_stage.py
```

```mermaid
flowchart LR
    R["Current files and accepted timing"] --> V["Verify the review and input digests"]
    V --> T["Replace playback BPM at tick 0"]
    T --> P["Update the Score and Production hashes"]
    P --> C["Reopen the OSTFP and recheck timing"]
    W["Same WAV, region ticks and source frames"] --> C
```

El candidato modifica el BPM de reproducción en tick 0 del Core y los hashes afectados de Manifest y Production. Conserva los tempos posteriores, las marcas impresas, anclajes de tick y fotograma, vínculos y bytes WAV. Tras reabrirlo, comprueba que el tempo guardado se ajusta a la revisión aceptada. Con el mismo BPM devuelve el ZIP original. Una aceptación obsoleta o inválida devuelve un diagnóstico sin candidato. Guardar sobre el proyecto e integrar un DAW son pasos separados.

<a id="native-region-tempo-save"></a>

<a id="save-accepted-recording-timing-and-undo-it"></a>
## Guardar los tiempos de grabación aceptados y deshacer

El host de referencia Python prueba un guardado concurrente con dos conexiones a una base SQLite temporal.

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py
```

Mientras la primera conexión conserva un candidato, la segunda guarda un cambio de título en el Manifest. Falla la escritura condicional y el ZIP nuevo invalida la aceptación anterior. El ejemplo acepta expresamente otra revisión antes de generar un candidato nuevo. Undo restaura el ZIP exacto con el título del otro editor y los tiempos anteriores. Redo recupera el ZIP importado y los tiempos aceptados. Se reabren los OSTFP guardados y se cotejan WAV, anclajes, tiempos y marca impresa. Las entradas se conservan.

Tras compilar el SDK de TypeScript, usa Node.js con `node:sqlite` para comparar los hosts de referencia.

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --compare-javascript
```

```mermaid
flowchart LR
    A["Two accepted reviews and Python-staged ZIPs"] --> P["Python host and SQLite"]
    A --> J["JavaScript host and separate SQLite"]
    P --> R["ZIP identity, Save receipts, Undo and Redo"]
    J --> R
    J --> T["Native Visit frame phase and silent tail"]
    T --> C["Compare with accepted timing"]
```

JavaScript comprueba que cada aceptación fije los bytes exactos del archivo, Core, MusicXML y WAV. Recalcula los tiempos con la fase de Visit nativo del SDK. Ambos hosts realizan el guardado concurrente por separado y comparan los hashes y tiempos de los ZIP guardados. Cada lenguaje abre la base del otro y verifica los recibos correctos y la ausencia de recibo para el guardado rechazado.

Repite la comprobación con un cambio de tempo posterior dentro de la grabación.

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --inside-region --compare-javascript
```

```mermaid
flowchart LR
    A["Tick 480 · recording starts"] -->|"108.125 BPM · 96/173 s"| B["Tick 960 · later tempo change"]
    B -->|"144 BPM · 5/12 s"| C["Tick 1440 · recording ends"]
```

Tras guardar, la región empieza en `96/173` s y termina en `3169/2076` s. Las dos duraciones caben en la ventana WAV, sin cola silenciosa. Undo restaura los 120 BPM iniciales y el final en `17/12` s. Guardado, Undo y Redo conservan el evento de 144 BPM, los anclajes y los bytes del WAV. La prueba mide el proyecto guardado y las posiciones de fotograma del SDK. Falta verificar la salida de audio de un DAW.

La región abarca los ticks 480 a 1440. Tras guardar, se calculan 108.125 BPM hasta el tick 960 y 144 BPM a partir de allí. El final es `3169/2076` s después de guardar y `17/12` s tras Undo. Los hosts comparan guardado y restauración conservando el tempo posterior, la ventana de fotogramas y el WAV.

<a id="multiple-recordings"></a>

<a id="preview-the-effect-on-several-recordings"></a>
## Previsualizar el efecto en varias grabaciones

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings
```

La matriz `recordings` sigue el orden de regiones de Production Session. Cada elemento indica canal, intervalos de ticks y fotogramas de origen, hash WAV y tiempos antes y después. El ejemplo usa WAV PCM locales vinculados a regiones nativas no silenciadas, sin fundidos ni políticas de tono.

```mermaid
flowchart LR
    A["Initial BPM changes at tick 0"] --> B["Recording · ticks 480–1440"]
    A --> C["Overdub · ticks 1440–1920"]
    B --> D["Crosses the 144 BPM boundary at tick 960"]
    C --> E["Both ends move on the time axis"]
    E --> F["Still 5/12 s · same source end frame"]
```

Puedes comparar varias grabaciones sin editar el proyecto. La revisión indica el canal, la posición en segundos, el WAV y la ventana de fotogramas de cada región. En el diagrama, la segunda región ya está a 144 BPM, así que cambiar el tempo inicial no altera los fotogramas que lee.

Tras compilar el SDK de TypeScript, compara el resultado con la inspección de Visit nativo de JavaScript.

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

El ejemplo vincula un WAV distinto a cada canal. Los SDK coinciden en los hashes y tiempos antes y después. La sobregrabación de 11 025 Hz sigue leyendo `[1000,5000)` y deja `95/1764` s de silencio. La grabación de 8000 Hz no tiene cola silenciosa. La prueba compara posiciones de fotograma y cabeceras WAV.

El comando resuelve un WAV distinto para cada canal en ambos SDK y coteja las posiciones y el silencio. La grabación a 11 025 Hz agota la ventana en el fotograma 5000 y deja `95/1764` segundos de silencio. La de 8000 Hz no tiene cola silenciosa.

<a id="multiple-recordings-acceptance"></a>

<a id="accept-and-recheck-all-reviewed-recordings"></a>
## Aceptar y volver a comprobar las grabaciones revisadas

Tras revisar todas las grabaciones, sustituye `REVIEW_SHA256` por el hash del informe y guarda el registro.

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --accept-review-sha256 REVIEW_SHA256 > accepted.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --verify-acceptance accepted.json
```

```mermaid
flowchart LR
    A["OSTFP + MusicXML"] --> B["Review every region and bound WAV"]
    B --> C["User accepts the exact report"]
    C --> D["Recompute against current inputs"]
    D -->|Same report and WAVs| E["Return verified report"]
    D -->|Any input changed| F["Review again"]
```

El registro de versión 1 usa `OSTF-Native-Recordings-Tempo-Review-Acceptance`. `recordingWavSha256` sigue el orden de regiones e incluye repeticiones si comparten WAV. La verificación coteja los SHA-256 de entrada e informe y la lista ordenada. Cambiar una muestra o el título del Manifest exige otra revisión.

Tras revisar todas las regiones, pasa `reviewSha256` para crear el registro. Si cambia solo el segundo WAV o solo el título del Manifest, es necesario volver a revisar.

<a id="multiple-recordings-stage"></a>

<a id="stage-a-candidate-for-all-reviewed-recordings"></a>
## Preparar un candidato para todas las grabaciones revisadas

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py tempo.musicxml song.ostfp accepted.json --all-recordings > candidate.ostfp
```

Redirige la salida binaria a otro archivo con un intérprete que conserve los bytes de comandos nativos. La preparación verifica el registro, actualiza el BPM inicial y los hashes necesarios, y reabre el candidato para cotejar los tiempos aceptados de todas las regiones. Conserva ambos WAV y la marca impresa byte por byte.

Escribe el candidato en un archivo separado con el registro para varias grabaciones. Ábrelo de nuevo y coteja los tiempos y el WAV de cada región revisada.

<a id="multiple-recordings-save"></a>

<a id="save-the-tempo-change-and-restore-both-recordings"></a>
## Guardar el cambio de tempo y restaurar ambas grabaciones

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --all-recordings --compare-javascript
```

```mermaid
sequenceDiagram
    participant Editor
    participant Peer
    participant SQLite
    Peer->>SQLite: Save the new Manifest title
    Editor->>SQLite: Try to save the older candidate
    SQLite-->>Editor: Reject the older package revision
    Editor->>Editor: Review both recordings and accept again
    Editor->>SQLite: Save the candidate from the new revision
    Editor->>SQLite: Undo to the peer's exact OSTFP
    Editor->>SQLite: Redo to the accepted OSTFP
```

Ambos hosts conservan los dos WAV y el tempo posterior. La sobregrabación de 11 025 Hz empieza en `3169/2076` s tras guardar, vuelve a `17/12` s con Undo y recupera la nueva posición con Redo. Sigue terminando en el fotograma 5000, con `95/1764` s de silencio. Se comparan los ZIP completos por revisión guardada y los recibos correctos, y se confirma que el rechazo no crea recibo.

Si otro editor guarda primero el título, revisa ambas grabaciones antes de guardar el cambio. Undo recupera el título del otro editor y la posición previa; Redo vuelve a la posición revisada. Aún no se ha verificado la salida de DAW.

<a id="multiple-recordings-replacement"></a>

<a id="keep-a-wav-replaced-by-the-other-editor"></a>
### Conservar el WAV que sustituyó el otro editor

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --replace-overdub --compare-javascript
```

El otro editor cambia una muestra PCM en el fotograma 1200 de la ventana de sobregrabación y actualiza los hashes de Production y Manifest. Core y el primer WAV conservan sus bytes. Cambia el hash del segundo WAV aunque no cambien los tiempos. Una nueva aceptación cubre el WAV modificado. Importación, Undo y Redo conservan el WAV del otro editor.

Cambiar una muestra del segundo WAV invalida la revisión anterior aunque se conserven las posiciones. Tras revisar de nuevo, el guardado y Undo conservan el WAV de reemplazo.

<a id="multiple-recordings-move"></a>

<a id="keep-the-other-editors-placement-when-undoing-tempo"></a>
### Conservar la ubicación del otro editor al deshacer el tempo

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --move-overdub --compare-javascript
```

El otro editor mueve la sobregrabación del tick 1440 al 720, por lo que cruza el cambio a 144 BPM en el tick 960. Mantiene WAV y ventana. La revisión nueva cambia inicio y cola de silencio. Tras guardar 108.125 BPM, empieza en `144/173` s. Undo restaura 120 BPM al inicio y sitúa el comienzo en `3/4` s, manteniendo el tick 720. Redo restaura los tiempos aceptados. Los SDK cotejan el ZIP completo y ambos conjuntos de recibos SQLite.

Mover la segunda grabación al tick 720 hace que cruce un cambio posterior de tempo. Hay que revisar la posición en segundos y la cola de silencio. Deshacer el tempo conserva el tick 720 y el WAV del otro editor.

<a id="daw-tempo-capture"></a>

<a id="check-a-daws-saved-ostfps-and-isolated-audio"></a>
## Verificar los OSTFP guardados y el audio aislado de un DAW

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --compare-javascript
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --compare-javascript
```

`prepare` escribe el OSTFP inicial, el MusicXML con 100 BPM y la solicitud. `verify` lee los archivos del DAW por separado y usa la inspección nativa de Visit en Python. Tras compilar TypeScript, `--compare-javascript` compara ventanas y hashes sobre el mismo ZIP. `self-check` usa audio sintético y ZIP leídos del SQLite de referencia. `referenceStorageTrace` registra el guardado rechazado, el posterior, Undo y Redo.

```mermaid
flowchart LR
    A["seed · open the original OSTFP"] --> B["peer · move the overdub to tick 720"]
    B --> C["saved · confirm 100 BPM and save"]
    C --> D["undo · restore 120 BPM and keep tick 720"]
    D --> E["redo · restore 100 BPM"]
    B --> F["Each stage · OSTFP + 2 isolated WAVs"]
    E --> F
```

En cada etapa guarda `<stage>.ostfp` y exporta `<stage>-recording.wav` y `<stage>-overdub.wav`. Cada canal sale prefader desde tick 0, a 12 000 Hz, PCM16 mono y exactamente 28 800 fotogramas (2,4 s). Conserva el silencio inicial y final, con ganancia unitaria y sin normalización ni dither. Vuelve a revisar el MusicXML con el OSTFP del otro editor y acepta el nuevo tiempo. Transporte, mezcla e interfaz quedan fuera de la captura.

En `capture.json` añade `"profile": "OSTF-Native-Tempo-DAW-Capture-1"`, `"source": "daw-export"` y `"producer"` con el nombre y versión del DAW. Verifica estado guardado, WAV originales, desplazamiento, posición y silencio. Informa hashes y error PCM máximo. Si excede la tolerancia, identifica el primer fotograma, tramo de reproducción y ambos valores. Los fotogramas empiezan en cero. Los campos de origen y productor describen los archivos entregados. Falta una captura de DAW independiente.

Por etapa, entrega el OSTFP guardado y dos WAV prefader separados. Usa PCM16 mono a 12 000 Hz y 28 800 fotogramas desde el inicio. Undo restaura 120 BPM y conserva el tick 720 y el audio del otro editor. Las pruebas usan audio sintético; la salida del DAW sigue sin verificarse.

<a id="capture-at-48-khz"></a>
### Capturar a 48 kHz

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --sample-rate 48000 --compare-javascript
```

Usa el proyecto inicial de 48 kHz y exporta 115 200 fotogramas PCM16 mono por canal. En `capture.json` usa `OSTF-Native-Tempo-DAW-Capture-2`, como indica `request.json`. La duración sigue siendo 2,4 s. Los dos WAV de origen están a 48 kHz y permiten cotejo directo. La sobregrabación guardada suena en `[43200,59200)`.

Para un DAW a 48 kHz abre el OSTFP correspondiente y exporta 115 200 fotogramas. Ajusta el perfil de `capture.json` a `request.json`. Se siguen verificando los primeros 2,4 s.

En una prueba entre dos implementaciones, el host de referencia del SDK basado en SQLite generó los cinco archivos, y el motor de clips sin conexión de otro DAW produjo las diez pistas aisladas. Cada pista obtuvo un error PCM de cero. Queda pendiente verificar una captura generada por los comandos de edición y exportación propios del DAW.

La autocomprobación usa OSTFP preparados por el SDK para Guardar y Rehacer. Se admite otra compresión si conserva el contenido y orden: `mimetype` primero y sin comprimir, `manifest.json` segundo. El resultado separa SHA-256 del ZIP, WAV de origen por canal y WAV renderizado. Se rechaza el audio sustituido aunque sus hashes sean válidos.

Tras rechazar el candidato antiguo, la autocomprobación vuelve a revisar y lee el OSTFP guardado en SQLite. Undo y Redo también se leen de SQLite. Se admite otra compresión si conserva miembros iniciales y contenido. El informe separa los SHA-256 del ZIP, WAV de origen y WAV de salida.

<a id="submitted-save-trace"></a>

<a id="compare-a-submitted-save-trace"></a>
### Comparar un registro de guardado entregado

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --save-trace daw-capture/save-trace.json --compare-javascript
```

Usa un objeto JSON con `kind: "OSTF-Tempo-Capture-Save-Trace"`, `version: 1` y un array `steps`. La tabla parte de la revisión 11. En las dos columnas SHA-256 pon el hash del OSTFP nombrado. Usa `null` de JSON donde se indique.

| `step` | `outcome` | `expectedStorageRevision` | `storageRevision` | `baseSha256` | `ostfpSha256` |
| --- | --- | ---: | ---: | --- | --- |
| `seed` | `saved` | `null` | 11 | `null` | `seed.ostfp` |
| `peer` | `saved` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `conflict` | `rejected` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `saved` | `saved` | 12 | 13 | `peer.ostfp` | `saved.ostfp` |
| `undo` | `saved` | 13 | 14 | `saved.ostfp` | `undo.ostfp` |
| `redo` | `saved` | 14 | 15 | `undo.ostfp` | `redo.ostfp` |

La traza entregada aparece en `reportedSaveTrace` y la sintética aparte en `referenceStorageTrace`. Se admite cualquier revisión inicial entera no negativa. Cada escritura correcta avanza una vez. El rechazo deja vigentes el ZIP y la revisión del otro editor. Si se recomprime, usa el SHA-256 del archivo de salida real.

Registra las operaciones en el orden de la tabla. Tras rechazar la escritura rigen la revisión y el OSTFP del otro editor. Undo indica la revisión y el ZIP guardados. Para un archivo recomprimido anota el SHA-256 del entregado.

<a id="submitted-review-proof"></a>

<a id="verify-the-review-receipts-from-before-and-after-the-conflict"></a>
### Verificar la aceptación antes y después del conflicto

Incluye el MusicXML de ambas revisiones como `tempo.musicxml`. En `review-proof.json`, usa `kind` igual a `OSTF-Tempo-Capture-Review-Proof`, `version` 1 y los objetos completos en `beforeConflict` y `afterConflict`. Deben corresponder a `seed.ostfp` y `peer.ostfp`, respectivamente. Se recalculan ambas revisiones y se comprueban las posiciones y rangos aceptados contra Guardar y Redo.

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --save-trace daw-capture/save-trace.json --review-proof daw-capture/review-proof.json --compare-javascript
```

Se cotejan ambas aceptaciones con el OSTFP correspondiente y el MusicXML. Si cualquiera de los originales cambia, hay que revisar de nuevo. Las aceptaciones y la traza son opcionales y se pueden verificar en un mismo comando.

<a id="export-the-reference-capture"></a>

<a id="export-the-reference-capture"></a>
### Exportar la captura de referencia

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check \
  --sample-rate 48000 --compare-javascript --output reference-capture
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify reference-capture \
  --save-trace reference-capture/save-trace.json --review-proof reference-capture/review-proof.json --compare-javascript
```

El directorio nuevo contiene 19 archivos. Cinco OSTFP proceden de SQLite y diez WAV son sintéticos. Los restantes son `capture.json`, `tempo.musicxml`, `save-trace.json` y `review-proof.json`. Se conserva la etiqueta `reference`. Elige un directorio nuevo en cada ejecución.

Exporta juntos los OSTFP del host, los WAV sintéticos, el MusicXML, la traza y los recibos. Verifica con el mismo comando que una captura entregada. Usa un directorio de salida nuevo.

<a id="capture-adapter-request"></a>

<a id="read-the-capture-request-in-a-daw-adapter"></a>
### Leer la solicitud de captura en un adaptador de DAW

`prepare` genera `request.json` de tipo `OSTF-Tempo-Capture-Request` y versión 1. Las rutas de `inputs` son relativas a la solicitud. Comprueba cada SHA-256 antes de abrir. Las salidas en `captureMetadata` y `operations[].capture` son relativas al directorio de captura.

| Operación | Resultado esperado |
| --- | --- |
| `open-input-and-stage-tempo` | Captura la entrada y conserva un candidato basado en su revisión guardada. |
| `move-audio-region` | El otro editor guarda la sobregrabación en tick 720. Captura su estado. |
| `save-stale-candidate` | Rechaza el candidato antiguo. Se mantiene el estado del otro editor. Usa `capture: null`. |
| `review-and-save-tempo` | Revisa el estado guardado por el otro editor, acepta 100 BPM en tick 0, guarda y captura. |
| `undo-tempo` | Captura la posición del otro editor y el tempo inicial original. |
| `redo-tempo` | Vuelve a capturar el tempo aceptado y la posición del otro editor. |

Cada etapa indica el OSTFP y el WAV de cada ID de canal. Usa los ajustes PCM de la solicitud. La traza y las pruebas opcionales refieren los estados guardados correspondientes.

`request.json` indica el orden y los nombres de salida. El conflicto es el único paso sin archivo y conserva el último guardado del otro editor. Los SHA-256 de entrada se registran aparte.

<a id="run-a-local-capture-adapter"></a>

<a id="run-a-local-capture-adapter"></a>
### Ejecutar un adaptador local de captura

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --compare-javascript
```

El comando ejecuta el script Python o binario local con dos argumentos posicionales. Primero, el `request.json` verificado junto a sus entradas; segundo, el nuevo directorio de salida. Conserva los bytes de entrada como `seed.ostfp`. Si se escribe `review-proof.json`, incluye el MusicXML intacto como `tempo.musicxml`. Si se escribe `save-trace.json`, se comprueba automáticamente.

El plazo predeterminado es de 900 segundos. Cámbialo con `--timeout SECONDS`. El informe incluye los SHA-256 del adaptador y la solicitud. La etiqueta de origen viene de `capture.json`. El ejecutor se probó con salida sintética.

El adaptador recibe una solicitud verificada y un nuevo directorio. Se cotejan OSTFP, WAV y cualquier traza o aceptación entregada. Salir correctamente con una aceptación obsoleta también falla.

Si el adaptador termina correctamente con un conjunto incompleto, el error enumera todos los archivos que faltan. Ante un plazo agotado o salida no nula, se informa del fallo y se conservan los archivos escritos.

[Exigir al adaptador evidencia de guardado y tiempos](DAW_DIAGNOSTICS.md#require-adapter-evidence)

Se enumeran todos los archivos que faltan. Lo ya escrito se conserva incluso tras agotar el plazo o una salida anormal.

<a id="capture-mismatch-diagnostics"></a>

<a id="identify-a-mismatched-channel-or-stage"></a>
### Identificar el canal o etapa que no coincide

Si cambió un WAV de origen, informa ruta, canal y SHA-256 esperado y observado. Identifica otro canal si coincide con su origen. Si una pista de salida difiere, indica el primer fotograma PCM y las demás referencias que coinciden dentro de la tolerancia en todo el tramo. Puede haber varias, como el guardado del otro editor y Undo.

Si se sustituyó un WAV, se indica archivo, canal y ambos SHA-256. Si difiere la salida, se indica el primer fotograma y otros archivos que coinciden por completo. Se enumeran todos los pasos que suenan igual, como el guardado del otro editor y Undo.

Un OSTFP válido en una etapa equivocada indica los estados de referencia coincidentes, incluso recompreso. Una región con un origen incorrecto muestra ambos ID aunque los WAV originales sigan intactos.

Un OSTFP de otra etapa indica las etapas coincidentes incluso recompreso. Si solo cambió el origen de la región, el informe muestra la región y los ID esperado y observado.

<a id="capture-json-diagnostics"></a>

<a id="read-a-json-diagnostic"></a>
### Leer un diagnóstico JSON

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --diagnostics-json
```

Con esta opción, si falla la verificación, `verify` y `run-adapter` devuelven código 2 y un objeto JSON por stderr. Siempre incluye `code` y `message`. El stderr del adaptador no se mezcla con el diagnóstico.

| Código | Detalles |
| --- | --- |
| `archive-state-mismatch` | `stage` y `part` discrepante |
| `source-wav-mismatch` | `stage`, `channelId`, `memberPath` y SHA-256 esperado y observado |
| `region-source-mismatch` | `stage`, `regionId`, `channelId` y ambos ID de recurso |
| `stem-pcm-mismatch` | `stage`, `channelId`, `stemPath`, primer `frame` distinto, muestras y límites de error |
| `wav-format-mismatch` | `wavPath`, `expected`, `observed` y `mismatchedFields` para frecuencia, canales, profundidad y fotogramas |
| `wav-invalid` / `wav-truncated` | `wavPath`; si el PCM está truncado, bytes esperados y observados |
| `capture-files-missing` | `missingFiles` |
| `adapter-exit` / `adapter-timeout` | `exitStatus` o `timeoutSeconds` |
| `save-trace-invalid` / `review-proof-invalid` | Forma, tipo o versión de evidencia inválidos |
| `save-trace-mismatch` | `step`, `field`, revisión, hash o resultado `expected` y `observed` |
| `review-acceptance-failed` | `step` del recibo, `stage` de captura, `reason` y hashes esperados y observados del OSTFP y MusicXML |
| `review-timing-mismatch` | `stage`, tempo y tiempos de grabación aceptados y observados |
| `capture-json-invalid` | `file` y, para errores de sintaxis, `line`, `column` y `characterOffset` |
| `capture-json-encoding` | `file`, `encoding` y `byteOffset` |
| `capture-file-too-large` | `file`, `limitBytes` y `observedAtLeastBytes` |
| `capture-verification-failed` | Otros errores de verificación |

Si la salida coincide con otra referencia, aparece `referenceMatches`. Contiene archivos para diferencias de OSTFP o PCM, e ID de canal para diferencias del WAV de origen.

Usa el código JSON para identificar el problema. Si difiere el PCM, se indica el primer fotograma y las coincidencias están en `referenceMatches`.

Si el formato WAV difiere, `expected` y `observed` contienen los cuatro ajustes y `mismatchedFields` solo los distintos. Una cabecera ilegible y un PCM truncado tienen códigos diferentes.

Un desacuerdo en la traza identifica operación y campo. Para Undo obsoleto, `step` es `undo` y `field` es `expectedStorageRevision`; se incluyen la revisión exigida y la entregada.

Las líneas y columnas empiezan en 1; los desplazamientos de caracteres y bytes, en 0. Se deja de leer al detectar exceso de tamaño, por lo que `observedAtLeastBytes` es un límite inferior del tamaño.

<a id="diagnostic-fixture"></a>

<a id="try-the-diagnostics-without-a-daw"></a>
### Probar los diagnósticos sin un DAW

[Diagnósticos de captura DAW en cuatro idiomas](DAW_DIAGNOSTICS.md)

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

El fixture de versión 1 exporta seis capturas sintéticas a 12 kHz: pista ausente, frecuencia incorrecta, punto OSTFP erróneo, revisión Undo obsoleta, aceptación reutilizada y JSON inválido. `expectations.json` indica el código de salida y campos requeridos. Activa `--save-trace` o `--review-proof` según la marca del caso. Los campos esperados son un subconjunto del diagnóstico.

Los archivos sintéticos permiten probar sin abrir un DAW. Cada carpeta tiene un defecto. Usa `expectations.json` para cotejar la salida y los campos exigidos con el JSON del adaptador.

`--check` ejecuta el verificador en todos los casos exportados. Exige el código previsto, stdout vacío y un diagnóstico JSON con los campos requeridos por stderr. El ejecutor emite un informe por stdout y termina con código 1 si algún caso difiere, incluso si el defecto fue corregido y ahora pasa.

`--check` devuelve un informe JSON para todos los casos y termina con código 1 si falta algún error esperado.

Las tareas independientes de diagnóstico en Ubuntu del flujo SDK de develop ejecutan ambas frecuencias con capturas sintéticas. Conservan `ostf-tempo-diagnostic-report` a 12 kHz y `ostf-tempo-diagnostic-report-48k` a 48 kHz.
