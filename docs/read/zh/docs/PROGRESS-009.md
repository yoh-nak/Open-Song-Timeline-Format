<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-009.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-009.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-009.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-009.md)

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

[全部记录](PROGRESS.md) · 801–900

<a id="固定540のvalidatorでも歌唱参照を検査"></a>
## 固定 5.4.0 Validator 也检查歌曲参考

TypeScript 和 Python 的单一 Core CLI 和逐步的 OSTFP Validator 将无特殊轨道输入未解决的语音报告为核心语音参考阶段。包装诊断保持完整的输入工作。两位CLI都拒绝了考试分数结束代码1的考试,两位SDK的包装回归考试通过。Windows 已有 59 個 TypeScript 和 49 個 Python 通行。

<a id="候補readerでspecial-tracksがない歌唱参照を検査"></a>
## 候选人在Reader上没有Special Tracks的歌曲参考检查

候选版单一OSTF、OSTFP开放的常规路径连接了歌曲参考测试。拒绝未解决的语音参考,即使没有特殊轨道。兩個SDK都通過了單一和包裝的回歸案例,Windows上通過了所有59台TypeScript和Python所有49台。此前的Commit e0dc2ae的公开配置审查在GitHub Actions 46234531573上也成功了,Ubuntu macOS。

<a id="正式発行までの未確定事項を検証記録と対応づけ"></a>
## 直到正式发行为止未确定的事项,检查记录。

公开政策,规范本文版、计划识别器、SDK公开面、兼容路径、材料的实验证据和残留工作。D6-109的附加语言和主机验证政策更新到现行产品不依赖政策。合适书簿的照明经过,候选版的身份证和公开状态保持。

<a id="公開配置の規範資料に未記載のファイルがないことを検証"></a>
## 确保公开配置规格文件中没有未列出的文件

候选人公开配置的验证,符合下列 normative 文件和中间目录标签的规定的集合。未列入的文件添加返回案例加入候选合格考试。Windows 拒绝了未登记的文件,并通过了现有成果和 15 个计划。

<a id="候補公開配置の再生成を配布監査へ追加"></a>
## 候选人公开配置重生添加到分配审计

标准本文包含的候选人公开配置从同一输入到两个目录,确认目录的完整字段与发布文件的识别信息相匹配。此照添加到分布审查和保存成果的验证器中。现有Windows分布记录也通过了。包括额外项目在内的整个CI将通过以下执行进行验证。

<a id="候補コンパニオン6役割の原典と意味条件を整理"></a>
## 候选公司6角色的原典和意义条件安排

固定 5.4.0 的包装规则、转会簿的候选版、活跃成员的识别和参考条件分别符合角色。重新生成候选人公开配置,确认了标准本文的同包和15个计划的离线编辑。正式发行未完成。

<a id="coreとmanifestの候補規則を固定原典へ対応づけ"></a>
## Core 和 Manifest 的候选规则符合固定原文

D6-106的核心版本选择、Manifest的Score宣言、资产束缚、补充文件和历史,符合5.4.0原件和候选条款和判例。合适图书的照合和固定Portable DSP例的候选转移、逆投影、原始恢复重新执行并通过。Python 启动的版本 46233946396 也成功运行了 Ubuntu 和 macOS。

<a id="候補sdk対応表に成果物再照合の証拠を反映"></a>
## 候选人SDK应对表中反映了结果重新审查的证据

Ubuntu 和 MacOS 的實驗記錄執行到 46233608780 更新,包括成果重視。Windows 审计的确认操作隔离 SDK 之间的歌曲参考、PCM 资产旅行,添加了三代 Core 的反应,不需要 Special Tracks 来对应表的参考检查。合适图书、现有Windows配件和SDK兼容范围的通讯已经通过。

<a id="両非windows環境で保存済み成果物の照合まで完了"></a>
## 兩個非Windows環境中保存的成果完成

在 GitHub Actions 46233608780 中,大约4237c的Ubuntu 和 MacOS 工作都完成了,分离分配兼容测试和保存成果的重新审查都通过了。Python 启动后的运行将被跟踪为 46233946396。

<a id="草案適合監査のpython起動を17回から1回に削減"></a>
## 计划兼容审计的Python启动从17次减少到1次

在Generation Exchange中,17个案例的范围和时间限制保持了独立的输入和诊断,并将其集成到一个Python运行中。在 Windows 的隔离npm 轮子中,整个设计方案符合性测试已通过,并确认了 17 个案例的执行。在 macOS 中,需要的时间重新启动。

<a id="macos監査の時間切れを確認"></a>
## 确认 macOS 审计时间结束

GitHub Actions 46232591868 的 macOS 工作完成了 600 秒的兼容测试子过程,并未能恢复存储的结果。保持案例,将macOS子过程的最高限度扩展到900秒。Ubuntu 的最大限度为 600 秒。

<a id="配布監査の長時間工程をログで識別"></a>
## 长时间的分配审查工作记录

在运行46232591868的Ubuntu工作中,确认了所有项目的成功,包括保存的成果的重组。macOS Jobs 在确认时正在进行分布审计步骤,包括候选人兼容性。以便在重新运行中跟踪等待点,单独显示隔离CLI、候选方案和ScoreOSTFP旅行的开始。结构测试和差异测试已通过。

<a id="各osの配布監査で保存済み成果物を再照合"></a>
## 每個OS的分配檢查中保存的成果重新考慮

Ubuntu 和 macOS 的分布审查中,我们添加了同一运行中产生的 npm、wheel、skema 和 log 重新从报告中下载并连接的过程。候选人分配规格中列出了审查结果和保存成果的回应。通过了Windows的现有结果的验证器。添加的CI项目可以通过在GitHub上运行进行验证。

<a id="同梱台帳の不一致を候補適合試験で常時検査"></a>
## 同包簿不一致的候选人适合考试时常检查

同包簿的名称空间和Production版本的转换分别,并添加了两个拒绝重新计算目录长度、SHA-256的回归案例到候选计划审查中。Windows 的现有隔离npm 和 wheel 已通过了整个候选合格考试,并通过公开 ID 重新验证了 15 个图表的编辑。

<a id="候補配布に収録した移行台帳とスキーマ識別子を照合"></a>
## 提交候选人分配的转会记录和斯基马识别符

在版2的公开配置审查中,收集的图书馆的名称空间、候选人和继承文件集和同行版转移与生成元值相匹配。反映了公共配置规则。既存的 Windows 审计结果通过了两个测试,并单独改变了名称空间和生产版本转换,以重新计算目录中的 SHA-256 被拒绝。公开URL的分发和正式发布未进行。

<a id="候補版のsdk対応範囲と移行台帳を照合"></a>
## 候选版的SDK响应范围和转会记录相匹配

在 SDK 支持范围内,记录了 Ubuntu 和 macOS 的分布审计工作、源委员会、处理系统和实测操作。公开政策应对候选版的版本结合、从5.4的转移、逆投影、运行时间的证据。合适簿的19分类、固定文件89件,以及Windows分配审计的SDK兼容范围已通过。正式版本的规则本文和斯基马识别符的确认继续。

<a id="linuxとmacosの隔離配布監査が通過"></a>
## Linux 和 MacOS 的分配隔离审查通过

在 GitHub Actions 运行 46231857910 中,bb38ea5 的 Ubuntu 24.04 和 macOS 15 工作都成功了。修正了现有工作树的建筑成果的例子和测试,从Node 22.13.1、Python 3.13.9的隔离npm轮到CLI、候选计划和歌唱资产的转移。对于 Windows 的原始 VST 3 ,请参见以前的 Windows 审计记录。接下来,将公布的应对范围和规则本文和兼容转会簿合并。

<a id="linuxとmacosの配布監査経路を追加"></a>
## 添加 Linux 和 MacOS 的分布审计路径

