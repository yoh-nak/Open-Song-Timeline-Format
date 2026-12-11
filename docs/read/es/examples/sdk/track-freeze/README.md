<a id="inspect-draft-track-freeze-declarations"></a>
# Inspeccionar el estado de congelación de pistas (borrador)

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/track-freeze/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/track-freeze/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/track-freeze/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/track-freeze/README.md)



Al abrir un proyecto, el DAW puede mostrar qué canales se guardaron congelados e indicar si cambió la partitura o falta la declaración del render. El ejemplo usa un JSON de Production en borrador y lee el hash de la partitura activa del ejemplo de mezclador en formato publicado.

```mermaid
flowchart LR
    Score["Active Score bytes"] --> Digest["SHA-256"]
    Production["Production JSON with trackFreezes"] --> Check["Inspect draft freeze declarations"]
    Digest --> Check
    Check --> State["Channel, render ID, end tick and issues"]
```

Compila con `npm --prefix sdk/typescript run build` y ejecuta `node examples/sdk/track-freeze/inspect.mjs`. Con el SDK de Python instalado o `sdk/python/src` en `PYTHONPATH`, ejecuta lo siguiente desde la raíz del repositorio.

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import inspect_draft_track_freezes

with ZipFile("examples/sdk/mixer-sends/two-sends.ostfp") as package:
    active_digest = sha256(package.read("score.ostf")).hexdigest()
production = Path("examples/sdk/track-freeze/production.draft.json").read_bytes()
inspection = inspect_draft_track_freezes(production, 65_536, active_digest)
print([(record.channel_id, record.end_tick, record.issues) for record in inspection.records])
# [('lead', 3840, ())]
```

Este ejemplo toma los metadatos de una grabación existente para inspeccionar la declaración de congelación. Antes de reproducir, el host debe resolver el render mediante el Manifest y verificar el audio y su duración.

| Problema | Significado |
|---|---|
| `stale-score` | El hash de congelación o la vinculación de la partitura en Production difiere del SHA-256 indicado para la partitura. |
| `missing-channel` o `ambiguous-channel` | El propietario no identifica exactamente un canal de Production. |
| `ineligible-channel` | El tipo de pista no es compatible o no se ha declarado una cantidad positiva de canales. |
| `missing-render-asset` o `ambiguous-render-asset` | El ID del render no identifica exactamente una declaración de recurso en Production. |
| `invalid-render-declaration` | Falta el propósito `audioSource`, un hash válido o un valor positivo de canales, frecuencia de muestreo o fotogramas. |
| `channel-count-mismatch` | El canal del mezclador y el recurso renderizado declaran cantidades de canales distintas. |

Tras compilar TypeScript y habilitar el SDK de Python, ejecuta `python examples/sdk/track-freeze/check.py` para cotejar los casos compartidos. [Especificación en borrador](../../../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="check-an-embedded-render"></a>
## Comprobar un render incluido

```mermaid
flowchart LR
    Project["Draft OSTFP"] --> Binding["Manifest productionAsset binding"]
    Binding --> Wav["Embedded WAVE frame count"]
    Project --> Tempo["Saved tempo and exclusive endTick"]
    Tempo --> Frames["Exact duration × native rate, rounded up"]
    Wav --> Compare["Compare actual and expected frames"]
    Frames --> Compare
```

Pasa el ZIP a `inspectDraftOstfpTrackFreezes(archive, limits)` en JavaScript o `inspect_draft_ostfp_track_freezes(archive, limits)` en Python. El resultado contiene `productionPath` / `production_path`, el ZIP original y los problemas de declaración y del render por congelación. `python examples/sdk/track-freeze/check-bound.py` crea ZIP de prueba con el WAV real incluido y compara ambos SDK. En el intervalo de prueba, 3840 ticks a 960 PPQ y 128 BPM corresponden a 22 500 fotogramas a 12 kHz. A 128.001 BPM el resultado también se redondea hacia arriba a 22 500.

| Problema del render | Significado |
|---|---|
| `unbound-render` | El ID de render inspeccionado en Production carece de vínculo explícito en el Manifest. |
| `unsupported-pcm` | Los bytes no corresponden al subconjunto compatible de WAVE PCM entero. |
| `pcm-declaration-mismatch` | La cantidad de canales, frecuencia de muestreo o número de fotogramas del archivo difiere de la declaración en Production. |
| `timing-unavailable` | La temporización guardada no permite determinar el intervalo dentro de los límites de la comprobación. |
| `render-length-mismatch` | El número real de fotogramas difiere de la duración redondeada hacia arriba a la frecuencia del render. |

La API en borrador solo informa de la comprobación del render cuando su declaración es válida. Un ZIP mal formado o un hash incorrecto de un miembro falla al inspeccionar el paquete. El lector habitual sigue usando la estructura publicada.

<a id="stage-a-render-for-conditional-save"></a>
## Preparar un render para guardado condicional

```mermaid
flowchart LR
    Current["Current OSTFP bytes"] --> Verify["Check render input SHA-256, channel and duration"]
    Render["Host-rendered pre-mixer WAVE"] --> Verify
    Source["Bound original asset, frame window, fades and supported PCM metadata"] --> Verify
    Verify --> Candidate["One draft ZIP with WAV, Manifest binding and freeze record"]
    Candidate --> Host["Host saves conditionally against the original ZIP"]
