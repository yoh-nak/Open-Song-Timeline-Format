# OSTF Tools · VST3 and CLAP on macOS

[![English](../../../images/nav/lang-en.svg)](../../en/docs/MAC_PLUGINS.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/MAC_PLUGINS.md) [![Español](../../../images/nav/lang-es.svg)](MAC_PLUGINS.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/MAC_PLUGINS.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../MAC_PLUGINS.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

機械支援による解説 · Machine-assisted guide · Traducción asistida · 机器辅助

<a id="ja"></a>
## 日本語

[Core Audio](#continuous-output) · 同じ音源と出力を開いたまま3区間を連続試聴し、独立再生と左右PCMが一致しました。最大8区間、合計10秒までを事前に指定します。

[Core Audio](#core-audio) · VST3の可変テンポ試聴とオフライン途中停止を44.1・48・96 kHzで確認。既定出力は48 kHzで消音前の左右PCMが一致。48 kHzの消音出力で、停止指示と切断の両方で余韻の後に無音になり、次の音が鳴らないことを確認。 停止後に同じVST3音源で別の範囲を試聴し、新規音源の左右PCMと完全一致。 実DAWとスピーカーは未検証。

同一プロセス内でVST3を2台同時に動かし、片方の変更とUndoがもう片方の値・PCM・状態バイトに影響しないことを確認しました。別の試験ではVST3同士とVST3＋CLAPをOSTFPに保存し、再起動後に2系統の音声と機器の対応を照合しました。ToolsGainの試聴案を選択トラックのNoteInstrument.vst3で鳴らし、2音のPCMと途中停止後の無音を確認しました。選択範囲の途中でテンポを変え、44.1・48・96 kHzでフレームを直接指定した場合と全サンプルが一致しました。オフライン試験です。実DAWとスピーカー出力は未検証です。

4つのバンドルはUniversal 2です。Apple Siliconのネイティブ実行とRosetta経由のx86_64実行で確認しました。Intel Mac実機は未検証です。

macOSで参照ホストがバンドルを読み込み、ゲインを変更して出力を検査します。古い値を前提にした変更を拒否し、逆操作で元の状態バイトに戻します。別プロセスでは編集済み状態を読み込んで出力を再検査します。VST3の一般プラグインとOSTF Tools対応クラスは別々に判定します。CLAPのテストは標準のパラメーター・状態拡張を使います。

バンドルは開発用のアドホック署名です。実DAWのスキャン、DAWのUndo履歴、任意の市販製品、プリセット一覧はこの試験の範囲外です。

<a id="en"></a>
## English

[Core Audio](#continuous-output) · Three scheduled ranges on one instrument and one open output matched independent stereo renders. Queue up to eight ranges totalling ten seconds.

[Core Audio](#core-audio) · VST3 tempo changes and offline early stop passed at 44.1, 48 and 96 kHz. Both channels matched before muting the default output at 48 kHz. Stop and disconnect released the voice and cancelled the next note on the muted 48 kHz output. After stopping, the same VST3 processor played a different selection with identical stereo PCM to a fresh instance. External DAWs and speakers remain untested.

Two VST3 instances ran in one process with isolated values, PCM and state during edits and Undo. Separate OSTFP runs reopened a VST3 pair and a VST3 plus CLAP pair, checking both PCM streams and device bindings. ToolsGain audition drove NoteInstrument.vst3 on the selected track. The offline host checked two tones and silence following early stop at 44.1, 48 and 96 kHz. With tempo changes inside the selection, every sample matched direct frame scheduling. No external DAW or speaker test.

All four Universal 2 bundles ran on Apple Silicon natively and as x86_64 under Rosetta. Physical Intel Macs remain untested.

The macOS reference hosts load bundles, check gain against audio, reject a stale edit, reverse the edit to the original state bytes and recall the edited state in a fresh process. The VST3 host distinguishes an OSTF Tools class from an ordinary device. CLAP uses its parameter and state extensions. Local ad hoc signatures are for development. DAW scanning and history, commercial products, and preset lists remain untested here.

<a id="es"></a>
## Español

[Core Audio](#continuous-output) · Tres intervalos con el mismo instrumento y la misma salida abierta coincidieron con reproducciones estéreo independientes. Se programan hasta ocho intervalos con un máximo total de diez segundos.

[Core Audio](#core-audio) · Se verificaron los cambios de tempo VST3 y la parada anticipada sin conexión a 44,1, 48 y 96 kHz. Ambos canales coincidieron antes de silenciar la salida predeterminada a 48 kHz. En la salida silenciada a 48 kHz, al detener o desconectar se comprobó la cola en los datos PCM y no se inició la nota siguiente. Tras la parada, el mismo procesador VST3 reprodujo otro intervalo con PCM estéreo idéntico al de una instancia nueva. Sin pruebas en DAW externos ni altavoces.

Dos instancias VST3 en el mismo proceso conservaron valores, PCM y estados independientes al editar y deshacer. En pruebas separadas se reabrieron archivos OSTFP con dos VST3 y con VST3 y CLAP. Se verificaron ambos flujos PCM y los dispositivos. ToolsGain envió dos notas a NoteInstrument.vst3 en la pista seleccionada. Se verificaron el PCM y el silencio tras la parada anticipada a 44,1, 48 y 96 kHz. Con cambios de tempo dentro de la selección, cada muestra coincidió con la programación directa por fotogramas de audio. Prueba sin conexión, sin DAW externo ni altavoces.

Los cuatro paquetes Universal 2 se ejecutaron en Apple Silicon de forma nativa y como x86_64 mediante Rosetta. No se probó un Mac Intel físico.

Los hosts de referencia de macOS cargan los paquetes, comparan la ganancia con el audio, rechazan cambios obsoletos y recuperan los bytes originales al deshacer. Otro proceso restaura el estado editado. El host VST3 distingue la clase OSTF Tools del dispositivo normal. CLAP usa sus extensiones de parámetros y estado. La firma ad hoc es local. No se probaron el escaneo ni el historial de un DAW, los productos comerciales, ni la lista de preajustes.

<a id="zh"></a>
## 简体中文

[Core Audio](#continuous-output) · 保持同一音源和输出开启，连续试听三个区间，双声道 PCM 与独立渲染一致。可预设最多八个区间，总长不超过十秒。

[Core Audio](#core-audio) · 已在 44.1、48 和 96 kHz 下验证 VST3 变速试听和离线提前停止。48 kHz 默认输出静音前的双声道 PCM 完全一致。在 48 kHz 静音输出下，停止和断开连接均保留了尾音，并取消了下一个音符。 停止后用同一 VST3 音源试听另一区间，双声道 PCM 与新实例完全一致。 尚未验证外部 DAW 和扬声器。

在同一进程中同时运行两个 VST3 实例，验证编辑和撤销时参数、PCM 和状态互不影响。另行保存并重新打开两个 VST3 以及 VST3 与 CLAP 组合的 OSTFP，核对两路音频与设备绑定。ToolsGain 的试听提案通过所选音轨的 NoteInstrument.vst3 发声。离线验证了两个音的 PCM 和提前停止后的静音。在选区内更改速度后，44.1、48 和 96 kHz 的输出与直接指定采样帧的结果逐样本一致。未测试外部 DAW 或扬声器。

四个 Universal 2 插件包均通过了 Apple Silicon 原生运行和 Rosetta 下的 x86_64 运行测试。尚未在 Intel Mac 实机上验证。

macOS 参考宿主加载插件包，核对增益与音频输出，拒绝基于旧值的修改，撤销后恢复原始状态字节，并在新进程中恢复编辑后的状态。VST3 宿主区分 OSTF Tools 类和普通设备。CLAP 使用参数与状态扩展。临时签名仅供本地开发。此测试未覆盖实际 DAW 的扫描与撤销历史、商业插件或预设列表。

## macOS 15 · Reference hosts

| Bundle | Detection / load | Read → Apply → Undo | Recall in new process | Scope |
|---|---|---|---|---|
| ToolsGain.vst3 | CFBundle + factory, 2 classes | 35% → 25% → 35% | 25%, PCM 0.25 | Tool IID, proposal 121 → 120 ticks, separate gain device |
| PortableGain.clap | clap_entry + factory | 100% → 25% → 100% | 25%, PCM 0.25 | Stereo gain, params, state |
| NoteInstrument.vst3 | Component + processor | −12.5 semitones accepted, 12x rejected | — | Tuning controller and stereo audition PCM |
| SineInstrument.clap | clap_entry + factory | — | — | Native note test |

[Universal 2 results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50717603545/job/156502227192) · [Apple Silicon run](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50717310666) · [Universal 2 workflow](../../../../.github/workflows/mac-plugins.yml) · [VST3 host](../../../../sdk/cpp/tests/macos/host.cpp) · [CLAP host](../../../../sdk/portable-dsp/examples/clap/host_test.cpp) · [State and PCM checks](../../../../sdk/cpp/tests/macos/verify.py)

## ビルド · Build · Compilar · 构建

From the repository root on macOS with Xcode tools, CMake and Python 3.12. Use the pinned headers in the workflow. Set VST3_SDK_ROOT to the parent of pluginterfaces and CLAP_INCLUDE_DIR to the parent of clap/clap.h.

```sh
work="$(mktemp -d)"
archs="-DCMAKE_OSX_ARCHITECTURES=arm64;x86_64"
cmake -S sdk/portable-dsp -B "$work/core" "$archs" -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF -DPORTABLE_DSP_BUILD_C_API=ON
cmake --build "$work/core" --parallel 3
cmake --install "$work/core" --prefix "$work/install"
cmake -S sdk/cpp/tests/macos -B "$work/test" "$archs" -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=ON \
  -DCMAKE_PREFIX_PATH="$work/install" -DCLAP_INCLUDE_DIR="$CLAP_INCLUDE_DIR" -DVST3_SDK_ROOT="$VST3_SDK_ROOT"
cmake --build "$work/test" --parallel 3 --target mac_plugins
ctest --test-dir "$work/test" -R '^mac_plugins$' --no-tests=error -V
ls "$work/test/plugins"
```

Keep each .vst3 or .clap directory intact. The test opens the bundles by path and leaves system plug-in folders untouched. ToolsGain.vst3 implements the two optional [MIDI operations](../examples/sdk/tool-session/README.md). The other bundles are separate audio fixtures.

<a id="audition"></a>
## VST3 audition · 2026-12-21

[Measured run](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50727529954/job/156533669474) · [Host clock and routing](../../../../examples/sdk/tool-session/instrument.py) · [VST3 processor](../../../../sdk/cpp/tests/macos/audition.hpp) · [Acceptance](../../../../examples/sdk/tool-session/vst3_consumer.py)

The MIDI command below includes the original 48 kHz constant-tempo tests. The host maps the selected melody track to a dedicated NoteInstrument.vst3 instance. Source Ticks [240, 720) begin at preview frame 0. At 48 kHz and 120 BPM, each of the 480 ticks per quarter note spans 50 frames. Output is planar float32 stereo. The reference sine patch sends the same signal to both channels.

```text
Preview frame    0              12000          24000   24480
MIDI gate        | 64            | 71            |       |
Measured Hz      | 329.630       | 493.897       | tail  | silence
```

Frequency estimates use positive zero crossings in the interior of each gate. All 24,512 frames matched with blocks of 257 and 480 frames. A separate test disconnects at frame 4,097 of a longer preview, cancels the second attack and releases the active voice. The final 32 frames of the 512-frame release block and 90 further blocks were silent. Score bytes and Undo history stayed unchanged. The pipe is an offline test harness. It does not measure real-time latency.

<a id="tempo-audition"></a>
## Tempo changes · 2026-12-21

[Measured Mac run](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50737136923/job/156563810877) · [Clock tests](../../../../examples/sdk/tool-session/test_clock.py) · [Instrument host](../../../../examples/sdk/tool-session/instrument.py)

The preview starts at Source Tick 240 of a 480 PPQ score. The host maps each note edge with `read_core_source_frame_positions`, subtracts the exact frame position at Tick 240 and rounds once to the nearest even frame on ties. Notes ending and starting on one edge share its frame. Note Off precedes Note On. A gate shorter than one frame after rounding is rejected if both edges coincide.

```text
Source Tick    0        240      360      480      600      720
BPM            123.5    120       60       90      120
Preview                 | MIDI 64         | MIDI 71         |
Time                    0                 3/8 s             2/3 s
```

| Rate | Second attack | Final Note Off | Release frames | Frames compared |
|---|---:|---:|---:|---:|
| 44.1 kHz | 16,538 | 29,400 | 441 | 29,873 |
| 48 kHz | 18,000 | 32,000 | 480 | 32,512 |
| 96 kHz | 36,000 | 64,000 | 960 | 64,992 |

The 257-frame render matched the same processor driven at independently calculated boundaries with blocks of up to 512 frames. The comparison includes the release and 32 silent frames. Stopping immediately before the second attack canceled that note at all three rates. The host requires an explicit tempo map starting at Tick 0. It uses Source Ticks without repeat expansion.

Use `InstrumentHost("melody", instrument_command, rate=44100)` to select a rate. The default is 48000. The native probe accepts `--audition [44100|48000|96000]`. Run the clock tests from the repository root with `PYTHONPATH=sdk/python/src python3 examples/sdk/tool-session/test_clock.py -v`.

## Native acceptance · 2026-12-21

[CI log](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50719873300/job/156509382684) · [MIDI receiver](../../../../examples/sdk/tool-session/vst3_consumer.py) · [OSTFP replay](../../../../examples/sdk/tools-editing/check_mac_checkpoints.py)

```text
Same process     Start    Edit A    Edit B    Undo B    Undo A
VST3 A             35%       25%       25%       25%       35%
VST3 B             35%       35%       75%       35%       35%
```

Run from the tested checkout after the build above. Each checkpoint run needs a fresh output directory. The checkpoint adapter opens a probe process per device. The C++ test separately exercises shared process memory. The MIDI consumer keeps the same component for discovery and proposal delivery during each test.

```sh
export PYTHONPATH="$PWD/sdk/python/src"
python3 examples/sdk/tools-editing/check_mac_checkpoints.py "$work/test" "$work/checkpoints" "$(git rev-parse HEAD)"
python3 examples/sdk/tool-session/vst3_consumer.py "$work/test"
# On Apple Silicon with Rosetta
python3 examples/sdk/tool-session/vst3_consumer.py "$work/test" --intel
```

The VST3 pair and MIDI cases ran natively and through Rosetta. The OSTFP checkpoint runs used arm64. The VST3 Tool uses Foundation JSON on the control thread. The host still authorizes edits and owns the selected instrument route and undo history.

<a id="core-audio"></a>
## Core Audio · 2026-12-21

[macOS 15 run 50745624151](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50745624151) · `31b6102c758d4adbc938df1586c8db201ecf2174` · 18 tests each on arm64 and x86_64 via Rosetta.

| Audio Unit | Hz | Frames | Callbacks per run |
| --- | ---: | ---: | ---: |
| Generic Output | 44100 | 39061 | 51 |
| Generic Output | 48000 | 42512 | 56 |
| Generic Output | 96000 | 84992 | 111 |
| Default Output (muted) | 48000 | 42512 | 84 |

The [callback](../../../../sdk/cpp/tests/macos/output.cpp) feeds the selected NoteInstrument.vst3 in blocks of up to 512 frames. The [consumer](../../../../examples/sdk/tool-session/vst3_consumer.py) compares both float channels against the offline render including release. Generic Output uses manual pulls. Default Output uses device callbacks and captures PCM before muting. Counts may vary by device. Without a default device the muted test skips. The finite example supports up to 64 notes and 10 seconds including release. Latency and arbitrary plug-ins have not been tested.

ビルド後に音量を下げて試聴 · Lower the volume before audible playback after building · Baje el volumen antes de escuchar tras compilar · 构建后请调低音量再试听

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tool-session/vst3_consumer.py "$work/test" --play
```

<a id="live-stop"></a>
## Stop and disconnect · 2026-12-21

[macOS 15 acceptance](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50755917262) · `87725e3f1c0957df6d57d66881cef642483e03c2` · 21 tests per architecture.

| Muted default output at 48 kHz | Stop frame | Disconnect frame |
| --- | ---: | ---: |
| arm64 | 7680 | 8192 |
| x86_64 via Rosetta | 8704 | 5120 |

After the host reports `playing`, the independent consumer sends one ASCII `S` or closes its input pipe. The next processing block that observes the request discards future events and sends note-offs for active IDs. The host reports the actual frame and continues rendering to the original end for inspection. Both channels matched the offline stop at that frame through the 10 ms release and subsequent silence, including the cancelled second note. Score and Undo history stayed unchanged. Positions depend on scheduling and do not measure latency. Generic Output also stopped at frame 3845 at all three sample rates.

音量を下げて自動停止を試聴 · Lower the volume for the audible stop demo · Baje el volumen para probar la parada automática · 调低音量后试听自动停止

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tool-session/vst3_consumer.py "$work/test" --play-stop
```

<a id="replay"></a>
## Replay after stop · 2026-12-21

[macOS 15 acceptance](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50774111219) · `4eeebfc0dec1087b44802bedce89c0d63825dd2f` · 23 tests each on arm64 and x86_64 via Rosetta.

The consumer stops the preview of ticks [240, 720) during the first note. It compares both channels through the 10 ms release and 32 silent frames. The host reopens Core Audio with the same active VST3 processor. The second selection [0, 480) must match a fresh instance sample for sample on both channels. Neither audition changes the score or Undo history.

| Generic Output (Hz) | Stop frame | Frames before reopening | Second preview frames |
| --- | ---: | ---: | ---: |
| 44100 | 3845 | 4318 | 28035 |
| 48000 | 3845 | 4357 | 30512 |
| 96000 | 3845 | 4837 | 60992 |

At 44.1 kHz, the release and silence take 473 frames. The callback applies the stop before sizing the final block. The muted default output also ran at 48 kHz. This fixture reopens the output unit and makes no gapless playback or latency guarantee.

ビルド後の再試聴試験 · Replay checks after building · Pruebas tras compilar · 构建后验证再次试听

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tool-session/vst3_consumer.py "$work/test"
```

<a id="continuous-output"></a>
## Continuous output · 2026-12-22

[macOS 15 acceptance](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50943395719) · `bca83b8f04942c9935192f044e71eab0652fbd6a` · 26 tests each on Apple Silicon and Rosetta.

The [controller](../../../../examples/sdk/tool-session/vst3_consumer.py) prepares all ranges before playback. The [host](../../../../sdk/cpp/tests/macos/output.cpp) validates two to eight plans before opening one Audio Unit. Each plan retains the existing 64-note limit. Rendered duration including releases is limited to ten seconds. Each nonfinal plan supplies a local stop frame with space for the 10 ms release and 32 silent frames. The last uses -1 and plays to completion. Invalid later notes, oversized queues, short release space and an invalid final cut produced no PCM.

| Output | Hz | Stereo frames | Callbacks |
| --- | ---: | ---: | ---: |
| Generic | 44100 | 49763 | 65 |
| Generic | 48000 | 53780 | 70 |
| Generic | 96000 | 103220 | 135 |
| Default, muted | 48000 | 53780 | 106 |

48 kHz · フレーム位置 / Frame positions / Posiciones / 帧位置

```text
[240,720)  0 ---- stop 4097 ---- release + silence ---- 4609
[0,960)    4609 ---- stop 28756 ---- release + silence ---- 29268
[0,480)    29268 ---- natural end + release + silence ---- 53780
```

Both channels matched three fresh instances, including transitions inside a callback. No score or Undo changes. This sequence uses scheduled stops. Interactive replacement during playback, physical speakers and latency were not tested. Existing single-preview and live-stop modes remain separate.

ビルド後、音量を下げて試聴 · Lower the volume before playback after building · Baje el volumen antes de reproducir · 构建后调低音量再试听

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tool-session/vst3_consumer.py "$work/test" --play-chain
```
