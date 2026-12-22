# Duck insert · Portable DSP 2026.12.20-rc.5 · C ABI 1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="ja"></a>
## ステレオコンプレッサー

左右交互のFloat32は duck_process_interleaved で入力を直接上書きします。音声は2×フレーム数、キーは検出チャンネル数×フレーム数のサンプルを渡します。自己検出は NULL, 0, 0 です。キーと出力を重ねないでください。ブロック間で左右別と切り替えても検出履歴とミックスの移行は続きます。準備時の追加領域は左右別だけを使う場合も最大フレーム数×16バイトです。

ボーカルが入る間だけ伴奏の音量を下げるには、伴奏を左右の入力、ボーカルを外部キーに渡します。キーは出力に混ざりません。キーを NULL、幅を0にすると伴奏自体で検出します。左右に共通のゲインを使い、先読みはありません。下の例では圧縮音を50%混ぜると、ボーカルがある間の伴奏が元の75%になります。

音声処理の前に最大ブロック長を指定して作成します。1個のハンドルを1スレッドで順番に使い、ミックス変更はブロックの間に渡します。0で原音、1で圧縮音に64フレームかけて移ります。原音だけでも検出は続きます。停止中のリセットは検出履歴を消し、最後のしきい値と比率を保ち、目標ミックスに即座に移ります。破棄も停止中に行います。処理失敗時は出力と状態が保たれます。実DAWでの期限保証はありません。

<a id="en"></a>
## Stereo compressor

Use duck_process_interleaved for in-place LRLR Float32. Supply twice the frame count in program samples and frames times key channels in disjoint key samples. NULL, 0, 0 selects self detection. Switching layouts between blocks retains envelope and mix progression. Preparation adds 16 bytes per maximum frame even for planar-only use.

To duck music under a voice, feed the stereo music to the program inputs and the voice to the external key. The key never enters the mix. NULL with zero key channels detects the music itself. Both channels share gain with zero lookahead. In the example a 50% parallel mix leaves 75% amplitude while the voice is present.

Prepare for the maximum block before audio starts. Serialize calls on one owner. Set mix between blocks. It moves to dry (0) or compressed (1) over 64 frames. Detection continues while dry. Reset while stopped clears the envelope, keeps threshold and ratio and snaps to the target mix. Destroy while stopped. Processing failures preserve output and state. No DAW deadline guarantee.

<a id="es"></a>
## Compresor estéreo

Use duck_process_interleaved para Float32 LRLR en el mismo búfer. Pase dos muestras por trama de programa y una por canal detector y trama en memoria separada. NULL, 0, 0 activa la detección interna. Cambiar de formato entre bloques conserva la envolvente y la transición de mezcla. Se reservan 16 bytes adicionales por trama máxima incluso si solo se usan planos.

Para atenuar la música al entrar una voz, envíe la música a las entradas estéreo y la voz al detector externo. La voz no se mezcla. NULL con cero canales usa la propia música. La ganancia es común sin anticipación. En el ejemplo, una mezcla del 50% deja el 75% de amplitud durante la voz.

Prepare el bloque máximo antes del audio. Use un solo hilo por instancia. Entre bloques, elija señal directa (0) o comprimida (1). La transición dura 64 tramas y el detector sigue activo. Al parar, el reinicio borra la envolvente, conserva umbral y relación y aplica la mezcla objetivo. Destruya la instancia en reposo. Los errores conservan salida y estado. Sin garantía de plazos en DAW.

<a id="zh"></a>
## 立体声压缩器

交错 Float32 使用 duck_process_interleaved 原地处理。主输入样本数为帧数的两倍，独立检测缓冲区的样本数为帧数乘以检测通道数。NULL, 0, 0 表示自身检测。块间切换布局保留包络和混合渐变。准备时额外分配最大帧数乘以 16 字节，即使仅用分平面格式也一样。

要在人声出现时降低伴奏音量，将伴奏送入左右输入，人声送入外部检测通道。人声不会混入输出。传入 NULL 和零通道时检测伴奏本身。左右声道共用增益，无前瞻。示例中混入 50% 压缩声，人声出现时伴奏振幅为原来的 75%。

播放前按最大块长创建实例，每个实例由一个线程顺序调用。块间设置混合量，经过 64 帧切换至干声（0）或压缩声（1）。干声模式仍持续检测。停止后重置会清除包络，保留阈值与压缩比，并立即应用目标混合量。停止后销毁实例。处理失败会保留输出和状态。未保证实际 DAW 的处理期限。

## [C99](duck_insert.h) · [Implementation](duck_insert.c) · [Consumer](embed/duck.c)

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

## [Verification](ping_wasapi.cpp) · [Timing CSV](duck.csv)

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

Windows x64 · LLVM-MinGW Clang 23.1.6. Offline 44.1/48 kHz, self/mono/stereo, reset, replay, mix, rejected input and split envelope. Planar · Muted WASAPI MMCSS Audio 48 kHz, one 30 s run, mono key, 50% mix, zero attack/release, 3000 × 480 frames, 810000 curve events, exact stereo PCM. Peak DSP including host copies 293.1 µs, minimum queue margin 19702.1 µs, zero block overruns, empty queues or late releases. [Static direct-call check](audit_insert.py) covers source paths, excludes runtime log/exp implementations, loaded binaries and scheduling.

[LRLR timing CSV](duck-lr.csv) · Windows x64, muted WASAPI MMCSS Audio, 48 kHz, mono key, 50% mix, zero attack/release. Separate 30 s run, 3000 × 480 frames, 810000 curve events, exact PCM, peak 335.0 µs including copies, minimum queue margin 19660.3 µs, zero block overruns, empty queues or late releases. Offline [layout comparison](embed/duck.c) at 44.1/48 kHz with self, mono and stereo keys compared 9 planar + 68 LRLR + 51 planar frames against 128 planar frames, with a mix ramp, attack/release and curve changes at frames 9 and 76. Invalid lengths, overlap and nonfinite key samples rejected before output commit.
