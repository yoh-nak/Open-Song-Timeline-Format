# Stereo sample-peak limiter · Portable DSP 2026.12.20-rc.5 · C ABI 1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="ja"></a>
## ステレオ出力のピーク制限

固定長の出力では、最後の入力を処理してから未使用部分だけを peak_fill_tail_lr（左右交互）または peak_fill_tail（左右別）に渡します。遅れた音を先に書き、余りを無音で埋めます。written は無音埋めを除いた回収数です。容量いっぱいなら次の出力でも回収を続けます。先読み48フレームは48 kHzで1 msです。最後の出力を返却した後、デバイスの再生待ちがなくなるまで待ってから停止します。

コンプレッサーなどの後段で、左右に同じゲインを掛けて各サンプルを上限以内に収めます。サンプル間のピークや後段の音量変更は対象外です。入力ゲインは0〜4倍で、変更時は次のフレームから64フレームかけて移行します。ブロックの途中で変更するにはその位置で分割します。

再生前に1ストリームにつき1個作り、同時に呼ばないでください。先読み0なら遅延はありません。先読みありでは peak_latency の値をホストに伝え、最終入力後も正の容量で取り出し、written が0になるまで出力に加えます。回収後の再開やシーク時は停止中にリセットし、履歴を再現する場合は先頭から入力とゲイン変更を再処理します。停止中に破棄します。

<a id="en"></a>
## Stereo output protection

For a fixed-size packet, process the last input first. Pass only the unused suffix to peak_fill_tail_lr (interleaved) or peak_fill_tail (planar). Both write pending audio then silence. written excludes padding. Continue on the next packet if the suffix filled completely. At 48 kHz, 48 frames add 1 ms. Let the endpoint consume the final packet before stopping.

Place after compression to limit sample peaks with a common gain across both channels. Inter-sample peaks and downstream changes are outside the ceiling. Set linear input trim from 0 to 4. Changes ramp over 64 frames starting on the next frame. Split the block at an automation boundary.

Prepare one instance per stream before playback and serialize calls. Zero lookahead adds no latency. Otherwise report peak_latency to the host. After the last input, append written frames from each positive-capacity drain until written is zero. Reset while stopped before resuming after drain or seeking. Replay input and trim events from the beginning if history matters. Destroy while stopped.

<a id="es"></a>
## Control de picos estéreo

Para paquetes de tamaño fijo, procese la última entrada y pase solo el espacio restante a peak_fill_tail_lr (intercalado) o peak_fill_tail (planar). Escriben el audio pendiente y rellenan el resto con silencio. written excluye el relleno. Si se llena toda la capacidad, continúe en el paquete siguiente. A 48 kHz, 48 tramas añaden 1 ms. Antes de detener el dispositivo, deje que consuma el último paquete.

Después del compresor, aplique una ganancia común a ambos canales para limitar los picos de muestra. El límite no cubre picos entre muestras ni cambios posteriores. La ganancia de entrada de 0 a 4 cambia durante 64 tramas desde la siguiente. Divida el bloque en el punto de automatización.

Prepare una instancia por flujo antes de reproducir y serialice las llamadas. Sin anticipación no hay latencia. Si la usa, comunique peak_latency al anfitrión. Tras la última entrada, extraiga con capacidad positiva y añada las tramas indicadas hasta que written sea cero. Reinicie en reposo antes de reanudar o saltar. Para reproducir el historial procese desde el inicio con los cambios de ganancia. Destruya en reposo.

<a id="zh"></a>
## 立体声输出峰值限制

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
