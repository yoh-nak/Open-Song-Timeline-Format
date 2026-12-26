<a id="coreのテンポ拍子マップ"></a>
# 核心节奏和刺激地图

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TEMPO_METER_MAP.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TEMPO_METER_MAP.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TEMPO_METER_MAP.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](TEMPO_METER_MAP.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/TEMPO_METER_MAP.ja.md)


显示包含在 DAW 歌曲中间的节奏和刺激标记, Python SDK `read_core_tempo_meter_map` 5.4.0和6.0.0) (单位:千美元) `timeline.tempoChanges[]` 和 `timeline.meterChanges[]` ▁您可以在 OSTFP, 校验中获得原始分数 `project.score.original.copy_bytes()` 进来。

| GET INFORMATION | 如何使用 |
|---|---|
| `ppq` | ▁每季票数 |
| `tempos` | 每一个 `source_tick` ▁从阶段节奏生效. BPM 返回时的默认小数 JSON 值 |
| `meters` | 开始勾选,计数器和计分母. 指定的 `beat_groups` 是一个组合,将负数的音量合并。 |
| `duration_ticks`、`bar_origin` | 保存长度和小数的起点。▁如果省略 `None` |

▁例如,可以在Tick 480中将节奏从120个改为90.125个BPM,并在Tick 1920中将节拍从4/4个改为5/8个(2+3). 节奏点和刺激点可以放在另一个时间. 掌声和组合用于显示尺度,不影响笔记本的Tick或音频帧转换.

```mermaid
flowchart LR
    A["CoreのSource Tick"] --> B["テンポ点"]
    A --> C["拍子点と拍のグループ"]
    B --> D["各テンポ区間を積分して音声フレームへ"]
    C --> E["拍子・アクセントの表示"]
```

▁请检查access-date=中的日期值 (帮助)▁两张地图从勾选0开始,每张地图都有严格增加的位置. 拒绝模棱两可的输入。

▁要转换出源勾和音频帧,请使用相同的相位节奏 `read_core_source_frame_positions` 和 `read_core_source_tick_positions` 。重复后,业绩计划将单独解决业绩问题。

稳定范围覆盖了读取已保存的核心地图. 任意编辑和完整的MusicXML或SMF更改处理需要单独的校验.

```sh
python -B examples/sdk/check_core_tempo_meter_map.py sdk/python/src
```

[公共 API 参考](API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [函数 :](../../../../sdk/features/maturity.zh.md#scope-core-tempo-meter-map) · [复制代码](../../../../examples/sdk/check_core_tempo_meter_map.py)
