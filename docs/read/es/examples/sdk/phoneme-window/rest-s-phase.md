# --rest-s-phase · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rest-s-phase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rest-s-phase.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-s-phase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rest-s-phase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rest-s-phase.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_rest_s_phase.py) · [rest-edge/1](rest-s-edit.md) · [Short /s/](short-flat-entry.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · restSPhase · -restsphase/1

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_rest_s_phase.py build/rest-s-phase-demo
```

`--glottal --sibilant --s-release --rest-s-phase`

| /s/ 1…13 ms · /a/ /i/ · MIDI 52, 60, 72 · 144 Δ | before | after |
|---|---:|---:|
| mean absolute Δ dB | 1.243 | 0.282 |
| max absolute Δ dB | 7.312 | 1.315 |
| extended · MIDI 52 · /i/ cents | −0.208 | −0.066 |
| compact-wide · MIDI 52 · /i/ cents | −0.212 | −0.074 |

## en

Use a new folder. The optional flag requires --s-release. The test also enables the short /s/ settings linked above. At a fresh start or after a reset, restart the pulse phase after an unvoiced IPA /s/ ending at the following vowel’s note onset. Keep the hiss and noise clock. For isolated probes compare the first 6 ms of the vowel with 40–100 ms, then take the absolute difference between adjacent 1 ms edits. All 12 groups improved on average. Pitch estimates use the modified score after a 5500-frame gap and 500-frame /s/. Both restarts matched PCM and checkpoints. A connected control was unchanged. The new phase can change subsequent audio. Preview RMS 2000. No listening, DAW or realtime tests.

## ja

新しい出力先を指定します。任意の補正には --s-release が必要です。試験では上記リンクの短い /s/ 用設定も併用しました。開始時または休符で状態がリセットされた後、先行する無声の /s/ が同じノートの母音開始位置で終わるときに声帯の周期を揃えます。摩擦音と乱数の進み方は保ちます。単独試験では母音の最初の6ミリ秒を40～100ミリ秒に対する相対レベルで測り、子音長を1ミリ秒ずつ動かしたときの差の絶対値を求めました。12組すべてで平均差が減りました。音程は変更したスコアで、5500フレームの休止と500フレームの /s/ に続く母音から推定しました。子音と母音からの再開でPCMと状態が一致し、連続発音の対照例は変わりませんでした。位相の変更は後続音にも影響します。試聴用はRMS 2000です。聴感、実DAW、実時間動作は未検証です。

## es

Use una carpeta nueva. La opción requiere --s-release. La prueba incluye la configuración de /s/ breve enlazada arriba. Al inicio o tras un reinicio, se reinicia la fase del pulso al terminar la /s/ sorda justo al inicio de la nota de la vocal. Se conservan la fricción y el reloj de ruido. Se comparan los primeros 6 ms con 40–100 ms y se mide el cambio absoluto por cada milisegundo de duración de /s/. La media bajó en los 12 grupos. Se estimó el tono tras una pausa de 5500 muestras y una /s/ de 500. Coincidieron PCM y estados al reanudar en ambos fonemas. El control ligado no cambió. La fase puede afectar al audio posterior. Copias RMS 2000. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。可选项要求 --s-release，测试也启用上方链接中的短 /s/ 设置。开头或休止重置后，若清辅音 /s/ 在同一音符的元音起点结束，则重置声带脉冲相位，保留摩擦音和噪声时钟。比较元音前 6 毫秒与 40–100 毫秒的相对电平，再计算 /s/ 每改变 1 毫秒的绝对差。12 组平均差均下降。音高取自修改后曲目中 5500 帧休止和 500 帧 /s/ 之后的元音。从两个音素恢复的 PCM 和状态一致，连音对照不变。相位变化可能影响后续音频。试听副本 RMS 2000。未验证听感、实际 DAW 或实时运行。
