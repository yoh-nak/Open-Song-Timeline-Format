<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-003.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-003.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-003.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-003.md)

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

[全部记录](PROGRESS.md) · 201–300

<a id="2026-11-27--interchangeの型付き変換先"></a>
## 2026-11-27 — 交换的模型转换。

固定版 COMPLETE_MANUAL.md 的域登记和Interchange 第 3 节、Common 1.0 EntityRef 相结合。将地图和估计的转换点连接到现有类型分离栏,并检查核心的所有权条件和现有对象。在 stale unresolved 中,未解决转换点保持记录。单核心的Production/Audio参考返回未确定的指标,OSTFP 使用被绑定的Production实体解决。

TypeScript 源测试成功了 38 次。确认正常的核心转换先,错误的所有权ID,钢铁,生产背景无单一检查,并在包内拒绝。Python 没有时间。Python 和分布未被验证。接下来,检查固定Interchange的路由器配置和元位范围,而无需执行选项。

<a id="2026-11-27--interchange断片の保持とダイジェスト診断"></a>
## 2026-11-27 — 交换碎片的保留和诊断

固定版 COMPLETE_MANUAL.md 的 Interchange 段落 2 至 4 和 ostf-interchange-1.0.schema.json 的 Fragment 相匹配。兩個SDK的階段OSTFP Validator 報告資源 ID 和 Score Pass 關於缺乏連結。即使未宣布保留原件,独立宣言的不透明碎片的班特也需要束缚。stale状态的碎片保留,原件工作被忽视,碎片束缚缺乏,Manifest正确地检查了碎片内的宣言黑暗是否不同。

TypeScript 源测试成功了 38 次。Python 没有时间。Python、正式构建和所有符合标准未被验证。接下来,将 Interchange Binding 的模型转换点和扫描点视为固定 5.4.0 以区分存储和不解决的结果。

<a id="2026-11-27--固定540-interchangeの資源参照"></a>
## 2026-11-27 — 固定 5.4.0 Interchange 的资源参见

已查看固定版 COMPLETE_MANUAL.md 的Interchange 源和分区的描述以及 schema/ostf-interchange-1.0.schema.json。兩個SDK的單一核心將原資料記錄、宣言黑客和親参考相結合,並返回需要保留的資源ID。在 OSTFP Validator 的交换阶段中,使用现有 Manifest 测试确认的 coreResource 连接来解决保留对象的实际工作。单一模式不加载URI,检查声明。

TypeScript 源测试成功了 38 次。单一声明,无束缚拒绝,无束缚的同一班,确认到达Node的Core CLI的交换。Python 没有时间。Python 运行,正式构建,所有标准验证未进行。下面是固定 5.4.0 的直径不一致和Fragment 保持的例子,并遵守模型转换的规则。

<a id="2026-11-27--take-group検査のvalidator接続"></a>
## 2026-11-27 — Take Group 测试的 Validator 连接

单核心的CLI和固定 5.4.0 OSTFP的步骤验证器连接了现有Take Group测试。如果没有资源结构的可见性,则在Core中检查Take Group的识别、参考、选择、范围和Clip Choice的最高值为100000个。在 OSTFP 中,返回真正的Score护照。对于 Production 的 Audio Take Group 测试,请参见现有专用 API。以模型引用为中心的Core Resolve Bar 是用于试用版,固定 5.4.0 路线的流量范围与标准分开。

TypeScript 源测试成功完成了 38 次,并确认了未解决的 track 的 Score 通道和显示器。Node 源 CLI 以固定例子 02 和 04 到达take-groups。Python 没有时间。Python 和分布未被验证。接下来,我们将参阅固定版本的Interchange资源参考。

<a id="2026-11-27--単体core-validator-cli"></a>
## 2026-11-27 — 单一 Core Validator CLI

兩個SDK的ostf-validate --core 連接固定Core 5.4.0 的資源結構和Song 引用診斷。使用现有 reportVersion 1 和终止代码。单个结构中的 memberPath 是 null。如果参考未能解决,还会返回先收到的资源。OSTFP 模式通常以一个文件论点运行。

在 Node 24.19.0 的源 CLI 确认了固定案例02,未宣布的资源字段和未解决的歌曲参考组合,错误 JSON,缺点论点,OSTFP 固定案例04.Python 没有时间。Python 验证和分配构建未完成。接下来,将Core 的现有Take Group测试与模型参考测试连接到CLI包诊断。

<a id="2026-11-27--ostfp-validator-cli"></a>
## 2026-11-27 — OSTFP 验证器 CLI

在 SDK 中添加了ostf-validate。将固定 5.4.0 OSTFP 的步骤 SDK 结果安排为 reportVersion 1 的 JSON。终端代码0 没有诊断,1 是检测或包装检查错误,2 是论点、输入错误。默认上限为输入16 MiB、扩展64 MiB、1000会员,在阅读时也适用输入上限。

在 Node 24.19.0 中运行源CLI,确认固定案例04、假的ZIP、不存在的文件的JSON和终端代码、帮助和论点缺乏。Python 没有时间。Python 运行,分配的安装,正式构建未执行。接下来,提供单一的Core 5.4.0诊断,以相同的输出形式。

<a id="2026-11-27--ostfpの段階別validator"></a>
## 2026-11-27 — OSTFP的步骤Validator

固定 5.4.0 的 Manifest 1.4.0/Score 5.4.0 将 ZIP、Manifest 结构、实属、绑架和资源线的各个测试连接到 SDK 的公共入口。ZIP 一次阅读并保留已获得的旧ZIP Manifest。返回最初看到或获得错误的阶段,并未成功处理后续未进行的测试。现有个别诊断API也使用共享处理。

TypeScript 源测试成功了 38 次。虚假的ZIP,Manifest结构违规,Score数字不一致,资源线违规逐步确认。Python 没有时间。Python 运行、正式构建和所有标准的兼容性验证未进行。接下来,添加CLI以机械可读格式获得不同阶段的结果。

<a id="2026-11-27--manifestの同伴文書と束縛の条件診断"></a>
## 2026-11-27 — Manifest的伴侣文件和束缚条件诊断

固定 5.4.0 schema/ostf-package-manifest-1.4.schema.json 的路径和文档的 allOf 结合,并为 SDK 的结构诊断添加了角色、种族、版本、Score 版本的使用条件和伴随文件所需的束缚。标准设定上限的同伴文件的重复确定后第二件。5.4 在Manifest上排列了Generation 1.0.0,并确认了集体诊断的例子,在没有DSP文档的情况下宣布了DSP绑架。

TypeScript 源测试成功了 38 次。Python 没有时间。Python 运行,正式构建,所有 JSON Schema 验证未完成。接下来,将Manifest结构、会员参考和资源线检查报告的包与Validator连接。

<a id="2026-11-27--manifestのルートと文書記述子の構造診断"></a>
## 2026-11-27 — Manifest的路线和文档描述器的结构诊断

基于固定 5.4.0 schema/ostf-package-manifest-1.4.schema.json,添加了API,将路径、分数、伴随文件和资产和绑定的视图集成到两个SDK。将 Score 和 Production/Distributed 的组合结合起来。与传统的资产专用API共享 Manifest 版本选择和 ZIP 阅读。返回原始ZIP和Manifest,参考解决方案以正常的包装测试处理。

TypeScript 源测试成功了 38 次。空的标题、不同类型的甲状数据、缺少黑客的描述和与目标Score不匹配的Production版本与其他资产的观点相结合。Python 没有时间。Python 运行,正式构建,所有程序验证未完成。接下来,将添加到伴侣文件的family·role·version条款和附属文件的条件的诊断。

<a id="2026-11-27--manifestの素材束縛の構造診断"></a>
## 2026-11-27 — Manifest 资产 连接结构的诊断

固定 5.4.0 schema/ostf-package-manifest-1.4.schema.json 与 asset,binding,externalAsset 的共享定义,并添加了诊断API 到两个 SDK。将 ZIP 与上限进行测试,并在 manifest.json 中将 Manifest 1.4.0 的资产和连接结构视图集成到显示器中。参照先未解决的输入也可以获得所见和前ZIP·Manifest。除了结构诊断之外,通常在API中与参考和黑客相结合。

TypeScript 的 38 個來源測試成功。确认了正常的描述和附加密钥、虚假值和必需品缺陷的描述的诊断。Python、正式构建和所有方案的验证未完成。接下来,将结构诊断扩展到Manifest的路线和Score·伴随文件描述。

<a id="2026-11-27--productionの素材行の構造診断"></a>
## 2026-11-27 — 生产的资产线结构诊断

固定 5.4.0 schema/ostf-production-session-0.7.schema.json 沿 $defs.asset,id,sha256 扩展了 OSTFP 资源 Validator 为 SDK 两者。在 Production 0.7.0 的 Asset 行中,诊断必需品、音源专用品、全数范围和额外的字段。在固定例04的衍生例中,通过文档通道和JSON Pointer报告了音源线的额外字段和非音源频道项目的混合,以便解决现有资产束缚。

TypeScript 的 38 個來源測試成功。没有 Python 运行时间,没有 Python 运行、型测试、正式构建和所有架构验证。接下来,Manifest 自己对资产·束縛描述的结构诊断。

<a id="2026-11-27--入れ子の資源構造診断"></a>
## 2026-11-27 — 入子资源结构诊断

两个 SDK 已按 5.4.0 的 schema/ostf-reproducibility-1.0.schema.json 中的 $defs.DecodedAudio 及 schema/ostf-common-1.0.schema.json 中的 $defs.Extensions 扩展。对 decodedAudio 检查必需信息、上下限、通道值与采样约定。对 extensions 检查命名空间和各项的 version、data，并保留 data 中的任意字段。固定示例 09、10 的派生用例验证越界、必需字段、命名空间、诊断指针及原始 ZIP 保留。

TypeScript 的 38 個來源測試成功。没有 Python 运行时间,没有 Python 运行、型测试、正式构建和所有架构验证。接下来,将Production 0.7的资产描述与固定方案相结合,并将其添加到诊断中。

<a id="2026-11-27--reproducibilityとgenerative-musicの資源構造診断"></a>
## 2026-11-27 — Reproducibility 和 Generative Music 的资源结构诊断

固定 5.4.0 schema/ostf-reproducibility-1.0.schema.json 和 schema/ostf-generative-music-1.1.schema.json 的 $defs.Resource 相匹配。两SDK的OSTFP资源诊断添加了种族允许字段和种类,空白描述,重生可靠性依赖ID序列,一代的snapshot-项目媒体类型的限制。固定案例09和10以及未宣言字段和空白描述等衍生案例,与诊断和元ZIP保持相匹配。decodedAudio 和 extensions 被测试到对象类型,内部字段在下一个工作中添加。

