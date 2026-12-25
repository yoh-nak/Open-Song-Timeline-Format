# Open Song Timeline Format · ostf-local/1

[![English](../../../images/nav/lang-en.svg)](../../en/docs/EXTERNAL_SESSION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/EXTERNAL_SESSION.md) [![Español](../../../images/nav/lang-es.svg)](EXTERNAL_SESSION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/EXTERNAL_SESSION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../EXTERNAL_SESSION.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

<a id="en"></a>
## English

Use [device.align](#clock) to compare the same musical cue across recorded device clocks. In a 40-second simulation, compensating for origin and rate removed a 51.73 ms discrepancy while preserving a separate 3 ms delay. Each receiver still checks expiry locally. No live clock is adjusted.

`device.ensemble` replays 2–8 receivers on one virtual clock. A lost release on the left leaves the right playing. Use `stopAtMs` to stop every armed receiver. The [two-receiver trial](#ensemble) measures software decisions on one PC. It does not measure audible synchronization.

`device.receive` replays an OSC trace. A missing sequence number or 250 ms without a valid heartbeat triggers local releases and disarms the receiver. In ten Windows loopback trials, expiry detection lagged the deadline by 1.186 ms at the median and 15.8424 ms at most. Hardware timing remains unknown.

Use `device.rehearse` to test disconnects, emergency stops and recovery with a virtual clock. After a stop, inspect and arm again. Emergency stops require a reset first. A simulated release cannot confirm that a disconnected instrument stopped.

Ask the local host which operations it can run. A client can turn a Lite melody into a candidate project, lower the level of a mono buffer or preview note messages. The project is reopened and the exact score and bounded Core interchange checks must pass. The simulation stops both sounding notes at tick 3500. No device receives data. The native library is optional and selected by the host.

<a id="ja"></a>
## 日本語

[device.align](#clock) で、異なる機器の記録から同じ発音・消音の時刻を比較できます。40秒の模擬試験では、時計の起点と進み方を補正すると最大51.73ミリ秒の差が解消し、別に加えた3ミリ秒の遅れは残りました。監視期限は各機器の時計で判定します。動作中の時計は変更しません。

`device.ensemble` は2〜8台の仮想受信機を同じ時計で動かします。左の消音命令が欠落しても右の演奏は続きます。`stopAtMs` で演奏を許可した機器を一斉に停止できます。[2系統の試験](#ensemble)で測ったのは同じPC内の受信処理の時刻差です。実際の音のずれは未測定です。

`device.receive` はOSCの受信履歴を再生します。連番の欠落を検出するか、有効なHeartbeatが250ミリ秒届かなければ、受信側で消音命令を生成して演奏許可を解除します。Windowsの同一PC内で10回測定したところ、期限から停止判定までの遅れは中央値1.186ミリ秒、最大15.8424ミリ秒でした。実機の停止時間は未測定です。

`device.rehearse` で通信断・緊急停止・復旧を仮想時計で再現できます。停止後は状態確認と演奏許可をやり直します。緊急停止後は先に解除が必要です。模擬的な消音命令を生成しても、切断先の楽器が停止したかは確認できません。

コード進行・旋律・曲の区間を扱う OSTF Lite からプロジェクト候補を作る前に、ホストで使える操作を照会します。候補を開き直し、スコアのバイト一致と Core Interchange の限定検査を確認します。ホストが指定した任意のライブラリでモノラル音声を減衰できます。模擬演奏では3500 tickで発音中の2音を止めます。機器への送信はありません。

<a id="es"></a>
## Español

[device.align](#clock) compara una misma entrada o salida de nota en registros con relojes distintos. En una simulación de 40 segundos, la corrección del origen y del ritmo eliminó una diferencia de 51,73 ms y conservó un retraso añadido de 3 ms. Cada receptor vigila su plazo local. No se modifica ningún reloj en vivo.

`device.ensemble` reproduce de 2 a 8 receptores con un reloj virtual común. Si se pierde el apagado izquierdo, el derecho sigue tocando. Usa `stopAtMs` para detener todos los receptores habilitados. La [prueba en un PC](#ensemble) mide la diferencia entre decisiones del software. No se midió la sincronización audible.

`device.receive` reproduce una secuencia OSC. Un salto de secuencia o 250 ms sin un pulso válido genera órdenes locales de apagado y desactiva el receptor. En diez pruebas locales en Windows, el retraso tras el vencimiento tuvo una mediana de 1,186 ms y un máximo de 15,8424 ms. No se midió el tiempo en equipos físicos.

`device.rehearse` simula desconexiones, paradas de emergencia y recuperación con un reloj virtual. Tras parar, revisa el estado y vuelve a habilitar la ejecución. Primero restablece la parada de emergencia si está activa. El apagado simulado no confirma que el instrumento desconectado se haya detenido.

Consulta las operaciones locales antes de convertir una melodía Lite en un proyecto candidato. Se vuelve a abrir el archivo, se comparan los bytes de la partitura y se comprueba un subconjunto de Core Interchange. La biblioteca opcional elegida por el host permite atenuar audio mono. La simulación termina las dos notas activas en el tick 3500 sin enviar datos a dispositivos.

<a id="zh"></a>
## 简体中文

[device.align](#clock) 可比较不同设备记录中同一音符的起止时间。40 秒模拟测试中，校正时钟起点和速率后，最大 51.73 毫秒的偏差消失，另加的 3 毫秒延迟仍然保留。各接收端使用本地时钟判断超时，不调整运行中的时钟。

`device.ensemble` 使用同一虚拟时钟回放 2 至 8 个接收端。左侧丢失停止消息时，右侧仍可继续演奏。`stopAtMs` 可同时停止所有已授权的接收端。[双接收端测试](#ensemble)测量同一台电脑上软件判定的时间差，未测量实际声音的同步性。

`device.receive` 回放 OSC 接收记录。检测到序号缺失或连续 250 毫秒未收到有效心跳时，接收端生成停止发音指令并解除演奏授权。Windows 本机回环测试共 10 次，超时判定延迟的中位数为 1.186 毫秒，最大值为 15.8424 毫秒。未测量实体设备的停止时间。

`device.rehearse` 使用虚拟时钟模拟断线、急停和恢复。停止后须重新检查状态并授权演奏。急停后还须先复位。模拟生成的停止消息无法确认断线设备已停止。

先查询本地宿主支持的操作，再将 Lite 旋律转换为候选工程。重新打开工程后，逐字节比较乐曲数据并执行有限的 Core Interchange 检查。宿主可指定可选库来衰减单声道音频。模拟演奏在第 3500 tick 结束两个正在发声的音，不向设备发送数据。

## Experimental · Windows x64 · SDK 1.1.27

[Python](../../../../tools/external_session.py) · [Node](../../../../tools/external_client.mjs) · [Tests](../../../../tools/test_external_session.py) · [Lite](../../../../examples/sdk/note-window/phrase.ostfl) · [Profile routes](../../../../tools/capability_routes.py) · [C ABI](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

```powershell
$env:PYTHONPATH = "sdk/python/src;tools"
'{"protocol":"ostf-local/1","op":"describe","args":{}}' | python tools/external_session.py
node tools/external_client.mjs python
python tools/test_external_session.py -v
```

```python
from base64 import b64encode
from json import dumps
from pathlib import Path
from external_session import Session

host = Session()
def call(op, **args):
    return host.handle(dumps(dict(protocol="ostf-local/1", op=op, args=args)).encode())

lite = b64encode(Path("examples/sdk/note-window/phrase.ostfl").read_bytes()).decode()
if call("describe")["operations"]["device.simulate"]["available"]:
    print(call("device.simulate", lite=lite, defaultVelocity=80, stopTick=3500))
```

```text
tick (960 PPQ)     2880       3360     3500
55 / velocity 80   |====================|
60 / velocity 84              |=========|
MIDI channel 1     903750     903c54   803700 803c00
```

## Local transport

One UTF-8 JSON object per process, up to 2 MiB. Python uses `Session(dsp_library=None).handle(data: bytes) -> dict`. The CLI writes one JSON response and exits 0 for success or 1 for a protocol error. Read `error.code`, `error.message` and optional `error.sdkCode`. Unknown operations fail closed. Use `describe` with empty arguments for limits and availability. Availability belongs to the current host configuration. Each invocation checks its own profile. Only listed operations are exposed. No SDK export, ABI change, remote service or automatic adoption.

| op | args | result |
|---|---|---|
| project.create | lite (base64), projectId, title (manifest only) | candidate (base64 OSTFP 1.4.0), scoreSha256 (Core 5.4.0) |
| audio.gain | samples (mono), linearGain | samples (float32), no resampling |
| device.simulate | lite (base64), defaultVelocity, stopTick | events ordered by tick, releases first, simulated true |
| device.rehearse | steps (virtual milliseconds) | journal with state, outcomes and simulated MIDI/OSC packets |
| device.receive | epoch, frames (local elapsed milliseconds and OSC hex) | journal with receiver state and local release packets |
| device.ensemble | devices (id, epoch, frames), optional stopAtMs | shared journal with deviceId and per-receiver state |
| device.align | devices (id, epoch, anchors, frames) | clocks, journal and cue spreads in integer microseconds |

Use the same trusted absolute library path for CLI `--dsp-library`, Python construction and the optional test environment variable `OSTF_TEST_DSP`. Never take that path from a request. ABI 1 and the gain ID are required. With the library enabled, `{"protocol":"ostf-local/1","op":"audio.gain","args":{"samples":[-1,0,0.25,1],"linearGain":0.5}}` returned samples `[-0.5,0,0.125,0.5]`.

The simulation uses [0, stopTick) and truncates held notes at stopTick. OSC address `/note` carries two big-endian int32 values, pitch and velocity, with zero for release. This mapping is local to the example. Same-pitch overlap and zero attack velocity are refused. Tick positions do not specify wall time.

## virtual-device/1

[Adapter](../../../../tools/virtual_device.py) · [Tests](../../../../tools/test_virtual_device.py) · [UDP loopback](../../../../tools/check_device_loopback.py)

```powershell
$env:PYTHONPATH = "sdk/python/src;tools"
'{"protocol":"ostf-local/1","op":"device.rehearse","args":{"steps":[{"atMs":0,"action":"connect"},{"atMs":0,"action":"inspect"},{"atMs":0,"action":"arm"},{"atMs":10,"action":"on","epoch":1,"seq":1,"pitch":60,"velocity":90},{"atMs":30,"action":"disconnect"}]}}' | python tools/external_session.py
python -m unittest test_virtual_device test_external_session -v
python tools/check_device_loopback.py
```

```text
 0 ms   connect → inspect → arm (epoch 1)
10 ms   on 60 → 90 3c 5a
30 ms   disconnect → 80 3c 00 → disarmed
        connect → inspect → arm (epoch 2) → old epoch rejected
```

Each request starts disconnected. Submit 1–512 steps in nondecreasing order from 0 to 60000 ms. Invalid fields reject the whole trace. Check each journal outcome for state errors. The virtual host permits eight distinct pitches on channel 1. Each arm increments epoch and starts seq at 1 for on, off and heartbeat. A correctly sequenced command consumes its number even on duplicate-note, inactive-note or voice-limit. Replays and gaps do not advance it.

Only heartbeat renews the 250 ms lease. Expiry runs before a command at the deadline and after the final step if still armed. Stop, disconnect, timeout and emergency clear active notes and invalidate inspection. Emergency persists across reconnect until reset while connected. All permissions here are simulated. The separate loopback check replays packets to its own localhost socket without timing them. It does not model packet delivery after an actual link failure.

## osc-receiver/1

[Receiver](../../../../tools/device_receiver.py) · [Wire tests](../../../../tools/test_device_receiver.py) · [UDP trial](../../../../tools/check_receiver_loopback.py) · [Independent Node encoder](../../../../tools/external_client.mjs)

For a stuck note, send note 60 as sequence 1, omit its release and deliver heartbeat 3. The receiver emits MIDI `803c00` and OSC `/note 60 0` locally. It rejects subsequent packets until the host arms a newer epoch. This example uses the offline CLI. It opens no socket.

```powershell
$env:PYTHONPATH = "sdk/python/src;tools"
'{"protocol":"ostf-local/1","op":"device.receive","args":{"epoch":1,"frames":[{"atMs":10,"osc":"2f6f7374662f312f6e6f7465000000002c6969696900000000000001000000010000003c0000005a"},{"atMs":20,"osc":"2f6f7374662f312f62656174000000002c6969000000000100000003"}]}}' | python tools/external_session.py
python -m unittest test_device_receiver test_virtual_device test_external_session -v
python tools/check_receiver_loopback.py
```

Each trace starts a new virtual receiver at 0 ms. Supply a positive signed int32 epoch and 0–512 frames of at most 40 bytes each in nondecreasing order from 0 to 60000 ms. Invalid envelopes return `request`. The two experimental OSC addresses use big-endian int32 arguments and share one sequence starting at 1. They leave the existing `/note` output unchanged.

| OSC address | Type tag | Arguments |
|---|---|---|
| /ostf/1/note | ,iiii | epoch, seq, pitch 0–127, velocity 0–127 (zero releases) |
| /ostf/1/beat | ,ii | epoch, seq |

Malformed packets, other epochs and replays cannot renew the deadline. A gap, conflicting note, ninth voice, inactive release or clock regression halts the receiver. A valid heartbeat renews the lease. Expiry wins at equality and the trace advances through final silence. No state or replay protection spans CLI invocations. Epochs do not authenticate a sender.

The separate UDP trial binds both endpoints to 127.0.0.1. It omits release 3 after pitches 60 and 64, then sends heartbeat 4. After local rearming it rejects the old release, plays 67, accepts a heartbeat and closes the sender. The receiver waits on its own clock and clears 67. No physical output is attached.

Windows x64, CPython 3.12.14, ten consecutive trials. Milliseconds from the 250 ms deadline to the receiver's timeout check using `perf_counter_ns`, in run order.

```text
0.6628  1.7069  0.5526  0.6651  14.7335  0.5907  3.1728  0.0982  14.7051  15.8424
```

These observations include host scheduling. They do not bound audio latency, actuator stopping time or network jitter.

<a id="ensemble"></a>
## osc-ensemble/1

[Receiver](../../../../tools/device_receiver.py) · [CLI example](../../../../tools/external_client.mjs) · [Tests](../../../../tools/test_device_ensemble.py) · [UDP measurements](../../../../tools/check_ensemble_loopback.py)

Each device uses the `device.receive` contract with its own epoch, sequence, voices and heartbeat deadline. All start armed at zero. Supply 2–8 unique case-sensitive IDs matching `[A-Za-z][A-Za-z0-9_-]{0,31}` and at most 512 frames in total. Invalid input rejects the whole trace. Transport faults stay local. The optional integer `stopAtMs` (0–60000) disarms all remaining receivers before expiry or frames at that time. The journal orders timed stops before frames, then sorts by ID and keeps input order within each receiver. No socket opens in the CLI.

```text
shared clock     10 ms       30 ms        40 ms          50 ms
left             C4 on ───── gap → off
right            C4 on ────────────────── heartbeat ───── host stop → off
```

```powershell
$env:PYTHONPATH = "sdk/python/src;tools"
node tools/external_client.mjs python
python -m unittest test_device_ensemble test_device_receiver test_virtual_device test_external_session -v
python tools/check_ensemble_loopback.py
```

The separate Windows x64 trial used two UDP loopback pairs, two receiving threads and one CPython 3.12.14 performance clock. Both peers received pitch 60 with a target onset of 10 ms. A released at a target of 30 ms and then played pitch 62. B received its release normally, missed it and received sequence 3 at a target of 50 ms, or received nothing after onset and expired at 250 ms. The sender alternated dispatch order. Each cell gives the median and maximum absolute difference between receiver timestamps in milliseconds over 10 trials per row.

| B / UDP | Onset | Release |
|---|---:|---:|
| Normal | 0.131 / 0.258 | 0.098 / 0.182 |
| Missing release, then heartbeat | 0.109 / 10.922 | 14.678 / 32.510 |
| Silence after onset | 0.092 / 0.251 | 222.821 / 233.743 |

These times include sender and receiver scheduling and deliberate waits. They measure when software handled the packets or detected expiry. No measurements cover separate host clocks, audio output or physical devices.

<a id="clock"></a>
## osc-clock/1

[Implementation](../../../../tools/device_clock.py) · [Synthetic clocks](../../../../tools/check_device_clock.py) · [Node client](../../../../tools/external_client.mjs) · [Boundary tests](../../../../tools/test_device_clock.py)

```powershell
$env:PYTHONPATH = "sdk/python/src;tools"
python tools/check_device_clock.py
python -m unittest test_device_clock test_device_ensemble test_device_receiver test_virtual_device test_external_session
node tools/external_client.mjs python
```

Each of 2–8 devices supplies its own ID, epoch, 3–32 paired observations `{hostUs, localUs}` and ordered `{localUs, osc, cue?}` frames. Use the ensemble ID rules for IDs and cues, with each cue unique per device. The total frame budget is 512. Local timestamps are integers from 0 to 2^53−1. Both anchor columns must strictly increase. The shared host interval starts at 0 and lasts 1–60 seconds. Reject frames outside the anchors. The caller supplies corresponding observations from the same capture.

The first and last pairs define a linear mapping. The receiver reports local rate deviation in ppm. A fast clock has positive drift. Reject rates beyond ±1000 ppm and intermediate observations more than 250 µs from the fitted host time. These are experimental acceptance limits. The receiver uses integer local time for the 250 ms watchdog, including expiry at equality. Remaining voices are released at capture end. Only the resulting journal is translated to host time using rational arithmetic and rounding to the nearest microsecond, ties to even.

Match cues explicitly across all devices on accepted note starts or accepted note ends. Different pitches are allowed. A missing cue, rejected packet or mixed edge returns `matched: false`. Each spread is the latest minus the earliest timestamp. The following maxima cover four attacks and four releases per case, two synthetic devices, 40 seconds and 416 total frames per case. The drift cases use local origins of 50 and 10 ms with rates of +200 and −100 ppm.

| Synthetic case | Raw µs | Origin only µs | Aligned µs |
|---|---:|---:|---:|
| Shared clock | 0 | 0 | 0 |
| Different origins and rates | 51730 | 11730 | 0 |
| Same clocks with 3000 local µs added to B's notes | 48730 | 8730 | 3000 |

The comparison uses supplied anchors and assumes constant rate. Delay between anchors, timestamp noise and clock resets can invalidate this assumption. No network synchronization or physical playback is performed.

## Planned boundaries

Keep MCP, HTTP and other clients on the control path. Route future Tools edits through negotiated proposals and host review. Before enabling physical output, require a host-owned device allowlist, bounded commands, explicit authorization, clock mapping, expiring sessions, independent watchdog and emergency stop. Log acknowledgements and faults. Require a fresh state check and rearming after loss of contact. Test disconnect, timeout, replay and jitter on a simulator before hardware trials. Audio callbacks need a separate measured execution path. No live transport, safety guarantee, full semantic validation, DAW or robot evidence.
