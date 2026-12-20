<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-001.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-001.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-001.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-001.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)



多小节休止符建议会保留已保存的分组边界。两个 SDK 在 Windows 上各通过了 39 项记谱测试，并复现了六小节示例。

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

[全部记录](PROGRESS.md) · 1–100

<a id="2026-11-27--m3のlite変換の数値検査とutf-8出力の統一"></a>
## 2026-11-27 — M3的Lite转换的数字测试和UTF-8输出的统一

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§1、3、5、9 ,Lite 的字段扩展也适用了逆转和共通的十进值合并。BPM的精度被拒绝输入失去圆形。Python 的输出以 UTF-8 保持日本语等,以实际的符号化量来判断比特上限。
- 建筑型测试、测试案例未进行。接下来,我们将编写有关数字字母、Unicode和输出最高限的两种语言的兼容性确认数据。正式发布未完成。

<a id="2026-11-27--m3のsong言語一覧の損失許容変換"></a>
## 2026-11-27 — M3的Song语言列表损失可接受转换

- 基于固定 5.4.0 的核心歌曲方案和 docs/OSTF_LITE.md §10 添加了歌曲语言到两个SDK的明显缺陷范围。lyrics 文档的 language 留在重新部署照的对象,并在原来的位置报告失去的序列。
- SDK的响应范围适用于实施。具有稳定的ID的风格模式、一般音乐信息、OSTFP的损失可接受转换尚未实施。建筑型测试、测试案例未进行。接下来,我们将检查两SDK的输入界限和直列化差异。正式发布未完成。

<a id="2026-11-27--m3のsongメタデータの損失許容lite変換"></a>
## 2026-11-27 — M3的Song 金属数据损失可容纳Lite转换

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §10 添加了独立的核心转换,只忽略了两个 SDK 明确指定的副标题和描述。记录每个项目的损失和 I/O 标识符,其余进行严格的重组比较。
- 建筑型测试、测试案例未进行。接下来,我们将检查Lite转换的发布范围和剩余限制,并将损失可接受转换扩展到所有损失列表的范围。正式发布未完成。

<a id="2026-11-27--m3のlite逆変換候補の原本位置診断"></a>
## 2026-11-27 — M3的Lite逆转候选人的原始位置诊断

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§9–10 ,在两个SDK 中放置了原来的位置,以便在提名时拒绝创建 tempo ・ time signature、Section、代码和笔记,以应对相关损失代码。
- 建筑型测试、测试案例未进行。接下来的转换和所有损失可以明确的范围内开始损失可接受的转换。正式发布未完成。

<a id="2026-11-27--m3のostfp文書別拒否理由の集約"></a>
## 2026-11-27 — M3的OSTFP文件单独拒绝理由集合

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§9–10 将Manifest 和 Score 的独立拒绝理由列入同一报告中。如果您未能完成创建的Lite候选人的结构测试,则将其作为指示Score路线的拒绝原因返回。
- 建筑型测试、测试案例未进行。接下来,在候选人生成时更详细地确定原来的位置,安排严格转换和明显损失可容转换的残留工作。正式发布未完成。

<a id="2026-11-27--m3の厳密なlite逆変換拒否レポート"></a>
## 2026-11-27 — M3的严格小转换拒绝报告

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §10 和 schema/ostf-lite-1.0.schema.json,在报告中记录了 Core 和 OSTFP 的结构性拒绝。保持原始识别和观察的原因,忽略出力成果的记录。
- 报告仅限于可以发现的结构性原因。建筑型测试、测试案例未进行。接下来讨论了Manifest和Score的独立原因,以及在重新部署之前的拒绝。正式发布未完成。

<a id="2026-11-27--m3のlite逆変換の複数拒否診断"></a>
## 2026-11-27 — M3的Lite逆转多重拒绝诊断

- 基于固定 5.4.0 的 docs/OSTF_LITE.md §§9-10,在两个SDK 中收集了多种拒绝理由,从Core的重新部署比较和OSTFP Manifest的独立条件。保持传统的第一原因和位置,返回最多64个和超越旗帜。
- 如果不能创建转换候选人,提前拒绝。建筑型测试、测试案例未进行。接下来,理由应对规定的损失代码,处理拒绝报告,包括原始标识符。正式发布未完成。

<a id="2026-11-27--m3のlite変換成功レポート"></a>
## 2026-11-27 — M3的Lite转换成功报告

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §10 和 schema/ostf-lite-1.0.schema.json 的 ConversionReport 实施了严格的比特转换成功报告。记录指定的URI和实际的 I/O ID。
- 建筑型测试、测试案例未进行。接下来,收集独立拒绝的理由,并反映在拒绝报告中。正式发布未完成。

<a id="2026-11-27--m3の最小ostfpからliteへの厳密な逆変換"></a>
## 2026-11-27 — 从 M3 的最小OSTFP 到 Lite 的严格逆转

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §9 和 schema/ostf-package-manifest-1.4.schema.json 实现了最小OSTFP 的严格逆转。由于必需的projectId 没有默认值,所以呼叫方将与拉普特特定的值相匹配。如果有有意义的同包数据或不同于Score的Manifest曲名,则拒绝。
- 建筑型测试、测试案例未进行。接下来,将实施使用实际转换元和输出识别的正式报告。正式发布未完成。

<a id="2026-11-27--m3の厳密なlite逆変換の拒否診断"></a>
## 2026-11-27 — M3的严格小逆转拒绝诊断

- 固定 5.4.0 的 docs/OSTF_LITE.md 参见 §§9–10 并确保如果两个 SDK 的严格逆转发现结构不一致,返回原因和原来的 JSON Pointer 的错误。保持现有 SDK 错误代码。
- 第一個報告不一致的實施中,覆蓋全部損失的正式報告未實施。建筑型测试、测试案例未进行。下面是处理OSTFP的严格逆转,在没有有意义的合包文件、资产、甲数据范围内。正式发布未完成。

<a id="2026-11-27--m3の厳密なcoreからliteへのバイト逆変換"></a>
## 2026-11-27 — M3的严格的Core转换为Lite

- 固定 5.4.0 docs/OSTF_LITE.md 按照 §§9-10,使两SDK 能够获得独立的核心元字符串、Lite 输出、双方 SHA-256 和字符长。允许等值十字标记,拒绝在阅读时将数字旋转的输入。
- 建筑型测试、测试案例未进行。接下来是结构化严格转换拒绝原因,然后处理OSTFP的拉普。正式发布未完成。

<a id="2026-11-27--m3の厳密なcoreからliteへの論理値逆変換"></a>
## 2026-11-27 — M3 的严格的核心转换为Lite的逻辑值

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §9 组成标准的 Lite 标签,并将输入与重新部署的 Core 进行比较。生成ID、随机字段的忽略和序列等相匹配的情况下限于。
- 建筑型测试、测试案例未进行。接下来,添加了核心工作输入和结果识别器,并进行拒绝原因的结构化和OSTFP处理。正式发布未完成。

<a id="2026-11-27--m3のliteからのcoreバイト出力"></a>
## 2026-11-27 — M3的Lite的CoreBit输出

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§1、8、10 添加了 Lite 原始和 Core 输出的字符串和返回实际 SHA-256 字符长的转换 API。设置入力、出口工作和展览活动数量的最高限度。
- 正式的转换报告和逆转未实施。建筑型测试、测试案例未进行。接下来,我们将处理从核心到Lite的严格逆转和重新部署的逻辑价值相匹配。正式发布未完成。

<a id="2026-11-27--m3のliteバイト入力と時刻字句の検査"></a>
## 2026-11-27 — M3 的 Lite 字符输入和时间字符的测试

- 固定 5.4.0 的 docs/OSTF_LITE.md §§3–5, schema/ostf-lite-1.0.schema.json 跟随,在两个 SDK 中部署了 UTF-8 输入,并添加了保持原始字符串的 API。重复密钥和旋转到浮动小点,拒绝时刻在有效的标志上看到的数字。
- 建筑型测试、测试案例未进行。下面是处理CoreBit输出和转换元和转换结果的识别。正式发布未完成。

<a id="2026-11-27--m3のlite論理値展開"></a>
## 2026-11-27 — M3的Lite逻辑值发展

- 按照固定 5.4.0 的 docs/OSTF_LITE.md §§3–8 和 schema/ostf-lite-1.0.schema.json,在 TypeScript 和 Python 中测试 Lite 1.0.0 的逻辑值,并产生 Core 5.4.0 的时间线、代码、旋律和未同步的文本。接收生成事件数量的最高限度。
- 建筑型测试、测试案例未进行。下面是从原字行中进行重复关键、数字字句测试、转换成果的识别子、严格缩短。正式发布未完成。

<a id="2026-11-27--m2のostfp副題追加削除プレビュー"></a>
## 2026-11-27 — M2的OSTFP副标题添加、删除预览

