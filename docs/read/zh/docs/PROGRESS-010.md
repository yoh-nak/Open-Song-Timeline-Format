<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-010.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-010.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-010.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-010.md)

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

[全部记录](PROGRESS.md) · 901–1000

<a id="c-direction概要でvocalfreedomの設定と候補を取得"></a>
## 通过 C++ Direction 概述,获得 VocalFreedom 的设置和候选人

Voice、lyrics、Melodie 政策、遵守政策、随意发音类型、替代Phrase 的候选人列以模型返回。保持候选人和Phrase的排序,并将CLI输出与候选人Score相匹配。由于公共结构的变化,使用方将重建。差距已测试,执行结果等待CI。

<a id="c-direction概要でphrasingの設定を取得"></a>
## C++ Direction 概述 以 Phrasing 设置

遵守政策、长度、安定密度范围、扩展、圆角、能量、motif参考等。更新包括 CLI 例子和分数密度的候选人的比较。需要重新建造的公共结构变更。差距已测试,等待额外的CI。

<a id="c-direction概要からimprovisationのピッチ指定を取得"></a>
## 從 C++ Direction 概述中獲得 Improvisation 的 Pitch 指定

遵守政策、匹配源类型、Harmony Scale ID的字符顺序、明示Scale的主音、Pitch、随意标签以模型返回。CLI 案例比较对象中添加了 4 种方法参数。为了改变公共结构,使用方需要重建。差异已检查。执行结果等待。

<a id="c-direction概要から演奏ロールと音域を取得"></a>
## 從 C++ Direction 概述中獲得演奏角色和音域

将playingRole 和 pitchRange 的模型值添加到公开概述中,并在 CLI 例子中与原始Score 相匹配。其它类型的参数仍然公开。公共结构变更后,使用方将重建。差异已检查。等待更多。此前的phrasing列表值测试在CI 46245289218上通过了Ubuntu和macOS。

<a id="c-score概要でtrack-directionの時刻と種類を取得"></a>
## C++ Score 概述 查找 Track Direction 的时间和类型

Track 分别以宣言顺序返回Direction ID、类型、时间和标签,以无长度区分点与区域。更新了CLI例子与候选人Score的比较。参数的公开投影仍存在。公共结构变更后,使用方将重建。差距已测试,CI等待结果。

<a id="phrasingとvocalfreedomの対照試験を両osで確認"></a>
## 查看 phrasing 和vocalFreedom 的对比测试

在Ubuntu macOS的原始测试中,确认了短语长转(46245115825),未声明声音(46245173810),其他文档的替代短语(46245224766)的拒绝。正常的例子也被接受了。列表值的新CI 46245289218正在运行中。更新了 STATUS.json 和 SDK 兼容表。

<a id="cでphrasingの列挙値を検査"></a>
## 在 C++ 中测试phrasing 的列表值

固定核心的development、contour、energyShape 以独立的值集合相结合。在contour中有效的ascending 被放入energyShape 的拒绝例子与rising 的接受例子相反。差异已检查。执行结果等待。

<a id="vocalfreedomの候補phrase文書所属を対照試験に追加"></a>
## vocalFreedom的候选人 将句子文件附加到对比考试中

Voice 的 lyrics 文件中提到两个候选人的接收例和一个句子转移到另一个现有文件的拒绝例添加。Phrase ID 的存在确认与 Voice 文件中的属性区分。差距已测试,执行结果等待CI。

<a id="cでvocalfreedomのvoiceと歌詞候補を照合"></a>
## C++ 将 VocalFreedom 的 Voice 和 Lyrics 候选人联系起来

從相同的Track解決聲音,並檢查 lyrics、旋律政策、adherence、任意vocalizationKind。只需在 alternatives 中要求候选人,并将每个句子与 Voice 的 lyrics 文档相匹配。添加了正确的声音和未声明的声音对比考试。差距已测试,执行结果等待CI。

<a id="cでphrasing-directionの長さ密度motif参照を検査"></a>
## 用 C++ 来测试 Phrasing Direction 的长度、密度、动机参见。

跟随固定核心的phrasingDirectionParameters,检查 adherence,音乐属性存在,长度和密度的数字范围,motifRef的Phrase Template参见。长度上限等同接受例和逆转拒绝例添加。如圆角等列表值和vocalFreedom的详细信息留下。差异检查,等待。

<a id="cでpitchrangeとplayingroleのパラメーターを検査"></a>
## 在 C++ 中测试pitchRange 和 playingRole 的参数

检查音域的上限为0至127,上下顺序,严格/偏好,播放角色拒绝空字母。添加了同一匹点指定到上下限的接受例和只下限1的拒绝例。差异已检查。等待额外的考试。

<a id="vendor-directionの点と区間を混在させる入力を検査"></a>
## 检查输入将 vendor Direction 的点与区域混合

点指定添加了包括不透明数据在内的接收例和同一声明开始和期限附加的拒绝例。考试也确保不解释不透明数据的内容。差异检查,等待。此前的实效Key全区考试通过了CI 46244803566。

<a id="cでtrack-directionの点と区間の時刻を検査"></a>
## 在 C++ 中测试Track Direction 点和区域时间。

区分卖家点指定和范围指定,而其他方向也将开始和终端限制为安全的Tick范围。playingRole的终端将上限的候选人和超过1 Tick的候选人添加到对比考试。差异已检查。执行结果等待。

<a id="cでtrack-directionの宣言idを共通集合へ登録"></a>
## 在 C++ 中,将Track Direction ID 列入共享集合中。

将 Direction ID 与 Track、Clip、Note 等未经阅读的声明相结合,并将重新使用 Track ID 的候选人添加到拒绝案例中。差异已检查。等待额外的考试。此前的CI 46244669035、46244741717中,Harmony Scale 范围和全曲和明示Scale 的测试通过了Ubuntu MacOS。实效Key的全区间考试正在CI 46244803566上进行。

