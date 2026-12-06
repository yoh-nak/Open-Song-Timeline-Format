# Crear flujos de colaboración e IA

[![English](../../images/nav/lang-en.svg)](../en/sessions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/sessions.md) [![Español](../../images/nav/lang-es.svg)](sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/sessions.md)

[![Instalar SDK](../../images/nav/install-es.svg)](start.md) [![Crear con IA](../../images/nav/build-es.svg)](build.md)

Tocar en grupo, confirmar cambios simultáneos y aceptar una propuesta de IA requieren estados y permisos distintos. Estos ejemplos describen la implementación en un anfitrión o servicio.

Cuando la canción ya existe, el grupo necesita acordar el punto de entrada y la toma que va a conservar. Si solo hay una idea, un motor de composición puede devolver una primera versión. Elige la tarea de tu aplicación.

[![Partitura y voz](../../images/nav/score-es.svg)](score.md) [![Editar audio](../../images/nav/audio-es.svg)](audio.md) [![Taller de escucha](../../images/nav/lab-es.svg)](workshop.md#exchange)

## Elegir una tarea

- [Reanudar juntos una sesión distribuida](#session)
- [Colaborar en el mismo arreglo](#coedit)
- [Cargar una toma en un DAW en la nube](#cloud)
- [Improvisar sobre el acorde actual](#adlib)
- [Pedir a la IA solo el bajo del estribillo](#arrange)
- [Componer una canción a partir de una imagen](#compose)

Instala el archivo npm o el wheel del SDK 0.6.0. Ejecuta los ejemplos desde la raíz de esta copia del repositorio. Usa un módulo ES de Node.js para JavaScript. [Instalar el SDK](score.md#setup)

Los ejemplos de borrador utilizan las versiones que indican.

<a name="session"></a>

## Reanudar juntos una sesión distribuida

Al reconectarse, un músico puede recuperar la canción y el punto de reproducción del grupo.

![A y B siguen a la autoridad H y reproducen la misma secuencia de eventos.](../../images/workflows/es/session.svg)

*A y B siguen a la autoridad H y reproducen la misma secuencia de eventos.*

**Implementación**　Separa proyectos, fija la identidad del Score y conserva participantes, autoridad y ancla de reloj. `open_project` lee el documento Distributed Session 0.8 en OSTFP 6.0. Para el historial 0.7 compatible existe `verifyBaselineSessionStateHistory`. El anfitrión gestiona transporte, sincronización y búferes. Comprueba la secuencia desde el último punto confirmado.

![El anfitrión indica el Score y la autoridad + El músico indica su último evento confirmado → Reproducir los eventos de la misma revisión → Entrar en el pulso acordado con el reloj del anfitrión](../../images/implementation/es/session.svg)

[Reproducir localmente un evento reenviado](workshop.md#exchange)

### Probar · Python

Crea el proyecto de ejemplo con un nombre de archivo nuevo y lee el documento declarado para identificar quién tiene la autoridad.

```sh
python examples/sdk/full_companions.py session-demo.ostfp
ostf-validate --auto session-demo.ostfp
```

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_members=100,
                     max_expanded_bytes=4_000_000)
project = open_project(Path("session-demo.ostfp").read_bytes(), limits)
state = json.loads(project.read_member("distributedSession.json").copy_bytes())
print(state["sessionId"], state["sessionStatus"], state["authorityParticipantId"])
```

`ensemble prepared lead`

[full_companions.py](../../../examples/sdk/full_companions.py) · [baseline-session-checkpoint.json](../../../sdk/fixtures/baseline-session-checkpoint.json)

<a name="session-save-recovery"></a>

### Recuperar un guardado cuando se pierde su respuesta

El ejemplo de punto de control de Distributed Session 0.7 usa SQLite. Después de reconectar, lee el historial guardado y reintenta con el mismo ID de evento y contenido JSON. Cambiar solo los espacios en blanco conserva la identidad del evento. Cambiar la asignación con ese mismo ID da `SDK.IDEMPOTENCY_CONFLICT` y conserva los bytes y la revisión guardados. Si dos escritores envían candidatos diferentes contra la misma revisión, se guarda uno. El otro recarga el estado registrado antes de preparar otra edición.

[Ejemplo de puntos de control con los SDK instalados](../../../tools/check_installed_session_checkpoint.mjs)

<a name="coedit"></a>

## Colaborar en el mismo arreglo

Bajista y arreglista pueden escuchar dos ideas para el mismo compás y conservar la toma elegida.

![Dos ediciones parten de S0. Al aceptar una, el proyecto pasa a S1.](../../images/workflows/es/coedit.svg)

*Dos ediciones parten de S0. Al aceptar una, el proyecto pasa a S1.*

**Implementación**　Con dos instantáneas cerradas de 5.4, `makeEfficientProposal` prepara una propuesta delimitada. Obtén los recursos, comprueba permisos y compara el inventario vigente. Guarda el cambio, el estado para deshacerlo y el recibo en una transacción. Indica el conflicto para la segunda propuesta sobre S0. Una repetición de la operación confirmada devuelve el mismo recibo.

![Ambos músicos proponen cambios sobre S0 → El anfitrión compara alcance y revisión → Si coinciden, guardar edición, deshacer y recibo / Si hay conflicto, comparar con la toma actual](../../images/implementation/es/coedit.svg)

[Escuchar la toma inicial y la alternativa](workshop.md#song)

[efficient-inventory-request.md](../../read/es/examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../read/es/sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## Cargar una toma en un DAW en la nube

El navegador puede mostrar primero la estructura de la canción y descargar una toma cuando se vaya a escuchar.

![Se recuperan los últimos 4096 bytes de un recurso de 8 KiB y se comprueba el conjunto.](../../images/workflows/es/cloud.svg)

*Se recuperan los últimos 4096 bytes de un recurso de 8 KiB y se comprueba el conjunto.*

**Implementación**　El servicio autoriza al usuario y al proyecto antes de exponer el inventario. Usa `resolveEfficientFragment` para una selección compatible y `makeEfficientBlobChunk` para rangos de un recurso inmutable autorizado. Al ensamblarlos comprueba longitud y SHA-256. La aplicación aporta cuentas, almacenamiento, red e interfaz. Puede ejecutar el SDK de Node.js en el servidor.

![Elegir una toma en el navegador → Comprobar acceso e identidad en el servidor → Descargar los intervalos de bytes que faltan → Verificar longitud y SHA-256 antes de escuchar](../../images/implementation/es/cloud.svg)

[Recuperar el proyecto en dos partes](workshop.md#exchange)

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../read/es/examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## Improvisar sobre el acorde actual

El intérprete puede probar una respuesta diferente en cada vuelta y quedarse con su favorita.

![Un generador propone una frase sobre G en el cuarto compás.](../../images/workflows/es/adlib.svg)

*Un generador propone una frase sobre G en el cuarto compás.*

**Implementación**　Entrega acorde, tonalidad, registro, pista y ventana de pulsos a un motor de reglas o modelo externo. Comprueba altura, inicio y duración de las notas. Escucha en un búfer temporal y conserva la frase original si vence el plazo. Crea una propuesta sobre la base fijada cuando el músico decida guardar la frase.

![Leer el acorde G y los pulsos del compás 4 → El generador propone cinco notas en ese intervalo → A tiempo, tocar desde el búfer de prueba / Fuera de plazo, tocar el acompañamiento original](../../images/implementation/es/adlib.svg)

[Escuchar el adorno de bajo en contexto](workshop.md#song)

### Probar un adorno en el cuarto compás

Este pequeño generador lee Lite con el SDK y propone sol–si–re–si–sol solo si el cuarto compás contiene cuatro pulsos de G. Cada evento de prueba indica el tick desde el comienzo, la duración y la altura MIDI. La partitura original queda disponible para el acompañamiento.

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

source = Path("examples/sdk/four-bars.ostfl").read_bytes()
score = expand_lite_bytes(source, 65536, 128).core
beat = score["ppq"]
bar_start = 12 * beat  # fourth bar of the example in 4/4
chord = next((c for c in score["harmony"]["chords"] if c["start"] == bar_start), None)
preview = []
if chord and chord["label"] == "G" and chord["duration"] == 4 * beat:
    offset = bar_start
    for pitch, duration in [(67, beat), (71, beat), (74, beat // 2),
                            (71, beat // 2), (67, beat)]:
        preview.append((offset, duration, pitch))
        offset += duration
print(preview)
```

```text
[(11520, 960, 67), (12480, 960, 71), (13440, 480, 74), (13920, 480, 71), (14400, 960, 67)]
```

La última nota termina en el tick 15360, justo en el límite del compás. Cambia el acorde final de G a F en una copia del archivo y el generador, que solo admite G, devuelve una lista vacía.

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [draft-note-candidate-adoption.md](../../read/es/examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## Pedir a la IA solo el bajo del estribillo

La instrucción puede ser «dale más movimiento al final» manteniendo la melodía y la letra.

![Una nota se convierte en dos dentro de la selección. El material circundante se conserva.](../../images/workflows/es/arrange.svg)

*Una nota se convierte en dos dentro de la selección. El material circundante se conserva.*

**Implementación**　Vincula la pista, intervalo de ticks, partes protegidas e instantánea de origen a la petición. El motor externo devuelve un candidato. Comprueba la base y el alcance real del cambio, escucha y acepta. El ejemplo enlazado muestra la vinculación y modifica una nota de forma determinista.

![Bajo del estribillo e instrucción sobre una versión fija + Voz, otras pistas y notas protegidas → Comparar el candidato de IA con el Score de origen → Escuchar cambios permitidos y confirmar la toma elegida](../../images/implementation/es/arrange.svg)

[Comparar las dos tomas del cuarto compás](workshop.md#song)

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../read/es/examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## Componer una canción a partir de una imagen

La persona puede empezar con «un piano tranquilo al amanecer». La aplicación necesita un motor de composición de canciones completas.

![Una idea para piano en 6/8 a 72 BPM se convierte en secciones y melodía.](../../images/workflows/es/compose.svg)

*Una idea para piano en 6/8 a 72 BPM se convierte en secciones y melodía.*

**Implementación**　Envuelve una partitura vacía con `packageScore` / `package_score` y prepara una petición para todo el proyecto vinculada a esa base. El motor devuelve un Score con estructura, armonía y melodía, o una grabación. Presenta los resultados de solo audio como grabaciones. Comprueba el candidato y guarda el proyecto elegido.

![Una idea y un Score vacío → El anfitrión encarga la pieza al motor de composición → Con un Score se editan estructura, acordes y melodía / Escuchar y adoptar el audio como recurso](../../images/implementation/es/compose.svg)

[Abrir la propuesta completa para el amanecer](workshop.md#song)

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## Más información

[![Índice de API](../../images/nav/api-es.svg)](../../read/es/sdk/API_REFERENCE.md) [![Descargar](../../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/es/spec/6.0/SPECIFICATION.md) · [Cobertura del SDK en esta rama](../../../sdk/SCOPE.json)