- 按照固定 5.4.0 的 Core Song 方案和 docs/PACKAGE_AND_MIGRATION.md §2 实施了 OSTFP 副标题添加和删除预览。共享现有参考列表、确认对象、更新后SHA-256和ZIP32容量的计算。
- 建筑型测试、测试案例未进行。向下一个M3,确认了固定 5.4.0 docs/OSTF_LITE.md §§1–5 和实施配置文件的方向支持。下面是Lite 1.0.0的输入测试,并开始了默认值、条码、笔记时间的准确部署。正式发布未完成。

<a id="2026-11-27--m2の独立core副題プレビューとostfpでの追加削除"></a>
## 2026-11-27 — M2的独立核心副主题预览和OSTFP添加和删除

- 按照固定 5.4.0 的 Core Song 方案和 docs/PACKAGE_AND_MIGRATION.md §2 实施了独立的 Core 副标题添加和删除预览。区分空字列和项目的缺席。在 OSTFP 中,添加和删除存储也实施,并使用与现有有限编辑相同的日程更新处理。
- 建筑型测试、测试案例未进行。接下来,在OSTFP中实施副标题添加和删除预览。正式发布未完成。

<a id="2026-11-27--m2の独立core副題追加と削除"></a>
## 2026-11-27 — M2的独立核心副标题添加和删除

- 固定 5.4.0 schema/ostf-5.4.0.schema.json 的 Song 定义,并在 SDK 中实施了副标题的添加和明确的删除。将原件合并,添加在曲名托克后立即插入,删除副标题成员和1个卡门。
- 添加/删除预览和OSTFP的应用程序未实施。建筑型测试、测试案例未进行。接下来,我们将处理独立的Core添加和删除预览。正式发布未完成。

<a id="2026-11-27--m2のostfp副題編集プレビュー"></a>
## 2026-11-27 — M2的OSTFP副主题编辑预览

- 按照固定 5.4.0 的 Core Song 计划和 docs/PACKAGE_AND_MIGRATION.md §2 添加了 OSTFP 副标题预览。在曲名和共同处理中,请参见,确认对象,更新后SHA-256和ZIP32输出容量。
- 相同值,则对象和确认对象的列表是空的。如果有同包文件等的确认对象,则将忽略更新后参考直径和ZIP32容量。建筑型测试、测试案例未进行。下面是处理副标题不存在的情况下插入和明确删除的规格。正式发布未完成。

<a id="2026-11-27--m2のostfp副題置換"></a>
## 2026-11-27 — M2的OSTFP副标题替换

- 请参见固定 5.4.0 的核心歌曲计划和 docs/PACKAGE_AND_MIGRATION.md §2 并添加 API 以替换 OSTFP 中的现有副标题。在同一处理中编辑曲名,更新相应的Production、Expression、DSP的参考和Manifest的直播,并保持本地资产和连接。
- 副标题预览的包装版和副标题的添加或删除未实施。建筑型测试、测试案例未进行。接下来,我们将实施包装版本的预览。正式发布未完成。

<a id="2026-11-27--m2の独立core副題編集プレビュー"></a>
## 2026-11-27 — M2的独立Core副主题编辑预览

- 按照固定 5.4.0 schema/ostf-5.4.0.schema.json 的 Song 定义,在两个 SDK 中返回现有副标题的变更前后值,SHA-256、比特长度和变更指标。预览和保存使用相同的替代处理。相同的值,变更点是空的。
- 建筑型测试、测试案例未进行。接下来,确认OSTFP的同包文件依赖关系,并确定对副标题替换重新结合处理的应用范围。正式发布未完成。

<a id="2026-11-27--m2の独立core副題置換"></a>
## 2026-11-27 — M2的独立核心副标题替换

- 请参见固定 5.4.0 schema/ostf-5.4.0.schema.json 的歌曲定义和 COMPLETE_MANUAL.md 的副标题描述。通过 TypeScript 和 Python 将原始识别符合并并并将现有 /song/subtitle 字符串代替单独的操作添加到公开 API。如果值相同,则返回原件。
- 添加、删除或应用于OSTFP 未存在副标题的输入。建筑型测试、测试案例未进行。接下来,添加副主题编辑的预览。正式发布未完成。

<a id="2026-11-27--m2のostfp曲名編集でのzip32出力容量"></a>
## 2026-11-27 — M2的OSTFP曲名编辑中的ZIP32输出容量

- 基于固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md 包装结构,并在两个 SDK 中保存和共享不压缩的 ZIP32 尺寸计算。當變化並沒有確認的對象,預測將返回預測工作長和超過上限的旗帜。當地資產的業務長也包括在計算中。
- 建筑型测试、测试案例未进行。接下来,确认与固定 5.4.0 图表相匹配的文档依赖关系,并开始编辑除了曲名以外的 Core Meta 数据的有限编辑。正式发布未完成。

<a id="2026-11-27--m2のostfp曲名編集プレビューと出力の共通化"></a>
## 2026-11-27 — M2的OSTFP曲名编辑预览和输出共享

- 根据固定 5.4.0 docs/PACKAGE_AND_MIGRATION.md §2 的文档更新处理,并在 SDK 共享,并在每个参考变更后返回 SHA-256。如果有外部资产声明,则将Manifest列入确认对象中。
- 如果有确认对象,则将忽略后值。建筑型测试、测试案例未进行。接下来,我们将以预览处理ZIP32的尺寸和输出限制。正式发布未完成。

<a id="2026-11-27--m2のexpressionとportable-dspを含むostfp曲名再結合"></a>
## 2026-11-27 — 包含 M2 的Expression 和 Portable DSP 的OSTFP 曲名重新连接

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §2、`docs/MUSICAL_EXPRESSION.md` §9、`docs/PORTABLE_DSP.md` 并参见两 1.0 图。在 SDK 的有限输出中,先更新Score 参考,并更新Expression DSP 和 Manifest 文档 链接,以参见 Production。
- 历史、Expression 报告、DSP 的替代列表、Production 的音频模型、扩展等。建筑型测试、测试案例未进行。接下来,分享输出处理,并在预览中发布每份文件变更后的直播。正式发布未完成。

<a id="2026-11-27--m2のproductionのみを持つostfp曲名再結合"></a>
## 2026-11-27 — M2 的 Production 只配备 OSTFP 曲名重新连接

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 参见 § 2 并添加了在 SDK 中的Score、Production、Manifest 的序列集合的曲名编辑输出。保持本地资产和连接。
- 音频模型 `scoreSha256` 主持人扩展被排除在对象中,因为需要单独确认,并添加到预视确认对象中。D6-111、响应范围、API、验证例更新。
- 建筑型测试、测试案例的执行和公开未进行。下面是关于Expression和Portable DSP重新连接的应用范围。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2のローカル素材付きostfp曲名限定出力"></a>
## 2026-11-27 — M2 的本地资产 与OSTFP 曲名限制输出

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 按照第1条、第3条,让两SDK 都能够更新 OSTFP 的曲名和Score 直播。保持资产的通行字符串和连接,并保持三名成员专门的API的响应范围。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理仅生产的包装的有限重组。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2の最小ostfp曲名限定出力"></a>
## 2026-11-27 — M2 的最小OSTFP 曲名限制输出

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 按照 § 1 将原始 ID 连接到 SDK 并返回 ZIP32 更新了 3 名成员的 OSTFP 的 Score 和 Manifest 的 Dajest。原件、原件和未修改的文件工作将保留。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理不变的本地资产和包装的输出。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2のostfp曲名編集影響プレビュー"></a>
## 2026-11-27 — M2的OSTFP曲名编辑影响预览

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 根据第1条、第2条,将与文件通道和JSON Pointer一起报告在两个SDK中影响得分变更时的Manifest原始文档的直播参考。历史和不透明的数据可以被确认。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下次将处理最小OSTFP整合的Score·Manifest的有限输出。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2の独立core曲名編集プレビュー"></a>
## 2026-11-27 — M2的独立Core曲名编辑预览

- 固定 5.4.0 `song.title` 基于M2政策,在两SDK中添加了编辑前后识别和曲名和变点报告的预览。共享相同的字节生成,在实际编辑中重新连接原始识别器。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是对OSTFP Score 变化影响的分数的参考先调查。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m2の独立core曲名限定編集"></a>
## 2026-11-27 — M2的独立核心曲名限编辑

- 固定 5.4.0 架构 `song.title` 根据M2的有限编辑政策,两SDK都添加了与原始SHA-256·拜特长相匹配的曲名编辑。只取代相应的 JSON 字符串,保留其他字符和原始字符。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是编辑预览和结果识别。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit-clip-choice依存診断"></a>
## 2026-11-27 — M1的固定Visit Clip Choice依赖诊断

- 固定 5.4.0 `dependencies` 和 `ref` Core Validator 测试与 SDK 的固定Visit 检查共享。如果与Clip Choice的共享依赖有矛盾,则将返回输入位置,并将持有候选人的固定跟踪报告为不响应。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是M2的独立Core标题编辑的原始合并和变更范围。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のclip-choice素材音源識別情報依存"></a>
## 2026-11-27 — M1的Clip Choice Asset 音源、识别信息依赖

