# Pitch boundary study · 2026-12-21

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Python](pitch_edge_study.py) · [Tests](test_pitch_edge_study.py) · [Baseline](pitch_vocal_audition.md) · [Inputs and credits](../sdk/portable-dsp/examples/c-api/pitch_listen.json)

<a id="ja"></a>
## 日本語

4人の持続母音で比較する内部試作です。指定の録音を takes に置き、リポジトリ直下で実行します。比較用 HTML には f2 の音声が含まれます。低音量で 0.25 秒と約 0.425 秒の音色、クリック、音量低下を聴き比べます。人による試聴・実DAWは未確認です。

各端の内側10 msの最大隣接差が原音を超えた場合だけ、編集音に原音を余弦曲線で戻します。端の混合率を1/16刻みで増やし、10 msの最大差が原音以下、25 msの最大差が現行版以下、10 msのRMS変化が現行版の±0.25 dB以内となる最小の段階を採用します。条件を満たせないときは変更しません。試作の値は探索用であり、聴感の合格基準ではありません。

<a id="en"></a>
## English · Machine-assisted

Internal comparison on four sustained vowels. Put the pinned recordings in takes. Run from the repository root. Listen at low volume near 0.25 and 0.425 seconds in the embedded f2 preview. No listening or DAW qualification.

Only if the 10 ms peak absolute sample step exceeds the source, blend the source back with a half cosine. Try 1/16 increments independently per end. Use the first that meets the source peak, keeps the 25 ms peak at or below baseline and changes 10 ms RMS by at most 0.25 dB relative to baseline. Otherwise keep the edit. These exploratory limits do not certify audibility.

<a id="es"></a>
## Español · Traducción asistida

Prueba interna con cuatro vocales sostenidas. Coloque las grabaciones indicadas en takes y ejecute desde la raíz. Escuche f2 a volumen bajo en 0,25 y 0,425 segundos. Sin evaluación auditiva ni DAW. Si el salto máximo en 10 ms supera al original, mezcle el original con medio coseno en pasos de 1/16 por extremo. Use el primer paso que no supere el máximo original en 10 ms ni el de referencia en 25 ms y mantenga el cambio RMS en 10 ms dentro de ±0,25 dB. Si no hay solución, conserve la edición.

<a id="zh"></a>
## 简体中文 · 机器辅助翻译

四个持续元音的内部实验。将指定录音放入 takes，从仓库根目录运行。低音量试听 f2 在 0.25 和约 0.425 秒处的衔接。尚未进行听感和实际 DAW 验证。仅在 10 毫秒内相邻采样最大差超过原音时，使用半余弦曲线混回原音。两端分别以 1/16 递增，选取首个满足以下条件的比例。10 毫秒最大差不超过原音，25 毫秒最大差不超过现行版本，10 毫秒 RMS 变化在 ±0.25 dB 内。无解时保留现行结果。

```sh
python -B tools/test_pitch_edge_study.py
python -B tools/pitch_edge_study.py takes --preview compare.html
```

### f2 · +200 cents · PCM16 · 44.1 kHz

| Edge | Source 10 ms | Baseline 10 ms | Trial 10 ms | Baseline → trial 25 ms | RMS Δ dB | Mix |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Start | 763 | 770 | 757 | 829 → 829 | −0.0640 | 1/16 |
| End | 800 | 816 | 794 | 875 → 875 | −0.0895 | 3/16 |

Windows x64 · Python 3.12.14 · 12 edits · 665 samples changed in f2/up only · 11 identical selections · interior MAE 0.1171 cents for f2/up · 32 fixed-shift window errors unchanged to four decimals. The ramp has no pitch score. The existing rendering diagram and pitch-render-v1 remain unchanged. No SDK export, saved-session change or new release.

12件中11件は選択区間が一致。f2/up のみ665サンプルが変化。固定移調32窓の内部誤差は小数4桁まで一致。変化カーブの音程精度は未評価。現行SDKと保存済みセッションのレンダー契約には未採用。

## pitch-edge-replay/1

