<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-005.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-005.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-005.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-005.md)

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

[全部记录](PROGRESS.md) · 401–500

<a id="2026-11-28--音声takeのsection束縛派生出自評価を保持"></a>
## 2026-11-28 — 音声Take的Section 束縛、衍生、起源、评估保持

生产会议 0.7.0 的音频Take Group的部分参见,并将候选人的parentTakeId、origin、评分保持在OSTFP 1.4 共用Score 保存中。使用现有的Section 衍生参考测试,将Section 和 Group 区交叉,并确保候选人的父母在同一组中存在,而衍生不循环。源量被视为存储的信息,评分测试为0至1。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。velocity 编辑后,Section、衍生、起源、评分等Production 被保留为Score Hash 以外的每个字符,并拒绝未解决的Section 父母Take 的自我循环和范围外评估。配件重建和Studio实品的转移未进行。

接下来的项目将Core 5.4.0的Performance Plan指定的Visit和播放方式与Note Splitter的现有输入限制相匹配。与 Performance Plan 的Score Note Splitter 兼容尚未完成。

<a id="2026-11-28--音声compのライブ選択と履歴をscore編集後も保持"></a>
## 2026-11-28 — 保持音频Comp的直播选项和历史,即使在Score编辑后

保持 Production Session 0.7.0 的直播政策和选择历史,并在OSTFP 1.4 共用Score 存储中。重新利用现有选择测试,以检查模式、现有可参考候选人、重量、重复和历史序列。过去删除的Comp ID将保持在历史记录中。存储不会进行抽选,也不会添加历史。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。在重量选项的例子中,在 velocity 编辑之前,相同的提取输入返回相同的选项结果,并保留了包括删除的Comp在内的历史和Production 的Score 黑客以外的字符。重复连续和不存在的直播候选人被拒绝。分配物重建和Studio实用产品的转移未进行。

作为下一个项目,我们确认了音声Take Group的Section安卡解决方案和候选人的父母ID检查的现有审计点。Section 限制和候选人的出发和评估信息可保持的范围进行检查。

<a id="2026-11-28--ostfpの有限visit別音声comp選択をscore編集後も保持"></a>
## 2026-11-28 — OSTFP 的有限Visit 单声Comp 选项保持在评分编辑后

处理 Production Session 0.7.0 的存储的visitSelections 以OSTFP 1.4 的分数编辑,可保持性能计划。重新利用现有有限Visit诊断,以检查计划、Visit、Comp的解决、重复和与组之间的范围交叉。保持音频Take Group的存储招聘状态和Visit不同指定,不再生资产或选项。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。在相同的分数区域播放的三个Visit中,明确的无声、组存储的招聘和明确的Comp指定在速度编辑和重新加载后也被区分,而雷达资产则以相同的比特解决。不存在的Visit的参考在保存时被拒绝。目前的 Notes Splitter 的核心存储范围不包含 Performance Plan。配件和Studio的实际产品未进行交货。

作为下一个项目,确认了现有SDK代码,以检查现场选择模式和历史序列。定义您在Score编辑时可以保持直播选项和历史参考的范围。

<a id="2026-11-28--ostfpのレンダー済み音声compをscore編集後も保持"></a>
## 2026-11-28 — 保持 OSTFP 的排序音频Comp 即使在Score编辑后

生产会议 0.7.0 的 Rendered 方式Comp 已添加到OSTFP 1.4 的共用Score 存储路径中。将输出参考、配置和框架范围、与候选资产的分离、局部连接、招聘和穆特状态与现有测试相匹配。保持レンダー和候选人的资产,输出设置,招聘状态,转移记录,并更新Score和Production哈什参考。保存时不会再生音量。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。笔记分割后重新阅读的重复测试结果和候选人和租户两者的WAV字符一致,并确认在保存时拒绝重复使用候选资产。音效史、音效平等性、分配物重建、Studio实品的旅行未被验证。

接下来,我们确认音频Take Group的Visit选项、直播选项和选项历史已保存并将其定义为Comp和其他状态。使用现有Visit诊断,确定在Score编辑后也可以保持Visit ID和个别招聘的范围。

<a id="2026-11-28--レンダー済みcompの候補素材再利用を診断"></a>
## 2026-11-28 — 已排序的Comp候选人资产重新使用诊断

按 5.4.0 的音频 Comp 实体化规则，当 Production Session 0.7.0 的 rendered 方式 Comp 直接重用同组候选素材声明作为输出时，两个 SDK 的验证器都会报告 rendered-output-reuses-source-asset。诊断指向该输出引用。已更新规范、API 和示例。

已通过了 58 个 TypeScript 构建和 47 个 Python。同一资产 ID 的例子中出现了诊断,并确认,如果与候选人和输出单独绑定局部WAV,则没有出现这种诊断。音频再生、分配物重建、Studio实品的转换未完成。

接下来的项目将确定,在存储时只更新旧Score的候选人资产、Comp的选择、转移记录、排序资产的范围。使用现有资产的束缚和结构检查。资产的分离没有证明雷达的历史或音效等值。随机编辑的Score编辑存储仍未得到支持。

<a id="2026-11-28--線形クロスフェード付き音声compの検証と保存"></a>
## 2026-11-28 — 线性交叉式音频计算的验证和保存

在 Production Session 0.7.0 的 Regions 方法Comp 中,转移出力从费德的方向回应到周边的候选人。如果在宣布的延伸范围内,候选人同意,则将与框架应对、基因、转移用费德和剩余的前费德相匹配。配分竞争的输出未解决,如果前费德同一侧的转移重复,则诊断不能确认重复。

作为下一个项目,没有输出范围的过度,并将全输出框架和基因费德准确相匹配的线形转移添加到OSTFP 1.4的共同Score存储路径。线形转移记录和音频资产保持原文的字符。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。只有在十字路口的一侧转换3dB,则会报告差异,并拒绝保存。在准确的例子中,在笔记分割和重新阅读后,Tick 920的播放测试结果与WAV的比特相匹配。接下来,我们将单独考虑实体化雷达输出和未来处理。雷达,分配物重建和Studio的实际产品转移未进行。

<a id="2026-11-28--クロスフェード外の音声comp出力を個別に照合"></a>
## 2026-11-28 — 跨界外的音频Comp输出单独调整

在转移的Production Session 0.7.0的regions方式Comp中,在一个源选项中,转移窗口和不交叉的输出方面,两个SDK都将资产框、基因和费德合并。输出和窗口被视为半开放间隔。更新了标准草案、API和响应范围。

已通过了 58 个 TypeScript 构建和 47 个 Python。转移后第三区的输出仅转换为 -3 dB,报告了crop-gain-differs,并确认在同等基因中没有报告。

在下一项工作中,应对转移窗的重力输出邻近的边缘候选人,检查资产框架和转移用费德。通过转移窗口的输出框架兼容,转移的Comp存储,分配物重建,Studio实际产品的旅行未进行。

<a id="2026-11-28--音声compの線形遷移を含む出力範囲を検証"></a>
## 2026-11-28 — 检查音频Comp的线形转移等输出范围

在 Production Session 0.7.0 的 Regions 方式Comp 的 Validator 除了现有的 CrossFed 窗口、重复和 feed 测试之外,还可以通过两 SDK 确保输出区域之间的和集合不够覆盖源选项。重复只能计算一次。报告缺陷或源范围之外的输出作为过渡输出覆盖。更新了标准草案和API和响应范围。

已通过了 58 个 TypeScript 构建和 47 个 Python。40 Tick 被宣告的交叉费德的例子,确认没有新的诊断到完整的输出范围,并报告了交叉费德之前的 1 Tick 缺陷。

作为下一项工作,确认现有切断测试在转移和Comp中未解决每个候选人的框架响应的点。在进去保存之前,在转移窗口中扩展的每一个输出都应对前候选人,并将资产框架和基因、转移用费德合并。搬迁的Comp保存、分配物重建、Studio实产品之旅,这一次还没有进行。

<a id="2026-11-28--ostfpの複数区間compの出力と無音を保持"></a>
## 2026-11-28 — 保持 OSTFP 的多区间Comp的输出和无声

对于 Production Session 0.7.0 的无转移区域方式Comp,可以通过OSTFP 1.4 的共同Score存储处理多个源和无音区。将输出按点顺序调整,要求无需过度覆盖源区。现有框架兼容、基因、费德、选择和穆特的测试仍在适用。更新了草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。在笔记分割之前保存的Comp的播放测试结果一致,确认Tick 920的无声区开始时音频区域空白,并拒绝仅覆盖源区直到中途的输出。分布物重建和Studio实产品之旅,这一次还没有进行。

作为下一项工作,现有线形转移测试确认出力重复区与两侧费德相匹配。如果允许转移,则必须将被宣布的重复集成到过度判断中,并保持每个输出的框架响应验证。雷达的出力仍在另一项工作中。

<a id="2026-11-28--ostfpの単一区間compの出力と選択を保持"></a>
## 2026-11-28 — 保持 OSTFP 的单区间 Comp 的输出和选择

Production Session 0.7.0 的存储音频Comp 被添加到OSTFP 1.4 的共用分数存储中,无需单区、区域方式或转移。Comp 区和输出覆盖整个组,当选候选人时,独立输出将为 1 个,无声区为 0 个。使用现有切割测试,要求候选人和输出框架,基因,费德相匹配,选择和模块合并。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。在笔记分配之前,选择的Comp输出和候选人的重复测试结果一致,不同输出的基因拒绝保存。音频雷达,分配物重建,Studio实产品之旅这一次没有进行。

作为下一个项目,我们确认了现有的Comp检查。切断测试将评估每个输出框的响应。要应对多区,此外,各源区均以出力群覆盖不够,无声区之间没有出力放置。多区、移迁、列出输出在此保存路线范围之外。

<a id="2026-11-28--ostfpの未採用音声take候補をscore編集後も保持"></a>
## 2026-11-28 — OSTFP 未採用的聲音Take 候選人留在評分編輯後

在 Production Session 0.7.0 中,Comp 列表空白,activeCompId 将 0 音频 Take Group 添加到 OSTFP 1.4 的共用 Score 存储路径中。重新利用现有选项和区域审计,检查所有频道、穆特、半开范围、候选人与群体之间的重复、候选人ID。包含部分限制、访问直播选项、选项历史、衍生或评分的候选人不包括在此范围内。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。笔记分割后重新阅读后,录音区域仍然是候选人,并确认播放测试结果与编辑前相匹配。從團體 1 Tick 發現的候選人拒絕診斷指向候選人引用。分布物重建和Studio实产品之旅,这一次还没有进行。

作为下一项工作,确认了现有SDK实体化的Comp输出与候选区分开解决,并检查了框切断和输出重复点。存储时的Comp维护将扩展到有效的输出参考、切割和选择测试后。Comp 输出存储和保留兰德的适用性不符合。

<a id="2026-11-28--ostfpの単独音声領域をscore編集後も保持"></a>
## 2026-11-28 — 保持 OSTFP 的单个音频区域,即使在编辑Score之后

