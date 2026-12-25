# offline-singing/0.2 · cross_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cross-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cross-s.md) [![Español](../../../../../images/nav/lang-es.svg)](cross-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cross-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cross-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/cross_s.py) · [Mixer](../../../../../../examples/sdk/offline-singing/paired_mix.py) · [Verification](../../../../../../examples/sdk/offline-singing/check_cross_s.py) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/cross_s.py" routed
python -B -X utf8 "$d/check_cross_s.py" routed
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · mono s16 48000 Hz
paired.ostf (100 → 80 BPM) → voice.lead   formants-extended-parallel-connected-s/1
                           → voice.lower  formants-compact/1   ja /ɯ/ → /u/ [154800,166500)
edit  lead reused         lower resumed @ 100800     full PCM + checkpoint match
mix.wav  [28800,191280)   placement.json  focus-4-10k-v1
4 overlaps × 3 Hann windows (20 ms, offsets −5/0/+5 ms)
4–10 kHz vs stronger stem at mix gain (dB)       listening copies RMS 2048 ±0.1
+0.273 … +1.649   before.wav
−0.801 … +0.765   previous.wav
−0.022 … +0.503   after.wav
~~~

## ja

[母音の入り](swap-si.md#ja)

新しい出力先を指定します。主旋律とコーラスを別プロセスで合成し、日本語の母音の近似を edit/1.report.json に残します。スペイン語の /s/ が重なる部分で、[従来の局所補正](local-deess.md#ja)と、検出と減衰をともに4〜10 kHzに絞る33タップ対称フィルターを比較できます。表は音量合わせ前の測定値です。重なり外のPCMは補正前と同じです。

共通コードを使う参照実装2本の1組で確認しました。聴感、各言語の明瞭度、他社製エンジン、実機DAW、リアルタイム動作は未評価です。

## en

[Vowel entry](swap-si.md#en)

Choose a fresh output directory. Separate processes render lead and backing. See edit/1.report.json for the Japanese vowel approximation. Compare [local control](local-deess.md#en) with a symmetric 33-tap filter targeting 4–10 kHz for detection and attenuation during overlapping Spanish /s/. Values precede listening normalization. Samples outside the intersections stay identical.

One pair of reference implementations shares code. Listening, intelligibility per language, third-party engines, DAWs and real-time operation remain untested.

## es

[Inicio vocal](swap-si.md#es)

Use una carpeta nueva. Dos procesos sintetizan las voces. La aproximación vocálica japonesa figura en edit/1.report.json. Compare el [control local](local-deess.md#es) con un filtro simétrico de 33 coeficientes que detecta y atenúa entre 4 y 10 kHz durante los cruces de /s/ en español. Las medidas preceden al ajuste de volumen. Fuera de los cruces las muestras coinciden.

Solo se probó una pareja de implementaciones de referencia con código compartido. Sin evaluar escucha, inteligibilidad por idioma, motores externos de terceros, DAW ni tiempo real.

## zh

[元音起音](swap-si.md#zh)

指定新的输出目录。两个进程分别合成主唱与和声。日语元音近似记录在 edit/1.report.json。西班牙语 /s/ 重叠时可对比[局部控制](local-deess.md#zh)与33抽头对称滤波器，后者在4至10 kHz内检测并衰减。表内数值在试听音量匹配前测量，重叠区外采样不变。

仅验证了一组共享部分代码的参考实现。尚未评估听感、各语言清晰度、第三方引擎、真实 DAW 和实时运行。