[Node 24](pitch_edge_replay.cjs) · [Tests](test_pitch_edge_replay.py) · [pitch-render-v1](../sdk/portable-dsp/examples/c-api/pitch_render.cjs)

- JA　内部試験用。Python は新しいフォルダーに12件の記録を保存します。原音と対象の JSON を別ホストへ移し、信頼できる別経路で保管した `measurements.json` の該当する `replaySha256` を指定します。下の例は f2/up です。出力先省略時は照合のみ。指定時は一致した WAV だけを新規作成します。既存ファイルは上書きしません。
- EN　Internal test. Transfer the original and one of the 12 records to a second host. Supply the matching `replaySha256` from a separately trusted copy of `measurements.json`. The example uses f2/up. Omit the output to verify only. A successful replay can write a new WAV without overwriting files.
- ES　Prueba interna. Transfiera el original y uno de los 12 registros a otro anfitrión. Use el `replaySha256` correspondiente de una copia de confianza de `measurements.json` guardada por separado. El ejemplo usa f2/up. Sin destino solo verifica. El WAV nuevo no sustituye archivos existentes.
- ZH　内部测试。将原音和 12 份记录中的一份移至另一宿主。请从单独保管的可信 `measurements.json` 获取对应的 `replaySha256`。下例使用 f2/up。省略输出路径时仅核对，指定时仅在一致后新建 WAV，不覆盖现有文件。

```sh
python -B tools/pitch_edge_study.py takes --sessions saved
node tools/pitch_edge_replay.cjs takes/f2_long_straight_a.wav saved/f2-up.json 3dbec224ca78781279d43deee731eedecb029da27d6eeac9756d0fb4a36f7e89
node tools/pitch_edge_replay.cjs takes/f2_long_straight_a.wav saved/f2-up.json 3dbec224ca78781279d43deee731eedecb029da27d6eeac9756d0fb4a36f7e89 new.wav
python -B tools/test_pitch_edge_replay.py takes saved node
```

`original.wav + saved analysis + saved curve → pitch-render-v1 → independent edge search → steps16 + selectionSha256 + wavSha256`

- JA　44.1 kHz の単音モノラル PCM16、両端に原音が残る単一有声区間限定。作業・出力先ともハードリンクが必要です。記録は元のバイト列のまま使います。再整形、原音や処理条件の変更、照合失敗は終了コード2。新しい設定は原音から別の記録を作ります。
- EN　Canonical 44.1 kHz mono PCM16. A single voiced interval needs original context at both ends. Temporary and destination filesystems must support hard links. Preserve exact record bytes. Reformatting, stale inputs, changed policy or any mismatch exit with 2. Use a fresh record from the original for different settings.
- ES　PCM16 mono a 44,1 kHz, un intervalo sonoro con contexto en ambos extremos. Se requieren enlaces físicos en los directorios temporal y de salida. Conserve los bytes exactos. Cambios de formato, original o reglas y discrepancias devuelven 2. Para otros ajustes genere otro registro desde el original.
- ZH　仅限 44.1 kHz 单声道 PCM16 和两端留有原音的单个有声区间。临时目录和输出目录都需支持硬链接。记录须保留原始字节。重新格式化、原音或策略改变、结果不符时返回 2。更改设置时从原音生成新记录。

<a id="edge-native"></a>

## pitch-edge-replay/1 · C99 · C++17

[Edge worker](pitch_edge_worker.c) · [Packet tests](test_pitch_edge_worker.py) · [Host tests](test_pitch_edge_replay.py) · [Portable DSP rc.8](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/portable-dsp-v2026.12.20-rc.8)

