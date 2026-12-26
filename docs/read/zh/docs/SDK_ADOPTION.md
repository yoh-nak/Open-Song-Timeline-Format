<a id="ostf-sdk-adoption-and-acceptance"></a>
# OSTF SDK 接入与验收

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_ADOPTION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_ADOPTION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_ADOPTION.md) [![简体中文](../../../images/nav/lang-zh.svg)](SDK_ADOPTION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../SDK_ADOPTION.md)



本开发资料以 SDK 1.0.0 与 OSTF 6.0.0 为基准。选择、界面、音频回调和输出设备由宿主管理。契约适用于 DAW、记谱应用、独立音频软件和插件。 [SDK 1.0.0 发布](releases/SDK-1.0.0.md) · [机器可读的 SDK 范围](../../../../sdk/SCOPE.json) · [开发者指南](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="run-and-share-the-reference-acceptance-matrix"></a>
## 运行并分享参考验收矩阵

在源码目录中使用 Python SDK 环境并先构建 TypeScript，或指向已安装的 Python 和 npm 包。运行器分别记录能力选择、离线 PCM、Tools 发现与编辑、MIDI 准备和 OSTFP 交接检查。提供本地 C ABI 库或 CLAP 参考二进制文件即可加入对应的原生检查。

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --native DSP_LIBRARY --sidechain --clap CLAP_HOST POLYPHONIC_MODULE --clap-notes NATIVE_NOTE_MODULE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --verify
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

每个新输出目录保存矩阵、执行记录和保留素材。矩阵记录通过、失败和跳过的项目，以及环境、SDK 版本、观测到的原生 ABI 和资料哈希。验证会重新计算哈希，并用保留的归档、预设和 WAV 重跑通过的 OSTFP 交接检查。若包含保留渲染用例，还会重新渲染图并核对绑定音频、延迟、速度、素材偏移及超出一个 Tick 的拒绝。请使用报告记录的 JavaScript SDK 版本。第三方 DAW、设备 I/O 与回调期限分别记录证据。

通过的 OSTF Tools 检查也会从保存的编辑提案、工程、撤销输出及发现跟踪中重新验证，并将结果摘要与采集时的摘要比较。若记录了源码身份，会核对该身份；发现检查还核对 SDK 包指纹。重放只读取采集证据，不启动 DAW、Tool 或参考宿主。

[参考验收运行器](../../../../examples/sdk/check-sdk-adoption.py)

<a id="render-saved-gain-steps-before-a-filter-and-delay"></a>
### 在滤波和延迟前处理保存的增益阶跃

参考 OSTFP 将 Production Session 中的归一化阶跃自动化轨绑定到增益参数。设备按增益、双抽头平均双二阶滤波器、三帧延迟的次序处理。每个阶跃自其源 Tick 处或之后的首个音频帧起生效。多个阶跃落在同一帧时采用较晚 Tick 的值。渲染的排他终点处的变更不参与处理。

参考测试在 Tick 8 改变速度，并验证 48 和 96 kHz。48 kHz 下，Tick 1 和 2 对应帧 1，Tick 9 和 12 对应帧 5。96 kHz 下这些点分别占据不同帧。C ABI 连续处理在四种块大小下均与独立计算的立体声 Float32 一致，包括四帧尾部。将增益移到滤波器之后会改变帧 4 的输出，接收器也会拒绝这样保存的设备次序。

在 44.1 kHz 下，Tick 8 和 Tick 9 都映射到第 4 帧，该帧采用 Tick 9 对应的增益。精确终点为第 25.725 帧，终点不计入输入。输入共 26 帧，之后是滤波器和延迟的 4 帧尾音。C ABI 复核将全部 30 帧与有理数参考结果进行比较。此前仅包含 48 和 96 kHz 的证据仍可复核。

```sh
python examples/sdk/check-saved-gain-series.py DSP_LIBRARY --export EVIDENCE
python examples/sdk/check-saved-gain-series.py --verify EVIDENCE
```

提供 C ABI 库时，原生验收矩阵会记录该测试。资料包括 OSTFP，以及 Float32 输入、期望和实测数据。复核重新编译保存的自动化轨并比对保存的输出，无需加载原生库。测量范围为通道推子前对合成立体声输入的离线处理。

<a id="replay-the-saved-gain-steps-in-a-clap-callback"></a>
### 在 CLAP 回调中重放已保存的增益阶跃

构建 Basic Graph CLAP 示例时启用 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`。导入 `dry.wav` 至立体声轨道的项目第零帧并插入 Portable DSP Basic Graph Preview。启动宿主时将 `OSTF_CLAP_PREPARED_GAIN_STEPS` 指向 `gain-steps.txt`, `OSTF_CLAP_NOTE_TRACE_DIR` 指向现有捕获目录，并设置 `OSTF_CLAP_CALLBACK_TIMING=1` 和 `OSTF_CLAP_CALLBACK_PCM=1`。以 48 kHz 从第零帧连续播放至少两秒。示例在激活时加载有上限的阶跃列表。回调使用 CLAP 秒位置，在滤波和延迟之前提交块内相对位置的增益事件。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --capture TRACE_JSON CALLBACK_PCM
```

Windows x64 上两个 DAW 捕获的 96,000 帧立体声 Float32 完全一致，包括滤波和延迟尾部。实测块大小为 144、480 和 1,024 帧。144 帧试验在第二块的第一帧应用了阶跃。工具分别核对 PCM 字节和耗时。试验覆盖连续播放和块起点的播放位置。

跳转试验使用另一份输入，从第 0 帧播放。在到达第 64,797 帧之前，不停止播放，直接跳到 48 kHz 的第 64,800 帧（1.35 秒）。滤波和延迟从空状态开始，并应用目的位置之前最后保存的增益。Windows x64 上的两个宿主都通过，一个调用了 CLAP 重置，另一个只改变了播放位置。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --prepare SEEK_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --capture TRACE_JSON CALLBACK_PCM
```

用 Windows 共享调试 CRT 构建开启跟踪的 CLAP 示例后，运行经过校准的参考宿主测试。每种采样率下精确核对前后跳转、显式重置和连续 512 块的音频。校准通过分配、释放和同步读取验证计数器。回调期间任一计数增长即为失败。实际 DAW 中的测量和保存序列的循环行为仍待验证。

```sh
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_basic_graph_saved_gain -V
```

要在 DAW 中进行 96 kHz 离线检查，请准备该采样率的连续输入。将 WAV 放在第 0 帧，插入同一个 CLAP 示例，以立体声 PCM24 导出前两秒，关闭抖动、归一化和额外尾部。将导出的 WAV 和回调记录一同提交，以分别对照源自 OSTFP 的预期输出。此测试的样本值可以用 PCM24 精确表示。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --capture TRACE_JSON CALLBACK_PCM --rendered-wave EXPORT.wav
```

Windows x64 的 DAW 在 96 kHz 下使用 144 和 1,024 帧的块，捕获并导出了与预期一致的 192,000 帧立体声音频。144 帧离线试验有五次回调超过名义周期，其耗时与 PCM 一致性分别记录。WASAPI 共享设备以 48 kHz 运行，96 kHz 硬件播放仍待验证。

在相同的准备和采集命令中添加 `--rate 44100` 即可验证 44.1 kHz 测试素材。Windows x64 上的 REAPER 7.86 和 Transit 0.7.6 都在 Float32 回调以及解码后的 PCM24 导出中复现了全部 88,200 个参考立体声帧。两个宿主使用相同的 CLAP 二进制文件。REAPER 使用 144 和 1,024 帧的块，Transit 使用 1,024 帧的块，并在边界处处理较短的块。在 144 帧的试验中，第 144 帧的增益变化位于下一块的起点。将导出偏移一帧时，在项目第 143 帧检测到差异。单独运行的 Windows Debug 参考宿主在 520 次回调中未观测到共享 CRT 的分配、释放或进程 I/O。测量范围包括 DAW 离线导出和参考宿主的资源。此已保存的调度尚未在 44.1 kHz 音频设备上验证播放。

在 Transit 的另一次 44.1 kHz 实时试验中，CLAP 插入点也复现了相同的 88,200 个 Float32 帧。采集到的 253 次回调均处理 441 帧，并在各自的 10 毫秒周期内完成。试验期间断开了轨道输出。该结果覆盖设备运行时的插件回调，设备输出采集仍需单独验证。

要验证已路由的实时播放，请准备连续播放素材并指定 `--origin 22050` 和 44.1 kHz。这样测试输入前会有半秒静音。采集 CLAP 回调，并同时采集 WASAPI 进程流与隔离端点流。两个 WASAPI 流均使用正在运行的端点混音采样率。两份记录必须标识同一进程和同一采集就绪时钟。输出检查器按音频包时间戳对齐两个输出流，同时仍按项目采样率核对回调。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 44100 --origin 22050 --prepare INPUT
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

本次 Windows 试验中，单独运行的参考流报告共享端点为 48 kHz，并将其 44.1 kHz 客户端流转换。已路由的 Transit 回调在项目采样率下匹配全部 88,200 帧。48 kHz 进程采集中出现了一个 95 帧信号区间。按时间戳对齐的独立端点采集在这一区间内记录为静音。检查器报告了全部 95 帧差异，比较区间内没有缺帧。此次设备输出未通过比对，端点静音的原因尚未确定。

要检查端点能否采集已知信号，请按端点混音采样率播放立体声 PCM16 WAV，并同时采集两路 WASAPI 流。验证器将各路信号的起点对齐后与原始 WAV 对照，同时独立检查成对的音频包时钟。在 48 kHz 的 Windows 对照试验中，两路回环均出现信号，但均未复现完整的源 PCM。进程采集虽然没有不连续标记，信号区间内的音频包时间戳仍出现缺口。本次试验确认端点能够采集到信号，设备输出的精确一致性仍待验证。

```sh
python examples/sdk/check-saved-gain-device.py --control CAPTURE CONTROL.wav
```

用途 `--control-stream process` 或 `--control-stream endpoint` 即可验证单独采集的流。本次在九个独立进程中播放同一份 48 kHz 对照 WAV，每次都在观察器发出就绪信号后等待一秒。三次仅采集进程流的试验均与源 PCM 和音频包时钟一致。三次仅采集端点流的试验均与源信号不同。三次同时采集试验中，进程 PCM 也有差异，而且即使没有不连续标记，音频包时钟仍有缺口。评估采集路径时应分别验证这些模式。

```sh
python examples/sdk/check-saved-gain-device.py --control PROCESS_ONLY CONTROL.wav --control-stream process
python examples/sdk/check-saved-gain-device.py --control ENDPOINT_ONLY CONTROL.wav --control-stream endpoint
```

用途 `--process-only` 验证只采集了 CLAP 回调和进程回环的记录。提供项目采样率、准备素材时使用的起点和单独的端点对照记录。采集和项目采样率不同时，检查器会报告差异并验证音频包的连续性。逐样本比较仅适用于相同采样率。指定 `--callback-index 1` 可以选择宿主在另一次激活后保存的 basic-graph-1.json。

在 Windows x64 上的 Transit 0.7.6 中，以 44.1 kHz 采集两个 44.1 kHz 项目的运行。CLAP 回调与参考结果一致，但对齐信号起点后，进程 PCM 仍有差异。另外两次以 48 kHz 采集，信号区间的音频包时钟连续。在 48 kHz 共享端点上，将项目和采集都设为 48 kHz 后，两次运行的 CLAP 回调和进程有信号区间的全部 29 帧均与参考一致。本试验验证了该 48 kHz 配置的独立进程路径。设备端点需要单独测试。

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --callback-index 1
```

添加 `--peer` 可使用同一参考结果验证两份独立进程采集，并比较有信号区间的 PCM。必要时可以为第二份采集单独指定回调索引。在 Windows x64 上，REAPER 7.86 和 Transit 0.7.6 使用相同的 CLAP 二进制文件和 48 kHz 调度时取得了一致结果。REAPER 的实测块大小为 144 和 1,024 帧，两份进程采集的全部 29 个有信号帧均与 Transit 逐字节一致。两个宿主的回调与整个项目的参考结果一致，有信号区间内的包时钟连续。此次比较覆盖进程回环。设备端点单独测量。

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --peer TRANSIT_CAPTURE --peer-callback-index 1
```

用途 `--endpoint-only` ，传入单独采集的 48 kHz 共享端点数据和相应的回调跟踪记录。报告保留采集记录并返回 `no-signal` ，表示未检测到可用于对齐波形或数据包的信号起点。两次 REAPER 测试的回调 PCM 均完全匹配，两个端点采集中的样本均为零。在同一个 DAW 中关闭效果器并另行播放 250 ms 对照音时，仅采集到部分信号。每块 144 帧时出现数据包时间缺失，每块 1,024 帧时出现重叠。设备波形是否一致仍待验证。

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --endpoint-only
```

原生采集记录将音频会话检查的最长耗时记为 `longestSessionCheckQpcTicks`。将该值除以 `packetClock.qpcFrequencyHz` 即可换算成秒。在不使用 DAW 的三次独立对照试验中，每次最长的检查耗时在 46–141 ms 之间，所有采集结果均未通过波形或时钟验证。

将音频会话检查移到独立线程后，三次试验均完整采集了对照音。设备帧位置连续，QPC 时间映射仍有重叠。两次 REAPER 试验采集到同样的 29 个有声帧，数据包覆盖连续。对照音和 REAPER 波形的幅度均约为参考幅度的 7.15%。验证器单独报告拟合的幅度倍率和残差，并继续要求 PCM 完全相同才判定等效。在采集前或采集中检测到其他播放会话时，探针未保存 PCM。会话检查定期采样活动状态。

播放电平比较采用有声区间前后保持一致的观测值。将记录的端点分贝值转换为线性倍率，再应用会话音量，并与采集的 PCM 逐样本比较。在三次 WAV 对照试验及 REAPER 和 Transit 中，端点音量为 −22.918 dB，会话音量为 1.0，两者均未静音。所有观测中预测的最大绝对误差均小于 4 × 10⁻¹⁰。两个 DAW 在 48 kHz 下采集的 29 个有声帧对应的端点 PCM 逐字节一致。原有的 PCM 和时钟判定仍然保留。

验证跨采样率播放时，先用项目采样率的 DSP 参考数据生成 Float32 WAV。在新的 DAW 进程中移除效果器，将该 WAV 以项目采样率通过相同输出路径播放。两次都以端点混音采样率采集。主机保持打开时，原生探针可以在固定时间后结束采集。验证器检查对照 WAV 是否包含完整的项目采样率参考数据，再以共同的采样率比较两次测得的端点波形。

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare EVIDENCE CONTROL.wav --rate 44100 --origin 22050
portable_dsp_c_wasapi --capture-isolated-endpoint PID endpoint.f32le 48000 --duration-ms 4200 > endpoint.json
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE CONTROL.wav ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

在 Windows x64 的 Transit 0.7.6 中，44.1 kHz 下所有 88,200 个项目帧的回调结果都与参考数据一致。两次 48 kHz 端点采集均覆盖 95 个有声帧，数据包连续。最大绝对差为 4.66 × 10⁻¹⁰。验证器拒绝直接比较 44.1 kHz 参考样本与 48 kHz 端点样本。

独立 WASAPI 参考主机可在 44.1 kHz 下运行相同的 CLAP 测试素材，再将核对过的输出送到 48 kHz 共享端点。准备原生输入，设置前文所述的增益阶跃和回调跟踪环境变量，并为每次运行指定新的启动文件。创建该文件之前，先按进程 ID 启动端点采集。对照试验直接播放准备好的参考 PCM。使用同一条采样率对照命令验证两次采集，以原始对照 PCM 代替 WAV 并选择原始 PCM 输入。

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare-native EVIDENCE PREPARED --rate 44100 --origin 22050
portable_dsp_c_wasapi --clap-graph MODULE --sample-rate 44100 --saved-graph-pcm PREPARED/input.f32le PREPARED/expected.f32le ACTIVE_START_FILE --blocks 480
portable_dsp_c_wasapi --sample-rate 44100 --play-reference-pcm PREPARED/control.f32le CONTROL_START_FILE --blocks 480
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE PREPARED/control.f32le ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050 --control-raw
```

参考主机的回调在同样的 88,200 帧上与参考数据一致。48 kHz 输出与直接播放的对照 PCM 都包含 40 个有声帧，最大绝对差为 9.32 × 10⁻¹⁰。与 Transit 对照比较时，输出覆盖范围不同，因此按播放路径报告是否一致。

<a id="retain-rate-conversion-routes-in-the-adoption-matrix"></a>
#### 在采用矩阵中保留采样率转换路径

将端点探针记录和版本 1 的路径清单保存在证据包的根目录。项目采样率与起点在整个包中只需记录一次。为每条路径记录主机类型、版本、平台、架构、主机二进制与 CLAP 模块标识、回调索引和对照格式。将启用效果器的采集与对照采集的端点凭据和 PCM 分别存入各自目录。回调跟踪与 PCM 随启用效果器的采集保存，对照源放在路径根目录。参考主机需保留两份原生凭据。

```text
ROUTE_BUNDLE/
  endpoint-probe.json
  routes.json                         # version, projectRateHz, origin, routes
  ROUTE_ID/                           # id, host, hostVersion, hostKind,
                                      # os, architecture, hostBinary, moduleBinary,
                                      # callbackIndex, controlFormat
    control.wav                       # use control.f32le for raw
    active/
      basic-graph-0.json
      basic-graph-0.f32
      endpoint.json
      endpoint.f32le
    control/
      endpoint.json
      endpoint.f32le
```

主机类型使用 `daw` 或 `reference-host`，对照格式使用 `wave` 或 `raw`，并为每个二进制标识记录 SHA-256 和字节长度。参考主机还需把 `native.json` 添加到启用效果器的采集目录与对照目录。矩阵验证将路径观测与记录的 SDK、原生 ABI 和增益参考绑定。无需启动主机，即可重新检查每条路径的采集波形与数据包。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-rate-control-evidence ROUTE_BUNDLE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

操作系统间的比较也会重新验证保留的采样率对照记录。报告将每条路径列在保留该路径的采集记录下，并显示记录的主机平台和验证结果。可移植检查的一致项仍要求各操作系统得到相同结果。

在循环测试中启用 `OSTF_CLAP_LOOP_TRACE=1` ，从项目第 0 帧播放区间 `[0, 46080)` ，以 48 kHz 至少回绕两次。工具核对每次回调的播放位置，要求回绕发生在块起点，并比较恢复增益、清除滤波和延迟历史后的音频。Windows x64 的两个 DAW 在 144、480 和 1,024 帧的块大小下均与预期一致。两个宿主在回绕时都没有调用 CLAP 重置。块内回绕超出本试验范围。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --prepare LOOP_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --capture TRACE_JSON CALLBACK_PCM
```

对于不同于常规块长度的循环，使用 `--loop-end` 设置不含的结束帧，再使用 `--clock-only` 检查每次回绕的通知。跟踪记录 CLAP 块起点标志、秒边界和块内传输事件。报告区分各时间证据来源。省略 `--clock-only` 即可在所有回绕均位于块起点时验证 PCM。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --loop-end 24144 --clock-only --capture TRACE_JSON CALLBACK_PCM
```

在 48 kHz 下，Windows x64 上的两个 DAW 都在 24,144 帧的回绕处分割了回调，PCM 与预期一致。一个还提供了以秒为单位的循环边界，另一个在下一回调开始时提供回绕后的位置。两份记录均无需块内传输事件。

增益示例接受块内显式 CLAP 传输事件。写入音频前会检查完整事件列表，再按事件位置拆分处理。播放位置跳转时恢复保存的增益并清除滤波和延迟历史，连续更新则保留历史。块外事件会在更改样本或推进 DSP 状态之前被拒绝。

Windows 参考宿主在 48 和 96 kHz 的八帧回调中提供前向和后向跳转，核对了精确 PCM 及经过校准的分配和 I/O 计数。两个独立 DAW 将回调分块后，PCM 也再次符合预期。验证块内回绕的 PCM 需要显式传输事件。时钟报告可单独识别以秒为单位的循环边界。

<a id="retain-independent-daw-captures-in-the-adoption-matrix"></a>
### 在采用矩阵中保留独立 DAW 的捕获记录

按下列布局存放记录。清单列出两到八项，每个捕获 ID 对应一项。PCM 文件保留跟踪中记录的文件名。离线导出的 PCM24 保存为 export.wav。

```text
CAPTURES/
  captures.json
  CAPTURE_ID/
    dry.wav
    trace.json
    basic-graph-0.f32
    export.wav
```

各条记录使用下列格式，将示例标签、摘要和长度替换为实测值。准备素材的命令会打印源包摘要。实时回调支持 continuous、seek 和 loop，离线导出使用 continuous。循环结束帧不包含在范围内，其他模式使用 null。

```json
{
  "version": 1,
  "captures": [
    {
      "id": "example-host-loop",
      "host": "Example host",
      "hostVersion": "1.0",
      "os": "Windows",
      "architecture": "AMD64",
      "hostBinary": {"sha256": "HOST_SHA256", "byteLength": 1},
      "moduleBinary": {"sha256": "CLAP_SHA256", "byteLength": 1},
      "project": {"sha256": "PROJECT_SHA256", "byteLength": 1},
      "sourceOstfpSha256": "OSTFP_SHA256",
      "execution": "live-callback",
      "mode": "loop",
      "sampleRateHz": 48000,
      "loopEnd": 24144
    }
  ]
}
```

至少需要两种不同宿主二进制文件的记录，且模式、采样率、循环设置和 CLAP 二进制一致。重放将输入 WAV、回调时钟和 PCM 与保留的 OSTFP 序列核对。矩阵将序列绑定到 SDK 版本、C ABI 版本和本地参考库摘要。宿主、模块和工程摘要标识记录时的来源。耗时与 PCM 一致性分别报告。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-callback-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="check-the-published-sdk-10-ostfp-reader"></a>
### 检查已发布的 SDK 1.0 OSTFP 读取器

指定已发布的 1.0.0 Python 和 npm 软件包，并选择发布版读取契约。试验检查从 5.4 迁移、归档原样保留、保留音频、可选预设摘要校验，以及缺少必需外部预设时的拒绝。测试矩阵记录读取契约，并用发布版 JavaScript 读取器重新验证拒绝。开发版矩阵另行检查结构化预检、授权后重开和外部音频放置。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --released-handoff-contract --omit-tools
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="replay-from-an-edition-source-zip"></a>
### 从版本源码 ZIP 重放验收

解压发行版源码 ZIP，校验哈希，并在解压目录中准备基线。ZIP 索引链接到本说明。分发作业在验证 ZIP 时使用 `--require-adoption` ，同时检查重放脚本、参考宿主、测试素材、预期 PCM 和预期诊断。使用同一 SDK 构建的 Python 和 npm 分发包运行上面的已安装软件包命令，再验证生成的矩阵。Ubuntu 分发作业在解压目录中执行重放，包含两个参考宿主的保存、撤销和重新打开用例。原生和设备测试有独立作业或记录。

传入 `--edition-source ZIP RECEIPT` 以及 `--distribution` 用于采集和重放。测试前，运行器将解压后的文件与 ZIP 核对，并将 ZIP 和回执的哈希写入验收矩阵。汇总作业验证源码 ZIP，并核对这些哈希、npm 归档、Python wheel 和已记录的测试结果。

<a id="replay-the-retained-audio-opening-bundle"></a>
### 重放保留音频打开测试包

使用 SDK 1.1.26 或后续发行版中包含 `expected-retained-render-opening.json` 的 OSTFP 验收 ZIP。从发行版的 `SHA256SUMS.txt` 读取 ZIP 哈希。在此源码树中使用已安装的 Python SDK 运行重放脚本，并指定已安装的 JavaScript SDK 入口。通过 `--native-consumer` 传入 Package C 参考可执行文件，即可对比三个读取实现。

```sh
python examples/sdk/replay-retained-opening-acceptance.py OSTFP-ACCEPTANCE.zip --sha256 ZIP_SHA256 --javascript-sdk NPM_PACKAGE/dist/index.js
```

报告核验原始 ZIP、诊断字段和已核验的乐谱概览。它还在临时播放检查点测试预设缺失、字节不符及恢复，并核验重新打开及撤销后得到相同的 WAV。验收 ZIP 和源工程只读。

安装带原生恢复预检的开发版后，可加上 `--check-native-restore`。参考宿主对比渲染器缺失、匹配及归档过期。提供正确预设后，重新打开和撤销时均可再现同一个保留 WAV。目标文件已存在时返回 `HANDOFF_OUTPUT_EXISTS` 并保留原字节。

<a id="compare-portable-captures-across-operating-systems"></a>
### 跨操作系统比较可移植的验收记录

分发工作流在 Linux、macOS 和 Windows 上使用已安装的 SDK 包及在各环境构建的 C ABI 库。工作流保留每份采集记录，并比较六组可移植结果，涵盖能力判定、精确 PCM、MIDI、OSTFP 交接和播放控制。每份记录保留操作系统、架构和库标识。工作流还要求独立的 JavaScript 和 Python Tools 宿主使用同一批安装包完成发现、预览、应用、保存、撤销和重新打开。CLAP、VST3 和 AU 的原生测试证据单独保留。

传入源码提交标识及每个操作系统的记录目录。比较器校验已保存文件的摘要，要求 SDK 和 ABI 版本一致，并检查记录结果。结果缺失、不一致或原生报告引用不同的库时会拒绝。

对于 CI 分发，使用 `--distribution` 指定包含分发报告、npm 归档和 Python wheel 的目录。请同时提供两个安装路径和源码提交。采集和重放均会将已安装的 SDK 文件与归档比较。分发矩阵会将各采集结果与该运行环境的包哈希及报告关联。

```sh
python examples/sdk/check-sdk-adoption.py comparison.json --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

`handoffOpening` 使用同一个归档标识记录预设缺失、不匹配和核验成功。`operations` 保留脚本 SDK 的逐项状态和原因，`packageCRead` 保留 Package C 的读取结论。诊断保留代码、目标 ID 和位置。如果 Package C 返回 `edition-companion-validation-required`，先用脚本 SDK 验证相同字节、限制与已核验素材，再更新读取结论。

`stateRestore` 分别记录保存字节核验、接收端匹配、宿主应用和应用后验证。应用原生状态需要宿主适配器。应用后由宿主回读状态或测量相应信号。已核验的备用 WAV 可用于经审查的试听路径。编辑与实时处理仍各自有独立条件。

<a id="check-native-restore-before-loading-a-plug-in"></a>
### 加载插件前检查原生状态恢复

将已检查的 OSTFP、已核验的归档哈希、通道 ID、设备 ID 及接收宿主观察到的渲染器传给 `assessOstfpNativeRestore` 或 `assess_ostfp_native_restore`。扫描完成却无匹配时传入 `renderer: null`。结果把已保存状态的哈希和字节长度绑定到设备，拒绝时返回稳定的代码和请求位置。

渲染器匹配时返回 `requires-check` 和 `apply-and-verify-native-state`。如果保存了版本，但宿主未提供版本或版本不同，则返回 `renderer-version-review-required`。宿主据此决定是否尝试恢复，并随后核验状态回读或试听。保留音频需单独核验渲染和输入之间的对应关系。

```sh
python examples/sdk/check-native-restore-preflight.py
```

<a id="capability-and-diagnostic-contract"></a>
## 能力和诊断契约

分别读取文档类别与版本、Implementation Profile 修订、操作契约修订和已加载的原生 ABI。Core 6.0.0、OSTFP Manifest 2.0.0、Portable DSP 1.0.0 或 1.1.0、Tools 提案修订 1 与 Portable DSP C ABI 1 是独立的版本。 [版本与配置](../spec/6.0/CONFORMANCE_AND_VERSIONING.md) · [C ABI 声明](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

使用 `describeCapabilities` 或 `describe_capabilities` 获取已安装 SDK 的 Implementation Profile。通过 `selectOffer` 或 `select_offer` 分别要求读取、保留、编辑和渲染。每项操作都要求精确的文档类别与版本。有界能力可能返回 `unknown` ，并需执行特定操作检查。准备原生处理器前分别检查加载的 C ABI 与能力 ID。实时验收需要相应处理器和回调路径的证据。

依赖诊断使用 targetId 表示依赖 ID，使用 profilePointer 表示原始配置 JSON 中 availability 字段的位置。调整依赖数组顺序时，现有 path 保持稳定。例如，索引 1 的位置是 /dependencies/1/availability。

Python 和 JavaScript 使用同一验收请求。仅读取时选择查看器，同时要求读取、保留和编辑时选择支持保留的编辑器。范围受限的 48 kHz 立体声离线渲染需要进一步确认。请求 44.1 kHz 单声道时收到两个 `limit-not-met` 诊断，分别对应采样率和声道数。重放检查方案 ID、诊断代码和位置，以及配置文档的原始字节。 [工作流测试素材](../../../../examples/sdk/adoption-offer-workflows.json)

保留能力所见的状态、代码和 JSON Pointer。SDK 异常应保留诊断代码与消息，以及在可用时保留指针。宿主应补充已知的目标 ID 和输入位置。串行数值错误在可用时提供帧、声道和节点。不要猜测缺失信息。 [诊断与转换结果](../sdk/API_REFERENCE.md)

图渲染器在图不存在、采样率或通道不匹配、检测输入缺失或端口名称不正确时返回请求中的位置。验收报告由宿主补充图 ID，位置和原因取自 SDK 诊断。较早的 SDK 可能留空位置。

预备原生路径的预检分别报告图文档版本和原生 ABI。经核验的端点记录还会标明客户端采样率、端点混音采样率、共享模式转换及实测块大小范围。宿主要求保持采样率时，参考预检可在执行前拒绝观测到的转换。缺少记录或旧记录缺少相关字段时，仍需核验此要求。即便观测到采样率保持一致，也需验证所用宿主的实时回调。该要求仅应用于请求的实时路径，离线渲染继续独立评估。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay --library DSP_DLL --processor gain-filter-delay --client-rate 44100 --endpoint-probe WASAPI_EXE --endpoint-report OBSERVATION.json --require-rate-preserving-endpoint
```

区分被拒绝或取消的操作与成功生成的候选。保留原始字节和已有输出。保存转换结果之前显示支持的损失或替代报告，由宿主决定是否采纳。

<a id="ostfp-opening-preflight"></a>
## OSTFP 打开预检

用途 `preflightEditionOstfp` 或 `preflight_edition_ostfp` 获取版本 1 的打开报告，分别查看有限读取、精确保留原始数据、编辑、已保存音频的试听、离线渲染和实时执行。包、乐谱和附属文档的版本与运行时 ABI 分开报告。

即使缺少必需素材或不支持声明的版本，也可通过 declaredVersions 查看 Manifest 声明的包版本和乐谱版本。无法从 OSTFP Manifest 读取这对版本时，该字段为 null。脚本 API 在完成限定范围的读取后，通过 documentVersions 提供已验证的文档版本。

成功捕获输入后，即使读取受阻，报告仍返回精确的字节标识。调用方保存这些原始字节。读取就绪仅覆盖验证器已检查的范围。编辑、试听和渲染各有独立检查。试听针对已保存的备用音频，需要匹配的对象与解码器。实时执行需要所用 ABI 和宿主路径的验证证据。

每项发现包含代码和原因，以及能够确定的成员路径、JSON Pointer 或受影响 ID。代码、位置和 ID 是结构化数据，原因用于显示。未解析的可选预设依然可见，有限读取可以继续。

当声明的外部素材缺失时，报告会标出素材 ID 和它在 OSTFP 清单中的从零开始的条目位置。必需素材缺失时阻止读取，并保留已捕获归档的标识。宿主管理对外部素材的访问。

宿主可以用 JavaScript 的 expectedArchiveSha256 或 Python 的 expected_archive_sha256 传入审核 OSTFP 时记录的 SHA-256。SDK 在解析 ZIP 或读取提供的素材之前对捕获的原始归档进行哈希校验。如果归档已变化，报告会保留观察到的归档标识，并在 /originalIdentity/sha256 返回 SDK.STALE_ARTIFACT。宿主重新审核新归档前，打开操作保持阻止。

```javascript
const opening = await preflightEditionOstfp(source, limits, suppliedAssets, {
  expectedArchiveSha256: reviewed.sha256,
});
```

```python
opening = preflight_edition_ostfp(
    source, limits, external_assets=supplied_assets, expected_archive_sha256=reviewed["sha256"]
)
```

可通过 JavaScript 的 includeScoreOverview、Python 的 include_score_overview 或参考宿主的 --score-overview 单独请求乐谱概览。乐谱成员通过哈希和限定范围的 Core 检查后，scoreOverview 会包含路径、版本、曲名、PPQ 和字节标识。素材缺失阻止读取整个项目时，readScore 仍可就绪。乐谱损坏时不会提供概览，省略选项会保留原来的报告结构。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --score-overview
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --score-overview
```

```json
{
  "code": "SDK.UNRESOLVED_RESOURCE",
  "targetId": "required-audio",
  "memberPath": "manifest.json",
  "pointer": "/externalAssets/1",
  "cause": "Required external asset was not supplied."
}
```

```sh
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/handoff.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/handoff.ostfp
```

[TypeScript 声明](../sdk/reference/typescript/archive.md#preflighteditionostfp) · [Python 声明](../sdk/reference/python/archive.md#preflight_edition_ostfp)

<a id="locate-incompatible-format-and-version-fields"></a>
### 定位不兼容的格式与版本字段

现行版读取器拒绝旧 Manifest 时，诊断会指出成员 `manifest.json` 和 `/packageVersion`。Manifest 中的乐曲描述符与所需 Core 版本不符时，指针为 `/score/version` （位于 Manifest 内）。如果描述符匹配而绑定的乐曲文件自身版本不符，则指针为 `/version` （位于该乐曲文件成员内）。格式不匹配时会指向相应的格式字段。早期 SDK 可能省略这些位置。捕获到的归档仍可用于原件保留或显式选择的迁移。

```sh
python examples/sdk/read-ostfp-preflight.py examples/sdk/serial-delay.ostfp
node examples/sdk/read-ostfp-preflight.mjs examples/sdk/serial-delay.ostfp
```

补充文档声明的配置不受支持时，诊断会按文档索引指出 Manifest 字段，并返回该文档 ID。绑定的补充文档内部出现不匹配时，诊断会指出对应归档成员及其字段，例如配置版本或引用的乐曲版本。诊断沿用现有的无效 Manifest 代码。读取器可保留的未知可选补充文档仍可按原始字节获取。

<a id="open-a-project-with-authorized-external-bytes"></a>
### 使用已授权的外部素材打开项目

在开发版 SDK 中，由宿主授权访问后传入清单素材 ID 到字节的映射。宿主管理来源，SDK 校验清单中的 SHA-256。外部映射单独计算数量和总字节数，使用与 ZIP 条目数和解压大小相同的限值。两种语言都在验证归档前捕获输入字节。

```ts
const assets = new Map([["required-audio", authorizedBytes]]);
const report = await preflightEditionOstfp(archive, limits, assets);
```

```python
assets = {"required-audio": authorized_bytes}
report = preflight_edition_ostfp(archive, limits, external_assets=assets)
```

版本检查与验证 API 接收同样的输入。哈希匹配即可解析素材并继续受限读取。沿用 SDK 1.0 的调用方式时省略映射。原始归档和内部绑定保持字节不变，SDK 不访问网络。宿主继续管理已授权字节，并另行检查渲染能力。

打开报告中的 verifiedExternalAssets 列出已提供且与 Manifest 摘要匹配的外部素材。条目按 Manifest 中的顺序排列，包含 id、pointer 及已核验字节的 sha256 和 byteLength。提供已授权的字节后，请比对这些条目并重新检查所需操作。缺失或不匹配的素材不会列入；没有已核验项时省略该字段。

对于规范版包，将已核对的素材字节传给 Tools 编辑范围检查。检查会返回原始归档身份以及包和附属文档的审查要求。解析必需的素材后可继续检查。在请求或提交编辑之前，仍须完成报告列明的审查。

```ts
const scope = await inspectOstfpToolsEditScope(archive, limits, { candidate: true, externalAssets: assets });
```

```python
scope = inspect_ostfp_tools_edit_scope(archive, limits, candidate=True, external_assets=assets)
```

独立的 Tools 宿主示例接受打开评估得到的归档哈希值和显式选择的本地素材。请使用已记录的选择和现有输出目录运行任一命令。

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
```

省略素材选项即可复现必需素材缺失。两个宿主均会返回 `asset-recovery-required` 以报告素材缺失或内容不匹配。素材校验成功后， `opening.operations.read.status` 变为 `ready` 和 `dependency-review-required` 仍是请求编辑提案之前必须处理的状态。在这些情况下，宿主会保留归档的原始字节，撤销记录和输出目录均保持为空。

两个参考宿主在连接工具之前，最多从所选项目读取 1,000,001 字节。项目超过 1,000,000 字节上限或无法读取时，诊断位置为 /project。工作文件、已有 SQLite 检查点和撤销状态均会保留。

如果工具准备建议期间所选项目被删除或更改，两个参考宿主都会在写出预览前于 /project/sha256 返回 SDK.STALE_ARTIFACT，并保留项目的并发状态。

在恢复素材并审核编辑后保存 OSTFP，再用另一参考宿主的新进程打开它。提供已保存归档的 SHA-256 和必需预设，然后预览第二次编辑。两个宿主都应读取第一次编辑后的值作为起点，生成相同的第二份归档，并在撤销时恢复第一次保存的归档。首次编辑前的 SHA-256 会被拒绝。

如需用另一个已安装的 npm SDK 核对已保存的 OSTFP 样本，请将 OSTF_TEST_INSTALLED_NPM 指向该软件包目录并运行下面的只读检查。对于恢复后的样本，请使用支持宿主提供素材的读取器并传入预设路径。比较归档、乐谱和附件的 SHA-256。

```sh
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved SAVED.ostfp
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved RECOVERED.ostfp PRESET.bin
```

如要在另一款 DAW 中验证，请创建测试用的 MIDI 片段和一条已知的撤销记录。应用编辑之前，从宿主调用参考检查。每次拒绝后都比较所选片段的事件字节、项目修订号及撤销和重做标签。实际执行已有的撤销和重做，保存原生项目，再通过新进程打开项目并重新比较 MIDI 事件。

在一项 Windows x64 DAW 测试中，检查了预设缺失、预设不匹配、校验通过但仍待审核、归档过期和文件无法读取五种情况。全部用例都保留了项目修订号及撤销和重做标签。撤销和重做仍可用，重新打开原生项目后的 MIDI 事件字节保持一致。测试通过桥接调用了 Python 参考宿主。素材恢复后应用已接受的 Tool 提案属于单独的操作。

| Finding | Condition |
| --- | --- |
| `SDK.STALE_ARTIFACT` | 传入字节与清单哈希不符 |
| `SDK.UNRESOLVED_RESOURCE` | 素材 ID 未声明或清单缺少哈希 |
| `SDK.RESOURCE_LIMIT` | 传入数量或总字节数超过上限 |

宿主示例在打开已授权文件前先核对用户选定归档的 SHA-256。素材读取设有字节上限，并输出版本预检报告。读取被阻止时退出码为 1。交接试验覆盖选择匹配和归档被替换的情况。跨系统比较会纳入已采集的必需预设预检报告。

```sh
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset AUTHORIZED_FILE
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset PRESET_FILE --asset required-audio WAV_FILE
```

为每个已授权文件分配不同的素材 ID。edition 模式支持多个素材 ID 及各自的文件路径，输入总量上限为 8 MiB。读取前会拒绝重复的 ID，本地读取失败时会报告受影响的 ID。交接试验同时检查必需预设与正确、缺失或被替换的 WAV，比对 Python 和 JavaScript 的诊断，并确认原始归档和两个提供的文件保持不变。

预检在一次调用中报告能够检查的外部素材阻塞项。如果两个必需文件都缺失，报告会分别指出预设和音频。若所提供的文件哈希不匹配，或包含未声明的 ID，同一报告会列出相关 ID 和 Manifest 中的位置。已声明素材按 Manifest 顺序报告。必需检查失败时会阻止读取和渲染，原始字节仍可保留。版本读取器和验证器仍返回首个拒绝原因。

在共用测试素材中，提供两个正确的文件即可重新打开同一归档，并保留已保存的 WAV。试听仍会报告制作文档中重叠的外部区域。宿主应在提供播放前检查请求区间和已保存渲染的依赖项。

C++ 预览中的 `preflightOstfpExternalAssets` 先验证归档的本地成员，再检查外部声明和调用方提供的字节快照。它返回原始归档标识、缺失的可选素材 ID 及结构化诊断。使用 `--cpp-reader` 可使用同一份报告比对五个外部素材用例。文档绑定和播放就绪状态还需进一步检查。

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER
```

Rust 预览可以使用未压缩的 ZIP 测试素材参与同一复验。构建示例后，通过 `--rust-reader`指定。两个本机读取器可在同一命令中执行。

```sh
cargo build --offline --manifest-path sdk/rust/Cargo.toml --example check_ostfp_external_assets
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER
```

C 包 ABI 拒绝互相重叠或与输入重叠的可写区域，输入包括限制、素材描述符、ID 和素材字节。拒绝时不会写入输出。可使用有效归档和素材，并启用 C 示例的重叠检查来验证行为。

```sh
check_ostfp_package_c PROJECT.ostfp --check-overlap --external-assets ASSET_ID LOCAL_FILE
```

要从 C 查询声明的版本及各操作的状态，请使用同一示例程序的打开检查功能。在提供必需素材前后各执行一次，比较归档标识、诊断代码、目标、JSON Pointer，以及以下操作的状态 `preserve` 和 `readScore`。完整读取该版本及后续操作仍需分别检查。原有的 C 素材校验命令仍可使用。

当 readScore 就绪时，Package C 会返回 scoreOverview。这个预览字段包含已验证乐谱成员的路径、格式版本、曲名、PPQ 和字节标识。乐谱验证失败时省略该字段。

```sh
check_ostfp_package_c PROJECT.ostfp --opening --external-assets
check_ostfp_package_c PROJECT.ostfp --check-overlap --opening --external-assets ASSET_ID LOCAL_FILE
```

要复现可选预设缺失、哈希不符及校验通过的情形，请先用已安装的 C 示例运行 Python 对比，再将报告传给 JavaScript 复现程序。最终对比会核对三个 SDK 报告的归档标识与诊断字段。

原生读取器验收在同一份已核对归档上比较可选预设的四种状态。省略预设时保留乐谱概览并允许读取版本。提供大小相同但摘要不同的文件时，会阻止读取并指向预设的 SHA-256。恢复后撤回预设会还原最初的诊断和就绪状态。

外部素材声明中的 SHA-256 格式有误时，`SDK.INVALID_MANIFEST` 会报告素材 ID、`manifest.json` 和 `/externalAssets/<index>/sha256`。该版本的读取会被阻止，原始 OSTFP 和已验证的乐谱概览仍可使用。提供了素材字节但未声明摘要时返回 `SDK.UNRESOLVED_RESOURCE`。字节与有效摘要不匹配时返回 `SDK.STALE_ARTIFACT`。修正声明后，请先核对新归档的标识，再重新提供素材。

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_C_READER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 HANDOFF_REPORT_SHA256 > opening.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --opening-report opening.json
```

原生恢复测试还会在独立的 OSTFP 中验证显式修复。它检查 Production 成员的哈希，更新 DSP 引用及其 Manifest 哈希，并使用已授权的预设重新打开修复后的副本。测试会逐字节核对被拒绝的原归档和所有无关成员。

重新打开修复后的归档可确认其结构和绑定。重放还会检查审核凭据是否仍然有效。引用旧 DSP 字节的凭据会拒绝试听且不会生成输出。明确审核变更后的 DSP 字节后，可以导出同一份已保存的 WAV。

修改 ZIP 时间戳会改变归档标识，同时保留已经审核的成员字节。重新核对这些审核对象后，同一凭据仍可授权导出同一份已保存的 WAV。

当前分发矩阵要求每个环境提供两项 Package C 重叠检查。一项不提供素材，另一项提供授权的预设和录音。归档中的旧读取器仍可用常规素材检查重放。启用 require-overlap-controls 时需要包含重叠检查的调用方。

C 示例加载包检查库并输出相同的素材报告。构建时同时启用 C++ 读取示例和 C 包 ABI 选项，然后使用以下选项运行共用的交接复验 `--c-reader`。三个本机示例可以一起运行。

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER --c-reader PATH_TO_C_READER
```

[使用本地文件的宿主示例](../../../../examples/sdk/check_host_external_asset.mjs)

<a id="reassess-the-same-ostfp-after-locating-required-files"></a>
#### 找到必需文件后重新评估同一 OSTFP

运行任一参考宿主，先省略素材参数，以获取初始操作报告。将其中的 `originalIdentity.sha256` 复制到第二条命令。为每个已授权的本地文件指定清单中的素材 ID。打开本地文件前会核对项目哈希。

如果指定的本地文件无法读取或超过宿主的容量上限，两个参考命令都会返回 host-input-refused，并指出素材 ID 和输入位置。assessmentWithoutSuppliedAssets 包含未提供本地素材时对归档的独立评估，包括原始归档标识、各项操作判定以及按请求提供的乐谱概要。更正本地文件后，使用相同的原始归档哈希重试。

为 Package C 参考命令指定 --opening 后，它也会返回相同的输入拒绝诊断和基线打开评估。如果归档哈希已更改，它会在打开提供的素材文件之前拒绝。尝试恢复前必须重新核验归档。

如果验收包包含新版 Windows x64 Package C 参考宿主，以下命令可重放本地音频缺失、拒绝过期归档哈希以及从其他目录核验两项必需素材的过程。它会核对原始归档和乐谱的标识，并报告哪些操作仍需单独检查。

发布验证要求三个原生运行环境报告相同的带保护的本地恢复结果。矩阵将归档与两项素材的标识同记录的测试素材清单核对，并比较恢复前后的各项操作判定。

```sh
python -B examples/sdk/replay-adoption-bundle.py --live-package-c --require-package-c-local-recovery
```

```sh
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
```

两个文件均通过核验后， `operations.read` 变为 `ready` ，归档身份保持一致。编辑、试听保留音频、离线渲染和实时处理仍需各自的检查。撤销必需素材的选择会再次阻止读取。若归档选择已过期，宿主会返回 `SDK.STALE_ARTIFACT` ，并且不会打开本地文件。无法读取时，报告会指出所提供的文件 ID 和位置。两个宿主都会保留原始字节并为每次调用生成新报告。

如果 ZIP 中缺少已声明的成员，请在打开报告中查看清单中的声明位置和 ID。乐谱缺失时，位置为 /score/path。伴随文档或素材缺失时，报告会给出路径声明的位置和 ID。即使缺少伴随文档或素材，C 打开预览仍可显示经过验证的乐谱概览。请保留原始归档以便恢复。

如果清单中没有 Production 素材绑定，Package C 的打开预览会判定保存音频不可试听，并返回 no-bound-retained-audio-candidate。若存在绑定，宿主仍需核对渲染对象和解码器。

如果清单 JSON 或版本声明无效，Package C 打开报告会保留归档标识，将 declaredVersions 设为 null，并阻止项目操作。声明诊断会给出对应的 JSON Pointer。原有的 C 素材检查入口继续返回错误状态。

如果 ZIP 归档本身已损坏，打开报告会返回 SDK.INVALID_PACKAGE_HEADER 和未超限输入的 SHA-256，并阻止读取与后续操作，使宿主可以保留原始字节并请求完整归档。

版本声明可读时，Package C 会区分不支持的包版本和与受支持包不匹配的乐谱版本。诊断位置分别为 /packageVersion 和 /score/version，并会保留声明的版本组合供迁移审查。

已绑定的 WAV 区域可能只是普通制作输入。如果没有声明 Portable DSP 替代渲染，Package C 会报告没有可试听的已保存渲染输出。

如果已知的 Portable DSP 文档声明了保留的渲染音频，但缺少 Production 的 SHA-256，打开报告会阻止读取项目和试听。Package C 会指出 DSP 文档和 /productionSha256。仍可获取归档标识与已验证的乐谱概览。

两个参考宿主分别重新打开对方首次保存的文件，拒绝旧归档的哈希，并应用第二次经过核准的编辑。分发流程保留原始文件、两次保存和撤销后的归档。比较会检查双向编辑、预设与附件，以及恢复后归档的字节一致性。

保留的 Portable DSP 渲染只能使用指向其声明音频素材的 Production 区域。如果区域缺失或引用其他素材，Package C 会返回备用渲染 ID 和 regionIds 中的位置。仍可读取单独校验过的乐谱。

如果渲染引用 Production 中未声明的音频素材，打开报告会指出 audioAssetId 的位置和渲染替代项 ID。已验证的乐谱和原始归档仍可获取。

Production 中已声明的音频素材也需要自己对应的 Manifest 绑定。如果缺少该绑定，即使其他音频素材已经绑定，打开报告也会指出相应的渲染替代项并阻止试听。

绑定的素材必须是音频源。打开时也会检查渲染替代项声明的设备、Portable DSP 图及 Production 来源通道。引用不存在时会指出确切字段。已验证的乐谱与原始归档仍可获取。

在同一个渲染替代项中，每个区域 ID 只能出现一次。覆盖范围从非负整数 Tick 开始，至少持续 1 Tick，结束 Tick 不得超过 2^53 − 1。打开报告会指出重复的 regionIds 元素或越界的 coverage 对象。

打开预检支持 relationship 为 unassessed 且 basis 为 authored-fixture 的草案样例范围。近似结果或作者声明需要单独审查。区域列表为空的渲染替代项仍可读取，但不提供已保存音频的试听。

对于这些区域引用错误和缺少 Production 校验值的情况，Python 和 JavaScript 的打开报告与 Package C 返回相同诊断。诊断包含 DSP 文档路径、JSON Pointer 和目标 ID。宿主无需重新打开项目素材即可显示具体原因。

C 参考宿主通过 `--expected-archive-sha256` 传入已确认的 SHA-256，再指定素材。相同字节得到原有的打开报告。即使只修改 ZIP 注释，也会返回 `SDK.STALE_ARTIFACT` 在 `/originalIdentity/sha256` 并在读取所选文件前终止。

```sh
check_ostfp_package_c artifacts/handoff/required-assets.ostfp --opening --expected-archive-sha256 ARCHIVE_SHA256 --external-assets required-preset artifacts/handoff/external-preset.bin required-audio artifacts/handoff/external-audio.wav
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --require-freshness --reference-node node
```

遇到不受支持的包版本时，三种 SDK 均指向 manifest.json 中的 `/packageVersion`。如果包版本受支持，但声明的乐谱版本不兼容，则指向 `/score/version`。两种情况均返回 `SDK.UNSUPPORTED_FORMAT`，保留声明的版本供诊断，并允许宿主保留原始归档。

即使嵌入乐谱的哈希与清单一致，乐谱仍可能声明不兼容的版本或格式。打开报告返回 SDK.UNSUPPORTED_FORMAT、实际成员路径和 JSON Pointer /version 或 /format。报告保留清单声明的版本和归档标识，并阻止读取乐谱概览。

此测试使用相同的 OSTFP 比较 C、Python 和 JavaScript。测试覆盖预设恢复、预设缺失、大小相同但哈希不同、归档被替换以及 ZIP 损坏，并检查原始归档标识、乐谱概览、操作状态、诊断代码、目标 ID 和位置。恢复后，Package C 要求验证附属文档，才能读取完整版本。Python 和 JavaScript 报告其支持范围内的版本已可读取。

提供两个必需的文件后，会核对各自声明的摘要。如果 Production 文档中的素材仍缺少本地清单绑定，Package C 打开评估与 Python、JavaScript 都返回 `unbound-resource`，并提供 Production 成员路径和素材 ID。报告同时保留已验证的外部素材标识，宿主可以分别处理授权和重新绑定。Package C 仍要求先验证配套文档，再将整套数据视为可读。

本地绑定按文档路径和资源类型区分。Package C 的审查式打开评估还会检查 Core 声明的素材，以及当前包版本识别的 Portable DSP 和 Musical Expression 配套文档资源。三个文档都使用相同资源 ID 时，只绑定 DSP 资源只会清除 DSP 的诊断。Core 和 Musical Expression 仍分别报告各自的文档路径。

即使存在本地绑定，资源声明也可能与内嵌素材不一致。检查到摘要、媒体类型、用途或字节长度不符时，返回 `SDK.INVALID_MANIFEST`，并指出 `manifest.json` 中的 `/bindings/{index}` 与文档资源 ID。仍可查看已单独验证的乐谱概要和原件标识。在重新核查绑定之前，整个版本的读取、编辑、预览和渲染均被阻止。

已知的文档资源表也会拒绝资源类型错误的绑定。例如，DSP 文档需要 DSP 资源绑定。报告指出清单中的行和资源 ID，宿主可据此区分错误声明与资源缺少绑定。

素材声明缺失、文档资源表缺失和重复绑定会在清单相应行报告不同原因。仍可查看已验证的乐谱概览。编辑或渲染前须修正包并重新执行预检。

不解析的 supplement 和 metadata 文档可以作为包成员保留。它们的内容无法提供本地绑定所需的标准资源表。打开报告标明清单中的无效绑定，并保留原始归档和独立核验的乐谱概览。

保存渲染的覆盖范围需要受支持范围内的整数起始 Tick 和正整数时长。Tick 字段缺失或使用文本值时会阻止试听。打开报告指向替代音频的覆盖范围，并保留原始归档和已验证的乐谱概览。

如果覆盖范围对象缺失或 JSON 类型错误，打开报告会以清单无效诊断指出同一替代音频 ID 和覆盖范围字段。试听被阻止，宿主仍可显示经过核验的乐谱概览。

如果 `renderAlternatives` 列表或其中一项的类型有误，则返回 `SDK.INVALID_MANIFEST` 和 DSP 文档 ID。JSON Pointer 会指出列表或具体项的位置，即使该项位于有效项之后。

[验收测试脚本](../../../../examples/sdk/test_package_c_reviewed_opening.py)

C、Python 和 JavaScript 参考宿主在无法打开本地素材或文件总量超过宿主的字节上限时，会返回素材 ID 和从零开始的输入位置。文件读取前先核对归档标识。拒绝文件时保留原始归档，并在执行打开评估前返回。

从固定的基线示例生成必需的预设和 WAV。为 JavaScript 验收程序指定可信的 Python 可执行文件，使两个参考程序与同一份预期操作报告核对，包括项目选择过期和本地文件缺失的情况。

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python
```

在 C 打开报告中，音频或附属文档变更可阻止完整打开，同时保留独立验证的谱面概要。交接测试也核查谱面摘要错误和摘要正确但结构无效两种情况，两者都会阻止读取概要。

Production 文档中的无效通道项会返回 SDK.INVALID_MANIFEST，并指出具体的数组位置，例如 production.json 中的 /channels/1。C、Python 和 JavaScript 参考宿主使用同一归档对比该诊断。C 宿主仍可读取独立验证过的乐谱概览。

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 REPORT_SHA256
```

用相同的测试素材，JavaScript 参考宿主也可以独立重新打开含必需预设的 OSTFP，并导出已核验的保存版 WAV。它将乐曲、Production 和 DSP 文档、输入音频、设置、预设、保存版 WAV 和覆盖的 Tick 区间与已审核的凭据核对。输出会与 Python 参考宿主的结果比较，并要求使用新的输出路径。复现验收时，会在临时目录中重新生成 WAV，并核对记录的哈希。

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python --export-required-preview artifacts/required-preset-peer.wav
```

<a id="place-an-authorized-external-wav-in-a-receiving-host"></a>
### 在接收宿主中放置已授权的外部 WAV

示例读取外部声明与区段选中的 Production 素材，核对 URI、用途和 SHA-256，检查 WAV 格式，并从保存的 Source Tick 计算目标范围。使用完整的已授权 WAV，设置源偏移，把片段放入单位增益的单声道路由。48 kHz 下将素材的 [17, 12017) 放在时间轴的 [12000, 24000)。从第零帧导出单声道 PCM16，并在片段结束后保留静音。验证会报告首个不匹配的绝对帧。

```sh
python examples/sdk/place-external-ostfp-audio.py required-assets.ostfp ARCHIVE_SHA256 external-audio.wav external-preset.bin --render RECEIVING_HOST.wav
```

Windows x64 的 REAPER 7.86 在两个新进程中打开转换后的原生工程，得到完全相同的解码 PCM。输出偏移一帧时，验证会拒绝。此示例以只读方式使用 OSTFP、WAV 和预设。预设哈希单独校验，实际加载到插件需另行测试。

<a id="reopen-a-native-effect-with-the-external-wav"></a>
#### 重新打开使用外部 WAV 的原生效果器

使用下面的命令生成试验素材。参考示例在立体声路径中将单声道片段置中，并使用一个 CLAP Gain Preview 效果器。接收方只在已授权预设与 OSTFP 绑定的效果器状态一致时应用预设。这是该示例的检查规则。冲突用例中的预设虽已授权，但与保存状态的字节不同，因此在打开效果器前被拒绝。

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/effect-handoff --with-preset-playback
python examples/sdk/place-external-ostfp-audio.py effect-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-half.bin --preset-playback --reopened-state EXPORTED_STATE.bin --render RECEIVING_HOST.wav
```

在接收应用中按报告设置片段范围和源范围，在指定效果器中恢复已校验的字节，然后保存并重新打开原生工程。提供重开实例导出的状态，并从零帧以 48 kHz 单声道 PCM16 导出，区段前后保留静音。分别对比半增益和单位增益。要检查撤销，请旁通半增益效果器并导出，再撤销旁通、保存并重复半增益验证。

在 Windows x64 的 REAPER 7.86 中，两种增益重新打开后都保留了相同的状态和 PCM。旁通得到单位增益 PCM，宿主撤销后恢复半增益 PCM。验证拒绝了替换的状态文件及提交给半增益用例的单位增益渲染。接收方打开的是转换后的原生工程。插件格式和原始状态表示遵循各接收方的契约。

<a id="verify-a-vst3-preset-container-and-its-component-state"></a>
#### 验证 VST3 预设容器及组件状态

VST3 试验分别记录外部预设容器及绑定组件状态的哈希。预设包含类 ID 和两个固定区块。应用状态前校验类 ID 以及组件与控制器字节的一致性。试验使用无检测器路由的立体声增益效果器。将单声道 WAV 放在左侧，右侧保持静音。提交保存的组件状态字节和立体声 PCM16 渲染。

```sh
python examples/sdk/place-external-ostfp-audio.py effect-vst3-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-vst3-half.vstpreset --preset-playback --effect-format vst3 --reopened-state COMPONENT.bin --render RECEIVING_HOST.wav --render-stereo-left
```

Windows x64 的 Transit 0.7.6 导入了含完整 WAV 的 DAWproject，并保留源偏移。参考适配器使用预设读取器返回的状态打开保存的原生工程。在新进程重新打开后，两种增益的组件字节及左声道的 24500 个采样均匹配，右声道静音。类不符、过时组件状态和右声道有信号均被拒绝。解析器覆盖参考试验的固定区块结构。

<a id="capture-an-auv3-preset-with-externally-placed-audio"></a>
#### 使用已放置的外部音频采集 AUv3 预设

macOS 参考探针可将效果器的文档状态采集为二进制属性列表，并输入已授权 WAV。发送方保留完整 WAV 和预设。接收方校验两者的哈希，在新的 AUv3 进程中恢复预设，并按保存位置渲染区段。验证按值比较完整属性列表、Gain 和 Other gain 回读，以及包括前后静音的全部 24500 个单声道 Float32 采样，同时检查第二实例的参数回读。

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE --probe AU_PROBE --baseline reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE
```

第一条命令在 macOS 原生采集，第二条无需运行探针即可检查已保存的证据。Windows 测试使用模拟探针，并拒绝了一帧偏移和第二个参数的改动。此路径的原生采集尚未执行。

为验证音频，参考宿主先对 OSTFP 中必需素材的哈希进行校验，再由独立的 FluidSynth 加载合成 SoundFont。两次运行使用同一 MPE 计划，比较 Float32 PCM 哈希，并查看外部素材缺失和不匹配的诊断。乐器的加载方式由宿主决定。本例验证本地素材的离线播放。

```sh
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_EXTERNAL --require-external-soundfont
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_CONTROL
```

如需验证文件交接，请向独立播放器示例传入同一份已准备好的 MPE 计划。示例向播放器提供 SoundFont 和标准 MIDI 文件，保存立体声 WAV，并与省略压力事件的版本比较。试验以 48 kHz 的每帧对应一个 MIDI tick，保留同帧消息顺序。它检查发音、释放和所选通道的压力。文件音频驱动可按指定块大小重复试验。报告记录驱动模式、块大小和实测 PCM 哈希。设备处理时限和 DAW 行为须另行测量。

```sh
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FAST
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_128 --file-driver-block 128
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_512 --file-driver-block 512
python examples/sdk/check-sdk-adoption.py OUTPUT_MATRIX --mpe-player FLUIDSYNTH_EXE
```

[独立播放器验收示例](../../../../examples/sdk/check-mpe-player.py)

在 Windows 上，进程回环示例将独立播放器的 WASAPI 流采集为 48 kHz 立体声 Float32。它使用同一已授权 SoundFont 和两份带前导静音的 MIDI，并将采集范围限定到播放器 PID。检查时间戳、数据包连续性、音符起音间隔、两个音符的释放以及指定通道的压力衰减。默认输出会以较低增益短暂播放测试音。测量对象是 Windows 进程混音。物理输出转换、DAW 托管和回调时限需要分别验证。

```sh
python examples/sdk/check-mpe-player-loopback.py MPE_PLAN FLUIDSYNTH_EXE WASAPI_PROBE OUTPUT_LOOPBACK
```

[WASAPI 观测器源码](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp) · [进程音频采集示例](../../../../examples/sdk/check-mpe-player-loopback.py)

<a id="combine-opening-diagnostics-with-a-native-runtime-inquiry"></a>
### 将打开诊断与原生运行时查询合并

Python 参考命令可在生成打开报告时检查受信任的本地 C ABI 库。它列出指定预备处理路径的实测 ABI、能力 ID 和缺失的必需导出。只有可执行文件和库的字节、处理路径、客户端采样率和通道数全部一致时，才接受 WASAPI 观测记录。此查询用于确认已安装环境中的处理路径。项目图绑定和接收宿主的实时能力仍需分别验证。

```sh
python examples/sdk/read-ostfp-preflight.py SONG.ostfp --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --channels 2 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

<a id="verify-runtime-refusal-with-compiled-controls"></a>
#### 使用编译后的对照库验证运行时拒绝

使用已安装库的 C 客户端示例可以构建五个可加载的对照库，分别覆盖旧版 ABI、新版 ABI、缺少能力声明、缺少函数导出及能力 ID 重复。查询会核对诊断代码、处理器 ID 和指针。在 Windows 参考试验中，使用每个对照库打开同一个 OSTFP 只会阻止所选的原生实时路径。文档仍可读取，离线渲染的预检状态及原始归档的哈希保持一致。另一个历史 ABI 1 客户端换用当前 Windows 库后输出一致。

```sh
cmake -S sdk/portable-dsp/examples/c-api -B inventory-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_CHECK_RUNTIME_INVENTORY=ON
cmake --build inventory-build --config Release
ctest --test-dir inventory-build -C Release -R portable_dsp_runtime_inventory_controls -V
```

[C 运行时查询测试](../../../../sdk/portable-dsp/examples/c-api/check_runtime_inventory_controls.py)

<a id="match-the-selected-graph-to-the-prepared-path"></a>
#### 将选定的图与预备处理路径匹配

开发版预检可将选定的图与两种预备参考路径匹配。它检查采样率、通道数、节点、设置、重置、端口和连接，并报告绑定 DSP 文档的标识。图不匹配时会阻止所选路径并拒绝关联观测记录。匹配范围为配置。声明的 Float64 运算与原生 Float32 回调保持区分，接收宿主的实时能力仍需验证。

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/native-preflight --native-preflight-rate 44100
python examples/sdk/read-ostfp-preflight.py artifacts/native-preflight/native-preflight.ostfp --graph-id mono-sidechain-compressor --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

<a id="require-reference-callback-evidence-before-selecting-a-native-path"></a>
#### 选择原生处理路径前核验参考回调观测

可针对选定图启用参考回调要求。核验同一次记录是否覆盖精确匹配的原生库、参考处理器、采样率和通道布局，以及处理用时、经校准的堆观察和进程 I/O。报告区分已观测、缺少证据和已观测到违反条件。耗时超限、堆活动和 I/O 各有诊断代码、目标处理器、位置和原因。I/O 计数覆盖观测窗口内的进程，无法仅凭计数增加确定责任调用。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_PROBE DSP_DLL OBSERVATION.json \
  --fixture gain-filter-delay --sample-rate 48000 --blocks 150 --observe-heap --observe-io
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json --require-reference-callback
```

Windows x64 Debug 对增益、滤波、延迟路径和单声道侧链压缩器各测量 150 个处理窗口。两条路径都有记录显示处理时间在预算内，未观测到堆活动或进程 I/O。另一次增益路径记录中进程 I/O 计数增加一次，所要求的参考条件判为失败。缺少记录或提供其他处理器的记录均保持待核验。所选项目字节保持一致。实际宿主的回调仍需验证，离线渲染与项目读取各自独立评估。

<a id="attach-independent-playback-evidence-to-the-selected-graph"></a>
#### 将独立宿主的播放证据关联到选定图

对于固定的立体声增益、滤波和延迟图，将干声、处理后以及重新打开后导出的 Float32 WAV 分别命名为 dry.wav、graph.wav 和 reopened.wav。再加入保存的宿主项目 project.bin、进程输出的交错立体声原始捕获 live.f32le 及连续捕获记录 capture.json。指定导出内容在进程捕获中的起始帧。报告使用 SHA-256 标识输入文件、宿主可执行文件与处理模块。

```sh
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE \
  --host-build "Recorded host version and platform" --start-frame CAPTURE_START --rate 48000
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE --rate 48000 --verify
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --host-playback-report CAPTURE/report.json --host-executable HOST_EXE --host-module GRAPH_MODULE
```

重放验证用干声导出及四帧历史计算预期湿声，要求重开后的波形完全相同，并比较指定的实时播放区间。事前检查仅将观测关联到配置匹配的图，并保留独立的 C ABI 查询。Windows x64 的独立 DAW 中，48 kHz 下的 96000 个立体声帧全部精确一致。更换模块文件会拒绝该证据。

记录者声明进程捕获与宿主、项目及模块之间的对应关系。重放验证文件标识和信号比较结果。报告覆盖进程输出 PCM。回调期限、内存分配、阻塞 I/O 和物理输出须分别取证。

<a id="compare-live-clap-callbacks-in-independent-hosts"></a>
#### 比较独立宿主的实时 CLAP 回调

使用以下选项构建 Basic Graph 示例 `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`。为每个宿主进程将 `OSTF_CLAP_NOTE_TRACE_DIR` 设为各自的空目录，并设置 `OSTF_CLAP_CALLBACK_TIMING=1` 和 `OSTF_CLAP_CALLBACK_PCM=1`。播放测试素材并停用插件，以写出追踪和交错立体声 Float32 PCM。使用插件插入点的干声 WAV，此时尚未经过后续声像、增益和路由。常规使用时关闭追踪选项。

```sh
python examples/sdk/check-basic-graph-callback.py DRY.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --peer PEER_TRACE.json PEER_PCM.f32 PEER_PROJECT --peer-host PEER_EXE --require-within-period
portable_dsp_clap_host_test --basic-graph-process-check GRAPH_MODULE
```

检查器验证记录的完整性，以首个非零样本对齐共同输入，并比较包含尾音的输出。这种对齐方式适用于跨块信号检查。绝对位置需用独立测量的时间线标记验证。成对比较要求输入和模块身份相同、对齐后的 PCM 完全一致、回调块长不同。指定 `--peer-host` 时还要求宿主可执行文件彼此不同。时间检查将每次插件调用的实测时间与其块周期比较。

使用以下选项指定与测试素材第 0 帧对应的捕获帧 `--start-frame` ；对第二份捕获则使用 `--peer-start-frame`。偏移需独立于处理后波形测量。报告记录使用了指定帧还是检测到的起始位置。

将测试素材放在项目第 0 帧时，使用 `--timeline --peer-timeline` 从两个宿主的 CLAP 传输状态导出起始帧。检查器将 Q31 秒舍入到最近的采样帧，并要求播放回调在单个连续时钟上覆盖整个素材。存在间断、跳转或循环时，位置校验会拒绝记录。测量点为插件插入点。

REAPER 7.86 和 Transit 0.7.6 在 48 kHz 下按宿主报告的位置播放，全部 96,000 个立体声帧均与参考一致。Windows x64 的回调块长为 144、1,024 和 480 帧。捕获从项目第 0 帧开始连续播放。

在 Windows Debug 参考宿主中启用所有追踪模式，以 44.1 和 48 kHz 各连续执行 512 次 144 帧处理。追踪记录了全部准备和连续调用。在 1,038 次测量中，校准后的计数器未观察到共享 CRT 堆操作或进程 I/O 计数增加。

<a id="verify-a-forward-seek-with-and-without-a-host-reset"></a>
#### 验证向前跳转时宿主是否重置

将生成的 WAV 放在项目第 0 帧。从零播放，在第一段信号播放时向前跳到第 64,800 帧，并继续播放到第二段信号开始之后。使用相同的追踪选项捕获插件输出和传输状态。若宿主将单声道素材复制到两个输入声道，使用 `--channels 1` 生成项目使用的单声道副本，并用立体声素材进行比较。

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py SEEK.wav
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --seek --require-within-period
```

检查器跟踪一次向前跳转两侧的宿主时钟，将测得的波形与两个参考输出比较。一个保留四帧 DSP 历史，另一个将其清除。测试素材必须能区分两种参考输出。添加 `--require-seek-reset` 以要求在跳转边界重置。

在 Windows x64 的 48 kHz 下，REAPER 7.86 在 144 和 1,024 帧回调中均在跳转边界重置。Transit 0.7.6 在 480 帧回调中保留处理历史。每份记录都与对应行为的参考输出完全一致。要求重置时，检查器拒绝 Transit 的记录并报告边界帧。

<a id="verify-repeated-playback-over-a-loop-boundary"></a>
#### 验证循环边界上的重复播放

使用相同 WAV，将循环范围设为第 0 帧到第 24,144 帧之前。从第 0 帧播放，并至少完成一次回绕。除计时和 PCM 选项外，再设置 `OSTF_CLAP_LOOP_TRACE=1`。这会记录传输事件及其采样偏移。

```sh
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --loop-range 0 24144 --require-within-period
```

报告说明每次回绕是在块起点直接观测、由块内事件报告，还是根据给定区间和相邻块时钟推断。检查器按观测到的重置确定 DSP 状态，再与捕获的 PCM 比较。时钟间断或事件矛盾时拒绝比较。

在 Windows x64 的 48 kHz 下，REAPER 7.86 和 Transit 0.7.6 都在循环边界拆分块，保留 DSP 历史，并在三次回绕中与参考一致。两次运行中，REAPER 共提供了十个低于激活时所报最小值的块。Basic Graph 示例接受预分配上限内的非空短块，并报告这一差异。块内采样偏移事件通过合成输入验证。

<a id="verify-host-bypass-with-a-downstream-tap"></a>
#### 在下游测量点验证宿主旁路

将生成的 WAV 放在项目第 0 帧，依次插入 Basic Graph 和启用追踪的 CLAP Gain Preview，后者设为单位增益。以 48 kHz 播放时，在接近第 19,200 帧和第 33,600 帧的位置切换 Basic Graph 的宿主旁路。记录增益测量点的追踪和 PCM，以覆盖上游插件可能暂停期间的输出。

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py BYPASS.wav --bypass
python examples/sdk/check-basic-graph-callback.py BYPASS.wav TAP.json TAP.f32 PROJECT HOST_EXE TAP_MODULE \
  --bypass-window 19200 33600 --bypass-tolerance 1500 --effect-module GRAPH_MODULE --require-within-period
```

搜索容差以项目帧为单位。根据宿主控制方式设置边界，并与实测干声区间分别记录。检查器将完整的观测输出和四帧尾音与历史连续、暂停、重置的参考比较。交叉渐变及其他旁路行为需要各自的参考。

在 Windows x64 的捕获中，REAPER 7.86 与重置参考一致，Transit 0.7.6 与暂停历史的参考一致。两者在旁路期间均输出完全一致的干声 PCM。REAPER 的实际切换位置与包络指定的点存在差异。Transit 通过实时控制命令切换。观察范围为宿主管理的示例效果器旁路。

<a id="replay-retained-clap-captures-without-the-daw-or-plug-ins"></a>
#### 无需启动 DAW 或插件即可验证保留的 CLAP 捕获

每个用例保留插入点 WAV 为 dry.wav、回调追踪为 trace.json、Float32 伴随文件沿用原名，并将单次捕获的检查输出保存为 report.json。将文件分别放入 timeline、seek、loop 和 bypass 子目录。验证使用 Python SDK，完整矩阵还需要 Node.js 和 JavaScript SDK。

```sh
python examples/sdk/replay-basic-graph-callback.py bypass CAPTURES/bypass
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

重放验证检查三个输入文件，重新计算帧位置、PCM 和回调时间，并与记录结果比较。宿主、插件和项目的哈希来自原始报告。捕获来源需使用录制宿主的独立证据来确认。矩阵为每个用例单独记录状态，未提供捕获时标记为未运行。

使用相同模块和相同干声采样值，比较两个不同采样率下保留的时间线记录。检查使用各自的时钟和处理期限。按帧对齐的 PCM 一致可验证以帧数表示的固定延迟。以秒表示的持续时间会随采样率变化。

```sh
python examples/sdk/replay-basic-graph-callback.py timeline CAPTURE_44100 --rate-peer CAPTURE_48000
```

在 Windows x64 上的 Transit 0.7.6 中，两种采样率下对齐的 96,000 个立体声帧逐字节一致。44.1 kHz 下 320 次 441 帧回调和 48 kHz 下 274 次 480 帧回调均在各自周期内完成。结果来自插件插入点，两次使用同一个宿主可执行文件和 CLAP 模块。

在同一重放命令中使用 `--host-peer` 可比较实际采样率相同的两个宿主记录。两次采集必须使用相同模块和输入样本。

```sh
python examples/sdk/replay-basic-graph-callback.py timeline FIRST_HOST --host-peer SECOND_HOST
```

在 44.1 kHz 下，REAPER 7.86 的 Dummy Audio 记录与 Transit 0.7.6 的记录在全部 96,000 个立体声帧上相同。REAPER 记录了 634 次 256 帧回调和 189 次 1,024 帧回调。Transit 记录了 320 次 441 帧回调。所有回调均在各自周期内完成。比较验证插件回调的调度以及插入点 PCM。REAPER 运行使用 Dummy Audio 提供的调度时钟。

如有原始宿主可执行文件、CLAP 模块和工程文件，请按此顺序为首个采集传入 --source，并为第二个采集传入 --peer-source。工具会在比较 PCM 前与采集收据核对文件字节数及 SHA-256。即使没有原始文件，也可复核独立保留的采集。原始文件一致可验证记录的文件身份，复核使用已采集的回调和 PCM。

使用 bundle 命令可通过原始 ZIP 和独立核对的 SHA-256 验证已解压的采集包。它逐个对照清单和 ZIP 核验文件，并重新计算 44.1 kHz 和 48 kHz 的三项比较。宿主程序、模块和 DAW 工程与该脱离环境的资料包分开保存。

```sh
python examples/sdk/replay-basic-graph-callback.py bundle EXTRACTED --archive CAPTURE.zip --archive-sha256 REVIEWED_SHA256
```

SDK 采用验收矩阵分别支持宿主间比较和采样率间比较。矩阵为每组保存两份 WAV、回调跟踪、Float32 PCM 和采集报告。移动目录后，验证会通过保留的文件重新计算比较结果。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-host-pair HOST_A HOST_B \
  --clap-graph-rate-pair RATE_A RATE_B --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

<a id="use-retained-clap-evidence-in-the-project-preflight"></a>
#### 在项目预检中使用保留的 CLAP 捕获

将保留的用例关联到采样率相同的固定立体声参考配置。可针对多个用例重复设置要求，将重放验证纳入接收应用的预检策略。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --clap-callback-evidence loop CAPTURES/loop --require-clap-callback-case loop
```

重放评估标识所选图文档和原报告记录的来源身份。缺少必需用例时需要核查。采样率不匹配或报告被修改时，重放要求将被阻止。重放成功可满足此要求，目标宿主仍需单独进行实际回调验证。

在 Windows x64 上，REAPER 7.86 和 Transit 0.7.6 在 48 kHz 下与参考输出的 96,000 个立体声帧完全一致。REAPER 实测块长为 144 和 1,024，Transit 为 480。实测的 1,487 次调用均在各自的块周期内完成。另在 Windows Debug 参考宿主中，以 44.1 和 48 kHz 执行的 14 次调用未观察到共享 CRT 分配或释放，也未观察到进程 I/O 计数增加。阳性对照检测到了堆操作和同步读取。DAW 捕获涵盖插件执行时间和插入点 PCM。CRT 和 I/O 测量限于参考宿主。

<a id="verify-the-saved-dsp-graph-against-the-exported-sidechain"></a>
### 使用已保存的 DSP 图验证导出的侧链

导出立体声 CLAP 参考路径时，可以指定可选的 DSP 图 ID。预览会将保存的通道映射和压缩器参数与绑定的插件状态核对。它分别渲染启用检测器和检测器静音的情况，并记录两个 PCM 哈希。接收端重新渲染，并用这些波形核对 DAW 捕获的音频。

```sh
python examples/sdk/export-sidechain-dawproject.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --frames FRAMES --dsp-graph GRAPH_ID
```

<a id="offline-dsp-acceptance"></a>
## 离线 DSP 验收

宿主的预检将 JSON 布尔值与数字分开比较。拒绝节点或输入时，detailPointer 按已保存的顺序指向具体位置，pointer 仍指向包含该项的字段。只有所选图与预备配置匹配后才会检查端点。

如果工程无法读取，或所选 DSP 图与预备配置不兼容，启动检查会在加载库之前停止。报告分别记录端点采样率、留存的宿主 PCM 和回调中的资源活动。即使留存观测匹配，接收宿主的实时执行仍需验证。

离线渲染器拒绝已保存的结构时，会返回指向相应图、输入、节点或连接的 JSON Pointer。诊断涵盖无效节点 ID、重复节点、通道宽度不匹配和不受支持的字段。只有一个未知字段时使用转义后的字段名，有多个时则指向包含它们的对象。

 [静态图参数目录](../../../../examples/sdk/dsp-parameter-contract.json) 记录串行渲染器使用的增益、整数延迟和归一化双二阶滤波器的保存字段、单位和必填项。增益用有符号线性振幅比表示。延迟使用音频帧，并受配置的历史容量限制。双二阶滤波器需要全部五个系数，分母整体必须满足稳定条件。参考控件对增益使用线性换算，整数延迟恰好处于两个值之间时向上取整。单个双二阶系数没有定义界面归一化。

此目录适用于 Portable DSP 1.0.0 配置和静态渲染子集。在这些用例中，字段没有隐式默认值、插值或平滑。宿主控件将转换后的值写入保存字段。匹配配置版本时保留这些解释。带插值或平滑的实时控件使用相应的处理器准备或自动化契约。

```sh
python -B examples/sdk/check-dsp-parameter-contract.py
python -B examples/sdk/check-dsp-parameter-contract.py --native PORTABLE_DSP_C_LIBRARY
```

检查器根据已保存的 OSTFP 示例生成临时用例，更新清单摘要，并向 Python 和 TypeScript SDK 提供相同输入。六个用例产生预期 PCM，九个拒绝无效字段，一个因延迟历史容量超限而拒绝。可选的原生运行会检查一个接近分母边界的稳定双二阶滤波器，并拒绝三个临界或不稳定用例。解包 SDK 验收 ZIP 并安装内置 SDK 后，可重放这些跨语言检查。

验证当前 SDK 版本时，添加 `--require-pointers` ，即可同时检查错误位置和错误代码。用例选择已保存的 DSP 文档中的第二个图。如果该图的第二个节点包含无效增益，则返回 `/graphs/1/nodes/1/gain`。无效或缺失的双二阶系数指向相应字段。若两个分母系数共同导致不稳定，则指向整个双二阶节点，宿主可读取该节点的 ID 和两个分母系数。对于尚无这些指针的旧版 SDK，验证器仍能比较原来的输出和拒绝结果。

同一命令可检查已保存的、使用单声道侧链的立体声压缩器图。直接馈入检测器和使用显式单位增益复制矩阵都产生相同的预期 PCM。未传入可选侧链流时，检测器收到静音。检查器区分已保存的输入或连接错误与调用错误。例如，已保存的检测器通道数无效时指向 `/graphs/1/inputs/1/channels`，而检测缓冲区的大小不符时，指针指向 `/invocation/sidechain/inputF64le`。可选的 C ABI 重放用两种块划分验证相同的单声道检测信号。

<a id="compare-the-clap-reference-host-with-the-sdks"></a>
### 对比 CLAP 参考宿主与 SDK 的输出

在源码目录构建 SDK 后，请参照 [配置 CLAP 示例构建](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) 并使用 ABI 库、参考宿主与侧链模块运行同一个验证工具。

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --native PORTABLE_DSP_C_LIBRARY --clap CLAP_HOST SIDECHAIN_MODULE
```

CLAP 宿主测试将共用的检测信号归一化为 `[0, 1, 0.25, 1]` 并设置 −12 dBFS 的阈值、2:1 的压缩比和 50 ms 的释放时间。在 44.1 和 48 kHz 下，测试将立体声节目与单声道检测信号送到不同端口，再按两个离线 SDK 和 C ABI 测试使用的同一公式核对输出。随后在新进程中恢复插件设置，同时检查一次处理四帧和按 1、2、1 帧处理的结果。检测信号静音时应输出原始音频。JSON 报告记录端口、二进制哈希、预期样本和最大误差。Windows x64 参考测试测得原生路径的最大误差为 1.416 × 10⁻⁸。此测试覆盖 CLAP 参考进程及波形一致性。

SDK 验收 ZIP 可用随附的 SDK 和本地构建的原生二进制文件执行同一项对比。解压后，传入 ABI 库、参考宿主和 CLAP 模块的路径。

```sh
python -B examples/sdk/replay-adoption-bundle.py --clap-sidechain PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

PCM 比对以 44.1 kHz 双声道图为对象，将相同的 257 个输入帧送入 Python 和 JavaScript 的 Float64 渲染器以及原生 Float32 处理器。压缩器直接使用声明的单声道检测器。原生路径在重置后以不同长度的块重复处理。记录报告 PCM 差异，音频设备的时限需要另行测量。

```sh
python examples/sdk/check_prepared_dsp_pcm.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY mono-sidechain-compressor artifacts/mono-key-pcm
node examples/sdk/check-prepared-dsp-pcm.mjs artifacts/native-preflight/native-preflight.ostfp artifacts/mono-key-pcm
```

两个脚本使用同一试验素材，验证 OSTFP 中绑定的图并比较 Float64 输出字节。立体声增益与延迟使用全部采样，单声道双二阶滤波使用左声道。两例检查尾音、补偿元数据和对错误采样率的拒绝。能力选择保留 `unknown` 状态，并拒绝模块版本、文档版本或操作不符的请求。 [预期采样](../../../../examples/sdk/adoption-vectors.json) · [Python 验证脚本](../../../../examples/sdk/check-adoption.py) · [JavaScript 验证脚本](../../../../examples/sdk/check-adoption.mjs)

```sh
npm --prefix sdk/typescript run build
python examples/sdk/check-adoption.py
node examples/sdk/check-adoption.mjs
```

已发布的图约定定义了端口类型、单位、初始状态、补偿帧数和尾音帧数。参考渲染器从重置状态开始，使用固定采样率和声道数。定位使用已有的 Source Tick、有限 Visit 和音频帧 API。跳转后的状态重建、自动化连续性和实际宿主的回调时间需要分别验证。 [DSP 用法与原生示例](../sdk/portable-dsp/README.md) · [音频指南](../../../guides/zh/audio.md)

<a id="check-overlapping-notes-in-an-independent-host"></a>
### 在独立宿主中检查重叠音符

加载接收原生音符事件的 CLAP 正弦波预览音源。在 48 kHz、120 BPM 下，把 MIDI 音符 69 放在第 0–4800 帧和第 2400–7200 帧，力度分别为 64 和 96。使用同一个乐器实例，释音时间为 480 帧。分别导出单独播放每个音符、同时播放两个音符以及重开项目后同时播放的结果，每次导出 24,000 个立体声帧。保持轨道增益、音色和导出设置一致。该预览音源线性叠加各声部，因此可将两份独奏波形相加作为参考。用两个独立乐器实例各播放一个音符作为阳性对照。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480
```

报告给出首次差异所在的采样帧和声道、最大绝对误差以及重开后样本是否完全相同。第一个音符释音结束后，单独检查第二个音符是否持续发声。此工具复用现有 WAV 解码器，无需增加 SDK 或格式要求。 [测试乐谱](../../../../examples/sdk/stacked-notes.ostf) · [WAV 检查工具](../../../../examples/sdk/tools-editing/check_stacked_note_daw.py)

传入保存的项目及其观测记录，以便将 WAV 结果与接收端保存的音符关联。通道从零开始编号。若接收端保存的项目提供音符 ID，请记录该值。运行时传递音符 ID 需要单独观测。

<a id="observe-the-hosts-clap-note-input"></a>
### 观察宿主送入的 CLAP 音符

使用以下选项配置独立 CLAP 示例 `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. 启动测试宿主时设置 `OSTF_CLAP_NOTE_TRACE_DIR` 指向已有的空目录，然后打开保存的工程，渲染并卸载乐器。CLAP 原生音符正弦波示例记录事件类型、音符 ID、端口、通道、琴键和采样偏移。在停用时，每次有数据的激活会写入一个 JSON 文件。每个进程使用单独目录，并丢弃下列值非零的记录 `omitted`. 回调只复制到固定缓冲区，不写文件。日常构建应关闭此选项。

Windows x64 离线录制中，两个单实例方案保存的时间范围为第 0–4800 帧和第 2400–7200 帧。宿主在第 2400 帧同时发送 ID 0 的 Note Off 和 ID 1 的 Note On，并在第 4800 帧发送 ID 1 的 Note Off。即使工程使用通道 0 和 1，四个事件也都采用通道 0。分开的实例各收到 4800 帧的音符时长。三组重新打开后导出的 PCM 都与关闭记录功能的构建完全一致。

另一项 MIDI 导入测试中，保存的 Poly Pressure 指向通道 0 和琴键 69。在第 3600 帧，ID 0 已收到 Note Off，乐器收到数值为 32/127 的 CLAP Pressure，目标是第二声部的 ID 1。这些结果覆盖一个独立宿主构建的离线路径。参考宿主还验证了在 ID 2 发声时向 ID 1 发送测试专用的 Volume 表情。

为每个保存的实例提供一份记录。在导出边界或借助独立的时间标记，测量与 WAV 第零帧对应的记录帧。以各自的首个 Note On 对齐会掩盖音符起点的偏移。JSON 报告保留记录哈希、实测音符时长以及回调诊断，并单独报告 PCM 诊断。对于导入的力度测试，使用 CLAP Pressure ID 6 和数值 32/127。可选的表情检查验证事件在重叠期间是否送达第一个音符。声音效果需另行比较表情 WAV。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --clap-trace track-1 192000 TRACE.json --clap-expression 3600 6 0.25196850393700787
```

从歌曲第 0 帧连续播放时，使用 `--clap-trace track-1 transport TRACE.json` ，前提是宿主提供 CLAP 秒时间轴。检查器将定点位置转换为音频帧，并加上最近一次播放位置更新后的偏移。此测试会拒绝位置缺失、循环、预滚及位置倒退。

在 Windows x64 上，四种 48 kHz 实时播放均重现了离线导出时的事件结果，包括停止过早和表情目标错误。播放时钟将回调定位到歌曲时间轴，定位无需以首个 Note On 为起点。另行通过 WASAPI 录制进程音频，对齐波形后与相应的离线 PCM 完全一致。录制中未发现不连续或时间戳错误。测试覆盖单个宿主构建的回调传递和录制音频。多个实时宿主中的内存分配和阻塞行为尚未测量。

<a id="check-saved-gates-and-addressed-note-delivery-after-reopen"></a>
#### 检查重新打开后的已保存音符时段和定址投递

对固定的 48 kHz A4 测试素材，在重新打开同一个已保存项目的前后，捕获原生音符行和启用追踪的 CLAP 乐器输出。每行 CSV 包含起始帧、排他的结束帧、从零开始的通道、音高与力度。使用 C ABI 渲染器生成的独立表达参考和叠音参考 WAV。双通道对照将第二个音符置于通道 1，压力保留在通道 0。

两次运行均使用 `OSTF_CLAP_CALLBACK_PCM=1` 启用 PCM 录制。

```sh
python examples/sdk/check-addressed-note-reopen.py PROJECT expressed.wav --plain-wave stacked.wav \
  --before BEFORE.csv BEFORE.json BEFORE.f32 --reopened REOPENED.csv REOPENED.json REOPENED.f32 \
  --second-channel 1
```

报告分别检查保存的音符时段、投递地址和捕获的 PCM。重新打开时按事件角色匹配音符身份，因此只要保持地址关系，实例可以重新分配 ID。仅与音符门控参考一致时，验证的是时段结果。定址表达仍需要正确的事件和带表达的波形。

在 Windows x64 的 REAPER 7.86 中，同通道保存音符的观测显示第二音符在第 4800 帧结束，预期为第 7200 帧。分开通道后，两音符时段均保留，PCM 与仅音符门控参考完全一致。两种捕获都没有不同的 CLAP 音符 ID 或定址压力。各用例在重新打开前后的音符、事件和 PCM 观测一致。

<a id="compare-an-mpe-route-for-the-same-two-notes"></a>
#### 比较同一对音符的 MPE 路径

从原封不动的 Core 样本生成试听 MIDI。将重叠音符分配到两个 MPE 成员通道，把源 tick 换算为帧后将试听时间放大 1200 倍。将 MIDI 作为媒体源导入并与保存的项目一起保留。使用具备追踪功能的 MPE 乐器记录重新打开前后的事件和回调 PCM。

```sh
python examples/sdk/check-addressed-note-mpe-route.py --write-midi intent.mid
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --native-capture NATIVE_CAPTURE --native-second-channel 1
```

检查器核对数据包顺序、帧号和成员通道，将 8,000 帧立体声音频与 C ABI 参考波形比较，并检查重新打开前后的 PCM 字节。事件和音频均通过才选择该路径。可选的原生路径记录单独报告拒绝原因。试听路径手动配置，证据适用于指定样本与接收端。

在 Windows x64 上，REAPER 7.86 两次都传递了七条预期消息，包括第 3600 帧发往第一个音符通道的压力。两次 PCM 均与参考波形零误差，且字节完全一致。把压力转到第二个音符通道后，检查器返回 `mpe-message-channel` ，并且未选用该路径。

若要以只读方式复验，请按下方结构保留文件。原生对照的第二个音符使用从零计数的通道 1。验收矩阵复制验证过的输入，并在验证矩阵时重新比较。

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  route-comparison.json
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  native/captured.rpp
  native/before-notes.csv
  native/after-notes.csv
  native/before/notes-0.json
  native/before/notes-0.f32
  native/after/notes-0.json
  native/after/notes-0.f32
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --addressed-note-route-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="measure-heap-and-io-in-the-clap-reference-callback"></a>
### 测量 CLAP 参考回调中的堆操作和 I/O

使用共享 MSVC Debug CRT 构建 Portable DSP、CLAP 参考宿主和原生音符乐器。通过现有脚本导出重叠音符方案并传给参考宿主。探针先验证能观察到模块的内存分配、释放以及同步读取。对照缺失或回调中出现内存操作或进程 I/O 时，命令返回失败。

```sh
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_NOTE_CLAP --export KEEP_RESULTS
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-process-check KEEP_RESULTS/stacked.txt
```

Windows x64 参考运行在模块创建与销毁期间观察到 5 次分配、5 次释放，以及 1 次校准读取。48 kHz 下的 599 次回调中，受测计数均为零。测试使用重叠音符和单音符 Volume 事件重复验证取消操作，并同时检查立体声输出、重复处理后的 PCM 以及堆和 I/O 计数。测量范围是参考回调期间的共享 Debug CRT 和 Windows 进程 I/O。内核等待、独立 DAW 线程和其他分配器需要单独测量。

<a id="translate-vst3-events-to-portable-dsp-voices"></a>
### 将 VST3 事件转换为 Portable DSP 声部

独立的 VST3 示例接收一条事件总线，通过现有的 Portable DSP 声部池写入 Float32 立体声。Note On、Note Off、Volume 和 Tuning 使用明确的 VST3 音符 ID。归一化 Volume 为 0.25 时增益为一，为 0.125 时增益为 0.5。缺失 ID、音符地址冲突和不支持的表情类型会返回诊断，并保留当前音频块和声部状态。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-notes -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT
cmake --build build-vst3-notes --config Release
ctest --test-dir build-vst3-notes -C Release --output-on-failure
```

直接参考测试在 44.1 和 48 kHz 下使用 257 帧和 509 帧块，将重叠音符、表情和独立停止与两个单独生成的正弦声部比对。另行验证拒绝和重置。 [VST3 Note Expression 事件](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/structSteinberg_1_1Vst_1_1NoteExpressionValueEvent.html) · [示例源代码](../../../../sdk/portable-dsp/examples/vst3/note_events.hpp)

在 Windows 上，示例还构建一个 VST3 乐器模块。另一个 CTest 查找工厂、打开组件，并通过 VST3 事件列表提供 Note On、Volume、Tuning 和 Note Off。它比较离线和实时处理模式下渲染的 PCM。模块拥有一个事件输入和一个立体声输出。宿主可通过音符表情控制器发现总线 0 上的 Tuning。独立 DAW 对 Tuning 的保存和重新打开仍待实测。

VST3 Tuning 将归一化值与 0.5 的差乘以 240，得出半音数。例如，0.55 将指定音符升高一个八度，0.5 恢复发音时的音高，包括音分偏移。声部保持相位连续，并在事件的采样偏移处应用更改。另一个持续发声的同 MIDI 音高音符保留自己的频率。结果频率达到或超过奈奎斯特频率时，写入音频之前即拒绝。 [VST3 Note Expression 的参数范围](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/namespaceSteinberg_1_1Vst.html)

VST3 参考宿主还测试了从第 4000 帧离线重启。宿主在同一组件上停止并恢复处理，处理并丢弃目标前的输出，然后将第 4000 至 7299 帧与连续立体声 PCM 对照。重启时两个重叠的 A4 音符仍在发声。构建 VST3 事件列表之前，宿主分别丢弃发送至音符 ID 17 的旧 Note Off 和旧 Volume 事件。缺失或未知的音符 ID 由乐器检测。若旧事件的 ID 再次有效，乐器仍可能接受该事件，两个未过滤的对照均验证了这一点。事件从入队到交付应保留对应的传输代次。报告记录目标帧、音符 ID 以及过期事件诊断代码。此测试覆盖参考模块的处理生命周期及离线音频。

Windows 上的独立 DAW 将模块识别为乐器，并在重新打开工程前后分别渲染六种配置。每种配置的 PCM 前后都一致。两个单实例方案的第二个声部提前停止。拆分实例后，PCM 在容差内与 VST3 独奏导出之和一致。导入的力度改变了 PCM，波形无法单独确认宿主送出的 VST3 事件或目标。

<a id="observe-events-received-at-the-vst3-process-boundary"></a>
### 观察 VST3 处理边界收到的事件

使用以下选项构建模块 `-DPORTABLE_DSP_VST3_NOTE_TRACE=ON`是的设置 `OSTF_VST3_NOTE_TRACE_DIR` 指向已有的空目录，接着打开工程、渲染并卸载乐器。每个宿主进程使用独立目录。观察工具记录采样偏移、宿主提供的工程块位置以及导致处理拒绝的事件。省略计数非零的记录不可用于比对。

在 48 kHz 下，独立 DAW 在第 2400 帧同时发送 ID 0 的 Note Off 和 ID 1 的 Note On。即使工程使用不同通道，两者也都采用通道 0。第 3600 帧的 Poly Pressure 到达 ID 1，已保存的目标原为通道 0 上的第一个音符。旧版乐器拒绝了包含不支持事件的处理块。参考乐器现在核对 ID、音高和通道，并将明确寻址的 Poly Pressure 用作相应正弦声部的线性增益。此响应是参考乐器的设计。重新测试时宿主仍选错目标，但事件被接受，PCM 从第 3600 帧开始变化，并收到随后的 Note Off。

每条路径各连续渲染一次同一保存工程。每次渲染为每个乐器实例的激活选取一份记录。检查器比较工程帧位置、事件顺序、音符地址、数值和音频块拒绝结果。报告保留记录哈希和 VST3 声明的处理模式。结果用于比较两条路径的事件传递。判断音乐忠实度需要分别核对已保存音符和 PCM。

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline OFFLINE_TRACE.json --playback PLAYBACK_TRACE.json --sample-rate 48000
```

独立 Windows DAW 的四个 48 kHz 播放案例与对应导出的事件一致，波形对齐后 PCM 也一致。两条路径的 VST3 处理模式均为 0。WASAPI 进程录制单独确认了实时播放，未发现不连续或时间戳错误。实时播放也重现了同实例提前停止，以及第 3600 帧将力度发送至 ID 1 的现象。

增加无参数控制器和空保存状态后，第二个 Windows DAW 成功加载参考乐器。分通道工程重新打开后保留了两个音符的起止位置。同一通道工程的保存观测显示两音均在第4800帧结束。两次实时捕获中，VST3 Note On、Note Off 和 Poly Pressure 的音符 ID 均为以下未指定值。 `-1`。重新打开前后工程位置与地址一致。参考乐器拒绝了这些事件，设备输出前的捕获没有可听的乐器声音。测试路径重复传递了无原生音符身份的事件。

参考乐器提供主动启用的地址兼容模式。启动宿主前设置下列变量。无 ID 的 Note On 可在空闲的通道与音高组合上启动本地声音。无 ID 的 Note Off 或 Poly Pressure 只能作用于同一组合上唯一发声的音符。重叠导致歧义时返回以下诊断。 `ambiguous_note_address` （追踪块错误11）。被拒绝的处理块保留发声状态与输出缓冲区。Volume 表情仍需原生 ID，默认模式的音符事件均要求原生 ID。兼容选项在激活时从测试环境读取。

```text
OSTF_VST3_NOTE_ADDRESS_FALLBACK=1
```

独立 Windows 宿主以48 kHz 播放分通道的两个音符，第3600帧的压力作用于通道0。与计算所得立体声参考的最大误差为1.31e-8。同通道对照在第2400帧报告地址歧义，第7200帧释放被拒绝的音符时找不到对应声音。每组10000帧捕获与重新打开后的捕获逐字节一致。此用例验证通道与音高寻址。

创建验收矩阵时使用以下 VST3 证据选项，可保留两份宿主捕获及其结果。报告分别记录原生音符 ID、通道和音高兼容模式、同地址重叠及保存后重开。分通道捕获的完整 PCM 与歧义对照的前1024帧分别与计算得出的参考值对照。矩阵验证会校验文件哈希并重新执行比较。结果适用于提供的捕获。

```text
CAPTURES/{split,same}/
    project.bin                  # Copy of the DAW's saved project
    stored-notes.txt             # startFrame endFrame channel pitch velocity
    audio.f32le                  # Stereo at 48 kHz, project frames 0 through 9999
    trace/notes-0.json
    reopen/stored-notes.txt
    reopen/audio.f32le
    reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_address_fallback.py CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-address-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

录制若包含停止或预览事件，请使用以下排他结束帧选项。工程第0帧的首个事件作为激活时钟锚点，范围内核对两个时钟，并报告排除的后续事件数。追踪比较验证可重复性，音乐事件适合性还需使用下方保存音符和地址的检查。

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline PLAY.json --playback REOPEN.json \
  --sample-rate 48000 --project-end-frame 10000
```

原生 ID 测试适配器使用 CLAP 宿主的采样时钟并调用单独加载的 VST3 乐器。固定调度在通道0为重叠的两个 A4 音符分配 ID 17和23。第3600帧的 Volume 仅针对 ID 17，第4800和7200帧分别消音。Windows x64 DAW 中的 VST3 追踪收到五个原生事件，设备前的立体声 PCM 与计算参考的最大误差为1.12e-8。新进程重开工程后逐字节复现10000帧 PCM。此结果验证适配器路径。DAW 工程保存适配器及输出路由，测试适配器将音符调度直接交给 VST3。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 \
  -DPORTABLE_DSP_VST3_LIVE_ID_FIXTURE=ON -DPORTABLE_DSP_VST3_NOTE_TRACE=ON \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" \
  -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Release
```

同一次构建会生成名为 portable_dsp_vst3_live_tuning_fixture.clap 的独立 Tuning 适配器。它在第 3600、4200 和 4600 帧将归一化值 0.55、0.45 和 0.5 发送至音符 ID 17。第二个 A4 保留音符 ID 23 和原音高。每个宿主的 10000 帧立体声都与相位连续的参考输出比较，重新打开后必须保持 PCM 字节一致。

同一次构建提供以下 Windows 数字设备播放适配器 `portable_dsp_vst3_device_id_fixture.clap`。前置 12,000 帧静音，避开宿主启动播放时的音量变化。样例向一个 VST3 乐器发送两个重叠的 A4，只对 ID 17 施加 Volume。将适配器和乐器的二进制文件放在归档根目录。 `first` 和 `reopen` 文件夹分别保留打开和保存的工程、宿主观测、VST3 音符跟踪和两路 WASAPI 采集。校验确认新进程打开了同一份已保存的工程，两次 10,000 帧的进程采集逐字节相同，并且数字端点在实测电平下与计算所得的立体声参考匹配。

比较两个 DAW 时，将上述目录分别放在 `primary` 和 `peer`下。每个阶段中，各 DAW 的原始工程字节分别保存为 `saved.project` 和 `opened.project` 。归档根目录只保留各二进制文件的一份副本。重放核对四个独立进程和两个不同的宿主可执行文件。报告分别给出逐字节相等结果，以及考虑各数字端点记录电平后的容差结果。

要测量内部 VST3 处理器，使用共享的 MSVC Debug CRT 构建两个二进制文件。启动每个宿主之前，将 `OSTF_VST3_DEVICE_PROCESS_TRACE_DIR` 设为跟踪目录的绝对路径。将 `trace/device-process-0.json` 保存在每个阶段的目录中，并在独立检查器中使用 `--require-activity` 。检查器确认有界记录与 WASAPI 采集来自同一进程，用 QPC 观测核对首尾音频位置，并将每次调用时长与相应的块时长比较。内存校准会创建和释放一个 VST3 组件，I/O 校准在播放前读取乐器模块。Debug CRT 计数只覆盖所观察线程上的内部处理调用。I/O 计数覆盖该调用期间的整个宿主进程，无法识别操作来源，也无法判断操作是否发生阻塞。

验证现场停止与重启时，保持适配器处于加载状态。从第零帧播放，在 Volume 事件之后且仍至少有一个音符发声时停止。留出静音间隔，返回第零帧并完整播放。每个宿主目录保存原始工程字节、连续的音符跟踪、处理活动报告和两路连续的 WASAPI 采集。检查器核验处理器实际停止位置及当时活动的音符 ID，确认重置出现在两段回调之间，分别将首次播放直到 Volume 变化后的部分及重新播放的全部 10,000 帧与独立计算的波形比较。重置报告仅覆盖实测的那次重置调用。

```sh
python examples/sdk/check-vst3-native-id-restart.py RESTART_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-restart RESTART_BUNDLE
```

设备 ID 适配器也支持 44.1 kHz。启用时，它将 48 kHz 样例时钟上的各事件绝对位置转换为最接近的帧，半帧向上取整。250 ms 静音后，两枚音符在第 11,025 和 13,230 帧开始，Volume 在第 14,333 帧改变，两个音符在第 15,435 和 17,640 帧释放。44.1 kHz 下，静音结束后的比较窗口为 9,188 帧。

要验证宿主混音及设备转换以前的乐器输出，还要设置 `OSTF_VST3_DEVICE_PROCESS_PCM=1` 并将 `trace/device-process-0.f32le` 与音符和活动跟踪一同保留。请在宿主观测中记录实际的音频后端。重放归档时使用 `--callback-only` 。校验涵盖中断前的完整播放及重启后的比较窗口，包括开头的静音。处理器输出与 WASAPI 结果分别报告。

```sh
python examples/sdk/check-vst3-native-id-restart.py CALLBACK_BUNDLE --callback-only
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-callback-restart CALLBACK_BUNDLE
```

要预先准备固定的定位点，请在打开参考适配器前设置 `OSTF_VST3_DEVICE_PREPARED_SEEK=1` 。在激活期间，样例每次调用最多使用 128 帧暂存缓冲来推进 VST3 声部状态，并丢弃该段音频。宿主从 44.1 kHz 的第 14,700 帧或 48 kHz 的第 16,000 帧开始播放。两个 A4 此时都在发声，音符 17 已应用 Volume。在各采样率目录中保留 `primary` 和 `peer` 两套收录，其中包括 `continuous` 和 `seek` ，并打开同一个工程。保留实际发声那次激活的 VST3 跟踪和校准过的回调采集。验证器比较 44.1 kHz 的 5,513 帧以及 48 kHz 的 6,000 帧与连续播放波形，包含两个音符的释放。这项可选试验在播放之前准备一个指定的起点。

```sh
python examples/sdk/check-vst3-prepared-seek.py SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-prepared-seek SEEK_BUNDLE
```

要验证播放中的预备切换，请在启用回调跟踪和 PCM 之外设置 `OSTF_VST3_DEVICE_LIVE_HANDOFF=1` ，然后以 48 kHz 从零播放一次。样例请求向前切换到源第 16,000 帧，随后向后切换到源第 14,400 帧。工作线程以固定块准备备用实例。在可于块边界采纳备用实例之前，DAW 回调持续处理当前乐器。样例改变内部源位置时，DAW 走带保持连续。

在各宿主目录中保留打开和保存的工程、两路原生音符跟踪、切换决定、回调 PCM 和两路 WASAPI 采集。这两个目录为 `primary` 和 `peer`。校验器核对两次等待和两份旧处理器归还回执，根据各宿主实际切换位置推导预期波形，并分别比较处理器输出、进程回环和数字端点。向后切换后，可在两个宿主之间逐字节比较同一源区间。

```sh
python examples/sdk/check-vst3-live-handoff-device.py LIVE_HANDOFF_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-live-handoff LIVE_HANDOFF_BUNDLE
```

要测试 DAW 自身发出的播放位置跳转，请启用 `OSTF_VST3_DEVICE_HOST_SEEK=1` 并使用相同的跟踪和 PCM 选项。以 48 kHz 从第 0 帧开始播放。播放期间先将工程位置移到第 17,760 帧，并在首次准备完成前移到第 10,128 帧。参考实现的工作线程会有意延迟首次准备。音频回调继续处理当前音源，直到能在准确的宿主块边界采用最新的准备结果。示例保留 12 个请求块的准备时间，单独记录连续输出时钟，并在请求被替代或错过边界时将备用实例交还给工作线程。

采用与脚本切换相同的目录结构保存两个 DAW 的观测数据，并使用 `trace/host-seek-handoff.json` 作为决策记录。验收要求两个回调输出及其音符跟踪与独立计算的音源时间表一致，并分别报告每个 DAW 的进程回录和数字端点是否一致。首次 Windows 双宿主测试中，两个回调的最大误差均在 1.115e-8 以内。一个宿主的两路数字回录均一致，另一个在播放位置改变后两路都出现可测差异。该观测覆盖 48 kHz 下的参考乐器和两次已记录的跳转。

```sh
python examples/sdk/check-vst3-host-seek-device.py HOST_SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek HOST_SEEK_BUNDLE
```

为定位输出差异，请以每次回调 256、512 和 1024 帧重放同样的跳转。在单位增益的主输出上插入 [主输出采集 JSFX](../../../../examples/sdk/tools-editing/ostf_host_seek_master.jsfx) 。连接到共享区域 `OSTF_Host_Seek_Master` 并在播放之前清除第 0 个单元。停止后调用 [Lua 导出脚本](../../../../examples/sdk/tools-editing/export_host_seek_master.lua) 并指定输出路径 `master-tap.f32le`。每次录制后，将宿主版本、WASAPI 模式、采样率和报告的块大小以四个制表符分隔字段写入 `device.tsv`。将各次录制存放在以下名称的目录中 `256`, `512` 和 `1024` ，与两个共用参考二进制文件并列。检查器将各次完整的主输出与回调输出比较，并分别报告进程回录和数字端点回录的差异范围及对应的音频数据包位置。

在 256 帧配置下，12 个块的准备时间为 64 毫秒。参考实现可以报告 `seek-target-missed-boundary` 并继续当前音源的播放。若要延长准备时间，请在激活之前设置 `OSTF_VST3_HOST_SEEK_MIN_PREPARATION_MS` 。参考实现将设定时长向上取整为完整的回调块，并至少使用 12 个块。在最低 240 毫秒时，同一项 256 帧测试采用了最新的跳转。可将恢复录制放在 `recovery-256` ，并将该次录制使用的两个二进制文件一并保存。此时检查器要求基准录制错过边界，并且恢复录制成功采用跳转。

Enable `OSTF_VST3_HOST_SEEK_CANCEL_SUPERSEDED=1` ，即可使用原来的 12 块窗口测试后台取消。参考实现处理完 12,288 帧后暂停第一次准备。工作线程在准备块之间检查最新的代次，收到下一次跳转时丢弃部分准备状态，并重置备用音源以准备新目标。将取消录制及其两个二进制文件存放在 `cancel-256`。重放要求首次准备只完成一部分且未发布，第二次准备完整完成并在宿主的准确块边界采用。根据实际准备的前缀校验两份原生音符跟踪。

如果在独立的 DAW 中测试取消且两路数字回录均符合参考值，请将第二个 DAW 的证据存放在 `cancel-peer`。该测试使用与取消录制相同的两个二进制文件。重放工具会确认第二个宿主及其进程均不同。

```sh
python examples/sdk/check-vst3-host-seek-master.py HOST_SEEK_MASTER_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek-master HOST_SEEK_MASTER_BUNDLE
```

```sh
python examples/sdk/check-vst3-native-id-device.py CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-playback CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

双宿主验证读取 primary 和 peer 两个采集目录。各目录包含保存的工程、重开前后的事件记录和 PCM，以及记录宿主构建版本、操作系统、架构、采集方式及宿主、适配器和 VST3 可执行文件哈希的 origin.json。两个宿主使用相同的适配器和 VST3 模块。比较分别报告 Float32 误差和字节一致性。在 Windows 上，设备前的播放采样与另一宿主的离线导出最多相差 1.51e-16。两者重新打开工程后都恢复了适配器路径。Tuning 事件由适配器提供。DAW 内编辑的 Tuning 保存和恢复需要单独验证。

```text
primary/ and peer/
  origin.json         hostBuild, os, architecture, captureMode
                      hostExecutableSha256, adapterSha256, vst3ModuleSha256
  project.bin
  audio.f32le
  trace/notes-0.json
  reopen/audio.f32le
  reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE --tuning
python examples/sdk/tools-editing/check_vst3_native_identity.py PAIR --tuning-pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

在48 kHz 宿主中加载 CLAP 测试模块。启动宿主前设置以下变量，并为初次及重开后的运行分别指定捕获与追踪目录。从工程第0帧开始播放。追踪和 PCM 文件名沿用地址证据用例。向验证器提供保存的工程字节。

```text
OSTF_VST3_REFERENCE_MODULE=ABSOLUTE_PATH_TO_TEST_VST3_MODULE
OSTF_VST3_NOTE_TRACE_DIR=TRACE_DIRECTORY
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE_DIRECTORY --project SAVED_PROJECT
```

创建验收矩阵时，请将原生适配器捕获与名为 project.bin 的已保存工程副本放在一起，并与地址兼容捕获一起提供。矩阵分别记录宿主时钟适配器的原生 ID 成功及地址兼容路径缺失 ID。验证从保留文件重新执行两项比较。原生用例同时检查重开后的 PCM 和计算参考波形，包括第一个音符的 Volume 变化。

```sh
python examples/sdk/check-sdk-adoption.py OUTPUT \
  --vst3-address-evidence ADDRESS_CAPTURES --vst3-native-evidence NATIVE_CAPTURE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

验收交换前，将已保存工程的观测记录和每个实例的一份 VST3 记录交给检查器。参考测试核对准确的帧位置、通道、音高、持续时长，以及首个音符的可选力度或 Volume 事件。VST3 Volume 通过总线和音符 ID 确定，Poly Pressure 还会核对通道与音高。即使播放与导出事件一致，与保存工程的比对仍可能失败。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --vst3-trace track-1 TRACE.json --vst3-expression 3600 pressure 0.25196850393700787
```

在实测 VST3 路径的四组配置中，保存于第 0 帧的首个 Note On 都在第 1 帧到达。分实例配置的持续区间和 PCM 通过波形比对，逐帧事件检查另行检测到起点偏移。单实例配置还报告了各自的停止位置、通道或表情目标差异。

<a id="save-a-score-derived-tuning-schedule"></a>
#### 保存从乐谱生成的 Tuning 时间表

使用同一次构建生成的 portable_dsp_vst3_score_tuning_fixture.clap。准备命令通过 SDK 读取选定的 Core 片段，依据速度映射将源 Tick 转换为帧，并按明确的接收端范围把指向音符的 14 位 Pitch Bend 转换为 VST3 Tuning。状态保存参考装置内的音符 ID、事件帧和归一化数值。适配器在播放开始时应用已验证的状态。播放期间收到的更改将在下次从第 0 帧播放时生效。

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf SCORE_STATE.bin --bend-range 6
python examples/sdk/replay-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf CAPTURE --bend-range 6
```

准备宿主工程时，将生成的字节用作适配器的 CLAP 状态。宿主保存后以及新进程重新打开工程后，分别提取适配器状态。每个阶段保留状态、VST3 事件记录以及 10000 帧立体声 Float32 PCM。验证器根据乐谱检查状态字节和事件顺序，将 PCM 与独立声部的和进行比较，并要求重新打开后的 PCM 字节完全一致。

```text
CAPTURE/
  first/state.bin
  first/trace/notes-0.json
  first/audio.f32le
  reopen/state.bin
  reopen/trace/notes-0.json
  reopen/audio.f32le
```

此参考装置在 48 kHz 的线性源 Tick 时钟上支持最多八个确定性有音高音符和 128 个事件。它拒绝通道级 Pitch Bend、不支持的控制以及超出音符按住区间的弯音。示例从 120 BPM 变为 150 BPM，并在第 4520 帧恢复初始音高。Windows DAW 通过工程状态恢复适配器。该私有状态格式仅属于参考适配器，独立于 OSTF 架构和通用预设格式。

比较两个宿主时，在配对目录中保留同一乐谱和接收端音程范围。将各宿主初次保存和重开后的原生工程文件与提取的状态一起保留。使用与固定 Tuning 适配器采集相同的 origin.json 字段记录宿主和参考装置的标识。将乐谱选择和接收端音程范围写入 capture.json。验收矩阵保存这些输入，在比较宿主间 PCM 之前重新检查两份状态与乐谱的一致性。

```text
PAIR/
  score.ostf
  capture.json        {"trackId":"lead","clipId":"stacked","bendRangeSemitones":6}
  primary/ and peer/
    origin.json
    first/project.bin, first/state.bin, first/trace/notes-0.json, first/audio.f32le
    reopen/project.bin, reopen/state.bin, reopen/trace/notes-0.json, reopen/audio.f32le
```

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

两次 Windows 采集均表明，同一宿主重开后恢复了相同状态，10000 帧立体声 PCM 字节一致。实时传输采样与离线导出的最大差不超过 1.51e-16。首个宿主的原生 CLAP 状态接口拒绝了格式错误的状态，并保留之前的状态和 PCM。本次比较覆盖同一乐谱驱动适配器及两条宿主持久化路径。矩阵将原生工程文件作为不透明的数据保存。

<a id="compare-direct-clap-tuning-with-the-saved-vst3-captures"></a>
#### 将原生 CLAP Tuning 与已保存的 VST3 采集比较

原生 CLAP 参考宿主读取同一份演奏数据，并按音符 ID 发送 CLAP Note On、Note Off 和 Tuning。它核对 257 和 509 帧交替处理与 113 帧固定处理产生的 Float32 PCM 字节是否一致，也验证两个定址的 NOTE_END 通知及每个音符的 480 帧释放。该宿主直接处理 CLAP 音符表情，无需 VST3 模块。

```sh
python examples/sdk/check-clap-score-tuning.py PAIR --native CLAP_HOST NATIVE_NOTE_CLAP --export CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR --clap-score-tuning-evidence CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

比较器将 CLAP 输出与同一乐谱及两份已保存的 VST3 采集核对。Windows 测试中，CLAP 输出与离线导出的字节完全一致，与另一宿主的播放采集最大相差约 1.5e-16。参考宿主拒绝了截断的演奏数据。该实验验证同一乐谱中的音符表情和参考乐器；在独立 DAW 内编辑并保存 CLAP Tuning 仍需单独验证。

<a id="reopen-a-host-authored-midi-clip-and-check-clap-channel-bend"></a>
#### 重新打开 DAW 创建的 MIDI 片段并验证 CLAP 通道弯音

使用隔离安装的 REAPER，并启用带事件跟踪的 `portable_dsp_sine_poly_clap` 模块。请将 [JSFX 采集模块](../../../../examples/sdk/tools-editing/ostf_clap_channel_bend_tap.jsfx) 放到该安装的 Effects 文件夹中。将 WASAPI 设为 48 kHz 和 1024 帧处理块。启动 [ReaScript 测试脚本](../../../../examples/sdk/tools-editing/capture_clap_channel_bend.lua) ，在 120 BPM、每个四分音符 960 个 MIDI Tick 的空白项目中运行。 `OSTF_REAPER_WORK` 指向新建的工作目录。将 `OSTF_CLAP_CAPTURE` 设为其 `first` 目录，并将 `OSTF_CLAP_NOTE_TRACE_DIR` 到 `first/trace`。启动前创建这两个目录。请启动新的实例并运行脚本以重新打开项目，设置 `OSTF_CLAP_REOPEN=1` 以及对应的输出目录 `reopen` 和 `reopen/trace` 。脚本将在采集结束后关闭各测试实例。

```sh
python examples/sdk/tools-editing/check_clap_channel_bend.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-channel-bend-evidence CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

矩阵仅使用保留的文件重新验证保存位置的读出结果、CLAP 跟踪记录和 PCM。宿主及驱动程序单独记录，和其他检查使用的 SDK 版本区分。已保存的项目以带哈希的制品保留，离线验证器读取 DAW 导出的保存位置。

在 REAPER 7.86 x64 中，两条重叠的 A4 音符与三个弯音事件都在保存的 MIDI 位置送达 CLAP 输入。宿主将请求的第 4680 帧和第 4520 帧量化，首个音符结束和弯音复位分别保存为第 4675 帧和第 4500 帧。接收器对 MIDI 通道 3 应用了固定的 ±2 半音范围，通道 2 保持原音高。重新打开项目后，在设备输出之前采集的 10000 帧立体声 Float32 音频逐字节一致。相对于双声部数学参考值的最大误差为 1.31e-8，容差为 2e-7。本测试覆盖 MIDI 1.0 通道弯音。CLAP 原生 Tuning、MIDI 2.0 运行时及 MPE 分区协商需单独验证。

<a id="check-for-pitch-expression-loss-between-saving-and-playback"></a>
#### 检查保存到回放之间的音高表情丢失

将相同的两个 A4 音符和三个弯音点写入一个 MIDI 文件。将其导入第二个 DAW，依次分配启用事件跟踪的参考乐器，保存项目并在新实例中再次导出。复验会将两个保存的项目与输入对照，并分别比较各接收器首次与重新打开后的跟踪记录和 PCM。

```sh
python examples/sdk/check-clap-bend-delivery-contrast.py --write-midi bend.mid
python examples/sdk/check-clap-bend-delivery-contrast.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-bend-delivery-contrast CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

矩阵保留原始 MIDI、两个保存项目和两个重新打开后的项目、四份 CLAP 跟踪记录及四份 WAV 导出。能力记录分别标明数据保留、定向回放丢失和未观测到原生 Tuning。检查通过表示保留的证据可以复现所报告的结果。

在 Windows x64 上使用 Transit 0.7.6，保存的 MIDI 位置、通道和弯音值均得到保留。监测的插件路径将两条通道合并为通道 1，并改变 Note Off 序列。MIDI 接收器收到三个通道弯音事件，CLAP 原生接收器收到配对的音符 ID，但没有收到 Tuning。重新打开项目后，两种接收器各自的 PCM 均逐字节一致。可分别验证项目数据的保留、表情的传递和音符的实际持续时间。

<a id="verify-addressed-tuning-against-the-clap-transport"></a>
#### 按 CLAP 的播放位置验证定向 Tuning

试听包含两个音符的乐谱时使用启用事件跟踪的原生音符接收器。提供原始 CLAP 跟踪、立体声 Float32 PCM 和采集开始时的激活帧。验证器核对工程帧位置和回调内偏移，在 Note On 时绑定宿主的音符 ID，并检查半音单位的 Tuning 和两个音符各自的持续区间。提供重新打开项目后的采集记录时，两次采集必须通过同样的事件及 PCM 检查。重新打开后宿主可以重新分配音符 ID。

```sh
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf TRACE.json AUDIO.f32le --bend-range 6 --trace-origin FRAME
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf FIRST.json FIRST.f32le --bend-range 6 --trace-origin FIRST_FRAME --reopen REOPEN.json REOPEN.f32le --reopen-origin REOPEN_FRAME
```

独立参考宿主提供正向跟踪记录，可用于检查测量配置。要验证 DAW 自身的音符表情编辑功能，需在该 DAW 编辑、保存并重新打开其项目后采集记录。

准备并验证有限重复素材时，请指定演奏计划 ID。参考实现按解析后的 Visit 顺序计算各源区间内记谱速度所对应的时间，最后将累积时间舍入为音频帧。每次演奏同一记谱音符都会分配独立的原生 ID。示例支持各含一个显式源区间的固定 Visit，并拒绝被截断的音符。

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning-repeat.ostf SCHEDULE.bin --bend-range 6 --performance-plan repeat
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-score-tuning SCHEDULE.bin > OUTPUT.json
python -c "import json,struct; pcm=json.load(open('OUTPUT.json', encoding='utf-8-sig'))['pcm']; open('AUDIO.f32le','xb').write(struct.pack('<%sf' % len(pcm), *pcm))"
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning-repeat.ostf TRACE.json AUDIO.f32le --bend-range 6 --performance-plan repeat
```

第二次 Visit 从第 6600 帧开始。Tuning 在第 10200、10800 和 11120 帧送达新出现的音符。参考宿主比较两种处理块划分，并测量全部四个音符的释放结束。若跟踪记录指向第一次 Visit 的旧音符 ID，验证将拒绝，并在诊断中标明第二次 Visit 和演奏 Tick。

同一有限 Visit 的调度可在两个 DAW 中保存为参考适配器状态。请在成对采集的设置中加入 `"performancePlanId": "repeat"` 。离线复验会核对每个项目重新打开前后的调度状态、VST3 事件及 PCM。再以保存的两组证据为对照，验证直接 CLAP 路径的 PCM 和四个 NOTE_END 事件。

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-clap-score-tuning.py PAIR --verify CLAP_CAPTURE
```

验收 ZIP 可收录两个宿主的采集记录、与直接 CLAP 的比较、复验脚本及已发布的 Python wheel。打包程序先按发布凭据核对 wheel，再离线复验，最后写入压缩包。随附的 README 给出在干净 Python 环境中运行的命令。

```sh
python tools/package_tuning_acceptance.py PAIR CLAP_CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Tuning-Acceptance.zip
```

<a id="measure-heap-and-io-in-the-vst3-reference-callback"></a>
### 测量 VST3 参考回调中的堆操作和 I/O

使用 Portable DSP Debug 安装启用处理测试，并以同一个共享 MSVC Debug CRT 构建 VST3 模块和参考宿主。测试要求能够观测模块内存分配、释放和一次同步校准读取。测试通过重复的重叠音符序列核对 PCM，仅测量 VST3 处理调用。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-debug -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON
cmake --build build-vst3-debug --config Debug
ctest --test-dir build-vst3-debug -C Debug --output-on-failure
```

Windows x64 参考宿主测量了 1,586 次调用，共享 CRT 分配、释放及进程 I/O 均为零。离线模式使用 48 kHz 和 257 帧块，实时模式使用 44.1 kHz 和 509 帧块。对照检测到 5 次分配、5 次释放以及 1 次同步读取。观测范围是参考宿主和共享 CRT。设备调度、内核等待和其他分配器需要单独验证。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json
```

```json
{
  "format": "OSTF-DAWSavedStackedNotes-1",
  "hostBuild": "Receiver version, OS and architecture",
  "projectIdentity": {"sha256": "PROJECT_SHA256", "byteLength": 10000},
  "sampleRateHz": 48000,
  "exports": {
    "stacked": {"sha256": "STACKED_SHA256", "byteLength": 192116},
    "reopened": {"sha256": "REOPENED_SHA256", "byteLength": 192116}
  },
  "notes": [
    {"pitch": 69, "channel": 0, "startFrame": 0, "endFrame": 4800, "instanceId": "voice", "noteId": "a"},
    {"pitch": 69, "channel": 1, "startFrame": 2400, "endFrame": 7200, "instanceId": "voice", "noteId": "b"}
  ]
}
```

Windows x64 接收宿主在第一个音符结束时停止了两个声部，分配不同 MIDI 通道时也一样。重开项目和 WASAPI 进程采集都准确重现了提前消音。分实例对照通过，最大绝对误差为 7.46 × 10⁻⁹，重开后样本完全一致。保存增益为 0.5 的原生预设，将增益改为 0.75 后恢复预设。恢复的状态字节和重新打开后的波形与保存时一致。单实例的音符标识仍需独立宿主验证。

仅向第一个音符发送原生 CLAP Volume 事件，位置为第 3600 帧，线性比例为 32 除以 127。正弦波预览音源会立即应用变化，并在释音期间保持该比例。保存项目前和重新打开后分别导出带表情的音频。检查工具以两个独奏波形为基准，从指定帧开始仅缩放第一个音符。工具能检测事件丢失、同时改变两个声部或改变了错误的音符。各应用可自行决定如何把乐谱压力值转换为特定乐器的增益。

```sh
python examples/sdk/tools-editing/render_stacked_note_reference.py DSP_LIBRARY REFERENCE
python examples/sdk/tools-editing/check_stacked_note_daw.py REFERENCE/first.wav REFERENCE/second.wav REFERENCE/stacked.wav REFERENCE/stacked-block509.wav --first-off 4800 --second-off 7200 --release 480 --expression-wavs REFERENCE/expressed.wav REFERENCE/expressed-block509.wav --expression-frame 3600 --expression-ratio 0.25196850393700787
```

参考生成器通过现有 C ABI 分别以 257 帧和 509 帧为块运行。在 Windows 上，两份表情 WAV 的样本完全一致，与预期增益的最大误差为 7.46 × 10⁻⁹。这些文件用于离线比较，DAW 保存和重开需单独验证。 [WAV 参考生成器](../../../../examples/sdk/tools-editing/render_stacked_note_reference.py)

<a id="replay-auv3-gain-automation-at-a-tempo-boundary"></a>
### 复核跨速度边界的 AUv3 增益自动化

AUv3 离线参考试验保存 OSTFP、探针身份以及两个新进程在48 kHz 下生成的单声道 Float32 PCM。重开时从 Score 和 Production 自动化轨道重新读取增益点。两个512帧处理块分别覆盖第256、511、512和768帧的增益变化。检验两路输出及每个块后的增益回读。对照将旧增益多保留一个样本，必须在第512帧失败。测试使用 AUv3 增益参考模块。

```sh
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE --capture --probe AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE
```

原生录制需要 macOS。最后一条命令可在装有 SDK 的其他系统上离线复核保存的证据。若还要核验探针身份，可用探针选项传入编译后的文件。

<a id="check-an-independent-hosts-sidechain-export"></a>
### 检查独立宿主导出的侧链音频

示例将立体声主信号和单声道检测信号导出为 Float32 WAV。源 OSTFP 标识处理图及其单位增益复制矩阵，该矩阵将检测信号送到压缩器联动的两个声道。从第 0 帧导入两个 WAV，保留全部样本值（包括超过 1 的检测峰值），并沿用保存的图设置。导出恰好 257 帧立体声，然后保存并重新打开宿主工程，再导出一次。保持路由和压缩器启用，将检测信号静音并第三次导出。使用 Float32 或紧凑型 PCM24。

```sh
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave prepare
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave compare ACTIVE.wav REOPENED.wav SILENT_DETECTOR.wav HOST_PROJECT "Host version, OS and architecture"
```

检查器按绑定的处理图重新生成基准素材，并核对精确的采样率和帧数。它报告每个导出的最大样本误差以及首个超过 2⁻²² 的差异，并记录所提交工程的哈希值。宿主身份与采集条件由操作者声明。这是使用现有 SDK 和 C ABI 接口的离线 PCM 验收示例。

无效采集或 PCM 不一致时会返回诊断代码、采集角色、JSON Pointer 和原因。某次采集出现问题时，其他采集的对比结果仍可查看。

<a id="native-processor-acceptance"></a>
### 原生处理器验收

用以下选项构建共享库 `PORTABLE_DSP_BUILD_C_API=ON` 并将库文件路径传给脚本。准备数据流前，脚本检查 ABI 1 以及增益、延迟和双二阶滤波能力。它复用既有 C 函数和 Python 示例，因此也能检查声明相同能力的较早 ABI 1 二进制文件。 [原生重放脚本](../../../../sdk/portable-dsp/examples/c-api/check_adoption_native.py)

```sh
python sdk/portable-dsp/examples/c-api/check_adoption_native.py PATH_TO_SHARED_LIBRARY examples/sdk/adoption-vectors.json
```

脚本在 44.1 和 48 kHz 下逐字节比较整块、不等长分块和单帧分块的 Float32 输出。测试素材标出原生增益反相产生的两个负零。脚本重置后重复处理，并检查拒绝过长块后调用方缓冲区和后续输出保持原样。延迟使用固定帧数，双二阶滤波器使用固定系数。报告记录库摘要和运行环境。这项试验覆盖原生处理器的 PCM 输出。上方的图运行脚本检查 OSTFP 和延迟元数据。

单独的 WASAPI 重放从 QPC 记录推算两类时间预算。DSP 耗时与按客户端采样率计算的提交帧时长比较。队列余量估计从排队帧时长中减去从开始查询填充量到提交缓冲区的时间。报告分别列出空队列，以及 DSP 未超时但队列告警的块。生成的 PCM 在提交前校验，提交时标记为静音。设备欠载与可听信号的连续性需另行验证。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL OBSERVATION_JSON
```

要比较同次运行的时序和 PCM 连续性，请采集 48 kHz 立体声标记，并使用采集的 Float32 文件复核报告。在另一目录中运行提交停顿对照。基准试验检查全部 96,000 个标记帧及两侧保护区。对照试验检查人为停顿是否在受影响的块附近造成样本差异，并记录差异发生前后的硬件时钟样本。进程回环测量探针在 Windows 中的混音。物理输出需单独采集。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL MARKER_DIR --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONTROL_DIR --sample-rate 48000 --observe-device-clock --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL MARKER_DIR/report.json --marker-pcm MARKER_DIR/capture.f32le
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL CONTROL_DIR/report.json --marker-pcm CONTROL_DIR/capture.f32le
```

可选验收压缩包包含两份采集记录、用于测量的 Windows 探针和 DLL，以及 Python 复核命令。复核会读取二进制文件以验证哈希，也可在其他操作系统上运行，无需打开音频设备。如果基准试验和对照的顺序颠倒，打包程序会拒绝操作。

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR MARKER_DIR CONTROL_DIR
```

对于单声道侧链压缩器，两次标记试验都选择相同的测试图。主输入是一系列立体声脉冲。检测输入以 127 帧为周期，在每周期的第 37 至 90 帧将脉冲振幅减半。Python 参考程序会检查每个脉冲的位置和振幅，包括应保持原振幅的脉冲。将两个侧链采集目录传给上面的计时和打包命令。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_CONTROL_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock --stall-control
```

如果共享模式的采样率转换改变了采集样本，精确比较会保留观测记录、采样数据以及第一处差异，作为拒绝证据。复核时根据原始采集核对所报告的差异。通过可选的不匹配参数，可以将这份证据与同一测试图的已验证基准和停顿对照一起打包。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONVERTED_DIR --verify-mismatch
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR SIDECHAIN_DIR SIDECHAIN_CONTROL_DIR --wasapi-mismatch-evidence CONVERTED_DIR
```

Windows 上已安装的 C ABI 探针还用独立计算的立体声 PCM 参考验证了增益、双二阶滤波器和延迟串联的 16 次回调。在 48 与 96 kHz 下，两种分块方式都跨越增益斜坡并保留滤波尾音。经校准的共享 Debug CRT 未记录分配或释放，回调期间的进程 I/O 计数也没有增加。计数覆盖独立测试进程，其他分配器、线程等待和 DAW 调度需另行测量。

Windows 的独立等待链探针在同一已安装 C ABI 处理链每轮连续处理 32,768 个块时对调用线程采样。五轮校准都检测到了已知互斥锁及其所有者。115 个处理期间的采样点没有报告等待或未知状态，每轮最终 PCM 均符合预期。后台观察器只采样 Windows 支持的等待链。结果覆盖观测时刻，设备截止时间、短暂等待和不受支持的等待需另行验证。

验收 ZIP 可以用观测输出行重放本次 Windows 采集。打包前根据测量哈希核对原始 CTest 日志、插入等待的对照与 DLL。归档保存去除机器路径的观测行和 DLL 标识。重放无需启动 Windows 观察器，即可重建计数、校准和拒绝结果。

```sh
python examples/sdk/check_portable_dsp_wait_chain.py stage STAGED MEASUREMENT_JSON REPEAT_LOG CONTROL_LOG PORTABLE_DSP_C_DLL
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --dsp-wait-chain-evidence STAGED
```

添加 `--sidechain` 以要求压缩器支持交错数据的侧链输入。阈值为 0 dB、比率为 2 时，振幅为 4 的单声道检测信号会将立体声主信号减半。脚本比较两种分块方式，并在有效渲染前检查检测信号和主信号共用缓冲区时会被拒绝。 [压缩器的端口与参数约定](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

构建时启用 `PORTABLE_DSP_BUILD_TESTS=ON` 即可运行预分配处理器的独立堆内存测试。分配计数覆盖 C++ 进程内的测试负载。实时适用性还需要在宿主中观察回调耗时、I/O 和连续播放。

```sh
ctest --test-dir BUILD_DIRECTORY -C Release -R "^portable_dsp_prepared_heap$" --output-on-failure
```

用 CLAP 参考适配器保存 OSTFP，再在单独的进程中重新打开。回执检查恢复的设置、路由和 PCM。回调基准测试会记录超出块周期的调用。单独报告该计数与 PCM 一致性，并记录采样率、块大小及宿主构建版本。 [CLAP 保存、重开及计时流程](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

Windows x64 的 CLAP 参考宿主在 48 kHz 下，对每条路径和每种区块大小测量了 20,000 次回调，并确认 Float32 输出与直接 DSP 完全一致。64 帧区块下，CLAP 有 4 次、直接 DSP 有 6 次超过区块周期。1024 帧区块在本次观察中均未超时。基准在调用线程运行，未使用音频设备。

<a id="observe-a-windows-audio-endpoint"></a>
### 在 Windows 音频端点上观测处理

使用 MSVC 和 Windows SDK，针对已安装的 Portable DSP C ABI 构建可选的 WASAPI 示例。探针在启动流前准备增益、两抽头平均滤波器和三帧延迟。每个端点缓冲区的样本先经校验，再带静音标志提交，因此不会播放可听测试音。

CLAP 示例通过双声道 Float32 端口运行同一固定图。每个声道依次应用 0.5 增益、两抽头平均和三帧延迟。0.5 的脉冲在第 3 帧和第 4 帧分别输出 0.125。效果声明四帧尾音，三帧时移属于信号的一部分。重置会清除滤波器和延迟的历史状态。激活时预分配最多 65,536 帧的工作缓冲区。示例没有可调参数，也不依赖项目格式。

按以下步骤 [配置 CLAP 示例构建](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)并构建、测试该图。参考宿主在 44.1 和 48 kHz 下分别以完整分块和分段原地处理验证同一脉冲。如果配置了独立验证器，CTest 也会一并运行。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_basic_graph_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_basic_graph --output-on-failure
```

在接收 DAW 的立体声音轨上插入模块，以同一采样率和时间位置比较应用效果前后的脉冲。捕获接收 DAW 的音频进程输出以核对播放 PCM。另行记录回调耗时、内存分配和阻塞 I/O。 [CLAP 图源代码](../../../../sdk/portable-dsp/examples/clap/basic_graph_plugin.cpp)

用禁止回调活动的策略检查新的一对宿主时，拒绝信息会包含第一个观测窗口的位置及其计数器记录。进程范围的 I/O 计数器可以确定发生时间，但无法确定活动来源线程。

<a id="measure-the-clap-callback-on-a-windows-endpoint"></a>
### 在 Windows 输出端点测量 CLAP 回调

启用 WASAPI 示例的构建选项，并在两个构建中使用相同的 CLAP 头文件。参考宿主打开立体声端点，在核对算出的 PCM 时提交静音。计时覆盖 CLAP 处理调用，填充缓冲区、复制输出和 WASAPI 提交属于各自的测量范围。

```sh
cmake -S sdk/portable-dsp/examples/c-api -B WASAPI_BUILD -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON -DPORTABLE_DSP_WASAPI_CLAP=ON -DCLAP_INCLUDE_DIR=CLAP_HEADERS
cmake --build WASAPI_BUILD --config Release --target portable_dsp_c_wasapi
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --fixture clap-gain-filter-delay --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --verify
```

如需观察堆操作，使用共享的 MSVC 调试 CRT 构建 DSP 库、CLAP 模块和 WASAPI 探针。对照在激活和停用模块时观察内存分配和释放。I/O 对照在启动音频流前从模块读取一个字节。Windows 进程 I/O 计数器测量回调时段内的活动。线程等待归因需要单独的跟踪记录。

<a id="measure-the-clap-sidechain-with-the-same-endpoint-probe"></a>
#### 使用同一端点探针测量 CLAP 侧链

加载侧链预览，使用一个立体声主输入端口和一个独立的单声道检测端口。宿主向检测端口发送突发信号与静音，并检查输入保持原样。它测量 CLAP 调用，然后将立体声样本与采用相同阈值、比率和释放时间的已安装 C ABI 压缩器进行比较。记录包含探针、CLAP 模块及 C ABI 参考库的哈希。

```sh
WASAPI_EXE --clap-sidechain SIDECHAIN_CLAP --self-test
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --fixture clap-mono-sidechain-compressor --reference-library DSP_DLL --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --reference-library DSP_DLL --verify
```

```sh
cmake -S sdk/portable-dsp/examples/c-api -B wasapi-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON
cmake --build wasapi-build --config Release --target portable_dsp_c_wasapi
ctest --test-dir wasapi-build -C Release -R portable_dsp_c_wasapi_samples --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --blocks 3000
```

侧链模式运行联动压缩器。独立单声道检测信号按 127 帧重复，第 37 到 90 帧为高电平。阈值为 0 dBFS，压缩比为 2:1，起音和释放即时生效。高电平区间将所有主输入通道的振幅减半。每次静音提交前，探针检查输出及只读检测信号。用下列模式运行两项无需设备的采样测试。

```sh
ctest --test-dir wasapi-build -C Release -R 'portable_dsp_c_wasapi_.*samples' --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --sidechain --blocks 3000
```

JSON 报告记录端点采样率、缓冲区大小及系统报告的时序、音频时钟进度、提交帧数、渲染事件最大间隔和处理时间。填充帧为零是队列观测值。处理计时包含样本准备和 DSP 调用。分享证据时可单独记录设备和驱动。无端点也可运行样本检查。缺少端点或混合格式不受支持时，报告标记为未执行。

[WASAPI 探针源码](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp)

<a id="bind-clap-endpoint-observations-to-a-saved-graph"></a>
#### 将 CLAP 端点观测绑定到已保存的图

提供端点观测使用的探针、CLAP 模块和 C ABI 参考库。预检核对三个二进制文件的标识，以及处理类型、客户端采样率和通道数。通过的观测仅适用于参考端点，独立宿主的验证仍需进行。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id GRAPH_ID --processor mono-sidechain-compressor --library DSP_DLL --client-rate 48000 --endpoint-probe PROBE --endpoint-report CLAP_REPORT.json --endpoint-clap-module SIDECHAIN_CLAP --require-rate-preserving-endpoint --require-reference-callback
```

<a id="verify-the-loaded-wasapi-library-and-endpoint-observation"></a>
### 验证 WASAPI 已加载库与终端观测

Windows 参考探针在打开音频终端之前，检查进程实际加载的 DLL 路径、ABI 和测试所需能力。封装脚本记录主机和 DLL 的标识，并报告 DSP 处理是否超过相应块的音频时长。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --fixture mono-sidechain-compressor
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --verify
```

核验会重新计算二进制摘要，并重新评估保留的时序字段。探针核对提交前的 PCM，并向终端提交静音。实时合规仍需检查内存分配、阻塞 I/O 和独立宿主。

使用可选堆观测时，DLL 和 WASAPI 示例均须使用 MSVC 动态调试 CRT 构建。探针先通过创建和销毁延迟处理器确认可以观测 DLL 的内存分配和释放，然后统计渲染线程执行 DSP 时的分配、重新分配和释放。计数范围限于此调试 CRT 路径。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_DLL heap-observation.json --fixture mono-sidechain-compressor --observe-heap
```

<a id="measure-render-submission-separately-from-dsp"></a>
#### 分别测量渲染提交和 DSP 耗时

启用 QPC 跟踪后，探测器记录每个块的渲染唤醒、查询队列开始、提交完成及排队帧数。检查器计算从唤醒到提交的第 99 百分位和最大值，并分别统计空队列及提交时间超出非空队列预计剩余时长的次数。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --sample-rate 48000 --blocks 6000 --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --verify
```

队列估算包含主机工作，例如样本核验及提交到 WASAPI。更短的 DSP 时间窗口仍可用于分析处理器。该估算无法确定设备欠载，也不能证明实时保证。 [WASAPI 队列语义](https://learn.microsoft.com/en-us/windows/win32/coreaudio/rendering-a-stream)

<a id="match-render-warnings-to-windows-audio-engine-events"></a>
#### 将渲染警告与 Windows 音频引擎事件关联

在同一次静音输出测试中记录 Microsoft-Windows-Audio 提供程序。请使用新的跟踪会话和文件，并在有权启动跟踪的终端中运行。

```powershell
$session = 'OSTF-WasapiAudioCheck'
logman create trace $session -p Microsoft-Windows-Audio 0x0600000000000000 0x5 -ct perf -o engine.etl -ets
if ($LASTEXITCODE -ne 0) { throw 'Trace did not start' }
try {
  python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --blocks 1800 --trace-windows
  if ($LASTEXITCODE -ne 0) { throw 'Endpoint check failed' }
} finally {
  logman stop $session -ets
}
tracerpt engine.etl -o engine.xml -of XML -rts
tracerpt engine.etl -summary engine-summary.txt
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL submission.json engine.xml engine-summary.txt correlation.json
```

检查器通过客户端处理通知，将探测进程与一个音频引擎对象关联。核对原始 QPC 时钟、报告的丢失情况和两份 tracerpt 导出中的指定事件计数。同一对象的故障和丢弃事件会与提交区间匹配。队列可能发出警告而没有对应事件。报告将可听连续性标为未验证。 [tracerpt 选项](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracerpt)

<a id="compare-the-process-loopback-waveform"></a>
#### 比较进程回环波形

此可选 Windows 试验通过增益、滤波和延迟发送两秒低电平标记。Windows 进程回环仅采集探测进程的音频。请使用 48 kHz 立体声共享输出。逐样本比较两个通道，包括标记前后的短暂静音。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture --verify
```

报告保留采集帧数、不连续和时间戳标记、提交时序以及二进制哈希。标记试验观测的是所采集的进程混音。物理输出和生产 DAW 的回调行为需要另行测量。常规探测器仍提交静音。 [Windows 应用程序回环捕获](https://learn.microsoft.com/en-us/samples/microsoft/windows-classic-samples/applicationloopbackaudio-sample/)

<a id="compare-an-intentional-buffer-stall-with-captured-samples"></a>
#### 用采集样本核对人为缓冲区提交延迟

要验证检测器，请使用 `--stall-control` 在新目录中运行标记检查。第 80 块暂停提交一次，期间持续读取回环缓冲区。要求队列为空且首个 PCM 差异接近计划块边界；更早出现差异的运行会被拒绝。这是人为注入的测试故障。

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --verify
```

要比较同一次运行，请按前述流程在标记测试期间记录 Windows 音频跟踪，并将保存的报告与 Float32 文件交给引擎检查器。检查包含与测试进程关联的渲染和采集对象，分别报告选定引擎事件和 PCM 比较。

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL stall-capture/report.json engine.xml engine-summary.txt correlation.json --marker-pcm stall-capture/capture.f32le
```

<a id="observe-hardware-position-and-loopback-pcm-in-one-run"></a>
#### 在同一次运行中观测硬件位置和回环 PCM

可选的硬件位置观测在每个提交窗口记录一次 WASAPI 设备时钟查询结果。查询先于读取缓冲区填充量，并位于 DSP 调用的测量区间之外。结果记录硬件帧、以 100 ns 为单位的 QPC 时间戳和调用状态。验证器检查顺序，并将时间戳与同一 QPC 时钟下的提交窗口比较。查询失败会计数，并从位置序列中排除。报告分别呈现硬件位置、队列时序和进程回环 PCM。 [Microsoft 设备位置参考](https://learn.microsoft.com/en-us/windows/win32/api/audioclient/nf-audioclient-iaudioclock2-getdeviceposition)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --trace-windows --observe-device-clock --sample-rate 48000
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --verify
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-clock --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stalled-clock --observe-device-clock --stall-control
```

在 Windows x64 的 48 kHz 测试中，常规标记信号记录了 250 次有效的硬件位置读数。进程回环的 96,000 帧 PCM 和前后静音完全匹配。故意暂停提交的对照也有 250 次有效读数，硬件位置在暂停期间仍推进。尽管没有报告数据包不连续或时间戳错误，进程回环 PCM 从标记信号第 33,123 帧开始出现差异。硬件位置描述设备时钟。物理输出的采样值需要另行测量。

启用同一选项后，探针也会记录每个回环数据包的复制帧位置、长度、标志和 QPC 时间戳。检查器按包内帧偏移估算首个标记脉冲的 QPC 时间，在暂停对照中则估算首个不同 PCM 采样值的时间。报告列出时间前后最近的硬件位置观测值，缺少任一侧观测时显示空值。硬件位置用于确定估计时间的范围。PCM 采样仍在进程回环处测量。

在 48 kHz 的暂停提交对照中，首个不同采样值的估计 QPC 时间落在已记录的暂停区间内。其前后最近的硬件读数分别是设备第 37,920 帧和第 41,760 帧。包含该采样值的数据包没有不连续标志或时间戳错误。复核保存的报告得到相同结果，包含缺口或缺少数据包记录的材料被拒绝。

<a id="repeat-the-endpoint-check-at-different-client-sample-rates"></a>
#### 在不同客户端采样率下重复共享端点检查

参考宿主接受 44100、48000 和 96000 Hz 的客户端采样率，记录客户端和引擎混音采样率以及观测到的最小和最大 DSP 块。当两者采样率不同时，WASAPI 会把客户端音频流转换为共享格式。检查程序在转换前比对准备好的 PCM，并将每次 DSP 调用的耗时与实际客户端块的音频时长进行比较。 [WASAPI 流标志](https://learn.microsoft.com/en-us/windows/win32/coreaudio/audclnt-streamflags-xxx-constants)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL client-44100.json --sample-rate 44100
```

<a id="observe-io-in-the-dsp-processing-window"></a>
#### 观测 DSP 处理区间的 I/O

可选 I/O 检查在每段 DSP 处理前后采样 Windows 进程计数器。启动终端前同步读取已加载 DLL，以确认计数器能捕获读取。报告分别记录读取、写入和其他操作。Windows 按整个进程统计，非零增量无法确定调用线程，也无法区分同步与异步 I/O。 [Windows 进程 I/O 计数器](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-io_counters)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL io-observation.json --fixture mono-sidechain-compressor --observe-io
```

<a id="match-dsp-windows-to-an-external-windows-trace"></a>
#### 将 DSP 处理区间与 Windows 外部跟踪记录进行比对

同时启用两个观测选项，可记录渲染线程的 QPC 区间，以及音频流启动前的一次已知等待和同步文件读取。独立收集器须将记录统一到同一 QPC 时钟，并提供采集边界、丢失事件数和各线程的事件区间。检查器核对可执行文件和 DLL，要求两个阳性对照均出现，并统计与 DSP 半开区间重叠的事件。零计数只描述所提供的跟踪记录。ETW 的采集和解码需另行完成。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_trace.py PROBE DLL observation.json trace.json
```

```text
format = "OSTF-Windows-QPC-Spans-1"
clock = "windows-qpc"
frequencyHz, startQpc, endQpc, lostEvents
events[] = {kind: "wait" | "file-io", processId, threadId, startQpc, endQpc}
```

使用实时跟踪记录前，请运行以下无需设备的验收试验。试验覆盖等待和文件 I/O 的匹配、仅与边界相接、其他线程、缺失对照、事件丢失和二进制文件变更。检查器将因时钟分辨率不足而无法解析的 DSP 区间计入 `unresolvedDspWindows` ，并拒绝没有可测区间的采集记录。

```sh
python -B sdk/portable-dsp/examples/c-api/test_wasapi_trace.py
```

<a id="retain-independent-clap-validation-with-sidechain-replay"></a>
### 保留独立 CLAP 验证与侧链复现结果

使用固定版本的 clap-validator，为 OSTFP 侧链复现所用的同一模块采集生命周期证据。检查描述符、不同区块大小和采样率的音频处理、重置与重新激活、参数事件以及状态恢复。必选检查必须通过。凭证保存验证器与模块摘要、原始结果及可选检查跳过的原因。

```sh
python examples/sdk/tools-editing/verify_clap_sidechain_distribution.py CLAP_HOST SIDECHAIN_MODULE artifacts/sidechain-evidence --host-build HOST_BUILD --validator CLAP_VALIDATOR
python examples/sdk/tools-editing/clap_validator_evidence.py CLAP_VALIDATOR artifacts/sidechain-evidence/sidechain-replay/reference-binaries/module artifacts/sidechain-evidence/independent-clap-validator --verify
```

参考复现检查声明的检测器路由，并比较 OSTFP 保存和重新打开后的 PCM。独立验证器检查模块生命周期和原生状态。请将这些观察与产品 DAW 的采集和音频设备的时序测量分别记录。

在 x86-64 上，侧链适配器在 DSP 调用中将次正规操作数与下溢结果按零处理。测试在调用宿主禁用该归零模式时检查连续 16 个块，验证输出为零、主输入与检测输入的字节保持原样，并恢复宿主的浮点模式。如果块后段的检测输入包含非有限值，两个输出缓冲区都应保持原样，同时恢复宿主的模式。

独立验证器的测量区间还包括音频线程准备和输入缓冲区生成。计时结果仍是必需的检查项。出现警告或失败退出时，Windows CI 保留原始 JSON 与标准错误输出供诊断。必需检查通过后才生成通过凭据。 [验证器计时源码](https://github.com/free-audio/clap-validator/blob/152b982/src/tests/plugin_instance/processing.rs#L157-L206)

使用 x86-64 参考宿主只测量 CLAP 处理回调。宿主在计时前填充立体声主输入和单声道检测输入缓冲区，每行处理 20,000 个块，并在第二轮颠倒正规数与非正规数样本的次序。测试检查 PCM 及浮点模式的恢复。CSV 记录本次运行的用时和超过音频块周期的次数。

```sh
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 48000 256
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 44100 64
```

原生压缩器在同一块内对不超过现有计算下限的检测包络复用增益，曲线发生变化后重新计算。比较范围包括 PCM 和调用方的浮点模式。在一次 Windows x64 参考测量中，48 kHz、256 帧、次正规数输入的处理时间中位数从 13.9 微秒降至 6.2 微秒。该次测量仍有一些块超过处理周期。独立验证器仍是单独的必需检查。

Gain CLAP 示例在增益处理期间使用相同的浮点保护。宿主测试会验证正负次正规数输入，并确认处理成功与拒绝时都会恢复调用方的浮点标志。

复现已保存图时请使用同一 SDK 发行版的 Python 和 JavaScript 包。渲染音频的进程报告实际加载的 JavaScript 版本，复现工具先将其与 Python 导入的 SDK 版本比对，再接受音频结果。原生回放单独报告 C ABI 版本和库的哈希。

<a id="check-sidechain-wav-exports-from-another-host"></a>
### 检查其他宿主导出的侧链 WAV

从已验证的原生检测器复现结果准备立体声主输入和单声道检测输入 WAV。素材记录归档、设备状态、采样率、精确帧数和压缩器设置。Windows 分发验证分别保留该素材和参考宿主的 WAV。

在接收宿主中将两个 WAV 都放在第 0 帧。以单位增益将立体声主输入连到效果器主输入、单声道检测信号连到检测器输入。按素材的准确范围和采样率，仅导出处理后的立体声主输出，使用 Float32 或打包 PCM24 WAV。关闭时间拉伸、归一化和抖动。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py prepare NATIVE_DETECTOR_REPLAY artifacts/daw-wave
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave HOST_EXPORT.wav --host-name HOST --host-build BUILD
```

检查器将输入素材与原始原生复现核对，并按顺序比较立体声采样。报告最大绝对误差及首个不同帧和通道。采样率或帧数不同会被拒绝。检查范围是导出的 PCM。请保留宿主工程和路由记录以说明导出过程。

进行保存和重开验收时，先在检测路由开启时导出，保存并关闭 DAW 工程，然后重新打开并再次导出。仅禁用检测路由后做第三次导出。使用下列选项传入另外两个文件。前两份导出必须匹配处理后的参考音频，对照导出必须匹配同一测试素材的干声。报告分别标识每个 WAV 并记录其首个差异。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav
```

Windows 分发检查在 48 kHz 和 44.1 kHz 下均生成检测路由开启、重开和关闭时的参考 WAV。检查确认关闭检测路由仅改变保存的 OSTFP 中的路由标志及 Production 文档的摘要。

验证实时播放时，将接收进程捕获为与试验素材采样率一致的立体声 Float32 PCM。提供捕获记录和对应素材第 0 帧的捕获帧。检查器要求数据包连续，验证 PCM 字节数，并将指定区间与处理后的参考波形比较。请单独记录回调耗时和内存分配。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --playback-pcm LIVE.f32le --playback-receipt CAPTURE.json --playback-start-frame START
```

<a id="verify-the-saved-detector-route-and-imported-media"></a>
#### 核验保存的检测路径与导入素材

除三个导出和进程捕获外，还需提供从已保存宿主项目取得的路由声明。验证器核对源归档、设备、状态和路由标识，将宿主导入的立体声主信号与单声道检测信号和已核验的输入比较，并用哈希绑定项目、可执行文件和处理模块。检测源为主轨自身或选错轨道时拒绝该声明。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY DAW_FIXTURE ACTIVE.wav \
  --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav \
  --saved-project NATIVE_PROJECT --routing-record ROUTE.json --playback-pcm LIVE.f32le \
  --playback-receipt CAPTURE.json --playback-start-frame START \
  --bind-route IMPORTED_PROGRAM.wav IMPORTED_DETECTOR.wav HOST_EXE PROCESSOR_MODULE
```

标识对象使用 byteLength 和 sha256 记录字节长度和 SHA-256。已保存的插件状态使用相同的对象记录解码后的状态字节。

| Field | 记录者提供 |
| --- | --- |
| format | OSTF-Sidechain-DAW-Route-1 |
| source | 经过验证的 OSTFP 观测中的 archive 标识及 programChannelId、detectorChannelId、routeId、deviceId、portId、pluginId |
| savedProject, pluginState | 宿主保存项目和已绑定处理器状态的标识 |
| binaries, hostMedia | hostExecutable、processorModule 文件标识及 program 和 detector WAV 文件标识 |
| hostRoute | 用宿主标识字符串表示的 programTrackId、detectorTrackId、keyFromTrackId、keyToTrackId，以及 keyToPortId |
| hostRoute | enabled 为 true，tapPoint 为 preFader 或 postFader，detectorGainDb 为有限 dB 值，detectorTrimDb 和 keyGainDb 为零，detectorMuted 和 detectorDirectOutput 为 false |

检测 WAV 包含已经按 OSTFP 路由解析的信号。测试检查宿主另行保存的静态推子值，并将检测信号排除在直接混音之外。推子前使用原检测信号；推子后先应用保存的增益，再推进参考压缩器包络。宿主声明描述保存的原生路由，验证器还核验提供的素材与音频。

在 Windows x64 独立 DAW 中，−6.0206 dB 的推子前输出与单位增益参考完全一致。推子后输出发生变化，3000 个立体声帧内与对应参考的最大绝对误差为满刻度的 1.49e-8。两个会话均在重开与进程捕获中重现波形。撤销恢复推子后路由及其精确波形。保持捕获不变而反向声明取样点会验证失败。停用检测输入的导出与原始主信号完全一致。

<a id="check-saved-detector-fader-automation-in-offline-and-live-modes"></a>
#### 核对保存的检测推子自动化在离线和实时模式下的行为

对于已测出分块插值规则的接收宿主，将下列对象加入已绑定路由声明的 hostRoute。节点采用与准备媒体相同的时钟，以从零开始的音频帧表示，且首节点位于第零帧。宿主在每块首帧和末帧读取 dB 曲线，并在块内对转换后的线性幅度进行插值。比较器连续推进压缩器包络，覆盖所有检测样本。

```json
{
  "faderAutomation": {
    "interpolation": "linear-amplitude-per-block",
    "blockFrames": {"offline": 1024, "playback": 480},
    "points": [
      {"frame": 0, "gainDb": 0},
      {"frame": 503, "gainDb": 0},
      {"frame": 997, "gainDb": -6.0206},
      {"frame": 1463, "gainDb": -6.0206},
      {"frame": 1753, "gainDb": 0},
      {"frame": 2999, "gainDb": 0}
    ]
  }
}
```

在 Windows x64 的独立 DAW 中，检测信号单独导出和进程捕获符合该模型，离线分块为 1024 帧，实时播放为 480 帧。分块描述观测到的插值，OSTF 自动化语义与回调期限仍需分别考察。3000 个立体声帧中，推子前与未修改的检测信号完全一致，推子后与各模式参考的最大差异为满刻度的 7.46e-9。重新打开和撤销均恢复了正确输出。给实时播放指定离线分块后，仅实时比较失败。

<a id="replay-a-variable-callback-partition"></a>
##### 使用可变回调分块重放验证

可变分块时，每个模式可按处理顺序列出块长度。长度须为正且恰好覆盖比较范围。单个整数仍表示重复块长，最后一块可以较短。下列命令把 3000 帧的检测素材分为 257、1、480、512、257、699、1 和 793 帧，经 Portable DSP C ABI 处理。检测样本独立依据块端点增益生成，压缩器状态在调用间连续。

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY
```

Windows x64 原生运行中，将相同的检测样本作为单块传入，输出逐字节一致。可变分块与自动化参考的峰值绝对误差为 7.46e-9。保持总长度但反转参考分块顺序，以及在每个边界重置压缩器的两个对照分别失败。这是离线原生参考结果，独立宿主可提供观测到的分块用于相同比对。

分发工作流在 Linux、macOS 和 Windows 上将此检查与 CLAP 侧链重放一起运行。每份捕获保留检测信号、可变分块输出、单块输出、重置对照以及原生库的原始字节。接收平台无需加载捕获的库即可独立核验 PCM 和两项失败对照。同一次捕获的可变分块和单块输出必须逐字节一致。跨平台比较使用文档规定的 PCM 容差。

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY \
  --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY \
  --verify CAPTURE_DIRECTORY
```

本地重放中，两个不同的 Windows x64 原生构建产生了完全一致的可变分块 PCM。缺失捕获以及将 Windows 捕获标为 Linux 的情况均被拒绝。Linux 和 macOS 已接入工作流，实际 CI 运行仍待验证。

<a id="compare-actual-processor-spans-during-daw-playback"></a>
##### 比较 DAW 实时播放时实际的处理区间

记录每次处理调用的项目起始帧和长度、所属宿主回调的起始帧和长度，以及测得的纳秒数。记录包含 sampleRateHz、omitted 和 spans；每个区间按该顺序存储五个整数。将音频裁剪到同一项目区间并提供起点。验证器先核对连续性和所属回调边界，再从观测到的调用推导自动化分块。

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block
```

记录者声明二进制、项目与捕获之间的对应关系。命令保存其哈希，单独报告侧链参考的一致性和处理调用的耗时。仅当比较区间内每次记录的处理调用均覆盖其父回调时，使用 host-callback。

添加 `--require-processor-budget` 以将测得的 DSP 调用总耗时与所属宿主回调的帧周期比较。报告分别统计完整和部分观测的回调。如果部分观测的耗时已超过完整周期，便可判定超时。通过检查至少需要完整观测一次回调。测量范围是已记录的 DSP 调用。宿主处理、设备调度及调用之外的阻塞等待需要单独观测。

在 Windows x64 上重放两款独立宿主的采集数据时，48 kHz 下 Transit 的五次完整 480 帧回调和 REAPER 的两次完整 1024 帧回调通过了检查。一份修改了 DSP 耗时的跟踪副本比父回调周期长 1 纳秒，即使 PCM 一致，也被拒绝。

Windows x64 的 48 kHz 实时播放向测试 CLAP 适配器提供 1024 帧和 144 帧的固定宿主回调。对于相同的 3000 帧区间，适配器分别拆成 9 次和 30 次处理调用。两次捕获与参考的满刻度差异均在 7.46e-9 以内。保持长度但移动一帧的记录被拒绝。适配器在采集点之后输出静音。可变的是适配器内的处理区间；每次运行的宿主回调长度固定。

<a id="observe-heap-and-io-in-recorded-processor-spans"></a>
##### 观察已记录处理区间内的堆操作与 I/O

可选追踪字段 `activity` 记录观测方法和范围、阳性对照的计数以及每个处理区间的一行数据。各行依次为项目起始帧、长度、分配、释放、读取、写入及其他 I/O 操作。命令核对坐标，并分别报告观测结果与波形匹配情况。添加 `--require-no-activity` 可要求观测经过校准且检测到的事件数为零。省略该选项仍可比较以前的追踪记录。

在 Windows x64 上，调试 CRT 钩子监测 DSP 线程中可观测的堆操作。Windows I/O 计数器覆盖测量区间内的整个进程。播放前的对照各检测到一次分配、释放和文件读取。两次播放分别覆盖 9 和 30 个区间，事件数均为零。两次捕获的 PCM 与参考输出的最大误差均在满幅值 7.46e-9 以内。其他分配器、阻塞等待、I/O 来源和宿主整体的实时安全性仍待验证。

<a id="replay-observations-from-two-host-applications"></a>
##### 重新验证两个宿主的观测记录

通过 --peer 提供第二份追踪记录、捕获数据、宿主可执行文件、处理模块和已保存的工程。两次运行使用相同的素材、自动化、工程起点和追踪范围。命令按实际观测到的各自分块重新计算参考输出，分别报告与参考值是否匹配、两份捕获数据是否逐字节相同以及两个模块是否逐字节相同。严格活动检查应用于两次运行。保留输入并使用 --verify-report 检测复核时的变动。

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --require-no-activity \
  --peer PEER_TRACE.json PEER_LIVE.f32le PEER_HOST_EXE PEER_DSP_MODULE PEER_SAVED_PROJECT > comparison.json
# Repeat the command with --verify-report comparison.json and without the output redirection.
```

第二个 Windows x64 DAW 重新打开其已保存的工程，并以同一模块播放相同的主输入和检测信号 PCM。WASAPI 进程捕获的数据以第一个有效样本对齐，回调时钟则独立取自宿主的传输位置。480 帧的回调在适配器内产生了 15 次 DSP 调用。该捕获与块长 1024 帧的捕获均与各自参考输出匹配，全幅最大误差在 7.46e-9 以内。两份 PCM 的字节不同。两次运行均通过了测量范围内的严格活动检查。工具拒绝相同的宿主可执行文件字节。实现相互独立的依据是被测宿主的身份。

 [标量 C++ 参考实现](../../../../examples/sdk/tools-editing/sidechain_reference.hpp) 无需链接 Portable DSP SDK 即可实现本测试。将每个主输入帧及对应的缩放检测样本交给同一个参考实例，跨块保留实例状态。在新一次运行前重置包络。示例使用固定的 48 kHz、−18 dBFS 阈值、4:1 压缩比及 2400 帧的释放时间常数。

添加 --require-distinct-modules 可要求两次运行使用字节不同的模块。在 Windows x64 上，一个宿主通过测试适配器运行标量参考实现，另一个使用 SDK 压缩器。两者与各自分块的参考波形匹配，全幅最大误差在 7.46e-9 以内，且均通过了测量范围内的活动检查。启用该选项后，工具拒绝重复提交同一模块。哈希用于区分二进制文件，源代码和构建配置用于确认实际采用的实现。

<a id="retain-sidechain-playback-in-the-adoption-matrix"></a>
##### 在采用矩阵中保留侧链播放记录

保留双宿主命令生成的通过报告、自动化点和三个原生检测素材文件。将每个宿主的跟踪和截取后的立体声 PCM 放入相应子目录，并在清单中记录宿主名称、版本与平台。

```text
CAPTURES/
  comparison.json
  automation.json
  hosts.json
  source/
    project.ostfp
    observation.json
    output.f32le
  primary/
    trace.json
    live.f32le
  peer/
    trace.json
    live.f32le
```

```json
{
  "primary": {"name": "First host", "version": "1.0", "os": "Windows", "architecture": "AMD64"},
  "peer": {"name": "Second host", "version": "1.0", "os": "Windows", "architecture": "AMD64"}
}
```

复核从源 OSTFP 解析检测输入，并在每个实测处理区间的起点重新计算预期样本与自动化增益。两次运行各自按实测分块核对。矩阵将验证关联到 SDK 版本、C ABI 版本和通过的原生侧链能力报告。宿主、处理器和工程摘要来自原始比较。保留包包含复核所需的数据。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain --sidechain-daw-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="observe-the-detector-at-an-automation-boundary"></a>
##### 在自动化边界观察检测输入

在参考适配器中使用检测采样，记录宿主单声道输入和传给压缩器的有效输入。播放前初始化有界缓冲区，在音频线程记录连续区间，处理停止后写入成对的小端 Float32。将文件及自动化点相对于源的帧位置提供给回调时钟验证器。该点必须是实测处理区间的起点，报告也会显示它是否是宿主回调起点。 [检测采样代码](../../../../examples/sdk/tools-editing/sidechain_detector_tap.hpp)

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --detector-tap DETECTOR.f32le --automation-boundary 1024
```

比较两个宿主时添加对端参数及其检测采样文件。在矩阵中保留对比时，将两份文件分别保存为各捕获子目录中的 detector.f32le。在 48 kHz 下，SDK 压缩器和独立标量实现的 3,000 帧原始及有效检测样本均与预期一致。源帧 1,024 的点在一个 DAW 是父回调起点，在另一个 DAW 是适配器子块起点。立体声输出也各自符合对应的分块参考。

用途 `--require-callback-budget` 检查与样本重叠的每个 CLAP 回调的完整处理窗口。计时包括检测信号增益、压缩器和内存采样记录。每个窗口应包含处理器区间，并处于宿主块周期内。内存分配和进程 I/O 计数仍以压缩器处理区间为范围。旧记录可按原有范围重放。

在 48 kHz 下，REAPER 7.86 和 Transit 0.7.6 运行同一 Debug CLAP 模块。22 次 144 帧回调和 7 次 480 帧回调均在各自周期内完成。两份 3,000 帧立体声记录均与各自分块方式的参考结果一致。校准过的计数器在压缩器处理区间内记录的 Debug CRT 分配与释放及进程 I/O 增量均为零。整个宿主的时序和阻塞等待需要另行测量。

在启用了观察器的 Windows Debug 构建中设置 `OSTF_SIDECHAIN_ACTIVITY_SCOPE=callback` 和点 `OSTF_SIDECHAIN_ACTIVITY_MODULE` 指向已加载模块。此模式在插件处理的整个窗口采集资源计数。验证时使用 `--require-no-callback-activity` 和 `--require-callback-budget`。重放将核对测量范围及校准时观察到的计数。

在 48 kHz 的完整窗口复测中，29 次回调均在周期内完成，两份输出均匹配 PCM 参考。校准后的 Debug CRT 钩子在回调线程上记录了零分配、零释放。Windows 进程计数器在测量窗口内没有增量。其他分配器和阻塞等待需要单独观测。

Windows 回调范围记录可在时序和资源计数之外保存 QPC 时钟。每行包含项目帧、块大小、回调线程 ID 以及起止 QPC 刻度。记录还包含进程 ID 和时钟频率。重放检查时钟行是否按顺序覆盖被计时的回调。这些区间可用于在独立采集的线程跟踪中定位相应活动。

将独立采集的 Windows 跟踪规范化为 `OSTF-Windows-QPC-Spans-1`。提供采集标识和 `windows-qpc` 时钟、频率、半开采集区间、丢失事件数、采集的进程 ID 及事件类型。每个等待或文件 I/O 事件都需包括进程 ID、线程 ID 及半开 QPC 区间。导出时保留原始 QPC 时间戳。

在以下格式的文档中标出有意触发的等待和文件 I/O 对照区间。 `OSTF-Windows-QPC-Controls-1` 请在该文档中使用相同的采集标识、时钟和频率。对照需要进程和线程 ID，并须处于被测回调之外。检查要求两项对照事件均存在、无事件丢失，并覆盖回调进程和时间范围。

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

结果统计记录线程上与回调重叠的事件，并列出受影响的项目帧。附带的测试样本使用实际回调窗口及合成外部事件。零计数仅描述所提供的跟踪及其声明的范围。评估实时宿主仍需实际外部采集。

对于已解码的 Windows 内核导出，先将调度等待和文件读取转换为区间，再运行现有回调检查器。`OSTF-Windows-Kernel-QPC-Events-1` 包含原始 QPC 频率、采集区间、零丢失记录，以及 `threads` 中唯一的线程存活区间。`events` 按 `qpc` 排序。`thread-waiting` 和 `thread-ready` 使用 `threadId`，`read-start` 和 `read-complete` 使用 `requestId`。读取开始还需要发起线程的 `threadId`。调度等待结束于线程变为可运行的时刻。即使读取在其他线程完成，也归属发起线程。请提供两种阳性对照和覆盖每个回调的线程存活区间。输入为已解码的 JSON，ETL 的采集与解码是独立步骤。

```sh
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py DECODED_KERNEL.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

<a id="read-an-existing-windows-etl-on-its-original-qpc-clock"></a>
###### 按原始 QPC 时钟读取现有 Windows ETL

Windows 参考解码器使用原始时间戳读取现有 ETL，并导出线程归属、等待及就绪转换、文件读取请求及完成信息。请求 ID 是输出内的序号。输出排除源路径和内核指针值。

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py RAW_KERNEL.json --selection SELECTION.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

```json
{
  "format": "OSTF-Windows-Kernel-Selection-1",
  "captureId": "capture-example",
  "startQpc": 1000000,
  "endQpc": 1800000,
  "threads": [
    {"processId": 1200, "threadId": 3400},
    {"processId": 1200, "threadId": 3500}
  ]
}
```

使用正向对照的采集 ID。将示例中的 QPC tick、进程 ID 和线程 ID 换成实测值，并包含回调及对照线程。适配器核验线程归属，并拒绝未结束的区间、必要事件流缺失和记录丢失。现有校验仍要求两个正向对照以及完整覆盖每次回调。

Windows 上的公开 ETL 验证了原始时间戳和线程归属的解码。该样本缺少所需的调度和读取事件，因此选择步骤拒绝了它。人工构造的测试覆盖从事件配对到回调匹配的整个流程。真实 DAW 的系统采集仍待验证。

编译并运行 Windows 的受控 ETW 示例，验证从采集到重放的流程。测试程序在实际等待和文件读取前后发出应用标记。ETW 消费者使用原始 QPC 时间戳，重放时与应用单独测得的对照区间核对。预期结果是回调线程上的一次等待和一次读取，以及另一线程上的一次并发读取。结果覆盖加入观测代码的测试程序，实际 DAW 验证需要独立的系统跟踪。

```sh
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_wait_etw_control.py windows-wait-etw.exe --scratch SCRATCH_DIRECTORY
```

<a id="capture-the-controlled-callback-with-windows-kernel-events"></a>
###### 使用 Windows 内核事件采集对照回调

Windows 验收工具使用短时 WPR 配置记录一次测试回调和一个独立工作线程，并把独立记录的调度和文件事件与应用标记核对。请在获准记录系统性能的 Windows 账户中运行。

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
python examples/sdk/tools-editing/check_windows_kernel_callback.py windows-wait-etw.exe windows-kernel-etl.exe --scratch SCRATCH_DIRECTORY
```

托管 Windows 环境记录了 5,913 条解码事件，记录丢失为零。测试回调线程中有两次等待和一次读取与回调重叠，另一线程中各有一次等待和读取同时发生。该素材衡量的是对照回调。真实 DAW 和连续实时安全性仍待验证。

[对照试验的内核证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49966961983) · [实测重放素材](../../../../examples/sdk/fixtures/windows-kernel-callback-control.json)

<a id="run-the-sidechain-fixture-continuously"></a>
##### 连续运行侧链试验样本

连续复制已验证的立体声主输入和单声道检测信号。适配器支持在 48 kHz 下最多重复 32 次。请设置相同的重复次数到 `OSTF_SIDECHAIN_REPEAT_COUNT`，将两个 WAV 放在项目的第 4,096 帧，并将检测信号送入侧链输入。压缩器状态跨重复段保留。重放会重新构造重复输入并检查整段的连续性。

```sh
python examples/sdk/tools-editing/prepare_sustained_sidechain.py NATIVE_DETECTOR_REPLAY INPUTS --repeats 32
```

两款 Windows DAW 使用同一 CLAP 模块各处理 96,000 帧。REAPER 的 668 次和 Transit 的 201 次回调均在周期内完成，两份输出均匹配各自分块方式的参考 PCM。Transit 的进程计数器在窗口内增加了 4 次其他 I/O，要求零增量的严格检查因此拒绝该记录。计数器无法定位发起线程，也无法判断操作是否阻塞。

要将连续运行纳入 SDK 采用验收矩阵，请把严格资源检查的直接输出保存为 strict-activity.json，并与 comparison.json 放在同一目录。两次运行应使用相同的时间、PCM 和检测器选项。矩阵根据保留的回调计数重新计算严格资源判定。重放通过时仍可保留已记录的资源检查拒绝结果。

Windows Debug 的侧链示例可在观测线程上查询等待链。在整段回调活动追踪之外启用 OSTF_SIDECHAIN_WAIT_SAMPLES。示例先验证观测器能发现实际的互斥锁等待。只有完整查询位于同一线程的回调 QPC 窗口内，重放时才会将样本归因于该回调。空结果或无法判定的结果无法证明回调无等待。Wait Chain Traversal 只覆盖 Windows 支持的同步对象。

[Microsoft 等待链遍历](https://learn.microsoft.com/en-us/windows/win32/debug/wait-chain-traversal)

持续采集重放也可验证已保存的 Portable DSP 压缩器图。请另行提供图工程和图 ID。重放会核对其原始主输入、检测输入及插件状态与实测来源一致，并采用各宿主在推子自动化之后测得的有效检测输入。如提供 C ABI 库，也会按实测处理分块运行并保留块间状态。保存图和 C ABI 的输出都与录制的插入输出对照。实时回调的资源结果单独判定。

```sh
python examples/sdk/replay-sidechain-daw-captures.py CAPTURES NATIVE_REPORT.json --sustained --saved-graph GRAPH.ostfp GRAPH_ID --native-library LIBRARY --retain RELOCATED
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain \
  --sidechain-sustained-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

<a id="check-the-sustained-evidence-when-opening-its-source-ostfp"></a>
##### 打开原始 OSTFP 时核验连续侧链记录

打开包含已保存图的 OSTFP 时，Python 和 JavaScript 接收示例可要求所选图与持续采集匹配。接收方核对保存的压缩器、投影后的主输入和检测输入以及记录的插件状态。参数发生变化时，诊断返回 DSP 文档内的位置。录音匹配后仍须检查接收宿主自身的实时能力。严格资源策略可拒绝实时运行，同时允许读取项目。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --require-sustained-sidechain replay
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --python PYTHON_EXE --require-sustained-sidechain replay
```

接收示例针对字节一致的源归档重验已记录的 DSP 投影。重验策略检查 PCM 和回调周期，接收宿主仍需单独进行实时验证。零活动策略还检查已记录的资源活动。如果该策略拒绝，示例会阻止实时处理，同时保留读取和离线处理判定。

```sh
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain replay
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain zero-callback-activity
```

版本读取受阻时，Python 和 JavaScript 接收示例不会打开传入的录制资料和原生报告。它们返回 `sustainedSidechainReplay.status = not-checked`，原因为 `edition-unreadable`。若要求重放验证，会在 `/operations/read` 拒绝，并在已选择图时报告其标识。仍可保留原始归档及单独核验过的乐谱概览。

JavaScript 示例在 Node.js 中读取 OSTFP 并应用接收策略。它调用同一个本地 Python 验证器，重新核验 PCM、处理时序和资源活动记录。请指定已安装 OSTF SDK 的可信 Python 可执行文件路径。若要应用严格策略，请将同一命令中的 replay 替换为 zero-callback-activity。

```sh
node examples/sdk/read-ostfp-preflight.mjs SOURCE.ostfp \
  --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json \
  --python PYTHON_EXE --require-sustained-sidechain replay
```

<a id="build-the-detector-adapter-from-source"></a>
##### 从源代码构建检测适配器

为两种构建指定 CLAP 头文件位置，为 SDK 版本另指定已安装的 Portable DSP CMake 包。两者都生成 ostf_sidechain_detector_clap.clap。由于两个版本使用相同的参考插件 ID，每个 DAW 实例只加载一个版本。标量版的算法独立，仅需适配器源文件、两个辅助头文件和 CLAP 头文件即可构建。

```sh
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-sdk \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build build/detector-sdk
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-scalar \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DOSTF_SIDECHAIN_SCALAR_REFERENCE=ON
cmake --build build/detector-scalar
```

使用侧链分发回放的 daw-wave-fixture 文件夹中的主输入和检测 WAV。将它们置于工程第 4,096 帧，设为单位增益并禁用淡入淡出。将立体声主信号和单声道检测信号分别接到 OSTF Test Sidechain Partition 的主输入和侧链输入。在 48 kHz 下从素材之前开始播放。启动宿主前，将下列环境变量设为新的输出路径。适配器停用后写出捕获文件。使用附带的 automation.json 和分发回放中的 sidechain-host-run/native-regions-gain 源 OSTFP 文件夹。

```text
OSTF_SIDECHAIN_WITNESS=TRACE.json
OSTF_SIDECHAIN_DETECTOR_TAP=DETECTOR.f32le
OSTF_SIDECHAIN_OUTPUT_TAP=LIVE.f32le
```

要校准处理区间的计数器，请启用 OSTF_SIDECHAIN_WINDOWS_OBSERVATION 并使用共享 MSVC 调试 CRT 构建。将 OSTF_SIDECHAIN_ACTIVITY_MODULE 指向实际模块路径，每个测试进程仅使用一个实例。采样点位于插件输出端口。两个 Windows 宿主的下游录制均逐字节一致，也独立核对了路由。

<a id="check-that-compression-state-survives-processor-boundaries"></a>
##### 检查压缩状态是否跨处理区间保留

添加 --compare-reset-model 可将捕获数据与第二种参考波形比较。该参考在首段之后的每个 DSP 区间开始前重置包络，检测器自动化、输入及区间划分保持一致。报告列出工程帧上的重置位置，以及与重置模型的波形对比结果。退出状态依然要求匹配持续保留状态的参考波形。匹配重置模型可帮助诊断本测试中的状态丢失。

同一 Windows x64 宿主使用同一模块运行标量适配器两次，两份记录都包含 15 个处理区间。正常运行与连续状态参考的误差在满幅 7.46e-9 以内。故意重置包络的运行在工程第 4800 帧首次超出容差，最大误差为满幅 0.08818。该次捕获与重置模型的误差在 1.50e-8 以内，未通过连续状态检查。

<a id="reconstruct-compression-state-before-a-seek"></a>
##### 从目标位置之前的信号恢复压缩状态

同时使用 --seek-frame 和 --history-trace。提供完整播放的历史追踪，保留素材的工程起点，并提供从目标帧开始的捕获和追踪。如果目标位于历史区间内部，按原有增益斜坡进行计算，只保留目标之前的样本。从目标位置开始，按定位后的实测区间计算增益。验证器还与初始包络的结果进行比较。波形差异位置从捕获的首帧算起。

测试适配器在激活时通过重放 704 个已缩放的检测样本来预建状态，在工程第 4800 帧加载状态。所测 DSP 调用期间没有文件访问。在 Windows x64 的 WASAPI 宿主中，之后的 2296 帧立体声与连续播放的对应捕获逐字节一致。相同模块的空包络对照从首个样本起即失败，最大误差为满幅 0.025585。两次运行的 11 个实测区间相同。

目标第 4750 帧位于原先从 4354 到 4799 帧的区间内。保留定位前原区间的增益斜坡后，捕获的 2346 帧最大误差为 7.46e-9。用截短区间重新计算历史增益斜坡的对照在首个样本即失败，最大误差为 0.000193。由于定位后分块的斜坡边界不同，正确捕获与连续播放的波形也存在差异。

<a id="verify-seek-history-in-the-native-distribution-test"></a>
##### 在原生分发测试中验证定位历史

分发测试通过原生 C ABI 定位到相对于素材起点的第 654 帧。它保留定位后的输出、缩短斜坡对照、空包络对照以及库的原始字节。参考波形在定位前使用原始增益斜坡，之后采用分割后的处理区间。跨平台比较要求提供三份捕获，验证应失败的对照，并比较各平台恢复后的 PCM。

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE NATIVE_LIBRARY --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE --verify CAPTURE_DIRECTORY
```

在 Windows x64 上，Release 和 Debug 库的定位输出与对应对照均逐字节一致。恢复输出与参考波形的满幅误差在 7.46e-9 以内。缩短斜坡和空包络对照均在首个样本即失败。分发任务已配置 Windows、Linux 和 macOS，Linux 和 macOS 的实际执行仍待验证。

进行撤销试验时，先断开检测信号并验证干声。撤销路由更改，确认原生工程恢复了检测音轨和取样点，再把重新导出的波形与启用侧链的参考比较。整个试验期间，检测信号不进入可听混音。

<a id="retain-the-host-project-and-routing-record"></a>
#### 保留宿主工程和路由记录

在检查三个导出文件时附上已保存的工程和路由记录。报告将两者的字节数和 SHA-256 摘要与 WAV 检查结果一起记录。保留原件并使用已保存的报告重新运行比对，以发现变更。在宿主中检查输入、检测器和输出的连接，并与路由记录核对。验证器按不透明字节处理工程和路由文件。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json > comparison.json
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json --verify-report comparison.json
```

保存的单声道检测信号可通过显式的单位增益复制矩阵送入立体声压缩器。Production 的源通道和侧链输入均保持单声道。选择或清除 Visit 时保留路由和矩阵。参考试验比对反复播放前后的检测信号和立体声 PCM，验证受版本保护的保存与撤销，并拒绝将立体声源直接连至单声道端口。

<a id="replay-the-saved-visit-detector-with-the-c-abi"></a>
### 通过 C ABI 重放保存的 Visit 检测信号

设置受信任的库路径即可启用 Production WAV 验收套件的原生检查。它从每个已保存的 OSTFP 读取压缩器设置和单位增益矩阵。SDK 套件对比重复 Visit 中的检测信号和处理后 PCM。原生检查对比单声道与明确复制后的立体声检测输入，分别使用单块、在 Visit 边界分割以及跨边界的不等长分块。每种分块均从重置状态开始。可选报告记录归档、处理图、PCM 和库的哈希值。该测试测量离线样本的一致性。

```sh
OSTF_VISIT_SIDECHAIN_C_LIBRARY=PATH_TO_SHARED_LIBRARY OSTF_VISIT_SIDECHAIN_REPORT=NEW_REPORT.json python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

在压缩器释放时间为 8 帧的用例中，重复 Visit 只将检测输入静音。主信号继承上一 Visit 的衰减，检测包络衰减后增益恢复为 1。在第 55 帧显式重置后，重复区段的首帧增益即为 1。两项比较均在输入区间内进行，无需输入结束后的尾音。

指定可选的 WAV 素材目录，即可保存经过核对的 OSTFP、已解析单声道检测输入和立体声主输入的 WAV，以及两种参考输出。素材包包含用于重新生成参考输出的精确 Float64 检测信号。接收宿主可从第 0 帧导入 WAV，应用保存的设置，并以 Float32 或紧凑型 PCM24 导出 48 kHz 的 110 帧立体声。先采集连续处理结果，重新打开保存的宿主工程并再次采集，然后仅在第 55 帧之前显式重置一次压缩器并重新导出。

```sh
OSTF_VISIT_SIDECHAIN_WAV_BUNDLE=artifacts/visit-wave python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
python examples/sdk/tools-editing/check_visit_sidechain_wave.py artifacts/visit-wave CONTINUOUS.wav REOPENED.wav RESET_AT_VISIT.wav HOST_PROJECT "Host version, OS and architecture"
```

检查器根据素材包内的归档和已解析的检测信号重新生成参考，核对素材哈希，并分别比较三个导出。保存的宿主工程和申报的宿主版本用于标识提交。互操作验证需要由接收宿主实际生成采集结果。

WAV 参考输出使用实际交付的 Float32 输入样本计算。素材包记录它与共用套件使用 Float64 检测信号重放时的最大输出差异。

<a id="share-a-saved-detector-between-vst3-and-clap"></a>
### 在 VST3 和 CLAP 之间共享已保存的检测输入

此 Windows 示例使用两个独立的原生参考宿主打开同一个 OSTFP。同一单声道 WAV 通过各自的检测端口输入 VST3 单声道增益测试插件和 CLAP 立体声压缩器。分别检查各自的预期输出。

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE artifacts/shared-sidechain
node examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs artifacts/shared-sidechain
```

验收测试仅编辑 VST3 检测增益，拒绝不匹配的设备 ID，并重新打开原归档以验证两份 PCM 均逐字节恢复。使用 SDK 1.0.0 的包检查和限定作用范围的侧链增益编辑 API。生产 DAW 路由和设备时序仍需单独测量。

可选的 WAV 导出会准备接收端输入和参考输出。VST3 示例采用单声道主输入，CLAP 示例采用立体声主输入，两者共用同一个单声道检测 WAV。清单记录了归档、设备状态、端口和 WAV 的标识。在第 0 帧导入主输入和检测信号，将检测信号排除在主混音之外，并将每个输出与对应参考 WAV 比对。

如果适配器收到 Windows COM 字节序的原始 TUID，可以先转换前三个字段取得规范 VST3 类 ID，再与 OSTFP 匹配。仅当宿主明确采用此字节序时才转换。VST3 绑定检查器将原始值与从同一模块加载的类进行验证。

VST3 参考插件起始使用单声道主输入和输出。宿主协商时也接受立体声主输入和输出。两种布局的辅助检测输入均保持单声道。若宿主以立体声渲染，要对比单声道主信号，请以单位增益送至左声道，保持右声道静音，并核对两个声道。保存原生预设和工程，修改增益后恢复预设，再重新打开工程并保留检测路由。

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE OUTPUT --daw-waves
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_HOST VST3_MODULE VST3_GAIN_MODULE --windows-tuid RAW_WINDOWS_TUID
```

<a id="retain-sidechain-evidence-by-plug-in-format"></a>
#### 按插件格式保留侧链证据

将 CLAP 和 VST3 的共享捕获放入 shared，将 AU 参考捕获放入 au。shared 包含原始、编辑和恢复后的归档、每个归档的两份 PCM 及 report.json。au 包含参考捕获的 project.ostfp、observation.json 和 capture.f32le。

```sh
python examples/sdk/replay-sidechain-format-evidence.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --sidechain-format-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

报告按插件格式记录端口 ID、声道数、绑定拒绝原因、已保存状态的标识和输出。Windows 上的 CLAP 和 VST3 参考宿主处理了相同的 512 帧检测信号。两者的输出声道数和信号处理不同。修改 VST3 的增益后，CLAP 保持不变；重新打开原始文件后，两者均恢复。独立的 AU 示例重新验证其四帧采集和保存的路由。这些记录涵盖参考处理和素材解析。下一个示例复用这两组采集数据，构建包含三种格式的项目。

<a id="share-one-detector-between-clap-vst3-and-au"></a>
#### CLAP、VST3 和 AU 共享一个检测源

构建一个 OSTFP，包含一个单声道检测 WAV、三条路由和每台设备各自的节目信号 WAV。Python 示例从前文的采集目录读取已保存状态并生成四份归档：原始文件、修改 VST3 检测增益的版本、单独修改 AU 检测增益的版本，以及逐字节恢复的原始文件。每次编辑只将对应线路的检测幅度减半。JavaScript 示例重新打开归档，核查绑定拒绝、未改动的成员、制作数据的修改范围，以及从已保存 WAV 计算的输出。

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py SHARED_CAPTURE AU_CAPTURE OUTPUT
node examples/sdk/tools-editing/check-three-format-sidechain.mjs OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

添加 `--clap HOST MODULE` 和 `--vst3 HOST MODULE` 以用上一个示例的参考宿主重新采集。在 macOS 上， `--au-probe HOST` 使用独立采集示例中的 AU 探针。某种格式未指定原生执行选项时，报告省略该格式的原生输出。本次在 Windows x64 上采集了 CLAP 和 VST3。将正零和负零视为相等后，AU 的采样值与此前的 macOS 采集逐样本一致。组合项目中的新一次 AU 原生执行和独立 DAW 的回调时序仍需分别验证。

矩阵保留原有的 AU 观测记录及其项目和 PCM，并单独保存组合项目的输出。它记录采集环境的操作系统、架构和原生二进制文件的哈希。移动目录后可再次验证归档输入、清单和 PCM，无需加载插件。组合采集与分开采集的校验可并存于同一矩阵。验证通过仅涵盖本次提供的证据。实际运行的格式可查阅原生格式列表。

macOS 参考宿主保存四份 OSTFP。Windows 接收端可用自己的 CLAP 和 VST3 探针原样重新打开这些归档。比较时会复验两组采集记录，逐字节核对每份归档及其历史 AU 证据，并以 0.0000002 的绝对容差比较 CLAP 原生采样值。PCM 是否逐字节相同单独记录。启用 Windows 和 macOS 要求后，必须有 Windows 上 CLAP 与 VST3、macOS 上 CLAP 与 AU 的原生采集。

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py MAC_CAPTURE WINDOWS_CAPTURE --reopen --clap CLAP_HOST CLAP_MODULE --vst3 VST3_HOST VST3_MODULE
python examples/sdk/replay-sidechain-format-evidence.py MAC_CAPTURE --combined --peer WINDOWS_CAPTURE --windows-macos
```

<a id="measure-the-projected-clap-route-in-two-daws"></a>
##### 在两个 DAW 中测量由 CLAP 路由导出的输入

从共享 OSTFP 的四帧 CLAP 节目信号与检测信号片段导出 3,000 帧播放素材。导出会重复这些片段，并在检测信号中插入一段 137 帧的静音，因此可识别四帧偏移。将 WAV 放在工程的第 4,096 帧，按前文配置检测适配器。除了适配器的处理输出和检测输入采样，还要单独录制下游信号。此试验在 DAW 中导入 WAV，并测量参考适配器。原始 OSTFP、VST3 和 AU 仍各有独立的参考宿主检查。

```sh
python examples/sdk/tools-editing/check_combined_sidechain_daw.py prepare SOURCE.ostfp BUNDLE
python examples/sdk/tools-editing/check_combined_sidechain_daw.py check SOURCE.ostfp BUNDLE TRACE.json DETECTOR.f32le PROCESSOR.f32le DOWNSTREAM.f32le HOST_EXE MODULE HOST_PROJECT \
  --peer PEER_TRACE.json PEER_DETECTOR.f32le PEER_PROCESSOR.f32le PEER_DOWNSTREAM.f32le PEER_HOST_EXE PEER_MODULE PEER_PROJECT
```

两个 Windows x64 DAW 分别使用不同的适配器构建版本，以 48 kHz 播放。在工程的第 5,120 帧，自动化点在其中一个 DAW 中恰好位于 1,024 帧宿主回调的起点，而在另一个 DAW 中位于 480 帧回调内部的处理区段起点。每次下游录音都与其处理器输出逐字节一致，与各自参考值相比的最大误差为满幅的 0.000000015。

<a id="retain-the-projected-daw-captures-in-the-acceptance-matrix"></a>
###### 将导出输入的 DAW 采集纳入验收矩阵

将原始的 project.ostfp、两宿主的 comparison.json 和 hosts.json 加入已准备的 WAV 文件夹。primary 和 peer 的元数据格式与前面的 DAW 回调示例相同。分别在各宿主子目录中保存 trace.json、detector.f32le、processor.f32le 和 downstream.f32le。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence COMBINED_CAPTURE --combined-sidechain-daw-evidence DAW_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

复验必须使用三格式检查所用的原始 OSTFP，且字节完全一致。检查会重新生成两份 WAV，核对实测回调边界，并比较原始检测信号、有效检测信号、处理器输出和下游录音。宿主、模块和已保存工程的哈希标识了提交的证据。移动目录后，复验使用已记录的标识，无需宿主或插件的可执行文件。

<a id="open-a-saved-native-sidechain-directly"></a>
##### 直接打开已保存的原生侧链

参考接收端打开 OSTFP，并使用 SDK 检查选定的设备链及检测绑定，解析状态和 WAV 素材，再将原生音频片段映射到乐谱时钟。传入适配器报告的路由和检测端口。加入 CLAP 宿主与模块即可试听所选立体声参考压缩器。接收端再次检查实际端口，原样恢复状态，并从乐谱第 0 帧开始在内存中渲染。

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000 --clap HOST MODULE --output-pcm NEW.f32le
```

示例从 production.json 准备最长一秒的 44.1 或 48 kHz PCM16 原生音频片段，用于试听选定设备。示例提供 CLAP 参考压缩器、Windows VST3 参考效果器和 macOS AU 参考效果器的适配器。已禁用路由即使缺少源也使用静音。启用的路由缺少绑定、检测端口不匹配、使用适配时长的片段，都会在试听前分别报出诊断。原归档逐字节保留。

试听带有已核对外部插件预设的 OSTFP 时，在命令中加入 `--expected-sha256 ARCHIVE_SHA256 --external-preset ASSET_ID LOCAL_FILE`。接收端先核对 OSTFP，再读取本地文件。它验证预设的声明哈希，并在加载设备前将字节与所选设备的绑定状态比较。报告保留 OSTFP 标识，并记录预设、设备、位置和哈希。预设缺失或与保存状态不同会阻止试听。

VST3 适配器在处理前协商主总线和辅助总线，回读保存状态，并以 127 帧的分块渲染最多 8,192 帧。验收示例检查 48 kHz 单声道和 44.1 kHz 立体声，两种情况均使用单声道检测输入。每次运行都会生成原始 OSTFP、修改检测增益后的 OSTFP、交错 Float32 输出和核验记录。

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID vst3 PLUGIN_ID PORT_ID --frames 720 --program-channels 1 --vst3 VST3_HOST VST3_MODULE --output-pcm NEW.f32le
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT
```

加入 VST3 重开检查可记录激活后的主输入、辅助输入和主输出，并在渲染后读回组件状态。运行器在两个独立的参考宿主进程中打开每个已保存的 OSTFP。复核要求进程 ID 不同，且总线布局、保存的状态字节与 Float32 输出一致。立体声试验还使用实际模块测量三种路由对照。交换主输入声道、断开检测输入以及将检测输入延迟一帧都会改变输出。

```sh
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT --reopen
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT --require-vst3-reopen --retain RELOCATED_EVIDENCE
```

AU 适配器在 44.1 和 48 kHz 下检查单声道主输入、检测输入与输出。它读回恢复后的属性列表，分别记录语义相等和字节相等。它将四帧参考值与此前在 macOS 上的原生采集进行比对，并在两个采样率下准备 720 帧的原始与编辑后工程。提供 macOS 探测工具后，它会分别用 512 帧和 257 帧的块重新渲染，比较两种分块的 PCM 字节。此前的 macOS 实测与新计算的参考 PCM 分开记录。

双采样率严格检查要求全部九个原生 AU 试听案例。验证两个输入总线和输出采样率，将回读的属性列表与已保存的 AU 状态比较，并从保留的原始归档重新执行仅修改检测器增益的编辑。对每种采样率和编辑状态，两种块划分必须使用相同的归档项目并产生相同的 PCM 字节。macOS 工作流记录使用的提交，Windows 作业将下载的证据与该提交及原始验证报告进行核对。

```sh
python examples/sdk/replay-direct-sidechain-auditions.py DIRECT_AU_EVIDENCE --require-au-two-rate-native --source-commit COMMIT
python examples/sdk/check-sdk-adoption.py MATRIX --native-au-two-rate-evidence DIRECT_AU_EVIDENCE --source-commit COMMIT
```

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE NEW_OUTPUT --probe AU_PROBE
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT
```

同一组 AU 试验可要求显式授权的外部预设。测试素材使用 SHA-256 声明已采集的二进制属性列表，同时在 OSTFP 中保留设备的绑定状态。试听前验证缺少预设与字节不匹配时的拒绝结果。使用 `--probe` 时，macOS 参考宿主会恢复已授权的状态，并比对回读的属性列表和两个采样率下的 PCM。重放已保存结果时，应为每个用例分别授权 `authorized-preset.plist`。保存状态和预设声明均为合成验收数据。

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT --required-external-preset --probe AU_PROBE
```

<a id="replay-retained-direct-auditions"></a>
###### 复验已保存的直接试听

将原始 OSTFP 和接收端输出放入各用例目录。接收端 JSON 保存为 receipt.json，实测 PCM 保存为 output.f32le。仅准备的用例保留准备回执和 reference.f32le。AU 用例还需要在 au-prior 中保存此前已验证的 project.ostfp、observation.json 和 capture.f32le。

```json
{
  "format": "OSTF-Direct-Sidechain-Auditions-1",
  "cases": ["clap-48000", "vst3-stereo", "au-reference"]
}
```

将用例列表保存为 cases.json。复验从原始 OSTFP 重建端口、时钟、源片段、状态和检测增益，并将 PCM 与试验参考值比较。保留的原生采集和计算出的参考 PCM 分别标注。原生采集还保留记录的环境和二进制标识。

```sh
python examples/sdk/replay-direct-sidechain-auditions.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --direct-sidechain-audition-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="reconstruct-the-selected-sidechain-through-native-host-apis"></a>
###### 通过宿主原生 API 重建选定的侧链

集成程序可用 SDK 打开 OSTFP，在编辑宿主会话前准备选定的主输入、检测输入和插件原始状态。准备示例接收已验证的存档哈希和宿主观察到的检测端口。记录标识两份对齐的 Float32 WAV、状态字节和源路由。准备完成后读取记录，并在导入前验证各文件的标识。

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --sha256 ARCHIVE_SHA256 --frames 3000 --output PREPARED
```

按记录中的帧位置和采样率导入两个输入。断开检测输入的可听输出，恢复插件状态，将检测输入仅连接到所选辅助端口。检测增益已应用到 WAV。宿主管理提交与撤销。源 OSTFP 保留完整项目。

在 Windows x64 宿主中，集成程序通过原生音频导入、插件状态恢复和路由调用创建了会话。连接后、断开后、撤销后和在新进程中重新打开后的渲染，都与从原 OSTFP 计算的参考 PCM 和相应的 DAWproject 导出一致。宿主自身的文件打开命令拒绝了 OSTFP，由集成程序通过 SDK 读取。验证范围为选定路由的离线处理。 [准备示例](../../../../examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py)

可编辑的恢复计划向宿主提供稳定的轨道、设备与端口 ID、两路准备好的音频输入、原始设备状态以及明确的辅助输入路由。按计划时钟以单位增益导入两路输入。禁用检测轨的主输出；如果声明了辅助输入路由，只连接指定路径。检测增益和片段位置已反映在准备好的 WAV 中。在编辑原生工程之前，使用已审核的 OSTFP 和接收宿主实际观测到的端口核验计划及素材。

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000 --verify
```

接收宿主报告原生设备或辅助端口不可用时，可为独立的侧链窗口准备保留渲染。审核者使用示例返回的主题绑定源 OSTFP、路由计划、两路输入 WAV、原生状态与帧范围，并添加获批渲染 WAV 的标识。请独立提供审核摘要。接收端先检查这些标识及 WAV 格式和长度，再生成只有一个回放源的文件集。原始 OSTFP 与原生输入保持完整，供支持该设备的宿主随后恢复。此示例将固定摘要的审核记录与原始 OSTFP 一同提供。

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_fallback.py SOURCE.ostfp PORT_OBSERVATION.json REVIEW.json RETAINED.wav STAGED --route ROUTE --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256 --unavailable device-unavailable --frames 3000
```

切回原生路由之前，应单独试听该路由。恢复审核会检查保存的恢复文件集、实际观测的端口、从宿主读回的状态，并将试听与保留音频比较。批准绑定到已准备工程的确切字节。如果工程仍为当前版本，宿主可以一次可撤销编辑完成切换。在宿主提交前，仍选择保留音频。审核窗口仅针对所选路由进行离线比较。

```sh
python -B examples/sdk/tools-editing/review_native_sidechain_resume.py STAGED PORT_OBSERVATION.json NATIVE_OBSERVATION.json PREPARED_PROJECT STATE_READBACK.bin NATIVE_AUDITION.wav --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256
```

播放期间也可在指定帧切换到已试听的原生路由。控制示例检查试听的工程、播放代次以及就绪帧。选择器接收已对齐的两组立体声输入，仅当当前代次的就绪信息预先发布时，才在指定帧选择原生输入。REAPER 在一次正向播放中持续驱动两组输入，144 帧与 1,024 帧的回调均在同一内部帧切换。过期代次或延迟通知保持保留路径。逐帧记录所选输入，并与主输出 PCM 分开保存。

播放位置出现不连续时，音频选择器会使上一播放代次失效。定位后，应在目标帧前用新的代次重新发布就绪信息。后向定位示例分别保留旧发布和发布新的就绪信息。验证器从迁移后的采集目录复查宿主观察到的定位、逐帧选择的输入和保留的主输出参考。

```sh
python -B examples/sdk/replay_sidechain_seek_boundary.py STAGED HOST_CAPTURE
```

原生 C++ 侧链选择器通过有界队列从控制线程接收就绪通知，并在工程指定帧切换，包括位于回调块内部的帧。定位后未更新代次时，已排队的批准失效。独立的预分配堆测试使用相同素材，以 144 帧和 1,024 帧分块运行压缩器和选择器，逐帧比较输出并统计处理线程上的 C++ 堆调用。耗时样本仅描述所测系统上的独立进程。DAW 回调截止时间和直接 C 堆活动需另行测量。

```sh
cmake -S sdk/portable-dsp -B BUILD -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_prepared_heap --output-on-failure -V
```

独立的 CLAP 交接示例在 DAW 回调中运行 C++ 选择器。它使用宿主提供的工程秒时间线，缺少该时钟时保持备用音频。参数在控制侧审核后设置目标工程帧，播放代次切换时该值失效。可选的调试 CRT 和 QPC 探针用于测量原生适配器回调。I/O 增量涵盖测量区间内的整个宿主进程。上游压缩器及完整音频引擎分别测量。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED HOST_CAPTURE --start-frame 48000 --boundary-frame 49333
```

使用同一个 CLAP 二进制文件，对比主输出录音与第二个宿主在选择器后录制的音轨。在 48 kHz 下，1024 帧和 480 帧的回调均从项目第 49333 帧开始选择原生音频。未发出准备请求时，两者均继续使用备用音频。两个观测点在 3000 帧窗口内的 Float32 PCM 完全一致。回调耗时和进程 I/O 次数分别测量。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED MASTER_CAPTURE --peer-track-capture TRACK_CAPTURE --start-frame 48000 --boundary-frame 49333
```

验证后退定位录音时，核对宿主的定位记录、实际回调时钟和新的播放代次。在 480 帧的宿主中，定位到第 12000 帧使之前的请求失效。新代次中的请求在第 49333 帧切换到原生音频。若未重新发出请求，备用音频继续播放。两种情况均与参考 PCM 一致。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED SEEK_CAPTURE --post-selector-trace --require-backward-seek --start-frame 48000 --boundary-frame 49333
```

将测试插件中的预定项目帧设为零可撤销尚未执行的切换。已经切换的音频在当前播放代次继续走原生路径。

验证撤销操作时，分别连续录制保留预约和在切换边界前撤销预约的两次播放。复验会核对宿主命令记录、预约和撤销判定、播放代次以及录制的 PCM。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED CANCELLATION_CAPTURE --post-selector-trace --require-cancellation --start-frame 48000 --boundary-frame 49333
```

要归属调度等待，请将独立解析的等待区间保存为各录制阶段中的 scheduler-waits.json。仅包含处于等待状态的区间。可运行时间与后台线程等待不计入回调总值。验证器要求覆盖回调和校准线程、事件丢失为零，并观测到与已知休眠重叠的等待。没有录制时报告 not-measured。确认等待原因需要另行收集证据。

```text
format          "OSTF-SchedulerWaits-1"
clock           "windows-qpc"
frequencyHz     integer
processId       integer
capturedQpc     [firstTick, lastTick]
coveredThreads  [threadId, ...]
lostEvents      0
waits           [[threadId, startTick, endTickExclusive], ...]
```

<a id="replay-the-native-host-saves"></a>
###### 复验外部宿主保存的项目

将源 OSTFP、准备好的文件和准备记录保存在一起。添加每个阶段的宿主项目和 Float32 WAV，并在新进程中采集重新打开阶段。路由观察记录使用下方 DAWproject 接收示例中的阶段字段。这里的四个阶段均使用插件，检测输入的主输出始终断开。

```text
source.ostfp
{program,detector}.wav
device-state.bin
receipt.json
routing.json
{active,detached,undo,reopened}.project
{active,detached,undo,reopened}.wav

routing.json:
  format = "OSTF-NativeSidechainHostRouting-1"
  preparation = {byteLength, sha256} of receipt.json
  archive, clock = values from receipt.json
  host = {name, version, os, architecture}
  phases = {active, detached, undo, reopened}
```

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-host-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

复验从 OSTFP 重新生成两个 WAV、状态和准备记录，将四个原生导出与未处理或侧链启用时的参考值比较，并将每条路由观察记录绑定到确切的项目文件和 WAV。验证程序将宿主专用项目文件作为不透明字节保留。 [复验示例](../../../../examples/sdk/replay-native-sidechain-host.py)

准备使用已核对外部预设的工程时，在准备和复验命令中均指定 `--external-preset ASSET_ID LOCAL_FILE`。回执会记录预设 ID、设备 ID、位置和哈希。将已授权的文件路径保存在接收宿主的本地设置中。准备文件包含设备保存状态和两路音频输入。复验会先再次核对 Manifest、保存状态、回执及音频输入，再解释宿主录制结果。

[已录制的侧链测试材料](../../../../examples/sdk/fixtures/reviewed-sidechain-preset-host-acceptance.zip)包含 Windows DAW 对启用、断开、撤销和在新进程中重新打开的离线录制。每个阶段的 2,400 帧 48 kHz 立体声均匹配，各次 WAV 容器的哈希不同。复验此合成材料时，请解压后传入 `--external-preset reviewed-preset DIRECTORY/device-state.bin`。此材料中显式选择的预设与绑定状态的字节相同。

[VST3 DAW 测试材料](../../../../examples/sdk/fixtures/reviewed-vst3-preset-host-acceptance.zip)采用单声道主输入和检测器，并将单声道输出映射到立体声录制的左声道。启用、断开、撤销和在新进程中重新打开时，48 kHz 的 2,400 帧均匹配。可在同一宿主复验命令中明确授权合成的 `device-state.bin` 作为预设。[独立的 VST3 参考试听材料](../../../../examples/sdk/fixtures/reviewed-vst3-preset-audition.zip)记录了立体声主输入和单声道检测器下两个进程匹配的状态及 PCM。直接复验时使用 `--external-preset CASE ASSET_ID LOCAL_FILE` 为单个用例授权文件。

使用参考 CLAP 侧链时，可通过原生输入准备命令的 DSP 图选项指定已保存的图 ID。重放从源 OSTFP 定位同一附属文档，并重新计算检测输入开启和静音时的参考音频。在 Windows x64 的 DAW 中以 48 kHz 运行时，接通、断开、撤销和重新打开四个阶段各自的 3000 个立体声帧逐字节一致。SDK 准备 OSTFP 输入，宿主重建原生工程。此次采集点位于设备输出前的主总线。

对于左右声道不同的 VST3 测试，请保留独立宿主在各阶段观测到的立体声主输入和单声道检测输入，以及组件和控制器的状态字节。严格复核会检查已保存的取样位置，要求在新进程中重开，并将启用、撤销和重开后的导出直接与参考宿主的实测输出比较。回执记录两个宿主使用的确切模块。本比较使用已保存的工程和离线导出。

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES --require-vst3-stereo --retain RELOCATED_EVIDENCE
```

有些 VST3 宿主会要求主输入和辅助输入的声道数相同。测试模块可让立体声辅助输入的第一声道承载单声道检测信号，第二声道保持静音。启用带填充的检测器构建选项，并将第二个辅助引脚留空。该引脚一旦收到非零样本，模块会在写入输出前拒绝处理。OSTFP 仍只定义一个单声道检测器，因此两个接收工程可使用相同的主输入和检测输入文件。复核先将每个宿主的输出与使用对应模块实测的参考输出比较，再比对四个阶段的立体声采集。

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_PADDED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py MONO_RECEIVER --peer PADDED_RECEIVER --compare-detector-transports
```

若要测试同一个二进制文件，请启用允许复制检测信号的构建选项。辅助输入的第二声道必须在整个块中保持静音，或每个样本都与第一声道完全相同。模块在处理前拒绝独立的第二路信号。每次运行都为 OSTF_VST3_SIDECHAIN_INPUT_DIR 设置新目录，并保留交错的主输入和检测输入样本及其回调记录。复核将输入样本与保存的 OSTFP 核对，并比较两个接收宿主保存的四个阶段。采集使用带测量功能的测试构建。

要单独检查回调中的资源使用，请启用 `OSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR` 和 `OSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK`，禁用 `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE`，并使用共享的 MSVC 调试 CRT 构建。运行 `ctest -C Debug -R ostf_vst3_sidechain_detector_process --output-on-failure` ，执行位置为构建目录。Windows x64 参考宿主中的静音和复制检测输入都与单声道检测的 PCM 逐字节一致。在 44.1 和 48 kHz 下，回调线程均未记录调试 CRT 分配或释放，进程 I/O 计数器也无增量。每种采样率的正对照均检测到一次分配、一次释放和一次同步读取。实际 DAW 调度、阻塞等待和物理输出需要单独验证。

Windows 软件回放验收包包含两个 DAW 在 44.1 kHz 下运行同一 VST3 二进制文件的记录。验证器核对立体声主输入、检测样本和播放位置的连续性，并在共有的 28,669 帧内逐字节比较处理器左声道输出。静音补齐和复制检测信号时，处理主体的最大耗时分别为 3.3 和 10.0 微秒。设备时限和物理输出需单独验证。

立体声跟踪增加了右声道 PCM 文件，使用与左声道相同的回调边界。验收包检查 44.1 kHz 软件播放和 48 kHz 设备播放下的两个声道。在 48 kHz 下，两款宿主从起点开始的 32,765 帧均与参考逐字节一致。验证器检查音频设备记录，并拒绝缺失、截短或改动的右声道记录。采集点位于宿主混音器和音频设备之前的插件输出。

Windows 进程回环验收包验证同一宿主进程同一次播放中的 VST3 和 WASAPI 采集。48 kHz 下，Transit 的 32,765 帧双声道样本值一致，左声道字节也一致。REAPER 的主输出样本值与插件输出一致，但进程回环有差异。一次复测符合前 512 帧线性增益、随后为单位增益的模型。验证器将该形状作为诊断报告，严格比较仍判定为不通过。数据包标志、样本值和字节一致性分别报告。

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py FIRST_RECEIVER --peer SECOND_RECEIVER
```

<a id="reopen-a-native-vst3-sidechain"></a>
###### 重新打开原生 VST3 侧链

相同的准备和复验命令支持立体声 VST3 参考插件。宿主适配器将规范类 ID 映射到宿主的标识，恢复组件状态，并在保存后比对组件字节。宿主可以在自己的工程表示中封装组件与控制器字节。路由观察记录应提供原始组件的字节标识。

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --output PREPARED
python examples/sdk/replay-native-sidechain-host.py CAPTURES
```

VST3 侧链断开时的参考保留已保存的增益，并提供静音检测输入。在 Windows x64 宿主中，以 48 kHz 比较 720 帧，启用和断开时均在 Float32 容差内与参考一致。同一项检查覆盖撤销与新进程中的重新打开。各阶段都保留 VST3 组件标识和单独的实时进程采集。

<a id="prepare-a-reference-preset-and-verify-a-mono-vst3-host"></a>
###### 准备参考预设并验证 VST3 单声道宿主

若宿主通过预设 API 导入状态，请为 VST3 参考插件请求预设文件。准备好的输入保留原始组件字节。预设封装该参考插件的两个相同状态块，并把哈希写入准备记录。

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --channels 1 --reference-vst3-preset --output PREPARED
```

宿主采用单声道布局时使用单声道素材。要将单声道输出放在立体声捕获的左侧，声明以下映射并保持右侧静音。验证撤销和重新打开后仍能保留保存的声像和路由。

```text
routing.json:
  hostOutputLayout = "mono-to-left"
```

第二个 Windows x64 外部 DAW 使用单声道测试 OSTFP，VST3 组件状态与立体声试验相同。宿主适配器将导入设置做成一次可撤销的编辑，再在另一项编辑中断开检测输入。每个保存阶段都验证了状态回读、主输出 PCM 与进程 PCM。

<a id="compare-real-time-process-output-with-the-same-ostfp"></a>
###### 将实时进程的输出与同一 OSTFP 比对

为每个阶段添加进程捕获和采集记录，并添加标识已保存路由观察结果的播放记录。这些文件可作为一整组追加。起始帧是捕获流中的偏移量，包含开头的静音。歌曲时钟保持原值。

```text
{active,detached,undo,reopened}-process.f32le
{active,detached,undo,reopened}-process.json
playback.json:
  format = "OSTF-NativeSidechainHostPlayback-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of saved native project
    pcm = {byteLength, sha256} of process Float32 PCM
    capture = {byteLength, sha256} of process JSON receipt
    startFrame = index of the first selected song frame in captured PCM
process JSON receipt:
  {processId, sampleRateHz, channels, frames, packets, discontinuities, timestampErrors}
```

运行同一条宿主复验命令。它检查指定采样率的立体声 PCM 是否连续，将四个对齐窗口与 OSTFP 参考值比较，并要求重新打开阶段使用不同的进程 ID。Windows x64 环回测试检查实时输出。回调内存分配、阻塞 I/O 和处理期限需要另行插桩测量。

当进程采集记录包含 WASAPI 数据包时钟时，复验还检查数据包行是否覆盖捕获的 PCM，并将窗口两端对应到数据包时间戳。它区分无法使用的设备帧位置和持续递增的时间戳。数据包时钟与实际音频分别校验。 [数据包时钟验证器](../../../../examples/sdk/check-wasapi-packet-clock.py)

在 Windows x64 重新打开实验中，三个新进程在收到捕获就绪信号后立即播放。两次捕获完全为零，另一次与参考值不同。收到相同信号后等待一秒再播放，三次均一致。六份记录的连续性和时间戳错误标记均为零。这是对所测宿主和捕获配置的观察结果。

<a id="replay-a-second-host-with-a-timeline-aligned-master-capture"></a>
###### 使用与时间线对齐的主输出采集复验第二个宿主

宿主适配器可在宿主时间线上已知的位置采集主输出 PCM。保留同一组已准备的输入及四份原生项目存档。主输出窗口从已报告的宿主放置帧开始，使用原始立体声 Float32。进程观察器仍单独记录它的采集和起始偏移量。

```text
{active,detached,undo,reopened}-master.f32le
routing.json:
  format = "OSTF-NativeSidechainLiveRouting-1"
  hostStartFrame = host placement in frames
  phases.*.pcm = {byteLength, sha256} of the timeline-aligned master PCM
```

其余路由与播放字段沿用前例。复验将完整主输出窗口直接与 OSTFP 参考比较，并独立验证进程采集。

```sh
python examples/sdk/replay-native-sidechain-live-import.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-live-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

两个独立的 Windows x64 DAW 使用原生宿主操作从同一 OSTFP 恢复同一条立体声 CLAP 侧链。第二个宿主保存的片段位置为第 4096 帧。每个阶段的主输出采集和进程采集都与参考的全部 3,000 帧一致。验证范围为所选路由的音频一致性和宿主报告的路由。

<a id="observe-clap-sidechain-callback-resources"></a>
###### 观察 CLAP 侧链回调的资源使用

用共享调试 CRT 在 MSVC Debug 模式下构建 CLAP 示例与宿主。配置时启用 `PORTABLE_DSP_CLAP_SIDECHAIN_PROCESS_CHECK=ON` ，然后运行以下测试。

```sh
ctest --test-dir CLAP_BUILD -C Debug -V -R portable_dsp_clap_sidechain_process
```

参考宿主先验证可观察已加载模块启用和停用时的内存分配与释放。同步读取模块以验证进程 I/O 计数器。随后使用立体声主输入、单声道检测输入和块内参数变化，将每种条件下连续 512 次回调与压缩器直接处理的结果比较。每次回调单独观测，范围包括回调线程的共享调试 CRT 活动和进程 I/O 计数器的变化。设备处理时限、独立 DAW 回调、其他分配器以及计数器范围之外的阻塞需要分别验证。

<a id="observe-vst3-sidechain-callback-resources"></a>
###### 观察 VST3 侧链回调的资源使用

用共享调试 CRT 在 MSVC Debug 模式下构建 C++ VST3 测试模块和探测工具。在配置 CMake 时启用测试模块和处理检查。

```sh
cmake -S sdk/cpp -B VST3_BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_SDK
cmake --build VST3_BUILD --config Debug --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture
ctest --test-dir VST3_BUILD -C Debug -V -R ostf_vst3_sidechain
```

探测工具通过创建并释放选定的音频类来校准堆计数器，并通过同步读取来校准 I/O 计数器。随后用立体声主输入、单声道检测输入和较短的末尾块运行 VST3 测试模块。在 44.1 和 48 kHz 下分别将 512 次回调与预期增益和检测响应比较，检查输入缓冲区保持原样，并报告资源计数。测试模块用简单增益响应验证 VST3 总线和处理契约。设备处理时限、独立 DAW 回调和计数器以外的资源需要分别测量。

新增分块测试停止并以原采样率重新准备同一组件。第二次只将块大小改为 127 帧。在 Windows x64 上，44.1 kHz 的 32,765 帧采用 64 和 127 帧分块时字节完全一致，48 kHz 的 131,069 帧采用 256 和 127 帧分块时也完全一致。两次调用期间均未观测到共享 Debug CRT 堆活动或进程 I/O 计数增加。Windows 分发作业保存每种采样率的两份 PCM 及测量计数。

```sh
ctest --test-dir VST3_DEBUG_BUILD -C Debug -R '^ostf_vst3_sidechain_partition_' --no-tests=error --verbose
```

<a id="verify-the-windows-callback-evidence-bundle"></a>
###### 验证 Windows 回调证据包

Windows 分发作业在 44.1 和 48 kHz 运行两个参考探针。回执记录源码提交、平台、构建配置、回调次数、观测到的资源活动，以及两个探针、两个插件及其结果的 SHA-256。使用 `--vst3-partitions`时，重放会独立计算预期的平面 Float32 PCM，对比保存的每种分块，并核对资源测量和回调次数。旧回执格式仍可在不加此选项时验证。

```sh
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --clap-bin CLAP_DEBUG --vst3-bin VST3_DEBUG --source-commit COMMIT --vst3-partitions
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --verify --vst3-partitions
```

<a id="compare-independent-daw-exports-against-the-vst3-partition-reference"></a>
###### 将独立 DAW 的导出与 VST3 分块参考结果对照

准备与参考探针相同的左声道节目和单声道检测信号。将节目送入单声道 VST3 实例，检测信号只送入辅助输入。将单声道输出置于立体声主输出的最左侧。保持单位增益，按测试素材的采样率、精确帧范围导出 Float32 WAV，关闭淡化、抖动和归一化。在两个独立宿主进程中打开并导出项目。

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 --exports FIRST.wav REOPENED.wav
```

传入 `--peer` 指定另一个测试素材目录和其中的两份导出文件，即可比较宿主间的解码 PCM。工具先按照同一参考核对输入及四个 WAV，再比较解码 PCM 的哈希。

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 \
  --exports FIRST.wav REOPENED.wav --peer PEER_FIXTURE PEER_FIRST.wav PEER_REOPENED.wav
```

两个独立的 Windows x64 DAW 使用同一个 VST3 二进制文件，在 44.1 kHz 的 32,765 帧和 48 kHz 的 131,069 帧中，左声道与参考完全一致，右声道为静音。两种采样率下，重开前后和两个宿主之间的解码 PCM 均逐字节一致。第二个宿主还在 48 kHz 下断开检测路由后保存，撤销修改后导出恢复的路由。样本与重新打开的活动项目一致。这里测量的是离线音频。回调期限、内存分配计数和物理输出另有测试。

记录两个宿主与所加载模块的标识、观测到的路由，以及原生项目和 WAV 哈希的文件为 `capture.json`。重放示例要求分别使用 `first` 和 `peer` 两个目录，各自包含两个采样率的子目录及输入、项目和导出文件。已验证的参考回执保存在 `probe` 。断开和恢复路由的项目及恢复后的 WAV 保存在 `undo`。验证器将宿主报告的路由与对应项目字节关联，并在不启动 DAW 的情况下重新核对音频。

```sh
python examples/sdk/replay-vst3-sidechain-host-pair.py CAPTURE --retain RETAINED
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-host-pair RETAINED --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

若构建包含本地修改，请提供基准提交并添加下方选项。复核过程只读取日志和二进制文件，将其与凭据核对，无需加载插件。凭据覆盖两个参考测试模块和所观察的计数器。

```text
--local-changes
```

要在 SDK 采用矩阵中纳入此证据包，请在创建矩阵时指定其目录。移动生成的矩阵后，四条观测记录及其文件校验信息仍会保留。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --windows-sidechain-process-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

跨系统分发比较会单独下载 Windows 证据包，并要求其检出提交和架构与 Windows 矩阵吻合。验证结果记录在 Windows 捕获项下。各系统共用的可移植性检查与 Windows 回调资源测量可以分别复核。

<a id="trace-the-vst3-processor-during-daw-playback"></a>
###### 在 DAW 播放期间测量 VST3 处理器

使用以下选项构建 Windows 侧链测试模块 `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON`是的设置 `OSTF_VST3_SIDECHAIN_TRACE_DIR` 指向现有的空目录，加载模块，然后从项目第 0 帧开始播放单声道路由。使用纯软件音频后端，停止后卸载处理器。启用跟踪的测试模块会在处理期间保存有大小上限的跟踪记录和通道 0 的 PCM，并在停用后写出两者。

```sh
python examples/sdk/check-vst3-sidechain-callback-trace.py EVIDENCE HOST_OBSERVATION TRACE_MODULE TRACE.json TRACE.f32le
```

在 Windows x64 DAW 的纯软件播放中，处理器输出在 44.1 kHz 的 32,765 帧和 48 kHz 的 131,069 帧内均与参考 PCM 逐字节一致。项目帧位置连续，两个采样率分别记录了 70 次 470 或 471 帧的调用和 256 次 512 帧的调用。最长处理时间分别为 25.0 和 27.6 微秒，每次调用均在其块时长内完成。跟踪测量处理器本体，调用开始之间的间隔单独报告。整个宿主回调、堆分配、I/O 和物理输出需要另行验证。

要将两种采样率纳入可移植矩阵，请将带跟踪功能的模块放在记录目录的根部，并按采样率将原始项目字节保存为 `first.project`。按下列结构放置宿主观测记录、两个输入 WAV 和跟踪文件。参考凭据及其原始文件应放在 `probe/`.

```text
CAPTURE/
  ostf_vst3_sidechain_fixture.vst3
  probe/
    receipt.json
    ...
  44100/ and 48000/ (same layout)
    first.project
    host-observation.json
    program.wav
    detector.wav
    trace/
      vst3-sidechain-0.json
      vst3-sidechain-0.f32le
```

```sh
python examples/sdk/replay-vst3-sidechain-playback.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-playback CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

复验会核对项目和模块的记录标识、两个 WAV 与测试输入，以及跟踪时序和参考 PCM。只要有一次处理调用超过其块时长，检查就会失败。验证器直接读取保留的文件，无需启动宿主或加载模块。离线导出和撤销仍是矩阵中的独立项目。

<a id="compare-device-playback-with-wasapi-loopback"></a>
###### 使用 WASAPI 回环比较设备播放

使用实际输出设备以 48 kHz 播放同一测试素材。播放前针对 DAW 的 PID 启动 WASAPI 进程观察器，同时记录数据包时钟。待播放位置越过素材末尾后停止。保留处理器跟踪、宿主观测记录、原生项目、进程采集凭据和立体声 PCM。如果输出端点隔离，可以用同一观察器记录端点回环，进行单独比较。

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5800 > CAPTURE/process.json
python examples/sdk/check-vst3-sidechain-wasapi.py CAPTURE REFERENCE TRACE_MODULE NATIVE_PROJECT
```

```text
CAPTURE/
  host-observation.json
  process.json
  process.f32le
  endpoint.f32le (with --isolated-endpoint-output)
  trace/
    vst3-sidechain-0.json
    vst3-sidechain-0.f32le
```

以静音预卷后的第一个非零帧对齐，比较整个参考范围，包括静音的右声道和输出尾部。同时核对宿主 PID、采样时钟、项目标识和覆盖比较范围的数据包标志。左声道 PCM 逐字节一致、右声道静音、素材完整且每次处理调用均在其块时长内完成，进程采集才算通过。端点差异单独报告。

在 Windows x64 DAW 的一次 48 kHz 采集中，VST3 处理器和进程回环均与参考 PCM 的全部 131,069 帧一致。处理器进行了 274 次 480 帧调用，最长为 17.3 微秒。首次采集中处理器输出一致，但进程回环缺失末尾的 8,544 帧。进程回环通过的那次试验中，端点回环仍与参考有差异，且比较范围内出现了数据包不连续。这些结果覆盖数字信号和处理器耗时。声学输出与宿主端到端时限需要单独测量。

<a id="distinguish-endpoint-level-from-missing-frames"></a>
###### 区分端点电平和缺失帧

生成带位置标记的 WAV，在 48 kHz 下分别送入同一个单声道节目输入和检测输入。测试处理器的增益保持在 0.35。同步采集进程回环、隔离的端点回环、VST3 处理器跟踪，以及端点和会话电平。每组 128 帧的符号序列都能独立于端点电平标识参考位置。

```sh
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --verify TRACE_MODULE NATIVE_PROJECT
```

比较报告两路采集的标记位置。端点帧偏移恒定时，按记录的电平逐帧比较，绝对容差为 2⁻²⁴。在 Windows x64 的一次 48 kHz 测试中，应用 −21.6058 dB 后每帧均在容差内，最大绝对误差为 1.21 × 10⁻⁹。重试中 VST3 处理器输出仍与参考一致，但进程回环和端点回环分别测得 −960 帧和 −864 帧的位置偏移。该区间内端点报告了不连续。进程和端点的结果分别判断。测量确认了数字采集的位置偏移，其成因仍待查明。

要保留比较结果，请建立两个采集目录，分别命名为 `intact` 和 `shifted`。在每个目录中保留生成的 WAV、两路回环及采集凭据、宿主观测记录和处理器跟踪。将每个原始项目保存为 `first.project` 并与相应的采集记录放在一起。把带跟踪功能的模块放在两个目录的共同根目录下。

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

复验会检查两种结果。在发生偏移的试验中，进程数据包的时间戳在扣除上一数据包长度后跳变了 960 帧，且没有不连续标志。端点设备位置跳变了 864 帧，并带有不连续标志。这些变化与两路录音的位置偏移一致。两个区间附近的 VST3 调用约每 10 ms 开始一次，处理器 PCM 与参考一致。复验通过表示保留的测量结果得到验证，其中包括播放未通过的试验。

<a id="compare-the-same-device-fixture-in-two-daws"></a>
###### 在两个 DAW 中比较相同的设备播放素材

在两个 DAW 中使用相同的跟踪模块和测试 WAV。记录原始项目和宿主可执行文件的标识。如果播放开始时带淡入，请在第一个素材帧之前加入静音，并将位置记录在宿主观测的 `projectStartFrame` 字段中。处理器的位置应在整个参考范围内连续推进。该范围之后的调用可能处于停止状态。

```sh
python examples/sdk/compare-vst3-sidechain-marked-wasapi-hosts.py TRACE_MODULE \
  --first FIRST_CAPTURE FIRST_PROJECT FIRST_DAW_EXE \
  --peer PEER_CAPTURE PEER_PROJECT PEER_DAW_EXE
```

素材从第 0 帧开始时，第二个 DAW 的处理器输出与参考一致，但两个回环都出现了 512 帧的线性淡入。给该 DAW 加入 4,096 帧静音预卷后，两个 Windows x64 DAW 的处理器和进程回环均与参考的全部 131,069 帧一致。端点数字采集按观测电平比较也在容差内。同电平比较要求全段参考一致，即使单块斜坡能解释淡入，该试验仍判为不通过。结果适用于所测设备及播放设置。普遍实时保证需要另行测试。

为便于迁移后复验，请把通过的采集放在 `first` 和 `peer`中，并把第二个 DAW 单独采集到的起始淡入试验放在 `start-fade`中。采用上面的两次采集目录结构，把每个原始项目保存为 `first.project`。宿主可执行文件由各自所有者保管。复验读取采集时记录的宿主标识。

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py HOST_CAPTURES --two-hosts
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

此项通过要求两个匹配的采集来自不同的 DAW，起始淡入采集来自第二个 DAW 的另一次运行。复验必须重现两项通过结果，同时重现起始淡入的不通过结果及单块斜坡拟合。

<a id="compare-marked-clap-sidechain-playback"></a>
###### 比较带标记的 CLAP 侧链播放

使用生成的 48 kHz 立体声主输入和单声道检测输入。关闭检测轨道的直接输出，并将其路由到压缩器的检测端口。阈值为 −18 dBFS，压缩比为 4:1。先播放一段静音，再播放素材。将进程回环和隔离端点的采集文件与原始项目及采集凭据一同保留。

```sh
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --verify CLAP_MODULE NATIVE_PROJECT
```

两个 Windows x64 宿主的进程回环均在全部 131,069 帧上与参考逐字节一致。设备端点数字回环在测得的电平下也一致，最大绝对误差为 1.94 × 10⁻⁹。每条路径的 274 个位置标记均匹配。未压缩的信号也可能匹配标记位置，因此还要比较完整的压缩后波形。此结果涵盖数字回环。处理器回调耗时和资源使用需另行测量。

为便于迁移后复验 CLAP，请将经过核对的模块放在根目录，将采集结果放在 `first` 和 `peer`中。将每个原始项目保存为 `first.project`。保留测试 WAV、宿主观测记录、采集凭据以及两路回环。复验会逐字节核对两份进程采集，并按记录的电平核对各设备端点。

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="measure-clap-sidechain-processing-on-a-device"></a>
###### 在设备播放中测量 CLAP 侧链处理

使用 MSVC Debug、共享 Debug CRT 和以下选项构建 CLAP 侧链测试模块。设置跟踪目录，并将活动校准指向宿主实际加载的 CLAP 模块。使用带位置标记的素材，在前面加静音，并将首个素材帧在项目中的位置写入宿主观测记录。

```text
PORTABLE_DSP_CLAP_NOTE_TRACE=ON
PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON
OSTF_CLAP_NOTE_TRACE_DIR=TRACE_DIRECTORY
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
OSTF_CLAP_CALLBACK_ACTIVITY_MODULE=CLAP_MODULE
OSTF_CLAP_CALLBACK_QPC_SPANS=1
```

```sh
python examples/sdk/check-clap-sidechain-device-callback.py CAPTURE CLAP_MODULE NATIVE_PROJECT TRACE_JSON
```

测试恢复**必需的外部 CLAP 预设**后的播放时，先用参考宿主和未启用测量的 CLAP 模块生成一秒的 OSTFP 测试素材。素材包括立体声主输入、单声道检测输入、已授权的预设、已核验的状态和参考 PCM。文件标识和路由见 `receipt.json`。在独立宿主中，从第 0 帧导入两个 WAV、恢复 `device-state.bin`，并把检测输入连接到 `clap-port.2`。保存并重新打开工程。等待音频设备启动，再以 48 kHz 开始播放。播放超过第 48,000 帧后结束，让测量模块写出跟踪数据。

```sh
python examples/sdk/tools-editing/prepare_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000
```

若要在另一平台复验离线恢复，请一并转移 `source.ostfp`、`receipt.json`、`reference.f32le` 和 `authorized-preset.bin`。使用该平台的 CLAP 参考宿主和模块执行以下命令。验证器先核对缺少预设、预设字节错误及原始文件标识过期时的拒绝结果，再用显式授权的本地预设重放。同一宿主按 256 帧和 509 帧分块时，PCM 必须逐字节一致。与其他平台提供的参考 PCM 比对时，绝对误差上限为 2⁻²²，并单独记录字节是否一致。分发工作流在 Linux 生成素材，并把相同的 OSTFP 字节交给 Windows 和 macOS 重新打开。此试验覆盖参考宿主的离线处理。

```sh
python examples/sdk/tools-editing/replay_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT FIXTURE_OUTPUT/authorized-preset.bin
```

添加 `--verify-reset` 可验证显式的 CLAP 重置。参考宿主先处理到旁链输入幅度最大的帧，再在不重置的情况下重放第一个块，以确认检测器的历史状态会影响输出。随后执行重置，并按两种块大小重新处理完整区间。PCM 和已保存预设的字节必须与检查前一致。此离线检查针对处理器的重置行为。实际 DAW 的走带和回调安全性分别测试。

Windows x64 的 WASAPI 宿主在第 0 至 47,999 帧输出了完全一致的 PCM。覆盖该区间的 334 次调用以 144 帧为一块，最长耗时 305.1 µs。校准后的调试 CRT 计数记录到零次内存分配和释放。宿主进程记录到一次写入和一次其他 I/O。跟踪范围是处理器输出。I/O 来源及阻塞情况仍待验证。

使用 --peer-trace 将两个宿主的回调跟踪与同一参考 PCM 比较。若第二个宿主的剪辑起始帧不同，请指定 --peer-start。两份跟踪均须覆盖整个比较区间，任一回调超出其块时限即判定失败。报告分别记录时长和资源测量。请随跟踪保留宿主构建、原生工程和模块的标识。

```sh
python examples/sdk/check-restored-sidechain-callback.py PRIMARY_TRACE REFERENCE_PCM --rate 48000 --start 0 --peer-trace PEER_TRACE --peer-start 4096
```

回调 ZIP 的离线核验使用同一段立体声 Float32 参考音频，对比两个宿主首次回放和重新打开后的结果。它会核对归档内 WAV 的标识、采样时钟及必需预设的绑定，并分别报告各宿主的回调区间和资源观测结果。

```sh
python examples/sdk/replay-restored-sidechain-bundle.py CAPTURES_ZIP --expected-sha256 REVIEWED_SHA256
```

恢复后的侧链重启核验将跟踪分为两个均从工程第零帧开始的回放阶段。它要求在测试素材范围内停止、素材从第零帧之后开始时的前置静音、重启后完整匹配参考音频，并在每个块的时限内完成。Windows x64 的 Null Audio 实测在 48 次回调后停止，重启后记录了 112 次回调，参考音频的 48,000 帧全部匹配。跟踪中没有 CLAP 重置调用记录。阻塞 I/O 和设备输出未测量。

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 4096
```

若要验证播放中向后跳转，请将经过审查的 48 kHz 工程 `reviewed.rpp` 放在新的采集目录中。将恢复的主输入和检测器输入放在工程第 0 帧，并使用已验证的 CLAP 预设和旁链路由。在隔离的 48 kHz WASAPI 宿主中，将 `OSTF_SIDECHAIN_PEER` 设为采集目录，`OSTF_CLAP_NOTE_TRACE_DIR` 设为其跟踪子目录，并设置 `OSTF_CLAP_CALLBACK_PCM=1` 和 `OSTF_CLAP_CALLBACK_TIMING=1`。运行链接中的 Lua 脚本，将生成的 `transport.txt` 与处理器跟踪一起传给验证器。验证器要求跳转前后均在播放、采集时钟中的两段回调相邻，并核对跳转前后的 PCM。

[宿主走带 Lua 脚本](../../../../examples/sdk/tools-editing/reaper-restored-sidechain-live-seek.lua)

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 0 --live-seek-log TRANSPORT_LOG
```

第二个 Windows x64 宿主使用 Null Audio 和同一个已恢复的预设，复验了播放中的跳转。该工程将两路输入放在第 4096 帧。回到起点的命令返回目标位置，宿主的位置计数仍继续递增。CLAP 跟踪记录了工程位置的跳转和相邻的回调偏移。验证这种布局时，在同一个验证器中使用 `--start 4096`。两个宿主在跳转后均重现了参考 PCM 的全部 48,000 帧。

测量资源时，将 `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` 设为带测量功能的 CLAP 模块路径，并设置 `OSTF_CLAP_CALLBACK_QPC_SPANS=1`。添加 `--require-activity` 可拒绝缺少已校准计数器的跟踪。报告分别统计跳转前最后一次回调、跳转后第一次回调所在的边界，以及跳转前后的完整播放区间。宿主日志可以分别记录请求目标 `seekTarget` 和可选的宿主显示位置 `seekAfter`。实际跳转位置由 CLAP 时间线确认。QPC 差值表示两次回调之间经过的时间。I/O 计数覆盖整个宿主进程，调度等待和设备输出需要单独采集。

若要关联独立的 Windows 等待链样本，请在跳转期间运行 `callback-wct HOST_PID DURATION_MS` 并保存 JSON 输出。将该文件作为 `--wait-samples WCT_JSON` 与宿主跳转日志和回调 QPC 跟踪一起传入验证器。报告只统计同一线程中完全落在回调内的样本，并分别记录跳转前后各阶段及边界两次回调的覆盖情况。在 Null Audio 的跳转测试中，校准后的观察器采集了 35 个样本。没有样本完全落在选定的回调内，因此调度等待仍未验证。

若要观测指定的回调线程，请从同一宿主进程的预演跟踪中识别线程 ID，并将其作为 `callback-wct` 的可选第三个参数。验证器会确认目标线程出现在实际测量的播放中。由其他线程处理的阶段不在该观察器的采样范围内。针对指定线程的测试中，最短查询约为 29 ms，最长回调约为 0.30 ms。报告给出这两个时长，并统计时长足以落在回调内的查询数。调度等待仍需更精细的采集。

另一个独立的 Windows x64 宿主使用 WASAPI，将素材放在工程第零帧。重启后 48,000 帧参考音频全部匹配。停止前记录了 164 次回调，重启后记录了 374 次。未记录 CLAP 重置调用，实测回放期间分配和 I/O 计数均无增加。阻塞和物理输出不在采集范围内。

对比输出时，将两个片段都放在工程的第 4,096 帧，以便在信号前留出静音。启用 `OSTF_CLAP_CALLBACK_QPC_SPANS=1`，分别采集隔离的 WASAPI 进程回环和数字端点回环，同时记录数据包时钟和播放音量。首次播放执行以下命令，再用新的宿主进程打开保存后的工程并重复。进程输出须与参考 PCM 逐字节一致。数字端点按实测设备音量比较，并记录捕获区间两端的 QPC 坐标。

```sh
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000 --start 4096 --wasapi RECEIPT_JSON PROCESS_PCM ENDPOINT_PCM
```

第二个独立 Windows x64 宿主在首次播放和重新打开后，处理器与进程回环的 48,000 帧均完全一致。两次数字端点捕获都与按观测音量 −20.398 dB 缩放的参考吻合，最大绝对误差为满量程的 1.93 × 10⁻⁹。每次覆盖 101 次调用，每块 480 帧，耗时峰值分别为 179.4 µs 和 240.8 µs。调试 CRT 未记录到内存分配或释放。宿主 I/O 的来源、阻塞情况及模拟输出仍待验证。

若要在同一工程区间检查等待情况，可追加 `--wait-trace NORMALIZED_QPC_JSON`，提供无丢失且包含等待和文件 I/O 对照的事件记录，或追加 `--wait-samples WCT_RECEIPT_JSON`，提供独立进程的等待链采样记录。只有同一线程上的整段 WCT 查询时间都落在一次处理回调内时，才会将查询归入该回调。两次运行均检测到了互斥锁对照中的等待。首次的 48 次和重新打开后的 50 次查询均未落在各自选中的 101 次回调内，结果为 `no-attributed-samples`。音频比对通过。确认等待及文件 I/O 的归属仍需覆盖该区间的独立事件记录。

对于事件记录，`matchedEvents` 和 `affectedProjectFrames` 描述回调线程上的事件。`otherThreadsInHost` 列出同一宿主进程中其他线程在同一时段发生的事件。其他线程上的时间重叠不能证明回调等待了该事件。跨越不同线程的多个回调时，同一事件可出现在两组统计中。本次试验尝试按进程筛选采集时，Windows 文件事件提供程序返回访问被拒绝，因此未获得独立的文件 I/O 实测结论。

在 48 kHz 下，两个独立的 Windows x64 DAW 的处理器 PCM 均与全部 131,069 帧参考逐字节一致，数字回环也通过比较。274 个 480 帧块中最长的调用为 354.2 微秒，256 个 512 帧块中最长为 184.9 微秒。经过校准的回调线程 Debug CRT 在两次试验中均记录到零次分配和释放。宿主进程 I/O 计数器在第一次记录了 17 次其他操作，第二次无增量。这些计数只能报告整个进程的活动，操作归属和阻塞情况仍需另行验证。测得的耗时覆盖观测区间内的处理器本体。

要保留两次回调试验，请将带跟踪功能的模块放入上述 CLAP 播放记录结构。在各宿主目录中添加 `trace/callback.json` 及该 JSON 指定的 PCM 文件，并将它们放在同一个目录。保留跟踪文件的原始字节及 PCM 文件名。复验会核对资源计数的校准、测得的处理调用是否在块时长内成功完成，以及对应的数字采集。

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-device-callback-hosts CALLBACK_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

构建两套 SDK 和原生 C ABI 库后，使用保存的 Portable DSP 图对比同一批留存的采集记录。

```sh
python -B examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks \
  --native PORTABLE_DSP_C_LIBRARY --save-graph compared-sidechain.ostfp
```

该图接收采集素材中的立体声节目和直连的单声道检测信号，阈值为 −18 dBFS，压缩比为 4:1，释放时间为 50 毫秒。验证工具将实测的块边界裁剪到节目区间，并在 C ABI 中复用每个宿主的分块。两份 Windows 采集记录对应的结果表明，两个 SDK 的输出在舍入为 Float32 后逐字节一致。C ABI 的两种分块均匹配已在 CLAP 输出端验证的 131,069 帧。报告分别列出精确一致性和最大绝对误差。本次对比使用已采集的 48 kHz 回调。

<a id="verify-stereo-routing-at-441-khz"></a>
###### 验证 44.1 kHz 立体声路由

生成 8191 帧测试素材，在 44.1 kHz 下比较保存的图、C ABI 和 CLAP 参考宿主。素材包含互不相同的左右节目声道，以及带活动段和静音段的单声道检测信号。准备命令输出输入和预期 WAV、OSTFP 图及哈希。参考测试按声道报告最大误差，并核验改变分块时 Float32 输出保持一致。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --prepare
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE \
  --reference PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

在 DAW 中采集回调时，将两份 WAV 输入都放在项目第 4096 帧并关闭淡入淡出。将立体声节目送入主输入，将检测信号以单位增益送入单声道侧链。检测信号不进入听音混音。设置 −18 dBFS 阈值、4:1 压缩比和 50 毫秒释放时间，启用 CLAP 时序和 PCM 跟踪，然后从项目第零帧播放。将已保存项目、模块和宿主的标识与采集一同保留。按 44.1 kHz 对比 CLAP 处理器输出，若音频端点采用不同采样率，则单独记录。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON
```

添加 `--device-capture CAPTURE_DIRECTORY` 即可比较同一次播放中成对取得的 WASAPI 录音。请将 `ready.json`, `process.json` （内含音频端点记录）、 `process.f32le` 和 `endpoint.f32le` 保存在同一目录。检查器将三项观测绑定到同一个进程和启动时钟，并报告每路的实测采样率、信号首尾对应的数据包位置，以及按共享时钟对齐两条数字信号的结果。将 48 kHz 录音与 44.1 kHz 参考比较时，会报告采样率不一致。仅按信号起点对齐的波形差异会单独报告。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY
```

进行播放对照时，在新进程的第 4096 帧以单位增益播放预期 WAV，禁用效果器。使用同一个选定设备和同样的 WASAPI 成对录制流程。将采集文件、已验证的源 WAV 副本 `program.wav`、保存后的工程和 `control.json`。对照记录包括实测进程、源采样率及区间、效果器数量、所选设备、保存的工程文件名和文件哈希。检查器识别两次运行是否均出现数据包时间戳重叠，再按实测采样率分别对比进程录音和端点录音。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY --playback-control CONTROL_DIRECTORY
```

两次 Windows 对照均未加载效果器，仍出现相同的 48 kHz 时间戳重叠。对齐信号起点后，试验和对照的每条录音均有 8982 帧。进程录音的最大绝对差为 1.79 × 10⁻⁷，端点录音为 2.24 × 10⁻⁸。44.1 kHz 处理器输出与参考仍逐字节一致。

报告还依据数据包的设备位置核验复制的信号区间。连续区间内，各个相关数据包的设备位置都应向前推进，区间内不能有缺口、重叠或无效位置。设备帧范围采用半开区间，并使用流的采样率。Windows 上，启用效果的一次试验和两次对照的端点位置均连续覆盖全部 8982 个有效帧。进程位置未推进，因此无法按设备位置验证这些区间。共享时钟对比仍报告时间戳重叠。

用途 `--peer-callback PEER_TRACE_JSON` 可对比第二次处理器采集，使用相同的项目采样率及传输区间。验证工具要求两次采集来自不同且记录了时钟的进程，并报告 Float32 输出是否完全一致。两个独立的 Windows 宿主在 44.1 kHz 下的 8191 帧全部一致，块大小分别为 441 帧和 1024 帧。第一个使用音频设备，第二个使用软件输出。每份记录都应保留宿主、插件标识和播放模式。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --peer-callback PEER_TRACE_JSON
```

使用本地 Portable DSP C ABI 库复核两个处理器记录，可直接比较采集的 CLAP 样本。C ABI 使用各宿主测试区间内实际测得的回调块边界。报告列出每个声道的误差、Float32 是否完全一致，以及三种路由对照中的第一处差异。对照包括交换主输入的左右声道、断开检测输入、将检测输入延迟一帧。C ABI 用相同输入渲染对照，每次运行前重置状态。

```sh
python -B examples/sdk/replay-clap-stereo-host-pair.py HOST_CAPTURES --native ABI_LIBRARY
python -B examples/sdk/replay-adoption-bundle.py --stereo-sidechain-library ABI_LIBRARY
```

读取 PCM 前，调用 preflightPortableDspSerial 或 preflight_portable_dsp_serial，传入帧数、主输入声道数以及侧链端口 ID 和声道数。预检与离线渲染共用图、路由及资源上限校验，返回已检查的归档与 DSP 文档标识、请求输出帧数，并指明使用检测输入或静音。ready 表示拟用布局和资源上限通过检查。样本值在渲染时校验。

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --require-preflight
```

当库公布 compressor-preflight 时，原生宿主可以在创建句柄前检查主输入与检测输入声道数、时钟、块长、曲线事件容量和临时空间预算。诊断指出被拒绝的字段；预算不足时会报告所需空间。即使布局有效，分配内存或处理音频时仍可能失败。

该查询适用于 C ABI 压缩器。脚本预检检查 OSTFP 中保存的图、绑定和计划的离线调用。原生查询接收宿主选定的处理器设置。

已发布的 SDK 1.0.0 要求检测输入与主输入的声道数相同。对于此立体声主输入和单声道检测输入素材，两个已发布的 1.0.0 SDK 都返回 SDK.INVALID_ARGUMENT。检测输入同为立体声的对照在 1.0.0 和 1.1.10 中均与 Float32 PCM 基准一致。复现原始素材时请使用支持单声道检测输入的版本，例如 1.1.10。

<a id="verify-two-overlapping-instrument-voices-through-device-playback"></a>
###### 通过设备播放验证重叠的两个乐器声部

重新打开经过授权的双实例试奏，在素材前加入 12,000 帧静音。保留原始工程、实时音符和参数跟踪、恢复后的预设字节、离线混音以及干净的第二声部独奏。保存同一次宿主运行中的进程和端点采集。

```sh
python examples/sdk/check-instrument-pressure-device-playback.py CAPTURE CLAP_MODULE NATIVE_PROJECT \
  PRESET_OSTFP PRESET_BYTES SECOND_SOLO_WAV OFFLINE_MIX_WAV FIRST_TRACE SECOND_TRACE
```

两个 Windows x64 DAW 都交付了已核对的音符时值，只在试奏相对第 3,600 帧改变第一声部。一个宿主发送原生音符压力，另一个将获准的增益映射应用于隔离的第一个实例。第二声部在两个宿主中都与干净的独奏一致。每份 12,000 帧进程采集均与自己的离线参考逐字节一致，数字端点在测得电平下的最大绝对误差为 4.77 × 10⁻¹⁰。范围限于使用经核对预设和播放设置的两个隔离实例。

归档设备播放对比时，将原生压力试次放在 `first`，将隔离实例增益试次放在 `peer`，另将第二个 DAW 的原生压力对照试次放在 `loss`。将共用的授权 OSTFP、预设字节和跟踪模块放在根目录。对照试次保留已保存压力的观测记录和干净的离线混音。

```sh
python examples/sdk/replay-instrument-pressure-device-playback.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-pressure-device-playback HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

第二个 DAW 的原生压力对照试次保留了第 3,600 帧的事件，两枚音符均正常启停，两个实例都未收到压力。进程录音与数字端点再现了干净混音。重放分别核验这项损失和两条表情路径的输出一致性。

<a id="verify-a-master-capture-at-a-second-sample-rate"></a>
###### 以第二种采样率验证主输出

按接收宿主报告的采样率准备 OSTFP 和 WAV。仅采集主输出时，在路由凭据中加入以下字段。

```text
routing.json:
  captureScope = "master-only"
  masterClock.audioBackend = observed backend
  masterClock.phases.{active,detached,undo,reopened} = {sampleRateHz, frames, processId}
```

复核时将各阶段的实测采样率和帧数与准备数据对照，并要求在新进程中重新打开。报告明确记录采集范围。添加此选项前生成的凭据仍要求提供进程 PCM。

Windows x64 宿主使用 Dummy Audio 时报告 44.1 kHz 和 256 帧。连接、断开、撤销以及新进程重开四个阶段的 720 帧主输出均与参考值一致，最大绝对误差为 `3.725290298461914e-09`。测试素材保留了与 48 kHz 案例相同的 VST3 状态，并将片段置于乐谱的同一 Tick。宿主的主输出采集从第 4096 帧开始。44.1 kHz 此次只采集主输出。WASAPI 共享端点报告 48 kHz。此次未测量物理输出及回调资源使用情况。

<a id="compare-two-observed-master-block-partitions"></a>
###### 比较实测的两种主输出分块

为每份与时间线对齐的捕获添加块观察记录。记录宿主报告的块大小，以及与所选歌曲窗口相交的每个完整主输出块。复验将首尾块裁剪至该窗口，检查空隙和重叠，并比较观测到的分块。

```text
first/blocks.json
second/blocks.json
blocks.json:
  format = "OSTF-NativeSidechainHostBlocks-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of the saved project
    master = {byteLength, sha256} of the timeline-aligned master PCM
    nominalBlockFrames = host-reported block size
    rows = [[hostStartFrame, frameCount], ...]
```

将两个捕获目录放在同一父目录下。比较要求原始 OSTFP、已准备的输入、宿主版本和放置位置完全相同，并分别返回四个阶段的主输出与进程 PCM 结果。

```sh
python examples/sdk/compare-native-sidechain-live-blocks.py PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-block-evidence PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

在一个运行于 Windows x64、采样率为 48 kHz 的宿主中，请求 128 帧得到 144 帧的主输出块，请求 1,024 帧得到 1,024 帧。两种分块在各阶段的主输出和进程捕获中均产生相同的 3,000 个立体声帧。块轨迹描述主输出观察点。各插件回调的耗时与内存分配需要独立测量。

<a id="compare-the-master-tap-and-the-process-capture"></a>
###### 比对主输出测点与进程捕获

在主输出上使用单位增益测点，在设备端点前采集立体声 Float32。保存回调轨迹，并使用进程观察器采集同一次播放。分别以每条流的首个非零帧与 OSTFP 参考对齐，报告缺失的信号和存在差异的确切采样区间。对齐用于比对音频。若要测量两处观测点之间的绝对延迟，需要共用时基。

```sh
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project
```

加入主输出测点后在新进程中重新打开六次，主输出 PCM 均精确匹配。观察器就绪后立即启动的三次进程采集全为零，等待一秒再启动的三次在两个观测点均匹配。差异出现在主输出测点之后。设备端点路径和环回采集仍是可能的来源。时间结论适用于此次配置。 [比对脚本](../../../../examples/sdk/check-native-sidechain-master-playback.py)

<a id="observe-the-shared-endpoint-in-the-same-run"></a>
###### 在同一次试验中观察共享输出端点

在隔离的 Windows 测试端点上，WASAPI 探针可以同时保存默认渲染端点的 PCM 和进程采集。使用指定采样率的立体声 Float32 共享端点。探针检查它观察到的活动渲染会话，要求存在目标进程的会话，并在观察到无关的活动会话时拒绝保存。

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le --packet-clock --event-wait --announce-ready --isolated-endpoint-output ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project --endpoint-receipt ENDPOINT.json --endpoint-pcm ENDPOINT.f32le
```

探针输出进程采集记录，并在其中嵌套端点记录。单独保存该对象供比对命令使用。比对三个音频流，并检查各自的数据包标记。报告可以保留不一致、全零采集或数据包不连续作为观察结果。端点是物理输出之前的音频引擎观测点。

<a id="run-the-two-observers-independently"></a>
###### 分别运行两个观察器

使用仅采集端点的命令建立端点基线。选择端点采集类型，将其记录和 PCM 与主输出测点比较。仅采集进程的基线使用进程采集命令和默认比较模式。在不同观察器中进行同时比较时，为同一个宿主进程启动两条采集命令，等待两条就绪消息后再播放。

```sh
portable_dsp_c_wasapi --capture-isolated-endpoint PID ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 ENDPOINT.json ENDPOINT.f32le HOST.project --capture-kind endpoint
```

<a id="hand-the-selected-sidechain-inputs-to-a-dawproject-receiver"></a>
###### 通过 DAWproject 移交选定的侧链输入

写入 DAWproject 前先预览移交结果。两份 Float32 WAV 把节目信号和检测输入放在同一个采样时钟上。检测轨导入时静音。报告标识原始连接和原生状态，并列出留在 OSTFP 中的内容。确认该报告后生成文件。 [DAWproject 规范与模式](https://github.com/bitwig/dawproject#format-specification)

```sh
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 > preview.json
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 --accept preview.json --output HANDOFF.dawproject > export.json
```

在接收 DAW 中将检测轨移出可听混音，取消静音，然后仅连接到效果器的辅助输入。导出的检测 WAV 已应用保存的检测增益。在一个 Windows x64 DAW 中，静音导入和断开路由的输出均与干声输入一致。在宿主设置路由后，启用、撤销恢复和新进程重开所得的 WAV 均在 3,000 帧内与参考吻合，三份文件逐字节相同。

```sh
python examples/sdk/check-sidechain-dawproject-receiver.py PROJECT.ostfp export.json HANDOFF.dawproject \
  --host-build "Name, version, OS and architecture" --muted-import MUTED.wav --active ACTIVE.wav --detached DETACHED.wav \
  --undo UNDO.wav --reopened REOPENED.wav --saved-project ACTIVE_PROJECT --undo-project UNDO_PROJECT --reopened-project REOPENED_PROJECT
```

<a id="replay-the-saved-dawproject-sidechain-route"></a>
###### 复验保存的 DAWproject 侧链路由

将下列文件放在同一个目录。每个项目文件包含接收宿主写入的原始字节，并对应一个 Float32 WAV。在新的宿主进程中采集重新打开阶段的记录。

```text
source.ostfp
handoff.dawproject
export.json
routing.json
{muted-import,active,detached,undo,reopened}.project
{muted-import,active,detached,undo,reopened}.wav
```

路由观察记录使用下列字段。以字节长度和 SHA-256 标识每个文件。从导出报告读取 OSTFP 标识、DAWproject 标识和采样时钟。五个阶段应保持两个轨道的 ID 一致。

```text
format = "OSTF-SidechainDawprojectRouting-1"
archive, dawproject = {byteLength, sha256}
clock = {sampleRateHz, startFrame, frames}
host = {name, version, os, architecture}
phases.{mutedImport,active,detached,undo,reopened}:
    project, pcm = {byteLength, sha256}
    tracks = {program, detector}
    detector = {output, muted, faderGainDb, pan, otherDestinations}
    device = {format, pluginId, state: {byteLength, sha256}} | null
    route = {sourceTrackId, destination, tapPoint} | null
```

导入时，检测轨静音并连接到主输出。导入后，解除静音并断开主输出。五个阶段的推子均为 0 dB，声像居中，且没有其他输出目标。导入时没有插入设备。已连接的三个阶段都使用相同的检测轨 ID、device-sidechain 目标和 postFader 取样点。导入时及断开侧链后，路由为 null。

```sh
python examples/sdk/replay-sidechain-dawproject-receiver.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --sidechain-dawproject-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

复验程序从源 OSTFP 重新计算未处理和侧链启用时的参考 PCM，比对全部五个 WAV，并核对接收端记录是否准确指向每个阶段的项目存档和 WAV。原生项目保留原始字节作为证据。记录由接收端提供，审核者可以使用同一宿主独立检查原生存档。 [复验脚本](../../../../examples/sdk/replay-sidechain-dawproject-receiver.py)

<a id="seek-latency-matched-bypass-and-tail"></a>
### 定位、延迟对齐的旁路与尾音

包含两次 Visit 的乐谱会重复经过速度变化的同一源 Tick 区间。在 48 和 96 kHz 下检查每一帧的源位置，并拒绝计划范围外的第一帧。测试根据返回的 Visit 时钟安排增益变化。

旁路期间，原始信号经过等量延迟，处理路径继续运行。精确定位会重放并丢弃定位点之前的输出。重置测试从同一帧开始，并清空延迟和增益状态。计划结束后，宿主输入零以输出延迟尾音。

Python 调用 ABI 1 的增益平滑器和固定延迟。JavaScript 重新打开 OSTFP 并独立计算预期 PCM。分别比较连续渲染、重放后的片段、重置后的输出与尾音。本例验证离线 PCM，旁路采用由宿主选择的即时切换。持续回调的耗时和独立 DAW 的行为需要单独验证。

```sh
python sdk/portable-dsp/examples/c-api/check_transport_seek.py PATH_TO_SHARED_LIBRARY examples/sdk --export artifacts/transport-seek
node examples/sdk/check-transport-seek.mjs artifacts/transport-seek
```

[Score](../../../../examples/sdk/transport-seek.ostf) · [输入向量](../../../../examples/sdk/transport-seek-vectors.json) · [原生定位测试](../../../../sdk/portable-dsp/examples/c-api/check_transport_seek.py) · [JavaScript 定位验证](../../../../examples/sdk/check-transport-seek.mjs)

预分配内存的 C++ 堆测试将增益与两个固定延迟组合，处理旁路切换、尾部区块以及在回调外重置后的首个区块。在 Windows x64 上，这些处理区块中的 C++ 内存分配与释放次数均为零。

<a id="tools-acceptance"></a>
## Tools 验收

请先构建 TypeScript SDK，再从仓库根目录运行附属文档编辑检查。检查从发布的示例生成测试资料，并报告预览、保存、重新打开、撤销和并发保存的结果。保留的报告记录 SDK 与宿主的指纹、项目哈希和拒绝原因。

```sh
npm run build --prefix sdk/typescript
python examples/sdk/tools-editing/check_companion_edits.py --artifacts artifacts/tools-companion
python examples/sdk/tools-editing/check_companion_edits.py --verify artifacts/tools-companion
```

参考用例包含带绑定附件的 Production 路由、启用的 Expression，以及在含歌词的乐曲上请求拆分音符。验收检查比较 JSON 请求的含义，并逐字节验证附件与恢复后的项目。

复核命令使用保留的报告和项目文件重新检查编辑结果，无需启动工具或宿主。可以移动记录目录。使用 `--summary`后，复核会以 JSON 返回采集报告的哈希、采集与复核平台以及已验证的数量。

预检时传入宿主与工具的描述符、已记录的选区，以及用户选定目标时项目的准确 SHA-256。报告列出乐曲版本、适用时的包版本、提案修订版 1，以及已准备的输入和请求的标识。项目变更、无法解析选区或运行时撤回能力，都会返回结构化拒绝。成功表示准备完成或可以发起提案请求。宿主仍负责验证响应、应用和撤销。

在请求调整力度、添加音阶或拆分音符之前，参考宿主使用 SDK 的通用包检查。带有绑定附件的简单 Production 路由可以通过检查。如果存在启用的 Expression，会返回文档路径和原因代码 `expression-state` ，且发生在宿主联系工具之前。

拆分音符时，宿主还会在内存中用空提案检查源乐曲和选中的音符。例如，当前写入器要求审查含歌词的乐曲。该检查涵盖源文件和选区限制。实际拆分片段、对扩展的影响和提交时修订是否仍然有效，都在准备应用回复时检查。Python 预检返回自身序列化请求的哈希。

使用同一工具和包含该 Production 路由的 OSTFP，JavaScript 与 Python 参考宿主发出准备好的请求，将音符力度从 100 改为 90，并保存及重新打开乐曲。两者都更新了乐曲与 Production 的绑定，逐字节保留附件，并在撤销时恢复原始 OSTFP 字节。如果依赖需要审查，两个参考宿主都会在联系工具之前停止，返回与只读预检相同的文档路径和原因，并保持项目字节和撤销状态。

```sh
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostf SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostfp SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction --runtime-description CAPTURED_DESCRIPTION.json
```

在 JavaScript 与 Python 参考宿主上使用同一个 Python Tool 运行 Editing Profile 检查。对独立 Core 和 OSTFP 验证源选择、编辑接受与拒绝、应用前记录、保存、重开与宿主管理的撤销。使用启动检查器通过分帧标准 I/O 测试描述符扫描、启动前后能力协商和启动拒绝。 [编辑个人资料](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [双宿主说明](../examples/sdk/tools-editing/README.md) · [发现与交接](../examples/sdk/tools-editing/README.md#reproduce-the-reference-reports)

```sh
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --verify-evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
```

过期预览测试先捕获有效预览，再在应用前保存一项竞争编辑。文件参照宿主报告原件哈希变化，SQLite 宿主报告工程修订变化。两者均拒绝应用、保留竞争版本的工程字节，并维持撤销深度。验证报告保留提议的预览、预览时的工作工程与诊断位置。

SQLite 修订测试在应用前进行两次竞争保存。第一次修改工程，第二次恢复原始字节。存储达到修订 3 后，宿主仍拒绝应用在修订 1 生成的预览。重新打开存储后，可从当前修订生成新预览并应用同一提案，撤销则在修订 5 恢复原始字节。该检查适用于提供持久工程修订的宿主。

```sh
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision --verify
```

<a id="check-a-tools-velocity-proposal-in-a-native-project"></a>
### 在原生工程中核对 Tool 的力度提案

连接脚本把 Core 片段和两个音符 ID 绑定到稳定的原生片段 ID 及 960 PPQ 的快照。使用宿主的原生编辑及撤销 API。写入前，将片段 ID、音符位置、通道、音高和力度与预览快照比较。应用后保存，在新进程中重新打开并再次观测。还需观测撤销，以及应用前修改选区的竞争编辑。保留原生工程与观测快照的哈希。

验证器重新编码协商后的 Editing Profile 请求，并通过 SDK 生成候选。它核对目标力度从 100 到 90、第二个音符保持 96、保存与重开后的数值、撤销及竞争编辑后保留的值。连接脚本覆盖一个限定的音符操作。原生宿主提供工程与撤销，配套脚本负责 OSTF 映射与 Tool 协商。

```text
source.ostf, preview.ostf, preview-working.ostf
description.json, request.json, proposal.json
before.csv, before-apply.csv, applied.csv, reopened.csv, undone.csv, stale.csv, stale-after.csv
before.project, applied.project, undone.project, stale.project, stale-diagnostic.json

CSV line 1: stable native take ID
CSV lines 2–3: start tick,end tick,channel,pitch,velocity
```

```sh
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE --verify-report REPORT.json
python examples/sdk/tools-editing/check_native_velocity_edit.py FIRST_DIRECTORY FIRST_EXE --peer SECOND_DIRECTORY SECOND_EXE
```

双宿主对照要求宿主二进制不同，且原始文件、Tool 描述、请求、提案与预览逐字节一致。分别核对各宿主的原生工程文件和观测音符。若捕获包含 `stale-undone-control.csv`，则拒绝应用后的一次原生撤销必须撤回竞争编辑。

<a id="verify-a-native-note-split-as-one-undoable-edit"></a>
### 验证原生音符分割只需撤销一次

准备独立的编辑提案及编辑前后的音符列表。选中的音符按 960 PPQ 分成两段，Tick 480 到 960 之间保留休止。将两段音符作为一次可撤销的原生操作应用。保存与力度试验相同格式的快照，应用后和重开后记录三个音符，并保留撤销竞争时值编辑后的快照。验证休止、各音符力度、未编辑音符、过期提案拒绝及原始两个音符的恢复。

```sh
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY --prepare
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE --atomicity-control CONTROL_DIRECTORY SECOND_HOST_EXE
```

Windows x64 的 REAPER 7.86 保存并重开后保留分割，一次撤销恢复原状。拒绝过期分割提案时保留了竞争的时值编辑。Transit 0.7.6 使用独立的编辑和添加命令得到相同音符，但首次撤销留下缩短后的音符，第二次才恢复。对照保留中间状态，用于核对一次撤销的验收条件。该示例将 Core 预览传递到原生编辑。

独立宿主也可以在目标之外准备已编辑的片段，再通过一次原生操作替换目标。记录准备前、应用后、重新打开后及编辑会话中撤销后的目标轨道、片段、范围、音符列表和原生撤销历史。替换可能分配新的原生片段 ID。只有片段身份与依赖链接允许替换时，适配器才应采用此路径。

```sh
python examples/sdk/tools-editing/check_native_note_split.py IN_PLACE_CAPTURE FIRST_HOST_EXE --replacement-peer REPLACEMENT_CAPTURE SECOND_HOST_EXE
```

替换证据保留相同的输入、预览和消息字节。记录包含宿主可执行文件身份、各阶段的观察值以及保存的原生工程和宿主日志的摘要。Transit 0.7.6 将另一轨道上准备的片段粘贴到目标，撤销历史只新增一条 Paste。新进程重新打开后保留替换结果，编辑会话中撤销一次可恢复原片段 ID 和两个音符。独立放置的单声道 WAV 保持片段位置，导入后的 Float32 样本与 PCM16 源完全一致。该测试通过桥接将 OSTF 提案传给原生替换与撤销操作。

```text
clip-replacement.json
  hostExecutable, nativeArtifacts
  phases[before, copy, applied, reopened, undone, stale, stale-after, stale-undone]
    ppq, sampleRateHz, undoHistory, canRedo
    target, staged = {trackId, clipId, name, start, end, notes}
    audio = {trackId, clipId, start, end}
stale-diagnostic.json
native-audio.wav, imported-audio.wav
```

使用宿主捕获的工程、轨道和片段 ID，并提供目标或依赖发生变化时随之变化的状态令牌，进行片段替换预检。同时提供当前引用清单与覆盖范围。仅当令牌仍匹配且完整清单未发现依赖时，参考实现才允许替换。宿主必须通过自身事务边界将条件保持到原生写入。能够原子更新依赖引用的宿主可以单独验证该路径。

```text
SELECTION_JSON = {projectId, stateToken, trackId, clipId}
CURRENT_JSON = {projectId, stateToken, trackId, clipId, referenceCoverage, references}
referenceCoverage = complete | partial | unavailable
references[] = {kind, id}
```

```sh
python examples/sdk/tools-editing/preflight_clip_replacement.py SELECTION_JSON CURRENT_JSON
python -m unittest discover -s examples/sdk/tools-editing -p test_preflight_clip_replacement.py
```

在 Transit 测试中，无预检粘贴会留下原来的分组伙伴，而新片段不属于组。预检拒绝已知分组、引用覆盖范围未知，以及预览后新增分组的情况。每次拒绝均维持应用前的片段和撤销历史。

验证保留原生分组的原位拆分时，将 MIDI 目标和一个音频片段放在同一组内。在预览、应用、重开和撤销时记录两个对象的原生 ID、take ID 与组 ID。冲突用例只在预览后更改音频片段所属组。适配器在编辑音符前核对分组。拒绝应用时应保留先发生的分组变更和撤销历史。

```text
group-{before,before-apply,applied,reopened,undone,stale,stale-after,stale-undone}.csv
Each file has two rows: target or peer, item ID, take ID, group ID
group-stale-notes.csv, group-stale-diagnostic.json, group-stale.rpp
audio-{before,applied,reopened,undone}.csv, native-audio.wav
```

```sh
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped
```

Windows x64 的 REAPER 7.86 在保存、用新进程重开以及在编辑会话中执行一次撤销后，均保留目标和音频对象的 ID 与分组。同组的 48 kHz 音频保留了位置和源裁切范围。即使音符仍与原预览相同，也拒绝在分组被先行修改后应用提案。

分组测试可以按需从实际的 Editing Profile VST3 获取提案。DAW 适配器在请求提案之前捕获原生音符、分组和工程变更计数。在编辑路径中调用独立测试进程，该进程与模块协商并返回已验证的音符位置。适配器将当前计数、音符和分组与捕获的选择进行比对，再开启单个撤销块。验证把原生快照与返回的音符位置关联到描述符、请求、提案和二进制的摘要。

```sh
python examples/sdk/tools-editing/check_native_note_split.py PROPOSAL_DIRECTORY --prepare --vst3 PROFILE_LOADER PROFILE_MODULE --selection-folder HOST_SNAPSHOTS
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped --vst3 PROFILE_LOADER PROFILE_MODULE
```

```text
HOST_SNAPSHOTS: selected-notes.csv, selected-group.csv, selected-revision.txt
PROPOSAL_DIRECTORY: source.ostf, preview.ostf, preview-working.ostf, description.json, request.json,
                    proposal.json, split-projection.csv, vst3-selection.json
GROUPED_CAPTURE: all of the above plus the native group evidence,
                 host-transport.txt, before-apply-revision.txt, applied-revision.txt
```

<a id="project-a-bounded-scale-addition-onto-a-native-key-lane"></a>
### 将限定区间的音阶添加映射到宿主调号轨

限定区间的调号示例将一项通过验证的 `edit-scale` 音阶添加映射到宿主现有的调号轨。保存的 48 kHz 原生项目保留前置 C 大调以及区间终点的 G 大调。以 120 BPM、960 PPQ 换算，参考工具的 A 自然小调区间 [480, 960) 对应帧区间 [12,000, 24,000)。Transit 将 A 小调保存在第 12,000 帧，同时保留终点的 G 大调及无关音符。一次原生撤销、重做以及在另一进程重新打开均复现了所测状态。Core 候选作为独立文件保存。适配器拒绝已变化的保存快照、缺少结束调号的范围以及测定映射范围外的音阶。

```sh
python -B examples/sdk/tools-editing/check_bounded_key_projection.py CAPTURE_DIRECTORY
```

两个宿主使用同一请求、同一 Tool 提案和同一已保存的 Core 候选。Transit 将调性写入项目的调性轨，REAPER 7.86 将其写入专用 MIDI take 的调号元数据。保存、撤销、重做和在新进程中重新打开后，两者均保留先前的 C 大调、范围末端的 G 大调以及无关的 MIDI 音符。共用投影逻辑接受适配器声明的精确主音、升降记号和音阶间隔，并拒绝位于音频帧之间的边界。发生并发编辑时，由宿主在提交时检查修订版本。

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE
```

REAPER 参考实现会在启动撤销事务前立即检查项目、原生项目修订号、take ID 和 MIDI 字节。另一项 D 大调编辑会使已批准的 A 小调提案过时。宿主拒绝该提案，并保留先前的编辑和历史。撤销 D 大调编辑会恢复原来的 MIDI 字节，同时推进修订号，因此旧提案仍会被拒绝。重新预览后即可应用并保存，作为一次撤销操作。检查与编辑在宿主线程内连续完成。

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-commit-guard
```

应用已预览的调性编辑需要宿主提供带修订检查的事务。共用辅助函数通过一次宿主回调传入项目 ID、修订号、快照摘要和目标调性。宿主在同一事务内完成比较和提交。提交成功后，辅助函数返回可单独保存的 Core 候选。缺少这项宿主能力时会在发送编辑请求前返回机器可读的拒绝信息。在 Transit 0.7.6 的记录中，普通调性命令忽略附加的预期修订号并覆盖了并发调性变更。受保护的路径保留了该变更及其撤销历史。

```sh
python -B examples/sdk/tools-editing/check_unguarded_key_host.py CAPTURE_DIRECTORY
```

Python 参考实现通过隔离的本地采集目录向 REAPER 发送已预览的调性编辑。原生编辑及撤销推动了修订号，即使调号字节恢复相同，宿主仍拒绝旧预览。新请求以一次撤销步骤提交，并返回新修订号。复现会核对 Python 请求、宿主回执、拒绝后的调号与历史，以及接受后保存并重新打开的 MIDI。该示例覆盖一项有界的 MIDI 调号编辑。

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-bridge
```

向 SDK 验收矩阵传入两个采集目录时，请使用 `--tools-native-key-bridge-evidence`。矩阵保留复现所需的输入，在另一目录验证时会重新核对原生请求和回执。未提供两个采集目录时，此可选检查的结果为 `not-run`.

```sh
python -B examples/sdk/check-sdk-adoption.py OUTPUT --omit-tools --released-handoff-contract --python-site PYTHON_SITE --npm NPM_PACKAGE --tools-native-key-bridge-evidence TRANSIT_CAPTURE REAPER_CAPTURE
python -B examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="discover-an-installed-tool-from-a-native-selection"></a>
### 从原生选择发现已安装的工具

力度参考示例接受原生音符快照和宿主本地配置，其中包含可移植的工具引用、显式搜索根目录和本地批准。扫描描述符，解析保存的版本范围，并通过带帧的标准输入输出协商运行时能力。DAW 适配器在应用暂存提案前重新核对原生选择。原生工程的保存和撤销由 DAW 管理。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE
```

```text
LOCAL_CONFIG = {reference, approval, toolDiscovery: {roots, target}}
SELECTED_NOTES_CSV = take ID on the first row, then start, end, channel, pitch, velocity
CAPTURE = native note and project evidence plus tool-preview, native-history.json,
          after-preview.csv, approval-before.csv, approval-after.csv and changed-package
```

Transit 0.7.6 根据保存的引用从三个描述符中选择已批准的工具，接收提案并通过一次原生编辑把力度从 100 改为 90。新进程读回保存的力度，在编辑会话中撤销一次可恢复为 100。安装包字节改变后，适配器要求先重新取得本地批准才可启动工具。拒绝时原生音符和撤销历史均保持。

工程重开测试从原生工程状态读取可移植工具引用。搜索根目录和批准由本地配置独立提供。从另一目录打开同一已保存工程，并在不同安装根目录发现匹配的工具。适配器在应用、重开和撤销后核对引用。缺少批准时，仍可解析描述符和读取已保存引用，但会拒绝启动工具和原生编辑。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --project-reference EXPORTED_REFERENCE_JSON
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --reopened-reference
```

```text
LOCAL_CONFIG = {approval, toolDiscovery: {roots, target}}
CAPTURE also includes relocated.project, discovery-response.txt, approval-response.txt,
  reference-{saved,before-apply,applied,reopened,undone,approval-before,approval-after}.json,
  approval-{notes,undo}-{before,after}.txt and no-approval/tool-preview
```

<a id="hand-off-a-draft-tool-reference-in-ostfp"></a>
### 通过 OSTFP 移交草案工具引用

交接示例通过实例 ID 读取可选的草案工具引用文档。解析已安装包之前，先核对成员摘要与外层工程 ID。在 Windows x64 上通过两个宿主适配器验证交接。源引用来自已保存的 REAPER 工程。接收方使用包内的原始乐谱以及本地搜索根目录和批准，为 Transit 获取编辑提案。只有不兼容版本时，引用保持未解析，同时保留音符和原生撤销历史。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --ostfp-reference PACKAGE INSTANCE_ID
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff PACKAGE INSTANCE_ID
```

草案伴随文档仍作为可选不透明元数据处理。交接适配器读取归档并针对所选乐谱暂存提案，DAW 应用并保存原生编辑。无论发现结果如何，均保留原 OSTFP、绑定音频、Production 文档和引用字节。

草案包写入器默认在新的 OSTFP 中生成力度编辑候选。它检查输入归档标识和声明的操作，验证与项目关联的引用文档，并通过 SDK 的限定写入器更新乐曲数据及受影响的 Production 绑定。它保留引用和媒体的原始字节。SDK 写入器还会检查其他未知依赖项。若力度没有变化，则返回原始归档的字节。

```sh
python examples/sdk/tools-editing/stage_ostfp_reference_velocity.py SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
node examples/sdk/tools-editing/stage-ostfp-reference-velocity.mjs SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff SOURCE_OSTFP TOOL_INSTANCE --staged-candidate CANDIDATE_OSTFP
```

独立的 Python 和 JavaScript 示例使用相同输入和提案，生成等价的 Manifest，以及逐字节相同的谱面、Production、Tool 引用和素材成员。请分别比较解析后的 Manifest、成员字节和 ZIP 序列化。确认过时的输入摘要、缺失的实例或无关的不透明依赖均不会生成候选文件。每次运行使用新的输出路径。

参考事务会核对检查点的预期修订后保存候选归档。新的 Python 进程重新打开了 JavaScript 生成的候选。已提交修订仍匹配时，撤销会精确恢复原始归档。拒绝过时的撤销请求后，后续已接受的编辑得以保留。

两个候选生成命令也都接受 `--operation split-notes`。两个命令使用相同的已采集选择和提案。宿主可以将保留的 ID 记录在选择的 `newNoteIds` 数组中，顺序与音符拆分写入器的使用顺序一致。SDK 会拒绝冲突或数量有误的 ID。使用相同的 ID 时，即使 ZIP 序列化不同，也可以逐个校验归档成员。原生宿主应用时仍会核对为该宿主生成的候选归档哈希。

外部宿主管理自己的确认、事务和撤销。记录宿主与 Tool 构建、SDK 构建、操作系统、架构、传输方式和配置修订。保留输入、提案、保存结果和撤销证据。音乐内容和字节保留分别比对。格式特定结论用原生适配测试，第三方证据用独立宿主适配器。

宿主可以将完整 OSTFP 嵌入项目，并与原生音符编辑共用一条撤销记录。Windows x64 实验在独立进程中重新打开编辑后和撤销后保存的项目。编辑后的项目包含逐字节相同的候选归档，撤销则精确恢复原始归档和音符。仅嵌入归档发生变化时，适配器也拒绝了过时的预览。在支持硬链接的文件系统上，验证工具可将重新打开的归档导出为新的独立文件。

```sh
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

在采集目录中为每个阶段记录一个 CSV 和一个 OSTFP。文件基名使用 before、applied、reopened-applied、undone、reopened-undone 和 stale。每个 CSV 首行为稳定的原生片段 ID，后续各行依次记录音符开始位置、结束位置、通道、音高和力度。stale 记录须保留竞争归档和原始原生音符。

若 DAW 保存时会丢弃未知项目字段，请将 OSTFP 保留为独立文件。接收端适配器读取已保存的 Tool 引用，获取新的编辑提案，并单独暂存 OSTFP。宿主应用原生音符编辑并管理撤销。验证工具将独立进程重开后的音符与已验证的候选进行比对，然后导出到新文件。宿主撤销后仍可使用原始 OSTFP，导出文件对应通过核对的已保存修订。

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

使用相同的 CSV 格式记录 before、preview-native、applied、reopened-applied、undone 和 reopened-undone。提供 selection.json，并将 Tool 提案和两份预览谱面放入 preview 目录。receipt.json 应记录来源和候选归档的绑定，以及 before、applied 和 undone 的历史列表。

如果应用要求导出对应某个已保存的原生项目，请记录宿主为重新打开观测而读取的确切项目文件。写出独立 OSTFP 之前，提供当前保存的项目和新采集的原生音符快照。

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --record-native-save SAVED_PROJECT > NATIVE_SAVE_JSON
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --require-native-save NATIVE_SAVE_JSON CURRENT_PROJECT CURRENT_NOTES_CSV \
  --export-reopened EXPORTED_OSTFP
```

宿主提供原始保存文件与所采集音符之间的关联。可选检查验证确切的保存文件和当前音符。即使撤销恢复了相同音符，再次保存原生项目也可能改变文件身份。验证器在写出前报告冲突，导出期间的编辑协调由宿主负责。

<a id="replay-independent-daw-save-and-export-evidence"></a>
#### 重放验证独立 DAW 的保存和导出证据

将以下文件放在同一个证据目录中。可移植的选择信息仅包含 operation、mode、target、noteIds、startTick 和 endTick。

| Location | Contents |
| --- | --- |
| Root | source.ostfp、candidate.ostfp、exported.ostfp、native-save.json，以及另存为 preflight.json 的独立导出 archiveEditPreflight 对象 |
| capture/ | 六份原生 CSV 快照、selection.json、receipt.json，以及 preview/ 下的提案和两份乐谱 |
| accepted/ | 观察到的保存项目存为 project.bin，观察到的音符存为 notes.csv |
| notes-changed/ 和 project-changed/ | 对应的 project.bin、notes.csv 和记录导出拒绝的 refusal.json |
| origin.json | 来自录制宿主的版本 1 记录，包含 instanceId、hostBuild、os、architecture 和 hostExecutableSha256 |

```sh
python examples/sdk/tools-editing/replay_native_save_export.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-save-evidence EVIDENCE --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

重放验证重新检查工具提案、记录的原生撤销、重新打开后的音符以及独立 OSTFP 导出的字节一致性。它还重现两类过时保存诊断，并确认被拒绝的用例没有保留导出文件。来源身份来自录制记录。验证使用已安装的 Python SDK，无需启动原 DAW。

要比较两个接收端，请用以下选项传入第二个目录 `--peer`，或将 `--tools-native-save-peer-evidence PEER` 添加到矩阵。两份捕获的重放都必须成功，应记录不同的宿主二进制，并在选择、提案、力度和 OSTFP 字节方面保持一致。各宿主保留各自的原生项目与片段身份。

若宿主仅提供撤销和重做栈顶，可将 historyScope 记录为 observed-native-undo-head-and-redo，并用 redoTop 记录被撤销的编辑。此时 before 最多包含操作前观察到的撤销栈顶。REAPER 和 Transit 的历史视图不同，导出的 OSTFP 字节一致。

参考适配器可在启动 Tool 前要求指定保存模式。可用能力写入本地 archiveEditFeatures 数组。两种模式均要求 edit-transaction。embedded-project 需要 project-owned-ostfp 和 shared-archive-note-undo，standalone-export 需要 standalone-ostfp-export。适配器报告缺失能力，且不会切换模式。声明以接收宿主中验证过的行为为依据。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --archive-preflight PREFLIGHT_JSON --export-reopened EXPORTED_OSTFP
```

预览输出 tool-preview/staged.ostfp 和 tool-preview/archive-edit-preflight.json。导出检查可要求提供 standalone-export 的预检记录，且来源和候选绑定须与编辑记录一致。预检记录保存请求的模式和字节标识。宿主仍负责检查状态是否最新，并执行提交和撤销。

<a id="replay-audited-project-sync-captures"></a>
#### 重放带审计记录的 Project Sync 采集

运行验收示例时启用原生消息导出、存储修订和宿主事务审计。将报告、导出目录和原始宿主日志传给验收矩阵。 [Project Sync 宿主验收示例](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --tools-project-sync-evidence REPORT EXPORTS HOST_LOG
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

验收矩阵保留 Tool 描述符、请求和提案、Project Sync 轨迹、七份 OSTFP 导出文件以及宿主事务日志。重放核对选定的编辑、观察端视图、保存修订、撤销、重做和重新打开，并检查过期、被拒绝及来自已关闭会话的提案。报告记录宿主可执行文件的哈希。评估独立 DAW 时，需要另行核实可执行文件和日志来源。矩阵重放数据，无需宿主可执行文件或插件二进制文件。

通过 `--python-site` 和 `--npm` 为两个矩阵命令指定隔离环境的安装路径，以验证已安装的 SDK。发布工作流已配置为在 Windows 上采集带审计的参考记录，并在 Linux 上复核数据。独立重放命令可要求与采集时相同的源代码提交和检查器。

```sh
python examples/sdk/tools-editing/replay_project_sync_capture.py REPORT EXPORTS HOST_LOG --source-commit COMMIT
```

<a id="publish-project-sync-from-native-daw-transactions"></a>
#### 根据 DAW 原生事务发布 Project Sync 通知

Python 验收驱动使用现有 Project Sync 宿主与客户端处理订阅。后端提供 DAW 自身的编辑、撤销、重做、保存和重新打开操作，并返回原生修订号、嵌入的 OSTFP 以及从所选片段读回的音高和力度。驱动在发布通知之前将原生音符与相应的乐谱核对。每个已保存检查点的存储修订号取自原生保存，与已打开工程的 Project Sync 修订号独立管理。

```mermaid
flowchart LR
  T["VST3 Tool"] -->|"Negotiated velocity proposal"| B["DAW backend"]
  B -->|"Edit, Undo, Redo or reopen"| P["Native notes and embedded OSTFP"]
  P -->|"Observed notes and archive"| H["Project Sync host"]
  H -->|"Revision notice and scoped reply"| E["Editor Tool client"]
  H -->|"Revision notice and scoped reply"| O["Observer Tool client"]
  P -->|"Saved checkpoint"| S["OSTFP export and storage revision"]
```

在 Windows x64 的 REAPER 7.86 中，使用独立 VST3 加载器处理工具消息，使用隔离的 DAW 进程执行原生操作。MIDI 力度和嵌入归档在同一条原生历史记录中修改。撤销恢复两者，重做恢复编辑。新 DAW 进程打开已保存工程。观察者将读取范围缩小到音高后继续收到修订通知。旧范围的回复以及来自旧工程实例的编辑都被拒绝。测试使用 Python 工具客户端读取授权视图，观测了一次串行编辑、撤销和重做序列。

在适配器中调用 `native_project_sync.capture` 时，传入工作 OSTFP 的字节、用例对象和检查器提供的导出目录。驱动中列出了后端方法。重新打开时使用新的实例 ID，并在执行编辑或历史变更的同一个串行操作中检查原生修订号。使用上方的检查命令可以验证导出文件和宿主事务日志。

<a id="replay-a-native-edit-made-after-a-tool-preview"></a>
#### 复核工具预览后发生的 DAW 原生编辑

工程起始力度为 100。工具提议改为 90，但在提交首个提案之前，DAW 独立修改并保存为 75。原生事务收到预览时的修订号并拒绝，诊断代码为 `SDK.STALE_ARTIFACT`。拒绝前后，观测到的音符、内嵌 OSTFP、撤销和重做的栈顶项以及存储修订号一致。新的 VST3 请求读取 75 并提议改为 65。撤销恢复 75，重做恢复 65，新进程也从保存的工程中读到 65。

这个用例中，独立 JavaScript 工具客户端通过标准输入输出仅读取音高，无须 OSTF SDK。即使音高始终为 77，它仍会收到 DAW 在竞争编辑、新提案应用、撤销和重做之后的通知。它拒绝早于所请求修订的回复，并忽略重新打开工程后已退役订阅的消息。被拒绝的编辑不会发出更新。

使用相同 SDK 和独立客户端复核记录。验证器检查两个 VST3 请求和提案、原生修订号、检查点字节，以及仅含音高的消息。这是独立的验收方案。Project Sync 第 5 版跟踪记录保留现有字段。

```sh
python examples/sdk/tools-editing/native_project_conflict.py CAPTURE --observer node examples/sdk/tools-editing/project-sync-pitch-observer.mjs
```

<a id="verify-two-editors-working-from-the-same-revision"></a>
#### 验证从同一修订开始工作的两个编辑器

双编辑器用例通过加载器连接 VST3 工具，通过标准输入输出连接独立的 JavaScript 编辑器。两个工具都基于工程修订 1 准备提案。JavaScript 编辑器只获准操作第一个音符，VST3 工具则接收所选片段中的音符。适配器将每个订阅绑定到客户端通道，并在请求原生编辑前检查操作、音符 ID 和修订号。

```mermaid
sequenceDiagram
  participant A as VST3 Tool
  participant H as DAW adapter
  participant B as JavaScript Tool
  H->>A: Revision 1, selected notes
  H->>B: Revision 1, first note
  Note over A,B: Both prepare a proposal for velocity 100
  B->>H: Apply 75 from revision 1
  H-->>B: Committed native edit, revision 2
  A->>H: Apply 90 from revision 1
  H-->>A: SDK.STALE_ARTIFACT
  H->>A: Refresh revision 2, velocity 75
  A->>H: Apply 65 from revision 2
  H-->>B: Revision 3, refresh to velocity 65
```

在 REAPER 7.86 的采集中，适配器拒绝只读通道的编辑请求，包括借用编辑器订阅 ID 的尝试，也拒绝 JavaScript 编辑器修改第二个音符。过期请求在 Project Sync 侧被拒绝，模拟已经派发的副本在原生修订检查时也被拒绝。撤销回到先接受的 75，重做恢复 65，新 DAW 进程重新打开时也读到 65。旧订阅无法再提交编辑。

VST3 工具还使用当前修订重试了 JavaScript 工具已经提交过的提案 ID。适配器返回 `SDK.IDEMPOTENCY_CONFLICT` ，并未新增原生历史记录。

独立复核检查两条提案消息、权限拒绝记录和原生检查点。指定编辑器命令后，还会重新执行已记录的 JavaScript 消息交换。两项提案可以同时等待提交，DAW 端按顺序处理提交。

```sh
python examples/sdk/tools-editing/native_project_two_editors.py CAPTURE --editor node examples/sdk/tools-editing/project-sync-velocity-editor.mjs
```

要将此用例登记到采用矩阵，请先附上录制时的原生 DAW 可执行文件指纹和构建信息。验证器保留可移植的导出文件、工具消息、编辑客户端的通信记录和原生观测日志。离线复核检查原生提交的拒绝结果、撤销和重做的栈顶项，以及新 DAW 进程读回的工程。摘要分别标明录制宿主和复核运行环境。

```sh
python examples/sdk/tools-editing/replay_native_two_editors.py CAPTURE --host-evidence HOST_EXECUTABLE --host-build "DAW name, version, OS and architecture" --retain EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-two-editors-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="require-a-revision-check-inside-native-apply"></a>
#### 要求在原生 Apply 内检查修订号

嵌入编辑示例可要求将 `native-revision-guard` 写入宿主的 `archiveEditFeatures`中声明。具备该能力的宿主在同一个串行事务中核对期望的工程修订号并更新音符与工程内嵌的 OSTFP。仅支持共用撤销的宿主仍可用现有串行示例。如果准备提案后工程状态可能发生变化，可启用此条件。

传入 `--require-native-revision-guard` 用于准备绑定工程的嵌入编辑预览。如果缺少该能力，适配器在启动工具前返回 `TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE` ，并指出工具实例、能力字段位置和缺失项。预览会保留此要求以便 Apply 再次检查。如果当前修订号不符，则返回 `SDK.STALE_ARTIFACT` 在 `/project/revision`。即使 Apply 预检通过，实际修订比较和提交也由原生事务执行。

限定范围的 Implementation Profile 方案可以声明草案功能 `org.ostf.draft.archive-edit.native-revision-guard.v1`。匹配的声明允许适配器进入运行时核验。现有方案、独立导出以及未要求修订检查的预览保持原有行为。测试中，REAPER 走通了带修订检查的流程；Transit 的公开命令适配器因缺少所需能力，在预览前停止。

使用已发布的 Python SDK 1.0.0 重放记录。请独立审核此文件的 SHA-256： `guarded-apply-capture.json`。记录包含原始和候选 OSTFP、宿主选区、修订绑定以及 Tool 通过带帧的标准输入输出进行的交互。校验会核对单个音符的力度变化、无关成员的字节一致性、Score 与 Production 绑定的更新以及宿主的允许与拒绝决定。还会传入过期修订，确认 Apply 预检返回 `SDK.STALE_ARTIFACT`。 `SDK.STALE_ARTIFACT`.

```sh
python examples/sdk/tools-editing/replay_guarded_archive_apply.py CAPTURE --manifest-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --tools-guarded-archive-apply-evidence CAPTURE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

重放覆盖已记录的预览和 Apply 预检决定。原生提交、撤销与重做需要单独的宿主事务记录。此参考检查使用现有的 SDK 1.0.0 API。

双编辑器适配器将授权绑定到连接时的原生项目实例。如果激活了具有相同修订号的其他实例，应用、撤销和重做会在发送写操作前返回过期诊断。选中音符的力度均未变化时，历史和 Project Sync 修订保持不变。接收 DAW 提交时仍会原子地检查原生修订。

严格录制模式启用 require_instance_guard。接收方实现 mutate_project 时声明 native-project-instance-guard。该方法接收操作、已连接的实例和预期修订，并在执行编辑或历史操作的同一个原生步骤中核对两者。初步读取之后切换项目时，目标项目、归档和历史保持不变。

SQLite 参考宿主展示了独立于插件格式的原子 Apply。使用已有的 OSTFP 写入 API 准备候选内容，再按预期修订替换一个宿主检查点。检查点保存宿主音符、OSTFP 字节以及撤销和重做历史。两个连接在核对相同修订并准备各自的候选内容后竞争提交。只有一次替换成功。另一次请求返回 `SDK.STALE_ARTIFACT` 且不会添加撤销记录。

```sh
python -m unittest discover -s examples/sdk/tools-editing -p test_sqlite_guarded_archive_host.py -v
```

测试还会通过标准输入输出与独立 Tool 进行能力协商，拒绝不匹配的候选内容，并核对撤销、重做和在新进程中重新打开的结果。宿主使用现有的 Python SDK 1.0.0 检查点和打包 API。DAW 适配器需要提供具有相同可观察行为的原生事务。

将参考宿主的修订标记作为不透明值使用。它把检查点修订号绑定到项目标识和数据库的本地位置。复制的数据库可重新打开并保留历史，来自原数据库的待处理提案在副本中失效。所有选定音符的力度均不变时，当前修订和两组历史保持不变。旧检查点仍可读取，并在首次成功写入时分配项目标识。

SDK 采用验收矩阵将此参考测试记录为 `tools-sqlite-revision-guard`，即使完整的 Editing Profile 测试套件由其他任务运行也会执行此项。保存的矩阵记录测试脚本和日志的哈希值，以便移动后校验。若要重现实际运行结果，请使用已安装的 SDK 和双音符 OSTFP 样本重新执行测试。

Project Sync 示例在工程修订保持不变时，将编辑者的授权替换为只读音符的订阅。宿主既拒绝旧订阅排队的编辑，也拒绝通过新订阅写入。工作数据保持原样，不发出变更通知，之前的编辑仍可重做。验收 ZIP 使用两个已安装的 SDK 重复比较。

原生适配器还在可以重做时验证权限替换。在 Windows x64 上，测试比较了每次拒绝前后的 DAW 音符与保存记录，并验证了重做和重新打开后的 OSTFP。可选文件 `project-sync-grant-replacement.json` 将拒绝代码与保存文件的哈希关联。离线验证器仍可读取早期记录。

Windows x64 上的第二个 DAW 通过串行编辑适配器重放同一份提案。两个 DAW 在同一修订上返回了相同的拒绝代码，保留了原生音符和已保存的数据。应用、撤销、重做及重新打开后，OSTFP 均逐字节一致。第二次采集使用保存的提案，并用一条原生撤销记录同时管理音符和归档。适配器在写入前检查权限。实时 Tool 协商和并发编辑下的 DAW 原生事务仍需另行验证。

```sh
python examples/sdk/tools-editing/compare_project_sync_grants.py REFERENCE_CAPTURE PEER_CAPTURE
```

适配器检查预览后，另一个控制进程修改第一个音符。Transit 的未复查对照中，竞争编辑将力度从 90 改为 103，旧命令又将其覆盖为 80。执行一次原生撤销后恢复为 103。发送前重新检查会拒绝已变更的选区。即使力度从 103 恢复为 90，仍会因原生历史已推进而拒绝。两次拒绝均保留音符、历史和已保存的状态。要求 DAW 原子核对修订并执行写入的操作仍被拒绝。

```sh
python examples/sdk/tools-editing/check_native_apply_interleave.py CAPTURE
```

验收 ZIP 可以一起重放交错编辑对照和单独采集的 DAW 原生修订检查。两项试验各自保留原有素材与验证范围。一份记录检查未经复查的覆盖和两次复查拒绝，另一份检查 DAW 内的过期修订拒绝、新提案的应用、撤销、重做和重新打开。

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --native-edit-safety INTERLEAVED_CAPTURE GUARDED_CAPTURE
```

验收 ZIP 可以包含两份原生采集记录与比较工具。离线重放使用随附 SDK 检查清单、保存的事务日志和各保存点。验证环境无需安装这两个 DAW。

第二个 DAW 的适配器还通过带帧标准输入输出启动了独立进程中的 Tool。适配器发现兼容的安装包，核对本地批准，并协商实际可用的操作。适配器为每份提案单独启动一个 Tool 进程，包括撤销后排队的编辑。初始化时撤回操作的 Tool 在收到提案请求前就被拒绝。离线重放会检查通信记录和原生历史。适配器串行执行 DAW 命令，并发编辑仍需由 DAW 在提交时保护修订。

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --project-sync-native-pair REFERENCE_CAPTURE PEER_CAPTURE
# From the extracted bundle:
python -B examples/sdk/replay-adoption-bundle.py
```

原生适配器还在可以重做时验证权限替换。在 Windows x64 上，测试比较了每次拒绝前后的 DAW 音符与保存记录，并验证了重做和重新打开后的 OSTFP。可选文件 `project-sync-grant-replacement.json` 将拒绝代码与保存文件的哈希关联。离线验证器仍可读取早期记录。

参考宿主重新打开 SQLite 项目时，在启动发现的 Tool 之前先将工作副本与检查点核对。即使另一次保存写入了完全相同的字节，也会在初始化和预览阶段检查该修订。过期的导出副本或修订不会改动工作文件或撤销历史。重新打开当前副本后可以继续发现、预览、应用、重载和撤销。

<a id="replay-native-history-with-an-embedded-ostfp"></a>
#### 重放嵌入 OSTFP 的原生历史

对于保存在项目中的压缩包，在同一宿主会话中采集编辑以及宿主的撤销和重做。保存应用、撤销和重做后的状态，并分别在新进程中重新打开。再撤销更改并提交另一项原生编辑，保存并重新打开新的历史分支。原有的重做项应当消失，原生音符和嵌入的 OSTFP 都应保留撤销后的状态。

重放读取 Tool 提案、选择范围、预览及精确的 Apply 绑定。每个阶段都保留原生音符 CSV 和提取的 OSTFP。编辑前、应用、撤销、重做及分支编辑后的原生工程快照以 .bin 保存，并在 origin.json 中记录其哈希和采集宿主标识。history.tsv 的列是阶段、撤销栈顶和重做栈顶。如果宿主提供撤销栈但仅提供一个重做布尔值，请使用版本 1 的 history.json。observations 的六个阶段各自记录从最早到最新的 undo 标签以及布尔值 canRedo。验证器重新计算候选和 Apply 结果，并核对记录的历史及重新打开后的状态。

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

在 Windows x64 的 REAPER 7.86 采集中，编辑将力度从 90 改为 80。撤销恢复了 90 和原始 OSTFP 字节，重做恢复了 80 和候选文件的字节。在撤销后重命名轨道使重做项消失，重新打开后仍保留力度 90 和原始压缩包。

在同一宿主中进行的第二次采集使用 Editing Profile 的 `split-notes` 提案以及 Python SDK 的 `write_ostfp_note_splits` 写入函数。在每四分音符 960 Tick 的示例中，将跨越 0–1920 Tick 的音符拆分为跨越 0–480 和 960–1920 Tick 的两个音符。未参与编辑的音符保持在原位。已保存的工具引用必须明确声明 `split-notes` 為 `note-selection`。复核时逐一比较音符的起止位置、通道、音高和力度，并校验嵌入归档的原始字节。撤销恢复原音符和归档，重做恢复带有间隔的拆分。撤销后进行另一项编辑会清除重做记录。参考示例还会检查归档编辑后是否保留绑定音频和工具设置。

用相同的源 OSTFP、工具实例、选择、提案和预留音符 ID 对照两个宿主的采集记录。每份记录都须独立通过应用和历史复核。对照时会检查各阶段的音符以及候选包的内容。两个宿主生成的 ZIP 哈希可能不同。报告会保留两份历史记录及其可执行文件标识。评估独立实现时，还应核对采集来源。

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py FIRST --peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence FIRST --tools-embedded-history-peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

在 Windows x64 上，Transit 0.7.6 重放了为 REAPER 7.86 记录的 Tool 提案。两个宿主的音符位置、力度和 OSTFP 字节完全一致。在 Transit 中，一次原生撤销同时恢复了音符和归档，重做重新应用了拆分，撤销后重命名轨道则清除了重做。四个新启动的 Transit 进程分别重新打开应用、撤销、重做及分支编辑后的工程，并恢复了预期的音符和归档状态。

Transit 的第一次测试在重新打开时将单个轨道备注截断为 4096 个字符，导致归档数据丢失。成功的采集将私有测试数据分散在 20 个备注字段中。本测试验证已记录提案的重放及串行编辑中的单条原生历史记录。实时 Tool 协商和并发编辑需要单独的宿主证据。

将预览绑定到实际应用操作时，请在采集音符的同时传入宿主项目 ID 和当前修订号。项目 ID 应限定在宿主会话内，修订号应随项目变化而更新。应用前即时采集选择、源归档、候选和宿主能力，并在实际应用提案的宿主事务或串行编辑上下文中比对。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode embedded-project --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode embedded-project --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION
```

检查返回不匹配的字段和 Tool 实例 ID。缺少宿主能力也会阻止应用。通过仅表示对所提供快照的只读核对通过。宿主必须在写入期间维持相同上下文，并负责撤销记录。

适配器可在 Implementation Profile 1.0 中声明任一保存模式。参考声明为嵌入模式使用范围受限的 edit Claim，为独立导出使用范围受限的 write Claim。两者均指定 OSTFP Manifest 2.0.0 和标识具体模式的草案功能 ID。通用 SDK 将范围受限的条件返回为 unknown。适配器在启动 Tool 前核对声明功能、字节上限与依赖，再单独检查宿主的实时状态。

```sh
python examples/sdk/tools-editing/archive_edit_profile.py declare HOST_CONFIG --implementation-id org.example.host --implementation-name "Example Host" --implementation-version 1.0.0
python examples/sdk/tools-editing/archive_edit_profile.py assess PROFILE_JSON --offer standalone-export --mode standalone-export --package-size OSTFP_BYTES
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export --archive-profile-offer PROFILE_JSON standalone-export --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode standalone-export --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION --archive-profile PROFILE_JSON
```

将声明命令输出保存为 PROFILE_JSON。应用时须使用准备候选时完全相同的 Profile 字节。功能 ID 属于草案参考适配器，声明描述宿主选定的行为。它们独立于已安装 SDK 自身返回的能力清单。

使用已安装的 Python 和 JavaScript SDK，从源码目录运行归档编辑验收用例。工具生成输入 OSTFP 和本地测试 Tool，覆盖两种保存模式，比较两个 SDK 的写入结果，并逐字节核对 Tool 引用、WAV 和附件。嵌入示例用新的 SQLite 连接验证保存和撤销。独立示例新建文件并拒绝已有目标。回放还拒绝过时的 Profile 或修订，并在启动 Tool 前拒绝不匹配的 Offer 或缺失能力。

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_archive_edit_acceptance.py CAPTURE_DIRECTORY --verify
```

验证会核对已保留的归档字节，并在临时目录重新运行参考宿主。SDK 采用矩阵在启用 Tools 检查时纳入该项目。用例使用参考存储和采用分帧通信的 Tool 进程。真实 DAW 的兼容性仍需独立验证记录。

在不同操作系统收集结果时，为每次采集指定生成该结果的 Git 提交。环境记录包含操作系统、架构、运行时与两种 SDK 版本，以及测试向量和报告的摘要。比较会验证保留的归档、核对解析后的 Manifest 和其余成员的精确字节。各来源 ZIP 的摘要分别记录，以允许平台相关的 ZIP 头部差异。

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY --source-commit SOURCE_COMMIT
python examples/sdk/tools-editing/compare_archive_edit_acceptance.py --source-commit SOURCE_COMMIT --capture Windows WINDOWS_DIRECTORY --capture Linux LINUX_DIRECTORY --capture Darwin MACOS_DIRECTORY
```

跨运行器的 Tools 任务比较三个采集目录。报告标识参考宿主与存储，各次采集均保留本地证据。

<a id="verify-a-note-split-alongside-bound-ostfp-audio"></a>
### 验证含绑定音频的 OSTFP 音符拆分

参考示例沿用现有 Editing Profile 提案、OSTFP 音符拆分写入接口和原生 Audio Region 定位 API。保存并重开拆分结果时保留 WAV、原样附件、音频通道和源裁切范围。归档变更限于乐谱、Production Session 中的乐谱摘要和清单中受影响的摘要。撤销逐字节恢复原 ZIP。若预览后仅绑定音频发生变化，便拒绝应用过期提案，并在磁盘上保留较新的包。

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify --native NATIVE_CAPTURE HOST_EXE
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify
```

经桥接的 DAW 测试核对同一请求和提案，并分别观察 MIDI 音符与音频片段。应用前、应用后、重开后及撤销后的记录包括采样率、时间线起始帧、不包含的结束帧与源起始帧。在 Windows x64 的 REAPER 7.86 中，四次记录均为 48000、0、11250 和 19。一次撤销恢复原音符。DAW 处理原生 MIDI 和音频定位，参考 SDK 处理 OSTFP 读写。

离线渲染检查使用 48 kHz 工程，从时间线起点渲染 11750 帧单声道 PCM16。保留原生片段两端 10 ms 的淡入淡出。将应用前、应用后和撤销后的渲染，以及源位置偏移一帧的对照，保存在捕获目录下的 audio-renders 中。验证器要求三次渲染的 PCM 完全一致，将淡入淡出之间的样本与源素材比对，并分别检查尾部静音与偏移对照。

```text
NATIVE_CAPTURE/audio-renders/{before,applied,undone,offset-control}.wav
```

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify --native NATIVE_CAPTURE HOST_EXE --rendered-audio
```

Windows 的 C++ 参考加载器可直接从 Editing Profile VST3 测试模块取得同一拆分提案。Python 参考宿主协商已声明的操作、暂存回复，并将事务保存到 SQLite。撤销后重新打开存储时，修订 3 保存的是原 ZIP。若预览后绑定的 WAV 发生变化，重新连接后仍保留先保存的修订 2，过期提案不增加撤销记录。重放会核对加载器和模块的哈希、捕获的提案、另一项目的内容及归档音频。

```sh
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE --verify
```

<a id="match-an-independent-host-transaction-log"></a>
### 核对独立宿主的事务日志

在启动检查器中启用宿主事务审计，同时启用发现和初始化记录。适配器提供 DAW 可执行文件、构建标识、DAW 输出的日志及保留的产物。检查器比较独立 Core 和 OSTFP 的预览、保存、重新打开和撤销，包括发现后的编辑。它对照导出核验编辑请求与提案、预览及保存文件、重新打开的乐谱、恢复的工程与撤销深度。

第 1 版 JSON 日志包含宿主构建标识，并按采集顺序记录每个审计案例。每个案例包含格式、名称、初始化跟踪摘要和四个有序事件。字段定义如下。SHA-256 摘要基于文件或通信记录的原始字节。

```text
format = OSTF-Tools-Editing-Host-Transactions
version = 1
hostBuild
cases[] = {format, case, initializeSha256, events}
events[0] = {stage: preview, requestSha256, proposalSha256, candidateSha256, workingSha256, undoDepth}
events[1] = {stage: save, projectSha256, undoDepth}
events[2] = {stage: reopen, scoreSha256}
events[3] = {stage: undo, workingSha256, undoDepth}
```

```sh
python examples/sdk/tools-editing/check_draft_startup_adapter.py --host-adapter DAW_ADAPTER --host-build DAW_BUILD --require-discovery --require-initialize-trace --require-host-transactions --evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS
python examples/sdk/tools-editing/check_draft_startup_adapter.py --verify-evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS --require-host-transactions
```

审计将提供的日志与已检查的产物进行核对。第三方互操作结果还需要来自独立 DAW 运行的来源证据。请将 DAW 构建标识、可执行文件标识及原生日志与采集结果一同保留。

<a id="stacked-note-instrument-acceptance"></a>
## 同音高叠加的乐器验收

测试乐谱在一条轨道上叠加两个 A4 音符。压力事件指向第一个音符。Python 和 JavaScript 重新打开 OSTFP，比较乐谱原始字节、Visit 的发音区间、压力目标以及 Source Tick 与音频帧的对应。原生预览为每个乐谱 ID 分配独立发音 ID，按本测试的规则把首个音符的压力转换为增益，并分别结束两次发音。试验对比整块及分块输出，验证 PCM 误差和重置后静音。

预检拒绝转换到固定的 MIDI 1.0 通道。它分别报告共用的通道与键号以及压力目标，并提供 Source Tick 和相关 ID。诊断代码用于参考示例。通用转换以及 MPE 和 MIDI 2.0 导出需要各自的能力和路由检查。

[同音高叠加的乐谱](../../../../examples/sdk/stacked-notes.ostf) · [原生乐器试验](../../../../sdk/portable-dsp/examples/c-api/check_instrument_adoption.py) · [JavaScript 比对](../../../../examples/sdk/check-instrument-adoption.mjs)

```sh
python sdk/portable-dsp/examples/c-api/check_instrument_adoption.py PATH_TO_SHARED_LIBRARY examples/sdk/stacked-notes.ostf > instrument.json
node examples/sdk/check-instrument-adoption.mjs instrument.json
```

<a id="clap-note-identity-and-scoped-cancellation"></a>
### CLAP 音符标识与定向取消

独立 CLAP 宿主读取由 SDK Visit 和 MIDI 窗口生成的有限试听计划。示例将 Source Tick 到采样帧的映射放大 256 倍。它将保存的压力值映射为特定音符的 CLAP Volume 比例，并用独立渲染的 Portable DSP 音色声部验证输出。

取消试验在第一个自有音符结束后，用 CLAP 音符 ID 停止第二个自有音符。在相同通道及音高上独立启动的音符持续发声，直至自己的停止时刻。宿主检查 Note End 事件的标识与时刻、最后释放后的静音和不同分块方式的 PCM 一致性。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_CLAP_MODULE --export artifacts/clap-note
```

[构建原生音符 CLAP 乐器](../sdk/portable-dsp/README.md#address-stacked-notes-by-clap-note-id) · [从 SDK 到 CLAP 的验收脚本](../../../../examples/sdk/check-clap-note-adoption.py)

<a id="compare-midi-routes-before-export"></a>
### 导出前比较 MIDI 路径

对含有两个重叠 A4 音符的乐曲运行参考检查。拒绝同一通道的 MIDI 1.0 路径时，JSON 报告会给出事件 ID、源 Tick 和原因。MPE 使用不同的成员通道。MIDI 2.0 UMP 使用不同的音符索引，并报告数据包省略了 OSTF 音符 ID。

```sh
python examples/sdk/check-midi-expression-preflight.py
```

如果所选路径只有一个可用成员通道或索引，报告会指出第二个音符并返回空输出。此离线参考检查在内存中准备数据包。实际接收与发声取决于接收宿主和乐器。

<a id="replay-both-routes-from-the-same-score"></a>
#### 用同一乐曲重放两条路径

请提供本地 FluidSynth 库，以及从 Portable DSP 示例构建的独立 MIDI 2.0 接收器。命令从 OSTFP 重新打开与预检相同的乐曲，并在相同的 48 kHz 帧位置将接受的消息发送给两个接收器。

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER
```

MPE 检查比较有无压力事件时的 PCM，并验证另一声部的字节完全一致。MIDI 2.0 检查与独立计算的波形比较，拒绝缺少复位的输入，并检测音符索引改动。两条路径都会验证重新打开后各自的 PCM 保持一致。接收器采用不同的声音模型。检查范围为离线音频。


<a id="compare-host-delivery-and-retained-captures"></a>
#### 比较宿主投递与留存记录

提供 CLAP 参考宿主及其 MIDI 2.0 模块即可比较处理回调。提供 MPE 隔离和 UMP 对照的捕获目录，可用同一份预检乐曲复核已保存的宿主观测记录。UMP 数据包发生变化时，JSON 会报告位置、帧、目标音符索引以及预期和实际的字序列。

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --clap CLAP_HOST CLAP_MODULE --host-evidence MPE_ISOLATION UMP_CONTRAST
```


<a id="check-a-native-daw-export-against-the-same-audition"></a>
#### 用同一试听素材核对 DAW 导出

请指定包含源 Clip File、两次导出、原生工程文件和适用时的压力对照文件的目录。验证器先确认源文件对应同一试听素材，再比较两次导出。严格模式下，若导出改变了试听内容，命令会返回失败退出状态并输出 JSON 报告。回调投递单独测量。

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --host-export-evidence CAPTURE --require-lossless-host-export
```


<a id="mpe-note-identity-and-channel-reuse"></a>
### MPE 音符标识与通道复用

参考规划器使用宿主提供的 MPE Profile 路由，将重叠的 A4 音符分配到不同 Member Channel。它把指定音符的压力转换为发音通道上的 Channel Pressure。MIDI 接收模拟器检查 Note Off 仅结束对应音符，并在复用通道时检查下一条 Note On 之前压力归零。

Profile 未确认、区域无效、成员通道不足、保存的旧 Upper Zone、表达数据缺少映射，以及针对已释放音符的压力，都会拒绝整个计划并返回目标 ID。涉及有时间位置的事件时也返回 Source Tick。MIDI-CI MPE Profile 将 Manager 放在编号最小的通道，旧 Upper Zone 因此需要单独映射。 [MIDI-CI MPE Profile 规范](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf)

导出文件包括含测试乐谱的 OSTFP 和有序字节记录。JavaScript 重新打开归档并在内存中重放 MIDI 消息。示例采用宿主提供的 Profile 信息。设备协商、实时 MIDI 输入输出和通用 MPE 转换超出本次试验范围。

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption
```

[Python MPE 计划器](../../../../examples/sdk/check-mpe-adoption.py) · [JavaScript MIDI 接收模拟](../../../../examples/sdk/check-mpe-adoption.mjs)

<a id="confirm-the-mpe-route-before-sending-notes"></a>
#### 发送音符前确认 MPE 路径

发起端与参考响应端在本地的不同进程之间交换 MIDI-CI v2 SysEx。开始时已知同一链路上的两个 MUID。发起端检查通道的配置文件列表，查询可用通道数和压力支持，申请一个管理通道和两个成员通道。核对启用广播后，它再定向查询当前分配，确认后才让现有规划器生成音符。

```sh
python examples/sdk/check-mpe-profile-negotiation.py MPE_PLAN --midi-output negotiated.mid
```

示例记录每条请求和回复。若对端错误、不支持压力、区域已启用、缺少报告或分配与请求不同，系统会输出诊断且不生成演奏事件。成功交换生成的 MIDI 与实测重新启用用例所用的字节完全一致。此用例在隔离链路上执行 Discovery 之后的消息。

[协商示例](../../../../examples/sdk/check-mpe-profile-negotiation.py) · [参考响应端](../../../../examples/sdk/mpe-ci-reference-responder.py) · [MIDI-CI v1.2 的配置文件配置](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=39) · [MPE 配置文件配置](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf#page=13)

<a id="check-discovery-and-stop-when-the-route-is-withdrawn"></a>
#### 检查 Discovery，并在路径撤销时停止发送

本地会话示例生成新的 MUID，广播 Discovery，并检查回复地址与返回的 Output Path ID 后再协商 MPE。专用链路必须提供唯一可用的回复。测试端独立验证实际发送的 MIDI 数据包，并可在两个音符开始发声后撤销或调整配置文件。回复丢失、配置撤销或调整、任一 MUID 失效都会停止后续事件。其他通道的报告不会改变计划顺序。

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN
```

会话停止时会报告已发送发音指令且尚未关闭的音符。待处理声部的恢复，以及是否重新发现、协商路径，由宿主决定。本地用例为每个数据包使用传输标记以复现撤销时机。实际 MIDI 传输不会用这种形式确认演奏数据包。

[会话检查](../../../../examples/sdk/check-mpe-ci-session.py) · [MIDI-CI v1.2 的 Discovery 和 MUID 处理](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=27)

<a id="re-establish-a-fresh-route-after-invalidation"></a>
#### 失效后重新建立路径

以恢复模式运行同一条私有链路检查。任一 MUID 失效后立即停止播放。发起端重新 Discovery 前，参考端点必须确认两个仍在发声的音符已清除。失效方使用新 MUID，发起端验证新分配后从头重放。未确认清除或对端继续使用旧 MUID 时禁止重启。

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN --recovery
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

此例中的端点重置是私有测试传输操作。MIDI-CI 失效不要求接收方关闭配置文件。在单独的音频检查中，CLAP 参考宿主播放至同一中断点，并在两个音符均处于发声状态时重置乐器，验证静音及对两条旧 Note Off 的拒绝。从头重放的 PCM 与未中断时逐样本一致。

SDK 分发工作流重用已安装软件包验收生成的 MPE 计划，在 Linux、macOS 和 Windows 上运行私有会话与恢复检查，并将两份报告保存到 MIDI-CI 工作流产物。Windows 还会构建 WinMM 探针，并运行 `portable_dsp_winmm_ci_parser` 这一 CTest。检查使用参考对端和合成 SysEx 帧，无需连接 MIDI 设备。

产物包含计划、测试用 OSTFP 和两份报告。请使用采集记录时的 Python SDK 验证解压后的文件。

```sh
python examples/sdk/check-mpe-ci-session.py CAPTURE/plan --verify CAPTURE/session.json CAPTURE/recovery.json
```

验证器会重新打开 OSTFP，重放保存的 Discovery 与配置文件消息，核对演奏事件、仍按住的音符和 MUID 的变化。对于建立路由或重新开始之前的拒绝，则核对记录的结果代码。JSON 摘要包含乐谱和两份报告的哈希值以及用例数。

分发比较会重新打开 Linux、macOS 和 Windows 的捕获记录。它核对每份记录的文件和源提交，再比较恢复的乐谱和演奏事件顺序。Discovery 使用新的 MUID，因此每份报告保留自己的哈希值。比较摘要包含在分发矩阵产物中。

```sh
python examples/sdk/compare-mpe-ci-captures.py --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

<a id="select-a-windows-midi-connection"></a>
#### 选择 Windows MIDI 连接

构建 Windows 独立目标 `portable_dsp_mpe_winmm_probe`。列出 WinMM 端口并指定其确切名称。试运行会在不打开端口的情况下检查选择。Discovery 打开两个选定端口并发送 MIDI-CI SysEx。要更改专用设备的 MPE 配置文件，请使用单独的启用选项。

```sh
python examples/sdk/check-mpe-ci-winmm.py PROBE --list
python examples/sdk/check-mpe-ci-winmm.py PROBE --dry-run --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --discover --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --enable-profile --input "INPUT PORT" --output "OUTPUT PORT"
```

原生探针在打开端口前再次核对所选名称。它使用有容量上限的 SysEx 缓冲区，并将超时时未完成的消息、格式错误的数据和溢出视为失败。Windows 构建、端口枚举、原生解析器自检和子进程协议均在未打开所选端口的情况下通过。实体设备上的 MIDI-CI Discovery 和配置文件启用仍需使用专用设备验证。

[WinMM 适配器](../../../../examples/sdk/check-mpe-ci-winmm.py) · [WinMM SysEx 输入缓冲区](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midiinaddbuffer) · [WinMM SysEx 输出](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midioutlongmsg)

<a id="compare-an-imported-mpe-midi-file-at-the-clap-input"></a>
#### 在 CLAP 输入端比对导入的 MPE MIDI 文件

使用以下选项构建复音 MIDI 正弦波模块 `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON` 并使用其 CLAP MIDI 输入记录。导入独立播放器示例生成的原始 MIDI，指定观察乐器，保存、重新打开并渲染。检查器先对照重新打开的 OSTFP 方案验证导入的 MIDI 字节，再比较消息顺序、通道与工程绝对帧。JSON 诊断的通道从零开始编号。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sine_poly_clap
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json
```

独立 Windows DAW 的保存工程保留了 MIDI 成员通道 2 和 3。内部路径把捕获的音符和压力消息全部送到通道 1。第二个 Note On 与第一个音符提前发出的 Note Off 同时到达。计划在第 3072 帧的压力消息于第 3075 帧到达通道 1。复音观察模块记录原始压力，不将 MIDI Channel Pressure 转为音频变化。FluidSynth 使用字节完全相同的 MIDI 单独运行时，目标通道的峰值降低，其他通道和压力事件前的区间保持不变。结果仅覆盖两条实测路径，未测试 MIDI-CI 协商。

<a id="replay-the-same-plan-in-a-clap-mpe-instrument"></a>
#### 在 CLAP MPE 乐器中重放同一方案

此 CLAP 乐器使用管理通道 1 和成员通道 2、3。宿主在每个新音符前将压力初始化为零。随后到达的 Channel Pressure 用作该成员正在发声的音符的线性增益。重用通道时启动新的内部声部，先前的声部继续完成释放。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_mpe_clap
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

运行器验证重新打开的 OSTFP，并在指定音频帧准确送出 10 个 MIDI 数据包。Windows x64 的参考测试将 48 kHz 下的 10,240 帧立体声音频与三个分别渲染的声部比较，并检查 257 帧与 509 帧分块结果完全相同、重置发声中的音符后静音，以及拒绝合并通道的处理块。示例宿主保留指定的 MPE 通道分配。使用固定路由，范围不含 MIDI-CI 协商。

要观测 MPE 处理调用，请使用 Windows 的共享 Debug CRT 构建 Portable DSP、CLAP 模块和参考宿主。观测模式先验证能够检测乐器的内存分配和一次同步读取，然后仅测量处理调用，包括拒绝 MIDI 输入的对照。

```sh
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN DEBUG_CLAP_HOST DEBUG_MPE_MODULE --observe-process
```

Windows x64 测试在 48 kHz 下以 257 帧和 509 帧分块，测量了 980 次处理调用。调用期间，共享 Debug CRT 内存分配、释放以及进程 I/O 均为零。校准检测到五次分配、五次释放和一次同步读取。PCM 和重置检查也通过了。音频设备调度、线程等待及未观测的分配器需要单独验证。

用途 `--midi-output performance.mid` 到播放命令，可导出同一组事件并省去 SoundFont 声像控制器。将文件导入 DAW，使用启用追踪的 MPE 乐器，保存并重新打开项目，然后渲染 48 kHz 的 10,240 个立体声帧。可选的 WAV 比对使用独立计算的波形检查 Float32 或未加抖动的 PCM24。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json --without-stereo-pan --reference-instrument-wave RENDER.wav
```

另一个 Windows x64 DAW 在重新打开前后均保留了两个成员通道及全部十个事件的位置。在第 4096 帧，它先发送值为零的 Channel Pressure，再发送前一个音符的 Note Off。该用例要求 Note Off 在前，以保留前一个声部的释音并为下一个声部单独初始化。两份追踪均报告 `mpe-reuse-pressure-before-release`。两次渲染的 PCM 完全一致，与参考波形的首次差异出现在第 4096 帧。

添加 `--reuse-delay-control` 同时应用于 MIDI 导出和接收检查，即可使用单独的对照文件。前一个音符的 Note Off 留在第 4096 帧，下一个音符的初始化和 Note On 则移到第 4097 帧。同一 DAW 在重新打开前后均匹配全部十条消息，PCM 完全一致，与对照波形的最大误差小于 7e-8。对照文件显式采用这一帧的调整。

第二个 DAW 通过显式的 MIDI 事件处理环节通过了未移动帧位置的原始用例。仅针对该用例，处理环节暂缓发出成员通道 2 的零值 Channel Pressure，直至收到下一个数据包。如果下一个包为同一成员通道、同一帧的 A4 Note Off，则先发 Note Off，再发零压力，随后转发下一个 Note On。所有数据包和帧位置都得以保留。两次渲染逐样本一致，与原始参考波形的最大误差小于 7e-8。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid FIRST_TRACE.json --without-stereo-pan --reference-instrument-wave FIRST.wav --after-reopen REOPENED_TRACE.json REOPENED.wav
```

组合检查要求两次捕获均符合原始计划和参考波形，并且解码后的 PCM 完全一致。若宿主移动已保存的帧位置或改变数据包顺序，即使两个渲染彼此一致也会拒绝。对于通用场景，宿主需要明确知道哪条压力消息用于初始化新音符。单独一条零压力消息也可能是对正在发声的音符的有意编辑。

使用 `--state-package STATE.ostfp`时，同一检查器从该 OSTFP 获取参考增益。它要求完全相同的 Score、匹配的 CLAP 乐器 ID，以及通过 Production Session 绑定且哈希匹配的状态。状态解码器只适用于参考乐器。本地移交试验通过桥接将已安装 SDK 读取的不透明字节传入 DAW 原生工程。重新打开后仍保留 0.5 增益，两次渲染均符合该状态的参考波形。以默认增益检查同样的渲染时，检查器予以拒绝。

<a id="recover-the-measured-render-without-the-instrument"></a>
#### 在没有乐器插件时恢复实测渲染

冻结草案可将试听作为混音器前的替换信号移交。发送者为试听时钟生成单独的线性 Score，将用例的音符和压力 Tick 扩展 1024 倍，并将唯一的恒等 Visit 映射为线性播放。原始 Score 和状态包保持不变。暂存立体声 WAV 前，发送者根据已绑定的增益检查捕获的事件顺序和波形。

```sh
python examples/sdk/check-mpe-frozen-handoff.py stage MPE_PLAN STATE.ostfp TRACE.json RENDER.wav HANDOFF
python examples/sdk/check-mpe-frozen-handoff.py receive HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 recovered.wav
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256
```

接收方从获授权的移交记录获取冻结包的 SHA-256，并核对包含 Score 和乐器状态的原始工程快照。接收方在不加载乐器的情况下恢复 WAV，并将状态保留在包内。此示例会拒绝原始快照或范围的更改。已安装的 Python 和 JavaScript SDK 生成了逐字节一致的冻结结果。DAW 在无 FX 的轨道上打开恢复的音频，重新打开前后均渲染了相同的 10,240 帧 PCM。此示例使用冻结草案和 DAW 的音频导入功能。

[Track Freeze 草案](../spec/6.0/TRACK_FREEZE_DRAFT.md) · [Python 移交示例](../../../../examples/sdk/check-mpe-frozen-handoff.py) · [JavaScript 复核](../../../../examples/sdk/check-mpe-frozen-handoff.mjs)

宿主发现匹配的 CLAP 乐器后，暂存解冻候选包，再从恢复后的线性 Score 重新生成 MIDI。示例导出已绑定的乐器状态原始字节和重新生成的 MIDI。结果包保留 Score 和保存的 WAV。乐器 ID 不匹配时拒绝暂存解冻。

```sh
python examples/sdk/check-mpe-frozen-handoff.py unfreeze HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 RESTORED --instrument-id org.ostf.portable-dsp.sine-mpe-reference
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256 RESTORED/unfrozen.ostfp
```

JavaScript 检查复现同一解冻归档。在实测移交中，本地桥接导入重新生成的 MIDI，并借助保持事件顺序的处理环节将保存的状态交给 DAW 中的 CLAP 乐器。重新打开前后，乐器收到的十条消息与原始试听一致，解码后的 PCM 与冻结 WAV 完全一致。检查使用离线渲染。宿主发现、工程变更和撤销由各实现负责。

实时播放时，将试听放在工程中已知的音频帧位置。记录 CLAP 输入，同时以 48 kHz 立体声捕获宿主进程的 WASAPI 回环。检查器按指定的工程位置核对 MIDI 时间，并按首个有信号的采样对齐回环波形。波形对齐不改变 MIDI 的预期时间。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN replay.mid TRACE.json --without-stereo-pan --project-start-frame 12000 --state-package STATE.ostfp --process-loopback RECEIPT.json CAPTURE.f32le
```

安装事件排序环节后，Windows DAW 原样送达十个 MIDI 包，位置均正确。回环捕获未记录间断或时间戳错误，试听信号与 0.5 增益参考波形的最大误差小于 6.4e-9。排序环节不可用时，零压力先于 Note Off 送达，波形比对也失败。此试验测量工程时间下的事件送达和输出 PCM，堆分配与 I/O 由参考宿主另行测量。

要测量回调耗时，请将 `OSTF_CLAP_CALLBACK_TIMING=1` 设在宿主环境中，加载启用追踪的模块，并将 `--require-callback-timing` 传给同一个检查器。观察器测量乐器回调的耗时，包含启用的事件追踪，并在停用时写出测量结果。检查器按实际帧数对调用分组，发现处理错误、观测不完整或超出对应块周期的耗时。

在 48 kHz 下，对同一条保序 DAW 路径分别以实际 144 帧和 1,024 帧的块大小进行测量。第一次运行请求了 128 帧。两次分别观测到 1,438 和 181 次回调，最长耗时为 0.285 ms 和 0.154 ms，且没有回调超过其块周期。两份捕获均匹配全部十条 MIDI 消息，对齐后的 PCM 也完全一致。测量涵盖乐器回调，整个宿主的音频时限和线程等待原因需另外检查。

<a id="render-mpe-member-messages-with-a-standalone-receiver"></a>
#### 使用独立接收器渲染 MPE 成员通道消息

使用已安装的 Portable DSP 构建 C++ 示例。接收器读取成员通道 2 和 3 的 MIDI 字节及绝对音频帧位置。驱动程序使用 SDK 的 Source Tick 时钟，将测试事件间隔扩大 256 倍以便试听。接收器以本地增益规则将通道压力应用于对应声部。接收器不接收持久化的 OSTF 音符 ID。

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=INSTALL
cmake --build BUILD --config Release --target portable_dsp_mpe_members
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption PATH_TO_RECEIVER
```

将 48 kHz 的 2,112 个单声道采样与独立计算的波形比较，最大绝对误差为 2e-7。两种分块输出须完全一致，重置活动声部后须静音。复用前未初始化压力、Note Off 键号错误或多余的 MIDI 字节均须拒绝且不输出音频。使用 `--mpe-receiver PATH_TO_RECEIVER` 将该可选测试记录到验收矩阵。离线接收器复用公开时钟与现有 Portable DSP 示例 API。设备协商和实时 MIDI 传输须另行验证。

[C++ MPE 接收器](../../../../sdk/portable-dsp/examples/standalone/play_mpe_members.cpp) · [验收矩阵执行器](../../../../examples/sdk/check-sdk-adoption.py)

<a id="compare-mpe-playback-in-an-independent-synthesizer"></a>
#### 在独立合成器中比较 MPE 播放

向离线检查提供本地 FluidSynth 共享库。运行器重新打开 OSTFP，核验计划发送的字节，并生成原创正弦波 SoundFont。预设将通道压力映射到衰减，并将两个成员声部置于相反的声像位置。比较有无压力、复用时有无初始化，以及重叠音符发声时的 All Sound Off。

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
python examples/sdk/check-mpe-fluidsynth.py artifacts/mpe-adoption PATH_TO_FLUIDSYNTH_LIBRARY artifacts/mpe-fluidsynth
```

未受影响的通道必须完全一致。释放尾音结束后，在另一成员声部保持相同的条件下，复用通道必须与新发声音符一致。保留旧压力的对照组应持续衰减。报告记录接收器版本、平台、音频帧位置与哈希。测试采用预先配置的离线路由。MIDI-CI 协商与实时传输另行验证。FluidSynth 是拥有独立许可证的可选外部依赖。

[独立接收器检查](../../../../examples/sdk/check-mpe-fluidsynth.py) · [FluidSynth 下载与许可证](https://www.fluidsynth.org/download/) · [SoundFont 规范](https://www.synthfont.com/sfspec24.pdf#page=39)

<a id="capture-mpe-timing-on-a-dedicated-winmm-loopback"></a>
#### 在专用 WinMM 回环上记录 MPE 收发时间

构建 Windows 探测器并列出端口。仅选择专用测试回环上已连接的输入和输出。运行器重新打开同一个 OSTFP，发送已核验的音符与压力字节，并利用 WinMM 驱动程序时间戳核对顺序和时间。默认 25 毫秒是诊断阈值，独立于实时音频处理要求。

```sh
cmake --build BUILD --config Release --target portable_dsp_mpe_winmm_probe
PATH_TO_PROBE --list
python examples/sdk/check-mpe-winmm.py artifacts/mpe-adoption PATH_TO_PROBE artifacts/winmm-mpe.json --dedicated-loopback INPUT_ID OUTPUT_ID
```

报告分别记录计划发送时间、主机发送时间及驱动程序的接收时间区间。区间包含启动调用的测量不确定性及毫秒级时间戳分辨率。数据包缺失、变化或迟到都会使测试失败。本试验核验指定 MPE 路由上的 MIDI 1.0 消息传输。MIDI-CI 协商与音频回调时序需要单独验证。

[采集运行器](../../../../examples/sdk/check-mpe-winmm.py) · [WinMM 驱动程序时间戳](https://learn.microsoft.com/en-us/windows/win32/multimedia/mim-data)

<a id="midi-20-note-index-rotation"></a>
### MIDI 2.0 音符索引轮换

宿主提供专用的 MIDI 2.0 Group 和 Channel，并支持 Pitch 7.9、Per-Note Management 和复音压力。参考实现把 Note Number 用作临时 Note Index，用 Pitch 7.9 属性承载 A4 音高。后触发的音符先停止，其索引被复用时，第一个音符仍发声并保持压力。索引复用前会发送带 Detach 和 Reset 的 Per-Note Management。 [UMP Note Number Rotation 和 Pitch 7.9](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=91) · [MIDI 位缩放](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-115-U_v1-0-2_MIDI%202.0%20Bit%20Scaling%20and%20Resolution.pdf#page=12)

路由未确认、索引不足或压力事件不在目标音符发声区间时，拒绝整个计划。报告指出受影响的对象，并记录原始 UMP 不携带 OSTF 的持久音符 ID。Python 根据保存的 Core 乐谱组包，JavaScript 根据重开的乐谱验证音高、压力和消音。示例使用内存接收器及宿主声明的能力。

```sh
python examples/sdk/check-midi2-note-rotation.py artifacts/ump-note-rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation
```

<a id="render-the-ump-with-the-standalone-receiver"></a>
#### 使用独立接收器渲染 UMP

使用已安装的 Portable DSP 构建独立 C++ 接收器，并将其传给上一步检查。JavaScript 根据重开的乐谱时钟调度 UMP 字，并将素材拉伸 256 倍以便听到三个 A4 音符。C++ 程序只接收两个 UMP 字及其帧位置。Pitch 属性提供频率，Note Index 指定当前声部。此试听将复音压力映射到目标声部的线性增益。

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build BUILD --config Release --target portable_dsp_ump_rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation PATH_TO_RECEIVER
```

检查对比单块和分块处理，并使用独立的正弦计算核对每个采样。它确认重置可停止当前声部，路由错误或缺少 Per-Note Management 的消息在生成音频前被拒绝。此示例使用宿主提供的路由离线运行。

软件包验收流程在每种操作系统上使用已安装的 C++ 软件包构建接收器。比较时核对 SDK、操作系统、架构与可执行文件摘要，并要求各系统的 PCM、重置和拒绝检查均通过。

<a id="replay-the-same-two-notes-through-midi-20"></a>
#### 通过 MIDI 2.0 重放相同的两个音符

试听将未经修改的两个音符的 Core 样本打包为 OSTFP 并重新打开。它使用与 MPE 检查相同的 48 kHz 时钟和试听时间倍率。两条路径均在第 0 和 2400 帧发音，在第 3600 帧对第一个音符施加压力，在第 4800 和 7200 帧停止。MPE 使用两个成员通道，MIDI 2.0 接收端在专用组及通道上使用两个音符索引。持久的 OSTF 音符 ID 保留于乐谱数据中。

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER
```

接收端检查分块结果是否一致及重置后是否静音。验证程序按 MIDI 2.0 的值缩放方式，将 8,000 个单声道样本与独立的正弦波参考比较。重新打开后要求数据包字和 PCM 字节完全一致。缺少 Per-Note Management 时会拒绝输入且不会输出 PCM。将压力移到另一个仍然发声的索引会产生有效的数据流和错误的音频，波形检查能发现该错误。接收端是预先配置路径的离线示例，参考波形计入了与 MPE 的值编码差异。

<a id="exchange-the-audition-as-a-midi-20-clip-file"></a>
#### 通过 MIDI 2.0 Clip File 交换试听数据

导出两个音符，在另一款 MIDI 2.0 Clip File 实现中打开并保存。样本采用每四分音符 24,000 tick 和 120 BPM，因此每个剪辑 tick 对应 48 kHz 下的一帧。检查器确认样本的时间头并按顺序核对每个带时刻的 UMP。压力地址改变时会在播放前报告数据包位置、帧号以及预期的组、通道和音符索引。OSTF 音符 ID 保留于乐谱数据中。 [MIDI Clip File 规范](https://amei.or.jp/midistandardcommittee/MIDI2.0/MIDI2.0-DOCS/M2-116-U_v1-0_MIDI_Clip_File_Specification.pdf)

检查项目时序时请重新生成试听文件。修正后的 Set Tempo 为每四分音符 50,000,000 个单位，每单位 10 纳秒。早期的对照记录保留了文件头写为 1,200 BPM 的剪辑。参考宿主在这些记录中直接使用明确的帧位置。对照记录仍可用于复核该观测，而当前的保存剪辑检查要求使用修正后的时钟。 [UMP Set Tempo](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=63)

如果 DAW 将剪辑导入自己的项目结构，请在保存前导出指定轨道。保存原生项目及配套文件，在新进程中重新打开后再次导出同一轨道。以各文件各自的标记分辨率和速度比较导出的演奏内容。

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2
```

报告分别检查字节一致性、重新打开前后的演奏稳定性，以及能否无损保留源文件。需要保留原始通道语音数据包、时序和试听结束点时，请启用严格无损选项。此检查读取导出文件，覆盖范围为限定的恒定速度试听。

在接受导出的候选文件之前，可添加数据包损失选项。报告会列出 Pitch 7.9 属性的省略、Per-Note Management 的省略或变化，以及通道语音数据包的增减。相同带时序数据包的顺序变化也会报告。每条记录包括数据包或演奏事件位置、精确帧、Group 和 Channel；面向音符的数据包还会给出 Note Index，并附上可获得的源和导出字。采用矩阵对新捕获包含这些诊断，也能继续复核以前的报告。

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2 --packet-losses --require-lossless
```

如需将此观测保留在 SDK 验收证据中，请在 CAPTURE 中存放输入和导出文件，文件名为 `source.midi2`, `before.midi2` 和 `reopened.midi2`。将保存的项目与随附文件放入 `native/` 子目录。如果导出保留两个音符的地址及其按压力事件，请提供 `retargeted.midi2`，即重新打开后导出的副本，只将按压力的 Note Index 改为另一个测试音符。稳定的导出对须通过检查，修改地址的副本须被拒绝。报告记录原生文件标识及交换是否保留了源数据。

如果导出缺少对照所需的地址，可省略更改目标的文件。稳定的导出对仍可记录转换损失。报告和乐器能力查询会说明为什么无法执行地址对照。回调传递另行检查。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --ump-file-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

在 Windows x64 上，独立 DAW 重新打开了转移到新位置的原生项目副本及随附的 MIDI 文件。两次导出都保留了 120 BPM 和相同的演奏内容。导出名称改变了字节。与输入相比，导出使用组 0，省略了两条 Note On 的音高属性，将三个事件位置量化了不到一个 48 kHz 音频帧，并在最后一个 Note Off 结束。只在重新打开后改动压力目标的对照被拒绝。CLAP 交付通过单独的回调流程测量。

Pressure 对照要求两个 Note Index 在事件的同一 Group 和通道上均处于发音状态。路径错误或迟到的 Pressure 无法用于对照，报告会定位该事件的地址和位置。

Run `compare-addressed-ump-boundaries.py` 读取文件采集、未传递对照和两个回调采集。它报告稳定但有损的文件导出、不同分块的参考回调中匹配的七个数据包与相同的 PCM，以及独立宿主的未传递诊断。

用详细损失报告复核同一批文件时，两次导出各出现两处 Per-Note Management 变化和八条新增通道语音数据包。保存与重新打开前后的变化一致。

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip audition.midi2
# Open and save audition.midi2 in another implementation as reopened.midi2.
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2
```

使用 JZZ 1.9.6 和 JZZ-midi-SMF 1.9.9 经两个进程往返后，剪辑字节完全一致。解析后的剪辑交给离线 C++ 接收端，得到相同的样本。将压力数据包改发给另一个发声中的索引后，外部库仍可读取，OSTF 检查器则报告不匹配。此测试覆盖文件交换和离线渲染。 [JZZ-midi-SMF 的 Clip API](https://jazz-soft.net/doc/JZZ/midifile.html)

<a id="send-the-reopened-clip-file-to-a-clap-midi-20-instrument"></a>
#### 将重新打开的 Clip File 发送给 CLAP MIDI 2.0 乐器

参考宿主检查插件的 MIDI 2.0 音符端口，并按每次回调内的偏移发送七个 UMP。在 48 kHz 下，左右输出以及单块和 509 帧分块的 PCM 均一致。样本使用八分之一的输出增益和零时长的起音与释音，以便与独立接收端直接比较。缺少 Per-Note Management 时拒绝输入。压力被发往另一个发声中的索引时，测得的输出会变化。

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_clap
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE
```

Windows 上使用共享 Debug CRT 构建可测量堆和 I/O。校准会观察到模块的分配与释放，以及进程的同步读取。17 次回调内观测到的 CRT 分配、释放和进程 I/O 均为零。证据适用于此参考宿主及输入。第三方 DAW 的原生项目重新打开和实时调度需要单独采集。

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap DEBUG_HOST DEBUG_MODULE --clap-observe
```

<a id="check-the-host-declaration-and-delivered-ump-independently"></a>
#### 分别检查宿主声明和实际接收的 UMP

构建 CLAP 乐器时使用 `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`。在重新打开宿主项目的前后，采集音符端口声明、回调时间、事件和 PCM。将 `OSTF_CLAP_NOTE_TRACE_DIR` 设置为每次采集独立的目录，并启用 `OSTF_CLAP_CALLBACK_TIMING=1` 和 `OSTF_CLAP_CALLBACK_PCM=1`.

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32
```

验证工具分别报告宿主声明和实际投递的事件类型。即使音频回调正在运行，也能检测 UMP 缺失。确认投递要求 UMP 字及顺序、相对传输位置、与实测块边界一致的回调偏移、与参考匹配的 PCM，以及两次运行完全相同的 PCM。混合协议及工程起点矛盾会单独报告。观测到 MIDI 1.0 时，会记录每条消息的字节与回调位置。提供 MIDI 1.0 或原生音符事件的宿主可使用经过单独验证的路径，例如 MPE 示例。

要将两次采集绑定到同一保存工程，请提供 OSTF-ClapMidi2ReopenCapture-1 凭据、宿主程序、插件二进制文件和工程内保存的 Clip File。记录宿主名称、版本、操作系统和架构。使用字节数和 SHA-256 标识文件。在根对象记录工程和两个二进制文件的标识。每次观测记录不同的会话 ID、操作，以及工程、追踪和 PCM 的标识。采集者声明会话和操作，重放验证文件字节及回调记录。

```sh
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --project PROJECT --project-clip-member clips/notes.midi2 --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --capture-receipt capture.json --host-binary HOST --module INSTRUMENT.clap
```

```text
format = OSTF-ClapMidi2ReopenCapture-1
host = {name, version, os, architecture}
project, hostBinary, module = {byteLength, sha256}
observations.before = {sessionId, action: before-save, project, trace, pcm}
observations.reopened = {sessionId, action: opened-saved-project, project, trace, pcm}
```

如果保存的 ZIP 项目内含 MIDI 2.0 Clip File，请根据宿主的项目结构指定该成员的路径。检查器会比较数据包顺序和时序，并报告剪辑字节是否完全相同。提供两组回调记录即可在同一次运行中确认交付。单独运行以下命令只检查已保存的剪辑。

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --project-clip-member clips/notes.midi2
```

可迁移的采集目录包含 capture.json、intent.midi2 和 saved.project，以及 before 与 reopened 子目录中的成对追踪和 PCM 文件。在凭据的 projectClipMember 中填写准确的 ZIP 成员路径。可通过重打开证据选项或 SDK 采用矩阵验证该目录。采集包不包含可执行二进制文件。重放报告会注明是否将记录的标识与另行提供的本地二进制文件进行了核对。

```sh
python examples/sdk/check-addressed-note-ump-capture.py --reopen-evidence CAPTURE --retain RELOCATED
python examples/sdk/check-sdk-adoption.py MATRIX --ump-callback-reopen-evidence RELOCATED
```

```text
CAPTURE/
  capture.json
  intent.midi2
  saved.project
  before/notes-0.json
  before/notes-0.f32
  reopened/notes-0.json
  reopened/notes-0.f32
```

若要端到端验证采集流程，请在两个新进程中使用参考宿主生成两份记录。

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE --capture-reference CAPTURE
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --before CAPTURE/before/notes-0.json CAPTURE/before/notes-0.f32 --reopened CAPTURE/reopened/notes-0.json CAPTURE/reopened/notes-0.f32
```

在 Windows x64 上采集时，REAPER 7.86 在打开已保存项目的前后均加载了 MIDI 2.0 乐器。宿主声明支持 CLAP 音符和 MIDI 1.0。作为对照的 MIDI 文件保留两个音符的发音区间，两阶段各执行数百次回调。仅支持 MIDI 2.0 的乐器两次均未收到 UMP。该观察适用于此宿主版本和路径。

另一个 MIDI 1.0 对照试验在 Windows x64 DAW 的 Null Audio 驱动下使用双协议测试模块。原生工程重新打开前后均记录了一条控制器重置、一条 Note On 和一条 Note Off。宿主没有提供协议声明。两个阶段均观测到 MIDI 1.0 消息，且均未被判定为 MIDI 2.0 投递。输入是宿主原生 MIDI 1.0 片段。从 MIDI 2.0 Clip File 转换需要单独采集验证。

将此对照与未投递测试分开保存。把原生工程保存为 project.native，原始回调跟踪保存为 before.json 和 reopened.json。在 host.json 中记录 native-midi1-control 范围、宿主名称、版本、操作系统、架构、驱动，以及宿主和插件二进制标识、工程和跟踪的准确标识。复核要求同一通道和键号的 MIDI 1.0 Note On 和 Note Off，并核对回调偏移与重开前后的消息字节。音源查询将其作为事件投递观测，并在采集诊断中保留处理拒绝。

```text
host.json
  scope = "native-midi1-control"
  host = {name, version, os, architecture, driver}
  hostBinary, module = {byteLength, sha256}
  savedProject = {byteLength, sha256} of project.native
  observations.before = {byteLength, sha256} of before.json
  observations.reopened = {byteLength, sha256} of reopened.json
```

```sh
python examples/sdk/check-addressed-note-ump-capture.py --midi1-control CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --midi1-callback-control CAPTURE
python examples/sdk/check-instrument-adoption.py MATRIX --operation midi1-independent-callback-control
```

将两组记录同时保存在 SDK 验收矩阵中，以便对照。将 `intent.midi2` 和独立 DAW 的原生项目 `captured.rpp` 放在 CAPTURE 根目录。将每一组 `notes-0.json` 和 `notes-0.f32` 放入下列目录 `reference/before`, `reference/reopened`, `independent/before` 和 `independent/reopened`。参考记录来自两个使用同一片段的新进程。独立 DAW 的两次记录分别在保存前和重新打开后获取。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-ump-contrast-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

两次参考记录都必须匹配数据包顺序和 PCM。两次独立 DAW 记录都必须表明宿主未声明 MIDI 2.0 且未交付 UMP。矩阵还会校验已保存项目和 PCM 文件的标识。此流程以只读方式复核已有记录。在独立 DAW 中验证保存前及重新打开后的原生 UMP 交付仍是单独的验收项。

<a id="check-ump-in-a-host-library-without-a-song-timeline"></a>
#### 在没有歌曲时间线的宿主库中检查 UMP

独立宿主库可用帧偏移量和两个 UMP 字提供测试输入。此检查使用明确已知的渲染起点（默认为零），并比较端口声明、回调偏移量、数据包顺序和 PCM。报告将范围标为单次回调渲染。保存和重新打开请使用成对的项目检查。

一个独立开发的 CLAP 宿主库在 Windows x64 上以 48 kHz 传递了全部七个数据包。509 帧和 257 帧分块生成的 PCM 逐字节相同，且与参考宿主一致。使用库的默认宿主处理器时，验证器保留了数据包和 PCM 证据，并报告 `CLAP_HOST_DIALECT_UNKNOWN`。应用可通过 CLAP 宿主的音符端口扩展声明其支持的 MIDI 2.0 方言。请分别记录该声明和数据包流。

第二次运行中，局部修正宿主绑定后，音符端口扩展在激活过程中返回了 MIDI 2.0 声明。使用同一个插件二进制文件时，两种分块均通过了声明、事件和 PCM 检查。结果适用于此次测试的宿主库构建。DAW 项目恢复和设备输出各有独立的验收测试。

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip intent.midi2
python examples/sdk/check-addressed-note-ump-route.py --write-packets packets.txt
# Use a trace-enabled CLAP build and set OSTF_CLAP_NOTE_TRACE_DIR to CAPTURE.
# Enable OSTF_CLAP_CALLBACK_TIMING=1 and OSTF_CLAP_CALLBACK_PCM=1.
CLAP_HOST CLAP_MODULE --sine-ump-callback-render < packets.txt
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --callback-render CAPTURE/notes-0.json CAPTURE/notes-0.f32
```

<a id="use-one-instrument-with-configured-midi-20-and-mpe-routes"></a>
#### 在同一乐器上使用已配置的 MIDI 2.0 和 MPE 路径

参考乐器在同一端口声明原始 MIDI 和 MIDI 2.0，优先选择 MIDI 2.0。宿主选择可用编码并提供相应路径。MPE 使用成员通道 2 和 3，并发送压力初始化。MIDI 2.0 使用专用组 4、通道 3 和两个音符索引。乐器在重置前只使用一条已配置的路径。若同一块包含发往两条已配置路径的事件，则在更新音频或声部状态前拒绝。

未分配通道上的原始 MIDI 不影响已配置的声部，也不会占用处理预算。未初始化的成员在收到压力初始化前忽略 Note On。MPE 采集报告列出未分配通道上的原始 MIDI，并将被接纳的音符与预期数据包和 PCM 核对。

使用普通 MIDI 1.0 正弦波乐器作为同一输入的发声对照。在 Windows x64 Null Audio 宿主中以 48 kHz、每次回调 512 帧保存并重新打开包含两个重叠 A4 音符的乐段。此宿主在回调中通过通道 1 依次传递两个音符。每次采集时，宿主在播放开始时发送 CC121，接着发送力度为 64 和 96 的音符，在第 2400 帧重新触发，在第 4800 帧发送最后一个 Note Off。普通乐器在保存前和重新打开后输出完全相同的 6000 帧立体声 PCM，包括释音。限定路由的乐器完成了全部回调并保持静音，因为此示例中的通道 1 不属于它的 MPE 成员通道。这里记录的是回调 PCM 和 MIDI 1.0 路由。设备输出和原生 MIDI 2.0 传递另行验收。

使用以下选项构建两个正弦波模块 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`是的设置 `OSTF_CLAP_NOTE_TRACE_DIR` 为每次运行指定一个新目录，并启用 `OSTF_CLAP_CALLBACK_TIMING=1` 和 `OSTF_CLAP_CALLBACK_PCM=1`。传入活动实例的 JSON 跟踪文件，并保留同名的 `.f32` 文件在同一目录。

```sh
python examples/sdk/check-clap-midi1-route-control.py --plain PLAIN_BEFORE.json PLAIN_REOPENED.json --scoped SCOPED_BEFORE.json SCOPED_REOPENED.json
```

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_mpe_clap
python examples/sdk/tools-editing/render_stacked_note_reference.py C_ABI_LIBRARY REFERENCE --no-envelope
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference REFERENCE/expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --require-dual
```

在 Windows x64 的采集中，REAPER 7.86 通过原始 MIDI 端口使用配置好的 MPE 路径。保存前后七条消息一致，8,000 帧立体声与独立 MPE 参考完全一致。同一模块也接收了参考宿主的七个 MIDI 2.0 数据包。每条路径使用与其值编码相匹配的参考。

第二次 REAPER 采集将另一轨道上 MIDI 通道 9 的音符送入同一端口。保存前后报告均标记两个路径外事件，PCM 与原结果一致。参考宿主也在 MIDI 2.0 音符发声时插入 257 条未分配通道上的 MIDI 消息并比较 PCM。Windows 上的独立 CLAP 验证器报告 33 项通过、0 项失败、11 项跳过。

<a id="replay-the-saved-gates-and-pressure-refusal"></a>
#### 复验保存的发音区间和压力拒绝结果

将原始音符和音频记录与原生项目、试听 MIDI 和独立 WAV 参考一起保留。保存通过的比较结果及一个对照，该对照仅将首个音符的压力通道从 2 改为 9，并沿用原始 PCM。复验会独立核对已保存的发音区间、确认通道 9 的独立音符在前后均发音并止音，并检查改变压力地址后不会选用 MPE 路径。

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  before-notes.csv
  after-notes.csv
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  dual-mpe-route.json
  before-retargeted.json
  retargeted-refusal.json
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dual-mpe-isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

验收矩阵验证会从保留的输入重新计算两种结果。项目字节用于识别记录，保存的音符行用于检查发音区间。复验证据时无需启动 DAW。

<a id="bank-and-program-at-a-visit-entry"></a>
### Visit 入口的 Bank 与 Program

素材从 Source Tick 3840 开始播放。在同一逻辑总线和通道上，使用 Program Change 前最后明确排序的 Bank Select MSB 和 LSB。更早 Tick 的事件单独报告，排在 Program Change 之后的 Bank Select 不影响该 Program。

参考宿主按配置的目标准备 MIDI 1.0 的 Bank Select 与 Program Change 消息，或一条带 Bank Valid 的 MIDI 2.0 Program Change 封包。UMP Group 来自宿主映射。两种协议分别使用独立的内存输出进行验收。 [MIDI 2.0 Program Change 规范](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=56)

Bank Select 数据不足、顺序不明确或通道未解析时不生成 Program 消息。即使 OSTF 内的 Program 已确定，宿主没有对应协议的路由时也暂缓生成。仅改变宿主路由的案例重新打开相同的 OSTFP 字节。

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
node examples/sdk/check-midi-entry.mjs artifacts/midi-entry
```

[Python 素材脚本](../../../../examples/sdk/check-midi-entry.py) · [JavaScript 比对](../../../../examples/sdk/check-midi-entry.mjs)

<a id="ostfp-handoff-with-retained-audio"></a>
## 包含保留音频的 OSTFP 交接

参考宿主在原生插件不可用时打开 OSTFP，保持不透明设置的绑定，列出尚未解析的可选外部预设，并将宿主提供的预设数据与已声明摘要对比。预设以通用外部资源声明，验证通过的数据可交付指定的使用方。

参考宿主可验证试听已保存音频所需的交接凭据。需要同时指定 OSTFP 和独立复核的凭据的 SHA-256。私有附属文档 org.example.ostf.handoff-receipt 1.0.0 必须包含已复核的凭据字节。写入新的 WAV 前，宿主仍会检查已保存的数据和请求的 Tick 范围。 [参考宿主验收测试](../../../../examples/sdk/test_ostfp_handoff_preview.py)

使用包含 report.json 的测试目录，在 JavaScript 参考宿主中重新打开同一 OSTFP。指定两个已复核的 SHA-256 和新的 WAV 路径。宿主重新评估必需附属文档，核验保存音频关联的数据，并根据乐曲计算帧边界。可将 WAV 和 PCM 哈希值直接与 Python 结果比较。

```sh
node examples/sdk/check-ostfp-handoff.mjs FIXTURES --reviewed-companion-archive PROJECT.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --export-reviewed-companion-preview NEW.wav
```

将已复核的保留音频应用到参考工程时，请在申请播放批准和应用批准时指定归档 SHA-256。SQLite 宿主将必需附属文档的复核与音频选择保存在同一修订中。新的宿主连接可以重新打开音频及其复核记录。撤消会一并移除选择与复核记录，并保留原始 OSTFP 字节。

示例比较乐谱、Production、DSP 图文档、输入、设置和保留 WAV 的标识，并在解码前检查指定的来源通道和 Tick 范围。输入、图、设置或请求范围发生变化时会在解码 PCM 前拒绝。测试波形为独立创作，和原处理的关系尚未评估。

Python 脚本导出通过检查的 OSTFP、三个修改版和报告。JavaScript 脚本重新打开各文件，独立检查保留资源、路由、设置、预设和已变更的依赖。示例使用固定的 5.4 测试素材和受支持的迁移步骤生成 OSTFP 2.0。 [Python 交接脚本](../../../../examples/sdk/check-ostfp-handoff.py) · [JavaScript 归档检查](../../../../examples/sdk/check-ostfp-handoff.mjs)

成员未通过 SHA-256 校验时，版本验证器同时报告成员路径和错误代码。字节层面的完整性错误没有 JSON Pointer。

如果声明的成员缺失或路径重复声明，预检会报告清单中的路径字段，并在可用时给出素材或文档 ID。原有无效清单错误码保持适用。DAWproject 移交会在写入前拒绝，源归档与已有导出工程均保留。

```sh
python tools/bootstrap_baseline.py
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff --with-missing-members
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff
```

<a id="transfer-instrument-state-between-hosts"></a>
### 在宿主之间传递乐器状态

按插件格式和 ID 查找保存的乐器，再由 OSTFP 读取器读取 Production 绑定的状态。CLAP 参考宿主保存增益为 0.5 的状态，验证脚本将其装入 OSTFP 并在独立进程中恢复。接收方对照预期波形检查 48 kHz 下 64 帧 A4 试听的左右声道，并重新保存相同的状态字节。

乐器缺失、ID 不同或已安装乐器拒绝状态版本时，均保留原始归档。诊断标识乐器、状态成员和 Production 字段。成员摘要不匹配时，SDK 会在打开乐器前拒绝。可用宿主提供的字节验证可选外部预设的摘要。参考宿主保留未映射的 Bank 和 Program，验证外部预设时保留已保存的原生状态。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_poly_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/instrument-transfer
```

[乐器状态测试](../../../../examples/sdk/check-instrument-preset-transfer.py) · [JavaScript 传递验证](../../../../examples/sdk/check-instrument-preset-transfer.mjs)

同一运行器也会测试包含参考乐器序列化状态的必需外部预设。接收端先根据清单核对授权字节，并要求它与保存的原生状态完全相同，再实例化乐器。未提供字节、哈希错误，或虽有声明哈希但与保存状态不同的预设，都会在调用宿主前拒绝。通过验证后，在新进程中从外部字节恢复乐器。可以添加 `--require-external-recall` 到 JavaScript 验证器以要求提供这项证据。

在请求预设前，请保留先前评估记录的归档标识。所选 OSTFP 发生变化时，参考接收端会在启动乐器前于 /originalIdentity/sha256 返回 SDK.STALE_ARTIFACT。对照试验只修改 ZIP 注释，并提供正确的预设。JavaScript 验证器可使用 --require-archive-freshness 要求提供此试验证据。

在独立宿主中，加载经授权的状态后保存原生项目。在新进程中重新打开并保存第二份快照。按宿主格式从两份快照提取乐器状态字节，并在重开前后导出相同区间的 48 kHz 立体声 Float32。再用相同音符和范围导出另一个预设作为对照。验证器将提取的状态与 OSTFP 预设核对，要求两个 PCM 完全一致且对照波形不同。

```sh
python examples/sdk/check-instrument-recall-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET SAVED_PROJECT REOPENED_PROJECT SAVED_STATE REOPENED_STATE RECALLED_WAV REOPENED_WAV CONTROL_WAV --instrument-id CLAP_ID
```

为保留两个独立宿主的离线恢复记录，请将 `source.ostfp`, `preset.bin` 和 `capture.json` 置于证据根目录。两个宿主的文件分别放在 `primary` 和 `peer`中。每个目录包含 `saved-project`, `reopened-project`, `saved-state.bin`, `reopened-state.bin`, `control-state.bin`, `recalled.wav`, `reopened.wav` 和 `control.wav`。在采集记录中填写音源 ID、事件范围以及宿主、音源、项目和对照状态的哈希。验证工具使用开发版 SDK 的预设授权检查，核对提供的状态及从项目提取的状态字节。

```sh
python examples/sdk/check-instrument-recall-capture.py --evidence EVIDENCE --archive-sha256 REVIEWED_SHA256 --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-native-recall-evidence EVIDENCE
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall
```

通过 --archive-sha256 传入先前 OSTFP 审核记录的摘要，可将回放证据绑定到该归档。即使只修改 ZIP 注释，验证器也会在读取原生工程和 PCM 之前拒绝。Transit 和 REAPER 的采集记录均与之前记录的归档标识一致。

JavaScript 验证器使用独立的 SDK 实现来核对已归档的预设和离线 PCM。它在读取预设或宿主采集文件之前验证已审查的 OSTFP。每个宿主重新打开后都必须再现自己原先的 PCM。报告还会给出不同宿主首次出现差异的帧。

```sh
node examples/sdk/check-instrument-recall-capture.mjs EVIDENCE --archive-sha256 REVIEWED_SHA256
```

JavaScript 验证涵盖预设状态恢复以及离线保存和重新打开。音符事件传递、实时执行和物理输出需要各自的验证证据。

分发测试生成双宿主合成采集数据，并使用已安装的 Python wheel 和 npm 包重放。报告包含六个拒绝对照，并用哈希固定测试结果。复现实际 DAW 的观测时，请使用原始采集数据。


查询音源验证记录时，preset-native-state-recall 操作也可指定事先审核的 OSTFP SHA-256。匹配时结果包含原始归档标识。不匹配时，在重新验证宿主采集数据之前返回 SDK.STALE_ARTIFACT。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall --archive-sha256 REVIEWED_SHA256
```

两个独立宿主保存并恢复了同一份 12 字节的已授权 CLAP 状态。每个宿主在新进程中重新打开项目后，其 48 kHz 立体声 Float32 导出的 24,000 帧均保持一致，更换预设则改变了对照导出。两个宿主的音频从第 2,400 帧开始不同，那里出现了第二个同音高的 MIDI 1.0 音符。查询会显示已验证的恢复结果。宿主间 PCM 差异的诊断代码为 `REFERENCE.HOST_PCM_DIFFERS`. [双宿主恢复验证工具](../../../../examples/sdk/check-instrument-recall-capture.py)

要检查同音高重叠，请使用启用跟踪的音源回放保存和重新打开的项目。在 delivery 目录中保存每份 CLAP 音符跟踪及对应的 Float32 WAV，例如 same-channel-primary-saved.json 和 same-channel-primary-saved.wav。案例为 same-channel 或 separate-channels，宿主角色为 primary 或 peer，阶段为 saved 或 reopened。在 delivery/capture.json 中，将跟踪音源的 SHA-256 记录为 instrumentExecutableSha256。验证程序使用 CLAP 的秒时间轴对比重新打开前后的事件和 PCM。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-overlap-delivery
```

编写的两个音符分别覆盖第 0–4,800 帧和第 2,400–7,200 帧。在同一通道的案例中，其中一个宿主在预定位置发送了全部四个事件，且未附带音符 ID。另一个宿主在第 2,400 帧先结束第一个音符再开始第二个音符，并在第 4,800 帧结束第二个音符。重新打开后事件保持一致。分通道的对照中，第一个宿主保留两个音符的时长并分别发送到不同通道。第二个宿主仍将两个音符发送到首个通道并缩短了时长。能力查询分别呈现这些观测与预设恢复结果。

在分实例案例中，将两个音符分别分配给同一音源的两个实例，并向两个实例加载获授权的预设。分别导出混音和独奏对照。在新进程中打开已保存的项目后再次导出混音。将两个宿主的采集结果放在证据包的 split-instances 目录中，并使用 primary 与 peer 作为宿主前缀。

| 每个宿主的文件 | Evidence |
| --- | --- |
| primary-saved-project 和 primary-reopened-project | 由 primary 采集记录中的 savedProjectSha256 和 reopenedProjectSha256 核对的原生项目字节 |
| primary-saved-1.json、primary-saved-1-state.bin，以及实例 2 和重新打开阶段的对应文件 | 每个音源实例的 CLAP 跟踪和提取的预设字节 |
| primary-saved.wav、primary-reopened.wav、primary-solo-first.wav 和 primary-solo-second.wav | 覆盖同一段 48 kHz、24,000 帧的立体声 Float32 混音与独奏导出 |

将 primary 和 peer 的采集记录及 instrumentExecutableSha256 写入 split-instances/capture.json。验证各实例的状态与发音区间、重新打开前后 PCM 的精确匹配，以及独奏叠加的参考波形。两个宿主生成的 24,000 帧混音逐字节一致。每个宿主的混音与独奏叠加之间的 Float32 振幅最大差为 3.73 × 10⁻⁹。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-instances
```

测试对独立音符中的第一个音符施加压力时，使用乐谱定义的位置和值。保存项目并在新进程中打开，记录两个 CLAP 输入、两个音源状态、混音和未选中的独奏。将这些采集文件放在同一证据包内的 split-pressure 目录，沿用 split-instances 的文件名及 capture.json 字段，省略 solo-first 导出。验证器使用未施加压力的独奏，检查第二个独奏保持一致，定位已传递的压力事件，并核对音符剩余时长与释放阶段内的混音。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-pressure
```

在 48 kHz 测试中，乐谱指定于第 3,600 帧向第一个 A4 音符施加数值为 32 的压力。一个宿主在该位置传递了 CLAP Pressure，立体声混音与首个声部增益为 32/127 的参考波形相比，最大绝对误差为 3.73 × 10⁻⁹。另一宿主传递了音符起止事件，跟踪中没有 CLAP Pressure，混音与无压力对照相同。重新打开项目后，两个宿主均复现各自的结果，未受压力影响的独奏与原始参考一致。查询使用诊断代码 `REFERENCE.CLAP_PRESSURE_NOT_DELIVERED` 记录观察到的路径中未传递压力的情况。

当目标音符独占一个实例时，参考正弦波乐器允许在离线处理中将压力转换为输出增益。将压力比例乘以已获授权的预设增益。在 48 kHz 测试中，第 3600 帧之前保持 0.5，此后跳变为 0.5 × 32/127。如果乐谱中的任一其他音符共享该实例，则返回 `REFERENCE.GAIN_TARGET_NOT_ISOLATED` ，并给出两个音符 ID。这项参考试听规则适用于该乐器及其状态结构。

使用检出的 Python SDK 生成离线测试材料。命令输出与宿主采集相同的 OSTFP 和已授权预设、按帧编排的计划，以及根据正弦公式计算的四个立体声 Float32 WAV。计划记录音符起止、力度、目标音符、增益跳变、共享实例的拒绝条件及材料哈希。生成的 WAV 是预期输出。

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE
```

验证单个宿主时，请应用计划，保存项目并重新打开。在生成的目录中将原生项目保存为 saved-project 和 reopened-project。将保存时的记录命名为 saved-first.json 和 saved-second.json，重新打开时采用对应的文件名。按 saved-first-state.bin 的格式保存两个实例、两个阶段的状态字节，并添加 saved.wav、reopened.wav 和 solo-second.wav。在 capture.json 中记录 host、hostVersion、os、architecture、hostExecutableSha256、instrumentExecutableSha256、savedProjectSha256 和 reopenedProjectSha256。验证器重算预期数据，并核对收到的事件和解码后的 PCM。获得其他操作系统的独立采集后可使用比较选项。

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-capture
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-hosts OTHER_CAPTURE
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-captures OTHER_CAPTURE
```

宿主比较会检查两个不同的宿主可执行文件，并允许在同一操作系统上使用相同的乐器构建。Windows x64 的 REAPER 7.86 和 Transit 0.7.6 使用同一个 CLAP 乐器构建，在第 3,600 帧传递了增益跳变。两个宿主分别保存并重新打开各自项目，保留了两个实例的已授权状态。四个立体声导出解码后的全部 24,000 帧均达到字节一致，两份未受影响的独奏也达到字节一致。此结果验证了两个宿主在 Windows 上观察到的离线路径。

构建接收原生音符事件的 CLAP 示例时启用 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` ，并设置 `OSTF_CLAP_PARAMETER_TRACE=1` 进行采集。将对端宿主保存和重新打开的项目、每个阶段的两个状态文件和回调记录、两份混音及第二个独奏保存到 `split-gain`。使用分实例测试的文件名，去掉宿主前缀。在 capture.json 中记录项目和乐器可执行文件的哈希，以及 hostRole、instanceByNote 和 sharedInstanceByNote。将无压力和原生压力对照放入同一证据包。验证器核对收到的增益跳变、状态、未受影响的独奏、重新打开后的 PCM 完全一致性，以及与原生压力输出的容许误差。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain
```

在 Windows x64 的采集中，替代路径在两个阶段均于第 3600 帧传递了 0.12598425 的增益。渲染输出与另一宿主的原生压力渲染之间的最大差值为 3.73 × 10⁻⁹。原生压力查询仍会在对端宿主报告原始的传递缺失。

要跨操作系统比较此离线路径，请使用相同的 OSTFP、预设和 SDK 版本，在各操作系统上独立采集并保留测试矩阵。比较会重放两个证据包，要求使用不同的原生二进制文件，并核对处理路径和对共享实例的拒绝。报告分别给出 PCM 字节是否一致和最大采样误差。若某个采样超出 2⁻²² 的绝对容差，则指出最先受影响的帧和通道。此检查适用于离线渲染。

```sh
python examples/sdk/check-instrument-adoption.py FIRST_MATRIX --compare-isolated-gain SECOND_MATRIX
```

要检查播放时的同一增益变化，请使用以下环境变量开启回调耗时和 PCM 记录 `OSTF_CLAP_CALLBACK_TIMING=1` 和 `OSTF_CLAP_CALLBACK_PCM=1`。在两种回调块大小下，分别通过新进程打开保存和重新加载的项目。在已静音的主通道之前采集两个乐器的输出。将每个乐器的状态字节、回调记录及交错 Float32 输出保存在 `gain-playback`。使用 short-saved、short-reopened、long-saved 和 long-reopened 作为前缀。将项目保存为 PREFIX-project，将每个乐器的文件保存为 PREFIX-N-state.bin、PREFIX-N.json 和 PREFIX-N.f32，其中 N 为 1 或 2。将乐器可执行文件的哈希与每次运行的驱动、采样率、所报告的块大小和最后播放位置记录到 capture.json。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-playback
```

验证器利用收到的事件，将每个乐器的 PCM 与项目时钟对齐。它验证增益跳变，跨播放运行对比每个实例的 12,000 帧，并将两路输出的总和与离线混音比较。在 Windows x64 的 REAPER 7.86 中，48 kHz 下实际观察到 144 和 1,024 帧的块。总和与离线混音的最大差值为 3.73 × 10⁻⁹，所有测得的回调均在本块的音频时长内完成。观察范围是主通道之前的插件回调。内存分配、阻塞式 I/O 和设备输出需要各自的验证证据。

要检查单宿主的播放，请在已验证的离线采集中加入 playback 目录，并在新进程中打开保存及重新打开的同一项目快照。保留 saved-first.json、saved-first.f32，以及第二实例和重新打开阶段的对应文件。在 playback/capture.json 中记录 hostExecutableSha256、instrumentExecutableSha256，以及各阶段的 projectSha256、device 和 observedPositionFrames。若播放位置前进但跟踪与 PCM 为空，则报告 observed-unavailable，并给出阶段与实例 ID。

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-playback
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-playback OTHER_CAPTURE
```

停止播放后，请卸载乐器或打开空项目，并等待跟踪数据写入完成。Transit 的初次采集仅包含空的激活记录。显式卸载乐器后，Transit 0.7.6 在 48 kHz、480 帧回调中记录到了第 3,600 帧的增益跳变。REAPER 7.86 与 Transit 在重新打开项目之前和之后，两路乐器输出的 12,000 帧 PCM 均字节一致。比较范围为乐器回调。

Windows Debug 参考宿主会单独测量独占实例增益路径的回调内存分配、释放和进程 I/O。请使用共享的 MSVC Debug CRT 构建运行时、宿主和 CLAP 乐器。每次测量前，通过对照验证乐器模块内的分配与释放，以及同步读取均能被检测到。测试在处理之外恢复参考预设，并在第 3,600 帧改变输出增益，将结果与按指定比例缩放的原始信号及原生压力渲染进行对比。它要求不同块大小的 PCM 一致，并核对第二个乐器与其未修改的对照。观察范围是参考宿主调用的乐器回调。

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE -DCMAKE_BUILD_TYPE=Debug -DPORTABLE_DSP_CLAP_ISOLATED_GAIN_PROCESS_CHECK=ON
cmake --build CLAP_BUILD --config Debug --target portable_dsp_clap_test portable_dsp_sine_native_clap
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_sine_isolated_gain_process -V
```

要验证主通道和进程输出，请在主通道插入启用跟踪的单位增益 CLAP 插件，用 WASAPI 数据包时钟采集指定宿主 PID。每种播放配置均测试立即起音和提前播放 12,000 帧静音两种情况。后一种情况同时后移两个音符和增益跳变。按照播放证据包的方式保留项目、状态和乐器跟踪。在 gain-master 中给各播放前缀添加 immediate 或 preroll，并添加 PREFIX-master.json、PREFIX-master.f32、PREFIX-process.json 和 PREFIX-process.f32le。在 capture.json 中记录乐器、主通道测量插件和进程采集工具的可执行文件哈希。

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le 48000 --packet-clock --event-wait --announce-ready
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-master
```

验证器先将乐器 PCM 与主通道测量点对比，再利用增益变化后的一段唯一波形对齐进程 PCM，并检查数据包时钟是否覆盖整个区间。在 Windows x64 的 REAPER 7.86 上以 48 kHz 采集时，立即起音的线性淡入只出现在第一个回调块。144 帧和 1,024 帧设置下分别有 143 帧和 1,023 帧不同。加入静音预滚后，保存和重新打开的项目中，全部 24,000 帧字节一致。观察范围到 Windows 进程回环为止。

在重叠音符压力试听中，将两个音符分别路由到同一已恢复 CLAP 乐器的不同实例。将第一个音符的压力发送到其对应实例。参考正弦波乐器使用最后一个有效的 Volume 或 Pressure 值作为线性增益。验证器使用乐谱时钟和测试用的 1,200 倍时间伸展，先核对音符起止和压力地址，再用两次独奏捕获比较 PCM。

```text
CAPTURE/
  saved-project.bin           reopened-project.bin
  saved-first-state.bin      reopened-first-state.bin
  saved-second-state.bin     reopened-second-state.bin
  saved-first-trace.json     reopened-first-trace.json
  saved-second-trace.json    reopened-second-trace.json
  first.wav  second.wav  expressed.wav  reopened.wav
```

```sh
python examples/sdk/check-instrument-pressure-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET CAPTURE --instrument-id CLAP_ID
```

在单实例 MPE 试听中，向 MIDI 传递验证器提供必需预设。验证器使用授权字节重新打开 OSTFP，并与从保存和重开后的原生项目快照提取的状态比较，然后核对两份事件追踪与音频导出。宿主适配过程保留成员通道以及同帧内的释放和初始化顺序。状态比较要求使用同一份 MPE 测试乐谱。

<a id="send-events-in-the-exported-frame-order"></a>
#### 按导出的帧顺序发送事件

示例检查工具从重新打开的测试素材导出有序数据包序列。其中包含 OSTFP 和乐谱的哈希、采样率、试听帧缩放比例，以及每个包的帧位置、音符 ID、用途和 MIDI 字节。宿主适配器按数组顺序在块内相对位置发送数据包。在第 4096 帧依次发送 Note Off、初始通道压力和 Note On。适配器直接遵循数组即可，无需推断零压力的用途或匹配特定音高。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --export-schedule > schedule.json
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json observer.json --ordered-schedule
```

请使用以 UTF-8 重定向程序标准输出的 shell。保留导出的文件，并在导出与验证时使用相同的帧缩放比例。即使观测记录有效，只要改动同一帧内的数据包顺序，检查工具也会拒绝该序列。原有的 Standard MIDI File 模式仍可用。此序列是示例格式，独立于 SDK API 和 OSTF 模式版本。

在 Windows x64 上，一个独立 DAW 在单个 CLAP 实例前放置了小型调度环节，轨道使用静音音频片段且没有导入 MIDI 片段。以 48 kHz 离线渲染，重新打开原生工程前后均送达全部十个数据包。两次渲染的必需预设状态和解码后的立体声 PCM 完全一致，与独立参考波形的最大绝对误差低于 6.46e-8。证据覆盖从第零帧开始的一次连续离线处理。跳转、循环、设备播放和其他插件格式仍需分别验证。

要验证不同的块划分，请启用 `--require-repartition` ，并为同一次运行指定 `--after-reopen TRACE WAV` 和 `--reference-instrument-wave WAV`。检查要求数据包、顺序、工程帧位置及解码后的 PCM 均一致，且至少一个数据包在回调块内的位置确有不同。若两组位置相同，诊断代码为 `mpe-event-block-offsets-unchanged`。若要验证特定块长，请另外检查接收插件记录的回调长度。

同一独立 DAW 为测试关闭了预处理 FX，在实测 256 帧及 480 帧的回调下渲染。工程第 4096 帧的三个数据包在块内的位置从 0 变为 256，顺序保持一致。每种块长在保存和重新打开后各渲染一次，四次的十个数据包和解码后的 PCM 完全一致。测试范围为离线处理。

<a id="rebuild-the-instrument-state-before-a-seek"></a>
#### 跳转前重建乐器状态

要在参考宿主中实现逐样本精确跳转，请先重置乐器，从初始状态按顺序重放数据包，并丢弃目标帧之前的音频。到达目标帧时沿用已建立的乐器状态，并在第一个可听块内发送该帧的数据包。测试在重叠音符与压力变化期间跳至第 3120 帧、在复用通道时跳至第 4096 帧，以及在释放尾音期间跳至第 4301 帧。恢复后的每段立体声音频必须逐样本匹配连续渲染。仅恢复持续音符与当前压力的对照会因振荡器和包络重新启动而产生不同输出。

原生冷启动跳转试验分别观察传输恢复与音符状态重建。在 48 kHz 下，于第 0 至 47999 帧播放 A4，于第 48000 至 71999 帧播放 C5。A4 在第 12000 帧之后仍发声时，向后跳转到该帧。提供实时 CLAP 追踪、立体声进程捕获，以及两份在第 96000 帧结束的 Float32 渲染，分别为连续渲染和从跳转位置冷启动的渲染。验证器在激活时钟和乐曲时钟上对齐起音、跳转处的释音及后续 C5，确认尾音之后静音且其余样本与冷启动渲染一致。该结果记录了持续音未重建的现象，不能单独证明连续声音跳转能力。

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

若要静音预处理，在乐器之后接入信号开关，从乐曲第零帧开始播放。将开关在第零帧设为 0，在指定的开启帧设为 1。将无门控导出保存为 `reference.wav`。将保存的工程命名为 `gated.project`，将离线导出命名为 `gated-bounce.wav` 和 `gated-reopened.wav`，另提供门控实时播放的追踪和进程捕获。验证器分别确定每段波形的开启时刻。要求严格时序时，即使开启后的波形与参考一致，延迟输出也会被拒绝。实测宿主中，混音器静音在块内目标处延迟解除，而 CLAP 信号开关在实时和离线处理中均于指定样本开启。

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --muted-prefix-frame 12001 --gate-module SWITCH_MODULE --require-exact-prefix
```

在双实例切换测试中，将第二份音符片段后移 30025 帧，并保持静音直到对应参考第 12001 帧。在乐曲第 42026 帧的同一个样本关闭旧门并开启新门。缩短旧实例的 A4，使其 Note Off 在第 45000 帧到达。两个实例的 A4 使用相同的本地音符 ID。新实例的 A4 持续到第 78025 帧。

将实时、离线和重开后的立体声 PCM 分别与切换前的连续参考和切换后从新实例参考位置开始的波形比对。将两个实例的追踪与两份离线输出和原生工程一同保留。在第 45000 帧向新发声实例发送 Note Off 的对照无法通过事件和 PCM 检查。此试验在播放中按预定位置切换。循环传输和按执行代次接纳事件另有验收条件。

```sh
python examples/sdk/check-instrument-switch-capture.py CAPTURE_DIRECTORY OUTGOING_TRACE.json INCOMING_TRACE.json HOST_EXE CLAP_MODULE SWITCH_MODULE
```

用同一素材核对原生循环时，启用从乐曲第 12001 帧到第 60001 帧之前的半开区间。从循环起点开始播放并记录三个完整周期。提供宿主的循环声明、实时立体声捕获、CLAP 追踪、连续和冷启动 Float32 导出以及输入工程。验证器在乐曲时钟和激活时钟上检查每次第 48000 帧的 C5 Note On 和回绕处的 Note Off，并报告事件中观察到的循环标志。未重建状态的对照会在回绕后短暂释音，然后静音到下一次 C5，而连续参考在该区间播放 A4。

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

实测宿主的乐曲时钟返回了设置的循环起点，但这些事件未设置 CLAP 循环标志。两次捕获逐样本一致，另一次通过事件验证，但第二周期 PCM 检查失败。PCM 不一致时，验证器报告比较项、周期及首个不同的乐曲帧和捕获帧。

要同时测量乐器输出和进程捕获，请使用启用了追踪的构建，并将 OSTF_CLAP_CALLBACK_PCM 设为 1。通过回调 PCM 选项提供实时事件追踪所指的附带 PCM 文件。参考乐器在激活时预分配 524288 帧立体声空间，在停用时写出交错 Float32 文件。若记录有间隙或达到帧数上限，文件将不完整。验证器分别对照乐器与进程的时钟，并报告观测到差异的位置。

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32
```

第三个测量点使用启用了追踪且增益为 1 的 CLAP Gain Preview，将其作为主轨最后一个效果器。启用回调 PCM 记录后，增益示例会写出独立的混音追踪和附带 PCM。将两份文件及增益模块交给验证器。验证器对同一循环中的乐器输出、主轨插入效果器输出和进程捕获分别对齐并比较。失败时报告对应测量点的首个差异帧。此处测量主轨插入效果器的输出，位于宿主最终输出及捕获路径之前。

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32 --master-tap MIX_TRACE.json MIX.f32 GAIN_MODULE
```

WASAPI 进程捕获也可记录数据包时钟。每行记录已复制 PCM 的起始帧、帧数、标志、报告的设备位置和以 100 纳秒为单位的 QPC 时间戳。验证器在拼接的 PCM 与包时钟上分别比较重复出现的音频标记。用同一时间录制的主轨波形对齐标记后，分别报告主轨未观测区间及收到的 PCM 差异。实测进程环回的设备位置恒定，因此对照使用了 QPC。 [Microsoft GetBuffer 参考](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudiocaptureclient-getbuffer)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --anchor SECOND --anchor-period-frames 48000 --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END
```

<a id="check-master-window-continuity"></a>
##### 检查主输出区间的连续性

使用下方的严格比较，要求完整观测所选主输出区间。命令以失败状态返回，并分别给出未观测帧、PCM 差异和区间内数据包边界的不连续标志的诊断代码。区间之外的启动和收尾行为仍可在包诊断中查看。此检查比较宿主主输出测点与 Windows 进程回环。物理设备输出和宿主调度时限需要分别测量。

```sh
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END --require-continuous-master
```

启用事件等待可使用 WASAPI 缓冲区通知，替代周期轮询。版本 2 记录获取时的原始 QPC 计数、QPC 频率及音频通知次数。验证器在包时钟跳变处比较获取延迟及相邻获取间隔，也支持版本 1 记录。启动与最后读取可能涵盖不同区间，应以相同的歌曲区间进行比较。 [Microsoft SetEventHandle 参考](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudioclient-seteventhandle)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock --event-wait > PACKETS.json
```

进行受控中断试验时，先等待标准错误中的捕获就绪 JSON，再发送播放指令。在发送前和响应后立即记录与就绪行同一时钟上的 Windows QPC 原始值。可选暂停会在复制指定数量的帧之后延迟一次捕获线程，期间不持有数据包缓冲区。记录包含实测暂停的起止时刻。保持主轨测量，并按时钟对照暂停附近的数据包。受控延迟后出现缺口和波形差异，表明延迟读取可在该测试中重现此模式；此前缺乏测量的缺口不能仅凭模式确定成因。

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le --packet-clock --event-wait --announce-ready --pause-drain 85000 120 > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --launch-clock LAUNCH.json
```

```json
{
  "captureReadyQpc": 2201315103845,
  "qpcFrequencyHz": 10000000,
  "playSentQpc": 2201315606747,
  "playReplyQpc": 2201316088780
}
```

```sh
python examples/sdk/check-mpe-clap-playback.py prepared-plan CLAP_HOST MPE_MODULE
```

验证报告记录跳转目标帧以及目标前后不同的块长。其他乐器要精确恢复，必须能重建初始状态，并在重建期间接收全部相关输入。验收范围为参考乐器的离线处理。DAW 交互式跳转、设备播放及较长历史重放的开销需单独验证。

同一参考试验保持 CLAP 实例激活，并将第 4096 帧至第 6500 帧之前的半开区间重新运行三次。每次重启，宿主都递增传输代次并重建乐器状态。事件保留其入队时的传输代次。宿主在将当前块交给 CLAP 之前丢弃旧代次的 Note Off，同时在正确的第 6144 帧发送字节相同的当前代次 MIDI 数据。验证结果记录过期事件代码、音符 ID 和相关帧。三次循环均须匹配连续渲染的同区间 PCM。未过滤的对照中，MIDI 输入接受旧 Note Off，导致持续音符提前释放。本测试覆盖参考宿主中的脚本化离线传输重启。

<a id="prepare-the-next-instrument-instance-ahead-of-a-held-note-loop"></a>
#### 为跨越持续音符的循环提前准备下一乐器实例

加载的 VST3 模块使用两个实例进行参考测试。备用实例以最多113帧的块重建前4000帧的状态。边界前使用活动实例的输出，边界后使用备用实例的输出。切换时宿主使用以下代码拒绝旧 Note Off。 `stale-transport-event`。两路输出与连续播放一致，包括第4800帧和第7200帧的预定消音。若将同一事件作为当前代次传入，首块的左右声道均发生变化。测试离线运行，结果记录在以下字段。 `preparedInstanceSwitch`.

启用下列 CMake 选项可在 VST3 实时处理模式下重复波形比较，并通过 Windows 共享 Debug CRT 进行观测。Portable DSP 必须链接相同的 Debug CRT。指定的 CTest 复查相同采样并报告本用例的独立计数。在 Windows x64 上观测到131次处理调用，其间 CRT 分配和释放均为零，进程 I/O 计数也未增加。校准用的分配和一次读取均被检测到。调用由参考宿主驱动，外部音频设备的时限与整宿主的调度仍需单独测量。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON -DCMAKE_BUILD_TYPE=Debug \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DPortableDSP_DIR="PATH_TO_DEBUG_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Debug
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_prepared_switch_process --output-on-failure -V
```

VST3 重启测试在四个跳转用例中复用同一固定容量队列。测试将第4000帧之前的事件重放到一个已重置的实例。过滤旧的 Note Off 或音符表情后，两路输出均与连续播放一致。在独立对照中，去掉捕获的代次会改变第一个处理块。该测试在 Windows x64 上验证加载的模块和直接运行的乐器。

参考试验分开记录定位请求的播放世代和当前乐器的播放位置。控制侧准备备用 VST3 实例，并提交路由、世代、确切工程帧、处理器槽位和采样率。音频侧仅在块边界采纳匹配且已注册的备用实例。准备超时或提交内容与请求不符时，活动处理器从当前位置继续播放。控制侧收到处理结果后才复用槽位。

在 44.1 和 48 kHz 下，宿主比较拒绝期间连续播放的 512 帧，再切换到目标并将两个声道与同一位置的连续播放进行比较。校验还确认过期请求不会消耗队列中的正确目标，且切换后会拒绝旧世代的消音事件。试验使用独立的原生参考宿主和已加载的 VST3 乐器。

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_ready_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_ready_seek_process --output-on-failure -V
```

多线程参考实现用一条固定容量队列提交控制线程已准备的目标，用另一条返回音频线程的回执。控制线程发布槽位后停止对其写入，直到取到回执。拒绝时返还所提交的槽位，接受时返还原先活跃的槽位，供控制线程重置并准备下一次定位。宿主将控制线程暂停在准备中途，核对当前实例的播放输出，再在两种采样率下分别向前和向后切换。试验的等待点位于音频侧接纳及处理调用之外。

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_threaded_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_threaded_seek_process --output-on-failure -V
```

CLAP 参考宿主可在循环回绕前重建一个单独启用的实例，并用它开始下一轮。宿主在该实例中重放前缀事件，前缀音频不会送往输出。到达边界时拆分输出块、切换至已准备的实例，并将退出的实例用于下一轮准备。排他结束帧上的事件位于循环外。预设保存的状态和按播放位置重建的状态具有不同用途。

同一个播放检查工具在 preparedLoop 中记录该测试。区间从两个音符仍在持续发声的第 3120 帧开始，至第 6143 帧结束。宿主块长为 509 帧，三轮间的两次回绕均发生在块内，各轮的立体声 PCM 均与对应的连续渲染一致。只重置且未处理前缀的实例在循环起点没有声音，因此未通过比对。

工作线程重置候补实例并处理前缀，在两个步骤均成功后交还实例。测试先阻止工作线程开始，检查请求会直接返回而不会取得仍待处理的实例。离线驱动在渲染结束于回绕点的块之前等待准备完成。交接时只检查就绪状态，无需等待。每份报告记录两次工作线程准备中较慢的一次，计时范围为工作线程启动后的重置与前缀处理，不含排队延迟、设备截止时间或独立 DAW 的调度。

下一实例准备延迟时，参考选择逻辑核对已就绪输入的传输路由与代次。优先使用匹配的已准备乐器。其次使用宿主已对确切来源和区间授权的解码 PCM。两者均不匹配时选择静音。接收端将该选择保持到下一次回绕，旧代次迟到的准备结果不会在循环中途接管。

CLAP 参考测试故意在回绕时阻止准备完成。它使用此前验证过的连续 PCM 作为保留来源，无需等待工作线程便再现整个 3024 帧循环，并在下次回绕时使用新准备的状态恢复乐器。若准备结果与 PCM 都已过期，则选择静音。结果记录在 lateLoopFallback 中。若备用音频来自文件，请在回绕前完成加载与校验。本测试验证离线参考宿主中的选择和 PCM。

播放报告还包含 `workerPublication`。工作线程成功完成对备用乐器的最后一次访问后，通过一次性槽位发布世代和下一事件索引。边界处通过 acquire 读取检查槽位；离线测试驱动单独控制线程执行顺序。测试先在保留 PCM 播放期间完成旧请求，再将源区间改为 `[4096, 6500)` ，此时旧结果仍然可用。路由选择新范围经过授权的 PCM。工作线程发布新世代后，已准备好的乐器优先，输出与新范围逐样本一致。示例沿用 Portable DSP ABI 和 OSTFP 格式。独立 DAW 中的发布过程和整个宿主的实时行为仍需单独验证。

播放报告的 `preparedLoopAdmission` 字段追踪第4096帧切换到新实例时延迟到达的 Note Off。生产者保留调度时的代次。固定容量的单生产者单消费者队列在满时拒绝写入。消费者以以下代码拒绝旧事件。 `stale-transport-event` 即使路由、通道和音高相同也会拒绝。边界处的三条当前代次事件保持原顺序，第6144帧的当前 Note Off 正常结束发声。立体声 Float32 PCM 与连续播放完全一致。对照试验去除旧事件的代次后，首个处理块发生变化。参考宿主由离线协调器在渲染调用外安排生产者。回调时限和独立 DAW 集成需另行验证。

<a id="reject-events-from-a-previous-transport-before-adapter-delivery"></a>
#### 在交付给适配器前拒绝旧传输代次的事件

CLAP 和 VST3 参考宿主使用同一个事件接收示例。宿主为接收端启用实例分配本地路由标识，并在路由内管理传输代次。事件入队时记录这两个值。跳转或重启循环时，宿主先递增代次并重建所需音频状态，再发送新代次的事件。迟到的工作保留原始标记。若代次计数无法继续增加而不重复使用标记，应停用该路由标识后再接收更多事件。

示例按原顺序将接受的事件追加到调用方拥有的定长块中。路由不同、代次过旧或尚未开始、容量不足，均不更改块及计数。宿主仍负责事件时序、线程协调、重置、状态重建及满块处理。参考示例要求送出块只有一个写入方，并在各格式转换或交付之前使用相同的接收结果代码。

```text
wrong-transport-route
stale-transport-event
future-transport-event
transport-event-block-full
```

原生测试检查接受的事件保持顺序、拒绝的事件不更改块。两个适配器的报告都记录通用过期事件代码，并将恢复后的 PCM 与连续信号比对。这是宿主侧的 C++ 示例，未增加 SDK 导出接口或 OSTF 文件字段。 [共用的事件接收示例](../../../../sdk/portable-dsp/examples/common/transport_event_admission.hpp)

<a id="verify-event-delivery-across-actual-daw-loop-wraps"></a>
#### 验证实际 DAW 循环回绕时的事件送达

从第零帧开始循环若干次，采集一次 CLAP 启用期间的记录。检查工具使用带循环标志的 CLAP 播放秒时间轴获得曲中位置，并用单调递增的启用帧识别各轮循环。它要求循环之间的间隔与声明一致，并将每个完整循环与有序事件序列比对。诊断区分循环次数、边界间距和数据包不匹配。普通连续捕获检查仍排除循环传输。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json loop-trace.json \
  --ordered-schedule --loop-cycles 16384 3
```

在 Windows x64 的独立 DAW 测试中，播放循环覆盖了完整的 MPE 乐句及其释放尾音。48 kHz、实测 1024 帧回调下捕获的三轮循环每轮都送达了十个数据包。宿主的调度环节每轮丢弃一个人工添加的旧代次 Note Off。未过滤的对照每轮送达十一个包，因此未通过。乐器之后的门控使输出静音。本测试覆盖实际播放中完整乐句回绕时的事件送达。逐样本音频一致性与回绕跨越持续音符时的重建需单独验证。

<a id="check-whether-a-loop-boundary-needs-instrument-reconstruction"></a>
#### 检查循环边界是否需要重建乐器状态

发送有序事件序列之前，请用试听帧指定起始帧、不纳入循环的结束帧及接收乐器的释放尾音长度。正弦波参考乐器在 48 kHz 下的释放长度为 480 帧。不确定时使用 unknown。返回 ready 表示按给定序列和声明的尾音长度，循环的两个边界均没有延续中的声音。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 0 16384 480
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 3120 6144 480
```

检查以处理边界帧上的事件之前的乐器状态为准。排他结束帧上的 Note Off 位于循环外。拒绝时返回边界、音符 ID、起音帧和释放帧，并区分持续发音、剩余尾音与未知尾音。若边界需要之前的状态，请移动边界，或使用能显式重建乐器状态的宿主路径。参考用例中，以第 8671 帧为结束仍与最后的释放区间相交，以第 8672 帧为结束则完整包含该区间。此检查读取已经验证的 OSTFP 计划，在调用乐器之前返回诊断。范围为该 MPE 序列及声明的释放尾音。

<a id="recover-a-rendered-loop-window-when-the-instrument-is-unavailable"></a>
#### 在乐器不可用时提取已渲染的循环区间

使用 MPE 交接示例中绑定的全轨冻结及经授权的冻结包哈希。接收端先核对原始快照和冻结绑定，再写出指定半开区间的 WAV。整数 PCM 直接复制，采样率、位深和通道布局均保持不变。报告将输入与输出哈希和确切的源帧区间绑定。两个 OSTFP 文件均保留原有乐谱、乐器状态及完整冻结音频。

```sh
python examples/sdk/check-mpe-frozen-handoff.py receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window.wav --start-frame 3120 --end-frame 6144

node examples/sdk/check-mpe-frozen-handoff.mjs receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window-js.wav --start-frame 3120 --end-frame 6144
```

实测区间从两个音符持续发声的位置开始，包含 48 kHz 下的 3024 个立体声帧。其 PCM 与先将乐器状态重建至第 3119 帧、再打开输出的渲染一致。独立 DAW 在无插件、无淡入淡出的音轨上将片段连续放置三次。重新打开前后离线渲染均精确重现预期的 9072 帧。此示例使用明确标注源位置的备用音频。循环边界上的实时乐器重置尚未测试。

使用已安装 Python 和 JavaScript SDK 的示例，在实测 PCM24 区间和独立 PCM16 测试素材上得到了完全相同的 WAV 与核验报告。JavaScript 示例重用仓库中的冻结草案读取器与有界 PCM 检查工具。两种示例均拒绝不可信的冻结哈希、已修改的源快照、超出保留渲染范围的区间以及已存在的输出路径。

检查接收 DAW 的导出时，请在该导出的帧时钟中声明素材的位置。工具重新打开源区间并验证授权，在该位置逐样本核对，同时要求其外部为完全静音。误差上限需明确指定，以接收 WAV 的最低有效位为单位。默认要求无损数值提升至共同尺度后 PCM 精确一致。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 12000 --max-error-lsb 1
```

第二个独立 DAW 使用相对媒体路径，在可移植工程中逐字节保留了原始 PCM24 WAV。保存前、重新打开后及迁移包后导出的 PCM16 完全一致，非静音仅出现在第 12000 至 15023 帧。按声明位置比较时，三个结果的峰值误差均超过 PCM16 的 121 个最低有效位，因而未通过源音频保真检查。将内部区间平移一帧进行分析时误差更小，但验证工具使用原有声明位置。保存包的媒体完整性与重复渲染的一致性分别得到验证。

<a id="compare-a-prepared-instrument-retained-pcm-and-a-second-prepared-instrument"></a>
#### 对照已准备乐器、保留 PCM 与第二个已准备乐器

独立 DAW 在同一帧时钟上渲染三个相邻区间。首尾区间使用从同一乐器状态恢复并分别准备的两个 CLAP 实例，中间区间使用已获授权的冻结 PCM。两个乐器都在各自输出区间之前处理了前缀。第一乐器从第 3120 帧输出，保留音频从第 6144 帧输出，第二乐器从第 9168 帧输出。保存的工程明确包含这套路由安排。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3
```

检查工具在各自的预定帧分别核对每次重复。重新打开前后，9072 帧 PCM24 均与获授权区间重复三次的结果完全一致，首段之前为静音。只替换中段首帧的对照在第二次重复时未通过。这项测试测量 DAW 内预先安排的离线交接。实时回调中发现准备线程延迟时自动选择备用音频，仍需单独验证。

<a id="verify-readiness-based-routing-during-live-playback"></a>
#### 验证实时播放时根据就绪状态选择路由

在 Windows x64 DAW 中以 48 kHz 和 1024 帧回调播放，测试信号表明第二个 CLAP 乐器是否就绪。路由器在第 3120 帧选择第一个乐器，在第 6144 帧选择经授权的保留 PCM。就绪信号于第 8000 帧到达，路由器继续使用保留 PCM，直至第 9168 帧切换到第二个乐器。分别记录路由选择和静音前的音频。测试信号模拟工作线程的就绪状态。该 DAW 中的实际状态发布和截止时间仍待验证。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625
```

采集 48 kHz、立体声交错的小端序原始 Float32。文件没有头部，宿主需另外记录采样率。验证器要求声明范围外静音，并按区间计算相对于满刻度的绝对误差。保留 PCM 的区间完全一致。两个乐器区间相对于经授权的 PCM24 的峰值误差均为 5.960464477539063e-8。原有整数 WAV 比较沿用采集量化单位 LSB 和报告字段。

如需对保留 PCM 区间要求完全一致，同时允许前后乐器区间有少量舍入误差，可使用下方从 1 开始编号的选项。验证器会报告失败区间及其起始帧。该选项同样适用于整数 WAV 采集。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625 \
  --require-exact-pass 2
```

另一项实时播放测试让工作线程先用备用 CLAP 乐器处理源的前 3120 帧，再发布就绪状态。第 6144 帧切换到保留 PCM；区间中途收到就绪通知时继续保持路由，至第 9168 帧切换到已准备的乐器。144 帧和 1024 帧两种运行的中间区间均完全一致，乐器区间相对于经授权 PCM24 的峰值误差为 5.960464477539063e-8。测试乐器的回调峰值分别为 13.1 和 60.1 微秒，未观察到时间线缺口或回调超出块周期。

对照运行中，工作线程在第 9168 帧之后才发布就绪。第三个区间没有经过授权的备用音频，因此整个区间输出静音，波形比较仅拒绝该区间。音频在输出静音之前采集，回调计时覆盖测试乐器。物理输出、整个宿主的截止时间和另一实时宿主尚待验证。

使用以下命令复核工作线程案例。工作线程观测使用一个 JSON 对象，路由观测使用包含整数帧和路由名称的对象数组。第3120帧记录活动路由，第6144和9000帧记录保留音频路由，第9168帧记录已准备路由。提供第0至12191帧的静音前立体声 Float32 捕获。延迟对照在第9168帧记录静音并启用延迟对照选项。工具对照 OSTFP 授权音频、就绪时间、路由与 PCM，并报告校验文件的哈希。路由覆盖记录的帧，回调计数覆盖测试乐器。

```json
[
  {"frame": 3120, "route": "live"},
  {"frame": 6144, "route": "retained"},
  {"frame": 9000, "route": "retained"},
  {"frame": 9168, "route": "prepared"}
]
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256
```

比较旧 Note Off 时，构建可选 CLAP 目标，并使用可路由两路立体声输出的宿主。第一路为已准备的乐器，第二路为就绪标记。按上述流程使用第一段实时音频与第二段保留音频，就绪时在第9168帧切换。使用相同宿主设置录制正常代次检查与仅测试用覆盖两个版本，并为每次录制指定新的 JSON 记录。校验比较旧代次与当前代次、路由观测以及每声道 PCM 首个差异。Windows x64 对照的两个声道都从第9168帧的准入点出现差异。

```sh
cmake -S sdk/portable-dsp/examples/clap -B build/clap -DPORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST=ON \
  -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/clap --config Release --target portable_dsp_worker_handoff_clap
```

```text
OSTF_WORKER_RECEIPT=worker.json
OSTF_WORKER_UNFILTERED_RELEASE=1
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le
```

若要在乐器外验证准入，请启用以下外部输入模式，并在测试模块前加入宿主侧 MIDI 处理。在第9168帧将记录的代次1与活动代次3比较。过滤版本不发送事件，对照在同一帧发送 Note Off 的三个字节129、69和0。各自将阶段设置和路由保存到宿主工程中，并分别记录宿主判定与插件接收。独立 Windows x64 宿主的过滤版本接收0条，对照在第9168帧接收1条。分别在新进程重新打开工程后，两个结果都与各自原 PCM 逐字节一致。测试使用宿主侧试验阶段和固定测试调度。

```text
OSTF_WORKER_EXTERNAL_RELEASE=1
```

```json
{"admissionFrame":9168,"blockStartFrame":8192,"sampleOffset":976,"queuedGeneration":1,"activeGeneration":3,"forwarded":false}
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le \
  --host-decisions decision.json control-decision.json
```

<a id="verify-a-muted-reconstruction-in-a-daw"></a>
#### 在 DAW 中验证静音重建

从第零帧开始渲染同一个有序事件序列两次。第二次保持输入事件及乐器处理运行，并在目标帧之前将乐器下游的输出静音。目标帧本身应保留在可听部分。检查工具比较两份完整事件记录，要求第二份 WAV 在目标帧前为精确的数字静音，并从目标帧起比对解码 PCM。以下示例使用第 3120 帧，其他场景请输入第二次渲染使用的目标帧。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json continuous-trace.json \
  --ordered-schedule --without-stereo-pan --reference-instrument-wave continuous.wav \
  --after-reopen muted-trace.json muted.wav --muted-prefix-frames 3120
```

若测试使用必需预设，请另外使用下文的选项提供 OSTFP、已获授权的外部预设，以及从两份工程快照提取的原生状态。在 Windows x64 独立 DAW 试验中，恢复后的单个 CLAP 实例在未导入 MIDI 片段的情况下接收了十个数据包。第 3120、4096 和 4301 帧三个目标的前段均为静音，后续音频与连续渲染完全一致。未静音以及静音边界延迟一帧的对照均被拒绝。本流程从第零帧开始离线渲染。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN IMPORTED_MIDI SAVED_TRACE --without-stereo-pan --reference-instrument-wave SAVED_WAV --after-reopen REOPENED_TRACE REOPENED_WAV --state-package REQUIRED_OSTFP --external-preset PRESET --host-states SAVED_STATE REOPENED_STATE
```

使用原生音符模式传递包含两个重叠 A4 音符的乐谱，其中压力仅指向一个音符。接收侧从保存的乐谱重建事件，并在回放前恢复绑定的增益预设。两个参考进程对比 48 kHz 下 2080 帧的哈希值。每个进程都检查左右声道一致，并确认释音与表情各自遵循对应的音符 ID。另一个 MIDI 正弦波音源的 ID 不同，即使状态字节相同也会被拒绝。该过程使用独立参考宿主，并沿用现有封装和 SDK 约定。

采集记录保留原生音符计划、两个进程的 PCM 以及提供的外部预设。JavaScript 验证器根据重新打开的 OSTFP 生成计划，并逐字节检查两个 PCM 文件。独立的参考判定会拒绝把带指定音符的压力事件投射到单通道 MIDI 1.0，并指出该 tick 正在发声的两个音符。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST NATIVE_CLAP_MODULE artifacts/native-note-handoff --native-notes
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/native-note-handoff --native-notes --require-native-pcm
```

<a id="resolve-a-midi-patch-in-the-receiving-host"></a>
### 在接收宿主中解析 MIDI 音色

在固定 Visit 上，通过公开的播放检查读取逻辑总线、通道、Bank Select MSB 和 LSB 以及 Program Change。接收方明确将这组值映射到本地乐器的格式、ID 和状态摘要。人声总线通道 3 上的 Bank 0:5 和 Program 17 选择接收方的测试乐器状态。

只有找到唯一匹配的映射、可用乐器且状态字节匹配时，脚本才在独立进程打开乐器并检查接收方的测试音。映射缺失或不唯一、乐器不可用、状态缺失或变化、源选择未解析时，均在试听前返回诊断。诊断包含乐谱成员、Track、Clip、事件、Visit 和 Source Tick。乐谱及接收方状态归档的字节保持一致。

此映射是参考宿主针对 Visit 入口单个 Program Change 的策略。测试验证应用了哪个本地状态。与发送端乐器的声学等效、实时 MIDI 发送以及可移植映射格式仍待验证或制定。OSTFP 的原生状态与单独声明的外部预设继续遵循各自的绑定和校验规则。

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
python examples/sdk/check-midi-patch-map.py artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/patch-report.json
node examples/sdk/check-midi-patch-map.mjs artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp artifacts/patch-report.json
```

[音色映射测试向量](../../../../examples/sdk/midi-patch-vectors.json) · [Python 音色映射测试](../../../../examples/sdk/check-midi-patch-map.py) · [JavaScript 音色映射验证](../../../../examples/sdk/check-midi-patch-map.mjs)

<a name="instrument-preset-map-draft-v1"></a>

<a id="instrument-preset-map-draft"></a>
#### Instrument Preset Map 草案

以往示例分别使用本地方式映射插件状态和音色库。草案 1 定义一个可选的附属 JSON 文件。Core 和 OSTFP 的结构以及 SDK 1.0 接口保持兼容。已有项目可继续使用本地映射，或通过明确选择 Program Change 并提供接收端与绑定来试用草案。 [草案 JSON Schema](../../../../spec/6.0/instrument-preset-map.draft-1.schema.json)

源端指定准确的乐谱字节、一个固定 Visit，以及该 Visit 起始处轨道和片段内的一条 Program Change。逻辑总线、通道和两个 Bank Select 值都从乐谱解析。若 Program Change 缺失或有歧义、路由无法解析或 Bank 不完整，则在准备接收端前拒绝。

目标使用准确的 SHA-256 标识接收端 OSTFP，并指定宿主明确提供的渲染器。bound-state 指定 Production 通道、乐器设备和状态素材，并校验保存状态的摘要。external-bank-program 指定 Manifest 中的外部素材及其摘要，以及接收端的 Bank 和 Program。宿主提供已授权的字节。参考实现使用传入数据和明确指定的渲染器。乐谱、工程包或状态变化后需要重新审核映射。

```sh
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID --asset AUTHORIZED_ASSET
python examples/sdk/test_instrument_preset_map.py
```

Windows 参考预检将同一 Voice Bus、通道 3、Bank 0:5 和 Program 17 解析到已绑定的原生状态，或外部音色库的 Bank 3 与 Program 42。结果确认绑定和素材标识。接收引擎负责验证预设是否可用、能否应用状态以及渲染出的音频。

使用已安装的 Python SDK 生成测试素材，再用已安装的 JavaScript SDK 独立核对检查结果。两个语言的示例都使用现有的包、Visit 和素材 API。

```sh
python examples/sdk/check-midi-entry.py MIDI_ENTRY
python examples/sdk/build-instrument-preset-map-fixture.py MIDI_ENTRY/explicit.ostfp PRESET
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --kind clap --renderer org.ostf.portable-dsp.sine-poly-preview
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --kind soundfont2 --renderer local-soundfont-receiver --asset PRESET/instrument.sf2
```

试听前，Python 会重新计算检查结果，并将已核验的字节交给选定的本地接收端。Windows x64 参考宿主恢复了增益为 0.5 的 CLAP 状态，并核验了测试渲染。FluidSynth 2.6.3 使用 Bank 3 和 Program 42 触发并释放音符，重现了现有参考 Float32 PCM 的哈希值。请使用可信的本地宿主和库执行这些离线检查。

```sh
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --clap CLAP_HOST SINE_CLAP_MODULE > PRESET/native.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 --pcm-output PRESET/external.channel-major.f32le > PRESET/external.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.stale-receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 > PRESET/stale.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY > PRESET/missing.playback.json
```

外部试听命令使用 external.stale-receipt.json 时应报告 SDK.STALE_ARTIFACT，省略 --asset 时应报告 SDK.UNRESOLVED_RESOURCE。两种情况都会在加载接收端前以退出码 1 结束。在 DAW 中应用映射以及实时向插件发送数据需要单独的验收证据。

记录四项结果后即可核验保存的证据。核验会重建输入包和检查结果，核对录制 PCM 的长度、哈希、音符释放和声道隔离，并验证两项拒绝。可选的验收矩阵条目会保留这些文件，便于在另一台电脑上复核。复核无需插件或 FluidSynth 库。

```sh
python examples/sdk/check-instrument-preset-map-evidence.py --evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

在另一项 Windows x64 DAW 测试中，外部转换将已核验的 12 字节 CLAP 状态写入测试工程。DAW 重新打开后读到增益 0.5，重新保存后状态字节完全一致。CLAP 搜索目录为空时音源不可用，但保存的工程仍保留相同状态字节。自动导入映射尚未验证。

离线音频检查使用已转换音源的单轨工程。设置 MIDI 音符 69、力度 80，在第 1000 帧发出 Note On，第 4075 帧发出 Note Off。从第 0 帧开始渲染 10240 帧，格式为 48 kHz 立体声 PCM24。轨道和总线增益为 1，关闭淡入淡出、抖动和归一化。记录重新打开前后的结果，并记录插件增益为 1 和音源缺失两种对照。

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav
```

如果独立宿主只提供恢复预设后的两次录音，请使用以下命令验证重新打开的结果。重新打开后的 10,240 个立体声 PCM24 帧必须完全一致，与参考波形的差值最多为一个 PCM24 量化单位。请使用上面的完整检查来验证单位增益和乐器不可用时的对照。

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav --reopened-only
```

校验器逐样本比较前后的 PCM，将波形与释放段与计算得到的正弦参考进行比较，并核对增益比和缺少音源时的静音。Windows x64 的录制结果与参考相差不超过一个 PCM24 量化单位。将四个 WAV 放入证据目录，可通过验收矩阵复核。这是单音离线测试。实时事件传递需要单独的证据。

在第二个宿主中使用同一份已核验的状态执行相同测试。每个宿主重新打开前后的 PCM 必须完全一致，不同宿主对应录制结果的差异最多为一个 PCM24 量化单位。在 Windows x64 上，两个独立宿主再次保存后均保留 12 字节的状态，即使音源不可用也是如此。半增益和单位增益的渲染结果最多相差一个量化单位，两个缺少音源的对照均为静音。

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav --peer PEER/before.wav PEER/after.wav PEER/unity-render.wav PEER/missing-render.wav
```

如需通过验收矩阵复核，请保留原有四个文件名，并将第二个宿主的四个 WAV 添加 peer- 前缀后复制到证据目录。比较仅核验提交的音频。请另行记录宿主版本、插件标识、已核验状态的摘要和保存的原生工程，以注明每个录制结果的来源。

<a id="use-retained-audio-if-the-mapped-instrument-is-unavailable"></a>
##### 映射的音源不可用时使用保留音频

准备两个宿主已核验的录制结果后，使用现有的轨道冻结草案 API 暂存试听。派生乐谱将测得的音符放在线性区间内，48 kHz 下每帧对应一个 tick。该乐谱保留已核对的音源状态，只覆盖 10240 帧试听区间。交接记录包含原始 Visit、音色绑定、派生输入包以及 WAV 和 PCM 的准确标识。请一并保留原始音色映射工程。

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --receive retained.wav
```

将审核时记录的检查凭据摘要用作 REVIEWED_SHA256。接收端示例会在输出 WAV 前重新核对当前映射、线性乐谱、音源的原始状态和冻结草案。宿主可使用原生音源时指定 --native-available，此时示例不写入 WAV 输出路径。渲染字节缺失或改变以及音源状态改变都会被拒绝。显式解冻后仍保留音源状态和音频素材。

在 Windows x64 接收测试中，缺少 CLAP 音源的独立 DAW 在第 0 帧导入了已核验的立体声 WAV。保存工程并重新打开前后的两次离线导出均与源 PCM24 的全部 10240 帧一致。参考流程负责选取和导出保留音频。DAW 自动选取备用音频和实时切换需要单独验证。

<a id="select-the-retained-audition-from-a-receiver-scan"></a>
###### 根据接收宿主的扫描选择保留的试听音频

适配器可以将已完成的对应渲染器格式扫描结果传给接收端。清单使用稳定的渲染器 ID。匹配的 ID 会选择原生路径，并保留 WAV 输出目标。缺少该 ID 时会选择已验证的备用 WAV 并保留源档案。其他格式的扫描清单将被拒绝。扫描匹配只说明可用性。状态恢复、项目恢复和播放由宿主负责。

```json
{
  "format": "OSTF-PresetFallbackRendererInventory-1",
  "rendererKind": "clap",
  "rendererIds": ["org.example.unrelated-instrument"]
}
```

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --native-inventory INVENTORY.json --receive retained.wav
```

接收适配器在 Windows x64 DAW 上使用隔离的 CLAP 扫描测试了两条路径。缺少目标 ID 时，它导入所选的备用音频，并在新进程中重新打开保存的原生会话。两次导出的全部 10,240 帧 PCM24 完全一致。存在目标 ID 时，它在已有的原生测试会话中恢复已验证的状态，渲染与保留音频最多相差一个 PCM24 量化单位。适配器在 DAW 外选择路径。直接在 DAW 中打开 OSTFP 需要单独测试。

如需复核接收测试，将两份 DAW 导出分别以 import-fallback.wav 和 reopen-fallback.wav 保存到 HANDOFF。JavaScript 校验器独立核验音色映射，从线性乐谱重新生成冻结包，并将两份导出与 OSTFP 绑定素材中的 PCM 对比。验收矩阵保留已核验文件，复核无需加载 DAW 或插件。

```sh
node examples/sdk/check-instrument-preset-map-fallback.mjs --evidence EVIDENCE --handoff HANDOFF --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="replay-the-receiver-scan-with-the-adoption-matrix"></a>
###### 使用采用测试矩阵复核接收端扫描

加入可选的扫描采集，可保留三次观测到的路径选择。按下列阶段名称保存两份备用音频导出和一份原生音频导出，并采集原生接收端重开后公开的状态字节。原生项目文件按不透明字节保存。复核会检查文件标识、提取的状态摘要、基于清单的选择以及两条音频路径。无需运行原 DAW 或使用原插件二进制文件。

```text
DISCOVERY/
  report.json
  native-state.bin
  fallback-inventory.json, fallback.project, fallback.wav
  reopen-inventory.json,   reopen.project,   reopen.wav
  native-inventory.json,   native.project,   native.wav
```

报告标识申报的宿主及以下采集记录。可选的 nativeAudition 字段可设为 primary 或 peer，用来指定原生渲染必须完全匹配的已验证宿主试听。使用 peer 的现有证据可以省略该字段。每份备用渲染均须与 OSTFP 中保留的素材完全一致。

```text
format = OSTF-PresetFallbackDiscoveryEvidence-1
host, sampleRateHz, frozenSha256, nativeStateSha256
nativeAudition (optional) = primary | peer
runs.{fallback,reopen,native}:
  selection = retained-audio | native-available
  nativeDiscovery: status = not-listed | listed
                   renderer: kind, id
                   inventorySha256
  nativeStateRestored, pcmSha256, frames, projectSha256
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-discovery DISCOVERY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-inventory-fallback
```

在 Windows x64 上，使用第二款 DAW 测试了同一适配器。其隔离的 CLAP 扫描通过 EnumInstalledFX 返回稳定 ID。两款 DAW 在导入备用音频以及另起进程重新打开后，全部 10,240 帧立体声 PCM24 完全一致。每款 DAW 的原生渲染都与该宿主已验证的试听一致，并恢复了原始状态。两份原生 PCM 最多相差一个 PCM24 量化单位。 [REAPER ReaScript 函数参考](https://www.reaper.fm/sdk/reascript/reascripthelp.html#EnumInstalledFX)

<a id="open-the-frozen-audition-directly-from-ostfp"></a>
###### 直接从 OSTFP 打开冻结的试听

基于 SDK 的入口接受已冻结的 OSTFP、审核过的回执和当前接收宿主的扫描清单。请传入审核时记录的回执哈希。接收端检查档案标识、冻结范围、乐器绑定、状态字节及保留的 WAV。临时在内存中解冻以检查乐器，同时保留已保存的输入。可选输出会写入一个新文件。乐器缺失时输出保留的 WAV，乐器可用时输出精确的原生状态。原生路径的 JSON 结果还会提供音高、力度和试听帧范围。

```sh
python examples/sdk/open-preset-fallback.py FROZEN.ostfp HANDOFF.json INVENTORY.json --receipt-sha256 REVIEWED_SHA256 --output ROUTE_BYTES
```

此接收端覆盖测试素材中的单音符试听范围。原始 Visit 和预设映射基于审核过的回执。若要从源乐谱和预设重新验证该映射，请使用完整的交接检查器。在 Windows x64 DAW 的试验中，适配器使用已检查的状态和音符创建了新的原生会话。备用音频初次导出、重开后导出和原生输出的全部 10,240 帧 PCM24 一致。DAW 通过适配器接收自身的原生项目。

<a id="choose-a-route-for-each-frozen-track"></a>
###### 为每条冻结轨道选择路径

对于已审核且包含多条冻结乐谱轨道的线性项目，接收端分别检查每条轨道保存的乐器和渲染。每种渲染器格式应提交一份已完成的扫描清单。确认 ID 后，选择该轨道绑定的原生状态。缺少 ID 时选择经过验证的渲染。缺少对应格式的扫描清单时拒绝交接。可选输出 ZIP 包含原始乐谱、路径计划和各轨选定的数据。原始 OSTFP 仍是项目原件。

```text
format = OSTF-FrozenTrackReceiveReview-1
archiveSha256
tracks[]:
  channelId, renderId, endTick, inputSha256
  renderer: kind, id
  stateSha256, waveSha256
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --output routes.zip
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --retain-channel lead-channel --output retained-routes.zip
```

需要在特定通道重现已经核验的 WAV 时，可显式选择保留的渲染音频。计划记录原有的插件发现结果，以及已保存原生状态的素材 ID 和哈希。即使扫描发现原生乐器，宿主也可以使用经过核验的渲染音频。原始 OSTFP 和可编辑状态仍可稍后重新打开。继续执行相同的审阅、素材及帧范围检查。

如果用户明确为某条轨道选择保留音频，接收方可直接使用已审核的 WAV，无需扫描插件。对渲染器未扫描的每条轨道传入 retain-channel，否则命令将标明相关通道与渲染器并拒绝。计划区分 not-scanned 和 not-listed。可选 include-original-ostfp 会在交接 ZIP 中原样保存 source.ostfp，使原始状态及引用与验证过的音频一起交接。仅在素材允许再分发时附上原文件。

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --include-original-ostfp --output HANDOFF.zip
```

开发版 Python 与 TypeScript 的冻结 API 在检查、冻结、重新渲染和解除冻结时，可按 Manifest ID 接收已授权的外部素材。素材按声明哈希进行校验，其字节不会嵌入候选包，原外部素材声明会保留。冻结轨道接收器通过 external-asset 接收本地快照并列出已验证的素材 ID。缺少必需字节或 SHA-256 不匹配时，会在写入输出前拒绝交接。

使用调用方授权的外部字节打开 OSTFP 后，可以通过检查结果的 resolveExternalAsset（TypeScript）或 resolve_external_asset（Python），按 Manifest ID 取得已验证的字节快照。该快照独立于 ZIP 成员和资源绑定。缺少必需的素材或 SHA-256 不一致时，候选文件生成前即拒绝。接收示例输出每个素材的 SHA-256 和字节数，方便宿主在加载前核对已审查的预设。

SDK 的版本读取器始终提供外部素材快照方法。在 TypeScript 中，现有检查接口仍接受调用方提供的不支持外部快照访问的实现。

恢复原生乐器时，用 `--external-asset ID=FILE` 提供本地预设，再用 `--external-preset CHANNEL=ID`指定已审查的通道。接收端检查声明的预设用途，并逐字节核对已审查的乐器状态。结果在 `verifiedExternalPresetId`中记录确认的 Manifest ID。即使哈希有效，只要对应另一状态、另一渲染器或使用保留音频的通道，也会在写入输出前拒绝。

在 Windows x64 交接示例中，DAW 将已验证的预设加载到已审查的 CLAP 乐器并保存原生工程。在新进程中重新打开后，从乐器读回相同的状态字节。另一轨使用保留的 WAV，两次渲染都与已审查的 48 kHz 双声道 PCM24 混音逐字节一致。

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --external-asset preset=PRESET.bin --output HANDOFF.zip
```

如果已检测到的渲染器拒绝恢复已保存状态，接收端可以提供带固定哈希的恢复凭据。凭据将拒绝结果与已审阅的归档、通道、渲染器、已完成的扫描清单及确切的状态字节绑定。匹配的拒绝结果会为该通道选择已核验的 WAV，保留原状态并记录原因。适配器拒绝来自其他项目、扫描或状态的证据。

```text
format = OSTF-FrozenTrackNativeRestore-1
status = state-refused
channelId, archiveSha256, reviewSha256, inventorySha256
renderer: kind, id
state: assetId, sha256, byteLength
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --output retained-routes.zip
```

如果宿主确认了请求，但独立读出的状态不同，可报告 `state-readback-mismatch` 以及观测得到的 `readbackState` 的哈希和字节数。需要精确恢复原生状态时使用此路径。接收端保留两份状态的标识并选择已核验的 WAV。若两者哈希相同，则拒绝此结果。即使读出一致，也需要核对音频输出才能确认插件应用了该状态。

如果读回的状态一致，但音频不同，请记录 `audition-mismatch` 并提供独立导出的原生 WAV。将采集点记录为推子前、起始帧记录为 0，并记录 WAV 哈希。接收端按审阅时的采样率和时长比较立体声 PCM24。差值大于一个 PCM24 量化值时，可以选择审阅过的 WAV。计划记录首次超过容差的帧和声道以及最大样本差值。

```text
status = audition-mismatch
readbackState: sha256, byteLength
audition: waveSha256, tap = preFader, startFrame = 0
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --native-audition NATIVE.wav --output retained-routes.zip
```

多个声道恢复失败时，请为每个声道分别指定一次原生恢复尝试。每次尝试使用独立固定哈希的记录，试听不一致时还需提供对应的 WAV。接收器在写入路由 ZIP 前核对声道、已审核归档、扫描清单和保存状态。被拒绝的声道使用已审核的 WAV，其他声道保持各自的选择。重复的拒绝记录或引用其他声道状态的记录会阻止导出，并标明失败的尝试。

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-attempt LEAD.json LEAD_SHA256 --native-restore-attempt PEER.json PEER_SHA256 PEER_AUDITION.wav --output retained-routes.zip
```

双 DAW 验收对一条轨道使用试听不一致记录，对另一条轨道使用状态恢复拒绝记录。将试听证据移入双轨包前，必须核对该轨道的预设、已审核 WAV、音符和时钟均一致。重放会检查这些输入、DAW 保存的媒体引用以及重新打开前后的离线渲染。REAPER 和 Transit 的 10,240 帧均与审核的立体声混音一致。

```sh
python examples/sdk/check-frozen-multi-preset-receive.py CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

直连路由实测从混合方案中已审核的两个 WAV 开始。REAPER 保持另一轨的 WAV 播放，仅在指定边界接纳精确恢复的主轨状态。验证器将保存项目、播放世代和已观测就绪状态与已审核归档核对。迟到、缺失、过期或其他路由的准备都会保留主轨 WAV。每个案例核对三个周期的主输出，包括重新打开已保存会话后的采集。

```sh
python examples/sdk/check-frozen-mixed-live.py OFFLINE_CAPTURE LIVE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Transit 0.7.6 在 Windows x64 上使用空音频后端，以 48 kHz、每次回调 512 帧运行同一个经过审核的双轨案例。参考适配器验证已保存的乐器状态并检查共用的就绪凭据，然后在静音区间请求切换音源。验证器检查保存的路由，并将主旋律和总线回调与两份已批准的 WAV 对照。就绪凭据迟到、缺失、属于旧代次或其他路由时，两份 WAV 均精确一致。首次播放和重新打开已准备的会话后，本机主旋律提前一帧。按测得的偏移进行比较后，最大差值为一个 PCM24 码，另一轨仍保持对齐。这份采集记录的验证范围限于回调，切换的采样级对齐及物理输出时序有待验证。

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

可选的 `--note-origin` 可选的 `--note-origin` 复验使用在选择器前采集的乐器记录。乐谱中的 Note On 和 Note Off 分别位于第 25,576 和 28,651 帧，三次采集中宿主分别在第 25,575 和 28,650 帧发送这些事件。总线仍播放备用 WAV 的迟到对照也得到相同结果。三次运行的乐器输出一致。时间差在乐器收到 MIDI 输入时已经存在。

需要采样级时间对齐的宿主可向参考判定提供 expected_frames。启用本机播放需要在切换边界前取得绑定到同一路由、状态和代次的时序观测。时序不一致时返回首个差异的位置及其预期帧和实测帧。--strict-timing 复验 Transit 中乐器状态有效但缺少合格事前观测的对照。两份备用 WAV 均精确一致，判定返回 source-timing-unavailable。此参考示例默认沿用原有的就绪判定。

Windows WASAPI 设备测试请求了 128 帧缓冲区，实测回调为 480 帧。MIDI 发音和消音均同样提前一帧，两份备用 WAV 在所核对的 36,864 个立体声帧内精确一致。时序在宿主回调内测量，采集范围未覆盖物理输出。

以 44.1 kHz 重放需要在设备配置和已保存项目中同时请求该采样率。插件记录确认回调块大小为 441 帧。以保存的片段起点为原点，用实际采样率换算音符的相对时长后，乐谱中的 MIDI 事件位于第 25,495 和 28,320 帧。重新打开前后，乐器都在这些精确帧收到两个事件。较早的切换边界尚无时序证据，因此适配器保留了两份备用 WAV。选择器和总线的回调 PCM 在重新打开后各自逐位一致。该模式检验宿主重采样的可重复性和事件时序。

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --resampled-rate 44100 --device-label DEVICE_LABEL
```

44.1 kHz 的参考适配器可采用经过实测的试播，在切换边界前确认本机音源。适配器比较已保存的试播项目与当前项目，仅允许文件标题变化，然后把观测到的事件帧绑定到当前路由。Windows WASAPI 采集使用 441 帧回调块。首次运行及在新进程中重新打开时，边界后的选择器音频都与乐器回调一致，另一条音频路径的差异在一个 PCM24 码内。三条回调音频在两次运行间各自逐位一致。所保存的凭据由参考适配器生成，测量范围止于宿主回调。

```sh
python examples/sdk/check-frozen-transit-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

Windows 进程环回复验检查已符合条件的切换前后的两个有声区间。收到采集就绪通知后，将 44.1 kHz 宿主回调与分别采集的 44.1 和 48 kHz 环回录音对照。48 kHz 使用线性采样率转换的参考波形并报告波形残差。每份通过的录音中，两个区间测得的帧偏移一致。即使 WASAPI 没有报告不连续，验证器也会拒绝区间间距变化的录音。比较范围为进程环回，使用相对帧位置。

```sh
python examples/sdk/check-frozen-transit-qualified-loopback.py OFFLINE_CAPTURE REHEARSAL_CAPTURE CAPTURE_44100 --separate-48000 CAPTURE_48000 --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

第二个参考适配器在 48 kHz 的 REAPER 中使用相同的时序条件。试播与当前会话的 MIDI 发音均在项目第 25,576 帧到达，消音均在第 28,651 帧到达。有效的时序凭据让首次播放与在新进程中重新打开后的播放均在第 24,576 帧选择本机音源。试播凭据相差一帧或缺失时都保留两份备用 WAV。采集范围包括乐器和宿主回调。

```sh
python examples/sdk/check-frozen-reaper-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

REAPER 总线测量插件默认将输出静音。输出验收测试显式启用直通，并对 Windows 渲染终端进行隔离采集。在 48 kHz 下，三个播放区间及中间的静音共用连续的设备时钟。含保护区间共 24,289 个立体声帧。单独采集的进程环回在这些帧上和宿主采样逐位一致。对同一宿主 PCM 应用实测的 Windows 播放音量后，终端采集的峰值绝对误差在 8.36×10⁻¹⁰ 内。该试验验证数字输出。

```sh
python examples/sdk/check-frozen-reaper-qualified-endpoint.py OFFLINE_CAPTURE REHEARSAL_CAPTURE ENDPOINT_CAPTURE --process-capture PROCESS_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

音源切换联合复验接收四个原始 ZIP，使用 SDK 1.0.0 重新计算采集报告。验收配置记录每个归档的 SHA-256、压缩大小及成员数量，并标明采集所用的宿主、适配器和输出测量范围。复验器分别核对各个范围的结果并记录本地执行环境。每次临时解压一个采集 ZIP，验证结束后删除解压文件。输入为本地测试采集记录，可能包含录制机器上的路径。

```sh
python examples/sdk/replay-frozen-source-switch-acceptance.py REVIEW_ZIP REAPER_TIMING_ZIP REAPER_OUTPUT_ZIP TRANSIT_OUTPUT_ZIP
```

移设复验包包含相同的验证器及四份使用相对媒体引用的采集归档。包内记录项目在移设前后的哈希，保持 OSTFP 和 PCM 字节不变，并把 WAV 放到已保存项目引用的位置。解压外层 ZIP 后，使用已安装的 Python SDK 1.0.0 和附带的 README 进行复验。复验核对既有 Windows 采集结果，无需启动 DAW 或检出原始仓库。

移动采集目录后，可以一起复验四个保留音频的案例。测试集固定原始 OSTFP 及其审阅记录，各案例记录扫描清单、所选计划、保存项目的哈希、导入素材和导出的 WAV。验证器重新完成每次选择，将各 PCM 素材以及两次导出与已核验的轨道对照。此测试覆盖单位增益混音，宿主项目按原始字节验证。

测试集也可保留第二个宿主对特定案例的采集记录。分别核对其扫描清单、恢复决定和保存项目。若第二组采集包含原生恢复试验，复验会将被拒绝的尝试及兼容对照与各自采集的 WAV 对照。两个宿主的保留音频混音必须在一个 PCM24 量化值以内。

用途 `OSTF-FrozenRoutedRestoreCapture-1` 用于原生状态恢复被拒绝后保存静态总线混音的 RPP 示例。两份获准的推子前 WAV 接入原有通道的路由。一条轨道从推子后发送至总线，另一条从推子前发送。复核检查已保存的发送位置和增益，使用获准的 WAV 重新计算 PCM24 混音，并以一个 PCM24 码值为容差比较两次导出。首次导出与重新打开后的导出必须逐样本一致。此验收示例覆盖已保存立体声路由的离线渲染。

同一份路由证据可加入 Transit 的对照记录。本例中宿主确认了预设请求并回显其字节，但保存的乐器状态与单独试听音频仍保持初始值。回读凭据将请求状态和实测状态绑定到原始 OSTFP。复核在相同的测试条件下检查保存的状态和试听，并核对两个宿主各自的媒体引用、总线及发送设置。两者的混音导出差异不得超过一个 PCM24 码值。

可选的 CLAP 实时测试模块使用两份经审核的推子前 WAV，以及由同一总线和发送计算出的静态增益。第一轮播放主轨的保留音频。第二轮拒绝主轨乐器的过期状态，并继续播放另一轨。最后一轮播放已就绪的新乐器实例；在暂停恢复的对照组中则只继续播放另一轨。测试逐样本比较模块输出。各宿主重新打开自己保存的工程后必须重现同一输出。

按下方的实时采集说明构建并运行可选测试模块。将 `OSTF_PRESET_AUDITION_INPUT` 到 `approved.bin` 和 `OSTF_PRESET_AUDITION_ROUTED_PEER` 到 `peer.bin`。将准备好的另一轨输入文件的 SHA-256 加入每个宿主的采集元数据，字段名为 `peerSha256`。使用同一份审核过的试验套件摘要复核两个宿主的采集结果。实时示例测量 CLAP 测试模块的输出，离线测试分别检查每个 DAW 保存的混音器。

```sh
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare INPUT_DIRECTORY
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --verify PRIMARY PEER
```

将已审核的采集结果打包，供其他开发者离线复核。采集目录包含以下子目录 `evidence`, `reaper` 和 `transit` 。ZIP 包含已测试的文件、预期结果，以及根据发布凭据核验的已发布 Python wheel。按 ZIP 内的 README 在空的 Python 环境中复核保存的观测结果，并确认第二条轨道静音时会被拒绝。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256
```

REAPER 示例将保留音频与恢复后的乐器放在独立轨道上，并送入同一个主奏通道。保存的片段按保留主奏、主奏空白、恢复后的乐器的顺序播放。另一轨在三个窗口全程播放。REAPER 使用原有通道增益和推子前、推子后发送。JSFX 采集立体声主输出，并在采集点后将信号静音。这项测试测量已保存的播放顺序。根据播放中乐器恢复进度决定何时切换，需要单独测试。

使用独立的 48 kHz REAPER 配置，加载兼容的复音正弦波 CLAP，并将提供的 JSFX 放入 Effects 文件夹。准备采集目录，并将 `OSTF_FROZEN_RUN` 设为该目录的绝对路径。通过三个新进程运行 Lua 示例，将 `OSTF_FROZEN_PHASE` 依次设为 `first`, `reopen` 和 `withheld`。最后一次使乐器播放窗口留空。复核会根据已审核的 OSTFP 检查保存的路由和全部主输出采样。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

[REAPER 采集脚本](../../../../examples/sdk/frozen-track-live/reaper-capture.lua) · [主输出采集](../../../../examples/sdk/frozen-track-live/reaper-master-tap.jsfx)

可选的恢复切换器在播放过程中决定切换。宿主开始时选择保留的 WAV，只有回读到获准的原生状态后才发布就绪通知。若通知及时到达，四输入主奏通道会在下一个预定边界选择已恢复的乐器。延迟对照在越过该边界后加载同一状态，并保留 WAV 直到测量窗口结束。另一条轨道和已保存的混音路径在整个过程中持续运行。

将恢复切换器与主输出采集模块一同安装。使用 `OSTF_FROZEN_DYNAMIC=1` 运行同一个采集脚本，并添加 `late` 阶段。验证器比较项目的初始和最终状态、切换器记录的选择以及主输出音频。延迟恢复与不恢复两种对照的音频必须相同。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --dynamic
```

[四输入恢复切换器](../../../../examples/sdk/frozen-track-live/reaper-restore-gate.jsfx)

在参考契约中，每次启用播放路径时，宿主分配新的 `routeId` ，在之前的任务失效时递增 `generation` 。就绪凭据绑定归档、审核、通道、渲染器、获准的状态和 WAV，以及目标帧和采样率。凭据记录实测状态的摘要，且 `readyFrame` 与 `boundaryFrame`使用同一工程帧时钟。到达边界时才就绪视为超时。保留音频凭据将核验过的 WAV 字节独立绑定到相同上下文。

参考选择器返回音源以及机器可读诊断，包含通道 ID、JSON Pointer 和原因。边界前优先使用已核验的原生状态，否则选择已核验的保留 WAV；两者均不可用时令该通道静音。音频回调可使用由控制端验证绑定后分配的不透明令牌。选择在边界锁定，在观测窗口内保持不变。

```text
OSTF-FrozenRestoreBoundary-1
  archiveSha256, reviewSha256, channelId, rendererKind, rendererId
  stateSha256, waveSha256, routeId, generation, sampleRateHz, boundaryFrame
OSTF-FrozenNativeReady-1
  binding, readyFrame, readbackSha256
OSTF-FrozenRetainedSource-1
  binding, verifiedWaveSha256
```

Set `OSTF_FROZEN_TICKETS=1` ，并加入 `stale` 和 `foreign` 阶段。测试在回读相同的获准状态后，注入上一代令牌和另一条播放路径的令牌。复核将两次选择与参考选择器对照，并要求其主输出与不恢复的对照组完全一致。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --tickets
```

在向前跳转示例中，下一个音频块从不连续的工程帧开始时，主奏切换器推进令牌世代。REAPER 在播放过程中执行实际跳转。跳转前发布的令牌不能在跳转后选用原生乐器。第二次采集时，宿主再次回读同一获准状态，并在下个边界之前为新世代发布就绪通知。

Set `OSTF_FROZEN_SEEK=1` 以及动态采集和令牌选项，并采集 `seek-stale` 和 `seek-current`。复核要求切换器和主输出采集器识别到相同的跳过区间。采集文件中跳过的位置使用零占位，复核按帧数及样本比较区分这些位置与实际播放的音频。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --seek
```

传入采集目录和已审核的跳转报告摘要，将验证过的跳转记录加入可独立复核的 ZIP。打包前核对原始报告，再改写 REAPER 的本地媒体引用。ZIP 记录原始与可移植工程的哈希，清除本地导出目标，并用可移植副本验证相同的主输出音频和切换决定。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --daw-seek SEEK_CAPTURE REVIEWED_SEEK_REPORT_SHA256
```

JavaScript 宿主也可以在控制侧判断同样的就绪凭据。独立选择器将音源选择以及诊断的所有字段与保存的 REAPER 观测结果逐项比较。使用 `parseFrozenBoundaryJson` 解析传入凭据，可在舍入前拒绝带小数部分或指数的计数。实测跳转与令牌记录使用 Node.js 24 复核。

```sh
node examples/sdk/replay-frozen-boundary.mjs VERIFIED_RESULT.json
```

<a id="replay-a-retained-mix-across-a-seek-in-transit"></a>
#### 验证 Transit 跳转前后的保留音频混音

Transit 示例基于已审查的状态读回不匹配案例，保留两份 WAV、各自的轨道增益、推子前后的发送以及总线。使用下面的第一条命令从已审查的测试套件生成原生会话。它将相同的两份 WAV 放到跳过范围的前、中、后。

```sh
python examples/sdk/check-frozen-transit-seek.py EVIDENCE SETUP_DIR --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-transit-seek.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

在 Transit 中打开 `setup.transit` ，使用 48 kHz 的无物理设备音频模式，并以单位增益在主输出上插入仓库中的 CLAP 增益示例。启用 `OSTF_CLAP_NOTE_TRACE_DIR`, `OSTF_CLAP_CALLBACK_TIMING=1` 和 `OSTF_CLAP_CALLBACK_PCM=1` 后再启动宿主。从帧 0 开始播放。等播放状态显示正在运行且到达 18432 或之后，在到达 32768 之前跳至 61440。继续播放至帧 100800。保存为 `first.transit`，然后在新的宿主实例中重新打开并重复操作，另存为 `reopen.transit`。将两个保存文件放在未改动的 `Audio Files` 目录旁边。每次运行都保存测量插件的 `mix-*.json` 和 `mix-*.f32` 在 `first/` 或 `reopen/` 与 `before-locate.json`, `after-locate.json` 和 `before-stop.json` 来自 `transport.status`, `locate.json` 来自 `transport.locate`,和 `device.json` ，其中记录报告的音频设备名称。

在 Windows x64 上，Transit 0.7.6 的两次运行都从帧 20480 跳到 61440。包括跳转之后的提示音在内，所有播放中的立体声回调与预期的保留音频混音相差至多一个 PCM24 量化单位。验证工具也拒绝了修改发送取样点的会话文件。这一结果验证了使用无物理设备的音频引擎时，保留音频可以通过宿主管理的路由在向前跳转后继续播放。跳转后实时恢复乐器和使用物理设备输出仍需单独验收。

<a id="select-a-preloaded-instrument-after-a-seek"></a>
#### 跳转后选择预先加载的乐器

在第二次 Transit 测试中，适配器准备了两个会话。两者都包含相同的两份保留 WAV，以及一个与第一份 WAV 路由相同的静音乐器。一个乐器实例以已审查的状态启动，另一个以默认状态启动。跳转后，适配器在保持播放的同时保存并读回乐器状态。只有字节完全匹配时，才在下一个提示音之前把第一通道切换为乐器。第二通道在两种情况下都保留其 WAV 和混音路由。

验证程序检查已审查的状态、已保存的音源路由和读回结果，并按两份 WAV 与合成振荡器的参考值核对采集的主输出回调。在本例中，乐器音符比同一位置的 WAV 晚八帧开始，与在 120 BPM、48 kHz 下将片段起点舍入到最近的刻度相符。两次运行的混音与预期值最多相差一个 PCM24 量化单位。另一项测试发现，预设加载命令返回了请求的状态，而读回仍显示原先的状态。本测试涵盖在后续提示音之前选择已预加载的音源。播放中应用预设、在可听提示音中原子切换以及物理输出均需单独验证。

```sh
python examples/sdk/check-frozen-transit-native-selection.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

将两种情况的读回和最终会话文件放在 Audio Files 旁边。各阶段目录包含主输出测量插件的完整跟踪和 PCM，以及记录播放位置、已批准与读回的状态字节和所选音源的报告。

<a id="switch-audible-sources-at-a-callback-boundary"></a>
#### 在音频回调边界切换正在发声的音源

可选的 CLAP 音源选择示例接收两个立体声输入。主输入重复播放已审查的保留 WAV 片段，备用输入接收预加载乐器的持续音符。乐器状态与审查结果匹配后，适配器请求切到备用输入。位于第零帧的参数事件应用于整个回调块，其余事件延迟至下一个回调块。验证程序使用独立的 WAV 和振荡器参考值分别核对选择器及主输出。处于有效对比区间的每个回调块有且仅有一路音源。

```sh
cmake -S sdk/portable-dsp/examples/clap -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DPORTABLE_DSP_CLAP_NOTE_TRACE=ON
cmake --build BUILD --target portable_dsp_source_selector_clap
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

在 Windows x64 上，Transit 0.7.6 首次播放时在帧 52224 切换，重新打开后在帧 77824 切换。每次切换的回调块内，两路输入都有信号。状态读回不匹配时，全程继续播放保留 WAV。三次主输出采集与各自参考值最多相差一个 PCM24 量化单位。这些结果验证了无物理设备音频引擎中的硬切换。无爆音过渡、播放中替换预设及设备负载下的实时性能仍需单独验证。

使用已审查的切换报告摘要，将三项 Transit 实测案例添加到验收 ZIP。压缩包保留使用相对媒体路径的原生工程文件及实际播放跟踪。使用随包提供的 SDK wheel 可以离线复核音源选择，即使两个测量点被做了同一处修改，也会拒绝不属于任何完整音源的样本。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --transit-switch SWITCH_CAPTURE REVIEWED_SWITCH_REPORT_SHA256
python -B examples/sdk/replay-frozen-acceptance.py EXTRACTED_BUNDLE
```

<a id="check-the-switch-on-a-windows-audio-device"></a>
#### 在 Windows 音频设备上验证切换

同时采集主输出、选择器跟踪和事件驱动的 WASAPI 进程回环。使用固定观测窗口，避免 DAW 保存或关闭时截断采集。若需在同一次运行中观察默认端点，请加上隔离端点输出选项。验证程序在切换前后定位唯一的立体声音频特征，并据此定位整个有效窗口内的每个数据包。对于共享端点，验证程序使用实测播放电平比较 PCM，并独立于进程回环时钟检查设备帧位置。

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/switch/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5500 --isolated-endpoint-output CAPTURE/switch/endpoint.f32le
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

将观察器就绪记录和最终回执分别以 ready.json 和 process.json 保存在 switch 目录中。在 MiniFuse 4 上以 48 kHz 进行的两次事件驱动采集均匹配有效窗口内的全部 55,232 帧进程回环音频。共享端点的输出与应用实测输出电平的参考值相符，Float32 最大绝对误差为 2.4 × 10⁻¹⁰。设备时钟在有效窗口开始之前有一次 384 帧的跳变。硬件运行中的回调大小为 480 帧。这些观测仅涵盖一台设备及一种硬件回调大小。

<a id="audit-source-selection-inside-the-reference-callback"></a>
#### 在参考回调中测量音源选择

构建支持 CLAP 的 WASAPI 探针，并使用相同的 MSVC Debug CRT 构建音源选择器。探针测试两个立体声输入、帧零切换以及到下一回调才生效的块内事件。将每个准备好的采样点与参考值核对后，提交静音缓冲区以使用硬件调度。堆钩子在回调线程中观测共享 Debug CRT。Windows 进程 I/O 计数器覆盖回调前后的区间。模块激活和同步文件读取是在测量区间之外进行的阳性对照。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --fixture clap-stereo-source-selector --sample-rate 48000 --blocks 384 --observe-heap --observe-io --trace-windows --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --verify
```

在 48 kHz 硬件端点上，44.1、48 和 96 kHz 三种客户端采样率分别运行 384 次回调。各次运行的回调块范围为 216 至 1,920 帧。校准后的计数器在共 1,152 个测量窗口内没有记录到分配、释放或进程 I/O 增量。所有回调都在其块时长内完成。另有六次渲染唤醒时缓冲区填充为零，这属于单独的调度观测。此 Debug 参考探针的测量范围不包括内核等待、其他分配器和商业宿主的行为。

<a id="replay-a-second-daw-at-two-callback-sizes"></a>
#### 在第二款 DAW 中验证两种回调大小

Windows x64 上的 REAPER 7.86 使用相同的 CLAP 选择器接收两路独立的立体声输入。向前跳转后，控制器读回并核对已批准的乐器状态，并在两路音源都发声时请求切换。设备设为 128 帧时，实测处理块为 144 帧。设为 1,024 帧时，实测值为 1,024 帧。两次主输出与参考值最多相差一个 PCM24 量化单位，切换均发生在回调块边界。

在使用 48 kHz WASAPI 端点的 REAPER 中从空工程运行音源选择器采集。安装增益、音源选择器和多音正弦乐器这三个 CLAP 测试模块。把跟踪目录和选择器工作目录指向同一个采集文件夹，启用回调时间和 PCM 记录。运行脚本前，将经审查的主音轨 WAV 和 Base64 编码的乐器状态放入该文件夹。在同一个采集目录下分别使用名为 128 和 1024 的子文件夹。

```text
OSTF_SELECTOR_DIR=CAPTURE/128
OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE/128
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
CAPTURE/128/lead.wav
CAPTURE/128/native-state.b64
examples/sdk/frozen-track-live/reaper-source-selector.lua
```

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

验证程序检查保存的路由和乐器状态，区分请求的设备设置与实际观测到的块大小，并将主输出与选择器的实测输出比较。这项宿主测试验证了两种块大小下的信号与回调时序。当前 Windows 性能分析策略不允许获取独立的内核等待和文件 I/O 跟踪。

使用已审查报告的摘要，将两次 REAPER 运行打包。打包工具核对原始采集，把 WAV 引用改为相对路径，并记录移动前后的哈希。在解压目录中可复核相同的音源切换，并拒绝把两路输入合并到同一对声道的工程。REAPER 和 Transit 的切换记录可打包到同一个 ZIP。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-switch REAPER_CAPTURE REVIEWED_REAPER_REPORT_SHA256
```

<a id="check-the-same-source-selection-through-vst3"></a>
#### 通过 VST3 验证相同的音源切换

构建可选的 VST3 音源选择模块，其整块切换规则与 CLAP 测试模块一致。独立宿主提供一路主立体声输入和一路辅助立体声输入，在无物理设备的条件下，以 44.1 和 48 kHz 运行 13 帧、257 帧的回调。在离线和实时处理模式中对比完整立体声输出，核对位于第零帧的指令立即生效、块中途的指令在下一块生效，并检查保存的选择值能否恢复。偏移量无效、选中的总线不可用或选择状态不受支持时，保留原先选中的音源。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DVST3_SDK_ROOT=VST3_SDK -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DPORTABLE_DSP_VST3_SOURCE_SELECTOR=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_vst3_source_selector_host --output-on-failure
portable_dsp_vst3_note_example portable_dsp_vst3_source_selector.vst3 --observe-source-selector
```

使用可选的观测命令时，请用同一个 MSVC Debug CRT 构建模块和参考宿主。独立宿主检查回调线程的内存分配和释放，以及回调前后的 Windows 进程 I/O，并在测量窗口之外运行阳性对照。

在 Windows x64 上运行 Transit 0.7.6 时，宿主扫描器找到了 VST3 测试模块，隔离配置随后按类 ID 加载了它。保留的 WAV 接入立体声主输入，乐器接入立体声辅助输入，并关闭其直达混音器的输出。在 48 kHz 静音设备上，按 CLAP 测试的流程跳转到第 24,576 帧，先检查乐器状态，再请求切换。每次回调的主输出与一个完整音源匹配，误差不超过一个 PCM24 量化单位。乐器状态发生变化时仍播放 WAV。新进程打开切换后保存的工程，无须再次发出切换请求，从首个可听音频块开始沿用已保存的乐器选择。

使用同一套固定来源复核四组采集。主输出的回调记录和命令观测数据存放在以下目录 `switch/`, `retained/`, `reopened/` 和 `restored/`。对应的 `PHASE-readback.transit` 和 `PHASE-saved.transit` 工程文件放在采集目录的根部。VST3 复核检查宿主保存的组件与控制器状态，并将主输出分别与两个独立参考音源对比。

```sh
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

MiniFuse 4 的 48 kHz WASAPI 测试观察到 480 帧回调。切换发生在所比较的 55,232 帧内，进程环回数据与主输出完全一致。应用实测输出电平后，端点环回的样本绝对误差不超过 2.4 × 10⁻¹⁰。端点位置跳变发生在对比区间之前。复核实机测试时，请使用同一来源套件以及包含进程和端点数据包记录的实机采集。

```sh
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE HARDWARE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

REAPER 7.86 在隔离的 Windows x64 配置中扫描到了同一个 VST3 模块。在 48 kHz 下，实测回调大小为 144 和 1,024 帧。切换期间和在新的 REAPER 进程中重新打开保存的工程后，两种大小的主输出与参考音源的误差均在一个 PCM24 量化单位以内。每次重新打开后，从首个可听音频块开始使用保存的乐器音源。复核检查已保存的 VST3 类和两条状态记录。插件内部的处理时间由独立参考宿主测量。

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE REAPER_VST3_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-vst3-switch REAPER_VST3_CAPTURE REVIEWED_REAPER_VST3_REPORT_SHA256
```

ZIP 选项复制主输出记录和工程存档，将素材引用转换为相对路径，并使用随附的 SDK wheel 复核两种块大小。复核会拒绝混接的立体声输入和损坏的 VST3 控制器状态。REAPER 的采集和复核默认仍使用 CLAP。

```sh
python examples/sdk/check-frozen-restore-routes.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-restore-routes-evidence EVIDENCE REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

此参考实现为每条冻结乐谱轨道规划一个已绑定乐器。宿主使用乐谱和报告的 Tick 区间组装播放，并保留原始项目以保存设置、路由和未改动的素材。缺少可选的外部预设时会报告其清单位置。缺少必需的外部素材时会拒绝操作，并保留已有输出。

双轨试验为第一轨选择原生乐器，为第二轨选择保留的 PCM。接收 DAW 使用选定的数据和乐谱重建编曲。首次和重开后的立体声 PCM24 混音在全部 10,240 帧上均与两条已验证分轨的总和一致。

无需启动 DAW 即可复核。资料目录包含原始 OSTFP、审核记录、扫描清单、选定内容的 ZIP、两次保存的工程与混音、单独渲染的原生分轨、保留 WAV 和宿主观察报告。检查器重新计算选择，核对保存的 CLAP 状态和两条单位增益路由，并逐一将 REAPER 混音与 PCM 精确和比较。

可选的 Transit 记录将同一已审核的 OSTFP 的验证扩展到第二款 DAW。各适配器使用其宿主的插件清单并保存原生工程。检查器比对所选素材、音符时序、保存的 CLAP 状态、输出路由和 DAW 导入的 Float32 音频。各宿主首次与重开后的 PCM 完全相同。在 Windows x64 上，REAPER 与 Transit 的 48 kHz 音频全部 10,240 帧相差至多一个 PCM24 量化单位。适用范围是双轨单位增益混音与离线渲染。

要在同一报告中纳入第二款 DAW，请在资料目录中添加下列文件。

| File | Contents |
| --- | --- |
| `transit-inventory.json`, `transit-plan.json`, `transit-report.json` | 接收方扫描、选择结果及保存与渲染的观察报告 |
| `transit-mixed.transit`, `transit-reopen.transit` | 首次保存和重开后保存的原生工程 |
| `transit-mixed.wav`, `transit-reopen.wav` | 立体声 PCM24 混音渲染 |
| `transit-native-stem.wav`, `transit-media.wav` | 原生乐器分轨及 DAW 导入的保留 WAV 的 Float32 副本 |

混音含总线或非单位增益时会生成 `OSTF-FrozenTrackReceivePlan-2`。其中的 `mixer.channels` 记录 Production Session 的通道 ID、 `gainDb` 和 `outputChannelId`。原生乐器和保留的 WAV 都在推子前送入通道。接收适配器将通道及总线的增益应用于该信号。参考实现适用于冻结乐谱轨道的立体声静态增益，以及主输出前最多一条总线。不支持的路由会在写入 ZIP 前返回诊断。直连单位增益混音仍使用原来的计划格式。

```mermaid
flowchart LR
  lead["lead-channel · CLAP"] --> bus["submix · ×0.5"]
  bus --> master["master · ×1"]
  peer["peer-channel · WAV · ×0.25"] --> master
```

带保存增益的试验与单位增益试验使用相同的推子前音频。REAPER 与 Transit 在保存及重开后均保留总线和增益。各宿主内部的 PCM 完全一致，10,240 帧内两宿主之间的差异至多为一个 PCM24 量化单位。复核使用相同的资料文件名，将路由和增益与计划比对。

接收计划采用 `OSTF-FrozenTrackReceivePlan-3` 格式的条件是轨道包含静态发送。冻结轨道可以在保留主输出的同时发送到保存的总线。每路发送记录自身 ID、总线 ID、增益、抽头和启用状态。推子前发送对通道输入应用发送增益，推子后发送还跟随通道推子。总线在合并输入后应用增益。禁用发送会保留设置，且不输出信号。

```mermaid
flowchart LR
  peer["peer-channel · WAV"] --> pf["pre-fader send · ×0.5"] --> bus["submix · ×0.5"]
  peer --> pvol["peer fader · ×0.25"] --> master["master · ×1"]
  lead["lead-channel · CLAP"] --> lvol["lead fader · ×0.5"] --> master
  lvol --> post["post-fader send · ×0.25"] --> bus
  bus --> master
```

发送试验与降低推子的对照使用同一音频和发送增益。移动两个通道的推子会改变两条直出信号及推子后发送的贡献，推子前发送的电平保持不变。复核会检查两个宿主保存的抽头、目标、增益和渲染。本示例允许各轨各有一路发送至同一立体声总线。

```sh
python examples/sdk/check-frozen-track-replay.py EVIDENCE --review-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-track-receive-evidence EVIDENCE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="check-the-same-fallback-in-the-reference-audio-callback"></a>
##### 在参考音频回调中核验同一份备用音频

构建 CLAP 参考宿主和复音正弦模块。Python 驱动核对交接，并在处理前将已授权的状态和 PCM 交给宿主。宿主在边界为每个周期选择一个来源。原生状态发布延迟时，继续使用已核验的 PCM 直到下一边界。两个候选都过期时输出静音，下一边界若取得匹配的发布结果，则切换到原生音源。

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256 --observe
```

在 Windows x64 上，参考宿主以 48 kHz 运行，使用 257 帧和 509 帧的块并在四个周期边界处分割。保留的 PCM 完全一致，过期周期输出静音，恢复后的原生波形误差不超过一个 PCM24 量化单位。使用共享 Debug CRT 的构建经过校准后，在 185 次回调中未观测到堆分配、释放或进程 I/O。此测试用模拟调度调用参考宿主的音频回调。硬件时限和独立 DAW 的实时切换需要单独测量。

<a id="capture-the-same-transition-in-a-daw"></a>
##### 在 DAW 中录制同一次切换

启用 PORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST 并构建可选的 portable_dsp_preset_handoff_clap 目标。在 DAW 外生成已核验的输入，用 OSTF_PRESET_AUDITION_INPUT 指定其路径。为 OSTF_PRESET_AUDITION_REPORT 和 OSTF_PRESET_AUDITION_PCM 指定新的输出路径。测试模块在激活时读取输入，在停用后写出录制的立体声 Float32 PCM 和路由报告。将 OSTF Test Preset Handoff 插入立体声轨道，设为 48 kHz，禁用该轨道的预先处理，从第 0 帧连续播放到第 30719 帧。在模块下游静音，以避免录制时发出声音。

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --prepare INPUT.bin
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --capture CALLBACK.json CALLBACK.f32le
```

校验器检查保留音频周期的完全一致、过期周期的静音和恢复后的原生音源周期。若要运行不恢复音源的对照，请在宿主环境中设置 OSTF_PRESET_AUDITION_WITHHOLD_NATIVE，并向校验器传入 --withhold-native。最后一个周期必须保持静音。

Windows x64 上的 REAPER 7.86 以 48 kHz 执行了 214 次 WASAPI 回调，报告的块大小为 144 帧。两个周期边界位于回调块内。在新进程重新打开保存的工程后，录制结果完全一致。恢复后的音频与已授权音频相差不超过一个 PCM24 量化单位，延迟恢复的对照在末尾保持静音。测量覆盖可选测试模块的输出及其回调耗时。通用 DAW 路由、物理输出和 DAW 原生 OSTFP 备用音频支持需要单独验证。

在另一个 DAW 中使用同一测试模块二进制和已审核输入重复实时录制。每个宿主的 restore、fresh 和 withheld 目录均保存 callback.json 和 callback.f32le，并在宿主目录中放置 host.json，记录宿主名称、版本、操作系统、架构、音频驱动、宿主及模块二进制和准备输入的 SHA-256。Transit 0.7.6 的空音频实时引擎在 48 kHz 下执行了 60 次回调。三份录制与对应的 REAPER 结果逐字节一致。

```json
{
  "host": "Host name",
  "version": "Host version",
  "os": "Host operating system",
  "architecture": "x64",
  "audioDriver": "Observed audio driver and sample rate",
  "hostSha256": "64 lowercase hexadecimal characters",
  "moduleSha256": "64 lowercase hexadecimal characters",
  "inputSha256": "64 lowercase hexadecimal characters"
}
```

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --suite PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-live PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

验收矩阵重新核验保存的凭据和全部六份录制。每个 DAW 在重新打开前后的 Float32 必须完全一致，两宿主间允许最多一个 PCM24 量化单位的差异。宿主标识来自观测记录。复核保存的证据无需启动 DAW。

<a id="query-instrument-evidence-by-operation"></a>
##### 按操作查询音源证据

使用音源证据查询复核已保存的验收矩阵，并获得各项实测操作的 JSON。结果包含 SDK 版本、运行环境、核验范围和证据文件标识。请依据核验范围决定应用可以提供的操作。消息准备、原生文件导出和实时传递属于不同操作。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-saved-readback
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback
```

Windows x64 的组合矩阵核验了 MIDI 1.0 入场消息准备、按音符寻址的 MPE 传递和测试模块的实时备用音频。MIDI 2.0 文件重新打开后保持稳定，但相对源文件有已记录的信息损失。参考 CLAP 宿主成功传递 UMP，独立宿主在测试路由中没有收到 UMP。查询将后者标为 observed-unavailable，并返回端口和事件诊断。DAW 原生 OSTFP 备用音频选择及物理输出尚未验证。

弯音相关操作分别报告三项观测。DAW 编辑的 MIDI 1.0 通道弯音在测试的 CLAP 路径中重新打开后可重现。第二个宿主在文件中保留了导入的音符和弯音，但原生音符路径改变了音符持续时间，也未传递 Tuning。回放查询返回预期和实际送达的 Note Off 帧及路径诊断。缺少相应采集记录的矩阵会把操作标为未验证。

<a id="compare-a-profile-offer-with-its-observed-operation"></a>
##### 将配置档中的能力提议与观测操作进行比较

提供 Implementation Profile 1.0 文档、提议 ID 和需要比较的确切操作。查询通过 SDK 预检来检查声明，并复核验收矩阵以获取观测。示例配置档声明范围有限的本地功能。SDK 报告这些功能 ID 的语义未知，查询仍可识别对应声明和引用报告。 [配置档示例](../../../../examples/sdk/instrument-adoption-profile.example.json)

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery --profile examples/sdk/instrument-adoption-profile.example.json --offer ump-offer
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback --profile examples/sdk/instrument-adoption-profile.example.json --offer addressed-bend-offer
```

如需将声明关联到实测操作，在对应声明的 evidence 中添加 external-report。将 recordId 设为确切操作 ID，从复核证据复制 sha256 和 byteLength，并将 mediaType 设为 application/json。查询核对操作 ID 和证据字节。同一报告中的其他操作不会关联，过期摘要会返回 SDK.STALE_ARTIFACT。关联报告可以显示配送不可用，例如独立宿主的 UMP 测试，也可以显示已核验的备用音频，例如两个宿主的 CLAP 测试。

解压 DAWproject 验收包后也可使用同一乐器证据查询。查询先验证清单并复核采集数据，再返回五项限定操作。它分别报告已验证的 CLAP 音符事件和 PCM、缺少的原生音符 ID、不准确的 VST3 起音，以及未观测到的 VST3 离线模式。引用报告也可用于证实拒绝结果。只有操作 ID 与哈希都匹配时，Implementation Profile 才会关联该证据。

```sh
python examples/sdk/check-instrument-adoption.py EXTRACTED_BUNDLE --dawproject-acceptance-bundle --operation dawproject-vst3-offline-mode
```

<a id="map-the-same-program-to-an-external-instrument-preset"></a>
#### 将同一 Program 映射到外部乐器预设

接收宿主可将源 Bank 和 Program 映射到本地乐器的其他编号。参考 JSON 记录 Visit、源总线和通道、两个 Bank Select 值及 Program Change。目的端记录渲染器标识、清单素材标识和哈希，以及渲染器将打开的 Bank 和预设编号。宿主提供已授权字节并在播放前检查目的端。该映射是单个 Visit 的参考示例，位于已发布 OSTF 和 OSTFP 模式之外。

| 已保存选择 | 接收端乐器 | 绑定的状态或素材 |
| --- | --- | --- |
| 人声总线、通道 3、Bank 0:5、Program 17 | CLAP 参考乐器 | 软件包绑定的状态字节 |
| 人声总线、通道 3、Bank 0:5、Program 17 | SoundFont Bank 3、预设 42 | 固定 SHA-256 的必需外部素材 |

SoundFont 接收例验证映射后的播放，以及直接传入源 Bank 和 Program 时的拒绝。缺少映射时报告乐曲事件诊断，素材缺失或不符时报告清单诊断。TypeScript 重新打开项目读取 Visit，并核对映射及采集 PCM 的标识。分别记录每个接收端的行为。试验范围不包括声学等效。

```sh
python examples/sdk/check-soundfont-patch-handoff.py MIDI_ENTRY/explicit.ostfp FLUIDSYNTH_LIBRARY OUTPUT
node examples/sdk/check-soundfont-patch-handoff.mjs OUTPUT
```

在另一个进程中重开参考接收端保存的数据，核对音色选择及播放。重放会将归档、映射、音色库与接收端库的哈希和首次报告进行比较，再次解析 Visit 并比较渲染的 Float32 PCM。输入变化或缺失会在试听前被拒绝，指定输出目录保持原状。请将原始报告与保存的输入一起保留。

要检查独立 DAW 能否在原生工程中保留音色，请按报告映射已保存的 Bank 和 Program，载入经过哈希校验的音色库，并添加一条独立的 A4 测试音符。保存工程并在新进程中重新打开。记录原生工程和素材的哈希，比较重新打开前后解码得到的 PCM。另用未经映射的原始编号渲染对照，并单独测试移动素材。记录宿主是否复制素材、使用相对引用，或需要显式重新链接。此验收用例检查通过 DAW 原生工程恢复预设。直接导入 OSTFP、撤销和实时处理需要单独验证。

```sh
python examples/sdk/check-soundfont-patch-handoff.py SAVED FLUIDSYNTH_LIBRARY REOPENED --replay-saved
node examples/sdk/check-soundfont-patch-handoff.mjs SAVED REOPENED
python examples/sdk/check-sdk-adoption.py MATRIX --soundfont-library FLUIDSYNTH_LIBRARY
```

<a id="export-the-checked-retained-wav"></a>
### 导出验证通过的保留 WAV

向试听命令提供可信的交接报告，并明确指定来源通道和 Tick 范围。命令先执行打开预检，再检查已保存的路由、全部预期依赖和 PCM。通过后原样导出保留 WAV 的字节，并报告 WAV 与 PCM 的摘要。

输入、图、设置或请求范围变化时拒绝导出。无法读取的归档仍返回结构化诊断。已有的输出目标保持原样。多个请求同时写入同一目标时，可以发布一个完整文件。

导出及验收试验使用包含打开预检 API 的 SDK 开发版。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960
python examples/sdk/test_ostfp_handoff_preview.py
```

如果通过可信渠道收到交接报告的精确 SHA-256，可使用可选的 SHA-256 参数校验。不一致时会在读取工程或创建 WAV 之前拒绝导出。仅修改空白字符也会产生不同的哈希值。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

两个备用 WAV 命令都支持重复使用 external-asset 选项指定调用方选择的文件。创建输出前核对 Manifest 素材 ID、合计字节上限和文件身份。已验证素材与未解析的文档绑定分别报告。在可选音频示例中，同时提供两个文件时，已核对范围的 WAV 仍逐字节一致。

```sh
python examples/sdk/ostfp_handoff_preview.py PROJECT RECEIPT OUTPUT --channel source --start-tick START --duration-ticks DURATION --external-asset optional-audio AUDIO_FILE --external-asset optional-preset PRESET_FILE --check-portable-render
```

采用验收重放使用 TypeScript SDK 验证独立导出和错误文件拒绝。错误文件请求使用与成功导出相同的目标路径。重放确认备用 WAV 保持一致，并核对诊断代码、素材 ID、Manifest 指针、收据和项目身份。

[保留 WAV 导出示例](../../../../examples/sdk/ostfp_handoff_preview.py) · [导出验收试验](../../../../examples/sdk/test_ostfp_handoff_preview.py)

<a id="verify-a-locally-supplied-preset-during-handoff"></a>
#### 在移交时验证本地提供的预设

对于可选的外部预设，在宿主授权访问后传入本地文件。接收方按声明的摘要验证字节并记录验证结果，同时保留原始项目包和替代 WAV。原始清单仍将该预设列为外部资源。缺少摘要、内容不匹配或文件超出大小限制时拒绝导出。原生设备状态的恢复是独立操作。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained-local.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin > artifacts/handoff/preview-report.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff artifacts/retained-local.wav --preview-report artifacts/handoff/preview-report.json --supplied-preset artifacts/handoff/external-preset.bin
```

JavaScript 接收端可用原始交接报告、已打开的 OSTFP、复制出的 WAV 和独立解码的 PCM 核对预览报告。如果预览报告记录了预设验证，请向接收端提供同一份已获本地授权的预设字节。这些检查将各项材料绑定到同一次交接，原生设备执行仍未验证。

对于必需预设，打开 OSTFP 时应传入经过授权的字节。如果文件缺失或哈希不匹配，预览会被拒绝，也不会生成 WAV。Python 测试样例导出器写入必需预设的交接报告和 WAV，JavaScript 接收端用提供的字节重新打开同一个 OSTFP，核对原始归档、复制的 WAV 和 PCM 以及声明的预设哈希。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/required-preset.ostfp artifacts/handoff/required-preset-report.json artifacts/retained-required.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin
```

校验替代音频时也会从重开的乐谱计算 Source Tick 边界。即使宿主直接复制已保存的音频，也执行此检查。在此示例中，两端必须落在 48 kHz 的整数帧上，选取的 WAV 片段必须与该区间长度一致。报告记录乐谱时间边界和素材帧范围。如有不符，会先报告替代项和 coverage 字段的位置，再拒绝写入 WAV。JavaScript 校验工具也会为缺少边界观测值的旧报告独立重算时钟。

在验收矩阵中加入 retained-preview 选项，即可一并运行 Python 导出和 JavaScript 核对。请使用提供打开预检 API 的 Python SDK。

验收矩阵还使用 Portable DSP 重现已保存的 960 tick 音频，并通过两个已安装的 SDK 核对 WAV 和 PCM。961 tick 的请求必须在写出 WAV 前返回范围诊断。分发测试保留两份报告，并在各平台间比较结果。

同一验收矩阵还运行固定延迟、速度变化和媒体偏移用例。每份记录包含源时间边界以及输入素材、保留素材和延迟补偿后图的帧区间。分发比较要求四个用例齐备。

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption-preview --retained-preview
```

如果提供的预设与声明的 SHA-256 不符，检查器返回清单中哈希字段的 JSON Pointer。未声明的素材 ID 指向外部素材列表。调用方已知自己提交的素材 ID。

<a id="compare-a-retained-wav-with-a-portable-dsp-render"></a>
#### 将保留的 WAV 与 Portable DSP 渲染结果比对

测试素材使用 48 kHz 的一秒单声道音频和四分之三的增益。预期 WAV 通过整数运算生成。接收端检查原始对象标识和请求的 Tick 范围，执行绑定的 Portable DSP 图，并将按最近值、遇中点向偶数舍入的 PCM16 逐样本比对。不匹配时返回首个不同帧并拒绝导出。JavaScript 重新计算 Float64 输出，并将导出的 WAV 与包内原文件核对。与原生插件的音频关系尚未评估。

增益、滤波和延迟示例在开发版 SDK 中运行经过审核的 DSP 图，核对另一份保留 WAV。核对覆盖一次速度变化、输入输出裁剪和三帧补偿后的 30,000 帧 PCM16。接收端完成 CLAP 扫描后，若缺少保存的效果器 ID，就选择保留音频。报告给出 Production Session 中的效果器位置及原始不透明状态字节的标识。原始归档保留以便后续恢复。测量的等价性范围为 Portable DSP 图的输出与保留 WAV。

接收器也可以验证一条以替代图导出的输入增益为目标的归一化阶梯或线性通道。从第一个源 Tick 的保存值开始，在滤波和延迟之前施加增益。不支持的通道会在导出之前报告其 ID 和 JSON Pointer。验证失败时保留源归档和任何已有输出。

使用以下命令生成自动化测试素材 `check-ostfp-handoff.py --with-portable-replay`。将生成的 `portable-automated-replay.ostfp` 和 `portable-automated-replay-report.json` 传给接收器，并指定新的输出路径。源 Tick 480 和 720 的增益变化对应裁剪范围内的第 12,000 和 18,000 帧。半开区间终点的控制点不作用于任何采样。若将第二个阶梯值改为 0.5 并保留旧 WAV，则在延迟和补偿后的第 18,005 帧检测到差异。第二个阶梯位置的源采样为零。

JavaScript 验证器独立读取保存的自动化通道，计算增益阶梯，并核对原始 Float64 与对齐后的 PCM16 输出。提供自动化的两组宿主采集，即可在适配矩阵中与数值检查一同保留原生保存和重新打开的结果。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --automated-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

线性测试素材在源 Tick 上插值。变速时，增益保持连续，每个采样的增益变化量翻倍。终点值决定接近裁剪终点时的增益变化。编辑终点并保留旧 WAV 时，输出首次不同于第 18,010 帧。使用同一命令生成测试素材，并使用生成的 `portable-linear-replay.ostfp` 和 `portable-linear-replay-report.json`.

同一条命令会生成 `portable-linear-replay-96000.ostfp` 和 `portable-linear-refused-44100.ostfp` 及相应的验证报告。接收端检查绑定素材的采样率，并据此计算帧位置。96 kHz 示例将同一覆盖范围和增益边界映射到第 24,000、48,000、60,000 和 84,000 帧。它验证存档中的 60,000 个 PCM16 样本，并为声明支持该事件数量的原生适配器准备 60,000 个增益值。44.1 kHz 示例在第 38,587.5 帧结束。接收端报告 `HANDOFF_FRAME_COVERAGE_MISMATCH` 并保留既有输出。

在 Windows x64 上的一款独立 DAW 中，以 96 kHz 保存全部增益值并在新进程重新打开后，两次导出的 84,128 帧立体声 Float32 音频逐字节一致，包括活动区间外的静音。待检查的活动区间与预期 Float32 增益完全一致。该观测覆盖离线导出。DAWproject 交接示例仍接受 48 kHz 音频。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --linear-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="observe-dense-gain-in-the-clap-reference-callback"></a>
##### 在 CLAP 参考回调中测量高密度增益事件

构建 CLAP 示例时，使用 MSVC Debug，使 Portable DSP、增益模块和参考宿主共用 Debug CRT。设置 `PORTABLE_DSP_CLAP_NOTE_TRACE=OFF` 并启用下列测试选项。 `CLAP_BUILD` 是已配置的 CLAP 示例构建目录。请依次运行测试，以便将进程 I/O 归属到各项测试。

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DPORTABLE_DSP_CLAP_DENSE_GAIN_PROCESS_CHECK=ON -DPORTABLE_DSP_CLAP_NOTE_TRACE=OFF
cmake --build CLAP_BUILD --config Debug --target portable_dsp_gain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_dense_gain_process -V
```

宿主向独立的增益示例发送 30,000 个事件，每帧一个。测试将两个 Float32 声道的输出与对应输入采样值和增益的精确乘积比较。在 48 和 96 kHz 下，256 帧分块各执行 118 次回调，480 帧分块各执行 63 次回调，均包含较短的最后一块。所有采样值均匹配。测量期间，共享 Debug CRT 中的分配与释放次数为零，进程 I/O 计数也没有增加。每次校准检测到两次分配、两次释放和一次同步读取。

测试在 Windows x64 参考宿主中调用现有的 CLAP 处理入口。操作系统的音频调度、处理时限、观测 I/O 计数之外的阻塞，以及共享 Debug CRT 之外的分配器需要单独测量。 [可运行的参考宿主](../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

<a id="compare-live-gain-playback-with-the-offline-reference"></a>
##### 将实时增益回放与离线参考结果比对

在原生 DAW 中重新打开保存了逐帧线性增益的项目。启用增益示例的 CLAP 回调时间和 PCM 跟踪，并在从项目第 0 帧播放前启动带包时钟的 48 kHz 立体声 WASAPI 进程录音。指定与待检查音频窗口起点对齐的录音帧。验证工具检查回放回调在项目中的位置、已验证离线分块报告中的指纹，以及 WASAPI 包时钟上的每个录音帧。

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME
```

在 Windows x64 上，REAPER 7.86 以 48 kHz 分别执行两次回放。目标窗口内包含 119 次 256 帧回调和 63 次 480 帧回调。两次回放的全部 30,000 帧立体声音频均与离线参考及数字录音一致，目标窗口内的包时钟无缺口。所测活动回调的最长用时分别为 50.3 和 81.9 微秒。结果适用于启用跟踪的模块和此次测量条件。CLAP 跟踪和数字录音与共享 Debug CRT 的观测结果分别记录。 [回放验证工具](../../../../examples/sdk/check-native-linear-gain-playback.py)

提供新进程重新打开项目之前和之后导出的 48 kHz 立体声 Float32 音频，以便验证原生保存、恢复和回放。请从项目第 0 帧导出到处理区间之后的静音。验证工具将两个 WAV 的目标区间与离线指纹比较，并检查区间外是否为静音。

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME --exports BEFORE.wav REOPENED.wav
```

另一款在 Windows x64 上运行的独立 DAW 为同一 CLAP 参数保存了全部 30,000 个逐帧值。新进程重新打开项目后，两次导出的 42,128 帧 Float32 音频完全一致。实时回放中，63 次 480 帧回调与目标区间重叠，数字 PCM 完全匹配，且区间内的包时钟没有缺口。对照项目仅保存并恢复了四个边界点，与已验证参考的最大绝对差为 0.007804，因此验证工具拒绝了重新打开后的导出。

<a id="match-kernel-events-to-reviewed-native-gain-playback"></a>
###### 将内核事件与已验证的原生增益回放对照

在激活增益插件前开始 Windows 内核采集。激活过程提供等待与读取的正向对照。在同一录制中，于宿主重新打开并播放准备好的 OSTFP 项目。验证保留的回调 PCM，并保存双区段原生校验器的报告。保留原始 OSTFP 和已批准的报告 SHA-256。

```cmd
wpr -start examples/sdk/tools-editing/windows_callback_kernel.wprp!OSTFKernel -instancename OSTFLive
```

若要在录制期间启动宿主，请传入现有的临时目录，以及让宿主播放已准备项目后退出的参数。请指定实际执行播放的程序。输出包含采集 ID、进程 ID、可执行文件的 SHA-256 和 QPC 边界。比对会拒绝不匹配的启动记录或超出范围的区间。需要 Windows 内核录制权限。

```cmd
python examples/sdk/tools-editing/record_windows_kernel_playback.py --scratch SCRATCH windows-kernel-etl.exe HOST.exe HOST_ARGUMENTS > RAW_KERNEL.json
```

Windows 对照测试和前台宿主共用同一套命名采集流程。宿主失败或超时时会取消本次记录。外部采集与连续实时符合性分别验证。

不提供原始内核事件时，命令输出两个对照和回放回调所需的线程与 QPC 时间窗。提供事件时，选择包含两个对照和全部回放时间窗的有界区间，并保留重叠等待或读取的完整范围。使用采集 ID。可追加同一宿主进程的已知后台线程。独立宿主选择 saved 或 reopened，参考回放块大小选择 256 或 1024。

```cmd
wpr -stop CAPTURE.etl "OSTF gain playback" -skipPdbGen -instancename OSTFLive
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json --report-sha256 APPROVED_SHA256 --run reopened
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run reopened --capture-id CAPTURE_ID --from-qpc START --to-qpc END
```

将已验证报告保留为参照。直接验证新采集时，请传入项目快照、启用追踪的 CLAP 二进制文件，以及新一轮播放的回调 JSON 和原始 PCM。验证器检查项目、媒体与二进制文件的散列、完整回放窗口、插入 PCM 的精确一致性及插入区间外的静音。

```cmd
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run 256 --live-project PLAYBACK_PROJECT --live-plugin TRACED_PLUGIN.clap --live-trace CALLBACK.json --live-pcm CALLBACK.f32
```

同时传入新回放文件与原始内核事件时，采集元数据会将进程、可执行文件及 QPC 区间与回放记录关联。默认区间是采集范围与实测原始时间戳的交集。省略内核事件可仅验证新 PCM，并输出内核比对所需的时间范围。

比较会将已验证的报告与原始归档绑定，并区分回调线程与同一进程所选后台线程的活动。两个独立 DAW 的既有录制验证了区间选择及 PCM 一致性。内核归属检查使用与这些录制匹配的人工对照。同一次真实 DAW 运行中的系统事件和连续实时安全性仍待验证。

在 96 kHz 下，测试用例生成器会写出事先计算的立体声 Float32 增益参考。使用该参考比对 DAW 回调和重新打开项目之前与之后的导出。该参考覆盖原生增益，增益、滤波及延迟图则由保留的 PCM16 测试用例单独覆盖。

```sh
python examples/sdk/check-native-linear-gain-playback.py portable-linear-replay-96000-native-reference.json TRACE.json CALLBACK.f32 --callback-only --exports BEFORE.wav REOPENED.wav
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 96000 --packet-clock > PACKETS.json
```

第二款 DAW 的 96 kHz 测试在 125 次 448 帧或 512 帧的活动回调中，与全部 60,000 帧参考音频一致。96 kHz 进程录音覆盖同一区间，包时钟没有缺口。录音 PCM 存在差异，未通过精确比对。单独的设备测量显示，共享端点为 48 kHz，96 kHz 音频流启用了采样率转换。

保存此验收案例时，请将原始 OSTFP、已核对的确认报告、适配器映射、扫描清单、原生增益计划及预先计算的参考放在同一目录。另存原生项目的原始字节、两份离线 WAV、回调跟踪及 PCM、包时钟和环回 PCM。将独立的端点测量与录音记录一同保留。复验会用这些文件重新计算计划和参考波形并执行比对，无需重新运行 DAW。

| 文件 | Evidence |
| --- | --- |
| `source.ostfp`, `receipt.json`, `automation-map.json`, `scan.json`, `plan.json`, `native-reference.json` | 已核对的输入与重新计算的增益计划 |
| `native-project`, `before.wav`, `reopened.wav`, `trace.json`, `callback.f32le` | 已保存项目的标识、离线导出及实时回调 PCM |
| `packet-clock.json`, `loopback.f32le`, `endpoint-control.json`, `capture.json` | 录音比对、独立的设备观测，以及记录中的宿主、对齐后的录音起始帧、确认报告与原生项目的 SHA-256 |

```sh
python examples/sdk/check-native-linear-playback-evidence.py EVIDENCE --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --native-linear-playback-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

录音被拒绝是预期结果的一部分。检查要求所有活动帧均有对应的包时钟，且录音 PCM 在记录的对齐位置存在差异。导出音频与回调 PCM 需要与预先计算的波形一致。 [证据验证工具](../../../../examples/sdk/check-native-linear-playback-evidence.py)

此证据组使用 SDK 开发版。已发布的 SDK 1.0.0 读取器继续使用单独的交接兼容性检查。

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --output retained.wav
python examples/sdk/check-retained-effect-reopen.py FILTER.ostfp RECEIPT.json REAPER_CAPTURE TRANSIT_CAPTURE --receipt-sha256 SHA256
```

要对照已保存的 DAW 证据重放恢复，请启用交接素材生成器的可移植重放选项，生成线性自动化素材对。采集会话使用可选预设素材，恢复使用必需预设素材。使用打开评估中的 SHA-256 固定恢复归档，并提供相应记录的哈希值及用户选取的本地预设。

```sh
python examples/sdk/check-retained-effect-reopen.py portable-linear-replay.ostfp portable-linear-replay-report.json REAPER_CAPTURE TRANSIT_CAPTURE \
  --receipt-sha256 CAPTURE_RECEIPT_SHA256 \
  --required-preset-recovery portable-linear-required-preset.ostfp ARCHIVE_SHA256 portable-linear-required-preset-report.json RECOVERY_RECEIPT_SHA256 external-preset.bin \
  --native-recovery-report PACKAGE_C_REPORT.json PACKAGE_C_REPORT_SHA256
```

试听前会拒绝缺失或改变的预设字节。恢复后会将渲染源身份、帧范围和 WAV 字节与每个已核验的采集记录进行比对。所提供的预设仍保存在采集目录之外。报告记录与两个 DAW 的录音比对结果。

提供已审核的原生恢复报告及其 SHA-256，将 Package C 的打开结果和脚本 DSP 预检与已保存的 DAW 会话关联。重放会核对同一个归档、凭据、预设、放置范围和 WAV 标识，也会核对撤回后的阻止决定以及恢复后的 WAV，然后比较已保存的工程。

DAW 恢复验收 ZIP 包含公开发布的 Python wheel、已审核的 Package C 报告和两个 DAW 的已保存捕获。打包时先检查原始工程，再让 REAPER 的媒体和导出路径可移植，并重新检查迁移后的工程。解压后可离线核对文件清单和重放结果，无需仓库或 DAW。

```sh
python -B examples/sdk/replay-daw-recovery-acceptance.py --archive ../OSTF-DAW-Recovery-Acceptance.zip --archive-sha256 REVIEWED_SHA256
```

<a id="check-recovered-preset-playback-at-the-host-master"></a>
###### 检查必需预设恢复后的主输出播放

使用同一份已核验的 OSTFP、接收记录、清单及本地提供的预设。分别在独立进程中捕获恢复、撤回和重新打开时主输出上与时间线对齐的立体声 Float32。记录选择器收到就绪通知的帧、选择结果、宿主报告的采样率和块大小、断点及已保存工程的标识，并同时保留所捕获的 PCM 和报告的 SHA-256。

```text
capture.json: format = OSTF-RetainedPresetMaster-1
source: archive, review, preset, wave (byte length and SHA-256), targetId, range [first, end)
host, audioBackend, sampleRateHz, channels = 2, frames
phases.restored / withdrawn / reopened:
  processId, readyFrame (-1 if withheld), admitted, sampleRateHz, blockFrames,
  frames, discontinuities, project and pcm (byte length and SHA-256)
recovered.project plus restored.f32le, withdrawn.f32le and reopened.f32le
```

```sh
python -B examples/sdk/replay-retained-preset-live.py CAPTURES \
  --archive-sha256 OSTFP_SHA256 --receipt-sha256 REVIEW_SHA256 --capture-sha256 CAPTURE_SHA256 \
  --callback-sha256 CALLBACK_SHA256
```

重放会重新执行 SDK 准备，并要求同一工程帧上的每个非零 Float32 样本完全一致。预期静音位置的绝对振幅上限为 1e-15。报告记录实测静音峰值。

Windows x64 参考测试在 REAPER 7.86 上使用了 48 kHz WASAPI，报告块长度为 144 帧。恢复、撤回和重新打开分别在独立进程中捕获了 43,000 个立体声主输出帧。恢复及重新打开时在 30,000 帧区间内复现了所选 WAV，静音峰值约为 1.5e-16。撤回期间始终低于同一峰值。宿主适配器把 SDK 准备结果传递给播放选择器。宿主自主导入 OSTFP、物理输出及回调资源消耗需要独立验证。

Windows x64 上的 Transit 0.7.6 拒绝直接打开同一 OSTFP，并保留了当前会话。它接受 SDK 准备的 DAWproject 并导出 43,000 个立体声帧。恢复的音频从同一工程位置开始，应用宿主实测的 -3 dB 中置声像后，Float32 最大误差约为 1.09e-8。本次为离线导出。

同一 Transit 工程随后通过 48 kHz 静音设备播放。恢复、撤回、重新打开及故意延迟启用分别在独立进程中捕获。恢复与重新打开的增益启用事件分别位于工程帧 4,096 和 6,656。延迟对照在第 18,431 帧之前保持静音，从第 18,432 帧起与独立离线主输出一致。撤回时没有启用事件且保持静音。重放验证回调时钟连续及四段各 43,000 个立体声帧均符合预期。 [主输出实测录音](../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [录音回归测试](../../../../examples/sdk/test_retained_preset_live.py)

可选资源捕获在延迟启用时使用单独插桩的增益二进制。Windows 校准检测到一次分配、一次释放和一次读取。重放再次验证全部 43,000 个立体声帧，并核对 97 次已记录回调中的 88 次播放回调。播放期间，回调线程 Debug CRT 的分配与释放计数器以及宿主进程 I/O 计数器均未增加。阻塞等待、插桩 CRT 以外的分配和物理输出仍需单独测量。

选择输出路径之前，可使用仅评估模式检查备用 WAV。报告会标识源归档、输入音频、DSP 图文档、已保存设置、帧范围、已核验的 WAV 哈希值和缺失的可选外部素材。如果扫描未发现该效果器，且核验凭据和 PCM 检查通过，即使缺少可选预设也可以使用备用 WAV。如果缺少必需预设，或所提供预设的哈希值不符，评估会拒绝。评估不会写入文件，已保存的工程仍可重新打开。

<a id="bind-the-reviewed-delivery-to-its-current-inputs"></a>
###### 将已核验的交付绑定到当前输入

仅评估模式在验证后返回交付审批的 SHA-256。导出时用 --expected-assessment-sha256 提供它。参考接收端绑定 OSTFP、收据、接收方清单、所提供的预设和素材字节、可选原生自动化映射、操作、SDK 版本和交付内容。相同字节的文件移到另一路径后评估仍有效。缺失必需素材有独立诊断。可交付内容有变化时会在创建目标前返回 SDK.STALE_ARTIFACT。

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --assess-only
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

使用 --assess-only --assess-native 可以在写入前评估原生状态。随后的原生状态导出会验证同一审批哈希。原生状态的加载和路由仍由宿主负责。

<a id="assess-native-state-and-retained-audio-from-the-same-reviewed-project"></a>
###### 在同一已审查项目中分别评估原生状态和保留音频

开发版接收示例通过 `--assess-routes` 使用同一归档、收据、清单和提供的素材，分别报告 `nativeState` 和 `retainedAudio`。该命令不会创建输出文件。缺少必需的预设时两条路径都被阻止。提供已授权的字节后，找不到效果器时可以使用已审批的保留 WAV，找到效果器且映射匹配时可以交付已保存状态。接收宿主负责载入该状态与路由。无法读取原生自动化映射时，诊断只影响原生状态的交付。

原生状态路径独立检查已审核的输入音频、保存状态和宿主自动化映射。若已审核的自动化编辑导致旧的保留 WAV 与 Portable DSP 新渲染不一致，`retainedAudio` 会返回 `HANDOFF_PORTABLE_RENDER_MISMATCH`。恢复必需预设后，宿主已发现的原生效果器仍可返回 `native-state-ready`，并附上已核对的输入区间和更新后的增益计划。宿主仍需加载状态、应用计划并验证播放。

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 REVIEW_SHA256 \
  --inventory SCAN.json --external-preset PRESET.bin --assess-routes
```

保留可用路径的 `assessment.sha256`，并在确认该项交付时作为 `--expected-assessment-sha256` 传入。`assessed` 表示两项检查均已完成。请分别查看每条路径的结果。

如果接收宿主找到了效果器，却无法加载、恢复状态或建立路由，可以在本地清单中加入 `nativeEffectFailure` 对象。`archiveSha256` 填写已审查 OSTFP 的哈希，`deviceId` 填写已保存设备的 ID，`reason` 使用 `load-failed`、`state-restore-failed` 或 `routing-unsupported`。使用宿主实际得到的结果。输入匹配时，接收端报告 `HANDOFF_NATIVE_EFFECT_UNUSABLE`，并允许使用单独核验的替代 WAV。输入不匹配时返回 `SDK.STALE_ARTIFACT`。两个参考宿主都应在评估和交付时使用同一清单。

运行 `examples/sdk/assess-retained-clap-state.py` 时传入已审查的 OSTFP、交付记录、扫描结果及两个已批准的哈希，并用 `--host` 和 `--module` 指定本地编译的 CLAP 参考程序和模块。增益效果器拒绝恢复状态时，探针写入新的 `--observed-inventory`，并报告替代路径的审批摘要。将该清单和摘要传给接收端以确认 WAV。恢复成功时仅返回结果。探针无法运行时没有恢复结果。此检查的范围是状态恢复。

添加 `--check-offline` 可将静态增益的离线处理与状态恢复分别验证。探针解析已审查的输入 WAV，裁出批准的源帧范围，然后将同一信号送入 CLAP 增益效果器的两个通道。分别以 127 帧和 256 帧的块处理，再将左右通道与对源样本应用增益的预期值比较。验证通过后，`offlineObservation` 会报告结果、帧数、采样率及 PCM 标识。带有自动化的增益在此项检查中返回 `unsupported`，仍可单独确认状态恢复成功。观测涵盖该片段上的原生增益处理，完整项目的路由和播放由接收 DAW 负责。

要检查其他宿主，请将同一已审查的源音频片段和保存的原生状态放在报告所示的目标帧范围内，再以报告中的采样率从项目帧零导出立体声 Float32 WAV。通过 `--peer-wav` 传入导出文件。探针比较有效区间内的两个通道，并检查前后静音。保存并重新打开宿主工程后重复核对。若不匹配，将报告首个不同的帧和通道（左为 0，右为 1）。其他宿主的结果记录在 `peerObservation` 中，与参考宿主的 `offlineObservation` 分开。

要检查多个参考 CLAP 增益实例，请运行 `examples/sdk/assess-ostfp-clap-chain.py`，并指定 `--expected-archive-sha256`、`--region`、`--host` 与 `--module`。接收端按保存的通道顺序核对每个活动插槽的设备 ID 和状态，仅记录停用和旁通的插槽。状态恢复失败时会指出具体插槽并停止链路处理。若要与独立宿主比较，请通过 `--peer-wav` 传入从项目帧零开始的立体声 Float32 文件。示例检查 48 或 96 kHz 下一个单位增益原生区段、混音器之前最多八个插槽。自动化、侧链和选段需要接收端支持对应操作。

如果找不到选定的 Audio Region，参考接收端会报告区段 ID、Production 成员路径和 `/audioRegions`。如果项目缺少 Production 文档，则会报告 `manifest.json` 和 `/documents`。两种报告均保留已核对的归档标识，接收端会在加载原生设备前停止。

对于已审查的外部 CLAP 预设，请使用 `--external-asset ASSET_ID FILE` 和 `--match-preset DEVICE_ID ASSET_ID`。外部声明用于按 SHA-256 核验已授权文件，同时要求字节与指定设备的内嵌保存状态一致。`--assess-only` 可在启动宿主前发现文件缺失、哈希错误或关联到错误设备。提供正确文件后，用同一个归档哈希重新检查。归档保留内嵌状态和外部声明。

<a id="commit-the-reviewed-payload-from-a-javascript-host"></a>
###### 从 JavaScript 宿主保存已审核的输出

使用 Python 接收端进行评估并准备临时文件。JavaScript 宿主可独立重算同一评估摘要，再将准备好的字节复制到选定位置。请将批准的摘要保存在可信的宿主状态中。宿主读取当前输入及临时文件，在发布前核对摘要，并且只创建新文件。目标文件系统须支持硬链接。

在 JavaScript 宿主中，通过 `--expected-archive-sha256` 传入已审查 OSTFP 的 SHA-256。OSTFP 有变动时，宿主会在读取暂存文件或其他交付输入前返回 `SDK.STALE_ARTIFACT`，目标为 `archive`，位置为 `/originalIdentity/sha256`。归档一致时，审查摘要仍用于核对已授权素材和暂存文件。Python 接收端会返回同样的归档诊断。

JavaScript CLI 通过暂存文件的硬链接来创建新输出，以避免覆盖已有路径。请选择支持硬链接的目标文件系统，例如 Windows 上的 NTFS。使用 SDK 1.1.15 的 CI 分发包测试时，exFAT 无法创建链接，同一保存操作在 NTFS 上成功。分发包和输入文件可以留在外部驱动器上。

如果通过硬链接创建新输出失败，开发版 JavaScript CLI 会提示选择支持硬链接且可写的目标位置。Windows 测试覆盖了在 exFAT 上新建输出、输入缺失以及 NTFS 上已存在的输出，并核对了输入诊断和拒绝覆盖行为。

开发版 SDK 的 Python ostf-convert CLI 也可以在 Windows 的 exFAT 上创建新输出。它在目标目录暂存完整文件，并使用 Windows 的重命名操作；若目标已存在，该操作会拒绝覆盖。Windows 测试验证了 OSTF 乐谱的保存和重开、现有文件的逐字节保留，以及两个进程同时写入同一路径时只有一个成功。JavaScript CLI 仍要求输出位置支持硬链接。

JavaScript 接收端在发布已批准的数据前，会使用打开 API 重新核验已读取的 OSTFP 和外部素材。若预设缺失或不匹配，会在写文件前返回 Manifest 诊断。如果 SDK 提供 verifiedExternalAssets，交付结果会同时给出已核验素材的标识和原有的交付评估。宿主仍使用此前审核的渲染或原生状态数据。

```sh
node examples/sdk/commit-retained-delivery.mjs SONG.ostfp REVIEW.json STAGED.wav \
  --inventory SCAN.json --external-preset PRESET.bin \
  --expected-archive-sha256 ARCHIVE_SHA256 \
  --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

在 Windows 上，若要保存到 exFAT 等卷，可为交付命令指定 `--python-publisher PYTHON_EXE`，或为预览命令指定 `--python-reader PYTHON_EXE`。所选 Python 会在同一目标目录内移动已写完的文件，并拒绝替换现有文件。省略选项时，JavaScript 示例使用硬链接。

目标已存在时，两个命令都返回 `HANDOFF_OUTPUT_EXISTS`；目标无法接受原子保存时返回 `HANDOFF_OUTPUT_UNAVAILABLE`。暂存文件移动后若未能确认结果，会返回 `HANDOFF_OUTPUT_UNCERTAIN`，要求重试前将目标字节与已批准的字节进行比对。

示例使用与评估相同的 SDK 版本，核对文件交付。将字节导入项目的宿主须管理自身的批准、项目当前修订和撤销。处理原生状态时请指定 --operation native-state，如果评估使用了自动化映射，也要提供同一映射。

<a id="apply-retained-playback-to-a-host-revision-and-undo-it"></a>
###### 将保留音频应用到宿主修订并撤销

SQLite 参考宿主在同一个检查点保存原始 OSTFP 和宿主的保留音频选择。评估产生的批准与接收项目修订、渲染目标和评估摘要绑定。应用时重新检查当前输入，然后按修订号一次保存帧范围、原样 WAV 和撤销记录。并发应用或撤销前的批准会返回 SDK.STALE_ARTIFACT。可以在另一个进程打开检查点，查看已保存的选择。

使用已安装的 Python SDK 和已解包的基线运行验收测试。测试使用必需预设的样本，检查缺少素材、清单变更、两个写入方并发、重新打开和撤销。参考宿主管理一个保留音频选择，并向宿主提供相应的 WAV。播放调度和音频设备连接由使用方应用管理。

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_retained_playback_approval_is_guarded_by_host_revision_and_undo
```

<a id="render-the-saved-playback-selection-on-the-project-timeline"></a>
###### 在项目时间线上渲染已保存的音频选择

按宿主当前修订和匹配的采样率准备时间线。参考适配器一起读取所选路由和 WAV，将单声道 PCM16 放入已保存的左闭右开帧范围，范围外返回静音。可以按任意顺序离线处理有限长度的窗口。撤销后需要重新准备时间线以渲染新状态。系统会拒绝使用旧修订重新准备。

测试核对 48 kHz 和 96 kHz 的精确 PCM，使用三种块大小，并验证撤销后静音。目标采样率不同时需要单独转换。已准备的时间线是不可变的快照。实时宿主负责使旧快照失效、保证音频回调安全和控制设备输出。

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_guarded_retained_timeline_renders_absolute_pcm_and_removes_it_after_undo
```

<a id="replay-an-independent-host-capture-after-apply-reopening-and-undo"></a>
###### 复验独立宿主的应用、重新打开和撤销录制

Windows 实测样本包含从接收 DAW 主通道回调采集的 48 kHz、43000 个立体声帧。项目将已批准的保留片段放在第 12000 至 41999 帧。应用和在另一个进程重新打开时录制的字节完全一致。DAW 撤销操作移除了片段，剩余信号在静音容差内。

复验使用已安装的 SDK 重建已批准的 OSTFP 路由，并精确比较非零采样。1e-12 的容差仅用于预期静音。样本覆盖主通道回调和一种声道布局。设备输出和时间保证需要另行观测。

参考宿主保存留存音频的播放选择时，会记录 OSTFP、已批准交付以及乐曲、制作文档、DSP、输入、设置和留存 WAV 的标识。重新打开时会核对归档、播放路径及音频字节。缺少这些信息的旧检查点仍可通过原有检查继续播放。

检查点也会保存打开 API 已核验的外部素材标识。重新打开或撤销后，如需复核来源，请按 Manifest 中的 ID 提供已授权的本地素材。此操作只读，会将最新的打开结果与保存的审核记录比对。素材缺失或变化时，已保存的试听选择、PCM 和修订号仍保持一致。旧检查点缺少素材标识时，需要重新审核后才能复核来源。

```sh
python -B examples/sdk/retained_playback_host.py PLAYBACK.sqlite --recheck-assets --external-asset required-preset PRESET.bin
```

JavaScript 参考读取器通过只读 SQLite 连接重新检查 Python 保存的试听检查点。它核验已保存的归档与 WAV、返回片段范围，并将重新核验的外部素材标识与已保存的审核结果比对。将之前读取的修订号传给 --expected-checkpoint-revision，可拒绝后续保存或撤销后的结果。

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin
```

日后复核同一保存结果时，请保存成功读取返回的 checkpointIdentity.sha256，并通过 --expected-checkpoint-sha256 传入。通过 --expected-checkpoint-revision 传入 checkpointRevision，以检测之后的保存或撤销。哈希对应检查点的精确字节，其中包含工程 ID、源归档及已选 WAV；读取外部素材前会核对该哈希。重新打包后独立审核的 OSTFP 可以使用相同素材和 PCM，同时具有不同的检查点标识。

两个检查点读取器都会通过 playbackAudio 返回单声道 PCM16 的采样率、帧数和 PCM 字节的 SHA-256。即使保存的路径哈希匹配，帧范围长度与已核验 WAV 的帧数不一致也会被拒绝。参考宿主在时间线上准备片段时复用同一检查。

Python 和 JavaScript 检查点读取器以只读方式打开 SQLite。数据库或已保存的试听记录缺失时，在 /project 返回 SDK.UNRESOLVED_RESOURCE。无关或无效的 SQLite 数据库、无效的检查点载荷在同一位置返回 SDK.INVALID_STRUCTURE。复核不会初始化数据库。

若要从已核验的检查点复现指定区间，请添加 --pcm-window FIRST:COUNT 和 --sample-rate-hz HZ。pcmWindow 返回半开帧范围、字节标识和 Base64 编码的单声道小端 PCM16。片段之外的帧以静音填充，最多可请求 96,000 帧。请求的采样率须与片段一致。

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin --pcm-window 11998:7 --sample-rate-hz 48000
```

检查接收应用的渲染时，请保存已核验的检查点区间报告，并提供从第 0 帧开始离线导出的单声道 PCM16 WAV。使用先前记录的检查点 SHA-256 作为预期标识。比较会返回第一个不同的绝对帧及它是否落在保留片段内。精确 PCM 比较要求采样率相同，且 WAV 覆盖完整的请求区间。

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256
```

将窗口报告发送到其他宿主时，请记录批准时该文件的 SHA-256，并通过 --expected-window-report-sha256 提供。比较器在读取混音或转换后的音频之前核验报告，比较成功后返回 windowReportIdentity。这样即可同时绑定已审核的检查点和报告的确切字节。

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --expected-window-report-sha256 REPORT_SHA256
```

接收端更改采样率时，请将单独导出的转换片段传给 --converted-media，用 --expected-converted-sha256 固定其 SHA-256，并通过 --end-rounding 声明 up 或 down。开始位置须对应接收端的整数帧。若取整后的片段末尾仍有输出，请将这些采样保留在转换 WAV 中，并用 --tail-frames 声明准确帧数。核验将已声明的片段、尾音及其范围之外的静音与接收端的完整混音比较。

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256 --converted-media CLIP_AND_TAIL.wav --expected-converted-sha256 SHA256 --end-rounding up --tail-frames 41
```

原生 Package C 验收测试可使用同一份保留试听凭证。运行开封复核测试时，通过 --playback-receipt 传入凭证 JSON。测试在重新打开和撤销后，将 C ABI 的诊断及操作判定与 Python 检查点的结果比对，并在两个阶段核验已保存 WAV 的字节。

对于同时需要预设和音频的 OSTFP，可在同一验收命令中添加 --required-assets-project 和 --required-audio。测试覆盖两项缺失、分别只提供一项、音频不匹配及两项恢复。部分恢复时保留原始数据，并阻止试听和离线渲染。两项都通过核验后，试听仍需检查已保留音频，离线渲染仍需检查调用条件和资源。C 的开封检查还要求验证附属文档才能读取完整工程。

```sh
python -B examples/sdk/replay-retained-revision-host.py
```

<a id="check-a-reviewed-archive-from-package-c"></a>
###### 在 Package C 中复核已评估的存档

Package C 宿主能够在一次调用中核对已审核的 SHA-256 并获得打开结果。如果存档发生变化，会保留当前字节标识，并在解析 ZIP 或读取提供的素材之前给出过期诊断。

从打开时的评估继续时，请传入其 `originalIdentity.sha256` 为 `--expected-archive-sha256`。接收方会在打开已授权文件、记录和清单之前核对所选归档，并继续检查所请求渲染的当前依赖项和 PCM。

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --inventory SCAN.json --assess-only
```

验收测试文件 portable-optional-audio.ostfp 包含位于另一条轨道上的可选外部 WAV，其起点在备用渲染区间之后。使用交接素材生成器的可移植重放选项生成该文件，再将对应的核验凭据传给评估命令。报告会标出缺失 WAV 在清单中的位置，并核验已保留的 PCM。如果该 WAV 被标为必需，接收端会阻止打开工程。参考接收端也会阻止与备用渲染区间重叠的其他音频片段，即使其起点晚于第一个 Tick。

重复指定 external-asset 选项，为清单中的每个素材 ID 提供一个已授权的本地文件。报告分别列出已验证的字节标识、缺失的素材以及文档中尚未解析的绑定。此测试中的外部 WAV 即使哈希值一致，也仍需要宿主绑定到对应的 Production 资源。提供该 WAV 不会改变已验证的备用渲染区间或 PCM。

```sh
python examples/sdk/receive-retained-effect.py portable-optional-audio.ostfp portable-optional-audio-report.json \
  --receipt-sha256 SHA256 --inventory SCAN.json --assess-only \
  --external-asset optional-audio external-audio.wav --external-asset optional-preset external-preset.bin
```

接收宿主完成扫描并找到已保存的效果器时，可以显式请求对应的原样状态数据。报告标识源音频、裁剪范围和目标范围。接收宿主负责加载状态并设置声道路由。若插件缺失，或接收方无法映射已保存的自动化轨或侧链，则拒绝原生恢复请求。备用 WAV 作为单独验证过的渲染结果保留。

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-state-output state.bin
```

为参考 CLAP 增益效果器准备阶梯自动化时，请提供已核对的原生参数映射。将保存的输入增益映射到参数 0，其线性增益实际取值范围为 0 到 2。报告给出绝对音频帧位置、实际值和归一化值。宿主在保存包络前核对已加载插件的参数。REAPER 在工程第 24,000 帧和第 30,000 帧切换增益，重新打开后得到相同的立体声 PCM24。本例支持阶梯自动化。

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"step"}
```

```text
EVIDENCE/
  source.ostfp  receipt.json  scan.json  dry.wav
  automation-map.json        plan.json
  before.project  before-observation.json  before.wav
  after.project   after-observation.json   after.wav
```

```sh
python examples/sdk/receive-retained-effect.py STEPS.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-automation-map automation-map.json --native-state-output state.bin
python examples/sdk/check-retained-native-automation-recall.py EVIDENCE
```

处理跨越速度变化的线性增益时，请声明线性插值、逐帧保持和最大事件数量。计划以紧凑的帧区段保存，接收适配器在声明的数量上限内逐帧发送数值。REAPER 测试使用了 30,000 个事件，重新打开后 PCM24 与参考信号最多相差一个码值。将相同的控制点用于普通原生线性包络产生了更大的差异，未通过此参考测试。

要重现重新保存的 OSTFP，请添加 --saved-archive 和 --expected-saved-sha256。参考程序先核验新归档的标识，并将每个成员与已审核原件比较，再启动原生宿主。预设仍需从本地提供且必须匹配保存状态。离线重放核验 256 和 509 帧分块的 PCM。实时回调需在实际宿主中单独测量。

对于包含必需外部预设的重开记录，把授权字节保存为 `preset.bin`。将首次保存的工程导出为 `restored.project`，将其中的原生状态导出为 `restored-state.bin`，并在 `restored-observation.json` 中以 `projectSha256` 和 `stateSha256` 记录两者的 SHA-256。其余两个阶段分别导出 `before-state.bin` 和 `after-state.bin`，并在各自观测中记录 `stateSha256`。初始状态必须与批准的输入一致。应用自动化后，效果器的保存状态可能更新。核对自动化后的两个状态，同时检查保存的增益点和解码后的 PCM。

使用 `--peer`，比较另一宿主重新打开后采集的 Float32 输出与 PCM24 输出。两组记录必须使用相同的 OSTFP、回执、必需预设和自动化计划。每个目录提供含 `name` 和 `binarySha256` 的 `host.json`。若宿主以 Float32 保存增益，在 `audio-profile.json` 中将 `mixdownEncoding` 和 `automationValueEncoding` 都设为 `float32`。核对先验证每个宿主的保存状态、增益点和 PCM。将 Float32 输出量化后，宿主间最多相差一个 PCM24 码。同一宿主重开前后的渲染字节必须一致。

```sh
python examples/sdk/check-retained-native-automation-recall.py PCM24_EVIDENCE --peer FLOAT32_EVIDENCE
```

要验证线性自动化在不同回调分块下仍能重现，请附上两组离线采集记录。每组记录保留播放回调跟踪、交错 Float32 输出和 PCM24 渲染。验证器检查观测到的工程时钟及块大小、两次渲染是否完全一致，以及与参考增益是否一致。参考测试观察到 256 帧和 480 帧的回调。实时安全性使用独立的验收测试。

```text
EVIDENCE/blocks/primary/  trace.json  callback.f32le  render.wav
EVIDENCE/blocks/peer/     trace.json  callback.f32le  render.wav
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native-automation-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"linear","delivery":"sample-hold-per-frame","maxEvents":30000}
```

固定增益恢复样例使用相同的干声裁剪和已保存增益检查两个宿主。把原始归档、交接凭据和干声 WAV 放在证据根目录中。在 primary 或 peer 中分别放置扫描结果、状态选择报告、宿主观测、保存的工程、提取的状态和渲染文件。检查工具将 PCM24 和 Float32 与同一增益参考比较，并核对各宿主重新打开前后的结果。

```text
source.ostfp  receipt.json  dry.wav
primary/ and peer/:
  scan.json     selection.json    host.json
  before.project  before-state.bin  before.wav
  after.project   after-state.bin   after.wav
```

```sh
python examples/sdk/check-retained-native-recall.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-native-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

要在同一次交接中验证必需的外部预设和线性增益，请生成测试文件 `portable-linear-required-preset.ostfp` ，使用选项 `--with-portable-replay`。使用相应的交接凭据，并将 `--external-preset` 传给 Python 接收工具，同时将 `--supplied-preset` 传给 JavaScript 检查工具。缺少预设时阻止预览，并返回 `SDK.UNRESOLVED_RESOURCE`，预设内容不一致时返回 `SDK.STALE_ARTIFACT`。使用正确的字节时，两个 SDK 都验证了备用 PCM 的 30,000 帧。接收方根据扫描结果决定是否提供 WAV。预设作为项目依赖项接受校验，并保留以供原生恢复。

采用测试矩阵保留两份预设拒绝报告。重放时，检查工具重新计算诊断，核对归档和交接凭据的标识，并确认两次拒绝均未生成 WAV。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-preview
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

复核使用效果器缺失与已安装的扫描、选择报告、保留 WAV、宿主报告、初次保存与重开工程及两次音频导出。Transit 还核对工程目录中的媒体副本。Windows x64 上，REAPER 和 Transit 均将相同音频放在 48 kHz 的第 12,000 至 41,999 帧。两款宿主各自重开前后的输出相同。REAPER 的 PCM 与期望完全一致，计入实测的单声道声像增益后，Transit 的立体声 Float32 输出在容差内一致。

要在验收矩阵中保留两款 DAW 的原生记录，请指定两份资料目录。运行器先重建 Portable DSP 测试素材，并使用 Python 和 JavaScript 核验数值渲染，再验证并原样保存两款 DAW 的输入文件，将结果单独记录。移动矩阵后，也可仅凭这些文件和保存的合成测试素材复核，无需启动 DAW。含工程绝对路径的资料请保留在本地。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff-replay --with-portable-replay
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-replay.ostfp artifacts/handoff-replay/portable-replay-report.json artifacts/handoff-replay/measurement.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/measurement.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/measurement.wav artifacts/handoff-replay/measurement.json
```

离线重放报告会在将裁剪后的源素材转换为浮点输入前进行预检，通过 SHA-256 和字节长度标识已审核的归档、Production 与 DSP 文档、源 WAV 和所提供的素材。Python 和 JavaScript 根据同一个已声明的图核对帧布局、延迟补偿和尾音。若为自动化准备了静态副本，报告会记录这一点并保留原始文档的标识。

分发验收会撤回必需的预设素材，然后再次写入同一个 WAV。重新评估会确认 OSTFP 归档标识一致，并阻止离线处理。先前的 WAV 得以保留，独立的 JavaScript 重放会核对阻止的操作和两个文件的字节标识。

第二个测试素材加入七帧延迟、三帧补偿偏移和七帧零输入尾音。处理产生 48,007 个原始帧，并从第 3 帧到第 48,002 帧比对共 48,000 帧。剩余尾音在保存的 Tick 范围之外。声明的尾音不足以覆盖对齐区间时，预览拒绝导出。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-delay-replay.ostfp artifacts/handoff-replay/portable-delay-replay-report.json artifacts/handoff-replay/delay.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/delay.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/delay.wav artifacts/handoff-replay/delay.json artifacts/handoff-replay/portable-delay-replay.ostfp
```

变速素材在源 Tick 480 之前使用 120 BPM，之后使用 240 BPM。在 48 kHz 下，源 Tick 0、480 和 960 分别对应第 0、24,000 和 36,000 帧。接收端从乐曲文件计算这些位置，并检查保存的两段 WAV 是否都对应 36,000 帧。即使变更速度并更新了文档摘要，只要保存的音频区间不再匹配，就会拒绝该项目包。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/tempo.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/tempo.wav artifacts/handoff-replay/tempo.json artifacts/handoff-replay/portable-tempo-replay.ostfp
```

<a id="receive-the-fallback-wav-and-an-authorized-external-wav-together"></a>
#### 同时接收备用 WAV 和已授权的外部 WAV

该双片段 DAWproject 示例在 48 kHz 下，将已核验的备用片段放在第 12000 至 41999 帧。从已授权的外部 WAV 裁取第 17 至 6016 帧，并放在第 48000 至 53999 帧。接收报告标识两个嵌入文件及片段之间的静音区间。请保留 OSTFP，以保存原有设备、设置和可编辑轨道。

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --output two-region.dawproject
```

使用 browser 选项指定本地 Chromium 可执行文件，即可在两个全新的进程中重新读取已保存的 ZIP，并各进行一次 Web Audio 离线渲染。使用 renders 选项传入从第 0 帧导出的两个单声道 PCM16 WAV，可核验接收应用中首次保存以及重新打开后的工程渲染。若存在差异，报告会指出首个不同的帧及其所在的片段或静音区间。

要复核此前导出的 DAWproject，请通过以下选项传入文件路径 `--verify-project` ，并提供当前 OSTFP、通过哈希固定的凭据以及已授权的外部 WAV。接收方重新生成预期的交换 ZIP，在打开浏览器或评估提供的渲染之前比较字节。不一致时会报告 `SDK.STALE_ARTIFACT` 在 `/receivingProject` ，并返回两个哈希。此检查针对导出的交换 ZIP 原始字节。通过下文的宿主捕获流程可以比较 DAW 原生会话及渲染音频。

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --verify-project two-region.dawproject --browser PATH_TO_CHROMIUM
```

在 Windows x64 上，Transit 0.7.6 直接打开 DAWproject，移动外部音频片段后撤销该操作，并在新进程中重新打开原生会话。REAPER 7.86 通过本地放置适配器接收两个嵌入 WAV 及其位置。两款 DAW 在重新打开前后均以 48 kHz 渲染 54128 帧。每款 DAW 的两次渲染在各自采集精度下完全一致。重放验证保存的片段边界、两个媒体副本及片段之间 6000 帧的静音。

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE
```

对于 Transit，将首次保存和重新打开后保存的原生工程放在 native 目录，并保留通过相对路径引用的媒体。采集根目录包含宿主元数据、四次时间线观察和两个立体声 Float32 WAV。对于 REAPER，保留首次保存和重新打开后保存的 RPP、所引用的媒体以及两个立体声 PCM24 WAV。请从第 0 帧开始以 48 kHz 无抖动导出。原生设备保留在原始 OSTFP 中。

如需后续复验，请保存已验证的本机会话捕获报告，并将其 SHA-256 与宿主审核记录一同保留。请提供 `--reviewed-native-report` 和 `--reviewed-native-report-sha256` ，在读取 DAW 捕获文件前将报告与当前 OSTFP 和交接凭据核对。随后将保存及重新打开的项目、素材和渲染标识与审核记录对照。过期的审核会返回 `SDK.STALE_ARTIFACT` ，并保留已有的输出。验收矩阵复验其保存的报告时也使用同一检查。

启动接收宿主前，请通过以下选项运行检查 `--assess-only` ，并提供当前归档、凭据、扫描结果及已授权的 WAV。通过后会返回固定审核记录、当前归档及派生 DAWproject 的哈希。渲染前还应由宿主核对原生会话中的片段和素材。

添加 `--host-slot primary` 或 `--host-slot secondary` 以及 `--host-executable PATH` 在启动前将本地宿主可执行文件与所选记录核对。此示例中的主位置对应 Transit，次位置对应 REAPER。检查程序计算可执行文件的哈希值，无需启动它。文件缺失时返回 `SDK.UNRESOLVED_RESOURCE` ，字节不一致时返回 `SDK.STALE_ARTIFACT`.

打包验收 ZIP 时，使用 `--native-launch-evidence` 纳入已保存的启动证据。解压后先核对 OSTFP、交接回执和原生验证报告，再核对保存及重新打开的项目、两段各 54,128 帧的立体声 Float32 渲染，以及片段间的精确静音。它还会复现 `SDK.STALE_ARTIFACT` 。重新打包的 OSTFP 导出内容和 PCM 字节相同，两个 WAV 的哈希值仍保持一致。录音来自 Windows x64 上使用空音频设备的 Transit。解压后可在没有 DAW 和音频设备的环境中复验。

如果接收应用以单位增益导出 48 kHz 立体声 PCM16，可将两个 WAV 传给 `receive-two-region-dawproject.py` 与 `--stereo-renders`。检查会按原始位置逐一核对两个声道，并报告首个不同的帧和声道。可保留最后一个片段之后的静音。

在另一项 Windows x64 测试中，LMMS 将两个经过验证的 WAV 打包为原生采样轨道，并使用相对媒体路径。原始项目、重开的包和移动后的包三次导出的立体声 PCM 共 96,000 帧，完全一致。三个静音区间也一致。两个片段在预期帧位置都与参考波形不同，片段内部的最佳对齐晚一帧，对齐后的最大差异为一个 PCM16 单位。严格位置校验仍会拒绝这些导出。

打包独立接收应用的录音时，使用 `--independent-receiver-evidence` 并同时提供启动检查的输入。验收 ZIP 包含原生项目及其相对路径素材、三个 WAV 和严格比较报告。复验将素材与 OSTFP 生成的导出内容核对，并在无需启动接收应用的情况下重新计算渲染的一致性和位置拒绝结果。

提供 Package C 消费者和启动检查素材后， `--live-package-c` 还会比较 Python 接收示例的外部素材判断。缺少可选 WAV 时，其独立区间无法解析，保留的渲染仍可使用。提供已审核的 WAV 后即可解析该区间。修改后的 WAV 会被拒绝，诊断指向 Manifest 中的摘要位置。重新打包的归档可以通过素材检查，但需要重新审核归档标识。

用途 `--instrument-pressure-evidence` 纳入已保存的乐器设备验证矩阵。复验核对已授权的预设、同音高音符的起止、首个声部的 Pressure、保持不变的第二声部，以及三条已测路径的数字 PCM。独立实例的增益路径必须在误差范围内与原生 Pressure 路径一致。未传递的对照须保留已测得的 PCM 差异。原生工程中保存了 Pressure 事件。复验使用 Windows 录制的数字数据。

用途 `--vst3-native-id-evidence` 纳入实测的单实例 VST3 路径。复验检查两音的起止、施加到 ID 17 的 Volume、保持原样的第二音，以及重新打开原生项目后记录的进程和数字端点 PCM。测试通过宿主时钟适配器发送 ID 17 和 23。修改报告中的字节长度无法让同一可执行文件哈希被视为另一宿主。

```sh
python examples/sdk/check-two-region-native.py PROJECT.ostfp RECEIPT.json SCAN.json EXTERNAL.wav \
  --receipt-sha256 RECEIPT_SHA256 --reviewed-native-report NATIVE_REVIEW.json \
  --reviewed-native-report-sha256 NATIVE_REVIEW_SHA256 --assess-only
```

在 Windows x64 上，驱动程序先执行这项检查，再用独立的 Transit 进程打开保存后和重新打开的项目。使用空音频设备进行离线渲染，两次都匹配 54,128 帧立体声 Float32。重新打包的 OSTFP 虽然生成相同的 DAWproject 和 PCM，仍在第三次启动前被拒绝，已有 WAV 的哈希保持不变。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --two-region-native-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="verify-the-installed-clap-gain-separately-from-the-retained-render"></a>
##### 分别核验已安装的 CLAP 增益与备用渲染

可选的 restored-gain 采集在 REAPER 中加载已保存的 CLAP 增益效果，对同一对片段进行验证。重放会从两份原生保存文件读取效果 ID、启用状态和状态字节。它对原干声 WAV 应用 0.75 的线性增益来重建第一个片段，并以单位增益核验外部片段。两次原生渲染均须与该立体声 PCM24 参考匹配，包括中间的静音区间。包含增益、滤波和延迟的备用 WAV 单独核验。

要直接重放该采集，请给原生核验命令添加 restored-gain 选项，并提供包含已安装效果扫描、宿主元数据、保存时及重新打开后的 RPP 和 WAV，以及所引用媒体的目录。如果采集目录中存在使用相对媒体路径的 restored-gain 子目录，验收矩阵会包含此项检查。

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE --restored-gain RESTORED_GAIN_CAPTURE
```

<a id="verify-the-restored-gain-during-playback"></a>
###### 在播放期间核验恢复后的增益

将回调采集凭据和两组跟踪文件放到恢复增益采集目录的 callbacks 子目录。重放将其绑定到同一个重新打开的工程和 CLAP 状态，读取每个播放块报告的工程帧位置，并用增益为 0.75 的原始 WAV 核验效果器输出。同时检查片段外的静音，并比较每次回调的耗时与其帧周期。在 Windows x64 下，REAPER 的虚拟音频设备在每次回调 256 帧和 1024 帧时均得到一致的 PCM。本记录只涵盖效果器插入点的输出。主输出、回调内存分配及阻塞 I/O 需要独立验证。

callbacks 目录包含 host.json 和 256、1024 两个子目录。每个子目录包含原始跟踪文件 trace.json 与立体声 Float32 采样 callback.f32le。验收矩阵会保留这些输入，并与离线状态验证一起重放。

Windows 的可选增益测试插件可记录重新打开工程后的播放资源活动。使用共享 MSVC 调试 CRT 构建 CLAP 示例，并启用 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` 和 `PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON`是的设置 `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` 指向已加载的测试二进制文件，启用计时和 PCM 跟踪，并运行一个受测增益实例。插件在处理前校准分配、释放和同步读取的检测。较早的跟踪记录仍可在没有资源数据的情况下重验。

报告统计回调线程上的调试 CRT 分配与释放，以及每次测量回调期间整个宿主进程的 I/O 计数增量。宿主的其他线程也可能增加 I/O 计数。阻塞等待、物理设备调度和调试 CRT 以外的分配尚未测量。

Set `OSTF_CLAP_CALLBACK_QPC_SPANS=1` 可记录同一批播放回调的 Windows QPC 边界及线程 ID。测试插件在处理开始前执行一次同步读取和一次短暂等待，并在激活线程上记录两个 QPC 区间。独立的系统跟踪必须包含这两个对照事件，并在无事件丢失的情况下覆盖播放区间。验证工具接收归一化的 Windows QPC 区间，报告受影响的工程帧。ETW 由外部工具采集和解码。

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py gain-replay.json external-qpc.json --gain-block-frames 256
```

<a id="correlate-independent-observations-with-a-recorded-playback-callback"></a>
###### 将独立观测与已记录的播放回调关联

提供已记录的 CLAP 回调 JSON、立体声 Float32 PCM 和归一化的外部 Windows 事件追踪。重放使用实际回调帧区间，包括块大小变化。归因文件 I/O 或等待前，它检查 QPC 频率、进程、线程、连续覆盖、事件丢失和两项校准对照。

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json --playback-pcm CALLBACK.f32
```

独立 Wait Chain Traversal 采样器可用 MSVC 和 Advapi32 构建。指定专用测试宿主的进程 ID 及毫秒时长。只有整个查询区间位于同一线程的已记录回调内时，才会归因。连续事件覆盖请用外部事件模式检查。

在进程 ID 和持续时间之后传入 `THREAD_ID`，即可只对同一个运行中宿主的指定回调线程采样。观察器会确认线程属于目标进程且仍在运行。重放时会将 `targetThreadId` 与所选回调核对，并拒绝来自其他线程的采样行。下面的原生对照试验在专用进程中创建实际阻塞的线程，并检查两种观察模式。

```text
cl /std:c++17 /EHsc examples/sdk/tools-editing/windows_callback_wct.cpp /Fe:callback-wct.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_callback_wct.py callback-wct.exe
callback-wct.exe PROCESS_ID DURATION_MS THREAD_ID
callback-wct.exe PROCESS_ID 1850
```

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py callback.json samples.json --playback-pcm callback.f32 --wait-samples
```

Windows x64 验收运行中，外部观察器校准了被阻塞的互斥体，并对宿主进程取得 44 次查询。89 次播放回调中没有任何一次完整包含查询区间。重放报告没有可归因样本，实时资格仍待确认。Windows Performance Recorder 拒绝该账号执行内核分析，此次无独立内核事件。 [独立采样素材](../../../../examples/sdk/fixtures/retained-preset-independent-wct.zip)

采样报告在 `unattributedByReason` 中按原因统计无法归属的查询。`other-thread` 表示该线程没有选定的回调。对于回调线程，`outside-playback` 表示查询完全位于所选时间范围之外，`crosses-callback-boundary` 表示查询只与回调部分重叠，`between-callbacks` 表示查询处于所选时间范围内，但与该线程的所有回调都不重叠。重放保留的测试素材时，43 次查询来自其他线程，1 次在播放范围之外。等待判定和实时验证要求保持原样。

<a id="compare-restored-gain-across-two-native-hosts"></a>
###### 比较两个原生宿主恢复后的增益

使用 `--restored-gain-peer`。运行采用验证矩阵时，将这些文件放在 `restored-gain-peer/` 目录。每个阶段使用独立的播放进程，并另行导出，以区分导出和播放回调。检查器确认两个宿主使用同一增益二进制和保存状态，验证项目路由和媒体路径，逐采样比较插入效果的输出，并按照两个片段的预定位置验证离线主混音。

Transit 在宿主报告的硬件设备上以 48 kHz 和 480 帧块大小播放。两个阶段的插入效果 PCM 均与参考一致，离线主混音也彼此一致。重新打开后，宿主进程的其他 I/O 计数增加了两次。操作来源、阻塞等待、物理输出和实时主混音均未验证。

<a id="compare-sustained-playback-with-the-windows-process-mix"></a>
###### 将持续播放与 Windows 进程混音进行比较

可选的主输出回环采集会重新打开已验证的第二宿主工程。WASAPI 记录进程混音，另一个跟踪记录增益插入效果。分别运行轮询与事件驱动采集。将采集记录和每种模式的原始 CLAP 跟踪、Float32 样本、数据包时钟及进程混音样本保存到第二宿主的 master-loopback 目录。重验时确认探针和插件跟踪指向同一个进程和时钟。对齐首个有声帧后，按照数据包时间戳比较完整的 216,000 帧，包括两个片段及其间和之后的静音。

Windows x64 上的 Transit 在两次采集中逐帧匹配。两种模式均记录了 680 个数据包，无不连续或时间戳错误标志，时间戳完整覆盖比较区间。插入效果输出逐采样匹配，处理耗时均在测得的回调周期内。本次验证覆盖 Windows 进程混音。物理输出和进程级 I/O 的来源尚未验证。

<a id="diagnose-shared-endpoint-differences-with-the-same-pcm"></a>
###### 用相同 PCM 诊断共享端点差异

独立的原生播放器将原始 Float32 离线主混音发送到 Windows。分别采集播放器的进程混音和共享端点，再与 DAW 的隔离端点采集比较。master-loopback 下的可选 endpoint-diagnostics 目录保存三份录音及采集记录。重验首先要求独立播放器的进程混音与离线主混音一致，随后分别报告端点波形、端点音量与会话音量、设备位置及 QPC 连续性。

```text
Player: portable_dsp_c_wasapi --sample-rate 48000 --play-reference-pcm MASTER.f32le START_FILE --blocks 520
Process observer: portable_dsp_c_wasapi --capture-process PLAYER_PID capture.f32le 48000 --packet-clock --event-wait --announce-ready
Endpoint observer: portable_dsp_c_wasapi --capture-isolated-endpoint PLAYER_PID capture.f32le 48000
```

Windows x64 的两个端点采集在有声区间具有完全相同的 PCM。端点主音量实测约为 −21.61 dB，两个会话的增益都是 1。应用实测比例后，最大采样误差为满量程的 3.42e-9。两组有声区间的设备位置都连续，但严格的数据包时间戳映射出现帧重叠。尚未验证端点的精确复现及物理输出。

<a id="replay-with-installed-sdk-packages"></a>
###### 用已安装的 SDK 软件包重验

在不包含 SDK 源代码的目录中准备重验脚本和测试素材。将两个 SDK 及其依赖安装到隔离位置，然后将安装路径传给检查工具。也可在此目录中使用打包后的 TypeScript 和 Python SDK 重验能力查询和离线 DSP 图。

```sh
python -B examples/sdk/check-sdk-adoption.py evidence --verify --npm NODE_INSTALL/node_modules/ostf-sdk-development --python-site PYTHON_INSTALL
```

三个成员缺失的测试均保留原始归档字节并返回 SDK.INVALID_MANIFEST，预览仍被拒绝。较早的本地 TypeScript 软件包只返回笼统的原因。当前 TypeScript 和 Python 软件包对缺失路径、JSON Pointer 和受影响素材 ID 的报告一致。诊断对比独立记录了本次使用的软件包和测试素材的标识。

<a id="replay-the-detached-adoption-bundle"></a>
###### 使用独立验收包重验结果

验收 ZIP 包含已验证的 SDK 软件包及离线依赖、参考 Tools 和宿主，以及保留的证据。请解压到空目录。同捆命令核对文件哈希，将 SDK 临时安装到隔离位置，再运行能力查询与 DSP 测试并重验保存的 Tools 事务和跨宿主音频比较。加入 live-tools 选项可重新运行两个参考宿主。在仓库中可使用打包命令从已完成的隔离重验目录生成 ZIP。

```sh
python -B examples/sdk/replay-adoption-bundle.py
python -B examples/sdk/replay-adoption-bundle.py --live-tools
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip
```

要收入已保留的 VST3 播放位置和主输出录制数据，请指定包含两项通过的宿主跳转检查的迁移后矩阵目录。压缩包会包含报告、宿主录制数据和 Python 重放脚本。另一台机器也能用同一命令，依据保存的文件独立校验音符、波形和音频数据包。

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --host-seek-evidence HOST_SEEK_MATRIX
```

要包含 44.1 kHz 双宿主立体声处理器证据，请将生成的测试素材放入 `fixture/`，将记录的标识放入 `hosts.json`，并将每份跟踪及其同目录的 PCM 放入 `first/` 或 `peer/`是的使用 `callback.json` 作为跟踪文件名。宿主记录标明各宿主构建、保存的工程、跟踪、播放模式和共用的 CLAP 模块。用已安装的 Python 和 npm SDK 运行矩阵，再将验证通过的证据对收入 ZIP。

```sh
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX \
  --python-site PYTHON_SITE --npm NPM_PACKAGE --clap-stereo-processor-host-pair HOST_PAIR
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip \
  --stereo-sidechain-evidence STEREO_MATRIX
```

ZIP 包含这些证据时，常规回放会核验两段处理器采集，并使用两套随附的 SDK 运行保存的图。宿主记录保留 Windows 音频设备和软件输出模式。

如需包含 Windows x64 的 Package C ABI 预览，请准备已安装的 DLL、独立 C 调用程序、导入库、头文件、共用 OSTFP 交接测试素材和第三方许可声明。验收包默认核对这些文件的哈希。请在 Windows x64 上显式运行本机调用程序，以比对五个外部素材用例，以及可选素材缺失和素材 ID 重复这两个对照。

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --package-c-evidence PACKAGE_C_STAGE
python -B examples/sdk/replay-adoption-bundle.py --live-package-c
```

本机读取器 CI 在 Windows、Linux 和 macOS 上都使用迁移安装位置后的包来构建独立 C 调用程序。每个运行器执行相同的五个外部素材用例和两个对照。矩阵比较测试素材的 SHA-256 标识，并记录各次运行的 ABI 版本、平台、架构及调用程序标识。

要验证从素材恢复到编辑审核的判定，请在仓库根目录运行 Python 参考测试，并传入已安装的 C 使用方程序。

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C
```

测试会创建带有必需预设的演示乐曲包临时副本。预设缺失或内容不匹配时，诊断代码、目标、指针和原因必须一致。预设校验通过后即可读取，编辑仍须审核依赖项。测试会确认宿主保留归档字节，且不提交 Tool 请求或添加撤销记录。原生读取器矩阵会比较三个操作系统的结果。

指定 JavaScript 参考运行环境时，综合原生验收也会用 JavaScript 打开原始 OSTFP，重新核验必需素材，并将保存的 WAV 与 Python 导出逐字节比较。没有记录声明版本对的现有版本 1 交接报告仍会检查原始归档标识与判定。记录了版本对的报告必须与声明一致。

将同一命令传入导出的交接素材及其报告经审核的 SHA-256，可验证恢复预设后的保留试听。C 使用方与 Python 宿主针对同一归档比较预设缺失、不匹配及核验通过的结果。素材未解析时必须拒绝试听。核验后选定 WAV 的摘要必须与已审核的值相符。过期凭据必须保留已有 WAV。JavaScript 回放独立验证同一交接素材。

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C --retained-handoff HANDOFF_DIR --handoff-report-sha256 REPORT_SHA256
node examples/sdk/check-ostfp-handoff.mjs HANDOFF_DIR
```

恢复后导出时，请提供上次评估得到的原始 OSTFP 的 SHA-256。接收端在打开宿主提供的任何素材前先核对该值。ZIP 已变更或必需的预设已撤回时，接收端会拒绝导出并保留已有 WAV。

```sh
python -B examples/sdk/ostfp_handoff_preview.py SONG.ostfp RECEIPT.json NEW.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 RECEIPT_SHA256 --expected-archive-sha256 ARCHIVE_SHA256 --external-preset PRESET.bin
```

原生读取器矩阵使用可移植重放素材核对含线性自动化的同一项目，依次检查提供预设、撤回预设和重新提供同一预设。确认素材后，Package C 表示可以继续检查具体操作。脚本宿主执行离线检查，恢复后导出的 30,000 帧 WAV 必须与首次导出的 WAV 逐字节一致。

对于经过审核的直接音符力度编辑，请预览确切的 Core 输出，并保留该输出与原始归档的标识。宿主批准范围和预览后，将授权的外部字节和已审核 Score 的标识传给对应版本的写入接口。

```ts
const staged = await writeOstfpNoteVelocities(archive, archiveIdentity, limits, target, selection, changes, {
  candidate: true, externalAssets: assets, reviewedScore,
});
```

```python
staged = write_ostfp_note_velocities(
    archive, archive_identity, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selection,
    changes=changes, candidate=True, external_assets=assets, reviewed_score=reviewed_score,
)
```

此路径要求调用方提供所有已声明的外部素材。写入接口会验证归档、素材和生成的 Score，再返回供宿主保存事务使用的暂存字节。外部引用和未修改成员的字节会保留。仅含路由的 Production 引用会重新绑定，需要进一步审核的不透明 Manifest 字段或伴随文档会拒绝处理。参考宿主默认的提案前审核继续生效。

两个参考宿主都提供两步事务。将第一个选择文件的模式设为 preview。宿主记录预览乐谱及其 SHA-256，无需写入检查点。审核乐谱后，将同一选择切换到 preview-apply 模式，并提供已批准的哈希和提案文件。为两个命令分别使用已存在的输出目录。

```sh
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
node examples/sdk/tools-editing/host.mjs SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

应用命令读取保留的提案，并验证生成的乐谱与已批准的哈希一致。Python 宿主通过 SQLite 修订号保护保存和撤销。JavaScript 宿主在独占暂存文件的保护下比对工作文件的准确字节，然后再替换文件。请为该文件使用统一的写入规则，并在集成 DAW 项目时使用 DAW 自己的修订事务。验收测试在宿主之间交换提案，比较保存的 OSTFP 字节，重新打开乐谱并执行撤销。预览发生变化或保存发生冲突时，保留较新的状态。 [验收测试](../../../../examples/sdk/tools-editing/test_preflight_project_edit.py)

在 Windows x64 的 DAW 测试中，使用 Python 宿主在恢复素材后生成的输出，将审核通过的力度应用于原生 MIDI 片段。预览保持片段原样，应用时仅修改所选音符的力度。保存编辑后的项目并重新打开，MIDI 字节保持一致。原生撤销恢复了初始 MIDI 字节，重新打开恢复后的项目也得到同样的结果。检测到并发编辑后，测试拒绝了过期的原生撤销。SQLite 的 OSTFP 事务与原生 MIDI 编辑通过本地桥接分别验证。

若要验证候选发行版，请在 Linux 上解压并运行该包，提供原始 ZIP 和候选版本的 `verification.json`。该命令将解压文件与原始 ZIP 核对，并把重放结果绑定到候选 npm 和 Python 软件包的摘要。同版本但字节不同的已安装包会被拒绝。

```sh
python -B examples/sdk/replay-adoption-bundle.py --bind-distribution ACCEPTANCE_ZIP VERIFICATION_JSON > bundle-replay.json
```

Append `--adoption-bundle ACCEPTANCE_ZIP bundle-replay.json` ，其位置在版本验证参数之后，传给 `verify_sdk_distribution_matrix.mjs` 即可将绑定结果与版本重放结果一同保留。此可选验证要求重放两项已保存的宿主跳转对照，以及常规的能力检查、离线 DSP 和已保存的 Tools 事务。构建版本时会检查源代码 ZIP 是否包含重放脚本、打包工具及其输入。

<a id="replay-a-detached-portable-dsp-installation"></a>
###### 重验独立安装的 Portable DSP

Portable DSP 验收 ZIP 包含特定平台的安装文件、C 头文件、CMake 元数据、调用示例以及 SDK 检查所用的图素材。重验加载同捆库并检查 ABI 和导出符号，然后比较 44.1 和 48 kHz 的增益、滤波、延迟和侧链 PCM。CMake 调用示例还可构建用于拒绝旧版 ABI、新版 ABI、能力缺失、导出缺失和重复能力 ID 的对照库。这些检查覆盖离线处理和加载时的预检。

```sh
# Run from the extracted Portable DSP acceptance ZIP.
python -B examples/sdk/replay-portable-dsp-acceptance.py
# Build the ZIP from an installed prefix, from the repository.
python -B tools/package_portable_dsp_acceptance.py INSTALL_PREFIX INSTALLED_LIBRARY Portable-DSP-C-ABI-Acceptance.zip
# Replay the ZIP from a fresh extraction, including both CMake consumer checks.
python -B tools/verify_portable_dsp_acceptance.py Portable-DSP-C-ABI-Acceptance.zip
```

独立的 C ABI 验收包也包含压缩器时序测试。它使用包中安装的共享库，验证 44.1、48 和 96 kHz 的立体声输出。宿主将 10 ms 的起音和 20 ms 的释放换算为各采样率的整数帧，并在 20 ms 时切换压缩曲线。每种采样率下，单块与不等长分块必须生成完全相同的 Float32 字节。测试使用包络解析解逐帧校验。这是预先准备过的 C ABI 离线测试。

```sh
python -B consumer/test_portable_dsp_compressor.py INSTALLED_LIBRARY
```

CLAP 侧链预览的起音为 0 ms，释放为 50 ms。参考宿主在 20 ms 改变阈值，在 30 ms 将检测输入静音。测试在 44.1、48 和 96 kHz 下比较单次回调和不等长回调，并逐帧核对立体声输出与包络解析解。Windows Debug 构建另有命令测量回调的堆内存和 I/O，并用阳性对照验证检测能力。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_timing.py CLAP_HOST SIDECHAIN_MODULE
CLAP_HOST SIDECHAIN_MODULE --sidechain-process-check 48000 256
```

要复现独立宿主测试，在 48 kHz 下将生成的立体声主输入 WAV 和单声道检测输入 WAV 从工程第 0 帧导入。检测输入仅送至侧链。将压缩比设为 3:1，并在第 10560 帧将阈值从 -12 阶跃至 -24 dBFS。设置 OSTF_CLAP_NOTE_TRACE_DIR，并启用 OSTF_CLAP_CALLBACK_TIMING、OSTF_CLAP_CALLBACK_PCM 和 OSTF_CLAP_PARAMETER_TRACE。播放至第 14400 帧，在另一个进程中重新打开已保存的会话并再次录制。核验程序读取宿主播放位置和参数事件，并将 Float32 PCM 与检测输入在第 11040 帧静音后的解析释放曲线进行比较。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_DIRECTORY
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json
```

准备和验证其他采样率的素材时，在两条命令中均指定 --rate 44100 或 --rate 96000。秒制时刻保持一致。比较区间为 150 到 300 ms，阈值于 220 ms 改变，检测输入于 230 ms 静音。若从第 0 帧离线导出立体声 Float32 WAV，请通过 --rendered-wav 提供它，以便与回调 PCM 的对应区间逐字节比较。工具要求实测回调采样率与指定值一致，并拒绝其他采样率的跟踪记录。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_44100 --rate 44100
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 44100 --trace RENDER_TRACE.json --reopened REOPENED_RENDER_TRACE.json --rendered-wav RENDER.wav
```

使用 --peer-trace 比较另一个实测采样率相同的接收宿主。送达 CLAP 的阈值必须以 dBFS 表示。如果宿主使用归一化控件，请核验插件实际收到的映射值。在 96 kHz 下，两种宿主分别以 144 帧和 1024 帧的块离线导出，均在工程第 21120 帧送达阶跃。比较区间的 14,400 帧立体声 PCM 逐字节一致。第二个宿主用静音设备另行播放时，以 512 帧为块得到了相同的 PCM。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 96000 --trace FIRST_HOST.json --reopened REOPENED_TRACE.json --peer-trace SECOND_HOST.json
```

使用 --rate 48000 和 --cycles 8 检查八秒连续播放。在每个整秒之后 220 ms 重复切换阈值，并在下一个整秒恢复至 -12 dBFS。生成的检测输入在各整秒之后 230 ms 静音。从第 0 帧起比较完整回调区间，包括释放和下一次起音。报告列出事件偏移、回调实测最长耗时和耗时超过块周期的回调数量。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare SUSTAINED_FIXTURE --rate 48000 --cycles 8
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json --rate 48000 --cycles 8
```

通过 --wait-samples 提供同一次运行独立采集的 Windows 等待链 JSON。核验器使用 PCM 核验选中的同一批回调，核对进程和 QPC 频率，仅归属完整落在记录线程的一个回调之内的样本。如果 PCM 在播放停止后才达到采集上限，仍可核验完整播放区间。播放区间有缺口或回调只记录了一部分时，核验将拒绝。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --wait-samples WINDOWS_WAIT_SAMPLES.json
```

若要使用事件验证同一次播放，请通过 --kernel-events 提供规范化的 Windows 内核调度等待与文件读取事件。核验器要求两项阳性对照、所选回调线程的完整覆盖以及零事件丢失。结果包含受影响的项目音频帧和输入事件的 SHA-256。通用实时执行仍需单独验证。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --kernel-events NORMALIZED_KERNEL.json
```

新采集时，请通过 --raw-kernel 提供 record_windows_kernel_playback.py 输出的 JSON。核验器根据记录的进程、时间范围以及回调和对照线程选择事件。已确认属于同一进程的后台线程可用 --observe-thread 添加。结果保留原始输入的哈希。启动内核采集需要使用获准通过 WPR 收集系统事件的 Windows 帐户。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --raw-kernel RAW_KERNEL.json
```

Windows x64 静音设备的两次测试中，每次 750 个回调均未超过块周期，重新打开后全部 384,000 帧立体声 PCM 一致。Debug CRT 在回调线程上观察到零次分配和释放。实测区间内，宿主进程分别记录了 19 和 45 次其他 I/O 操作。这些计数覆盖整个进程。操作所属线程和是否阻塞需另行测量。

使用收录 ZIP 复核保留的 96 kHz 实测结果。ZIP 包含五份回调记录和四份 Float32 混音。命令核对独立提供的归档摘要、事件位置以及精确的 PCM 区间。记录标识了原始宿主构建、插件和工程。复核只需要 ZIP 中保留的观测数据。

```sh
python -B examples/sdk/replay-clap-sidechain-automation-bundle.py examples/sdk/fixtures/clap-sidechain-automation-captures.zip --expected-sha256 973a44bc2821b0f0e0c1afb248221f06721d2b6db5fc56976a987314b44a995f
```

[回调收录 ZIP](../../../../examples/sdk/fixtures/clap-sidechain-automation-captures.zip)

独立 Windows 宿主在重新打开会话前后，均在 144 帧回调块的偏移 48 处送达阈值阶跃。所比较的 7200 帧立体声 PCM 逐字节一致。重新打开后，在实测 DSP 时段内，回调线程的 Debug CRT 分配与释放以及进程的 I/O 操作均为零。跟踪采集开销、内核等待和更长时间的播放需要另行测试。

SDK 分发工作流在 Linux、macOS 和 Windows 上分别构建并验证此 ZIP。每项成功的作业上传 ZIP，并记录其 SHA-256、已检查的运行时功能清单和 CTest 结果。记录涵盖迁移后的 C ABI 安装、离线 PCM 和拒绝用例。实时宿主的验证结果单独记录。

比较任务要求三个操作系统使用同一源码提交。任务核对各归档与重放记录，并检查测试素材哈希、公共 C 符号名、能力 ID、ABI 修订版、离线 PCM 和拒绝结果是否一致。各平台分别保留其架构和库哈希。

另一个 Windows 参考宿主使用共享调试 CRT 验证密集的增益变化。在 48 kHz 下，它分别按照 256 和 480 帧的块大小检查了 30,000 帧。校准检测到了分配、释放和读取，实测处理窗口中的调试 CRT 分配、释放及进程 I/O 计数增量均为零。

```sh
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 256
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 480
```

<a id="export-a-retained-window-placed-later-in-the-score"></a>
#### 导出放置在乐谱中间的保留音频区间

带偏移的素材把备选音频放在 Source Tick 240，并保留 Tick 480 的速度变化。原始输入和保留音频使用不同的非零起始帧。接收方在渲染前读取保存的区域范围，并仅与保留区域的样本比较。导出整个成员时保留原 WAV 字节。裁剪导出会用选中的样本写出新 PCM16 WAV，并保留 OSTFP 内的原成员。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/handoff-replay/offset.wav --channel source --start-tick 240 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/offset.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/offset.wav artifacts/handoff-replay/offset.json artifacts/handoff-replay/portable-offset-replay.ostfp
```

<a id="check-the-retained-waveform-with-an-independent-windows-media-reader"></a>
#### 使用独立的 Windows 媒体读取器检查保留的波形

可选的 Windows 探针通过 Media Foundation Source Reader 打开导出的 WAV。它要求原生 48 kHz 单声道 PCM16，禁用格式转换器，并读取从媒体时间零到流结束的 PCM。验收程序核对 WAV 与绑定的 OSTFP 备选音频，对比操作系统读取的 PCM 字节，并记录乐谱 Tick 边界、保留音频帧范围和延迟对齐后的原始处理图范围。该检查测量离线文件读取，不打开音频设备。 [Media Foundation 源读取器](https://learn.microsoft.com/en-us/windows/win32/medfound/processing-media-data-with-the-source-reader)

```bat
cl /nologo /std:c++17 /EHsc /W4 /WX /O2 examples\sdk\windows-media-foundation-wav.cpp /Foartifacts\media-reader.obj /Feartifacts\media-reader.exe mfplat.lib mfreadwrite.lib mfuuid.lib ole32.lib
python examples/sdk/check-retained-wav-native-reader.py artifacts/media-reader.exe artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav artifacts/tempo-media-observation
```

如果 OSTFP 包含必需的交接凭据，请在原生读取器检查中指定 --expected-archive-sha256 和 --receipt-sha256。参考宿主会先核对附属文档和目标音频，再将经过验证的 WAV 传给原生解码器。读取观测记录经审查的附属文档标识。即使 PCM 相同，接收记录的 DAWproject 导出报告也必须标识同一附属文档。

如果保留渲染所引用的 Production 音频片段全部静音，就没有试听候选项，即使这些片段属于未选用的 Comp。未静音的已选用 Comp 仍可作为需进一步检查的候选项。Package C、Python 和 JavaScript 在已测试的用例中给出相同判定。完整的选段组选择仍由版本读取器检查。

当有限范围的读取器能从已验证的 Production Session 和 Portable DSP 文档中识别全部保留渲染候选项时，Package C ABI 1 的打开报告可包含 retainedAudioCandidates。条目包含候选项、设备、处理图、已绑定音频素材和已保存片段的 ID。当选段组的成员关系与静音标志一致时，已保存片段 ID 包含已保存的活动 Comp 的实体化输出。如果成员关系无法确认或配置未知，该字段可能省略。Comp 片段时序和 Visit 覆盖需要由对应版本的读取器检查。是否可试听仍取决于操作状态。

打开预检可以说明无法根据已保存选段组成员关系列出保留渲染候选项的原因。重复引用报告 conflicting-region，引用的片段缺失报告 missing-region，已保存的活动 Comp 缺失报告 missing-active-comp，通道无法承载该组选段时报告 invalid-take-group-channel。诊断包括已校验的 Production 成员、引用的 JSON Pointer，以及片段或选段组 ID。完整版本读取与渲染仍各自执行检查。

片段重复引用、片段所属通道不一致，或静音标志与已保存的选择冲突时，报告 conflicting-region。诊断指向相应引用或片段的 mute 字段。

保留渲染引用的片段缺少 mute 字段或其值不是布尔值时，C、Python 和 JavaScript 会在相同的 Production 成员和字段处返回 SDK.INVALID_MANIFEST，并报告相同的片段 ID。版本读取、编辑、试听和渲染会被阻止。经过校验的乐谱概览和原始归档仍可使用。

在 Windows 上，Python 参考宿主在目标卷暂存新 OSTFP，然后通过拒绝覆盖已有文件的重命名完成保存。JavaScript 交接示例可使用显式选定的 Python 读取器以同样方式保存 WAV。两条路径均可在 exFAT 上运行。未指定 Python 读取器时，JavaScript 使用硬链接。

<a id="hand-the-retained-region-to-a-dawproject-timeline"></a>
#### 将保留区域交给 DAWproject 时间线

另一次 Windows x64 测试使用 Transit 0.7.6 的空音频后端直接打开了此次导出。片段从帧范围 [12000, 42000) 移至 [0, 30000)，撤销操作恢复了原始位置，随后在新进程中重新打开了保存的工程。采样率为 48 kHz 时，保存的单声道素材与参考 PCM 完全一致。应用预期的 -3 dB 增益后，立体声导出每个声道的最大误差为 1.12e-8。

将包含必需凭据的当前导出与两份归档的 Windows 宿主收录所用 DAWproject 比较。仅排除 Application 的版本属性后，WAV、编排和路由一致。重新验证原收录后，48 kHz 下第 12000 至 42000 帧仍匹配。

如果 OSTFP 包含必需的参考交接凭据，请在 DAWproject 预览与导出时都指定 --expected-archive-sha256 和 --receipt-sha256。审查记录指出保留在原 OSTFP 中的文档。经检查的 DAWproject 保持相同音频和绝对帧范围。

该示例将一个经过核对的保留音频片段写入 DAWproject ZIP。在源 Tick 推导出的准确帧位置以秒为单位定位，并嵌入已核对的 PCM16 WAV。源 OSTFP 单独保留。导出报告列出了省略的已静音原路由、原生设备和预设、Score 与速度图。片段跨越速度变化时仍采用原有绝对音频位置。

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/retained-offset.dawproject
```

带必需预设的偏移测试样例使用相同的时间位置。请提供授权预设和可信报告的哈希。缺少预设字节或哈希不匹配时停止导出。报告记录已核对的预设，DAWproject 包含保留的片段及其 WAV。重复导出到同一路径时会保留现有文件。

带必需预设的线性增益样例可以使用相同的导出和接收检查。导出器应用已保存的自动化后校验 PCM，并记录已渲染进音频的自动化轨 ID，以及省略可编辑自动化的情况。保留 OSTFP 即可恢复原始自动化轨和预设引用。原生音频读取器和接收检查器会同时核对自动化轨 ID 和预设。

保存前可先检查转换内容。预览会标识目标片段及其音频、保留在 OSTFP 中的源数据，以及已渲染到音频中的自动化。每项省略均包括成员路径和 JSON Pointer。导出时传入预览给出的哈希，以拒绝已审查的输入或输出发生变化的情况。将预览保存为 conversion-review.json 可随接收证据一同复核。

```sh
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json --external-preset PRESET --preview > conversion-review.json
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json OUTPUT.dawproject --external-preset PRESET --review-sha256 REVIEW_SHA256
```

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-required-preset.ostfp artifacts/handoff-replay/portable-offset-required-preset-report.json artifacts/required-offset.dawproject --external-preset artifacts/handoff-replay/external-preset.bin --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

测试接收端 DAW 时，请向原生 WAV 读取检查也提供必需预设，并将 DAWproject 导出报告传给接收端验证器。它会核对源 OSTFP、交接报告、WAV、PCM 和预设标识，因此即使另一 OSTFP 产生相同片段，也不能用它的观察记录替代此次采集的来源。

```sh
python examples/sdk/check-retained-wav-native-reader.py READER REQUIRED_OSTFP HANDOFF_RECEIPT WAV SOURCE_OBSERVATION_DIR --external-preset PRESET
python examples/sdk/check-retained-dawproject-capture.py DAWPROJECT TIMELINE_JSON SOURCE_OBSERVATION_DIR/report.json SAVED_PROJECT EXPORT_WAV --export-start-frame 0 --host-build HOST --receiving-timeline RECEIVING_TIMELINE --handoff-report DAWPROJECT_EXPORT_REPORT --float-render-gain-db -3 --float-render-channel left
```

要离线重放直接导入测试，请按下列名称整理本地证据。源读取报告描述导入前的 WAV，接收时间线记录导入、移动、撤销和重新打开。保存的媒体是宿主复制的单声道 Float32 文件。重新打开后的 WAV 是从第 0 帧开始的立体声 Float32 混音，两个声道的声明增益均为 −3 dB。检查工具会重新生成 DAWproject，无需启动宿主即可核对已保存的观测。

如使用不同的录音布局，请提供音频配置。增益列表记录比较前确定的各 Float32 输出声道的预期增益。PCM16 混音使用空列表时要求单声道 PCM 完全一致。重放时即使需要规范旧的轨道引用，也仍通过原始 DAWproject 的哈希识别宿主实际打开的文件。

```json
{"mediaEncoding":"pcm16","mixdownEncoding":"float32","gainsDb":[-3]}
```

```text
source.ostfp              preset.bin
receipt.json              handoff.dawproject
export.json               project-timeline.json
source-reader.json        receiving-timeline.json
saved.project             saved-media.wav
reopened.wav              audio-profile.json (optional)
```

```sh
python examples/sdk/check-retained-dawproject-evidence.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

要直接从已审查的 OSTFP 复核接收证据，请通过 --expected-archive-sha256 和 --receipt-sha256 提供事先确认的摘要。验证工具会从原始文件重新生成 DAWproject，并核对宿主保存的素材、撤销和重新打开的观测以及混音导出。此模式下 source-reader.json 可省略。报告将已审查的 OSTFP 和交接凭据重放标记为验证依据。

要将已审查的接收证据纳入采用矩阵，请同时指定 --retained-dawproject-evidence 和 --retained-dawproject-review ARCHIVE_SHA256 RECEIPT_SHA256。矩阵将两个摘要与结果一同保存，并在 --verify 时再次使用这些值。包含原生读取器观测的既有证据仍可用原命令记录和复核。

比较两个宿主时，请提供第二份接收记录。两份记录必须指向同一个 OSTFP、交接凭据、内嵌 WAV 和规范化后的编排。即使其中一个宿主使用旧轨道引用，结果仍会列出各宿主实际打开的 DAWproject 的哈希。旧布局的导入拒绝记录应与成功的记录一同保留。

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence PRIMARY --retained-dawproject-peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

导出报告记录乐谱、制作文档、DSP 图、原始输入、效果设置和保留的 WAV 的 SHA-256 及字节数。接收证据检查程序根据原始 OSTFP 和回执重建这些标识，并核对已保存的工程和录制的 PCM。仅凭原生读取报告时，渲染来源仍待核验。复核使用归档 DAWproject 中记录的导出器版本。

使用已保存的关联记录，可在新进程中重新核验接收端工程的证据。请提供先前单独核验过的 OSTFP 归档和回执的 SHA-256。关联记录标识确切的原生工程、保留音频、混音导出和来源。请将其与工程一起保存。使用其他原生工程存档时需重新核验。

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding BINDING.json
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --reopen-binding BINDING.json
```

替换原生工程存档时，请在提供新捕获记录的同时指定先前的捕获目录和关联文件。接收端核对前后两份工程和先前的关联记录。原始来源、保留渲染的输入标识、采样率和片段帧范围必须一致。每份混音按各自声明的音频配置核验，因此原生工程和混音文件的字节可以不同。

```sh
python examples/sdk/check-retained-dawproject-evidence.py NEW --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding NEW-BINDING.json --previous-save PRIMARY BINDING.json
```

在 DAW 内编辑并重新保存时，请分别记录打开旧工程、编辑后和重新打开新工程时保留片段的位置。将接收时间线的 inputMode 设为 native-resave，并在 previousSavedHostProjectSha256 中填写旧原生工程的哈希。依次记录 open、edit 和 reopen 阶段。使用同一个替换命令提供之前的证据和关联记录。接收端在写入新记录前会核验旧工程。

如果重新保存原生工程时移动了保留片段，HANDOFF_CLIP_RANGE_CHANGED 会指出发生变化的阶段与帧范围字段。如果声明的范围一致但重新打开后的混音不同，HANDOFF_RENDER_CHANGED 会指出时间线中首个不同的帧。保留先前的关联记录，使用撤销恢复已核验的位置，再重新保存并打开。再次提供先前的关联记录，以核验新存档与音频。

如果 DAW 接收的是提取出的 WAV，请将 inputMode 设为 audio-media，并在 inputWaveSha256 中记录实际导入 WAV 的 SHA-256。依次记录 import、place、undo、redo 和 reopen。核验程序先将导入的 WAV 与 DAWproject 内的文件精确比对，再检查片段位置和混音。后续原生工程编辑与重新保存使用已核验的初始关联记录。

安装 Python SDK 并准备仓库的基准文件后即可运行验收测试。测试会在临时目录中生成接收工程的测试数据，使用原始 OSTFP 和 PCM 检查必需预设缺失或不匹配、恢复、移动片段、撤销及重新打开新的关联记录。接收工程使用专门制作的测试数据。SDK 预检、DSP 重放和比对均实际执行。

```sh
python tools/bootstrap_baseline.py
python -B examples/sdk/test_ostfp_handoff_preview.py RetainedPreviewTests.test_retained_binding_replay_recovers_required_preset_and_undo
```

导出时在编排的 Lanes 节点上设置保留音轨的引用，并在其下保存片段列表。架构和浏览器检查也可读取在 Clips 上设置引用的旧文件。两种布局的内嵌 WAV 和片段的绝对范围完全一致。

如果接收端遗漏早期单区段交接文件中的片段，此示例会将轨道引用从 Clips 移到外层 Lanes。先将输入与保存的时间线和 OSTFP 音频观测记录核对，再写入新档案。保留内嵌 WAV、元数据和片段位置。已采用当前结构的档案按原字节复制。Windows 接收 DAW 能打开转换后的结构、通过撤销恢复片段位置，并在原生保存和重开后重现所核验的波形。即便上一会话运行在 44.1 kHz，直接导入也会使用 48 kHz。

```sh
python examples/sdk/upgrade-retained-dawproject.py LEGACY.dawproject REOPENED.json NATIVE_READER.json UPGRADED.dawproject
```

使用示例验证器和上游 Project 与 MetaData 模式重新打开归档。验证器核对片段边界、通往主总线的唯一保留路由，以及嵌入 WAV 的标识。在兼容 DAW 中导入与播放仍需单独采集。 [DAWproject 格式与模式](https://github.com/bitwig/dawproject#format-specification)

```powershell
./examples/sdk/check-retained-dawproject.ps1 -Project artifacts/retained-offset.dawproject -ProjectSchema Project.xsd -MetadataSchema MetaData.xsd -ReferenceWave artifacts/handoff-replay/offset.wav -FirstFrame 12000 -EndFrame 42000
```

<a id="render-the-saved-dawproject-clip-in-a-browser"></a>
#### 在浏览器中渲染保存的 DAWproject 片段

可选的无头 Chromium 检查会重新打开 DAWproject XML 和嵌入的 WAV。Web Audio 解码音频，并按片段时间经保存的保留路由调度。检查逐样本按最近值量化为 PCM16，并确认片段前后静音。它记录量化前 Float32 的最大差异。本地测试服务器仅监听回环接口。 [Web Audio 离线渲染](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/startRendering)

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio
```

指定可选的输出采样率可在接收浏览器中测试重采样。启动接收过程前先核验原始 48 kHz WAV 及 PCM 哈希。此示例要求片段起点落在整数输出帧上，终点向下取整，仅包含完整帧。工具对比重采样后的 Float32 缓冲区和放置到时间线后的片段，并检查前后静音。在 Windows 上，Chromium 将源帧 12000 至 42000 放置到 44.1 kHz 的输出帧 11025 至 38587，终点提前半个输出帧。这是离线接收策略，保存的封装及内嵌 WAV 继续使用源采样率。

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio-44100 --output-rate 44100
```

要比较另一条接收路径，请为 Web Audio 示例指定 --pcm16-window。它从第 0 帧渲染两秒，输出 PCM16 的 mixdown.wav 和 clip.wav，采用就近舍入，中点取偶数。使用 --output-rate 44100 时，请用 --end-rounding down 与原始检查点窗口核验。Windows x64 实测中，48 kHz 的 [12000,42000) 对应无尾音的 [11025,38587)。DAW 示例观测到 [11025,38588) 和 41 帧尾音。两次比较分别以各接收端转换后的音频为回放核验依据。

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json WEB_CAPTURE --output-rate 44100 --pcm16-window
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json WEB_CAPTURE/mixdown.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --converted-media WEB_CAPTURE/clip.wav --expected-converted-sha256 CLIP_SHA256 --end-rounding down
```

要在另一台计算机上验证已保存的 DAWproject，请提供项目、PCM 窗口报告及检查点的可信 SHA-256。接收方先验证项目，再将离线 PCM 与同一 OSTFP 中已审核的窗口进行比较。结果记录在 reviewedWindow 中。

接收方在启动浏览器前核验报告和检查点的哈希、原始 OSTFP 归档的标识、源采样率及片段范围。如果不匹配，将返回指明相关字段的诊断，且不会创建捕获目录。比较渲染后的 PCM 时会再次核验报告。

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json VERIFIED_CAPTURE --output-rate 44100 --pcm16-window --reviewed-window WINDOW.json --expected-project-sha256 PROJECT_SHA256 --expected-window-report-sha256 WINDOW_SHA256 --expected-checkpoint-sha256 CHECKPOINT_SHA256
```

参考保存工具在写入新的 OSTFP 前核验原始归档和明确提供的文件。它逐字节保留所有 ZIP 成员，并保留清单中的外部引用。将新的 opening.originalIdentity.sha256 提供给接收宿主以便重新审核。接收端应提供自己批准的本地文件并重新预检。预设不匹配或目标已存在时，原始文件和之前的保存均保持不变。

```sh
python examples/sdk/repack-reviewed-ostfp.py SOURCE.ostfp SAVED.ostfp --expected-archive-sha256 SOURCE_SHA256 --external-asset required-preset PRESET.bin
```

添加 --native-reader PACKAGE_C_CONSUMER 可通过 Package C 参考程序核验相同的保存字节和已授权文件。报告同时保留原生检查与完整版本检查的结果。如果原生检查要求验证附属文档，保存前必须由脚本读取器对同一个归档和素材完成限定范围的版本检查。预听、渲染和实时执行各有独立检查。

使用 --dawproject 将已核验的外部音频片段导出到新的接收工程。工程包含经授权的裁剪音频及其保存的时间线位置。报告记录新 DAWproject 和裁剪后 WAV 的 SHA-256。请在新进程中打开已保存的会话，并对每个导出的 WAV 使用 --render 检查位置和静音。其余轨道、设备及设置由原始 OSTFP 保留。

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --dawproject RECEIVED.dawproject
```

Windows x64 上的 Transit 0.7.6 直接打开了同一 DAWproject。移动后撤销操作恢复了第 12,000 至 23,999 帧的位置。首次与新进程重新打开后的 Float32 混音，在全部 36,000 帧上完全一致。计入宿主声像规律后，每个声道与预期混音的最大误差为 2.5e-8。

重新打开已移动的会话前，请通过 --native-media 指定保存的混音前 WAV。参考工具将 48 kHz 单声道 PCM16 或 Float32 样本与已授权 OSTFP 音频的准确裁剪范围进行核验。文件缺失、样本更改或帧数变化时，会先返回诊断，再决定是否写入新的 DAWproject。

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --native-media SAVED_REGION.wav
```

<a id="compare-a-wav-export-from-a-receiving-daw"></a>
#### 比较接收 DAW 导出的 WAV

保存并重新打开接收 DAW 的工程，再按单声道 48 kHz PCM16 导出时间线，且片段前后均保留静音。提供导出起点的绝对帧。检查器将 DAWproject 归档与重新打开报告及原 OSTFP 观测记录绑定，并报告首个不一致的绝对帧。它记录保存工程的哈希和操作员申报的宿主版本。

```sh
python examples/sdk/check-retained-dawproject-capture.py artifacts/retained-offset.dawproject REOPENED_TIMELINE.json OSTFP_MEDIA_OBSERVATION.json SAVED_DAW_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture"
```

比较浮点混音或分轨时，请导出单声道 48 kHz IEEE Float32 WAV。使用 --float-render-gain-db 指定以 dB 为单位的预期路由增益，并在比较前根据路由确定该值。检查器在原时间线位置对比缩放后的参考波形，允许满量程的 1e-7 误差，并要求片段外为零。JSON 报告增益、最大误差、容差和第一个失败帧。精确比较样本时使用默认 PCM16 测试。

可用 --float-render-channel left 或 --float-render-channel right 检查立体声 Float32 混音。分别运行两次即可检查左右声道。每份结果都关联原始交错 WAV 并注明检查的声道。

要检查连续数字播放，请打开保存的接收端项目并使用 WASAPI 进程捕获探针。将同一区间导出为立体声 Float32 WAV，通过前置静音或可辨认的起音定位捕获中与导出起点对应的帧。将该帧作为播放选项的第三个参数。先用替代音频和声明的路由增益核对导出的两个声道，再比较捕获区间与立体声导出。范围限于输出到所选音频设备的接收进程。模拟输出与插件回调安全需另行测量。

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le > CAPTURE.json
python examples/sdk/check-retained-dawproject-capture.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture" --float-render-gain-db -3 --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

测试 DAW 的跨采样率路径时，在进程探针命令的最后一个参数指定 44100，再将捕获交给跨采样率检查工具。捕获格式必须与项目导出采样率相同。连续的 44.1 kHz 捕获也可能与离线渲染有差异。在 Windows 的观测中，即使采用所测的最接近整数帧对齐，最大绝对误差仍约为 0.00116。工具报告最先出现差异的帧，保存、撤销和重开后的离线结果仍可独立验证。

以相同的请求采样率渲染和采集标记信号，单独检查 Windows 音频路径。测试机的默认端点混音采样率为 48 kHz，48 kHz 标记的 96,000 帧完全一致。客户端设为 44.1 kHz 时，WASAPI 报告启用了共享模式采样率转换。提交的样本正确，但采集到的标记有差异。工具保留采集、指出首个不同的样本并返回失败。此对照表明系统路径本身即可改变 PCM，DAW 协商的实际渲染格式仍需单独观测。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_PROBE DSP_DLL MARKER_OUTPUT --sample-rate 44100
```

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 44100 > CAPTURE.json
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Receiver import" --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

<a id="check-the-receiving-applications-placement-and-undo"></a>
#### 检查接收应用的放置与撤销

在 DAW 中测试跨采样率时，将已核验的源 WAV 导入接收采样率的项目。保留 DAW 转换后的单声道 Float32 音频，保存原生项目，并分别导出保存前、撤销后与重新打开后的立体声 Float32 文件。使用接收宿主已确定的路由增益。示例将每次导出的双声道与转换后音频对比，检查片段前后静音，并要求三个阶段的 PCM 完全一致。终点取整使用接收端声明的策略。此对比测量转换后音频的位置和重放结果，重采样质量和不同转换器间的等效性需独立测量。

```sh
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Native rate conversion on import"
```

对于没有 DAWproject 导入功能的音频编辑器，可准备原始内嵌 WAV、用于确定导出范围的独立静音 WAV 和预期位置。写入文件前会核对 DAWproject 和两份来源记录。将音频片段导入零点，再在接收应用中设置位置。位置 JSON 描述试验步骤。接收时间线记录应使用在应用中实际观察到的位置。

```sh
python examples/sdk/check-retained-dawproject-capture.py --prepare-receiving-media RECEIVING_MEDIA PROJECT.dawproject REOPENED.json NATIVE_READER.json
```

准备接收素材时，先核对 DAWproject 的身份，再读取内嵌 WAV。过期的时间轴报告会返回工件过期诊断。报告与输入归档匹配时，WAV 缺失会返回资源未解析诊断和成员路径。两类拒绝均以状态码 2 退出，在标准错误中输出 JSON，并保留输入及已准备的素材。

用途 `--receiving-timeline RECEIPT.json` 可将接收应用的观察结果与导出的 WAV 一起验证。先将保留片段放在零帧，记录移动至目标帧后、撤销后、重做后及重新打开已保存项目后的范围。以 48 kHz 半开帧区间记录范围，并使用 WAV 核验中的相同哈希及宿主构建。

```json
{
  "format": "OSTF-RetainedReceivingTimeline-1",
  "hostBuildDeclared": "Host version, OS and architecture",
  "dawprojectSha256": "DAWPROJECT_SHA256",
  "savedHostProjectSha256": "SAVED_PROJECT_SHA256",
  "exportWaveSha256": "EXPORT_WAVE_SHA256",
  "sampleRateHz": 48000,
  "exportFrameRange": [0, 43200],
  "stages": [
    {"stage": "import", "clipFrameRange": [0, 30000]},
    {"stage": "place", "clipFrameRange": [12000, 42000]},
    {"stage": "undo", "clipFrameRange": [0, 30000]},
    {"stage": "redo", "clipFrameRange": [12000, 42000]},
    {"stage": "reopen", "clipFrameRange": [12000, 42000]}
  ]
}
```

检查器指出不匹配的步骤，并独立比较导出的 PCM。回执描述宿主或操作者的观察结果。声明独立运行时，请另行保留宿主操作记录或采集结果。

宿主直接打开 DAWproject 文件时，将记录中的 inputMode 设为 dawproject。记录导入后片段的范围，再将片段移到第零帧并撤销移动。保存恢复后的会话并重新打开。按顺序记录 import、move、undo 和 reopen。此测试素材的预期观测范围依次为 [12000, 42000]、[0, 30000]、[12000, 42000] 和 [12000, 42000]。记录缺少 inputMode 时，继续按单独导入音频素材的流程检查。

<a id="coverage-and-open-work"></a>
## 覆盖范围与后续工作

- 能力查询。共用配置区分读取、保留和编辑。隔离安装的 TypeScript 与 Python 包在四项协商、三项版本或操作拒绝及诊断位置上一致。宿主运行依赖和实时适合性的统一报告仍待完成。
- Portable DSP。共用离线素材覆盖增益、双二阶滤波器、固定延迟以及受限侧链。C ABI 还核对重置、跳转、延迟补偿及尾音。Windows 上的 CLAP 采集确认所测宿主路径的 PCM 和回调周期。跨格式、跨操作系统的全图实时适合性尚待验证。
- Tools 与乐器。参考宿主验证了发现、提案、保存编辑、撤销和重新打开。乐器预览保留重叠音符的 ID。VST3 和 CLAP 原生观测限于已记录的宿主路径。AU 的严格复核仍需新的 macOS 采集。预设的普遍等效性，以及 MIDI 1.0、MPE 和 MIDI 2.0 之间转换损失的全面报告尚待完成。
- OSTFP 交接。接收端保留原始字节并校验素材和哈希。冻结轨道示例核对提供的预设与已审查的原生状态，并可为另一轨保留已审查的 WAV。独立 Windows 采集和纯 C 使用示例仅覆盖文档中的输入。常规插件状态迁移和这些场景之外的替代音频选择尚待完成。
- 可复现的验收。已发布的 SDK 1.0.0 有 Windows、Ubuntu 和 macOS 的分发记录。开发证据包括可重放的字节一致性、音乐状态、离线 PCM 和独立测量的回调行为。下一次发布需要固定候选提交后的证据，完整的多厂商适合性检查也仍在进行。

[SDK 覆盖范围与证据](SDK_COVERAGE_PLAN.md) · [开发状态](../../../../STATUS.json)

<a id="audition-and-adopt-midi-takes"></a>
## 审核和通过MIDI

[运行两个工具消费者](../examples/sdk/tool-session/README.md). 检查发现与执行分开, 将临时 MIDI 路由到选定的仪器, 并用一个 Undo 验证保存的 Comp 开关 。 ▁可选修订 1 例使用 SDK 1.1.27 包.
