# render_score_region · event_plan=True · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/region-events.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/region-events.md) [![Español](../../../../../images/nav/lang-es.svg)](region-events.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/region-events.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/region-events.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_events.py) · [noteEndFrame / curveId](held-region.md) · [noteMidi / measure_region_pitch](region-pitch.md) · [Region](score-region.md) · [Journal](saved-batch.md) · [Languages](language-limits.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · [59999, 108001)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_region_events.py build/region-events-demo
```

`region["stems"][voiceId]["events"]` → `list[dict]` · `audit["lyricUnits"]` ↔ `unitId`

| voiceId | unitId | symbol | savedToken.symbol | requestedIPA | offsetFrames | frameCount |
|---|---|---|---|---|---:|---:|
| voice.lead | u.1 | o | A | ɑ | 1 | 42000 |
| voice.lower | u.1 | o | a | a | 1 | 48000 |
| voice.lead | u.2 | s | s | s | 42001 | 6000 |
| voice.lead | u.2 | a | i | i | 48001 | 1 |

## en

Pass event_plan=True to display overlapping events above each DAW stem. For a reviewed request use pitch_plan=True during review. Original startFrame and endFrame are absolute. offsetFrames and frameCount describe only the returned audio. scorePitchSegments uses absolute frames clipped to the region and note. It describes targets, not measured pitch. savedToken gives alphabet, symbol, origin and journal index (null for a single edit). Missing selections and ambiguous languages remain null. A rejected English /ɑ/ identified the lead, original o and manual X-SAMPA A before synthesis. Both stems and mix matched full WAV slices. The Spanish candidate came from a fixture dictionary. No listening, DAW or realtime evaluation.

## ja

DAWの声部ごとに区間内の音素を表示するには event_plan=True を指定します。事前確認の際は pitch_plan=True を指定してください。startFrame と endFrame は音素全体の絶対位置、offsetFrames と frameCount は返却音声内の位置と長さです。scorePitchSegments は指定区間とノートに重なるスコア上の目標音程を絶対フレームで示し、実測音程は含みません。savedToken は表記、記号、由来、編集番号を示します。単一編集の番号、未選択の候補、未確定の言語は null です。英語の /ɑ/ を制限した場合、合成前に主声部、原記号 o、手動指定した X-SAMPA の A を特定しました。両声部とミックスは全体合成の切り出しと一致しました。スペイン語候補は試験辞書由来です。試聴、実DAW、実時間動作は未評価です。

## es

Use event_plan=True para mostrar los eventos de cada pista y pitch_plan=True en la revisión previa. startFrame y endFrame son absolutos. offsetFrames y frameCount indican la posición y longitud dentro del audio devuelto. scorePitchSegments contiene objetivos de tono en fotogramas absolutos limitados a la región y a la nota. savedToken indica alfabeto, símbolo, origen e índice (null para una edición individual). Las selecciones ausentes y los idiomas ambiguos quedan en null. Al bloquear /ɑ/ en inglés se identificaron la voz principal, o original y A manual en X-SAMPA antes de sintetizar. Las pistas y la mezcla coincidieron con los WAV completos recortados. La opción en español proviene de un diccionario de prueba. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用 event_plan=True 显示各声部在区间内的音素，预审时使用 pitch_plan=True。startFrame 和 endFrame 是完整音素的绝对位置。offsetFrames 和 frameCount 是返回音频中的相对位置和长度。scorePitchSegments 按绝对帧给出区间与音符交集内的目标音高，不代表实测音高。savedToken 包含标记体系、符号、来源及编辑索引，单次编辑的索引为 null。未选择的候选和不明确的语言保留 null。限制英语 /ɑ/ 后，合成前即定位主声部、原符号 o 和手动输入的 X-SAMPA A。两条分轨及混音与完整 WAV 的相应片段一致。西班牙语候选来自测试词典。未评估听感、实际 DAW 或实时运行。
