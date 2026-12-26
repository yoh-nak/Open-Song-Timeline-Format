<a id="coreのテンポ拍子マップ"></a>
# Core tempo y spur mapa

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TEMPO_METER_MAP.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TEMPO_METER_MAP.ja.md) [![Español](../../../images/nav/lang-es.svg)](TEMPO_METER_MAP.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TEMPO_METER_MAP.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/TEMPO_METER_MAP.ja.md)


Para mostrar tempolanes y marcadores depur que se incluyen en el centro de la canción en DAW, el Python SDK `read_core_tempo_meter_map` uso.Core 5.4.0 y 6.0.0 `timeline.tempoChanges[]` y `timeline.meterChanges[]` Usted puede obtener la puntuación original con el Tick Fuente.En OSTFP, Verificado `project.score.original.copy_bytes()` Entra.

| GET INFORMATION | Cómo utilizar |
|---|---|
| `ppq` | Número de muelles por nota trimestral |
| `tempos` | Cada uno `source_tick` Efectivo desde el tempo de estadio.BPM regresa con el número predeterminado de valores decimal JSON |
| `meters` | Comience la garrapata, numerador y denominador del medidor. El especificado `beat_groups` es un grupo que une el volumen del minus. |
| `duration_ticks`、`bar_origin` | El punto de partida de la longitud salvada y el número decimal.Si omitido `None` |

Por ejemplo, puede cambiar el tempo de 120 a 90.125 BPM en Tick 480 y cambiar el ritmo de 4/4 a 5/8 (2+3) en Tick 1920.El punto de tempo y el punto de escape se pueden colocar en otro momento.El aplauso y el grupo se utilizan para la escala de visualización y no afecta la conversión de cuadernos Tick o marco de audio.

```mermaid
flowchart LR
    A["CoreのSource Tick"] --> B["テンポ点"]
    A --> C["拍子点と拍のグループ"]
    B --> D["各テンポ区間を積分して音声フレームへ"]
    C --> E["拍子・アクセントの表示"]
```

Comprueba que ambos mapas comienzan en la casilla 0 y cada uno tiene posiciones estrictamente crecientes. Rechazar entrada ambigua.

Para convertir los marcos Fuente Tick y audio, utilice el mismo tempo de fase `read_core_source_frame_positions` y `read_core_source_tick_positions` se puede utilizar.Después de repetir, la posición del rendimiento será solucionada por separado por el Plan de Desempeño.

El alcance estable abarca la lectura de mapas básicos guardados. Las ediciones arbitrarias y el manejo completo del cambio MusicXML o SMF requieren verificación separada.

```sh
python -B examples/sdk/check_core_tempo_meter_map.py sdk/python/src
```

[Referencia de API pública](API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [Función Diferentes características](../../../../sdk/features/maturity.es.md#scope-core-tempo-meter-map) · [Código de reproducción](../../../../examples/sdk/check_core_tempo_meter_map.py)
