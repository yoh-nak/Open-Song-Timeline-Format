<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-007.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-007.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-007.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-007.md)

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

[全部记录](PROGRESS.md) · 601–700

<a id="2026-11-29--候補production付きostfpの限定ベロシティ保存を検証"></a>
## 2026-11-29 — 候选人Production与OSTFP的有限速度保存验证

兩個 SDK 將 5.4 ZIP 與 Production 轉移到候選人,並在單一 Clip 的 velocity 編輯後重新下載。Production 确认本文的变化仅是Score 的 SHA-256 ,Manifest 的 Production 黑客、资产和插件状态的字符、工具和音源的顺序、维帕斯和无时使用政策。通过了 13 个 TypeScript 和 11 个 Python。配件和Studio的产品未被验证。接下来的项目是确定候选OSTFP的多个Clip的路径。

<a id="2026-11-29--候補ostfpの限定ベロシティ確定"></a>
## 2026-11-29 — 候选人OSTFP的限制速度确认

兩個SDK的單一Clip保存API添加了候選人指定。在候选人Reader中提前和后检查,并将整个ZIP的标识符合并。5.4 由 ZIP 的候选人确认了Score的编辑工作,资产和历史保存,旧包识别的拒绝。已有13个TypeScript构建和对象测试,11个Python对象测试。候选人同包Production与旅行,多片,Studio的真实产品未经验证。接下来,请在候选人Production的配置中检查依赖的黑客和工具状态。

<a id="2026-11-29--候補coreのベロシティ編集"></a>
## 2026-11-29 — 候选人Core的速度编辑

TypeScript 和 Python 已激活了候选 Core 6.0.0 的 Chord 部分范围解决方案,并启用了单个 Score 的限制速度保存。保留了传统依赖检查,并确认后存储的拜特、重新阅读、旧值和依赖扩展拒绝。通过了 13 个 TypeScript 对象测试和 11 个 Python 对象测试。候选人对OSTFP的确认和在Studio实产品上的旅行将不受此验证的约束。接下来,候选人OSTFP的保留合同和现有重新绑架路线相匹配。

<a id="2026-11-29--限定編集から外れる保存結果の拒否を配布試験に組み込み"></a>
## 2026-11-29 — 限制编辑中排除的保存结果拒绝将分配考试纳入

使用候选人阅读器可接受的包装,添加到分销程序,即Studio接收检查员拒绝添加包名称的更改和正确更新参考黑客的混合器更改。与正常四组一起进行测试,两SDK的配布式分布式一次性验证经过。结果是 `artifacts/sdk-distribution-gFDJaD/verification.json` 是的 `studioCandidateFixture.sdkUnexpectedChangesRejected` 我记录了。Studio 实际产品未被验证。接下来的项目将符合标准操作分配和实际分配证据。

<a id="2026-11-29--studio限定編集のcompanionを再束縛した期待値と照合"></a>
## 2026-11-29 — Studio 限制编辑的Companion 重新束缚的预期值和符合

接收检查员将原来的Production、DSP本文的ScoreHash和现有的Production参考Hash与实体成员相匹配的预期值,并开始与保存的本文进行比较。`sdk-distribution-w8D1KM` 经过了三次对抗文件。改变了生产的混合器值,创建了一个有效的候选人ZIP,更新了DSP的生产参考和Manifest的全效黑客,并确认接收检查员拒绝改变生产内容。分布重建和Studio的实际产品未被验证。接下来的项目将结合产品接收记录和最新标准和分销证据。

<a id="2026-11-29--studio受入で限定編集以外のmanifest変更を検出"></a>
## 2026-11-29 — 在 Studio 接收中检测到限制编辑以外的 Manifest 变更

接收检查员的Manifest比较扩展到所有领域,除了Score和同包文件的SHA-256。候选人Reader将继续与实际会员和SHA-256相匹配。`sdk-distribution-w8D1KM` 只有曲名、曲名、副标题、副标题的OSTFP对照文件已通过。另一方面,SDK可以阅读的ZIP中将包名、代码数据和外部资产声明单独改为三件,接收检查员将拒绝。分布的重建和Studio的实际产品未被验证。下列工作符合同一条件保存的Companion编辑范围和接收结果。

<a id="2026-11-29--副題のみの受入ケースを含む配布一括試験が通過"></a>
## 2026-11-29 — 只分配一集的接入案例,包括副题的接入案例

重建和隔离安装了两SDK,并进行了CLI、OSTF Tools、Save Render、草案和候选方案的测试。只改變副題的單一OSTF和OSTFP的Score識別符一致,並通過固定5.4的原始恢復。初期状态、曲名、曲名、副题、副题只有4组,以公开计划的方案确认,`artifacts/sdk-distribution-w8D1KM/verification.json` 又把分配的成果重新聚集在一起。Studio 实际产品未被验证。接下来的项目是对产品接收案的存储检查和留下的正式规则的遵守。

<a id="2026-11-29--副題だけを変更するstudio受入ケースを追加"></a>
## 2026-11-29 — 添加工作室接收案例只改变副标题

接收检查员只可检查副题的变化,并在分发考试的初始状态、曲名编辑、曲名和副题编辑中添加了第四个对比案例。现有 NPM 隔离 `sdk-distribution-R0ct2a` 在单个OSTF和OSTFP编辑,确认了Score的完整字符识别符一致,保持曲名,固定5.4 ZIP恢复。只副标题对对对比文件的公开计划计划计划测试5件,只有曲名案例曲名未改名则也确认拒绝。一次性分配测试的重新执行和Studio实际产品测试未进行。接下来的项目是重生和接收条款的分配记录,包括第4案例。

<a id="2026-11-29--studio受入チェッカーに指定ビルドの識別子を追加"></a>
## 2026-11-29 — 在 Studio 接收检查器中添加指定建筑的 ID

`--product-build` 添加并通过存储文件的附件时,指定文件名、SHA-256 位元长。 `declaredProductBuild` 我试着记录它。`sdk-distribution-R0ct2a` 在单个包装对比文件中,将npm档案作为身份证子文件交付,并以不同的命令确认与SHA-256要求的长度相匹配。还确认了现有命令的兼容性和重复旗帜的拒绝。Studio 产品的实际运作未被验证。接下来的项目将根据产品构建中获取的文件和执行记录,是否可以以相同的接收条件进行验证。

<a id="2026-11-29--共通保存処理を組み込んだ配布版の一括検証が通過"></a>
## 2026-11-29 — 共存处理集成的分布版经过一次验证

重建了npm和wheel,包括共享存储处理的TypeScript版本。在隔离安装版本的Converter和主持人保存的例子中,确认了资产的保留、旧输入识别器拒绝、现有输出源的非上写。包括草案、候选方案、Audio Model、OSTF Tools、Studio 接入控制考试等一次性验证,并通过了分发记录。 `artifacts/sdk-distribution-R0ct2a/verification.json`是的。Studio 产品测试的记录点添加到合作指南中。对应候选人的Studio实际产品进行验证未进行。接下来的项目将符合保存产品接收结果的格式和候选匹配记录。

<a id="2026-11-29--ローカル素材を保持するホスト編集保存例を追加"></a>
## 2026-11-29 — 添加主机编辑和保存例子,以保持本地资产

`examples/sdk/edit_candidate_subtitle_with_local_asset.mjs` 添加了输入的SHA-256插件、副标题编辑、对象核心资产的重新解决、保存和重新下载到不同的文件。使用类似于 TypeScript Converter 的新输出处理,从完成写入的临时文件中创建输出。既存在的隔离npm和工作树,资产的标识符保持,旧档案标识符拒绝,现有输出的非标记验证。既存的CLI测试,包括隔离轮子也通过了。助手移动后分配重建和Studio的实际产品未被验证。接下来的项目是新分配成果的重新执行,并将产品接收连接到。

<a id="2026-11-29--ローカル素材に束縛したcoreリソースの対照試験"></a>
## 2026-11-29 — 与本地资产相关的核心资源对抗测试

创建了两个具有相同分数的候选人OSTFP,并将Manifest的资产声明、束缚和黑客笔记资产添加到其中一个。`sdk-distribution-5ZVhFF` 在隔离npm 轮子的两CLI,连接的插件的无连接列表是空的,副标题编辑和 5.4 投影是成功的确认。投影后,资产宣言、束縛和解決的完整工作符合入口。未束縛側拒絕也重新確認,操作別反應表更新。实用工作室产品和分销重建未进行。接下来的项目将与主持人阅读和保存程序相匹配。

