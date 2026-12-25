# PDF → OSTF Core · recognition review

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/score-recognition/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/score-recognition/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/score-recognition/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/score-recognition/README.md)


[OSTF → PDF · 楽譜PDF書出 · Exportar PDF · 导出乐谱](../score-pdf/README.md)

[JSON interface and limits](../../../sdk/score-recognition/README.md) · [Vector PDF](../../../../../../examples/sdk/score-recognition/study.pdf) · [Synthetic scan PDF](../../../../../../examples/sdk/score-recognition/scan.pdf) · [Readers](../../../../../../examples/sdk/score-recognition/readers.py) · [Checks](../../../../../../examples/sdk/score-recognition/verify.py)

**日本語**　自作の2小節を図形と画素から別々に読み取ります。第1小節の第3拍は休符です。テストで第4拍を未読にし、第1拍の♯に別候補を加えます。両方を確認・修正すると、同一のCoreスコア候補が得られます。実機スキャンの精度は未検証です。

**English** · The two readers extract the same original study from paths and pixels. Beat 3 is a rest. Tests remove beat 4’s note and add a competing reading for the first sharp. Resolving both gives identical Core bytes. No physical scanner was tested.

**Español** · Los lectores extraen la misma melodía de trazados y píxeles. El tercer pulso es un silencio. La prueba omite la cuarta nota del primer compás en su posición de pulso 4 y añade una alternativa al primer sostenido. Al revisar ambos casos se obtienen los mismos bytes de Core. No se probó un escáner físico.

**简体中文** · 两个读取器分别从矢量路径和像素识别这段原创旋律。第一小节第三拍是休止符。测试模拟漏读第四拍，并为第一个升号添加另一种候选。确认并修正两处后，Core 候选文件逐字节一致。未测试实体扫描仪。

Machine-assisted reading notes · 機械支援による説明 · Traducción asistida · 机器辅助说明

~~~text
             1      2      3      4   |   1      2      3      4
source      F♯4    F4     rest   F4   |  F4     B♭4    B♮4    G4
review      ♯/♮    F4     rest    ?   |  F4     B♭4    B♮4    G4
Core MIDI    66     66     —      66  |   65     70     71     67
~~~

## Run from the repository root

Use Python with pypdf 6.21.4 and Pillow 13.0.0 for the fixture readers. Use a fresh output folder. The first command runs the complete checks including the CLI. The remaining commands illustrate manual review in a byte-preserving shell.

~~~sh
python examples/sdk/score-recognition/verify.py review-demo
python sdk/score-recognition/bridge.py validate examples/sdk/score-recognition/study.pdf 2 review-demo/vector/result.json
python sdk/score-recognition/bridge.py preview examples/sdk/score-recognition/study.pdf 2 review-demo/vector/result.json review-demo/vector/fixes.json > review-demo/check.json
# Inspect check.json and the PDF. Run the next command only if approved.
python sdk/score-recognition/bridge.py stage examples/sdk/score-recognition/study.pdf 2 review-demo/vector/result.json review-demo/vector/fixes.json review-demo/check.json > review-demo/candidate.ostf
~~~

The test opens both PDFs, compares extracted signs and rest, injects errors after extraction, rejects bad bounds, lengths, pitches, IDs, stale reviews and mismatched files, and reads the staged notes through the Python SDK. Each measure is 1,920 ticks. The reviewed candidate SHA-256 on Windows was f7ffeb6a4071fdf4f0a18386170921bb8fa051d0840b0658aacefebb15e0cf8d. The fixed-layout readers only demonstrate the interface on these fixtures. Confidence is a binary pattern match. No accuracy benchmark, staff detection or arbitrary PDF support is implied.

## Source and rights

The melody, engraved paths and two PDF fixtures are original to this example and dedicated under [CC0 1.0](../../../../../../LICENSE). No third-party score or recording was imported. [generate.py](../../../../../../examples/sdk/score-recognition/generate.py) draws the study from coordinates with ReportLab 4.4.9 and uses Poppler pdftoppm at 144 dpi and Pillow to create a one-bit image-only PDF. The scan simulates clean raster input with no skew or dirt. Regeneration overwrites the two example PDFs. The checked-in PDFs are sufficient for verification.

## Staff detection · 五線の検出 · Detección del pentagrama · 五线谱检测

[Layout CLI](../../../sdk/score-layout/README.md) · [PDF reader](../../../../../../examples/sdk/score-recognition/staff.py) · [Reproducible checks](../../../../../../examples/sdk/score-recognition/check_staff.py)

~~~sh
python examples/sdk/score-recognition/check_staff.py
python examples/sdk/score-recognition/staff.py examples/sdk/score-recognition/scan.pdf
~~~

Use Poppler pdftoppm 26.11.0 on PATH and the Python dependencies above including ReportLab. The second command emits RESULT JSON for the existing review workflow. Use only the two-bar study family. The reader renders page one and estimates positions from measured line spacing and barlines. It assumes the original clef gutter, uniform beat spacing and symbol shapes. Other scores may be misread. Confidence is a binary match. No change to the 0.1 contract.

