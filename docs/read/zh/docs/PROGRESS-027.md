<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-027.md)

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

[全部记录](PROGRESS.md) · 2601–2700

<a id="coreとtool参照をホスト内で同じ改訂として保存"></a>
## 在宿主内将 Core 与工具引用保存为同一修订

原型将 Core 字节与附属 JSON 一起存入现有 SQLite 检查点。测试验证了并发保存、过期撤销、同一请求的重试以及重新打开时恢复完整的一对数据。

<a id="coreとtool参照の保存が途中で止まった場合を検証"></a>
## 验证 Core 与工具引用保存中断时的判断

将当前两个文件分别与保存前和计划保存的文件对比较。如果一份已更新且另一份与保存前一致，就报告尚待执行的替换。若内容与两个版本均不匹配，则视为冲突。测试只判断恢复候选并保留原始文件。

<a id="隣接するtool参照と単体coreの結び付けを検証"></a>
## 试验文档记录独立 Core 字节的 SHA-256。成对移动或重命名仍然匹配。如果同名 Core 被替换，会在使用引用前报告不匹配。OSTFP 正式附属文档的角色和保存时的更新契约仍是草案决策项。

验证旁置工具引用与独立 Core 的绑定

<a id="toolが未導入の状態で別の編集を保存"></a>
## 在工具不可用时保存项目中的其他编辑

两个 SDK 均编辑了独立 Core 与 OSTFP 的标题，在另一目录重新读取结果，并确认旁置测试 JSON 中的工具引用和设置逐字节保留。把测试引用嵌入 OSTFP 后，两个 SDK 均能读取引用，但既有写入流程拒绝保存并保留原件。

<a id="同じtoolの標準入出力を2つの参考ホストで照合"></a>
## 在两个参考宿主中通过标准输入输出比较同一工具

Python 和 JavaScript 参考宿主各自连接同一临时包中的工具。测试在独立 Core 与 OSTFP 中比较请求、提案、预览、保存与撤销、工具拒绝和响应 ID 不匹配的结果。

<a id="標準入出力で編集案を受け取りプレビューとundoを確認"></a>
## 通过标准输入输出接收编辑提案并验证预览与撤销

宿主通过已初始化的连接收到力度编辑提案，并用现有 Editing Profile 参考宿主应用。测试覆盖独立 Core 与 OSTFP 的取消预览、应用、重新打开、撤销、工具拒绝提案及响应 ID 不匹配。

<a id="独立したtoolと標準入出力で初期化"></a>
## 通过标准输入输出初始化独立工具

参考宿主核对所选描述文件与工具返回的 ID、版本、运行时能力及设置模式。测试验证了分段响应、信息不匹配、无效帧和初始化超时。

<a id="保存済みtool参照から互換候補を選ぶ"></a>
## 根据已保存的工具引用选择兼容候选项

原型按工具 ID、版本、设置模式及所需编辑操作筛选清单。它从包含兼容包的最高优先级目录选择版本。在相同版本优先级的包无法确认内容一致时报告冲突。

<a id="記述子から環境に合う起動候補を確認"></a>
## 从描述文件中确认与目标环境匹配的启动入口

发现原型使用现有 SDK 读取 Editing Profile 能力声明，并按操作系统、CPU 和连接方式筛选入口。它会检查入口是否指向包内的普通文件。

<a id="一時フォルダからostf-toolsの記述子を探索"></a>
## 在临时目录中发现 OSTF Tools 描述文件

示例按优先顺序扫描指定目录，检查描述文件位于规定层级，并核对 ID 和版本是否匹配安装位置。发现无效描述文件时会逐个报告并继续扫描其他候选项。示例不会打开可执行文件。

<a id="ostf-toolsの検索先案を3つのosの入力で確認"></a>
## 用三种系统的输入验证 OSTF Tools 搜索目录草案

发现草案例程按用户标准目录、登记的附加目录、系统共用目录的顺序生成搜索路径。测试模拟了 Windows 已知文件夹、macOS Application Support 和 Linux XDG 的输入。

<a id="起動後に変わった能力で編集を要求しない場合を検証"></a>
## 验证何时因工具启动后能力变化而停止请求编辑

宿主拒绝工具撤回预先声明的宿主要求或添加未声明的修订版。工具可以添加要求，但当宿主无法满足该要求时，宿主不会请求编辑。测试保留两份能力声明并核对项目及撤销历史。

<a id="選択した編集に対応するtoolだけを起動"></a>
## 只启动支持所选编辑的工具

参考宿主在启动前检查共同修订版、操作、目标和所需宿主功能，并在请求编辑前按相同条件核对实际运行能力。

