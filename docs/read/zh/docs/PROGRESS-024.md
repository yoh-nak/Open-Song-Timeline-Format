<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-024.md)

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

[全部记录](PROGRESS.md) · 2301–2400

<a id="sdkからサイドチェーンの接続ゲインを保存する"></a>
## 通过 SDK 保存侧链连接增益

TypeScript 和 Python 新增了修改 OSTFP 侧链连接增益的 API。在 Windows 上逐一比对了两套 SDK 输出的成员。原生 CLAP 重新打开后，4,500 帧的输出与独立计算一致。下一步是在 GitHub 的三个操作系统参考任务中验证相同修改。正式发布暂缓。

<a id="保存したサイドチェーンの接続ゲインを編集する"></a>
## 编辑保存的侧链连接增益

Windows 参考宿主保存了检测连接约 6.02 dB 的增益衰减。重新打开后检测信号振幅减半，CLAP 输出与独立计算结果一致。乐曲、WAV 和插件状态逐字节保留。过期修订和针对其他设备的编辑被拒绝。正式发布暂缓。

<a id="clapサイドチェーンの再生結果をos間で照合する"></a>
## 跨操作系统核对 CLAP 侧链回放

比较了 GitHub 的 Linux 记录和本地 Windows 记录。编辑前、保存后及适配器重新打开后的 4,500 帧立体声均逐字节一致，保存内容和路由也一致。新增 CI 任务汇总并比较三个系统的结果。正式发布暂缓。

<a id="clapの保存と再読込を3つのosで共通検証する"></a>
## 在三个操作系统上共用 CLAP 保存和重新打开检查

Linux、macOS 和 Windows 的 CI 接入了同一个参考回放与适配器保存、重开检查。Windows 本地运行通过，并导出保存的 OSTFP、4,500 帧 PCM、路由记录和回执。其他系统的新检查将在 GitHub 上运行。正式发布暂缓。

<a id="clapの保存と再読込をホストアダプターで自動実行する"></a>
## 通过宿主适配器执行 CLAP 保存与重新打开

Windows 上分别启动 JavaScript 参考适配器执行保存和重新打开。检查器核对保存的 OSTFP、4,500 帧 PCM 和路由记录，并拒绝改写输入副本的适配器。GitHub 验证现已配置导出运行结果。正式发布暂缓。

<a id="ホストによるostfpの保存と再読込を照合する"></a>
## 核对宿主保存的 OSTFP 和重新打开后的采集

Windows 参考测试重新打开了 ZIP 成员重新排序的 OSTFP，并确认提交的工程与 4,500 帧 PCM 符合预期的 CLAP 修改。测试拒绝了修改前的音频和包含无关混音增益变更的工程。正式发布暂缓。

<a id="clapの変更前と保存後を別プロセスで照合する"></a>
## 在独立进程中比较 CLAP 保存前后的结果

Windows 参考宿主通过 OSTF Tools 修改阈值和压缩比，并将状态保存到 OSTFP。新进程重新打开文件。前后两次采集的 4,500 帧均符合预期，侧链连接和音频素材保持一致。检查器拒绝用原始音频或记录冒充保存后的结果。正式发布暂缓。

<a id="clapの実ポートと素材参照を接続記録で照合する"></a>
## 在路由记录中核对实际 CLAP 端口与音频输入

Windows 上的 JavaScript 参考宿主加载了 CLAP，并记录实际使用的检测端口、源通道、状态、两个 WAV 区间和输出 PCM。检查器将记录与 OSTFP 核对，即使 PCM 不变，也会拒绝不同的端口、目标、裁剪区间或采集标识。正式发布暂缓。

<a id="ホストのclap出力と入力ostfpを照合記録に残す"></a>
## 在采集记录中保存 CLAP 宿主输出和输入 OSTFP

Windows 测试采集 JavaScript 参考宿主的输出，并生成包含宿主名称、构建版本、输入 OSTFP 和 PCM 标识的比较记录。重新检查时拒绝了不同的输入工程，以及被改成宣称路由已恢复的记录。记录保存 PCM 匹配结果，并将 DAW 内部路由标记为未验证。正式发布暂缓。

<a id="第三者ホスト向けにclap再生の検証セットを出力する"></a>
## 导出供外部宿主使用的 CLAP 回放验证材料

Windows 参考宿主导出了输入 OSTFP、参考 PCM 和验证记录。检查器无需启动插件，即可解析保存的路由和素材，并将 4,500 帧与独立计算结果比较。即使更新哈希值，修改后的 PCM 仍会被拒绝。GitHub 验证任务现已配置导出参考材料。正式发布暂缓。

<a id="clap不在時の3つの方針を照合する"></a>
## 验证 CLAP 不可用时的三种策略

Windows 参考宿主验证了各自保存策略下的原始主输入、静音和暂停预听。同名但 ID 不同，或 ID 相同但格式不同的候选均未被选中。每种策略下编辑乐曲标题后都保留状态和路由。加载原始 CLAP 效果后复现了相同的处理音频。7 项状态回归测试均通过。正式发布暂缓。

