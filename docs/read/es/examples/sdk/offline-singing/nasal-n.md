# Offline singing 0.2 · --glottal --nasal-n

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-n.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-n.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-n.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-n.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-n.md)

[Español](#es)


[高音の n / High n / n aguda / 高音 n](nasal-n-support.md)

[鼻音の音程移行 / Nasal slides / Transición nasal / 鼻音音高过渡](nasal-slide.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_nasal_n.py) · [Voiced m](nasal.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「まめ」と「まね」の2音目に注目してください。実効音量をそろえた mame.wav と mane.wav は、同じノートと母音で唇を閉じる m と舌先を使う n を比較する例です。両方とも鼻音の高さは約349.24 Hzで、倍音の分布が異なります。phrase/mix.wav は「ねえ、なまえ」の二声合成です。

--nasal-m と --nasal-n は個別に指定できます。どちらも発音時刻と IPA が必要です。日本語の「ん」の発音を文脈から決める処理は含みません。聞き分けやすさと自然さは試聴での確認が必要です。

<a id="en"></a>
## English

Compare the second syllable in the RMS-matched leads mame.wav and mane.wav. The same notes and vowels contrast a bilabial m and an alveolar n. Both measured about 349.24 Hz with different harmonic distributions. The duet in phrase/mix.wav sings ねえ、なまえ.

Enable --nasal-m and --nasal-n separately or together. Both require explicit timed IPA. The engine does not infer Japanese ん from context. Intelligibility and naturalness still require listening evaluation.

<a id="es"></a>
## Español

Compare la segunda sílaba en mame.wav y mane.wav con el nivel RMS igualado. Las mismas notas y vocales permiten contrastar la m bilabial y la n alveolar. Ambas midieron unos 349,24 Hz y presentaron distribuciones armónicas distintas. El dúo de phrase/mix.wav canta ねえ、なまえ.

Puede activar --nasal-m y --nasal-n por separado o juntas. Ambas requieren AFI y tiempos explícitos. No se infiere la pronunciación de ん por contexto. La claridad y la naturalidad están pendientes de evaluación auditiva.

<a id="zh"></a>
## 简体中文

请比较均方根电平匹配的 mame.wav 和 mane.wav 的第二个音节。保持音符与母音相同，对比双唇鼻音 m 和齿龈鼻音 n。两者实测均约 349.24 Hz，但谐波分布不同。phrase/mix.wav 是「ねえ、なまえ」的双声部合成。

--nasal-m 和 --nasal-n 可分别启用或同时启用，需要明确的 IPA 和时间标注。不会根据上下文推断日语「ん」的读音。清晰度和自然度尚待听评。

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "nasal-n-demo"
python "$d/check_nasal_n.py" $r
python "$d/negotiate.py" --strict --mix "$r/phrase.ostf" "$r/preview" python "$d/continuous.py" --singer extended --soft-s --soft-onset --glottal --legato --nasal-m --nasal-n --sibilant
```

Use a new directory. Compare phrase/mix.wav and preview/mix.wav. The two matched previews are lead-only copies. measurements.json describes the original unscaled stems.

```text
Song frame   70848    72000                    76848    78000
まめ         a ────── m ─────────────────────────────── e
まね         a ────── n ─────────────────────────────── e
             closing  │      nasal core        opening  │
```

| Second consonant | Estimated pitch | Fifth / third harmonic |
| --- | ---: | ---: |
| m | 349.237 Hz | −22.33 dB |
| n | 349.238 Hz | +15.70 dB |

The test fits a period over 60 ms starting 20 ms into the second consonant and measures each harmonic with a Hann window. This ratio describes one note in a synthetic example. It is not a general identification rule.

### Engine scope

- --nasal-n requires --glottal. It advertises IPA n. The m and n switches produce distinct engine identities for m, n and mn. Old engine-specific mappings require explicit review before reuse.
- The example n uses three resonance centers at 300, 1740 and 2740 Hz, with less attenuation of upper bands than m. Smooth transitions occupy at most 24 ms of the preceding event and at most half its length. Unsupported nasal events do not trigger anticipatory closure.
- The Windows test checks both inventories, strict refusal, the shared lower part, pitch, spectral contrast, 24 ms anticipation, checkpoints and a byte-identical fresh versus partial mix. No change to score or process messages.