<a id="不正な事前の能力宣言をtool起動前に拒否"></a>
## 启动工具前拒绝无效的能力声明

两种参考宿主都会在启动工具之前拒绝缺少必填字段、超过 64 KiB 或操作与目标组合重复的能力声明。独立 Core 与 OSTFP 的项目及撤销历史均得以保留。

<a id="apiリファレンスの生成差分を一度に報告"></a>
## 一次报告 API 参考文档的生成差异

一次检查即可列出有差异、缺失和已过时的 API 参考生成文件，并显示受影响的文件名和重新生成命令。

<a id="sdk配布検証の実例リンクとwav引数試験を修正"></a>
## 修正 SDK 分发验证中的示例链接和 WAV 参数测试

重新生成了 API 参考链接，使四种语言的阅读版均指向参考宿主中的同一调用。Portable DSP 的 WAV 试听测试确认命令行在校验参数时会拒绝零帧测量窗口。

<a id="未宣言の実行時操作が加わった場合は提案を要求しない"></a>
## 运行时增加未声明操作时停止发送编辑请求

参考宿主比较启动前和运行时能力。运行时增加操作时停止请求。对照用例验证合法收窄后仍可应用和撤销编辑。

<a id="事前の能力宣言を実行時に広げていないか照合する"></a>
## 核对运行时能力是否超出启动前声明

Editing Profile 预检新增选项，以检查运行时描述是否仅收窄启动前声明，并报告新增修订版本、新增操作和目标组合以及放宽的宿主要求。

<a id="事前に対応していた操作を実行時に拒否するケースを検証する"></a>
## 验证运行时撤回启动前支持的操作

用例从符合条件的启动前能力声明开始，运行时工具不提供共同修订版本。验证保留两份描述符，并检查宿主不发送编辑请求且保留项目。

<a id="toolを起動する前に既存のediting-profile能力を照合する"></a>
## 启动工具前核对现有 Editing Profile 能力

新增离线示例，读取宿主和工具的能力 JSON，并判断所选操作和目标能否在修订版本 1 下达成一致。可将保存的 describe 响应与启动前结果比较。

<a id="toolが実際に返した能力記述子を保存する"></a>
## 保留工具实际返回的能力描述符

标准输入输出验证可保留两个参考宿主收到的描述符字节。离线重放根据修订版本、操作、目标和宿主功能重新核对编辑资格。

<a id="不正なtool記述子は編集を始める前に拒否する"></a>
## 在编辑前拒绝结构无效的工具描述符

JavaScript 和 Python 参考宿主新增对修订版本字段无效的工具描述符的拒绝测试。宿主返回诊断，不发送编辑请求，也不更改存储或撤销状态。

<a id="異なるtoolの編集結果を保存済み記録で比較する"></a>
## 比较不同工具保存的编辑结果

比较命令先验证两份标准输入输出记录，再比较请求、提案、预览、保存、重新打开和撤销结果。

<a id="外部toolを同じediting-profileの試験に接続する"></a>
## 将第三方工具接入同一 Editing Profile 测试

标准输入输出验证器支持指定外部工具脚本和解释器，并记录两者的哈希。可离线核对相同编辑合同的验证结果。

<a id="python製の参照toolを2つのホストで動かす"></a>
## 用两个参考宿主运行 Python 工具

新增通过标准输入输出运行的 Python 参考工具。JavaScript 和 Python 宿主使用同一编辑合同处理力度、音符拆分和添加音阶。

<a id="接続先の対応リビジョンや対象が合わないときに編集を止める"></a>
## 拒绝没有共同修订版本或匹配目标的工具

Editing Profile 标准输入输出验证新增无共同修订版本和操作目标不匹配的工具。两个宿主都必须保留项目和撤销状态，并停止发送编辑请求。

<a id="標準入出力の証跡にホストの起動スクリプトを結び付ける"></a>
## 将标准输入输出证据绑定到宿主入口脚本

验证工具可记录传给外部宿主可执行文件的入口脚本 SHA-256。离线验证时也可核对提供的脚本。

<a id="windowsをediting-profileの標準入出力検証に加える"></a>
## 将 Windows 纳入 Editing Profile 标准输入输出验证

分发验证新增 Windows 上的预览、应用、撤销与 SQLite 持久化测试。还可以核对报告中的 Git 提交及验证脚本和工具的哈希。

<a id="試聴wavを書き出さずにエフェクトの測定値を取得する"></a>
## 在不保存 WAV 的情况下测量试听效果

试听客户端新增仅测量模式。增益和低通计划通过同一个 MCP 接口返回峰值和均方根，也可以指定帧窗口。