<a id="cでimprovisationの全区間にわたり実効keyを検査"></a>
## 在 C++ 中,在 Improvisation 的所有区域中进行实用密钥测试。

根据方向的开始和范围内的调整。如果在范围之外的终结Tick不顺利,接受并添加了拒绝的对抗测试,如果同一方向延迟1Tick不顺利。差异已检查。CI 结果未确认。

<a id="cでimprovisationの曲全体scaleと明示scaleを検査"></a>
## 在 C++ 中,查看 Improvisation 的全曲 Scale 和 显示 Scale

Core 5.4 继承的Direction 开始、期限和适应性检查,当SongScale 被选中时,需要现有全曲的 Scale。explicitScale 测试主音和 pitch。全曲Scale 沒有 和 顯示 Scale 的考試 添加。有效KeyScale区域的全部解决方案将面临未来目标。差距已测试,执行结果等待CI。

<a id="和声scale参照の欠落とdirection範囲外の重複を試験"></a>
## Harmony Scale 缺点参考和重复在方向范围之外的测试

除了指向的Scale 之外,Direction 添加了拒绝例子和相同重复的接收例子,在指向的半开放间隔之外。等待额外的考试。在 CI 46244442985 中,有效的Key 7模式通过了Ubuntu和macOS。差异已检查。

<a id="cでimprovisation-directionの和声scale重複を検査"></a>
## C++ 测试 Improvisation Direction 的 Harmony Scale 重复

按照《完整手册》第103条,解决 HarmonyScales 的参考,并检查在Direction 中交叉的半开放间隔。参考顺序反之亦然接收邻居区,重复拒绝的考试添加。差距已测试,执行结果等待CI。以前的7模式测试通过了CI 46244442985的Ubuntu,MacOS尚未完成。

<a id="実効keyの境界競合試験と和声の順序を両osで確認"></a>
## 实效Key的界限、竞争测试和和谐顺序在两台OS上验证

修正后,CI 46244373067 确认了 Harmony 对象的顺序、波音速度序列的忽视以及实效Key 的交换、未知模式、竞争和恢复。Ubuntu 和 MacOS 的原始测试已经完成。7 模式全件增幅的CI 46244442985 在确认时正在运行。更新了 STATUS.json 和相应表。

<a id="実効key-scaleで規定7モードを試験"></a>
## 用 Key Scale 测试 7 模式。

将 minor、phrygian、lydian、mixolydian、locrian 添加到现有 major 和 dorian,并将指定Tick 的完整 pitch 集合结合起来。未知模式和同时竞争的恢复案例也保持。差异已检查。此前CI 46244373067和额外考试的结果等待确认。

<a id="実効keyのciを止めていた和声試験データを修正"></a>
## 修正了已关闭CI的实效Key测试数据

CI 46244243771在两台操作系统上阅读了正常的Harmony顺序例子时失败。由於從同一Chord發生的兩個宣言都擁有相同的ID,所以他們將其分配為超過速度序列的獨特ID。差异已检查。修正后 Harmony 顺序、实效 Key 的验证等待CI。

<a id="c実効key-scaleの未知モード競合回復を試験"></a>
## C++ 实用 Key Scale 的未知模式、竞争和恢复测试

在未知模式和同一时间的Tick的多重调整中,未解决的继续,随后的单独调整将重新启动解决方案的候选OSTFP的CLI考试。差异已检查。CI 结果未确认。

<a id="実効key-scaleをcli例と候補試験に接続"></a>
## 将 Key Scale 连接到 CLI 案例和候选人考试

阅读例的任意 KEY_TICK 论点呼叫 API。候选人在OSTFP中直前交换C major、交换时D DC dorian、不调整开始时未解决。既存的分数 1 个输出力保持。差异已检查。考试结果等待了。

<a id="cで有効なkeyから規定のscaleを導出"></a>
## 在 C++ 中从有效的Key 引出规定的Scale

根据固定 5.4 文件的完整手册 §101 ,从指定的Tick的初始关键或即时调整引出7种默认模式。无調、未指定、未知模式、同時的競爭中,返回未解決。全曲的 Scale 和 Harmony Scale 是独立的 API。差异已检查。API独特的执行考试未进行。

<a id="曲全体のscaleのc出力を両osで確認"></a>
## 全曲 Scale 的 C++ 输出可在两台操作系统中验证

在 CI 46243959419 的Ubuntu 和 macOS 原始考试中,SongScale 与候选人得分相匹配。对 Harmony 区域、对象、Pitch 和 Boysing 进行验证的输出范围也被 SDK 响应表中列入。CI 46244027813 结合多对象顺序和速度顺序排序,在确认时正在运行。实用Scale的选择仍然存在。

<a id="和声概要で複数対象の順序と速度配列の省略を検査"></a>
## Harmony 概述 检查多对象的顺序和速度序列的忽视

同名候选人添加了与Note Chord Track的顺序相匹配的Scale和没有速度序列的Chord 调音。以元Score和CLI概述相匹配顺序和忽略。新的CI未被确认。此前的CI 46243873243中,重复点和零速度输出通过了Ubuntu MacOS。差异已检查。

<a id="c和声概要で曲全体のscaleを取得"></a>
## C++ Harmony 概述 获取全曲的 Scale

添加到 OstfScoreOverview 的任何 songScale 并返回歌曲中所描述的 ID、主音、pitch 标签。CLI 例子也出,加入了候选人Score。需要重新建造的公共结构变更。差异已检查。等待额外的考试。此前的CI 46243741183、46243805162中,分类对象和Pitch等输出通道也通过了Ubuntu和macOS。

<a id="c和声概要でボイシングを取得可能にする"></a>
## C++ Harmony 可用音响。

