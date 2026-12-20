# Offline singing 0.2 · ひゃ ひゅ ひょ · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/opening.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/opening.md) [![Español](../../../../../images/nav/lang-es.svg)](opening.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/opening.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/opening.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Test](../../../../../../examples/sdk/offline-singing/check_opening.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [ひ](palatal-h.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_opening.py opening-demo
```

```text
opening.ostf   48 kHz    ç a    ç u    ç o    |   ç a    ç u    ç o
vowel (ms)               200    200    200    |    90     90     90
A (ms)                    56     56     56    |    45     45     45
B (ms)                    36     36     36    |    30     30     30
```

| 2 × 6 | A · --glottal --palatal-h | B · + --palatal-opening |
|---|---:|---:|
| Mean harmonic distance | 0.03814 | 0.00107 |
| Mean dip (dB) | 0.64 | 0.49 |
| extended · ひょ 200 ms (dB) | 0.00 | 2.46 |
| compact-wide · ひゃ 200 ms (dB) | 1.03 | 2.26 |

<a id="ja"></a>
## 日本語

opening-ab.wav は全長の実効値をそろえた主旋律で、A、B の順です。after/mix.wav では二声を確認できます。図の A、B は「い」の響きから母音へ移る時間です。B は ç の終わりまで「い」の響きを保ち、母音に入ってから一度だけ開きます。ひゅの母音には u を指定しています。

母音の20–40 msと60–80 msで第1～12倍音の振幅のコサイン距離を測りました。小さいほど早く後半の音色に近づきます。音量の谷は母音の10 ms前から40 ms後まで、両端の静かな方を基準に5 ms窓で測定しました。表の最後の2例は悪化しました。音程誤差は0.23 Hz未満で、母音からの再開と音程編集後の差分ミックスは全合成に一致しました。未試聴です。設定は kʲ、ɕ、t͡ɕ の開きも短くしますが、今回の比較は ç だけです。

<a id="en"></a>
## English

opening-ab.wav plays the full-length RMS-matched lead A then B. Hear both voices in after/mix.wav. The diagram gives the transition time from i to each nucleus. B holds the front resonance through ç and opens once during the vowel. ひゅ uses u.

Cosine distance compares magnitudes of harmonics 1–12 at 20–40 and 60–80 ms into the vowel. Smaller means earlier spectral convergence. Dip uses 5 ms windows from −10 to +40 ms relative to the quieter endpoint. The last two cases worsened. Pitch error stayed below 0.23 Hz. Vowel resumes and a partial pitch edit matched full renders. Listening remains open. The option also shortens openings after kʲ, ɕ and t͡ɕ. Only ç was compared here.

<a id="es"></a>
## Español

opening-ab.wav reproduce la melodía A y B con RMS igualado sobre cada versión completa. after/mix.wav contiene ambas voces. El diagrama indica la duración de la transición desde i. B mantiene esa resonancia durante ç y abre una sola vez en la vocal. Para ひゅ se usa u.

La distancia coseno compara las amplitudes de los armónicos 1–12 entre 20–40 y 60–80 ms de la vocal. Un valor menor indica convergencia más temprana. La caída se mide en ventanas de 5 ms entre −10 y +40 ms respecto al extremo más suave. Empeoraron los dos últimos casos. El error de tono fue inferior a 0,23 Hz. La reanudación en la vocal y la edición parcial de tono coincidieron con la síntesis completa. Falta la escucha. La opción también acorta la apertura tras kʲ, ɕ y t͡ɕ. Solo se comparó ç.

<a id="zh"></a>
## 简体中文

opening-ab.wav 依次播放按全长匹配均方根电平的主旋律 A 和 B。after/mix.wav 包含两个声部。图中 A、B 表示从 i 过渡到目标元音的时长。B 在 ç 结束前保持 i 的共鸣，进入元音后只打开一次。ひゅ 使用 u。

比较元音开始后 20–40 和 60–80 毫秒的第 1–12 次谐波幅度，以余弦距离衡量音色差异。越小表示越早接近后段音色。音量下陷以两端中较轻的一端为基准，在 −10 至 +40 毫秒间使用 5 毫秒窗口测量。表中最后两例下陷加深。音高误差小于 0.23 Hz。从元音恢复合成及局部音高编辑的结果与完整合成一致。尚未试听。该选项也缩短 kʲ、ɕ 和 t͡ɕ 后的过渡，本次只比较了 ç。
