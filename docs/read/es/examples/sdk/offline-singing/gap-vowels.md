# /a i ɯ e o u/ → 25 ms → /sa/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/gap-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/gap-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](gap-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/gap-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/gap-vowels.md)

[Español](#es)


[/ma na a/](gap-contexts.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_gap_vowels.py) · [25 ms](../phoneme-window/short-rest.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/offline-singing/check_gap_vowels.py build/gap-vowels48-ab
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · 48 kHz mono · MIDI 48, 55, 60, 67, 74 · 120 BPM

| Δ max−min (dB) | extended | compact-wide |
|---|---:|---:|
| 40 ms | 0.666 → 0.416 | 0.506 → 0.390 |
| 20 ms | 1.691 → 1.082 | 1.616 → 0.973 |
| 10 ms | 4.144 → 1.165 | 4.016 → 1.029 |
| 5 ms | 8.139 → 5.552 | 9.026 → 6.585 |

## en

For short rests, add --gap-vowel-balance to --brief-gap-release. The engine measures the last 10 ms against the preceding 60–20 ms of the same vowel. A smooth adjustment of at most ±1.5 dB over the final 20 ms targets −8.75 dB with a ±0.35 dB dead band. This experimental target uses the first profile’s measured median. Correction fades out for gaps approaching 40 ms or vowels approaching 60 ms. The option changes engine identity. Omitting it preserves the existing path.

The table compares the range of relative RMS levels across 30 cases per profile. All 1200 gap samples and the preceding sample were zero. The test writes scores, measurements and RMS-matched G3 WAVs. Only the illustrated vowel-to-/s/ pattern was measured. Listening, DAWs and real-time operation remain untested.

## ja

短い休符で --brief-gap-release に --gap-vowel-balance を追加します。母音の終端60〜20 ms前を基準に末尾10 msの実効値を測り、最後の20 msだけ最大±1.5 dBで滑らかに補正します。最初の音色で測った中央値を参考に目標を−8.75 dBとし、±0.35 dB以内は補正しません。休符が40 msに近づく場合や母音が60 msまで短くなる場合は補正を弱めます。有効時はエンジンIDが変わります。省略時は従来の処理を維持します。

表は音色ごとに30条件で測った相対実効値の最大差です。全例で休符の1200サンプルと直前の1サンプルはゼロでした。スコア、測定値、実効値を揃えたG3のWAVを出力します。実測は表記した母音から /s/ に続く例に限定し、試聴、実DAW、リアルタイム動作は未検証です。

## es

Añada --gap-vowel-balance a --brief-gap-release. El motor compara los últimos 10 ms con el tramo de 60 a 20 ms antes del final de la vocal. Ajusta hasta ±1,5 dB en los últimos 20 ms. La meta experimental de −8,75 dB se basa en la mediana del primer perfil, con una tolerancia de ±0,35 dB. La corrección disminuye al acercarse a pausas de 40 ms o vocales de 60 ms. La opción cambia la identidad del motor y se omite por defecto.

La tabla muestra el rango de RMS relativo en 30 casos por perfil. Las 1200 muestras de pausa y la anterior fueron cero. Se generan partituras, mediciones y WAV en sol3 con RMS igualado. Solo se midieron las vocales indicadas antes de /s/. Sin escucha, DAW ni tiempo real.

## zh

在 --brief-gap-release 基础上添加 --gap-vowel-balance。引擎以元音结束前 60 至 20 ms 的区间为基准，测量末尾 10 ms 的 RMS，仅在最后 20 ms 内平滑调整，最大 ±1.5 dB。实验目标 −8.75 dB 参考首个音色的实测中位数，偏差在 ±0.35 dB 内时不调整。休止时长接近 40 ms 或元音缩短至 60 ms 时减弱补偿。启用时引擎 ID 改变，默认保留原处理。

表中为每个音色 30 种条件下相对 RMS 的极差。休止的 1200 个采样及前一个采样均为零。输出乐曲、测量值和 RMS 匹配的 G3 WAV。仅测量所示元音接 /s/ 的情形，未验证听感、实际 DAW 或实时运行。
