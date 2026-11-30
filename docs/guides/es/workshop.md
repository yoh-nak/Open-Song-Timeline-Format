# Taller OSTF: escuchar, editar y compartir

[![English](../../images/nav/lang-en.svg)](../en/workshop.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/workshop.md) [![Español](../../images/nav/lang-es.svg)](../es/workshop.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/workshop.md)

[![Instalar SDK](../../images/nav/install-es.svg)](start.md) [![Crear con IA](../../images/nav/build-es.svg)](build.md)

Una compositora entrega una pieza de piano y el bajista quiere cambiar un solo compás. Una aplicación web necesita recuperar la toma elegida. Sigue la misma pieza en cada paso o elige un solo ejercicio de voz o audio.

[Canción y arreglo](#song) · [Sesión y descarga](#exchange) · [Comparación de audio](#sound) · [Entrega de voz](#voice)

Guarda los archivos WAV para escucharlos en tu reproductor habitual. Puedes escuchar y consultar las partituras antes de instalar el SDK.

<a name="song"></a>

## Compartir una canción y cambiar un solo compás

El encargo es «una pieza tranquila de piano al amanecer». Daybreak es un ejemplo escrito a mano de la canción que podría devolver un motor de composición externo. Tiene tres secciones de dos compases, A–B–A′, en 6/8 a 72 negras por minuto. El ejercicio se puede repetir sin llamar a un modelo.

![Seis compases con melodía y dos bajos. Solo cambia el cuarto compás, sobre sol mayor.](../../images/workshop/es/daybreak.svg)

Escucha ambas tomas desde 7,5 s. A sostiene el sol. En B, el bajo toca sol–si–re–si y vuelve a coincidir con A a los 10 s. La longitud de cada barra indica la duración de la nota. A–B–A′ en la cabecera son las secciones.

[Escuchar toma A](../../../examples/sdk/workshop/song/base.wav) · [Escuchar toma B](../../../examples/sdk/workshop/song/variation.wav) · [Acordes (Lite)](../../../examples/sdk/workshop/daybreak.ostfl.json) · [Partitura original (OSTF)](../../../examples/sdk/workshop/song/base.ostf) · [Toma elegida (OSTFP)](../../../examples/sdk/workshop/song/variation.ostfp)

1. **Mostrar solo los acordes.** Recorre `sections[].name` y `chords` de Lite para mostrar Am–F | C–G | F–Am. La guitarra y el piano pueden elegir disposiciones distintas. Lee también `notes` para intercambiar la melodía exacta.
2. **Arreglar una parte.** `arrange.py` expande y migra Lite con el SDK. El anfitrión añade el bajo. La segunda toma solo cambia las notas de `bass-bar-4` en el intervalo `[8640, 11520)` de ticks de la canción. Usa el mismo límite al revisar una propuesta de IA antes de aceptarla. Para tocar un adorno solo durante la reproducción, consulta la [improvisación](sessions.md#adlib).
3. **Entregar la toma elegida.** `package_score` guarda la partitura y `open_project` vuelve a leer sus bytes. Otro editor puede usar las notas guardadas. Consulta los diagramas de [composición completa](sessions.md#compose), [arreglo parcial](sessions.md#arrange) y [edición conjunta](sessions.md#coedit).

Instala el SDK Python 0.6.0 y ejecuta los comandos desde la raíz del repositorio. Usa un directorio de salida nuevo para cada ejercicio. [Instalación](score.md#setup) · [arrange.py](../../../examples/sdk/workshop/arrange.py)

```sh
python examples/sdk/workshop/arrange.py my-daybreak
ostf-validate --auto-core my-daybreak/base.ostf
ostf-validate --auto my-daybreak/variation.ostfp
```

**Aplicación JavaScript solo para armonía.** Lee cualquiera de los archivos con Node.js e imprime la sección, sus ticks inicial y final y los acordes que suenan. Ambas tomas producen estas tres filas, aunque cambie el bajo. [read-chart.mjs](../../../examples/sdk/workshop/read-chart.mjs)

```sh
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/base.ostf
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/variation.ostfp
```

```text
A 0 5760 Am F
B 5760 11520 C G
A′ 11520 17280 F Am
```

<a name="exchange"></a>

## Retomar una sesión remota y recuperar una toma

![El participante comprueba la partitura vigente y la revisión del último evento aceptado.](../../images/implementation/es/session.svg)

**Tras una desconexión.** Una edición reenviada debe contar una sola vez. Pasa dos veces el mismo evento de asignación de pista al punto de control de Distributed Session 0.7. El SDK conserva un evento aceptado y alcanza la revisión 1. El [diagrama de sesión](sessions.md#session) incluye la posición de reproducción y la sincronización que aporta el anfitrión.

![El DAW solicita intervalos autorizados y comprueba el archivo al reunirlos.](../../images/implementation/es/cloud.svg)

**Descargar por intervalos.** El ejemplo local solo autoriza el paquete Daybreak. Sirve la segunda mitad y luego la primera con `read_blob_range`. Comprueba cada respuesta con la solicitud guardada. `assemble_efficient_blob` verifica la longitud total y el SHA-256. El [diagrama del DAW en la nube](sessions.md#cloud) sitúa la autenticación, el almacenamiento y la red.

```sh
python examples/sdk/workshop/exchange.py
```

Busca `prepared revision: 1 accepted events: 1` y el SHA-256 del paquete reconstruido. [exchange.py](../../../examples/sdk/workshop/exchange.py)

### Intercambiar un proyecto entre JavaScript y Python

![La segunda mitad llega primero. Los dos intervalos verificados cubren el archivo completo.](../../images/workshop/es/exchange-ranges.svg)

El receptor pide primero los bytes 3558–7115 y después los bytes 0–3557. Comprueba cada respuesta con su solicitud. En ambos sentidos se recupera el proyecto Daybreak original de 7116 bytes con el mismo SHA-256. Reenviar un intervalo idéntico conserva el resultado. Si falta un intervalo, la respuesta corresponde a otra solicitud o cambia un byte, el receptor devuelve un error.

Instala el archivo npm y el wheel de Python en el mismo proyecto. Coloca la carpeta workshop bajo el proyecto npm, activa el entorno de Python y ejecuta este comando desde esa carpeta. Una tubería local transporta los mensajes.

```sh
python exchange-pair.py
```

[Python](../../../examples/sdk/workshop/exchange-pair.py) · [JavaScript](../../../examples/sdk/workshop/exchange-peer.mjs)

Antes de reanudar, compara el SHA-256 y el tamaño del proyecto seleccionado con los de los intervalos guardados. Cambiar el título de Daybreak a Daylight produce otro proyecto válido de 7116 bytes. Aunque coincidan la posición y el ID de solicitud, ambos receptores rechazan intervalos de la revisión anterior. Pide los intervalos necesarios usando la identidad nueva para terminar.

<a name="sound"></a>

## Escuchar el resultado de una sola operación de audio

Elige una fila para desarrollar un complemento de una sola función. Los tres primeros ejercicios usan señales controladas a 12 kHz y el último un tono sostenido a 48 kHz. Cada objetivo enlaza al diagrama de integración de recursos, planes de edición y motores para grabaciones reales.

![Amplitudes antes y después del cambio de tono y forma de onda alrededor del silencio entre 480 y 520 ms.](../../images/workshop/es/components.svg)

A la izquierda, A (turquesa) tiene energía en mi y B (ámbar) en fa. Do y sol permanecen. A la derecha, el hueco de 40 ms de A queda cubierto en B. Las figuras se miden sobre los WAV enlazados.

| Objetivo | Escuchar | Qué comprobar |
| --- | --- | --- |
| [Afinar una nota del acorde](audio.md#pitch) | [Acorde original](../../../examples/sdk/workshop/sound/mix.wav) · [Nota central un semitono arriba](../../../examples/sdk/workshop/sound/retuned.wav) | La búsqueda detecta 262, 330 y 392 Hz. Solo el componente de 330 Hz se sustituye por otro de unos 349,6 Hz. Escucha los dos tonos exteriores. |
| [Separar una mezcla](audio.md#stems) | [Tono central](../../../examples/sdk/workshop/sound/middle.wav) · [Los otros dos tonos](../../../examples/sdk/workshop/sound/remainder.wav) | Escucha el componente estimado y el residuo por separado. En instrumentos reales los armónicos se solapan. Usa un separador de pistas y escucha cuánto se filtra de las demás partes. |
| [Reparar un hueco](audio.md#repair) | [Con hueco](../../../examples/sdk/workshop/sound/damaged.wav) · [Reparado](../../../examples/sdk/workshop/sound/repaired.wav) | Localiza los ceros consecutivos y estima un periodo de 40 muestras a partir de ambos lados. En esta señal periódica las muestras restauradas coinciden con la referencia. |
| [Alargar el sonido sostenido](audio.md#warp) | [A](../../../examples/sdk/anchored-sustain/source.wav) · [B](../../../examples/sdk/anchored-sustain/extended.wav) | Un tono de 440 Hz pasa de 0,5 a 0,75 s. Compara el ataque y el final, de 0,25 s cada uno, y escucha el tramo sostenido añadido. |

`components.py` solo requiere la biblioteca estándar de Python. Las medidas corresponden a señales controladas. Evalúa la calidad de grabaciones reales con el motor y el material que vayas a usar. [components.py](../../../examples/sdk/workshop/components.py)

```sh
python examples/sdk/workshop/components.py my-components
```

<a name="voice"></a>

## Entregar tres sílabas a un sintetizador y suavizar la consonante

La partitura Core alinea さ・い・う, AFI `/s a/ /i/ /u/`, con do, mi y sol. El receptor resuelve los ID de `lyrics.alignments` y añade la posición del clip. Los WAV empiezan en el segundo 2,500 de la canción y duran 1,875 s.

![Envolventes de las tres notas; solo cambia la s inicial entre A y B.](../../images/workshop/es/syllables.svg)

Compara el siseo de los primeros 85 ms. La ganancia de `/s/` en B es 0,18 veces la de A. Las muestras siguientes, incluidas las vocales y el aire final, son idénticas.

[Partitura con pronunciación](../../../examples/sdk/workshop/syllables.ostf) · [Voz A](../../../examples/sdk/workshop/voice/base.wav) · [Consonante suave B](../../../examples/sdk/workshop/voice/consonant.wav) · [Adaptador de voz](../../../examples/sdk/workshop/voice.py)

```sh
python examples/sdk/workshop/voice.py my-voice --control consonant
```

Elige una carpeta nueva y cambia `--control` a `pitch`, `brightness` (pendiente de los armónicos), `formants` (resonancias) o `breath` (aire final). Compara un ajuste cada vez. Son controles del sintetizador didáctico. Para un canto natural, adapta la pronunciación, la dinámica y la expresión al motor de voz y evalúa la dicción y el fraseo. [Controles independientes](audio.md#timbre) · [Síntesis de canto](audio.md#singing) · [Entrega vocal](score.md#handoff)
