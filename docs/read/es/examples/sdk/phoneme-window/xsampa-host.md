# X-SAMPA → IPA → WAV · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/xsampa-host.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/xsampa-host.md) [![Español](../../../../../images/nav/lang-es.svg)](xsampa-host.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/xsampa-host.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/xsampa-host.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [render_score_region](score-region.md) · [saved_pronunciation](saved-pronunciation.md) · [Batch](saved-batch.md) · [frame_moves](frame-boundaries.md) · [eventId / releaseId](frame-pickups.md) · [reviewSha256](singer-pitch-review.md) · [Test](../../../../../../examples/sdk/phoneme-window/check_xsampa_host.py) · [pitch_edit](pitch-edit.md) · [shared-edge/1](joint-edit.md) · [offline-singer/1](bound-singer.md) · [formant-bank/1](formant-bank.md) · [n · 36](../../../../../../examples/sdk/phoneme-window/check_xsampa_nasal.py) · [MIDI 60–74 · 96](nasal-range.md) · [PCM](../offline-singing/delayed-nasal.md) · [IPA / X-SAMPA](https://www.kreativekorp.com/miscpages/ipa/ipa-x.html) · [OSTF](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [IPA ↔ X-SAMPA](timed-notation.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_xsampa_host.py
python -B examples/sdk/phoneme-window/check_xsampa_switch.py
python -B examples/sdk/phoneme-window/check_xsampa_choice.py
python -B examples/sdk/phoneme-window/check_xsampa_boundaries.py
python -B examples/sdk/phoneme-window/check_xsampa_rest.py
python -B examples/sdk/phoneme-window/check_xsampa_vibrato.py
python -B examples/sdk/phoneme-window/check_delayed_vowel.py
```

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path("../offline-singing").resolve()))
from xsampa_host import prepare, render

source = Path("../offline-singing/mixed.ostf").read_bytes()
assert prepare(source)[0] == source
```

`render(source, dest, default, routes=None, *, reuse=None, inspect_only=False, ipa_map=None, voice_choices=None, boundaries=None, start_frame=None, pitch_plan=False) → (reports | None, audit)`

Windows x64 · CPython 3.12.14 · OSTF 6.0.0 · 120 → 60 BPM · 48 kHz mono s16le

| X-SAMPA | s | a | i | M | A | t | m | n | e | o | y | E |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IPA | s | a | i | ɯ | ɑ | t | m | n | e | o | y | ɛ |

[e / o · 10 events](tuned-vowels.md)

| WAV | voice | startFrame | frameCount | SHA-256 · IPA = X-SAMPA |
|---|---|---:|---:|---|
| 0.wav | extended | 21000 | 231480 | 7fc5502f86adef03293482c94ce7fe501c42ffd21c54cc3ecb32f5328d2c4d89 |
| 1.wav | compact-wide | 21000 | 231480 | 2673dce3aae7deaef8aad572a002073d3707c1448d7f9541998f1fa66f8239ee |

[Test](../../../../../../examples/sdk/phoneme-window/check_xsampa_switch.py) · [ipa-map/1](../../../../../../examples/sdk/offline-singing/compact.json) · voice.lower · extended → compact

| language | source | IPA | compact |
|---|---|---|---|
| ja | M | ɯ | u |
| en | A | ɑ | a |
| zh | y (IPA) | y | i |
| fr | E | ɛ | e |

[ipa-choice/5](../../../../../../examples/sdk/phoneme-window/check_xsampa_choice.py) · voice.lower · a.lower.4 · E → ɛ → /a/ · 48 kHz

```json
{"format":"ipa-choice/5","choices":[{"voiceId":"voice.lower","unitId":"u.4","language":"fr","eventIds":["a.lower.4"],"sourceSymbols":["ɛ"],"candidates":[["ɛ"],["a"]]}]}
```

| /e/ → /a/ | startFrame | endFrame (exclusive) |
|---|---:|---:|
| a.lower.4 | 204000 | 252000 |
| replacedFrames | 202560 | 252480 |
| pcmDifference · 49884 | 202567 | 252476 |

[Test](../../../../../../examples/sdk/phoneme-window/check_xsampa_boundaries.py) · [boundaries](boundaries.md) · voice.lead · tempo 120 → 60 BPM @ tick 2700

| event | tick | frame | ms |
|---|---|---|---:|
| /s/ | [2760, 2880) | [70500, 76500) | 125 |
| /s/ → | [2640, 2880) | [66000, 76500) | 218.75 |
| /i/ → /a/ | [2880, 3840) | [76500, 124500) | 1000 |

[Test](../../../../../../examples/sdk/phoneme-window/check_xsampa_rest.py) · [v3](short-rest.md) · 120 → 60 BPM @ tick 2736 · start_frame=12000 · 208080 frames

