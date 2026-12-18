<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-002.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-002.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-002.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-002.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)



使用同一组八个文件验证了已发布的 OSTF 6.0.0 和开发中的 D6-113。通过已发布的 SDK 1.1.25 和开发版重新打开，确认保留了两个声部、八个小节、拍号变化和反复后的发音位置。开发版保留旧扩展，支持显式迁移并报告显示损失。

多小节休止符已改用标准区间。两个 SDK 均成功读取旧扩展并生成一致的迁移乐谱。

两个 SDK 都将两个音符之间的四个小节合并为多小节休止符，并在取消后逐字节恢复原有六小节乐谱。

两个 SDK 均在 6/8 拍的下声部写入两个附点四分休止符，播放音符保持不变。

两个 SDK 均将一个全音符拆为四个用延音线连接的四分音符，只起音一次，取消拆分后恢复原始字节。

两个 SDK 均在四分音符的三分之一和三分之二处为连结的三连音第二、第三音添加了临时记号，播放仍只起音一次。

两个 SDK 均保留了跨三个小节的一个升 F 播放音，并在后两个小节开头分别添加了圆括号和方括号提示记号。

两个 SDK 均添加了三个提示性临时记号，清除后恢复了原始乐谱字节。

两个 SDK 均为 G4 前的第二个倚音添加了升号，并保留七个播放音符。

两个 SDK 都添加了四个倚音，保留七个播放音符，生成了相同的乐谱字节。

两个 SDK 均为带力度记号的七音练习曲添加了两条连奏线和四个记号。移除后恢复了包含渐强渐弱线的原始字节。

两个 SDK 均在七个音符上重现了六个记号和两条渐强渐弱线。全部移除后恢复了原始乐谱字节。

两个 SDK 从六小节的 D.S. al Coda 乐谱中按 1、2、3、4、5、2、3、6 的顺序读取音符。移除跳转后恢复了原始字节。

两个 SDK 都从五个谱面音符中按 1、2、3、2、4、5 的顺序读取了六次起音。移除反复后恢复了原始字节。

两个 SDK 在 5/8 拍中组合了 480 tick 的弱起和 720 tick 的末小节。恢复原结尾后，乐谱字节与原始数据一致。

两个 SDK 均在 3360 tick 内重现了两个八分音符的弱起以及后续 2+3 和 3+2+2 分组。

两个 SDK 均在 9840 tick 内重现了五种拍号、41 个八分音符和 16 组符杠。

两个 SDK 均将四个十六分音符分成两对。打开归档、恢复自动分组并再次拆分后，乐谱字节与原始数据一致。

两个 SDK 在实音、降 B 调和降 E 调记谱间切换，七个演奏音符保持不变，切回降 B 调后与原始字节一致。

在调号变化处将延音线连接的升 C 改写为降 D。两个 SDK 的九个演奏音符均保持不变。

钢琴示例中的三连音和五连音在 480 tick 处对齐。将休止符改为音符后再还原，字节与原始数据一致。

两个 SDK 均复现了包含 10 个演奏音符和 3 条延音线的附点钢琴示例。切换延音线与附点写法时，演奏音符保持不变。

两个 SDK 将延音线连接的中央 C 移到上方谱表，12 个演奏音符均保持不变。还原后再次编辑得到相同的字节。

两个 SDK 均重新打开了双声部 OSTFP，修改下声部的持续音后，上声部的七个音符保持不变。

两个 SDK 保存的跨小节三和弦字节一致，已验证各音的延音线、修改三音和重新打开新建的 OSTFP。默认仍拒绝重叠的音符。

SDK 1.1.17 已正式发布。重新下载的 7 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [发布记录](../../../releases/receipts/SDK-1.1.17.json)

打开诊断现在区分外部素材 ID 重复和与内嵌素材 ID 冲突。Windows 上的 C、Python 与 JavaScript 对原因、目标及位置的判断一致，并确认保留原始 OSTFP 和已验证的乐谱。

验收测试新增同一 OSTFP 同时出现五条外部素材诊断的用例。Windows 上的三种运行时对原因、目标 ID 和位置的判断一致，并验证了拒绝旧摘要、重新打开已修正的归档以及乐谱字节保持。

当 authorizationRequired 缺失、为 false 或为数值时，打开预检会指出外部素材 ID 和清单字段。Windows 上 C、Python 和 JavaScript 对三个无效声明及以往四个恢复状态的结果一致。此变更与 SDK 1.1.17 候选版分开，在合入后进行三平台验证。

SDK 1.1.17 候选版纳入打开诊断与可选预设恢复验收。实现提交已在 Windows 和 Ubuntu 核对四种状态和 24 个已保存 Comp 用例。候选版将在三个系统上以 SDK 1.1.16 为基准重新验证分发与兼容性。

发布后的分发检查发现附属文档异常元数据存在兼容性回归。现已恢复原有的 documentId 字段，打开预检仍能定位受影响的片段。

可选外部预设交接在 C、Python 和 JavaScript 中检查缺失、摘要不匹配、恢复和撤回。Windows 的四个用例全部通过，归档和乐谱身份保持一致。

SDK 1.1.16 发布后的打开诊断修改移动了公开 API 的源码链接。已在完整检出中重新生成索引和四种语言的阅读版。首次 Ubuntu 原生验收通过。分发任务因旧 API 链接停止，将在修正提交上重新运行。

SDK 1.1.16 已正式发布。重新下载的 7 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [发布记录](../../../releases/receipts/SDK-1.1.16.json)

Windows 回放中，三种接口均阻止了两个静音字段错误用例的编辑和渲染。C 客户端保留了经过校验的乐谱概览和原始 OSTFP 归档。

Windows 交接试验通过了 24 个保留渲染用例。C、Python 和 JavaScript 对两个无效静音字段报告了相同的位置和原因。

Windows 上的 Package C 交接通过了 24 个保留渲染用例。静音字段缺失和误填字符串均能定位到 Production 字段，并保留原始归档。集成验证待开展。

已保存 Comp 的 CI 检查对比八个用例的候选列表、试听就绪状态、原始数据保留及诊断位置。检查接受了 Windows 实测报告，并拒绝了 30 个修改诊断字段的对照用例。三种操作系统上的实测结果将在合入 develop 后记录。

Windows MSVC 构建与未修改的 C 客户端通过了 22 个保留渲染用例。通道不匹配指向 Comp 引用，静音标志与已保存的选择冲突时指向片段字段。两种诊断均保留原始归档。STATUS.json 记录了验证证据和集成步骤。

无法列出保留渲染候选项时，打开预检会区分片段缺失、活动 Comp 缺失及通道无法承载选段组。Windows 上使用 C、Python 和 JavaScript 的恢复测试覆盖了 20 个保留渲染用例，并验证了原始归档保留。

参考宿主现在可以在 Windows 的 exFAT 上导出新的 OSTFP 和 WAV。已通过重新打开、并发唯一写入、保留已有文件及清理暂存文件的验证。WAV 示例通过显式指定的 Python 读取器完成保存。

打开预检省略保留渲染候选项时，会报告已保存 Take 或 Comp 的重复成员关系。使用未经修改的 C 客户端在 Windows 验证了重复引用的位置、片段 ID 和原始归档的逐字节保留。
SDK 1.1.16 候选版通过了 macOS 原生测试。汇总三个系统的结果时，四组测试归档的哈希不同，因为新增 ZIP 成员使用了主机的时间与创建平台。现已固定测试素材的元数据，将在更新后的候选提交上重新验证。

已准备 SDK 1.1.16 候选版本。使用公开的 1.1.15 软件包作为直接兼容性基准，在三个系统上验证候选提交的分发与验收。

与公开发行的 SDK 1.1.15 软件包的兼容性检查涵盖 592 个 Python 调用签名，以及跨正式版和开发版的检查点保存与恢复。根据分发 CI 的结果补充了 Score API 的翻译，并重新生成四种语言的阅读版。

三平台验收报告现在检查已保存 Comp 的保留渲染候选项身份。验证器接受了 Windows 实测报告，并拒绝了七种篡改，包括证据缺失、片段 ID 错误、原始归档身份重复及未经解码检查就允许试听。

GitHub Actions 在 Linux 和 Windows 上使用迁移位置后的 Package C SDK，通过了 OSTFP 素材恢复和已保存 Comp 检查。根据当前 SDK 声明重新生成了 API 参考，修复分发检查发现的过期条目。macOS 原生任务仍在排队。

如果已保存的选段组成员关系与静音标志一致，Package C ABI 会将活动 Comp 的输出纳入保留渲染的片段 ID。Windows 上未经修改的 SDK 1.1.15 C 客户端对活动和非活动 Comp 的结果与 Python、JavaScript 一致。出现重复归属时省略候选列表。Comp 片段和 Visit 仍由对应版本的读取器评估。

Package C ABI 的打开报告现在可标识已验证的普通片段保留渲染候选项。Windows 上使用未修改的 1.1.15 C 客户端验证了 16 个用例。已验证候选项的标识与 Python 和 JavaScript 一致，涉及选段组的用例则暂不提供候选列表。

打开检查现在会排除仅引用已静音且未选用 Comp 的保留渲染。已选用的 Comp 仍需单独检查试听条件。在 Windows 上，使用未修改的 SDK 1.1.15 C 客户端与 Python 和 JavaScript 核对了 16 个用例，其中包括已选用和未选用的 Comp。

当已保存渲染仅引用静音的普通片段时，Package C、Python 和 JavaScript 现在返回相同的试听不可用原因。未修改的 Windows SDK 1.1.15 C 客户端使用新 DLL 验证了 14 个用例和一个未静音的对照。

如果通过硬链接创建新输出失败，开发版 JavaScript CLI 会提示选择支持硬链接且可写的目标位置。Windows 测试覆盖了在 exFAT 上新建输出、输入缺失以及 NTFS 上已存在的输出，并核对了输入诊断和拒绝覆盖行为。

开发版 Python 转换器可以在 Windows 的 exFAT 上创建新文件。测试核对了输出、原始字节保留、拒绝覆盖、并发保存只有一个成功以及暂存清理。此改动未纳入 SDK 1.1.15 候选版。JavaScript CLI 输出仍要求支持硬链接。

在隔离的 Windows x64 环境中，使用 SDK 1.1.15 的 CI 分发包重放了 Linux、macOS 和 Windows 保存的 CLAP 侧链测试素材。44.1 kHz 和 48 kHz 共六个用例全部匹配，每个包含八个曲线点和八帧立体声 PCM。修改过的曲线被拒绝。

已将 SDK 1.1.15 的 CI 分发包安装在隔离的 Windows 环境中。JavaScript CLI 无法在 exFAT 上为新输出创建硬链接，同一保存操作在 NTFS 上成功。四种语言的指南已注明输出位置的要求。

通过 Windows Media Foundation 从含必需附属文档的已审查 OSTFP 读取了 48 kHz 的 30,000 帧。PCM 与 Transit 接收证据一致。附属文档标识发生变化或摘要过期时拒绝处理，并保留了现有输出。

采用矩阵会记录已审查的 OSTFP 和交接凭据的 SHA-256，并在验证时复用。Windows x64 测试将 Transit 实测记录纳入矩阵，验证了保留的全部 48 个文件，并重新得出了接收验证结果。

现在可使用事先确认的 OSTFP 和交接凭据 SHA-256 复核 Transit 实测记录。已核对保存的素材、撤销和重新打开后的位置以及左右输出声道。报告将 OSTFP 和交接凭据重放标记为验证依据。

使用 Windows x64 上的 C ABI 1、Python 和 JavaScript 检查了交给 Transit 的 DAWproject 所对应的 OSTFP。三者对必需附属文档的位置、试听的前置条件、过期审查的拒绝和原始字节保留的判定一致。C ABI 读取文档前需要进一步验证。Python 和 JavaScript 支持在已验证范围内读取。

另一次 Windows x64 测试使用 Transit 0.7.6 的空音频后端直接打开了此次导出。片段从帧范围 [12000, 42000) 移至 [0, 30000)，撤销操作恢复了原始位置，随后在新进程中重新打开了保存的工程。采样率为 48 kHz 时，保存的单声道素材与参考 PCM 完全一致。应用预期的 -3 dB 增益后，立体声导出每个声道的最大误差为 1.12e-8。

当前带必需交接凭据的 DAWproject 与两个 Windows 宿主归档收录所使用的项目在 WAV、布局和路由上一致，比较只排除 Application 版本。重新验证原收录后，确认了 48 kHz 的第 12000 至 42000 帧。

DAWproject 转换验证必需的交接凭据，并记录该文档留在源文件中。整个 ZIP 与先前输出逐字节一致，音频范围为 48 kHz 下第 12000 至 42000 帧。

SQLite 参考宿主在同一修订中保存了必需附属文档的复核与保留音频的选择。新连接匹配了 30,000 帧 PCM。撤消移除了音频选择及其复核记录并保留原件。宿主拒绝批准缺失、批准过期或预设缺失的请求。

Python 和 JavaScript 参考宿主打开同一个带必需交接凭据的 OSTFP，得到一致的 WAV、PCM 及 Tick 到帧的边界。JavaScript 还拒绝了过期的归档哈希、不同的凭据、不支持的文档角色和已有的输出路径。

当必需交接凭据与独立复核的凭据一致、且 OSTFP 通过已复核的 SHA-256 校验时，参考宿主重新评估已保存音频。获批的 WAV 一致。授权过期、内嵌凭据变化或越界请求均保留现有输出。

C、Python 和 JavaScript 现在会为必需的不透明附属文档和元数据报告文档 ID、ZIP 路径及清单中的 required 字段。三种实现均验证了可选和必需文档。参考宿主无法确认必需语义时拒绝试听，并保留输入 OSTFP 及现有 WAV。

嵌入素材长度与 sizeBytes 不符时，C、Python 和 JavaScript 返回一致的素材 ID、ZIP 路径和清单字段。长度与 SHA-256 都不符时优先报告长度。原始字节仍可保留，已验证的乐曲概览仍可读取。

C、Python 和 JavaScript 在同一个 OSTFP 上分别验证了乐曲、附属文档和素材的 SHA-256 不匹配。诊断保留 ZIP 成员路径，并通过 manifestPointer 指出清单的声明位置。三者均保留原始文件并拒绝读取整个项目。乐曲字节通过验证时，三者的乐曲概览一致。

现可通过 CMake 安装 HPSS 共享库和静态库。在 Windows x64 的 MSVC Release 构建中，独立 C 项目从移动后的安装位置找到两种库，并验证了 PCM 重建。Linux 和 macOS 的安装验证尚未完成。

两个 SDK 保存的跨小节旋律逐字节一致，已验证再次编辑和拒绝不支持的输入。

Python 离线示例支持持续音移调。将随附 WAV 中间 300 毫秒升高 300 音分后，实测为 523.28 Hz，前后 PCM 保持不变。

