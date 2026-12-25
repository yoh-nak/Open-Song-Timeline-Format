# offline-singing/0.2 · settle_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/settle-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/settle-si.md) [![Español](../../../../../images/nav/lang-es.svg)](settle-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/settle-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/settle-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Monitor](../../../../../../examples/sdk/offline-singing/settle_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_settle_si.py) · [Pitch estimator](../../../../../../examples/sdk/offline-singing/check_approach.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/adaptive_si.py" levels
python -B -X utf8 "$d/settle_si.py" levels
python -B -X utf8 "$d/check_settle_si.py" levels
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
levels/{original,reverse}/prior.wav → settled.wav   RMS 2048 ±0.1
entry.wav [28800,191280)   entry.json   /i/ offset [1.5,15) ms
20 stem events · absolute error vs MIDI (cents) · 15 ms autocorrelation window
center       max             mean             increased
+12.5 ms     10.54 → 5.03    2.748 → 1.381       2/20
+15.0 ms      6.79 → 1.71    1.310 → 0.526       1/20
+20.0 ms      0.99 → 0.99    0.225 → 0.194       2/20
~~~

## ja

[音程変化](bend-si.md#ja)

[子音の強弱](adaptive-si.md#ja)を適用した同じスペイン語 /si/ で、母音の出だしを比較します。指定音程の整数周期分だけ後ろの波形を、同じ母音の範囲内で補間して重ねます。最初の1.5 msと15 ms以降は声部の元の波形を保ちます。波形の相関が低い場合、参照区間が足りない場合、対象にピッチカーブがある場合は処理を見送ります。低音では量を減らし、100 Hz以下では適用しません。

2通りの配置で20か所中18か所を処理し、母音冒頭10 msのRMS変化は−0.477〜+0.796 dBでした。表は各時刻を中心にした推定値で、瞬間音程ではありません。差分と全体のPCMは一致しました。共通コードを使う参照実装で、聴感、言語別の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Bends](bend-si.md#en)

Compare Spanish /si/ after [consonant gain](adaptive-si.md#en). Interpolate later samples from the same vowel at an integer number of nominal cycles. Preserve the first 1.5 ms and the stem from 15 ms onward. Skip poor correlation, insufficient context and target pitch curves. Reduce support at low pitches and bypass at or below 100 Hz.

Across two assignments 18 of 20 entries changed. First 10 ms RMS shifted by −0.477 to +0.796 dB. The table reports windowed estimates, not instantaneous pitch. Resumed and full PCM matched. Two reference processes share code. Listening, intelligibility by language, third-party products, DAWs and real-time operation remain untested.

## es

[Curvas](bend-si.md#es)

Compare /si/ en español tras el [ajuste consonántico](adaptive-si.md#es). Se interpolan muestras posteriores de la misma vocal a un número entero de períodos nominales. Se conservan los primeros 1,5 ms y la señal desde 15 ms. Se omiten correlaciones bajas, contexto insuficiente y notas con curva de tono. La mezcla disminuye en graves y se omite a 100 Hz o menos.

Cambiaron 18 de 20 entradas en dos repartos. El RMS inicial de 10 ms varió entre −0,477 y +0,796 dB. La tabla estima el tono por ventanas. Coincidieron el PCM parcial y completo. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[音高变化](bend-si.md#zh)

在[辅音力度处理](adaptive-si.md#zh)后比较西班牙语 /si/。按目标音高的整数个周期，从同一元音后段插值并混合采样。保留声部最初1.5毫秒及15毫秒之后的波形。相关性低、后续信号不足或目标带音高曲线时跳过。低音降低混合量，100 Hz及以下不处理。

两种分配共20处，处理了18处。起始10毫秒的 RMS 变化为−0.477至+0.796 dB。表中为窗口估计值。局部和完整合成PCM一致。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
