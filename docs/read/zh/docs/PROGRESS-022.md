<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-022.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-022.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-022.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-022.md)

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

[全部记录](PROGRESS.md) · 2101–2200

<a id="進捗アーカイブ014の全100件を4言語の索引に掲載"></a>
## 将档案 014 全部 100 条记录列入四种语言索引

翻译了 1390–1400 关于 VST3 提案、撤销和重做后的保存冲突及 Windows VST3 通知回放的记录。档案 014 的全部 100 条记录已加入四种语言索引。下一步从 2025 处理档案 021。正式发布仍暂缓。

<a id="進捗アーカイブ014のvst3通知と再接続を4言語化"></a>
## 核对档案 014 的 VST3 通知与重连

涉及 VST3 通知路由、乱序修订、读取范围变更及重连前后编辑提案验证的记录 1380–1389 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="進捗アーカイブ014の保存引き継ぎと再試行を4言語化"></a>
## 核对档案 014 的保存交接与重试

涉及 JavaScript 与 Python 之间的 OSTFP 交接、协调器停止后的保存确认、用保留的 ZIP 重试以及核对 VST3 Tool 视图的记录 1370–1379 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="進捗アーカイブ014の外部再読込と保存競合の復旧を4言語化"></a>
## 核对档案 014 的外部重载与保存冲突恢复

涉及 OSTFP 重载、保存响应丢失后查询、保护未保存编辑以及冲突后显式丢弃与重载的记录 1361–1369 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="進捗アーカイブ014のvst3同期とostfp保存undoを4言語化"></a>
## 核对档案 014 的 VST3 同步及 OSTFP 保存与撤销

涉及保存结果查询、VST3 订阅替换、Core 与含音频素材 OSTFP 的保存、撤销和同步的记录 1352–1360 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="進捗アーカイブ014の認証付き復帰とsqliteの保存確認を4言語化"></a>
## 核对档案 014 的认证恢复与 SQLite 保存确认

涉及经认证 HTTP 的生成作业恢复与取消、跨进程共享会话及 SQLite 保存冲突与回执的记录 1344–1351 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="進捗アーカイブ014のdaw図解と生成依頼の復帰を4言語化"></a>
## 核对档案 014 的 DAW 图解与生成请求恢复

涉及 DAW 扩展图解、AI 连接、Generation Exchange 恢复与 API 索引的记录 1336–1343 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="閲覧版検査で不足するアーカイブの範囲を表示"></a>
## 在阅读版检查中报告档案缺失范围

阅读版检查现在逐个核对档案的记录数量和索引范围。涉及 DAW 扩展、读取与同步以及共享会话的记录 1332–1335 已加入四种语言翻译目录。正式发布仍暂缓。

<a id="進捗アーカイブ022を完成させ4言語の索引に掲載"></a>
## 补全档案 022 并列入四种语言索引

完成 2180 之后最后一批记录的翻译，并生成四种语言的档案页面及索引。正式发布仍暂缓。

<a id="進捗アーカイブ022の生成保存済みオートメーションを4言語化"></a>
## 核对档案 022 的生成与已保存自动化

在 `develop` `12a77e3c`。记录 2171–2180 涉及一阶高通、3/4 和 6/8 生成、已保存自动化、保存竞争时的恢复及多设备重载。前 80 条以四种语言呈现，核对 320 个标题、188 个本地链接、112 个锚点、252 处外部 URL、代码和主要数值。未验证外部 URL 可用性。缺失片段从 117 降至 60。下一步从 2181 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022のauv3clap保存証跡とdspの記録を4言語化"></a>
## 核对档案 022 的 AUv3、CLAP 保存证据与 DSP

在 `develop` `f03e2bad`。记录 2181–2170 涉及在同一 OSTFP 保存 AUv3 与 CLAP、重启和撤销的证据，Portable DSP 的 FIR、限制器和音源，以及离线生成。前 70 条以四种语言呈现，核对 280 个标题、184 个本地链接、112 个锚点、252 处外部 URL、代码和主要数值。未验证外部 URL 可用性。缺失片段从 186 降至 117。下一步从 2171 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022のpcm24試聴と混在プラグイン検証を4言語化"></a>
## 核对档案 022 的 PCM24 试听及混合插件测试

在 `develop` `ff0269f2`。记录 2151–2192 涉及 PCM24 反转、极性与直流校正、CLI 和 MCP 串联、带制作路由的 OSTFP 试听，以及 VST3、CLAP、AUv3 混合参考编辑、撤销和保存。前 60 条以四种语言呈现，核对 240 个标题、176 个本地链接、108 个锚点、244 处外部 URL、代码及主要数值。未验证外部 URL 可用性。缺失片段从 315 降至 186。下一步从 2181 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022の共通応答とwavコンテナの検証を4言語化"></a>
## 核对档案 022 的共用响应与 WAV 容器

在 `develop` `f14d8d58`。记录 2141–2150 涉及 Python 与 JavaScript 共用响应定义，以及 32 位 WAV 容器内 24 个有效位的增益、淡变、归一化、裁剪、声道处理、拼接和补静音。前 50 条以四种语言呈现，核对 200 个标题、144 个本地链接、84 个锚点、204 处外部 URL、代码和主要数值。未验证外部 URL 可用性。缺失片段从 459 降至 315。下一步从 2151 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022のpcm24処理とostf-tools応答検証を4言語化"></a>
## 核对档案 022 的 PCM24 处理与 OSTF Tools 响应验证

在 `develop` `b525afd8`。记录 2131–2140 涉及 PCM24 FIR、饱和、压缩器和峰值限制器、音源渲染及测量，以及 OSTF Tools 目录、即时编辑和撤销验证。前 40 条以四种语言呈现，核对 160 个标题、104 个本地链接、52 个锚点、168 处外部 URL、代码及主要数值。未验证外部 URL 可用性。缺失片段从 585 降至 459。下一步从 2141 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022の旧c-abi互換性とpcm24ディレイを4言語化"></a>
## 核对档案 022 的旧 C ABI 兼容性与 PCM24 延迟

在 `develop` `a1b5d26a`。记录 2121–2130 涉及旧 C ABI 功能、源码 ZIP 构建、已安装库的 C、C++ 和 Python 使用、公开导出与 PCM24 固定延迟。前 30 条以四种语言呈现，核对 120 个标题、64 个本地链接、24 个锚点、132 处外部 URL、代码和主要版本号。未验证外部 URL 可用性。缺失片段从 687 降至 585。下一步从 2131 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022の権限取り消しとwav処理を4言語化"></a>
## 核对档案 022 的权限撤销与 WAV 处理

在 `develop` `0fdc95da`。记录 2111–2120 涉及 MCP 审批中或 SQLite 准备撤销后的权限撤销、OSTFP 保存、MusicXML 证据与独立 Portable DSP WAV 处理。前 20 条以四种语言呈现，核对 80 个标题、48 个本地链接、16 个锚点、72 处外部 URL、代码和主要数值。未验证外部 URL 可用性。缺失片段从 786 降至 687。下一步从 2121 继续。正式发布仍暂缓。

<a id="進捗アーカイブ022の試聴とプラグイン権限を4言語化"></a>
## 核对档案 022 的试听与插件权限

在 `develop` `5c5eca08`。记录 2101–2110 涉及选择作曲轨道与鼓槽、CLI 与 MCP 试听、VST3 同步证据和 VST3、CLAP、AUv3 只读权限。跨档案链接保持读者语言。核对 40 个标题、20 个本地链接、12 个锚点和 16 个跨档案目标，32 处外部 URL 与原文一致，未验证可用性。022 缺失片段从 882 降至 786。001–021 批量重生成报告缺失 1371 个目录片段。下一步从 2111 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019の全100件を4言語の索引に掲載"></a>
## 将档案 019 全部 100 条记录列入四种语言索引

在 `develop` `be5f7305`。已翻译 1891–1900，涉及 PCM24 补静音、拼接、声道拆分与合并、增益、归一化、淡变、裁剪、单声道转换、极性与去直流。生成 100 条记录及四种语言索引，未缺翻译。检查 400 个标题、448 个本地链接、384 个锚点、代码与主要数值。全量检查覆盖 588 页，因档案 022 与索引缺失报告八项失败。下一步从 2101 开始档案 022，缺失 882 个片段。正式发布仍暂缓。

<a id="進捗アーカイブ019のカタログ同期とpcm24対応を4言語化"></a>
## 核对档案 019 的目录同步与 PCM24

在 `develop` `4bedede1`。记录 1881–1890 涉及设备目录修订、授权差异与重试、断开后的拒绝、通知待发时取回结果、WAV 峰值因数以及 PCM24 分析、提取与反转。前 90 条以四种语言呈现，核对了 360 个标题、368 个本地链接、344 个锚点、代码与实测值。缺失片段从 177 降至 90。下一步从 1891 继续。档案 022 与全量阅读版检查尚未完成。正式发布仍暂缓。

<a id="進捗アーカイブ019のパラメーター再照会と68拍子を4言語化"></a>
## 核对档案 019 的参数重查与 6/8 拍