從 Chord 獲得所記錄的順序和任何速度順序。重复点,没有速度序列,保持个别的null,并将现有对比例和CLI输出合并。需要重新建造才能改变公共结构。差距已测试,执行结果等待CI。

<a id="cの和声概要から和声の主音根音音程を取得"></a>
## 從 C++ 的 Harmony 概述中獲得 Harmony 的主音、根音、Pitch

经过测试的Scale主音和Pitch,Chord的根音和基于Pitch反映在公开概述和CLI例子中。保持Pitch的顺序。更新了与候选人Score和出力相匹配的考试。由于公共结构变更,使用方将重建。差异已检查。CI 结果未确认。

<a id="cの和声概要でscale対象を取得可能にする"></a>
## 通过 C++ 的 Harmony 概述,可实现 Scale 对象。

在 Harmony 区域中,在种类和 ID 组中添加了 Scale 的明确对象。保持宣言顺序,CLI例子也将对象提交。候选人Score的出力图中添加了目标。为了改变公共结构,使用方需要重建。Pitch 主音的投影仍然存在。差异检查,等待。

<a id="cのscore概要からchordscaleの区間を取得可能にする"></a>
## 通过 C++ 的 Score 概述,可以获得 Chord 和 Scale 区域。

在 OstfScoreOverview 结束时,添加 Harmony 区域列表,并返回每个类型的宣言顺序 ID、开始、长度和随机标签。CLI 例子也输出相同的信息,并在 CI 中与候选人Score相匹配。由于公共结构的布局增加,使用方将重建。pitch 和对象的公开投影,实效 Scale 选项仍然存在。差异已检查。等待结果。此前的音响测试通过了CI 46243546410的Ubuntu MacOS。

<a id="cの和声参照と曲全体のscaleを両osで確認"></a>
## C++ 和谐 参见和整个歌曲的 Scale 在两台操作系统中查看

CI 46243278644、46243354963、46243414264、46243474208的原始测试通过了Ubuntu MacOS。不同品种的Scale 对象,Pitch 0 缺乏,全曲的Scale ID 冲突和Pitch 重复拒绝。最新的Chord音响测试正在CI 46243546410上进行中。STATUS.json 和 SDK 相应表中记录。

<a id="cで構造化chordとボイシングを検査"></a>
## 在 C++ 中测试结构化Chord和语音

参见 Core 5.4 的Chord,检查路径和字符组,基础字符,声音的字符和随机速度的响应。重复接收和零速度,并添加了测试拒绝与速度序列的长度不一致。差异检查,等待。

<a id="曲全体のscaleにもcの音程id検査を適用"></a>
## 全曲的 Scale 也适用 C++ 的 Pitch ID 测试

Core 5.4 的 song.scale 也适用 Harmony Scale 相同的字体和字体集的测试,并将 ID 列入共同声明集。正常例子,与Track的ID冲突,重复Pitch等拒绝测试添加。差异已检查。等待结果。

<a id="cで和声scaleの主音と音程集合を検査"></a>
## 在 C++ 中测试 Harmony Scale 的主音和 pitch 集合

遵循核心的spelledPitchClass和Scale的间隔,测试主音的字体和不重复的0到11的字体集,包括0。除0以外的候选人加入了与现有正常例相匹配。差距已测试,CI等待结果。Scale 的有效選擇是無目的的。

<a id="cで和声scaleの対象参照を種別とidで解決"></a>
## 在 C++ 中,Harmony Scale 以类型和 ID 解决对象参考。

Core 5.4 将 Scale 对象的 Section、Track、Clip、Chord 笔记粘贴并拒绝错误、种类差异或重复。将相同的Chord ID 作为Chord 引用的接收示例添加,并将被引用为笔记的拒绝示例添加。差异已检查。等待结果。有效的Scale选择和Pitch测试仍然存在。

<a id="c概要のid時刻照合に和声chordsとscalesを追加"></a>
## C++ 概述的 ID 和 时刻 附加 Harmony Chords 和 Scales

将 Core 5.4 继承的 Harmony 事件列入共同声明 ID,并在安全的 Tick 范围内检查时间。接受了独特的ID的Chord,并添加了拒绝与Track相同的ID的对抗测试。Harmony 对象参考/Pitch 的详细信息留下。差异已检查。执行结果等待。前空套件未宣言Slot和下方MPE的考试通过了CI 46243087225和46243013890的两台OS。

<a id="ドラムキットを指定できる推論trackをcで検査"></a>
## 可以指定鼓套件的推理Track 用 C++ 测试

遵循 Core 5.4 的 drumKitId 的描述,如果在被忽略的Track上只有PitchNote,则拒绝指定套件。包括空Track和Slot在内的Track处理保持。拒绝的例子加入了CI。差异已检查。执行结果未确认。

<a id="ドラムキットのnote所属を対照試験に追加"></a>
## 将 Drum Kit 的 Notes 添加到对比考试中

在同一分数内宣布的Sound Slot 已被注明,并添加了一个测试,仅在指定套件的成员时返回概述。只改变套件列表,区分Slot的存在和套件属性。差异已被测试,CI结果未确认。

<a id="cでドラムキットのsound-slot参照とtrack所属を検査"></a>
## 在 C++ 中,查找 Drum Kit 的 Sound Slot 参考和 Track 属性

Core 5.4 继承的drumKit 的 ID 和 Sound Slot 列表,并发现使用未宣布插槽、未宣布套件和套件外插槽的笔记。空套件接受并拒绝未知Slot的对抗考试添加。差异已检查。执行结果等待。

<a id="mpe下側ゾーンのメンバー対照試験を追加"></a>
## MPE 附加下方区域的会员对比考试

