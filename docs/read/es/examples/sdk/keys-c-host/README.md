# Keys C ABI 1 · continuous host example

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/keys-c-host/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/keys-c-host/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/keys-c-host/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/keys-c-host/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted

[Host adapter](../../../../../../examples/sdk/keys-c-host/keys_render.h) · [C11 player](../../../../../../examples/sdk/keys-c-host/sustain.c) · [Boundary tests](../../../../../../examples/sdk/keys-c-host/test.c) · [Trace](../../../../../../examples/sdk/keys-c-host/sustained.tsv) · [Analysis](../../../../../../examples/sdk/keys-c-host/check.py) · [Trace tests](../../../../../../examples/sdk/keys-c-host/test_check.py)

<a id="ja"></a>
## 日本語

ホストが 960 フレームを要求すると、512 フレームと 448 フレームを順に同じ音源へ渡します。512 フレーム目の MIDI は後半の先頭で一度だけ適用します。曲位置は絶対フレームで指定します。分割ごとのイベント数を先に確認します。途中まで処理した後に失敗すると出力全体を無音にし、再開始まで処理を拒否します。停止中に先頭から再準備してください。

<a id="en"></a>
## English

A 960-frame request uses consecutive 512- and 448-frame calls on one instance. An event at frame 512 belongs at offset zero of the second call. The adapter preflights event density. Failure after a successful slice silences the whole output and latches a fault until an explicit restart from the beginning.

<a id="es"></a>
## Español

Una solicitud de 960 fotogramas se divide en 512 y 448 para la misma instancia. El evento en 512 abre la segunda llamada. Se comprueba la cantidad de eventos antes de procesar. Un fallo tras un tramo válido silencia todo el bloque y requiere reiniciar desde el principio.

<a id="zh"></a>
## 简体中文

宿主请求 960 帧时，对同一实例依次处理 512 和 448 帧。第 512 帧的事件只在第二段开头生效。处理前检查每段事件数。若已处理部分数据后失败，整个缓冲区静音，必须从头重新启动。

```mermaid
flowchart LR
 A[Host frames 0 to 959] --> B[Check MIDI counts]
 B --> C[0 to 511]
 C --> D[512 to 959]
 D --> E[Two output planes]
 C -->|Later slice rejected| F[Silence and require restart]
```

## Build and run

Use the Windows x64 MSVC 2022 developer prompt. Set EX to this example folder. Work in a fresh copy of the Keys 0.27.0 C integration kit containing include/ostf_keys.h, lib/ostf_keys.lib, bin/ostf_keys.dll, keys.state, keys.events and original.f32. Alternatively build the DLL with sdk/instrument-dsp/c-api/build.cmd and run sdk/instrument-dsp/save_host.cpp in the same build folder. Only the host example and C interface are required at compile time.

```bat
call "%EX%\build.cmd"
bin\sustain.exe --wasapi > new.tsv && python -B "%EX%\check.py" new.tsv
cd /d "%EX%"
python -B check.py
python -B -m unittest test_check
```

## Host contract

- `int player_start(keys_player *p, ostf_keys *keys, uint32_t width, const ostf_keys_event *score, uint32_t count)` resets to the prepared state at frame zero. Call outside audio processing with callbacks suspended. Supply the configured DLL limit (1–512) and a sorted immutable list with absolute frame positions. Keep the list and instance alive. One caller per instance. The caller owns stop and destruction.
- `int player_render(keys_player *p, float *l, float *r, uint32_t n)` accepts 1–4096 frames in separate writable planes. The host limit does not change the DLL limit. The half-open interval excludes events at the next block start. There is no allocation or file I/O in the adapter callback.
- A bad pointer, overlap, invalid size or position overflow leaves output untouched. More than 64 events in a slice returns OSTF_KEYS_EVENTS before rendering and zeros the output. A first-slice rejection preserves state. Later rejection returns the DLL error and sets fault. Subsequent valid calls return OSTF_KEYS_STOPPED and silence until player_start. Earlier internal slices cannot be rolled back. A fault is local to this adapter. Never continue directly on the partially advanced DLL handle.
- Existing C ABI, saved state and package version are unchanged. This reference example does not add an exported function. No arbitrary seek or real-time guarantee.

## Windows measurements

Windows 11 x64, MSVC /O2, Keys 0.27.0-rc.1 C ABI 1, 48 kHz stereo float32, three routes to two parts. Repeat the 20 events every 72000 frames twelve times without resetting voices or controllers. A separate 127-frame scheduler checks the first phrase against the saving host and renders the continuous control with the same DLL. All 864000 stereo frames matched exactly in each pass, including offline widths 1, 511, 512, 513, 960, 1024 and 4096 in rotation. Each silent WASAPI run lasted 18 seconds of song time. The comparison occurs after Stop on the planar source data.

Each group uses a 2880-frame queue. Exclude prefill (six or three packets). Times below in ms are median / nearest-rank p99 / maximum. The render interval includes scheduling events and all ABI slices. Transfer covers GetBuffer through silent ReleaseBuffer. Wait sums notification waits preceding the packet. The threshold is the host block duration. The raw log stores QPC ticks with hz and thread cycles separately.

|Host frames|Refills|Render ms|Transfer ms|Wait ms|Above block duration|
|---:|---:|---|---|---|---:|
|480|1794|0.14805 / 3.2941 / 34.6078|0.0023 / 0.0159 / 8.1634|9.84695 / 17.1621 / 36.9454|1|
|960|897|0.2772 / 2.5061 / 4.3192|0.0031 / 0.0043 / 0.0419|19.6987 / 23.4835 / 34.0526|0|

