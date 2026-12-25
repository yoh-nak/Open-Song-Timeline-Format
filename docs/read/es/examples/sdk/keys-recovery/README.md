# Keys · 供給停止後に演奏位置を合わせる

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/keys-recovery/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/keys-recovery/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/keys-recovery/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/keys-recovery/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted reading guide

<a id="ja"></a>
## 日本語

この C++17 参考例は [Keys 0.26.0-rc.1 の公開 ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/instrument-dsp-v0.26.0-rc.1/instrument-dsp-0.26.0-rc.1-5c0e0eaa9173.zip) に対する独立したホストです。音声が届かなかった区間も曲の時計が進み、正確な再開フレームとその間の全 MIDI がホストに残っている場合を扱います。停止とリセットを伴う曲頭からの再生には既存の KeysHost::stop と start を使います。

```mermaid
flowchart LR
  A[0 ～ 21999 通常出力] --> B[22000 ～ 26319 無音]
  B --> C[26320 から出力再開]
  B --> D[ペダル解除とベース交代を処理]
  D --> C
```

図の区間は 48 kHz で 90 ms です。[試聴用スクリプト](../../../../../../examples/sdk/keys-recovery/listen.py) は中断なしの 1.5 秒、0.25 秒の間、欠落を残した 1.5 秒を連結します。後半の約 2.208～2.298 秒が欠落です。先頭と末尾の波形を比較してから WAV を作ります。欠落そのものや境界のクリックは修復しません。

[ホスト実装](../../../../../../examples/sdk/keys-recovery/timeline.hpp) の呼び出し順は次のとおりです。

1. bool Timeline::prepare(const KeysHost& initial, std::size_t block, Frame duration, const std::vector<Message>& score) は状態の照合済み音源を先頭から開始し、イベント列をコピーします。Frame は曲頭からの符号なし 64 ビットのフレーム数。block は 1～512 で音源の設定以内、duration は正。Message::at は昇順（同時刻可）で duration 未満、内部の event.frame は 0 にします。
2. Result render(Frame at, float* left, float* right, std::size_t n) は position() と同じ位置から n フレームを左右別に出力します。有効な出力先と 1～512 の長さを渡した場合、時刻ずれや処理失敗では無音を返します。ポインターや長さ自体が無効な場合は書き込みません。
3. 欠落が判明したら処理を排他し、制御スレッドで Result recover(Frame target) を呼びます。現在位置以上かつ終端以下、差は最大 8192 フレーム。現在位置から target の直前までを一時音源で処理します。すべて成功したときだけ位置と状態を更新します。target と同時刻のイベントは次の render で処理します。出力キューが空という情報だけでは欠落フレーム数は確定できません。
4. ok なら target から再開します。unprepared、wrongPosition、outOfRange、tooManyEvents（処理単位で 64 件超過）、rejected（音源側の拒否）では位置を維持します。イベント履歴が不完全な場合や上限を超えた場合は、正しい状態を再構築するまで出力再開を見合わせます。

### 検証結果

Windows 11 x64、Visual Studio 2022 /O2、通常版、48 kHz、ステレオ float32。公開 ZIP の save_host.cpp が出力した 72000 フレームと同じ KeysState 1、20 個の MIDI メッセージを使用しました。[テスト](../../../../../../examples/sdk/keys-recovery/recovery.cpp) は無音区間外の全サンプルを左右別に照合します。許容差は同じビルド環境で 0 です。

|ブロック長|欠落条件|復旧処理の最大観測時間 µs|
|---:|---:|---:|
|64|9|2737.5|
|127|9|6242.9|
|480|9|6148.5|
|512|9|6863.5|

欠落は開始を含み終端を含みません。0–63、63–127、126–512、512–513、11000–15320、18017–24000、22000–26320、29999–36217、52000–60192 をそれぞれ単独で検証しました。復帰後の合計 1,938,944 フレームで最大絶対誤差 0。22000～26319 のイベントを除いた対照は復帰直後の左 480 フレームで最大差 0.125715 でした。遅れて届くブロック、不正チャンネル、イベント過多、上限超過、失敗時の状態維持も確認しました。

各時間は 9 回中の最大値で、デバイス待ちを含まない単発の観測です。リアルタイム期限や市販 DAW、実デバイスでの復旧を保証しません。音源の版、状態形式、SDK の公開 API は変更していません。

<a id="en"></a>
## English

The host knows the exact song frame to resume and retains every event. The diagram shows a 90 ms output gap starting at frame 22000. Replay the missing interval without output, including pedal release and bass changes, then resume at 26320. The missing sound stays silent. Run recover off the audio thread with callbacks suspended. All 36 offline cases matched the uninterrupted reference after resumption. No device deadline or DAW qualification is implied.

<a id="es"></a>
## Español

El anfitrión conoce la posición de reanudación y conserva todos los eventos. El diagrama muestra un hueco de 90 ms desde el fotograma 22000. Con la salida suspendida se procesan el pedal y el cambio de bajo, y la reproducción se reanuda en 26320. El hueco permanece en silencio. Ejecute recover fuera del hilo de audio. Los 36 casos sin conexión coincidieron con la referencia tras la reanudación. No se garantiza el tiempo real ni la compatibilidad con un DAW.

<a id="zh"></a>
## 简体中文

宿主必须知道恢复播放的准确帧位置并保留全部事件。图中从第 22000 帧起缺失 90 毫秒。暂停音频回调后，在控制线程调用 recover，处理缺失区间的踏板释放和低音变化，从第 26320 帧恢复。缺失的声音仍为静音。36 组离线测试恢复后的波形均与连续播放一致。尚未验证设备实时期限和商用 DAW 兼容性。

## Build and replay

Extract the public ZIP into a fresh directory. Copy timeline.hpp, fixture.hpp, recovery.cpp, clock_recovery.cpp and listen.py alongside save_host.cpp. Run in the Visual Studio 2022 x64 developer prompt. These commands overwrite local test outputs.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 save_host.cpp && save_host.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 recovery.cpp && recovery.exe
python listen.py
```

ZIP SHA-256 · `7eb4147a197077413ed9d02bbaf76bac73cfda30b51b35d9d377253fdf65c4f1`

original.f32 SHA-256 · `9afeb79270d927d68b0524fab4fab2f539535a566d970174e3c38dde79a2f376`

## Windows · WASAPI · [clock_recovery.cpp](../../../../../../examples/sdk/keys-recovery/clock_recovery.cpp)

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 clock_recovery.cpp && clock_recovery.exe
```

Windows 11 x64 · MSVC 2022 · shared stereo float32 · 48000 Hz · DSP 480 frames · queue 1440 frames · [fixture.hpp](../../../../../../examples/sdk/keys-recovery/fixture.hpp) · 20 MIDI events · 72000 frames · 4 runs per row

| Sleep request (ms) | Device delta (frames), runs 1–4 | Song resume (frames), runs 1–4 |
|---:|---|---|
|30|1440, 1440, 1440, 1440|23440, 23440, 23440, 23440|
|60|3360, 2880, 2880, 3360|25360, 24880, 24880, 25360|
|90|4800, 4800, 4320, 4800|26800, 26800, 26320, 26800|

**日本語**　save_host.exe 実行後に上記を実行します。初回はキュー残量 0 でもストリーム位置が 5240 / 11520 tick でした。修正後は残量 0 と末尾到達（384000 tick/s で 11520 tick）の両方を待ち、その時点を曲の 22000 フレームに割り当てます。ストリーム位置が末尾に留まる間の IAudioClock2::GetDevicePosition の差を加算し、停止中に recover、Reset、再充填、再始動を行います。時計の停止、逆行、8192 フレーム超過は拒否します。12 回の再開後の計 563040 ステレオフレームは許容差 0 で一致しました。デバイスには無音のみを送り、波形はメモリ上で比較しました。検出前と復旧作業中の時間は含めず、実際の音切れ全長、可聴出力、処理期限は未検証です。

**English** · Run after save_host.exe. Anchor song frame 22000 only once padding is zero and the stream reaches its end. Add the device frame delta while the stream stays at the end. Stop, recover, reset, refill and restart. Reject stalled, reversed or over-8192-frame device intervals. All 563040 stereo suffix frames matched exactly across 12 trials. The device received silence. In-memory comparison excludes time before detection and during recovery. Total dropout duration, audible output and deadlines remain unverified.

**Español** · Ejecute después de save_host.exe. Al vaciarse la cola y llegar el flujo al final, fije el fotograma 22000 y sume el avance del dispositivo mientras el flujo permanece al final. Detenga, recupere, reinicie, rellene y reanude. Se rechazan intervalos nulos, negativos o superiores a 8192 fotogramas. Los 563040 fotogramas estéreo posteriores coincidieron exactamente en 12 pruebas en memoria. El dispositivo recibió silencio. Se excluyen la demora de detección y la recuperación. No se verificaron la duración total del corte, el sonido audible ni los plazos.

**简体中文** · 先运行 save_host.exe。队列清空且流位置到达末尾后，将曲目位置设为 22000 帧。流位置保持不变时，加上设备帧位置之差。停止、恢复状态、重置、重新填充并启动。拒绝停滞、倒退或超过 8192 帧的区间。12 次试验中，恢复后的 563040 个立体声帧在内存中完全一致。设备只接收静音。未计入检测前及恢复期间的时间，未验证中断总时长、实际声音和实时期限。

## Restart timing · Windows 11 x64

[30 trials](../../../../../../examples/sdk/keys-recovery/timing.tsv) · [analysis](../../../../../../examples/sdk/keys-recovery/timing.py) · [negative controls](../../../../../../examples/sdk/keys-recovery/test_timing.py)

Run after the Windows build above. Copy timing.py to the build directory. Use a fresh filename for new measurements. Run the last command in the source directory with the recorded timing.tsv.

```bat
clock_recovery.exe --timing > new.tsv
python timing.py new.tsv
python -B -m unittest test_timing
```

```mermaid
flowchart LR
 A[Last pending poll] --> B[Drain confirmed]
 B --> C[Delayed check]
 C --> D[Stop and validate]
 D --> E[Recover]
 E --> F[Reset and refill]
 F --> G[Start]
 G --> H[First positive position observed]
```

|Elapsed ms · 48000 Hz · 480 frames · 1440 queued|Median|p99|Max|
|---|---:|---:|---:|
|Drain observation window A–B|15.808|123.784|123.784|
|Stop and validate|1.5465|102.861|102.861|
|Recover|1.7695|6.954|6.954|
|Reset, compare and refill|0.6735|5.030|5.030|
|Start call|0.6655|58.429|58.429|
|Start entry to observed progress G–H|24.7835|58.430|58.430|
|Delayed check to observed progress C–H|31.5025|168.622|168.622|
|Confirmed drain to observed progress B–H|99.9465|329.884|329.884|

|Injected wait ms · 10 each|Median lower bound B–C ms|Median upper bound A–C ms|
|---:|---:|---:|
|30|36.717|54.5545|
|60|65.5555|81.9675|
|90|99.379|117.8605|

**日本語**　連続する steady_clock の経過時間を A からの µs で記録します。A は末尾未到達を最後に観測した照会の開始、B は空かつ末尾の確認、C は意図的に待った後の再確認です。検出遅れの上下限はこの模擬条件だけに適用します。H は再始動後に正の位置を初めて観測した時点です。Sleep(1) による照会では 30 回中 2 回で H が末尾確認と同時でした。各行は重複を含み、30 件の最近順位法の p99 は最大値と同じです。再開位置には従来どおりデバイス時計の差だけを使い、復旧中は曲を止めます。再開後 1395360 ステレオフレームは許容差 0 で一致。無音試験で、実際の発音復帰時刻や CPU 使用時間、期限適合は示しません。