在 Production Session 0.7.0 的Track 或 Audio Track 的单个音频区域被添加到OSTFP 1.4 的共同Score 编辑路径中。对本地资产的连接、半开点区、源框范围、费德、播放模式和匹配政策进行检查。保持音频区域和资产的比特,并更新Score Production的黑客参考。更新了草案、手册、API和使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。兩個SDK的筆記分割前後,Tick 799、800、920、1040獲得相同的重複測試結果。要求一个框架的资产两个框架的区域被拒绝。音频雷达,分配物重建,Studio实产品之旅这一次没有进行。

在下一项工作中,确认了SDK将管理的音频区域分为candidate·selected-comp·inactive-comp,并检查了Comp的框架切断和测试。Take/Comp 存储的进展,决定保存的选项和整个候选人的参考统一性可以保持的范围。保留兰德的可用性分别评估。

<a id="2026-11-28--ostfpの未使用音声素材をscore編集後も保持"></a>
## 2026-11-28 — 保持 OSTFP 未使用的音频资产在评分编辑后

Production Session 0.7.0 未使用的 audioSource 已添加到 OSTFP 1.4 共用Score 存储路径中,无设备或音频区域等。检查固定方案的样品声明,并通过现有资产合并解决明确的本地Manifest束缚。处理声明和存储工作,不会进行音频编码。更新了草案、API、手册和资产的例子。

已通过了 58 个 TypeScript 构建和 47 个 Python。通过一个框的单一WAV输入,Note 分割的分数与单个编辑相匹配,并在重新录制后能够解决相同的音频字节,并拒绝表格0的声明。分布物重建和Studio实产品之旅,这一次还没有进行。

作为下一个项目,我确认了固定方案的audioRegions和SDK的inspectPlayback。通常区域将参见整个Score的Tick坐标和资产的框架范围。在扩展存储范围时,请确保在编辑之前选择相同的区域和播放时间,并继续单独评估 Take/Comp 控制下的区域和存储列表。与音频区域的存储不适用。

<a id="2026-11-28--ostfpのproduction添付資料をscore編集後も保持"></a>
## 2026-11-28 — OSTFP 的 Production 附件在评分编辑后保持

生產會議 0.7.0 `purpose: "other"` 已允许在不依赖于播放的OSTFP 1.4 的共同Score编辑路径中。确认生产宣言字段,并在Manifest 1.4的相同文件中 `productionAsset` 通过现有资产测试解决了相关问题。不同用途和不明确束缚的资产在事先照会区分。更新 Score Production 的黑客参考,并保持资产的声明、约束和工作。更新了草案、API、手册和资产限制例。

已通过了 58 个 TypeScript 构建和 47 个 Python。与附件相同的ZIP配置,除了分割笔记,添加Scale,重读速度保存,并被确认拒绝。分布物重建和Studio实产品之旅,这一次还没有进行。

下一篇: 固定Production 0.7.0 计划 `audioSource` 确认后退号需要样品率、框架数量、频道数量和媒体类型。接下来,仅限于未使用的音频资产,以确定声明和本地绑定的检查范围。音频区域和保留列表的适用性分别进行评估。

<a id="2026-11-28--ostfpのミキサーオートメーション付きscore保存"></a>
## 2026-11-28 — OSTFP的混合器自动化Score保存

Production Session 0.7.0 的频道发送自动化可用于OSTFP 1.4 的共同分数写作。兩個SDK 都會檢查列因、對象、點的許可領域和现有評估器的参考解決、價值範圍及順序。设备等的目标是外向的。作为下一个项目,同一生产的自由描述和明确的空虚设备列表也被添加到保留对象。不需要新的滑板或转型。

已通过了 58 个 TypeScript 构建和 47 个 Python。在常见样本中,重复下载后的Tick 480值相匹配,确认Gene-6dBSand无效,拒绝指定不存在的Sand,并保持Production的ScoreHash之外。配件重建和Studio实品之旅,这一次还没有进行。

下面是关于Production的资产声明。固定方案的 purpose 区分 pluginState、renderedAudio、audioSource 等。保留列表的适用性不被用于继承路径,并考虑重新绑定的第一个候选人将从再生不参考的本地其他资产。应对之前需要Manifest 连接和资产同等性。

<a id="2026-11-28--ostfpのscore編集でbusとセンドを保持"></a>
## 2026-11-28 — 在 OSTFP 的Score 编辑中保持 Bus 和 Sand

符合 Production Session 0.7.0 的现有方案和固定 5.4.0 文件的输出和交付规则。扩展 OSTFP 1.4 的共通Score编辑路径,并将Score Track 参考、Send 形状、输出和Send 参考解决方案和非循环性与无设备的Track Bus 硕士相匹配。使用共用重新绑在笔记分割、添加尺寸和速度保存中。Production 保留除了 Score 黑客以外的字母,而 Manifest 则更新了 Score 和 Production 黑客。参考缺陷和循环在预览中报告为 production-routing-invalid。

已通过了 58 个 TypeScript 构建和 47 个 Python。从 Track 到 Bus 的预先传输的例子,检查了重新加载和工作保留,并拒绝了巴士的自我循环和不存在的输出点。目前,分销和Studio产品的实际转换尚未进行。

接下来的工程检查了Production 0.7.0的自动化和SDK的评估器。Channel/send 可以适用于可保存的 ID,但 Device、deviceControl 和 AudioRegion 则不属于此存储范围。如果同一发送 ID 存在多个频道,则评估器将对象分开。在扩展存储范围时,检查列车的形状和单一的所有者,并将其评分与重新阅读的候选人进行比较,保持Score Tick。与自动化存储不适用。

<a id="2026-11-28--note-splitterの確率とベロシティ偏差"></a>
## 2026-11-28 — Note Splitter 的概率和速度偏差

Core 5.4.0 的 Note 分配中,SDK 将以 0、1 和 relativity 偏差为显而易见。忽视是保持的。中间的可能性,元 velocity 没有偏差,任何发音的端点将被拒绝的建议。OSTFP 1.4 也使用相同的分数写作。更新了草案、API、手册和回归的例子。

作为下一个项目,我们检查了固定 5.4.0 的 Portable DSP §13 和固定案例05。保留列表的源区不只是相同,但表明编辑后发音,因此根据现有Companion拒绝的理由,并在两SDK中确认了固定案例03至05的拒绝。接下来,从参考的Production中,确定不依赖于兰德等的存储范围。

已通过了 58 个 TypeScript 构建和 47 个 Python。配件重建和Studio实品之旅,这一次还没有进行。

<a id="2026-11-28--production-session付きostfpのnote-splitter保存"></a>
## 2026-11-28 — 保存 OSTFP 的 Notes Splitter 與 Production Session

Core 5.4.0 的直接笔记分配可适用于 OSTFP 1.4 与生产会议 0.7.0 仅跟踪主导路由。在 SDK 中,共享现有的Companion 测试和重新连接,更新 Production 的 Score 参考和 Manifest 的 Score 生产 SHA-256。分区点将旧笔记的明确发布速度转移到其上方,并保持忽略。更新了草案、API文件、开发者手册和响应范围。

已通过了 13 个 TypeScript 构建和 11 个 Python 目标。重新阅读、维持资产比特、在Production中除黑客以外的内容是相同的、Studio主机扩展的Production拒绝、发布速度0的继承。在本项目中,分销物品验证和Studio实际产品之旅没有进行。接下来,我们将确定Note的概率和速度偏差的含义,并以不同的项目处理参考的Production。

<a id="2026-11-28--ostfp-14のnote-splitter保存"></a>
## 2026-11-28 — OSTFP 1.4 的 Notes Splitter 存储

兩個 SDK 都添加了公開 API 適用單核心的 Notes 分配在 OSTFP 1.4 沒有伴侶。将原来的 ZIP ID 连接起来,更新 Manifest 的 Score Hash 以保持本地资产。已通过了 13 个 TypeScript 构建和 11 个 Python 目标。分割后的分数与单一核心的存储结果相匹配,并确认拒绝输入旧的ZIP识别器和伴侣文件。

在离线分布测试中,我们单独安装了npm分布器和Python轮子。兩個SDK互相分割的OSTFP重新下載,Score的完整比特一致。接下来,我们将考虑在路由专门的生产的情况下重新绑定和Note属性继承规则。与工作室制作工具的实际产品旅行未被验证。

<a id="2026-11-28--単体coreのnote-splitter保存候補"></a>
## 2026-11-28 — 单核心的Note Splitter保存候选人

添加了在 TypeScript 和 Python 中生成单一 Core 5.4.0 存储候选人的 API。与前Score SHA-256的长度相匹配,并要求从Score中选择指定的Clip的笔记范围。在初始发音中设置旧ID,在额外发音中测试的新ID。对象是无依赖的基本直接笔记,如果涉及到对象笔记的偏差或Score的lyrics、harmony、Take Group、扩展等,则将被视为不应对的。

已通过了 13 个 TypeScript 构建和 11 个 Python 目标。保持旧笔记的匹配,确保选项笔记的替代点外的字符一致,并拒绝与速度偏差的笔记。接下来,将此限制范围连接到无伴侣的OSTFP 1.4,并检查资产存储和分配SDK之间的路径。与Studio的实际产品旅行未被验证。

<a id="2026-11-28--note-splitterの改訂照合とid割り当て"></a>
## 2026-11-28 — Note Splitter 的修正和 ID 分配

TypeScript 和 Python SDK 与提议选择时的修改相匹配,并添加了创建确认候选人 API 留下原始笔记 ID 的第一发音。附加发音将由主机预订的新ID分配到提议顺序。拒绝与现有、预订的ID相冲突或ID数量不一致。空的发音列表将被确定候选人排除。更新了规格和API参考。

已通过了 12 个 TypeScript 构建和 10 个 Python 目标。保留旧ID、旧修正、与现有、选择ID的冲突、ID不足确认。接下来,设定一个单片的安全存储范围,并实施存储路径,可以保持属性和参考。Score 的写作和与实际产品的旅行在此验证范围之外。

<a id="2026-11-28--note-splitterの発音提案契約"></a>
## 2026-11-28 — Note Splitter 的发音提议合同

工作室 `NoteSplitPlan.h` 和 `SectionToolEdits.cpp` 参见,并在OSTF Tools草案中描述了产生的发音和主持人保持的旧笔记区之间的联系。TypeScript 和 Python 添加了公开的 API,可测试高达 65,536 位 JSON 提议。检查顺序、重复、旧笔记范围、速度、选择ID,空语音列表没有变化。

已通过了 12 个 TypeScript 构建和 10 个 Python 目标。在常例中接受了发音之间的空白和终端一致,拒绝了外选ID、重复区、元区之间的超越、范围之外的速度。接下来,填写保存前修订条款、新笔记 ID 和现有参考的维护规则。发音的生成、Score写作和Studio产品的流程在此验证范围之外。

<a id="2026-11-28--非採用compの出力noteをostfpへ保存"></a>
## 2026-11-28 — 将非招聘Comp的输出笔记存储在OSTFP中