- 固定 5.4.0 Core `ref` 查看列表和各个存储位置。兩個 SDK 的獨立 Core Validator 可查看其餘類型的存储 ID 等資產、音源設定、貢獻者和信用、句子圖書館、生成及歷史等。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、外部资产的获取和公开未进行。接下来,我们将讨论固定Visit照会中的依赖解决方案的共享。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のclip-choiceハーモニー歌詞依存"></a>
## 2026-11-27 — M1 的 Clip Choice 和谐 Lyrics 依赖

- 固定 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` 我看见了。在SDK中,保存代码、规模、调节变更、文档、句子、单元和语音依赖的依赖以ID解决。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是对资产、音源设置和识别信息的依赖。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のclip-choice依存参照validator診断"></a>
## 2026-11-27 — M1的Clip Choice依赖参考Validator诊断

- 固定 5.4.0 `dependencies`、`ref`、`clipChoices` 相继Core参见第67条。在SDK中,检查依赖的扫描和参考的重复,并在JSON Pointer上报告当前相应类型的缺陷和模糊。保持非当前的参考,区分不符合的类型。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是关于和谐和lyrics依赖的解决方案。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-clip-choice-validator診断"></a>
## 2026-11-27 — M1 Core Clip Choice Validator 诊断

- 固定 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` 和继承Core §67、§77、Take/Comp §4 参见。在JSON Pointer上报告选项和候选人的参照,重复,与Take Group的所有权竞争,不同组之间的未解决共享。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将检查Clip Choice的依赖参考和状态处理。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore保存済みvisit上書きvalidator診断"></a>
## 2026-11-27 — M1的核心保存Visit上写Validator诊断

- 固定 5.4.0 `takeVisitSelection51` 和继承Take/Comp 参见第 9.1 条。兩個SDK的獨立的Core Validator,有限Plan、Visit、實際來源區域、上記組的重複和Comp参照。使用 Production 相同的处理,在每个输入字段中显示 Plan 和 Visit 的参考错误。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Core Clip Choice的候选人和选择参考诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compクロップ対応validator診断"></a>
## 2026-11-27 — M1的Audio CompCrop支持Validator诊断

- 基于固定 5.4.0 继承Take/Comp §8 的现有克罗普合并连接到 SDK 包 Validator。位相、基因、费德包的差异和部分费德的表达不可能在出口区域的位置显示,并添加合并结果。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试、例的执行、音频编码、公开未进行。下面是处理Core保存的Visit上写的独立Validator诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-comp構成regionメタデータvalidator診断"></a>
## 2026-11-27 — M1的Audio Comp组成区域数据Validator诊断

- 固定 5.4.0 的Production 0.7 Region·audioSource 和继承Take/Comp 参见第 8 条。在 SDK 和候选人和出口的费德总干事,资产参考和宣言框架范围的不一致报告与区域或资产领域的 JSON Pointer。Audio Visit 和测试共享。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、编码、公开未进行。接下来,将基因福特包的克罗普诊断连接到Validator。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compトランジションvalidator診断"></a>
## 2026-11-27 — M1的Audio Comp转换Validator诊断

- 固定 5.4.0 的生产 0.7 `takeTransition51` 基于Take/Comp §8的继承,从两SDK的包Validator获得了宣言窗口,候选人范围,输出重复和保存费德的诊断。共享 Audio Visit 测试,并报告每个 Comp 的第一次不一致性。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将讨论该地区的费德总干事和资产框架范围的详细诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと無音のvalidator診断"></a>
## 2026-11-27 — M1 Core MIDI Comp 笔记链接与无声的Validator诊断

- 固定 5.4.0 `takeNoteLink51` 根据Take/Comp §6、§7的继承,在两个SDK的Core Validator中,将两端链接、组重复、输出Note ID的碰撞和输出门的明显无声侵入报告与JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理Audio Comp的转换窗口、输出重复和费德长的Validator诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcomp実体化済み出力validator診断"></a>
## 2026-11-27 — M1的Comp实体化出力Validator诊断

- 固定 5.4.0 的继承Take/Comp 参见 § 4 、§ 6。在 SDK 中的输出无属、属、区域、保存旗、管理对象的重复使用和 MIDI 输出剪辑的重复报告与 JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Core MIDI Comp的笔记链接和明显无声。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcomp編集マップvalidator診断"></a>
## 2026-11-27 — M1的Comp编辑地图Validator诊断

- 固定 5.4.0 `midiCompRegion51`生產率 0.7 `audioCompRegion51` 和继承Take/Comp 参见第 5 条。在SDK的Core和Production Validator中,编辑地图的差距、重复、范围之外,候选人和Take的响应和无声区之间的参考报告与JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,将处理实体化出力无存在、属、保存时旗的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のtake-group区間validator診断"></a>
## 2026-11-27 — M1的Take Group区Validator诊断

- 基于固定 5.4.0 的继承Take/Comp §3、§4 ,在SDK的Core和Production Validator中,将同一所有者的组重复、同一Take的候选重复、参考和属范围、未属资产的重复报告与JSON Pointer。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Comp编辑地图的区域分布和候选参考的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のsectionアンカーと親takeのvalidator診断"></a>
## 2026-11-27 — M1的Section anchor和父母Take的Validator诊断

- 基于固定 5.4.0 的继承Take/Comp §3、§4 ,在Core 和Production 的 SDK Validator 中,将与 JSON Pointer 报告 Section Anker 不一致、Take ID 重复、父母参考的缺陷和循环。分享了重生和测试。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将讨论群体和候选人区域和属范围的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のlive選択と履歴のvalidator診断"></a>
## 2026-11-27 — M1的现场选择和历史的Validator诊断

- 固定 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` 和继承Take/Comp 参见 § 9.2  § 12。在SDK的Core和Production Validator中,与JSON Pointer一起报告现场候选人和重量和历史顺序的诊断。分享了重生和测试。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理Section anchor和父母Take参考诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio保存済みvisit上書きvalidator"></a>
## 2026-11-27 — M1 的 Production Audio 保存 Visit 上写 Validator

- 固定 5.4.0 `takeVisitSelection51` 和继承Take/Comp §9.1 ,两SDK的包Validator保存了音频上写的重复,参考错误,不有效的来源选择和非交叉诊断。返回生产的文档通道和参考位置,设定了默认100,000的工作上限。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是直播政策和历史发生点的诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio保存時選択validator"></a>
## 2026-11-27 — M1 的 Production Audio 存储时选择Validator

- 固定 5.4.0 的Production 0.7 和继承Take/Comp § 4–6 的存储时选择诊断,从 SDK 的包 Validator 获得。文件通道,JSON Pointer,对象ID返回,并保持了传统的照明诊断代码。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是关于Audio Visit上写的参考诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-take-group-validator"></a>
## 2026-11-27 — M1 Core Take Group Validator 可供使用

- 固定 5.4.0 的继承Take/Comp §4 和 §5 符合的限制Validator 添加到两SDK。通过诊断代码和 JSON Pointer 返回组、Comp ID、所有权跟踪和存储时选择问题,并共享有限Visit 查看和测试。
- STATUS、D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来将Production Audio存储时选择诊断连接到包Validator。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のtake-group識別子と保存時選択"></a>
## 2026-11-27 — M1 的 Take Group ID 和保存时间选择

- 固定 5.4.0 的继承Take/Comp 参见 § 4·§ 5。在 SDK 的 Core Visit 照明中,无论跟踪的实现政策如何,都要检查组 ID、所有者跟踪、保存时的Comp 参考。除了现有音频诊断之外,还检查了集团所有渠道的缺陷和种类违规。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,Validator将处理Take Group的诊断和发生点。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のtake-group-live選択と選択履歴"></a>
## 2026-11-27 — M1 的 Take Group Live 選擇與選擇歷史

- 固定 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` 和继承Take/Comp 参见 § 9.2  § 12。在SDK中,检查现有现场候选人和重量、历史顺序,并保持历史的删除ID。共享音频直播和测试。
- 如果有限的候选体重总数超过数字范围,则音频直播选项将以最大重量调整比例。D6-111、响应范围、API、验证例更新。
- 建筑型测试、测试案例的执行和公开未进行。下面是处理Take Group的识别和存储时选择的一致性。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-take区間所有"></a>
## 2026-11-27 — M1 的 Production Audio Take 區域所有

- 固定 5.4.0 的生产 0.7 `audioTake51`、`audioTakeGroup51` 和继承Take/Comp 参见 §3·§4。在两个SDK中,检查相同的Take内候选人、相同频道的组、未属区域和组的半开放间隔的重复。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是直播选项和历史的当前和过去参考。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compクロップのフェード包絡"></a>
## 2026-11-27 — M1的Audio Comp克洛普的Fed包装