```

En JavaScript, llama a `stageDraftTrackFreeze(source, limits, { channelId, renderAssetId, endTick, inputProjectSha256 }, render)`. En Python, usa el ejemplo siguiente.

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import OstfpLimits, stage_draft_track_freeze

path = Path("examples/sdk/mixer-sends/two-sends.ostfp")
source = path.read_bytes()
with ZipFile(path) as package:
    test_render = package.read("assets/phrase.wav")
staged = stage_draft_track_freeze(
    source, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze", end_tick=3840,
    input_project_sha256=sha256(source).hexdigest(),
)
print(staged.freeze.expected_frame_count)  # 22500
```

El ejemplo utiliza un WAV de prueba existente para preparar el guardado. En producción, proporciona el render del host previo al mezclador. Usa IDs con letras y cifras ASCII, guiones bajos o guiones. La primera congelación admite proyectos lineales sin planes de interpretación guardados, grupos de tomas, rutas de cadena lateral ni Audio Model. El final debe abarcar los clips y las regiones de audio del canal seleccionado. El host comprueba el render y las dependencias de la ruta activa, guarda de forma condicional y registra Undo.

Las dos operaciones de preparación rechazan una región original si `sourceStartFrame` más `sourceFrameCount` excede el `frameCount` declarado del recurso, o si los fundidos superan su longitud. Un origen de 22 500 fotogramas permite usar los 22 500 a partir del fotograma 0. Si se desplaza el inicio al fotograma 1, el máximo es 22 499. Un intervalo que sobrepasa el origen se rechaza antes de devolver un ZIP candidato.

Si el origen es un WAVE PCM entero compatible, ambas operaciones cotejan el número de fotogramas, la frecuencia de muestreo y los canales guardados con los bytes vinculados. Una declaración de 22 501 fotogramas para un WAV que contiene 22 500 se rechaza aunque la región quepa en el intervalo declarado. El host verifica que los recursos fuera de este subconjunto se puedan decodificar.

<a id="portable-dsp-dependencies"></a>
### Dependencias de Portable DSP

```mermaid
flowchart LR
    Controls["Saved flags and step automation"] --> Slot["Device active during the checked interval"]
    Slot --> Graph["Mapped graph and channel slot"]
    Graph --> Input["Resolve required graph resources"]
    Input --> Change["Stage the freeze or unfreeze in Production"]
    Change --> Pin["Update the DSP document's Production SHA-256"]
    Pin --> Manifest["Update both document digests in Manifest"]
```

El SDK comprueba cada dispositivo que esté habilitado y sin bypass en algún tick del intervalo. Evalúa conjuntamente los indicadores guardados y la automatización escalonada booleana `deviceControl`. Un punto en el tick cero prevalece sobre el indicador guardado. Los puntos del mismo tick se aplican juntos. Si un dispositivo Portable DSP activo del canal seleccionado tiene un grafo sin resolver, una asignación de ranura inválida o un recurso ausente, no se puede preparar el guardado. Cada archivo de coeficientes requerido debe tener su declaración de recurso y su vínculo en el Manifest. Un dispositivo nativo activo también necesita el vínculo de su estado cuando se haya declarado ese recurso.

La congelación comprueba `[0, endTick)`. La descongelación comprueba toda la línea de tiempo activa. Si no hay una duración positiva guardada, comprueba todos los puntos de control. En la prueba, un dispositivo sin coeficiente se habilita en el tick 3840. Se puede preparar una congelación que termine en ese tick. La descongelación necesita el coeficiente porque la reproducción activa continúa más allá.

Cuando cambia Production, el SDK actualiza la referencia al hash de Production en el documento de Portable DSP y los hashes de ambos documentos en el Manifest. Conserva la definición del grafo y los bytes de los coeficientes. El host renderiza y comprueba la ejecución de los dispositivos.

Ejecuta `python examples/sdk/track-freeze/check-stage.py` para comparar byte por byte los archivos preparados por JavaScript y Python. El render MIDI de prueba contiene PCM sintético.