| voice.lead | /ɑ/ end | /s/ start | /i/ start | silent frames |
|---|---:|---:|---:|---:|
| base | 69600 | 71600 | 75600 | 2000 |
| release | 68000 | 71600 | 75600 | 3600 |
| release + pickup | 68000 | 69200 | 75600 | 1200 |

[Test](../../../../../../examples/sdk/phoneme-window/check_xsampa_vibrato.py) · [Vibrato](../offline-singing/phrase-depth.md) · 120 → 60 BPM · sí · 48 kHz

| /s/ startFrame | /i/ startFrame | lead 160 ms · first modulation | lower 320 ms · first modulation | lead · first PCM Δ |
|---:|---:|---:|---:|---:|
| 70500 | 76500 | 84181 | 91861 | 84359 |
| 66000 | 76500 | 84181 | 91861 | 84298 |

[Test](../../../../../../examples/sdk/phoneme-window/check_delayed_vowel.py) · /s/ [69000, 75000) → /i/ [75000, 114000) · MIDI 72 [72000, 114000) · 120 → 60 BPM @ 78000

| frame | score · cents | PCM · cents |
|---:|---:|---:|
| 76800 | 60 | 60.466 |
| 81000 | 37.5 | 37.645 |
| 87000 | 12.5 | 12.565 |
| 99000 | 0 | −0.093 |

## en

The shared table now accepts n. Uppercase N remains unmapped. The 36 timed events round-tripped exactly, including six n events. Both paths matched for all 686,880 PCM frames with extended. No product import tested.

Each eventLinks row includes signed noteOffsetFrames and scorePitchSegments clipped to the intersection of phone and resolved note. Ranges are half-open. firstCents and lastCents refer to the first and last included frames. No overlap gives an empty list. These are score targets even on unvoiced consonants. The table uses 30 ms PCM windows on a written bend. In a separate take without a curve, automatic vibrato first moved at frame 82681, 160 ms plus one frame after the vowel. The first PCM difference from zero depth was at 82816.

With pitch_plan=True, each voice report includes offline-pitch-plan/1. The notation audit links eventLinks to lyricUnits by unitId and preserves sourceNoteId (null for this /s/) separately from resolvedNoteId. requestedIPA is the requested phone, including in a refusal. inspect_only=True returns plans without writing audio. Automatic vibrato is measured separately from score curves. PCM Δ compares each take to its own zero-depth control. A MIDI 72 → 74 change resumed at frame 48000 and matched fresh stems and mix.

Set start_frame to an integer from zero through the earliest note or phoneme. It must match startFrame in v2/v3 edits. outputByVoice records the fixed placement. Starting 9000 frames earlier added only silence to both stems and the mix. In the v3 trial the lower voice continued through each lead rest. After both edits, the rebuilt lead and reused lower voice matched a fresh mix and stems.

Bind boundaries.sourceSha256 to the original bytes. This version 1 test changes /si/ to /sa/ for editing only. With fixed timing, the host rendered part of the lead. Moving /s/ across the tempo change rebuilt the lead and reused the lower voice. Both runs matched fresh WAVs. The vowel onset stayed fixed. The audit separates original, IPA projection and timed render hashes.

Pass voice_choices as voice IDs mapped to ipa-choice/5 JSON bytes. Register both candidates in the unit first. The example adds /a/ for testing. Use the converted IPA sequence in sourceSymbols. Compact selected the second candidate instead of the default /e/ approximation. The lead was reused. The partial lower render and mix matched fresh WAVs. This deliberate vowel change tests editing only.

Without a map, inspect UnsupportedPhonemes.notation for original symbols and voice IDs. Pass ipa_map as trusted ipa-map/1 bytes to allow the four lossy substitutions above. Preview with inspect_only=True. The saved audit matched the preview, the lead was reused and the rebuilt lower voice and mix matched fresh WAVs.

Pass Core bytes, a new output path and trusted command arrays per voice. Only timed events are projected. Lyrics and candidates stay intact. Unknown notation returns no reports and diagnostics before engine launch. Missing singer phones raise UnsupportedPhonemes. notation.json binds original and render inputs separately. Twelve events produced identical stems and mix. Keeping the first consonant in IPA reused both stems. No listening, DAW or realtime test.

## ja

共通表に n を追加しました。大文字の N は未対応として診断します。n を6件含む36音素の時刻付きデータが往復で一致し、extended では直接IPAを渡した場合と全686,880フレームが一致しました。製品での読み込みは未検証です。

