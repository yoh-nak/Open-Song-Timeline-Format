<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-032.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-032.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-032.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-032.md)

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

[全部记录](PROGRESS.md) · 3101–3200

<a id="wasapiのパケット時刻で欠落と波形差を区別"></a>
## 用 WASAPI 数据包时间区分缺失区间和波形差异

出现偏差的捕获中，重复音频标记在 QPC 时钟上仍相隔 48000 帧，而在拼接 PCM 中第三周期提前 1440 帧、第四周期提前 3840 帧。与同步主轨比较前三个周期，识别出 1440 帧未观测数据及收到的 64 帧差异，其余 142496 帧完全一致。连续对照的 144000 帧全部一致。

<a id="マスター挿入エフェクトの出力も同時に照合"></a>
## 在同一次运行中核对主轨插入效果器输出

在独立 DAW 主轨插入增益为 1 的 CLAP 效果器，形成乐器输出、主轨输出和 WASAPI 捕获三个测量点。四次完整测量中的三处波形均完全一致，之前的偏差未再出现。分别修改主轨和 WASAPI 波形的对照均被拒绝，并给出受影响的测量点及首个差异帧。

<a id="ループ波形のずれをインストラメントの後段まで絞り込み"></a>
## 将循环波形偏差定位到乐器之后

同时捕获了 CLAP 回调输出与 WASAPI 进程音频。三次完整测量的回调 PCM 均与参考波形一致，其中两次在第二周期的进程捕获出现偏差。验证器报告波形出现差异的位置，并拒绝截断的 PCM 附带文件。偏差究竟发生在混音还是捕获环节尚未确定。

<a id="発音が残る区間を実際のdawでループ"></a>
## 实测跨越持续发声音符的原生 DAW 循环

独立 DAW 以 48 kHz 在第 12001 至 60000 帧测量了三次循环。每次 C5 都在第 48000 帧起音，回到第 12001 帧时收到同 ID 的 Note Off。短暂尾音后 A4 未被重建，直到下一次 C5 前均为静音。第二、第三周期的立体声 PCM 完全一致。验证器拒绝了指向其他周期的 Note Off 和被改动的波形。

三次测量中的两次在对应周期的 PCM 完全一致。另一次的事件时间相同，但第二周期第 47041 帧在应静音的区间出现了声音。验证器同时以乐曲位置和捕获位置报告首个差异。

<a id="再生中に発音中のインストラメントを切り替え"></a>
## 播放中切换正在发声的乐器实例

独立 DAW 同时运行两个实例，在 48 kHz 的第 42026 帧同步切换两道 CLAP 门控。实时、离线和重开后的 126025 帧立体声波形均与预期拼接逐样本一致。第 45000 帧到达旧实例的 Note Off 未影响使用相同本地 ID 的新实例发声。对照在该时刻向新实例发送 Note Off，事件和波形均未通过核对。

<a id="無音の事前処理を任意のサンプル位置で開く"></a>
## 在精确样本位置开启静音预处理的输出

独立 DAW 从曲头处理乐器，在其后接入 CLAP 信号开关。48 kHz 下，实时、离线和重新打开后的波形均从第 12001 和 12003 帧起与连续参考完全一致。新进程重现了保存的第 12001 帧结果。使用混音器静音指定相同位置时，实时延迟 479 帧，离线延迟 287 帧，均未通过严格验证。

<a id="発音中のシークでノートを復元しない経路を実測"></a>
## 实测跳转后未重建发声音符的路径

独立 DAW 在播放中向后跳到 48 kHz 乐曲的第 12000 帧。CLAP 追踪记录正在发声的 A4 的 Note Off，随后没有重新触发 A4。WASAPI 进程输出在 480 帧尾音后静音。其后的样本与从跳转位置冷启动的离线输出完全一致，下一音符 C5 在乐曲第 48000 帧发声。验证器拒绝了被修改的音符 ID 和静音区间的被修改样本。

<a id="dawprojectの受け取り前に代替wavの欠落を検出"></a>
## 接收 DAWproject 前检测替代 WAV 缺失

接收示例对过期的 DAWproject 身份与缺失的内嵌替代 WAV 分别返回诊断，两种拒绝均逐字节保留了输入和已准备的文件。独立 DAW 直接导入缺失版本时报告音频未导入，且未创建音频片段。

<a id="ostfpの内蔵素材が欠落したときに宣言位置を特定"></a>
## 定位缺失 OSTFP 内嵌素材的声明

Python 与 TypeScript 预检区分 ZIP 成员缺失与重复路径声明。诊断包括清单中的路径字段及对应素材或附属文档 ID。保留原错误码。缺少源 WAV、替代渲染 WAV 或原生状态时，DAWproject 导出均被拒绝，OSTFP 与现有输出逐字节保留。

<a id="必須プリセットの照合に失敗しても既存のwavを保持"></a>
## 必需预设验证失败时保留现有 WAV

使用已安装的 Python 和 JavaScript SDK 重新核对了 OSTFP 移交。新增对照确认，缺少必需预设或哈希不匹配时，即使输出位置已有 WAV，也会返回相同诊断，并逐字节保留原始 OSTFP 和现有 WAV。

<a id="2つの独立dawで同じtool提案を照合"></a>
## 在两个独立 DAW 中核对同一 Tool 提案

在 Windows x64 上，通过连接脚本将相同的 Tool 描述、请求、提案和 Core 候选映射到两个独立 DAW。两者均验证了原生保存、新进程重开与撤销。选中音符由 100 改为 90，另一音符保持 96。竞争编辑将力度改为 101 时，旧提案被拒绝。第二个宿主执行一次原生撤销即可撤回该竞争编辑。下一步将核对含素材、预设和替代渲染的 OSTFP 移交中的缺失诊断与原始数据保留。

<a id="独立dawでtoolのベロシティ提案を保存再読込"></a>
## 在独立 DAW 中保存并重开 Tool 力度提案

连接脚本在 Core 中生成已协商的力度提案，并通过独立 DAW 的编辑 API 应用到对应 MIDI 片段。保存并重开后，目标音符从 100 改为 90，另一个保持 96。撤销将目标恢复到 100。先改为 101 的竞争编辑使旧提案被拒绝。验证器核对 Tool 提案、候选、DAW 观测与已保存工程的身份。

<a id="原本と同じバイトに戻った後も古いプレビューを拒否"></a>
## 恢复原始字节后仍拒绝过期预览

SQLite 参照宿主在预览后保存一项竞争编辑，随后恢复原始字节。它在修订 3 拒绝修订 1 的提案，且撤销栈没有增加。重新打开存储后，新预览可以应用同一提案。撤销在修订 5 恢复原始字节。保留的 SQLite 快照可复核独立 Core 和 OSTFP 各三项操作。