<a id="replace-a-saved-freeze-render"></a>
## Reemplazar un render de congelación guardado

```mermaid
flowchart LR
    Current["Current frozen OSTFP and its SHA-256"] --> Stage["Stage a replacement for one channel"]
    Render["New pre-fader WAVE"] --> Stage
    Stage --> Next["Candidate selects the new WAVE"]
    Stage --> Keep["Retain the old WAVE, source and other freezes"]
    Next --> Save["Host compares current ZIP and saves once"]
```

Si el canal ya está congelado, usa `stageDraftTrackRerender(source, limits, request, render)` o `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)`. Renderiza el origen y la cadena de dispositivos de la instantánea actual en el mismo punto prefader que en la primera congelación. Pasa el SHA-256 del ZIP congelado y un nuevo ID de recurso para el render.

```python
from ostf_sdk import stage_draft_track_rerender

current = staged.output.copy_bytes()
replacement = stage_draft_track_rerender(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze-2", end_tick=3840,
    input_project_sha256=sha256(current).hexdigest(),
)
print(replacement.freeze.declaration.render_asset_id)  # source-freeze-2
```

Este ejemplo independiente reutiliza el PCM de prueba. El host proporciona un WAVE recién renderizado. El candidato sustituye un registro en su posición original y añade un vínculo al WAVE nuevo. Conserva el WAVE anterior y su vínculo, los ajustes del mezclador y las otras congelaciones. Un WAVE anterior ilegible se puede sustituir si el ZIP y los hashes de sus miembros son válidos y se resuelven las entradas originales. Aplica el candidato en un guardado condicional y un paso de Undo.

<a id="stage-an-unfreeze"></a>
## Preparar la descongelación

```mermaid
flowchart LR
    Saved["Frozen OSTFP with current mixer settings"] --> Review["Check current ZIP digest and saved live inputs"]
    Review --> Candidate["Remove only the selected freeze record"]
    Candidate --> Host["Apply through the host's conditional Save"]
    Candidate --> Retained["Keep render WAV, bindings and other freezes"]
```

Pasa el archivo guardado actual a `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)`. Para ampliar el ejemplo anterior en Python, usa lo siguiente.

```python
from ostf_sdk import stage_draft_track_unfreeze

frozen = staged.output.copy_bytes()
restored = stage_draft_track_unfreeze(
    frozen, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    channel_id="source", expected_project_sha256=sha256(frozen).hexdigest(),
)
print(restored.removed.channel_id)  # source
```

La comprobación usa el hash del ZIP actual revisado, de modo que se conservan las ediciones posteriores del mezclador. Al quitar el último registro, se elimina todo el campo opcional `trackFreezes`. El render conserva su vínculo en el Manifest. Si el canal ya está activo, se devuelve la entrada intacta y sin registro eliminado. Antes de aplicar el candidato, el host comprueba que puede activar el origen y su cadena de dispositivos.

`check-stage.py` también verifica que quitar un registro conserve los demás, que falte el audio original impida descongelar y que se pueda conservar un render guardado ilegible al descongelar.

<a id="unfreeze-all-tracks-in-one-save"></a>
## Descongelar todas las pistas en un solo guardado

```mermaid
flowchart LR
    Input["Current frozen OSTFP"] --> Check["Check the original inputs of every frozen track"]
    Check --> Candidate["One candidate ZIP with all freeze records removed"]
    Check --> Failure["A required input is missing: keep the current ZIP"]
    Candidate --> Save["Host's conditional Save and one Undo step"]
```

Usa `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` o la API equivalente de Python para reactivar a la vez todas las pistas congeladas. El candidato conserva los WAV anteriores y el mezclador actual. Al vaciar los registros, elimina el campo `trackFreezes`. Si el proyecto no tiene registros, devuelve el ZIP original exacto y una lista vacía de registros eliminados.

```python
from ostf_sdk import stage_draft_track_unfreeze_all

current = staged.output.copy_bytes()
all_live = stage_draft_track_unfreeze_all(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    expected_project_sha256=sha256(current).hexdigest(),
)
print([row.channel_id for row in all_live.removed])  # ['source'] in the fixture
```

`check-stage.py` congela MIDI y audio en el mismo proyecto. Comprueba que ambos SDK devuelven el mismo ZIP y mantienen los WAV previos y los cambios posteriores del mezclador. Si falta el origen de alguna pista, no se devuelve un candidato colectivo. El host confirma que se puede reproducir en vivo y guarda el candidato en una transacción.

<a id="save-and-undo-in-a-reference-host"></a>
## Guardar y deshacer en un host de referencia