- 固定 5.4.0 的Production 0.7 RegionFeed 规则和继承Take/Comp 参见第 8 条。兩個SDK的原始福德是否會保持在電力中,或者因為切断了一部分燈,並且不能用現有區域的福德表達。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试、例的执行、音频编码、公开未进行。下面是关于Audio Take中的候选区之间的重复和频道内的组范围。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のaudio-compクロップのゲインと端数フレーム"></a>
## 2026-11-27 — M1的Audio Comp克罗普的基因和端数框

- 固定 5.4.0 的 生产 0.7 区域 `gainDb` 和继承Take/Comp 参见第 8 条。兩個 SDK 將保存基因一致和可計算的理想框範圍返回分別項目。点数以准确的字符串组返回,不会进行旋转或保存数据的更新。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试、例的执行、音频编码、公开未进行。接下来,我们将讨论原来的Fed包的维持和表达可能性。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-compクロップ照合"></a>
## 2026-11-27 — M1的Production Audio Comp

- 基于固定 5.4.0 的Production 0.7 和继承Take/Comp §8 ,在两个SDK 相应的单个候选人无转换区域输出。fit 是开始位置和速度,native 是按 tempo 积分检查开始位置和疲劳考虑后结束位置。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、编码、公开未进行。接下来,我们将讨论基因和端数框的近似披露。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-comp構成regionの素材範囲"></a>
## 2026-11-27 — M1 的Production Audio Comp 配置区域的资产范围

- 基于固定 5.4.0 的Production 0.7 Region·audioSource 和继承Take/Comp §8 检查候选人和全输出组范围,总费德长和宣言框范围。共享现有资产框架上限测试。
- D6-111、响应范围、API、验证例更新。建筑型检查、测试、例的执行、编码、公开未进行。接下来,我们将处理native/fit的克罗普位数和利率测试。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproduction-audio-comp線形出力フェード"></a>
## 2026-11-27 — M1的Production Audio Comp线形输出费

- 固定 5.4.0 的Production 0.7 Region 和继承Take/Comp §8 基于,在 SDK 两者 `regions` 出力重复、宣言窗、费德总裁一致检查。音频和存储值不会改变。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理该地区的费德总干事和存码资产的范围。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproduction-audio-compトランジション窓"></a>
## 2026-11-27 — M1的Production Audio Comp转换窗口

- 固定 5.4.0 的生产 0.7 `takeTransition51` 和继承Take/Comp 参见第 8 条。在两SDK中,检查转换窗口的连接点,两个候选人的源点范围,窗户之间的重复和输出模式的整合。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理实体化区域的重复和保存费德的整合。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-comp編集マップ"></a>
## 2026-11-27 — M1的Production Audio Comp编辑地图

- 固定 5.4.0 的生产 0.7 `audioComp51`、`audioCompRegion51` 和继承Take/Comp参见第5条第6条。兩個SDK的Audio Visit 會議保存的Comp的整個區域覆蓋,檢查候選區域的參考和區域內包,源與出口的無合併。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,检查过渡窗口的连接点、候选范围和输出模式。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のproduction-audio-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 的 Production Audio Take Group 安卡和父母参见

- 固定 5.4.0 的生产 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` 和继承Take/Comp 参见 §3·§4。与Core MIDI在SDK中分享了 Section anchor的交叉、父母参考的集体内解决和循环测试。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是Audio Comp编辑地图的区域、候选参考和转换界限。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の保存済みproduction-audio-visit上書き"></a>
## 2026-11-27 — M1 保存的Production Audio Visit上写作

- 固定 5.4.0 的生产 0.7 `audioTakeGroup51`、`takeVisitSelection51` 和继承Take/Comp 参见第 9.1 条。在 SDK 中,还可以检查存储在另一个有限Plan/Visit 中的 Audio Comp 上的字体。在Core和Audio上分享了组一致性和源区之间的测试。
- 修正了源区之间的共通化和偏离的音频区间助理的参考,并将Visit总干事和照会Tick变成另一个变量。D6-111、响应范围、API、验证例更新。
- 建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理Audio Take Group的Section anchor、父母参考和Audio Comp地图。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の保存済みcore-midi-visit上書き"></a>
## 2026-11-27 — M1 保存的 Core MIDI Visit 上写

- 固定 5.4.0 `takeVisitSelection51` 并参见集成手册的继承Take/Comp §9.1。兩個SDK,固定跟踪保存的有限計劃/訪問,組重複,Comp参照和來源區間的交叉檢查。源区解决方案与现有Audio Visit 图像共享。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,将同等测试应用到Production Audio Take Group的存储上文。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-take-groupアンカーと親参照"></a>
## 2026-11-27 — M1 Core MIDI Take Group 安卡和父母参见

- 固定 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` 和統合手冊的繼承Take/Comp §3·§4 參考。在SDK中,检查安卡的参考解决方案和源区之间的交叉,组内父母的参考和循环。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,包括其他有限计划在内的保存时Visit上写的参考检查。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-takecomp-clip重複"></a>
## 2026-11-27 — M1 Core MIDI Take/Comp Clip 重复

- 固定 5.4.0 `clip`、`midiTake51`、`midiComp51`、`midiTakeGroup51` 和整合手册的继承Take/Comp参见 §3、§4、§6。
- 兩個SDK的固定訪問會,檢查同一Take內的候選人、同一Comp內的出口、同一Track的團體之間的重複以及與不屬於的Clip的半開間隔。保持保存顺序。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理 Section 安卡,父母Take 参考和循环,以及剩余的Comp 输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit入口bank-select"></a>
## 2026-11-27 — M1固定Visit入口银行选择

- 固定 5.4.0 `controlChangeEvent`、`programChangeEvent` 和統合手冊的繼承Core §86·§92 參考。在两个SDK中,每个输入的程序变更,将相同逻辑路径的前进CC 0、32连接起来,区分缺陷和顺序的冲突。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是Take和Comp的Clip区之间的重复,以及剩下的Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit入口midi値"></a>
## 2026-11-27 — M1的固定Visit入口MIDI值

- 固定 5.4.0 `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` 和統合手冊的繼承Core §86·§92 參考。在两SDK的入口列表中,报告逻辑路径和参数的最终输入值,并将最大顺序密钥的冲突视为未解决。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,我们将处理银行选择和程序变更的响应,以及剩余的Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit入口midi順序キー"></a>
## 2026-11-27 — M1的固定Visit入口MIDI顺序密钥

- 固定 5.4.0 的 MIDI 事件定义和集成手册的继承 参见 Core §86 和 §92 。报告 CC、Program Change、Pitch Bend 的序列密钥,记录在连续区域之间的输入中,并在相同的逻辑路径上区分冲突和路径未解决。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理入口所描述的状态和剩下的Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit-midi論理経路"></a>
## 2026-11-27 — M1的固定Visit MIDI逻辑路径

- 固定 5.4.0 `midi`、`midiBus`、`trackMidi` 和统一手册的继承Core参见 §82-84,§92和§96。
- 兩個SDK的初始狀態警告,報告論理巴士的参考狀態和實用渠道。保持事件的存储值,并补充单频道跟踪错误。物理端口和设备的状态保持不解决。
- D6-111、响应范围、API、验证例更新。SDK建型测试、测试、例案的执行和公开未进行。接下来,我们将处理入口Tick中所描述的事件顺序和Comp输出剩余的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-comp-noteリンクと明示的無音"></a>
## 2026-11-27 — M1 Core MIDI Comp 笔记本链接与清晰无声

- 固定 5.4.0 `takeNoteLink51` 基于Take/Comp §6、§7的统一手册继承,在两SDK中检查笔记链接的两端和组重复,输出门和无声区之间的交叉。
- D6-111、响应范围、API、验证例更新。建筑型测试、测试案例的执行和公开未进行。接下来,MIDI Bus和频道的解决方案,明确的初始状态,Comp输出的剩余意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のcore-midi-compマップ検査"></a>
## 2026-11-27 — M1 Core MIDI Comp 地图测试

- 固定 5.4.0 `midiCompRegion51` 并参见集成手册的继承Take/Comp §5。
- 兩個SDK的固定訪問清單,檢查Comp地圖的整個區域間覆蓋、保存順序、來源的Take/Clip属性和區域內包、silence的参照禁令。
- D6-111、响应范围、API、开发人员确认例更新。建筑型测试、测试案例的执行和公开未进行。下面是按照第6条、第7条的笔记链接和明确无声检查,MIDI路径和初始状态诊断。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の外部midi初期状態の警告"></a>
## 2026-11-27 — M1的外部MIDI初始状态警告

- 固定 5.4.0 Core `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` 并参见集成手册的固定Visit的发音和切断规则。
- 兩個SDK的固定訪客會議將在連續區域開始之前的對象事件分開為外部MIDI初期狀態警告。目前,Tick的事件列表和原件保持。
- D6-111、API、响应范围和开发人员确认例更新。建筑型测试、测试案例的执行和公开未进行。下面是处理Comp地图的参考、区域验证以及明确的MIDI路径、初始状态的照明。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の固定visit-clip-choice選択"></a>
## 2026-11-27 — M1 的固定Visit Clip Choice 选择

