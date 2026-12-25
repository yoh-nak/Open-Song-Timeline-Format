# /o e ɯ/ → /ma na a/ · 48 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/gap-contexts.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/gap-contexts.md) [![Español](../../../../../images/nav/lang-es.svg)](gap-contexts.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/gap-contexts.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/gap-contexts.md)

[Español](#es)


[+100 → 0 cents](gap-bends.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/offline-singing/check_gap_contexts.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [/sa/](gap-vowels.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/offline-singing/check_gap_contexts.py build/gap-contexts48-v2
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · extended · 120 BPM · PPQ 960

| tick | frame | ms |
|---:|---:|---:|
| 12 | 300 | 6.25 |
| 48 | 1200 | 25 |
| 68 | 1700 | 35.42 |
| 77 | 1925 | 40.10 |
| 96 | 2400 | 50 |

25 ms · Δ max−min (dB) · 10 ms RMS · /o/ MIDI 55, /e/ MIDI 60, /ɯ/ MIDI 67

| next | off | on |
|---|---:|---:|
| /ma/ | 3.56 | 0.72 |
| /na/ | 3.56 | 0.72 |
| /a/ | 4.13 | 1.20 |
| /a/ · −8 ticks | 3.84 | 1.20 |

## en

With --gap-vowel-balance, an early vowel release before another vowel now follows the same short-gap envelope when the notes do not overlap. The gain correction remains capped at ±1.5 dB. Changing the release envelope can produce a larger total change. The new engine ID contains gapbalance2. Rebuild cached renders for this option.

The table uses rounded levels relative to 60–20 ms before release. Across 60 cases the gap stayed silent and changes were confined to the preceding 20 ms. Both direct-vowel WAVs matched when only the notated end moved by eight ticks. No change at gaps of 40 ms or longer in this sample. Listening, DAWs and real-time use remain untested.

## ja

--gap-vowel-balance を使うと、ノートが重ならず次が母音の場合、発音をノートより早く終えても同じ短い休符用の減衰処理が働きます。音量補正は最大±1.5 dBです。減衰時間も変わるため、両方を合わせた差はこれを超えることがあります。エンジンIDに gapbalance2 が入ります。この設定のキャッシュは再生成してください。

表は母音末尾60〜20 ms前を基準に、丸めた相対実効値の最大差を比較しています。60条件で休符は無音のまま、変化は直前20 ms以内でした。次が母音のとき、ノートの終了だけを8 tickずらした2つのWAVも補正時に一致しました。今回の40 ms以上の例で補正の有無による変化はありません。試聴、実DAW、リアルタイム動作は未検証です。

## es

Con --gap-vowel-balance, una vocal que termina antes del final de la nota recibe la misma envolvente ante otra vocal si las notas no se superponen. El ajuste de ganancia se limita a ±1,5 dB. El cambio total puede ser mayor al variar también la duración del decaimiento. El identificador incluye gapbalance2. Regenere la caché de esta opción.

La tabla usa niveles relativos redondeados respecto al tramo de 60 a 20 ms antes del final. En 60 casos se mantuvo el silencio y solo cambiaron los 20 ms previos. Los WAV ante vocal coincidieron al mover solo el final de la nota ocho ticks. Sin cambios en las pausas probadas de 40 ms o más. Sin escucha, DAW ni tiempo real.

## zh

启用 --gap-vowel-balance 后，若音符不重叠且下一音为元音，提前结束的元音也使用相同的短休止衰减包络。增益修正上限为 ±1.5 dB，衰减时间变化可能使总差值更大。引擎 ID 包含 gapbalance2，请重新生成此选项的缓存。

表中极差按相对于元音结束前 60 至 20 ms 区间的已舍入电平计算。60 种条件均保持休止静音，变化仅限于之前的 20 ms。后接元音时，仅将音符终点移动 8 tick，启用补偿的 WAV 完全一致。实测 40 ms 以上的休止无变化。未验证听感、实际 DAW 及实时运行。