<a id="clapが利用できない環境でostfpを編集する"></a>
## 在 CLAP 不可用时编辑 OSTFP

Windows 参考宿主报告插件缺失，并根据保存的旁通策略预听未经处理的主输入。修改乐曲标题并保存 OSTFP 后，插件状态、路由和音频素材仍然保留。新 CLAP 进程逐样本复现了原来的处理音频。7 项状态回归测试均通过。正式发布暂缓。

<a id="javascriptとpythonで同じclap入力を復元する"></a>
## 使用 JavaScript 和 Python 恢复相同的 CLAP 输入

在 Windows 上，两个 SDK 从同一个 OSTFP 独立解析主输入和检测输入的 WAV 裁剪区间。连接和输入区间一致，独立 CLAP 进程输出的 4,500 帧立体声也逐字节一致。7 项状态回归测试全部通过。正式发布暂缓。

<a id="clapの主入力と検出入力を別々の素材から復元する"></a>
## 从不同素材恢复 CLAP 主输入与检测输入

Windows 参考宿主从 OSTFP 中的立体声和单声道 WAV 各恢复 4,500 帧，两者使用不同的保存偏移。左右波形不同时，整块和分块处理仍逐样本一致。释放结束后，两个声道恢复为保存的主输入。15 项 CLAP 测试和 7 项状态回归测试均通过。正式发布暂缓。

<a id="clapサイドチェーンのリリースを複数ブロックで照合する"></a>
## 验证跨块处理的 CLAP 侧链释放

Windows 参考宿主从保存的 WAV 区域读取 4,500 个检测帧。在检测信号首次变为静音处切分，随后按 127 帧分块处理，结果与整块处理逐样本一致。两个声道在衰减和回升时均与独立计算一致，最终回到原始音量。15 项 CLAP 测试和 7 项状态回归测试均通过。正式发布暂缓。

<a id="clapサイドチェーンのフェーダーとミュートを照合する"></a>
## 验证 CLAP 侧链推子与静音设置

Windows 参考宿主重新打开六个 OSTFP 文件，在两个输出通道上核对推子前、推子后和连接增益的差异。跟随静音时检测输入静音，关闭跟随时保留信号。禁用连接也会使检测输入静音。7 项状态回归测试全部通过。正式发布暂缓。

<a id="保存したclapサイドチェーンの入力を復元する"></a>
## 恢复保存的 CLAP 侧链输入

Windows 参考宿主根据 OSTFP 的连接和资源绑定定位到单声道 WAV 中的一帧，并将它送至实际 CLAP 端口。端口 ID 不匹配时拒绝连接，并为未连接的实例提供静音。测试核对了保存和撤销后的输出。15 项 CLAP 测试和 7 项状态回归测试均通过。正式发布暂缓。

<a id="clapサイドチェーンの設定をostfpで再現する"></a>
## 从 OSTFP 恢复 CLAP 侧链设置

Windows 参考宿主根据设备 ID 区分同一混音通道中的两个 CLAP 实例，并将修改后的实例保存到 OSTFP。新进程复现了各实例的设置和音频输出。乐曲、WAV 和另一个实例的状态逐字节保留，撤销后恢复原始 ZIP。15 项 CLAP 测试和 7 项状态回归测试均通过。正式发布暂缓。

<a id="ostf-toolsからclapサイドチェーンを操作する"></a>
## 通过 OSTF Tools 操作 CLAP 侧链

Windows 参考宿主从加载的 CLAP 压缩器读取阈值和压缩比，并将它们公开到 OSTF Tools 目录。预览保留设置和音频。检测信号有效时，应用和撤销所选参数会使衰减在 9 dB 和 13.5 dB 之间变化。检测信号静音时，主输入原样输出。15 项 CLAP 测试全部通过。正式发布暂缓。

<a id="clapサイドチェーンの処理中に設定を読み込む"></a>
## 处理期间载入 CLAP 侧链设置

Windows 参考宿主在处理音频期间载入同一份保存设置。正在处理的块按自动化衰减 3 dB，下一块按载入的设置衰减 6 dB。宿主收到刷新通知后读到载入的值。15 项 CLAP 测试全部通过。正式发布暂缓。

<a id="clapサイドチェーンを別インスタンスで再現する"></a>
## 在新实例中复现 CLAP 侧链

Windows 参考宿主将保存的阈值和压缩比载入新的 CLAP 实例。使用相同的主输入与检测信号时，两个实例的输出均与直接调用 C++ 处理的输出逐样本一致，整块和分块处理均通过验证。15 项 CLAP 测试全部通过。正式发布暂缓。

<a id="clapサイドチェーンのしきい値と比率を調整する"></a>
## 调整 CLAP 侧链的阈值与压缩比

CLAP 宿主可以控制阈值和压缩比。变更在指定采样帧生效，检测包络连续。参考宿主验证了状态保存与恢复、同一位置的多项变更，以及处理失败时保留设置。正式发布继续暂缓。

<a id="clapホストでサイドチェーンを試す"></a>
## 在 CLAP 参考宿主中试用侧链

