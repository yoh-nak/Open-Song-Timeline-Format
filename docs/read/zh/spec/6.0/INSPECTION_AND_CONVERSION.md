<a id="入力検査と変換の境界ostf-60-開発草案"></a>
# 6.0 草案中的检查与转换边界

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/INSPECTION_AND_CONVERSION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/INSPECTION_AND_CONVERSION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/INSPECTION_AND_CONVERSION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](INSPECTION_AND_CONVERSION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/INSPECTION_AND_CONVERSION.md)


<a id="d6-110--60採用"></a>
## D6-110 · 6.0 采用

在采用单个Score和OSTFP在共享SDK输入时,保持原始工作,并根据输入声明选择处理的版本。Core 5.4.0 和 6.0.0 、Manifest 1.4.0 和 2.0.0 的选择不需要创建的原始应用程序或扩展。对于单个版本的测试范围、上限和诊断,也适用于指定并打开该版本时。[共用阅读API](../../sdk/API_REFERENCE.md)

5.4 的 `docs/SDK_CONTRACT.md` 二、四、八、九和 `docs/IMPLEMENTATION_PROFILES.md` 第三条、第七条、第九条区分原与分析值、能力与基础、转换与损失。在 M1 中,您可以从单独显示曲名的客户端到使用相同的 SDK 的 Validator/Converter/DAW 来确定您在哪个阶段获得了结果。

| 处理 | 结果的含义 |
|---|---|
| 入口检查 | 返回已阅读的范围和原件。Core 的曲信息、ZIP 的物理结构等,根据测试对象显示范围。输入上限、结构错误、不响应形式的诊断区分。 |
| Validator | 完成的结构、参考和意义测试范围。包装的验证处理物理 ZIP、Manifest 和实体成员的响应、Digest 和文档间参考。如果未能查找必要的步骤,则保留适当判断。 |
| 原件保存 | 返回原来的完整字符串。哈希和长度相应于原始字符串。 |
| Converter | 输入、输出的形式和版本、转换方向、可表达的项目以及近似、不透明保持、损失。实际转换的输出提供新的工作识别。 |

5.4 的结构、必定意义和转变规则保持。根据这个规则,计划的变化,6.0的格式识别器,原始损失报告的添加,目前为零。在未来的转换中,目标方向的规则将被定义为单独,如果可能适用 5.4 Interchange 或 Lite 的默认报告,则将重复使用。

標準的 `examples/02-expanded-song.ostf` 例如,Core 5.4.0、曲名、PPQ。`original` 保存到独立文件。M1 用两种语言实现此流程及 OSTFP 首个本地文件头检查。检查范围见 SDK API。本段说明 M1 的初始示例。当前覆盖范围见[SDK 功能目录](../../../../../sdk/features/README.zh.md)参见。

[SDK API](../../sdk/API_REFERENCE.md) · [兼容性和转移](COMPATIBILITY_AND_MIGRATION.md)

<a id="musicxml冒頭テンポの読み取り案"></a>
## MusicXML 初始速度提取方案

导入 MusicXML 初始速度前，提取谱面拍单位和附点、四分音符换算值、显式播放值、采用值及其来源。若附点四分音符 = 90 与 `sound tempo="108"` 同属开头指示，保留谱面表示，播放采用 108 BPM。无显式播放值时提议换算后的 135 BPM。发现后续变化、多条指示、按播放遍次限定或不支持的记谱形式时返回诊断。