上方区域的会员接收和拒绝大师通过CI 46242855732和Ubuntu macOS。如果在下方区域宣布一个会员,接受频道2并添加了考试拒绝在一般MIDI范围内的3个非会员。差异已检查。新考试等待。

<a id="cのmidi-note参照と明示チャンネルを両osで確認"></a>
## 在 C++ 中查看 MIDI Note 参考和显示频道

在 CI 46242707208 检查了 MIDI 事件的笔记参考,并拒绝跟踪 ID。在 46242779192 中,Note 接受了 16 频道,拒绝了 17。兩個OS的原始考試通過。MPE 會員的 CI 46242855732 在確認時進行。STATUS.json 和 SDK 相应表中记录了验证范围。

<a id="cでmpe-noteの明示チャンネルをゾーンと照合"></a>
## 在 C++ 中,将 MPE Note 的显示频道与区域相匹配。

Core 5.4 Complete Manual 根据第 93 至 94 条计算会员频道范围。接收了上方区域的频道15并添加了对抗测试,拒绝了Master16作为Note的清晰频道。频道的处理方式没有改变。差异已检查。新考试等待。此前的CI 46242525094在原始和分发的两种操作系统中都成功,MIDI时钟和Pitch Bend值测试也成功,在46242582254和46242641234的两种操作系统中都成功。

<a id="cでnoteに明示されたmidiチャンネルを検査"></a>
## 在 C++ 中检查在笔记中显示的 MIDI 频道

Core 5.4 按照 1 到 16 的规定,通过接受 16 频道并拒绝 17 的对比测试。由Track继承和MPE成员的有意义的解决方案尚未实施。差异已检查。等待额外的考试。

<a id="cでmidiイベントのnote参照を解決"></a>
## 在 C++ 中解决 MIDI 事件的 Notes 参考

将 Core 5.4 的 MIDI 事件的 targetNoteId 连接到 Score 中的 Notes,并拒绝其他有效 ID。此外,您还可以查看没有参考的程序变更和频道模式。Pitch Bend 的有效性测试和同一事件指向 Track ID 的拒绝测试。频道皮奇的意思是整合性。差异已检查。执行结果等待。

<a id="cでmidiイベント型ごとの値を検査"></a>
## 在 C++ 中测试每个 MIDI 事件类型的值

以 6 个事件类型进行测试所需的全数值。Control Change 和 Channel Mode 区分控制器范围,Pitch Bend 可分为 14 位元。16383和16384的对比考试添加。物理输出、频道解决、参考笔记的含义整合性仍然存在。差异已检查。执行结果等待。

<a id="cでmidiイベントのid絶対tick明示チャンネルを検査"></a>
## 在 C++ 中,检查 MIDI 事件的 ID、绝对点击、显示频道。

Core 5.4 的 Clip 相对起点可以转换为在 Score 上位置的范围内进行测试,如果绝对位置不负,则允许负相对起点。MIDI 事件 ID 与未经阅读的声明相匹配,显示频道为 1 至 16。以0 Tick的得分接受,并添加了1 Tick拒绝的对比考试。事件类别的其他值和路由测试将留下。差距已测试,执行结果等待CI。

<a id="cでtrackのmidiモードとmpeゾーンを検査"></a>
## 在 C++ 中测试跟踪的 MIDI 模式和 MPE 区域

Core 5.4 继承的trackMidi 和 mpeSettings 的条件,查找频道 1 至 16,每个模式的独家设置,MPE 上/下和会员数量 1 至 15.MPE成员15和16的对比考试添加。差距已测试,执行结果等待CI。事件单位的MIDI检查仍在继续。

<a id="c-score概要で論理midiバス参照を検査"></a>
## C++ Score 概述 逻辑 MIDI 巴士参考测试

阅读 Core 5.4 继承的 midi.buses,并在同一分数中解决 Track 的任何busId。巴斯ID符合主要声明。只改了巴士宣言的接受和拒绝对抗考试。MIDI 模式、事件意义验证、物理端口分配不适用。差异已检查。执行结果等待。此前的 ID 控制测试,CI 46242292311 确认通过了 Ubuntu 原产地。

<a id="c歌唱カーブの制御点検査を読みやすく整理"></a>
## C++ 歌曲卡布的控制点测试很容易阅读

从Vocal Performance的参考解决方案中提取了控制点测试到函数。皮奇曲线将目标笔记的区域交给,而面向曲线则不会交给区域。诊断和检查条件保持。差异已被检查,后的CI结果未确认。此前的CI 46242212100中,对资产 ID 的交换和反对冲突通过了Ubuntu。

<a id="調変更と素材宣言の固有idを受理する対照試験"></a>
## 交换和资产声明的独特ID接受的对抗考试

对于跟踪和重复拒绝的例子,只添加了单独命名ID的调整和资产声明的正常例子。差异已检查。执行结果等待。此前的CI 46241991617的Ubuntu macOS确认了Clip的最大安全终端接收和超过1 Tick的拒绝。

<a id="調変更の衝突例を正しいキー構造に修正"></a>
## 修正调整冲突例到正确的密钥结构

前考的合成对象不完整,身份验证前的结构测试也可能失败。根据候选人Core,他设置了状态和字符的tonic,并将Track和资产声明的ID冲突添加到考试中。差异已检查。修正后考试等待。以前的CI 46241991617通过了Ubuntu的Clip终端过度拒绝和上限接受。

<a id="c-score概要のid照合に調変更と素材宣言を追加"></a>
## C++ Score 概述的 ID 附加和添加资产声明

正如Rust概述一样,调整和Core的资源的ID与主要声明相匹配。添加了对候选人OSTFP的拒绝考试,以便通过调整 Track ID 重新使用。对资产的黑客和依赖关系进行检查的处理与不同。差距已测试,额外的考试等待CI。

<a id="cの歌詞なし候補とclip終端超過の検証状況を更新"></a>
## C++ 的 Lyrics 没有候选人和 Clip 终端过渡的验证状态更新

