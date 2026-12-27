# OSTFPCM1 · CLAP 1.2.7 · 0.2.0

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/README.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/README.md) [![Español](../../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/README.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Bridge](../../../../../../../examples/sdk/offline-singing/clap/prepare.py) · [Plugin](../../../../../../../examples/sdk/offline-singing/clap/voice.cpp) · [Host](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Test](../../../../../../../examples/sdk/offline-singing/clap/check.py) · [Cast](../../phoneme-window/cast.md) · [Stems](../../phoneme-window/stems.md) · [Closure](../../phoneme-window/closure.md)

[Live Formants CLAP](formant-instrument.md) · [Prepared MIDI](vocal-player.md) | [Worker input](worker-input.md) | [OSTFP recall](../cast-recall.md) · [offline-cast-worker/1](../cast-worker.md) · [CLAP group](group.md) · [singing-host/1 → OSTFPCM1](../voice-session.md) · [OSTFPCM1 CLI](worker.md) · [Edits](edits.md) · [C ABI](../../../../../../../examples/sdk/offline-singing/clap/offline_render.h) · [Plugin](../../../../../../../examples/sdk/offline-singing/clap/voice.cpp) · [Host](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Worker](../../../../../../../examples/sdk/offline-singing/clap/prepare.py) · [Test](../../../../../../../examples/sdk/offline-singing/clap/check.py)

`OSTF_CLAP_RENDER_V1` = `org.ostf.example.offline-render/1` · optional example extension

```text
main    plugin.request(snapshot, start_frame, frame_count, voice_id, route)
          → host.enqueue(ticket, request) → copied job
worker    → prepare_request → prepare_voice → offline-cast/1 → OSTFPCM1
main    plugin.complete(ticket, state, size) or plugin.cancel(ticket)
audio   process() reads accepted PCM only
```

`prepare_request(request: dict, snapshots: dict, registry: dict, *, cache=None) -> tuple[int, bytes, dict]`  
`snapshots[1] = (score_bytes, cast_bytes, dict(start_frame=12000, project=None, approved=None))`

```json
{"ticket":2,"snapshot":1,"start":12000,"frames":240480,"voice":"voice.lower","route":"full"}
```

`start_frame → start` · `frame_count → frames` · `voice_id → voice` · 48 kHz · [12000,252480) · 1…2880000 frames

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

```text
control worker   OSTF + offline-cast/1 + host registry
                       ├─ offline-singing/0.2 → selected singer
                       └─ approved OSTFP → isolated stem
                              ↓ prepare_voice()
inactive CLAP    clap.state.load → OSTFPCM1 → instance-owned mono PCM
audio            transport seconds → source frame → mono float32
save / reopen    clap.state.save → host project → clap.state.load
```

`prepare_voice(source: bytes, saved: bytes, registry: dict, voice_id: str, start: int, end: int, **options) -> tuple[bytes, dict]`

```python
from prepare import prepare_voice

def offline_state(score_bytes, cast_bytes, local_registry, voice_id):
    return prepare_voice(score_bytes, cast_bytes, local_registry, voice_id,
                         12000, 252480, project=None, approved=None, start_frame=12000)
```

`org.ostf.example.singing-pcm` · `CLAP_EXT_STATE` · `CLAP_EXT_AUDIO_PORTS` · 0 in / 1 mono out

| bytes | little endian | value |
|---|---|---|
| 0…7 | ASCII | OSTFPCM1 |
| 8…11 | u32 | 48000 |
| 12…15 | u32 | N ≤ 2880000 |
| 16…23 | u64 | F ≥ 0, F + N ≤ 2147483647 × 48000 |
| 24… | N × i16 | mono s16le, [F,F+N) |

`h = round(song_pos_seconds × host_rate / CLAP_SECTIME_FACTOR)`  
`p = (h + segment_offset) × 48000 / host_rate − F`  
`0 ≤ p < N` → linear interpolation / 32768 · outside → 0

### Windows x64 · LLVM-MinGW · CPython 3.12 · Node.js 24 · built sdk/typescript/dist

```powershell
# Repository root, clang++ and python on PATH, CLAP SDK headers in $inc
$inc = "artifacts/clap-sdk-1.2.7/include"
$src = "examples/sdk/offline-singing/clap"
$out = "build/singing-clap-demo"
New-Item -ItemType Directory -ErrorAction Stop $out
clang++ -std=c++17 -O2 -static -shared -I $inc "$src/voice.cpp" -o "$out/voice.clap"
clang++ -std=c++17 -O2 -static -I $inc "$src/host.cpp" -o "$out/host.exe"
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing;examples/sdk/phoneme-window;$src"
python -B -X utf8 "$src/check.py" $out
python -I -B "$src/check_float.py" $out
node "$src/../check_review_archive.mjs" (Get-Command python).Source --pitch $out
clap-validator validate (Resolve-Path "$out/voice.clap").Path
```

[--compare-f32](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [check_float.py](../../../../../../../examples/sdk/offline-singing/clap/check_float.py) · [read_join.py](../../../../../../../examples/sdk/offline-singing/read_join.py) · [check_review_archive.mjs](../../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

[check.py](../../../../../../../examples/sdk/offline-singing/clap/check.py) · [host.cpp](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [voice.cpp](../../../../../../../examples/sdk/offline-singing/clap/voice.cpp) · CLAP_EVENT_TRANSPORT

| output frame | 0 | 37 | 93 | 127 | 256 | 257 | 398 | 511 |
|---|---|---|---|---|---|---|---|---|
| read_join.py · frame offset | 0 | STOP | 301 | 3 | NO_SECONDS | 171 | 0 | 511 |

| Hz | 1 h + 1 frame | last valid start · 1031 frames | blocks |
|---:|---:|---:|---|
| 44100 | 158760001 | 94704028831669 | 1, 257, 512 |
| 48000 | 172800001 | 103079215054969 | 1, 257, 512 |
| 96000 | 345600001 | 206158430110968 | 1, 257, 512 |

| Hz | frames / voice | max absolute error |
|---:|---:|---:|
| 44100 | 265628 | < 3 × 10⁻⁸ |
| 48000 | 289028 | 0 |
| 96000 | 577028 | 0 |

clap-validator 0.4.1 · 19 passed · 0 failed · 0 warnings · 25 skipped

## en

`CLAP_EVENT_TRANSPORT` · Send identical transport events to both voices. Each position in the table applies from that sample until the next event. STOP and NO_SECONDS produce silence. At 44.1, 48 and 96 kHz the probe compared 512 samples starting one frame after one second against independent Python audio, with block sizes 512, 127 and 37. It tested full and cut states. A late out-of-order, out-of-block or undersized transport event clears the affected output block and returns CLAP_PROCESS_ERROR. Hosts must discard failed blocks.

`--compare-f32` · At 44.1 kHz a seek to frame 158760001 exposed unequal float32 samples. The three listed rates now use integer phase relative to the packet start. Other rates retain the floating-point path. The probe compares both voices from full and partial state with independent Python buffers at frame 1 and the two positions above. At 96 kHz the next start would need a source sample beyond the limit. These are short seeks, not continuous playback for an hour.

This optional extension belongs to the example. Query the plugin and host with the same ID. The host initiates selection in the probe. The plugin submits the request through enqueue. Without the service request returns 0 and standard state loading remains available. Keep one queue per instance. Copy UTF-8 IDs before returning. Never reenter or complete inline. Use a fresh nonzero snapshot handle for each immutable score, cast, registry and edit revision. The route must match the selected voice. Commands and paths stay local.

Only the latest accepted ticket can replace the audio. A refused enqueue leaves the previous ticket pending. Store the response against the instance and ticket, since PCM contains no voice ID. Deactivate before completion, then reactivate. Failed completion leaves the ticket available for correction or cancellation. Cancel on edit or worker failure and retain diagnostics at the host. Successful state load invalidates pending work. Drop queued results before instance destruction. The test pipe is internal. The host launches no editor and performs no live synthesis.

en · singing-host/1 · Win64, 48kHz. Duet, 5 tags, 11 blocks, 3+2 mixes, /s/ ×8, 162 resumes. Levels 31/72, 24/72, vibrato 13/24. 72 splits, 90 turns, 63 holds. 25 rejected. 120 gaps, 9 bends, 96 tails, 36 CV, 204 nasals, 88 glides. X-SAMPA ×12, edits 8. Py ja/en/es, 10 IPA↔X-SAMPA. Node 24.19, 6 variants. 2 banks, 5 blocks. No samples, DAW or realtime.

Experimental host integration. Load one instance per voice. On a worker, select a registered singer and bank per voice or supply project and approved for verified OSTFP playback. Keep editable score, cast, edit options and returned provenance in the host. The state stores audio only. It contains no paths, code or approval proof. Supply trusted bytes. Use a fresh instance or deactivate before replacement. A failed load leaves the previous state intact. Empty initial state is silent. Unsupported voices, stale selections and invalid ranges must stop preparation.

Use project seconds at block start and at each transport event. Stop or missing seconds means silence. The host sends loop jumps as transport events. No synthesis, allocation or file access in process. The Windows probe reopens the plugin, checks short stream transfers, six malformed states, variable blocks, stop, missing clock and seeks. Two singers matched stored playback. Linear interpolation is for integration testing. No commercial DAW, live synthesis, MIDI input, editor or VST3/AU validation.

## ja

`CLAP_EVENT_TRANSPORT` · 両声部に同じ再生イベントを送ります。表の各位置はそのサンプルから次の指示まで有効で、STOP と NO_SECONDS の間は無音です。44.1、48、96 kHz で曲頭から1秒と1フレーム後を基準に512サンプルを比較しました。全体と区間の両方で、ブロック長512、127、37の出力が独立した Python の音声と一致しました。時刻が逆行するイベント、ブロック外のイベント、サイズ不足の再生イベントが途中で届くと、その声部の出力ブロックを無音にして CLAP_PROCESS_ERROR を返します。ホストは失敗したブロックを破棄してください。

`--compare-f32` · 44.1 kHz の 158760001 フレーム目から再生すると float32 の値に差が出たため、表の3レートではパケット先頭からの補間位置を整数で計算します。ほかのレートは従来の浮動小数点計算を維持します。フレーム番号1と表の2地点で、全体と区間の状態から再生した2声を Python の独立出力と照合します。96 kHz で最後の開始位置をもう1フレーム進めると補間元が上限を超えます。各地点での短い区間の試験で、1時間の連続再生は未検証です。

この任意拡張は接続例独自の契約です。ホストとプラグインの両方で同じIDを問い合わせます。試験ではホストが選択操作を開始し、プラグインが enqueue で合成を依頼します。未対応ホストでは request が0を返し、従来の状態読み込みを利用できます。インスタンスごとにキューを分け、UTF-8の識別子はコールバックから戻る前にコピーします。コールバック内での再入や即時完了は禁止です。スコア、配役、音源登録、編集内容が変わるたびに新しい非ゼロの snapshot を割り当てます。route は配役にある声部の指定と一致させ、パスや起動コマンドはホスト内に留めます。

採用できるのは最後に受理された ticket だけです。受付拒否では以前の要求が残ります。PCMに声部IDは含まれないため、ホストはインスタンスと ticket の組で結果を管理します。非アクティブにしてから complete を呼び、再度有効化します。完了に失敗した要求は訂正して再送するか cancel します。編集時と合成失敗時にはキャンセルし、診断はホストに保持します。状態の読み込み成功で処理中の要求は無効になります。インスタンス破棄前に残った応答を破棄してください。試験用パイプは内部用です。編集画面とリアルタイム合成は含みません。

ja · singing-host/1 · Win64、48kHz。二声5タグ/拒否11、混音3+2、/s/8、再開162。補正31/72・24/72・揺れ13/24。分割72・折返90・保持63。拒否25。休符120、音程9、語尾96、CV36、鼻音204、移行88。X-SAMPA12、編集8。Py日英西、IPA↔X-SAMPA10。Node24×6。母音表2/拒否5。録音庫・DAW・実時間未検証。

歌唱ソフト向けの試験用接続仕様です。1声部に1インスタンスを使います。ホストの作業スレッドで声部ごとに登録済みの歌手と声フォントを選びます。保存音声を使う場合は project と approved にOSTFPと確認済みハッシュを渡します。スコア、配役、編集内容、戻り値の由来情報はホストが保持します。状態には音声だけを入れ、パスやコマンド、確認済みであることの証明は含めません。信頼できる状態データを使用してください。新規インスタンスか非アクティブ時に読み込み、失敗時は前の状態を保持します。空の初期状態は無音です。未対応の発音、古い配役、不正な区間は準備時にエラーとして扱います。

ホストはブロック先頭と途中の移動時にプロジェクトの秒位置を渡します。停止中や秒位置がない場合は無音です。ループの折り返しも移動イベントで伝えます。process 内では合成、メモリ確保、ファイル操作を行いません。Windowsの最小ホストで再読み込み、分割読み書き、不正な状態6件、可変ブロック、停止、時計なし、シークを検証しました。2声部とも保存音声と再合成が一致しました。線形補間は接続試験用です。市販DAW、リアルタイム合成、MIDI入力、画面編集、VST3・AUは未検証です。

## es

`CLAP_EVENT_TRANSPORT` · Envíe los mismos eventos a ambas voces. Cada posición se aplica desde esa muestra hasta el siguiente evento. STOP y NO_SECONDS producen silencio. A 44,1, 48 y 96 kHz se compararon 512 muestras desde un segundo más un fotograma con audio independiente de Python, usando bloques de 512, 127 y 37 y estados completos y parciales. Un evento de transporte desordenado, fuera del bloque o demasiado corto silencia el bloque afectado y devuelve CLAP_PROCESS_ERROR. Descarte el bloque fallido.

`--compare-f32` · A 44,1 kHz el inicio en el fotograma 158760001 reveló diferencias float32. Las tres frecuencias usan fase entera desde el inicio del paquete. Las demás conservan el cálculo en coma flotante. Se comparan ambas voces del estado completo y parcial con Python en el fotograma 1 y las dos posiciones indicadas. A 96 kHz avanzar otro fotograma exigiría una muestra fuera del límite. Son saltos cortos, sin prueba continua de una hora.

Extensión opcional del ejemplo. Consulte el mismo ID en ambos lados. El anfitrión inicia la selección y el complemento llama a enqueue. Sin servicio, request devuelve 0 y sigue disponible la carga de estado. Use una cola por instancia y copie los identificadores UTF-8 antes de volver. No reentre ni complete dentro de enqueue. Asigne un snapshot nuevo y distinto de cero para cada versión inmutable de partitura, reparto, registro y ediciones. La ruta debe coincidir con la voz. Los comandos y rutas locales permanecen en el anfitrión.

Solo se acepta el último ticket admitido. Un rechazo conserva la petición anterior. Asocie los resultados a instancia y ticket, pues el PCM no identifica la voz. Desactive antes de complete y reactive después. Si falla, reintente o cancele. Cancele al editar o fallar el trabajo y conserve los diagnósticos. Cargar un estado invalida trabajos pendientes. Descarte respuestas antes de destruir la instancia. El canal de prueba es interno. Sin editor ni síntesis en tiempo real.

es · singing-host/1 · Win64, 48kHz. Dúo, 5 tags, 11 rechazos, 3+2 mezclas, /s/ ×8, 162 reinicios. Ajustes 31/72, 24/72, vibrato 13/24. 72 cortes, 90 giros, 63 sostenidos. Rechazos 25. 120 pausas, 9 curvas, 96 colas, 36 CV, 204 nasales, 88 enlaces. X-SAMPA ×12, ed. 8. Py ja/en/es, 10 IPA↔X-SAMPA. Node24×6. 2 tablas, 5 fallos. Sin muestras, DAW ni tiempo real.

Ejemplo experimental con una instancia por voz. En un hilo auxiliar el anfitrión elige el cantante y banco registrados o proporciona project y approved para leer una pista OSTFP verificada. El anfitrión conserva partitura, reparto, ediciones y procedencia. El estado solo guarda audio, sin rutas, código ni prueba de aprobación. Use datos de confianza. Cargue el estado antes de activar. Los errores conservan el estado anterior. El estado inicial vacío produce silencio. Rechace selecciones obsoletas, pronunciaciones incompatibles e intervalos inválidos.

Use segundos del proyecto en cada bloque y evento de transporte, incluidos los saltos de bucle. Sin posición o con transporte detenido se emite silencio. process no sintetiza, reserva memoria ni accede a archivos. En Windows se probaron dos voces, reapertura, transferencias parciales, seis estados inválidos, bloques variables, parada y saltos. Ambas voces coincidieron con las pistas guardadas. Interpolación lineal de prueba. Sin validación en DAW comercial, síntesis en tiempo real, entrada MIDI, editor, VST3 ni AU.

## zh

`CLAP_EVENT_TRANSPORT` · 向两个声部发送相同的播放事件。表中每个位置从该样本起生效，直到下一事件。STOP 和 NO_SECONDS 输出静音。以一秒加一帧为起点，在 44.1、48、96 kHz 下比较 512 个样本。完整和区间状态按 512、127、37 帧分块，均与独立 Python 音频一致。遇到时间乱序、越界或长度不足的播放事件时，将该声部整个输出块静音并返回 CLAP_PROCESS_ERROR。宿主应丢弃失败的块。

`--compare-f32` · 44.1 kHz 从第 158760001 帧开始时出现 float32 差异。表中三种采样率现用整数计算相对数据包起点的插值位置，其他采样率保留浮点路径。在帧号 1 和表中两处，将完整及区间状态的双声部输出与独立 Python 缓冲区比较。96 kHz 最后起点再前进一帧会使插值所需样本越界。仅测试短区间跳转，未连续播放一小时。

这是示例自定义的可选扩展。宿主与插件使用相同 ID 查询。宿主发起选择，插件通过 enqueue 请求合成。没有此服务时 request 返回 0，仍可加载标准状态。每个实例单独排队，返回前复制 UTF-8 标识符。禁止回调重入和立即完成。每次更改原始文件、声部分配、注册表或编辑时，为不可变版本分配新的非零 snapshot。route 必须匹配声部。路径和命令仅由宿主管理。

只接受最后受理的 ticket。拒绝新请求不会取消上一项。PCM 不含声部 ID，宿主按实例和 ticket 管理结果。先停用再调用 complete，随后重新激活。失败后可以更正重试或取消。编辑或合成失败时取消并保留诊断。成功加载状态会使待处理请求失效。销毁实例前丢弃未完成的响应。测试管道仅供内部使用。未包含编辑器和实时合成。

zh · singing-host/1 · Win64，48kHz。标签5、拒绝11，混音3+2，/s/8、恢复162。调整31/72、24/72、颤音13/24，分割72、转折90、保持63。拒绝25。120间隙、9音高、96语尾、36 CV、204鼻音、88滑音。X-SAMPA12，编辑8。Py日英西，IPA↔X-SAMPA10。Node24×6。元音表2/拒绝5。未测录音库、DAW或实时。

试验性接入示例，每个声部使用一个实例。宿主在工作线程选择已注册的歌手和音库，或提供 project 和 approved 读取已确认的 OSTFP 分轨。宿主保留原始文件、声部分配、编辑和来源记录。状态仅保存音频，不含路径、命令或确认凭证。请使用可信数据，在激活前加载。加载失败保留原状态，空状态输出静音。准备时拒绝过期选择、不支持的发音和非法区间。

宿主在块开头和传输事件中提供项目秒位置，包括循环跳转。停止或缺少秒位置时输出静音。process 内不合成、不分配内存、不读写文件。Windows 最小宿主验证了两个声部、重新加载、分段读写、六种错误状态、可变块、停止和跳转。两声部均与保存音频一致。线性插值仅用于接入测试。未验证商业 DAW、实时合成、MIDI 输入、编辑界面、VST3 或 AU。