```mermaid
flowchart LR
    Edit["Confirm freeze or unfreeze"] --> Stage["Stage complete OSTFP"]
    Stage --> Save["Compare SQLite checkpoint revision and save"]
    Save --> Reopen["Reopen through another connection"]
    Reopen --> Select["Read either the original or the frozen pre-fader input"]
    Save --> Undo["Undo restores the preceding ZIP"]
```

Con TypeScript compilado y el SDK de Python disponible, ejecuta `python examples/sdk/track-freeze/check-host.py`. Cada host de referencia abre un proyecto SQLite temporal y aplica las operaciones en borrador mediante `ExternalOstfSession`. Otra conexión abre el OSTFP guardado y su recibo tras cada guardado. La prueba cambia la ganancia con la pista congelada y hace que el segundo escritor gane un guardado concurrente. La descongelación fallida no genera recibo y conserva el proyecto ganador. Tras recargar explícitamente, descongelar conserva la ganancia ganadora. Un Undo restaura el ZIP congelado exacto.

La ruta de audio de referencia usa la única región de `two-sends.ostfp`. El render de prueba contiene una muestra PCM distinta en el mismo fotograma. El lector elige una entrada antes del mezclador y registra la muestra, el recurso elegido y la ganancia guardada en cada fase. Los hosts cotejan estas observaciones y los hashes de los ZIP guardados. El ejercicio usa un archivo de audio de prueba. La reproducción en un DAW y el render real de un plug-in requieren pruebas independientes.

<a id="save-all-track-unfreeze-and-undo-it"></a>
### Guardar la descongelación de todas las pistas y deshacerla

```mermaid
flowchart LR
    Both["MIDI and audio both frozen"] --> Stage["Stage all-track unfreeze as one revision"]
    Stage --> Conflict["Competing fader Save keeps both frozen"]
    Conflict --> Retry["Reload and apply to the current ZIP"]
    Retry --> Save["One Save: both tracks live"]
    Save --> Undo["One Undo: both tracks frozen again"]
    Undo --> Redo["One Redo: both tracks live again"]
```

Los hosts añaden un WAV de prueba al canal MIDI con el canal de audio ya congelado. Publican ambas descongelaciones como una sola revisión. Antes de guardar, la otra conexión SQLite sigue viendo las dos congelaciones. El guardado concurrente del fader gana y el intento colectivo no genera recibo. Tras recargar, el SDK rechaza el hash anterior del ZIP y acepta el del proyecto ganador.

Un guardado correcto avanza una revisión de almacenamiento. El lector del formato publicado vuelve a abrir el OSTFP con ambas pistas activas y resuelve ambos WAV conservados. Undo restaura el ZIP ganador exacto con las dos congelaciones. Redo restaura exactamente el ZIP con ambas pistas activas. JavaScript y Python comparan los 16 puntos guardados, incluidos los cuatro nuevos de la descongelación colectiva.

<a id="save-a-replacement-and-undo-it"></a>
### Guardar un reemplazo y deshacerlo

```mermaid
flowchart LR
    Old["Saved freeze with its original WAV"] --> Stage["Stage a replacement using the current ZIP digest"]
    Stage --> Conflict["Competing fader Save wins"]
    Conflict --> Reload["Reload winner; refuse the old render digest"]
    Reload --> Save["Stage from the current ZIP and save once"]
    Save --> Reopen["Reopen and select the new WAV"]
    Reopen --> Undo["Undo restores the original WAV selection"]
    Undo --> Redo["Redo restores the replacement ZIP"]
```

La prueba prepara el reemplazo mientras otra conexión guarda un cambio de fader. El guardado del reemplazo pierde la comparación y no genera recibo. Tras recargar, también se rechaza una propuesta con el hash anterior del ZIP. La siguiente usa el hash recién leído y publica una revisión. La otra conexión sigue leyendo el proyecto ganador hasta que el host guarda el reemplazo de forma condicional.

Al reabrir el proyecto guardado se selecciona el WAV nuevo antes del fader, se conserva el fader ganador y ambos WAV siguen vinculados. El ejemplo usa muestras de signo contrario en el mismo fotograma para distinguir las entradas. Undo y Redo restauran exactamente los ZIP anterior y posterior, respectivamente.

<a id="edit-a-frozen-track"></a>
### Editar una pista congelada

```mermaid
flowchart LR
    Frozen["Saved freeze"] --> Gain["Change the fader"]
    Gain --> Keep["Save with the same freeze WAV"]
    Frozen --> Device["Change pre-fader device automation"]
    Device --> Refuse["Refuse a device-only edit"]
    Device --> Confirm["Confirmed unfreeze and device edit"]
    Confirm --> Stage["Stage both changes in one OSTFP"]
    Stage --> Save["Publish one revision and save"]
    Stage --> Fail["Edit fails: keep the original freeze"]
    Save --> Undo["One Undo restores the frozen ZIP"]
```