<a id="2026-11-29--未束縛coreリソースに対する操作別対応を検証"></a>
## 2026-11-29 — 对不受束缚的Core资源进行操作反应检查

`sdk-distribution-5ZVhFF` 在隔离的npm 轮子,检查了候选人OSTFP的插件、副标题编辑、5.4 投影,包括无封锁笔记资产。有限副标题编辑后,主机的插件中也出现了相同的无束缚ID。5.4 投影 `SDK.UNRESOLVED_RESOURCE` 回来,没有创造出力。原件也被保留在全职工作中。在工作室合作指南中添加了另一个操作表,包括警告处理的外部资产和必备资产的响应。工作室的真实产品和分销的重建尚未进行。接下来的项目是明确地表明了本地资产的束缚的对比案例,以及产品接收条件的合并。

<a id="2026-11-29--ホスト例で未束縛リソースを外部素材と区別"></a>
## 2026-11-29 — 在主机例子中区分无限资源与外部资产

候选人OSTFP的投资例子添加了无限资源的文件通道、类型、ID以及必需不透明文件通道列表。已固定 `sdk-distribution-5ZVhFF` 在Validator的两者,确认Score宣布的无关的笔记资产在主机显示中出现,并与外部资产列表区分。没有资产的路径、警告处理未解决的外部资产、强制外部资产的拒绝也在分布CLI测试中确认。分销重建和Studio实体产品测试未进行。接下来的项目将使用相同的插件操作不同的响应条件与协调文件相匹配。

<a id="2026-11-29--外部素材を選択時のostfpに照合するホスト例を追加"></a>
## 2026-11-29 — 在选择外部资产时添加与OSTFP相匹配的主机例子

`examples/sdk/check_host_external_asset.mjs` 添加了。选择时存档 SHA-256 之后,主持人在批准后提供的本地资产的比特将被列入上限。在候选人和固定5.4的两者,确认了档案资产的标识符和声明黑客。提交候选人身份证后投票 5.4 案例 `SDK.STALE_ARTIFACT` 我拒绝了。在第一次测试中,隔离轮子无法从桑德盒中读取,所以可以阅读的运行重新测试。`sdk-distribution-5ZVhFF` 由SDK和公开计划计划的候选合格考试通过。工作室的真实产品和分销的重建尚未进行。接下来的项目将符合验证的资产的使用例和产品接收条件。

<a id="2026-11-29--外部素材照合を候補固定54の隔離配布版で検証"></a>
## 2026-11-29 — 外部资产 合并候选、固定 5.4 的隔离分配版验证

与同一声明的候选人OSTFP和从那里投影的固定5.4 OSTFP,主持人输入的比特合并在两SDK测试。没有黑客,黑客不一致,超越上限,检查了不同类型的资产 ID,并确认,即使改变原来的输入泡沫,返回的比特将被保留。确认每个档案的标识符, 5.4 输出 SHA-256 与 SDK 相匹配。经过一次分配考试,分配记录 `artifacts/sdk-distribution-5ZVhFF/verification.json`是的。Studio 实际产品未被验证。接下来的项目是主持人将获得的资产转移到操作的条件,以及保存的束缚之间的边界。

<a id="2026-11-29--ホストが供給した外部素材のバイトを両sdkで照合"></a>
## 2026-11-29 — 由主持人提供的外部资产的比特币与SDK相匹配

TypeScript 和 Python 添加了一個 API 與已檢查的 OSTFP 的外部資產 ID 與主機提供的比特相結合。如果有声明 SHA-256 要求一致,否则将返回获得工作标识符和没有声明黑客的结果。收取或保留的条款不会进行更改。在 TypeScript 构建和 SDK 的候选匹配测试中,确认了一致、不一致、超越上限、拒绝、未解决的本地资产 ID 列表。在Python测试中,使用错误的位置论点的顶限被修正并重新测试为关键字指定。分销重建和Studio实体产品测试未进行。接下来的项目将以隔离分布版和固定 5.4 相匹配 API。

<a id="2026-11-29--警告指定の外部素材を候補から54へ投影"></a>
## 2026-11-29 — 警告指定的外部资产从候选人投向 5.4

由于固定Manifest 1.4 能够表达警告的外部资产,因此更新了两个 SDK 以保持通过录制测试的警告指定的声明,仅限于候选人的投影。必备资产的缺陷和其他投影阻碍条件仍然适用。在 TypeScript 的初步构建中,发现了变量名称的重复,并经过了一次修正后进行一次性分配验证。兩個分配Converter 保留宣言和未解決的ID,副題 5.4 出力,必須資產拒絕確認。分布记录 `artifacts/sdk-distribution-Dp5Dnr/verification.json`是的。Studio 实际产品未被验证。接下来的项目将符合主持人对外资产的认可和解决的协调界限。

<a id="2026-11-29--未解決の外部素材を含む候補の操作別対応を照合"></a>
## 2026-11-29 — 包括未解决的外部资产在内的候选人的操作对应

`sdk-distribution-pzs1th` 在两个分布的转换器,警告指定的外部资产未解决,但候选人的副标题编辑成功,并确认保持原始声明和未解决的ID。5.4 投影 `unresolved-external-asset` 我拒绝了。第一次考验中投影被认为是成功的点,根据实施的明确投影条件修正。必需的资产缺少是两项操作 `SDK.UNRESOLVED_RESOURCE` 否认,不保留。分销重建和Studio实体产品测试未进行。下一篇项目将确保具有外部资产的候选人的投影政策和兼容性。

<a id="2026-11-29--外部ホストで未解決の外部素材を区別"></a>
## 2026-11-29 — 与外部主机区分未解决的外部资产

`sdk-distribution-pzs1th` 隔离npm和轮子的两Validator,候选人OSTFP的外部资产的缺陷条件确认。警告指示显示未解决的ID,现有本地连接和转换源没有变化。必須指定 `SDK.UNRESOLVED_RESOURCE` 回来,Inventory没有出力。将两件案件添加到分布的CLI考试,并更新了Studio合作指南。分销重建和Studio实体产品测试未进行。接下来的项目将符合主机的操作分别响应和候选人和固定版本的每个验证记录。

<a id="2026-11-29--外部ホスト向け候補インベントリ例を両validatorで検証"></a>
## 2026-11-29 — 通过Validator检查外部主机候选人投资例子

在外部主机例中,除了档案识别器之外,还将Score的Pass版SHA-256合并。`sdk-distribution-pzs1th` 在隔离npm和轮的两Validator,候选人OSTFP的资产限制数量和转换元显示,并确认如果指定旧版本将返回诊断。JSON 不返回的启动命令也独立测试。分销重建和Studio实体产品测试未进行。接下来的项目将与候选人的外部资产未解决的情况主机显示和操作不同响应范围相匹配。

<a id="2026-11-29--sectionchord参照を含むostfpのnote分割を配布版で検証"></a>
## 2026-11-29 — 在分布版中验证 OSTFP 的笔记分配,包括 Section 和 Chord 参考

固定 5.4 兼容的OSTFP,包括同时引用未改變的 Notes 部分 序列的核心扩展,分成重建的隔离npm 轮子,重新加载。包括扩展的Score的完整比特、更新后Manifest的Score、Production黑客和Production解决的资产。还通过了分布式单一考试,包括候选方案和Studio入学对比考试。分布记录 `artifacts/sdk-distribution-pzs1th/verification.json`是的。Studio 实际产品未被验证。接下来的项目将符合对外主机的响应表和实际产品的残留条件。

<a id="2026-11-29--変更対象外のsectionchordを参照する拡張の保持"></a>
## 2026-11-29 — 保持扩展 参见 未受更改的 Section Chord

在两SDK的有限笔记编辑中,依赖审计一致解决的Section和Chord被视为变更对象。在 Velocity Shaper 共享操作例中,保留了两种不同的扩展和对象,并拒绝依赖于不存在的 Section 或更改对象的 Notes 剪辑跟踪。通过了 13 个 TypeScript 构建和 OSTF Tools 测试,以及 11 个 Python 测试。分销重建和Studio实体产品测试未进行。接下来的工作是经销版确认,并符合包内相同依赖条件。