lyrics 未宣言的声音没有区块的参考拒绝确认在CI 46241791277的Ubuntu macOS。Clip 终端过渡拒绝已在 CI 46241924973 的 Ubuntu 上确认,macOS 正在运行中。最终的任何对比考试都在CI 46241991617上进行。更新了 STATUS.json 和 SDK 兼容表。

<a id="最大安全tickちょうどで終わるclipの対照試験"></a>
## 最大安全点击即将结束的Clip对抗测试

開始 1 Tick 早期和終端最安全的Tick 相匹配的正常例子,加入了否認終端超過的现有試驗。差异已检查。执行结果等待。在前面的CI 46241702278中,MacOS方面也检查了匹配控制点的边界和呼吸强度。

<a id="cで安全なtick範囲を越えるclip終端を拒否"></a>
## 拒绝在 C++ 中超越安全的Tick范围的Clip终端

剪辑开始和长度组合,如果两者单独在范围内或终端超越最大安全Tick,拒绝。添加了最大Tick的返回测试,放置1个空片长度。差异已检查。等待额外的考试。lyrics 未宣布无封锁的投票候选人在CI 46241791277的Ubuntu确认拒绝。macOS 已保留。

<a id="ピッチ制御点の対照試験をubuntuで確認"></a>
## 在Ubuntu上查看Pitch控制点的对比测试

在CI 46241702278的Ubuntu原始测试中,受害者接受了注明开始Tick的控制点,并拒绝了结尾Tick的控制点和呼吸强度。MacOS 正在等待。lyrics 没有参考测试CI 46241791277 也未在确认时完成。在 C++ README 中,阅读时的 lyrics ・歌曲参考和诊断范围。

<a id="歌詞ブロックなしのscoreでも歌唱参照を検査"></a>
## lyrics 没有区块的Score 歌曲参见检查

lyrics 没有区块的Score 也测试了Vocal Performance。没有声音声明,歌曲引用的案例添加到回归考试中。差异已检查。等待额外的考试。此前的CI 46241647343在Ubuntu上通过了呼吸强度范围之外的拒绝。

<a id="ピッチ制御点の開始tickと終了tickを対照試験で確認"></a>
## 点击控制点的开始点和结束点在对比考试中确认

对于对象笔记的终点Tick中放置的控制点的拒绝,添加了与同一个候选人单独转移控制点到Tick的正常例子。比较半开放间隔的两端。终止Tick的拒绝是CI 46241574737通过Ubuntu,macOS等待库。对比考试和强度考试未确认。差异已检查。

<a id="cで歌唱イベントの強度を検査し先行ciを確認"></a>
## 在 C++ 中,检查歌曲事件的强度,并预先确认CI。

Technique Breath Event 的任何强度限于 0 至 1 的数字。添加了呼吸强度1.5的拒绝测试,并进行了差异测试。新考试等待。46241157184通过了两台OS的原始和分销审查。46241230316和46241314997通过了两台OS的原始测试,明确表示Note属于矛盾和phoneme的未知Note拒绝。歌曲卡布控制点的CI 46241574737在确认时尚未完成。

<a id="cで歌唱カーブの制御点と値を検査"></a>
## 在 C++ 中测试歌曲的控制点和值

检查补充方式、匹配单位、表情参数、不空的上升顺序控制点、Clip时间范围、表情值0至1。点控制仅限于对象笔记的半开放间隔,并将终端点添加到拒绝测试中。差异已检查。原生CI等待结果。

<a id="cで同時刻の音素順序を照合"></a>
## C++ 将同时的 phoneme 顺序列入

在同一声音的同时组中重复明确命令,并与Rust相同拒绝明确和忽视的混合。与不同ID相同时刻和命令的phoneme的候选人OSTFP添加到回归考试。差距已测试,执行结果等待CI。基因控制点和值测试仍存在。

<a id="cで音素技法呼吸イベントの時刻を検査"></a>
## 用 C++ 测试 phoneme 技术和呼吸事件的时刻

确保事件的开始不超过0点点,并且具有正长度,并且不会超过剪辑的终端。添加了从剪辑结束开始的呼吸事件拒绝的例子。同時的 phoneme 順序和碳控制點及值的檢查仍存在。差距已测试,额外的考试等待CI。

<a id="cで歌唱カーブ技法の対象noteを照合"></a>
## C++ 中的歌曲卡布技术的对象笔记

Pitch Curve 的对象是属于Vocal Performance的Pitch Note,拒绝将Pitch Curve 重复到同一笔记。Expression Curve 和 Technique 确认属性,如果对象明确。包括 Breath Event 等各式各樣的事件 ID 也會被列入。不知不觉的Pitch Curve对象的返回测试添加。差距已测试,额外的考试等待CI。时间、控制点和值的检查仍然存在。

<a id="cで音素イベントの歌詞unitとnote所属を検査"></a>
## 在 C++ 中检查 phoneme 事件的 lyrics Unit 和 Notes 属性

phoneme 事件的 Units 与 Voice 的 Lyrics 文档相匹配。如果没有明确的笔记列表,请使用语音和Clip内笔记的集合,以便将任何笔记的 phoneme 参见。已添加了未知的Note拒绝考试。phoneme 的时间、值和其他歌曲事件将以未来为主题。差异已检查。等待额外的考试。经过对比测试的修正后,CI 46241157184的Ubuntu原产地工作通过了。

<a id="歌詞アラインメントとvocal-performanceの明示note所属を照合"></a>
## lyrics 和Vocal Performance 的清晰笔记

如果指定声音的序列参见相同的剪辑中的笔记,则检查Vocal Performance的明确笔记列表是否包含该笔记。只指定另一个实存在笔记的候选人被添加到拒绝考试。使用的秘密属性事件检查未实施。差异已检查。等待确认。

