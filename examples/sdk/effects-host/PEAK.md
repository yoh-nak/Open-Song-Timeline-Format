# Stereo sample-peak limiter · Portable DSP 2026.12.20-rc.5 · C ABI 1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="ja"></a>
## ステレオ出力のピーク制限

オン・オフで音の位置を変えたくないときは [peak_create_bypassable](#bypass) で作成します。ブロック間に peak_set_bypass で1を指定すると入力ゲイン適用前の原音へ、0で処理音へ移ります。原音も先読み分だけ遅らせ、出力側の64フレームで切り替えます。途中で反転できます。原音が混ざる間は設定上限を超えることがあります。バイパス中もリミッターは動作し、復帰時にリリースの履歴が続きます。

固定長の出力では、最後の入力を処理してから未使用部分だけを peak_fill_tail_lr（左右交互）または peak_fill_tail（左右別）に渡します。遅れた音を先に書き、余りを無音で埋めます。written は無音埋めを除いた回収数です。容量いっぱいなら次の出力でも回収を続けます。先読み48フレームは48 kHzで1 msです。最後の出力を返却した後、デバイスの再生待ちがなくなるまで待ってから停止します。

コンプレッサーなどの後段で、左右に同じゲインを掛けて各サンプルを上限以内に収めます。サンプル間のピークや後段の音量変更は対象外です。入力ゲインは0〜4倍で、変更時は次のフレームから64フレームかけて移行します。ブロックの途中で変更するにはその位置で分割します。

再生前に1ストリームにつき1個作り、同時に呼ばないでください。先読み0なら遅延はありません。先読みありでは peak_latency の値をホストに伝え、最終入力後も正の容量で取り出し、written が0になるまで出力に加えます。回収後の再開やシーク時は停止中にリセットし、履歴を再現する場合は先頭から入力とゲイン変更を再処理します。停止中に破棄します。

<a id="en"></a>
## Stereo output protection

Use [peak_create_bypassable](#bypass) to keep timing fixed. Between blocks call peak_set_bypass with 1 for untrimmed input or 0 for limited audio. Dry samples follow the same delay. The fade spans 64 output frames and can reverse mid-fade. Dry content can exceed the ceiling, including during fades. The limiter keeps processing so the release history continues on return.

For a fixed-size packet, process the last input first. Pass only the unused suffix to peak_fill_tail_lr (interleaved) or peak_fill_tail (planar). Both write pending audio then silence. written excludes padding. Continue on the next packet if the suffix filled completely. At 48 kHz, 48 frames add 1 ms. Let the endpoint consume the final packet before stopping.

Place after compression to limit sample peaks with a common gain across both channels. Inter-sample peaks and downstream changes are outside the ceiling. Set linear input trim from 0 to 4. Changes ramp over 64 frames starting on the next frame. Split the block at an automation boundary.

Prepare one instance per stream before playback and serialize calls. Zero lookahead adds no latency. Otherwise report peak_latency to the host. After the last input, append written frames from each positive-capacity drain until written is zero. Reset while stopped before resuming after drain or seeking. Replay input and trim events from the beginning if history matters. Destroy while stopped.

<a id="es"></a>
## Control de picos estéreo

Use [peak_create_bypassable](#bypass) para mantener la latencia. Entre bloques llame a peak_set_bypass con 1 para la entrada sin ganancia o 0 para la señal limitada. La entrada conserva el mismo retardo. La transición de 64 tramas de salida puede invertirse. La señal directa puede superar el techo incluso durante la transición. El limitador mantiene el historial de recuperación.

Para paquetes de tamaño fijo, procese la última entrada y pase solo el espacio restante a peak_fill_tail_lr (intercalado) o peak_fill_tail (planar). Escriben el audio pendiente y rellenan el resto con silencio. written excluye el relleno. Si se llena toda la capacidad, continúe en el paquete siguiente. A 48 kHz, 48 tramas añaden 1 ms. Antes de detener el dispositivo, deje que consuma el último paquete.

Después del compresor, aplique una ganancia común a ambos canales para limitar los picos de muestra. El límite no cubre picos entre muestras ni cambios posteriores. La ganancia de entrada de 0 a 4 cambia durante 64 tramas desde la siguiente. Divida el bloque en el punto de automatización.

Prepare una instancia por flujo antes de reproducir y serialice las llamadas. Sin anticipación no hay latencia. Si la usa, comunique peak_latency al anfitrión. Tras la última entrada, extraiga con capacidad positiva y añada las tramas indicadas hasta que written sea cero. Reinicie en reposo antes de reanudar o saltar. Para reproducir el historial procese desde el inicio con los cambios de ganancia. Destruya en reposo.

<a id="zh"></a>
## 立体声输出峰值限制

使用 [peak_create_bypassable](#bypass) 保持延迟不变。块间调用 peak_set_bypass，1 切换至输入增益前的原声，0 返回限幅输出。原声同样延迟，切换持续 64 个输出帧，可中途反向。混入原声时可能超过设定上限，包括过渡期间。旁通时限幅器持续工作，恢复时保留释放历史。

固定长度输出时，先处理最后一段输入，再将剩余区域交给 peak_fill_tail_lr（交错）或 peak_fill_tail（分平面）。先写入延迟的音频，再用静音补齐。written 不含补零帧。如果写满，请在下一包继续取出。48 kHz 下前瞻 48 帧增加 1 ms 延迟。停止设备前等最后一包播放完毕。

在压缩器后对左右声道施加相同增益，限制采样峰值。限制范围不包括采样间峰值或后续增益变化。输入增益为 0 至 4 倍，调整后从下一帧起用 64 帧过渡。在自动化事件处拆分音频块。

播放前为每条流创建一个实例，按顺序调用。零前瞻不增加延迟。启用前瞻时向宿主报告 peak_latency。输入结束后用正容量反复取出并追加 written 帧，直到 written 为零。排空后恢复播放或跳转时，在停止状态重置。需要恢复历史时，从头重放输入和增益事件。停止后销毁实例。

## [C99 header](peak_insert.h) · [Source](peak_insert.c) · [Consumer](embed/peak.c)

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

### Fixed-size output · [C99](peak_insert.h)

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

### [Measured impulse response](embed/peak.c) · 3 frames lookahead · 0 dBFS · release 0

| Stereo L/R | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Input | −1 / 2 | — | — | — |
| Output | 0 / 0 | 0 / 0 | 0 / 0 | −0.5 / 1 |
| Call | process | drain | drain | drain |

### [Muted WASAPI](ping_wasapi.cpp) · [Timing CSV](peak.csv)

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

### [48-frame lookahead trace](peak-tail.csv) · [Host](ping_wasapi.cpp)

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
### [Latency-matched bypass](peak_insert.h) · [C99 tests](embed/peak.c)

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

| [Measured final impulse](embed/peak.c) · lookahead 3, trim 0, fully dry | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Input L/R | 2 / −1 | 3 / −2 | 4 / −3 | 5 / −4 |
| Output L/R | 0 / 0 | 0 / 0 | 0 / 0 | 2 / −1 |

The remaining three delayed pairs emerged in order through planar drain and interleaved tail fill. Offline 44.1/48 kHz tests also cover a reversal after 17 frames, rejected input, release continuity and reset.

[Muted WASAPI trace](peak-bypass.csv) · Windows x64, 48 kHz MMCSS Audio, 30 s, 48-frame lookahead, 0 dBFS ceiling, release 0. The host toggled bypass at frame 0 and every 256 input frames thereafter (5625 changes). It also applied trim automation and 809963 compressor events. Exact stereo PCM against a forward-window reference with delay-aligned dry input. 3000 packets, peak processing 194.6 µs, minimum queue margin 19802.8 µs. No observed overruns, empty queues or late releases. Single run, no DAW guarantee.

```sh
./build/ping_wasapi.exe --wasapi-peak-bypass > bypass.csv
python check_dense.py --peak-tail bypass.csv
```
