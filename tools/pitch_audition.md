# Pitch audition · pitch-ratings/1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

<a id="ja"></a>
## 日本語

[4人の持続母音 · Four voices · Cuatro voces · 四人持续元音](pitch_vocal_audition.md)

リポジトリ内の試聴検証用。既存の [Python デモ](../sdk/portable-dsp/examples/c-api/pitch_session_demo.py) で作成した制御音と指定の VocalSet 録音が必要です。下のコマンドはリポジトリ直下で実行します。最初の2行は素材を新規作成するときだけ使います。録音は同梱しません。

生成した HTML をローカルで開き、低音量で比較します。歌声の移調と境界、制御音のビブラート、無声音・未検出区間、境界の計5項目です。各項目で原音と編集音の再生終了後に評価を選び、15件の回答を保存してください。ダウンロードした JSON のパスを最後のコマンドに指定します。回答を外部に送信しません。HTML には音声が含まれます。

<a id="en"></a>
## English · Machine-assisted

Internal listening check. Run the commands below from the repository root. Skip the first two lines for existing demo sessions. Supply the pinned VocalSet take locally. Open the generated HTML at low volume. Compare transposition and boundaries on the voice, then vibrato, noise and silence, and boundaries on the control. Play the original and each edit to the end. Save all 15 ratings and pass the downloaded JSON path to the last command. Audio is embedded. No answers are sent.

<a id="es"></a>
## Español · Traducción asistida

Prueba interna desde la raíz del repositorio. Omita las dos primeras líneas si ya tiene las sesiones. Use la toma local indicada de VocalSet. Abra el HTML a bajo volumen. Compare transposición y límites en la voz, y vibrato, ruido y silencio, y límites en la señal de control. Escuche el original y cada edición hasta el final. Guarde las 15 valoraciones e indique la ruta del JSON descargado en el último comando. El audio está integrado y no se envían respuestas.

<a id="zh"></a>
## 简体中文 · 机器辅助翻译

从仓库根目录运行内部试听检查。已有演示会话时跳过前两行。请在本地提供指定的 VocalSet 录音。低音量打开 HTML，比较歌声的移调与边界，以及控制音的颤音、噪声与静音、编辑边界。每项听完原音和编辑音后评分，保存全部 15 项，在最后一条命令中填写下载的 JSON 路径。音频已嵌入，回答不会上传。

```sh
python sdk/portable-dsp/examples/c-api/pitch_session_demo.py controlled
python sdk/portable-dsp/examples/c-api/pitch_session_demo.py vocal --vocal f1_long_straight_a.wav
python tools/pitch_audition.py . --build audition.html
python tools/test_pitch_audition.py .
python tools/pitch_audition.py . --check pitch-ratings.json
```

[Python](pitch_audition.py) · [HTML template](pitch_audition.html) · [Tests](test_pitch_audition.py) · [Fixture measurements](../sdk/portable-dsp/examples/c-api/pitch_session_results.json)

| session | source frames [start, end) | comparison |
| --- | --- | --- |
| vocal · 44.1 kHz | 54243–87318 | transpose |
| controlled · 16 kHz | 0–18080 | vibrato |
| controlled | 13760–28160 | gap |
| controlled | 0–32000 | edges |
| vocal | 52038–88200 | vocal-edges |

`pitch-ratings/1` · `sessionSha256` → tasks + labels + 6 × `pitch-render-v1` + 20 × WAV SHA-256

`answers` → 5 × (`up`, `down`, `ramp`) → `ok` / `issue` / `unsure`

- JA　両コマンドとも原音から再解析・再レンダーします。照合不能な旧回答、重複、欠落、不一致は終了コード2で拒否します。既存ページは上書きしません。`review` は違和感と保留の一覧です。再生終了やハッシュは本人の試聴や合格を証明しません。
- EN　Both commands repeat analysis and rendering. Unbound legacy answers, duplicates, missing entries and mismatches exit with 2. Existing pages are preserved. `review` lists issues and uncertain ratings. End events and hashes cannot certify listening or acceptance.
- ES　Ambos comandos repiten el análisis y el renderizado. Respuestas antiguas sin vínculo, duplicadas, incompletas o incompatibles devuelven 2. Se conserva la página existente. `review` recoge dudas y problemas. Ni los eventos ni el resumen certifican la escucha o la aprobación.
- ZH　两条命令都会重新分析并渲染。未绑定的旧回答、重复、缺失或不匹配均返回 2。已有页面不会被覆盖。`review` 列出异常和待定项。播放结束事件和摘要无法证明实际试听或验收通过。