兩個 SDK 將顯示的 Comp 出力筆記編輯連接到 OSTFP 1.4 的 Companion 評論。将原来的 ZIP 标识符合并,更新从最终分数到符合 Manifest 的路由专门生产的参考。OSTF Tools 草案和 API 参考。

TypeScript 构建和所有 56 个,Python 已通过了 45 个。未采用Comp编辑的合成OSTFP重新打开,单元存储的预期与Score完全符合,生产的规定的黑客更新,旧的ZIP识别器拒绝确认。在 TypeScript 的初步测试中,修复了测试变量的名称重复,并重新运行了所有操作。下一篇 工作室的作品 `NoteSplitPlan.h` 和 `SectionToolEdits.cpp` 查找Note Splitter的界限。接下来,我们将继续交付选择的Snapshot和分配后发音的合同。实际的产品编辑路径未被验证。

<a id="2026-11-28--非採用compの出力noteをcoreへ保存"></a>
## 2026-11-28 — 将未采用的Comp输出笔记存储在Core中

兩個 SDK 都添加了一個單一的 Core 5.4.0 公開 API,只適用速度變化到主機所指定的Comp 出發筆記。将元Score的识别符合并,并在现有单一存储路径中检查选择和更改前的值。SDK API 参考和 OSTF Tools 草案添加了保留合同,而不改变招聘状态。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。在合成案例中,非采用的Comp的输出笔记值为60至74和更改值以外的文件字符一致。重新加载后确认值,并将招聘Comp的笔记作为非招聘Comp的编辑对象交付时拒绝。接下来将连接到OSTFP 1.4的Companion评论保存。与真实产品编辑之路未被验证。

<a id="2026-11-28--明示指定したcompの出力note所有者"></a>
## 2026-11-28 — 明确指定的Comp的输出笔记所有者

工作室 `SectionToolEdits.cpp` 然后从非招聘Comp的投影中创建候选人,编辑时也发送Comp ID。兩個SDK,指定Comp。 `outputClipIds` 在此中解决了选项笔记,并添加了Track、Clip、Note ID 和原来的 velocity 返回 API。源笔记不会重写,非招聘Comp也会以明确ID阅读。更新了草案和API参考。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。在合成案例中拒绝了源笔记的错误指定。Core 5.2.0 测试案例中,采用 `compA` 是的 `n4` 以 `outA`非招聘 `compB` 是的 `n6` 以 `outB` 兩個SDK相匹配,原價格均為95。下面是保存兼容的版本,编辑非招聘Comp,并确保招聘状态和源笔记保持。与真实产品编辑之路未被验证。

<a id="2026-11-28--compのソースnoteと出力noteの明示リンク"></a>
## 2026-11-28 — Comp 的源笔和输出笔的明确链接

兩個 SDK 被宣布為 Core 5.2.0/5.4.0 的選擇Comp `noteLinks` 添加了获取的公共API。通过现有顶限的 Take Group 测试,将链接的两端结合起来,保持链接的声明顺序。SDK 不会自动使用链接来选择写入点。更新了 OSTF Tools 草案和 API 参考。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。工作室 `03-midi-take-comp.ostf` 是的 `compA` 是的 `n1 → n4` 和 `n3 → n5`、`compB` 此后,两位SDK都将空列表返回。在合成例中不存在的输出笔记链接被拒绝。接下来是工作室。 `SectionToolEdits.cpp` 将非招聘Comp投影并创建编辑候选人的路径与实际写入点相匹配。实际产品的回报未被验证。

<a id="2026-11-28--studioのcore-52コンピング例を限定読み取り"></a>
## 2026-11-28 — 阅读 Studio Core 5.2 计算例限

Core 5.2.0 的 Comp 引用解决方案,重新利用现有 Take Group 测试。工作室 `tests/fixtures/ostf52/03-midi-take-comp.ostf` 但是,这两位SDK都明确表示了。 `compA` 是的 `[0,1920)`／`[1920,3840)` 和,`compB` 是的 `[0,3840)` 一致解决了。后者在保存时采用Comp与不同明确指标进行了验证。旧版本仅限于此阅读路径,保存的版则没有更改。

TypeScript 构建和所有 56 个,Python 已通过了 45 个。接下来,将Comp的输出Note和源Note的反应与Studio编辑准备相匹配。目前的 Studio 存储 `globalTools` 实际的产品编辑路径未被验证。

<a id="2026-11-28--coreのcomp選択と参照を検査して編集範囲を取得"></a>
## 2026-11-28 — 检查核心的Comp选择和参考,并获得编辑范围

TypeScript 和 Python 添加了 Core 5.4.0 的 Score 比特和由主持人指定的 Take Group 和 Comp ID 返回编辑属区的 API。如果您重新使用已存在的Take Group测试,并包含未解决的Take/Clip参考等,则拒绝创建编辑范围。该协议已在OSTF Tools 草案和 SDK API 参考文献中公布。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。在合成核心确认了正确的两个Comp源区和否定,如果指示不存在的Clip。工作室 `tests/fixtures/ostf52/03-midi-take-comp.ostf` 它是 Core 5.2.0 并且不适用于此 5.4.0 路径的验证。下面是与旧例相匹配的差异,现有Studio保存的Comp或 `globalTools` 检查进来的成果。

<a id="2026-11-28--core-compの採用区間を編集所有者へ変換"></a>
## 2026-11-28 — 将 Core Comp 招聘区转换为编辑所有者

工作室的Score Comp选择和Core `compRegions` 接下來,我們將主機選擇的Comp源區域轉換為Track、Clip、Take所有區域的API添加到兩個SDK。将常见的考试例子转换为Comp Region格式,连接到Section范围、候选人提取、编辑计划和Core/OSTFP重新录制的路径。无音区的请求被编辑先未解决。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。接下来,从真实的Studio保存的Core,选择Comp和Take·Clip的参考。这个区域是合成例子,在工作室的产品中 `globalTools` 包括现存案例的检查未进行。

<a id="2026-11-28--studio旧デモのproduction拡張読み取り"></a>
## 2026-11-28 — Studio 旧示威的 Production 扩展阅读

OSTFP 1.1.0/Core 5.1.0/Production 0.4.0 将专门的阅读路径添加到两个 SDK。ZIP、Score Production的黑客和版本、Production的Score参考,并查看结果 `legacy-production` 作为区分。整个旧形式的验证和写作都远离了这一范围。

工作室 `examples/demo-songs/first-light-vector.ostfp` 在此,两家SDK报告了相同的Production SHA-256和Studio主机扩展。例如 `globalTools` 没有,合成OSTFP 1.4的案例1与另一个结果记录。TypeScript 與 11 個對象、 9 個 Python 對象通過,Production 的黑客不一致也被拒絕。下一篇:现行形式 `globalTools` 检查 Studio 的存储例子和实际计算信息。

<a id="2026-11-28--studio保存例の版確認とホスト拡張の照合ツール"></a>
## 2026-11-28 — Studio 保存例的版本验证和主机扩展的接口工具

在工作文件夹中,我们研究了159个OSTFP在Manifest中阅读的文章。OSTFP 1.4.0 包含 Studio 主机扩展的例子,以及`globalTools` 没有发现无空例子。例如, `examples/demo-songs/first-light-vector.ostfp` 是的 `org.ostf.studio` 虽然包括版本 1.0 的扩展,但OSTFP 1.1.0/Core 5.1.0。

`tools/check_studio_host_extension.mjs` 添加了,并在TypeScript和Python中检查了相同的文件,以确保没有扩展,Production的完整字符识别器和工具的数量可以匹配。合成OSTFP 1.4.0 与 1 相匹配,上面的 Studio 例子与 SDK 相匹配。 `SDK.UNSUPPORTED_FORMAT` 已成为。接下来,从现有Studio获取对象格式的存储例子,检查主机扩展和编辑。实际产品的回报未被验证。

<a id="2026-11-28--ai開発ツール向けのdawostf-tools共通ガイド"></a>
## 2026-11-28 — 人工智能开发工具的DAW、OSTF Tools 共同指南

在GitHub的两种语言中,阅读和SDK阅读`docs/AI_DEVELOPMENT_GUIDE.ja.md` 我试着跟着。DAW本体、兼容主机、工具插件的启动程序分开,并将可向Codex和Claude Code等提交的请求例和合规确认列出。SDK 和样品在现行记录中共同管理。在正式分配的阶段,将获得兼容版本、安装、阅读Core、OSTFP、VST3验证的屏幕添加。这次,我确认了文件的链接,没有进行SDK操作的重新验证和分发屏幕拍摄。

<a id="2026-11-28--studio-productionホスト拡張の読み取り"></a>
## 2026-11-28 — 阅读 Studio Production 主机扩展

上次的 `hostData` 它是工作室中的变量。存储在 OSTFP 的字段是 Production `hostExtensions` 但是,工作室是 `org.ostf.studio` 版的 `1.0` 為 `data.globalTools` 存储它。两张SDK都从名称空间和版本中获取了Payload,并添加了专门阅读的API,还返回了Production文档和ZIP的原始字母。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。合成式工作室格式 `globalTools` 阅读,确认了原文、ZIP的完整字母、不同版本未被检测和依赖未经确认的扩展等Scale保存拒绝。下面是Studio自己保存的例子和实际计算信息。插件状态的重新应用和实际产品存储之路未被验证。

<a id="2026-11-28--ルーティング専用productionを伴うscale追加保存"></a>
## 2026-11-28 — 路由专门的Production伴随Scale添加保存

在两种SDK中,通过速度保存验证的Companion测试和重新连接也适用于Scale保存。只有 Track Master 的路由专门的Production 0.7.0 更新了Score 和 Manifest 的Production 文档,并保留了其他Production 字节和资产。SDK API 参考和OSTF Tools 草案更新。

TypeScript 构建和所有 56 个,Python 已通过了 45 个。合成生产的比特和哈什相结合,在固定案例03至05中确认了对外的Companion拒绝。下一篇:工作室 `src/ui/OstfpPreview.cpp` 是的 `globalTools` 以生产的名称为空间。 `hostData[].data` 确保保存和恢复。接下来,我们将通过SDK检查这些数据的保存。实际的产品存储不被验证。

<a id="2026-11-28--採用takeの候補からostfp再読み込みまでの共通試験"></a>
## 2026-11-28 — 从招聘Take的候选人到OSTFP重新阅读的共同考试

`sdk/fixtures/tool-adopted-velocity-cases.json` 添加了模拟 Studio 的所有区域的测试例子。解決部分範圍,從Clip內Tick 320轉換到Score Tick 800,選擇採用Take,從預視的所有者直接向Clip寫入前回應後,在兩個SDK中檢查Core和OSTFP一連保存。此外,您还可以查看外部备份和包内资产的保留。

TypeScript 构建和所有 56 个,Python 已通过了 45 个。接下来,将 Studio 的实际计算信息与试用API 相匹配,并检查可通过 Scale 保存重新连接路由专门的 Production 的条件。这一次的常见例子是合成数据,Studio 产品和第三方DAW 的行程尚未验证。

