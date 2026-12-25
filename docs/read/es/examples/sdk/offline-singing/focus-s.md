# offline-singing/0.2 · focus_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/focus-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/focus-s.md) [![Español](../../../../../images/nav/lang-es.svg)](focus-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/focus-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/focus-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/focus_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_focus_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/dynamics_s.py" levels
python -B -X utf8 "$d/focus_s.py" levels smooth
python -B -X utf8 "$d/check_focus_s.py" levels smooth
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
smooth/{24,80}/{original,reverse}/ · local.wav → focus.wav · RMS 2048
smooth/{original,reverse}-levels.wav · 24 @ 0 s · 80 @ 3.885 s
frame     136800                      140400   141300
lead      | o --------------------------------------|
lower   o | fade 24 ms / −6 dB / 24 ms | s      | o ...
WAV       2.250                       2.325    2.34375 s

Δ RMS dB (80 vs 24)  35–45 ms from onset, before monitor gain
                     lead /so/          lower /so/
original             1.989 → 4.141      7.000 → 7.000
reverse              1.042 → 2.578      7.000 → 7.000
~~~

## ja

[音量に応じた調整](weighted-s.md#ja)

[強弱比較](dynamics-s.md#ja)の出力を使う任意の処理。主旋律の /s/ に続く母音が始まるとき、下声がすでに80 ms以上伸ばしている母音だけを最大6 dB下げる。対象は IPA a e i o u ɯ。重なりが48 ms未満なら処理せず、最大80 msで元に戻す。今回は75 ms。新規出力先を指定する。

各配役で同じ倍率の強弱比較を聴ける。区間外の正規化前PCMと子音を保持し、部分合成と全体合成が一致。共通コードの2声例。下声の引っ込み方や自然さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Level control](weighted-s.md#en)

Optional mix using [dynamics](dynamics-s.md#en) outputs. When the lead begins a vowel after /s/, attenuate a lower vowel already held for at least 80 ms by up to 6 dB. IPA a e i o u ɯ only. Skip overlaps under 48 ms and restore within 80 ms, here 75 ms. Use a fresh destination.

Each reel uses one gain across velocities. Consonants and pre-normalization PCM outside the window stayed intact. Resumed and full renders matched. Two voices with shared code. Audibility of the dip, naturalness, general language support, DAWs and real time untested.

## es

[Control de nivel](weighted-s.md#es)

Mezcla opcional con las salidas de [dinámica](dynamics-s.md#es). Al iniciar la vocal principal tras /s/, se atenúa hasta 6 dB una vocal inferior sostenida al menos 80 ms. Solo IPA a e i o u ɯ. Se omiten solapamientos menores de 48 ms. Se recupera el nivel en 80 ms como máximo, aquí 75 ms. Use un destino nuevo.

Cada secuencia conserva una ganancia común. Se mantuvieron las consonantes y el PCM sin normalizar fuera del intervalo. Coincidieron los resultados parciales y completos. Dos voces con código común. Sin evaluar la percepción de la atenuación, naturalidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[电平控制](weighted-s.md#zh)

使用[力度比较](dynamics-s.md#zh)的输出进行可选混音。主声部在 /s/ 后开始元音时，将低声部已持续至少 80 ms 的元音最多降低 6 dB。仅限 IPA a e i o u ɯ。重叠不足 48 ms 时跳过，最多 80 ms 内恢复，本例为 75 ms。请使用新输出目录。

每个试听文件对两种力度使用相同增益。辅音和区间外归一化前的 PCM 保持不变，局部续算与完整合成一致。两个声部共用代码。未评估衰减听感、自然度、通用语言支持、实际 DAW 或实时性能。
