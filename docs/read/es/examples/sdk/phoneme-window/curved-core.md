# --curved-vowel-core · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/curved-core.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/curved-core.md) [![Español](../../../../../images/nav/lang-es.svg)](curved-core.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/curved-core.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/curved-core.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_curved_core.py) · [--keep-vowel-attack](curved-attack.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--curved-vowel-level](curved-vowels.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_curved_core.py build/curved-core-demo
```

`continuous.py --glottal --vowel-blend --short-vowels --vowel-level --tuned-vowel-level --curved-vowel-level --curved-vowel-core`

Windows x64 · CPython 3.12.14 · 48000 Hz · mono s16le
`phrase.ostf` · いえおあい · 125 → 60 BPM · [23040, 44192)
`dry-matched.wav` → `wet-matched.wav` · RMS 2200

`color.json` · a→i, i→e, e→o, o→ɯ, ɯ→a · MIDI 60/69/76 · ±50 cents

| ms | n | median distance · dry | median distance · wet |
|---:|---:|---:|---:|
| 20 | 30 | 0.3443 | 0.0725 |
| 32 | 30 | 0.3264 | 0.0366 |
| 48 | 30 | 0.0405 | 0.0220 |

## en

Add --curved-vowel-core to --curved-vowel-level for adjacent different vowels in separate lyric units. The additional resonators sustain the first vowel toward its center while the original transition continues. The mix fades out before the final 6 ms. Strength rises from 12 to 20 ms and falls from 36 to 60 ms. Use a separate curvedvowelcore cache.

The control repeats the first vowel at the same pitch trajectory. Measure the middle half of the gate up to 16 ms. Distance is half the sum of absolute differences between normalized power shares of harmonics 1–6. Smaller means closer to that control. In all 90 pairs the distance decreased, the next vowel and resumed PCM were identical, and the change in the RMS contrast across the boundary (6 ms each side) was below 0.09 dB. Whole outgoing vowel RMS changed by up to 1.03 dB. Both stems and mix matched full synthesis. No listening, intelligibility, DAW or realtime test.

## ja

歌詞単位が異なる母音が連続するとき、--curved-vowel-level に --curved-vowel-core を追加します。元の音色移行と並行して直前の母音の共鳴を中央付近まで保ち、最後の6 msに入る前に追加分を消します。効果は12〜20 msで増え、36〜60 msで減ります。curvedvowelcore のキャッシュを分けます。

同じ音程変化で最初の母音を繰り返した波形を基準に、各音の中央半分（最大16 ms）を測定しました。第1〜6倍音の合計に占める各倍音のパワー比について、基準との差の絶対値を合計して半分にした値が表の距離です。90件すべてで距離が縮まり、次の母音と途中再開の波形は一致しました。境界前後各6 msの音量差の変化は0.09 dB未満、直前の母音全体のRMS変化は最大1.03 dB以内です。両声部とミックスは全体合成と一致しました。試聴、聞き取りやすさ、実DAW、実時間処理は未検証です。

## es

Añada --curved-vowel-core a --curved-vowel-level para vocales distintas contiguas en unidades separadas. Unos resonadores adicionales conservan la primera vocal hasta cerca del centro mientras continúa la transición original. La mezcla adicional desaparece antes de los últimos 6 ms. Aumenta entre 12 y 20 ms y disminuye entre 36 y 60 ms. Separe la caché curvedvowelcore.

El control repite la primera vocal con la misma curva de tono. Se mide la mitad central hasta 16 ms. La distancia es la mitad de la suma de diferencias absolutas entre proporciones de potencia de los seis primeros armónicos. Disminuyó en los 90 casos. La vocal siguiente y el PCM reanudado coincidieron. El contraste RMS entre 6 ms a cada lado cambió menos de 0,09 dB. El RMS de la vocal completa cambió como máximo 1,03 dB. Ambas voces y la mezcla coincidieron con la síntesis completa. Sin pruebas de escucha, inteligibilidad, DAW ni tiempo real.

## zh

相邻不同歌词单元的元音可在 --curved-vowel-level 基础上启用 --curved-vowel-core。额外的共鸣处理将前一元音保持到中部附近，原有过渡继续进行，在最后6毫秒前淡出附加部分。处理强度在12至20毫秒间增加，在36至60毫秒间减小。单独保存 curvedvowelcore 缓存。

参考音以相同音高曲线重复首个元音。测量音符中间一半，最长16毫秒。距离为前六次谐波各自的功率占比与参考值之差的绝对值之和的一半。90例距离均减小，后一元音和恢复后的PCM均一致。边界两侧各6毫秒的RMS对比变化小于0.09分贝，整个前一元音的RMS变化不超过1.03分贝。两声部和混音均与全量合成一致。未验证听感、清晰度、实际DAW或实时处理。