<a id="2026-11-29--track依存のcore拡張を維持する限定編集を検証"></a>
## 2026-11-29 — Track 依赖的 Core 扩展保持限制编辑验证

固定 5.4 Core 路径扩展的参考类型,并测试了基于现有Track 的现有有效扩展的候选人的副标题编辑。TypeScript 和 Python 都与 OSTFP 中的 Score 相匹配,保持了 Track 内容和扩展的完整比特。兩個SDK生成的ZIP的SHA-256也一致。依赖于整个文档的扩展编辑拒绝和隔离npm·wheel一起重新验证,并通过了与计划分配的一次性测试。分布记录 `artifacts/sdk-distribution-q76YK5/verification.json`是的。研究室的实质产品未进行验证。接下来的项目将符合此有限编辑和参考对象本身改变的编辑的反应范围。

<a id="2026-11-29--現在有効な文書依存core拡張を持つ候補の編集を保留"></a>
## 2026-11-29 — 目前有效的文件依赖于核心扩展的候选人编辑保留

候选人的单一OSTF和OSTFP的曲名和副标题编辑在SDK上更新。如果有一个依赖于整个现有文档的核心扩展,则拒绝改变值,并在同一值重新指定时保持元位。固定 5.4 Core 扩展形状保持。在 TypeScript 构建和 SDK 的候选匹配测试中,拒绝了两种格式的副标题更改,包括符合方案的文档依赖扩展,并确认候选人 ZIP 的曲名重新指定将返回原件。依赖范围 `none` 其扩展和持有资产的考验也通过了。接下来的项目是隔离分布版的拒绝和对物体依赖的处理。分销重建和Studio实体产品测试未进行。

<a id="2026-11-29--未知core拡張と未束縛素材の同時保持を照合"></a>
## 2026-11-29 — 不知不觉的核心扩展与无关资产同时保持

候选人对OSTFP的同一考试输入,依赖范围 `none` 未知的核心扩展和未宣布的无关的二进制资产结合。在 TypeScript 和 Python 的候选匹配测试中,在曲名编辑和固定 5.4 投影后,还保留了包括指数标记、Unicode 滑板在内的扩展和资产的比特,两SDK 的投影 ZIP 识别符一致。未宣布的ZIP成员拒绝也重新确认。本次测试使用源SDK,分布重建和Studio实用产品测试未进行。下篇文章将符合未知扩张的依赖范围和有限编辑时处理。

<a id="2026-11-29--同一メタデータの再指定を再構築した配布cliで検証"></a>
## 2026-11-29 — 通过分布式CLI重新构建相同的甲状数据重新指定验证

隔离npm、wheel的Converter重新指定已存储在候选OSTFP的曲名和副标题。确认与原始ZIP的完整字符一致,相同的I/O识别,空白重新连接列表,现有输出的非上写,以及如果没有副标题,拒绝删除。提议、候选计划和入学对抗考试等分配一组考试通过,`artifacts/sdk-distribution-aNw5T4/verification.json` 其成果和合适的记录重新结合。Studio 实际产品未被验证。接下来的项目将符合剩下的正式规则和候选实施的差异。

<a id="2026-11-29--候補ostfpの曲名副題に同じ値を指定した場合の保持"></a>
## 2026-11-29 — 如果候选人对OSTFP的曲名或副标题指定相同值,则保持

单个候选人指定相同值时返回原件,而候选人OSTFP则返回草案的证据重新发布错误。TypeScript 和 Python 的候选 OSTFP API 使测试成功后返回原始 ZIP 和空的重新连接。除去不存在的副标题也是一样的。 `SDK.UNSUPPORTED_FORMAT` 已成为。TypeScript 构建和 SDK 的候选方案匹配考试经过,曲名和副标题的重新指定确认了完整的字符。隔离分配版的重建和Studio实用产品测试未进行。接下来的项目是新分布的CLI重新指定、输出识别器、非上写的合并。

<a id="2026-11-29--保存済みrender付き候補の副題編集拒否を検証"></a>
## 2026-11-29 — 保留的Render 与候选人的副标题编辑拒绝验证

没有嵌入证据,重新发布的Audio Model Render的候选人,`sdk-distribution-LltG2w` 隔离npm和wheel的两个Converter中测试副标题编辑。兩者都要求保留Render的分別評論 `SDK.UNSUPPORTED_FORMAT` 返回,没有创造出力,保留了候选人的完整工作和现有Render的验证结果。Audio Model 的主题源测试已通过 1 个。在此项目中,分销的重建和Studio产品测试未进行。接下来的项目将符合候选人应对范围和正式版留下的标准和实施差异。

<a id="2026-11-29--候補ostfpの副題編集に依存文書の拒否試験を追加"></a>
## 2026-11-29 — 候选人OSTFP的副标题编辑添加依赖文件拒绝考试

`sdk-distribution-LltG2w` 在隔离npm 轮子,嵌入的Generation 证据的候选人和准备的分布式会议的候选人进行测试。兩個轉換器會改變副題目。 `SDK.UNSUPPORTED_FORMAT` 在拒绝,没有创建输出文件,并确保保持输入的完整字段。API 参考的条件。保存只有Audio Model Render的候选人的副标题编辑拒绝将在下一个项目中独立进行测试。研究室的实质产品未进行测试。

<a id="2026-11-29--副題編集後の54投影を両配布cliで照合"></a>
## 2026-11-29 — 副标题编辑后 5.4 投影与分布 CLI 相结合

`sdk-distribution-LltG2w` 使用隔离npm 轮子,在每个阶段添加、替换和删除固定移动 DSP 例04 的副标题,单一OSTF 和OSTFP 两者都被投影为固定 5.4。在六路的SDK编辑阶段的组合中,确认投影后的Score在两条路线上完全兼容,并反映了指定的副标题或其删除。更新了答案表。分布的重建和Studio实际产品的测试在该项目中未进行。接下来的项目将符合剩余的候选操作的响应范围和分配合适案例。

<a id="2026-11-29--スキーマ付き配布一括試験の再実行が通過"></a>
## 2026-11-29 — 斯基马与分配一组考试重新执行

子过程最高限度600秒的单一考试完成。Audio Model 和 Converter 的候选人 Render 转换和播放验证,隔离npm 轮的 CLI 和编辑考试,草案和候选方案匹配考试,公开配置 15 个计划,Studio 接收对抗文件 15 件通过。 `artifacts/sdk-distribution-LltG2w/verification.json` 结果和候选人合适的记录重新编写。工作室的委員會 `d37a1d1` 由于预览接受到Manifest 1.2.0,因此产品的候选人2.0.0的转移未被验证。接下来的项目是最后的公开计划版和符合范围的合并,以及符合产品建筑的入学考试。

<a id="2026-11-29--audio-model試験を単独で再検証"></a>
## 2026-11-29 — 单独重新审查音频模型考试

单独重启了指向npm和wheel的音频模型源测试,并在Node 24.19.0中通过了1次。总时间为222秒,上次子过程的最高限度超过180秒。分配工具 `OSTF_DISTRIBUTION_TIMEOUT_MS` 添加,以便在时间出时显示对应命令和获得的输出。在600秒内重新启动了与斯基马的单一分配测试。分销记录的确认和Studio真实产品的确认分别跟踪。

2026-11-29 分布式单一测试经过TypeScript构建和双安装版的CLI编辑测试后,Audio Model 源测试的子过程在 180 秒内进行。在公开配置的入学案例通过下列独立考试完成。一次性考试将单独重复音频模型考试,然后重新进行。

<a id="2026-11-29--studio受入対照ファイルを公開予定スキーマで照合"></a>
## 2026-11-29 — Studio 接收对照文件将以计划的 Skema 查看

与方案的分配考试,添加了处理,以公开计划的方案测试Portable DSP接收例的初始状态、曲名编辑后和副主题编辑后3组。现有的 `sdk-distribution-YUimYG` 使用隔离npm和公开配置,在单一Core和OSTFP内通过了15个Manifest、Score、Production、DSP的总数。最初的对象列表包括随意补充文件,因此在候选人Reader的检查后,将对公开计划的对象限制为活跃文件。Studio 真实产品存储和重新阅读未被验证。接下来的项目将修正后的分配项目一次又一次进行,确认验证记录的产生和成果物的重新合并。

<a id="2026-11-28--公開予定スキーマの文書間参照を照合"></a>
## 2026-11-28 — 公开计划的斯基马文件中参见