Portable DSP 新增立体声主输入和单声道检测输入的 CLAP 示例。参考宿主对照直接调用的 C++ 处理器验证检测增益、分块处理、原地处理及拒绝无效连接。正式发布继续暂缓。

<a id="2本のwavでサイドチェーンを実行する"></a>
## 使用两个 WAV 文件执行侧链

独立 WAV 压缩器支持分别输入主信号和检测信号。Windows 验证了混用 PCM16 与 PCM24、不同块长输出一致，以及拒绝采样率或帧数不一致和截断的检测 WAV。正式发布继续暂缓。

<a id="pythonからサイドチェーンを使う"></a>
## 通过 Python 使用外部侧链

Portable DSP 独立 Python 压缩器新增交错和分声道的外部侧链处理。在 Windows 上验证了切换布局时的结果与连续处理一致、无效路由保留状态、旧版 DLL 仍可执行普通压缩。正式发布继续暂缓。

<a id="c-abiからサイドチェーンを使う"></a>
## 通过 C ABI 使用外部侧链

Portable DSP C ABI 1 新增带能力标识的交错和分声道外部侧链处理。在 Windows 上，独立 C 示例切换布局后的结果与连续处理一致，遇到无效或重叠输入时仍保留状态。正式发布继续暂缓。

<a id="チャンネル別バッファーでサイドチェーンを使う"></a>
## 使用分声道缓冲区进行侧链处理

Portable DSP 的 C++ 压缩器现在可接收分声道的主信号与检测信号。Windows 上，流中从交错布局切换到分声道布局的结果与一次性交错处理一致。检测缓冲区与输出重叠或采样无效时，处理被拒绝并保留音频和状态。正式发布继续暂缓。

<a id="独立cコンプレッサーでサイドチェーンを使う"></a>
## 在独立 C++ 压缩器中使用侧链

Portable DSP 的 C++ 压缩器新增使用独立单声道或立体声检测信号衰减主信号的功能。Windows 验证分块处理并将检测输入从单声道切换为立体声时结果一致。无效输入保留音频和状态。正式发布继续暂缓。

<a id="ostfpの処理前後を同じ時間軸で比較する"></a>
## 在同一时间轴对比 OSTFP 处理前后

新增示例在同一组 384 帧区间测量 OSTFP 绑定的源 WAV 和渲染后的 WAV。在 Windows 上独立核对了两个文件全部 176 个区间的峰值和 RMS。SVG 使用统一的时间轴和振幅刻度，JSON 记录测量值与文件 SHA-256。正式发布继续暂缓。

<a id="ostfpの再現音をwavで試聴する"></a>
## 试听已保存 OSTFP 渲染出的 WAV

示例重新打开并处理 OSTFP 后会写出 PCM24 的 `output.wav` 。在 Windows 上，所有采样都与 JavaScript 输出一致，独立 WAV 检查工具核对了 176 个各含 384 帧的区间峰值。即使更新了记录中的哈希，检查也能发现 WAV 被修改。正式发布继续暂缓。

<a id="同梱wavから両sdkが独立にpcmを読み込む"></a>
## 两个 SDK 独立解码包内 WAV

JavaScript 也会解析 OSTFP 的 Core 资源，将包内 PCM24 WAV 解码为 Float64 输入。在 Windows 上，两个 SDK 的输入和输出逐字节一致。对照拒绝了被修改的输入、替换成 PCM16 的 WAV 以及缺失的 Core 资源绑定。正式发布继续暂缓。

<a id="試聴wavとエフェクトをostfpから再現する"></a>
## 通过 OSTFP 重现试听 WAV 和效果

新增示例将试听 WAV、880 Hz 高通滤波器和 0.5 线性增益保存在同一个 OSTFP 中。Windows 上重新处理了 67,584 个立体声帧，Python 与 JavaScript 的 Float64 输出逐字节一致，与独立 WAV 处理的最大差异为一个 PCM24 码值。两个 SDK 的包检查均未报告诊断。Linux 的 GitHub Actions 已加入相同对照。正式发布继续暂缓。

<a id="試聴wavのハイパスとゲインを実測で照合する"></a>
## 验证试听 WAV 的高通和增益

对 CLAP 试听 WAV 应用 880 Hz 高通和 0.5 倍线性增益，并在同一轴上绘制处理前后的峰值。在 Windows 上，最后一个 A4 的输出 RMS 为原始值的 22.28%，理论值为 22.35%。正式发布仍暂缓。

<a id="ノート図とwavの実測ピークを同じ軸で確認する"></a>
## 在同一时间轴对照音符与实测 WAV 峰值

从试听 PCM24 WAV 测量每 384 帧的最大绝对振幅并绘制在音符时间轴上。Windows 下用独立 WAV 检查工具核对了 176 个窗口，并确认和弦后及最后一次立即停止后的静音。正式发布仍暂缓。

<a id="試聴版のノートイベントをフレーム軸で図示する"></a>
## 在帧时间轴上绘制试听音符事件

从 WAV 对比所用的音符程序生成 SVG，显示音符开启、音高和增益变化、释放及立即停止的帧位置。手册加入了试听插图，GitHub 检查会重新生成并对比。正式发布仍暂缓。

