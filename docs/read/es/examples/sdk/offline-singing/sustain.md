# Offline singing 0.2 · One vowel across several notes

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sustain.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sustain.md) [![Español](../../../../../images/nav/lang-es.svg)](sustain.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sustain.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sustain.md)

[Español](#es)


[語尾の音高 / Pitch after note-off / Altura al final / 尾音音高](coda.md)

[二声の同期とミックス / Aligned mix / Mezcla sincronizada / 双声部混音](held-duet.md)

[歌手切替と持続母音 / Singer switching / Cambio de voz / 切换歌手](switch.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Projection](../../../../../../sdk/python/src/ostf_sdk/_offline_singing.py) · [One event](../../../../../../examples/sdk/offline-singing/sustain.ostf) · [Three events](../../../../../../examples/sdk/offline-singing/melisma.ostf) · [Comparison](../../../../../../examples/sdk/offline-singing/check_sustain.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さ」の母音を1つのイベントで伸ばし、3音それぞれのピッチカーブで歌います。実験用ホストで `--hold 声部ID 音素イベントID` を必要な数だけ指定します。元のスコアとそのハッシュを保持し、合成要求だけにノート別の音素を生成します。指定しなければ従来通り曖昧な対応を拒否します。

対象は下表のIPA母音で、名前空間と `noteId` がなく、歌詞1単位に固有の対応が必要です。同じクリップの2音以上が指定順に隙間なく並び、両端が母音と一致する場合に限ります。重複指定、ID衝突、未知の対象を合成前に拒否します。下図の時刻は曲頭基準で、WAVの先頭は21000フレームです。

<a id="en"></a>
## English

Use repeatable `--hold VOICE EVENT` to sing one vowel with each note's pitch curve. Only the experimental host request changes. The source bytes and digest remain intact. Without selection an ambiguous assignment still fails. Each listed IPA vowel must have no namespace or noteId and one dedicated single-unit alignment. At least two local gates must be contiguous in the given order and match both vowel boundaries. Duplicate selections, unknown targets and ID collisions fail before engine contact. The diagram uses song time. WAV frame zero corresponds to song frame 21000.

<a id="es"></a>
## Español

Repita `--hold VOICE EVENT` para sostener una vocal con las curvas de cada nota. El anfitrión experimental conserva el archivo y su hash. Sin selección rechaza la ambigüedad. La vocal IPA de la lista debe carecer de espacio de nombres y noteId, con una única alineación de una unidad. Dos o más notas del mismo clip deben ser consecutivas en el orden indicado y coincidir con ambos extremos. Se rechazan selecciones duplicadas, destinos desconocidos e identificadores en conflicto antes de contactar al motor. El WAV empieza en el fotograma 21000 de la canción.

<a id="zh"></a>
## 简体中文

可重复使用 `--hold VOICE EVENT`，让一个元音按每个音符的音高曲线延长。实验宿主仅改变合成请求，保留原文件及其哈希值。未指定时仍拒绝歧义。下列 IPA 元音不能带命名空间或 noteId，且须唯一对应一个歌词单元。同一片段中的至少两个音符须按指定顺序无缝衔接，首尾与元音一致。重复选择、未知目标及标识冲突均在调用引擎前被拒绝。下图以歌曲起点计时，WAV 从第 21000 帧开始。

### IPA · a i u e o ɯ ɑ y ɛ

```text
tick        840      960       1440       1920       2880       3840
48 kHz    21000    24000      36000      60000     108000     156000
BPM         120 ────────────────60 ────────────────────────────────►
source      [ s    )[ a                                            )
request     [ s    )[ sustain.hold.0     | .hold.1    | .hold.2    )
MIDI                 62                   65 +50¢      69 −25¢
```

### PowerShell · Python + Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --inspect --hold voice.lead sustain "$d/sustain.ostf" preview python "$d/continuous.py" --singer extended
python "$d/check_sustain.py" sustain-demo
```

Use a new output directory. Compare `held/duet.wav` and `glide/duet.wav`. The second uses four explicit linear pitch points in `glide.ostf`. No glide is inferred. Inspection and the affected voice report expose `holdExpansions[]` with sourceEventId, symbol, unitId, alignmentId, noteIds, eventIds, ticks and frames. Boundaries are absolute and the last is exclusive. Generated IDs append `.hold.` and a zero-based index. Use these IDs for ipa-choice/1–3. Use the original IDs with ipa-choice/4. Per selection, repeated source event and unit IDs are limited to 1 MiB combined in UTF-8 across the notes.

| Engine | Mono s16le frames including tail | s | WAV vs. three events, both voices |
|---|---:|---|---|
| [continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) extended | 135480 | 3000 frames | identical |
| [harmonic.mjs](../../../../../../examples/sdk/offline-singing/harmonic.mjs) | 135960 | unsupported, 3000 silent frames | identical |

実測は2声の波形と時刻の一致です。滑音版は手書きのカーブを使い、定常部は293.67、359.46、433.69 Hzでした。自然さ、多言語の発音精度、リアルタイム動作は未評価です。

Measured timing and PCM only. The explicit glide yielded 293.67, 359.46 and 433.69 Hz on steady segments. Naturalness, multilingual pronunciation accuracy and real-time operation remain untested.

Se verificaron tiempos y PCM. Con la curva explícita se midieron 293,67, 359,46 y 433,69 Hz en tramos estables. No se evaluaron naturalidad, precisión multilingüe ni tiempo real.

仅验证了时序和 PCM。显式滑音曲线的稳定段测得 293.67、359.46 和 433.69 Hz。未评估自然度、多语言发音准确度或实时性能。
