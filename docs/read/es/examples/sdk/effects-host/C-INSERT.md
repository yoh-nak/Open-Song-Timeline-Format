# Ping Pong Delay · C ABI 1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/effects-host/C-INSERT.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/effects-host/C-INSERT.md) [![Español](../../../../../images/nav/lang-es.svg)](C-INSERT.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/effects-host/C-INSERT.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/effects-host/C-INSERT.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted reading guide

[Portable DSP rc.5](README.md) · [C99](../../../../../../examples/sdk/effects-host/ping_insert.h) · [C99 implementation](../../../../../../examples/sdk/effects-host/ping_insert.c) · [Consumer](../../../../../../examples/sdk/effects-host/ping_consumer.c) · [WASAPI](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) · [Direct calls](../../../../../../examples/sdk/effects-host/audit_insert.py)

<a id="ja"></a>
## 日本語

外部アプリやプラグインから [C99ライブラリ](#embed) だけをリンクできます。音声処理を担当するスレッドで切替位置の直前まで処理して ping_set_bypass を呼びます。1で原音へ、0で処理音へ、1フレームに1/64ずつ移ります。途中の反転も可能です。原音だけの間も内部の反復音とWetは進み、CPU処理は続きます。ping_get_settings でWetの目標値とバイパスを取得し、ホスト側で各値を保存します。停止中に ping_restore_stopped で復元すると、残響を消して目標値を即時適用します。ping_seek_stopped が再現するのは初期設定からのWet履歴のみです。バイパス履歴はホスト側で再生してください。

左右交互のFloat32なら ping_process_packet に同じ入出力バッファを渡します。samples は frames の2倍です。左右別と同じ上限・イベント規則で、ホスト側の分割は不要です。末尾の不正な入力でも処理前に拒否します。

ホストのステレオトラックに挿し、原音を遅らせずに左右交互の反復音を足します。公開版のC ABI 1を使うサンプルです。下記の11関数はサンプル内で定義します。処理の前に1ストリームにつき1個作成し、同時に複数のスレッドから呼ばないでください。停止中にリセットすると残響とランプが消え、Wetが50%に戻ります。シーク時に履歴を保つには先頭から移動先の直前まで出力せず再処理します。最後に破棄します。

停止中のシークには ping_seek_stopped を使います。使用中と予備の2個を同じレート・最大長で事前に作り、音声コールバックを止めてから呼びます。0以上length未満の移動先と、保存した左右の入力、先頭から移動先の直前までのWet変更を絶対フレームの昇順で渡します。履歴の欠落は自動検出できません。成功時だけホストの位置を移し、移動先のイベントは再開パケットの位置0で渡します。失敗時は元の処理位置で継続できます。予備側の状態は破棄可能です。復元時間は移動先までの長さに比例します。

ホストの要求が準備した最大長を超えるときは、ping_process_planar_packet に左右別のバッファをまとめて渡します。最大65,536フレーム、各フレームにWetイベントを1件まで指定できます。イベント配列と音声を分離し、位置を昇順に並べます。17件目の直前か準備した最大長で区切ります。パケット先頭からの位置を指定すると、全体を検査してから分割し、各ブロックの位置に換算します。--wasapi-packet はこのC99関数を使います。--wasapi-64 と --wasapi-64-min は計測用にホスト側で分割し、各呼び出しを記録します。今回の共有周期は標準も最短も480フレームで、64フレームは内部の上限です。

左右別のFloat32バッファには ping_process_planar を使います。入力と出力は各2本で、各出力は同じ側の入力と完全に同一か、他の全領域から独立させます。ポインター配列と音声は分離してください。0フレームでは配列を省略できます。形式を切り替えても反復音とランプが続きます。WASAPIに渡す直前に左右を交互に並べます。--wasapi-planar-mmcss は再生中だけ処理スレッドをMMCSSのAudioに登録します。通常時は940回中1回の時間超過、キューの空き13回を観測しました。登録時の976回では両方とも0回でした。短時間の観測で、因果関係や期限の保証はありません。

ping_process の入力は左右交互のFloat32、各値は−1〜1、入出力は同一バッファです。ブロック先頭を0としてWetを0〜1で指定します。ランプはイベント位置で第1ステップを適用し、途中で変更すると直前の値から再開します。空ブロックは状態を保持します。引数不正時は波形と履歴を保持し、内部失敗時は該当出力を破棄し停止してリセットします。フィードバックは50%固定、サイドチェーンとリミッターはありません。出力が±1を超えることがあります。末尾には必要な長さの無音を渡してください。

Windows x64のWASAPI共有出力で試験ストリームだけを消音し、処理結果をバッファに書いて送信しました。停止後に48,000、6,000フレームへ移動し、全サンプルを独立計算と比較しました。送信直前の比較で、実DAW、スピーカー、最終バッファの再生完了は未検証です。下表の時間は実測で、将来の期限を保証しません。

<a id="en"></a>
## English

Link the [C99 library](#embed) from an application or plug-in. On the audio owner, split at the change and call ping_set_bypass. Move toward dry (1) or processed (0) by 1/64 per frame, reversible mid-fade. Echo history, Wet and CPU work continue under bypass. Use ping_get_settings between calls and persist the two targets individually. On stopped transport ping_restore_stopped clears echoes and applies targets immediately. ping_seek_stopped replays only Wet from defaults. Replay bypass changes yourself when reconstructing the fade.

For interleaved Float32, call ping_process_packet in place with samples equal to twice frames. It uses the planar packet limits and event rules, splits internally and rejects invalid trailing input before processing.

Insert the example on a stereo track for alternating echoes with zero dry latency. These eleven local functions consume the published C ABI 1. Create one instance per stream before playback and serialize calls. Reset while stopped to clear echoes and ramps and restore 50% wet. To retain history across a seek, replay silently from zero up to but excluding the target. Destroy after stopping.

For ping_seek_stopped prepare a second instance with the same rate and maximum. Stop callbacks and supply retained stereo input, a destination in [0,length) and all wet events in [0,target) in increasing absolute frames. Missing events cannot be inferred. Advance the host cursor only on success. Submit an event at the destination at offset zero in the resumed packet. On failure continue at the old processing cursor. The spare is scratch. Work grows with the replayed prefix.

When a host request exceeds the prepared maximum, pass both planes to ping_process_planar_packet. It validates the entire packet before slicing and rebases up to one wet event per frame across at most 65536 frames. Keep events separate from audio and strictly ordered. Split before event 17 or at the prepared frame limit. --wasapi-packet uses this C99 function. The two timing modes split in the host to measure individual calls. Both default and minimum shared periods were 480 frames. The 64-frame limit applies inside the host.

For separate Float32 planes use ping_process_planar with two inputs and two outputs. Each output must exactly replace its own input or be disjoint from every other plane. Keep pointer arrays separate. Zero frames allow null arrays. Layout changes retain both ramps and echoes. Pack channels only at the WASAPI boundary. --wasapi-planar-mmcss registers the servicing thread with MMCSS Audio only during playback. Default scheduling had one overrun and 13 empty queues in 940 calls. Both were zero in 976 registered calls. Short runs do not establish causation or guarantee deadlines.

For ping_process use in-place interleaved stereo Float32 in [−1,1]. Wet events use block-relative frames and gains in [0,1]. The first step lands on the event frame. A new ramp starts from the previous sample’s value. Empty blocks preserve state. Invalid arguments preserve audio and state. On internal failure discard the output, stop and reset. Feedback is fixed at 50%. No sidechain or limiter. Output can exceed full scale. Feed zeros for the desired tail.

Windows x64 shared WASAPI muted only this stream and submitted processed buffers. After stopping, seeks to frames 48000 and 6000 rebuilt history. Every submitted sample was checked against independent arithmetic using a copy taken before release. No DAW, speaker or final drain verification. Observations do not guarantee deadlines.

<a id="es"></a>
## Español

Enlace la [biblioteca C99](#embed) desde una aplicación o complemento. En el hilo de audio divida el bloque en el punto de cambio y llame a ping_set_bypass. La mezcla avanza 1/64 por trama hacia la señal directa (1) o procesada (0) y puede invertirse. El eco, Wet y el cálculo continúan. Guarde por separado ambos objetivos de ping_get_settings. Con el transporte parado, ping_restore_stopped limpia los ecos y aplica los valores al instante. ping_seek_stopped solo reproduce Wet desde los valores iniciales. El anfitrión debe reproducir los cambios de bypass.

Para Float32 intercalado, use ping_process_packet en el mismo búfer con dos muestras por trama. Se aplican los límites y eventos del paquete planar. La división es interna y se rechazan datos finales inválidos antes de procesar.

Inserte el ejemplo en una pista estéreo para ecos alternos sin retrasar el sonido directo. Las once funciones locales usan la ABI C 1 publicada. Cree una instancia por flujo y serialice las llamadas. Con el transporte detenido, reinicie para borrar ecos y rampas y volver al 50% de mezcla. Para conservar el historial procese desde cero hasta justo antes del destino sin emitir audio. Destruya la instancia al detenerse.

Para ping_seek_stopped prepare otra instancia con la misma frecuencia y máximo. Detenga las llamadas de audio y entregue la entrada estéreo, un destino en [0,length) y todos los eventos de [0,target) en cuadros absolutos crecientes. No se detectan omisiones. Mueva el cursor solo si hay éxito. Aplique el evento de destino en la posición cero del paquete reanudado. Si falla, continúe desde el cursor anterior. La reserva es temporal. El coste crece con el prefijo.

Si el anfitrión solicita más cuadros de los preparados, pase ambos planos a ping_process_planar_packet. Valida todo el paquete antes de dividirlo y reajusta hasta un evento por cuadro en paquetes de hasta 65536 cuadros. Separe los eventos del audio y ordénelos sin repetir posiciones. Se divide antes del evento 17 o al llegar al límite preparado. --wasapi-packet usa esta función C99. Los dos modos de medición dividen en el anfitrión para cronometrar cada llamada. Los períodos compartidos normal y mínimo fueron de 480 cuadros. El límite de 64 es interno.

Para planos Float32 use ping_process_planar con dos entradas y dos salidas. Cada salida puede sustituir exactamente su entrada o quedar separada de todos los planos. Separe las matrices de punteros. Con cero cuadros se admiten matrices nulas. Cambiar de formato conserva rampas y ecos. WASAPI recibe canales intercalados. --wasapi-planar-mmcss registra el hilo en MMCSS Audio solo durante la reproducción. Sin registro hubo un exceso y 13 colas vacías en 940 llamadas. Con registro ambos fueron cero en 976 llamadas. Sin garantía temporal ni causal.

Con ping_process use estéreo Float32 intercalado en [−1,1] en el mismo búfer. Los eventos de mezcla en [0,1] usan posiciones relativas al bloque. La rampa avanza en el cuadro del evento desde el último valor. Los bloques vacíos conservan el estado. Los argumentos inválidos conservan audio y estado. Ante un fallo interno descarte la salida, detenga y reinicie. Realimentación fija del 50%, sin cadena lateral ni limitador. La salida puede superar la escala completa. Envíe ceros para la cola.

En Windows x64 se enviaron búferes procesados por WASAPI compartido con solo este flujo silenciado. Tras detener y saltar a 48000 y 6000 se compararon todas las muestras antes de la entrega con un cálculo independiente. Sin verificación de DAW, altavoces o vaciado final ni garantía de plazos.

<a id="zh"></a>
## 简体中文

应用或插件可单独链接 [C99 库](#embed)。音频线程在切换处拆分音频块并调用 ping_set_bypass，每帧向干声（1）或处理声（0）移动 1/64，可中途反向。旁通时回声、Wet 和计算继续。用 ping_get_settings 读取并分别保存两个目标值。停止后调用 ping_restore_stopped 清空回声并立即应用目标。ping_seek_stopped 只从默认值重放 Wet，旁通历史须由宿主重放。

交错 Float32 请用 ping_process_packet 原地处理，samples 为 frames 的两倍。沿用分平面包的上限和事件规则，内部自动分块，在处理前拒绝末尾无效输入。

将示例插入立体声轨道，在不延迟干声的情况下添加左右交替的回声。十一个本地函数使用已发布的 C ABI 1。每条流创建一个实例，串行调用。停止后重置可清除回声和渐变并恢复 50% 湿声。跳转时如需保留历史，从零静默处理到目标帧之前。停止后销毁实例。

调用 ping_seek_stopped 前，按相同采样率和最大帧数准备备用实例并停止回调。传入保留的立体声输入、[0,length) 内的目标帧以及 [0,target) 内全部湿声事件，按绝对帧递增排列。无法自动识别遗漏事件。仅成功后移动主机游标。目标帧事件在恢复包的偏移零处提交。失败时从原处理位置继续。备用状态可丢弃，耗时随重放长度增加。

主机请求超过准备上限时，将两个声道交给 ping_process_planar_packet。先验证整个包，再按上限分块并换算事件位置。每包最多 65536 帧，每帧最多一个湿声事件。事件与音频分开存放，位置严格递增。在第 17 个事件之前或准备的帧数上限处分块。--wasapi-packet 调用该 C99 函数。两个计时模式由主机分块以测量每次调用。本次共享设备默认和最短周期均为 480 帧，64 帧是内部上限。

左右声道独立时使用 ping_process_planar，输入和输出各两路 Float32。每路输出只能与本路输入完全相同或与其他所有平面分离。指针数组与音频分开。零帧可传空数组。切换布局保留渐变和回声。仅在提交 WASAPI 时交错排列。--wasapi-planar-mmcss 只在播放时将处理线程注册到 MMCSS Audio。普通模式 940 次中超时 1 次，空队列 13 次。注册后 976 次中两项均为零。短时观察不证明因果关系或保证时限。

ping_process 原位处理交错双声道 Float32，输入范围为 [−1,1]。湿声事件以块起点为零，范围为 [0,1]。事件帧从前一个值走出第一步。空块保持状态。参数错误时保留音频和状态，内部失败时丢弃输出并停止、重置。反馈固定为 50%，无侧链或限幅器，输出可能超过满幅。按所需尾音长度补零。

在 Windows x64 的共享 WASAPI 上仅将测试流静音，提交处理后的缓冲区。停止后跳转到 48000 和 6000 帧，将提交前的所有样本与独立计算比较。未验证实际 DAW、扬声器或末尾缓冲区播放完成情况，也不保证处理时限。

## C99 · Windows x64 · LLVM-MinGW Clang 23.1.6

```c
int32_t ping_create(unsigned hz, size_t maximum, ping_insert **out);
int32_t ping_process(ping_insert *s, float *audio, size_t frames, size_t samples,
                     const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_process_planar(ping_insert *s, const float *const *inputs,
                            float *const *outputs, size_t frames, size_t channels,
                            const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_process_packet(ping_insert *s, float *audio, size_t frames, size_t samples,
                            const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_process_planar_packet(ping_insert *s, const float *const *inputs,
                                   float *const *outputs, size_t frames, size_t channels,
                                   const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_seek_stopped(ping_insert *active, ping_insert *spare,
                          const float *const *inputs, size_t length, size_t target,
                          const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_reset(ping_insert *s);
void ping_destroy(ping_insert *s);
```

| Parameter | Contract |
|---|---|
| hz / maximum | 44100 or 48000 Hz / 1…65536 frames |
| channels (planar) | 2, including empty blocks. Each plane holds at least frames samples. |
| frames (packet) | 0…65536, 0…frames events relative to packet start, strictly increasing |
| frames / samples (single block) | 0…maximum / 2 × frames |
| count (single block) | 0…min(16, frames), strictly increasing offsets in [0, frames) |
| ramp_frames | 0 = immediate, otherwise linear across blocks |
| status | PORTABLE_DSP_C_OK = 0, PORTABLE_DSP_C_INVALID_ARGUMENT = 1, other errors propagate |
| dry / wet | 0 / 5513 or 6000 frames |
| 48 kHz impulse · 50% wet | L[0] = 0.5 → R[6000] = 0.5 → L[12000] = 0.25 |

From this directory with an installed SDK prefix in `DSP_PREFIX` and the extracted rc.5 source directory in `DSP_SOURCE` (PowerShell, Ninja, Clang on PATH) —

```powershell
cmake -S . -B build -G Ninja -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ -DCMAKE_BUILD_TYPE=Release "-DCMAKE_PREFIX_PATH=$env:DSP_PREFIX"
cmake --build build
ctest --test-dir build --output-on-failure
./build/ping_wasapi.exe --wasapi
./build/ping_wasapi.exe --wasapi-planar
./build/ping_wasapi.exe --wasapi-planar-mmcss
./build/ping_wasapi.exe --wasapi-packet
./build/ping_wasapi.exe --wasapi-64 > default.csv
./build/ping_wasapi.exe --wasapi-64-min > minimum.csv
python -B check_packets.py default.csv minimum.csv
./build/ping_wasapi.exe --wasapi-dense > dense.csv
./build/ping_wasapi.exe --wasapi-interleaved-dense > interleaved.csv
python check_dense.py interleaved.csv
python -B check_dense.py dense.csv
./build/ping_wasapi.exe --wasapi-restart > restart.csv
python -B check_restart.py restart.csv
python -B test_packets.py
python -B audit_insert.py "$env:DSP_SOURCE"
```

### Stop / seek / restart · Windows x64 · muted WASAPI · 48 kHz · MMCSS Audio

[8 runs](../../../../../../examples/sdk/effects-host/ping-restart.csv) · [Independent stereo check](../../../../../../examples/sdk/effects-host/check_restart.py) · [C99 failure tests](../../../../../../examples/sdk/effects-host/ping_planes.c)

| From | Target | Result | First submitted frame | L | R |
|---:|---:|---|---:|---:|---:|
| 12013 | 48005 | Invalid prefix | 12013 | 0.0126953125 | 0.0439453125 |
| 24026 | 48005 | OK | 48005 | 0.0234642029 | 0.000885009766 |
| 60021 | 48005 | OK | 48005 | 0.0234642029 | 0.000885009766 |
| 60018 | 90000 | Tail | 90000 | −0.00222977996 | 0.000272274017 |

195 packets · 90091 stereo frames · 50668 wet events · 0 overruns / empty queues / late releases. Peak stopped preparation 1559.2 µs, peak packet DSP 98.3 µs, peak service 101.7 µs. The invalid prefix includes an event outside the replay range. The host stops and clears the endpoint queue before restarting. From and start are processing positions, not audible playback positions. Startup silence, replay and final drain are outside packet timing. No DAW or gapless playback claim.

### Wet · 30 s · Windows x64 · 48 kHz · MMCSS Audio

[WASAPI CSV](../../../../../../examples/sdk/effects-host/ping-dense.csv) · [Python](../../../../../../examples/sdk/effects-host/check_dense.py) · [C99](../../../../../../examples/sdk/effects-host/ping_planes.c)

32 frames × 45,000 → 810,000 events · 480 frames/packet → 270 events/packet

| Frame mod 32 | Wet target | Ramp frames | Wet reached |
|---|---:|---:|---:|
| 0 | 1 | 16 | 0.75 at frame 7 |
| 8 | 0.25 | 8 | 0.25 at frame 15 |
| 16…31 | 1/32…16/32 | 0 | 0.5 at frame 31 |

| Packets | Peak DSP µs | Max gap µs | Min estimated margin µs | Overruns / empty / late |
|---:|---:|---:|---:|---:|
| 3000 | 232.0 | 10956.7 | 19765.5 | 0 / 0 / 0 |

[Interleaved Float32 · 48 kHz · MMCSS Audio · 30 s](../../../../../../examples/sdk/effects-host/ping-interleaved.csv) · 3,000 × 480 frames · 810,000 events · peak DSP 281.6 µs · max gap 10,926.6 µs · min margin 19,713.9 µs · 0 / 0 / 0. Separate runs, no DAW deadline guarantee.

--wasapi-dense は32フレームごとにランプを途中で切り替え、続く16フレームでは毎回即時変更します。消音した30秒の全サンプルを独立計算と比較します。処理時間はイベント生成と出力コピーを含むパケット単位です。単一ブロック関数は従来どおり16件までです。

--wasapi-dense interrupts a ramp every 32 frames and applies immediate changes throughout the final 16 frames of each cycle. All samples of the muted 30-second run are checked against a closed form. Packet timing includes event generation and output copies. Single-block calls still accept at most 16 events.

--wasapi-dense interrumpe una rampa cada 32 cuadros y aplica cambios inmediatos en los 16 últimos. Compara todas las muestras de 30 segundos silenciados con un cálculo independiente. El tiempo por paquete incluye generar eventos y copiar la salida. Las llamadas de un solo bloque siguen limitadas a 16 eventos.

--wasapi-dense 每 32 帧中途改变一次渐变，最后 16 帧逐帧立即更新。静音运行 30 秒，将所有样本与独立计算比较。每包计时包括生成事件和复制输出。单块调用仍限 16 个事件。

### 64 frames · MMCSS Audio · Windows x64 · 48 kHz

[Host C99](../../../../../../examples/sdk/effects-host/ping_planes.c) · [WASAPI](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) · [Trace checker](../../../../../../examples/sdk/effects-host/check_packets.py)

| Path | WASAPI packets | DSP slices timed | Peak µs | Minimum estimated queue margin µs | Overruns / empty / late |
|---|---:|---:|---:|---:|---:|
| [C99 packet](../../../../../../examples/sdk/effects-host/ping-packet.csv) | 488 | — | 39.8 per packet | — | 0 / 0 / 0 |
| [Default shared](../../../../../../examples/sdk/effects-host/ping-64.csv) | 488 | 3900 | 22.4 per slice | 19889.2 | 0 / 0 / 0 |
| [Minimum requested](../../../../../../examples/sdk/effects-host/ping-64-min.csv) | 488 | 3900 | 39.8 per slice | 11952.1 | 0 / 0 / 0 |

480 frames → 7 × 64 + 32. Packet sizes observed were 240 and 480 frames. Both timing paths use ping_process_planar directly with the same timeline and independent PCM reference. The minimum mode requests the minimum reported by IAudioClient3 and fails explicitly if unavailable. In the trace, requested=0 selects legacy shared initialization. The queue capacities were 1440 and 1056 frames respectively. Margin estimates use nonempty padding at entry divided by sample rate minus service time. gap_ns measures elapsed time from previous release to the next buffer request, including scheduling and padding checks. The first gap starts at stream start. Timing records are stored in preallocated memory until stop. These are short muted trials.

[Planar C99 checks](../../../../../../examples/sdk/effects-host/ping_planes.c) · [WASAPI measurements](../../../../../../examples/sdk/effects-host/ping-layouts.csv) · Windows x64 · 48 kHz · CMake Release

| Run | Host layout | calls | frames | peak DSP µs | block overruns / empty queue / padding overruns |
|---|---|---:|---:|---:|---:|
| 1 | Planar | 480 | 240–1440 | 16553.7 | 1 / 3 / 0 |
| 2 | Interleaved | 485 | 240–960 | 3223.2 | 0 / 0 / 0 |
| 3 | Planar + MMCSS | 488 | 240–480 | 17.9 | 0 / 0 / 0 |
| 4 | Planar | 460 | 240–1440 | 7606.3 | 0 / 10 / 0 |
| 5 | Planar + MMCSS | 488 | 240–480 | 21.3 | 0 / 0 / 0 |

Both host layouts now require the rc.5 gain smoother and delay **planar** symbols. Relink the example and deploy the matching DLL. The earlier interleaved-only build is recorded below.

[Direct Clang build](../../../../../../examples/sdk/effects-host/ping-device.csv) · [CMake Release](../../../../../../examples/sdk/effects-host/ping-device-cmake.csv)

| 48 kHz | calls | frames per call | peak DSP µs | peak service µs | block overruns / empty queue / padding overruns |
|---|---:|---:|---:|---:|---:|
| Clang -O2 | 482 | 240–960 | 145.5 | 2003.9 | 0 / 0 / 0 |
| CMake Release | 488 | 240–480 | 552.7 | 556.8 | 0 / 0 / 0 |

DSP includes fixture input and output copies. Service spans GetBuffer through ReleaseBuffer. Compare DSP with frames / Hz and service with nonzero queued frames / Hz at entry. Empty queues are counted separately. Startup silence and stopped replay are outside these intervals. The Clang -O2 IR check follows direct calls from all four processing entry points across the example and rc.5 source, rejects unknown calls and tests allocation, wait and indirect-call negatives. This static check covers neither the loaded DLL at runtime nor OS scheduling.

<a id="embed"></a>
## C99 · [CMake](../../../../../../examples/sdk/effects-host/embed/CMakeLists.txt) · [Consumer](../../../../../../examples/sdk/effects-host/embed/main.c)

```cmake
find_package(PortableDSP CONFIG REQUIRED)
add_subdirectory(path/to/examples/sdk/effects-host ping-dsp)
target_link_libraries(my_audio_target PRIVATE OSTF::ping_insert)
```

```c
#include <ping_insert.h>
int32_t ping_set_bypass(ping_insert *s, int bypass);
int32_t ping_get_settings(const ping_insert *s, ping_settings *out);
int32_t ping_restore_stopped(ping_insert *s, ping_settings settings);
```

Wet [0,1] · bypass {0,1} · invalid values → PORTABLE_DSP_C_INVALID_ARGUMENT.
One owner. Store fields separately, never struct bytes. Deploy the matching rc.5 C ABI library.

```sh
cmake -S embed -B build-embed -DCMAKE_PREFIX_PATH=/path/to/installed/PortableDSP
cmake --build build-embed --config Release
ctest --test-dir build-embed -C Release --output-on-failure
./build/ping_wasapi.exe --wasapi-bypass > bypass.csv
python check_dense.py bypass.csv
```

[Windows x64 · WASAPI · MMCSS Audio · muted](../../../../../../examples/sdk/effects-host/ping-bypass.csv) · 48 kHz × 30 s · 3000 × 480 frames · 810000 Wet events · 5624 bypass transitions at 256-frame intervals · exact stereo PCM · peak 356.5 µs · minimum queue margin 19638.8 µs · 0 overruns / empty queues / late releases. Single run. No DAW guarantee.