<a id="保存済みゲインレーンの試聴でも入力を照合する"></a>
## 核对应用已保存增益曲线时的预览输入

应用已保存增益曲线的试听通过本地 MCP 测量峰值和均方根，并在导出时核对同一 WAV、增益计划和帧区间。试听报告包含测量值。

<a id="生成フレーズのローパス書き出しに測定結果を引き継ぐ"></a>
## 将生成乐句的低通导出与预览绑定

试听客户端通过本地 MCP 测量低通效果，并在导出时核对 WAV、截止频率计划和帧区间。试听报告包含滤波前后的峰值和均方根。

<a id="ローパスの測定を配布ジョブで保存再現する"></a>
## 在分发任务中保存和重放低通测量

分发任务在三个操作系统上保存低通输入 WAV、计划及比对报告，并用独立构建的 Linux 库进行验证。Windows 本地使用另一份构建复现了四个窗口及两份渲染哈希，并拒绝被修改的均方根值。

<a id="ローパス区間と全体レンダーを独立して照合する"></a>
## 用单独渲染的完整 WAV 验证低通片段

新增示例生成低通片段，并与单独完整渲染中的相同 PCM 比对。示例从 WAV 样本重新计算峰值和均方根，并输出包含测量值与哈希的 JSON。Windows 测试发现了被修改的 PCM 和区间均方根。

<a id="24ビットwavのローパス測定と書き出しを照合する"></a>
## 核对两种 24 位 WAV 的低通测量与导出

用相同的截止频率计划处理紧凑 PCM24 和 32 位 WAV 容器内的 24 位有效数据。Windows 上两种输入的峰值、均方根及输出 PCM 一致，且测量区间之后的无效填充也被拒绝。预览结果注明 32 位输入容器。

<a id="ローパスの書き出しをプレビューの入力に結び付ける"></a>
## 将低通导出与预览输入绑定

CLI 和 MCP 可在导出时核对预览使用的 WAV、截止频率计划及源帧区间。Windows 上两者导出一致。变更计划或区间，或在输出发布前修改 WAV，均不会生成输出文件。

<a id="書き出す前にローパスのピークとrmsを測る"></a>
## 导出前测量低通滤波的峰值和均方根

CLI 和 MCP 新增了只读的截止频率计划预览。在 Windows 上，两者的结果一致，峰值和均方根与输入及输出 PCM16 一致。所选区间之后的无效变更也会被拒绝。

<a id="カットオフ変更を保ってローパスの区間を書き出す"></a>
## 保留截止频率自动化并导出低通片段

低通滤波计划现在可指定源帧范围。Windows 测试确认导出片段反映了区间之前的音频及截止频率变化，并与完整渲染中截取的 PCM 一致。

<a id="保存したゲイン抜粋を配布ジョブで再現検証する"></a>
## 在发行流程中验证已保存的增益片段

一个命令可核对归档文件、比较片段 PCM 与完整渲染，并重新计算各区间的峰值和 RMS。Windows 上使用独立库复现成功；修改 WAV 或 RMS 后即使更新校验值也会被拒绝。发行流程使用独立构建的 Linux 库重放三个平台的记录。

<a id="ostfpゲイン抜粋の再現用ファイルを配布試験に残す"></a>
## 在发行测试中保留增益片段的重放文件

发行测试会保留外部 MCP 验证的增益片段，包括 WAV、计划、预览、渲染结果和经检查的输入标识。归档记录每个文件的 SHA-256。

<a id="確認済みのゲインプレビューから書き出す"></a>
## 根据已检查的增益预览进行渲染

增益预览可返回 WAV 与计划的 SHA-256 及选中帧范围。渲染可要求相同的输入。Windows 测试拒绝了变化的文件、计划和范围，并在发布前 WAV 发生变化时清除了暂存输出。

<a id="保存したostfpのゲイン計画を外部ツールで区間再現する"></a>
## 用外部工具复现已保存 OSTFP 的增益片段

从包含速度变化的 OSTFP 导出增益计划，并与 PCM24 音频一起交给独立 MCP 适配器。Windows 上，跨越速度变化的 12 帧导出片段及其三个区间的测量值与完整渲染中的对应音频一致。

<a id="選択したゲインプレビュー区間をwavに書き出す"></a>
## 将增益预览选中的区间保存为 WAV

CLI 和 MCP 可写出与增益预览相同的源帧区间。Windows 上，从渐变中途开始的 PCM24 片段与完整渲染后截取的样本一致。选择越界，或输入在选中区间之后被截断时，输出不会发布。

<a id="ゲインプレビューでwavの任意区間を測る"></a>
## 在增益预览中测量 WAV 的指定区间