TypeScript 源测试已成功 38 次。没有 Python 运行时间,没有 Python 运行、型测试、正式构建和所有架构验证。

<a id="2026-11-27--musical-expressionの資源構造診断"></a>
## 2026-11-27 — 音乐表达的资源结构诊断

固定 5.4.0 schema/ostf-musical-expression-1.0.schema.json 的 $defs.Resource 相结合,并将 OSTFP 资源结构 Validator 扩展到 Music Expression 1.0.0。DSP 与列表值不同,所以使用种族别的资源品种。固定案例03和附加未宣布名称和类型违规描述到地图资源线的衍生案例,确认了诊断和前ZIP保持。

TypeScript 在 node --experimental-transform-types tools/check_typescript_sdk_source.mjs 中取得了36次成功。没有 Python 运行时间,没有 Python 运行、型测试、正式构建和所有架构验证。接下来,我们将对Reproducibility和Generative Music的固定资源线进行比较。

<a id="2026-11-27--portable-dspの資源構造診断"></a>
## 2026-11-27 — Portable DSP 的资源结构诊断

核对了 5.4.0 的 schema/ostf-portable-dsp-1.0.schema.json 中的 $defs.Resource 与 Common 1.0 的 Id、Sha256，并在 TypeScript 和 Python 中加入 OSTFP 资源结构诊断 API，覆盖 Score 和 Portable DSP 1.0.0。使用固定示例 04 及其派生用例进行检查，后者的 DSP 资源行含多余的 name 和类型错误的 description。更新 ZIP 与描述符摘要后，核对了成员路径、诊断指针及原始 ZIP 的保留情况。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs 有 35 個成功的項目。没有 Python 运行时间,没有 Python 测试、正式构建和所有程序验证。接下来,根据Musical Expression 1.0.0 的资源定义添加到对象中。

<a id="2026-11-27--ostfpのscore資源行診断"></a>
## 2026-11-27 — OSTFP的Score资源线诊断

基于固定Manifest 1.4.0 的 docs/PACKAGE_AND_MIGRATION.md 第 1 至 3 节和固定Core 5.4.0 的 schema/ostf-5.4.0.schema.json 的 $defs.resource,并添加了 API 适用于 OSTFP 的 Score 成员的资源行Validator。诊断包括Manifest指定的实行路径、JSON Pointer和规则名称。保持原始ZIP和Score的完整工作结果。如果正常的包装测试失败,则会像往常一样出现错误。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs 有 34 個成功的項目。没有 Python 运行时间,没有 Python 测试、正式构建和所有程序验证。接下来,将伴侣文件的资源行计划结合起来,并将诊断扩展到每个版本和族间。

<a id="2026-11-27--core資源行の構造validator"></a>
## 2026-11-27 — 核心资源线结构Validator

固定 5.4.0 schema/ostf-5.4.0.schema.json 的 $defs.resource、id 和sha256 反映在 TypeScript/Python 的专用 Validator 中。检查未知的字段、必需字段、类型、列表值和格式,并返回 JSON Pointer 和规则名称。以前的工作保持在核心测试结果,继续现有有限阅读行为。两种语言都添加了正常行、额外的字段、滑动的指标、缺席和完整的字段保持的回归例。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs 有 33 個成功的項目。Python 没有运行时间,Python 运行,正式构建,所有程序验证未进行。接下来,在OSTFP的Validator中添加Score的会员护照并收集相同的观点。

<a id="2026-11-27--manifestの文書単位の素材束縛"></a>
## 2026-11-27 — Manifest的文件单元的资产束缚

固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md 第 3 节 和 schema/ostf-5.4.0.schema.json 的 $defs.resource 参见。在固定案例04的衍生例中,Core和DSP宣布与相同资源ID不同的URI,并将其绑在同一资产的两个SDK测试中添加。拒绝重复相同的密钥和与其他资产的不一致。TypeScript 的 32 個來源測試和帳簿的参考確認成功。Python、正式构建和架构验证尚未进行。

在创建衍生例子时,发现未包含在关闭的核心资源计划中的byteLength 和 mediaType 可以接受限制包装测试,并将其排除在原例中。接下来,在Validator中保持旧工作后报告此结构差异。

<a id="2026-11-27--manifestの従属ダイジェスト更新"></a>
## 2026-11-27 — 宣言的忠诚迪士斯特更新

固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md 第 1 至 3 节 符合符合性记录的 Manifest 1.4.0。修正了在 TypeScript 的OSTFP 编辑准备中缺少的日程表的初步化。在固定案例04中,确认 example.json 被报告为需要评论,并在明确排除该文件的验证衍生包中,将Score、Production、DSP、Manifest 链、出力 ZIP 长、资产 比特的保留与预见和结果相结合。Python 也采用了相同的测试。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs 有 31 個成功的項目。在 node tools/check_conformance_inventory.mjs 中查看 19 个家庭的参考。Python 没有时间。Python 测试、正式构建和计划验证未进行。接下来,根据第3节,我们将探讨共享相同资产比特的多份文件的束缚和模糊和不一致的联系。

<a id="2026-11-27--efficient-exchange-の保存済みチャンク復元"></a>
## 2026-11-27 — 恢复 Efficient Exchange 的存储支票

按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md 第 6 节,在 TypeScript 和 Python 中发布了保存的 blobRequest 和 blobChunk 的完整字段重新检查的 API。范围和哈什的合并将重新利用现有测试。一般案例拒绝对不同要求的回应,经过重新审查正确答案后,根据缺陷范围确定整体。应用程序的存储时间和存储程序在API参考和SDK指南中列出。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs 的 30 个成功。Python 运行时间无法使用,Python 测试和正式构建计划验证未进行。在恢复测试中使用了复制的字体。通过磁盘进行测试和重新启动过程的实验将是未来对象。接下来,将Manifest的参考和束缚有关的继承规则以节单位合并,并确认如果转换参考元的继承日志更新。

<a id="2026-11-27--54規範の適合性台帳とチャンク転送の再開"></a>
## 2026-11-27 — 5.4 符合规则的登记簿和查克转让重新启动

在 registry/conformance-inventory.json 中,有 19 个家庭记录了固定 5.4.0 标准文件、现有 SDK 测试的位置以及将来具体化的证据。Efficient Exchange 1.0.0 符合固定版本 docs/EFFICIENT_EXCHANGE.md 第 6 节。sdk/fixtures/efficient-blob-cases.json 和 SDK 的两个字符操作测试,仅在测试的初端和终端范围内拒绝,并添加了在中间范围到达后重新使用现有范围的情况。

在 node tools/check_conformance_inventory.mjs 中,确认了固定ZIP和19个参考。node --experimental-transform-types tools/check_typescript_sdk_source.mjs 有 30 个成功的工具。Python 运行时间不适用,Python 测试、正式构建和计划验证未进行。接下来,将保留的请求和答案的完整工作在另一个会议上重新审查的案例,并将继承的参考规则的节点单位进行调整。6.0的正式规则和SDK的公开范围已确定。

<a id="2026-11-27--m5の54逆投影の共通成果物照合"></a>
## 2026-11-27 — M5 5.4 逆投影的共用成果

- 共通的interop数据添加了固定例03至05的5.4逆投影ZIP的完整字符识别器和旧ZIP保存的历史ID。与原 5.4 资产的比率相匹配,在两个 SDK 的测试中也比较。如果替代Render的候选人被逆向 5.4 的标识符和重新发布的Render ID 也固定了。
- 在 Node v24.19.0 中,有 30 個通過。固定案例的资产保留和重新发行Render的前候选人ZIP的合并确认。每个ZIP的测试限制为2000万个字符,100个成员。Python、型测试、AJV 未完成。
- 接下来,从对象有限的验证进行发布审查,并明确符合未确定的标准项目的适当性确认。正式发布的准备仍在继续。

<a id="2026-11-27--m5の試作移行採用の共通成果物"></a>
## 2026-11-27 — M5的试验转移和采购的共同成果

- sdk/fixtures/draft-interop-cases.json 添加了固定 5.4 例 03 至 05 的原始 ZIP 和转换结果的完整字符识别器。相同的成果在两SDK中相匹配。添加了两个小型试用ZIP,包括单笔记更新、单delta输出交换和全位固定要求、结果和背景。
- 在 Node v24.19.0 中,有 30 個通過。保留前ZIP的历史,转移ZIP的标识符,替代Render的招聘接收记录,重新测试,与旧标准的竞争和保存工作一致。固定音频是每个框的试用作用PCM,而不是音频验证输入。Python 的同一测试、类型测试和AJV 未进行。
- 接下来,将对 5.4 的逆投影结果的共识扩展,并在发布审计中添加了对照上限和未验证条件。正式发布的准备仍在继续。

<a id="2026-11-27--正式版準備の検証範囲とソーステストの再現"></a>
## 2026-11-27 — 正式版本准备的验证范围和源测试重复

- 公开政策和现状,标准、TypeScript、Python、兼容性、Studio 集成,并记录未完成的条件在公开政策中。手工交付的TypeScript的源解决设置,在存储库内进行验证命令。
- 在 Node v24.19.0 中,有 29 個通過。固定TypeScript编辑器、Python、AJV 2020 无法在此环境中使用,并且构建其他语言和所有方案的兼容性未被验证。正式释放的判决尚未到达。
- 接下来,我们将安排原始转移和替代Render采用的共同验证数据,并在运行时间可用的环境中进行类型测试、Python和AJV。

<a id="2026-11-27--m5の代替render付き候補の明示採用"></a>
## 2026-11-27 — M5的替代Render与候选人明确招聘

- 在两SDK中,添加了明确采用合并的单一Render交换候选人的API。共享现有检查点更新,并将新旧的Render ID列入接收记录中。如果以前的ZIP与当前的ZIP不同,则将返回竞争。
- 在 Node v24.19.0 中,有 29 個通過。在 SQLite 中保存了招聘和接收记录,并确保同一ID的重新审查、旧候选人竞赛、范围之外的候选人保存状态不会发生变化。Python 未进行测试。
- 接下来,将符合官方版本的条件和试用文件和SDK的实施范围,并实施高优先级兼容性缺陷。正式发布的准备仍在继续。

<a id="2026-11-27--m5の代替renderでのexpressiondsp再束縛照合"></a>
## 2026-11-27 — M5的替代Render中的Expression、DSP重新连接

- 在SDK中,对于候选人Expression、Portable DSP,包括替代Render,重演更新后Score和Production的Pin变更。在照合中,将重复的文件的完整工作标识与实际候选人进行比较,报告和替代日历的文件将交给不同的项目。
- 在 Node v24.19.0 中,有 29 個通過。确认了包括两份文件在内的候选人的正确重新绑定和拒绝无关的Expression ID更改。Python 和音频验证没有进行。
- 接下来,将与现有接收记录和对旧的竞争判断连接一个明确采用替代Render候选人API。正式发布的准备仍在继续。

