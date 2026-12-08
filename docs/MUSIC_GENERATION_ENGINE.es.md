# Propuesta de Music Generation Engine

[![English](images/nav/lang-en.svg)](MUSIC_GENERATION_ENGINE.md) [![日本語](images/nav/lang-ja.svg)](MUSIC_GENERATION_ENGINE.ja.md) [![Español](images/nav/lang-es.svg)](MUSIC_GENERATION_ENGINE.es.md) [![简体中文](images/nav/lang-zh.svg)](MUSIC_GENERATION_ENGINE.zh.md)

**Dirección aprobada.** La capacidad inicial está disponible en develop. El primer objetivo es generar acordes en cuatro compases vacíos sin conexión y usar el mismo proceso de revisión y adopción para candidatos de una IA externa.

La primera fase aprobada del SDK genera cuatro compases de armonía fuera de línea en un Core 6.0.0 independiente mediante TypeScript/JavaScript y Python. La misma validación admite un proveedor del llamador y devuelve un Core para revisión. La edición acotada de un OSTFP existente verifica ambas identidades, actualiza las referencias compatibles y conserva los adjuntos. El transporte de IA real se tratará por separado. [API y ejemplos de armonía fuera de línea](read/es/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Diseño actual y alcance

| Área | Funciones actuales | Trabajo propuesto |
| --- | --- | --- |
| Core | `ppq` y `timeline` contienen el reloj musical, las secciones, el tempo, el compás y los cambios de armadura. `harmony.chords[]` y `harmony.scales[]` contienen eventos temporales. Las notas viven en `tracks[].clips[].notes[]` y usan posiciones locales al clip. | Usar los acordes existentes. Coste bajo para el mapeo. |
| Generative Music | La versión 1.2.0 de OSTF 6.0 vincula contexto, peticiones, motores, ofertas, candidatos, evaluaciones y adopciones. TypeScript y Python inspeccionan vinculaciones y contextos activos. La validación de diferencias del borrador cubre notas en clips de una pista. | Añadir generación local y validar diferencias de armonía. Coste medio. |
| Exchange e IA | Generation Exchange 1.1 vincula las peticiones y los resultados a sus bytes exactos. Los adaptadores gestionan autorización de ámbito, envío, consulta y reconexión. | Reutilizar un adaptador con sus vinculaciones de versión. Validar por separado un posible intercambio para 6.0. Coste medio o alto. |
| Analysis | Se inspeccionan registros, hipótesis y referencias de Audio Model. Se miden propiedades de muestras con las herramientas WAV y la comparación PCM. | Las futuras estimaciones son contexto opcional. El primer generador usa compás y tonalidad explícitos. |
| Portable DSP | La biblioteca C++ independiente procesa búferes. Los SDK ejecutan subconjuntos declarados de grafos de OSTFP. | El anfitrión conecta la preescucha o el renderizado. El módulo de generación no depende de DSP para compilar ni ejecutarse. |
| Validator y Converter | Validator informa qué estructura, referencias y semántica verificó. Converter informa resultados y pérdidas de conversión. | Reutilizar los controles y verificar la diferencia del candidato. Exportar el resultado adoptado por las rutas existentes compatibles. Coste medio. |

[Vista general](OVERVIEW.es.md#generation) · [Especificación 6.0](../spec/6.0/SPECIFICATION.md) · [Vinculaciones de ediciones](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [Cobertura del SDK](read/es/docs/SDK_COVERAGE_PLAN.md)

## Arquitectura y dependencias

```mermaid
flowchart LR
    App["Aplicación"] --> Req["Petición + contexto inmutable"]
    A["Analysis opcional"] -. observaciones .-> Req
    Req --> P{"Generation Provider"}
    P --> Local["Motor local: armonía, melodía, bajo, ritmo y frase"]
    P --> AI["Adaptador de IA externa"]
    P --> Other["Proveedor de terceros"]
    Local --> C["Candidato y referencia a los bytes"]
    AI --> C
    Other --> C
    C --> V["Validación de alcance, requisitos y vigencia"]
    V --> H["Adopción y deshacer en el anfitrión"]
    H --> Core["Core / OSTFP"]
    Core --> R["Preescucha y renderizado"]
    DSP["Portable DSP independiente"] --> R
```

El módulo puro depende de los tipos, relojes y validación de Core. El programa anfitrión adjunta los adaptadores de transporte, credenciales, análisis y audio. El anfitrión comprueba la revisión al aplicar el candidato en una edición que se puede deshacer.

## Integración con el formato y la API

- **Petición y contexto.** Usar `requests[]`, `contexts[]` y `baseContextId` de Generative Music. Distinguir alcance de escritura, contexto de lectura y material protegido. Especificar Source Tick y PPQ.
- **Resultado e historial.** Usar `candidates[]` y `adoptions[]`. El historial del trabajo de Exchange sigue siendo el del transporte. La propiedad Core `generation` conserva sus propias dependencias.
- **Tonalidad y condiciones.** Usar el Core vinculado, `conditioning` y `constraints[]`. Rechazar condiciones obligatorias desconocidas. Proponer un recurso tipado y versionado si las condiciones compartidas de tonalidad o cadencia requieren una ampliación.
- **Motor, metadatos y semilla.** Usar `engines[].engine.id`, `version`, el origen, las evaluaciones y el campo de reproducción opcional. La receta fija funciona sin semilla. Una semilla futura identifica una secuencia del motor concreto.

El primer candidato es simbólico y de tipo `score-data`. Cada acorde requiere `id`, `start`, `duration`, `label` y usa `root: {step, alter}` con `intervals`. Se conservan acordes existentes, notas, audio y rangos protegidos. Verificar la combinación de puntero de armonía y tiempo, la selección resultante y los hashes de compañeros en archivos reales. El verificador actual de diferencias de notas no acepta cambios en la raíz de Core. La fase inicial conserva los esquemas y formatos. Exchange 1.1 sigue usando las versiones y los bytes originales que admite.

Propuesta de API. `GenerationProvider.describeCapabilities()` y `describe_capabilities()` exponen ofertas acotadas. `generateHarmony(request, provider, limits)` y `generate_harmony(...)` devuelven un candidato o diagnóstico. `verifyHarmonyCandidate` y `verify_harmony_candidate` aplican la misma validación a un proveedor local o externo. El anfitrión adopta el candidato y conserva Undo. El transporte controla autorización, reconexión y estados. La desconexión no confirma una cancelación.

## Implementación mínima, fases y pruebas

1. **A–D.** Revisar los contratos, dependencias, selectores y API. Validar el alcance de armonía con un paquete real antes de declarar soporte. Coste bajo o medio.
2. **E, tras aprobación.** Un candidato para cuatro compases de 4/4 sin acordes previos, en una tonalidad mayor explícita. Usar I–IV–V–I. En do mayor, PPQ 960 y origen 0, C–F–G–C tendrá posiciones 0, 3840, 7680 y 11520, cada acorde de 3840 Tick. Son valores esperados. Ejecutar JavaScript y Python sin red. Guardar, validar y reabrir Core. Coste medio.
3. Comparar proveedores con el mismo verificador. Probar revisión obsoleta, salidas alteradas o fuera de alcance, cancelación y resultados tardíos. Evaluar la vinculación Exchange 6.0 aparte. Coste medio o alto.
4. Incorporar melodía, bajo, ritmo y frases de varios instrumentos de forma gradual. Cada parte mantiene sus propios rangos y referencias. Adoptar las partes juntas en una transacción. Las probabilidades, gramáticas o patrones pertenecen a los motores. Coste medio o alto.

Las pruebas cubren otras resoluciones PPQ, posiciones de compás, grafías enarmónicas, solapamientos, rangos protegidos, IDs repetidos, límites enteros, condiciones obligatorias y conservación del original. Mantener las pruebas de Validator y Converter y los ejemplos de los SDK.

Los dos Validator existentes aceptaron una copia del Core 6.0 vacío con los cuatro acordes escritos a mano. Devolvieron cero diagnósticos y el mismo SHA-256 (09360225a9acaa24809b59e77fa3af65c1ad1a03293c1f3edf7bc09fb352d7a3). La prueba verifica la representación en Core. Quedan por verificar la ejecución del motor, el selector de armonía y la adopción en paquetes.

El campo opcional `ending` admite `tonic` (I), `dominant` (V) y `plagal` (IV–I, o iv–i en menor natural). Con el proveedor integrado, `plagal` da C–Am–F–C en do mayor y Am–F–Dm–Am en la menor natural. Prueba `--plagal-ending` en cualquiera de los ejemplos. El SDK comprueba los grados requeridos al generar y aplicar candidatos de cualquier proveedor. Si no coinciden, devuelve `SDK.INVALID_STRUCTURE`. Al omitir el campo, la receta integrada sigue dando C–F–G–C en do mayor y un proveedor externo puede terminar en cualquier grado diatónico.

Usa `--harmonic-minor --dominant-ending` en cualquiera de los ejemplos `offline-harmony` para generar Am–F–Bdim–E. En menor natural el último acorde es Em. El séptimo grado sube de sol a sol♯ y el acorde de mi queda con intervalos [0, 4, 7]. Indica `mode: "harmonic-minor"` en la solicitud. El SDK conserva la tonalidad menor escrita y compara las escalas activas con [0, 2, 3, 5, 7, 8, 11]. Un Provider externo recibe el mismo modo y puede devolver grados como III+ o vii°. Los acordes pasan por la validación antes de guardarse.

```mermaid
flowchart LR
    A["La menor natural · G"] --> B["Em · E G B"]
    C["La menor armónica · G♯"] --> D["E · E G♯ B"]
```

Asigna a `seed` un entero entre 0 y 4294967295 para obtener una receta repetible con el final solicitado. En do mayor, `--plagal-ending --seed 4` da C–Dm–F–C. Las recetas integradas con semilla usan la versión de motor `2`. El SDK entrega la semilla a los proveedores y comprueba su coincidencia al preparar el Core para adoptar el candidato. Los acordes se guardan en los campos existentes de Core.

<a name="local-harmony-provider"></a>

## Llamar a un proveedor armónico en otro proceso local

Los anfitriones JavaScript y Python llaman al mismo proceso Python local. El SDK prepara un contexto de solo lectura y la aplicación pasa tonalidad, modo, final, PPQ y posición en Source Tick. La partitura original, su identidad y los intervalos protegidos quedan en el anfitrión. El proceso devuelve el identificador de correlación, el identificador y la versión del motor y cuatro grados diatónicos.

```mermaid
flowchart LR
    Context["HarmonyGenerationContext"] --> Host["JavaScript / Python app"]
    Host -->|"JSON · stdin"| Worker["Python worker"]
    Worker -->|"4 degrees · stdout"| Host
    Host -->|"HarmonyProviderResult"| Sdk["generateHarmony → materializeHarmonyCandidate"]
    Sdk --> Core["Core"]
```

```sh
node examples/sdk/local-harmony-provider.mjs /path/to/python
python examples/sdk/local-harmony-provider.py
python examples/sdk/test_local_harmony_provider.py
```

El mensaje de versión 1 pertenece a este ejemplo de adaptador. La aplicación limita el intercambio a 4 KiB por flujo y 3 segundos. El SDK valida los grados antes de producir otro Core. En Windows, ambos generaron C, F, Dm y G en Source Tick 0, 3840, 7680 y 11520 y obtuvieron un Core idéntico byte a byte. Ambos rechazaron un identificador incorrecto, un final incompatible, una respuesta demasiado grande y el tiempo agotado.

Usa `--harmonic-minor --waltz --seed 9` con cualquiera de los hosts. El proceso recibe el modo menor armónico y un compás de 2880 ticks. Devuelve cuatro grados, incluido el séptimo, con versión 3 del motor. Ambos hosts guardan Am, Bdim, Sol♯dim y E en los Source Ticks 0, 2880, 5760 y 8640 y obtienen el mismo SHA-256 del Core.

Este pequeño adaptador reutiliza el contrato de proveedores. Conserva los esquemas de Core y Generation Exchange. Generation Exchange gestiona el ciclo de vida de los trabajos y sus cancelaciones. Una conexión con modelos externos requiere gestionar alcance, autorización y ciclo de vida. [JavaScript host](../examples/sdk/local-harmony-provider.mjs) · [Python host](../examples/sdk/local-harmony-provider.py) · [Worker](../examples/sdk/local-harmony-worker.py)

Añade `--seed 9` a cualquiera de los comandos para enviar una semilla al proceso local. La receta con semilla del proveedor devuelve C–Dm–F–G. Ambos anfitriones muestran la semilla, la versión del motor, las posiciones de los acordes y el hash de Core. La solicitud JSON incluye la semilla cuando se especifica.

Añade `--waltz --seed 9` a cualquiera de los anfitriones para enviar 3/4 fijo al proveedor local. A 960 PPQ el proceso recibe `ticksPerBar: 2880`. Ambos anfitriones escriben el mismo Core con C, Dm, F y G en 0, 2880, 5760 y 8640.

Usa `--meter-context --six-eight` para enviar `context.meter: "6/8"` al proceso local con la versión 2 del protocolo. A 960 PPQ, `--waltz` envía `"3/4"` con el mismo `ticksPerBar: 2880`. El proceso puede elegir otra progresión en función del compás explícito. Sin `--meter-context`, se usa la versión 1 para conservar los campos que esperan los procesos existentes. El proceso incluido produce el mismo Core con ambas versiones.

<a name="audition-generated-harmony"></a>

## Escuchar los acordes generados en Portable DSP

La aplicación lee las raíces y los intervalos en semitonos del Core revisado y elige un voicing sencillo de escucha. Convierte Source Tick a cuadros enteros acumulando la duración exacta de cada segmento de tempo. Portable DSP recibe los eventos y renderiza tres voces en el WAV.

```mermaid
flowchart LR
    Harmony["Harmony Provider"] --> Core["Core revisado · harmony.chords"]
    Core --> App["Aplicación de escucha · Source Tick → cuadro"]
    App --> Program["JSON · note-on / note-off"]
    Program --> DSP["Portable DSP independiente · 3 voces"]
    DSP --> WAV["PCM16 WAV"]
```

```sh
python examples/sdk/preview-generated-harmony.py cadence.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so cadence.json cadence.wav --voice-pool 3 4096 --block-frames 4096
```

La prueba en Windows usó 120 BPM, PPQ 960 y 48 kHz. C, F, G y C empiezan en los cuadros 0, 96 000, 192 000 y 288 000. Cada acorde reserva 2 400 cuadros para la liberación. El WAV estéreo de ocho segundos coincidió byte a byte con bloques de 257 y 4 096 cuadros.

Para cambiar a 90 BPM dentro del segundo compás, ejecuta `python examples/sdk/preview-generated-harmony.py slower.json --tempo-change 5760 90`. Los acordes empiezan en 0, 96 000, 208 000 y 336 000, y el WAV tiene 464 000 cuadros. Los límites entre muestras se rechazan.

Ejecuta `python examples/sdk/preview-generated-harmony.py plagal.json --ending plagal` para escuchar C–Am–F–C. En otra ejecución con un nombre de salida distinto, añade `--mode minor` para obtener Am–F–Dm–Am. Pasa el programa resultante al mismo renderizador de Portable DSP. A 48 kHz ambos ejemplos dan ocho segundos de PCM16 estéreo y sus bytes coinciden entre bloques de 257 y 4096 fotogramas. `--ending dominant` permite acabar en el quinto grado.

Ejecuta `python examples/sdk/preview-generated-harmony.py waltz.json --waltz --tempo-change 4320 90` y pasa `waltz.json` al mismo renderizador WAV independiente. A 48 kHz los acordes empiezan en 0, 72000, 156000 y 252000. El WAV estéreo dura 348000 cuadros (7,25 s). En Windows el resultado fue idéntico con bloques de 257 y 4096 cuadros.

<a name="first-melody-generator"></a>

## Primera propuesta del generador de melodías

La aplicación selecciona una pista melódica existente y un clip vacío, identifica el Core original y pide un compás completo de 4/4. La solicitud incluye el Source Tick del compás y una altura MIDI para la fundamental. El primer generador requiere una tríada definida que cubra el compás y coloca fundamental, tercera, quinta y tercera en negras.

El ejemplo elige `lead` → `lead-clip`. El clip empieza en Source Tick 3360, y el compás empieza en 3840. Al escribir `notes[].start`, se resta el inicio del clip.

| Source Tick | Tick local del clip | Altura MIDI |
| ---: | ---: | ---: |
| 3840 | 480 | 60 |
| 4800 | 1440 | 64 |
| 5760 | 2400 | 67 |
| 6720 | 3360 | 64 |

El escritor añadiría cuatro notas solo al arreglo `notes` del clip. Conserva la pista de acompañamiento, el acorde, la tonalidad y la posición del clip. Antes de aplicar, revisa la identidad del Core, los ID, las alturas y los límites. Rechaza notas melódicas solapadas, intervalos protegidos, tomas sin resolver y Clip Choices. Si se omite la velocidad, se conserva su ausencia.

Reutiliza la lectura por intervalos y el editor JSON que conserva los bytes. El verificador de notas de Generation en borrador ya comprueba pista y límites temporales en paquetes. La versión local añade una selección de clip y limita la operación a agregar notas. El esquema publicado sigue intacto. Coste medio para las dos bibliotecas y sus pruebas compartidas.

El resultado escrito a mano pasó el Validator de Core y los lectores de notas de ambos SDK. La API acotada ya está disponible en TypeScript/JavaScript y Python. Genera y verifica las mismas posiciones antes de devolver un Core separado. [Core de ejemplo](../examples/sdk/melody-clip.ostf)

El SDK puede incorporar un candidato en un OSTFP existente con rutas de mezcla y un adjunto. Comprueba ambas identidades. El ejemplo añade cuatro notas a `lead-clip` y conserva la ruta entre `lead-mixer` y `master`. [Ejemplo OSTFP](../examples/sdk/melody-routing.ostfp)

Melody admite 3/4 fijo cuando el clip y una tríada estructurada cubren el compás. Ejecuta cualquiera de los ejemplos `offline-melody` con `--waltz`. A 960 PPQ el compás empieza en el Source Tick 2880 y el clip en 2400. Do4, Mi4 y Sol4 empiezan en 2880, 3840 y 4800, posiciones 480, 1440 y 2400 dentro del clip. El proveedor obtiene `beatsPerBar: 3` (`beats_per_bar` en Python) y devuelve tres índices. Sin ese campo, se usan cuatro pulsos.

<a name="first-bass-generator"></a>

## Primera propuesta del generador de bajo

La aplicación elige una pista y un clip vacío por ID, y pasa el Source Tick inicial de un compás de 4/4 y la fundamental en MIDI. Core guarda el bajo como notas en una pista `melodic`. La aplicación decide la función de esa pista en el arreglo.

El primer patrón usa una blanca en la fundamental, una negra en la quinta de la tríada escrita y una negra en la fundamental. Con PPQ 480 y un inicio de clip en 1680, se guardan y leen los siguientes valores.

| Intervalo en Source Tick | Inicio en el clip | Duración en ticks | Altura MIDI |
| --- | ---: | ---: | ---: |
| 1920–2880 | 240 | 960 | 36 |
| 2880–3360 | 1200 | 480 | 43 |
| 3360–3840 | 1680 | 480 | 36 |

Se pueden reutilizar las comprobaciones de identidad, ámbito, identificadores y solapes de Melody. Un proveedor externo podrá elegir fundamental o quinta en los mismos tres espacios. Otros patrones y la incorporación al paquete quedan para más adelante. Ambos SDK leyeron el ejemplo preparado a mano y conservaron la pista principal. El validador de Core aceptó la entrada y el ejemplo. El coste es medio entre ambos SDK y las pruebas compartidas. [Entrada Core de bajo](../examples/sdk/bass-clip.ostf)

TypeScript/JavaScript y Python ya generan y aplican este patrón en un Core independiente. Ambas versiones coinciden byte por byte en la salida, y las pruebas cubren el proveedor integrado y uno externo.

Usa `--waltz` en cualquiera de los ejemplos de bajo. En 3/4 fijo a 480 PPQ, la fundamental va del Source Tick 1440 al 2400 y la quinta del 2400 al 2880. Las posiciones dentro del clip son 240 y 1200. El proveedor recibe el contexto de tres pulsos y devuelve dos índices de altura.

<a name="first-rhythm-generator"></a>

## Primera propuesta del generador de ritmo

Selecciona por ID una pista `drum` y un clip vacío. Su `drumKitId` identifica un kit declarado. La aplicación proporciona tres Sound Slot ID globales distintos del kit para bombo, caja y charles cerrado.

El primer patrón de 4/4 coloca bombo en 1 y 3, caja en 2 y 4 y charles en cada corchea. Pueden coincidir notas de ranuras distintas. El ejemplo usa PPQ 480, inicio del clip 1680 e inicio del compás 1920. Cada evento dura 120 ticks y se guarda en `notes` con `soundSlotId`.

```text
     1   &   2   &   3   &   4   &
bd   ×   ·   ·   ·   ×   ·   ·   ·
sd   ·   ·   ×   ·   ·   ·   ×   ·
hh   ×   ×   ×   ×   ×   ×   ×   ×
```

Ambos SDK leyeron los 12 eventos del ejemplo preparado a mano, incluidos los simultáneos. El validador de Core aceptó la entrada y la salida. El generador reutiliza los controles de identidad y alcance y verifica pertenencia al kit, subdivisiones exactas y duplicados. El esquema actual admite estos eventos. Coste medio. [Entrada Core de ritmo](../examples/sdk/rhythm-clip.ostf)

TypeScript/JavaScript y Python ya implementan este ritmo. Sus proveedores integrados producen los mismos 12 eventos y los mismos bytes. Los proveedores propios pueden elegir posiciones y ranuras de la cuadrícula.

En 3/4 fijo hay seis posiciones de corchea. Rhythm pone bombo en los pulsos 1 y 3, caja en el 2 y charles cerrado en cada corchea, nueve golpes en total. Ejecuta `offline-rhythm` con `--waltz`. Un proveedor propio admite posiciones 0–5 y hasta 18 golpes distintos.

<a name="first-phrase-generator"></a>

## Primera propuesta del generador de frases

Añade `--mixed-meter` a cualquiera de los ejemplos `offline-phrase` para generar dos notas de melodía, dos de bajo y ocho golpes de batería en un compás de 6/8 tras una introducción en 4/4. A 480 PPQ, las tres partes comienzan en el Source Tick 1920. El compás termina en el tick 3360, donde comienza el 3/4. El compás activo define la cuadrícula y la selección debe terminar antes del siguiente cambio o justo en él.

Una solicitud de frase elige clips de melodía, bajo y ritmo para el mismo compás de 4/4 en tres pistas distintas. El ejemplo usa una tríada de Do y un kit de tres ranuras. Todos los candidatos se vinculan al mismo Core original y compás.

Primero se verifica cada candidato contra el Core original. Luego se reúnen solo las tres listas `notes` en un Core nuevo respetando el inicio de cada clip. El host puede guardar el resultado como una edición. Una entrada desactualizada, un destino repetido o una parte inválida detienen toda la operación.

| Parte | Inicio del clip | Primer tick guardado | Eventos |
| --- | ---: | ---: | ---: |
| Melody | 1680 | 240 | 4 |
| Bass | 1440 | 480 | 3 |
| Rhythm | 1440 | 480 | 12 |

Ambos SDK leyeron 4 notas de melodía, 3 de bajo y 12 golpes desde Source Tick 1920. El validador de Core aceptó la entrada y el ejemplo combinado. Se reutilizan las comprobaciones individuales y se añade un resultado atómico. Coste medio. Ambos SDK reutilizan la edición de paquetes para aplicar las tres partes a un OSTFP con Production limitada al enrutamiento. Conservan las tres rutas y el adjunto. El transporte externo queda pendiente. [Entrada Core de frase](../examples/sdk/phrase-clips.ostf) [Ejemplo OSTFP](../examples/sdk/phrase-routing.ostfp)

Ejecuta cualquiera de los ejemplos `offline-phrase` con `--waltz --existing-project` para usar el proyecto en 3/4 con enrutamiento. Los dos SDK reabrieron el mismo proyecto de 6219 bytes, con las tres rutas al máster y el adjunto intactos. [Proyecto en 3/4 con enrutamiento](../examples/sdk/phrase-routing-waltz.ostfp)

En cualquiera de los dos lenguajes, añade `--output-project reviewed.ostfp` para guardar el proyecto generado en una ruta nueva. Los comandos siguientes permiten escuchar el segundo compás en PCM24. El WAV usa las notas del Core empaquetado y el OSTFP conserva el enrutamiento de producción y el adjunto.

```sh
python examples/sdk/offline-phrase.py --waltz --existing-project --output-project reviewed.ostfp
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY reviewed.ostfp audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues --sample-bits 24
```

TypeScript/JavaScript y Python ya generan y aplican los tres candidatos en un Core. Los ejemplos producen los mismos 2.891 bytes. Las pruebas cubren una parte inválida, una entrada obsoleta y el límite de tamaño del resultado.

<a name="sequence-two-phrase-bars"></a>

### Generar un arreglo de dos compases

La aplicación genera un compás de do en tres clips vacíos y lo comprueba en memoria. Usa ese Core intermedio como entrada para generar un compás de fa en otros tres clips vacíos. Ambas etapas llaman a la API de un compás. La aplicación escribe un único Core completo en la salida estándar cuando las dos etapas tienen éxito. Si un clip del segundo compás está deshabilitado, el proceso se detiene antes de emitir el Core.

```sh
node examples/sdk/offline-phrase-sequence.mjs
python examples/sdk/offline-phrase-sequence.py
```

Con PPQ 480, un compás tiene 1920 Source Ticks. El segundo clip melódico empieza en 1680. Su primera nota se guarda en el Tick 240 del clip y suena en el Source Tick 1920. Cada compás contiene cuatro notas de melodía, tres de bajo y doce golpes de batería. [Core](../examples/sdk/phrase-two-bars.ostf) · [JavaScript](../examples/sdk/offline-phrase-sequence.mjs) · [Python](../examples/sdk/offline-phrase-sequence.py)

<a name="audition-generated-phrase"></a>

### Escuchar la melodía y el bajo

La aplicación lee las notas de melodía y bajo en Source Ticks, convierte sus posiciones a fotogramas de audio y envía un programa de dos voces al renderizador independiente. A 112 BPM redondea cada posición racional al fotograma más cercano a 48 kHz y al par en caso de empate. El segundo compás empieza en el fotograma 102857. El WAV tiene 205714 fotogramas PCM16 estéreo.

```sh
python examples/sdk/offline-phrase-sequence.py > phrase.ostf
python examples/sdk/preview-generated-phrase.py phrase.ostf phrase.json
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py \
  /path/to/libportable_dsp_c.so phrase.json phrase.wav --voice-pool 2 4096 --block-frames 4096
```

## Propuesta para la vista general

Bajo Generation, mostrar el motor local y el proveedor externo como entradas al mismo flujo de candidatos. Los acordes adoptados se guardan en Core. Analysis añade observaciones opcionales y Portable DSP actúa durante la preescucha o el renderizado. Etiquetar el motor local como propuesta hasta verificar su ejecución.

<a id="generation-bar-numbering"></a>

## Source Ticks y numeración de compases

La generación usa posiciones Source Tick medidas desde 0. Con 480 PPQ en 4/4, los dos primeros compases empiezan en 0 y 1920. `timeline.barOrigin` con valor 1 cambia la numeración que se muestra. Harmony, Melody, Bass, Rhythm y Phrase conservan tanto estas posiciones como la numeración guardada.

Harmony también admite 3/4 fijo a partir del compás declarado en el tick 0. Con el SDK instalado, ejecuta `node examples/sdk/offline-harmony.mjs --waltz` o `python examples/sdk/offline-harmony.py --waltz`. A 960 PPQ, el proyecto reabierto contiene C, F, G y C en los ticks 0, 2880, 5760 y 8640.

Usa `--six-eight` para conservar el compás compuesto en Core. Cada acorde ocupa seis corcheas. A 960 PPQ, sus posiciones coinciden con las del ejemplo 3/4. Los ejemplos independientes de Bass y Phrase también aceptan `--six-eight`. A 480 PPQ, el bajo comienza en los Source Ticks 1440 y 2160 y cada nota dura 720 ticks. Phrase reúne dos notas de melodía, dos de bajo y ocho golpes.

Usa `--mixed-meter` con cualquiera de los ejemplos `offline-harmony` para generar cuatro compases de 6/8 después de una introducción en 4/4 a 480 PPQ. Al reabrir el OSTFP, C–F–G–C comienza en los Source Ticks 1920, 3360, 4800 y 6240. Cada acorde dura 1440 ticks. El siguiente 3/4 comienza en el tick 7680, el límite final excluido. Los cuatro compases seleccionados deben quedar en un mismo tramo de compás.

Los ejemplos `offline-melody --six-eight` colocan la fundamental en el Source Tick 2880 y la quinta en el 4320 a 960 PPQ. Ambas notas duran 1440 ticks.

Rhythm admite `--six-eight`. El patrón integrado da bombo en la corchea 0 y caja en la 3, con charles en las seis. A 480 PPQ, bombo y caja empiezan en Source Tick 1440 y 2160. El Provider recibe `meter: "6/8"`.

El SDK entrega a HarmonyProvider el compás fijo en `meter` (`"3/4"`, `"4/4"` o `"6/8"`). A 960 PPQ, el proveedor puede distinguir 3/4 de 6/8 aunque ambos ocupen 2880 ticks por compás. Los candidatos anteriores pueden omitir `meter`. Si se indica, se comprueba contra el compás del original al aplicar el candidato.

Conserva C–F–G–C y el tempo de negra para escuchar la agrupación. Ejecuta `--waltz --meter-clicks` o `--six-eight --meter-clicks` y pasa el JSON al renderizador con `--voice-pool 4 4096`. Cada compás a 120 BPM y 48 kHz dura 72000 fotogramas. Los pulsos empiezan en 0, 24000 y 48000 en 3/4 y en 0 y 36000 en 6/8. El primero de cada compás se acentúa.


| Cuadrícula de corcheas | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 3/4 | **●** | · | ● | · | ● | · |
| 6/8 | **●** | · | · | ● | · | · |

Ejecuta `offline-phrase` con `--waltz` para un compás fijo de 3/4. A 480 PPQ, las tres partes empiezan en el Source Tick 1440 y el Core combina tres notas de melodía, dos de bajo y nueve golpes. Al editar y reabrir un OSTFP con solo el Score se obtuvieron los mismos bytes.

Pasa `examples/sdk/phrase-two-bars-waltz.ostf` a cualquiera de los ejemplos de secuencia para producir dos compases de 3/4. C y F empiezan en los Source Ticks 0 y 1440. Se conservan los números de compás y se generan seis notas de melodía, cuatro de bajo y 18 golpes. La preescucha de las dos partes tonales a 48 kHz inicia el segundo compás en el cuadro 77143 y rende 154286 cuadros estéreo. Ambos tamaños de bloque, 257 y 4096, produjeron el mismo WAV. [3/4 Core](../examples/sdk/phrase-two-bars-waltz.ostf)

Pasa `examples/sdk/phrase-two-bars-six-eight.ostf` al ejemplo de secuencia y usa `--drum-cues` para la preescucha. A 120 BPM y 48 kHz, la melodía y el bajo suenan juntos en los cuadros 0, 36000, 72000 y 108000. Los dos compases contienen cuatro notas melódicas, cuatro de bajo y 16 golpes. El renderizador independiente produjo el mismo WAV estéreo de tres segundos con bloques de 257 y 4096 cuadros. [Core 6/8](../examples/sdk/phrase-two-bars-six-eight.ostf)

<a id="audition-three-parts-with-drums"></a>

### Escuchar las tres ranuras de batería

Añade `--drum-cues` a `preview-generated-phrase.py` y renderiza con `--voice-pool 4 4096`. La aplicación usa tonos guía de 55 Hz para `bd`, 180 Hz para `sd` y 1600 Hz para `hh`. El Core mantiene los ID de Sound Slot. En los dos compases de 3/4, seis notas de melodía, cuatro de bajo y 18 golpes produjeron el mismo WAV con bloques de 257 y 4096 cuadros. [Preview script](../examples/sdk/preview-generated-phrase.py)

<a name="compose-four-bars-offline"></a>

## Componer cuatro compases sin conexión

La plantilla Core de 3/4 tiene cuatro clips vacíos en cada una de tres pistas. Harmony propone los acordes y la aplicación los valida y escribe en un Core nuevo. Melody, Bass y Rhythm usan la fundamental y el Source Tick de cada acorde. Solo se emite el Core completo cuando los cuatro compases pasan la revisión.

```mermaid
flowchart LR
    Template["Core · clips vacíos"] --> Harmony["Generar y revisar acordes"]
    Harmony --> Phrase["Aplicar una frase a cada acorde"]
    Phrase --> Core["Core · cuatro compases arreglados"]
```

```sh
node examples/sdk/compose-offline.mjs > composed.ostf
python examples/sdk/compose-offline.py --seed 4 --ending plagal > seeded.ostf
```

La progresión predeterminada es C–F–G–C. Con `--seed 4 --ending plagal` pasa a C–Dm–F–C. Las tres pistas contienen 12 notas de melodía, 8 de bajo y 36 golpes. [Plantilla Core](../examples/sdk/composition-four-bars.ostf)

La figura lee los acordes y las tres pistas de los dos Core guardados. El color dorado marca los acordes distintos en los compases 2 y 3. La batería conserva el patrón.

![Cuatro compases con acordes, melodía, bajo y golpes de batería en las versiones predeterminada y con semilla](images/compose-offline-four-bars.svg)

```sh
python examples/sdk/draw-composed-bars.py composed.ostf seeded.ostf compose-offline-four-bars.svg
```


Usa `--key Db --ending plagal` para Db–Bbm–Gb–Db o `--key E --mode minor --ending plagal` para Em–C–Am–Em. La aplicación usa la alteración escrita de la fundamental al elegir la altura MIDI. Si la entrada declara una tonalidad, se verifica antes de editar.

Para oír el cambio sobre el mismo arreglo, ejecuta `compose-offline` con `--mode minor` y con `--mode harmonic-minor`. Ambos usan la como tónica predeterminada. En el compás 3, Em pasa a E y la segunda nota de la melodía sube de sol4 (MIDI 67) a sol♯4 (68). El bajo y la batería conservan las mismas notas. A 48 kHz, la vista previa con DSP solo difirió entre los fotogramas de muestra 180002 y 205712.


<a name="compose-after-an-intro"></a>

Pasa un archivo `.ostfp` preparado para arreglar cuatro compases de un proyecto existente. El ejemplo escribe el OSTFP completo en la salida estándar cuando terminan los cuatro compases. Usa las ediciones acotadas de Harmony y Phrase del SDK, vuelve a vincular el enrutamiento compatible de Production al nuevo Score y conserva los bytes de los recursos adjuntos. Este ejemplo admite 32 miembros como máximo y 64 KiB por separado para el ZIP y el contenido expandido.

Usa `--output` para guardar el Core u OSTFP terminado en una ruta nueva. Los ejemplos rechazan sobrescribir un archivo existente. El resultado se puede pasar directamente al comando de escucha de fragmentos.

```sh
python examples/sdk/compose-offline.py prepared.ostfp --output arranged.ostfp
```

La prueba de enrutamiento compone un OSTFP preparado en 6/8, vuelve a abrir el Score y el documento Production y comprueba que el enrutamiento y el recurso adjunto se conservan. Escucha el compás 2 con señales de batería en el OSTFP compuesto y en el Core independiente y comprueba la igualdad de los bytes WAV PCM24.

### Componer después de una introducción existente

El primer compás de la muestra ya contiene un acorde de Sol y una nota principal. Genera cuatro compases desde el Source Tick 1440, el comienzo del segundo compás en 3/4 a 480 PPQ. Los compases 2–5 reciben C–F–G–C y la introducción conserva su acorde y nota. El compositor necesita cuatro compases preparados desde el límite elegido. Si hay un acorde en el destino o el inicio cae dentro de un compás, no emite la partitura.

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-with-intro.ostf --start-tick 1440 > after-intro.ostf
python examples/sdk/preview-generated-phrase.py after-intro.ostf after-intro.json --start-bar 2 --bars 4 --drum-cues
```

Escucha los compases 2–5 con el mismo renderizador independiente que se muestra abajo. A 48 kHz y 112 BPM, la selección produce 308 571 tramas estéreo. [Core con introducción](../examples/sdk/composition-with-intro.ostf)

### Generar cuatro compases de 6/8 tras una introducción en 4/4

A 480 PPQ, la introducción en 4/4 termina en el Source Tick 1920. Siguen cuatro compases de 6/8 y el 3/4 empieza en el tick 7680. El ejemplo con semilla coloca C, Dm, F y C en los ticks 1920, 3360, 4800 y 6240. Cada compás recibe dos notas de melodía, dos de bajo y ocho golpes de batería. El resultado conserva el acorde y la nota iniciales, la sección final y las tres indicaciones de compás. [Plantilla Core con cambios de compás](../examples/sdk/composition-mixed-meter.ostf)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-mixed-meter.ostf --start-tick 1920 --seed 4 --ending plagal --output mixed-meter.ostf
```

Para escuchar el archivo `mixed-meter.ostf`, selecciona los compases 2–5. El intervalo de Source Ticks 1920 a 7680 selecciona los mismos 96 eventos. En Windows, el renderizado directo del Core y el renderizado local por MCP desde un OSTFP con el mismo Core coincidieron en las 308 571 tramas estéreo PCM24 a 48 kHz. Los datos de marcadores sitúan el 6/8 en la trama cero. El 3/4 empieza en el límite final excluido.

```sh
python examples/sdk/preview-generated-phrase.py mixed-meter.ostf mixed-meter.json --start-bar 2 --bars 4 --drum-cues --include-score-clock
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY mixed-meter.json mixed-meter.wav --block-frames 4096 --voice-pool 4 65536 --sample-bits 24
```

Para dibujar la forma de onda del mismo tramo, pasa el inspector WAV nativo actual al ejemplo MCP local. El marcador inicial muestra 6/8 en la trama 0. El final indica el límite del fragmento en la trama 308 571.

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --start-bar 2 --bars 4 --drum-cues --sample-bits 24 --include-score-clock --measure-with WAV_INSPECTOR --measure-window-frames 24000 --measurement-svg mixed-meter.svg
```

<a id="prepare-portable-gain-events"></a>

### Preparar eventos de ganancia de Portable DSP desde un proyecto guardado

La pista de Production apunta al dispositivo `lead-gain` y al parámetro de grafo `level`. El grafo convierte el valor normalizado en una ganancia lineal de 0,25 a 1. El ejemplo lee los documentos vinculados, conserva el valor al principio del fragmento y convierte los puntos posteriores de Source Tick a tramas locales.

```mermaid
flowchart LR
    L["Production · deviceId / parameterId"] --> G["Portable DSP · parameters[]"]
    T["Core · tempo / Source Tick"] --> F["initialGain / frame / linearGain"]
    G --> F
    F --> D["Portable DSP C · GainEvent"]
```

[Descargar el OSTFP de ejemplo](../examples/sdk/portable-gain-step.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-step.ostfp lead-gain-envelope --source-ticks 1 10
```

En el intervalo `[1, 10)`, la ganancia comienza en 0,25, cambia a 0,625 en la trama 54 y llega a 1 en la trama 375. El punto del Tick 10 queda fuera del fragmento. La prueba de referencia envía cambios sin rampa al suavizador de ganancia en C instalado y compara las muestras Float32. El ejemplo cubre un solo nodo de ganancia con automatización numérica por pasos y mapeo lineal continuo.

El [ejemplo con interpolación lineal](../examples/sdk/portable-gain-linear.ostfp) cambia la ganancia durante un cambio de tempo. El cliente divide la rampa en cambios de tempo y puntos de automatización, evalúa cada tramo en su primera y última muestra y envía eventos por trama al mismo procesador en C. La prueba compara 514 tramas a 48 kHz con ganancias calculadas de forma independiente desde Source Tick.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-linear.ostfp lead-gain-envelope --source-ticks 0 11
```

Guarda el JSON como `gain.json` y pásalo a la [herramienta WAV independiente](read/es/sdk/portable-dsp/README.md#apply-a-frame-gain-plan-to-a-wav) junto con un WAV cuya frecuencia de muestreo, número de canales y número de tramas coincidan con el plan.

Para empezar dentro de la rampa, cambia la selección a `--source-ticks 3 9`. El origen exacto del fragmento es 1125/7 tramas. El plan empieza con una ganancia de 0,6875 y aplica el nuevo tempo desde la trama local 54 y el siguiente punto desde la trama 225. La prueba de 268 tramas compara la ganancia calculada desde ese origen fraccionario exacto. Redondear primero el origen cambia los valores muestreados.

Guarda el plan de 268 fotogramas en `gain.json` y entrégalo a la herramienta externa junto con un WAV estéreo de 48 kHz de la misma duración. Mide o guarda los fotogramas `[48, 60)` para comprobar el cambio de tempo en el fotograma 54. Las posiciones se miden desde el origen del fragmento exportado.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json --start-frame 48 --frame-count 12 --frames-per-window 5
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav excerpt.wav --gain-plan gain.json --start-frame 48 --frame-count 12
```

En MCP, pasa el JSON exportado como `gainPlan` a `portable_dsp_wav_preview_gain_plan` o `portable_dsp_wav_gain_plan`, con `startFrame: 48` y `frameCount: 12`. La prueba de referencia abre el WAV en un directorio separado y compara las tres ventanas de medición y el extracto PCM24 con el renderizado completo.

Las pruebas de distribución guardan el ejemplo como `portable-dsp-gain-excerpt-*`. El archivo contiene el plan, los WAV de entrada, completo y del extracto, los informes MCP e `input-identities.json`. Los SHA-256 de los archivos figuran en `capture.json`. Tras extraerlo en `capture`, usa este comando para reproducir el extracto.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY capture/source.wav replay.wav --gain-plan capture/gain-plan.json --start-frame 48 --frame-count 12 --expected-input-identities capture/input-identities.json --reject-clipping
```

Usa `verify_gain_excerpt.py` para comprobar los archivos del paquete y recalcular los niveles desde el audio guardado. Con `--library` también se reproduce la vista previa y se compara el WAV byte a byte.

```sh
python -S sdk/portable-dsp/examples/c-api/verify_gain_excerpt.py capture --library SHARED_LIBRARY
```

<a id="audition-a-track-with-its-saved-gain-lane"></a>

### Escuchar una pista con su curva de ganancia guardada

Renderiza dos veces la pista principal del mismo OSTFP. El primer comando guarda el audio seco. El segundo aplica la curva de ganancia guardada en un dispositivo de esa pista. El proyecto se conserva. El ejemplo aplica una sola etapa de ganancia y deja la mezcla completa de Production Session a cargo del anfitrión. Añade `--describe-output` para consultar el plan de ganancia sin escribir un WAV. [OSTFP de ejemplo](../examples/sdk/portable-gain-audition.ostfp)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-dry.wav --source-ticks 0 1920 --part lead --sample-bits 24
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp lead-wet.wav --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope
```

Para una curva de ganancia guardada, el cliente descubre la medición mediante MCP local antes de renderizar. Pasa al exportador las identidades del WAV seco, el plan y el rango de la vista previa. savedGainPreview contiene el pico y el RMS antes y después del efecto y las identidades usadas para verificar la entrada.

El modo de solo vista previa devuelve el pico y el RMS mediante MCP local. Omite la ruta de salida. Con un tamaño de ventana, el informe da las tramas de cada ventana dentro de la audición, incluida una ventana final más corta si hace falta. El comando usa un WAV seco temporal y no guarda ningún WAV. Este modo también funciona con un plan de corte.

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --preview-effect --measure-window-frames 6000
```

<a id="compare-a-tracks-saved-gain-levels"></a>

### Comparar los niveles antes y después de la ganancia guardada

Mide la misma interpretación antes y después de aplicar la curva guardada. Las barras muestran los picos y las líneas muestran el RMS en ventanas de 6000 fotogramas de audio. El panel superior marca las posiciones del Score y el inferior marca los fotogramas exactos de los eventos de ganancia. Coloca el puntero sobre una marca del SVG para ver su posición. El RMS de todo el fragmento pasó de 0,128 a 0,087 en ambos canales.

![Comparación de picos y RMS antes y después de aplicar la ganancia de la pista principal](images/lead-saved-gain-comparison.svg)

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY examples/sdk/portable-gain-audition.ostfp --source-ticks 0 1920 --part lead --sample-bits 24 --saved-gain-lane lead-gain-envelope --measure-with WAV_TOOL --measure-window-frames 6000 --measurement-svg lead-gain.svg --include-score-clock
```

<a id="apply-saved-gain-to-an-audio-region"></a>

### Aplicar la ganancia guardada a un clip grabado

Este OSTFP vincula un WAV estéreo a dos Audio Regions. Elige `recording-track-clip` para procesar el recorte con `lead-gain-envelope`, que pertenece a su canal. El resultado es un WAV PCM16 de 750 fotogramas. El fotograma de salida 0 procede del fotograma 3 de la grabación y corresponde al 375 en la línea de tiempo del Score. La ganancia pasa de 0,25 a 1,0 en mitad del recorte, en el fotograma 375 de salida y el 750 de la línea de tiempo.

```mermaid
flowchart LR
    source["Grabación vinculada · comienza en el fotograma 3"] --> clip["Clip seleccionado · fotogramas 375–1125 del Score"]
    clip --> lane["Pista de audio del clip · curva de ganancia guardada"]
    lane --> output["WAV de salida · 750 fotogramas"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-region.ostfp lead-gain-envelope --audio-region-id recording-track-clip --library SHARED_LIBRARY --output-wav recording-with-gain.wav
```

La escucha aislada admite Audio Regions PCM16 o PCM24 nativas con la frecuencia y el número de canales del grafo, con la ganancia y los fundidos guardados. La mezcla completa y otros efectos se renderizan en el anfitrión. El OSTFP y la grabación vinculada se conservan. [Descargar el OSTFP de ejemplo](../examples/sdk/portable-gain-audio-region.ostfp)

**Colocación fraccionaria.** En el segundo ejemplo, el clip empieza en el fotograma `3000/7` del Score. La primera muestra de salida corresponde al fotograma `429` e interpola la grabación a `3/7` de fotograma después del inicio del recorte. La referencia conserva el valor de la última muestra del recorte al llegar a su final y evalúa la ganancia en los mismos fotogramas enteros. Usa el comando anterior con este archivo de ejemplo. [Ejemplo de colocación fraccionaria](../examples/sdk/portable-gain-fractional-region.ostfp)

**Cambio de tempo dentro del clip** En el tercer ejemplo, la ganancia sigue una sola rampa recta en Source Ticks. En el Tick 4, el tempo pasa de 112 a 140 BPM. Tras el cambio, la misma variación por Tick ocupa menos muestras. El WAV contiene 375 fotogramas. El primer fotograma al nuevo tempo es el 215 del Score y el 161 de la salida. [Ejemplo con cambio de tempo](../examples/sdk/portable-gain-region-tempo-change.ostfp)

<a id="export-part-of-a-native-audio-region"></a>

### Exportar una parte del clip

Añade `--source-ticks START END` para exportar un intervalo semiabierto dentro de la Audio Region seleccionada. En el ejemplo con cambio de tempo, `[3, 8)` produce 225 fotogramas. La lectura comienza en el fotograma 110 de la fuente más la fase de interpolación original de `3/7` de fotograma. Las muestras coinciden con los fotogramas 107 a 331 del WAV completo.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-tempo-change.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-ticks-3-8.wav
```

<a id="apply-the-recorded-clip-level-before-the-device"></a>

### Aplicar la ganancia del clip antes del dispositivo

Este ejemplo guarda `gainDb` en la Audio Region y una rampa de ganancia aparte en el dispositivo de su pista. Primero se interpola la grabación y se aplican los +6,02 dB del clip, después se procesa la ganancia del dispositivo. La señal de coma flotante conserva los valores que superan la escala completa entre ambas etapas. Los límites PCM se aplican al escribir el WAV. [Descargar el ejemplo de ganancia del clip](../examples/sdk/portable-gain-region-level.ostfp)

```mermaid
flowchart LR
    crop["Leer e interpolar el recorte"] --> trim["gainDb de la Audio Region"]
    trim --> device["Curva de ganancia del dispositivo"]
    device --> wav["Escribir el WAV PCM"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-level.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-clip-level.wav
```

<a id="keep-clip-fades-when-exporting-a-selection"></a>

### Conservar los fundidos al exportar una selección

La referencia aplica `fadeInTicks` y `fadeOutTicks` como curvas lineales de amplitud en el reloj de Source Ticks del clip original, antes de la ganancia del dispositivo. El clip ocupa `[1, 9)`. El fundido de entrada va del Tick 1 al 5 y atraviesa el cambio de tempo del Tick 4. El fundido de salida empieza en el Tick 6 y llega a cero en el Tick 9, el extremo excluido. La exportación de `[3, 8)` comienza y termina dentro de los fundidos originales. [Clip con fundidos guardados](../examples/sdk/portable-gain-region-fades.ostfp)

```mermaid
flowchart LR
    fadeIn["Entrada · Ticks 1–5"] --> level["Nivel ajustado · Ticks 5–6"] --> fadeOut["Salida · Ticks 6–9"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-fades.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 3 8 --library SHARED_LIBRARY --output-wav recording-fades.wav
```

<a id="stop-at-the-earlier-native-clip-endpoint"></a>

### Detenerse en el primero de los dos extremos

Un clip nativo se reproduce a la velocidad de la grabación. El WAV se detiene en el primer extremo entre la línea de tiempo guardada y el recorte de la fuente vinculada. Una selección que se prolonga más allá de la fuente se detiene en el mismo límite. Los fundidos conservan su posición en el clip original. El resultado informa por separado del final exportado, el final declarado del clip y el final del recorte.

| Primer extremo | Fotogramas exportados | Ejemplo |
| --- | ---: | --- |
| Línea de tiempo | 696 | [OSTFP](../examples/sdk/portable-gain-region-short-timeline.ostfp) |
| Recorte de la fuente | 750 | [OSTFP](../examples/sdk/portable-gain-region-short-crop.ostfp) |

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-region-short-crop.ostfp lead-gain-envelope --audio-region-id recording-track-clip --source-ticks 21 23 --library SHARED_LIBRARY --output-wav recording-to-source-end.wav
```

<a id="mix-native-clips-before-the-track-device"></a>

### Mezclar clips nativos antes del dispositivo de pista

Usa el ID de canal de la pista de audio de Production para escuchar un intervalo en PCM24. El ejemplo lee cada clip activo en su posición original, aplica su nivel y sus fundidos, y combina las señales en coma flotante antes de aplicar la ganancia guardada del dispositivo. Conserva los silencios, incluido el hueco de 375 fotogramas tras el solapamiento. Es una escucha prefader de clips nativos ordinarios. El DAW se encarga de Take Groups, Audio Model, otros dispositivos y el enrutamiento posterior. [Abrir el ejemplo de pista de audio](../examples/sdk/portable-gain-audio-track-mix.ostfp)

```mermaid
flowchart LR
    a["Clip A · nivel guardado"] --> mix["Suma en coma flotante · huecos en silencio"]
    b["Clip B · fundido guardado"] --> mix
    mix --> device["Ganancia guardada del dispositivo"] --> output["WAV PCM24"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-mix.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --library SHARED_LIBRARY --output-wav recording-track.wav
```

<a id="listen-after-the-saved-fader-and-pan"></a>

### Escuchar después del fader y la panoramización guardados

Añade `--post-fader` para aplicar el fader y la panoramización de la pista después del dispositivo. La exportación predeterminada es prefader. La escucha estéreo usa balance lineal. En el ejemplo, el fader de −6,02 dB reduce a la mitad ambos canales y la panoramización +0,5 vuelve a reducir el izquierdo a la mitad. La señal de salida del dispositivo queda a un cuarto en el canal izquierdo y a la mitad en el derecho. El límite PCM se aplica al escribir el WAV. [Ejemplo de fader y panoramización](../examples/sdk/portable-gain-audio-track-controls.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-controls.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 0 42 --post-fader --library SHARED_LIBRARY --output-wav recording-post-fader.wav
```

<a id="follow-saved-track-automation"></a>

### Aplicar la automatización guardada de la pista

La escucha posfader evalúa las curvas de ganancia, panoramización y silencio de la pista en el reloj original del Score. Interpola la ganancia en dB y la panoramización como balance numérico. El silencio cambia por pasos. En el ejemplo, el tempo pasa de 112 a 140 BPM en el Tick 4. La pista empieza en silencio, se activa en el Tick 2, vuelve a silenciarse en el 7 y se activa en el 8. La exportación prefader sigue ofreciendo la salida del dispositivo. [Ejemplo de automatización](../examples/sdk/portable-gain-audio-track-automation.ostfp)

```mermaid
flowchart LR
    device["Salida del dispositivo"] --> controls["Ganancia y balance guardados"] --> mute["Silencio guardado"] --> wav["WAV"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-automation.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --post-fader --library SHARED_LIBRARY --output-wav recording-automated.wav
```

<a id="preview-a-saved-send-at-the-bus-input"></a>

### Escuchar un envío guardado en la entrada del bus

`--send-id` selecciona un envío guardado de la pista de audio. El comando usa su toma prefader o posfader, su ganancia, su automatización de activación y el silencio de la pista de origen. En el ejemplo, la salida directa llega a `master` y el envío separado llega a `cue-bus`. `cue-pre` toma la señal antes del fader, `cue-post` después de ganancia y panoramización, y `cue-off`, desactivado, exporta silencio. El WAV contiene solo la contribución seleccionada a la entrada del bus. [Ejemplo de envíos](../examples/sdk/portable-gain-audio-track-sends.ostfp)

```mermaid
flowchart LR
    device["Salida del dispositivo"] --> fader["Fader y panorama de pista"] --> direct["Salida directa · master"]
    device -->|preFader| send["Envío · ganancia, activación y silencio de origen"]
    fader -->|postFader| send
    send --> bus["Entrada del bus · cue-bus"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-id cue-pre --library SHARED_LIBRARY --output-wav cue-bus-input.wav
```

<a id="combine-sends-at-one-bus-input"></a>

### Combinar los envíos de la pista en una entrada de bus

Usa `--send-bus-id` para sumar los envíos guardados de esta pista al bus seleccionado. En el ejemplo, `cue-pre` y `cue-post` contribuyen desde sus propias tomas y en sus intervalos activos. El envío `cue-off` está desactivado y aporta cero. El comando suma en coma flotante las ganancias de la señal compartida del dispositivo y convierte el resultado a PCM24 una sola vez. El WAV contiene la contribución de esta pista a la entrada del bus. La salida directa y el procesamiento interno del bus son etapas separadas.

```mermaid
flowchart LR
    pre["cue-pre · prefader"] --> bus["Suma · entrada de cue-bus"]
    post["cue-post · posfader"] --> bus
    off["cue-off · desactivado"] --> bus
    bus --> wav["Una exportación PCM24"]
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-audio-track-sends.ostfp lead-gain-envelope --audio-track-id recording-track --source-ticks 1 9 --send-bus-id cue-bus --library SHARED_LIBRARY --output-wav combined-cue-bus-input.wav
```

<a id="mix-sends-from-multiple-audio-tracks"></a>

### Mezclar envíos de varias pistas de audio

Selecciona el bus con `--bus-mix-id` y especifica cada pista de audio y su curva de ganancia de dispositivo guardada con `--bus-source`. Cada fuente tiene un procesador independiente. El comando aplica los envíos guardados, alinea los resultados con el reloj del Score y suma en coma flotante antes de escribir un WAV PCM24. La exportación contiene las contribuciones seleccionadas a la entrada del bus. [Ejemplo de bus con varias fuentes](../examples/sdk/portable-gain-multi-source-bus.ostfp)

```mermaid
flowchart LR
    a["Pista de grabación · primer dispositivo"] -->|Envíos| mix["Entrada del bus alineada"]
    b["Otra pista · segundo dispositivo"] -->|Envíos| mix
    mix --> wav["Un WAV PCM24"]
    a --> direct["Salida directa guardada · posfader"] --> mix
    mix --> device["Dispositivo de ganancia guardado"] --> fader["Nivel · balance · silencio del bus"] --> output["WAV PCM24 posfader"]
    mix -.-> fader
    fader --> masterSum["Suma de salidas de bus"]
    masterSum --> masterDevice["Dispositivo de ganancia máster opcional"] --> master["Nivel · balance · silencio del máster"] --> masterWav["WAV de la contribución al máster"]
    masterDirect["Salida de pista directa · posfader"] --> masterSum
    second["Salida del segundo bus"] --> masterSum
    second -.->|Ruta guardada al bus padre| mix
```

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-multi-source-bus.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --source-ticks 1 100 --library SHARED_LIBRARY --output-wav cue-bus-mix.wav
```

Añade `--post-fader` y usa `portable-gain-bus-output.ostfp` para escuchar los mismos envíos con la automatización de nivel, balance estéreo y silencio del bus. Los controles actúan sobre la suma en coma flotante antes de convertirla a WAV. El resultado termina en la salida del bus. Usa un bus con la cadena de dispositivos vacía. En el ejemplo anterior, la entrada se oye y la salida queda en silencio porque el bus está silenciado. [Ejemplo de salida de bus automatizada](../examples/sdk/portable-gain-bus-output.ostfp)

Usa el ejemplo con dispositivo de bus y añade `--bus-gain-lane cue-envelope` al mismo comando. Los envíos se suman antes de pasar por un dispositivo de ganancia Portable DSP. El WAV se toma a la salida del dispositivo. Añade `--post-fader` para incluir el fader, balance y silencio del bus. El bus debe tener un solo dispositivo, con la misma frecuencia de muestreo y el mismo número de canales que los envíos. [Ejemplo con dispositivo de bus](../examples/sdk/portable-gain-bus-device.ostfp)

Para incluir una salida directa guardada, usa el ejemplo de ruta directa y añade `--bus-direct-source recording-track lead-gain-envelope`. La señal sale después del fader, balance y silencio de la pista. El ejemplo comprueba que la salida guardada apunta a este bus. Selecciona ambas opciones para oír las dos rutas de la misma pista con un solo procesador de ganancia. [Ejemplo con salida directa y envíos](../examples/sdk/portable-gain-bus-direct.ostfp)

Para oír la contribución seleccionada en el máster, usa el ejemplo de máster con las opciones de envíos, salida directa y ganancia del bus indicadas arriba, y sustituye `--post-fader` por `--master-output`. El comando sigue la salida directa guardada del bus y aplica el nivel, balance y silencio del máster en el mismo reloj de la partitura. El WAV solo contiene la contribución del bus seleccionado. Este comando usa el mismo número de canales y una cadena de dispositivos máster vacía. [Ejemplo del bus al máster](../examples/sdk/portable-gain-bus-master.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-bus-master.ostfp --bus-mix-id cue-bus --bus-source recording-track lead-gain-envelope --bus-source other-track secondary-envelope --bus-direct-source recording-track lead-gain-envelope --bus-gain-lane cue-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav selected-bus-master.wav
```

Para sumar dos buses, usa `--master-bus-source` o `--master-bus-direct-source` para seleccionar el bus y la pista de cada ruta. Usa `--master-bus-gain-lane` para cada dispositivo guardado. La escucha alinea y suma los buses procesados antes de aplicar el máster y exportar PCM24. [Ejemplo con dos buses](../examples/sdk/portable-gain-master-two-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-two-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav two-buses-master.wav
```

En el ejemplo anidado, la salida guardada del bus return alimenta el bus cue. La escucha sigue esa ruta, suma la entrada local seleccionada del bus cue y aplica su dispositivo y fader antes de llegar al máster. [Ejemplo con buses anidados](../examples/sdk/portable-gain-nested-buses.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-nested-buses.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav nested-buses-master.wav
```

Usa `--master-gain-lane master-envelope` con el ejemplo de dispositivo máster. Las salidas seleccionadas se suman en coma flotante y pasan por un dispositivo de ganancia guardado antes del fader, balance y silencio del máster. El dispositivo usa la misma cuadrícula y número de canales que la mezcla. [Ejemplo con dispositivo máster](../examples/sdk/portable-gain-master-device.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-device.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-source return-bus other-track secondary-envelope --master-bus-source parallel-bus other-track secondary-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-gain-lane return-bus return-envelope --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-device.wav
```

Añade `--master-track-source other-track secondary-envelope` a ese ejemplo para incluir la salida guardada directa al máster junto con los envíos de la pista. La salida directa incluye el fader, balance y silencio de la pista. Para escuchar solo esa salida, conserva la opción de pista y omite las opciones de fuentes y ganancia de bus.

Para una pista con la cadena de dispositivos vacía, usa `-` en lugar del ID de automatización y especifica la frecuencia del WAV con `--native-sample-rate`. Se conservan los niveles de clip, fundidos y rutas del mezclador sin remuestrear. El ejemplo combina la salida directa y el envío de esa pista con otra que usa su dispositivo de ganancia guardado. [Ejemplo de pista sin dispositivos](../examples/sdk/portable-gain-master-native-track.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-master-native-track.ostfp --master-bus-direct-source cue-bus recording-track lead-gain-envelope --master-bus-gain-lane cue-bus cue-envelope --master-bus-source parallel-bus other-track - --master-track-source other-track - --native-sample-rate 48000 --master-gain-lane master-envelope --master-output --source-ticks 1 100 --library SHARED_LIBRARY --output-wav master-native-track.wav
```

Si todas las pistas, buses y el máster seleccionados tienen cadenas de dispositivos vacías, omite `--library`. Este ejemplo incluye una partitura Core, una Production Session y archivos de audio. Los controles guardados de clip y mezclador funcionan sin documento Portable DSP ni biblioteca compartida. [Ejemplo con solo Production Session](../examples/sdk/portable-gain-production-only.ostfp)

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --output-wav production-only-master.wav
```

Usa `--list-mixer-routes` antes de elegir la escucha. El JSON enumera las salidas guardadas, los IDs de envío, las pistas de ganancia y las rutas candidatas al máster. Cada ruta incluye `sourceArguments` y los `mixerArguments` necesarios. Si combinas rutas, indica cada opción de mezclador compartida una sola vez. Elige por separado el intervalo de Source Ticks y la frecuencia nativa. La exportación comprueba los clips y la cuadrícula reales.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --list-mixer-routes
```

Para validar el intervalo, sustituye `--output-wav FILE` por `--check-mix` al escuchar una pista, bus o máster. Comprueba las mismas posiciones, recortes PCM, frecuencia, número de canales y rutas que la exportación. Si hay dispositivos de ganancia, indica la misma biblioteca para que se inicialicen. El JSON informa de los fotogramas previstos y del número de dispositivos. El procesamiento y la escritura del WAV ocurren al exportar.

```sh
python examples/sdk/plan-portable-gain.py examples/sdk/portable-gain-production-only.ostfp --master-track-source other-track - --master-bus-source parallel-bus other-track - --native-sample-rate 48000 --master-output --source-ticks 1 100 --check-mix
```

Cada pista seleccionada incluye `clipSpans`. Para un clip incluido, `timelineFrameRange` indica su posición y `wavFrameRange` los fotogramas leídos del WAV, incluido cualquier vecino de interpolación. Ambos intervalos empiezan en cero y excluyen el final. `firstWavFramePosition` conserva la posición fraccionaria exacta como texto. Los clips silenciados y los recortes sin fotogramas utilizables tienen estados propios. `uncoveredTimelineFrameRanges` indica los huecos de colocación antes del mezclador.

El informe muestra `mutedTimelineFrameRanges` para los intervalos en que actúa el silencio de un canal, incluido el canal de origen de un envío prefader. `disabledTimelineFrameRanges` indica cuándo el propio envío está desactivado. Los intervalos empiezan en cero y excluyen el final, en la misma cuadrícula que `clipSpans`. Una ruta activa puede llevar silencio por huecos de clips, nivel cero o silencio en una etapa anterior.

`possibleSources` cruza la cobertura de clips con los controles de silencio y activación en cada ruta. Cada fila muestra `channelPath` y, para un envío, `sendId`. Los intervalos semiabiertos de `timelineFrameRanges` indican cuándo puede llegar un clip al punto de escucha. Una lista vacía indica que esa ruta carece de fotogramas elegibles. Las muestras y la ganancia pueden producir silencio dentro de un intervalo elegible.

Al exportar un WAV de pista, bus o máster, añade `--measure-output` para medir el PCM escrito. `pcmMeasurement` devuelve el pico absoluto de cada canal, el número de fotogramas donde todos los canales son cero y el intervalo semiabierto entre el primer y último fotograma no nulos. El intervalo puede contener huecos silenciosos. Si todo el archivo es silencioso, vale `null`.

Con `--measure-output`, `sourceRangeComparison` reúne los intervalos posibles de las rutas seleccionadas y los compara con el PCM escrito. Cuenta los fotogramas no nulos dentro y fuera de esos intervalos, así como los fotogramas nulos dentro. Los intervalos proceden de los clips y el enrutamiento. Los recuentos se miden en las muestras cuantizadas.

`audioResult.wavIdentity` registra el SHA-256 y el tamaño en bytes del WAV completo, incluidos la cabecera RIFF y el relleno. Compara ambos valores con una copia para comprobar si el informe le corresponde. La exportación calcula el hash del WAV terminado en bloques de tamaño limitado antes de colocarlo en el destino solicitado.

Para verificar una copia sin abrir el proyecto de origen, ejecuta `python examples/sdk/mixer_output_measurement.py measurement.json production-only-master.wav` con el JSON de la exportación medida. La comprobación compara la identidad del WAV, sus metadatos y los recuentos de PCM. Para volver a derivar los intervalos del enrutamiento, se usa el proyecto de origen.

Las aplicaciones externas pueden ejecutar `python examples/sdk/mixer_output_measurement.py --describe` para obtener el orden de los argumentos y los esquemas JSON de entrada y de éxito. La consulta se responde antes de abrir los archivos. La verificación lee ambos archivos y devuelve el JSON por la salida estándar. Si falla, devuelve un código distinto de cero y un diagnóstico por la salida de error.

Un adaptador MCP stdio opcional expone la comprobación como `ostf_verify_mixer_wav_measurement`. En un entorno con las dependencias MCP fijadas de Portable DSP, configura el cliente para iniciar `python examples/sdk/mixer_output_measurement_mcp.py measurement.json production-only-master.wav`. El operador local selecciona ambos archivos al inicio. La herramienta recibe `{}` y devuelve el mismo resultado estructurado que la CLI. Si los datos no coinciden, devuelve `verification_failed`. [Dependencias opcionales](../sdk/portable-dsp/examples/standalone/requirements-mcp.txt)

Para ver varias exportaciones en una conexión MCP, repite `--pair ID REPORT WAV` al iniciar. Por ejemplo, usa `--pair track track.json track.wav --pair master master.json master.wav`. La consulta enumera los identificadores registrados en `pairId`. La llamada `{"pairId":"master"}` selecciona el informe y el WAV correspondientes. Las rutas se guardan en la configuración local de inicio.

La respuesta `verification_failed` incluye `reason`. `report_invalid` indica un informe defectuoso, `wav_identity_mismatch` un archivo distinto y `wav_metadata_mismatch` una discrepancia de frecuencia, canales, profundidad o fotogramas. `pcm_measurement_mismatch` y `source_range_comparison_mismatch` identifican la medición que difiere. `wav_invalid` indica audio ilegible o incompatible y `wav_changed` un cambio detectado durante la lectura.

<a id="compare-a-filter-scheduled-in-score-time"></a>

### Comparar un filtro programado en el tiempo de la partitura

Guarda este contenido como `cutoffs.json`. El corte se aplica a toda la mezcla de audición. El cliente convierte el Source Tick absoluto de cada cambio a una trama relativa al inicio del fragmento mediante el mapa de tempo.

```json
{"cutoffHz":12000,"changes":[{"sourceTick":1920,"cutoffHz":100},{"sourceTick":3361,"cutoffHz":40}]}
```

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf --source-ticks 0 7680 --drum-cues --sample-bits 24 --measure-with WAV_INSPECTOR --measure-window-frames 24000 --low-pass-plan cutoffs.json --measurement-svg mixed-meter-cutoffs.svg
```

La entrada en 6/8 en el Tick 1920 coincide con el primer corte en la trama 102857. El Tick 3361 se redondea a la trama 180054. El panel superior indica las posiciones de la partitura y el inferior los cortes. El JSON devuelve `lowPassPlan` y la comparación de picos y valores RMS medidos.

![Comparar un filtro programado en el tiempo de la partitura](images/phrase-mixed-meter-cutoffs.svg)

<a id="save-the-filtered-audition-as-a-wav"></a>

#### Guardar la audición filtrada en un WAV

Usa el mismo `cutoffs.json` e indica una ruta nueva para el WAV. El comando guarda el PCM filtrado con la profundidad de bits elegida y protege los archivos existentes. El JSON devuelve el nombre del WAV guardado y el `lowPassPlan` resuelto. Añade `--describe-output` para consultar el fragmento, el formato WAV y las tramas antes de renderizar.

```sh
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY mixed-meter.ostf mixed-meter-filtered.wav --source-ticks 0 7680 --drum-cues --sample-bits 24 --low-pass-plan cutoffs.json
```

El cliente descubre tanto la exportación como la vista previa del filtro. Mide la audición seca mediante MCP local y pasa a la exportación las identidades del WAV, el plan de corte y el rango de fotogramas. lowPassPreview incluye el pico y el RMS antes y después del filtro. Consultar el formato de salida comprueba las capacidades sin generar audio. Las bibliotecas anteriores aún pueden exportar la audición sin filtrar.

Si otro proceso crea el destino durante el renderizado, la exportación informa del conflicto y conserva el WAV del otro proceso.

El cliente resta el tiempo de inicio del fragmento y redondea a la trama más cercana. Si el valor queda justo en el punto medio, elige la trama par, de modo que 2,5 pasa a 2 y 7,5 a 8. Si dos cambios caen en la misma trama, el diagnóstico indica ambos Source Ticks y la trama. Un cambio redondeado al extremo final excluido también se rechaza antes de renderizar.

En la prueba de referencia, un fragmento posterior empieza en la posición exacta de 5/8 de trama. Los cambios de los Source Ticks 1, 4 y 13 se aplican en las tramas locales 0, 2 y 8. Redondear primero las posiciones absolutas desplazaría los dos últimos cambios a las tramas 1 y 7 y produciría un PCM distinto.

La prueba de referencia también cambia de 120 a 90 BPM en un fragmento en 6/8 que comienza en el Tick 1440. A 48 kHz, los Ticks 1799, 1800 y 1801 se corresponden con las tramas 17950, 18000 y 18067. Los niveles medidos y las posiciones de pico coinciden con los del filtro ejecutado con esos números de trama. Retrasar cada cambio una trama afecta el RMS cerca del cambio de tempo.

De forma predeterminada se usan las pistas `lead`, `bass` y `drums`. Se elige un clip preferido como `lead-1` si está activo, vacío y abarca todo el compás. Si no está disponible, se elige el único clip elegible de la misma pista. Con varios candidatos hay que desambiguar. Una nota ya presente en esa pista durante el compás impide generar. Si el clip empieza 120 ticks antes del compás, la primera nota generada se guarda en el tick local 120.

Para elegir entre varios clips preparados, usa `--clip-map clips.json`. Las claves son `lead`, `bass` y `drums`. Cada parte incluida toma cuatro identificadores de clip en orden de compás. Usa `null` para elegir automáticamente en ese compás. Un clip explícito debe estar activo, vacío y abarcar su compás.

Si una parte repite el mismo identificador de clip en dos compases, los ejemplos indican la parte, el identificador y ambos números de compás antes de componer.

La selección automática reserva los clips asignados explícitamente a compases posteriores de la misma parte. Si todos los clips aptos están reservados, el ejemplo indica el compás actual y el identificador de pista y se detiene sin generar un archivo.

Ejecuta `python examples/sdk/compose-offline.py template.ostfp --list-clips` para ver el rango de ticks de origen de cada compás y los identificadores de clip aptos en las pistas elegidas. El ejemplo de JavaScript acepta la misma opción. `preferredClipId` es nulo si el clip predeterminado no figura entre los candidatos. Cada compás se evalúa sobre la entrada original. Un clip que recibe notas en un compás no se puede reutilizar en otro posterior. Consulta la lista antes de indicar `--clip-map` o `--output`.

```json
{"lead":["prepared-lead",null,null,null]}
```

Para componer en otras pistas, indica tres ID distintos de Core con `--lead-track`, `--bass-track` y `--drum-track`. La pista de batería seleccionada indica el kit en `drumKitId`. Usa `--kick-slot`, `--snare-slot` y `--hat-slot` para los tres ID de Sound Slot de ese kit. Un slot desconocido o un ID de pista repetido detiene la composición antes de emitir una partitura. Pasa las mismas seis opciones de ID a `preview-generated-phrase.py` o a `render-phrase-excerpt-mcp.py` para escuchar una asignación personalizada. Selecciona la batería con `--drum-cues` o `--part drums` para oír las señales asignadas. El resultado indica los ID reales de pista y Portable DSP solo recibe el programa de notas.

<a name="audition-four-composed-bars"></a>

## Escuchar los cuatro compases generados

Usa `--bars 4 --drum-cues` y el renderizador independiente de cuatro voces. El programa contiene 112 eventos para 12 notas de melodía, 8 de bajo y 36 golpes guía. A 112 BPM y 48 kHz, los compases empiezan en los cuadros 0, 77143, 154286 y 231429. El total es de 308571 cuadros estéreo. Cada versión produjo los mismos bytes con ambos tamaños de bloque.

```sh
python examples/sdk/preview-generated-phrase.py composed.ostf composed.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed.json composed.wav --voice-pool 4 4096
```

<a name="audition-four-bars-in-68"></a>

### Preescucha cuatro compases en 6/8

Pasa la plantilla de 6/8 fijo a cualquiera de los compositores. Con 480 PPQ, cada compás ocupa 1440 Source Ticks. `--seed 4 --ending plagal` genera C–Dm–F–C, ocho notas melódicas, ocho de bajo y 32 golpes. A 120 BPM y 48 kHz, los compases empiezan en los cuadros 0, 72000, 144000 y 216000. El renderizador independiente produjo el mismo WAV estéreo de seis segundos con bloques de 257 y 4096 cuadros. [Plantilla Core 6/8](../examples/sdk/composition-four-bars-six-eight.ostf)

![Cuatro compases en 6/8 con acordes predeterminados y por semilla, melodía, bajo y golpes de batería](images/compose-offline-four-bars-six-eight.svg)

```sh
node examples/sdk/compose-offline.mjs examples/sdk/composition-four-bars-six-eight.ostf --seed 4 --ending plagal > composed-six-eight.ostf
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf composed-six-eight.json --bars 4 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY composed-six-eight.json composed-six-eight.wav --voice-pool 4 4096
```

Usa `--start-bar 2 --bars 1` para escuchar solo el segundo compás. El recuento empieza en Source Tick cero, independientemente de la numeración que se muestre. El reloj de escucha empieza en la muestra cero del compás elegido y conserva los cambios de tempo del fragmento. Se rechazan las notas que cruzan cualquiera de sus límites para conservar el ataque y la liberación.

```sh
python examples/sdk/preview-generated-phrase.py composed-six-eight.ostf second-bar.json --start-bar 2 --bars 1 --drum-cues
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY second-bar.json second-bar.wav --voice-pool 4 65536
```

El fragmento seleccionado también se puede renderizar con el grupo de voces local mediante MCP. Instala las dependencias de MCP del ejemplo en el entorno de Python que contiene el SDK de OSTF. El comando envía el programa a Portable DSP, escribe un WAV nuevo en un directorio de audio existente y devuelve los compases elegidos y los fotogramas de salida.

```sh
python -m pip install -r sdk/portable-dsp/examples/standalone/requirements-mcp.txt
python examples/sdk/render-phrase-excerpt-mcp.py SHARED_LIBRARY composed-six-eight.ostf audio/second-bar.wav --start-bar 2 --bars 1 --drum-cues
```

Los dos comandos pueden abrir un proyecto OSTFP 2.0. El SDK verifica la partitura Core declarada y su hash. La escucha lleva sus notas, tempo y numeración de compases al sintetizador sinusoidal. Si empaquetas el Core revisado, puedes pasar `composed-six-eight.ostfp` al mismo comando. El ejemplo admite hasta 16 MiB de archivo y 16 MiB de datos expandidos, 256 miembros y un Core de 64 KiB.

Para exportar la escucha en PCM24 empaquetado, añade `--sample-bits 24` al comando MCP o al renderizador WAV directo. El valor predeterminado es PCM16. Ambas rutas usan los mismos compases y eventos de nota. El resultado MCP incluye `audioResult.sampleBits: 24`.

Añade `--describe-output` al mismo comando MCP de escucha para comprobar el fragmento y el formato WAV previsto antes de renderizar. El JSON incluye `excerpt` y `outputAudio` con la codificación, la profundidad, la etiqueta de formato, la frecuencia de muestreo y los canales. La consulta no crea ni sobrescribe archivos WAV. Con adaptadores antiguos se usa el esquema de `sampleBits`, con PCM16 si el esquema carece de esa opción.

Para medir una parte sin guardar su WAV de escucha, omite el destino y añade `--measure-with WAV_TOOL`. `WAV_TOOL` es el ejecutable compilado `portable_dsp_wav_gain`. El cliente renderiza el fragmento en un WAV temporal y devuelve `durationSeconds` y `inspection.levels`, con el pico y la amplitud RMS por canal. Usa las mismas opciones `--part`, `--note-velocity` y `--sample-bits` que para una escucha guardada.

Añade `--measure-window-frames 24000` a `--measure-with` para obtener ventanas de medio segundo a 48 kHz. Cada entrada de `inspection.windows` contiene la posición inicial y longitud en fotogramas, el pico y RMS por canal y el fotograma del pico. Las posiciones comienzan en el fragmento de escucha y el pico de un canal silencioso tiene posición nula. La última ventana puede ser más corta. El cliente comprueba el límite de ventanas del inspector antes de renderizar.

Añade `--measurement-svg bass-levels.svg` para guardar los intervalos medidos como SVG. Las barras indican los picos y las líneas el RMS. El ejemplo mide el bajo del segundo compás de la frase generada en 6/8, a 48 kHz y con intervalos de 9600 fotogramas (0,2 segundos).

![Picos y RMS del segundo compás de bajo](images/phrase-bass-levels.svg)

Añade `--compare-score revised.ostf` a una medición por ventanas para comparar dos versiones del fragmento. Se aplican las mismas opciones de compases y partes a ambos archivos Core u OSTFP. La frecuencia, los canales y el total de fotogramas deben coincidir. `comparison` devuelve las diferencias de pico, RMS y posición de pico de la segunda renderización respecto de la primera. Con `--measurement-svg`, ambas usan las mismas escalas. Los WAV de escucha son temporales.

Usa `--compare-score revised.ostf --compare-summary-only --measure-with WAV_TOOL` para comparar el pico y el RMS de todo el fragmento. La respuesta incluye `comparisonSummary` con versión, los dos informes de renderizado y las descripciones de ambos fragmentos. Los WAV de escucha son temporales. Para obtener posiciones de pico o SVG, usa la medición por ventanas. Ambas escuchas se renderizan en una sola sesión MCP local. El cliente descubre el grupo de voces una vez y envía un programa y un nombre de salida para cada escucha.

Añade `--include-score-clock` a la vista del programa o a la escucha MCP para incluir `scoreClock` en el resumen. Indica PPQ, ticks por compás, frecuencia de muestreo y las posiciones exactas desde el inicio del fragmento en el Source Tick inicial, cada cambio de tempo interior y el tick final. `frameNumerator` y `frameDenominator` son cadenas decimales. Entre límites, interpola linealmente y redondea una sola vez al fotograma más cercano, con empates al par. La comparación incluye el reloj de ambas partituras para rastrear la misma posición de audio en cada mapa de tempo.

Con `--measurement-svg`, la misma opción marca los límites de Source Tick en el SVG. Ambas escuchas del bajo duran 90 000 fotogramas a 48 kHz. El panel superior cambia de tempo en el Tick 1800 (fotograma 18 000) y el inferior en el Tick 2160 (fotograma 36 000). Los trazos siguen cada partitura sobre la misma escala de audio. Si las etiquetas quedan juntas, el marcador conserva el tick y el fotograma en la información emergente.

![Nivel medido del bajo con los cambios de tempo de cada partitura](images/phrase-tempo-comparison.svg)

Con `--include-score-clock` y una medición por ventanas, `peakScorePositions` empareja el `sampleFrame` de cada canal con `sourceTickNumerator` y `sourceTickDenominator` para la misma posición en la partitura. Los canales silenciosos tienen un valor nulo. En una comparación, `comparedPeakScorePositions` usa el mapa de tempo y los picos medidos en la segunda partitura. Los picos medidos pueden caer entre dos Source Ticks enteros mientras suena una nota.

Para usar el número de compás que aparece en una nota de arreglo, pasa `--display-bar` en lugar de `--start-bar`. Con `timeline.barOrigin: 12`, `--display-bar 13 --bars 1` selecciona el mismo audio que `--start-bar 2 --bars 1`. Las dos formas de escucha lo admiten. La selección por número visible requiere un origen de compás explícito en el Core.

Usa `--source-ticks 1440 2880` en cualquiera de los comandos de escucha para seleccionar un intervalo semiabierto de la línea de tiempo de Core, incluso con cambios de compás. Usa el intervalo de ticks por sí solo. Los cambios de tempo determinan las posiciones en fotogramas de audio. Elige límites que contengan en su totalidad las notas que vas a escuchar.

La selección por número de compás también sigue los cambios que coinciden con un límite de compás. A 480 PPQ, si el compás pasa de 6/8 a 4/4 en el tick 1440, `--start-bar 2 --bars 1` selecciona desde el tick 1440 hasta el 3360, sin incluir el final. Para un cambio dentro de un compás, selecciona el intervalo con `--source-ticks`.

Con `--include-score-clock`, los cambios de compás dentro del fragmento aparecen en `scoreClock.meterChanges` con su tick de origen, posición exacta en fotogramas y nueva métrica. El marcador del SVG de medición también muestra la métrica. Si un cambio de tempo y uno de compás coinciden en el mismo tick, comparten marcador.

Añade `--note-velocity` a cualquiera de los comandos de escucha para multiplicar la ganancia de cada nota de melodía, bajo o señal de batería habilitada por su `velocity / 127` guardada. Una nota con valor 64 suena con aproximadamente la mitad de su ganancia habitual. Las notas sin velocidad usan su ganancia habitual. Altura y posición siguen los mismos valores de la partitura.

Para escuchar solo el bajo, pasa `--part bass`. Para escuchar la melodía con las señales de batería, pasa `--part lead --part drums`. Usa únicamente `--part` para seleccionar partes de forma explícita. Ambos comandos admiten la misma selección de compases y el ajuste opcional de velocidad.

Si una nota seleccionada dura 2.400 cuadros o menos a 48 kHz, la escucha reduce la liberación compartida a la mitad de la nota más corta, redondeada hacia abajo, y limita el ataque a los cuadros restantes. Una nota de 200 cuadros usa 100 para el ataque y 100 para la liberación. Se rechazan las notas de menos de tres cuadros. Ambos comandos aplican la misma regla a las partes seleccionadas.