<a id="2026-11-28--採用takeの提案をclip一括編集に変換"></a>
## 2026-11-28 — 采用Take的提议转换为单曲编辑

兩個SDK都添加了一個API,將所有者選擇的候選人和提案轉移到主持人指定的直接Clip寫入先。将相同的输入变更集成到一个剪辑编辑中,拒绝重复未候选的笔记、原值不一致、输入点不一致、相同的地址笔记。在试验中,在写入之前也需要相同的笔记 ID,现有的Core/OSTFP一组存储将真正的所有权和原值重新结合起来。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。不同Take的相同笔记 ID 被分成不同的Clip,如果一方忽略了地址,否认两者都转向相同地址笔记。接下来,使用接近Studio的招聘Take的例子,从候选解决方案到保存和重新录制进行连续的合适考试。与实际产品的旅行未被验证。

<a id="2026-11-28--採用takeの所有区間と編集候補noteの照合"></a>
## 2026-11-28 — 採用Take的所有區域與編輯候選人Note的連結

在两SDK中,采用区与跟踪、剪辑和采取组合相匹配的笔记列表相结合,并添加了返回初端编辑候选人的API。通过现有范围解决API获得笔记 ID、发音启动Tick、变更前值和计算值,并将所有者与区域保持在结果中。规格和API参考中包含的程序。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。如果相同的笔记 ID 在另一个Take 中,则确认原值不会被混淆,否认列表的缺陷或重复。接下来,检查候选人和可写的直接Clip的响应,并从Studio的招聘Take连接到单次保存候选人。实际的产品编辑路径未被验证。

<a id="2026-11-28--採用takeをまたぐ編集範囲の分割"></a>
## 2026-11-28 — 接收Take 转换编辑范围的分配

工作室 `src/ui/SectionToolEdits.cpp` 提供了切换采纳区间的实现参考。两个 SDK 已加入 API，根据宿主传入的 Track、Clip 和 Take 归属区间，将请求范围拆为半开区间。归属缺失或重叠时返回诊断。OSTF Tools 草案和 API 参考均有示例。

已通过了 11 个 TypeScript 构建和 9 个 Python 目标。不依赖于输入顺序的分裂,两端切割,交换Tick的笔记只进入下一个区域,确认缺陷和重复诊断。接下来,从 Studio 招聘Take 信息中创建此输入,并将每个区域的笔记列表连接到 API 的 Clip 所有者。实际产品的计算和存储路线未被验证。

<a id="2026-11-28--chordsectionのベロシティ編集範囲"></a>
## 2026-11-28 — Chord 部分的 velocity 编辑范围

固定核心 5.4.0 `$defs/chord`、`$defs/section` 和工作室 `src/ui/SectionToolEdits.cpp` 我看见了。兩個 SDK 從 Chord 部分 ID 解決了 Score Tick 範圍,並添加了一個公開 API 可以與任何編輯範圍交叉。OSTF Tools 草案和 SDK API 参考文献中签订了合同。

通过了 10 个 TypeScript 构建和 8 个 Python 目标。整個部分,Chord和主機範圍的交叉,無端端的Note抽出,無交叉,複製ID。在接下来的研究中,Studio 确认在招聘区交叉时将复合目标返回。接下来,这个范围应对明确的Take和Clip所有者。与实际产品的旅行未被验证。

<a id="2026-11-28--複数clipのostfpベロシティ保存"></a>
## 2026-11-28 — 多片的OSTFP velocity 保存

兩個 SDK 都加入了OSTFP 1.4 單一保存 API。通过现有Companion评论和旧ZIP插图,检查所有Clip的变更,然后将最终Score的识别符反映在Manifest。保持本地资产,重新审查保存候选人。OSTF Tools 草案和 API 参考文献的回应范围。

已通过了所有 54 个 TypeScript 构建和所有 43 个 Python。重新打开两个剪辑的变化,并与原始资产和预期的Score的完整比特相匹配。拒绝了前ZIP和第二张Clip的原值不一致。下一篇 工作室的作品 `src/ui/SectionToolEdits.cpp` 我确认了。Chord 是 Score 中的 ID 和 Start/duration,Section 符合所选择的 Section 的 Tick 范围。由于多个招聘Take区可能交叉,所以范围解决和招聘Take的选择将分开进行检查。与实际产品的旅行未被验证。

<a id="2026-11-28--複数clipのベロシティ編集候補"></a>
## 2026-11-28 — 多片的速度编辑候选人

TypeScript 和 Python 添加了 API,将选择时的 Core 完整字符识别器结合在一起,并将多个 Track/Clip 所有者的直接笔记集成到一个候选人。每个剪辑都通过现有明确选择和原值验证。相同的所有者重复或在路上失败,不返回候选人拒绝。更新了 OSTF Tools 草案和 API 参考。

已有 9 個 TypeScript 構造和 9 個對象, 7 個對象在 Python 上通過。编辑两张剪辑,在更改的评分中重新尝试,如果第二张剪辑的原值不同,则将相同的剪辑重复。在 Python 的初步运行中,发现了未定义的返回值类参考,并通过推迟评估修正了类型评论。接下来,连接到OSTFP的存储路径,并将其连接到Studio的Chord 部分区。在实产品中,Undo和多个Clip存储的流程未被验证。

<a id="2026-11-28--studio向けベロシティ編集範囲の解決"></a>
## 2026-11-28 — 為 Studio 的 velocity 編輯範圍解決

工作室 `src/ui/TrackTools.cpp` 在使用的发音开始Tick和Take选项相匹配,从主机解决的半开放的Score Tick区和明确选项中,添加了编辑候选人返回API到SDK。未设置的元值保持为null,计算的默认值以论点指定。更新了规格和API参考。

已通过了 8 个 TypeScript 构建和 6 个 Python 目标。初端接收、终端排除、空白明确选择、别Take的未知ID拒绝、原值null和计算值96的分离确认。Chord Section 区域解决本身是主持人的责任。接下来,我们将确认多个Clip的提议,并检查Studio侧的区域响应。实际的产品编辑未经验证。

<a id="2026-11-28--ostfp-14のscale追加保存"></a>
## 2026-11-28 — OSTFP 1.4 的 Scale 添加保存

兩個SDK都加入了Scale,並添加了一個公開API,更新了Manifest的Score SHA-256。利用现有重新包装和重新检查路径,保留了本地资产。包含 Companion 文件的输入将被拒绝,直到制定依赖的更新条款。外部资产和Manifest的甲数据扩展也适用现有Score编辑限制。

TypeScript 构建和所有 52 件,Python 已通过 41 件。确认了重新开放的分数和资产的完整字符,拒绝旧的ZIP识别器和拒绝输入与路由专门的Production。下一篇 工作室的作品 `src/ui/TrackTools.cpp` 研究,发音开始Tick,编辑的Take,项目和改造处理添加到开发计划。工作室计算的默认值96和保持原值未设置的共同API的结合。实际产品的回报未被验证。

<a id="2026-11-28--利用先優先のapi順序とcoreへのscale保存"></a>
## 2026-11-28 — 使用优先的API顺序和保存Scale到Core

工作室的委員會 `d6cb481` 研究了工作树。Scale 同步期和 Notes,Chord,Section,Take 分别 velocity 编辑的先行目标,并在 Notes 分割、全球音频扫描和OSTFP 内的全球工具状态被记录为正在实施的 API 候选人,M6 开发计划。使用前所实施的操作先进行。

TypeScript 和 Python 添加了单一 Core Scale 保存 API。前Score的SHA-256和长度确认,`harmony.scales` 把外部工作留在内存中。Python 将 JSON 数字的内部表达定义为完整数,并将添加的 Scale 字符串集成到两个 SDK。TypeScript 构建和所有 52 件,Python 已通过 41 件。接下来,OSTFP的Scale保存、Studio使用的 velocity 对象范围以及正在实施的工具状态进行调整。与 Studio 产品的旅行未经验证。

<a id="2026-11-28--scale追加提案の改訂競合検査"></a>
## 2026-11-28 — Scale 附加提案的修正、競爭檢查

TypeScript 和 Python 添加了公开的 API 来测试额外的候选人,使用主持人保持的修正和当前的 Scale 配置列表。拒绝与现有ID的冲突和区域重复,包括添加。既存的Scale之间的关系不会改变。OSTF Tools 草案和 SDK API 参考文献中,确认时修正的确认也被列入。

通过了 7 个 TypeScript 构建和 5 个 Python 对象。接收区域接受,拒绝了重复1tick,ID冲突,修正的不一致。接下来,我们将实施保存路径,以保持Core的原始字段,并在保存时进行修正警卫。Scale 对真实文件的应用和通过 VST3 的产品流程未被验证。

<a id="2026-11-28--scale-editorの和声範囲と追加提案"></a>
## 2026-11-28 — Scale Editor 的 Harmony 范围及附加建议

固定核心 5.4.0 `schema/ostf-5.4.0.schema.json` 是的 `$defs/scale` 和 `spelledPitchClass` 我看见了。可写的半开放的Tick区和其区之间的重复和谐背景由主持人交付的试用合同,OSTF Tools草案中列出。使用 TypeScript 和 Python 的公开 API,您可以检查仅包含标准Scale 必需品的附加序列的格式和范围。核心的继承方案没有改变。

通过了 7 个 TypeScript 构建和 5 个 Python 对象。接受符合区域终端的Scale,超越1tick的范围,主音间隔不包含0的序列,拒绝重复ID。接下来,将现有改进、现有Scale和参考的竞争与主持人相结合,并实施确定补充的路径。更换、删除、单个目标、通过VST3的Scale建议、实用产品编辑流程未实施或未验证。

<a id="2026-11-28--ベロシティ提案を取得するvst3試作abi"></a>
## 2026-11-28 — 接收速度提议的VST3试用ABI

OSTF Tools 草案改编 1 提议的 IID,选择的 Snapshot 的 JSON,主持人所拥有的输出泡沫规则添加。C++ SDK 的内容 `readVelocityProposal` 并匿名实施Windows VST3。最小主持人可以选择2个提议,另一个提议。 `kResultFalse` 我确认了。

在LLVM-MinGW重新构建匿名模块和主机。离线分布测试是结束代码0的,两SDK从原始VST3中获取的提议进行了测试,并将保存的OSTF和OSTFP重新加载,以满足Score的完整字符。真正的产品Velocity Shaper连接,DAW的Undo,Scale编辑器的提议合同和真正的产品之旅是剩余的工作。

<a id="2026-11-28--ベロシティ提案の試作json契約"></a>
## 2026-11-28 — velocity 提议的试用 JSON 合同

OSTF Tools 草案设定了最多 65,536 位的更改序列,其中包含 Not ID、变更前值、变更后值。添加了 TypeScript 和 Python 的公开编码器。重复的笔记 ID 和工具添加的修改信息被拒绝,主持人保留的选择和修改将与现有确认路径相匹配。SDK API 参考中使用的例子。