<a id="2026-11-27--m5の代替renderのパッケージ差分照合"></a>
## 2026-11-27 — M5的替代Render包装差异

- 兩個 SDK 將生成要求和結果的完整字符、範圍內的 Notes 更新、單一 Render 交換相同。将新输出资产、源、连接添加一个,旧资产和现有成员保持。Production 和 Manifest 允许有限的参考更新。
- 在 Node v24.19.0 中,有 29 個通過。独立供应的新delta输出,并确认拒绝编辑无关的Production.notes的候选人正确重新绑定。Python 和音频验证没有进行。
- 接下来,我们将添加对Expression和DSP影响的黑客更新,并考虑与明确采用的连接条件。正式发布的准备仍在继续。

<a id="2026-11-27--m5の供給済み代替renderの束縛照合"></a>
## 2026-11-27 — M5 供應的替代 Render 連結照

- 兩個SDK分開供應的試用OSTFP的替代Render照相API添加。新Score的完整字符,同一生产路径,计划、输入点、目标区域、现有和不重的Render ID、另一个输出资产和字符。适用于每个 ZIP 不同的上限,并返回参考新旧成果的标识符。
- 在 Node v24.19.0 中,有 29 個通過。确认拒绝重新使用新的delta 输出、错误的分数和旧的输出资产。Python 和音频验证没有进行。
- 接下来,我们将制定Render交换可以改变整个包装的程度,并将历史和所有影响限制相结合。正式发布的准备仍在继续。

<a id="2026-11-27--m5のnote候補の保存render依存検査"></a>
## 2026-11-27 — M5的Note候选人保存Render依赖测试

- 兩個 SDK 都添加了一個 API 提前列出保存 Render 的舊 pin 將不適用於改變項目Score。返回 Render ID、Production 的位置、新旧的Score 的黑客、旧的输出资产的标识符,并保留原来的ZIP。候选人Writer使用相同的测试,拒绝以对象的Render名称对不起的重新绑定。
- 在 Node v24.19.0 中,有 29 個通過。确认了相同的分数,笔记变更,旧的delta输出资产的完整字符识别器,候选人Writer拒绝。Python、型测试和音频验证未进行。
- 接下来,我们将考虑对新Score的Render和出力资产明确提供的合同,并与资产所有者确定合约条件。正式发布的准备仍在继续。

<a id="2026-11-27--m5のnote候補における同梱証拠の再発行"></a>
## 2026-11-27 — M5的Note候选人同包证书重新发行

- 在两SDK中,Note 更新候选人的生成和重复性证据将以明确指定的新 ID 重新发布。保持文件的角色和路径,并在更改后针对Manifest射影。候选人会拒绝重复使用原始ID、添加或删除笔记的重新发布、对象射影不一致。
- 在 Node v24.19.0 中,有 29 個通過。两份文件的重新发布,新的ID的必备性,重复性无知,变更后Score的pin,独立合并确认。Python 和类型测试未进行。
- 接下来,我们将检查与保存Audio Model Render一起的候选人的历史和重复使用条件。正式发布的准备仍在继续。

<a id="2026-11-27--m5のnote候補におけるpreparedセッション再束縛"></a>
## 2026-11-27 — M5的Note候选人预备会议重新绑架

- 兩個SDK的候選人Writer和範圍測試,使準備會議可以重新連結到Note改變後的Score。保持会议ID、授权人、计划、Visit、Score文件、修改ID和Visit位置。在 Writer 和 Validator 中使用相同的重新绑架处理。
- 在 Node v24.19.0 中,有 29 個通過。新Score的正确工作标识符和单独开放,但原始和授权者确认不同候选人的拒绝。Python 和类型测试未进行。
- 接下来,将同包的试验证件重新发行新ID的条件,并制定改变后对象的独立合并。正式发布的准备仍在继续。

<a id="2026-11-27--m5の作成済み候補と採用の接続"></a>
## 2026-11-27 — M5 已创建的候选人和招聘连接

- 兩個SDK的候選人會發現試驗證據、會議、保存Render報告,並且明確拒絕與文書通道相同。添加了现有招聘合同创建的候选人,使用Context和Outcome的例子。
- 在 Node v24.19.0 中,有 29 個通過。与 Production、Expression、DSP 的候选人采用SQLite,同一ID的重新审查,基于旧的不同ID的拒绝,保存字符一致,同包证据的拒绝确认。Python 的兼容性测试和类型测试未进行。
- 接下来,将不符合依赖证据一类处理,并确定保持候选人和招聘的写入范围的重新发布条件。正式发布的准备仍在继续。

<a id="2026-11-27--m5のnote変更候補の作成と再束縛"></a>
## 2026-11-27 — M5的笔记变更候选人创建和重新绑定

- 通过SDK,可以从现有生成要求和变案Score创建试用OSTFP候选人。首先处理生产,并重新绑定参考得分和生产的Expression DSP。资产和其他成员的工作保持。发行 Context 和 Outcome 并只返回已通过现有写入范围测试的候选人。
- 在 Node v24.19.0 中,有 29 個通過。与 Production、Expression、DSP 一起重新绑定候选人,并通过另一个考试呼吁确认了候选人的完整工作身份。Python 和类型测试未进行。
- 接下来,将创建的候选人与招聘合同联系起来,确认原项目是否旧或依赖证据无法投影的拒绝。正式发布的准备仍在继续。

<a id="2026-11-27--m5の生成候補のnote境界と素材束縛検査"></a>
## 2026-11-27 — M5的生成候选人笔记界限和资产绑定测试

- 共通确认数据中添加了笔记区和Production之间的重新连接。开始和终端相匹配的笔记变更和正确的Score pin更新接受,否认如果其中一个被删除1 Tick。Production 拒绝本文的无关的变更,以及替换资产的相关黑客的候选人。
- 在 Node v24.19.0 中,有 29 個通過。使用 Python 的相同数据的测试未进行。类型检查也没有进行。SDK的判决程序这一次没有改变。
- 接下来,我们将通过SDK确认包括Expression和Portable DSP在内的候选人的重新绑定,并继续确保可测试的候选人产生的路径。正式发布的准备仍在继续。

<a id="2026-11-27--m5の生成要求の境界と成果物鮮度"></a>
## 2026-11-27 — M5的生產需求界限與成果新鮮度

- 在两SDK中添加了共同的JSON确认数据。安全整数上限直前1 Tick的要求,终端超越,空区间,非完整数、虚假值的Tick,要求终端空白导致结果的亮度不一致。TypeScript 要求将 Reader 与 Python 相结合,并将无数 Tick 在线上分类为结构错误。
- 在 Node v24.19.0 中,有 29 個通過。Python 的共同验证已创建并未运行。类型检查也没有进行。
- 接下来,将相同的共同确认扩展到Note的区域界限和同包文件和资产的重新绑定。正式发布的准备仍在继续。

<a id="2026-11-27--m5の外部証拠生成要求結果のスキーマ整合"></a>
## 2026-11-27 — M5的外部证据、生成要求、结果计划整合

- 试验的外部证据、生成要求、结果共通了ID和成果的束缚形式。生成要求的指示和TrackId限制在两个SDK一样不包含孤立的字符串的字符列。添加了 SDK 发行文件和拒绝例子到 Schema 验证工具。
- 从固定文件中产生了17个图表,并在Node中确认了Unicode界限和验证工具的图表。TypeScript 已通过 29 次测试。支持平面绘画和孤立萨洛门的处理确认。AJV、Python 和类型测试未进行。
- 接下来,将生产要求的写入范围和成果的清晰度与两SDK的共同确认数据相匹配。正式发布的准备仍在继续。

<a id="2026-11-27--m5の試作idバイト識別子の境界"></a>
## 2026-11-27 — M5的试用ID、工作识别器的界限

- 在 Manifest、历史、会议和证据的试验计划中,分享了ID、SHA-256、Bit Manager的定义。资产尺寸允许零,历史和证据的完整工作标识符要求正长度。试用Manifest和历史通道反映了Reader的空部分、点部分和禁止字母的限制。
- 從固定 5.4 資料中生成 17 個計劃,並在 Node 中檢查了路線界限和尺寸定義的参照。TypeScript 测试通过了 29 个字符,确认了 128 个字符和 129 个字符的 ID 处理。AJV、Python 和类型测试未进行。
- 接下来,我们将通过试用外部证据和生成结果的例子来检查图表和阅读器的一致性。正式发布的准备仍在继续。

<a id="2026-11-27--m5の試作証拠subjectスキーマの整合"></a>
## 2026-11-27 — M5的试验证据subject 计划的整合

- 试用包装证据的对象应用试用Manifest结构,并添加了条件,以排除文件描述,包括试用证据本身。Reader 繼續與從真正的 Manifest 獲得的射影相一致。添加了 SDK 创建的证据和会议和拒绝例子。
- 从固定输入中产生了17个图表,确认了参考和自我参考拒绝条件。在 Node v24.19.0 中,有 29 個通過。确认,读者拒绝了包括自己的描述的证据和非零修正的准备状态。AJV、Python 和类型测试未进行。
- 接下来,将文件ID和工作识别器的边界与Manifest、会议和证据相匹配。正式发布的准备仍在继续。

<a id="2026-11-27--m5の試作manifestスキーマとreaderの整合"></a>
## 2026-11-27 — M5 试用Manifest 和 Reader 的集成

- 基于固定 5.4.0 的 Manifest 计划的试用版,仅限于 Reader 认可的四种资产束缚。每个活跃的六个角色有1个。要求 Production、Expression、DSP 的资产相关文件。標準 5.4 計劃沒有改變。
- 从固定输入中产生了17个计划,并在Node中确认了4种束缚、6种单数限制、3种所有权文件条件。TypeScript 的源测试已通过 29 次。由于 AJV 2020 不存在于环境中,现有验证工具中添加的拒绝案例在 AJV 中未执行。Python 和类型测试也没有进行。
- 接下来,使用试验会议和证据文件的原例和反例,继续符合生成方案和读者条件。正式发布的准备仍在继续。

<a id="2026-11-27--m5の証拠保全付き逆投影の照合と生成再発行"></a>
## 2026-11-27 — M5的证据保留与逆投影的合并和生成重新发行

- 兩個SDK的Render 個別、一連合和準備會議,讓證據保留上限指定。Render 附件中,可以使用独立指定的参与者表。
- 在 Node v24.19.0 中,有 29 個通過。保留的双重合并、旧证据的完整字符保留、新Generative Music 1.1文档的合并与activeContext的一致性。Python 和类型测试未进行。
- 接下来,将6.0试用包的图表和阅读器合并,并在正式版本中扩大合适范围。正式发布的准备仍在继续。