<a id="ostf-toolsで古くなったプレビューの適用を拒否"></a>
## 拒绝应用 OSTF Tools 的过期预览

新对照在预览音符力度、音符分割或音阶添加之后保存另一项编辑。对于独立 Core 和 OSTFP，检查要求依据文件哈希或 SQLite 修订拒绝应用，并保留竞争版本的工程和原撤销深度。证据保留预览候选与预览时的工作输入。

<a id="ostfp補助文書の宣言と中身の不一致を特定"></a>
## 定位 OSTFP 补充文档声明与内容的不匹配

Python 和 TypeScript 预检区分 Manifest 中的补充文档格式或版本不匹配、绑定文档自身的格式或版本不匹配，以及它所引用的乐曲版本不匹配。诊断返回文档 ID、成员路径和 JSON Pointer。未知的可选补充文档可读取并保留其原始字节。

<a id="ostfpの版不一致をフィールド単位で診断"></a>
## 逐字段诊断 OSTFP 版本不匹配

Python 和 TypeScript 的 OSTFP 预检区分包版本、Manifest 声明的乐曲版本和归档内乐曲文件自身的版本，并返回不匹配字段的成员路径和 JSON Pointer。读取受阻时，仍返回已捕获原始字节的身份信息，供宿主保留原件。格式字段不符时遵循相同规则。

<a id="ネイティブ配布工程でシーク後の波形と失敗例を検証"></a>
## 在原生分发过程中验证定位后波形和失败对照

Windows、Linux 和 macOS 分发任务通过 C ABI 重放定位前的历史，并保留恢复波形与两个失败对照。Windows x64 的 Release 和 Debug 在每种情况下输出均逐字节一致。恢复输出与参考波形的误差在 7.46e-9 以内。缩短斜坡及空包络在首个样本就失败。Windows 分发命令和 19 项相关测试已通过。Linux 和 macOS 的实际执行待确认。

<a id="処理区間の途中へシークするときのオートメーションを照合"></a>
## 验证定位到处理区间内部时的自动化

Windows x64 DAW 定位到处理区间内部的第 4750 帧。参考波形使用定位前 654 帧的原始增益斜坡及定位后实测的 11 个区间。2346 帧立体声的最大绝对误差为 7.46e-9。截短历史区间并重算斜坡的对照在首个样本即超出容差。18 项相关测试通过，此前定位到区间边界的报告复核一致。

<a id="シーク位置までの検出信号から圧縮状態を復元"></a>
## 利用定位前的检测信号恢复压缩状态

在 Windows x64 的 DAW 中，先处理 704 帧检测信号，再从第 4800 帧播放。之后的 2296 帧立体声与连续播放的对应捕获逐字节一致。无需历史的对照使用相同的 11 个处理区间，但首个样本即超出容差，最大误差为 0.025585。验证器新增定位后的对比功能，18 项相关测试通过。

<a id="実再生で圧縮状態が区間をまたいで継続することを検証"></a>
## 验证实际播放时压缩状态的连续性

正常播放与区间边界重置对照使用同一个 Windows x64 DAW、同一模块以及相同的 15 个处理区间。正常播放与参考波形的误差在 7.46e-9 以内。重置对照首次在工程第 4800 帧超出容差，最大误差为 0.08818，检查未通过。该捕获与重置参考波形的误差在 1.50e-8 以内。17 项相关测试通过。

<a id="sdkから独立したサイドチェイン実装で参照波形を照合"></a>
## 用独立于 SDK 的侧链实现核对参考波形

在第二个 DAW 保存并重新打开工程后，未链接 Portable DSP 的 C++ 参考处理器参与了实际播放。C++ 参考实现与 SDK 压缩器分别匹配各自实测分块的参考波形，误差均在 7.46e-9 以内。两者在测量区间内检测到的堆操作及 I/O 次数均为零。验证器可要求使用不同模块，并拒绝了重复提交同一模块。16 项相关测试通过。

<a id="2つの独立dawでサイドチェインの実再生を照合"></a>
## 对比两个独立 DAW 中的侧链实际播放

第二个 DAW 保存并重新打开工程。WASAPI 进程捕获记录了音频，观测器在 480 帧的宿主回调中记录了 15 个 DSP 区间。此前 1024 帧的宿主使用同一模块，两次运行均与各自区间的参考波形匹配，误差在 7.46e-9 以内。两个捕获文件的字节不同，观测范围内的内存操作及 I/O 计数均为零。工具根据原始证据重新计算结果，并拒绝重复使用同一宿主可执行文件或修改后的 PCM。16 项相关测试通过。

<a id="実再生のdsp処理区間ごとにメモリーとioを観測"></a>
## 逐区间观察实际播放时的 DSP 内存操作与 I/O

在 Windows x64 上，播放前的对照各检测到一次分配、释放和文件读取。宿主块长为 1024 和 144 帧时，适配器分别执行了 9 和 30 个区间。DSP 线程的调试 CRT 钩子与进程 I/O 计数器在各区间的计数均为零。两次波形与参考输出的误差均在 7.46e-9 以内。检查器拒绝了坐标偏移的观测，也在严格模式下拒绝了人为加入的非零计数。15 项测试通过。其他分配器、阻塞等待和宿主整体的实时安全性仍待验证。

<a id="独立dawの実再生で可変dsp処理区間を照合"></a>
## 核验独立 DAW 实际播放中的可变 DSP 区间

分别记录宿主回调与适配器内的可变 DSP 调用。Windows x64 独立 DAW 实际播放的 1024 帧和 144 帧回调在相同区间分别产生 9 次和 30 次处理调用。两份 48 kHz、3000 帧立体声捕获与参考的误差不超过 7.46e-9。保持长度但偏移区间的记录被拒绝。十四项测试通过。可变长度仅发生在适配器内部，宿主回调在每次运行中固定。

<a id="可変ブロックの検証を3環境の配布ワークフローに追加"></a>
## 将可变分块验证加入三平台分发工作流

Linux、macOS 和 Windows 的分发作业保存并复核检测 PCM、输出、对照结果和 C ABI 库。Windows x64 分发流程已在本地运行，独立的 Release 与 Debug 库产生逐字节相同的输出。缺少证据和错误的系统标签均被拒绝。十一项测试通过。Linux 和 macOS 执行仍待 CI 验证。

<a id="可変ブロックで検出信号と圧縮状態の継続を照合"></a>
## 验证可变分块下检测信号与压缩状态的连续性

可变分块须恰好覆盖声明范围。Windows x64 C ABI 将 48 kHz 的 3000 个立体声帧分成八块，包括单帧块。相同的检测样本在一次调用中产生逐字节一致的输出。相对自动化参考的最大误差为 7.46e-9。保持总长并颠倒分块顺序，以及在每个分块边界重置压缩状态，两个对照分别被拒绝。十项测试通过。观测覆盖原生离线参考。