TypeScript 构建和所有 51 件,以及 Python 的 40 件都通过了。匿名 Windows VST3 的离线分布测试中,两SDK 都能够解码 JSON 提议并互相重新下载 OSTF 和 OSTFP。接下来,检查该数据合同的VST3编辑界面和相应的Studio建筑中的编辑流程。

<a id="2026-11-28--windows-vst3プローブのロード初期化診断"></a>
## 2026-11-28 — Windows VST3 流程的加载和初步诊断

`sdk/cpp/tests/tools_vst3_loader_win.cpp` 其充电、初步化和终止处理以明确的通话取代。传统上,在阿塞션无效时,这些处理可以被忽略。将负载和生命周期的失败与不响应的插件的结果区分为OSTF Tools草案和C++ SDK README。

与 LLVM-MinGW 和 JUCE 9.0.5 相结合的 VST3 标题 `NDEBUG` 我做了建筑。匿名模块成功了1个,通常1个,不存在的模块返回了Windows错误126和终点4。现有的Studio Scale Editor 和 Velocity Shaper 可以上传,但仍然在共享 IID 视图中 `tresult 1` 我把回来。接下来的真实产品验证需要公布共享IID的StudioBuild。编辑提案的VST3通过交付未经验证。

<a id="2026-11-28--配布sdk間のベロシティ編集往復"></a>
## 2026-11-28 — 共享SDK之间的速度编辑路径

`tools/check_installed_sdk_clis.mjs` 因此,安装的Python SDK也提供了相同的Score、OSTFP 1.4、试用建议,并保存了两种格式。通过 TypeScript 和 Python 互相打开对手的输出,确保Score 的完整字段符合预期的值。OSTFP存储时,在两SDK中使用了存储前照会的识别信息。

匿名指定Windows VST3流的离线分布验证是终端代码0。能力谈判和现有分配CLI测试也经过。测试范围被添加到OSTF Tools草案和C++ SDK README。接下来,我们将通过 Studio 制作的工具查看共享 IID 的答案。实际产品提出的提议、规模编辑、与第三方DAW的旅行未经验证。

<a id="2026-11-28--匿名vst3の操作交渉からホスト側保存まで"></a>
## 2026-11-28 — 从匿名VST3操作谈判到主持人保存

`tools/check_installed_sdk_clis.mjs` 在匿名Windows VST3的描述中进行能力谈判后,我们添加了一个测试,从TypeScript主机应用了共同的速度编辑建议。OSTF 单元和 OSTFP 1.4 保存,重新打开的 Score 都符合预期的完整工作。在 OSTFP 中,将存储前照会的识别信息传递给保存API。OSTF Tools 草案和 C++ SDK README 表示,主持人将提供试用提议。

已通过了匿名流程指定的离线分配验证。在SDK中进行了能力交谈和现有CLI验证,存储过程在TypeScript的安装环境中进行。实际产品工具通过VST3提交建议的路径、规模编辑和与Studio的旅行尚未验证。接下来,我们将在Studio Building上查看共用IID的发现。

<a id="2026-11-28--インストール済みsdkでのvst3能力交渉"></a>
## 2026-11-28 — 安装的SDK上的VST3能力谈判

`tools/check_installed_sdk_clis.mjs` 此外,Windows的匿名VST3流程还添加了分布测试,将返回的字符串转移到两个SDK。npm 分布器和轮子在离线重建,隔离安装,并在两个SDK修订1选项笔记的速度操作协议和,`edit-transaction` 否则不合格的确认。现有分布CLI测试也通过了。在 C++ SDK README 中重新启动。

研究方面的调查无法确认现有消息来源的共享IID。该项目是在OSTF里波迪特里进行的。接下来,准备在Studio方面发布共享IID的建筑,并检查操作谈判和编辑行程。

<a id="2026-11-28--vst3能力記述子のsdk検証"></a>
## 2026-11-28 — VST3能力描述器的SDK验证

TypeScript 和 Python 将被发现的能力描述器解码为 UTF-8 JSON,并添加了 65,536 位元的公开 API 来测试修复、操作、对象和必需功能类型。可在现有能力交谈中进行测试的数据传输。OSTF Tools 草案和 SDK API 参考文献中签订了合同。

通过了 6 个 TypeScript 构建和 4 个 Python 3.13.9 对象。Windows 的匿名 VST3 流程通过 TypeScript 验证了输出的字符串,并通过修改 1 选项笔记进行速度编辑。实际产品的常见IID实施、重建和编辑路线未确认。接下来,在Studio侧的响应建筑中检查相同的路径。

<a id="2026-11-28--vst3プラグイン側の記述子応答"></a>
## 2026-11-28 — VST3 插件侧的描述子答案

以 C++ SDK `writeToolDescription` 添加并从共享IID获得的界面返回能力描述器的程序,OSTF Tools草案和 `sdk/cpp/README.md` 我写的。所需尺寸的照明,在容量不足时无写,准确长度副本,论点和尺寸的拒绝在进程测试中确认。LLVM-MinGW 和 JUCE 9.0.5 同包头重建了匿名 VST3,Windows 主机识别了一个工具和一个常规组件。

接下来将与不同存储器的Studio VST3组件连接共用IID和描述子答案。本次考试是针对匿名模块,Studio产品的重建、操作谈判、编辑转换未进行。