<a id="2026-11-27--m5の試作証拠を保全する54逆投影"></a>
## 2026-11-27 — M5的试验证据保留 5.4 逆投影

- 兩個SDK 顯示的位限內的試用生產和重演性證據,可轉移到保留用途的結果,以便將其重新投影到 5.4 。保留元ZIP,每个证据的字符,标识符和元Manifest位置在结果。如果没有保留,则拒绝。5.4 的外部出身史也可按同一指定匹配。
- 在 Node v24.19.0 中,有 29 個通過。两份文件的保留,从出力ZIP中排除,与准备会议的结合,1位因缺乏而拒绝,外部历史的重复确认。Python 和类型测试未进行。
- 接下来,我们还将与Render和准备会议的独立合并API交付保留指标,并将5.4的生成背景重新发布结合起来。正式发布的准备仍在继续。

<a id="2026-11-27--m5の既存54生成コンテキストの独立検査"></a>
## 2026-11-27 — M5的现有 5.4 生成背景的独立测试

- 将 ActiveContext Validator 添加到两个 SDK。解决 Context 和 Snapshot-project 资源,在单独的顶端打开 ZIP 并将父母的 Score、Production、Expression、DSP 与 Asset 连接进行比较。返回 JSON Pointer 文件通道和问题参考诊断。
- 在 Node v24.19.0 中,有 29 個通過。一致、没有生成文档、无限资源、旧的Score pin、不存在的activeContextId 已验证。Python 和类型测试未进行。
- 接下来,将通过一个转换路径安全地处理试验证据的明确保留和新 5.4 证据的发行。正式发布的准备仍在继续。

<a id="2026-11-27--m5の54生成コンテキストの同梱"></a>
## 2026-11-27 — M5的 5.4 生成背景相同包装

- 兩個SDK都加入了 5.4 親OSTFP 的獨立音樂滑板 ZIP 和新增的Generative Music 1.1 文档的路徑。将父母和Snapshot的音乐文件和资产连接,并将文件、资产和generationResource连接添加到Manifest。重新阅读后,解决束缚,重新调整音乐状态。
- 在 Node v24.19.0 中,有 29 個通過。Snapshot ZIP和Production的完整工作,旧音乐状态,通道冲突,现有制作文件的拒绝确认。Python、型号测试和所有图表验证都没有进行。
- 接下来,添加一个独立的activeContext Validator 针对现有 5.4 OSTFP。正式发布的准备仍在继续。

<a id="2026-11-27--m5の54生成コンテキストの新規発行"></a>
## 2026-11-27 — M5 5.4 生成背景的新发布

- 按照固定 5.4.0 的Generative Music 1.1 发行外部背景,以 ZIP 音乐状态为未经历史的两个 SDK。分辨分数、任何生产、完整的ZIP。对象是Score、Production、Expression、Portable DSP的封闭范围,拒绝无限制的资源和不属于资产。
- 在 Node v24.19.0 中,有 29 個通過。确认了识别,完整的ZIP保持,固定例10的生成历史拒绝,输出最高限度。Python、型测试和所有架构兼容性尚未进行。
- 接下来,将独立的SnapshotZIP与父母OSTFP连接的明确同包路线实施,并在Reader中调整音乐状态。正式发布的准备仍在继续。

<a id="2026-11-27--m5の54逆投影の外部来歴文書"></a>
## 2026-11-27 — M5 5.4 逆投影的外部历史文件

- 按照固定 5.4.0 的 Reproducibility 1.0,在两SDK 中重复反射并将所有会员结合起来后,将原始 ZIP 和 5.4 ZIP 的 ID 和依赖关系,以及 5.4 Score 的 PIN 记录到外部文档中。透露URI,不发出执行、观察或重复性声明。
- 在 Node v24.19.0 中,有 29 個通過。文件的版本,Score和ZIP的识别符号,参与者表的不一致性,输出最高限度确认。Python、型测试和所有架构兼容性尚未进行。
- 接下来,按照Generative Music 1.1的Context和snapshot-project,实现了新的生成背景发布,而不会承担旧要求或候选人。正式发布的准备仍在继续。

<a id="2026-11-27--m5の54準備済みセッションの独立照合"></a>
## 2026-11-27 — M5 5.4 已准备的座位的独立照明

- 在两个SDK中,呼叫方指定的原始试用ZIP和参与者表重新执行反射,并将5.4 ZIP的所有成员与Manifest相匹配。结果将返回 ZIP、两次会议文件、5.4 Score ID 和旧Visit 的起点位置。
- 在 Node v24.19.0 中,有 29 個通過。负责Track的不同参与者表拒绝,并确认了准备1个会议和保存2个Render的混合包。Python、型测试和所有图表验证都没有进行。
- 接下来,请参见固定 5.4 的Generative Music 1.1 和 Reproducibility 1.0,并安排发布新证据的条件,以便在投影后状态。正式发布的准备仍在继续。

<a id="2026-11-27--m5のdistributed-07の54-ostfp同梱"></a>
## 2026-11-27 — M5 分布 0.7 的 5.4 OSTFP 同行包装

- 兩個SDK的逆投準備的會議的明顯重新發行添加。使用指定的参与者,将新版本的文件存储在旧文件的同一路径上。更新 Manifest 家庭、版本和 SHA-256 并在 5.4 Reader 中重新审查投影后的分数和束缚。前 ZIP 和 Visit 开始位置保持在结果中。
- 在 Node v24.19.0 中,有 29 個通過。确认了 Manifest 宣言、文档黑客、Reader 重新阅读、没有明确输入的拒绝以及试验证据阻碍的原因。Python、型测试和所有图表验证都没有进行。
- 接下来,使用原始ZIP和指定参与者表,独立合并准备的SnapShot的逆拍。Render 和 會議的包裝也適用。正式发布的准备仍在继续。

<a id="2026-11-27--m5のdistributed-07-prepared再発行"></a>
## 2026-11-27 — M5 分布 0.7 准备重新发布

- 固定 5.4.0 schema/ostf-distributed-session-0.7.schema.json 的 snapshot、participant、position 查看并添加了两个 SDK 的独立预备的 snapshot 创建。呼叫方指定参与者和负责Track。试验权限者和有限计划,投影后Score的完整工作。时钟信息不会产生,Visit 开始信息和原始 ZIP 文件识别器将保留在 API 结果中。
- 在 Node v24.19.0 中,有 29 個通過。已确认发行文件的项目、Visit位置、Score byte不一致、缺权人和未知的Track拒绝。Python、型号测试和所有图表验证都没有进行。
- 接下来,将明确重新发布的文件纳入 5.4 OSTFP 的逆投影中,并检查Manifest 连接和重新阅读。正式发布的准备仍在继续。

<a id="2026-11-27--m5の変換不能な同梱文書の保全"></a>
## 2026-11-27 — M5 不可转换的同包文件保留

- 兩個 SDK 都添加了無法轉換為 5.4 的同包文件的抽出 API。返回原始ZIP和文件的每个完整的字符识别,文件字符,阻碍原因。除此之外,还适用于提取文件的总工作限制。
- 在 Node v24.19.0 中,有 29 個通過。3 文件的顺序和完整的字符,标识符,副本的独立性,最高限度仅超过1字符,确认没有相关文件的情况。Python 和类型测试未进行。
- 接下来是固定分布式 0.7 图表,并确认从准备状态的旧版本的扫描截图明确重新发布的手表和参与者的输入。正式发布的准备仍在继续。

<a id="2026-11-27--m5の54同梱文書の事前検査"></a>
## 2026-11-27 — M5 5.4 同包文件的预检查

- 在两SDK中,对试验的分布式会议、生成证据和可再生性证据,将角色、版本、会员通道、Manifest上位置的转换阻碍原因总结并返回。逆投影作家也使用相同的诊断。
- 在 Node v24.19.0 中,有 29 個通過。三种文件在同一输入的诊断和Writer拒绝,未对文档的输入确认。Python 和类型测试未进行。
- 接下来,将实施以元ZIP成员的身份标记保存的提取结果,将无法重新发行到活跃旧版文件。正式发布的准备仍在继续。

<a id="2026-11-27--m5のrender逆投影の一括照合"></a>
## 2026-11-27 — M5的Render 逆投影

- 兩個SDK,使用一個原型試用ZIP檢查有投影歷史的多種Render。收集每個歷史的診斷,包裝的逆投影和成員相遇最多一次。如果整个包装中有差异,则不认同。
- 在 Node v24.19.0 中,我们检查了多个Render 和 PCM 相替的案例,并将 Production Manifest 的黑客集成在一起。5.4 Audio Model Validator 已发现未被检测的替代品。Python 和音频验证没有进行。
- 接下来,安排可以将试验证书和会议转换为5.4的条件,并在无法转换的情况下以文档单元返回理由。正式发布的准备仍在继续。

<a id="2026-11-27--m5のrender逆投影の独立照合"></a>
## 2026-11-27 — M5的Render逆投影独立视图

- 兩個SDK都加入了指定的Render的相容API。首先检查原来的试用ZIP的SHA-256和长度,然后重新执行反射。5.4 方不依赖 ZIP 的存储顺序,并将所有会员和Manifest 的完整工作标识符合并。如果有差异,将返回第一条不一致的路径。
- Node v24.19.0 的 29 個轉型通過。正確的根據,另一個元ZIP,會員排序,投影後Manifest改變確認。Python、型测试和音频验证未进行。
- 接下来,将扩展到多个Render的合并诊断,并确认在Manifest中更新了黑客的资产交换。正式发布的准备仍在继续。

<a id="2026-11-27--m5の保存renderの54逆投影"></a>
## 2026-11-27 — M5 保存 Render 的 5.4 逆投影

- 固定 5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 跟随,将准备保存的 Render 重新连接到 5.4 Score。设置新的 ID 和 stored-output-only,并将资产保持在完整的位数。接收史以精确的试用ZIP识别和Render参见表达。已知的旧历史留在前ZIP,未知的Render扩展被拒绝。
- Node v24.19.0 的 29 個轉型通過。Score 编辑的 Render 逆投影, 5.4 Score 的 pin, 资产的完整字段, 5.4 Audio Model Validator 的结果确认。Python 和音频验证没有进行。
- 接下来,使用从呼叫侧交付的试用ZIP,独立连接投影的Render的到来历史和资产束缚。正式发布的准备仍在继续。

<a id="2026-11-27--m5の試作ostfp-54への逆投影"></a>
## 2026-11-27 — M5的试用OSTFP 5.4的逆投影

