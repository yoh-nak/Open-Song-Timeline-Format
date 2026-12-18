<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-021.md)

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

[全部记录](PROGRESS.md) · 2001–2100

<a id="プロジェクトのクリップidを使って4小節を生成する"></a>
## 使用项目的片段 ID 生成四小节

在 develop `8714ded1`。作曲示例接受不同于模板的片段 ID。默认 ID 覆盖目标小节时沿用，否则仅在恰有一个有效空片段覆盖整小节时选用。Windows 分发测试中，前奏有默认 ID 而下一小节使用另一片段，片段提前 120 tick 起始时首音保存在片段内 Tick 120。第四小节有两个候选时不输出并保留输入。JavaScript 与 Python 输出完全一致。更新四语步骤与 API 示例链接。正式发布仍暂缓。 [片段与生成范围](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-after-an-intro)

<a id="イントロを残して2小節目から4小節を生成する"></a>
## 保留前奏并从第二小节生成四小节

在 develop `900e0e10`。JavaScript 和 Python 作曲示例新增 `--start-tick`。使用带 3/4 前奏且 480 PPQ 的 Core 从 Source Tick 1440 生成 C–F–G–C，保留前奏 G 和主旋律音符。Windows 安装的 macOS 分发两套 SDK 输出完全一致，拒绝与现有和弦重叠或起于小节中间。两 Validator 检查输入输出均零诊断。独立 Portable DSP 试听使用 257 与 4096 帧块时，308,571 帧立体声 WAV 一致。更新示例、四语说明与分发测试。下一步检查 Actions 分发测试。正式发布仍暂缓。 [前奏后生成与试听](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-after-an-intro)

<a id="portable-dspのソースzipからwav検証を再現する"></a>
## 从 Portable DSP 源码 ZIP 复现 WAV 验证

在 develop `4b6a0cd1`。核对 Portable DSP 源码 ZIP 及 135 项成员哈希。Windows 从解包源码构建 C ABI，14 项原生测试和八项安装后 WAV 低通通过。Actions 通过独立 DSP、Windows 与 macOS WAV、Linux CLAP 与验证器及 Windows 与 macOS SDK 分发。Ubuntu 分发在文档检查停止。补译五条 WAL 保存、失败重试及撤销重做记录，四语核对档案 015 前 70 条的 280 项标题与链接。缺译从 255 降至 204。下一步处理不同 OSTFP 使用相同未用操作 ID 的冲突。正式发布仍暂缓。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47625316294)

<a id="portable-dspのwav処理でフォーマットの矛盾を拒否する"></a>
## 在 Portable DSP 中拒绝矛盾的 WAV 格式字段