<a id="clapとc-abiの演奏を試聴できる長さに伸ばす"></a>
## 延长 CLAP 和 C ABI 演奏以便试听

1.408 秒的试听版本延长了音符时序。在 Windows 上，CLAP 与 C ABI 渲染的 67,584 个立体声帧在 PCM16 和 PCM24 下分别生成了完全相同的 WAV 文件。正式发布仍暂缓。

<a id="clapとc-abiで同じ演奏をwavにする"></a>
## 用 CLAP 和 C ABI 将同一段演奏输出为 WAV

CLAP 与 C ABI 以不同块大小渲染同一段 640 帧演奏，包含发声中的音量和音高变化以及强制停止。在 Windows 上，PCM16 和 PCM24 的双声道样本全部一致。正式发布仍暂缓。

<a id="clapのブロック分割と終了通知の再送を照合する"></a>
## 比较 CLAP 分块及音符结束通知的重试

将相同的 640 帧以三种方式分块，比较两个声道的波形和五条结束通知。额外运行暂时拒绝同一时刻的两条通知之一，验证仅此通知在下一块送达。也修复了上一次 GitHub 运行中被 GCC 和 MSVC 拒绝的测试代码。正式发布仍暂缓。

<a id="ノートオンと同時のclap演奏表現を検証する"></a>
## 验证音符开启帧的 CLAP 表情

同一帧的音高和音量决定起始音高和起音，与事件顺序无关。参考宿主比较了一个 64 帧块和分成 16、48 帧的结果，并确认两个结束通知发生在同一帧。正式发布仍暂缓。

<a id="clapノートidで同じキーの重なりを区別する"></a>
## 用 CLAP 音符 ID 区分同一按键的重叠音符

八复音参考乐器使用 CLAP 原生音符事件。参考宿主验证了同一按键的两个音符可独立调整音高和音量，并确认释放和强制停止的通知返回原始音符 ID。正式发布仍暂缓。

<a id="clap参照音源で一音の音程を変更する"></a>
## 在 CLAP 参考乐器中调整单个音符的音高

单音和八复音 CLAP 参考乐器可为持续发声的音符设置半音偏移。Windows 测试验证了与通道弯音叠加、其他通道的同键音符保持原音高、音符开启时重置偏移，以及值无效时回滚整个块。正式发布仍暂缓。

<a id="和音の一音に演奏表現を適用する"></a>
## 为和弦中的单个音符应用演奏表情

WAV 示例只调整仍在发声的 E4 的增益，并将其升至 F4。在 Windows 上，用不同块边界运行独立 C++ 和 C ABI，两条路径的 PCM16 和 PCM24 输出在全部 49,152 个立体声帧中均相差至多一个量化级。正式发布仍暂缓。

<a id="独立cとc-abiの和音wavを比較する"></a>
## 比较独立 C++ 和 C ABI 输出的和弦 WAV

在 Windows 上，两条路径渲染了同一个三音和弦。PCM16 和 PCM24 的全部 49,152 个立体声帧均相差至多一个量化级。三个操作系统的源码 ZIP 检查均已加入此比较。托管验证结果待确认。正式发布仍暂缓。

<a id="独立cの和音をpcm24でも書き出す"></a>
## 独立 C++ 和弦示例支持导出 PCM24

和弦示例现可选择每样本占 3 字节的 PCM24。测试回读 PCM16 和 PCM24 的同一段演奏，核对帧数、音符位置及会在 PCM16 中舍入为零的微小样本。正式发布暂缓。

<a id="配布zipから和音とwavツールの試験を実行する"></a>
## Linux、macOS 和 Windows 的源代码 ZIP 作业确认，链接已安装库的独立示例同时注册和弦 WAV 与 WAV 工具测试。正式发布暂缓。

从源代码 ZIP 运行和弦与 WAV 工具测试

<a id="独立cの和音サンプルから再生用wavを書き出す"></a>
## 从独立 C++ 和弦示例导出可播放的 WAV

和弦示例写入 48 kHz 立体声 PCM16 WAV，并与现有 WAV 工具共用头部写入和独占创建文件的逻辑。测试回读输出，验证音符位置、释放后的静音与已有文件的保留。正式发布暂缓。

<a id="独立cの和音サンプルでボイスプールの分割処理を照合する"></a>
## 在独立 C++ 和弦示例中对照声部池分块

和弦示例将事件交给声部池，分别一次性处理、按 8 帧和按 17 帧分块。落在边界上的事件在下一块处理，并与独立声部混音逐样本对照。正式发布暂缓。

<a id="clap参照ホストをwindows標準の検索パスで起動する"></a>
## 通过 Windows 系统搜索路径启动 CLAP 参考宿主

MinGW 构建的 CLAP 参考宿主现已静态链接编译器运行库。参考宿主和独立验证器在搜索路径仅包含 Windows 系统目录的环境中运行。正式发布暂缓。

<a id="先読みリミッターのブロック分割を照合する"></a>
## 对照前瞻限制器的不同块划分