- 兩個 SDK 加入了從目前的試用OSTFP 生產 5.4 包的處理。更新 Production、Expression、Portable DSP 版本和Score 连接,并更新所需的 Production 黑客和 Manifest 文档黑客。Asset 设置插件将保持完整的工作。历史的ID将返回结果,旧档案将保持。
- Node v24.19.0 的 29 個轉型通過。证实了资产的保留,文件之间的重新绑定,历史例外,试验产生的证据拒绝。Python、型测试和所有方案的兼容性尚未验证。
- 接下来,将保存Audio Model Render的旧版本连接和历史的表达,并实施可适应的Render的逆投影。正式发布的准备仍在继续。

<a id="2026-11-27--m5の単体core-54への逆投影"></a>
## 2026-11-27 — M5 单一 Core 5.4 的逆向投影

- 将单个试点Score的逆投图添加到两个SDK。5.4 候选人通过现有顺序转向,如果试用输入的完整工作可以重复,就出发。返回输入和输出标识符,保持未知的扩展代币。5.4 旧原件的完整恢复和OSTFP的逆投是另一个项目。
- Node v24.19.0 的 29 個轉型通過。延伸和保持空白,确认了两项成果的标识符,无法重复的版本图克的拒绝。Python、型测试、所有图表和所有配置文件的兼容性尚未验证。
- 释放判决保留。STATUS.json 的正式标准定义和方案发布未完成,M5 的OSTFP 逆投影和M6 的Studio 整合和语言部署也剩下工作。接下来,将实施包括Production、Expression、Portable DSP在内的有限OSTFP的现状旧版本连接可重组的条件。

<a id="2026-11-27--m5のvisitミュートオートメーション"></a>
## 2026-11-27 — M5的VisitMut自动化

- 固定 5.4.0 COMPLETE_MANUAL §9.1 AUDIO-PLAY-01 跟随,在两个 SDK 中,在参与区域的突变点进行测试。在通常的区域中,存储时的图可以以Step值上写,Comp输出选择按Visit进行。如果有有效的Render参加区域的路由列车,将以区间报告。
- Node v24.19.0 的 29 個轉型通過。在保存时,确认穆特的输出只有 [1, 2) 有效,并在所有区域之间保持穆特的情况。Python、型测试和音频验证未进行。
- 接下来,将正式发布条件与每个档案的实施和验证成果相匹配,并将转换为旧版本和兼容性确认的剩余工作进行。

<a id="2026-11-27--m5のvisit区間診断と未解決計画"></a>
## 2026-11-27 — M5的Visit区诊断与未解决计划

- 根据固定 5.4.0 COMPLETE_MANUAL §9.1 AUDIO-PLAY-01 将包括 Render ID、Edit Plan ID、旧Score Tick 和失败的Visit 相对半开放间隔在内的例外添加到两款 SDK 的试用版。保持未选择的Comp存储未解决计划的输出,并在Visit中选择时确定播放条件。
- Node v24.19.0 的 29 個轉型通過。替代输出和原音重复的区域 [1, 2) 以及在同一区域中选择未解决计划的输出的情况确认。Python、型测试和音频验证未进行。
- 接下来是参与区的mute automation 关于Visit,AUDIO-PLAY-01禁止的启用和可检查的非选区处理。正式发布的准备仍在继续。

<a id="2026-11-27--m5のperformance-visit区間検査"></a>
## 2026-11-27 — M5的性能访问区间测试

- 固定 5.4.0 COMPLETE_MANUAL §9.1 AUDIO-PLAY-01 附加了有限Visit 保存的 6.0 试用OSTFP 的 Render 选择测试。区域边界与参与区的开始和结束分开。參與區域的mute automation 包含的案例不符合,應適用比較數和測試區域之間的最高限度。
- Node v24.19.0 的 29 個轉型通過。访问开始时成立,后续的Comp输出开始时重复原件的案例和区域上限拒绝。Python 和音频验证没有进行。
- 接下来,将失败的Visit相对区与Render ID进行诊断,并检查未解决的计划是否在Visit交换中有效。正式发布的准备仍在继续。

<a id="2026-11-27--m5の54-audio-model-validator"></a>
## 2026-11-27 — M5 5.4 音频模型验证器

- 基于固定 5.4.0 COMPLETE_MANUAL §4·§9 ,两SDK 添加了 ostfp-5.4-audio-model 的测试范围。Render 的必需依赖源和附加 pin 相匹配,并报告未能在试验中处理的delta 的配置。
- Node v24.19.0 已有 29 件转型。正确的 5.4 Render,附加力,资产和Score的旧 pin,并在兼容范围之外的delta配置进行了测试。Python、型测试、完整的架构兼容性和音频验证未进行。
- 下面是处理在有限的Performance Visit内保存Render的选择变化的界限。正式发布的准备仍在继续。

<a id="2026-11-27--m5のrender証拠の複数段階照合"></a>
## 2026-11-27 — M5的Render证据的多步概述

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01 和试用保存 Render 重新发行合同,并添加了 API 逐步结合历史的两SDK。除了单个ZIP的上限,将上限应用于段数、历史ZIP的总位数、分布量的总位数。在各个阶段重新利用现有证据检查,并只打开直前的历史。5.4 到达,到达没有源链接的记录,区分接口中断。
- 通过 TypeScript 将 2 次 Score 编辑和 5.4 转移的 3 个阶段结合起来,确认了段数、ZIP 总和扩展量总的限制以及在途中改变的开放阶段的诊断。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频验证未进行。
- 接下来,我们将使用 5.4 Audio Model Validator 进行相同的意义测试,并将固定版本的规格和试用独特的限制区分为诊断。正式发布的准备仍在继续。

<a id="2026-11-27--m5のscoreメタデータ編集後のrender証拠照合"></a>
## 2026-11-27 — M5的Score 数据编辑后 Render 证据

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01 和试用 Render 重新发行合同,并添加了两个 SDK 单独合并 API 和单一 Validator。在编辑前的试用OSTFP在独立的顶部内打开,并重新配置与Writer同样的处理允许的Score的1个字段和Production。比较完整的工作标识符、Production asset 连接、保存的历史。Validator 将返回目标文件和 JSON Pointer。
- TypeScript 确认了标题和副标题的正常合并、超越历史上最高限度、Score 的第二个字段更改、旧的 Render ID 更换。Node v24.19.0 已有 29 件转型。Python 的运行、类型测试、方案兼容性和音频验证未进行。
- 接下来,我们将报告Render的证据,包括多个Score编辑和从5.4的转移,以整体上限,并在哪个阶段中断了测试。正式发布的准备仍在继续。

<a id="2026-11-27--m5のscoreメタデータ編集と保存render再発行"></a>
## 2026-11-27 — M5的Score 数据编辑和保存Render 重新发布

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01 和试验史合同,两SDK 试验Score 标题和副标题编辑添加了明确的Render 重新发布。在编辑之前,将整个OSTFP的试用保存为新的历史记录成员,并保持现有 5.4 转换历史。如果保存Render属于准备计划,不需要其他Render扩展的确认,则新ID和Score pin,`stored-output-only`编辑前记录的参考。保留旧参考和原资产的负担,并重新检查输出ZIP。
- 兩個 SDK 都添加了一個 API,以獨立的上限開啟試用版歷史幻灯片。通过 TypeScript 编辑现有 5.4 转换证据的包名称、未经历史的试用包副标题、新旧的 Score Pin、旧的 ZIP 和 Asset 兼容性以及历史上超越的顶限。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频验证未进行。
- 接下来的 `org.ostf.render-score-edit` 添加API和Validator诊断来验证证的证据,并检查Score允许的1字段,生产,资产,编辑前Render的匹配。正式发布的准备仍在继续。

<a id="2026-11-27--m5のaudio-model付きostfpのメタデータ編集"></a>
## 2026-11-27 — M5 音频模型 OSTFP 的代码编辑

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 根据 AUDIO-RENDER-01 和试验的证据和历史协议,在 SDK 的试验评分编辑中,保持没有保存的 Render 的音频模型,同时保持标题、副标题和参考 SHA-256 更新。副标题可以明确添加、更换或删除。保持资产、音频模型、原始ZIP和历史记录,并重新阅读。如果有保存Render,可以确认Score编辑,并在不同的路径中更改Manifest标题。如果没有证据,可以接受空的ID指定。
- TypeScript 确认了 Audio Model 的 Score 标题和副标题的添加、空字符的替换、删除、Production、acet、历史保存、证据的重新发布。保留Render的Manifest标题更改后,转移证据也经过,Score编辑被拒绝。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频验证未进行。
- 接下来,保存Render的Score meta数据变更,将现行试用OSTFP保持历史,并在明确重新发布时限于设计和实施响应范围。正式发布的准备仍在继续。

<a id="2026-11-27--m5の解析編集計画の置換系譜"></a>
## 2026-11-27 — M5的分析和编辑计划的替代系统

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §2 AUDIO-ID-02 和 Audio Model 1.0.0 的分析和编辑计划,两者都符合 SDK `supersedesAnalysisIds` 和 `supersedesPlanIds` 对象、重复、循环相结合。如果以前的记录被取消,后续计划或保存Render将保留并返回原来的诊断。旧的SnapShot的参考表明历史的连续性,而不是自动增加新计划的音频资产 pin。试用方案继承了现有 5.4 结构。
- TypeScript 分析和规划,确认了每个循环、缺少的先驱、循环后代、独立的 Render 的旧Score pin、从 5.4 到正常的序列的保持转移。Node v24.19.0 已有 29 件转型。Python、型测试和架构兼容性尚未实施。
- 接下来,我们将考虑包括Audio Model在内的试用OSTFP的明确Score meta数据编辑,并实施保存Render、历史证据和Production的Pin的范围。正式发布的准备仍在继续。

<a id="2026-11-27--m5のaudio-model-object関連と系譜"></a>
## 2026-11-27 — M5的音频模型对象相关与序列

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §2 AUDIO-ID-01、AUDIO-ID-02 和 §5、Audio Model 1.0.0 的 Object 和 EntityRef 相符,两 SDK 的试用阅读和转换 `relatedEntities`、`parentObjectIds`、`supersedesObjectIds` 处理它。以相同的Score和Production组解决模型参考,而Audio操作ID将符合所有权计划。父母交换关系相结合的循环进行检查,并将不有效的祖先诊断依赖的保存Render传达。试用计划的3个领域限制被取消。
- TypeScript 确认了 Core Note、Production Asset、在计划中具有相同 ID 的操作参考、从 5.4 转移、所有计划不一致、父母和替代的混合循环和祖先缺陷。Node v24.19.0 的模型转换中,有 29 个通过,并产生了 17 个试用程序。Python、型测试和架构兼容性尚未实施。
- 接下来,分析和编辑计划的替代序列和循环进行检查,并报告依赖于Render测试的先前记录的状态。正式发布的准备仍在继续。