**English** · Microseconds from the last pending poll start A use a continuous steady_clock. B confirms drain. C rechecks after an injected wait. Detection bounds apply only to that simulated delay. H includes polling latency and coincided with the end in 2 of 30 trials. Rows overlap. Nearest-rank p99 equals the maximum. The song advances by device delta only and pauses during recovery. All 1395360 stereo suffix frames matched exactly. Silent elapsed-time probe only. Audible onset, CPU time and deadlines are unmeasured.

**Español** · El reloj continuo mide µs desde el inicio de la última consulta pendiente A. B confirma el vaciado y C lo comprueba tras una espera simulada. Los límites solo describen esa demora. H incluye el sondeo y coincidió con el final en 2 de 30 pruebas. Los intervalos se superponen y p99 por rango más próximo coincide con el máximo. La canción avanza según el dispositivo y se pausa durante la recuperación. Coincidieron los 1395360 fotogramas estéreo posteriores. Prueba silenciosa sin medir el inicio audible, el tiempo de CPU ni los plazos.

**简体中文** · 连续时钟从最后一次未播放完的查询开始时刻 A 起计微秒。B 确认播放完毕，C 在人为等待后复查。检测延迟上下界仅适用于该模拟。H 包含轮询延迟，30 次中有 2 次首次观察到进度时已到末尾。各行区间有重叠，最近秩法 p99 等于最大值。曲目仅按设备帧差推进，恢复期间暂停。恢复后的 1395360 个立体声帧完全一致。静音测试未测量实际发声时刻、CPU 时间或实时期限。

<a id="event-comparison"></a>
## WASAPI · Event vs polling

[60 measurements](../../../../../../examples/sdk/keys-recovery/compare.tsv) · [paired analysis](../../../../../../examples/sdk/keys-recovery/compare.py) · [tests](../../../../../../examples/sdk/keys-recovery/test_compare.py)

Use the Windows build above with the same state, MIDI and original.f32. Copy compare.py and timing.py to the build directory. Run in cmd.exe. Keep the recorded files in the source directory for the last command.

```bat
clock_recovery.exe --compare > paired.tsv
python -B compare.py paired.tsv
python -B -m unittest test_timing test_compare
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · shared float32 stereo · 48000 Hz · DSP 480 frames · queue 1440 frames · 384000 ticks/s

|Metric · diagram above|Sleep(1) median|Event median|Sleep(1) p99 / max|Event p99 / max|
|---|---:|---:|---:|---:|
|Drain observation window A–B (ms)|15.973|10.0345|42.889|15.516|
|Start to first observed progress G–H (ms)|26.559|16.4845|35.079|20.147|
|Delayed check to observed progress C–H (ms)|31.4225|21.039|48.388|43.090|
|First positive stream position (frames)|543.5|2|1440|154|

**日本語**　30・60・90 ms の待機ごとに同じ出力先で両方式を続けて試し、3 条件を一巡するたびに順序を反転しました。各方式 30 件のため最近順位法の p99 は最大値と同じです。イベント方式は再始動前に古い通知を消し、通知後も残量と位置を確認します。初回と再始動の両方で通知を観測できた組だけを比較対象とし、欠けた組があれば集計全体を拒否します。G–H は 30 組中 24 組でイベント方式が短く、組ごとの差（イベント方式からポーリング方式を引いた値）の中央値は −9.428 ms でした。最初に観測した位置は 28 組で小さく、すでに末尾だったのはポーリング 1 回、イベント 0 回です。実測した欠落長は組内でも異なり、再開後は各自の位置から 1403040 / 1406400 ステレオフレームがそれぞれ許容差 0 で一致しました。無音出力での観測結果です。実際の発音遅延や期限適合は未検証です。

**English** · Each cycle pairs both modes at 30, 60 and 90 ms on the same endpoint, reversing order each cycle. The probe clears stale events and checks padding and position after notification. Analysis rejects missing wakes or incomplete pairs. With 30 trials per mode nearest-rank p99 equals max. G–H was shorter with events in 24 pairs, with median paired difference −9.428 ms. First position was lower in 28 pairs. Actual gaps varied. All 1403040 polling and 1406400 event stereo suffix frames matched their respective reference offsets exactly. Silent observations cannot establish audible latency or deadline compliance.

**Español** · Se alternó el orden de los dos métodos por ciclo de 30, 60 y 90 ms en la misma salida. Se borran avisos anteriores y se comprueban la cola y la posición. Se rechazan pares incompletos o sin avisos. Con 30 pruebas por método, p99 por rango más próximo coincide con el máximo. G–H fue menor con avisos en 24 pares y la mediana de las diferencias fue −9.428 ms. La primera posición fue menor en 28 pares. Los intervalos variaron. Coincidieron exactamente 1403040 y 1406400 fotogramas estéreo desde sus respectivas posiciones. La prueba silenciosa no verifica la latencia audible ni los plazos.

**简体中文** · 在同一设备上按 30、60、90 毫秒配对测试，每轮交换顺序。清除旧通知，收到事件后检查队列和位置。缺少通知或配对不完整时拒绝统计。每种方式 30 次，最近秩法 p99 等于最大值。事件方式在 24 组中 G–H 更短，配对差的中位数为 −9.428 毫秒，28 组首次观测的位置更靠前。实际间隔不同。轮询和事件方式分别从各自恢复位置比较了 1403040 和 1406400 个立体声帧，均完全一致。静音测试未验证实际发声延迟或实时期限。

<a id="continuous-refill"></a>
## Continuous event-driven refill

[Analysis](../../../../../../examples/sdk/keys-recovery/refill.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_refill.py) · 1440 [A](../../../../../../examples/sdk/keys-recovery/refill-1440-a.tsv) [B](../../../../../../examples/sdk/keys-recovery/refill-1440-b.tsv) · 2880 [A](../../../../../../examples/sdk/keys-recovery/refill-2880-a.tsv) [B](../../../../../../examples/sdk/keys-recovery/refill-2880-b.tsv)

After building clock_recovery.exe and running save_host.exe as above, copy refill.py into the build directory. Run in cmd.exe. Use the source directory for the final command.

```bat
clock_recovery.exe --refill > small-a.tsv
clock_recovery.exe --refill-wide > large-a.tsv
clock_recovery.exe --refill > small-b.tsv
clock_recovery.exe --refill-wide > large-b.tsv
python -B refill.py small-a.tsv large-a.tsv small-b.tsv large-b.tsv
python -B -m unittest test_timing test_compare test_refill
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · shared WASAPI float32 stereo · 48000 Hz · DSP ≤480 frames · 30/60/90 ms × 2 per row

```mermaid
flowchart LR
 A[Recover and prefill] --> B[Start]
 B --> C[Wait for event]
 C --> D[Read padding]
 D --> E[Render next frames and submit silence]
 E --> C
 D --> F[Queue empty and stream at song end]
 F --> G[Stop and compare stereo samples]
```

|Queue frames|Extra stall ms|Refills|Empty before refill|Median µs|p99 µs|Max µs|Stereo frames checked|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1440|0|566|2|144.75|1422.2|7383.8|280800|
|1440|90|562|6|137.9|1062.8|3277.8|281760|
|2880|0|551|0|139.2|1701.5|8995.6|280800|
|2880|90|520|6|137.1|2928.5|8672.8|280320|

**日本語**　デバイス時計で一度だけ演奏位置を合わせ、再始動後は通知ごとに空き容量まで補充します。残量が再び 0 でも次の未送信フレームから続けます。対照では再開から 9600 フレーム以上を送った後の最初の通知で 90 ms 待ち、12 回すべてで残量 0 を確認しました。初回充填と曲末の排出を除き、描画開始から無音パケット解放までの経過時間を集計しました。通知待ちと意図的な待機は含みません。p99 は最近順位法です。全 24 試行でストリーム末尾を確認し、停止後に左右 1123680 フレームをメモリ上で照合しました。許容差と最大絶対誤差は 0 です。容量を 30 ms から 60 ms に増やすと先読み量も増えます。残量の観測だけでは実際の音切れや再生遅延、処理期限への適合は判定できません。

**English** · Seek once using the device clock. Refill on events without skipping song frames on subsequent empty queues. The control stalls 90 ms at the first event after submitting at least 9600 frames. All 12 controls saw zero padding. Elapsed render-through-silent-release times exclude prefill, final drain and waiting. p99 uses nearest rank. All 24 trials reached stream end and matched 1123680 stereo frames exactly in memory. Doubling queue capacity from 30 to 60 ms increases lookahead. Padding observations cannot establish audible dropouts, latency or deadline compliance.

**Español** · Tras ajustar la posición una vez con el reloj del dispositivo, se rellena la cola con cada aviso sin saltar fotogramas si vuelve a vaciarse. Los 12 controles esperaron 90 ms tras enviar al menos 9600 fotogramas y observaron una cola vacía. El tiempo desde la síntesis hasta la entrega silenciosa excluye la precarga, el vaciado final y las esperas. p99 usa el rango más próximo. Las 24 pruebas alcanzaron el final y coincidieron exactamente 1123680 fotogramas estéreo en memoria. Pasar de 30 a 60 ms aumenta la anticipación. No se verificaron cortes audibles, latencia ni plazos.

**简体中文** · 按设备时钟定位一次，随后按事件补充队列。再次空队列时不跳过曲目帧。发送至少 9600 帧后，在首次通知时等待 90 毫秒，12 次对照均观测到空队列。从渲染到提交静音包的耗时不含预填、最终排空及等待。p99 使用最近秩法。24 次试验均到达流末尾，内存中 1123680 个立体声帧完全一致。容量从 30 增至 60 毫秒会增加预读量。未验证可听中断、实际延迟或实时期限。

<a id="refill-cpu"></a>
## Refill CPU and event waits

[Analysis](../../../../../../examples/sdk/keys-recovery/refill_cpu.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_refill_cpu.py) · 1440 [A](../../../../../../examples/sdk/keys-recovery/cpu-a.tsv) [D](../../../../../../examples/sdk/keys-recovery/cpu-d.tsv) [E](../../../../../../examples/sdk/keys-recovery/cpu-e.tsv) · 2880 [B](../../../../../../examples/sdk/keys-recovery/cpu-b.tsv) [C](../../../../../../examples/sdk/keys-recovery/cpu-c.tsv) [F](../../../../../../examples/sdk/keys-recovery/cpu-f.tsv) · [Uninstrumented retry](../../../../../../examples/sdk/keys-recovery/legacy-retry.tsv)

Use the same Windows build, state, events and original.f32 as above. Copy refill.py and refill_cpu.py beside the executable. In cmd.exe run the following pair three times with fresh filenames. The recorded order was small, wide, wide, small, small, wide. Run the last three commands in the source directory to check the archived data.

```bat
clock_recovery.exe --profile > small.tsv
clock_recovery.exe --profile-wide > wide.tsv
python -B refill_cpu.py small.tsv wide.tsv
python -B refill_cpu.py
python -B refill.py legacy-retry.tsv
python -B -m unittest test_timing test_compare test_refill test_refill_cpu
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · WASAPI shared stereo float32 · 48000 Hz · DSP ≤480 frames · 9 runs per row · 1683840 stereo frames matched exactly

```mermaid
flowchart LR
 A[Previous release] --> B[WaitForSingleObject]
 B --> C[Optional Sleep]
 C --> D[Read padding]
 D --> E[Render and release silent packet]
 E --> B