- JA　リポジトリ内の比較試験です。Node が原音と記録を照合し、指定した C99（C ABI 1）または C++17 のレンダラーで編集します。次に別の C99 プログラムが両端の混合率を原音と編集音から再計算します。境界処理は SDK 外の試作です。信頼できるローカル実行ファイルの絶対パスを、レンダラー、境界処理の順で指定します。実行失敗時は出力しません。指定省略時は従来の JavaScript 版です。
- EN　Repository experiment. Node verifies the original and record, then runs the C99 client of C ABI 1 or the C++17 renderer. A separate C99 process recomputes the two blends from dry and edited PCM. This edge policy is outside the SDK. Pass absolute paths to trusted local executables, pitch first and edges second. Worker failure produces no output. Without the option, JavaScript remains the default.
- ES　Prueba del repositorio. Node verifica el original y el registro antes de usar el cliente C99 de C ABI 1 o el motor C++17. Otro proceso C99 calcula las mezclas de ambos extremos a partir del audio original y editado. El ajuste de bordes queda fuera del SDK. Indique rutas absolutas de programas locales de confianza, primero tono y luego bordes. Un fallo no genera salida. Sin la opción se usa JavaScript.
- ZH　仓库内部实验。Node 核对原音与记录，再调用使用 C ABI 1 的 C99 客户端或 C++17 渲染器。另一个 C99 进程根据原音和编辑后的 PCM 重新计算两端的混合比例。边界策略尚未纳入 SDK。仅使用可信本地程序的绝对路径，先指定音高渲染器，再指定边界处理程序。运行失败时不输出文件。不带选项时默认使用 JavaScript。

### Windows x64 · LLVM-MinGW Clang 23.1.6 · PowerShell

`pitch_worker.exe` + `libportable_dsp_c.dll` / `pitch_pcm.exe` → `pitch_edge_worker.exe` → `steps16` + PCM16LE → Node SHA-256

```powershell
# Repository root. Set $src to the extracted rc.8 source directory.
$src = (Resolve-Path ./portable-dsp-2026.12.20-rc.8-283c472ca722).Path
$bin = (New-Item -ItemType Directory ./edge-bin).FullName
cmake -S $src -B edge-build -G Ninja -DCMAKE_CXX_COMPILER=clang++ -DCMAKE_BUILD_TYPE=Release -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=OFF
cmake --build edge-build --target portable_dsp_c
cmake --install edge-build --prefix ./edge-install
Copy-Item ./edge-install/bin/libportable_dsp_c.dll $bin
clang -std=c99 -O2 -Iedge-install/include "$src/examples/c-api/pitch_worker.c" ./edge-install/lib/libportable_dsp_c.dll.a -o "$bin/pitch_worker.exe"
clang++ -std=c++17 -O2 -fno-fast-math -ffp-contract=off -static -Iedge-install/include "$src/examples/pitch_pcm.cpp" -o "$bin/pitch_pcm.exe"
clang -std=c99 -O2 -fno-fast-math -ffp-contract=off tools/pitch_edge_worker.c -o "$bin/pitch_edge_worker.exe"
python -B tools/test_pitch_edge_worker.py "$bin/pitch_edge_worker.exe"
python -B tools/test_pitch_edge_replay.py takes saved node --native "$bin/pitch_worker.exe" "$bin/pitch_edge_worker.exe"
python -B tools/test_pitch_edge_replay.py takes saved node --native "$bin/pitch_pcm.exe" "$bin/pitch_edge_worker.exe"
node tools/pitch_edge_replay.cjs --native "$bin/pitch_worker.exe" "$bin/pitch_edge_worker.exe" takes/f2_long_straight_a.wav saved/f2-up.json 3dbec224ca78781279d43deee731eedecb029da27d6eeac9756d0fb4a36f7e89
```

| Node 24.22.3 · Python 3.12.14 | WAV + PCM + steps | Refusals |
| --- | ---: | ---: |
| JavaScript | 12/12 | 11/11 |
| C ABI 1 + C99 | 12/12 | 11/11 |
| C++17 + C99 | 12/12 | 11/11 |

