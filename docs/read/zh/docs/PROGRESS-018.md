<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-018.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-018.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-018.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-018.md)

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

[全部记录](PROGRESS.md) · 1701–1800

<a id="68の八分音符にキックとスネアを置く"></a>
## 将底鼓与军鼓放在 6/8 的八分音符位置

从 develop 1c2fde2a 起，两套 SDK 的 Rhythm 均可生成 6/8 的八个鼓点。Windows 上 JavaScript 与 Python 各通过 27 项生成测试。480 PPQ 示例读回 Source Tick 1440 的底鼓、2160 的军鼓及六个八分音符位置上的踩镲。外部 Provider 收到 6/8，越界的位置 6 被拒绝。两个 SDK 的 1388 字节 Core 一致，Validator 无诊断。正式发布暂缓。 [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

下一步让 6/8 Melody 生成两个附点四分音符，核对每拍 Tick 和 Provider 上下文。

<a id="34と68の拍を同じ進行で聞き比べる"></a>
## 在同一和弦进行上试听对比 3/4 与 6/8

从 develop 1d53efb5 起，示例为同一 C、F、G、C 添加 3/4 或 6/8 节拍提示。Windows 五项试听测试通过。120 BPM、48 kHz 时每小节均为 72000 帧。3/4 在小节内 0、24000、48000 发声，6/8 在 0、36000 发声。每种六秒立体声 WAV 在 257 和 4096 帧分块下逐字节一致。正式发布暂缓。 [试听步骤与节拍对比](../../../MUSIC_GENERATION_ENGINE.zh.md)

下一步在 Rhythm Generator 的 6/8 八分音符位置 0、3 放置底鼓和军鼓，核对两套 SDK 的 Provider 上下文与保存的音符。

<a id="固定68に1小節ずつコードを生成する"></a>
## 按固定 6/8 每小节生成一个和弦

从 develop ddfcee59 起，两套 SDK 均可为固定 6/8 的四小节生成和弦。Windows 两种语言各通过 26 项生成测试。481 PPQ 时 Provider 收到每小节 1443 Tick，保存后保持 6/8。960 PPQ 示例中 C、F、G、C 分别从 0、2880、5760、8640 开始。两套 SDK 的 807 字节一致，Validator 无诊断。正式发布暂缓。 [6/8 Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

下一步通过独立 DSP 对比试听同一四分音符速度下 6/8 和 3/4 的不同拍组。

<a id="8音に対する128件のpitch-bendを測定する"></a>
## 测量八个音符的 128 个 Pitch Bend 事件

从 develop 49d14ee4 起，CLAP 参考宿主支持密集弯音测量。Windows x64 Release 构建通过八项 CLAP 测试。48 kHz 的 256 帧内向八音发送共 128 个弯音，独立 DSP 与 CLAP 的立体声 Float32 相同。两万次测量中，独立 DSP 的中位数和 P99 为 26.2、130.7 µs，CLAP 为 43.9、308.1 µs。超过约 5333 µs 周期的分别为九次与十一次。正式发布暂缓。 [测量步骤和值](../sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

下一步给离线 Harmony 增加固定 6/8，保留拍号并检查四个小节的位置和长度。

<a id="独立clap音源でmidi-pitch-bendを再生する"></a>
## 在独立 CLAP 音源播放 MIDI Pitch Bend

从 develop 50e4d314 起，单音与复音 CLAP 音源支持各声道独立 Pitch Bend。Windows 通过四项参考宿主测试与四项 clap-validator 0.4.1 测试。第一声道变至约 493.88、440、392.00 Hz，第二声道保持 440 Hz，音频与独立 DSP 一致。首次合规检查触及复音事件展开容量上限。预分配展开空间后，所有检查与三次复音复测均通过。真实 DAW 和密集弯音时的处理耗时未验证。正式发布暂缓。 [独立 CLAP 文档](../sdk/portable-dsp/README.md#clap-sine-pitch-bend)

下一步用 CLAP 测试宿主测量密集弯音的耗时并检查输出一致性。

<a id="coreの小数bpmからサンプル位置を正確に求める"></a>
## 根据 Core 的小数 BPM 精确求采样位置

从 develop 8ceb273d 起，两套 SDK 均可把 Core Source Tick 转为分数帧位置及整数采样位置。复用 Audio Model 积分，以 JSON 保存的 BPM 计算。Windows 通过 121 项 JavaScript、108 项 Python 和五项试听测试。120.5 BPM 示例在两种语言中都得到帧 11950、23900、35851、51851、67851。语言与块大小不同的 WAV 一致，Core Validator 无诊断。正式发布暂缓。 [采样位置 API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

下一步把独立 Portable DSP 变频连到可选 CLAP 适配器，在参考宿主核对 MIDI Pitch Bend 接收和音频输出。

<a id="両sdkで同じpitch-bend試聴用データを作る"></a>
## 在两套 SDK 中生成同样的 Pitch Bend 试听数据

从 develop 60124564 起，JavaScript 示例读取同一 Core 并生成独立 DSP JSON。Windows 五项通过。120 变 90 BPM、160 BPM 下 18112.5 帧舍入为 18112 的示例，事件值均与 Python 一致。JavaScript 以 1024 帧、Python 以 257 与 4096 帧处理时 WAV 字节一样。JavaScript 示例支持整数 BPM。正式发布暂缓。 [两种语言的试听示例](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

下一步复用音频相位计算中对原 BPM 标记的积分，让两套 SDK 在小数 BPM 下也能精确计算采样位置。

<a id="coreのpitch-bendを独立dspで試聴する"></a>
## 用独立 DSP 试听 Core Pitch Bend

从 develop d476bf2c 起，新增示例读取一个音符及其 Pitch Bend，按接收端上下两半音范围生成独立 DSP JSON。Windows 三项测试通过，Core Validator 无诊断。频率在第 24000、36000、52000 帧变化。48 kHz 下实测约 440.024、493.870、392.012、440 Hz，257 和 4096 帧分块的 WAV 字节一致。正式发布暂缓。 [从 Core 到 WAV 的步骤](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

下一步用 JavaScript SDK 读取同一 Core，核对事件程序和 WAV 与 Python 一致。

<a id="ローカルmcpからノートの周波数を変える"></a>
## 通过本地 MCP 改变音符频率

从 develop d42d3a94 起，本地 MCP 的单音、延迟发送与复音池公布 `note-frequency`。Windows 使用新旧 DLL，测试通过至独立 WAV 检测。在三个音源工具中，第 3 帧变频使第 4 帧 PCM16 为 −11585。旧 DLL 不列出事件，以 `invalid_request` 拒绝且不生成 WAV。正式发布暂缓。 [本地 MCP 文档](../sdk/portable-dsp/README.md)

下一步读取 OSTF Pitch Bend，并验证把歌曲 Tick 转为独立 DSP 帧的试听示例。

<a id="wavのjsonプログラムで発音中の周波数を指定する"></a>
## 在 WAV JSON 程序中指定发声音符频率

从 develop ac3e2ae9 起，三个 WAV 程序描述均加入 `note-frequency`。Windows 用新旧库完成的 14 项测试通过。一帧和八帧分块输出一致，第 2 帧左右 PCM16 均为 17378。旧 DLL 不公布此操作，收到请求也拒绝且不生成 WAV。正式发布暂缓。 [独立 WAV 程序指南](../sdk/portable-dsp/README.md)

下一步在本地 MCP 复用能力检查，核验工具输出与旧 DLL 拒绝。

<a id="独立pythonから発音中のノートを調律する"></a>
## 从独立 Python 为发声音符重新调音

从 develop 7300ffa4 起，Python 单音与复音音源支持 `note-frequency`。Windows 通过十项单音、六项声部池及 12 项既有 WAV 测试。在频率变化位置分块仍得到相同 Float32。旧 DLL 保持音频缓冲区和发声状态不变并拒绝处理。正式发布暂缓。 [独立 Python 指南](../sdk/portable-dsp/README.md)

下一步将该事件加入 WAV JSON 和能力列表，用新旧库验证。

<a id="cから発音中のノートを調律する"></a>
## 从 C 为发声音符重新调音

从 develop e1aa94e7 起，现有 C 事件增加 `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY`。Windows 通过 14 项运行时测试及一个已安装 C 示例，核对单音和复音池改变频率后的采样。新旧 DLL 的 40 个公开函数一致。旧 DLL 拒绝类别 4，保留缓冲区及发声状态。正式发布暂缓。 [C 事件声明](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

下一步从独立 Python 改变频率，验证分块执行和旧 DLL 拒绝时的行为。

<a id="独立c音源で発音中のノートの周波数を変える"></a>
## 在独立 C++ 音源中改变发声音符的频率

从 develop b5167bf6 起，发声音符支持 `note_frequency`。Windows 通过 14 项运行时测试与四个安装后的 C++ 音源示例。在 48 kHz 下，从第 1 帧把 12000 Hz 切换为 6000 Hz，保留相位和起音。第 1、2、5 帧左右均为 0.500、0.530、−0.500。分块不影响结果，复音测试仅指定声部改变。正式发布暂缓。 [独立 C++ 变频示例](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

下一步将该操作加入既有 C ABI，核对旧 DLL 兼容性与独立 C 输出。

<a id="別プロセスのproviderで和声的短音階を生成する"></a>
## 用独立进程 Provider 生成和声小调

从 develop de211496 起，两种语言的本地 Provider 示例均支持 `--harmonic-minor`。Windows 五项进程间测试通过。传入 3/4 和种子 9 时，从引擎版本 3 包含第七级的响应保存 Am、Bdim、G♯dim、E，Core 的 SHA-256 一致。既有默认输出、关联 ID、大小上限和超时测试也通过。正式发布暂缓。 [本地 Provider 说明](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步回到独立 DSP，验证在指定采样位置改变发声音符频率。

<a id="4小節の編曲でgとgを聞き比べる"></a>
## 在四小节编曲中试听对比 G 与 G♯

从 develop c19dc140 起，两种作曲示例均支持和声小调。Windows 六项跨语言测试通过。每个调式下两个 SDK 的 Core 字节相同，Validator 无诊断。第三小节 Em 变为 E，主旋律第二音从 MIDI 67 变为 68；贝斯和鼓不变。独立 DSP 以 257 和 4096 帧分块生成相同的 48 kHz WAV。两种调式输出差异仅在 180002–205712 帧。正式发布暂缓。 [四小节创作示例](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步向独立进程的本地 Harmony Provider 传入此调式，并在两种宿主核对第七级响应。

<a id="和声的短音階のコードを生成する"></a>
## 生成和声小调的和弦

从 develop 1e76a11d 起，两套 SDK 的 Harmony 请求都支持 `harmonic-minor`。Windows 通过 TypeScript 构建、120 项 JavaScript 和 107 项 Python 测试。A 调示例重新打开后为 Am、F、Bdim、E。外部 Provider 的级数经过同样检查，核对了 Caug 与 G♯dim 的音程。既有小调 Key 和显式 Scale 保留，冲突音阶被拒绝。两套 SDK 写出的 1000 字节 Core 完全一致，Validator 无诊断。正式发布暂缓。 [Harmony 操作契约](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

下一步在四小节创作示例中选择该调式，对比随和弦写出的音符及鼓点位置。

<a id="ローカルmcpから発音中のノートのゲインを変える"></a>
## 通过本地 MCP 改变发声音符的增益

从 develop 6035bfe2 起，单音、延迟发送、声部池工具在兼容 DLL 上公布 `note-gain`。Windows 用新旧 DLL 完成了本地 MCP 与独立进程 WAV 检测。新 DLL 三个工具第 3 帧均为 −8192，第 5 帧为 8192。旧 DLL 支持 `note-choke`，以 `invalid_request` 拒绝增益操作且不生成 WAV。正式发布暂缓。 [本地 MCP 说明](../sdk/portable-dsp/README.md)

下一步在 Music Generation Harmony 增加和声小调，并验证与已有调性和音阶的一致性。

<a id="ゲインの変更をwavのjsonプログラムで指定する"></a>
## 在 WAV JSON 程序中指定增益变化

从 develop bdd982ac 起，WAV 渲染器的三种描述模式加入 `note-gain`。Windows 用三种库版本通过 12 项测试。兼容库 PCM16 的第 1 帧为 8192，第 5 帧在释放期间为 4096。一帧和八帧分块的 WAV 字节一致。旧库和无效事件不发布 WAV。正式发布暂缓。 [WAV 程序说明](../sdk/portable-dsp/README.md)

下一步在本地 MCP 采用相同能力探测，对比新旧库的工具列表和执行输出。

<a id="独立pythonから発音中のノートのゲインを変える"></a>
## 从独立 Python 改变发声音符的增益

从 develop 1d9e5949 起，单音及声部池支持 `SineEvent(..., "note-gain", ..., linear_gain=.25)`。Windows 通过八项单音、五项声部池及九项既有 WAV 测试。本轮省略一项可选旧库 WAV 比较。在变化帧分块仍得到相同 Float32 输出。早于事件的 DLL 拒绝后保留音频和发声状态。正式发布暂缓。 [独立 Python 指南](../sdk/portable-dsp/README.md)

下一步先验证库支持增益事件，再将其公开到 WAV JSON 输入。

<a id="cから発音中のノートのゲインを変える"></a>
## 从 C 改变发声音符的增益

从 develop 16c37610 起，既有 C 事件的 `kind` 增加 `PORTABLE_DSP_C_SINE_NOTE_GAIN`。Windows 通过 14 项运行时测试和一个使用已安装库的独立 C 项目。新旧 DLL 的 40 个导出函数一致。旧 ABI 1 DLL 拒绝新事件并保留缓冲区和音源状态。正式发布暂缓。 [C 事件声明](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

下一步在独立 Python 单音与声部池使用相同操作，核对不同分块及旧 DLL。

<a id="発音中のノートのゲインをサンプル位置で変える"></a>
## 在指定采样位置改变发声音符增益

从 develop 3950f536 起，独立 C++ 的 Sine Voice 和 Voice Pool 支持 `note_gain`。指定音符可在发声期间改变振幅，同时保留其他声部和振荡器相位。Windows 通过 14 项运行时测试和三个已安装 C++ 示例。第 1、3、5 帧实测为 0.250、−0.250、0.125。既有四小节试听 WAV 也逐字节一致。正式发布暂缓。 [独立 C++ 实测示例](../sdk/portable-dsp/README.md#standalone-sine-note-gain)

下一步通过 C ABI 发送同一事件，核对已安装 C 示例和 DLL 导出符号。

<a id="主音とモードを指定して4小節を作る"></a>
## 指定主音和调式生成四小节

从 develop 4accfa17 起，作曲示例支持 `--key` 和 `--mode`。Windows 源码及隔离 npm、wheel 环境各通过五项。D♭ 大调得到 D♭、B♭m、G♭、D♭，E 自然小调得到 Em、C、Am、Em，并用 MIDI 音高核对根音变化。两套 SDK 对每种调性的 Core 输出都逐字节相同，Validator 无诊断。与已有调性冲突时不输出并保留输入。正式发布暂缓。 [指定调性的创作示例](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步在独立 C++ 运行时仅对指定的发声音符调整增益，并核对其他声部和振荡器相位。

<a id="生成した2つのスコアを図で比較する"></a>
## 用图比较两个生成的乐谱

从 develop e942586b 起，示例读取保存的 Core，绘制和弦和三个轨道的事件。Windows 两次生成的 SVG 字节一致。核对两份乐谱共八个和弦名、40 个旋律和贝斯音名及 72 个鼓点，确认第二和第三小节的和弦不同。实际渲染核查后纳入四语文档。正式发布暂缓。 [对比图与重新生成步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步让四小节作曲示例可选择主音和调式，验证降号调与自然小调。

<a id="既定とシード付きの4小節を試聴する"></a>
## 试听默认和带种子的四小节

从 develop 206ed578 起，试听示例支持 `--bars 4`。Windows 四项试听测试通过。默认和带种子的版本均将三个声部共 112 个事件渲染为 48 kHz 的 308571 个立体声帧。每种版本用 257 与 4096 帧分块时 WAV 逐字节一致。各小节 PCM16 最后一帧静音。正式发布暂缓。 [将四小节渲染为 WAV](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

下一步从两份实际生成的 Core 读取和弦、旋律、贝斯与鼓的位置，绘图对比变化的小节。

<a id="コード進行から4小節をオフラインで編曲する"></a>
## 从和弦进行离线编排四小节

从 develop 7204ddfd 起，示例保存 Harmony 生成的和弦，并把其位置和根音交给 Melody、Bass 和 Rhythm。Windows 在源码及隔离 npm、wheel 安装中均通过四项相关测试。默认得到 C、F、G、C，`--seed 4 --ending plagal` 得到 C、Dm、F、C。每种设置的 Core 在两个 SDK 中逐字节相同，Validator 无诊断。最后鼓片段无效时不写中间输出并保留输入。正式发布暂缓。 [四小节创作示例与流程图](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-four-bars-offline)

下一步让相同的四小节可通过独立 Portable DSP 试听。

<a id="独立dspで設計した係数をostfでも使う"></a>
## 在 OSTF 中复用独立 DSP 设计的系数

从 develop 6e83bd5d 起，示例将独立库设计的 20 Hz 一阶高通放进既有 `biquad` 节点。Windows 上处理 48 kHz 立体声 4800 帧，两套 SDK 的 Float64 输出逐字节一致。舍入为 Float32 后，与独立 C ABI Biquad 的输出也逐字节一致。两次运行的 OSTFP 及处理前后 PCM 相同，Validator 无诊断。正式发布暂缓。 [联动示例和处理图](../sdk/portable-dsp/README.md#high-pass-biquad-project)

下一步先生成四小节 Harmony，再由其和弦一起创建 Melody、Bass 和 Rhythm。

<a id="制作セッション付きostfpに34のphraseを保存する"></a>
## 将 3/4 Phrase 保存到带制作会话的 OSTFP

从 develop 0567f4b9 起，新增带路由的 3/4 输入示例。Windows 的 JavaScript 和 Python 各通过 24 项生成测试。重新打开后，从 Source Tick 1440 开始读到三个旋律音、两个贝斯音和九个鼓点。核对了三条轨的主输出路由、附件 `settings.txt` 及 ZIP 内路径。两套 SDK 保存的 6219 字节 OSTFP 相同，Validator 检查输入及输出均无诊断。正式发布暂缓。 [3/4 OSTFP 示例](../../../../examples/sdk/phrase-routing-waltz.ostfp)

下一步将独立库得到的一阶高通系数交给既有 Portable DSP Biquad 节点，并核对原生实现和两套 SDK 的结果。

<a id="ドラムの確認音を加えて3パートを試聴する"></a>
## 加入鼓声提示试听三个声部

从 develop 9ced72a1 起，`--drum-cues` 可按 Sound Slot ID 添加用于核对的提示音。Windows 三项试听测试通过，核对了两个 3/4 小节中 18 个鼓点的采样位置。含六个旋律音、四个贝斯音和 18 个鼓点的 48 kHz 立体声 WAV 在 257 与 4096 帧分块时逐字节一致。未分配的 Sound Slot 在写出前被拒绝。前阶段隔离 npm 和 wheel 的本地验证也通过。正式发布暂缓。 [鼓声试听示例](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-three-parts-with-drums)

下一步把 3/4 Phrase 应用于带制作会话的 OSTFP，核对保存的混音路由和素材。

<a id="固定34の2小節を生成して試聴する"></a>
## 生成并试听两个固定 3/4 小节

从 develop c02091d1 起，新增显示小节编号为 1 的 3/4 乐谱。Windows 的生成和试听测试涵盖既有 4/4 和新 3/4。3/4 下两个 SDK 保存的 Core 一致，Validator 无诊断。两段有音高的声部在 48 kHz 下渲染，第二小节从第 77143 帧开始，总长 154286 帧。以 257 或 4096 帧分块生成的立体声 PCM16 WAV 逐字节一致。正式发布暂缓。 [3/4 输入乐谱](../../../../examples/sdk/phrase-two-bars-waltz.ostf)

排除工作树中的 SDK 后，用分别安装的 npm 包和 Python wheel 运行同样的两小节生成测试，两项均通过。

下一步为生成的三个鼓槽显式分配演示音色，以便同时试听三个声部。

<a id="固定34のドラムを生成し3パートを一度に保存する"></a>
## 生成固定 3/4 的鼓并同时保存三个声部

从 develop 2c89650a 起，Rhythm 支持固定 3/4 的六个八分音符位置，Phrase 可组合 Melody、Bass 和 Rhythm。Windows 通过 118 项 JavaScript 和 105 项 Python 测试。重读 480 PPQ 示例，从 Source Tick 1440 开始有三个旋律音、两个贝斯音和九个鼓点。越界的八分音符位置 6 被拒绝。两个 SDK 的 2134 字节 Core 和 2759 字节仅含乐谱的 OSTFP 分别一致，两个 Validator 均无诊断。带路由的 3/4 项目未在此次核对。正式发布暂缓。 [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Phrase API](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

下一步连续生成两个固定 3/4 小节，并接入 Portable DSP 试听。

<a id="固定34のbassに2つのノートを置く"></a>
## 在固定 3/4 的 Bass 放置两个音符

从 develop e933b2e8 起，480 PPQ 示例将根音放在 1440 至 2400、五度放在 2400 至 2880。Windows 通过 TypeScript 构建、117 项 JavaScript 和 104 项 Python 测试。确认外部 Provider 为两个位置分配音高，三位置响应被拒绝。两种语言的 970 字节 Core 一致，Validator 无诊断。正式发布暂缓。 [Bass API 与示例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

下一步让 Rhythm 可在同一固定 3/4 下使用既有鼓组生成。

<a id="固定34のメロディーを既存クリップに生成する"></a>
## 在现有片段中生成固定 3/4 的旋律

从 develop 464734a5 起，Melody 可在固定 3/4 中每拍提出一个音符。Windows 通过 116 项 JavaScript 和 103 项 Python 测试。960 PPQ 示例把 C、E、G 放到 Source Tick 2880、3840、4800，对应片段内起点 480、1440、2400。Provider 的三个音高选择被接受，四个被拒绝。两种语言的 1039 字节 Core 一致，Validator 无诊断。正式发布暂缓。 [Melody API 与示例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

下一步验证固定 3/4 Bass 配方，将根音放两拍、五度放一拍。

<a id="固定34をローカルharmony-providerに渡す"></a>
## 将固定 3/4 传给本地 Harmony Provider

从 develop d228c51c 起，JavaScript 与 Python 宿主示例支持 `--waltz`。Windows 四项 Provider 测试通过，测试工作进程核对了 960 PPQ、每小节 2880 Tick 和种子 9。配套工作进程也让两个宿主在 0、2880、5760、8640 保存 C、Dm、F、G，Core 的 SHA-256 一致。正式发布暂缓。 [Provider 示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步检查 Melody 的小节边界和音符组装，增加固定 3/4 的单小节生成。

<a id="pcm16-wavのフィルター処理前後を独立に測る"></a>
## 独立测量 PCM16 WAV 滤波前后的结果

从 develop 9c835915 起，可用独立检测工具比较一阶高通生成的 WAV。Windows 新旧 DLL 的 stdio 与独立检测联合测试通过。48 kHz 下恒定左输入 0.25 经 20 Hz 滤波，25 和 75 ms 起始的窗口峰值分别约 0.010803 和 0.000031。四个 1200 帧窗口及最后一帧均与实际 PCM 核对。原 WAV 字节不变。正式发布暂缓。 [测量步骤与结果](../sdk/portable-dsp/README.md#standalone-high-pass-measurement)

下一步验证 JavaScript 与 Python Harmony Provider 宿主向同一工作进程传入相同的固定 3/4 小节长度，并保存相同 Core。

<a id="ローカルmcpから一次ハイパスを呼び出す"></a>
## 通过本地 MCP 调用一阶高通

从 develop ba903685 起，有所需原生函数时 MCP 公开 `portable_dsp_wav_high_pass`。Windows 新旧 DLL 的 stdio 测试通过。新 DLL 的 WAV 与直接 CLI 逐字节一致，拒绝奈奎斯特频率及无效文件名。旧 DLL 列出既有工具，并对高通调用返回 `unknown_tool`。正式发布暂缓。 [本地 MCP 调用示例](../sdk/portable-dsp/README.md#standalone-high-pass-over-mcp)

下一步接入 WAV 检测工具，用恒定输入实测直流分量衰减。

<a id="一次ハイパスをpcm16-wavに適用する"></a>
## 对 PCM16 WAV 应用一阶高通

从 develop 3f9dc69d 起，独立 WAV 命令支持一阶高通。Windows 通过三项新 WAV 测试与五项低通回归。48 kHz 输入及 12 kHz 截止频率下，左右输出的三帧为 ±4096、0、∓4096。1、2、3 帧分块输出逐字节一致。截止频率无效或 DLL 早于系数设计功能时，不生成新 WAV。正式发布暂缓。 [WAV 命令](../sdk/portable-dsp/README.md#standalone-high-pass-wav)

下一步仅在载入兼容 DLL 时，才通过本地 MCP 提供相同 WAV 处理。

<a id="独立pythonアプリから一次ハイパスの係数を取得する"></a>
## 从独立 Python 应用获取一阶高通系数

从 develop 8f99b9e1 起，Python 可向独立 C 库查询系数并交给既有 Biquad。Windows 新 DLL 通过六项，4800 帧 Float32 输出在 257 和 1024 帧分块下相同。旧 DLL 报告新增函数不可用，直接传入系数的既有处理仍通过。旧 DLL 五项通过，一项不适用。正式发布暂缓。 [Python 绑定](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

下一步在独立 PCM16 WAV 命令指定截止频率，并验证读写及跨块连续性。

<a id="独立c-apiから一次ハイパスを設定する"></a>
## 通过独立 C API 配置一阶高通

从 develop 492ff6be 起，C 可获取一阶高通系数并交给既有 Biquad。Windows 通过 14 项原生测试与已安装 C 示例。无效设置时输出系数保持原状。DLL 保留原有 39 个导出函数，在 ABI 1 内新增一个。其他环境尚未验证。正式发布暂缓。 [C API 用法](../sdk/portable-dsp/README.md#streaming-dc-block)

下一步由独立 Python 示例取系数，并分别验证当前和旧 DLL。

<a id="ストリーミング音声のdc成分を抑える"></a>
## 抑制流式音频的直流分量

从 develop 73939c58 起，独立 C++ API 可设计供既有 Biquad 使用的一阶高通系数。Windows Clang 23.1.6 通过 14 项原生测试及使用已安装库的示例。48 kHz 恒定立体声输入以 20 Hz 截止频率处理，100 ms 后左右约为 8.73×10⁻⁷ 和 −4.36×10⁻⁷。257 与 1024 帧分块的每个采样一致。规范中的 DSP 图没有变化。其他工具链留待验证。正式发布暂缓。 [C++ 示例](../sdk/portable-dsp/README.md#streaming-dc-block)

下一步通过新增 C ABI 函数公开系数设计，并确认可以直接交给既有 Biquad 处理。

<a id="34のharmonyを独立portable-dspで試聴する"></a>
## 用独立 Portable DSP 试听 3/4 Harmony

从 develop 0b27a57e 起，新增 3/4 第二小节中途由 120 BPM 变为 90 BPM 的试听示例。Windows 四项试听测试通过。在 48 kHz 核对起始帧 0、72000、156000、252000，并用已安装的 C ABI 生成 348000 帧立体声 PCM16 WAV。257 和 4096 帧分块得到完全相同的字节。其他环境的试听尚未验证。正式发布暂缓。 [WAV 复现步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步研究独立运行时的流式直流去除，明确它与既有整段 WAV 均值减除的各自用途。

<a id="固定34のharmonyを4小節生成する"></a>
## 生成固定 3/4 的四小节 Harmony

从 develop 7bb0c278 起，Harmony 读取 Source Tick 0 的拍号，使用四个固定 3/4 或 4/4 小节。Windows 的 TypeScript 构建、115 项 JavaScript 和 102 项 Python 测试通过。检查了 480 与 960 PPQ 下的和弦长度及保存位置，拒绝中途变拍和偏离小节起点的请求。两种语言的 `--waltz` 示例以 960 PPQ 读回 0、2880、5760、8640 的 C、F、G、C。Melody、Bass、Rhythm 和 Phrase 仍限于固定 4/4。正式发布暂缓。 [Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

下一步使用独立 Portable DSP 试听 3/4 和弦进行，确认不同处理块长生成的 WAV 字节一致。

<a id="生成位置と表示用の小節番号を分ける"></a>
## 分离生成位置与显示用的小节编号

从 develop 7e334414 起，依照继承的 Complete Manual 第 26 节，从 Source Tick 0 计算 Harmony 与各声部的生成位置。Windows 的 TypeScript 构建、114 项 JavaScript 和 101 项 Python 测试通过。显示小节编号为 1 时，Harmony 在 0 处生成，Phrase 三个声部在 1920 处生成，偏移一个 Tick 的请求被拒绝。重新读取生成的 Core 后小节编号保留。验证了 API 索引及相关四语页面。其他环境尚未验证。正式发布暂缓。 [生成位置和小节编号](../../../MUSIC_GENERATION_ENGINE.zh.md#generation-bar-numbering)

下一步将 Harmony 四小节生成扩展到固定 3/4，并与原有 4/4 一并验证。

<a id="両言語のホストからローカルproviderへシードを渡す"></a>
## 从两种语言的宿主向本地 Provider 传递种子

从 develop 91b85cc9 起，JavaScript 和 Python 宿主示例通过 `--seed 9` 向同一本地工作进程传递种子。Windows 三项 Provider 测试通过。两者均输出 C、Dm、F、G，Core 的 SHA-256 一致。也核对了省略种子的原示例及拒绝关联 ID 不符等情况。正式发布暂缓。 [本地 Provider 示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

扩大生成时支持的拍号前，下一步修正 `barOrigin`。继承规范 Complete Manual 第 26 节将它定义为显示用的小节编号，但 Windows 上两套 SDK 均复现 `barOrigin: 1` 时拒绝 Source Tick 0、却将 1 当作小节起点的问题。

<a id="harmonyのコード進行をシードで選ぶ"></a>
## 按种子选择 Harmony 和弦进行

从 develop 726c1ccf 起，Harmony 请求及 Provider 输入增加可选 32 位种子。C 大调下，`--plagal-ending --seed 4` 得到 C、Dm、F、C。Windows 通过 113 项 JavaScript 和 100 项 Python 测试，TypeScript 额外核对了负零归一为 0。两个 SDK 的 879 字节 Core 输出一致，Validator 无诊断，既有 OSTFP 示例也读回相同进行。两套 SDK 均拒绝无效种子和采纳时种子不一致的情况。Core 保存格式不变。正式发布暂缓。 [种子用法](../../../MUSIC_GENERATION_ENGINE.zh.md)

下一步向本地独立进程 Provider 传递种子，确认两种语言的宿主得到相同结果。

<a id="tanh処理前後を独立wav検査で照合する"></a>
## 通过独立 WAV 检测核对 tanh 处理前后

从 develop 26ae1c00 起，将本地 MCP 的 tanh 处理接到独立 WAV 检测器。Windows 使用新 DLL 和仅支持硬削波的旧 DLL 的测试均通过。新 DLL 结果把三帧分为两帧和一帧比较。首窗口的左声道峰值约 0.74985、RMS 约 0.63378，与从 WAV 读出的 PCM 吻合。原 WAV 字节不变。GitHub Actions 47486504937 确认了上一阶段的 DSP 与 CLAP 任务。正式发布暂缓。 [独立检测示例](../sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

下一步让 Music Generation Engine 的 Harmony 从同一种子生成同一候选，并在采纳时核对种子。

<a id="ローカルmcpにtanhサチュレーションを追加する"></a>
## 在本地 MCP 中增加 tanh 饱和

从 develop 2a6b768d 起，若已安装库支持，则 MCP 公开 `portable_dsp_wav_tanh_saturation`。Windows 测试了三种 DLL：支持 tanh、仅支持硬削波和两者均未提供。新 tanh 路径与不同分块长度的直接 CLI 输出逐字节一致。亦验证旧库不公开工具、拒绝无效上限及不覆盖现有 WAV。正式发布暂缓。 [MCP 调用示例](../sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

下一步将 tanh 输出交给独立 WAV 检测工具，以 PCM 实测值核对峰值和 RMS。

<a id="tanhサチュレーションをpcm16-wavに適用する"></a>
## 对 PCM16 WAV 应用 tanh 饱和

从 develop 9beb5812 起，CLI 将独立 tanh 处理应用到 PCM16 WAV，并提供机器可读说明。Windows 通过两项 tanh WAV、三项既有硬削波 WAV 和本地 MCP 回归。drive 2、ceiling 0.5、mix 0.5 下测得 ±20,439、±10,335、±5,834，以一帧或两帧为块的输出逐字节一致。早于 tanh 的 DLL 或无效混合比例不会生成 WAV。正式发布暂缓。 [tanh WAV CLI 步骤](../sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

下一步仅在库支持时，才通过本地 MCP 提供 tanh WAV 处理。

<a id="ハードクリップとtanhの入出力を図で比較する"></a>
## 在图中比较硬削波和 tanh 的输入输出

从 develop 686ed2a8 起，用同一已安装 Float32 库实测 −1 至 +1 的 257 个点，生成原声、硬削波和 tanh 曲线的 SVG。输入 0.25 时，硬削波得到 0.375，tanh 约为 0.315398544；与独立指数公式相比，tanh 的最大绝对误差约为 2.97×10⁻⁸。Windows 两次生成的 SVG 字节完全一致，三条曲线各有 257 点。核对了五个 README 的图片链接及渲染。正式发布暂缓。 [实测曲线与复现命令](../sdk/portable-dsp/README.md#measured-saturation-curves)

下一步复用 PCM16 处理，增加带机器可读输入输出的 tanh WAV CLI。

<a id="独立pythonからtanhサチュレーションを使う"></a>
## 从独立 Python 使用 tanh 饱和

从 develop 6baa8c43 起，Python 提供 `TanhSaturator`。Windows 用新旧已安装 DLL 通过三项 tanh、三项硬削波、三项 WAV 测试。示例把 ±0.25 输入转为约 ±0.315398544。旧 DLL 明确报告 tanh 不可用，硬削波仍可执行。GitHub Actions 47485400039 的独立 DSP 和 CLAP 任务也通过。全量文档检查仍有未译内容。正式发布暂缓。 [Python 用法](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

下一步用同一个已安装库测量两种处理，并通过 SVG 比较曲线。

<a id="独立c-apiからtanhサチュレーションを呼ぶ"></a>
## 通过独立 C API 调用 tanh 饱和

从 develop 0ba6b21e 起，ABI 1 导出 `portable_dsp_c_process_tanh_saturation`。Windows 通过 14 项原生 CTest 和一项使用已安装库的 C CTest。检查了 ±0.25 输入的对称性、空缓冲区及非有限值导致失败时保留输入。保留原有 38 个导出函数，仅增加新函数。正式发布暂缓。 [C API 使用步骤](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

下一步从 Python 运行，实测已安装库的硬削波与 tanh 输入输出曲线。

<a id="独立cライブラリにtanhサチュレーションを追加する"></a>
## 为独立 C++ 库增加 tanh 饱和

从 develop 158df102 起，湿声可应用 tanh 曲线并调整原声混合比例。Windows Clang 23.1.6 通过 14 项原生 CTest，以及独立安装后硬削波和 tanh 的两项 CTest。tanh 立体声试听样本为 ±0.7498323、±0.3153985、±0.1780293。还核对同一构建内的分块、逐声道缓冲区以及遇到非有限值时停止处理。正式发布暂缓。 [C++ 设置与示例](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

下一步向 C ABI 添加独立 tanh 处理并检查现有调用方的兼容性。

<a id="ハードクリップ前後のピークとrmsを別のツールで比較する"></a>
## 用另一工具比较硬削波前后的峰值和 RMS

从 develop 116936e7 起，示例把硬削波后的 WAV 交给另一个检测进程，返回相同帧区间的峰值和 RMS。Windows 新旧 DLL 的本地 MCP 通过。新 DLL 的立体声测试中，前两帧的左侧峰值从 1.0 降为 0.75，RMS 从 0.790569 降为 0.637377，最后一帧另用一个窗口比较。原 WAV 字节不变。GitHub Actions 47484790251 的三系统独立 DSP 任务通过，含上一阶段 Python 绑定。正式发布暂缓。 [处理和测量示例](../sdk/portable-dsp/README.md#compare-standalone-hard-clip)

下一步复用 Float32 输入输出验证和原声混合，增加独立 C++ tanh 饱和。

<a id="ローカルmcpからハードクリップを呼ぶ"></a>
## 通过本地 MCP 调用硬削波

从 develop e75a9e06 起，若独立 C 库支持硬削波，本地 MCP 就提供 `portable_dsp_wav_hard_clip`。Windows 测试了三个 DLL 版本。新 DLL 与使用不同分块的直接 CLI 返回相同的 WAV 和元数据。还检查了无效上限、拒绝覆盖以及旧 DLL 不公开工具。正式发布暂缓。 [通过本地 MCP 调用](../sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

下一步把处理前后的 WAV 交给独立检测工具，核对峰值和 RMS 变化。

<a id="pcm16-wavにハードクリップをかける"></a>
## 对 PCM16 WAV 做硬削波

从 develop fb5bc8af 起，CLI 可用独立 Portable DSP 对 PCM16 WAV 做硬削波，并用 JSON 查询设置与结果。Windows 通过三项 WAV 与三项基础封装测试。drive 2、ceiling 0.5、mix 0.5 时，±24,576、±12,288、±6,144 的样本在 1、2、4,096 帧三种分块下相同。也确认拒绝截断 WAV 时不输出、保留原件和不覆盖既有输出。正式发布暂缓。 [WAV CLI 用法](../sdk/portable-dsp/README.md#standalone-hard-clip-wav)

下一步仅在已安装库提供该函数时，将此操作列入本地 MCP 能力列表。

<a id="独立pythonからハードクリップを使う"></a>
## 在独立 Python 中使用硬削波

从 develop 675b2d3f 起，使用 Python 标准库的示例可调用已安装 Portable DSP 的硬削波。Windows 通过三项硬削波与四项增益测试。只有 Float32 缓冲区的指定部分改变，无效输入不写入。旧 DLL 会明确报告缺少该函数，既有增益仍可用。正式发布暂缓。 [Python 示例](../sdk/portable-dsp/README.md#standalone-hard-clip)

下一步增加 PCM16 WAV CLI，让外部工具使用同一处理的输出与说明。

<a id="独立c-apiにハードクリップを追加する"></a>
## 为独立 C API 增加硬削波

从 develop 4e14884c 起，C 增加 `portable_dsp_c_process_hard_clip`。Windows 通过 13 项原生 CTest 和一项使用已安装库的 C 消费者 CTest。检查了立体声输出、无效上限以及出现非有限值时保留输入。保留原有 37 个导出函数，只新增一个，ABI 仍为 1。Python 绑定和托管 CI 另行验证。正式发布暂缓。 [C API 与设置](../sdk/portable-dsp/README.md#standalone-hard-clip)

下一步从独立 Python 封装调用它，验证旧库行为及缓冲区边界。

<a id="独立portable-dspでウェット信号をハードクリップする"></a>
## 用独立 Portable DSP 对湿声做硬削波

从 develop a5cc9622 起，C++ 处理支持驱动、湿声上限及与原声的混合。Windows Clang 23.1.6 通过 13 项原生 CTest 和使用已安装库的独立 C++ CTest。检查了阈值、分块、逐声道输入输出和出现非有限值时保留输入。示例将输入 ±1 变为 ±0.75。重新生成参考链接后，GitHub Actions 47483668296 通过三系统独立 SDK 包测试。Ubuntu 全量文档检查仍有未译条目。正式发布暂缓。 [硬削波使用步骤](../sdk/portable-dsp/README.md#standalone-hard-clip)

下一步通过 C ABI 提供相同处理，并核对与现有导出函数的兼容性。

<a id="生成した2小節のメロディーとベースを試聴する"></a>
## 试听生成的两小节旋律和贝斯

从 develop 5542fba9 起，示例把生成的 Core 中主奏八音和贝斯六音换算为采样位置，并用独立 Portable DSP 写出 WAV。112 BPM 下第二小节从第 102,857 帧开始，48 kHz 立体声 PCM16 共 205,714 帧。以 257 和 4,096 帧分块时输出逐字节一致，每小节末尾静音。Windows 上 Harmony 和 Phrase 的五项试听测试通过，空 Core 不生成输出。真实 DAW 和其他系统尚未验证。正式发布暂缓。 [双声部试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-phrase)

下一步实现独立 Portable DSP 硬削波，验证 Float32 阈值和分块处理。

<a id="mcpがライブラリごとに即時停止を公開する"></a>
## 在 MCP 中按库公开立即停止能力

从 develop feb5940c 起，本地 MCP 的单音、延迟发送和复音工具先检查共享库的停止行为，再公开 `note-choke`。Windows 核对新 DLL、加入停止事件之前的复音 DLL，以及只支持单音的旧 DLL。新 DLL 的三个工具均返回从第 3 帧开始静音的 PCM16。旧 DLL 的模式不列出该事件，并以 `invalid_request` 拒绝，不生成 WAV。远程连接、真实 DAW 和其他系统尚未验证。正式发布暂缓。 [本地 MCP 使用步骤](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

下一步核查重新生成后的分发 CI，并准备通过独立 Portable DSP 试听生成的 Phrase 旋律和贝斯的示例。

<a id="phrase-apiリファレンスから2小節の実行例を開く"></a>
## 从 Phrase API 参考打开两小节示例

从 develop 8e306e67 起，重新生成 JavaScript、TypeScript 和 Python 的 Phrase API 参考及四语版本。增加示例后，CI 检测到索引仍有指向旧示例的链接。本地通过了 API 索引、168 页、195 张图和 2,538 个翻译条目的检查。该提交的托管 CI 待确认。正式发布暂缓。 [两小节示例](../../../MUSIC_GENERATION_ENGINE.zh.md#sequence-two-phrase-bars)

下一步让 MCP 能力列表按实际共享库支持的立即停止事件确定。

<a id="wavの発音プログラムで即時停止を使う"></a>
## 在 WAV 发声程序中使用立即停止

从 develop 715593a5 起，发声 JSON 的 `note-choke` 影响 WAV 输出，`--describe LIBRARY` 可查询所选共享库实际支持的事件。Windows 十项 WAV 测试和既有 MCP 回归通过。新 DLL 从第 3 帧停止，旧 DLL 的说明只列出原有事件，拒绝处理时不生成 WAV。MCP 动态公开留待后续。增加两小节示例后的 CI 发现需重新生成参考索引。正式发布暂缓。 [WAV 使用步骤](../sdk/portable-dsp/README.md#sine-voice-program-wav)

下一步重新生成包含新示例的 API 参考，并在 MCP 能力列表中体现各库的事件支持。

<a id="独立python音源からノートを即時停止する"></a>
## 从独立 Python 音源立即停止音符

从 develop 5154f817 起，Python 的 `SineEvent` 增加 `note-choke`。Windows 通过六项单音、四项复音及八项已有 WAV 测试。释放中的音符在指定帧停止，单声部池可在同帧发出下一个音。旧 ABI 1 DLL 拒绝事件但不改输出，之后仍可处理原有音符事件。WAV JSON、MCP 和 CLAP 接入留待后续。正式发布暂缓。 [独立 Python 使用步骤](../sdk/portable-dsp/README.md#python-sine-voice)

下一步验证能否在不触碰正在使用的音源时判断另行安装的共享库是否支持该事件。

<a id="インストール済みsdkで2小節の作例を検証する"></a>
## 使用已安装的 SDK 验证两小节示例

从 develop d2fd1bad 起，分发验证在独立安装的 npm 和 Python wheel 环境运行两小节示例。本地 Windows 分发验证全部完成，核对字节一致和第二小节失败时无输出。前一阶段 GitHub Actions 运行 47481816902 通过 Windows CLAP 和三个系统的独立 SDK 包测试。新示例的托管 CI 待确认。Ubuntu 全量文档检查仍有未翻译条目。正式发布暂缓。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

下一步验证独立 Portable DSP 的 Python 封装能立即停止音符。

<a id="c-abiからもノートを即時停止する"></a>
## 通过 C ABI 立即停止音符

从 develop c5acbae0 起，C 的单音和复音音源增加 `PORTABLE_DSP_C_SINE_NOTE_CHOKE`。Windows 通过 12 项原生 CTest 和八项既有 Python WAV 测试。C 示例验证指定位置开始静音、同帧复用声部及拒绝非零增益。新旧 DLL 的 37 个导出函数一致。旧 DLL 拒绝新事件且不改输出，新 DLL 从第 3 帧停止。Python 封装和 CLAP 接入及其他系统验证留待后续。正式发布暂缓。 [在 C 中使用音源](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

下一步在独立 Python 封装中加入同一事件。

<a id="独立c音源にノートの即時停止を追加する"></a>
## 为独立 C++ 音源增加立即停止音符

从 develop f3e9f611 起，`note_choke` 可在指定采样帧立即停止正在发声或释放中的音符。声部池可在同一帧的后续事件复用腾出的声部。Windows Clang 23.1.6 通过 12 项 CTest，包括既有 C ABI 示例。检查了停止位置、其他 ID 的处理、无效输入时保留输出和单声部复用。C ABI 与 CLAP 的接入及其他系统验证另行进行。正式发布暂缓。 [独立 C++ API 用法](../sdk/portable-dsp/README.md#sine-voice-pool)

下一步在保留既有 C ABI 兼容性的前提下添加此事件。

<a id="1小節のphraseを2小節のアレンジにつなぐ"></a>
## 将单小节 Phrase 串成两小节编曲

从 develop 14891bd2 起，Core 示例依次生成 C 和 F 小节。每小节的主奏、贝斯和鼓进入各自空片段，并基于已验证的第一小节 Core 生成第二小节。Windows 上两套 SDK 的 4,311 字节输出一致，Core Validator 无诊断。两项双语测试核对了全部 38 个事件的位置，且第二小节的无效片段不会写出中间 Core。多小节 OSTFP 事务与实时外部 Provider 留待另一阶段。正式发布暂缓。 [两小节示例](../../../MUSIC_GENERATION_ENGINE.zh.md#sequence-two-phrase-bars)

下一步核查 Windows CLAP 与 SDK 分发 CI，并用独立安装的 SDK 验证两小节示例。

<a id="windowsのclapビルドとharmonyの改行別照合を修正する"></a>
## 修复 Windows CLAP 构建并按两种换行核对 Harmony

develop cebae3ae 上，Ubuntu、Windows 和 macOS 的独立 WAV 任务均通过。禁用 Windows 头文件的宏展开修复了 CI 中 CLAP 参考宿主的编译失败。本地 Windows Clang 通过八项 CLAP CTest 和八声部音源 33 项独立验证，后者跳过 11 项、零警告。Harmony 按 SDK 保留换行符的行为检查 LF 879 字节和 CRLF 895 字节。JavaScript 和 Python 各通过 17 项专项测试。修复后的托管 CI 仍待确认，另一全语言文档检查仍有未译条目。正式发布暂缓。 [独立 WAV CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

下一步核对修复后的 Windows 结果，使用既有 API 确定安全串接单小节 Phrase 候选的条件。

<a id="windowsとmacosのciで単体zipからwav合成を検証する"></a>
## 在 Windows 与 macOS CI 中从独立 ZIP 验证 WAV 合成

从 develop 0b07f9d5 起，Windows 和 macOS 任务解压独立源码 ZIP，用安装后的 C ABI 验证 WAV 合成。本地 Windows 用 Clang 23.1.6 和 MinGW DLL 命名按工作流步骤通过八项。GitHub Actions 运行 47479999418 确认现有 Ubuntu 独立 ZIP、WAV、MCP 任务通过。托管 MSVC 和 macOS 结果待确认。另一 Windows CLAP 验证在包含 `windows.h` 的参考宿主三处 `std::min` 编译失败。正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

下一步修复 `sdk/portable-dsp/examples/clap/host_test.cpp` 的 Windows 构建并检查 GitHub Actions 的 WAV 与 CLAP 结果。

<a id="wav合成のイベント領域をブロック単位で確保する"></a>
## 按块为 WAV 合成分配事件空间

从 develop dd5d55d7 起，独立 Portable DSP WAV 渲染器按事件最多的块确定原生空间大小。Windows 复现旧版本在 4,096 字节限制下拒绝分散的 1,024 个事件。修复后 16 与 64 帧分块得到相同预期 PCM，把同样事件集中到一个块则拒绝且不生成文件。八项 WAV 和本地 MCP 回归通过。两种试听 WAV 在 4,096 字节限制下均保持原 SHA-256。其他系统和真实 DAW 未验证。正式发布暂缓。 [独立 DSP WAV 合成步骤](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

下一步检查各系统 CI 是否用已安装的 Portable DSP 运行同样的 WAV 测试，并补齐缺少的任务。

<a id="終止形と調を選んでportable-dspで試聴する"></a>
## 选择终止式和调性并用 Portable DSP 试听

从 develop 9438eced 起，试听示例增加 `--ending` 和 `--mode`。Windows 三项试听测试通过。独立 Portable DSP C ABI 将 C、Am、F、C 和 Am、F、Dm、Am 分别渲染为 48 kHz、八秒的立体声 PCM16 WAV。以 257 与 4,096 帧分块时每份 WAV 均逐字节一致，小节末尾均为静音。默认 C、F、G、C 的 SHA-256 不变。原步骤中 4,096 字节的上限在该环境无法初始化声部池，故将步骤更新至已验证的 65,536 字节。其他系统及真实 DAW 未验证。正式发布暂缓。 [试听复现步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步在 `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` 计算单块内事件的峰值数量，让长而稀疏的发声程序在同一内存限制下运行。

<a id="和声候補で下属和音から主和音に着地する"></a>
## 让 Harmony 候选从下属和弦终止于主和弦

从 develop 4225d969 起，Harmony 的 `ending` 支持 `plagal`。内置进行在 C 大调为 C、Am、F、C，在 A 自然小调为 Am、F、Dm、Am。内置与自定义 Provider 在生成和应用时均核对第三小节下属和弦和第四小节主和弦。Windows 通过 TypeScript 构建、112 项 JavaScript 及 99 项 Python 测试。两个 SDK 输出的 879 字节 Core 一致，Validator 无诊断，既有 OSTFP 示例也读回同样的和弦和位置。实时 AI 接入和真实 DAW 未验证。正式发布暂缓。 [和声生成步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

下一步在 `examples/sdk/preview-generated-harmony.py` 中选择终止式和调式，通过独立 Portable DSP 生成的 WAV 进行试听对比。

<a id="単体ソースzipからclapのビルドまで検証する"></a>
## 验证从独立源码 ZIP 构建 CLAP

从 develop 7b9e8d47 生成的独立 ZIP 含 107 个文件。解压后核对校验和以及 README 的 31 个不同本地链接。Windows 从工作树外构建库和可选 CLAP 模块，通过 11 项库 CTest 与八项 CLAP CTest。Ubuntu 独立 CI 从复制工作树改为生成、解压 ZIP 并校验。更改后的 Ubuntu CI 未确认。正式发布暂缓。 [独立 ZIP 与构建步骤](../sdk/portable-dsp/README.md)

下一步为 Harmony 候选增加从下属和弦落到主和弦的终止，并兼容已有选择。

<a id="portable-dspの単体ソースzipを作る"></a>
## 创建 Portable DSP 独立源码 ZIP

从 develop 9ee7d19f 起，`python tools/package_source.py --portable-dsp` 可把已提交源码、MIT 许可证和示例打包为独立 ZIP。同一提交打包两次的哈希一致。Windows 在工作树外解压后，库 CTest 12 项、独立 C++ 八项、独立 C 一项通过。同一提交的既有 `--edition` ZIP 与旧打包器输出逐字节一致。核查了 README 的 38 个本地链接。ZIP 只在本地创建。正式发布暂缓。 [独立构建步骤](../sdk/portable-dsp/README.md)

下一步从包含该改动的提交重新打包，确认仅靠归档内容即可阅读 README 引用的 FIR 图。

<a id="テンポが途中で変わるコード進行を試聴する"></a>
## 试听中途改变速度的和弦进行

从 develop 3eab2eb4 起，用分数累计各速度段的时长。第二小节中途从 120 变为 90 BPM 时，和弦起始帧精确为 0、96,000、208,000 和 336,000。Windows 两项时钟测试通过，并验证拒绝落在采样点之间的边界。464,000 帧的立体声 WAV 在以 257 和 4,096 帧分块时逐字节相同。正式发布暂缓。 [试听示例和速度变化步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步创建本地独立 Portable DSP 源码 ZIP，并验证在 OSTF 仓库外的构建和使用。

<a id="8ボイス音源の処理時間を参照ホストで測る"></a>
## 在参考宿主测量八声部音源的处理时间

从 develop e09fcfe1 起，可在 48 kHz、256 帧块长下分别对独立 API 与 CLAP 处理同一声音的 20,000 块计时。Windows Core i5-6600 三次运行中，CLAP 八音发声的中位数为 23.8–24.0 µs，第 99 百分位为 62.2–148.3 µs。每次有 29–34 块超过 5.333 ms 缓冲周期，发声中的 CLAP 最大值为 17.456 ms。两条路径输出吻合，八项 CLAP CTest 通过。测量使用参考宿主的普通线程，真实 DAW 尚未验证。正式发布暂缓。 [四语复现步骤及测量值](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

下一步在 Harmony 试听应用加入速度变化的时钟验证，核对 OSTF Source Tick 到独立 DSP 采样帧的映射。

<a id="独立した8ボイスのclap音源を追加する"></a>
## 增加独立八声部 CLAP 音源

从 develop c2235cf1 起，独立 CLAP ID 的模块使用已安装 Portable DSP 的八个声部。Windows 首轮因缺静态链接设置而加载失败，修正后八项 CLAP CTest 通过。宿主检查了 A4 和 E5 同时发声、仅释放一个音、增加第九个音时维持既有波形以及恢复增益。复音独立验证器通过 33 项、跳过 11 项，失败和警告均为零。真实 DAW 的操作和负载尚未测量。正式发布暂缓。 [八声部音源规范](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

下一步在参考宿主反复处理 256 帧块，分别测量音源直接调用和 CLAP 适配器的处理时间。

<a id="同時発音数を超えたときの処理を選べるようにする"></a>
## 选择超过复音上限时的处理策略

从 develop 1f41902e 起，C++ 声部分配达到上限时可保留现有发声，仅略过新开启事件，并提供略过数量。Windows 通过 12 项 CTest。单声部测试略过两次请求的结果与仅渲染已接受事件完全一致。无效事件会拒绝整个块且不改计数和输出。默认设置与 C ABI 继续拒绝整个块。正式发布暂缓。 [声部上限策略 API](../sdk/portable-dsp/README.md#sine-voice-pool)

下一步接入 CLAP 复音乐器，并独立于单音预览模块验证加载与发声。

<a id="生成したコード進行を独立dspで試聴する"></a>
## 用独立 DSP 试听生成的和弦进行

从 develop 4dab0eec 起，应用将采纳到 Core 的 C、F、G、C 转成 24 个音符开启和关闭事件供试听。在 120 BPM、PPQ 960 和 48 kHz 下测试了精确的和弦起点换算与结尾静音。Windows 上三声部独立 DSP 生成 384,000 帧、1,536,044 字节的立体声 WAV，257 与 4,096 帧分块结果一致。变速和真实 DAW 播放不在本次范围。正式发布暂缓。 [四语播放路径与试听](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-generated-harmony)

下一步研究以独立于既有单音 CLAP 预览的模块接入多声部。

<a id="ローカルmcpから複数ボイスで和音を鳴らす"></a>
## 通过本地 MCP 使用多个声部演奏和弦

从 develop 97e8bc12 起，工具列表增加 `portable_dsp_wav_sine_voice_pool`。Windows 当前 DLL 生成一秒和弦，与 CLI 输出逐字节一致。检查了输入输出模式、声部与内存不足的错误以及拒绝覆盖。仅支持单音或无音源的 DLL 不会公布该工具。正式发布暂缓。 [MCP 参数与示例](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

下一步在应用中将 Music Generation Engine 的和弦进行转为音符事件，验证通过独立 DSP 试听的路径。

<a id="jsonの複数ノートを一つのpcm16-wavにする"></a>
## 将 JSON 中的多个音符渲染为一个 PCM16 WAV

从 develop ab8aca1f 起，`--voice-pool` 可以用多个声部处理绝对帧音符列表。一秒的 48 kHz 立体声示例有 C、E、G 的三次开启及三次独立关闭。Windows 以 257 帧和 4,096 帧分块生成的 WAV 字节一致。七项直接 WAV 测试和当前 MCP 回归通过，分配第三个音失败时不留下输出文件。正式发布暂缓。 [JSON 和命令示例](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

下一步让本地 MCP 识别复音 DLL，并在既有单音命令之外公布独立工具。

<a id="pythonの独立アプリから複数ボイスを呼び出す"></a>
## 从独立 Python 应用调用复音音源

从 develop eff80eb7 起，Python 可用标准库 ctypes 调用 `SineVoicePool`。Windows 通过三项声部池、四项单音、六项 WAV 测试及当前 DLL 的本地 MCP 回归。双音发声期间可释放并复用其中一个声部，因空闲声部不足而拒绝的块保持输出和状态。只支持单音的旧 ABI 1 DLL 仍可使用单音，并明确报告不支持声部池。正式发布暂缓。 [四语 Python 示例](../sdk/portable-dsp/README.md#python-sine-voice-pool)

下一步添加命令和测试示例，在 JSON 中指定绝对帧上的重叠音符，以复音输出 PCM16 WAV。

<a id="複数ボイスの音源をc-abiから使う"></a>
## 通过 C ABI 使用复音音源

从 develop d4076e03 起，C ABI 1 增加复音创建、渲染、重置和释放。Windows 通过库 CTest 12 项及一个独立 C 安装测试。C 示例核对双音同时发声和释放结束后复用声部。超过容量或内存上限时保持输出。Windows DLL 保留已有 33 个公开函数并新增四个。正式发布暂缓。 [C ABI 与示例](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

下一步从 Python 调用同一复音池，并验证可区分仅支持单音的旧 DLL。

<a id="cの音源に同時発音数とノートidによるボイス割当を追加する"></a>
## 为 C++ 音源增加复音及按音符 ID 分配声部

从 develop 4bfd664f 起，`SineVoicePool` 按音符 ID 分配空闲声部，释放结束后可复用。准备时指定发声数、事件容量和内存。没有空闲声部或事件无效时拒绝整个块，保持播放状态及输出。Windows 通过库 CTest 12 项和独立安装消费者八项。样本与固定分配三个声部的示例逐一一致，并验证逐声道输出、跨块释放及同一 ID 再次发声。处理时间上限尚未测量。正式发布暂缓。 [C++ API 与用法](../sdk/portable-dsp/README.md#sine-voice-pool)

下一步通过独立 C ABI 提供相同声部分配，并确认保留既有 ABI 1 符号。

<a id="独立したcアプリで3音の和音を鳴らす"></a>
## 在独立 C++ 应用中发出三音和弦

从 develop a96cbd0b 起，运行示例用三个 `SineVoice` 实例为 C4、E4、G4 发声，按各自音符 ID 释放。48 kHz 下的 128 帧一次处理或按 17 帧分块，逐样本一致，也符合各音的振幅与包络公式。Windows 通过八项独立应用 CTest。本次省略 WAV 回归，自动分配与复用声部留待后续。正式发布暂缓。 [和弦发声、释放图与示例](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

下一步设计多声部的动态分配与释放，以替换按音符固定分配的做法。

<a id="2言語のホストから同じharmony-providerを使う"></a>
## 从两种语言的宿主使用同一个 Harmony Provider

从 develop f9e9cef3 起，Python 宿主也可使用同一独立进程 Harmony Provider。Windows 两项跨宿主测试通过。采纳 C、F、Dm、G 候选所得 Core 在两种语言中 SHA-256 一致。各宿主会拒绝响应 ID 不符、结尾不同、输出超限及超时。Python 读取标准输出至上限，超过时终止进程。真实 AI 接入和其他系统执行尚未验证。正式发布暂缓。 [四语运行示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步在 C++ 应用中组合多个独立 Portable DSP 音源，验证和弦发声与单独处理音符关闭。

<a id="clap音源の出力ゲインを保存復元する"></a>
## 保存和恢复 CLAP 音源的输出增益

从 develop 954ab220 起，独立 CLAP 音源将输出增益保存到 12 字节状态流，并可在另一实例中恢复。检查了短读短写、输入截断、模块标识、异常值和多余的尾随字节。处理中的自动化不会覆盖恢复值，下一次发出的 A4 使用恢复值。原有增益效果器的状态字节保持一致。Windows 通过六项 CLAP CTest。独立验证器通过 33 项、跳过 11 项，失败和警告均为零。真实 DAW 保存尚未验证。正式发布暂缓。 [四语状态格式](../sdk/portable-dsp/README.md#clap-sine-instrument)

下一步回到 Music Generation Engine，核对 Python 宿主如何使用同一外部 Harmony Provider 的 JSON 及其验证条件。

<a id="clap音源にホストから操作できる出力ゲインを追加する"></a>
## 给 CLAP 音源增加宿主可控的输出增益

从 develop c5c8297a 起，独立 CLAP 音源提供范围为 0 至 1 的 `Output Gain`。动态宿主在同一块内发送 MIDI 和增益事件，核对左右同时变化、同一位置最后值生效、处理之外的值更新、拒绝越界事件及解除静音后的相位。Windows 通过六项 CLAP CTest。clap-validator 0.4.1 通过 28 项、跳过 16 项，失败和警告均为零。实际 DAW 和预设保存尚未验证。正式发布暂缓。 [音源和输出增益](../sdk/portable-dsp/README.md#clap-sine-instrument)

下一步将输出增益保存到 CLAP 状态流，并在动态宿主中验证恢复到新的音源实例。

<a id="別プロセスのharmony候補を既存のsdkで検証する"></a>
## 用现有 SDK 验证另一个进程返回的 Harmony 候选

从 develop 9a758baa 起，JavaScript 宿主示例将精简的调性和拍号上下文交给独立 Python 进程，并用现有 Harmony Provider 验证对方返回的四个级数。源乐谱字节、标识符和保护区留在宿主。Windows 通过示例和两项回归，生成 C、F、Dm、G 四个和弦。拒绝相关 ID 不匹配、结尾不符、超过 4 KiB 的输出和三秒超时。无需更改公共 API 或规范模式。真实服务连接和其他系统执行尚未验证。正式发布暂缓。 [四语设计图和复现步骤](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

下一步研究独立 Portable DSP CLAP 音源公开参数的方式，验证宿主可调整的首个操作。

<a id="ローカルmcpで音源とディレイを一度に処理する"></a>
## 通过本地 MCP 同时处理音源和延迟

从 develop 3107789b 起，本地 MCP 的 `portable_dsp_wav_sine_delay_send` 可同时接收音符列表和延迟设置。Windows 通过当前 DLL 的 stdio 回归、独立 WAV 检测及两种旧 DLL 的测试。八帧示例中，MCP 每块一帧、直接命令每块三帧，WAV 字节一致。检查了拒绝越界的延迟或增益、覆盖和音频目录外路径，以及旧库不显示该工具。正式发布暂缓。 [四语参数与操作步骤](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

下一步研究 Music Generation Engine 的外部 Provider 如何通过本地进程连接复用已有生成与候选验证。

<a id="pythonから音源とディレイを一つのwavへ書き出す"></a>
## 从 Python 将音源和延迟写入同一 WAV

从 develop ff5b2ca3 起，可用 C ABI 音源和固定延迟将直达声与返回相加后写成 PCM16。Windows 上六项直接渲染测试和既有 MCP 回归通过。八帧输出与 C++ 示例一致，并验证了相加后的限幅、拒绝无效增益和覆盖。一秒立体声示例延迟 1,920 帧，在 257 和 4,096 帧分块下产出相同 WAV。其他系统的 CI 尚未确认。正式发布暂缓。 [机器可读的输入、输出和使用步骤](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

下一步将相同处理公开为独立的本地 MCP 工具，以便在工具列表选择仅音源渲染或混合延迟。

<a id="独立アプリで音源とディレイをミックスする"></a>
## 在独立应用中混合音源和延迟

从 develop 89400a3a 起，使用已安装 Portable DSP 的 C++ 示例混合直达声和延迟返回。48 kHz 立体声八帧无论一次处理还是按 3、3、2 分块，全部样本一致。第 3 帧左右为 −0.375，第 7 帧左右仅余 0.125 的延迟返回。Windows Clang 23.1.6 的独立应用八项 CTest 通过，包括 WAV 回归。其他环境的 CI 尚未确认。正式发布暂缓。 [信号路径图和运行示例](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

下一步先结合安装的 C ABI 和既有 Python WAV 工具复现同样处理，再扩展 MCP 命令。

<a id="clapリミッターで非正規化数を処理しホスト設定を復元する"></a>
## 在 CLAP 限制器中处理次正规数并恢复宿主设置

从 develop ff33986d 起，仅在 x86-64 音频回调内将 Float32 次正规数按零处理。Windows clap-validator 0.4.1 修复前五次中一次出现慢 3.22 倍的警告，修复后五次均无警告。新宿主测试在修复前失败，修复后核对了延迟后的静音，以及成功和出错时均恢复浮点设置。六项 CLAP CTest 和 11 项独立库 CTest 通过。其他 CPU 架构和真实 DAW 负载尚未测量。正式发布暂缓。 [CLAP 限制器规范](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

独立 Portable DSP 的下一步是添加音源接入既有效果器和混音器的示例，并验证处理边界。

<a id="ostfpにリードベースドラムをまとめて反映する"></a>
## 将主奏、贝斯和鼓一起应用到 OSTFP

从 develop 41fe89be 起，TypeScript/JavaScript 和 Python 提供在已有 OSTFP 中一并应用 Phrase 候选的 API。它保留三条混音路由和附件，更新 Manifest 中 Score 和 Production 的哈希引用。输入 ZIP 或内嵌 Core 校验失败、第三个候选被修改或项目含 Audio Model 时拒绝。Windows 上通过 TypeScript 构建、111 项 JavaScript 和 98 项 Python 测试。两个 SDK 的 5,975 字节输出一致，Validator 无诊断。正式发布暂缓。 [示例与四语 API 指南](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

下一步用 clap-validator 重测独立 CLAP 限制器的微小信号处理，确认先前警告的复现条件。外部 Provider 通信与多小节 Phrase 留待后续。

<a id="別のローカルmcp接続で発音と無音の区間を測る"></a>
## 通过另一本地 MCP 连接测量发声和静音区间

从 develop 2b0078ab 起，运行示例将渲染器返回的 WAV 名称传给独立检测服务器。Windows 通过全部 MCP 回归和四项直接渲染测试。八帧测试核对了每声道的峰值、峰值位置和 RMS。一秒示例与直接 CLI 的 WAV 相同；20 个 50 毫秒窗口中，450–500 和 950–1,000 毫秒的峰值与 RMS 均为零。两个发声区间的峰值均为 0.25。Linux CI 结果尚未确认。正式发布暂缓。 [四语步骤与测量图](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

下一步核对 `sdk/typescript/src/package.ts` 和 `sdk/python/src/ostf_sdk/_package.py` 中的 Melody 应用处理，确定在保留既有路由的同时将 Phrase 三个声部一并应用到 OSTFP 的范围。

<a id="ローカルmcpから発音リストをwavにする"></a>
## 通过本地 MCP 将发声列表转换为 WAV

从 develop 60ef12a6 起，现有 stdio 适配器增加 `portable_dsp_wav_sine_voice`，以 JSON 参数接收发声列表。Windows 使用当前 DLL 和两种旧 ABI 1 DLL 的 MCP 测试均通过。八帧立体声输出与直接 CLI 的 WAV 逐字节一致，拒绝覆盖和音频目录外的路径，亦不会在旧 DLL 的工具列表中出现。正式发布暂缓。 [本地 MCP 使用方法](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

下一步连接现有的独立 WAV 检测服务器，让生成音频的客户端通过另一个连接测量样本。

<a id="jsonの発音リストを単独でwavに書き出す"></a>
## 用独立工具将 JSON 发声列表导出为 WAV

从 develop 6d2b2353 起，独立 CLI 接收绝对采样帧上的音符事件，返回 PCM16 WAV 和机器可读结果。Windows 四项专项、27 项既有 PCM16 处理及 MCP 回归均通过。一秒示例为 48 kHz 立体声、48,000 帧、四个事件和 192,044 字节，在 257 和 4,096 帧分块下得到相同 WAV。检查了事件顺序、空 WAV、无效计划、重复 JSON 键和保留已有文件。 [四语命令和 JSON 示例](../sdk/portable-dsp/README.md#sine-voice-program-wav)

下一步让本地 MCP 通过参数接受同一 JSON，并验证输出字节与 CLI 一致。正式发布暂缓。

<a id="独立したpythonアプリで単音音源を使う"></a>
## 在独立 Python 应用中使用单音音源

从 develop f8658da6 起，可运行示例通过 Python 标准库 ctypes 调用 Portable DSP 单音音源。Windows 四项音源测试通过，也确认了旧 ABI 1 缺少音源符号时会通知。安装的 DLL 生成八帧，振幅符合预期。使用共用封装的 31 项既有效果测试和 MCP 回归通过，另一旧 DLL 的两项可选测试跳过。 [Python API 与使用步骤](../sdk/portable-dsp/README.md#python-sine-voice)

下一步从带绝对帧位置的机器可读发声列表独立写出 PCM16 WAV。正式发布暂缓。

<a id="独立したcアプリから単音音源を呼ぶ"></a>
## 从独立 C 应用调用单音音源

从 develop 3c60d6c4 起，C ABI 1 增加音源创建、渲染、重置和释放。Windows Clang 23.1.6 通过库 CTest 11 项及仅使用安装文件的 C 消费者 CTest 一项。DLL 保留 29 个符号并新增四个。C 示例验证了立体声发声和释放、奈奎斯特频率拒绝、事件容量边界及无效事件时保留输出。 [四语 C API 和示例](../sdk/portable-dsp/README.md#c-abi-sine-voice)

下一步从 Python 使用同一音源，验证能否识别旧 ABI 1 库是否支持音源。正式发布暂缓。

<a id="独立clapインストラメントでmidiから発音する"></a>
## 用独立 CLAP 乐器播放 MIDI 音符

从 develop d5562c4a 起，独立立体声 CLAP 音源使用已安装的 Portable DSP。Windows Clang 23.1.6 与 CLAP 1.2.7 通过六项 CTest，验证 48 kHz 的 A4、忽略其他声道的音符关闭、力度为零时释放及重置。首次验证发现低采样率下不能激活音源。修复后可在 8 kHz 运行，仅跳过达到或超过奈奎斯特频率的音符。clap-validator 0.4.1 对该音源通过 19 项、跳过 25 项，失败和警告均为零。 [四语 MIDI 输入和音源源码](../sdk/portable-dsp/README.md#clap-sine-instrument)

制作 DAW 和实时性能尚未验证。既有 CLAP 限制器再次通过 CTest，独立验证器对次正规数输入报出一次速度下降警告。下一步为独立音源增加 C ABI，另行检查速度差。正式发布暂缓。

<a id="単音音源をチャンネル別バッファーに出力する"></a>
## 将单音音源输出到逐声道缓冲区

从 develop 81811b6e 起，`SineVoice` 支持逐声道 Float32 输出。Windows Clang 23.1.6 通过库 CTest 11 项，以及使用已安装库的独立应用 CTest 六项。两种布局输出一致，在块之间切换时保留相位、发声和释放状态。缓冲区重叠、声道数不符和空声道会被拒绝，输出保持原状。 [逐声道输出示例](../sdk/portable-dsp/README.md#standalone-sine-planar)

下一步使用该输出创建独立 CLAP 乐器，并用宿主的 MIDI 事件验证发声。正式发布暂缓。