在GitHub Actions中,Ubuntu 24.04和macOS 15的配置被添加,以便在Windows以外也可以重复相同的分布评估。在 Node 22.13.1 和 Python 3.13.9 中部署固定原始,执行现有隔离安装和候选方案的审查。由于在本地的Windows上无法使用非Windows运行时间,所以判断是在主机上的运行日志中进行的。

<a id="候補版の共通往復検証を製品非依存の名称に整理"></a>
## 将候选人版本的共同回归验证安排为产品不依赖的名称

由于候选人Score和OSTFP的存储测试是使用固定可移动DSP案例的共同验证,所以他们将脚本、测试输出和新审计报告改名为候选人旅行验证。现有报告的字段和结果路径可在验证器中继续阅读。改名后生成,单个Score和OSTFP测试,现有分配审查和SDK响应范围的合并经过。全新名称的分配审查未进行。

<a id="隔離配布物で歌唱素材と候補スキーマを再検証"></a>
## 以隔离分配的歌唱资产和候选方案重新验证

在 Windows x64 上使用 Node.js 22.13.1 和 Python 3.13.9 从干净的 4f5af9b4e2a8c90a36174d5150900fbebfb9f255 构建。CLI 检查在默认的 180 秒后超时，改用 600 秒重试后完成了分发审计。隔离安装的 npm 包和 wheel 均通过歌唱引用及 PCM 往返测试。CLI、VST3 和候选版公开目录中的 15 个模式也通过检查。核对了 sdk-distribution-TCLJdj 的分发文件、日志、19 个草案文件和 16 个候选文件的标识及 SDK 覆盖范围。本次未审计其他系统。

<a id="候補ostfp素材移行修正後の全sdk回帰検証"></a>
## 候选人OSTFP资产转换修正后全部SDK返回验证

在 Windows 的清洁 6d07c3765a97d5c82077c360da16369abffeb5d4 中重建了TypeScript,并与OSTF_TEST_PYTHON一起运行了3个在package.json上注册的测试文件。已有59件。Python 的 Unittest Discovery 已有 49 件。接下来,重建最新的分布,从隔离安装到适应候选方案。

<a id="sdk間の歌唱素材往復でpcm-wavのフレームを照合"></a>
## SDK 之间的歌曲资产 旅行中将 PCM WAV 框架合并

将与歌曲参考相结合的明确束缚资产更新到有效的48kHz、16位PCM WAV。在TypeScript→Python→TypeScript的候选人OSTFP旅行中,使用Python标准波和TypeScript的PCM测试,确认了两个框架的格式和样本值。Windows 对象测试通过了两种语言。对象是测试音响恢复,市场DAW上播放未验证。

<a id="候補ostfpの歌唱データをsdk間で往復"></a>
## 候选人OSTFP的歌曲数据在SDK之间转移

在Windows的TypeScript SDK中存储的候选人OSTFP在Python SDK上下载,并确认了Lyrics·Voice参考和明确的附属资产。在Python中重新编辑和保存曲名,并在TypeScript侧重新阅读曲名、Voice、明确束縛资产和无束縛附件的原始字符。OSTF_TEST_PYTHON 已通过 1 个对象测试。市场主机和音频编码未被验证。

<a id="候補移行で明示束縛したcore素材を解決"></a>
## 候选人转会中明确束缚的Core Asset解决

5.4.0 源的歌曲参考和语音处理测试资产,OSTFP 重复了从草案转向候选人的故障,成为 standalone-resource-unverified。转移时的核心检查,修正了两SDK,以便交付已验证的包装的明确封锁。TypeScript 构建和两种语言的对象测试都通过了 1 个。候选版本的曲名更改和重新阅读后,也可以从束缚中获得资产比特。音频编码和独立主机之间的行程未经验证。

<a id="候補ostfpの歌唱参照と素材保持を再読込で確認"></a>
## 候选人OSTFP的歌曲参考和资产保留重新阅读

5.4.0 通过 6.0 草案将 OSTFP 转换为候选人,并在保存后更改了 Score 的曲名。重新审查了 lyrics 和 Voice 的内容,并将无限制的同名附件 voice.txt 的完整字符串合并。在Windows上,我每个人都进行了TypeScript和Python的现有对象测试,并通过了两次。接下来,我们将检查包括明确连接的歌曲相关资产在内的旅行和不同主机的存储结果。

<a id="歌唱参照とパッケージ素材の境界を明確化"></a>
## 歌曲参考和包装资产的界限清晰

固定 5.4.0 核心图标的 lyricDocument、lyricVoice、vocalProfile 和vocalPerformance 相匹配。它在6.0草案中描述了不间断地连接Core ID和Active Pass的继承规则,并添加了开发者指南的例子,以从候选OSTFP中提取Score并测试。接下来将此组合的保存和重新阅读例子连接到合适测试。

<a id="歌詞歌唱のローカル参照検査を公開"></a>
## lyrics ・歌曲的本地参考检查公布

TypeScript 和 Python 使 Core 5.4.0、6.0.0-draft.1 和 6.0.0 候选人的 Lyrics ・Voice ・VocalPerformance 引用能够在没有 Special Tracks 的情况下进行测试。返回宣言序列的ID和原始工作。TypeScript 构建和两种语言的对象测试都通过了 1 个。接下来,请查看包中的 lyrics asset 参考和外部歌曲数据的界限。

<a id="製品固有のsdk統合を撤去"></a>
## 取消产品独特的SDK集成

从公开资料中删除了专门为Studio的集成规格和导线。专门的接收样品,固定产品扩展检查器,产品二元和私人设置处理分配测试的分裂被删除。共同的OSTF工具合同和匿名VST3路线保持。在 Windows 中使用现有的隔离npm 轮子和匿名 VST3 ,check_installed_sdk_clis.mjs 以 0 结束代码完成。合适的图书馆19分类和固定文件89件也合并了。删除 C++ 产品展示专门测试输入,并将框架界限的共用维克特转移到任何第四个论点。C++ 未进行测试。接下来,我们将继续共同的Lyrics·歌曲参考的检查。

<a id="2026-11-29--製品非依存の配布監査で共通提案apiを検証"></a>
## 2026-11-29 — 产品不依赖的分销审查中检查共同建议API

清洁的 `618cdf9a035ec30fdd777e905f7279ed627a424c` 在Windows x64的Node.js 22.13.1和Python 3.11.9中重建。隔离npm和轮子API产生的扩展要求完全一致,独立VST3回应。与传统的 velocity 提案一致,拒绝不响应操作,CLI、SQLite、Render 和候选人公开计划已通过了 15 项。`sdk-distribution-rU8olV` 与其分配和记录相结合。下面是标准的其他常见功能和非Windows环境的验证。

<a id="2026-11-29--共通提案要求を配布試験に接続"></a>
## 2026-11-29 — 共同提议要求分配考试连接

在独立的VST3分布测试中,我们安装了速度和扩展操作要求,并从TypeScript SDK中产生。如果 Python Wheel 也指定,则要创建、分析和检查相同的扩展要求,并检查发送的字符是否符合。编辑和记录检查进行了。接下来,使用测试模块进行清洁的分配审查。

<a id="2026-11-29--両sdkで共通提案要求を組み立てる"></a>
## 2026-11-29 — 两SDK 共同提出建议。

TypeScript 和 Python 已从交谈的对象和操作中产生共用建议要求,并添加了 API 来检查受益者四个字段。保持操作独特的JSON在原始字段,拒绝未达成协议操作,对象不一致,超大小,额外的密钥,重复密钥。通过了14个TypeScript测试和12个Python测试。兩個SDK所產生的要求完全一致,獨立的Windows VST3返回了未註冊的擴展操作的建議。产品独特的处理和操作独特的输入验证将放在呼叫侧。

<a id="2026-11-29--sdkの公開面と配布検証から製品依存を除去"></a>
## 2026-11-29 — SDK 的公开面和分销验证将取消产品依赖