Manifest、Production、Expression、Portable DSP、准备好分布式会议、包装证据的指定参考点和Production的Score版本的指定点被集成到公开配置验证器中。已有分布的15个计划的复制和分布成果的重新审查通过了。在更新目录后,我们拒绝了Expression的Score和Package Evidence的主体被替换为另一个有效定义的案例,并将Production的Score返回草案版。SDK的重建、公开URL的分配、Studio实用产品的验证未进行。接下来的项目将使用所产生的候选包和公开计划的计划,以满足符合范围的合适证据。

<a id="2026-11-28--公開予定スキーマのcompanion版結合を台帳に照合"></a>
## 2026-11-28 — 将预定计划的Skyma的Companion版连接到图书馆

公共配置验证器,活跃的6个角色Manifest描述和本文图案的家庭版本,以及随机补充文件 `required: false` 让它在转会合同簿中加入。已有分配的15个计划的复制和成果的重新审查通过了。制作旧版、分布式会议的旧家庭、包装证据的草案版、Manifest的旧版许可和补充文件的强制性限制的五件删除,却拒绝更新目录。SDK的重建和Studio的实际产品没有进行验证。接下来的项目是公开计划计划计划之间确定参考先版本的束缚规则和候选合适案例的合并。

<a id="2026-11-28--公開予定スキーマの名前空間と版結合を台帳に照合"></a>
## 2026-11-28 — 公开计划的斯基马的名称空间和版本连接到图书馆

公开配置验证器将目录的名称空间和Core、Manifest、Score描述子版本与转会合同记录相匹配。现有的 `sdk-distribution-YUimYG` 在公开配置中,我们将15个图表进行离线编辑,并重新调整包括npm 轮子在内的分布成果。确认,更改名称空间和拒绝在Core或Manifest中的Score版本,以更新目录长度SHA-256的案例。这一次,SDK本体、公开配置的再生和Studio实产品的验证没有进行。接下来的项目将确认将公布的Companion版和Manifest的Role·Family版的相似之处。

<a id="2026-11-28--studio受入チェッカーで副題編集済み対照ファイルを検証"></a>
## 2026-11-28 — Studio 接收检查器编辑副标题 检查对比文件

随意接受查克。 `--subtitle` 添加了。在分布版npm的Converter中编辑曲名和副标题的单一OSTF和OSTFP,并确认了两Score的完整字符识别符一致、资产历史保持、固定5.4 ZIP的完整字符恢复。如果您在未更改副标题的文件中指定副标题的预期值,则拒绝。隔离npm、wheel的CLI、草案、候选方案、公开预定配置的验证经过,结果和日志识别器也重新合并。分布记录 `artifacts/sdk-distribution-YUimYG/verification.json`是的。Studio 实际产品存储和重新阅读未进行。接下来的项目将审查候选规则本文和公开计划的版本组合,并在相应的Studio产品建筑可准备时进行相同的接收案例。

<a id="2026-11-28--単体候補ostfの副題編集を両converterに追加"></a>
## 2026-11-28 — 单个候选人OSTF的副标题编辑添加到两个Converter

`set-candidate-core-subtitle` 和 `remove-candidate-core-subtitle` 以 JSON 返回 I/O 身份证。TypeScript 5.9.3 的构建和隔离npm 版本的 CLI 测试已通过。在 Unicode 副标题添加、更换和删除后,单个输出和候选OSTFP 中的Score 完全符合字符,JSON 识别符与实际字符相匹配,现有输出不变。更新了CLI的使用例和候选标准一致条件。分布记录 `artifacts/sdk-distribution-rMUp3N/verification.json`是的。接下来的任务是通过Skyma配分验证到Studio接收检查器编辑副标题的对照文件。与方案配分验证和Studio实品的存储和重新阅读此时未进行。

<a id="2026-11-28--単体候補ostfの副題編集を両sdkに追加"></a>
## 2026-11-28 — 单个候选人OSTF的副标题编辑添加到两个SDK

加入入口的完整字符识别器后,可以添加、更换、删除单个候选OSTF的副标题。固定 DSP 案例的候选人确认,每个变更后单个Score 和候选OSTFP 中的Score 完全符合 TypeScript 和 Python 的字符。TypeScript 构建和候选方案符合性考试通过。接下来的项目是单一副主题的Converter响应和分配验证。Studio 实际产品未被验证。

<a id="2026-11-28--候補ostfpの副題編集を配布converterで検証"></a>
## 2026-11-28 — 候选人OSTFP的副标题编辑分发Converter验证

兩個Converter 已公開添加、更換和刪除副題。在隔离npm版和wheel版中,Unicode副标题的三阶段输出与SDK进行了比较,并确认了ZIP的完整字符、输入和输出识别器、重新连接先、现有输出功率的非上写。分布记录 `artifacts/sdk-distribution-lNqn8y/verification.json`是的。在此项目中,没有进行过配布式测试和Studio实产品。接下来的项目将结合单个候选OSTF的副标题编辑和主持人历史保存。

<a id="2026-11-28--候補ostfpのscore副題編集を両sdkで公開"></a>
## 2026-11-28 — 候选人OSTFP的Score副主题编辑在SDK上公布

现有有限的甲数据编辑也被公布为候选版本的副标题,并实施了添加、更换、明确删除。固定可携带 DSP 候选人设置了 Unicode 副标题,取代和删除,并确认保存曲名、历史和恢复的原始 ZIP。每个阶段的候选人ZIP的SHA-256在SDK中都符合,并通过了TypeScript构建和候选人匹配考试。接下来的工作将检查从Converter和隔离分配版本的操作。Studio 实际产品未被验证。

<a id="2026-11-28--候補インベントリの外部ホスト用サンプルを追加"></a>
## 2026-11-28 — 添加候选人入口的外部主机样本

由 CLI 创建了获得候选OSTFP 版本和转版的样本。QhDtjN的隔离npm 轮子使用,固定可携带 DSP 的候选人,识别器、绑定数和历史的输出一致。固定 5.4 输入没有返回列表,并报告了不候选人的意图。接下来的项目是产品主机返回的真实文件和标准候选人的响应范围。目前的整个配送程序和Studio 实际产品尚未验证。

<a id="2026-11-28--候補ホストインベントリをvalidator-cliから取得"></a>
## 2026-11-28 — 從 Validator CLI 獲得候選主機存款

`--candidate-inventory` 将其添加到两项CLI,以便能够从成功回应中获取文件、资产、束缚和历史。在隔离npm 轮子中,确认候选人列表符合 SDK,如果错误地指定了 5.4,则将拒绝返回列表。通常的候选人的回应也按照常规的方式得到确认。分布记录 `artifacts/sdk-distribution-QhDtjN/verification.json`是的。接下来的项目是外部主机的使用例和标准的对范围、Studio实产品合并。

<a id="2026-11-28--ホスト用インベントリに候補ostfpの履歴を公開"></a>
## 2026-11-28 — 主持人入门的候选人OSTFP的历史公布

添加了TypeScript和Python主机存款的历史ID和输入识别信息。即使是虚假的ZIP版本的候选人,也可以获得外部检查完成的历史声明,在恢复中拒绝实体版本不一致。两SDK的历史存款一致和公开配置方案包括候选人考试,确认了TypeScript建筑。接下来的项目是使用主持人存款的外部协调的验证。本次新API的隔离分发版和Studio的真实产品未被验证。

<a id="2026-11-28--候補ostfpの適合証拠とstudio受入を対応付け"></a>
## 2026-11-28 — 符合OSTFP的合格证据和Studio接收

在 2.0.0 中,候选人将结构、文档完整性、资产、历史、公开预定配置和Studio 实际产品所需的证据集成到合适性文件中。从分布政策连接到最新At6Sw9记录,重新结合分布成果、合规日志、接收数据和公开配置。SDK的合适性考试在该项目中没有重新进行。接下来的项目是剩下的标准参考确认和符合产品的执行记录。Studio 实际产品未被验证。

<a id="2026-11-28--studio受入チェッカーのsdkによる対照試験を配布工程へ組み込み"></a>
## 2026-11-28 — 将 Studio 接收检查器的 SDK 对比测试纳入分布项目

