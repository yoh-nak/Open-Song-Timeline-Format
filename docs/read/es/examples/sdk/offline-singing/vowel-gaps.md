# Offline singing 0.2 · offline-vowel-gaps/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-gaps.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-gaps.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-gaps.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-gaps.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-gaps.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Inspector](../../../../../../examples/sdk/offline-singing/vowel_gaps.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vowel_gaps.py) · [Pitch comparison](compare-pitch.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

合成済みの声部ごとに、母音の途中でPCMが連続してゼロになる区間を調べます。48 kHzで96フレーム（2ミリ秒）以上が対象です。同じ歌詞単位で同じ母音が連続する場合は、ノート境界を越えて測ります。下図では境界の前後48フレームずつを合わせて1件と報告します。音程の測定窓が重なると、比較コマンドはその側の音程を保留します。

試験では主旋律に人工的な無音を挿入しました。未対応の音素は別の一覧に出ます。検査対象がゼロでも検出件数はゼロになるため、checkedVowelFrames も確認してください。通常は完全無音だけを検査します。--level-dips を付けると、前後より18 dB以上小さくなって戻る区間も別に報告します。5ミリ秒単位で測り、下図ではノート境界をまたぐ20ミリ秒の低下を1件として検出しました。区間が測定枠とずれると見逃すことがあります。意図的な強弱や聴感上の不自然さは判定しません。

<a id="en"></a>
## English

Scan rendered stems for exact PCM zeros lasting at least 96 frames (2 ms at 48 kHz). Adjacent occurrences of the same vowel in one lyric unit are scanned together. The diagram shows one run covering 48 frames on either side of a note boundary. An overlapping pitch window withholds the estimate on that side.

The test deliberately inserts silence in the lead. Unsupported events are separate. Check checkedVowelFrames because zero coverage can also yield zero gaps. By default only exact zeros are scanned. Add --level-dips to report brief drops of at least 18 dB relative to both sides. The diagram shows one 20 ms dip across two notes. The 5 ms grid may miss off-grid changes. Cause and audibility are not assessed.

<a id="es"></a>
## Español

Busque ceros consecutivos en las pistas vocales durante al menos 96 muestras (2 ms a 48 kHz). La misma vocal contigua de una unidad de letra se analiza en conjunto. El diagrama muestra un solo silencio con 48 muestras a cada lado del cambio de nota. Si coincide con la ventana de medición, se omite la frecuencia de ese lado.

La prueba introduce silencios en la voz principal. Los fonemas no admitidos figuran aparte. Consulte checkedVowelFrames porque puede no haber muestras evaluables. Por defecto solo se buscan ceros. Con --level-dips se indican también caídas breves de al menos 18 dB respecto a ambos lados. El diagrama muestra una caída de 20 ms entre dos notas. La resolución de 5 ms puede omitir cambios desalineados. No se evalúan la causa ni la audibilidad.

<a id="zh"></a>
## 简体中文

逐声部检查母音中连续为零的 PCM，最短为 96 帧（48 kHz 下为 2 毫秒）。同一歌词单元中相邻的相同母音可跨音符合并检测。下图中音符边界两侧各 48 帧，共计一次。测量窗口与静音重叠时，暂停该侧的音高估算。

测试在主旋律中人为插入静音。不支持的音素单独列出。请同时查看 checkedVowelFrames，未检测到可用母音也可能返回零条记录。默认只检测完全静音。加上 --level-dips 可单独报告相对前后降低至少 18 dB 又恢复的区间。下图中跨两个音符的 20 毫秒衰减只记录一次。以 5 毫秒为单位测量，未对齐的衰减可能漏检。工具不判断原因或听感。

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "vowel-gap-demo"
python "$d/check_vowel_gaps.py" $r
python "$d/vowel_gaps.py" "$r/injected"
python "$d/compare_pitch.py" "$r/clean" "$r/injected" voice.lead 30000 54000 96000
```

Start with a new directory. The first command saves gaps.json and comparison.json. It inserts zeros into a local Node.js probe reply before latency compensation. The Python lower stem is unchanged. The two readers verify local render receipts, require no engine command and do not edit the WAVs.

```text
Song frame       59952         60000         60048
Note             lead.0        │ lead.1
Event            held.0        │ held.1
PCM              ├── 48 zeros ─┼── 48 zeros ─┤
WAV frame        38952         39000         39048
```

| Injected song interval | Frames | Result |
| --- | ---: | --- |
| [29952, 30048) | 96 | internal |
| [42000, 42095) | 95 | below threshold |
| [59952, 60048) | 96 | internal, two note IDs |
| [95000, 95480) | 480 | internal |

### Host contract

- The report includes sourceSha256, rateHz, minimumFrames and voices. Each voice has voiceId, engineId, requestId, body pcm, checkedVowelFrames, unsupported and gaps. Only supported, unnamespaced IPA a, i, u, e, o, ɯ, ɑ, y and ɛ count. A change of unit or symbol, another event or a rest breaks the span. Padding and release outside phonemes are excluded.
- Gap fields include unitId, symbol, frameCount and overlapping events with eventId and noteId. The half-open interval [startFrame, endFrame) uses song time. Subtract pcm.startFrame for [wavStartFrame, wavEndFrame). The host already removed latency.
- kind is internal, leading, trailing or whole relative to the contiguous vowel span. A report describes observed samples only. It makes no routing or synthesis changes.
- The comparison command returns uncertain with reason vowel-silence and the overlapping gaps instead of a frequency for that side. An unsupported event still takes precedence. The 30000 and 96000 probes withheld the injected side. At 54000 both estimates matched. The fixed threshold is an example setting, independent of the OSTF specification.

<a id="levels"></a>
### --level-dips · [check_level_dips.py](../../../../../../examples/sdk/offline-singing/check_level_dips.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "level-demo"
python "$d/check_level_dips.py" $r
python "$d/vowel_gaps.py" --level-dips "$r/attenuated"
```

Use a new directory. The fixture attenuates the Node.js lead before latency compensation. Compare clean/0.wav with attenuated/0.wav and levels.json. The lower stem uses the Python test engine.

```text
Song frame      59520         60000         60480
Note            lead.0        │ lead.1
Level       ────┐             │             ┌────
                └────── 29.87 dB drop ──────┘
WAV frame       38520         39000         39480
```

| Song frames | Applied | Measured |
| --- | ---: | ---: |
| [29760, 30240) | −24 dB | 22.97 dB drop |
| [59520, 60480) | −30 dB | 29.87 dB drop |
| [96000, 96480) | −12 dB | below threshold |
| [120000, 120480) | digital silence | gaps only |

- Opting in adds levelDipSettings and each voice’s levelDips. Default output and pitch comparison are unchanged. Locations follow the same half-open frame and event conventions as gaps.
- Starting at each supported vowel span, use non-overlapping 240-frame blocks. Discard an incomplete final block. Calculate RMS after removing each block’s mean, relative to 32768. A candidate contains 1–8 consecutive blocks with nonzero variation. Require two complete neighboring blocks on each side within the same span.
- referenceDbfs is the quietest of those four neighbors (at least −50 dBFS). peakBlockRmsDbfs is the loudest block inside the candidate. Their difference is dropDb, at least 18 dB. An overlapping exact gap takes precedence. Measured depth compares local blocks, so it can differ from the applied gain.
- These example thresholds favor brief dips with recovery. Off-grid changes can be missed or have rounded boundaries. The scan cannot distinguish intended dynamics from an engine fault. No audio is repaired.