增益预览可指定输入起始帧和帧数。处理沿用原时间轴，保留区间开始前已启动的渐变。Windows 测试将从渐变中途开始的 PCM24 预览与实际渲染 WAV 比对，并拒绝超出输入范围的请求。

<a id="linuxmacoswindowsのサイドチェイン記録を再現する"></a>
## 复现 Linux、macOS 和 Windows 的侧链记录

要求曲线校验值的 GitHub Actions 发行测试在 Linux、macOS 和 Windows 上全部通过。下载三个环境的记录后，使用独立构建的 Windows 库复现了 87 个渲染结果。各平台的测量结果和音频标识均与 GitHub Actions 的跨平台比较结果一致。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

<a id="ゲインレンダーでクリッピングを拒否する"></a>
## 增益渲染时拒绝削波

写出增益计划时，如果样本需要限制到 PCM 上下限，可以在发布输出前终止。Windows 的 PCM16 和 PCM24 测试验证了处理中途发生削波时会清除暂存文件，且范围内的满量程样本可以写出。

<a id="ゲインプレビューでクリップしたサンプルを数える"></a>
## 在增益预览中统计削波样本

增益预览可以按声道返回超出 PCM 范围的样本数，包括整个文件和每个区间。Windows 的 PCM16 和 PCM24 测试对范围内的样本返回零，并统计放大后被限制到上下限的样本。

<a id="ゲインプランの測定を時間区間ごとに表示する"></a>
## 按时间区间显示增益计划测量结果

增益计划预览除了整个文件的峰值和 RMS，还可返回固定帧宽下各声道的分段结果。Windows 的 PCM16 和 PCM24 测试将最后较短的区间也与导出 WAV 的独立测量值进行比对。单次响应最多包含 256 个区间。

<a id="ゲインプランの適用結果を保存前に測る"></a>
## 保存前测量增益计划的结果

CLI 和 MCP 可以运行增益计划，在不创建 WAV 的情况下返回各声道处理前后的峰值和 RMS。Windows 上两者结果一致，并且与 PCM16 和 PCM24 输出的实际样本一致，包括舍入和削波。

<a id="mcpでゲインプランを事前検査する"></a>
## 通过 MCP 预检增益计划

CLI 和 MCP 新增增益计划预检。它读取源 PCM 并验证计划，返回输入规格与最后一个事件完成的边界。Windows 上两个途径的结果一致，渐变超出末尾时会拒绝并且不生成输出。

<a id="フレーム単位のゲインプランをmcpからレンダーする"></a>
## 通过 MCP 渲染逐帧增益计划

Portable DSP 的增益计划现在可通过 MCP 传入。在 Windows 上，从第 1 帧开始的两帧渐变，在 MCP 每块 1 帧和 CLI 每块 3 帧时生成了相同的 WAV。长度不符、渐变超出文件末尾或帧位置为小数时，操作会拒绝且不生成输出。

<a id="配布用の再現試験で曲線チェックサムを必須にする"></a>
## 发行重放测试要求曲线校验值

侧链比较现在可要求每份带曲线的报告包含 SHA-256。工作流在各平台和跨平台比较中都启用此检查。默认比较仍可验证较早的记录。

<a id="保存した測定レポートで曲線も照合する"></a>
## 在已保存的测量报告中核对曲线

带曲线的侧链测量报告现在保存曲线的 SHA-256。单独更改已保存的事件会在重新渲染前被拒绝。使用没有曲线校验值的旧报告，仍复现了 Linux 和 Windows 的全部 58 个记录。

<a id="測定レポートの入力wavをレンダーにも引き継ぐ"></a>
## 将测量输入的 WAV 标识传给渲染器

侧链测量客户端现在会将主输入和检测 WAV 的校验值交给渲染器。Windows 上的 MCP 测试在渲染前替换检测 WAV。固定设置和曲线测量均拒绝变更，且没有发布 WAV。

<a id="固定サイドチェインの入力をレンダー前に検査する"></a>
## 渲染前检查固定侧链输入

固定侧链的 CLI 和 MCP 新增只读预检。它检查 PCM、采样率和帧数是否匹配，并返回两个 WAV 的校验值。在 Windows 上，CLI 和 MCP 的检查结果一致，拒绝了不同采样率的检测 WAV，也确认了渲染器可以使用返回的标识。

<a id="固定設定のサイドチェインでも入力wavを照合する"></a>
## 固定侧链压缩也会核对输入 WAV