查看 TypeScript、Python、C++ 和 Rust 的公开页面。没有确认具有 Studio 名称的公开函数或固定 Studio 名称空间的 Core 实施。多功能的生产扩展API保留了呼叫方指定任何名称空间和版本。从 API 参考和共享测试中删除 Studio 独特的名称空间,并将 SDK 兼容表的验证转换为无产品分发审查。产品审计将作为任何集成记录保持。隔离的13个TypeScript、11个Python、无产品二元分销记录和现有任何产品分销记录的连接已经通过。

共同提议转移的C++试验中,保持了每个现有提议的IID。建立了独立的Windows测试工具,并获得了相同的常见IID的传统速度提议和未注册的测试扩展操作,并确认拒绝不响应操作。隔离分配物的CLI测试已通过。实际产品共享运输的相互操作未被验证。

<a id="2026-11-29--汎用sdkの開発方針と拡張交渉を確認"></a>
## 2026-11-29 — 确认多用SDK的开发政策和扩展谈判

AGENTS.md 和开发计划反映了 SDK 的目标使用前、Studio 产生的多功能操作优先事项、产品独特处理分离、初始发布条件。目前的推荐检查、限制编辑和保存将与产品选择算法分开,Windows模块和默认预定设置依赖于任何分配测试。VST3的现有建议路线使用操作性IID,并在草案中列出了添加共享运输的政策。未登记操作到核心,相互互相应的扩展操作、必备功能和只一方提供的操作都以共同的维克特合并。已有 13 个 TypeScript 和 11 个 Python 隔离。接下来,保持现有操作,同时尝试共享转移,并将整个标准SDK的实施进行平行。

<a id="2026-11-29--studio本体で外部sdk作成の候補を開く"></a>
## 2026-11-29 — 在工作室中打开外部SDK创建的候选人

Windows 版 Studio(SHA-256 ) `be74c79e3c4f655c8206dcc79170a09c0dcb37483e0def933b3145f3e6337b2d`)在隔离SDK生成的单一6.0候选人和候选人OSTFP,SDK改名的候选人OSTFP开启启启动考试通过。更改后候选人 ZIP(SHA-256 `29f7c9b722853c030e39198424cb33e56c7735ec17e0aba6205dd7240ce490c7`)持有2個資產和1個歷史,在Studio開放的前後工作相匹配。固定 5.4 时间线考试也通过了。由 Studio 本部编辑的候选人保存未经验证。

<a id="2026-11-29--studio実製品3種を同じ配布監査で検証"></a>
## 2026-11-29 — Studio 实质产品 3 种 同一分销审查

在第一次审查中,平行建筑更新了Studio的Note Split,并发现了输入黑客的不一致性,并停止了它。将二元固定在分配外的工作文件夹上,清洁 `f1da73fa06e4c06fe2461918ae0e55c22b456084` 然后再执行了。`sdk-distribution-I3XtxU` 在Scale Editor的状态恢复、Velocity Shaper的外语旅行、Note Split的保存、重新阅读、竞争和Undo的验证,并以单独的命令将15个公开方案和分配物合并。SDK的响应范围也记录了实际产品3模块的黑客。该工作室的现有概述阅读测试和Note Split的单一核心OSTFP 1.4磁盘旅行测试也通过了。Studio本体的候选编辑保存和第三方DAW的相互流动未经验证。

<a id="2026-11-29--studio製note-splitの提案を確定再読込undo"></a>
## 2026-11-29 — Studio 制作的 Notes Split 的提议确认、重新阅读、Undo

交付CLI审计 `OSTF_STUDIO_NOTE_SPLIT_MODULE` 添加了。Windows 独立流量获得的实际产品使用 2 个笔记,每个 4 个发音,在隔离的 TypeScript 和 Python SDK 中保存 5.4 和 6.0 候选人的 OSTFP 并互相重新阅读。与候选人的Score byte,笔记的位置和速度,非选择的笔记相结合,拒绝在SQLite的旧选择和竞争,保持不同的项目,并在Undo后重新连接确认了原来的ZIP的完整一致性。通过 Studio 本体和第三方 DAW 的旅行未经验证。接下来,将实际产品3模块的测试总结为清洁分销审查。

<a id="2026-11-29--note-splitterの確定競合undoを独立ホストで検証"></a>
## 2026-11-29 — Note Splitter 确认、竞争、Undo 以独立主机验证

從公開IID獲得的試驗VST3分配提案,在選擇時改訂和主機預訂ID上進行了檢查。在现有SQLite检查点API中保留了候选人的OSTFP,并拒绝基于相同修正的竞争和旧选项的重复使用。保留了不同的项目的名称空间,然后关闭SQLite后重新打开,以确保与ZIP原始完全一致。产品DAW和Studio本体的Undo保存路线未被验证。

由 Studio 制作的 Note Split 的现有 Windows 模块(SHA-256 ) `9530fdfe4e641b62ecec5c7be6857edcd66fa45eb03223f7828ea694eb59dabd`他们在独立的流程中发现。公开提案的2个笔记,每个4个发音都经过了两种语言的隔离SDK测试。接下来,该产品提议也将通过候选人OSTFP的确认、重新阅读、Undo考试。

<a id="2026-11-29--公開vst3のnote-splitter提案をostfpに保存"></a>
## 2026-11-29 — 将 VST3 的 Notes Splitter 提议保存到 OSTFP

由独立的Windows Prolov从VST3考试中获得的公开IID分配提议,在隔离的TypeScript和Python SDK中存储到5.4和6.0候选人的OSTFP。在相互重新阅读中,Score的完整字符一致,分配后Note ID、时间、速度、空点提议的Note和选外的Note保持,候选OSTFP的插件状态保持。接下来,我们将继续通过主机的修订和Undo连接公开建议的确认路径,并在实际产品模块中进行验证。

<a id="2026-11-29--note-splitterの公開vst3試作iid"></a>
## 2026-11-29 — Note Splitter 的 VST3 试用 IID

在工作室中使用SDK的Note分割建议测试开始,所以随意 `split-notes` 在公开VST3的试用IID添加。实施了C++的公开界面和主助,并建立了Windows的测试VST3和独立流程。通常的VST3类被排除,从测试工具中获得的建议与隔离TypeScript和Python SDK的现有分子相匹配。采用到实际产品和由公开IID获得的建议编辑确认和保存之路未经过验证。

<a id="2026-11-29--lf版規範文書を含む配布監査完走"></a>
## 2026-11-29 — LF版规格文件的分发审查完成

Windows x64 的 Node.js 22.13.1 和 Python 3.11.9 清洁 `7baff02fd942b84adc5520a5c1b823915ba812f0` 然后再进行分配审查。`sdk-distribution-2GGbqT` npm、wheel、CLI、SQLite 和 Render 方案已经过验证,并将 15 个候选方案和 6 个标准源文件合并。相包的标准源与原创委员会的Git blob完全一致。在此运行中使用的OSTF Tools是测试输入。

<a id="2026-11-29--規範文書付き配布監査と改行の再現性"></a>
## 2026-11-29 — 標準文件與分配檢查及改變的重複性

清洁的 `6a2a6ab433fd6bdce2c9680786113c8264127a3d` 使用 Windows x64 的 Node.js 24.19.0 和 Python 3.13.9 `sdk-distribution-TeARVU` 审查已经完成了。實產品Scale Editor的設定恢復,Velocity Shaper的外語旅行,公開15個計劃的編輯,同包標準來源的黑客傳播通過。随后,解决了工作树的CRLF产生的差异,并将标准源分发到LF。播放的 6 个文件与同一组文件完全相匹配,15 个图表可以编译。改造统一后分布式的重新审查和Windows以外的环境未进行。

<a id="2026-11-29--公開候補の規範文書を配布目録に束縛"></a>
## 2026-11-29 — 将公开候选人的标准文件绑在分发目录中