<a id="special-tracksなしのci対照試験をcli出力に合わせる"></a>
## 与CLI输出相匹配的CI对比测试没有特殊轨道

在Ubuntu CI 46241010030上,C++的构造和候选OSTFP的阅读成功,但对比案例的JSON比较失败。概述 CLI 将预期值与实际输出合同相匹配,因为在特殊轨道列表空缺时会错过关键。下一个失败时记录案例名称和观测值。差异已检查。修正后的CI未确认。

<a id="c-score概要に歌詞アラインメント参照検査を追加"></a>
## C++ Score 概述中添加 Lyrics 序列参考测试

解决任何单元、笔记、语音参考。如果要清晰的声音,则会与Unit的lyrics文档和Note的Track相匹配。已添加了未知的Note拒绝考试。由安排的Vocal Performance的沉默的Note属性不响应。差异已检查。执行结果等待。

<a id="c-score概要で歌詞phraseunitの親参照を確認"></a>
## C++ Score 概述 Lyrics Phrase·Unit 的父母参考

从 Phrase 到 Lyrics 文档,从 Unit 到 Phrase 的参考解决,并将两份声明的 ID 列入共同集合。被指定为未知父母的候选人OSTFP添加到CI拒绝考试。阿里安特不受影响。差距已测试,执行结果等待CI。此前的CI 46240807751拒绝在Clip中重复Voice。

<a id="special-tracksなしの歌唱付きscoreを受理する対照試験"></a>
## Special Tracks 无歌曲Score接受对抗考试

只剩下特殊轨道的正确参考候选人OSTFP添加。与现有试验拒绝未知的组成笔记,如果有正常的歌曲参考,检查Special Tracks列表可以阅读空白的概述。差异已检查。等待额外的考试。在以前的CI 46240737614中,与Special Tracks的候选人失踪的笔记拒绝通过了Ubuntu和macOS。

<a id="歌詞を含むscoreでspecial-tracksがなくても歌唱参照を照合"></a>
## lyrics 含的Score 與特別 Tracks 無需歌曲参照

在Lyrics 区块的Score 中,无论有 Special Tracks,都适用于Lyrics 文档、Voice、Vocal Performance 的阅读测试。从现有未知的Note测试中添加了例子,除了Special Tracks。lyrics 无区块的路径, lyrics 安排和事件详细信息是未来的目标。差异已检查。执行结果等待。

<a id="同一clipで同じvoiceを使うvocal-performanceの拒否試験を追加"></a>
## 在同一剪辑中使用相同的声音添加Vocal Performance拒绝测试

将相同的Voice分配给另一个ID的Vocal Performance,并添加了拒绝在Clip中重复Voice的情况。差异已检查。执行结果等待。此前的CI 46240620609拒绝在Ubuntu和macOS中对Voice和Track的声明ID冲突。

<a id="c-special-tracks読取でvocal-performanceの所属を検査"></a>
## C++ Special Tracks 查看语音性能

检查音频属于相同的Track,在Clip中不会重复音频,并显示在相同的Clip中有明确的笔记参考。Vocal Performance ID 也符合已阅读的声明。候选人OSTFP添加了拒绝考试,设置未知的笔记。来自安排的附属输出、事件时间和参数检查以及没有特殊轨道的路线不符合。差距已测试,执行结果等待CI。

<a id="sectionのid衝突拒否を両osで確認"></a>
## 部分的 ID 冲突拒绝在两个操作系统中确认

在 CI 46240480301 的Ubuntu macOS本地测试中,确认拒绝跟踪和Section的ID冲突。lyrics 文件的额外拒绝案例通过了CI 46240549941的Ubuntu,MacOS在确认时正在运行。声拒绝案例的CI 46240620609 未完成。接下来,除了 C++ 概述的 ID 合并之外,还可以确定Vocal Performance 的 Voice 和 Note 是否属于正确的 Track Clip。

<a id="cのspecial-tracks読取でvoiceと他の宣言とのid重複を拒否"></a>
## 拒绝在 C++ 的 Special Tracks 阅读中与 Voice 和其他声明的 ID 重复

在解决 Special Tracks 时,将阅读的 Voice 添加到共同 ID 附件中。留下现有语音参考,并添加到CI的拒绝例子,以添加与Track相同的ID的语音。差异已检查。新考试等待。在以前的CI 46240419559中,Track 和 Clip 的冲突拒绝通过了 Ubuntu 和 MacOS。

<a id="cの共通宣言id照合をsectionと歌詞文書へ拡張"></a>
## 将 C++ 的共同声明 ID 连接扩展到 Section 和 Lyrics 文档

已在概述中阅读的Section 和 lyrics 文件包含在主要声明 ID 附件中。添加到CI考试的输入,以重复Track和Section的ID,并保持现有lyrics参考。lyrics 文档的合并适用于解决主要 lyrics 或 Special Tracks 的阅读路径。差异已检查。再考的结果等待。

<a id="c-score概要の主要な宣言で種類をまたぐid重複を拒否"></a>
## C++ Score 概述的主要声明拒绝重复类型的 ID

就像Rust一样,Sound Slot Track Clip Note 与同一声明 ID 集合相匹配。参考的解决点将继续根据声明类别确定。添加了候选人OSTFP拒绝考试,将相同的ID放在Track和Clip上。差异已检查。执行结果等待。

<a id="c-score概要でtrackをまたぐclip-id重複を拒否"></a>
## C++ Score 概述 拒绝重复 Clip ID 以跟踪

Clip ID 已扩展到全Score。在不同的跟踪中放置相同的Clip ID,并将额外侧笔记空白的候选人OSTFP添加到返回考试中。差异已检查。CI 46240352954的Ubuntu MacOS本地测试。

