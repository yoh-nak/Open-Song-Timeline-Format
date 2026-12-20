# Offline singing 0.2 · Per-voice pronunciation files

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voice-choices.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voice-choices.md) [![Español](../../../../../images/nav/lang-es.svg)](voice-choices.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voice-choices.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voice-choices.md)

[Español](#es)


[代替発音の適用 / Apply selections / Aplicar selección / 应用发音选择](selection.md)

[全声部の事前診断 / Preflight / Diagnóstico previo / 合成前检查](preflight.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Lead](../../../../../../examples/sdk/offline-singing/lead-choices.json) · [Harmony](../../../../../../examples/sdk/offline-singing/lower-choices.json) · [Base score](../../../../../../examples/sdk/offline-singing/switch.ostf) · [Example](../../../../../../examples/sdk/offline-singing/check_voice_choices.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Mapping](../../../../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Ranked IPA](ranked.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

同じ歌詞を共有する主旋律とコーラスに、別々の発音設定を読み込めます。「ah」では主旋律が ɑ を、下声が a を優先します。「su」は主旋律が日本語の候補を3音に伸ばし、下声はスペイン語の候補の母音だけを1音で歌います。主旋律を Compact に替えても下声の発音と波形は変わりません。

実験用ホストに `--voice-choices 声部ID ファイル` を声部ごとに指定します。各ファイルはその声部だけの ipa-choice/5 です。共有設定の `--ipa-choices` との併用や声部の重複指定はできません。合成前に `--inspect` で候補ごとの不足音素を調べられます。下表は検証用の発音例です。5言語のタグと音素の受け渡しを検証し、各言語の発音精度や自然さ、実時間動作は評価していません。

<a id="en"></a>
## English

The lead and harmony share lyrics but load separate pronunciation files. For “ah” the lead prefers ɑ and the harmony prefers a. For “su” the lead sustains a Japanese variant across three notes while the lower voice uses only the vowel of a Spanish variant on one note. Changing the lead to compact left the lower decisions and PCM unchanged.

Repeat `--voice-choices VOICE FILE` once per configured voice. Supply a single-voice ipa-choice/5 file. Duplicate bindings and mixing this option with the shared --ipa-choices option fail. Use --inspect to see missing phones for each candidate. The synthetic examples check routing with five language tags. Pronunciation accuracy, perceptual quality and real-time operation were not assessed.

<a id="es"></a>
## Español

La melodía y la armonía comparten letra y usan archivos de pronunciación independientes. Para «ah» la melodía prefiere ɑ y la voz grave a. Para «su» la melodía prolonga una variante japonesa durante tres notas y la voz grave usa solo la vocal de una variante española en una nota. Cambiar la melodía a compact conservó las decisiones y el PCM de la voz grave.

Use `--voice-choices VOICE FILE` una vez por voz configurada con un archivo ipa-choice/5 de esa voz. No se admiten duplicados ni el uso simultáneo de --ipa-choices. Con --inspect se consultan los fonemas ausentes por opción. Se probaron cinco etiquetas de idioma con ejemplos sintéticos. No se evaluaron precisión lingüística, naturalidad ni tiempo real.

<a id="zh"></a>
## 简体中文

主声部和和声共享歌词，但可以分别加载发音文件。“ah”的主声部优先选 ɑ，低声部优先选 a。“su”的主声部将日语候选延长到三个音符，低声部只在一个音符上唱西班牙语候选的元音。将主声部切换为 compact 后，低声部的发音选择和 PCM 保持不变。

每个需配置的声部使用一次 `--voice-choices VOICE FILE`，文件须为该声部专用的 ipa-choice/5。不能重复绑定或同时使用 --ipa-choices。用 --inspect 查看每个候选缺少的音素。示例验证了五种语言标签的路由，未评估发音准确度、自然度或实时性能。

### Measured IPA decisions · 48 kHz

| Unit | Lead · extended | Lead · compact | Lower · extended | Missing from lead rank 1 on compact |
|---|---|---|---|---|
| す | ja · s ɯ | ja · s u | ja · u | ɯ |
| ah | en · ɑ | en · a | en · a | ɑ |
| su | ja · s ɯ ɯ ɯ | ja · s u u u | es · u | ɯ |
| 雨 | zh · y | zh · i | zh · y | y |
| est | fr · ɛ | fr · e | fr · ɛ | ɛ |

```text
su · song frame    102000   108000     124000     140000     156000
lead · extended    [ s      )[ ɯ        | ɯ        | ɯ        )
lower · extended             [ u                              )
```

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_voice_choices.py" voices-demo
python "$d/negotiate.py" --inspect --strict --hold voice.lead a.lead.2 --voice-choices voice.lead "$d/lead-choices.json" --voice-choices voice.lower "$d/lower-choices.json" voices-demo/voices.ostf preview python "$d/continuous.py" --singer extended --soft-s --soft-onset
```

Use a new voices-demo directory. The test adds synthetic IPA variants to switch.ostf in memory and writes voices.ostf. The two JSON files refer to that generated score. Compare both/mix.wav with switched/mix.wav for a lead switch, then switched/mix.wav with edit/mix.wav for the lower “ah” edit. The inspection command uses extended on both voices.

### Host contract

- One nonempty file per configured voice, up to 65536 bytes each. All rows must match the bound voiceId. Missing voices, stale source sequences and cross-voice rows fail before engine contact. Unconfigured voices keep the original events unless a separate map applies.
- Each ranked unit in the inspection and voice report has an ipaCandidates entry. language and unitId identify the source. candidates lists rank, symbols and missingIPA before mapping. candidateRank is one-based or null if no complete candidate is available. A held vowel appears once in the candidate list and once per projected note in ipaDecisions.
- Missing symbols on unused candidates do not block strict rendering. If no candidate is fully supported, the first candidate goes through the existing explicit mapping and diagnostics. See [fallback rules](ranked.md). The global --ipa-choices file remains supported. Score and engine formats are unchanged.
