# /ɑ/ → 25 ms → /s/ · 120 → 60 BPM

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/short-rest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/short-rest.md) [![Español](../../../../../images/nav/lang-es.svg)](short-rest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/short-rest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/short-rest.md)

[Español](#es)


[6 × 5 × 2](../offline-singing/gap-vowels.md) · [−5.969 → −6.058 dB](../offline-singing/gap-bends.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [v3](releases.md) · [Python](../../../../../../examples/sdk/phoneme-window/boundaries.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_rest.py) · [CLI](../../../../../../examples/sdk/phoneme-window/voice_policies.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_short_rest.py build/phoneme-short-rest48-ab
cd build/phoneme-short-rest48-ab
$env:PYTHONPATH = "../../sdk/python/src"
python -X utf8 ../../examples/sdk/phoneme-window/voice_policies.py base.ostf edits.json selection.json out --boundaries moves.json
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · 48 kHz · PPQ 960

| lead | tick | frame |
|---|---:|---:|
| /ɑ/ end | 2760 → 2720 | 68000 |
| 120 → 60 BPM | 2736 | 68400 |
| /s/ start | 2800 → 2752 | 69200 |
| /a/ start | 2880 | 75600 |

## en

In a v3 edit, the pickup may start before the old release if the final positions leave a gap. Both edit orders and reversing the edits passed for eight onset positions. Overlap or closing the gap still raises ValueError. At the tempo change 16 + 16 ticks gave 400 + 800 silent lead frames. On this one score, enabling the existing --short-rest and --brief-gap-release reduced the final run below −6 dB from 20 to 10 ms. We measured 5 ms RMS bins against the same take’s level 150–100 ms before release. Both stems and mix matched fresh renders. No listening or DAW test.

## ja

第3版の編集では、同時に動かす母音の末尾と次の子音の間に空白が残れば、元の母音末尾より前に子音を配置できます。開始位置8通りで編集順を入れ替え、逆編集による復元も確認しました。重なりや空白の消失は ValueError です。テンポ変更前後の各16 tick は、主旋律で400＋800フレームの無音になりました。

同じスコアで既存の --short-rest と --brief-gap-release を併用すると、母音末尾で実効値が−6 dBを下回り続ける時間が20 msから10 msになりました。各テイクの母音末尾150〜100 ms前を基準に5 ms単位で測定しました。両声部とミックスは新規合成と一致しました。試聴と実DAWは未検証です。

## es

La versión 3 permite adelantar el ataque más allá del final anterior si queda una pausa tras ambos cambios. Ocho posiciones admitieron ambos órdenes y la operación inversa. El solapamiento o cierre de la pausa produce ValueError. Los 16 + 16 ticks dieron 400 + 800 muestras de silencio en la voz principal. Con --short-rest y --brief-gap-release el tramo final bajo −6 dB pasó de 20 a 10 ms en este ejemplo. Se midió el RMS cada 5 ms respecto al tramo entre 150 y 100 ms antes del final de cada toma. Voces y mezcla coincidieron con la síntesis completa. Sin escucha ni DAW.

## zh

第 3 版允许将起音移到原结束点之前，条件是两项编辑后仍留有间隙。八种起点均验证了两种顺序和反向恢复。重叠或消除间隙会抛出 ValueError。变速前后各 16 tick 在主声部产生 400＋800 帧静音。此例中启用 --short-rest 与 --brief-gap-release 后，元音末尾连续低于 −6 dB 的时长从 20 ms 降至 10 ms。每 5 ms 测量 RMS，以各自结束前 150 至 100 ms 为基准。各声部与混音均与完整合成一致。未验证听感或实际 DAW。