<a id="検出フェーダーのオートメーションを再生方式別に照合"></a>
## 按离线与实时播放分别核验检测推子自动化

Windows x64 独立 DAW 中保存的 dB 自动化符合导出 1024 帧、实时播放 480 帧区间的线性幅度插值。用独立检测信号捕获验证插值，以连续压缩包络参考核验输出。48 kHz 的 3000 个立体声帧中，推子前完全一致，推子后峰值误差为 7.46e-9。重新打开和撤销的结果一致。将离线分块用于实时比对仅使实时检查失败。九项测试通过。

<a id="検出トラックのフェーダーを変えてプリポストの動作を照合"></a>
## 改变检测轨推子后比较推子前与推子后取样

Windows x64 独立 DAW 将检测轨推子修改为 −6.0206 dB。推子前波形保持完全一致，推子后的检测衰减改变压缩量。在 48 kHz 的 3000 个立体声帧中，推子后峰值误差为 1.49e-8。重开与进程播放均重现两个波形。撤销恢复精确的推子后路由和输出。反向声明取样点的对照被拒绝。八项侧链测试通过。测量使用保存的静态推子值。

<a id="保存したサイドチェイン経路とdawの実再生を照合"></a>
## 核对保存的侧链路由和独立 DAW 实际播放

新增检查将保存的宿主路由记录与 OSTFP 归档、设备、状态、端口及导入的立体声主信号和单声道检测素材对应。独立 Windows x64 DAW 的 48 kHz、3000 帧立体声处理、重开、无检测输入和实际播放输出都与预期完全一致。将检测源改为主轨的记录被拒绝。七项测试通过。检查覆盖准备的输入与保存路由；改变推子后的行为另行验证。

<a id="独立dawの再生記録を固定dspグラフの事前診断に接続"></a>
## 将独立 DAW 的播放记录接入固定 DSP 图的事前检查

参考命令比较固定增益、滤波和延迟图的干声、处理后导出、重新打开后的导出和进程播放。在 Windows x64 独立 DAW 中，48 kHz 的 96000 个立体声帧全部一致。重放核对宿主、DSP 模块、已保存项目和记录的标识，更换模块会拒绝。七项测试通过，原始 OSTFP 字节全部保留。观测范围为进程输出 PCM。

<a id="dspを実行する前に参照コールバックの観測条件を確認"></a>
## 执行 DSP 之前检查参考回调观测条件

匹配选定 DSP 图与原生实现后，新增可选条件分别评估处理时间、堆活动和进程 I/O。Windows x64 对增益/滤波/延迟和侧链两条路径各测量 150 个窗口。另一次增益路径运行增加了一个 I/O 计数，未满足参考条件。缺失记录或路径不符时保持待核验，实际宿主的实时资格也仍待验证。十一项测试通过，输入 OSTFP 字节完全保留。

<a id="独立dawの実再生でワーカーから待機音源へ引き継ぎ"></a>
## 在独立 DAW 实时播放中切换到工作线程准备的乐器

独立 Windows x64 DAW 实时播放时，工作线程准备了源音频的前 3120 帧。实测块大小为 144 和 1024 帧，第 6144 帧选择保留 PCM，在收到就绪信号后继续保持该路由，直至第 9168 帧切换。保留区间完全一致，其余两个乐器区间峰值误差为 5.96e-8。乐器回调峰值为 13.1 与 60.1 微秒，均未超出块周期。延迟准备的对照仅使第三个区间静音，波形比较拒绝该区间。工具支持逐区间要求完全一致，42 项 MPE 测试通过。测量范围为乐器回调及静音前输出。

<a id="clap参照ホストで古い準備結果と更新後の代替pcmを照合"></a>
## 在 CLAP 参考宿主中验证过期准备结果与更新后的备用 PCM

实际工作线程准备备用乐器，并且只发布一次世代与下一事件位置。循环中收到通知时保留当前路由。循环范围改变后，下一个边界拒绝过期准备结果并选择新范围的备用 PCM。新范围准备完成后，乐器输出与参考 PCM 逐样本相同。Windows x64 上三项 CLAP 测试和使用 SDK 1.0.0 重新读取 OSTFP 的八次回放均通过。独立 DAW 中的线程发布和设备处理期限仍未验证。

<a id="独立dawの実再生で準備状態に応じた代替pcm選択を検証"></a>
## 验证独立 DAW 实时播放中根据就绪状态选择保留 PCM

独立 Windows x64 DAW 以 48 kHz 和 1024 帧回调运行。在第 6144 帧未就绪时选用已核验的保留 PCM。测试信号于第 8000 帧到达，路由保持至第 9168 帧才切换到乐器。保留区间与参考 PCM 完全一致，两个乐器区间的最大绝对误差为 5.96e-8。新增 Float32 验收比较，42 项 MPE 测试全部通过。该 DAW 中真实工作线程的状态发布与截止时间尚待验证。

<a id="独立dawで音源代替pcm音源の切り替え波形を照合"></a>
## 在独立 DAW 核对乐器、备用 PCM、乐器的切换波形

独立 DAW 将两个从同一乐器状态恢复的 CLAP 实例与中间的已验证备用 PCM 连续输出。保存和重新打开前后的 9072 帧完全一致。新的重复比较将中间区间首帧替换的对照准确判为第二轮不匹配。41 项 MPE 专项测试全部通过。

<a id="待機音源が間に合わないループで検証済みpcmを使う"></a>
## 循环的候补乐器准备延迟时使用已验证的 PCM

参考宿主在回绕时暂缓工作线程，无需等待便输出一轮 3024 帧的备用 PCM。准备结果和 PCM 均已过期时选择静音。为下一次回绕重新准备的乐器恢复了与连续信号一致的波形。Windows x64 上三项 CLAP 测试和五次 OSTFP 验证重放全部通过。

<a id="待機clap音源の準備をワーカーで実行"></a>
## 通过工作线程准备候补 CLAP 乐器

独立线程重置候补乐器并处理循环前缀。准备未完成时，切换请求直接返回；完成后，三轮 PCM 均与连续渲染一致。在 Windows x64 的八次运行中，每次两项准备中较慢的一项耗时 0.1937 至 0.2574 ms。离线驱动在边界块之前等待准备完成。

<a id="事前に状態を復元したclap音源へループ境界で切り替え"></a>
## 在循环边界切换到预先重建的 CLAP 乐器