CLAP 参考宿主将 48 kHz 和 44.1 kHz 的立体声输入拆分成规则块和不规则块，逐样本比较输出，并验证输入输出共用缓冲区的情形。正式发布暂缓。

<a id="試聴結果と計測svgに拍子変更を示す"></a>
## 在试听结果和测量 SVG 中显示拍号变化

乐曲时钟会输出试听区间内拍号变化的 Source Tick 和精确音频帧位置。测量 SVG 也显示新拍号，与同一位置的速度变化共用标记。正式发布暂缓。

<a id="拍子が変わるスコアを小節番号で試聴する"></a>
## 按小节号试听含拍号变化的乐曲

拍号在小节边界变化时，试听支持按顺序小节号或显示小节号选择范围。测试从 6/8 拍切换到 4/4 拍，并与显式 Source Tick 区间对照。正式发布暂缓。

<a id="拍子が変わるスコアをsource-tickで区間試聴する"></a>
## 按 Source Tick 试听含拍号变化的乐曲片段

直接试听和 MCP 试听可以指定起止 Source Tick。客户端检查音符是否完整位于区间内，并依据速度映射计算音频帧。正式发布暂缓。

<a id="試聴wavのヘッダーと最終フレームを検査する"></a>
## 检查试听 WAV 的头部及最后一帧

输出试听音频后，客户端会打开 WAV 并检查头部格式和帧数，再读取最后一个 PCM 帧。即使头部标注的帧数正确，也能发现尾部缺失。正式发布暂缓。

<a id="試聴wavの応答を要求した形式と照合する"></a>
## 核对试听 WAV 回执与所请求的格式

乐句试听客户端核对响应中的 WAV 名称、帧数、采样率、声道数和 PCM 位深。响应不符时会报错，并在下一次渲染之前中止比较。测试也接受省略位深的旧版 PCM16 响应。正式发布暂缓。

<a id="指定したクリップを含むostfpを再読込して試聴する"></a>
## 重新打开并试听含预留片段的 OSTFP

新增测试将 6/8 拍编曲的第二小节生成到跨两个小节的片段，保存并重新打开 OSTFP。测试确认试听事件与 PCM24 WAV 和常规片段布局一致，路由和附件也得以保留。正式发布暂缓。

<a id="後続小節で指定したクリップを自動選択から外す"></a>
## 保留分配给后续小节的片段

四小节作曲示例会从自动选择范围中排除已显式分配给后续小节的片段。若有其他空片段，则按既有规则选择。若所有候选均已预留，则报告相关小节和轨道。正式发布暂缓。

<a id="生成先クリップの重複を作曲前に検出する"></a>
## 作曲前检测重复的目标片段

四小节作曲示例会在作曲前报告重复片段 ID 所在的声部和小节。新增测试确认独立 Core 和 OSTFP 均拒绝重复指定跨两个小节的片段，并保留输入字节。正式发布暂缓。

<a id="作曲前に各小節の候補クリップを確認する"></a>
## 作曲前查看每小节的候选片段

两个 SDK 的离线作曲示例均已添加 `--list-clips` 选项。列表显示所选轨道上的候选片段 ID 和每小节的 Source Tick 范围。在 Windows 上，独立 Core 与 OSTFP 返回相同列表，均排除禁用片段，并保留输入字节。正式发布暂缓。

<a id="4小節の作曲で生成先クリップidを指定する"></a>
## 为四小节作曲指定目标片段 ID

两套离线作曲示例均通过 `--clip-map` JSON 接收并校验逐小节的目标片段。未指定的小节沿用常规选择规则。Core 和 OSTFP 测试核对了生成目标，并验证指定其他小节的片段时不会创建输出。正式发布仍暂缓。

<a id="作曲例が条件を満たす空クリップを選ぶようにする"></a>
## 让作曲示例选择符合条件的空片段

两套作曲示例均要求首选片段已启用、为空且覆盖整小节。只在同一轨道存在唯一合格备选时采用它。测试覆盖候选不唯一和目标小节已有音符时的拒绝行为。正式发布仍暂缓。

<a id="ルーティング付きostfpの生成からpcm24試聴までを照合する"></a>
## 从带路由 OSTFP 作曲到 PCM24 试听进行核对

在准备好的 6/8 路由 OSTFP 中生成四小节后重新打开，检查 Score、附件及 Production 路由。第 2 小节的试听事件和 PCM24 WAV 与独立 Core 一致。正式发布仍暂缓。

<a id="作曲結果を新しいファイルへ保存して試聴する"></a>
## 将生成的作品保存到新路径并试听

两套离线作曲示例均支持 `--output`，拒绝覆盖已有文件，末小节失败时不会创建输出。以相同配置试听生成的 OSTFP 与独立 Core，并核对 PCM24 WAV。已重新生成 API 参考的示例链接。正式发布仍暂缓。

<a id="既存ostfpの4小節をルーティング付きで生成する"></a>
## 在现有 OSTFP 中编排四小节并保留路由

