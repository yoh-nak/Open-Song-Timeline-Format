# IPA · さ → /s a/ + /a/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/timed-ipa.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/timed-ipa.md) [![Español](../../../../../images/nav/lang-es.svg)](timed-ipa.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/timed-ipa.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/timed-ipa.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [ɯ → ɑ](curve-links.md) · [ɑ → s](early-release.md) · [OSTF](../../../../../../examples/sdk/offline-singing/duet.ostf) · [Python](../../../../../../examples/sdk/singing/check_timed_ipa.py) · [m/n](nasal-links.md) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Host](../../../../../../examples/sdk/singing/refresh.py) · [2× IPA](../../../../../../examples/sdk/singing/check_timed_edits.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/singing/check_timed_edits.py
python -B -X utf8 examples/sdk/singing/check_project_timing.py
python -X utf8 examples/sdk/singing/check_timed_ipa.py build/timed-ipa24
python -X utf8 examples/sdk/singing/preview.py build/ipa-window --score build/timed-ipa24/lead-in.ostf --tracks lead lower --timed-ipa --frames 10400 3000
```

```python
# examples/sdk/singing
from pathlib import Path
from refresh import PreviewSession
source = Path("../offline-singing/duet.ostf").read_bytes()
pcm, report = PreviewSession().render(source, {"lead":"warm","lower":"bright"}, timed_ipa=True)
assert report["timedIpa"][0]["startFrame"] == 10500
assert report["timedIpa"][0]["vowelFrame"] == 12000
lead, lower = report["timedIpa"]
assert lead["unitId"] == lower["unitId"] == report["timedUnits"][0]["id"]
assert [p["symbol"] for p in lead["phonemes"]] == ["s", "a"]
assert [p["symbol"] for p in lower["phonemes"]] == ["a"]
assert lead["pitchCurve"]["unit"] == "cents"
```

```text
lead-in.ostf     840       900       960          1440      1920 ticks
BPM              120       80                     60
lead             |─────── s ────────|──────── a ──────────|
lower                               |──────── a ──────────|
24 kHz           10500     11250    12375         21375    33375
48 kHz           21000     22500    24750         42750    66750