在 develop `42cddc8f`。GitHub Actions 通过独立 Portable DSP、Windows 和 macOS WAV、Linux CLAP 与验证器。Python C ABI 示例在处理前拒绝容器宽度、有效位、帧宽及字节率之间的矛盾。有效扩展 PCM16 可处理，CLI 与 MCP 再次确认 24-in-32 与三字节打包 PCM24 输出一致。Windows 八个 WAV 测试套件通过 38 项，四语手册核对 321 个既有代码示例和 231 个锚点。下一步核对本次 CI，并从档案 015 的四条 WAL 重做保存记录继续。正式发布仍暂缓。 [WAV 处理步骤](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

<a id="portable-dspのwav処理で不完全なフレームを拒否する"></a>
## 在 Portable DSP WAV 处理中拒绝不完整帧

在 develop `693fc5f6`。Python C ABI 示例在处理前检查帧对齐。此前立体声 PCM16 会静默截去尾部；修复后拒绝额外一字节、一个声道额外样本与声明的部分字节缺失，均不写输出。Windows 八个 WAV 测试套件共 36 项通过，正常 PCM24、24-in-32 和奇数长度 RIFF 填充下 CLI 与 MCP 一致。图示仍适用，四语手册新增说明。下一步核对 WAV CI。正式发布仍暂缓。 [WAV 处理步骤](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

<a id="macosで作成したsdk配布物をwindowsで再検証する"></a>
## 在 Windows 复验 macOS 构建的 SDK 分发包

在 develop `36060edf`。API 索引修正后 Windows 与 macOS 分发通过。Ubuntu 通过隔离安装与架构验证，保存产物后停在翻译与履历检查。核对 macOS npm 与 wheel 的提交及哈希后在 Windows 离线安装。SQLite 精确重发、跨语言接管、保存冲突、响应丢失恢复与乱序事件均通过，两个检查点哈希与 macOS 记录一致。独立 Portable DSP、WAV、CLAP CI 通过。补译档案 015 四条，四语核对前 65 条的 260 项标题和链接。缺译从 291 降至 255。下一步核对 WAL 重做保存及四条记录。正式发布仍暂缓。 [macOS SDK 分发包](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

<a id="配布sdkで実vst3の同期と保存復旧を再検証する"></a>
## 使用分发 SDK 复验实机 VST3 同步与保存恢复

在 develop `77d5cf05`。从 Ubuntu 产物 `15975421026` 将 npm 与 Python wheel 安装在 Windows 隔离环境。实机 VST3 在独立 Core 与含音频 OSTFP 通过。核对重连、拒绝旧通知和提案、WAL 冲突和响应恢复、撤销重做完整恢复 ZIP，以及两套 SDK 重载时保留素材。档案 015 补译五条，四语核对前 61 条的 244 项链接和标题，仍缺 291 个片段。下一步检查分发作业并翻译拒绝包含相同音符的旧修订视图。独立 DAW、AAX 宿主支持及正式发布仍暂缓。 [所用 CI 产物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="共通操作照会のpython-api実例リンクを再生成する"></a>
## 重新生成通用操作发现的 Python API 示例链接

在 develop `8b7c26e4`。重新生成导致 Windows、macOS 和 Ubuntu 分发作业停止的 Python Tools API 索引。`negotiate_draft_tool` 示例现指向验证操作声明的外部宿主检查器。不带 `--write` 复查确认仅变更一个示例链接。下一步核对三平台分发作业。正式发布仍暂缓。 [Ubuntu 停止位置](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834820)

<a id="形式をまたぐ即時編集プロファイルを草案化する"></a>
## 起草跨格式即时编辑配置

在 develop `1ccf3631`。macOS Actions 作业 `145999834785` 通过加入操作查询的 JavaScript 参考宿主、实机 AUv3 和 MCP 保存测试。目录草案在现有带类型提案上增加可选配置，定义宿主声明、原生读回、重试与撤销及支持声明所需验证。核对四语视图及执行链接。下一步在独立 DAW 双设备试验中检查实际读回或 PCM 及对另一设备的影响。独立 AAX 宿主支持及正式发布仍暂缓。 [即时编辑配置草案](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile)

<a id="外部ホストが宣言するプラグイン編集操作を照会する"></a>
## 查询外部宿主声明的插件编辑操作

在 develop `d7485836`。macOS GitHub Actions 作业 `145998982667` 通过 JavaScript 参考宿主、实机 AUv3 和 MCP 保存测试。查询设备前由 SDK 共用逻辑核对宿主修订 1 的数值编辑声明。验证拒绝不支持的修订、缺操作、不同目标及要求不可用能力。本地 JavaScript 参考宿主与实机 VST3、CLAP 通过，核对四语步骤。下一步检查此次变更的 `tools-au-reference`。独立 DAW 和 AAX 宿主接入尚未验证，正式发布仍暂缓。 [macOS 参考测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

<a id="プラグイン編集時に両インスタンスのカタログを照合する"></a>
## 编辑插件时核对两个实例的目录

在 develop `b5a57793`。通用增益编辑测试检查目录结构、值公开权限，以及 Apply、重试与撤销前后两实例的项目修订和值。Windows 实机 VST3、CLAP 和 JavaScript 参考宿主通过。JavaScript 含隐藏值时也通过，并拒绝泄露隐藏值或给另一实例返回旧修订的响应。核对四语说明。Actions 在 AUv3 前停止，已修正 Python SDK 导入顺序并在未设置 `PYTHONPATH` 时重跑先行测试。下一步核对 `tools-au-reference`。独立 DAW、AAX 宿主接入及正式发布仍暂缓。 [共用检查步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="配布sdkで保存応答の途絶と異なる書き込みの競合を検証する"></a>
## 使用分发 SDK 验证保存响应丢失与写入冲突

在 develop `2185ad7f`。固定 Distributed Session 0.7 的 SQLite 测试在丢失保存响应后用另一 SDK 重开。仅空白不同的 JSON 可取回同一事件响应。同一事件 ID 更改轨道分配的重发被拒绝，保留保存修订与字节。同一修订上两个有效候选只保留成功写入的字节。Windows 安装 Ubuntu npm 与 wheel 后四次测试通过。另有实机 VST3 和 CLAP 测试在首次 OSTFP 发布中断后恢复 PCM，撤销中断后恢复原 ZIP 与两路 PCM。更新四语指南与 SDK 范围。下一步核对分发 CI 并继续档案 015。独立 DAW 一致性与正式发布仍暂缓。 [恢复保存响应](../../../guides/zh/sessions.md#session-save-recovery)

<a id="54互換出力でfirの再生を比較できるサンプルを追加する"></a>
## 新增比较 5.4 兼容输出的 FIR 播放示例

在 develop `aa29cb9b`。JavaScript 与 Python 的 WAV 系数 FIR 示例新增 `--candidate`，并发布 5.4 原件、6.0 候选与 5.4 兼容输出的四语比较步骤。Windows 上 Ubuntu 包对两种图、三种格式各得到四个含尾音且完全一致的 Float64 采样。核对既有 PCM24 及未指定候选时拒绝。另一个带参数反馈图在两 SDK 均返回 `SDK.UNSUPPORTED_FORMAT`。下一步从档案 015 的重发拒绝后编辑曲名继续。独立 DAW 播放和正式发布仍暂缓。 [FIR 与 5.4 兼容验证](../../../guides/zh/audio.md#wav-fir-projection)

<a id="配布sdkで54互換ostfpの素材と再生結果を照合する"></a>
## 通过分发 SDK 核对兼容 5.4 的 OSTFP 素材与播放

在 develop `8bbbc85c`。Windows 上安装的 Ubuntu npm 与 wheel 将编辑后的候选 OSTFP 输出为 Manifest 1.4.0、Core 5.4.0。两份 ZIP 逐字节一致，交叉 Validator 无诊断。保留曲名、副标题、WAV 与系数；报告了输出略去的迁移历史，候选原件仍保留。另将 `serial-wav-fir.ostfp` 从 5.4 迁移至候选再写回，两组串联 FIR 在两套 SDK 的三种格式中含尾音的 Float64 PCM 完全一致。档案 015 补译三条，核对前 56 条及 224 项链接目标与标题。缺译从 360 降至 339。下一步处理重发被拒后保存新编辑。独立 DAW 与正式发布仍暂缓。 [5.4 兼容输出](../sdk/README.md#ostfp保持原本の出力)

<a id="配布sdk間で音声付きostfpの編集と原本復元を照合する"></a>
## 用分发 SDK 核对含音频 OSTFP 编辑和原始恢复

在 develop `fb77435d`。在 Windows 独立安装 Ubuntu 构建的 npm 与 Python wheel，两套 SDK 以相反顺序保存日语曲名与副标题。最终 ZIP 逐字节相同，两者 Validator 重开诊断为零，WAV 和 FIR 系数哈希保留。两种 Converter 均从历史逐字节恢复原 5.4 OSTFP，拒绝覆盖现有输出并保留已保存 ZIP。档案 015 增补四条冲突与重试记录，四语核对前 53 条、212 项链接目标与标题。缺译从 384 降至 360。下一步处理显式丢弃与重载恢复。独立 DAW 与正式发布仍暂缓。 [所用分发包和测试项目](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="ubuntuのsdk配布物をwindowsで再検証する"></a>
## 在 Windows 复验 Ubuntu SDK 分发产物

在 develop `ef884950`。从 Ubuntu CI 解包的 155 项中核对 npm 包、Python wheel、实现配置、执行记录、候选架构与示例，对照提交 `15572d8b` 的验证报告。指定不同提交或将测试副本 wheel 改一字节时均拒绝。原产物离线安装到 Windows 隔离环境，两套 SDK 均以零诊断验证公开 Core 与 CI 候选 OSTFP。补译档案 015 四条同步记录，四语核对前 49 条及 196 项链接目标与标题。缺译从 414 降至 384。下一步处理冲突后按新修订继续编辑。独立 DAW 与正式发布仍暂缓。 [Ubuntu 分发包与证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

<a id="ubuntuのsdk証跡保存とvst3再接続後の操作を確認する"></a>
## 核对 Ubuntu SDK 证据保存及 VST3 重连后操作

在 develop `15572d8b`。Ubuntu Actions 依次通过隔离安装、候选架构验证、SDK 证据核对与产物上传。缺译按预期阻止完整源码打包。本地 Windows VST3 核对独立 Core 与含音频 OSTFP 的重连、按权限读取、条件保存、逐字节撤销重做以及拒绝旧保存修订。档案 015 补译七条，四语核对前 45 条中 180 处链接和标题。缺译从 483 降至 414。下一步翻译仅音高权限拒绝力度编辑的记录。独立 DAW 验证与正式发布仍暂缓。 [Ubuntu SDK 证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [VST3 同步规范](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkの配布証跡を文書検査より先に保存する"></a>
## 在文档检查前保存 SDK 分发证据

在 develop `554ba75e`。分发 CI 现在先核对并保存 SDK 证据。此前 Windows 和 macOS 分发通过，Ubuntu 通过隔离安装和候选架构验证，但 9,478 个缺译导致无法保存 SDK 证据。两项文档检查均运行，任一失败即不生成完整源码包。验证了四种 shell 结果。同一提交生成的两个完整源码 ZIP 的 SHA-256 一致，解包后核对 2,578 项哈希、995 份文档的 2,675 个链接目标、13 个继承示例及两种 6.0 乐曲格式。补译档案 015 三条，四语核对前 38 条的 152 个链接。下一步核对 Ubuntu 证据并从重做后实机 VST3 提案记录继续。正式发布仍暂缓。 [此前 Ubuntu 分发检查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656/job/145985810416)

<a id="静的リンクしたclapとvst3の保存再起動undoを照合する"></a>
## 核对静态链接 CLAP 和 VST3 的保存、重启与撤销

在 develop `66f7544d`。同一 Windows 宿主操作 MinGW CLAP 增益和实机 VST3。无论保存至 SQLite，还是直接保存 OSTFP 并将回执写入 SQLite，均核对重启 PCM、拒绝旧提案和撤销恢复。两套证据可在独立运行中连同四个输入二进制的哈希复验。GitHub Actions 通过 Linux CLAP、Windows CLAP 与保存证据、独立 Portable DSP、VST3 Project Sync、AU 参考示例及跨平台证据核对。档案 015 新增五条冻结记录，四语核对前 35 条中的 140 个链接。缺失从 573 降至 519。独立 DAW 与正式发布仍暂缓。下一步检查分发作业及冻结声明记录。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656) · [保存与复验步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="windowsのclapサンプルをコンパイラーのdllなしで読み込む"></a>
## 无需编译器 DLL 即可加载 Windows CLAP 示例

在 develop `cd2e24c1`。MinGW 构建的 CLAP 模块静态链接编译器运行库。修改前，缺少编译器 DLL 时八声部正弦音源触发 Windows 错误 126。使用已安装独立 Portable DSP 和 CLAP 1.2.7 头文件后，四项参考宿主测试和 clap-validator 0.4.1 七项测试通过。`PATH` 仅含 Windows 系统目录时七项仍通过。所有模块不再引用编译器 DLL，只导出 `clap_entry`。更新四语说明与范围。实际 DAW 与正式发布仍暂缓。下一步核对档案 015 的 MIDI 冻结与两种发送及新 CI。 [构建与分发 CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="portable-dspの独立ソース配布を検証しフリーズ履歴を整える"></a>
## 验证独立 Portable DSP 源码发布并整理冻结记录

在 develop `c6a6d4c9`。核对独立源码 ZIP 和清单中 135 个 SHA-256。Windows 从 ZIP 构建，14 项库测试、14 项使用已安装库的独立 C++ 测试与一项 C 测试通过。不将 OSTF SDK 加入搜索路径，MCP 1.30.0 仍验证了 WAV 独立处理、C ABI 输出检查和 CLI WAV 对照。两套 SDK 的 64 项冻结候选测试通过。档案 015 新译十一条，四语核对前 30 条和 120 个链接。缺失从 684 降至 573。下一步检查 MIDI 冻结与两种发送。独立 DAW 采集及正式发布仍暂缓。 [独立 Portable DSP 构建](../sdk/portable-dsp/README.md#build-and-run)

<a id="履歴015の単体coreテンポ保存とフリーズ解除を4言語で照合する"></a>
## 核对档案 015 的独立 Core 速度保存与解冻

在 develop `6c91da64`。新增翻译十一条，涵盖 MusicXML 速度导入独立 Core、批量解冻和重新渲染音频采集。前 19 条以四种语言呈现，核对 76 个标题和链接。缺失从 789 降至 684。Python 与 JavaScript 的 Core 保存冲突、重载、撤销重做和 SQLite 回执一致。Track Freeze 验证 16 个保存阶段、三个冲突、360,000 帧 PCM 和四个混音状态，29 项合成采集通过。独立 DAW 采集、全档案生成、正式发布仍暂缓。下一步从 `726a4103` 重渲染条件保存和撤销继续。 [Track Freeze 参考步骤](../examples/sdk/track-freeze/README.md)

<a id="履歴015のテンポ保存と録音確認を4言語で照合する"></a>
## 以四种语言核对档案 015 的速度保存与录音检查

在 develop `c9465029`。档案 015 前八条以四种语言生成，核对原提交、报告结果与链接，无回退。缺失从 858 降至 789。13 项录音区域复核与七项 OSTFP 候选测试通过。Python 和 JavaScript 的录音位置及素材帧、OSTFP 条件保存、撤销重做和 SQLite 回执一致。完整档案生成、独立 DAW 实测及正式发布仍暂缓。下一步从 `58ecd776` 的 MusicXML 速度导入独立 Core 继续。 [MusicXML 播放指南](../examples/sdk/musicxml-playback/README.md)

<a id="開発計画を4言語で揃えportable-dspの単体テストを確認する"></a>
## 统一开发计划并验证独立 Portable DSP 测试

在 develop `cbde0258`。四种语言开发计划补齐 165 个片段，包括 Portable DSP 依赖与预览范围、Tools 同步、AI 连接、DAW 扩展、Track Freeze、MusicXML 和多插件操作。结构检查剩档案 015–019 与索引 24 项。在测试环境加入 Clang 运行时 DLL 路径后，含 Portable DSP C ABI 的 Windows Release 通过全部 14 项 CTest。独立 DAW 实测与正式发布仍暂缓。下一步按顺序核对 `tools/render_reader_editions.py collect tools/reader_catalog --history-pages 15 --pending artifacts/ostf-reader-history-015-pending.json` 得到的 858 个片段。 [开发计划](DEVELOPMENT_PLAN.ja.md)

<a id="ostf-toolsのマルチフォーマット設計を4言語に揃える"></a>
## 以四种语言统一 OSTF Tools 多格式设计

在 develop `e388c426`。日语、英语、西班牙语与简体中文版加入外部应用操作、定时渲染、Portable DSP 接入和兼容迁移。资料已无缺译。568 页结构检查问题从 32 降至 28。使用 Portable DSP C ABI 的 MCP 1.30.0 示例在固定增益及 512 帧渐变上取消响应后重取结果，768,000 字节 PCM 一致。独立 DAW 一致性验证与 AAX 调查仍待完成。正式发布仍暂缓。下一步核对 `docs/DEVELOPMENT_PLAN.ja.md` 与阅读版代码块并重跑 `tools/check_reader_editions.py`。 [多格式设计](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="マルチフォーマット設計を翻訳し承認中に終了した接続を閉じる"></a>
## 翻译多格式设计并关闭审批期间已结束连接的回复

在 develop `0b275a9b`。四语统一通用契约、宿主和适配器职责及 VST3、CLAP、AU、AAX 范围。范围内无回退并保留原 Mermaid。设计缺失从 609 降至 366。Windows 参考管道重现审批期间客户端退出导致回复错误，修复为退出后关闭回复。实机 VST3 与 CLAP 的 Python、Node.js 客户端、回执重查、撤销、审批中竞争编辑及独立 JavaScript 试验宿主通过。下一步处理外部操作、定时和 Portable DSP。独立 DAW 与 AAX 尚未验证，正式发布仍暂缓。 [多格式设计](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="ai接続とdaw拡張の草案で言語切り替えを揃える"></a>
## 统一 AI 连接与 DAW 扩展草案的语言切换

在 develop `8e532712`。将两份草案英语、西班牙语和简体中文版切换为标准语言链接。564 页结构检查解决六项，问题从 38 降至 32。剩余涉及开发计划代码、开发履历与 OSTF Tools 多格式设计阅读版。设计缺 609 个片段。下一步从通用结构、功能和适配器矩阵开始。独立 DAW 实测和正式发布仍暂缓。 [多格式设计](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="検査変換とtrack-freezeの仕様資料を4言語に揃える"></a>
## 以四种语言统一检查、转换与 Track Freeze 规范

在 develop `db0d18b4`。四种语言版统一 MusicXML 初始速度与播放时间检查转换，以及 Track Freeze 草案候选、保存和采集范围。两章共八页无缺译，核对代码块和 204 条本地链接。两套 SDK 的 MusicXML 条件保存与 SQLite 回执一致。Track Freeze 参考宿主通过 16 个保存阶段和三个冲突测试。下一步检查全仓库阅读版链接和标题。独立 DAW 实测和正式发布仍暂缓。 [检查与转换](../spec/6.0/INSPECTION_AND_CONVERSION.md) · [Track Freeze 草案](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="musicxml再生ガイドの4言語版を公開する"></a>
## 发布四种语言的 MusicXML 播放指南

在 develop `9f025721`。翻译 DAW 采集、12 kHz 与 48 kHz 输出、保存历史和审批、采集适配器及 JSON 诊断。四语全页生成，补齐 363 个片段。核对 45 个图和命令块、表格与 60 个本地链接。以两种采样率输出合成音频和 SQLite 中保存的 OSTFP，附保存历史与审批记录的独立验证及各采样率六项诊断通过。下一步检查分发 CI 和全仓库翻译统计。独立 DAW 出音尚未验证，正式发布仍暂缓。 [MusicXML 播放指南](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの複数録音と競合時の保存手順を4言語に揃える"></a>
## 统一 MusicXML 多段录音与保存冲突流程

在 develop `ef34f516`。四语说明多段录音时间比较、审批、候选创建、条件保存及替换 WAV 或移动区域后的撤销重做。范围内无回退，36 个图与命令块一致。缺失片段从 462 降至 363。多段录音标准例、另一编辑者替换 WAV 和移至 tick 720 三例中，两种 SDK 保存的 OSTFP 时间、操作记录与 SQLite 回执一致。下一步翻译 DAW 采集与诊断。四语全页生成、独立 DAW 实测及正式发布仍暂缓。 [导入多段录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="musicxmlのostfp取り込みと録音1件の確認手順を4言語に揃える"></a>
## 统一 MusicXML 导入 OSTFP 与单段录音检查

在 develop `4d7476cb`。四语加入 OSTFP 候选创建及条件保存、录音区域时间比较、审批记录和保存后的撤销重做。范围内无翻译回退，26 个图和命令块一致。全指南缺失片段从 645 降至 462。候选、录音时间和已审批候选的 27 项测试通过。录音有无速度变化时，Python 和 JavaScript 的回执、WAV、时间、撤销与重做一致。下一步检查多段录音和保存。四语全页生成、独立 DAW 实测及正式发布仍暂缓。 [录音时间检查](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="musicxmlの記譜再生テンポと単体coreの保存手順を翻訳する"></a>
## 翻译 MusicXML 记谱与播放速度及独立 Core 保存

在 develop `d473f956`。四种语言说明显示与播放速度区别、提取初始速度、Core 中的保存位置、导入既有乐曲、保存冲突与撤销重做。十个图和命令块与原文一致，各版本链接对应语言乐曲指南。缺失片段从 906 降至 645。本地通过四项初始速度、十项候选规划和七项候选创建。Python 与 JavaScript 的独立 Core 保存冲突、重载、撤销重做和 SQLite 回执一致。下一步翻译 OSTFP 导入及录音时间确认。四语全页生成及独立 DAW 实测未完成。正式发布仍暂缓。 [MusicXML 播放原文指南](../examples/sdk/musicxml-playback/README.md)

<a id="sdk-apiリファレンスの4言語版を再生成する"></a>
## 重新生成四种语言的 SDK API 参考

在 develop `ebeb3813`。翻译插件状态、带类型参数查询与提案、自动化点编辑等剩余 240 个片段，重新生成四语版本并核对 684 个本地链接及十个图例块。TypeScript 19 项目录测试通过，Python 三项目录测试与三项提案验证通过。实机 VST3 与 CLAP 测试模块验证保存自动化播放定位、插入删除点、Project Sync 与撤销完整恢复 ZIP。下一步核对分发 CI 和 MusicXML 播放指南。独立 DAW 验证和正式发布仍暂缓。 [SDK API 参考](../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

<a id="外部ostfセッションとtrack-freezeのapiを4言語に揃える"></a>
## 以四种语言统一外部 OSTF 会话与 Track Freeze API

在 develop `f03bc123`。四种语言更新外部会话重载与订阅变更、Track Freeze 声明检查、嵌入音频、条件保存候选、替换和解冻。核对链接与标题锚点，整理重复冻结锚点。API 参考缺失片段从 420 降至 240。两套 SDK 外部会话示例验证订阅范围、重载与 SQLite 冲突；93 项共用冻结测试、16 个保存阶段和三个冲突通过。下一步完成其余 API 参考章节并重新生成全页。正式发布仍暂缓。 [Track Freeze API 参考](../sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations)

<a id="音楽生成apiの入力適用手順を4言語に揃える"></a>
## 统一音乐生成 API 输入与应用步骤

在 develop `caf849f9`。四种语言更新离线和弦进行、旋律、贝斯、鼓和三声部生成与应用五节。目标片段全部登记，核对 Mermaid 和文件链接。API 参考缺失片段从 618 降至 420。使用构建后的 JavaScript 和源码 Python SDK 核对带种子的 C–Dm–F–C、带路由和弦进行、6/8 声部和乐句，以及带路由旋律与 3/4 乐句 OSTFP。下一步处理外部 OSTF 会话和 Track Freeze API。正式发布仍暂缓。 [音乐生成 API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="track-freezeのmidi信号とdaw採取手順を4言語で公開する"></a>
## 以四种语言发布 Track Freeze MIDI 信号与 DAW 采集步骤

在 develop `93c04098`。翻译了 MIDI 推子前后发送、DAW 采集、设备编辑、替换与批量解冻证据流程，并生成四语页面。缺失片段从 333 降为零。核对 28 个图与示例块、表格、语言切换和本地链接。360,000 帧 MIDI、四个混音阶段及 29 项合成文件 DAW 采集验证通过。独立 DAW 实测及正式发布仍暂缓。下一步检查分发 CI 与四语 SDK API 参考的缺失片段和链接。 [Track Freeze 指南](../examples/sdk/track-freeze/README.md)

<a id="フリーズ音声の差し替え解除undoの手順を4言語に揃える"></a>
## 统一冻结音频替换、解冻与撤销步骤

在 develop `65607744`。四种语言版加入音频替换、单轨与批量解冻、冻结期间的设备编辑、条件保存及撤销重做。至冻结编辑部分无翻译回退，16 个图与示例块一致。缺失片段从 423 降至 333。本地 `check-host.py` 核对 JavaScript 与 Python 的 16 个保存阶段、三个冲突，并用撤销重做恢复批量解冻前后的 ZIP。下一步翻译 MIDI 发送与 DAW 采集，运行 `check-signal.py` 与采集回归。独立 DAW 采集及四语阅读页面未完成。正式发布仍暂缓。 [替换和撤销示例](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="track-freezeの検査と保存候補を4言語に揃える"></a>
## 以四种语言统一 Track Freeze 检查与保存候选

在 develop `58ac3c11`。四种语言版可生成冻结声明、ZIP 内 WAV 检查、条件保存候选与 Portable DSP 依赖章节。范围内无缺译，六个图与示例块和原文一致。全指南缺失片段从 552 降至 423。JavaScript 和 Python 共用测试通过：18 项声明、11 项 WAV、30 项冻结、10 项替换、15 项解冻、9 项批量解冻。下一步翻译替换、解冻和参考宿主保存撤销并运行 `check-host.py`。全页生成及独立 DAW 采集未完成。正式发布仍暂缓。 [Track Freeze 原文与示例](../examples/sdk/track-freeze/README.md)

<a id="再読込のci通過を記録しsdkとcの入口を4言語で揃える"></a>
## 记录重载 CI 并统一 SDK 和 C++ 入门指南

在 develop `11f3742a`。Windows 跨进程重载（145957937376）与 Linux 离线验证（145958325014）通过。SDK 和 C++ 指南以四种语言说明独立 Portable DSP、源码 ZIP 制作、VST3 构建及音频验证。补齐两页的 39 个缺失片段，重生成后核对差异和八个链接。SDK 二进制未变。下一步逐节检查 Track Freeze 指南缺失。独立 DAW 和 AAX 尚未验证，正式发布仍暂缓。 [GitHub Actions 证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/artifacts/15970358611)

<a id="project-syncを別プロセスで再読込する"></a>
## 使用独立进程重载 Project Sync

在 develop `1e91e8d3`。参考宿主退出编辑进程并启动另一 Node.js 进程，从 SQLite 恢复已保存乐曲并重新订阅音符和音高。本地实机 VST3 九阶段通过，保存与重载后 OSTFP 逐字节一致。无 SQLite 记录时即使同目录有 OSTFP 也无法重载。离线验证及四项回归通过。补齐阻断 Ubuntu CI 的十条英文文本，目标指南四语及 195 张图通过检查。整套资料仍缺 12,583 个翻译片段。下一步核对 Windows 与 Linux CI，并按页盘点 SDK 翻译。独立 DAW 和 AAX 尚未验证，正式发布仍暂缓。 [参考宿主步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="project-syncの記録と検証スクリプトをgithub-actionsで照合した"></a>
## 在 GitHub Actions 中核对 Project Sync 记录与验证脚本

在 develop `a15abce6`。Windows 实机 VST3 作业（145956293548）及 Linux 复验（145956679803）通过。共享记录、两个 OSTFP、源 Git 提交及验证脚本 SHA-256 均一致。下一步将参考宿主重载移到另一 Node.js 进程，关闭原进程后从 SQLite 恢复。独立 DAW 与 AAX 尚未验证，正式发布仍暂缓。 [GitHub Actions 证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609692203/artifacts/15970940969)

<a id="project-syncの記録を取得元のコミットと照合する"></a>
## 核对 Project Sync 记录的源提交

在 develop `1acfec95`。GitHub Actions 的 Windows 实机 VST3 与 Linux 九阶段离线复验通过。记录与复验均新增 `--source-commit`，核对 Git 提交及验证脚本 SHA-256。本地实机 VST3 复验九阶段与两个 OSTFP。四项回归验证旧报告以及拒绝不同提交或脚本。更新四种语言步骤。下一步核对包含此检查的 CI。独立 DAW 尚未验证，正式发布仍暂缓。 [Windows 和 Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609445820)

<a id="windows-ciで実vst3のproject-sync記録を取りlinuxで照合する"></a>
## 在 Windows CI 采集实机 VST3 Project Sync 记录并在 Linux 核对

在 develop `447f53c7`。CMake 新增构建 Editing Profile 测试 VST3 与加载器的选项。Windows CI 运行九个阶段并保存报告与三个输出，Linux CI 下载并复验。本地 Windows 使用 MSVC 构建配置、加载器及现有增益测试 VST3，新配置九阶段及离线核对通过。更新四种语言说明。此前三平台 CI 通过，新 Windows 作业、Linux 核对和独立 DAW 实测尚未验证。正式发布仍暂缓。 [CI 与测试步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="実vst3の提案と参照ホストのproject-sync記録を照合する"></a>
## 核对实机 VST3 提案与参考宿主的 Project Sync 证据

在 develop `ba477a1e`。将 TypeScript 与 SQLite SDK 参考宿主接入外部 DAW 检查器。Windows 实机 VST3 提供力度编辑提案，两个 SDK 客户端执行订阅、通知、权限变更、撤销重做和重载九个阶段。从 SQLite 导出保存和重载后的 OSTFP，与记录一起离线复验。检查器四项回归与此前三平台 CI 通过，更新四种语言步骤。本次参考宿主 CI 和独立 DAW 验证未执行。下一步核对包含实机 Editing Profile VST3 的 CI 范围。正式发布仍暂缓。 [参考宿主步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="独立dawのproject-sync記録をオフラインで検証する"></a>
## 离线验证独立 DAW 的 Project Sync 证据

在 develop `f708c3a7`。检查器通过 `--artifacts` 保留已验证通知与两个 OSTFP，并用 `--verify-evidence` 在不启动 DAW 的情况下复验。Windows 四项适配器回归测试通过。拒绝文件 SHA-256 不符、即使更新 SHA-256 仍改变内容的 WAV、以及报告中通知记录被改动。更新 CI 与四种语言步骤。此前三平台 CI 通过，新 CI 和独立 DAW 实测尚未验证。下一步核对两者。正式发布仍暂缓。 [离线验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="project-syncの保存試験とノート編集を4言語で揃える"></a>
## 以四种语言统一 Project Sync 保存测试与音符编辑

在 develop `50e9bd39`。四种语言版记录保存和撤销命令、音符编辑权限与仅音高视图交接。各版保留与原文相同的 36 张图，核对标题引用和本地链接。Project Sync 剩余 63 个片段已补全。Windows 独立 Core 实机 VST3 与两套 SDK 的 OSTFP 测试复验重载后的音符和音高、逐字节撤销及重做后的力度编辑。此前三平台 CI 通过。下一步核对独立宿主验证工具及证据要求。独立 DAW 尚未验证，正式发布仍暂缓。 [音符编辑与仅音高视图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607798778)

<a id="walで購読範囲を絞った後の編集と保存を4言語で揃える"></a>
## 统一 WAL 订阅范围缩小后的编辑与保存

在 develop `269bc804`。四种语言版涵盖切换到仅音高、拒绝旧订阅及重载后以新订阅继续编辑。将现有图移到对应章节，核对图与链接。缺失片段从 108 降至 63。Windows 实机 VST3 和两套 SDK 复验拒绝旧订阅和只读提案、重载后冲突、回执回滚及显式重载后保存。此前三平台 CI 通过。下一步对齐音符编辑与仅音高视图交接，并核对剩余翻译。独立 DAW 尚未验证，正式发布仍暂缓。 [订阅切换](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607466689)

<a id="walの保存結果とundoredoの同期を4言語で揃える"></a>
## 以四种语言统一 WAL 保存结果与撤销重做同步

在 develop `52ba3fb6`。四种语言版说明 WAL 新旧读取内容、提交回执写入失败，以及恢复相同内容的撤销与重做保存。核对四张源图和现有链接，缺失片段从 135 降至 108。Windows 实机 VST3 与两套 SDK 复验跨两次保存读取、回执回滚及一次重试、不同 ID 的撤销与重做保存、迟到通知及两个 Tool 视图更新。此前三平台 CI 通过。下一步对齐 WAL 订阅切换、撤权后拒绝提案与重载后冲突。独立 DAW 尚未验证，正式发布仍暂缓。 [WAL 时序图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607152623)

<a id="条件付き保存と確定記録の照合を4言語で揃える"></a>
## 统一条件保存及提交回执核对

在 develop `623cea01`。四种语言版说明另一宿主先保存后的重载、读取此前提交回执，以及 SQLite 保存内容与回执同时可见的条件。移入三个源时序图并核对现有图与链接。缺失片段从 171 降至 135。Windows 实机 VST3 和两套 SDK 复验保存前后中断、用不同 ID 保存相同内容、同一 ID 并发保存及读取期间提交或回滚。此前三平台 CI 通过。下一步对齐 WAL 读写及回执回滚。独立 DAW 尚未验证，正式发布仍暂缓。 [提交回执图解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606833117)

<a id="ビュー生成に失敗した編集undoredoの再試行を4言語で揃える"></a>
## 统一编辑、撤销或重做时视图生成失败的重试流程

在 develop `24623458`。四种语言版说明视图生成失败时的修订、撤销与重做历史、已保存 OSTFP 和独立进程打开流程。新增展示重试及向两个 Tool 发布的图，并核对现有图和链接。缺失片段从 207 降至 171。Windows 实机 VST3 与两套 SDK 复验失败时保留状态、重试仅更新一次、力度编辑提交时重做历史的变化，以及另一进程重读音符和 WAV。此前三平台 CI 通过。下一步对齐跨进程条件保存与回执。独立 DAW 尚未验证，正式发布仍暂缓。 [重试图解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606500756)

<a id="redo後の保存競合とtoolの同期を4言語で説明する"></a>
## 以四种语言说明重做后的保存冲突和 Tool 同步

在 develop `d50958f3`。四种语言版说明重做后另一进程先提交保存时的工作修订、订阅、显式重载与撤销。新增时序图并核对现有图与链接。缺失片段从 246 降至 207。Windows 实机 VST3 和两套 SDK 复验竞争、保留订阅的重载、延迟通知、权限切换与撤销后拒绝旧响应。此前 Windows、macOS 和 Linux CI 通过。下一步对齐视图生成失败及撤销重做重试。独立 DAW 尚未验证，正式发布仍暂缓。 [重做后的保存冲突](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605998665)

<a id="外部ホストの公開パラメーターidで保存試験を実行する"></a>
## 使用外部宿主公开参数 ID 运行保存测试

在 develop `37b8df78`。保存、重启与撤销测试新增 `--gain-id`。无语义标签的 JavaScript 宿主使用自定义实例和增益 ID，实机 VST3 和 CLAP 也以指定公开 ID 核对直接保存。两份记录通过离线验证，ID 对调、空 ID 与无关实例均被拒绝。此前首次保存恢复通过 macOS、Windows 和 Linux CI。更新四种语言说明。下一步核对新 CI 与独立 DAW 连接。正式发布仍暂缓。 [指定 ID](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

<a id="初回書き出しが中断したostfpを復旧する"></a>
## 恢复中断的首次 OSTFP 导出

在 develop `2261a2e7`。首次导出在 SQLite 提交后中断时，恢复会核对初次回执及残留临时文件。Windows 四项中断、实机 VST3 和 CLAP 的初次保存及撤销中断、七个直接保存阶段和证据复验通过。临时文件被改、提交前中断、已保存文件后来删除均拒绝导出。此前 AUv3、Windows 与 Linux 四项证据核对通过。新的 macOS 初次保存与独立 DAW 实测尚未验证。下一步核对 CI 的初次保存。正式发布仍暂缓。 [恢复步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

<a id="auv3をostfp直接保存とundo中断の共通試験に接続する"></a>
## 将 AUv3 接入 OSTFP 直接保存与撤销中断测试

在 develop `f38ef698`。AUv3、VST3 和 CLAP 参考适配器共用直接保存和重载参数。macOS CI 新增实机 AUv3 直接保存与撤销中断，Linux 复验加入 Windows 与 macOS 的直接保存记录。本地 Windows 核对两项存储单测、实机 VST3/CLAP 撤销中断、AUv3 命令启动与四种语言说明。此前 Windows、macOS 和 Linux 证据 CI 通过；新增 AUv3 实机测试及直接保存复验等待 CI，独立 DAW 尚未验证。正式发布仍暂缓。 [AUv3 测试步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605083741)

<a id="実vst3clapでundoの保存中断と再起動を照合する"></a>
## 用实机 VST3 与 CLAP 核对撤销保存中断与重启

在 develop `2de26a7e`。Windows CI 新增撤销提交后立即中断 OSTFP 导出的测试。本地 Windows 中原请求与重试均要求重载，恢复的 OSTFP 与编辑前逐字节一致，两轨 PCM 恢复。重启后旧提案、回执及撤销历史不可用。此前 Windows CI 在保存测试后加载 SDK 失败，已修正导入顺序，并忽略 Python 环境设置复跑两项存储测试和原生测试。更新了四种语言说明。此前 macOS AUv3 通过，新 CI 与独立 DAW 尚未验证。正式发布仍暂缓。 [测试步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [此前 Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604792830/job/145940858599)

<a id="中断したostfpの書き出しを保存記録から復旧する"></a>
## 使用保存回执恢复中断的 OSTFP 导出

在 develop `df063825`。单写者直接保存示例新增显式恢复，将保存前 OSTFP 与已提交回执对照。两个中断用例、Windows 实机 VST3 和 CLAP 的七阶段直接保存与证据复验通过。SQLite 提交后中断导出时，普通重载拒绝不匹配，显式恢复核对目标 25% 输出及另一轨 PCM。此前 Windows、macOS 和证据 CI 通过；新 CI、独立 DAW、首次保存和多写者恢复尚未验证。下一步核对 Windows CI。正式发布仍暂缓。 [恢复步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604464361)

<a id="実vst3clapで直接保存したostfpを開き直す"></a>
## 重开使用实机 VST3 与 CLAP 直接保存的 OSTFP

在 develop `2b37e934`。参考适配器新增直接保存 OSTFP。旁置 SQLite 记录保存修订及回执，重开时先核对 OSTFP 内容再恢复实机插件。Windows 通过七个直接保存阶段、证据复验与现有 SQLite 路径。更改一个字节或缺少 SQLite 记录时拒绝重载。更新四种语言说明及 Windows CI。此前 macOS AUv3 与两平台证据核对通过，新 CI 和独立 DAW 尚未验证。下一步核对 Windows CI 直接保存。正式发布仍暂缓。 [复现步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [此前 macOS 测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604101985/job/145938682067)

<a id="ostfpの保存と再起動を実ファイルの証跡で照合する"></a>
## 用实际文件证据核对 OSTFP 保存与重启

在 develop `28134af2`。严格保存测试验证文件标识，直接保存的 OSTFP 与报告中的最终归档核对。Windows 运行实机 VST3 和 CLAP 的 SQLite 保存至重启与撤销七阶段、证据复验及 JavaScript 默认测试。直接保存用构造的记录测试。拒绝五项：文件缺失、空文件、仅内存报告、失败后遗留文件和直接保存哈希不符。更新四种语言说明。下一步核对 macOS AUv3 证据及外部直接保存宿主。独立 DAW 尚未验证。正式发布仍暂缓。 [核对步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="マルチプラグイン操作の現状と共通ホスト契約を整理する"></a>
## 整理多插件格式支持现状与通用宿主契约

在 develop `8506af22`。调查覆盖 VST3、CLAP、AUv3 参考实现、本地 JSON 管道、MCP 与 AAX 发布条件。设计资料补充契约、宿主、格式适配器和客户端职责，以及 AI 提案、审批和恢复。本阶段不涉及 SDK 或规范正文变更。独立 DAW 实测及 AAX 独立宿主条件尚未确认。下一实现阶段使用 `check_parameter_checkpoint.py --host-adapter` 核对独立宿主的保存、重启及撤销证据。正式发布仍暂缓。 [调查与设计资料](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="ネイティブ通知の振り分けと再接続後の提案を4言語で揃える"></a>
## 统一原生通知路由与重连后的提案

在 develop `f79adfc2`。四种语言版本说明按连接令牌分发通知及重连提案应用条件。两套 SDK 在 Windows 使用实机 VST3 测试。等待读取时重连的 Tool 拒绝旧通知和旧提案，仅获取新连接修订一次。保存 ZIP 成员和撤销结果在两套 SDK 间一致。每种语言核对四张图和 20 个本地链接。缺失片段从 282 降至 246。 [原生通知路由](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment) · [重连后应用提案](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="手元の編集を破棄して保存済みostfpを開く手順を揃える"></a>
## 统一丢弃本地编辑并打开已保存 OSTFP 的步骤

在 develop `324aafec`。四种语言的 Project Sync 版本说明显式丢弃与重载。成功重载后向现有订阅发布，清空旧撤销与重做历史，并继承读取到的保存令牌。过期确认或视图生成失败时保留会话。每种语言核对三个时序图、三处 API 和命令表记及 21 个本地链接，包含 Windows VST3 与 Node.js 跨进程示例。缺失片段从 312 降至 282。 [丢弃与重载规范](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="保存管理プロセスの停止からの復旧を4言語で揃える"></a>
## 以四种语言统一保存协调进程停止后的恢复步骤

在 develop `166c5252`。四种语言版说明协调进程停止后分别查询原操作结果与当前 OSTFP，并用原操作 ID 和存储修订重试保留 ZIP。每种语言核对两个时序图及 21 个本地链接。Windows 两套 SDK 参考测试在停止后八个用例、保留 ZIP 五个用例以及相同 ZIP 不同操作 ID 的两种重试顺序中结果一致。Project Sync 缺失片段从 333 降至 312。 [协调进程停止后恢复](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops) · [用保留 ZIP 重试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="project-syncの再読込と保存応答の回復を4言語で揃える"></a>
## 以四种语言统一 Project Sync 重载与保存响应恢复

在 develop `921d6da3`。四种语言版本说明重载 OSTFP 时继承存储修订及保存响应丢失后的恢复。区分已提交但响应丢失的保存与另一操作 ID 写入相同 ZIP。每种语言核对三个时序图、22 个本地链接和现有标题锚点。Project Sync 缺失片段从 360 降至 333。此前 AUv3 和保存证据复验通过。 [重载规范](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward) · [恢复保存响应](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="project-syncの購読切り替えと外部dawの検証手順を揃える"></a>
## 统一 Project Sync 订阅切换与外部 DAW 验证步骤

在 develop `e9e6276a`。四种语言阅读版记录替换订阅、连接新 VST3 读取来源、丢弃滞留旧通知，以及比较外部 DAW 保存和重载记录的流程。保留现有标题锚点。每种语言核对两个时序与验证图和 24 个本地链接。Project Sync 缺失片段从 384 降至 360。此前 AUv3 和保存证据复验通过。 [验证订阅切换](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change) · [验证外部 DAW](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#check-an-external-daws-project-sync-trace)

<a id="parameter-catalog全体を4言語で再生成できるようにする"></a>
## 让完整 Parameter Catalog 可用四种语言重新生成

在 develop `395d4408`。四种语言版本加入带类型提案、多设备分发、分块自动化及保存后同步视图。补全 177 个缺失片段并重新生成四种语言版本。每种语言核对 15 个标题、169 处 API 与 JSON 表记及 31 个本地链接，并检查来自其他页面的 21 个标题引用。此前 AUv3 和保存证据复验通过，Ubuntu 分发停止于全仓库翻译检查。 [参数目录](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="パラメーターの識別と値の変換を4言語で揃える"></a>
## 以四种语言统一参数标识与值转换

在 develop `edcdece3`。Parameter Catalog 导言与规范一致，说明项目和目录修订、读取写入自动化调制四种权限、数值布尔选项、线性映射及 65,536 字节输入上限。核对了 38 处 API 和 JSON 表记、十行表、语言切换与参考链接。缺失片段从 264 降至 177。此前 AUv3 和保存证据复验通过。 [标识与能力](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#identity-and-capabilities)

<a id="保存点の置き換えとvst3提案の7項目を4言語で揃える"></a>
## 统一已保存点替换与 VST3 提案的七个字段

在 develop `462e862b`。Parameter Catalog 阅读版的已保存点替换与规范一致。表列七个字段，包括正十进制修订字符串、小写 SHA-256 及替换前后归一化值。明确发送给 VST3 Tool 的六个字段、返回的七个字段及宿主提交与撤销条件。四种语言核对 13 处内联表记和四个复现链接。缺失片段从 336 降至 264。此前 AUv3 和保存证据复验通过。 [替换规范](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="保存済みオートメーションの挿入と削除を4言語で参照できるようにする"></a>
## 以四种语言编写已保存自动化点的插入与删除

在 develop `375f75e6`。Parameter Catalog 阅读版新增已保存点的插入和删除独立章节，与规范中的空闲 Tick、保持值、条件保存、竞争及撤销后同步视图一致。每种语言核对 25 处 API 与 JSON 表记和四个复现链接。缺失片段从 438 降至 336。此前 AUv3 和保存证据复验通过。 [插入规范](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-insertion) · [删除规范](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-removal)

<a id="時間指定レンダーとpcm取得の契約を4言語で読めるようにする"></a>
## 以四种语言编写定时渲染与 PCM 获取契约

在 develop `2a96d7ac`。四种语言的 Parameter Catalog 新增线性渐变、定时操作提议查询以及超出内联上限的 PCM 三节。保留现有章节，逐语言核对 62 处 API 与 JSON 内联表示、三个标题目标和参考测试链接。整个参数目录仍缺 438 个翻译片段。此前 AUv3 与 Windows、macOS 的证据复验通过。 [线性渐变规范](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

<a id="ostf-toolsの保存と再起動の手順を4言語で更新する"></a>
## 以四种语言更新 OSTF Tools 保存与重启步骤

在 develop `b08cfe9f`。英语、日语、西班牙语和简体中文指南加入审批冲突、操作结果重取、保存设备核对及两次从同一保存版本启动的证据说明。四种语言均保留测试命令，指南翻译检查无缺失。macOS 实机 AUv3 CI 及在 Linux 验证 Windows 与 macOS 证据的 CI 通过。 [测试步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925459254) · [保存证据复验](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925797418)

<a id="同じ保存版の再起動結果をオフラインで検証する"></a>
## 离线验证从同一保存版本重启的证据

在 develop `56641aa9`。修订 4 证据记录两次打开同一 OSTFP 的提案、拒绝、结果查询、PCM、保存修订和 OSTFP 标识。重新验证 Windows 证据时，拒绝了四种篡改：结果、操作回执、PCM 和 OSTFP 哈希。macOS AUv3 CI 发现的多参数问题已修复，改为按公开语义 ID 选择增益。 [复现步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="同じ保存版を開き直しても前の提案を拒否する"></a>
## 重开同一保存版本时仍拒绝旧提案

在 develop `bf016ddf`。Windows VST3 和 CLAP 重现了重开同一 OSTFP 后可应用旧提案的问题。参考宿主现在每次启动发放新标识。新宿主对旧提案返回 `wrong-target`，操作结果、保存版本、OSTFP 的 SHA-256 和音频保持不变。原生证据升级至修订 3，仍可验证旧记录。 [复现步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="承認中に別のクライアントが保存したostfpを保つ"></a>
## 保留审批期间由另一客户端保存的 OSTFP

在 develop `93e5b2c0`。MCP VST3 修改等待审批期间，同一宿主的另一客户端将 CLAP 增益从 50% 改为 12.5%。审批后的 VST3 提案返回 `stale`，只有提交 CLAP 修改的客户端可获得结果。用新 CLAP 实例重开已保存 OSTFP，确认 12.5% 音频输出。CLAP 撤销逐字节恢复修改前 OSTFP。Windows 核对 SQLite 回滚日志与 WAL。 [复现步骤](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

<a id="mcp経由で承認中の値の競合を確認する"></a>
## 经 MCP 验证审批期间的数值冲突

在 develop `ebb3e1e3`。独立 MCP 进程重现了 VST3 与 CLAP 审批期间的增益变化。旧提案返回 `isError: true` 与 `stale`，保留修改后的值。核对已有提交修订、另一实例、操作结果获取及对撤销的影响。也更新了 AUv3 示例指向已迁移 Python API 参考的链接。 [MCP 测试步骤](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

<a id="承認中に変わったプラグインの値を保持する"></a>
## 保留审批期间更改的插件值

在 develop `dd199efd`。测试在 OSTF Tools 等待审批时由宿主将增益改为 12.5%。审批后复查时 25% 提案变为 `stale`，保留 12.5% 与另一实例。Windows 实机 VST3 和 CLAP 核对被拒提案未留下提交修订、操作结果或撤销记录。AUv3 新增同样的测试和 PCM 比较，由 macOS CI 执行。 [复现步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="古い提案と要求idの再利用を共通試験で照合する"></a>
## 在共用测试中核对过期提案和请求 ID 重用

在 develop `ce9e6980`。共用增益编辑测试新增两个用例。以新请求 ID 重发已应用提案返回 `stale`，不保存结果。用同一请求 ID 发送另一已验证提案返回 `request-id-conflict`，原结果仍可查询。Windows VST3、CLAP 和 JavaScript 参考宿主核对提交修订、播放采样和撤销。macOS AUv3 调用同一测试，待更新后的 CI 核对。 [复现步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="開発記録19012000を参照できるようにする"></a>
## 恢复开发记录 1901–2000 的访问

从 develop 的 `21d5e8e3` 开始，四种语言的索引均链接到记录 1901–2000。日文页保留原始记录，英文页呈现当时的验证记录。西班牙语和简体中文页面为每项提供摘要，并链接同一提交中的详细证据。下一步核对其余未生成的历史页面与现有链接。 [历史索引](PROGRESS.md)

<a id="最近の開発記録を4言語で復元する"></a>
## 恢复近期开发记录

从 develop 的 `784500a1` 开始，阅读版可重新生成指定归档而不改变旧页编号。四种语言的索引均链接到 2001–2023 条记录，涵盖 Portable DSP、Phrase 试听和 Tools 保存。旧索引行得到保留。下一步以相同方式校验其余归档。 [历史索引](PROGRESS.md)

<a id="portable-dspの4言語マニュアルを揃える"></a>
## 同步四种语言的 Portable DSP 手册

从 develop 的 `d87902be` 开始，四种语言的手册覆盖带通、陷波、峰值均衡、24 位 WAV、MCP 格式查询和 OSTFP 重放。检查了 321 个代码块、231 个源锚点和 351 个本地链接，包括语言切换。手册的代码和锚点必须与原文一致。此前 Windows、macOS 的分发和 Portable DSP CI 通过；Ubuntu 停在全库翻译检查，49,503 项中缺少 14,365 项。下一步核对生成的开发历史与现有阅读版。 [Portable DSP 手册](../sdk/portable-dsp/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

<a id="sdkの4言語apiリファレンスを再生成する"></a>
## 重新生成 SDK API 阅读版

从 develop 的 `02e56c56` 开始，补齐已保存设备自动化、生成 Provider、拍号和候选校验的说明。164 个生成页面没有缺译，并通过 API 名称、示例、语言切换和 63,331 个本地链接的检查。四种语言的操作指南补充六项冻结操作概要，并链接完整的原文约定和示例。Portable DSP 以及 Windows、macOS 分发通过；Ubuntu 停在全库翻译检查。完整操作指南和历史仍需更新。下一步核对 Portable DSP 手册。 [各语言 API 参考](../../../../sdk/reference/README.zh.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

<a id="music-generation-engineの4言語資料を文書索引につなぐ"></a>
## 链接 Music Generation Engine 的四种语言版

从 develop 的 `2f07cc3a` 开始，生成器将已有的四种语言版登记为一份文档。去除重复原稿后，缺失项从 18,802 减少到 15,946。检查了四个索引、语言按钮、10 个共享锚点、本地链接和生成的 API 语言链接。仍有缺译、陈旧示例及未生成的历史页。下一步根据目录收集结果恢复其他阅读版。 [设计提案](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="wavツールの対応形式をmcpから取得する"></a>
## 通过 MCP 查询 WAV 格式

从 develop 的 `2e2545ae` 开始，`tools/list` 提供滤波器和独立 WAV 工具的输入及输出格式。两个 Windows 服务测试均通过，确认 32 位容器中的 24 位 PCM 仅作输入，检查工具无输出格式。此前的 24-in-32 处理也通过 Ubuntu Portable DSP CI。API 链接修正后，Windows 和 macOS 分发通过；Ubuntu 打包通过，随后因缺 18,715 项翻译而停止。下一步与旧目录核对差异。 [格式查询](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

<a id="32ビット枠に格納された24ビットwavを処理する"></a>
## 处理 32 位容器中的 24 位 WAV

从 develop 的 `b9d4fe74` 开始，五种 WAV 滤波器接受 32 位容器中有 24 个有效位的 WAVE_FORMAT_EXTENSIBLE PCM。输出为 3 字节 PCM24，并报告 `sourceContainerBits: 32`。在 Windows Python 3.12 上，同一信号的两种封装经 CLI 和 MCP 处理后逐字节一致。满宽 PCM32、非零填充和截断输入均被拒绝且未写出文件。新旧 DLL 测试通过。下一步核对 GitHub Actions，并与现有工具对齐格式描述。 [使用指南](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

<a id="python-apiリファレンスのサンプル参照を更新する"></a>
## 更新 Python API 示例链接

从 develop 的 `3e684023` 开始，重新生成 `inspect_native_ostfp_candidate` 和 `render_portable_dsp_serial` 的示例行链接。Windows 在修复前复现了分发失败，随后通过 `tools/check_public_api_index.mjs` 的只读检查。下一步核对分发 CI 和 PCM24。 [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="ハイパスとローパスで24ビットwavを処理する"></a>
## 用高通和低通处理 24 位 WAV

从 develop 的 `d7f8a48f` 开始，高通和低通支持 3 字节 PCM24。在 Windows 的 481 帧立体声测试中，低通保留低于一个 PCM16 量化步长的正负直流值，高通将其去除。CLI 每块 256 帧、MCP 每块 127 帧，新旧 DLL 均逐字节一致。Portable DSP CI 通过。分发检测到 Python 音频 API 说明已过时，下一步用 `tools/check_public_api_index.mjs` 调查。 [使用指南](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="3種類のフィルターで24ビットwavを処理する"></a>
## 用三种滤波器处理 24 位 WAV

从 develop 的 `2d9cb5e6` 开始，峰值均衡、陷波和带通的 CLI 与本地 MCP 支持 3 字节 PCM24。Windows 单声道试验中，带通保留小于一个 PCM16 步长的信号，257 帧和 1024 帧两种块长输出一致。还检查了 RIFF 奇数长度填充、0 dB 均衡直通、陷波衰减和截断时不生成输出。新旧 DLL 的 PCM16 测试均通过，Ubuntu 也通过带通 OSTFP 重放。下一步将相同 I/O 用于高通和低通。 [PCM24 用法](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

<a id="バンドパスをostfpに保存して再生する"></a>
## 在 OSTFP 中重放带通滤波

从 develop 的 `45ca264b` 开始，Biquad 比较示例增加 `--band-pass`。在 Windows 上，Python 和 JavaScript 的 48 kHz、4,800 帧立体声 Float64 结果一致，舍入为 Float32 后也与 C ABI 一致。Q 为 5 时，1200 Hz 为 0.000 dB，6000 Hz 为 −28.092 dB。两个校验器均无诊断，三个旧 Python 比较均通过。下一步验证 Ubuntu 和 PCM24 I/O 复用。独立 DAW 重放仍未验证。 [比较步骤](../sdk/portable-dsp/README.md#band-pass-biquad-project)

<a id="バンドパスをwavとローカルmcpから使う"></a>
## 将带通滤波接入 WAV 和本地 MCP

从 develop 的 `c40c753e` 开始，PCM16 WAV 命令与 MCP 的 `portable_dsp_wav_band_pass` 可提取指定频段。Windows 的 48 kHz 立体声测试在 1200 Hz 得到 0.000 dB，在 6000 Hz 得到 −28.099 dB。CLI 每块 1024 帧、MCP 每块 257 帧的 WAV 完全一致。验证了无效值、禁止覆盖和旧 DLL 不公开该工具。原生 CI 在 Ubuntu、Windows、macOS 通过。下一步在 `examples/sdk/compare-high-pass-biquad.py` 中加入 OSTFP 重放。 [WAV 与 MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

<a id="portable-dspで周波数帯を取り出す"></a>
## 在 Portable DSP 中设计带通滤波

从 develop 的 `7ccea7f8` 开始，C++、C ABI 预览和 Python 加入带通设计。Windows Release 通过 14 项原生测试，每个 DLL 分别通过 9 项 Python 测试。48 kHz、Q 为 5 时，中心 1200 Hz 在容差内为 0 dB，6000 Hz 振幅保留不到 5%。257 和 1024 帧的 Float32 输出一致。C 接口遇到无效输入会保留系数。此前陷波 OSTFP 和 MCP 在 Ubuntu 通过，Windows 和 macOS 的 WAV 任务完成。下一步检查带通 CI，并接入 WAV。 [带通示例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

<a id="ノッチフィルターをostfプロジェクトに保存して再生する"></a>
## 在 OSTFP 中重放陷波滤波

从 develop 的 `2ac10d54` 开始，Biquad 比较支持 `--notch`。Windows 上 Python 和 JavaScript 的 48 kHz、4800 帧立体声 Float64 结果一致，舍入为 Float32 后与 C ABI 相同。Q 为 1 时，最后 50 ms 的 60 Hz 为 −92.133 dB、120 Hz 为 −1.597 dB。两个校验器无诊断，既有高通和峰值均衡示例通过。下一步核对 Ubuntu 的 `portable-dsp-standalone`。独立 DAW 重放仍未验证。 [OSTFP 比较步骤](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

<a id="ノッチフィルターをwavとローカルmcpから使う"></a>
## 用 WAV 和 MCP 应用陷波滤波

从 develop 的 `053fd2e4` 开始，PCM16 命令和 `portable_dsp_wav_notch` 共用处理逻辑。Windows 的 48 kHz 立体声测试最后 100 ms 中，60 Hz 的 RMS 下降超过 75 dB，120 Hz 变化为 −0.076 dB。CLI 每块 1024 帧与 MCP 每块 257 帧产生的 WAV 完全一致。验证了参数无效、禁止覆盖和旧 DLL 不公开。旧 DLL 测试及前一个原生 Ubuntu、Windows、macOS CI 均通过。仍需确认本次 CI 和独立 DAW。下一步使用 `examples/sdk/compare-high-pass-biquad.py` 和 JavaScript 版本检查保存后的陷波重放。 [WAV 与 MCP 示例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [CI 验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

<a id="portable-dspでノッチフィルターの係数を作る"></a>
## 设计陷波滤波系数

从 develop 的 `a6281992` 开始，C++、C ABI 预览和 Python 支持按频率和 Q 计算陷波系数。Windows Release 通过 14 项原生测试和 8 项 Python 测试，并确认旧 DLL 缺少该函数。48 kHz 的最后 100 ms 中，60 Hz 为 −153.6281 dB，另一声道的 120 Hz 为 −0.0765 dB。257 帧和 1024 帧处理逐字节一致。此前峰值均衡 OSTFP 的重放哈希未变，Ubuntu 通过两个 SDK 的重放及校验。下一步核对 CI 并接入 WAV 与 MCP。 [陷波示例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

<a id="ピーキングeqをostfプロジェクトに保存して再生する"></a>
## 在 OSTFP 中重放峰值均衡

从 develop 的 `757ed729` 开始，`--peaking-eq` 将独立运行时的系数写入 48 kHz OSTFP。Windows 两次执行的项目和音频文件一致。Python 和 JavaScript 的 4800 帧立体声 Float64 完全一致，舍入为 Float32 与独立 C ABI 相同。增益为 1200 Hz 时 +6.000 dB、6000 Hz 时 +0.241 dB。两个校验器均无诊断，原有高通示例通过。Ubuntu 已通过之前的 WAV 和 MCP 示例。下一步验证新的 OSTFP 重放。 [复现步骤](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

<a id="ピーキングeqをwavとローカルmcpから使う"></a>
## 用 WAV 和 MCP 应用峰值均衡

从 develop 的 `5161b52b` 开始，PCM16 命令和本地 MCP 支持峰值均衡。Windows 的 48 kHz 立体声测试在 1200 Hz 得到 +6.000 dB，在 6000 Hz 得到 +0.241 dB。MCP 每块 257 帧和 CLI 每块 1024 帧的输出逐字节一致。0 dB 时输出与输入一致。无效中心频率或 Q 不写出文件，现有文件不能覆盖。旧 DLL 仍公开高通，但不公开新均衡。下一步核对 Linux MCP，并在 OSTF 的 Biquad 中复用系数。 [WAV 与 MCP 输入](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

<a id="portable-dspでピーキングeqの係数を作る"></a>
## 设计峰值均衡系数

从 develop 的 `ea60f838` 开始，独立 C++、C ABI 预览和 Python 的 `design_peaking_eq` 接受中心频率、Q 和增益。Windows Release 通过 14 项原生测试和 7 项 Python 测试。48 kHz 下在 1200 Hz 增加 6 dB，振幅约为输入的 1.995 倍；257 和 1024 帧块的 Float32 一致。检查了无效设置和舍入导致极点失稳的边缘。此前 Ubuntu 短音符试听通过。下一步验证 Linux、macOS 并接入独立 WAV 和 MCP。 [均衡示例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

<a id="短いノートを元の長さの中で試聴する"></a>
## 在原时长内试听短音符

从 develop 的 `13dff15f` 开始，试听根据所选最短音符调整共用的起音和释放时间。Windows 通过 12 项测试。6/8 第 2 小节中 200 帧的贝斯音符起音与释放各占 100 帧。直接处理和 MCP 的 90000 帧 WAV 逐字节一致，音符尾端后为静音，已有 WAV 哈希不变。下一步在 `portable-dsp-standalone` 中复验短音符。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

<a id="生成したフレーズのパートを選んで試聴する"></a>
## 选择生成 Phrase 的声部试听

从 develop 的 `39614b13` 开始，直接和 MCP 试听支持 `--part`。Windows 通过 11 项测试，指定不存在的声部时不输出。在含速度变化的 6/8 第 2 小节中，只听贝斯并应用力度时，两条路径的 90000 帧立体声一致。全混音默认与启用力度的哈希不变。现有小节和轨道图也适用于独奏。Ubuntu 已通过此前的力度试听，下一步在 `portable-dsp-standalone` 复验声部选择。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

<a id="試聴でノートのベロシティーを反映する"></a>
## 试听时应用已保存的音符力度

从 develop 的 `b270a5d8` 开始，直接和 MCP 试听支持 `--note-velocity`。Windows 通过 10 项测试。将含速度变化的 6/8 第 2 小节中的力度设为 64，以 48 kHz 渲染为立体声 PCM16：MCP 每块 257 帧，直接路径每块 4096 帧，全部 90000 帧一致。默认增益的 WAV 哈希不变，选项仅修改发音增益，因此可继续使用原有示意图。此前 Linux 已复核 Windows 与 macOS 设备记录。下一步在 `portable-dsp-standalone` 比较试听输出。 [试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

<a id="再起動後に保存済みデバイスとの対応を照合する"></a>
## 重启后核对已保存设备的绑定

从 develop 的 `b3569871` 开始，原生宿主的测试列表包含实例对应的已保存通道和设备 ID。Windows 的 VST3 和 CLAP 测试使用 `--require-device-bindings` 通过保存、重启、撤销和证据复核。产品 ID 保持不变时，仍会拒绝共享、调换或缺少保存绑定的重启记录。此前 Linux CI 已核对 Windows 和 macOS 构件的来源提交及校验工具。下一步确认 macOS 上同一产品的两个 AUv3 实例及 Linux 重放。 [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [校验步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="公開した検証記録を作成コミットと照合する"></a>
## 核对公开验证记录的来源提交

从 develop 的 `7884dc3a` 开始，`--source-commit` 让两个 CI 宿主记录生成时的 Git SHA。Linux 同时核对该 SHA 与实际校验器文件的标识。Windows 的 VST3 和 CLAP 通过测试 SHA 的记录和核对，并拒绝替换 SHA 或校验器哈希的记录。旧记录仍可用默认模式校验。上一次 Linux 任务已重放 Windows 和 macOS 的证据。下一步核对新增 SHA 校验的 CI，并应用于另一种宿主实现。 [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