El host de referencia concede por separado el cambio de ganancia, la edición del carril de activación del dispositivo original y la descongelación combinada con esa edición. La edición aislada se rechaza si el origen está congelado. La operación combinada prepara la descongelación, aplica la edición y entrega un único candidato completo a `ExternalOstfSession.apply`. Si falla la edición del carril, el candidato de descongelación queda dentro del manejador. Ambos rechazos conservan la revisión actual, el ZIP guardado y el estado de las notificaciones.

La prueba modifica el carril correctamente en la operación combinada y comprueba que la revisión nueva aparece antes del guardado condicional. La ruta activa ya aplica el efecto de inversión de polaridad a la muestra y conserva el fader guardado. Un Undo restaura el ZIP congelado exacto y Redo restaura el ZIP activo editado. Los dos rechazos de edición se prueban en JavaScript y Python. Cada manejador aplica la política de edición de las operaciones que gestiona.

<a id="follow-a-midi-freeze-through-two-sends"></a>
## Seguir la congelación MIDI por dos envíos

```mermaid
flowchart LR
    Notes["Core notes"] --> Instrument["Test instrument"]
    Instrument --> Insert["Test insert"]
    Insert --> Pick{"One pre-fader input"}
    WAV["Bound freeze WAV"] --> Pick
    Pick --> Pre["Pre-fader send"]
    Pick --> Fader["Track fader"]
    Fader --> Post["Post-fader send"]
    Pre --> Bus["Parallel bus"]
    Post --> Bus
    Bus --> Master["Master"]
    Fader --> Master
```

Con la misma compilación de TypeScript y el SDK de Python, ejecuta `python examples/sdk/track-freeze/check-signal.py`. El host convierte las notas a PCM con un oscilador determinista y un eco de una muestra. Congela la pista MIDI, decodifica el WAV vinculado y compara las 360 000 muestras prefader. La ruta congelada omite ambos procesadores. Al descongelar, los restaura en el orden guardado y conserva la reducción del fader.

En el fotograma 1 se mide la contribución de la pista en unidades de muestra PCM. Los dos envíos tienen ganancia fija y el bus y el máster tienen ganancia unitaria.

| Etapa | Envío prefader | Envío postfader | Contribución al máster |
|---|---:|---:|---:|
| Activa | 1920 | 1920 | 7680 |
| Congelada | 1920 | 1920 | 7680 |
| Congelada, ganancia del fader a la mitad | 1920 | 960 | 4800 |
| Descongelada, ganancia del fader aún a la mitad | 1920 | 960 | 4800 |

El ejemplo comprueba también que el SDK de JavaScript informa de los mismos puntos de toma guardados, incluido el envío de audio desactivado. Las conexiones de salida no tienen punto de toma. La señal se modela en un host de referencia Python. El ejemplo de SQLite anterior cubre el guardado con comprobación de revisión y Undo.

<a id="check-a-daw-capture"></a>
## Verificar una captura de DAW

Usa `check-daw-capture.py` para verificar archivos del DAW o de un adaptador. Elige una pista MIDI determinista con un instrumento activo y un inserto, o una pista de audio con una región nativa y sin dispositivos. Envía la pista directamente al máster de ganancia unitaria y, por dos envíos activos, a un bus de ganancia unitaria que llega al mismo máster. Cada envío usa media ganancia (aprox. −6.0206 dB), uno prefader y otro postfader. Centra el panorama y aísla la contribución de la pista.

```mermaid
flowchart LR
    Live["live: save original"] --> Freeze["frozen: freeze, save, reopen"]
    Freeze --> Mix["mixed: halve fader and save"]
    Mix --> Stale["stale: reject unfreeze based on frozen ZIP"]
    Stale --> Unfreeze["unfrozen: reload, unfreeze and save"]
    Unfreeze --> Undo["undo: undo unfreeze and save"]
```

Captura `<stage>.ostfp` y cuatro WAV para cada una de las seis etapas del diagrama. Usa `<stage>-pre-fader.wav`, `<stage>-pre-send.wav`, `<stage>-post-send.wav` y `<stage>-master.wav`. Captura la entrada al mezclador después de la cadena de origen o la selección congelada, cada envío tras su ganancia y la contribución al máster. Usa el mismo fotograma cero e intervalo. Desactiva dither, normalización, procesamiento adicional y audio ajeno. Elige un pico en vivo de entre 128 y 16 000 unidades PCM para evitar silencio y saturación.

