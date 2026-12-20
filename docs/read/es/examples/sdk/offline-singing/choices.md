# Offline singing 0.2 · IPA alternatives

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/choices.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/choices.md) [![Español](../../../../../images/nav/lang-es.svg)](choices.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/choices.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/choices.md)

[Español](#es)


[声部別の発音設定 / Per-voice IPA / IPA por voz / 分声部发音](voice-choices.md)

[歌手別の発音候補 / Ranked IPA / Opciones IPA / 发音候选](ranked.md)

[歌手切替と持続母音 / Singer switching / Cambio de voz / 切换歌手](switch.md)

[音素の分割と統合 / Explicit timing / Duración de fonemas / 音素时间分配](timing.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Score](../../../../../../examples/sdk/offline-singing/variants.ostf) · [Choices](../../../../../../examples/sdk/offline-singing/choices.json) · [Singer map](../../../../../../examples/sdk/offline-singing/compact.json) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_choices.py)

<a id="ja"></a>
## 日本語

同じ「ah」を上声はスペイン語の a、下声は英語の ɑ で歌います。「su」は上声だけ日本語の s ɯ に変更します。下声には母音の発音区間しかないため、下声の u はそのまま残します。元のスコアを書き換えず、別ファイル choices.json で声部と歌詞単位を指定します。

リポジトリ直下から実行します。最初は Compact に送る音素を事前確認し、次に Extended で書き出します。最後の試験が作る comparison/written/duet.wav と comparison/selected/duet.wav で変更前後を比較できます。出力には新しいフォルダーを指定してください。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --inspect --ipa-choices "$d/choices.json" --ipa-map "$d/compact.json" "$d/variants.ostf" unused python "$d/continuous.py" --singer compact
python "$d/negotiate.py" --strict --ipa-choices "$d/choices.json" "$d/variants.ostf" selected python "$d/continuous.py" --singer extended
python "$d/check_choices.py" comparison
```

| 歌詞・声部 | スコアの音素 | 選択した候補 | Extended への要求 | Compact への要求 |
|---|---|---|---|---|
| ah 上声 | ɑ | es · a | a | a |
| ah 下声 | ɑ | en · ɑ | ɑ | a |
| su 上声 | s u | ja · s ɯ | s ɯ | s u |
| su 下声 | u | 指定なし | u | u |

report.json の ipaDecisions に元の音素 source、選択した音素 selected、送信した音素 requested が残ります。選択の理由 selection とシンガー向けの変換理由 action は別々です。入力の言語を自動推定しません。Compact は一部の母音を近似するため、選択した発音の差が残らない場合があります。

<a id="en"></a>
## English

Use the commands above from the repository root. The example compares the same score and singer before and after choosing alternatives. This is an optional host policy for the existing [0.2 transport](negotiation.md). No OSTF or public SDK declaration changes. The score uses the inherited Core lyricUnit.phonetics and vocalPhonetics definitions. A preferred variant applies only within its alphabet and language.

### Selection contract

- Supply a separate JSON file up to 65536 bytes with format ipa-choice/1 and a choices array. Each row identifies one voiceId and unitId. Match the exact language tag against unnamespaced IPA variants in that unit. If symbols is present, it must identify exactly one complete authored token array. Otherwise use the one preferred variant in that language or its only candidate. Never select by array order. To override the example's preferred English ɑ, add `"symbols":["a"]` to the voice.lower row.
- eventIds and sourceSymbols must match all current unnamespaced IPA events for that voice and unit, in source-time order. Replace one symbol per existing event. IDs and token lists guard against changed membership, order or original sounds. This does not freeze absolute timing. The current score supplies note gates, event times and curves. Unselected units retain their timed events.
- Reject unknown targets, duplicate rows or keys, ambiguous choices, mismatched sequences and different token counts before contacting engines. No event splitting or silent timing inference. Without --ipa-choices, the previous selection behavior remains unchanged.
- Apply the [optional singer map](mapping.md) after selection using the selected language. --strict requires every resulting event to be supported. Inspect ipaDecisions in the plan or report. Selected events include selected and selection (explicit, preferred or unique). source is always the original timed symbol. requested is the engine input. The request retains the original units and source digest. Only projected sounds affect the render cache for an unchanged score and engine. Keep both policy files for reproducibility.
- Windows checks on the synthetic profiles verified unchanged notes, gates, curves, unit alternatives and nonzero output within all 12 event windows. Changing the upper voice reused the lower stem. Both WAVs matched full renders. Removing the choices restored the original mix byte for byte. These tests do not establish language fluency, intelligibility, tone synthesis, commercial engine support or real-time performance.

<a id="es"></a>
## Español

Elija la pronunciación por voz y unidad de letra en choices.json. La voz superior usa a para «ah» y la inferior mantiene la variante inglesa preferida ɑ. La selección explícita precede a las aproximaciones de cada cantante. El informe conserva el símbolo original, el elegido y el enviado. Si la secuencia no cabe en los intervalos existentes, el proceso se detiene antes de llamar al motor. Las dos pistas coincidieron con la síntesis completa. No se evaluó la naturalidad.

<a id="zh"></a>
## 简体中文

通过 choices.json 按声部和歌词单元选择发音。「ah」的高声部选择西班牙语 a，低声部保留英语首选音 ɑ。先选择发音，再根据歌手支持的音素进行近似替换。报告分别记录原始、选定和实际发送的音素。若音素数量与原有时间区间不匹配，主机会在调用引擎前停止。两个声部均与完整合成逐字节一致。未评估自然度或声调。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