- 固定 5.4.0 Core `clipChoices`、`clipChoiceGroup`、`clipCandidate` 和整合手册的继承Core参见第67条,第77条。
- 在SDK中处理当前的明确候选人和null,保持Clip存储时有效状态。如果多个群体参见非当前或相同的剪辑,则将相关固定跟踪报告为不响应。
- D6-111、响应范围、API、开发人员确认例更新。建筑型测试、测试案例的执行和公开未进行。下面是对外MIDI的初始状态和Comp输出的意义验证。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1の固定visit-core-midi-comp選択"></a>
## 2026-11-27 — M1的固定Visit Core MIDI Comp选择

- 固定 5.4.0 Core `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` 和整合手册的继承Take/Comp参见第6条,第9.1条。
- 兩個SDK的固定Visit照明保存時Comp、Plan/Visit不同Comp、清晰無聲解決,處理實現的Clip的Note門和MIDI引用。保持原始和保存旗帜。
- D6-111 更新了 SDK 兼容范围、API 和开发人员确认例。建造、类型检查、测试、确认例的执行、音声处理、公开未进行。
- 下面是由继承Core §77的Clip Choice选择解决方案,外部MIDI初始状态,Comp输出的意义验证。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のfixed-visitノートゲートとmidi参照"></a>
## 2026-11-27 — M1的固定访问笔记门和MIDI参见

- 固定 5.4.0 的 Core Track、Clip、Note、midiEvent 定义和集成手册的固定Visit 中的发音、连续连接和切断。
- 在SDK中,检查指定的Tick的门和MIDI参考,并区分连续区域的持续、切断、有条件的可能性和未活跃的对象笔记。Core Take/Comp 和 Clip Choice 的对象跟踪可在本报告中列出不符合的列表。
- D6-111,API,手册和例子更新。建筑型测试、测试、音声、MIDI输出、例子的执行和公开未进行。
- 接下来的时间将处理Core侧有限Visit的Take/Comp输出、Clip Choice和MIDI初始状态。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の有限visit-core-track入力条件"></a>
## 2026-11-27 — M1的有限Visit Core Track输入条件

- 固定 5.4.0 的 Core 5.4.0 performancePlan、visitPart、Track.enabled 定义和集成手册的有限Visit、Production 频道和音源的独立性。
- 在 SDK 的有限Visit 通讯中,Track 的有效状态、Part/默认实施政策、兼容频道和Solo Master 路线旗帜将返回。Score 独立处理输入和生产区。
- D6-111、API、手册和验证例更新。SDK 构建、类型测试、测试、例子执行、音频处理、公开未进行。
- 接下来的会议将讨论在 Fixed Visit 中使用的Clip 的有效性和 Notes/MIDI 事件的发音和切断界限。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の有限visit内tickとproduction再生前提の合成"></a>
## 2026-11-27 — M1的有限Visit内Tick和Production再生前提合成

- 固定 5.4.0 的继承Take/Comp §9.1 和 Production 重新输入 §24.1–3 见。
- 在兩個SDK中,Visit 相對的 Tick 被描述為原來源Tick,並將選擇Comp 的 Tick 分數和當時的Production 狀態列入同一圖片。管理区域存储时只在阅读时写上图,并保持普通区域的自动化和存储数据。
- D6-111,API,开发者手册和例子更新。建造、类型检查、测试、例子执行、语音处理、公开未进行。
- 下次,有限Visit的Score由Track输入条件将与Production Region独立跟踪。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のsolosolosafeソース選択"></a>
## 2026-11-27 — M1的Solo/SoloSafe源选择

- 固定 5.4.0 集成手册的继承 参见Production §22.1–3 并记录了旧可携带选举候选人的位置在 6.0 草案。
- 在SDK中,从指定的Tick的输出和有效的Send到Solo bus的接入,反映了Track/audioTrack的Solo和SoloSafe。選擇後的主路候選人和關鍵信號候選人報告,並且不確定實際信號或聽力。
- D6-111,API,开发者手册,确认例子更新。建造、类型检查、测试、例子执行、语音处理、公开未进行。
- 下次将有限Visit的选择、源位数和指定Tick的Production状态结合在一起。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の指定tickの出力センドサイドチェーン"></a>
## 2026-11-27 — M1 指定 Tick 的输出、Sand 侧链

- 固定 5.4.0 集成手册的继承 参见生产的mute Sidechain 自动化规则和 § 22.3 的候选人描述。
- 两个SDK指定Tick报告输出/Sand/侧链的局部条件添加。连接Sendenabled、mute、followMute、设备enabled,并检查音频输出路径的master到达。根据条件可用,但通常不添加输出路径。
- D6-111,API,开发者手册和例子更新。建造、类型检查、测试、验证例、音频处理的执行、公开未进行。
- 下次将讨论Solo/SoloSafe的来源选择和侧链和主机信号可用性之间的差异。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1の指定ソースtick再生前提"></a>
## 2026-11-27 — M1 的指定源Tick 重生前提

- 固定 5.4.0 继承 生产自动化 Take/Comp 保存时选择和docs/PORTABLE_DSP.md §2 的有效/Bipass 规则见。
- 兩個SDK都加入了單一源Tick保存選項、區域/渠道轉換機器控制的閱讀專門合成。检查普通区域的混合解除和动态启动的设备的直接资产前提。频道穆特将独立报告资产的需求。
- D6-111、API、手册和验证示例更新。依赖引入、建造、型检、测试、音声处理、公开未进行。
- 接下来的时间将跟踪实用路由条件,包括Send有效值和侧链的followMute。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のソースtick-productionオートメーション"></a>
## 2026-11-27 — M1 源 Tick Production 自动化

- 固定 5.4.0 集成手册的继承 生产自动化和 §24.3, Take/Comp 管理区域规则, 生产 0.7.0 的自动化和自动化目标。
- 在 SDK 中,从源Tick 返回点、维持、线形补充和静值。在第一点之前,明确了OPAC设备值或区域区外的值,拒绝对象的模糊性、重复列点、类型和值区的不一致性。
- D6-111,API,手册和使用例更新。建造、类型检查、测试、例子执行、音频处理、外部公开未进行。
- 接下来的评估值将与频道/区域突变和设备选择相匹配,并符合指定的时间的播放前提。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のnative位相とフレーム窓枯渇"></a>
## 2026-11-27 — M1的native位面和框窗枯燥

- 固定 5.4.0 的 Take/Comp §9.1 , 集成手册的旧Production §24.2 , Core 5.4.0 速度, Production 0.7.0 audioSource 参见。已在 D6-111 中记录了前候选人的状态。
- 在 SDK 中,从区域的原始开始开始积累原速率,并报告原型模式的理想框架位置和宣言窗口的枯燥。分析的Binary64 BPM的合理数操作,显示速度不明、甲状数据不足、准确度上限。
- D6-111、API、开发者手册和预期值更新。SDK 构建、型检、测试、验证例、音频处理、公开未进行。
- 下次处理Production自动化的源Tick评估,以及在第一点之前未解决的设备值。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のvisit境界とfitモードの理想フレーム位相"></a>
## 2026-11-27 — M1的Visit界限和Fit模式的理想框架位置

- 查阅了 5.4.0 的 docs/COMPLETE_MANUAL.md 中 Take/Comp 第 9.1 节和继承的 Production“Performance Plan re-entry”第 24.1–2 节，以及 Production 0.7.0 中的 audioRegion。
- 在 SDK 中,报告原源区、Visit内相对Tick、连续、切断、Visit开始。使用区域的原始位置,计算Fed评估Tick Offset和Fit模式的理想框位置的准确分数。Native 模式将返回原始框窗口。
- D6-111,API,开发人员手册和预期值更新。SDK 构建、类型测试、测试、例子执行、音频处理、外部披露未进行。
- 下次为native模式积累原源 tempo,并确定框窗口枯燥。接下来,我们将处理源Tick的Production自动化。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の自由ライブcomp選択"></a>
## 2026-11-27 — M1的自由直播Comp选择

- 固定 5.4.0 的docs/COMPLETE_MANUAL.md 继承Take/Comp §9.2 和 Production 0.7.0 的takeLiveSelection51 和takeLiveCandidate51 见。
- 在 SDK 中,您可以选择 Fixed、Manual、Cycle、Random 和 Weighted。检查候选人ID、重量和主机输入。如果没有所需的启动号码、提取值或未找到指定的Comp,则有理由返回保存时选项。没有启动、保存旗帜更新或有限Visit的更改。
- D6-111、API、开发者手册和代码例子更新。SDK 构建、类型测试、测试、例子执行、音频处理、外部披露未进行。
- 下次将继续处理有限Visit的连接、切断界限和源时及位相,明确重复处理的前提。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の有限visitと音声compのソース区間"></a>
## 2026-11-27 — M1 的有限Visit 和音频Comp 的源区

