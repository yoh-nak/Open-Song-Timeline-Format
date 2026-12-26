# Audio Editing · 2026-12-21

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted reading aids

Internal engineering direction. Public preview baseline [Portable DSP 2026.12.20-rc.8](../docs/releases/receipts/portable-dsp-v2026.12.20-rc.8.json). No new format, SDK API, ABI or release.

| Scope | SDK status | Evidence |
|---|---|---|
| Audio Model edit plan validation | Implemented | [TypeScript and Python API](../examples/sdk/ostfp-audio-model.md) · [TypeScript](../sdk/typescript/src/package.ts) · [Python](../sdk/python/src/ostf_sdk/_package.py) |
| Offline mono pitch signal processing | Implemented in published Preview | [C++17](../sdk/portable-dsp/include/portable_dsp/offline_pitch.hpp) · [C ABI 1](../sdk/portable-dsp/include/portable_dsp/c_api.h) · [limits](../sdk/portable-dsp/README.md#pitch-c-abi) |
| F0, onset, tempo, loudness observations | Preview | [Audio Analysis](../examples/sdk/audio-analysis/analysis.py) · [PCM measurements](../sdk/portable-dsp/examples/c-api/portable_dsp_analysis.py) |
| Analysis, editable cent curve, render receipt | Preview | [Session](../sdk/portable-dsp/README.md#pitch-session-v1) · [external smoothing trial](pitch_edge_study.md#smooth-native) |
| Note candidates → score ticks | Preview | [Alignment](../examples/sdk/preview-audio-note-alignment.py) |
| Portable time map, independent note edits, combined pitch/time rendering | Planned | Design below |
| Shared warp renderer, per-note PCM relocation, real-time combined processor, formant and independent vibrato controls, polyphonic separation/editing | Not Implemented in reviewed SDK path | No capability advertised |

<a id="ja"></a>
## 日本語

Implemented は記載した操作に限定します。Preview は公開プレビューまたは試験用の例、Planned は設計目標、Not Implemented は対象経路で利用できない機能です。

1. **Pitchを優先**。単音PCM16のオフライン処理を継続。原音と試聴用バッファを分け、適用直前に原音を再照合します。無声音と未検出部分を保持し、申告された複数音は拒否します。実歌唱の移調、ビブラート、子音、クリップ端の実測と試聴、別ホストでの再現を先に確認します。自動補正、フォルマント、ビブラートの独立制御は段階的に評価します。
2. **Analysisを共有**。元WAVのSHA-256、サンプルレート、総フレーム数、チャンネル、元の半開区間を固定。解析器、窓、探索帯域が一致したときだけ測定値を再利用します。観測と編集意図を分け、解析の変更で古いカーブを失効させます。
3. **Timeを独立に表現**。既存の time-warp は元フレームと出力オフセットの単調な対応、両端、preserve / follow-rate を検査します。まずトリム、ループ、テンポ変更、長さと丸めを含む相互変換を検証します。伸縮、マーカー、トランジェント、テンポ同期、量子化、位置と長さの調整はこの対応を利用する計画です。
4. **Noteを編集対象にする**。音符候補に安定したID、元区間、信頼度を持たせ、採用後の位置・境界・長さ・音程を別に保存します。移動・伸縮・並べ替え・量子化・MIDI連携で元の観測を上書きしません。分離できない重なりは処理対象から除外します。
5. **レンダーを共通化**。履歴には元音声、解析、編集版、処理順、エンジンの識別情報を記録。Pitch単独、Time単独、併用で入出力長、遅延、末尾、区間外の扱いを区別します。まずオフラインで検証し、リアルタイム処理には別の対応宣言と資源上限を設けます。既存ABIの意味は維持します。

<a id="en"></a>
## English

Implemented applies only to the named operation. Preview identifies a published preview or reference experiment. Planned is design intent. Not Implemented means unavailable in the reviewed SDK path.

1. Continue offline mono pitch first. Preview separately and recheck original bytes before apply. Keep unvoiced and undetected spans dry. Reject declared polyphony. Measure and audition transposition, vibrato, consonants and clip edges before adding correction or expression controls.
2. Bind observations to the WAV digest, rate, length, channel and original half-open frames. Reuse only matching engine, window and frequency settings. Invalidate stale curves.
3. Validate a reversible mapping from original frames to output offsets before adding stretch, trim, marker edits, transients, sync and quantization. Include loops, tempo changes, duration and rounding. Existing time-warp validation checks increasing anchors, endpoints and preserve / follow-rate.
4. Keep identified note candidates, confidence and source ranges separate from accepted moves, boundaries, lengths, pitches, reordering and MIDI projection. Exclude unresolved overlaps.
5. Retain source, analysis, edit revision, order and engine in history. Specify lengths, delay, tail and exterior for pitch, time and combined renders separately. Qualify offline first. Require separate real-time capabilities and resource budgets. Keep existing ABI semantics.

<a id="es"></a>
## Español

Implemented se limita a la operación indicada. Preview señala una versión preliminar o un ejemplo. Planned indica un objetivo. Not Implemented indica ausencia en la ruta revisada.

Primero se mantiene la edición monofónica sin conexión. Separar la escucha previa de la aplicación y volver a verificar el original. Conservar los tramos sordos o sin detección y rechazar la polifonía declarada. Medir y escuchar transposición, vibrato, consonantes y bordes. Reutilizar observaciones solo con la misma fuente, canal, reloj, motor, ventana y banda. Invalidar curvas obsoletas.

Verificar el mapa de fotogramas originales a desplazamientos de salida, con extremos, bucles, tempo y redondeo, antes de añadir estiramiento, recorte, marcadores, transitorios, sincronización y cuantización. Separar los candidatos con identidad y confianza de los cambios aceptados de posición, límites, duración, afinación, orden y proyección MIDI. Excluir solapamientos sin resolver. Conservar fuente, análisis, revisión, orden y motor. Especificar longitud, latencia, cola y exterior por modo. Validar el tiempo real aparte sin cambiar la ABI vigente.

<a id="zh"></a>
## 简体中文

Implemented 仅指列出的操作。Preview 表示预览版或参考实验。Planned 表示设计目标。Not Implemented 表示所查 SDK 路径尚未实现。

优先继续单音离线编辑。分开预览和应用，应用前核对原文件。保留清音和未检测区间，拒绝已声明的复音。先测量和试听移调、颤音、辅音及片段边界。仅在音源、通道、时钟、引擎、分析窗和频带一致时复用结果，拒绝过期曲线。

先验证原始帧到输出偏移的映射、端点、循环、速度和取整，再扩展伸缩、裁剪、标记、瞬态、同步与量化。将候选音符的标识、置信度与确认后的位置、边界、长度、音高、重排和 MIDI 投影分开保存。排除未分离的重叠。历史记录保留音源、分析、修订、处理顺序与引擎。分模式规定长度、延迟、尾音和区间外行为。实时处理单独验证，保持现有 ABI 语义。

<a id="measure"></a>
## Shared measurements · 共通測定 · Medición compartida · 共用测量

[Reproducible test](test_pitch_shared_analysis.py) · [Prepare takes and offsets](pitch_edge_study.md#offsets)

```sh
python -B tools/test_pitch_shared_analysis.py takes offsets
```

Windows x64 · Python 3.12.14 · 4 VocalSet sustains · mono PCM16 · 44.1 kHz · [start, end)

| Path | Window / hop in frames | Hz | Matched |
|---|---:|---:|---:|
| pitch-analysis-v1 | 2208 / 552 + final full window | 80–1000 | 44/44 |
| Audio Analysis pitch observations | 2048 / 2048 | 100–900 | 12/12 |

- JA　各条件で共通測定器から再計算。素材ごとに同じ解析を3カーブで再利用し、平滑化前のWAV全12件が一致。解析バイト変更時は全12件拒否。試聴・実DAW未確認。
- EN　Compared each grid with the shared estimator under its own settings. Three curves per analysis reproduced 12 baseline WAVs. All 12 stale bindings failed. No listening or DAW test.
- ES　Cada rejilla se comparó con el estimador común bajo sus propios ajustes. Tres curvas por análisis reprodujeron 12 WAV de referencia. Se rechazaron 12 vínculos obsoletos. Sin escucha ni DAW.
- ZH　按各自参数与共用测量器核对。每份分析复用三条曲线，12 个基准 WAV 一致，12 个过期绑定均被拒绝。未试听或验证实际 DAW。

## Internal host review · 実装調査 · Revisión interna · 内部调查

OSTF Studio · working files inspected with HEAD `dfbdc10371b69e285a838a2dccc10463da5b5d59` · source inspection only. No product-specific SDK adapter or acceptance requirement.

| Host source | Observed behavior | Integration risk |
|---|---|---|
| `src/core/ClipTiming.h`, `src/ui/OstfpPreview.cpp` | Normalized position/source pairs, cycle ticks, phase, pitch-preserving or rate-based playback. Region fit uses followRate. | Edit-plan follow-rate uses different spelling and scope. Resolve trim, tempo and each loop pass before converting to integer frames. Refuse collapsed anchors. |
| `src/ui/AudioRegionPlayback.h`, `src/core/AudioPitchWarp.cpp` | Float buffers, integer semitone edits on trimmed source before warp, up to 5 ms fade. Signalsmith Stretch maps destination offsets back to source frames, compensates lookahead and pads the end. | Different sample type, ±24 semitone host range versus ±600 cents in the SDK preview, different boundary rules. No direct call to the SDK pitch renderer found here. |
| `src/ui/AudioPitchAnalysis.h`, `src/ui/AudioClipEditor.h`, `src/core/AudioNoteTiming.h`, `src/ui/AudioNoteEditing.cpp` | Pitch guide groups observations, note boundaries drive local warps, clip commands operate on regions. | A region or detected guide alone cannot identify an isolated, independently movable voice. Preserve stable source references and explicit acceptance. |

- JA　Studioの既存機能を維持し、まず元位置と出力位置を往復できる独立素材で検証します。既存の再生音との一致、SDK経由の処理、製品間の互換性は未確認です。
- EN　Keep current behavior while testing source/output coordinate round trips on independent fixtures. No playback equivalence or host interoperability is established.
- ES　Conservar el comportamiento actual y verificar la ida y vuelta de las posiciones con casos independientes. No se ha demostrado equivalencia sonora ni interoperabilidad.
- ZH　保留现有行为，先用独立样例验证源位置与输出位置的双向转换。尚未证实声音等价或宿主互操作性。

<a id="reselect"></a>
## Reselect · 区間の再指定 · Cambiar intervalo · 重新选区

[Offline Python CLI](pitch_reselect.py) · [Regression test](test_pitch_reselect.py) · [Session](../sdk/portable-dsp/README.md#pitch-session-v1) · [Takes and offsets](pitch_edge_study.md#offsets)

```sh
python -B tools/test_pitch_reselect.py takes offsets
```

```python
# Run from the repository root with the f2 VocalSet take in takes/.
import json, subprocess, sys

source = "takes/f2_long_straight_a.wav"
session = "sdk/portable-dsp/examples/c-api/pitch_session.py"
receipt = json.loads(subprocess.check_output([
    sys.executable, "-B", session, "analyze", source, "first.json",
    json.dumps([[264600, 272328, "mono"]])]))
updated = json.loads(subprocess.check_output([
    sys.executable, "-B", "tools/pitch_reselect.py", source, "first.json",
    receipt["analysisSha256"], json.dumps([[264600, 272548, "mono"]]), "second.json"]))
print(updated["reused"], updated["measured"])
```

- JA　保存時の信頼できる解析ハッシュと元WAV全体を照合し、同じ元フレーム区間の測定だけを再利用します。末尾を220フレーム延ばす例では新しい最終窓を測定します。無声音は測定せず、未検出区間は再判定します。解析だけを新規保存し、カーブは新しい範囲と analysisSha256 に合わせて別途作成します。既存ファイルは上書きしません。保存先はハードリンク対応が必要です。
- EN　Supply a trusted prior analysis digest and the original WAV. Reuse only exact source windows after checking the complete source hash and measurement settings. Moving the end by 220 frames adds a new final window. Skip unvoiced regions and rebuild undetected spans. Write analysis only to a fresh path with hard link support. Create curves separately for the new bounds and analysisSha256.
- ES　Verificar el resumen de confianza del análisis previo y el WAV completo. Reutilizar solo ventanas idénticas con los mismos parámetros. Al ampliar 220 fotogramas se mide la nueva ventana final. Omitir tramos sordos y recalcular los no detectados. Guardar solo el análisis en una ruta nueva con enlaces físicos. Crear curvas con los nuevos límites y analysisSha256.
- ZH　核对可信的旧分析摘要和完整原始 WAV。仅复用参数和源帧范围相同的窗口。终点后移 220 帧时测量新的末窗。跳过清音并重新划分未检出段。仅将分析写入支持硬链接的新路径。另按新边界和 analysisSha256 创建曲线。

Windows x64 · Python 3.12.14 · Node 24.22.3 · VocalSet · mono PCM16 · 44100 Hz

| Selections | Reused | Measured | Baseline WAV SHA-256 | Stale curves refused |
|---|---:|---:|---:|---:|
| 4 original | 44 | 0 | 12/12 | — |
| 48 moved | 184 | 360 | 144/144 | 48/48 |

- JA　上の例は11窓を再利用、1窓を測定。Nodeで旧カーブを拒否し、新カーブで基準WAVと一致。16 kHzの合成音で無声音と未検出部分を保持。試聴・実DAW未確認。SDK配布物に変更なし。
- EN　The example reuses 11 windows and measures one. Node rejected the old curve and matched the baseline WAV with the new curve. A 16 kHz synthetic test preserved unvoiced and undetected samples. No listening, DAW or distribution change.
- ES　El ejemplo reutiliza 11 ventanas y mide una. Node rechazó la curva anterior y reprodujo el WAV de referencia con la nueva. Una prueba sintética a 16 kHz conservó los tramos sordos y sin detección. Sin escucha, DAW ni cambios en la distribución.
- ZH　示例复用 11 窗并测量 1 窗。Node 拒绝旧曲线，新曲线结果与基准 WAV 一致。16 kHz 合成音的清音和未检出段保持不变。未试听或验证实际 DAW，发行包不变。

<a id="trim-curve"></a>
## Trim a pitch curve · ピッチカーブの切り出し · Recortar la curva · 裁剪音高曲线

[Python CLI](pitch_trim_curve.py) · [Test](test_pitch_trim_curve.py) · [Input session](../sdk/portable-dsp/README.md#pitch-session-v1) · [Vocal fixtures](pitch_edge_study.md#offsets)

```sh
python -B tools/test_pitch_trim_curve.py takes offsets --node node
```

```python
# From the repository root, with the four VocalSet takes in takes/.
import json, subprocess, sys
from pathlib import Path

wav = "takes/f2_long_straight_a.wav"
host = [sys.executable, "-B", "sdk/portable-dsp/examples/c-api/pitch_session.py"]
def run(cmd):
    return json.loads(subprocess.check_output(cmd))

prior = run(host + ["analyze", wav, "original.json", json.dumps([[264600, 272328, "mono"]])])
curve = dict(format="pitch-curve-v1", analysisSha256=prior["analysisSha256"],
             points=[[264600, -100], [268464, 100], [272328, 0]])
with Path("original.curve.json").open("x", encoding="utf8") as f:
    json.dump(curve, f)
receipt = run(host + ["render", wav, "original.json", "original.curve.json", "original-edit.wav"])
cmd = [sys.executable, "-B", "tools/pitch_trim_curve.py", wav, "original.json",
       "original.curve.json", receipt["curveSha256"], "264600", "272108", "--round-cents"]
preview = run(cmd)
assert preview["points"] == [[264600, -100], [268464, 100], [272108, 6]]
assert preview["endpointErrorCents"] == ["0", "148/483"]
saved = run(cmd + ["--save", "shorter"])
assert saved == preview
run(host + ["render", wav, "shorter/analysis.json", "shorter/curve.json", "shorter.wav"])
```

| Source frame | Original cents | Trimmed cents |
|---:|---:|---:|
| 264600 | −100 | −100 |
| 268464 | +100 | +100 |
| 272108 | +2750/483 | +6 |
| 272328 | 0 | — |

- JA　元の半開区間を短縮し、残る点の絶対フレームと音程を保ちます。元のレンダー記録の curveSha256 を使用します。端点が整数セントでなければ拒否し、--round-cents 指定時のみ最も近い整数に丸めます。同距離なら偶数を選び、保存値から補間値を引いた誤差を表示します。端点の丸めは隣の点までの傾きにも影響します。既定は計画の確認のみ。--save で新規フォルダに解析とカーブを保存し、試聴用WAVは元音声から別途生成します。以前の未検出部分が有声になる場合は拒否します。
- EN　Use curveSha256 from the trusted prior render. Shorten the half-open range while preserving interior source frames and cents. Reject fractional endpoints unless --round-cents requests nearest integer, ties to even. Error is saved minus interpolated cents. Rounding affects the adjacent slope. Preview the plan first. Use --save for a new analysis and curve directory, then render separately from the original. Refuse newly voiced samples.
- ES　Use curveSha256 del renderizado previo fiable. Acorte el intervalo semiabierto conservando los puntos interiores. Los extremos fraccionarios requieren --round-cents, al entero más cercano con empate al par. El error es el valor guardado menos el interpolado y cambia la pendiente adyacente. Revise el plan y use --save para crear una carpeta con el análisis y la curva. Renderice desde el original. Se rechazan muestras recién clasificadas como sonoras.
- ZH　使用可信旧渲染记录的 curveSha256。缩短半开区间并保留内部点的原帧和音高。端点为小数时默认拒绝，指定 --round-cents 才取最近整数，中点取偶数。误差为保存值减插值，影响相邻线段斜率。先预览计划，用 --save 将分析和曲线写入新目录，再从原音渲染。拒绝将先前未检出部分改为有声。

Windows x64 · Python 3.12.14 + Node 24.22.3 · 4 VocalSet sustains × 3 curves · mono PCM16 44100 Hz · 220 frames removed at end · 12/12 WAVs and receipts identical between hosts · zero latency and tail · no DAW or listening evidence. Existing boundary figures still apply because rendering is unchanged.

<a id="extend-curve"></a>
## Extend a pitch curve · ピッチカーブの延長 · Ampliar la curva · 延长音高曲线

[Python CLI](pitch_trim_curve.py) · [Test](test_pitch_trim_curve.py) · [Prepare original session](#trim-curve)

```python
# Continue the trim example using the original session and its trusted receipt.
for mode in ("hold", "to-zero"):
    extend = [sys.executable, "-B", "tools/pitch_trim_curve.py", wav, "original.json",
              "original.curve.json", receipt["curveSha256"], "262395", "272328",
              "--extend", mode]
    plan = run(extend)
    assert plan["points"][1:] == curve["points"]
    assert plan["points"][0] == [262395, -100 if mode == "hold" else 0]
    assert run(extend + ["--save", mode]) == plan
    run(host + ["render", wav, mode+"/analysis.json", mode+"/curve.json", mode+".wav"])
```

| Source frame (44.1 kHz) | hold (cents) | to-zero (cents) |
|---:|---:|---:|
| 262395 | −100 | 0 |
| 264600 | −100 | −100 |
| 268464 | +100 | +100 |
| 272328 | 0 | 0 |

- JA　前の例に続けて、開始を50 ms早めます。追加部分も単音と確認した場合だけ --extend を指定します。hold は端の音程差を保ち、to-zero は新しい端で差が0になるよう直線補間します。終了側や両側の延長も可能です。元の点はすべて保持しますが、解析窓と処理境界が変わるため、元の区間内の波形も変わり得ます。spans を確認してから --save で別に保存します。
- EN　Continue the preceding example to start 50 ms earlier. Use --extend only for confirmed mono material with a single pitch. Extend either or both ends. hold continues the endpoint shift. to-zero interpolates linearly to zero cents at the new boundary. All old points stay fixed. Changed analysis windows and processing boundaries can change PCM inside the old range. Review spans before --save.
- ES　Continúe el ejemplo anterior adelantando el inicio 50 ms. Use --extend solo con audio mono de una sola voz. Puede ampliar uno o ambos extremos. hold conserva el desplazamiento y to-zero interpola hasta cero en el nuevo límite. Los puntos originales no se mueven. Las nuevas ventanas y transiciones pueden alterar el audio interior. Revise spans antes de --save.
- ZH　接上例，将起点提前 50 ms。仅在确认新增部分为单声道单音时使用 --extend。可延长一端或两端。hold 保持原端点音程差，to-zero 线性过渡到新端点的零音程差。原控制点保持不变，分析窗及处理边界变化可能影响原区间内的波形。保存前检查 spans。

| Refusal | 条件 · Condition · Condición · 条件 |
|---|---|
| expected-longer-range | 元区間を含み、少なくとも片端を延長する必要あり · Must strictly contain old range · Debe ampliar el intervalo sin recortarlo · 必须包含原区间并至少延长一端 |
| non-mono-edge | 無声音端 · Declared unvoiced edge · Extremo sordo · 清音端点 |
| too-many-points | 256点超 · Over 256 points · Más de 256 puntos · 超过256点 |
| newly-voiced | 保護区間が有声に変化 · Protected samples become voiced · Muestras protegidas pasan a sonoras · 受保护样本变为有声 |
| range-too-long | 2秒超 · Over two seconds · Más de dos segundos · 超过2秒 |

Windows x64 · Python 3.12.14 + Node 24.22.3 · 4 VocalSet sustains × 3 curves × 2 policies × 2 ends (220 frames) · 48/48 matching WAVs and receipts · 12/12 trim regressions · zero latency and tail · exterior PCM exact.

```python
import math, struct, sys, wave
sys.path.insert(0, "sdk/portable-dsp/examples/c-api")
from portable_dsp_analysis import analyze_pcm_window

def pitch(path):
    with wave.open(path, "rb") as wav:
        wav.setpos(262395)
        samples = struct.unpack("<2205h", wav.readframes(2205))
    result = analyze_pcm_window([v/32768 for v in samples], sample_rate_hz=44100, start_frame=262395)
    return result["pitchHz"]

base = pitch("original-edit.wav")
for name in ("hold.wav", "to-zero.wav"):
    print(name, round(1200*math.log2(pitch(name)/base), 2))
```

- JA　f2の追加50 msを1窓で測定。hold は−99.68セント、to-zero は−39.40セント。後者は変化中の区間の推定値で、端点の誤差ではありません。両方とも元の範囲に戻すと元の編集WAVと一致。実DAWと聴感は未確認。
- EN　One 50 ms f2 window gave −99.68 cents for hold and −39.40 for to-zero. The latter estimates a changing pitch across the window, not endpoint error. Both trims back reproduced the previous edit WAV. No DAW or listening evidence.
- ES　Una ventana de 50 ms de f2 dio −99,68 cents para hold y −39,40 para to-zero. La segunda cifra estima el tono variable de la ventana. No mide el error del extremo. Ambos recortes recuperaron el WAV editado. Sin DAW ni escucha.
- ZH　f2 新增的 50 ms 单窗测量为 hold −99.68 音分、to-zero −39.40 音分。后者是变化区间的估计值，不代表端点误差。两种方式裁回原范围后均重现原编辑 WAV。未验证实际 DAW 或听感。

<a id="slide-curve"></a>
## Slide a selection · 編集区間の移動 · Desplazar la selección · 平移选区

[Python CLI](pitch_trim_curve.py) · [Tests](test_pitch_trim_curve.py) · [Original session](#trim-curve)

```python
# Continue the trim example using the original curve and render receipt.
for mode in ("hold", "to-zero"):
    slide = [sys.executable, "-B", "tools/pitch_trim_curve.py", wav, "original.json",
             "original.curve.json", receipt["curveSha256"], "262395", "270123",
             "--slide", mode, "--round-cents"]
    plan = run(slide)
    assert plan["offsetFrames"] == -2205 and plan["overlap"] == [264600, 270123]
    assert plan["points"] == [[262395, -100 if mode == "hold" else 0],
                              [264600, -100], [268464, 100], [270123, 57]]
    folder = "slide-" + mode
    assert run(slide + ["--save", folder]) == plan
    run(host + ["render", wav, folder+"/analysis.json", folder+"/curve.json", folder+".wav"])
```

| Source frame · 44100 Hz | Previous cents | hold | to-zero |
|---:|---:|---:|---:|
| 262395 | — | −100 | 0 |
| 264600 | −100 | −100 | −100 |
| 268464 | +100 | +100 | +100 |
| 270123 | 2625/46 | +57 | +57 |
| 272328 | 0 | — | — |

- JA　前の切り出し例の元データを使い、長さ7728フレームの編集区間を50 ms早めます。音声自体は移動しません。重なる部分では元の編集点を残し、追加する単音部分だけを hold または to-zero で延長します。切る端は元のカーブを補間し、小数セントは --round-cents を指定した場合だけ丸めます。丸めで隣の線分の傾きが変わる場合があります。移動前の区間から外れた部分は元の音声に戻ります。履歴を戻すには保存済みの元の解析とカーブを使います。
- EN　Start 50 ms earlier with the same 7728-frame duration. Audio stays in place. Retain control points in the overlap and extend only the added monophonic material with hold or to-zero. Interpolate the cut end. Fractional cents require --round-cents and may change the adjacent slope. Samples outside the new range come from the original recording. Restore the saved prior analysis and curve to undo.
- ES　Adelante 50 ms la selección de 7728 fotogramas sin mover el audio. Conserve los puntos comunes y extienda el nuevo tramo monofónico con hold o to-zero. Interpole el extremo recortado. Las fracciones requieren --round-cents y el redondeo puede alterar la pendiente contigua. Fuera de la selección se conserva el original. Para deshacer, recupere el análisis y la curva anteriores.
- ZH　选区提前 50 ms，保持 7728 帧长度，音频本身不移动。保留重叠区内的控制点，仅对新增单音段应用 hold 或 to-zero。裁剪端按原曲线插值，非整数音分需指定 --round-cents，取整可能改变相邻线段的斜率。新区间外恢复原音。撤销时请使用先前保存的分析与曲线。

| Result | Meaning |
|---|---|
| offsetFrames | Signed source-frame displacement |
| overlap | Original frames [start, end) shared by both selections |
| endpointErrorCents | Saved minus exact cents, start then end |
| expected-overlapping-slide | Reject zero offset, different duration, negative start or no overlap |
| outside-source | End exceeds source length |
| incompatible-options | Do not combine --slide and --extend |

[Extension limits](#extend-curve) · [Rounding and trust](#trim-curve)

Windows x64 · Python 3.12.14 + Node 24.22.3 · mono PCM16 44100 Hz · 4 VocalSet takes × 3 curves × 2 policies × ±220 frames · 48/48 WAVs and receipts identical between hosts · exterior PCM exact · zero alignment delay and tail.

- JA　f2の50 ms移動例では、両設定とも開始・終了の隣接サンプルの絶対差が原音と同じ179・233でした。接続点だけの測定です。実DAWと聴感は未確認。レンダー処理は同じなので既存の境界処理図が適用されます。
- EN　Both f2 50 ms examples matched the original adjacent PCM16 steps at the two joins (179 and 233). These are single-step observations. No DAW or listening test. Existing boundary figures still apply to the unchanged renderer.
- ES　En los dos ejemplos de 50 ms de f2, las diferencias entre muestras contiguas en las uniones coincidieron con el original (179 y 233). Se midió un solo salto por unión. Sin DAW ni escucha. Las figuras previas siguen vigentes.
- ZH　f2 平移 50 ms 的两种设置在起止接点的相邻采样差值均与原音一致（179、233）。每处仅测一个采样间隔。未验证实际 DAW 或听感。渲染器未变，沿用原边界图。

<a id="handoff"></a>
## Reopen and apply · 編集の再開と適用 · Reabrir y aplicar · 重新打开并应用

[Python CLI](pitch_handoff.py) · [Node renderer](../sdk/portable-dsp/examples/c-api/pitch_render.cjs) · [Tests](test_pitch_handoff.py) · [Prepare inputs](#slide-curve)

```text
preview SOURCE.wav ANALYSIS.json CURVE.json NEW_FOLDER
reopen  SOURCE.wav EDIT.json HANDOFF_SHA256 [--export NEW_FOLDER] [--node NODE]
apply   SOURCE.wav EDIT.json HANDOFF_SHA256 NEW.wav [--node NODE]
```

```python
# After the slide example, use the original recording and the saved hold edit.
tool = [sys.executable, "-B", "tools/pitch_handoff.py"]
preview = run(tool + ["preview", wav, "slide-hold/analysis.json", "slide-hold/curve.json", "review"])
trusted = preview["handoffSha256"]  # retain separately in the host
# Audition review/preview.wav before choosing to apply.
inputs = [wav, "review/edit.json", trusted]
checked = run(tool + ["reopen", *inputs, "--export", "editable"])
assert checked == preview["receipt"]
applied = run(tool + ["apply", *inputs, "approved.wav"])
assert applied == checked
assert Path("approved.wav").read_bytes() == Path("review/preview.wav").read_bytes()
```

```sh
python -B tools/test_pitch_handoff.py takes offsets --node node
```

| Operation | Input → result |
|---|---|
| preview | Original + exact analysis and curve bytes → preview.wav, edit.json, stdout {handoffSha256, receipt} |
| reopen | Original + edit.json + trusted hash → verified pitch-render-v1 receipt. Optional export of analysis.json, curve.json and receipt.json |
| apply | Same inputs → verified pitch-render-v1 receipt and a new WAV. Existing paths refused |

- JA　試聴後に採用する編集の handoffSha256 をホスト側で別に保持してください。別の場所で元WAVと edit.json を指定して開き直せます。試聴用WAVは不要です。適用時も毎回元音声から再生成し、WAV全体とレンダー記録の一致を確認してから新規保存します。再編集は取り出したカーブのコピーを変更して再度 preview を実行します。照合値はユーザーの承認や試聴の証明にはなりません。
- EN　Keep handoffSha256 separately in trusted host state for the edit selected after audition. Reopen with the relocated original WAV and edit.json. The preview WAV is optional. Apply renders again from the original, verifies the complete receipt and WAV, then publishes a new file. To revise, edit a copy of the exported curve and preview again. The digest does not establish listener approval.
- ES　Conserve handoffSha256 por separado en el anfitrión tras elegir la edición. Reabra el WAV original y edit.json desde otra ruta sin el WAV de escucha. Al aplicar, se vuelve a renderizar y se comprueban el registro y el WAV completos antes de crear el archivo. Para modificar la edición, cambie una copia de la curva exportada y repita preview. El resumen no acredita la aprobación del oyente.
- ZH　试听选定编辑后，由宿主单独保存可信的 handoffSha256。可在新位置用原始 WAV 和 edit.json 重新打开，无需试听文件。应用时从原音重新渲染，核对整份记录和 WAV 后另存。再次编辑时修改导出曲线的副本并重新预览。摘要不能证明用户已经试听或批准。

Internal pitch-handoff/1 JSON stores analysis and curve as exact UTF-8 strings and receipt as an object. Keep the JSON bytes intact. No embedded original audio. Canonical mono PCM16 WAV (44-byte header), 16–48 kHz, ≤64 MiB, ≤2 s selection, handoff ≤1 MiB. Temporary and output volumes need hard links. Commands return JSON on success and exit 2 on refusal. Existing [session limits and diagrams](../sdk/portable-dsp/README.md#pitch-session-v1) apply because DSP is unchanged.

| Check | Windows x64 · Python 3.12.14 → Node 24.22.3 |
|---|---|
| Renamed originals, separate directories | 4 VocalSet takes × 3 curves + 1 shifted range, 13/13 exact WAVs and receipts |
| Re-edit | Exported analysis and curve bytes exact. A revised point produced a distinct preview and digest |
| Refusals | Wrong handoff digest, changed source outside selection, altered analysis, curve or receipt, existing destination |
| CLI example | f2 hold, 50 ms earlier, 6126-byte edit.json, preview and apply exact |

JA　同一PC内の試験。実DAW・聴感・別OSは未検証。　EN　One machine, no DAW, listening or cross-OS test.　ES　Un equipo, sin DAW, escucha ni pruebas entre sistemas.　ZH　仅在同一台电脑测试，未验证实际 DAW、听感或跨系统兼容性。

<a id="revise-span"></a>
## Revise one voiced span · 有声区間の再編集 · Editar un tramo sonoro · 重编一个有声区间

[Python CLI](pitch_revise_span.py) · [Test](test_pitch_revise_span.py) · [Handoff](#handoff) · [Takes](pitch_edge_study.md#offsets)

```text
python -B tools/pitch_revise_span.py SOURCE.wav EDIT.json TRUSTED_SHA256 START END CENTS NEW_FOLDER [--node NODE]
python -B tools/test_pitch_revise_span.py takes --node node
```

```python
# Run from the repository root with fresh output paths, with the f2 take in takes/.
import json, subprocess, sys
from pathlib import Path

def run(*cmd):
    return json.loads(subprocess.check_output([sys.executable, "-B", *cmd]))

source = "takes/f2_long_straight_a.wav"
handoff = "tools/pitch_handoff.py"
regions = [[264600, 268244, "mono"], [268244, 268684, "mono"], [268684, 272328, "mono"]]
info = run("sdk/portable-dsp/examples/c-api/pitch_session.py", "analyze",
           source, "analysis.json", json.dumps(regions))
curve = dict(format="pitch-curve-v1", analysisSha256=info["analysisSha256"],
             points=[[264600, 100], [272328, 100]])
with Path("curve.json").open("x", encoding="utf8") as stream:
    json.dump(curve, stream)
old = run(handoff, "preview", source, "analysis.json", "curve.json", "before")
new = run("tools/pitch_revise_span.py", source, "before/edit.json", old["handoffSha256"],
          "264600", "268244", "-200", "after")
assert new["changed"] and new["previousHandoffSha256"] == old["handoffSha256"]
# After reviewing after/preview.wav, apply using the new trusted digest.
assert run(handoff, "apply", source, "after/edit.json", new["handoffSha256"],
           "applied.wav") == new["receipt"]
```

| f2 · 44100 Hz · source frames [start, end) | Previous | Revised |
|---|---|---|
| 264600–268244 | +100 cents | −200 cents |
| 268244–268684 | undetected | original PCM |
| 268684–272328 | +100 cents | previous PCM |

- JA　前の記録の spans から有声区間を1つ選び、元音声に対する移調量を整数セントで置き換えます。区間内の従来のカーブは定数になります。外側は以前のレンダーとバイト単位で照合します。未検出・無声音は原音のままです。別名のプレビューを確認後、新しい照合値で適用します。元に戻すには以前の記録と照合値を使います。検出区間は音符の独立性を保証しません。
- EN　Select one complete voiced interval from spans. Replace its internal curve with a constant integer-cent shift relative to the original. Compare all exterior bytes against the prior render. Unvoiced and undetected audio stays dry. Review the new preview and apply with the new digest. Retain the previous record and digest for undo. A voiced span does not establish note isolation.
- ES　Elija un tramo sonoro completo de spans y sustituya su curva por un desplazamiento constante en cents enteros respecto al original. Se comparan los bytes exteriores con el renderizado anterior. Se conserva el original en las partes sordas y sin detección. Revise y aplique con el nuevo resumen. Guarde el registro y el resumen anteriores para deshacer. Un tramo sonoro no garantiza una nota aislada.
- ZH　从 spans 中选择一个完整的有声区间，以相对原音的固定整数音分替换区间内的曲线。逐字节核对区间外与上次渲染一致。清音和未检出部分保留原音。试听后用新摘要应用，保留旧记录和旧摘要以便撤销。有声区间不保证音符隔离。

| CLI result | Meaning |
|---|---|
| previousHandoffSha256, handoffSha256 | Prior and new edit identities |
| revisedFrames, cents, changed | Source bounds, replacement shift, WAV bytes differ from previous render |
| expected-one-voiced-span | Reject partial ranges, multiple spans and protected material |
| invalid-cents, too-many-points | Integer −600…600, maximum 256 curve points including guards |
| fractional-guard | Old curve at start−1 or end cannot be represented exactly in integer cents. No rounding |
| outside-span-changed | Reject exterior drift before creating the preview folder |

Windows x64 · Python 3.12.14 + Node 24.22.3 · 2026-12-22 · 10 matching previews and applications · zero delay and tail

| Measurement | Result |
|---|---|
| 4 VocalSet sustains, two revisions per file, one central 2208-frame window per edit | −200 cents vs original, mean absolute error 0.492 cents, maximum 1.353 cents |
| Controlled 16 kHz signal, first span | 5 Hz vibrato, measured depth 28.36 → 28.51 cents |
| Controlled noise and silence | 3200 unvoiced + 3200 undetected frames unchanged |
| Seams | First difference across every span boundary matched original PCM16 |

- JA　実歌唱の中央440フレームは測定窓より短く区切ったため未検出です。自然な子音を検出した結果ではありません。接続点の測定のみで、実DAW・聴感未確認。レンダー処理は従来のままです。
- EN　The middle 440 vocal frames were deliberately shorter than one analysis window. Natural consonant detection was not tested. Seam checks cover the joins only. No DAW or listening test. Existing boundary figures apply to the unchanged renderer.
- ES　Los 440 fotogramas centrales se dejaron por debajo del tamaño de la ventana. No se evaluaron consonantes naturales. Solo se midieron las uniones. Sin DAW ni escucha. El renderizador no cambió.
- ZH　实唱中间的 440 帧被刻意划为短于分析窗的区间。未验证自然辅音检测。边界仅测接点，未验证实际 DAW 或听感。渲染器未变。

<a id="relative-span"></a>
## Shift a curve · カーブの相対移調 · Transponer una curva · 曲线相对移调

[CLI](pitch_revise_span.py) · [Tests](test_pitch_revise_span.py) · [Prepare f2](#revise-span)

```text
python -B tools/pitch_revise_span.py SOURCE.wav EDIT.json TRUSTED_SHA256 START END CENTS NEW_FOLDER --relative [--node NODE]
```

```python
from pitch_revise_span import replace_span
points = [[0, 10], [15, 40], [23, 0], [40, 17]]
moved = replace_span(points, 10, 30, -30, relative=True)
assert moved == [[0, 10], [9, 28], [10, 0], [15, 10], [23, -30],
                 [29, -24], [30, 7], [40, 17]]
```

| f2 source frame | Previous cents | −200 | +200 |
|---|---:|---:|---:|
| 264600 | −50 | −250 | 150 |
| 266400 | 50 | −150 | 250 |
| 270528 | 50 | −150 | 250 |
| 272328 (exclusive) | 0 | −200 | 200 |

- JA　単一の有声区間で --relative を指定すると、元の各編集点の位置と点間の音程差を保って整数セント分を加えます。指定しない場合は従来どおり定数に置き換えます。再レンダーの入力は元WAVです。内部の終了境界では直前のサンプルまでを移調し、次の区間を保護します。音声の始端・終端には従来の境界処理が適用されます。
- EN　Use --relative to add integer cents throughout one voiced span while retaining control positions and interval differences. Omit it for constant replacement. Always render from the original WAV. At an internal end the last shifted frame is end−1. Existing boundary fades still apply.
- ES　Con --relative se suman cents enteros a un tramo sonoro conservando posiciones e intervalos. Si se omite se mantiene el reemplazo constante. Se renderiza desde el WAV original. En un límite interior el último fotograma transpuesto es end−1. Se mantienen las transiciones.
- ZH　指定 --relative 时，对一个有声区间整体加上整数音分，保留控制点位置及点间音程差。省略时仍按固定音程替换。始终从原始 WAV 渲染。内部结束边界只移调到 end−1，沿用原有边界淡化处理。

| Result | Meaning |
|---|---|
| relative = true | cents is the signed increment. The returned handoff contains ordinary absolute pitch-curve-v1 points. |
| invalid-cents / shift-out-of-range | The increment and every resulting value must each be within ±600 cents. No clipping. |
| fractional-guard / too-many-points | Reject inexact integer boundaries or more than 256 points including guards. Use the earlier handoff to undo. |

Windows x64 · Python 3.12.14 + Node 24.22.3 · 4 VocalSet sustains × ±200 cents · 8/8 matching WAVs and receipts · 8/8 exact inverse renders.

- JA　中央の平坦な2208フレームを各1窓測定し、前のレンダーからの移調量の絶対誤差は平均0.186、最大0.308セントでした。傾斜部は制御点の一致を確認しました。合成音で無声音・未検出部・隣の有声音を保持。実DAWと聴感は未確認です。
- EN　One central 2208-frame window per flat plateau gave mean/max absolute shift errors of 0.186/0.308 cents versus the previous render. Slopes were checked by control points. Controlled audio preserved unvoiced, undetected and neighboring voiced samples. No DAW or listening test.
- ES　Una ventana central de 2208 fotogramas por tramo plano dio errores absolutos medio y máximo de 0,186 y 0,308 cents respecto al renderizado anterior. Se verificaron los puntos de las pendientes. La prueba sintética conservó los tramos sordos, no detectados y sonoros vecinos. Sin DAW ni escucha.
- ZH　每段平坦部分中央测量一个 2208 帧窗口，相对前次渲染的移调绝对误差平均 0.186 音分，最大 0.308 音分。斜坡核对控制点。合成音测试保留了清音、未检出段及相邻有声段。未验证实际 DAW 或听感。

<a id="batch-span"></a>
## Edit multiple spans · 複数区間の一括移調 · Edición por lotes · 多区间批量移调

[Python CLI](pitch_revise_batch.py) · [Engine](pitch_revise_span.py) · [Tests](test_pitch_revise_span.py) · [Prepare f2](#revise-span) · [Apply](#handoff)

```text
python -B tools/pitch_revise_batch.py SOURCE.wav EDIT.json TRUSTED_SHA256 PLAN.json NEW_FOLDER [--node NODE]
python -B tools/test_pitch_revise_span.py takes --node node
```

```python
# Continue the single-span example from the original "before" preview.
plan = [[264600, 268244, -200, "replace"], [268684, 272328, 100, "relative"]]
with Path("edits.json").open("x", encoding="utf8") as f:
    json.dump(plan, f)
batch = run("tools/pitch_revise_batch.py", source, "before/edit.json",
            old["handoffSha256"], "edits.json", "both")
assert batch["edits"] == plan and batch["changed"]
# After auditioning both/preview.wav:
applied = run(handoff, "apply", source, "both/edit.json", batch["handoffSha256"], "both.wav")
assert applied == batch["receipt"]
assert Path("both.wav").read_bytes() == Path("both/preview.wav").read_bytes()
```

| f2 · 44100 Hz · [start, end) | Before | Operation | After |
|---|---:|---|---:|
| 264600–268244 | +100 | replace −200 | −200 |
| 268244–268684 | dry | undetected | dry |
| 268684–272328 | +100 | relative +100 | +200 |

- JA　前のプレビューの照合値と、元フレーム指定の [開始, 終了, セント, 操作] を使います。replace は原音に対する移調量を置き換え、relative は既存カーブに加算します。完全な有声区間を1～40件指定し、元フレーム順に処理します。区間の重複、部分指定、保護区間の指定、上限超過が1件でもあれば全体を拒否します。選択外を前のレンダーと照合し、新規フォルダに試聴用WAVと再開用JSONをまとめて保存します。戻すときは前の記録と照合値を使います。
- EN　Supply the trusted previous digest and 1–40 complete voiced spans as [start, end, cents, mode] in original frames. replace sets a shift from the original. relative adds to the curve. Process in source order. Reject the whole request on overlap, partial spans, protected material or limit violations. Compare all exterior bytes with the previous render before publishing the preview WAV and handoff together in a new folder. Retain the old packet and digest for undo.
- ES　Use el resumen previo de confianza y de 1 a 40 tramos sonoros completos en fotogramas originales [inicio, fin, cents, modo]. replace fija el desplazamiento respecto al original y relative suma a la curva. Se procesan en orden temporal. Solapamientos, tramos parciales, zonas protegidas o límites excedidos cancelan el lote. Tras comprobar el exterior se guardan juntos el WAV y el JSON en una carpeta nueva. Conserve el registro anterior y su resumen para deshacer.
- ZH　使用上次可信摘要，按原始帧指定 1 至 40 个完整有声区间 [起点, 终点, 音分, 模式]。replace 设置相对原音的移调量，relative 在现有曲线上累加。按源帧排序。重叠、局部区间、受保护区间或超限会拒绝整批。核对选区外与上次渲染一致后，一起保存试听 WAV 和 JSON 到新目录。保留旧记录和摘要以便撤销。

| Result | Meaning |
|---|---|
| edits, changed | Source-ordered plan and whole-WAV change flag. The returned handoff stores the resulting curve. |
| invalid-edit-count, invalid-edit, overlapping-edits | Reject empty or oversized lists, malformed rows, duplicate or intersecting ranges |
| invalid-cents, shift-out-of-range, fractional-guard, too-many-points | ±600 integer cents, exact boundary values and maximum 256 points at every step |
| outside-span-changed | Bytes outside the union must match the previous render, including intervening gaps |

Windows x64 · Python 3.12.14 + Node 24.22.3 · VocalSet mono PCM16 44100 Hz · 4/4 WAVs and receipts identical · 8/8 spans identical to separate edits · zero latency and tail.

- JA　各区間中央の2208フレームで原音と比較した絶対誤差は平均0.484、最大0.961セント。中央440フレームは意図的に短い未検出区間です。合成音で無声音と無音の保持、指定順の独立性を確認しました。レンダー処理は従来と同じです。実DAWと聴感は未検証です。
- EN　One central 2208-frame window per span gave mean/max absolute errors of 0.484/0.961 cents against the original. The 440-frame middle region was deliberately too short for detection. Synthetic audio verified noise and silence preservation and order independence. Boundary diagrams still apply to the unchanged renderer. No DAW or listening test.
- ES　Una ventana central de 2208 fotogramas por tramo dio errores absolutos medio y máximo de 0,484 y 0,961 cents. Los 440 fotogramas intermedios eran demasiado breves por diseño. Con audio sintético se comprobaron la conservación del ruido y silencio y la independencia del orden. Sin DAW ni escucha.
- ZH　各段中央 2208 帧测量的绝对误差平均为 0.484 音分，最大 0.961 音分。中间 440 帧故意短于检测窗。合成音验证了噪声与静音保留及顺序无关性。未验证实际 DAW 或听感。

<a id="pitch-history"></a>
## Undo and redo · 取り消しとやり直し · Deshacer y rehacer · 撤销与重做

[Offline CLI](pitch_history.py) · [Test](test_pitch_history.py) · [Prepare f2](#batch-span) · [Handoff](#handoff)

```text
python -B tools/pitch_history.py start SOURCE.wav EDIT.json HANDOFF_SHA256 NEW_FOLDER
python -B tools/pitch_history.py edit SOURCE.wav HISTORY.json HISTORY_SHA256 NEW_FOLDER --plan PLAN.json
python -B tools/pitch_history.py select SOURCE.wav HISTORY.json HISTORY_SHA256 NEW_FOLDER --index 0
python -B tools/pitch_history.py {reopen,undo,redo} SOURCE.wav HISTORY.json HISTORY_SHA256 NEW_FOLDER
python -B tools/test_pitch_history.py takes --node node
```

```python
# Continue the f2 batch example using its original "before" preview and edits.json.
history = "tools/pitch_history.py"
start = run(history, "start", source, "before/edit.json", old["handoffSha256"], "v0")
edit = run(history, "edit", source, "v0/history.json", start["historySha256"],
           "v1", "--plan", "edits.json")
back = run(history, "undo", source, "v1/history.json", edit["historySha256"], "back")
again = run(history, "redo", source, "back/history.json", back["historySha256"], "again")
initial = run(history, "select", source, "v1/history.json", edit["historySha256"],
              "initial", "--index", "0")
assert initial == back
assert back["receipt"] == start["receipt"] and again == edit
assert Path("again/preview.wav").read_bytes() == Path("both.wav").read_bytes()
# After review, apply the selected version using its handoff digest.
assert run(handoff, "apply", source, "again/edit.json", again["handoffSha256"],
           "selected.wav") == again["receipt"]
```

| f2 · 44100 Hz | cursor | undoCount | redoCount | WAV SHA-256 prefix |
|---|---:|---:|---:|---|
| start | 0 | 0 | 0 | c772c1e0a2f4 |
| edit (2 spans) | 1 | 1 | 0 | 672a959c8e3d |
| undo | 0 | 0 | 1 | c772c1e0a2f4 |
| redo | 1 | 1 | 0 | 672a959c8e3d |

- JA　開始時のプレビューを第0版とし、1回の一括編集で1版進みます。各操作は新しいフォルダに history.json、選択中の edit.json、試聴用 preview.wav を出力します。元WAVと履歴を移動しても、別途保管した historySha256 で開き直せます。適用には選択版の handoffSha256 を使います。取り消し後に編集すると新しい履歴のやり直し候補は消えます。以前のフォルダから元の分岐を再開できます。
- EN　Version zero is the starting preview. Each batch adds one version. Every action creates a new folder with history.json, the current edit.json and preview.wav. Relocate the original WAV and history together or separately. Keep historySha256 independently for reopening and use handoffSha256 for application. Editing after undo drops redo entries from the new history only. Keep the prior folder to revisit that branch.
- ES　La vista previa inicial es la versión cero. Cada lote añade una versión. Cada acción crea una carpeta con history.json, edit.json y preview.wav. Para reabrir tras mover el WAV y el historial, conserve historySha256 por separado. Aplique con handoffSha256. Editar después de deshacer elimina las opciones de rehacer solo en la nueva rama. La carpeta anterior conserva la otra rama.
- ZH　初始预览为第零版，每次批量编辑新增一版。每步在新目录中生成 history.json、当前 edit.json 和 preview.wav。移动原始 WAV 与历史文件后，用单独保存的 historySha256 重新打开。应用时使用 handoffSha256。撤销后再编辑只清除新分支的重做记录，原目录仍可恢复旧分支。

| pitch-history/1 | Contract |
|---|---|
| versions, cursor | Exact handoff strings for one analysis, zero-based cursor. No WAVs or host paths in the history. |
| history-full, history-too-large | 16 versions including the starting edit, 1 MiB total JSON. No silent eviction. |
| expected-index-only-for-select, invalid-index | Supply an integer from 0 through len(versions) − 1 for select or restore. No output on error. |
| nothing-to-undo, nothing-to-redo | Stop at either end. No new folder. |
| untrusted-record, stale-analysis, stale-version | Reject digest or source mismatches. Node verifies the selected render from the original. |
| unchanged-curve | Identical curve data does not consume a version. |

JA　解析を変えた場合は新しい履歴を開始します。　EN　Start a new history when analysis changes.　ES　Inicie otro historial si cambia el análisis.　ZH　分析变更后请新建历史。

Windows x64 · Python 3.12.14 + Node 24.22.3 · 4 VocalSet takes · 4/4 undo and 4/4 redo WAVs and edit records exact after relocation · two-version history sizes 11178–11246 bytes.

- JA　合成音で分岐、履歴上限、古い照合値、原音変更、無声音と無音の保持を確認しました。既存のレンダー処理と境界図はそのままです。実DAW・聴感・他OSは未検証です。
- EN　Controlled audio covered branching, version limit, stale digest, changed source and preserved noise and silence. Renderer and boundary figures are unchanged. No DAW, listening or cross-OS checks.
- ES　Se probaron ramas, límite de versiones, resumen obsoleto, fuente modificada y conservación de ruido y silencio con audio sintético. Sin DAW, escucha ni pruebas entre sistemas.
- ZH　合成音验证了分支、版本上限、过期摘要、原音变更及噪声与静音保留。未验证实际 DAW、听感或跨系统兼容性。

### Direct selection · Experimental

Windows x64 · Python 3.12.14 · Node 24.19.0 · VocalSet 4/4 · select 0 = undo (history.json, edit.json, preview.wav).

- JA　同じ履歴内の版番号を指定すると、元音声からその版だけを再レンダーします。初版は0です。後続の版も残り、適用は別操作です。
- EN　Select a version within the verified history (first index 0). Only that version renders from the source. Later versions remain available. Apply separately.
- ES　Seleccione una versión del historial verificado desde el índice 0. Solo esa versión se renderiza desde el original. Las posteriores se conservan. Aplique por separado.
- ZH　在已核验的历史中按编号选版（从 0 开始）。只从原音重新渲染所选版本，保留后续版本，另行应用。

### External requests · Planned

- JA　外部デバイスやLLMからの編集・別案生成指示は、ホストが共通の編集提案として受け取る想定です。ホストが対応機能、元音声の識別情報、履歴の照合値、フレーム区間と音程差（cent）を検証し、Portable DSPで試聴用の候補を生成します。適用はホスト側で別途承認します。EXTは機器の接続状況を示します。どちらの経路も未実装です。
- EN　A host would accept device or LLM requests for edits or variants as shared proposals. It would check capabilities, source identity, history digest, frame range and cents before previewing via Portable DSP. Apply requires separate host approval. EXT tracks devices. Neither route is implemented.
- ES　El anfitrión recibiría propuestas de edición o variantes de dispositivos o LLM. Antes de la escucha con Portable DSP comprobaría capacidades, fuente, resumen del historial, intervalo de cuadros y cents. Aplicar requeriría aprobación aparte. EXT indica dispositivos. Ambas vías están pendientes.
- ZH　宿主计划以统一提案接收外设或 LLM 的编辑或变体请求，核验能力、原音标识、历史摘要、帧区间及音分偏移后，通过 Portable DSP 生成试听版本。应用须由宿主另行批准。EXT 仅指外设。两条路径均未实现。

<a id="natural-breaks"></a>

### Natural breaks · Experimental

[Regression test](test_pitch_phrases.py) · [VocalSet sources and credits](../sdk/portable-dsp/examples/c-api/pitch_listen.json)

```sh
python -B tools/test_pitch_phrases.py artifacts/pitch-listen-v1
```

Windows x64 · Python 3.12.14 · Node 24.19.0 · mono PCM16 · 44100 Hz · pitch-history/1

| Take | Source frames [start, end) | Shift (cent) | Measured errors (cent) |
|---|---|---:|---|
| f1 | 273420–302676 | −200 | +2.425, −0.758, −1.205 |
| f1 | 338556–361620 | +200 | +0.510, −0.021, −0.321 |
| m2 | 79380–90972 | −200 | −1.200, +0.029, −0.468 |
| m2 | 142860–167580 | +200 | −0.036, +0.087, −0.444 |

| Take | Unedited frames between targets | Short voiced island kept dry |
|---|---:|---|
| f1 | 35880 | — |
| m2 | 51888 | [138444, 140652) |

- JA　2秒の単音解析で検出した8832フレーム以上の有声区間を順に編集。各区間中央の連続3窓（各2208フレーム）で共通解析による移調誤差の絶対値の中央値を10 cent未満とする回帰試験です。未検出区間と編集範囲外は直前の版と一致し、境界の隣接サンプル差の変化、遅延、追加フレームはいずれも0。初回編集のWAVと編集記録を完全復元しました。境界図の処理は同じです。試聴・実DAWは未検証です。
- EN　Edit the two voiced spans of at least 8832 frames in each two-second mono analysis in sequence. Require median absolute shift error below 10 cents over three adjacent 2208-frame central windows using the shared estimator. Undetected gaps and all samples outside each edit matched the preceding version. Boundary step changes, delay and added frames were zero. Restoring the first edit reproduced WAV and edit bytes. Same boundary processing as illustrated. No listening or DAW test.
- ES　Se editaron en orden dos tramos sonoros de al menos 8832 cuadros por análisis mono de dos segundos. El estimador común exige un error absoluto mediano inferior a 10 cents en tres ventanas centrales contiguas de 2208 cuadros. Pausas sin detección y exterior intactos. Sin cambio del salto de borde, latencia ni cuadros añadidos. WAV y registro de la primera edición idénticos al restaurar. Sin escucha ni DAW.
- ZH　每段两秒单声道分析依次编辑两个至少 8832 帧的有声区间。用共用分析器测量中央三个连续的 2208 帧窗口，移调绝对误差中位数须低于 10 音分。未检出区间及编辑范围外与前一版一致。边界相邻采样差的变化、延迟和新增帧均为零。恢复第一版后 WAV 和编辑记录逐字节一致。未试听或验证实际 DAW。

<a id="phrase-listen"></a>

### Phrase boundary A/B · Experimental

[Prepare and decode](pitch_phrase_listen.py) · [Check](test_pitch_phrase_listen.py) · [Source frames and credits](#natural-breaks)

```sh
python -B tools/pitch_phrase_listen.py prepare artifacts/pitch-listen-v1 review
python -B tools/test_pitch_phrase_listen.py review artifacts/pitch-listen-v1
# After a listening session
python -B tools/pitch_phrase_listen.py decode review/key.json pitch-edge-answers.json
```

Windows x64 · Python 3.12.14 · Node 24.19.0 · 16 WAV clips · 8 boundaries × 3 pairs · 24 simulated answers · 4 rejected inputs.

- JA　新規フォルダーに生成し、聴取者には listen.html のみを渡します。小音量から始め、中央のクリックや音量の落ち込みを比べます。各境界の前後150 msを外端のみ5 msフェードし、200 msの間隔で2回再生します。baseline は原音、trial は移調後。順序を入れ替えた2組と原音同士の対照1組を無作為に並べます。音程差は聴き取れるため、隠すのはラベルのみです。回答は同じ回の key.json と照合します。模擬回答のみで、聴感評価は未実施です。
- EN　Use a new folder. Share only listen.html. Start quietly and compare clicks or dips at the center. Each ±150 ms excerpt fades only the outer 5 ms and repeats after 200 ms. Each boundary has both orders of original (baseline) and transposed (trial), plus an identical original pair. Order is randomized. Only labels are hidden, pitch can reveal the edit. Decode with the matching key.json. Simulated answers only, no listening judgment.
- ES　Use una carpeta nueva y comparta solo listen.html. Empiece a volumen bajo y compare clics o caídas en el centro. Cada fragmento de ±150 ms tiene fundidos exteriores de 5 ms y se repite tras 200 ms. Se mezclan ambos órdenes del original (baseline) y la transposición (trial) y un par idéntico del original. Solo se ocultan las etiquetas. Use el key.json correspondiente. Solo respuestas simuladas, sin valoración humana.
- ZH　使用新目录，只分享 listen.html。从低音量开始，比较中央的咔哒声或音量下降。边界前后各 150 ms，仅外端淡化 5 ms，间隔 200 ms 后重复。随机排列原音（baseline）与移调音（trial）的两种顺序及一组相同原音。只隐藏标签，音高可能暴露编辑。用同次 key.json 解读。仅验证模拟回答，未做人工听评。

#### Multiple sessions · Experimental

```sh
python -B tools/pitch_phrase_listen.py reissue review review2
# Give each listener only their own listen.html. Save the two responses separately.
python -B tools/pitch_phrase_listen.py summarize --pair review/key.json first.json --pair review2/key.json second.json
```

Windows x64 · Python 3.12.14 · Node 24.19.0 · pitch-phrase-summary/1 · 2 simulated sessions × 8 boundaries × (2 comparisons + 1 control) · 32 comparisons, 16 controls · no human data.

- JA　同じ版の試聴ページとキーを照合し、音声を変えずに新しい試聴順とキーを発行します。1人に1ページを割り当てます。集計単位はセッションで、個人の識別はしません。各境界の comparisons は原音・編集音・差なし・判断保留、controls は原音同士の回答です。対照による除外はしません。重複や照合失敗があれば全体を拒否します。模擬回答と実際の回答は別に管理してください。
- EN　Reissue verifies the same-version page and key, then reshuffles the existing clips under a fresh key. Assign one page per listener. Sessions do not identify people. Each boundary separates comparisons (baseline, trial, same, unsure) from original-only controls (A, B, same, unsure). Controls never exclude votes. Duplicate or mismatched sessions reject the entire batch. Keep simulations separate from human responses.
- ES　Se verifican la página y la clave de la misma versión y se barajan los mismos clips con otra clave. Asigne una página por oyente. Se cuentan sesiones, sin identificar personas. Cada límite separa comparaciones y controles de dos originales, sin excluir votos. Una sesión duplicada o incompatible invalida el lote. Separe simulaciones y respuestas humanas.
- ZH　核验同版本页面与密钥后，复用原片段，重新随机排序并生成新密钥。每人分配一页。按会话计数，不识别个人。每处边界分别统计比较与原音对照，不按对照结果剔除回答。重复或不匹配的会话会导致整批拒绝。请分开管理模拟回答和真人回答。

<a id="restore-span"></a>

### Restore one voiced span · Experimental

[CLI](pitch_history.py) · [Curve and PCM checks](pitch_revise_span.py) · [Regression](test_pitch_restore.py) · [Source frames](#natural-breaks)

```sh
python -B tools/pitch_history.py restore m2_long_straight_a.wav 2/history.json HISTORY_SHA256 restored --index 0 --span 79380 90972
python -B tools/test_pitch_restore.py artifacts/pitch-listen-v1
```

Windows x64 · Python 3.12.14 · Node 24.19.0 · pitch-history/1 · 2 VocalSet takes × 2 spans · 4 exact restores, 4 undo, 4 redo · 8 refusals. m2 version 2 → 3, [79380, 90972) from version 0, 380115 frames, zero latency and tail. Additional m2 restoration, −100 → +150 → +100 cent in the first span, +200 cent retained in the second.

- JA　前半だけを初版に戻し、後半の移調を残す例です。HISTORY_SHA256 は別に保管した履歴の照合値です。同じ解析の有声区間を開始フレーム以上・終了フレーム未満で1つ指定します。元音声から再レンダーし、内側は指定版、外側は現在版のPCMと一致した場合に新しい版を作ります。適用は別操作です。通常の編集と同じ履歴上限・分岐・境界処理です。
- EN　Restore the first phrase from version zero while keeping the later shift. Replace HISTORY_SHA256 with the independently retained history digest. Select one exact voiced span [start, end) in the same analysis. Re-render from source. PCM must match the donor inside and current version outside. This adds one preview under normal history limits, branching and boundary processing. Apply separately.
- ES　Restaure la primera frase desde la versión cero y conserve la segunda transposición. Sustituya HISTORY_SHA256 por el resumen guardado aparte. Elija un tramo sonoro completo [inicio, fin) del mismo análisis. Al renderizar desde el original, el PCM debe coincidir con la versión elegida dentro y la actual fuera. Se añade una vista previa con los mismos límites, ramas y bordes. Aplique por separado.
- ZH　从第零版恢复前一句，保留后一句的移调。用单独保存的历史摘要替换 HISTORY_SHA256。指定同一分析中的一个完整有声区间 [起点, 终点)。从原音重渲染，区间内 PCM 须与指定版一致，区间外须与当前版一致。新增一个预览版本，沿用历史上限、分支和边界处理，另行应用。

| Refusal | Condition |
|---|---|
| invalid-index / expected-span-only-for-restore | Missing or invalid donor index, missing span or span on another command |
| expected-one-voiced-span | Partial, unvoiced, undetected or combined range |
| fractional-guard / too-many-points | A required endpoint is not an integer cent or the curve exceeds 256 points |
| unchanged-span / restore-mismatch / outside-span-changed | No PCM change, donor mismatch or changed exterior |

#### Restore multiple spans · Experimental

[Regression](test_pitch_restore_many.py) · pitch-history/1 · Windows x64 · Python 3.12.14 · Node 24.19.0

```json
[[79380,90972,0],[142860,167580,2]]
```

```sh
python -B tools/pitch_history.py restore-many m2_long_straight_a.wav current/history.json HISTORY_SHA256 restored --plan restore.json
python -B tools/test_pitch_restore_many.py artifacts/pitch-listen-v1
```

- JA　上の配列を restore.json に保存し、HISTORY_SHA256 を現在の履歴の照合値に置き換えます。例では前半を版0、後半を版2から復元します。各行は開始フレーム、終了フレーム（含まず）、同じ履歴の版番号です。重複しない有声区間を1〜40件指定します。変更のない区間や不正な指定が1件でもあれば全体を拒否します。成功時はプレビュー1版を追加し、1回のUndoで全区間が戻ります。適用は別操作です。
- EN　Save the array as restore.json and substitute the trusted current history digest. Each row gives start frame, exclusive end and version in the input history. The example takes the first phrase from version 0 and the second from version 2. Supply 1–40 disjoint complete voiced spans. Invalid or unchanged spans reject the entire request. One new preview, one undo. Apply separately.
- ES　Guarde la matriz en restore.json y use el resumen verificado del historial actual. Cada fila indica inicio, fin exclusivo y versión del mismo historial. Se recuperan las frases de las versiones 0 y 2. Indique de 1 a 40 tramos sonoros completos sin solapamiento. Un tramo inválido o sin cambio cancela todo. Una vista previa y un solo deshacer. Aplique por separado.
- ZH　将数组保存为 restore.json，替换当前历史的可信摘要。每行依次为起始帧、结束帧（不含）及同一历史的版本号。示例分别从第 0 和第 2 版恢复两句。指定 1 至 40 个不重叠的完整有声区间。任一区间无变化或无效则整批拒绝。新增一个预览版本，可一次撤销，另行应用。

| Saved VocalSet histories | Mixed donors | Reversed plan | Shared donor | Undo / redo | Rejected plans |
|---|---|---|---|---|---|
| m2, f1 · two spans each | 2/2 exact | 2/2 exact | 2/2 exact | 2/2 each | 14/14 |

The same 256-point, integer-cent, 16-version and 1 MiB limits apply. No DAW or human listening evidence.

<a id="history-diff"></a>

### Compare two versions · Experimental

[Read-only CLI](pitch_history_diff.py) · [Regression](test_pitch_history_diff.py) · [Restore](#restore-span)

```sh
python -B tools/pitch_history_diff.py m2_long_straight_a.wav 2/history.json HISTORY_SHA256 --index 0
python -B tools/test_pitch_history_diff.py artifacts/pitch-listen-v1
```

- JA　別に保存した履歴の照合値を HISTORY_SHA256 に指定します。現在版と指定版を元音声から再レンダーし、各区間のカーブの違いとPCMが異なるフレーム数を別々に返します。未検出区間でカーブだけを変えても復元候補にはなりません。履歴は変更しません。候補を確認し、必要な行だけを配列として保存して同じ履歴と照合値で restore-many に渡します。復元時の上限や境界の制約は引き続き適用されます。
- EN　Use the independently saved history digest. Re-render the current and indexed versions from source. Each span reports curve differences and a separate count of unequal PCM frames. A curve-only change in an undetected span is excluded. History stays intact. Save selected candidate rows as an array for restore-many with the same history and digest. Normal restore limits and guards still apply.
- ES　Use el resumen guardado aparte. Renderice desde el original la versión actual y la indicada. Se informan por separado cambios de curva y cuadros PCM distintos por tramo. Los cambios de curva sin efecto audible en el PCM de tramos no detectados quedan fuera. El historial no cambia. Guarde las filas elegidas como matriz para restore-many con el mismo historial y resumen. Rigen los límites habituales.
- ZH　使用单独保存的历史摘要，从原音重渲染当前版和指定版。逐区间分别报告曲线变化和 PCM 不同的帧数。未检出区间仅改变曲线时不列为候选。历史保持不变。选定候选行后保存为数组，使用相同历史和摘要交给 restore-many，仍受恢复限制。

| pitch-history-diff/1 | Meaning |
|---|---|
| cursor, comparedIndex | Current and requested zero-based versions in the same history |
| curveChanged | Exact linear offsets differ at one or more integer frames in [startFrame, endFrameExclusive). Redundant knots do not count. |
| changedPcmFrames | Unequal mono PCM16 samples, independent of perceived loudness or pitch |
| restoreCandidates | [start, end, comparedIndex] for complete voiced spans with PCM changes. Empty is valid. No automatic apply. |
| untrusted-record / invalid-index / stale-analysis | History digest mismatch, invalid version or changed source. No comparison returned. |

Windows x64 · Python 3.12.14 · Node 24.19.0 · saved VocalSet histories, version 2 versus 0 · 8 rejected inputs · no listening or DAW test.

| Take | First span changed frames | Between targets | Last span changed frames | Restored WAV |
|---|---:|---:|---:|---|
| m2 | 10883 | 0 | 24363 | exact |
| f1 | 29059 | 0 | 22935 | exact |

<a id="restore-diff"></a>

### Preview selected differences · Experimental

[CLI](pitch_restore_diff.py) · [Comparison](#history-diff) · [Regression](test_pitch_history_diff.py) · [Apply separately](#handoff)

```sh
python -B tools/pitch_history_diff.py m2_long_straight_a.wav 2/history.json HISTORY_SHA256 --index 0 > comparison.json
python -B tools/pitch_restore_diff.py m2_long_straight_a.wav 2/history.json HISTORY_SHA256 comparison.json selected --index 0 --span 79380 90972
```

- JA　履歴作成時に別途保存した照合値を HISTORY_SHA256 に指定します。比較結果を確認してから、戻したい有声区間の開始・終了フレーム（終了を含まず）を指定します。後半も戻す場合は同じコマンドに `--span 142860 167580` を追加します。現在版と指定版を元音声から再レンダーして比較結果を照合し、選択した区間を1版にまとめます。新規フォルダーに履歴・編集記録・試聴用WAVを保存します。適用は別操作です。
- EN　Use the history digest retained independently when creating the history. Review the comparison, then select exact half-open voiced spans. Append `--span 142860 167580` to include the second phrase. Both versions render again from source to verify the comparison. One revision in a fresh folder contains history, edit and preview WAV. Apply separately.
- ES　Use el resumen guardado por separado al crear el historial. Revise la comparación y seleccione tramos sonoros completos con fin exclusivo. Añada `--span 142860 167580` para incluir la segunda frase. Se vuelven a renderizar ambas versiones desde el original para verificar el informe. Se guarda una revisión en otra carpeta con historial, edición y WAV de escucha. Aplique por separado.
- ZH　用创建历史时单独保存的摘要替换 HISTORY_SHA256。检查比较结果后指定完整有声区间，结束帧不含在内。追加 `--span 142860 167580` 可同时恢复后一句。从原音重渲染两版并核验报告。新目录中保存一个新版本的历史、编辑记录及试听 WAV。另行应用。

| Contract | Behavior |
|---|---|
| pitch-history-diff/1 | UTF-8 JSON. Object order and whitespace may vary. Values, types and array order must match a fresh comparison. |
| --index, --span | Expected donor version and 1–40 distinct candidate ranges. Existing restore limits apply. |
| comparisonSha256, previousHistorySha256, restored | CLI result binds the input report bytes, prior history digest and sorted [start, end, version] rows. |
| stale-comparison, untrusted-record, stale-analysis | Reject a different history, donor or source. |
| comparison-mismatch, invalid-selection, duplicate-selection, not-a-candidate | Reject the entire selection without publishing partial output. |

Windows x64 · Python 3.12.14 · Node 24.19.0 · saved m2/f1 histories · 2 isolated previews with unchanged exteriors · 2 reversed-order batches identical to restore-many (WAV, edit, history) · 18 refusals · no DAW or listening test.

<a id="node-history"></a>

### Direct Node history replay · Experimental

[Node 24](../sdk/portable-dsp/examples/c-api/pitch_render.cjs) · [Test](test_pitch_history_node.py) · [History](#pitch-history)

Development example · Node 24. Open a pitch-history/1 version from the source WAV and history. Supply the independently retained history digest. Omit the zero-based index for the current version. Only the chosen version is rendered and checked against its receipt. The history stays unchanged.

開発中のNode 24用サンプルです。元WAVと pitch-history/1 の履歴、別途保存した履歴の照合値を渡します。版番号は0始まりで、省略すると現在版です。選んだ版だけを再レンダーして記録と照合します。履歴は変更しません。

Ejemplo en desarrollo para Node 24. Abra pitch-history/1 con el WAV original y el resumen del historial guardado aparte. El índice empieza en cero. Si se omite, se usa la versión actual. Solo se renderiza y verifica la elegida. El historial queda intacto.

Node 24 开发示例。提供原 WAV、pitch-history/1 历史及单独保存的历史摘要。版本从 0 开始，省略时使用当前版本。仅重新渲染所选版本并核对记录，不修改历史。

```sh
node sdk/portable-dsp/examples/c-api/pitch_render.cjs history renamed.wav moved.json HISTORY_SHA256 current.wav
node sdk/portable-dsp/examples/c-api/pitch_render.cjs history renamed.wav moved.json HISTORY_SHA256 initial.wav 0
python -B tools/test_pitch_history_node.py artifacts/pitch-listen-v1
```

| Input or check | Contract |
|---|---|
| history.json | Up to 16 handoffs and 1 MiB. Supply the SHA-256 of the exact file separately. All versions share one analysis and must match their analysis and curve digests. |
| source.wav | Canonical mono PCM16. The selected receipt must match the full re-render including source identity, source frames, dry spans, frame count and WAV hash. |
| Output | New WAV and JSON receipt on stdout. Existing paths are never replaced. A failed check returns exit 2. The cursor is unchanged. |
| Errors | untrusted-record, invalid-index, invalid-cursor, stale-version, different-analysis, duplicate-key, receipt-mismatch, stale-analysis |

Windows x64 · Python 3.12.14 → Node 24.19.0 · f1 and m2, 44100 Hz · first phrase −100 → +150 → +100 cent, later phrase 0 or +200 cent. Four exact WAVs and receipts after relocation, 18 refusals. Four legacy render/reopen checks matched. No DAW or listening test. Boundary processing is unchanged.

<a id="native-handoff"></a>

### Native handoff replay · Experimental

[Python CLI](pitch_handoff.py) · [C++ worker](../sdk/portable-dsp/examples/pitch_pcm.cpp) · [Regression](test_pitch_history_node.py)

```sh
node sdk/portable-dsp/examples/c-api/pitch_render.cjs --native ABSOLUTE_PITCH_PCM history source.wav history.json HISTORY_SHA256 recalled.wav 0
python -B tools/pitch_handoff.py reopen source.wav edit.json HANDOFF_SHA256 --native ABSOLUTE_PITCH_PCM
python -B tools/pitch_handoff.py apply source.wav edit.json HANDOFF_SHA256 applied.wav --native ABSOLUTE_PITCH_PCM
python -B tools/test_pitch_history_node.py artifacts/pitch-listen-v1 --native ABSOLUTE_PITCH_PCM
```

- JA　信頼する pitch_pcm の絶対パスをホストから渡します。履歴には履歴の照合値、選択版の edit.json にはその版の照合値を使います。reopen は記録を照合し、apply は別の新規WAVを作ります。省略時はNode単独です。指定時に失敗しても自動で切り替えません。
- EN　Supply a trusted absolute worker path. Use the history digest for history and the selected handoff digest for edit.json. Reopen checks the receipt. Apply creates a separate new WAV. Node alone remains the default. No fallback on native failure.
- ES　Indique una ruta absoluta de confianza. Use el resumen del historial para history y el de la versión elegida para edit.json. Reopen verifica el registro. Apply crea otro WAV. Node es la opción predeterminada. Un error nativo detiene la operación.
- ZH　由宿主传入可信程序的绝对路径。历史和所选版本的 edit.json 分别使用各自的摘要。reopen 核验记录，apply 新建 WAV。默认仅使用 Node。指定原生程序后若失败则停止。

Windows x64 · Python 3.12.14 · Node 24.19.0 · existing pitch_pcm.exe SHA-256 `aaa4d3978cb8efcdf25f4a6cb2f3843ca274246cf54fe54305dc5ecad0790084`. Saved f1/m2 analyses, newly generated shaped edits at 44100 Hz. Current and initial versions matched the full WAV and receipt in all four cases. Both history routes rejected 18 invalid inputs each. Native handoff rejected 8 relative or missing paths. Same renderer boundaries. Fresh builds tested below. No DAW or human listening check.

<a id="native-history-preview"></a>

### Native history preview · Experimental

[CLI](pitch_history.py) · [Verification](test_pitch_history_node.py) · [Worker](../sdk/portable-dsp/examples/pitch_pcm.cpp)

```sh
python -B tools/pitch_history.py undo source.wav history.json HISTORY_SHA256 previous --native ABSOLUTE_PITCH_PCM
python -B tools/test_pitch_history_node.py artifacts/pitch-listen-v1 --native ABSOLUTE_PITCH_PCM
```

- JA　履歴の照合値と信頼する pitch_pcm の絶対パスを指定します。履歴操作の最終プレビューをNode経由でC++処理し、WAVと記録を照合して新しいフォルダーに保存します。解析と編集案の作成は従来どおりです。省略時はNode単独、指定時の失敗は出力なしです。適用は別操作です。
- EN　Supply the retained history digest and absolute path of a trusted pitch_pcm. Node uses C++ for final preview replay and checks the WAV and receipt before publishing the new folder. Analysis and draft generation are unchanged. Omit --native for Node alone. Failure publishes nothing. Apply separately.
- ES　Indique el resumen del historial y la ruta absoluta de un pitch_pcm de confianza. Node usa C++ para la vista previa final y verifica el WAV y el registro antes de crear la carpeta. El análisis y el borrador no cambian. Sin --native se usa Node solo. Si falla no hay salida. Aplique aparte.
- ZH　提供历史摘要和可信 pitch_pcm 的绝对路径。Node 通过 C++ 重渲染最终预览，核验 WAV 和记录后再发布新目录。分析与草稿生成不变。省略 --native 时仅用 Node，失败时不输出，另行应用。

Windows x64 · source `ca0ade151f48b69ab4f0657ae8f6dce43e22b354` · Python 3.12.14 · Node 24.19.0 · fresh worker builds from exported sources. Build from sdk/portable-dsp with the matching compiler in PATH.

```sh
clang++ -std=c++17 -O2 -ffp-contract=off -fno-fast-math -static -Iinclude examples/pitch_pcm.cpp -o llvm.exe
cl /std:c++17 /O2 /fp:strict /EHsc /MT /Iinclude examples/pitch_pcm.cpp /Fe:msvc.exe
```

| Worker | Shaped current and initial WAVs and receipts | Undo / redo / select | Missing worker, no output |
|---|---|---|---|
| LLVM-MinGW Clang 23.1.6 | 4/4 | 2/2 each | 2/2 |
| MSVC 19.44.35230 | 4/4 | 2/2 each | 2/2 |

Saved m2 and f1 analyses at 44100 Hz, freshly generated curves and moved histories. Native start and edit, direct history replay and handoff apply matched the reference. The default Node path also passed. No new boundary algorithm, DAW, listening or cross-OS test.

<a id="native-donors"></a>

### Native replay during comparison and restore · Experimental

[History](pitch_history.py) · [Comparison](pitch_history_diff.py) · [Selection](pitch_restore_diff.py) · [Batch test](test_pitch_restore_many.py) · [Diff test](test_pitch_history_diff.py)

```sh
python -B tools/pitch_history_diff.py source.wav history.json HISTORY_SHA256 --index 0 --native ABSOLUTE_PITCH_PCM > comparison.json
python -B tools/pitch_restore_diff.py source.wav history.json HISTORY_SHA256 comparison.json selected --index 0 --span 79380 90972 --native ABSOLUTE_PITCH_PCM
python -B tools/pitch_history.py restore-many source.wav history.json HISTORY_SHA256 restored --plan restore.json --native ABSOLUTE_PITCH_PCM
```

- JA　ホストが指定した同じC++実行ファイルで、比較対象、現在版、復元元、最終プレビューを再レンダーします。一括復元では同じ復元元を1回だけ照合します。比較レポートの再照合は別に実施します。いずれかの照合に失敗すると新しい版は保存されません。解析と編集案作成はPython、適用は別操作です。
- EN　The same host-selected C++ worker replays both comparison versions, the current edit, each distinct donor once per restore batch and the final preview. Report verification is separate. Any mismatch stops publication. Python handles analysis and drafts. Apply separately.
- ES　El mismo ejecutable C++ elegido por el anfitrión reproduce las versiones comparadas, la actual, cada versión de origen una vez por lote y la vista previa final. El informe se verifica aparte. Una discrepancia cancela el lote. Python mantiene el análisis y el borrador. Aplique por separado.
- ZH　由宿主指定同一个 C++ 程序重渲染比较双方、当前版、各来源版本和最终预览。每批恢复中每个来源版本仅核验一次，比较报告单独核验。任一不匹配均不保存新版。Python 仍负责分析和草稿，另行应用。

Windows x64 · Python 3.12.14 · Node 24.19.0 · saved VocalSet m2/f1 histories at 44100 Hz · reused [Clang and MSVC workers](#native-history-preview). No DSP boundary changes, DAW or listening test.

| Route | Mixed donors | Shared donor | Invalid second donor, no output | Single / batch diff previews |
|---|---|---|---|---|
| Node + Clang 23.1.6 | 2/2 | 2/2 | 2/2 | 2/2 each |
| Node + MSVC 19.44.35230 | 2/2 | 2/2 | 2/2 | 2/2 each |
| Node default | 2/2 | 2/2 | 2/2 | 2/2 each |

<a id="adjacent-restore"></a>

### Adjacent voiced spans · Experimental

[Implementation](pitch_revise_span.py) · [Test](test_pitch_adjacent.py) · [VocalSet credits](../sdk/portable-dsp/examples/c-api/pitch_listen.json)

```sh
python -B tools/test_pitch_adjacent.py artifacts/pitch-listen-v1 --native LLVM_PITCH_PCM --native MSVC_PITCH_PCM
```

- JA　連続する有声区間を一括復元するときは、最終カーブに残る点だけで整数セント条件と256点の上限を判定します。切れ目の直前は左の版、切れ目からは右の版です。同じカーブが連続するときは内部の分割点を追加しません。残す側に必要な値が整数でなければ丸めずに拒否します。
- EN　Batch restore checks integer guards and the 256-point limit on the final curve. The frame before the cut belongs to the left version and the cut itself to the right. Adjacent identical curves need no extra knot. A required fractional guard still rejects the batch.
- ES　Se comprueban los límites enteros y los 256 puntos en la curva final. El cuadro anterior al corte pertenece a la izquierda y el del corte a la derecha. Curvas idénticas contiguas no requieren otro punto. Un límite fraccionario necesario invalida el lote.
- ZH　批量恢复按最终曲线检查整数音分边界和 256 点上限。切点前一帧取左侧版本，切点本身取右侧版本。相邻相同曲线无需新增内部点。必须保留的边界若为非整数音分则拒绝整批。

| VocalSet | Left [start, cut) | Right [cut, end) |
|---|---|---|
| f1 | 66150–70014 | 70014–73878 |
| f2 | 264600–268464 | 268464–272328 |
| m1 | 88200–92064 | 92064–95928 |
| m2 | 44100–47964 | 47964–51828 |

Windows x64 · Python 3.12.14 · Node 24.19.0 alone and with existing Clang 23.1.6 / MSVC 19.44.35230 workers. Four sustained vowels split at their midpoints, 44100 Hz. Left −150 → +100 → −50 cent, right +120 → −100 → +150 cent. The displaced ramp from 0 to 1 cent has a half-cent value at the cut. Mixed and shared donor WAVs matched 12/12 each, including the original samples on either side of the cut. Left-only restoration rejected 12/12. Curve-only checks accepted 256 final points and rejected 257. Same DSP fades. No listening or DAW test.

<a id="adjacent-edit"></a>

### Adjacent pitch edits · Experimental

[Batch syntax](#batch-span) · [Fixtures and command](#adjacent-restore) · [Curve implementation](pitch_revise_span.py)

```json
[[66150,70014,100,"relative"],[70014,73878,-200,"replace"]]
```

- JA　f1 の例では70013フレームまで既存カーブに100 cent加算し、70014からは原音に対する差を−200 centに固定します。各区間を編集前のカーブから計算します。同じ加算量が連続するときは内部に不要な点を作りません。残す境界値が整数でない場合、±600 centを超える場合、完成後に256点を超える場合は一括で拒否します。
- EN　For f1, add 100 cents through frame 70013, then set the offset from the source to −200 cents from 70014. All spans use the pre-edit curve. Equal adjacent shifts need no new interior point. Reject fractional required guards, offsets outside ±600 cents or more than 256 final points.
- ES　En f1 se suman 100 cents hasta el cuadro 70013 y se fija el desplazamiento en −200 desde 70014. Cada tramo usa la curva inicial. Desplazamientos iguales contiguos no necesitan otro punto. Se rechazan límites necesarios fraccionarios, valores fuera de ±600 cents o más de 256 puntos finales.
- ZH　f1 示例中直到第 70013 帧都在原曲线上加 100 音分，从第 70014 帧起固定为相对原音 −200 音分。各区间均以编辑前曲线计算。连续相同偏移无需新增内部点。必需边界为非整数、超出 ±600 音分或最终超过 256 点时拒绝整批。

Windows x64 · Python 3.12.14 · Node 24.19.0 alone and with existing Clang 23.1.6 and MSVC 19.44.35230 workers. Four sustained VocalSet vowels split at the midpoint. Each case matched an independently specified reference curve render, including WAV, edit record, exterior and both seam samples. DSP fades unchanged. No DAW or listening test.

| Left | Right | Exact across 4 takes × 3 routes |
|---|---|---|
| relative +100 | replace −200 | 12/12 |
| replace +200 | relative −100 | 12/12 |
| relative +100 | relative +100 | 12/12 |

<a id="pitch-motion"></a>

### Pitch motion after adjacent edits · Experimental

[Measurement CLI](pitch_motion.py) · [Regression](test_pitch_motion.py) · [VocalSet credits](../sdk/portable-dsp/examples/c-api/pitch_listen.json)

```sh
python -B tools/pitch_motion.py source.wav edit.json HANDOFF_SHA256
python -B tools/test_pitch_motion.py artifacts/pitch-listen-v1
```

- JA　試聴時に保存した照合値で元音声と編集記録を確認し、再レンダー後に同じ位置で音程を測ります。各有声区間の移調量は一定でも、元の歌声の音程は動きます。移調誤差は実測した音程差から指定値を引いた値です。変化量の誤差は同じ区間内の隣接窓でこの誤差がどれだけ変わったかを表します。
- EN　Reopen with the retained handoff digest and measure source and render at matching positions. The requested offset stays constant within each voiced span while the singer’s pitch moves. Shift error is the measured shift minus the request. Step error is the difference between successive shift errors within that span.
- ES　Use el resumen de la vista previa para verificar y renderizar. Compare original y resultado en las mismas posiciones. El desplazamiento solicitado es constante por tramo aunque varíe la voz. El error de desplazamiento es el medido menos el solicitado. El error de cambio es la diferencia de errores consecutivos en el tramo.
- ZH　用预览时保存的摘要核验后重新渲染，在相同位置测量原音和输出。各有声区间的偏移量固定，歌声音高可变化。移调误差为实测偏移减去请求值，变化误差为同一区间相邻窗口移调误差之差。

| pitch-motion/1 | Contract |
|---|---|
| receipt, checks | Recheck original and render identity, length, exterior, dry PCM and samples touching each seam. Optional --native takes an absolute trusted worker path. |
| spans, windows | Centered non-overlapping windows of 4 × ceil(rate / 80) frames. Each side has at least half a window of clearance. Both measurements use yin-cmnd-v1. |
| measured | At least two windows, pitch detected and periodicity ≥ 0.95 on both sides throughout. Errors in cents. |
| unreliable | Keep individual windows, null error for unreliable pairs and no span maxima. |
| too-short, variable-offset, unvoiced, undetected | No estimate. A measurement report does not certify audio quality. |

Windows x64 · Python 3.12.14 · Node 24.19.0 · 44100 Hz mono PCM16 · four selected moving passages in sustained vowels. Each start covers two contiguous 11040-frame spans with four 2208-frame windows each. First −200 cent relative to zero, second +200 cent fixed. All 32 pairs measured. No added frames or delay. Boundary and exterior samples matched. Regression limits of 5 cents per metric were set after observing these fixtures.

| Take | Start frame | Source range per span (cent) | Max absolute shift error | Max absolute step error |
|---|---:|---:|---:|---:|
| f1 | 437736 | 130.419 / 118.558 | 2.268 | 2.958 |
| f2 | 152904 | 113.320 / 102.781 | 2.373 | 3.223 |
| m1 | 191544 | 46.164 / 73.468 | 0.351 | 0.447 |
| m2 | 52440 | 25.491 / 59.958 | 1.241 | 1.515 |

Existing Clang and MSVC worker reports matched on f1. Same estimator on both sides, no independent pitch labels, lyrical phrases, vibrato qualification, DAW or listening test. DSP boundaries unchanged.

#### Opposite shifts on the same frames · Experimental

```sh
python -B tools/pitch_motion.py source.wav first/edit.json FIRST_SHA256 --opposite second/edit.json SECOND_SHA256
```

- JA　元音声と解析を共有する二つのプレビューを、それぞれ保存済みの照合値で開き直します。区間ごとに同じ幅で上下に移調し、同じ窓で移調誤差の絶対値を比較します。片方でも測定不能の窓があれば、その区間の最大値は示しません。
- EN　Reopen two previews of the same source and analysis with their retained digests. Compare absolute pitch errors for equal opposite shifts at identical frames. One missing measurement suppresses maxima for that span.
- ES　Abra dos previsualizaciones de la misma fuente y análisis con sus resúmenes guardados. Compare errores absolutos al subir y bajar por igual en las mismas ventanas. Si falta una medición, se omiten los máximos del tramo.
- ZH　用各自保存的摘要重新打开同一原音和分析的两次预览。在相同窗口比较等幅升降调的绝对误差。任一窗口缺少测量值时，不报告该区间的最大值。

`pitch-motion-pair/1` records both handoff digests in argument order. Window errors are signed and grouped by direction regardless of argument order. Reject different analysis, timing, window alignment or non-opposite offsets (including zero) for comparable spans. Dry, short or variable spans are excluded with reasons. Check each span status before using results. No step crosses a span boundary. The gap is the largest difference between error magnitudes at the **same** window.

Same fixtures and regression limits as above. From the same zero curve, the second preview uses +200 then −200 cents. All 32 windows measured in both directions. Length, exterior and seam checks passed with zero latency and tail. Clang and MSVC comparison reports matched for f1, the only take checked with native workers.

| Take | Up max shift / step error (cent) | Down max shift / step error (cent) | Max gap (cent) |
|---|---:|---:|---:|
| f1 | 2.268 / 2.958 | 1.904 / 3.096 | 0.502 |
| f2 | 2.373 / 3.223 | 1.420 / 2.085 | 1.459 |
| m1 | 0.351 / 0.573 | 1.234 / 1.363 | 0.900 |
| m2 | 1.241 / 1.515 | 1.052 / 1.319 | 0.688 |

#### Clip edges and protected breaks · Experimental

[Edge regression](test_pitch_edges.py) · Windows x64 · Python 3.12.14 · Node 24.19.0

```sh
python -B tools/test_pitch_edges.py artifacts/pitch-listen-v1
```

- JA　実歌唱を2秒ずつ切り出し、各WAVの先頭から末尾まで上下2半音のカーブを別々に適用しました。m2は短い有声判定も含めて休止全体をホストが保護し、f1は解析で未検出となった区間を保持しました。表の両端は各有声区間で元音声と連続して一致したフレーム数です。クリックの有無は聴感未検証です。
- EN　Two-second excerpts received separate full-clip ±200 cent curves. The host protected the entire m2 break including a short voiced detection. Analysis left the f1 gap undetected. Edge counts are consecutive identical frames inside each voiced span. Audible clicks remain untested.
- ES　En cada recorte de dos segundos se aplicaron por separado curvas de ±200 cents. El anfitrión protegió toda la pausa de m2, incluida una detección breve de voz. En f1 el análisis dejó un tramo sin detectar. Los bordes cuentan tramas consecutivas idénticas dentro de cada tramo sonoro. Falta evaluar los clics de oído.
- ZH　两段实唱各截取两秒，分别对整段升降 200 音分。宿主保护了 m2 的整段停顿，包括短暂判为有声的部分。f1 的间隔由分析判为未检测到音高。表中首尾数值为各有声区间内连续相同的帧数。尚未试听有无爆音。

The clip starts at original frame 79380 (m2) or 273420 (f1). Each new WAV has its own identity and local frame zero. Both renders per clip retained 88200 frames with zero latency and tail. The entire gap matched in Python previews and Node replays. No pitch step spans a gap.

| Clip | Local frames [start,end) | Up leading / trailing | Down leading / trailing | Paired windows |
|---|---|---:|---:|---:|
| m2 | 0–11592 | 344 / 357 | 344 / 357 | 4 |
| m2 | 11592–63480 (unvoiced) | 51888 dry | 51888 dry | — |
| m2 | 63480–88200 | 178 / 175 | 178 / 174 | 10 |
| f1 | 0–29256 | 85 / 83 | 85 / 83 | 12 |
| f1 | 29256–65136 (undetected) | 35880 dry | 35880 dry | — |
| f1 | 65136–88200 | 60 / 62 | 60 / 62 | 9 |

All 35 interior windows measured in both directions. Maximum shift and step errors were 2.732 and 3.635 cents. The existing 5-cent regression limits apply to these measurements. No native worker or DAW was used here.

Additive diagnostics in `pitch-motion/1` include `unchangedEdges.leadingFrames` and `trailingFrames` for voiced spans. Both equal the full span length when unchanged. They count exact PCM16 matches including incidental matches. They do not specify fade length. In `pitch-motion-pair/1` the counts are grouped under `unchangedEdges.up` and `unchangedEdges.down` for comparable spans. Both reports include `dryFrames` for verified unvoiced or undetected spans. Existing measurement windows and DSP are unchanged.

#### Waveform steps at edit transitions · Experimental

Run the edge regression above. The same `pitch_motion.py` commands now include `transitionSteps` on voiced spans and `transitionSteps.up` / `.down` on comparable pairs. No change to DSP or saved edits.

- JA　波形が初めて原音と異なる位置と、最後に原音へ戻る位置で、隣接サンプルの差が編集でどう変わったかを測ります。各位置から編集側へ約25ミリ秒の範囲でも、同じフレームで振幅差の絶対値が最も増えた位置を記録します。試聴箇所の選定に使えます。数値だけではクリックの有無を判定できません。
- EN　Measure the change in the sample step where PCM first differs and where it returns to the source. Search about 25 ms inward for the largest same-frame increase in step magnitude. These locations guide listening. They do not establish audible clicks.
- ES　Se mide el cambio del salto entre muestras al salir del original y al volver a él. En unos 25 ms hacia el interior se localiza el mayor aumento de magnitud en la misma trama. Sirve para orientar la escucha. No determina si hay clics audibles.
- ZH　在波形首次偏离原音和最终回到原音的位置测量相邻采样差的变化。向编辑区内搜索约 25 毫秒，定位同一帧上采样差绝对值增幅最大的位置。这些位置供试听参考，无法单凭数值判断是否有可闻爆音。

For each side (`leading`, `trailing`), step i = PCM[i] − PCM[i−1] in signed PCM16 counts, with wide integer arithmetic. Frame indices use the original WAV clock. An unchanged voiced span has null diagnostics. Dry spans omit them.

| Field | Meaning |
|---|---|
| joinFrame, joinDelta | First differing frame or first matching frame after the last difference. Rendered step minus source step there. |
| stepStartFrame, stepCount | Half-open range of step indices, including the join. Count = min(ceil(rate / 40), length from first through last differing frame). The windows can overlap. |
| sourcePeak, renderedPeak | Independent maxima of absolute step size within that same range. |
| maxIncrease, maxIncreaseFrame | Largest positive value of abs(rendered step) − abs(source step) at the same frame, with earliest tie. Zero and null if none. |

Measured on the two clips above. Each row covers four joins, each with 1103 steps. The two maxima can occur at different positions. The final column locates the largest increase in the edited window.

| Clip | Shift (cent) | Max absolute join delta | Max increase | Local frame |
|---|---:|---:|---:|---:|
| m2 | +200 | 4 | 1113 | 87124 |
| m2 | −200 | 4 | 892 | 87195 |
| f1 | +200 | 50 | 1956 | 87619 |
| f1 | −200 | 36 | 1433 | 87615 |

For f1 +200 the trailing join is at clip frame 88138 (recording frame 361558). The largest increase occurs 519 frames earlier at 87619 (recording frame 361039). Independent source and output peaks in that window were 1933 and 2075. Phase changes alone can move peaks. No perceptual threshold was applied.

Repeat `--native` on the edge regression command with absolute paths to trusted pitch_pcm workers. Both existing Windows x64 workers reproduced all four Node reports including WAV digests and transition diagnostics.

| Worker | SHA-256 |
|---|---|
| Clang | `53f405c857e1de00f47f5a1ac4df398ae6c9ab1e3cccae09c373fd10caa00182` |
| MSVC | `be8177244228fb1678fc92386574afa34c5cbb977e62e8d5f556fe988a019aa4` |

#### Blind comparisons at measured peaks · Experimental

[Local A/B tool](pitch_phrase_listen.py) · [Verification](test_pitch_phrase_listen.py)

- JA　上下2半音の移調で、隣接サンプル差の絶対値が最も増えた位置を中央にします。原音と編集後に同じ録音の続きをつなぎます。試聴者には listen.html だけを渡し、中央付近のクリックや音量低下に注目してもらいます。音程差は聞き分けられる可能性があります。回答は継ぎ目の自然さに関する好みです。
- EN　Center on the largest measured step increase per recording and direction. Both versions retain the same original continuation. Give listeners only listen.html and ask about clicks or level drops near the center. Pitch may reveal the edit. Responses describe perceived naturalness.
- ES　Cada fragmento se centra en el mayor aumento del salto por toma y dirección. Ambas versiones conservan la misma continuación original. Comparta solo listen.html y pida atención a clics o bajadas de volumen en el centro. El tono puede revelar la edición. Se valora la naturalidad.
- ZH　每段录音按升降方向分别以采样差增幅最大处为中心。两版均保留原录音后续内容。仅向听者提供 listen.html，留意中央附近的爆音或音量下降。音高可能暴露编辑，回答表示对衔接自然度的偏好。

```sh
python -B tools/pitch_phrase_listen.py prepare artifacts/pitch-listen-v1 review --transitions
python -B tools/test_pitch_phrase_listen.py review artifacts/pitch-listen-v1
python -B tools/pitch_phrase_listen.py reissue review another
python -B tools/pitch_phrase_listen.py decode review/key.json pitch-edge-answers.json
python -B tools/pitch_phrase_listen.py summarize --pair review/key.json pitch-edge-answers.json
```

Use a new folder for each session. Keep key.json private. The four source-frame centers at 44100 Hz are m2 166504 (+200), 166575 (−200), f1 361039 (+200), 361035 (−200). The existing player repeats each 300 ms excerpt after 200 ms of silence. Only the excerpt ends have the added 5 ms fades. The 12 shuffled trials include both A/B orders and an original/original control per location.

`pitch-transition-key/1` pins eight labeled excerpts. The existing `pitch-edge-answers/1` session binding applies. Repeat --pair to pool distinct sessions of the same study into `pitch-transition-summary/1`. Mixed studies, changed excerpts and duplicate sessions are rejected. Omitting --transitions retains the original 24-trial phrase study.

Windows x64, Python 3.12.14, Node 24.19.0. Two simulated sessions per study. Transition centers, original continuation, reissue and scoring checked with simulated playback events. Edge 159.0.4402.78 completed 24 muted plays on one transition page. All 12 simulated answers and the session digest matched the download. No listener evidence.

#### Repeat choices and transition experiment · Experimental

- JA　同じ場所を左右逆にしても同じ音を選んだかを、原音同士の確認問題の回答別に集計します。別の実験では、原音との差を44フレームかけて徐々に反映しました。16か所のうち7か所で切替時の差が縮まりました。周辺の最大増加量は変わらず、聴感の改善は未確認です。
- EN　Group repeated choices after swapping A/B by the original/original response. A separate 44-frame fade reduced join differences at seven of 16 locations. The largest surrounding increase stayed unchanged. Audibility remains untested.
- ES　Las elecciones al invertir A/B se agrupan según la respuesta al control con dos originales. En otro ensayo, un fundido de 44 tramas redujo la diferencia en 7 de 16 uniones. El mayor aumento cercano se mantuvo. Falta comprobar el efecto audible.
- ZH　按两段原音对照题的回答，统计互换 A/B 后的选择。另一次实验用 44 帧渐变，在 16 处衔接中有 7 处差值减小。周边最大增幅未变，听感尚未验证。

[Summary CLI](pitch_phrase_listen.py) · [Response tests](test_pitch_phrase_listen.py) · [Transition study](pitch_transition_study.py)

```sh
python -B tools/pitch_phrase_listen.py summarize --pair review/key.json pitch-edge-answers.json
python -B tools/pitch_transition_study.py artifacts/pitch-listen-v1
```

Both summary formats add `edges[location].repeatsByControl`. Rows A, B, same and unsure describe the identical pair. Each session increments one cell per location. Existing votes remain intact. No session is weighted or excluded by its choices.

| Column | Reversed pair results |
|---|---|
| baseline / trial | Chose the same version twice, changing buttons |
| same | Reported no difference twice |
| oppositeVersions | Chose different versions by pressing the same button twice |
| oneSame | One version choice and one no-difference response |
| unsure | At least one undecided response |

Windows x64, Python 3.12.14, Node 24.19.0. Both studies passed all 4 × 4 × 4 simulated answer combinations. Sessions do not establish independent listener counts.

The separate study runs the two edge fixtures above. Starting at the first changed sample inward from each end, it multiplies the edited-minus-source signal by (1 − cos(πi/45))/2 for i = 1…44, then rounds the resulting PCM16 sample. It locates the new first difference after rounding. A candidate must strictly reduce the absolute join delta, preserve or reduce both peak step and peak step increase in the original 1103-step window, and change 441-frame energy by at most 0.25 dB. Undefined energy ratios and missing joins retain the current render.

| Recording | Shift (cent) | Selected / tested | Maximum absolute join delta before → after (PCM16) |
|---|---:|---:|---:|
| m2 | +200 | 2 / 4 | 4 → 1 |
| m2 | −200 | 2 / 4 | 4 → 1 |
| f1 | +200 | 2 / 4 | 50 → 1 |
| f1 | −200 | 1 / 4 | 36 → 1 |

Maximum absolute energy change among selected fades was 0.05524 dB. The largest same-frame increase stayed at 1956 PCM16 counts. All 35 paired pitch windows, protected breaks and span endpoints were sample-identical to the existing renders. JSON reports both alternatives and the selection flag. Candidates remain in memory. No SDK renderer, saved edit or listening stimulus changed.

#### Same-shift fade comparisons · Experimental

[Prepare and score](pitch_phrase_listen.py) · [Fade calculation](pitch_transition_study.py) · [PCM and scoring checks](test_pitch_phrase_listen.py)

- JA　従来処理とフェード候補を同じ移調量で聴き比べます。中央付近のクリックや音量低下に注目してください。7か所それぞれでA・Bを入れ替えた2問と従来処理同士の確認問題が1問あります。試聴者には listen.html だけを渡します。聴感上の優劣は未確認です。
- EN　Compare the current render with the fade at the same shift. Listen for clicks or level dips near the center. Each of seven locations has both A/B orders and one current/current control. Share only listen.html. Audible preference remains unknown.
- ES　Compare el render actual y el fundido con la misma transposición. Escuche si hay clics o bajadas de volumen cerca del centro. Cada uno de los siete puntos incluye ambos órdenes A/B y un control con dos copias del render actual. Comparta solo listen.html. Falta evaluar la preferencia auditiva.
- ZH　以相同移调量比较现有处理与渐变候选。留意中央附近的爆音或音量下降。每处交换 A/B 顺序比较两次，再用两份现有处理对照一次，共七处。仅分享 listen.html。听感偏好尚未验证。

```sh
python -B tools/pitch_phrase_listen.py prepare artifacts/pitch-listen-v1 fade-review --fades
python -B tools/test_pitch_phrase_listen.py fade-review artifacts/pitch-listen-v1
python -B tools/pitch_phrase_listen.py reissue fade-review fade-review-2
python -B tools/pitch_phrase_listen.py summarize --pair fade-review/key.json pitch-edge-answers.json
```

Use a fresh session per listener. Keep key.json with the evaluator. The existing answer and decode commands apply. In `pitch-fade-key/1` and `pitch-fade-summary/1`, baseline means the current shifted render and trial means its candidate with the short fade. The summary retains repeatsByControl. The --fades and --transitions modes are mutually exclusive and their results cannot be pooled.

Both sides use the same original context beyond the clip. The table counts differing PCM16 frames in one 300 ms presentation, before the repeat. Positions use the original 44100 Hz recording clock.

| Take | Shift (cent) | Join frame | Changed frames |
|---|---:|---:|---:|
| m2 | +200 | 90615 | 40 |
| m2 | +200 | 143038 | 41 |
| m2 | −200 | 143038 | 44 |
| m2 | −200 | 167406 | 42 |
| f1 | +200 | 338616 | 44 |
| f1 | +200 | 361558 | 44 |
| f1 | −200 | 361558 | 44 |

Windows x64, Python 3.12.14, Node 24.19.0. An independent sine-squared calculation reproduced all seven candidate excerpts from the seven baseline excerpts including unchanged context outside each 44-frame region. Two simulated sessions yielded 28 comparisons and 14 controls. Edge 159.0.4402.78 completed 42 muted plays and downloaded 21 simulated answers bound to the page. The existing 12- and 24-trial checks also passed. No SDK renderer change or human listening results.

#### Native transition comparison · Experimental

[Private C worker](pitch_edge_worker.c) · [Cross-compiler test](test_pitch_native_transition.py) · [Python reference](pitch_transition_study.py)

- JA　既存の移調結果を再生成し、各有声区間の両端でフェードを使うかをCで判定します。Clang版とMSVC版のどちらも、16か所の採否と4件の候補波形がPython版に一致しました。対象は44.1 kHzのモノラルPCM16です。標準レンダーと公開ABIは変更していません。
- EN　Replay the shifted audio and choose fades in C at both ends of each voiced span. Clang and MSVC matched Python on all 16 decisions and four candidates. This private 44.1 kHz mono PCM16 check leaves default rendering and the public ABI unchanged.
- ES　Se vuelve a procesar la transposición y se decide en C si aplicar un fundido en cada extremo sonoro. Clang y MSVC coincidieron con Python en las 16 decisiones y las cuatro ondas candidatas. Prueba interna en PCM16 mono a 44,1 kHz sin cambios del render habitual ni de la ABI pública.
- ZH　重新渲染移调音频，在 C 中判断各有声区间两端是否采用渐变。Clang 和 MSVC 的 16 项判断及 4 个候选波形均与 Python 一致。仅内部测试 44.1 kHz 单声道 PCM16，默认渲染和公开 ABI 不变。

Run from the repository root with trusted absolute paths to matching pitch_pcm and edge executables. Build the edge worker in a compiler shell. Repeat --workers to check both builds against the same previews.

```sh
clang -std=c99 -O2 -Wall -Wextra -Werror -fno-fast-math -ffp-contract=off tools/pitch_edge_worker.c -o edge-clang.exe
cl /std:c11 /O2 /W4 /WX /fp:strict /Feedge-msvc.exe tools/pitch_edge_worker.c
python -B tools/test_pitch_native_transition.py artifacts/pitch-listen-v1 --workers PITCH_CLANG EDGE_CLANG --workers PITCH_MSVC EDGE_MSVC
```

Node reopens each verified handoff with the selected native pitch worker. Python checks the entire WAV, extracts windows and reconstructs each candidate from C output. C performs the fade and selection independently. The existing pitch worker hashes are listed above. Neither a DAW nor a listener was involved.

The private --transition mode takes two ends, leading then trailing, both ordered inward. Each end contains original then edited blocks of 1104 PCM16LE samples each. Sample 0 must match and sample 1 must differ. A malformed pair, trailing bytes or truncation returns 2 without output. Each successful end returns one byte (1 selects the 44-frame fade, 0 keeps current PCM) followed by samples 1 through 441 in PCM16LE. The two older modes keep their own step codes.

Windows x64 · Python 3.12.14 · Node 24.19.0 · LLVM-MinGW Clang 23.1.6 · MSVC 19.44.35230. Both builds passed 32 rounding cases, the energy fallback, four malformed packets and legacy checks including smooth steps 0–16. Flags below follow the leading and trailing ends of the first and second voiced spans.

| Take | Shift (cent) | Flags | Reconstructed candidate WAV SHA-256 |
|---|---:|---|---|
| m2 | +200 | 0110 | `5a0316bae0151421dd6ad367bd1041f1831c71485139cc9658794fbb90a84b4e` |
| m2 | −200 | 0011 | `9d1b6aabe07eca680ae305a51106dc38ce8d42f43717171cfe9cc5ffebc5fbef` |
| f1 | +200 | 0011 | `894421e5f4383cb6faa48ae948971e2a3e026f79186aa46762d892a663b01429` |
| f1 | −200 | 0001 | `2dece18a5a720c379e0df2b7396813f5d26509fca89c8b368474149054960288` |

#### Adjacent voiced spans · Experimental

[Native adjacent regression](test_pitch_native_adjacent.py) · [Source windows and edits](test_pitch_motion.py)

- JA　休止を挟まない有声区間の前半と後半を逆方向に2半音ずつ移調します。共有境界の左側は末尾から、右側は先頭から、それぞれ区間の内側に向かってフェードを判定します。外側の端は処理しません。数値の比較だけで聴感の改善は判断できません。
- EN　Shift two touching voiced spans by two semitones in opposite directions. Evaluate inward from the left span’s end and the right span’s start. Keep the outer edges intact. These measurements do not establish audible improvement.
- ES　Transponga dos tramos sonoros contiguos dos semitonos en sentidos opuestos. Evalúe hacia dentro desde el final del primero y el inicio del segundo. Los extremos exteriores se conservan. Las medidas no demuestran una mejora audible.
- ZH　两个相邻有声区间分别向相反方向移调两个半音。从左段末尾和右段开头向各自区间内部判断是否采用渐变。外端保持不变。测量结果无法证明听感改善。

```sh
python -B tools/test_pitch_native_adjacent.py artifacts/pitch-listen-v1 --workers PITCH_CLANG EDGE_CLANG --workers PITCH_MSVC EDGE_MSVC
```

Use the trusted absolute paths described above. The same four sustained vowels and frame positions as the motion regression are used. Each span is 11040 frames. The test reopens the original handoff through Node and each native pitch worker before passing two 1104-sample windows to the C edge worker. The windows must stay inside their own spans. Reversing the input order and duplicating either window check whether the other side affects the result.

The test compares the C decisions and returned PCM with the Python calculation. It checks every frame outside the two possible 44-frame fades, including the original samples between the transitions. The first differing sample is located again on each side after quantization. The reported absolute delta is measured there in PCM16 counts. It does not measure the jump directly across the shared cut.

Windows x64 · Python 3.12.14 · Node 24.19.0 · LLVM-MinGW Clang 23.1.6 · MSVC 19.44.35230 · 44100 Hz mono PCM16. Both native builds agreed on all eight candidate WAVs. Eight of 16 sides passed the existing fade criteria. All 32 paired pitch windows were untouched. The guard tests rejected a gap, an unreliable span, 48 kHz, a changed cut and insufficient context.

Each cell lists left / right absolute deltas before → after. The shifts are in cents. A side with equal values retained the original shifted PCM. These in-memory candidates leave saved previews and the SDK renderer unchanged.

| Take | Cut frame | −200 then +200 | +200 then −200 |
|---|---:|---|---|
| f1 | 448776 | 39 / 3 → 2 / 1 | 86 / 3 → 1 / 3 |
| f2 | 163944 | 1 / 2 → 1 / 1 | 1 / 1 → 1 / 1 |
| m1 | 202584 | 1 / 2 → 1 / 1 | 1 / 1 → 1 / 1 |
| m2 | 63480 | 2 / 1 → 1 / 1 | 2 / 2 → 1 / 1 |

#### Blind comparison across adjacent spans · Experimental

[Prepare and score](pitch_phrase_listen.py) · [Native replay](test_pitch_native_adjacent.py) · [Verify the page](test_pitch_phrase_listen.py)

- JA　中央で移調方向が切り替わる歌声を比較します。AとBで前半と後半の移調量はそれぞれ同じです。中央付近のクリックや音量の落ち込みを聴き比べてください。試聴者には listen.html だけを渡します。両側にフェードを適用した組では、左右をまとめて評価します。
- EN　The shift reverses at the center. Both versions use the same shift on each span. Compare clicks or level dips around the cut. Share only listen.html. A pair with two fades evaluates both sides together.
- ES　La transposición cambia de sentido en el centro. A y B usan la misma transposición en cada tramo. Compare los clics o bajadas de volumen cerca del corte. Comparta solo listen.html. Si hay dos fundidos, se valoran juntos.
- ZH　中央位置的移调方向反转。A 和 B 在各段采用相同的移调量。请比较交界处附近的爆音或音量下降。仅分享 listen.html。若两侧均采用渐变，则合并评价。

```sh
python -B tools/pitch_phrase_listen.py prepare artifacts/pitch-listen-v1 review-adjacent --adjacent PITCH EDGE
python -B tools/test_pitch_phrase_listen.py review-adjacent artifacts/pitch-listen-v1
python -B tools/pitch_phrase_listen.py reissue review-adjacent another-review
python -B tools/pitch_phrase_listen.py summarize --pair review-adjacent/key.json pitch-edge-answers.json
```

Supply absolute paths to trusted pitch_pcm and pitch_edge_worker executables as above. Use a new folder per session. Keep key.json private. Only preparation needs the native workers. The existing answer format and decode command apply. The `pitch-adjacent-key/1` manifest binds 12 labeled excerpts. The separate `pitch-adjacent-summary/1` retains repeatsByControl. Mixing studies is rejected.

Baseline is the current shifted render. Trial applies the accepted fades around the shared cut. An unchanged pair is excluded before randomization. Each retained pair appears in both orders plus one baseline/baseline control. The two unchanged up-down cases (f2, m1) are excluded. The player presents each excerpt twice, centered at the source cut. Counts below refer to one 300 ms presentation.

| Take | Cut frame | Shift order (cent) | Faded side | Differing frames |
|---|---:|---|---|---:|
| f1 | 448776 | −200 → +200 | both | 88 |
| f1 | 448776 | +200 → −200 | left | 44 |
| f2 | 163944 | −200 → +200 | right | 42 |
| m1 | 202584 | −200 → +200 | right | 41 |
| m2 | 63480 | −200 → +200 | left | 42 |
| m2 | 63480 | +200 → −200 | both | 82 |

Windows x64, Python 3.12.14 and Node 24.19.0. The MSVC 19.44.35230 preparation matched the LLVM-MinGW Clang 23.1.6 manifest. Reconstructing each selected fade from baseline and original samples matched the full candidate excerpts. Two simulated sessions yielded 24 comparisons and 12 controls. Edge 159.0.4402.78 completed 36 muted plays and downloaded 18 simulated answers bound to the page. No listener judgments or default renderer changes.

#### Isolating each side of a cut · Experimental

[Prepare and score](pitch_phrase_listen.py) · [PCM and session checks](test_pitch_phrase_listen.py)

- JA　前後ともフェード候補を採用した2か所を使い、境界の前か後の片方だけを切り替えます。もう片方はフェードなしとありの両条件で固定します。AとBの移調設定は同じです。試聴者には listen.html だけを渡し、中央の直前と直後に注目してもらいます。音質の優劣は未評価です。
- EN　At each of two cuts, switch one fade while holding the opposite side fixed, first without and then with its fade. Playback order is randomized. Both versions use the same shifts. Share only listen.html. Listen just before and after the center. Audible preference is unknown.
- ES　En cada uno de los dos cortes se cambia un solo fundido. El lado opuesto se mantiene fijo con o sin fundido. A y B usan la misma transposición. Comparta solo listen.html y escuche justo antes y después del centro. Aún no se ha evaluado la preferencia auditiva.
- ZH　在两处交界分别切换前段或后段的渐变，另一段固定为开启或关闭渐变。A 和 B 的移调设置相同。仅分享 listen.html，留意中央位置前后的声音。听感偏好尚未评估。

```sh
python -B tools/pitch_phrase_listen.py sides review-adjacent review-sides
python -B tools/test_pitch_phrase_listen.py review-sides artifacts/pitch-listen-v1 --other-study review-adjacent
python -B tools/pitch_phrase_listen.py reissue review-sides another-session
python -B tools/pitch_phrase_listen.py summarize --pair review-sides/key.json pitch-edge-answers.json
```

Use the verified adjacent review above as input. The tool checks its key, embedded WAV hashes and complete page without executing the page. It reuses the matched PCM halves at the original cut in both repetitions. No new render is needed. Keep each key private. Use a fresh session per listener. A different study, replaced clip or edited page is rejected.

In `pitch-sides-key/1` and `pitch-sides-summary/1` each location ends with the side being assessed and the state of the opposite fade. Baseline disables the assessed fade. Trial enables it. Counts and repeatsByControl stay separate for all eight conditions.

| Suffix | Baseline | Trial |
|---|---|---|
| before:off | neither | before only |
| before:on | after only | both |
| after:off | neither | after only |
| after:on | before only | both |

Windows x64, Python 3.12.14, Node 24.19.0. For f1 frame 448776 (−200 → +200 cents), 44 frames differed per comparison. For m2 frame 63480 (+200 → −200 cents), 41 differed. In all eight comparisons the opposite half was byte-identical. Each comparison appears in both orders with a baseline/baseline control. Two simulated sessions gave 32 comparisons and 16 controls. Edge 159.0.4402.78 completed 48 muted plays and downloaded 24 simulated answers for one session. All five review modes passed regression checks. No human responses or change to SDK rendering.
