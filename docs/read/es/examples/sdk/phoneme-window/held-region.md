# measure_held_vibrato · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/held-region.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/held-region.md) [![Español](../../../../../images/nav/lang-es.svg)](held-region.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/held-region.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/held-region.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/region_pitch.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_held_region.py) · [compare_slide_pitch](slide-region.md) · [Vibrato](region-vibrato.md) · [Score](../../../../../../examples/sdk/offline-singing/check_high_join.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · /mi/ · MIDI 79 · 120 → 60 BPM

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_held_region.py build/held-region-demo
```

`measure_held_vibrato(region, voice, event_ids, first_frame, count=64) -> dict`

`measure_held_vibrato(region, "voice.lead", ["vowel.0","vowel.1","vowel.2"], 50400)`

| first_frame | Note boundary | Rate Hz | extended peak cents | compact-wide peak cents |
|---:|---:|---:|---:|---:|
| 50400 | 60000 | 5.32 | 22.47 | 22.46 |
| 86880 | 108000 | 5.30 | 22.60 | 22.59 |

## en

Use a new directory. On an event_plan=True stem, explicitly identify 2–64 consecutive complete notes sustaining one vowel at the same pitch. The host must confirm the sustain. This analysis view never edits PCM or infers a tie from spelling. Gaps, changed units, languages, vowels, MIDI pitches or authored curves raise ValueError. The event plan now includes noteEndFrame and curveId. The fit uses 41–64 observations every 20 ms. Each measured frame retains its own eventId and noteId. The table shows fits across each boundary. All 135480 lead frames matched the unsplit note per singer. Restarted PCM and checkpoint states matched at both boundaries. No pitch changes, listening, DAW or realtime tests.

## ja

新しい出力先を使います。event_plan=True の声部で、ホストが同じ母音を同音高で伸ばすと確認した連続2～64音の音素IDを順に指定します。測定時だけ一続きとして扱い、PCMと元の対応表は変更しません。休符、歌詞単位・言語・母音・音高の変更、手書きカーブ、ノートの欠けがある場合は ValueError です。音素の対応表に noteEndFrame と curveId を追加しました。20ミリ秒間隔で41～64点を測り、各測定点に元の eventId と noteId を残します。表は各境界をまたぐ区間の推定値です。両シンガーで主声部の全135,480フレームが分割前と一致し、両境界から再開した波形と状態も一致しました。音程変更、聴感、実DAW、実時間動作は未検証です。

## es

Use un directorio nuevo. En una pista con event_plan=True indique los eventos de 2 a 64 notas consecutivas completas que el host confirme como una vocal sostenida a la misma altura. La vista de análisis conserva el PCM y los eventos originales. Pausas, cambios de unidad, idioma, vocal o altura y curvas explícitas producen ValueError. El plan añade noteEndFrame y curveId. Se usan 41–64 observaciones cada 20 ms con sus eventId y noteId originales. La tabla muestra los ajustes que cruzan cada límite. Las 135480 muestras de la voz principal coincidieron con la nota sin dividir para ambos cantantes. También coincidieron el PCM y los estados al reanudar desde cada límite. Sin pruebas de cambios de tono, escucha, DAW ni tiempo real.

## zh

使用新目录。对 event_plan=True 的声部，按顺序指定由宿主确认属于同音高持续元音的 2–64 个完整连续音符对应的事件。仅在分析时合并，不修改 PCM 或原始事件。间隙、歌词单元、语言、元音或音高变化及手绘曲线均引发 ValueError。事件信息新增 noteEndFrame 和 curveId。每隔 20 毫秒测量一次，共 41–64 点，保留各点原始 eventId 和 noteId。表中为跨越各边界的拟合结果。两位歌手的主声部全部 135480 帧均与未拆分音符一致。从两个边界恢复的波形及状态也一致。未验证变音、听感、实际 DAW 或实时运行。