在隔离npm的转换器编辑候选人的单一OSTF和OSTFP的曲名,并将两者交给接收检查员。比较单元和包内编辑的Score ID,并将原始 5.4 ZIP 恢复结果与预期的值相匹配。SDK 对比考试结果 `studioCandidateFixture.sdkControlChecks` 要记录。隔离npm、wheel的分配验证和结果的重新审查经过,对比测试也成功了。分布记录 `artifacts/sdk-distribution-At6Sw9/verification.json`是的。接下来的项目是将产品保存的候选人OSTF、OSTFP以相同条件合并,并确定候选规则本文的剩余点。Studio 实际产品的行程未被验证。

<a id="2026-11-28--studioの候補受入データに54復元期待値を記録"></a>
## 2026-11-28 — 在 Studio 的候选人接收数据中记录 5.4 恢复预期值

接收数据时恢复了原始的 5.4 ZIP,以便将输入与完整的比特进行比较。生成的期望值记录历史ID和识别符,并在成果的重组中与历史描述符和固定 5.4 原典图书相匹配。fjyrL5的隔离npm版本中,收到的数据重新生成并成功处理。尽管更新了分销记录的预期值,但拒绝了恢复预期值的更改。在此项目中,整个分销程序和Studio的实际产品未完成。接下来的项目是确定产品 I/O 的采购和候选人适合范围。

<a id="2026-11-28--studio受入の移行元を固定54の原典台帳と照合"></a>
## 2026-11-28 — Studio 接收的转换源固定 5.4 的原始记录

候选人OSTFP的编辑中保留的前ZIP,更新了检查器,以便将其与可携带DSP例04的固定SHA-256·比特长相匹配。fjyrL5的隔离npm版本接受了预期的样品,并拒绝输入,并更新了身份信息,并存储了另一个有效的5.4 ZIP在候选人和重新保存后。Studio Tree 是 7e1dbd8 的,实际产品候选人未被验证。接下来的项目是符合相同的接收条件,相应产品产生的文件,并确定候选规则本文。

<a id="2026-11-28--候補適合試験ログを配布記録へ追加"></a>
## 2026-11-28 — 候选人合适考试记录添加到分配记录中

配有方案的分布验证,候选人计划和SDK的考试输出 `candidate-conformance.log` 保留,并在分配记录中包含标识符。隔离npm·wheel的配分与经纪的验证和结果的重新审查通过了。拒绝了同等长度的记录更改案例。分布记录 `artifacts/sdk-distribution-fjyrL5/verification.json`是的。Studio 实际产品的结果不受本日志的约束。接下来的项目是符合规则条款的范围和产品接收的确认。

<a id="2026-11-28--候補ostfpの履歴idとパスの衝突を照合"></a>
## 2026-11-28 — 候选人OSTFP的历史ID和路径冲突

另一个历史通行活跃的Score预订成员与小字差的冲突,以及不同通行之间的历史ID重复,通过NMApJR的隔离npm轮验证。即使候选人和公开配置方案允许的形式,两位读者都拒绝了四个案例。接下来的项目是候选人公开前确认,安排历史、文件、资产的合适性和产品接收。Studio 实际产品未被验证。

<a id="2026-11-28--候補zipの履歴メンバー識別子の不一致を検証"></a>
## 2026-11-28 — 候选人ZIP的历史成员识别器的不一致性验证

虽然《宣言》的形状相匹配,但历史成员的SHA-256、工作长和转变元ID分别创造了三种不同的候选人案例。NMApJR的隔离npm 轮子拒绝了所有案例,直到进入明确恢复。包括候选方案和公开配置的候选合格考试通过。Studio 实际产品未被验证。接下来的项目将重新确认有过渡历史的候选人的编辑和保存是否可在工作室验证,并独立填补候选人的适用范围。

<a id="2026-11-28--候補履歴zipの外側読取と内側復元の検査を照合"></a>
## 2026-11-28 — 候选人历史与ZIP的外部阅读和内部恢复测试相结合

历史成员宣布了1.4.0,实体创建了2.0.0的候选OSTFP。NMApJR的隔离npm 轮子在外部候选人阅读中保持了历史比特,并在清晰恢复时返回了SDK.INVALID_MANIFEST。5.4 的现状投影报告了对象历史ID,并未提交历史成员。候选人再考试了。接下来的项目将为有历史的候选人安排实际产品的 I/O 和剩余的标准参考条件。Studio 实际产品未被验证。

<a id="2026-11-28--公開配置の対応表を作成し配布検証を再実行"></a>
## 2026-11-28 — 创建公开配置的响应表,重新启动分配验证

显示符合公共配置的 15 个方案的标准节或固定 5.4 系列。从现有来源创建隔离npm 轮子,检查了旅行样本、继承6计划差异、公开配置参考先、两SDK的草案和候选匹配考试。还通过了保存的成果的重新审查。分布记录 `artifacts/sdk-distribution-NMApJR/verification.json`是的。接下来的项目是规范本文中留下的版本合并、参考规则的确认,在Studio兼容的建筑中获取产品。公开的URL配件和Studio的真实产品未被验证。

<a id="2026-11-28--公開配置の参照先定義をオフラインで照合"></a>
## 2026-11-28 — 公开配置的参考先定义在离线上

在公开配置的目录验证中,我们确保图表参见的JSON Pointer进行检查。VYLXzy 已确认 15 个图表的公开配置和分发成果的复合。即使更新目录,也拒绝了同一文件中的缺陷定义和固定 5.4 依赖文件中的缺陷定义。目前的全部分销程序和Studio 实际产品尚未重新验证。接下来的项目将制定标准文件和公开用方案的响应表,重新执行分配程序。

<a id="2026-11-28--公開配置の継承スキーマとライセンスを原典照合"></a>
## 2026-11-28 — 公开配置的继承计划和许可证原文照

公开配置的验证也连接到固定 5.4 原典记录。VYLXzy的候选人编制了15个计划,并确认了分发成果的重新审查。对继承方案和许可证,保留了工作主持人而改变内容和配置目录的两件案件被拒绝。在此项目中,SDK的全部分配程序没有重新实施。接下来的项目确认了依赖的固定方案和候选规则的匹配,并遵循Studio的产品接收条件。

<a id="2026-11-28--productionと関連3スキーマの継承差分を台帳化"></a>
## 2026-11-28 — 与生产相关的3个计划的继承差异计算

在 Production、Audio Model、Expression、Portable DSP 中,JSON Pointer 列出了从固定 5.4 到变化的版本识别、参考和试用结构限制。提议和候选人的六个对象相匹配,候选考试通过了两源SDK和公开配置方案。附加4计划未公布的附加属性限制变更都被拒绝。接下来的项目将确认具有继承版的附属方案的同一性和依赖解决方案。目前的全部分销程序和Studio 产品未被验证。

<a id="2026-11-28--候補coreとmanifestの54継承差分を検証"></a>
## 2026-11-28 — 候选人Core和Manifest的 5.4 继承差异

JSON Pointer 的比较处理也适用于候选人计划。固定 5.4 原始标识符与记录相结合,确认候选人 Core 和 Manifest 没有未宣布的差异。改變候選Core的PPQ上限的考試數據被該指標報告拒絕。源的SDK和公开配置方案的候选考试都通过了。在此更改后,整个分销验证和Studio的实际产品未被验证。接下来的项目将以相同的方式解决生产、表达和DSP的继承差异。

<a id="2026-11-28--studio受入試験で移行元zipの復元を照合"></a>
## 2026-11-28 — 工作室入学考试中,转移的ZIP恢复

考验了Score的曲名编辑的候选人OSTFP的检查器,并添加了转移元参考保持和原始5.4 ZIP的完整字节恢复。在VYLXzy的隔离npm版本接受SDK输出,并拒绝了候选人,除了Manifest的转移来源参考,留下历史文件。Studio Tree 是 7e1dbd8 的,候选人OSTFP 相应的产品未经验证。接下来的项目是产品响应后输入采集,并安排对继承计划的候选人的合适条件。

<a id="2026-11-28--互換経路の索引と往復サンプルを追加"></a>
## 2026-11-28 — 添加兼容路径指数和旅行样本

5.4 草案、候选人的转移、编辑状态的5.4 投影、元 ZIP 的恢复,将其总结为兼容性文件。固定可携带 DSP 例04 的样本在开发树和VYLXzy的隔离npm版本中运行,并确认相同的识别器。5.4 在投影中,改名后曲名,在历史恢复中确认了原 ZIP 的完整字符。连接到分配验证,以便进行样品。这一变更后,整个分配程序尚未重新执行。接下来的项目将 Studio 的实际 I/O 与现有接收检查器相匹配,或者将响应范围反映在候选版本的文件中。