在目录版本2中,候选人规则4文件、转会簿和CC0许可证在原来的相对通道上记录,使其能够匹配长度和SHA-256。15 确认了计划的离线编辑,旧目录的验证,从候选文件列表中删除和同长度的修改拒绝。接下来,将以新目录重新进行分配审计,并继续确认正式发布所需的文件单式。

<a id="2026-11-29--公開候補目録に版結合と継承元zipを固定"></a>
## 2026-11-29 — 公开候选人目录中将版合并与继承人ZIP固定

此分類上一篇: Core、Manifest Score 與固定 5.4 ZIP 版本、長度、SHA-256 相結合所有 16 名重新生成的会员的识别信息已被审查,符合 JVPL03 ,15 个图表可以在线编译。分别修改目录版、Score版本连接和继承人ZIP黑客的对立输入被拒绝。还检查了旧记录。下面是可以跟踪标准文档版本的候选文件,并在Windows以外进行分发验证。

<a id="2026-11-29--公開配置コンパイル込みの低バージョン配布監査"></a>
## 2026-11-29 — 公共配置编辑包含的低版本分布审查

Windows x64 的 Node.js 22.13.1 和 Python 3.11.9 清洁 `cd696ceebc773ad7d8ce96bc683c0132bb35a7c2` 然后再进行分配审查。`sdk-distribution-JVPL03` 在 npm、wheel、CLI、SQLite、Render 草案和候选人的合适性测试中,公开配置的 CLI 报告了 15 个计划的编译。以另一个命令重新查看分布物・Log Schema的识别信息。发展宪章添加了候选人版、标准优先关系、转会记录和验证范围的参考顺序。接下来,将候选人的版本和标准文本固定到分销目录中,并继续在Windows以外的分销验证。

<a id="2026-11-29--nodejs-22で公開配置の単独コンパイルを確実に実行"></a>
## 2026-11-29 — 在 Node.js 22 中安全运行公开配置的单个编辑

Node.js 22.13.1 中的 `import.meta.main` 由于未定义,上次审计的公开配置CLI单独没有进行编辑。修正了输入点评估,并确保分配审计中,CLI报告了编辑件数。上次的 `Xfoc5I` 在修正后的CLI上从Node.js 22.13.1和24.19.0的公开配置编译离线,并确认了15个图表。在 Node.js 22.13.1 中,因缺乏论点而被确认失败。

<a id="2026-11-29--nodejs-22とpython-311で配布監査完走"></a>
## 2026-11-29 — Node.js 22 和 Python 3.11 的分布审查完成

清洁的 `bf737d5220d30da5c7d584f70be34ed566f9e433` 从那时起,在Windows x64的Node.js 22.13.1、Python 3.11.9中重建npm和wheel,隔离CLI、OSTF Tools的测试输入、SQLite、Render、草案和候选方案的审查完成。`sdk-distribution-Xfoc5I` 与其分配和Log的Hash相结合。使用新轮子的Python测试48行,并通过了Unicode 15.0正式NFC和NFD正规化维克特19.074行。在此分布审计中,没有实行原始VST3。接下来,我们将继续对Windows以外的分布验证,并确认官方版本的规则文本和识别符。

<a id="2026-11-29--python-311でunicode-15のzipパスを検査"></a>
## 2026-11-29 — 使用 Python 3.11 测试 Unicode 15 的 ZIP 通道

重新审查经过Render项目后,由于Python 3.11包含Unicode 14而停止了非ASCII名称输入的草案计划审计。在 Unicode 15 中添加的 10 个字符的连接类,保持了 UTF-8 旗帜、NFC 和小字符的冲突判断。在Python 3.11.9中,我完成了一次回归测试,并与Python 3.13.9的定义和比较密钥和3,004输入相匹配。接下来的修正后创建轮子,并重新执行整个分配审计。

<a id="2026-11-29--配布監査のrender試験からソースローダー依存を除去"></a>
## 2026-11-29 — 从分布审计的Render测试中取消源载器依赖

在 Node.js 22.13.1 和 Python 3.11.9 中重建了 npm 轮子,并通过了 CLI、工具编辑和 SQLite 工程。由于Render测试启动并停止了Node.js 24的源载器,所以分布审查修复了将隔离安装的JavaScript直接下载。修正后的Render对象考试在同一轮时间通过。接下来,我们将以清洁的委托重新执行整个分配审计。

<a id="2026-11-29--windows-x64で最低版に近い配布実行を検証"></a>
## 2026-11-29 — 在 Windows x64 中检查最小版本附近的分布运行

Node.js 22.13.1 和 Python 3.11.9 的组合也完成了两种语言的 CLI 测试。确认了 velocity 编辑和 Notes Splitter 的相互重新阅读。

正式的Node.js 22.0.0 和 22.13.1 与分布式 SHA-256 相匹配,Python 3.11.9 的集成分布也发行。使用现有审计的隔离npm,在Node.js 22.0.0上完成了Validator Converter、候选人的参考诊断、保存、转移和恢复的CLI考试。Python 3.11.9 已安装的轮子离线,与 Node.js 22.13.1 交换检查点,从完全一致的重新传输,SQLite 转移,竞争,保存回应损失的恢复经过。这次考试使用了现有分配。在每个环境中,重建和Windows以外的分布测试将留下。

<a id="2026-11-29--ランタイム条件とsqliteの追加実測"></a>
## 2026-11-29 — 运行时间条件和SQLite的额外实验

在兼容性记录测试中,我们将SDK的版本和运行时间条件与npm和Python包定义相匹配。在 Node.js 22 系列中将 SQLite 适配器用于标准启动的条件添加到 API 参考文献中。在 Node.js 24.22.3 和 Python 3.13.9 重新执行现有隔离分配的检查点测试,并通过了完全一致的重传、SQLite 转移、竞争和保存回应损失的恢复。在 Node.js 22 和 Python 3.11 中,分布和运行仍在受验证。

<a id="2026-11-29--sdk対応範囲と配布監査を直接照合"></a>
## 2026-11-29 — SDK 接收范围和分配审计直接

成果检测器 `--scope sdk/SCOPE.json` 添加了。现有的 `sdk-distribution-OJG6jU` 相比之下,记录的源委员会、运行时间、候选人公开计划和Studio实品的测试证据都合并了。在对比考试中,他们分别拒绝了兰时间、候选人Manifest版和源委员会的不同意见。接下来,将验证的组合放入正式版本的响应环境和操作范围。

<a id="2026-11-29--sdkの機械可読な対応範囲を候補版に照合"></a>
## 2026-11-29 — SDK的机械可读的响应范围适用于候选版

`sdk/SCOPE.json` 在Windows x64的建筑隔离安装经验,验证运行时间,Core 6.0.0和Manifest 2.0.0版本的结合,候选人的验证对象操作记录。在合适性图书的测试中,将记录的候选版本转换图书和TypeScript SDK的版本与包定义相匹配。正式标准的发行、SDK的响应声明和其他环境将继续单独确认。

<a id="2026-11-29--実製品を含む配布一式の監査"></a>
## 2026-11-29 — 包括真实产品在内的分配单式审查

`07fa1f02f57e9d8cfd59c7a84dc422766d3949ca` 清洁的工作树。 `sdk-distribution-OJG6jU` 审查已经完成了。Scale 编辑器的非默认设置恢复和 Velocity Shaper 的候选OSTFP 相互重新阅读通过了隔离npm 轮子。在不同的命令中,将CLI日志、分配物、草案和候选方案、候选考试日志和Studio入口的识别信息结合起来。在合成数据的对抗测试中,拒绝了相同长度的记录更改和实际产品记录的缺乏。接下来,正式版的规则本文、版本识别器和SDK表示响应的操作将与确认的证据相匹配。