Python 参考工具验证固定 5.4 MusicXML Mapping §6 对记谱和播放的区分。写入 Core、通用转换和项目内保留原文件是独立步骤。调用方保存原 MusicXML。此验证不修改规范正文或架构。[受支持的输入、诊断和示例](../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

手制 Core 示例在 `timeline.tempoChanges[0]` 的 tick 0 存 108.125 BPM，在 `notation.marks[0].tempo` 存附点四分音符 = 90，Notation 锚点指向目标小节起点。参考预览核对现有 tick 0 及明确指定的小节，区分复用、插入与冲突。暂存先核对两个输入摘要，再重新判定并保留无关 JSON 字节。可复用全部值时返回原 Core 字节。保存到原文件是独立步骤。[暂存和诊断](../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

条件式保存示例中，宿主核对提案时的项目修订及 Core 字节标识，SQLite 比对已保存修订后替换。重新加载后从新 Core 重新暂存。即使撤销恢复相同字节，旧项目修订的提案仍过期。Python 和 JavaScript 参考宿主核对各阶段修订、已保存 SHA-256 和两种速度。[保存竞争、撤销和重做](../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

OSTFP 原型面向内嵌 Core、本地素材及仅含静态路由的 Production Session。将修改后 Core 的 SHA-256 写入 Manifest 和 Production，再更新 Manifest 中 Production 的文档声明。保留素材字节和绑定。速度影响播放时长，存在自动化、录音位置、渲染或会话时需报告待复核依赖。带文档和修订 ID 的 Core 也需另行处理修订发布及配套影响。示例遵循固定 5.4 §26 对乐曲修订与文档重绑定的区分，已采纳格式与架构无变更。[OSTFP 暂存与重绑定](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

条件式保存时，即使内嵌 Core SHA-256 一致，只要提案基准 ZIP 与当前 ZIP 不同就拒绝。双方参考宿主运行 Manifest 标题竞争，核对重新加载后的保存、撤销和重做时 ZIP 完全一致，以及 WAV 绑定、路由和引用哈希。[保存与恢复 OSTFP](../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

固定 5.4 Production Session 的 `native` 示例同时保留起始 tick 和 WAV 选定帧范围。120 BPM 改为 108.125 BPM 时，tick 480 从 1/2 秒移至 96/173 秒。两者仍从帧 2000 开始且源字节不变。较慢速度下帧窗口先于区域结束。导入原型在此情况下要求复核 Production。[录音区域时间轴](../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

检验原生 Visit 帧位置及 Comp 裁切时，SDK 将原 Core 中的十进制 BPM 作为分数积分。在 480 PPQ、120.1 BPM、9,608 Hz 下每 tick 恰好推进十帧。选定窗口耗尽条件遵循继承规范。

应用含录音的速度变更前，比较保留 tick 和源帧范围时的秒位置、到达帧边界及静音区间。原型面向静态路由、可精确解析的 PCM WAVE、无淡变的单个原生区域，并保留后续速度变化。应用前需明确接受秒位置与静音影响。复核是只读操作，以摘要识别开始时的 OSTFP、Core、MusicXML 和 WAV。多个区域、Comp 等时间依赖状态的重绑定另行处理。[应用之前的比较](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

接受记录保留 `reviewSha256` 和四个输入的 SHA-256。验证器用相同输入重算比较结果，核对含秒位置和源帧窗口的完整标识。仅修改 Manifest 或重新序列化 MusicXML 也使旧记录失效。宿主负责用户身份和授权。接受记录用于核验已同意内容，生成并保存 OSTFP 候选是独立步骤。[创建和验证接受记录](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

独立暂存入口核对接受记录，只更新初始播放速度数值标记与所需哈希。保留 WAV、区域 tick 与帧、后续速度及谱面速度。重新打开候选 ZIP，核对新速度计算的秒位置和静音区间与已复核结果一致。无需变更时返回原 ZIP。[根据已复核录音速度生成候选](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)

条件式保存示例中，即使只修改 Manifest，旧接受也失效。从新 ZIP 重建比较，保存重新复核后的候选。撤销恢复对方最后保存的 ZIP 与导入前录音位置；重做恢复导入后的 ZIP 和已复核位置。[接受后条件式保存及恢复](../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

只读示例按通道比较多个原生录音。完全处于受改速度段之后的录音，秒位置可变而时长和源帧保持不变。全录音接受记录核对完整比较及按报告排序的 WAV 摘要。重开候选 OSTFP，验证各区域的通道、源帧范围、WAV 和播放位置与已复核内容一致。[多录音候选暂存](../../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

Python 和 JavaScript 参考宿主从相同原始 ZIP 和候选独立执行保存。JavaScript 根据原生 Visit 帧位置得出录音秒位置和静音区间，与接受记录比较。宿主还核对已保存 ZIP 标识及相互读取的 SQLite 保存回执。

<a id="54-audio-modelの検査範囲"></a>
## 5.4 音频模型的测试范围

固定 5.4.0 的 COMPLETE_MANUAL §9 AUDIO-RENDER-01 要求所有依赖源的 pin。也接受已知和符合Dajest的额外源点。§ 9.1 AUDIO-PLAY-01 的delta 应对在试验中所描述的范围、频道和样品格式的 1 对 1 反应。例如,将一个原始区域分为多个输出区域的配置合并报告为不响应。原始工作存储和转移的处理如往常,计划没有变化。

<a id="performance-visit全区間への拡張案"></a>
### Performance Visit 全域扩展

将测试对象指定为有限的Visit和其半开放间隔,分为区域开始、结束和保存选项变化的Tick。在各部分区域中,应对目标范围和原始和输出的选择。例如,如果输出区从Tick 240中选择,则区域(0,480)的两侧都不会适用相同的合规性。如果无法确定变点,则保留测试,并返回可以测试的范围。5.4 的 AUDIO-PLAY-01 和保存格式保持标准。兩個 SDK 的 6.0 測試,也包含參與區域的 Step 轉換自動化變更點。区间和边界比较次数由呼叫方限制。区域测试选项错误包含Visit 相对的半开放间隔、开始时的Score Tick、Render 和 Edit Plan ID。未解決的計劃的出力可以保留在未選擇的Comp中。在 Visit 上选择的输出区域不符合再生条件。不要改变遗产数据或图表。

区分保存Comp的选择和正常区域的Stepmute。根据 AUDIO-PLAY-01 如果有有效存储Render的参与区域的转换列车,则在有效区域中报告参与者转换自动化。例如,如果输出在Tick 1中被解除并在Tick 2中重新转换,则诊断区为 [1, 2)。未选择的区域将继续进行检查。还保持拒绝对管理対象区域进行自动化的继承规则。
