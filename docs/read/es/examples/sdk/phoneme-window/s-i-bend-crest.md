# /si/ · --s-i-bend-crest · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-i-bend-crest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-i-bend-crest.md) [![Español](../../../../../images/nav/lang-es.svg)](s-i-bend-crest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-i-bend-crest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-i-bend-crest.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_i_bend_crest.py) · [--s-i-offset-crest](s-i-offset-crest.md) · [--s-i-cycle-crest](s-i-cycle-crest.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · sIBendCrest · -sibendcrest/1

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_s_i_bend_crest.py build/s-i-bend-demo
```

`--glottal --sibilant --soft-onset --s-release --s-onset-level --s-i-entry --s-i-rise --s-i-cycle-crest --s-i-bend-crest`

| 120 ms · MIDI 52, 60, 64, 72 · /s/ 30, 60, 125, 218.75 ms | changed | max dB off | max dB on |
|---|---:|---:|---:|
| +36 cents | 24/32 | 3.035 | 1.407 |
| −36 cents | 24/32 | 2.976 | 1.395 |

| mixed.ostf · sí · MIDI 60 · 115 ticks @ 60 BPM | off.wav dB | on.wav dB |
|---|---:|---:|
| extended · +36 cents | 2.622 | 1.324 |
| compact-wide · −36 cents | 2.478 | 1.296 |

## en

Use a new folder. This optional flag requires --s-i-cycle-crest. It integrates oscillator frequency over the first 80 ms of a gentle linear bend starting at zero cents. Compare two cycles from 12 ms with whole cycles in 40–80 ms. The first 6 ms are unchanged. An independent geometric sum checked the isolated probes. In the modified score both vowel restarts reproduced PCM and states. Curves and checkpoints were identical with and without correction. Twelve exclusion tests cover plain notes, offsets, steep and reversing bends, private symbols and short gates. Preview RMS 2000. No listening, commercial host or realtime tests.

## ja

新しい出力先を使います。任意の補正には --s-i-cycle-crest が必要です。0セントから始まる緩やかな線形カーブで、最初の80ミリ秒の合成周波数を積算します。12ミリ秒後からの2周期を、40～80ミリ秒に収まる整数周期と比較します。最初の6ミリ秒は変更しません。上表の単独試験は別途等比数列の和で照合しました。下表は変更したスコアでの実測値です。両音源で母音開始位置からの再合成結果が一致し、補正前後のカーブと再開用状態も一致しました。固定音、開始時の音程差、急な変化、折り返し、独自記号、短い母音の計12例で追加補正が働かないことを確認しました。試聴用はRMS 2000です。聴感、市販ホスト、実時間動作は未検証です。

## es

Use una carpeta nueva. La opción requiere --s-i-cycle-crest. Para curvas lineales suaves desde cero cents se integra la frecuencia de los primeros 80 ms. Se comparan dos ciclos desde 12 ms con ciclos completos entre 40 y 80 ms. Se conservan los primeros 6 ms. Una suma geométrica independiente verificó las pruebas aisladas. Ambas voces reprodujeron PCM y estados al reanudar la canción modificada. Las curvas y estados no cambiaron. Doce exclusiones cubren notas planas, desplazamientos, pendientes fuertes, inversiones, símbolos privados y vocales breves. Copias RMS 2000. Sin pruebas de escucha, host comercial o tiempo real.

## zh

使用新目录。此选项要求 --s-i-cycle-crest。对从零音分开始的平缓线性曲线，累加前 80 毫秒的合成频率。比较从第 12 毫秒开始的两个周期与 40–80 毫秒内的完整周期。前 6 毫秒不变。用独立的等比数列求和核对单独测试。修改后的歌曲中两种音源从元音恢复的 PCM 与状态均一致。校正前后曲线和检查点不变。12 个排除案例覆盖无曲线、初始偏移、陡变、折返、私有记号和短元音。试听副本 RMS 2000。未验证听感、商业宿主或实时运行。