参考宿主启用了两个 CLAP 实例，并将下一实例提前处理至第 3119 帧。它两次在 509 帧输出块内部切换，跨越持续音符的三轮循环均与连续 PCM 一致。省去准备步骤的对照无法再现重启后的声音。Windows x64 上三项 CLAP 专项测试通过。

<a id="別のdawでフリーズ区間の保持とレンダー精度を個別に照合"></a>
## 在另一 DAW 中分别核对冻结媒体的完整性与渲染保真度

第二个独立 DAW 通过相对路径保存了 PCM24 WAV，迁移工程后素材字节完全一致。初次、重新打开后及迁移后的 PCM16 输出全部一致，非静音仅在第 12000 至 15023 帧。新比较命令测得相对源音频的峰值误差为 121.53125 LSB，在 1 LSB 的限值下拒绝了结果。41 项 MPE 专项测试全部通过。

<a id="javascript-sdkでもフリーズ音声の指定区間を照合して取り出す"></a>
## 使用 JavaScript SDK 提取已验证的冻结音频区间

已安装的 JavaScript 和 Python SDK 从实测 PCM24 区间及另一份 PCM16 素材提取音频，输出的 WAV 字节和核验报告一致。JavaScript 拒绝了哈希不匹配、乐器状态已修改、区间越界及目标已存在的情况。原有冻结与解除冻结的核验也再次通过。

<a id="発音中のノートをまたぐループ区間をostfpから取り出す"></a>
## 从 OSTFP 提取跨越持续音符的循环区间

接收端从已验证的冻结中提取了第 3120 帧至第 6144 帧之前的 PCM，与先将乐器状态重建到起点前一帧再渲染的结果一致。独立 DAW 未加载乐器，连续放置三次后，保存及重新打开前后的 9072 帧全部匹配。冻结哈希不符与目标已存在的情况均被拒绝。40 项 MPE 专项测试全部通过。

<a id="mpeループ前に境界の発音と余韻を診断"></a>
## 播放 MPE 循环前检查边界上的发音与尾音

现可在播放前通过已验证的 OSTFP 序列识别需要在循环边界重建的音符。此前在实际播放中验证过的 16384 帧完整乐句，使用参考乐器 480 帧尾音时通过检查。边界跨越持续音符、截断一帧释放状态及尾音长度未知的用例均被拒绝，并给出不同诊断。38 项 MPE 专项测试全部通过。

<a id="独立dawの実再生でmpeイベントを周回ごとに照合"></a>
## 在 DAW 实时播放中逐轮核对 MPE 事件

独立 DAW 以 48 kHz 播放循环，并在一次 CLAP 启用期间采集三轮记录。16384 帧的循环容纳了所有音符及释放尾音，每轮十个事件的顺序和位置均匹配。调度环节在交付前丢弃每轮注入的一个旧代次 Note Off。未过滤的对照每轮有十一个事件，被检查拒绝。37 项 MPE 及 17 项音符记录相关测试全部通过。

<a id="clapとvst3で再生イベントの受け入れ判定を共通化"></a>
## 在 CLAP 和 VST3 间共用传输事件接收判定

两个宿主均接入了用于核对接收路由与传输代次的 C++ 参考判定。路由不匹配、旧代次、未开始的代次和容量不足都会被拒绝，送出块保持原样。两条路径记录了相同的诊断，重启后的 PCM 均与连续渲染一致。Windows x64 上五项 CLAP 和 VST3 测试全部通过。

<a id="vst3の再開時に古いノート操作を隔離"></a>
## 在 VST3 重启时隔离旧音符事件

Windows x64 的 VST3 参考宿主在两个同音高音符持续发声时回到第 4000 帧，并分别丢弃旧 Note Off 和旧 Volume 事件。截至第 7299 帧的立体声 PCM 与连续渲染一致。将音符 ID 相同的旧事件直接交给乐器时，两种事件均被接受，波形也发生变化。直接参考测试与加载 VST3 模块的测试均通过。

<a id="mpeのループ再開で移動前のnote-offを破棄"></a>
## 重启 MPE 循环时丢弃旧 Note Off

CLAP 参考宿主在乐器保持激活的情况下，处理了三次从第 4096 帧到第 6500 帧之前的区间。在旧代次 Note Off 到达乐器前将其丢弃后，三次结果均与连续渲染的 PCM 一致。相同 MIDI 字节的当前代次 Note Off 在第 6144 帧到达。在跳过代次检查并转发旧事件的对照中，持续音符提前释放，改变了波形。

<a id="独立dawで無音の事前処理と再開波形を検証"></a>
## 在独立 DAW 中验证静音预处理与恢复音频

独立 DAW 使用从必需预设恢复的单个 CLAP 乐器。仅在第 3120、4096、4301 帧之前将输出静音，十个 MPE 事件均与连续渲染一致，从各目标帧开始的 PCM 也完全相同。检查工具拒绝了未静音以及边界延迟一帧的输出。36 项 MPE 专项测试全部通过。

<a id="mpeのシーク先で状態を再構成し連続レンダーと照合"></a>
## 在跳转位置重建 MPE 状态并与连续渲染对比

CLAP 参考宿主分别跳至持续发音期间的第 3120 帧、通道复用时的第 4096 帧，以及释放期间的第 4301 帧。宿主重置乐器，重做此前的事件和音频处理并丢弃其输出。目标到结束的立体声 PCM 逐样本匹配连续渲染。只在目标位置重发持续音符与当前压力的对照结果则不同。

<a id="ブロック分割を変えてmpeイベントの位置と波形を照合"></a>
## 在不同块划分下对照 MPE 事件位置和波形

在独立 DAW 的离线处理中验证了实测 256 帧和 480 帧的回调。工程第 4096 帧的三个数据包在块内位置从 0 变到 256 后仍按原顺序到达。两种块长的保存和再次打开均保持十个数据包的位置与顺序、必需预设和解码后的 PCM 一致。新选项拒绝将块内位置完全相同的记录作为重新划分的证据。35 项 MPE 专项测试全部通过。

<a id="ostfpから出力した順序で単一mpe音源を駆動"></a>
## 按 OSTFP 导出的顺序驱动单个 MPE 乐器

独立 DAW 中的单个 CLAP 乐器接收了从重新打开的 OSTFP 导出的帧位置与数据包顺序。使用静音音频片段以 48 kHz 离线渲染，无需导入 MIDI。十个事件全部到达，第 4096 帧保持 Note Off、初始压力、Note On 的顺序。保存并重新打开后，必需预设匹配，两次解码后的 PCM 完全一致。新模式拒绝交换了数据包的序列，34 项 MPE 专项测试全部通过。

<a id="単一mpeインスタンスで必須プリセットとノート別表現を照合"></a>
## 在单个 MPE 实例验证必需预设和逐音符表情