- JA　同じ4録音を3経路で検証。44.1 kHz、モノラル PCM16、両端に前後の音がある単一有声区間のみ。f2/up は 1/16 と 3/16、残り11件は混合なし。合成信号では 0〜16 の全段階を確認。実DAW、他OS、聴感は未確認です。
- EN　Same four recordings on all paths. One voiced interval with context on both sides, 44.1 kHz mono PCM16 only. f2/up used 1/16 and 3/16, with no blend for the other 11. Synthetic inputs covered all 17 steps. No DAW, other OS or listening qualification.
- ES　Las mismas cuatro grabaciones en las tres rutas. Un intervalo sonoro con contexto a ambos lados, mono PCM16 a 44,1 kHz. f2/up usó 1/16 y 3/16. Las otras 11 ediciones no cambiaron. Pruebas sintéticas en los 17 niveles. Sin pruebas en DAW, otros sistemas ni escucha.
- ZH　三条路径使用相同的四份录音。仅限 44.1 kHz 单声道 PCM16、两端留有原音的单个有声区间。f2/up 的比例为 1/16 和 3/16，其余 11 项未混合。合成信号覆盖 17 个档位。未验证实际 DAW、其他系统或听感。

<a id="edge-listen"></a>

## pitch-edge-answers/1 · A/B

[Python](pitch_edge_listen.py) · [HTML](pitch_edge_listen.html) · [PCM tests](test_pitch_edge_listen.py) · [Simulated UI](test_pitch_edge_listen.cjs)

- JA　前節の `saved/f2-up.json` と指定録音を使用します。新しいフォルダーに生成した `listen.html` だけを試聴者に渡し、`key.json` は評価者が別に保管します。小音量でAとBを聴き、継ぎ目が自然な方を選びます。「差を感じない」と「判断保留」は別の回答です。保存した回答を下のコマンドで照合します。音声はHTMLに含まれ、回答は端末内で保存されます。
- EN　Use the pinned take and the preceding f2/up export. Give the listener only the generated `listen.html`. Keep `key.json` separately. At low volume, choose the more natural join, no perceived difference or unsure. Check the downloaded file below. Audio is embedded and answers stay local.
- ES　Use la toma indicada y el registro f2/up anterior. Entregue solo `listen.html` y guarde `key.json` por separado. A bajo volumen elija la unión más natural, sin diferencia perceptible o sin decisión. Verifique el archivo descargado. El audio está integrado y las respuestas quedan en el equipo.
- ZH　使用指定录音和上文导出的 f2/up 记录。只将生成的 `listen.html` 交给试听者，另存 `key.json`。低音量比较两个衔接，选择更自然的一方、听不出差别或暂不能判断。按下方命令核对下载文件。音频内嵌，回答保存在本机。

```sh
python -B tools/pitch_edge_listen.py takes/f2_long_straight_a.wav saved/f2-up.json --build listen
python -B tools/pitch_edge_listen.py takes/f2_long_straight_a.wav saved/f2-up.json --check listen/key.json pitch-edge-answers.json
python -B tools/test_pitch_edge_listen.py takes/f2_long_straight_a.wav saved/f2-up.json
node tools/test_pitch_edge_listen.cjs listen/listen.html
```

| f2 · 44.1 kHz · +200 cents | Frames [start, end) | Join | A/B pairs |
| --- | --- | ---: | --- |
| Start | [257985, 271215) | 264600 | baseline/trial, trial/baseline, baseline/baseline |
| End | [265713, 278943) | 272328 | baseline/trial, trial/baseline, baseline/baseline |

- JA　各300 msの外端220フレームだけをフェードし、200 msの無音を挟んで2回再生。6組の順は生成ごとに無作為化します。`preferences` は両端別の選択数、`identicalPairs` は同一音への回答です。同一音は選択数から除外します。照合は録音、編集、試聴順と回答の対応を確認するもので、本人の試聴や優劣を証明しません。最後のNodeコマンドは試験用の架空回答を出力します。
- EN　Fade only the outer 220 frames of each 300 ms excerpt. Play twice with 200 ms silence. Shuffle the six pairs per build. `preferences` counts each join separately. `identicalPairs` reports controls separately. Matching a report to the recording, edit and presentation order cannot prove attendance or superiority. The last Node command emits synthetic answers only.
- ES　Fundidos en los 220 fotogramas extremos de cada fragmento de 300 ms. Dos repeticiones con 200 ms de silencio. Se barajan seis pares por página. `preferences` cuenta cada unión y `identicalPairs` muestra los controles aparte. La verificación no certifica escucha ni superioridad. El último comando genera respuestas ficticias.
- ZH　每段 300 毫秒，仅在首尾 220 帧淡入淡出。播放两次，中间静音 200 毫秒。每次生成时打乱六组顺序。`preferences` 分别统计两端，`identicalPairs` 单独列出相同音频组。核对结果不能证明实际试听或优劣。最后一条 Node 命令仅生成模拟回答。