<a id="c-score概要でclipをまたぐnote-id重複を拒否"></a>
## C++ Score 概述 拒绝重复 Note ID 以复制剪辑

在 Score 中插入 Not ID 并在 SDK.INVALID_STRUCTURE 中拒绝同一 ID。在另一个Clip ID中添加了同一笔记的候选OSTFP回归考试。差异已检查。CI 46240211757的Ubuntu MacOS本地考试。此前的CI 46239773895 通过了 Ubuntu MacOS 的原始和 npm 轮配的所有 4 个工作。

<a id="cでspecial-tracksと追加のcore宣言を照合"></a>
## C++ 与特殊轨道和额外的核心声明相结合

与 Rust 概述相比,我们添加了 Provenance 记录、Presentation 角色、Phrase Library、Generation 过程、Clip Choice 组和候选人。Clip Choice 重新使用候选人 ID 的输入添加到 C++ CI 的拒绝例子中,只有同一结构的 ID 与不同的阅读成功例子相匹配。此输入用于概述的ID测试,而不是完整的方案合适例子。CI 46240003804的Ubuntu 和 macOS 原始工作中,两件案件都经过了。

<a id="製品非依存の配布監査をubuntumacosで確認"></a>
## 在Ubuntu、macOS中查看非依赖产品分销评估

0c7b444的CI 46239525070分离npm轮的分布工作,原生候选人工作通过了两台OS。SDK 回应表的开始更新到现行审计。另一个CI 46239773895 包括未知的 C++ 回归测试在确认时正在运行。官方版本的全部适用性仍未确认。

<a id="c概要で未知データと宣言idを区別する回帰試験"></a>
## C++概述区分未知数据和声明ID的回归测试

如果您将相同的 ID 放在已知的替代曲名声明中,则拒绝,如果您将其放在未知的 meta 数据中,则 CI 会检查候选人的OSTFP 概述是否一致。SDK 的有限阅读操作,不确定未知字段的图表兼容性或保存。CI 46239773895的Ubuntu macOS本地工作,通过了与已知宣言的冲突拒绝和包括未知领域的候选人的概述一致。

<a id="cのspecial-tracks-id衝突検査を相互運用ciで確認"></a>
## C++ 中的 Special Tracks ID 冲突测试与相互操作的 CI 进行验证

候选人将Core的Special Tracks个人资料和每个声明的ID与主题范围曲名、lyrics、track、note等的Core声明相匹配。在 CI 46239525070 的 Ubuntu 和 MacOS 两项工作中,确认了 TypeScript 生成候选人的阅读和替代曲名重复个人资料 ID 并拒绝重新计算 Manifest 的输入。全Core宣言的覆盖检查将继续工作。与CI的npm 轮分发工作正在此记录时进行。

<a id="共通編集操作の名称とabiの位置付けを明確化"></a>
## 共同编辑操作的名称和ABI的位置明确

OSTF Tools 草案和 SDK 指南将其列入操作名称,并将尺寸添加和笔记分配的个别 IID 列为与先前草案相匹配的路径。共同的提议转移为新操作的入口,现有识别和公开信号保持。进行了差异检查。

<a id="sdkと適合検証を製品非依存に統一"></a>
## SDK 和符合性验证与产品不依赖的统一

随后,Studio专用适配器接收程序被删除,分销验证器的产品分辨率和旧产品专用报告的阅读分区被删除。若要重新验证旧报告,则使用其生成时的验证器。测试和样品的主机扩展使用示例名称空间,保持SDK的公开信号,OSTF的计划和现有文件中的任何主机扩展处理。开发计划和发布条件是标准合同和独立主机相互运营的标准。我检查了两个改编的JavaScript的结构和Git的差异。接下来,我们将查看现行分配审查的CI结果。

<a id="c-score概要にspecial-tracksの読取と参照解決を追加"></a>
## 在 C++ Score 概述中添加 Special Tracks 阅读和参考解决方案

lyrics·语音科拉斯的声明顺序获取, lyrics 文档和语音响应、语音的轨道和语音科拉斯的声明相匹配。TypeScript 生成候选人共同输入,Ubuntu MacOS 的 CI 46239154777 通过了无压缩、Deflate 阅读和未解决的角落参考拒绝。整个分数的ID冲突和歌曲事件的意义测试在这个C++概述的验证范围之外。

<a id="cで主旋律トラックと主要歌詞文書を解決"></a>
## C++ 解决主旋律 track 和主要 lyrics 文档

将 primaryMelodyTrackId 和 primaryLyricDocumentId 添加到候选人的评分概述中,并将其与已宣布的 ID 相匹配。更新 Manifest 黑客的输入,如果没有参考点,则返回 SDK.UNRESOLVED_RESOURCE。修复了考试的hashlib进口缺陷,并从直前的内容恢复了编辑时暂时空白的CI文件。修正后,在CI 46238810857上,Ubuntu MacOS的原始测试通过了。特殊轨道的C++概述将是未来目标。

<a id="macosでもネイティブsdkの候補ostfp読取を検証"></a>
## macOS 查看原始 SDK 的候选人OSTFP 阅读

在Ubuntu和macOS都运行了相同的原住民候选人工作,并在CI 46238151086取得了成功。在 macOS 中,使用OpenSSL 3以CMake构建C++ Reader,并测试了存储和Deflate候选人的OSTFP概述和Manifest黑客不一致的拒绝。在Rust中,通常的测试和TypeScript生成候选人的相互操作进行了。将 macOS 的实验记录添加到两种语言的对话表中。

<a id="c-readerがzipとして正常なscoreのハッシュ不一致を拒否"></a>
## C++ Reader 拒绝像 ZIP 那样正常的 Score 黑客不一致

