<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-015.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-015.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-015.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-015.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 1401–1500

<a id="録音リージョンのテンポ変更を確認した記録を検証"></a>
## 验证录音区段变速的接受记录

从 develop 的 345386d1 起，参考操作显示整份审查结果的 SHA-256，其中包含秒位置和静音区间。仅在当前结果与调用方指定的审查一致时创建接受记录。10 项测试通过，涵盖 MusicXML 仅空白变化、Core 不变但 Manifest 变化以及 WAV 标识不同。源文件保留原样，候选由后续操作生成。下一步是将已接受的单个区段转换为更新引用的 OSTFP 候选。正式发布暂缓。 [创建并验证接受记录](../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

<a id="録音を含むostfpのテンポ変更を事前に比較"></a>
## 预览含录音的 OSTFP 的速度变更

从 develop 的 eaeef902 起，只读参考工具可比较单个原生录音区段在变速前后的秒位置、读取终点及静音。6 项测试通过，涵盖后续速度事件、120.1 BPM 的精确分数、Comp 或 WAV 不匹配的拒绝。CLI 也保留了原始 OSTFP。下一步是定义显式接受使用的标识与时效条件。写入保存结果及正式发布暂缓。 [应用速度前审查录音区段](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="ネイティブ録音のフレーム位置を元coreの十進bpmで計算"></a>
## 使用 Core 的十进制 BPM 计算原生录音帧位置

从 develop 的 ecce90be 起，Python 和 JavaScript 使用原始 JSON 中的 BPM 计算 Visit 播放位置和 Audio Comp 的截取范围。120.1 BPM 时理想终点帧为 12002000/1201，另一组 9608 Hz 的例子与帧区间 [4400, 5600) 完全一致。跨语言参考比对、TypeScript 构建、JavaScript 84 项和 Python 72 项测试均通过。下一步是定义核对录音位置变化后应用变更的条件。真实 DAW 验证与正式发布暂缓。 [复现帧位置检查](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="録音リージョンの秒位置と素材フレームを別々に照合"></a>
## 分别核对录音区段的秒位置和素材帧

从 develop 的 5f079ead 起，参考测试比较在 120 BPM 和 108.125 BPM 下引用相同 WAV 帧的原生录音。播放起点从 1/2 秒移至 96/173 秒，较慢速度下选定的帧提前用完。Python 与 JavaScript 的 Visit 检查一致。现有 OSTFP 导入将含录音区段的 Production 标记为需审查。120.1 BPM 时，Python 的帧分数与 JSON 精确十进制计算结果略有差异。下一步是检查两种 SDK 的速度读取路径。音频渲染及正式发布暂缓。 [录音区段与速度](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="ostfpのテンポ保存と復元をjavascriptとpythonで照合"></a>
## 比较 JavaScript 与 Python 的 OSTFP 速度保存和恢复

从 develop 的 2fa66c63 起，JavaScript 参考宿主也使用 Python 生成的 OSTFP 候选。两种宿主在独立的 SQLite 数据库中验证冲突、保存、撤销和重做，修订、ZIP、Core、Production 和 WAV 的 SHA-256 以及输出路由均一致。Python 核实了 JavaScript 的四条保存回执，并确认冲突时没有回执。下一步是在含原生录音区段的 Production 中保留源帧，验证秒位置如何变化。真实 DAW 测试与正式发布暂缓。 [在两种宿主中复现检查](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="ostfpのテンポ取り込みを条件付き保存とundoに接続"></a>
## 将 OSTFP 速度导入接入条件保存与撤销

从 develop 的 cd2e5733 起，Python 参考宿主复现了竞争保存：另一连接修改 Manifest 标题，包内 Core 保持不变。宿主拒绝基于旧 ZIP 的候选，重载后保存速度和记谱符号并保留新标题。撤销和重做逐字节恢复两个 ZIP。重开后也核对了 WAV、素材绑定、路由和引用哈希。下一步是在 JavaScript 参考宿主中执行同样的验证。真实 DAW 测试与正式发布暂缓。 [保存与恢复示意图](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="musicxmlの冒頭テンポをostfp候補に反映"></a>
## 将 MusicXML 初始速度写入 OSTFP 候选

从 develop 的 09921092 起，参考示例预览 OSTFP、包内 Core、MusicXML 的标识及待变更成员，核对后生成候选。它更新静态路由 Production 与 Manifest 的引用，保留 WAV 和素材绑定，并报告超出范围的自动化、Core 修订信息和 Manifest 元数据。7 项测试、6.0 模式验证、JavaScript 重新打开与 WAV 解析均通过。保存到已有 OSTFP、撤销与正式发布暂缓。 [OSTFP 候选生成示意图](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

<a id="単体coreのテンポ保存をjavascriptとpythonで照合"></a>
## 比较 JavaScript 与 Python 的独立 Core 速度保存

从 develop 的 4a3e6f24 起，JavaScript 参考宿主保存了 Python 生成的候选。各自在独立 SQLite 数据库中验证冲突、重载、保存、撤销和重做，修订和 Core 的 SHA-256 均一致。Python 验证了 JavaScript 的四条回执，并确认拒绝保存时没有回执。下一步检查对 OSTFP Manifest 及附属文档的影响。真实 DAW 和 OSTFP 保存尚未验证，正式发布暂缓。 [在两种宿主中复现检查](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxmlのテンポ取り込みを条件付き保存とundoに接続"></a>
## 将 MusicXML 速度导入接入条件保存与撤销

从 develop 的 58ecd776 起，Python 参考宿主使用两个 SQLite 连接验证保存前插入曲名变更的情况。宿主拒绝过期候选，且没有写入回执。重载并重建候选后，可同时保存初始速度和记谱符号，保留已保存的曲名及后续速度事件。撤销和重做逐字节恢复各自的乐曲数据，重新连接也确认了最终结果。下一步是在 JavaScript 宿主中比对保存和撤销。OSTFP 支持和正式发布暂缓。 [保存冲突示意图及执行步骤](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxml冒頭テンポのcore候補を生成"></a>
## 为 MusicXML 初始速度生成 Core 候选

从 develop 的 15af8b9c 起，候选生成会核对预览中的两个 SHA-256，并在 Core 添加缺失的初始速度和记谱符号。7 项测试验证了无关 JSON 和小数的保留、无需变更时与原字节完全一致，以及输入变化或冲突时拒绝操作。CLI 候选通过 6.0 模式验证，并在两种 SDK 中成功重开。写回原文件、撤销和 OSTFP 尚未实现。下一步是接入参考宿主的条件保存。正式发布暂缓。 [生成并重新打开候选](../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

<a id="musicxml冒頭テンポの適用プレビューを追加"></a>
## 预览应用 MusicXML 初始速度

从 develop 的 fa86f58d 起，Python 参考示例读取 MusicXML 和现有 Core，判断初始速度及指定 Notation 小节的符号应新增、复用还是报告冲突。结果记录源文件 SHA-256 和采用依据。10 项测试通过，涵盖小数差异、等值数字写法、ID 冲突及与事件绑定的已有符号。下一步是核对原始字节，并生成保留无关 JSON 的 Core 候选。文件写入、公开 SDK API 及正式发布暂缓。 [导入预览](../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

<a id="musicxmlの冒頭テンポの保存先をcoreサンプルで確認"></a>
## 用 Core 示例确认 MusicXML 初始速度的保存位置

从 develop 的 f50aae5d 起，示例将 108.125 BPM 的播放速度放在 Core 的 tick 0，并将附点四分音符＝90 放在 Notation 小节开头。精确分数与 MusicXML 读数一致，示例通过 6.0 模式验证以及 Python、JavaScript 的音符读取。已有项目的冲突判断和写入尚未实现。下一步是依据已有速度和小节 ID 验证候选。正式发布暂缓。 [Core 保存示例与验证方法](../examples/sdk/musicxml-playback/README.md#tempo-placement)

<a id="musicxmlの冒頭テンポを読み取る参照ツールを追加"></a>
## 添加 MusicXML 初始速度参考读取器

从 develop 的 7b133ad3 起，参考工具读取 MusicXML 4.0 的起始指示，通过 JSON 返回源位置、记谱显示值、四分音符等价值、显式播放速度和选用来源。4 项测试覆盖了 23 个诊断用例，另通过了与 3 个已有示例的比对及 Core 的 4 次 Visit。下一步是在写入前核对与现有 Core 和 Notation 的映射。公开 SDK API、Core 写入、播放与正式发布暂缓。 [参考读取器和诊断](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

<a id="musicxmlの表示テンポと明示再生テンポを別々に照合"></a>
## 分别核对 MusicXML 的记谱速度和显式播放速度

从 develop 的 dacbf78c 起，测试比较了播放速度为 135 BPM、108 BPM 和未显式指定的三种情况。保留附点四分音符＝90 的标记，确认首个 2/4 小节在显式 108 BPM 下为 10/9 秒，在采用标记推导的 135 BPM 时为 8/9 秒。三种情况均通过官方 4.0 XSD 和专用检查器。下一步是定义有限范围速度导入的输入与诊断。转换器、音频输出尚未验证，正式发布暂缓。 [预期时长与验证代码](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの記譜と再生を照合するサンプルを追加"></a>
## 添加核对 MusicXML 记谱与播放的示例

从 develop 的 9a44e76f 起，MusicXML 示例包含仅作用于长笛的渐强、附点四分音符＝90、显式播放速度 135 BPM 及第一、第二结尾。示例通过官方 4.0 XSD 和检查器。Python SDK 读取按预期值准备的 Core，确认小节 1→2→1→3 的音符起止位置。下一步是添加显式速度与标记的四分音符等价值不同的示例。转换器、真实应用播放尚未验证，正式发布暂缓。 [图解与复现步骤](../examples/sdk/musicxml-playback/README.md)

<a id="全トラックの一括解除を実daw向けの採取検証に追加"></a>
## 在真实 DAW 采集验证中加入全轨解冻

从 develop 的 db56f2e8 起，`--all-track-unfreeze` 可核对含 MIDI 和音频的 13 个 OSTFP 阶段、59 个 WAV 及修订记录。检查器核对保存冲突后的两条轨道冻结状态与推子值、解冻后的两路信号和保留的 WAV，以及撤销和重做后的 ZIP。29 项模拟测试通过，能检测仅解冻一条轨道、恢复 ZIP 被修改、拒绝时修订错误推进及 MIDI 信号错误。真实 DAW 采集仍需兼容适配器。正式发布暂缓。 [采集全轨解冻结果](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="一括解除の保存とundoを参照ホストで検証"></a>
## 在参考宿主中验证全轨解冻、保存和撤销

从 develop 的 877a8616 起，参考示例在同一修订中解冻 MIDI 和音频。发生保存冲突后，已保存的 ZIP 保留两条冻结记录与另一编辑方先保存的推子值。重载后，宿主拒绝基于旧 ZIP 的请求，针对当前 ZIP 一次保存全轨解冻。公开格式读取器解析了两个 WAV，撤销和重做精确恢复了前后两个 ZIP。两种参考宿主的 16 个保存阶段一致。真实 DAW 播放尚未验证，正式发布暂缓。 [全轨解冻、保存和撤销示意图](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="全トラックのフリーズを一括解除するsdk-apiを追加"></a>
## 添加一次解冻所有轨道的 SDK API

从 develop 的 a271b9fe 起，`stageDraftTrackUnfreezeAll` 和 `stage_draft_track_unfreeze_all` 检查所有冻结轨道能否恢复原输入，并生成移除冻结记录的 OSTFP 保存候选。WAV 与混音器设置保留；输入缺失时不生成候选。两种 SDK 的 9 个用例通过，涵盖 MIDI 与音频一并解冻、逐轨比较、输入 ZIP 冲突及更新 DSP 引用。下一步是接入参考宿主的条件保存与撤销。真实 DAW 验证和正式发布暂缓。 [全轨解冻图解与示例](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

<a id="再レンダーを実daw向けの採取検証に追加"></a>
## 在真实 DAW 采集验证中加入替换渲染

从 develop 的 69c1f849 起，`--rerender` 可验证 12 个 OSTFP 阶段、48 个 WAV 和修订记录。它核对先保存的推子值、拒绝过时输入、两个 WAV 的绑定和选择 ID，以及撤销和重做后的 ZIP。原有采集格式仍受支持。24 项模拟测试通过，覆盖 MIDI 与音频的正常情况，并能检测输入哈希、主输出信号、选择 ID 和恢复 ZIP 错误。真实 DAW 采集仍需兼容适配器。正式发布暂缓。 [采集替换渲染](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

<a id="再レンダーの条件付き保存とundoを参照ホストで検証"></a>
## 验证替换渲染的条件保存与撤销

从 develop 的 726a4103 起，生成替换候选后，由另一连接先保存推子值。冲突保存不写回执，重载后宿主仍拒绝基于旧 ZIP 的提案。基于当前 ZIP 的替换一次修订即可保存，重开时确认了新 WAV 和竞争中胜出的推子值。旧 WAV 仍可访问，撤销和重做精确恢复各自的 ZIP。Node.js 和 Python 的 12 个保存阶段一致。真实 DAW 尚未验证，下一步是将相同观测纳入独立 DAW 的采集流程。正式发布暂缓。 [保存和重开示意图](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="再レンダーでフリーズ音声を差し替えるapiを追加"></a>
## 添加重新渲染并替换冻结音频的 SDK API

从 develop 的 cf2dfaa3 起，TypeScript/JavaScript 的 `stageDraftTrackRerender` 与 Python 的 `stage_draft_track_rerender` 以冻结 ZIP 为基准，添加新 WAV 及其 Manifest 引用，仅在数组原位置更新目标冻结记录。旧 WAV、其他冻结记录和混音编辑均保留。两种 SDK 均通过 10 个替换用例和 74 个既有冻结用例。下一步是在参考宿主中核对条件保存、重载和撤销。真实 DAW 测试仍需兼容适配器。正式发布暂缓。 [图解与 API 用法](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

<a id="dawアダプターの起動と出力の照合を接続"></a>
## 在同一次执行中启动 DAW 适配器并验证输出

从 develop 的 f5d6ee52 起，`--host-adapter` 将采集请求 JSON 和输出位置传给 DAW 适配器，并在同一次运行中验证输出。验证通过后记录适配器、请求和各输出的 SHA-256，也可继续验证已采集的目录。模拟适配器覆盖基础与扩展采集、异常退出、超时、输出缺失和目标目录已有文件。真实 DAW 尚未验证，下一步是接入真实 DAW 适配器。正式发布暂缓。 [适配器命令与 JSON 字段](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

<a id="実daw向けの採取検証にフリーズ中の編集を追加"></a>
## 在 DAW 采集验证中检查冻结期间的编辑

从 develop 的 2838ec3b 起，`--device-edit` 使用 11 个 OSTFP 阶段、44 个 WAV 和修订历史，确认拒绝后保存状态保持原样、解冻与编辑一次保存，以及撤销和重做恢复 ZIP 与信号。原有六阶段检查仍然可用。12 项模拟测试通过，涵盖 MIDI、音频，以及错误修订、信号或恢复 ZIP 的检测。真实 DAW 和插件尚未验证。下一步通过兼容适配器采集真实数据。正式发布暂缓。 [扩展采集与验证流程](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

<a id="フリーズ中の編集と解除を伴う編集の保存を照合"></a>
## 核对冻结中编辑与解冻后编辑的保存

从 develop 的 9dc1f9f5 起，Node.js 与 Python 参考宿主比较了冻结时修改推子和修改原设备控制的行为。推子更改保留冻结 WAV，仅更改原设备控制则被拒绝。解冻与编辑可通过条件保存提交为一个修订。编辑失败时保留已保存 ZIP 和通知状态。一次撤销或重做精确恢复各自 ZIP。两种语言的九个阶段和两次拒绝一致。真实 DAW 尚未验证，下一步将相同操作加入独立采集步骤。正式发布暂缓。 [编辑与保存示意图](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="途中で有効になるデバイスのフリーズ依存関係を検査"></a>
## 检查中途启用的设备冻结依赖

从 develop 的 b14149a0 起，冻结候选会在同一 tick 应用启用和旁路的阶跃自动化，再检查实际启用区间所需的 DSP 素材和原生状态。冻结不含结束 tick，解冻检查完整的实时播放时间线。两种 SDK 各通过 74 个用例，其中新增 9 个，参考宿主、信号路径及 7 项模拟采集也通过。DSP 执行和真实 DAW 尚未验证，下一步比较冻结时编辑原设备控制及推子后的保存行为。正式发布暂缓。 [保存候选的依赖关系](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="portable-dspの依存素材を検査してフリーズ解除を保存"></a>
## 保存冻结与解冻候选时核对 Portable DSP 依赖素材

从 develop 的 5b45bed4 起，保存候选会验证启用的 Portable DSP 图、通道分配及系数等素材引用。它同时更新 Production 的 SHA-256 引用和 Manifest 哈希，保留图定义与系数文件。两种 SDK 各通过 65 个用例，参考宿主、信号路径与 7 项模拟采集也通过。DSP 执行和真实 DAW 往返尚未验证，下一步检查因启用或旁路自动化而中途使用的素材。正式发布暂缓。 [依赖素材与保存示意图](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="元のpcm-wavと素材の宣言値を照合"></a>
## 比较原始 PCM WAV 与素材声明

从 develop 的 8ffbcba8 起，若 SDK 支持的整数 PCM WAV 的实际帧数、声道数或采样率与 Production 声明不同，就拒绝生成冻结或解冻候选。新增 3 项后，两种 SDK 各通过 58 项用例，参考宿主、信号路径及 7 项模拟采集也通过。下一步检查选择 Portable DSP 的设备在播放路径上使用的已保存素材。真实 DAW 测试需兼容适配器。正式发布暂缓。 [源素材检查条件](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="フリーズと解除の保存前に元の音声範囲を検査"></a>
## 保存冻结或解冻前检查原音频范围

从 develop 的 1e9416ad 起，TypeScript/JavaScript 与 Python 拒绝超出素材声明帧数的区段，以及淡入淡出总长度超过区段长度的设置。已有的包检查也会拒绝失效的 Core 轨道引用。冻结 16 项、解冻 10 项、声明和冻结 WAV 29 项，以及参考宿主和 7 项模拟采集检查均通过。源音频解码和真实 DAW 尚未验证。下一步用 `examples/sdk/track-freeze/check-stage.py` 核对整数 PCM WAVE 与素材声明值。正式发布暂缓。 [候选生成图解与限制](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="オーディオトラックのフリーズで元のwavと配置を照合"></a>
## 冻结音频轨道时核对源 WAV 和放置位置

从 develop 的 fcc5fb8c 起，真实 DAW 采集检查器支持单个音频区段。它通过 Manifest 解析源 WAV，分别计入素材起始帧和开始 tick，构造 22,500 帧并与采集信号及冻结 WAV 比对。模拟数据将素材帧 1500 开始的音频放在时间线帧 3750，并确认前后均为静音。检查可发现错误的源偏移或解冻时的区段变化。真实 DAW 的 MIDI 与音频采集仍需兼容适配器。正式发布暂缓。 [设置与复现步骤](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="実dawのmidiフリーズ計測を照合する手順を追加"></a>
## 添加真实 DAW 的 MIDI 冻结采集验证步骤

从 develop 的 4f6583f1 起，工具比较外部宿主提供的 6 个 OSTFP 阶段和 24 个 WAV，核对原始乐曲与素材、冻结 WAV、推子前后发送及主输出信号。拒绝基于旧修订的解冻后，以及以当前修订解冻并撤销后，ZIP 必须与已保存推子变更的 ZIP 完全一致。4 个模拟采集验证了正常结果，并能检测 ZIP 被改动、发送取样点对调和重复播放。真实 DAW 与插件验证仍需兼容采集适配器。正式发布暂缓。 [采集与核对步骤](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="midiフリーズと2種類のセンドの信号を検証"></a>
## 验证 MIDI 冻结与两种发送信号

从 develop 的 06b16bc6 起，TypeScript/JavaScript 与 Python 的播放路径检查会返回已保存的推子前和推子后发送。Python 参考宿主将测试乐器与插入效果产生的 360,000 帧 PCM 与冻结 WAV 比对。冻结时跳过两个处理器。推子减半后，推子前发送仍为 1920，推子后从 1920 降为 960。解冻恢复两个处理器并保留推子值。JavaScript 核对了各阶段的发送设置。重新验证了已有的 50 项冻结用例、SQLite 宿主的 6 个阶段及 Python 的 55 项字节处理测试。真实 DAW 的信号和插件处理尚未验证。下一步用兼容适配器采集真实宿主的音频、保存和撤销。正式发布暂缓。 [信号路径与复现步骤](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

<a id="参照ホストでフリーズの条件付き保存undoと音声選択を検証"></a>
## 在参考宿主验证冻结的条件保存、撤销与音频选取

从 develop 的 55f769fb 起，新增 `examples/sdk/track-freeze/check-host.py` 和 Node.js 参考宿主。独立 SQLite 连接验证保存结果和操作记录，两种 SDK 的 6 个保存检查点一致。存在竞争时，解冻保存保留现有 ZIP；重开后解冻保留先保存的增益。撤销逐字节恢复前一个 ZIP。单音频区段示例只在冻结时读取推子前的渲染 PCM 样本。已有 50 项用例也通过。真实 DAW 音频输出、插件处理和 MIDI 播放尚未验证。下一步检查含乐器、插入效果和发送的路径。正式发布暂缓。 [参考宿主运行示例](../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

<a id="フリーズ解除候補でミキサー設定と元の素材を保持"></a>
## 在解冻候选中保留混音设置和原素材

从 develop 的 1a3b2a8b 起，TypeScript/JavaScript 与 Python 可生成仅解冻目标通道的 OSTFP 草案候选。两种 SDK 的候选逐字节一致，保留后续修改的增益、声像和发送、其他通道的冻结记录、现有 WAV 及 Manifest 引用。若通道已恢复实时处理，则原样返回输入 ZIP；若原音频无法解析或检查后 ZIP 发生变化，则拒绝。在移除最后一条冻结记录后，也确认可用常规 OSTFP 读取器打开。8 项解冻和 42 项既有冻结用例通过。下一步接入参考宿主的条件保存与撤销，并验证冻结和解冻后的信号路径。正式发布暂缓。 [解冻候选示例](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

<a id="フリーズ音声を含む草案ostfpの保存候補を作成"></a>
## 生成含冻结音频的 OSTFP 草案候选

从 develop 的 38e55655 起，TypeScript/JavaScript 与 Python 将宿主提供的 PCM WAVE 和冻结记录写入保存候选 ZIP。操作核对渲染源 ZIP 的 SHA-256，保留乐曲数据、现有 WAV 和混音设置。两种 SDK 的 MIDI 与音频候选均逐字节一致。13 项候选生成、11 项含音频检查和 18 项声明检查通过。条件保存和播放由宿主处理。下一步使用 `examples/sdk/track-freeze/check-stage.py` 验证仅解冻目标通道且保留渲染与其他记录的候选。正式发布暂缓。 [候选生成图解与示例](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="草案ostfpのフリーズ音声とフレーム数を照合"></a>
## 核对 OSTFP 草案的冻结音频与帧数

从 develop 的 8c571e2b 起，TypeScript/JavaScript 与 Python 增加了 OSTFP 草案冻结检查 API。通过 Manifest 的显式绑定解析嵌入的 WAV，并校验 PCM 声道数、采样率和实测帧数。所需帧数根据保存的小数 BPM 和后续速度变化精确向上取整。两种 SDK 各通过 18 项声明用例与 11 项音频用例。既有公开读取器仍拒绝草案。TypeScript 构建、两种 SDK 的区间时长测试和 API 索引检查通过。播放及冻结、解冻的应用仍待实现。下一步借助 `examples/sdk/track-freeze/check-bound.py` 验证一并保存 WAV、Manifest 绑定和冻结记录。正式发布暂缓。 [检查图解与示例](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="保存済みトラックフリーズの宣言を両sdkで検査"></a>
## 在两种 SDK 中检查已保存的轨道冻结声明

从 develop 的 4b6910a3 起，TypeScript/JavaScript 新增 `inspectDraftTrackFreezes`，Python 新增 `inspect_draft_track_freezes`。API 从保存的 Production 记录读取通道和素材 ID 及结束 tick，报告过期的乐曲数据、缺失或重复的声明及声道数不符，并保留原始 Production JSON。TypeScript 构建和 18 个共享用例均通过，运行示例还核对了已有 OSTFP 的乐曲数据 SHA-256。通过 Manifest 解析实际素材、校验 PCM 和帧数以及写入冻结或解冻尚待实现。下一步接入已有 Manifest 解析和 PCM、速度检查。正式发布暂缓。 [运行检查示例](../examples/sdk/track-freeze/README.md)

<a id="音声付きostfpの同一性比較を小さな区間に分割"></a>
## 分块比较含音频的 OSTFP 档案

从 develop 的 59c7aa0b 起，TypeScript 外部会话在编辑或重载时以最多 64 KiB 的分块比较 OSTFP 字节。分别读取的相同数据不会触发重载通知。仅末尾相差一个字节的编辑可以提交，撤销可恢复原字节。TypeScript 构建、专项回归、Windows VST3 的含音频 OSTFP 与独立 Core 参考测试均通过。公开 API 和格式规则维持原样。正式发布暂缓，第三方 DAW 同步测试等待兼容适配器。 [运行重载示例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="第三者dawの同期記録を照合するチェッカーを追加"></a>
## 添加第三方 DAW 同步记录检查器

从 develop 的 21fde66a 起，`examples/sdk/tools-editing/check_project_sync.py` 核对九个阶段，包括打开两个 Tool、变更授权、丢弃旧通知和响应、保存、撤销/重做及重载，并检查保存和重载时的 OSTFP。4 项测试通过，包含独立进程运行模拟适配器。检查器拒绝越权信息、通过已失效订阅重新读取、保存期间的多余通知、音频修改及 Production Session 引用不一致。第三方 DAW 验证仍需兼容适配器，计划使用 `check_project_sync.py --vst3 … --host-adapter … --host-build … --evidence …`。正式发布暂缓。 [外部 DAW 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="redo後のvst3提案を両sdkで検証"></a>
## 在两种 SDK 中验证重做后的 VST3 提案

从 develop 的 0ce7661a 起，Windows VST3 参考插件在重做后提出将力度从 75 改为 65。Node 和 Python 在仅允许读取音高的授权下于编辑前拒绝，并在音符编辑授权下仅应用并保存一次相同提案。两个 Tool 各获取一次修订 5，仅音高视图只收到保持原样的音高。两种 SDK 保存的 OSTFP 一致，并保留原始 WAV 和既有回执。Windows 含音频 OSTFP、独立 Core 参考测试及 API 索引检查均通过。

两种参考宿主也均通过了已有编辑配置的 40 项 JSON 用例及 30 项 Windows VST3 用例。参考同步检查至此完成。尚需在第三方 DAW 中通过实际通知、保存与撤销/重做路径完成一组互操作测试，当时缺少适配器。流程使用 `examples/sdk/tools-editing/check.py --vst3 … --host-adapter … --host-build … --evidence …`，并在 DAW 侧记录两个订阅的通知与读取。正式发布暂缓。 [在外部 DAW 中验证](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="再接続後のredo保存と古い保存改訂の拒否を検証"></a>
## 验证重连后保存重做，并拒绝旧保存修订

从 develop 的 73958a21 起，Node 和 Python 在撤销重连后做出的曲名编辑后保存了重做。编辑曲名后的 OSTFP 被逐字节恢复，两个 VST3 Tool 各获取一次修订 4，保存未触发额外读取。曲名编辑和重做的回执可分别核对。即便内容相同，基于旧保存修订的写入也被拒绝。Windows 含音频 OSTFP 和独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 的重做后路径加入新的 VST3 力度提案并检查授权。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の曲名編集をundoし保存内容を照合"></a>
## 撤销重连后的曲名编辑并核对保存内容

从 develop 的 20e16d95 起，Node 和 Python 撤销并保存了重连后的曲名编辑。先前保存力度时的 OSTFP 连同 WAV 被逐字节恢复。力度编辑、曲名编辑和撤销的回执分别得到核对。音符视图和仅音高视图的 VST3 Tool 各获取一次修订 3，保存时未再次读取。Windows 含音频 OSTFP 和独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步使用 `examples/sdk/tools-editing/project-sync-saved.mjs` 保存重做，验证跟踪修订 4 并拒绝基于旧修订的写入。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の初回編集を両vst3インスタンスに反映"></a>
## 将重连后的首次编辑同步到两个 VST3 实例

从 develop 的 f0a862d4 起，独立进程重新打开 OSTFP，以新授权编辑并保存曲名。音符视图和仅音高视图的 VST3 Tool 各获取一次修订 2，重复通知未触发额外读取。音符视图保留力度 75，仅音高视图收到原音高。Node 和 Python 保存结果一致，保留了 WAV 和力度编辑回执。Windows 含音频 OSTFP 与独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 撤销曲名编辑，恢复力度保存时的 OSTFP，并验证独立回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3再接続時に音程側が先に表示できることを確認"></a>
## 验证 VST3 重连时仅音高 Tool 可先读取

从 develop 的 e57d7bd3 起，两次复现了重连音符视图暂时无法读取修订 1 的情况。仅音高 Tool 先读取一次，音符 Tool 等待。音符响应就绪后，无需额外通知，音符 Tool 即读取一次保存的力度。Windows 含音频 OSTFP 和独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 在重载后编辑，确认各 VST3 订阅推进到修订 2。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後のノートと音程をwindows-vst3で照合"></a>
## 在 Windows VST3 中核对重载后的音符与音高

从 develop 的 2222fbfd 起，使用 Node 和 Python 保存并重载后获得的视图，重新连接音符和仅音高的 VST3 实例。两者各获取一次修订 1，并在读取前后拒绝旧连接的修订 10 通知。音符视图包含力度 75，受限视图仅获得相同音高。Windows 含音频 OSTFP 与独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步通过 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 延迟首次音符响应，观察对仅音高读取的影响。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存したベロシティを別プロセスで再読込"></a>
## 在独立进程中重载已保存的力度

从 develop 的 b769c7b6 起，Node 和 Python 分别在独立进程中重开另一方保存的 OSTFP。曲名、仅音高和音符订阅从修订 1 开始，拒绝前一进程的通知和读取 ID。音符视图返回力度 75，受限视图仅返回相同音高。OSTFP 与 WAV 的标识以及重做和力度编辑的回执也完成核对。Windows 含音频 OSTFP 与独立 Core 参考测试通过。重开后立即连接 Windows VST3 及第三方 DAW 尚未验证。下一步用 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 复现新的 VST3 订阅。正式发布暂缓。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="音程のみの権限からのベロシティ編集を拒否"></a>
## 拒绝仅音高授权下的力度编辑

从 develop 的 243fcd60 起，先从仅音高订阅提交同一力度变更。Node 与 Python 宿主在执行编辑前拒绝，保留修订 9 和保存的 OSTFP，未产生新回执或 Windows VST3 额外读取。使用音符编辑授权重新提交相同提案 ID 与内容时仅应用并保存一次。Windows 含音频 OSTFP 和独立 Core 的参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步通过 `examples/sdk/tools-editing/project-sync-saved.mjs` 让独立进程重开最终 OSTFP 并核对各授权视图及回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のベロシティ編集と音程のみの購読を照合"></a>
## 恢复冲突后核对力度编辑与仅音高订阅

从 develop 的 2e8fac95 起，含音频 OSTFP 的参考试验在 Node 与 Python 中保存重做后追加独立的音符编辑授权，将选定音符的力度从 90 改为 75。仅订阅音高的 Windows VST3 Tool 只读取一次，并只收到未变化的音高。两种 SDK 保存的 OSTFP 字节一致，保留 WAV 和文档引用。回执可依据先前重做的存储修订核对。Windows 含音频 OSTFP 与独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步用 `examples/sdk/tools-editing/project-sync-reopen.mjs` 与 `project_sync_reload.py` 验证同一编辑在仅音高订阅下被拒绝，在编辑授权下可应用。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のredoを保存し保存記録を個別に照合"></a>
## 冲突恢复后保存重做并逐一核对回执

从 develop 的 e490dbb0 起，重做恢复了冲突恢复后的曲名编辑并保存项目修订 9。Node 与 Python 的 OSTFP 连同 WAV 逐字节一致。另一个进程的中途保存，以及曲名编辑、撤销和重做的回执均分别核对。即使字节匹配当前 OSTFP，基于较旧编辑修订的写入也被拒绝。Windows 上两个 VST3 Tool 在重做时各读取一次，保存不额外读取。含音频 OSTFP 和独立 Core 测试通过。第三方 DAW 尚未验证，正式发布暂缓。下一步以另一个音符编辑授权修改力度，确认仅音高视图看不到力度，同时保存的 OSTFP 保留编辑和音频。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧した後のundoを保存"></a>
## 从重试冲突恢复后保存撤销

从 develop 的 dce97f98 起，Node 和 Python 均撤销了冲突恢复后的曲名编辑并保存修订 8。另一进程先前保存的 OSTFP 连同 WAV 逐字节恢复。即使 OSTFP 标识相同，原保存与撤销保存也可按各自存储修订和操作 ID 独立核对。文件内容相同的较旧存储修订仍被拒绝写入。Windows 上两个 VST3 Tool 在撤销时各读取一次，保存时不额外读取。含音频 OSTFP、独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步保存重做并核对恢复曲名后的 OSTFP 和回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧し新しい保存改訂で編集を継続"></a>
## 重试冲突后重新加载并基于新保存修订继续编辑

从 develop 的 e703e783 起，重试被拒后，宿主显式放弃编辑中的变更，将另一进程保存的 OSTFP 重载为项目修订 6。Node 与 Python 将新的曲名编辑推进到修订 7，并基于恢复的保存修订提交。两次保存的回执分别核对，被拒绝的操作没有回执。Windows 上两个 VST3 Tool 在重载和编辑时各读取一次，保存时没有额外读取。含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步撤销恢复后做出的编辑，精确恢复另一进程的 OSTFP，并核验独立的恢复回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存失敗と再試行の間に別プロセスの保存が入る場合を検証"></a>
## 验证保存失败与重试之间的竞争保存

从 develop 的 ef9d00bf 起，试验故意使回执写入失败，在重试前由另一个进程保存不同的 OSTFP。Node 和 Python 拒绝使用相同操作 ID 的过时重试，并保留编辑中的曲名和音高视图，以及竞争中胜出的 OSTFP 和回执。被拒操作没有回执。通过 Windows VST3 重放记录，确认拒绝后未额外读取。含音频 OSTFP 与独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步显式重载先保存的版本，并从其存储修订继续编辑。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後の保存記録の書き込み失敗と再試行を検証"></a>
## 验证冲突恢复后的回执写入失败与重试

从 develop 的 ff243d08 起，重载后的第一次保存被故意设为回执写入失败。Node 和 Python 保留了修订 5 的编辑中曲名和音高视图、修订 4 的保存状态，以及先保存的 OSTFP 和回执。移除故障后，使用相同操作 ID，基于重载取得的存储修订成功保存一次。失败与重试成功均未触发 Windows VST3 额外读取。重新构建了 C++ 探针，含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步验证若另一个进程在故障与重试之间保存，过时重试将被拒绝。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合から復旧したあとに新しい編集を保存"></a>
## 保存冲突恢复后做出的新编辑

从 develop 的 27acdc07 起，重载竞争中先保存的 OSTFP 后，参考宿主通过已有曲名订阅编辑并保存修订 5。Node 和 Python 以重载获得的保存修订为条件写入相同的 OSTFP，保留精确的 WAV 字节和仅音高视图。原保存和恢复后的保存都有独立回执，被拒操作没有回执。Windows VST3 Tool 在编辑后各读取一次，保存时没有额外读取。含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步使重载后的首次回执写入失败，确认在保留编辑的情况下可重试同一操作。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後の保存競合と明示的な復旧を検証"></a>
## 验证重新打开后的保存冲突与显式恢复

从 develop 的 30047d62 起，重新打开的宿主编辑新曲名时，另一进程先保存了不同的 OSTFP。Node 和 Python 拒绝基于旧存储修订的保存和普通重载，保留编辑中的曲名、仅音高订阅，以及竞争中先保存的 OSTFP 和回执。显式放弃变更并重新加载后，显示已保存的曲名，同时清除旧撤销历史。Windows VST3 在本地编辑和显式重载时各读取一次，冲突没有触发额外读取。重建 C++ 探针后，含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步验证新曲名编辑能以取得的保存修订为下一次保存的条件。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストで旧購読からの編集を拒否し新しい購読で保存"></a>
## 拒绝旧订阅编辑并通过新订阅保存

从 develop 的 3069b05f 起，Node 与 Python 重新打开另一 SDK 保存的 OSTFP，并从旧订阅和新订阅分别提交项目修订 1 下的同一曲名编辑。旧订阅在调用编辑处理前即被拒绝，保存的项目和回执不变。新曲名订阅在修订 2 提交，并以读入的存储修订为条件保存。Windows 上曲名和音高 VST3 Tool 在编辑后各读取一次，拒绝与保存均未触发额外读取。重新构建的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。第三方 DAW 尚未验证，正式发布暂缓。下一步检查重开后与其他进程保存发生冲突时，编辑及读取结果能否保留，以及显式重载行为。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスで開き直したときの曲名音程の購読を検証"></a>
## 验证独立进程重开时的曲名和音高订阅

从 develop 的 a6933068 起，Node 和 Python 独立进程打开另一 SDK 的 WAL 数据库中的 OSTFP，核对完整字节、WAV 和最近两条回执。曲名与仅音高订阅以新 ID 和项目修订 1 开始。被发往旧连接的修订 6 通知及读取 ID 被拒绝。Windows VST3 在读取前后均忽略旧通知，各 Tool 仅从新读取源读取一次。重建 C++ 探针后，含音频 OSTFP 和独立 Core 检查通过。第三方 DAW 尚未验证，正式发布暂缓。下一步借助 `project-sync-reopen.mjs` 与 `project_sync_reload.py` 拒绝旧订阅的编辑，并确认重开的宿主能通过新授权保存新编辑。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再送拒否のあとに新しい曲名編集を保存"></a>
## 拒绝重试后保存新的曲名编辑

从 develop 29926050 开始，Node 和 Python 参考宿主用同一曲名授权提交不同的提案 ID 和新曲名，并保存项目修订版 6。两次保存的回执均可取回，新 OSTFP 与预期字节一致。在 Windows VST3 中，曲名和音高 Tool 各读取修订版 6 一次，仅保存不会触发额外读取。重新编译的 C++ 探针通过独立 Core 和含音频 OSTFP 测试。独立 DAW 验证与正式发布仍待完成。下一步使用 `examples/sdk/tools-editing/project-sync-saved.mjs` 的 WAL 测试，从另一进程打开已保存的 OSTFP，重新建立两项订阅，并验证发往旧连接的通知被忽略。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みの曲名編集を再送しても再適用されないことを検証"></a>
## 验证重试不会再次应用已保存的曲名编辑

从 develop 223965eb 开始，保存修订版 5 后，测试通过有效的曲名授权重试相同提案 ID 与曲名，并指定最新修订号。Node 和 Python 在调用编辑前返回 `SDK.IDEMPOTENCY_CONFLICT`，保留视图、工作修订号、已保存的 OSTFP 和第五份保存回执。Windows VST3 在拒绝后未增加读取次数。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py` 以新提案 ID 保存新曲名，确认两个 Tool 各读取下一修订版一次。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読と読み取り専用購読からの編集拒否を検証"></a>
## 验证已停用和只读订阅无法编辑

从 develop 47a83863 开始，测试通过旧音符订阅和新的仅音高只读订阅发送同一曲名编辑提案 ID 与内容。Node 和 Python 均在调用编辑前拒绝，保留视图、项目修订号、OSTFP 字节及已有回执。使用现有曲名授权时，同一提案只提交一次。Windows VST3 重放验证两次拒绝都未增加读取。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py`，持修订版 5 的有效编辑授权重试已提交的提案 ID。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="取得範囲の切り替え後も別のtoolで編集保存できることを検証"></a>
## 切换读取范围后仍可从另一 Tool 编辑和保存

从 develop 2e3b6b4f 开始，Node 和 Python 参考宿主将音符读取范围缩小到音高，再从现有曲名订阅编辑并保存修订版 5。两个 SDK 的通知和视图一致，独立连接验证了保存的 OSTFP 与第五份保存回执。在 Windows VST3 中，每个 Tool 各读取修订版 5 一次。保存时未额外读取，旧数据源也未收到新的读取请求。重新编译的 C++ 探针通过独立 Core 和含音频 OSTFP 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py` 从已停用的音符订阅和仅音高的只读订阅发送同一编辑，验证修订号、视图和回执保持原样。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="読み取りの保留中にノートの取得範囲を音程だけに切り替え"></a>
## 在音符读取等待期间切换到仅音高范围

从 develop c6452f9d 开始，Node 和 Python 参考宿主将修订版 4 的音符订阅切换为仅音高订阅并记录新视图。旧订阅的读取被拒绝，旧通知不影响新订阅。在 Windows VST3 中，音符读取等待时切换数据源，旧数据源即使追上也未收到额外读取，仅音高的数据源被读取一次。曲名 Tool 保留修订版 4 的视图和读取次数。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-reopen.mjs` 和 `project_sync_reload.py` 保存另一次曲名编辑，并在 VST3 中重放修订版 5 的两个视图。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ノート内容が同じでも古い改訂の応答をvst3で拒否"></a>
## 拒绝音符字节相同但修订号过期的 VST3 响应

从 develop 52ad3582 开始，WAL 重放在音符 Tool 等待修订版 4 时返回了与该版字节相同的修订版 3。Tool 丢弃响应，保持输出并继续等待。正确修订号到达后，无需新通知便读取一次，曲名读取次数也未增加。重新编译的 C++ 探针使用 Node 和 Python 的记录，在 Windows VST3 上通过独立 Core 和含音频 OSTFP 测试。独立 DAW 验证与正式发布仍待完成。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 中使用 `--wal-sync`，在读取等待期间缩小音符数据源范围，并隔离旧数据源的读取与通知。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でノートの取得元だけがredoに遅れる場合を検証"></a>
## 验证 VST3 音符数据源在重做后落后

从 develop 148c2968 开始，`sdk/cpp/tests/tools_project_sync_vst3.cpp` 的 WAL 重放只将音符数据源留在修订版 3。曲名 Tool 首先读取重做后的修订版 4，音符 Tool 尝试两次也未返回视图，继续等待修订版 4。音符数据源追上后，无需新通知便读取一次。重新编译的 C++ 探针用 Node 和 Python 的记录通过 Windows VST3 的含音频 OSTFP 与独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步验证即使过期响应中的音符字节相同，Tool 也继续请求修订版 4。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でundoより先にredoが届く場合を検証"></a>
## 验证 VST3 先收到重做再收到撤销

从 develop 93ca7156 开始，`sdk/cpp/tests/tools_project_sync_vst3.cpp` 的 WAL 重放改变了通知顺序。撤销通知延迟时，曲名和音符 Tool 继续显示编辑后的修订版 2。先收到重做通知时，两者各读取修订版 4 一次。迟到的撤销通知与重复的重做通知未改变视图和读取次数。重新编译的 C++ 探针使用两个 SDK 的记录，通过 Windows VST3 含音频 OSTFP 重放和独立 Core 冒烟测试。独立 DAW 验证与正式发布仍待完成。下一步让音符数据源停在修订版 3，曲名推进到 4，再验证音符追上时只读取一次。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="wal経路のundoredo通知をwindows-vst3で再生"></a>
## 在 Windows VST3 重放 WAL 撤销和重做通知

从 develop f3e77f33 开始，Node 和 Python 参考宿主记录了七个 WAL 阶段中的曲名和音符通知与视图，并分别在两个 Windows VST3 实例中重放。两个 SDK 的记录一致。每个 Tool 在连接、编辑、撤销和重做时各读取一次，仅保存不会触发读取。曲名随操作变化，所选音符保持原状。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 中使用 `--wal-sync`，先送达重做再送达撤销，验证迟到的撤销和重复的重做不会改变读取次数或视图。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードでredoまで保存し4件の保存記録を照合"></a>
## 保存重做并验证四份 WAL 回执

从 develop 9d841e9e 开始，Node 与 Python 用第四个操作 ID 保存重做，其 OSTFP 字节与第二次保存完全相同。曲名和音符订阅推进至修订版 4，四份回执可分别验证，使用第二次保存修订号的写入被拒绝且无回执。Windows 独立 Core 和含音频 OSTFP 测试通过。SDK 的 WAL 订阅已验证，专用 VST3 重放、独立 DAW 和正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 和 `project_sync_reload.py` 记录撤销和重做的视图与通知，再用 Windows VST3 验证每次操作读取一次，仅保存时不读取。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="過去と同じostfpを保存したundoの記録を照合"></a>
## 验证保存了相同 OSTFP 的撤销回执

从 develop aec7676f 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 加入撤销后的保存。Node 与 Python 的独立进程保存曲名编辑，经撤销恢复曲名和音符视图，再用第三个操作 ID 保存字节与初始值相同的 OSTFP。初始保存与撤销回执可用不同保存修订号和操作 ID 区分。过期写入被拒绝且无回执。Windows VST3 独立 Core 与含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py` 保存重做，验证恢复的编辑和四份回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで連続した2回の保存記録を照合"></a>
## 验证 WAL 模式下连续两次保存的回执

从 develop ab9fa558 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 的 `verifyWalSaveSnapshot` 验证读取期间 Node 与 Python 进程各保存两次曲名编辑。原读取连接仍见原 OSTFP，看不到两份新回执。新连接能看到最新归档和两份回执，互换归档标识的查询被拒绝。Windows VST3 含音频 OSTFP 与独立 Core 测试通过。独立 DAW 与正式发布当时仍待完成。下一步保存撤销结果，验证能否用修订号和操作 ID 区分同一归档的两份回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存記録の書き込み失敗と再試行を検証"></a>
## 验证 WAL 模式的保存回执写入失败与重试

从 develop 5272bd9e 开始，WAL 测试用触发器让 Node 和 Python 的回执写入故意失败。旧连接与新连接均保留原修订号和 OSTFP 字节，没有新回执。移除触发器后重试，修订号仅前进一次，归档与回执一起提交。Windows VST3 独立 Core 和含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 和 `verifyWalSaveSnapshot` 保持原读取事务并执行两次保存，再用新连接验证两份回执及最新归档。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存中の読み取りを検証"></a>
## 验证 WAL 模式下保存期间的读取

从 develop e17beee4 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 加入 SQLite WAL 测试。Node 或 Python 保存后，原读取连接仍只看到初始 OSTFP，没有新回执。新连接可见保存归档和相应回执，原连接结束事务后也可见两者。Windows VST3 的含音频 OSTFP 与独立 Core 测试通过。独立 DAW 和正式发布当时仍待完成。下一步用 `verifyWalSaveSnapshot` 使回执写入失败，验证新连接只见原归档，并确认移除故障后重试只提交一次。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="未使用の保存操作idに異なるostfpが届く場合を検証"></a>
## 验证未使用操作 ID 下不同 OSTFP 的竞争保存

从 develop e3dc42ad 开始，Node 与 Python 分别准备不同的有效 OSTFP，并使用相同操作 ID 与保存修订号同时保存。只有一方提交，另一方返回 `SDK.IDEMPOTENCY_CONFLICT`。保存修订号只前进一次，回执仅与已提交字节一致。Windows VST3 的独立 Core 和含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 中加入专用 WAL 数据库，比较读取期间提交保存时的读取结果。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じ保存操作が2つのプロセスから届く場合を検証"></a>
## 验证两个进程提交同一次保存

从 develop 3a668487 开始，参考试验先准备 Node 和 Python 两个写入进程，再提交相同的操作 ID、保存修订号与 OSTFP。两边返回同一保存修订号，且只前进一次。用同一 ID 提交另一有效 OSTFP 时，两个 SDK 都返回 `SDK.IDEMPOTENCY_CONFLICT`，并保留 ZIP 和回执。Windows VST3 的含音频 OSTFP 与独立 Core 测试通过。WAL、独立 DAW 与正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 的 `verifyConcurrentSaveReplay` 测试不同 OSTFP 同时使用未用操作 ID。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存の確定待ちとロールバックを別接続から検証"></a>
## 验证保存等待提交和回滚时的读取

从 develop 91053863 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 增加了 SQLite 读取保持打开时由独立进程保存的试验。写入进程等待提交时，读取连接看到原 OSTFP，没有新回执。提交后可见新归档及同一修订号的回执。锁等待超时并回滚后，原归档和保存修订号保持原样。Windows VST3 含音频 OSTFP 和独立 Core 测试通过。WAL、独立 DAW 与正式发布当时仍待完成。下一步验证两个进程提交同一操作 ID 和字节时只推进一次修订号，并返回同一回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じostfpを別の保存操作が確定した場合を検証"></a>
## 区分另一操作保存了相同 OSTFP 字节

从 develop 176dd212 开始，含音频 OSTFP 的试验比较写入前中断的保存与另一进程保存相同字节的操作。只有后者有回执。使用旧保存修订号重试中断操作时发生冲突，成功方的修订号和 ZIP 保持不变。JavaScript 和 Python 联合测试通过 Windows VST3 的独立 Core 与含音频 OSTFP 验证。独立 DAW 和正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 与 `project_sync_reload.py` 比较提交前、提交后和回滚后的读取视图。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="書き込み前と確定後の中断を保存記録で区別"></a>
## 用保存回执区分写入前与提交后中断

从 develop 30768536 开始，试验在子进程写入 SQLite 前结束它。两个 SDK 使用操作 ID 与预期归档标识查询时都没有回执。保存修订号、OSTFP 字节及订阅通知保持不变。显式重试只提交一次，即使响应丢失，仍可用回执确认成功。Windows VST3 的独立 Core 及使用 Python 的含音频 OSTFP 试验通过。独立 DAW 与正式发布当时仍待完成。下一步验证如何区分中断操作和随后保存相同字节的另一操作。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存応答を失ったときの復旧を検証"></a>
## 验证另一进程保存响应丢失后的恢复

从 develop c924928f 开始，试验让重新打开力度编辑的独立宿主执行条件保存，但收不到响应。只读准备阶段记录了拟保存 OSTFP 的标识。JavaScript 和 Python 写入进程提交归档与回执后退出，没有返回响应。原宿主用保存的归档标识查询回执确认成功，无需重发。它采用已保存版本，并随后保存新曲名，保持力度 90 和 WAV 不变。Windows VST3 和 Python 的含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证写入前退出且不存在回执的情况。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存記録を後続の保存から独立して確認"></a>
## 验证后续保存之后仍可独立查询另一进程的回执

从 develop 34d49807 开始，重开项目的宿主在条件保存曲名时，将对应操作 ID 的回执保存在 SQLite 中。即使原宿主随后保存另一曲名，独立进程仍可使用先前修订号和 OSTFP 标识核对第一次保存结果。将旧操作 ID 与最新 OSTFP 组合的查询被拒绝，最新文件保持不变。JavaScript 与 Python 验证一致，Windows VST3 独立 Core 和含音频 OSTFP 试验通过。独立 DAW 与正式发布当时仍待完成。下一步从回执恢复丢失的保存响应，无需重新发送。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合と復旧をwindows-vst3で再生"></a>
## 在 Windows VST3 重放保存冲突与恢复

从 develop b8c06c91 开始，两个 SDK 的记录新增了跨进程保存冲突与恢复的九个阶段。Windows VST3 在外部保存、拒绝过期保存、拒绝重载和成功保存时没有额外读取。执行本地撤销、显式重载和随后曲名编辑时，每个 Tool 各读取一次。44 个阶段一致，探针重编译和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步记录另一进程的保存，并验证后续保存后仍可核对这次结果。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合後元のホストで新しい保存版を採用"></a>
## 发生保存冲突后由原宿主采用获胜版本

从 develop c4543fa7 开始，原宿主显式丢弃修订版 24 中无法保存的撤销结果，并将另一进程的保存版本采用为修订版 25。两个 SDK 都拒绝普通重载和使用旧修订号的丢弃确认。曲名和音符订阅保持有效，旧撤销和重做历史被清除。原宿主使用取得的 SQLite 保存修订号，将下一次曲名修改保存为修订版 26。独立进程核实曲名、力度 90 和原 WAV，两个 SDK 的所有成员一致。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在 VST3 重放冲突和恢复并核对读取次数。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストから条件付きで曲名を保存"></a>
## 从重新打开的宿主条件保存曲名

从 develop 5ac571d5 开始，另一进程重开已保存的力度编辑，并基于原 SQLite 保存修订号条件保存曲名修订版 2。原宿主保留修订版 24 的本地撤销结果，过期覆盖被拒绝。独立读取进程验证了新曲名、力度 90 和 WAV 标识。JavaScript 与 Python 联合的含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步让原宿主在冲突后显式丢弃本地工作，从获胜版本恢复编辑和保存。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストの最初の編集をwindows-vst3で取得"></a>
## 在 Windows VST3 读取重开宿主的首次编辑

从 develop 23eac50c 开始，重开的 JavaScript 和 Python 宿主在本地编辑曲名并发布修订版 2。Windows VST3 的曲名和选定音符 Tool 从新连接各读取一次修订版 2，拒绝旧修订版 21 的通知。新曲名已显示，力度 90 与 WAV 保持原样，SQLite 中已保存 OSTFP 的字节不变。探针重编译、独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步从重开的宿主条件保存，并核对与原宿主的保存冲突。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="独立ホストへの再接続をwindows-vst3で照合"></a>
## 在 Windows VST3 验证独立宿主重连

从 develop 61c8e320 开始，Windows VST3 分别重放独立 JavaScript 和 Python 宿主重开 OSTFP 后的曲名与音符视图。无论在新读取前后传入旧修订版 21 通知，都被拒绝。每个 Tool 各读取修订版 1 一次，音符保持保存时的力度 90，旧数据源没有额外读取。探针重编译及含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在 VST3 读取重开宿主的首次编辑。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みのベロシティ編集を別のsdkで開き直す"></a>
## 用另一个 SDK 重开保存的力度编辑

从 develop 80e8425f 开始，独立 Python 进程打开 JavaScript 保存的 OSTFP，反向也进行同样验证。两种方向的曲名、选定音符力度 90、ZIP 与 WAV 标识及 SQLite 保存修订号一致。每个新宿主发布项目修订版 1 的订阅，拒绝旧宿主的读取请求与修订版 21 通知。重开未写入存储。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步将独立宿主视图送入 Windows VST3，确认旧通知不会触发读取。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ベロシティ編集済みのostfpを独立ホストで開き直す"></a>
## 在独立宿主中重开已保存的力度编辑

从 develop 49b116c2 开始，独立 Node.js 进程在原宿主仍保持工作会话时打开同一 SQLite 存储。新宿主从修订版 1 订阅曲名和选定音符，并拒绝旧修订版 21 的通知与读取。力度 90、OSTFP 和 WAV 标识以及保存修订号一致。新宿主未继承撤销和重做历史，读取也没有更新存储。Windows VST3 的含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步用不同 SDK 保存和重开。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="履歴の切り替えを選択ノートのvst3ビューで照合"></a>
## 在 VST3 选定音符视图验证历史切换

从 develop d1c5387e 开始，试验记录曲名和选定音符视图的九个阶段，并在 Windows VST3 中分别重放 JavaScript 与 Python 记录。编辑失败、旧重做被拒绝与保存都未额外读取。每次提交修订时，两个 Tool 各读取一次。选定音符在修订版 21 的力度从 100 变为 90，修订版 22 撤销后恢复到 100。宿主的 35 个阶段、探针重编译、Windows VST3 独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步从另一进程打开已保存的力度编辑，验证音频字节及新订阅。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後の新しい編集でredo履歴が切り替わる条件を検証"></a>
## 验证撤销后新编辑何时替换重做分支

从 develop 5f65c3db 开始，在撤销移除音阶后的修订版 18 尝试新的 VST3 力度编辑。视图准备失败后，两个 SDK 仍可重做原音阶。回到同一 OSTFP 并重新获取提案后，提交的力度从 100 变为 90，旧音阶无法再重做。两个 SDK 的保存归档一致，包括 WAV；撤销新编辑可恢复原 ZIP。Windows VST3 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在 Windows VST3 重放选定音符和曲名视图，确认失败或拒绝不会触发额外读取。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoredoの失敗と再試行をwindows-vst3で再生"></a>
## 在 Windows VST3 重放撤销与重做的失败和重试

从 develop a3fcdc70 开始，两个 SDK 的通知与视图记录扩展到 26 个阶段。撤销、重做失败或保存时，Windows VST3 没有额外读取。重试提交为修订版 16、17 和随后撤销的修订版 18 时，每个 Tool 各读取一次自己的范围。修订号、有无通知和 JSON 值一致。探针重编译、独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步撤销后尝试新编辑，确认是否根据提交结果保留重做历史。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoとredoの表示生成が失敗しても再試行できることを確認"></a>
## 视图生成失败后重试撤销与重做

从 develop 872b0912 开始，含音频 OSTFP 试验让撤销与重做中的段落视图生成失败。两个 SDK 拒绝提交并保留曲名、和声及段落视图、工作 OSTFP、已保存 ZIP 和保存修订号，不发送通知。恢复视图后重试，撤销提交为修订版 16、重做为 17，并完整恢复各次保存字节。重做后的再次撤销也成功。Windows VST3 与 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步比对失败及重试时 VST3 的读取次数。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="編集候補を確定するまで既存の表示と保存済みの状態を保つ"></a>
## 编辑候选待提交时保持已确认的视图与保存状态

从 develop 95ee7cbd 开始，在重试的 VST3 提案已经生成候选但尚未提交时，向同一宿主发送另一请求。JavaScript 使用异步处理器，Python 在同步处理器中重入。两边均向现有订阅返回修订版 14，拒绝另一编辑、保存、订阅切换或撤销。已保存 ZIP 和通知保持原样，原始编辑仅提交一次并保存为修订版 15。Windows VST3 独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证视图生成失败后的撤销与重做能否重试。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="表示生成失敗からの再試行をwindows-vst3で再生"></a>
## 在 Windows VST3 重放视图失败后的重试

从 develop 9fc36565 开始，两个 SDK 记录新增视图生成失败、重试并保存、撤销并保存。两个 Windows VST3 实例在失败和保存时没有额外读取，在重试修订版 15 与撤销修订版 16 时各读取一次。曲名、和声与段落记录一致，Windows 探针重编译和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在发布前暂留候选，验证宿主仅返回已发布的视图。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読ビューの生成に失敗した編集を安全に再試行"></a>
## 订阅视图生成失败后安全重试编辑

从 develop bd105766 开始，首次应用修订版 14 的新 VST3 提案时无法生成段落视图。两个 SDK 均拒绝提交，保留三种视图、工作 OSTFP 和已保存 OSTFP，且不发通知。修复视图后用同一 ID 与修订号重试，修订版 15 仅提交一次并保存，后续重试被拒绝。保存撤销后完整恢复外部 ZIP。Windows VST3 的独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步核对失败、重试和撤销期间的 VST3 读取次数。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案は失効したまま"></a>
## 撤销恢复相同文件后旧提案仍失效

从 develop ae7dd9d7 开始，修订版 12 获取但未应用的 VST3 提案在撤销恢复同一 ZIP 至修订版 14 后被尝试批准。两个 SDK 均在调用编辑前拒绝旧提案，保留订阅、存储与通知。通过同一订阅在修订版 14 重新取得的提案字节相同，并可保存为修订版 15。包括 WAV 在内的全部归档成员一致，保存撤销后精确恢复外部 OSTFP。Windows VST3 与 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证新提案视图生成失败后的重试。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="両sdkの同期クライアントでundo後の応答を検証"></a>
## 在两个 SDK 同步客户端验证撤销响应

从 develop 8ac2c393 开始，JavaScript 和 Python 的 ProjectSyncClient 分别订阅曲名、和声与段落，并用撤销修订版 14 更新正在等待的修订版 13。两个客户端均拒绝旧内容、含相同恢复字节的旧响应和来自其他订阅的修订版 14 响应。等待期间不返回可显示的已读取视图，收到正确订阅的修订版 14 后完成读取。Windows VST3 独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证恢复相同内容后也不能恢复旧修订版的待处理提案。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後に届く旧改訂の読み取り応答を拒否"></a>
## 拒绝撤销后的旧修订读取响应

从 develop 9da4bc18 开始，等待撤销修订版 14 的 Windows VST3 Tool 先收到实际修订版 13 的视图，再收到标为修订版 13 的恢复内容。两次均拒绝。曲名、和声或段落 Tool 持续请求修订版 14，仅在正确响应到达时更新。Windows 探针重编译和 JavaScript、Python 联合的含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步直接在两个 ProjectSyncClient 中验证同样的情况。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoの通知が編集より先に届いたときの取得を確認"></a>
## 验证撤销通知先于编辑时的读取

从 develop 6f0fb532 开始，延迟编辑修订版 13 的通知，先发送撤销修订版 14。即使恢复内容与修订版 12 相同，各 VST3 Tool 也只读取修订版 14 一次。读取前后发送修订版 13 通知均无额外读取。两个 SDK 的记录验证曲名与和声订阅持续有效及和声改为段落订阅两种路径。Windows 探针重编译、独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步验证旧视图响应也被拒绝。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読切り替え失敗後の編集とundoをvst3で再生"></a>
## 在 VST3 重放订阅切换失败后的编辑与撤销

从 develop 083354d9 开始，JavaScript 与 Python 的通知记录扩展到 15 个阶段。拒绝未定义范围或保存时，Windows VST3 没有额外读取。原订阅收到编辑修订版 13 和撤销修订版 14 后，各 Tool 在每个修订版读取一次。覆盖了曲名、和声以及切换到段落后的路径。Windows 探针重编译和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步倒序发送编辑与撤销通知，确认新修订版只读取一次。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読の切り替え失敗時に既存の編集権限を維持"></a>
## 订阅切换失败时保留原编辑权限

从 develop 89b78eba 开始，撤销恢复外部 OSTFP 至修订版 12 后，试验切换到未定义视图。两个 SDK 均拒绝切换，继续通过原订阅读取。待处理 VST3 提案只调用原编辑器一次并保存修订版 13。重试被拒绝，撤销保存后精确恢复外部 ZIP。两个 SDK 保存归档的成员一致。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步用 Windows VST3 的读取次数核对编辑及撤销通知。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読のvst3編集提案を適用前に拒否する"></a>
## 预先拒绝旧订阅提交的 VST3 编辑提案

从 develop b245fd6b 开始，恢复含音频 OSTFP 后，从可编辑的和声订阅取得音阶提案，再在同一修订版 10 切换到只读段落订阅。两个 SDK 都拒绝从旧订阅或新只读订阅应用，未调用编辑、保存或通知。从另一可编辑订阅重新获取的同内容提案可以保存。Windows VST3 的 JavaScript、Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步验证切换被拒时原编辑权限和提案仍有效。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkが発行したセクション購読をvst3で再生"></a>
## 在 VST3 重放 SDK 发出的段落订阅

从 develop f54b89b6 开始，JavaScript 和 Python 宿主在修订版 11 将和声订阅切换为段落订阅。宿主拒绝旧订阅读取和通知查询，客户端也拒绝待处理旧响应与通知。两种 SDK 发出的段落视图分别在 Windows VST3 重放，修订版 11 及撤销后的 12 各读取一次。曲名订阅继续有效。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步验证旧订阅的待处理编辑也被拒绝。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="和声の取得待ちで購読を解除する"></a>
## 等待和声读取时解除订阅

从 develop 33a4606b 开始，Windows VST3 试验在和声等待修订版 11 时解除连接。解除的数据源追上后仍拒绝读取。在解除期间及同一修订版 11 重连曲名后，旧通知均被拒绝，原曲名 Tool 的读取次数不变。撤销时两个活动曲名订阅都收到新修订版。Windows 探针重编译和 JavaScript、Python 联合的含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步使用 SDK 宿主实际发出的段落视图验证同样的重连。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)
