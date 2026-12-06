<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-021.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2001–2024

<a id="開発記録19012000を参照できるようにする"></a>
## 恢复开发记录 1901–2000 的访问

从 develop 的 `21d5e8e3` 开始，四种语言的索引均链接到记录 1901–2000。日文页保留原始记录，英文页呈现当时的验证记录。西班牙语和简体中文页面为每项提供摘要，并链接同一提交中的详细证据。下一步核对其余未生成的历史页面与现有链接。 [历史索引](PROGRESS.md)

<a id="最近の開発記録を4言語で復元する"></a>
## 恢复近期开发记录

从 develop 的 `784500a1` 开始，阅读版可重新生成指定归档而不改变旧页编号。四种语言的索引均链接到 2001–2023 条记录，涵盖 Portable DSP、Phrase 试听和 Tools 保存。旧索引行得到保留。下一步以相同方式校验其余归档。 [历史索引](PROGRESS.md)

<a id="portable-dspの4言語マニュアルを揃える"></a>
## 同步四种语言的 Portable DSP 手册

从 develop 的 `d87902be` 开始，四种语言的手册覆盖带通、陷波、峰值均衡、24 位 WAV、MCP 格式查询和 OSTFP 重放。检查了 321 个代码块、231 个源锚点和 351 个本地链接，包括语言切换。手册的代码和锚点必须与原文一致。此前 Windows、macOS 的分发和 Portable DSP CI 通过；Ubuntu 停在全库翻译检查，49,503 项中缺少 14,365 项。下一步核对生成的开发历史与现有阅读版。 [Portable DSP 手册](../sdk/portable-dsp/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

<a id="sdkの4言語apiリファレンスを再生成する"></a>
## 重新生成 SDK API 阅读版

从 develop 的 `02e56c56` 开始，补齐已保存设备自动化、生成 Provider、拍号和候选校验的说明。164 个生成页面没有缺译，并通过 API 名称、示例、语言切换和 63,331 个本地链接的检查。四种语言的操作指南补充六项冻结操作概要，并链接完整的原文约定和示例。Portable DSP 以及 Windows、macOS 分发通过；Ubuntu 停在全库翻译检查。完整操作指南和历史仍需更新。下一步核对 Portable DSP 手册。 [各语言 API 参考](../../../../sdk/reference/README.zh.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

<a id="music-generation-engineの4言語資料を文書索引につなぐ"></a>
## 链接 Music Generation Engine 的四种语言版

从 develop 的 `2f07cc3a` 开始，生成器将已有的四种语言版登记为一份文档。去除重复原稿后，缺失项从 18,802 减少到 15,946。检查了四个索引、语言按钮、10 个共享锚点、本地链接和生成的 API 语言链接。仍有缺译、陈旧示例及未生成的历史页。下一步根据目录收集结果恢复其他阅读版。 [设计提案](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="wavツールの対応形式をmcpから取得する"></a>
## 通过 MCP 查询 WAV 格式

从 develop 的 `2e2545ae` 开始，`tools/list` 提供滤波器和独立 WAV 工具的输入及输出格式。两个 Windows 服务测试均通过，确认 32 位容器中的 24 位 PCM 仅作输入，检查工具无输出格式。此前的 24-in-32 处理也通过 Ubuntu Portable DSP CI。API 链接修正后，Windows 和 macOS 分发通过；Ubuntu 打包通过，随后因缺 18,715 项翻译而停止。下一步与旧目录核对差异。 [格式查询](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

<a id="32ビット枠に格納された24ビットwavを処理する"></a>
## 处理 32 位容器中的 24 位 WAV

从 develop 的 `b9d4fe74` 开始，五种 WAV 滤波器接受 32 位容器中有 24 个有效位的 WAVE_FORMAT_EXTENSIBLE PCM。输出为 3 字节 PCM24，并报告 `sourceContainerBits: 32`。在 Windows Python 3.12 上，同一信号的两种封装经 CLI 和 MCP 处理后逐字节一致。满宽 PCM32、非零填充和截断输入均被拒绝且未写出文件。新旧 DLL 测试通过。下一步核对 GitHub Actions，并与现有工具对齐格式描述。 [使用指南](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

<a id="python-apiリファレンスのサンプル参照を更新する"></a>
## 更新 Python API 示例链接

从 develop 的 `3e684023` 开始，重新生成 `inspect_native_ostfp_candidate` 和 `render_portable_dsp_serial` 的示例行链接。Windows 在修复前复现了分发失败，随后通过 `tools/check_public_api_index.mjs` 的只读检查。下一步核对分发 CI 和 PCM24。 [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="ハイパスとローパスで24ビットwavを処理する"></a>
## 用高通和低通处理 24 位 WAV

从 develop 的 `d7f8a48f` 开始，高通和低通支持 3 字节 PCM24。在 Windows 的 481 帧立体声测试中，低通保留低于一个 PCM16 量化步长的正负直流值，高通将其去除。CLI 每块 256 帧、MCP 每块 127 帧，新旧 DLL 均逐字节一致。Portable DSP CI 通过。分发检测到 Python 音频 API 说明已过时，下一步用 `tools/check_public_api_index.mjs` 调查。 [使用指南](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="3種類のフィルターで24ビットwavを処理する"></a>
## 用三种滤波器处理 24 位 WAV

从 develop 的 `2d9cb5e6` 开始，峰值均衡、陷波和带通的 CLI 与本地 MCP 支持 3 字节 PCM24。Windows 单声道试验中，带通保留小于一个 PCM16 步长的信号，257 帧和 1024 帧两种块长输出一致。还检查了 RIFF 奇数长度填充、0 dB 均衡直通、陷波衰减和截断时不生成输出。新旧 DLL 的 PCM16 测试均通过，Ubuntu 也通过带通 OSTFP 重放。下一步将相同 I/O 用于高通和低通。 [PCM24 用法](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

<a id="バンドパスをostfpに保存して再生する"></a>
## 在 OSTFP 中重放带通滤波

从 develop 的 `45ca264b` 开始，Biquad 比较示例增加 `--band-pass`。在 Windows 上，Python 和 JavaScript 的 48 kHz、4,800 帧立体声 Float64 结果一致，舍入为 Float32 后也与 C ABI 一致。Q 为 5 时，1200 Hz 为 0.000 dB，6000 Hz 为 −28.092 dB。两个校验器均无诊断，三个旧 Python 比较均通过。下一步验证 Ubuntu 和 PCM24 I/O 复用。独立 DAW 重放仍未验证。 [比较步骤](../sdk/portable-dsp/README.md#band-pass-biquad-project)

<a id="バンドパスをwavとローカルmcpから使う"></a>
## 将带通滤波接入 WAV 和本地 MCP

从 develop 的 `c40c753e` 开始，PCM16 WAV 命令与 MCP 的 `portable_dsp_wav_band_pass` 可提取指定频段。Windows 的 48 kHz 立体声测试在 1200 Hz 得到 0.000 dB，在 6000 Hz 得到 −28.099 dB。CLI 每块 1024 帧、MCP 每块 257 帧的 WAV 完全一致。验证了无效值、禁止覆盖和旧 DLL 不公开该工具。原生 CI 在 Ubuntu、Windows、macOS 通过。下一步在 `examples/sdk/compare-high-pass-biquad.py` 中加入 OSTFP 重放。 [WAV 与 MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

<a id="portable-dspで周波数帯を取り出す"></a>
## 在 Portable DSP 中设计带通滤波

从 develop 的 `7ccea7f8` 开始，C++、C ABI 预览和 Python 加入带通设计。Windows Release 通过 14 项原生测试，每个 DLL 分别通过 9 项 Python 测试。48 kHz、Q 为 5 时，中心 1200 Hz 在容差内为 0 dB，6000 Hz 振幅保留不到 5%。257 和 1024 帧的 Float32 输出一致。C 接口遇到无效输入会保留系数。此前陷波 OSTFP 和 MCP 在 Ubuntu 通过，Windows 和 macOS 的 WAV 任务完成。下一步检查带通 CI，并接入 WAV。 [带通示例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

<a id="ノッチフィルターをostfプロジェクトに保存して再生する"></a>
## 在 OSTFP 中重放陷波滤波

从 develop 的 `2ac10d54` 开始，Biquad 比较支持 `--notch`。Windows 上 Python 和 JavaScript 的 48 kHz、4800 帧立体声 Float64 结果一致，舍入为 Float32 后与 C ABI 相同。Q 为 1 时，最后 50 ms 的 60 Hz 为 −92.133 dB、120 Hz 为 −1.597 dB。两个校验器无诊断，既有高通和峰值均衡示例通过。下一步核对 Ubuntu 的 `portable-dsp-standalone`。独立 DAW 重放仍未验证。 [OSTFP 比较步骤](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

<a id="ノッチフィルターをwavとローカルmcpから使う"></a>
## 用 WAV 和 MCP 应用陷波滤波

从 develop 的 `053fd2e4` 开始，PCM16 命令和 `portable_dsp_wav_notch` 共用处理逻辑。Windows 的 48 kHz 立体声测试最后 100 ms 中，60 Hz 的 RMS 下降超过 75 dB，120 Hz 变化为 −0.076 dB。CLI 每块 1024 帧与 MCP 每块 257 帧产生的 WAV 完全一致。验证了参数无效、禁止覆盖和旧 DLL 不公开。旧 DLL 测试及前一个原生 Ubuntu、Windows、macOS CI 均通过。仍需确认本次 CI 和独立 DAW。下一步使用 `examples/sdk/compare-high-pass-biquad.py` 和 JavaScript 版本检查保存后的陷波重放。 [WAV 与 MCP 示例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

<a id="portable-dspでノッチフィルターの係数を作る"></a>
## 设计陷波滤波系数

从 develop 的 `a6281992` 开始，C++、C ABI 预览和 Python 支持按频率和 Q 计算陷波系数。Windows Release 通过 14 项原生测试和 8 项 Python 测试，并确认旧 DLL 缺少该函数。48 kHz 的最后 100 ms 中，60 Hz 为 −153.6281 dB，另一声道的 120 Hz 为 −0.0765 dB。257 帧和 1024 帧处理逐字节一致。此前峰值均衡 OSTFP 的重放哈希未变，Ubuntu 通过两个 SDK 的重放及校验。下一步核对 CI 并接入 WAV 与 MCP。 [陷波示例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

<a id="ピーキングeqをostfプロジェクトに保存して再生する"></a>
## 在 OSTFP 中重放峰值均衡

从 develop 的 `757ed729` 开始，`--peaking-eq` 将独立运行时的系数写入 48 kHz OSTFP。Windows 两次执行的项目和音频文件一致。Python 和 JavaScript 的 4800 帧立体声 Float64 完全一致，舍入为 Float32 与独立 C ABI 相同。增益为 1200 Hz 时 +6.000 dB、6000 Hz 时 +0.241 dB。两个校验器均无诊断，原有高通示例通过。Ubuntu 已通过之前的 WAV 和 MCP 示例。下一步验证新的 OSTFP 重放。 [复现步骤](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

<a id="ピーキングeqをwavとローカルmcpから使う"></a>
## 用 WAV 和 MCP 应用峰值均衡

从 develop 的 `5161b52b` 开始，PCM16 命令和本地 MCP 支持峰值均衡。Windows 的 48 kHz 立体声测试在 1200 Hz 得到 +6.000 dB，在 6000 Hz 得到 +0.241 dB。MCP 每块 257 帧和 CLI 每块 1024 帧的输出逐字节一致。0 dB 时输出与输入一致。无效中心频率或 Q 不写出文件，现有文件不能覆盖。旧 DLL 仍公开高通，但不公开新均衡。下一步核对 Linux MCP，并在 OSTF 的 Biquad 中复用系数。 [WAV 与 MCP 输入](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

<a id="portable-dspでピーキングeqの係数を作る"></a>
## 设计峰值均衡系数

从 develop 的 `ea60f838` 开始，独立 C++、C ABI 预览和 Python 的 `design_peaking_eq` 接受中心频率、Q 和增益。Windows Release 通过 14 项原生测试和 7 项 Python 测试。48 kHz 下在 1200 Hz 增加 6 dB，振幅约为输入的 1.995 倍；257 和 1024 帧块的 Float32 一致。检查了无效设置和舍入导致极点失稳的边缘。此前 Ubuntu 短音符试听通过。下一步验证 Linux、macOS 并接入独立 WAV 和 MCP。 [均衡示例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

<a id="短いノートを元の長さの中で試聴する"></a>
## 在原时长内试听短音符

从 develop 的 `13dff15f` 开始，试听根据所选最短音符调整共用的起音和释放时间。Windows 通过 12 项测试。6/8 第 2 小节中 200 帧的贝斯音符起音与释放各占 100 帧。直接处理和 MCP 的 90000 帧 WAV 逐字节一致，音符尾端后为静音，已有 WAV 哈希不变。下一步在 `portable-dsp-standalone` 中复验短音符。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

<a id="生成したフレーズのパートを選んで試聴する"></a>
## 选择生成 Phrase 的声部试听

从 develop 的 `39614b13` 开始，直接和 MCP 试听支持 `--part`。Windows 通过 11 项测试，指定不存在的声部时不输出。在含速度变化的 6/8 第 2 小节中，只听贝斯并应用力度时，两条路径的 90000 帧立体声一致。全混音默认与启用力度的哈希不变。现有小节和轨道图也适用于独奏。Ubuntu 已通过此前的力度试听，下一步在 `portable-dsp-standalone` 复验声部选择。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

<a id="試聴でノートのベロシティーを反映する"></a>
## 试听时应用已保存的音符力度

从 develop 的 `b270a5d8` 开始，直接和 MCP 试听支持 `--note-velocity`。Windows 通过 10 项测试。将含速度变化的 6/8 第 2 小节中的力度设为 64，以 48 kHz 渲染为立体声 PCM16：MCP 每块 257 帧，直接路径每块 4096 帧，全部 90000 帧一致。默认增益的 WAV 哈希不变，选项仅修改发音增益，因此可继续使用原有示意图。此前 Linux 已复核 Windows 与 macOS 设备记录。下一步在 `portable-dsp-standalone` 比较试听输出。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

<a id="再起動後に保存済みデバイスとの対応を照合する"></a>
## 重启后核对已保存设备的绑定

从 develop 的 `b3569871` 开始，原生宿主的测试列表包含实例对应的已保存通道和设备 ID。Windows 的 VST3 和 CLAP 测试使用 `--require-device-bindings` 通过保存、重启、撤销和证据复核。产品 ID 保持不变时，仍会拒绝共享、调换或缺少保存绑定的重启记录。此前 Linux CI 已核对 Windows 和 macOS 构件的来源提交及校验工具。下一步确认 macOS 上同一产品的两个 AUv3 实例及 Linux 重放。 [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [校验步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="公開した検証記録を作成コミットと照合する"></a>
## 核对公开验证记录的来源提交

从 develop 的 `7884dc3a` 开始，`--source-commit` 让两个 CI 宿主记录生成时的 Git SHA。Linux 同时核对该 SHA 与实际校验器文件的标识。Windows 的 VST3 和 CLAP 通过测试 SHA 的记录和核对，并拒绝替换 SHA 或校验器哈希的记录。旧记录仍可用默认模式校验。上一次 Linux 任务已重放 Windows 和 macOS 的证据。下一步核对新增 SHA 校验的 CI，并应用于另一种宿主实现。 [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