独立 DAW 在验证必需外部预设后保存并重新打开了一个 MPE 乐器实例。两份记录的十个事件全部匹配，包括不同成员通道上的同音高重叠音符，以及同帧内的释放和初始化顺序。重开前后 PCM 完全一致，与独立参考波形的最大误差小于 6.46e-8。试验使用专用事件处理环节保持同帧顺序。

<a id="復元したclap音源でノート別プレッシャーを再現"></a>
## 恢复 CLAP 乐器后重现逐音符压力

两个重叠的同音高音符被分配到从同一必需预设恢复的两个独立实例。独立 DAW 追踪显示，在第 3600 帧压力仅送达第一个音符。更新参考乐器后，PCM 与只衰减第一个音符的参考结果吻合，最大绝对误差小于 3.73e-9，保存并重开后 PCM 完全一致。将两个音符放在单个实例的对照未匹配。

<a id="独立dawで必須プリセットを復元し保存再読込"></a>
## 在独立 DAW 恢复必需预设并核对原生项目重开

独立 DAW 加载必需预设。保存的乐器状态以及在另一个进程重开后保存的状态均与原预设字节一致。48 kHz 立体声 Float32 的 24,000 帧在重开前后完全相同。不同增益的对照产生了不同波形，宿主也拒绝了其他插件 ID 的预设。演奏输入使用同一通道的 MIDI 1.0 音符。

<a id="必須プリセットのバイト列から参照音源を復元"></a>
## 从必需预设字节恢复参考乐器

将必需预设交给另一个进程中的 CLAP 参考宿主前，同时核对声明哈希和保存的乐器状态。包含逐音符表情的 2,080 帧 PCM 与原始结果一致。未提供预设、哈希不匹配或已声明的预设与保存状态不同时，均在加载乐器前拒绝。

<a id="必須プリセットを照合したdawprojectを独立dawで直接開く"></a>
## 在独立 DAW 中直接打开已验证必需预设的 DAWproject

将直接导入的片段从第 12,000–42,000 帧移动到开头，确认撤销以及在另一进程重新打开后均恢复原范围。48 kHz 立体声 Float32 导出的两个声道与 −3 dB 参考波形匹配，最大误差小于 1.12e-8。将记录替换为带有相同 WAV 的另一 OSTFP 时，由于归档、报告和预设标识不匹配而被拒绝。

<a id="必須プリセットを照合してdawprojectに引き継ぐ"></a>
## 验证必需预设并以 DAWproject 交接保留片段

核对外部预设与交接报告后，将备用 WAV 导出为位于 48 kHz 第 12,000–42,000 帧的 DAWproject 片段。独立 DAW 将该 WAV 放在采样轨道上保存，重新打开及移动文件夹后的 PCM 均与首次导出一致。与源 WAV 相比，最大差值为 355 个 PCM16 单位。从第零帧开始的对照中，重新打开前后的 PCM 也有差异。

<a id="必須プリセット付きostfpの代替wavを別の実装で照合"></a>
## 在另一实现中验证带必需预设的 OSTFP 备用 WAV

新增流程在打开 OSTFP 时验证宿主授权提供的必需外部预设，再导出保留 WAV。若缺少预设或字节哈希不匹配，则在创建 WAV 前拒绝。Python 导出音频，JavaScript 重新打开同一个 OSTFP 并核对归档、WAV、PCM 和预设标识。

<a id="midi-ciの配布記録をos間で照合"></a>
## 跨操作系统比较 MIDI-CI 分发记录

分发任务重新验证各份记录的 OSTFP 与协商，并比较乐谱和演奏事件顺序。用两次独立的 Windows 记录测试比较流程，第二份使用了模拟的系统标签。涉及系统、提交、SDK 版本、文件标识或记录重复的 7 个异常用例均被拒绝。三个操作系统的实际结果有待 GitHub Actions 运行。

<a id="保存したmidi-ciの試験結果を再照合"></a>
## 复核留存的 MIDI-CI 测试报告

分发任务将 OSTFP 与 MPE 计划一同留存，无需启动参考响应端即可复核记录。Windows x64 复核通过 11 个会话用例和 4 个恢复用例。篡改乐谱标识、缺少用例、事件顺序错误、按住音符不符、通知不符、使用已停用的 MUID、拒绝后仍发送数据等 7 种修改均被拒绝。

<a id="midi-ciの接続と回復を配布検証に追加"></a>
## 在 SDK 分发验证中检查 MIDI-CI 连接与恢复

分发任务使用已安装 SDK 生成的 MPE 计划，与参考响应端验证连接、停止演奏和重新连接。Windows x64 本地通过 31 项 Python 测试、11 个会话用例、4 个恢复用例和 WinMM 解析器 CTest。GitHub Actions 和专用 MIDI 设备测试尚未执行。

<a id="配布用ソースzipから受入試験を再現"></a>
## 从发行源码 ZIP 重放验收测试

Ubuntu 分发任务已加入验收步骤，从解压后的源码 ZIP 使用安装好的 Python 和 npm SDK 重放验收。它核对能力查询、离线 DSP、参考宿主的编辑、保存、撤销和重新打开，以及证据文件的哈希。基于当前提交生成的源码 ZIP 内，2,963 个文件的校验和全部匹配。更新后的 GitHub Actions 步骤尚未运行。

<a id="midi-ciの応答からmpe経路を確定"></a>
## 通过 MIDI-CI 回复确认 MPE 路径

先与独立进程的参考响应端交换 MIDI-CI SysEx，确认配置文件、压力支持及通道分配，再生成 OSTFP 演奏事件。生成的 MIDI 与实时试验文件逐字节一致。包括无响应和分配不一致在内的十种拒绝情形均未生成演奏事件。试验使用已知 MUID，实际设备的 Discovery 尚待验证。

本地跨进程验证覆盖 Discovery 到演奏发送。确认接收方及输出路径后才开始发送。演奏中撤销或调整配置文件、使 MUID 失效时，测试停止后续事件，并记录已经发送发音指令的音符。其他通道的报告仍允许十条消息全部送达。

本地参考链路更新了失效方的 MUID，重新协商路径并从头播放。清除确认缺失或对端返回旧 MUID 时拒绝重启。单独的 CLAP 参考乐器检查重置同样两个活跃音符，并验证静音、拒绝旧 Note Off 以及重放 PCM 一致。

新增 Windows WinMM 适配器，可通过明确指定输入输出端口名称执行 MIDI-CI Discovery 和 MPE 配置文件协商。本次在未打开硬件端口的情况下，验证了端口枚举、连接前名称核对、SysEx 上限和超时。

<a id="mpe音源のclap処理を計測"></a>
## 测量 MPE 乐器的 CLAP 处理