<a id="2026-11-28--vst3発見診断の段階別表示"></a>
## 2026-11-28 — VST3 发现诊断的阶段

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` 在Windows的流程中,可以区分IID图像、图标大小和副本。IID 相遇时 `kNoInterface` 通常是不响应的,如果在描述子获取期间返回相同值,则是获取错误。此案已被OSTF Tools 提交。

LLVM-MinGW 和 JUCE 9.0.5 同包 VST3 标题,建立了 C++ 进程测试和 Windows 流程。进程考试和匿名实载考试通过了。既存的 Windows 版本的 Scale Editor 和 Velocity Shaper 既在描述子收获之前 `queryInterface` 是的 `tresult 1` 我把回来。在 Studio 的现有来源中,可以确认 Scale Editor 的 IID 为 ProjectScales 现有。接下来,我们将为Studio侧的VST3适配器提供通用IID的路径,并在兼容建筑中检查操作谈判和编辑进程。

<a id="2026-11-28--windows版studioツールのiid照会"></a>
## 2026-11-28 — Windows Studio 工具的 IID 图像

`sdk/cpp/tests/tools_vst3_loader_win.cpp` 修复了,并列出了VST3工厂的音频类,以便可以观看共同的IID。`--fixture` 然后继续要求一件测试工具和通常一件组件。该工作室侧的现有LLVM-MinGW和JUCE 9.0.5 同包 VST3 标题建造,测试模块通过。

當地的Windows版Scale Editor和Velocity Shaper都從工廠中生產了音訊級。共用IID的描述,以两者进行处理。 `tresult 1` 回来,无法作为工具检测。接下来,Studio 侧组件将列出公布草案的 IID 的路径,并在响应建筑中确认操作谈判和编辑进程。实际产品编辑未被验证。

<a id="2026-11-28--deflate圧縮した履歴スナップショット"></a>
## 2026-11-28 — Deflate 压缩的历史 Snapshot

`tools/check_native_draft_schemas.mjs` 它添加了OSTFP 2.0.0-draft.1的历史例子,其中仅在Python标准图书馆中压缩了Score。恢复了两个SDK压缩的ZIP的完整字符和标识符,并确认了整个ZIP,部署后总和成员数量的每个顶限,等值接受和1单位不足时拒绝。在生成方案、Ajv 2020 和 Python 3.13.9 指定的通用验证是终端代码 0。D6-103 将压缩时的计算方式列出。

在下一个项目的调查中,我们发现工作室侧面有Windows版Scale Editor和Velocity Shaper的VST3带。目前最小主持人必须固定为考试2级组成。列出真正的产品带的类别,以便可以查看共同的IID,然后检查发现和编辑路径。实际产品带的货运和编辑行程未进行。

<a id="2026-11-28--試作履歴スナップショットのzip上限"></a>
## 2026-11-28 — 试用史的Snapshot的ZIP上限

`tools/check_native_draft_schemas.mjs` 已增加针对 OSTFP 2.0.0-draft.1 原型历史快照的限额测试。固定外层限额后，将内层 ZIP 的实际总字节数、解压后总字节数和成员数分别设为上限，两个 SDK 均可恢复。将任一上限单独减一则会 `SDK.RESOURCE_LIMIT` 已成为。D6-103 和 SDK API 参考中列出边界条件。

在生成方案、Ajv 2020 和 Python 3.13.9 指定的通用验证是终端代码 0。此日历 ZIP 是 stored 的测试例子,随后适用于包括压缩成员在内的日历。实际产品DAW和Studio制作工具的流程未被验证。

<a id="2026-11-28--履歴スナップショット復元の拒否条件"></a>
## 2026-11-28 — 史史斯纳普肖特恢复拒绝条件

`tools/check_native_draft_schemas.mjs` 兩個SDK的共同檢查,單一核心,OSTFP 1.4.0 宣告歷史,試用版宣告實際上標準版本 ZIP 包含歷史,Snapshot 恢復 API `SDK.UNSUPPORTED_FORMAT` 我确认拒绝了。可备份的试用ZIP可以以完整的字符串恢复,并在外部包装开放阶段保留未对象的历史。更新了 D6-103 和 SDK API 参考。

在生成方案、Ajv 2020 和 Python 3.13.9 指定的通用验证是终端代码 0。接下来,将试用Snapshot恢复的ZIP上限与边界值相匹配。实际产品DAW和Studio制作工具的旅行验证未进行。

<a id="2026-11-28--d6-103履歴復元の形式版対応表"></a>
## 2026-11-28 — D6-103 历史恢复的格式和版本相应表

`spec/6.0/DECISIONS.md` 在固定OSTFP 1.4.0的转移元和OSTFP 2.0.0-draft.1的滑板恢复路径记录。`tools/check_native_draft_schemas.mjs` 同样的试用ZIP在两个SDK的SnapshotAPI中恢复了完整的Bit,并在转移原始API中添加了拒绝的案例。在生成方案、Ajv 2020 和 Python 3.13.9 指定的通用验证是终端代码 0。

接下来,直接检查Snapshot API的种类差异和版本差异拒绝案例。实际产品DAW和Studio制作工具的旅行未被验证。

<a id="2026-11-28--sdk配布物の保存前照会とd6-103履歴照合"></a>
## 2026-11-28 — SDK分配物存储前照和D6-103历史照

`tools/check_sdk_distribution.mjs` 在npm和wheel重建,并在隔离环境中安装。使用 Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3。兩個SDK的公開API,從同一OSTFP 1.4獲得相同的SHA-256長度和空白評論結果。Validator、PCM审计、提取、转移、Render审计、恢复和现有输出保护也通过了分布CLI。第一次是现有建筑依赖的阅读限制,然后是额外测试的Python上限论点顺序失败。将访问转换为已批准的运行,上限修正为关键字论点并重新运行。

`sdk/API_REFERENCE.md` 并在Studio合作规格中记录了保存前照会的使用例和主持人写入时的修正确认。D6-103 展示了外部历史识别器的检查,以及恢复时的内部 ZIP 的独立格式、版本和上限检查。接下来,我们将填写每个恢复路径的响应版本和适当测试的响应表。实际产品DAW和Studio制作工具的旅行验证未进行。

<a id="2026-11-28--ostfpベロシティ編集の保存前照会"></a>
## 2026-11-28 — OSTFP velocity 编辑的保存预览

`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` 和 `sdk/API_REFERENCE.md` 添加了OSTFP 1.4的保存预备表。TypeScript 中的 `inspectOstfpVelocityEditScope` 和Python。 `inspect_ostfp_velocity_edit_scope` 使用保存和共同的Companion判断,返回档案识别信息,Manifest整体重新确认旗帜,文件的理由。在保存时,重新检查对象选择和更改前的值。

TypeScript 构建和所有 50 件,Python 的所有 39 件都通过了。合并了专门的路由合成案例和固定 5.4.0 案例03 至05 的评论。`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` 添加了主持人使用程序。接下来,我们将继续从安装的分配物中进行公开API验证和D6-103的历史文件的审查。实际产品DAW和Studio制作工具的旅行验证未进行。

<a id="2026-11-28--ostfpベロシティ編集を阻む文書の診断"></a>
## 2026-11-28 — OSTFP velocity 阻止编辑文档的诊断

固定 5.4.0 的例子03、04、05 和 `docs/PACKAGE_AND_MIGRATION.md` 请参见Renderer替代规则。兩個SDK的保存API `SDK.UNSUPPORTED_FORMAT` 与此同时,确保确认所需的文件、角色和理由返回Manifest顺序。例03的Expression、例04的设备、Audio Region、DSP、例05的保留レンダー替代品和补充文件以共同的维克特合并。

TypeScript 5.9.3 构建和 5 个对象,Python 3.13.9 的 3 个对象通过。可靠的路由专用Production也可以像往常一样保存。分配物重建、现有兰德的重新发行、重新排放、实际产品VST3的验证未进行。

接下来,我们将考虑是否可以在保存前阅读专门的清单中获得诊断,以便在Studio中可以分开解释和确认操作。

<a id="2026-11-28--ostfpベロシティ編集でルーティング専用productionを再束縛"></a>
## 2026-11-28 — OSTFP velocity 编辑路由专用生产重新连接

确认了固定 5.4.0 的 Production 0.7.0 的评分参见。在SDK的OSTFP 1.4编辑路径中,只有Track和Master,没有设备交换或其他Companion的Production。改變後的Score SHA-256 反映在Production,並將改變的Production SHA-256 更新到Manifest。资产保留相同的工作。

在同一配置的合成例子中,Score pin 以外的 byte 和 asset 都被 SDK 确认。在固定例子03、04、05中,拒绝了与Expression、Portable DSP、Renderer替代的配置。例04、05 重新执行了考试的扩展上限,以固定例子为准。TypeScript 5.9.3 和所有 50 件,以及 Python 3.13.9 的所有 39 件都经过了。接下来,我们将为生产运行时的设备和现有日程表、Expression 和 DSP 提供更新的可用性和必要的证据。

<a id="2026-11-28--トップreadmeを英語日本語で提供"></a>
## 2026-11-28 — 以英语和日本语提供顶级阅读

默认表示的README 英文,日本版 `README.ja.md` 他们互相连接。将现有支持点和转向GitHub Issues的存档中的SVG按钮放在两页的头部。

<a id="2026-11-28--githubトップreadmeを規格開発の案内に更新"></a>
## 2026-11-28 — 更新 GitHub 顶级 README 在标准开发指南中

OSTF 6.0 正在制定,并在 README 中列出了 API 和 SDK 的平行开发。制定了现行标准草案、SDK資料、Studio連合資料的導線,以及OSTF Studio 同樣的Buy Me a Coffee 支援站和OSTF 記錄的公開Issues 的問答連結。

<a id="2026-11-28--companionのないostfp-14へ選択ベロシティを保存"></a>
## 2026-11-28 — 存储 选择 velocity 到 OSTFP 1.4 没有 Companion

使用既存的包编辑路径在两个SDK,并添加了一个API,以写速度变更的Clip Note 选择OSTFP 1.4 没有伴侣。将原始ZIP识别符、对象笔记的元值和输出Score SHA-256相匹配,保持资产的实际工作。输出 ZIP 重新阅读并返回。拒绝,如果原 ZIP 的 ID 是旧的,如果重新绑定条件有未确定的Companion。

从共同的Core例子组装包,编辑的Score的预期值,Manifest的Score pin,资产和旧原始的拒绝确认在SDK。固定案例03确认了Companion的拒绝。TypeScript 5.9.3 和所有 50 件,以及 Python 3.13.9 的所有 39 件都经过了。实际产品 VST3、OSTFP 6.0 试用、分配物的重建未进行。

下面是生产、表达和可携带DSP的哪个条件下播放的变化会影响依赖数据,或者按固定案例排序。D6-103的历史重新发布的证据处理仍在继续。

<a id="2026-11-28--単体coreベロシティ編集をpythonに実装"></a>
## 2026-11-28 — 将单一的 Core velocity 编辑应用于 Python

Python 还添加了一個公開 API,將選擇的 Clip Note 的原值、速度範圍和偏差結束點相結合,只會更新對象標誌。使用 TypeScript 和 Python 的共同输入和预期输出,确认 5.4.0 和 6.0 试用的完整字段、 5.4.0 文件存储和重新下载以及旧元值重新应用拒绝。保存未选择的 Notes 指数列表。在 Node 24.19.0 中,已有 4 个 TypeScript 和 Python 3.13.9 的 38 个字符串。

在 OSTFP 的保存中,在草案中记录了从Score 到活跃文档的依赖pin 重新调整的条件。接下来,请参见现有包装编辑处理,并从兼容的Companion配置检查确认和重新绑定。TakeGroup、实产品VST3、Studio实机和分配物的重建目前尚未进行。

<a id="2026-11-28--選択ベロシティを単体coreに保存して読み戻す"></a>
## 2026-11-28 — 选择 velocity 在单一Core中保存并重新阅读

使用不使用 Studio 独特的 meta 数据的 Core 例子,并在 TypeScript 中添加了直接写下 Clip Note 的 velocity 的过程。与目标Track、Clip、Note相匹配。指定的值取代土壤,未指定的值在标准字段插入时更新,并保留其他比特,包括未选择的笔记的指数标签。

TypeScript 5.9.3 和所有 49 件已通过。将固定 5.4.0 输出保存到临时文件中,并将其重新阅读并比较试用 Core 输出。拒绝了旧的重定向。Python 兼容、实产品 VST3、第三方 DAW 实机、TakeGroup 和OSTFP 的存储、分配物品的重建未进行。

接下来,我们将安排Python的路径来产生相同的Core编辑结果,以及OSTFP在Score变更时依赖pin的条件。D6-103的历史记录还剩下。

<a id="2026-11-28--windowsの最小ホストで試験用vst3を実ロード"></a>
## 2026-11-28 — 在Windows的最小主机上运行VST3测试

添加了不连接到工作室的C++测试模块和Windows充电器。与 Clang 23.1.6 和 JUCE 9.0.5 相结合的 Steinberg 标题单独静态链接,从充电器打开 Windows 模块 `GetPluginFactory` 我打电话。生产工厂的2个班级,从1个班级获得候选人声明,以满足共同IID,并排除通常的班级。直到安道尔的解放。

试验发现是ABI的确认,DAW的乐队搜索,播放巴士,通过VST3编辑·Undo,实际产品的操作,分配物的重建未进行。接下来,第三方Score的标准Core编辑确认和保存路径以独立输入进行验证。D6-103的历史重新发布的证据也剩下。

<a id="2026-11-28--ostf-toolsのvst3発見abiをcで試作"></a>
## 2026-11-28 — OSTF Tools 的 VST3 發現 ABI 在 C++ 中實驗

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` 试用IID,`FUnknown` 根据呼叫条款的发现界面,实现了顶限的主机侧阅读处理。UTF-8 能力宣言的顶限、布法所有权、尺寸照明和容量不足时处理。

与 Clang 23.1.6 和 JUCE 9.0.5 相匹配的 Steinberg 标题,没有连接到 Studio 本体,建造并执行了 C++17 测试。成功时复制,长度不一致,超過65536位,未符合的IID,参考释放已確認。第一次动态链接在运行时缺乏DLL,所以静态链接重新运行。VST3 模块的实载、实产品编辑确认、分配物重建未进行。

接下来是测试VST3模块和最小主机之间的发现,然后检查第三方创建Score的编辑和保存路径。D6-103的历史重新发布的证据也剩下。

<a id="2026-11-28--ostf-toolsの能力交渉を両sdkで照合"></a>
## 2026-11-28 — OSTF Tools 能力谈判与 SDK 相结合

在Python的公开入口中添加了能力谈判和试用IID。TypeScript 方面改變了相同操作 ID 一次返回,更新了草案與 Studio 合作規格。最大共用重视、对象范围、主机所需功能、重复操作ID和共用版本的缺陷,在共用的JSON的6个案例中被列入。TypeScript 5.9.3 正式构建和 3 个对象,Python 3.13.9 的 1 个对象已通过。原始VST3、Python编辑交易、分配品的重建尚未进行。

接下来是C++的发现ABI和第三方创建Score的编辑结果的保存路程。D6-103的历史重新发布的证据也剩下。

<a id="2026-11-28--studio向け連携仕様と対応状況を公開ブランチに収録"></a>
## 2026-11-28 — 工作室的协调规格和应对情况在公开布兰奇中记录

`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` 添加了。固定 5.4 和 6.0 试验的识别、SDK 版本、操作不同实施和验证范围、Studio 侧使用命令和记录实际结果的表格。可以从工作室集成政策中查看。SDK 实施和 Studio 侧的来源没有改变。

<a id="2026-11-28--ostf-toolsの選択ベロシティ編集を参照実装"></a>
## 2026-11-28 — 选择 OSTF Tools 的 velocity 编辑 参见执行

固定 5.4.0 `SDK_CONTRACT.md` 请参见Core的Velocity、VelocityDeviation,并在TypeScript中添加了处理1 Take的内存主机。主持人所属的选择、标准修正、元值、保持的偏差的终点,检查和保留,并在确认时重新调整。在一个Undo中,确定的Batch返回。

TypeScript 5.9.3 构建,并通过了 2 个能力选择和编辑对象测试。未选择的笔记,不同主机,竞争,无效的终点,取消或消耗的处理拒绝。原始VST3,Python,永久化,Scale编辑和实际产品的流程未被验证。

接下来,C++的发现ABI和Python的共同合同实施,以及使用第三方Score进行保存行程。D6-103的历史重新发布的证据也剩下。

