<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-026.md)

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

[全部记录](PROGRESS.md) · 2501–2600

<a id="linuxで他のosのサイドチェインを再生する"></a>
## 在 Linux 上重放其他操作系统保存的侧链工程

在发行验证的 Linux CLAP 宿主中重新打开 macOS 和 Windows 保存的 OSTFP，并将两种采样率的验证日志附在报告中。

GitHub Actions 以 44.1 kHz 和 48 kHz 重放 macOS 和 Windows 保存的 OSTFP。每次重放的 8 个变更与输出 PCM 均一致。 [Linux 重放日志](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48020390160/job/147321845126)

<a id="サイドチェイン曲線を3つのosで照合する"></a>
## 在三个操作系统之间比对侧链曲线

发行验证会比对 48 kHz 和 44.1 kHz 下保存的变更与输出 PCM。

Linux、macOS 和 Windows 在两种采样率下输出的 PCM 逐字节一致。在 Windows 上重新打开 Linux 和 macOS 保存的 OSTFP，也复现了参数变更和 PCM。 [GitHub Actions 比对结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48018063449/job/147313874188)

<a id="保存済みサイドチェインの再生証跡を持ち運ぶ"></a>
## 保存可移交的侧链回放证据

记录 OSTFP、按帧对齐的变化和输出 PCM，并在新 CLAP 进程中重新打开并核对。

<a id="441-khzの素材配置とサイドチェイン曲線を同時に照合する"></a>
## 在 44.1 kHz 下核对原生放置与已保存的侧链曲线

对起点位于两帧之间的检测信号插值，并通过两个 SDK 使用已保存的阈值和压缩比回放。

<a id="pythonとtypescriptで保存済みのサイドチェイン曲線を照合する"></a>
## 用 Python 和 TypeScript 核对保存的侧链曲线

用两个 SDK 重新打开同一个 OSTFP，对照原生参数值、采样帧位置及独立 CLAP 进程的输出。

<a id="保存済みのサイドチェイン曲線をclapで再生する"></a>
## 通过 CLAP 回放已保存的侧链曲线

将 OSTFP 阈值与压缩比的 Source Tick 换算成采样帧，并将 CLAP 音频与直接 C++ 的输出对照。

<a id="全フレームのサイドチェイン変更を分割して照合する"></a>
## 分块核对覆盖每帧的侧链自动化

逐帧改变阈值与压缩比，将完整 8 帧块以及拆成 3、1、4 帧的输出与直接 C++ 曲线对照。

<a id="しきい値とレシオの同時変更をフレーム単位で照合する"></a>
## 逐帧核对同时发生的阈值和压缩比变化

将同一帧的两个 CLAP 自动化事件与 C++ 压缩曲线对照，并测量处理耗时。

<a id="短いブロックでもサイドチェインを比較する"></a>
## 比较短块条件下的侧链处理

允许指定采样率和块大小，并在 44.1 kHz、每块 64 帧时对照 CLAP 和 C++ 输出。

<a id="clap経由とc直接呼び出しのサイドチェインを測る"></a>
## 测量 CLAP 和直接 C++ 侧链处理

用相同的音频与检测信号核对两条路径的输出，再比较每块处理时间。

<a id="python-apiのサンプルリンクを再生成する"></a>
## 重新生成 Python API 示例链接

更新混音示例中已移动的 Source Tick 转换调用链接，修正 SDK 分发 CI 中失败的 API 参考比对。

<a id="単体zipからportable-dspを組み込む手順を検証する"></a>
## 从独立源码 ZIP 验证 Portable DSP 集成

