# OSTF 6.0.0 · offline-singing/0.2 · E5 → F4 · ひゅう

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/falling-carry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/falling-carry.md) [![Español](../../../../../images/nav/lang-es.svg)](falling-carry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/falling-carry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/falling-carry.md)

[Español](#es)


[1オクターブの上行 / Octave rise / Ascenso de octava / 八度上行](rising-carry.md)

[ピッチカーブへの連結 / Curve arrival / Llegada a una curva / 连接音高曲线](carry-arrival.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Phrase](blind-phrase.md) · [Rising](carry-focus.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_falling_carry.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_falling_carry.py fall-demo
```

```text
fall.ostf · 48 kHz · PCM [24000,232800) · tail 480
          /ç/    E5 /ɯ/     glide    F4 /ɯ/    /t/     /o/
A         33600  36000      39696    42000     45600   48000
B         33600  36000      39000    42000     45600   48000
*-lead-ab.wav · *-duet-ab.wav · compact /ɯ/ → /u/
A 0–4.36 s (↓ 0.375 s)   | 0.50 s |   B 4.86–9.22 s (↓ 5.235 s)
```

| measurements.json | max Δ pitch (semitones / 10 ms) A → B | RMS span (dB) A → B |
|---|---:|---:|
| extended | 3.98 → 2.96 | 2.17 → 1.49 |
| compact | 3.16 → 2.38 | 1.62 → 1.43 |
| compact-wide | 3.08 → 2.34 | 1.72 → 1.34 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、主旋律と二声で「ひゅう」の下がり方と次の「と」の聞き取りやすさを比べます。A は従来の設定、B は主旋律だけに `--falling-carry` を追加。各テイク全体の RMS をそろえています。明示した同じ母音の連結で、高音から4半音を超えて下がるときに移行を最大24 ms 延長します。最初の母音は少なくとも前半を保ち、この例では48 ms が62.5 ms になります。最小構成の先読みは48 ms から72 ms に増えます。

表は音量調整前の境界前90 ms から後30 ms を測定。音量幅には5 ms ごとに12 ms のハン窓を使いました。追加の12条件すべてで音程変化の最大値が減り、うち5条件で音量幅が最大0.094 dB 増えました。途中再開と編集後の差分合成は全体合成と一致。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Use a new output directory. Compare the descent on ひゅう and the following と solo and in the duet. Whole-take RMS is matched. B adds only `--falling-carry` to the lead. Explicitly joined identical vowels descending more than four semitones from high notes gain up to 24 ms of glide while retaining at least the first half of the vowel. Here 48 ms becomes 62.5 ms. Minimum lookahead rises from 48 to 72 ms.

Before matching, measure −90 to +30 ms around the join with 12 ms Hann windows every 5 ms for level. All 12 extra cases reduced peak pitch steps, but five widened the level span by up to 0.094 dB. Resumed and edited incremental renders matched full renders. Listening and intelligibility remain unassessed.

<a id="es"></a>
## Español

Usa un directorio nuevo. Compara la bajada en ひゅう y la claridad de と en solo y a dúo. Se iguala el RMS de cada toma completa. B solo añade `--falling-carry` a la voz principal. Entre vocales idénticas enlazadas explícitamente, al bajar más de cuatro semitonos desde el registro agudo se amplía la transición hasta 24 ms sin tocar la primera mitad de la vocal. Aquí pasa de 48 a 62,5 ms. La anticipación mínima pasa de 48 a 72 ms.

Antes del ajuste se mide de −90 a +30 ms con ventanas de Hann de 12 ms cada 5 ms para el nivel. En los 12 casos adicionales bajó el salto máximo de tono. En cinco aumentó el rango de nivel hasta 0,094 dB. La reanudación y la síntesis parcial tras editar coincidieron con la síntesis completa. Faltan la escucha y la evaluación de la claridad.

<a id="zh"></a>
## 简体中文

请使用新目录。分别比较独唱与二重唱中「ひゅう」的下行和后续「と」的清晰度。各段按整段 RMS 匹配响度。B 仅为主旋律添加 `--falling-carry`。显式连接相同元音时，从高音下行超过四个半音可将过渡延长最多 24 ms，同时保留首个元音的前半段。本例从 48 ms 延长到 62.5 ms，最小前瞻从 48 ms 增至 72 ms。

调整电平前测量交界处前 90 ms 至后 30 ms 的变化，每隔 5 ms 用 12 ms 的汉恩窗测量电平。另测的 12 种情况中，最大音高步幅均减小，其中 5 种的电平范围增加，增幅不超过 0.094 dB。断点续算和编辑后的增量合成均与完整合成一致。尚未试听，未评估自然度和清晰度。