添加空白到候选人Score,保持JSON内容,并创建更新Deflate和ZIP CRC的输入。Manifest的Score SHA-256没有更新,Linux的C++ Reader没有返回SDK.INVALID_MANIFEST并输出概述。GitHub Actions 46237998121的原始测试通过了。

<a id="linuxでcパッケージreader全体をビルド実行"></a>
## 在Linux上构建和运行全 C++ 包Reader

在Ubuntu的CI 46237822887中,使用JSoncons 1.5.0的固定命令、系统zlib、OpenSSL 3构建了CMake的Reader和例子。TypeScript 创建的候选人OSTFP 和其成员的字体保持Deflate 重新压缩版下载,并将版本、曲名、PPQ、轨列表和剪辑数量与旧Score相匹配。编辑和全部意义的检查在这些证据范围之外。

<a id="cの素材識別をopenssl-3でlinuxに接続"></a>
## 使用 OpenSSL 3 连接到 Linux 的 C++ 资产识别

在 C++ 的任何包 Reader 配置中,选择 Windows 的 CNG 和其他 OpenSSL Crypto 环境。在Ubuntu的CI 46237621338空白、二元16 MiB超過SHA-256、TypeScript生成候選人OSTFP的Score 成員一致,錯誤的長度和拒絕的黑客確認。包括 jsoncons 和 zlib 的CMake 包 Reader 整个 Linux 构建未执行。

<a id="linuxでc17とtypescript候補ostfpのzip読取を照合"></a>
## 在Linux中使用C++17和TypeScript候选人OSTFP的ZIP阅读

在Ubuntu CI 46237391416中,C++17的ByteSequence和存储的ZIP测试进行了,并通过了TypeScript生成候选人的OSTFP的原始Byte保持,本地和中央目录,CRC异常和输入上限测试。在Linux中确认的范围是可携带的ZIP层,使用Windows CNG和外部JSON依赖的Manifest验证不适用于此工作。我在反应表中记录了实验。

<a id="linuxでrustプレビューとtypescriptの候補ostfpを照合"></a>
## 在Linux中使用Rust预览和TypeScript的候选人OSTFP

在 Rust 1.85.1 中,有 18 次常规测试和 1 次单独的互动测试成功阅读了 TypeScript 生成的候选人OSTFP。候选人保持ZIP,评分概述,准备会议的Visit路线,包装证据确认。GitHub Actions 的 Rust Jobs 141265607202 已被列入相应表中。此前的委员会9ce59b3的隔离分配审查也通过了Ubuntu和macOS,确认了评论的Score提取和未列出的路径拒绝。

<a id="レビュー抽出後の修正と候補移行を通しで確認"></a>
## 评论提取后通过修正和候选转会确认

提取了转移保留的Score,在测试中明确和修正了意图的声音,并创建了一个新的OSTFP,更新了Score束缚的SHA-256。在两SDK中,重新规划已成为适用,转向草案、候选人、歌曲参考的重新审查、修正版ZIP的完整恢复确认。原来的不整合的ZIP工作也被保留了。Windows 的目标测试通过了两SDK。

<a id="移行診断からレビュー用scoreを取得する手順を整備"></a>
## 从过渡诊断中获得评论的Score的程序安排

开发者指南添加了计划移民的诊断位置、原始提取和编辑后重新检查的程序。在指定未列出的路径时,我将诊断修正为Score的常见声明,并确认Windows的CLI两者都无法产生输出。此案被添加到隔离分配审查中。

<a id="移行保留時にレビュー用score原本を抽出"></a>
## 在转移保留时,为评论提取Score原件

从 5.4.0 OSTFP 保留了转移的歌曲参考,以便在现有评论提取合同和CLI中获得Score的完整工作。在两SDK的对象考试中,确认了原始一致和提取上限。兩個Converter CLI 都報告了相同的Score 输入識別符,並確認了在 TypeScript CLI 中,已有的出力被上寫拒絕。隔离分配审计中添加了CLI的提取和上写拒绝。

<a id="歌唱参照の移行診断に実フィールドのjson-pointerを追加"></a>
## 添加 JSON Pointer 实场到歌曲参考转移诊断

在Lyrics 和VocalPerformance的未解决语音参考中,两个SDK的过渡前诊断指的是对象领域。在 Windows 中,TypeScript 构建和 SDK 都经过了对象测试,并确认CLI 转换器将返回 /tracks/0/clips/0/vocalPerformances/0/voiceId。此外,该预期也增加了隔离分配审计。

<a id="隔離converterで歌唱参照の移行拒否を検証"></a>
## 隔离转换器检查歌曲参考转换拒绝

5.4.0 使用 OSTFP 的未解决语音,转换器的计划移民和移民编辑将相同的资产识别、Score 通道诊断代码返回并添加到分布审计中保持输入而不产生输出的情况。通过了Windows的CLI验证和使用隔离SDK的Ubuntu macOS的CI 46236144103。

<a id="未解決の歌唱参照を54移行前に診断"></a>
## 5.4 转移前诊断未解决的歌曲参考

在转移之前,确定没有特殊轨道的 5.4.0 Core 和 OSTFP 与 Validator 相同的参考测试。未解决的参考被报告为语音参考 - unverified,在OSTFP中保持Score通道和诊断。TypeScript 构建和对象测试,Python 的全部 49 件都通过了。确认,在两SDK中将保留包装转换。

<a id="隔離validatorの歌唱参照回帰を両osで確認"></a>
## 隔离Validator的歌曲参考回归确认在两个OS

为 5.4.0 和候选 6.0.0 添加了独立文档和 OSTFP 用例，其中 Voice 无法解析且没有 Special Tracks。隔离安装的 npm 包与 wheel 验证器给出相同退出码、诊断阶段和诊断码。GitHub Actions 运行 46235513567 中的 Ubuntu 和 macOS 分发审计全部通过。SDK 覆盖表已记录这些实测结果。