固定侧链压缩现在可通过 CLI 和 MCP 接收已检查的 WAV 标识。在 Windows 上，两者的输出一致，并拒绝了检测 WAV 标识不符的请求。固定和曲线重放均保留了已保存的输出，并复现了 Linux 和 Windows 的全部 58 个记录。

<a id="保存済みの検出wavを再レンダー時にも照合する"></a>
## 重新渲染时再次核对已保存的检测 WAV

复现侧链曲线时，渲染器也会接收已保存的输入 WAV 校验值。在 Windows 上，验证后替换检测 WAV 会阻止重新渲染，并保留原有输出。使用独立构建的 Windows 库重新渲染 Linux 和 Windows 的留存记录，全部 58 个输出均一致。

<a id="事前検査のチェックサムをレンダー時に照合する"></a>
## 渲染时核对预检的校验值

CLI 和 MCP 侧链曲线渲染现在可接收预检返回的输入标识。Windows 上已核对的输入可正常渲染，修改 PCM 或曲线会被拒绝且不发布输出。测试在渲染过程中修改检测 WAV，同样未发布输出。

<a id="事前検査で入力wavと曲線のsha-256を取得する"></a>
## 在预检中获取输入 WAV 和曲线的 SHA-256

CLI 和 MCP 曲线检查可返回 WAV 的名称、字节数和 SHA-256，以及原始事件列表的 SHA-256。Windows 测试中，两种入口的哈希均与独立计算一致。JSON 格式变化不改变哈希，修改事件或 WAV 会改变对应哈希。检查过程中 WAV 发生变化时会拒绝返回结果。

<a id="レンダー前に統合後のサイドチェイン曲線を取得する"></a>
## 在渲染前获取合并后的侧链曲线

只读侧链检查可以按需返回同帧变更合并后的 JSON，保留原有 dB 值与省略的参数，每个变化帧仅有一条记录。在 Windows 上验证了 CLI 和 MCP，并将 MCP 返回的曲线再次渲染，输出 WAV 与原始曲线一致。

<a id="レンダー前にwavとサイドチェイン曲線を検査する"></a>
## 渲染前核对 WAV 输入与侧链曲线

CLI 和 MCP 可在不创建 WAV 的情况下核对 PCM、采样率和长度是否一致，以及事件的范围与冲突。结果包含输入事件数和合并后的变更帧数。Windows 测试中，同帧两个事件计为一次变更，越界事件与采样率不匹配均被拒绝。

<a id="同じフレームの分割イベントをそのまま配布試験に残す"></a>
## 在分发测试中保留同帧独立事件

产物保留五个输入事件，包括共用帧号的独立条目，以及测量报告和 WAV。在 Windows 上，输出与合并曲线一致，另行构建的库按一帧和五帧分块也能重现。此前 Linux 与 Windows 的部分参数曲线产物在 54 次重新渲染中也全部一致。

<a id="同じフレームの異なるサイドチェイン変更をまとめて適用する"></a>
## 同时应用同一帧的不同侧链参数变更

阈值、压缩比和检测增益可以作为同一帧的独立事件，只要更改的参数不同。在 Windows 上，独立自动化轨道传入的事件与合并事件生成相同 WAV。同帧重复更改同一参数会被拒绝，测量报告保留输入事件数量。

<a id="省略形式と全項目を明示した曲線のwavを配布試験で照合する"></a>
## 在分发测试中比较部分参数曲线与完整曲线的 WAV

产物同时保存只填写变动参数的曲线、测量报告以及完整参数示例。Windows 上两个 WAV 一致；另行构建的库按一帧和五帧分块也重现了部分参数曲线的输出。此前 Linux 和 Windows 的检测增益曲线产物在 50 次重新渲染中全部一致。

<a id="サイドチェイン自動化で変更する項目だけを指定する"></a>
## 侧链自动化只需指定变动的参数

WAV 侧链自动化现在只需填写发生变化的阈值、压缩比或检测增益，省略的项目保持原值。在 Windows 上逐项改变参数的五帧用例，在 1、2、5 帧分块下与完整事件生成相同 WAV。CLI、MCP 和保存测量的重放也一致。

<a id="検出ゲイン曲線の5フレームを配布成果物に残す"></a>
## 在分发产物中保留五帧检测增益曲线

产物保存五帧 WAV、曲线与测量报告，覆盖紧凑 PCM24 立体声检测信号的增益切换、保持及恢复单位增益。另行构建的 Windows 库按一帧、两帧和五帧分块得到相同输出。此前 Linux 与 Windows 的固定增益分发产物也在 44 次重新渲染中全部一致。

<a id="サイドチェインの検出ゲインをフレーム単位で切り替える"></a>
## 按指定帧切换侧链检测增益

