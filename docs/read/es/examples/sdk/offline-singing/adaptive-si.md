# offline-singing/0.2 · adaptive_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/adaptive-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/adaptive-si.md) [![Español](../../../../../images/nav/lang-es.svg)](adaptive-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/adaptive-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/adaptive-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host and score](../../../../../../examples/sdk/offline-singing/adaptive_si.py) · [Gain](../../../../../../examples/sdk/offline-singing/soft_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_adaptive_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/adaptive_si.py" levels
python -B -X utf8 "$d/check_adaptive_si.py" levels
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
levels/{original,reverse}/fixed.wav → adaptive.wav   RMS 2048 ±0.1
monitor.wav [28800,191280)    levels.json   velocity 32   /i/ −8 dB
/s/ ms        MIDI     fixed dB      adaptive dB (core RMS, 4 stems)
12.5            45         0            −2.387 … −2.144
15              57         0            −5.290 … −4.296
17.5            69         0            −7.997 … −7.856
18.75           81         0            −8.000
75 / 93.75                 −5.6         −5.450 … −3.202
~~~

## ja

[起音](settle-si.md#ja)

[従来の弱音処理](soft-si.md#ja)と同じスコアで比較します。新方式では /s/ の中央と後続の /i/ の音量を声部ごとに測ります。子音の相対音量が−20から−6 dBに上がるにつれて、母音の減衰量の25%から100%まで使います。10 ms以下は補正せず、15 msまで徐々に有効にします。極端に弱い音では補正を浅くします。表は試聴用の音量合わせ前に測った値です。

2通りの配置でスペイン語 /si/ 計20か所を確認しました。母音中央の推定音程と、差分・全体合成のPCMは一致しました。一定振幅2000の試験信号では、1439から1440フレームに延ばした際の子音中央の振幅差が950から0になりました。設定値は試験用です。共通コードを使う参照実装で、聴感、言語別の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Onset](settle-si.md#en)

Compare [fixed control](soft-si.md#en) and adaptive control on the same score. Measure the central /s/ and following /i/ separately per stem. From −20 to −6 dB relative level, use 25% to 100% of the vowel attenuation in dB. Skip up to 10 ms, fade in through 15 ms and reduce correction for very faint input. Values precede listening normalization.

Twenty Spanish /si/ events across two assignments retained center vowel pitch estimates. Resumed and full PCM matched. On a constant 2000-amplitude control the midpoint step from 1439 to 1440 frames fell from 950 to zero. Settings are experimental. The reference processes share code. Listening, intelligibility by language, third-party products, DAWs and real-time use remain untested.

## es

[Ataque](settle-si.md#es)

Compare el [control fijo](soft-si.md#es) y el adaptativo en la misma canción. Se mide el centro de /s/ y la /i/ siguiente por voz. Entre −20 y −6 dB relativos se aplica del 25% al 100% de la atenuación vocálica en dB. Se omite hasta 10 ms, se activa gradualmente hasta 15 ms y se reduce para señales muy débiles. Las medidas preceden al ajuste de escucha.

En 20 casos de /si/ en español con dos repartos coincidieron el tono central estimado y el PCM parcial y completo. Con amplitud constante 2000, el salto central al pasar de 1439 a 1440 cuadros bajó de 950 a cero. Ajustes experimentales y procesos con código compartido. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[起音](settle-si.md#zh)

在同一首歌上比较[固定处理](soft-si.md#zh)与自适应处理。分别测量各声部 /s/ 中段与后续 /i/ 的音量。相对电平从−20升至−6 dB时，采用元音分贝衰减量的25%至100%。不超过10毫秒时跳过，随后渐入至15毫秒，极弱信号降低处理力度。表中数值在试听音量匹配前测量。

两种分配共20处西班牙语 /si/ 的元音中点音高估计不变，局部和完整合成PCM一致。恒定振幅2000的测试信号从1439延长至1440帧时，中点振幅差由950降至0。参数为试验值，参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
