# OSTF Tools · MIDI audition and take adoption

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tool-session/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tool-session/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tool-session/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/tool-session/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)
機械支援による解説 · Machine-assisted guide · Traducción asistida · 机器辅助

<a id="installed-midi-session"></a>
## Python SDK preview · MIDI session

[Python API](../../../sdk/python/README.md#midi-session-preview) · [Installed consumer](../../../../../../examples/sdk/tool-session/installed_session.py) · [Core fixture](../../../../../../examples/sdk/core-note-window/selection.ostf)

- 日本語 — 開発版wheelの `ostf_sdk.midi_session` を使うと、サンプルのアダプターをコピーせずに試聴と採用を分けられます。試聴開始後の出力権限と、停止後の選択範囲を再確認します。採用は既存の2テイクを保ち、3番目を追加してCompを切り替えます。音源と保存はホストが担当します。
- English — The development wheel ships the session independently of the sample adapter. Audition rechecks routing after start. Adoption rechecks selection after stopping, retains two takes and selects a new third take through its Comp. The host owns audio and storage.
- Español — La versión preliminar de Python comprueba la salida tras iniciar la escucha y la selección al detenerla. Conserva las dos tomas anteriores y activa la tercera mediante su Comp. El anfitrión gestiona audio y almacenamiento.
- 简体中文 — 开发版 Python wheel 在试听启动后复查输出权限，停止后复查选择范围。保留原有两条录音，添加第三条并通过 Comp 采用。音源和保存由宿主管理。

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation midi
```

The Windows x64 replay installs the development wheel and npm package, then runs a separate JavaScript Tool with Python memory and SQLite consumers. The isolated folder omits `session.py`. It checks callbacks and score bytes. Speaker output, independent DAWs and native plug-in execution are separate tests. The diagram below still describes the observed selection and take switch. The development module edits only the affected JSON tokens. The original example and released-package replay below retain their previous behavior.

<a id="ja"></a>
## 日本語

[Python](../../../sdk/python/README.md#tools-negotiation) · 試聴を提示するには、開始、停止、トラック音源への出力がすべて必要です。停止機能がなければ `None` が返ります。機能名が1つでも `{"stop"}` のように集合で渡します。

[TypeScript / JavaScript](../../../sdk/typescript/README.md#tools-negotiation) · 選択範囲の試聴には開始・停止・音源出力の3機能が必要です。停止がなければ試聴を提示しません。合意しても編集は実行されません。

[Core Audio](../../../docs/MAC_PLUGINS.md#continuous-output) · 同じ音源と出力を開いたまま3区間を連続試聴し、独立再生と左右PCMが一致しました。最大8区間、合計10秒までを事前に指定します。

[Core Audio](../../../docs/MAC_PLUGINS.md#core-audio) · VST3の可変テンポ試聴とオフライン途中停止を44.1・48・96 kHzで確認。既定出力は48 kHzで消音前の左右PCMが一致。48 kHzの消音出力で、停止指示と切断の両方で余韻の後に無音になり、次の音が鳴らないことを確認。 停止後に同じVST3音源で別の範囲を試聴し、新規音源の左右PCMと完全一致。 実DAWとスピーカーは未検証。

同一プロセス内でVST3を2台同時に動かし、片方の変更とUndoがもう片方の値・PCM・状態バイトに影響しないことを確認しました。別の試験ではVST3同士とVST3＋CLAPをOSTFPに保存し、再起動後に2系統の音声と機器の対応を照合しました。ToolsGainの試聴案を選択トラックのNoteInstrument.vst3で鳴らし、2音のPCMと途中停止後の無音を確認しました。選択範囲の途中でテンポを変え、44.1・48・96 kHzでフレームを直接指定した場合と全サンプルが一致しました。オフライン試験です。実DAWとスピーカー出力は未検証です。

**VST3としての発見**　ホストが検索する場所に対応OS・CPU用のバンドルを置きます。ホストがモジュールをロードし、ファクトリーから対象クラスを列挙して、IComponentを生成できることが前提です。通常のVST3一覧への表示だけでは、OSTF Toolsの対応は分かりません。

**OSTF Toolsとしての発見と実行**　制御スレッドで実インスタンスの発見IIDを照会し、記述子を読み取ります。名前やメーカー名で判定しません。実行には同じインスタンスの共通提案IID、合意した改訂・操作・対象、ホストが選択範囲で提供できる必須能力が必要です。挿入時と適用前に再照会します。

**試聴**　開始・停止・選択トラックの音源への出力を個別に照会します。1つでも欠ければ開始しません。開始後の出力失敗や切断時にも停止します。スコアもUndo履歴も変えません。

**編集**　メロディートラックの既存Take Group全体を選択します。既存の2テイクを保持し、3番目のテイクと独立した再生用クリップを追加します。ホストが採用するCompと再生フラグを一括変更し、Undo 1回で元のバイト列を復元します。別プロジェクト、改訂・内容・対象範囲の変化、能力の消失があれば適用を拒否します。

<a id="en"></a>
## English

[Python](../../../sdk/python/README.md#tools-negotiation) · Audition requires start, stop and track output. Missing stop yields `None`. Pass even a single feature as a collection such as `{"stop"}`.

[TypeScript / JavaScript](../../../sdk/typescript/README.md#tools-negotiation) · The sample offers audition only with start, stop and track output. Removing stop hides audition. Agreement does not apply an edit.

[Core Audio](../../../docs/MAC_PLUGINS.md#continuous-output) · Three scheduled ranges on one instrument and one open output matched independent stereo renders. Queue up to eight ranges totalling ten seconds.

[Core Audio](../../../docs/MAC_PLUGINS.md#core-audio) · VST3 tempo changes and offline early stop passed at 44.1, 48 and 96 kHz. Both channels matched before muting the default output at 48 kHz. Stop and disconnect released the voice and cancelled the next note on the muted 48 kHz output. After stopping, the same VST3 processor played a different selection with identical stereo PCM to a fresh instance. External DAWs and speakers remain untested.

Two VST3 instances ran in one process with isolated values, PCM and state during edits and Undo. Separate OSTFP runs reopened a VST3 pair and a VST3 plus CLAP pair, checking both PCM streams and device bindings. ToolsGain audition drove NoteInstrument.vst3 on the selected track. The offline host checked two tones and silence following early stop at 44.1, 48 and 96 kHz. With tempo changes inside the selection, every sample matched direct frame scheduling. No external DAW or speaker test.

A VST3 scan needs a compatible bundle in a scanned location, successful module loading, factory enumeration and component creation. Query the live component for discovery and validate its descriptor. To run, recheck the same instance for proposal support, shared revision, operation, target and all required host features.

Audition requires separate start, stop and selected-track instrument output capabilities. It leaves the score and history unchanged. Editing adds a third take and its own output, switches the saved Comp and flags together, and preserves both originals. A changed project, revision, score, selection or lost capability blocks Apply. One Undo restores the original bytes.

<a id="es"></a>
## Español

[Python](../../../sdk/python/README.md#tools-negotiation) · La escucha requiere inicio, parada y salida de pista. Si falta la parada, se devuelve `None`. Pase incluso una sola función como colección, por ejemplo `{"stop"}`.

[TypeScript / JavaScript](../../../sdk/typescript/README.md#tools-negotiation) · La escucha requiere inicio, parada y salida de pista. Si falta la parada, no se ofrece la escucha. El acuerdo no aplica cambios.

[Core Audio](../../../docs/MAC_PLUGINS.md#continuous-output) · Tres intervalos con el mismo instrumento y la misma salida abierta coincidieron con reproducciones estéreo independientes. Se programan hasta ocho intervalos con un máximo total de diez segundos.

[Core Audio](../../../docs/MAC_PLUGINS.md#core-audio) · Se verificaron los cambios de tempo VST3 y la parada anticipada sin conexión a 44,1, 48 y 96 kHz. Ambos canales coincidieron antes de silenciar la salida predeterminada a 48 kHz. En la salida silenciada a 48 kHz, al detener o desconectar se comprobó la cola en los datos PCM y no se inició la nota siguiente. Tras la parada, el mismo procesador VST3 reprodujo otro intervalo con PCM estéreo idéntico al de una instancia nueva. Sin pruebas en DAW externos ni altavoces.

Dos instancias VST3 en el mismo proceso conservaron valores, PCM y estados independientes al editar y deshacer. En pruebas separadas se reabrieron archivos OSTFP con dos VST3 y con VST3 y CLAP. Se verificaron ambos flujos PCM y los dispositivos. ToolsGain envió dos notas a NoteInstrument.vst3 en la pista seleccionada. Se verificaron el PCM y el silencio tras la parada anticipada a 44,1, 48 y 96 kHz. Con cambios de tempo dentro de la selección, cada muestra coincidió con la programación directa por fotogramas de audio. Prueba sin conexión, sin DAW externo ni altavoces.

Para descubrir un VST3, el host debe encontrar un paquete compatible, cargar el módulo, enumerar las clases y crear el componente. Consulta la interfaz de descubrimiento y valida el descriptor de la instancia. Para ejecutar, comprueba en esa instancia la interfaz de propuestas, la revisión, la operación, el destino y las capacidades requeridas.

La escucha exige inicio, parada y salida al instrumento de la pista seleccionada. No cambia la canción ni el historial. La edición conserva las dos tomas y añade otra con su propia salida. La selección de Comp y los estados de reproducción cambian juntos. Si cambian el proyecto, la revisión, el contenido, la selección o las capacidades necesarias, se rechaza la operación. Deshacer recupera los bytes originales.

<a id="zh"></a>
## 简体中文

[Python](../../../sdk/python/README.md#tools-negotiation) · 试听需要开始、停止和轨道输出。缺少停止能力时返回 `None`。即使只有一个能力，也请传入 `{"stop"}` 这样的集合。

[TypeScript / JavaScript](../../../sdk/typescript/README.md#tools-negotiation) · 试听需要开始、停止和轨道输出。缺少停止能力时不提供试听。协商成功不会执行编辑。

[Core Audio](../../../docs/MAC_PLUGINS.md#continuous-output) · 保持同一音源和输出开启，连续试听三个区间，双声道 PCM 与独立渲染一致。可预设最多八个区间，总长不超过十秒。

[Core Audio](../../../docs/MAC_PLUGINS.md#core-audio) · 已在 44.1、48 和 96 kHz 下验证 VST3 变速试听和离线提前停止。48 kHz 默认输出静音前的双声道 PCM 完全一致。在 48 kHz 静音输出下，停止和断开连接均保留了尾音，并取消了下一个音符。 停止后用同一 VST3 音源试听另一区间，双声道 PCM 与新实例完全一致。 尚未验证外部 DAW 和扬声器。

在同一进程中同时运行两个 VST3 实例，验证编辑和撤销时参数、PCM 和状态互不影响。另行保存并重新打开两个 VST3 以及 VST3 与 CLAP 组合的 OSTFP，核对两路音频与设备绑定。ToolsGain 的试听提案通过所选音轨的 NoteInstrument.vst3 发声。离线验证了两个音的 PCM 和提前停止后的静音。在选区内更改速度后，44.1、48 和 96 kHz 的输出与直接指定采样帧的结果逐样本一致。未测试外部 DAW 或扬声器。

VST3 宿主需要在扫描路径中找到兼容的插件包，加载模块，枚举类并创建组件。查询实际组件的发现接口并验证描述信息。执行时还需确认同一实例的提案接口、共同版本、操作、目标和宿主能力。

试听需要分别查询开始、停止和向所选音轨的乐器输出的能力。试听不会改变歌曲或撤销历史。编辑时保留两个原有录音版本，添加第三个版本和独立的播放片段，同时更新选中的 Comp 和播放标志。工程、修订、内容、选区发生变化或缺少必要能力时拒绝应用。一次撤销即可恢复原始字节。

[自動停止の試聴 · Audible stop demo · Parada automática · 自动停止](../../../docs/MAC_PLUGINS.md#live-stop) · `--play-stop`

[停止後の再試聴 · Replay after stop · Reanudar la escucha · 停止后再次试听](../../../docs/MAC_PLUGINS.md#replay) · `test_replay_generic`, `test_replay_default`

<a id="python-negotiation"></a>
## Python · Stable negotiation

[Wheel consumer](../../../../../../examples/sdk/tool-session/negotiation.py) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50974372098) · [Python API](../../../sdk/python/README.md#tools-negotiation)

The [same selection table](#negotiation) applies to Python with `None` for no agreement. The isolated consumer checks both imports, keyword arguments and 2,048 combinations. It clears the returned operation list and negotiates again to check independence. This example uses decoded declarations. Host execution and edit approval require separate checks.

```sh
python tools/check_python_tool_negotiation.py
python tools/check_python_tool_negotiation.py --baseline ostf_sdk_development-1.1.27-py3-none-any.whl
```

The first command builds a wheel from the checkout. The optional second command checks the supplied wheel against the published receipt before installation. Each uses a new temporary virtual environment.

<a id="negotiation"></a>
## TypeScript · Stable negotiation

[Strict consumer](../../../../../../examples/sdk/tool-session/negotiation.mts) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50958763943) · [SDK 1.1.27 receipt](../../../../../releases/receipts/SDK-1.1.27.json)

| Host at the selected range | Tool offers | Agreement |
| --- | --- | --- |
| 1, 2 · start, stop, track-output | 2, 3 · listen | 2 · listen |
| 1, 2 · start, track-output | 2, 3 · listen | null |
| 1 · start, stop, track-output | 2, 3 · listen | null |

The example names are fixture IDs. The matrix covers 8 host revision sets × 8 tool revision sets × 32 combinations of five features. Run from the checkout with Node 22 or later, npm and Python 3. Both SDK paths are imported from a temporary installation. The optional last command verifies the baseline hash before installation.

```sh
npm ci --prefix sdk/typescript --ignore-scripts
npm run build --prefix sdk/typescript
python tools/check_tool_negotiation.py
python tools/check_tool_negotiation.py --baseline ostf-sdk-development-1.1.27.tgz
```

## Optional draft contract · revision 1

[Discovery and proposal ABI](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp) · [Tools draft](../../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [Editing Profile](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

| Stage | Gate |
|---|---|
| OSTF discovery | IComponent → queryInterface → IToolDiscovery `20FDA269-4A56-44E5-9749-5EF691965433` → getToolDescription |
| Invocation | Same IComponent → IToolProposal `3F0C1B63-0C31-4662-8D38-F14AFC3E2453` → getProposal. No fallback after refusal |
| `example.org/audition-midi-v1` | `audition-start`, `audition-stop`, `track-instrument-output` |
| `example.org/add-adopt-midi-take-v1` | `midi-take-add`, `comp-select`, `edit-transaction`, `undo` |

Use the SDK's platform TUID macros. Release queried references. Size and copy on the control thread with identical input. Each descriptor, request and response is UTF-8 JSON up to 65,536 bytes without BOM or terminal NUL. The transport target is `track-tick-range`. Host features are queried for the selected track. A tool can require more capabilities. A missing feature disables only the affected operation.

[Host adapter](../../../../../../examples/sdk/tool-session/session.py) · [Tool process](../../../../../../examples/sdk/tool-session/tool.mjs) · [Independent consumers](../../../../../../examples/sdk/tool-session/consumer.py) · [Source score](../../../../../../examples/sdk/core-note-window/selection.ostf)

1. Call `Session.discover()` for the descriptor and `available(scope)` for negotiated operations. The host owns `Selection(track, start, end, group)` in half-open Source Ticks. Omit group for audition. Editing requires one existing, fully selected melodic Take Group with fixed selection.
2. `prepare(op, scope)` sends the negotiated envelope. Its input binds project instance, revision, original SHA-256, trackId, startTick, endTick and ppq. Editing also binds groupId and activeCompId. The reply echoes operation and input as context and supplies 1–128 notes with relative integer start, positive duration, pitch 0–127 and velocity 1–127. Editing adds a fresh ID prefix. No direct project writes are available through this interface.
3. The host reviews `validate(plan)` before calling `apply(plan)`. Recheck selection, features and immutable snapshot. Reject invalid gates, references, collisions and stale proposals. Audition returns a host voice token internally. Call `stop()` on dismissal and `disconnect()` on close. Route only through the selected instrument.
4. Serialize selection changes on the control thread. In `commit(base, scope, score)` compare project, revision, original bytes and selection at the write boundary. Save the disabled candidate, separately identified output, full source region, Comp, flags and history as one transaction. `undo(receipt)` checks the committed state and restores the original bytes under a fresh revision. A later save wins.

```text
Source Tick · 480 PPQ       0          240       480       720        960
Before / Undo · MIDI 67                |-------------------|
Apply · MIDI 64             |--------------------|
Apply · MIDI 71                                  |--------------------|
```

## 実行 · Run · Ejecutar · 运行

Python 3.12 and Node 24, from the repository root with locked TypeScript dependencies available.

```powershell
npm --prefix sdk/typescript run build
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/tool-session/consumer.py
python examples/sdk/tool-session/replay.py DIRECTORY_WITH_WHEEL_AND_TGZ
```

[Isolated replay](../../../../../../examples/sdk/tool-session/replay.py) checks the [SDK 1.1.27 receipt](../../../../../releases/receipts/SDK-1.1.27.json) and copies the two installed runtime dependencies at lockfile versions. The isolated package replay uses the JS transport. The [Mac VST3 run](../../../docs/MAC_PLUGINS.md) uses the same acceptance cases through the existing proposal IID and adds a malformed-request check. Memory records instrument callbacks. SQLite exercises edit-only persistence, a competing writer, rollback and reopening. The [Mac instrument host](../../../../../../examples/sdk/tool-session/instrument.py) uses the [tempo map and exact selection origin](../../../docs/MAC_PLUGINS.md#tempo-audition) to convert selection-relative ticks to frames and sends note events to a second VST3 process. The [native acceptance](../../../../../../examples/sdk/tool-session/vst3_consumer.py) measures stereo PCM. No DAW, hardware output or complete profile certification is claimed. Core 6.0.0 input is bounded to 262,144 bytes. Editing reserializes the JSON and excludes Clip Choices, dynamic selection, generation and extensions. Keep the original for Undo. The example IDs remain optional. The development Python module above uses the same wire contract without changing the native ABI or Core schema.