<a id="2026-11-28--配布converterで候補ostfpから54の元zipを復元"></a>
## 2026-11-28 — 在分布转换器中从候选人OSTFP恢复 5.4 的旧 ZIP

兩個轉換器 `restore-candidate-source` 添加了。对于随意补充到历史中逃脱的候选人,以隔离npm·wheel确认了历史ID、前ZIP识别符、输出比特和现有输出的非上写。草案、候选计划与分配验证和成果重新审查也通过。分布记录 `artifacts/sdk-distribution-VYLXzy/verification.json`是的。下项目将转移、投影、历史恢复的应对条件集成到标准用户指数中。Studio 实际产品未被验证。

<a id="2026-11-28--候補ostfpから固定54の移行元を復元"></a>
## 2026-11-28 — 从候选人OSTFP恢复固定 5.4 转换元

候选人专用恢复API向两SDK发布。将候选人的转移元历史以独立的顶限开放,并将固定版本 5.4 和标识符合并并返回完整的职位。Portable DSP 例04 的编辑候选人可以恢复原始 5.4 ,如果历史的 ZIP 最高限度不足 1 位,则两 SDK 都被拒绝。TypeScript 还确认了未宣布转移的拒绝。通过了 TypeScript 构建和源 SDK 的候选方案考试。接下来的项目将通过Converter公布候选人的直接恢复,并通过隔离npm和wheel的CLI进行验证。Studio 实际产品未被验证。

<a id="2026-11-28--converterで任意補足の退避と履歴復元を照合"></a>
## 2026-11-28 — 在 Converter 中,避免随意补充和历史恢复。

兩個轉換器 `plan-migration` 和 `migrate-draft` 為 `--archive-optional-supplement PATH` 添加了。隔离npm 轮子,避免指定报告,拒绝必备文件,`restore-source` 由 5.4 ZIP 的完整恢复,候选人OSTFP 转移后确认了前 ZIP 的完整工作保留。与斯基马共享验证和结果重新审查也通过了。分布记录 `artifacts/sdk-distribution-4McXK0/verification.json`是的。接下来的项目是通过公开SDK处理候选人OSTFP的历史恢复条件的安排。Studio 实际产品未被验证。

<a id="2026-11-28--明示選択した任意補足文書を履歴へ退避"></a>
## 2026-11-28 — 明确选择的随意补充文件退出历史

兩個SDK 5.4 轉移添加了任意補充文件的通道指定。已确认从活跃配置中删除未知的随机文件,并将原始ZIP保持在历史上。被拒绝提交必备文件。TypeScript 的构建和设计方案符合性考试通过。洛格 `artifacts/optional-supplement-archive.log`是的。此变化已通过源SDK验证。接下来的项目将将Converter的选项、历史恢复和候选OSTFP的继承与分配版相结合。Studio 实际产品未被验证。

<a id="2026-11-28--未知補足文書を配布converterで抽出"></a>
## 2026-11-28 — 未知的补充文件分发Converter中提取

`extract-migration-review` 测试中,固定 5.4 的未知随机补充和未知必备补充添加。原始ZIP和提取文件的识别符、诊断代码、内容、重启时的输出非上写,以隔离npm和wheel的两CLI确认。与斯基马共享验证和结果重新审查也通过了。分布记录 `artifacts/sdk-distribution-aeveE7/verification.json`是的。接下来的项目是将旧版本的随意文件保存到历史时的明确条件,以及维护必需依赖关系的条件的安排。Studio 实际产品未被验证。

<a id="2026-11-28--54の不透明な補足文書を移行レビューで抽出"></a>
## 2026-11-28 — 5.4 不透明的补充文件在转移评论中提取

两SDK的过渡评论提取物中添加了未知、不合适的补充文件和必需的不透明文件,并在同一路径的多次诊断中只提取一次。草案计划全合适考试中,已知任意、已知必备、未知任意、未知必备、本文不合适的5个案例进行了验证。在保留转移的情况下,将原始ZIP和文件保持在完整的工作中。洛格 `artifacts/supplement-review-final.log`是的。接下来的工作是提取的CLI分配重新验证,如果旧版文件只留在历史上,则可逆性安排。Studio 实际产品未被验证。

<a id="2026-11-28--候補の任意補足文書の互換性を照合"></a>
## 2026-11-28 — 考虑到候选人的随意补充文件的兼容性

固定可携带 DSP 例04 的附加文件,在候选人编辑和 5.4 投影中保持了描述和完整的字符。402OA3的隔离npm轮子拒绝了未知的家庭,必定指定,该文件声称已执行的文件。候选方案和公开配置方案也拒绝了未知家庭和强制指定,本文方面的条件确认由Reader审查。接下来的项目将符合包括未知文件在内的固定 5.4 输入,转移评论提取、历史恢复和升级到候选版本的条件。Studio 实际产品未被验证。

<a id="2026-11-28--共有素材修正版を配布検証し未束縛素材の保持を照合"></a>
## 2026-11-28 — 共享资产 修正版分配验证,并遵守不受绑定资产的保留

新 npm 轮子隔离引入,共享资产的 5.4 投影、草案和候选方案、公开配置和 Studio 接收数据进行验证。未宣布的无束缚二元资产在曲名编辑和5.4投影后保持在完整的字符串,ZIP存储相同的字符串未宣布,两SDK都拒绝了。结果的重组也经过了。分布记录 `artifacts/sdk-distribution-402OA3/verification.json`是的。接下来的项目将以候选人的标准本文和考试来匹配已知补充文件和未知文件的兼容性界限。Studio 实际产品未被验证。

<a id="2026-11-28--候補ostfpの共有素材を54投影で保持"></a>
## 2026-11-28 — 支持OSTFP的共享资产保持在 5.4 投影中

由于候选人的OSTFP 5.4 投影中适用了单核心资源限制,因此在两个 SDK 中修改了使用候选人包的本地封锁。Core 和 Expression 引用相同资产的输入中,曲名编辑和 5.4 投影后,双方保持了连接和资产,两SDK 的输出 SHA-256 相匹配。单人投影通常拒绝,因为不使用本地束缚。接下来的项目是新SDK的隔离分配验证,以及未知成员的保留条件。Studio 实际产品未被验证。

<a id="2026-11-28--候補素材束縛の参照元を照合"></a>
## 2026-11-28 — 候选人 Asset 附带的参考来源

候选人Expression的词汇资产从宣布的参考来源解决。LOpmog的隔离npm 轮子拒绝从其他文件和大字母小字母的不同路径获得。候选人ZIP也拒绝了其他文件、大小字母不一致、未宣言资源、束縛重复和未宣言资产的5个案件。规格草案中列出参考规则。接下来的项目将相同的资产与多个文件共享的情况和未知成员的持有范围进行候选考试。Studio 实际产品未被验证。

<a id="2026-11-28--候補manifestと実scoreの照合を追加検証"></a>
## 2026-11-28 — 候选人Manifest和真实Score的合并额外验证

宣布候选人版本的Manifest,固定5.4,草案,不同格式的Score存储,并在记录中更新和保持黑客的情况下创建了6个案例。Manifest单元合并,实Score不合适的候选人和公开配置计划确认。LOpmog的隔离npm 轮子拒绝了所有案件。接下来的项目将以标准本文安排在ZIP内以外的参考和依赖关系,并与合适考试的对象相匹配。Studio 实际产品未被验证。

<a id="2026-11-28--候補アクティブ文書6役割の版とハッシュを照合"></a>
## 2026-11-28 — 候选人 活跃文件 6 角色版和哈希相结合

生产、表达、DSP、准备分布式会议、Generation・Reproducibility证据的文件本质被交换为草案版,并检查了是否保持和更新了描述的黑客。在LOpmog的隔离npm 轮子中,两者都拒绝了12个案例,诊断代码也一致。候选方案和公开配置方案也拒绝了不合适的文档版本。整个分销过程和Studio的实际产品在该项目中未重新运行。接下来的项目是实际的Score版本和Manifest的Score描述品不同时的测试,并规范本文的参考规则安排。

