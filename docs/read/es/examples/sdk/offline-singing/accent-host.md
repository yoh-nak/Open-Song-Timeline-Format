# OSTF 6.0.0 · offline-singing/0.2 · accent

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/accent-host.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/accent-host.md) [![Español](../../../../../images/nav/lang-es.svg)](accent-host.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/accent-host.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/accent-host.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/accent_host.py) · [Example](../../../../../../examples/sdk/offline-singing/check_accent_host.py) · [長音 / Sustains / Notas largas / 长音](../../../../../../examples/sdk/offline-singing/check_accent_release.py) · [Vowel levels](phrase-level.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$dir="examples/sdk/offline-singing"
python "$dir/check_accent_host.py" accent-demo
python "$dir/check_accent_release.py" sustain-demo
python "$dir/accent_host.py" accent-demo/timing.ostf accent-demo/cli python "$dir/tone.py"
~~~

`accent_host.py [--reuse PREVIOUS/dry] SCORE.ostf NEW_OUTPUT ENGINE [ARGS...]`

~~~json
{"id":"accent.lead.5","kind":"accent","targetNoteId":"lead.5","start":1600,"duration":320,"intensity":1}
~~~

~~~text
tracks[].clips[].vocalPerformances[].techniques[]   ·   960 PPQ
きみのて、te miro    lead.5 /mi/      120 → 100 BPM
                              m             i
absolute frames             64320         67200                73920
gain (dB)                     0             0   ╭─ +2.5 ─╮       0
                                                67440    73680
accent-demo/hand/compare-0.wav      dry → 0.5 s → accent · RMS matched
accent-demo/swap/compare-0.wav      compact
accent-demo/wind/compare-0.wav      かぜのね、mi casa
accent-demo/hand/accents.json       sourceSha256 · drySourceSha256 · voices · pcm · accents
accent-demo/hand/mix.wav            48 kHz · s16le · mono · startFrame 21600 · 65280 frames
~~~

| Lead | intensity | Δ RMS first vowel | Δ RMS vowel 6 | Δ RMS last vowel |
|---|---:|---:|---:|---:|
| hand | 0.6 / 1 / 0.6 | +0.803 dB | +1.192 dB | +0.913 dB |
| swap | 0.6 / 1 / 0.6 | +0.813 dB | +1.168 dB | +0.916 dB |
| wind | 0.6 / 1 / 0.6 | +0.784 dB | +1.358 dB | +0.925 dB |
| edit | 0.6 / 0.25 / 0.6 | +0.803 dB | +0.280 dB | +0.913 dB |

~~~text
sustain-demo/slow/compare-0.wav  extended   180 ms → 0.5 s → variable
sustain-demo/slow/compare-1.wav  compact    180 ms → 0.5 s → variable
909 ms /a/        5 ms      85 ms                425 ms        649 ms          909 ms
gain (dB)          0    ↗   +2.5      ↘            0              | ← 260 ms →   |
accents.json       gainStartFrame · gainPeakFrame · gainEndFrame (exclusive)
                   gainDb · headroomLimited
~~~

| ms | Voice | Δ RMS ↓ (dB) | Δ RMS ↑ (dB) |
|---:|---|---:|---:|
| 714 | extended | 0.589 → 0.246 | 0.404 → 0.017 |
| 833 | extended | 0.672 → 0.196 | 0.552 → 0.056 |
| 909 | extended | 0.574 → 0.171 | 0.624 → 0.079 |
| 714 | compact | 0.630 → 0.242 | 0.402 → 0.232 |
| 833 | compact | 0.721 → 0.287 | 0.643 → 0.111 |
| 909 | compact | 0.578 → 0.132 | 0.656 → 0.319 |

<a id="ja"></a>
## 日本語

445ミリ秒を超える母音ではアクセントの長さを180から最大420ミリ秒まで延ばし、最後の260ミリ秒を保ちます。長音の表は50ミリ秒窓を25ミリ秒ずつ移動し、冒頭の隣接窓の最大低下量（↓）と150ミリ秒以降の最大再上昇量（↑）を測ったものです。増幅余裕は各サンプルの実際の増幅率で判定し、制限の有無を記録します。

「te miro」の「mi」を強調する例です。ホストは元のスコアを保ち、アクセントを分離した入力を合成器に渡します。合成後の母音に一度だけ、強さに応じて最大2.5 dBの山を付けます。先行子音と母音の両端5ミリ秒を保ち、音割れを避けるため増幅を制限します。表は試聴用の音量合わせをする前の測定です。

この例ではノート全体に一致する `accent` を1個、対象IDと強さ（0〜1）付きで指定します。開始はクリップ内のティックです。ノート頭から30ミリ秒以上続く単一の IPA 母音 /a e i o u ɯ/ が対象です。対象のピッチカーブ、重複、他の歌唱法、表情カーブ、息継ぎ指定は拒否します。元と合成用の入力のハッシュは別々に記録します。強さだけを変える場合は `--reuse` に前回の `dry` フォルダーを渡します。通常の接続仕様は変更していません。聴感は未評価です。

<a id="en"></a>
## English

For vowels longer than 445 ms, the accent grows from 180 to at most 420 ms and leaves the final 260 ms intact. The sustain table uses 50 ms windows at 25 ms intervals. It reports the steepest adjacent drop at entry (↓) and the largest subsequent rise from windows starting at or after 150 ms (↑). The host checks headroom at each sample’s actual gain and reports any limiting.

Emphasize “mi” in “te miro”. The host keeps the original score and sends a derived score without the accent marks to the engine. It shapes the rendered vowel once, up to 2.5 dB with a headroom cap. Preceding consonants and 5 ms at either edge stay intact. The table precedes listening normalization.

This example requires one whole-note `accent` per marked note with explicit target ID and intensity (0–1). Start is clip-relative in ticks. One IPA vowel /a e i o u ɯ/ must begin on the note and last at least 30 ms. Targeted pitch curves, duplicates, other techniques, expression curves and breath markers are rejected. The audit separates original and dry input hashes. For intensity-only edits, pass the previous `dry` directory to `--reuse`. The wire contract is unchanged. Listening is pending.

<a id="es"></a>
## Español

Para vocales de más de 445 ms, el acento pasa de 180 a un máximo de 420 ms y conserva los últimos 260 ms. La tabla de notas largas usa ventanas de 50 ms cada 25 ms. Mide la mayor caída entre ventanas consecutivas al inicio (↓) y la mayor subida posterior desde los 150 ms (↑). El anfitrión calcula el margen según la ganancia de cada muestra e informa si la limita.

Se destaca «mi» en «te miro». El anfitrión conserva el original y envía al motor una copia sin los acentos. Aplica una sola vez una subida de hasta 2,5 dB según el margen disponible. Conserva las consonantes anticipadas y 5 ms en cada extremo de la vocal. La tabla se midió antes de igualar el volumen de escucha.

Se admite un `accent` por nota marcada, con su duración completa, ID de destino e intensidad explícita (0–1). El inicio se mide en ticks desde el clip. Una sola vocal IPA /a e i o u ɯ/ debe empezar con la nota y durar al menos 30 ms. Se rechazan las curvas de altura de la nota, los duplicados, otras técnicas, curvas de expresión y respiraciones. Se registran por separado los hashes del original y de la copia. Al editar solo la intensidad, indique la carpeta `dry` anterior con `--reuse`. El protocolo no cambia. Falta la escucha.

<a id="zh"></a>
## 简体中文

元音超过 445 毫秒时，重音从 180 毫秒逐渐延长到最多 420 毫秒，末尾 260 毫秒保持原样。长音表使用 50 毫秒窗口和 25 毫秒步长，分别测量起始相邻窗口的最大下降量（↓）和从 150 毫秒起的最大回升量（↑）。宿主根据每个采样点的实际增益计算余量，并记录是否限制了增益。

示例突出「te miro」中的「mi」。宿主保留原始文件，将移除重音标记的副本交给引擎。合成后仅对元音施加一次增益，最大 2.5 dB，并根据余量限制峰值。提前发出的辅音和元音两端各 5 毫秒保持不变。表中测量值取自试听响度匹配之前。

每个标记音符仅允许一个覆盖整音符的 `accent`，显式指定目标 ID 和强度（0–1）。起点以片段内的 tick 表示。单个 IPA 元音 /a e i o u ɯ/ 必须与音符同时开始且至少持续 30 毫秒。拒绝目标音符的音高曲线、重复标记、其他唱法、表情曲线和换气标记。分别记录原始输入和引擎输入的哈希。只修改强度时，可将上次的 `dry` 目录传给 `--reuse`。传输协议不变。听感尚未评估。
