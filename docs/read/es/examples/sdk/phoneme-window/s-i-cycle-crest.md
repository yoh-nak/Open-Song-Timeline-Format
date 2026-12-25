# /si/ · --s-i-cycle-crest · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-i-cycle-crest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-i-cycle-crest.md) [![Español](../../../../../images/nav/lang-es.svg)](s-i-cycle-crest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-i-cycle-crest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-i-cycle-crest.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_i_cycle_crest.py) · [--s-i-bend-crest](s-i-bend-crest.md) · [Singer](inventory-switch.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · sICycleCrest · -sicyclecrest/1

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_s_i_cycle_crest.py build/s-i-cycle-demo
```

`--glottal --sibilant --soft-onset --s-release --s-onset-level --s-i-entry --s-i-rise --s-i-cycle-crest`

| MIDI | changed / 8 | max dB off | max dB on |
|---:|---:|---:|---:|
| 52 | 8 | 2.244 | 1.249 |
| 57 | 8 | 1.906 | 1.181 |
| 60 | 8 | 2.461 | 1.292 |
| 64 | 8 | 2.501 | 1.300 |
| 69 | 0 | 0.522 | 0.522 |
| 72 | 0 | −0.287 | −0.287 |
| 76 | 0 | −0.305 | −0.305 |
| 79 | 0 | −0.131 | −0.131 |

| mixed.ostf · sí · MIDI 60 · 120 → 60 BPM | off.wav dB | on.wav dB |
|---|---:|---:|
| extended | 2.213 | 1.243 |
| compact-wide | 2.016 | 1.203 |

## en

Use a new directory. The optional flag requires --s-i-rise and changes engine identity. Compare two nominal cycles from 12 ms against whole nominal periods within 40–80 ms of /i/. Attenuate 80% of the excess above +1 dB, capped at 2 dB with smooth edges. The first 6 ms stay intact. The first table uses isolated DSP probes with 30, 60, 125 and 218.75 ms of /s/. The second uses full host renders of a modified score. Both vowel restarts reproduced PCM and checkpoints. Curves, private notation, 80 ms vowels and /a/ were unchanged. Preview RMS 2000. No listening, commercial host or realtime assessment.

## ja

新しい出力先を指定します。任意の補正には --s-i-rise が必要で、エンジンIDが変わります。母音 /i/ の開始12ミリ秒後から音符の音高に基づく2周期を測り、40～80ミリ秒に収まる整数周期の平均レベルと比較します。+1 dBを超えた分の80%を最大2 dBまで滑らかに下げ、最初の6ミリ秒は保ちます。上表は /s/ が30、60、125、218.75ミリ秒の単独試験、下表はスコアの音高とテンポ変更位置を調整した全体合成です。両音源で母音から再開したPCMと状態が一致しました。ピッチカーブ付き、独自表記、80ミリ秒の母音、/a/ は変化しませんでした。試聴用はRMS 2000です。聴感、市販ホスト、実時間動作は未評価です。

## es

Use un directorio nuevo. La opción requiere --s-i-rise y cambia el identificador del motor. Se comparan dos ciclos nominales desde los 12 ms de /i/ con períodos completos entre 40 y 80 ms. Se atenúa suavemente el 80 % del exceso sobre +1 dB, hasta 2 dB, conservando los primeros 6 ms. La primera tabla usa pruebas aisladas con /s/ de 30, 60, 125 y 218,75 ms. La segunda usa síntesis completa de la canción modificada. Ambas voces reprodujeron PCM y estados al reanudar. Sin cambios con curvas, notación privada, vocal de 80 ms o /a/. Copias con RMS 2000. Sin evaluar escucha, host comercial ni tiempo real.

## zh

使用新目录。可选参数要求 --s-i-rise，并改变引擎标识。将 /i/ 起始后 12 毫秒处的两个标称周期与 40–80 毫秒内的完整周期比较。平滑降低超过 +1 dB 部分的 80%，最多降低 2 dB，保留前 6 毫秒。上表为 /s/ 时长 30、60、125 和 218.75 毫秒的独立测试，下表为修改音高和变速位置后的完整合成。两种音源从元音恢复时 PCM 和状态均一致。音高曲线、私有记号、80 毫秒元音和 /a/ 保持不变。试听副本 RMS 2000。未评估听感、商业宿主或实时运行。