<a id="2026-11-28--第三者dawとstudio製ツールの受け入れ条件"></a>
## 2026-11-28 — 第三方DAW和Studio制作工具的接受条款

由第三方DAW新创建的OSTF、OSTFP,通过Studio本部,将实用产品的Scale Editor和Velocity Shaper直接使用的测试添加到M6中。它不依赖于创作曲或Studio独特的代码数据。从代码确定的规模在Studio中重新阅读测试,速度确认和Undo,OSTFP的工具配置重新打开定义。真实的产品和未知的原生VST3测试未被验证。此更改是规格和接受条件,工作已确认到现有TypeScript摩克的能力选择。

<a id="2026-11-28--ostf-toolsの任意契約をm6へ追加"></a>
## 2026-11-28 — 加入 M6 的 OSTF Tools 任意合同

工作室侧面 `docs/OSTF_TOOLS.ja.md` 把它合成,`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` 在能力谈判,VST3共同的IID试验,选择编辑和播放处理,主机确认·Undo,生产会议的保存政策。使用固定 5.4.0 SDK 合同中的建议和确定的界限。TypeScript 引用实施中添加了试用 IID 和能力选择,并在 Studio 不依赖的 Mockhost 中验证了 IID 引用、版本、操作、对象、必需功能的选择、不符合类的例外。TypeScript 构建和对象测试已通过 1 个。

接下来将编辑交易连接到共同合同,并逐步安排VST3的C++ ABI标题,实用二进制最小主机测试和Python的响应范围。原始VST3的发现、确认、Undo未实施、未验证。D6-103的Generation・Reproducibility重新发布的证据安排将作为连续点留下来。

<a id="2026-11-28--履歴zipを明示的に開く際の形式版検査"></a>
## 2026-11-28 — 历史 ZIP 明确打开时的格式和版本测试

从例03的转移结果,标识符与实际工作相匹配的非ZIP,宣言版和内部版不同ZIP,并将其宣布为恢复外版的ZIP分别存储。兩個SDK都充電了外部包裝,並報告了在 5.4 投影中錯過的歷史 ID。原始恢复,每个人都有 `SDK.INVALID_PACKAGE_HEADER`、`SDK.INVALID_MANIFEST`、`SDK.UNSUPPORTED_FORMAT` 我把回来。

在 Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 中进行了共同测试。SDK本和分配物没有变化。接下来,从 D6-103 的剩余工作中,可以重新发行到活跃状态的退出到历史的Generation・Reproducibility的条件,以可用的固定例子为回应。

<a id="2026-11-28--履歴zipの独立した上限と原本復元投影を照合"></a>
## 2026-11-28 — 历史ZIP的独立上限与原始恢复和投影相匹配

固定 5.4.0 案例03 的转换结果仅改变了 Manifest 的标题,并将相同的OSTFP 交给了两个 SDK。恢复结果与固定案例03和全位一致。5.4 的投影保持了当前的标题,从输出Manifest删除历史和转移参考,并报告了对象的历史ID。保持外部上限,将历史ZIP的档案长、开发长、成员数量的每个上限单独降低,两SDK都恢复。 `SDK.RESOURCE_LIMIT` 我拒绝了。

在 Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 中进行了共同测试。SDK本和分配物没有变化。接下来,哈希和长度是正确的历史记录成员,比较需要验证输入器的格式和版本的操作。

<a id="2026-11-28--d6-103の継承所有履歴投影の対応付け"></a>
## 2026-11-28 — D6-103的继承、所有、历史和投影应对

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md`将原型 Manifest 差异清单以及迁移、投影和原件恢复的实测结果对应到 D6-103。共用检查增加三个用例：将独立 Core 保存到历史、将其 ID 误用为迁移源，以及历史名称与活动名称在大小写折叠后冲突。Ajv 8.17.1 接受三者的结构。Node 24.19.0 和 Python 3.13.9 上的两个 SDK 接受 Core 历史记录，而对后两项报告 `SDK.INVALID_MANIFEST` 我拒绝了。SDK本体和分配物没有变化。

接下来,在历史中的ZIP开启时的独立上限和不混淆原始恢复和现状投影的测试将通过共同输入进行验证。

<a id="2026-11-28--十進時間比較の対応版と正式採用条件"></a>
## 2026-11-28 — 十度时间比较的回应版和正式招聘条件

D6-104 和 SDK 参考记录了兼容版本、数字解释和现有 Generation Exchange 1.1 的兼容性。兩個 SDK 的公開試用API 已固定 5.4.0 `6.0.0-draft.1` 处理的分数,不同的格式或未确定的官方版本字符串 `6.0.0` 是的 `SDK.UNSUPPORTED_FORMAT` 我拒绝了。添加正式版识别器确定的时刻应对的测试例子。

在两SDK的共同检查中,确认接受了两种相应版本,并拒绝了不同的格式和不相应版本。TypeScript 构建和 45 件,Python 36 件,Ajv 8.17.1 等共用测试已通过。分配物的重建尚未进行。

接下来是D6-103的招聘判断,安排试验Manifest的历史和活跃文件的责任,5.4的投影条件,验证的证据。

<a id="2026-11-28--十進visit時間比較の公開試作api"></a>
## 2026-11-28 — 十进展Visit时间比较公开试用API

`compareDraftVisitDurationLimit` 和 `compare_draft_visit_duration_limit` 将其添加到包装的公开入口。指定 Score 和所选择的 Offer 的原件、每个文档的字体上限、有限Visit 范围。D6-104 和 SDK API 参考中提交了呼叫例子和诊断。现有固定Generation Exchange 1.1 的相关性和时间定义如往常一样。

在 Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、Ajv 8.17.1 中,有45个TypeScript 构件和36个Python 共通测试。同一十级边界输入确认了试验和现有合规的判断差异,并检查了公开输入的文档大小上限和上限领域缺陷。

在 setuptools 77.0.3 中,Python wheel 重新构建了固定TypeScript的npm分布,并在隔离环境中安装了离线。兩個分配物的公開十進API 0.96 秒,正如任何判斷一樣,既存的分配CLI測試也成功了。分配物的身份信息是本地的。 `artifacts/sdk-distribution-wB0YGq/verification.json` 是的。

接下来,关于D6-104的十级比较,安排了公开试验的应对范围和正式版本继承的兼容性条件。

<a id="2026-11-28--厳密なvisit分割のテンポ境界と件数上限"></a>
## 2026-11-28 — 严格的Visit分割速度 限界和物品最高限度

根据固定 5.4.0 区域交换时的速度 重新评估,在十进制时间比较的 Visit 路径中添加了 6 个共通输入。多节奏的实时 0.97 秒和上限直下,后半区之间的开始节奏缺乏,第一节奏指定与同时开始的部分范围,128区和129区之间的边界的两个SDK的判断一致。TypeScript 改进了在选项范围中首次应用的速度的两分钟探索。

TypeScript 构建和 45 个测试,包括 36 个 Python 和 AJV 的共同测试。连接到现有公开Offer通道和分配物的重建尚未进行。

接下来,在试用SDK中明确选择十级比较的合同,并实施可与现有固定1.1 API区分的呼叫路径。

<a id="2026-11-28--visitとテンポマップを十進時間比較に接続"></a>
## 2026-11-28 — Visit 和 tempo 地图连接到十级时间比较

在两个SDK的内部测试中,我一次进行了Score的JSON测试,以便重新使用原始数字图标的阅读。根据固定 5.4.0 的有限Visit 和 Generation 1.1 的半开放间隔规则,从单一Visit 中的Performance Tick 范围中选择源区,并根据速度界限分为每个速度界限,并将其转移到严格计算。

兩個SDK的共通入口,證明了Visit 整體 1.21 秒,直底上限,部分範圍 0.605 秒,Visit 邊界的入口拒絕。TypeScript 正式构建和 AJV 共通测试。不同语言的全部测试、分配物重建、公开提供API连接未进行。

接下来,在Visit中进行的速度变化、开始速度缺乏、分区后区域数量过度的单独检查。

<a id="2026-11-28--複数テンポ区間の厳密な時間積算"></a>
## 2026-11-28 — 多速 区域的严格时间计算

兩個SDK的D6-104試驗擴展到選擇的多速區間的時間計算。至128区,已约定的累积分子和分子与最终比较的交叉范围限制为2048位。在总输入中,确认了1.21秒的上限,直下上限,累积的数字上限超越,区数超越。TypeScript 正式构建和 AJV 共通测试。公开提供 API 的行为和分布没有发生变化,语言以外的所有测试都没有在该项目中进行。

接下来,我们将总结多个JSON测试,并考虑从一般的Visit和Tempo地图引导选区之间的处理连接。

<a id="2026-11-28--単一テンポ区間の厳密な時間比較"></a>
## 2026-11-28 — 单速 区域间的严格时间比较

作为 D6-104 的试验,我们在 TypeScript 和 Python 的 Generation Exchange 中添加了一个过程,将选择的单速区之间的实时与原始 JSON 数字进行比较。2048位以上的比较 `SDK.NUMBER_RANGE` 返回。现有公开的报价比较继续使用传统的数字解释。

基于固定Generation 1.1的6个输入,两SDK的试验结果与独立的十级合理数进行一致。两SDK对过度交叉的共同拒绝案例也经过。TypeScript 5.9.3 和 45 個構造, 36 個 Python 3.13.9 和 Ajv 8.17.1 共通的測試通過。分配物的重建尚未进行。

接下来,将这种方法扩展到多速区的积累中,检查积累积累的上限和诊断。

<a id="2026-11-28--元のjson数値を取得する十進比較基盤"></a>
## 2026-11-28 — 接收原来的JSON数字的十级比较基础

D6-104的十级比较,TypeScript的对比 `json.ts` 和Python。 `_json.py` 从原来的JSON添加了内部处理,将指定的数字转换为整体数字比例。通过现有 JSON 测试,检查尺寸的顶限。兩個SDK的共通入口進行了小數、指數表記、字符串、缺陷通過、過大規模的六個案例。与 TypeScript 的构建进行了共同测试。连接到公开的Offer API和分配物的重建尚未进行。

接下来,使用这个整数比例,实现单区间的试用时间上限比较,以及如果积算结果超过执行上限的诊断。

<a id="2026-11-28--offerの十進数比較と既存sdkの互換性を評価"></a>
## 2026-11-28 — 与现有SDK的兼容性进行比较。

公开的Offer照和独立的十级有理数进行比较,以基于固定 5.4.0 的Generation 1.1 的 6 个输入。Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 的共同测试已通过。上限 `0.96` 而且,在0.3 BPM 上,200秒的最高限度2例,在严格的十级演算中,最高限度正好,目前两SDK `incompatible` 已成为。其余四个案例一致。

D6-104 记录了保持现有 1.1 API 的行为的判断,以及在试验 6.0 方面引入严格比较的情况。SDK本和分配物没有变化。接下来,我们将继续进行原始JSON数字托克的处理,并进行数字执行的顶限和诊断的设计。

<a id="2026-11-28--分数bpmとoffer上限の数値境界を照合"></a>
## 2026-11-28 — 按分数BPM和Offer上限的数字界限

固定 5.4.0 `docs/COMPLETE_MANUAL.md` 时间编辑和Generation 1.1 `#/$defs/EngineOffer/properties/maxDurationSeconds` 我看见了。在187.5 BPM上与750 Tick的0.25秒接近的binary64上限,并在62.5 BPM上与960 Tick的24/25秒接近的2个binary64上限,在公开的Offer照中进行了比较。在 Node 24.19.0 和 Python 3.13.9 的 SDK 中,有 5 个案例相匹配,并通过了包括 AJV 8.17.1 的共同测试。