<a id="2026-11-27--m5の保留renderと原因の報告"></a>
## 2026-11-27 — M5的保留Render和原因报告

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §3 AUDIO-SRC-01 和 §9 AUDIO-RENDER-01 遵循,在 SDK 的 Validator 结果中添加了 Render ID 保留,在 Production 中位置,因果诊断。参考缺失的父母来源的序列元素在个别位置报告,循环和其子孙共享源系的诊断。傳播已知的依賴錯誤,Render本身檢查中發現的錯誤將以正常診斷為回報。
- 通过 TypeScript 确认了无效的来源和其孩子、对象、代表、循环和其孩子以及缺失的父母的案例。五個保留的Render指示了原因診斷,而獨立的Render的舊Score pin仍然是正常診斷。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频处理未进行。
- 接下来,在试用阅读和转移中处理不符合的Audio Model Object的模型相关、父母和替代关系,并连接到保留Render的依赖跟踪。正式发布的准备仍在继续。

<a id="2026-11-27--m5の保存render依存単位の検査"></a>
## 2026-11-27 — M5的保存Render依赖单位检查

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 按照 § 3–4, § 8–9 AUDIO-RENDER-01 进行测试,通过 SDK 的试验Validator 以 ID 单元跟踪无效的源序列、分析、对象、代表和计划。保持因果诊断,抑制从已被证明无效依赖产生的参考缺陷的重复报告。另一个计划所属的保存Render的检查将继续进行。通常的阅读停止在第一個錯誤。
- TypeScript 报告了资产识别不一致、对象和波形范围的过度,并在保存受影响的三个存储Render时发现了独立的Render的旧Score pin。Node v24.19.0 已有 29 件转型。Python、型测试和架构兼容性尚未实施。
- 接下来,记录在Validator结果中保留的Render ID和第一个无效依赖,以确保您能够达到原始诊断。Audio Model 的全域测试和正式发布的准备仍在继续。

<a id="2026-11-27--m5のaudio-model独立診断"></a>
## 2026-11-27 — M5的Audio Model独立诊断

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 根据 §4 的分析 Proxy, §7 AUDIO-DEC-01 和 §8 AUDIO-EDIT-01 和 AUDIO-WARP-01,在 SDK 中的 Proxy 转换,分解的重组证据,编辑操作的参考和安卡。Validator 将继续对每个分解、分解和操作进行独立的测试。如果包含不有效的传输或编辑操作,则不会进行依赖的存储Render的检查。正常的阅读通常停止在第一错误。
- TypeScript 将同一 OSTFP 的 Proxy 行、分解的比较框架数、基因操作的三个组合和报告,并确认阻止后续的 Render 诊断。华普的输出安卡也确认了诊断位置。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频处理未进行。
- 接下来,以依赖单位处理错误的源、对象、代表,以确保有效的分支保存Render测试可以继续进行。正式发布的准备仍在继续。

<a id="2026-11-27--m5のネイティブaudio-model診断"></a>
## 2026-11-27 — M5的原始音频模型诊断

- 固定 5.4.0 音频模型 1.0.0`docs/COMPLETE_MANUAL.md` 按照 §3 的资产框架范围和 §9 AUDIO-RENDER-01 和 AUDIO-PLAY-01 进行,两SDK 的测试OSTFP 的音频模型测试中,生产成员的路径和JSON Pointer。SHA-256、源范围、保存Render的Score pin、Acet pin 选项中的字段位置,其它音频模型诊断指的是父母对象。Validator 共享原始阅读和测试,并返回首次发现的 Audio Model 错误。
- TypeScript 确认了资产的缺陷,SHA-256 不一致,波形范围超越,旧的Render的Score pin,delta的存储选项违规位置。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频处理未进行。
- 接下来,将分析分裂、非破坏编辑操作的诊断位置分化,并扩展可以报告独立多个问题的范围。正式发布的准备仍在继续。

<a id="2026-11-27--m5の保存render移行validator"></a>
## 2026-11-27 — M5 保存 Render 转换Validator

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 第9条 和AUDIO-RENDER-01 `spec/6.0/NATIVE_MIGRATION_DRAFT.md` 根据证据合同,两SDK的Validator保存Render转换添加了单一条款。列出明确的历史参考,旧OSTFP 只读一次在另一个上限上,并将分数、生产和资产束缚相匹配。您可以使用 JSON Pointer 和 JSON Pointer。例如,错误历史的Render 指的是其参考字段,历史的上限超越是Manifest的历史输入。
- TypeScript 验证了正常的合并、参考先错误、历史上最高限度、Production 更改、资产绑定缺陷。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频验证未进行。
- 接下来,将文档通道和JSON Pointer添加到原始OSTFP的音频模型本体的检查中,以便在Validator中跟踪其他资产不一致或范围违规。正式发布的准备仍在继续。

<a id="2026-11-27--m5の保存render移行証拠の照合"></a>
## 2026-11-27 — M5 保存 Render 转移证据

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01 和考验史、Render 扩展规则,并添加了转移证据检查。在指定的上限上打开旧OSTFP,并将从原创重新配置的Score·Production与现行文件的完整字符识别器相匹配。将已验证的 Production Asset 连接与原件相匹配,并返回旧的 Render ID、历史和输出识别。在转移处理和重组中,使用相同的托克编辑,并将扩展的JSON标签添加到两个SDK。
- TypeScript 已确认正常的粘贴、历史上最高限度、历史 ID 错误、Manifest 更新的 Production 更改拒绝。Node v24.19.0 已有 29 件转型。Python 、语言间的合并、类型测试、方案兼容性、音频验证未进行。
- 接下来将保存Render的测试结果集成到Validator,并将文件通道和JSON Pointer插入旧文档、现有分数和依赖资产的诊断。正式发布的准备仍在继续。

<a id="2026-11-27--m5の保存renderの明示的な移行"></a>
## 2026-11-27 — M5的保存Render的明显转移

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01、Audio Model 1.0.0 的 Render Extensions 和试用史规则,并添加了两个 SDK 明确指定的保存 Render 重新发布。将原始Score pin、计划、资产和区域与试验测试相结合,仅限于符合范围的ready计划。转换为新ID和Score pin。`stored-output-only` 持有它,`org.ostf.render-migration` 记录原创历史、Production Pass、Render ID、Score Pin。保持原始完整的ZIP和音频资产,SDK不会产生新的音频。现有Render扩展和未解决的计划将被确认。
- TypeScript 确认了明确指定、ID 冲突避免、旧 ZIP 打开的证据合并、音频字符一致、旧 PIN 拒绝。Node v24.19.0 已有 29 件转型。Python、型测试、图表兼容性和音频重新验证未进行。
- 接下来,添加了第三方可以验证历史参考的SDK路线。将参考来源和转移地点的记录和资产结合起来,区分变更和历史错误。正式发布的准备仍在继续。

<a id="2026-11-27--m5のaudio-model移行とvisitのcomp切替"></a>
## 2026-11-27 — M5的音频模型转换和Visit的Comp转换

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 第9条 AUDIO-RENDER-01、Audio 模型 1.0.0、`spec/6.0/NATIVE_MIGRATION_DRAFT.md` 按照历史规则,添加了没有Render存储的音频模型到两个SDK的自动转换。在转移之前,原始的资产 束縛/Audio Model 按试用阅读规则进行检查,转移后也按相同规则开放。保持音频模型的 JSON 托克、资产和旧OSTFP 的完整字符。具有独立Score SHA-256的Render 仍然被确认。
- TypeScript 确认了分解和非线性处理资产的转移,原来的OSTFP 和音频的完整比特一致,与 Render 的转移保留。Visit 的 Comp 指定中,更换已有效,如果其他频道的旧区域仍然存在,则拒绝。Node v24.19.0 已有 29 件转型。Python、型测试和架构兼容性尚未实施。
- 下面是关于保存Render的转移,从历史上参见旧Score相关的证据,处理转移前的新Render记录明确发布的条件。正式发布的准备仍在继续。

<a id="2026-11-27--m5の差分renderと再生位置の検査"></a>
## 2026-11-27 — M5的差异Render和重生位置测试

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 9.1 AUDIO-PLAY-01、Audio Model 1.0.0 的Render 和 Production Session 0.7.0 的audioRegion 跟随,在 SDK 中的 Delta 的原始和输出区域以频道、开端、Tick 长度相匹配。native 配置、范围、样品率频道数量、输出 0 dB 费德无,如果选择差异输出,则选择原子。被宣布的网格进行检查,信号的位置未被确定。
- 在正常播放位置和性能计划访问的指定位置,使用相同的生产选项检查delta和replacement的参与区域。TypeScript 确认了两条路径的 delta 接收和原始穆特、基因和配置不一致的拒绝。Node v24.19.0 已有 29 件转型。Python、类型测试、图表兼容性、音频加载和Visit全域验证未进行。
- 接下来,添加了Visit的Comp转换中差异和替代依赖崩溃的例子,并实施了从5.4转换中保持原来的Render证据的政策,包括Audio Model。正式发布的准备仍在继续。

<a id="2026-11-27--m5の不透明表現未解決計画と保存時の再生選択"></a>
## 2026-11-27 — M5的不透明表达、未解决的计划和保存时重新选择

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 参见 AUDIO-REP-01、§8、§9 AUDIO-PLAY-01 和 Audio Model 1.0.0 的 Representation、EditPlan、Render。在 SDK 和试用程序中保持opaque 资产、发动机信息和未解决的计划。未解决的列表中缺少的对象将保留原来的ID。已知的资产 pin 合并,未解决计划的存储Render 要求转换的常规区域出发,以避免由控制和转换自动化启动。
- 使用现有Production存储选项,拒绝当您选择的替代输出状态时同时选择旧区域或当对象有转换自动化时。Visit 單位可播放、delta、實際播放、音效演奏將是未來的對象。
- TypeScript 确认了opaque 资产的完整字节保持、更换和原音的同时选择拒绝、未解决计划保存 Render 的非活跃时接收和活跃时拒绝。Node v24.19.0 的模型转换中,有 29 个通过,并产生了 17 个试用程序。Python、型测试和架构兼容性尚未实施。
- 接下来,检查存储的delta列表的区域频道样本网和性能计划访问中的选项。Audio Model 5.4 的自动转换和正式发布尚未完成。