<a id="2026-11-28--候補manifestとscoreの版結合を照合"></a>
## 2026-11-28 — 候选人Manifest和Score的版本合并

固定 5.4 , 草案, 候选人 Manifest 版本和 Score 版本的 9 组, 与 LOpmog 的隔离npm 轮子, 候选人 计划, 公共配置 计划进行比较。候选人 2.0.0 和 Core 6.0.0 的组仅通过候选人的下载路径接受。标准草案中添加了6个活跃文件的角色表。接下来的项目将与候选人Manifest的描述子和实际Paylood版·哈什相匹配的条件相匹配,其余角色。Studio 实际产品未被验证。

<a id="2026-11-28--公開配置の実スキーマで候補版の組み合わせを検証"></a>
## 2026-11-28 — 以公开配置的实体方案查看候选版的组合

候选匹配测试将公开配置的计划ID和结构与候选团合并,以便在实际文件中进行相同的接受/拒绝案例。使用 LOpmog 的隔离npm 轮子的候选人考试通过。改变了核心的版本,并拒绝了该文件的目录和长度更新的配置不一致。这一变更后,整个分配程序尚未重新执行。下项目将候选形式的版本合并和继承条款集成到标准本文中,并符合产品的返回条件。

<a id="2026-11-28--配布検証の入力草案を現行ソースと照合"></a>
## 2026-11-28 — 与现有来源相匹配的分布验证草案

在分布验证计划指定时,确保输入的副本与现有来源重生草案相匹配。将添加、缺少、内容差的文件列出并在进入SDK构建之前完成。在旧带中,他们确认并拒绝了Expression和Portable DSP的两个文件。在现行带中,两分布SDK的合适性测试、计划测试和保存成果的重新审查经过。分布记录 `artifacts/sdk-distribution-LOpmog/verification.json`是的。接下来的项目是6.0候选人的公开ID和版连接确认的标准本文和图书馆的整合确认。

<a id="2026-11-28--曲名編集後の互換投影を配布cliで照合"></a>
## 2026-11-28 — 曲名编辑后兼容投影分布在CLI

创建了一个候选人从固定移动 DSP 例04 ,并应用了同一曲名编辑在单个OSTF和OSTFP中的同一分数。在隔离npm 轮子中,确认单个 5.4 投影将返回与包 5.4 投影相同的分数。SDK应对表中添加了两条路线的适用条件。在现有来源中,创建了18个草案、候选15个计划,并通过了分布SDK的合适测试和成果的重新审查。在旧的生成草案中,由于Expression DSP的测试失败,则从同一支检查输出中描述了重生程序。分布记录 `artifacts/sdk-distribution-quNkvA/verification.json`是的。接下来的项目是检查对象和现有生产计划的相同性在分配验证开始时确认。Studio 实用产品未经验证。

<a id="2026-11-28--配布converterから候補単体ostfの曲名を編集"></a>
## 2026-11-28 — 從分布Converter編輯候選單位OSTF的曲名

兩個轉換器 `set-candidate-core-title` 添加了。在隔离npm 轮子,输入和输出识别器,同一编辑的候选人OSTFP的Score与完整的比特一致,确认现有输出的非上写。规格草案明确了身份和变更对象。分布记录 `artifacts/sdk-distribution-Dd3uV2/verification.json`是的。接下来的项目是候选人的转移、兼容性考试和标准和SDK的响应表的重新审查。Studio 实际产品的行程未被验证。

<a id="2026-11-28--候補の単体ostfを両sdkでタイトル編集"></a>
## 2026-11-28 — 候选人的单一OSTF编辑标题在两个SDK

添加了 TypeScript 和 Python 专门为候选人 Core 的标题编辑。在 Portable DSP 接收数据中,Unicode 标题的输出与 SDK 的两个字符一致,并确认原始标题的完整字符保持和不同输入识别的拒绝。TypeScript 构建和现有单个Score 接收检查器也通过了。Studio 真实产品和分发包中的新 API 未被验证。接下来的任务是连接到Converter和分配验证。

<a id="2026-11-28--studio受入チェッカーで候補の単体ostfを検証"></a>
## 2026-11-28 — 在 Studio 接收检查器中,单个OSTF 对候选人进行检查

工作室的现行工作仍在继续。 `7e1dbd8`是的。预览的Manifest接收范围为1.2.0,候选人的实际产品旅行未被验证。已有的标题编辑检查器也符合单个OSTF,接受了由TypeScript SDK创建的编辑单个Score和OSTFP,并确认拒绝与预期的标题不同单个Score。包装方面还确认了2个资产和1个历史记录。接下来的项目是采用可连接 Studio 的候选读者连接的建筑物中的实际 I/O,并建立独立推进的标准和SDK的合适范围。

<a id="2026-11-28--候補出典のrender再検証を配布cliから実行"></a>
## 2026-11-28 — 從 CLI 發布的候選人來源的 Render 重新檢查

兩個轉換器 `verify-candidate-render-projection` 添加了。在隔离安装的npm 轮子,从嵌入式 5.4 投影中结合候选人和Render,并确认通过 SDK.STALE_ARTIFACT 拒绝不同的候选人。分布记录 `artifacts/sdk-distribution-8KPC7T/verification.json`是的。在此执行中,没有进行Skyma一组测试和Studio实产品的旅行。下一篇 工作将重新确认产品转型前提,优先考虑缺乏协调。

<a id="2026-11-28--54保存renderの候補出典を再検証"></a>
## 2026-11-28 — 5.4 保存Render的候选人来源重新审查

两SDK的Render投影验证添加了候选OSTFP的指定。将源 ZIP 结合起来,重新投影和比较 5.4 的所有成员。在共享测试中,两SDK确认了内置证据的转换重演,同时也确认了单一验证和单一验证的一致性。隔离npm和wheel的分配检查也通过了。分布记录 `artifacts/sdk-distribution-ri95Zj/verification.json`是的。新的候选人来源选项在源的共享考试中被确认。接下来的项目是将 5.4 输出的候选人来源验证添加到 Converter CLI。

<a id="2026-11-28--候補ostfpの保存renderを54へ投影"></a>
## 2026-11-28 — 候选人将OSTFP保存的Render投向5.4

兩個SDK,從草案歷史完全可重複的候選人ZIP,保持保存音量,重新連結到5.4的Score。从TypeScript的共享转换测试,Python也呼吁,并确认了内置证据的SHA-256一致性输出,完全保持声音,后编辑的候选人的拒绝。TypeScript 建筑也经过了。该项目的分发包和Studio实品的流量未被验证。接下来的项目是从 5.4 输出中符合候选人来源的验证 API。

<a id="2026-11-28--準備済みセッションの投影を両配布cliから実行"></a>
## 2026-11-28 — 從兩個分布的CLI進行準備會議的投影

`project-candidate --prepared-session FILE.json` 添加了。隔离安装的npm和wheel指定相同的参与者列表和文档上限,并确认 5.4 ZIP、0.7 Snapshot ID 和旧Visit 的 anchor 相匹配。分布记录 `artifacts/sdk-distribution-bWNDdA/verification.json`是的。接下来的项目将确定候选人保存版的存储Render在5.4投影时的历史和证据合同。

<a id="2026-11-28--候補の準備済みセッションを54へ投影"></a>
## 2026-11-28 — 候选人准备的会议投影到 5.4

候选人OSTFP的两个SDK中,添加了0.7投影,以揭示参与者。候选人的参与者,状态,计划和分数参考,两SDK返回了相同的5.4 ZIP ID。与固定参与者列表不同的指定在TypeScript考试中被拒绝。编辑和运营期间的转会未能解决。接下来的项目将使分布CLI能够指定参与者和上限。

<a id="2026-11-28--候補証拠の保持と抽出を配布cliで検証"></a>
## 2026-11-28 — 持有和提取候选人证据的分布通过CLI验证

兩個轉換器,在超過 5.4 投影時返回錯誤的證據的識別信息,並添加了從候選 ZIP 指定的證據以完整的字段提取的路徑。在隔离npm 轮子中,拒绝了比总数少于 1 位以上的上限,报告在总数相同的上限,提取数据和候选人原件的完整位保持。分布记录 `artifacts/sdk-distribution-LHYww2/verification.json`是的。接下来的项目将为已准备的会议的 5.4 兼容投影提供候选版本。

