<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-034.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-034.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-034.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-034.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 3301–3400

<a id="2つのdawで同じostf由来のtuning設定を再検証"></a>
## 在两个 DAW 中复核同一个源自 OSTF 的 Tuning 状态

REAPER 和 Transit 保存并重新打开了从同一 OSTF 乐谱生成的状态。两个宿主各自重开前后的状态字节和 PCM 一致，宿主之间的音频差异也在容差内。REAPER 拒绝格式错误的状态并保留先前的状态和 PCM。验收矩阵包含这两份采集。 [验收步骤](SDK_ADOPTION.md#save-a-score-derived-tuning-schedule)

<a id="ostfのpitch-bendからvst3-tuningを生成しdawで再読込"></a>
## 从 OSTF Pitch Bend 生成 VST3 Tuning 并在 DAW 中重开

从包含速度变化的 OSTF 乐谱生成适配器状态，只将 Tuning 发送给两个重叠音符中的指定音符。Transit 保存工程后由新进程重开，并核对恢复的状态字节、事件位置、音符 ID 和 10000 帧 PCM。 [验收步骤](SDK_ADOPTION.md#save-a-score-derived-tuning-schedule)

<a id="2つのdawでvst3-tuning参照経路を保存再読込"></a>
## 在两个 DAW 中保存并重开 VST3 Tuning 参考路径

Windows x64 上的 REAPER 和 Transit 使用同一参考适配器，只向两个同音高音符中的指定音符发送 Tuning。在新进程中打开各自工程后，每个宿主的 10000 帧 PCM 均保持字节一致。宿主之间的差异也在容差内。DAW 内编辑的 Tuning 保存及重开另行验证。 [验收步骤](SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices)

<a id="vst3参照インストラメントでノートごとの音程変化に対応"></a>
## VST3 参考乐器支持逐音符音高变化

重叠两个相同音高的音符，仅将其中一个升高一个八度、降低一个八度，再恢复初始音高。在 44.1 和 48 kHz 下与两个独立声部的 PCM 对比，覆盖保持原样的音符和释放区间。还验证了宿主发现 Tuning 并拒绝频率达到或超过奈奎斯特频率的操作。 [验收步骤](SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices)

<a id="公開sdk-100でproject-syncの採取と再検証を確認"></a>
## 使用已发布的 SDK 1.0.0 采集及重放 Project Sync

在隔离目录安装了与发布记录哈希相符的 wheel 和 npm 包。Windows 参考宿主使用原生 VST3 采集并复核了 11 个阶段、7 份 OSTFP 和 8 条宿主事务记录。发布 CI 已配置 Windows 采集和 Linux 离线重放。 [验收步骤](SDK_ADOPTION.md#replay-audited-project-sync-captures)

<a id="project-syncの採取記録を受入マトリクスで再検証"></a>
## 在验收矩阵中重新验证 Project Sync 采集

矩阵保留 Tool 提案消息、宿主事务日志和七份 OSTFP，可在另一环境核对编辑、观察、撤销及重新打开。对照测试使用 Windows 参考宿主和 VST3。仍需在独立 DAW 中进行实时采集。 [验收步骤](SDK_ADOPTION.md#replay-audited-project-sync-captures)

<a id="ostf-toolsで範囲を限定したキー変更を検証"></a>
## 通过 OSTF Tools 验证限定区间的原生调号更改

将 OSTF Tools 的 edit-scale 提案作为 Transit 的原生调号更改进行了验证。以 120 BPM、960 PPQ 和 48 kHz 换算，乐谱区间 [480, 960) 对应帧区间 [12,000, 24,000)。在现有 C 大调与区间终点的 G 大调之间插入 A 小调，并保留无关的 MIDI 音符。核对了保存、一次原生撤销、重做及在另一进程中重新打开的结果。Core 候选单独保存。验证器拒绝了已过时的保存状态、缺少结束调号、不支持的调式及重复的调号边界。使用 SDK 1.0.0 在独立目录中复验了含 22 个文件的 ZIP。

同一 OSTF Tools 音阶提案已投影到 Transit 0.7.6 的项目调性轨和 REAPER 7.86 专用 MIDI take 的调号中。在 Windows x64 上验证了 Core 候选字节一致、C 大调和结束边界处的 G 大调保持不变、无关 MIDI 音符保留，以及原生撤销、重做和新进程重开。共用逻辑使用宿主声明的调性和音阶映射。SDK 1.0.0 的六项回归测试通过。55 文件 ZIP 的隔离复现结果一致，并拒绝了被篡改的调号。下一步是在启动宿主撤销事务之前检查当前修订版本和调性轨。

Windows x64 上的 REAPER 7.86 参考实现会在启动撤销事务前检查项目、修订号、take ID 和 MIDI。A 小调预览之后加入 D 大调变更，修订号从 2 升至 3，旧提案被拒绝。撤销恢复了 MIDI，同时使修订号升至 4，旧提案仍被拒绝。重新预览的提案通过应用、保存、撤销、重做和新进程重开验证。SDK 1.0.0 仍可复现早期记录，80 文件 ZIP 的隔离复现成功，对修订号或撤销历史的篡改均被拒绝。下一步是检查 Transit 能否在提交时比对原生修订号。

已添加通用的音阶编辑保护提交路径。如果宿主缺少带修订检查的事务，将返回机器可读诊断，并且不发送编辑请求。支持该能力的宿主会与编辑内容一起收到项目 ID、修订号和快照摘要。在 Windows x64 的 Transit 0.7.6 中，拒绝后保留了并发的 D 大调变更及撤销历史。在隔离对照中，普通调性命令即使收到预期修订号，仍将 D 大调覆盖为 A 小调。使用已发布的 SDK 1.0.0，通过了九项回归测试以及 15 文件 ZIP 的隔离复现。

已将 Python 的通用提交函数连接到 REAPER 7.86 参考宿主。在 Windows x64 上，修订 2 的预览在修订 4 时被拒绝，保留了调号和撤销历史。修订 4 的新请求在一次宿主撤销事务中应用，并返回修订 5。原生 MIDI、撤销、重做和新进程重开结果一致。使用 SDK 1.0.0 隔离复现了 96 文件 ZIP，并拒绝了篡改的请求和回执。该范围仅包括专用 MIDI take 的调号编辑。

SDK 验收矩阵新增了可选项，用于复现两个独立宿主的调号变更及 Python 提交。在 Windows x64 上，已发布的 SDK 1.0.0 通过了七个适用项。将包含 135 个文件的矩阵移到另一目录后，重新核对了已保存的请求和宿主回执。即使更新清单中的 SHA-256，遭到篡改的请求仍会被拒绝。完整的 OSTF Tools 测试套件留在单独的测试流程中。

新增了从 OSTFP 生成原生恢复计划，可标识主输入、检测轨、插件状态和辅助输入。Windows x64 上的 Transit 0.7.6 使用该计划验证了 CLAP 路由启用、断开、撤销及新进程重开。每个阶段的 48 kHz、3,000 个立体声帧与参考完全一致。输入 WAV 和状态字节与保留的 REAPER 采集一致。重新验证拒绝了启用检测轨主输出的计划和被修改的检测 WAV。13 项回归测试通过。

新增了所选侧链的设备或辅助端口不可用时接收已批准的保留 WAV。审核记录绑定原始 OSTFP、恢复计划、主输入和检测输入、插件状态、播放窗口及 WAV 摘要。在隔离的 Windows x64 Transit 0.7.6 中确认缺少目标 CLAP，并仅导入保留 WAV。保存及新进程重开后，48 kHz 的 3,000 帧与原渲染完全一致。OSTFP 和插件状态按原始字节保留。24 项回归测试通过，11 文件 ZIP 的隔离验证成功并拒绝了修改后的设备状态。

在 Windows x64 的 REAPER 7.86 中验证了由保留 WAV 切回原生路由。审核将接收的 OSTFP 和审核记录绑定到辅助端口、读回状态及试听的工程。音频不一致时保持选择保留 WAV。仅在试听匹配时才批准切换，宿主可一步撤销回到保留回放并重做。保留回放、隔离的原生试听及新进程重开的主输出，在 48 kHz 的 3,000 帧内字节完全一致。14 项回归测试通过。

在 Windows x64 的 REAPER 7.86 中测量了从保留音频切到原生侧链的播放过程。两条已准备的立体声路径持续运行。48 kHz 下，实测 144 帧与 1,024 帧的回调都在第 49,333 帧切换。旧代次和迟到的就绪状态在所测 3,000 帧内均保持保留音频。最大绝对误差约为 1.5×10^-16。逐帧选择记录与主输出 PCM 分别核对。14 项回归测试通过。

在 Windows x64 的 REAPER 7.86 实机播放期间，从约 36,863 帧向后定位并观察到 13,023 帧。旧代次 9 的就绪信息失效，在全部 3,000 帧中均保留代替音频。用代次 10 重新发布就绪后，在第 49,333 帧切换到原生音频，覆盖剩余 1,667 帧。在 48 kHz、实测 1,024 帧回调下，最大绝对误差约为 1.5×10^-16。采集文件迁移后仍可复现，并拒绝篡改的代次和选择记录。

Portable DSP 的 C++ 参考实现新增了在已准备的原生侧链与保留音频之间逐帧切换的能力。在 Windows x64、MSVC 的 48 kHz 独立测试中，144 帧分块的 672 次回调和 1,024 帧分块的 96 次回调均观测到零次 C++ 分配和释放。同一 3,000 帧内的切换位置和全部输出样本与参考一致。旧代次、未就绪或迟到的数据及错误路由均保持保留音频。Portable DSP 的 14 项测试全部通过。DAW 回调截止时间和直接 C 运行时分配另行验证。

冻结检查、暂存、重新渲染、逐条或批量解除冻结及接收 CLI 均可按 Manifest ID 验证获授权的外部素材。SDK 先固定字节快照，再用同一内容校验输出。Python 与 TypeScript 的候选包一致，并拒绝缺失、变更和未声明的素材。已检查的交接 ZIP 未包含外部预设字节。

OSTFP 检查现在可以按 Manifest ID 获取已授权并经 SHA-256 验证的字节快照。调用方稍后修改原始缓冲区也不会影响快照。冻结轨道接收示例会输出哈希和字节数。在 Windows 上通过了 TypeScript 编译和 Python、JavaScript 共用的冻结回归测试，确认快照内容保留在 ZIP 成员之外。

Windows x64 上的独立 CLAP 参考宿主将已验证的外部预设交给乐器，读取处理后的状态并交给新的进程，确认音频检查结果相同且增益为 0.5。由于测试 DAW 的控制端口未启动，尚未验证 DAW 工程保存和重新打开。

在隔离的 REAPER 7.86 环境中，宿主将 OSTFP 检查返回的外部预设加载到 CLAP 乐器。保存之前和在新进程中重新打开之后，乐器返回的状态字节均与已验证的预设一致。另一轨使用保留的 WAV。两次导出的 48 kHz、10,240 帧双声道 PCM24 音频均与已审查的混音逐样本一致。此用例尚未验证在 Transit 中的保存与重新打开。

冻结轨道接收示例现在显式核对外部预设和选择的恢复通道。在写入之前检查声明用途、已审查的渲染器及保存状态。CLI 测试比较原有调用和显式检查，并拒绝哈希有效但用于其他状态、用途、渲染器或保留音频通道的素材。三个独立最小 OSTFP 的回归测试也通过。

阶段性版本评估以已发布的 SDK 1.0.0 和 OSTF 6.0.0 规范为基准。候选版可纳入经验证的外部素材和冻结轨道交接功能。develop 工作区有发布记录提交之后的改动，尚未固定分发提交。发布前需在隔离安装环境验证与 1.0 的兼容性，在 Windows、Ubuntu 和 macOS 验证同一提交的分发包，并核对包长和 SHA-256。尚未核实的独立 DAW 和原生功能应标明预览范围。下一步固定分发变更，并核对稳定 API 和预览说明。

阶段性发布准备中，冻结轨道接收回归测试已加入分发 CI。使用固定版本的 setuptools 从开发源代码构建 wheel，并通过 pip 将其安装到隔离的 Windows 目录，执行了三个新增测试。TypeScript 保留现有结构类型中外部素材读取方法的可选性，并在版本读取结果中提供该方法。公开 API 索引的重新生成与核对，以及不含新成员的调用形状检查，均已通过。

已发布的 SDK 1.0.0 npm 和 wheel 与收据中的哈希一致。在 Windows 上，将当前 TypeScript 构建和隔离安装的 Python wheel 与其比较，确认保留了全部 10 个 npm 入口，以及 JavaScript 330 个、TypeScript 512 个、Python 603 个根导出名称。发布版和开发版之间的六个 SQLite 交接试验及四个中断交接试验也通过。此次比较使用本地开发源码，尚未针对固定候选提交验证三种操作系统上的分发。

在 Windows x64 上从开发源代码构建 npm 包和 wheel，并在隔离环境安装。已核对归档哈希和所安装的文件。在两种语言中均使用安装后的包，通过了与已发布 SDK 1.0.0 的公开 API 及 SQLite 交接比较。Python 3.11.0 上三个外部预设测试均已通过。Node.js 22.0.0 在加载 SDK 之前访问 Windows 用户目录时遭拒。分发 CI 将分别保存 SDK 1.0.0 比较和既有的 SDK 0.15.0 检查结果。

在取得读取权限后，Node.js 22.0.0 打开隔离安装的 npm 包，并通过了 24 项 Core 音符窗口测试。完整的最低运行时分发测试尚待执行。三平台分发审计现在将 SDK 1.0.0 兼容性报告与已发布收据、候选提交以及 npm 和 wheel 哈希核对。本地对照拒绝了错误的提交、npm 包、wheel 和已发布基线。

使用同一组隔离安装包，在 Node.js 22.0.0 和 Python 3.11.0 上重现了十个 MusicXML 起始速度用例和三个反复用例。测试数据与常规运行时逐字节一致，覆盖 Core 与 OSTFP 候选、录音区间、演奏 Visit，以及拒绝不支持的反复指令。Windows 一次启动两个语言的检查时，子进程未能找到 Python 包，因此分别执行生成与检查，比较同一组输入和输出。

在 Node.js 22.0.0 和 Python 3.11.0 上使用同一组隔离安装包，四项能力协商、三项版本或操作拒绝以及两个离线 DSP 图的结果一致。三平台最低运行时审计现在检查诊断代码和路径、共用配置及 DSP 输出哈希。本地对照拒绝了缺少对照报告和诊断路径被修改的情况。npm 和 wheel 的 CLI 重试均成功退出，日志已绑定原始分发包哈希。剩余工作包括带 JSON Schema的分发检查和固定候选提交后的三平台 CI。

共用 DSP 素材在 Windows x64 的现有 Portable DSP C ABI 1 构建上通过了 44.1 和 48 kHz 的四项基础图测试和两项侧链测试。Float32 样本的数值一致，四个静音样本的零符号不同。隔离安装的 TypeScript SDK 核对了 48 和 96 kHz 下的 Visit、延迟补偿旁通、跳转、重置和尾音记录。Python 3.11.0 返回空架构名时，原生参考测试改用 Python 平台标识。本次覆盖离线处理。

对 REAPER 与 Transit 的 48 kHz 回调记录，核对了两个 DAW 可执行文件、共用 CLAP 模块以及两个工程文件的字节数和 SHA-256。插件插入点的 96,000 帧双声道 PCM 完全一致。保持文件长度不变、修改一个字节的工程被拒绝。本次复核使用已有采集文件，未重新启动 DAW。既有的十项回归测试加入了源文件校验、移置和输入顺序测试。

bundle 命令现在可以核对移置后的采集 ZIP 与独立记录的哈希，以及清单中的 24 个文件。两项 44.1 kHz 和一项 48 kHz 对比分别重现了已记录的 96,000 帧双声道对齐结果。测试拒绝了错误的哈希和解压后保持长度不变的修改。包括旧版分发格式检查在内的 11 项回归测试通过。

带 JSON Schema 的分发测试在构造可复现性测试输入时停止，因为 Windows 上的 Python 返回空架构名。测试和示例改用平台标识作为后备值。SDK 仍会拒绝空架构名。使用同一隔离安装的 wheel 重跑的 39 项测试全部通过，示例记录了 AMD64。草案和候选架构的适合性检查继续使用同一组安装包。

同一组 Windows npm 和 wheel 通过草案与候选适合性检查。全部 18 个候选 JSON Schema 均使用本地及拟公开标识符完成编译。Production 版本检查现在在两个 SDK 中核对 Manifest、附属文档和 Score 引用的精确 JSON Pointer、文档 ID 和诊断代码。已重新核对隔离安装和包哈希。这些仅为分阶段重跑，发布候选提交的完整分发检查尚未执行。

在未扫描的接收环境中，现在可提取明确选定的冻结轨道的已审核 WAV。交接 ZIP 可选择逐字节保留原 OSTFP 的乐器状态和引用。实际 DAW 保存并重新打开后，两条轨道的 10240 帧 PCM 一致。缺少一条选择的对照会标记通道和渲染器并拒绝操作，同时保留已有输出。

将已保存的 DAWproject 验收包接入已有能力查询。调用方可分别查询 CLAP 音符事件、PCM、对端原生音符 ID、VST3 起音精度和 VST3 离线处理模式。只有操作 ID 和证据哈希匹配时，Implementation Profile 的引用才会关联。

增加了将 DAWproject 的 CLAP 一致案例与 VST3 拒绝案例，同 SDK 1.0.0 的 Python wheel、npm 包及适合性试验放进同一验收 ZIP 的方式。可重新核对不同 DAW 的保存记录、48 kHz PCM 一致性，以及 VST3 的一帧及处理模式差异，无需启动 DAW。

从直接导入 DAWproject 的宿主采集了 VST3 原始事件。48 kHz 下，重新打开前后两个音符的消音位置和力度均匹配，首个起音位于第 1 帧而预计为第 0 帧。所有渲染脉冲均与原始跟踪位置一致。导出时宿主报告 VST3 模式 0。离线模式 2 的要求通过单独诊断拒绝。

通过测试桥接将同一个 DAWproject 导入独立 DAW，验证了重新打开前后的三条轨道及全部 17 个音符。使用同一 CLAP 二进制，两个音符的起止位置与力度在两个宿主上以 48 kHz 完全一致。一个宿主使用独立实例关联音符，未提供原生音符 ID。其他轨道静音后，离线输出与回调音频之和的 30000 帧完全一致。加入额外乐器的对照得到 0.223738 的峰值误差。

第二个 Windows x64 宿主打开了同音高拆分的 DAWproject，并使用两个 VST3 脉冲乐器导出 44.1 kHz 立体声音频。重新打开后，九个起音位置与 196000 帧 PCM 全部相符。隔离的 C4 晚一帧的 WAV 被拒绝。此宿主的消音及力度事件跟踪、同条件的跨宿主 PCM 对照仍待验证。

增加了对照已审核乐谱检查同音高拆分 DAWproject 乐器事件的验证器。Windows x64 的实测 CLAP 事件在 48 kHz 下重新打开前后的音符起止位置和力度均一致。提前一帧结束的对照被拒绝。VST3 比较和诊断使用合成跟踪验证。第二个独立 DAW 的实测乐器事件和音频尚待验证。

两个独立的 Windows x64 宿主保存并重新打开了同一个拆分重叠同音高音符的 DAWproject。Python SDK 1.0.0 统一 480 和 960 PPQ 后，核对了全曲时钟及三条轨道中的 17 个音符。不同轨道上的两个 C4 音符结束位置均一致。对照测试拒绝了结束位置偏移 1 tick 的观测。两个宿主间的音频尚未比较。

保存和重开检查新增已审阅乐谱模式，可比较独立 DAW 的同音高分轨导出。复验合并分轨并检查音高、力度及起止位置。已发布的 Python SDK 1.0.0 通过七项测试，早先的 Transit 与 Fender Studio Pro 样本也通过复验。C 盘删除了 25 份相同副本和 52 项可再生成的中间产物。

DAWproject 音符导出新增同音高重叠分轨选项。Windows x64 上的 Transit 0.7.6 在单轨时于第 6667 帧提前消音。使用独立 CLAP 音源后，首音和第二音分别在第 26667 和 20000 帧消音。保存并重新打开后，两组事件和 48 kHz 的 30000 帧 WAV 均一致。SDK 1.0.0 通过六项回归测试。

可编辑音符的 DAWproject 导出现在为不支持的 CC、弯音等 MIDI 事件和音符字段提供原始 ID 和 JSON Pointer。同轨同音高重叠按展开后的演奏 Tick 报告，输出保留两个音符的时长。现行源码和已发布的 Python SDK 1.0.0 各通过六项测试。

分发工作流现要求 Windows、Linux 和 macOS 的 C 验收记录各包含两项缓冲区重叠检查。新的 Windows x64 调用方通过两项检查。旧归档通过常规重放，但旧执行文件不能通过严格模式。三平台汇总拒绝缺少一项平台记录的合成输入。更新后的托管 CI 尚未运行。

OSTFP C ABI 现可在处理前拒绝重叠的 JSON 输出或大小返回地址。已在 Windows x64 用 MSVC 构建 C 库和独立 C 示例。输入零份或两份素材时，拒绝均保留原始字节。共享 JavaScript 复验也通过了既有的外部素材检查。

采用验收矩阵新增了两个可选 OSTFP 素材的备用 WAV 导出。将保留的 Python wheel 和 npm 归档放入隔离环境后，移动录制目录并复验三项检查。JavaScript 核对了 Python PCM、素材身份、错误诊断中的 Manifest 位置以及 WAV 的保留。被修改的指针未通过。

独立 OSTFP 备用 WAV 导出命令可按 ID 接收多份录音和预设，并与接收命令共用受限读取。核对两个可选素材后，输出与未提供素材时同一范围的 WAV 逐字节一致。错误或缺失文件会产生诊断，并保留已有输出与原始 OSTFP。四项回归测试通过。

OSTF Tools 参考适配器新增了提交时同时核对项目实例和修订的选项。在 Windows x64 的 REAPER 7.86 中，初步检查后切换到修订同为 2 的另一个项目。DAW 拒绝了编辑、撤销和重做，保留目标项目的音符、OSTFP 和历史。重新连接后的编辑、撤销、重做、保存和重开均通过。已发布的 Python SDK 1.0.0 也通过了九项测试。

独立原生 DAW 适配器将编辑权限绑定到已连接的实例。REAPER 7.86 切换到另一个原生修订同为 2 的项目后，适配器在发送写操作前拒绝了应用、撤销和重做，也拒绝了无变化提案。重新连接并编辑后，撤销恢复力度 100，重做、保存和在另一进程重新打开后保留力度 90。

独立的 SQLite 参考宿主将编辑、撤销和重做的修订标记绑定到项目标识和数据库位置。即使副本包含同一 OSTFP，也会拒绝原项目的待处理提案。没有音符力度变化的提案会保留修订和两组历史。旧检查点仍可读取，并在下次成功保存时获得标识。现行源码与已发布的 Python SDK 1.0.0 均通过了六项测试。

TypeScript、JavaScript 和 Python 的能力查询在依赖不可用或状态未知时，返回依赖 ID 和原始配置中的 JSON Pointer。现有诊断代码和路径保留。两个 SDK 均验证了重新排序时指针仍指向原数组中的正确位置。

CLAP 参考回调现在可以按线程 ID 与独立记录的调度等待区间进行匹配。验证器区分未检测到等待和未测量，并拒绝缺少已知休眠、事件丢失、进程不符或覆盖不足的记录。合成输入验证了回调等待与后台等待的区别。现有 Transit 录制重新验证后仍标为未测量。Windows 系统策略阻止了 WPR 启动实际录制。

在 Windows x64 的 Transit 0.7.6 中验证了修复后的 CLAP 模块。撤销测试在第 22560 帧接受预约，在同一播放代次的第 36960 帧撤销，第 49333 帧之后仍继续播放备用音频。未撤销的对照在第 49333 帧切换，走原生路径播放了 1667 帧。两份 48 kHz 立体声录音均有 3000 帧，与参考 PCM 完全一致。复验拒绝了篡改后的撤销记录。

CLAP 参考适配器现在支持在播放期间将预定帧设为零，撤销尚未执行的切换。已经切换时，当前播放代次继续使用原生音频。在 Windows x64 上重新构建了两个选择器插件，独立测试覆盖撤销、重新预约以及切换后撤销。两个宿主的实机录音使用的是修复前的二进制文件。

在 Windows x64 实机上用 Transit 0.7.6 测试了同一个 CLAP 二进制文件。480 帧回调与 REAPER 的 1024 帧回调均在第 49333 帧切换。未发出准备请求时继续播放备用音频。两宿主观测的 48 kHz 立体声 3000 帧逐字节一致。在 Transit 中后退定位到第 12000 帧使旧请求失效，只有重新发出的请求触发切换。实机阻塞等待和其他操作系统仍待验证。

已将 C++ 选择器接入独立的 CLAP 参考适配器。Windows x64 WASAPI 上的 REAPER 7.86 在 48 kHz、1,024 帧的回调中，从工程第 49,333 帧开始选择原生音频。没有准备请求的运行保持保留音频。两次包含 3,000 帧的主输出均与参考完全一致。223 次适配器调用中，调试 CRT 观测到零次分配及释放，最长 QPC 区间为 111.2 微秒。全进程 I/O 计数为零次读写和一次其他操作。迁移后复现成功并拒绝了被修改的切换点。

<a id="2つの独立dawでノート分割とostfpのundo再読込を照合"></a>
## 在两个独立 DAW 中核对音符拆分、撤销与 OSTFP 重开

在 Windows x64 上，Transit 0.7.6 重放了 REAPER 7.86 使用的 Tool 提案。一次原生撤销同时恢复了音符和内嵌 OSTFP，并验证了重做及撤销后另行编辑对重做的清除。四个新进程重新打开保存的状态，核对了两个 DAW 的音符和 OSTFP 字节。下一步是在独立宿主中验证实时连接和修订通知。 [验收步骤](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="macos-auの2レート実測を再検証する手順を追加"></a>
## 添加 macOS AU 双采样率实测的重放验证

44.1 kHz 和 48 kHz 的 AU 验证会比对恢复的属性列表、总线布局、512 帧和 257 帧分块结果，以及原始 OSTFP 和仅修改检测器增益后的 OSTFP。原有参考包通过普通重放，但未通过要求九个新原生采集案例的模式。CI 已配置为在 macOS 采集并在 Windows 重放验证。

<a id="toolsを含めたwindowsの受入試験を実行"></a>
## 运行包含 OSTF Tools 的 Windows 验收测试

Windows 矩阵中启用的 14 项检查全部通过，覆盖 Tools 的编辑、保存与发现，以及离线处理和采样率转换。多操作系统比较报告按保留采集数据的矩阵重新验证各路径，并将其与各操作系统结果一致的检查分开显示。

<a id="レート変換の比較を受入マトリクスから再検証"></a>
## 通过采用矩阵重放采样率转换验证

Transit 和独立 WASAPI 主机的采集数据现在可与各自路径的对照音频、回调记录和端点数据包凭据一同保留。采用矩阵核对 SDK、ABI 和参考库的标识，并重新验证每条路径的输出。 [验收步骤](SDK_ADOPTION.md#retain-rate-conversion-routes-in-the-adoption-matrix)

<a id="独立wasapiホストで441-khzのdsp処理と48-khz出力を照合"></a>
## 在独立 WASAPI 主机中验证 44.1 kHz DSP 和 48 kHz 输出

独立参考主机加载同一 CLAP 模块，与 Transit 一样在 44.1 kHz 下的全部 88,200 帧中与参考 PCM 一致。48 kHz 输出与通过同一路径播放的对照 PCM 均有 40 个有声帧，最大绝对差为 9.32 × 10⁻¹⁰。Transit 路径有 95 个有声帧，因此按路径分别记录结果。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzのプロジェクトを48-khz共有出力で検証"></a>
## 通过 48 kHz 共享输出验证 44.1 kHz 项目

Transit 在 44.1 kHz 下的全部 88,200 个回调帧均与参考数据一致。将参考 PCM 制成 WAV 并通过同一路径在独立进程中播放后，两次 48 kHz 采集均获得连续的 95 个有声帧，最大绝对误差为 4.66 × 10⁻¹⁰。固定采集时间把验证与主机退出分开。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="2つのdawで48-khzのエンドポイント波形を照合"></a>
## 对比两个 DAW 的 48 kHz 端点波形

REAPER 和 Transit 的 29 个有声帧逐字节一致。根据播放期间读取的 Windows 主音量和应用音量预测波形，两个 DAW 的最大绝对误差均约为 4 × 10⁻¹⁰。系统音量设置保持原样。分别记录与原始 DSP 参考 PCM 的精确比较结果和应用播放音量后的波形误差。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="音声セッション照会を採取スレッドから分離"></a>
## 将音频会话检查移出采集线程

三次对照试验的有声区间内，设备帧位置均连续。REAPER 使用每块 144 帧和 1,024 帧时也采集到了 29 个有声帧。对照音和 REAPER 的幅度均约为参考幅度的 7.15%。探针在采集前和采集中检测到其他播放会话，两次均未保存 PCM 即退出。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="reaperの48-khzエンドポイント採取を単独検証"></a>
## 独立验证 REAPER 的 48 kHz 端点采集

每块 144 帧和 1,024 帧的回调 PCM 均与参考数据一致。两次端点采集的样本都为零。在同一个 DAW 中移除效果器并播放较长的对照音后，只采集到部分信号。144 帧时出现数据包时间缺失，1,024 帧时出现重叠。下一步用对照音验证采集路径的连续性。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

不使用 DAW 的三次带计时对照采集均未通过验证。各次试验中音频会话查询的最长耗时为 46–141 ms。探针记录该时长，并在采集前拒绝非立体声格式。

<a id="reaperとtransitで48-khzのプロセス出力を照合"></a>
## 比较 REAPER 与 Transit 的 48 kHz 进程输出

使用相同的 CLAP 和已保存的增益调度时，REAPER 在 144 和 1,024 帧块大小下的回调均与参考结果一致。两份进程采集的有信号区间共 29 帧，与 Transit 的采集逐字节一致。验证了音频包时间戳连续，并支持在另一个目录中复核两台 DAW 的结果。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインのプロセス採取を48-khzで照合"></a>
## 核对 48 kHz 的已保存增益进程采集

将 Transit 的项目、共享混音和采集都设为 48 kHz 时，两次试验的进程 PCM 有信号区间 29 帧均与参考结果一致。对于 44.1 kHz 项目，即使以同样的 44.1 kHz 采集，PCM 仍有差异。以 48 kHz 采集时则报告采样率差异。各次 CLAP 回调均匹配，有信号区间的音频包时钟连续。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="同じwavでwasapiの単独採取と同時採取を比較"></a>
## 用同一份 WAV 对照 WASAPI 单独采集和同时采集

采集就绪一秒后播放同一份 48 kHz 对照 WAV，三种采集模式各验证三次。三次仅采集进程流的结果均与源 PCM 和音频包时钟一致。三次仅采集端点流的 PCM 均有差异。三次同时采集时，进程流也都出现 PCM 差异和时钟缺口。验证器现在可以单独复核各路采集。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="同じ48-khzのwavで既定エンドポイント採取を対照検証"></a>
## 使用 48 kHz WAV 对照默认端点采集

播放已知的 48 kHz 立体声 WAV 时，进程与默认端点采集均获得信号，但都未复现完整的源 PCM。即使没有不连续标记，进程采集的音频包时间戳也显示信号区间存在缺口。验证器现在可以复核与对照 WAV 的差异。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzのコールバックと48-khzの出力経路を照合"></a>
## 对照 44.1 kHz 回调和 48 kHz 输出路径

Transit 的 44.1 kHz 回调匹配全部 88,200 帧。48 kHz WASAPI 进程采集出现了 95 帧信号，同一时刻的默认端点采集为静音。复核现在可以区分覆盖缺失和 PCM 差异。默认端点采集无信号的原因仍未确定。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzの書き出しをreaperとtransitで照合"></a>
## 用 REAPER 和 Transit 对照 44.1 kHz 导出

在 Windows x64 上的 Transit 0.7.6 中，将已保存的增益、滤波器和延迟共用素材进行离线导出。使用与 REAPER 相同的 CLAP 二进制文件时，两台宿主的回调及 PCM24 音频与参考的全部 88,200 个立体声帧一致。也验证了边界处的短块。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

Transit 的实时试验也在 44.1 kHz CLAP 回调中复现了相同的 88,200 帧。共记录了 253 次处理 441 帧的回调，均在 10 毫秒内完成。测量时断开了轨道输出。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="441-khzの保存済みゲインをc-abiとdawで照合"></a>
## 用 C ABI 和 DAW 核对 44.1 kHz 的已保存增益

将 44.1 kHz 加入跨越速度变化的增益、滤波器和延迟共用素材。C ABI 在四种块划分下的全部 30 帧均匹配。Windows x64 上的 REAPER 7.86 使用 144 和 1,024 帧的块处理时，回调和导出的全部 88,200 帧均与参考结果一致。偏移一帧的导出在第 143 帧被拒绝。 [验收步骤](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="埋め込みostfpの履歴を2ホストで比較する受入手順"></a>
## 比较两个宿主中的嵌入 OSTFP 历史

新增了对照流程，分别复核同一次音符编辑在各宿主中的应用、保存、重新打开、撤销和重做，并检查各阶段的音符及候选 OSTFP 的内容。采用不同 ZIP 压缩方式的测试材料通过了对照。检查器拒绝了来自同一可执行文件的记录和不同的提案。取得另一个 DAW 的实测记录后，可以使用同一命令进行对照。 [验收步骤](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="pythonとnodejsで同じノート分割候補を照合"></a>
## 用 Python 和 Node.js 对照同一次音符拆分

Node.js 根据原生宿主嵌入 OSTFP 测试采集的选择和提案生成了拆分候选。宿主分配相同的新音符 ID 时，其清单及各归档成员的字节与 Python 候选一致。ZIP 整体哈希不同，因此应用时要核对为当前宿主生成的候选哈希。要在另一个 DAW 中实测嵌入操作，该宿主需要支持由项目保存 OSTFP 及共享撤销。 [验收步骤](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="ノート分割と埋め込みostfpを同じundoで復元"></a>
## 通过一次撤销恢复音符拆分及嵌入的 OSTFP

在 Windows x64 上的 REAPER 7.86 中，OSTF Tools 的提案将一个音符拆成两个留有间隔的音符，并将此编辑与嵌入的 OSTFP 保存在同一撤销记录中。验证了撤销、重做、其他编辑导致重做记录被清除，以及在新进程中重新打开。参考测试确认，写入器会拒绝工具未声明的拆分操作，而且拆分后会保留音频和工具设置。下一步是在另一个 DAW 中采集同样的嵌入历史。 [验收步骤](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="埋め込みostfpとノートのundoredoを照合"></a>
## 对照嵌入 OSTFP 与音符的撤销和重做

在 REAPER 7.86 中提交了一次 OSTF Tools 编辑。撤销同时恢复了原始压缩包和力度 90，重做同时恢复了候选压缩包和力度 80。撤销后另行重命名轨道会清除重做项，在新进程中重新打开仍保留原始 OSTFP 和音符。验收工具可以重新验证所记录的历史。 [验收步骤](SDK_ADOPTION.md#replay-native-history-with-an-embedded-ostfp)

<a id="単独音源の出力ゲインでプレッシャーを再現"></a>
## 通过专用乐器实例的输出增益再现压力

新增了单宿主和双宿主播放验证。在 Transit 停止播放后卸载乐器并等待跟踪写入，即可在 480 帧回调中采集到第 3,600 帧的增益变化。REAPER 和 Transit 在重新打开项目之前和之后，每个乐器的 12,000 帧 PCM 均字节一致。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

在 Windows x64 上，REAPER 7.86 和 Transit 0.7.6 向同一 CLAP 乐器传递了输出增益变化。两个宿主均可保存和重新打开第 3,600 帧的变化与预设。四份离线导出的全部 24,000 立体声帧达到字节一致，未受影响的独奏在两个宿主间也一致。现在可以比较两个独立采集的宿主证据。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

新增命令为其他宿主的开发者生成与已有试验相同的 OSTFP 和预设、按帧编排的计划以及根据公式计算的预期 WAV。该命令可验证单个宿主的采集记录。Windows 保存及重新打开后的输出与预期信号的最大差值为 7.45 × 10⁻⁹。还可使用相同计划比较其他操作系统的独立采集。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

在 REAPER 7.86 中，两路乐器输出之和与主通道的最大差值为 3.73 × 10⁻⁹。立即起音时，WASAPI 进程采集的第一个块出现线性淡入。加入 12,000 帧初始静音后，144 帧和 1,024 帧块大小下，保存及重新打开项目时的全部 24,000 帧均与主通道字节一致。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

Windows x64 Debug 参考宿主测量了处理增益变化的乐器。对照检测到了内存分配、释放和同步读取，被测回调中这三类操作均为零。试验将增益处理结果与按比例缩放的原始波形及原生压力结果对比，并核对不同块大小下的 PCM 与未受影响的另一乐器。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

记录了 REAPER 7.86 播放期间两个 CLAP 乐器的输出。在 48 kHz 下观测到 144 帧和 1,024 帧的回调，并确认增益在第 3,600 帧改变。保存、重新打开及改变块大小后，每个乐器的 12,000 帧均达到字节一致，与离线混音的最大差值为 3.73 × 10⁻⁹。所有测得的回调均在各自音频块的时长内完成。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

新增了跨操作系统比较命令。命令重新验证两份采集记录，并用相同的 OSTFP、预设和 SDK 版本核对乐器分配及拒绝条件。报告分别给出 PCM 字节是否一致和最大采样误差。复制的 Windows 采集记录已被拒绝。另一个操作系统上的实机采集仍待完成。

在 Windows x64 的 REAPER 7.86 中，目标音符专用的 CLAP 实例在第 3600 帧收到 0.12598425 的增益。重新打开后的混音字节完全一致，未受影响的独奏与原始对照一致。与 Transit 0.7.6 的原生压力输出相比，最大误差为 3.73 × 10⁻⁹。试验拒绝共享实例，并在验收查询中提供这条受限路径。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="重なった2音の片方だけにプレッシャーを適用"></a>
## 仅向两个重叠音符中的一个施加压力

测试使用相同预设的两个实例，在第 3,600 帧向第一个音符施加数值 32 的压力。Transit 0.7.6 仅向目标传递 CLAP Pressure，其混音与衰减后的参考相比最大差为 3.73 × 10⁻⁹。REAPER 7.86 的测试路径未向音源传递压力，混音与未施加压力时一致。两个宿主都保留了第二个独奏，并在重新打开后复现各自的结果。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="2つの音源インスタンスで同音高の発音を維持"></a>
## 用两个音源实例保留同音高重叠

将两个同音高音符分配给同一音源的两个实例，并使用同一获授权的预设。Transit 0.7.6 和 REAPER 7.86 均保留了第 0–4,800 帧和第 2,400–7,200 帧的发音区间。重新打开前后的导出以及两个宿主之间的全部 24,000 帧立体声 Float32 均一致。与独奏叠加相比，最大误差为 3.73 × 10⁻⁹。变更音源状态、音符结束位置或独奏 PCM 的对照均被拒绝。 [验收步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="同音高の重なりをclapコールバックで照合"></a>
## 在 CLAP 回调中比对同音高重叠音符

在两款 DAW 中采集了重新打开前后的 CLAP 音符输入和波形。同一 MIDI 通道中，一个宿主保留了原定的起止位置，另一个在第二个音符开始时结束了第一个音符。改用不同通道后，一个宿主保留了两个音符的位置和通道。另一个宿主仍向音源的同一通道发送两个音符，且结束位置发生改变。能力查询分别呈现状态恢复与音符传递结果。 [复现步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="必須音源プリセットを2つのdawで再読込"></a>
## 在两款 DAW 中重开必需的音源预设

Windows x64 上的 Transit 0.7.6 和 REAPER 7.86 保存了 OSTFP 授权的 12 字节 CLAP 状态，并在新进程中重新打开各自的项目。每个宿主的 24,000 帧立体声 Float32 音频在重开前后一致。两个宿主之间的第一处波形差异出现在第 2,400 帧，即第二个同音高音符开始的位置。可移植验收集和能力查询分别呈现状态恢复与宿主之间的波形差异。 [复现步骤](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="96-khzの受入試験を別のフォルダーで再実行"></a>
## 在另一个目录复验 96 kHz 结果

将原始 OSTFP、已保存的 DAW 项目、导出音频、回调和数字录音复制到其他目录后，复验得到相同判定。回调与全部 60,000 帧参考一致。录音覆盖目标区间且包时钟无缺口，因为 PCM 不一致而被拒绝。修改回调波形、包时间戳和转换测量记录的对照也被拒绝。 [验收步骤](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="96-khzのdaw内再生とデジタル収録を照合"></a>
## 比对 96 kHz DAW 内部回放与数字录音

在 Transit 0.7.6 的 96 kHz 回放中，60,000 帧与预期波形一致。所检查的 125 次回调各含 448 帧或 512 帧。WASAPI 录音的包时钟没有缺口，波形存在差异。单独的测量确认 48 kHz 共享端点对 96 kHz 音频流启用了采样率转换。现可复现预期波形并单独验证回调。 [复现步骤](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="96-khzの直線ゲインを保存再読込"></a>
## 在 96 kHz 下保存并重新打开线性增益

根据 OSTFP 素材的采样率将 Tick 换算为帧。96 kHz 示例验证了 60,000 帧备用 WAV 和包含 60,000 个增益值的原生计划。Transit 0.7.6 在另一进程中重新打开后导出的 84,128 帧音频完全一致，与参考结果的误差为零。44.1 kHz 的对照因覆盖终点处于半帧位置而被拒绝，同时保留了原 OSTFP 和现有输出。下一步验证 96 kHz 连续回放的回调和数字音频输出。 [复现步骤](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="2つ目のdawでフレームごとのゲインを保存再生"></a>
## 在第二款 DAW 中保存和播放逐帧增益

Windows x64 上的 Transit 0.7.6 保存了 30,000 个增益值，并在新进程中重新打开。前后两次导出的 42,128 帧立体声音频一致，WASAPI 录音的目标 30,000 帧也与参考一致。仅保存四个边界点的对照在重新打开后仍有最大 0.007804 的差异，验证工具拒绝了该导出。下一步验证在其他采样率下，相同的 Tick 位置能否映射到正确的音频帧。 [复现步骤](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="独立dawで直線ゲインの連続再生を照合"></a>
## 在独立 DAW 中验证线性增益的连续回放

在 REAPER 7.86 的 WASAPI 回放中，测量了 256 帧与 480 帧分块的 CLAP 回调。两组条件中，30,000 帧立体声音频均与离线参考和数字录音一致，目标区间的包时钟没有缺口。新流程会同时验证回放位置、波形与包时钟。下一步是在另一款 DAW 中重新打开相同的增益设置，并与同一参考结果比较。 [核对步骤](SDK_ADOPTION.md#compare-live-gain-playback-with-the-offline-reference)

<a id="フレームごとのclapゲイン通知を計測"></a>
## 测量逐帧 CLAP 增益事件

Windows x64 参考宿主在 30,000 帧中为每帧发送一个增益值。在 48 和 96 kHz 下，使用 256 帧与 480 帧的分块时，两个 Float32 声道均与预期值一致。共 362 次回调中，共享 Debug CRT 未检测到分配或释放，进程 I/O 计数没有增加。包括现有 CLAP 宿主测试在内的五项测试均已通过。下一步是在独立 DAW 中连续播放同等密度的事件，并比对数字音频输出与回调时序。 [复现步骤](SDK_ADOPTION.md#observe-dense-gain-in-the-clap-reference-callback)

<a id="オフラインのブロック分割を変えて直線ゲインを照合"></a>
## 按不同离线分块方式核对线性增益

在 REAPER 的 CLAP 回调中观测到 256 帧和 480 帧的处理块。用相同的跨速度变化线性增益处理时，片段内的 Float32 输出和 PCM24 导出都分别逐字节一致。检查工具还核对回调起点、块长度以及片段前后的静音。 [一致性测试步骤](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="テンポ変更をまたぐ直線ゲインをネイティブdawで復元"></a>
## 在原生 DAW 中恢复跨越速度变化的线性增益

接收方传递以速度变化位置划分的线性增益帧区段。REAPER 普通线性包络在重新打开后与参考信号最多相差 65,312 个 PCM24 码值。逐帧保持数值后，重新打开的渲染结果最多相差一个码值。如果请求超过适配器声明的事件上限，接收方会在写入前拒绝。 [验收步骤](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="保存済みのステップゲインをネイティブdawで復元"></a>
## 在原生 DAW 中恢复保存的阶梯增益

参考适配器核对自动化目标、单位和范围，再将根据源 Tick 计算的帧位置与增益传给宿主。REAPER 在新进程中重新打开后恢复了第 24,000 帧和第 30,000 帧的增益切换。全部 42,128 帧 PCM24 与参考输出一致。将观测记录中的一个点移动一帧后，离线验证拒绝了该记录。 [增益自动化交接](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="同じclapエフェクトの状態を2つのdawで復元"></a>
## 在两个 DAW 中恢复同一 CLAP 效果器状态

REAPER 和 Transit 保存了从同一 OSTFP 提取的 12 字节状态，并在新的进程中重新打开。REAPER 的 PCM24 和 Transit 的 Float32 在 30,000 个立体声帧上都与增益 0.75 的参考完全一致。采用测试矩阵可重新验证源音频、扫描记录、保存状态和导出音频。 [原生状态验收步骤](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="代替wav付きostfpからネイティブエフェクトの状態を復元"></a>
## 从带备用 WAV 的 OSTFP 中恢复原生效果器状态

接收宿主扫描到效果器 ID 后，参考接收器可显式提取已保存的状态。Transit 将单声道素材复制到 CLAP 效果器的左右输入，并以 0.75 的增益保存。在另一进程重新打开后，12 字节状态和 30,000 帧输出仍一致。线性自动化样例需要宿主侧映射，接收器因此拒绝准备原生路径。 [原生状态交接](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="dawprojectの書き出し前に省略と代替を確認"></a>
## 在导出 DAWproject 前检查省略和替代

预览标识片段位置和 WAV，列出保留在源 OSTFP 中的信息，并指出已渲染到音频中的自动化。导出时使用已确认的预览哈希，内容发生变化就会拒绝导出。无需启动 DAW 即可复核已保存的预览。 [导出前检查步骤](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="同じ代替音声を2つのdawで照合"></a>
## 在两个 DAW 中核对同一份保留音频

Transit 打开了 Studio Pro 接受的旧版 DAWproject，但跳过了一个片段。将轨道引用移至现行布局后，Transit 成功放置同一份 WAV，完成移动、撤销、保存及重新打开。重放核对两份记录的原始 OSTFP、WAV 和规范化后的编排，并保留各宿主实际打开的文件哈希。 [DAWproject 接收步骤](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="異なるdawの出力構成で保存記録を再検証"></a>
## 重新验证不同 DAW 输出布局的保存记录

同一个检查工具现在可以处理单声道和立体声导出。重放核对了此前 Studio Pro 单声道 Float32 记录与 Transit 立体声 Float32 记录的音频和片段位置。旧 DAWproject 只规范轨道引用的位置后再比较。本次未能在 Studio Pro 中完成线性增益样例的直接导入。 [复核步骤](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="直線ゲイン付きの代替wavをdawprojectで引き継ぐ"></a>
## 通过 DAWproject 交接带线性增益的备用 WAV

新增的检查工具根据 OSTFP 与预设重新生成 DAWproject，无需启动 DAW 即可核对保存的接收记录。如果替换预设、撤销记录、已渲染进音频的自动化轨 ID 或保存的媒体，检查会拒绝。

将已验证必需预设和线性增益的备用 WAV 导出为单个片段，范围为 48 kHz 的第 12,000 帧至第 42,000 帧。Transit 0.7.6 直接导入项目，移动片段后撤销，保存后在另一个进程中重新打开。复制的媒体与原 PCM 完全一致。左右 Float32 输出在应用 −3 dB 路由增益后与参考信号一致，最大误差为 1.09 × 10⁻⁸，片段外静音。原 OSTFP 保留了可编辑的自动化和预设引用。 [DAWproject 接收步骤](SDK_ADOPTION.md#hand-the-retained-region-to-a-dawproject-timeline)

<a id="必須プリセット付きの代替wavを検証"></a>
## 验证带必需预设的备用 WAV

一致性测试矩阵新增了带必需预设的线性增益用例。测试保存预设缺失和哈希不匹配的报告。重放时核对诊断、原始归档和交接凭据的标识，并确认拒绝时未生成 WAV。此前的矩阵仍可按原有范围重新验证。

在未检测到原生效果器的接收环境中，同时验证了必需预设和带线性增益的备用 WAV。Python 和 JavaScript 使用不同的代码拒绝缺失及不匹配的预设，使用正确的预设时与 48 kHz 的 30,000 帧一致。用于重新渲染的内存软件包也保留了已验证的外部素材。本次参考测试在 Windows x64 上执行，其他操作系统和独立 DAW 直接打开 OSTFP 的情况仍待验证。下一步是在原生验收测试中复用相同的素材和诊断。 [复现步骤](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="テンポ変更をまたぐ直線ゲインの代替wavを検証"></a>
## 验证跨速度变化的线性增益替代 WAV

将源 Tick 上的线性增益映射到音频帧。速度翻倍时，增益保持连续，每个采样的变化量翻倍。Python 与 JavaScript 计算的 30,000 帧均与整数运算参考 WAV 一致。仅更改终点值时，两种实现均在第 18,010 帧发现旧 WAV 的首个差异。 [验证替代 WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="ゲイン変化を含む代替wavをjavascriptと適合試験で再検証"></a>
## 用 JavaScript 和适配矩阵复核含增益变化的替代 WAV

JavaScript 从保存的通道重新计算增益阶梯，Float64 和 PCM16 输出与 Python 验证的结果一致。使用旧 WAV 时，两种实现均在第 18,005 帧发现首个差异。适配矩阵将两个 DAW 的保存和重新打开证据保存在独立测试组中。 [验证替代 WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="保存したゲイン変化まで含めて代替wavを照合"></a>
## 验证含已保存增益变化的替代 WAV

当接收方扫描不到原生效果时，接收器会在滤波和延迟前施加已保存的输入增益，并比对替代 WAV 的 30,000 帧。只修改第二个增益值并更新哈希时，接收器会拒绝旧 WAV，并报告第一个不同的帧。 [验证替代 WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="オートメーション付きostfpの静的代替レンダーを検出"></a>
## 检测含自动化的 OSTFP 中的静态替代渲染

使用静态 DSP 的替代音频接收器现在能检测保存的自动化。测试添加了含阶梯式增益变化的通道，并更新了文档和回执的哈希。接收器返回了受影响通道的 ID 和位置，未导出静态 WAV。测试保留了已有的 WAV，并成功重新验证了来自两个 DAW 的既有静态采集。 [验证替代 WAV](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="発音対象を失ったmidi-20書き出しも証跡に保持"></a>
## 保留丢失音符地址的 MIDI 2.0 导出

即使保存前后的导出一致，逐音符按压力也可能丢失。如果无法执行更改按压力目标的对照，仍可保留原始乐段、两份导出和原生项目，能力查询会说明原因。 [导出和重新打开验证](SDK_ADOPTION.md#exchange-the-audition-as-a-midi-20-clip-file)

<a id="独立clapホストのmidi-20対応宣言を確認"></a>
## 验证独立 CLAP 宿主的 MIDI 2.0 声明

测试宿主在激活期间停在音符端口扩展处。局部修正外部绑定注册后，同一个插件读到了宿主的 MIDI 2.0 声明。最大块长为 509 帧和 257 帧时，七个 UMP 包的顺序和时刻以及 8000 帧立体声 PCM 均与参考值一致。 [仅回调验证流程](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="独立clapホストライブラリのumpとpcmを照合"></a>
## 比对独立 CLAP 宿主库的 UMP 和 PCM

独立开发的 CLAP 宿主库在 Windows x64 上传递了七个 UMP 包。最大块长为 509 帧和 257 帧时，8000 帧立体声 PCM 均与参考宿主逐字节一致。标准处理器未声明宿主能力，验证保留了该诊断。 [仅回调验证流程](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="ソング位置を提供しないclapホストのump試験を追加"></a>
## 为不提供歌曲位置的 CLAP 宿主添加 UMP 测试

为宿主库添加了带帧位置的 UMP 导出及仅回调验证。Windows x64 参考宿主未提供歌曲位置，在 16 次回调中比对了 7 个包和 8000 帧立体声音频。DAW 项目的保存和重新打开仍通过包含歌曲位置的独立检查验证。 [仅回调验证流程](SDK_ADOPTION.md#check-ump-in-a-host-library-without-a-song-timeline)

<a id="独立dawでmidi-10の発音と範囲外入力の無音を確認"></a>
## 验证独立 DAW 的 MIDI 1.0 发声及路由外输入静音

Windows x64 上的独立 DAW 向普通乐器和限定路由的 MPE／MIDI 2.0 乐器发送了相同的五条 MIDI 1.0 消息。所有回调均成功，两个乐器在保存前和重新打开后的 6000 帧立体声音频分别逐字节一致。普通乐器发声，限定路由的乐器因输入超出其范围而保持静音。 [采集与比较步骤](SDK_ADOPTION.md#use-one-instrument-with-configured-midi-20-and-mpe-routes)

<a id="独立dawのmidi-10配送を適合試験と能力照会に追加"></a>
## 将独立 DAW 的 MIDI 1.0 投递加入验收与能力查询

保存前与重开后的 MIDI 1.0 跟踪均作为证据保留，可以与保存的工程核对。能力查询分别报告独立 DAW 的 MIDI 1.0 观测、另一 DAW 的 UMP 未投递、参考宿主的 UMP 投递和文件再导出结果。 [投递验证步骤](SDK_ADOPTION.md#check-the-host-declaration-and-delivered-ump-independently)

<a id="midi-20の配送判定をコールバック境界まで照合"></a>
## 按回调块边界核验 MIDI 2.0 投递

CLAP 验证工具现已将事件偏移与实际回调块边界核对。参考宿主两次运行的七条 UMP 和 PCM 均匹配。Windows x64 独立 DAW 中的原生 MIDI 1.0 对照工程在重开前后各投递三条 MIDI 1.0 消息，MIDI 2.0 投递判定均被拒绝。 [投递验证步骤](SDK_ADOPTION.md#check-the-host-declaration-and-delivered-ump-independently)

<a id="midi-20の再書き出しで失われた情報を特定"></a>
## 识别 MIDI 2.0 再导出的数据损失

独立 DAW 在保存前和重开后的两次导出中各发现两处 Pitch 7.9 属性省略、两处 Per-Note Management 变化和八条新增通道数据包。新采用矩阵保存了这些诊断，并重新验证了旧证据。 [比较 MIDI 2.0 导出的步骤](SDK_ADOPTION.md#exchange-the-audition-as-a-midi-20-clip-file)

<a id="auの直接試聴を441-khzと複数のブロック分割に拡張"></a>
## 将 AU 直接试听扩展至 44.1 kHz 和两种分块

已核对此前 macOS 实测的四帧与保存状态，并在 Windows 上计算了 44.1 和 48 kHz 的原版与检测增益编辑版参考 PCM。macOS 作业将对同一 OSTFP 使用 512 帧和 257 帧分块来处理并比较 PCM。 [AU 直接试听验证步骤](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="windowsのコールバック証跡をsdk適合試験マトリクスに統合"></a>
## 将 Windows 回调证据纳入 SDK 采用矩阵

本地采用矩阵保存了四条 CLAP 和 VST3 观测记录，并在移动后完成复核。跨系统分发比较会核对 Windows 提交与架构，并将通过核对的证据记录在 Windows 结果中。 [将证据纳入采用矩阵](SDK_ADOPTION.md#verify-the-windows-callback-evidence-bundle)

<a id="clapとvst3のコールバック証跡を配布検証に追加"></a>
## 在分发验证中加入 CLAP 和 VST3 回调证据

Windows Debug 分发流程新增了打包步骤，将两个探测工具、两个插件、四份测试日志及带 SHA-256 的凭据归档。新的本地构建记录了证据，并在移动证据包后完成复核。 [分发证据验证步骤](SDK_ADOPTION.md#verify-the-windows-callback-evidence-bundle)

<a id="vst3のサイドチェイン処理でコールバック内の資源使用を検証"></a>
## 验证 VST3 侧链回调的资源使用

Windows x64 参考宿主在 44.1 kHz、64 帧和 48 kHz、256 帧两种条件下各测量 512 次回调。PCM 与参考值一致，包括较短的末尾块。处理期间，共享调试 CRT 未观察到内存分配或释放，进程 I/O 计数器也没有增加。 [VST3 回调验证步骤](SDK_ADOPTION.md#observe-vst3-sidechain-callback-resources)

<a id="clapのサイドチェイン処理でコールバック内の資源使用を検証"></a>
## 验证 CLAP 侧链回调的资源使用

Windows x64 参考宿主在 44.1 kHz、64 帧和 48 kHz、256 帧两种条件下各测量 512 次回调。两种条件的 PCM 均与参考值一致，共享调试 CRT 未观察到内存分配或释放，进程 I/O 计数器也没有增加。设备处理时限单独测试。 [回调资源验证步骤](SDK_ADOPTION.md#observe-clap-sidechain-callback-resources)

<a id="441-khzでもvst3サイドチェインのマスターpcmを検証"></a>
## 在 44.1 kHz 下验证 VST3 侧链主输出 PCM

Windows x64 DAW 从 44.1 kHz 单声道素材恢复 VST3。连接、断开、撤销和新进程重开各阶段的 720 帧均与参考值在容差内一致。测试使用 Dummy Audio，并记录了采集范围与实测采样率。 [第二种采样率的验证步骤](SDK_ADOPTION.md#verify-a-master-capture-at-a-second-sample-rate)

<a id="2つ目のdawでvst3のモノ入力とプリセット復元を検証"></a>
## 在第二个 DAW 验证 VST3 单声道输入和预设恢复

使用带有相同 VST3 组件状态的单声道 OSTFP 验证预设恢复、状态回读、保存、撤销和重新打开。导入和断开是两个独立的撤销操作，并比对了保存的声像与 PCM。 [单声道输入与预设验证步骤](SDK_ADOPTION.md#prepare-a-reference-preset-and-verify-a-mono-vst3-host)

<a id="外部dawのvst3サイドチェインを保存して再検証"></a>
## 保存并复验外部 DAW 的 VST3 侧链

试验从原始 OSTFP 恢复 VST3 组件状态。连接、断开、撤销及重新打开后，状态均一致。每次离线导出和进程采集各 720 帧，均在参考容差内。 [恢复和复验 VST3](SDK_ADOPTION.md#reopen-a-native-vst3-sidechain)

<a id="実測1441024フレームのブロックでpcmを比較"></a>
## 比较实测块大小为 144 和 1,024 帧的 PCM

设置为 128 帧时实测为 144 帧，设置为 1,024 帧时实测为 1,024 帧。两种分块下的连接、断开、撤销和重新打开阶段，主输出和进程采集的各 3,000 帧都一致。 [块记录和复验](SDK_ADOPTION.md#compare-two-observed-master-block-partitions)

<a id="2つ目のdawで同じostfpのサイドチェインを復元"></a>
## 在第二个 DAW 中恢复同一 OSTFP 的侧链

试验从同一 OSTFP 恢复 CLAP 状态，并比较启用、断开、撤销和重新打开后各阶段的主输出与进程采集。每个阶段各 3,000 帧全部一致。 [按时间线位置复验的步骤](SDK_ADOPTION.md#replay-a-second-host-with-a-timeline-aligned-master-capture)

<a id="プロセス収録と音声出力先の収録を個別に検証"></a>
## 分别验证进程采集和输出端点采集

三次仅进程采集各有 3,000 帧与参考 PCM 一致。三次仅输出端点采集报告了 61 至 78 次不连续。六次试验的主输出 PCM 均一致。 [独立采集步骤](SDK_ADOPTION.md#run-the-two-observers-independently)

<a id="windowsの音声出力先を同時に観測"></a>
## 在同一次试验中采集 Windows 输出端点

新增同时采集主输出测点、目标进程和默认渲染端点的路径。六次事件驱动试验的主输出均匹配，六次端点采集均报告不连续。接下来需分别测试两个环回采集。 [输出端点采集步骤](SDK_ADOPTION.md#observe-the-shared-endpoint-in-the-same-run)

<a id="マスター出力とプロセス収録を同じ再生で照合"></a>
## 在同一次播放中比对主输出与进程捕获

六个新进程的主输出均与 OSTFP 参考一致。就绪后立即开始的三次测试仅进程采集静音。延后一秒的三次两者均一致。观测到的差异位于主输出测点之后。 [同时采集的比对步骤](SDK_ADOPTION.md#compare-the-master-tap-and-the-process-capture)

<a id="再読込後のpcm不一致をパケット時刻と照合"></a>
## 将重新打开后的 PCM 差异与数据包时钟比对

此前不一致的 75 帧位于第 1824 至 1898 帧，均变为静音。在新进程中收到就绪信号后立即播放，三次均不一致。收到信号一秒后播放，三次均一致。六份记录的连续性和时间戳错误标记均为零。 [验证数据包时钟](SDK_ADOPTION.md#compare-real-time-process-output-with-the-same-ostfp)

<a id="外部dawのリアルタイム出力をostfp参照値と照合"></a>
## 将外部 DAW 的实时输出与 OSTFP 参考值比对

在 Windows x64 的外部 DAW 中，分别采集连接、断开、撤销和在新进程中重新打开后的进程输出。将每次采集中的 3,000 帧与原始 OSTFP 计算出的参考值比较。 [采集记录和复验步骤](SDK_ADOPTION.md#compare-real-time-process-output-with-the-same-ostfp)

<a id="外部dawのネイティブ取り込みを受入マトリクスで再検証"></a>
## 通过验收矩阵复验外部 DAW 的原生导入

从原始 OSTFP 重新生成导入素材和参考 PCM。比较连接、断开、撤销和重新打开阶段的 WAV，并将每条路由观察记录绑定到 DAW 保存的项目文件和 WAV 的哈希。 [记录格式和复验步骤](SDK_ADOPTION.md#replay-the-native-host-saves)

<a id="sdkで開いたostfpから外部dawにサイドチェインを構成"></a>
## 使用 SDK 打开 OSTFP 并在外部 DAW 中重建侧链

SDK 核对原始素材和插件状态，并通过 DAW 的音频导入、状态恢复和路由 API 创建会话。侧链启用、断开、撤销和在新进程中重新打开后的 PCM，均与从原始 OSTFP 计算的参考一致。 [准备与导入步骤](SDK_ADOPTION.md#reconstruct-the-selected-sidechain-through-native-host-apis)

<a id="dawproject受信後のサイドチェインを保存記録から再検証"></a>
## 复验 DAWproject 导入后的侧链路由

采用验收矩阵保留接收宿主的路由观察记录，以及五个阶段的项目存档和 WAV。复验从原始 OSTFP 重新计算 PCM，并根据路由观察记录的哈希核对每个存档。 [证据格式和复验步骤](SDK_ADOPTION.md#replay-the-saved-dawproject-sidechain-route)

<a id="ostfpのサイドチェイン入力をdawproject経由で引き継ぎ"></a>
## 通过 DAWproject 移交 OSTFP 的侧链输入

移交时将检测输入设为静音，并在预览中记录原始路由与插件状态。Windows 上的外部 DAW 打开 DAWproject，配置检测路由并验证保存、撤销和重开。五次导出都与从 OSTFP 得到的 PCM 参考相符。 [转换与验收步骤](SDK_ADOPTION.md#hand-the-selected-sidechain-inputs-to-a-dawproject-receiver)

<a id="3形式のostfp直接試聴を保存して再検証"></a>
## 保存并复验三种格式的 OSTFP 直接试听

验收矩阵区分 CLAP、VST3 的实测 PCM 和 AU 的参考 PCM。它从原始 OSTFP 重建素材、乐谱时间和状态，再验证证据，无需可执行文件。 [保存和复验证据](SDK_ADOPTION.md#replay-retained-direct-auditions)

<a id="ostfpの直接試聴をau参照ホストへ接続"></a>
## 将 OSTFP 直接试听接入 AU 参考宿主

接收端检查 48 kHz 单声道输入、输出和检测端口，回读保存的属性列表后才发送 PCM。既有 macOS 录音中的四个样本与计算参考值一致。新的 AU 路径仍待 macOS 原生运行。 [AU 验收步骤](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="ostfpの直接試聴をvst3参照ホストへ接続"></a>
## 将 OSTFP 直接试听接入 VST3 参考宿主

在 Windows 中回读保存的状态，并通过单声道检测输入试听 48 kHz 单声道与 44.1 kHz 立体声。也试听了仅修改检测增益的版本，确认节目信号输入和插件状态得以保留。 [VST3 验收步骤](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="ostfpを直接開いてサイドチェインの試聴を準備"></a>
## 直接打开 OSTFP 并准备侧链试听

SDK 解析素材、已保存状态、检测端口和乐谱上的位置，并从内存向 CLAP 参考宿主提供数据。44.1 kHz 和 48 kHz 的三个用例与现有 PCM 逐字节一致。启用路由的素材缺失或端口不匹配均在播放前被拒绝。 [参考宿主试听步骤](SDK_ADOPTION.md#open-a-saved-native-sidechain-directly)

<a id="共有ostfp由来のdaw計測を受入マトリクスに収録"></a>
## 将共享 OSTFP 的 DAW 测量纳入验收矩阵

保存了两个 DAW 的检测输入、处理输出和录音的 PCM，以及回调时钟。证据绑定三格式参考试验所用的原始 OSTFP，移动目录后仍可复验，无需启动插件。 [保存并验证测量记录](SDK_ADOPTION.md#retain-the-projected-daw-captures-in-the-acceptance-matrix)

<a id="共有ostfp由来のサイドチェイン入力を2つのdawで計測"></a>
## 在两个 DAW 中测量源自共享 OSTFP 的侧链输入

将保存的 CLAP 输入扩展为 3,000 帧的 WAV，在两个独立 DAW 中采集回调、检测输入和输出 PCM。两次试验的处理器输出均与 DAW 单独录制的 PCM 逐字节一致。 [准备 WAV 和测量步骤](SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws)

<a id="共有ostfpを別の参照ホストで再計測して照合"></a>
## 在第二个参考宿主中复测共享 OSTFP

四个用例现在均可按原始字节重新打开并采集。验收比较核对已保存的状态和输入素材，并比较双方实际执行格式的 PCM。新增 CI 步骤核查 Windows 和 macOS 上的原生执行范围。本地验证用了两次 Windows 采集。 [宿主之间的核对步骤](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="3形式の共有サイドチェイン試験を受入マトリクスに収録"></a>
## 将三种格式的共享侧链测试纳入验收矩阵

矩阵保留共享 OSTFP 的路由、增益修改和 PCM。移动目录后仍可复验，无需加载插件。新采集的 CLAP 和 VST3 与使用既有采集结果核对的 AU 参考值分别记录。 [复验验收矩阵](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="clapvst3auで1つのサイドチェイン検出素材を共有"></a>
## CLAP、VST3 和 AU 共享一个侧链检测源

在同一 OSTFP 中核查了三种插件格式的端口。Python 和 JavaScript 确认，只调整 VST3 或 AU 的检测增益时，其他路由与已保存的插件状态保持原样，原始 OSTFP 也可以逐字节恢复。我们在 Windows 上重新采集了 CLAP 和 VST3，并将 AU 的采样值与现有的 macOS 记录进行对照。共享 OSTFP 的 AU 原生执行仍待验证。 [共享项目与复验步骤](SDK_ADOPTION.md#share-one-detector-between-clap-vst3-and-au)

<a id="clapvst3auのサイドチェイン記録を形式別に再検証"></a>
## 按格式复核 CLAP、VST3 和 AU 的侧链记录

Windows 上的 CLAP 和 VST3 参考宿主重新处理共享 OSTFP，核对 VST3 检测增益编辑和重新打开原项目后的恢复。另行复核了已有 AU 捕获的路由和 PCM。采用矩阵记录各格式的端口与绑定拒绝结果。 [捕获格式与复核步骤](SDK_ADOPTION.md#retain-sidechain-evidence-by-plug-in-format)

<a id="サイドチェイン計測アダプターをソースから再現"></a>
## 从源代码复现侧链测量适配器

用同一套源代码构建 Portable DSP 和独立标量版本，并在两个 DAW 中重新测量。回调内的检测输入和 PCM 均与预期一致；在 DAW 内单独记录的下游输出也与插件输出逐字节一致。 [参考适配器的构建与测试](SDK_ADOPTION.md#build-the-detector-adapter-from-source)

<a id="オートメーションの処理境界で検出入力を直接計測"></a>
## 在自动化边界直接测量检测输入

在两个 DAW 中各记录增益处理前后的 3,000 帧检测输入，并与 OSTFP 参考核对。项目帧 5,120 在一个 DAW 是宿主回调起点，在另一个 DAW 是 DSP 子块起点。 [记录与复核步骤](SDK_ADOPTION.md#observe-the-detector-at-an-automation-boundary)

<a id="サイドチェインのdaw記録を受入マトリクスに追加"></a>
## 将 DAW 侧链记录添加到采用矩阵

现在可以用从已保存 OSTFP 重建的检测输入和实测处理区间，复核两个 DAW 的侧链。报告记录各区间起点的源帧、预期检测样本与自动化增益。 [捕获格式与复核步骤](SDK_ADOPTION.md#retain-sidechain-playback-in-the-adoption-matrix)

<a id="保存済みゲインのdaw記録を受入マトリクスで再検証"></a>
## 在采用矩阵中复核已保存增益的 DAW 记录

保存了 3 次 48 kHz 循环和 1 次 96 kHz 离线导出，并关联 SDK 和 C ABI 版本。移动目录后，无需启动 DAW 即验证了 102 个文件。即使重新计算清单哈希，也拒绝了篡改后的 WAV、PCM、块时钟和 ABI。 [捕获格式与复核步骤](SDK_ADOPTION.md#retain-independent-daw-captures-in-the-adoption-matrix)

<a id="ブロック途中のclap位置通知でゲインとdsp状態を復元"></a>
## 在 CLAP 块内位置通知处恢复增益和 DSP 状态

参考宿主在 48 和 96 kHz 的八帧回调中发送前后跳转，PCM 与预期一致。块外事件在更改音频或 DSP 状态前被拒绝。每种采样率测量 520 次回调，共享调试 CRT 分配、释放和进程 I/O 计数均未增加。也在两个 DAW 中重新验证了宿主分块。 [复现符合性试验](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="ブロック長で割り切れないループのclap通知を検証"></a>
## 验证循环长度不是块长度整数倍时的 CLAP 通知

在 48 kHz 的 24,144 帧循环中，两个 DAW 在回绕处分割了回调，并输出了预期的增益 PCM。其中一个也通知了秒边界。验证工具区分块起点、块内事件、秒边界和缺少证据。 [复现符合性试验](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="ループ境界で保存済みゲインとdspの履歴を検証"></a>
## 验证循环边界的已保存增益和 DSP 历史

两个 DAW 以 48 kHz 播放循环，在 144、480 和 1,024 帧的块大小下各回绕两次。测得的 PCM 符合在每次跳转后恢复增益并清除滤波和延迟历史的预期。宿主在回绕时未调用 CLAP 重置。 [复现符合性试验](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="実dawの96-khz書き出しで保存済みゲインを照合"></a>
## 在 DAW 的 96 kHz 导出中验证已保存增益

Windows 上的 DAW 使用 144 和 1,024 帧的块处理源自 OSTFP 的增益阶跃。Float32 回调和 PCM24 导出均有 192,000 帧与预期一致。离线耗时和 PCM 一致性分别记录。96 kHz 硬件播放仍待验证。 [复现符合性试验](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインの音声処理でメモリー確保とioを計測"></a>
## 测量已保存增益处理中的内存分配与 I/O

Windows 参考宿主在 48 和 96 kHz 下各测量 516 次回调，并核对跳转和重置前后的 PCM。共享调试 CRT 分配、释放和进程 I/O 计数均未增加。校准成功检出分配、释放和同步读取。 [复现符合性试验](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインを再生中のシークで復元"></a>
## 播放跳转后恢复已保存的增益

在两个 DAW 中以 48 kHz 跳转到第 64,800 帧。捕获的音频与恢复已保存增益并清除滤波和延迟历史后的预期一致。一个宿主调用 CLAP 重置，另一个只改变播放位置。 [复现符合性试验](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)

<a id="保存済みゲインを2つのdawのclapコールバックで検証"></a>
## 在两个 DAW 的 CLAP 回调中验证保存的增益

以 48 kHz 在两个 DAW 中检查了保存的增益。块大小为 144、480 和 1,024 帧，滤波和延迟后的 96,000 帧立体声 PCM 均与预期一致。144 帧试验在第二块起点应用了阶跃。 [准备输入并重新验证](SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback)