两套 SDK 的离线作曲示例都可打开已有 OSTFP，应用 Harmony 和四小节 Phrase。Windows 测试核对两套 SDK 的归档字节、独立 Core Score，以及 Production 路由和附件保留。最后一小节失败时，不向标准输出写出中间结果。正式发布仍暂缓。

<a id="フレーズ比較の2つの試聴を同じmcp接続で書き出す"></a>
## 在一个 MCP 会话中渲染两次乐句试听

乐句比较只发现一次复音池，并通过同一会话依次传递两个试听程序及各自的 WAV 名称。两次渲染完成后开始测量。正式发布仍暂缓。

<a id="フレーズ試聴のピークとrmsを範囲全体で比較する"></a>
## 比较整个乐句试听范围的峰值和 RMS

MCP 片段示例新增 `--compare-summary-only`，先渲染两个临时 WAV，再用本地 WAV 摘要计算峰值和 RMS 差值。分窗测量提供峰值位置和 SVG。正式发布仍暂缓。

<a id="プラナーwav比較からmcpの範囲サマリーを利用する"></a>
## 平面 WAV 比较调用 MCP 范围摘要

平面客户端在摘要模式下发现并调用 WAV 范围摘要工具。旧版检查服务使用一个窗口并返回相同的结果结构。两条路径都将独立测得的峰值与渲染报告核对。正式发布仍暂缓。

<a id="ローカルjsonとmcpにwav比較サマリーを公開する"></a>
## 通过本地 JSON 和 MCP 提供 WAV 范围摘要

可通过 `compare_summary` 和 `portable_dsp_wav_compare_summary` 比较范围内的峰值和 RMS。两者共用 CLI 测量实现，MCP 客户端可获取输入和输出模式。正式发布仍暂缓。

<a id="ローカルwav比較で範囲全体の値だけを取得する"></a>
## 通过本地 WAV 比较 CLI 获取整段摘要

独立 WAV 比较 CLI 的 `--summary-only` 选项返回各声道的峰值、RMS 和差值，并省去窗口数据。支持指定帧范围或整个文件。正式发布仍暂缓。

<a id="分割比較中のwav変更を検出する"></a>
## 在分批比较时检测 WAV 输入变化

本地 CLI 在整段检测后和每批结束后核对两个源文件。发现变化时以 `input_changed` 结束比较。测试覆盖同长度改写和检测期间删除文件。正式发布仍暂缓。

<a id="ローカルcliで長いwavの比較を分割して測定する"></a>
## 在本地 CLI 中分批比较长 WAV

独立 WAV 比较 CLI 会分批测量超出窗口数上限的范围，再返回保留绝对帧位置和较短末尾窗口的结果。RMS 对完整选区测量。正式发布仍暂缓。

<a id="ローカルcliから2つのwavを比較する"></a>
## 通过本地 CLI 比较两个 WAV

独立 WAV 工具通过 `compare` 接收原始和处理后文件的名称，并以 JSON 返回对齐的峰值和 RMS。`describe-comparison` 会报告支持的输入和选项。正式发布仍暂缓。

<a id="wav比較中の元ファイル変更を検出する"></a>
## 在 WAV 比较过程中检测源文件变化

平面 WAV 比较客户端在渲染和检测的前后核对源文件标识、大小与时间戳。检测到变化时会丢弃比较测量结果。测试在预检、渲染和检测时分别以相同长度改写源文件，验证客户端在各阶段及时停止。正式发布仍暂缓。

<a id="wavの先読み上限をpcmの浮動小数点変換なしで調べる"></a>
## 直接用原始 PCM 检查 WAV 预读上限

预检直接校验 PCM 字节，省去转换为浮点采样的步骤。预检与渲染器共用帧长度和 32 位容器内 24 位 PCM 的填充检查。测试覆盖第二个块中的截断数据和非零填充。正式发布仍暂缓。

<a id="wav比較で書き出し前に先読み上限を照会する"></a>
## 在比较 WAV 前查询预读预算

若显式设置预读帧数或历史内存，WAV 比较会先通过 MCP 查询上限，超出预算时报告最大值。旧库缺少查询时，渲染器会在准备阶段校验预算。正式发布仍暂缓。

<a id="ローカルmcpでwavの先読み上限を調べる"></a>
## 通过本地 MCP 查询 WAV 预读上限

Portable DSP 本地 MCP 服务器根据指定的历史内存预算，报告音频目录中 WAV 的预读上限。Windows stdio 测试与 CLI 的结果一致，拒绝目标路径、目录外路径和不存在的输入，并确认未创建文件。正式发布仍暂缓。

<a id="wavを書き出す前に先読み上限を調べる"></a>
## 导出 WAV 前查询预读上限

Portable DSP 的 CLI 和 Python 示例分块校验输入 WAV，并在创建输出文件前报告历史内存预算所能容纳的预读帧数。Windows 验证覆盖按上限导出、超出一帧时拒绝、预算过低时返回 0、旧库返回 null，以及拒绝截断的 WAV 和填充位非零的 24-in-32 PCM。下一步是验证通过本地 MCP 进行预检。正式发布仍暂缓。