<a id="offsets"></a>

## pitch-edge-offsets/1 · 44.1 kHz · PCM16

[Python](pitch_edge_offsets.py) · [Replay tests](test_pitch_edge_offsets.py) · [Player](pitch_offset_preview.py) · [HTML](pitch_offset_preview.html) · [Clip tests](test_pitch_offset_preview.py)

- JA　上記の4録音で開始端、終了端、両端をそれぞれ前後1または220フレーム動かし、基準を含む13配置を毎回原音から解析します。区間は開始を含み、終了を含みません。単一有声区間以外は記録を出力しません。各配置で±200セントと、開始−100・中間＋100・終了0セントのカーブを検証します。下の例では同じ原音フレーム範囲で f2 の上げ方向を比較できます。音量を下げてから再生してください。位置を変えると解析窓や位相も変わるため、開始だけの変更でも終了端の処理が変わり得ます。
- EN　For each of four pinned takes, move the start, end or both by ±1 or ±220 frames. Reanalyze all 13 placements including the reference from the original. Each half-open selection must be fully voiced. Test ±200 cents and the −100 → +100 → 0 ramp. The local HTML player holds the listening window fixed for f2 up. Start at low volume. Moving just the start can also affect the end because analysis windows and phase depend on placement.
- ES　En cada una de las cuatro tomas, mueva el inicio, el final o ambos en ±1 o ±220 fotogramas. Se analizan desde el original 13 posiciones incluida la referencia. Cada intervalo con final excluido debe ser sonoro en su totalidad. Se prueban ±200 cents y la curva −100 → +100 → 0. La página local compara f2 ascendente con la misma ventana de escucha. Empiece a volumen bajo. Cambiar el inicio puede alterar el final por la fase y las ventanas de análisis.
- ZH　对四份指定录音分别移动起点、终点或两端，偏移 ±1 或 ±220 帧。包含基准位置在内共 13 种位置，每次从原音重新分析。左闭右开区间必须全程有声。测试 ±200 音分和 −100 → +100 → 0 曲线。页面在固定试听窗口内比较 f2 升调，请先调低音量。移动起点会影响分析窗和相位，因此也可能改变终点处理。

```sh
python -B tools/pitch_edge_offsets.py takes offsets
python -B tools/test_pitch_edge_offsets.py takes offsets --node node --native edge-bin/pitch_worker.exe edge-bin/pitch_edge_worker.exe
python -B tools/pitch_offset_preview.py takes offsets positions.html
python -B tools/test_pitch_offset_preview.py takes offsets
```

| Take | Ranges | Edits | Changed edits | Within | Adjusted | Retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| f1 | 13 | 39 | 0 | 78 | 0 | 0 |
| f2 | 13 | 39 | 9 | 60 | 14 | 4 |
| m1 | 13 | 39 | 0 | 78 | 0 | 0 |
| m2 | 13 | 39 | 0 | 78 | 0 | 0 |
| Total | 52 | 156 | 9 | 294 | 14 | 4 |

### f2 +200 · 10 ms peak step · source / baseline / trial