| Pista | Intervalo de la partitura de origen | Captura PCM16 mono a 12 kHz |
|---|---|---:|
| MIDI (predeterminada) | `[0, 61440)` | 360 000 fotogramas |
| Audio (`--track-kind audio`) | `[0, 3840)` a 128 BPM y 960 PPQ fijos | 22 500 fotogramas |

Para MIDI, ajusta el tempo y PPQ a la duración, por ejemplo 128 BPM y 960 PPQ. Para audio, usa una región sin silenciar, con ganancia unitaria y límites de fotograma enteros, y un origen PCM16 mono vinculado a 12 kHz. El verificador resuelve `sourceAssetId` en el Manifest, lee `sourceFrameCount` muestras desde `sourceStartFrame` y las sitúa en `startTick`. Antes y después hay silencio. Compara la señal reconstruida con la entrada del mezclador y el WAV congelado vinculado. Una región de 2560 ticks desde el tick 640 ocupa `[3750, 18750)` aunque lea desde el fotograma 1500 del WAV original.

```mermaid
flowchart LR
    Region["Audio region · sourceAssetId"] --> Binding["Manifest binding"]
    Binding --> Slice["Original WAV · frames 1500–16499"]
    Slice --> Timeline["Pre-fader frames 3750–18749"]
    Silence["Silence before and after region"] --> Reference["22,500-frame reference"]
    Timeline --> Reference
    Reference --> Compare["Compare captured PCM"]
    FreezeWav["Bound freeze WAV"] --> Compare
    Captures["Live, frozen and unfrozen captures"] --> Compare
```

En `stale`, tras guardar el cambio de fader, intenta confirmar la descongelación con la revisión de `frozen.ostfp`. Captura el proyecto persistido sin cambios. Recarga, descongela con la revisión actual y ejecuta un Undo. Los archivos `stale` y `undo` deben coincidir byte por byte con el archivo `mixed` anterior.

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel melody --host-build "DAW and adapter build" --evidence verification.json
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --host-build "DAW and adapter build" --evidence audio-verification.json
```

El verificador comprueba la revisión de congelación, el WAV vinculado, la partitura y los miembros originales, el cambio previsto del mezclador y las señales de ambos envíos y el máster en todos los fotogramas. Admite hasta dos unidades PCM16 de diferencia por redondeo. Solo escribe los SHA-256 si todas las comprobaciones pasan. El adaptador registra los archivos a partir de operaciones reales. El verificador comprueba su coherencia; la procedencia exige evidencia adicional. Las pruebas automáticas usan archivos sintéticos.

Para volver a verificar la captura, indique el informe guardado y las mismas opciones de canal y perfil. El verificador repite las comprobaciones de audio y del proyecto y compara cada archivo con su SHA-256 registrado. Si se registró la solicitud del adaptador, también la comprueba.

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --verify-evidence audio-verification.json
```

Para asociar las capturas con una compilación del DAW, pase `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` al generar el informe y al volver a verificarlo. El verificador registra y compara los SHA-256 de ambos archivos. Use `--source-commit COMMIT` con un SHA de Git completo para registrar la revisión del código fuente y exigir esa revisión y el mismo verificador al volver a comprobar el resultado. El operador indica la relación entre el DAW, el registro de transacciones y las capturas.

<a id="capture-device-edits-while-frozen"></a>
### Capturar ediciones de dispositivo durante la congelación

Añade `--device-edit DEVICE_ID` a cualquiera de los perfiles. Usa como último inserto un inversor de polaridad sin latencia. Comienza con el dispositivo desactivado y sin bypass. Pon un punto booleano `deviceControl.enabled` con `false` en el tick cero. La cadena MIDI comienza con el instrumento activo, y la de audio solo contiene el inversor.

```mermaid
flowchart LR
    Base["undo · saved frozen ZIP"] --> Denied["Device-only edit rejected"]
    Denied --> Failed["Unfreeze + invalid edit rejected"]
    Failed --> Edit["Unfreeze + enable insert saved"]
    Edit --> Undo["One Undo restores frozen ZIP"]
    Undo --> Redo["One Redo restores edited ZIP"]
```

Tras el punto `undo` del procedimiento base, captura un OSTFP y los mismos cuatro WAV por etapa adicional. En total son 11 OSTFP y 44 WAV.

| Etapa adicional | Qué capturar |
|---|---|
| `edit-denied` | Intenta activar el inserto sin descongelar. Captura el proyecto congelado sin cambios. |
| `compound-failed` | Confirma una operación combinada con una edición inválida del carril, como una cadena en vez de un booleano. Captura el proyecto congelado sin cambios. |
| `compound-edit` | Descongela y cambia el punto existente a `true` en una operación. Guarda y captura el proyecto activo y su señal invertida. |
| `compound-undo` | Deshaz una vez y guarda. Captura el ZIP congelado restaurado y su señal original. |
| `compound-redo` | Rehaz una vez y guarda. Captura el ZIP activo restaurado y su señal invertida. |

