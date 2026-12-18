<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-016.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-016.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-016.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-016.md)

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

[全部记录](PROGRESS.md) · 1501–1600

<a id="ゲイン処理でクリップした件数を出力wavの端点件数と比較する"></a>
## 比较增益削波次数和输出 WAV 端点次数

从 `d373ee51` 开始，四语言指南用 MCP 串联分析、增益和重新分析。输入有 1 个端点样本，输出有 3 个，处理时实际削波 2 个。样本 16,384 经此增益恰到正端点 32,767。Windows 独立 MCP 与指南示例核对了 PCM、计数和原文件保留。 [检查增益前后](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

`ff87d287` 的 Ubuntu CI 通过连续试验。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 比较左右同一时刻的样本。相同、反极性、内积为零、单侧静音和空范围的归一化内积参考位于 `artifacts/wav-stereo-similarity-reference-03yu1ryl/reference.json`。后两种比值未定义，返回 `null`。外部 AI 未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47291002192/job/144899122343)

<a id="wavでpcm16の端点に達したサンプルを数える"></a>
## 统计 WAV 中到达 PCM16 端点的样本

从 `61f24589` 开始，`--include-pcm16-limits` 为分析增加端点计数。JSON 与 MCP 通过 `includePcm16Limits` 在各通道 `pcm16Limits` 中返回 −32,768 和 32,767 的次数。计数覆盖选区，独立于峰值窗口。 [四语言指南](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

Windows 核对全 4,103 帧、从 4,094 起 9 帧和空范围，保留输入。两个 CTest、MCP、四语言 JSON 示例及生成检查均通过。下一步确认 Ubuntu CI，并在 `test_wav_gain_mcp.py` 核对增益前后，分别显示端点次数和实际削波次数。外部 AI 未验证，正式发布暂缓。

<a id="極性反転からモノラル化へつなぐ"></a>
## 将极性反转接到单声道转换

从 `8c5f0d2c` 开始，MCP 把相同的三帧左右声道仅右侧反转，再混为单声道。Windows 得到 PCM `[0, -1, 0]` 和峰值 `1/32768`，输入保留。饱和帧的均值 −0.5 舍入为 −1。四语言指南加入步骤和数值例，生成检查通过。 [验证反转后的相消](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

`33c14294` 的 Ubuntu CI 通过连续处理。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 分通道计数 PCM16 端点。端点不能证明过去是否发生过削波。全 4,103 帧、从 4,094 起 9 帧及空范围的参考位于 `artifacts/wav-pcm16-limits-reference-m39z52eb/reference.json`。外部 AI 未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47286721622/job/144885049691)

<a id="ローカルjsonとmcpでwavの極性を反転する"></a>
## 通过本地 JSON 和 MCP 反转 WAV 极性

从 `d8692fe2` 开始，JSON 提供 `describe_polarity` 与 `invertPolarity`，MCP 提供 `portable_dsp_wav_invert_polarity`。可选择通道，返回不同文件名及饱和次数。Windows 两个 CTest 和 MCP 通过。运行四语言指南的 JSON 后，只有右通道反转，饱和 1 次。Ubuntu 原生 CI 通过。 [四语言指南](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [原生 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47285682626/job/144881692759)

下一步检查适配器 Ubuntu CI，并在 `test_wav_gain_mcp.py` 连接单侧反转与单声道转换，验证同波形抵消与 PCM16 上限。外部 AI 客户端未验证，正式发布暂缓。

<a id="独立cliでwavの極性を反転する"></a>
## 用独立 CLI 反转 WAV 极性

从 `7ced3a55` 开始，`--invert-polarity` 与 `--describe-polarity` 输出新 WAV，可反转单声道或立体声全部通道，也可选一侧。−32,768 反转后饱和至 32,767，并计数。 [四语言指南](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Windows 左、右与双通道的 4,103 帧均匹配参考，饱和数为 821、821、1,642。覆盖单声道、空输入和拒绝覆盖的两个 CTest、MCP 回归和四语言生成均通过。下一步验证 Ubuntu，并将 `--describe-polarity` 接入 JSON 与 MCP。正式发布暂缓。

<a id="mcpで無音追加後に元の音声を取り出す"></a>
## 通过 MCP 在添加静音后恢复原音频

从 `2c46aa2c` 开始，四语言指南将填充返回的文件名与帧信息传给提取。Windows 复现四个示例，PCM 和格式一致。独立 MCP 从填充后的 7 帧中从第 2 帧恢复原始 4 帧。 [串联静音填充和提取](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

`187165a1` 的 Ubuntu CI 通过 MCP 连续处理。使用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284807292/job/144878797329)

下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 实现 PCM16 极性反转。左、右、双通道反转的 4,103 帧参考与反转 −32,768 时的饱和计数记录在 `artifacts/wav-polarity-reference-f21fd9yh/reference.json`。

<a id="ローカルjsonとmcpでwavに無音を追加する"></a>
## 通过本地 JSON 和 MCP 添加 WAV 静音

从 `5f9eb8ea` 开始，JSON 提供 `describe_padding` 与 `padSilence`，MCP 提供 `portable_dsp_wav_pad_silence`。Windows 验证前后长度、空输入、RIFF 上限和拒绝覆盖。用返回的起始位置及原帧数提取可以恢复逐字节一致的 PCM。四语言指南新增调用并保留布局图。 [为 WAV 添加静音](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

`2c46aa2c` 的 Ubuntu CI 通过 CTest 与 MCP stdio。Windows 的四语言示例与 12,308 帧参考 PCM 一致。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284416370/job/144877538426)

<a id="独立cliでwavの先頭と末尾に無音を追加する"></a>
## 用独立 CLI 给 WAV 首尾添加静音

从 `0f612f51` 开始，`--pad-silence` 与 `--describe-padding` 在单声道或立体声 PCM16 前后添加指定的静音帧，原 PCM 保持不变。检查输出头部上限后创建新 WAV，返回前后新增数及原始帧数。 [四语言指南](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Windows 为 8,201 帧在头部加 7 帧、尾部加 4,100 帧，12,308 帧 PCM 匹配 `903a4761000afbf72b544e8047d7416ca49d2c53b189e4119a7ccec823c167ec`。参考位于 `artifacts/wav-padding-reference-swmsc4pf/reference.json`。两个 CTest、MCP 回归及四语言命令通过，`3c64d514` 的 Ubuntu 单体任务也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47283029222/job/144872977689)

<a id="ローカルjsonとmcpでpcm16-wavを逆再生用に書き出す"></a>
## 通过本地 JSON 和 MCP 反向输出 PCM16 WAV

从 `b51f034a` 开始，JSON 提供 `describe_reverse` 与 `reverse`，MCP 提供 `portable_dsp_wav_reverse`。Windows 中单声道、立体声及零帧文件反转两次后恢复原字节。拒绝目录外输入输出及覆盖。四语言指南新增 JSON 调用并保留帧反转图。 [反向输出 WAV](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

`0f612f51` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 运行四语言示例，与 8,201 帧参考 PCM 一致。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47282603822/job/144871574900)

<a id="独立cliでpcm16-wavを逆再生用に書き出す"></a>
## 用独立 CLI 反向输出 PCM16 WAV

从 `30a598d9` 开始，`--reverse` 与 `--describe-reverse` 从末尾逐块读取，并反转各块内的帧顺序。新 WAV 保留样本值、通道顺序、采样率和帧数。 [四语言指南](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Windows 处理 8,201 帧立体声，与参考 PCM SHA-256 `effc17f239e4e95c8a17753480303e0a59566de21f1bc2b6fffae01044ac49b8` 一致。参考位于 `artifacts/wav-reverse-reference-k8hwg55f/reference.json`。两个 CTest、MCP 回归及四语言命令通过，`8c8047e3` 的 Ubuntu 单体任务也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281968339/job/144869478126)

<a id="ローカルjsonとmcpでpcm16-wavを再生順につなぐ"></a>
## 通过本地 JSON 和 MCP 按播放顺序拼接 PCM16 WAV

从 `9a6ed3f7` 开始，JSON 提供 `describe_concatenation` 与 `concatenate`，MCP 提供 `portable_dsp_wav_concatenate`。Windows CTest 和 stdio 核对了传递提取结果、两种输入顺序、连接帧数和空输入。四语言指南新增 JSON，并保留 CLI 帧示意图。 [拼接 WAV](../sdk/portable-dsp/README.md#append-one-wav-after-another)

`30a598d9` 的 Ubuntu CI 通过 CTest 与 MCP stdio。Windows 的四语言 JSON 示例与 4,103 帧参考 PCM 一致。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281558455/job/144868152828)

<a id="独立cliでpcm16-wavを再生順につなぐ"></a>
## 用独立 CLI 按播放顺序拼接 PCM16 WAV

从 `c039d600` 开始，`--concatenate` 与 `--describe-concatenation` 按指定顺序拼接采样率和通道数一致的 WAV。两段 PCM 原样复制，第一段帧数就是连接点。 [四语言指南](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Windows 将 4,097 帧与 6 帧连接成 4,103 帧，匹配参考 PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb`。两个 CTest、MCP 回归和指南命令通过。参考位于 `artifacts/wav-concat-reference-j8w_94tu/reference.json`；`8e437fc3` 的 Ubuntu 单体任务也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280566756/job/144864865893)

<a id="mcpでステレオwavを左右に分けて再結合する"></a>
## 用 MCP 分离并重组立体声 WAV

从 `7e06c87b` 开始，四语言指南分离左右通道，再根据返回的通道标签和文件名构造组合请求。Windows 执行各示例并确认 PCM 与音频格式一致。独立 MCP 也确认交换输入顺序会交换左右通道。 [复现分离与组合](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

`c039d600` 的 Ubuntu CI 通过 MCP 测试。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280167336/job/144863541310)

<a id="ローカルjsonとmcpでモノラルwav-2本をステレオに組み立てる"></a>
## 通过本地 JSON 和 MCP 将两个单声道 WAV 组合成立体声

从 `d33374d0` 开始，JSON 提供 `describe_stereo_join` 和 `joinStereo`，MCP 提供 `portable_dsp_wav_join_stereo`。Windows CTest 与 MCP stdio 确认两个输入均须位于音频目录，并拒绝不匹配及覆盖。分离再组合恢复原始 PCM。四语言指南新增调用示例并保留左右布局图。 [组合两个单声道 WAV](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

`f946352b` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 运行了四语言 JSON 示例。独立 JSON 将 4,103 帧分离再组合，与参考 PCM 一致。报告：`artifacts/wav-stereo-join-reference-oc47vdrm/round-trip-qbbqdmqx/report.json`。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279567967/job/144861562380)

<a id="独立cliでモノラルwav-2本をステレオに組み立てる"></a>
## 用独立 CLI 将两个单声道 WAV 组合为立体声

从 `245a1b80` 开始，`--join-stereo` 与 `--describe-stereo-join` 接受采样率和帧数一致的两个 PCM16 WAV，第一个写入新文件的左声道，第二个写入右声道。 [四语言指南](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Windows 的 4,103 帧与参考 PCM 标识 `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb` 一致。还验证了采样率和长度不匹配、RIFF 头上限以及拒绝覆盖。两个 CTest、MCP 回归和四语言生成通过，`d33374d0` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279204269/job/144860367378)

<a id="ローカルjsonとmcpでステレオwavの片側を取り出す"></a>
## 通过本地 JSON 与 MCP 导出立体声的单侧通道

从 `9ce5bdb1` 开始，JSON 提供 `describe_channel_selection` 与 `selectChannel`，MCP 提供 `portable_dsp_wav_select_channel`。Windows CTest 和 stdio 核对左右输出 PCM、所选通道、峰值及拒绝无效选择。四语言指南保留原图并增加 JSON 示例。 [导出单侧通道](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

`e2940919` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 运行四语言指南的 JSON 并核对参考 PCM。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47278283334/job/144857301509)

将左右单声道逐样本交错后，4,103 帧参考与原始立体声 PCM 一致。采样率或长度不同的输入位于 `artifacts/wav-stereo-join-reference-oc47vdrm/`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 实现立体声组合并核对 `reference.json` 的 PCM SHA-256。

<a id="独立cliでステレオwavの片側を取り出す"></a>
## 用独立 CLI 导出立体声 WAV 的单侧通道

从 `39c26a52` 开始，`--select-channel` 与 `--describe-channel-selection` 将左或右侧 PCM16 复制到单声道 WAV，并返回所选通道与输出峰值。 [四语言指南](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Windows 的左右各 4,103 帧与独立参考逐字节一致。两个 CTest、MCP 回归和四语言生成通过，`9ce5bdb1` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277957826/job/144856239489)

<a id="mcpでトリム後にフェードをかけて元の位置を記録する"></a>
## 用 MCP 对修剪后的片段淡变并保留源位置

从 `20358b32` 开始，四语言指南将修剪输出交给淡变，并由客户端记录原始起始帧。Windows 运行各示例后，输出对应源帧 2 至 6 的 5 帧 PCM 一致。独立 MCP 还拒绝了超出修剪后长度的淡变。 [复现连续处理](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

`594079b4` 的 Ubuntu CI 通过 MCP 连续测试。本地 JSON 的独立结果位于 `artifacts/trim-fade-reference-z_jw0ngg/report.json`。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277316857/job/144854116456)

从 4,103 帧立体声提取左右参考 PCM，SHA-256 和处理边界样本位于 `artifacts/wav-channel-reference-2dk1_0mj/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 加入将指定通道写到单声道 WAV 的处理。

<a id="ローカルjsonとmcpでwavの先頭と末尾を切り詰める"></a>
## 通过本地 JSON 与 MCP 修剪 WAV 两端

从 `89659873` 开始，JSON 提供 `describe_trim` 和 `trim`，MCP 提供 `portable_dsp_wav_trim`。返回输出名、原 WAV 的起始帧和前后帧数。Windows 确认了参考 PCM 一致和拒绝覆盖。独立 MCP 分析零帧 WAV，两个通道的峰值及 RMS 均为零。现有图仍适用于相同阈值和范围选择，继续保留在四语言指南中。 [修剪 WAV 两端](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

`20358b32` 的 Ubuntu CI 通过 CTest 和 MCP stdio。Windows 直接运行四语言指南的 JSON，与参考 PCM 一致。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276885711/job/144852689992)

<a id="独立cliでwavの先頭と末尾を切り詰める"></a>
## 使用独立 CLI 修剪 WAV 两端的低电平内容

从 `9aaabb51` 开始，`--trim` 和 `--describe-trim` 找到任一通道超过阈值的首尾帧，并将两者之间的 PCM 原样复制到新 WAV。若所有帧均不超过阈值，则生成零帧文件。输出返回原始帧数和保留区间的起始帧。 [四语言指南](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Windows 修剪 8,195 帧立体声素材，从第 4,095 帧起保留 3 帧，与参考 PCM 逐字节一致。参考见 `artifacts/wav-trim-reference-vithhg9i/reference.json`。两个 CTest、MCP 回归和四语言命令通过，`27670061` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276168674/job/144850331300)

<a id="ローカルjsonとmcpでwavのdcオフセットを補正する"></a>
## 通过本地 JSON 与 MCP 校正 WAV 直流偏移

从 `08a3ba74` 开始，JSON 提供 `describe_dc_removal` 和 `removeDcOffset`，MCP 提供 `portable_dsp_wav_remove_dc_offset`。按通道顺序返回前后偏移并汇总削波数。Windows 核对了单声道、立体声 PCM 和残留值、削波数及拒绝覆盖。独立 MCP 重新测量校正后的 WAV，与报告值一致。 [四语言指南](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

`9aaabb51` 的 Ubuntu CI 通过 CTest 与 MCP stdio。Windows 运行四语言指南的 JSON 并核对立体声参考 PCM。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47275765289/job/144849008712)

<a id="独立cliでwavのdcオフセットを補正する"></a>
## 用独立 CLI 校正 WAV 直流偏移

从 `469ef105` 开始，`--remove-dc-offset` 与 `--describe-dc-removal` 从每通道扣除平均值并舍入为整数 PCM16，再写入新 WAV。结果返回前后实测偏移和削波数。 [四语言指南](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Windows 与参考 PCM 逐字节一致。4 帧单声道校正后均值为零；4,100 帧立体声中 2,050 个样本削波，剩余偏移左约 −0.125008、右 0.125。参考位于 `artifacts/dc-removal-reference-ia21389v/reference.json`。两个 CTest、MCP 回归及四语言命令通过，`31e8ecfa` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274918951/job/144846234130)

<a id="ローカルjsonとmcpでwavのdcオフセットを測る"></a>
## 通过本地 JSON 与 MCP 测量 WAV 直流偏移

从 `0c081462` 开始，当可执行程序支持时，JSON 与 MCP 接受 `includeDcOffset`。为 true 时每通道增加 `dcOffsetLinear`。Windows 验证了正负值、空范围为零、拒绝无效类型及默认分析和峰值比较兼容性。运行四语言指南的 JSON 后，从第 4,094 帧起的 5 帧得到左右 0.175 和 −0.175。 [四语言指南](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

`469ef105` 的 Ubuntu CI 通过 CTest 和 MCP stdio。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274473088/job/144844762140)

<a id="独立cliでwavのdcオフセットを測る"></a>
## 用独立 CLI 测量 WAV 的直流偏移

从 `d630b290` 开始，`--inspect --include-dc-offset` 返回 PCM16 各通道带符号的平均振幅 `dcOffsetLinear`，可与范围选择和分段峰值合用。 [四语言指南](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Windows 核对 4,101 帧的全文件偏移左 `5129/32808`、右 `-769/4101`，以及从第 4,094 帧取 5 帧的左 `7/40`、右 `-7/40`。验证了空范围、PCM16 正负上限和默认 JSON。参考位于 `artifacts/dc-offset-reference-0c8z097e/reference.json`。两个 CTest、MCP 回归及四语言指南通过，`d64c1385` 的 Ubuntu `portable-dsp-standalone` 也通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273815411/job/144842598420)

<a id="mcpでモノラル変換したwavのレベルを測る"></a>
## 用 MCP 测量转为单声道后的 WAV 电平

从 `efdbc178` 开始，四语言指南将单声道输出文件名交给 MCP WAV 分析。Windows 运行各示例，前两帧峰值 0.25、后两帧静音、全文件 RMS 约 0.1768，均符合预期。独立 MCP 确认分析没有改变文件字节和音频目录的文件列表。 [复现步骤](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

`d630b290` 的 Ubuntu CI 通过独立 MCP 连续操作测试。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273340438/job/144841022205)

<a id="ローカルjsonとmcpからステレオwavをモノラルへ変換"></a>
## 通过本地 JSON 与 MCP 将立体声 WAV 转为单声道

从 `c97b2fc6` 开始，JSON 提供 `describe_downmix` 和 `downmix`，MCP 提供 `portable_dsp_wav_downmix`。在音频目录生成新单声道 WAV，返回输入输出通道数、文件名和峰值。Windows CTest 和 MCP stdio 验证了 PCM、架构、拒绝单声道输入和拒绝覆盖。 [四语言指南](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

`2b68fdb8` 的 Ubuntu CI 通过 CTest 和 stdio。Windows 直接执行了四语言指南的 JSON，与参考 PCM 一致。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272753160/job/144839067683)

本地 JSON 分析了 4,101 帧单声道转换结果，峰值 1.0、RMS 约 0.505，与独立计算一致。报告位于 `artifacts/downmix-reference-xs1if33m/downmix-inspect-iajnpboz/report.json`。

<a id="独立cliでステレオwavをモノラルへ変換"></a>
## 用独立 CLI 将立体声 WAV 转为单声道

从 `add0f74e` 开始，`--downmix` 和 `--describe-downmix` 对左右 PCM16 逐样本取平均，中间值向远离零的整数舍入。单声道新 WAV 保留采样率和帧数，结果返回实测峰值。 [四语言指南](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Windows 的 4,101 帧输出与独立参考 PCM SHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` 一致。验证了相消、正负上限、舍入、4,096 帧处理边界、空输入和拒绝覆盖。两个 CTest、MCP 回归与四语言生成通过；`c97b2fc6` 的 Ubuntu CI 也通过 `portable-dsp-standalone`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272414558/job/144837971231)

<a id="mcpでwavを切り出して両端にフェードをかける"></a>
## 通过 MCP 提取 WAV 片段并在首尾淡变

从 `a60b281f` 开始，四语言指南将提取结果文件名交给淡变调用。Windows 直接运行四个示例，从 8 帧输出预期的 6 帧。独立 MCP 验证了日文文件名、保留源 WAV 和提取文件，以及拒绝超过片段长度的淡变。 [复现 MCP 连续处理](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

`516b92c9` 的 Ubuntu CI 通过独立 MCP 测试。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。实际 AI 客户端未验证，正式发布暂缓。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47271694297/job/144835574115)

为立体声转单声道准备了 4,101 帧参考，覆盖中间值远离零舍入、通道相消和正负上限。PCM SHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` 记录在 `artifacts/downmix-reference-xs1if33m/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 实现 CLI 并核对参考值。

<a id="ローカルjsonとmcpからwavにフェードをかける"></a>
## 通过本地 JSON 和 MCP 对 WAV 淡入淡出

从 `df1e299b` 开始，JSON 提供 `describe_fade` 和 `fade`，MCP 提供 `portable_dsp_wav_fade`。在音频目录创建新 WAV 并返回文件名和实测峰值。Windows 的 CTest 和 stdio 验证 PCM、无效长度、重叠及保留已有文件。四语言指南增加了调用示例。 [WAV 淡变](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

`06053926` 的 Ubuntu CI 通过 CTest 与 MCP。Windows 另从 4,100 帧的第 4,090 帧起提取 10 帧，并对前 2 帧和后 3 帧淡变，全部 10 帧 PCM 一致。报告位于 `artifacts/fade-reference-n47jb99r/extract-fade-ji057ryn/report.json`。 [Ubuntu 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270993698/job/144833266296)

<a id="独立cliでwavの先頭末尾にフェードをかける"></a>
## 用独立 CLI 对 WAV 首尾淡变

从 `b2d96bf4` 开始，`--fade` 和 `--describe-fade` 对各通道应用共同的线性增益，帧数含增益 0 和 1 两端。零表示省略，一帧或重叠会在输出前拒绝。GainTimeline 与 GainSmoother 保留跨块状态。 [四语言指南](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Windows 比对了 4,100 帧立体声前 5 帧和后 9 帧的结果，参考 PCM SHA-256 为 `c0134d25f284a0cb9c2d8f2647fd574f1da55113fe3cdf69d8bd02f940c31fc6`。两个 CTest、MCP 回归和四语言生成通过，`df1e299b` 的 Ubuntu `portable-dsp-standalone` 也通过。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270610271/job/144832032975)

<a id="mcpでwavを正規化して前後を比較"></a>
## 通过 MCP 归一化 WAV 并比较前后

从 `ccd5cec9` 开始，四语言指南包含立体声示例生成及两次 MCP 调用。Windows 客户端用归一化结果的文件名比较，前两帧峰值左从 0.5 降至 0.25、右从 1 降至 0.5，后两帧保持静音。左右 RMS 均减半，比较不改变文件字节。 [复现对比](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

`bbe044fe` 的 Ubuntu CI 通过 MCP。Windows 复现了四语言指南的代码和 JSON。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。真实 AI 客户端未验证，正式发布暂缓。 [Ubuntu 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269892291/job/144829641221)

独立计算了 4,100 帧立体声前 5 帧和后 9 帧的线性淡变。PCM SHA-256 位于 `artifacts/fade-reference-n47jb99r/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 中实现，并核对首尾静音及 4,096 帧处理边界。

<a id="ローカルjsonとmcpからwavのピークを正規化"></a>
## 通过本地 JSON 和 MCP 归一化 WAV 峰值

从 `2138361b` 开始，JSON 提供 `describe_normalization`、`normalize`，MCP 提供 `portable_dsp_wav_normalize`。在配置目录中创建新 WAV，返回目标值、实测峰值和增益。Windows 两个 CTest 与独立 MCP stdio 验证单声道及立体声 PCM 精确一致、日文文件名、无效目标、拒绝目录外输出、保留已有文件。 [归一化 WAV 峰值](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

`42c08a2d` 的 Ubuntu CI 通过 `portable-dsp-standalone`。Windows 另用本地 JSON 处理 4,100 帧立体声，33 个窗口的最高峰值从 0.5 变为 0.75。结果见 `artifacts/portable-dsp-wav-inspection-reference/normalization-comparison-ymtt5d79/comparison.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269360855/job/144827882047)
<a id="wavのピークを指定値に正規化"></a>
## 将 WAV 归一化到目标峰值

从 `f50ab092` 开始，CLI `--normalize` 用所有通道的最大绝对样本计算共同增益，并输出实测峰值与削波数。Windows 将 0.5 调至 0.75 的 PCM SHA-256 与独立参考一致。检查了正负上限、零目标、静音或空输入、无效目标以及拒绝覆盖。两个 CTest、MCP 回归与四语言生成通过。 [归一化 WAV 峰值](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

`2138361b` 的 Ubuntu CI 通过包含归一化的 `portable-dsp-standalone`。用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 复测。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268750407)

<a id="ローカルjsonとmcpからwavを切り出す"></a>
## 通过本地 JSON 与 MCP 提取 WAV

从 `724b506d` 开始，可在配置的音频目录中提取 PCM16。Windows MCP 检查了架构、PCM 精确匹配、日文文件名、保留输入和禁止覆盖。本地 JSON 拒绝越界并拒绝目录外引用。两个 CTest、MCP 和四语言生成通过。 [提取 WAV 范围](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

下一步验证峰值归一化。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测，正式发布暂缓。

`0235f76d` 的 Ubuntu CI 通过 JSON 与 MCP 提取。将峰值从 0.5 调至 0.75 的 1.5 倍增益和独立计算的 PCM SHA-256 位于 `artifacts/portable-dsp-wav-inspection-reference/peak-normalization-reference.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268083147)

<a id="pcm16-wavの指定範囲を別のファイルに切り出す"></a>
## 将 PCM16 帧提取到新 WAV

从 `835ef34f` 开始，CLI `--extract` 将指定帧写入新 WAV。Windows 第 4095 至 4097 帧及样本 SHA-256 与独立 WAV 逐字节一致。验证了全部帧、末尾空范围、日文文件名、拒绝越界和拒绝覆盖。两个 CTest、MCP 回归和四语言生成通过。 [提取 WAV 范围](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

`724b506d` 的 Ubuntu CI 通过 CLI 提取与已有 MCP 回归。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267725240)

<a id="wavの解析範囲全体でrmsの変化を比較"></a>
## 比较 WAV 选定范围的 RMS 变化

从 `f4fe54df` 开始，CLI、JSON 与 MCP 的比较可以附带各通道 RMS。Windows 5 帧 0.5 倍增益与独立计算一致，RMS 差左约 −0.158113883、右约 −0.223606798。验证了分段峰值、默认格式、空范围为零、拒绝缺失 RMS 和输出架构。两个 CTest、MCP 与四语言指南通过。 [纳入 RMS 变化](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

下一步精确提取 PCM16。使用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测 MCP。正式发布暂缓。

`c5a40ee4` 的 Ubuntu CI 通过。第 4095 至 4097 帧的独立参考 WAV 和 SHA-256 位于 `artifacts/portable-dsp-wav-inspection-reference`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267074269)

<a id="ローカルjsonとmcpから2つのwavを直接比較"></a>
## 通过本地 JSON 和 MCP 直接比较两个 WAV

从 `b7394bca` 开始，配置目录中的文件可只读比较分段峰值。Windows 的本地 JSON 与 MCP 核对差值符号、输出架构、没有改动文件，以及拒绝目录外引用和不同采样率。两个独立 CTest、MCP 和四语言生成通过。 [直接比较文件](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

`d8ea1c50` 的 Ubuntu CI 通过 JSON 与独立 MCP 比较。5 帧的 RMS 参考位于 `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/rms-reference.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47266421503)

<a id="wav加工前後の区間ピーク差をjsonで取得"></a>
## 将 WAV 的分段峰值差导出为 JSON

从 `6b85e77d` 开始，独立示例输出每段前后峰值和差值。Windows 的独立 PCM 参考确认首段为 −0.25、−0.5，静音为零，交换输入后符号反转。验证了原文件保留、拒绝覆盖与不匹配、既有 SVG，两个 CTest、MCP 和四语言生成均通过。 [导出峰值差](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

`b7394bca` 的 Ubuntu CI 通过独立示例和 MCP。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47265999624)

<a id="wav加工前後のピークを同じ時間軸で比較"></a>
## 比较 WAV 处理前后的峰值

从 `5e909c15` 开始，预览可接受两个分析 JSON。Windows 核对应用增益 0.5 后 PCM 振幅减半，SVG 在同一帧坐标上的高度减半。采样率、通道、范围或窗宽不同会被拒绝。单输入显示、Chrome、两个 CTest、MCP 回归及四语言生成通过。 [比较波形图](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

下一步以 JSON 返回分段差值。用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 复测。外部 AI 和远程连接未验证，正式发布暂缓。

`824885fc` 的 Ubuntu CI 通过图形再生成和 MCP。独立计算的 PCM 峰值差保存于 `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/delta-reference.json`。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47264606338)

<a id="wavの区間ピークをsvgで表示"></a>
## 把 WAV 分段峰值绘制为 SVG

从 `cba34c23` 开始，独立 Python 样例从 JSON 按通道绘制柱形。Windows 的 2、2、1 帧分段对应宽度 200、200、100，高度对应峰值。还在 Chrome 验证了显示及重生成一致、空或无效输入和拒绝覆盖。两个 CTest、MCP 及四语言生成通过。 [绘制波形预览](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

下一步在同一时间轴显示处理前后。用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 复测。外部 AI 和远程连接未验证，正式发布暂缓。

`014be7be` 的 Ubuntu CI 通过再生成与 MCP。`artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200` 保存分析与 SVG，独立 PCM 读取确认增益 0.5 使所有 5 帧振幅减半。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47263603136)

<a id="wavの波形プレビュー向けに区間ピークを取得"></a>
## 获取波形预览的分段峰值

从 `bc90e027` 开始，分析返回每段起始位置、实际帧数和各通道峰值。Windows 核对第 4095 至 4099 帧的 2、2、1 分段，覆盖跨读取块、空范围、无效段长和 4096 段上限。两个 CTest、MCP 数值和错误及四语言指南通过。 [使用波形分段峰值](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

下一步绘制独立波形。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测 MCP。外部 AI 与远程连接未验证，正式发布暂缓。

`acdfd449` 的 Ubuntu CI 通过相关测试。`artifacts/portable-dsp-wav-inspection-reference/preview-layout-reference.json` 将 2、2、1 帧分配为总宽 500 中的 200、200、100。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47261930615)

<a id="wavの指定フレームだけを解析"></a>
## 只分析 WAV 的指定帧范围

从 `a2e67643` 开始，CLI、JSON 和 MCP 接受起始帧及长度。Windows 取 4,100 帧中从 4095 开始的 3 帧，峰值左 0.5、右 1.0，RMS 左 0.408248290463863、右 0.577350269189626，与参考一致。末尾零帧、越界、全文件分析和增益也已验证。两个独立测试、MCP 和四语言生成通过。 [选择分析范围](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

下一步是波形预览的分段峰值。使用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 和 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。外部 AI 与远程连接未验证，正式发布暂缓。

`cb7749a6` 的 Ubuntu CI 通过单体和 MCP。`artifacts/portable-dsp-wav-inspection-reference/envelope-reference.json` 保留从 4095 起 5 帧、按每段 2 帧划分的峰值参考。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47259809478)

<a id="wavの解析ゲイン結果にmcpの出力スキーマを追加"></a>
## 为 WAV 分析和增益添加 MCP 输出架构

从 `a3a4695f` 开始，MCP 工具列表发布分析和增益的成功结果架构。Windows 客户端核对实际响应，并验证拒绝越界测量值和结构错误的增益结果。下一步加入指定帧范围。

`3d72429d` 的 Ubuntu CI 通过单体及架构测试。`artifacts/portable-dsp-wav-inspection-reference` 的参考中，从 4095 帧起 3 帧的 RMS 为左约 0.408248290463863、右约 0.577350269189626。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258844690)

<a id="pcm16-wavのピークとrmsをclimcpで取得"></a>
## 通过 CLI 和 MCP 测量 PCM16 WAV 的峰值和 RMS

从 `d40854dd` 开始，CLI `--inspect`、本地 JSON `inspect` 与 MCP `portable_dsp_wav_inspect` 共享只读 PCM16 RIFF 读取和结果格式。48 kHz 立体声 4 帧得到峰值左 0.5、右 1.0，RMS 左 0.3535533905932738、右 0.5。Windows 的两个单体测试和独立 MCP 验证覆盖 4,100 帧处理边界、单声道、空与损坏输入、保留源文件及增益。四语言指南已更新。 [测量峰值和 RMS](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Ubuntu CI 的单体和 MCP 测试通过。用 `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测。外部 AI 与远程连接未验证，正式发布暂缓。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258511632)

<a id="ローカルmcpからportable-dspのwav処理を呼ぶ"></a>
## 通过本地 MCP 调用 Portable DSP 的 WAV 处理

从 `6cae72d7` 开始，独立 MCP 适配器公开 WAV 增益。MCP Python SDK 1.30.0（MIT）固定在独立环境，并复用本地工具的输入架构、处理和错误。Windows Python 3.12 的独立 JSON-RPC 客户端验证了 2025-11-25 初始化、工具发现、日文文件名、输出 PCM、结构化结果及拒绝覆盖、目录外引用和无效增益。也核对了 2 个独立示例和四语言指南。 [连接步骤](../sdk/portable-dsp/README.md#connect-a-local-mcp-client) · [官方 MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v1.30.0)

`12f82099` 的 Ubuntu CI 通过独立 MCP、单体 C++ 和 WAV 测试，也通过 Ubuntu CLAP 与 Windows 独立验证器。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47257646696)

下一步加入只读 PCM16 WAV 分析，分别验证各通道峰值与 RMS。用 `python -B examples/standalone/test_wav_gain_mcp.py <WAV executable>` 复测 MCP。外部 AI 应用连接、远程通信及真实 DAW 的 CLAP 重开仍待验证，正式发布暂缓。

本地 `artifacts/portable-dsp-wav-inspection-reference` 中创建了 48 kHz 立体声 4 帧样例。将 PCM16 除以 32768 后，预期峰值左 0.5、右 1.0，RMS 左 0.3535533905932738、右 0.5。

<a id="ローカルの外部ツールにwav処理を公開"></a>
## 向本地外部工具开放 WAV 处理

从 `25a9169c` 开始，本地适配器通过 UTF-8 JSON 接受能力发现与 WAV 处理。发现使用可执行程序实际支持的格式和增益范围生成输入架构。处理接受配置的音频目录内的文件名，返回新 WAV 文件名及结果或错误码。Windows Python 3.12 的 2 个独立测试核对了日文文件名、PCM、绝对及父路径、设备名、输入缺失和拒绝覆盖。四语言指南生成通过。 [本地 JSON 工具](../sdk/portable-dsp/README.md#use-the-local-json-tool)

`45bb6b4a` 的 Ubuntu CI 通过 4 个核心及 2 个独立示例测试，也拒绝了指向音频目录外 WAV 的符号链接。Ubuntu CLAP 和 Windows 独立验证通过。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47256689281)

下一步接入可选 MCP 标准输入输出适配器，并用独立客户端核对发现、执行与错误。回归命令为 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`。REST 和真实 DAW 的 CLAP 重开仍未验证，正式发布暂缓。

<a id="外部pythonプロセスからportable-dspのwav処理を呼ぶ"></a>
## 由外部 Python 进程调用 Portable DSP 的 WAV 处理

从 `4e58a6ee` 开始，Python 标准库示例用独立进程运行 WAV 工具，`--json-errors` 给出带版本的错误码。Windows 的两个安装库 CTest 通过，核对了发现、PCM、结果 JSON，以及无效增益、输入缺失、损坏 WAV、不支持的格式、拒绝覆盖和缺少可执行文件。四语言指南生成通过。 [外部 Python 客户端](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

`e6c30acd` 的 Ubuntu CI 通过 4 个核心和 2 个含外部 Python 客户端的独立示例测试。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47255804945/job/144782678416)

下一步以 `sdk/portable-dsp/examples/standalone/wav_gain_client.py` 为边界，向本地外部工具提供能力发现与执行。使用 `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` 回归验证。真实 DAW 的 CLAP 项目重开仍待隔离环境，正式发布暂缓。

<a id="portable-dspのwav処理とパラメーターを取得"></a>
## 查询 Portable DSP 的 WAV 处理和参数

从 `f9f2f4f2` 开始，`portable_dsp_wav_gain --describe` 返回操作名、契约和结果版本、支持的音频及通道数，以及增益的单位、数值表示和范围。Windows 通过 4 个核心测试及 2 个独立示例测试，参数上下限的输出样本与预期一致。下一步用外部调用者验证发现、执行与结构化错误。 [使用说明](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`6baf5a7e` 的 Ubuntu CI 也通过 4 个核心及 2 个独立示例测试。GCC 关于文件关闭函数属性的警告通过用 lambda 包装关闭操作修正。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254961970)

<a id="portable-dspでwavを加工する独立cli"></a>
## 用独立 Portable DSP CLI 加工 WAV 文件

从 `e64b6392` 开始，`portable_dsp_wav_gain` 使用已安装的 Portable DSP 读单声道或立体声 PCM16，应用线性增益，输出单独的 WAV 和 JSON。Windows Clang 23.1.6 通过 4 个核心测试和 2 个独立示例测试。Python 标准库核对了 4,100 帧立体声、JSON、单声道削波、奇数长度的辅助块、日文文件名、截断输入及拒绝覆盖。四语言指南生成通过。 [为 WAV 应用增益](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

`f9f2f4f2` 的 CI 通过 Ubuntu 单体与 CLAP 及 Windows CLAP 验证。MCP、REST、其他格式和真实 DAW 重新加载 CLAP 仍待验证。正式发布暂缓。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254671339)

<a id="clapの状態復元と処理中のオートメーションを検証"></a>
## 验证 CLAP 状态恢复与音频处理中的自动化

从 `643cc847` 开始，测试宿主在获取事件时暂停音频线程，由主线程恢复相同的增益 0.5。继续后，当前块应用自动化增益 0，下一块用恢复的 0.5。Windows 测试宿主、独立 `clap-validator` 0.4.1 的 CTest 和四语言指南生成检查通过。 [保存和恢复 CLAP 增益](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

针对 `244f418e` 的 CI 47252970247 通过 Ubuntu CLAP 与单体运行，以及 Windows 宿主与独立验证器。未更新修订的本地对照版本被拒绝。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47252970247)

隔离的 REAPER 7.86 在启动时扫描现有 VST3 超时，项目试验未开始。下一步是在干净环境验证 CLAP 增益保存、重新打开和 PCM 一致性。本地准备文件位于 `artifacts/reaper-786-test`。正式发布暂缓。

<a id="独立clap検証をwindows-ciに追加"></a>
## 将独立 CLAP 验证加入 Windows CI

从 `4b06c25b` 开始，可选 CTest 使用官方 `clap-validator` 0.4.1。Windows 核对发行 ZIP 的 SHA-256 并运行增益效果的 44 项，32 项通过、12 项不适用，无失败和警告。验证包括状态字节、短流读写及带样本位置的自动化。四语言指南与 Windows CI 使用同一发布物。真实 DAW 项目重新读取未验证，正式发布暂缓。 [运行独立 CLAP 验证](../sdk/portable-dsp/README.md#run-independent-clap-validation)

针对 `3642f390` 的运行 47247740907 通过 Windows 独立 CLAP、Ubuntu CLAP 以及不依赖 CLAP 的 Ubuntu 单体测试。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47247740907)

<a id="clapゲインの状態を保存して別インスタンスで復元"></a>
## 保存 CLAP 增益状态并在另一实例恢复

从 `5cc6de7f` 开始，通过 `clap.state` 保存和恢复增益，使用含标识和版本的 12 字节记录，支持流的多次短读写。Windows 验证了增益 0.5 的保存字节、在另一实例读取和出音、向宿主发送更新通知。也检查了读写错误、版本不符、非有限值和尾部多余字节。无效读取不改变增益。四语言指南已更新。真实 DAW 项目重新读取未验证，正式发布暂缓。 [保存和恢复 CLAP 增益](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

针对 `b5ae1246` 的 Ubuntu CI 运行 47246977958 通过 CLAP 状态保存恢复测试及独立的无 CLAP 测试。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246977958)

<a id="portable-dspの任意clapゲインエフェクトを試作"></a>
## 用 Portable DSP 试作可选的 CLAP 增益效果

从 `8b9a40ae` 开始，独立 CMake 项目仅依赖安装后的 Portable DSP 与官方 CLAP 1.2.7。立体声 Float32 的 Gain 参数按帧生效，同一帧采用最后一个值。Windows 测试宿主实际加载 `.clap`，验证独立输出、原地处理、无效事件拒绝及参数生效。CLAP 头文件固定在 `29ffcc273be7c7c651f6c9953b99e69700e2387a`。新增 Ubuntu CI 和四语言指南。真实 DAW、状态保存和专用界面待验证，正式发布暂缓。 [CLAP 示例](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

针对 `d46dd54d` 的运行 47246172335 在 Ubuntu 通过 CLAP 模块加载及处理，独立的无 CLAP 任务也通过。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246172335)

<a id="portable-dspで別々の入力出力バッファーを扱う"></a>
## 处理独立的输入和输出缓冲

从 `ceb25228` 开始，通道独立的平滑器和延迟加入单独输出的重载。独立输入保持原样，仅允许同通道的完全重合做原地处理。部分重叠、跨通道输入输出重叠及输出间重叠会在处理前拒绝。Windows 验证了样本一致、混合原地和独立输出、拒绝后重试与延迟历史。4 个库测试与独立应用通过，更新了四语言指南。插件宿主与实时性能未验证，正式发布暂缓。 [独立输出契约](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

针对 `12eb78da` 的运行 47245174093 在 Ubuntu 通过独立构建、测试、安装和外部应用运行。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47245174093)

<a id="portable-dspでチャンネル別の音声バッファーを処理"></a>
## 使用 Portable DSP 处理各通道独立缓冲

从 `2b5abe32` 开始，`GainSmoother` 与 `Delay` 通过 `process_planar` 直接处理通道独立的 Float32 数组。增益和延迟输出逐样本与交错处理一致，处理中切换布局也保留状态。空通道、越界事件、延迟通道数不匹配均在不改变音频与状态的情况下被拒绝。Windows 的 4 个库测试和独立安装库应用通过，此前 Ubuntu 的独立任务 47243500937 也通过。真实插件宿主和实时性能未验证，正式发布暂缓。 [处理各通道独立缓冲](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

针对 `a63e504a` 的运行 47244326725 在 Ubuntu 通过独立构建、测试、安装和外部应用运行。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47244326725)

<a id="portable-dspでシーク直後のゲインを復元"></a>
## 恢复 Portable DSP 跳转后的增益

从 `8bef4aa9` 开始，`GainTimeline::restore_before` 只处理此前的预定点，恢复重播帧之前的平滑器状态，无需重新处理音频。正好位于跳转帧的事件留给正常分块处理。Windows 从 14 帧的每一帧重播都与连续播放一致，并检查了斜坡中途、目标变更边界、64 位上限及无效初始增益。3 个库测试、独立安装库应用和四语言生成通过。插件宿主和实时性能未验证，正式发布暂缓。 [恢复跳转后的增益](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

<a id="portable-dspでゲインの予定を音声ブロックに割り当てる"></a>
## 将预定增益变更分配到 Portable DSP 音频块

`e58d0fff`。`GainTimeline` 将宿主绝对帧上的变化点映射为块相对的 `GainRampEvent`。边界点位于下一块偏移 0。输出容量不足时返回所需事件数，不消耗事件，可重试同一块。Windows 验证了超过 2 的 53 次方的帧位置、64 位上限及整段与分块输出一致。三个库测试、使用已安装库的独立应用和四语言指南检查通过。定位跳转后的平滑器恢复和真实插件宿主接入留待后续实现。 正式发布暂缓。 [将预定增益映射到音频块](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks)

<a id="portable-dspでブロックをまたぐゲインのランプを処理"></a>
## 使用 Portable DSP 处理跨块增益斜坡

`c87343ed`。`GainSmoother` 从事件帧起，在指定帧数内把线性振幅增益改变到目标。状态跨块保留，目标中途改变时从最近应用的增益开始新的斜坡。重置可指定固定值。Windows 核对了整块和分块一致、斜坡中断、空块、重置及无效事件不改状态。两个库测试和使用已安装库的独立应用通过。四语言指南加入示例和图。插件宿主接入及实时性能未验证。 正式发布暂缓。 [跨音频块调整增益](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

<a id="portable-dspでフレーム単位のゲイン変更を処理"></a>
## 使用 Portable DSP 逐帧修改增益

`3bf6e7b2`。`process_gain_events` 从指定帧起切换所有通道的增益。块边界的事件位于下一块的偏移 0。立体声整块与分块处理的输出及传递到下块的增益均一致。超范围、重复、无序或非有限事件会在改写音频和状态前被拒绝。Windows 的两个库测试和独立应用测试通过，四语言指南和图也已更新。下一步验证宿主在块边界传递变更及平滑契约。 正式发布暂缓。 [增益事件 API](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block)

<a id="portable-dspの単体cに固定長ディレイを追加"></a>
## 为独立的 Portable DSP C++ 加入固定长度延迟

`cf4b999a`。`ProcessSpec` 指定采样率、最大块长和通道数，`Delay` 以整数帧实现延迟。准备阶段分配历史缓冲，处理阶段不分配。立体声整块与分三块处理的输出和延迟尾部一致。无效准备或处理保持历史，重置后从静音开始。Windows 的两个库测试和使用已安装库的独立应用测试通过。四语言指南补充示例和处理图。插件宿主和实时性能未验证。 正式发布暂缓。 [跨块延迟音频流](../sdk/portable-dsp/README.md#delay-a-stream-across-blocks)

<a id="portable-dspの単体c実行を開始"></a>
## 以独立 C++ 应用运行 Portable DSP

`90b1b967`。开发计划将 Portable DSP 作为 OSTF SDK 的独立组件。Windows 仅复制 `sdk/portable-dsp` 即可用 Clang 23.1.6 和 CMake 构建、测试并安装。位于另一目录的 C++ 应用加载已安装目标，两个立体声帧输出为 `0.25, -0.25, 0.5, -0.5`。新增四语言指南和 MIT 通知。推送到 develop 后确认 Ubuntu 独立任务。适配器、实时性能和 Studio 迁移尚未验证。下一步设计采样率、最大块长、准备和重置的处理契约。 正式发布暂缓。 [独立 C++ 预览](../sdk/portable-dsp/README.md)

<a id="拡張wavヘッダーの整数pcmを照合できるようにした"></a>
## 核对扩展 WAV 头中的整数 PCM

`305510f1`。TypeScript 与 Python 的通用 PCM 检查支持 `WAVE_FORMAT_EXTENSIBLE` 整数 PCM，范围为单通道或双通道且有效位深等于存储位深。验证器核对扩展大小、子类型和通道掩码。DAW 核对读取了 16 位单声道 WAV，并验证样本与原文件 SHA-256。84 项 MusicXML 测试、TypeScript 的 24 位立体声回归和两个 SDK 之间的 64 个冻结案例在本地通过。四语言指南与 API 使用条件已更新。 独立 DAW 输出尚未验证。 正式发布暂缓。 [DAW 诊断指南](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics) · [WAV 扩展头规范](https://learn.microsoft.com/en-us/windows/win32/api/mmreg/ns-mmreg-waveformatextensible)

<a id="dawの出音検証でriffwaveの構造も確認"></a>
## 验证 DAW 音频时也检查 RIFF/WAVE 结构

`17748e3f`。验证器使用 SDK 的 PCM RIFF/WAVE 结构检查。即使样本值相同，字节率不一致、重复数据块或 RIFF 边界外有多余字节也会返回 `wav-invalid`。带有正确填充的辅助块的 WAV 可以通过。83 项 MusicXML 测试以及 12 kHz、48 kHz 共 12 个诊断案例在本地通过。四语言指南记载了格式标记 1 的条件。 独立 DAW 输出尚未验证。 正式发布暂缓。 [音频诊断](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics)

<a id="daw診断を48-khzでも照合"></a>
## 增加 48 kHz 的 DAW 诊断核对

`844a58c6`。复现工具可分别生成 12 kHz 和 48 kHz 的 6 个案例，`--check` JSON 带有已验证的采样率。48 kHz 采样率错误样例将头部设为 12 kHz，同时保持帧数。本地两种采样率共 12 个案例通过，12 kHz 的 `expectations.json` 逐字节一致。develop 的 Ubuntu 任务分别执行并保留报告，四语言指南加入 48 kHz 命令。 正式发布暂缓。 [复现诊断检查](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)

针对 `576311bb` 的 GitHub Actions 运行 47236406998 中，两种采样率均通过且报告已保存。尚未采集独立 DAW 输出。适配器可用后，将用 48 kHz 请求核对音频和保存历史。 [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47236406998)

<a id="dawアダプターの保存タイミング証跡を必須にできるようにした"></a>
## 允许要求 DAW 适配器提供保存和时间证据

`3e33d1b3`。`run-adapter --require-evidence` 可要求保存历史、冲突前后的定时接受记录和原始 MusicXML。验证器将记录与保存的 OSTFP 核对，并在 JSON 中汇总缺失文件。原有只检查音频的路径仍可选用证据。两种路径的 82 项 MusicXML 测试在本地通过，四语言命令与参照链接已核对。此前运行 47235036012 的 6 项 DAW 诊断通过，Ubuntu 分发停在翻译检查。 独立 DAW 输出尚未验证。 正式发布暂缓。 [要求适配器提供证据](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#require-adapter-evidence)

<a id="dawの書き出し診断を4言語で案内"></a>
## 以四种语言说明 DAW 导出诊断

针对 `28e45e31` 的运行 47233073116 通过 DAW 诊断、Windows 和 macOS 分发及 Ubuntu 和 macOS 原生验证。Ubuntu 分发在多语言资料检查时停止。独立的四语言指南对应 6 个案例的步骤与错误代码。本地 6 个案例通过，其中旧撤销案例返回退出码 2 和修订号 3、2。下一步用 `tools/render_reader_editions.py collect` 的分文件报告核对 MusicXML 文档中的数值、采样位置和术语。 独立 DAW 输出尚未验证。 正式发布暂缓。 [四语言诊断指南](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47233073116)

<a id="daw診断のci成功を確認しオフライン配布資料のリンクを修正"></a>
## 确认 DAW 诊断通过并修正离线分发链接

针对 `276ab9cf` 的运行 47232017411 通过独立诊断任务并保存 6 份 JSON。Ubuntu 分发验证通过 API 索引，随后因离线规范链接到开发中的冻结规范而停止。从规范入口移除该开发章节并重新生成四种语言，本地候选架构及分发布局验证通过。总览仍提供冻结规范链接。按文件和语言汇总的新报告确认，21 个文件所缺的 4999 个片段与修改前相同。 独立 DAW 输出尚未验证。 正式发布暂缓。 [诊断结果与分发验证](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47232017411)

<a id="ciを止めていたapi用例へのリンクを修正"></a>
## 修正导致 CI 停止的 API 示例链接

针对 `42edd05e` 的 GitHub Actions 运行 47231389051 在三个系统上均未通过 TypeScript API 文档时效检查。示例调用位置移动后，重新生成了 TypeScript 和 JavaScript 两个页面。本地 API 索引和 6 个 DAW 诊断均通过。诊断移到独立 Ubuntu 任务，便于单独查看结果。加入这条进度前，本地目录仍缺 4990 个翻译片段。下一步确认独立任务并继续补齐翻译。 独立 DAW 输出尚未验证。 正式发布暂缓。 [修复前的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47231389051)

<a id="developのciで診断再現データを照合"></a>
## 在 develop CI 中核对诊断复现数据

`35abf899`。Ubuntu SDK 验证任务加入生成及核对 6 类 DAW 诊断并保存 JSON 的步骤。相同命令在本地通过。下一步确认 GitHub Actions 结果，并在取得实际导出后用 48 kHz 请求进行核对。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用诊断复现数据](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="6つの診断例を実際の検証コマンドで一括照合"></a>
## 用实际验证 CLI 批量核对 6 个诊断案例

`d2087c8f`。`--check` 运行全部案例，检查退出码以及标准输出或标准错误中的必要 JSON 字段。即使有不匹配，仍返回全部案例的 CI 可读结果。只恢复缺失的 WAV 时，仅该案例因未返回预期错误而失败。下一步在 develop CI 自动执行并保留 JSON。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用诊断复现数据](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="アダプター向けの診断再現データを追加"></a>
## 添加面向适配器的诊断复现数据

`17119917`。12 kHz 样例可在不启动 DAW 的情况下复现 6 个案例。缺少 WAV、采样率错误、保存阶段错误、撤销修订过期、接受记录过期和保存历史 JSON 无效，均返回预期的退出码及 JSON 字段。81 项 MusicXML 测试通过。下一步是在 CI 中统一执行。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用诊断复现数据](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

<a id="証跡ファイルの読み取りエラーを切り分け"></a>
## 区分证据文件的读取错误

`8458c94e`。验证用 JSON 的语法、编码和大小错误与保存历史或接受记录的内容不匹配分别诊断，依次返回行列、字节偏移或大小上限。可选证据先于音频比较读取。81 项 MusicXML 测试通过，两个 SDK 的 12 kHz 与 48 kHz 合成自检一致。下一步为适配器开发者提供诊断代码和字段的复现示例。 独立 DAW 输出尚未验证。 正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="保存履歴と受け入れ記録の失敗箇所をjsonで返す"></a>
## 以 JSON 返回保存历史及接受记录的具体失败位置

从 `fb90fac4` 开始，保存历史错误会返回失败的操作、字段、预期值和实际值。接受记录错误会说明是在冲突前还是冲突后、所核对的阶段，以及 OSTFP 和 MusicXML 摘要。CLI 检测到了引用旧修订的撤销和复用冲突前的记录。两个 SDK 的 48 kHz 合成自检通过。下一步将证据 JSON 的编码或语法错误与内容核对失败区分开。 独立 DAW 的输出尚未验证，正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="wav書き出しの設定違いとアダプターの失敗を区別"></a>
## 区分 WAV 导出设置偏差与适配器失败

从 `fffd70df` 开始，WAV 采样率、通道数、位深或帧数有差异时返回预期值和实际值。无效 WAV 头、PCM 截断、文件缺失、异常退出及超时各有独立代码。两个 SDK 的 12 kHz 和 48 kHz 合成自检通过。下一步在 JSON 中区分保存历史和接受记录的失败阶段以及预期值与实际值。 独立 DAW 的输出尚未验证，正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="取り違え診断をアダプター向けのjsonでも返す"></a>
## 以适配器可读的 JSON 返回文件混淆诊断

从 `af3fda7f` 开始，验证命令增加 `--diagnostics-json`。代码区分 OSTFP 状态、源 WAV 变化、录音素材引用和音频不匹配，并可提取首个偏差帧及匹配候选项。即使本地适配器写入标准错误，验证器也只返回一条 JSON。72 项 MusicXML 测试和两个 SDK 的 48 kHz 合成自检通过。下一步结构化采样率、通道数、帧数、缺失文件和超时错误。 独立 DAW 的输出尚未验证，正式发布暂缓。 [使用 JSON 诊断](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

<a id="ostfpの保存段階と録音の参照先を診断"></a>
## 诊断 OSTFP 保存阶段和录音素材引用

从 `afdc9a63` 开始，即使提交的 OSTFP 重新压缩过，只要内容对应其他阶段，验证器也会指出该阶段。若两个源 WAV 都保留但区段引用变化，则报告区段、通道及实际和预期素材 ID。70 项 MusicXML 测试和两个 SDK 的 48 kHz 合成自检通过。下一步将这些诊断以适配器可处理的 JSON 返回。 独立 DAW 的输出尚未验证，正式发布暂缓。 [诊断文件混淆](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="書き出したwavのチャンネルと保存段階の取り違えを診断"></a>
## 诊断导出 WAV 的通道及保存阶段混淆

从 `afafadc9` 开始，若 OSTFP 内的源 WAV 变化，验证器显示文件名、通道、实际 SHA-256 和预期值。若逐通道输出不匹配，则逐帧与其他参考 WAV 比较并列出匹配项。样例把冲突保存的音频放入正常保存的 WAV，结果同时指出音频相同的冲突阶段和撤销阶段。两个 SDK 的 48 kHz 合成自检通过。下一步诊断 OSTFP 阶段错误和素材引用变化。 独立 DAW 的输出尚未验证，正式发布暂缓。 [诊断文件混淆](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

<a id="アダプターの部分出力と時間切れを検出"></a>
## 检测适配器输出不完整和超时

从 `df53ee5b` 开始，验证器会逐一列出缺失的 OSTFP、WAV 和 MusicXML。它拒绝正常退出但缺少 3 个文件的合成适配器，并验证超时和退出码 7 的诊断。已生成的部分文件会保留供排查。66 项 MusicXML 测试和两个 SDK 的 48 kHz 自检均通过。下一步检测导出时混淆的保存阶段或通道。 独立 DAW 的输出尚未验证，正式发布暂缓。 [运行并验证适配器](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="指定したdawアダプターを実行しその出力を照合"></a>
## 运行指定的 DAW 适配器并核对输出

从 `14cde333` 开始，新增命令检查准备好的输入及 SHA-256，再调用本地适配器并验证导出的 OSTFP、WAV 及可选的保存历史和接受记录。48 kHz 合成适配器在两个 SDK 中均通过验证。输入变化、目标已存在或适配器正常退出但返回旧接受记录时，命令会拒绝结果。64 项 MusicXML 测试通过。下一步验证部分导出和超时。 独立 DAW 的输出尚未验证，正式发布暂缓。 [运行并验证适配器](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

<a id="外部daw向けに操作と出力を定義した依頼を生成"></a>
## 为外部 DAW 生成定义操作和输出的请求

从 `beb009dc` 开始，12 kHz 与 48 kHz 的 `prepare` 请求新增源 OSTFP 与 MusicXML 的 SHA-256、包含保存冲突的 6 个操作，以及 5 个 OSTFP 和 10 个 WAV 的文件名。拒绝的保存无需导出。请求定义撤销应恢复对方状态，重做应恢复导入速度后的状态。两种采样率的摘要均已核对，61 项 MusicXML 测试通过。下一步是运行本地适配器并验证输出。 独立 DAW 的输出尚未验证，正式发布暂缓。 [外部适配器请求](../examples/sdk/musicxml-playback/README.md#capture-adapter-request)

<a id="daw向けの再現データ一式を出力"></a>
## 导出 DAW 验证所需的完整复现数据

从 `502d5bfc` 开始，参考宿主可一起导出 5 个以 SQLite 保存的 OSTFP、10 个合成 WAV、保存历史、接受记录、MusicXML 和采集来源信息。标准验证命令重新读取 48 kHz 版本的 19 个文件，两个 SDK 的结果一致。导出操作保留已有目录和“参考数据”标识。60 项 MusicXML 测试通过。下一步将外部宿主的文件名和操作流程写入机器可读请求。 尚未采集独立 DAW 的输出，正式发布暂缓。 [导出参考采集数据](../examples/sdk/musicxml-playback/README.md#export-the-reference-capture)

<a id="競合前後のテンポ受け入れ記録を照合"></a>
## 核对冲突前后的速度接受记录

从 `c7bcef5c` 开始，验证器将冲突前后的接受记录与提交的 OSTFP 和原始 MusicXML 核对。它能检测对方移动录音后仍使用旧记录、MusicXML 被重新排版，以及保存或重做未采用已审核播放位置的情况。48 kHz 合成样例同时验证保存历史和接受记录。60 项 MusicXML 测试通过。下一步将参考宿主实际保存的文件与两类记录一起导出。 独立 DAW 的输出尚未验证，正式发布暂缓。 [核对重新审核所用的记录](../examples/sdk/musicxml-playback/README.md#submitted-review-proof)

<a id="提出された保存履歴を5時点のostfpと照合"></a>
## 将提交的保存历史与 5 个 OSTFP 快照核对

从 `9244e69d` 开始，可选验证会检查冲突中被拒绝的保存是否保持存储修订不变，以及重试保存、撤销和重做是否引用正确的修订及 ZIP。若历史记录了重新压缩后的撤销 ZIP 自身的 SHA-256，也能核对它。两个 SDK 均验证了 48 kHz 合成样例，58 项 MusicXML 测试通过。下一步核对冲突前后的速度接受记录。 独立 DAW 的输出尚未验证，正式发布暂缓。 [提交用保存历史的格式](../examples/sdk/musicxml-playback/README.md#submitted-save-trace)

<a id="sqliteに保存したostfpを出音の検証に接続"></a>
## 用 SQLite 保存的 OSTFP 验证音频输出

从 `c00f62ee` 开始，12 kHz 和 48 kHz 自检接入参考宿主的 SQLite 保存流程。另一编辑者先保存录音移动后，宿主拒绝旧候选项目和接受记录，再重新审核。自 SQLite 读取包含保存、撤销和重做的 5 个时点的 OSTFP，两个 SDK 得到的 ZIP 标识和录音位置一致。55 项 MusicXML 测试通过。逐通道 WAV 来自合成音频。下一步是将外部提交的保存历史与相应 ZIP 核对。 尚未采集独立 DAW 的输出，正式发布暂缓。 [验证 DAW 保存和音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="提出されたostfpを両sdkで照合"></a>
## 在两个 SDK 中核对提交的 OSTFP

从 `5a918798` 开始，离线命令使用 Python 核对原生 Visit，也可选择让 JavaScript 验证相同字节。48 kHz 合成样例中，重新压缩的保存 ZIP 与 SDK 生成的重做 ZIP 具有不同的 SHA-256，但两个 SDK 得到的录音位置一致。55 项 MusicXML 测试和已有的录音移动冲突案例通过。下一步将 48 kHz 样例接入 SQLite 的保存、撤销和重做。 独立 DAW 的输出尚未验证，正式发布暂缓。 [验证 DAW 保存和音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="48-khzのsdk候補と再圧縮したostfpを照合"></a>
## 核对 48 kHz SDK 候选项目和重新压缩的 OSTFP

从 `827237a2` 开始，自检读取 SDK 生成的保存与重做候选项目，覆盖 12 kHz 和 48 kHz。48 kHz 候选项目可用 DEFLATE 重新压缩，同时保持 ZIP 前两个成员的规定顺序。SHA-256 会变化，但录音状态、源 WAV 和逐通道 WAV 一致。修改第二个源 WAV 并更新其引用哈希的项目会被拒绝。55 项 MusicXML 测试通过。下一步是在两种 SDK 中核对提交的 OSTFP 的播放位置。 独立 DAW 的输出尚未验证，正式发布暂缓。 [运行 48 kHz 验证](../examples/sdk/musicxml-playback/README.md#capture-at-48-khz)

<a id="48-khzのdaw書き出しを照合できるようにする"></a>
## 验证 DAW 的 48 kHz 导出

从 `94e5770b` 开始，样例增加了 48 kHz 素材与单声道 PCM16 导出，并保留 12 kHz 版本。Python 和 JavaScript 在两个采样率下对照了 5 个时点和 2 个通道。48 kHz 保存后，第二段录音从第 43200 帧开始，于第 59200 帧用尽素材。53 项 MusicXML 测试通过。下一步加入 SDK 生成的候选项目与重新压缩的 ZIP。 尚未采集独立 DAW 的输出，正式发布暂缓。 [核对 DAW 音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="daw検証のフレーム位置を両sdkで照合"></a>
## 在两个 SDK 中核对 DAW 验证所用的帧位置

从 `39d39e9c` 开始，Python 与 JavaScript 的原生 Visit 在 5 个时点、2 个通道的帧位置一致。验证器会报告首个不匹配的帧、实际值、预期值和最大误差。合成输入在第 10800 帧暴露了一帧延迟，在第 15000 帧发现了静音区间残留的音频。52 项 MusicXML 测试通过。下一步为无法导出 12 kHz 的 DAW 增加 48 kHz 选项。 独立 DAW 的输出尚未验证，正式发布暂缓。 [核对 DAW 音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="dawの保存ファイルとチャンネル別wavを照合する手順を追加"></a>
## 新增 DAW 保存文件与各通道 WAV 的核对流程

从 `966bb830` 开始，离线流程检查两个通道的速度修改、撤销和重做。验证 5 个时点的 OSTFP 及 10 个单声道 WAV，并核对源 WAV、播放起点、源帧位置和静音区间。52 项 MusicXML 测试和 CLI 通过。验证器能发现延迟一帧、静音区间出现声音以及撤销时误还原其他编辑者位置的情况。实际 DAW 输出尚未采集，正式发布暂缓。下一步用两个 SDK 的原生 Visit 核对手算预期值。 [验证 DAW 保存和渲染音频](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="録音の配置を変更した相手の編集をundo後も保持"></a>
## 撤销后保留其他编辑者移动的录音位置

从 `ed3dfb9a` 开始，保存冲突样例将第二段录音从 tick 1440 移到 720。新位置跨越 144 BPM 变化点，因此重新审核会重算秒位置和静音区间。速度修改后，录音从 `144/173` 秒开始；撤销后，从 `3/4` 秒开始。保存、撤销和重做都保留对方选定的 tick 及两个 WAV。Python 和 JavaScript 的 ZIP 与 SQLite 记录一致，48 项 MusicXML 测试通过。下一步是验证实际 DAW 保存文件与逐通道音频。正式发布暂缓。 [复现录音移动冲突](../examples/sdk/musicxml-playback/README.md#multiple-recordings-move)

<a id="別の編集者が差し替えたwavを再確認とundoで保持"></a>
## 在重新审核和撤销时保留其他编辑者替换的 WAV

从 `d03dae2c` 开始，样例让另一编辑者修改第二个 WAV 读取区间内的一个采样，更新 Production 和 Manifest 的引用哈希并先保存。Core、第一个 WAV 及两段录音的秒位置不变。两个参考宿主都拒绝旧候选项目，并在重新审核时记录新 WAV 的哈希。重新应用、撤销和重做均保留替换后的 WAV，ZIP 和 SQLite 记录也一致。48 项 MusicXML 测试通过。下一步验证第二段录音位置变更的冲突。实际 DAW 未验证，正式发布暂缓。 [复现 WAV 替换冲突](../examples/sdk/musicxml-playback/README.md#multiple-recordings-replacement)

<a id="複数録音のテンポ変更で保存競合とundoredoを照合"></a>
## 核对多录音速度编辑的保存冲突、撤销和重做

从 `3166c6cf` 开始，两个实现都复现了另一编辑者先保存含两个 WAV 的 OSTFP Manifest。即使 Core 不变，旧接受记录也会失效，只有经过重新审核的候选项目才能保存。撤销和重做后的 OSTFP 与各阶段 ZIP 逐字节一致，并保留两个通道的录音位置、WAV、后续速度和记谱速度标记。Python 和 JavaScript 也读取并核对了对方的 SQLite 保存记录。48 项 MusicXML 测试通过。下一步验证仅替换第二个 WAV 的冲突。实际 DAW 未验证，正式发布暂缓。 [保存和恢复多个录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)

<a id="複数の録音を確認した記録からostfp候補を生成"></a>
## 根据多录音审核记录生成 OSTFP 候选项目

从 `14fced30` 开始，使用多录音接受记录生成 OSTFP 候选项目，并重新打开核对全部区段的通道、位置、源帧和 WAV。按字节比较，仅开头的 BPM 和受影响的引用哈希变化。JavaScript 读取实际候选项目，并与独立 OSTFP 样例核对两个通道。48 项 MusicXML 测试和 CLI 通过。下一步是验证多录音的保存冲突、撤销和重做。实际 DAW 输出未验证，正式发布暂缓。 [生成多录音候选项目](../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

<a id="複数の録音をまとめて確認済みとして記録"></a>
## 为多个录音一并记录审核确认

从 `1b306d54` 开始，Python 参考命令加入多录音接受记录，核对完整比较结果以及原始 OSTFP、Core、MusicXML 和每个 WAV 的 SHA-256。第二个 WAV 改一个采样、只保存 Manifest、以及调换记录中的 WAV 顺序均会被拒绝。47 项 MusicXML 测试、CLI 生成和重新验证以及两种 SDK 的预览核对通过。下一步是核对所有已确认录音并生成候选项目。实际 DAW 输出未验证，正式发布暂缓。 [确认并重新验证多个录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

<a id="チャンネルごとに異なるwavを使う録音の位置を両sdkで照合"></a>
## 在两个 SDK 中核对使用不同 WAV 的录音

从 `7aa7ef84` 开始，一个 OSTFP 分别绑定 8,000 Hz 和 11,025 Hz 的 WAV。速度变化前后的 Python 预览结果与 JavaScript 原生 Visit 一致。第二段录音虽移动了起点，仍保留源范围 `[1000,5000)` 和 `95/1764` 秒的静音。45 项 MusicXML 测试、原有录音帧与 Comp 核对以及两个单区段保存恢复示例通过。下一步是统一记录所有区段和 WAV 的审核结果。实际 DAW 输出未验证，正式发布暂缓。 [核对多个录音](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="同じテンポ変更が複数の録音に与える影響を比較"></a>
## 比较同一速度编辑对多个录音的影响

从 `ae8cee26` 开始，Python 参考示例增加 `--all-recordings`，用于比较分别位于两个音频通道的录音。第二段录音处在 144 BPM 区间内，即使歌曲中的秒位置移动，播放时长和源结束帧也保持不变。45 项 MusicXML 测试和双语言的两个既有保存、恢复示例通过。多个区段的审核属于只读操作，下一步使用 JavaScript 原生 Visit 核对绑定了不同 WAV 的双通道位置。实际 DAW 未验证，正式发布暂缓。 [复现多录音对比](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

<a id="録音区間の途中でテンポが切り替わる場合の保存と復元"></a>
## 保存并恢复跨越速度变化点的录音

从 `22f89c41` 开始，验证样例在录音内部的 tick 960 设置 144 BPM 速度变化。JavaScript 将 Core 的 BPM 原始数值读为有理数，并将跨速度区间的播放时长与 SDK 的源帧结果核对。Python 和 JavaScript 的保存冲突、重新应用、撤销和重做、录音秒位置、WAV 与 ZIP 标识及 SQLite 保存记录均一致，原有样例也重新验证。下一步将只读审核扩展到多个录音区段。实际 DAW 音频输出未验证，正式发布暂缓。 [复现录音速度验证](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済み録音テンポの保存と復元を両sdkで照合"></a>
## 在两个 SDK 中核对已确认速度的保存和恢复

从 `4ac3af4c` 开始，JavaScript 参考宿主对照原始 ZIP、Core、MusicXML 和 WAV 验证接受记录，并复现保存冲突、重新应用、撤销和重做。各阶段的 ZIP 标识、录音位置及静音区间与 Python 一致。双方读取对方的 SQLite 数据库，均找到 4 条成功保存记录，拒绝时无记录。下一步是比较录音区段内部还有速度变化的情况。实际 DAW 未验证，正式发布暂缓。 [两个宿主的复现步骤](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポを条件付き保存とundoに接続"></a>
## 将已确认的录音速度接入条件保存和撤销

从 `4c5c5b1a` 开始，Python 参考宿主复现了另一个编辑者先保存 Manifest 的冲突。即使包内 Core 未变，接受记录也会失效，只有重新审核并生成的候选项目才能保存。撤销和重做恢复了各阶段的 ZIP、录音位置和静音区间，WAV 和记谱速度标记也一致。下一步是在 JavaScript 参考宿主中核对保存记录和原生播放位置。正式发布暂缓。 [保存和恢复录音速度](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

<a id="確認済みの録音テンポからostfp候補を生成"></a>
## 根据已确认的录音速度生成 OSTFP 候选项目

从 `b7dd2877` 开始，参考命令重新验证接受记录，再更新开头的播放 BPM 和受影响的引用哈希。录音 tick、源帧范围、后续速度、记谱标记和 WAV 均保留。6 项测试通过，CLI 候选生成、拒绝过期记录、6.0 架构验证，以及 JavaScript 重新读取 WAV 和原生播放位置均通过。下一步是接入条件保存、撤销和重做。正式发布暂缓。 [根据已确认的速度生成候选项目](../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)
