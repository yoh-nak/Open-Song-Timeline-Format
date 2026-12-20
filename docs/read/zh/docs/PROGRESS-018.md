<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-018.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-018.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-018.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-018.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 1701–1800

<a id="68の八分音符にキックとスネアを置く"></a>
## 将底鼓与军鼓放在 6/8 的八分音符位置

从 develop 1c2fde2a 起，两套 SDK 的 Rhythm 均可生成 6/8 的八个鼓点。Windows 上 JavaScript 与 Python 各通过 27 项生成测试。480 PPQ 示例读回 Source Tick 1440 的底鼓、2160 的军鼓及六个八分音符位置上的踩镲。外部 Provider 收到 6/8，越界的位置 6 被拒绝。两个 SDK 的 1388 字节 Core 一致，Validator 无诊断。正式发布暂缓。 [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

下一步让 6/8 Melody 生成两个附点四分音符，核对每拍 Tick 和 Provider 上下文。

<a id="34と68の拍を同じ進行で聞き比べる"></a>
## 在同一和弦进行上试听对比 3/4 与 6/8

从 develop 1d53efb5 起，示例为同一 C、F、G、C 添加 3/4 或 6/8 节拍提示。Windows 五项试听测试通过。120 BPM、48 kHz 时每小节均为 72000 帧。3/4 在小节内 0、24000、48000 发声，6/8 在 0、36000 发声。每种六秒立体声 WAV 在 257 和 4096 帧分块下逐字节一致。正式发布暂缓。 [试听步骤与节拍对比](../../../MUSIC_GENERATION_ENGINE.zh.md)

下一步在 Rhythm Generator 的 6/8 八分音符位置 0、3 放置底鼓和军鼓，核对两套 SDK 的 Provider 上下文与保存的音符。

<a id="固定68に1小節ずつコードを生成する"></a>
## 按固定 6/8 每小节生成一个和弦

从 develop ddfcee59 起，两套 SDK 均可为固定 6/8 的四小节生成和弦。Windows 两种语言各通过 26 项生成测试。481 PPQ 时 Provider 收到每小节 1443 Tick，保存后保持 6/8。960 PPQ 示例中 C、F、G、C 分别从 0、2880、5760、8640 开始。两套 SDK 的 807 字节一致，Validator 无诊断。正式发布暂缓。 [6/8 Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

下一步通过独立 DSP 对比试听同一四分音符速度下 6/8 和 3/4 的不同拍组。

<a id="8音に対する128件のpitch-bendを測定する"></a>
## 测量八个音符的 128 个 Pitch Bend 事件

从 develop 49d14ee4 起，CLAP 参考宿主支持密集弯音测量。Windows x64 Release 构建通过八项 CLAP 测试。48 kHz 的 256 帧内向八音发送共 128 个弯音，独立 DSP 与 CLAP 的立体声 Float32 相同。两万次测量中，独立 DSP 的中位数和 P99 为 26.2、130.7 µs，CLAP 为 43.9、308.1 µs。超过约 5333 µs 周期的分别为九次与十一次。正式发布暂缓。 [测量步骤和值](../sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

下一步给离线 Harmony 增加固定 6/8，保留拍号并检查四个小节的位置和长度。

<a id="独立clap音源でmidi-pitch-bendを再生する"></a>
## 在独立 CLAP 音源播放 MIDI Pitch Bend

从 develop 50e4d314 起，单音与复音 CLAP 音源支持各声道独立 Pitch Bend。Windows 通过四项参考宿主测试与四项 clap-validator 0.4.1 测试。第一声道变至约 493.88、440、392.00 Hz，第二声道保持 440 Hz，音频与独立 DSP 一致。首次合规检查触及复音事件展开容量上限。预分配展开空间后，所有检查与三次复音复测均通过。真实 DAW 和密集弯音时的处理耗时未验证。正式发布暂缓。 [独立 CLAP 文档](../sdk/portable-dsp/README.md#clap-sine-pitch-bend)

下一步用 CLAP 测试宿主测量密集弯音的耗时并检查输出一致性。

<a id="coreの小数bpmからサンプル位置を正確に求める"></a>
## 根据 Core 的小数 BPM 精确求采样位置

从 develop 8ceb273d 起，两套 SDK 均可把 Core Source Tick 转为分数帧位置及整数采样位置。复用 Audio Model 积分，以 JSON 保存的 BPM 计算。Windows 通过 121 项 JavaScript、108 项 Python 和五项试听测试。120.5 BPM 示例在两种语言中都得到帧 11950、23900、35851、51851、67851。语言与块大小不同的 WAV 一致，Core Validator 无诊断。正式发布暂缓。 [采样位置 API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

下一步把独立 Portable DSP 变频连到可选 CLAP 适配器，在参考宿主核对 MIDI Pitch Bend 接收和音频输出。

<a id="両sdkで同じpitch-bend試聴用データを作る"></a>
## 在两套 SDK 中生成同样的 Pitch Bend 试听数据

从 develop 60124564 起，JavaScript 示例读取同一 Core 并生成独立 DSP JSON。Windows 五项通过。120 变 90 BPM、160 BPM 下 18112.5 帧舍入为 18112 的示例，事件值均与 Python 一致。JavaScript 以 1024 帧、Python 以 257 与 4096 帧处理时 WAV 字节一样。JavaScript 示例支持整数 BPM。正式发布暂缓。 [两种语言的试听示例](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

下一步复用音频相位计算中对原 BPM 标记的积分，让两套 SDK 在小数 BPM 下也能精确计算采样位置。

<a id="coreのpitch-bendを独立dspで試聴する"></a>
## 用独立 DSP 试听 Core Pitch Bend

从 develop d476bf2c 起，新增示例读取一个音符及其 Pitch Bend，按接收端上下两半音范围生成独立 DSP JSON。Windows 三项测试通过，Core Validator 无诊断。频率在第 24000、36000、52000 帧变化。48 kHz 下实测约 440.024、493.870、392.012、440 Hz，257 和 4096 帧分块的 WAV 字节一致。正式发布暂缓。 [从 Core 到 WAV 的步骤](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

下一步用 JavaScript SDK 读取同一 Core，核对事件程序和 WAV 与 Python 一致。

<a id="ローカルmcpからノートの周波数を変える"></a>
## 通过本地 MCP 改变音符频率

从 develop d42d3a94 起，本地 MCP 的单音、延迟发送与复音池公布 `note-frequency`。Windows 使用新旧 DLL，测试通过至独立 WAV 检测。在三个音源工具中，第 3 帧变频使第 4 帧 PCM16 为 −11585。旧 DLL 不列出事件，以 `invalid_request` 拒绝且不生成 WAV。正式发布暂缓。 [本地 MCP 文档](../sdk/portable-dsp/README.md)

下一步读取 OSTF Pitch Bend，并验证把歌曲 Tick 转为独立 DSP 帧的试听示例。

<a id="wavのjsonプログラムで発音中の周波数を指定する"></a>
## 在 WAV JSON 程序中指定发声音符频率

从 develop ac3e2ae9 起，三个 WAV 程序描述均加入 `note-frequency`。Windows 用新旧库完成的 14 项测试通过。一帧和八帧分块输出一致，第 2 帧左右 PCM16 均为 17378。旧 DLL 不公布此操作，收到请求也拒绝且不生成 WAV。正式发布暂缓。 [独立 WAV 程序指南](../sdk/portable-dsp/README.md)

下一步在本地 MCP 复用能力检查，核验工具输出与旧 DLL 拒绝。

<a id="独立pythonから発音中のノートを調律する"></a>
## 从独立 Python 为发声音符重新调音

从 develop 7300ffa4 起，Python 单音与复音音源支持 `note-frequency`。Windows 通过十项单音、六项声部池及 12 项既有 WAV 测试。在频率变化位置分块仍得到相同 Float32。旧 DLL 保持音频缓冲区和发声状态不变并拒绝处理。正式发布暂缓。 [独立 Python 指南](../sdk/portable-dsp/README.md)

下一步将该事件加入 WAV JSON 和能力列表，用新旧库验证。

<a id="cから発音中のノートを調律する"></a>
## 从 C 为发声音符重新调音

从 develop e1aa94e7 起，现有 C 事件增加 `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY`。Windows 通过 14 项运行时测试及一个已安装 C 示例，核对单音和复音池改变频率后的采样。新旧 DLL 的 40 个公开函数一致。旧 DLL 拒绝类别 4，保留缓冲区及发声状态。正式发布暂缓。 [C 事件声明](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

下一步从独立 Python 改变频率，验证分块执行和旧 DLL 拒绝时的行为。

<a id="独立c音源で発音中のノートの周波数を変える"></a>
## 在独立 C++ 音源中改变发声音符的频率

从 develop b5167bf6 起，发声音符支持 `note_frequency`。Windows 通过 14 项运行时测试与四个安装后的 C++ 音源示例。在 48 kHz 下，从第 1 帧把 12000 Hz 切换为 6000 Hz，保留相位和起音。第 1、2、5 帧左右均为 0.500、0.530、−0.500。分块不影响结果，复音测试仅指定声部改变。正式发布暂缓。 [独立 C++ 变频示例](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

下一步将该操作加入既有 C ABI，核对旧 DLL 兼容性与独立 C 输出。

<a id="別プロセスのproviderで和声的短音階を生成する"></a>
## 用独立进程 Provider 生成和声小调

从 develop de211496 起，两种语言的本地 Provider 示例均支持 `--harmonic-minor`。Windows 五项进程间测试通过。传入 3/4 和种子 9 时，从引擎版本 3 包含第七级的响应保存 Am、Bdim、G♯dim、E，Core 的 SHA-256 一致。既有默认输出、关联 ID、大小上限和超时测试也通过。正式发布暂缓。 [本地 Provider 说明](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步回到独立 DSP，验证在指定采样位置改变发声音符频率。

<a id="4小節の編曲でgとgを聞き比べる"></a>
## 在四小节编曲中试听对比 G 与 G♯

从 develop c19dc140 起，两种作曲示例均支持和声小调。Windows 六项跨语言测试通过。每个调式下两个 SDK 的 Core 字节相同，Validator 无诊断。第三小节 Em 变为 E，主旋律第二音从 MIDI 67 变为 68；贝斯和鼓不变。独立 DSP 以 257 和 4096 帧分块生成相同的 48 kHz WAV。两种调式输出差异仅在 180002–205712 帧。正式发布暂缓。 [四小节创作示例](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步向独立进程的本地 Harmony Provider 传入此调式，并在两种宿主核对第七级响应。

<a id="和声的短音階のコードを生成する"></a>
## 生成和声小调的和弦

从 develop 1e76a11d 起，两套 SDK 的 Harmony 请求都支持 `harmonic-minor`。Windows 通过 TypeScript 构建、120 项 JavaScript 和 107 项 Python 测试。A 调示例重新打开后为 Am、F、Bdim、E。外部 Provider 的级数经过同样检查，核对了 Caug 与 G♯dim 的音程。既有小调 Key 和显式 Scale 保留，冲突音阶被拒绝。两套 SDK 写出的 1000 字节 Core 完全一致，Validator 无诊断。正式发布暂缓。 [Harmony 操作契约](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

下一步在四小节创作示例中选择该调式，对比随和弦写出的音符及鼓点位置。

<a id="ローカルmcpから発音中のノートのゲインを変える"></a>
## 通过本地 MCP 改变发声音符的增益

从 develop 6035bfe2 起，单音、延迟发送、声部池工具在兼容 DLL 上公布 `note-gain`。Windows 用新旧 DLL 完成了本地 MCP 与独立进程 WAV 检测。新 DLL 三个工具第 3 帧均为 −8192，第 5 帧为 8192。旧 DLL 支持 `note-choke`，以 `invalid_request` 拒绝增益操作且不生成 WAV。正式发布暂缓。 [本地 MCP 说明](../sdk/portable-dsp/README.md)

下一步在 Music Generation Harmony 增加和声小调，并验证与已有调性和音阶的一致性。

<a id="ゲインの変更をwavのjsonプログラムで指定する"></a>
## 在 WAV JSON 程序中指定增益变化

从 develop bdd982ac 起，WAV 渲染器的三种描述模式加入 `note-gain`。Windows 用三种库版本通过 12 项测试。兼容库 PCM16 的第 1 帧为 8192，第 5 帧在释放期间为 4096。一帧和八帧分块的 WAV 字节一致。旧库和无效事件不发布 WAV。正式发布暂缓。 [WAV 程序说明](../sdk/portable-dsp/README.md)

下一步在本地 MCP 采用相同能力探测，对比新旧库的工具列表和执行输出。

<a id="独立pythonから発音中のノートのゲインを変える"></a>
## 从独立 Python 改变发声音符的增益

从 develop 1d9e5949 起，单音及声部池支持 `SineEvent(..., "note-gain", ..., linear_gain=.25)`。Windows 通过八项单音、五项声部池及九项既有 WAV 测试。本轮省略一项可选旧库 WAV 比较。在变化帧分块仍得到相同 Float32 输出。早于事件的 DLL 拒绝后保留音频和发声状态。正式发布暂缓。 [独立 Python 指南](../sdk/portable-dsp/README.md)

下一步先验证库支持增益事件，再将其公开到 WAV JSON 输入。

<a id="cから発音中のノートのゲインを変える"></a>
## 从 C 改变发声音符的增益

从 develop 16c37610 起，既有 C 事件的 `kind` 增加 `PORTABLE_DSP_C_SINE_NOTE_GAIN`。Windows 通过 14 项运行时测试和一个使用已安装库的独立 C 项目。新旧 DLL 的 40 个导出函数一致。旧 ABI 1 DLL 拒绝新事件并保留缓冲区和音源状态。正式发布暂缓。 [C 事件声明](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

下一步在独立 Python 单音与声部池使用相同操作，核对不同分块及旧 DLL。

<a id="発音中のノートのゲインをサンプル位置で変える"></a>
## 在指定采样位置改变发声音符增益

从 develop 3950f536 起，独立 C++ 的 Sine Voice 和 Voice Pool 支持 `note_gain`。指定音符可在发声期间改变振幅，同时保留其他声部和振荡器相位。Windows 通过 14 项运行时测试和三个已安装 C++ 示例。第 1、3、5 帧实测为 0.250、−0.250、0.125。既有四小节试听 WAV 也逐字节一致。正式发布暂缓。 [独立 C++ 实测示例](../sdk/portable-dsp/README.md#standalone-sine-note-gain)

下一步通过 C ABI 发送同一事件，核对已安装 C 示例和 DLL 导出符号。

<a id="主音とモードを指定して4小節を作る"></a>
## 指定主音和调式生成四小节

从 develop 4accfa17 起，作曲示例支持 `--key` 和 `--mode`。Windows 源码及隔离 npm、wheel 环境各通过五项。D♭ 大调得到 D♭、B♭m、G♭、D♭，E 自然小调得到 Em、C、Am、Em，并用 MIDI 音高核对根音变化。两套 SDK 对每种调性的 Core 输出都逐字节相同，Validator 无诊断。与已有调性冲突时不输出并保留输入。正式发布暂缓。 [指定调性的创作示例](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步在独立 C++ 运行时仅对指定的发声音符调整增益，并核对其他声部和振荡器相位。

<a id="生成した2つのスコアを図で比較する"></a>
## 用图比较两个生成的乐谱

从 develop e942586b 起，示例读取保存的 Core，绘制和弦和三个轨道的事件。Windows 两次生成的 SVG 字节一致。核对两份乐谱共八个和弦名、40 个旋律和贝斯音名及 72 个鼓点，确认第二和第三小节的和弦不同。实际渲染核查后纳入四语文档。正式发布暂缓。 [对比图与重新生成步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步让四小节作曲示例可选择主音和调式，验证降号调与自然小调。

<a id="既定とシード付きの4小節を試聴する"></a>
## 试听默认和带种子的四小节

从 develop 206ed578 起，试听示例支持 `--bars 4`。Windows 四项试听测试通过。默认和带种子的版本均将三个声部共 112 个事件渲染为 48 kHz 的 308571 个立体声帧。每种版本用 257 与 4096 帧分块时 WAV 逐字节一致。各小节 PCM16 最后一帧静音。正式发布暂缓。 [将四小节渲染为 WAV](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

下一步从两份实际生成的 Core 读取和弦、旋律、贝斯与鼓的位置，绘图对比变化的小节。

<a id="コード進行から4小節をオフラインで編曲する"></a>
## 从和弦进行离线编排四小节

从 develop 7204ddfd 起，示例保存 Harmony 生成的和弦，并把其位置和根音交给 Melody、Bass 和 Rhythm。Windows 在源码及隔离 npm、wheel 安装中均通过四项相关测试。默认得到 C、F、G、C，`--seed 4 --ending plagal` 得到 C、Dm、F、C。每种设置的 Core 在两个 SDK 中逐字节相同，Validator 无诊断。最后鼓片段无效时不写中间输出并保留输入。正式发布暂缓。 [四小节创作示例与流程图](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步让相同的四小节可通过独立 Portable DSP 试听。

<a id="独立dspで設計した係数をostfでも使う"></a>
## 在 OSTF 中复用独立 DSP 设计的系数

从 develop 6e83bd5d 起，示例将独立库设计的 20 Hz 一阶高通放进既有 `biquad` 节点。Windows 上处理 48 kHz 立体声 4800 帧，两套 SDK 的 Float64 输出逐字节一致。舍入为 Float32 后，与独立 C ABI Biquad 的输出也逐字节一致。两次运行的 OSTFP 及处理前后 PCM 相同，Validator 无诊断。正式发布暂缓。 [联动示例和处理图](../sdk/portable-dsp/README.md#high-pass-biquad-project)

下一步先生成四小节 Harmony，再由其和弦一起创建 Melody、Bass 和 Rhythm。

<a id="制作セッション付きostfpに34のphraseを保存する"></a>
## 将 3/4 Phrase 保存到带制作会话的 OSTFP

从 develop 0567f4b9 起，新增带路由的 3/4 输入示例。Windows 的 JavaScript 和 Python 各通过 24 项生成测试。重新打开后，从 Source Tick 1440 开始读到三个旋律音、两个贝斯音和九个鼓点。核对了三条轨的主输出路由、附件 `settings.txt` 及 ZIP 内路径。两套 SDK 保存的 6219 字节 OSTFP 相同，Validator 检查输入及输出均无诊断。正式发布暂缓。 [3/4 OSTFP 示例](../../../../examples/sdk/phrase-routing-waltz.ostfp)

下一步将独立库得到的一阶高通系数交给既有 Portable DSP Biquad 节点，并核对原生实现和两套 SDK 的结果。

<a id="ドラムの確認音を加えて3パートを試聴する"></a>
## 加入鼓声提示试听三个声部

从 develop 9ced72a1 起，`--drum-cues` 可按 Sound Slot ID 添加用于核对的提示音。Windows 三项试听测试通过，核对了两个 3/4 小节中 18 个鼓点的采样位置。含六个旋律音、四个贝斯音和 18 个鼓点的 48 kHz 立体声 WAV 在 257 与 4096 帧分块时逐字节一致。未分配的 Sound Slot 在写出前被拒绝。前阶段隔离 npm 和 wheel 的本地验证也通过。正式发布暂缓。 [鼓声试听示例](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-three-parts-with-drums)

下一步把 3/4 Phrase 应用于带制作会话的 OSTFP，核对保存的混音路由和素材。

<a id="固定34の2小節を生成して試聴する"></a>
## 生成并试听两个固定 3/4 小节

从 develop c02091d1 起，新增显示小节编号为 1 的 3/4 乐谱。Windows 的生成和试听测试涵盖既有 4/4 和新 3/4。3/4 下两个 SDK 保存的 Core 一致，Validator 无诊断。两段有音高的声部在 48 kHz 下渲染，第二小节从第 77143 帧开始，总长 154286 帧。以 257 或 4096 帧分块生成的立体声 PCM16 WAV 逐字节一致。正式发布暂缓。 [3/4 输入乐谱](../../../../examples/sdk/phrase-two-bars-waltz.ostf)

排除工作树中的 SDK 后，用分别安装的 npm 包和 Python wheel 运行同样的两小节生成测试，两项均通过。

下一步为生成的三个鼓槽显式分配演示音色，以便同时试听三个声部。

<a id="固定34のドラムを生成し3パートを一度に保存する"></a>
## 生成固定 3/4 的鼓并同时保存三个声部

从 develop 2c89650a 起，Rhythm 支持固定 3/4 的六个八分音符位置，Phrase 可组合 Melody、Bass 和 Rhythm。Windows 通过 118 项 JavaScript 和 105 项 Python 测试。重读 480 PPQ 示例，从 Source Tick 1440 开始有三个旋律音、两个贝斯音和九个鼓点。越界的八分音符位置 6 被拒绝。两个 SDK 的 2134 字节 Core 和 2759 字节仅含乐谱的 OSTFP 分别一致，两个 Validator 均无诊断。带路由的 3/4 项目未在此次核对。正式发布暂缓。 [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Phrase API](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

下一步连续生成两个固定 3/4 小节，并接入 Portable DSP 试听。

<a id="固定34のbassに2つのノートを置く"></a>
## 在固定 3/4 的 Bass 放置两个音符

从 develop e933b2e8 起，480 PPQ 示例将根音放在 1440 至 2400、五度放在 2400 至 2880。Windows 通过 TypeScript 构建、117 项 JavaScript 和 104 项 Python 测试。确认外部 Provider 为两个位置分配音高，三位置响应被拒绝。两种语言的 970 字节 Core 一致，Validator 无诊断。正式发布暂缓。 [Bass API 与示例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

下一步让 Rhythm 可在同一固定 3/4 下使用既有鼓组生成。

<a id="固定34のメロディーを既存クリップに生成する"></a>
## 在现有片段中生成固定 3/4 的旋律

从 develop 464734a5 起，Melody 可在固定 3/4 中每拍提出一个音符。Windows 通过 116 项 JavaScript 和 103 项 Python 测试。960 PPQ 示例把 C、E、G 放到 Source Tick 2880、3840、4800，对应片段内起点 480、1440、2400。Provider 的三个音高选择被接受，四个被拒绝。两种语言的 1039 字节 Core 一致，Validator 无诊断。正式发布暂缓。 [Melody API 与示例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

下一步验证固定 3/4 Bass 配方，将根音放两拍、五度放一拍。

<a id="固定34をローカルharmony-providerに渡す"></a>
## 将固定 3/4 传给本地 Harmony Provider

从 develop d228c51c 起，JavaScript 与 Python 宿主示例支持 `--waltz`。Windows 四项 Provider 测试通过，测试工作进程核对了 960 PPQ、每小节 2880 Tick 和种子 9。配套工作进程也让两个宿主在 0、2880、5760、8640 保存 C、Dm、F、G，Core 的 SHA-256 一致。正式发布暂缓。 [Provider 示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步检查 Melody 的小节边界和音符组装，增加固定 3/4 的单小节生成。

<a id="pcm16-wavのフィルター処理前後を独立に測る"></a>
## 独立测量 PCM16 WAV 滤波前后的结果

从 develop 9c835915 起，可用独立检测工具比较一阶高通生成的 WAV。Windows 新旧 DLL 的 stdio 与独立检测联合测试通过。48 kHz 下恒定左输入 0.25 经 20 Hz 滤波，25 和 75 ms 起始的窗口峰值分别约 0.010803 和 0.000031。四个 1200 帧窗口及最后一帧均与实际 PCM 核对。原 WAV 字节不变。正式发布暂缓。 [测量步骤与结果](../sdk/portable-dsp/README.md#standalone-high-pass-measurement)

下一步验证 JavaScript 与 Python Harmony Provider 宿主向同一工作进程传入相同的固定 3/4 小节长度，并保存相同 Core。

<a id="ローカルmcpから一次ハイパスを呼び出す"></a>
## 通过本地 MCP 调用一阶高通

从 develop ba903685 起，有所需原生函数时 MCP 公开 `portable_dsp_wav_high_pass`。Windows 新旧 DLL 的 stdio 测试通过。新 DLL 的 WAV 与直接 CLI 逐字节一致，拒绝奈奎斯特频率及无效文件名。旧 DLL 列出既有工具，并对高通调用返回 `unknown_tool`。正式发布暂缓。 [本地 MCP 调用示例](../sdk/portable-dsp/README.md#standalone-high-pass-over-mcp)

下一步接入 WAV 检测工具，用恒定输入实测直流分量衰减。

<a id="一次ハイパスをpcm16-wavに適用する"></a>
## 对 PCM16 WAV 应用一阶高通

从 develop 3f9dc69d 起，独立 WAV 命令支持一阶高通。Windows 通过三项新 WAV 测试与五项低通回归。48 kHz 输入及 12 kHz 截止频率下，左右输出的三帧为 ±4096、0、∓4096。1、2、3 帧分块输出逐字节一致。截止频率无效或 DLL 早于系数设计功能时，不生成新 WAV。正式发布暂缓。 [WAV 命令](../sdk/portable-dsp/README.md#standalone-high-pass-wav)

下一步仅在载入兼容 DLL 时，才通过本地 MCP 提供相同 WAV 处理。

<a id="独立pythonアプリから一次ハイパスの係数を取得する"></a>
## 从独立 Python 应用获取一阶高通系数

从 develop 8f99b9e1 起，Python 可向独立 C 库查询系数并交给既有 Biquad。Windows 新 DLL 通过六项，4800 帧 Float32 输出在 257 和 1024 帧分块下相同。旧 DLL 报告新增函数不可用，直接传入系数的既有处理仍通过。旧 DLL 五项通过，一项不适用。正式发布暂缓。 [Python 绑定](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

下一步在独立 PCM16 WAV 命令指定截止频率，并验证读写及跨块连续性。

<a id="独立c-apiから一次ハイパスを設定する"></a>
## 通过独立 C API 配置一阶高通

从 develop 492ff6be 起，C 可获取一阶高通系数并交给既有 Biquad。Windows 通过 14 项原生测试与已安装 C 示例。无效设置时输出系数保持原状。DLL 保留原有 39 个导出函数，在 ABI 1 内新增一个。其他环境尚未验证。正式发布暂缓。 [C API 用法](../sdk/portable-dsp/README.md#streaming-dc-block)

下一步由独立 Python 示例取系数，并分别验证当前和旧 DLL。

<a id="ストリーミング音声のdc成分を抑える"></a>
## 抑制流式音频的直流分量

从 develop 73939c58 起，独立 C++ API 可设计供既有 Biquad 使用的一阶高通系数。Windows Clang 23.1.6 通过 14 项原生测试及使用已安装库的示例。48 kHz 恒定立体声输入以 20 Hz 截止频率处理，100 ms 后左右约为 8.73×10⁻⁷ 和 −4.36×10⁻⁷。257 与 1024 帧分块的每个采样一致。规范中的 DSP 图没有变化。其他工具链留待验证。正式发布暂缓。 [C++ 示例](../sdk/portable-dsp/README.md#streaming-dc-block)

下一步通过新增 C ABI 函数公开系数设计，并确认可以直接交给既有 Biquad 处理。

<a id="34のharmonyを独立portable-dspで試聴する"></a>
## 用独立 Portable DSP 试听 3/4 Harmony

从 develop 0b27a57e 起，新增 3/4 第二小节中途由 120 BPM 变为 90 BPM 的试听示例。Windows 四项试听测试通过。在 48 kHz 核对起始帧 0、72000、156000、252000，并用已安装的 C ABI 生成 348000 帧立体声 PCM16 WAV。257 和 4096 帧分块得到完全相同的字节。其他环境的试听尚未验证。正式发布暂缓。 [WAV 复现步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步研究独立运行时的流式直流去除，明确它与既有整段 WAV 均值减除的各自用途。

<a id="固定34のharmonyを4小節生成する"></a>
## 生成固定 3/4 的四小节 Harmony

从 develop 7bb0c278 起，Harmony 读取 Source Tick 0 的拍号，使用四个固定 3/4 或 4/4 小节。Windows 的 TypeScript 构建、115 项 JavaScript 和 102 项 Python 测试通过。检查了 480 与 960 PPQ 下的和弦长度及保存位置，拒绝中途变拍和偏离小节起点的请求。两种语言的 `--waltz` 示例以 960 PPQ 读回 0、2880、5760、8640 的 C、F、G、C。Melody、Bass、Rhythm 和 Phrase 仍限于固定 4/4。正式发布暂缓。 [Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

下一步使用独立 Portable DSP 试听 3/4 和弦进行，确认不同处理块长生成的 WAV 字节一致。

<a id="生成位置と表示用の小節番号を分ける"></a>
## 分离生成位置与显示用的小节编号

从 develop 7e334414 起，依照继承的 Complete Manual 第 26 节，从 Source Tick 0 计算 Harmony 与各声部的生成位置。Windows 的 TypeScript 构建、114 项 JavaScript 和 101 项 Python 测试通过。显示小节编号为 1 时，Harmony 在 0 处生成，Phrase 三个声部在 1920 处生成，偏移一个 Tick 的请求被拒绝。重新读取生成的 Core 后小节编号保留。验证了 API 索引及相关四语页面。其他环境尚未验证。正式发布暂缓。 [生成位置和小节编号](../../../MUSIC_GENERATION_ENGINE.zh.md#generation-bar-numbering)

下一步将 Harmony 四小节生成扩展到固定 3/4，并与原有 4/4 一并验证。

<a id="両言語のホストからローカルproviderへシードを渡す"></a>
## 从两种语言的宿主向本地 Provider 传递种子

从 develop 91b85cc9 起，JavaScript 和 Python 宿主示例通过 `--seed 9` 向同一本地工作进程传递种子。Windows 三项 Provider 测试通过。两者均输出 C、Dm、F、G，Core 的 SHA-256 一致。也核对了省略种子的原示例及拒绝关联 ID 不符等情况。正式发布暂缓。 [本地 Provider 示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

扩大生成时支持的拍号前，下一步修正 `barOrigin`。继承规范 Complete Manual 第 26 节将它定义为显示用的小节编号，但 Windows 上两套 SDK 均复现 `barOrigin: 1` 时拒绝 Source Tick 0、却将 1 当作小节起点的问题。

<a id="harmonyのコード進行をシードで選ぶ"></a>
## 按种子选择 Harmony 和弦进行

从 develop 726c1ccf 起，Harmony 请求及 Provider 输入增加可选 32 位种子。C 大调下，`--plagal-ending --seed 4` 得到 C、Dm、F、C。Windows 通过 113 项 JavaScript 和 100 项 Python 测试，TypeScript 额外核对了负零归一为 0。两个 SDK 的 879 字节 Core 输出一致，Validator 无诊断，既有 OSTFP 示例也读回相同进行。两套 SDK 均拒绝无效种子和采纳时种子不一致的情况。Core 保存格式不变。正式发布暂缓。 [种子用法](../../../MUSIC_GENERATION_ENGINE.zh.md)

下一步向本地独立进程 Provider 传递种子，确认两种语言的宿主得到相同结果。

<a id="tanh処理前後を独立wav検査で照合する"></a>
## 通过独立 WAV 检测核对 tanh 处理前后

从 develop 26ae1c00 起，将本地 MCP 的 tanh 处理接到独立 WAV 检测器。Windows 使用新 DLL 和仅支持硬削波的旧 DLL 的测试均通过。新 DLL 结果把三帧分为两帧和一帧比较。首窗口的左声道峰值约 0.74985、RMS 约 0.63378，与从 WAV 读出的 PCM 吻合。原 WAV 字节不变。GitHub Actions 47486504937 确认了上一阶段的 DSP 与 CLAP 任务。正式发布暂缓。 [独立检测示例](../sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

下一步让 Music Generation Engine 的 Harmony 从同一种子生成同一候选，并在采纳时核对种子。

<a id="ローカルmcpにtanhサチュレーションを追加する"></a>
## 在本地 MCP 中增加 tanh 饱和

从 develop 2a6b768d 起，若已安装库支持，则 MCP 公开 `portable_dsp_wav_tanh_saturation`。Windows 测试了三种 DLL：支持 tanh、仅支持硬削波和两者均未提供。新 tanh 路径与不同分块长度的直接 CLI 输出逐字节一致。亦验证旧库不公开工具、拒绝无效上限及不覆盖现有 WAV。正式发布暂缓。 [MCP 调用示例](../sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

下一步将 tanh 输出交给独立 WAV 检测工具，以 PCM 实测值核对峰值和 RMS。

<a id="tanhサチュレーションをpcm16-wavに適用する"></a>
## 对 PCM16 WAV 应用 tanh 饱和

从 develop 9beb5812 起，CLI 将独立 tanh 处理应用到 PCM16 WAV，并提供机器可读说明。Windows 通过两项 tanh WAV、三项既有硬削波 WAV 和本地 MCP 回归。drive 2、ceiling 0.5、mix 0.5 下测得 ±20,439、±10,335、±5,834，以一帧或两帧为块的输出逐字节一致。早于 tanh 的 DLL 或无效混合比例不会生成 WAV。正式发布暂缓。 [tanh WAV CLI 步骤](../sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

下一步仅在库支持时，才通过本地 MCP 提供 tanh WAV 处理。

<a id="ハードクリップとtanhの入出力を図で比較する"></a>
## 在图中比较硬削波和 tanh 的输入输出

从 develop 686ed2a8 起，用同一已安装 Float32 库实测 −1 至 +1 的 257 个点，生成原声、硬削波和 tanh 曲线的 SVG。输入 0.25 时，硬削波得到 0.375，tanh 约为 0.315398544；与独立指数公式相比，tanh 的最大绝对误差约为 2.97×10⁻⁸。Windows 两次生成的 SVG 字节完全一致，三条曲线各有 257 点。核对了五个 README 的图片链接及渲染。正式发布暂缓。 [实测曲线与复现命令](../sdk/portable-dsp/README.md#measured-saturation-curves)

下一步复用 PCM16 处理，增加带机器可读输入输出的 tanh WAV CLI。

<a id="独立pythonからtanhサチュレーションを使う"></a>
## 从独立 Python 使用 tanh 饱和

从 develop 6baa8c43 起，Python 提供 `TanhSaturator`。Windows 用新旧已安装 DLL 通过三项 tanh、三项硬削波、三项 WAV 测试。示例把 ±0.25 输入转为约 ±0.315398544。旧 DLL 明确报告 tanh 不可用，硬削波仍可执行。GitHub Actions 47485400039 的独立 DSP 和 CLAP 任务也通过。全量文档检查仍有未译内容。正式发布暂缓。 [Python 用法](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

下一步用同一个已安装库测量两种处理，并通过 SVG 比较曲线。

<a id="独立c-apiからtanhサチュレーションを呼ぶ"></a>
## 通过独立 C API 调用 tanh 饱和

从 develop 0ba6b21e 起，ABI 1 导出 `portable_dsp_c_process_tanh_saturation`。Windows 通过 14 项原生 CTest 和一项使用已安装库的 C CTest。检查了 ±0.25 输入的对称性、空缓冲区及非有限值导致失败时保留输入。保留原有 38 个导出函数，仅增加新函数。正式发布暂缓。 [C API 使用步骤](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

下一步从 Python 运行，实测已安装库的硬削波与 tanh 输入输出曲线。

<a id="独立cライブラリにtanhサチュレーションを追加する"></a>
## 为独立 C++ 库增加 tanh 饱和

从 develop 158df102 起，湿声可应用 tanh 曲线并调整原声混合比例。Windows Clang 23.1.6 通过 14 项原生 CTest，以及独立安装后硬削波和 tanh 的两项 CTest。tanh 立体声试听样本为 ±0.7498323、±0.3153985、±0.1780293。还核对同一构建内的分块、逐声道缓冲区以及遇到非有限值时停止处理。正式发布暂缓。 [C++ 设置与示例](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

下一步向 C ABI 添加独立 tanh 处理并检查现有调用方的兼容性。

<a id="ハードクリップ前後のピークとrmsを別のツールで比較する"></a>
## 用另一工具比较硬削波前后的峰值和 RMS

从 develop 116936e7 起，示例把硬削波后的 WAV 交给另一个检测进程，返回相同帧区间的峰值和 RMS。Windows 新旧 DLL 的本地 MCP 通过。新 DLL 的立体声测试中，前两帧的左侧峰值从 1.0 降为 0.75，RMS 从 0.790569 降为 0.637377，最后一帧另用一个窗口比较。原 WAV 字节不变。GitHub Actions 47484790251 的三系统独立 DSP 任务通过，含上一阶段 Python 绑定。正式发布暂缓。 [处理和测量示例](../sdk/portable-dsp/README.md#compare-standalone-hard-clip)

下一步复用 Float32 输入输出验证和原声混合，增加独立 C++ tanh 饱和。

<a id="ローカルmcpからハードクリップを呼ぶ"></a>
## 通过本地 MCP 调用硬削波

从 develop e75a9e06 起，若独立 C 库支持硬削波，本地 MCP 就提供 `portable_dsp_wav_hard_clip`。Windows 测试了三个 DLL 版本。新 DLL 与使用不同分块的直接 CLI 返回相同的 WAV 和元数据。还检查了无效上限、拒绝覆盖以及旧 DLL 不公开工具。正式发布暂缓。 [通过本地 MCP 调用](../sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

下一步把处理前后的 WAV 交给独立检测工具，核对峰值和 RMS 变化。

<a id="pcm16-wavにハードクリップをかける"></a>
## 对 PCM16 WAV 做硬削波

从 develop fb5bc8af 起，CLI 可用独立 Portable DSP 对 PCM16 WAV 做硬削波，并用 JSON 查询设置与结果。Windows 通过三项 WAV 与三项基础封装测试。drive 2、ceiling 0.5、mix 0.5 时，±24,576、±12,288、±6,144 的样本在 1、2、4,096 帧三种分块下相同。也确认拒绝截断 WAV 时不输出、保留原件和不覆盖既有输出。正式发布暂缓。 [WAV CLI 用法](../sdk/portable-dsp/README.md#standalone-hard-clip-wav)

下一步仅在已安装库提供该函数时，将此操作列入本地 MCP 能力列表。

<a id="独立pythonからハードクリップを使う"></a>
## 在独立 Python 中使用硬削波

从 develop 675b2d3f 起，使用 Python 标准库的示例可调用已安装 Portable DSP 的硬削波。Windows 通过三项硬削波与四项增益测试。只有 Float32 缓冲区的指定部分改变，无效输入不写入。旧 DLL 会明确报告缺少该函数，既有增益仍可用。正式发布暂缓。 [Python 示例](../sdk/portable-dsp/README.md#standalone-hard-clip)

下一步增加 PCM16 WAV CLI，让外部工具使用同一处理的输出与说明。

<a id="独立c-apiにハードクリップを追加する"></a>
## 为独立 C API 增加硬削波

从 develop 4e14884c 起，C 增加 `portable_dsp_c_process_hard_clip`。Windows 通过 13 项原生 CTest 和一项使用已安装库的 C 消费者 CTest。检查了立体声输出、无效上限以及出现非有限值时保留输入。保留原有 37 个导出函数，只新增一个，ABI 仍为 1。Python 绑定和托管 CI 另行验证。正式发布暂缓。 [C API 与设置](../sdk/portable-dsp/README.md#standalone-hard-clip)

下一步从独立 Python 封装调用它，验证旧库行为及缓冲区边界。

<a id="独立portable-dspでウェット信号をハードクリップする"></a>
## 用独立 Portable DSP 对湿声做硬削波

从 develop a5cc9622 起，C++ 处理支持驱动、湿声上限及与原声的混合。Windows Clang 23.1.6 通过 13 项原生 CTest 和使用已安装库的独立 C++ CTest。检查了阈值、分块、逐声道输入输出和出现非有限值时保留输入。示例将输入 ±1 变为 ±0.75。重新生成参考链接后，GitHub Actions 47483668296 通过三系统独立 SDK 包测试。Ubuntu 全量文档检查仍有未译条目。正式发布暂缓。 [硬削波使用步骤](../sdk/portable-dsp/README.md#standalone-hard-clip)

下一步通过 C ABI 提供相同处理，并核对与现有导出函数的兼容性。

<a id="生成した2小節のメロディーとベースを試聴する"></a>
## 试听生成的两小节旋律和贝斯

从 develop 5542fba9 起，示例把生成的 Core 中主奏八音和贝斯六音换算为采样位置，并用独立 Portable DSP 写出 WAV。112 BPM 下第二小节从第 102,857 帧开始，48 kHz 立体声 PCM16 共 205,714 帧。以 257 和 4,096 帧分块时输出逐字节一致，每小节末尾静音。Windows 上 Harmony 和 Phrase 的五项试听测试通过，空 Core 不生成输出。真实 DAW 和其他系统尚未验证。正式发布暂缓。 [双声部试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-phrase)

下一步实现独立 Portable DSP 硬削波，验证 Float32 阈值和分块处理。

<a id="mcpがライブラリごとに即時停止を公開する"></a>
## 在 MCP 中按库公开立即停止能力

从 develop feb5940c 起，本地 MCP 的单音、延迟发送和复音工具先检查共享库的停止行为，再公开 `note-choke`。Windows 核对新 DLL、加入停止事件之前的复音 DLL，以及只支持单音的旧 DLL。新 DLL 的三个工具均返回从第 3 帧开始静音的 PCM16。旧 DLL 的模式不列出该事件，并以 `invalid_request` 拒绝，不生成 WAV。远程连接、真实 DAW 和其他系统尚未验证。正式发布暂缓。 [本地 MCP 使用步骤](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

下一步核查重新生成后的分发 CI，并准备通过独立 Portable DSP 试听生成的 Phrase 旋律和贝斯的示例。

<a id="phrase-apiリファレンスから2小節の実行例を開く"></a>
## 从 Phrase API 参考打开两小节示例

从 develop 8e306e67 起，重新生成 JavaScript、TypeScript 和 Python 的 Phrase API 参考及四语版本。增加示例后，CI 检测到索引仍有指向旧示例的链接。本地通过了 API 索引、168 页、195 张图和 2,538 个翻译条目的检查。该提交的托管 CI 待确认。正式发布暂缓。 [两小节示例](../../../MUSIC_GENERATION_ENGINE.zh.md#sequence-two-phrase-bars)

下一步让 MCP 能力列表按实际共享库支持的立即停止事件确定。

<a id="wavの発音プログラムで即時停止を使う"></a>
## 在 WAV 发声程序中使用立即停止

从 develop 715593a5 起，发声 JSON 的 `note-choke` 影响 WAV 输出，`--describe LIBRARY` 可查询所选共享库实际支持的事件。Windows 十项 WAV 测试和既有 MCP 回归通过。新 DLL 从第 3 帧停止，旧 DLL 的说明只列出原有事件，拒绝处理时不生成 WAV。MCP 动态公开留待后续。增加两小节示例后的 CI 发现需重新生成参考索引。正式发布暂缓。 [WAV 使用步骤](../sdk/portable-dsp/README.md#sine-voice-program-wav)

下一步重新生成包含新示例的 API 参考，并在 MCP 能力列表中体现各库的事件支持。

<a id="独立python音源からノートを即時停止する"></a>
## 从独立 Python 音源立即停止音符

从 develop 5154f817 起，Python 的 `SineEvent` 增加 `note-choke`。Windows 通过六项单音、四项复音及八项已有 WAV 测试。释放中的音符在指定帧停止，单声部池可在同帧发出下一个音。旧 ABI 1 DLL 拒绝事件但不改输出，之后仍可处理原有音符事件。WAV JSON、MCP 和 CLAP 接入留待后续。正式发布暂缓。 [独立 Python 使用步骤](../sdk/portable-dsp/README.md#python-sine-voice)

下一步验证能否在不触碰正在使用的音源时判断另行安装的共享库是否支持该事件。

<a id="インストール済みsdkで2小節の作例を検証する"></a>
## 使用已安装的 SDK 验证两小节示例

从 develop d2fd1bad 起，分发验证在独立安装的 npm 和 Python wheel 环境运行两小节示例。本地 Windows 分发验证全部完成，核对字节一致和第二小节失败时无输出。前一阶段 GitHub Actions 运行 47481816902 通过 Windows CLAP 和三个系统的独立 SDK 包测试。新示例的托管 CI 待确认。Ubuntu 全量文档检查仍有未翻译条目。正式发布暂缓。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

下一步验证独立 Portable DSP 的 Python 封装能立即停止音符。

<a id="c-abiからもノートを即時停止する"></a>
## 通过 C ABI 立即停止音符

从 develop c5acbae0 起，C 的单音和复音音源增加 `PORTABLE_DSP_C_SINE_NOTE_CHOKE`。Windows 通过 12 项原生 CTest 和八项既有 Python WAV 测试。C 示例验证指定位置开始静音、同帧复用声部及拒绝非零增益。新旧 DLL 的 37 个导出函数一致。旧 DLL 拒绝新事件且不改输出，新 DLL 从第 3 帧停止。Python 封装和 CLAP 接入及其他系统验证留待后续。正式发布暂缓。 [在 C 中使用音源](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

下一步在独立 Python 封装中加入同一事件。

<a id="独立c音源にノートの即時停止を追加する"></a>
## 为独立 C++ 音源增加立即停止音符

从 develop f3e9f611 起，`note_choke` 可在指定采样帧立即停止正在发声或释放中的音符。声部池可在同一帧的后续事件复用腾出的声部。Windows Clang 23.1.6 通过 12 项 CTest，包括既有 C ABI 示例。检查了停止位置、其他 ID 的处理、无效输入时保留输出和单声部复用。C ABI 与 CLAP 的接入及其他系统验证另行进行。正式发布暂缓。 [独立 C++ API 用法](../sdk/portable-dsp/README.md#sine-voice-pool)

下一步在保留既有 C ABI 兼容性的前提下添加此事件。

<a id="1小節のphraseを2小節のアレンジにつなぐ"></a>
## 将单小节 Phrase 串成两小节编曲

从 develop 14891bd2 起，Core 示例依次生成 C 和 F 小节。每小节的主奏、贝斯和鼓进入各自空片段，并基于已验证的第一小节 Core 生成第二小节。Windows 上两套 SDK 的 4,311 字节输出一致，Core Validator 无诊断。两项双语测试核对了全部 38 个事件的位置，且第二小节的无效片段不会写出中间 Core。多小节 OSTFP 事务与实时外部 Provider 留待另一阶段。正式发布暂缓。 [两小节示例](../../../MUSIC_GENERATION_ENGINE.zh.md#sequence-two-phrase-bars)

下一步核查 Windows CLAP 与 SDK 分发 CI，并用独立安装的 SDK 验证两小节示例。

<a id="windowsのclapビルドとharmonyの改行別照合を修正する"></a>
## 修复 Windows CLAP 构建并按两种换行核对 Harmony

develop cebae3ae 上，Ubuntu、Windows 和 macOS 的独立 WAV 任务均通过。禁用 Windows 头文件的宏展开修复了 CI 中 CLAP 参考宿主的编译失败。本地 Windows Clang 通过八项 CLAP CTest 和八声部音源 33 项独立验证，后者跳过 11 项、零警告。Harmony 按 SDK 保留换行符的行为检查 LF 879 字节和 CRLF 895 字节。JavaScript 和 Python 各通过 17 项专项测试。修复后的托管 CI 仍待确认，另一全语言文档检查仍有未译条目。正式发布暂缓。 [独立 WAV CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

下一步核对修复后的 Windows 结果，使用既有 API 确定安全串接单小节 Phrase 候选的条件。

<a id="windowsとmacosのciで単体zipからwav合成を検証する"></a>
## 在 Windows 与 macOS CI 中从独立 ZIP 验证 WAV 合成

从 develop 0b07f9d5 起，Windows 和 macOS 任务解压独立源码 ZIP，用安装后的 C ABI 验证 WAV 合成。本地 Windows 用 Clang 23.1.6 和 MinGW DLL 命名按工作流步骤通过八项。GitHub Actions 运行 47479999418 确认现有 Ubuntu 独立 ZIP、WAV、MCP 任务通过。托管 MSVC 和 macOS 结果待确认。另一 Windows CLAP 验证在包含 `windows.h` 的参考宿主三处 `std::min` 编译失败。正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

下一步修复 `sdk/portable-dsp/examples/clap/host_test.cpp` 的 Windows 构建并检查 GitHub Actions 的 WAV 与 CLAP 结果。

<a id="wav合成のイベント領域をブロック単位で確保する"></a>
## 按块为 WAV 合成分配事件空间

从 develop dd5d55d7 起，独立 Portable DSP WAV 渲染器按事件最多的块确定原生空间大小。Windows 复现旧版本在 4,096 字节限制下拒绝分散的 1,024 个事件。修复后 16 与 64 帧分块得到相同预期 PCM，把同样事件集中到一个块则拒绝且不生成文件。八项 WAV 和本地 MCP 回归通过。两种试听 WAV 在 4,096 字节限制下均保持原 SHA-256。其他系统和真实 DAW 未验证。正式发布暂缓。 [独立 DSP WAV 合成步骤](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

下一步检查各系统 CI 是否用已安装的 Portable DSP 运行同样的 WAV 测试，并补齐缺少的任务。

<a id="終止形と調を選んでportable-dspで試聴する"></a>
## 选择终止式和调性并用 Portable DSP 试听

从 develop 9438eced 起，试听示例增加 `--ending` 和 `--mode`。Windows 三项试听测试通过。独立 Portable DSP C ABI 将 C、Am、F、C 和 Am、F、Dm、Am 分别渲染为 48 kHz、八秒的立体声 PCM16 WAV。以 257 与 4,096 帧分块时每份 WAV 均逐字节一致，小节末尾均为静音。默认 C、F、G、C 的 SHA-256 不变。原步骤中 4,096 字节的上限在该环境无法初始化声部池，故将步骤更新至已验证的 65,536 字节。其他系统及真实 DAW 未验证。正式发布暂缓。 [试听复现步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步在 `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` 计算单块内事件的峰值数量，让长而稀疏的发声程序在同一内存限制下运行。

<a id="和声候補で下属和音から主和音に着地する"></a>
## 让 Harmony 候选从下属和弦终止于主和弦

从 develop 4225d969 起，Harmony 的 `ending` 支持 `plagal`。内置进行在 C 大调为 C、Am、F、C，在 A 自然小调为 Am、F、Dm、Am。内置与自定义 Provider 在生成和应用时均核对第三小节下属和弦和第四小节主和弦。Windows 通过 TypeScript 构建、112 项 JavaScript 及 99 项 Python 测试。两个 SDK 输出的 879 字节 Core 一致，Validator 无诊断，既有 OSTFP 示例也读回同样的和弦和位置。实时 AI 接入和真实 DAW 未验证。正式发布暂缓。 [和声生成步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

下一步在 `examples/sdk/preview-generated-harmony.py` 中选择终止式和调式，通过独立 Portable DSP 生成的 WAV 进行试听对比。

<a id="単体ソースzipからclapのビルドまで検証する"></a>
## 验证从独立源码 ZIP 构建 CLAP

从 develop 7b9e8d47 生成的独立 ZIP 含 107 个文件。解压后核对校验和以及 README 的 31 个不同本地链接。Windows 从工作树外构建库和可选 CLAP 模块，通过 11 项库 CTest 与八项 CLAP CTest。Ubuntu 独立 CI 从复制工作树改为生成、解压 ZIP 并校验。更改后的 Ubuntu CI 未确认。正式发布暂缓。 [独立 ZIP 与构建步骤](../sdk/portable-dsp/README.md)

下一步为 Harmony 候选增加从下属和弦落到主和弦的终止，并兼容已有选择。

<a id="portable-dspの単体ソースzipを作る"></a>
## 创建 Portable DSP 独立源码 ZIP

从 develop 9ee7d19f 起，`python tools/package_source.py --portable-dsp` 可把已提交源码、MIT 许可证和示例打包为独立 ZIP。同一提交打包两次的哈希一致。Windows 在工作树外解压后，库 CTest 12 项、独立 C++ 八项、独立 C 一项通过。同一提交的既有 `--edition` ZIP 与旧打包器输出逐字节一致。核查了 README 的 38 个本地链接。ZIP 只在本地创建。正式发布暂缓。 [独立构建步骤](../sdk/portable-dsp/README.md)

下一步从包含该改动的提交重新打包，确认仅靠归档内容即可阅读 README 引用的 FIR 图。

<a id="テンポが途中で変わるコード進行を試聴する"></a>
## 试听中途改变速度的和弦进行

从 develop 3eab2eb4 起，用分数累计各速度段的时长。第二小节中途从 120 变为 90 BPM 时，和弦起始帧精确为 0、96,000、208,000 和 336,000。Windows 两项时钟测试通过，并验证拒绝落在采样点之间的边界。464,000 帧的立体声 WAV 在以 257 和 4,096 帧分块时逐字节相同。正式发布暂缓。 [试听示例和速度变化步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步创建本地独立 Portable DSP 源码 ZIP，并验证在 OSTF 仓库外的构建和使用。

<a id="8ボイス音源の処理時間を参照ホストで測る"></a>
## 在参考宿主测量八声部音源的处理时间

从 develop e09fcfe1 起，可在 48 kHz、256 帧块长下分别对独立 API 与 CLAP 处理同一声音的 20,000 块计时。Windows Core i5-6600 三次运行中，CLAP 八音发声的中位数为 23.8–24.0 µs，第 99 百分位为 62.2–148.3 µs。每次有 29–34 块超过 5.333 ms 缓冲周期，发声中的 CLAP 最大值为 17.456 ms。两条路径输出吻合，八项 CLAP CTest 通过。测量使用参考宿主的普通线程，真实 DAW 尚未验证。正式发布暂缓。 [四语复现步骤及测量值](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

下一步在 Harmony 试听应用加入速度变化的时钟验证，核对 OSTF Source Tick 到独立 DSP 采样帧的映射。

<a id="独立した8ボイスのclap音源を追加する"></a>
## 增加独立八声部 CLAP 音源

从 develop c2235cf1 起，独立 CLAP ID 的模块使用已安装 Portable DSP 的八个声部。Windows 首轮因缺静态链接设置而加载失败，修正后八项 CLAP CTest 通过。宿主检查了 A4 和 E5 同时发声、仅释放一个音、增加第九个音时维持既有波形以及恢复增益。复音独立验证器通过 33 项、跳过 11 项，失败和警告均为零。真实 DAW 的操作和负载尚未测量。正式发布暂缓。 [八声部音源规范](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

下一步在参考宿主反复处理 256 帧块，分别测量音源直接调用和 CLAP 适配器的处理时间。

<a id="同時発音数を超えたときの処理を選べるようにする"></a>
## 选择超过复音上限时的处理策略

从 develop 1f41902e 起，C++ 声部分配达到上限时可保留现有发声，仅略过新开启事件，并提供略过数量。Windows 通过 12 项 CTest。单声部测试略过两次请求的结果与仅渲染已接受事件完全一致。无效事件会拒绝整个块且不改计数和输出。默认设置与 C ABI 继续拒绝整个块。正式发布暂缓。 [声部上限策略 API](../sdk/portable-dsp/README.md#sine-voice-pool)

下一步接入 CLAP 复音乐器，并独立于单音预览模块验证加载与发声。

<a id="生成したコード進行を独立dspで試聴する"></a>
## 用独立 DSP 试听生成的和弦进行

从 develop 4dab0eec 起，应用将采纳到 Core 的 C、F、G、C 转成 24 个音符开启和关闭事件供试听。在 120 BPM、PPQ 960 和 48 kHz 下测试了精确的和弦起点换算与结尾静音。Windows 上三声部独立 DSP 生成 384,000 帧、1,536,044 字节的立体声 WAV，257 与 4,096 帧分块结果一致。变速和真实 DAW 播放不在本次范围。正式发布暂缓。 [四语播放路径与试听](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步研究以独立于既有单音 CLAP 预览的模块接入多声部。

<a id="ローカルmcpから複数ボイスで和音を鳴らす"></a>
## 通过本地 MCP 使用多个声部演奏和弦

从 develop 97e8bc12 起，工具列表增加 `portable_dsp_wav_sine_voice_pool`。Windows 当前 DLL 生成一秒和弦，与 CLI 输出逐字节一致。检查了输入输出模式、声部与内存不足的错误以及拒绝覆盖。仅支持单音或无音源的 DLL 不会公布该工具。正式发布暂缓。 [MCP 参数与示例](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

下一步在应用中将 Music Generation Engine 的和弦进行转为音符事件，验证通过独立 DSP 试听的路径。

<a id="jsonの複数ノートを一つのpcm16-wavにする"></a>
## 将 JSON 中的多个音符渲染为一个 PCM16 WAV

从 develop ab8aca1f 起，`--voice-pool` 可以用多个声部处理绝对帧音符列表。一秒的 48 kHz 立体声示例有 C、E、G 的三次开启及三次独立关闭。Windows 以 257 帧和 4,096 帧分块生成的 WAV 字节一致。七项直接 WAV 测试和当前 MCP 回归通过，分配第三个音失败时不留下输出文件。正式发布暂缓。 [JSON 和命令示例](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

下一步让本地 MCP 识别复音 DLL，并在既有单音命令之外公布独立工具。

<a id="pythonの独立アプリから複数ボイスを呼び出す"></a>
## 从独立 Python 应用调用复音音源

从 develop eff80eb7 起，Python 可用标准库 ctypes 调用 `SineVoicePool`。Windows 通过三项声部池、四项单音、六项 WAV 测试及当前 DLL 的本地 MCP 回归。双音发声期间可释放并复用其中一个声部，因空闲声部不足而拒绝的块保持输出和状态。只支持单音的旧 ABI 1 DLL 仍可使用单音，并明确报告不支持声部池。正式发布暂缓。 [四语 Python 示例](../sdk/portable-dsp/README.md#python-sine-voice-pool)

下一步添加命令和测试示例，在 JSON 中指定绝对帧上的重叠音符，以复音输出 PCM16 WAV。

<a id="複数ボイスの音源をc-abiから使う"></a>
## 通过 C ABI 使用复音音源

从 develop d4076e03 起，C ABI 1 增加复音创建、渲染、重置和释放。Windows 通过库 CTest 12 项及一个独立 C 安装测试。C 示例核对双音同时发声和释放结束后复用声部。超过容量或内存上限时保持输出。Windows DLL 保留已有 33 个公开函数并新增四个。正式发布暂缓。 [C ABI 与示例](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

下一步从 Python 调用同一复音池，并验证可区分仅支持单音的旧 DLL。

<a id="cの音源に同時発音数とノートidによるボイス割当を追加する"></a>
## 为 C++ 音源增加复音及按音符 ID 分配声部

从 develop 4bfd664f 起，`SineVoicePool` 按音符 ID 分配空闲声部，释放结束后可复用。准备时指定发声数、事件容量和内存。没有空闲声部或事件无效时拒绝整个块，保持播放状态及输出。Windows 通过库 CTest 12 项和独立安装消费者八项。样本与固定分配三个声部的示例逐一一致，并验证逐声道输出、跨块释放及同一 ID 再次发声。处理时间上限尚未测量。正式发布暂缓。 [C++ API 与用法](../sdk/portable-dsp/README.md#sine-voice-pool)

下一步通过独立 C ABI 提供相同声部分配，并确认保留既有 ABI 1 符号。

<a id="独立したcアプリで3音の和音を鳴らす"></a>
## 在独立 C++ 应用中发出三音和弦

从 develop a96cbd0b 起，运行示例用三个 `SineVoice` 实例为 C4、E4、G4 发声，按各自音符 ID 释放。48 kHz 下的 128 帧一次处理或按 17 帧分块，逐样本一致，也符合各音的振幅与包络公式。Windows 通过八项独立应用 CTest。本次省略 WAV 回归，自动分配与复用声部留待后续。正式发布暂缓。 [和弦发声、释放图与示例](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

下一步设计多声部的动态分配与释放，以替换按音符固定分配的做法。

<a id="2言語のホストから同じharmony-providerを使う"></a>
## 从两种语言的宿主使用同一个 Harmony Provider

从 develop f9e9cef3 起，Python 宿主也可使用同一独立进程 Harmony Provider。Windows 两项跨宿主测试通过。采纳 C、F、Dm、G 候选所得 Core 在两种语言中 SHA-256 一致。各宿主会拒绝响应 ID 不符、结尾不同、输出超限及超时。Python 读取标准输出至上限，超过时终止进程。真实 AI 接入和其他系统执行尚未验证。正式发布暂缓。 [四语运行示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步在 C++ 应用中组合多个独立 Portable DSP 音源，验证和弦发声与单独处理音符关闭。

<a id="clap音源の出力ゲインを保存復元する"></a>
## 保存和恢复 CLAP 音源的输出增益

从 develop 954ab220 起，独立 CLAP 音源将输出增益保存到 12 字节状态流，并可在另一实例中恢复。检查了短读短写、输入截断、模块标识、异常值和多余的尾随字节。处理中的自动化不会覆盖恢复值，下一次发出的 A4 使用恢复值。原有增益效果器的状态字节保持一致。Windows 通过六项 CLAP CTest。独立验证器通过 33 项、跳过 11 项，失败和警告均为零。真实 DAW 保存尚未验证。正式发布暂缓。 [四语状态格式](../sdk/portable-dsp/README.md#clap-sine-instrument)

下一步回到 Music Generation Engine，核对 Python 宿主如何使用同一外部 Harmony Provider 的 JSON 及其验证条件。

<a id="clap音源にホストから操作できる出力ゲインを追加する"></a>
## 给 CLAP 音源增加宿主可控的输出增益

从 develop c5c8297a 起，独立 CLAP 音源提供范围为 0 至 1 的 `Output Gain`。动态宿主在同一块内发送 MIDI 和增益事件，核对左右同时变化、同一位置最后值生效、处理之外的值更新、拒绝越界事件及解除静音后的相位。Windows 通过六项 CLAP CTest。clap-validator 0.4.1 通过 28 项、跳过 16 项，失败和警告均为零。实际 DAW 和预设保存尚未验证。正式发布暂缓。 [音源和输出增益](../sdk/portable-dsp/README.md#clap-sine-instrument)

下一步将输出增益保存到 CLAP 状态流，并在动态宿主中验证恢复到新的音源实例。

<a id="別プロセスのharmony候補を既存のsdkで検証する"></a>
## 用现有 SDK 验证另一个进程返回的 Harmony 候选

从 develop 9a758baa 起，JavaScript 宿主示例将精简的调性和拍号上下文交给独立 Python 进程，并用现有 Harmony Provider 验证对方返回的四个级数。源乐谱字节、标识符和保护区留在宿主。Windows 通过示例和两项回归，生成 C、F、Dm、G 四个和弦。拒绝相关 ID 不匹配、结尾不符、超过 4 KiB 的输出和三秒超时。无需更改公共 API 或规范模式。真实服务连接和其他系统执行尚未验证。正式发布暂缓。 [四语设计图和复现步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步研究独立 Portable DSP CLAP 音源公开参数的方式，验证宿主可调整的首个操作。

<a id="ローカルmcpで音源とディレイを一度に処理する"></a>
## 通过本地 MCP 同时处理音源和延迟

从 develop 3107789b 起，本地 MCP 的 `portable_dsp_wav_sine_delay_send` 可同时接收音符列表和延迟设置。Windows 通过当前 DLL 的 stdio 回归、独立 WAV 检测及两种旧 DLL 的测试。八帧示例中，MCP 每块一帧、直接命令每块三帧，WAV 字节一致。检查了拒绝越界的延迟或增益、覆盖和音频目录外路径，以及旧库不显示该工具。正式发布暂缓。 [四语参数与操作步骤](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

下一步研究 Music Generation Engine 的外部 Provider 如何通过本地进程连接复用已有生成与候选验证。

<a id="pythonから音源とディレイを一つのwavへ書き出す"></a>
## 从 Python 将音源和延迟写入同一 WAV

从 develop ff5b2ca3 起，可用 C ABI 音源和固定延迟将直达声与返回相加后写成 PCM16。Windows 上六项直接渲染测试和既有 MCP 回归通过。八帧输出与 C++ 示例一致，并验证了相加后的限幅、拒绝无效增益和覆盖。一秒立体声示例延迟 1,920 帧，在 257 和 4,096 帧分块下产出相同 WAV。其他系统的 CI 尚未确认。正式发布暂缓。 [机器可读的输入、输出和使用步骤](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

下一步将相同处理公开为独立的本地 MCP 工具，以便在工具列表选择仅音源渲染或混合延迟。

<a id="独立アプリで音源とディレイをミックスする"></a>
## 在独立应用中混合音源和延迟

从 develop 89400a3a 起，使用已安装 Portable DSP 的 C++ 示例混合直达声和延迟返回。48 kHz 立体声八帧无论一次处理还是按 3、3、2 分块，全部样本一致。第 3 帧左右为 −0.375，第 7 帧左右仅余 0.125 的延迟返回。Windows Clang 23.1.6 的独立应用八项 CTest 通过，包括 WAV 回归。其他环境的 CI 尚未确认。正式发布暂缓。 [信号路径图和运行示例](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

下一步先结合安装的 C ABI 和既有 Python WAV 工具复现同样处理，再扩展 MCP 命令。

<a id="clapリミッターで非正規化数を処理しホスト設定を復元する"></a>
## 在 CLAP 限制器中处理次正规数并恢复宿主设置

从 develop ff33986d 起，仅在 x86-64 音频回调内将 Float32 次正规数按零处理。Windows clap-validator 0.4.1 修复前五次中一次出现慢 3.22 倍的警告，修复后五次均无警告。新宿主测试在修复前失败，修复后核对了延迟后的静音，以及成功和出错时均恢复浮点设置。六项 CLAP CTest 和 11 项独立库 CTest 通过。其他 CPU 架构和真实 DAW 负载尚未测量。正式发布暂缓。 [CLAP 限制器规范](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

独立 Portable DSP 的下一步是添加音源接入既有效果器和混音器的示例，并验证处理边界。

<a id="ostfpにリードベースドラムをまとめて反映する"></a>
## 将主奏、贝斯和鼓一起应用到 OSTFP

从 develop 41fe89be 起，TypeScript/JavaScript 和 Python 提供在已有 OSTFP 中一并应用 Phrase 候选的 API。它保留三条混音路由和附件，更新 Manifest 中 Score 和 Production 的哈希引用。输入 ZIP 或内嵌 Core 校验失败、第三个候选被修改或项目含 Audio Model 时拒绝。Windows 上通过 TypeScript 构建、111 项 JavaScript 和 98 项 Python 测试。两个 SDK 的 5,975 字节输出一致，Validator 无诊断。正式发布暂缓。 [示例与四语 API 指南](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

下一步用 clap-validator 重测独立 CLAP 限制器的微小信号处理，确认先前警告的复现条件。外部 Provider 通信与多小节 Phrase 留待后续。

<a id="別のローカルmcp接続で発音と無音の区間を測る"></a>
## 通过另一本地 MCP 连接测量发声和静音区间

从 develop 2b0078ab 起，运行示例将渲染器返回的 WAV 名称传给独立检测服务器。Windows 通过全部 MCP 回归和四项直接渲染测试。八帧测试核对了每声道的峰值、峰值位置和 RMS。一秒示例与直接 CLI 的 WAV 相同；20 个 50 毫秒窗口中，450–500 和 950–1,000 毫秒的峰值与 RMS 均为零。两个发声区间的峰值均为 0.25。Linux CI 结果尚未确认。正式发布暂缓。 [四语步骤与测量图](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

下一步核对 `sdk/typescript/src/package.ts` 和 `sdk/python/src/ostf_sdk/_package.py` 中的 Melody 应用处理，确定在保留既有路由的同时将 Phrase 三个声部一并应用到 OSTFP 的范围。

<a id="ローカルmcpから発音リストをwavにする"></a>
## 通过本地 MCP 将发声列表转换为 WAV

从 develop 60ef12a6 起，现有 stdio 适配器增加 `portable_dsp_wav_sine_voice`，以 JSON 参数接收发声列表。Windows 使用当前 DLL 和两种旧 ABI 1 DLL 的 MCP 测试均通过。八帧立体声输出与直接 CLI 的 WAV 逐字节一致，拒绝覆盖和音频目录外的路径，亦不会在旧 DLL 的工具列表中出现。正式发布暂缓。 [本地 MCP 使用方法](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

下一步连接现有的独立 WAV 检测服务器，让生成音频的客户端通过另一个连接测量样本。

<a id="jsonの発音リストを単独でwavに書き出す"></a>
## 用独立工具将 JSON 发声列表导出为 WAV

从 develop 6d2b2353 起，独立 CLI 接收绝对采样帧上的音符事件，返回 PCM16 WAV 和机器可读结果。Windows 四项专项、27 项既有 PCM16 处理及 MCP 回归均通过。一秒示例为 48 kHz 立体声、48,000 帧、四个事件和 192,044 字节，在 257 和 4,096 帧分块下得到相同 WAV。检查了事件顺序、空 WAV、无效计划、重复 JSON 键和保留已有文件。 [四语命令和 JSON 示例](../sdk/portable-dsp/README.md#sine-voice-program-wav)

下一步让本地 MCP 通过参数接受同一 JSON，并验证输出字节与 CLI 一致。正式发布暂缓。

<a id="独立したpythonアプリで単音音源を使う"></a>
## 在独立 Python 应用中使用单音音源

从 develop f8658da6 起，可运行示例通过 Python 标准库 ctypes 调用 Portable DSP 单音音源。Windows 四项音源测试通过，也确认了旧 ABI 1 缺少音源符号时会通知。安装的 DLL 生成八帧，振幅符合预期。使用共用封装的 31 项既有效果测试和 MCP 回归通过，另一旧 DLL 的两项可选测试跳过。 [Python API 与使用步骤](../sdk/portable-dsp/README.md#python-sine-voice)

下一步从带绝对帧位置的机器可读发声列表独立写出 PCM16 WAV。正式发布暂缓。

<a id="独立したcアプリから単音音源を呼ぶ"></a>
## 从独立 C 应用调用单音音源

从 develop 3c60d6c4 起，C ABI 1 增加音源创建、渲染、重置和释放。Windows Clang 23.1.6 通过库 CTest 11 项及仅使用安装文件的 C 消费者 CTest 一项。DLL 保留 29 个符号并新增四个。C 示例验证了立体声发声和释放、奈奎斯特频率拒绝、事件容量边界及无效事件时保留输出。 [四语 C API 和示例](../sdk/portable-dsp/README.md#c-abi-sine-voice)

下一步从 Python 使用同一音源，验证能否识别旧 ABI 1 库是否支持音源。正式发布暂缓。

<a id="独立clapインストラメントでmidiから発音する"></a>
## 用独立 CLAP 乐器播放 MIDI 音符

从 develop d5562c4a 起，独立立体声 CLAP 音源使用已安装的 Portable DSP。Windows Clang 23.1.6 与 CLAP 1.2.7 通过六项 CTest，验证 48 kHz 的 A4、忽略其他声道的音符关闭、力度为零时释放及重置。首次验证发现低采样率下不能激活音源。修复后可在 8 kHz 运行，仅跳过达到或超过奈奎斯特频率的音符。clap-validator 0.4.1 对该音源通过 19 项、跳过 25 项，失败和警告均为零。 [四语 MIDI 输入和音源源码](../sdk/portable-dsp/README.md#clap-sine-instrument)

制作 DAW 和实时性能尚未验证。既有 CLAP 限制器再次通过 CTest，独立验证器对次正规数输入报出一次速度下降警告。下一步为独立音源增加 C ABI，另行检查速度差。正式发布暂缓。

<a id="単音音源をチャンネル別バッファーに出力する"></a>
## 将单音音源输出到逐声道缓冲区

从 develop 81811b6e 起，`SineVoice` 支持逐声道 Float32 输出。Windows Clang 23.1.6 通过库 CTest 11 项，以及使用已安装库的独立应用 CTest 六项。两种布局输出一致，在块之间切换时保留相位、发声和释放状态。缓冲区重叠、声道数不符和空声道会被拒绝，输出保持原状。 [逐声道输出示例](../sdk/portable-dsp/README.md#standalone-sine-planar)

下一步使用该输出创建独立 CLAP 乐器，并用宿主的 MIDI 事件验证发声。正式发布暂缓。