```

|Queue|Stall ms|Empty / refills|Wait ms median / p99 / max|Submit ms median / p99 / max|Run CPU ms total|
|---:|---:|---:|---|---|---:|
|1440|0|0 / 859|9.8704 / 15.7771 / 22.2074|0.1286 / 1.0457 / 2.1006|78.125|
|1440|90|11 / 823|9.8696 / 18.1953 / 60.1053|0.1282 / 2.6082 / 15.0242|93.75|
|2880|0|0 / 830|9.8716 / 16.044 / 20.7728|0.1305 / 1.3580 / 11.0336|93.75|
|2880|90|9 / 785|9.8736 / 14.8812 / 17.0907|0.1299 / 1.7719 / 4.6949|62.5|

**日本語**　初回充填を集計から除き、B の待機時間を補充間で合算し、C の実測値と E の処理時間を別に記録します。gap_ns は前回解放から次の描画開始までで、初回は Start も含みます。B は通常の通知待ちと再スケジュールを含むため、OS だけの遅延は特定できません。先頭行の run_ns と cpu_100ns は Start 直前から Stop 直後までの経過時間と GetThreadTimes のカーネル＋ユーザー時間です。後者は今回 15.625 ms 刻みで、0 でも処理は行われています。補充単位の QueryThreadCycleTime の差を秒に換算しません。p99 は最近順位法です。

遅延対照の全 18 回で残量 0 を観測。さらに 1440 の対照で、曲位置 67600 と 68560 の直前は補充が 0.0614 / 0.0585 ms、次の通知待ちが 33.9914 / 60.1053 ms で、いずれも 30 ms の容量を超えてから残量 0 でした。全 3297 補充でパケット長相当を超えたのは 2880 の通常試験の 1 回です。位置 59920 で 480 フレームに 11.0336 ms かかり、開始時の残量は 2400 フレーム（50 ms）でした。正の残量相当時間を超えた補充は 0 件です。実際の音切れや期限適合は判定しません。

従来の --refill は別試行で再開位置を拒否しました。時計の値は残っていないため原因は未確定です。拒否時に両位置を表示するよう変更後、再試行は完走し、通常 278 回中 2 回で残量 0 でした。前回や計測なしの枯渇原因には遡及できません。

**English** · B sums event waits between submissions, including scheduling. C and E are timed separately. The first row stores elapsed and kernel plus user time from Start through Stop. CPU readings occurred in 15.625 ms steps. Per-submit cycles are not seconds. Exclude prefill and use nearest-rank p99. All 18 stalls emptied the queue. Two additional empty observations in 1440-frame controls followed waits of 33.9914 and 60.1053 ms. One of 3297 submissions exceeded packet duration, none exceeded positive padding duration. An unprofiled run rejected the resume position for an unknown reason. A retry with rejection diagnostics saw 2/278 normal refills empty. Silent tests cannot isolate scheduler delay or establish audible dropout.

**Español** · B suma esperas de eventos incluida la planificación. C y E se miden por separado. La primera fila guarda tiempo transcurrido y CPU del hilo entre Start y Stop en pasos de CPU de 15.625 ms. Los ciclos no se convierten en segundos. Se excluye la precarga y se usa p99 por rango más próximo. Los 18 retrasos vaciaron la cola. En dos casos adicionales de control con 1440 fotogramas se esperaron 33.9914 y 60.1053 ms. Una de 3297 entregas superó la duración del paquete y ninguna superó la reserva positiva. Una ejecución sin perfil rechazó la posición sin causa determinada. Al repetir hubo 2/278 colas vacías en condiciones normales. No se aísla la demora del sistema ni se verifica el sonido audible.

**简体中文** · B 累计事件等待时间，包含调度。C 和 E 分别计时。首行记录 Start 到 Stop 的经过时间和线程内核及用户 CPU 时间。CPU 读数步长为 15.625 毫秒，不将单次周期数换算为秒。排除预填，p99 使用最近秩法。18 次人为延迟均观测到空队列。1440 帧对照中另有两次等待 33.9914 和 60.1053 毫秒后队列为空。3297 次补充中一次超过数据包时长，没有一次超过正的剩余缓存时长。未启用分析的一次试验因恢复位置被拒绝，原因未定。重试时正常补充有 2/278 次空队列。无法单独确定调度延迟或实际可听中断。

<a id="wait-position"></a>
## Device and stream positions across waits

[Analysis](../../../../../../examples/sdk/keys-recovery/observe.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_observe.py) · Observed [A](../../../../../../examples/sdk/keys-recovery/wake-a.tsv) [B](../../../../../../examples/sdk/keys-recovery/wake-b.tsv) [C](../../../../../../examples/sdk/keys-recovery/wake-c.tsv) [D](../../../../../../examples/sdk/keys-recovery/wake-d.tsv) · Baseline [A](../../../../../../examples/sdk/keys-recovery/base-a.tsv) [B](../../../../../../examples/sdk/keys-recovery/base-b.tsv) [C](../../../../../../examples/sdk/keys-recovery/base-c.tsv) [D](../../../../../../examples/sdk/keys-recovery/base-d.tsv)

Build as above with the same saved state, events and original.f32. Use cmd.exe and a fresh build folder. Copy observe.py, refill_cpu.py and refill.py to that folder. Run the last command in the source directory. The recorded order was observed A, baseline A, baseline B, observed B, observed C, baseline C, baseline D, observed D.

```bat
clock_recovery.exe --observe > small.tsv
clock_recovery.exe --refill > baseline-small.tsv
clock_recovery.exe --refill-wide > baseline-large.tsv
clock_recovery.exe --observe-wide > large.tsv
python -B observe.py small.tsv large.tsv
python -B refill.py baseline-small.tsv baseline-large.tsv
python -B -m unittest test_timing test_compare test_refill test_refill_cpu test_observe
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · shared float32 stereo · 48000 Hz · DSP ≤480 frames · 384000 stream ticks/s · 6 runs per row

```mermaid
flowchart LR
 A[Device, stream, padding] --> W[Event wait]
 W --> B[Device, stream, padding]
 B --> R[Refill or drain]
 B --> S[Control sleep 90 ms]
 S --> C[Device, stream, padding]
 C --> R
```

|Queue|Sleep ms|Waits|Wait ms median / p99 / max|Device Δ frames median / max|Stream Δ frames median / max|Empty / refills|Empty at sent end|Baseline empty / refills|
|---:|---:|---:|---|---|---|---:|---:|---:|
|1440|0|566|9.8733 / 16.1335 / 23.0623|480 / 960|474 / 1106|1 / 563|0|0 / 571|
|1440|90|567|9.8668 / 15.4678 / 17.6801|480 / 960|474 / 849|6 / 561|6|7 / 562|
|2880|0|553|9.8685 / 15.7174 / 35.3968|480 / 2880|474 / 1703|0 / 548|0|0 / 551|
|2880|90|528|9.8603 / 15.6805 / 20.6539|480 / 1920|473 / 985|6 / 520|6|6 / 519|

**日本語**　通知待ちの前後でデバイス位置、ストリーム位置、キュー残量を順に読みます。別々の照会なので同時刻の値とは限りません。待機統計には書き込まない通知を含め、意図的な停止と曲末の排出を除きます。p99 は最近順位法で、各列の最大値は別々の観測です。残量 0 は実際の補充直前だけを数えます。投入済み末尾は (at − resume) × 8 tick。通常の A では最初の待機前から残量 0 で、待機前後ともストリーム位置は 640 / 1440 フレームでした。対照の 12 回は停止後にすべて投入済み末尾に到達し、デバイスは停止中に 4320～4800 フレーム進みました。位置計測あり 1121280、なし 1125120 ステレオフレームが許容差 0 で一致。別試行で復帰位置も異なり、計測負荷の因果関係、可聴音切れ、OS 単独の遅延は判定できません。

**English** · Device, stream and padding reads are sequential. Wait statistics include wakes without writes and exclude control sleeps and final drain. Maxima are independent. Empty counts refer to actual refills. In normal A the queue was already empty before the first wait, with stream position unchanged at 640 of 1440 submitted frames. All 12 control sleeps reached the submitted end. The device advanced 4320–4800 frames during sleep. Exact stereo matches covered 1121280 observed and 1125120 baseline frames. Separate silent runs cannot isolate instrumentation effects, audible gaps or scheduler latency.

**Español** · Las lecturas del dispositivo, flujo y cola son sucesivas. Las esperas incluyen avisos sin escritura y excluyen las pausas de control y el vaciado final. Los máximos son independientes. Solo se cuenta la cola vacía antes de rellenar. En A normal ya estaba vacía antes de la primera espera, con el flujo en 640 de 1440 fotogramas. Las 12 pausas alcanzaron el final enviado y el dispositivo avanzó 4320–4800 fotogramas. Coincidieron exactamente 1121280 fotogramas estéreo con medición y 1125120 de referencia. Las pruebas silenciosas separadas no aíslan el efecto de medir, los cortes audibles ni la demora del sistema.

**简体中文** · 依次读取设备位置、流位置和队列余量。等待统计包含无写入的通知，不含人为暂停和末尾排空。各列最大值独立统计，仅在实际补充前统计空队列。正常试验 A 在第一次等待前队列已空，等待前后流位置均为已提交 1440 帧中的第 640 帧。12 次人为暂停后均达到已提交末尾，设备推进 4320～4800 帧。位置测量组 1121280 个立体声帧和基线组 1125120 个立体声帧均完全一致。分开的静音试验无法确定测量开销的影响、实际可听中断或系统调度延迟。

<a id="startup"></a>
## Restart before the first wait

[24 restarts](../../../../../../examples/sdk/keys-recovery/startup.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/startup.py) · [Separate continuous run](../../../../../../examples/sdk/keys-recovery/wake-regression.tsv) · [Tests](../../../../../../examples/sdk/keys-recovery/test_startup.py)

Use the Windows build above with the same saved state, MIDI events and original.f32. Copy startup.py into the build directory. Run in cmd.exe. Run the last two commands in the source directory.

```bat
clock_recovery.exe --startup > new-startup.tsv
python -B startup.py new-startup.tsv
python -B observe.py wake-regression.tsv
python -B -m unittest test_timing test_compare test_refill test_refill_cpu test_observe test_startup
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · shared float32 stereo · 48000 Hz · DSP ≤480 frames · 384000 ticks/s · 30 ms initial gap request · 6 runs per row

```mermaid
flowchart LR
 A[pre · full queue] --> B[Start]
 B --> C[post · first reading]
 C --> D[Optional Sleep 45 ms]
 D --> E[before · read again]
 E --> F[First notification wait]
 F --> G[after · read before refill]