eventLinks の noteOffsetFrames は音素開始からノート開始を引いたフレーム数です。scorePitchSegments は音素と割り当て先ノートが重なる区間に限定し、重なりがなければ空配列です。終了位置は含めず、firstCents と lastCents は区間内の先頭と末尾の値です。無声子音でもスコア上の目標値を示します。表は手書きカーブを30ミリ秒の窓で測った結果です。カーブなしの別試験では、母音開始160ミリ秒後の次のフレーム（82681）から揺れが始まり、深さ0％との波形差は82816で初めて現れました。

pitch_plan=True で声部別レポートに offline-pitch-plan/1 を含めます。変換記録の eventLinks と lyricUnits は unitId で対応します。原本の sourceNoteId（今回の /s/ は null）と割り当て後の resolvedNoteId を区別します。requestedIPA は拒否時も含めて要求した記号です。inspect_only=True で音声を書き出さず確認できます。自動ビブラートはスコアのカーブと別に測定し、PCM Δ は各条件で深さ0％と比較した最初の差です。MIDI 72→74 の変更時は48000フレーム目から再開し、両声部とミックスが新規合成と一致しました。

start_frame は0から最初のノートまたは音素の早い方までの整数で指定し、版2・3の編集では startFrame と一致させます。固定時は outputByVoice に声部ごとの配置を記録します。開始を9000フレーム早めると両声部とミックスの先頭に無音だけが加わりました。版3では主旋律の休符中も下声が続き、両端の調整後に下声を再利用した結果は両声部・ミックスとも新規合成と一致しました。

boundaries.sourceSha256 に原本バイト列のハッシュを指定します。版1の試験では編集確認用に /si/ を /sa/ に変更しました。時刻を保った母音変更では主旋律を部分合成し、テンポ変更をまたいで /s/ を早めると主旋律全体を再合成して下声を再利用しました。どちらも新規合成のWAVと一致し、母音の開始位置を維持しました。原本、IPA変換後、時刻編集後のハッシュを別々に記録します。

voice_choices に声部IDをキー、ipa-choice/5 のJSONバイト列を値として渡します。先に歌詞単位に両候補を登録し、sourceSymbols には変換後のIPAを指定します。試験用に /a/ を追加すると、compact は通常の近似音 /e/ に代えて第2候補 /a/ を選択しました。主旋律を再利用し、下声の差分合成とミックスが全体再合成と一致しました。母音変更は編集試験用です。

変換表がない場合は UnsupportedPhonemes.notation で元の記号と声部IDを確認します。上表の発音の変化を許容する場合に限り、ホストが承認した ipa-map/1 のバイト列を ipa_map に渡します。inspect_only=True の事前確認と保存記録が一致し、主旋律を再利用して再合成した下声とミックスは全体を再合成したWAVに一致しました。

Coreのバイト列、新規出力先、ホストが信頼する声部別コマンド配列を渡します。時刻付きイベントだけを変換し、歌詞と候補は維持します。表記が未対応なら起動前に診断を返し、シンガーの音素不足は UnsupportedPhonemes で通知します。notation.json に原本と合成入力のハッシュを別々に残します。12件で両声部とミックスが一致し、最初の子音をIPAに戻しても両声部を再利用できました。試聴、実DAW、実時間は未検証です。

## es

La tabla común admite n. N mayúscula sigue sin asignación. Los 36 eventos con tiempo, incluidos seis con n, se conservaron en ambos sentidos. Con extended coincidieron los 686 880 cuadros PCM. No se probó la importación en productos.

En eventLinks, noteOffsetFrames es el inicio del fonema menos el de su nota. scorePitchSegments contiene solo la intersección o una lista vacía. El fin es exclusivo. firstCents y lastCents corresponden a la primera y última muestra incluidas. Son objetivos de la partitura incluso en consonantes sordas. La tabla usa ventanas de 30 ms con curva escrita. Sin curva, la modulación empezó en 82681, una muestra después de 160 ms desde la vocal. La primera diferencia respecto a profundidad cero apareció en 82816.

Con pitch_plan=True cada voz informa offline-pitch-plan/1. unitId une eventLinks y lyricUnits. sourceNoteId (null para /s/) conserva la asignación original y resolvedNoteId la resuelta. requestedIPA indica el símbolo solicitado incluso ante un rechazo. inspect_only=True permite revisar sin guardar audio. El vibrato automático se midió aparte de las curvas escritas. PCM Δ compara cada toma con profundidad cero. El cambio MIDI 72 → 74 se reanudó en 48000 y coincidió con las pistas y mezcla nuevas.

Use un start_frame entero entre cero y el primer inicio de nota o fonema. Debe coincidir con startFrame en v2/v3. outputByVoice registra la posición fija. Adelantar 9000 muestras solo añadió silencio a las voces y la mezcla. En v3 la voz grave continuó durante las pausas de la principal. Tras ambos cambios, reutilizar la voz grave produjo pistas y mezcla idénticas a las nuevas.

