<a id="再生停止ループのフレーム制御"></a>
# 播放、停止和循环的帧控制

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TRANSPORT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TRANSPORT.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TRANSPORT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](TRANSPORT.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/TRANSPORT.ja.md)


DAW,OSTF工具和离线处理可以选用同一回放部分. `plan_transport_block` 返回下一个块的间隔以及由此产生的位置。 音频主机和无头脚本使用相同的API.

```mermaid
flowchart LR
  A["保存された反復・ジャンプ"] --> B["Performance Planで演奏順を解決"]
  B --> C["ホストがサンプルレートを決めて再生フレームへ変換"]
  C --> D["SDKが再生位置とループ区間から読み出し区間を計算"]
  D --> E["ホストが音源・DSP・音声出力を駆動"]
```

| 操作 | 指定和生成 SDK |
|---|---|
| 重放/ 重新开始 | 联系我们 `playing=True` 联系人 UsReturn 值 `spans` ▁按顺序读取 |
| 关闭 | `playing=False` 保持位置, 并返回所有块作为静态 |
| 查找( E) | ▁主机指定播放框 `position_frame` 实收 |
| 循环 | ▁没有结束打开开始 `(start, end)` 联系UsOn一旦到达终点,就回到起点,并按需要分出多少个间隔. |
| 歌词结束 | ▁为了让其他的声音,`playing=False` 我将返回。 |

`spans` 要点是 `(開始フレーム, フレーム数)` . 将前面的间隔长度对齐,以便在块内定位输出。 ▁当回路结束于块边界时,下个位置会被包裹到回路开始.

3至7个帧, 循环范围,▁例如 `[4, 8)` ▁如果您读取了相框3到5个相框和相框4到2个相框,则下一个位置是6个相框.

```python
from ostf_sdk.core import plan_transport_block

block = plan_transport_block(3, 20, 7, playing=True, loop=(4, 8), max_spans=4)
assert block.spans == ((3, 5), (4, 2))
assert (block.next_frame, block.silence_frames, block.playing) == (6, 0, True)
```

▁此 API 处理迭代部署的播放帧 。▁要解决保存的迭代和跳出 `inspect_score_performance_plan_route`▁要获得与 OSTFP 播放框相对应的分数位置 `inspect_plan_source_ticks` . ▁主机选择了节奏和样本速率,输出音频并恢复了音符和DSP状态. 停止并寻找事件,召回使用和外部 DAW 同步需要单独的验证.

▁在寄存器根处 `python -B examples/sdk/check_transport_block.py sdk/python/src` 执行时,▁它匹配一个框架逐一推进的预期模式。▁您可以检查结果是否相同,▁即使您更改了块分割 。

[火焰参考](API_REFERENCE.md#plan-a-playback-frame-block) · [四种语言的特性成熟度](../../../../sdk/features/maturity.zh.md#scope-transport-frame-control) · [复制代码](../../../../examples/sdk/check_transport_block.py)
