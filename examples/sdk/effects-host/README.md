# Portable DSP · WASAPI

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted reading guide

[Portable DSP 2026.12.20-rc.5 ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/portable-dsp-v2026.12.20-rc.5/portable-dsp-2026.12.20-rc.5-3c28cec634e9.zip) · [SHA-256](../../../docs/releases/receipts/portable-dsp-v2026.12.20-rc.5.json)

<a id="ja"></a>
## ゲインとラウドネスの再生試験

公開版の静的ライブラリを使う独立したC++17ホストです。ゲイン変更をフレーム単位で適用し、1、7、64、127、257、512フレームの順でパケットを分割します。最後のブロックは残りの長さに合わせます。オフラインでは44.1/48 kHzでリセットして曲頭から再生し、変更を1件落とした対照で差を検出します。ゲインは別計算の波形と全サンプルを比較し、メーターは同じSDKに分割前のパケットを渡した結果と照合します。

Windows x64、Clang 23.1.6、WASAPI共有出力、48 kHz。デバイスには無音だけを送ります。通常の5秒分で497パケットを2988ブロックに分けました。DSP時間の99パーセンタイルは407.3 µs、最大は2433.1 µsで、各パケットの再生時間以内でした。一方、前回の供給完了から次の通知を受けるまで約33.05 ms空き、キューが1回空になりました。容量は30 msです。遅延試験では1秒経過後にホスト側で意図的に供給を止め、約134.36 ms後に空のキューを検出しました。通知間隔には待機とOSのスケジューリングが含まれます。原因、欠落フレーム数、聴感、実DAWの処理期限は判定できません。

<a id="en"></a>
## Gain and loudness playback probe

This C++17 reference host links the public static library. Frame-based gain events run across repeating 1, 7, 64, 127, 257 and 512 frame blocks clipped at packet ends. Offline replay resets to the start at 44.1/48 kHz and detects an omitted event. Every sample is checked against independently calculated gain. Meter readings are checked against the same SDK processing unsplit packets.

Windows x64, Clang 23.1.6, shared WASAPI at 48 kHz. Only silence reaches the endpoint. The normal five seconds of source audio used 497 packets and 2988 blocks. DSP p99 was 407.3 µs and maximum 2433.1 µs, always within packet duration. The queue was empty once after a 33.05 ms gap between release and the next serviced notification. Capacity was 30 ms. The delayed run intentionally paused supply after one source second and observed empty padding after 134.36 ms. Gaps include waiting and scheduling. These observations cannot identify the cause, missing frames, audible glitches or DAW deadline compliance.

<a id="es"></a>
## Prueba de ganancia y sonoridad

Este anfitrión C++17 enlaza la biblioteca estática publicada. Aplica eventos por fotograma en bloques de 1, 7, 64, 127, 257 y 512, recortados al final de cada paquete. La prueba sin conexión a 44,1/48 kHz reinicia desde el principio y detecta un evento omitido. Cada muestra se compara con una ganancia calculada por separado. El medidor se compara con el mismo SDK sin subdividir los paquetes.

Windows x64, Clang 23.1.6, WASAPI compartido a 48 kHz. Solo se envía silencio. En cinco segundos de audio se procesaron 497 paquetes en 2988 bloques. El percentil 99 fue 407,3 µs y el máximo 2433,1 µs, dentro de la duración del paquete. La cola de 30 ms se vació una vez tras un intervalo de 33,05 ms. Una pausa deliberada tras el primer segundo dejó la cola vacía tras 134,36 ms. El intervalo incluye espera y planificación. No determina la causa, fotogramas perdidos, sonido ni plazos de una DAW.

<a id="zh"></a>
## 增益与响度播放测试

独立 C++17 宿主链接公开静态库。按帧应用增益事件，依次以 1、7、64、127、257、512 帧分块，在包末截短。离线测试在 44.1/48 kHz 下重置并从头播放，能检测缺失事件。逐样本与独立计算的增益比较。响度读数与同一 SDK 不拆包时的结果比较。

Windows x64，Clang 23.1.6，WASAPI 共享模式 48 kHz。设备仅收到静音。正常五秒源音频共 497 包、2988 块。DSP 时间第 99 百分位为 407.3 µs，最大 2433.1 µs，均在包时长内。容量 30 ms 的队列在一次 33.05 ms 的供给间隔后为空。延迟对照在一秒后故意暂停供给，134.36 ms 后检测到空队列。间隔包含等待及系统调度，不能判断原因、丢帧数、听感或 DAW 期限。

[host.cpp](host.cpp) · [check.py](check.py) · [normal.csv](normal.csv) · [delayed.csv](delayed.csv)

```text
ReleaseBuffer            next service
0 ms ├──────────────┤ 30 ms capacity
     ├────────────────┤ 33.05 ms normal
     ├──────────────────────────────────────────────────────────────────┤ 134.36 ms delayed
```

Windows x64 · LLVM-MinGW · PowerShell 7 · Python 3 · Ninja
($env:DSP_SOURCE = extracted Portable DSP root, working directory = examples/sdk/effects-host)

```powershell
cmake -G Ninja -S "$env:DSP_SOURCE" -B build -DCMAKE_CXX_COMPILER=clang++ -DCMAKE_BUILD_TYPE=Release
cmake --build build
cmake --install build --prefix "$PWD/install"
clang++ -std=c++17 -O2 -static -Iinstall/include host.cpp install/lib/libportable_dsp.a -lole32 -luuid -o host.exe
./host.exe
./host.exe --wasapi > run.csv
./host.exe --delayed > control.csv
python check.py run.csv control.csv
python -B test_check.py
```