| PDF | First beat left x / 左端 | Core SHA-256 prefix |
|---|---:|---|
| study.pdf | 0.15938 | f7ffeb6a4071 |
| scan.pdf | 0.15947 | f7ffeb6a4071 |
| shifted scan | 0.30855 | f7ffeb6a4071 |

**日本語**　五線と小節線を検出して読み取るため、余白と縮尺を変えても同じ候補を得られました。画像から第4拍の音符を消すと未読になり、第3拍の休符は残ります。中央の小節線を消した場合は拒否します。付属の2小節専用です。

**English** · Changing margins and scale preserved the candidate. Removing the fourth note position in the pixels leaves beat 4 unread and beat 3 a rest. Removing the middle barline blocks import.

**Español** · El cambio de márgenes y escala conservó el resultado. Al borrar la nota del cuarto pulso, el tercero sigue siendo un silencio y el cuarto queda sin resolver. Sin la barra central se rechaza la lectura. Solo para este estudio.

**简体中文** · 改变边距和缩放比例后，候选结果仍相同。擦除第四拍的音符后，第三拍仍是休止符，第四拍标为未读。缺少中间小节线时拒绝导入。仅适用于这首两小节练习曲。

## Review 0.2

[Contract](../../../sdk/score-recognition/README.md#located-review-02) · [Replay](../../../../../../examples/sdk/score-recognition/replay.py) · [Checks](../../../../../../examples/sdk/score-recognition/check_review.py) · [Original PDF](../../../../../../examples/sdk/score-recognition/study.pdf) · [Image-only PDF](../../../../../../examples/sdk/score-recognition/scan.pdf) · [PNG](../../../../../../examples/sdk/score-recognition/study-scan.png)

![Two measures, a rest at beat three and a sharp on the first F / 第3拍に休符、最初のFにシャープがある2小節](../../../../../../examples/sdk/score-recognition/study-scan.png)

**日本語**　入力の種別を指定し、元ページの左上を原点とする確認範囲を表示します。候補、確信度、訂正後の値は同じIDで対応します。第2小節と声部が未確定なら、ほかを訂正しても出力できません。連桁や反復が実際にある場合は変換範囲外です。

**English** · Display each box from the top left of the source page. Match choices, confidence and corrections by ID. Unresolved bar 2 and its voice block staging even after other edits. Actual beams and repeats remain unsupported.

**Español** · Las regiones se miden desde la esquina superior izquierda. Cada ID vincula opciones, confianza y correcciones. El segundo compás y su voz deben quedar resueltos. Las barras de unión y repeticiones reales impiden la conversión.

**简体中文** · 以页面左上角为原点显示待确认区域。按 ID 关联候选、置信度与修正值。第二小节及其声部未确定时不能输出。实际存在的连桁和反复记号仍不支持转换。

The CC0 PNG is the original one-bit image extracted from scan.pdf with pypdf. All fixtures are synthetic. From this folder run the following in a byte-preserving shell.

~~~sh
python check_review.py
python replay.py scan-png study-scan.png > observed.json
python ../../../sdk/score-recognition/review.py inspect study-scan.png scan-png 2 observed.json
~~~

The observation command reads the study family only. It measures geometry and beat patterns. Unclassified structure is left unread. If alignment fails the whole page becomes a search area. Inspect with the host before supplying any edits. Do not reuse the following fixture edits for observed.json.

The checked-in [recognition](../../../../../../examples/sdk/score-recognition/review-cases/scan-png.json) and [corrections](../../../../../../examples/sdk/score-recognition/review-cases/scan-png.fixes.json) exercise specific mistakes. These replay inputs combine measured positions and note reads with intentionally authored alternatives, structural values and confidence scores. They are not measurements of structural recognition accuracy. Use Python with Pillow, pypdf, ReportLab and Poppler versions above to regenerate in a fresh directory with python replay.py NEW_FOLDER. Replaying the stored JSON directly needs only the checkout and Python.

~~~sh
python ../../../sdk/score-recognition/review.py inspect study-scan.png scan-png 2 review-cases/scan-png.json
python ../../../sdk/score-recognition/review.py correct study-scan.png scan-png 2 review-cases/scan-png.json review-cases/scan-png.fixes.json > reviewed.json
# Only after checking the entire response against the page
python ../../../sdk/score-recognition/review.py stage study-scan.png scan-png 2 review-cases/scan-png.json review-cases/scan-png.fixes.json reviewed.json > reviewed.ostf
~~~

~~~text
8   layout  meter  key  beam  measure  voice  repeat  note    blocked / 保留
2                             measure  voice                 blocked / 保留
0                                                            ready / 候補可
~~~

## Header recognition

[Reader](../../../../../../examples/sdk/score-recognition/header_marks.py) · [Reference masks](../../../../../../examples/sdk/score-recognition/header-patterns.json) · [Reproduce](../../../../../../examples/sdk/score-recognition/check_header.py)

Run from this folder with the versions listed above. The reader still uses the 0.2 review contract. Existing seeded cases remain unchanged.

~~~sh
python -B check_header.py
python -B check_review.py
python replay.py electronic-pdf study.pdf > observed.json
python ../../../sdk/score-recognition/review.py inspect study.pdf electronic-pdf 2 observed.json
~~~

| Page / 入力 | Meter / 拍子 | Pattern similarity / 一致度 | Remaining checks / 要確認 |
|---|---|---:|---:|
| study.pdf | 4/4 | 1.000 | 9 |
| scan.pdf | 4/4 | 0.940 | 9 |
| study-scan.png | 4/4 | 0.842 | 9 |

**日本語**　五線の間隔を基準に、拍子の上下の数字と調号欄を別々に照合します。欄がほぼ白い場合は調号なしを候補に留め、確認を求めます。3/4や調号付きでは出力を保留します。対象は付属の書体・配置のみです。

**English** · Relative to the staff, compare the two digits separately and inspect the key area. Nearly blank ink still requires confirmation. A 3/4 meter or one sharp or flat blocks staging. Only the supplied engraving is covered.

**Español** · Se comparan las dos cifras por separado y se revisa la armadura. Un espacio casi vacío requiere confirmación. Un compás de 3/4 o una armadura con un sostenido o bemol bloquean la salida. Solo se probó este diseño.

**简体中文** · 按五线间距分别比对拍号的上下数字与调号区域。近乎空白时须确认无调号。3/4 拍或带一个升降号的调号会阻止输出。仅验证了示例版式。

The reference masks come from patterns() in check_header.py using Poppler 26.11.0. The test changes only the header of the CC0 study, leaving the four-beat body deliberately unchanged. At widths 1280 and 1920 it checks 3/4 with one sharp, 4/4 with one flat, 2/4 with a damaged mark, a missing lower digit and 4/3. The 1920 variants also supply the templates. These are regression checks, not independent accuracy measurements. Font substitution can change template bytes.

The example engine staff-grid 0.3 samples 10 points per staff space on each axis, masks horizontal rules and compares binary ink by Dice similarity. A match needs 0.75 and a lead of 0.12. The weaker digit sets meter confidence. Zero or one dark sample in the key area yields "0" at 0.65, below the review threshold. Hosts must still inspect measure, voice, beam and repeat per bar. Confirming the nine original study decisions yields the same reviewed Core hash as above. The previous eight-issue replay injects its own header readings.

## Eighth notes

[Original CC0 study with a beamed pair](../../../../../../examples/sdk/score-recognition/eighths.pdf) · [Recognition](../../../../../../examples/sdk/score-recognition/rhythm.py) · [Review contract](../../../sdk/score-recognition/README.md#eighth-pairs-03) · [End-to-end check](../../../../../../examples/sdk/score-recognition/check_rhythm.py)

From this folder, using the Python libraries and Poppler versions above, run the following commands in a byte-preserving shell.

~~~sh
python -B check_rhythm.py
python replay.py --eighth-pairs electronic-pdf eighths.pdf > pair.json
python ../../../sdk/score-recognition/review.py --eighth-pairs inspect eighths.pdf electronic-pdf 2 pair.json
~~~

Use the eight decisions in run_case only for this study. The test checks the corrected review, approval and Core readback. The PDF overlays two stems, a beam and note material on the original study using variant(). The grayscale PNG is generated in memory. The measured boundaries are exclusive at the right.

~~~text
Tick           0           480       720       960             1440        1920
Bar 1          | F#4       | F#4     | G4      | rest           | F#4       |
Source beat    | m1b1      |        m1b2       | m1b3           | m1b4      |
~~~

**日本語**　付属の2小節で、第2拍の連桁と2つの符頭・符幹を照合します。第1拍の♯は第2拍のファにも有効です。2音を別々に保存し、次の休符の位置を維持します。連桁の途切れや二重の連桁、符幹の欠損、2音目の臨時記号は確認が必要です。

**English** · staff-grid 0.4 checks two noteheads, both stems and a horizontal beam on the study grid. The first sharp carries to the next F. Two attacks preserve the following rest. A broken or double beam, missing stem or suspected second accidental leaves the beat unread.

**Español** · El sostenido inicial se aplica al siguiente fa. Las dos corcheas conservan el silencio posterior. Una barra rota o doble, una plica ausente o una alteración en la segunda nota requieren revisión.

**简体中文** · 第一个升号对下一次出现的 F 仍然有效。两个八分音符分别保存，后面的休止位置保持不变。连桁断裂、双连桁、缺少符干或第二个音带临时记号时须复核。

Windows Python CLI, electronic PDF and synthetic PNG produced identical Core SHA-256 7b0a0b92db9681d0a6a62bd31cc82fcab37ce139f871695e16933466c0654f5e. The probes assume the study spacing, low E4–B4 noteheads and upward stems. No general duration detection, real scan or DAW was tested.

### Mixed eighths

[Reader](../../../../../../examples/sdk/score-recognition/mixed.py) · [CC0 variation generator and test](../../../../../../examples/sdk/score-recognition/check_mixed.py) · [Review contract](../../../sdk/score-recognition/README.md#mixed-eighths-05)

![Beat two with the note first above and rest first below. 第2拍の上段は音符が先、下段は休符が先。](../../../../../../examples/sdk/score-recognition/mixed.png)

Run in this folder with the dependencies above. The example generates two PDFs in memory and renders each as a simulated PNG scan and an image-only PDF. The CLI example reads the second variation.

~~~sh
python -B check_mixed.py
python -B -c "from check_mixed import page, Path; Path('rest-first.pdf').write_bytes(page(True))"
python replay.py --mixed-eighths electronic-pdf rest-first.pdf > mixed.json
python ../../../sdk/score-recognition/review.py --mixed-eighths inspect rest-first.pdf electronic-pdf 2 mixed.json
~~~

| Beat 2 / 第2拍 | Core ID | MIDI | Sounding ticks / 発音区間 |
|---|---|---:|---|
| Note then rest / 音符が先 | m1b2.1 | 66 | [480, 720) |
| Rest then note / 休符が先 | m1b2.2 | 66 | [720, 960) |

**日本語**　8分音符の旗と8分休符の丸い部分・斜線を照合します。休符が先なら、先行するシャープを保ったままファの発音が半拍遅れます。順番を訂正した場合は再承認が必要です。

**English** · The note flag and both strokes of the rest must agree. The rest delays the F sharp by half a beat when placed first. Changing the order requires a new approval.

**Español** · Se comprueban el corchete y el silencio de corchea. Si el silencio va primero, el fa sostenido empieza medio pulso después. Cambiar el orden exige una nueva aprobación.

**简体中文** · 核对八分音符的符尾和八分休止符的形状。休止符在前时，升 F 晚半拍发声。调换顺序后须重新确认。

Staff-grid 0.13 · Windows Python CLI · electronic PDF, simulated scan PDF and PNG. Run `python check_mixed.py` to regenerate the CC0 variants in memory. The figure above shows the unchanged beat order and Core timing. The two halves still share a box. The original upward F♯4 cases below are supplemented by the E5 and shifted-rest checks that follow. No physical scanner or DAW.

| Rest shift in staff spaces | Horizontal flag scale | Core matches | Blocked checks |
| --- | --- | ---: | ---: |
| 0 | 1 | 6 | 30 |
| −0.5 or +0.5 | 0.8 or 1.2 | 24 | 120 |
| +0.5, rest first, next quarter rest damaged | 1.2 | 0 | 3 |

**日本語**　休符の位置と符尾の幅を変えても発音位置は同じです。休符の重複や記号の欠損は保留します。幅広い符尾の直後でも、次の四分休符の下端が欠けていれば第3拍を要確認とします。

**English** · Missing flag, dot, slash, entire rest or duplicate rests block the beat. A verified wide flag can touch the next search window. Recheck only a centered quarter rest with its hook intact and no competing head.

**Español** · Desplazar el silencio o variar el ancho del corchete conserva el inicio. Los símbolos incompletos o duplicados requieren revisión. Si falta el gancho del silencio siguiente se señala el tercer pulso.

**简体中文** · 移动休止符或改变符尾宽度不会改变起音。标记缺失或休止符重复时须复核。若下一拍四分休止符缺少弯钩，则标记第三拍。

#### Mixed eighths with downward stems

![第2拍の上寄りの八分休符と下向き符幹のE5 / Raised eighth rest before E5 with a downward stem on beat two](../../../../../../examples/sdk/score-recognition/mixed-down.png)

**日本語**　図の第2拍は休符が先で、E5は720〜960 tickです。休符を五線間隔の半分だけ上下に移しても発音位置は変わりません。符幹や符尾の欠落は位置付きで保留します。対象は付属の2小節です。

**English** · Render `page(True, down=True, dy=5)` from `check_mixed.py` at 1280 pixels with Poppler to reproduce this figure. E5 sounds at ticks [720, 960) after the raised rest. The new checks use nominal flag width and horizontal spacing. They add 30 matches and 180 blocked cases, including missing stems. The combined run covers 60 matches and 333 blocks.

**Español** · El silencio elevado precede a mi5 con plica hacia abajo. El inicio sigue en 720 ticks al desplazar el silencio medio espacio hacia arriba o abajo. Si falta la plica o el corchete se pide revisión.

**简体中文** · 图中上移的八分休止符之后是符干向下的 E5。休止符上下移动半个线间距，起音仍在第 720 tick。缺少符干或符尾时返回位置供复核。

| Note and stem | Rest shift in staff spaces | Core matches | Blocked checks |
| --- | --- | ---: | ---: |
| E5 ↓ | −0.5, 0, +0.5 | 18 | 108 |
| F♯4 ↑ | −0.5, +0.5 | 12 | 72 |

#### Barline review

![小節線の前後に分かれた声部の確認枠 / Separate voice review boxes on either side of the barline](../../../../../../examples/sdk/score-recognition/barline.png)

**日本語**　青枠は各小節、赤枠は声部の確認位置です。第1小節の第4拍と第2小節の第1拍を個別に訂正します。図の重なりをそれぞれ八分休符1つに直すと、第1小節のF♯4は1440 tick、第2小節のF4は1920 tickで発音します。最初のシャープの効力は小節線で切れます。

**English** · Blue outlines show measures. Red outlines isolate voice evidence on beats m1b4 and m2b1. Correcting one measure leaves the other beat, voice and measure pending. The F♯4 at tick 1440 becomes F4 at tick 1920. In the rest-first variant E5 starts at ticks 1680 and 2160. Each note lasts 240 ticks at PPQ 480.

**Español** · Los marcos azules delimitan compases y los rojos localizan la voz. Corregir un compás deja el otro pendiente. El fa sostenido del primer compás pasa a fa natural en el segundo.

**简体中文** · 蓝框标出小节，红框分别标出小节线两侧待复核的声部。修正其中一小节后，另一小节仍需复核。前一小节的升 F 在下一小节还原为 F。

Run [the test](../../../../../../examples/sdk/score-recognition/check_barline.py) with `python -B check_barline.py` and regenerate the measured boxes with [the renderer](../../../../../../examples/sdk/score-recognition/check_conflicts.py) using `python -B check_conflicts.py --barline`. Windows CLI, staff-grid 0.17, review 0.5. The figure shows the unchanged 2.2-space reference. Electronic PDF, simulated scan PDF and PNG on the CC0 two-bar grid produced the same Core bytes for each written order.

| Last beat spacing in staff spaces | Clean | Corrected | Partial reviews blocked | Missing stem or flag blocked |
| --- | ---: | ---: | ---: | ---: |
| 2.0 and 2.4 | 12 | 24 | 48 | 12 |
| 2.1, 2.2 and 2.3 | 18 | 36 | 72 | untested |

**日本語**　休符が先のときは、後半の符頭と符幹を探してから符尾を確認します。間隔を変えてもE5の発音は1680 tickのままです。最も狭い例と広い例では、符幹または符尾を消しても次の小節の先頭を読み取れました。

**English** · For a rest followed by E5, the reader locates the head and stem before checking the flag. Spacing changes leave the attack at tick 1680. At both extremes removing the stem or flag blocks only the last beat. The next beat stays at 3.2 staff spaces.

**Español** · Cuando el silencio precede a mi5, se localizan la cabeza y la plica antes de comprobar el corchete. El inicio se mantiene en 1680 ticks. Si falta la plica o el corchete, solo queda pendiente el último pulso.

**简体中文** · 休止符在前时，先定位 E5 的符头和符干，再检查符尾。改变间距后起音仍为第 1680 tick。缺少符干或符尾时，仅小节末拍待复核。

Arbitrary spacing, polyphonic separation, physical scanners and DAWs remain unverified.

##### Final beat pitch and position

Run [the CC0 pitch test](../../../../../../examples/sdk/score-recognition/check_final_pitch.py) with `python -B check_final_pitch.py` on Windows. Staff-grid 0.18 uses the same barline and review boxes illustrated above. The first symbol moves left or right by 0.4 staff spaces while the second stays fixed. The test compares Core bytes within each pitch across electronic PDF, simulated scan PDF and PNG.

| Final beat | Attack at PPQ 480 | Next beat | Clean | Blocked then corrected |
| --- | ---: | --- | ---: | ---: |
| G4 or A4, rest | 1440 | F4 at 1920 | 12 | 36 |
| Rest, C5 or D5 | 1680 | E5 at 2160 | 12 | 36 |

**日本語**　拍の先頭が左右にずれても、小節線を基準に後半の記号を探します。符頭や符尾を休符の点と取り違えないよう、点の上下の余白も調べます。符幹・符尾の欠損と休符の重なりは保留し、訂正後に音高と240 tickの長さを確認しました。

**English** · The reader checks for space above and below a rest dot to separate it from a flag or notehead. Missing stems, missing flags and stacked rests blocked output until correction. All notes lasted 240 ticks. These results cover only the stated two-bar study and simulated scans.

**Español** · La barra de compás sirve de referencia aunque se desplace el primer símbolo. Se comprueba el espacio alrededor del punto del silencio. Las plicas o corchetes ausentes y los silencios superpuestos requieren revisión.

**简体中文** · 首个符号左右偏移时，仍以小节线定位后一个符号。检查休止符圆点上下的留白，避免将符头或符尾误判为圆点。缺少符干、符尾或休止符重叠时须复核。

#### Mixed eighth conflicts

[Adjacent-beat test](../../../../../../examples/sdk/score-recognition/check_adjacent.py) · Run `python -B check_adjacent.py` with staff-grid 0.15 on the same CC0 study. The figure below illustrates one conflict. With two adjacent conflicts the voice box spans both beats.

| Rest offset or separation in staff spaces | Inputs | Review result |
| --- | ---: | --- |
| −0.2 or +0.2 | 24 | Both beats read |
| Second rest 0.7 above or 0.8 below | 24 | Both beats blocked, then one, then neither after correction |

**日本語**　同じ小節の第2拍と第3拍で休符が重なる場合、声部の枠は両方の拍を囲みます。拍ごとの位置は別々に残るので、第2拍を訂正した後も第3拍を確認できます。上下に少しずれた単独の休符は従来の発音位置を保ちます。

**English** · On Windows the 24 corrected inputs produced the same Core bytes as the shifted single rests for each pitch and order. Both events, measure and voice require separate decisions. The scan PDF and PNG are synthetic. The reader does not separate voices or support arbitrary offsets.

**Español** · Si los pulsos segundo y tercero presentan conflictos, el marco de voz abarca ambos. Corregir el segundo conserva la ubicación pendiente del tercero.

**简体中文** · 第二拍和第三拍同时冲突时，声部框覆盖两拍。修正第二拍后，第三拍仍保留独立的待复核位置。

![第1小節と第2拍の声部確認範囲 / Measure and beat-level voice review boxes](../../../../../../examples/sdk/score-recognition/mixed-conflict.png)

**日本語**　青枠は小節、赤枠は第2拍と声部の確認位置です。八分休符が上下に重なる場合や逆向きの符尾が同時に見える場合は確信度を0にし、拍を未読にします。単声と確認できた例だけ、拍の内容を訂正し、声部と小節を個別に確認します。複数声部の自動分離には対応していません。

**English** · The blue box covers the measure. The red box localizes the unread beat and voice evidence. Resolve the beat, voice and measure separately. Confirm a single voice only when justified. The reader does not separate polyphony. The outer rest probes at ±1 staff space detect conflicts only.

**Español** · El marco azul indica el compás. El rojo localiza el pulso y la voz que requieren revisión. Corrija el pulso y confirme por separado la voz y el compás. No se separan voces automáticamente.

**简体中文** · 蓝框表示小节，红框标出待复核的拍和声部。修正该拍后还需分别确认声部和小节。此示例不自动分离多声部。

Run `python check_conflicts.py` and `python check_conflicts.py --figure` in this directory. [CC0 fixture generator](../../../../../../examples/sdk/score-recognition/check_mixed.py) · [Verification and diagram](../../../../../../examples/sdk/score-recognition/check_conflicts.py) · [Review contract](../../../sdk/score-recognition/README.md#mixed-eighths-05).

Windows Python CLI, staff-grid 0.14, recognition 0.5. Two rest overlaps (above or below) and opposing flags × two written orders × two stem directions × electronic PDF, simulated scan PDF and PNG. All 36 inputs gave identical observations on replay. Omitting one of three confirmations blocked 108 reviews. All 36 explicit single-voice corrections yielded the expected pitch, attack and 240-tick duration. No physical scanner or DAW.

### Long rests

[Original CC0 variation](../../../../../../examples/sdk/score-recognition/long-rests.pdf) · [Reader](../../../../../../examples/sdk/score-recognition/long_rests.py) · [Checks and fixture generator](../../../../../../examples/sdk/score-recognition/check_long_rests.py) · [Review 0.4](../../../sdk/score-recognition/README.md#long-rests-04)

![Two notes followed by a half rest on the middle line and a whole rest below the next line. 2音の後に第3線上の2分休符と第4線下の全休符。](../../../../../../examples/sdk/score-recognition/long-rests.png)

~~~sh
python -B check_long_rests.py
python replay.py --long-rests electronic-pdf long-rests.pdf > rests.json
python ../../../sdk/score-recognition/review.py --long-rests inspect long-rests.pdf electronic-pdf 2 rests.json
~~~

Use the same environment as the quarter-rest checks below. The test generates the score in memory with page(), checks review and approval, then reads back the notes. The PNG above is a reduced preview. The synthetic scan tests use a 1280-pixel rendering.

| Written mark / 記号 | Source IDs | Silent ticks, end exclusive |
|---|---|---|
| Half / 2分休符 | m1b3–m1b4 | 960–1920 |
| Whole / 全休符 | m2b1–m2b4 | 1920–3840 |

**日本語**　五線の上に載る2分休符と、線の下にぶら下がる全休符を区別します。音符と重なる場合は音符を保持し、空白を休符に置き換えません。休符の一部を訂正して拍の整合が崩れた場合は、該当する位置を確認します。

**English** · The study reader checks both the supporting line and the expected beat group. A half rest stands on the middle line. A whole rest hangs from the line above. Empty space alone never completes a group. Other ink or existing notes prevent automatic grouping.

**Español** · El silencio de blanca se apoya en la tercera línea y el de redonda cuelga de la cuarta. El espacio vacío no basta para reconocerlos. Si una corrección contradice el grupo, se señala el pulso afectado.

**简体中文** · 二分休止符位于第三线上方，全休止符悬在第四线下方。仅有空白时不推断休止符。修改造成时值冲突时，标出需要复核的拍位。

Staff-grid 0.10, Windows Python CLI. Electronic PDF, image PDF and PNG yielded identical Core SHA-256 bff9a8f4d7f874a4f3020620aa09bb4fbc2524b92bcc5ee994e3b73b6e760a5b. Blank, thin, exchanged symbols, extra ink and overlapping notes blocked 15 inputs. Both scan types are synthetic. Only the aligned two-bar 4/4 study is covered. Other engraving conventions and physical scanning remain unverified.

### Quarter rests

[Run check_rest.py](../../../../../../examples/sdk/score-recognition/check_rest.py) from this folder with the Python dependencies and Poppler above. Use python -B check_rest.py for the assertions and python -B check_rest.py --preview to redraw the figure. The CC0 generator modifies the third beat of study.pdf in memory. The staff-grid 0.9 reader retains the 0.3 review contract. Refresh old results and approvals after changing engine versions.

![Top row, shifted quarter rests. Bottom row, missing hook and a vertical stroke. 上段は左右に動かした四分休符、下段は下端の欠損と縦線。](../../../../../../examples/sdk/score-recognition/rest-preview.png)

| Beat 3 / 第3拍 | Electronic PDF | Scan PDF | PNG |
|---|---:|---:|---:|
| Rest moved −10 or +8 pt / 休符の移動 | 2 | 2 | 2 |
| Blocked / 未読で保留 | 6 | 6 | 6 |

**日本語**　折れ曲がりと下端の形から四分休符を探します。位置を変えても960～1440 tickの休みを維持します。空白、縦線、上端や下端の欠損、休符の重複、探索範囲外は未読です。元の資料で休符を確認してから訂正します。

**English** · Eight horizontal samples follow the bends and a separate check verifies the hook. The printed position can move while the musical gap stays at ticks [960, 1440). Blank, vertical line, clipped top or hook, duplicate rests and an out-of-range displacement return event.unread at m1b3. The test restores these only from the known original. Never automatically fill unread beats.

**Español** · Se comprueban el zigzag y el gancho del silencio de negra. El desplazamiento conserva el intervalo de 960 a 1440 ticks. Si falta el símbolo o es ambiguo, se revisa el original antes de corregirlo.

**简体中文** · 根据折线与下端弯钩定位四分休止符。符号移动后仍保留第 960 至 1440 tick 的休止区间。符号缺失或有歧义时，须核对原件再修正。

Windows Python CLI, two-bar study only. Both scans are simulated. The review box follows accepted rests. Unread beats retain their expected region. The six shifted cases and eighteen explicit repairs match the original Core SHA-256 above. No other rest values, physical scanner or DAW tested.

### Beat positions

[Run check_onset.py](../../../../../../examples/sdk/score-recognition/check_onset.py) with python -B check_onset.py here. Use the dependencies listed above. The staff-grid 0.8 reference reader keeps the 0.3 review format and the same approval steps. Regenerate the recognition result and review after an engine change.

| First head on beat 2 / 第2拍の符頭 | Position on the page (pt) / 位置 | Core ticks |
|---|---:|---|
| Left / 左 | 182 | 480–720, 720–960 |
| Reference / 基準 | 192 | 480–720, 720–960 |
| Right / 右 | 200 | 480–720, 720–960 |

**日本語**　五線と小節線から拍の位置を概算し、符頭と符幹を探して確認範囲を移します。第2拍の音符を左右にずらしても再生時刻は保たれます。候補が競合したときは未読として扱います。

**English** · The first filled head must have an attached stem within 1.2 staff spaces of the estimated beat. The second head search follows it. Competing heads block the beat before rest recognition. Eight paired readings retained the reference Core bytes, four quarter readings retained pitch and followed the new location, and four conflicting or distant readings stayed unresolved.

**Español** · La región sigue la cabeza y la plica sin cambiar el tiempo musical. Si dos cabezas compiten por el mismo pulso, se solicita una revisión.

**简体中文** · 复核区域随符头和符干移动，播放时间保持不变。同一拍出现互相冲突的符头时，保留未读状态。

Windows Python CLI on the two-bar CC0 layout, electronic PDF and simulated PNG. Only the second beat was displaced in these checks. No arbitrary beat segmentation, moving rest detection, physical scanner or DAW was tested.

### Printed spacing

[Run check_spacing.py](../../../../../../examples/sdk/score-recognition/check_spacing.py) with python -B check_spacing.py from this folder. The same dependencies as check_rhythm.py apply. The reader staff-grid 0.7 locates the second head on both sides of staff rules and checks whether the beam joins both stems. Opt in with --eighth-pairs as above. Review 0.3, IDs, Core timing and the approval procedure are unchanged.

| Head centers, PDF points / 符頭の間隔 | Right edge on a 640-point page / 確認範囲の右端 | Matching Core / 一致 | Blocked / 保留 |
|---|---:|---:|---:|
| 26 | 226 | 8 | 16 |
| 38 | 238 | 8 | 16 |

**日本語**　音符の間隔が変わると確認範囲の右端も動きます。上向きと下向きの符幹で長さをそれぞれ2.5ポイント伸縮し、2音の音高と長さを確認しました。いずれも第2拍を240 tickずつに分けます。

**English** · The review box follows the second head. For each spacing we varied stem length by ±2.5 points and checked upward and downward groups in PDF and simulated PNG. Each result matched its own direction’s reference pitches and 240-tick gates. Damaged tests used the longer stems. Broken and double beams, a missing stem and a second accidental blocked the beat.

**Español** · El área de revisión sigue la segunda cabeza. Se probaron dos separaciones y plicas hacia arriba y abajo en PDF y PNG simulado. Cada corchea conserva 240 ticks.

**简体中文** · 复核区域随第二个符头移动。用 PDF 和模拟 PNG 测试两种间距以及上下符干，每个八分音符仍为 240 tick。

Windows Python CLI on this two-bar engraving only. The 0.7 first head stayed on the study grid. See the 0.8 search above. The tested spacings are examples, not a guarantee for all intervening layouts. No physical scanner, arbitrary score or DAW was tested.

### Downward stems

[Run check_downward.py](../../../../../../examples/sdk/score-recognition/check_downward.py) with Python 3.12 and the same dependencies as above. The CC0 generator redraws the second beat of study.pdf in memory. Run python -B check_downward.py from this folder. The 0.3 review contract and group box are unchanged. The reader compares both stem directions and rejects conflicting evidence. Horizontal beams and rises of ±0.50 and ±0.75 staff spaces were tested on this layout.

~~~text
Tick          480           720           960
m1b2          | E5 (76)     | D5 (74)     | rest
Core ID         m1b2.1        m1b2.2
~~~

**日本語**　下向きの符幹では符頭の左側と五線の下部を調べます。第2拍のミとレをそれぞれ240 tickで保存し、次の休符を維持しました。2音目をドに替えた場合も音高を確認しました。

**English** · Downward stems join the left side of the heads. Only the beam search is reflected. Written pitch stays in page order. Ten PDF and synthetic PNG readings gave identical Core bytes. Broken or double beams, missing stems and a second accidental blocked 40 readings. The second pitch change to C5 was checked separately.

**Español** · Se comprueba la plica a la izquierda y la barra inferior. Diez lecturas de PDF y PNG dieron el mismo Core. Se bloquearon 40 casos dudosos.

**简体中文** · 向下的符干连接在符头左侧。PDF 与模拟 PNG 的十次识别产生相同的 Core 候选，另有四十个异常样例被拦截。

Windows Python in-memory checks on the study only. The tested high pair was E5–D5. No physical scanner, arbitrary engraving or DAW. The following upward-stem evidence remains applicable.

### Sloping beams

[Run check_rhythm.py](../../../../../../examples/sdk/score-recognition/check_rhythm.py) with the same dependencies as above. The 0.3 wire format is unchanged. The candidate preserves note timing. Beam direction stays in the source image. The horizontal study still illustrates the identical timeline.

| Rise in staff spaces / 五線間隔に対する高低差 | PDF + PNG matching Core / 一致 | Blocked / 保留 |
|---|---:|---:|
| -0.75 | 2 | 8 |
| -0.50 | 2 | 8 |
| +0.50 | 2 | 8 |
| +0.75 | 2 | 8 |

**日本語**　staff-grid 0.5 は両端の高さを変えて連桁の太さと連続性を調べ、符幹との接続を確認します。右上がりと右下がりの各2種類で同じ音高と発音位置を確認しました。対象は付属例の配置です。

**English** · The reader tests straight lines between candidate endpoints, checks thickness along the span and verifies both stems. The same two pitches were kept while changing only the beam geometry. Each slope includes broken and double beams, missing stem and a second accidental, in both media.

**Español** · Se verifican el grosor, la continuidad y las dos plicas. Cuatro inclinaciones del ejemplo conservaron los tiempos y las alturas. No se probaron escaneos físicos.

**简体中文** · 检查连桁厚度、连续性及两端符干。示例中四种斜率均保持原音高和起音位置，未测试实体扫描件。 Default 0.2 review leaves a detected pair unread. The historical fixed readers are for their original fixtures only.

## [Core](../../../../../../sdk/score-recognition/bridge.py) · [PDF](../../../../../../examples/sdk/score-pdf/check.py)

- EN · Stable for reviewed fixture results. Replay compares each note ID, pitch and gate before approval. General recognition accuracy and physical scans remain unverified.
- 日本語 · 安定保証は所定の譜例で確認済みの認識結果からスコア候補を作る範囲です。承認前に音符ID・音高・発音区間を再照合します。一般の楽譜の認識精度や実機スキャンは未検証です。
- ES · Contrato estable para resultados revisados de los ejemplos. Se verifican identificadores, alturas e intervalos antes de aprobar. Sin pruebas de escáner físico ni de precisión general.
- 中文 · 稳定范围仅涵盖已复核样例到候选乐谱的转换。批准前核对音符标识、音高和起止时间。未验证实际扫描设备和通用识别精度。