Windows x64 参考宿主测量了 980 次 MPE CLAP 处理调用。调用期间，共享 Debug CRT 分配和释放以及进程 I/O 均为零。校准检测到五次分配、五次释放和一次同步读取。257 帧和 509 帧分块的 PCM 一致，并验证了错误通道拒绝和重置后的静音。

在独立 DAW 中通过 WASAPI 播放恢复的乐器。启用排序环节时，十条消息如期到达，捕获与参考的最大误差小于 6.4e-9。环节不可用时，检查检测到了同帧事件顺序变化和波形不匹配。

在独立 DAW 中以实际 144 帧和 1,024 帧两种块大小测量 CLAP 乐器处理时间。两种配置的最大耗时分别为 0.285 ms 和 0.154 ms，观察到的 1,619 次调用均未超过各自的块周期。两种配置均匹配全部十个事件及其位置，捕获的 PCM 也完全一致。

<a id="mpe音源なしでostfpの保存レンダーを再生"></a>
## 在没有 MPE 乐器插件时播放 OSTFP 保存的渲染

实测 MPE 播放与线性试听 Score 对齐，并通过 Track Freeze 草案连同乐器状态一并绑定。Python 和 JavaScript SDK 1.0.0 生成了完全一致的冻结 ZIP，Score 或乐器状态改变时会拒绝移交。在无 FX 的 DAW 轨道保存并重新打开恢复的 WAV 后，48 kHz 下的 10,240 个立体声帧逐样本一致。

从解冻后的 Score 重新生成 MIDI，并连同保留的 0.5 增益状态一起传给 DAW。新加载的 CLAP 乐器在重新打开前后都收到全部十条消息，输出的 PCM 与冻结 WAV 一致。Python 和 JavaScript SDK 生成的解冻候选 ZIP 也完全一致。

<a id="mpeの同一フレーム内の順序を保つdaw経路を検証"></a>
## 验证保留同一帧 MPE 事件顺序的独立 DAW 路径

独立 DAW 的 MIDI 环节在第 4096 帧按计划顺序将 Note Off、压力初始化和 Note On 送入 CLAP 乐器。使用未修改的 MIDI 文件，重新打开前后十条消息均匹配，PCM 完全一致。与参考波形的最大误差小于 7e-8。验收工具增加了两份事件追踪和 WAV 的一并比对。

将增益为 0.5 的乐器状态绑定到同一 Score 的 OSTFP，并通过本地桥接把 SDK 校验的字节传入 DAW 原生工程。重新打开后，设置及全部事件保持一致，PCM 与增益为 0.5 的参考匹配。默认增益对照、其他乐器 ID 和被更改的状态成员均遭拒绝。

<a id="独立dawでmpeチャンネル再利用時の順序を検証"></a>
## 在独立 DAW 中验证 MPE 通道复用的事件顺序

另一个 Windows x64 DAW 在重新打开前后，十条 MPE 消息的通道和帧位置均符合预期。第 4096 帧检测到零压力在 Note Off 之前送达。两次 PCM 完全一致，首次偏离参考也出现在该帧。验收脚本已增加用于 DAW 导入的 MIDI 导出以及顺序和波形的比对。

对照将下一音符的初始化和 Note On 推迟一帧。同一 DAW 在重新打开前后均匹配对照计划的十条消息，波形最大误差小于 7e-8。

<a id="mpeの保存済みプランをclap参照音源で再生"></a>
## 使用 CLAP 参考乐器播放已保存的 MPE 方案

CLAP 参考乐器处理了保留成员通道 2 和 3 的音符。同音高重叠音符、单音符压力以及通道重用时的释放均与 OSTFP 演奏方案和三个独立参考声部吻合。Windows x64 的 257 帧与 509 帧分块得到相同 PCM，合并通道的处理块被拒绝，重置发声中的音符后静音。

<a id="mpeの保存チャンネルとclapの受信チャンネルを照合"></a>
## 比对 MPE 保存通道与 CLAP 接收通道

在独立 DAW 导入、保存并重新打开 MPE 测试 MIDI。工程保留 MIDI 通道 2 和 3，但内部 CLAP 路径通过通道 1 发送音符和压力。新增检查以原始 OSTFP 为基准检测通道、顺序和时间变化。FluidSynth 对照中，压力目标之外的通道保持不变。

<a id="vst3参照音源の処理コールバックを計測"></a>
## 测量 VST3 参考乐器的处理回调

Windows x64 参考宿主测量了包含重叠音符和逐音符表情的 1,586 次 VST3 处理。共享 Debug CRT 分配、释放和进程 I/O 均为零。对照检测到分配和释放各 5 次，同步读取 1 次。测试也核对了 44.1 和 48 kHz 的 PCM。独立 DAW 音频线程内的测量仍待完成。

<a id="保存ノートとvst3イベントを受入前に照合"></a>
## 验收前将 VST3 事件与已保存的音符比对

VST3 事件记录可以与已保存音符及 WAV 绑定，报告音符起止位置、通道、力度或 Volume 的目标。Windows x64 的四组实际记录中，首个保存于第 0 帧的音符均在第 1 帧到达。分实例的波形通过检查，事件测试检测到这一帧偏差。

<a id="vst3のリアルタイム再生を書き出しと照合"></a>
## 比对 VST3 实时播放与导出

独立 Windows x64 DAW 以 48 kHz 播放四种配置。VST3 事件按工程位置比对后与导出一致，WASAPI 波形对齐后 PCM 完全一致。提前停止和发给第二个音符的 Poly Pressure 在实时播放中也重现。比较时核对时间、目标、数值和处理结果，并保留 VST3 处理模式及记录哈希。

<a id="vst3の受信記録で早期消音とプレッシャーの対象を確認"></a>
## 观察 VST3 输入的提前停止与力度目标

独立 DAW 在第 2400 帧发送第一个音符的 Note Off，并在第 3600 帧把 Poly Pressure 送给第二个音符。参考乐器对显式 ID 指定的音符应用线性增益。复测中 PCM 从第 3600 帧开始变化，系统也收到后续 Note Off。向第一个音符正确传递表情的宿主路径仍待验证。

<a id="vst3参照音源を読み込んで保存と再読込を検証"></a>
## 验证 VST3 参考乐器的加载、保存与重新打开

Windows 构建生成 VST3 乐器模块。参考宿主通过 VST3 事件列表发送同音高音符和逐音符 Volume，并比对 PCM。独立 DAW 中六种配置保存并重新打开后 PCM 前后一致。两个单实例方案检测到过早停止。拆分实例的对照与 VST3 独奏波形之和在容差内一致。

<a id="vst3のノートidと音量表現をportable-dspへ接続"></a>
## 将 VST3 音符 ID 和 Volume 表情接入 Portable DSP

