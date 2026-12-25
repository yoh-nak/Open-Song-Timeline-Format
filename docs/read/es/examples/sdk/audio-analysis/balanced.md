# Balanced repeated starts · onset-balanced/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/balanced.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/balanced.md) [![Español](../../../../../images/nav/lang-es.svg)](balanced.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/balanced.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/balanced.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Envelopes / 音量変化 / Envolventes / 音量包络](envelope.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

同音再発音が1録音に偏っていたため、未使用のピアノ録音を奏者ごとに3本ずつ選び、各区間を4件にそろえた。±50 msで位相による候補追加は再発音の一致を12件から13件に増やしたが、増えたのは録音2307だけだった。余分な検出は全体で76件から116件に増えた。録音2358を外すと録音別F1の平均の優劣が逆転した。奏者と曲目の影響は区別できないため、編集候補は変更しない。

<a id="en"></a>
## English

To avoid concentrating repeats in one take, we selected three previously unused piano recordings per performer with four repeats each. At ±50 ms phase additions increased repeat matches from 12 to 13 only because of take 2307. Extras rose from 76 to 116. Omitting 2358 reversed the ranking by mean take F1. Performer and repertoire effects cannot be separated. Guides are unchanged.

<a id="es"></a>
## Español

Para evitar que una grabación dominara la comparación, se eligieron tres grabaciones nuevas de piano por intérprete con cuatro repeticiones cada una. A ±50 ms la fase elevó los aciertos de 12 a 13 solo por la toma 2307. Las detecciones adicionales subieron de 76 a 116. Al quitar 2358 se invirtió la clasificación por F1 medio por toma. No se pueden separar intérprete y repertorio. Las guías no cambian.

<a id="zh"></a>
## 简体中文

为避免同音再发音集中在单段录音中，每位演奏者选取三段此前未使用的钢琴录音，每段四次同音再发音。在 ±50 ms 下，相位补检使匹配从 12 增至 13，仅录音 2307 有所增加。多检从 76 增至 116。去掉 2358 后，按录音平均的 F1 排名反转。无法区分演奏者和曲目影响。编辑建议保持不变。

## Windows x64 · Python 3.12 · MusicNet

```text
Repeat matches ±50 ms    guarded   phase    ● match   ○ miss
Kimiko Ishizaka  2214     ●●●●      ●●●●
                 2302     ●●○○      ●●○○
                 2307     ●○○○      ●●○○
Paul Pitman      2358     ●○○○      ●○○○
                 2405     ●●○○      ●●○○
                 2442     ●●○○      ●●○○
```

| Method | All TP / FP / FN ±20 ms | All TP / FP / FN ±50 ms | Pooled F1 ±50 ms | Mean take F1 ±50 ms | Repeats ±50 ms |
|---|---:|---:|---:|---:|---:|
| Guarded | 112 / 186 / 212 | 222 / 76 / 102 | 0.714 | 0.684 | 12/24 |
| Phase | 117 / 233 / 207 | 234 / 116 / 90 | 0.694 | 0.674 | 13/24 |
| Strict | 116 / 222 / 208 | 231 / 107 / 93 | 0.698 | 0.675 | 13/24 |
| Strict count control | 117 / 221 / 207 | 231 / 107 / 93 | 0.698 | 0.675 | 13/24 |
| Relaxed | 117 / 229 / 207 | 232 / 114 / 92 | 0.693 | 0.671 | 13/24 |
| Relaxed count control | 117 / 229 / 207 | 233 / 113 / 91 | 0.696 | 0.674 | 13/24 |

## Replay

Use the six pairs in [balanced.json](../../../../../../examples/sdk/audio-analysis/balanced.json) with the pinned mirror in [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json). Follow the [MusicNet rights and attribution notes](onsets.md). No media or labels are bundled. Keep all prior manifests in the example directory. Their recordings are unnecessary for this command.

```sh
python onset_balanced.py /path/to/six-pairs new-report.json
OSTF_BALANCED_MUSICNET=/path/to/six-pairs python -m unittest test_onset_balanced
```

[onset_balanced.py](../../../../../../examples/sdk/audio-analysis/onset_balanced.py) writes a new JSON file. [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_balanced.py) skip the recording replay without OSTF_BALANCED_MUSICNET. Changed assets, duplicate or previously used IDs or hashes, invalid quotas and an earlier qualifying window raise ValueError.

* We screened 33 previously unused solo piano entries under 189 seconds in the MusicNet metadata using annotations only. Three takes per performer could be matched at four repeats each. Within performer, take the first three qualifying IDs in increasing order. Use the earliest complete 12 s window starting at a whole second with exactly four [repeated starts](harmonics.md) in its inner 11.8 s. Starts in manifest order are 24, 0, 1, 9, 39 and 44 s. This selects for repeat density. Only the pinned six windows are replayed.
* study(folder) uses [unchanged phase rules and controls](coincidence.md). Each recording retains source-frame positions, evidence, reference starts and one-to-one matches. overall pools counts. meanTakeF1 averages individual F1 scores equally. repeatRecall is the fraction of annotated repeats matched. byPerformer groups by the metadata source. leaveOneOut keys identify the omitted recording. Each omission retains 20 repeats and recomputes both summaries without retuning.
* These are separate recordings with previously represented performers. Annotation-derived repeats may be chord tones. The results do not establish accuracy for other instruments, unfamiliar players, real-time use or DAWs.
