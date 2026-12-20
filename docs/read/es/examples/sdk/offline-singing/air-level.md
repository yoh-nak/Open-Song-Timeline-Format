# Offline singing 0.2 · --glottal --quick-voicing --air-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/air-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/air-level.md) [![Español](../../../../../images/nav/lang-es.svg)](air-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/air-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/air-level.md)

[Español](#es)


[母音の出だし / Vowel onset / Ataque vocálico / 元音起音](settle-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_air_level.py) · [Periodicity](quick-voicing.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かくすかげ」の「く」と2回目の「か」を聴き比べます。A は --quick-voicing で母音に残る息を短くし、B はさらに --air-level で冒頭を最大3 dB抑えます。短縮した息の割合で補正量を決め、最長20 msで元の音量に戻します。比較区間の実効値をそろえて A B A B の順に再生します。

表は補正前後の合成直後の冒頭10 msの実効値と、周期性の目安を満たす最初の窓の開始位置です。0 はどちらの処理も使わない場合です。この例の「す」と子音の波形は不変でした。聴感上の自然さと聞き取りは未評価です。

<a id="en"></a>
## English

Compare く and the second か in かくすかげ. A uses --quick-voicing to shorten residual air. B adds --air-level to attenuate the onset by up to 3 dB in proportion to the shortening, returning to unity within 20 ms. Excerpts are RMS matched and play A B A B.

The table uses raw first 10 ms RMS and the first window start meeting the periodicity criterion. Column 0 has both options off. Consonants and す stayed sample-identical between A and B in this example. Naturalness and intelligibility remain unrated.

<a id="es"></a>
## Español

Compare く y la segunda か de かくすかげ. A usa --quick-voicing para acortar el aire residual. B añade --air-level para atenuar el inicio hasta 3 dB en proporción al acortamiento. El nivel original se recupera en 20 ms como máximo. Los fragmentos tienen el mismo nivel eficaz y se reproducen en orden A B A B.

La tabla indica el nivel eficaz original de los primeros 10 ms y el inicio de la primera ventana que cumple el criterio de periodicidad. La columna 0 corresponde a ambas opciones desactivadas. Las consonantes y す permanecieron idénticas entre A y B. Falta evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

请比较「かくすかげ」中的「く」和第二个「か」。A 使用 --quick-voicing 缩短残留气声。B 还启用 --air-level，根据缩短的比例将起音最多衰减 3 dB，并在 20 ms 内恢复原电平。片段已匹配有效值，按 A B A B 播放。

表中列出原始波形前 10 ms 的有效值，以及首个符合周期性条件的窗口起点。0 表示两项均关闭。本例中 A 和 B 的辅音及「す」波形逐采样一致。尚未进行自然度和听辨评估。

```text
shadow.ostf · 48 kHz · 41.67 ms
                         RMS s16le           window ms       A → B
                         0     A     B        0  A  B
extended      く       3249  5395  3921       5  2  2        -2.77 dB
extended      か       4988  6976  5064       4  3  3        -2.78 dB
compact-wide  く       3809  6184  4508       3  1  1        -2.75 dB
compact-wide  か       4350  6135  4459       4  3  3        -2.77 dB

extended-ab.wav       A B A B     extended/mix.wav
compact-wide-ab.wav   A B A B     compact-wide/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_air_level.py air-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_air_level.py air-output
```
