# --short-guard-ramp · IPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/short-guard.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/short-guard.md) [![Español](../../../../../images/nav/lang-es.svg)](short-guard.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/short-guard.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/short-guard.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_guard.py) · [--linked-vowel-core](linked-vowels.md) · [Guard](vowel-pairs.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · MIDI 64 · 60 BPM · 960 PPQ

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_short_guard.py build/short-guard-demo
```

```text
--guard-vowel-level --short-vowels → --short-guard-ramp
duration     50 ms              55 ms            60 ms
strength       0%  ─────────╱   50%   ╱───────── 100%
ai ia eu ou oi ua ie io ui ei × 47 48 49 52 57 58 ticks × compact extended
```

| i → e | ticks | compact Δ PCM | extended Δ PCM |
|---|---:|---:|---:|
| Direct | 48 | 324 → 0 | 398 → 0 |
| Direct | 49 | 487 → 15 | 434 → 13 |
| fast.ostf | 49 | 350 → 11 | 265 → 8 |

## en

Run in a fresh directory. The optional cubic ramp starts after the overlap plus 20 ms of history and reaches full strength 10 ms later. Here the overlap is 30 ms. Only accepted corrections are scaled, then checked again after rounding. Across 120 renderer probes, 10 corrections at 50 ms became zero and all 58-tick outputs matched the prior guard. Δ PCM is the maximum absolute difference from the uncorrected signal in signed 16-bit units, before → after. Each matched-RMS WAV plays the old guard, 0.5 s of silence and the new option. No listening, commercial DAW or realtime tests.

## ja

新規出力先で実行します。接続区間と直前20 msの合計を超えた分に応じて、10 msかけて補正量を三次曲線で増やします。今回の接続区間は30 msです。従来の判定を通った補正だけを縮小し、整数化後に再判定します。直接合成120条件のうち50 msで補正されていた10件は補正なしと一致し、58 tickでは全件が従来方式と一致しました。表は補正なしからの16ビットPCM最大絶対差を従来→新方式の順で示します。各WAVは実効値を揃え、従来方式、0.5秒の無音、新方式の順です。試聴、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. La rampa cúbica comienza tras el solapamiento (aquí 30 ms) más 20 ms y alcanza el 100 % en 10 ms. Solo se atenúan correcciones aceptadas y se comprueban tras redondear. En 120 pruebas se anularon 10 correcciones a 50 ms y todos los resultados de 58 ticks coincidieron con la versión anterior. Δ PCM indica la diferencia absoluta máxima respecto a la señal sin corregir en unidades de 16 bits, antes → después. Los WAV comparan ambas versiones con RMS igualado y 0,5 s de silencio. Sin pruebas auditivas, de DAW comercial ni de tiempo real.

## zh

使用新目录。三次曲线在重叠区（此处为 30 ms）加 20 ms 后开始，10 ms 后达到全量。只缩减已通过检查的修正，取整后再次检查。120 项直接合成测试中，50 ms 时原有的 10 项修正归零，58 tick 的全部结果与原方式一致。Δ PCM 为相对未修正信号的最大绝对差，单位为 16 位采样值，旧版 → 新版。WAV 已匹配 RMS，先旧版，静音 0.5 秒后播放新版。未做听评、商用 DAW 或实时测试。