新增参考示例，将 VST3 事件交给现有 Portable DSP 乐器。示例按 ID 区分同音高音符，并将单音符音量表情和独立停止与两个各自生成的 PCM 声部比较。Windows x64 在 44.1 和 48 kHz、257 帧和 509 帧块下通过。测试也验证了拒绝缺失或重复 ID、拒绝不受支持的表情，并在失败后保留音频和声部状态。

<a id="clap参照音源のコールバック内メモリーとioを検証"></a>
## 验证 CLAP 参考乐器回调的内存和 I/O

在 Windows x64 调试构建中测试了 48 kHz 的重叠音符，其中包含逐音符音量和取消。对照检测到模块分配和释放各 5 次，同步读取 1 次。599 次处理回调中，受测 CRT 分配、释放以及进程 I/O 均为零。重复处理的 PCM 一致。独立 DAW 回调中的测量仍待进行。

<a id="リアルタイムのclapノートを再生位置で照合"></a>
## 按播放位置比对实时 CLAP 音符

CLAP 秒时间轴让测试可以直接对照事件与已保存的音符位置，无需以首个 Note On 为基准。Windows x64 上四组 48 kHz 播放重现了离线的提前停止和表情目标错误，分实例的对照通过。对齐波形后，四组 WASAPI 进程录音均与离线 PCM 完全一致。

<a id="保存ノートとclap受信記録を受入試験で照合"></a>
## 在验收测试中比对保存的音符与 CLAP 接收记录

保存的音符和 WAV 的比对支持加入 CLAP 记录。结果以机器可读的方式报告每个乐器的时序、音符 ID、通道以及发声期间表情事件的目标。Windows x64 的实际记录检测到单实例过早停止和通道变化，分实例的对照通过。本次更新未增加公开 SDK API 或文件格式。

<a id="clap音源に届くノートidと消音位置を照合"></a>
## 验证 CLAP 音符 ID 与停止位置

在 Windows x64 的独立 DAW 中，重叠的两个 A4 送入同一实例时，第一个音符的 Note Off 和第二个音符的 Note On 都出现在第 2400 帧。即使保存时使用不同通道，四个事件也都采用通道 0。分开使用实例时，两个音符各持续 4800 帧。三组重新打开后导出的 PCM 都与关闭记录功能的构建完全一致。另一项测试中，保存于通道 0 的 Poly Pressure 被送给第二个音符的 CLAP ID。下一步是验证可同时保留重叠和逐音符表情的独立宿主路径。

<a id="保存したdawのノートと再読込後の出音を照合"></a>
## 核对 DAW 保存的音符与重新打开后的播放

一个独立 DAW 保存并重新打开了三种配置：同一通道、不同通道和不同实例。保存项目与重读观测的音符时序和通道一致。所测试的 MIDI 1.0 复音压力保留了通道和音高。保存记录未显示独立音符 ID，单一实例再次出现提前释音。

<a id="音源の保存と再読込をノートidとpcmで照合"></a>
## 通过音符 ID 和 PCM 核对乐器保存与恢复

已安装 SDK 的验收矩阵会在新进程中从 OSTFP 恢复 CLAP 乐器状态。原始与恢复后的 PCM、音符计划和外部预设均被保留，供 JavaScript 与原乐曲比对。如果同一通道上的 MIDI 1.0 无法指定其中一个音符，记录会报告事件和受影响的音符。

<a id="代替音声のディレイテンポ変更と素材オフセットを照合"></a>
## 核对备用音频的延迟、速度变化与媒体偏移

已安装 SDK 的验收矩阵新增三个用例。媒体偏移用例分别核对时间线、输入素材、保留素材和延迟补偿后图的帧区间。通过 Windows 媒体读取器验证的 PCM 也与此前 Transit 保存重读记录和 WASAPI 采集结果进行了核对。

<a id="配布sdkで代替音声と再生区間の拒否を照合"></a>
## 使用已安装的 SDK 验证备用音频和区间拒绝

验收测试加入了备用音频重渲染，以及对多出一个 tick 的播放区间的拒绝。已安装的 Python wheel 和 npm 包核对原始 OSTFP、报告、已保存的 WAV 和重渲染的 PCM。区间不符时返回原因，并确认未创建输出 WAV。

<a id="ostfp付随文書の受入記録を保存ファイルから再照合"></a>
## 使用保留的文件复核 OSTFP 附属文档验收记录

现在可以在不启动工具或宿主的情况下复核验收结果。移动记录后仍可检查请求、原始 OSTFP、附件、保存、重读和撤销结果。分发流程在单独的任务中复核三个平台的采集记录，并保存 JSON 结果。

<a id="ostfpの付随文書と同時編集を受入試験で再現"></a>
## 在验收测试中复现 OSTFP 附属文档编辑和并发保存

验收检查从发布的示例生成 OSTFP 测试包。JavaScript 和 Python 参考宿主验证保存、重新打开、撤销、保留附件以及并发保存后的拒绝。Python 帧式连接示例在启动工具前检查附属文档与选区。若建立连接期间保存了其他修订，宿主会在请求提案前停止。

<a id="音階編集とノート分割の提案前にostfpを照合"></a>
## 提交音阶和音符拆分提案前检查 OSTFP

共用 SDK API 可为力度编辑、音阶添加和音符拆分查询附属文档。存在启用的 Expression 时，参考宿主返回文档路径和原因。拆分时还会检查编辑前就能确定的限制，例如乐曲含有歌词。

<a id="ostfpの付随文書をostf-toolsの編集前に照合"></a>
## 在 OSTF Tools 编辑前检查 OSTFP 的附属文档

SDK 在编辑力度前检查依赖。JavaScript 与 Python 参考宿主使用相同请求处理包含简单 Production 路由和已绑定附件的 OSTFP，验证了保存与重读、附件字节保持不变，以及撤销后完整恢复原始包。存在启用的 Expression 时，预检会在请求编辑提案前返回成员路径及原因。十三项预检测试通过。两个参考宿主也已采用相同检查，会在联系工具之前停止并保持项目与撤销状态。

<a id="ostf-toolsの編集前に選択範囲と能力を照合"></a>
## 在 OSTF Tools 编辑前核对选区和能力

示例针对独立 Core 和只含乐谱的 OSTFP 校验选择时的工程 SHA-256、目标、提议修订版 1 和宿主能力。源文件变更、音符不存在或运行时撤回能力时，在请求提议前拒绝。示例复用参考宿主的输入生成和 SDK 请求编码，可在不修改工程字节的情况下检查请求哈希。

<a id="ホストの事前照会で共有モードのレート変換を判定"></a>
## 在宿主预检中判断共享模式采样率转换