```

|Queue frames|Requested hold ms|Start median / max ms|First zero at post|First zero at before|First zero at after|Submitted end reached by before|
|---:|---:|---:|---:|---:|---:|---:|
|1440|0|0.477 / 0.7423|0|0|0|0|
|1440|45|1.68965 / 33.2404|1|5|0|6|
|2880|0|0.54205 / 1.3689|0|0|0|0|
|2880|45|0.6286 / 1.3738|0|1|0|0|

**日本語**　各点でデバイス位置、ストリーム位置、残量を順次取得します。start_ns は Start 呼び出しの経過時間、to_wait_ns は復帰から初回待機開始までの照会と任意の待機を含む時間です。残量 0 を最初に観測した点を 1 回だけ数えます。通常 12 回は初回通知後まで残量がありました。23 回目は Start に 33.2404 ms を要し、意図的な待機に入る前の post ですでに残量 0、ストリーム位置は 662 / 1440 フレームでした。13 回目は before で残量 0 でも 1938 / 2880 フレームでした。24 回とも曲末まで到達し、再開後の 1161120 ステレオフレームがメモリ上で完全一致しました。

別の --observe 試験では 1440 の通常補充 276 回中 3 回で残量 0、そのうち 1 回は 66.9743 ms 待った後に投入済み末尾に達していました。起動時と演奏中は別集計です。無音での逐次照会のため、残量が変わった正確な瞬間、OS 内部の原因、実際の音切れは判定できません。

**English** · Each point reads device position, stream ticks and padding sequentially. Count only the first zero. The optional hold follows post. All 12 ordinary restarts retained padding through the first wait. Trial 23 already had zero padding at post after a 33.2404 ms Start call, at 662 of 1440 frames. Trial 13 reached zero at before with only 1938 of 2880 frames played. All 1161120 stereo suffix frames matched exactly. A separate continuous run saw zero padding in 3 of 276 ordinary refills, once at the submitted end. Silent observations cannot establish exact transition times, OS causes or audible gaps.

**Español** · En cada punto se leen en orden el dispositivo, el flujo y la cola. Solo se cuenta el primer cero. La pausa opcional sigue a post. Los 12 reinicios normales conservaron datos hasta la primera notificación. En la prueba 23, tras 33.2404 ms en Start, la cola ya estaba vacía en post con 662 de 1440 fotogramas. En la prueba 13 se vació en before con 1938 de 2880. Coincidieron los 1161120 fotogramas estéreo. En otra prueba continua hubo 3 colas vacías en 276 entregas normales y solo una alcanzó el final enviado. No se determinaron el instante exacto, la causa interna ni los cortes audibles.

**简体中文** · 各点依次读取设备位置、流位置和队列余量，只统计首次为零的时点。人为等待在 post 之后开始。12 次正常重启在首次等待结束时均有余量。第 23 次 Start 耗时 33.2404 毫秒，post 时队列已空，流位置为 662 / 1440 帧。第 13 次在 before 时队列为空，流位置为 1938 / 2880 帧。恢复后的 1161120 个立体声帧完全一致。另一组连续试验中，276 次正常补充有 3 次队列为空，仅 1 次达到已提交末尾。静音观测无法确定精确时刻、系统内部原因或可听中断。

<a id="early-refill"></a>
## First refill after restart

[16 pairs](../../../../../../examples/sdk/keys-recovery/early.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/early.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_early.py) · [Separate startup regression](../../../../../../examples/sdk/keys-recovery/startup-regression.tsv)

Use the Windows build and saved fixtures above. Copy early.py to the build directory. Run in cmd.exe. Run the last two commands in the source directory.

```bat
clock_recovery.exe --early > new-early.tsv
python -B early.py new-early.tsv
python -B startup.py startup-regression.tsv
python -B -m unittest test_timing test_compare test_refill test_refill_cpu test_observe test_startup test_early
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · shared float32 stereo · 48000 Hz · DSP ≤480 frames · 30 ms initial gap request · 4 trials per row

```mermaid
flowchart LR
 A[Start returns] --> B[Optional 15 ms delay]
 B --> C[Check padding]
 C -->|fill and space available| D[Submit free frames once]
 C -->|wait or full| E[Wait for notification]
 D --> E
 E --> F[Read padding again]
 F --> G[Refill available space]
```

|Frames|Delay ms|Policy|Early writes|Empty at check|Empty / all refills|Check to first release µs median / max|
|---:|---:|---|---:|---:|---:|---:|
|1440|0|wait|0|0|0 / 390|5239.3 / 11439.8|
|1440|0|fill|0|0|0 / 391|6788.7 / 7786.1|
|2880|0|wait|0|0|0 / 379|5904.8 / 10366.7|
|2880|0|fill|1|0|0 / 384|3372.55 / 7789.6|
|1440|15|wait|0|2|2 / 385|2288.35 / 5761.7|
|1440|15|fill|4|3|5 / 383|2559.55 / 3933.8|
|2880|15|wait|0|0|0 / 364|2320.15 / 3683.4|
|2880|15|fill|4|0|0 / 368|730.65 / 1047.8|

**日本語**　--early は初回通知を待つ wait と、空きがあれば先に 1 回補充する fill を交互に比較します。満杯なら両方式とも通知を待ちます。届いている通知は消さず、書き込み前に残量を読み直します。check_ns は Start 復帰から残量確認までで、意図的な待機を含みます。release_ns は確認終了から最初の補充完了までです。残量 0 は初回確認と全補充直前を別々に集計し、初回充填と曲末の排出を除きます。

通常時に fill が実際に先行したのは 8 回中 1 回です。初回補充前に残量 0 だった 5 件はすべて遅延対照で、最初の確認時にすでに空でした。32 試行で再開後 1544320 ステレオフレームがメモリ上で完全一致。別に --startup の 24 試行で 1158720 フレームが一致しました。各組の実測待機時間と再開位置には差があり、無音出力の少数試行です。枯渇防止や可聴遅延の改善は未確認のため、既定動作は維持します。

**English** · The paired probe alternates wait and fill. Fill submits free frames once before waiting and rechecks padding on notification. Both wait when full. Release time starts after the check, excluding any requested delay. Only 1 of 8 ordinary fill trials wrote early. All 5 empty first refills were already empty at the delayed check. All 1544320 stereo frames matched in memory, plus 1158720 in a separate startup regression. Separate silent runs with variable actual delays cannot establish dropout prevention or audible latency gains. Defaults stay unchanged.

**Español** · Se alternan wait y fill. Fill cubre el espacio libre una vez antes de esperar y vuelve a consultar la cola al recibir el aviso. Si está llena, ambos esperan. El tiempo hasta la entrega empieza tras la consulta. Solo 1 de 8 pruebas normales con fill anticipó la entrega. En los 5 casos de cola vacía antes de la primera entrega, ya estaba vacía en la consulta retrasada. Coincidieron 1544320 fotogramas estéreo y otros 1158720 en la regresión. Las pruebas silenciosas no demuestran menos cortes ni menor latencia audible. Se conserva la opción predeterminada.

**简体中文** · 交替测试 wait 和 fill。fill 在等待前补充一次空余容量，收到通知后重新查询余量。队列满时两种方式均等待。首次提交耗时从查询结束起算。8 次正常 fill 试验中仅 1 次提前补充。首次补充前队列为空的 5 次均在延迟查询时已经为空。内存中 1544320 个立体声帧完全一致，单独回归试验另有 1158720 帧一致。静音试验不能证明可防止中断或降低可听延迟。默认行为不变。

<a id="frame-pairs"></a>
## First refill at a device-frame target

[Complete B](../../../../../../examples/sdk/keys-recovery/paired-b.tsv) · [Complete C](../../../../../../examples/sdk/keys-recovery/paired-c.tsv) · [Interrupted A](../../../../../../examples/sdk/keys-recovery/paired-incomplete.tsv) · [Legacy check](../../../../../../examples/sdk/keys-recovery/early-check.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/frame_pairs.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_frame_pairs.py)

Use the Windows build and fixtures above. Copy early.py and frame_pairs.py into the build directory. In cmd.exe run the first two commands there. Run the last three in the source directory.

```bat
clock_recovery.exe --frame-pairs > new.tsv
python -B frame_pairs.py new.tsv
python -B frame_pairs.py
python -B early.py early-check.tsv
python -B -m unittest test_timing test_compare test_refill test_refill_cpu test_observe test_startup test_early test_frame_pairs
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · silent shared float32 stereo · 48000 Hz · DSP ≤480 frames · 30 ms initial gap request

```mermaid
flowchart LR
 A[Start returns] --> B[Read device origin]
 B --> C[Poll device with independent timer]
 C --> D[Read device, stream, padding, device]
 D --> E[Fill available space or wait for event]
 E --> F[First release]
```

|Queue frames|Target frames|Matched / attempted pairs|Median fill minus wait µs|
|---:|---:|---:|---:|
|1440|480|0 / 8|—|
|1440|960|1 / 8|−738.7|
|2880|480|1 / 8|−60.6|
|2880|960|2 / 8|+76.0|

**日本語**　Start 復帰後のデバイス位置を起点に、独立の高分解能タイマーで 0.5 ms ごとに照会を要求します。初回の WASAPI 通知は残します。目標到達後、残量照会の前後で両方とも目標位置だった場合に限り、隣接する 2 試行の残量と曲の再開位置を照合します。残量 0 と満杯も除外します。差は照会終了から最初の補充完了までの時間で、負なら即時補充が早かったことを示します。通知がすでに届いている場合もあり、通常運用の発音遅延は測れません。

初回 A は 25 試行完了後、次の復旧前のデバイス位置が 4800 から 16320 へ進み、差 11520 が上限 8192 を超えたため拒否しました。未完了ログ全体を比較から外しました。完走した B と C の 32 組は、目標通過 21、残量違い 6、再開位置違い 1、一致 4。即時補充が早かったのは 2 組で、4 組とも初回補充前の残量は両方式で正でした。計 3040640 ステレオフレームが基準波形と完全一致。別の --early 回帰試験は 1510240 フレーム一致。少数のため既定動作は維持します。

**English** · An independent timer requests 0.5 ms polls from the device reading after Start, preserving the first event. Both reads around the padding check must hit the target. Adjacent trials must have equal nonzero, nonfull padding and the same song resume frame. Negative differences mean faster release after the decision with fill. Run A stopped after 25 trials when a gap of 11520 exceeded 8192 frames. Exclude it entirely. Of 32 complete pairs, 21 overshot, 6 differed in padding and 1 in resume position. Fill was faster in 2 of 4 matches. All 3040640 stereo frames matched exactly. The separate legacy check matched 1510240 frames. Pending events and silent output limit interpretation. Defaults unchanged.

**Español** · Un temporizador independiente solicita lecturas cada 0.5 ms desde la posición tras Start sin consumir el aviso. Se exige el objetivo antes y después de consultar la cola, la misma reserva parcial y la misma posición de reanudación. Una diferencia negativa favorece el llenado inmediato. Se excluyó A tras 25 pruebas porque 11520 fotogramas superaron el límite de 8192. De 32 pares, 21 pasaron el objetivo, 6 diferían en la cola y 1 en la reanudación. El llenado inmediato fue más rápido en 2 de 4 pares válidos. Coincidieron 3040640 fotogramas estéreo y 1510240 en la regresión. La prueba silenciosa no mide la latencia audible. Se conserva el comportamiento predeterminado.

**简体中文** · 以 Start 返回后的设备位置为起点，独立定时器每 0.5 毫秒请求查询，保留首次通知。查询余量前后必须均命中目标，两次试验的非空非满余量及曲目恢复帧也须相同。负差值表示立即补充较快。A 完成 25 次后因间隔 11520 帧超过上限 8192 帧而停止，整份记录不参与比较。32 组中 21 组超过目标，6 组余量不同，1 组恢复位置不同。4 组符合条件，其中 2 组立即补充较快。3040640 个立体声帧完全一致，另有 1510240 帧通过回归。静音试验不衡量实际发声延迟，默认行为不变。

<a id="queue-replay"></a>
## Offline queue replay

[Trace model](../../../../../../examples/sdk/keys-recovery/queue_replay.py) · [C++ stereo check](../../../../../../examples/sdk/keys-recovery/queue_replay.cpp) · [Tests](../../../../../../examples/sdk/keys-recovery/test_queue_replay.py) · [Full histories](#wait-position) · [Initial checks](#early-refill) · [Frame targets](#frame-pairs)

Windows 11 x64 · MSVC 2022 /O2 · public Keys 0.26.0-rc.1 · 48000 Hz · stereo · DSP ≤480 frames · exact comparison

Run in the source directory with an existing build directory as described above. Replace the path in the first line. The build directory needs fixture.hpp, timeline.hpp, the public headers and save_host.cpp. Use cmd.exe in the x64 developer prompt. This overwrites test outputs in the build directory.

```bat
set "BUILD=C:\path\to\keys-build"
python -B -m unittest test_queue_replay
python -B queue_replay.py "%BUILD%\queue.txt"
copy /y queue_replay.cpp "%BUILD%\"
pushd "%BUILD%"
cl /nologo /EHsc /std:c++17 /W4 /O2 save_host.cpp && save_host.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 queue_replay.cpp && queue_replay.exe
popd
```

```mermaid
flowchart LR
 A[Recorded queue removals] --> B[Wait for first event]
 A --> C[Fill free space once]
 B --> D[Render packet sequence from saved state and MIDI]
 C --> D
 D --> E[Compare both channels with original.f32]
