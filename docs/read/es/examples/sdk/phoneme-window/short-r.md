# --trill-contrast · corro

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/short-r.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/short-r.md) [![Español](../../../../../images/nav/lang-es.svg)](short-r.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/short-r.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/short-r.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_trill_contrast.py) · [--trill-curve](curve-r.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--trill-r](trill.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono s16le 48 kHz

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_trill_contrast.py build/contrast-demo
```

```text
--glottal --tap-r --trill-r --trill-contrast
MIDI 40 → 37     o | r                   | o
BPM                 60            120
tick                2184          2232    2280
frame               73200         75600   76800
probe MIDI 36 37 40 45 48 52 55 60 65 69 72 76 × 48/50/60/75 ms × 2
```

| RMS / opening | First | Second | First adjusted | Second adjusted |
|---|---:|---:|---:|---:|
| compact | .1927 | .6051 | .1927 | .4400 |
| extended | .1891 | .6127 | .1891 | .4400 |

## en

Use a fresh folder. Compare 6 ms RMS at 25% and 75% of a two-contact trill with its midpoint. Above 44%, reduce contact gain by at most 36% with 5 ms ramps. Skip silent midpoints. In 96 isolated frame probes, cases above 50% fell from two to zero. Four score resumes matched and harmony was unchanged. Matched WAVs play original then adjusted. The ratio measures contrast only. No listening, commercial DAW or realtime test.

## ja

新しいフォルダーで実行します。接触2回の巻き舌だけを対象に、区間の25%と75%の位置で測った6ミリ秒の実効値を中央と比較します。比が44%を超えると、5ミリ秒かけてゲインを最大36%下げ、同じ時間で戻します。中央が無音なら補正しません。音素単独の96条件で比が50%を超える例は2件から0件になりました。スコアの途中再開4件は完全一致し、コーラスは不変でした。実効値を合わせたWAVは補正前、補正後の順です。この比は音量差の指標です。試聴、市販DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. En vibrantes de dos contactos se compara el RMS de 6 ms al 25 % y al 75 % con el centro. Si supera el 44 %, se reduce la ganancia hasta un 36 % con rampas de 5 ms. Se omite el centro silencioso. En 96 pruebas aisladas los casos por encima del 50 % pasaron de dos a cero. Cuatro reanudaciones exactas y coro sin cambios. WAV al mismo RMS, original y ajuste. Solo mide contraste. Sin escucha, DAW comercial ni tiempo real.

## zh

使用新目录。仅对两次接触的颤音，将 25% 和 75% 处的 6 毫秒 RMS 与中点比较。超过 44% 时用 5 毫秒渐变将增益最多降低 36%，中点静音时跳过。96 项单音试验中超过 50% 的情况从两项降至零。四次恢复一致，和声不变。WAV 匹配 RMS，先原版后调整版。此比值仅表示音量对比。未做听评、商业 DAW 或实时测试。
