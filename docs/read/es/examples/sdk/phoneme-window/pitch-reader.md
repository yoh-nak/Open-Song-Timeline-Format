# offline-pitch-plan/1 · independent receiver

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/pitch-reader.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/pitch-reader.md) [![Español](../../../../../images/nav/lang-es.svg)](pitch-reader.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/pitch-reader.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/pitch-reader.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/phoneme-window/read_issues.mjs) · [Pitch](../../../../../../examples/sdk/phoneme-window/reconstruct_pitch.mjs) · [Test](../../../../../../examples/sdk/phoneme-window/check_pitch_reader.py) · [Diagnostics](read-issues.md) · [--s-air-overlap](s-air.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_pitch_reader.py build/pitch-demo
Get-Content -Raw -Encoding UTF8 build/pitch-demo/edited.json | node examples/sdk/phoneme-window/read_issues.mjs build/pitch-demo/duet.ostf --pitch
```

`node read_issues.mjs SCORE.ostf --pitch` · UTF-8 stdin {bindings,startFrame,moves,pitchEdit,audit,report:{voices}} → stdout [{voiceId,notes,phones}] · exit 2 + stderr on mismatch.  
`xsampa_host.render(...,pitch_plan=True)` → (report.voices, audit) · pitchEdit = null | host edit · moves = [] | host boundary edits.  
Windows x64 · Node 24.19.0 · CPython 3.12.14 · PPQ 960 · 48 kHz mono s16le · PCM [12000,252480) · cents tolerance 1e-8.

```text
song frame       24000       36000       60000
tempo              120 ───────┤60 BPM
lead linear          0 ────── 50 ────── 100  (endpoint)
lower step           0 ───────┤100 ──── 100

edited lead     102000      108000      109200      132000
phone              /s/ ──────────────────┤/i/ ──────────
note                           -35 ──── -31 ─────── +45 cents
```

| Frame | MIDI | Target (cents) | Estimated error (cents) |
|---:|---:|---:|---:|
| 31200 | 69 | 30 | −0.204 |
| 40800 | 69 | 60 | +0.009 |
| 40800 | 57 | 100 | +0.092 |
| 112800 | 72 | −19 | −0.113 |
| 120000 | 72 | 5 | −0.167 |

## en

Use a new directory and keep both .mjs files together. Keep the original score, voice bindings, PCM origin and edits separately from the reports. The receiver interpolates in ticks, splits linear ramps at tempo changes and returns first and last sampled cents for each half-open interval. Phones are clipped to the assigned note. An empty segment list means no in-note target. It does not establish silence. The two renders cover 12 events each. Ten inconsistent plans were rejected. Autocorrelation on 18 selected 30 ms vowel windows (170–650 Hz) gave a maximum absolute error of 0.204 cents. Compare base-matched.wav and edited-matched.wav at RMS 2200. This joint edit changes pitch and timing. Integral frames per tick, one curve per note, X-SAMPA M/A/E and IPA only. No listening, external DAW or realtime test.

## ja

出力先は新しいフォルダーを指定し、2つの .mjs を同じ場所に置きます。元スコア、配役、PCM先頭、編集指示はホスト側でも保持します。受け側はティックで補間し、テンポ変更位置で直線を分割します。区間は終端を含まず、最後の値は終端の1フレーム前です。音素と対象ノートが重ならない区間には音程目標を付けません。無音かどうかは別に判定します。編集前後各12イベントを照合し、不整合10件を拒否しました。選択した母音18区間を各30 msの自己相関（170～650 Hz）で測り、絶対誤差は最大約0.204セントでした。比較用の base-matched.wav と edited-matched.wav は RMS 2200 です。音程と発音時刻を同時に変えています。1ティックが整数フレーム、各ノート最大1曲線、IPAとX-SAMPAの M/A/E に限定しています。試聴、実DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y mantenga juntos ambos .mjs. Conserve partitura, voces, origen y ediciones aparte. El receptor interpola en ticks y divide las rampas al cambiar el tempo. El último valor corresponde al cuadro anterior al límite final. Solo se asignan objetivos dentro de la nota. La ausencia de objetivo no implica silencio. Se cotejaron 12 eventos por toma y se rechazaron 10 planes. En 18 ventanas vocálicas de 30 ms la autocorrelación (170–650 Hz) dio un error absoluto máximo de 0,204 cents. Compare base-matched.wav y edited-matched.wav a RMS 2200. Cambian tono y tiempo. Cuadros enteros por tick, una curva por nota, IPA y X-SAMPA M/A/E. Sin escucha, DAW externo ni tiempo real.

## zh

使用新目录，将两个 .mjs 放在一起。宿主单独保留原谱、选声、PCM 起点和编辑指令。接收端按 tick 插值，在速度改变处切分线性曲线。末值取结束位置前一帧。仅为音素与音符重叠部分分配音高目标，没有目标不代表静音。每次核对12个事件，拒绝10个异常方案。对18个选定元音窗口分别做30毫秒自相关（170–650 Hz），最大绝对误差约0.204音分。比较 base-matched.wav 和 edited-matched.wav，RMS 为2200，同时修改音高和时刻。限整数帧每 tick、每音符最多一条曲线、IPA 和 X-SAMPA M/A/E。未验证听感、外部 DAW 或实时处理。