<a id="2026-11-28--候補ostfpの54投影で埋込証拠を保持"></a>
## 2026-11-28 — 持有候选人OSTFP 5.4 投影的嵌入证据

保留证据的最高限度已公布给两SDK候选人OSTFP投影API。Generation 和 Reproducibility 的完整工作将从候选人原件分开, 5.4 输出除证据成员外。候选人15计划的合适性测试重新进行,两SDK的输出SHA-256一致,总位数接受了任何指定,并确认拒绝1位缺点。接下来的项目将公布从分布CLI保持证据的投影路径。

<a id="2026-11-28--候補ostfpの54投影を配布cliで検証"></a>
## 2026-11-28 — 候选人OSTFP的5.4投影分布在CLI验证

`ostf-convert project-candidate` 已公开。从编辑的候选人OSTFP,隔离安装的npm 轮子的两 CLI 返回了相同的 5.4 输出、版本、识别信息和遗弃历史ID。还确认了现有输出能力的非上写。分布记录 `artifacts/sdk-distribution-yLs2if/verification.json`是的。接下来的项目将安排与 5.4 投影相结合的路径,而不会破坏候选人的入门证据。

<a id="2026-11-28--候補ostfpの現行状態を54へ投影"></a>
## 2026-11-28 — 候选人OSTFP的现状向5.4投影

兩個SDK加入了候選OSTFP的5.4投影。固定案例04 随后编辑的候选人投影,编辑的标题,资产的完整工作,历史遗弃ID,两SDK的输出SHA-256一致确认。通过TypeScript确认与候选人的嵌入证据的投影将被拒绝。CLI 分配不符合。接下来的项目将候选人OSTFP投影连接到CLI。

<a id="2026-11-28--候補coreから固定54への投影"></a>
## 2026-11-28 — 候选人从核心向固定 5.4 投影

SDK 和 Converter 都添加了 5.4 个单一候选 Core 的投影。在隔离分配CLI中,投影了固定案例04的候选人,并与原来的5.4 得分相匹配。无法重复版本的Unicode滑板的例子,CLI都拒绝了,并没有产生出力。分布记录 `artifacts/sdk-distribution-7gdiv3/verification.json`是的。接下来的项目将为候选人OSTFP整体进行5.4投影可否诊断。

<a id="2026-11-28--studio受入用データに単体の候補ostfを追加"></a>
## 2026-11-28 — 将单个候选人OSTF添加到 Studio 接收数据中

接受候选人在OSTFP中与Score同位单位OSTF输出,并添加到预期值和分配验证记录的对象。保存的npm版本的两种Validator模式都返回了相同长度和SHA-256。使用过去的分配记录的试用复印件经过更新后的照,拒绝将单一OSTF更换为相同长度。这一次,分布式重建和Studio产品没有进行。接下来的项目将对符合候选形式的产品进行两份文件验证。

<a id="2026-11-28--単体ostfの候補変換を両配布cliに追加"></a>
## 2026-11-28 — 单个OSTF的候选转换添加到两分配CLI

`ostf-convert migrate-candidate-core` 已公开。在隔离npm 轮子考试中,从同一草案Score的候选OSTF的完整工作和身份信息一致。还确认了现有输出的非上写和拒绝输入已候选版本并不会创造新的输出。分布记录 `artifacts/sdk-distribution-EpK1EU/verification.json`是的。接下来的项目将单一OSTF的输入和预期值添加到Studio接收数据中。

<a id="2026-11-28--配布validatorで単体の候補coreを検査"></a>
## 2026-11-28 — 分布 Validator 单个候选人 Core 检查

`--candidate-core` 我把它添加到两个CLI。在隔离安装的npm和wheel,从固定案例04的候选OSTFP获得的单核心版本、长度、SHA-256将是相同的报告,草案Core确认将是SDK.UNSUPPORTED_FORMAT。分布记录 `artifacts/sdk-distribution-PUs9wX/verification.json`是的。这次,我们进行了CLI、OSTF Tools和Render分布测试。接下来的项目将在CLI上公布单一Core的候选版转换。

<a id="2026-11-28--公開用スキーマ配置を配布工程で再検証"></a>
## 2026-11-28 — 公用斯基马配置,分配项目重新检查

添加了公开配置的目录、长度、SHA-256、ID和配置通道、参考点相匹配的测试。在隔离分配测试中同时产生,并在AJV中编写了15个图表。已保存 `artifacts/sdk-distribution-jfvKXa` 在npm、wheel、草案、候选人、公开配置和Studio接入入力重新结合。更改的候选人Core被拒绝。公开URL的分配和产品接收未进行。

<a id="2026-11-28--公開予定のスキーマ配置をローカル生成"></a>
## 2026-11-28 — 将预定的计划安排为本地制作。

`--candidate-public-layout` 在公开计划的ID输入方案,创建了完整的拜特的继承文件,识别信息目录。创建的16个文件的长度与SHA-256相匹配,并以15个图表标记的ID注册到Ajv并非线编辑。现有草案的制作和审计也通过了。URL 已未完成。接下来的项目将将重新审查保存的公共用途配置的测试纳入分配项目。

<a id="2026-11-28--候補スキーマの公開予定idをオフラインで検証"></a>
## 2026-11-28 — 候选人计划的公开ID在线验证

候选人15个计划以当地名称和公开的ID为Ajv注册,并与参考解决方案和现有接受拒绝案例相匹配。公开ID的重复也被检查,并保持了固定 5.4 的现有 ID。在SDK中,候选人转移和编辑考试重新进行。URL 已未完成。接下来的项目是公开配置文件的本地生成和验证。

<a id="2026-11-28--候補ostfpのタイトル編集を配布cliで検証"></a>
## 2026-11-28 — 候选人OSTFP的标题编辑分布在CLI验证

兩個轉換器 `set-candidate-score-title` 添加了。隔离安装的npm和wheel编辑相同的候选输入,并确认报告和输出ZIP的完全一致性,重新阅读,拒绝现有输出。npm 输出也交给了 Studio 接收比较工具,确认有 2 个资产和 1 个历史记录。分布验证记录 `artifacts/sdk-distribution-riPrEf/verification.json`是的。产品未实施。接下来的项目是产品侧候选人阅读和保存路径的连接。

<a id="2026-11-28--両sdkで候補ostfpのscoreタイトルを編集"></a>
## 2026-11-28 — 在SDK中编辑候选OSTFP的Score标题

已连接候选人Reader与现有Score meta数据编辑和重新绑定处理。从固定例04中产生的候选人编辑为SDK,并确认出力ZIP的SHA-256一致和资产历史的完整工作保留。与嵌入式证据的编辑在TypeScript测试中被拒绝。接下来的项目将连接到CLI,可以从产品侧呼叫候选编辑。

<a id="2026-11-28--studio再保存の比較ツール"></a>
## 2026-11-28 — Studio 重新保存的比较工具

Portable DSP 例04 的Score 标题仅更改的接收案例添加。在候选人阅读器中测试束缚,并比较其他得分值、伴侣内容、2个资产和1个历史的完整工作。SDK创建的对比输出成功,拒绝指定标题不同。在工作室产品中未进行操作。接下来的项目将符合候选形式的产品输出转移到这个比较工具。

<a id="2026-11-28--studio受入用入力を配布検証記録に関連付け"></a>
## 2026-11-28 — Studio 接收入口输入与分配验证记录相关

隔离分配SDK的CLI,保存Render的历史重复,草案和候选人的合适性考试在同一执行验证。从 npm 接收候选人OSTFP 和预期值产生,`artifacts/sdk-distribution-d1vsXN/verification.json` 记录了身份信息。保存后一次性检查经过,拒绝对候选人OSTFP的相同长度进行更改。在工作室产品中未进行执行。接下来的项目将通过处理候选形式的产品路径进行入用入量测试。

<a id="2026-11-28--配布converterで候補renderの再発行と履歴照合"></a>
## 2026-11-28 — 分配Converter 重新发行候选人Render 和历史记录

隔离安装的npm和wheel的Converter,输入了同样的OSTFP草案,包括保存Render和嵌入证据。两方都产生了相同的候选人ZIP,并验证了从指定历史的完整重复。已修改的Manifest双方都拒绝了STALE_ARTIFACT。分布验证记录 `artifacts/sdk-distribution-DVNzhI/verification.json`是的。接下来的项目将反映分布CLI和候选方案的正式版本候选人的组合在产品接收文件中。
