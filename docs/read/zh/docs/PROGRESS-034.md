<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-034.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-034.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-034.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-034.md)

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