在 `develop` `17b1d83e`。记录 1871–1880 涉及识别增益目标、目录变化时的 Apply 和撤销、6/8 拍及 Provider 拍号、CLAP 重查和 VST3 参数重命名。前 80 条以四种语言呈现，核对了 320 个标题、328 个本地链接、304 个锚点、代码与版本。档案 019 缺失片段从 249 降至 177。下一步从 1881 继续。档案 022 与全量阅读版检查尚未完成。正式发布仍暂缓。

<a id="進捗アーカイブ019の複数デバイス保存と再読込を4言語化"></a>
## 核对档案 019 的多设备保存及重载

在 `develop` `5f48245a`。翻译目录新增 10 条记录（1861–1870），涵盖 VST3 与 CLAP 共用 OSTFP 保存目标、识别同一产品的不同实例、外部保存的重载与回滚、CLAP 音符音量实测、6/8 生成及按语义 ID 发现增益。四种语言呈现 70 条记录，核对 280 个标题、288 个本地链接、276 个文档锚点、标识符、数值和代码。档案 019 缺失片段从 330 降至 249。下一步从 1871 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019の点の挿入削除と複数デバイス同期を4言語化"></a>
## 核对档案 019 的点插入、删除及多设备同步

在 `develop` `9e3d5824`。翻译目录新增 10 条记录（1851–1860），涵盖插入、删除与撤销已保存自动化点、同时处理 VST3 和 CLAP 的参考宿主、按连接隔离权限和结果，以及提交后发布视图。四种语言呈现 60 条记录，核对 240 个标题、244 个本地链接、240 个文档锚点、标识符、数值和代码。档案 019 缺失片段从 423 降至 330。下一步从 1861 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019の保存競合と応答消失からの復元を4言語化"></a>
## 核对档案 019 的保存冲突与响应丢失恢复

在 `develop` `11fb2959`。翻译目录新增 10 条记录（1841–1850），涵盖保存冲突后的音频恢复、取回 Apply 和撤销的保存响应、重新打开与同步实机插件、带类型提案验证 API 和插入已保存自动化点。四种语言呈现 50 条记录，核对 200 个标题、204 个本地链接、200 个文档锚点、标识符、数值和代码。档案 019 缺失片段从 492 降至 423。下一步从 1851 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019の保存競合再送権限失効を4言語化"></a>
## 核对档案 019 的保存冲突、重试与权限失效

在 `develop` `5590623b`。翻译目录新增 10 条记录（1831–1840），涵盖保存冲突或撤销后重新获取 VST3 提案、通用数值编辑与精度拒绝、并发重试仅应用一次、按连接授权，以及将已提交状态保存至 OSTFP 并同步。四种语言呈现 40 条记录，核对 160 个标题、164 个本地链接、160 个文档锚点、标识符、数值和代码。档案 019 缺失片段从 579 降至 492。下一步从 1841 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019の保存済みオートメーションとvst3-toolを4言語化"></a>
## 核对档案 019 的已保存自动化与 VST3 Tool

在 `develop` `9880dc4d`。翻译目录新增 10 条记录（1821–1830），涵盖 VST3 和 CLAP 已保存自动化轨的播放、块边界与定位、保存冲突时的编辑和撤销，以及实机 VST3 Tool 同步和提案。四种语言呈现 30 条记录，核对 120 个标题、124 个本地链接与锚点、标识符、数值和代码。档案 019 缺失片段从 687 降至 579。下一步从记录 1831 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019のパラメーター型とブロック自動化を4言語化"></a>
## 核对档案 019 的参数类型与分块自动化

在 `develop` `fce1b5c9`。翻译目录新增 10 条记录（1811–1820），涵盖 VST3 Project Sync 传输、带类型的目录与提案、VST3 和 CLAP 布尔及选项值、CLAP 分块自动化。20 条记录以四种语言呈现，核对 80 个标题、84 个本地链接与锚点、标识符、数值及代码。档案 019 缺失片段从 804 降至 687。下一步从记录 1821 继续。正式发布仍暂缓。

<a id="進捗アーカイブ019のプラグイン状態とproject-syncを4言語化"></a>
## 以四种语言核对档案 019 的插件状态与 Project Sync

在 `develop` `3276bf29`。翻译目录新增 10 条记录（1801–1810），涵盖 OSTF Tools 模拟参数、VST3 和 CLAP 音频对照、OSTFP 状态保存和恢复、SQLite 保存竞争及权限限定的 Project Sync 视图。四种语言呈现并核对 40 个标题、44 个本地链接与目标锚点。档案 019 缺失片段从 912 降至 804。下一步从记录 1811 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018の全100件を4言語で公開"></a>
## 以四种语言发布档案 018 全部 100 条记录

在 `develop` `11be9c1b`。已翻译记录 1781–1800，涉及逐音符增益与频率、和声小调、精确采样位置、CLAP Pitch Bend 及 6/8 的 Harmony 与 Rhythm。生成了全部 100 条记录和四种语言索引。017 与 018 的重新生成检查未发现缺失翻译。档案 018 核对了 400 个标题、432 个本地链接、328 个文档锚点、12 个外部链接、语言切换和标识符。全量阅读资料检查因缺少档案 019、022 与对应索引报告 12 项失败。下一步从 1801 继续档案 019。正式发布仍暂缓。 [档案 018](PROGRESS-018.md)

<a id="進捗アーカイブ018の3パート編曲とノート別ゲインを4言語化"></a>
## 以四种语言核对档案 018 的三声部编曲与逐音符增益

在 `develop` `6f69a834`。翻译目录新增 10 条（1771–1780），涵盖 3/4 Phrase 生成、OSTFP 保存与包含鼓的试听、跨 SDK Biquad 核对、四小节编曲试听与比较图，以及逐音符增益。鼓试听章节增加了四种语言共用的链接目标。80 条记录共核对 320 个标题、312 个本地链接、284 个文档锚点、12 个外部链接、提交 ID 和版本。档案 018 缺失片段从 426 降至 279。下一步从记录 1781 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018の一次ハイパスと34生成を4言語化"></a>
## 以四种语言核对档案 018 的一阶高通与 3/4 生成

在 `develop` `941c757e`。翻译目录新增 10 条记录（1761–1770），涵盖 3/4 Harmony 试听、C++、C、Python、WAV 和 MCP 的一阶高通调用与实测，以及固定 3/4 的 Harmony Provider、Melody 和 Bass。四种语言呈现前 70 条记录，核对了 280 个标题、268 个本地链接、248 个文档锚点、12 个外部链接、提交 ID 和版本。档案 018 缺失片段从 555 降至 426。下一步从记录 1771 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018のtanh実測とharmonyの種子拍子を4言語化"></a>
## 核对档案 018 的 tanh 实测、Harmony 种子与拍号