<a id="指定した先読みで書き出したwavを比較する"></a>
## 比较使用指定前瞻写出的 WAV

独立比较客户端将可选的前瞻和历史内存设置传给 WAV 处理工具，核对报告的延迟，并通过独立检查服务测量输出 WAV。CLI 在其他处理模式下拒绝这些参数。正式发行仍暂缓。

<a id="wav処理で先読みフレーム数と履歴用メモリを指定する"></a>
## 为独立 WAV 处理链设置补偿前瞻

独立 WAV 处理链支持通过 CLI、Python 和 MCP 配置前瞻与历史内存预算，并保留原有默认值和报告。较长的前瞻也保留短输入的时长。超出预算时不发布输出。正式发行仍暂缓。

<a id="独立pythonから先読みフレーム数の上限を取得する"></a>
## 向独立 Python 提供本机前瞻上限查询

Python 限幅器示例可在创建限幅器之前查询本机上限，区分缺少可选符号与零帧结果，并拒绝超出本机大小范围的整数。Windows 验证了准确的准备边界、两种旧库的兼容路径以及原有立体声处理。正式发行仍暂缓。

<a id="c-abiから先読みフレーム数の上限を取得する"></a>
## 通过 C ABI 公开限幅器前瞻上限查询

C 宿主无需创建限幅器即可查询允许的前瞻。ABI 1 能力标识新增的可选符号。C 示例检查在预算上限创建成功、超出一帧被拒绝、前瞻不可用和空输出指针。正式发行仍暂缓。

<a id="履歴用メモリ上限から先読み可能なフレーム数を取得する"></a>
## 根据宿主内存预算查询可用限幅前瞻

C++ 限幅器可在不分配内存的情况下查询指定音频流与字节预算的最大前瞻帧数，准备时采用同一计算。单声道及立体声测试遍历 0 至 256 字节的预算，验证最后一个接受的设置和第一个拒绝的设置，并确认无效音频流返回零。正式发行仍暂缓。

<a id="独立cホストでパラメーターの範囲を表示する"></a>
## 在独立 C++ 宿主中显示参数范围

使用已安装库的 C++ 示例根据公开描述打印参数 ID、单位及是否包含上下界。测试核对了 44.1 kHz 与 96 kHz 对应的截止频率范围，并拒绝零采样率和含无效字符的输入。正式发行仍暂缓。

<a id="cでローパスとリミッターの設定範囲を公開する"></a>
## 公开低通与限幅准备参数的 C++ 类型化范围

低通与采样峰值限幅器在 C++ 中公开截止频率、上限、释放和前瞻的类型化描述，准备时使用同一边界。使用已安装库的示例检查 48 kHz 截止边界、限幅器端点和无效值，以及前瞻内存限额。正式发行仍暂缓。

<a id="インストール済みcライブラリで左右別の処理をつなぐ"></a>
## 用已安装的 C++ 库串联分声道滤波与限幅

独立 C++ 示例在宿主拥有的立体声缓冲区中串联一阶低通和前瞻限幅。使用已安装库的 CTest 将五种块长度与交错参考核对，并覆盖空输入和单帧输入。七帧输出补偿了两帧延迟，线性峰值为 1.0。正式发行仍暂缓。

<a id="wav全体のピークとrmsをmcpで要約する"></a>
## 用分声道 MCP 客户端报告整个 WAV 的峰值和 RMS

分声道比较客户端可以一次测量整个范围，仅返回各声道峰值、RMS 和差值，并继续用处理报告核对峰值。Windows 的 MCP 测试对 8,193 帧 PCM16 及空 WAV 的 RMS 进行了独立计算和核对。正式发行仍暂缓。

<a id="区間数の上限を超えるwavを分割して比較する"></a>
## 用多次 MCP 检查请求比较长 WAV

WAV 比较客户端查询检查服务的窗口数上限，并把相邻范围的响应合成为一份按帧对齐的报告。Windows 测试以包含 8,193 帧、4,097 个窗口的立体声 PCM16 跨过每次 4,096 个窗口的限制。两个声道的峰值均与处理报告一致，包括最后一个单帧窗口中的右声道峰值。正式发行仍暂缓。

<a id="処理済みwavのピークを別のローカルmcpで照合する"></a>
## 用第二个本地 MCP 服务核对处理后 WAV 的峰值

MCP 示例客户端现将处理链写出的 WAV 传给独立检查服务器。客户端分窗口比较峰值与 RMS，并将各声道最大峰值与处理报告核对。Windows 测试验证了三帧立体声 PCM24 的两个窗口，包括最后一帧的右声道峰值。空的单声道 PCM16 无窗口，峰值为零。正式发行仍暂缓。

<a id="wav処理チェーンをローカルmcpから使う"></a>
## 通过本地 MCP 使用分声道 WAV 处理链

可选的本地 MCP 适配器在已安装的 C 库导出所需低通和前瞻限幅函数时列出分声道 WAV 处理链。Windows 标准输入输出测试验证了 schema，并确认立体声 PCM24 文件与各声道峰值与独立 CLI 一致。旧库保留原有工具，对该处理链返回 unknown_tool。正式发行仍暂缓。