```

|Queue frames|Full histories|Earlier writes|Different packet sizes|Empty before writes, wait / fill|
|---:|---:|---:|---:|---:|
|1440|18|1|0|15 / 15|
|2880|12|1|0|6 / 6|

**日本語**　wake-a～d と wake-regression の全 30 履歴で、直前の補充後から次の照会までと、各待機中の残量減少を両方式に同じ順で与えます。通知待ち側は記録の全書き込み位置と長さを照合します。即時補充側は最初の待機前に空き容量を 1 回埋め、以後は通知ごとに補充します。意図的な停止と曲末の排出も再現します。初回充填後の各書き込み直前に残量 0 を数えます。即時補充が先行した 2 件も分割は同じでした。各方式 1402080、合計 2804160 ステレオフレームで許容差と最大絶対誤差は 0 でした。

別に early、early-check、paired-b、paired-c の wait 行だけを使い、初回通知までの 64 件を比較しました。確認時点で 18 件は空、36 件は一部に空き、10 件は満杯でした。下表は初回確認後に補充が瞬時に完了すると仮定し、通知直後の補充前までに追加の消費要求があった場合の試算です。要求が残量に等しい場合は残量 0 でも不足 0 です。空になった後の実際の要求量はログから復元できず、未充足フレーム数は可聴音切れの実測値ではありません。既定方式は変更しません。

|Assumed extra demand per first wait, frames|Zero after wait, wait / fill|Unserved model frames, wait / fill|
|---:|---:|---:|
|0|18 / 0|0 / 0|
|480|28 / 0|8640 / 0|
|960|41 / 4|22080 / 0|

**English** · Both policies receive identical recorded queue removals across 30 complete histories. Two earlier writes changed no packet sizes. Both had 21 empty observations before writes and matched all 2804160 stereo frames exactly in total. The separate 64 first waits include 18 queues already empty at the decision. The second table assumes instantaneous submission and extra demand before the first notification refill. Exact exhaustion leaves zero unmet demand. Demand after an empty queue is unknown. No audible dropout or deadline claim.

**Español** · Ambas políticas reciben las mismas retiradas en 30 historiales completos. Dos entregas anticipadas no cambiaron los tamaños. Ambas registraron 21 colas vacías antes de escribir y coincidieron exactamente los 2804160 fotogramas estéreo en total. En otras 64 esperas iniciales, 18 colas ya estaban vacías. La segunda tabla supone entrega instantánea y demanda adicional antes de rellenar al recibir el aviso. Agotar exactamente la cola no deja demanda pendiente. No se conoce la demanda real posterior ni se verificaron cortes audibles o plazos.

**简体中文** · 两种策略按相同顺序重放 30 份完整记录的队列消耗量。两次提前写入未改变分包。两种策略均在写入前观察到 21 次空队列，合计 2804160 个立体声帧完全一致。另有 64 次首次等待，其中 18 次在决定时已为空。第二张表假设立即完成写入，并在首次通知补充前增加消耗需求。恰好耗尽时未满足需求仍为零。队列空后实际需求未知，不能据此推断可听中断或实时期限。

<a id="timed-replay"></a>
## Timed refill replay

[Probe log](../../../../../../examples/sdk/keys-recovery/release.tsv) · [Replay](../../../../../../examples/sdk/keys-recovery/timed_replay.py) · [Boundary tests](../../../../../../examples/sdk/keys-recovery/test_timed_replay.py) · [Earlier CPU logs](#refill-cpu)

Use the Windows build and saved state, MIDI and original.f32 above. Run the first command in the build directory. Run the remaining commands in the source directory. Set BUILD to the same absolute build directory in cmd.exe.

```bat
clock_recovery.exe --release-probe > new-release.tsv
python -B timed_replay.py "%BUILD%\new-release.tsv"
python -B timed_replay.py
python -B -m unittest test_timed_replay
```

Windows 11 x64 · MSVC 2022 /O2 · public Keys 0.26.0-rc.1 · shared WASAPI silent float32 stereo · 48000 Hz · DSP ≤480 frames · 3 runs per row

```mermaid
flowchart LR
 A[Read queued frames] --> B[Render Keys]
 B --> C[Optional 35 ms sleep once]
 C --> D[Read remaining frames]
 D --> E[GetBuffer and release silence]
```

|Queue frames|Control|Refills|Already empty A|Positive A to zero D|B through D µs median / p99 / max|
|---:|---|---:|---:|---:|---:|
|1440|Normal|295|0|0|128.3 / 1486.2 / 5633.1|
|2880|Normal|280|0|0|126.65 / 3496.9 / 3944.1|
|1440|Blocked|287|1|3|128.6 / 45619.8 / 50957.1|
|2880|Blocked|275|0|2|127.8 / 46893.8 / 54101.6|

**日本語**　補充ごとに実測残量を起点にします。初回充填は除外します。開始時に空なら already_empty、残量 × 10⁹ と経過 ns × 48000 が等しければ exact、後者が大きければ late、小さければ covered です。連続的に毎秒 48000 フレーム消費すると仮定した推定です。過去の cpu-a～f の submit_ns は E までで、3297 件中 20 件は開始時から空、3277 件は covered でした。過去のログには D の実測がありません。

新しい試験は probe_ns で B から D までを測定し、残量が正から 0 になるか照合しました。対照では再開後 9600 フレーム以上を送った後、初めて残量が正の補充で描画後に一度だけ 35 ms 待ちます。表は待機を含む経過時間で、p99 は最近順位法です。6 回の待機のうち 5 回で残量が 0 になり、残る 1 回は 480 フレーム残りました。対照の別の補充 1 回は開始時から空でした。1137 件で推定と観測の分類に相違はなく、12 試行の再開後 576960 ステレオフレームが許容差 0 で一致しました。残量 0 だけでは投入済み末尾到達や実際の音切れは判定できません。D 以降の枯渇や OS の待機原因も未確認です。

**English** · Re-anchor each refill to measured padding and exclude prefill. At 48000 frames/s, compare queued frames × 10⁹ with elapsed ns × 48000. Separate initially empty, exact exhaustion, late and covered. Earlier logs through E had 20 initially empty and 3277 covered entries. The new probe measures B through D. Each control sleeps once after rendering with positive padding. Five of six sleeps reached zero and one left 480 frames. Another refill started empty. All 1137 classifications agreed with the second reading. All 576960 stereo frames matched exactly. A zero reading cannot establish audible loss or predict the interval after D.

**Español** · Se parte de la reserva medida antes de cada entrega, sin precarga. A 48000 fotogramas/s se distinguen cola ya vacía, agotamiento exacto, retraso y margen positivo. Los registros anteriores hasta E tenían 20 colas ya vacías y 3277 entregas con margen. Ahora se mide de B a D. De seis pausas tras la síntesis, cinco agotaron la cola y una dejó 480 fotogramas. Otra entrega empezó con la cola vacía. Las 1137 clasificaciones coincidieron con la segunda lectura y los 576960 fotogramas estéreo fueron idénticos. No se verificó una pérdida audible ni el intervalo posterior a D.

**简体中文** · 每次补充以实测余量为起点，排除预填。按每秒 48000 帧区分开始时已空、恰好耗尽、超时和仍有余量。以前测至 E 的记录中，20 次开始时已空，3277 次仍有余量。新试验测量 B 至 D。渲染后人为等待 6 次，5 次余量归零，1 次剩余 480 帧。另有一次补充开始时已空。1137 次分类与第二次读取一致，576960 个立体声帧完全吻合。未验证实际可听中断或 D 之后的情况。

<a id="handoff"></a>
## WASAPI buffer handoff

[Measured packets](../../../../../../examples/sdk/keys-recovery/handoff.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/handoff.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_handoff.py) · [Pre-write probe](#timed-replay)

Use the Windows build and saved fixtures above. Run the first command in the build directory in cmd.exe. Set BUILD to that directory and run the remaining commands from the source directory. The first command overwrites new-handoff.tsv.

```bat
clock_recovery.exe --handoff > new-handoff.tsv
python -B handoff.py "%BUILD%\new-handoff.tsv"
python -B handoff.py
python -B -m unittest discover -p "test_*.py"
```

Windows 11 x64 · MSVC 2022 /O2 · Keys 0.26.0-rc.1 · shared WASAPI float32 stereo · 48000 Hz · DSP ≤480 frames · 3 runs per row · elapsed µs median / nearest-rank p99 / max

```mermaid
flowchart LR
 A[Keys render] --> B[Optional control delay]
 B --> C[Read padding and stream position]
 C --> D[GetBuffer]
 D --> E[Interleave left and right]
 E --> F[ReleaseBuffer SILENT]
 F --> G[Read stream position and padding]
```

|Queue frames|Mode|Refills|A · DSP|D · GetBuffer|E · Copy|F · ReleaseBuffer|D–F total|
|---:|---|---:|---|---|---|---|---|
|1440|Normal|288|132.9 / 3802.8 / 4410.5|0.6 / 1.2 / 1.3|0.4 / 0.9 / 26.3|1.2 / 22 / 43.4|2.3 / 23.2 / 70.3|
|2880|Normal|283|132.7 / 1146.5 / 8077|0.6 / 1.3 / 72.6|0.4 / 1 / 77|1.2 / 2 / 2.1|2.4 / 3.8 / 79.7|
|1440|Blocked|281|132.5 / 942.6 / 1132.6|0.6 / 1 / 7.6|0.4 / 1.7 / 6.9|1.2 / 7.9 / 9498.8|2.2 / 16.5 / 9499.9|
|2880|Blocked|259|133.1 / 1190.2 / 2910|0.6 / 1.1 / 26.5|0.4 / 2.7 / 21.4|1.2 / 7.3 / 165.4|2.3 / 23.7 / 166.4|

**日本語**　初回充填を除き、D～F の合計は補充ごとに求めます。各列の最大値は別々の観測です。対照は前の試験と同じく描画後に 1 回だけ 35 ms 待ちます。全 1111 回で D～F はパケット長相当の時間内でした。通常 571 回では前後の残量はすべて正でした。描画から解放までの submit_ns がパケット長相当を超えた通常例は曲末の 80 フレームだけで、4.7151 ms を要し、開始時に 960 フレーム残っていました。

対照の曲位置 49840 では、その回に待機を入れず ReleaseBuffer に 9.4988 ms を要しました。480 フレームを追加して前後の残量はともに 960、ストリーム位置は 457 フレーム進みました。逐次照会で OS 待ちや計測負荷も含むため、原因や音切れは断定できません。12 試行の再開後 569760 ステレオフレームが許容差 0 で一致しました。比較対象は転送元のメモリで、デバイスには無音を指定しています。

**English** · Exclude prefill and sum D–F per refill. Each control sleeps once for 35 ms after rendering. No handoff exceeded its packet duration. All 571 normal refills had positive padding at both readings. One normal 80-frame tail took 4.7151 ms including rendering with 960 frames queued. In a control, ReleaseBuffer took 9.4988 ms on a packet without injected sleep. Both readings showed 960 frames despite adding 480, and stream position advanced 457 frames. All 569760 source stereo frames matched exactly. Silent delivery and sequential elapsed-time readings cannot identify the OS cause or establish audible dropouts.

**Español** · Se excluye la precarga y se suma D–F por entrega. Cada control espera 35 ms una vez tras la síntesis. Ninguna transferencia superó la duración del paquete. Las 571 entregas normales conservaron datos en ambas lecturas. El último paquete de 80 fotogramas tardó 4.7151 ms con síntesis y 960 en cola. En un control, ReleaseBuffer tardó 9.4988 ms sin pausa en ese paquete. La cola marcó 960 antes y después de añadir 480 y el flujo avanzó 457. Coincidieron los 569760 fotogramas estéreo de origen. La salida silenciosa y las lecturas sucesivas no determinan la causa ni los cortes audibles.

**简体中文** · 排除预填，逐次计算 D–F 总耗时。每组对照在渲染后人为等待一次 35 毫秒。全部传输耗时均未超过包时长。571 次正常补充的前后余量均为正。一次末尾 80 帧含渲染耗时 4.7151 毫秒，开始时余量为 960 帧。对照中一次未人为等待的 ReleaseBuffer 耗时 9.4988 毫秒。增加 480 帧后余量仍为 960 帧，流位置推进 457 帧。源内存的 569760 个立体声帧完全一致。静音输出和顺序读数不能确定系统原因或可听中断。

<a id="sustained"></a>
## Sustained WASAPI handoff

[Packet log](../../../../../../examples/sdk/keys-recovery/sustained.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/sustained.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_sustained.py) · [Short comparison](#handoff)

Use the Windows build and saved fixtures above. Run the first command in the build directory in cmd.exe. Set BUILD to that directory and run the remaining commands from the source directory.

```bat
clock_recovery.exe --sustained > new-sustained.tsv
python -B sustained.py "%BUILD%\new-sustained.tsv"
python -B sustained.py
python -B -m unittest discover -p "test_*.py"
```

Windows 11 x64 · MSVC 2022 /O2 · public Keys 0.26.0-rc.1 · shared WASAPI silent float32 stereo · 48000 Hz · DSP ≤480 frames · two runs per row · ReleaseBuffer elapsed µs · nearest-rank p99

```mermaid
flowchart LR
 A[20 MIDI events × 11] --> B[Continuous offline render · 127 frames]
 A --> C[Recover once and stream · up to 480 frames]
 C --> D[Measure each silent handoff]
 B --> E[Compare stereo source samples]
 D --> E
