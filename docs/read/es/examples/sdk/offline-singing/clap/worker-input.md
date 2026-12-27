# Offline singing worker · OSTFPCM1

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/worker-input.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/worker-input.md) [![Español](../../../../../../images/nav/lang-es.svg)](worker-input.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/worker-input.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/worker-input.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Worker](../../../../../../../examples/sdk/offline-singing/clap/render_voice.py) · [Checks](../../../../../../../examples/sdk/offline-singing/clap/check_render_breaths.py) · [Breath layer](../breath-layer.md) · [PCM](README.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
$src = "examples/sdk/offline-singing"
python -I -B -X utf8 "$src/clap/render_voice.py" --score "$src/duet.ostf" --voice=voice.lead --singer=extended --output voice.ostfpcm
python -B "$src/clap/check_render_breaths.py"
~~~

~~~text
48 kHz   6000           18000  21000          60000       72000         84000
         |--- inhale ---|       |--- voice ----|           |-- exhale --|
         |---------------------- OSTFPCM1 · 78000 frames ---------------|
~~~

[--fill-untimed](../../../../../../../examples/sdk/offline-singing/clap/check_mixed_timing.py)

~~~powershell
python -B "$src/clap/check_mixed_timing.py"
~~~

~~~text
melisma.ostf test variant / clip ticks
manual        s [-120,0)  a [0,960)  a [960,1920)
セ → IPA                              s [1920,1988)  e [1988,2880)
~~~

## ja

同じ声部に手動指定と未設定の歌詞が混在する場合は --fill-untimed を付けます。作業用コピーの全声部で、音素イベントが一つもない歌詞単位だけを補います。手動指定済みの歌詞単位は音符が一部未設定でも補いません。既存イベントが時刻順でない場合や推定区間が重なる場合はエラーです。図では「さ」の時刻とIDを維持し、「せ」の読みから2音素を生成します。

出力先は未作成のファイルを指定します。ワーカーは音声コールバックの外で起動し、完了後にホストが編集の版を確認します。声部 ID と歌手名をホストが指定します。図は duet.ostf に吸気と呼気を追加した試験です。明示した breathEvents はクリップ相対の開始・長さをテンポマップで変換します。強度0では音を追加しません。重複や発声との衝突はエラーです。余分なブレスをホストで重ねないでください。--start と --frames は48 kHzの絶対開始位置と長さです。

既定では既存の音素列を優先し、声部全体の音素時刻がない場合だけ作業用コピー上で IPA または対応するかなから補います。歌詞単位は対応付けごとに1個で、連続音符では母音を保持します。推定した子音は音符内から始まります。先行子音には明示した時刻が必要です。不明な読みや離れた保持音は拒否します。多言語の自動読み、録音音源の互換性、実時間 MIDI 合成は未対応です。

## en

Use --fill-untimed for mixed timing. Across the working copy it infers only entire lyric units without phone events. Even one authored phone protects its whole unit, so missing notes within it still require manual timing. Unordered authored events or overlapping inferred spans fail. The fixture keeps the IDs and timing of sa and infers se.

Choose a new output file. Run the worker off the audio thread and verify the revision before playback. The diagram shows the duet fixture with explicit clip-relative breaths. The tempo map determines both endpoints. Zero intensity is silent. Overlaps with other breaths or nonzero vocal PCM fail. Do not layer breaths twice. --start and --frames use absolute 48 kHz placement and length.

By default only a wholly untimed voice receives inferred events on a working copy. Use one lyric unit per alignment, supported IPA or kana, and contiguous notes for held vowels. Generated consonants start inside the note. Supply explicit timing for pickups. Unknown readings and disconnected holds fail. No general multilingual text conversion, recorded bank equivalence or live MIDI synthesis.

## es

Con --fill-untimed se completan en todas las voces de la copia solo unidades sin eventos fonéticos. Un evento manual protege toda la unidad y las notas faltantes requieren tiempos explícitos. Se rechazan eventos manuales desordenados e intervalos inferidos solapados. El ejemplo conserva sa y genera se.

Elija un archivo nuevo. Ejecute el proceso fuera del hilo de audio y compruebe la revisión. La figura muestra el dúo con respiraciones relativas al clip y ajustadas al tempo. Intensidad cero significa silencio. Se rechazan solapamientos con respiraciones o muestras vocales no nulas. Evite duplicarlas. --start y --frames usan fotogramas absolutos y longitud a 48 kHz.

Por defecto solo se infieren tiempos en una copia de voces sin eventos fonéticos. Use una unidad por alineación, AFI o kana compatible y notas contiguas para vocales sostenidas. Las consonantes anticipadas requieren tiempos explícitos. Se rechazan lecturas desconocidas. Sin conversión multilingüe general, equivalencia de bancos grabados ni síntesis MIDI en vivo.

## zh

使用 --fill-untimed 时，仅为工作副本所有声部中完全没有音素事件的歌词单元补时。已有一个手动事件即保留整个单元，其中缺失的音符仍需手动标时。手动事件乱序或推算区间重叠时拒绝。示例保留さ的时刻和ID并生成せ。

请指定新文件。在音频线程外运行并在播放前核对版本。图中为双声部示例添加了相对片段的显式呼吸，按速度图确定起止位置。零强度静音。与其他呼吸或非零人声重叠时拒绝，宿主请勿重复叠加。--start 和 --frames 分别为 48 kHz 绝对起点和帧数。

默认只在完全没有音素事件的声部副本中推算时刻。每个对齐项使用一个歌词单元、支持的 IPA 或假名，延长元音须使用连续音符。提前辅音需要显式时刻。拒绝未知读音。尚不支持通用多语言自动读音、录音声库等效替换或实时 MIDI 合成。
