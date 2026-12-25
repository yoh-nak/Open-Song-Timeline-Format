# Stereo sample-peak limiter · Portable DSP 2026.12.20-rc.5 · C ABI 1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/effects-host/PEAK.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/effects-host/PEAK.md) [![Español](../../../../../images/nav/lang-es.svg)](PEAK.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/effects-host/PEAK.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/effects-host/PEAK.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="ja"></a>
## ステレオ出力のピーク制限

[左右独立の入力ゲイン](#pairs) · [左右ゲインの変化点](#trim-events)

先読み区間で入力音量が変化した場合は[トリム履歴](#trim-history)を渡せます。ホストが補間後の線形ゲインを1フレームにつき1個、古い順に用意します。処理音だけに適用し、原音と再開後の操作は維持します。区間より前のリリース状態は復元しません。 [リリースの再現](#replay)

再開時の無音を避けるには、[先読みの事前入力](#prime)で次の入力位置の直前から先読み分を古い順に渡します。最初に出るのは渡した区間の先頭です。現在のトリムを固定し、補間を進めずに履歴を作ります。区間より前のリリースや過去の操作は再現できません。

前の区間の音を切るには、境界で [peak_discard_history](#cut) を呼びます。トリム・バイパス・最終上限の補間を保ち、処理音と原音の遅延履歴を破棄します。先読み分は無音になり、急な切断でクリックが出ることがあります。先読みが指定したフレーム数を超えると変更せずに拒否します。

切り替え位置を指定するには[予約キュー](#schedule)に処理フレームの絶対位置を昇順で送ります。音声側は次の予約までの長さだけ処理します。過去の予約は適用せず PEAK_QUEUE_LATE を返します。[区間番号](#segments)を進めると、送受信を止めずに古い予約を取り消し、フレーム位置を戻せます。予約の切替だけでは先読み音声が残ります。

操作側で適用結果を取得するには [peak_queue_create_tracked](#results) で作成し、送信と同じスレッドで peak_queue_poll を呼びます。未処理の要求と未読の結果で64枠を共有します。IDが0なら結果待ち、0以外なら status で適用の成否を確認します。リセットで両方を破棄します。

別スレッドから設定を送るには [OSTF::peak_queue](#queue) をリンクします。送信側1つ、音声側1つで最大64件を送信順に保持します。満杯なら送信側が後で再試行します。受付と適用は別で、音声側が1回に1件、IDと適用結果を取得します。

再生中は [peak_apply_settings](#live-recall) で互換性のあるPKL1を適用できます。レート、本体の上限、リリース、先読み、バイパス機能の有無が一致する場合に限り、履歴を保ってトリム、バイパス、最終出力上限を変更します。最終上限の補間には変更前後とも上限が有効である必要があります。

リミッター設定を[PKL1形式](#settings)で保存できます。補間中は目標値を記録します。停止中に同じサンプルレートで別のインスタンスを作り、成功後に切り替えてください。先読み音声・補間位置・メーター履歴は復元しません。

表示スレッドに値を渡す場合は、任意のC11ライブラリ [OSTF::peak_display](#display) をリンクします。音声側は出力のある処理ごとに1回送信し、表示側は更新時に1回だけ読み取ります。未読のピークと最小ゲインは次の読み取りまで保持します。シーク後は新しい区間を開始します。

最終出力制限の[メーター](#output-meter)は既定で無効です。処理スレッドで有効にし、音声を返すたびに制限前後のピーク、最小ゲイン、制限フレーム数を取得します。バイパス混合後の値で、リミッター本体の減衰は含みません。表示側にはコピーを渡し、最小ゲインが0なら消音として扱います。

先読みの[末尾処理](#tail-events)でも上限を変更できます。位置は今回の出力バッファの先頭から数えます。全件を検査し、実際に返したフレームにだけ適用します。余った領域は drain で保持し、fill_tail で無音にします。無音埋めで補間は進みません。

ブロック内で上限を複数回変更するには、[イベント配列](#events)に出力位置を昇順で指定します。位置は先頭を0とし、同じ位置の重複は不可です。期間0なら即時設定、正なら有効な上限から補間します。配列に誤りがあれば音声と状態を保ったままブロック全体を拒否します。

上限を滑らかに変えるには、最初に上限を有効にし、[peak_ramp_output_limit](#ramp)で目標値と出力フレーム数を指定します。先読みの末尾でも補間は続き、途中の再指定は直前の値から始まります。リセット時は目標に移ります。下げる途中は目標を超え得るため、即時制限には peak_set_output_limit を使います。

バイパス中の原音も制限するには[最終出力制限](#guard)を有効にします。既定は無効です。処理スレッドで呼び出しの合間に線形振幅を0〜1で指定すると、次の出力から末尾まで左右同率で制限します。0は消音。リセット後も保持し、解除で元の動作に戻ります。急な変更で歪みやクリックが生じ得ます。

オン・オフで音の位置を変えたくないときは [peak_create_bypassable](#bypass) で作成します。ブロック間に peak_set_bypass で1を指定すると入力ゲイン適用前の原音へ、0で処理音へ移ります。原音も先読み分だけ遅らせ、出力側の64フレームで切り替えます。途中で反転できます。原音が混ざる間は設定上限を超えることがあります。バイパス中もリミッターは動作し、復帰時にリリースの履歴が続きます。

固定長の出力では、最後の入力を処理してから未使用部分だけを peak_fill_tail_lr（左右交互）または peak_fill_tail（左右別）に渡します。遅れた音を先に書き、余りを無音で埋めます。written は無音埋めを除いた回収数です。容量いっぱいなら次の出力でも回収を続けます。先読み48フレームは48 kHzで1 msです。最後の出力を返却した後、デバイスの再生待ちがなくなるまで待ってから停止します。

コンプレッサーなどの後段で、左右に同じゲインを掛けて各サンプルを上限以内に収めます。サンプル間のピークや後段の音量変更は対象外です。入力ゲインは0〜4倍で、変更時は次のフレームから64フレームかけて移行します。ブロックの途中で変更するにはその位置で分割します。

再生前に1ストリームにつき1個作り、同時に呼ばないでください。先読み0なら遅延はありません。先読みありでは peak_latency の値をホストに伝え、最終入力後も正の容量で取り出し、written が0になるまで出力に加えます。通常の peak_reset は停止中に行い、履歴を再現する場合は先頭から入力とゲイン変更を再処理します。停止中に破棄します。

<a id="en"></a>
## Stereo output protection

[Independent input gains](#pairs) · [Stereo gain events](#trim-events)

If input gain varied during the lookahead interval, supply [trim history](#trim-history). Provide one effective linear gain per stereo frame after interpolation, oldest first. Only the wet path uses it. Dry audio and live controls are preserved. Earlier release state is excluded. [Release replay](#replay)

To avoid startup silence, [prime the delay](#prime) with one lookahead of input immediately before the next input position, oldest first. Output starts with the oldest supplied pair. Trim stays fixed and ramps do not advance. Earlier release and control history are excluded.

For a hard cut call [peak_discard_history](#cut) at the boundary. It discards delayed wet and dry audio while preserving trim, bypass and cap transitions. Expect silence for the lookahead duration and a possible click. A delay over budget leaves state unchanged.

Use the [scheduled queue](#schedule) for strictly increasing absolute processing frames. Render only the returned span. Past requests report PEAK_QUEUE_LATE without changing settings. Advance the [segment](#segments) to cancel old requests and rewind the schedule while running. Changing the schedule alone retains delayed audio.

For controller feedback use [peak_queue_create_tracked](#results) and call peak_queue_poll on the submitting thread. Pending requests and unread results share 64 slots. ID zero means no result yet. Otherwise check status. Reset discards both.

Link [OSTF::peak_queue](#queue) to submit settings from another thread. One producer and one audio consumer share a 64-entry FIFO. Retry a full queue later on the producer. Acceptance and application are separate. The audio owner receives one ID and result per call.

Use [peak_apply_settings](#live-recall) between blocks to recall trim, bypass and final cap with history intact. Rate, prepared ceiling, release, lookahead and bypass capability must match. Cap ramps require the cap to be enabled before and after recall.

Save limiter settings as [PKL1](#settings). Ramps store their targets. While stopped, create a separate instance at the saved sample rate and switch only on success. Delayed audio, ramp position and meter history are excluded.

Link the optional C11 [OSTF::peak_display](#display) for a separate display thread. Publish once per nonempty output and poll once per display tick. Unread peaks and minimum gain accumulate until taken. Start a new segment after a seek.

The [output meter](#output-meter) defaults off. Enable and read it on the processing thread after each nonempty call. It measures peaks, minimum gain and limited frames at the final cap after bypass mixing. It excludes upstream limiter reduction. Hand a copy to the display and treat zero gain as mute.

Use [tail events](#tail-events) for delayed output. Offsets start at this buffer. All entries are validated and only returned frames receive changes. Drain preserves the suffix and fill_tail silences it. Padding never advances a ramp.

For multiple cap changes in one block, pass an [event array](#events) with strictly increasing zero-based output offsets. Zero duration sets the cap immediately. A ramp requires an active cap. Invalid lists leave audio and state intact.

For a gradual change, enable the cap first and pass the target and output frame count to [peak_ramp_output_limit](#ramp). Drain continues the ramp. Retarget from the last value. Reset jumps to the target. During a downward ramp peaks can exceed the target. Use peak_set_output_limit for an immediate bound.

Enable the [output guard](#guard) to include dry bypass. It defaults off. Set a linear amplitude from 0 to 1 between calls on the processing thread. Both channels share attenuation from the next output frame through drain. Zero mutes. Reset retains it and clear restores normal operation. Abrupt changes can click or distort.

Use [peak_create_bypassable](#bypass) to keep timing fixed. Between blocks call peak_set_bypass with 1 for untrimmed input or 0 for limited audio. Dry samples follow the same delay. The fade spans 64 output frames and can reverse mid-fade. Dry content can exceed the ceiling, including during fades. The limiter keeps processing so the release history continues on return.

For a fixed-size packet, process the last input first. Pass only the unused suffix to peak_fill_tail_lr (interleaved) or peak_fill_tail (planar). Both write pending audio then silence. written excludes padding. Continue on the next packet if the suffix filled completely. At 48 kHz, 48 frames add 1 ms. Let the endpoint consume the final packet before stopping.

Place after compression to limit sample peaks with a common gain across both channels. Inter-sample peaks and downstream changes are outside the ceiling. Set linear input trim from 0 to 4. Changes ramp over 64 frames starting on the next frame. Split the block at an automation boundary.

Prepare one instance per stream before playback and serialize calls. Zero lookahead adds no latency. Otherwise report peak_latency to the host. After the last input, append written frames from each positive-capacity drain until written is zero. Use peak_reset while stopped for a complete reset. Replay input and trim events from the beginning if history matters. Destroy while stopped.

<a id="es"></a>
## Control de picos estéreo

[Ganancias de entrada independientes](#pairs) · [Eventos de ganancia estéreo](#trim-events)

Si cambió la ganancia de entrada, proporcione el [historial de ganancia](#trim-history) en orden cronológico, un valor lineal interpolado por cuadro estéreo. Solo afecta a la señal procesada. Se conservan la señal directa y los controles actuales. Se excluye la relajación anterior al intervalo. [Reconstruir la relajación](#replay)

Para evitar el silencio inicial, [prepare el retardo](#prime) con las muestras previas a la próxima entrada, en orden cronológico y por la duración de la anticipación. Sale primero el par más antiguo. La ganancia de entrada se mantiene y las rampas no avanzan. Se excluyen la relajación y los controles anteriores.

Para un corte llame a [peak_discard_history](#cut) en el límite. Descarta el audio procesado y directo pendiente conservando las transiciones de ganancia, bypass y límite. Habrá silencio durante la anticipación y puede oírse un clic. Si se supera el presupuesto no cambia el estado.

Use la [cola programada](#schedule) con posiciones absolutas de procesamiento en orden estrictamente creciente. Procese solo el tramo devuelto. Las solicitudes vencidas devuelven PEAK_QUEUE_LATE sin cambiar ajustes. Avance el [segmento](#segments) para cancelar solicitudes antiguas y volver atrás sin detener la cola. Cambiar solo la programación conserva el audio pendiente.

Para confirmar la aplicación use [peak_queue_create_tracked](#results) y llame a peak_queue_poll desde el hilo emisor. Las peticiones pendientes y los resultados sin leer comparten 64 entradas. Si el identificador es cero aún no hay resultado. En otro caso consulte status. El reinicio descarta ambos.

Enlace [OSTF::peak_queue](#queue) para enviar ajustes desde otro hilo. Un productor y un consumidor de audio comparten una cola de 64 entradas en orden de llegada. Si está llena, el productor puede reintentar después. El hilo de audio obtiene el identificador y el resultado de una aplicación por llamada.

Use [peak_apply_settings](#live-recall) entre bloques para recuperar ganancia de entrada, bypass y límite final sin perder el historial. Deben coincidir frecuencia, umbral inicial, relajación, anticipación y capacidad de bypass. Para interpolar el límite debe estar activo antes y después.

Guarde los ajustes en [PKL1](#settings). Las rampas guardan sus objetivos. Con el audio detenido, cree otra instancia a la misma frecuencia y cambie solo si tiene éxito. Se excluyen el audio pendiente, la posición de las rampas y el historial del medidor.

Enlace [OSTF::peak_display](#display), opcional en C11, para un hilo de visualización separado. Publique una vez por salida no vacía y lea una vez por actualización. Los picos y la ganancia mínima se conservan hasta la lectura. Inicie otro segmento tras cambiar la posición.

El [medidor de salida](#output-meter) está desactivado inicialmente. Actívelo y léalo en el hilo de audio tras cada llamada con salida. Mide picos, ganancia mínima y cuadros atenuados en el límite final tras la mezcla de bypass. Excluye la reducción previa. Envíe una copia a la pantalla y trate la ganancia cero como silencio.

Use [eventos de cola](#tail-events) en la salida retardada. Las posiciones se cuentan desde el inicio del búfer actual. Se valida toda la lista y solo se aplican cambios a los cuadros devueltos. Drain conserva el resto y fill_tail lo silencia sin avanzar la rampa.

Para varios cambios por bloque, pase una [lista de eventos](#events) con posiciones de salida desde cero en orden estrictamente creciente. La duración cero fija el límite de inmediato. Una rampa requiere un límite activo. Una lista inválida conserva el audio y el estado.

Active el límite y pase el objetivo y la duración en cuadros de salida a [peak_ramp_output_limit](#ramp). La transición continúa en la cola. Un nuevo cambio parte del último valor y el reinicio aplica el objetivo. Al bajar, los picos pueden superar el objetivo. Para limitar de inmediato use peak_set_output_limit.

Active el [límite de salida](#guard) para incluir la señal directa. Está desactivado inicialmente. Entre llamadas del hilo de audio, indique una amplitud lineal de 0 a 1. Ambos canales se atenúan por igual desde la siguiente muestra hasta la cola. Cero silencia. El reinicio conserva el límite y puede desactivarlo con clear. Los cambios bruscos pueden causar clics o distorsión.

Use [peak_create_bypassable](#bypass) para mantener la latencia. Entre bloques llame a peak_set_bypass con 1 para la entrada sin ganancia o 0 para la señal limitada. La entrada conserva el mismo retardo. La transición de 64 tramas de salida puede invertirse. La señal directa puede superar el techo incluso durante la transición. El limitador mantiene el historial de recuperación.

Para paquetes de tamaño fijo, procese la última entrada y pase solo el espacio restante a peak_fill_tail_lr (intercalado) o peak_fill_tail (planar). Escriben el audio pendiente y rellenan el resto con silencio. written excluye el relleno. Si se llena toda la capacidad, continúe en el paquete siguiente. A 48 kHz, 48 tramas añaden 1 ms. Antes de detener el dispositivo, deje que consuma el último paquete.

Después del compresor, aplique una ganancia común a ambos canales para limitar los picos de muestra. El límite no cubre picos entre muestras ni cambios posteriores. La ganancia de entrada de 0 a 4 cambia durante 64 tramas desde la siguiente. Divida el bloque en el punto de automatización.

Prepare una instancia por flujo antes de reproducir y serialice las llamadas. Sin anticipación no hay latencia. Si la usa, comunique peak_latency al anfitrión. Tras la última entrada, extraiga con capacidad positiva y añada las tramas indicadas hasta que written sea cero. Para un reinicio completo use peak_reset en reposo. Para reproducir el historial procese desde el inicio con los cambios de ganancia. Destruya en reposo.

<a id="zh"></a>
## 立体声输出峰值限制

[左右独立输入增益](#pairs) · [立体声增益事件](#trim-events)

前瞻区间内的输入增益发生变化时，可传入[增益历史](#trim-history)。按时间顺序为每个立体声帧提供一个插值后的线性增益。仅作用于处理声，保留原声和当前控制状态。不恢复该区间之前的释放状态。 [重建释放状态](#replay)

要避免恢复时的静音，可[预填延迟](#prime)，按时间顺序传入下一输入位置之前一个前瞻长度的音频。首先输出最早的样本对。保持当前输入增益，不推进插值。无法恢复更早的释放和控制历史。

在区段边界调用 [peak_discard_history](#cut) 可丢弃原声及处理后的延迟音频，保留增益、旁通和最终上限的过渡。前瞻时长内输出静音，突然切断可能产生咔嗒声。若前瞻超过指定帧数则保持原状态。

通过[定时队列](#schedule)按严格递增的绝对处理帧提交。仅处理返回的帧数。过期请求返回 PEAK_QUEUE_LATE，不更改设置。递增[区段编号](#segments)可在运行中取消旧预约并回退帧位置。仅切换预约时会保留延迟音频。

使用 [peak_queue_create_tracked](#results) 后，在提交线程调用 peak_queue_poll 获取应用结果。待处理请求和未读结果共享 64 个位置。编号为零表示暂无结果，否则查看 status。重置会清除两者。

链接 [OSTF::peak_queue](#queue) 可从另一线程发送设置。单个发送线程和单个音频线程共享容量为 64 的先进先出队列。队满时由发送端稍后重试。入队与应用分开，音频端每次处理一条并获取编号和结果。

播放时可在块间使用 [peak_apply_settings](#live-recall) 恢复输入增益、旁通和最终上限，保留处理历史。采样率、初始上限、释放时间、前瞻和旁通能力必须一致。上限插值要求切换前后均已启用上限。

用 [PKL1](#settings) 保存限制器设置。插值期间保存目标值。停止处理后，以相同采样率创建新实例，成功后再切换。不恢复延迟音频、插值位置或仪表历史。

可选 C11 库 [OSTF::peak_display](#display) 用于独立显示线程。每次有输出时发布一次，每次刷新时读取一次。读取前保留峰值和最小增益。跳转后开始新区段。

[输出表](#output-meter)默认关闭。在处理线程上启用，每次有输出后读取。它测量旁通混合后最终限制前后的峰值、最小增益及衰减帧数，不计上游限制器的衰减。将副本交给显示线程，零增益按静音处理。

可在[尾音处理](#tail-events)中更改上限。偏移从当前输出缓冲区起点计算。先验证整个列表，仅对实际返回的帧应用事件。drain 保留剩余部分，fill_tail 将其填零，补零不推进插值。

在一个块内多次更改上限时，传入[事件数组](#events)。输出偏移从零开始，严格递增。时长为零表示立即设置，插值需要已有上限。列表无效时，音频与状态均保持不变。

先启用上限，再用 [peak_ramp_output_limit](#ramp) 指定目标和输出帧数。尾音继续插值，中途修改从上一帧的值开始。重置直接采用目标值。降低期间峰值可能高于目标，需要立即限制时请用 peak_set_output_limit。

启用[最终输出限制](#guard)也可限制旁通原声。默认关闭。在处理线程的两次调用之间设置 0 到 1 的线性振幅，从下一输出帧到尾音，左右声道按相同比例衰减。0 表示静音。重置保留限制，清除后恢复原有行为。突变可能产生咔嗒声或失真。

使用 [peak_create_bypassable](#bypass) 保持延迟不变。块间调用 peak_set_bypass，1 切换至输入增益前的原声，0 返回限幅输出。原声同样延迟，切换持续 64 个输出帧，可中途反向。混入原声时可能超过设定上限，包括过渡期间。旁通时限幅器持续工作，恢复时保留释放历史。

固定长度输出时，先处理最后一段输入，再将剩余区域交给 peak_fill_tail_lr（交错）或 peak_fill_tail（分平面）。先写入延迟的音频，再用静音补齐。written 不含补零帧。如果写满，请在下一包继续取出。48 kHz 下前瞻 48 帧增加 1 ms 延迟。停止设备前等最后一包播放完毕。

在压缩器后对左右声道施加相同增益，限制采样峰值。限制范围不包括采样间峰值或后续增益变化。输入增益为 0 至 4 倍，调整后从下一帧起用 64 帧过渡。在自动化事件处拆分音频块。

播放前为每条流创建一个实例，按顺序调用。零前瞻不增加延迟。启用前瞻时向宿主报告 peak_latency。输入结束后用正容量反复取出并追加 written 帧，直到 written 为零。完整重置时请在停止状态调用 peak_reset。需要恢复历史时，从头重放输入和增益事件。停止后销毁实例。

## [C99 header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [Source](../../../../../../examples/sdk/effects-host/peak_insert.c) · [Consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

```cmake
find_package(PortableDSP CONFIG REQUIRED)
add_subdirectory(path/to/examples/sdk/effects-host effects EXCLUDE_FROM_ALL)
target_link_libraries(my_audio_target PRIVATE OSTF::peak_insert)
```

```c
#include <peak_insert.h>
// Setup off audio, 48 kHz, 512 frames, -1 dBFS, 2400 release frames,
// 48 frames of lookahead, 64 KiB history budget, unity input trim.
peak_insert *fx = NULL;
int32_t rc = peak_create(48000, 512, -1, 2400, 48, 65536, 1.f, &fx);
if (rc) return rc;
size_t latency;
rc = peak_latency(fx, &latency);
// On each audio block after successful preparation
if (!rc) rc = peak_process_lr(fx, stereo, n, 2*n);
// Drain after the last input as shown in embed/peak.c before destruction.
```

| Call | Contract |
|---|---|
| peak_create | Maximum 1–65536 frames, ceiling −120…0 dBFS, release and lookahead 0–16777216 frames. History budget in bytes applies to positive lookahead only. Scratch 2 × maximum floats plus ABI storage. |
| peak_latency | Returns delay in frames through the output pointer. Compensate once. |
| peak_set_trim | Between calls. Repeating the target keeps the ramp. Reversals start at the current gain. |
| peak_process / peak_process_lr | In-place Float32, disjoint L/R planes or exact LRLR count. Empty calls do not advance state. |
| peak_drain / peak_drain_lr | Capacity up to maximum, written counter separate from audio. Leave samples beyond written untouched. |
| peak_reset / peak_destroy | Reset clears delayed data and gain history and applies trim immediately. Destroy returns void. |

Status functions return PORTABLE_DSP_C_OK on success. Invalid routing or parameters return INVALID_ARGUMENT. Nonfinite input or trim overflow returns NUMERIC_ERROR. Failed processing preserves output, ramp and limiter state. Creation errors leave a null output handle. Use the matching rc.5 library.

### Fixed-size output · [C99](../../../../../../examples/sdk/effects-host/peak_insert.h)

```c
int32_t peak_fill_tail(peak_insert *s, float *left, float *right,
                       size_t capacity, size_t *written);
int32_t peak_fill_tail_lr(peak_insert *s, float *lr, size_t capacity,
                          size_t samples, size_t *written);

// After processing n valid frames in the final host packet (n <= capacity).
// Keep the counter separate from the PCM buffer.
size_t written = 0;
size_t room = capacity - n;
rc = peak_fill_tail_lr(fx, stereo + 2*n, room, 2*room, &written);
```

Use a capacity at most the prepared maximum. On error the destination and written remain unchanged. A zero-capacity call does not indicate exhaustion. After a nonempty drain reset before accepting new input. Use the original drain calls if the unused suffix must stay untouched.

### [Measured impulse response](../../../../../../examples/sdk/effects-host/embed/peak.c) · 3 frames lookahead · 0 dBFS · release 0

| Stereo L/R | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Input | −1 / 2 | — | — | — |
| Output | 0 / 0 | 0 / 0 | 0 / 0 | −0.5 / 1 |
| Call | process | drain | drain | drain |

### [Muted WASAPI](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) · [Timing CSV](../../../../../../examples/sdk/effects-host/peak.csv)

Windows x64, LLVM-MinGW Clang 23.1.6. Offline C99 at 44.1/48 kHz verified both layouts, split ramps, release, latency, mixed-layout drain, reset and rejection. One 48 kHz MMCSS Audio run chained the [compressor](DUCK.md) and limiter. 30 s, 3000 × 480 frames, 810000 compressor events, trim alternating 2× and 4× every 256 frames, zero lookahead and release, ceiling 0 dBFS. Exact stereo PCM, peak combined processing with copies 338.1 µs, minimum queue margin 19657.3 µs, zero observed overruns, empty queues or late releases. This run used zero lookahead. No DAW deadline guarantee.

```sh
cmake -S embed -B build-embed -DCMAKE_PREFIX_PATH=/path/to/installed/PortableDSP
cmake --build build-embed --config Release
ctest --test-dir build-embed -C Release --output-on-failure
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH=/path/to/installed/PortableDSP
cmake --build build
ctest --test-dir build --output-on-failure
./build/ping_wasapi.exe --wasapi-peak > run.csv
python check_dense.py run.csv
python audit_insert.py /path/to/rc5/source
```

### [48-frame lookahead trace](../../../../../../examples/sdk/effects-host/peak-tail.csv) · [Host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)

Windows x64, LLVM-MinGW Clang 23.1.6, muted WASAPI MMCSS Audio, 48 kHz, 30 s. Compressor plus linked sample-peak limiter, 0 dBFS ceiling, release 0, 809963 compressor events. The precomputed reference scans both channels from each input through the next 48 frames. Exact PCM including the last nonzero stereo frame (1, −0.25). The endpoint queue emptied after submission before Stop.

| Output region | Frames |
|---|---:|
| Initial latency | 48 |
| Aligned program including recovered tail | 1439935 |
| Host silence padding | 17 |
| Total | 1440000 |

Final 480-frame packet = 415 input frames processed + 48 delayed frames recovered + 17 padding frames. Across 3000 packets the peak combined processing time was 255.4 µs, minimum queue margin 19739.9 µs, no observed overruns, empty queues during processing or late releases. The final queue wait is outside DSP timing. This single run does not certify other lookahead lengths or DAW deadlines.

```sh
./build/ping_wasapi.exe --wasapi-peak-tail > tail.csv
python check_dense.py --peak-tail tail.csv
```

<a id="bypass"></a>
### [Latency-matched bypass](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 tests](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_create_bypassable(unsigned hz, size_t maximum, double ceiling_db,
                               size_t release_frames, size_t lookahead, size_t history_bytes,
                               float trim, peak_insert **out);
int32_t peak_set_bypass(peak_insert *s, int bypass);

// Off audio, initially limited. 48 frames = 1 ms at 48 kHz.
peak_insert *stage = NULL;
int32_t rc = peak_create_bypassable(48000, 512, -1, 2400, 48, 65536, 1.f, &stage);
// Processing owner, split at the desired output frame.
if (!rc) rc = peak_set_bypass(stage, 1);
```

Reserve 8 additional history bytes per lookahead frame for the dry stereo ring (384 bytes for 48 frames). The history budget includes both paths. The original peak_create allocates no dry ring and rejects peak_set_bypass. Invalid targets outside {0,1} return INVALID_ARGUMENT. Repeating a target keeps the current transition. Both paths run during bypass. Return to fully limited output before relying on the sample ceiling. peak_reset clears both histories and snaps to the selected endpoint. For replay from the default state select 0 before reset. Both drain layouts advance the fade only for actual delayed frames, excluding zero padding.

| [Measured final impulse](../../../../../../examples/sdk/effects-host/embed/peak.c) · lookahead 3, trim 0, fully dry | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Input L/R | 2 / −1 | 3 / −2 | 4 / −3 | 5 / −4 |
| Output L/R | 0 / 0 | 0 / 0 | 0 / 0 | 2 / −1 |

The remaining three delayed pairs emerged in order through planar drain and interleaved tail fill. Offline 44.1/48 kHz tests also cover a reversal after 17 frames, rejected input, release continuity and reset.

[Muted WASAPI trace](../../../../../../examples/sdk/effects-host/peak-bypass.csv) · Windows x64, 48 kHz MMCSS Audio, 30 s, 48-frame lookahead, 0 dBFS ceiling, release 0. The host toggled bypass at frame 0 and every 256 input frames thereafter (5625 changes). It also applied trim automation and 809963 compressor events. Exact stereo PCM against a forward-window reference with delay-aligned dry input. 3000 packets, peak processing 194.6 µs, minimum queue margin 19802.8 µs. No observed overruns, empty queues or late releases. Single run, no DAW guarantee.

```sh
./build/ping_wasapi.exe --wasapi-peak-bypass > bypass.csv
python check_dense.py --peak-tail bypass.csv
```

<a id="guard"></a>
### Final sample cap · [C99 example](../../../../../../examples/sdk/effects-host/embed/peak.c) · [Measured packets](../../../../../../examples/sdk/effects-host/peak-guard.csv)

```c
int32_t peak_set_output_limit(peak_insert *s, float limit);
int32_t peak_clear_output_limit(peak_insert *s);
```

These optional example functions leave the rc.5 ABI and the prepared limiter ceiling in dBFS unchanged. Split a block at the desired **output** frame. Set the cap before processing that frame, even during drain. A null instance or a nonfinite or out-of-range cap returns PORTABLE_DSP_C_INVALID_ARGUMENT without changing state. Success returns PORTABLE_DSP_C_OK. Clear disables only this stage. No extra delay, lookahead, smoothing or true-peak detection.

| Delayed dry L/R | Linear cap | Output L/R |
|---|---|---|
| 2 / −1 | 0.5 | 0.5 / −0.25 |
| 1 / −4 | 0.25 | 0.0625 / −0.25 |
| 2 / −1 | 0 | 0 / 0 |

Windows x64, offline 44.1/48 kHz including seek replay. Muted WASAPI 48 kHz, 30 s, 48 frames of lookahead. The host set 0.25 and 0.5 alternately every 128 frames (11250 writes), switched bypass every 256 frames and applied 809963 compressor events. All 1440000 stereo frames matched the independent reference including drain and padding. 3000 packets of 480 frames, maximum DSP time 256.3 µs, minimum queue margin 19740.2 µs. No observed overruns, empty queues or late releases. One run, no DAW guarantee.

```sh
./build/ping_wasapi.exe --wasapi-peak-guard > guard.csv
python check_dense.py --peak-tail guard.csv
```

<a id="ramp"></a>
### Output cap automation · [C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c) · [WASAPI trace](../../../../../../examples/sdk/effects-host/peak-ramp.csv)

```c
int32_t peak_ramp_output_limit(peak_insert *s, float target, uint32_t frames);
```

For a host fader, call `peak_set_output_limit(s, 1.f)` once, then
`peak_ramp_output_limit(s, .5f, 128)` at the start of the change.
Check both results for PORTABLE_DSP_C_OK. Only issue a ramp on an event.
Each call starts a new linear interpolation from the current cap, including
when repeating the same target. Use the processing owner between calls.
Null handle, disabled cap, target outside finite [0,1] or zero duration
returns PORTABLE_DSP_C_INVALID_ARGUMENT without affecting a pending ramp.

The first output advances by one step. Only successful output frames count,
including lookahead silence and actual drain frames. Empty calls and tail
padding do not count. Immediate set and clear cancel interpolation.
This changes the sample ceiling, with no extra delay. It does not smooth
the signal itself or guarantee distortion-free audio.

| [Measured L output](../../../../../../examples/sdk/effects-host/embed/peak.c) with L input 1 | First | Second | Third |
|---|---:|---:|---:|
| 1 → 0 over 8 frames, interrupted after 3 | 0.875 | 0.75 | 0.625 |
| 0.625 → 1 over 3 frames | 0.75 | 0.875 | 1 (drain) |

Offline 44.1/48 kHz including split blocks and seek replay. Windows x64,
muted WASAPI 48 kHz, 48-frame lookahead, 30 s. One initial cap followed by
11249 ramps of 128 frames between 0.25 and 0.5, concurrent with 5625 bypass
switches. All 1440000 stereo frames matched the independent reference.
3000 packets of 480 frames, maximum DSP time 363.1 µs, minimum queue
margin 19633.0 µs. No overruns, empty queues or late releases observed
in this run. No DAW guarantee.

```sh
./build/ping_wasapi.exe --wasapi-peak-ramp > ramp.csv
python check_dense.py --peak-tail ramp.csv
```

<a id="events"></a>
### Block automation · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [Independent C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_process_events(peak_insert *s, float *left, float *right, size_t n,
                            const peak_limit_event *events, size_t count);
int32_t peak_process_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                               const peak_limit_event *events, size_t count);

/* 16 stereo frames. The last ramp continues through three delayed frames. */
int32_t render16(peak_insert *s, float *lr) {
    const peak_limit_event caps[]={{0,.75f,0},{3,.125f,7},{5,.5f,4},{15,0,4}};
    return peak_process_events_lr(s,lr,16,32,caps,4);
}
```

Pass an immutable array separate from audio on the processing thread.
The array is borrowed only for this call. Each entry holds an output frame
offset in [0,n), a finite linear target in [0,1] and a duration in frames.
The first ramp step applies at its offset. A later event can interrupt it.
A zero-duration event can enable the cap before a ramp in the same block.
Coalesce duplicate offsets before submission. Use NULL and count 0 for
the original behavior. To disable the cap, call peak_clear_output_limit
between blocks. For new events during drain, use the [tail functions](#tail-events).

Success returns PORTABLE_DSP_C_OK. Invalid lists return
PORTABLE_DSP_C_INVALID_ARGUMENT before any audio processing. The original
layout, size and numeric checks still apply. One limiter call processes
the block. Only the final cap is split, without sorting or allocation.

| Output offset | 0 | 3 | 5 | 15 | 16–18 |
|---|---|---|---|---|---|
| Action | Set 0.75 | Ramp toward 0.125 | Retarget 0.5 | Fade to 0 | Drain |

At 44.1/48 kHz the planar test matched manual interleaved splits through
drain. The host also checks variable blocks and seek replay.
[Muted WASAPI](../../../../../../examples/sdk/effects-host/peak-events.csv) on Windows x64 at 48 kHz with 48 frames
of lookahead and 11250 cap events including 11249 ramps. All 1440000
stereo frames matched the independent reference through drain and padding.
In 30 s across 3000 packets, maximum DSP time was 207.4 µs and minimum
queue margin was 19788.6 µs. No overruns, empty queues or late releases
observed in this run. DAW use remains unverified.

```sh
./build/ping_wasapi.exe --wasapi-peak-events > events.csv
python check_dense.py --peak-tail events.csv
```

<a id="tail-events"></a>
### Delayed output events · [C99 tests](../../../../../../examples/sdk/effects-host/embed/peak.c) · [Host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)

```c
int32_t peak_drain_events(peak_insert *s, float *left, float *right, size_t capacity, size_t *written,
                          const peak_limit_event *events, size_t count);
int32_t peak_drain_events_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written,
                             const peak_limit_event *events, size_t count);
int32_t peak_fill_tail_events(peak_insert *s, float *left, float *right, size_t capacity, size_t *written,
                              const peak_limit_event *events, size_t count);
int32_t peak_fill_tail_events_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written,
                                 const peak_limit_event *events, size_t count);

/* End of stream, five available stereo frames, three pending. */
int32_t finish5(peak_insert *s, float *lr, size_t *written) {
    const peak_limit_event caps[]={{0,.75f,0},{1,.25f,2},{3,1.f,0}};
    return peak_fill_tail_events_lr(s,lr,5,10,written,caps,3);
}
```

Call on the processing owner after the last input. Use [block event rules](#events)
with capacity as the offset bound. Rebase each list to its own output buffer.
Keep written separate from both audio and events. Interleaved samples must equal
twice the capacity. Invalid lists, including errors in padding, return
PORTABLE_DSP_C_INVALID_ARGUMENT before consuming history or changing output
or written. Success returns PORTABLE_DSP_C_OK. Only offsets below the returned
frame count apply. Later events are discarded. Use NULL and count 0 to match
the original calls. Reset before processing new input after a nonempty drain.

| [Measured stereo output](../../../../../../examples/sdk/effects-host/embed/peak.c) with delayed dry input (2, −1) | 0 | 1 | 2 | 3–4 |
|---|---|---|---|---|
| Drain | .75 / −.375 | .5 / −.25 | .25 / −.125 | unchanged |
| Fill | .75 / −.375 | .5 / −.25 | .25 / −.125 | 0 / 0 |

Both layouts passed at 44.1 and 48 kHz offline. The event at offset 3 did
not change the retained cap after reset. The [muted WASAPI run](../../../../../../examples/sdk/effects-host/peak-tail-events.csv)
on Windows x64 at 48 kHz used 48 delayed frames with events at 0, 16 and 47,
then 17 padding frames with an ignored event at 48. All 1440000 stereo frames
matched the independent reference. Over 30 s and 3000 packets the maximum DSP
time was 376.1 µs and minimum queue margin was 19620.3 µs. No overruns, empty
queues or late releases observed in this run. DAW behavior remains unverified.

```sh
./build/ping_wasapi.exe --wasapi-peak-tail-events > tail-events.csv
python check_dense.py --peak-tail tail-events.csv
```

<a id="output-meter"></a>
### Final cap meter · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_enable_output_meter(peak_insert *s, int enabled);
int32_t peak_read_output_meter(const peak_insert *s, peak_output_meter *out);

/* Enable once with peak_enable_output_meter(s, 1) before the first block. */
int32_t render_metered(peak_insert *s, float *lr, size_t n, peak_output_meter *out) {
    if (!n || !out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc=peak_process_lr(s,lr,n,2*n);
    return rc ? rc : peak_read_output_meter(s,out);
}
```

Use one processing owner. Do not read this instance concurrently from a UI.
Transfer copies through the host's thread-safe channel. Enable accepts 0 or 1.
Both functions return PORTABLE_DSP_C_OK on success. Invalid pointers, other
enable values and reading while disabled return PORTABLE_DSP_C_INVALID_ARGUMENT
without modifying the snapshot or destination.

One snapshot spans all event slices of the last successful nonempty call.
It includes lookahead silence and excludes padding. After drain, read only
when written is positive. Failed and empty calls preserve the previous result.
Reads are repeatable. Reset or changing the enable flag clears all fields
and restores min_gain to 1. With the cap off, both peaks match and gain is 1.

| [Measured C99 case](../../../../../../examples/sdk/effects-host/embed/peak.c) | frames | limited_frames | before_peak | after_peak | min_gain |
|---|---:|---:|---:|---:|---:|
| Interleaved block with two events | 6 | 1 | 4 | 2 | 0.125 |
| Planar drain into six slots | 3 | 2 | 2 | 0.25 | 0.125 |

Peaks are the maximum absolute sample over both channels, in linear units.
Each attenuated stereo frame counts once. The maxima can occur at different
times. For the largest gain reduction in dB use `-20 * log10(min_gain)`
on the display side, about 18.06 dB for both rows. Handle zero separately
as mute. This measures only the final cap after the bypass blend.

Offline 44.1/48 kHz tests compare audio byte for byte with metering off.
[Muted WASAPI timing](../../../../../../examples/sdk/effects-host/peak-meter.csv) on Windows x64 at 48 kHz, 30 s,
3000 packets, 48-frame lookahead. The host checked the aggregate peaks,
minimum gain and limited frame count against a separate forward scan.
All 1440000 stereo frames matched, including 17 padding frames excluded
from the meter. Maximum DSP time 742.8 µs, minimum queue margin 19251.4 µs.
No overruns, empty queues or late releases observed. No DAW or UI thread test.

```sh
./build/ping_wasapi.exe --wasapi-peak-meter > meter.csv
python check_dense.py --peak-tail meter.csv
```

<a id="display"></a>
### Final cap display · [C header](../../../../../../examples/sdk/effects-host/peak_display.h) · [C consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

Link `OSTF::peak_display` for the optional C11 implementation. It links
`OSTF::peak_insert` transitively. The existing C99 insert can still run alone.
The display thread never reads the DSP instance. Use one producer and one
consumer per bridge.

```c
#include <peak_display.h>
int32_t peak_display_create(peak_display **out);
void peak_display_reset(peak_display *d);
void peak_display_destroy(peak_display *d);
void peak_display_begin_segment(peak_display *d);
int32_t peak_display_publish(peak_display *d, const peak_output_meter *reading);
int peak_display_take(peak_display *d, peak_window *out);

/* Processing thread after a successful call returning actual frames. */
int32_t publish_cap(peak_insert *s, peak_display *d) {
    peak_output_meter m;
    int32_t rc=peak_read_output_meter(s,&m);
    return rc ? rc : peak_display_publish(d,&m);
}
```

Create off audio and enable the [meter](#output-meter). Creation returns
PORTABLE_DSP_C_OK, INVALID_ARGUMENT for a null destination, OUT_OF_MEMORY
on allocation failure or INTERNAL_ERROR if the atomic state is not lock-free.
Publish only fresh readings, including drain when written is positive.
Publication returns PORTABLE_DSP_C_OK or PORTABLE_DSP_C_INVALID_ARGUMENT for
null pointers, invalid counts, gain or peaks. Invalid readings leave the
pending window intact. The producer exchanges ownership of one of two
preallocated slots and never retries or waits for the consumer.

Call take once per refresh. A zero result leaves the destination untouched
when empty, busy or invalid. A result of 1 transfers a copy. Between reads,
blocks, frames and limited_frames sum, both peaks take their maxima and
min_gain takes its minimum. These are interval summaries, with no waveform
history. The display cannot reconstruct individual blocks.

| [C test](../../../../../../examples/sdk/effects-host/embed/peak.c) | Frames | Limited | Before | After | Minimum gain |
|---|---:|---:|---:|---:|---:|
| First block | 2 | 1 | 1 | 0.25 | 0.25 |
| Second block | 1 | 0 | 0.5 | 0.5 | 1 |
| Single display read | 3 | 1 | 1 | 0.5 | 0.25 |

After a successful seek, call begin_segment on the producer before new audio.
It discards unread data and increments segment. Clear old indicators on a
segment change even if new data arrived before the next tick. A zero-block
marker clears the display. A copy already taken belongs to the old segment.
Reset the bridge or destroy it only after both owners stop.

Windows x64, LLVM-MinGW Clang 23.1.6. The [two-thread stress test](../../../../../../examples/sdk/effects-host/display_stress.cpp)
checked one million publications with segment changes. In the [muted WASAPI
run](../../../../../../examples/sdk/effects-host/peak-display.csv) at 48 kHz with 48 frames of lookahead, the [reader](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)
requested 33 ms sleeps with one 250 ms pause. All 619 windows matched
8251 source readings over 1439983 frames, excluding 17 padding frames.
The longest window held 69 readings. All 1440000 stereo frames matched the
reference. Across 3000 packets in 30 s, maximum DSP time including publication
was 286.9 µs and minimum queue margin was 19708.7 µs. No observed overruns,
empty queues or late releases. The CSV stores packet timings. The executable
checks windows after stopping and prints counts to stderr. Counts depend on
scheduling. No graphical UI or DAW was tested.

```sh
./build/ping_wasapi.exe --wasapi-peak-display > display.csv
python check_dense.py --peak-tail display.csv
```

<a id="settings"></a>
### PKL1 parameter recall · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_save_settings(const peak_insert *s, uint8_t *data, size_t bytes);
int32_t peak_create_from_settings(unsigned hz, size_t maximum, size_t history_bytes,
                                  const uint8_t *data, size_t bytes, peak_insert **out);

/* Stopped owner. Keep the old instance on any failure. */
int32_t recall(peak_insert **active, unsigned hz, const uint8_t *data, size_t bytes) {
    if (!active) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    peak_insert *next=NULL;
    int32_t rc=peak_create_from_settings(hz,512,65536,data,bytes,&next);
    if (rc) return rc;
    peak_destroy(*active);
    *active=next;
    return PORTABLE_DSP_C_OK;
}
```

Between calls on the processing owner, pass a caller-owned
`uint8_t data[PEAK_SETTINGS_BYTES]` and `sizeof data` to peak_save_settings.
Copy to storage off audio after success. Recall creates a new stereo insert
using the host's maximum block size and history budget. Use a separate out
slot, which is set to NULL on failure. Both calls return PORTABLE_DSP_C_OK
on success. Null arguments, wrong size, invalid fields, rate mismatch or
checksum failure return PORTABLE_DSP_C_INVALID_ARGUMENT. Creation also
propagates the original prepare errors including PORTABLE_DSP_C_RESOURCE_LIMIT.
Re-enable metering if needed and start a new display segment after switching.

| Little-endian byte offset | Field |
|---|---|
| 0, 4 | ASCII PKL1, sample rate in Hz (u32) |
| 8 | Prepared ceiling in dBFS (binary64) |
| 16, 24 | Release and lookahead in frames (u64 each) |
| 32 | u32 flags, bit 0 bypass capable, bit 1 bypass selected (requires bit 0), bit 2 cap enabled, remaining bits zero |
| 36, 40 | Linear trim target [0,4] and cap target [0,1] (binary32 each), zero bits for disabled cap |
| 44 | CRC-32/ISO-HDLC of bytes 0–43 for accidental corruption |

PKL1 is local to this example. It preserves parameter targets and starts with
empty histories. Replay from a known reset point to reproduce ongoing audio.
Existing rc.5 C ABI 1 callers need no migration.

| [Restored bypass test](../../../../../../examples/sdk/effects-host/embed/peak.c) | Frames 0–2 | Frame 3 | Frame 4 |
|---|---|---|---|
| L/R output, 3 frames ahead, cap 0.25 | 0 / 0 | 0.25 / −0.125 | 0.0625 / −0.03125 |

At 44.1/48 kHz offline, wet output and drain matched a fresh insert byte
for byte. Tests flip one bit in each of the 48 bytes separately. A 48 kHz
fixture from Python struct and zlib also checks invalid flags, cap and trim
with valid checksums. The [muted WASAPI run](../../../../../../examples/sdk/effects-host/peak-save.csv) on Windows x64
at 48 kHz saved once per packet, 3000 times in 30 s. All 1440000 stereo
frames matched. Maximum DSP time including save was 293.4 µs and minimum
queue margin was 19698.7 µs. No overruns, empty queues or late releases
observed. After stop the [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) recreated the final settings,
checked byte identity and verified the first delayed output. No DAW test.

```sh
./build/ping_wasapi.exe --wasapi-peak-save > save.csv
python check_dense.py --peak-tail save.csv
```

<a id="live-recall"></a>
### Live PKL1 recall · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_apply_settings(peak_insert *s, const uint8_t *data, size_t bytes,
                            uint32_t cap_frames);
```

For A/B comparison prepare two [PKL1 records](#settings) off audio. On the
processing owner, call `peak_apply_settings(s, preset, PEAK_SETTINGS_BYTES, 128)`
once at the switch boundary before the next block. Keep the bytes immutable
during the call. Check the return value before updating the displayed selection.
No allocation, reset, device operation or change to latency is required.

| Control | Transition after successful recall |
|---|---|
| Input trim | Changed target reached in 64 input frames |
| Bypass | Continue or reverse the 64-output-frame fade from its current mix |
| Final cap, zero duration | Set or disable before the next output frame |
| Final cap, positive duration | Restart interpolation from the current cap over cap_frames output frames |

A downward ramp can exceed the target during transition. Use zero duration
for an immediate bound. Enabling or disabling the cap requires zero duration.
Repeated positive-duration recalls restart interpolation. Submit once per change.

PORTABLE_DSP_C_OK preserves the dry delay, release history, last meter reading
and transport position. PORTABLE_DSP_C_INVALID_ARGUMENT leaves all settings
and history intact. It covers null arguments, malformed records, invalid
ramp requests and mismatches in sample rate, prepared ceiling, release frames,
lookahead or bypass capability. Host block capacities may differ. For a change
of preparation, use stopped creation at the recorded rate.

At 44.1 and 48 kHz the C test compared output and drain byte for byte against
individual setters, including rejected changes during ramps and release.
The [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) also checked seek replay and varying block sizes.
In a [muted WASAPI run](../../../../../../examples/sdk/effects-host/peak-recall.csv) on Windows x64 at 48 kHz, two
records alternated every 256 frames, starting at zero. All 5625 recalls and
the intervening cap events ran with 48 frames of lookahead. All 1440000
stereo frames matched the independent reference through drain and padding.
Across 3000 packets in 30 s, maximum DSP time was 222.0 µs and minimum
queue margin was 19737.7 µs. No overruns, empty queues or late releases
observed. No DAW test or deadline guarantee.

```sh
./build/ping_wasapi.exe --wasapi-peak-recall > recall.csv
python check_dense.py --peak-tail recall.csv
```

<a id="queue"></a>
### Cross-thread PKL1 recall · [Header](../../../../../../examples/sdk/effects-host/peak_queue.h) · [C consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

Link the optional C11 target `OSTF::peak_queue` to send preset changes from
one controller to one audio owner. It brings in the C99 insert. Direct
[recall](#live-recall) remains available without this target.

```c
#include <peak_queue.h>
int32_t peak_queue_create(peak_queue **out);
void peak_queue_reset(peak_queue *q);
void peak_queue_destroy(peak_queue *q);
int32_t peak_queue_submit(peak_queue *q, const uint8_t *data, size_t bytes,
                          uint32_t cap_frames, uint64_t id);
int32_t peak_queue_apply_next(peak_queue *q, peak_insert *s, uint64_t *id);
```

Create off audio. Creation returns PORTABLE_DSP_C_OK or an argument,
allocation or internal error if the atomic indices cannot operate lock-free.
Reset discards all pending requests. Reset and destroy only after both
owners stop. The host decides whether to discard pending changes on seek.

Submit a 48-byte PKL1 copy with a nonzero caller ID and the desired cap
duration. The producer can reuse its buffer immediately after return.
Wrong size, null arguments and ID zero return PORTABLE_DSP_C_INVALID_ARGUMENT.
A full queue returns PORTABLE_DSP_C_RESOURCE_LIMIT without overwriting or
accepting the request. Retry later on the controller. Never spin on audio.

Call apply_next once at the chosen block boundary. This immediate mode stores no timestamps. For absolute frames use the [scheduled queue](#schedule).
A successful submission only confirms the copy. The processing owner checks
the record and its compatibility at consumption time. For confirmation on the controller use the [tracked queue](#results).

| [C test](../../../../../../examples/sdk/effects-host/embed/peak.c) | Returned ID | Result |
|---|---|---|
| Empty | 0 | OK, state unchanged |
| Corrupt record | 65 | INVALID_ARGUMENT, consumed, audio state unchanged |
| Next valid record | UINT64_MAX | OK, new cap 0.25 |

Invalid apply pointers leave the queue and destination untouched. Each call
consumes at most one entry and performs no allocation or producer wait.
The [stress test](../../../../../../examples/sdk/effects-host/display_stress.cpp) compared IDs and reserialized bytes
across one million transfers using 127 records. Offline C tests at 44.1/48 kHz
also cover full, empty, reset, source reuse and rejection.

[Windows x64 muted WASAPI](../../../../../../examples/sdk/effects-host/peak-queue.csv), 48 kHz with 48 frames of lookahead.
The [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) prefilled 64 entries and a separate producer sent
5561 more. The audio owner applied 5625 IDs in order every 256 frames.
All 1440000 stereo frames matched the independent reference. Across 3000
packets in 30 s, maximum DSP time was 461.3 µs and minimum queue margin
was 19534.6 µs. No overruns, empty audio queues or late releases observed.
This scheduled test does not measure interactive UI latency or DAW timing.

```sh
./build/ping_wasapi.exe --wasapi-peak-queue > queue.csv
python check_dense.py --peak-tail queue.csv
```

<a id="results"></a>
### Preset confirmation · [Header](../../../../../../examples/sdk/effects-host/peak_queue.h) · [C99 consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

Use this optional mode to show the applied preset only after the audio owner
accepts it. Create off audio with the same error contract as peak_queue_create.
Use the existing submit and apply_next functions unchanged.

```c
int32_t peak_queue_create_tracked(peak_queue **out);
int32_t peak_queue_poll(peak_queue *q, peak_queue_result *out);

/* On the submitting thread. Use unique nonzero IDs for outstanding requests. */
int32_t confirm(peak_queue *q, uint64_t *applied, uint64_t *rejected) {
    peak_queue_result r;
    int32_t rc=peak_queue_poll(q,&r);
    if (rc==PORTABLE_DSP_C_OK && r.id) {
        if (r.status==PORTABLE_DSP_C_OK) *applied=r.id;
        else *rejected=r.id;
    }
    return rc;
}
```

Poll returns PORTABLE_DSP_C_OK with ID zero when empty. Otherwise it consumes
one result in submission order. The nonzero ID and status report the outcome
of peak_apply_settings, including rejected records. Success means targets
were accepted. Fades may still be running. Polling a legacy queue or passing
a null pointer returns PORTABLE_DSP_C_INVALID_ARGUMENT without side effects.

Only the submitter polls. Each successful submission reserves one slot until
its result is read. The audio owner always has space for the reply and never
waits for the controller. Poll regularly even when submission returns
PORTABLE_DSP_C_RESOURCE_LIMIT. Stop both owners before reset or destruction.

| [Full queue test](../../../../../../examples/sdk/effects-host/embed/peak.c) | Pending | Unread | Free |
|---|---:|---:|---:|
| Submit 64 | 64 | 0 | 0 |
| Process all, including rejected ID 2 | 0 | 64 | 0 |
| Read ID 1 | 0 | 63 | 1 |
| Submit ID 65 | 1 | 63 | 0 |

Windows x64, offline 44.1/48 kHz. The [two-thread test](../../../../../../examples/sdk/effects-host/display_stress.cpp)
verified one million ordered results including 100000 deliberate rejections
and checked the active settings after every attempt. The [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)
collected 5625 successful results during playback and final collection after
stop. In [muted WASAPI](../../../../../../examples/sdk/effects-host/peak-results.csv) at 48 kHz, 48 frames ahead, all
1440000 stereo frames matched the reference. Over 3000 packets in 30 s,
maximum DSP time was 359.3 µs and minimum queue margin was 19637.3 µs.
No overruns, empty audio queues or late releases observed. No GUI or DAW test.

```sh
./build/ping_wasapi.exe --wasapi-peak-results > results.csv
python check_dense.py --peak-tail results.csv
```

<a id="schedule"></a>
### Frame-scheduled PKL1 recall · [Header](../../../../../../examples/sdk/effects-host/peak_queue.h) · [C99 consumer](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_queue_create_scheduled(peak_queue **out);
int32_t peak_queue_submit_at(peak_queue *q, const uint8_t *data, size_t bytes,
                             uint32_t cap_frames, uint64_t id, uint64_t frame);
int32_t peak_queue_plan_span(peak_queue *q, peak_insert *s, uint64_t frame,
                             size_t available, peak_queue_span *out);

/* Processing owner. Prevalidate the packet and keep n within the prepared maximum.
   The controller polls results. Rejected presets leave prior settings in effect. */
int32_t render_scheduled(peak_queue *q, peak_insert *s, uint64_t first, float *lr, size_t n) {
    for (size_t at=0;at<n;) {
        peak_queue_span span;
        int32_t rc=peak_queue_plan_span(q,s,first+at,n-at,&span);
        if (rc) return rc;
        rc=peak_process_lr(s,lr+2*at,span.frames,2*span.frames);
        if (rc) return rc;
        at+=span.frames;
    }
    return PORTABLE_DSP_C_OK;
}
```

Create off audio. Use the same capacity, error codes and single controller
as the [tracked queue](#results). Use submit_at and plan_span exclusively.
Each accepted frame must exceed the previous accepted frame within the same
segment, even after polling. Combine simultaneous edits into one record.
A full queue does not advance the submission clock.

Frame is the absolute 64-bit processing position. At that boundary the
trim starts on input and bypass and cap transitions start on output.
Lookahead remains in the audio path. Submit before planning the containing
span. A plan snapshots the queue once, expires past requests and applies
at most one due record. Each expired ID reports PEAK_QUEUE_LATE via poll.
Submissions arriving after the snapshot are considered at the next call.

On OK, frames is positive and bounded by available and the next change.
Expired counts skipped requests. ID zero means no due request. Otherwise
status is the live recall result. Planning commits those changes even if
the subsequent render fails. Null arguments, wrong queue mode, duplicate
or decreasing submissions, zero available frames or a last frame beyond
UINT64_MAX return INVALID_ARGUMENT without consuming requests. For a live change of schedule use [segments](#segments). A full queue reset
requires both owners stopped and discards unread results.

| [Measured L output](../../../../../../examples/sdk/effects-host/embed/peak.c) with input 1, relative to frame 2³⁴ | 0–2 | 3 | 4–10 | 11–14 | 15 |
|---|---:|---:|---:|---:|---:|
| Packet sizes 1, 5, 7 and 16 | 1 | 0.25 | 0.5 | 0 | 0.75 |

Offline 44.1/48 kHz tests include 64 expired requests and the last 64-bit
frame. The [Windows x64 host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) scheduled 5625 recalls at
256-frame intervals within 480-frame packets. In [muted WASAPI](../../../../../../examples/sdk/effects-host/peak-schedule.csv)
at 48 kHz with 48 frames of lookahead, all IDs and boundaries matched and
all 1440000 stereo frames agreed with the reference. Across 3000 packets
in 30 s, maximum DSP time was 496.3 µs and minimum queue margin was 19498.5 µs.
No observed overruns, expired requests, empty audio queues or late releases.
No DAW timing guarantee.

```sh
./build/ping_wasapi.exe --wasapi-peak-schedule > schedule.csv
python check_dense.py --peak-tail schedule.csv
```

<a id="segments"></a>
### Loop and seek scheduling · [C header](../../../../../../examples/sdk/effects-host/peak_queue.h) · [C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_queue_submit_segment(peak_queue *q, const uint8_t *data, size_t bytes,
                                  uint32_t cap_frames, uint64_t id,
                                  uint64_t segment, uint64_t frame);
int32_t peak_queue_plan_segment(peak_queue *q, peak_insert *s, uint64_t segment,
                                uint64_t frame, size_t available, peak_queue_span *out);
```

Use the [scheduled queue](#schedule). The original functions use segment 0.
For each loop or jump the host assigns a higher 64-bit segment number.
The controller may submit the next segment in advance. Each owner advances
independently. Within a segment submission frames must strictly increase.
A higher segment can start at any frame. Decreasing segment numbers on
either owner return PORTABLE_DSP_C_INVALID_ARGUMENT without changing state.
A full queue returns PORTABLE_DSP_C_RESOURCE_LIMIT and leaves the submission
position unchanged. Poll regularly to free slots.

On the processing thread limit available to the frames remaining before
the next jump. At the boundary, call plan_segment with the new segment and
position. Each call considers up to 64 queued requests. Pending older
segments report PEAK_QUEUE_CANCELED through poll, even when submitted after
the audio clock advanced. Future segments wait. Only late requests in the
current segment count toward span.expired. Existing unread results survive.
The controller must still supply the desired preset at the new position.

| [C test](../../../../../../examples/sdk/effects-host/embed/peak.c) after jumping from segment 0 to 2 | Segment | Frame | Result |
|---|---:|---:|---|
| ID 1 | 0 | 100 | Earlier success preserved |
| ID 2 | 0 | 103 | Canceled |
| ID 3 | 1 | 0 | Canceled |
| ID 4 | 2 | 0 | Applied |
| ID 5 | 2 | 1 | Late when planned at frame 2 |

The queue does not undo previously applied settings or reset delay, release
or meter history. For a hard cut use [history discard](#cut). For exact reconstruction use
a stopped reset and replay. To reuse lower segment numbers,
stop both owners and reset the queue.

Offline 44.1/48 kHz tests also cover 64 cancellations and producer lag.
[Muted WASAPI](../../../../../../examples/sdk/effects-host/peak-segments.csv) on Windows x64 at 48 kHz with 48 frames
of lookahead. The [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) kept audio continuous while
rewinding the scheduling clock every 8192 frames. It checked 5625 successful
recalls and 175 cancellations in order, plus all 1440000 stereo frames
against the reference. Over 3000 packets in 30 s, maximum DSP time was
210.9 µs and minimum queue margin was 19781.7 µs. No overruns, empty audio
queues or late releases observed. Actual DAW seeks remain unverified.

```sh
./build/ping_wasapi.exe --wasapi-peak-segments > segments.csv
python check_dense.py --peak-tail segments.csv
```

<a id="cut"></a>
### Hard cut with a lookahead budget · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_discard_history(peak_insert *s, size_t max_lookahead_frames);
```

Split at the discontinuity. On the processing owner call
`peak_discard_history(s, 48)` once before planning or processing the first
new span. The example budget admits up to 48 prepared lookahead frames.
This is a work bound in frames, not a deadline. The pinned rc.5 reset clears
the stereo delay, and bypassable inserts also clear the dry ring. Cost grows
linearly with delay. Measure the chosen maximum on the target host.

PORTABLE_DSP_C_RESOURCE_LIMIT leaves the old audio pending when the budget
is too small. Do not render it into the new section. Stop and reset off
audio if needed. A null instance returns PORTABLE_DSP_C_INVALID_ARGUMENT.
On PORTABLE_DSP_C_OK the release gain returns to unity, drain ends, queued
audio is lost and the meter snapshot clears. Control ramps retain their
current positions and latency stays fixed. Update the queue and display
segments separately. For seamless loops keep history. For a seek matching
continuous playback, reconstruct history by replaying from a known reset.

| [Measured C output](../../../../../../examples/sdk/effects-host/embed/peak.c) after a loud section | Frame 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Three frames ahead, new L/R input 0.5 / −0.25 | 0 / 0 | 0 / 0 | 0 / 0 | 0.5 / −0.25 |

Offline 44.1/48 kHz tests cover zero and three frames ahead, budget rejection,
partial drain, bypass and simultaneous ramps. The [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)
discarded history every 8192 frames at 175 scheduling boundaries in a
[muted WASAPI run](../../../../../../examples/sdk/effects-host/peak-cut.csv) on Windows x64, 48 kHz. The independent
reference omitted delayed samples crossing each boundary. All 1440000
stereo frames matched, including 48 silent frames after each cut. Across
3000 packets in 30 s, maximum DSP time was 267.7 µs and minimum queue
margin was 19730.5 µs. No overruns, empty audio queues or late releases
observed. This run covered 48 frames of lookahead. Actual DAW seeks and
longer callback clears remain unverified.

```sh
./build/ping_wasapi.exe --wasapi-peak-cut > cut.csv
python check_dense.py --peak-tail cut.csv
```

<a id="prime"></a>
### Prime the lookahead after a jump · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_prime_history(peak_insert *s, const float *left, const float *right, size_t frames);
int32_t peak_prime_history_lr(peak_insert *s, const float *lr, size_t frames, size_t samples);
```

To hear source frame T first with delay D, supply the read-only stereo
interval [T, T+D) to the primer. Then process from T+D. For example with
48 frames ahead, pass frames 1000–1047 to
`peak_prime_history_lr(s, history, 48, 96)` and resume input at 1048.
Do not feed those 48 frames twice. The host must have the interval ready
at the limiter input, including upstream effects. Report the original latency.

Call between blocks on the processing owner. Validate the lookahead against
the host work budget before calling. The function scans the full interval,
clears the old history and processes it in prepared scratch blocks. Work
scales with delay even when the prepared maximum block is smaller. No file
access or allocation is required. Use [discard](#cut) if history is unavailable
and silence is acceptable. A hard change of source can still click.

Frames must equal the prepared delay. LR requires exactly 2 × frames samples.
Zero delay accepts null audio with zero length and clears history. Invalid
lengths or pointers return PORTABLE_DSP_C_INVALID_ARGUMENT. Nonfinite or
overflowing trimmed input returns PORTABLE_DSP_C_NUMERIC_ERROR. Both checks
precede reset. On PORTABLE_DSP_C_OK the old tail and meter reading are cleared.
Delayed dry audio is untrimmed. The wet path uses the current trim throughout.
Only subsequent processing or drain advances the controls and emits audio.

| [First L sample](../../../../../../examples/sdk/effects-host/embed/peak.c), delay 5, block maximum 2 | Limited | Fully bypassed |
|---|---:|---:|
| First history input 0.25, later peak 2, trim 2 | 0.125 | 0.25 |

Offline 44.1/48 kHz tests compared output and drain with a fresh instance
fed the same history. They also demonstrated a difference from continuous
playback when a loud peak before the supplied interval still affected
release. Replay from a known reset for faithful reconstruction of earlier
gain and automation.

The [Windows x64 host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) used polarity-inverted history to
distinguish each replacement from stale samples. In [muted WASAPI](../../../../../../examples/sdk/effects-host/peak-prime.csv)
at 48 kHz, 175 replacements of 48 frames each matched the reference across
all 1440000 stereo frames. Release was zero and trim constant over each
supplied interval. Across 3000 packets in 30 s, maximum DSP time was
281.2 µs and minimum queue margin was 19714.4 µs. No observed overruns,
empty queues or late releases. Longer callback priming and DAW seeks remain
unverified.

```sh
./build/ping_wasapi.exe --wasapi-peak-prime > prime.csv
python check_dense.py --peak-tail prime.csv
```

<a id="trim-history"></a>
### Prime with historical input gain · [Header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [C99 test](../../../../../../examples/sdk/effects-host/embed/peak.c)

```c
int32_t peak_prime_trim(peak_insert *s, const float *left, const float *right,
                        size_t frames, const float *trims, size_t count);
int32_t peak_prime_trim_lr(peak_insert *s, const float *lr, size_t frames, size_t samples,
                           const float *trims, size_t count);
```

Use the [same source interval](#prime) as fixed-trim priming. To start
at frame 1000 with 48 frames ahead, pass untrimmed limiter input 1000–1047
and its effective gains to `peak_prime_trim_lr(s, lr, 48, 96, trims, 48)`.
Check for PORTABLE_DSP_C_OK before resuming input at 1048. Keep all arrays
read-only during the call. The host supplies the interpolated gains.
Each value replaces the current trim for one historical stereo pair.
The dry path stores the original pair. Live trim, bypass and cap ramps
resume from their existing positions. The final historical gain does not
set the current trim.

Count must equal the prepared delay and frame count. Missing nonempty
arrays, mismatched lengths and gains outside finite [0,4] return
PORTABLE_DSP_C_INVALID_ARGUMENT. Nonfinite or overflowing trimmed samples
return PORTABLE_DSP_C_NUMERIC_ERROR. Validation covers the entire interval
before reset. Zero delay accepts empty arrays. Cost scales with lookahead.

| [Measured first left output](../../../../../../examples/sdk/effects-host/embed/peak.c) | Limited | Fully bypassed |
|---|---:|---:|
| Input 0.125, first gain 1/16, linked peak 2 | 0.00390625 | 0.125 |

At 44.1 and 48 kHz, a 64-frame gain ramp from 0 to 4 was reconstructed in
chunks of up to seven frames. Both layouts matched the continuously processed
reference through drain, starting with fresh release history. Older release
state or missing upstream audio still requires replay from a known point.

[Muted WASAPI](../../../../../../examples/sdk/effects-host/peak-trim-history.csv) on Windows x64 at 48 kHz. The
[host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) replaced 48 frames of history 175 times with
inverted polarity and gains from 0 to 47/16 in steps of 1/16. Release was
zero. All 1440000 stereo frames matched the independent scan. Across 3000
packets in 30 s, maximum DSP time was 460.1 µs and minimum queue margin
was 19534.3 µs. No overruns, empty queues or late releases observed.
For a longer interval see [release replay](#replay). Actual DAW seeks remain unverified.

```sh
./build/ping_wasapi.exe --wasapi-peak-trim-history > trim-history.csv
python check_dense.py --peak-tail trim-history.csv
```

<a id="replay"></a>
## Release replay · リリースの再現 · Reconstruir la relajación · 重建释放状态

シーク先の直前まで、リミッターを初期化した位置から入力と補間済みゲインを渡します。先読みより古いピークの減衰も再現します。未入力の履歴は復元できません。長い区間は音声スレッド外で別インスタンスに準備してください。

For a seek, replay from a known reset up to but excluding the next input frame. This includes older peaks in the release envelope. Missing history cannot be inferred. Prepare long spans on a separate instance off audio.

Para saltar, envíe el audio y las ganancias desde un reinicio conocido hasta el cuadro anterior al destino. Se recupera la relajación de los picos incluidos. No se deduce el historial ausente. Prepare intervalos largos en otra instancia fuera del hilo de audio.

跳转时，从已知复位点传入音频和插值后的增益，直到目标输入帧之前。可重建区间内峰值产生的释放过程，无法推断缺失的历史。长区间请在音频线程外用独立实例准备。

```c
int32_t peak_replay(peak_insert *s, const float *left, const float *right, size_t frames,
                    const float *trims, size_t count, size_t budget);
int32_t peak_replay_lr(peak_insert *s, const float *lr, size_t frames, size_t samples,
                       const float *trims, size_t count, size_t budget);
```

[C99 example](../../../../../../examples/sdk/effects-host/peak_insert.h), unchanged SDK ABI. Existing prime calls still require exactly one lookahead.
Between calls on the processing owner, supply oldest first, one finite linear gain in [0,4] per stereo frame.
For example, with 48 frames of latency, call
`peak_replay_lr(s, lr, 96, 192, trims, 96, 96)` before processing frame T.

| Input / 入力 | Wet release / 減衰 | Dry delay / 原音 |
|---|---|---|
| T−96 … T−49 | Included / 反映 | Discarded / 破棄 |
| T−48 … T−1 | Included / 反映 | Retained / 保持 |

Success returns PORTABLE_DSP_C_OK, clears the meter, replaces history without emitting audio and leaves live ramps frozen. Set live controls separately.
Work scales with frames. Above budget returns PORTABLE_DSP_C_RESOURCE_LIMIT.
Shorter than latency, missing nonempty buffers, invalid gains or wrong lengths return PORTABLE_DSP_C_INVALID_ARGUMENT.
Nonfinite or overflowing audio returns PORTABLE_DSP_C_NUMERIC_ERROR. Validation precedes reset.

[Independent C test](../../../../../../examples/sdk/effects-host/embed/peak.c) at 44.1/48 kHz replayed 19 frames in chunks up to three with release 128 and latency 0 or 5. Resumed output and drain matched continuous processing byte for byte.
[Muted WASAPI](../../../../../../examples/sdk/effects-host/peak-replay.csv) on Windows x64 at 48 kHz used **zero release** for timing. All 1440000 stereo frames matched, with 175 replays of 96 frames in 30 s. Maximum DSP time across 3000 packets was 429.3 µs, minimum margin 19567.8 µs, no overruns. No DAW test.

```sh
./build/ping_wasapi.exe --wasapi-peak-replay > replay.csv
python check_dense.py --peak-tail replay.csv
```

<a id="release-replay"></a>
### Replay with release · リリース有効時の履歴再処理

先読み48フレーム、リリース128フレームで、再開位置 T の直前96フレームを再処理します。T−49 のピークを除くと、最後の48フレームが同じでも再開直後の出力が変わります。試験用のピークは消音経路だけで使用します。

Replay 96 frames before T with lookahead 48 and release 128. Removing the peak at T−49 changes the resumed output even with identical final 48 frames. Keep this high-amplitude test input muted.

Con anticipación de 48 cuadros y relajación de 128, se reprocesan 96 cuadros antes de T. Al quitar el pico de T−49 cambia la salida aunque los últimos 48 cuadros sean idénticos. Mantenga silenciada esta señal de prueba.

前瞻 48 帧，释放 128 帧，重放 T 前的 96 帧。移除 T−49 的峰值后，即使最后 48 帧相同，恢复时的输出也会改变。此高幅度测试信号须保持静音。

| Input / 入力 | T−96 … T−50 | T−49 | T−48 … T−1 | T |
|---|---|---|---|---|
| Detector / 検出 | Replay / 再処理 | L = 64 | Gain reaches 1/64 / ゲインが 1/64 に到達 | Release / 減衰から回復 |

The [host test](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) scans each stereo window independently.
The peak remains in the detector through T−1. At T the reference starts
recovering from 1/64 with coefficient exp(−1/128). This constructed peak
sets a known state. Arbitrary 96-frame excerpts cannot guarantee exact recovery.
The offline negative control at 44.1 and 48 kHz removes only that left sample
and requires a difference within 48 output frames. The positive case checks
37-frame calls, four starting positions, preset changes, bypass, meter and drain.

[Windows x64 muted WASAPI measurements](../../../../../../examples/sdk/effects-host/peak-release.csv), 48 kHz, 480 frames
per packet, 175 replays in 30 seconds. All 1440000 stereo frames matched.
Maximum DSP time was 309.2 µs across 3000 packets, minimum queue margin
19682.7 µs. No overruns, empty queues or late releases observed. No DAW test.

```sh
./build/ping_wasapi.exe
./build/ping_wasapi.exe --wasapi-peak-release > release.csv
python check_dense.py --peak-tail release.csv
```

<a id="short-release"></a>
### Short DSP blocks · 短い処理ブロック

Windows x64 で消音した WASAPI の最小周期は480フレームでした。ホストはコンプレッサーとリミッターを最大64フレームで準備し、各転送を64フレーム7回と32フレーム1回に分けます。96フレームの履歴再処理は内部で64＋32に分かれます。64フレーム周期のデバイスや実DAWは未検証です。

The muted Windows x64 endpoint reported a minimum period of 480 frames.
Prepare the compressor and limiter for 64 frames. The [host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)
splits each transfer into seven calls of 64 and one of 32. The 96-frame replay
also runs internally as 64 + 32. No 64-frame device period or DAW was tested.

El periodo mínimo del dispositivo WASAPI silenciado fue de 480 cuadros.
El anfitrión prepara el compresor y el limitador para 64 cuadros y divide
cada paquete en siete llamadas de 64 y una de 32. El historial de 96 se
procesa en 64 + 32. No se probó un dispositivo con periodo de 64 ni un DAW.

静音 WASAPI 设备最小周期为 480 帧。宿主按最多 64 帧准备压缩器和限制器，将每个包拆成七次 64 帧和一次 32 帧。96 帧历史也在内部拆成 64 + 32。未测试 64 帧设备周期或实际 DAW。

[Measured trace](../../../../../../examples/sdk/effects-host/peak-release-64-min.csv) · 48 kHz · 30 s · lookahead 48 · release 128

| Scope / 計測範囲 | Calls / 回数 | Maximum / 最大 | Over budget / 超過 |
|---|---:|---:|---:|
| WASAPI packet DSP / 転送単位の処理 | 3000 | 667.5 µs | 0 |
| DSP blocks / 分割後の処理 | 24000 | 472.9 µs | 0 |
| Blocks including replay / 履歴再処理を含む分 | 175 | 70.7 µs | 0 |

All 1440000 stereo frames matched the [release reference](#release-replay).
The host counted 809963 compressor events across the slices. Each CSV row
reports one block. Packet fields repeat, including the total event count.
The [checker](../../../../../../examples/sdk/effects-host/check_dense.py) counts each packet once and compares each
block time against its own frame duration. Only the endpoint imposes a
hardware delivery deadline. Minimum queue margin was 11326.6 µs, with no
empty queue or late release. Measurements include the full processing chain.

```sh
./build/ping_wasapi.exe --wasapi-peak-release-64-min > short.csv
python check_dense.py --peak-release-64-min short.csv
python -m unittest test_packets
```

<a id="pairs"></a>
### Independent input gains · 左右独立の入力ゲイン

左右の録音レベルが異なるときは、ホストから各フレームの左右の線形ゲインを渡します。処理音には共通トリムに代わってこの値が適用され、左右連動でピークを抑えます。原音は補正前のままです。共通トリムの補間は進むため、通常処理に戻る際は値を合わせてください。シーク用の履歴はホスト側で保存します。

Correct an uneven stereo recording with one absolute gain pair per input frame.
The pair replaces shared trim on the wet path before linked limiting. Dry audio
remains untrimmed. Align the last pair with the advancing shared ramp before
switching back. The host retains automation for seeks.

Para equilibrar una grabación estéreo, envíe dos ganancias absolutas por cuadro.
Sustituyen la ganancia común antes de la limitación enlazada. La señal directa
no cambia. La rampa común sigue avanzando. Iguale los valores antes de volver
y guarde la automatización en el anfitrión para los saltos.

左右录音电平不平衡时，每帧传入一对绝对线性增益。它们替代处理路径上的公共增益，再进行立体声联动限幅。原声不变。公共增益渐变继续推进，切回前请对齐数值。跳转所需的自动化历史由宿主保存。

[C99 declarations](../../../../../../examples/sdk/effects-host/peak_insert.h) · [Independent consumer](../../../../../../examples/sdk/effects-host/embed/peak.c) · [Host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)

```c
typedef struct peak_trim_pair { float left, right; } peak_trim_pair;
int32_t peak_process_pairs(peak_insert *s, float *left, float *right, size_t n,
                           const peak_trim_pair *pairs, size_t length,
                           const peak_limit_event *events, size_t count);
int32_t peak_replay_pairs(peak_insert *s, const float *left, const float *right, size_t n,
                          const peak_trim_pair *pairs, size_t length, size_t budget);
int32_t peak_process_pairs_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                           const peak_trim_pair *pairs, size_t length,
                           const peak_limit_event *events, size_t count);
int32_t peak_replay_pairs_lr(peak_insert *s, const float *lr, size_t n, size_t samples,
                          const peak_trim_pair *pairs, size_t length, size_t budget);
```

Use between calls on the processing owner. Supply length == n immutable pairs,
each finite in [0,4]. There is no interpolation. Use separate Float32 planes or
LRLR with samples == 2*n. Keep gains separate from writable audio. No array is
retained. Process in place up to the prepared maximum. Output cap events follow
the existing output offsets, with NULL and zero for none. For a seek, replay
read-only history oldest first from a known reset with latency <= n <= budget.
Replay freezes controls, replaces history and emits no audio. Drain as usual.
Existing shared calls and PKL1 are unchanged. Pair data is external to PKL1.
These functions belong to the C99 example, with no change to the SDK ABI.

Success returns PORTABLE_DSP_C_OK. Invalid lengths, missing nonempty buffers,
overlapping writable audio, invalid gains or events return PORTABLE_DSP_C_INVALID_ARGUMENT.
Excess replay work returns PORTABLE_DSP_C_RESOURCE_LIMIT. Nonfinite audio or
overflow returns PORTABLE_DSP_C_NUMERIC_ERROR. Validation precedes state changes.

| [C test](../../../../../../examples/sdk/effects-host/embed/peak.c) · 44.1/48 kHz | L | R |
|---|---:|---:|
| Input / 入力 | 0.5 | −0.5 |
| Gain / ゲイン | 4 | 0.5 |
| Before limiter / 制限前 | 2 | −0.25 |
| Linked output at 0 dB, no delay / 連動制限後 | 1 | −0.125 |

[Muted Windows x64 WASAPI trace](../../../../../../examples/sdk/effects-host/peak-pairs.csv) at 48 kHz for 30 seconds.
The [short block setup](#short-release) used independent gains for playback and
96-frame replays. All 1440000 stereo frames matched, including bypass, cap
automation and drain. Peak time was 221.8 µs across 24000 calls of 32/64 frames,
43.8 µs across the 175 calls containing replay, and 265.7 µs across 3000 packets
of 480 frames. No measured overruns. No DAW or native 64-frame device test.

```sh
./build/ping_wasapi.exe --wasapi-peak-pairs > pairs.csv
python check_dense.py --peak-release-64-min pairs.csv
```

<a id="trim-events"></a>
### Stereo gain events · 左右ゲインの変化点

左右の録音レベルを滑らかに補正するときは、入力ブロック内の開始位置、左右の目標値、変化にかけるフレーム数を渡します。次のブロックに変化点がなくても同じ関数を呼び、補間を続けます。途中で目標が変わると直前の値から再開します。シーク用の履歴と変化点はホストが保持します。

To correct a stereo imbalance gradually, supply the input offset, target pair
and duration in frames. Continue calling the same function with an empty list
between events. Retargeting starts from the last applied pair. The host keeps
events and seek history.

Para corregir el equilibrio estéreo, indique la posición de entrada, las dos
ganancias de destino y la duración en cuadros. Entre eventos llame a la misma
función con la lista vacía. Cada cambio parte del último par aplicado.
El anfitrión conserva los eventos y el historial para los saltos.

要平滑校正左右声道，请提供输入帧偏移、左右目标增益和持续帧数。没有新事件时仍调用同一函数并传入空列表。更改目标时从上一帧的实际增益开始。事件与跳转历史由宿主保存。

[C99 header](../../../../../../examples/sdk/effects-host/peak_insert.h) · [Runnable C test](../../../../../../examples/sdk/effects-host/embed/peak.c) · [Windows host](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp)

```c
typedef struct peak_trim_event {
    size_t offset;
    peak_trim_pair target;
    uint32_t frames;
} peak_trim_event;
int32_t peak_process_trim_events(peak_insert *s, float *left, float *right, size_t n,
                                 const peak_trim_event *changes, size_t length,
                                 const peak_limit_event *events, size_t count);
int32_t peak_process_trim_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                                    const peak_trim_event *changes, size_t length,
                                    const peak_limit_event *events, size_t count);
```

On the processing owner, pass length changes with strictly increasing input
offsets below n. Gains are absolute linear values in [0,4]. Zero frames sets
the pair immediately. Positive durations include the event frame and reach
the target on the last frame. The separate count cap events use output
offsets. Both arrays are borrowed, read-only and separate from writable audio.
Pass NULL and zero for either empty list. Use disjoint Float32 planes or
LRLR with samples == 2*n. The prepared block maximum still applies.

Creation and reset seed both channels with the shared trim. A successful
nonempty shared or [per-frame](#pairs) process replaces the stereo ramp with
its last effective input pair. The shared ramp advances independently.
Replay, discard, drain and empty blocks leave stereo automation in place.
PKL1 does not store it. For a discontinuity, supply the intended control
state separately from [audio history](#replay). Existing SDK ABI unchanged.

Success returns PORTABLE_DSP_C_OK. Invalid shapes, targets or offsets return
PORTABLE_DSP_C_INVALID_ARGUMENT. Nonfinite or overflowing audio returns
PORTABLE_DSP_C_NUMERIC_ERROR. Validation failure preserves audio and cursors.

| [Test](../../../../../../examples/sdk/effects-host/embed/peak.c) · 44.1/48 kHz | Frame / フレーム | L | R |
|---|---:|---:|---:|
| Initial / 初期 | 0 | 1 | 1 |
| Toward (3,0) in 4 / 4フレームで変更 | 1 | 1.5 | 0.75 |
| Last before retarget / 再指定直前 | 2 | 2 | 0.5 |
| Toward (0,2.5) in 4 / 目標変更 | 3 | 1.5 | 1 |
| Target / 到達 | 6 | 0 | 2.5 |

Eight frames in one call and in 3 + 1 + 4 calls matched explicit per-frame
gains including a simultaneous output cap schedule and an immediate change
on frame 7.

[Muted WASAPI trace](../../../../../../examples/sdk/effects-host/peak-trim-events.csv) · Windows x64, 48 kHz, 30 s.
The host sent a 64-frame ramp every 256 input frames (5625 events) without
a full-length input gain array. Replay still uses 96 historical pairs.
All 1440000 stereo frames matched. Maximum time was 267.4 µs across 24000
calls of 32/64 frames, 81.7 µs for the 175 calls containing replay, and
324.4 µs across 3000 packets of 480 frames. No overruns. The CSV events
column counts compressor changes. No DAW or native 64-frame device test.

```sh
./build/ping_wasapi.exe --wasapi-peak-trim-events > trim-events.csv
python check_dense.py --peak-release-64-min trim-events.csv
```