<a id="2026-11-27--m5のエンジン操作と能力宣言の検査"></a>
## 2026-11-27 — M5的发动机操作和能力声明测试

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §8–10、`schema/ostf-audio-model-1.0.schema.json` 根据Engine、Operation、ProcessorDeclaration和共享方案的CapabilityRequirement,在SDK中检查发动机操作、功能、版本、操作、资产域、设置和参数的Manifest连接。操作中的两个资产保存到Render `dataInputs` 包括在其中。在试用阅读器中,符合阅读要求的功能版本,未知的阅读要求在预订时保存。render 要求或处理器的自我声明无法估计是否可执行。
- 通过 TypeScript 单独的 render 要求下载计划,缺少资产,缺少 Render 点,拒绝未知的阅读要求,拒绝重复资产域名,并接受预备指定。Node v24.19.0 的模型转换中,有 29 个通过,并产生了 17 个试用程序。Python、模型测试、方案兼容性、发动机运行和替代播放未进行。
- 接下来,保存opaque Representation和未解决的EditPlan,然后进行可选的保存Render和播放条件的检查。Audio Model 5.4 的自动转换,正式发布准备尚未完成。

<a id="2026-11-27--m5の音源分解と再構成証拠の検査"></a>
## 2026-11-27 — M5的音源分解和重组证据的检查

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §7 AUDIO-DEC-01 和 `schema/ostf-audio-model-1.0.schema.json` 根据Decomposition、Component、ReconstructionEvidence,在两个SDK进行分析和假设,组合波形对象和样品率,选择渠道相应的行列,剩余的统一性,比较框架数量,非线形处理资产的Manifest连接。试用方案允许分解。
- TypeScript 试用OSTFP 加载属于未选择的假设的分解和线形和非线形记录,拒绝了多余差异、行尺寸不一致、比较框数不一致、非线形处理资产的缺陷。Node v24.19.0 转型中,已有 29 个文件通过了 2 个文件,并产生了 17 个试用程序。Python、型测试、方案兼容性和PCM重组的实验测试尚未进行。
- 下面是发动机操作和强制处理能力的声明,以及储存列车的额外依赖。5.4 音频模型自动转换和正式发布准备尚未完成。

<a id="2026-11-27--m5の曲線stftマスクと編集操作の参照検査"></a>
## 2026-11-27 — M5曲线、STFT面具和编辑操作的参考检查

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §6.1 AUDIO-CURVE-01、§6.2、§8 AUDIO-EDIT-01、§9 和 `schema/ostf-audio-model-1.0.schema.json` 沿着Curve Stft 代表性,在两个SDK检查曲线单位和原框,STFT的转换尺寸,面具的实际工作长度和值范围,窗户资产。pitch-curve、gain-curve、spectral-mask 的对象与单位和范围相结合,并在保存Render中寻求面具和窗口资产的 pin。
- TypeScript 试用OSTFP 确认曲线的终端 null 和面具的阅读,单元不一致,空白无包转换,超过 1 个因素,Render 的资产 pin 缺乏拒绝。Node v24.19.0 转型中,已有 29 个文件通过了 2 个文件,并产生了 17 个试用程序。Python 的运行、类型测试、方案兼容性和音频处理未进行。
- 接下来,将Decomposition的余额、资产、频道行和重组的证据结合起来。发动机操作,分解信号验证, 5.4 音频模型自动转换,正式发布准备留下。

<a id="2026-11-27--m5の非破壊編集計画の操作検査"></a>
## 2026-11-27 — M5的非破坏编辑计划操作检查

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §8 AUDIO-EDIT-01、AUDIO-WARP-01、§9 和 `schema/ostf-audio-model-1.0.schema.json` 按照WarpAnchor的操作,SDK和试用程序处理Gain、Pitch-Shift、Formant-Shift、Reverse、Time-Warp、Remplace的声明。计划中的ID,对象和假设,原框坐标,单一时钟安卡,替换波形样品率,保存Render的输入点。
- TypeScript 的试用OSTFP 包含 gain、time-warp、replace 的计划下载,拒绝替代资产的 pin 缺乏、假设未指定、对同一对象的 reverse 和 time-warp 结合、单一性侵犯。Node v24.19.0 转型中,已有 29 个文件通过了 2 个文件,并产生了 17 个试用程序。Python 的运行、类型测试和架构兼容性尚未进行。
- 接下来,除了波形的代表和,pitch-curve,gain-curve,spectral-mask的单位、坐标、依赖。操作的运行,播放选项的测试, 5.4 音频模型自动转移,正式发布准备未完成。

<a id="2026-11-27--m5の解析プロキシと保存renderの依存検査"></a>
## 2026-11-27 — M5的分析进程和保存Render依赖测试

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` 第4条、第9条和 `schema/ostf-audio-model-1.0.schema.json` 跟随AnalysisProxy,在两个SDK检查资产的序列,预定合理数量,框架位置,频道行。试验的判断是转换器是直接的父母,最后一个进化框的图像在转换器的半开放间隔内。将两个资产保存到Render的输入pin中。从斯基玛 `proxyMaps` 取消了空调限制。
- TypeScript 中的 `bytes.test.mjs` 21 件已通过 Node v24.19.0 型转换。接受了正面半框差的声明,拒绝转换到原音的终端,非约定分数,行不一致,输入pin的缺席。试用程序制作了17件。Python 的运行、类型测试、方案兼容性以及信号转换结果未进行验证。
- 接下来,请参见固定 5.4.0 的操作定义,并将第一个非破坏编辑操作添加到试用阅读路径中。编辑处理运行, 5.4 音频模型自动转移,正式发布准备未完成。

<a id="2026-11-27--m5の保存renderとエンジン設定の束縛"></a>
## 2026-11-27 — M5的保存Render和发动机设置连接

- 固定 5.4.0 `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01 和 `schema/ostf-audio-model-1.0.schema.json` 跟随 Engine DataBinding,在 SDK 分析和排序设置资产的 Manifest 连接和宣布设置 SHA-256 检查。计划参考的分析和レンダー自己的设置资产 `dataInputs` 要求,并允许在试用方案中设置资产。
- 5.4.0 的 `examples/05-dsp-fallback.ostfp` 基于WAV,另一个WAV,I/O区,设置JSON的试用OSTFP组成。TypeScript 已确认存储的 Render 接收、输出字节恢复、输入和设置的 PIN 缺陷以及旧设置 SHA-256 的拒绝。以 Node v24.19.0 的格式转换 `bytes.test.mjs` 21件通过,并产生了17个试用方案。类型测试、Python 和 Schema 兼容性尚未执行。
- 接下来的 `AnalysisProxy` 与转换坐标和 I/O 依赖相匹配。编辑操作和播放选项的验证,从 5.4 自动转换音频模型,正式发布准备尚未完成。

<a id="2026-11-27--m5のaudio-model解析と保存レンダーの参照検査"></a>
## 2026-11-27 — M5的音频模型分析和保存列表的参考测试

- 固定 5.4.0 `schema/ostf-audio-model-1.0.schema.json` 在 分析, 催眠, EditPlan, Render 和 `COMPLETE_MANUAL.md` 按照音频模型节,添加了TypeScript和Python分析输入区,假设组的选择,估计对象的分析和假设的响应测试。
- 在试用方案和SDK,操作限于空的准备计划的范围。存储的预频代替转换器包含现行Score SHA-256、计划分析使用的资产的分数、另一个输出资产和Production的输入和输出区域参考。检查输出区域是否在存储输出范围内。
- Node v24.19.0 的型转换和源直接下载,已通过了 29 个现有 2 个文件计。在虚构中,分析和计划的下载,拒绝双选,确认了旧ScorePin的拒绝。斯基玛组装有17个输出。TypeScript 类型测试、Python 运行、图表符合性验证、完整的 Render 接收路径操作验证未进行。
- 接下来,我们将列出包括真实资产和生产区在内的存储Render的接受和拒绝的例子,并将其转向预测、配置依赖和编辑操作。雷达,播放判断, 5.4 音频模型的自动转移,正式发布准备尚未完成。

<a id="2026-11-27--m5のaudio-model素材とフレーム範囲検査"></a>
## 2026-11-27 — M5的音频模型资产和框架范围测试

- Audio Model 1.0.0 参见源、源范围、对象和代表性,并在 SDK 中测试OSTFP 的音频资产连接、SHA-256、框频道范围、源的序列、波形参考。添加了Audio Model的试用范围。分析、编辑计划、Render 和 5.4 的自动转换不适用。
- 在 Node 24.19.0 的源运行中,已有 29 个输入。使用固定例05的真实WAV,确认了最终1框和前字符,无关资产,不同SHA-256,框超越拒绝。创建了17个计划和许可证。Python 运行、TypeScript 正式测试、Ajv 完整验证、音频编码未进行。
- 接下来,我们将检查分析、催眠和保存Render的参考。

<a id="2026-11-27--m5のtime-map補間"></a>
## 2026-11-27 — M5的Time Map

- 基于Musical Model 1.0的线性补贴合同,并在SDK上添加了单个Score和试用OSTFP的选择时间地图评估的API。在安卡范围内返回已约有合理的数字,不进行整数圆或外插。使用OSTFP的所有权关系测试来评估音频时钟。
- 在 Node 24.19.0 的源运行中,已有 28 个输入。`1/3` 和 `1/2` 中点 `5/12`两界,同一分数的单一、包装评估一致、无范围、旧地图、未约分输入拒绝。Python 运行,TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,检查音频模型的音频资产,部分和存储结果的证据。

<a id="2026-11-27--m5のmusical-model時間宣言検査"></a>
## 2026-11-27 — M5的音乐模型时间宣言测试

- 参见Musical Model 1.0的Clock、TimeMap、Occurrence和Common 1.0的Rational。在两SDK,PPQ,手表的所有者,音频手表的真实资产声明,有限计划的Visit,现有合理数和两个轴的统一性进行检查。不要把时间放在外面。
- 在 Node 24.19.0 的源运行中,已有 28 个输入。案例的原始工作保持,PPQ不一致,未定义Visit,逆转安卡和未约分拒绝确认。Python 运行、TypeScript 正式测试、Ajv 完整验证和实时投影未进行。
- 接下来,只在指定的有效时间地图区域内添加一个API,以进行准确的补充。

<a id="2026-11-27--m5の楽譜イベント範囲とmodel-relation検査"></a>
## 2026-11-27 — M5的乐观事件范围和模型关系测试

- 请参见 Notation 1.0 的 Event Grace 和 Musical Model 1.0 的 Relation,并在 SDK 中检查适当数量的 Bar 范围、装饰音频安卡的循环顺序、建议和确认的 Relation 的模型参考。旧关系等保持旧工作。
- 在 Node 24.19.0 的源运行中,已有 28 个输入。`11/3 + 1/3` 已确认,在字符串结束时出现的例子,超越,循环安卡,不存在的时间地图参见,旧的关系保持字符。Python 运行,TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,我们将继续对Musical Model的Clock、Time Map和Occurrence进行测试。