Portable DSP 的 WAV 侧链自动化事件现在可以设置检测增益。增益在处理指定帧前切换，事件省略增益时保持上一值。在 Windows 上使用紧凑 PCM24 立体声检测信号，验证了衰减、保持、放大和恢复单位增益在 1、2、3、5 帧分块下均一致，CLI 和 MCP 的输出也一致。

<a id="検出ゲインの減衰と増幅を配布成果物に残す"></a>
## 在分发产物中保留检测信号衰减与放大

分发测试保存含自动化的 PCM16 检测信号衰减结果，以及右声道满幅的紧凑 PCM24 检测信号放大结果。在 Windows 上，同一个 PCM16 主信号帧的左声道样本分别为 3444 和 5793。另行构建的库按一帧及三帧分块重放时，两种 WAV 均一致。

<a id="wavを保ったままサイドチェイン検出ゲインを指定する"></a>
## 保留 WAV 并调节侧链检测增益

独立的 Portable DSP CLI 和 MCP 支持设置外部检测信号的增益。Windows 上将检测振幅减半后，固定设置下对应输出样本由 8192 变为 11585，CLI 和 MCP 的 WAV 一致。紧凑 PCM24 检测增益提升未发生削波，含阈值与压缩比自动化的测量报告也重放一致。两个输入 WAV 均保持原样。

<a id="保存済みサイドチェイン試験を全種類再レンダーする"></a>
## 重新渲染全部已保存的侧链测试

另行构建的 Portable DSP 库重新渲染检测声道切换、固定和自动化 PCM16，以及 8,201 帧的 PCM24。36 次渲染均与在 GitHub 保存的 Linux 和 Windows WAV 一致，较早的 Linux 产物也通过了 6 次重放。WAV 保持原样时，只修改报告中的补偿增益也能在 PCM16 和 PCM24 中被检测出来。

<a id="githubのlinuxとwindowsの成果物を別ライブラリで再レンダーする"></a>
## 用另一套库重放 GitHub 上的 Linux 和 Windows 产物

下载了 GitHub Actions 运行 48052845790 的 Linux 和 Windows 产物，并核对 ZIP 的 SHA-256 和生成提交。每个平台均核对了四种输出与五份保存的重放记录。另行构建的 Windows 库共重新渲染 24 次，按一帧、两帧和三帧分块时，输出均与保存的 WAV 逐字节一致。macOS 结果和三平台 CI 比较仍待验证。

<a id="別にビルドしたライブラリで検出チャンネル切り替えを再レンダーする"></a>
## 用单独构建的库重新渲染检测声道切换

四种保存的检测用例现在可用不同于原生成库的 Portable DSP 库重新渲染。Windows 上的独立构建按一帧、两帧和三帧分块，共 12 次重放均与保存的 WAV 一致。即使 WAV 未变，重放也拒绝了报告中被修改的阈值。GitHub 上的三平台产物重放仍待验证。

<a id="検出チャンネル切り替えのwavを成果物から照合する"></a>
## 核对分发产物中的检测声道切换 WAV

分发测试保留立体声和单声道检测 WAV、固定设置和自动化的输出及测量报告，以及库的重放记录。Windows 上核对了四个保存的输出和五份重放记录，并检测到单声道检测输出 WAV 被修改。现有的切换测试也通过了 Linux CI。新的三平台产物比较和正式发布仍待进行。

<a id="検出チャンネルの切り替えと同じフレームで設定を変える"></a>
## 在检测声道切换帧改变压缩设置

新增 WAV 测试，在检测峰值从右声道迁移到左声道的同一帧改变阈值和压缩比。Windows 上，等效的立体声与单声道检测信号产生相同输出，事件帧的左声道峰值从 0.25 降至 0.0625。使用一帧、两帧和三帧处理块的结果一致。正式发布继续暂缓。

<a id="linuxとwindowsの再レンダー記録6件を照合する"></a>
## 核对 Linux 与 Windows 的六份重放记录

从 GitHub Actions 下载 Linux 和 Windows 构件，并对照保存文件核对各自的三份重放记录。两者使用同一个 Git 提交，库标识与各自的记录一致。固定设置的 PCM16、自动化 PCM16 和自动化 PCM24 输出 WAV 在两平台间逐字节一致。macOS 结果尚待确认。正式发布继续暂缓。

<a id="ステレオ検出信号の左右を切り替えて同じゲインを確認する"></a>
## 在脉冲切换声道时验证立体声检测联动

新增分发测试，在紧凑 PCM24 立体声检测信号中将满幅脉冲从右移到左。Windows 上完整输出 WAV 与具有相同峰值的单声道检测信号以及不同块长的重放一致。正式发布继续暂缓。