```

|Queue frames|Mode|Refills|Median µs|p99 µs|Max µs|Empty at entry|Positive to zero before GetBuffer|
|---:|---|---:|---:|---:|---:|---:|---:|
|1440|Normal|3186|1.2|3.3|130.4|4|1|
|2880|Normal|3180|1.2|3.1|163.2|0|0|
|1440|Blocked|3192|1.2|3.2|101.4|1|2|
|2880|Blocked|3174|1.1|3.2|627.5|0|0|

**日本語**　保存した 20 イベントを 72000 フレーム間隔で 11 回並べ、境界で音源をリセットせずに描画します。127 フレーム単位のオフライン基準の先頭を original.f32 と照合し、再開後は約 16 秒ずつ計 8 回、転送元の左右 6147040 フレームが基準と完全一致しました。初回充填を除き、対照は各試行で描画後に 1 回だけ 35 ms 待ちます。1 試行の記録上限は初回充填込み 65536 件です。

ReleaseBuffer は 12732 回すべて 1 ms 未満で、前回の 9.4988 ms は再現しませんでした。通常試験の 1 本目、曲位置 475120 の 480 フレームでは、描画区間の経過時間が 28.5481 ms で残量は 960 から 0 になり、転送直前にストリーム位置が投入済み末尾に達しました。この回の解放は 1.9 µs です。通常時のほかの 4 件は補充開始時から残量 0 で、うち 1 件が転送直前に末尾に達していました。経過時間はスレッドの待機を含み得ます。無音出力のため、CPU 実行時間、可聴音切れや他のホストでの適合は判定できません。

**English** · Repeat the 20 events eleven times without resetting. Check the first phrase of the 127-frame offline control against original.f32. All 6147040 stereo source frames after recovery matched across eight runs of about 16 seconds. Exclude prefill. Each blocked run pauses once for 35 ms after rendering. All 12732 releases took less than 1 ms. At song frame 475120 in run 1, rendering elapsed time was 28.5481 ms, padding dropped from 960 to zero and the stream reached the submitted end. Release took 1.9 µs. Silent wall-time measurements cannot establish thread CPU time, audible loss or DAW support.

**Español** · Los 20 eventos se repiten once veces sin reiniciar el motor. Se coteja la primera frase de la referencia de 127 fotogramas con original.f32. Coincidieron 6147040 fotogramas estéreo de origen en ocho pruebas de unos 16 segundos. Se excluye la precarga. Cada control espera 35 ms una vez tras la síntesis. Las 12732 liberaciones duraron menos de 1 ms. En el fotograma 475120 transcurrieron 28.5481 ms durante la síntesis, la reserva pasó de 960 a cero y el flujo llegó al final enviado. La liberación duró 1.9 µs. La prueba silenciosa no determina el tiempo de CPU, los cortes audibles ni la compatibilidad con un DAW.

**简体中文** · 20 个事件连续重复 11 次，不重置音源。以 127 帧为单位生成离线基准，并与 original.f32 核对首段。8 次试验每次约 16 秒，恢复后的 6147040 个立体声源帧全部一致。排除预填，每次对照在渲染后等待一次 35 毫秒。12732 次释放均低于 1 毫秒。在曲目第 475120 帧，渲染区间耗时 28.5481 毫秒，余量从 960 降至零，流位置到达已提交末尾。释放耗时 1.9 微秒。静音测试无法确定 CPU 执行时间、可听中断或 DAW 兼容性。

<a id="render-cycles"></a>
## Keys render cycles at song frame 475120

[Original interval](#sustained) · [Replay](../../../../../../examples/sdk/keys-recovery/focus.tsv) · [WASAPI](../../../../../../examples/sdk/keys-recovery/cycles.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/render_cycles.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_render_cycles.py)

Windows 11 x64 · instrument-dsp-v0.26.0-rc.1 · 48 kHz stereo · 480 frames = 10 ms. Use the build and saved fixtures above. Run the executable in the build folder, then run Python from this source folder. Omit the folder argument to analyze the archived measurements.

```bat
set "BUILD=%CD%"
clock_recovery.exe --focus > focus.tsv
clock_recovery.exe --render-cycles > cycles.tsv
python -B render_cycles.py "%BUILD%"
python -B -m unittest discover -p "test_*.py"
```

```mermaid
flowchart LR
 A[Recover at 23440] --> B[Save nine pre-block states]
 B --> C[Copy one state]
 C --> D[Measure 480 frames]
 D --> E[Compare both channels with 127-frame control]
 A --> F[Eight silent runs with variable refills]
 F --> E
```

Block counts, timing and cycles cover 480-frame blocks only. Queue observations cover all refill lengths. Prefill is excluded throughout. Each triple is median / p99 / maximum. Queue capacity is in frames. The last two columns distinguish an empty queue at entry from a positive queue falling to zero before GetBuffer.

|Queue / mode|Blocks|Thread cycles|Elapsed µs|>10 ms|Empty at entry|Drained|
|---|---:|---|---|---:|---:|---:|
|Offline 475120|225|384258 / 549652 / 593644|114.9 / 914.6 / 3179.0|0|—|—|
|1440 normal|3169|464504 / 906362 / 1261170|145.6 / 1113.7 / 82896.6|2|1|2|
|1440 blocked|3158|467620 / 911736 / 1267132|147.1 / 860.0 / 7018.1|0|5|2|
|2880 normal|3152|468351 / 891900 / 1031484|148.7 / 2744.7 / 5275.6|0|2|0|
|2880 blocked|3091|462388 / 901826 / 1243764|144.9 / 1694.1 / 37425.6|1|0|2|

**日本語**　前回の 28.5481 ms を調べるため、曲位置 475120 と前後各 4 ブロックの直前状態を複製し、順番をずらして各 225 回描画しました。複製と左右の完全一致検査は計測外です。全 2025 回が 10 ms 以内で、各周の対象サイクル数を周囲 8 件の中央値で割った比の中央値は 1.013 でした。無音連続再生 8 回でも対象は 130.1～137.4 µs、転送元の計 6137920 ステレオフレームが基準と一致しました。

通常時の曲位置 648880 と 727600 で 82.8966 ms と 20.6272 ms を要し、残量は各 960 から 0 に低下しました。対照の 742000 は 37.4256 ms で 2400 から 480 に低下しました。3 件のサイクル数は順に 710628、627240、815572 で各条件の p99 以下でした。描画前後の QueryThreadCycleTime は転送と対照の 35 ms 待機を除きます。CPU 実行時間への換算、OS 待ちの特定、可聴音切れや他社ホストへの適合判定はできません。

**English** · Rotate nine saved states through 225 passes. Copy and exact stereo checks are outside timing. All 2025 renders stayed within 10 ms. The median ratio to the eight neighbors was 1.013. Eight silent runs matched 6137920 source frames. Frame 475120 took 130.1–137.4 µs. At 648880 and 727600 the normal queue emptied. At 742000 the control retained 480 frames. All three late renders used fewer cycles than their group p99. Counters exclude transfer and the 35 ms control pause. Neither CPU duration, OS wait, audible loss nor DAW support is established.

**Español** · Se alternaron nueve estados durante 225 rondas. La copia y la comparación estéreo exacta se hicieron fuera de la medición. Las 2025 síntesis quedaron dentro de 10 ms. La mediana de la razón respecto a los ocho vecinos fue 1.013. Coincidieron 6137920 fotogramas de origen en ocho pruebas silenciosas. El fotograma 475120 tardó 130.1–137.4 µs. La cola se agotó en 648880 y 727600. En 742000 quedaron 480 fotogramas de control. Los tres retrasos quedaron por debajo del p99 de ciclos de su grupo. Se excluyen la transferencia y la pausa de 35 ms. No se determina el tiempo de CPU, la espera del sistema, los cortes audibles ni la compatibilidad con un DAW.

**简体中文** · 轮换九个状态，共 225 轮。复制和双声道逐样本核对均在计时之外。2025 次渲染均未超过 10 毫秒。目标与周围八段周期数中位数之比的中位数为 1.013。八次静音试验共 6137920 个立体声源帧完全一致。第 475120 帧耗时 130.1–137.4 微秒。正常播放在 648880 和 727600 处队列耗尽，对照在 742000 处还剩 480 帧。三次超时的周期数均低于各组 p99。计数不包括传输和 35 毫秒对照等待。无法据此确定 CPU 执行时间、系统等待、可听中断或 DAW 兼容性。

<a id="scheduler"></a>
## Keys render windows and scheduler switches

[Measured windows](../../../../../../examples/sdk/keys-recovery/scheduler.tsv) · [Optional ETW consumer](../../../../../../examples/sdk/keys-recovery/switch_trace.cpp) · [Analysis](../../../../../../examples/sdk/keys-recovery/scheduler.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_scheduler.py) · [Cycle measurements](#render-cycles)

Use the preceding Windows build with the same saved state and MIDI. In a fresh build folder, copy switch_trace.cpp alongside clock_recovery.cpp and set SRC to the absolute example source directory. Use cmd.exe with MSVC x64. The second pair of commands requires permission to start a system logger. Run in a separate empty output location with the fixture files, or use a new build folder for each capture. Only analyze a successful capture.

```bat
clock_recovery.exe --scheduler > scheduler.tsv && python -B "%SRC%\scheduler.py" scheduler.tsv
cl /nologo /EHsc /std:c++17 /W4 /O2 /DKEYS_SWITCH_TRACE clock_recovery.cpp switch_trace.cpp /Fe:switch_trace.exe
switch_trace.exe > traced.tsv && python -B "%SRC%\scheduler.py" traced.tsv switches.tsv
```

```mermaid
flowchart LR
 A[QPC begin] --> B[Thread cycles and DSP elapsed]
 B --> C[QPC end]
 C --> D[Control pause and buffer transfer]
 E[Same thread CSwitch out and in] --> F[Sum off-CPU ticks inside window]
 A --> F
 C --> F
