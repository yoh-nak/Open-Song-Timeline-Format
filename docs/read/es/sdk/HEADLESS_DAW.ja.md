<a id="画面を持たないdaw機能とピアノロール編集"></a>
# Función DAW sin revisión y edición de rollos de piano

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/HEADLESS_DAW.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/HEADLESS_DAW.ja.md) [![Español](../../../images/nav/lang-es.svg)](HEADLESS_DAW.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/HEADLESS_DAW.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/HEADLESS_DAW.ja.md)


El piano roll, OSTF Tool, el editor del instrumento y un script externo pueden compartir los ID de nota y evento MIDI de Core. El anfitrión controla la interfaz, los permisos, las revisiones, el guardado y Undo. El SDK lee, valida y prepara cambios.

<a id="dawの操作と保存先"></a>
## Funcionamiento y destino de DAW

| DAWContact Nosotros | Dónde guardar Core | Rango de SDKs |
|---|---|---|
| Pantalla de rollos de piano | `tracks[].clips[].notes[]` | Python `read_core_note_window` para leer el lanzamiento y el intervalo de la nota original |
| Notas de insumos | `notes[].start`、`duration`、`pitch` | Python `stage_core_note_placements` para previsualizar la inserción en un clip de melodía vacío |
| Mover, cambiar, borrar notas | `notes[].start`、`duration`Nota ID | Python `stage_core_note_edits` para previsualizar cambios en notas directas de Core 6.0.0 independiente |
| Editar la velocidad de inicio y las notas de división | `notes[].velocity`、`notes[]` | Editar perfil r1 en Python TypeScript.Crear candidatos al igualar las notas anteriores |
| CC | `midiEvents[]` y `controlChange` | Mantenga el número de controlador y edite el valor 0-127 |
| PC | `programChange.program` | Programa 0–127. El host preve combinaciones con Bank Select CC 0 y CC 32. |
| Bend | `pitchBend.value14` | 0~16383, el centro es 8192.Conversión a St sigue el rango de curvas fuente de sonido |
| Después de tocar | `channelPressure.value`、`polyPressure.value` | Valor 0~127.Distinguidas unidades de canal y unidades clave, existentes `targetNoteId` Contáctanos |

La segunda mitad es Python `read_core_midi_event_window` para mirar hacia arriba`stage_core_midi_event_values` Editar el valor de un evento existente en la vista previa.Eventos `start` es clip relativo Tick.Source Tick sección semi-abierto en la partitura `[start, end)` . El host de reproducción resuelve posiciones después de la expansión de repetición y los mapea a marcos de audio.

<a id="順番に検証できる編集経路"></a>
## Editar flujos de trabajo para verificar con el fin

```mermaid
flowchart LR
  A["DAWのピアノロール / OSTF Tool / プラグイン / 外部スクリプト"] --> B["ホストが選択・権限・改訂を確定"]
  B --> C["SDKでノートとMIDIイベントを参照"]
  C --> D["IDと変更前後の値で提案"]
  D --> E["SDKが検査し保存候補を生成"]
  E --> F["ホストでプレビュー・確定・Undo"]
  F --> G["再読込して結果を照合"]
  G --> H["必要な次の操作を選ぶ"]
  H --> C
```

Para pasar las propuestas anteriores con Herramientas y Plugins, compruebe la respuesta de las operaciones de destino tanto en los hosts como en los opositores y comprueba las projectID,Revision,Track・Clip IDSelected EventsIDfixed en el anfitrión。Puede utilizar el perfil de edición r1 existente para editar y dividir las notas velocidad。MIDIPython Edición del evento ValueSDKIn la vista previa, puede ejecutarlo independientemente del contrato de conexión Herramientas.。Para publicar esta edición en el transporte común, utilice la dedicada operation.IDAdd y revisar, y permitir sólo con la conexión explícitamente indicada.。Plug-in real-timeMIDIDifferent las habilidades y las pruebas de calibración son necesarias input/output y operación del parámetro.。

