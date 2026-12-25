# Duck insert · Portable DSP 2026.12.20-rc.5 · C ABI 1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/effects-host/DUCK.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/effects-host/DUCK.md) [![Español](../../../../../images/nav/lang-es.svg)](DUCK.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/effects-host/DUCK.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/effects-host/DUCK.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="ja"></a>
## ステレオコンプレッサー

表示更新が音声処理より遅い場合は、[表示用の集約機能](#display)を使います。音声スレッド1本が正常な空でないブロックごとに1回発行し、表示スレッド1本が前回取得後の最大ピーク、最小ゲイン、最後のゲイン、ブロック数とフレーム数を受け取ります。取得結果が0なら前の表示を保ち、次の更新で再試行します。表示側からコンプレッサー本体を直接呼ばないでください。シークや設定復元の成功後は、音声側から duck_display_begin_segment を1回呼びます。表示側は動かしたままで構いません。segment が変わったら以前のピークを消し、blocks が0なら新しい音声を待ちます。復元失敗時には切り替えません。

圧縮量を表示するには duck_create_metered で作成し、処理スレッドでブロック間に duck_read_meter を呼びます。結果をホスト側にコピーしてから画面表示に使います。入力と最終出力のピークは左右別、圧縮ゲインは左右共通です。メイクアップと原音混合の前の値なので、バイパス中や伴奏が無音のときも検出信号に反応します。最小ゲインが最も強い圧縮を表します。frames が0なら未計測です。

プロジェクトを開き直すには、処理を担当するスレッドでブロック間に duck_save_settings を呼び、56バイトをホスト側にコピーします。ファイルへの書き込みは音声処理の外で行います。停止中に同じレートのインスタンスに duck_restore_stopped で戻します。最大ブロック長は変更できます。最後に正常に適用したしきい値と比率、ニー、アタック、リリース、メイクアップ、ミックスの目標値が戻ります。検出履歴は空になり、ミックスは目標値から始まります。シークには入力とイベントの再処理が必要です。復元失敗時は元の状態を保ちます。

左右交互のFloat32は duck_process_interleaved で入力を直接上書きします。音声は2×フレーム数、キーは検出チャンネル数×フレーム数のサンプルを渡します。自己検出は NULL, 0, 0 です。キーと出力を重ねないでください。ブロック間で左右別と切り替えても検出履歴とミックスの移行は続きます。準備時の追加領域は左右別だけを使う場合も最大フレーム数×16バイトです。

ボーカルが入る間だけ伴奏の音量を下げるには、伴奏を左右の入力、ボーカルを外部キーに渡します。キーは出力に混ざりません。キーを NULL、幅を0にすると伴奏自体で検出します。左右に共通のゲインを使い、先読みはありません。下の例では圧縮音を50%混ぜると、ボーカルがある間の伴奏が元の75%になります。

音声処理の前に最大ブロック長を指定して作成します。1個のハンドルを1スレッドで順番に使い、ミックス変更はブロックの間に渡します。0で原音、1で圧縮音に64フレームかけて移ります。原音だけでも検出は続きます。停止中のリセットは検出履歴を消し、最後のしきい値と比率を保ち、目標ミックスに即座に移ります。破棄も停止中に行います。処理失敗時は出力と状態が保たれます。実DAWでの期限保証はありません。

<a id="en"></a>
## Stereo compressor

For slower screen refresh use the [display bridge](#display). One audio thread publishes once per successful nonempty block. One display thread receives the maximum peaks, minimum gain, last gain and block and frame counts since its previous successful take. On zero keep the prior display until the next tick. Never access the compressor from the display thread. After a successful seek or restore, the producer calls duck_display_begin_segment once while the reader may keep running. Clear held peaks when segment changes. Zero blocks means no new audio yet. Keep the old segment if restore fails.

For a meter, create with duck_create_metered and call duck_read_meter between blocks on the processing owner. Pass a copy to the display. Input and final output sample peaks are per channel. Linked gain precedes makeup and blending, so it can show compression during dry bypass or silence with an active key. Minimum gain means strongest compression. Zero frames means no reading.

To reopen a session, call duck_save_settings on the processing owner between blocks. Copy the 56 bytes and perform file I/O off audio. Call duck_restore_stopped only when stopped at the same rate. The maximum block size may change. The last successful threshold and ratio, knee, attack, release, makeup and target mix return. The envelope clears and mix starts at its target. For seeks replay input and events. Failed restores preserve live state.

Use duck_process_interleaved for in-place LRLR Float32. Supply twice the frame count in program samples and frames times key channels in disjoint key samples. NULL, 0, 0 selects self detection. Switching layouts between blocks retains envelope and mix progression. Preparation adds 16 bytes per maximum frame even for planar-only use.

To duck music under a voice, feed the stereo music to the program inputs and the voice to the external key. The key never enters the mix. NULL with zero key channels detects the music itself. Both channels share gain with zero lookahead. In the example a 50% parallel mix leaves 75% amplitude while the voice is present.

Prepare for the maximum block before audio starts. Serialize calls on one owner. Set mix between blocks. It moves to dry (0) or compressed (1) over 64 frames. Detection continues while dry. Reset while stopped clears the envelope, keeps threshold and ratio and snaps to the target mix. Destroy while stopped. Processing failures preserve output and state. No DAW deadline guarantee.

<a id="es"></a>
## Compresor estéreo

Para una pantalla más lenta use el [puente de lectura](#display). Un hilo de audio publica una vez por bloque válido no vacío. Un hilo de pantalla recibe los picos máximos, la ganancia mínima y final y los recuentos desde la última lectura correcta. Si recibe cero, mantenga la vista hasta la próxima actualización. No acceda al compresor desde la pantalla. Tras un salto o una restauración correcta, el productor llama a duck_display_begin_segment sin detener la pantalla. Borre los picos al cambiar segment. Cero bloques indica que aún no hay audio nuevo. Si falla la restauración, mantenga el segmento.

Para medir, cree con duck_create_metered y llame a duck_read_meter entre bloques en el hilo de procesamiento. Envíe una copia a la pantalla. Los picos de entrada y salida final se indican por canal. La ganancia común se mide antes de compensar y mezclar, incluso en bypass o con música en silencio y detector activo. La ganancia mínima indica la mayor compresión. Cero tramas indica que aún no hay lectura.

Para reabrir una sesión, llame a duck_save_settings entre bloques en el hilo de procesamiento. Copie los 56 bytes y escriba el archivo fuera del hilo de audio. Use duck_restore_stopped con el transporte parado a la misma frecuencia. Puede cambiar el bloque máximo. Se recuperan umbral y relación aplicados, rodilla, ataque, liberación, ganancia de compensación y mezcla objetivo. La envolvente se reinicia y la mezcla comienza en su objetivo. Para saltos, reproduzca entradas y eventos. Un fallo conserva el estado anterior.

Use duck_process_interleaved para Float32 LRLR en el mismo búfer. Pase dos muestras por trama de programa y una por canal detector y trama en memoria separada. NULL, 0, 0 activa la detección interna. Cambiar de formato entre bloques conserva la envolvente y la transición de mezcla. Se reservan 16 bytes adicionales por trama máxima incluso si solo se usan planos.

Para atenuar la música al entrar una voz, envíe la música a las entradas estéreo y la voz al detector externo. La voz no se mezcla. NULL con cero canales usa la propia música. La ganancia es común sin anticipación. En el ejemplo, una mezcla del 50% deja el 75% de amplitud durante la voz.

Prepare el bloque máximo antes del audio. Use un solo hilo por instancia. Entre bloques, elija señal directa (0) o comprimida (1). La transición dura 64 tramas y el detector sigue activo. Al parar, el reinicio borra la envolvente, conserva umbral y relación y aplica la mezcla objetivo. Destruya la instancia en reposo. Los errores conservan salida y estado. Sin garantía de plazos en DAW.

<a id="zh"></a>
## 立体声压缩器

界面刷新较慢时可使用[显示汇总](#display)。单个音频线程每成功处理一个非空块发布一次，单个显示线程获取上次成功读取以来的最大峰值、最小增益、最终增益、块数和帧数。返回零时保留原显示，等下次刷新再读取。显示线程不可直接调用压缩器。跳转或恢复成功后，由音频端调用一次 duck_display_begin_segment，无需停止显示线程。segment 改变时清除旧峰值，blocks 为零表示尚无新音频。恢复失败时保留原区间。

需要仪表时用 duck_create_metered 创建，在处理线程的块间调用 duck_read_meter，将结果副本交给界面。输入和最终输出分别报告左右采样峰值。联动增益在补偿与混合前测量，旁通或伴奏静音时也会响应外部检测信号。最低增益表示最大压缩量。frames 为零表示暂无读数。

重新打开工程时，在处理线程的块间调用 duck_save_settings，复制 56 字节，在音频线程外写文件。停止后以相同采样率调用 duck_restore_stopped，最大块长可变。恢复最近成功应用的阈值、压缩比、拐点宽度、启动和释放时间、补偿增益与混合目标。包络清零，混合直接采用目标值。跳转需重放输入和事件。恢复失败保留原状态。

交错 Float32 使用 duck_process_interleaved 原地处理。主输入样本数为帧数的两倍，独立检测缓冲区的样本数为帧数乘以检测通道数。NULL, 0, 0 表示自身检测。块间切换布局保留包络和混合渐变。准备时额外分配最大帧数乘以 16 字节，即使仅用分平面格式也一样。

要在人声出现时降低伴奏音量，将伴奏送入左右输入，人声送入外部检测通道。人声不会混入输出。传入 NULL 和零通道时检测伴奏本身。左右声道共用增益，无前瞻。示例中混入 50% 压缩声，人声出现时伴奏振幅为原来的 75%。

播放前按最大块长创建实例，每个实例由一个线程顺序调用。块间设置混合量，经过 64 帧切换至干声（0）或压缩声（1）。干声模式仍持续检测。停止后重置会清除包络，保留阈值与压缩比，并立即应用目标混合量。停止后销毁实例。处理失败会保留输出和状态。未保证实际 DAW 的处理期限。

## [C99](../../../../../../examples/sdk/effects-host/duck_insert.h) · [Implementation](../../../../../../examples/sdk/effects-host/duck_insert.c) · [Consumer](../../../../../../examples/sdk/effects-host/embed/duck.c)

```cmake
find_package(PortableDSP CONFIG REQUIRED)
add_subdirectory(path/to/examples/sdk/effects-host effects EXCLUDE_FROM_ALL)
target_link_libraries(my_audio_target PRIVATE OSTF::duck_insert)
```

```c
#include <duck_insert.h>
// Before playback. Threshold dBFS, ratio, knee dB, attack/release frames, makeup dB.
portable_dsp_c_compressor_settings settings = {-12.041199826559248, 2, 0, 0, 0, 0};
duck_insert *fx = NULL;
int32_t rc = duck_create(48000, 512, &settings, .5f, &fx);
if (rc) return rc;
// Audio owner. Each plane contains n Float32 samples, n <= 512.
const float *in[] = {music_l, music_r}, *key[] = {voice};
float *out[] = {out_l, out_r};
rc = duck_process(fx, in, out, n, key, 1, NULL, 0);
// After the last block, off audio.
duck_destroy(fx);
return rc;
```

| Detector peak | Dry L/R | Compressed L/R | Mix 0.5 L/R |
|---|---|---|---|
| 0 | 1 / −0.5 | 1 / −0.5 | 1 / −0.5 |
| 1 | 1 / −0.5 | 0.5 / −0.25 | 0.75 / −0.375 |

- `duck_create` · maximum 1–65536 frames. Two wet planes, four conversion planes and capacity for one curve event per frame reserved at setup. Use the matching C ABI library.
- `duck_process` · Float32 stereo planar, exact in-place per channel or disjoint outputs. External key 1–2 planes disjoint from outputs. Events in strictly increasing frame order within the block, threshold −120…24 dBFS, ratio 1…1000. Last curve persists.
- `duck_set_mix` · 0…1. Split the audio at a change and rebase remaining curve offsets. Repeating the same target continues the ramp.
- `duck_reset` · no history replay. Status calls return PORTABLE_DSP_C_OK on success, INVALID_ARGUMENT for invalid routes or events, NUMERIC_ERROR for nonfinite audio. `duck_destroy` returns void.

### LRLR · Float32

```c
int32_t duck_process_interleaved(duck_insert *s, float *audio, size_t frames, size_t samples,
                                 const float *key, size_t key_channels, size_t key_samples,
                                 const portable_dsp_c_compressor_curve_event *events, size_t count);
// In place, mono key. For stereo key use key_lr, 2, 2*n.
rc = duck_process_interleaved(fx, music_lr, n, 2*n, voice, 1, n, NULL, 0);
```

## [Verification](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) · [Timing CSV](../../../../../../examples/sdk/effects-host/duck.csv)

```sh
cmake -S embed -B build-embed -DCMAKE_PREFIX_PATH=/path/to/installed/PortableDSP
cmake --build build-embed --config Release
ctest --test-dir build-embed -C Release --output-on-failure
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH=/path/to/installed/PortableDSP
cmake --build build
ctest --test-dir build --output-on-failure
./build/ping_wasapi.exe --wasapi-duck > run.csv
python check_dense.py run.csv
./build/ping_wasapi.exe --wasapi-duck-lr > lr.csv
python check_dense.py lr.csv
python audit_insert.py /path/to/rc5/source
```

Windows x64 · LLVM-MinGW Clang 23.1.6. Offline 44.1/48 kHz, self/mono/stereo, reset, replay, mix, rejected input and split envelope. Planar · Muted WASAPI MMCSS Audio 48 kHz, one 30 s run, mono key, 50% mix, zero attack/release, 3000 × 480 frames, 810000 curve events, exact stereo PCM. Peak DSP including host copies 293.1 µs, minimum queue margin 19702.1 µs, zero block overruns, empty queues or late releases. [Static direct-call check](../../../../../../examples/sdk/effects-host/audit_insert.py) covers source paths, excludes runtime log/exp implementations, loaded binaries and scheduling.

[LRLR timing CSV](../../../../../../examples/sdk/effects-host/duck-lr.csv) · Windows x64, muted WASAPI MMCSS Audio, 48 kHz, mono key, 50% mix, zero attack/release. Separate 30 s run, 3000 × 480 frames, 810000 curve events, exact PCM, peak 335.0 µs including copies, minimum queue margin 19660.3 µs, zero block overruns, empty queues or late releases. Offline [layout comparison](../../../../../../examples/sdk/effects-host/embed/duck.c) at 44.1/48 kHz with self, mono and stereo keys compared 9 planar + 68 LRLR + 51 planar frames against 128 planar frames, with a mix ramp, attack/release and curve changes at frames 9 and 76. Invalid lengths, overlap and nonfinite key samples rejected before output commit.

## DCK1 · [C99](../../../../../../examples/sdk/effects-host/duck_insert.h) · [Recall test](../../../../../../examples/sdk/effects-host/embed/duck.c)

```c
uint8_t data[DUCK_SETTINGS_BYTES];
// Processing owner, between calls. Transfer a copy to the host on success.
int32_t rc = duck_save_settings(fx, data, sizeof data);
// Later, on a stopped instance. This can allocate and free memory.
if (rc == PORTABLE_DSP_C_OK)
    rc = duck_restore_stopped(reopened, data, sizeof data);
```

| Byte offset | Little-endian field |
|---|---|
| 0 | ASCII DCK1 |
| 4 | uint32 Hz |
| 8, 16, 24 | IEEE binary64 threshold dBFS, ratio, knee dB |
| 32, 36 | uint32 attack and release in frames |
| 40 | IEEE binary64 makeup dB |
| 48 | IEEE binary32 mix target |
| 52 | uint32 CRC-32/ISO-HDLC of bytes 0–51 |

The host owns storage and routing. Pass exactly 56 bytes. Wrong version, rate, checksum, size or invalid values return PORTABLE_DSP_C_INVALID_ARGUMENT. Preparation errors propagate from the C ABI. No concurrent calls. DCK1 belongs to this embedding example. The CRC detects accidental damage.

[Muted WASAPI, Windows x64](../../../../../../examples/sdk/effects-host/duck-save.csv) · 48 kHz LRLR, 30 s, mono key, 810000 curve events. Captured settings after each of 3000 packets and restored the final record after stopping. Exact PCM, peak DSP including capture 238.0 µs, minimum queue margin 19727.2 µs, no block overruns, empty queues or late releases. Disk I/O and restore excluded from callback timing. Offline recall at 44.1/48 kHz used independent Python struct and CRC vectors, rejected single-bit corruption at each byte position and compared reopened planar output with a fresh interleaved reference.

```sh
./build/ping_wasapi.exe --wasapi-duck-save > save.csv
python check_dense.py save.csv
```

<a id="meter"></a>
## [duck_meter](../../../../../../examples/sdk/effects-host/duck_insert.h) · [C99 checks](../../../../../../examples/sdk/effects-host/embed/duck.c)

```c
int32_t duck_create_metered(unsigned hz, size_t maximum,
                            const portable_dsp_c_compressor_settings *settings,
                            float mix, duck_insert **out);
int32_t duck_read_meter(const duck_insert *s, duck_meter *out);

// After a successful block, on the same thread
duck_meter reading;
if (duck_read_meter(fx, &reading) == PORTABLE_DSP_C_OK && reading.frames) {
    // Copy reading into host-owned storage before the next call.
}
```

| Field | Meaning | Measured example |
|---|---|---|
| frames | Latest nonempty block | 4 |
| minimum_gain | Lowest linked linear gain before makeup | 0.25 (12.04 dB reduction) |
| final_gain | Linked linear gain on last frame | 0.5 (6.02 dB reduction) |
| input_peak[2] | Absolute sample peaks L/R | 2 / 0.5 |
| output_peak[2] | Absolute sample peaks after 50% mix | 1.5 / 0.375 |

Example key peaks 4, 16, 1, 4 at threshold 0 dBFS, ratio 2, hard knee, no smoothing or makeup. For display use `-20 * log10(gain)` off audio for positive gain, with a display floor for zero. These are block readings, with no peak hold. A private unity channel receives the program gain and never feeds detection. Float32 rounding applies. Metered preparation reserves three additional Float32 arrays of maximum block length including compressor scratch. The original duck_create omits the probe and duck_read_meter returns PORTABLE_DSP_C_INVALID_ARGUMENT for that instance. Empty or rejected blocks preserve the previous reading. Reset and successful DCK1 recall clear it. Meter selection belongs to the host and is not serialized.

[Windows x64 · muted WASAPI · MMCSS Audio](../../../../../../examples/sdk/effects-host/duck-meter.csv) · 48 kHz LRLR, 30 s, mono detector, 50% mix, 810000 curve events. All six readings per packet matched the independent reference across 3000 packets of 480 frames. Exact stereo PCM. Peak DSP including meter read 248.8 µs, minimum queue margin 19748.4 µs. No observed block overruns, empty queues or late releases. Verification ran after playback. No DAW or display-thread deadline guarantee.

```sh
./build/ping_wasapi.exe --wasapi-duck-meter > meter.csv
python check_dense.py meter.csv
```

<a id="display"></a>
## [duck_display.h](../../../../../../examples/sdk/effects-host/duck_display.h) · [C99 consumer](../../../../../../examples/sdk/effects-host/embed/display.c) · [C11 implementation](../../../../../../examples/sdk/effects-host/duck_display.c)

Link `OSTF::duck_display` to include the compressor and optional bridge. The bridge uses C11 atomics internally and exposes a C99 header. The original `OSTF::duck_insert` target remains independent.

```c
#include <duck_display.h>
// Setup off audio. Check rc before starting either thread.
duck_display *display = NULL;
int32_t rc = duck_display_create(&display);

// Audio owner, once after each successful nonempty metered block
duck_meter r;
if (duck_read_meter(fx, &r) == PORTABLE_DSP_C_OK && r.frames)
    rc = duck_display_publish(display, &r);

// Display owner only, once per refresh
duck_window w;
if (duck_display_take(display, &w)) {
    // Clear any held peaks if w.segment changed, then remember w.segment.
    // Only render gain and peak values when w.blocks != 0.
}

// Both owners stopped
duck_display_reset(display);   // discard pending data before reuse
duck_display_destroy(display);
```

| Call | Result |
|---|---|
| int32_t duck_display_create(duck_display **out) | OK, INVALID_ARGUMENT, OUT_OF_MEMORY or INTERNAL_ERROR if unsigned atomics are not lock-free |
| int32_t duck_display_publish(duck_display *d, const duck_meter *r) | OK or INVALID_ARGUMENT for null or empty reading |
| int duck_display_take(duck_display *d, duck_window *out) | 1 consumes a window. 0 leaves output unchanged for busy, empty or null arguments |
| void duck_display_begin_segment(duck_display *d) | Producer only. Drop unread peaks, advance the segment and signal a clear even without new audio |
| void duck_display_reset(duck_display *d) | Discards unread data independently of compressor reset and DCK1 restore |
| void duck_display_destroy(duck_display *d) | Releases both slots |

A new bridge starts at segment 0. A stopped reset returns to 0. Rebuild consumers with the matching header because duck_window now includes a uint64_t segment. A pending clear may merge with the next block. The reader then receives only the new segment's peaks. Copies already acquired by the reader cannot be withdrawn. Stop audio processing for DCK1 restore and serialize the boundary with publication. The reader never touches the compressor.

```c
// Stopped audio owner. The display thread can continue polling.
int32_t status = duck_restore_stopped(fx, data, sizeof data);
if (status == PORTABLE_DSP_C_OK)
    duck_display_begin_segment(display);
```

The audio owner updates a fixed two-slot buffer without allocation, waiting or retry loops. The display acquires a slot before reading its contents. Counts are uint64_t. A window contains extrema and the latest gain, without a per-block history. Peak and gain units follow [duck_meter](#meter). After playback stops take once more to drain pending data.

[Muted WASAPI run](../../../../../../examples/sdk/effects-host/duck-display.csv) · Windows x64, LLVM-MinGW Clang 23.1.6, 48 kHz LRLR, 30 s, 810000 curve events, 3000 blocks, 1440000 frames. A separate [simulated display thread](../../../../../../examples/sdk/effects-host/ping_wasapi.cpp) requested 33 ms sleeps with one 250 ms pause. All 629 windows matched the underlying readings, longest 25 blocks. Peak DSP including publication 243.3 µs, minimum queue margin 19751.9 µs, no observed overruns, empty queues or late returns. Timing CSV stores packets. The executable checks window contents after stopping and prints the summary on stderr. Scheduling affects counts. No graphical UI or DAW timing guarantee.

[Segment start run](../../../../../../examples/sdk/effects-host/duck-segment.csv) · Same 48 kHz setup with a producer boundary at startup. 609 display reads covered 3000 blocks and 1440000 frames, longest 25 blocks. Peak DSP 284.2 µs, minimum queue margin 19713.5 µs, no observed overruns, empty queues or late returns. Actual seek and restore are outside this timing measurement. [C99 recall checks](../../../../../../examples/sdk/effects-host/embed/display.c) cover rejected and successful restores at 44.1/48 kHz, pending peaks and consecutive boundaries.

[Concurrent test](../../../../../../examples/sdk/effects-host/display_stress.cpp) checked one million synthetic publications per run, with 61 segment changes and periodic test-only rendezvous to ensure multiple handoffs. The [C99 test](../../../../../../examples/sdk/effects-host/embed/display.c) retained a single-frame peak across 65536 later readings and checked totals above 32 bits.

```sh
./build/ping_wasapi.exe --wasapi-duck-display > display.csv
python check_dense.py display.csv
./build/display_stress.exe
```
