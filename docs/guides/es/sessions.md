# Crear flujos de colaboración e IA

[![English](../../images/nav/lang-en.svg)](../en/sessions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/sessions.md) [![Español](../../images/nav/lang-es.svg)](sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/sessions.md)

Tocar en grupo, confirmar cambios simultáneos y aceptar una propuesta de IA requieren estados y permisos distintos. Estos ejemplos describen la implementación en un anfitrión o servicio.

[![Partitura y voz](../../images/nav/score-es.svg)](score.md) [![Editar audio](../../images/nav/audio-es.svg)](audio.md)

## Elegir una tarea

- [Reanudar juntos una sesión distribuida](#session)
- [Colaborar en el mismo arreglo](#coedit)
- [Cargar una toma en un DAW en la nube](#cloud)
- [Improvisar sobre el acorde actual](#adlib)
- [Pedir a la IA solo el bajo del estribillo](#arrange)
- [Componer una canción a partir de una imagen](#compose)

Instala el archivo npm o el wheel del SDK 0.1.0. Ejecuta los ejemplos desde la raíz de esta copia del repositorio. Usa un módulo ES de Node.js para JavaScript. [Instalar el SDK](score.md#setup)

Los ejemplos de borrador utilizan las versiones que indican.

<a name="session"></a>

## Reanudar juntos una sesión distribuida

Al reconectarse, un músico puede recuperar la canción y el punto de reproducción del grupo.

![A y B siguen a la autoridad H y reproducen la misma secuencia de eventos.](../../images/workflows/session.svg)

*A y B siguen a la autoridad H y reproducen la misma secuencia de eventos.*

**Implementación**　Separa proyectos, fija la identidad del Score y conserva participantes, autoridad y ancla de reloj. `open_project` lee el documento Distributed Session 0.8 en OSTFP 6.0. Para el historial 0.7 compatible existe `verifyBaselineSessionStateHistory`. El anfitrión gestiona transporte, sincronización y búferes. Comprueba la secuencia desde el último punto confirmado.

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

<a name="coedit"></a>

## Colaborar en el mismo arreglo

Bajista y arreglista pueden escuchar dos ideas para el mismo compás y conservar la toma elegida.

![Dos ediciones parten de S0. Al aceptar una, el proyecto pasa a S1.](../../images/workflows/coedit.svg)

*Dos ediciones parten de S0. Al aceptar una, el proyecto pasa a S1.*

**Implementación**　Con dos instantáneas cerradas de 5.4, `makeEfficientProposal` prepara una propuesta delimitada. Obtén los recursos, comprueba permisos y compara el inventario vigente. Guarda el cambio, el estado para deshacerlo y el recibo en una transacción. Indica el conflicto para la segunda propuesta sobre S0. Una repetición de la operación confirmada devuelve el mismo recibo.

[efficient-inventory-request.md](../../../examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## Cargar una toma en un DAW en la nube

El navegador puede mostrar primero la estructura de la canción y descargar una toma cuando se vaya a escuchar.

![Se recuperan los últimos 4096 bytes de un recurso de 8 KiB y se comprueba el conjunto.](../../images/workflows/cloud.svg)

*Se recuperan los últimos 4096 bytes de un recurso de 8 KiB y se comprueba el conjunto.*

**Implementación**　El servicio autoriza al usuario y al proyecto antes de exponer el inventario. Usa `resolveEfficientFragment` para una selección compatible y `makeEfficientBlobChunk` para rangos de un recurso inmutable autorizado. Al ensamblarlos comprueba longitud y SHA-256. La aplicación aporta cuentas, almacenamiento, red e interfaz. Puede ejecutar el SDK de Node.js en el servidor.

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../../examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## Improvisar sobre el acorde actual

El intérprete puede probar una respuesta diferente en cada vuelta y quedarse con su favorita.

![Un generador propone una frase sobre G en el cuarto compás.](../../images/workflows/adlib.svg)

*Un generador propone una frase sobre G en el cuarto compás.*

**Implementación**　Entrega acorde, tonalidad, registro, pista y ventana de pulsos a un motor de reglas o modelo externo. Comprueba altura, inicio y duración de las notas. Escucha en un búfer temporal y conserva la frase original si vence el plazo. Crea una propuesta sobre la base fijada cuando el músico decida guardar la frase.

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [draft-note-candidate-adoption.md](../../../examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## Pedir a la IA solo el bajo del estribillo

La instrucción puede ser «dale más movimiento al final» manteniendo la melodía y la letra.

![Una nota se convierte en dos dentro de la selección. El material circundante se conserva.](../../images/workflows/arrange.svg)

*Una nota se convierte en dos dentro de la selección. El material circundante se conserva.*

**Implementación**　Vincula la pista, intervalo de ticks, partes protegidas e instantánea de origen a la petición. El motor externo devuelve un candidato. Comprueba la base y el alcance real del cambio, escucha y acepta. El ejemplo enlazado muestra la vinculación y modifica una nota de forma determinista.

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../../examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## Componer una canción a partir de una imagen

La persona puede empezar con «un piano tranquilo al amanecer». La aplicación necesita un motor de composición de canciones completas.

![Una idea para piano en 6/8 a 72 BPM se convierte en secciones y melodía.](../../images/workflows/compose.svg)

*Una idea para piano en 6/8 a 72 BPM se convierte en secciones y melodía.*

**Implementación**　Envuelve una partitura vacía con `packageScore` / `package_score` y prepara una petición para todo el proyecto vinculada a esa base. El motor devuelve un Score con estructura, armonía y melodía, o una grabación. Presenta los resultados de solo audio como grabaciones. Comprueba el candidato y guarda el proyecto elegido.

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## Más información

[![Índice de API](../../images/nav/api-es.svg)](../../../sdk/API_REFERENCE.md) [![Descargar](../../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