24 kHz PCM       16875        27375 frames
lead linear      446.35       459.55 Hz
lower step       220.01       233.08 Hz
```

Windows x64 · CPython 3.12.14 · 24 kHz mono PCM16 · 48 kHz [tone.py](../../../../../../examples/sdk/offline-singing/tone.py)

[check_timed_edits.py](../../../../../../examples/sdk/singing/check_timed_edits.py) · 24 kHz · voiceWindows · [startFrame, endFrame)

| edit / 編集 / cambio / 编辑 | lead | lower |
|---|---|---|
| /s/ 10500 → 10875 | [10500, 33375) | ∅ |
| /a/ → /i/ | ∅ | [12375, 33375) |
| text + pronunciation + curve ID | ∅ | ∅ |
| +100 → +50 cents | [10875, 33375) | ∅ |
| − pitchCurve | ∅ | [12375, 33375) |

[project_timing.mjs](../../../../../../examples/sdk/singing/project_timing.mjs) · [check_project_timing.py](../../../../../../examples/sdk/singing/check_project_timing.py) · Windows x64 · Node.js 24.19.0 · CPython 3.12.14

```powershell
python -X utf8 examples/sdk/singing/refresh.py build/timed-ipa24/refresh build/timed-ipa24/lead-in.ostf --tracks lead lower --timed-ipa
node examples/sdk/singing/project_timing.mjs build/timed-ipa24/refresh/000.json 44100
node examples/sdk/singing/project_timing.mjs build/timed-ipa24/refresh/000.json 44100 --frames 19400 257 --wav build/timed-ipa24/refresh/000.wav
python -B -X utf8 examples/sdk/singing/check_preview_window.py
```

120 → 80 → 60 BPM · PPQ 960 · /s/ −119 ticks · absolute frames / 絶対フレーム / cuadros absolutos / 绝对帧

| Hz | /s/ | /a/ × 2 | +50 cents | end |
|---:|---:|---:|---:|---:|
| 24000 | 10512 | 12375 | 21375 | 33375 |
| 44100 | 19317 | 22739 | 39277 | 61327 |
| 48000 | 21025 | 24750 | 42750 | 66750 |
| 96000 | 42050 | 49500 | 85500 | 133500 |

[preview_window.mjs](../../../../../../examples/sdk/singing/preview_window.mjs) · [createPreviewCache](refresh.md) · [check_preview_window.py](../../../../../../examples/sdk/singing/check_preview_window.py) · −119 ticks

| Hz | frames | PCM16LE · 9 × [start, end) | seek |
|---:|---:|---|---|
| 24000 | 177375 | = full | 257 |
| 44100 | 325927 | = full | 257 |
| 48000 | 354750 | = full | 257 |
| 96000 | 709500 | = full | 257 |

`--frames START COUNT [--wav TAKE.wav]` → `window.{startFrame,frameCount,spans,pcm16leBase64?,sourcePcm16leSha256?}`

## en

START and COUNT use destination frames. Each span gives the offset from the window start and phonemeOffset from the phoneme start. The full timeline stays absolute. Add --wav to read the matching 24 kHz mono PCM16 WAV from refresh.py. The reader checks the entire payload against pcm16leSha256 in the trusted report. Regenerate older reports for audio. It returns little-endian PCM in Base64. The offline 48-tap sinc interpolator uses absolute sample positions and zero padding. Filter tails and source rounding can move energy across nominal phoneme bounds. This tests saved playback only. No native synthesis at higher rates, real-time or listening test.

Pass a current trusted refresh.py JSON report with --timed-ipa (file or - for stdin) and a rate from the table. The Node example projects noteStartTick, noteEndTick, phoneme startTick/endTick and pitch point tick from song zero using scoreClock.ppq and tempoChanges. Accumulate exact segment lengths and round once per boundary, ties to even. Invalid tick/frame pairs fail. By default the output is a timing schedule without PCM or cache windows. The separate 12-case test includes 123.456 BPM and both half-frame directions. Transfer remains at 48 kHz.

The example host returns the selected source lyrics and readings in `timedUnits`. Join by `unitId` to `timedIpa` for each voiceId, performanceId, note and MIDI pitch. Use phonemes with absolute frame bounds for the actual IPA, even when a shared reading differs. Optional pitchCurve points use cents relative to the note. derived marks inserted tempo boundaries. Eight full PCM comparisons passed. The 48 kHz comparison covers request data at exactly aligned boundaries only.

The test adds a tempo change at tick 900 to duet.ostf. Its earlier /s/ starts 120 ticks before the clip. The two vowels remain aligned. The Python snippet uses the original tempo map. The 24 kHz host starts at song frame zero. The external timing probe starts at frame 21000 on its 48 kHz clock. The figures show absolute positions and pitch estimated from solo waveforms.

Opt in with `--timed-ipa` or `timed_ipa=True`. The score must pass the offline request reader. Use one voice, performance and clip per selected track and one unit per single-note alignment. A supported IPA vowel starts with the note and may end early. An optional supported consonant occupies 8–150 ms of free time immediately before it. For /m/ or /n/ explicitly joined to the preceding vowel with `--nasal-link`, the minimum is 150 frames (6.25 ms). Its release blends into the vowel. One step or linear cents curve per note, within ±100 cents. Unsupported events, collisions or links across gaps or consonants raise ValueError. Inspect `timedUnits` in the plan and `timedIpa` in the session report. MIDI keeps the note gates and lyrics only for the vocal part. Five windows, three edits and CLI replay matched. No listening, DAW or real-time test.

## ja

START と COUNT は出力側のフレーム単位です。各 span の offset は区間先頭から、phonemeOffset は音素先頭からの経過フレーム数です。全体の時刻表は絶対位置を保ちます。--wav には refresh.py の同じ回の24 kHzモノラルPCM16 WAVを指定します。信頼できるレポートの pcm16leSha256 と全PCMを照合し、区間のリトルエンディアンPCMをBase64で返します。古いレポートで音声を読む場合は再生成してください。48タップのsinc補間は絶対位置を使い、曲外をゼロとします。補間の前後の響きや元の丸めにより音素境界と波形はずれる場合があります。保存音声のオフライン再生を検証しました。高レートでの直接合成、リアルタイム動作、聴感は未検証です。

現行の refresh.py が --timed-ipa で出力した信頼できるJSON（ファイルまたは標準入力の -）と表のレートを指定します。Node例は曲頭からの noteStartTick、noteEndTick、音素の startTick・endTick、ピッチ点の tick を scoreClock の ppq と tempoChanges から換算します。区間を分数で累積し、各境界で一度だけ丸めます。ちょうど半分は偶数側を選び、ティックとフレームの不一致は拒否します。既定の出力は時刻表のみで、PCMやキャッシュ更新区間は含みません。別試験の12条件には123.456 BPMと半フレームの切り上げ・切り下げを含みます。既存の転送は48 kHzのままです。

参照ホストは選択した歌詞と読みを `timedUnits` に返します。`unitId` で `timedIpa` の声部・歌唱データ・ノート・MIDI音高に対応付けます。共通の読みと声部ごとの発音が異なる場合も、実際のIPAと絶対フレーム区間は phonemes で確認できます。任意の pitchCurve はノート音高からの差をセントで表し、テンポ境界の補間点に derived を付けます。全体合成とのPCM比較は8回一致しました。48 kHzとの比較は両方のクロックで正確に表せる時刻の要求データに限ります。

試験では duet.ostf の900ティック目にテンポ変更を追加しました。主旋律の /s/ はクリップの120ティック前から始まり、両声部の母音がそろいます。Python例は変更前のスコアです。24 kHz側は曲頭から、外部の48 kHz計測用エンジンは21000フレーム目から出力します。図は曲頭基準の位置と声部別の波形から推定した音高です。

`--timed-ipa` または `timed_ipa=True` で有効化します。オフライン用の読み取り条件を満たし、選択トラックごとに声部、歌唱演奏、クリップが各1件、歌詞割り当てごとに1音と1歌詞単位が必要です。対応するIPA母音を音符の先頭から割り当て、直前の空き時間に8〜150ミリ秒の子音を1個置けます。直前の母音に `--nasal-link` で接続した /m/・/n/ に限り、下限は150フレーム（6.25ミリ秒）です。子音末尾で母音へ徐々に移ります。音程曲線は各音1本、±100セント以内の段階変化か直線補間です。未対応音、重複、空白・子音をまたぐ母音連結は ValueError になります。元の読みは計画の `timedUnits`、各発音の位置は報告の `timedIpa` で確認できます。MIDIの歌唱トラックにはノートと歌詞を渡します。途中5区間、編集3回、CLIでの再生結果が一致しました。聴感、実DAW、リアルタイムは未検証です。

## es

START y COUNT usan cuadros de destino. offset se mide desde el inicio de la ventana y phonemeOffset desde el fonema. La cronología completa sigue siendo absoluta. Con --wav se lee el WAV PCM16 mono a 24 kHz de la misma toma de refresh.py. Se verifica todo el PCM con pcm16leSha256 del informe de confianza y se devuelve PCM little-endian en Base64. Regenere informes antiguos para leer audio. El interpolador sinc de 48 coeficientes usa posiciones absolutas y ceros fuera de la canción. El filtro y el redondeo pueden desplazar energía fuera de los límites nominales. Solo se probó la reproducción guardada sin conexión. No se evaluaron síntesis nativa a tasas superiores, tiempo real ni escucha.

Use el JSON de confianza actual de refresh.py con --timed-ipa (archivo o - para entrada estándar) y una frecuencia de la tabla. Node calcula noteStartTick, noteEndTick, startTick/endTick de fonemas y tick de tono desde el inicio con ppq y tempoChanges de scoreClock. Acumula fracciones y redondea una vez por límite, con empate al par. Rechaza pares incoherentes. Por defecto devuelve tiempos sin PCM ni ventanas de caché. Las 12 pruebas incluyen 123.456 BPM y ambos sentidos del empate. La transferencia sigue a 48 kHz.

El host devuelve la letra y lectura en `timedUnits`. Enlace por `unitId` con voz, interpretación, nota y altura MIDI de `timedIpa`. Consulte phonemes para el AFI real y sus cuadros absolutos aunque la lectura compartida difiera. La curva opcional pitchCurve usa cents relativos a la nota y derived identifica puntos añadidos por cambios de tempo. Ocho mezclas coincidieron con el PCM completo. A 48 kHz solo se compararon solicitudes con límites exactos en ambos relojes.

La prueba añade un cambio de tempo en el tick 900 de duet.ostf. La /s/ comienza 120 ticks antes del clip y las vocales coinciden. El código Python usa el original. La salida de 24 kHz empieza en cero y la sonda externa de 48 kHz en la muestra 21000. La figura indica posiciones absolutas y alturas estimadas por voz.

Active `--timed-ipa` o `timed_ipa=True`. Se aplican los requisitos del lector sin conexión. Una voz, interpretación y clip por pista seleccionada, una unidad y una nota por asignación. La vocal AFI empieza con la nota y puede terminar antes. Cabe una consonante de 8–150 ms en el espacio anterior, con transición a la vocal. Solo para /m/ o /n/ enlazada a la vocal anterior con `--nasal-link`, el mínimo es de 150 fotogramas (6,25 ms). Una curva lineal o escalonada por nota, ±100 cents. Eventos no admitidos, solapamientos o enlaces sobre pausas o consonantes producen ValueError. Consulte `timedUnits` en el plan y `timedIpa` en el informe. MIDI conserva notas y letra en la pista vocal. Coincidieron cinco intervalos, tres ediciones y la lectura CLI. Sin escucha, DAW ni tiempo real.

## zh

START 和 COUNT 以目标采样率的帧为单位。offset 从窗口起点计算，phonemeOffset 从音素起点计算。完整时间表保留绝对位置。--wav 读取 refresh.py 同次输出的 24 kHz 单声道 PCM16 WAV。用可信报告的 pcm16leSha256 核对全部 PCM，返回 Base64 编码的小端 PCM。读取音频前请重新生成旧报告。48 抽头 sinc 插值使用绝对位置，曲外补零。滤波和源采样舍入可使能量跨越标注边界。仅验证离线读取保存的音频，未验证高采样率直接合成、实时处理或听感。

传入当前 refresh.py 用 --timed-ipa 生成的可信 JSON（文件或标准输入 -）和表中的采样率。Node 通过 scoreClock 的 ppq 和 tempoChanges 从曲首换算 noteStartTick、noteEndTick、音素 startTick/endTick 和音高点 tick。用分数累计时间，每个边界只舍入一次，正好半帧时取偶数。拒绝不一致的 tick 和帧。默认只输出时间表，不包含 PCM 或缓存更新区间。12 组测试包括 123.456 BPM 和半帧的两个舍入方向。原有传输仍为 48 kHz。

示例宿主通过 `timedUnits` 返回歌词与读音，按 `unitId` 关联 `timedIpa` 中的声部、演唱数据、音符和 MIDI 音高。各声部实际采用的 IPA 和绝对帧区间见 phonemes，即使与共享读音不同。可选 pitchCurve 以相对音符的音分表示，derived 标记在速度变化处插入的点。8 次对比均与全量 PCM 一致。48 kHz 仅比对两个时钟均能精确表示边界的请求数据。

测试在 duet.ostf 第 900 tick 增加变速。主声部的 /s/ 提前片段 120 tick 开始，两个声部的元音同步。Python 示例使用原始速度。24 kHz 从曲首输出，外部 48 kHz 测时引擎从第 21000 帧输出。图示为绝对位置及各声部波形的估计音高。

使用 `--timed-ipa` 或 `timed_ipa=True`。需通过离线请求读取检查。每个选定音轨各有一个声部、演唱和片段，每个分配对应一个歌词单元和一个音符。支持的 IPA 元音从音符起点开始，可提前结束，前方空隙可放入一个 8–150 毫秒的辅音，在末尾渐变到元音。仅当通过 `--nasal-link` 连接前一元音与 /m/ 或 /n/ 时，下限为150帧（6.25毫秒）。每音符一条 ±100 音分以内的阶梯或线性曲线。不支持的事件、重叠或跨空隙或辅音的元音连接会触发 ValueError。原始读音见计划的 `timedUnits`，发音位置见报告的 `timedIpa`。MIDI 人声音轨保留音符和歌词。五段区间、三次编辑及 CLI 回读一致。未试听或验证实际 DAW 和实时运行。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