| Δ start | Δ end | Start | End | Mix × 16 |
| ---: | ---: | --- | --- | --- |
| 0 | 0 | 763 / 770 / 757 | 800 / 816 / 794 | 1, 3 |
| -220 | 0 | 815 / 815 / 815 | 800 / 824 / 824 | 0, 0 |
| 0 | -220 | 763 / 770 / 757 | 800 / 750 / 750 | 1, 0 |
| -220 | -220 | 815 / 815 / 815 | 800 / 750 / 750 | 0, 0 |
| -1 | 0 | 763 / 762 / 762 | 800 / 798 / 798 | 0, 0 |
| 0 | -1 | 763 / 770 / 757 | 800 / 816 / 794 | 1, 3 |
| -1 | -1 | 763 / 762 / 762 | 800 / 798 / 798 | 0, 0 |
| 1 | 0 | 763 / 776 / 763 | 800 / 819 / 797 | 1, 3 |
| 0 | 1 | 763 / 770 / 757 | 800 / 816 / 794 | 1, 3 |
| 1 | 1 | 763 / 776 / 763 | 800 / 819 / 798 | 1, 3 |
| 220 | 0 | 763 / 789 / 789 | 800 / 813 / 797 | 0, 2 |
| 0 | 220 | 763 / 770 / 757 | 774 / 801 / 801 | 1, 0 |
| 220 | 220 | 763 / 789 / 789 | 774 / 789 / 773 | 0, 1 |

- JA　312端のうち294端は原音の最大差以内、14端は調整、4端は条件を満たせず現行版を維持。開始−220の終了端は全16段階で最小804（原音800）。開始＋220の2配置の開始端と終了だけ＋220の終了端では、最大差の両条件を満たす最小音量変化がそれぞれ0.4524、0.2588 dBで、上限0.25 dBを超えました。重複する同じ録音の測定です。音質の優劣を示しません。
- EN　Count each end separately. Within means no correction needed. Adjusted means all limits met. Retained means no admissible blend. At (−220, 0) the best end peak was 804 versus 800 dry. At (+220, 0) and (+220, +220) the start required at least 0.4524 dB, and at (0, +220) the end required 0.2588 dB, above 0.25 dB. These overlapping windows do not establish perceptual quality.
- ES　Se cuentan extremos. 294 ya cumplían el límite, 14 se ajustaron y 4 se mantuvieron por las restricciones. En (−220, 0) el mínimo final fue 804 frente a 800. Los otros tres exigían 0,4524 o 0,2588 dB, por encima de 0,25 dB. Las ventanas se solapan y no demuestran calidad perceptiva.
- ZH　按端点统计。294 个已在原音最大差以内，14 个调整，4 个因不满足约束而保留现行结果。(−220, 0) 终点最小值为 804，原音为 800。其余三处需要 0.4524 或 0.2588 dB，超过 0.25 dB。窗口重叠，不能据此判断听感。

<a id="smooth"></a>
## Retained ends · 境界の平滑化 · Suavizado · 边界平滑