<a id="2026-11-27--m5の型付き参照とnotationアンカー検査"></a>
## 2026-11-27 — M5的模型参考和Notation anchor测试

- Common 1.0 的EntityRef 和 Musical Model 的解决方案表、Notation 1.0 的Anchor 和 Interchange 的兼容状态。在两SDK中,将Notation的Layout和Interchange的有效反应点与型号、ID、所有者相结合,并检查Notation的符号、Span导航的安卡。
- 在 Node 24.19.0 的源运行中,已有 28 个输入。Core Note 的 Clip 所有者,在范围内的 Bar 端和 范围外的 Anker 以及 旧地图的 比特保留。Python 运行和 TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,我们将检查Notation事件本身的合理数量范围和Musical Model Relation的参考范围。

<a id="2026-11-27--m5のnotationとinterchange参照検査"></a>
## 2026-11-27 — M5 的 Notation 和 Interchange 参考测试

- 参见标准版Notation Interchange 1.0.0的结构和所有权和资产保留规则,并添加了与Part和Staff、Voice、Measure、Event相关的SDK,一些Core、Model参见,Interchange的原始文件和存储零件的SHA-256和绑定测试。
- 在 Node 24.19.0 的源运行中,已有 28 个输入。例如,乐队的所有权不一致,Interchange宣言黑客不一致,保留资产的无关拒绝,确认了正确的资产的完整工作。Python 运行,TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,我们将继续使用Core的所有权关系共享EntityRef解决方案,并对Notation anchor Interchange的地图先进行测试。

<a id="2026-11-27--m5のmidi時刻歌唱参照特殊track検査"></a>
## 2026-11-27 — M5的MIDI时钟、歌曲参见、特殊Track测试

- 核心 5.4.0 `midiEvent` 和歌曲事件的定义,5.4 `SPECIAL_TRACKS.md` 看《宣言规则》。在SDK中,检查MIDI事件的类型和绝对Tick、phoneme的附属文件、曲线和演奏方式的Note参见、lyrics、Vocal、Chorus宣言参见。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。在负面剪辑中,MIDI 关闭和特殊跟踪,包括编辑的原始字节保持,Score 开始之前的事件,不存在的 phoneme 曲线参见,并确认了Chorus 拒绝成为会员的 lyrics 声明。Python 运行,TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,我们将检查Notation和Interchange的资产与音乐元素的联系。

<a id="2026-11-27--m5のmidi歌詞voice参照検査"></a>
## 2026-11-27 — M5的MIDI、lyrics、Voice参考测试

- 核心 5.4.0 `trackMidi`、`midiBus`、`lyricAlignment`、`vocalPerformance` 并参见旧手册的Voice所有权规则。在 SDK 中,检查逻辑巴士、文本、句子、单元、语音和跟踪、Alignment 和VocalPerformance 的明确备忘录参考。不要把固定触发器解释为歌唱笔记。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。相关是正确的作例的原字保持,未宣布的巴士,不存在的lyrics句子,固定引发的Alignment,不存在的VocalPerformance的Note拒绝确认。Python 运行,TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,检查MIDI事件的时间,phoneme和曲线的对象,特殊Track的参考。

<a id="2026-11-27--m5のtrackclipnote検査"></a>
## 2026-11-27 — M5的Track、Clip、Note 测试

- 核心 5.4.0 `track`、`clip`、`note`、`soundSlot` 参见,并检查两个SDK的试用阅读的基本字段,注目的排除,Sound Slot参考,MIDI值和Offset。剪辑中的负笔记的开始值保持在Score绝对位置不负的情况下。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。混合Track的固定驱动器和 percussion,负的Clip内外套的完整字符保持,Score开始前笔记,超范围点击,对象的双重指定,超范围速度变化,未定义Sound Slot的拒绝确认。Python 运行和 TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,检查MIDI、语音和lyrics的参考。游戏数据将与以前的工作相同。

<a id="2026-11-27--m5の時間軸とproductionチャンネル検査"></a>
## 2026-11-27 — M5的时间轴和生产频道测试

- 原始 Core 5.4.0 `timeline`、`tempo`、`meter`、`section`生產率 0.7 `channel`、`send` 并参见Track的规则。两SDK的试用阅读器添加了时间和数字范围,拍集组总数,频道和发送的形状,以及对Score Track的单一参考进行测试的过程。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。固定案例03至05包括现有路线和空速序列、速度0、异常拍数组、超限基因、不存在的跟踪、发送必需品缺乏拒绝。Python 运行,TypeScript 正式测试,Ajv 完整验证未进行。
- 接下来,继续在Track、Clip、Note的结构检查,保持特殊Track和故意的Offset。

<a id="2026-11-27--m5のコンパニオン構造と試作リーダーの整合"></a>
## 2026-11-27 — M5的合作伙伴结构与试验领导的整合

- 从 5.4.0 的Production 0.7,Expression 1.0,DSP 1.0 结构,试用阅读器的路径与Score pin相结合。在 SDK 中,检查必需的许可字段、Production 的最低频道数量、Expression/DSP 文件ID。5.4 专属领导的现行路径保持传统。
- 固定例03至05的路线项目与原始方案相匹配。在 Node 24.19.0 的源执行中,27 件已通过,直到诊断点确认的重执行中,19 件工作合同已通过。空频道,文件ID缺乏,Score pin的未知字段被拒绝,Manifest 黑客更新输入。Python 运行,TypeScript 正式测试,Ajv 完全验证未完成。
- 接下来,我们将通过固定例子确认Production和Core的结构验证。在 Ajv 可用的环境中,还运行现有完整验证脚本。

<a id="2026-11-27--m5の試作スキーマと固定例の照合"></a>
## 2026-11-27 — M5的试用方案与固定例子相匹配

- 在 Production、Expression 和 DSP 的试用方案中,SDK 拒绝的扩展、报告和保存的列表条件反映了。固定案例03至05的转移输出在Draft 2020-12中进行验证 `tools/check_native_draft_schemas.mjs` 添加了。
- 在 Node 24.19.0 中,创建了16个图表和标准版许可证,并直接符合固定例03至05的转换输出版本、角色和对象个人资料条件。Ajv 8.17.1 暂时引入,可访问 npm 记录 `EACCES` 因此,没有全面的计划验证。SDK的分配依赖没有改变。Python 运行和 TypeScript 正式测试也没有进行。
- 接下来,在可用的Ajv中进行全面验证,并以固定例子同时确定试用读者和继承方案的具体差异。

<a id="2026-11-27--m5の試作スキーマ組み立てと継承照合"></a>
## 2026-11-27 — M5的试用架构组装和继承照

- 5.4.0 Core、Manifest 1.4、Production 0.7 和Expression DSP 1.0 的架构标准,从固定黑客输入组成试用架构 `tools/build_native_draft_schemas.mjs` 添加了。核心定义全部继承,试用Manifest的角色和版本限制由试用记录产生的。其结构和SDK的残余范围记录在遗产表中。
- 在 Node 24.19.0 中,在临时目录中创建17个图表和标准版许可证,本地参考先,核心 `$defs` 和必須項目,檢查了Manifest的歷史依賴與角色組合數量。通过 Draft 2020-12 验证器进行实数据验证、Python 运行、TypeScript 正式测试未进行。
- 接下来,将试用 I/O 与 Draft 2020-12 验证器相结合,以解决结构与 SDK 的不一致性。

<a id="2026-11-27--m5のscore題名編集と依存文書の更新"></a>
## 2026-11-27 — M5的Score标题编辑和依赖文件更新

- 兩個SDK的Score。 `song.title` 只取代,并添加了API,以重新发行证据,然后更新Manifest的生产,表达,DSP参考和DSP。如果会话、报告列表等需要重新确认,则拒绝输入。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。三个合作伙伴的Score pin和依赖的Production pin,重新发布文件的参考先,前ZIP一致,如果有活跃的会议,确认拒绝。Python 运行和 TypeScript 正式测试未进行。
- 接下来,将从 5.4 的继承表与标准、计划和SDK 的实施相匹配,并继续实施不足于发布的合同。

<a id="2026-11-27--m5のmanifest題名編集と証拠文書の再発行"></a>
## 2026-11-27 — M5的Manifest标题编辑和证据文件重新发布

- 兩個SDK的Manifest `title` 更改并添加了API,以重新发布新的ID和新对象Manifest的每个存储证书。将旧ZIP和旧文件分开,重新检查新ZIP。得分、历史和分布式会议文件保持。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。标题和证据ID的更新,旧文件和Score、历史和会议的原班,现有ID和缺乏ID的拒绝确认。Python 运行,TypeScript 正式测试未进行。
- 下面是Score的有限编辑,将依赖的活跃文件的日程更新和证据文件的重新发布结合起来。

<a id="2026-11-27--m5の生成再現性文書のパッケージ内束縛"></a>
## 2026-11-27 — M5的生成和重复性文件包内连接

- 定义了与Manifest的价值相关的试验文件,除了自己和同系统的文档描述。兩個 SDK 與背景生成 `unknown` 重复性主张的存储和重新检查。添加和更新 Schema 和 SDK API 参考。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。添加了两份文件到包,包括分布式会议,并确认了之前添加的文件的字符维持,除了他们的描述,在Manifest变更后不一致。Python 运行和 TypeScript 正式测试未进行。
- 接下来,定义对象编辑时的明确重新发布,并检查原文和包装的保留。

<a id="2026-11-27--m5のdistributed-sessionのパッケージ内束縛"></a>
## 2026-11-27 — M5 分布式會議包內連結

- 宣言的 `distributedSession` 兩個 SDK 的 API 已實施,並添加一個準備好的 snapshots。ZIP 重新下载,还检查了Score、Limit Plan、Visit 和初始状态。保持现有Score、历史、资产和其他文件的原始工作。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。存储后重新阅读、Snapshot Score 历史的拜特维持、重复角色、通道大字母小字符冲突拒绝。Python 运行,TypeScript 正式测试未进行。
- 接下来,避免自我引用,将活跃的生成和再生性文件绑在包装上。

<a id="2026-11-27--m5のdistributed-session-visit切替"></a>
## 2026-11-27 — M5 分布式會議訪問轉換

- 分布式 會議 0.7 `visitChanged` 并参见位置规则,并添加了两个SDK的计划转换到下一个Visit,与同一小时增加的UTC时间,即时前文档的完整比特合。对整个事件和个别文件实施工作限制。
- 在 Node 24.19.0 的源运行中,已有 27 个输入。Visit 交换后的状态和选择 确认了Visit,目标不一致,时钟变化,逆行时间的拒绝。Python 运行和 TypeScript 正式测试未进行。时钟同期和真实重生未被验证。
- 下面是如何将验证的snapshot作为包内的活跃分散会议,并将原来的事件保持在历史上。