<a id="ライブラリ照合を含む再レンダー結果をci成果物に残す"></a>
## 在 CI 构件中保存已核对库的重放结果

CI 侧链构件保留三项重放结果，供事后核对库标识、块长和输出 WAV。Windows 实际生成的三项记录通过检查，改动或缺失的记录被拒绝。正式发布继续暂缓。

<a id="再レンダーに使うライブラリを測定時の記録と照合する"></a>
## 将重放库与记录的指纹核对

新增选项，可在重新渲染保存的报告之前核对库文件的字节数和 SHA-256。Windows 上改名后的相同 DLL 成功复现了三份测量。验证器在加载前拒绝了大小相同但改动一个字节的 DLL。正式发布继续暂缓。

<a id="サイドチェイン検証に使用したコミットとバイナリを記録する"></a>
## 记录侧链验证使用的提交和二进制文件

CI 侧链构件现在记录 Git 提交、操作系统、CPU 架构和两个原生二进制文件的 SHA-256。Windows 实际文件的独立哈希检查一致，核对拒绝了不同提交、重复平台和无效标识。正式发布继续暂缓。

<a id="長いpcm24サイドチェイン測定も環境間で照合する"></a>
## 跨平台核对较长的 PCM24 侧链测量

CI 保存 8,201 帧 PCM24 测量的输入、检测和输出 WAV、六个事件的曲线，以及块长为 257 和 4,096 帧的重放记录，用于平台间核对。Windows 上两次独立运行一致。核对拒绝了改动后的重放摘要和缺失的测量数据。正式发布继续暂缓。

<a id="ブロック長を変えてサイドチェインの再レンダーを照合する"></a>
## 用不同块长度核对侧链重放

新增选项可用不同处理块长度重放保存的报告。Windows 上对 8,201 帧 PCM24 使用每块 257 和 4,096 帧，并在两种块边界及最后一帧安排变更，输出完全一致。正式发布继续暂缓。

<a id="保存した設定からサイドチェインwavを再生成して照合する"></a>
## 按保存的设置重新生成并核对侧链 WAV

新增选项，可在临时目录中按保存的设置和曲线重新渲染，与保存的输出逐字节核对。Windows 上准确复现了 Linux 和 Windows CI 报告中的四份输出，并拒绝了自动化事件偏移一帧的报告。正式发布继续暂缓。

<a id="検出用wavと書き出し情報もオフラインで照合する"></a>
## 离线核对检测用 WAV 与渲染元数据

离线侧链比较现在核对检测用 WAV 的采样率、帧数和 PCM 格式，也检查渲染流的元数据。Windows 实测验证了 24-in-32 PCM 检测音频，即使检测文件哈希与报告相符，也拒绝了不正确的采样率、长度或填充位。正式发布继续暂缓。

<a id="2種類のpcm24で複数区間の測定を配布試験に加える"></a>
## 在两种 PCM24 布局中测试多个测量窗口

新增分发测试从紧凑存储的 PCM24 和 24-in-32 PCM 渲染相同的 8,201 帧，并离线核对两个 4,100 帧的窗口和最后一帧。Windows 上两份输出 WAV 逐字节一致，验证器拒绝了改动 RMS 和缺失最后一帧的报告。正式发布继续暂缓。

<a id="保存済みレポートのピークとrmsをオフラインで照合する"></a>
## 离线核对已保存报告的峰值与 RMS

侧链验证示例现在可以从 WAV 重新计算各窗口的峰值、RMS 与处理前后的差值。Windows 原生实测覆盖 PCM16、紧凑存储的 PCM24 和 24-in-32 PCM，并拒绝了 RMS 差值被改动的报告。正式发布继续暂缓。

<a id="linuxとwindowsのサイドチェイン測定結果を照合する"></a>
## 核对 Linux 与 Windows 的侧链测量结果

从 GitHub Actions 下载 Linux 和 Windows 的测量文件，并从 PCM16 重新计算保存的峰值与 RMS。固定设置与自动化处理的每个采样以及完整输出 WAV 字节均一致。macOS 结果尚待确认。正式发布继续暂缓。

<a id="環境別のサイドチェイン測定をpcmから再計算する"></a>
## 从 PCM 重新计算各平台的侧链测量

新增 CI 作业汇总 Linux、Windows 和 macOS 的保存报告与 WAV，从 PCM16 重新计算每帧的峰值和 RMS。Windows 上两次独立测量逐样本一致。验证检测到了篡改的 RMS 数值以及输出中一个采样值的差异。三个平台的在线验证结果尚待确认。正式发布继续暂缓。

