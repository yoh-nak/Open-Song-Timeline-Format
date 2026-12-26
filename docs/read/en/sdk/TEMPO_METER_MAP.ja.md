<a id="coreのテンポ拍子マップ"></a>
# Core tempo and spur map

[![English](../../../images/nav/lang-en.svg)](TEMPO_METER_MAP.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TEMPO_METER_MAP.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TEMPO_METER_MAP.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TEMPO_METER_MAP.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/TEMPO_METER_MAP.ja.md)


To display tempo lanes and meter markers that are included in the middle of the song in DAW, the Python SDK `read_core_tempo_meter_map` use.Core 5.4.0 and 6.0.0 `timeline.tempoChanges[]` and `timeline.meterChanges[]` You can get the original score with Source Tick.In OSTFP, Verified `project.score.original.copy_bytes()` Enter.

| GET INFORMATION | How to use |
|---|---|
| `ppq` | Number of Ticks per Quarter note |
| `tempos` | Each `source_tick` Effective from stage tempo.BPM returns with the default number of decimal JSON values |
| `meters` | Start tick, numerator and denominator of the meter. The specified `beat_groups` is a group that unites the volume of the minus. |
| `duration_ticks`、`bar_origin` | The starting point of the saved length and the decimal number.If omitted `None` |

For example, you can change the tempo from 120 to 90.125 BPM in Tick 480 and change the beat from 4/4 to 5/8 (2+3) in Tick 1920.The tempo point and spur point can be placed at another time.The applause and the group are used for the display scale and does not affect the notebook Tick or audio frame conversion.

```mermaid
flowchart LR
    A["CoreのSource Tick"] --> B["テンポ点"]
    A --> C["拍子点と拍のグループ"]
    B --> D["各テンポ区間を積分して音声フレームへ"]
    C --> E["拍子・アクセントの表示"]
```

Check that both maps start at tick 0 and each has strictly increasing positions. Reject ambiguous input.

To convert Source Tick and audio frames, use the same stage tempo `read_core_source_frame_positions` and `read_core_source_tick_positions` can be used.After repeating, the position of the performance will be solved by the Performance Plan separately.

The stable scope covers reading saved Core maps. Arbitrary edits and complete MusicXML or SMF change handling require separate verification.

```sh
python -B examples/sdk/check_core_tempo_meter_map.py sdk/python/src
```

[Public API Reference](API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [Function Different Matures](../../../../sdk/features/maturity.md#scope-core-tempo-meter-map) · [Reproduction code](../../../../examples/sdk/check_core_tempo_meter_map.py)
