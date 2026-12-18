<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-015.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-015.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-015.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-015.md)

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

[全部记录](PROGRESS.md) · 1401–1500

<a id="録音リージョンのテンポ変更を確認した記録を検証"></a>
## 验证录音区段变速的接受记录

从 develop 的 345386d1 起，参考操作显示整份审查结果的 SHA-256，其中包含秒位置和静音区间。仅在当前结果与调用方指定的审查一致时创建接受记录。10 项测试通过，涵盖 MusicXML 仅空白变化、Core 不变但 Manifest 变化以及 WAV 标识不同。源文件保留原样，候选由后续操作生成。下一步是将已接受的单个区段转换为更新引用的 OSTFP 候选。正式发布暂缓。 [创建并验证接受记录](../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

<a id="録音を含むostfpのテンポ変更を事前に比較"></a>
## 预览含录音的 OSTFP 的速度变更

从 develop 的 eaeef902 起，只读参考工具可比较单个原生录音区段在变速前后的秒位置、读取终点及静音。6 项测试通过，涵盖后续速度事件、120.1 BPM 的精确分数、Comp 或 WAV 不匹配的拒绝。CLI 也保留了原始 OSTFP。下一步是定义显式接受使用的标识与时效条件。写入保存结果及正式发布暂缓。 [应用速度前审查录音区段](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

<a id="ネイティブ録音のフレーム位置を元coreの十進bpmで計算"></a>
## 使用 Core 的十进制 BPM 计算原生录音帧位置

从 develop 的 ecce90be 起，Python 和 JavaScript 使用原始 JSON 中的 BPM 计算 Visit 播放位置和 Audio Comp 的截取范围。120.1 BPM 时理想终点帧为 12002000/1201，另一组 9608 Hz 的例子与帧区间 [4400, 5600) 完全一致。跨语言参考比对、TypeScript 构建、JavaScript 84 项和 Python 72 项测试均通过。下一步是定义核对录音位置变化后应用变更的条件。真实 DAW 验证与正式发布暂缓。 [复现帧位置检查](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="録音リージョンの秒位置と素材フレームを別々に照合"></a>
## 分别核对录音区段的秒位置和素材帧

从 develop 的 5f079ead 起，参考测试比较在 120 BPM 和 108.125 BPM 下引用相同 WAV 帧的原生录音。播放起点从 1/2 秒移至 96/173 秒，较慢速度下选定的帧提前用完。Python 与 JavaScript 的 Visit 检查一致。现有 OSTFP 导入将含录音区段的 Production 标记为需审查。120.1 BPM 时，Python 的帧分数与 JSON 精确十进制计算结果略有差异。下一步是检查两种 SDK 的速度读取路径。音频渲染及正式发布暂缓。 [录音区段与速度](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

<a id="ostfpのテンポ保存と復元をjavascriptとpythonで照合"></a>
## 比较 JavaScript 与 Python 的 OSTFP 速度保存和恢复

从 develop 的 2fa66c63 起，JavaScript 参考宿主也使用 Python 生成的 OSTFP 候选。两种宿主在独立的 SQLite 数据库中验证冲突、保存、撤销和重做，修订、ZIP、Core、Production 和 WAV 的 SHA-256 以及输出路由均一致。Python 核实了 JavaScript 的四条保存回执，并确认冲突时没有回执。下一步是在含原生录音区段的 Production 中保留源帧，验证秒位置如何变化。真实 DAW 测试与正式发布暂缓。 [在两种宿主中复现检查](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="ostfpのテンポ取り込みを条件付き保存とundoに接続"></a>
## 将 OSTFP 速度导入接入条件保存与撤销

从 develop 的 cd2e5733 起，Python 参考宿主复现了竞争保存：另一连接修改 Manifest 标题，包内 Core 保持不变。宿主拒绝基于旧 ZIP 的候选，重载后保存速度和记谱符号并保留新标题。撤销和重做逐字节恢复两个 ZIP。重开后也核对了 WAV、素材绑定、路由和引用哈希。下一步是在 JavaScript 参考宿主中执行同样的验证。真实 DAW 测试与正式发布暂缓。 [保存与恢复示意图](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

<a id="musicxmlの冒頭テンポをostfp候補に反映"></a>
## 将 MusicXML 初始速度写入 OSTFP 候选

从 develop 的 09921092 起，参考示例预览 OSTFP、包内 Core、MusicXML 的标识及待变更成员，核对后生成候选。它更新静态路由 Production 与 Manifest 的引用，保留 WAV 和素材绑定，并报告超出范围的自动化、Core 修订信息和 Manifest 元数据。7 项测试、6.0 模式验证、JavaScript 重新打开与 WAV 解析均通过。保存到已有 OSTFP、撤销与正式发布暂缓。 [OSTFP 候选生成示意图](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

<a id="単体coreのテンポ保存をjavascriptとpythonで照合"></a>
## 比较 JavaScript 与 Python 的独立 Core 速度保存

从 develop 的 4a3e6f24 起，JavaScript 参考宿主保存了 Python 生成的候选。各自在独立 SQLite 数据库中验证冲突、重载、保存、撤销和重做，修订和 Core 的 SHA-256 均一致。Python 验证了 JavaScript 的四条回执，并确认拒绝保存时没有回执。下一步检查对 OSTFP Manifest 及附属文档的影响。真实 DAW 和 OSTFP 保存尚未验证，正式发布暂缓。 [在两种宿主中复现检查](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxmlのテンポ取り込みを条件付き保存とundoに接続"></a>
## 将 MusicXML 速度导入接入条件保存与撤销

从 develop 的 58ecd776 起，Python 参考宿主使用两个 SQLite 连接验证保存前插入曲名变更的情况。宿主拒绝过期候选，且没有写入回执。重载并重建候选后，可同时保存初始速度和记谱符号，保留已保存的曲名及后续速度事件。撤销和重做逐字节恢复各自的乐曲数据，重新连接也确认了最终结果。下一步是在 JavaScript 宿主中比对保存和撤销。OSTFP 支持和正式发布暂缓。 [保存冲突示意图及执行步骤](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

<a id="musicxml冒頭テンポのcore候補を生成"></a>
## 为 MusicXML 初始速度生成 Core 候选

从 develop 的 15af8b9c 起，候选生成会核对预览中的两个 SHA-256，并在 Core 添加缺失的初始速度和记谱符号。7 项测试验证了无关 JSON 和小数的保留、无需变更时与原字节完全一致，以及输入变化或冲突时拒绝操作。CLI 候选通过 6.0 模式验证，并在两种 SDK 中成功重开。写回原文件、撤销和 OSTFP 尚未实现。下一步是接入参考宿主的条件保存。正式发布暂缓。 [生成并重新打开候选](../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

<a id="musicxml冒頭テンポの適用プレビューを追加"></a>
## 预览应用 MusicXML 初始速度

从 develop 的 fa86f58d 起，Python 参考示例读取 MusicXML 和现有 Core，判断初始速度及指定 Notation 小节的符号应新增、复用还是报告冲突。结果记录源文件 SHA-256 和采用依据。10 项测试通过，涵盖小数差异、等值数字写法、ID 冲突及与事件绑定的已有符号。下一步是核对原始字节，并生成保留无关 JSON 的 Core 候选。文件写入、公开 SDK API 及正式发布暂缓。 [导入预览](../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

<a id="musicxmlの冒頭テンポの保存先をcoreサンプルで確認"></a>
## 用 Core 示例确认 MusicXML 初始速度的保存位置

从 develop 的 f50aae5d 起，示例将 108.125 BPM 的播放速度放在 Core 的 tick 0，并将附点四分音符＝90 放在 Notation 小节开头。精确分数与 MusicXML 读数一致，示例通过 6.0 模式验证以及 Python、JavaScript 的音符读取。已有项目的冲突判断和写入尚未实现。下一步是依据已有速度和小节 ID 验证候选。正式发布暂缓。 [Core 保存示例与验证方法](../examples/sdk/musicxml-playback/README.md#tempo-placement)

<a id="musicxmlの冒頭テンポを読み取る参照ツールを追加"></a>
## 添加 MusicXML 初始速度参考读取器

从 develop 的 7b133ad3 起，参考工具读取 MusicXML 4.0 的起始指示，通过 JSON 返回源位置、记谱显示值、四分音符等价值、显式播放速度和选用来源。4 项测试覆盖了 23 个诊断用例，另通过了与 3 个已有示例的比对及 Core 的 4 次 Visit。下一步是在写入前核对与现有 Core 和 Notation 的映射。公开 SDK API、Core 写入、播放与正式发布暂缓。 [参考读取器和诊断](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

<a id="musicxmlの表示テンポと明示再生テンポを別々に照合"></a>
## 分别核对 MusicXML 的记谱速度和显式播放速度

从 develop 的 dacbf78c 起，测试比较了播放速度为 135 BPM、108 BPM 和未显式指定的三种情况。保留附点四分音符＝90 的标记，确认首个 2/4 小节在显式 108 BPM 下为 10/9 秒，在采用标记推导的 135 BPM 时为 8/9 秒。三种情况均通过官方 4.0 XSD 和专用检查器。下一步是定义有限范围速度导入的输入与诊断。转换器、音频输出尚未验证，正式发布暂缓。 [预期时长与验证代码](../examples/sdk/musicxml-playback/README.md)

<a id="musicxmlの記譜と再生を照合するサンプルを追加"></a>
## 添加核对 MusicXML 记谱与播放的示例

从 develop 的 9a44e76f 起，MusicXML 示例包含仅作用于长笛的渐强、附点四分音符＝90、显式播放速度 135 BPM 及第一、第二结尾。示例通过官方 4.0 XSD 和检查器。Python SDK 读取按预期值准备的 Core，确认小节 1→2→1→3 的音符起止位置。下一步是添加显式速度与标记的四分音符等价值不同的示例。转换器、真实应用播放尚未验证，正式发布暂缓。 [图解与复现步骤](../examples/sdk/musicxml-playback/README.md)

<a id="全トラックの一括解除を実daw向けの採取検証に追加"></a>
## 在真实 DAW 采集验证中加入全轨解冻

从 develop 的 db56f2e8 起，`--all-track-unfreeze` 可核对含 MIDI 和音频的 13 个 OSTFP 阶段、59 个 WAV 及修订记录。检查器核对保存冲突后的两条轨道冻结状态与推子值、解冻后的两路信号和保留的 WAV，以及撤销和重做后的 ZIP。29 项模拟测试通过，能检测仅解冻一条轨道、恢复 ZIP 被修改、拒绝时修订错误推进及 MIDI 信号错误。真实 DAW 采集仍需兼容适配器。正式发布暂缓。 [采集全轨解冻结果](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

<a id="一括解除の保存とundoを参照ホストで検証"></a>
## 在参考宿主中验证全轨解冻、保存和撤销

从 develop 的 877a8616 起，参考示例在同一修订中解冻 MIDI 和音频。发生保存冲突后，已保存的 ZIP 保留两条冻结记录与另一编辑方先保存的推子值。重载后，宿主拒绝基于旧 ZIP 的请求，针对当前 ZIP 一次保存全轨解冻。公开格式读取器解析了两个 WAV，撤销和重做精确恢复了前后两个 ZIP。两种参考宿主的 16 个保存阶段一致。真实 DAW 播放尚未验证，正式发布暂缓。 [全轨解冻、保存和撤销示意图](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

<a id="全トラックのフリーズを一括解除するsdk-apiを追加"></a>
## 添加一次解冻所有轨道的 SDK API

从 develop 的 a271b9fe 起，`stageDraftTrackUnfreezeAll` 和 `stage_draft_track_unfreeze_all` 检查所有冻结轨道能否恢复原输入，并生成移除冻结记录的 OSTFP 保存候选。WAV 与混音器设置保留；输入缺失时不生成候选。两种 SDK 的 9 个用例通过，涵盖 MIDI 与音频一并解冻、逐轨比较、输入 ZIP 冲突及更新 DSP 引用。下一步是接入参考宿主的条件保存与撤销。真实 DAW 验证和正式发布暂缓。 [全轨解冻图解与示例](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

<a id="再レンダーを実daw向けの採取検証に追加"></a>
## 在真实 DAW 采集验证中加入替换渲染

从 develop 的 69c1f849 起，`--rerender` 可验证 12 个 OSTFP 阶段、48 个 WAV 和修订记录。它核对先保存的推子值、拒绝过时输入、两个 WAV 的绑定和选择 ID，以及撤销和重做后的 ZIP。原有采集格式仍受支持。24 项模拟测试通过，覆盖 MIDI 与音频的正常情况，并能检测输入哈希、主输出信号、选择 ID 和恢复 ZIP 错误。真实 DAW 采集仍需兼容适配器。正式发布暂缓。 [采集替换渲染](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

<a id="再レンダーの条件付き保存とundoを参照ホストで検証"></a>
## 验证替换渲染的条件保存与撤销

从 develop 的 726a4103 起，生成替换候选后，由另一连接先保存推子值。冲突保存不写回执，重载后宿主仍拒绝基于旧 ZIP 的提案。基于当前 ZIP 的替换一次修订即可保存，重开时确认了新 WAV 和竞争中胜出的推子值。旧 WAV 仍可访问，撤销和重做精确恢复各自的 ZIP。Node.js 和 Python 的 12 个保存阶段一致。真实 DAW 尚未验证，下一步是将相同观测纳入独立 DAW 的采集流程。正式发布暂缓。 [保存和重开示意图](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

<a id="再レンダーでフリーズ音声を差し替えるapiを追加"></a>
## 添加重新渲染并替换冻结音频的 SDK API

从 develop 的 cf2dfaa3 起，TypeScript/JavaScript 的 `stageDraftTrackRerender` 与 Python 的 `stage_draft_track_rerender` 以冻结 ZIP 为基准，添加新 WAV 及其 Manifest 引用，仅在数组原位置更新目标冻结记录。旧 WAV、其他冻结记录和混音编辑均保留。两种 SDK 均通过 10 个替换用例和 74 个既有冻结用例。下一步是在参考宿主中核对条件保存、重载和撤销。真实 DAW 测试仍需兼容适配器。正式发布暂缓。 [图解与 API 用法](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

<a id="dawアダプターの起動と出力の照合を接続"></a>
## 在同一次执行中启动 DAW 适配器并验证输出

从 develop 的 f5d6ee52 起，`--host-adapter` 将采集请求 JSON 和输出位置传给 DAW 适配器，并在同一次运行中验证输出。验证通过后记录适配器、请求和各输出的 SHA-256，也可继续验证已采集的目录。模拟适配器覆盖基础与扩展采集、异常退出、超时、输出缺失和目标目录已有文件。真实 DAW 尚未验证，下一步是接入真实 DAW 适配器。正式发布暂缓。 [适配器命令与 JSON 字段](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

<a id="実daw向けの採取検証にフリーズ中の編集を追加"></a>
## 在 DAW 采集验证中检查冻结期间的编辑

从 develop 的 2838ec3b 起，`--device-edit` 使用 11 个 OSTFP 阶段、44 个 WAV 和修订历史，确认拒绝后保存状态保持原样、解冻与编辑一次保存，以及撤销和重做恢复 ZIP 与信号。原有六阶段检查仍然可用。12 项模拟测试通过，涵盖 MIDI、音频，以及错误修订、信号或恢复 ZIP 的检测。真实 DAW 和插件尚未验证。下一步通过兼容适配器采集真实数据。正式发布暂缓。 [扩展采集与验证流程](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

<a id="フリーズ中の編集と解除を伴う編集の保存を照合"></a>
## 核对冻结中编辑与解冻后编辑的保存

从 develop 的 9dc1f9f5 起，Node.js 与 Python 参考宿主比较了冻结时修改推子和修改原设备控制的行为。推子更改保留冻结 WAV，仅更改原设备控制则被拒绝。解冻与编辑可通过条件保存提交为一个修订。编辑失败时保留已保存 ZIP 和通知状态。一次撤销或重做精确恢复各自 ZIP。两种语言的九个阶段和两次拒绝一致。真实 DAW 尚未验证，下一步将相同操作加入独立采集步骤。正式发布暂缓。 [编辑与保存示意图](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

<a id="途中で有効になるデバイスのフリーズ依存関係を検査"></a>
## 检查中途启用的设备冻结依赖

从 develop 的 b14149a0 起，冻结候选会在同一 tick 应用启用和旁路的阶跃自动化，再检查实际启用区间所需的 DSP 素材和原生状态。冻结不含结束 tick，解冻检查完整的实时播放时间线。两种 SDK 各通过 74 个用例，其中新增 9 个，参考宿主、信号路径及 7 项模拟采集也通过。DSP 执行和真实 DAW 尚未验证，下一步比较冻结时编辑原设备控制及推子后的保存行为。正式发布暂缓。 [保存候选的依赖关系](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="portable-dspの依存素材を検査してフリーズ解除を保存"></a>
## 保存冻结与解冻候选时核对 Portable DSP 依赖素材

从 develop 的 5b45bed4 起，保存候选会验证启用的 Portable DSP 图、通道分配及系数等素材引用。它同时更新 Production 的 SHA-256 引用和 Manifest 哈希，保留图定义与系数文件。两种 SDK 各通过 65 个用例，参考宿主、信号路径与 7 项模拟采集也通过。DSP 执行和真实 DAW 往返尚未验证，下一步检查因启用或旁路自动化而中途使用的素材。正式发布暂缓。 [依赖素材与保存示意图](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

<a id="元のpcm-wavと素材の宣言値を照合"></a>
## 比较原始 PCM WAV 与素材声明

从 develop 的 8ffbcba8 起，若 SDK 支持的整数 PCM WAV 的实际帧数、声道数或采样率与 Production 声明不同，就拒绝生成冻结或解冻候选。新增 3 项后，两种 SDK 各通过 58 项用例，参考宿主、信号路径及 7 项模拟采集也通过。下一步检查选择 Portable DSP 的设备在播放路径上使用的已保存素材。真实 DAW 测试需兼容适配器。正式发布暂缓。 [源素材检查条件](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="フリーズと解除の保存前に元の音声範囲を検査"></a>
## 保存冻结或解冻前检查原音频范围

从 develop 的 1e9416ad 起，TypeScript/JavaScript 与 Python 拒绝超出素材声明帧数的区段，以及淡入淡出总长度超过区段长度的设置。已有的包检查也会拒绝失效的 Core 轨道引用。冻结 16 项、解冻 10 项、声明和冻结 WAV 29 项，以及参考宿主和 7 项模拟采集检查均通过。源音频解码和真实 DAW 尚未验证。下一步用 `examples/sdk/track-freeze/check-stage.py` 核对整数 PCM WAVE 与素材声明值。正式发布暂缓。 [候选生成图解与限制](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="オーディオトラックのフリーズで元のwavと配置を照合"></a>
## 冻结音频轨道时核对源 WAV 和放置位置

从 develop 的 fcc5fb8c 起，真实 DAW 采集检查器支持单个音频区段。它通过 Manifest 解析源 WAV，分别计入素材起始帧和开始 tick，构造 22,500 帧并与采集信号及冻结 WAV 比对。模拟数据将素材帧 1500 开始的音频放在时间线帧 3750，并确认前后均为静音。检查可发现错误的源偏移或解冻时的区段变化。真实 DAW 的 MIDI 与音频采集仍需兼容适配器。正式发布暂缓。 [设置与复现步骤](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="実dawのmidiフリーズ計測を照合する手順を追加"></a>
## 添加真实 DAW 的 MIDI 冻结采集验证步骤

从 develop 的 4f6583f1 起，工具比较外部宿主提供的 6 个 OSTFP 阶段和 24 个 WAV，核对原始乐曲与素材、冻结 WAV、推子前后发送及主输出信号。拒绝基于旧修订的解冻后，以及以当前修订解冻并撤销后，ZIP 必须与已保存推子变更的 ZIP 完全一致。4 个模拟采集验证了正常结果，并能检测 ZIP 被改动、发送取样点对调和重复播放。真实 DAW 与插件验证仍需兼容采集适配器。正式发布暂缓。 [采集与核对步骤](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="midiフリーズと2種類のセンドの信号を検証"></a>
## 验证 MIDI 冻结与两种发送信号

从 develop 的 06b16bc6 起，TypeScript/JavaScript 与 Python 的播放路径检查会返回已保存的推子前和推子后发送。Python 参考宿主将测试乐器与插入效果产生的 360,000 帧 PCM 与冻结 WAV 比对。冻结时跳过两个处理器。推子减半后，推子前发送仍为 1920，推子后从 1920 降为 960。解冻恢复两个处理器并保留推子值。JavaScript 核对了各阶段的发送设置。重新验证了已有的 50 项冻结用例、SQLite 宿主的 6 个阶段及 Python 的 55 项字节处理测试。真实 DAW 的信号和插件处理尚未验证。下一步用兼容适配器采集真实宿主的音频、保存和撤销。正式发布暂缓。 [信号路径与复现步骤](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

<a id="参照ホストでフリーズの条件付き保存undoと音声選択を検証"></a>
## 在参考宿主验证冻结的条件保存、撤销与音频选取

从 develop 的 55f769fb 起，新增 `examples/sdk/track-freeze/check-host.py` 和 Node.js 参考宿主。独立 SQLite 连接验证保存结果和操作记录，两种 SDK 的 6 个保存检查点一致。存在竞争时，解冻保存保留现有 ZIP；重开后解冻保留先保存的增益。撤销逐字节恢复前一个 ZIP。单音频区段示例只在冻结时读取推子前的渲染 PCM 样本。已有 50 项用例也通过。真实 DAW 音频输出、插件处理和 MIDI 播放尚未验证。下一步检查含乐器、插入效果和发送的路径。正式发布暂缓。 [参考宿主运行示例](../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

<a id="フリーズ解除候補でミキサー設定と元の素材を保持"></a>
## 在解冻候选中保留混音设置和原素材

从 develop 的 1a3b2a8b 起，TypeScript/JavaScript 与 Python 可生成仅解冻目标通道的 OSTFP 草案候选。两种 SDK 的候选逐字节一致，保留后续修改的增益、声像和发送、其他通道的冻结记录、现有 WAV 及 Manifest 引用。若通道已恢复实时处理，则原样返回输入 ZIP；若原音频无法解析或检查后 ZIP 发生变化，则拒绝。在移除最后一条冻结记录后，也确认可用常规 OSTFP 读取器打开。8 项解冻和 42 项既有冻结用例通过。下一步接入参考宿主的条件保存与撤销，并验证冻结和解冻后的信号路径。正式发布暂缓。 [解冻候选示例](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

<a id="フリーズ音声を含む草案ostfpの保存候補を作成"></a>
## 生成含冻结音频的 OSTFP 草案候选

从 develop 的 38e55655 起，TypeScript/JavaScript 与 Python 将宿主提供的 PCM WAVE 和冻结记录写入保存候选 ZIP。操作核对渲染源 ZIP 的 SHA-256，保留乐曲数据、现有 WAV 和混音设置。两种 SDK 的 MIDI 与音频候选均逐字节一致。13 项候选生成、11 项含音频检查和 18 项声明检查通过。条件保存和播放由宿主处理。下一步使用 `examples/sdk/track-freeze/check-stage.py` 验证仅解冻目标通道且保留渲染与其他记录的候选。正式发布暂缓。 [候选生成图解与示例](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

<a id="草案ostfpのフリーズ音声とフレーム数を照合"></a>
## 核对 OSTFP 草案的冻结音频与帧数

从 develop 的 8c571e2b 起，TypeScript/JavaScript 与 Python 增加了 OSTFP 草案冻结检查 API。通过 Manifest 的显式绑定解析嵌入的 WAV，并校验 PCM 声道数、采样率和实测帧数。所需帧数根据保存的小数 BPM 和后续速度变化精确向上取整。两种 SDK 各通过 18 项声明用例与 11 项音频用例。既有公开读取器仍拒绝草案。TypeScript 构建、两种 SDK 的区间时长测试和 API 索引检查通过。播放及冻结、解冻的应用仍待实现。下一步借助 `examples/sdk/track-freeze/check-bound.py` 验证一并保存 WAV、Manifest 绑定和冻结记录。正式发布暂缓。 [检查图解与示例](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

<a id="保存済みトラックフリーズの宣言を両sdkで検査"></a>
## 在两种 SDK 中检查已保存的轨道冻结声明

从 develop 的 4b6910a3 起，TypeScript/JavaScript 新增 `inspectDraftTrackFreezes`，Python 新增 `inspect_draft_track_freezes`。API 从保存的 Production 记录读取通道和素材 ID 及结束 tick，报告过期的乐曲数据、缺失或重复的声明及声道数不符，并保留原始 Production JSON。TypeScript 构建和 18 个共享用例均通过，运行示例还核对了已有 OSTFP 的乐曲数据 SHA-256。通过 Manifest 解析实际素材、校验 PCM 和帧数以及写入冻结或解冻尚待实现。下一步接入已有 Manifest 解析和 PCM、速度检查。正式发布暂缓。 [运行检查示例](../examples/sdk/track-freeze/README.md)

<a id="音声付きostfpの同一性比較を小さな区間に分割"></a>
## 分块比较含音频的 OSTFP 档案

从 develop 的 59c7aa0b 起，TypeScript 外部会话在编辑或重载时以最多 64 KiB 的分块比较 OSTFP 字节。分别读取的相同数据不会触发重载通知。仅末尾相差一个字节的编辑可以提交，撤销可恢复原字节。TypeScript 构建、专项回归、Windows VST3 的含音频 OSTFP 与独立 Core 参考测试均通过。公开 API 和格式规则维持原样。正式发布暂缓，第三方 DAW 同步测试等待兼容适配器。 [运行重载示例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="第三者dawの同期記録を照合するチェッカーを追加"></a>
## 添加第三方 DAW 同步记录检查器

从 develop 的 21fde66a 起，`examples/sdk/tools-editing/check_project_sync.py` 核对九个阶段，包括打开两个 Tool、变更授权、丢弃旧通知和响应、保存、撤销/重做及重载，并检查保存和重载时的 OSTFP。4 项测试通过，包含独立进程运行模拟适配器。检查器拒绝越权信息、通过已失效订阅重新读取、保存期间的多余通知、音频修改及 Production Session 引用不一致。第三方 DAW 验证仍需兼容适配器，计划使用 `check_project_sync.py --vst3 … --host-adapter … --host-build … --evidence …`。正式发布暂缓。 [外部 DAW 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="redo後のvst3提案を両sdkで検証"></a>
## 在两种 SDK 中验证重做后的 VST3 提案

从 develop 的 0ce7661a 起，Windows VST3 参考插件在重做后提出将力度从 75 改为 65。Node 和 Python 在仅允许读取音高的授权下于编辑前拒绝，并在音符编辑授权下仅应用并保存一次相同提案。两个 Tool 各获取一次修订 5，仅音高视图只收到保持原样的音高。两种 SDK 保存的 OSTFP 一致，并保留原始 WAV 和既有回执。Windows 含音频 OSTFP、独立 Core 参考测试及 API 索引检查均通过。

两种参考宿主也均通过了已有编辑配置的 40 项 JSON 用例及 30 项 Windows VST3 用例。参考同步检查至此完成。尚需在第三方 DAW 中通过实际通知、保存与撤销/重做路径完成一组互操作测试，当时缺少适配器。流程使用 `examples/sdk/tools-editing/check.py --vst3 … --host-adapter … --host-build … --evidence …`，并在 DAW 侧记录两个订阅的通知与读取。正式发布暂缓。 [在外部 DAW 中验证](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="再接続後のredo保存と古い保存改訂の拒否を検証"></a>
## 验证重连后保存重做，并拒绝旧保存修订

从 develop 的 73958a21 起，Node 和 Python 在撤销重连后做出的曲名编辑后保存了重做。编辑曲名后的 OSTFP 被逐字节恢复，两个 VST3 Tool 各获取一次修订 4，保存未触发额外读取。曲名编辑和重做的回执可分别核对。即便内容相同，基于旧保存修订的写入也被拒绝。Windows 含音频 OSTFP 和独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 的重做后路径加入新的 VST3 力度提案并检查授权。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の曲名編集をundoし保存内容を照合"></a>
## 撤销重连后的曲名编辑并核对保存内容

从 develop 的 20e16d95 起，Node 和 Python 撤销并保存了重连后的曲名编辑。先前保存力度时的 OSTFP 连同 WAV 被逐字节恢复。力度编辑、曲名编辑和撤销的回执分别得到核对。音符视图和仅音高视图的 VST3 Tool 各获取一次修订 3，保存时未再次读取。Windows 含音频 OSTFP 和独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步使用 `examples/sdk/tools-editing/project-sync-saved.mjs` 保存重做，验证跟踪修订 4 并拒绝基于旧修订的写入。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再接続後の初回編集を両vst3インスタンスに反映"></a>
## 将重连后的首次编辑同步到两个 VST3 实例

从 develop 的 f0a862d4 起，独立进程重新打开 OSTFP，以新授权编辑并保存曲名。音符视图和仅音高视图的 VST3 Tool 各获取一次修订 2，重复通知未触发额外读取。音符视图保留力度 75，仅音高视图收到原音高。Node 和 Python 保存结果一致，保留了 WAV 和力度编辑回执。Windows 含音频 OSTFP 与独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 撤销曲名编辑，恢复力度保存时的 OSTFP，并验证独立回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3再接続時に音程側が先に表示できることを確認"></a>
## 验证 VST3 重连时仅音高 Tool 可先读取

从 develop 的 e57d7bd3 起，两次复现了重连音符视图暂时无法读取修订 1 的情况。仅音高 Tool 先读取一次，音符 Tool 等待。音符响应就绪后，无需额外通知，音符 Tool 即读取一次保存的力度。Windows 含音频 OSTFP 和独立 Core 参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 在重载后编辑，确认各 VST3 订阅推进到修订 2。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後のノートと音程をwindows-vst3で照合"></a>
## 在 Windows VST3 中核对重载后的音符与音高

从 develop 的 2222fbfd 起，使用 Node 和 Python 保存并重载后获得的视图，重新连接音符和仅音高的 VST3 实例。两者各获取一次修订 1，并在读取前后拒绝旧连接的修订 10 通知。音符视图包含力度 75，受限视图仅获得相同音高。Windows 含音频 OSTFP 与独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步通过 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 延迟首次音符响应，观察对仅音高读取的影响。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存したベロシティを別プロセスで再読込"></a>
## 在独立进程中重载已保存的力度

从 develop 的 b769c7b6 起，Node 和 Python 分别在独立进程中重开另一方保存的 OSTFP。曲名、仅音高和音符订阅从修订 1 开始，拒绝前一进程的通知和读取 ID。音符视图返回力度 75，受限视图仅返回相同音高。OSTFP 与 WAV 的标识以及重做和力度编辑的回执也完成核对。Windows 含音频 OSTFP 与独立 Core 参考测试通过。重开后立即连接 Windows VST3 及第三方 DAW 尚未验证。下一步用 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 复现新的 VST3 订阅。正式发布暂缓。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="音程のみの権限からのベロシティ編集を拒否"></a>
## 拒绝仅音高授权下的力度编辑

从 develop 的 243fcd60 起，先从仅音高订阅提交同一力度变更。Node 与 Python 宿主在执行编辑前拒绝，保留修订 9 和保存的 OSTFP，未产生新回执或 Windows VST3 额外读取。使用音符编辑授权重新提交相同提案 ID 与内容时仅应用并保存一次。Windows 含音频 OSTFP 和独立 Core 的参考测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步通过 `examples/sdk/tools-editing/project-sync-saved.mjs` 让独立进程重开最终 OSTFP 并核对各授权视图及回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のベロシティ編集と音程のみの購読を照合"></a>
## 恢复冲突后核对力度编辑与仅音高订阅

从 develop 的 2e8fac95 起，含音频 OSTFP 的参考试验在 Node 与 Python 中保存重做后追加独立的音符编辑授权，将选定音符的力度从 90 改为 75。仅订阅音高的 Windows VST3 Tool 只读取一次，并只收到未变化的音高。两种 SDK 保存的 OSTFP 字节一致，保留 WAV 和文档引用。回执可依据先前重做的存储修订核对。Windows 含音频 OSTFP 与独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步用 `examples/sdk/tools-editing/project-sync-reopen.mjs` 与 `project_sync_reload.py` 验证同一编辑在仅音高订阅下被拒绝，在编辑授权下可应用。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後のredoを保存し保存記録を個別に照合"></a>
## 冲突恢复后保存重做并逐一核对回执

从 develop 的 e490dbb0 起，重做恢复了冲突恢复后的曲名编辑并保存项目修订 9。Node 与 Python 的 OSTFP 连同 WAV 逐字节一致。另一个进程的中途保存，以及曲名编辑、撤销和重做的回执均分别核对。即使字节匹配当前 OSTFP，基于较旧编辑修订的写入也被拒绝。Windows 上两个 VST3 Tool 在重做时各读取一次，保存不额外读取。含音频 OSTFP 和独立 Core 测试通过。第三方 DAW 尚未验证，正式发布暂缓。下一步以另一个音符编辑授权修改力度，确认仅音高视图看不到力度，同时保存的 OSTFP 保留编辑和音频。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧した後のundoを保存"></a>
## 从重试冲突恢复后保存撤销

从 develop 的 dce97f98 起，Node 和 Python 均撤销了冲突恢复后的曲名编辑并保存修订 8。另一进程先前保存的 OSTFP 连同 WAV 逐字节恢复。即使 OSTFP 标识相同，原保存与撤销保存也可按各自存储修订和操作 ID 独立核对。文件内容相同的较旧存储修订仍被拒绝写入。Windows 上两个 VST3 Tool 在撤销时各读取一次，保存时不额外读取。含音频 OSTFP、独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步保存重做并核对恢复曲名后的 OSTFP 和回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再試行の競合から復旧し新しい保存改訂で編集を継続"></a>
## 重试冲突后重新加载并基于新保存修订继续编辑

从 develop 的 e703e783 起，重试被拒后，宿主显式放弃编辑中的变更，将另一进程保存的 OSTFP 重载为项目修订 6。Node 与 Python 将新的曲名编辑推进到修订 7，并基于恢复的保存修订提交。两次保存的回执分别核对，被拒绝的操作没有回执。Windows 上两个 VST3 Tool 在重载和编辑时各读取一次，保存时没有额外读取。含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步撤销恢复后做出的编辑，精确恢复另一进程的 OSTFP，并核验独立的恢复回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存失敗と再試行の間に別プロセスの保存が入る場合を検証"></a>
## 验证保存失败与重试之间的竞争保存

从 develop 的 ef9d00bf 起，试验故意使回执写入失败，在重试前由另一个进程保存不同的 OSTFP。Node 和 Python 拒绝使用相同操作 ID 的过时重试，并保留编辑中的曲名和音高视图，以及竞争中胜出的 OSTFP 和回执。被拒操作没有回执。通过 Windows VST3 重放记录，确认拒绝后未额外读取。含音频 OSTFP 与独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步显式重载先保存的版本，并从其存储修订继续编辑。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="競合復旧後の保存記録の書き込み失敗と再試行を検証"></a>
## 验证冲突恢复后的回执写入失败与重试

从 develop 的 ff243d08 起，重载后的第一次保存被故意设为回执写入失败。Node 和 Python 保留了修订 5 的编辑中曲名和音高视图、修订 4 的保存状态，以及先保存的 OSTFP 和回执。移除故障后，使用相同操作 ID，基于重载取得的存储修订成功保存一次。失败与重试成功均未触发 Windows VST3 额外读取。重新构建了 C++ 探针，含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步验证若另一个进程在故障与重试之间保存，过时重试将被拒绝。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合から復旧したあとに新しい編集を保存"></a>
## 保存冲突恢复后做出的新编辑

从 develop 的 27acdc07 起，重载竞争中先保存的 OSTFP 后，参考宿主通过已有曲名订阅编辑并保存修订 5。Node 和 Python 以重载获得的保存修订为条件写入相同的 OSTFP，保留精确的 WAV 字节和仅音高视图。原保存和恢复后的保存都有独立回执，被拒操作没有回执。Windows VST3 Tool 在编辑后各读取一次，保存时没有额外读取。含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步使重载后的首次回执写入失败，确认在保留编辑的情况下可重试同一操作。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込後の保存競合と明示的な復旧を検証"></a>
## 验证重新打开后的保存冲突与显式恢复

从 develop 的 30047d62 起，重新打开的宿主编辑新曲名时，另一进程先保存了不同的 OSTFP。Node 和 Python 拒绝基于旧存储修订的保存和普通重载，保留编辑中的曲名、仅音高订阅，以及竞争中先保存的 OSTFP 和回执。显式放弃变更并重新加载后，显示已保存的曲名，同时清除旧撤销历史。Windows VST3 在本地编辑和显式重载时各读取一次，冲突没有触发额外读取。重建 C++ 探针后，含音频 OSTFP 和独立 Core 测试均通过。第三方 DAW 尚未验证，正式发布暂缓。下一步验证新曲名编辑能以取得的保存修订为下一次保存的条件。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストで旧購読からの編集を拒否し新しい購読で保存"></a>
## 拒绝旧订阅编辑并通过新订阅保存

从 develop 的 3069b05f 起，Node 与 Python 重新打开另一 SDK 保存的 OSTFP，并从旧订阅和新订阅分别提交项目修订 1 下的同一曲名编辑。旧订阅在调用编辑处理前即被拒绝，保存的项目和回执不变。新曲名订阅在修订 2 提交，并以读入的存储修订为条件保存。Windows 上曲名和音高 VST3 Tool 在编辑后各读取一次，拒绝与保存均未触发额外读取。重新构建的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。第三方 DAW 尚未验证，正式发布暂缓。下一步检查重开后与其他进程保存发生冲突时，编辑及读取结果能否保留，以及显式重载行为。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスで開き直したときの曲名音程の購読を検証"></a>
## 验证独立进程重开时的曲名和音高订阅

从 develop 的 a6933068 起，Node 和 Python 独立进程打开另一 SDK 的 WAL 数据库中的 OSTFP，核对完整字节、WAV 和最近两条回执。曲名与仅音高订阅以新 ID 和项目修订 1 开始。被发往旧连接的修订 6 通知及读取 ID 被拒绝。Windows VST3 在读取前后均忽略旧通知，各 Tool 仅从新读取源读取一次。重建 C++ 探针后，含音频 OSTFP 和独立 Core 检查通过。第三方 DAW 尚未验证，正式发布暂缓。下一步借助 `project-sync-reopen.mjs` 与 `project_sync_reload.py` 拒绝旧订阅的编辑，并确认重开的宿主能通过新授权保存新编辑。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再送拒否のあとに新しい曲名編集を保存"></a>
## 拒绝重试后保存新的曲名编辑

从 develop 29926050 开始，Node 和 Python 参考宿主用同一曲名授权提交不同的提案 ID 和新曲名，并保存项目修订版 6。两次保存的回执均可取回，新 OSTFP 与预期字节一致。在 Windows VST3 中，曲名和音高 Tool 各读取修订版 6 一次，仅保存不会触发额外读取。重新编译的 C++ 探针通过独立 Core 和含音频 OSTFP 测试。独立 DAW 验证与正式发布仍待完成。下一步使用 `examples/sdk/tools-editing/project-sync-saved.mjs` 的 WAL 测试，从另一进程打开已保存的 OSTFP，重新建立两项订阅，并验证发往旧连接的通知被忽略。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みの曲名編集を再送しても再適用されないことを検証"></a>
## 验证重试不会再次应用已保存的曲名编辑

从 develop 223965eb 开始，保存修订版 5 后，测试通过有效的曲名授权重试相同提案 ID 与曲名，并指定最新修订号。Node 和 Python 在调用编辑前返回 `SDK.IDEMPOTENCY_CONFLICT`，保留视图、工作修订号、已保存的 OSTFP 和第五份保存回执。Windows VST3 在拒绝后未增加读取次数。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py` 以新提案 ID 保存新曲名，确认两个 Tool 各读取下一修订版一次。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読と読み取り専用購読からの編集拒否を検証"></a>
## 验证已停用和只读订阅无法编辑

从 develop 47a83863 开始，测试通过旧音符订阅和新的仅音高只读订阅发送同一曲名编辑提案 ID 与内容。Node 和 Python 均在调用编辑前拒绝，保留视图、项目修订号、OSTFP 字节及已有回执。使用现有曲名授权时，同一提案只提交一次。Windows VST3 重放验证两次拒绝都未增加读取。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py`，持修订版 5 的有效编辑授权重试已提交的提案 ID。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="取得範囲の切り替え後も別のtoolで編集保存できることを検証"></a>
## 切换读取范围后仍可从另一 Tool 编辑和保存

从 develop 2e3b6b4f 开始，Node 和 Python 参考宿主将音符读取范围缩小到音高，再从现有曲名订阅编辑并保存修订版 5。两个 SDK 的通知和视图一致，独立连接验证了保存的 OSTFP 与第五份保存回执。在 Windows VST3 中，每个 Tool 各读取修订版 5 一次。保存时未额外读取，旧数据源也未收到新的读取请求。重新编译的 C++ 探针通过独立 Core 和含音频 OSTFP 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py` 从已停用的音符订阅和仅音高的只读订阅发送同一编辑，验证修订号、视图和回执保持原样。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="読み取りの保留中にノートの取得範囲を音程だけに切り替え"></a>
## 在音符读取等待期间切换到仅音高范围

从 develop c6452f9d 开始，Node 和 Python 参考宿主将修订版 4 的音符订阅切换为仅音高订阅并记录新视图。旧订阅的读取被拒绝，旧通知不影响新订阅。在 Windows VST3 中，音符读取等待时切换数据源，旧数据源即使追上也未收到额外读取，仅音高的数据源被读取一次。曲名 Tool 保留修订版 4 的视图和读取次数。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-reopen.mjs` 和 `project_sync_reload.py` 保存另一次曲名编辑，并在 VST3 中重放修订版 5 的两个视图。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ノート内容が同じでも古い改訂の応答をvst3で拒否"></a>
## 拒绝音符字节相同但修订号过期的 VST3 响应

从 develop 52ad3582 开始，WAL 重放在音符 Tool 等待修订版 4 时返回了与该版字节相同的修订版 3。Tool 丢弃响应，保持输出并继续等待。正确修订号到达后，无需新通知便读取一次，曲名读取次数也未增加。重新编译的 C++ 探针使用 Node 和 Python 的记录，在 Windows VST3 上通过独立 Core 和含音频 OSTFP 测试。独立 DAW 验证与正式发布仍待完成。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 中使用 `--wal-sync`，在读取等待期间缩小音符数据源范围，并隔离旧数据源的读取与通知。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でノートの取得元だけがredoに遅れる場合を検証"></a>
## 验证 VST3 音符数据源在重做后落后

从 develop 148c2968 开始，`sdk/cpp/tests/tools_project_sync_vst3.cpp` 的 WAL 重放只将音符数据源留在修订版 3。曲名 Tool 首先读取重做后的修订版 4，音符 Tool 尝试两次也未返回视图，继续等待修订版 4。音符数据源追上后，无需新通知便读取一次。重新编译的 C++ 探针用 Node 和 Python 的记录通过 Windows VST3 的含音频 OSTFP 与独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步验证即使过期响应中的音符字节相同，Tool 也继续请求修订版 4。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="vst3でundoより先にredoが届く場合を検証"></a>
## 验证 VST3 先收到重做再收到撤销

从 develop 93ca7156 开始，`sdk/cpp/tests/tools_project_sync_vst3.cpp` 的 WAL 重放改变了通知顺序。撤销通知延迟时，曲名和音符 Tool 继续显示编辑后的修订版 2。先收到重做通知时，两者各读取修订版 4 一次。迟到的撤销通知与重复的重做通知未改变视图和读取次数。重新编译的 C++ 探针使用两个 SDK 的记录，通过 Windows VST3 含音频 OSTFP 重放和独立 Core 冒烟测试。独立 DAW 验证与正式发布仍待完成。下一步让音符数据源停在修订版 3，曲名推进到 4，再验证音符追上时只读取一次。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="wal経路のundoredo通知をwindows-vst3で再生"></a>
## 在 Windows VST3 重放 WAL 撤销和重做通知

从 develop f3e77f33 开始，Node 和 Python 参考宿主记录了七个 WAL 阶段中的曲名和音符通知与视图，并分别在两个 Windows VST3 实例中重放。两个 SDK 的记录一致。每个 Tool 在连接、编辑、撤销和重做时各读取一次，仅保存不会触发读取。曲名随操作变化，所选音符保持原状。重新编译的 C++ 探针通过含音频 OSTFP 和独立 Core 测试。独立 DAW 验证与正式发布仍待完成。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 中使用 `--wal-sync`，先送达重做再送达撤销，验证迟到的撤销和重复的重做不会改变读取次数或视图。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードでredoまで保存し4件の保存記録を照合"></a>
## 保存重做并验证四份 WAL 回执

从 develop 9d841e9e 开始，Node 与 Python 用第四个操作 ID 保存重做，其 OSTFP 字节与第二次保存完全相同。曲名和音符订阅推进至修订版 4，四份回执可分别验证，使用第二次保存修订号的写入被拒绝且无回执。Windows 独立 Core 和含音频 OSTFP 测试通过。SDK 的 WAL 订阅已验证，专用 VST3 重放、独立 DAW 和正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 和 `project_sync_reload.py` 记录撤销和重做的视图与通知，再用 Windows VST3 验证每次操作读取一次，仅保存时不读取。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="過去と同じostfpを保存したundoの記録を照合"></a>
## 验证保存了相同 OSTFP 的撤销回执

从 develop aec7676f 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 加入撤销后的保存。Node 与 Python 的独立进程保存曲名编辑，经撤销恢复曲名和音符视图，再用第三个操作 ID 保存字节与初始值相同的 OSTFP。初始保存与撤销回执可用不同保存修订号和操作 ID 区分。过期写入被拒绝且无回执。Windows VST3 独立 Core 与含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步用 `project-sync-reopen.mjs` 和 `project_sync_reload.py` 保存重做，验证恢复的编辑和四份回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで連続した2回の保存記録を照合"></a>
## 验证 WAL 模式下连续两次保存的回执

从 develop ab9fa558 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 的 `verifyWalSaveSnapshot` 验证读取期间 Node 与 Python 进程各保存两次曲名编辑。原读取连接仍见原 OSTFP，看不到两份新回执。新连接能看到最新归档和两份回执，互换归档标识的查询被拒绝。Windows VST3 含音频 OSTFP 与独立 Core 测试通过。独立 DAW 与正式发布当时仍待完成。下一步保存撤销结果，验证能否用修订号和操作 ID 区分同一归档的两份回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存記録の書き込み失敗と再試行を検証"></a>
## 验证 WAL 模式的保存回执写入失败与重试

从 develop 5272bd9e 开始，WAL 测试用触发器让 Node 和 Python 的回执写入故意失败。旧连接与新连接均保留原修订号和 OSTFP 字节，没有新回执。移除触发器后重试，修订号仅前进一次，归档与回执一起提交。Windows VST3 独立 Core 和含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 和 `verifyWalSaveSnapshot` 保持原读取事务并执行两次保存，再用新连接验证两份回执及最新归档。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="walモードで保存中の読み取りを検証"></a>
## 验证 WAL 模式下保存期间的读取

从 develop e17beee4 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 加入 SQLite WAL 测试。Node 或 Python 保存后，原读取连接仍只看到初始 OSTFP，没有新回执。新连接可见保存归档和相应回执，原连接结束事务后也可见两者。Windows VST3 的含音频 OSTFP 与独立 Core 测试通过。独立 DAW 和正式发布当时仍待完成。下一步用 `verifyWalSaveSnapshot` 使回执写入失败，验证新连接只见原归档，并确认移除故障后重试只提交一次。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="未使用の保存操作idに異なるostfpが届く場合を検証"></a>
## 验证未使用操作 ID 下不同 OSTFP 的竞争保存

从 develop e3dc42ad 开始，Node 与 Python 分别准备不同的有效 OSTFP，并使用相同操作 ID 与保存修订号同时保存。只有一方提交，另一方返回 `SDK.IDEMPOTENCY_CONFLICT`。保存修订号只前进一次，回执仅与已提交字节一致。Windows VST3 的独立 Core 和含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 中加入专用 WAL 数据库，比较读取期间提交保存时的读取结果。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じ保存操作が2つのプロセスから届く場合を検証"></a>
## 验证两个进程提交同一次保存

从 develop 3a668487 开始，参考试验先准备 Node 和 Python 两个写入进程，再提交相同的操作 ID、保存修订号与 OSTFP。两边返回同一保存修订号，且只前进一次。用同一 ID 提交另一有效 OSTFP 时，两个 SDK 都返回 `SDK.IDEMPOTENCY_CONFLICT`，并保留 ZIP 和回执。Windows VST3 的含音频 OSTFP 与独立 Core 测试通过。WAL、独立 DAW 与正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 的 `verifyConcurrentSaveReplay` 测试不同 OSTFP 同时使用未用操作 ID。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存の確定待ちとロールバックを別接続から検証"></a>
## 验证保存等待提交和回滚时的读取

从 develop 91053863 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 增加了 SQLite 读取保持打开时由独立进程保存的试验。写入进程等待提交时，读取连接看到原 OSTFP，没有新回执。提交后可见新归档及同一修订号的回执。锁等待超时并回滚后，原归档和保存修订号保持原样。Windows VST3 含音频 OSTFP 和独立 Core 测试通过。WAL、独立 DAW 与正式发布当时仍待完成。下一步验证两个进程提交同一操作 ID 和字节时只推进一次修订号，并返回同一回执。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="同じostfpを別の保存操作が確定した場合を検証"></a>
## 区分另一操作保存了相同 OSTFP 字节

从 develop 176dd212 开始，含音频 OSTFP 的试验比较写入前中断的保存与另一进程保存相同字节的操作。只有后者有回执。使用旧保存修订号重试中断操作时发生冲突，成功方的修订号和 ZIP 保持不变。JavaScript 和 Python 联合测试通过 Windows VST3 的独立 Core 与含音频 OSTFP 验证。独立 DAW 和正式发布当时仍待完成。下一步用 `examples/sdk/tools-editing/project-sync-saved.mjs` 与 `project_sync_reload.py` 比较提交前、提交后和回滚后的读取视图。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="書き込み前と確定後の中断を保存記録で区別"></a>
## 用保存回执区分写入前与提交后中断

从 develop 30768536 开始，试验在子进程写入 SQLite 前结束它。两个 SDK 使用操作 ID 与预期归档标识查询时都没有回执。保存修订号、OSTFP 字节及订阅通知保持不变。显式重试只提交一次，即使响应丢失，仍可用回执确认成功。Windows VST3 的独立 Core 及使用 Python 的含音频 OSTFP 试验通过。独立 DAW 与正式发布当时仍待完成。下一步验证如何区分中断操作和随后保存相同字节的另一操作。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存応答を失ったときの復旧を検証"></a>
## 验证另一进程保存响应丢失后的恢复

从 develop c924928f 开始，试验让重新打开力度编辑的独立宿主执行条件保存，但收不到响应。只读准备阶段记录了拟保存 OSTFP 的标识。JavaScript 和 Python 写入进程提交归档与回执后退出，没有返回响应。原宿主用保存的归档标识查询回执确认成功，无需重发。它采用已保存版本，并随后保存新曲名，保持力度 90 和 WAV 不变。Windows VST3 和 Python 的含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证写入前退出且不存在回执的情况。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="別プロセスの保存記録を後続の保存から独立して確認"></a>
## 验证后续保存之后仍可独立查询另一进程的回执

从 develop 34d49807 开始，重开项目的宿主在条件保存曲名时，将对应操作 ID 的回执保存在 SQLite 中。即使原宿主随后保存另一曲名，独立进程仍可使用先前修订号和 OSTFP 标识核对第一次保存结果。将旧操作 ID 与最新 OSTFP 组合的查询被拒绝，最新文件保持不变。JavaScript 与 Python 验证一致，Windows VST3 独立 Core 和含音频 OSTFP 试验通过。独立 DAW 与正式发布当时仍待完成。下一步从回执恢复丢失的保存响应，无需重新发送。 [规范示意图](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合と復旧をwindows-vst3で再生"></a>
## 在 Windows VST3 重放保存冲突与恢复

从 develop b8c06c91 开始，两个 SDK 的记录新增了跨进程保存冲突与恢复的九个阶段。Windows VST3 在外部保存、拒绝过期保存、拒绝重载和成功保存时没有额外读取。执行本地撤销、显式重载和随后曲名编辑时，每个 Tool 各读取一次。44 个阶段一致，探针重编译和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步记录另一进程的保存，并验证后续保存后仍可核对这次结果。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存競合後元のホストで新しい保存版を採用"></a>
## 发生保存冲突后由原宿主采用获胜版本

从 develop c4543fa7 开始，原宿主显式丢弃修订版 24 中无法保存的撤销结果，并将另一进程的保存版本采用为修订版 25。两个 SDK 都拒绝普通重载和使用旧修订号的丢弃确认。曲名和音符订阅保持有效，旧撤销和重做历史被清除。原宿主使用取得的 SQLite 保存修订号，将下一次曲名修改保存为修订版 26。独立进程核实曲名、力度 90 和原 WAV，两个 SDK 的所有成员一致。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在 VST3 重放冲突和恢复并核对读取次数。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストから条件付きで曲名を保存"></a>
## 从重新打开的宿主条件保存曲名

从 develop 5ac571d5 开始，另一进程重开已保存的力度编辑，并基于原 SQLite 保存修订号条件保存曲名修订版 2。原宿主保留修订版 24 的本地撤销结果，过期覆盖被拒绝。独立读取进程验证了新曲名、力度 90 和 WAV 标识。JavaScript 与 Python 联合的含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步让原宿主在冲突后显式丢弃本地工作，从获胜版本恢复编辑和保存。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="開き直したホストの最初の編集をwindows-vst3で取得"></a>
## 在 Windows VST3 读取重开宿主的首次编辑

从 develop 23eac50c 开始，重开的 JavaScript 和 Python 宿主在本地编辑曲名并发布修订版 2。Windows VST3 的曲名和选定音符 Tool 从新连接各读取一次修订版 2，拒绝旧修订版 21 的通知。新曲名已显示，力度 90 与 WAV 保持原样，SQLite 中已保存 OSTFP 的字节不变。探针重编译、独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步从重开的宿主条件保存，并核对与原宿主的保存冲突。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="独立ホストへの再接続をwindows-vst3で照合"></a>
## 在 Windows VST3 验证独立宿主重连

从 develop 61c8e320 开始，Windows VST3 分别重放独立 JavaScript 和 Python 宿主重开 OSTFP 后的曲名与音符视图。无论在新读取前后传入旧修订版 21 通知，都被拒绝。每个 Tool 各读取修订版 1 一次，音符保持保存时的力度 90，旧数据源没有额外读取。探针重编译及含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在 VST3 读取重开宿主的首次编辑。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="保存済みのベロシティ編集を別のsdkで開き直す"></a>
## 用另一个 SDK 重开保存的力度编辑

从 develop 80e8425f 开始，独立 Python 进程打开 JavaScript 保存的 OSTFP，反向也进行同样验证。两种方向的曲名、选定音符力度 90、ZIP 与 WAV 标识及 SQLite 保存修订号一致。每个新宿主发布项目修订版 1 的订阅，拒绝旧宿主的读取请求与修订版 21 通知。重开未写入存储。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步将独立宿主视图送入 Windows VST3，确认旧通知不会触发读取。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="ベロシティ編集済みのostfpを独立ホストで開き直す"></a>
## 在独立宿主中重开已保存的力度编辑

从 develop 49b116c2 开始，独立 Node.js 进程在原宿主仍保持工作会话时打开同一 SQLite 存储。新宿主从修订版 1 订阅曲名和选定音符，并拒绝旧修订版 21 的通知与读取。力度 90、OSTFP 和 WAV 标识以及保存修订号一致。新宿主未继承撤销和重做历史，读取也没有更新存储。Windows VST3 的含音频 OSTFP 测试通过。独立 DAW 和正式发布当时仍待完成。下一步用不同 SDK 保存和重开。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="履歴の切り替えを選択ノートのvst3ビューで照合"></a>
## 在 VST3 选定音符视图验证历史切换

从 develop d1c5387e 开始，试验记录曲名和选定音符视图的九个阶段，并在 Windows VST3 中分别重放 JavaScript 与 Python 记录。编辑失败、旧重做被拒绝与保存都未额外读取。每次提交修订时，两个 Tool 各读取一次。选定音符在修订版 21 的力度从 100 变为 90，修订版 22 撤销后恢复到 100。宿主的 35 个阶段、探针重编译、Windows VST3 独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步从另一进程打开已保存的力度编辑，验证音频字节及新订阅。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後の新しい編集でredo履歴が切り替わる条件を検証"></a>
## 验证撤销后新编辑何时替换重做分支

从 develop 5f65c3db 开始，在撤销移除音阶后的修订版 18 尝试新的 VST3 力度编辑。视图准备失败后，两个 SDK 仍可重做原音阶。回到同一 OSTFP 并重新获取提案后，提交的力度从 100 变为 90，旧音阶无法再重做。两个 SDK 的保存归档一致，包括 WAV；撤销新编辑可恢复原 ZIP。Windows VST3 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在 Windows VST3 重放选定音符和曲名视图，确认失败或拒绝不会触发额外读取。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoredoの失敗と再試行をwindows-vst3で再生"></a>
## 在 Windows VST3 重放撤销与重做的失败和重试

从 develop a3fcdc70 开始，两个 SDK 的通知与视图记录扩展到 26 个阶段。撤销、重做失败或保存时，Windows VST3 没有额外读取。重试提交为修订版 16、17 和随后撤销的修订版 18 时，每个 Tool 各读取一次自己的范围。修订号、有无通知和 JSON 值一致。探针重编译、独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步撤销后尝试新编辑，确认是否根据提交结果保留重做历史。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoとredoの表示生成が失敗しても再試行できることを確認"></a>
## 视图生成失败后重试撤销与重做

从 develop 872b0912 开始，含音频 OSTFP 试验让撤销与重做中的段落视图生成失败。两个 SDK 拒绝提交并保留曲名、和声及段落视图、工作 OSTFP、已保存 ZIP 和保存修订号，不发送通知。恢复视图后重试，撤销提交为修订版 16、重做为 17，并完整恢复各次保存字节。重做后的再次撤销也成功。Windows VST3 与 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步比对失败及重试时 VST3 的读取次数。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="編集候補を確定するまで既存の表示と保存済みの状態を保つ"></a>
## 编辑候选待提交时保持已确认的视图与保存状态

从 develop 95ee7cbd 开始，在重试的 VST3 提案已经生成候选但尚未提交时，向同一宿主发送另一请求。JavaScript 使用异步处理器，Python 在同步处理器中重入。两边均向现有订阅返回修订版 14，拒绝另一编辑、保存、订阅切换或撤销。已保存 ZIP 和通知保持原样，原始编辑仅提交一次并保存为修订版 15。Windows VST3 独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证视图生成失败后的撤销与重做能否重试。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="表示生成失敗からの再試行をwindows-vst3で再生"></a>
## 在 Windows VST3 重放视图失败后的重试

从 develop 9fc36565 开始，两个 SDK 记录新增视图生成失败、重试并保存、撤销并保存。两个 Windows VST3 实例在失败和保存时没有额外读取，在重试修订版 15 与撤销修订版 16 时各读取一次。曲名、和声与段落记录一致，Windows 探针重编译和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步在发布前暂留候选，验证宿主仅返回已发布的视图。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読ビューの生成に失敗した編集を安全に再試行"></a>
## 订阅视图生成失败后安全重试编辑

从 develop bd105766 开始，首次应用修订版 14 的新 VST3 提案时无法生成段落视图。两个 SDK 均拒绝提交，保留三种视图、工作 OSTFP 和已保存 OSTFP，且不发通知。修复视图后用同一 ID 与修订号重试，修订版 15 仅提交一次并保存，后续重试被拒绝。保存撤销后完整恢复外部 ZIP。Windows VST3 的独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步核对失败、重试和撤销期间的 VST3 读取次数。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案は失効したまま"></a>
## 撤销恢复相同文件后旧提案仍失效

从 develop ae7dd9d7 开始，修订版 12 获取但未应用的 VST3 提案在撤销恢复同一 ZIP 至修订版 14 后被尝试批准。两个 SDK 均在调用编辑前拒绝旧提案，保留订阅、存储与通知。通过同一订阅在修订版 14 重新取得的提案字节相同，并可保存为修订版 15。包括 WAV 在内的全部归档成员一致，保存撤销后精确恢复外部 OSTFP。Windows VST3 与 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证新提案视图生成失败后的重试。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="両sdkの同期クライアントでundo後の応答を検証"></a>
## 在两个 SDK 同步客户端验证撤销响应

从 develop 8ac2c393 开始，JavaScript 和 Python 的 ProjectSyncClient 分别订阅曲名、和声与段落，并用撤销修订版 14 更新正在等待的修订版 13。两个客户端均拒绝旧内容、含相同恢复字节的旧响应和来自其他订阅的修订版 14 响应。等待期间不返回可显示的已读取视图，收到正确订阅的修订版 14 后完成读取。Windows VST3 独立 Core 与含音频 OSTFP 的 Python 联合测试通过。独立 DAW 和正式发布当时仍待完成。下一步验证恢复相同内容后也不能恢复旧修订版的待处理提案。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undo後に届く旧改訂の読み取り応答を拒否"></a>
## 拒绝撤销后的旧修订读取响应

从 develop 9da4bc18 开始，等待撤销修订版 14 的 Windows VST3 Tool 先收到实际修订版 13 的视图，再收到标为修订版 13 的恢复内容。两次均拒绝。曲名、和声或段落 Tool 持续请求修订版 14，仅在正确响应到达时更新。Windows 探针重编译和 JavaScript、Python 联合的含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步直接在两个 ProjectSyncClient 中验证同样的情况。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoの通知が編集より先に届いたときの取得を確認"></a>
## 验证撤销通知先于编辑时的读取

从 develop 6f0fb532 开始，延迟编辑修订版 13 的通知，先发送撤销修订版 14。即使恢复内容与修订版 12 相同，各 VST3 Tool 也只读取修订版 14 一次。读取前后发送修订版 13 通知均无额外读取。两个 SDK 的记录验证曲名与和声订阅持续有效及和声改为段落订阅两种路径。Windows 探针重编译、独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步验证旧视图响应也被拒绝。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読切り替え失敗後の編集とundoをvst3で再生"></a>
## 在 VST3 重放订阅切换失败后的编辑与撤销

从 develop 083354d9 开始，JavaScript 与 Python 的通知记录扩展到 15 个阶段。拒绝未定义范围或保存时，Windows VST3 没有额外读取。原订阅收到编辑修订版 13 和撤销修订版 14 后，各 Tool 在每个修订版读取一次。覆盖了曲名、和声以及切换到段落后的路径。Windows 探针重编译和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步倒序发送编辑与撤销通知，确认新修订版只读取一次。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="購読の切り替え失敗時に既存の編集権限を維持"></a>
## 订阅切换失败时保留原编辑权限

从 develop 89b78eba 开始，撤销恢复外部 OSTFP 至修订版 12 后，试验切换到未定义视图。两个 SDK 均拒绝切换，继续通过原订阅读取。待处理 VST3 提案只调用原编辑器一次并保存修订版 13。重试被拒绝，撤销保存后精确恢复外部 ZIP。两个 SDK 保存归档的成员一致。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步用 Windows VST3 的读取次数核对编辑及撤销通知。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="旧購読のvst3編集提案を適用前に拒否する"></a>
## 预先拒绝旧订阅提交的 VST3 编辑提案

从 develop b245fd6b 开始，恢复含音频 OSTFP 后，从可编辑的和声订阅取得音阶提案，再在同一修订版 10 切换到只读段落订阅。两个 SDK 都拒绝从旧订阅或新只读订阅应用，未调用编辑、保存或通知。从另一可编辑订阅重新获取的同内容提案可以保存。Windows VST3 的 JavaScript、Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步验证切换被拒时原编辑权限和提案仍有效。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="sdkが発行したセクション購読をvst3で再生"></a>
## 在 VST3 重放 SDK 发出的段落订阅

从 develop f54b89b6 开始，JavaScript 和 Python 宿主在修订版 11 将和声订阅切换为段落订阅。宿主拒绝旧订阅读取和通知查询，客户端也拒绝待处理旧响应与通知。两种 SDK 发出的段落视图分别在 Windows VST3 重放，修订版 11 及撤销后的 12 各读取一次。曲名订阅继续有效。Windows VST3 独立 Core 和含音频 OSTFP 的 Python 联合测试通过。独立 DAW 与正式发布当时仍待完成。下一步验证旧订阅的待处理编辑也被拒绝。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="和声の取得待ちで購読を解除する"></a>
## 等待和声读取时解除订阅

从 develop 33a4606b 开始，Windows VST3 试验在和声等待修订版 11 时解除连接。解除的数据源追上后仍拒绝读取。在解除期间及同一修订版 11 重连曲名后，旧通知均被拒绝，原曲名 Tool 的读取次数不变。撤销时两个活动曲名订阅都收到新修订版。Windows 探针重编译和 JavaScript、Python 联合的含音频 OSTFP 测试通过。独立 DAW 与正式发布当时仍待完成。下一步使用 SDK 宿主实际发出的段落视图验证同样的重连。 [示意图与参考试验](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)
