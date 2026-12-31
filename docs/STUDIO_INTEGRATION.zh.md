# OSTF Studio 与 SDK 集成状态及判定标准

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK 兼容表](../sdk/features/compatibility.zh.md) · [功能成熟度](../sdk/features/maturity.zh.md)

公开版看 main，最新开发版看 C。A、B 为已并入 C 的旧开发快照。功能名链接至成熟度表，↳ 表示具体操作。

**● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外**

● 表示确认调用 SDK 或共用 Tools 合同。× 仅针对已查路径。? 表示缺少调用或结果证据，未注明的原因未知。本次未重新运行测试。机器辅助编写。

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · 本地开发版 · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)
- B · `codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)
- **C** · `codex/track-inspector` · `bd9b403132d62eec9b331ce71bb7d23f9d2858bd` · [SDK 1.1.29](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/6cd49f4faa445822ec61a1b247a1bd70b5685dbe)

C 沿用的路径中 A/B 指原始证据。C 的 Windows x64 记录见 HANDOFF.md 和 docs/SDK_REPLACEMENT_AUDIT.md。

`README.md` = `third_party/ostf-sdk/README.md` · `sdk_writer.py` = `src/ui/sdk_writer.py` · `SDK_REPLACEMENT_AUDIT.md` = `docs/SDK_REPLACEMENT_AUDIT.md`

[DAW 各功能的 SDK 成熟度](#daw) · [文件转换](#area-conversion) · [乐谱与工程](#area-files) · [钢琴卷帘与 MIDI 编辑](#area-midi-editing)

[记谱与编辑](#area-notation) · [音乐生成与各声部](#area-arrangement) · [多小节编曲与节奏](#area-composition) · [保留原演奏的局部再生成](#area-regeneration)

[生成方案的比较、试听与采纳](#area-generation-review) · [播放控制、速度与拍号](#area-transport) · [音源与 DSP](#area-sound) · [音高与音频编辑](#area-pitch)

[歌声合成、发音与配唱](#area-voice) · [演唱表现与听感评估](#area-voice-expression) · [歌声宿主集成、回放与重新合成](#area-voice-host) · [音频分析、语音与歌词](#area-analysis)

[噪声排查与降噪](#area-noise) · [音源分离与 WAV 导出](#area-separation) · [Tools 发现与协商](#area-tools) · [Tools 乐谱编辑与保存](#area-score-tools)

[Tools 工程同步](#area-project-sync) · [通过 Tools 控制插件](#area-plugin-control) · [各插件格式的宿主支持](#area-plugin-formats) · [网络协作](#area-network)

<a id="daw"></a>
## DAW 各功能的 SDK 成熟度

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [读写 OSTFP](../sdk/features/maturity.zh.md#daw) | ◐ | ◐ | ◐ | ◐ | 打开乐曲或工程，检查版本与概览 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | 已确认打开，未验证所有字段编辑。 |
| [播放、停止与循环（帧控制）](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [多轨录音](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [实时 MIDI 录制](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [MIDI 文件交换](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | 仅 PPQ，保存前检查损失。 |
| [速度与拍号图](../sdk/features/maturity.zh.md#daw) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>速度与拍号 → 精确 BPM 和拍组 · B `sdk_writer.py:277` | 仅已保存的变化点 |
| [音频片段编辑（裁剪与移动）](../sdk/features/maturity.zh.md#daw) | ? | ? | ◐ | ◐ | 移动区域 → 在副本中更改起始 Tick · B `sdk_writer.py:61`<br>裁剪区域 → 在副本中指定起始帧和长度 · B `sdk_writer.py:63` | 仅副本，不支持的素材或设备依赖可能导致拒绝。 |
| [多遍录音选段（按演奏段选择）](../sdk/features/maturity.zh.md#daw) | ? | ? | ◐ | ◐ | 指定一次反复 → 在副本中选择 Comp、静音或恢复默认 · B `sdk_writer.py:68`<br>检查每轮反复的覆盖设置和侧链路径 · B `sdk_writer.py:785` | 限所列操作 |
| [音频时间伸缩与变形](../sdk/features/maturity.zh.md#daw) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | 仅 DAWproject 导出。保调需 clip_stretch，实时变速未验证。 |
| [离线单声道移调](../sdk/features/maturity.zh.md#daw) | ? | ? | ● | ● | B · 校正单音 → 新 WAV<br>Windows x64 在 16/44.1/48 kHz 下 PCM 完全一致，音高中位数误差在 1e-8 Hz 以内。未验证听感与界面。 `HANDOFF.md` · `tests/sdk_pitch.py` | 限能连续测得音高的单音 · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| [撤销与重做](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [键盘音源合成](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [采样器与鼓垫](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [通道混音台](../sdk/features/maturity.zh.md#daw) | × | × | × | × | Studio 实时效果与电平表 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Studio 自有实现 |
| [总线、发送与侧链](../sdk/features/maturity.zh.md#daw) | ? | ◐ | ? | ◐ | 用独立检测 WAV 进行离线侧链压缩 A `HANDOFF.md:59` | 仅确认侧链压缩 |
| [串联插入效果](../sdk/features/maturity.zh.md#daw) | ? | ◐ | ? | ◐ | 用 Python 离线将已保存的串行处理图渲染为 WAV A `sdk_writer.py:361` | 仅离线 WAV |
| [参数自动化](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [第三方插件](../sdk/features/maturity.zh.md#daw) | ◐ | ◐ | ◐ | ◐ | 发现 VST3 工具并请求编辑提案 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | 仅确认接收提案。 |
| [响度与频谱测量](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [轨道冻结](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [混缩与 WAV 导出](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [分轨导出](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [网络协作](../sdk/features/maturity.zh.md#daw) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [工程间音符交换](../sdk/features/maturity.zh.md#daw) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | SDK 另存副本。默认写入不变，外部 DAW 播放未验证。 |
| [歌手分配与歌声恢复](../sdk/features/maturity.zh.md#daw) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | 每个实例一个声部，两个声部分开验证。 |

<a id="studio-files"></a><a id="musicxml"></a><a id="area-conversion"></a>
## 文件转换

**C · Convert → SDK file conversion** · 预览损失并确认后另存。基础 Python 环境验证 78 条路径，含可选编码器共 87 条，按方向计数。未验证手动操作或第三方播放。 `tests/sdk_conversion.py --all-routes`

**本地集成测试 · Windows x64** · 在 Studio `9db97165` 下，用 `tools/bundle_sdk_python.py` 的临时副本从 SDK Git 对象生成 ZIP。启用可选编解码器后，重建的 ZIP 和另加 `sdk/theory/ostf_theory.py` 的 wheel 均完成了 87 条文件副本转换路径。wheel 本身不含该理论模块。测试在选择目标时传入 JSON。尚未验证 `src/ui/SdkConversion.cpp` 的界面操作或 macOS arm64。`src/ui/MainComponent.cpp` 的常规 DAWproject 读写和歌声导出仍使用原有实现。下表保留原有版本和判定。

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [OSTFP 乐谱提取与打包](../sdk/features/maturity.zh.md#scope-package-conversion) | ? | ? | ? | ● | C · OSTFP ↔ Core | 仅封装乐谱，不重建省略的素材。 |
| [乐谱与 MIDI 互转 · SMF 0/1](../sdk/features/maturity.zh.md#scope-score-midi) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | 仅 PPQ，保存前检查损失。 与 b12365a 原生整曲及单轨导出对比，20 组事件一致。临时接入另存 9 次。常规保存和拖放未改。 两种布局各23种和弦与 b12365a 读取函数一致。临时接入从 OSTF 和 OSTFP 经 MIDI 恢复和弦。 再触发、鼓和五种控制事件与 b12365a 导入函数核对 8 例，排除 ID 和关音力度。临时接入分别保存两种格式的导入结果。 临时接入保存四个工程。读取函数在 1.2 返回两个可编辑轨道，2.0 仅返回概览。未验证界面操作。 00ecea0 读写 Core 5.2，核对无演奏的 SMF 0、SMF 1 及单轨。未测界面和 macOS。 三种布局均核对未保存音符的通道 1 和轨道默认通道 7。 7fbdaec 宿主脚本与 C++20 在 Core 6 和 OSTFP 2 的六次末尾延长中结果一致。未测界面拖动。 7fbdaec 脚本与 C++20 在通道 1/7 的七条标记转换路径上结果一致。未测界面。 7fbdaec 脚本与 C++20 经 Core 6 和 OSTFP 1.2/2.0 合并的六次结果一致。未测界面。 [Windows x64 共 48 例字节一致，含曲长计算及运行状态。Python 脚本和 C++20 各 10 例一致。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#midi-extent) [Windows x64 已对照两种组合及编辑后的尾音。界面与 macOS 未测。](../examples/sdk/conversion-host/README.md#score-comps) |
| [ChordPro 导出](../sdk/features/maturity.zh.md#scope-chordpro) | ? | ? | ? | ● | C · Core → ChordPro | 单独运行 7fbdaec 的宿主脚本，Core 6 和 OSTFP 2 的编辑中歌词一致。界面仍使用原生导出。 |
| [立体声导出 · 7 种格式](../sdk/features/maturity.zh.md#scope-rendered-audio) | ? | ? | ? | ● | C · render_worker · PyAV 16.0.1 | 立体声文件 44.1/48 kHz，最多 16 MiB 且不超过 400 万帧。Opus 需 48 kHz，依赖编码器。 |
| [音频素材互转 · WAV、AIFF、FLAC](../sdk/features/maturity.zh.md#scope-pcm-exchange) | ? | ? | ? | ● | C · WAV / AIFF / FLAC | 需 SoundFile 0.13.1 |
| [MIDI 事件互转 · SMF 0/1](../sdk/features/maturity.zh.md#scope-midi-events) | ? | ? | ? | ● | C · SMF 0/1 ↔ MIDI events | 仅文件事件交换，不含实时录制。 C++20 已核对临时音符导出 SMF 1。新增轨道的拖放导出尚未验证。 |
| [DAWproject 音符双向转换](../sdk/features/maturity.zh.md#scope-exchange-dawproject) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | 另存副本已验证纯录音、纯音符加混音和混合项目。常规打开和保存仍使用原生代码。 [DAWproject 集成测试](#dawproject-tests) 00ecea0 原生函数核对通道 10 的 GM 鼓轨和通道 10、3 的混合旋律轨。未测界面和 macOS。 双向启用 zeroGainAtMinus100Db，以 00ecea0 原生读写函数核对两条音轨和主输出的零音量和独立静音开关。 00ecea0 原生导出核对未保存音符、音量、声像、静音、独奏和 MIDI 分配。临时宿主验证 Core 5.2/6 和 OSTFP 1.2/2.0。常规保存未改。 核对 3 个阶梯点和 2 个线性点。 00ecea0 核对周期 1920、长度 4800 tick 的三个音，末音 480 tick。临时宿主和 C++20 使用映射在 Core 6 和两版 OSTFP 中恢复周期。应用未测。 临时宿主与 C++20 在两版中往返三个录音区间。两版均通过绑定原始字节的映射同时恢复录音和音符循环。 两版均核对共享录音范围及嵌套片段位置。临时宿主与 C++20 用映射和未改动的文件恢复了两版 WAV 层级、共享 ID 和播放结束位置。 两版均核对三点伸缩和 WAV，2.0 另测四点。未验证分段边界音质。 两版均核对声像阶梯 8 点、线性 11 点、跨速度变化的音量 4 点及 WAV 字节。片段曲线展开到轨道。 两版均核对写入音量的 7000 帧 PCM24。声像仍可编辑。 两条同名轨道按 ID 分配三条曲线，核对第一轨循环的 7000 帧和第二轨原始 WAV。 两版均将一条混合曲线转为线性并保留另一条阶梯曲线。重新导入核对第 4800 tick 和总长 4801。 [提前音保留在歌曲第 0 和 120 刻度。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64 已核对省略曲长及超出片段的音符。界面及 macOS 未测。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64 已对照两种组合及编辑后的尾音。界面与 macOS 未测。](../examples/sdk/conversion-host/README.md#score-comps) [两次往返核对一次提前音、三次循环音和共享 WAV。](../examples/sdk/conversion-host/README.md#daw-loop-window) [核对从延音中途播放及首尾截短。](../examples/sdk/conversion-host/README.md#daw-loop-cursor) [核对播放终点、尾部静音和循环长度。](../examples/sdk/conversion-host/README.md#daw-note-stop) [共享音符按各自播放范围展开。](../examples/sdk/conversion-host/README.md#shared-note-stops) [在 960 PPQ 下跨速度变化的 1 秒为 1530 刻度。](../examples/sdk/conversion-host/README.md#seconds-note-placement) [按秒定位的子片段路由到另一轨道。](../examples/sdk/conversion-host/README.md#nested-note-seconds) [0.25 秒重复三次分别为 480、415、350 刻度。](../examples/sdk/conversion-host/README.md#note-content-seconds) [泳道与引用已验证为 415 和 350 刻度。](../examples/sdk/conversion-host/README.md#lane-seconds) [嵌套音符已验证为 830 和 700 刻度。](../examples/sdk/conversion-host/README.md#nested-second-gates) [共享列表往返验证 18 种组合。](../examples/sdk/conversion-host/README.md#shared-second-lists) [时间单位继承往返验证 18 种组合，核对 WAV 淡入淡出。](../examples/sdk/conversion-host/README.md#lane-clocks) [按秒指定声像与增益，完成 8 种往返验证。](../examples/sdk/conversion-host/README.md#seconds-automation) [共享片段内自动化往返验证 8 种组合。](../examples/sdk/conversion-host/README.md#local-seconds-automation) [混合声像插值往返验证 12 种组合。](../examples/sdk/conversion-host/README.md#mixed-clip-pan) [共享源时间单位往返验证 18 种组合。](../examples/sdk/conversion-host/README.md#shared-lane-clocks) [共享 WAV 往返验证 36 种组合。](../examples/sdk/conversion-host/README.md#shared-audio-clocks) [嵌套音符引用](../examples/sdk/conversion-host/README.md#nested-lane-references) [共享录音与控制点](../examples/sdk/conversion-host/README.md#shared-placement-clocks) [录音与局部控制点](../examples/sdk/conversion-host/README.md#mixed-seconds) [伸缩录音的相对位置](../examples/sdk/conversion-host/README.md#relative-warp-placement) [录音循环时长](../examples/sdk/conversion-host/README.md#audio-loop-stops) [嵌套录音循环](../examples/sdk/conversion-host/README.md#placed-loops) [共享录音层级](../examples/sdk/conversion-host/README.md#shared-wav-layout) [共享伸缩映射](../examples/sdk/conversion-host/README.md#shared-warp-layout) [局部自动化](../examples/sdk/conversion-host/README.md#shared-automation-layout) [轨道和片段自动化](../examples/sdk/conversion-host/README.md#track-automation-layout) [嵌套曲线](../examples/sdk/conversion-host/README.md#nested-track-layout) [音符轨曲线](../examples/sdk/conversion-host/README.md#note-envelope-layout) [音符与曲线](../examples/sdk/conversion-host/README.md#mixed-note-layout) [多组音符](../examples/sdk/conversion-host/README.md#split-note-layout) [共享音符引用](../examples/sdk/conversion-host/README.md#linked-note-layout) [嵌套引用](../examples/sdk/conversion-host/README.md#placed-note-layout) [父片段播放范围](../examples/sdk/conversion-host/README.md#parent-note-windows) [同级引用](../examples/sdk/conversion-host/README.md#branched-note-layout) [混合音符](../examples/sdk/conversion-host/README.md#mixed-reference-branches) [部分播放](../examples/sdk/conversion-host/README.md#partial-note-visits) [子片段播放范围](../examples/sdk/conversion-host/README.md#inline-note-windows) [按循环分割](../examples/sdk/conversion-host/README.md#split-branch-windows) [独立片段](../examples/sdk/conversion-host/README.md#standalone-note-windows) [后续循环](../examples/sdk/conversion-host/README.md#later-note-loop-visits) [共享源循环](../examples/sdk/conversion-host/README.md#shared-note-loop-sources) [嵌套共享源](../examples/sdk/conversion-host/README.md#nested-shared-sources) [继承或明确指定父音轨各 48 例在 960 PPQ 下一致](../examples/sdk/conversion-host/README.md#nested-shared-lanes) [含空音轨的双目标分配共 96 例一致](../examples/sdk/conversion-host/README.md#empty-note-destinations) [12 例声像一致。SDK 保留了原生导出遗漏的 8 条音量曲线。](../examples/sdk/conversion-host/README.md#note-destination-layouts) [子容器 48 例音符和声像一致。SDK 保留了原生导出遗漏的 48 条音量曲线。](../examples/sdk/conversion-host/README.md#nested-note-destinations) [父子音符组在 Windows 上比较96例，2272个音符一致。原生重写丢失96条音量曲线。](../examples/sdk/conversion-host/README.md#mixed-depth-groups) [无曲线时在 Windows 上比较72例，1032个片段和1704个音符一致。](../examples/sdk/conversion-host/README.md#plain-note-groups) [单组音符在 Windows 上比较48例，688个片段和1136个音符一致。](../examples/sdk/conversion-host/README.md#single-note-group) [继承秒单位，Windows 上24例的344个片段和568个音符一致。](../examples/sdk/conversion-host/README.md#nested-seconds) [Windows 上48例均恢复空片段的位置和长度。](../examples/sdk/conversion-host/README.md#routed-tail) [Windows 上48例中144个空片段的位置和长度一致。](../examples/sdk/conversion-host/README.md#routed-markers) [Windows 上48例中144个空片段的名称与启用状态一致。](../examples/sdk/conversion-host/README.md#routed-attributes) [Windows 上48例均保留长名称，共144个。](../examples/sdk/conversion-host/README.md#compact-tail) [Windows 上48例共1152个重复名称及状态一致。](../examples/sdk/conversion-host/README.md#repeated-tail) [Windows 上24例共保留324个本地空片段。](../examples/sdk/conversion-host/README.md#local-markers) [Windows 上24例，每轨两组以拍计时的片段。](../examples/sdk/conversion-host/README.md#local-groups) [Windows 上24例共核对72个声像点。增益仅在 SDK 端验证。](../examples/sdk/conversion-host/README.md#local-curves) [Windows 上24例共核对96个以拍或秒计时的声像点。](../examples/sdk/conversion-host/README.md#local-clocks) [Windows 上48例秒单位片段，192个音符和96个声像点一致。](../examples/sdk/conversion-host/README.md#local-clip-clocks) [Windows x64，fbc263ee。48例拍秒混合片段的192个音符和96个声像点一致。原测试在 midi-notes 停止。在内存中改用 formatKinds 查询并补充15条路径的样例后，原 Python 宿主保存了102条中的93条。加入 LibreSVIP 和 SoundFile 后全部102条保存成功。MIDI 音符 JSON 仅用 C++20 单独测试。GUI 和 macOS 未验证。](../examples/sdk/conversion-host/README.md#format-kinds) [Windows x64，fbc263ee。临时宿主副本加入 midi-notes、identifyJson 和 identifiedSha256。补充样例和可选编解码器后，103 条路径均已保存。独立进程输出的 45 字节 SMF 一致。原宿主仍误判音符 JSON。GUI 和 macOS 未验证。](../examples/sdk/conversion-host/README.md#identify-json) [Windows x64 临时宿主查询分谱 ID，第二分谱的九项输出一致。编辑器连接未验证。](../examples/sdk/conversion-host/README.md#notation-parts) [Windows x64，任选双声部中的一轨均可导出整份分谱。C++20 和 Python 脚本各 18 例一致。图形界面和 macOS 未验证。](../examples/sdk/conversion-host/README.md#notation-track) [MSVC 查询 6 例，脚本携带文件摘要导出 18 例。预览前检测到重新打包。](../examples/sdk/conversion-host/README.md#notation-source) 连续父片段另有 48 例一致。 部分和全部分轨共 96 例，中间文件和重新读取的片段顺序均一致。 Windows x64 原生读取对照的 80 例中，844 个片段和 1456 个音符在 960 PPQ 下一致。 Windows x64 原生读取对照的 48 例中，296 个片段和 496 个音符在 960 PPQ 下一致。 Windows x64 原生读取对照的 48 例中，292 个片段和 428 个音符在 960 PPQ 下一致。 Windows x64 原生读取对照的 56 例中，248 个片段和 360 个音符一致。 Windows x64 原生读取与 SDK 在 960 PPQ 下的 28 个用例中共 156 个片段和 220 个音符一致。界面未验证。 Windows x64 临时接入和 C++20 各 8 次转换一致。常规打开和保存未验证。 [Windows x64 临时连接，Core 5.2 和 OSTFP 1.2。另一轨循环时，回读 SDK 输出为3300 tick，原路径为960 tick。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#loop-tail) |
| [MusicXML 双向转换](../sdk/features/maturity.zh.md#scope-musicxml-roundtrip) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | 默认要求开头速度。临时开发版在无界面主机测试中对缺失速度指定 120 BPM，保留已有的 96 BPM。常规编辑仍使用原生实现。 临时接入核对八次合唱谱转换。读取函数在 1.2 返回两条可编辑轨道，2.0 仅概览。未验证界面操作。 a0ea243 的读取、编辑、保存函数分别保存四份原谱和首音升高半音的副本。临时接入及 C++20 核对 16 次 XML/MXL 的歌词、音高和时间。界面未验证。 a0ea243 编辑保存四份谱例，分别推迟起音、缩短时长、缩短并升高音高，共 12 份。临时接入与 C++20 核对 24 次 XML/MXL 的歌词、音符和时间轴。未验证界面。 a0ea243 在四份谱例中插入音符，并删除或替换和弦中未绑定歌词的音。临时接入和 C++20 核对 12 次 XML/MXL 的音符、歌词绑定和时间轴。界面未验证。 a0ea243 保存三次歌词修改和四个带歌词的新音符。临时接入和 C++20 核对 14 次 XML/MXL 的歌词、音符和时间轴。宿主拒绝直接编辑多段歌词的音符。未验证界面。 a0ea243 保存六次显示歌词修改和三次读音修改。临时接入及 C++20 核对 30 次 XML/MXL 的文字、声部、音符和时间轴。界面未验证。 与 a0ea243 的 readMusicXml 核对 24 例速度、音符及总时长。临时宿主和 C++20 验证 8 次转换。MXL 解压后核对 XML。未验证界面。 a0ea243 读取函数核对 4 个位置和速度。临时宿主与 C++20 核对 8 次 XML/MXL 转换。未验证界面及 macOS。 a0ea243 核对 16 种分数和弦。SDK 核对 8 次转换中的段落名。Studio 读取时忽略排练标记。未验证界面和 macOS。 a0ea243 读取函数核对 30 种调和 1920 tick 处的转调。临时宿主和 C++20 验证 8 次转换。未验证界面和 macOS。 a0ea243 核对 38 例实音和 8 次转换。Studio 读取记谱调，SDK 歌曲保留实音调性。未验证界面和 macOS。 a0ea243 原样读取和弦名称，因此使用 concert。SDK 的 written 模式转换为实音。未验证界面和 macOS。 7fbdaec 独立脚本与 C++20 的六次带指法 XML/MXL 往返一致。未测界面。 独立脚本 7fbdaec 和 C++20 六次打击乐往返一致。未测界面。 独立脚本 7fbdaec 与 C++20 的已采用第二声部输出一致。未测界面集成。 SDK 双谱表六项往返一致。调弦和变调夹只保留在报告中。 C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) · [TAB 1–2 声部](../examples/sdk/conversion-host/check_adopted_tab_voices.py) 已验证重新排版的双谱表的六条导入路径。 [验证 960 PPQ、188 个音符和休止符及变调夹省略。](../examples/sdk/conversion-host/README.md#duration-only) [验证单一有音高乐器和共享通道 16。](../examples/sdk/conversion-host/README.md#pitched-instrument) [验证含未分配通道的八个分谱。](../examples/sdk/conversion-host/README.md#assigned-parts) [验证旋律与打击乐两种排列。](../examples/sdk/conversion-host/README.md#mixed-percussion) [136 次击打，两个方向各 8 条短符杠。](../examples/sdk/conversion-host/README.md#kit-offbeat) |
| [MusicXML 4.0 · 部分导入](../sdk/features/maturity.zh.md#scope-musicxml) | ? | ● | ? | ● | 将起始速度写入独立 Core 6.0 副本 A `sdk_writer.py:703`<br>按小节映射在 Core 6.0 或 OSTFP 2.0 副本中设置反复 A `HANDOFF.md:89` | 仅复制播放信息，完整乐谱由 Studio 读取。 |
| [压缩 MXL 互转](../sdk/features/maturity.zh.md#scope-mxl) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | 默认要求开头速度。临时开发版在无界面主机测试中对缺失速度指定 120 BPM，保留已有的 96 BPM。常规编辑仍使用原生实现。 |
| [MusicXML 4.0 · Python CLI 导出](../sdk/features/maturity.zh.md#scope-xml-export) | × | × | × | ? | Studio → writePartXml · `ScoreView.cpp:434` | C 使用工作进程，直接调用 CLI 未确认。 CLI 往返验证指法、弦号和品位。 |
| [乐谱识别 · PDF / PNG → OSTF](../sdk/features/maturity.zh.md#scope-recognition) | × | × | × | × | Audiveris → MXL → MusicXML | Studio 需要 Audiveris 且只接受一个 MXL。SDK 示例从已审核的识别结果开始。 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.zh.md#recognition) 未确认调用 SDK CLI |
| [乐谱 PDF 导出 · OSTF → PDF](../sdk/features/maturity.zh.md#scope-pdf-export) | × | × | × | ● | C · SDK → score-pdf@1 | ReportLab 4.4.9 或 4.4.10 单声部导出，识别另计。 独立脚本 7fbdaec 与 C++20 的已采用第二声部输出一致。未测界面集成。 带指法、弦号和品位的 16 小节排在一页。 六弦、变调夹第2品，16小节共两页。 C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) [双声部附指板谱，16 小节共 62 列。](../examples/sdk/score-pdf/README.md#two-voices) 已测两行歌词和低声部三组延音线。 [和弦延音线 9 条、歌词 3 处。](../examples/sdk/score-pdf/README.md#paired-chords) 和弦指法及歌词各 9 处。 [8 小节，20 个叉形符头。](../examples/sdk/conversion-host/README.md#percussion-print) [验证 16 个移位符头及 16 组双符杠。](../examples/sdk/conversion-host/README.md#kit-sixteenths) [验证 32 组带符杠的和弦和 8 条短符杠。](../examples/sdk/conversion-host/README.md#kit-mixed-beams) |
| [扫描仪与 DAW 接入](../sdk/features/maturity.zh.md#scope-recognition-verification) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [歌声工程双向转换 · SVP](../sdk/features/maturity.zh.md#scope-exchange-svp) | × | × | × | ● | C · SVP 113 / 100 · voices-v1 / trackIds | 100 仅导出。按轨导出需 LibreSVIP，原厂编辑器未验证。 ad382e1 原生导出与两种歌词对应、三种声部选择结果一致。临时接入验证 activeLyrics。常规保存未改。 b12365a 临时接入从 Core 6.0 和 OSTFP 1.2、2.0 保存两种组合。主旋律及全部声部与原生导出一致。常规保存未改。 b12365a 临时接入验证两次重复。Core 6.0 和 OSTFP 2.0 输出 16 音，1.2 按不同组合输出 4 音。常规保存未改。 00ecea0 原生导出核对 513 和 8192 声部。临时宿主和 C++20 往返通过。界面和 macOS 未测。 反转注册顺序后，1100 和 8192 声部与原生输出一致。Core 6 与 OSTFP 2.0 的输出及全部声部 ID 一致。 保留主旋律并重新读入新增和声的日文名称。未验证界面操作。 [960 PPQ 下重叠一个刻度时分为两声部。](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [共享音符保留在两个声部，可省略未分配的音符。](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64 原生读写 Core 5.2 和 OSTFP 1.2，每种格式对照 16 例，含编辑中的名称。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#vocal-package) [跨禁用片段的歌词按链接顺序配对。](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [未指定声部的歌词跨越触发音。Windows x64 每种格式对照原生导出 6 例，含主旋律和和声。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [提前音保留在歌曲第 0 和 120 刻度。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64 已核对省略曲长及超出片段的音符。界面及 macOS 未测。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64 已对照两种组合及编辑后的尾音。界面与 macOS 未测。](../examples/sdk/conversion-host/README.md#score-comps) |
| [歌声工程双向转换 · VSQX](../sdk/features/maturity.zh.md#scope-exchange-vsqx) | ? | × | ? | ● | C · VSQX 4 · voices-v1 / trackIds | 按轨导出需 LibreSVIP，原厂编辑器未验证。 ad382e1 原生导出与两种歌词对应、三种声部选择结果一致。临时接入验证 activeLyrics。常规保存未改。 b12365a 临时接入从 Core 6.0 和 OSTFP 1.2、2.0 保存两种组合。主旋律及全部声部与原生导出一致。常规保存未改。 b12365a 临时接入验证两次重复。Core 6.0 和 OSTFP 2.0 输出 16 音，1.2 按不同组合输出 4 音。常规保存未改。 00ecea0 原生导出核对 16 声部。SDK 拒绝 17 声部。界面和 macOS 未测。 保留主旋律并重新读入新增和声的日文名称。未验证界面操作。 [960 PPQ 下重叠一个刻度时分为两声部。](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [共享音符保留在两个声部，可省略未分配的音符。](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64 原生读写 Core 5.2 和 OSTFP 1.2，每种格式对照 16 例，含编辑中的名称。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#vocal-package) [跨禁用片段的歌词按链接顺序配对。](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [未指定声部的歌词跨越触发音。Windows x64 每种格式对照原生导出 6 例，含主旋律和和声。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [提前音保留在歌曲第 0 和 120 刻度。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64 已核对省略曲长及超出片段的音符。界面及 macOS 未测。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64 已对照两种组合及编辑后的尾音。界面与 macOS 未测。](../examples/sdk/conversion-host/README.md#score-comps) |
| [歌声工程双向转换 · VPR](../sdk/features/maturity.zh.md#scope-exchange-vpr) | ? | ? | ? | ? | SDK CLI · LibreSVIP | 仅独立 CLI，Studio 所用 v1 工作进程不支持。 |
| [歌声工程双向转换 · USTX](../sdk/features/maturity.zh.md#scope-exchange-ustx) | ? | × | ? | ● | C · USTX 0.6 · voices-v1 / trackIds | 按轨导出需 LibreSVIP，原厂编辑器未验证。 ad382e1 原生导出与两种歌词对应、三种声部选择结果一致。临时接入验证 activeLyrics。常规保存未改。 b12365a 临时接入从 Core 6.0 和 OSTFP 1.2、2.0 保存两种组合。主旋律及全部声部与原生导出一致。常规保存未改。 b12365a 临时接入验证两次重复。Core 6.0 和 OSTFP 2.0 输出 16 音，1.2 按不同组合输出 4 音。常规保存未改。 00ecea0 原生导出核对 513 和 8192 声部。临时宿主和 C++20 往返通过。界面和 macOS 未测。 反转注册顺序后，1100 和 8192 声部与原生输出一致。Core 6 与 OSTFP 2.0 的输出及全部声部 ID 一致。 保留主旋律并重新读入新增和声的日文名称。未验证界面操作。 [960 PPQ 下重叠一个刻度时分为两声部。](../examples/sdk/conversion-host/README.md#vocal-source-overlap) 对照宿主紧凑 JSON 设置下的 USTX 输出。 [共享音符保留在两个声部，可省略未分配的音符。](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64 原生读写 Core 5.2 和 OSTFP 1.2，每种格式对照 16 例，含编辑中的名称。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#vocal-package) [跨禁用片段的歌词按链接顺序配对。](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [未指定声部的歌词跨越触发音。Windows x64 每种格式对照原生导出 6 例，含主旋律和和声。界面和 macOS 未测。](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [提前音保留在歌曲第 0 和 120 刻度。](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64 已核对省略曲长及超出片段的音符。界面及 macOS 未测。](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64 已对照两种组合及编辑后的尾音。界面与 macOS 未测。](../examples/sdk/conversion-host/README.md#score-comps) |
| [VSQ / UST](../sdk/features/maturity.zh.md#scope-legacy-vocal-files) | ? | ? | ? | ? | SDK CLI · LibreSVIP | 仅独立 CLI，Studio 所用 v1 工作进程不支持。 |
| [歌声编辑器内回放](../sdk/features/maturity.zh.md#scope-vocal-editor-check) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |

仅在内存测试中补充的15条路径。使用 musicxml-playback 合唱示例、宿主测试的 MXL 及以下样例。

| # | Input → Output | [SDK](../examples/sdk/conversion-host/README.md#format-kinds) |
|---|---|---|
| 4 | SMF 0/1 → OSTFP 1.2/2.0 | [check_midi_project.py](../examples/sdk/conversion-host/check_midi_project.py) · `fixture(fmt)`, `request(fmt, target)` |
| 4 | MusicXML/MXL → OSTFP 1.2/2.0 | [check_notation_project.py](../examples/sdk/conversion-host/check_notation_project.py) · `projectId` |
| 2 | DAWproject → OSTFP 1.2/2.0 | [check_production_daw.py](../examples/sdk/conversion-host/check_production_daw.py) · `local_clip_clock_fixture(content=("beats","seconds"), inherited=True, inline=True)`, `production-daw-v1`, 960 PPQ, `resolveNotes`, `resolveClipTiming`, `preserveEmptyClips` |
| 2 | OSTFP 1.2 / Core 5.2 → DAWproject | `production-daw-v1` / `score-daw-v1` |
| 2 | OSTFP 1.2 → MusicXML/MXL | `notation-project-v1` |
| 1 | OSTFP 1.2 → PDF | [check_adopted_part.py](../examples/sdk/conversion-host/check_adopted_part.py) · `adoptedPart=choice(embedded)` |


<a id="dawproject-tests"></a>
### DAWproject 集成测试

**Windows x64 · d14e19e1 · OSTFP 1.2 → DAWproject 1.0 → OSTFP 2.0**

用原生代码在纯音符 1.2 项目中将首音从 60 改为 61。保存后通过 SDK 经 DAWproject 转成 2.0，修改的音符、其余 3 个音符、6 个声像点、增益和静音均一致。原生保存纯录音 1.2 后保留共享 WAV 和两个区间。未验证界面、macOS arm64 及外部 DAW 播放。

SDK 另存副本。默认写入不变，外部 DAW 播放未验证。 Windows x64 · c18a4dd6 无界面主机临时加载开发版。嵌套音符与变速循环的时间和长度与原生输出一致。已回读空尾段。 两种路径在 120/90 BPM 下均与原生输出的六段音频偏移和淡入淡出一致。 嵌套分轨（6 音）和含直接音符（共 7 音）的两个示例经原生程序重读后，两轨分配、音高、起点及时长一致。 9db97165 无界面主机临时加载开发版。JSON、ZIP 两条路径经原生程序再次保存后保留 8 个阶跃和 11 个线性声像点。 81ffa203 无界面主机临时加载 ZIP。将音量写入 PCM24 后，8 个文件经原生程序再保存的全部采样一致。原生读取会跳过音量曲线。 在 81ffa203 临时接入 score-daw-v1。原生另存后，960 PPQ、两轨四片段、速度和拍号变化、段落、静音尾段和松键力度均一致。 临时接入 81ffa203。OSTFP 三轨经原生另存后，共享 WAV 字节、两个区间、淡入淡出、音量和声像一致，区间名有变化。临时测试副本新增两个用例后完成 89 条路径的另存。 原生读取器将 1.2 加载为可编辑的三轨两个音频区间。2.0 只显示概览。 临时接入 d14e19e1，补充三个另存用例后验证了 90 条路径。原生编辑并另存 1.2 后，经 DAWproject 保留音高 60→61 的修改、6 个声像点、WAV 和两个区间。常规读写仍使用原生代码。 在 d14e19e1 临时接入并复测 90 条路径。原生编辑 1.2 音符后，SDK 保留 −3 dB 静音总线、−7 dB 返回和两个发送。原生 DAWproject 另存丢失总线和发送。 d14e19e1 临时接入复测 90 条路径。加装 Stretch 后两种音高模式各 26,400 个采样与原生导出相差最多一个 PCM24 单位。常规保存未改。 原生导出把静音的编辑区间写成无声，SDK 可解除静音。需移除声音时不可自动切换。 `silenceMutedPrints` 启用无声输出后两种音高模式各 26,400 个采样均与原生导出相同。共享 WAV 和未渲染区间仍可能保留，不能保证删除音频。 纯录音 1 轨、2 区间、0 音符。原生另存 DAWproject 后 WAV、声像、速度、拍号及至第 7680 tick 的空白均一致。1.2 可编辑。临时接入复测 90 条路径。常规保存未改。 指定 allowNoteOnly 后原生另存 DAWproject 保留 4 个音符、2 条声像曲线、增益和静音。1.2 可编辑。d14e19e1 临时接入复测 90 条路径。常规保存未改。

<a id="ostfp"></a><a id="area-files"></a>
## 乐谱与工程

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [乐曲与工程读写](../sdk/features/maturity.zh.md#scope-score-io) | ● | ● | ● | ● | 打开乐曲或工程，检查版本与概览 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | 已确认打开，未验证所有字段编辑。 |
| ↳ 本地素材 | ? | ● | ● | ● | 核对所选本地素材，不访问 URI A `README.md:5`<br>选择本地文件 → 核对声明。无哈希时无法确认一致性。 · B `SdkScoreOverview.cpp:659` | 限所列操作 |
| ↳ 保存的 WAV | ? | ● | ? | ● | 保存已核验的备用 WAV A `HANDOFF.md:25` | 限所列操作 |
| ↳ 检查点 | ? | ● | ● | ● | 恢复候选工程检查点 A `README.md:39` · B README.md:28 | 限所列操作 |
| ↳ Interchange 原件 | ? | ? | ● | ● | 提取 OSTFP 1.4 保存并核对的 Interchange 原件，不访问 URI · B `sdk_writer.py:661` | 限所列操作 |
| ↳ OSTFP 1.4 | ? | ? | ● | ● | OSTFP 1.4 → 显示检查结果，不自动修复 · B `sdk_writer.py:231` | 限所列操作 |
| ↳ OSTFP 2.0 | ? | ? | ● | ● | OSTFP 2.0 → 分别提示六项操作的准备情况 · B `sdk_writer.py:293` | 限所列操作 |
| [Manifest 重复绑定诊断](../sdk/features/maturity.zh.md#scope-manifest-duplicate-diagnostic) | ? | ? | ? | ? | 不打开工程即可查看清单被拒原因 A `HANDOFF.md:19` | 只确认一般诊断，重复项显示未验证。 |
| [Package C · 读取预检](../sdk/features/maturity.zh.md#scope-native-package) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [Package C · 扩展报告](../sdk/features/maturity.zh.md#scope-package-report) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [OSTFP 读取（C++）](../sdk/features/maturity.zh.md#scope-native-package-languages) | ● | ● | ● | ● | 提取乐曲原始字节 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · A `README.md:43`<br>按清单提取内嵌 WAV [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · A `README.md:46` · B README.md:32,35 | C++ · ZIP32 |
| [Rust · OSTFP 读取](../sdk/features/maturity.zh.md#scope-rust) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [Rust · 通过 Package C 实现二进制兼容](../sdk/features/maturity.zh.md#scope-rust-package-c-binary) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [Rust crate · 编译器 ABI](../sdk/features/maturity.zh.md#scope-rust-abi) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [Rust 库 · 可替换的乐曲读取器](../sdk/features/maturity.zh.md#scope-rust-score-c-abi) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [OSTF Lite](../sdk/features/maturity.zh.md#scope-lite) | ? | ● | ● | ● | 展开 Lite 并检查从 Core 转换的结果 A `README.md:29`<br>Core／OSTFP → 保存 Lite 副本前查看损失或拒绝原因 · B `sdk_writer.py:454` | 保存前检查损失 |
| [Lite 音符区间](../sdk/features/maturity.zh.md#scope-lite-window) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [OSTFP 插件状态](../sdk/features/maturity.zh.md#scope-plugin-state) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [恢复预检](../sdk/features/maturity.zh.md#scope-restore) | ? | ◐ | ? | ◐ | 评估设备与预设恢复，未确认实际应用与发声 A `SDK_REPLACEMENT_AUDIT.md:23` | 未验证实际设备应用及播放 |
| [插件状态应用与回放](../sdk/features/maturity.zh.md#scope-restore-host) | — | — | — | — | 由宿主处理 | 由宿主负责 |
| [PCM 核验](../sdk/features/maturity.zh.md#scope-pcm) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [PCM 审核与听感](../sdk/features/maturity.zh.md#scope-pcm-quality) | — | — | — | — | SDK | SDK 合同范围外 |
| [外部 MIDI 输入](../sdk/features/maturity.zh.md#scope-midi-device) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |

<a id="score"></a><a id="area-midi-editing"></a>
## 钢琴卷帘与 MIDI 编辑

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [音符力度编辑](../sdk/features/maturity.zh.md#scope-tool-velocity) | ● | ● | ● | ● | 验证选中音符的力度提案 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` · B README.md:46 | VST3 · 限所列操作 |
| [音符拆分](../sdk/features/maturity.zh.md#scope-tool-split) | ● | ● | ● | ● | 验证 Note Split 提案并通过 Studio 撤销 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` · B README.md:43 | VST3 · 限所列操作 |
| [钢琴卷帘音符区间](../sdk/features/maturity.zh.md#scope-piano-roll-note-read) | ◐ | ◐ | ● | ● | 查看片段、音符和帧位置 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · A `README.md:56`<br>查询 Core 5.4／6.0 的源区间或演奏区间。音符、MIDI、歌词和音素查询限 6.0。 · B `sdk_writer.py:207` | 仅 B 确认区间查询 |
| [在空片段中输入音符](../sdk/features/maturity.zh.md#scope-piano-roll-note-place) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [控制变更（CC）](../sdk/features/maturity.zh.md#scope-midi-edit-cc) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [音色变更（PC）](../sdk/features/maturity.zh.md#scope-midi-edit-pc) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [弯音](../sdk/features/maturity.zh.md#scope-midi-edit-bend) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [通道触后](../sdk/features/maturity.zh.md#scope-midi-edit-channel-pressure) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [复音触后](../sdk/features/maturity.zh.md#scope-midi-edit-poly-pressure) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [移动、调整长度和删除音符](../sdk/features/maturity.zh.md#scope-piano-roll-general-edit) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |
| [钢琴卷帘与 MIDI Tools 提案](../sdk/features/maturity.zh.md#scope-midi-tool-value-transport) | ? | ? | ? | ? | 待验证 · Studio → SDK → MIDI | 缺少 Studio 调用记录 |

<a id="area-notation"></a>
## 记谱与编辑

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [和弦与音阶分析](../sdk/features/maturity.zh.md#scope-theory) | ? | ? | ? | ● | C · Fit · SDK scale plan · `tests/sdk_conversion.py` | 按音长评分。Node 24.24.0 只读 Core 6 / OSTFP 2 全曲报告，不支持 Clip Choices。 |
| [乐谱布局](../sdk/features/maturity.zh.md#scope-layout) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [单声部记谱](../sdk/features/maturity.zh.md#scope-melody) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [扩展记谱](../sdk/features/maturity.zh.md#scope-notation-options) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [钢琴谱跨谱表移动、符杠和休止符编辑](../sdk/features/maturity.zh.md#scope-piano-staff) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [节拍分组](../sdk/features/maturity.zh.md#scope-meter) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [多小节休止符](../sdk/features/maturity.zh.md#scope-notation) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [多小节休止建议](../sdk/features/maturity.zh.md#scope-rest-hints) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [音符与和弦编辑](../sdk/features/maturity.zh.md#scope-chords) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [乐句编辑](../sdk/features/maturity.zh.md#scope-phrase) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| ↳ 乐句副本 | ? | ● | ● | ● | 用选定片段生成乐句副本 A `HANDOFF.md:77` · B README.md:21 | 限所列操作 |
| [节奏量化](../sdk/features/maturity.zh.md#scope-quantize) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [演奏顺序与音符跟踪](../sdk/features/maturity.zh.md#scope-playback) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [DAW 播放定位显示](../sdk/features/maturity.zh.md#scope-playback-verification) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |

<a id="area-arrangement"></a>
## 音乐生成与各声部

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [四小节和弦进行](../sdk/features/maturity.zh.md#scope-gen-chords) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [终止式与进行变体](../sdk/features/maturity.zh.md#scope-gen-ending) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [单小节旋律](../sdk/features/maturity.zh.md#scope-gen-lead) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [根音与五音低音线](../sdk/features/maturity.zh.md#scope-gen-bass) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [底鼓、军鼓与踩镲](../sdk/features/maturity.zh.md#scope-gen-drums) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [同一小节的三个声部](../sdk/features/maturity.zh.md#scope-gen-phrase) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |

<a id="area-composition"></a>
## 多小节编曲与节奏

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [两小节乐句](../sdk/features/maturity.zh.md#scope-gen-two) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [带和弦的四小节三声部编曲](../sdk/features/maturity.zh.md#scope-gen-four) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [从前奏后生成四小节](../sdk/features/maturity.zh.md#scope-gen-intro) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [段落结构与轨道分配](../sdk/features/maturity.zh.md#scope-gen-layout) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [动机重复与变奏](../sdk/features/maturity.zh.md#scope-gen-motif) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [休止、反拍与时值](../sdk/features/maturity.zh.md#scope-gen-gates) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [变拍子与小节内和弦变化](../sdk/features/maturity.zh.md#scope-gen-groups) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [摇摆节奏与鼓过门](../sdk/features/maturity.zh.md#scope-groove) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |

<a id="area-regeneration"></a>
## 保留原演奏的局部再生成

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [保留原音并填补空隙](../sdk/features/maturity.zh.md#scope-gen-infill) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [保留长音重编旋律与低音](../sdk/features/maturity.zh.md#scope-gen-duet) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [只改写桥段旋律](../sdk/features/maturity.zh.md#scope-gen-bridge) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |
| [固定旋律只重写低音](../sdk/features/maturity.zh.md#scope-gen-retry) | ? | ? | ? | ? | 待验证 · Studio → SDK → Core | 缺少 Studio 调用记录 |

<a id="area-generation-review"></a>
## 生成方案的比较、试听与采纳

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [比较并应用两个编曲方案](../sdk/features/maturity.zh.md#scope-arrangement) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |
| [准备试听生成的乐句](../sdk/features/maturity.zh.md#scope-gen-audition) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |
| [按文字生成整首成品音频](../sdk/features/maturity.zh.md#scope-gen-full-song) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |
| [调回旧方案比较](../sdk/features/maturity.zh.md#scope-gen-recall) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |
| [生成候选诊断](../sdk/features/maturity.zh.md#scope-validation) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |
| [候选采纳](../sdk/features/maturity.zh.md#scope-adoption) | — | — | — | — | 由宿主处理 | 由宿主负责 |
| [外部 AI 与 DAW 编曲接入](../sdk/features/maturity.zh.md#scope-arrangement-verification) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |
| [伴奏的 DAW 回放与听感](../sdk/features/maturity.zh.md#scope-groove-verification) | ? | ? | ? | ? | 待验证 · Studio → SDK → Apply / Undo | 缺少 Studio 调用记录 |

<a id="studio-b"></a><a id="area-transport"></a>
## 播放控制、速度与拍号

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [播放、停止、定位与循环（帧控制）](../sdk/features/maturity.zh.md#scope-transport-frame-control) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| ↳ MIDI 初始状态 | ? | ● | ● | ● | 检查 Visit 起点的 MIDI 状态，任意跳转未确认 A `README.md:35` · B README.md:24 | 限所列操作 |
| [音频设备播放与定位后的状态恢复](../sdk/features/maturity.zh.md#scope-transport-device-playback) | — | — | — | — | 由宿主处理 · B README.md:50 | 检查 Visit 起点的 MIDI 状态，任意跳转未确认 A `README.md:35` |
| [Core 速度与拍号图](../sdk/features/maturity.zh.md#scope-core-tempo-meter-map) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>速度与拍号 → 精确 BPM 和拍组 · B `sdk_writer.py:277` | 仅已保存的变化点 |
| ↳ 帧 → Tick | ? | ? | ● | ● | 播放帧 → 对应反复轮次的精确源 Tick · B `sdk_writer.py:123` | 限所列操作 |
| [本地能力查询](../sdk/features/maturity.zh.md#scope-external-session) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [全局轨道试听路由](../sdk/features/maturity.zh.md#scope-global-lane-audition-routes) | ? | ? | ? | ? | 参考实现 | 未在 Studio 中验证 |

<a id="dsp"></a><a id="area-sound"></a>
## 音源与 DSP

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Keys · 分块合成](../sdk/features/maturity.zh.md#scope-keys) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [OSTF Synth · CLAP 乐器](../sdk/features/maturity.zh.md#scope-instrument-clap) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [Keys · 实时处理时限](../sdk/features/maturity.zh.md#scope-keys-deadline) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [正弦波音源](../sdk/features/maturity.zh.md#scope-sine) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [离线串联 DSP](../sdk/features/maturity.zh.md#scope-serial) | ? | ● | ? | ● | 用 Python 离线将已保存的串行处理图渲染为 WAV A `sdk_writer.py:361` | 仅离线 WAV |
| [Portable DSP · 原生 C ABI](../sdk/features/maturity.zh.md#scope-native-dsp) | ? | ? | ? | ? | 相关资料 · A `SDK_REPLACEMENT_AUDIT.md:65` | 通过 Portable DSP C ABI 处理音频块 |
| [DSP · 实时播放时限](../sdk/features/maturity.zh.md#scope-dsp-realtime) | × | × | × | × | Studio 实时效果与电平表 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Studio 自有实现 |
| [Portable DSP 分块处理](../sdk/features/maturity.zh.md#scope-dsp) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [滤波与均衡](../sdk/features/maturity.zh.md#scope-filters) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [动态处理](../sdk/features/maturity.zh.md#scope-dynamics) | ? | ◐ | ? | ◐ | 用独立检测 WAV 进行离线侧链压缩 A `HANDOFF.md:59` | 仅确认侧链压缩 |
| [立体声延迟](../sdk/features/maturity.zh.md#scope-delay) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [离线混响](../sdk/features/maturity.zh.md#scope-reverb) | × | × | × | × | 实时混响，SDK 的 Room 和 Plate 方案使用其他路径 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · A `SDK_REPLACEMENT_AUDIT.md:25` | Studio 自有实现 |
| [响度与频谱](../sdk/features/maturity.zh.md#scope-meters) | × | × | × | × | Studio 实时效果与电平表 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Studio 自有实现 |
| [外部设备多通道录音](../sdk/features/maturity.zh.md#scope-audio-device) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |

<a id="pitch"></a><a id="area-pitch"></a>
## 音高与音频编辑

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [离线音高处理](../sdk/features/maturity.zh.md#scope-pitch) | ? | ? | ● | ● | B · 校正单音 → 新 WAV<br>Windows x64 在 16/44.1/48 kHz 下 PCM 完全一致，音高中位数误差在 1e-8 Hz 以内。未验证听感与界面。 `HANDOFF.md` · `tests/sdk_pitch.py` | 限能连续测得音高的单音 · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| ↳ 常规移调 | × | × | × | × | 用 AudioPitchWarp 改变音高，未确认 offline-pitch-v1 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` | Studio 自有实现 |
| [音频区间编辑](../sdk/features/maturity.zh.md#scope-audio-editing) | ? | ? | ? | ? | B · SDK pitch | 导出单音未验证修改原片段。 |
| [音频时间变形渲染](../sdk/features/maturity.zh.md#scope-warp-render) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | 仅 DAWproject 导出。保调需 clip_stretch，实时变速未验证。 |
| [音高曲线裁剪与延长](../sdk/features/maturity.zh.md#scope-curve) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [音高对比试听](../sdk/features/maturity.zh.md#scope-audition) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [音高编辑听感评估](../sdk/features/maturity.zh.md#scope-audition-verification) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [音频片段裁剪与移动](../sdk/features/maturity.zh.md#scope-native-audio-region-edit) | ? | ? | ● | ● | 移动区域 → 在副本中更改起始 Tick · B `sdk_writer.py:61`<br>裁剪区域 → 在副本中指定起始帧和长度 · B `sdk_writer.py:63` | 仅副本，不支持的素材或设备依赖可能导致拒绝。 |
| ↳ WAV 位置 | ? | ? | ● | ● | 区域 ID 与 Tick → WAV 源帧（native／fit）。位置不能证明正在发声。 · B `sdk_writer.py:143` | 限所列操作 |
| [单个演奏段的音频 Comp 选择](../sdk/features/maturity.zh.md#scope-audio-visit-comp-selection) | ? | ? | ● | ● | 指定一次反复 → 在副本中选择 Comp、静音或恢复默认 · B `sdk_writer.py:68`<br>检查每轮反复的覆盖设置和侧链路径 · B `sdk_writer.py:785` | 限所列操作 |

<a id="singing"></a><a id="studio-voice"></a><a id="area-voice"></a>
## 歌声合成、发音与配唱

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [IPA 转 WAV 试听](../sdk/features/maturity.zh.md#scope-singing) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 | B 播放已合成 PCM，未确认直接调用 WAV 示例。 |
| ↳ 常规 MIDI 歌唱 | × | × | × | × | 使用 Studio 的 Singer 合成歌声 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · A `Singer.cpp:17` | Studio 自有实现 · B `docs/SDK_SINGER.md` |
| ↳ SDK 歌声合成 | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 | 需要定时音素与 Python，每实例一个声部。 |
| [日语二声部短句](../sdk/features/maturity.zh.md#scope-singing-phrase) | ? | ? | ? | ? | B · mixed.ostf | 两个声部的单独测试未覆盖此项。 |
| [五种语言的手工 IPA](../sdk/features/maturity.zh.md#scope-singing-ipa-languages) | ? | ? | ? | ? | B · mixed.ostf | 两个声部的单独测试未覆盖此项。 |
| [歌词自动注音](../sdk/features/maturity.zh.md#scope-singing-auto-pronunciation) | ? | ? | ? | ? | B · render_voice.py | 需要带时间的音素，自动发音未确认。 |
| [各声部歌手与声源指定](../sdk/features/maturity.zh.md#scope-voice-binding) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | 每个实例一个声部，两个声部分开验证。 |
| [歌声 MIDI 交换](../sdk/features/maturity.zh.md#scope-vocal-midi) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [C++ 演奏 IPA 音节](../sdk/features/maturity.zh.md#scope-native-vowels) | ? | ? | ? | ? | 参考实现 | 未在 Studio 中验证 |

<a id="area-voice-expression"></a>
## 演唱表现与听感评估

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [音符间的音高过渡](../sdk/features/maturity.zh.md#scope-singing-pitch) | ? | ? | ? | ? | 待验证 · Studio → render_voice.py | 缺少 Studio 调用记录 |
| [按元音时长控制颤音](../sdk/features/maturity.zh.md#scope-singing-vibrato) | ? | ? | ? | ? | 待验证 · Studio → render_voice.py | 缺少 Studio 调用记录 |
| [休止前的元音衰减](../sdk/features/maturity.zh.md#scope-singing-release) | ? | ? | ? | ? | 待验证 · Studio → render_voice.py | 缺少 Studio 调用记录 |
| [二声部重叠齿音抑制](../sdk/features/maturity.zh.md#scope-singing-deess) | ? | ? | ? | ? | 待验证 · Studio → render_voice.py | 缺少 Studio 调用记录 |
| [歌词清晰度与自然度](../sdk/features/maturity.zh.md#scope-singing-quality) | ? | ? | ? | ? | B · PCM | PCM 一致不能证明歌词清晰。 |

<a id="area-voice-host"></a>
## 歌声宿主集成、回放与重新合成

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Python 内部歌声引擎](../sdk/features/maturity.zh.md#scope-singing-internal) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 · render_voice.py | B 通过离线进程调用，未确认直接使用内部 API。 |
| [外部歌声引擎](../sdk/features/maturity.zh.md#scope-singing-host) | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 · `src/plugins/instruments/SdkSinger.h:94` | 合成需要 Python、完整 SDK 工作进程及素材，仅内置 ZIP 不足。 `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94` |
| [OSTFP 歌声回放与重新合成](../sdk/features/maturity.zh.md#scope-voice-archive) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [回放已保存歌声的片段](../sdk/features/maturity.zh.md#scope-singing-stored-range) | ? | ? | ◐ | ◐ | B · OSTFPCM1 · `docs/SDK_SINGER.md` | 已验证绝对位置播放与跳转，区间 API 未确认。 |
| [混合歌声回放](../sdk/features/maturity.zh.md#scope-hybrid) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [编辑后局部重合成](../sdk/features/maturity.zh.md#scope-refresh-host) | ? | ? | ? | ? | B · SDK render · `docs/SDK_SINGER.md` | 修改音符或速度需重新合成，局部刷新未确认。 |
| [声部分轨增量传输](../sdk/features/maturity.zh.md#scope-stem-session) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [歌声分轨交换](../sdk/features/maturity.zh.md#scope-vocals) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [实际 DAW、插件和实时播放](../sdk/features/maturity.zh.md#scope-singing-host-verification) | ? | ? | ◐ | ◐ | B · VST3 → PreviewTransport → Master<br>Windows x64、Python 3.12.16 分别合成两个声部，逐字节一致。恢复 VST3 状态并跳转后，44.1/48/96 kHz 主输出左右声道误差不超过 1e-7。未验证硬件输出或实时期限。 `docs/SDK_SINGER.md` · `src/app/Main.cpp:276` | 仅离线验证，未确认硬件输出和实时期限。 |

<a id="area-analysis"></a>
## 音频分析、语音与歌词

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [按电平变化定位起音](../sdk/features/maturity.zh.md#scope-onset-level) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [各乐器的起音偏差](../sdk/features/maturity.zh.md#scope-onsets) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [同音重奏与余音](../sdk/features/maturity.zh.md#scope-onset-repeat) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [按起音间隔估算速度](../sdk/features/maturity.zh.md#scope-analysis-tempo) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [单音音高与周期性](../sdk/features/maturity.zh.md#scope-analysis-tone) | × | × | ◐ | ◐ | 使用 Studio 自有音高分析 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · A `AudioPitchAnalysis.h:10` · B `SdkPitch.cpp:28` | B 仅测量导出的单个持续音。 |
| [分析结果审阅层](../sdk/features/maturity.zh.md#scope-analysis-guide) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [长录音分块分析](../sdk/features/maturity.zh.md#scope-analysis-blocks) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [WAV 语音转文字](../sdk/features/maturity.zh.md#scope-speech-text) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [按单词定位录音](../sdk/features/maturity.zh.md#scope-speech-words) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [从歌声自动提取歌词](../sdk/features/maturity.zh.md#scope-singing-transcription) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [为已有歌词对齐时间](../sdk/features/maturity.zh.md#scope-lyrics-align) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [导出带时间的 LRC 歌词](../sdk/features/maturity.zh.md#scope-lyrics-lrc) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [外部分析请求](../sdk/features/maturity.zh.md#scope-analysis-external) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |

<a id="area-noise"></a>
## 噪声排查与降噪

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [频谱峰值与嗡声排查](../sdk/features/maturity.zh.md#scope-spectrum-check) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |
| [以环境声为基准比较各频带](../sdk/features/maturity.zh.md#scope-noise-profile) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |
| [降噪前后响度比较](../sdk/features/maturity.zh.md#scope-loudness-check) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |
| [立体声相关性与单声道兼容性](../sdk/features/maturity.zh.md#scope-stereo-check) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |
| [白噪声下的音高误差](../sdk/features/maturity.zh.md#scope-white-noise-pitch) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |
| [相关噪声下的音高估计修正](../sdk/features/maturity.zh.md#scope-correlated-noise-pitch) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |
| [自动降噪与音频输出](../sdk/features/maturity.zh.md#scope-noise-reduction) | ? | ? | ? | ? | 待验证 · Studio → SDK → PCM | 缺少 Studio 调用记录 |

<a id="separation"></a><a id="area-separation"></a>
## 音源分离与 WAV 导出

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [持续音与打击音分离（HPSS）](../sdk/features/maturity.zh.md#scope-hpss) | ? | ? | ? | ? | 相关资料 · A `SDK_REPLACEMENT_AUDIT.md:28` | 用 HPSS 分离谐波与打击成分 |
| [按音高提取与残余信号](../sdk/features/maturity.zh.md#scope-guided) | ? | ? | ? | ? | 相关资料 · A `LocalStemAnalysis.h:8` | 用 pitch-comb 按指定音高提取 |
| [提取引导的音高校正](../sdk/features/maturity.zh.md#scope-guide-refine) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [分离结果导出 WAV](../sdk/features/maturity.zh.md#scope-separation-wav) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [分平面音频分离](../sdk/features/maturity.zh.md#scope-planar) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [分块分离与会话恢复](../sdk/features/maturity.zh.md#scope-separation-host) | ? | ? | ? | ? | 待验证 · Studio → SDK | 缺少 Studio 调用记录 |
| [按乐器分轨](../sdk/features/maturity.zh.md#scope-stems) | × | × | × | × | 使用 Studio 的 StemSeparator 分离乐器 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · A `StemSeparator.cpp:6` | HPSS 分离成分，无法按乐器输出。 |

<a id="tools"></a><a id="area-tools"></a>
## Tools 发现与协商

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Tools 协商（TypeScript / JS）](../sdk/features/maturity.zh.md#scope-negotiation) | ● | ● | ● | ● | main README.md:18 · A README.md:61 · B README.md:47 · negotiateDraftTool | VST3 · 限所列操作 |
| [Tools 协商（Python）](../sdk/features/maturity.zh.md#scope-python-tools) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [插件发现与加载](../sdk/features/maturity.zh.md#scope-tools-runtime) | ● | ● | ● | ● | 发现 VST3 工具并请求编辑提案 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | VST3 · 限所列操作 |
| [Tools 编辑审批](../sdk/features/maturity.zh.md#scope-tools-approval) | — | — | — | — | 由宿主处理 | 验证选中音符的力度提案 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` |
| [Tool 发现与启动](../sdk/features/maturity.zh.md#scope-tool-start) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |

<a id="area-score-tools"></a>
## Tools 乐谱编辑与保存

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [添加音阶](../sdk/features/maturity.zh.md#scope-tool-scale) | ● | ● | ● | ● | 为小节提议添加音阶，替换与删除由 Studio 处理 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · A `README.md:63` · B README.md:49 | VST3 · 限所列操作 |
| [乐谱修改的应用、保存与撤销](../sdk/features/maturity.zh.md#scope-tool-save) | ◐ | ◐ | ◐ | ◐ | 验证 Note Split 提案并通过 Studio 撤销 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` | 仅确认 Note Split 撤销，通用保存未确认。 |
| [MIDI 试听与录音片段采纳](../sdk/features/maturity.zh.md#scope-tool-take) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| ↳ 保存的录音 | ? | ● | ● | ● | 检查已保存的录音轮次及片段选择 A `README.md:31` · B README.md:20 | 限所列操作 |

<a id="area-project-sync"></a>
## Tools 工程同步

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [Project Sync · 变更通知](../sdk/features/maturity.zh.md#scope-sync-view) | ? | ? | ? | ? | 待验证 · Studio → Project Sync | 缺少 Studio 调用记录 |
| [读取授权与后台刷新](../sdk/features/maturity.zh.md#scope-sync-grants) | ? | ? | ? | ? | 待验证 · Studio → Project Sync | 缺少 Studio 调用记录 |
| [撤销与延迟通知](../sdk/features/maturity.zh.md#scope-sync-undo) | ? | ? | ? | ? | 待验证 · Studio → Project Sync | 缺少 Studio 调用记录 |
| [重开与保存冲突处理](../sdk/features/maturity.zh.md#scope-sync-save) | ? | ? | ? | ? | 待验证 · Studio → Project Sync | 缺少 Studio 调用记录 |
| [独立 DAW 同步验证](../sdk/features/maturity.zh.md#scope-sync-daw) | ? | ? | ? | ? | 待验证 · Studio → Project Sync | 缺少 Studio 调用记录 |

<a id="area-plugin-control"></a>
## 通过 Tools 控制插件

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [读取插件参数](../sdk/features/maturity.zh.md#scope-param-list) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [实时修改参数](../sdk/features/maturity.zh.md#scope-param-write) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [参数值与名称变更通知](../sdk/features/maturity.zh.md#scope-param-notify) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [音频块内自动化](../sdk/features/maturity.zh.md#scope-param-block) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [增改和删除自动化点](../sdk/features/maturity.zh.md#scope-param-points) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [独立控制多个实例](../sdk/features/maturity.zh.md#scope-param-pair) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [插件状态保存与恢复](../sdk/features/maturity.zh.md#scope-param-state) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [Global Mix 批量修改](../sdk/features/maturity.zh.md#scope-param-mix) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [查看与重排效果链](../sdk/features/maturity.zh.md#scope-chain-order) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [插入效果](../sdk/features/maturity.zh.md#scope-chain-add) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [删除效果](../sdk/features/maturity.zh.md#scope-chain-remove) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [替换与缺失恢复](../sdk/features/maturity.zh.md#scope-chain-replace) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |
| [外部应用控制](../sdk/features/maturity.zh.md#scope-tools-client) | ? | ? | ? | ? | 待验证 · Studio → OSTF Tools → plug-in | 缺少 Studio 调用记录 |

<a id="area-plugin-formats"></a>
## 各插件格式的宿主支持

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [VST3 宿主](../sdk/features/maturity.zh.md#scope-hosts) | ◐ | ◐ | ◐ | ◐ | 发现 VST3 工具并请求编辑提案 [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | 仅确认接收提案。 |
| [CLAP 宿主](../sdk/features/maturity.zh.md#scope-clap) | ? | ? | ? | ? | 相关资料 · A `SdkToolProposals.cpp:23` | 通过 CLAP 或 AUv3 接收提案 |
| [AUv3 宿主](../sdk/features/maturity.zh.md#scope-au) | ? | ? | ? | ? | 相关资料 · A `SdkToolProposals.cpp:23` | 通过 CLAP 或 AUv3 接收提案 |
| [AUv2 宿主](../sdk/features/maturity.zh.md#scope-auv2) | ? | ? | ? | ? | 未确认 | 缺少 Studio 调用记录 |
| [AAX 适配器](../sdk/features/maturity.zh.md#scope-aax) | — | — | — | — | SDK | SDK 合同范围外 |

<a id="area-network"></a>
## 网络协作

● 已接入 SDK · ◐ 部分接入 · × 未接入（其他实现） · ? 未确认 · — 范围外

| 功能 | main | A | B | C | Studio 路径与依据 | 未接入原因或限制 |
|---|:---:|:---:|:---:|:---:|---|---|
| [工程分段传输](../sdk/features/maturity.zh.md#scope-exchange-ranges) | ? | ● | ● | ● | 通过文件交换单项资源，不含网络传输 A `README.md:25`<br>项目交换 → 对照已检查的请求核对响应，按分段恢复文件 · B `sdk_writer.py:605` | 仅文件交换，网络发送未验证。 |
| [编辑提案与冲突](../sdk/features/maturity.zh.md#scope-exchange-review) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [断线后查询编辑结果](../sdk/features/maturity.zh.md#scope-network-recovery) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [Distributed Session 0.7 历史恢复](../sdk/features/maturity.zh.md#scope-session-history) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [Distributed Session 0.8 读取](../sdk/features/maturity.zh.md#scope-session-read) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [参与者身份和权限](../sdk/features/maturity.zh.md#scope-network-access) | — | — | — | — | 由宿主处理 | 由宿主负责 |
| [跨设备协作](../sdk/features/maturity.zh.md#scope-network-devices) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [多设备同步播放](../sdk/features/maturity.zh.md#scope-network-playback) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [使用双向 TLS 恢复编辑](../sdk/features/maturity.zh.md#scope-network-mtls) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [HTTPS 传输自动恢复](../sdk/features/maturity.zh.md#scope-network-delivery) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [独立启动协作宿主与发送端](../sdk/features/maturity.zh.md#scope-network-standalone) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [连接诊断与传输进度](../sdk/features/maturity.zh.md#scope-network-status) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
| [暂停和恢复参与者权限](../sdk/features/maturity.zh.md#scope-network-suspend) | ? | ? | ? | ? | 待验证 · Studio → Distributed Session | 缺少 Studio 调用记录 |