SDK 1.1.15 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 7 个文件的大小和 SHA-256 均一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [发布记录](../../../releases/receipts/SDK-1.1.15.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

校验嵌入乐谱的哈希后，C、Python 和 JavaScript 会检查其版本和格式。版本不匹配指向乐谱内的 /version，格式不匹配指向 /format。原归档可按原字节保留。

C、Python 和 JavaScript 参考宿主对不支持的 OSTFP 包版本和不兼容的乐谱声明给出一致的诊断。位置分别为 `/packageVersion` 和 `/score/version`。两种情况均允许保留原始归档，同时阻止读取、编辑和其他操作。

使用同一 OSTFP 对 C、Python 和 JavaScript 进行了比较。对于缺少必需预设、预设大小相同但哈希不同、审核后归档被替换以及 ZIP 损坏，诊断和原始字节保留的结果一致。恢复后，C 要求进一步验证附属文档，Python 和 JavaScript 则报告可读取该版本。

Package C ABI 1 新增同一次调用中核对 OSTFP 的已审核 SHA-256 与打开评估的入口。Windows 试验验证了 ZIP 解析前拒绝旧评估，以及匹配时维持原有报告。 参考客户端的现有选项使用已审核的打开调用。即使缺少选定素材，也会先报告批准已过期。 CI 现在在三个环境之间核对诊断和保留状态，旧版正式发布的证据仍可验证。

SDK 1.1.14 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 7 个文件的大小和 SHA-256 均一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [发布记录](../../../releases/receipts/SDK-1.1.14.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

独立的 Windows DAW 放置了已批准的恢复音频。应用和在另一个进程重新打开时的主通道录制完全一致；DAW 自身撤销操作后的输出处于静音容差内。

从宿主当前修订读取恢复音频，并按 48 kHz 和 96 kHz 的项目时钟放置。三种分块方式的 PCM 完全相同，撤销后的修订输出静音。

SQLite 参考宿主把已批准的恢复音频与项目修订绑定。播放选择和撤销记录一次保存，并拒绝并发应用或撤销前的批准。

JavaScript 参考宿主核对 Python 批准的交付，在提交前拒绝素材或输出字节发生的变化。它只创建新文件，保留已有文件。

为恢复音频和原生状态的交付添加了审批哈希。评估后接收方清单或授权素材发生变化时，保留 OSTFP 原件和现有输出，并区分必需素材缺失与评估过期。

为 SDK 1.1.13 通用化了播放回调等待关联。来自独立 Windows 进程的 44 次查询中，没有一次完全位于 89 个播放回调之内，结果记录为无可归因样本。Windows 拒绝了独立采集内核事件所需的系统分析权限。

SDK 1.1.13 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 6 个 GitHub 文件的大小和 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [发布记录](../../../releases/receipts/SDK-1.1.13.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

为同一份在播放中启用的恢复音频追加了经校准的资源计数证据。重放比对了 Transit 在 97 次已记录回调中的 88 次播放回调 PCM。播放期间 Debug CRT 分配和释放计数以及宿主进程 I/O 计数均未增加。重放拒绝了未校准对照，并在正对照中检测到了活动。

第二款 DAW 也在播放中应用了相同 OSTFP 的必需预设恢复，并在独立进程内记录恢复、撤回、重新打开和延迟启用。Transit 使用了 48 kHz 静音设备。四次测试各验证 43,000 个立体声帧。延迟对照从第 18,432 帧开始发声，随后与独立录制的离线 PCM 一致。

在独立 DAW 的主输出捕获了必需预设恢复、撤回和重新打开。Windows x64 的 48 kHz WASAPI 各捕获 43,000 个立体声帧。恢复及重新读取后，目标 30,000 帧的非零 PCM 完全一致，撤回时全区段低于静音判定上限。

第二款 DAW 拒绝直接打开同一 OSTFP，并保留当前会话。它将 SDK 准备的 DAWproject 导入为一条轨道。Windows x64 导出包含 43,000 帧，与应用 -3 dB 中置声像后的预期信号相比，最大误差约为 1.09e-8。

添加了必需预设恢复后的主输出 PCM 验证。公开版 SDK 1.1.12 复现了同样的 30,000 帧。重放通过合成对照验证，实际 DAW 捕获仍待完成。

SDK 1.1.12 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 6 个 GitHub 文件的大小和 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [发布记录](../../../releases/receipts/SDK-1.1.12.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

Package C 恢复报告和 REAPER、Transit 的已保存捕获与已发布的 SDK 1.1.11 wheel 一起打包。在独立目录中解压后进行离线验收，核对了 44 个文件并复现结果。证据中改动一个字节的对照被拒绝。

将 Package C 的预设恢复报告与 Windows x64 上 REAPER 7.86 和 Transit 0.7.6 的已保存捕获记录对照。两者均把相同的恢复 WAV 放在第 12,000 到 42,000 帧，且各自重开前后的 PCM 一致。

Package C、Python 和 JavaScript 对同一含线性自动化的 OSTFP 核对了提供、撤回和恢复必需预设三个阶段。在 Windows x64 上，撤回预设后阻止处理，恢复后生成的 30,000 帧 WAV 与首次导出逐字节一致。

分发验收新增撤回必需预设后再次执行同一离线 DSP 导出的案例。在 Windows x64 上，已安装 SDK 1.1.11 的 Python 和 JavaScript 诊断一致，确认原始 OSTFP 与先前导出的 WAV 均得以保留。

保留 WAV 的重放示例新增了 Portable DSP 预检。在 Windows x64 上，Python 与 JavaScript 在延迟、非零位置裁剪、预设恢复加线性自动化、可选外部素材四个案例中的预检和 PCM 均一致。图的采样率不符时拒绝处理，并保留已有 WAV。

Windows x64 上的 C ABI、Python 和 JavaScript 参考宿主恢复了 OSTFP 必需的预设并核对了替代 WAV。撤回预设或更改 ZIP 注释后会拒绝导出。归档发生变化时，接收端会在打开外部素材之前拒绝操作。原文件和已保存的 WAV 均保持原样。

SDK 1.1.11 已正式发布。Windows、Ubuntu 和 macOS 通过分发及原生验收，重新下载的 5 个 GitHub 文件的大小和 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [发布记录](../../../releases/receipts/SDK-1.1.11.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Portable DSP C ABI 新增压缩器检测输入和块布局的预检。调用无需传入 PCM 或句柄，即可查询被拒绝的字段及所需临时空间。

Python 和 JavaScript 新增串行 Portable DSP 的无 PCM 离线渲染预检。它与渲染共用校验，检查检测输入声道数、端口 ID 和资源上限。

使用 SDK 1.1.10 复现两个独立 DAW 的侧链录制。Python、JavaScript 和 C ABI 在 44.1 kHz 对照了 8191 帧，在 48 kHz 对照了 131069 帧。复现工具会拒绝 Python 与 JavaScript SDK 版本不一致的结果。

立体声主输入与单声道检测输入组合在两个正式发布的 SDK 1.0.0 实现中都返回 SDK.INVALID_ARGUMENT。检测输入同为立体声的对照在 1.0.0 和 1.1.10 中产生相同的 Float32 PCM。

新增 x86-64 参考测试，预先准备 CLAP 侧链输入并只测量处理回调。测试以相反顺序分别测量两轮正规数和非正规数样本，并检查 PCM 和宿主浮点模式是否恢复。

使用同一已发布二进制文件复现了 Windows CLAP 侧链性能警告。独立验证器在六次完整测试中警告一次，在六次单项测试中警告两次。拒绝时会记录二进制文件和日志的 SHA-256、退出码以及拒绝原因。

Python 和 JavaScript 的 OSTFP 打开检查 API 可接收已审核原始归档的 SHA-256。Windows x64 对照试验只更改了 ZIP 注释，得到与 Package C 相同的诊断。原始归档仍可保留，打开与素材检查被阻止。

为 JavaScript 乐器恢复参考实现添加了可重复的分发测试，使用双宿主合成数据和六个拒绝对照。已发布的 npm 包和 wheel 均通过本地重放。

SDK 1.1.10 已正式发布。Windows、macOS 和 Ubuntu 的发行与原生验收均已通过。重新从 GitHub 下载的 5 份发行文件大小与 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [发布记录](../../../releases/receipts/SDK-1.1.10.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [发行笔记](releases/SDK-1.1.10.md)

新增用于校验已保存乐器恢复的 JavaScript 参考验证器。两款独立 Windows x64 宿主的归档采集在重新打开后，与授权预设及 Python 的 PCM 观测一致。验证器拒绝已变动的 OSTFP、缺失或不匹配的素材、不同的已保存状态、重新打开后发生变化的音频，以及更换预设后仍相同的音频。

SDK 1.1.10 的上一轮候选构建通过了全部 28 个 CI 任务，但包内的安装示例仍指向 1.1.9。已修正示例，并加入 CI 检查以确认示例与实际包名一致。

Package C ABI 1 的打开预览在 scoreOverview 中返回已验证乐谱的路径、版本、曲名、PPQ 和标识。在 Windows x64 上，现有 C 客户端、Python 和 JavaScript 在必需素材缺失、不匹配和恢复时结果一致。接下来在 Linux 和 macOS 上运行 develop 的验收测试。

Python 和 JavaScript 的打开报告可在外部素材缺失时选择返回已验证的乐谱概览。它会给出乐谱路径、曲名、版本、PPQ 和哈希，并单独报告能否读取整个项目。

如果保留的渲染指向缺失的区域或使用其他音频素材的区域，Package C 会返回备用渲染 ID 和 regionIds 中的位置。仍可读取单独校验过的乐谱概览。 [恢复步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

对于保留渲染的区域引用错误和缺少 Production 校验值的情况，Python 与 JavaScript 返回与 C 相同的诊断代码、原因、文档路径、JSON Pointer 和目标 ID。

如果已保存的渲染引用 Production 中未声明的音频，C、Python 和 JavaScript 会报告 audioAssetId 的位置和渲染替代项 ID，并阻止试听。

如果已保存的渲染音频在 Production 中已声明，但缺少对应的 Manifest 绑定，C、Python 和 JavaScript 会指出 audioAssetId 的位置并阻止试听。

如果已保存的渲染引用非音频数据，或引用不存在的设备、图或来源通道，C、Python 和 JavaScript 会指出确切字段和渲染替代项 ID，并阻止试听。

对于已保存的渲染，C、Python 和 JavaScript 会指出重复 ID 第二次出现的 regionIds 元素，或结束 Tick 超出上限的 coverage 对象。

如果已保存的渲染声明为近似结果或作者声明，C、Python 和 JavaScript 会指出确切字段并要求单独审查。没有已保存区域的渲染仍可读取，但不提供试听。

查询音源恢复结果时可以指定事先审核的 OSTFP SHA-256。如果实测记录来自其他归档，则在重新验证 DAW 采集数据之前返回 SDK.STALE_ARTIFACT。

SDK 1.1.9 已正式发布。Windows、macOS 和 Ubuntu 的发行与原生验收均已通过。重新从 GitHub 下载的 5 份发行文件大小与 SHA-256 均与记录一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [发布记录](../../../releases/receipts/SDK-1.1.9.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [发行笔记](releases/SDK-1.1.9.md)

SDK 1.1.8 已正式发布。Windows、macOS 和 Ubuntu 均通过了分发和原生验收。从 GitHub 重新下载的五个发布文件的大小和 SHA-256 均与记录一致。下一步是在三个系统上核对 ZIP 成员缺失以及无备用渲染时的诊断。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [发布记录](../../../releases/receipts/SDK-1.1.8.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [发行笔记](releases/SDK-1.1.8.md)

SDK 1.1.7 已正式发布。Windows、macOS 和 Linux 均通过分发验证。重新下载了全部五个发布文件并核对了大小和 SHA-256。规范版本为 OSTF 6.0.0。候选版本锁定后单独验证的 OSTFP 打开诊断和 Portable DSP 变更已合入 develop，待在三个平台上验证合入后的分发构建。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [发布记录](../../../releases/receipts/SDK-1.1.7.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

SDK 1.1.6 已正式发布。标签指向通过 Windows、macOS 和 Linux 分发 CI 的提交。重新下载了全部 5 个发布文件，并核对了大小和 SHA-256。OSTF 规范版本为 6.0.0。Package C ABI 1 的打开预览会报告素材、乐曲和 Production 诊断，并标识原始归档。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [发布记录](../../../releases/receipts/SDK-1.1.6.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

分发 CI 记录恢复必需预设后双向重新打开过程中的首次保存、再次保存及撤销后归档。在 Windows 上，两个宿主的保存结果一致，第二次编辑后的撤销逐字节恢复了首次保存。验证器拒绝缺失一个方向、替换预设或撤销结果，以及错误的操作系统标记。 [验收步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

如果 Portable DSP 文档声明了保留的渲染音频但缺少 Production 的 SHA-256，C 会指出文档和具体位置，并阻止打开项目和试听。归档标识与已验证的乐谱概览仍可获取。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

重新生成了 Ubuntu 分发 CI 指出的六份 API 参考文件中的示例行链接。原生矩阵现在要求验证 ZIP 损坏、清单和版本声明，以及源音频与试听用备用渲染的区别。验证程序接受了 Windows 实测报告，并拒绝了 12 份被省略或改写的报告。 [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

原生验收汇总现在要求提供 JavaScript 重新打开后得到的 WAV 标识。下载的 Windows 和 Ubuntu CI 证据均记录了与 Python 预览一致的 96,044 字节输出和 SHA-256。两份报告均在缺少 JavaScript 记录、哈希不匹配或字节长度无效时遭到拒绝。 三平台汇总现在会检查三个内嵌成员缺失场景和一个重复声明场景的诊断位置及操作可用性。它接受了 Windows 的实测报告，并拒绝了十份存在缺失或篡改值的报告。 没有 Production 素材绑定时，C 打开预览会判定保存音频不可播放。Windows 上的结果与 Python 和 JavaScript 一致；包含保留音频候选的归档仍需完成播放前检查。 Windows 上的 C、Python 和 JavaScript 读取器区分了普通 WAV 输入与已保存的替代渲染。普通输入未被当作替代渲染，明确保存的 WAV 则以完全相同的字节重新打开。

Python 和 JavaScript 使用正式发布的 SDK 1.1.7 wheel 与当前开发版生成的报告重新打开同一个 OSTFP。两者核验了必需的预设和 WAV，并逐字节复现保存的 WAV。声明版本被替换的报告在导出 WAV 前被拒绝。C 验收重放现已加入 JavaScript 独立重新打开的检查。 Python 和 JavaScript 的 Tools 参考宿主在首次读取项目时执行字节上限检查。在 Windows 上，两个宿主均拒绝超限和缺失的项目，并保留工作文件及已有 SQLite 检查点。 工具提出建议期间工作文件消失或被更换时，两个宿主均拒绝预览。Windows 测试保留了并发状态，且未创建撤销记录。 Python 和 JavaScript 宿主在恢复后相互打开对方保存的 OSTFP，并预览、保存和撤销第二次编辑。Windows 上两份第二次保存的归档一致，撤销后精确恢复第一次保存的归档。 已发布的 SDK 也重新打开了两次编辑后的 OSTFP。JavaScript 1.0.0 能读取无外部素材的保存结果。JavaScript 和 Python 1.1.7 在宿主提供必需预设后也能读取恢复后的保存结果，且归档、乐谱和附件标识一致。 恢复必需预设前会核对先前评估记录的归档标识。Windows 的 CLAP 参考宿主在启动乐器前拒绝了仅修改 ZIP 注释的归档；归档和预设正确时，恢复后的 PCM 与保存前一致。 使用采集时记录的 OSTFP SHA-256 重新验证了 Transit 和 REAPER 的乐器恢复证据。两者重新打开后的 PCM 摘要均与记录一致。仅修改 ZIP 注释的归档在读取 DAW 数据前就被拒绝。

Python 和 JavaScript 现在可以在打开缺少素材或版本不受支持的 OSTFP 之前报告 Manifest 声明的包版本和乐谱版本。声明版本、已验证版本和打开判定分别报告。已从 C 盘移除 SDK 1.1.7 的五个重复验证下载文件，共 45,763,296 字节，保留已验证的正本和发布凭证。 C 现在区分不支持的包版本和不匹配的乐谱版本。Windows 上的 C、Python 和 JavaScript 均保留并拒绝打开这两种归档，且乐谱版本不匹配的诊断一致。

集成版本的分发 CI 发现 Portable DSP 的 C 示例漏打包头文件，以及 Package C 迁移重放时无法解析 Python 相对导入路径。两个修复均已在 Windows x64 本地验证。解压后的 DSP 验收包通过两项 CTest，Python 通过 75 项，JavaScript 通过 82 项。集成版本的跨平台 CI 仍待确认。 [修复前的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

打开诊断现在会指出 Production 通道数组中非对象项的位置。在 Windows x64 上，C、Python 和 JavaScript 参考宿主对同一个 OSTFP 均在 production.json 的 /channels/1 返回 SDK.INVALID_MANIFEST。原始归档标识一致，C 仍可读取已验证的乐谱概览。 当 ZIP 中缺少已声明的乐谱、伴随文档或素材时，C 打开预览会返回清单中的声明位置和目标 ID。Windows x64 上的 C、Python 和 JavaScript 参考宿主返回了相同的诊断和原始归档标识。现有的 C 素材检查仍会拒绝该归档。Linux 和 macOS 的验证尚待进行。 Windows 上的 C、Python 和 JavaScript 参考宿主验证了清单 JSON 损坏以及包和乐谱版本声明缺失的情况。它们保留了原始归档标识，阻止打开和后续操作。C 打开报告指出声明位置，原有素材检查 API 仍返回错误状态。 在 Windows 上，C、Python 和 JavaScript 返回相同的输入标识，并拒绝打开 ZIP 末尾被截断的 OSTFP。原有 C 素材检查 API 的错误状态也通过验证。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

附属文档或音频素材校验失败后，只要谱面 SHA-256 和结构验证通过，C 打开预检仍可提供谱面概要。谱面摘要或结构错误时，概要也会被阻止。完整项目打开和播放仍然被阻止。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C 参考宿主在文件不可读或超过字节上限时报告素材 ID 与输入位置。在 Windows x64 上，首个或第二个文件缺失以及文件过大三种情况下，C、Python 和 JavaScript 的诊断均一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

在 Windows x64 上，于 SDK 源码树之外构建的 C 消费者使用移位后的 SDK 安装验证了 OSTFP 原本。同一旧 C 可执行文件使用新旧两版 DLL 时，必需素材缺失与校验成功两种情况的报告均逐字节一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C 参考宿主核对已经审阅的 OSTFP SHA-256。字节一致时返回原有的打开报告。仅修改 ZIP 注释时，也会在读取所选素材前给出与 Python 相同的诊断。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTest 已加入 CLAP 收录比对和独立验证器。Windows x64 上选定的五项测试均通过。验证器在 Debug 构建中报告了一项有关次正规数输入处理耗时的警告。 [复现步骤](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

收录用 CLAP 在 48 kHz 参考宿主中运行通用 DSP 处理链，从宿主时间线第 0 帧起比对了 96,000 个立体声帧。重放命令检验波形和时间线位置。隔离启动的独立 DAW 未开始收录。 [复现步骤](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

CLAP 参考宿主查找现有增益插件的参数 ID 并发送带帧偏移的事件。在 Windows x64 上，连接宿主侧低通和延迟后，三个采样率、四种分块下的波形与共用参考一致，复位后输出为静音。 [复现步骤](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

Windows 11 x64 的 WASAPI 参考宿主使用已安装的 Debug DLL 和 C ABI 1，在 44.1、48 和 96 kHz 下各处理了 64 个数据块，PCM 均与计算结果一致。所有采样率下观测到的 Debug CRT 内存分配与释放、进程读写及其他 I/O 操作均为零。宿主在提交静音前比对 PCM。独立宿主中的长时间运行和物理输出仍需另行验证。 [复现步骤](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

外部 C 程序通过已安装的 Debug DLL，在 12 种配置中验证了共享的增益、低通和延迟素材。测试核对波形与重置结果，并观察各处理块中的 Debug CRT 分配、释放和进程 I/O。 [复现步骤](../sdk/portable-dsp/README.md#build-and-run)

C 示例作为独立项目构建，并通过公开 C ABI 验证了已安装的共享库。C 和 C++ 测试共享输入和预期值，以三种采样率和四种分块大小验证增益事件时序、立体声输出和重置后的静音。 [复现步骤](../sdk/portable-dsp/README.md#build-and-run)

预先准备的增益、单极低通和固定延迟处理链在三种采样率与四种分块大小下均与计算参考输出一致。增益变化、3 帧延迟和重置后的静音都符合参考值。处理期间未观察到 C++ 内存分配或释放。 [复现步骤](../sdk/portable-dsp/README.md#build-and-run)

SDK 1.1.7 汇总了 OSTFP 附属文档引用诊断、素材恢复时的乐曲概要读取以及保存版 WAV 的独立复现。候选版本固定测试 ZIP 的平台元数据，并重新生成 API 参考中的示例链接。 [发行笔记](releases/SDK-1.1.7.md)

必需素材缺失或哈希不匹配阻止完整打开 OSTFP 时，C API 仍可提供范围受限的乐曲概要。必需预设缺失且乐曲损坏时，报告会同时指出两个问题，并保留原始归档。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

核验必需预设后，JavaScript 参考宿主独立重新打开 Python 参考宿主使用的同一 OSTFP，并将保存版 WAV 写入另一个文件。两份 WAV 逐字节一致，验证也拒绝了被修改的试听凭据与被替换的证据文件。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 对附属文档中的乐曲文档 ID 和修订 ID 给出一致的打开诊断。过期 ID 会指出具体字段，ID 匹配且宿主提供了已核验的素材时，可通过打开检查。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 对 Portable DSP、Musical Expression 中的乐曲引用版本与 SHA-256 不匹配给出一致诊断，报告附属文档 ID、成员路径和具体字段。原始归档完整保留，C API 仍可读取乐曲概要。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 对 Musical Expression 中指向 Production 的有效引用和过期引用给出一致结果。诊断包含文档 ID、成员路径和 JSON Pointer，乐曲概要仍可查看，原始归档完整保留。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

在仅更新 ZIP 时间戳的副本上验证了已安装的 Python SDK 可以重新核对现有试听凭据，并导出相同的 WAV。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

修复 DSP 引用后，测试确认旧凭据会拒绝试听并且不会创建 WAV。使用明确审核过变更后 DSP 的凭据时，已保存的 WAV 与修复前试听结果逐字节一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C、Python 和 JavaScript 验证了在单独的 OSTFP 中修复过时的 DSP 制作文档引用、提供已授权的预设后可以重新打开。被拒绝的原始归档和所有无关的内嵌文件均逐字节保留。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

当 Portable DSP 文档引用过时的 Production SHA-256 时，C、Python 和 JavaScript 会报告 DSP 文档 ID、路径及 JSON Pointer。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

在独立于 1.1.6 候选版的开发分支中，读取器可检测制作文档引用的乐谱版本或 SHA-256 不一致。C、Python 和 JavaScript 返回相同的文档 ID、路径和 JSON Pointer。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

OSTFP 打开诊断的改进已汇总到 SDK 1.1.6 候选版。现有 C ABI 1 调用仍可使用。候选版的分发流程检查素材校验、乐谱与 Production Session 诊断以及恢复后的试听。 [发行笔记](releases/SDK-1.1.6.md)

Package C ABI 1 新增预览接口，报告声明的版本、原始数据保留能力及各操作的状态。Windows x64 上，C 与 Python 对必需预设缺失、哈希不符和校验通过的诊断一致。还验证了旧格式的乐谱概览和不受支持版本的原始数据保留。C、Python 和 JavaScript 对可选预设缺失、哈希不符和恢复时的诊断代码、素材 ID 及 JSON Pointer 一致。缺少可选预设仍可读取乐谱概览。旧 C API 的输出逐字节一致，已删除 10,376,080 字节的编译中间文件。下一步在三个操作系统的 CI 中核对。 对包含无效乐谱的 OSTFP，打开预览在校验素材后报告乐谱的实际路径及诊断。它返回原始文件的 SHA-256，并阻止保存和执行。 当内嵌乐谱、配套文档或素材的哈希与 Manifest 声明不符时，C API 也会报告该成员的路径和原始归档标识。 对 Production Session 的无效通道列表，C、Python 和 JavaScript 返回的成员路径和 JSON Pointer 也一致。C API 会单独报告乐谱概览的可读状态。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

对于同一 OSTFP 的必需预设，Package C 和 Python 在缺失、不匹配及核验通过三种情况下得出相同结果。恢复后，试听 WAV 与已审核的哈希一致。过期凭据保留了原始归档和已有 WAV。公开验收命令和三个操作系统的原生 CI 均新增了此测试。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

SDK 1.1.5 候选版整合 JavaScript 参考宿主的恢复后编辑、真实 DAW 的预设重开验证、CLAP 侧链回归测试和失败证据保留。规范保持为 OSTF 6.0.0。分发 CI 将在 Windows、macOS 和 Linux 上验证候选提交。 [发行笔记](releases/SDK-1.1.5.md)

SDK 1.1.5 已正式发布，标签指向通过三个操作系统分发 CI 的提交。重新下载了五个公开文件，并核对了大小和 SHA-256。规范版本为 OSTF 6.0.0。本次发布包含用于交换恢复后已审核编辑的参考宿主，以及预设重开和 CLAP 侧链验收测试。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [发布记录](../../../releases/receipts/SDK-1.1.5.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

SDK 1.1.4 候选版包含素材恢复后已审核的力度编辑，以及 Gain CLAP 对宿主浮点状态的恢复。规范版本为 OSTF 6.0.0。正式发布前将在三个操作系统上验证候选提交的分发。 [发行笔记](releases/SDK-1.1.4.md)

SDK 1.1.4 已正式发布，标签指向通过三个操作系统分发 CI 的提交。重新下载了五个公开文件，并核对了大小和 SHA-256。规范版本为 OSTF 6.0.0。恢复素材后的审核式编辑作为预览功能发布。删除 SDK 1.1.3 的三个已核验中间 ZIP 文件后，释放了约 58 MB 空间。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [发布记录](../../../releases/receipts/SDK-1.1.4.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

在 Windows 上，CLAP 侧链连续处理了 16 个包含次正规数的块，验证了输出、输入字节以及成功或拒绝处理时浮点模式的恢复。同一二进制通过了独立验证器的 32 项测试。单独重跑计时测试四次，得到两次通过和两次警告。CI 在警告时保留原始 JSON 和标准错误输出。 [验证步骤](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

在 Windows DAW 中保存了使用映射预设的单个音符。另一个进程重新打开项目并再次渲染。48 kHz 的 10,240 个立体声帧完全相同，与参考波形的差值最多为一个 PCM24 量化单位。保存前后，12 字节的预设状态也一致。新增验收检查仅用两个 WAV 文件即可验证重新打开的结果。 [复现步骤](SDK_ADOPTION.md#instrument-preset-map-draft)

JavaScript 和 Python 参考宿主在同一 OSTFP 上验证了素材恢复、提案交换、保存、重新打开和撤销。保存的 OSTFP 字节完全一致，两个宿主拒绝了更改后的提案以及冲突的保存或撤销。真实 DAW 中通过 JavaScript 宿主直接保存仍待验证。下一步是在三个操作系统的分发 CI 中验证此测试。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Windows 上运行的实际 DAW 在恢复素材后将已批准的力度应用于 MIDI 片段。编辑后的项目和撤销后的项目分别保存，在新进程中重新打开后，其 MIDI 字节与各自的保存状态一致。并发编辑发生后，检查拒绝了过期的撤销。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Python 参考宿主在素材恢复后接受已审核的预览，将力度编辑保存到 SQLite，重新打开后执行撤销。如果 Score 与预览不符或出现并发保存，则拒绝操作。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

在恢复必需素材后，可将与已审核 Score 相符的力度编辑暂存为 OSTFP。TypeScript 和 Python 的输出一致。验证确认了 Production 引用的更新、外部素材声明与包内素材的保留，以及重新打开的结果。 [使用步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

通过 Windows 上运行的实际 DAW 调用 Python 参考宿主，执行了五项恢复后的编辑前检查。原始归档、MIDI 事件、修订号以及撤销和重做标签均得到保留。已有的撤销和重做可以执行。在新进程中重新打开 DAW 的原生项目后，MIDI 事件仍然一致。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

现在可通过命令复现 Package C ABI 与 Tools 的素材恢复检查。Windows 测试比较了必需预设缺失、不匹配和校验通过的情况，并确认原始归档保持完整，且宿主在联系 Tool 之前停止。分发 CI 确认三个操作系统的判定一致。 [复现步骤](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

SDK 1.1.3 候选版纳入了素材恢复后的编辑范围检查，并在三个操作系统的分发 CI 中加入了重新评估测试。Windows DAW 测试在启动时扫描插件的阶段停止，尚未验证该宿主中的编辑和重新打开。 [发行笔记](releases/SDK-1.1.3.md)

SDK 1.1.3 已正式发布。发布标签指向通过三个操作系统分发 CI 验证的提交。重新下载了五个公开文件，并核对了文件大小和 SHA-256。规范版本为 OSTF 6.0.0。素材恢复后的编辑范围检查以预览功能发布。删除旧版的十个已核对的重复下载文件后，释放了约 90 MB。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [发布记录](../../../releases/receipts/SDK-1.1.3.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

已将素材恢复后的检查接入 JavaScript 和 Python 的 Tools 参考宿主。使用同一 OSTFP 比较了预设缺失、预设不匹配、校验通过、原始归档哈希过期以及文件无法读取的情况。校验通过后即可读取，编辑则等待依赖项审核。各用例均保留了原始归档、撤销记录和输出目录。下一步是在独立的实际宿主中复现重新评估。 [复现步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

保留音频的接收端现在可以使用打开时核对过的 OSTFP 哈希。哈希过期时，会在打开素材或记录之前拒绝处理。使用 SDK 1.1.1 Python 分发包通过了全部 29 项试听与恢复回归测试。发布后删除了三个重复的 CI 归档，释放了约 58 MB。

在 SDK 1.1.2 候选版本之外，可检查恢复必需素材后的 OSTFP 编辑范围。TypeScript 和 Python 的共用素材验证原始身份、缺失或哈希不符时的拒绝，以及素材核验后仍需完成的包与附属文档审查。

用必需预设恢复的替代 WAV 与 REAPER 和 Transit 保存及重新打开时的录音一致。区间为 48 kHz 下第 12000 至 42000 帧。两次回放的 WAV 哈希及渲染源身份均一致。预设缺失或被修改、OSTFP 或记录选择过期时，会返回带位置的拒绝诊断。此次复用了已有的宿主录音。

SDK 1.1.2 已正式发布。发布标签固定到在三个操作系统上通过全部 28 项分发 CI 作业的提交。已重新下载全部 5 个公开文件，并核对文件大小和 SHA-256。规范版本为 OSTF 6.0.0。后续编辑范围工作另存于独立分支。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [发布记录](../../../releases/receipts/SDK-1.1.2.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

JavaScript 和 Python 参考宿主会核验用户选定的必需预设和 WAV，并重新评估同一 OSTFP。打开素材前会核对归档哈希。共用素材覆盖文件缺失、哈希不符、恢复、撤销选择、过期的归档选择及无法读取的本地文件。试听、编辑、渲染和实时处理仍需单独检查。已使用正式发布的 SDK 1.1.0 npm 包和 wheel 复现该流程，并通过 SDK 1.0 调用形式的回归及 9 项原生 DSP 预检测试。下一步用同一素材对比原生参考读取器。 [恢复步骤](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

现有的 Windows x64 Package C ABI 参考读取器也在同一 OSTFP 上通过了 5 项素材判定，以及可选素材、重复指定和原始归档哈希的核对。分发 CI 指出的 API 参考页生成差异已修正，将在下一个候选版本中再次验证。

素材恢复流程已整理为 SDK 1.1.1 补丁候选版本，使用 OSTF 6.0.0 并保留 SDK 1.0 的稳定操作。分发验证以候选提交为准，正式发布需单独批准。 [释放笔记](releases/SDK-1.1.1.md)

SDK 1.1.1 已正式发布。发布标签固定到在三个操作系统上通过全部 28 项分发 CI 作业的提交。已重新下载全部 5 个公开文件，并核对文件大小和 SHA-256。规范版本为 OSTF 6.0.0。下一里程碑在独立分支上继续处理保留音频的交接。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [发布记录](../../../releases/receipts/SDK-1.1.1.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

正在准备 SDK 1.1.0 的过渡正式版本。所参照规范为 OSTF 6.0.0，已发布的兼容性基准为 SDK 1.0.0。候选版覆盖已验证的成果，待验证各系统的分发包及哈希后正式发布。

SDK 1.1.0 已针对 OSTF 6.0.0 正式发布。发布标签固定到通过 Windows、macOS 和 Linux 分发 CI 的提交 55fd568e7f1d。已重新下载全部 5 个公开文件，并核对文件大小和 SHA-256。独立 DAW 的 MIDI 2.0 保存与重新打开、AU 宿主的兼容范围及进一步的实时安全验证留待后续。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [发布记录](../../../releases/receipts/SDK-1.1.0.json) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

上一候选版本 `5415c1543f20` 的 CI 在两个 Tools 参考宿主上通过了相同用例。Windows DSP WAV 验证在上传产物后达到 8 分钟上限并取消，因此将作业时限设为 15 分钟。已审查 SDK 稳定性门禁发现的 6 个 API 签名差异，包括新增参数和检查结果的变化。在 `sdk/SCOPE.json` 中记录了准确的摘要值与兼容性依据。门禁的 5 项单元测试全部通过。下一步对包含此变更的提交运行分发 CI。

Windows CLAP 参考示例可从观测线程查询等待链。Transit 的互斥锁校准成功，并在 48 kHz 下验证了 201 次回调和 96000 个立体声帧。归属于回调的等待样本为零，因此等待状态仍无法判定。REAPER 的尝试没有获得可用采集。

Python 和 JavaScript 接收示例可将持续侧链采集与正在打开的 OSTFP 内的保存图绑定。普通与严格策略、原有投影、图 ID 不符、缺少 DSP 文档、压缩比改变六种情况下，完整 JSON 结果一致。压缩比改变时报告了字段位置，项目仍可读取。

已保存的 Portable DSP 压缩器图与两个独立 DAW 测得的检测输入相符。在 Windows x64 和 48 kHz 下，保存图与 C ABI 分别逐字节复现每份采集的 96000 个立体声帧。C ABI 在实测的 488 和 950 个处理块之间延续状态。迁移后结果一致，缺少 DSP 文档的对照被拒绝。其中一个宿主的现场观测仍未达到严格资源要求。

SDK 采用矩阵现可重放 MIDI 2.0 保存前和重新打开后的成对采集。使用参考宿主的实测追踪进行迁移对照，保存的 Clip File、有序 UMP 和 8000 个立体声 PCM 帧一致。重打开后的 PCM 有一个字节被改动时，验证拒绝并指出凭据中的位置。另一次运行验证了本地二进制文件。独立 DAW 保存和重新打开后成功传递事件仍待验证。

MIDI 2.0 验收示例增加了凭据校验，将保存工程、宿主程序、CLAP 二进制文件和两次采集关联起来。19 项回归测试通过，其中包括阻止文件替换和重复会话。重放确认参考宿主能够传递事件，而独立 DAW 未传递。独立 DAW 保存并重新打开后成功传递的流程仍待验证。

SDK 从同一 OSTFP 重建输入，并比较已保存的 Portable DSP 图与 REAPER 7.86 的 CLAP 侧链。在 Windows x64 和 48 kHz 下，接通、断开、撤销和重新打开各阶段的 3000 个立体声帧完全一致。采集位于设备输出之前。已验证的状态与素材交接可纳入过渡版本，发布前需固定提交并完成三种操作系统上的分发验证。

侧链 DAWproject 交接现在可以使用已保存的 Portable DSP 图计算检测器启用和静音的波形。生成的 DAWproject 与此前导入 Transit 的文件逐字节相同。导入、激活、断开检测器、撤销和重新打开的五份留存音频均与图渲染的波形一致。压缩比不一致会在导出前被拒绝，并返回已保存的字段位置。

Transit 与 REAPER 各重新处理了 96,000 帧。检测器输入及 PCM 均在容差内匹配，观测到的回调均在期限内完成。本次严格策略因 Transit 进程活动而拒绝通过。Python 与 JavaScript 读取端报告了相同的首个回调位置和计数值。

已保存图的预检现在可以核验 CLAP 端点观测。在 Windows x64 静音输出中，以 48 kHz、480 帧对每条路径测量 300 个区块。两条路径在观测范围内均未发现堆分配或 I/O。CLAP 的所有区块均按时完成，C ABI 有一个区块超时。指定不同 CLAP 模块时，预检拒绝该观测记录。

启动预检会在加载库之前拒绝无法读取的 OSTFP 或不兼容的 DSP 图。端点记录绑定到同一套 C ABI 1 二进制文件，48 kHz 通过采样率保持条件，96 kHz 因端点转换为 48 kHz 而被拒绝。两个独立宿主的 96,000 帧对照成功重放，而禁止回调资源活动的策略根据记录拒绝通过。

Python 与 TypeScript 均拒绝了将检测器系数或输入宽度设为布尔值的两个用例。Windows x64 预检加载了 C ABI 1，确认有效的保存配置匹配，并在检查端点前拒绝无效配置，返回按原始节点顺序定位的指针。

Portable DSP 离线渲染器现在可以定位无效的输入 ID、节点和连接端点。使用已保存文档中的第二个图新增八个用例，TypeScript 与 Python 返回相同的 JSON Pointer。全部 43 个用例的诊断代码、消息和成功输出的 PCM 与此前的本地发行包一致。

现已将 DAW 原生保存与重新打开的证据绑定到同一乐曲的接收测试。MultitrackStudio Lite 11.4.2 的两次导出包含相同演奏，但严格模式拒绝相对于源 UMP 的组、音高属性及事件时序差异。嵌入的 Clip File 不匹配时会报告成员路径和数据包位置。

在 CLAP 参考宿主运行 MIDI 2.0 时，改变区块划分和重新打开后 PCM 均完全一致。重放同一乐曲的 REAPER 留存记录，确认重新打开前后的 MPE 音符和 PCM 一致。MIDI 2.0 对照发现宿主未声明该能力且未投递 UMP。仅改变 UMP 目标时，会在 JSON 诊断中给出数据包位置和帧。

重新打开同一个 OSTFP，并分别通过 FluidSynth 2.6.3 和 MIDI 2.0 参考接收器渲染两条路径。在 Windows x64、48 kHz 下，重新打开后两条路径各自的 PCM 完全一致。MPE 测试中另一声部逐字节一致，MIDI 2.0 测试检测到了错误的音符索引。

新增参考示例，对包含两个同音高重叠音符的同一乐曲比较 MIDI 1.0、MPE 和 MIDI 2.0 的导出前检查。使用已安装的 SDK 时，Python 3.11.0 和 3.13.9 生成的 JSON 相同。此次检查的范围是导出前判定。

将验收 ZIP 解压到新位置后，使用随附的 wheel 重现了相同的 MIDI 诊断。重放验证了清单中的 822 个文件。

Windows 本地开发工作区通过了 npm 与 wheel 的综合分发测试。重新生成的 18 个待发布模式和规范源文件通过了检查，软件包 SHA-256 摘要也一致。正式发布评估需要针对固定的候选提交完成 Windows、Ubuntu 和 macOS 的分发测试。

多个轨道的原生恢复失败时，各轨道现可切换到已审核的替代 WAV。CLAP 参考宿主向不兼容的对照插件提交两份不同的保存状态，均被拒绝。SDK 1.0.0 逐字节复现两个 WAV，只提供一条拒绝记录时，另一轨道仍走原生路径。重复的记录和替换为其他轨道状态的记录会返回对应位置，并保留原始 OSTFP 和现有输出。将验收 ZIP 移至另一目录后可复现相同输出。

在同一双轨项目中，分别验证了试听不一致和原生状态恢复拒绝。复用试听证据时核对了原始归档和记录、预设、已审核 WAV、音符和时钟。REAPER 和 Transit 分别保存自己的项目格式，并在新进程中重新打开。四个 48 kHz PCM24 导出均与批准的 10,240 帧立体声混音完全一致。把包含 26 个文件的 ZIP 移至另一目录后复现了结果，并拒绝了重新计算哈希后的媒体引用、PCM 和原试听记录篡改。

在 REAPER 中通过直连主输出播放同一混合案例。主轨仅在还原状态与当前世代和路由匹配并及时就绪时切换到原生乐器。新进程重新打开项目后重现了该决策。迟到、未准备、旧世代和其他路由的四项对照均保留主轨 WAV。另一轨的 WAV 始终持续，48 kHz 下每次核对 30,720 个立体声帧。保留 WAV 的周期完全一致，切换周期的最大差为一个 PCM24 码值。迁移含 73 个文件的 ZIP 后复现了结果。

在 Windows x64 上使用 Transit 0.7.6 的空音频后端重复了同一混合案例，采样率为 48 kHz，每次回调 512 帧。六个案例各对照了 36,864 个立体声帧。就绪凭据迟到、缺失、属于旧代次或其他路由时，两份备用 WAV 均精确一致。首次播放和重新打开已准备的会话后，本机音源提前一帧，未经对齐的最大差值为 19,019 个 PCM24 码。比较时计入测得的偏移后，主旋律及总线的最大差值降至一个码，另一份 WAV 仍保持对齐。移动包含 69 个文件的 ZIP 后成功复验。切换的采样级对齐和物理输出尚未验证。

采集了 Transit 在首次运行、重新打开以及就绪迟到时发送给 CLAP 乐器的 MIDI 事件。乐谱的发音和消音分别位于第 25,576 和 28,651 帧，三次运行都在第 25,575 和 28,650 帧到达乐器。时间差在进入选择器前已经产生，保留备用 WAV 的对照中，乐器输出也一致。移动包含 48 个文件的 ZIP 后成功复验，校验器还拒绝了将发音位置改动一帧的记录。

恢复参考判定为要求采样级时间对齐的宿主加入可选时序检查。切换边界前若未收到同一路由、状态和代次的观测证据，则继续使用备用 WAV。遇到差异时会返回首个不同事件的位置及预期帧和实测帧。在 Transit 中，乐器状态有效但缺少合格的事前时序证据时，记录了 source-timing-unavailable，两份备用 WAV 均精确一致。下一步将比较其他采样率及块大小，并在实际宿主上验证采样级对齐的本机路径。

在 WASAPI 实际设备上执行了相同的时序检查。请求的缓冲区为 128 帧，实测回调为 480 帧。在 48 kHz 下，两份备用 WAV 在 36,864 个立体声帧内精确一致。乐器收到的发音和消音事件均提前一帧，与 512 帧的空音频后端结果相同。测量点为宿主回调，物理输出时序尚未测量。

将设备和项目均设为 44.1 kHz 后，实测 WASAPI 回调块为 441 帧。换算片段起点至乐谱发音、消音的相对时间后，预期帧分别为 25,495 和 28,320。首次播放及在另一进程中重新打开时，乐器均在这两帧收到事件。切换边界前尚无合格的时序证据，所以保留了两份备用 WAV。重新打开前后，选择器和总线的 PCM 各自逐位一致。移动包含 33 个文件的 ZIP 后成功复验，并拒绝了篡改采样率与将发音位置移动一帧的记录。

在 44.1 kHz 的 Transit 中，使用试播实测时序，在首次播放和另一进程重新打开后都于边界前确认了切换到本机乐器。参考适配器确认试播与当前项目相同，保存位置决定的标题允许变化，随后将观测到的发音和消音帧绑定到当前路由。每次对照 36,864 个立体声帧。切换后，选择器和乐器直接输出逐位一致，另一条音频路径的最大差异为 0.0625 个 PCM24 码。重新打开后，乐器、选择器和总线分别逐位一致。移动包含 66 个文件的 ZIP 后成功复验，并拒绝了篡改时序凭据代次、试播速度及备用 WAV 的记录。物理输出时序尚未测量。

通过 WASAPI 进程环回对照了切换到本机乐器前后的两个区间。收到采集就绪通知后才播放，并分别采集 44.1 kHz 和 48 kHz。首次播放及重新打开共四份录音，每份录音内两个区间的偏移一致。44.1 kHz 的最大绝对幅值差为 0.000424，48 kHz 与线性转换的参考相比为 0.003155。即使 WASAPI 未报告不连续，验证器也拒绝了区间间距发生变化的并行采集记录。移动包含 109 个文件的 ZIP 后成功复验。测量覆盖进程环回，物理输出时序尚未测量。

在 48 kHz 的 REAPER 中验证了相同的严格时序条件。试播和正式运行中，CLAP 输入的发音与消音分别位于第 25,576 和 28,651 帧。凭据有效时，首次播放和在另一个进程中重新打开后均在第 24,576 帧选择本机音源。将发音凭据移动一帧或省略凭据的两项对照均精确保留两份备用 WAV。每个案例核对了 30,720 个立体声帧。移动包含 54 个文件的 ZIP 后成功复验，并拒绝了对时序及试播项目的篡改。测量范围包括乐器和宿主回调。

REAPER 总线测量插件默认将输出静音，本次输出采集显式启用了直通。在 48 kHz WASAPI 下，首次播放和另一进程重新打开后均对照了三个播放区间及其间静音，共 24,289 个立体声帧。单独采集的进程环回与宿主 PCM 逐位一致。对宿主 PCM 应用实测的 Windows 音量后，隔离采集的设备输出最大绝对差为 8.36×10⁻¹⁰，且设备时钟连续。移动包含 71 个文件的 ZIP 后成功复验，两种采集都拒绝了对静音区间 PCM 的修改。测量覆盖数字输出，物理端口尚未测量。

现在可以用 SDK 1.0.0 和四个冻结轨原始 ZIP 一起复验 REAPER 的时序对照、REAPER 的 WASAPI 输出，以及 Transit 的进程环回。验收配置固定归档的 SHA-256 与大小，并标明记录所用的宿主、适配器和测量范围。复验器每次只临时解压一个采集 ZIP，结束时清除临时文件。Windows x64 上的复验成功复现了报告，且拒绝了归档互换和保持大小不变的单字节篡改。原始输入是本地测试记录，可能包含录制机器的路径。

为便于第三方复验，22 个保存项目改用相对媒体路径，并清除了 RPP 中录制机器专用的渲染位置。WAV 放在相对引用位置，OSTFP 与 PCM 原始字节得以保留。记录了移设前后项目和套件的 SHA-256，三项时序、音频与切换结果均一致。将含 56 个文件的 ZIP 独立解压后，用已安装的 SDK 1.0.0 复验，无需启动 DAW。向 RPP、Transit 和内嵌 OSTFP 的文本注入本地路径的对照也被拒绝。

验收示例现在会从同一个方案请求读取、保留未知数据、编辑和离线渲染。测试分别选择只读查看器以及支持保留和编辑的方案。范围受限的 48 kHz 立体声渲染需要进一步确认，而 44.1 kHz 单声道请求会被拒绝，并返回两个限制的位置。检出的源码与已安装的 SDK 1.0.0 中，Python 和 JavaScript 的四项结果均一致。规范和公共 API 保持不变。

在已安装的 Windows C ABI DLL 上验证了增益、双二阶滤波器和延迟串联。在 48 与 96 kHz 下，以 4 帧和 7 帧分块处理的 17 帧立体声输出与参考 PCM 一致。16 次处理期间，共享 Debug CRT 的分配与释放以及进程 I/O 计数的增量均为零。同步读取和堆操作的阳性对照均被检测到。

另一个线程观测了同一 Windows C ABI 处理链。五轮均以 48 kHz、128 帧每块处理 32,768 个块。115 个处理期间的采样点均未检测到等待或未知状态。每轮都检测到了已知互斥锁及其所有者，并拒绝了在处理期间插入等待的对照。采样之间的短暂等待、Windows 观察器不支持的等待类型以及 DAW 截止时间尚未验证。

验收 ZIP 现可包含 Windows 等待链测试。打包前核对原始日志和 DLL 哈希，并保留去除机器路径的观测行。离线重放会重新计算五次运行和插入等待的对照，并拒绝对日志字节、采样率、运行次数及对照等待计数的四种改动。

WASAPI 实机记录现在可分别重新计算 DSP 耗时和提交时的估计队列余量。48 kHz 输出以 44.1、48 和 96 kHz 客户端采样率各采集 300 个块。共 900 个块中无 DSP 超时、空队列或估计队列预算超时。试验提交静音，实际可听中断不在此次验证范围内。

在 Windows x64 上通过 48 kHz WASAPI 提交音频，基准试验与停顿对照各采集 250 块。基准试验的回环立体声 96,000 帧和两侧保护区完全吻合，DSP 超时和队列警告均为零。对照的队列在第 80 块耗尽，DSP 无超时，但预期脉冲处双声道均为零。由数据包时钟估计的样本时刻位于提交停顿期间。可通过 PCM 哈希复核报告。下一步是制作可迁移的验收材料。尚未测量物理输出。

验收 ZIP 包含 WASAPI 基准试验与停顿对照记录。从另一目录解压后，无需启动测试程序即可离线复现两项结果。颠倒两份记录的顺序时，打包程序在写入 ZIP 前拒绝操作。

在 48 kHz WASAPI 输出端点上，单声道侧链压缩器以 48 kHz 和 96 kHz 客户端采样率分别验证了 300 次回调。两次试验中的 DSP 超时、队列耗尽和估算队列超时均为零。PCM 在静音提交前核对。下一步是通过回环采集由侧链检测信号控制的立体声 PCM。

在 48 kHz WASAPI 上，单声道侧链压缩器的全部 96,000 个立体声帧均吻合，其中包括经检测输入衰减的脉冲以及保持原振幅的脉冲。在提交停顿对照中，队列在第 80 块耗尽，相对帧 33,120 处缺少一个脉冲。可从验收 ZIP 复核两次记录。测量范围为进程回环。

在 48 kHz 混音端点使用 44.1 kHz 客户端运行相同的侧链测试时，采样率转换被启用，第一个脉冲的振幅未通过精确比较。验收 ZIP 包含不匹配报告和 Float32 采集数据。从另一个目录复核时重现了第一处差异，并拒绝了修改差异位置的报告。

按两款 DAW 在 44.1 kHz 下实测的块边界运行 C ABI，直接与保留的 CLAP 回调样本比较。两次运行的 8,191 个立体声帧均逐位一致。交换主输入声道在第 0 帧检出，断开检测输入或将其延迟一帧均在第 1,025 帧产生首处差异。可使用验收 ZIP 和本地 C ABI 库复现比较。

Windows VST3 参考宿主在新进程中重新打开了 48 kHz 单声道和 44.1 kHz 立体声项目。四个用例覆盖原始 OSTFP 和修改检测器增益后的 OSTFP。重开前后，激活的主输入和辅助输入、主输出、渲染后的状态字节以及 720 帧 PCM 均一致。立体声试验检测到了声道互换、检测输入断开和一帧延迟。复核拒绝了辅助输入声道数或状态字节被修改的记录，也拒绝了重用进程 ID 的记录。

在独立的 VST3 DAW 中导入 44.1 kHz 的不同立体声主输入、单声道检测输入和已保存状态。随后断开推子前的检测路由，通过撤销恢复，并在新进程中重开已保存的工程。启用、撤销和重开后的 720 个立体声帧与参考宿主的实测输出完全一致。断开检测路由改变了输出。四个保存阶段的两个原生状态块都保留了原始字节。复核拒绝了篡改后的进程标识、取样位置、模块和控制器状态。

在两款独立的 VST3 DAW 中测试了同一个 OSTFP。一款使用单声道辅助输入，另一款请求立体声辅助输入。后一款使用测试模块，将第二个辅助输入留空，并在该输入收到非零样本时拒绝处理。在启用、断开、撤销和新进程重开这四个阶段，两个宿主的全部 720 个 44.1 kHz 立体声帧均逐字节一致。证据保留了各模块的标识和总线协商日志。复核拒绝了将不同模块声明为同一二进制文件的比较。

使用同一 VST3 模块采集了两个 DAW 的辅助输入。其中一个将单声道检测信号复制到第二声道，720 帧中有 360 帧非零；另一个的第二声道始终静音。测试构建接受静音或完全相同的样本。在启用、断开、撤销和新进程重开各阶段，两款宿主采集的 720 个立体声帧都逐字节一致。独立的辅助输入信号和更新哈希后的篡改采集均被拒绝。

还在关闭输入记录的情况下运行了 Windows x64 参考宿主测试。在 44.1 kHz 下，每种布局以 258 次回调处理了 32,765 帧。在 48 kHz 下，每种布局以 1,033 次回调处理了 131,069 帧。静音和复制布局均与单声道检测的 PCM 逐字节一致。处理期间调试 CRT 的分配与释放次数和进程 I/O 计数器的增量均为零。每种采样率的校准检测到一次分配、一次释放和一次同步读取。通过了 7 项 CTest 和 11 项 Python 验收重放测试。阻塞等待、实际 DAW 时限和物理输出尚待验证。

在 Windows x64 上使用同一 VST3 二进制文件，测量了两个 DAW 在 44.1 kHz 下的软件连续回放。REAPER 从第 4,096 帧开始核对了 112 次调用，Transit 从起点核对了 70 次调用。共有的 28,669 帧中，左声道输出与参考 PCM 逐字节一致。处理主体最长耗时分别为 3.3 和 10.0 微秒，均未超过块周期。在另一目录解压验收 ZIP 后复现了结果，分别篡改检测输入、播放位置和输入块边界的三个对照均被拒绝。

跟踪现在按相同回调边界记录左右声道输出。在 48 kHz 设备播放中，REAPER 和 Transit 从起点开始的 32,765 帧在两个声道上都与参考 PCM 逐字节一致。处理主体最大耗时分别为 4.4 和 3.7 微秒。44.1 kHz 软件播放共有的 28,669 帧也在两个声道上一致。含 49 个文件的 ZIP 移至另一目录后复现了结果，并拒绝右声道 PCM 被修改、截短或缺少设备记录的情况。本次采集点为插件输出，尚未验证物理输出和 DAW 整体时限。

在 48 kHz 下比较了同一次播放中的 VST3 输出和 WASAPI 进程回环。Transit 的 32,765 帧双声道样本值一致，右声道字节差异仅涉及零的符号。REAPER 主输出的左右样本值与 VST3 输出一致，但此前的进程回环信号少了 928 帧，而同时采集主输出的复测符合前 512 帧线性增益模型。两次比较区间均无数据包异常标志。将含 45 个文件的 ZIP 解压到另一位置后复现了结果。严格比较未通过 REAPER 的结果，修改进程 ID 或采集就绪时间的记录也被拒绝。

[全部记录](PROGRESS.md) · 101–200

<a id="2026-11-27--m5のdistributed-session開始停止検証"></a>
## 2026-11-27 — M5 分布式会议启动、停止验证

- 查看 Distributed Session 0.7 的启动位置、即时停止和状态调整,并在 SDK 中检查有限计划中的所有Visit 的源范围和累积Tick。从准备好的snapshot的启动和停止将与主持人认证的授权官员、原文的完整工作标识符、逐步修改、开始时的时间和位置相匹配。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。第二次Visit的开始位置、选择外的Visit的异常、开始和停止顺序、权限不一致的确认。Python 运行、TypeScript 正式测试、手表同步和播放的实验未进行。
- 接下来,我们将继续检查Visit交换和时钟的连续性。

<a id="2026-11-27--m5のdistributed-session試作スナップショット"></a>
## 2026-11-27 — M5 分布式會議試用滑雪

- 参见原始的分布式会议 0.7 的Score pin和初始状态,并添加了外部SnapShots的创建和验证到两个SDK。检查准确的Score ID,Score文件和改编ID,有限计划指定Visit和源范围。旧事件的重束或重新启动不会发生。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。例如,外部 JSON 的字符保持、Score ID 一致、不存在的 Visit 和修改值的交换拒绝。Python 运行,TypeScript 正式测试未进行。
- 接下来,将继续对有限计划的全部检查和要求权限的状态转移的试验合同。

<a id="2026-11-27--m5の採用サンプルとdistributed検討"></a>
## 2026-11-27 — M5的采购样本和分布考虑

- `examples/sdk/draft-adoption.mjs` 和 `draft_adoption_replay.py`添加了执行程序。用 TypeScript 创建相同的 SQLite 和完整的 Byte 输入从 Python 重新使用。
- 在 Node 24.19.0 的源运行中,我们确认了模型包的生成、候选人招聘、同一ID的重发、现有ZIP和候选人ZIP的兼容性。无法在本地验证Python运行时间,并且Python和SQLite的语言之间没有进行验证。TypeScript 的正式测试也没有进行。
- 分布式 Session 0.7 的Snapshot 事件的Score ID 和状态修正案进行了调查。保留旧事件的历史和新会议的明确创作在试用标准草案中列出。接下来,我们将实施新的Snapshot验证合同。

<a id="2026-11-27--m5の試作候補採用"></a>
## 2026-11-27 — M5的考验候选人招聘

- 在两SDK中,添加了明确采用差异验证的候选人的API。在现有条件检查点商店中同时保存完整的ZIP和招聘记录。将元ZIP的识别符与商店改造相结合,并将同一招聘ID的重发与元、候选和结果的识别符相结合。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。在 SQLite 确认答案损失后阅读记录,重新连接后重送,旧 ZIP 与相同 ID 的不同结果拒绝,候选人 ZIP 确认了完整的字符。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将安排招聘工作流样本和检查点的兼容性确认,并将其余的原始档案转移。

<a id="2026-11-27--m5の生成候補パッケージ差分検証"></a>
## 2026-11-27 — M5的生成候选包差异验证

- 两张SDK都添加了一些API,测试了笔记差异、Manifest的可接受变更、合作伙伴的Score/Production pin和其他Bit、资产和历史等会员身份。采用时,目前ZIP的识别子合并和原子交换条件在试用规格中列出。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。可接受的笔记变更和Production pin更新,无关的Manifest标题变更和Production本文的变更被检查。Python 运行和 TypeScript 正式测试未进行。採用操作未實施。
- 接下来,将与前ZIP识别器进行比较,并将永久商店合同转换为候选人,并在重新发送时实施行为。

<a id="2026-11-27--m5の生成候補note差分検証"></a>
## 2026-11-27 — M5的生成候选人 笔记差异验证

- 参见 Core 5.4.0 的笔记结构,并检查在 TypeScript 和 Python 测试结果中连接的 Score 的笔记差异。将前后跟踪和剪辑的结构结合起来,并在要求范围和剪辑范围内检查简单的笔记变更前后。在检查时重新使用开启前后的ZIP进行差异测试。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。同一笔记的Pitch变更 `[0,480)` 被拒绝,终点一致。 `[0,560)` 我确认,作为一个更新被发现。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将检查除了Score以外的包装差异和依赖文件的重新绑定,并确定招聘前提条件。

<a id="2026-11-27--m5の試作生成結果束縛"></a>
## 2026-11-27 — M5的测试结果被绑定

- 5.4 基于 Generative Music 1.1.0 的候选人的原创和输出背景,添加了试验结果文件和图表。在SDK中,要求、源和输出背景、对象ZIP相匹配,结果文件创建和验证。在采购前的Note差异测试中,确定了Score Tick区和变更前后范围。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。结果证实了文件的转移和要求的重新序列,原与输出的混合,同一ZIP的拒绝。Python 运行和 TypeScript 正式测试未进行。Score 差异测试和采购未实施。
- 接下来,将两个SDK添加笔记区别范围验证。

<a id="2026-11-27--m5の試作生成要求と書き込み範囲"></a>
## 2026-11-27 — M5的试用生成要求和写入范围

- 5.4 Generative Music 1.1.0 的要求 `baseContextId` 并参见半开点范围,并添加了本地试验生成要求的计划。兩個 SDK 將背景的完整字母、實質Score 的 PPQ、现有Track 1 件、指定的 Tick 範圍結束,並創造和檢查要求。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。要求的回归,背景JSON的重新序列,PPQ的交换,不存在的跟踪,Tick超越上限的拒绝确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来,执行结果文件将确认的要求的完整工作和另一个输出背景,并在招聘之前确定一个合同,以验证Score差异。

<a id="2026-11-27--m5の外部証拠束縛検証"></a>
## 2026-11-27 — M5的外部证据连接验证

- 通过 TypeScript 和 Python 接收了具有上限的外部试用文件,并添加了适当的 ZIP、Score 和任何历史识别器进行重新计算并相匹配的 API。接收时保持 JSON 工作。5.4 生成音乐 1.1.0 `baseContextId`根据写入范围、候选人的出力背景,提出了要求和结果的试用标准草案。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。使用固定例10的历史的试用ZIP,确认保持正常接收字符、ZIP、Score、历史的错误识别器、不允许的声明值、文档上限的拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,使用验证的背景进行试用生成要求,并在两SDK中进行创建和验证,具体化写入可能范围和结果识别器的合同。

<a id="2026-11-27--m5の新状態に対する生成再現性束縛"></a>
## 2026-11-27 — M5的新状态的生成和再生性束缚

- 外部试验文件 `OSTF-Draft-Evidence` `0.1.0-draft.1` 添加了部分合同和JSON计划。在SDK中计算包和Score的完整比特识别,并创建生成背景或可再生性声明。任何历史参考留在独立的标识符中,重复性初始值 `unknown` 要做。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。固定案例 10 包含历史的试用 ZIP 确认了现有和历史的识别,得分的识别,主张的初始值,不存在的历史ID的拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将从外部收到的束缚与实际工作相匹配的验证器实施到两SDK,具体化活跃要求和结果合同。

<a id="2026-11-27--m5の生成再現性の履歴証拠"></a>
## 2026-11-27 — M5的生成和再生性史证据

- 5.4.0 的Generative Music 1.1.0、Reproducibility 1.0.0 和固定例子09、10、12 已验证。保留旧背景和原始主张的历史,规定对新状态的要求和证据需要重新发布。并添加了两个SDK专门的阻碍诊断和历史项目的明确阅读API。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。固定例子10从历史中打开,并将旧Score的pin和档案识别符合并。独立的ZIP上限和不存在的历史ID的拒绝,固定例09、10、12的重新发行诊断确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将设置对新状态的背景和主张的试用文件的结构和输入合同。

<a id="2026-11-27--m5のexpression作例レポート移行"></a>
## 2026-11-27 — M5的Expression 案例报告转移

- 表达式 1.0.0 `Report` 和斯基玛 `docs/MUSICAL_EXPRESSION.md` 参见第9节,规定了不参见证据资产的案例报告的转移条件。在SDK中,您可以测试Interpretation、Mapping Lane的响应,并保持Report byte和Score的音乐数据。扩展、实施报告和证据资产的报告分别处理。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。固定案例03的案例报告和转移后分数,并确认了参见不存在的Mapping的例子阻碍诊断。Python 已添加回复例,但未执行。TypeScript 正式测试和Expression 运行未完成。
- 接下来,我们将研究Reproducibility和Generative Music的固定例子,并确定对新状态的束缚和保留原状态的证据的过渡条件。

<a id="2026-11-27--m5のdsp固定例と保存済み音声"></a>
## 2026-11-27 — M5 的 DSP 固定例子和存储的音频

- Portable DSP 1.0.0 的功能 `RenderAlternative` 并参见固定案例04、05并添加了在两SDK中保留任何操作案例文件的路径。DSP的试验转移中,连接和相关ID已被测试 `unassessed`／`authored-fixture` 保持声音连接。
- 在 Node 24.19.0 的源运行中,已有 26 个输入。固定案例04、05转换并重新阅读,并将附加文件、旧ZIP、保存选项和附加音频字符合并。Python 运行,TypeScript 正式测试,音频评估未进行。
- 下面是固定例03的Expression报告和扩展定义过渡条件,并扩大对象范围。

<a id="2026-11-27--m5のexpressionとportable-dsp移行"></a>
## 2026-11-27 — M5的Expression和Portable DSP转换

- 原始的Expression 和 Portable DSP 1.0.0 格式 `score` 和 `productionSha256` 继承了,并在两SDK进行试用1.1.0-draft.1的阅读和转换。即使在 Manifest 中依赖文件先顺序,则先确认生产的实际工作,然后改写依赖文件。
- 在 Node 24.19.0 的源运行中,已有 25 个输入。例如,从两家公司转移后将Score和Production的pin合并。标准例03发现,Expression的准确点,04是附加文件,05是DSP的准确点和附加文件阻止过渡。Python 运行、TypeScript 正式测试、真实音频比较未进行。
- 接下来,确定已识别的附加文件和存储的兰德的过渡条件,并解除固定案例的阻碍因素。

<a id="2026-11-27--m5のproduction移行"></a>
## 2026-11-27 — M5的生产转型

- 查看 Production 0.7.0 的原始图表,试用版 `0.8.0-draft.1` 我定义了。在 SDK 中更新Score 版本和 SHA-256、Production 版本、Manifest 的Production 描述,重新检查输出。AudioModel、主机扩展和可携带DSP参考的Production仍在转移。
- 在 Node 24.19.0 的源运行中,已有 25 个输入。只有生产的例子,新Score pin、Manifest的Digest和旧ZIP合并,确认了主机扩展的阻碍诊断。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将Expression 和 Portable DSP 版本和 Production 的参考引用,并以固定例子进行验证。

<a id="2026-11-27--m5の単体core移行とコンパニオン設計"></a>
## 2026-11-27 — M5的单一核心转型和合作伙伴设计

- 兩個SDK都加入了單一核心試用第一版的閱讀和轉換。Core 5.4.0 的 Song 引用可解决,如果没有 Asset 声明,则更新版本代币。原来的工作列也保持不一样。
- 5.4.0 的 `schema/ostf-production-session-0.7.schema.json`、`schema/ostf-musical-expression-1.0.schema.json`、`schema/ostf-portable-dsp-1.0.schema.json` 确认了Pin,并在转会合同草案中列出了Score、Production、依赖合作伙伴和Manifest的Digest更新顺序。
- 节点 24.19.0 `--experimental-transform-types` 并通过了两个TypeScript测试文件的25个源解决漏洞。确认了单个Score的完整字节保持,转换后重新加载,旧版本和未解决资产拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,定义Production的试用文件,并根据固定例子实施Score pin的转换在两个SDK。

<a id="2026-11-27--m5の試作ostfp移行書き出し"></a>
## 2026-11-27 — M5的试用OSTFP转写

- 5.4.0 将 Core/Manifest 1.4.0 转换为试用第一版原始包的 API 添加到两个 SDK 的转换模块。如果没有伴侣,请检查Score的参考,并更新版本和所需的链接。将原始 ZIP 存储在历史记录中,然后重新检查已写的 ZIP。
- 节点 24.19.0 `--experimental-transform-types` 并通过了两个TypeScript测试文件的25个源解决漏洞。除了滑板版的代币,Score 字符、元 ZIP、输出识别器一致,并确认了输出上限超越、必备资产缺少的拒绝。添加了Python的例子。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将单一核心的试用下载和转换添加到SDK,然后进入活跃的合作伙伴版本和pin的转换规则。

<a id="2026-11-27--m5のネイティブ試作ostfp読み込み"></a>
## 2026-11-27 — M5的原始试验OSTFP阅读

- Manifest `2.0.0-draft.1` 和Core `6.0.0-draft.1` 關於組合,兩個SDK的専用下載API,相繼承ZIP上限檢查,Score和資產的結束,歷史檢查和完整的Bit保留。5.4.0 的现有下载API需要传统版本。德拉夫特第一版 `documents` 将其限制在空序列中。
- 节点 24.19.0 `--experimental-transform-types` 并通过了两个TypeScript测试文件的25个源解决漏洞。固定案例10 包含历史的试用 ZIP 开启,确认外部 ZIP、Score、历史与原职相匹配并未宣布历史时拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,只改变得分所需的点,并将原始ZIP作为历史存储的预处理和编写引用实施到两SDK。正式发布未完成。

<a id="2026-11-27--m5の履歴manifest検証"></a>
## 2026-11-27 — M5的历史Manifest验证

- 基于 5.4.0 的 Manifest 1.4 和现有 ZIP 通道规则,6.0 试用第 1 版的历史验证 `sdk/typescript/src/native-history.ts` 和 `sdk/python/src/ostf_sdk/_native_history.py` 添加到。历史ID、预订名称和活跃通道的冲突、日程长度、`migration.sourceHistoryId` 要检查所指定的类型。ZIP和活跃会员的预检查是呼叫方的责任。
- 节点 24.19.0 `--experimental-transform-types` 并在源解决漏洞中运行了两个TypeScript测试文件,25个通过了。使用固定例10的元ZIP,确认了正确的历史,路径冲突,重复ID,参考点缺点和种类差异,成员缺点,SHA-256不一致。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将历史验证连接到原始试用包的下载,并将活跃成员的测试和工作完全保留。正式发布未完成。

<a id="2026-11-27--m5の試作移行判定と履歴バイト照合"></a>
## 2026-11-27 — M5的试验转移判定和历史工作

- `spec/6.0/NATIVE_MIGRATION_DRAFT.md` 按照第1版,TypeScript。 `sdk/typescript/src/conversion.ts`关于Python `sdk/python/src/ostf_sdk/_conversion.py` 添加了Manifest 1.4.0/Core 5.4.0的试用转换判断和单个历史成员SHA-256的长度。如果旧版本或旧包的检查未完成,将未解决依赖,所有附加文件声明报告为阻碍因素。
- 节点 24.19.0 `--experimental-transform-types` 和索斯解决。 `sdk/typescript/tests/bytes.test.mjs` 经过了16次,经过了16次。固定案例10的历史识别人和伴侣的对象外判断也在源上相匹配。Python 运行和 TypeScript 正式测试未进行。
- 接下来是历史ID一致性、活跃会员和历史之路冲突、`migration.sourceHistoryId` 参见前和类型在SDK中进行检查。原始出版和正式发布尚未完成。

<a id="2026-11-27--m5のネイティブ移行契約案"></a>
## 2026-11-27 — M5的原始转型合同

- 试用作用Score和Manifest的版本,历史区的结构,个人资料的活跃路径,Pin的更新和保留旧字段的规则。添加了机械可读版列表和历史领域的部分图表。
- 固定例10的完整ZIP识别器被用作照例。正式的原始程序,转换器,SDK的历史验证,Python运行和TypeScript正式测试都没有进行。
- 接下来,将通过SDK进行试验转移的判断和历史成员的验证。正式发布未完成。

<a id="2026-11-27--m5の単体core移行前検査"></a>
## 2026-11-27 — M5的单一核心转移前测试

- 在SDK中获得单一OSTF的旧JSON、SHA-256、版本和资产声明。5.4.0 重新使用现有 meta 数据测试和 Song 参考测试。在旧版本中,保留声明,揭示资产的未确认和参考失败。
- Node 24.19.0 的 24 个源运行已通过。在回归例中,确认了旧版Core、OSTFP的旧工作、不存在的歌曲参考、必需外部资产的缺陷。Python 也添加了相应的例子,但没有运行。TypeScript 正式测试未进行。
- 接下来,制定了处理Core、OSTFP的原始版本和历史和个人资料的束缚的过渡合同。正式发布未完成。

<a id="2026-11-27--m5のostfp移行前検査"></a>
## 2026-11-27 — M5的OSTFP转移前测试

- SDK 添加了原始档案、SHA-256 长度、宣布的个人资料资产和阻碍因素的过渡前测试。目前的Manifest 1.4.0 和 Score 5.4.0 将共享 ZIP 扩展,进行现有资产绑定测试,其余版本将返回声明列表。
- 在 Node 24.19.0 的源运行中,确认了固定例12和创建的 Manifest 1.3.0 和 Score 5.3.0 的宣言例的原比特保持和测试范围。已有23次测试。Python 运行和 TypeScript 正式构建类型测试未进行。
- 下面是单一核心的过渡前检查,以及旧版本和依赖缺陷的回归例子。6.0 的原始转换尚未定义,正式发布准备尚未完成。

<a id="2026-11-27--m4操作監査とm5互換性の根拠"></a>
## 2026-11-27 — M4操作审计和M5兼容性基础

- Generation Exchange 将所有 10 个操作与 SDK 的公开 API 相结合,并在适当文件中列出验证范围和剩余工作。固定文件的Manifest 1.3描述和5.4的标准和固定例的Manifest 1.4的差异记录到转型设计。
- 如果两SDK 都没有Job State的回复先 ID,则将Job、Dajest、Carsol 联系起来,如果明确的 ID 不一致,则将拒绝。Node 24.19.0 的 23 个源运行已通过。TypeScript 5.9.3 被拒绝访问注册表,Python 运行由于环境不足而未验证。
- 接下来,将实施M5转移前测试,记录原始字体和档案的准确组合,不符合和未解决依赖。正式发布未完成。

<a id="2026-11-27--m4の提供側ワーカー状態更新"></a>
## 2026-11-27 — M4提供侧工作者状态更新

- 兩個 SDK 將可靠的工作人員的Job State 連接到永久版本,並順序一順確定開始、進步和結束。候选人名单和取消旗帜仅限于专用操作,同一重发不会继续存储版本。
- Node 24.19.0 和内存 SQLite 的回归例子等 23 个源运行已通过。我在Python上添加了相同的标准例子,但运行环境中没有Python。TypeScript 正式测试命令 `tsc` 没有找到,就停止了。
- M4 将包含 Python 和正式建筑的确认、运输认证的执行方面确认、整个路线相互操作。接下来,我们将根据证据对M4的每个操作和M5的形式判断进行审查。正式发布未完成。

<a id="2026-11-27--m4の提供側状態照会とキャンセル"></a>
## 2026-11-27 — M4 提供方位照明及取消

- 在SDK中,主持人认证的客户、工作ID和要求的代码相匹配,以永久性状态响应。区分未来的卡索尔,取消拒绝,接收等待,重新发送,终端,原子确定初始接收的旗帜和新的顺序。
- Node 24.19.0 的 22 个源运行已通过。所有者不一致,未来的卡索尔,拒绝,永久接收,重复和版本的竞争确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来是供应方工人明确推进状态的操作,在SDK上进行验证和M4的残留工作审查。正式发布未完成。

<a id="2026-11-27--m4の提供側候補公開コミット"></a>
## 2026-11-27 — M4 提供党候选人公开委员会

- 在 SDK 中的两个,将候选人通知和结果OSTFP 放置在下一个顺序的运行工作,并将其 ID 添加到工作状态和原子保存。确认后才会公开和状态工作返回。相同的候选人重新提交,拒绝更改另一个客户,旧版本,公开顺序。
- Node 24.19.0 的 21 个源运行已通过。使用固定例子共同保存、恢复原始通知、重新发送、客户分离、旧版本和顺序变更。Python 运行和 TypeScript 正式测试未进行。
- 接下来将供应商的状态照和取消与永久状态联系起来。正式发布未完成。

<a id="2026-11-27--m4の提供側submit応答と確定保存"></a>
## 2026-11-27 — M4 提供方Submit 回复和确信保存

- 两SDK批准的Submit的接收和重新发送与共同检查点的保存相结合。已确认保存或重新阅读的保存,仅回复字符,竞争和结果不明则不会回复。
- Node 24.19.0 的 20 个源运行已通过。写入结果不明,回复损失后保存确认,旧版本的竞争,同一工作重新发送确认。Python 运行和 TypeScript 正式测试未进行。
- M4 将包含候选人公开的供应商交易、包装取消的供应商处理、实际运输和相互操作的验证。接下来,将实施候选人和Job State的确认保存。正式发布未完成。

<a id="2026-11-27--m4の提供側保存版間の遷移照合"></a>
## 2026-11-27 — M4 提供方保存版间的转移照

- 在两SDK中,将共同检查点与现行永久版本相匹配,然后用版本比较替换。保持以前的密钥、请求 ID、失效、状态损失、保存历史、候选人身份证。拒绝因非终端工作失效而删除。
- 在 Node 24.19.0 的源运行中,有 19 件已通过,并以额外的回归案例进行进展,版本竞争、回归、非终端失效、失效取消。Python 运行和 TypeScript 正式测试未进行。
- 下面将Submit 重新发送、候选人公开的回应与永久交易联系起来,审查 M4 的发布要求。正式发布未完成。

<a id="2026-11-27--m4の提供側共同チェックポイント"></a>
## 2026-11-27 — M4的供应方共同检查点

- 在 SDK 中的两者均等性图书馆,旧Submit 和要求OSTFP,Job Snapshot,候选人通知和结果OSTFP 将一个存储数据。在保存前和恢复时重新检查关节,并检测现有候选人名单和实体缺陷。以原子代替现有版本的比较存储。
- 在 Node 24.19.0 和 SQLite 中,拒绝了候选人缺席、版本竞赛、重新开放、Submit 重新发送和结果确认了 ZIP 的原始字节保持。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将与以前的永久版本进行转移照,检查失效不可逆转性和候选人的不变性。正式发布未完成。

<a id="2026-11-27--m4の提供側台帳チェックポイント"></a>
## 2026-11-27 — M4的提供侧图书检查点

- 兩個 SDK 可將供應商的平等帳存放在編輯的 JSON 字符中,並在指定名稱空間中恢復。保持终止工作密钥和请求 ID,并停止接收已设置状态损失的名称空间。
- Node 24.19.0 的源运行已通过 18 次。恢复后重新发送、名称空间不一致、失效、状态损失确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将Job Snapshot和候选人公开的证据集成到一张图书馆和一个原子储存。正式发布未完成。

<a id="2026-11-27--m4の提供側submit冪等性"></a>
## 2026-11-27 — M4 提供方 Submit 等性

- 根据固定 5.4.0 供应商规则,在服务名称空间内添加了认证的客户、密钥、请求 ID、要求和 ZIP 的完整字符识别符的本地图表。另一个密钥也采用了相同的Request ID 内容,将其连接到相同的工作政策。
- 在 Node 24.19.0 的 18 个源运行中,我们确认了重新发送时的单独位置、客户分离、密钥和 Request ID 的竞争。Python 运行和 TypeScript 正式测试未进行。
- 接下来是记录、状态、候选人公开的共同持久化以及失效、状态损失。正式发布未完成。

<a id="2026-11-27--m4のgeneration-exchange共通回帰検証"></a>
## 2026-11-27 — M4的Generation Exchange共通回归验证

- 使用固定 5.4.0 的例子 10–13 添加到两 SDK 的公开API 返回测试,并列出适当的文件输入、诊断和执行范围。正例候选人和未知的历史、等待中取消、旧回复、过去顺序的竞赛。
- 在 Node 24.19.0 的源运行中,有 17 个输入,其中包括 2 个额外的输入。Python 运行,TypeScript 正式构建型测试未进行。
- 接下来,将Generation Exchange的供应商等性和公开状态的稳定性进行重新审查,然后重新审查发布合适范围。正式发布未完成。

<a id="2026-11-27--m4の有限visitpcmフレーム時間上限"></a>
## 2026-11-27 — M4的有限Visit、PCM框架时间限制

- 兩個 SDK 將提供的最高限度與有限Visit 區域和連結整數 PCM WAV 框範圍相匹配。在 Visit 中,将范围投向源区,并使用每个区域的原节奏。在 PCM 中,以确认的样品率准确比较。
- 在 Node 24.19.0 中,我们确认了Visit、Visit 以外的范围、PCM 的界限和甲状数据不一致。Python 运行和 TypeScript 正式测试未进行。
- 下面是将Generation Exchange诊断的合适表连接,以及可重启的两SDK的验证例子。正式发布未完成。

<a id="2026-11-27--m4の可変テンポとoffer上限"></a>
## 2026-11-27 — M4的可变速度和优惠上限

- 在 SDK 中,重复使用现有 tempo 地图分析,并以每个 tempo 点分配原来的Score 的整个项目或单个源标区。将秒数合并为合理数量,并与有限的正限相匹配。
- 在 Node 24.19.0 中,确认了创建的整体例子、区域间的速度转换、小数字上限、开始位置的速度未定义的情况。Python 运行和 TypeScript 正式测试未进行。
- 下面是有限Visit和PCM框的时间限制,连接到合适表。正式发布未完成。

<a id="2026-11-27--m4のoffer言語時間上限個別機能"></a>
## 2026-11-27 — M4的提供语言、时间限制、个别功能

- 兩個 SDK 都包含明確的語言、可確定根據的一定速度的來源時間範圍、自定義限制的功能ID。区分信息不足与明显不符合,如果有未确认的必需条件,则也反映了报价状态。
- 在 Node 24.19.0 中,确认了固定例13的语言未声明和创建例的语言标签、时间限界、多速未确认、自定义限制的证据不足。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将多个速度、有限Visit和框架的时间基础,连接到匹配表。正式发布未完成。

<a id="2026-11-27--m4のcapabilityリソース照合"></a>
## 2026-11-27 — M4的可用性资源

- 按照固定 5.4.0 Generation Exchange 1.1 的定义,将广告能力设置和环境 ID 与响应的资产声明相匹配。選擇時與凍結Submit的宣言、OSTFP結合相比,即使路由器變更,工作識別子與類型相匹配,就接受。
- 在 Node 24.19.0 中,确认了固定例子广告和创建例子的广告声明缺乏、局部连接缺乏、路由器变更、长度冲突。Python 运行和 TypeScript 正式测试未进行。
- 接下来,检查语言、长度、功能的其他报价限制和未确认的处理。正式发布未完成。

<a id="2026-11-27--m4の単一offerと要求機能の照合"></a>
## 2026-11-27 — M4的单一提供与要求功能相匹配

- 根据固定 5.4.0 Generative Music 1.1 报价声明,两SDK 都符合条件输入、输出类型、粒度、准确音频格式、编辑条件和功能版本、限制类型选择的单一报价。要区分必然与希望的不一致。
- 在 Node 24.19.0 中,确认了固定例13的正常系统与创建例的条件输入、音频格式和编辑功能版的不一致性,希望限制的不一致性。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将继续对 Capability 答案的 Asset 声明和 Submit 的合并、语言、长度和个别功能限制进行检查。正式发布未完成。

<a id="2026-11-27--m4の診断通知とクライアント履歴"></a>
## 2026-11-27 — M4的诊断通知和客户历史

- 固定 5.4.0 Generation Exchange 1.1 的诊断通知在 SDK 中阅读,并将提交的请求,工作,回复和诊断代码相匹配。在本地客户端API中,将历史和诊断集成起来,保持原始通知字段和当前状态。
- 在 Node 24.19.0 确认了固定案例 13 的独立诊断、保持现状、原职、不一致工作和未知代码的拒绝。Python 运行和 TypeScript 正式测试未进行。
- 下面是对一个报价的必需输出、条件输入、编辑要求和限制验证。正式发布未完成。

<a id="2026-11-27--m4のcapability問い合わせとoffer照合"></a>
## 2026-11-27 — M4的能力查询与报价

- 将固定 5.4.0 Generation Exchange 1.1 的 Capability 消息与 SDK 相结合,以比较 Submit 的冷冻 Capability 与广告值,以及选择Offer 的操作、输出模式和候选人数量。与过滤器的反应缺陷被视为未确认。
- 在 Node 24.19.0 中,确认了固定例13的广告和选择Offer,完整的过滤答案缺乏,能力变更,答案前不一致。Python 运行和 TypeScript 正式测试未进行。
- 下面是诊断信息和保留历史的客户集成,提供的必需功能检查。正式发布未完成。

<a id="2026-11-27--m4のgeneration-exchange保持履歴"></a>
## 2026-11-27 — M4的Generation Exchange保存历史

- 在两个SDK中,将存储的Job Snapshot与顺序号相结合,并收集相同的重送。缺点保持,同一顺序的竞争,同一阶段的进展落后,检查候选人的公开顺序,并返回不符合资产工作的候选人ID。
- 在 Node 24.19.0 中,确认了固定案例13的顺序差异、缺点历史和候选人、重送集合、过去顺序的竞争和其他阶段的进展后退。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将实现 Capability Request 答案和报价。正式发布未完成。

<a id="2026-11-27--m4のキャンセル応答と終端競合"></a>
## 2026-11-27 — M4的取消回复和终端竞赛

- 按照固定 5.4.0 Generation Exchange 1.1 将取消答案与原始请求和工作相匹配。处理等待,完成,拒绝返回的截图,并分享Job State当前顺序的比较。
- 在 Node 24.19.0 中,确认了固定案例13的早期和晚期取消和等待后终止、重送、旧回复、缺乏诊断的拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将检查与保留的过去状态的顺序竞争、进展和候选人公开的历史。正式发布未完成。

<a id="2026-11-27--m4のポーリングと進捗"></a>
## 2026-11-27 — M4的波林和进展

- 按照固定 5.4.0 Generation Exchange 1.1 相匹配,在 SDK 和 Status Request 和 Job State 响应要求的 ID 工作日程表。在同一进展阶段保持单位和总量,拒绝完成量退缩。
- 在 Node 24.19.0 中,确认了固定案例13的冲动、回应点不一致、创建案例的进展落后、阶段转换、总量过剩。Python 运行和 TypeScript 正式测试未进行。
- 下面是取消回复和终端比赛,保持过去的Snapshot比赛。正式发布未完成。

<a id="2026-11-27--m4の候補公開とjob-state照合"></a>
## 2026-11-27 — M4的候选人和Job State

- 符合固定 5.4.0 Generation Exchange 的候选人公开规则,在 SDK 中的候选人均符合工作和要求、公开顺序和候选人名单。如果候选人提前到达,则将等待状态。返送时,将候选人 JSON 与结果的工作识别器进行比较,并允许单独的路由器进行同一工作。
- 在 Node 24.19.0 中,确认了固定案例13的前提候选人、后续状态、路由器变更、公开顺序变更拒绝、候选人名单缺席。Python 运行和 TypeScript 正式测试未进行。
- 接下来是对波林、取消、进展和过去顺序的竞争测试。正式发布未完成。

<a id="2026-11-27--m4のsubmissionとjob-state"></a>
## 2026-11-27 — M4的Submission和Job State

- 固定 5.4.0 Generation Exchange 1.1 `Submission` 和 `JobSnapshot` 随后,在 SDK 中的两个答案将与 Submit、Request Diagest、Option Capability 和 Offer 相匹配。Job State 保持最高的到达顺序,区分旧的交付、同一重送、竞争和终端后更新。
- 在 Node 24.19.0 中,确认了固定案例13的初步接收、状态进展、旧交付、相同内容重送、终端变更拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将候选人通知的ID和公开顺序与Job State相匹配,并处理波林、取消、进展和过去顺序的竞争。正式发布未完成。

<a id="2026-11-27--m4の生成候補validator診断"></a>
## 2026-11-27 — M4的生成候选人Validator诊断

- 兩個SDK,可以從合計的候選人獲得必須的出力、背景、資源、選擇、覆蓋和音訊和評分依賴的診斷。提交未回应或未确认的范围作为警告,并保留候选人的前工作和创作者的证据。
- 在 Node 24.19.0 中,确认了固定案例13名候选人和由创建数据组成的7种诊断和预算保留。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将Submit和候选人联系到Submission、Job State和顺序号码的验证。正式发布未完成。

<a id="2026-11-27--m4のscoreaudio双方向依存"></a>
## 2026-11-27 — M4的Score和Audio双向依赖

- 在SDK上,从Score侧的模型参考中获得的Audio也适用依赖测试。每个候选人输出都将保持已验证的ID和Audio记录,如果双方的参考继续相互作用,则仅处理新参考。
- 在 Node 24.19.0 创建的例子中,模型和音频相互作用的循环和下流的参考先缺被确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将依赖和必需输出测试结果与Generation Exchange验证诊断相结合,并保持候选人和创作者的证据。正式发布未完成。

<a id="2026-11-27--m4のaudio-model識別子証拠"></a>
## 2026-11-27 — M4的音频模型身份证

- 固定 5.4.0 Audio Model 1.0 的 Source、Render 和 Engine 跟随,在 SDK 中的资产、输入、设置、Score 声明 SHA-256 与同一背景的验证的 Manifest 识别符相匹配。Render 的音频输入也符合 Source 的声明。
- 在 Node 24.19.0 创建的例子中,确认了正常的 Pin、旧的 Score 和数据输入、源与输入不一致、与不同的文档相关的设置。Python 运行和 TypeScript 正式测试未进行。
- 接下来,从Score返回Audio依赖的循环应对测试。正式发布未完成。

<a id="2026-11-27--m4のaudio-model横断参照"></a>
## 2026-11-27 — M4的音频模型交叉参见

- 固定 5.4.0 Audio Model 1.0 `Object.relatedEntities` 和 `musicalObjectId` 将其连接到既存的EntityRef解决方案中的SDK。在输出背景中记录参考先域,跟踪音频的重新参考和到达的模型和笔记依赖。
- 在 Node 24.19.0 创建的例子中,从 Audio 到 通过 Model 的解决方案, Notation 缺陷和 Audio 类型参考循环确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将处理Audio Asset Render 设置的数据证据,以及从Score 侧到Audio 的路径。正式发布未完成。

<a id="2026-11-27--m4のnotation入れ子依存"></a>
## 2026-11-27 — M4的Notation入子依赖

- 固定 5.4.0 Notation 1.0.0 的 Scope 内参见,并在 SDK 中的两者都将装饰声音、非字符工具、螺旋导航、和谐、属性工具、文档的参见与性能计划相匹配。注入者的参考位置记录依赖结果。
- 在 Node 24.19.0 中,我们确认了创建的例子安卡、装饰音、缺失的工具、核心的和谐和性能计划的解决方案。Python 运行和 TypeScript 正式测试未进行。
- 下面是关于Audio的剩余证据和个人资料过渡参考。正式发布未完成。

<a id="2026-11-27--m4のmodelnotation推移依存"></a>
## 2026-11-27 — M4的模型、Notation 流动依赖

- 按照固定 5.4.0 Musical Model 和 Notation 1.0.0 的定义,跟随 SDK 选择的 Model 和 Notation 实体的主要参考。将模型参考的解决结果与现场位置一起返回,在循环中不重新检查已测试的实体。
- 在 Node 24.19.0 创建的例子中,从 Notation 到 Model 和 Core 进行了多段参见、参见前缺点、个人资料循环。Python 运行和 TypeScript 正式测试未进行。
- 接下来,我们将处理其余的输入者Notation参考和Audio的证据和类型参考。正式发布未完成。

<a id="2026-11-27--m4のaudio-model操作と入れ子依存"></a>
## 2026-11-27 — M4的音频模型操作与输入器依赖

- 符合固定 5.4.0 Audio Model 1.0 的定义,在 Edit Plan 中跟踪两 SDK 中的操作、波形、分析和兰德的输入参照。操作 ID 仅限于所有权计划,并在测试结果中留下所有者和实际领域位置。
- 在 Node 24.19.0 的创建例子中,确认了同名操作的分离、波形向源和资产的解决方案以及无关的操作参数。Python 运行和 TypeScript 正式测试未进行。
- 下面是关于Model·Notation的依赖,以及其余的Audio证据和类型参考。正式发布未完成。

<a id="2026-11-27--m4のaudio-model推移依存"></a>
## 2026-11-27 — M4的音频模型依赖

- 跟随固定 5.4.0 的 Audio Model 1.0,从两个 SDK 所选择的 Audio 实体直接到已知的字段,检查 Production 资产的连接。不解决与不束缚分开,循环的参考点只检查一次。
- 在 Node 24.19.0 中,创建的例子从Render到Edit Plan、Source、Asset的参考,确认了缺失区域、未束缚资产和循环时的重复防止。Python 运行和 TypeScript 正式测试未进行。
- 下面是处理Audio Model的输入字段和选择操作,Model·Notation的流动依赖。正式发布未完成。

<a id="2026-11-27--m4の制約継続状態選択エンジン参照"></a>
## 2026-11-27 — M4的限制、连续状态、选择发动机参见

- 固定 5.4.0 Generative Music 1.1 `Constraint`、`Continuity`、`ContinuityResult`、`EngineIdentity` 沿着,在两个SDK的限制参数,连续状态,选择引擎设置和环境的明确资源相匹配。将点数的起点记录为申请、候选和合作伙伴。
- 在 Node 24.19.0 创建的例子中,确认了连接、无连接、未宣言、未选择发动机排除、候选人的持续状态和指标的起点。Python 运行和 TypeScript 正式测试未进行。
- 接下来,检查模型、笔记和音频实体的流动依赖。正式发布未完成。

<a id="2026-11-27--m4の生成リソース参照照合"></a>
## 2026-11-27 — M4的生成资源参见

- 符合固定 5.4.0 Generative Music 1.1 的要求,两SDK 都符合要求的条件输入和播放性指定,以及候选人的输出、评估和编辑能力的明确资源参考。保持参考点,区分未宣和未束缚,并在被束缚时返回资产工作。
- 在 Node 24.19.0 固定例 13 的 2 个输出资产具有相同的比特识别,并确认创建例的未宣言、未束缚。Python 运行和 TypeScript 正式测试未进行。
- 下面是处理其余的资源项目,如连续条件,Model、Notation、Audio的流动依赖。正式发布未完成。

<a id="2026-11-27--m4のsubmit-pcmフレーム点アンカー"></a>
## 2026-11-27 — M4 Submit PCM 框点安卡

- 固定 5.4.0 Generative Music 的时间和编辑界限 `SourceFrameRange` 沿着,在两个SDK中插入/继续写作对象指定的全数PCM WAV的框点相匹配。解决标准中的Production Asset和PCM meta数据,并检查包含资产终端的边界。
- 在 Node 24.19.0 创建的例子中,结局,输出选择点拒绝,范围之外,资产的数据不一致,切断和不一致操作确认。Python 运行和 TypeScript 正式测试未进行。
- 接下来,检查了明确的生成资源和从选择实体的流动依赖。正式发布未完成。

<a id="2026-11-27--m4のmodelnotationaudioエンティティ参照"></a>
## 2026-11-27 — M4的模型、笔记和音频实体

- 按照固定 5.4.0 的音乐模型、笔记和音频模型的参考表,在输出背景中的Score 和Production 1.0.0 个人资料中解决EntityRef。区分 Notation 文档中的 ID 重复和 Audio 操作的 Edit Plan 中 ID 重复。
- 在 Node 24.19.0 中创建的模型路径和对象,Notation的所有者和异类ID重复,Audio操作的所有者和重复,未兼容的版本确认。所有类型的插件运行、Python运行和TypeScript正式测试都没有进行。
- 接下来,我们将从参考先的转移依赖和PCM框点指定。正式发布未完成。

<a id="2026-11-27--m4のcore所有者とproductionエンティティ参照"></a>
## 2026-11-27 — M4的核心所有者和生产实体参见

- 固定 5.4.0 的音乐模型参考表和每个图表,并在SDK 中的候选人选择的核心和生产的响应表扩展。对于Clip、Note、MIDI Event、Vocal Performance、Visit,所有者会被关联,并且不会由所有者保存重复ID。生产在输出背景下使用合作伙伴。
- 在 Node 24.19.0 中,确认了创建的例子Clip Notes、Lyric Voice、Production Asset、不一致的所有者、重复的 Notes和Production缺陷。所有类型的兼容表的运行、Python运行和TypeScript型测试都没有进行。
- 下面是关于Model、Notation、Audio的参考类型和流动依赖。正式发布未完成。

<a id="2026-11-27--m4のsubmit点アンカー"></a>
## 2026-11-27 — M4的Submit点安卡

- 按固定 5.4.0 的Generative Music Scope 和时间和编辑界限列出 0 个候选点,在 SDK 两者中。insert/continue 的写入对象符合标准背景中的源tick/performance tick 点。阅读、保护范围和不同操作点将未解决。
- 在 Node 24.19.0 中,确认了固定例11和创建例的源端、跨界、Visit内、操作、范围的角色和背景ID。Python 运行和 TypeScript 正式测试未进行。
- 下面是处理框点,额外的EntityRef,流动依赖。正式发布未完成。

<a id="2026-11-27--m4の生成候補のpcmフレーム範囲"></a>
## 2026-11-27 — M4的生成候选人的PCM框范围

- 固定 5.4.0 Generative Music 1.1 `SourceFrameRange` 按照Production Session 0.7的资产声明,解决逻辑audioSource在两个SDK,并将从RIFF/WAVE的全数PCM数据计算的框架数量,频道数量,样品率和范围。
- 在 Node 24.19.0 创建的例子中,确认了框架数量、对象连接、声明不一致、跨界、切断的 RIFF 的不符合判断。Python 运行和 TypeScript 正式测试未进行。
- 接下来是对 insert/continue 的点指定、额外的实体类型、流动依赖、PCM WAV 以外的处理。正式发布未完成。

<a id="2026-11-27--m4の生成候補の時間範囲"></a>
## 2026-11-27 — M4的生成候选人的时间范围

- 按照固定 5.4.0 的 Generative Music 1.1 范围定义和 Performance Plan 的 Visit 连接,在 SDK 中将源标签的半开放间隔与特定 Visit 中的全球性能标签区域相匹配。在卡布莱奇中保持时间域和计划访问。
- 使用 Node 24.19.0 创建的范围例子,确认源界限、序列和顺序不同的Visit、边界周围范围、点和框架的不符合判断。Python 运行和 TypeScript 正式测试未进行。
- 下面是对资产的解码框、insert/continue 点、额外的实体类型和流动依赖。正式发布未完成。

<a id="2026-11-27--m4の生成候補のcoreエンティティ参照"></a>
## 2026-11-27 — M4的生成候选人核心实体参见

- 固定 5.4.0 的共用方案 `EntityRef` 沿着,在两个SDK的候选人没有所有者将Core Track和Section与稳定的ID合并。区分缺乏、重复和不响应的参考,在覆盖的集合比较中,将其视为与另一个标识符。
- 在 Node 24.19.0 中,重新验证了固定例13的现有指示路径,并将对固定例12的输出扫描截图创建的Track 部分参考、缺失ID和未响应的所有者相匹配。Python 运行和 TypeScript 正式测试未进行。
- 下面是指定的时间域、额外的实体类型、流动依赖。正式发布未完成。

<a id="2026-11-27--m4の生成候補カバレッジ照合"></a>
## 2026-11-27 — M4的生成候选人卡巴雷奇照

- 固定 5.4.0 Generative Music 1.1 `Coverage` 随之而来,在两个SDK,检查完整的覆盖声明的粒子度和差距,并解决和比较实际的输出选择,对象集,覆盖集。目前的比较对象是与整个项目完全相匹配的JSON Pointer集。
- 在 Node 24.19.0 中,固定例13的Expression 和 Portable DSP 声明相匹配,并确认候选人和Submit 的标准背景一致。随后添加的粒子类型检查、Python运行和TypeScript正式测试未进行。
- 下面是EntityRef、明确时间域、指标的包含关系和流动依赖。正式发布未完成。

<a id="2026-11-27--m4のsubmit基準コンテキスト"></a>
## 2026-11-27 — M4的Submit标准背景

- 固定 5.4.0 `GENERATION_INTEGRATION.md` 按照第5条、第9条,在两SDK上解决Submit的保存要求、选择能力和报价、标准背景,并与父母相匹配活跃音乐状态。候选人的标准也符合,与Submit的标准进行比较。
- 在 Node 24.19.0 的固定例子 10–13 确认了 Submit 和候选人各自的活跃状态和输出选择。添加的标准之间的比较,Python运行,TypeScript类型测试未被验证。
- 接下来,检查输出覆盖、实体、时间域和流动依赖。正式发布未完成。

<a id="2026-11-27--m4のアクティブコンテキスト照合"></a>
## 2026-11-27 — M4的活跃背景

- 固定 5.4.0 `GENERATION_INTEGRATION.md` 按照第5条,在SDK中,将结果项目与活跃背景的Score、Production、Expression、Portable DSP文件与每个文件的逻辑资产连接进行比较。ZIP 不依赖于内部通道或资产的存储ID,并将声明黑客和资产代码相匹配。
- 在 Node 24.19.0 中,确认了固定候选例12和通知例13的确认案例。后续的外部资产未经认可、不合格、Python 运行和 TypeScript 测试未被验证。
- 接下来,将输出覆盖、实体和明确时间域结合起来,并扩展Submit和推移依赖的测试。正式发布未完成。

<a id="2026-11-27--m4の生成候補出力選択"></a>
## 2026-11-27 — M4的生成候选人出力选择

- 固定 5.4.0 Generative Music 1.1 `CandidateOutput` 和 `PointerSelection` 随之而来,在两个SDK中满足输出要求ID,解决输出背景中的文档和JSON Pointer。申请人未出席的必需ID和未回应的选项形式可获得。
- 在 Node 24.19.0 中解决了固定例13的Expression 和 Portable DSP 的路径,并确认了两个必需 ID 的出现。已有15次测试。正式的TypeScript型测试和Python运行尚未进行。
- 接下来,将活跃的背景与父母的音乐状态相结合,进行覆盖、实体和时间范围的验证。正式发布未完成。

<a id="2026-11-27--m4のgeneration-exchange内包コンテキスト"></a>
## 2026-11-27 — M4的Generation Exchange包内背景

- 固定 5.4.0 `GENERATION_INTEGRATION.md` 第5节 和Generative Music 1.1 `Context` 随之而来,在两个SDK开放候选人的标准和输出OSTFP,并将内部Score和Production宣言的哈什合并。检测已知未解决的参考、外部资产、必需的未知文件和原始生成及重复历史。
- 在 Node 24.19.0 的源运行中,我们阅读了固定例 12 的两个背景,并确认了原比特的一致性,以及将被检测到的资源参考的解决方案。Python 运行,TypeScript 正式构建和类型测试未进行。
- 接下来是输出选择和要求输出的结合,以及与父母项目的音乐状态比较,包括Expression、Portable DSP和相关资产。整个依赖关系的验证和正式发布准备尚未完成。

<a id="2026-11-27--m4のgeneration-exchange候補通知"></a>
## 2026-11-27 — M4的Generation Exchange候选人通知

- 兩個 SDK 固定 5.4.0 Generation Exchange 1.1 `CandidatePublication` 与指定工作相关的Submit。结果是ZIP的Generative Music 1.1合作伙伴应对候选人和要求,以解决标准和输出背景的资产负担。
- 在 Node 24.19.0 使用固定例子 10–13 确认候选人合并,解决两个背景,不同工作和改变候选人的拒绝。模型测试和Python运行未完成。
- 接下来,读到背景中的OSTFP,并将分数和生产的识别符、输出选择和转换依赖合并。正式发布未完成。

<a id="2026-11-27--m4のgeneration-exchange-submit要求照合"></a>
## 2026-11-27 — M4的Generation Exchange 提交要求

- 固定 5.4.0 `schema/ostf-generation-exchange-1.1.schema.json` 是的 `Submit` 基于,在SDK的复制上限,要求的字符识别器,与线要求的JSON值一致性,要求的ZIP的选择成员确认完整的字符一致性的过程添加。
- 在 Node 24.19.0 确认了固定案例 11 和 10 的合并、超越上限、内线要求修改、Base64 的虚假字母拒绝。已有15次测试。TypeScript 的正式构建类型测试和 Python 运行尚未进行。
- 接下来的候选人通知,并将Submit相关联,解决候选人文件和输出和背景的依赖关系。正式发布未完成。

<a id="2026-11-27--m4のgeneration-exchange成果物識別子"></a>
## 2026-11-27 — M4的Generation Exchange成果识别器

- 固定 5.4.0 的 Generation Exchange 1.1 `ProjectArtifact` 随之,两SDK都被要求和候选ZIP的完整工作合并和OSTFP测试添加。要求成员的SHA-256和长度与不同的API相匹配。
- 在 Node 24.19.0 的源运行中,确认了在固定例13中记录的要求、候选人ZIP一致性、保留元位、要求会员一致性、修改的ZIP和识别符的错误拒绝。已有15件已通过。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来的 `Submit` 实施Base64复号的顶部,要求比特的合并和严格的JSON分析,与线索要求的价值比较。接下来,将讨论候选人文件和依赖关系的完整性。正式发布未完成。

<a id="2026-11-27--m4の共同チェックポイントsqlite保存と不明結果の照合"></a>
## 2026-11-27 — M4的共同检查点SQLite保存与未知结果的相匹配

- 根据固定 5.4.0 Efficient Exchange §11 的恢复要求,添加了 SQLite 适配器,以便在 SDK 中将版本结合并取代共同的检查点,并通过重新阅读未知存储答案进行调整。
- 在 Node 24.19.0 中,已有 15 个源运行测试。文件重新打开后恢复,在旧版本的竞争,回复损失后,结果不明确认。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来,按照固定 5.4.0 的Generation Exchange 1.1 进行测试,并检查要求和候选人的结果识别器。正式发布未完成。

<a id="2026-11-27--m4の保持取引と受領記録の共同復元"></a>
## 2026-11-27 — M4 保持交易和接收记录的共同恢复

- 基于固定 5.4.0 Efficient Exchange §11 ,在两个SDK中,将现有存储识别、交易和接收记录集成并输入存储数据。恢复时应用的交易和记录相互结合,并将未记录的关键恢复结果视为无名。
- 在 Node 24.19.0 中,已有 14 次源运行测试。恢复后重送,现存不一致,适用的接收记录的缺陷确认。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是核存储适配器,写入结果不明的情况调解,随后进行Generation Exchange成果测试。正式发布未完成。

<a id="2026-11-27--m4のcommit要求とcommitresultの通信処理"></a>
## 2026-11-27 — M4的commit要求和commitResult的通信处理

- 固定 5.4.0 Efficient Exchange 按照第 11 条和计划,通过 SDK 进行审查,以便能够根据要求创建和接收 commitResult。检查结果的识别标志和结果不明时的诊断。
- 在 Node 24.19.0 中,已有 14 次源运行测试。應用結果,其他結果Digest拒絕,結果不明和診斷條件確認。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是目前状态、交易、接收记录的共同保存,以及障碍后未知结果的调解。正式发布未完成。

<a id="2026-11-27--m4のメモリ内参照ホストとコミット"></a>
## 2026-11-27 — M4的内存参考主机和委托人

- 根据固定 5.4.0 Efficient Exchange §11 添加了内存参照主机,并在两个 SDK 中。与现有和标准的音乐截图进行比较,并在主机确认后更新完整的结果和接收记录。應用狀況將是終端。
- 在 Node 24.19.0 中,已有 14 次源运行测试。應用,同一鍵重送,關鍵競爭,防止破壞的逆轉,確認了舊標準的拒絕。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是commit和commitResult的通信处理,状态和接收记录的永久原子性,未知结果的调解。正式发布未完成。

<a id="2026-11-27--m4の取引チェックポイントと検証付き復元"></a>
## 2026-11-27 — M4交易检查点和验证的恢复

- 固定 5.4.0 Efficient Exchange §10 的交易保持,以便在两个SDK 中可以输出和恢复名称空间的检查点。保持平等密钥、准确的提议标识符、状态号和终端状态,并在收到的交易恢复时要求重新检查。
- 在 Node 24.19.0 中,已有 14 次源运行测试。名称空间不一致,重复记录,破坏的重送,恢复后重接收确认。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是主持人对最新状态、原子应用和应用结果等保持的处理。正式发布未完成。

<a id="2026-11-27--m4の状態応答受信と単調性検査"></a>
## 2026-11-27 — M4的状态响应接收和单调性测试

- 按照固定 5.4.0 Efficient Exchange § 10 检查对 ProposalStatus 的接收,并比较相同交易和报价的状态更新。旧的答案不会改变保持状态,拒绝同一号的矛盾和从终止状态转移。
- 在 Node 24.19.0 中,已有 14 次源运行测试。确认了旧回应、同一内容的重发、同号的矛盾和终止后转移拒绝。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是交易的永久存储的输出和验证的恢复。正式发布未完成。

<a id="2026-11-27--m4の取引照会破棄要求と状態応答"></a>
## 2026-11-27 — M4的交易许可、破坏要求和状态响应

- 按照固定 5.4.0 Efficient Exchange §10 添加了 StatusRequest 和 Discard 输入检查,准确的提议指示器的审查,以及 ProposalStatus 输出。内部等待主机不会转换为通信状态。
- 在 Node 24.19.0 中,已有 14 次源运行测试。确认了正确的审查、直径不一致、等待中输出拒绝、破坏反应和诊断。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是对应状态的受访方检查、统一性以及持久维持和核应用的托管界限进行处理。正式发布未完成。

<a id="2026-11-27--m4の取引保持とホスト受理境界"></a>
## 2026-11-27 — M4的交易保持和主机接收界限

- 固定 5.4.0 Efficient Exchange § 10 遵守,在两个 SDK 中保持单个通话源和服务范围内内存储交易。重新发送和冲突,单一状态号,主机的明确接收,保留已完成的标识符,处理案件数量上限。
- 在 Node 24.19.0 中,已有 14 次源运行测试。重新发送、拒绝重复使用密钥、等待和接收的区别、破坏后重发、保留的最高限度确认。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来,我们将处理statusRequest·discard的通信通道、ProposalStatus输出、持久维护和核应用主机连接。正式发布未完成。

<a id="2026-11-27--m4の事前検査での結果blob復元"></a>
## 2026-11-27 — M4的预测结果恢复blob

- 固定 5.4.0 Efficient Exchange 按照 §§ 8–10 恢复两个 SDK 缺陷的成员从复制文本食谱。将未提供的输入报告为代码,并在恢复后进行原始检查和文件范围相匹配。
- 在 Node 24.19.0 中,已有 14 次源运行测试。确认了副本的缺陷,Score和Manifest的恢复,保持原来的本地输入。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是交易保持、平等、单一状态号和主持人接收界限。正式发布未完成。

<a id="2026-11-27--m4の提案リソース事前検査"></a>
## 2026-11-27 — M4的提议资源预检查

- 固定 5.4.0 Efficient Exchange 按照 §§9-10,以准确的标识符报告标准和结果库存和本地会员的缺陷。如果有,就通过现有OSTFP阅读进行原始连接和文档范围的检查。
- 在 Node 24.19.0 中,已有 14 次源运行测试。资产未提供,本地测试成功,资产字符串不一致确认。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来,可以恢复的结果blob 以食谱供应,实现交易状态保持和主持人接收的边界。正式发布未完成。

<a id="2026-11-27--m4の提案文書の実値範囲検査"></a>
## 2026-11-27 — M4 提案文件的实值范围检查

- 按照固定 5.4.0 Efficient Exchange §9 确认两SDK 提供的标准和结果文件的比特识别,并将许可和保护范围与实际值相匹配。Manifest 承包差异应对变更宣言。如果未提供文件,则将不符合状态返回。
- 在 Node 24.19.0 中,已有 14 次源运行测试。已确认在许可范围内进行更换、未提供文件、保护值和拒绝在许可范围之外进行更改。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来,我们将处理舞台的等待和准备完成的判断,以及已改变的原始连接的实际数据合并。正式发布未完成。

<a id="2026-11-27--m4の提案変更宣言と在庫差分の照合"></a>
## 2026-11-27 — M4的提案修改声明和存储差异

- 固定 5.4.0 Efficient Exchange §9 遵循,在两个 SDK 检查文件和资产的变更声明,路径范围,JSON Pointer 结构,标准和结果的 SHA-256 和未声明的会员差异。
- 在 Node 24.19.0 中,已有 14 次源运行测试。资产变更的声明没有和不合法的Pointer拒绝确认。正式的TypeScript构建型测试和Python运行尚未进行。
- 下面是使用原文的许可和保护范围的实际价值检查和Manifest连接变更。正式发布未完成。

<a id="2026-11-27--m4のboundproposal入力と在庫の照合"></a>
## 2026-11-27 — M4的BoundProposal 输入和存储合并

- 固定 5.4.0 Efficient Exchange §§3、8–9 和按照计划,在两个SDK中检查了propose embrolop、原始直径、阅读值、提供的标准、结果库存和食谱输出的属性。不提供的存储状况也明确。
- 在 Node 24.19.0 中,已有 14 次源运行测试。已确认没有存储和拒绝存储外的食谱输出。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来,检查文件、资产的变更描述、变更覆盖性、许可和保护JSON Pointer。正式发布未完成。

<a id="2026-11-27--m4のblobrecipe復元"></a>
## 2026-11-27 — M4的BlobRecipe恢复

- 固定 5.4.0 Efficient Exchange §8 和顺序,在两个SDK中独立阅读BlobRecipe,并将完整的本地复印件与字母相匹配。只有在SHA-256相匹配的情况下才会返回。
- 在 Node 24.19.0 中,已有 14 次源运行测试。恢复成功、输入缺失、修改、超越上限、最终达吉斯特不一致。正式的TypeScript构建型测试和Python运行尚未进行。
- 接下来,我们将处理BoundProposal的原始和Envelope的测试和结果与库存的食谱合并。正式发布未完成。

<a id="2026-11-27--m4のfragment値検証と直接素材依存"></a>
## 2026-11-27 — M4的分数值验证和直接资产依赖

- 基于固定 5.4.0 Efficient Exchange §7 ,在两个SDK中将答案值与合并的本地文件进行比较,并区分未提供、不一致和一致。以核心资源选择确认的直接资产列出。暂时的包装未实现。
- 在 Node 24.19.0 中,已有 13 次源运行测试。确认了对价值的变更检测、未获得资产直接依赖的案例。正式的TypeScript构建类型测试和Python运行尚未进行。
- 接下来,我们将继续对M4的BlobRecipe的输入测试和恢复,并逐步扩大Fragment依赖列表。正式发布未完成。

<a id="2026-11-27--m4のfragment応答とcoreエンティティ照合"></a>
## 2026-11-27 — M4的Fragment 答案与核心实体相匹配

- 按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §7 和相应的方案,将 Fragment 答案的存储、文件和选项与 SDK 相匹配,并检查实际的字体重复和重复。在本地选项中,添加了未指定所有者的Core Track和Section的ID连接。
- 在 Node 24.19.0 中,经过了 13 次源执行测试,确认跟踪选项和反复拒绝答案。正式的TypeScript型测试构建和Python运行尚未进行。
- 接下来将接收值与固定文件进行比较,处理相应资源参考依赖列表。正式发布未完成。

<a id="2026-11-27--m4のfragment解決とtypescriptソース実行確認"></a>
## 2026-11-27 — M4的Fragment解决方案和TypeScript源运行验证

- 按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §7 和相应的方案,将存储和文件识别器与 SDK 相结合,并通过 JSON Pointer 产生选择值和错误理由。适用 UTF-8 位的最高限度,不声称依赖关系的完整性。
- 在 Node 24.19.0 的型格式转换和模块解决方案中,经过了 13 个 TypeScript 测试。在验证期间修复了测试的改编和SdkError的循环参考。复制型测试未进行。Python 运行文件无法使用,并且没有进行 Python 测试。
- 接下来,我们将处理Fragment响应Envelope的测试和相应的Core实体参照。正式发布未完成。

<a id="2026-11-27--m4のfragmentrequest入力検査とblob共通データ接続"></a>
## 2026-11-27 — M4的fragmentRequest 输入测试与blob 共享数据连接

- 固定 5.4.0 docs/EFFICIENT_EXCHANGE.md §§6–7 跟随相应的方案,在两个SDK 检查了对固定存储的fragmentRequest 结构。将 blob 的共同数据连接到现有测试输入,并对顺序、重复、缺失、空气blob 和整体 SHA-256 不一致进行测试。
- 建筑型测试、测试案例未进行。接下来,使用固定存储和合并的本地JSON来解决选择,并报告错过的原因。正式发布未完成。

<a id="2026-11-27--m4のローカルblob範囲応答"></a>
## 2026-11-27 — M4的本地blob范围响应

- 按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §6 ,将两个SDK 结合完整的blob,并产生仅包含要求区域的本地响应。添加了不同,重复,缺点,空气泡沫,整体SHA-256不一致的共同确认数据。
- 建筑型测试、测试案例未进行。接下来将共享数据连接到现有测试输入,然后转到fragmentRequest的输入测试。正式发布未完成。

<a id="2026-11-27--m4のblobチャンクのローカル組み立て"></a>
## 2026-11-27 — M4的blob 管道的本地配置

- 按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §6 ,在两个SDK 中设置了不同的序列,并添加了处理,以确认重复区域、缺陷和整体SHA-256。可以设置查克数量、全位数的最高限度。
- 建筑型测试、测试案例未进行。下面是处理SDK的转让确认数据和从本地blob的范围响应。正式发布未完成。

<a id="2026-11-27--m4のblob要求とチャンク応答の検査"></a>
## 2026-11-27 — M4的blob要求和查克答案测试

- 固定 5.4.0 docs/EFFICIENT_EXCHANGE.md §6 和相应的方案,两SDK 结合了要求范围,答案关系,准确的分数长度和 SHA-256 查克。如果一个单一的<unk>覆盖整个,则将其与SHA-256相比较。
- 建筑型测试、测试案例未进行。接下来,检查重复区域的整合性,整个区域的充足性,组装后的整体SHA-256。正式发布未完成。

<a id="2026-11-27--m4の在庫応答の検査と共通データ"></a>
## 2026-11-27 — M4的存储反应测试与共用数据

- 固定 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2–5 和存储响应方案,以两SDK 检查 Envelope 并将其与存储分开。共通确认数据处理原件、合并状态、阅读值不一致的拒绝。
- 建筑型测试、测试案例未进行。接下来,我们将检查blobRequest 和blobChunk 的范围和对象。正式发布未完成。

<a id="2026-11-27--m4の在庫バインディングのリソース側照合"></a>
## 2026-11-27 — M4的存储连接资源侧面

- 按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §4 和 docs/PACKAGE_AND_MIGRATION.md 的原始规则,将与资产声明的资源类型、ID 属性与 SDK 相比较。Asset 比特列的合并结果将保持不一样。
- 建筑型测试、测试案例未进行。接下来,我们将处理存储答案的Envelope和原始和连接诊断的共同验证数据。正式发布未完成。

<a id="2026-11-27--m4のローカル在庫manifest原本照合"></a>
## 2026-11-27 — M4的本地存储、Manifest原照

- 按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §4 和 Manifest 连接的计划,并添加了两个 SDK 的真实会员和识别符的联系。Manifest 还比较阅读值,并审查连接文件、资产的宣言和关键重复。
- 建筑型测试、测试案例未进行。接下来,我们将处理使用验证文件的资源声明的连接。正式发布未完成。

<a id="2026-11-27--m4のboundinventory原本と宣言の照合"></a>
## 2026-11-27 — M4的BoundInventory原件和声明相匹配

- 固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §§3–4 和相应的图表,并在两个 SDK 中测试了独立BoundInventory 的 Bas64 比特长 SHA-256 阅读值一致性。Manifest和宣言成员的反应也被审查。
- 真正的会员可用性、Manifest原来的合并和原生依赖关系尚未实现。建筑型测试、测试案例未进行。下面是提供的Manifest原件和当地成员处理。正式发布未完成。

<a id="2026-11-27--m4のefficient-exchange在庫要求の入力検査"></a>
## 2026-11-27 — M4的Efficient Exchange库存要求的输入检查

- 固定 5.4.0 docs/EFFICIENT_EXCHANGE.md §§2·5,SDK_CONTRACT.md,Exchange和Common的图表,并在两个SDK中检查了inventoryRequest的结构,并添加了保存原始的API。所要求的存储的阅读和公开不适用。
- M3方向的单独检查点记录。建筑型测试、测试案例未进行。接下来,我们将处理BoundInventory的交易和Manifest的资产包。正式发布未完成。

<a id="2026-11-27--m3の最小ostfpと明示的な省略の共通確認用データ"></a>
## 2026-11-27 — M3的最小OSTFP和明显的忽视的共同确认数据

- 固定 5.4.0 的 docs/OSTF_LITE.md §§9–10 和 docs/PACKAGE_AND_MIGRATION.md 的包装识别规则,并添加了两个 SDK 的共同数据,以确认档案的原始识别,Manifest 和 Score 的单独拒绝,明确的副标题和语言列表的忽视和指定的外部项目的拒绝。
- 建筑型测试、CLI测试未进行。接下来,安排 M3 方向范围和验证项目,并开始测试固定 5.4.0 的 M4 Exchange 输入。正式发布未完成。

<a id="2026-11-27--m3の厳密なlite逆変換とレポートの共通データ"></a>
## 2026-11-27 — M3的严格小转换和报告的共同数据

- 固定 5.4.0 docs/OSTF_LITE.md §§9–10 和执行文件的方向定义见。独立核心的标准Lite输出、转换源、输出识别、拒绝时损失和64个上限可以通过两SDK的现有测试输入确认的数据。
- 建筑型测试、CLI测试未进行。接下来,添加最小OSTFP和明确的甲状数据错误的共同数据,并检查不同的方向发布范围。正式发布未完成。

<a id="2026-11-27--m3のpython-lite変換cli"></a>
## 2026-11-27 — M3的Python Lite转换CLI

- Python CLI 已实施,呼吁固定 5.4.0 的 Lite 转换。独立Lite的部署,独立核心的严格逆转,处理任何转换报告。限制字节和事件数量,输出文件和报告单独创建新。
- TypeScript 将继续作为图书馆使用。建筑型测试、CLI测试未进行。接下来,将转换和报告中的两个SDK的共同确认数据添加,并重新审视与M3规则的差异。正式发布未完成。

<a id="2026-11-27--m3のlite共通確認用データと残作業"></a>
## 2026-11-27 — M3的Lite 共用验证数据和残留工作

- 根据固定 5.4.0 的 docs/OSTF_LITE.md §§1、3–5 的规则,添加了数字字母、Unicode、重复密钥和输出比特上限的共用数据,并从两个SDK的现有测试输入下载。
- 建筑型测试、测试案例未进行。作为M3的剩余工作,在开发计划中记录了本地CLI、两方向兼容性确认和拒绝报告范围确认。接下来处理使用现有转换API的CLI。正式发布未完成。