En el proyecto de especificación de conexión, operación `edit-midi-event-values` Contáctanos `midi-event-selection` Negociar y utilizar la propuesta existente Transport.Hosts conecta selección y revisiones a las sesiones de edición existentes.Por ejemplo, la siguiente línea de cambios recibidos de la herramienta:

```json
[
  {"eventId": "expression-1", "before": 48, "after": 80},
  {"eventId": "bend-1", "before": 8192, "after": 10240}
]
```

El host comprueba filas duplicadas, identificaciones inválidas y revisiones antes de preparar a un candidato contra la instantánea de selección.

<a id="画面なしで再現する"></a>
### Reproduce sin GUI

Ejecutar lo siguiente en la raíz del repositorio:El ejemplo de referencia actualiza el post-touch de CC, PC, Bend y Channel Poly para confirmar el almacenamiento, recarga, deshacer y los casos de rechazo.

```sh
python -B examples/sdk/tools-editing/check_headless_midi_edit.py sdk/python/src
```

[Ejemplo ejecutable](../../../../examples/sdk/tools-editing/check_headless_midi_edit.py) · [API Referencia](API_REFERENCE.md#stage-existing-core-midi-event-values) · [Función Diferentes características](../../../../sdk/features/maturity.es.md#area-midi-editing) · [Perfil de edición](../examples/sdk/tools-editing/README.md)

<a id="direct-note-edits"></a>

<a id="ノートの移動長さ変更削除"></a>
### Mover, cambiar, borrar notas

`stage_core_note_edits` toma la versión revisada SHA-256, IDs de seguimiento y clip, identificaciones de notas seleccionadas y editas claves por ID de nota. Para movimientos y redimensionamiento del uso `(開始, 終了)` Fuente Tick, eliminar `None` . La garrapata final es exclusiva. Mantenga el nuevo intervalo dentro del mismo clip y canción.

El SDK inspecciona hasta 64 notas de un solo clip y devuelve un candidato a cambio.Retiene el ID, volumen, velocidad y orden de las notas a dejar.Por ejemplo, puede editar notas con la misma altura de sonido por separado por ID.Reject scores containing lyrics, MIDI events, scales, Take programs, playing plans and other unresponsive references.The host confirms the candidate and manages the save and saves.

```sh
python -B examples/sdk/tools-editing/check_direct_note_edits.py sdk/python/src
```

[Nota Editar API](API_REFERENCE.md#stage-direct-core-note-edits) · [Examen de Reproducción](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="次の実装と受入条件"></a>
### Próximas condiciones de aplicación y aceptación

1. Reproduce las mismas entradas y rechazos en TipoScript, y luego compare commit, reabierto y Deshacer con dos hosts independientes de Herramientas.
2. Reproduce las ediciones de notas en TipoScript y las letras de verificación, expresión por nota, Take and Comp preservation. Compruebe la inserción, movimiento y eliminación de MIDI por separado.
3. OSTFP confirma el efecto del documento adjunto y el material, y la referencia modificada y el digesto están alineados.Verificar la reproducción y renderizar separadamente de los resultados guardados.

El catálogo de características distingue lectura, generación de candidatos, ahorro y deshacer, integración de host y evidencia en tiempo real para cada operación.

<a id="piano-roll-tools"></a>

<a id="ostf-toolsからピアノロールを操作する"></a>
## Rollos de piano operativo de OSTF Herramientas

El Python SDK `ostf-score-edit` acepta la operación desde el descriptor Herramientas y define el rango de un clip del único núcleo especificado.Por favor, consulte las notas y guarde MIDI, las notas de entrada a clips vacíos, mueva y elimine las notas seleccionadas, y cambie el canal de curva CC/PC/pitch existente / funcionalidad post-touch polífónica.

Esta es una propuesta editorial para regresar de la Herramienta.Los sitios coinciden con el ID de selección, la fuente Tick y las placas de puntuación y guardan las sugerencias confirmadas.El host también gestiona Deshacer para volver al original guardado.Python Preview está disponible.

[Operación ID, formato JSON, procedimiento de confirmación de operación](../examples/sdk/tools-editing/README.md#piano-roll-tools)