```

Windows 11 x64 · instrument-dsp-v0.26.0-rc.1 · 48 kHz stereo · 480-frame refills only, excluding prefill. DSP elapsed time in µs, threshold strictly above 10 ms. The outer QPC window includes cycle probes. ETW was unavailable in this run.

|Queue frames|Mode|Blocks|Median|p99|Max|Late|
|---:|---|---:|---:|---:|---:|---:|
|1440|Normal|3175|139.8|1246.8|35762.7|1|
|2880|Normal|3145|141.6|782.8|29646.0|1|
|1440|Blocked|3173|142.7|853.9|12627.5|1|
|2880|Blocked|3111|135.7|1707.1|44141.5|3|

**日本語**　8 回の無音再生で転送元の 6142240 ステレオフレームが 127 フレーム単位の基準と完全一致しました。通常時は曲位置 304720 で残量が 960 から 0、675280 で 2400 から 960 に低下しました。対照の 35 ms 待機と転送は計測外です。専用の ETW セッションが切り替えを受信し、描画スレッドの記録だけを保存する設計です。今回は StartTrace がエラー 5 で拒否され、実測できたのは描画区間までです。切り替えの集計は合成データで検証しました。実行割当時間には割り込みが含まれ得ます。非実行時間には実行可能なまま待った時間も含みます。可聴音切れや DAW 適合は未確認です。

**English** · Eight silent runs matched 6142240 stereo source frames. At 304720 the normal queue emptied. At 675280 it retained 960 frames. Transfer and the 35 ms pause are outside timing. The optional system logger filters switches to this thread before storage. StartTrace returned access denied (5). Only synthetic switches were tested. Scheduled time can include interrupts and off-CPU time includes ready delays. Audible output and DAW support remain unverified.

**Español** · Ocho pruebas silenciosas reprodujeron exactamente 6142240 fotogramas estéreo de origen. La cola normal se agotó en 304720 y conservó 960 fotogramas en 675280. Se excluyen la transferencia y la pausa de 35 ms. El registro opcional guarda solo los cambios del hilo de síntesis. StartTrace denegó el acceso (5). La correlación solo se probó con datos sintéticos. El tiempo asignado puede incluir interrupciones y el tiempo fuera de CPU incluye esperas en la cola de ejecución. No se verificaron la salida audible ni los DAW.

**简体中文** · 八次静音试验中，6142240 个立体声源帧全部一致。正常播放在 304720 处队列耗尽，在 675280 处还剩 960 帧。计时不含传输和 35 毫秒暂停。可选记录器仅保存渲染线程的切换记录。StartTrace 拒绝访问（错误 5），仅用合成数据验证了关联计算。调度时间可能包含中断，未运行时间也包含就绪等待。未验证可听输出或 DAW 兼容性。

<a id="cpu-batch"></a>
## Keys thread CPU accounting

[Original six intervals](#scheduler) · [Measurements](../../../../../../examples/sdk/keys-recovery/cpu_batch.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/cpu_batch.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_cpu_batch.py)

Build clock_recovery.cpp with the saved fixtures above. Use cmd.exe in the build folder with SRC pointing to this example source folder. Run cpu_batch.py without arguments for the archived results.

```bat
clock_recovery.exe --cpu-batch > cpu_batch.tsv && python -B "%SRC%\cpu_batch.py" cpu_batch.tsv
```

```mermaid
flowchart LR
 A[Saved state and MIDI] --> B[Recover and advance to six late blocks]
 B --> C[Copy state outside timing]
 C --> D[1 block]
 C --> E[224 blocks]
 C --> F[224 blocks then Sleep 35 ms]
 D --> G[Check stereo samples against 127-frame reference]
 E --> G
 F --> G
```

Windows 11 x64 · MSVC 2022 /O2 · instrument-dsp-v0.26.0-rc.1 · 48 kHz stereo · 480 frames/block. Each row covers 6 positions × 40 repetitions in rotating order. Times in ms are median / nearest-rank p99 / maximum for the entire interval. CPU is the GetThreadTimes kernel + user delta. Wall time includes both counter reads and any control sleep. State copying, exact sample checks and logging are excluded.

|Blocks|Requested sleep|Wall ms|CPU ms|Zero CPU readings|CPU > wall|
|---:|---:|---|---|---:|---:|
|1|0|0.1768 / 4.7914 / 8.2756|0 / 0 / 0|240|0|
|224|0|44.5301 / 85.9483 / 97.2947|15.625 / 78.125 / 78.125|48|28|
|224|35 ms|93.1627 / 161.8149 / 165.9264|15.625 / 78.125 / 93.75|54|0|

**日本語**　前回 10 ms を超えた 6 か所を、各試行の復帰位置から再現しました。全 720 区間で左右のサンプルが完全一致し、単独 240 回はすべて 10 ms 以内でした。対照の待機実測中央値は 45.9652 ms です。CPU 差分は 15.625 ms の倍数で、ゼロでも描画処理は行われています。経過時間との差から OS 待ち時間は求められません。連続 224 ブロックの合計では個別の期限超過は判定できません。

**English** · Recreate the six late positions from their recorded recovery points. All 720 intervals matched both channels exactly. All 240 single blocks finished within 10 ms. Median control sleep was 45.9652 ms. CPU deltas came in multiples of 15.625 ms, including zero for actual work. Subtraction cannot establish OS waits. Batch totals cannot establish individual deadlines.

**Español** · Se reconstruyeron los seis retrasos desde sus puntos de recuperación. Los 720 intervalos coincidieron exactamente en ambos canales. Los 240 bloques individuales terminaron en 10 ms o menos. La mediana de la pausa fue 45.9652 ms. Los incrementos de CPU fueron múltiplos de 15.625 ms, incluso cero durante el trabajo. La resta no mide la espera del sistema. Los totales de 224 bloques no determinan el plazo de cada bloque.

**简体中文** · 从各自的恢复点重建六个超时位置。720 个区间的双声道样本全部一致。240 次单块渲染均在 10 毫秒内完成。对照等待中位数为 45.9652 毫秒。CPU 增量均为 15.625 毫秒的整数倍，实际渲染时也可能为零。相减无法确定系统等待时间，连续 224 块的总耗时也无法判定每块是否超时。

<a id="restarts"></a>
## Consecutive silent WASAPI restarts

[First capture](../../../../../../examples/sdk/keys-recovery/restarts_first.tsv) · [Repeat](../../../../../../examples/sdk/keys-recovery/restarts.tsv) · [Host](../../../../../../examples/sdk/keys-recovery/clock_recovery.cpp) · [Analysis](../../../../../../examples/sdk/keys-recovery/restarts.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_restarts.py)

Use the Windows build and saved fixtures above. From a separate build folder in cmd.exe, set SRC to the example source directory. Omit the file argument to analyze both archived captures together.

```bat
clock_recovery.exe --restarts > new.tsv && python -B "%SRC%\restarts.py" new.tsv
python -B "%SRC%\restarts.py"
```

```mermaid
flowchart LR
 A[Drain to submitted end] --> B[Observe device frames while empty]
 B --> C[Stop and recover skipped MIDI]
 C --> D[Reset client clock to zero]
 D --> E[Render and compare stereo refill]
 E --> F[Start silent stream]
 F --> A
```

Windows 11 x64 · instrument-dsp-v0.26.0-rc.1 · MSVC 2022 /O2 · 48 kHz stereo · 480-frame DSP blocks. Two captures of eight trials. One prepared player and one client per trial, four cycles each. Request 55 / 35 / 55 / 35 ms after draining at song frame 22000 and subsequent packet ends. Advance only by the observed device delta (1–8192 frames). The stream must remain at the submitted end with zero padding. The next refill starts at the recovered position. Check the final suffix through frame 71999 offline.

Times in ms are median / nearest-rank p99 / maximum for 32 recoveries per queue. The 10 ms comparison is one DSP block duration. Restart runs from entry into recovery after Stop through return from Start, including Reset, rendering, exact comparison and buffer transfer. It excludes the deliberate hold, Stop and time to first output.

|Queue frames|Stereo frames after recovery|Recover ms|>10 ms|Restart ms|>10 ms|
|---:|---:|---|---:|---|---:|
|1440|46080|1.0108 / 4.7825 / 4.7825|0|2.25425 / 13.6068 / 13.6068|2|
|2880|92160|0.89705 / 11.8889 / 11.8889|1|3.4097 / 33.4079 / 33.4079|5|

**日本語**　同じ音源を保ったまま、各試行で空のキューから 4 回復帰しました。全 16 試行でペダル解除（22999）とベースの同時離鍵・再打鍵（24000）を復帰処理中に通過しました。36217 の打鍵は空白区間に 4 回、再充填区間に 12 回入りました。復帰直後の転送元 138240 ステレオフレームは保存ホストの original.f32 と完全一致しました。無音試験のため、実際の出音までの遅延、可聴音切れ、DAW 適合は未確認です。

**English** · All 16 trials crossed pedal release at 22999 and the simultaneous bass off/on at 24000 during recovery. The note at 36217 occurred in four gaps and twelve refills. All 138240 resumed stereo source frames matched the saving host's original.f32 exactly. Silent submission leaves audible latency, dropouts and DAW support unverified.

**Español** · Las 16 pruebas incluyeron la liberación del pedal en 22999 y el fin e inicio simultáneos del bajo en 24000 durante la recuperación. La nota de 36217 cayó en cuatro pausas y doce recargas. Los 138240 fotogramas estéreo de origen coincidieron exactamente con original.f32. La salida silenciosa no verifica la latencia audible, los cortes ni la compatibilidad con un DAW.

**简体中文** · 每次试验使用同一音源连续恢复四次。16 次试验均在恢复期间经过 22999 处的踏板释放和 24000 处同时发生的低音关音与开音。36217 处的音符有 4 次落在空白区间，12 次落在重新填充区间。恢复后的 138240 个立体声源帧与 original.f32 完全一致。静音试验未验证实际出声延迟、可听中断或 DAW 兼容性。

<a id="restart-stages"></a>
## WASAPI restart stage timing

[Protocol](#restarts) · [Analysis](../../../../../../examples/sdk/keys-recovery/restart_stages.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_restart_stages.py) · Captures [1](../../../../../../examples/sdk/keys-recovery/stages1.tsv) · [2](../../../../../../examples/sdk/keys-recovery/stages2.tsv) · [3](../../../../../../examples/sdk/keys-recovery/stages3.tsv) · [4](../../../../../../examples/sdk/keys-recovery/stages4.tsv) · [5](../../../../../../examples/sdk/keys-recovery/stages5.tsv) · [6](../../../../../../examples/sdk/keys-recovery/stages6.tsv) · [7](../../../../../../examples/sdk/keys-recovery/stages7.tsv) · [8](../../../../../../examples/sdk/keys-recovery/stages8.tsv)

Use the same build and saved state as above. In cmd.exe with SRC pointing to the source folder, analyze a fresh capture or omit the file argument for the eight archived captures.

```bat
clock_recovery.exe --restart-stages > stages.tsv && python -B "%SRC%\restart_stages.py" stages.tsv
python -B "%SRC%\restart_stages.py"
```

```mermaid
flowchart LR
 A[Recover MIDI] --> B[Reset and check clock]
 B --> C[Render and compare]
 C --> D[GetBuffer, copy, ReleaseBuffer]
 D --> E[Prepare notification]
 E --> F[Start returns]
 F -. separate interval .-> G[First observed clock advance]