<a id="2026-11-29--配布cliログとネイティブ試験入力の識別"></a>
## 2026-11-29 — 分布的CLI日志和原生考试输入的识别

分布审计安装了CLI的日志和其黑客。如果要进行VST3的随机测试,则先行测试模块和实际产品模块的长度与执行后进行黑暗。结果物验证器应对记录和指定测试输入的作用。Node 编辑和现有 `sdk-distribution-jB3RIO` 检查已经通过了。接下来,将新的审计结果与实际产品日志和识别信息相结合。

<a id="2026-11-29--実製品の非既定設定を復元"></a>
## 2026-11-29 — 恢复真实产品未定设置

在 Studio Scale Editor Windows Synth 测试中,已将已获得的默认组件状态的窗口宽度从 1120 转换为 1320。实际产品接受设置并将重新输出状态存储在OSTFP,并从另一个重新阅读的过程中重新应用候选OSTFP。重新获取的设置与原来的存储字符相匹配,代码的公开建议也相匹配。控制器的状态、其他设置、产品DAW的配置恢复未被验证。

<a id="2026-11-29--scale-editorの実製品コンポーネント状態を再適用"></a>
## 2026-11-29 — 重新应用 Scale Editor 的实际产品组件状态

Windows 验证流程 `--capture-state` 添加了。指定班级 `IComponent::getState` 获得高达65,536位元,并使用从Studio Scale Editor获得的默认状态为 5.4 和 6.0 候选人的 OSTFP 的资产绑定。從OSTFP重新閱讀的候選人狀態到不同過程的同一班級 `setState` 交付后,同一状态获得的代码的公开提案一致。两种语言的SDK也确认了Score和Production文件和状态资产的一致性。除了默认值之外的设置,控制器侧状态,产品DAW的恢复未被验证。接下来,检查可区分的默认值和设置的恢复。

<a id="2026-11-29--scale-editor構成を伴うostfpの編集保存"></a>
## 2026-11-29 — 保存 OSTFP 的编辑与 Scale Editor 配置

Windows Synth 版本 Scale Editor 的已知 IID 所获得的实际产品提议已确定为 5.4 和 6.0 候选人 OSTFP 与 Production Session 的两种语言隔离SDK。重新阅读后得分,生产文件,连接状态字符,并确认工具和音源的顺序,维帕斯,不使用时政策,竞争拒绝和Undo。组成状态使用不透明的字符串进行维持测试。接下来,从实际产品中获取的状态,分别检查设置恢复和恢复后公开建议。

<a id="2026-11-29--実製品scale提案を両言語の隔離sdkで比較"></a>
## 2026-11-29 — 實際產品Scale提案與兩種語言隔離SDK比較

已安装的CLI的任何Studio产品测试扩展。从实际产品中获得的相同的Scale建议,分离TypeScript和Python的固定 5.4 和 6.0 候选人的OSTFP 分别确定。兩個SDK重新加載的Score在比特單位上一致,拒絕競爭,並確認在Undo完全恢復原始ZIP。成果先行。 `sdk-distribution-jB3RIO` 我重新利用了它。接下来,在Scale Editor的Production Session配置的候选OSTFP中,确定的Score和工具设置都符合。工作室 `467a6cc064dca7b0689eb607cf27f28e86b9e7f9` 因此,6.0候选人使用阅读专门的概述显示,所以Studio 和第三方DAW 的编辑保存和重新阅读的实际产品测试需要相应的建筑。

<a id="2026-11-29--配布一式の再検証とstudio製scale-editorの公開契約"></a>
## 2026-11-29 — 分布式重新验证和Studio Scale Editor的公开合同

`3b02c192b2e4a087a66a5828381ad76022abfd74` 在清洁的工作树,使用TypeScript 5.9.3和Python 3.13.9重新检查隔离npm 轮子。第一次安装的CLI项目在180秒内结束,下项目的最高限度转换为600秒的重试成功。`sdk-distribution-jB3RIO/verification.json` 与分配物、计划、候选日志、工作室考试输入的识别信息相结合。固定 0.7 检查点的外语交换、SQLite 转换、竞争和回应损失恢复也重新确认。

在使用相同的隔离分配的单独运行中,我们在主机中发现了具有公开IID的Studio Scale Editor的Windows Synth版本,并在TypeScript SDK中确定了主机创建代码的建议。5.4 和 6.0 候选人从单个Score 和OSTFP 重新下载的Score 的比特一致,拒绝旧编辑,Undo 确认 ZIP 原始恢复。工作室 `tools/check_scale_sdk.py` 但是,同一产品模块在Python参考主机上进行了测试,并通过了Core 5.4/OSTFP 1.4的建议、确认、重新阅读和原始恢复。产品模块SHA-256 `79db8c4e6827157423d0dc18a5fb16ff7803ec2759897e18f48bfd3d3dcf85e3`是的。Studio 應用程式與第三方 DAW 的相互重新儲存,並且在候選人中恢復工具配置未被檢查。接下来,将相同的产品建议与候选人OSTFP进行比较,并在Python的隔离分配中确定。

<a id="2026-11-29--distributed-sessionのホスト適合条件を明文化"></a>
## 2026-11-29 — 分布式会议的主持人符合条件

合适性本文中分开独立历史、持久化、认证、手表、交货,并列出由主机授权的 ID、手表安卡和实时同步和认证的验证条件。API 参考添加了重新打开和重新发送,如果保存结果不明。合适性记录的19系列和固定89名成员的检查通过了。运行代码没有改变。接下来,将产品边界的剩余条件和标准和分发SDK的发行条件相匹配。

<a id="2026-11-29--sqlite保存応答喪失後の固定07復旧"></a>
## 2026-11-29 — SQLite 保存回复损失后固定 0.7 恢复

隔离分布的TypeScript和Python两者在SQLite事件输入后立即保存回复和即时重新加载失去情况模拟,SDK `unknown` 我确认要回来。在另一方的SDK上打开DB,并重新发送相同的事件时,修正2的确认状态和共用维克特的字符串保持,并被视为重新发送。对象的分配考试单元和记录检查通过。产品内部的恢复和OS的强制停止、停电未被验证。

<a id="2026-11-29--sqliteチェックポイントの異言語プロセス間競合"></a>
## 2026-11-29 — SQLite 检查点的外语过程之间的竞争

隔离分布的TypeScript和Python SDK从不同的过程连接到相同的SQLite DB,两者在阅读修改1后与相同的保存候选人竞争。保守只有一个成功,对手回归了竞争。最终修正为2 ,保存工作符合确认记录。分配审查中包含的对象考试单独进行。产品主机、故障发生时的回归、时钟同步、通信交付是另一个验证。

<a id="2026-11-29--配布sdk間でsqliteの固定07チェックポイントを再開"></a>
## 2026-11-29 — 在分布SDK之间重新启动SQLite的固定0.7 点检查

以分离分布的TypeScript SDK准备到SQLite DB,保存固定状态0.7,关闭连接,在Python SDK中打开相同的DB,确认事件。通过 TypeScript 重新打开,确认与常见维克特完全兼容,旧保存修复拒绝更新,重发时修复和维持字符串。分布审查的对象考试单元和合适性记录检查进行了。这次使用的是连续连接到相同的本地DB,产品主机、认证、同步时钟、网络交付和同时访问时的耐受性未被验证。

<a id="2026-11-29--固定07チェックポイントの配布sdk間交換"></a>
## 2026-11-29 — 固定 0.7 检查点分配 SDK 间交换

在隔离安装的两个SDK,阅读了互相保存的准备检查点,并确定了相同的固定0.7事件。预备记录1748位和确认后2312位都与共用维克特相匹配,并确认Python的确认记录在TypeScript中重新阅读、重新发送,并且没有额外写入。将考试纳入分配审计中。额外的考试单元和记录检查已经进行,补充后分配审查的全部重新执行尚未进行。接下来,将真正的主持人保存路径和时钟和通信的适当范围相匹配。