- 在固定 5.4.0 的docs/COMPLETE_MANUAL.md 中继承Take/Comp §9.1–2,Core 5.4.0 的performanceVisit・performancePlan,Production 0.7.0 的takeVisitSelection51 和audioTakeGroup51 见。
- 并添加了两个SDK的API,指定有限Plan/Visit。将清晰的写作和保存选项与无音区分,并在非连续的源区内投影通常区域和选择Comp的实体化输出。将交叉定数设置为上限,保存时数据不会改变。
- D6-111,API,开发者手册更新。SDK 构建、类型检查、测试、验证例的执行、音频处理、外部披露未进行。
- 接下一次,我们将检查自由直播选择的政策,并处理Visit边界的源状态、位置和自动化。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のネイティブ装置状態と保持レンダー"></a>
## 2026-11-27 — M1的原始装置状态和维护雷达

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §2·§13,docs/COMPLETE_MANUAL.md 的继承设备状态规则,Production 0.7.0 的stateAssetId 和 Portable DSP 1.0.0 的 RenderAlternative 见。
- 在 SDK 中,报告设备状态的pluginState 用途和连接,保存时的 native 选择的必要性。保留列表将结合 Production Pin、设备、图、资产、区域源频道和Tick 范围,并将保留时的区域选项结合起来。
- D6-111,API、使用例和手册更新。建造、型检、测试、使用例的执行、音声处理、公开未进行。
- 下次讨论有限Visit的选项上写和直播选项规则。实际播放、替代列车配置、原信号阻止的完整检查、正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1の保存時audio-region選択と素材前提"></a>
## 2026-11-27 — M1 存储时 Audio Region 选择和资产前提

- 固定 5.4.0 的 docs/COMPLETE_MANUAL.md 中的继承Take/Comp “Materialized output, saved flags and atomicity” § 6 , Production 0.7.0 的 audioRegion、audioTakeGroup51、audioComp51 见。
- 兩個SDK的保存時播放前提,加入了普通非穆特區和選擇Comp的實體化出口的直接資產檢查。区分候选人、非选项的Comp输出、突变的普通区域,并报告参见和保存旗帜的矛盾。在选择中,DSP将结合现有设备的不同结果。
- D6-111,API,手册,例子更新。构建、测试、测试、例子执行、音频处理和在GitHub上发布的信息未进行。
- 接下一次将合并本地租赁器的设备状态和替代租赁器的历史,然后处理Visit/Live选择和时间条件。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproduction宣言ルーティング"></a>
## 2026-11-27 — M1的生产声明路由

- 固定 5.4.0 的 docs/COMPLETE_MANUAL.md 继承的Production 输出、Send 侧链规则和 schema/ostf-production-session-0.7.schema.json 的频道、Send 侧链连接。
- 在 SDK 中的两个输出、Send 和 Side Chain 连接的声明图表。记录了参考和设备所有与对象类别的不一致性,并检查了 5.4 声明循环,包括无效设置的边缘。路由时间不评估。
- D6-111 更新了 API 参考、开发人员手册和使用例。建造、类型测试、测试、使用例的执行、公开未进行。
- 接下来的时间,你会确定选择的路由方式和实际的音频区域的播放前提,并将其区分为只剩下的替代资产。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のproductionスロットと必須サイドチェーン"></a>
## 2026-11-27 — M1的生产插槽和必需侧链

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §2–3,docs/COMPLETE_MANUAL.md 中继承的Production 设备和侧链规则,以及Production 0.7.0 的 channel/SidechainConnection。
- 在 SDK 中,使用 DeviceIds 识别可携带设备的插槽,并将 Effect/utility 的图形宽合并。检查 targetPortId 的准确响应、音源、宽度、重复和禁用设置,并报告缺乏有效连接的必需端口。
- D6-111,API,开发者手册添加。SDK 构建、类型测试、测试、例子执行、音频处理、公开未进行。
- 下次将生产的输出路线、桑德和侧链依赖合并,以确认循环和选择时的重复要求。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のdsp型付き接続と瞬時循環"></a>
## 2026-11-27 — M1 DSP 型连接与即时循环

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §3–4 和 schema/ostf-portable-dsp-1.0.schema.json 的 Channels、InputPort、Connection 节点的定义。
- 在SDK中,选择图的信号类型、宽度、端点和名称端口、必需输入、本输出的连接进行检查。除即时依赖外,在正框延迟进入周围,检测所有节点的循环。出力祖先使用原始线路。
- D6-111 和 API 手册添加了预期值。只有源创建和参考,建筑、型测试、测试、例子执行、音频处理、外部公开未进行。
- 下次将Production频道与选择设备的插槽宽连接,检查侧链端口ID宽和必需输入。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のportable-dspデバイス選択と出力依存"></a>
## 2026-11-27 — M1 可携带 DSP 设备的选择和输出依赖

- 固定 5.4.0 docs/PORTABLE_DSP.md §2–4·§11.2、生产 0.7.0 设备和可携带 DSP 1.0.0 连接样品播放器的定义。
- SDK 添加了静态可携带选项和图形ID、角色、生产线的合并、连接端点和图形输出测试以及输出先祖列表。5.4 按照所有节点的评估,选择图中的资产参见不会被输出先祖削减。在有效的Bipass中保持。样品玩家的声明圈区也被检查。
- D6-111、API、手册、使用例更新。只确认源。建造、型测试、测试、例子执行、音频编码、外部公开未进行。
- 接下来的次要检查端点的信号类型、宽、必需端和延迟除外的即时因果顺序。接下来,将其扩展到生产频道和侧链。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のdsp素材メタデータとグラフ範囲"></a>
## 2026-11-27 — M1 的 DSP 资产 甲状数据和图表范围

- 固定 5.4.0 的 docs/PORTABLE_DSP.md §9.3 、§11.2、可携带 DSP 1.0.0 的 Kernel、SamplePlayerNode 图形定义、Production 0.7.0 的 audioSource 定义。
- 在SDK中,外部FIR指数的声明工作长、样品播放器和音频IR的速度频道源框区之间进行检查,并以独立的结果报告连接状态。直接的资产参考中添加了 DSP 图标 ID,并在使用例中添加了图标 ID 列表。
- 更新 D6-111 和 API 开发者手册。只有源确认,依赖安装、SDK 构建、型测试、测试、例子执行、音频编码、公开未进行。
- 接下一次,我们将跟随Production设备的列表选择和图表内线,并检查每个操作的资产包。样品播放器的旋转区域也加入了测试对象。正式标准和SDK的发布准备尚未完成。

<a id="2026-11-27--m1のexpressionportable-dsp素材参照"></a>
## 2026-11-27 — M1 的Expression、Portable DSP 资产

- 固定 5.4.0 的 docs/MUSICAL_EXPRESSION.md、docs/PORTABLE_DSP.md、docs/PACKAGE_AND_MIGRATION.md §3–5 和每个 1.0.0 方案的词汇、修正、证据、FIR 样品播放器、替代音频。
- 兩個SDK的OSTFP測試結果,加上参照元JSON Pointer、對象文件、資產類型、ID、束縛狀態。没有宣言、种类不一致、无束缚、无生产、无生产线的区别。明确的皮因和实体的矛盾,如往常拒绝。
- D6-111 记录了参见点的检查和操作依赖包的区别。在使用例中显示参考结果,并添加了使用固定DSP例的预期值。建筑型测试、测试案例的执行和公开未进行。
- 下次将指数长和Production的样品数据与参考点相匹配,并将其范围限于所选择的图表和处理所需的资产。正式标准和SDK,发布的准备仍在继续。

<a id="2026-11-27--m1の素材台帳とreproducibility依存関係"></a>
## 2026-11-27 — M1的资产记录与Reproducibility依赖关系

- 固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md §3–5,docs/REPRODUCIBILITY.md 的资源和处理依赖规则,继承包的资产绑定规则,Core、Production、Generation、Expression、DSP、Reproducibility 的固定方案。
- 在两SDK中,即使不受Manifest的约束,也会检查每份文件的ID重复、路基特、类型、用途、必需的比特甲数据。返回无束力的声明。Reproducibility 的资源依赖于同一记录中的存在、重复和循环。
- D6-111 记录了用途依赖封闭的思维方式和Production renderedAudio/Manifest 用途的图像挑战。添加了与无关的Core Asset的确认例子。建造、类型检查、测试、例子执行、公开未进行。
- 下次跟踪Expression和Portable DSP实际上引用的资产,并确定操作所需的依赖。所有依赖包,正式标准和SDK的发布准备仍在继续。

<a id="2026-11-27--m1のunicode-zipパス比較"></a>
## 2026-11-27 — M1的Unicode ZIP通道比较

