<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-031.md)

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

[全部记录](PROGRESS.md) · 3001–3100

<a id="clapサイドチェインのコールバックを3つのレートで計測"></a>
## 在三种采样率下测量 CLAP 侧链回调

WASAPI 参考宿主分别连接立体声主输入和单声道检测输入。44.1、48、96 kHz 的 Release 构建和 48 kHz 的 Debug 构建共处理 3,900 个音频块，全部与 C ABI 参考 PCM 一致，检测输入保持原样。在 48 kHz 连续 3,000 块的测试中，最大处理时间为 2.389 ms。未测到回调超过块时长或进程 I/O。Debug CRT 在处理时未观察到分配或释放，并在对照中分别检测到六次。Windows 分发流程加入了无需音频设备的检查。

<a id="独立dawでサイドチェインの保存再生undoを検証"></a>
## 在独立 DAW 中验证侧链保存、播放与撤销

独立的 Windows x64 DAW 加载了现有立体声主信号与单声道检测信号。检测信号送入 CLAP 压缩器，并断开主输出。48 kHz 的全部 3,000 帧在保存前、重新打开后和撤销断开路由后均与参考波形完全一致。断开路由时，导出与干声一致。保存的插件状态哈希也与参考一致。新增的 WASAPI 进程播放检查在两个声道上同样完全一致。Windows Performance Recorder 拒绝启动系统跟踪，因此尚未测量线程等待。

<a id="clapコールバックの時間メモリー確保ioを実測"></a>
## 测量 CLAP 回调耗时、内存分配与 I/O

Windows 48 kHz 输出端点运行了固定 CLAP 图。44.1、48 与 96 kHz 三次各 300 个块的测试，以及 48 kHz 连续 3,000 个块的测试，均匹配参考 PCM。回调耗时没有超过对应块的时长。3,000 块试验中最长回调为 3.7654 ms，宿主输出队列另有一次超出估算预算。共享 Debug CRT 在 48 kHz 的 300 次回调内未观察到分配或释放，并在激活与停用对照中分别观察到 15 次。Windows 进程 I/O 计数器未观察到回调区间内的活动。尚未测量单独的线程等待和其他分配器。

<a id="独立dawでゲイン平均化フィルターディレイを照合"></a>
## 在独立 DAW 中验证增益、平均滤波器与延迟

固定 Portable DSP 图已加入 CLAP 参考示例。44.1 和 48 kHz 下的分块处理与重置均通过。独立 CLAP 验证器通过 18 项并跳过 26 项。在独立 Windows x64 DAW 中，48 kHz 立体声脉冲导出的全部 96,000 帧与预期波形一致。保存为原生工程并重新打开后，输出完全一致。将 WASAPI 进程捕获的起点对齐后，波形也一致。尚未测量回调耗时、内存分配和阻塞 I/O。

<a id="独立dawでportable-dspのclapゲインを保存再読込"></a>
## 在独立 DAW 中保存并重开 Portable DSP CLAP 增益

Transit 在隔离配置中发现 CLAP 增益并保存了 0.5 的设置。播放位置在静音后端持续前进。保存前和重新打开后的 48 kHz 双声道 Float32 导出在全部 96,000 帧中均等于对照振幅的一半。通过 WASAPI 打开实体设备后，进程录音对齐的 96,000 帧也在两个声道上完全一致。尚未测量模拟输出以及音频回调的耗时、内存和 I/O。

<a id="同一のdawprojectを2つの独立dawで保存再読込書き出し"></a>
## 在两个独立 DAW 中保存、重新打开并导出同一个 DAWproject

两个独立的 Windows x64 DAW 将同一 DAWproject 片段放在第 12,000 至 42,000 帧，并验证移动、撤销、原生保存和重新打开。会话和导出均采用 48 kHz 时，Float32 输出匹配 −3 dB 的预期波形，最大绝对误差为 1.12×10⁻⁸，片段外静音。从 44.1 kHz 导出至 48 kHz 超出容差。分发流程现在验证音轨引用与 WAV 保留。本地 15 项测试全部通过。

<a id="同じdawprojectを別のdawで取り込めるトラック構造に変更"></a>
## 导出其他 DAW 可读取的音轨布局

Transit v0.7.6 打开旧布局时报告省略了一个音频片段。将音轨引用移到父 Lanes 节点后，同一 WAV 被导入到第 12,000 至 42,000 帧。验证了保存、移到起点、撤销和重新打开原生工程。原生保存的 Float32 素材与原始 PCM 转换后的值完全一致。立体声左右声道均与 −3 dB 的参考波形一致，最大绝对误差 1.12×10⁻⁸，片段外为零。新旧两种布局都通过了上游架构和浏览器检查。

<a id="独立dawのfloat32書き出しを配線ゲイン込みで照合"></a>
## 按路由增益检查独立 DAW 的 Float32 导出

工程和导出均为 48 kHz 时，主输出和单轨的 PCM16 导出与源 WAV 仍有差异。Float32 主输出在预先指定的 −3 dB 下与参考波形对齐，最大绝对误差为 1.12×10⁻⁸，片段前后完全静音。检查器接受 −3 dB，使用 0 dB 时在第 12,005 帧报告不匹配。原有 PCM16 精确比较和八项单元测试均通过。

<a id="dawprojectの直接取込で配置とundoを照合する試験を追加"></a>
## 增加直接导入 DAWproject 后的位置和撤销检查

在 Windows x64 上，Fender Studio Pro 8.0.0.110141 直接打开 DAWproject，提取的 WAV 与源素材哈希一致。已保存的事件确认了初始位置、移到起点和撤销后的恢复，并重新打开了已保存的会话。48 kHz 单声道 PCM16 混音导出与源波形不同，从开头静音区的第 1 帧就出现差异。检查器接受了位置记录并报告 PCM 不一致。六项单元测试及现有的单独 WAV 导入测试通过。

<a id="保持済みwavを独立dawのネイティブバンドルに保存"></a>
## 将保留的 WAV 保存到独立 DAW 的原生工程包