Escribe `device-edits.json` con `stages` desde `undo`, seguido de las cinco etapas en orden. Registra en cada fila `stage`, `outcome`, `projectRevision`, `storageRevision` y `projectSha256` del ZIP guardado. Usa `baseline` para `undo`, `rejected` para las dos siguientes y `saved` para las tres últimas. Los contadores pueden comenzar en cualquier entero no negativo. Conservan su valor si hay rechazo y avanzan una vez por cada operación y guardado correctos. El adaptador registra los valores observados del host.

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel source --track-kind audio --device-edit polarity --host-build "DAW and adapter build" --evidence edit-verification.json
```

El verificador confirma que la edición combinada solo modifica el punto de activación existente y retira la congelación, conservando el fader y el render. Compara la polaridad prevista en ambos envíos y el máster, fotograma a fotograma. La extensión escribe evidencia versión 2 con el SHA-256 del registro de revisiones. El procedimiento base conserva la versión 1.

<a id="run-a-daw-capture-adapter"></a>
### Ejecutar un adaptador de captura de DAW

El verificador puede iniciar un adaptador y cotejar sus exportaciones en la misma ejecución. Elige una carpeta de captura vacía o una nueva bajo un padre existente. Usa un proyecto de prueba separado en el DAW.

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-audio --track-kind audio --channel source --device-edit polarity --host-adapter adapter.py --host-build "DAW and adapter build" --evidence audio-verification.json
```

```mermaid
flowchart LR
    Checker["Checker writes case.json"] --> Adapter["Adapter runs the DAW's operations"]
    Adapter --> Export["OSTFP checkpoints, WAVs and optional trace"]
    Export --> Verify["Checker verifies the captures"]
    Verify --> Evidence["Evidence with file hashes"]
```

El verificador ejecuta el binario o usa el intérprete actual para un adaptador `.py`. Pasa cada `--adapter-arg` por separado y luego las rutas absolutas de `case.json` y del directorio de salida. El adaptador escribe allí y termina correctamente al completar las exportaciones. Si falla, devuelve un código distinto de cero. El plazo predeterminado es de 900 segundos y se modifica con `--adapter-timeout`.

| Campo del caso | Datos para el adaptador |
|---|---|
| `mode`, `captureVersion` | `track-freeze` y la versión de captura base, de edición, de reemplazo o colectiva |
| `trackKind`, `channelId`, `deviceId` opcional | Caso a preparar, canal de Production e inserto que se prueban |
| `sourceInterval`, `pcm` | Intervalo en ticks, reloj y ajustes PCM de captura |
| `stages`, `stems` | Puntos de control en orden y cuatro nombres de salida en cada uno |
| `deviceEditTrace` | Nombre del registro ampliado de revisiones |
| `rerenderTrace`, `rerenderWinnerGain` | Nombre del registro de revisiones y ganancia lineal del fader ganador al reemplazar |
| `allTrackUnfreeze` | Canal MIDI, intervalo y pista parcial MIDI independientes, nombre del registro y ganancia del fader de audio ganador |

El adaptador ejecuta las operaciones documentadas en el DAW real y exporta cada punto y señal observados. El verificador conserva las exportaciones y registra los hashes del adaptador y la solicitud en la evidencia. Si el adaptador o la verificación falla, no se escribe el informe. El modo sin conexión acepta carpetas ya capturadas.

<a id="capture-a-replacement-freeze-render"></a>
### Capturar un render de congelación de reemplazo

Añade `--rerender` al perfil base MIDI o de audio. Ejecuta aparte el perfil de edición de dispositivos. Desde `undo`, con el WAV congelado original y media ganancia en el fader, prepara un render nuevo a partir de ese ZIP. Antes de guardarlo, otro escritor reduce el fader a un cuarto y guarda.

```mermaid
flowchart LR
    Base["Original frozen ZIP · half gain"] --> Winner["Competing Save · quarter gain"]
    Winner --> Refuse["Old Save and old input digest rejected"]
    Refuse --> Replace["Save replacement based on winning ZIP"]
    Replace --> Undo["Undo restores winning ZIP"]
    Undo --> Redo["Redo restores replacement ZIP"]
```

Mantén el origen determinista. Ambos renders pueden contener el mismo PCM porque el fader está después. El verificador compara las cuatro señales y distingue ambos WAV por el ID de recurso seleccionado.