<a id="wav処理のサンプルピーク上限を指定する"></a>
## 为分声道 WAV 处理链指定采样峰值上限

独立 WAV 示例支持通过命令行和 Python 指定采样峰值上限，并将同一个值用于限幅器和共享的 PCM 上限计算。Windows 上通过了 6 项处理链测试和 9 项独立限幅器 WAV 测试。命令行设为 −12 dBFS 时，报告与写入的 PCM16 一致。设为 −9.25 dBFS 的 PCM24 与交错参考一致。无效上限不会生成输出。正式发行仍暂缓。

<a id="wavに書き出したチャンネル別ピークを報告する"></a>
## 报告分声道 WAV 处理链实际写入的峰值

分声道 WAV 示例现在从延迟补偿后实际写入的整数样本计算各声道的 `outputPeakLinear`。Windows 测试将报告值与独立解码的 PCM16 和 PCM24 对比，其中包含只在排空时出现的峰值，也验证了空文件、单帧及 24-in-32 输入。六组 WAV 测试共通过 41 项。上一次提交的 GitHub macOS WAV 任务已通过。正式发行仍暂缓。

<a id="左右別に処理するローパスと先読みリミッターをwavに適用する"></a>
## 用分声道低通和前瞻限幅链处理 WAV

独立 Python 示例分块处理单声道或立体声 WAV，并补偿两帧前瞻延迟。Windows 本地测试确认 PCM16 与 PCM24 在三种块长度下的立体声输出与交错参考逐字节一致，也覆盖了空文件、单帧和截断输入。上一项改动的独立任务以及 Windows、macOS 的 WAV 任务已通过。新示例的打包检查在 Linux、Windows 和 macOS 上运行。正式发行仍暂缓。

<a id="単体pythonで左右別のローパスと先読みリミッターをつなぐ"></a>
## 在独立 Python 中串联分声道低通和前瞻限幅

独立 Python 示例让低通与前瞻限幅器共用左右声道缓冲区，追加待输出数据并移除启动延迟。七帧输入按五种块大小处理后，所得 Float32 音频均与交错处理参考一致。

<a id="pythonのローパスバイクアッドfirを左右別に使う"></a>
## 在 Python 中分声道使用低通、双二阶和 FIR 滤波器

三个独立 Python 滤波器现在均可分声道处理。使用不同的左右脉冲，验证布局切换时仍保留滤波历史。三个滤波器在尚未加入分声道 C API 的旧库上也通过了交错处理验证。

<a id="cのローパスバイクアッドfirをチャンネル別に処理する"></a>
## 分声道处理 C 低通、双二阶和 FIR 滤波

Portable DSP 的三种 C 滤波器现支持分声道输入与输出。外部 C 示例为两声道输入不同的脉冲，验证在交错与分声道布局间切换时，每个滤波器都保留各声道的历史。

<a id="pythonから先読みリミッターの末尾を左右別に取り出す"></a>
## 从 Python 将前瞻限幅器尾音读入独立声道

独立 Python 限幅器示例支持分声道处理，前瞻版本还能分声道读出尾音。测试在同一句柄上交替使用两种布局，并验证未写入的输出区域保持原样。较早的库也通过了交错处理与尾音读取测试。

<a id="先読みリミッターの末尾をチャンネル別バッファで受け取る"></a>
## 将前瞻限幅器尾音输出到独立声道缓冲区

Portable DSP 的 C 与 C++ API 可将前瞻限幅器的尾音读入独立声道。外部 C 示例在前瞻处理中切换布局，分别以交错和分声道方式读取两帧待输出音频。

<a id="pythonのコンプレッサーを左右別のバッファで使う"></a>
## 使用分离的立体声缓冲区运行 Python 压缩器

独立 Python 示例 `Compressor` 新增 `supports_planar` 和 `process_planar`。分声道与交错处理共享包络，并通过不同异常报告无效缓冲区和非有限值。还在加入分声道支持前的库上验证了交错处理。

<a id="portable-dspのcコンプレッサーを左右別のバッファで使う"></a>
## 使用分离的立体声缓冲区运行 Portable DSP C 压缩器

C ABI 增加了压缩器分声道输入和输出。外部 C 示例验证左声道峰值会使左右声道按同一比例衰减，并确认拒绝重叠缓冲区或非有限值后，切回交错处理时释放状态依旧连续。

<a id="pythonのディレイをチャンネル別バッファで処理する"></a>
## 使用分声道缓冲区处理 Python 延迟

独立 Python 示例 `FixedDelay` 增加了 `supports_planar` 和 `process_planar`。它借用各声道缓冲区，并与同一句柄的交错处理共享延迟历史。加载较早的 ABI 1 库时也验证了交错处理。

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## 使用独立声道缓冲区处理 Portable DSP C 延迟

C ABI 新增分声道延迟输入和输出。外部 C 示例使用不同的左右声道信号，验证切换到分声道输出再切回交错输出时，两帧延迟历史能够延续。示例还测试了输出重叠和声道数不匹配。
