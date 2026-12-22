# Ping Pong Delay · C ABI 1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted reading guide

[Portable DSP rc.5](README.md) · [C99](ping_insert.h) · [C99 implementation](ping_insert.c) · [Consumer](ping_consumer.c) · [WASAPI](ping_wasapi.cpp) · [Direct calls](audit_insert.py)

<a id="ja"></a>
## 日本語

ホストのステレオトラックに挿し、原音を遅らせずに左右交互の反復音を足します。公開版のC ABI 1を使うサンプルです。下記の4関数はサンプル内で定義します。処理の前に1ストリームにつき1個作成し、同時に複数のスレッドから呼ばないでください。停止中にリセットすると残響とランプが消え、Wetが50%に戻ります。シーク時に履歴を保つには先頭から移動先の直前まで出力せず再処理します。最後に破棄します。

入力は左右交互のFloat32、各値は−1〜1、入出力は同一バッファです。ブロック先頭を0としてWetを0〜1で指定します。ランプはイベント位置で第1ステップを適用し、途中で変更すると直前の値から再開します。空ブロックは状態を保持します。引数不正時は波形と履歴を保持し、内部失敗時は該当出力を破棄し停止してリセットします。フィードバックは50%固定、サイドチェーンとリミッターはありません。出力が±1を超えることがあります。末尾には必要な長さの無音を渡してください。

Windows x64のWASAPI共有出力で試験ストリームだけを消音し、処理結果をバッファに書いて送信しました。停止後に48,000、6,000フレームへ移動し、全サンプルを独立計算と比較しました。送信直前の比較で、実DAW、スピーカー、最終バッファの再生完了は未検証です。下表の時間は実測で、将来の期限を保証しません。

<a id="en"></a>
## English

Insert the example on a stereo track for alternating echoes with zero dry latency. These four local functions consume the published C ABI 1. Create one instance per stream before playback and serialize calls. Reset while stopped to clear echoes and ramps and restore 50% wet. To retain history across a seek, replay silently from zero up to but excluding the target. Destroy after stopping.

Use in-place interleaved stereo Float32 in [−1,1]. Wet events use block-relative frames and gains in [0,1]. The first step lands on the event frame. A new ramp starts from the previous sample’s value. Empty blocks preserve state. Invalid arguments preserve audio and state. On internal failure discard the output, stop and reset. Feedback is fixed at 50%. No sidechain or limiter. Output can exceed full scale. Feed zeros for the desired tail.

Windows x64 shared WASAPI muted only this stream and submitted processed buffers. After stopping, seeks to frames 48000 and 6000 rebuilt history. Every submitted sample was checked against independent arithmetic using a copy taken before release. No DAW, speaker or final drain verification. Observations do not guarantee deadlines.

<a id="es"></a>
## Español

Inserte el ejemplo en una pista estéreo para ecos alternos sin retrasar el sonido directo. Las cuatro funciones locales usan la ABI C 1 publicada. Cree una instancia por flujo y serialice las llamadas. Con el transporte detenido, reinicie para borrar ecos y rampas y volver al 50% de mezcla. Para conservar el historial procese desde cero hasta justo antes del destino sin emitir audio. Destruya la instancia al detenerse.

Use estéreo Float32 intercalado en [−1,1] en el mismo búfer. Los eventos de mezcla en [0,1] usan posiciones relativas al bloque. La rampa avanza en el cuadro del evento desde el último valor. Los bloques vacíos conservan el estado. Los argumentos inválidos conservan audio y estado. Ante un fallo interno descarte la salida, detenga y reinicie. Realimentación fija del 50%, sin cadena lateral ni limitador. La salida puede superar la escala completa. Envíe ceros para la cola.

En Windows x64 se enviaron búferes procesados por WASAPI compartido con solo este flujo silenciado. Tras detener y saltar a 48000 y 6000 se compararon todas las muestras antes de la entrega con un cálculo independiente. Sin verificación de DAW, altavoces o vaciado final ni garantía de plazos.

<a id="zh"></a>
## 简体中文

将示例插入立体声轨道，在不延迟干声的情况下添加左右交替的回声。四个本地函数使用已发布的 C ABI 1。每条流创建一个实例，串行调用。停止后重置可清除回声和渐变并恢复 50% 湿声。跳转时如需保留历史，从零静默处理到目标帧之前。停止后销毁实例。

原位处理交错双声道 Float32，输入范围为 [−1,1]。湿声事件以块起点为零，范围为 [0,1]。事件帧从前一个值走出第一步。空块保持状态。参数错误时保留音频和状态，内部失败时丢弃输出并停止、重置。反馈固定为 50%，无侧链或限幅器，输出可能超过满幅。按所需尾音长度补零。

在 Windows x64 的共享 WASAPI 上仅将测试流静音，提交处理后的缓冲区。停止后跳转到 48000 和 6000 帧，将提交前的所有样本与独立计算比较。未验证实际 DAW、扬声器或末尾缓冲区播放完成情况，也不保证处理时限。

## C99 · Windows x64 · LLVM-MinGW Clang 23.1.6

```c
int32_t ping_create(unsigned hz, size_t maximum, ping_insert **out);
int32_t ping_process(ping_insert *s, float *audio, size_t frames, size_t samples,
                     const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_reset(ping_insert *s);
void ping_destroy(ping_insert *s);
```

| Parameter | Contract |
|---|---|
| hz / maximum | 44100 or 48000 Hz / 1…65536 frames |
| frames / samples | 0…maximum / 2 × frames |
| count | 0…min(16, frames), strictly increasing offsets in [0, frames) |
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
python -B audit_insert.py "$env:DSP_SOURCE"
```

[Direct Clang build](ping-device.csv) · [CMake Release](ping-device-cmake.csv)

| 48 kHz | calls | frames per call | peak DSP µs | peak service µs | block overruns / empty queue / padding overruns |
|---|---:|---:|---:|---:|---:|
| Clang -O2 | 482 | 240–960 | 145.5 | 2003.9 | 0 / 0 / 0 |
| CMake Release | 488 | 240–480 | 552.7 | 556.8 | 0 / 0 / 0 |

DSP includes fixture input and output copies. Service spans GetBuffer through ReleaseBuffer. Compare DSP with frames / Hz and service with nonzero queued frames / Hz at entry. Empty queues are counted separately. Startup silence and stopped replay are outside these intervals. The Clang -O2 IR check follows direct calls from ping_process across the example and rc.5 source, rejects unknown calls and tests allocation, wait and indirect-call negatives. This static check covers neither the loaded DLL at runtime nor OS scheduling.
