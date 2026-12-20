# OSTF 6.0.0 · offline-singing/0.2 · --vowel-blend + --close-join + --curve-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/breath-curve.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/breath-curve.md) [![Español](../../../../../images/nav/lang-es.svg)](breath-curve.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/breath-curve.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/breath-curve.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_breath_curve.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Breath](breath-variation.md) · [Vowels](rounded-bend.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_breath_curve.py breath-demo
```

```text
breath.ostf             ah           い              où
IPA                      ɑ            i               u
48 kHz frame       60000…102000     108000          156000
                             125 ms     74 → 76         76 → 77
extended/mix.wav        lead + harmony
measurements.json       10 ms RMS · dBFS
```

A · 4bc372783 · B · vowelblend2 · A → B

Singer | 0–10 ms | 10–20 ms | 20–30 ms | 80–90 ms
---|---:|---:|---:|---:
extended | −24.19 → −38.73 | −17.87 → −25.63 | −15.07 → −16.76 | −14.36 → −14.28
compact-wide | −22.82 → −38.83 | −16.94 → −25.09 | −14.40 → −16.25 | −13.88 → −13.80

<a id="ja"></a>
## 日本語

125 msの休符後の「い」を聴き比べます。旧版では次の「où」のピッチ補正値が息の長さを上書きし、負の値で息が消え、正の値では休符のない接続で合成が停止する場合がありました。B はセント値とフレーム数を分けます。MIDI 78 − 200セント、76、74 ＋ 200セントから同じように半音上げると、休符後の主旋律は同じPCMになります。旧キャッシュは再生成してください。表は音量調整前の値です。第2引数に同じスコアの旧レンダー先を指定すると、実効値をそろえた各声種の *-ab.wav も出力します。自然さは未試聴です。

<a id="en"></a>
## English

Listen to い after the 125 ms rest. The following pitch offset used to overwrite the breath duration. Negative cents removed aspiration and positive cents could stop synthesis on connected notes. B separates cents from frames. Rising one semitone from MIDI 78 − 200 cents, 76 or 74 + 200 cents yields identical lead PCM after the rest. Rebuild old caches. Levels precede matching. An optional second directory containing old renders of the same score adds RMS-matched *-ab.wav files. Naturalness awaits listening tests.

<a id="es"></a>
## Español

Escuche い tras la pausa de 125 ms. El ajuste de altura siguiente sobrescribía la duración del soplo. Los valores negativos eliminaban el aire y los positivos podían interrumpir la síntesis de notas ligadas. B separa cents y fotogramas. Subir un semitono desde MIDI 78 − 200 cents, 76 o 74 + 200 cents produce el mismo PCM principal tras la pausa. Regenere la caché. Los niveles preceden al ajuste. Como segundo argumento opcional, un directorio de síntesis anteriores del mismo ejemplo permite generar archivos *-ab.wav igualados en RMS. Falta evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

请比较停顿 125 ms 后的“い”。旧版用后一个音的音高偏移覆盖气声时长。负值会使气声消失，正值可能导致连音合成中断。B 分开处理音分与帧数。从 MIDI 78 减 200 音分、76 或 74 加 200 音分开始上升半音，停顿后的主唱 PCM 一致。请重新生成旧缓存。表中为调平前的值。可选的第二个参数为同一示例的旧版渲染目录，用于生成均方根电平对齐的 *-ab.wav。自然度尚未听评。