```

Windows 11 x64 · MSVC 2022 /O2 · instrument-dsp-v0.26.0-rc.1 · 48 kHz stereo · 480 frames. Each capture has eight trials of four restarts. Values are elapsed µs, median / nearest-rank p99 / maximum for 128 observations per queue. The final column counts intervals strictly above 10 ms for 1440 / 2880 frames. The first ten stages sum to restart_ns in each row. Stop and the deliberate hold precede timing.

|Stage|1440 frames|2880 frames|>10 ms|
|---|---:|---:|---:|
|Recover|919.75 / 6278.1 / 7288.6|820.3 / 3834.1 / 3842.4|0 / 0|
|Reset|2.4 / 15.4 / 3075.5|2.3 / 10.3 / 12.4|0 / 0|
|Check clock|0.7 / 1.2 / 1.3|0.7 / 11.3 / 13.4|0 / 0|
|Render|517.6 / 5018.3 / 5299.7|794.15 / 6402.4 / 6505.0|0 / 0|
|Compare|2.7 / 3.9 / 4.2|5.3 / 19.4 / 20.2|0 / 0|
|GetBuffer|1.75 / 62.3 / 128.3|2.45 / 23.3 / 51.1|0 / 0|
|Copy|1.3 / 1.9 / 1.9|2.7 / 13.3 / 15.1|0 / 0|
|ReleaseBuffer|1.7 / 2.5 / 2.6|2.8 / 3.9 / 50.4|0 / 0|
|Prepare notification|2.7 / 4.6 / 4.9|2.8 / 3.9 / 4.0|0 / 0|
|Start|909 / 54573.4 / 58019|792.3 / 50686.9 / 78136|13 / 11|
|Recovery through Start|2625.75 / 56091 / 64003.4|3147.8 / 51832.5 / 82094.9|15 / 20|
|After Start to observed progress|13124.45 / 23736.7 / 24750.8|13664.25 / 21254.5 / 21260.7|101 / 101|

**日本語**　無音の復帰 256 回で転送元 552960 ステレオフレームが完全一致しました。復帰から Start 完了まで 10 ms を超えた 35 回はすべて Start が最長で、24 回は Start 単独でも超えました。再生時計の進行を初めて観測するまでの時間は別計測です。音が出る時刻や OS 待ちの内訳は判定できません。別の従来モードで空白区間の範囲検査に一度失敗し、再試行は通過しました。失敗時の時計値は不明で、以後は標準エラーに出力します。

**English** · All 552960 stereo source frames matched across 256 silent restarts. Start was longest in all 35 intervals exceeding 10 ms and alone exceeded it 24 times. Observed clock progress is separate. Audible onset and OS waits remain unknown. A separate legacy run failed the device gap bounds check once and passed on retry. The original values were unavailable. Future failures print both readings.

**Español** · Coincidieron 552960 fotogramas estéreo de origen en 256 reinicios silenciosos. Start fue la etapa más larga en los 35 intervalos superiores a 10 ms y por sí sola superó ese tiempo 24 veces. El avance observado del reloj se mide aparte. Se desconocen el inicio audible y la espera del sistema. Una prueba anterior en modo clásico falló al validar la pausa y pasó al repetirla. Ahora se registran ambas lecturas en caso de error.

**简体中文** · 256 次静音恢复中，552960 个立体声源帧完全一致。总耗时超过 10 毫秒的 35 次均以 Start 耗时最长，其中 24 次仅 Start 就超过 10 毫秒。时钟首次观测到前进的时间单独统计。无法确定实际出声时间或系统等待。旧模式有一次空白区间检查失败，重试通过。当时没有记录时钟读数，现已加入错误输出。

<a id="refill-pairs"></a>
## Empty queue recovery with the stream running

[Host](../../../../../../examples/sdk/keys-recovery/clock_recovery.cpp) · [Analysis](../../../../../../examples/sdk/keys-recovery/refill_pairs.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_refill_pairs.py) · Completed captures [4](../../../../../../examples/sdk/keys-recovery/pairs4.tsv), [6](../../../../../../examples/sdk/keys-recovery/pairs6.tsv), [8](../../../../../../examples/sdk/keys-recovery/pairs8.tsv) · [Restart stages](#restart-stages)

Use the preceding Windows build, saved state and MIDI. In cmd.exe from a separate build folder, set SRC to this source folder. Omit the path argument to summarize the archived captures.

```bat
clock_recovery.exe --refill-pairs > new.tsv && python -B "%SRC%\refill_pairs.py" new.tsv
python -B "%SRC%\refill_pairs.py"
```

```mermaid
flowchart LR
 A[Confirm empty queue and stationary stream] --> B[Stop, recover MIDI, Reset]
 A --> C[Recover MIDI while running]
 B --> D[Submit and Start from zero]
 C --> E[Submit at previous end]
 D --> F[Observe advance beyond origin]
 E --> F
```

Windows 11 x64 · instrument-dsp-v0.26.0-rc.1 · MSVC 2022 /O2 · 48 kHz stereo · 480-frame DSP blocks. Alternate order across four rounds per capture. Each mode uses its own prepared player and four consecutive gaps, with the same requested holds of 55 / 35 / 55 / 35 ms. Actual device deltas and song positions may differ. Advance only by the observed empty interval. The running stream must advance beyond the previous submitted end, then reach exactly the new end.

Each row covers 48 recoveries. Times are elapsed ms, median / nearest-rank p99 / maximum. Total starts after confirming the hold ended with zero padding. It includes Stop where applicable, recovery, source comparison and transfer, ending at Start return or running ReleaseBuffer return. Observed adds the wait to the first positive stream advance. Both thresholds are strictly above 10 ms. This is a block-duration comparison, not audible latency.

|Queue|Mode|Total ms|>10 ms|Observed ms|>10 ms|
|---:|---|---|---:|---|---:|
|1440|Restart|14.1153 / 141.1656 / 141.1656|30|27.64145 / 141.1673 / 141.1673|48|
|1440|Running|1.94355 / 11.923 / 11.923|2|18.1752 / 29.8943 / 29.8943|48|
|2880|Restart|14.88025 / 187.0741 / 187.0741|26|24.69335 / 187.0761 / 187.0761|48|
|2880|Running|2.858 / 24.5715 / 24.5715|6|19.13395 / 41.0208 / 41.0208|48|

Four of seven attempted captures stopped at the 8192-frame guard. Excluded in full, including successful prefixes. Capture 2 was never launched after 1 failed. The separate legacy --restarts check rejected 8640 frames once and passed on retry. The --restart-stages check passed.

|Capture|Mode at rejection|Queue|Device first → last|Gap frames|
|---:|---|---:|---|---:|
|1|Restart|2880|2880 → 12480|9600|
|3|Running|1440|21120 → 31680|10560|
|5|Running|1440|40800 → 51840|11040|
|7|Running|1440|10080 → 19680|9600|

**日本語**　キューが空でストリーム時計が進んでいないことを確認し、音源の状態を進めて、稼働中のストリームに直接再充填しました。7 試行中 4 試行は空白が上限を超えて中断しました。完走した 3 試行では転送元 414720 ステレオフレームが original.f32 と完全一致しました。10 ms 超は再起動で 96 回中 56 回、停止なしで 96 回中 8 回でした。時計の進行を観測するまでの時間は全件で 10 ms を超えました。無音試験であり、実際の出音や DAW 適合は未確認です。

**English** · Refill the running stream after recovering skipped MIDI. Four of seven captures exceeded the gap bound. In the three complete captures all 414720 stereo source frames matched original.f32 exactly. Totals exceeded 10 ms in 56/96 restarts and 8/96 running refills. All observed advances took over 10 ms from confirmation. Silent trials cannot establish audible continuity or DAW support.

**Español** · Se repone la cola sin detener el flujo tras recuperar el MIDI omitido. Cuatro de siete pruebas superaron el límite de la pausa. En las tres completas coincidieron los 414720 fotogramas estéreo con original.f32. El total superó 10 ms en 56/96 reinicios y 8/96 recargas sin parar. Observar el avance siempre llevó más de 10 ms desde la confirmación. No se verificaron la salida audible ni los DAW.

**简体中文** · 补算空白期间的 MIDI 后直接向运行中的流填充数据。7 次采集中有 4 次因空白超限而中止。其余 3 次共 414720 个立体声源帧与 original.f32 完全一致。重启有 56/96 次超过 10 毫秒，不停流填充有 8/96 次。自确认空队列到观测到时钟前进均超过 10 毫秒。静音测试未验证实际出声或 DAW 兼容性。

<a id="long-gap"></a>
## Long gaps with playback stopped

[Stopped recovery helper](../../../../../../examples/sdk/keys-recovery/fixture.hpp) · [Boundary tests](../../../../../../examples/sdk/keys-recovery/recovery.cpp) · [WASAPI host](../../../../../../examples/sdk/keys-recovery/clock_recovery.cpp) · [Capture](../../../../../../examples/sdk/keys-recovery/long_gap.tsv) · [Analysis](../../../../../../examples/sdk/keys-recovery/long_gap.py) · [Tests](../../../../../../examples/sdk/keys-recovery/test_long_gap.py) · [Original gap rejections](#refill-pairs)

Use the build above with the updated fixture.hpp and saved state, MIDI and original.f32. Run from the build folder in an x64 MSVC prompt with SRC pointing to this example directory.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 recovery.cpp && recovery.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 clock_recovery.cpp && clock_recovery.exe --long-gap > new.tsv && python -B "%SRC%\long_gap.py" new.tsv
```

```mermaid
flowchart LR
 A[Stop client and suspend callbacks] --> B[Copy player for gaps over 8192]
 B --> C[Replay MIDI in up to four chunks]
 C -->|Any failure| D[Keep original cursor and voices]
 C -->|All succeed| E[Move candidate into player]
 E --> F[Reset client and refill]
```

The reference helper R recoverStopped(T& player, T::Frame target) runs on the control thread only. Copying the event list may allocate and throw. A backward target returns wrongPosition. A target beyond the song or more than 32768 frames ahead returns outOfRange. MIDI failures propagate without committing earlier chunks. Only events before target are replayed. The transaction ends before device Reset and transfer. The public 0.26.0-rc.1 headers and the 8192-frame limit of Timeline::recover are unchanged.

Windows 11 x64 · MSVC 2022 /O2 · 48 kHz stereo · 480 frames. Four rounds per queue, each with separate trials requesting 200, 350 and 550 ms of empty queue time at frame 22000. Device deltas ranged from 9600 to 28800 frames. Eight cases each used two, three and four chunks. Times in ms are median / nearest-rank p99 / maximum for 12 observations per queue. Restart spans recovery through Start return, excluding Stop and the hold. Progress measures the subsequent wait to observe the stream clock advance.

|Queue frames|Recovery|>10 ms|Restart|>10 ms|Progress|>10 ms|
|---:|---|---:|---|---:|---|---:|
|1440|8.03365 / 11.6097 / 11.6097|2|20.3874 / 59.791 / 59.791|9|4.89355 / 16.5798 / 16.5798|4|
|2880|10.2655 / 14.8643 / 14.8643|6|17.07455 / 48.1397 / 48.1397|11|6.1399 / 13.674 / 13.674|4|

**日本語**　前回中断した 4 区間をオフラインで再現し、2 区間目の不正な MIDI と曲末超過で元の音源とイベント位置が保たれることを確認しました。停止中に限り最大 32768 フレームを処理します。無音再生 24 回で再充填元 51840 ステレオフレームと曲末までのオフライン出力 700320 フレームが original.f32 と完全一致しました。復帰だけで 8 回が 10 ms を超えました。実際の出音や DAW 適合は未確認です。

**English** · Replayed the four previously rejected gaps offline. Invalid MIDI in chunk two and an out-of-song target preserved the original state. The stopped path accepts up to 32768 frames. All 24 silent trials matched original.f32 exactly for 51840 stereo refill frames and 700320 offline suffix frames. Recovery alone exceeded 10 ms eight times. Audible output and DAWs remain unverified.

**Español** · Se reprodujeron sin conexión las cuatro pausas rechazadas. Un MIDI inválido en el segundo tramo y un destino fuera de la canción conservaron el estado original. Con la reproducción detenida se admiten hasta 32768 fotogramas. En 24 pruebas silenciosas coincidieron exactamente con original.f32 los 51840 fotogramas estéreo de recarga y los 700320 restantes sin conexión. La recuperación superó 10 ms ocho veces. No se verificaron la salida audible ni los DAW.

**简体中文** · 离线重现此前被拒绝的四段空白。第二段 MIDI 无效或目标越过曲末时，原始状态和事件位置均保持不变。停止播放后最多处理 32768 帧。24 次静音试验的 51840 个立体声填充源帧和后续 700320 个离线帧均与 original.f32 完全一致。恢复本身有 8 次超过 10 毫秒。未验证实际出声和 DAW 兼容性。