预检分别给出图文档版本、C ABI 版本、客户端与混音采样率，以及实测音频块范围。要求保持采样率时，实测 44.1 kHz 到 48 kHz 的转换会被拒绝，48 kHz 客户端与 48 kHz 混音则满足该要求。缺少观测记录时返回待核验。宿主回调、离线渲染和原始字节保留继续独立评估。

<a id="既知pcmでwindows共有モードのレート変換を照合"></a>
## 用已知 PCM 核对 Windows 共享模式采样率转换

独立于 DAW 的 WASAPI 对照使用 48 kHz 默认混音，客户端和捕获均设为 48 kHz 或均为 44.1 kHz。48 kHz 的 96,000 帧完全一致。44.1 kHz 触发共享模式采样率转换，提交前的 PCM 一致，但捕获不同。两次试验的首处差异相同，已记录捕获和诊断哈希。DAW 自身选择的播放格式需另行测量。

<a id="441-khzの実再生で書き出しとの差を測定"></a>
## 测量 44.1 kHz 实际播放与导出的差异

将保存的 44.1 kHz 项目通过 MiniFuse 4 播放，将 WASAPI 捕获设为 44.1 kHz。捕获中断和时间戳错误均为零。按整数帧对齐后，最大绝对误差约为 0.00116，检查工具报告了播放差异。保存、撤销和重开后的离线一致性已另行验证。

<a id="独立dawの実再生を書き出しと照合"></a>
## 将独立 DAW 的播放与导出结果核对

直接打开转换后的 DAWproject，重开原生存档并选择 MiniFuse 4 作为输出。WASAPI 进程捕获与 48 kHz 立体声导出的 43,000 帧完全一致。对齐偏移一帧时校验失败。捕获中断和时间戳错误均为零。测量范围是进程的数字播放输出。

<a id="旧dawprojectのトラック参照を移し直接読み込みを検証"></a>
## 移动旧版 DAWproject 的轨道引用并验证直接导入

旧版档案把轨道引用放在 Clips 中，接收 DAW 无法解析该引用而遗漏片段。示例将引用移到父级 Lanes，同时保留音频和元数据。接收 DAW 可直接打开转换后的档案，移动、撤销和重开后的范围及导出均已核验。即便前一会话是 44.1 kHz，直接导入也会以 48 kHz 打开。

<a id="独立dawで代替音声を変換しundoと再読込を検証"></a>
## 在独立 DAW 中验证替代音频转换、撤销与重开

独立 DAW 将核验过的 48 kHz 素材导入 44.1 kHz 工程。起点保持为 0.25 秒，终点向上取整后保留 27,563 帧。保存前、撤销移动后以及重开工程后的导出完全一致，片段前后静音。示例核对双声道与保存的转换后素材，原始 OSTFP、DAWproject 和 WAV 的字节保持一致。

<a id="代替音声を441-khzの受信側で再生"></a>
## 在接收端用 44.1 kHz 播放替代音频

接收端打开 48 kHz 素材，并通过 Chrome 的 Web Audio 重采样到 44.1 kHz。片段起点保持为 0.25 秒，终点不足一帧的部分被舍弃。变换后和放置后的 27,562 帧完全一致，前后保持静音。48 kHz 路径也通过原有 PCM16 核对。替换素材后，接收端在播放前拒绝了该文件。

<a id="代替音声の長さを再読込したスコアと照合"></a>
## 将替代音频时长与重新打开的乐谱核对

直接使用已保存替代 WAV 时，也会校验 Source Tick 与音频帧的对应关系。若只修改速度，文档和素材哈希仍然有效，但保存的 WAV 长度已经不符，则拒绝导出。诊断记录替代项 ID、coverage 字段位置以及乐谱和素材的帧范围。JavaScript 侧从乐谱独立重算位置。

<a id="ノート単位の表現と音源の設定をostfpで引き継ぐ"></a>
## 通过 OSTFP 传递逐音符表情和音源设置

参考宿主播放重叠的同音高音符，仅对其中一个应用力度变化，并将增益 0.5 的状态保存到 OSTFP。另一个进程从乐谱重建事件并恢复原生 CLAP 音源。48 kHz 的 2080 帧及状态字节与保存前相同。试验拒绝了不同的音源 ID 和不支持的状态版本，并在打开音源前检测到被修改的素材。Python 与 JavaScript 均完成检查，原有 MIDI 音源路径也通过。

<a id="同音高ノートの強弱をwavで検証"></a>
## 通过 WAV 验证同音高音符的独立表情

新增 WAV 对比，从第 3600 帧开始仅衰减第一个音符。工具可检测保存后表情丢失、作用到两个音符或作用到错误音符。Windows C ABI 以 257 帧和 509 帧为块生成了完全相同的参考 WAV。独立 CLAP Validator 有 34 项通过、10 项跳过。在 DAW 中指定目标音符和保存重开仍需验证。

<a id="独立dawで同音高ノートの消音とプリセット復元を検証"></a>
## 在 Windows x64 DAW 的一个 CLAP 实例中播放两个重叠的 A4，先结束的音符使另一个也停止发声。分开 MIDI 通道后情况相同，重开项目和 WASAPI 进程播放采集也得到相同波形。使用两个实例时，输出与两份独奏波形之和的最大绝对误差为 7.46 × 10⁻⁹。将增益从 0.5 改为 0.75 后恢复原生预设，保存的状态字节和重开后的波形完全一致。其他宿主可使用新增的 WAV 检查工具。

在独立 DAW 验证重叠音符消音和预设恢复

<a id="独立dawでvst3サイドチェインとプリセットを復元"></a>
## 在独立 DAW 中恢复 VST3 侧链和预设

VST3 参考插件现可接受独立 DAW 请求的立体声主输入与输出以及单声道检测输入。也重新验证了原有单声道路由。重新打开原生工程以及撤销断开路由后，48 kHz 的全部 512 帧均与参考完全一致。先以增益 0.5 保存预设，再调至 0.75 并恢复预设。重新导出的波形与 WASAPI 进程播放均与预期波形完全一致。

<a id="vst3とclapで共有する検出音と比較用wavを追加"></a>
## 为 VST3 和 CLAP 添加共享检测信号与对照 WAV

同一个 OSTFP 现在可以生成 48 kHz 的单声道检测信号、两种格式各自的主输入和预期输出 WAV。已将全部 512 帧的文件与参考宿主的 PCM 核对。独立 DAW 的单模块扫描器发现了 VST3。Windows COM 字节序的 TUID 转换后与规范采用的类 ID 一致。错误类别已被拒绝，两种 SDK 均验证了辅助端口与主端口、单声道与立体声不匹配的情况。DAW 仍在扫描已安装的插件，尚未验证 VST3 的原生保存和重新打开。