<a id="2026-11-29--固定07の独立履歴と共通チェックポイントを検証"></a>
## 2026-11-29 — 固定 0.7 的独立历史和共同检查点的验证

与分离分布的TypeScript、Python SDK,已输入固定0.7的准备文件和4个事件的独立历史API。同一停止状态、修正4、最终Visit引出,不接受同一拜特的重发,拒绝了破坏顺序的历史。接收的事件和准备的文件的完整工作。除了草案计划审查之外,在两SDK中进行了共通检查点的保存工作和损坏拒绝的来源测试。接下来是分配SDK之间直接交换保存检查点的考试。

<a id="2026-11-29--固定distributed-session-07のイベント保全"></a>
## 2026-11-29 — 固定分布式 Session 0.7 的事件保存

固定 0.7 重新发布的开始、分配变更、签证变更和停止的四种,分别记录在一个 5.4 分布式测试 ZIP。隔离安装的TypeScript、Python SDK的草案计划审查,所有4种预测试 `draft-companion-unsupported` 返回,确认评论提取物保留了事件文件和每个元ZIP的完整字符。收集和保存的历史和正在进行的状态转移是此验证范围之外。接下来,将分布范围和固定版本的独立生命周期测试与合适性记录相匹配。

<a id="2026-11-29--固定distributed-session-07の変換拒否と原本保全"></a>
## 2026-11-29 — 固定分布式会议 0.7 的转换拒绝和原始保存

由候选人明确向 5.4 投影的固定 0.7 已准备的文档在隔离安装的 TypeScript 和 Python SDK 中进行了测试。5.4 从草案到草案的沉默转移 `draft-companion-unsupported` 返回文档通道,作者拒绝转换。评论的提取保留了文件和ZIP原始的完整字母,并拒绝指定超过一个字母的最高限度。候选人斯基马审查已通过。接下来,我们将检查固定 0.7 的运行中事件系列分别保存的路径和响应范围。

<a id="2026-11-29--役割別の変換診断と配布試験を対応付け"></a>
## 2026-11-29 — 角色不同转型诊断和分配测试

合适的笔记本 `companionDiagnosticEvidence` 在固定 5.4 的预检查和从候选人到 5.4 的逆投射确认的诊断注册。以隔离安装的TypeScript、Python SDK重新执行候选方案审查,并确认为什么阻止Generation、Reproducibility、Prepared Session的逆投影以及每个会员护照。固定 0.7 文件到草案未回应的诊断将留下专门的角色分配测试。下面是固定 0.7 的转换拒绝和历史保存的确认。

<a id="2026-11-29--付属文書の変換診断とrust証拠診断の整合"></a>
## 2026-11-29 — 附件的转型诊断和Rust证据诊断的集成

转换合同的角色不同转换阻碍的原因和Writer的诊断。Rust的候选人Package Evidence区分了结构欺诈和现实Manifest的对象不一致,后者 `SDK.STALE_ARTIFACT` 要做。Windows Rust 1.85.1 已通过 18 个单一和 1 个共享集成测试,其中包括有效和旧的证据。TypeScript 和 Python 的转换 API 没有改变。接下来将与版和诊断表相匹配的分布测试的证据连接到书簿中。

<a id="2026-11-29--60候補のアクティブ付属文書を継承規則に対応付け"></a>
## 2026-11-29 — 6.0 候选人的活跃附件符合继承规则

他分别列出了6个角色,并列出了固定5.4系列、候选人的家庭版、重新绑定和历史保留的条件。符合性图书工具将表的角色和版本与转换图书相匹配。19系列、固定89名成员、草案带19个文件和65个文件之间的参考测试经过。由于 SDK 的代码和图表的值没有改变,分布测试将参见现有证据。下面是角色转换失败和诊断的反应表。