<a id="サイドチェイン測定のレポートとwavをciに保存する"></a>
## 在 CI 中保留侧链测量报告与 WAV

SDK 分发 CI 将保留固定设置及自动化测量报告、两个输入 WAV、两个输出 WAV 和曲线计划。Windows 上的实际运行生成了七个文件，并在保留位置重新核对了两份报告。此更改对应的 GitHub Actions 构件尚待确认。正式发布继续暂缓。

<a id="同じ3フレームでサイドチェイン測定を再現する"></a>
## 用相同的三帧复现侧链测量

新增示例可生成三帧立体声 WAV、单声道检测 WAV，以及在帧 1 改变设置的 JSON 计划。Windows 上通过独立的 MCP 连接测量固定设置和自动化渲染，并离线核对三个保存的 WAV。重新生成的输入与计划逐字节一致。正式发布继续暂缓。

<a id="windowsのファイル変更試験を再現可能にする"></a>
## 使 Windows 上的 WAV 变更测试可复现

GitHub Actions 的 Windows 环境中，快速等长覆盖保留了时间戳，导致预期立即发现变更的测试失败。渲染阶段的用例现在改变文件长度。测量阶段仍通过哈希核对等长改动。三个用例均在 Windows 上连续通过十次。 [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48035589095/job/147371405548)

<a id="サイドチェイン測定のwavを保存後に照合する"></a>
## 核对已保存的侧链测量所用的 WAV

新增仅使用 Python 标准库的示例，将保存的测量 JSON 与三个 WAV 核对。在 Windows 上成功核对复制到另一目录的文件，并拒绝了等长的检测文件改动、无效路径、不匹配的输出名称和重复 JSON 键。下一步在 SDK 分发 CI 中确认同样的核对。正式发布继续暂缓。

<a id="サイドチェイン測定で使ったwavを後から確認する"></a>
## 识别侧链测量使用的 WAV 文件

报告记录处理用、检测用和输出 WAV 的 SHA-256 与字节数。Windows 上的独立检查确认了三个文件，三个变更测试均拒绝返回报告。范围更广的本地测试超时。下一步检查 CI，并添加保存报告的离线验证示例。正式发布继续暂缓。

<a id="サイドチェイン処理の前後を別のmcp接続で測る"></a>
## 通过第二个 MCP 连接测量侧链处理前后的音频

指定检测 WAV 和曲线计划进行渲染，再对齐帧区间比较处理对象的峰值和 RMS。

<a id="ローカルmcpでwavのサイドチェインを使う"></a>
## 通过本地 MCP 使用 WAV 侧链压缩

在兼容的库上发布固定设置和自动化工具。验证处理用与检测用 WAV 的文件名，并生成与 CLI 相同的音频。

<a id="サイドチェインの設定変更をwavに適用する"></a>
## 将侧链设置变更应用于 WAV 文件

处理器在输入 WAV 指定的帧应用变更，不同块长下输出音频一致。变更位置超出输入范围时不会写出目标文件。

<a id="pythonでサイドチェインの設定を変更する"></a>
## 通过 Python 修改侧链曲线

使用带样本位置的事件修改阈值和压缩比。也支持在旧版 DLL 上执行不含事件的侧链处理。

<a id="c-apiからサイドチェインの設定を変更する"></a>
## 通过 C API 修改侧链设置

创建时预留事件内存，在指定样本位置修改阈值和压缩比。处理失败时保留此前的设置与输出。

<a id="単体cでサイドチェインの設定を変更する"></a>
## 在独立 C++ 示例中修改侧链曲线

新示例在首个处理块的第二个样本处修改阈值和压缩比，并演示下一个处理块如何保留这些设置。

<a id="macosで他のosのサイドチェインを再生する"></a>
## 在 macOS 上重放其他操作系统保存的侧链工程

在发行验证的 macOS CLAP 宿主中重新打开 Linux 和 Windows 保存的 OSTFP。分别以三个操作系统为重放目标，比对两种采样率。

同一次 GitHub Actions 运行在 44.1 kHz 和 48 kHz 下验证了三个操作系统间的全部六个方向。12 种重放组合的 8 个已保存变更与立体声 PCM 均一致。 [三个操作系统上的重放结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

<a id="windowsで他のosのサイドチェインを再生する"></a>
## 在 Windows 上重放其他操作系统保存的侧链工程

在发行验证的 Windows CLAP 宿主中重新打开 Linux 和 macOS 保存的 OSTFP，并保留两种采样率的验证日志。

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## 严格检查侧链重放证据中的事件位置

检查事件帧的类型、顺序和范围，并拒绝在数值字段中使用布尔值的证据。