将经过校验的保留 WAV 放入 LMMS 的采样轨道。宿主生成的工程包包含该 WAV，并通过相对路径引用它。在新进程中打开或移动工程包文件夹后，导出的 48 kHz 双声道 PCM 完全一致。目标帧 12,000 至 42,000 之外为静音。在目标位置与原始 WAV 比较时，最大差值为 355 个 PCM16 单位。将内部比较区间平移一帧后，最大差值降至一个单位。采样级精确定位、直接导入 DAWproject 和宿主撤销仍待验证。

<a id="独立dawのプロジェクトで保存した音色を再現"></a>
## 在独立 DAW 工程中恢复已保存的预设

在 Windows x64 上，LMMS 1.3.0-alpha.2 使用从 Visit 解析得到的 Bank 3、预设 42 和一条手动添加的 A4 测试音符保存了原生工程。在新进程中重新打开后，48 kHz 双声道 PCM16 的全部 192,000 帧完全一致。使用原始 Bank 5、Program 17 的对照为静音。显式链接到复制后的素材可重现相同的 PCM。原生保存保留了绝对路径，宿主拒绝了相对引用测试。直接导入 OSTFP、宿主撤销及实时处理仍待验证。 [验收步骤](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存した音色の対応表を別プロセスで再読込"></a>
## 在独立进程中重开已保存的音色映射

独立参考进程重开映射、OSTFP 和外部 SoundFont，从 Visit 选中同一预设并精确复现 Float32 PCM。试验拒绝了映射、素材及归档被替换、素材缺失和 Bank 编号无效的情形。拒绝时未创建指定输出目录。 [复现步骤](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="保存されたbankprogramを外部音源の別の音色に対応付ける"></a>
## 将已保存的 Bank 和 Program 映射到接收乐器的其他预设

两种接收端使用同一 Visit 的 Bank 0:5 和 Program 17。一个恢复 CLAP 状态，另一个选择已授权外部 SoundFont 的 Bank 3 和预设 42。校验素材标识和哈希后，FluidSynth 播放并释放音符，并拒绝直接传入的源编号。保存映射、素材、乐曲和 PCM 标识后，由 JavaScript 再次核对。 [试验步骤](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

<a id="project-syncの読み直し中に不正な応答を診断"></a>
## 诊断 Project Sync 刷新期间的错误响应

JavaScript 和 Python 的 Project Sync 客户端现在可在读取期间诊断格式错误的响应并保留待处理请求。其他订阅、旧修订、读取完成后或断开后的响应仍会被忽略。旧 npm 包和 wheel 复现了运行时异常。修复后的同一参考示例验证了修订 2 的刷新和修订 3 的撤销。 [火焰参考](../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

<a id="受け側のプロジェクト試験用に照合済みのwavと配置を用意"></a>
## 为接收端工程测试准备已校验的 WAV 和位置

核对 DAWproject 的内嵌 WAV 后，准备命令输出原始 48 kHz WAV、用于确定导出范围的独立静音 WAV 和位置信息。现有试验素材复现了 30,000 帧片段及目标区间，浏览器对照也通过。便携版 Audacity 显示文件关联和插件扫描提示。重启后，命令管道未在时限内可用。尚未观察到 Audacity 保存或重开。 [复现步骤](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="独立プレーヤーのwasapi出力を別プロセスで照合"></a>
## 从独立进程核对播放器的 WASAPI 输出

在 Windows 上按进程采集了 FluidSynth 2.6.3 的 48 kHz Float32 PCM WASAPI 输出。核对外部 SoundFont 哈希和演奏数据，并验证起音间隔和释放。加入压力后，左峰值约为对照的 50.4%，右峰值一致。两次采集均无数据包中断和时间戳错误。 [复现步骤](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="独立プレーヤーで外部soundfontとmpeを再生"></a>
## 在独立播放器中播放外部 SoundFont 和 MPE

OSTFP 演奏以标准 MIDI 文件交给独立的 FluidSynth 进程。首先校验必需的外部 SoundFont，并通过 PCM 确认发音、释放和单通道压力。试验覆盖快速渲染以及 128、512 帧周期的文件驱动。设备输出和 DAW 回调仍未验证。 [复现步骤](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="配布sdkから外部プリセットの引き継ぎを確認"></a>
## 使用已安装的 SDK 验证外部预设交接

参考宿主在读取已授权预设前重新核对所选 OSTFP 的标识。通过独立进程测试选择匹配和归档被替换的情况。跨系统比较纳入必需预设缺失、校验不符和校验通过的报告。 [操作步骤与验收条件](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

在 Windows 上，FluidSynth 2.6.3 渲染了校验后的外部 SoundFont。48 kHz 的 10,240 帧与直接加载对照的 Float32 PCM 哈希一致。缺失及不匹配的素材被拒绝，乐曲和归档字节均保持不变。

<a id="必須外部素材をホストから渡してostfpを開く"></a>
## 由宿主传入必需的外部素材以打开 OSTFP

开发版 TypeScript 和 Python SDK 校验清单 SHA-256 后，可使用宿主提供的必需素材打开 OSTFP。两套试验覆盖缺失、匹配、哈希不符、未提供哈希、未声明 ID 与超限，并确认归档标识和原始条目保持不变。实际产品的素材访问和音频处理尚未验证。下一步记录第三方应用导入 OSTFP 的核验结果。 [API 和使用例子](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

<a id="受け側の配置undo再読込をwav照合に追加"></a>
## 在 WAV 比较中添加接收端放置、撤销与重开检查

接收记录将放置、撤销、重做及重开的范围与原始 DAWproject、保存项目及导出 WAV 的哈希关联。浏览器对照与编写的宿主记录通过检查，未复原放置位置的撤销记录被拒绝。独立应用的保存和导出尚未验证。 [复现步骤](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

<a id="wasapiの遅延対照で波形と音声イベントを同時確認"></a>
## 同时核对 WASAPI 延迟对照的波形与音频事件

人为延迟第 80 块提交后队列变空，标记相对第 33,123 帧的两个通道均为静音。同一次 ETW 跟踪将两个对象关联到测试进程，没有所选故障或丢弃事件。更早出现波形差异的运行被拒绝作为对照。 [复现步骤](SDK_ADOPTION.md#compare-an-intentional-buffer-stall-with-captured-samples)

<a id="wasapiのプロセスループバックで波形を照合"></a>
## 核对 WASAPI 进程回环波形

Windows x64 的专用进程回环验证了经增益、滤波与延迟处理的 96,000 帧 48 kHz 立体声音频，以及前后各 64 帧静音。对照试验拒绝了一帧缺失、通道变更与静音不足。物理输出尚未验证。 [复现步骤](SDK_ADOPTION.md#compare-the-process-loopback-waveform)

<a id="wasapiのキュー警告を音声エンジンのイベントと照合"></a>
## 将 WASAPI 队列警告与音频引擎事件关联

Windows 实际输出处理了 1,800 个静音块，并核对了同一客户端的 1,805 条通知。第 851 块的队列警告期间有一条通知，没有记录所选故障或丢弃事件。可听连续性尚未验证。 [复现步骤](SDK_ADOPTION.md#match-render-warnings-to-windows-audio-engine-events)

<a id="wasapiのdsp処理時間とバッファー提出時間を分けて確認"></a>
## 分别验证 WASAPI 的 DSP 和缓冲区提交耗时

在 Windows x64 实际输出上，以 48 kHz 处理了 6,000 个增益、滤波与延迟块，并以 44.1 kHz 处理了 3,000 个侧链块。提交前的 PCM 全部一致。首次运行出现一次超过非空队列预计时长和三次空队列读数，第二次均未观察到。该测量无法判定设备欠载。 [复现步骤](SDK_ADOPTION.md#measure-render-submission-separately-from-dsp)

<a id="winmmのmpe送受信時刻を照合する試験を追加"></a>
## 新增 WinMM MPE 收发时间检查

在 Windows x64 上构建探测器，确认了端口枚举、拒绝无效端口和不完整音符序列，以及八项接收记录判定。本机无法使用 MIDI Services，也没有专用回环，因此没有实际发送消息。 [复现步骤](SDK_ADOPTION.md#capture-mpe-timing-on-a-dedicated-winmm-loopback)

<a id="独立音源でmpeのプレッシャーとチャンネル再利用を検証"></a>
## 在独立合成器上验证 MPE 压力和成员通道复用

在 Windows x64 上，FluidSynth 2.6.3 接收核验过的 OSTFP MIDI 字节。添加压力后，另一通道保持逐样本一致。初始化后复用的通道与新发声音符一致；省略初始化则产生残留衰减。All Sound Off 使两个正在发声的声部自第 5,120 帧起静音。MIDI-CI 和实时设备传输尚未验证。 [复现步骤](SDK_ADOPTION.md#compare-mpe-playback-in-an-independent-synthesizer)

<a id="mpeのメンバーチャンネルを参照音源で検証"></a>
## 使用参考乐器验证 MPE 成员通道

Windows x64 上的 C++ 参考乐器接收帧位置与 MIDI 字节。48 kHz PCM 验证了重叠 A4 音符的独立压力与消音、通道复用及重置后静音。缺少初始化、错误的键号和多余字节均被拒绝。MIDI-CI 协商和实时设备传输尚未验证。 [复现步骤](SDK_ADOPTION.md#render-mpe-member-messages-with-a-standalone-receiver)

<a id="受け側dawのwav書き出しを絶対フレームで照合"></a>
## 按时间线绝对帧核对 DAW 导出的 WAV

检查器按申报的起点对齐导出，并核对保留的 PCM 及其前后静音。Chrome 离线对照在导出起点为 0 和 250 帧时均通过。延后一帧和缺少尾部静音均遭拒绝。REAPER 使用独立设置和已有插件索引时仍停在 VST 扫描，保存和重新打开尚未验证。

<a id="dawprojectの保存位置でweb-audioの出力を照合"></a>
## 在 DAWproject 保存的位置核对 Web Audio 输出

离线 Chromium 放置了保存的 DAWproject 保留片段，确认两侧静音，量化为 PCM16 后 30,000 帧全部一致。报告记录最大的 Float32 差异，片段移位后由于边界不同而遭到拒绝。

<a id="代替音声をdawprojectに配置して再読込を検証"></a>
## 将保留音频放入 DAWproject 并验证重新打开

ZIP 嵌入 30,000 帧的保留 WAV，并按乐谱定位在第 12,000 到 42,000 帧。使用官方 Project 与 MetaData 模式重新打开并验证了秒级位置、主总线路由和嵌入 WAV。位置、路由目标及比对 WAV 被替换时均遭拒绝。

<a id="曲の途中に置いた代替音声をwavの部分範囲から書き出す"></a>
## 导出放在乐谱中段的保留 WAV 区间

对于 Source Tick 240 的备选音频，分别核对乐谱帧 12,000 到 42,000、原始输入帧 11 到 30,011、保留素材帧 19 到 30,019，以及补偿后的 DSP 帧 3 到 30,003。Python、JavaScript 和 Windows 媒体读取器得到一致的 30,000 帧结果，区间外的标记样本未被包含。

<a id="windowsのメディア読み取り結果をostfpの代替音声と照合"></a>
## 核对 Windows 媒体读取结果与 OSTFP 备选音频

Media Foundation 读取导出的 WAV。变速用例的 36,000 帧和固定速度用例的 48,000 帧均与绑定的备选音频逐字节一致。报告记录乐谱 Tick、保留 WAV 的区间，以及补偿 3 帧延迟后的处理图区间。已发布的 Python SDK 也得到了相同的 PCM。

<a id="代替wavの書き出し結果をjavascriptの受け側で照合"></a>
## 使用 JavaScript 接收端校验保留 WAV 的导出结果

JavaScript 将 Python 导出及其报告与源 OSTFP、交接报告、WAV 和 PCM 以及提供的预设进行核对，分别拒绝了五种标识替换。已发布的 npm SDK 也验证了同一次交接。

<a id="外部素材のハッシュ不一致と引き継ぎレポートの変更を検出"></a>
## 检测外部素材哈希不一致及交接报告变更

如果宿主提供的字节与声明的 SHA-256 不符，检查器会报告清单字段的准确位置。导出保留 WAV 时，可用另行提供的哈希校验交接报告的精确字节。即使只改变空白字符也会拒绝导出，并保留已有的 WAV。

<a id="不足している外部素材をostfpの事前診断で特定"></a>
## 在 OSTFP 预检中定位缺失的外部素材

Python 和 TypeScript 现会报告外部素材 ID、清单成员路径，以及指向数组条目的 JSON Pointer。必需素材缺失会阻止读取，并保留捕获源的哈希和字节数。缺失的可选素材会显示为警告。

<a id="反復境界を照合するostfpとwav受入素材を生成"></a>
## 生成校验重复边界的 OSTFP 与 WAV 验收素材

素材包包含经 Python 和 JavaScript 对比的 OSTFP、检测输入、主输入，以及连续处理和重置的参考 WAV。它记录将检测信号转换为 Float32 后的输出差异，并在误把连续处理结果当作重置结果时于第 55 帧发现差异。接收宿主的实际导出仍待验证。

<a id="反復境界でコンプレッサーの状態維持とリセットを比較"></a>
## 对比重复边界处压缩器状态的延续与重置

在重复区段将检测输入静音，验证保存的 8 帧释放设置。Python、JavaScript 和 C ABI 1 均确认，延续状态时重复首帧仍有衰减，显式重置后从首帧起增益即为 1。清除覆盖和 Undo 均保留相同的设置。

<a id="反復するvisitのモノ検出をネイティブabiで照合"></a>
## 通过原生 ABI 校验重复 Visit 的单声道检测信号

在 48 kHz 下比对 110 帧立体声输出，覆盖已保存的 Comp 选择、明确静音的重复区段以及清除覆盖三种情况。单声道检测与明确复制后的立体声检测通过 C ABI 1 得到了完全相同的 Float32 字节。在重复边界分块和跨边界分块时结果也一致，与 SDK Float64 输出的最大绝对差约为 1.59×10⁻⁸。

<a id="独立ホスト向けのサイドチェインwav受入素材を追加"></a>
## 新增独立宿主侧链验收 WAV 素材

检查器绑定已保存的处理图，为主信号和单声道检测信号生成 WAV，并分别比较检测启用、重开工程和检测静音三种结果。在 Windows x64 上接受了 44.1 和 48 kHz 的基准 WAV，拒绝了错误的静音检测录音和改动后的输入素材。独立 DAW 的保存、重开和导出仍待验证。

检查器为不兼容的导出和 PCM 不一致返回机器可读的诊断。检测信号静音时的采集如果采样率错误，其他比较结果仍可查看。

<a id="visitのモノ検出配線を明示マトリクスで保持"></a>
## 用显式矩阵保留 Visit 的单声道检测路由

保存的 DSP 图通过显式矩阵将单声道检测信号复制到立体声压缩器的左右通道。Python 和 JavaScript 在选择、清除及重新打开 Visit 时保留路由，并比对反复后的检测信号和 PCM。将立体声源直接连到单声道输入时会拒绝。

<a id="モノ検出のfloat64レンダーとネイティブfloat32出力を比較"></a>
## 比较单声道检测器的 Float64 渲染与原生 Float32

Portable DSP 串行渲染支持主输入为立体声、检测器为单声道的配置。以 44.1 kHz 为每条路径比对 257 帧，增益、滤波和延迟链的最大绝对误差为零，侧链压缩约为 1.49×10⁻⁸。两条路径的原生 PCM 一次处理和重置后不等长分块处理的字节完全一致。

<a id="選択dspグラフと実測したネイティブ経路を照合"></a>
## 将选定的 DSP 图与已观测的原生路径匹配

在核对 WASAPI 记录前，验证了 44.1 kHz 的增益、滤波与延迟链及单声道检测侧链配置。两条路径各自拒绝了图不同、采样率不符及 ID 不存在的情况。使用 SDK 1.0.0 的公开读取接口进行图比对也得到相同结果。

<a id="ostfpの事前診断に実行時abiの照会を接続"></a>
## 在 OSTFP 预检中加入运行时 ABI 查询

Python 预检现在可报告文档版本、运行库 ABI、能力 ID 和必需的导出入口。两份 44.1 kHz 的 WASAPI 记录通过，采样率或处理路径不同的四份记录被拒绝。找不到库时仍能保留原始数据，并报告预备原生路径不可用。

<a id="テンポが変わるostfpの代替wavを照合"></a>
## 验证乐曲速度变化时保留 WAV 的覆盖范围

SDK 将跨越 120 到 240 BPM 变化的 960 Tick 换算为 36,000 帧。开发版与已发布的 SDK 1.0.0 中，Python 和 JavaScript 对保存区间及三帧补偿后的 PCM16 得出了相同结果。修改速度并更新摘要、但保留原 WAV 区间的项目包因帧覆盖不符而被拒绝。

<a id="代替wavの再レンダーで遅延補償とテールを検証"></a>
## 重渲染替代 WAV 时验证延迟补偿和尾音

使用七帧延迟和尾音以及三帧补偿后，处理图重渲染了 48,007 帧。去掉开头三帧后，保存的 Tick 范围内的 48,000 帧与预期 WAV 一致。JavaScript 也比对了同一 PCM 区间。将尾音缩短为两帧时验证器拒绝导出，并保留现有 WAV。

<a id="ostfpの代替wavをportable-dspの再レンダーと照合"></a>
## 比对 OSTFP 保留 WAV 与 Portable DSP 重渲染结果

保存的 Portable DSP 图在固定速度的 960 个源 Tick 范围内渲染了 48 kHz 的 48000 个单声道帧。Python 的 PCM16 与独立制作的 WAV 完全一致。JavaScript 重新执行处理图，核对了 Float64 输出的摘要及导出 WAV 的字节。渲染比对拒绝了先前无关的波形。

<a id="ostfpの代替音声を書き出すときに外部プリセットを照合"></a>
## 导出 OSTFP 保留音频时验证外部预设

预览会按声明的摘要检查宿主提供的预设，并保留原始 OSTFP 和替代 WAV。内容不匹配、文件超限、缺少摘要或必需外部素材未解析时均拒绝导出。JavaScript 将 Python 导出的 WAV 与项目包中的原文件逐字节比对。

<a id="別環境のサイドチェイン検証で保存プロジェクトと配線記録を照合"></a>
## 将保存的宿主工程和路由记录关联到侧链验证

WAV 比对现可记录工程和路由的摘要，并可重新计算先前报告。44.1 和 48 kHz 的参考宿主新旧报告均通过复核，替换路由记录也被拒绝。使用隔离配置启动独立 DAW 两次均停在插件扫描阶段，因此未取得导出文件。

<a id="wasapiのクライアントレートと実際のブロック長を比較"></a>
## 比较 WASAPI 客户端采样率与实测块大小

在 Windows x64 的 48 kHz 共享混音下，增益、滤波和延迟链及单声道检测侧链分别以 44.1、48 和 96 kHz 处理了各 150 块。提交前的 PCM 一致，实测调用均未超出块的音频时长。44.1 kHz 下两条路径各块分别为 441–889 和 441–448 帧，48 kHz 下均为 480 帧，96 kHz 下均为 960–972 帧。

<a id="wasapiトレース照合の適合試験を配布工程に追加"></a>
## 将 WASAPI 跟踪验收试验纳入分发检查

五项独立试验使用模拟素材检查外部跟踪比对。Windows 分发流程从解压后的 Portable DSP 源码 ZIP 运行这些试验。结果记录低于 QPC 分辨率的处理区间数。检查器会拒绝没有可测区间的观测。

<a id="wasapiの処理窓を外部トレースと照合できるようにした"></a>
## 为 WASAPI 处理区间与外部跟踪记录的比对做好准备

在 Windows x64 上，为两条 48 kHz 立体声路径各记录了 150 个处理块的线程 ID 和 QPC 区间。3 项 CTest、4 项记录复核和每条路径 8 项模拟跟踪检查均通过。Windows Performance Recorder 无法启用系统分析，因此尚未通过 ETW 观测等待和同步 I/O。

<a id="dsp処理区間のwindowsプロセスioを測定"></a>
## 测量 DSP 处理区间的 Windows 进程 I/O

Windows x64 Release 构建在 48 kHz 下对两条路径各观测了 300 块。每次均检测到一次同步对照读取，处理区间内未观测到读取、写入或其他 I/O 操作。两项自检和记录核验均通过。

<a id="wasapiのdsp処理中にデバッグcrtのヒープ操作を測定"></a>
## 测量 WASAPI DSP 处理期间的调试 CRT 堆操作

在 Windows x64 上，Debug 构建在 DLL 准备和销毁时检测到四次分配操作和四次释放。48 kHz 下，每种测试处理 300 块，增益、滤波、延迟和侧链在此 CRT 路径中均没有分配操作或释放。三项无需设备的测试和保留测量的核验均通过。

<a id="wasapi観測を実際にロードしたdllに紐付け"></a>
## 将 WASAPI 观测关联到实际加载的 DLL

Windows x64 共享输出分别测量了 48 kHz 的 300 个立体声块，涵盖增益、滤波、延迟及单声道检测侧链。PCM 符合预期，未观察到处理超出块时长。侧链有一次队列填充为零的观测。检查拒绝了其他 DLL 路径及篡改的观测或合规判定。

<a id="オフラインdspの拒否理由を要求内の位置に紐付け"></a>
## 将离线 DSP 拒绝定位到请求字段

Python 和 TypeScript 的公开渲染 API 在请求中定位采样率、通道数、图 ID、缺少检测输入和检测端口等拒绝。验收示例记录 SDK 返回的位置和原因。

<a id="midi-20レシーバーをsdk配布時の適合試験に追加"></a>
## 将 MIDI 2.0 接收器加入 SDK 分发验收

Windows x64 验收使用已发布的 SDK 1.0.0 并纳入原生接收器，共核验 53 个证据文件。五项比较测试通过，包括拒绝二进制不匹配、误差超限和重置失败。托管的三个环境尚待执行。

<a id="midi-20のumpをcレシーバーで鳴らす"></a>
## 用 C++ 接收器渲染 MIDI 2.0 UMP

Windows x64 C++ 接收器在 48 kHz 下分别以单块和分块渲染 2112 帧。PCM 一致，与独立计算的最大误差约为 5.34×10⁻⁸。发声过程中重置后输出静音。错误通道和缺少初始化的情况均被拒绝。

<a id="midi-20で重なる同音を別々に消音する参照例を追加"></a>
## 添加独立结束重叠同音的 MIDI 2.0 示例

后触发的 A4 先结束，复用其音符索引时，第一个音符的压力仍持续。开发版和已发布 SDK 1.0.0 均通过 10 个数据包和 4 次拒绝的验证。硬件输出尚未验证。

<a id="両サンプルレートで検出ルートだけを無効にしたostfpを照合"></a>
## 验证两种采样率的 OSTFP 仅变更检测路由

Windows x64 的 CLAP 分发测试在 44.1 kHz 和 48 kHz 下分别使用独立进程重新打开仅改变检测路由标志后的 OSTFP。开启、重开和关闭三种情况各 3000 帧，均精确匹配。未改变路由或改变主输入 WAV 的对照均被拒绝。独立 DAW 的启动画面显示，扫描已安装的 VST3 时停止响应。

<a id="サイドチェインの配布試験に441-khzと無効ルートの対照を追加"></a>
## 为侧链分发测试添加 44.1 kHz 和检测关闭对照

Windows x64 上的 CLAP 分发检查分别比较了 48 kHz 初始、重开、检测关闭输出和 44.1 kHz 重开输出的 3000 帧。所有最大绝对误差均为零。使用独立 REAPER 配置重试仍停留在 VST 扫描阶段，独立 DAW 的导出尚未验证。

<a id="サイドチェインの再読込と検出ルート無効時のwavを個別に照合"></a>
## 分别比较重开与关闭检测路由后的 WAV

Windows x64 上比较了 48 kHz 下 CLAP 参考输出的 3000 帧。检测路由开启、重开和检测输入为零的结果均精确符合预期，使用已处理 WAV 代替对照时被拒绝。四项 WAV 测试通过。独立 DAW 启动时停留在 VST 扫描阶段，导出仍待验证。

<a id="同じostfpのサイドチェインをvst3とclapで照合"></a>
## 使用 VST3 和 CLAP 检查同一个 OSTFP 的侧链

在 Windows x64 上，独立的 VST3 与 CLAP 进程读取同一 OSTFP 内的单声道检测素材。48 kHz 下的 512 帧分别符合各自预期。增益编辑仅影响 VST3，两个原始 PCM 均精确恢复。Python 和 JavaScript 在开发版和已发布的 SDK 1.0.0 上均通过，原有的 VST3 路由检查也通过。

[复现 VST3 和 CLAP 共享检测输入试验](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

<a id="他社daw向けのサイドチェインwav素材と照合を追加"></a>
## 新增其他 DAW 的侧链 WAV 素材和导出比对

从已验证的 OSTFP 生成了立体声主输入和单声道检测输入 WAV，并加入导出比对。参考宿主在独立进程重新打开 3000 帧，44.1 和 48 kHz 均完全匹配。测试发现了一帧偏移，转换为 PCM24 后也在容差内。第三方 DAW 导出尚未验证。

[复现侧链 WAV 检查](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

分发复现重现了独立 CLAP 验证器的非正规数处理缓慢警告。x86-64 侧链仅在 DSP 处理期间将非正规数视为零，宿主测试确认成功和拒绝输入均会恢复宿主的浮点模式。

<a id="同じclapバイナリーの独立検証とostfp再現を照合"></a>
## 将独立验证与 OSTFP 复现绑定到同一 CLAP 二进制文件

在 Windows 上，clap-validator 0.4.1 采集了侧链模块的生命周期验证，32 项通过，并留存 12 项跳过的原因。同一模块保存并重新打开 OSTFP，参考宿主在独立进程中核对了 4500 帧 PCM 和检测器路由。

[复现独立 CLAP 验证与 OSTFP 重放](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

<a id="独立ホストの編集ログを成果物と照合"></a>
## 核对独立宿主编辑日志与保留产物

Tools 启动检查器加入可选模式，将 DAW 事务日志与 Core 和 OSTFP 的预览、保存、重新打开和撤销产物核对。Windows 参考宿主的实时采集及离线回放均验证了四个案例和十六个事件。即便重新计算了日志摘要，修改重新打开记录仍会被拒绝。第三方 DAW 采集尚未验证。

[验证独立宿主事务日志](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

<a id="windowsの音声出力でモノのサイドチェインを照合"></a>
## 在 Windows 音频端点上验证单声道侧链

Windows 共享端点验证了 48 kHz 下的 3000 个立体声区块。独立单声道检测信号对左右声道施加相同衰减，输出和检测信号的所有样本均符合预期。一次处理超出区块音频时长，两次观察到队列填充量为零。无需设备的基本处理和侧链检查也均通过。

[复现 WASAPI 侧链检查](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

<a id="windowsの共有音声出力で連続処理を観測"></a>
## 在 Windows 共享音频端点上观测连续处理

默认 WASAPI 输出以 48 kHz 处理了 3000 个立体声区块。增益、滤波和延迟的所有采样一致，音频时钟推进约 30 秒。端点接收静音。处理时间没有超过对应区块的音频时长，也未观测到队列为空。最长事件间隔约 29.05 毫秒。

[复现 WASAPI 观测](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

<a id="3つのosで受入試験を比較するci経路を追加"></a>
## 新增比较三个操作系统验收结果的 CI 路径

分发 CI 已配置为在每个操作系统使用已安装的 SDK 和 C ABI，保存并比较六组结果。Windows 上用已发布的 SDK 1.0.0 通过六组检查，并验证了 44 个文件。单元测试确认拒绝操作系统或源码不一致、未执行的检查、PCM 变化和库错配。Linux 和 macOS CI 尚未运行。

[跨操作系统比较验收结果](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

<a id="参照受入試験の結果と成果物をまとめて保存"></a>
## 统一保存参考验收结果和产物

通过一个入口运行现有的能力、Portable DSP、Tools、MIDI 和 OSTFP 检查。分别记录通过、失败和未执行，并保留环境、日志及产物摘要。验证可检测修改、缺失和额外的文件。

[参考验收矩阵](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

<a id="bankprogramを受信側の音色に割り当て"></a>
## 将 Bank 和 Program 映射到接收方的音色

保持同一 OSTFP，只变更接收方映射。仅当总线、通道、Bank 和 Program 全部匹配时，在独立进程恢复乐器状态。九个拒绝案例报告了映射缺失或重复、乐器或状态缺失、状态变化或乐谱选择未解析，并保留了两个归档。开发版和已发布 SDK 1.0.0 的 Python 与 JavaScript 均通过。

[复现 MIDI 音色映射](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

<a id="ostfpから音源の保存状態を復元"></a>
## 从 OSTFP 恢复已保存的乐器状态

Windows x64 的 CLAP 参考宿主保存了乐器状态，并在独立进程中从 OSTFP 恢复。48 kHz 下每个声道的 64 个采样均一致，重新保存的状态字节也一致。乐器缺失、ID 不匹配和状态版本不兼容均保留原 OSTFP。被修改的成员在读取时被拒绝。开发版和已发布的 SDK 1.0.0 Python、JavaScript 均通过验证。

[复现乐器状态传递](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

<a id="反復とテンポ変更をまたぐdspシークを照合"></a>
## 验证跨重复段和速度变化的 DSP 定位

在 Windows x64 的 48 和 96 kHz 下，连续输出与重放前缀后的输出逐字节一致。在同一位置重置会清空延迟和增益状态。测试还验证了延迟对齐的旁路和尾音。已发布的 SDK 1.0.0 和先前的 ABI 1 库分别复现了结果。实际宿主回调性能尚未验证。

[复现 DSP 定位测试](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

组合增益和固定延迟的 C++ 堆测试通过。在旁路切换、尾音处理及回调外重置后的首次处理中，均未观察到 C++ 内存分配或释放。

另行在 48 kHz 下对 CLAP 侧链参考宿主进行了测量。64 帧时，20,000 次 CLAP 调用中有 4 次超过区块周期。1024 帧时没有超时。两种区块大小的 PCM 都与直接 DSP 一致。

<a id="clap参照音源で同音ノートの途中停止を検証"></a>
## 验证 CLAP 参考乐器中重叠音符的取消

OSTF 音符被分配 CLAP 音符 ID。取消一个音符时，同音高的另一个音符继续发声。Windows x64 参考宿主对比独立渲染的 PCM，并确认调整分块后输出一致。

[复现 CLAP 音符试验](SDK_ADOPTION.md#clap-note-identity-and-scoped-cancellation)

<a id="mpeの独立した発音とチャンネル再利用を照合"></a>
## 验证 MPE 音符隔离与通道复用

试验叠加两个 A4，验证特定音符的压力、独立止音和通道复用前的初始化。通道不足和旧 Upper Zone 等六种条件被拒绝。开发版和发布的 SDK 1.0.0 均能用 Python 和 JavaScript 复现。

[复现 MPE 试验](SDK_ADOPTION.md#mpe-note-identity-and-channel-reuse)

<a id="visit入口の音色選択をmidi-10とmidi-20で照合"></a>
## 比较 MIDI 1.0 和 MIDI 2.0 的 Visit 入口音色选择

六个案例检查了 Visit 入口的 Bank Select 和 Program Change。开发版和发布的 SDK 1.0.0 在 Python 和 JavaScript 中结果一致。已配置宿主路由时生成 MIDI 1.0 消息或 MIDI 2.0 UMP。数据不足、顺序相同或路由未解析时暂缓输出。

[复现 Visit 入口试验](SDK_ADOPTION.md#bank-and-program-at-a-visit-entry)

<a id="ostfp事前判定から代替wavの書き出しまで検証"></a>
## 验证从 OSTFP 预检到备用 WAV 导出

参考宿主根据可信交接报告及请求范围，导出原始保留 WAV 字节。试验拒绝已变更的依赖、摘要不匹配以及不完整的报告。对同一输出目标并发请求时仅生成一个完整文件，并保留 OSTFP 和已有输出。

[保留 WAV 导出步骤](SDK_ADOPTION.md#export-the-checked-retained-wav)

<a id="ostfpの読み取りと原本保持を個別に判定"></a>
## 分别评估 OSTFP 的读取和原始数据保留

Python 和 TypeScript 开发版新增预检 API。两端对正常 OSTFP 和 WAV 摘要不匹配的 OSTFP 得出相同结果。试听、离线渲染和实时执行需要各自的额外验证。

[预检约定和示例](SDK_ADOPTION.md#ostfp-opening-preflight)

<a id="ostfp引き継ぎで保存済み設定と代替音声を照合"></a>
## 验证 OSTFP 交接中的保存设置和保留音频

Windows x64 上开发代码与发布的 SDK 1.0.0 的 Python 和 JavaScript 结果一致。检查包括插件不可用时保持设置、外部预设未解析及摘要验证，以及 48,000 帧保留音频。输入、图、设置和请求范围变化时在解码前拒绝。

成员的 SHA-256 不匹配时，对应版本的验证器返回错误代码和成员路径。字节完整性错误没有 JSON Pointer。

[复现 OSTFP 交接](SDK_ADOPTION.md#ostfp-handoff-with-retained-audio)

<a id="同じ音高のノートを個別に制御する受入試験を追加"></a>
## 添加同音高音符独立控制的验收试验

公开的 SDK 1.0.0 与当前开发代码在 Python 和 JavaScript 重新打开 OSTFP 后，得到相同的音符 ID、压力目标和音频帧。Windows x64 的 C ABI 1 验证了独立控制、止音、重置和分块。固定 MIDI 1.0 通道的信息损失报告包含 ID 和 Tick。

[复现同音高叠加试验](SDK_ADOPTION.md#stacked-note-instrument-acceptance)

<a id="portable-dspの受入試験をc-abiに拡張"></a>
## 将 Portable DSP 验收扩展至 C ABI

Windows x64 新构建的 DLL 和已有 C ABI 1 DLL 在 44.1 和 48 kHz 下的增益、延迟、双二阶滤波和侧链输出一致。试验覆盖了分块、重置和无效输入拒绝。预分配处理器的堆内存测试单独通过。独立宿主的连续播放、回调耗时和 I/O 尚待验证。

CLAP 参考宿主在另一进程中重新打开项目，并验证了 4,500 帧音频、保存的设置和路由。回调计时发现了超出块周期的调用。

[复现 C ABI 试验](SDK_ADOPTION.md#native-processor-acceptance)

<a id="第三者向けのsdk受入試験を整備"></a>
## 准备第三方 SDK 验收测试

JavaScript 和 Python 的能力所见与 DSP 输出一致。验证了有界能力、不匹配拒绝以及增益、延迟和滤波输出。在 Windows 上记录并离线复验了 62 组 Tools 用例及 18 个发现与启动用例。

[第三方接入与验收](SDK_ADOPTION.md)

<a id="空のクリップにノートを保存する公開core-apiを追加"></a>
## 新增将音符暂存到空片段的公共 Core API

TypeScript、JavaScript 和 Python 开发版 SDK 可在已确认的乐曲中暂存音符。API 校验片段与原始 SHA-256，仅编辑音符数组，WAV 示例已改用该 API。Windows 上十八项测试通过。

[从 WAV 创建 Core 保存候选](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="音声フレームをsource-tickに変換するcore-apiを追加"></a>
## 新增将音频帧转换为源 Tick 的 Core API

TypeScript、JavaScript 与 Python 可从明确的起始 Tick 和采样率将音频帧转换为约分后的精确源 Tick。WAV 音符示例调用此公开 API。

[将音频帧与乐曲对齐](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="wavからcoreへの保存候補をjavascriptとpythonで照合"></a>
## 比对 JavaScript 和 Python 的 WAV 转 Core 候选

在 Windows 上使用隔离安装的 SDK 1.0.0 发行包执行了十四项对齐和暂存测试。包含小数速度的分数边界一致，两种实现读取对方的预览后生成了逐字节相同的 Core。

[使用 JavaScript 保存候选](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

<a id="単音wavからcoreスコアの保存候補を作成"></a>
## 从单音 WAV 生成 Core 保存候选

示例将已确认的网格位置写入一个空的旋律片段，只修改音符数组。使用已发布的 Python SDK 1.0.0 通过了十一项对齐和暂存测试。用随附 WAV 生成的 Core 通过验证，且无诊断。

[生成 Core 保存候选](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

<a id="wavのノート候補をテンポマップに合わせる"></a>
## 将 WAV 音符候选与速度图对齐

使用已发布的 Python SDK 1.0.0，可从选定的 WAV 起点将候选边界映射为分数源 Tick。Windows 上七项测试通过，覆盖速度变化、网格对齐后长度为零的候选及输入文件保留。

[将音符候选对齐到 Tick 的示例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

<a id="単音wavのピッチ推定を追加"></a>
## 新增单音 WAV 音高估算

Python 示例可在所选 PCM WAV 声道的一个或多个窗口中估算音高。JSON 保留未能估算音高的窗口在源文件中的帧位置。Windows 上六项测试通过，包括相邻窗口分组以及在静音处分隔候选。随附持续音 WAV 的八个窗口返回约 440.02 至 440.48 Hz。

[WAV 音高分析示例](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 已发布

同一提交在 Windows、Ubuntu 和 macOS 上通过分发和最低运行时九项操作验证。核验了 Portable DSP C ABI。重新下载的五个公开文件与 npm 包、Python wheel、源码 ZIP、验证报告及 SHA-256 清单一致。OSTF 规范仍为 6.0.0。

[公开照记录](../../../releases/receipts/SDK-1.0.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## 准备 SDK 1.0.0 发布候选版

npm 和 wheel 在 Windows 隔离环境中通过分发测试。与已发布的 SDK 0.15.0 相比，已有稳定 API 无变化，新增两个 TypeScript OSTFP 反复 API。正式发布需要在三个平台上验证候选提交。

[发布验证和分发流程](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## 将 OSTFP 反复 API 纳入 SDK 1.0 的稳定性候选

以已发布的 SDK 0.15.0 为基准，核验了两项新增的 TypeScript OSTFP 反复 API。在 Windows 最低运行时重跑了九项操作。静态路由及录音审阅的候选 ZIP 均与 Python 一致。

[稳定性候选操作](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## 采用 SDK 0.15.0 作为兼容性基线

公开的 npm 包和 wheel 与发布记录的哈希一致。独立 Core 的反复导入纳入稳定性候选范围。九项操作中的 16 个 TypeScript 条目与 18 个 Python 条目的声明和调用形式均保持一致。在 Windows 上，以最低运行时重新执行了 MusicXML 转换，并用候选 DLL 验证了 Portable DSP 的 C 客户端。

[SDK 0.15.0 发布核验记录](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## 在 OSTFP 反复预览中审阅录音帧

TypeScript 和 JavaScript 可审阅原生 PCM WAVE 区间。共享用例中的各 Visit 源帧、素材 SHA-256 和候选 ZIP 均与 Python 一致。测试也确认会拒绝篡改的审阅，并在复用现有计划时返回原始 ZIP。

[包含录音审阅的导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## 通过 TypeScript 和 JavaScript 将 MusicXML 反复导入 OSTFP

隔离安装的 npm 包和 Python wheel 对静态 Production 路由 OSTFP 的反复预览及候选字节完全一致。用例验证了素材保留，以及拒绝过期归档、过期小节映射和被修改的预览。录音审阅仍由 Python 提供。本次未运行托管 CI。

[OSTFP 反复导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 正式发布

同一提交通过了 Windows、Ubuntu 和 macOS 的分发检查。发布内容包括 npm 包、Python wheel、源代码 ZIP、验证报告和 SHA-256 清单。重新下载的五个文件与发布前的验证产物逐字节一致。规范版本为 OSTF 6.0.0。

[公开照记录](../../../releases/receipts/SDK-0.15.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## SDK 0.15.0 发布评估

SDK 0.15.0 包含独立 Core 的 MusicXML 有限反复导入和 Portable DSP 的 WAV 处理示例，采用 OSTF 6.0.0。将在 Windows、Ubuntu 和 macOS 上以 SDK 0.14.0 为基准核验候选提交及分发包。

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## 通过 TypeScript 和 JavaScript 将 MusicXML 反复导入独立 Core

有限反复操作通过小节映射将 MusicXML 中书写的小节对应到已有 Core 6.0.0 Score 的播放顺序。TypeScript 和 JavaScript 的 Conversion 新增预览与暂存 API。预览和候选字节与现有 Python 示例一致。九项稳定性候选范围保持不变。

[小节映射与操作示例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## SDK 1.0 分发包与最低运行时准备

本地构建的 SDK 0.14.0 npm 包和 wheel 在 Windows 上使用 Node.js 22.0.0 和 Python 3.11.0 通过九项检查。源代码 ZIP 验证增加了 SDK 范围表、npm 锁文件和包版本核对。正式候选版仍需在三个平台核对其自身提交。

[SDK 1.0 候选版发布判定](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## 按语言列出 SDK 1.0 稳定性候选操作

支持范围表列出 TypeScript/JavaScript 和 Python 的九项稳定候选操作、输入条件与公开 API。检查程序核对四种语言版本的操作和 32 个 API 链接与机器可读范围是否一致。表中记录 SDK 0.14.0 的发布验证结果及 1.0 候选包需要重新验证的条件。

[SDK 1.0 稳定性候选操作列表](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## 分发检查核验稳定 API 候选变更

TypeScript 声明或 Python 调用形式发生变化时，核对操作、导出名称、前后哈希和兼容性依据。0.14.0 发布验证记录和本地比较均无差异并通过。测试拒绝了未审查、重复和过期记录。

<a id="sdk-0140を互換性検証の基準に採用"></a>
## 采用 SDK 0.14.0 作为兼容性基线

SDK 0.14.0 发布的 npm 包和 wheel 与发布记录一致，并与在 Windows 上重新构建的包比较。九项稳定性候选操作的 TypeScript 声明和 Python 调用形式均一致。使用发布源码构建的 C 客户端在替换为开发中的 ABI 1 库后输出相同。

[SDK 0.14.0 发布验证报告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