[Python](pitch_edge_smooth.py) · [Tests](test_pitch_edge_smooth.py) · [Input](#offsets)

```sh
python -B tools/test_pitch_edge_smooth.py
python -B tools/pitch_edge_smooth.py takes offsets smooth
```

Windows x64 · Python 3.12.14 · VocalSet f2 +200 cents · mono PCM16 44100 Hz

| Offset (frames) | End | Mix /16 | Peak step 10 ms (dry / previous / new) | 25 ms (previous / new) | Δ dB | Changed frames |
|---|---|---:|---|---|---:|---:|
| −220, 0 | end | 13 | 800 / 824 / 800 | 845 / 845 | −0.03227 | 375 |
| +220, 0 | start | 5 | 763 / 789 / 759 | 854 / 854 | −0.01462 | 352 |
| 0, +220 | end | 8 | 774 / 801 / 772 | 876 / 876 | −0.01872 | 362 |
| +220, +220 | start | 5 | 763 / 789 / 759 | 854 / 854 | −0.01462 | 352 |

- JA　前節の固定入力で156件を再現。従来の調整を見送った4端だけ、10 ms内にハン窓を掛けた対称3点平均（1:2:1）を混ぜ、原音の最大差以下、25 msの最大差を増やさず、音量差±0.25 dB以内になる最小段階を選びます。該当しなければ保持。残り308端、両端の接続サンプル、区間外、長さは不変。開始位置の重複あり。新規フォルダの compare.html で元音声・従来・平滑化を比較し、report.json で照合できます。SDK外の試験で、実DAWと聴感は未確認です。
- EN　Replay the pinned sweep into a new folder. Only four retained ends use a Hann-weighted symmetric 1:2:1 average inside 10 ms. Choose the first of 16 mixes meeting the dry step limit, unchanged or lower 25 ms peak and ±0.25 dB level bound. Otherwise keep the previous output. Across 156 renders the other 308 ends, join samples, exterior and length stayed exact. One start repeats. Compare original, previous and smoothed clips in compare.html and verify hashes in report.json. External Python experiment only, no DAW or listening evidence.
- ES　En 156 renderizados, solo cuatro extremos conservados usan una media simétrica 1:2:1 con ventana Hann de 10 ms. Se elige la primera mezcla de 16 que respeta el máximo original, no aumenta el de 25 ms y queda dentro de ±0,25 dB. Si ninguna cumple se conserva la salida. Los otros 308 extremos, las uniones, el exterior y la duración siguen intactos. Un inicio se repite. La carpeta nueva contiene compare.html y report.json. Ensayo externo sin DAW ni escucha.
- ZH　重现156次渲染，仅对先前保留的4个端点在10毫秒内使用汉恩窗加权的对称三点平均（1:2:1）。从16档中选择满足原音差值上限、25毫秒峰值不增加且电平差在±0.25 dB以内的最低档，否则保持原结果。其余308个端点、连接样本、区间外和长度不变。一个起点重复。新目录包含 compare.html 和 report.json。仅为外部实验，未验证实际 DAW 或听感。

<a id="smooth-native"></a>
## Native replay · C99での再現 · Reproducción C99 · C99 重渲染

[Node](pitch_edge_replay.cjs) · [C99](pitch_edge_worker.c) · [Test](test_pitch_native_smooth.py) · [Build](#edge-native) · [Python input](#smooth)

```sh
python -B tools/test_pitch_native_smooth.py takes offsets smooth/report.json edge-bin/pitch_worker.exe edge-bin/pitch_edge_worker.exe --node node
node tools/pitch_edge_replay.cjs --native ABS_PITCH_WORKER ABS_EDGE_WORKER --smooth EXPECTED_WAV_SHA256 source.wav record.json RECORD_SHA256
```

- JA　前節のレポートで同じ record の sha256 を指定します。信頼できる offsets/index.json の編集記録ハッシュは別に渡します。従来の波形を照合後、原音の最大差を超えた端だけ再処理します。末尾に新しい WAV のパスを付けると照合成功後に保存します。一時領域と保存先にはハードリンク対応が必要です。指定なしの従来動作は維持します。
- EN　Use sha256 for the matching record in the trusted smoothing report and the separate record digest in offsets/index.json. After verifying the previous WAV, only ends above the dry peak qualify. Append a new WAV path to save after verification. Temporary and output directories need hard link support. Omitting --smooth retains the old policy.
- ES　Use el sha256 del registro correspondiente en el informe de confianza y el resumen del registro en offsets/index.json. Tras verificar el WAV previo se procesan solo los extremos que superan el máximo original. Añada una ruta WAV nueva para guardar tras verificar. Las carpetas temporal y de destino necesitan enlaces físicos. Sin --smooth se conserva la política anterior.
- ZH　从可信报告中选取相同 record 对应的 sha256，另从 offsets/index.json 取得编辑记录摘要。核对原渲染后，仅处理超过原音上限的端点。末尾可加新 WAV 路径，核对成功后保存。临时和输出目录需支持硬链接。省略 --smooth 沿用原处理。

Windows x64 · Node 24.22.3 · LLVM-MinGW Clang 23.1.6 C99 · Python 3.12.14 · 44.1 kHz mono · 156/156 WAV SHA-256 · 4 changed · 0–16 synthetic steps · 1 wrong digest refused

- JA　1件で保存と上書き拒否を確認。実DAWと聴感は未検証。SDK配布物の変更なし。
- EN　One save and overwrite refusal verified. No real DAW or listening evidence. Distribution unchanged.
- ES　Un guardado y un rechazo de sobrescritura verificados. Sin DAW ni escucha. Distribución sin cambios.
- ZH　验证了一次保存和拒绝覆盖。未验证实际 DAW 或听感。发行包未变。
