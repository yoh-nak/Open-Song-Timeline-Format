<a id="再生停止ループのフレーム制御"></a>
# Frame control for playback, stop, and loop

[![English](../../../images/nav/lang-en.svg)](TRANSPORT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TRANSPORT.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TRANSPORT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TRANSPORT.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/TRANSPORT.ja.md)


DAW, OSTF Tool and offline processing can be selected for the same playback section. `plan_transport_block` returns the intervals for the next block and the resulting position. Audio hosts and headless scripts use the same API.

```mermaid
flowchart LR
  A["保存された反復・ジャンプ"] --> B["Performance Planで演奏順を解決"]
  B --> C["ホストがサンプルレートを決めて再生フレームへ変換"]
  C --> D["SDKが再生位置とループ区間から読み出し区間を計算"]
  D --> E["ホストが音源・DSP・音声出力を駆動"]
```

| Operations | Specifying and Resulting to SDK |
|---|---|
| Replay/Restart | Contact Us `playing=True` Contact UsReturn value `spans` is read sections in order |
| Close | `playing=False` keep the position and return all blocks as silent |
| Seek | Host-specified playback frame `position_frame` Deliver as |
| Loops | No end to open the start `(start, end)` Contact UsOnce you reach the end, go back to the start and split the intervals as many times as you need. |
| End of song | to make the rest sound,`playing=False` I return it. |

`spans` The element is `(開始フレーム, フレーム数)` . Sum the preceding interval lengths to locate output inside the block. When the loop ends at the block boundary, the next position wraps to the loop start.

3 to 7 frames, loop range, for example `[4, 8)` If you read frame 3 to 5 frames and frame 4 to 2 frames, the next position is 6.

```python
from ostf_sdk.core import plan_transport_block

block = plan_transport_block(3, 20, 7, playing=True, loop=(4, 8), max_spans=4)
assert block.spans == ((3, 5), (4, 2))
assert (block.next_frame, block.silence_frames, block.playing) == (6, 0, True)
```

This API handles iteratively deployed playing frames.To solve saved iterations and jumps `inspect_score_performance_plan_route`To get the score position corresponding to the playback frame in OSTFP `inspect_plan_source_ticks` . The host chooses tempo and sample rate, outputs audio and restores sounding notes and DSP state. Stop and seek events, callback use and external DAW sync require separate verification.

At the repository root `python -B examples/sdk/check_transport_block.py sdk/python/src` When executed, it matches the expected model that progresses one frame by one.You can check if the result is the same even if you change the block split.

[The API Reference](API_REFERENCE.md#plan-a-playback-frame-block) · [Feature maturity in four languages](../../../../sdk/features/maturity.md#scope-transport-frame-control) · [Reproduction code](../../../../examples/sdk/check_transport_block.py)
