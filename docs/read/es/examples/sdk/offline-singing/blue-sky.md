# Offline singing 0.2 · あおいそらへ · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blue-sky.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blue-sky.md) [![Español](../../../../../images/nav/lang-es.svg)](blue-sky.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blue-sky.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blue-sky.md)

[Español](#es)


[「ひろ」の音量 / Tap level / Nivel de la vibrante simple / 闪音音量](tap-level.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score generator and host](../../../../../../examples/sdk/offline-singing/blue_sky.py) · [Test](../../../../../../examples/sdk/offline-singing/check_blue_sky.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Release measurement](release-bridge.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ぱたぱたと、はねをひろげて、あおいそらへ」。主旋律と下声が同じ18音のリズムで歌います。blue_sky.py は発音と IPA を指定したスコア blue-sky.ostf と二声の duet/mix.wav を作ります。check_blue_sky.py は同じスコアで、基本設定と補正を組み合わせた設定の順に、実効値をそろえた duet-ab.wav を作ります。主旋律だけなら before.wav と after.wav を比較します。

冒頭の5音では破裂音から母音までの音量の谷を測定しました。「と」の途中でテンポが変わり、ピッチカーブはその位置で20セント上がります。語尾の「へ」はエと発音し、750 ms保ちます。表のビブラートは最後の母音の一部を測った範囲です。聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Two voices sing the same 18-note rhythm. Run blue_sky.py for blue-sky.ostf with timed IPA and the duet in duet/mix.wav. Run check_blue_sky.py for duet-ab.wav, an RMS-matched comparison of basic and combined settings from that score. Compare before.wav and after.wav for the lead alone.

Mean release dip covers the first five notes. The pitch curve reaches +20 cents at the tempo change inside と. The final へ uses IPA e held for 750 ms. The vibrato range samples part of that vowel. Intelligibility and naturalness remain unrated.

<a id="es"></a>
## Español

Las dos voces comparten un ritmo de 18 notas. blue_sky.py genera blue-sky.ostf con IPA temporizado y la mezcla duet/mix.wav. check_blue_sky.py crea duet-ab.wav para comparar primero los ajustes básicos y luego los combinados con el mismo nivel eficaz. Para la melodía sola, compare before.wav y after.wav.

La caída media de nivel abarca las primeras cinco notas. La curva alcanza +20 cents en el cambio de tempo dentro de と. La última へ se canta como e durante 750 ms. El intervalo de vibrato se midió en parte de esa vocal. Falta evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

两个声部使用相同的 18 音节奏。运行 blue_sky.py 生成带有音素时间的 blue-sky.ostf 和双声部混音 duet/mix.wav。运行 check_blue_sky.py 生成有效值匹配的 duet-ab.wav，先播放基础设置，再播放组合设置。可用 before.wav 和 after.wav 单独对比主旋律。

平均电平下降取自前五个音。唱「と」时速度改变，该位置的音高曲线为 +20 音分。最后的「へ」按 e 发音并持续 750 ms。颤音范围取自该元音的一部分。尚未进行听辨和自然度评价。

```text
48 kHz · mono s16le · 960 PPQ · 31 IPA events × 2
frame     21600       48000   60000    67200     71520    139200   146400    160800   196800    232800
BPM       120 ─────────────────100 ──────────────────────────────────────────80 ────────────────────
          ぱたぱた      と ────── +20¢ ───┘  rest   はねをひろげて  rest    あおいそら         へ ───────┘
PCM       [21600,232800) + 480 tail frames = 211680 frames = 4.410 s

                          mean dip dB     F0 @ 60000     vibrato cents
lead  · extended          2.62 → 1.10      445.10 Hz     -19.45 … +18.36
lower · compact-wide      5.15 → 2.83      297.09 Hz     -20.29 … +18.92
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/blue_sky.py sky-output
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_blue_sky.py sky-comparison
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/blue_sky.py sky-output
python examples/sdk/offline-singing/check_blue_sky.py sky-comparison
```
