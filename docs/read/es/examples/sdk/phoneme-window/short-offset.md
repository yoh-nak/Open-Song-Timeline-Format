# --held-offset-slide · --held-slide-level · heldoffsetfade/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/short-offset.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/short-offset.md) [![Español](../../../../../images/nav/lang-es.svg)](short-offset.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/short-offset.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/short-offset.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_offset.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [72 ms](held-offset-slide.md) · [X-SAMPA](xsampa-host.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_short_offset.py build/short-offset-demo
```

Windows x64 · CPython 3.12.14 · mono s16le · 48 kHz · 125 → 60 BPM
`short.ostf` · す · ス · X-SAMPA M → IPA ɯ · [20160, 44728)
`dry-matched.wav` → `wet-matched.wav` · RMS 2200

| /ɯ/ | gate · frames | Δ cents | RMS dip · dB | estimated Hz · start → middle → end |
|---|---:|---:|---|---|
| ↑ | 4608 | +1350 | 5.37 → 2.48 | 294.51 → 419.80 → 635.96 |
| ↓ | 4600 | −1350 | 5.69 → 2.43 | 639.23 → 444.78 → 296.87 |

## en

With both flags and --glottal --legato, the gain correction fades in over 32–48 ms of actual slide time. The slide takes at most half the outgoing gate. Previously, a tuned 96 ms gate received no correction. Separate the new heldoffsetfade/1 cache from heldoffsetslide/1. The table compares raw PCM with the same glide, without and with level support. Dip is the largest deficit below the line joining the first and last RMS windows (10 ms, 1 ms hop). Nine autocorrelation estimates per slide followed the expected direction. All 36 /i/ and /ɯ/ resumes matched. Both voices and the mix matched a fresh render. No listening, real DAW or realtime test.

## ja

--glottal --legato と表題の両オプションを使うと、実際の音程移行時間が32〜48 msの間で音量補正が徐々に効きます。移行時間は直前の母音区間の半分までです。以前は固定ピッチ補正のある96 msの音符に音量補正が効きませんでした。新しい heldoffsetfade/1 のキャッシュは heldoffsetslide/1 と分けます。表は同じ音程移行で音量補正の有無を比較した結果です。音量を揃える前のPCMから10 ms窓のRMSを1 ms刻みで求め、最初と最後の値を結ぶ線からの最大の落ち込みを測りました。自己相関で各移行の9点を測ると、上昇・下降の方向が保たれました。/i/ と /ɯ/ の途中再開36件が一致し、両声部とミックスも新規合成と一致しました。試聴・実DAW・実時間処理は未検証です。

## es

Con ambas opciones y --glottal --legato, la corrección aumenta gradualmente entre 32 y 48 ms de transición, limitada a la mitad de la vocal saliente. Antes no se corregía una nota afinada de 96 ms. Separe la caché heldoffsetfade/1 de heldoffsetslide/1. La tabla compara la misma transición sin y con ajuste de nivel en PCM sin normalizar. Se midió la caída máxima respecto a la recta entre los niveles RMS extremos (10 ms cada 1 ms). Nueve estimaciones por autocorrelación en cada transición siguieron la dirección prevista. Coincidieron 36 reinicios de /i/ y /ɯ/, ambas voces y la mezcla completa. Sin escucha, DAW real ni tiempo real.

## zh

同时启用标题中的两个选项和 --glottal --legato 后，音量补偿在实际过渡时长32至48毫秒间逐渐增强。过渡最长为前一元音的一半。原先带固定调音点的96毫秒音符没有补偿。请分开保存 heldoffsetfade/1 与 heldoffsetslide/1 缓存。表中比较相同滑音在补偿前后的原始PCM。以10毫秒窗口每毫秒测量RMS，计算相对首尾电平连线的最大下陷。每次滑音的9个自相关估计值均保持预期方向。/i/ 和 /ɯ/ 的36次恢复均一致，两声部及混音与全量合成一致。未验证听感、实际DAW或实时处理。