十级记录 `0.96` 在 D6-104 中记录了目前的SDK中比相同标记的数学秒数较小的最高限度。SDK本库和配件没有改变。接下来,将BPM和上限十级解释时的现有行为和兼容性与相同输入进行比较。

<a id="2026-11-28--テンポが欠けたvisit区間のoffer判定を統一"></a>
## 2026-11-28 — tempo 缺席的Visit区之间的Offer判断统一

固定 5.4.0 `docs/COMPLETE_MANUAL.md` 参见区域交换时的速度 重新评估。通常,当已知区域先超越上限时,在后续区域间的节奏缺点检查之前。 `incompatible` 我得到了返回。兩個 SDK 都會先結合所有區域之間的開始速度,如果包含未知區域,則不按連結順序。 `unconfirmed` 返回。没有形式和公共API的变化。

tempo 未知区域的前面和后面有 2 个,与第一 tempo 指定相同的 Tick 开始的部分范围,通过 SDK 的公开 API 确认。在Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、Ajv 8.17.1中,TypeScript Build 和 45 次测试,Python 36 次,共进行测试。分配物的重建尚未进行。

接下来,将时间限制的准确性与两个SDK的数字限制相匹配,包括分数速度。

<a id="2026-11-28--offerの実時間をvisit内の複数ソース区間で照合"></a>
## 2026-11-28 — 提供实时时间在Visit中的多个来源区间相匹配

固定 5.4.0 `docs/COMPLETE_MANUAL.md` 参见Visit 连接和区域的速度重新评估,并参见Generation 1.1 的半开放间隔。连接源顺序和反向两个区域,并在公开Submit 报价中添加了包含速度变更的例子。在 Node 24.19.0 和 Python 3.13.9 的 SDK 中,如果总的 1.375 秒和部分范围的 0.75 秒等于上限,则没有提到时间上限,并将整体上限降至 1.3749 秒。 `incompatible` 已成为。在 Ajv 8.17.1 中,共通的测试,包括试用核心的结构。SDK本体和分配物没有变化。

接下来,在源区前头无法解决 tempo 的判断,通过固定标准和公开Offer照来确认。

<a id="2026-11-28--generation-exchangeの半開区間とvisit境界の検証"></a>
## 2026-11-28 — Generation Exchange 中半开放间隔和Visit界限验证

固定 5.4.0 `schema/ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` 查看半开放间隔。公开Submit和Offer照合的共同入口添加了三条边界。在 Node 24.19.0 和 Python 3.13.9 的 SDK 中,Visit 终端的接口范围和从下一个Visit 开始的接口范围比 1 Tick 更短。 `incompatible` 已成为。越过访问界限的范围 `unconfirmed` 我报告了。共通测试,包括 Ajv 8.17.1 已通过。SDK本和分配物没有变化。

接下来,在Visit中包含多个部分和速度转换的范围内,将实时积累和报价上限的界限匹配。

<a id="2026-11-28--d6-104の継承条項と両sdkのvisit検査を整理"></a>
## 2026-11-28 — D6-104的继承条款和两SDK的Visit检查安排

固定 5.4.0 的 Core Limited Visit、文档分配资源连接和 Generation Exchange 1.1 的 anchor 对继承人、验证行为和残留工作进行了 D6-104 的回应。兩個SDK將有限Visit的序號檢查轉移到共通的認證代碼,以便從測試會議準備、固定0.7事件位置檢查和Generation Exchange範圍解決中使用。文件的结构和公开API没有改变。

TypeScript 5.9.3 构建、TypeScript 45 件、Python 36 件。在 Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 的共同测试中,重新确认了公开Submit 的连续序列和缺陷的解决方案。该分布在此变更后没有重建。

接下来,如果Generation Exchange的非零Performance Tick范围与Visit边界相匹配,则将固定标准与SDK的判断与比喻。

<a id="2026-11-28--visit順序修正後のオフライン配布検査"></a>
## 2026-11-28 — 访问顺序修改后离线分配检查

`tools/check_sdk_distribution.mjs` 在Node 24.19.0、TypeScript 5.9.3、Python 3.13.9 和setuptools 77.0.3 中运行。npm 存档和 Python 轮子重建,并在隔离环境中安装。在两CLI验证了Validator、PCM审计、提取、转移、Render审计、恢复和现有输出的非上文。當地的 `artifacts/sdk-distribution-UzNTIV/verification.json` 有分配物品的身份信息。

接下来,向 D6-104 的时间和参考的采购判断,应从固定 5.4.0 的继承条款和实施和验证完成的范围。

<a id="2026-11-28--generation-exchangeの公開submit検査でvisitの欠番を照合"></a>
## 2026-11-28 — Generation Exchange 的 Submit 测试显示了 Visit 的缺陷

基于固定 5.4.0 案例 10 和 11 , 创建了 2 个Visit 的Score 截图、Request 和 OSTFP,并重新计算了更改的字段的识别信息。同样的 ZIP 和 Submit 交给了 TypeScript 和 Python 的公开 API。序列的序列数 `[1, 0]` 當時,順序0的Visit的插入安卡 `resolved`是的。接下来的Visit 只变成序号2 将相同的 anchor 与 SDK 相同 `unresolved` 我报告了。Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 的共同测试已通过。SDK本库的变化和分配物重建没有。

接下来,建立npm和Python轮子,包括Visit顺序修正,并重新执行在隔离环境中安装的CLI测试。

<a id="2026-11-28--visit序数をcore移行とgeneration-exchangeで照合"></a>
## 2026-11-28 — 将访问序列与Core转换和Generation Exchange相匹配

符合固定 5.4.0 Core 的连续 Visit 序列规则,确保两 SDK 的 Generation Exchange 在解决 Performance Tick 范围时拒绝在计划中超过 Visit 序列。因此,只使用连续的序号与现有缺陷和重复测试相结合。

序列和序列序列不同的 5.4 Core 作为共同输入,在 SDK 进行过渡到 6.0 试验和 5.4 投影。保持序列和序列,并完全恢复了 5.4 位元的投影。TypeScript 正式构建和 45 件,Python 36 件和 Ajv 等共用测试已通过。Generation Exchange 范围检查的专门拒绝案例和分配件的重建尚未进行。

接下来,通过Generation Exchange的公开API,将与两SDK相匹配,以便在序数中缺少输入时,范围将无法解决。

<a id="2026-11-28--セッションのvisit順序を固定coreと整合"></a>
## 2026-11-28 — 将会议的Visit顺序与固定Core集成

固定 5.4.0 `#/$defs/performanceVisit` 和 `docs/COMPLETE_MANUAL.md` 看序列规则和序列规则。既是SDK的试用会议准备,又是固定0.7事件位置检查,因为使用序列顺序,`ordinal` 拒绝缺陷、重复、范围之外,以序数顺序计算位置修正。没有新测试添加到包装的通用下载。

TypeScript 正式构建和 45 次测试已通过。随后添加的序列数量拒绝的三件也通过了TypeScript对象测试。Python 通过了 36 个例子,包括拒绝的例子。双方在现有会议测试中交换了序列,保持了传统坐标的预期值。附加的例子Visit 也添加了序号,并通过了由 AJV 的固定 0.7 事件的重新发布测试,包括共同测试。分配物的重建尚未进行。

接下来,其他Performance Tick计算路径和保持世代间的过渡序数的条件相匹配。

<a id="2026-11-28--同じ資源idを持つcoreとexpressionの束縛を照合"></a>
## 2026-11-28 — 相同资源ID的Core和Expression连接

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 文档的其他资源限制。Core 和 Express 宣布了相同的资源 ID,并建立了具有单独资产的试用OSTFP。两家SDK都返回了各个资产的完整比特。如果在核心路径上设置了Expression的连接类型,Ajv 8.17.1 将接受Manifest 的结构,而 Node 24.19.0 和 Python 3.13.9 的 SDK 将相同。 `SDK.INVALID_MANIFEST` 我拒绝了。SDK本和分配物没有变化。

接下来,我们在以前的通用入口中发现的Visit `ordinal` 关于缺陷,确认固定核心计划,试验会议准备,旧版本的下载和验证的边界。

<a id="2026-11-28--共有素材と束縛の重複を照合"></a>
## 2026-11-28 — 共享资产与连接的重复

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 随之而来,从不同的Expression资源ID解决相同的资产,并添加了共同输入,如果记录相同的绑定两次。Node 24.19.0 和 Python 3.13.9 的 SDK 都将共享资产的完整比特从两个 ID 返回并重复 `SDK.INVALID_MANIFEST` 我拒绝了。包括 Ajv 8.17.1 的测试已通过。SDK本体没有任何变化。

接下来,检查同一资源ID在另一个文档或不同的角色使用时的连接记录。

<a id="2026-11-28--expression資源の媒体型と長さを照合"></a>
## 2026-11-28 — 表达资源的媒体类型和长度相应

固定 5.4.0 的Expression 1.0.0 图表 `#/$defs/Resource` 第03章 用了例03的转移结果,正确的资源束缚,文档方面的媒体类型单独是不同的束缚,文档方面的长度单独是不同的束缚。Ajv 8.17.1 接受了三个表达文档的结构。Node 24.19.0 和 Python 3.13.9 的 SDK 都以正确的连接返回资产的完整比特,剩下的 2 个 `SDK.INVALID_MANIFEST` 我拒绝了。SDK本体和分配物没有变化。

接下来,如果从多个资源中引用相同的资产,则将重复对相同资源的束缚。

<a id="2026-11-28--core資源束縛の解決とsha-256照合"></a>
## 2026-11-28 — 核心资源束缚解决方案和SHA-256合并

固定 5.4.0 核心 `#/$defs/resource` 与资产束缚规则进行比较。Core 的 URI 和 ZIP 中的资产通道不同,ZIP 是共同的,SDK 解决方案 API 返回了相同的完整字段。但是,如果只改變SHA-256的核心,兩個SDK都會改變。 `SDK.INVALID_MANIFEST` 我把回来。在 Node 24.19.0、Python 3.13.9 和 Agv 8.17.1 中确认。SDK本体没有改变。

生成Core 到 AJV 时,必须进行传统的测试Visit。 `ordinal` 我知道没有。修正了测试输入,经过结构检查。SDK方面的Visit必件的覆盖性分别确认。

固定核心的资源形状没有媒体类型和长度,所以下一个有两个项目的Expression资源检查文档侧值和资产的合并。