- 固定 5.4.0 的继承手册“OSTF Project Package 1.1”§2、Manifest 1.4.0 的 #/$defs/path、Unicode 15.0.0 CaseFolding 和UAX #15 参见。
- 兩個 SDK 添加了 UTF-8 與 11 位,分配的 Unicode 15.0.0 尺寸值和 NFC 測試,固定案例文件夹的名稱衝突和先祖檔案測試。中央和地方的名字是生工作,Manifest完全一致。
- 在带的CPython中检查了Unicode数据版本,并在tools/build_unicode_paths.py中创建了两种语言的比较数据。并将 Unicode 许可证列入每个 SDK。SDK的构建、类型测试、单位测试、使用案例和匹配测试的执行、公开未进行。
- 接下来的时间将处理公司资源声明和未解决依赖,并明确资产依赖关闭。ZIP的其他字符代码、附加字段、可变长度、ZIP64、伴侣完整检查、正式标准和SDK的发布准备仍在继续。

<a id="2026-11-27--m1のmanifest構造と補助文書の照合"></a>
## 2026-11-27 — M1的Manifest结构和辅助文件的合并

- 固定 5.4.0 schema/ostf-package-manifest-1.4.schema.json 的路径 每个描述字符allOf,docs/PACKAGE_AND_MIGRATION.md §1–2,继承手册的辅助文件位置,参见每个辅助格式的路径识别字符。
- 兩個 SDK 都添加了Manifest 1.4.0 的關閉路線描述、必須鍵、任意和外部資產的任意 SHA-256 測試。Generation Exchange 1.0/1.1、Efficient Exchange 1.0、Implementation Profile 1.0 和 Lite 1.0 的辅助文件在角色、宣言版和实体识别符的结合下保持不透明。
- D6-111 更新了 SDK 文件,并添加了一例形式识别器不一致的例子作为作者创作的确认案例。依赖引入、建造、类型检查、测试、例子执行、外部公开未进行。6.0 格式和 SDK 尚未完成。
- 接下来,选择用于Unicode的ZIP通道比较的案例文件夹的定义和数据版本,并将其与SDK相结合。附加字段和合作伙伴的含义检查,资产依赖关闭后续。

<a id="2026-11-27--m1のデータディスクリプタとzip64"></a>
## 2026-11-27 — M1 数据显示器和 ZIP64

- 固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 第1和 `docs/COMPLETE_MANUAL.md` 基于其继承“OSTF Project Package 1.1”§2、PKWARE APPNOTE §4.3.9、§4.3.14–16、§4.5.3 ,在两SDK中实施了与数据显示器相匹配的处理,无论有签名。中央指南、CRC、仓库主管和部署主管一致时,只能继续前进。
- 单磁盘固定长的ZIP64终端记录,路由器,成员添加0x0001额外的字段,64位磁盘。保持数字上限和部署前范围检查。Unicode 通道、其他附加字段、可变长 ZIP64 终端和多磁盘不适用。更新 D6-111。
- `examples/sdk/author_ostfp_descriptor.py` 添加了小型ZIP32和会员单位ZIP64输入生成例子。编写代码、规格、文件和源确认。SDK和生成案例的执行、建造、型测试、测试、合适验证、公开未进行。
- 接下来,我们将以两种语言查看Manifest 1.4.0的关闭对象领域类型和已知的辅助文件。接下来,我们将讨论Unicode的路径比较和资产和合作伙伴的依赖包。正式标准和SDK的发布尚未完成。

<a id="2026-11-27--m1のostfp読込m2の参照検査score投影"></a>
## 2026-11-27 — M1的OSTFP阅读,M2的参考测试,Score投影