解压该提交的源码 ZIP，运行附带的 C++ 测试，并检查使用已安装库的示例和可选的 CLAP 参考宿主。 [独立构建与测试](../sdk/portable-dsp/README.md#build-and-run)

<a id="準備済みportable-dsp処理のヒープ使用を実測する"></a>
## 测量 Portable DSP 准备后处理的堆使用情况

在独立核心测试中测量准备完成后的处理调用是否发生 C++ 内存分配或释放。 [独立构建与测试](../sdk/portable-dsp/README.md#build-and-run)

<a id="mcpのwav照合失敗の原因を識別する"></a>
## 通过 MCP 识别 WAV 核验失败原因

当 WAV 或报告未通过核验时，向外部应用返回可供程序读取的原因。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="mcpで複数の書き出し結果を選んで照合する"></a>
## 通过 MCP 选择并核验多组混音导出

客户端可按启动时配置的标识选择 WAV 和报告的组合。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="mcpから指定済みのwavと計測レポートを照合する"></a>
## 通过 MCP 校验已选的 WAV 与测量报告

通过只读 MCP 工具校验操作者在启动时选定的两个文件。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="外部アプリからwav照合の入出力を照会する"></a>
## 为外部应用提供 WAV 校验的输入和结果说明

在打开文件之前提供 WAV 校验工具的参数顺序以及输入、输出的 JSON Schema。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="wavと計測レポートのコピーを照合する"></a>
## 对照测量报告核验 WAV 副本

无需打开源工程，即可验证 WAV 副本并重新统计报告区间内外的 PCM 帧。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="pcmの計測結果をwavのバイト列に紐付ける"></a>
## 将 PCM 测量结果与 WAV 字节关联

在发布完整 WAV 前记录其 SHA-256 和字节数，以便将文件副本与测量报告对照。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="経路の到達可能区間と実際のpcmを照合する"></a>
## 将实测 PCM 与信号可能到达的区间对照

合并所选路径的重叠区间，统计导出的非零 PCM 帧在区间内外的数量。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="wavを書きながらpcmピークと無音フレームを測る"></a>
## 写出 WAV 时测量 PCM 峰值和静音帧

从导出的量化 PCM 统计各声道峰值、所有声道为零的帧数及非零信号的首尾位置。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="経路ごとにクリップの信号が届き得る区間を確認する"></a>
## 按路由检查片段可能到达的区间

试听结合片段位置、沿途静音和发送启用状态，报告信号可能到达所选试听点的帧区间。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="試聴前にミュートとセンド無効の区間を確認する"></a>
## 试听前检查静音和发送关闭区间

可在片段使用的同一帧网格上分别查看轨道、总线、主控静音区间和发送关闭区间。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="事前検証でクリップの配置とwavの読み取り範囲を確認する"></a>
## 在事前检查中查看片段位置和 WAV 读取范围

报告按轨道显示片段的时间线范围、源 WAV 读取范围、分数帧位置以及混音前无片段覆盖的区间。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="書き出す区間とミックスを事前に検証する"></a>
## 导出前验证所选区间与混音

准备步骤与试听相同，以 JSON 返回计划帧数和已初始化的增益设备数量。写出 WAV 前可核查 PCM 范围和混音路由。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="試聴前に保存済みのミキサー経路を確認する"></a>
## 试听前检查已保存的混音路由

检查功能以 JSON 读取已保存的输出目标、发送、增益轨道以及可选的主控路由。导出时核查片段和采样位置。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="production-sessionのミックスをライブラリなしで書き出す"></a>
## 无需共享库即可导出 Production Session 混音

所选路径没有设备时，试听无需加载 Portable DSP 共享库，即可应用已保存的片段和混音设置导出 WAV。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="デバイスのないトラックをミックスに加える"></a>
## 将无设备轨道加入混音

试听应用已保存的片段电平、淡化、推子和路由，可使用源 WAV 采样率与带设备的轨道混合。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="マスターでトラックの直接出力とバス出力を合わせる"></a>
## 在主控合计轨道直连和总线输出

选择已保存的主控直连路由，将轨道推子后的信号与总线输出相加，再应用主控设备和推子。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="合算したバス出力にマスターの保存済みデバイスを適用する"></a>
## 将已保存的主控设备应用于合计的总线输出

先合计进入主控的信号，再应用已保存的 Portable DSP 增益设备，最后处理主控推子、立体声平衡和静音。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="子バスの出力を親バスで受けて試聴する"></a>
## 通过父总线试听子总线

试听沿已保存的输出路由，将子总线输出与父总线的本地信号相加。父总线设备和推子处理合计信号后再送入主控。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="複数のバスを一つのマスターで試聴する"></a>
## 在同一主控试听多条总线

各总线先应用已保存的设备和推子，再对齐帧位置并相加，最后应用主控设置。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="選んだバスをマスター出力で試聴する"></a>
## 在主控输出试听所选总线

试听沿总线保存的直接输出路由，应用主控的增益、立体声平衡和静音后导出 WAV。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="バスで直接出力とセンドを合算する"></a>
## 在总线合计直接输出与发送

试听程序核对已保存的直接输出目标，并在同一总线输入合计轨道推子后的信号和发送信号。同一轨道的两条路径共用一个增益处理器。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="センドの合算に保存済みバスデバイスを適用する"></a>
## 对发送合计应用已保存的总线设备

先以浮点数合计进入同一总线的发送信号，再应用已保存的 Portable DSP 增益。WAV 可导出总线推子处理前或处理后的信号。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="合算したセンドをバスのフェーダー後で試聴する"></a>
## 试听总线推子后的发送合计

可将已保存的电平、立体声平衡和静音自动化应用于发送信号的合计。Windows 上核对了跨速度变化的 4,275 帧，并确认总线静音时仍可试听输入。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="複数トラックのセンドを同じバス入力で合わせる"></a>
## 在同一总线输入合并多条轨道的发送

将拥有独立增益设备的两条轨道按 Score 帧位置对齐后相加，再转换为 PCM24。独立计算核对了 4,275 帧，包括第二条轨道跨处理块边界播放的部分。

<a id="同じバスに入るトラックのセンドを合算する"></a>
## 合并音频轨道发往同一总线的发送

在同一总线输入合并推子前和推子后发送，禁用的发送贡献为零。使用独立计算核对包含速度变化的 375 帧。225 帧选区与完整输出的相应部分在一个 PCM24 单位内一致。

<a id="保存済みセンドをバスの入力で試聴する"></a>
## 在总线输入处试听已保存的发送

使用保存的推子前或推子后取样点以及发送增益，导出了进入总线的信号。核对了源静音、发送启用状态及跨越速度变化的发送增益。轨道直接输出与没有这些发送的项目一致。

<a id="トラックの音量パンミュートのオートメーションを試聴する"></a>
## 试听轨道的增益、声像与静音自动化

对包含速度变化的 375 帧分别独立核对了推子前与推子后信号。推子后信号遵循已保存的增益、声像与静音，推子前信号保留同一区间内的设备输出。

<a id="保存済みのフェーダー音量とパンを反映して試聴する"></a>
## 试听已保存的推子和声像

在音频轨道设备处理之后应用已保存的推子和声像。推子前超过 PCM 上限的采样以浮点数传递到后续阶段，写入 WAV 时才转换为 PCM。

<a id="同じオーディオトラックのクリップを重ねて試聴する"></a>
## 在同一音频轨道上试听多个片段

以浮点数混合多个原生片段，再应用已保存的轨道设备增益并导出 PCM24。独立计算核对了全部 2250 帧，包括重叠和 375 帧静音。750 帧选区也与完整输出的对应部分一致。

<a id="ネイティブクリップを先に来る終点まで書き出す"></a>
## 将原生片段导出至最先到达的结束位置

时间线先结束时导出 696 帧，素材裁剪先结束时导出 750 帧。两种情况均通过独立计算核对。选区跨越素材结束位置时也在同一帧停止。

<a id="録音クリップの区間書き出しで元のフェードを維持する"></a>
## 导出片段的一部分时保留原始淡化

在设备处理前按原片段的 Tick 应用淡入和淡出。跨越速度变化的全部 375 帧均与独立计算核对。起止均位于原淡化期间的 225 帧导出与完整渲染的对应区间一致。

<a id="録音クリップのゲインをデバイスの前に適用する"></a>
## 在轨道设备之前应用片段增益

在轨道设备之前应用片段保存的 +6.02 dB。在写入 WAV 前，以浮点数处理超过 PCM 范围的采样。导出的 225 帧区间与完整输出的对应部分一致。

<a id="録音クリップの一部をtickで指定して書き出す"></a>
## 按 Tick 导出录音片段的一部分

分别导出跨过速度变化的 225 帧以及到片段末尾的 86 帧，并与完整处理的 WAV 中相同区间进行比对。

<a id="録音クリップのゲインをテンポ変更の前後で照合する"></a>
## 验证速度变化前后录音片段的增益

验证了速度从 112 BPM 变到 140 BPM 的录音片段，对照独立计算检查输出 375 帧的左右声道。增益以 Score Tick 计算，最大误差为 0.5 个 PCM 单位。

<a id="小数フレームに置いた録音クリップを試聴する"></a>
## 试听放在非整数帧位置的录音片段

输出从歌曲的第 429 帧开始，在录音裁剪起点后 3/7 帧处插值。到达末尾时保持裁剪范围内的最后一个样本，增益也在同一时间线上计算。

<a id="録音クリップに保存済みゲインを適用する"></a>
## 对录音片段应用已保存的增益

示例从 OSTFP 的录音素材中裁剪 750 帧，并应用片段所属轨道中保存的增益。增益切换按片段在歌曲中的位置计算，原始 WAV 的裁剪偏移则独立使用。

<a id="保存済みゲインの処理前後を同じ演奏で測る"></a>
## 测量同一次演奏应用已保存增益前后的电平

使用同一段 90,000 帧的主旋律音频，测量应用增益曲线前后的峰值和 RMS。以 6,000 帧为窗口的比较图显示 Score 位置和处理所用的增益事件位置。

<a id="保存済みゲインを対象トラックの試聴に適用する"></a>
## 试听选定轨道时应用已保存的增益

试听示例仅对包含该设备的轨道应用 OSTFP 中保存的增益曲线。同时也可输出同一区间的干声，或在不生成 WAV 的情况下查看增益计划。

<a id="ゲイン計画の処理前後を音声と実測図で比較する"></a>
## 一秒钟的立体声和弦使用两个 WAV 和峰值与 RMS 实测图展示阶跃和斜坡。不同处理块长度生成相同的比较图。中断的斜坡不显示达到目标的标记。

用音频和实测图比较增益处理前后

<a id="保存済みゲイン計画を単体ツールでwavに適用する"></a>
## 使用独立工具将已保存的增益计划应用于 WAV

独立工具将按输入帧设置的阶跃和斜坡应用于 PCM16 和 PCM24 WAV。它还可以将从 OSTFP 生成的 268 帧计划保存为 WAV，无需读取原始 OSTFP。

<a id="線形ゲインの途中から始める試聴を照合する"></a>
## 第 3 至 9 Source Tick 的片段起点为绝对帧 1125/7。以这个分数起点独立计算起始增益和速度变化后的增益，并对照了 268 帧。先对起点舍入会产生不同的结果。

对照从增益斜坡中间开始的试听

<a id="テンポ変更をまたぐ線形ゲインをportable-dspで再生する"></a>
## 宿主在速度变化和自动化点处拆分 Source Tick 插值并转换为采样帧斜坡。在 Windows 上与独立计算对比了 514 个立体声帧，样本最大误差约为 3.0×10⁻⁸，三种块大小下输出一致。

用 Portable DSP 播放跨越速度变化的线性增益

<a id="保存済みのゲインレーンをportable-dspの処理に渡す"></a>
## 从 OSTFP 的 Production 文档和 DSP 图得到初始增益 0.25，以及第 54 帧和第 375 帧的阶跃事件。Windows 上，独立 C 增益处理器在三种块大小下生成的 482 个立体声帧完全一致。

用 Portable DSP 应用已保存的增益轨

<a id="フレーム途中から始まる抜粋のカットオフ位置を照合する"></a>
## 比较起点位于两个帧之间的片段中的截止频率切换

在舍入前减去 5/8 帧的片段起点，可将切换定位到第 0、2 和 8 帧。结果与直接在这些位置处理的 WAV 一致，与先舍入绝对位置得到的 WAV 不同。

<a id="カットオフ変更を音声フレームへ丸める境界を確認する"></a>
## 检查截止频率切换在帧舍入边界的行为

2.5 和 7.5 帧分别舍入到偶数帧 2 和 8。不同 Source Tick 映射到同一帧，或变更舍入到 WAV 结束位置时，客户端会报告具体位置并在渲染前拒绝导出。

<a id="試聴wavの保存先が処理中に競合しても先着ファイルを保持する"></a>
## 测试在滤波后、发布输出前，在目标路径创建另一个同名 WAV。导出报告失败，逐字节保留先写入的 WAV，并清理临时文件。

试听导出发生冲突时保留先写入的 WAV

<a id="ローパスのカットオフ変更への対応を試聴前に確認する"></a>
## 试听渲染前检查是否支持截止频率计划

旧版 Portable DSP 遇到截止频率切换请求时，在渲染前拒绝滤波导出和格式预览。同一旧版仍可保存未经低通滤波的普通试听 WAV。

<a id="スコアで指定したローパス処理をwavに保存する"></a>
## 将按乐曲位置设置低通的试听保存为 WAV

使用同一份测量计划即可将滤波后的试听另存为新的 PCM16 或 PCM24 WAV。客户端可在渲染前显示计划，并保护目标位置已有的 WAV。

<a id="テンポ変更を挟むカットオフの適用位置を照合する"></a>
## 试听在从 120 BPM 变为 90 BPM 的前后进行三次低通切换。按乐曲 Tick 指定的方案与直接按音频帧指定的方案在 90 个窗口内的测量结果一致。每次切换延迟一帧会改变速度边界附近的 RMS。

对照速度变化前后的截止频率切换位置

<a id="スコア上のカットオフ変更を試聴の計測図に重ねる"></a>
## 在试听图中标出按乐曲位置设置的截止频率切换

速度图将以 Source Tick 指定的截止频率切换换算成片段内的音频帧。处理前后的峰值和 RMS 图显示，切换到 6/8 拍和截止频率变化发生在同一帧。

<a id="wavのカットオフ変更前後を実測して図にする"></a>
## 绘制 WAV 截止频率切换的实测效果

在 Windows 上以 257 帧和 4096 帧为块处理同一立体声 WAV，得到相同的峰值和 RMS 图。200 Hz 音调保持接近原电平，8 kHz 音调随截止频率下降而衰减。

<a id="wavのカットオフ変更をjsonでまとめて指定する"></a>
## 用 JSON 安排多次 WAV 截止频率变更

变更按输入帧排序。即使三次变更都在同一个处理块中，滤波历史仍连续，CLI 与本地 MCP 的 WAV 输出一致。

<a id="wavの指定フレームでローパスのカットオフを変更する"></a>
## 在指定 WAV 帧改变低通截止频率

改变截止频率时，CLI 与本地 MCP 在不同块长下生成相同的 WAV。指定输入终点或之后的帧时不发布输出。

<a id="cとpythonの単体アプリからローパスのカットオフを変更する"></a>
## 从独立的 C 和 Python 应用改变低通截止频率

C ABI 1 的可选函数在截止频率改变时保留滤波历史。旧库仍然支持固定截止频率的滤波。

<a id="リージョンのゲイン変換を含むサイドチェーン試験を照合する"></a>
## 比较含插值区域增益的侧链样本

使用分发 CI 的 Node.js 和 Python 版本复现了适配区域在 FIR 之前应用增益时的差异。测试对 dB 到振幅的转换沿用数值容差，输入摘要、保存字节和撤销结果仍精确比较。

<a id="cのローパスで履歴を保ったままカットオフを変更する"></a>
## 保留历史并改变 C++ 低通滤波器的截止频率

同一滤波器实例在样本边界从 12 kHz 切换到 6 kHz。切换后保留前一采样的响应，交错与分声道缓冲区的输出一致。

<a id="拍子変更後の試聴を波形svgで表示する"></a>
## 将拍号变化后的试听绘制为 SVG 波形

当前 WAV 检查工具将立体声音频分为 13 个窗口测量。SVG 有两个声道面板，标记将 6/8 放在第 0 帧，将选段终点放在第 308,571 帧。

<a id="拍子変更後に作曲した4小節をportable-dspで試聴する"></a>
## 直接渲染 Core 与通过本地 MCP 渲染 OSTFP 得到相同的 308,571 帧、48 kHz 立体声 PCM24 WAV。6/8 小节的起点对应第 0 帧标记。

用 Portable DSP 试听拍号变化后生成的四个小节

<a id="44のイントロに続く68の4小節を作曲する"></a>
## 在 4/4 前奏后创作四个 6/8 小节

两个 SDK 的作曲示例从 Source Tick 1920 开始，在四个 6/8 小节中生成和弦、旋律、贝斯和鼓。Core 与 OSTFP 的结果一致，并保留了前后的拍号、前奏音符、OSTFP 混音路由和附件。

<a id="拍子が変わる曲の同じ小節に3パートを生成する"></a>
## 在拍号变化的歌曲中为同一小节生成三个声部

在 4/4 前奏之后的一个 6/8 小节中，两个旋律音符、两个贝斯音符和八次鼓击都从 Source Tick 1920 开始。保存并重新打开 Core 和 OSTFP 后仍保留拍号设置。生成器拒绝偏离小节线的起点或小节内的拍号变化。

<a id="拍子が変わる曲の中でharmonyを4小節生成する"></a>
## 在有拍号变化的乐曲中生成四小节 Harmony

Harmony 可在同一个受支持拍号的四个完整小节内生成，选区前后可以变换拍号。4/4 前奏后的 6/8 示例在重开 Core 与 OSTFP 后核对四个和弦，并保留前奏和弦和拍号变化。

<a id="ostf-toolsのsqliteチェックポイントを証跡から再検証する"></a>
## 从保留的记录复查 OSTF Tools SQLite 检查点

SQLite 参考测试保存关闭后的数据库，核对修订号、持久化项目字节和第二个项目的保留情况。Linux 和 macOS 在上传前复查各自的记录，另一个 Linux 作业也会核对两份记录。

<a id="ostf-toolsの標準入出力試験をsqliteの保存処理につなぐ"></a>
## 将 OSTF Tools 标准输入输出测试连接到 SQLite 存储

Python 参考宿主可在标准输入输出路径中使用 SQLite。预览时读取已保存的修订号和字节。只有在修订号匹配时，应用和撤销才替换检查点。最终导出的 Core 或 OSTFP 与 JavaScript 宿主的结果对照。

<a id="標準入出力の編集試験で古いundoによる上書きを防ぐ"></a>
## 在标准输入输出编辑测试中防止旧撤销覆盖较新的更改

可移植测试在保存并重新打开 Tool 编辑后保存另一个变更，检查旧撤销是否被拒绝，并在 Core 与 OSTFP 中保留较新的项目及撤销计数。Linux CI 的外部适配器产物已在 Windows 上离线复查原有 52 个用例。

<a id="外部ホストでもostf-toolsの標準入出力試験を実行する"></a>
## 使用外部宿主运行 OSTF Tools 标准输入输出测试

外部宿主适配器可以调用标准输入输出参考工具。测试程序将独立的 Python 参考宿主作为外部适配器启动并与 JavaScript 对照。上一轮 Linux CI 的产物通过指纹核对，并在 Windows 上离线通过 52 个用例。

<a id="ostf-toolsの編集試験をlinuxとmacosのciに追加する"></a>
## 在 Linux 和 macOS 的 CI 中加入 OSTF Tools 编辑测试

JavaScript 和 Python 参考宿主通过标准输入输出检查取消预览、应用、保存、重新打开与撤销。独立的 Linux 作业无需启动宿主，即可复查 Linux 和 macOS 保留的记录。

<a id="ostf-toolsのプレビューから適用と再読込までを照合する"></a>
## 核对 OSTF Tools 从预览到应用与重新打开

在应用前记录预览候选项目、保存状态和撤销计数。应用后，将保存并重新打开的乐曲与预览编辑核对。Core 和 OSTFP 均检查一次撤销可恢复原始状态。

<a id="ostf-toolsのプレビューを取り消しても保存状態が変わらないことを確認する"></a>
## 验证取消 OSTF Tools 预览后保存状态保持不变

预览专用用例可以选择启用。用例核对有效编辑候选项目、预览期间的持久化文件以及取消后的导出，并检查撤销次数保持不变。保留的测试记录也可离线复查。

<a id="ostf-toolsの編集要求と提案を元のスコアから照合する"></a>
## 用原始乐曲核对 OSTF Tools 的编辑请求与提案

运行时和离线检查从原始乐曲、选区及测试用例得出预期请求和提案并逐一核对。即使两个宿主记录了相同错误，报告指纹也一致，检查仍能检测到问题。

<a id="ostf-toolsの編集プロファイル試験を保存後に再検証する"></a>
## 从保留文件重新验证 OSTF Tools 编辑配置

双宿主测试可选保留实际请求与提案、已保存项目、重新打开的乐曲以及撤销后的最终导出。通过保留文件和报告，可以在不重启宿主的情况下核对编辑结果和最终状态。

<a id="nativeリージョンの波形を途中から読み出す"></a>
## 从定位点读取原生区域的波形

测试使用 48 kHz 的 Plan 和 44.1 kHz 的 WAV，实际读取 110 帧立体声 PCM16。测试对照连续读取和乱序区块，并核对裁剪结束后的静音以及重复 Visit 时恢复读取的结果。

<a id="planの出力フレームからnativeリージョンの素材位置を求める"></a>
## 从 Plan 输出帧查找原生区域的素材位置

原生区域也可以直接接受 Plan 返回的精确 Source Tick 分数。两个 SDK 均加入了 48 kHz 输出、44.1 kHz 素材的测试，涵盖速度变化、Visit 重复和裁剪结束。

<a id="planの正確なsource-tickをfitリージョンへ渡す"></a>
## 将 Plan 的精确 Source Tick 传给 fit 区域

Plan 返回的分数可直接用于计算 fit 区域的源帧，无需转换为浮点数。两套参考测试核对了小数 BPM 得出的分数，以及经过反复段落时读取的 110 帧音频。API 参考文档说明了分数格式和精度上限。

<a id="小数bpmとvisitの保存順を検証する"></a>
## 验证十进制 BPM 与 Visit 保存顺序

测试比较两个 BPM 分别为 96.100000000000001 和 96.1 的 Score，确认输出帧对应不同的精确源节拍分数。Visit 序号不变时，反转 JSON 数组不会改变结果。Windows 上的 JavaScript 和 Python 验证的是不含 Production 文档的 OSTFP。

<a id="有限planの出力フレームから元のsource-tickを取得する"></a>
## 从有限 Plan 的输出帧读取原始源节拍

新 API 将含速度变化和 Visit 跳转的有限 Plan 的输出采样位置映射为原始分数源节拍。在 48 kHz 测试中，刚进入重复的第 55 帧对应源节拍 1/75。Windows 上的 JavaScript 和 Python 验证了边界和 110 帧的素材读取。

<a id="小数のsource-tickをまとめて素材フレームに変換する"></a>
## 批量将分数源节拍转换为素材帧

可混合整数与分数源节拍，批量读取 fit 区段的素材位置。API 只查找一次区段，按输入顺序返回最简分数。Windows 上的 JavaScript 和 Python 验证等值分数、范围或检查上限的拒绝情况，以及 110 个输出帧实际读取的素材位置。

<a id="fitリージョンの素材フレーム位置を分数で取得する"></a>
## 以分数读取 fit 区段的素材帧位置

新 API 不经取整读取指定源节拍的素材帧。将从素材第 5 帧开始的 62 帧分配到 3 个 Tick 后，起点之后 1 Tick 对应 77/3 帧。Windows 上的 JavaScript 和 Python 验证两种音高策略、区段边界、不支持的播放模式以及查找与工作预算诊断。

<a id="重なったaudio-regionの片方だけをミュートする"></a>
## 将两个重叠音频区段之一静音

测试在同一检测器源音轨上叠加 native 和 fit 区段，仅将 fit 区段静音。native 区段继续向检测器提供信号，共用 FIR 保留 fit 区段的上一采样一帧。Windows 上的 JavaScript 和 Python 对比了 110 个立体声帧，并验证了重复、清除 Visit 覆盖、保存和撤销。

<a id="検出経路のfit-audio-regionでゲインを保持する"></a>
## 保留检测器路径上 fit 音频区段的增益

参考宿主将适配乐曲时长的音频区段从原始乐曲位置映射到所选素材范围，并在线性增益处理中使用随速度改变音高的 followRate 策略。Windows 上的 JavaScript 和 Python 对比了 48 kHz 的 110 帧，并验证了清除 Visit 覆盖、保存和撤销。

<a id="検出ポートへ直結するaudio-regionの線形ゲインを検証する"></a>
## 验证直接输入检测器的音频区段的线性增益

参考宿主根据原始源位置逐帧计算音频区段增益，并将其用于音轨 FIR 效果的输入。在效果之后应用同样的增益会得到不同信号。Windows 上的 JavaScript 和 Python 对比了 48 kHz 的 110 帧，并验证了重复、区段终点、清除其他音轨的 Visit 覆盖、保存和撤销。

<a id="検出経路にある通常audio-regionのオートメーションを保持する"></a>
## 在检测器路径中保留普通音频区段的自动化

改变其他音轨的 Visit 选择后，不属于 Comp 的音频区段的增益和静音仍作用于同一素材和源节拍位置。Windows 上的 JavaScript 和 Python 比较了 48 kHz 的 110 帧，并验证了重复、区段终点、保存和撤销。

<a id="sendの有効化と送信元のミュートが同時に起きる場合を検証する"></a>
## 验证发送启用与源静音同时生效

发送启用和源静音发生在同一个 Source Tick 时，解除静音前该发送不会向检测器总线提供信号。其他独立输入仍保留。Windows 上的 JavaScript 和 Python 对比了 48 kHz 的 110 帧，并验证了清除 Visit 覆盖、保存和撤销。

<a id="連続したvisit内でミュートが効くフレームを照合する"></a>
## 验证连续 Visit 内静音生效的帧

测试在 48 kHz 下比较连续源区段内的静音点，同时验证检测器直接输入和经总线输入。从零计数的第 24 帧开始静音，第 55 帧开始重复时解除静音，第 79 帧再次静音。Windows 上的 JavaScript 和 Python 对比了 110 帧，并验证了保存和撤销。

<a id="検出経路のaudio-trackミュートをvisit編集で保持する"></a>
## 在 Visit 编辑中保留检测器路径上的音轨静音

音轨的阶跃静音生效时，普通输出和发送停止向检测器总线提供信号。直接连接检测端口时遵照连接的静音策略。Windows 上的 JavaScript 和 Python 对比了 110 帧，并验证了清除 Visit 覆盖、保存和撤销。

<a id="上流busのミュートと別トラックの検出信号を照合する"></a>
## 验证上游总线静音与独立的检测信号

即使检测器总线不将自身静音用于检测信号，上游总线静音也只停止该路由的信号。另一条音轨仍保留在检测信号中，重复区间开始时恢复上游信号。Windows 上的 JavaScript 和 Python 对比了 110 帧，并验证了保存和撤销。

<a id="検出用busのミュートをvisit編集で保持する"></a>
## 在 Visit 编辑中保留检测器总线的静音

阶跃静音按乐曲中的原始位置计算。总线输出遵循静音，检测信号在 `followMute: true` 启用时停止。重复区间时，从区间开始处重新计算已保存的值。Windows 上的 JavaScript 和 Python 参考宿主比较了 110 帧并验证了保存与撤销。

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## 在 Visit 编辑中保留立体声音轨到单声道总线的路由

将立体声和单声道音轨送入单声道检测器总线。Windows 上的 JavaScript 和 Python 参考宿主对同一个 OSTFP 应用声道平均与等功率下混，并对比了 110 帧。保存和撤销保留通道数与路由。将立体声信号直接接入单声道检测端口会被拒绝。