在 `develop` `e37690e2`。翻译目录新增 10 条记录（1751–1760），涵盖 tanh 实测曲线与 WAV、MCP 处理、Harmony 种子、生成位置和显示小节编号，以及固定 3/4 和声。使用日文标题的链接无法跳转到其他语言的对应章节，因此为四种语言指南添加共用锚点。四种语言呈现 60 条已核对记录，检查了 240 个标题、228 个本地链接、212 个文档锚点和 12 个外部链接。档案 018 缺失片段从 699 降至 555。下一步从记录 1761 继续。正式发布仍暂缓。 [生成位置与小节编号](../../../MUSIC_GENERATION_ENGINE.zh.md#generation-bar-numbering)

<a id="進捗アーカイブ018のハードクリップとtanhサチュレーションを4言語化"></a>
## 核对档案 018 的硬削波与 tanh 饱和

在 `develop` `aed1eb10`。翻译目录新增 10 条记录（1741–1750），涵盖两小节 Phrase 试听、不同共享库的 MCP 立即停止支持、C++、C、Python、WAV 与 MCP 硬削波，以及独立 C++ tanh 饱和。四种语言呈现 50 条已核对记录，并检查 200 个标题、188 个本地链接、176 个文档锚点、12 个外部链接、提交 ID 和版本。档案 018 缺失片段从 831 降至 699。下一步从记录 1751 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018のwav合成2小節生成ノート即時停止を4言語化"></a>
## 核对档案 018 的 WAV 合成、两小节生成与立即停止音符

在 `develop` `97174507`。翻译目录新增 10 条记录（1731–1740），涵盖 WAV 合成内存分配与三平台验证、两小节 Phrase 生成，以及 C++、C、Python 和 WAV 的音符立即停止。四种语言呈现 40 条已核对记录，并检查 160 个标题、148 个本地链接、136 个文档锚点、12 个外部链接、提交 ID 和版本。档案 018 缺失片段从 975 降至 831。下一步从记录 1741 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018のclap音源と単体zipの記録を4言語化"></a>
## 以四种语言核对档案 018 的 CLAP 音源与独立 ZIP

在 `develop` `30d1e8da`。翻译目录新增 10 条记录（1721–1730），涵盖多声部 WAV 输出、CLAP 音源与处理时间测量、跨速度变化的试听、独立源码 ZIP 和变格终止。四种语言呈现 30 条已核对记录，并检查 120 个标题、120 个本地链接、108 个文档锚点、提交 ID 和版本。档案 018 缺失片段从 1110 降至 975。下一步从记录 1731 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018のディレイclap状態複数ボイスを4言語化"></a>
## 以四种语言核对档案 018 的延迟、CLAP 状态与多声部

在 `develop` `62f2efce`。翻译目录新增 10 条记录（1711–1720），涵盖音源与延迟混音、独立进程生成和声、保存和恢复 CLAP 音源增益及从 C++、C ABI 和 Python 使用多声部。四种语言呈现前 20 条已核对记录，并检查 80 个标题和链接、链接锚点、提交 ID 与版本。档案 018 缺失片段从 1245 降至 1110。下一步从记录 1721 继续。正式发布仍暂缓。

<a id="進捗アーカイブ018の単音音源とclapの記録を4言語化"></a>
## 以四种语言核对档案 018 的单音音源与 CLAP

在 `develop` `d007c04f`。翻译目录新增 10 条记录（1701–1710），涵盖单音音源的逐声道输出、CLAP MIDI 输入、从 C ABI、Python 与 MCP 调用、将 Phrase 应用于 OSTFP，以及 CLAP 限制器对次正规数的处理。四种语言呈现中核对了 40 个标题和链接、锚点、提交 ID 和版本。档案 018 缺失片段从 1371 降至 1245。下一步从记录 1711 继续。正式发布仍暂缓。

<a id="進捗アーカイブ017の全100件を4言語で公開"></a>
## 以四种语言发布档案 017 的全部 100 条记录

在 `develop` `804843cd`。翻译了记录 1681–1700，涉及前瞻限制、旋律、贝斯、节奏、Phrase 生成和独立正弦波音源。四种语言均生成全部 100 条记录及索引，缺失翻译为零。核对了 400 个标题、472 个本地链接、396 个文档锚点、244 个外部链接、语言切换和 SHA-256 值。下一步从记录 1701 处理档案 018，尚缺 1371 个片段。正式发布仍暂缓。 [档案 017](PROGRESS-017.md)

<a id="進捗アーカイブ017の独立コンプレッサーと和声生成を4言語化"></a>
## 以四种语言核对档案 017 的独立压缩器与和声生成

在 `develop` `366053c5`。翻译目录新增 10 条记录（1671–1680），涵盖经 C ABI、Python 和 MCP 使用独立压缩器，离线生成四小节和声，将结果应用至既有 OSTFP，以及 C++ 峰值限制器。四种语言呈现已核对的 80 条记录，检查了 320 个标题、348 个本地链接、316 个文档锚点、240 个外部链接及 SHA-256 值。档案 017 缺失片段从 354 降至 228。下一步从记录 1681 继续。正式发布仍暂缓。

<a id="進捗アーカイブ017のfirリミッター生成設計の記録を4言語化"></a>
## 以四种语言核对档案 017 的 FIR、限制器与生成设计

在 `develop` `c7599f96`。翻译目录新增 11 条记录（1660–1670），涉及 OSTFP 与 WAV 的 FIR 系数、立体声限制器及前瞻、独立压缩器和离线音乐生成设计。70 条已核对记录以四种语言呈现，核对了 280 个标题、308 个本地链接目标和保留的 216 个外部链接。档案 017 的缺失片段从 480 降至 354。下一步从记录 1671 继续，100 条齐备后生成各语言页面与索引。正式发布仍暂缓。

<a id="auv3とclapの保存再起動undoの証跡を確認"></a>
## 核对 AUv3 和 CLAP 保存、重启与撤销的证据

在 `develop` `ae85b84d`。macOS 混合格式测试通过。即时编辑与保存 OSTFP 后在新进程中重开两项测试均核对 AUv3 单声道 PCM、CLAP 立体声 PCM、两台设备保存的目标 ID 和撤销结果。CI 重新验证证据，并确认 GitHub Actions 中存在 `macos-au-clap-checkpoint` 产物。独立 DAW 和 AAX 尚未验证。分发 CI 的档案 017 尚需登记 480 个翻译片段。下一步从记录 1660 继续翻译与验证。正式发布仍暂缓。 [macOS 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [验证证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/artifacts/15988616486)

<a id="auv3とclapを同じostfpへ保存する参照試験"></a>
## AUv3 和 CLAP 保存至同一 OSTFP 的参考测试

在 `develop` `646248b5`。macOS 跨进程版通过。CI 新增测试，将 AUv3 与 CLAP 绑定不同设备 ID，保存到同一 OSTFP，重启进程后恢复并检查撤销。测试分别核对 AUv3 单声道和 CLAP 立体声，并记录已保存的设备 ID、原生状态和分发测试模块标识。下一步核对 macOS 保存结果与证据。Ubuntu 分发验证独立包后，仍报告四种语言的档案 017、018、019 和 022 缺失。正式发布仍暂缓。 [macOS 跨进程测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651319551/job/146087796685) · [Ubuntu 分发测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954556)

<a id="別プロセスから異なる形式のプラグインを編集する"></a>
## 从独立进程编辑不同格式的插件

在 `develop` `cf995af7`。macOS 在同一参考会话中验证 AUv3 和 CLAP，随后混合格式测试新增 `--pipe`。Windows VST3 与 CLAP 从另一进程协商通用请求并返回各插件的 Apply 和撤销结果。宿主核对审批时实际 PCM 及未操作设备内部状态，并确认客户端退出时两台设备均恢复。macOS 跨进程版已加入 CI。下一步核对该作业与分发 CI。正式发布仍暂缓。 [AUv3 与 CLAP 同一会话](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

<a id="異なるプラグイン形式を1つのセッションで編集してundoする"></a>
## 在同一会话中编辑不同格式的插件并撤销

在 `develop` `c944684a`。参考宿主测试依次编辑两个插件格式并撤销。Windows 的 VST3 和 CLAP 各自与 25% 增益下预期的全部 PCM 样本一致，撤销后恢复，另一设备的音频和内部状态字节保持不变。重试返回同一结果，每台设备的 Apply 和撤销各审批一次。macOS 对应的 AUv3 与 CLAP 测试加入 `tools-au-clap-reference`。此前 OSTFP 试听通过三平台 CI。分发测试因 API 到示例的旧行号失败，已重新生成引用。下一步检查混合测试与分发 CI。独立 DAW 验证和 AAX 接入条件仍待确认。正式发布仍暂缓。 [混合格式测试](../../../../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [此前 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47650300811)

<a id="制作ルーティング付きの生成フレーズをostfpに保存して試聴する"></a>
## 将带制作路由的生成乐句保存到 OSTFP 并试听

在 `0bdd7cbf`。OSTFP 试听通过 Windows、macOS 和 Ubuntu CI。JavaScript 和 Python 乐句示例新增 `--output-project`。Windows 两种语言保存的 3/4 示例完整输出一致，核对了声明的 Core 哈希、三条至主输出的路由和附件，并拒绝覆盖现有输出。经 MCP 将生成的 OSTFP 第 2 小节试听为 PCM24，与提取的独立 Core 生成的 WAV 逐字节相同，试听前后项目也一致。已安装 SDK 验证加入保存示例，并更新四种语言指南。下一步核对宿主 CI 和独立宿主或通用客户端的互操作。正式发布仍暂缓。 [带路由的作曲与试听](../../../MUSIC_GENERATION_ENGINE.zh.md) · [OSTFP 试听 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649854000)

<a id="ostfpのcoreスコアを開いて同じフレーズを試聴する"></a>
## 打开 OSTFP 内的 Core 乐曲并试听同一乐句

在 `d6bcf81e`。PCM24 试听通过 Windows、macOS 和 Ubuntu CI。直接渲染及 MCP 试听可读取 OSTFP 2.0 中 Manifest 声明的 Core 乐曲。Windows 上声明 `scores/reviewed.ostf` 的项目与独立乐曲产生相同音符程序。Core 哈希不一致在输出前被拒绝。MCP 为同一 PCM24 乐句生成逐字节相同的 WAV 并保留项目字节。四种语言指南已更新。下一步核对 CI 和含附属文档的 OSTFP。正式发布仍暂缓。 [试听生成乐句](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [PCM24 试听 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649356171)

<a id="生成したフレーズの試聴をmcpでpcm24にする"></a>
## 经 MCP 以 PCM24 试听生成乐句

Music Generation Engine 试听示例新增 `--sample-bits 24`。Windows 上仅按保存的力度渲染显示小节 13 的贝斯，MCP 块长 257 帧与直接渲染块长 4,096 帧的 90,000 帧立体声结果逐字节相同。核对了小于 PCM16 量化步长的非零样本、默认 PCM16、短音、自定义轨道 ID 和输出冲突。四种语言指南已更新。试听测试在原有 Ubuntu 之外加入 Windows 和 macOS CI。下一步核对宿主 CI 并让同一试听流程可读取 OSTFP 中的 Score。正式发布仍暂缓。 [试听生成的四个小节](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars)

<a id="cliとmcpをつないでpcm24を補正し出力を検査する"></a>
## 串联 CLI 和 MCP 校正并检查 PCM24

Windows 独立 MCP 测试先通过 CLI 裁剪 32 位容器中 24 个有效位的六帧立体声，从源位置 1 取四帧交给 MCP。直流校正和 0.5 增益得到峰值 `1 / 2^23` 与 `3 / 2^23`，并核对 RMS 和零均值。输出 PCM24 与独立预期逐字节相同，也核对了输入文件。四种语言指南说明如何发现输入格式并用 `artifact.name` 串联操作。此前 Ubuntu 与 Windows CI 通过，macOS 仍在核对。下一步核对串联 CI，并从 Music Generation Engine 和 OSTF Tools 计划中选择下一项互操作任务。正式发布仍暂缓。 [独立 WAV 指南](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [直流校正 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648704001)

<a id="32ビットコンテナのpcm24-wavのdcオフセットを補正する"></a>
## 校正 32 位容器内 PCM24 WAV 的直流偏移

在 `b8045d5e`。极性反转通过 Windows、macOS 和 Ubuntu CI。独立直流校正读取 32 位容器内 24 个有效位，减去各声道均值后写出三字节 PCM24。Windows CLI 核对饱和、正负小数舍入、空输入、跨块立体声和无效填充。MCP 校正均值为 59 和 −6 个 PCM24 量化单位的两声道，复查发现输出均值均为零。独立 WAV 操作统一了输入判定，并更新四种语言指南。下一步核对三平台 CI 及不使用 OSTF 文档的多操作串联。正式发布仍暂缓。 [直流偏移去除](../sdk/portable-dsp/README.md#center-a-wav-around-zero) · [极性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648197792)

<a id="32ビットコンテナのpcm24-wavの極性を直接反転する"></a>
## 直接反转 32 位容器内 PCM24 WAV 的极性

在 `65c73628`。帧反转通过 Windows、macOS 和 Ubuntu CI。独立极性反转读取 32 位容器内 24 个有效位，并写出三字节 PCM24。Windows 核对单声道、选择左或右声道、空输入及跨块饱和。未选声道的无效填充会取消输出。MCP 确认仅反转右声道时有一个饱和样本，混为单声道后残留一个 PCM24 量化单位。已更新四种语言指南。下一步核对三平台 CI 并扩展直流校正输入。正式发布仍暂缓。 [WAV 极性反转](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [帧反转 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647843150)

<a id="32ビットコンテナのpcm24-wavをフレーム単位で逆順にする"></a>
## 按帧反转 32 位容器中的 PCM24 WAV

在 `0502a8f5`。补静音通过 Windows、macOS 和 Ubuntu CI。独立反转读取 32 位容器内 24 个有效位，保留帧内采样及声道顺序并写出三字节 PCM24。Windows CLI 验证奇数字节单声道、空输入和 8,201 帧立体声。即使写出后续音频块后才发现首帧填充无效，也没有输出文件残留。MCP 两次反转后逐字节恢复源 PCM24。四种语言指南已更新。下一步核对反转 CI 和极性反转输入支持。正式发布仍暂缓。 [WAV 倒放](../sdk/portable-dsp/README.md#reverse-a-wav-in-time) · [补静音 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647475134)

<a id="32ビットコンテナのpcm24-wavに前後の無音を加える"></a>
## 为 32 位容器内的 PCM24 WAV 添加首尾静音

在 `6e3c77f9`。WAV 拼接通过 Windows、macOS 和 Ubuntu CI。独立补静音读取 32 位容器内的 24 个有效位，保持源采样值和声道顺序并写出三字节 PCM24。Windows 核对了奇数字节单声道、立体声、空输入、追加零帧和无效填充。MCP 在首部补 4,103 帧、尾部补一帧，从响应位置逐字节恢复源三帧。四种语言指南已更新。下一步核对 CI 并实现保持立体声声道顺序的帧反转。正式发布仍暂缓。 [添加静音](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav) · [拼接 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647113329)

<a id="異なる格納形式のpcm24-wavを再生順に連結する"></a>
## 按播放顺序拼接不同存储格式的 PCM24 WAV

在 `b1c4c890`。立体声合并通过 Windows、macOS 和 Ubuntu CI。独立 WAV 拼接支持混合打包 PCM24 和 32 位容器，条件是采样率、声道数和有效位相同。Windows CLI 核对单侧及双侧容器输入、奇数与偶数字节单声道、空输入与 4,097 帧立体声。任一输入填充无效均被拒绝且不输出。MCP 将两帧接在三帧后，并从返回位置提取后段，与源输入一致。四种语言指南已更新。下一步核对拼接 CI 并扩展补静音的输入。正式发布仍暂缓。 [WAV 拼接](../sdk/portable-dsp/README.md#append-one-wav-after-another) · [立体声合并 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646699187)

<a id="異なるコンテナのpcm24モノラルwavをステレオに結合する"></a>
## 将不同容器的 PCM24 单声道 WAV 合并为立体声

在 `d7707162`。降混和单声道提取通过 Windows、macOS 和 Ubuntu CI。独立立体声合并支持采样率与帧数相同的 PCM24 单声道 WAV，可混用三字节打包与 32 位容器。Windows 在 0 帧和 4,103 帧检查一侧或两侧采用容器的情况，并核对左右采样和各输入的容器宽度。字节数相同但帧数不同的输入被拒绝，任一后半段填充无效均不留下输出。MCP 也核对了混合输入与输出。四种语言指南已更新。下一步核对合并 CI，并扩展时间顺序拼接的输入支持。正式发布仍暂缓。 [立体声合并](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo) · [声道操作 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646343589)

<a id="32ビットコンテナの24有効ビットwavからモノラルを作る"></a>
## 将 32 位容器内 24 个有效位的 WAV 转为单声道

在 `e855b4b9`。裁剪通过 Windows、macOS 和 Ubuntu CI。降混和单声道提取直接读取 32 位容器中的 24 个有效位，输出单声道三字节 PCM24。Windows CLI 和 MCP 输出与打包输入一致。CLI 核对左右平均的正负小数、跨 4,096 帧提取，以及未选声道填充无效时不输出。四种语言指南已更新。下一步核对三平台 CI 并扩展兼容单声道合并为立体声的输入。正式发布仍暂缓。 [立体声降混](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [裁剪 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645878129)

<a id="32ビットコンテナの24有効ビットwavの前後をトリムする"></a>
## 裁剪 32 位容器内 24 个有效位的 WAV 首尾

在 `4ac3544b`。归一化通过 Windows、macOS 和 Ubuntu CI。独立裁剪读取 32 位容器中的 24 个有效位，将保留区间写为三字节 PCM24。Windows CLI 剔除正好处于阈值的首尾，保留内部静音和源起点，并核对跨 4,096 帧立体声、空数据和被裁区域内的无效填充。MCP 从五帧输入的第 1 帧起输出三帧，核对了后续淡变的采样值。四种语言指南已更新。下一步核对裁剪 CI 并扩展立体声转单声道的输入支持。正式发布仍暂缓。 [WAV 裁剪](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav) · [归一化 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645532673)

<a id="32ビットコンテナの24有効ビットwavのピークをそろえる"></a>
## 归一化 32 位容器中 24 个有效位的 WAV

在 `8f02bc1e`。淡变通过 Windows、macOS 和 Ubuntu CI。独立归一化测量 32 位容器内 24 个有效位的峰值，并写出三字节 PCM24。Windows CLI 和 MCP 对峰值为 `2^-22` 的短输入得到整数 `2097152, -1048576`，实测峰值 `0.25`。核对了不对称端点、静音、空数据、后续处理块的立体声峰值与无效填充。四种语言指南已更新。下一步核对归一化 CI，并让裁剪支持该输入且保留原帧位置。正式发布仍暂缓。 [WAV 归一化](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak) · [淡变 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645173479)

<a id="32ビットコンテナの24有効ビットwavを直接フェードする"></a>
## 直接对 32 位容器中 24 个有效位的 WAV 淡入淡出

在 `fac2002e`。增益变更通过 Ubuntu 和 macOS CI，Windows CI 仍在核对。独立 WAV 淡变可输入 32 位容器中的 24 个有效位，输出三字节 PCM24。Windows 的 8,194 帧立体声测试逐样本核对跨块的首尾淡变。后半段填充无效会失败且不留下输出。MCP 核对整数 `0, 1, -1`、峰值 `2^-23` 及输入输出位数。四种语言指南已更新。下一步核对宿主 CI，并扩展独立归一化的 24 有效位输入支持。正式发布仍暂缓。 [WAV 淡入淡出](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav) · [增益 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644855131)

<a id="32ビットコンテナの24有効ビットwavにゲインを適用する"></a>
## 对 32 位容器中 24 个有效位的 WAV 应用增益

在 `2c5b08eb`。OSTF Tools 目录响应测试通过 Windows 和 macOS CI。独立 Portable DSP WAV 增益直接读取 32 位容器中的 24 个有效位，以原采样率、声道数和帧数写出三字节 PCM24。Windows CLI 在增益 1、0.5、2 时与打包输入的结果一致，并验证单声道、立体声、空数据、跨 4096 帧及非零填充。MCP 核对输出整数 `-4194304, 1, -1` 与输入输出位数。四种语言指南已更新。下一步核对三平台 CI 并扩展独立淡变的输入支持。正式发布仍暂缓。 [WAV 增益](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [OSTF Tools CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644311717)

<a id="未知の対象と形式不備のカタログ応答を外部クライアントで照合する"></a>
## 使用外部客户端核对目录对未知目标与格式错误请求的响应

在 `42aef0a6`。外部管道测试确认未知实例返回 `catalog: null`，缺少实例 ID 的请求返回 `invalid-request`。Windows 上 Node 模拟宿主和使用实机 VST3 与 CLAP 的参考宿主，实际响应均符合已发布的五类定义。只读设备拒绝 Preview 与 Apply，未记录结果或更改修订。现有四种语言说明仍适用于这次测试变更。下一步核对 Windows `portable-dsp-clap-validator` 和 macOS `tools-au-reference` CI。正式发布仍暂缓。 [响应规范](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="pythonとjavascriptの参照ホストで応答スキーマを共通化する"></a>
## 在 Python 和 JavaScript 参考宿主之间共用响应架构

在 `279f4c19`。macOS AUv3 保存测试通过了五类即时编辑响应验证。参考定义集中到一个 JSON 中，与此前 Python 的结构一致。Windows 上用独立进程中的 Python 客户端核对 JavaScript 宿主定义和实际响应，包括只读设备及值隐藏的参数。撤销恢复两路 PCM。已更新四种语言规范。下一步核对 `tools-au-reference` 中的 `check_parameter_pipe.py --require-reply-schemas` 和实机 AUv3 保存测试。正式发布仍暂缓。 [参数目录](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [AUv3 保存测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643918550/job/146064363599)

<a id="auv3の保存試験で即時編集の応答を検証する"></a>
## 在 AUv3 保存测试中验证即时编辑响应

在 `develop` `315012ee`。现有 macOS AUv3 保存测试客户端新增目录、Preview、Apply、结果读取及撤销响应验证。Windows 上用模拟宿主核对 Apply 和读取返回修订 2、值 25，撤销在修订 3 恢复值 75。变更仅涉及测试客户端，四种语言的响应说明继续适用。下一步在 macOS `tools-au-reference` 检查 `check_saved_au_mcp.py` 的实机 AUv3 结果。正式发布仍暂缓。 [AUv3 保存参考步骤](../examples/sdk/tools-editing/README.md)

<a id="ostf-toolsの即時編集結果をクライアントから検証する"></a>
## 从客户端验证 OSTF Tools 即时编辑结果

在 `develop` `2a33ea5a`。目录响应验证通过 macOS AUv3 和 Windows VST3、CLAP CI。参考管道与 MCP 增加 Preview、Apply、结果重取与撤销的响应架构。Windows 核对实际 VST3 和 CLAP 编辑、过期提案、权限撤销、SQLite DELETE 与 WAL 下的结果重取，以及 OSTFP 完整恢复。缺少修订的已提交结果验证失败，表示 Project Sync 通知待发送的响应通过。下一步在 macOS 保存测试中验证同类响应。独立 DAW 和 AAX 尚未验证，正式发布暂缓。 [响应规范](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [目录响应 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643519928)

<a id="ostf-toolsのカタログ応答をmcpから検証できるようにする"></a>
## 从 MCP 验证 OSTF Tools 目录响应

在 `develop` `e533a929`。参考管道 `read-catalog` 与 MCP `ostf_read_catalog` 发布了共用响应 JSON Schema。Windows VST3 和 CLAP 验证了已授权、只读及隐藏的响应。共用测试数据核对数值、布尔值和选项，并拒绝包含无读取权限值的响应。现有 WAV 比较也通过 Windows、macOS 和 Ubuntu CI。下一步核对 macOS `tools-au-reference` 中 `check_timed_audio_mcp.py` 的 AUv3 结果，并新增即时编辑 Preview 和 Apply 的响应定义。独立 DAW 和 AAX 宿主仍待验证，正式发布暂缓。 [参数目录](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [WAV 比较 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642756740)

<a id="24有効ビットのwavを容器の違いが分かる形で比較する"></a>
## 比较不同容器中含 24 个有效位的 WAV

在 develop `342209c5`。Windows、macOS 和 Ubuntu CI 通过 PCM24 音源生成及独立 MCP 服务器测量。比较 WAV 时，任一方为 PCM24 就报告双方的有效位数，仅对使用 32 位容器的一方报告容器位数。Windows 验证了打包格式与 32 位容器互换输入顺序、PCM16 与 PCM24 比较，以及压缩后将 32 位容器输入写成打包输出时的峰值与 RMS 和 PCM 一致。四种语言指南已更新。档案 017 核对至 1659，共 236 个标题、248 个本地化链接和 184 个外部链接。下一步核对三平台比较测试和记录 1660。正式发布仍暂缓。 [WAV 比较指南](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json) · [音源测量 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642173543)

<a id="pcm24音源を別のmcpサーバーで計測する"></a>
## 用独立 MCP 服务器测量 PCM24 音源

在 develop `0ff08be7`。Windows、macOS 和 Ubuntu CI 通过单音、延迟发送及多声部的 PCM24 导出。使用两个本地 MCP 服务器的独立客户端新增 `--sample-bits 24`。Windows 将已安装 C 库生成的音频交给单独构建的 WAV 检查器，核对字节、整数峰值 32、峰值位置及 RMS。延迟两帧后首个峰值从第 1 帧移至第 3 帧。Windows 与 macOS CI 接入检查服务器。四种语言指南已更新。档案 017 核对至 1657，共 228 个标题、240 个本地化链接和 180 个外部链接。下一步核对三平台检查结果和记录 1658。正式发布仍暂缓。 [音源测量指南](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp) · [音源导出 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641645479)

<a id="独立音源からpcm24-wavを書き出す"></a>
## 从独立音源导出 PCM24 WAV

在 develop `0548726c`。Windows、macOS 和 Ubuntu CI 通过 PCM24 限制器及前瞻测试。单音、延迟发送和多声部正弦音源新增 CLI `--sample-bits 24` 与 MCP `sampleBits`。Windows 通过 16 项 WAV 测试，当前及旧 C 库下 CLI 与 MCP 的 PCM24 一致。微弱单声道声音保留整数峰值 32，MCP 将生成的 WAV 交给 PCM24 延迟并确认位置变化。四种语言指南已更新。档案 017 核对至 1655，共 220 个标题、232 个本地化链接和 172 个外部链接。下一步核对三平台音源测试和记录 1656。正式发布仍暂缓。 [音源指南](../sdk/portable-dsp/README.md#render-a-json-note-program-to-pcm16-wav) · [限制器 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641057833)

<a id="pcm24-wavのピークリミッターで整数の上限と長さを保つ"></a>
## PCM24 峰值限制中保持整数上限与长度

在 develop `6bdcb3c9`。PCM24 压缩器通过 Windows、macOS 和 Ubuntu CI。无论有无前瞻，CLI 与 MCP 峰值限制器均支持打包 PCM24，并在 Python 3.12 及以上支持 32 位容器中的 24 个有效位。Windows 通过 9 项限制器和 34 项通用 WAV 测试。上限为 102.75 个 PCM24 量化单位时，输出绝对值不超过 102。输入仅一帧、短于五帧前瞻时，补偿延迟后的输出长度相同。当前及旧版下 CLI 与 MCP 结果一致。四种语言指南已更新。档案 017 核对至 1653，共 212 个标题、224 个本地化链接和 172 个外部链接。下一步核对三平台限制器测试和记录 1654。正式发布仍暂缓。 [峰值限制器指南](../sdk/portable-dsp/README.md#limit-peaks-in-a-pcm16-wav) · [压缩器 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640565446)

<a id="pcm24-wavのコンプレッサーでリリースを測る"></a>
## 测量 PCM24 WAV 压缩器的释放

在 develop `734412df`。PCM24 饱和测试通过 Windows、macOS 和 Ubuntu CI。CLI 与 MCP 压缩器支持打包 PCM24，并在 Python 3.12 及以上读取 32 位容器内的 24 个有效位。Windows 通过 7 项 WAV 测试。48 kHz 立体声释放区间中，较小的整数样本 128 变为 102，改变块大小输出一致。当前及旧版 C 库下 CLI 与 MCP 结果相符，32 位容器的输入也产生相同打包样本。四种语言指南已更新。档案 017 核对至 1651，共 204 个标题、212 个本地化链接和 164 个外部链接。下一步核对三平台压缩器测试和记录 1652。正式发布仍暂缓。 [压缩器指南](../sdk/portable-dsp/README.md#compress-pcm16-wav) · [饱和处理 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640174211)

<a id="ハードクリップとtanhサチュレーションでpcm24を処理する"></a>
## 用硬削波与 tanh 饱和处理 PCM24

在 develop `e044525c`。PCM24 FIR 与现有 WAV 处理通过 Windows、macOS 和 Ubuntu CI。CLI 与 MCP 的硬削波和 tanh 新增 PCM24。Windows 通过 6 项 WAV 测试，包括在 Python 3.12 及以上通过 tanh 处理 32 位容器中的 24 个有效位，再写成打包 PCM24。两种处理的 CLI 与 MCP 结果一致，保留小于一个 PCM16 量化步长的振幅。新增饱和功能之前的库只显示支持的操作。四种语言指南已更新。档案 017 核对至 1649，共 196 个标题、196 个本地化链接和 156 个外部链接。下一步核对三平台饱和测试和记录 1650。正式发布仍暂缓。 [饱和处理指南](../sdk/portable-dsp/README.md#standalone-hard-clip-wav) · [PCM24 FIR CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639755580)

<a id="wavのfir処理でpcm24のインパルス応答を保持する"></a>
## WAV FIR 处理中保留 PCM24 脉冲响应

在 develop `78ca77ff`。PCM24 固定延迟通过 Windows、macOS 和 Ubuntu CI。WAV CLI 和 MCP 的 FIR 新增打包 PCM24，并在 Python 3.12 及以上支持 32 位容器里的 24 个有效位。Windows 通过 7 项 FIR、6 项延迟和基于当前及旧版 C 库的 MCP 测试。块大小不同的 CLI 与 MCP 输出直至最后一个 FIR 抽头的 PCM 和 WAV 均一致。单声道验证了小于 PCM16 量化步长的采样、舍入及奇数字节填充。四种语言指南已更新。档案 017 核对至 1647，共 188 个标题、188 个本地化链接和 152 个外部链接。下一步核对三平台 FIR 测试和记录 1648。正式发布仍暂缓。 [FIR 指南](../sdk/portable-dsp/README.md#apply-a-fixed-impulse-response-to-a-pcm16-wav) · [固定延迟 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639383958)

<a id="wavの固定ディレイでpcm24とテールを保持する"></a>
## WAV 固定延迟处理中保留 PCM24 和尾音

在 develop `9670dcaa`。Windows、macOS 和 Ubuntu CI 加载了已安装 C 头文件中的 48 个公开函数。固定延迟 CLI 和 MCP 支持打包 PCM24；使用 Python 3.12 及更新版本时也支持 32 位容器中的 24 个有效位。24 位输入写为打包 PCM24，并保留指定尾音。Windows 通过 6 项延迟 WAV 和 28 项通用 WAV 测试。使用当前库和旧库的 MCP 在改变块大小后仍输出相同 PCM。四种语言指南已更新，档案 017 核对至 1645，共 180 个标题、180 个本地化链接和 144 个外部链接。下一步核对三平台 CI 和记录 1646。正式发布仍暂缓。 [使用固定延迟](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python) · [三平台公开函数检查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638849797)

<a id="インストール済みのcヘッダーと共有ライブラリを照合する"></a>
## 核对已安装 C 头文件和共享库

在 develop `4783e94a`。迁移后 Windows 和 macOS CI 通过 1 项 C、15 项含 WAV 回归的 C++、外部 Python 以及当前和旧版 MCP 测试。Ubuntu 独立分发通过。三平台 CI 现检查已安装 C 头文件声明的每个函数是否由共享库导出。迁移后的 Windows MSVC 与 Clang 构建均读取到全部 48 个公开函数。当前头文件搭配旧 DLL 时报告 8 个缺失函数并停止。档案 017 审阅至 1643，共检查 172 个标题、172 个本地化链接和 136 个外部链接。下一步核对三平台导出检查和记录 1644。正式发布仍暂缓。 [Windows 迁移测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235660) · [macOS 迁移测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235795)

<a id="msvcでwavサンプルを修正しportable-dspのインストール先を移す"></a>
## 修复 WAV 示例的 MSVC 兼容性并迁移 Portable DSP 安装路径

在 develop `7fd1e946`。Windows CI 中 MSVC 拒绝 WAV 示例 lambda 引用的常量。缓冲区宽度移到使用处定义，RMS 基准使用函数模板内的静态常量。macOS CI 通过 1 项 C 和 14 项 C++，WAV 回归未注册，因此用 CI 正在运行的 Python 检查注册。Windows 使用 MSVC 19.44.35230.0 构建，将安装移到含空格的路径后，通过 1 项 C、15 项含 WAV 的 C++、5 项 Python 延迟及 CLI 和 MCP 音频测试。档案 017 核对至 1639，共检查 156 个标题、156 个本地化链接和 120 个外部链接。下一步核对迁移后的 CI 和记录 1640。正式发布仍暂缓。 [修复前的 Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307058) · [macOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307202)

<a id="インストール済みのportable-dspを独立したcとcから使う"></a>
## 在独立 C 和 C++ 程序中使用已安装的 Portable DSP

在 develop `5209ccd3`。Windows 和 macOS CI 的 37 项外部 Python 当前库测试通过，需另行指定旧库的 9 项跳过。Windows 将源码 ZIP 的 C 和 C++ 示例复制到独立目录，使用已安装的 CMake 包及 Clang 23.1.6 构建。1 项 C 测试与 15 项 C++ 测试通过，含 WAV 回归。两平台 CI 增加同样的集成，沿用公开 API 和用法。下一步核对两平台 C 和 C++ 连接并从记录 1637 继续档案 017。正式发布仍暂缓。 [独立构建与安装](../sdk/portable-dsp/README.md) · [Windows 和 macOS Python 测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637637561)

<a id="別ディレクトリのpythonからインストール済みのdspを検証する"></a>
## 在独立目录中通过 Python 验证已安装的 DSP

在 develop `f040ad70`。Windows 和 macOS CI 从源码 ZIP 构建了当前版，当前版与三个旧版均通过 MCP 测试。两平台新增从独立目录通过 Python 加载已安装 C ABI 的测试，涵盖延迟、双二阶滤波器、FIR、压缩器、峰值限制器以及单音与多音正弦波。Windows 当前库 37 项通过，需要另行指定旧库的 9 项跳过。四种语言核对了档案 017 的记录 1635–1636，累计 36 条、144 个标题、144 个本地化链接及 108 个外部链接。下一步核对已安装库的 CI 和记录 1637。正式发布仍暂缓。 [Windows 源码 ZIP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557351) · [macOS 源码 ZIP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557373)

<a id="portable-dspの配布用zipから現行c-abiのmcp試験を実行する"></a>
## 从 Portable DSP 源码 ZIP 运行当前 C ABI MCP 测试

在 develop `49b0812e`。Windows 和 macOS CI 通过三版旧库的 MCP 测试及 19 项 WAV 与增益兼容性测试。Windows 从源码 ZIP 用 Clang 23.1.6 构建并安装当前库。ZIP 内的测试核对支持的音符操作、CLI 与 MCP PCM、滤波器频率响应和拒绝无效 WAV。两平台 CI 使用 ZIP 内的测试和依赖列表，以同一流程验证当前版及三个旧版。四种语言核对档案 017 的记录 1629–1634。累计 34 条记录检查了 136 个标题、136 个本地化链接和 100 个外部链接。下一步核对 ZIP CI 和记录 1635。正式发布仍暂缓。 [Windows 兼容性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963822) · [macOS 兼容性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963782)

<a id="旧c-abiのノート操作をmcpの機能一覧から照合する"></a>
## 从 MCP 功能列表核对旧 C ABI 的音符操作

在 develop `302560c3`。Windows 和 macOS CI 安装了早于音符增益与频率变化的库，14 项正弦 WAV 和 5 项增益渐变通过。Windows 还使用早于 note-choke、音符增益及频率变化的 DLL 核对 MCP 音频处理。单音、带延迟和多音的功能列表与加载的 DLL 相符，未支持事件被拒绝且不生成 WAV。Windows 与 macOS CI 加入这三个版本的 MCP 测试并检查了命令语法。档案 017 的记录 1621–1628 已核对，累计 28 条记录、112 个标题、112 个本地化链接和 76 个外部链接。下一步核对 MCP 作业结果和记录 1629。正式发布仍暂缓。 [Windows 兼容性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442137) · [macOS 兼容性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442192)

<a id="ノート操作を追加する前のc-abiを互換性試験に加える"></a>
## 将新增音符操作之前的 C ABI 版本纳入兼容性测试

在 develop `f64e63bd`。Windows 和 macOS CI 使用旧库通过 5 项增益渐变和 14 项正弦 WAV 用例，没有跳过。Windows 还构建了两个早于音符增益与频率变化的版本。14 项正弦 WAV 测试通过，包括定义中不列出未支持指令、拒绝这些指令且不创建 WAV。检查了浅层获取四个提交与作业语法，并将两个版本加入 Windows 和 macOS CI。四种语言核对了档案 017 的记录 1613–1620。已审阅的 20 条记录包含 80 个标题、80 个本地化链接和 44 个外部链接。下一步核对扩展后的兼容性作业和记录 1621。正式发布仍暂缓。 [Windows 兼容性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110161) · [macOS 兼容性 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110136)

<a id="旧c-abiとの互換性試験をciに組み込み履歴017を開始する"></a>
## 将旧 C ABI 兼容性测试纳入 CI 并开始档案 017

在 develop `36d14c93`。Windows 和 macOS 的 Portable DSP WAV 作业构建两个早于增益状态 API 与 note-choke 的固定版本，用于兼容性测试。验证了可从公共仓库获取固定提交，并检查了作业语法。继此前旧库 19 项测试之后，Windows 的独立 WAV MCP 重测通过。四种语言核对了档案 017 的记录 1601–1612，检查 48 个标题、48 个本地化链接和 28 个外部链接。Ubuntu 分发 CI 不再报告缺失档案 016，仍缺 017–019 与 022。下一步核对 Windows 与 macOS 兼容性结果和记录 1613。正式发布仍暂缓。 [WAV 立体声分析](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav) · [Ubuntu 分发 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635148151/job/146036455417)

<a id="開発履歴016を4言語で掲載し旧c-abiの互換性を再検証する"></a>
## 以四种语言发布档案 016 并重测旧 C ABI 兼容性

在 develop `b5f6bc19`。记录 1587–1600 涵盖立体声合并、拼接、倒放、补静音、极性与端点检查。档案 016 的 100 条记录进入四种语言的索引，缺失翻译为 0，核对了 400 个标题、388 个本地化链接和 236 个外部链接。全量文档检查不再报告 016 缺失，仍缺 017–019 和 022。Windows 分别构建了 `10d798f4` 与 `c5acbae0` 的旧 C ABI 1 库，19 项增益渐变与正弦 WAV 测试通过。此前未执行的两项确认旧版可用固定增益，且不声明也不执行未支持的 note-choke。下一步核对 Ubuntu CI，并从记录 1601 继续档案 017。正式发布仍暂缓。 [记录 1501–1600](PROGRESS-016.md)

<a id="開発履歴016のチャンネル処理を4言語で照合する"></a>
## 以四种语言核对档案 016 的声道处理

在 develop `198a2b8a`。记录 1573–1586 涵盖提取与淡变、单声道转换、直流偏移、裁剪、单声道输出和立体声合并。已核对 86 条记录中的 344 个标题、332 个本地化链接、188 个外部链接与 PCM 标识，缺失翻译从 507 降至 261。Windows 上安装了静态链接 MinGW 运行库的 Portable DSP C ABI，增益变化、正弦 WAV 和压缩器的 22 项测试通过。有 2 项使用旧库的兼容性测试未执行。Windows 和 macOS C ABI WAV CI 通过。下一步检查记录 1587–1600 并以四种语言发布档案 016。正式发布仍暂缓。 [Portable DSP 指南](../sdk/portable-dsp/README.md) · [Windows C ABI CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47634097436/job/146033080768)

<a id="開発履歴016のwav解析加工を4言語で確認する"></a>
## 核对档案 016 的 WAV 分析与处理

在 develop `2506ffeb`。记录 1557–1572 涉及峰值与 RMS、波形、区间提取、归一化和淡变。72 条渲染记录核对了 288 个标题、276 个本地化链接、132 个外部链接与 SHA-256 标识，缺失翻译从 759 降至 507。Windows 上基于已安装 Portable DSP 构建的 WAV CLI 与独立 MCP 客户端测试通过。Windows 和 macOS SDK 分发及 C ABI WAV 处理的 CI 通过。Ubuntu SDK 分发停在阅读资料检查。下一步从记录 1573 继续。正式发布仍暂缓。 [Portable DSP 指南](../sdk/portable-dsp/README.md) · [分发与 WAV CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47633206710)

<a id="開発履歴016のclap接続とwav処理を4言語で確認する"></a>
## 核对档案 016 的 CLAP 接入与 WAV 处理

在 develop `aac98091`。记录 1545–1556 涵盖定位、缓冲区、保存 CLAP 状态和 WAV CLI 与 MCP 接入。56 条已核对记录共检查 224 个标题、216 个本地化链接和 68 个外部链接，缺失翻译从 960 降至 759。Windows 独立 MCP 客户端重测了使用已安装 Portable DSP 的 WAV CLI。Ubuntu 独立及 CLAP 测试、Windows 独立 CLAP 验证与 macOS SDK 分发通过。Ubuntu 分发停在尚未发布的历史页面。现有 DAW 日志在启动扫描 VST 后未记录保存和音频输出结果。下一步从记录 1557 的峰值与 RMS 分析继续。正式发布仍暂缓。 [Portable DSP 指南](../sdk/portable-dsp/README.md) · [Windows CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632774080/job/146028885062)

<a id="開発履歴016のdaw診断とportable-dsp単体試験を照合する"></a>
## 核对档案 016 的 DAW 诊断与独立 Portable DSP 测试

在 develop `3f659e5e`。记录 1529–1544 涉及证据错误、扩展 WAV 读取条件与 Portable DSP 独立 C++ 测试。已核对 44 条记录中的 176 个标题、168 个本地化链接和 20 个外部链接，缺失翻译从 1152 降至 960。12 kHz 和 48 kHz 的 12 个 DAW 诊断样例全部通过。Windows 上仅复制 Portable DSP 即可构建，13 项独立测试和使用已安装库的独立应用 14 项测试通过。macOS SDK 分发和 Ubuntu 独立 Portable DSP CI 通过，Ubuntu SDK 分发停在尚未发布的档案页。下一步从记录 1545 继续。正式发布仍暂缓。 [独立使用 Portable DSP](../sdk/portable-dsp/README.md) · [Ubuntu 独立 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632179303/job/146027007903)

<a id="開発履歴016のdaw出力検証と診断を4言語で確認する"></a>
## 核对档案 016 的 DAW 输出验证与诊断

在 develop `9c6437bf`。记录 1513–1528 涵盖帧位置核对、48 kHz 输出、保存历史、外部适配器和 JSON 诊断。已渲染 28 条核对过的记录，核对 112 个链接、原文标题和提交 ID。缺失翻译从 1281 降至 1152。12 kHz 和 48 kHz 的合成捕获通过了两套 SDK 的原生播放位置与参考宿主保存历史自检。尚未采集实际 DAW 输出。下一步从记录 1529 区分证据 JSON 的语法与内容错误。正式发布仍暂缓。 [DAW 输出验证](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="開発履歴016の録音テンポ検証12件を4言語で確認する"></a>
## 以四种语言核对档案 016 的 12 条录音速度验证

在 develop `3e81d222`。记录 1501–1512 涉及候选生成、条件保存、撤销与重做、多段录音和 DAW 输出验证。四种语言核对这 12 条记录的原文标题和 48 个链接目标。档案缺失翻译从 1401 降至 1281。MusicXML 播放示例 84 项测试与 Windows、macOS 实机插件测试均通过。Ubuntu 分发 CI 执行到阅读资料检查，停在尚未发布的历史页面。下一步从记录 1513 核对帧位置。完整档案和正式发布仍暂缓。 [MusicXML 播放验证](../examples/sdk/musicxml-playback/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631412149/job/146024577785)

<a id="永続化したundo準備と権限取り消しをwindows-ciで照合する"></a>
## 在 Windows CI 核对持久化撤销准备与权限撤销

在 develop `d1151142`。Windows CI 在回滚日志和 WAL 模式下验证了 SQLite 持久化撤销准备记录之后撤销权限。该准备记录当时无法执行撤销，恢复权限后可提交同一请求。相同运行中的 macOS 实机 AUv3 MCP 保存测试通过。确认下一项工作是档案 016 的记录 1501–1600。独立 DAW、AAX 和正式发布仍暂缓。 [Windows MCP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553) · [macOS AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848539)

<a id="sqliteがundoを準備した直後の権限取り消しを検証する"></a>
## 验证 SQLite 准备撤销后立即撤销写权限

在 develop `98cc7df1`。Windows CI 通过了保存前撤销权限的测试，macOS 实机 AUv3 也通过保存和撤销回归测试。扩展后的 Windows MCP 测试在 SQLite 写入撤销准备记录后立即撤销写权限。回滚日志和 WAL 两种模式均无法执行没有保存回执的准备记录，OSTFP 和修订保持不变。恢复权限后重发同一请求，以准备记录对应的同一操作 ID 保存。已更新四种语言指南。下一步在 Windows CI 核对新增用例。正式发布仍暂缓。 [此前的 Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910144) · [此前的 macOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910176)

<a id="ostfp保存の直前にも書き込み権限を確認する"></a>
## 在保存 OSTFP 前再次检查写权限

在 develop `4693a7ac`。Windows CI 确认了审批期间撤销权限。参考宿主在准备保存候选后再次检查权限。Windows 实机 VST3 和 CLAP 的 MCP 测试覆盖 SQLite 回滚日志和 WAL。在准备候选期间撤销权限会拒绝 Apply 和撤销，恢复插件先前状态，并保留已保存的 OSTFP 与修订。被拒操作没有回执，恢复权限后撤销成功。已更新四种语言指南。下一步核对新增 Windows CI 和使用共用宿主的 macOS CI。正式发布仍暂缓。 [审批期间撤销权限的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630549547/job/146021866540)

<a id="mcpの承認中に書き込み権限を取り消す"></a>
## 在 MCP 审批期间撤销写权限

在 develop `0b654cfa`。实机 VST3 和 CLAP 的 MCP 测试新增审批期间更改权限的情形。Windows 上 5 种模式通过。VST3 在审批 Apply 时切为只读，没有写入、回执、撤销或修订变化。CLAP 在审批撤销时切换，保留了已提交的增益与内部状态字节。两台设备仍可读取，重试不再请求审批。已核对四种语言指南。下一步在 Windows CI 验证。独立 DAW、AAX 和正式发布仍暂缓。 [MCP 验证指南](../examples/sdk/tools-editing/README.md)

<a id="実auv3のmcp保存と読み取り専用権限をciで照合する"></a>
## 在 CI 中核对实机 AUv3 MCP 保存与只读权限

在 develop `c0251b7a`。macOS CI 验证了只读 copy 仍可见、拒绝编辑，且没有新增审批或回执。可写 mix 的 Apply 和撤销响应在取消交付后，可在同一连接上恢复已提交的响应。撤销后 OSTFP 完全一致，两台设备的 PCM 与重载后的权限边界检查通过。下一步将在 MCP 中核对编辑期间撤销写入权限的情形，并与现有实机测试比较。独立 DAW、AAX 和正式发布仍暂缓。 [macOS AUv3 MCP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501)

<a id="auv3のmcp保存試験に読み取り専用インスタンスを追加する"></a>
## 在 AUv3 MCP 保存测试中添加只读实例

在 develop `7d132d42`。Windows CI 验证了实机 VST3 的编辑与撤销，以及同一 MCP 连接上的只读实机 CLAP 保持不变。AUv3 SQLite 保存测试加入相同混合权限，检查拒绝编辑只读 copy、恢复 mix 的保存和撤销响应、copy 的目录和状态，以及两台设备的 PCM。使用模拟增益的本地双进程测试通过，已核对四种语言指南。下一步在 macOS CI 核对实机 AUv3。独立 DAW、AAX 和正式发布仍暂缓。 [Windows MCP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629873400/job/146019710116)

<a id="同じmcp接続で読み取り専用と編集可能な機器を扱う"></a>
## 在同一 MCP 连接中使用只读和可编辑设备

在 develop `ec05dd65`。独立 MCP 客户端参考测试新增实机 VST3 和 CLAP 的混合权限。Windows 4 种模式通过。只读 CLAP 可显示和读取，Preview 和 Apply 被拒绝。拒绝未产生回执或修订变化。VST3 编辑与撤销后，CLAP 数值与内部状态字节均一致。上一次管道验证更新的 macOS AUv3 及 Windows VST3 同步 CI 通过。下一步检查此次 Windows MCP CI。独立 DAW、AAX 和正式发布仍暂缓。 [MCP 参考测试](../examples/sdk/tools-editing/README.md) · [此前的 macOS AUv3 运行](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629480251/job/146018458773)

<a id="外部ホストの機能宣言と応答を検証する"></a>
## 验证外部宿主功能声明与响应

在 develop `ef7d7bff`。macOS CI 上，实机 AUv3 拒绝只读 copy 的 Preview 和 Apply，mix 的编辑与撤销及两路 PCM 核对均通过。Windows 实机 CLAP CI 的只读 bass 也通过。外部检查器在协商前使用 SDK 声明解析器验证支持的操作结构。本地测试拒绝字符串类型的 `requiredHostFeatures`、嵌套重复键、`NaN`、缺少终止符、超过上限以及非对象响应。JavaScript 参考宿主通过两种权限配置，Windows 实机 VST3 和只读 CLAP 的重测也通过。已核对四种语言的说明和 API 索引。下一步核对变更后的原生 CI。独立 DAW、AAX 和正式发布仍暂缓。 [macOS AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) · [Windows CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228205)

<a id="auv3参照試験に読み取り専用ピアを追加する"></a>
## 在 AUv3 参考测试中添加只读设备

在 develop `c0e8c7c5`。GitHub Actions 中，JavaScript 只读设备和 Windows 实机 CLAP 只读设备测试通过。AUv3 参数树参考测试接入同一外部检查器，在保留只读 copy 的同时编辑并撤销 mix。测试检查只有 mix 两次请求宿主确认，以及撤销后两台设备的 PCM 和目录恢复。Windows 模拟设备与面向 AU 的 OSTFP 测试通过。下一次 macOS CI 将检查实机 AUv3。已核对四种语言的说明。独立 DAW 和正式发布仍暂缓。 [实机 CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47628730660/job/146016072226)

<a id="同じ接続の書き込み可能な機器と読み取り専用機器を照合する"></a>
## 核对同一连接上的可写与只读设备

在 develop `d919c42d`。外部宿主检查器可将同一连接中的一台设备设为只读。Windows 上实际 VST3 与 CLAP 的增益均可读取。只读 CLAP 的 Preview 和 Apply 被拒绝，且没有宿主确认、写入、回执或修订变化。VST3 编辑和撤销各执行一次，CLAP 状态字节保持不变。JavaScript 参考宿主测试及原有两设备均可写用例通过。新增 CI 测试与四种语言的说明。独立 DAW、AAX 和正式发布仍暂缓。下一步在 GitHub Actions 核对同一测试。 [检查外部宿主权限](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="開発履歴015を4言語の索引から読めるようにする"></a>
## 从四种语言的索引访问档案 015

在 develop `820a9d2a`。翻译了其余 23 条 VST3 重连、切换订阅、保存冲突和撤销／重做记录，生成了记录 1401〜1500 的四种语言页面与索引行。核对了 100 个标题和 400 个正文链接，档案 015 无缺失翻译。近期 Windows 分发及 VST3 同步 CI 通过。Ubuntu 通过隔离安装与架构验证后停在包含未生成档案的文档检查。下一步从档案 016 中和声获取延迟时的 VST3 播放记录继续。正式发布仍暂缓。 [开发记录 1401–1500](PROGRESS-015.md)

<a id="ciの試聴とvst3同期の保存証跡を照合する"></a>
## 核对 CI 试听和 VST3 同步保存证据

在 develop `75c21483`。Linux Portable DSP 作业通过了 13 项试听测试，并比较了使用自定义 ID 的 CLI 和 MCP WAV。独立运行核对了此前 Windows VST3 同步产物的 9 个阶段以及保存和重新加载的两个 OSTFP。两个 ZIP 完全一致。修改源提交或重载 ZIP 的一个字节均会被拒绝。此前 Windows 和 macOS 分发作业通过。Ubuntu 通过 SDK 和架构验证后停在文档检查。档案 015 新增 7 条记录，四种语言核对了前 77 个标题与 308 个链接，尚缺 141 个翻译片段。下一步从 Windows VST3 保存冲突和恢复的 9 阶段记录继续。独立 DAW 验证与正式发布仍暂缓。 [Linux 试听测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627404987/job/146011891992) · [VST3 同步证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

<a id="独自のトラックとドラムスロットをcliとmcpで試聴する"></a>
## 通过 CLI 和 MCP 试听自定义轨道和鼓槽位

在 develop `58885a18`。试听 CLI 和本地 MCP 宿主示例接受与作曲示例相同的 ID。Windows 上自定义 ID 生成的音符程序字节与默认 ID 一致，报告包含实际轨道 ID。未分配槽位和重复轨道被拒绝且不生成输出。通过 Portable DSP 直接渲染或经 MCP 渲染，均得到与原试听相同的 90,000 帧立体声 WAV。核对了四种语言的说明和 API 索引。下一步检查 GitHub Actions 的试听测试和开发档案 015 的余项。正式发布仍暂缓。 [使用自定义 ID 生成和试听](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-after-an-intro)

<a id="作曲先のトラックとドラムスロットを選ぶ"></a>
## 选择作曲使用的轨道和鼓槽位

在 develop `9bfbad0e`。离线作曲示例接受主旋律、贝斯和鼓轨道 ID，以及三种鼓槽位 ID。鼓组 ID 取自鼓轨的 `drumKitId`。Windows 上十项发行 SDK 测试通过。使用自定义轨道、鼓组和槽位 ID 时，JavaScript 与 Python 输出一致。示例保留前奏和鼓组定义，遇到未注册槽位或重复轨道指定时不输出乐曲。已更新四种语言的说明与 API 示例链接。下一步检查发行测试。试音示例的轨道与槽位选择和正式发布仍暂缓。 [选择轨道和槽位](../../../MUSIC_GENERATION_ENGINE.zh.md#compose-after-an-intro)