- 基于固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` 继承“OSTF Project Package 1.1”§2-6和Core的歌曲参考规则,`docs/SDK_CONTRACT.md` 二、四、六、八、`schema/ostf-package-manifest-1.4.schema.json`、`schema/ostf-5.4.0.schema.json`、`schema/ostf-production-session-0.7.schema.json` 目前的各个公司。
- 兩個 SDK 都加入了 ZIP32 中央目錄、地元頭部會員範圍、Stored/Deflate、CRC-32、顯示的檔案會員數、開放量最高限、Manifest 1.4.0 和 Core 5.4.0 的會員範圍。SHA-256 和资产管理员确认,并通过文件通道、类型、ID 解决明确的关联。保留元ZIP和每个成员的完整字符串,并显示不透明的文件和未解决的外部资产。
- 開始 M2 並從歌曲地圖資料中檢查向 Melody Track Lyrics 文書的参考。作为转换器的第一条路径,我添加了Score投影到Core 5.4.0,留下旧OSTFP和遗弃成员列表。编辑、Lite 转换、旧版转换未实施。
- D6-111 记录了 Unicode Pass 的比较规则和 ZIP 功能的响应范围。现行安装仅限于没有ASCII通道、附加字段和数据显示器的单磁盘ZIP32。SDK 版本和原始文件的格式识别器保持。
- 工作仅用于阅读固定文件、计划和本地来源,编写代码、文档和使用例子。SDK 安装、构建、类型测试、测试、例子执行、计划验证、相互操作、DSP 和 AI 执行未进行。GitHub 和包装发布也没有进行。
- 下次将与签名/无数据显示器和ZIP64的小固定例子相匹配,并扩展SDK的地质测试。接下来,处理完整的Manifest结构,Unicode通道,伴侣的意义和必需处理要求,资源封锁。M2在Core上增加了参考和时间测试后,实施了未经旧的黑客的有限编辑。C++/Rust 是 Studio 的实代码和主机界限的确认。正式发布6.0 SDK 尚未完成。

<a id="2026-11-26--m0完了m1の入力検査と原本保存"></a>
## 2026-11-26 — M0 完成、M1 输入测试和原始保存

- `python` 和 `py` 因为我无法使用PowerShell。 `Get-FileHash` 和 `Expand-Archive` 我用了。固定ZIP的SHA-256、长度和89文件的所有SHA-256、长度和总文件数量 `baseline.lock.json` 我同意了。以前的ZIP没有改变。
- 5.4.0 的依据是 `reference/ostf-5.4.0/` 是的 `docs/SPECIFICATION.md` §1–3、`docs/SDK_CONTRACT.md` 二、四、八、九、`docs/IMPLEMENTATION_PROFILES.md` 3、第6至9条,`docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` 继承人OSTFP §1 - 2 ,`schema/ostf-5.4.0.schema.json` 路线和 `song/timeline/harmony/lyrics` 定义。下一篇: 宣言的进程 `schema/ostf-package-manifest-1.4.schema.json` 要看见。
- TypeScript 和 Python 添加了 Core 5.4.0 的曲名、PPQ 获取、输入上限、重复密钥、数字、必备收藏的测试、原始保存例和OSTFP 初始标题的测试。Validator 的输入测试和 Converter 也使用的字节保持的共同基础,格式间转换尚未实施。
- D6-110 提出了测试、合适判断、原始保存和转换结果的意义。SDK API、开发者手册和 5.4 全参考手册样本的参考路径。6.0 的原始格式和图表识别器尚未确定。
- 按照启动指示,SDK安装、构建、类型检查、测试样本执行、计划验证、DSP、AI执行未进行。Git 命令无法使用,即时下载此文件夹 `.git` 我无法确认。外部公开未进行。
- 接下来,将ZIP中央目录与本地标题结合起来,并在部署之前限制会员数量、通道、压缩方式和尺寸。阅读 Manifest 1.4.0,确认声明与实际数据一致,然后发布Score和资产。接下来,Core的完整结构、参考检查和Lite的明确转换。C++/Rust 是在 Studio 的真实代码和连接条件确认后开始。

<a id="2026-11-26--starter-010の作成"></a>
## 2026-11-26 — 创建 0.1.0 入门包

<a id="実際に作成したもの"></a>
### 真正创造的东西。

- 原始 5.4.0 ZIP 和 ZIP 89 存储文件的字符识别信息。
- 6.0的开发拖拉机,19计划的继承和判断计划。
- TypeScript/Python 的小SDK 模型和未来的使用例和测试。
- Codex的开发规则、初步、重新启动的普朗普特、逐步发展计划。
- 標準資料開發的補助工具,來源分配的ZIP包裝工具。

<a id="実行の記録"></a>
### 执行记录

阅读文件、创建文件和来源、标准文件的拜特识别信息计算、分发文件列表和ZIP创建。基准ZIP的身份是基于保留的工作识别信息。

SDK 的安装、构建、测试、类型检查、计划验证、DSP 雷达、AI 生成和交换服务没有运行。目前尚未在用户的Codex环境中运行标准文件部署工具。

<a id="現在の未完了範囲"></a>
### 目前未完成的范围

原始6.0格式确认、17种音乐SDK合同API、5.4 Core/OSTFP的SDK下载和保存、相互转换、音乐意义验证、DSP生成的实用处理、集成到工作室、远程发布未完成。SDK 中的字符串处理并不意味着这些功能已经完成。

<a id="次に行う具体的な作業"></a>
### 接下来的具体工作。

`prompts/START_CODEX.ja.txt` 准备 M0 到起点,并实施 M1 的 5.4 阅读、保存和写出。请不要从单一变名或同时扩展到所有语言开始。

<a id="次の作業記録の書式"></a>
## 下一篇 工作记录

每個工作中,請記下下列。`STATUS.json` 并将 API 连接表更新。

- 工作日及目标的米尔石
- 参见的准确版本、文件节。
- 已修改的文件和实施范围
- 實際執行的命令和結果(沒有執行未執行)
- 未实施、未验证、应对、环境依赖范围
- 具体的判断,如果需要的话,最小的具体例子。
- 接下来的最小集合

不要自动添加日期或成功结果,而是记录实际工作内容。

[离线参数均衡器](../sdk/portable-dsp/README.md#parametric-eq-wav) · Windows x64 上三项测试通过。按 37 帧和 512 帧分块的输出逐字节一致。

在 Windows x64 上，C++ 均衡交叉淡化以 37 帧和 512 帧分块时，192,000 帧立体声输出一致。尚未验证硬件播放。

立体声和乒乓延迟通过 Windows x64 的脉冲及 PCM16 检查。两个六秒输出的最大残差均为 0.75 个 PCM16 单位。

在 Windows x64 上验证了九组速度与时值的 PCM 输出。十三条无效命令均未生成 WAV。

Windows x64 上两组磁带延迟输出与独立计算的误差均小于一个 PCM16 单位。零湿声保留原始采样。

Windows x64 上三组合唱输出与独立插值计算的误差均小于一个 PCM16 单位。默认和弦合并为单声道后均方根电平降低 0.71 dB。

在 Windows x64 上关闭调制与反馈后，镶边效果抵消了 200 Hz 并保留了 400 Hz 的振幅。正负反馈输出与独立计算的误差均小于一个 PCM16 单位。

在 Windows x64 上验证了移相器的静态 1 kHz 响应和四组调制输出。与独立计算相比，均方根误差小于 0.37 个 PCM16 单位。

在 Windows x64 上验证了震音和自动声像的默认设置及 123.456 BPM 附点八分音符同步。深度为零时保留原始 PCM。

Windows x64 脉冲测试估计房间和大厅衰减 60 dB 分别需要 0.58 秒和 1.75 秒。已验证预延迟、高频衰减、宽度和原声保留。

Windows x64 上板式混响最初的 50 个区间均达到 −60 dBFS。房间与大厅的 WAV 输出与原来逐字节一致。

Windows x64 上七项失真与均衡测试通过。三种失真试听文件与原声的均方根电平差小于 0.001 dB。

Windows x64 上以 8 kHz 更新 44.1 kHz 立体声 PCM24，所有帧均与计算结果一致。37 帧和 512 帧分块的输出逐字节相同。

在 Windows x64 上动态均衡将较强的 1 kHz 音衰减 8.33 dB，同时将 250 Hz 音衰减 0.02 dB。19 项 WAV 测试通过。

Windows x64 上验证了三频段压缩的原声重建、延迟补偿和立体声联动。25 项 WAV 测试通过。

Portable DSP 离线噪声门和扩展器通过了 Windows 上的 31 项相关测试。gate_demo.py 中停顿区间的 RMS 分别下降了 44.24 和 6.27 dB。

Portable DSP 的 De-esser 通过了 Windows 上的 36 项相关测试。双音测试中 6500 Hz 衰减了 7.07 dB，250 Hz 变化小于 0.01 dB。

Portable DSP 的 Transient Shaper 通过了 Windows 上的 41 项相关测试。分别处理合成鼓声后，起音 RMS 提高 4.69 dB，余音 RMS 降低 6.47 dB。

Portable DSP 的 Ducker 在音符间隙保持 12 dB 衰减，乐句后恢复原音量。Windows 上的 46 项相关测试通过。

Portable DSP 的 Stereo Imager 通过了 Windows 上的 52 项相关测试。差分增益在 60 Hz 为 −46.15 dB，在 2 kHz 为 +3.52 dB。

WAV Auto Pan 通过了 Windows 上的 58 项相关测试。120 BPM 每四拍往返一次的输出与示例逐字节一致。

Auto Wah 通过了 Windows 上的 63 项相关测试。反转扫频方向后，双音测试中 400 Hz 和 2400 Hz 的响应互换。

Ring Modulator 通过了 Windows 上的 69 项相关测试。1000 Hz 与 250 Hz 相乘后，750 Hz 和 1250 Hz 边带的峰值振幅均为 0.25。

Windows 上的 PCM 分析、WAV 音高估计和移调共 12 项 Python 测试通过。440 Hz 合成音的估计值为 440.108 Hz。下一步是将结果绑定到源音频以供复用。

Frequency Shifter 通过了 Windows 上的 74 项相关测试。平移 ±200 Hz 后两个音的频率差仍为 600 Hz。

Windows 上 16 项 Python 测试通过。将 WAV 三个窗口中的中间窗口静音后，缓存复用两侧窗口，只重新计算中间窗口。结果与无缓存分析一致。

18 频段 Vocoder 通过了 Windows 上的 79 项相关测试。控制音从 500 Hz 切换到 2000 Hz 后，输出中的主导频率也随之改变。

C++17 频谱测试在 Windows 上通过。全部 513 个频点与直接 DFT 的误差均小于 4e-12。使用已安装头文件的双频带示例输出了五个窗口。

Granular Delay 通过了 Windows 上的 85 项相关测试。固定延迟保留了所有 PCM 采样，反向播放输出与示例逐字节一致。

Windows 两项频谱测试通过。向合成噪声加入 750 Hz 单音后，附近三个频点的总功率上升 46.6515 dB，3000 Hz 附近的变化保留四位小数为零。

Spectral Freeze 通过了 Windows 上的 89 项相关测试。双音测试在两秒时测得 440 Hz 和 1230 Hz 的振幅变化均小于 0.00003。

Windows 上的 WAV 转写通过六项测试。本地日语识别器定位了两段合成语音，静音时无识别结果。

Spectral Delay 通过了含 Spectral Freeze 在内的 94 项 Windows 相关测试。三个同时发声的音被依次错开 150 ms。

Windows 上通过 28 项 Python 测试和两项频谱测试。重复行分别始于 0.15 秒和 0.90 秒，持续伴奏声道拒绝分配两行。

Shimmer Reverb 通过了 Windows 上的 99 项相关测试。输入 400 Hz 且升八度比例为 100% 时，尾音以 800 Hz 为主。

Reverse Reverb 通过了 Windows 上的 104 项相关测试。在 48 kHz 脉冲测试中，混响在原声前 1200 帧结束。

八次合成鼓击均与 5 毫秒起音网格吻合。短促爆点从歌词区间排除，但保留为起音候选。Windows 两次运行共通过 23 项不同的 Python 测试。

Windows 上三项 C++ 测试通过。立体声示例的相关性为 0.60，左右声道平均后保留了 750 Hz，抵消了 3000 Hz。

Windows 上四项 C++ 测试通过。3000 Hz 侧声道音停止后的首个静音窗口实测值为零，平滑值为 0.148304，保持值为 0.176777。

Windows 上通过五项 C++ 测试和四项 WAV 测试。满幅 997 Hz 单声道信号为 −3.01026 LUFS。相位 45 度的 12 kHz 正弦波采样峰值为 −3.0103 dBFS，插值后为 +0.0447 dBTP。

Windows 上通过了 5 项 C++ 和 4 项 WAV 测试。EBU Loudness test set v05 © EBU 中 60 个立体声文件的 312 个绝对读数均在 Tech 3341 的相应容差内。最大绝对误差为 0.04645 LU 和 0.29540 dB。

使用 EBU Loudness test set v05 © EBU 的全部 6 项 Tech 3342 测试均在 ±1 LU 容差内。两段节目实测 4.97822 和 15.01113 LU。Windows 上通过了 5 项 C++ 和 4 项 WAV 测试。

在 44.1 和 48 kHz 下比较四种正弦波，短时响度差均小于 0.004 LU。44.1 kHz 下理论值为 0 dBTP 的正弦波测得 +0.0453 dBTP。Windows 上通过了 5 项 C++ 和 6 项 WAV 测试，与旧版 48 kHz 程序的 40 次比较中 JSON 逐字节一致。

Windows 通过了 5 项 C++ 和 9 项 WAV 与报告测试，48 kHz 的 40 项旧版比较完全一致。44.1 kHz 下与独立的 64 倍 FFT 插值相比，CC0 录音绝对差为 0.005879 dB，五个脉冲的最大绝对差为 0.137762 dB。

Portable DSP 08254fd79 在 Windows 通过六项已安装 C++ 库的独立测试。两种离线混响在另一进程恢复后 PCM 完全一致，与原示例相差最多一个 PCM24 量化单位。未进行实时宿主测试。

经批准从 641dae018 发布 Portable DSP 2026.12.20-rc.1 预发布版。公开 ZIP 的 350 项、七项 Windows 测试和七个 WAV 比较均通过。原 Hall 两个方向的设置和输出均一致。

批准后基于 c225bfe59 发布了 Portable DSP 2026.12.20-rc.2 预发行版。已检查公开 ZIP 的 353 项。Windows 上通过 13 项独立实现比较和另加的 24 项窗口边界检查。公开 ZIP 独立测量的 81920 次调用中有 20 次超过块时长。
