# Pitch audition · VocalSet × 4

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Fixture IDs, SHA-256 and credits](../sdk/portable-dsp/examples/c-api/pitch_listen.json) · [Python](pitch_vocal_audition.py) · [Tests](test_pitch_vocal_audition.py) · [Measurements](pitch_vocal_results.json) · [Original 15 ratings](pitch_audition.md)

<a id="ja"></a>
## 日本語

内部検証用。上記の4録音を `takes` に置き、リポジトリ直下で下のコマンドを実行します。録音は同梱しません。生成した HTML は音声を含みます。低音量で開き、各人の「移調」と「境界」で原音と3編集を最後まで再生して評価します。保存した24回答の JSON は最後のコマンドで照合します。前の15回答版とは別のセッションです。

各録音の持続母音1区間を選び、共通解析の11窓で平均周波数を計算しました。移調誤差は区間の先頭から1104フレームずつ進めた4か所で、原音と出力の同じ2208フレームを比較した値です。変化カーブは音程誤差の集計から除外しました。全12件で別ホストの再出力と記録が一致し、長さ、区間外、両境界を挟むサンプルを保持しました。境界の内側10 msで隣接サンプル差の最大値が増えた f2 の上げ方向と、最大誤差が出た m1 の下げ方向を優先して聴きます。人の試聴、実DAW、自然なビブラートや子音は未検証です。

<a id="en"></a>
## English · Machine-assisted

Place the four pinned recordings in `takes`. Run from the repository root. Open the audio-embedded HTML at low volume. For pitch and edges, play the original and all three edits to the end. Save 24 ratings and verify the downloaded JSON. Keep the earlier 15 responses separate.

One sustained vowel per singer. Mean frequency uses 11 shared analysis windows. Constant shifts use four aligned 2208-frame windows at offsets 1104, 2208, 3312 and 4416. The ramp has no pitch score. All 12 Node replays matched Python WAVs and receipts, with unchanged duration, exterior and both samples across each join. Prioritize f2 up for increased peak sample steps within 10 ms of the joins and m1 down for the largest pitch error. No human ratings, DAW, natural vibrato or consonant checks.

<a id="es"></a>
## Español · Traducción asistida

Coloque las cuatro grabaciones indicadas en `takes` y ejecute desde la raíz. Abra el HTML con audio integrado a bajo volumen. Compare el original y las tres ediciones completas para evaluar la afinación y los bordes. Guarde 24 respuestas y verifique el JSON descargado por separado de las 15 anteriores.

Una vocal sostenida por cantante. Frecuencia media en 11 ventanas y error de transposición en cuatro ventanas de 2208 muestras separadas por 1104, sin puntuar la curva variable. Los 12 WAV y registros coincidieron entre Node y Python. Se conservaron duración, exterior y muestras a ambos lados de las uniones. Revise f2 ascendente por el aumento del salto máximo en 10 ms y m1 descendente por el mayor error. Sin evaluación humana, DAW, vibrato natural ni consonantes.

<a id="zh"></a>
## 简体中文 · 机器辅助翻译

将指定的四份录音放入 `takes`，在仓库根目录运行命令。低音量打开内嵌音频的 HTML。每人分别评估移调和边界，听完原音与三种编辑后保存 24 项回答，使用最后一条命令核对 JSON。与之前的 15 项回答分开处理。

每人选一个持续元音。平均频率使用 11 个分析窗，固定移调误差使用四个对齐的 2208 帧窗口，间隔 1104 帧。变化曲线不计音高误差。Node 与 Python 的 12 份 WAV 和记录一致，时长、区间外及边界两侧的采样值保持不变。优先试听 f2 升调时边界内 10 毫秒的最大相邻采样差增幅，以及 m1 降调时的最大音高误差。尚未进行人工试听、实际 DAW、自然颤音或辅音验证。

```sh
python tools/pitch_vocal_audition.py takes --build four-voices.html
python tools/test_pitch_vocal_audition.py takes node
python tools/pitch_vocal_audition.py takes --check pitch-ratings.json
```

## Windows x64 · 44.1 kHz · PCM16 · 2026-12-21

| Take | Frames [start, end) | Mean Hz | MAE +200 ¢ | MAE −200 ¢ | Max absolute ¢ | Peak step PCM16 start/end, original → +200 ¢ |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| f1 | [66150, 73878) | 262.51 | 0.0535 | 0.3248 | 0.6612 | 184/163 → 178/162 |
| f2 | [264600, 272328) | 525.04 | 0.1171 | 0.1637 | 0.3724 | 763/800 → 770/816 |
| m1 | [88200, 95928) | 127.69 | 0.2447 | 0.9176 | 2.6889 | 77/68 → 77/68 |
| m2 | [44100, 51828) | 124.52 | 0.4302 | 0.2296 | 1.3259 | 219/213 → 219/213 |

`errorsCents = 1200 × log2(outputHz / sourceHz) − targetCents`

`edgePeakStepsPCM16 = [[sourceStart, sourceEnd], [outputStart, outputEnd]]`

`ramp = −100 → +100 → 0 cents` · `latencyFrames = tailFrames = 0`