At frame 376320 the 480-frame render took 34.6078 ms and padding fell from 2400 to 960. No empty queue was observed at refill entry or immediately after rendering. Notification wait includes expected pacing. Thread cycles cannot determine CPU duration or scheduler delay. Audible continuity and third-party DAW support remain unverified.

日本語 · 480 フレームでは 10 ms 超が 1 回、960 フレームでは 20 ms 超が 0 回でした。再充填の開始時と描画直後に残量ゼロは観測されませんでした。通知待ちは通常の待機を含み、OS による遅延の内訳や実際の出音は未確認です。

Español · Un bloque de 480 superó 10 ms. Ninguno de 960 superó 20 ms. No se observó una cola vacía antes ni después de sintetizar. La espera incluye el ritmo normal. No se verificaron la salida audible ni el retraso del sistema.

简体中文 · 480 帧有一次超过 10 毫秒，960 帧无一次超过 20 毫秒。渲染前后均未观测到空队列。等待包括正常的通知间隔，不能确定调度延迟或实际出声情况。

<a id="queues"></a>
## WASAPI · MMCSS Audio

日本語 · 公開版 0.27.0 の DLL を使い、同じ 240 イベントを各 18 秒再生します。比較モードでは 30 ms、60 ms の順に測ります。MMCSS はホストの再生スレッドだけを Audio に登録し、停止時に解除します。登録失敗や容量の不一致はエラーです。通常待機を含む通知待ちと描画経過時間を分けました。CPU 実行時間や OS の遅延だけを示す値ではありません。無音試験のため聴感上の音切れは未確認です。

English · The published 0.27.0 DLL renders the same 240 events for 18 seconds per queue, 30 then 60 ms. The optional host setting registers only the playback thread with MMCSS Audio until stop. Registration failure or unexpected capacity fails the run. Notification waits include normal pacing. Render wall time and thread cycles cannot isolate CPU time or scheduler delay. Silent output cannot verify audible continuity.

Español · La DLL publicada 0.27.0 reproduce 240 eventos durante 18 segundos por cola, primero 30 y luego 60 ms. La opción MMCSS Audio registra solo el hilo de reproducción hasta la parada. Un fallo de registro o una capacidad distinta interrumpe la prueba. La espera incluye el ritmo normal. El tiempo transcurrido y los ciclos no aíslan el tiempo de CPU ni el retraso del sistema. La salida silenciosa no verifica la continuidad audible.

简体中文 · 使用已发布的 0.27.0 DLL，按 30、60 毫秒的顺序分别播放相同的 240 个事件，每次 18 秒。可选的 MMCSS Audio 只注册播放线程，停止时注销。注册失败或容量不符时退出。通知等待包含正常节拍。渲染耗时和周期数无法分离 CPU 时间和调度延迟。静音测试不能验证可听的连续性。

Run in the build directory with cmd.exe after build.cmd. Use a fresh output file per run.

```bat
bin\sustain.exe --compare-queues > normal.tsv && python -B "%EX%\check.py" normal.tsv
bin\sustain.exe --compare-queues-mmcss > scheduled.tsv && python -B "%EX%\check.py" scheduled.tsv
```

Windows 11 x64 · MSVC 2022 · 48 kHz stereo · 480 frames · same saved phrase with variable polyphony · silent shared endpoint. Each run matched 864000 stereo frames against the 127-frame control in a post-playback comparison. Prefill excluded. Times in µs, median / nearest-rank p99 / maximum. Late counts render time over 10000 µs. Empty counts distinguish zero padding on entry from positive padding falling to zero during rendering.

|Trace|Queue ms|Refills|Render µs|Notification wait µs|Late|Empty entry / drained|
|---|---:|---:|---|---|---:|---|
|[queues.tsv](../../../../../../examples/sdk/keys-c-host/queues.tsv)|30|1797|152.4 / 1286.7 / 7014.6|9830.3 / 16345.2 / 51708.5|0|6 / 0|
|[queues.tsv](../../../../../../examples/sdk/keys-c-host/queues.tsv)|60|1794|165.15 / 4451.5 / 32482.5|9827.25 / 23633.8 / 137094.4|4|2 / 1|
|[audio.tsv](../../../../../../examples/sdk/keys-c-host/audio.tsv)|30|1797|142.8 / 691.2 / 888.3|9846.3 / 9995.9 / 10772|0|0 / 0|
|[audio.tsv](../../../../../../examples/sdk/keys-c-host/audio.tsv)|60|1794|130.9 / 572.7 / 1288.5|9852.7 / 9988.8 / 10788.1|0|0 / 0|
|[audio2.tsv](../../../../../../examples/sdk/keys-c-host/audio2.tsv)|30|1797|143.1 / 572 / 969.6|9843.9 / 10037.6 / 10798.7|0|0 / 0|
|[audio2.tsv](../../../../../../examples/sdk/keys-c-host/audio2.tsv)|60|1794|127.2 / 257.5 / 440.9|9857.55 / 9995.7 / 10784.8|0|0 / 0|

The interval column measures QPC ticks between completed submissions, zero on the first row. A gap over one period alone does not establish starvation. The normal trace was labeled mmcss=0 after capture. Both Audio traces recorded mmcss=1 during capture. These sequential runs do not control background load or establish causality. The scheduling choice belongs to the host. The DLL and the slice diagram above are unchanged.