<a id="2026-11-29--60候補の規範適用順を明文化"></a>
## 2026-11-29 — 6.0 候选人的标准适用顺序 明文化

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` 其中,从版本连接中选择规则的程序,固定 5.4 和候选差异的优先关系,撤回的草案差异,结构与意义的相匹配,转换时重新连接,候选URL与同包依赖的处理。D6-106 被更新为开发招聘判决。合适性簿的19系列、固定89名成员的检查和差异检查经过。由于文件变更,分发的SDK考试没有重新进行。接下来将附件文件的活跃版本和继承条款列入一表。

<a id="2026-11-29--typescriptpythonの隔離配布監査を再実行"></a>
## 2026-11-29 — 重新启动 TypeScript 和 Python 的隔离分布审查

清洁的 `cab2ce2` 使用Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3。當地npm輪的生成和隔離設置,兩個SDK的CLI,OSTF工具的JSON幻想,轉移和恢復,草案18和候選15計劃,公開預算配置,工作室接收檢查通過。审计记录是 `artifacts/sdk-distribution-dkUdZW/verification.json`是的。与产品版Studio 或第三方DAW 的旅行不包括在此重新运行中。接下来确定了规范本文的采纳和正式宣布操作的其他验证范围。

<a id="2026-11-29--候補スキーマ再監査とrust適合性台帳"></a>
## 2026-11-29 — 候选人计划重新审查和Rust合适性记录

候选人15计划和公开预定配置16文件播放,在Node 24.19.0和本地AJV 2020中从固定5.4的差异,公开预定ID参考,TypeScript候选人Reader进行测试。Python Lancers 无法使用,而在本次候选人审查中,Python 路径尚未实施。在Rust 1.85.1中,单独通过了18件和全部集成10件,并将对象操作和测试的位置添加到合适性记录中。接下来,通过包括Python在内的分布路径重新验证,更新标准采用的残留条件。

<a id="2026-11-29--rust-sdkの調性読取とリリース条件再点検"></a>
## 2026-11-29 — Rust SDK 的兼容阅读和发布条件重新检查

固定 5.4 核心 `key`・`keyChange` 根据定义,保持初步的调整和调整变化,主音的写作,未注册的模式名称,不调整和未指定的区别。Windows Rust 1.85.1 已通过 18 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。确认公开政策的残条件,正式识别和标准本文的确认,应对声明整体的适当性,对所涉及环境的分配验证继续必要。接下来,更新合适性记录和候选方案的确认。

<a id="2026-11-29--rust-sdkのspecial-tracks-id衝突とボーカル値域"></a>
## 2026-11-29 — Rust SDK 的 Special Tracks ID 碰撞和语音值范围

Python SDK 的 Special Tracks 参考测试,并检查 Harmony、MIDI、Take Group 等概述未投影声明和 Special Tracks ID 的冲突。按语音管的补充、单位和参数、有限值和正规化值范围以及Technique Breath Event的强度进行测试。Windows Rust 1.85.1 已通过 17 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。下面是剩下的Core参考验证和发布条件的重新检查。

<a id="2026-11-29--rust-sdkのspecial-tracksとchorusメンバー照合"></a>
## 2026-11-29 — Rust SDK 的 Special Tracks 和 Horus 會員連結

固定 5.4 `ostf-special-tracks-1.0.schema.json` 按照《特殊轨道》章节,将Lyrics、Vocal、Chorus的概述返回宣言顺序。lyrics 文档和语音属性,语音响应的核心跟踪,同一语音的语音声明重复,Chorus 成员检查是否指的是相同的个人资料的语音声明。Windows Rust 1.85.1 通过了 17 个单一和 1 个 TypeScript 生成候选人的 ZIP 集成。与未投影的核心区域的ID冲突,所有方案项目,语音值范围是下一个项目。

<a id="2026-11-29--rust-sdkのボーカルイベント時刻とカーブ範囲"></a>
## 2026-11-29 — Rust SDK 的语音事件时间和卡布范围

符合固定 5.4 全网路手册的语音时间规则,拒绝对相同的音频、剪辑、启动点的 phoneme 事件进行无序的混合和顺序值的重复。事件的绝对起点、Clip终端、卡布点的单调增加、Pitch Curve点的对象笔记门内(半开放间隔)合并。Windows Rust 1.85.1 已通过 17 个单一和 1 个候选 ZIP 集成。下面是Chorus成员参考和语音参数的含义限制。

<a id="2026-11-29--rust-sdkのボーカルカーブとイベント参照"></a>
## 2026-11-29 — Rust SDK 的语音卡和事件查看

符合固定 5.4 核心方案和全网路手册的语音所有权规则,在剪辑中的语音重复、字体和事件的ID、语音所有权笔记的明确参考、Pitch Curve 的字符笔记和Phoneme Event 的字符文件属性。TypeScript 生成候选人 ZIP 添加了 Pitch Curve 和 Phoneme Event。Windows Rust 1.85.1 已有 16 个单一和 1 个集成。下面是相同的字符串的phoneme事件顺序, 圆圈范围, 参见Chorus成员。

<a id="2026-11-29--rust-sdkのvocal-performance所有参照と歌詞付き候補zip"></a>
## 2026-11-29 — Rust SDK 的 Vocal Performance 所有权参考和 lyrics 与 ZIP 候选人

固定 5.4 `vocalPerformance` 根据定义,性能的声音属于剪辑的跟踪,显示笔记列表只包含相同剪辑的笔记,并检查所有相同的声音的局部Alignment。他用TypeScript SDK创建和阅读了包括Lyrics、Voice、Alignment、Vocal Performance在内的候选ZIP,并与Rust同步。Windows Rust 1.85.1 已有 15 个单一和 1 个集成。下面是语音卡布事件的参考和Chorus成员组成。

<a id="2026-11-29--rust-sdkの歌詞内部とvoiceの参照検査"></a>
## 2026-11-29 — Rust SDK 的 Lyrics 内部和语音的参考测试

固定 5.4 `lyricPhrase`、`lyricUnit`、`lyricAlignment`、`lyricVoice` 根据定义,将列入 lyrics 中的参考先、Note Track 链接、Alignment 中的 Lyrics 文档和 Track 属性。无语指定的Alignment 会确认存在。Windows Rust 1.85.1 已通过 15 个单件和 1 个候选 ZIP 返回考试。lyrics 链接的正确例子在单一考试中确认。下面是Lyrics的候选人ZIP,Vocal Performance的参考和未符合的核心区域的测试。

<a id="2026-11-29--rust-sdkの主歌詞文書参照と歌詞素材id"></a>
## 2026-11-29 — Rust SDK 的主 lyrics 文档参考和 lyrics ・ asset ID

固定 5.4 `schema/ostf-5.4.0.schema.json` 与Python SDK的Song参考,`primaryLyricDocumentId` 查看 lyrics 文档的指示,并返回概述。lyrics 文件、句子、单位、Alignment、Voice 和 Asset 声明的 ID 添加到现有 Core 概述的 ID 索引中。在 Windows Rust 1.85.1 中,有 15 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。下面解决了 lyrics 内部的链接和参考到 Notes Track。

<a id="2026-11-29--rust-sdkのscore主要idとメロディートラック参照"></a>
## 2026-11-29 — Rust SDK 的Score 主要 ID 和 Melody Track 查看

符合固定 5.4 Core ID 规则和 Python SDK 的 Song 参考测试,拒绝跟踪、剪辑、笔记、音频插槽 部分之间的 ID 冲突。主旋律和旋律列表的跟踪,列表中的重复,主旋律列表中的属性也被检查并作为总结返回。Windows Rust 1.85.1 通过了 15 个单元和 1 个 TypeScript 生成候选人 ZIP 的集成。接下来,请查看 lyrics 文档参考和其他不包含在概述中的 Core ID 区域。

<a id="2026-11-29--rust-sdkのクリップ表示とノートid照合"></a>
## 2026-11-29 — Rust SDK 的 clip 显示和 note ID 相匹配

在 Score 概述中,返回 clip 的任何显示名称和有效状态。固定 5.4 `docs/COMPLETE_MANUAL.md` 按照Core ID的规则,每个读者的 clip ID 和 note ID 都会在整个Score 中相匹配。在 Windows Rust 1.85.1 中,有 15 个单一和 1 个 TypeScript 生成候选人 ZIP 集成。包括其他类型的ID在内的整个文件的检查是下一个工作。

<a id="2026-11-29--rust-sdkのscoreノート概要"></a>
## 2026-11-29 — Rust SDK 的 Score Note 概述

5.4 和 6.0 候选人的评分概述,将笔记的剪辑相对位置、绝对位置、长度、Pitch 或Sound Slot、Vesity 或有效状态。剪辑开始前的笔记,如果绝对位置不负。Sound Slot 声明索引,未解决的笔记参考将返回诊断。在 Windows Rust 1.85.1 中,已有15个单一和1个TypeScript生成候选人的ZIP集成测试。下面是剪辑的显示名称和有效状态,以及笔记 ID 的含义检查。笔记编辑和整个Score的兼容性验证是不同的工作。

<a id="2026-11-29--rust-sdkのscore概要に拍子とsectionを追加"></a>
## 2026-11-29 — 将 Time Signature 和 Section 添加到 Rust SDK 的 Score 概述中

符合 C++ 参考概述的相应点,获得 time signature 列、拍集、Section、任何曲长和 bar 原点。time signature 的时间、分数、拍集组总和Section ID 区域进行检查。在 Windows Rust 1.85.1 中,已有15个单一和1个TypeScript生成候选人的ZIP集成测试。接下来是阅读个别笔记和Sound Slot参考。

<a id="2026-11-29--rust-sdkの参照用score概要"></a>
## 2026-11-29 — Rust SDK 的参考Score概述

查看 Studio 协作的 C++ 参考概述,并从 5.4 和 6.0 候选人的单个分数和验证的 OSTFP 获取标题、PPQ、速度列、轨道、剪辑区和笔记数量。在候选人ZIP路线上,Manifest和Score的版本也相匹配。在 Windows Rust 1.85.1 中,已有15个单一和1个TypeScript生成候选人的ZIP集成测试。time signature、Section、Note 内容和参考整合性测试是下一个工作。

<a id="2026-11-29--rust-sdkのprepared-session演奏位置api"></a>
## 2026-11-29 — Rust SDK 的 Prepared Session 播放位置 API

Python SDK 的 Prepared Session 验证结果,并将验证的 Visit 返回播放顺序 `candidate_prepared_route` 添加了。返回每个Visit的起始源,累积播放,长度和Snapshot的标准Visit的序列位置。在 Windows Rust 1.85.1 中,有 14 个单件和 1 个不同源序和播放序的 TypeScript 生成候选人 ZIP 集成测试。接下来,我们将审查Rust的Score阅读和意义验证的响应表,并根据Studio使用优先级的范围扩展。

<a id="2026-11-29--rust-sdkのprepared-session有限演奏プラン検証"></a>
## 2026-11-29 — Rust SDK 的 Prepared Session Limited 播放计划验证

Python SDK 使用 `_ordered_finite_visits` 和 `_visit_source_ranges` 参见,并与Visit ID连续的ordinal、明确区域或Section参见、Visit内区域重复、累积播放技巧的顶限。如果需要,则单次索引。在 Windows Rust 1.85.1 中,有 14 个单一和 1 个 TypeScript SDK 生成候选人 ZIP 集成。Section 路径和上限超越单独确认。播放位置的公开API和整个Score的含义验证仍然存在。

<a id="2026-11-29--rust-sdkのprepared-session参加者とトラック割当"></a>
## 2026-11-29 — Rust SDK 的 Prepared Session 參與者與 track 分配

Prepared Session 候选人名单与 5.4 继承Score 的 track ID 相匹配。如果有參與者表,請檢查會議授權者的存在、參與者 ID 的一致性、規則的類型、參與者內分配重複和未定義的 track。在 Windows Rust 1.85.1 中,有 14 个单一的 ZIP 和 1 个 TypeScript SDK 生成的集成测试。整合考试包括实际的 track 比例。下面是有限播放计划的Visit顺序、区域参考、播放技巧的验证。

<a id="2026-11-29--typescript生成候補zipとrust-sdkの相互運用"></a>
## 2026-11-29 — TypeScript 生成候选人 ZIP 和 Rust SDK 的相互操作

通过 TypeScript SDK 的创建、附加和转移 API,我们创建了配备分布式会议和Generation Reproducibility 包装证据的候选 ZIP。TypeScript 候选人在 Reader 中进行测试,并在 Rust 中确认了原始 ZIP 的完整保留,有 3 个角色的存在,得分、Visit 参考和证据的对象Manifest。Windows Rust 1.85.1 共通过了 13 个单一和 1 个相互操作测试。在Rust的参与者分配和游戏路径的含义验证仍然存在。

<a id="2026-11-29--rust-sdkのpackage-evidence数値照合"></a>
## 2026-11-29 — Rust SDK 的包装证据

候选人将Manifest和Package Evidence的主体进行结构比较,数值将以10进度为准,而不转向双向浮动小点。非零值,其指数在正常化后超过64位字符的范围,仅适用于相同的数字图标。Windows Rust 1.85.1 已共通 13 个单元和 1 个共享集成。在ZIP集成测试中,Manifest的整体资产长和证据方面的小数标记相匹配,旧主题如往常拒绝。接下来是与现有SDK生成的预备会议和包装证据候选人ZIP的相互操作考试。

<a id="2026-11-29--rust-sdkの候補package-evidence対象照合"></a>
## 2026-11-29 — Rust SDK 候选人 包装证据

候选人和Python `_package_evidence.py` 根据,除了两份证据的描述,Manifest,Generation和Reproducibility的 `subject` 和合并。证据的ID、类型、版本和 Reproducibility `assertion` 也要检查。JSON 对象的关键顺序被忽视,但数字的标记在当前阶段需要一致性。Windows Rust 1.85.1 通过了 12 个单一和 2 个共享集成,证据文件本身的黑客有效但拒绝了旧对象。接下来是数字合并差异解除和SDK产生的证据、准备会议的候选ZIP考试。

<a id="2026-11-29--rust-sdkのprepared-distributed-session参照検査"></a>
## 2026-11-29 — Rust SDK 的 Prepared Distributed Session 参考测试

`spec/6.0/native-session-snapshot.draft-1.schema.json` 请参见候选人系列和Python候选人阅读器,并检查预备分布式会议 0.1.0 的Score 完整字符识别、文档 ID 和重新审视 ID、有限的游戏计划和Visit 一致参考。Windows Rust 1.85.1 有 12 個單位和 2 個統合。Snapshot考试是单一的,候选人ZIP的Snapshot照明、参与者表和播放路径的意义验证未进行。接下来是Package Evidence的活跃主体。

<a id="2026-11-29--rust-sdkの候補production-sessionピン検証"></a>
## 2026-11-29 — Rust SDK 候选人 生产会议 点击验证

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` 遵循完整的工作限制,候选人的Score接入API `productionSha256` 也要检查。不依赖文档顺序,拒绝参考点的缺陷或JSON等值也改变了工作文件。Windows Rust 1.85.1 已有 11 个单一和 2 个集成。到现有工作室 `portable-dsp.candidate.ostfp` 与Score和Production相结合。下面是预备分布式会议和包装证据的参考验证。

