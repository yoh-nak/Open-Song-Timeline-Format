# --brief-lip · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/brief-lip.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/brief-lip.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-lip.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/brief-lip.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/brief-lip.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_brief_lip.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Vowels](valley-cycles.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · extended, compact-wide

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_brief_lip.py build/brief-lip-demo
```

/ɸ/ × /a i ɯ e o/ × 6, 8, 10, 14, 15, 20, 24, 25, 29, 30, 40, 60 ms × 2

| /ɸ/ ms | Δ RMS first 25% (dB) | Δ RMS whole /ɸ/ (dB) |
|---|---:|---:|
| 15 | +5.87 | +0.67 … +0.86 |
| 20 | +5.37 | +0.70 … +0.87 |
| 25 | +5.09 | +0.57 … +0.68 |

## en

Use a new directory. Add `--brief-lip` to `--glottal --bilabial` to bring lip turbulence forward inside /ɸ/ gates longer than 8 ms and shorter than 30 ms. The default is unchanged. In all 120 synthetic probes, raw PCM from the midpoint onwards and restart states matched. The table precedes normalization. Each before/after WAV plays the three rows in order, five vowels each, with whole-file RMS 2000. A separate two-voice X-SAMPA score matched full rendering after a vowel edit. No listening, DAW or realtime evaluation.

## ja

新しい出力先を指定します。`--glottal --bilabial` に `--brief-lip` を追加すると、8ミリ秒を超え30ミリ秒未満の /ɸ/ で唇の摩擦音が早く立ち上がります。既定動作は変わりません。合成試験120条件すべてで子音の中間から先のPCMと再開状態が一致しました。表は正規化前の測定値です。比較用WAVは表の各行につき5母音を順に収録し、全区間のRMSを2000に揃えました。別の2声部のX-SAMPAスコアでも母音変更後の部分合成が全体合成と一致しました。試聴、実DAW、実時間動作は未評価です。

## es

Use un directorio nuevo. Añada `--brief-lip` a `--glottal --bilabial` para adelantar la fricción labial de /ɸ/ en duraciones superiores a 8 ms e inferiores a 30 ms. El modo predeterminado se conserva. En 120 pruebas sintéticas coincidieron el PCM desde la mitad de la consonante y los estados de reinicio. La tabla precede a la normalización. Cada WAV reproduce cinco vocales por fila con RMS global 2000. En otra prueba con dos voces en X-SAMPA, la edición de una vocal coincidió con la síntesis completa. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。在 `--glottal --bilabial` 后添加 `--brief-lip` 可使时长大于 8 毫秒且小于 30 毫秒的 /ɸ/ 更早产生唇部摩擦声。默认行为不变。120 组合成测试中，从辅音中点开始的 PCM 与恢复状态均一致。表中为归一化前的测量值。每个对比 WAV 按表中顺序每行播放五个元音，整段 RMS 为 2000。另用双声部 X-SAMPA 文件修改元音，局部合成与完整合成一致。未评估听感、实际 DAW 或实时运行。
