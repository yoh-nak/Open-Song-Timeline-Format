# /si/ · --s-i-offset-crest · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-i-offset-crest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-i-offset-crest.md) [![Español](../../../../../images/nav/lang-es.svg)](s-i-offset-crest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-i-offset-crest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-i-offset-crest.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_i_offset_crest.py) · [--s-flat-entry](s-flat-entry.md) · [--s-i-bend-crest](s-i-bend-crest.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · sIOffsetCrest · -sioffsetcrest/1

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_s_i_offset_crest.py build/s-i-offset-demo
```

`--glottal --sibilant --soft-onset --s-release --s-onset-level --s-i-entry --s-i-rise --s-i-cycle-crest --s-i-bend-crest --s-i-offset-crest`

| MIDI 52, 60, 64, 72 · /s/ 125 ms | changed | max dB off | max dB on |
|---|---:|---:|---:|
| ±30 cents | 24/32 | 2.893 | 1.379 |
| ±45 cents | 24/32 | 2.874 | 2.124 |
| ±60 cents | 0/32 | 2.873 | 2.873 |

| mixed.ostf · sí · MIDI 60 · 115 ticks @ 60 BPM | off.wav dB | on.wav dB |
|---|---:|---:|
| extended · −36 → 0 cents | 2.588 | 1.450 |
| compact-wide · +36 → 0 cents | 2.562 | 1.442 |

## en

Use a new folder. This optional flag requires --s-i-bend-crest. It scales the existing correction by initial absolute pitch offset, with full weight through 30 cents, half at 45 and zero from 60. The first table covers held offsets and 36-cent moves toward the note over 120 ms. Compare two cycles from 12 ms with whole cycles in 40–80 ms. The second table uses full renders of a modified score. Pitch curves and checkpoints stayed identical. Restarting at the vowel reproduced PCM and state. Another 32 cases with no initial offset were unchanged. Preview RMS 2000. No listening, commercial host or realtime tests.

## ja

新しい出力先を使います。任意の補正には --s-i-bend-crest が必要です。開始時の音程差の絶対値に応じて既存の補正量を滑らかに変えます。30セントまでは等倍、45セントで半分、60セント以上ではゼロです。上表は開始音程を保つ場合と、120ミリ秒でノートの方向へ36セント動かす場合です。母音の開始12ミリ秒後からの2周期を、40～80ミリ秒に収まる整数周期と比較しました。下表はスコアを調整して全体合成した結果です。補正前後のピッチカーブと再開用状態が一致し、母音から再開したPCMと状態も一致しました。開始音程にずれのない別の32条件も波形が変わりませんでした。試聴用はRMS 2000です。聴感、市販ホスト、実時間動作は未検証です。

## es

Use una carpeta nueva. La opción requiere --s-i-bend-crest. La corrección se aplica íntegra hasta 30 cents de desviación inicial, a la mitad a 45 y se anula desde 60. La primera tabla incluye tonos sostenidos y movimientos de 36 cents hacia la nota en 120 ms. Se comparan dos ciclos desde 12 ms con ciclos completos entre 40 y 80 ms. La segunda tabla usa la canción modificada. Las curvas y estados no cambiaron. Al reanudar desde la vocal coincidieron PCM y estados. Otros 32 casos sin desviación inicial no cambiaron. Copias RMS 2000. Sin pruebas de escucha, host comercial ni tiempo real.

## zh

使用新目录。此选项要求 --s-i-bend-crest。起始音高偏差在 30 音分以内时保留完整校正量，45 音分时减半，60 音分及以上为零。上表包括保持偏移和在 120 毫秒内朝音符音高移动 36 音分的测试。比较从第 12 毫秒开始的两个周期与 40–80 毫秒内的完整周期。下表为修改后的完整歌曲合成。音高曲线和检查点未改变，从元音恢复时 PCM 和状态一致。另外 32 个无起始偏移的测试波形不变。试听副本 RMS 2000。未验证听感、商业宿主或实时运行。