| Etapa adicional | Qué capturar |
|---|---|
| `rerender-winner` | Proyecto guardado aparte, con la congelación original y ganancia a un cuarto. |
| `rerender-save-conflict` | Proyecto ganador tras rechazarse el primer guardado del reemplazo. |
| `rerender-stale` | El mismo proyecto tras recargar y rechazar el hash antiguo. |
| `rerender-saved` | Reemplazo sobre el ZIP ganador, con un ID nuevo y ambos WAV conservados. |
| `rerender-undo` | ZIP ganador tras un Undo y un guardado. |
| `rerender-redo` | ZIP de reemplazo tras un Redo y un guardado. |

Escribe un OSTFP y cuatro WAV estándar por etapa. En `rerender.json`, `stages` empieza con `undo` y sigue con las seis etapas. Usa los campos de revisión y SHA-256 del registro de edición y añade `selectedRenderAssetId`. Usa `baseline` para `undo`, `rejected` para las dos etapas rechazadas y `saved` para las restantes. Registra las revisiones persistidas. El guardado competidor y los guardados correctos avanzan ambos contadores una vez; los rechazos los mantienen. En los dos rechazos y `rerender-saved`, escribe `inputProjectSha256`: el hash de `undo` para los rechazos y el de `rerender-winner` para el guardado.

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-rerender --track-kind audio --channel source --rerender --host-adapter adapter.py --host-build "DAW and adapter build" --evidence rerender-verification.json
```

Comprueba 12 OSTFP, 48 WAV y el registro de reemplazo y genera evidencia versión 3. Los perfiles existentes siguen produciendo las versiones 1 y 2.

<a id="capture-all-track-unfreeze"></a>
### Capturar la descongelación de todas las pistas

Usa `--all-track-unfreeze MIDI_CHANNEL_ID` con `--track-kind audio`. Ejecuta el perfil base de audio en un proyecto que también tenga una pista MIDI mono determinista. Continúa desde su último `undo`, con el audio congelado y el MIDI activo.

```mermaid
flowchart LR
    Audio["Audio freeze saved"] --> Both["Add the MIDI freeze"]
    Both --> Conflict["Competing mixer Save keeps both freezes"]
    Conflict --> Live["Reload and save both tracks live"]
    Live --> Undo["Undo restores both freezes"]
    Undo --> Redo["Redo restores the all-live ZIP"]
```

| Etapa adicional | Qué capturar |
|---|---|
| `batch-frozen` | Congela el MIDI de `undo.ostfp` y guarda ambas congelaciones. Conserva media ganancia en el fader de audio. |
| `batch-winner` | Prepara la descongelación total y deja que otro escritor guarde el fader de audio a un cuarto, conservando ambas congelaciones. |
| `batch-conflict` | Captura el ZIP ganador tras rechazarse el guardado de la descongelación total. |
| `batch-stale` | Recarga, vuelve a enviar el hash antiguo y captura el ZIP ganador sin cambios. |
| `batch-live` | Descongela sobre el ZIP ganador y guarda. Captura ambas pistas activas y conserva ambos renders. |
| `batch-undo` | Deshaz una vez y guarda el ZIP restaurado con dos pistas congeladas. |
| `batch-redo` | Rehaz una vez y guarda el ZIP restaurado con ambas pistas activas. |

Por etapa adicional, exporta el OSTFP, cuatro WAV estándar de audio aislado y `<stage>-midi-pre-fader.wav`. El intervalo MIDI es `[0, 61440)` ticks a 128 BPM y 960 PPQ, o 360 000 fotogramas PCM16 mono a 12 kHz. El audio sigue en 22 500 fotogramas. Usa un instrumento MIDI determinista para comparar las rutas activa y congelada.

En `all-track-unfreeze.json`, `stages` comienza en `undo` y sigue con siete puntos. Registra resultado, revisiones y SHA-256. Añade `selectedRenderAssetIds` para asociar los canales congelados a los IDs elegidos. En `undo` solo está audio, con ambos congelados están los dos, y con ambos activos queda vacío. Usa `rejected` en `batch-conflict` y `batch-stale`, `baseline` en `undo` y `saved` en los demás. Añade `expectedProjectSha256` en los dos rechazos y `batch-live`, con el hash de `batch-frozen` para los rechazos y de `batch-winner` para el éxito.

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-all --track-kind audio --channel source --all-track-unfreeze melody --host-adapter adapter.py --host-build "DAW and adapter build" --evidence all-track-verification.json
```

Comprueba 13 OSTFP, 59 WAV y el registro antes de emitir evidencia versión 4. Abre el ZIP con todas las pistas activas mediante el lector publicado, comprueba los dos WAV conservados y coteja los ZIP exactos tras Undo y Redo. Los demás perfiles siguen disponibles.
