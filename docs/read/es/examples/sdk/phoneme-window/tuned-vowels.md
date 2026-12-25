# --tuned-vowel-level · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/tuned-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/tuned-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](tuned-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/tuned-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/tuned-vowels.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_tuned_vowels.py) · [--curved-vowel-level](curved-vowels.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA ↔ X-SAMPA](timed-notation.md) · [WAV](xsampa-host.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_tuned_vowels.py build/tuned-vowels-demo
```

`continuous.py --glottal --vowel-blend --short-vowels --vowel-level --tuned-vowel-level`

Windows x64 · CPython 3.12.14 · 48000 Hz mono s16le · 125 → 60 BPM
`vowels.ostf` · いえおあい · MIDI 76 +25 cents · [23040, 50464)
`dry-matched.wav` → `wet-matched.wav` · RMS 2200

| IPA | frame | max deviation · dB |
|---|---:|---:|
| i → e | 26112 | 1.15 → 0.73 |
| e → o | 29184 | 0.65 → 0.47 |
| o → a | 32384 | 1.75 → 0.93 |
| a → i | 35584 | 1.73 → 1.03 |

## en

Use this option with --vowel-level for adjacent different vowels when at least one note has a single onset tuning point and neither has a delayed or moving curve. Keep the tunedvowellevel cache separate. The table measures raw PCM over the last 30 ms before each gate. We compare 10 ms RMS windows every millisecond against the straight line connecting their endpoint dB levels. The correction attenuates local peaks only. Across 162 transitions at 48, 64 and 96 ms, 68 improved and 94 were unchanged. The largest change in relative power among the first six harmonics was 0.27 percentage points or less. All 54 resumes matched. Ten events including e and o round-tripped, and fresh IPA stems and mix matched X-SAMPA. Synthetic profiles only. No listening, DAW or realtime test.

## ja

隣り合う異なる母音で、片方以上の音符に先頭の補正点が1つあり、遅れて始まる補正や動くカーブがない場合に --vowel-level と併用します。tunedvowellevel のキャッシュを分けます。表は音量調整前のPCMで各境界の手前30 msを測定した結果です。10 ms窓のRMSを1 ms刻みで求め、両端の音量をdBで結ぶ直線からの最大偏差を比較しました。局所的な山だけを抑えます。48・64・96 msの計162か所で68か所の偏差が減り、94か所は変わりませんでした。第1〜6倍音の合計に占める各倍音のパワー比の変化は最大0.27ポイント以内でした。途中再開54件が一致し、e と o を含む10イベントの往復変換と、IPAとX-SAMPAでの両声部・ミックスの一致を確認しました。合成例のみで試聴、実DAW、実時間処理は未検証です。

## es

Combine esta opción con --vowel-level para vocales distintas contiguas si al menos una nota tiene un punto de afinación inicial y ninguna tiene una curva tardía o variable. Separe la caché tunedvowellevel. Sobre los 30 ms previos a cada unión medimos el PCM original en ventanas RMS de 10 ms cada milisegundo. Se compara la desviación máxima respecto a la recta entre los niveles extremos en dB. Solo se atenúan picos locales. En 162 uniones de 48, 64 y 96 ms mejoraron 68 y 94 quedaron iguales. La potencia relativa de cada uno de los seis primeros armónicos cambió como máximo 0,27 puntos porcentuales. Coincidieron los 54 reinicios. Diez eventos con e y o completaron la ida y vuelta, con voces y mezcla idénticas en IPA y X-SAMPA. Solo síntesis de ejemplo, sin escucha, DAW ni tiempo real.

## zh

与 --vowel-level 一起使用，适用于相邻不同元音，至少一个音符仅在起点有一个调音点，且两者均无延迟或变化曲线。单独保存 tunedvowellevel 缓存。表中在每个边界前30毫秒内以10毫秒窗口每毫秒测量原始PCM的RMS，比较相对两端分贝连线的最大偏差。只衰减局部峰值。在48、64、96毫秒的162处连接中，68处偏差减小，94处不变。前六次谐波各自的功率占比变化最大不超过0.27个百分点。54次恢复结果一致。包含 e 和 o 的10个事件往返转换成功，IPA与X-SAMPA的两个声部和混音均一致。仅测合成示例，未验证听感、实际DAW或实时处理。