<a id="2026-11-29--rust-sdkの候補manifest文書idとscoreピン"></a>
## 2026-11-29 — Rust SDK的候选人Manifest文件ID和ScorePin

Python 候选人Reader 文件描述和 ScorePin 限制,候选人Manifest 文件 ID 格式和重复 `required` 检查它的类型。从本文的生产会议、表达和可携带DSP中,还添加了与Score版本、SHA-256、指定文件ID和重新视觉ID相匹配的API。Windows Rust 1.85.1 共有 10 次和 2 次共享测试。在Expression的测试中,确认资产束缚有效,但如果Scorepin不一致,则拒绝。接下来是添加到Production的Pin,与其他附件文件的Score相关的实际样本。

<a id="2026-11-29--rust-sdkの60候補manifest役割検査"></a>
## 2026-11-29 — Rust SDK 的 6.0 候选人Manifest 角色测试

`spec/6.0/DRAFT_SCHEMA_BUNDLE.md` 与Python候选人Reader相匹配,在阅读OSTFP 2.0.0的附件时,检查6个角色重复的活跃附件文件,每个角色序列和版本,资产附件的所有文件和类型。补充的 DSP 案例应随意处理。固定 5.4 路径如往常。Windows Rust 1.85.1 已有 10 个单一和 4 个集成。下面是候选人附属文件的本文与Score的联系,以及Manifest文件ID等的检查。本次检查不包含本文的意义合适性。

<a id="2026-11-29--rust-sdkのmanifest素材束縛一括照合"></a>
## 2026-11-29 — Rust SDK的Manifest Asset 连接

文件通道、资产类型、资产 ID 指数了束缚,并将其共享到现有个别清单和 5.4 Reproducibility 的依赖参考。新一括照合API将Manifest的明确束縛集成在同一文件、类别,并与本文的宣言相匹配。Windows Rust 1.85.1 已通过 9 个单一和 4 个集成(包括 6 个固定 5.4 分配例)。未受约束的声明和所有文件的含义验证,不适用。接下来,将6.0候选人包阅读时所需的Manifest意义测试与现有SDK相匹配。

<a id="2026-11-29--rust-sdkの共有依存と54-expression素材束縛の検証"></a>
## 2026-11-29 — Rust SDK 共享依赖与 5.4 Expression Asset 连接的验证

添加了共享幻想,使用固定 5.4 的Expression 1.0.0 和 Reproducibility 1.0.0 的资产声明。确认了SHA-256不一致,仅在依赖资产中获得了Expression的嵌入资产,两枝共享的依赖ID的重复排除和获取顺序。在 Windows Rust 1.85.1 中,共有 9 次和 2 次共享虚拟测试。试用包用于对有限资产参考的验证,并未对整个文件进行合适性验证。接下来是Manifest束縛一結照和参考指數的改善。

<a id="2026-11-29--rust-sdkのreproducibility依存素材の一括参照"></a>
## 2026-11-29 — Rust SDK 的 Reproducibility 依赖资产的概述

使用固定 5.4 Reproducibility 1.0.0 的资源依赖关系和OSTFP 1.4.0 的资产束缚,添加了收集起点和流动依赖资产的原始比特的API。取得顺序是以起点为首的宣言顺序深度优先。Windows Rust 1.85.1 通过了 9 个单一和 3 个共享幻想测试,拒绝了连接缺陷和循环。在目前的项目中,实际分配例的重执行和全文书的意义验证未进行。下面是 5.4 Expression 的 Asset 附属案例和依赖共享案例的验证。

<a id="2026-11-29--rust-sdkの固定54配布例での素材参照検証"></a>
## 2026-11-29 — Rust SDK 的固定 5.4 分布案例中的资产参考验证

固定 5.4 ZIP `examples/` 在其中包含的六个OSTFP原件中,确认了原始工作保留和Manifest的成员合并。`09-reproducibility.ostfp` 兩件,`10-generative-portable-project.ostfp` 在Generation、Production Session、Portable DSP中,有四个工作岗位与相应的成员相同。`03-musical-expression.ostfp` 无束缚的光照返回了空的结果。由于这种分配例没有Expression asset的束缚,所以5.4 Expression的束缚案例需要单独。Windows Rust 1.85.1 的 9 个单件和 1 个分布案例测试,将 Node 转换为 Deflate 后端。下面是依赖资产的概述。