Vincule boundaries.sourceSha256 a los bytes originales. En la prueba de versión 1 se editó /si/ a /sa/ manteniendo los tiempos y se sintetizó parte de la voz principal. Adelantar /s/ a través del cambio de tempo regeneró la voz principal y reutilizó la grave. Ambos resultados coincidieron con WAV nuevos sin mover el inicio vocálico. Se registran tres huellas para original, IPA y edición temporal.

En voice_choices asocie cada voz con bytes JSON ipa-choice/5. Registre ambos candidatos en la unidad y use IPA convertido en sourceSymbols. Para probar la edición se añadió /a/. Compact eligió la segunda opción en lugar de la aproximación /e/. Se reutilizó la voz principal. La síntesis parcial de la voz grave y la mezcla coincidieron con la síntesis completa.

Sin mapa, UnsupportedPhonemes.notation indica los símbolos originales y las voces. Pase los bytes autorizados de ipa-map/1 en ipa_map para permitir las cuatro aproximaciones. El registro coincidió con inspect_only=True. Se reutilizó la voz principal y la voz grave y la mezcla coincidieron con la síntesis completa.

Pase los bytes Core, una ruta nueva y comandos de confianza por voz. Solo se convierten eventos temporizados. Se conservan letra y candidatos. Una notación desconocida devuelve diagnósticos antes del arranque. Si faltan fonemas del cantante se lanza UnsupportedPhonemes. notation.json distingue los dos archivos por sus huellas. Coincidieron las dos voces y la mezcla con 12 eventos. Se reutilizaron ambas voces al dejar la primera consonante en IPA. Sin escucha, DAW ni tiempo real.

## zh

共用表新增 n，大写 N 仍报告为未映射。36 个带时间的音素事件含 6 个 n，往返一致。使用 extended 时与直接输入 IPA 的全部 686,880 帧 PCM 一致。未测试产品导入。

eventLinks 的 noteOffsetFrames 等于音素起点减去音符起点。scorePitchSegments 仅包含两者重叠区间，无重叠时返回空数组。终点不包含在内，firstCents 和 lastCents 表示区间内首尾帧的值。清辅音处仍表示歌曲目标音高。表中手绘曲线使用 30 毫秒窗口测量。无曲线的另一测试中，调制从元音开始 160 毫秒后一帧（82681）起生效，首次与零深度波形不同的是第 82816 帧。

pitch_plan=True 时各声部返回 offline-pitch-plan/1。通过 unitId 关联 eventLinks 和 lyricUnits。sourceNoteId 保留原始值（此次 /s/ 为 null），resolvedNoteId 为分配后的音符。requestedIPA 即使被拒绝也表示请求值。inspect_only=True 可在不写音频时查看。自动颤音独立于曲线测量，PCM Δ 与各自零深度对照比较。MIDI 72 → 74 从第 48000 帧恢复，与完整合成的两声部及混音一致。

start_frame 为从零到最早音符或音素起点的整数，须与版本 2、3 的 startFrame 相同。outputByVoice 记录固定位置。起点提前 9000 帧后，两声部与混音只在开头增加静音。版本 3 中主声部停顿时低声部继续演唱。两端调整后复用低声部，两个声部与混音均与重新合成一致。

boundaries.sourceSha256 绑定原始字节。版本 1 测试将 /si/ 改为 /sa/，保持时刻并局部合成主声部。把 /s/ 提前至变速点之前时，重建主声部并复用低声部。两次结果均与重新合成的 WAV 一致，元音起点不变。分别记录原文、IPA 转换和时间编辑后的哈希。

voice_choices 将声部 ID 映射到 ipa-choice/5 JSON 字节。先在歌词单元登记两个候选，sourceSymbols 使用转换后的 IPA。为测试编辑而加入 /a/。compact 选中第二候选 /a/，替代原近似音 /e/。主声部复用，低声部增量合成和混音与完整合成一致。

无映射时可在 UnsupportedPhonemes.notation 查看原始符号与声部 ID。仅在接受表中四项近似时，通过 ipa_map 传入主机认可的 ipa-map/1 字节。记录与 inspect_only=True 预览一致。复用主声部后，重新合成的低声部和混音与完整合成结果一致。

传入 Core 字节、新输出路径和主机信任的分声部命令数组。只转换定时事件，保留歌词与候选。未知标记在启动前返回诊断，歌手缺少音素则抛出 UnsupportedPhonemes。notation.json 分别记录原始输入与合成输入的哈希。12 个事件的两条音轨及混音均一致。首个辅音保留 IPA 时复用了两条音轨。未验证听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
