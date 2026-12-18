<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-019.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-019.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-019.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-019.md)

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

[全部记录](PROGRESS.md) · 1801–1900

<a id="24ビットwavのdcオフセットを除去する"></a>
## 去除 24 位 WAV 的直流偏移

从 develop 275e9e49 开始。独立 WAV 工具对每个 PCM24 声道以分数保存均值并将其减去。Windows CLI 检查了正负中间值、两端削波、奇数字节的单声道、跨多个块的立体声、空输入和已有输出保护。对校正后均值为 0 的输入，MCP 的输出和实测值与 CLI 一致。下一步调查 WAVE_FORMAT_EXTENSIBLE PCM 输入，并定义可区分容器宽度和有效位数的读取条件。 正式发布仍暂缓。 [直流偏移校正](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

<a id="24ビットwavの極性を反転して飽和数を報告する"></a>
## 反转 24 位 WAV 极性并报告饱和次数

从 develop 3ccae5b1 开始。独立 WAV 工具可反转全部 PCM24 声道或一个所选声道的极性。Windows CLI 核对了负端点饱和及计数、未选声道的保留、多个处理块、无饱和时反转两次和空输入。MCP 仅反转右声道。转为单声道后，饱和处残留一个量化单位，普通采样则相互抵消。下一步验证 PCM24 去除直流偏移时的有理数均值、舍入及饱和。 正式发布仍暂缓。 [极性反转步骤](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

<a id="24ビットの左右を平均してモノラルにする"></a>
## 对 24 位立体声的左右声道取平均以转为单声道

从 develop 4ddbb716 开始。独立 WAV 工具转换为单声道时保留 PCM24 位深。Windows CLI 验证了左右抵消、正负中间值、满量程、空输入、处理块边界以及拒绝单声道输入。MCP 检查了 3 帧输出和实测峰值，现有测试通过。下一步是实现 PCM24 极性反转，验证单声道反转及负端点饱和。 正式发布仍暂缓。 [单声道转换步骤](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

<a id="24ビットwavの前後をトリムして元の位置を記録する"></a>
## 裁剪 24 位 WAV 的首尾并记录源位置

从 develop c161949a 开始。独立 WAV 工具可裁剪 PCM24 首尾，并返回源文件起点与总帧数。Windows CLI 核对了剔除恰好等于 ±1 阈值的帧、奇数长度单声道、立体声处理块边界、选区内部静音及静音或空输入。MCP 记录源起点为第 1 帧，并以原位深将结果交给后续淡变。下一步是将 PCM24 双声道平均为单声道，检查中间值舍入及声道抵消。 正式发布仍暂缓。 [裁剪步骤](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

<a id="24ビットwavにフェードをかける"></a>
## 对 24 位 WAV 应用淡入淡出

从 develop 8e012b8c 开始。独立 WAV 工具的线性淡入淡出保留 PCM24 位深。Windows CLI 验证了奇数长度单声道、空输入、无淡变时字节一致，以及 8,194 帧的立体声。立体声淡入与淡出均跨处理块，全部采样与独立计算一致。MCP 验证了实测峰值和输出架构，WAV 与 CLI 结果逐字节相同。下一步是裁剪 PCM24 首尾，确认后续淡变可以使用源文件中的原始位置。 正式发布仍暂缓。 [淡入淡出步骤](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

<a id="24ビットwavのピークを指定値にそろえる"></a>
## 将 24 位 WAV 归一化至指定峰值

从 develop de68e80f 开始。独立 WAV 工具可在保持 PCM24 位深的同时归一化至指定峰值。Windows CLI 测试覆盖正端上限、负端满量程、静音或空输入，以及峰值跨处理块的立体声。MCP 验证了实测峰值和削波计数，WAV 输出与 CLI 逐字节相同。下一步是将同一 PCM24 输出路径用于淡入淡出，并检查范围端点和块边界。 正式发布仍暂缓。 [归一化步骤](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

<a id="24ビットwavのゲインを調整する"></a>
## 调整 24 位 WAV 的增益

从 develop c207b509 开始。独立 WAV 工具可在保持 PCM24 位深的同时应用固定增益。Windows CLI 验证了单位增益的字节一致性、半倍增益时正负样本的舍入、两倍增益时 3 个样本削波、静音、最大 float32 增益和跨多个块的立体声。MCP 的结果及 WAV 字节与 CLI 一致。包括 PCM16 在内的现有测试通过。下一步是将 PCM24 目标峰值归一化接入同一增益处理。 正式发布仍暂缓。 [增益处理步骤](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="24ビットステレオwavを左右に分けて再結合する"></a>
## 拆分并合并 24 位立体声 WAV

从 develop 0eb0bac0 开始。独立 WAV 工具的声道选择和立体声合并支持 3 字节 PCM24。Windows CLI 的 4,103 帧和空输入，以及 MCP 的奇数长度 3 帧样例，拆分后再合并均与源 WAV 逐字节相同。CLI 检查了输出字节率上限和混用位深。CLI 和 MCP 的现有 PCM16 分析及处理回归测试通过。下一步验证保持 PCM24 宽度的增益处理中的舍入、饱和及结果报告。 正式发布仍暂缓。 [拆分和合并声道](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

<a id="24ビットwavをサンプル値を保って連結する"></a>
## 保留采样值地拼接 24 位 WAV

从 develop b8c58313 开始。独立 WAV 工具按播放顺序拼接格式相同的 PCM24 文件。Windows CLI 检查了奇数和偶数字节的单声道、跨多个块的立体声和空输入。从拼接文件提取的两段分别与两个输入逐字节相同。无论输入顺序如何，不同位深均在输出前被拒绝。MCP 的输出架构和字节已核对。下一步验证 PCM24 的声道拆分和合并。 正式发布仍暂缓。 [WAV 拼接步骤](../sdk/portable-dsp/README.md#append-one-wav-after-another)

<a id="24ビットwavの前後に無音を追加する"></a>
## 在 24 位 WAV 两端添加静音

从 develop ea1a79e0 开始。独立 WAV 工具可在 PCM24 音频前后添加指定时长的静音。Windows CLI 检查了奇数长度的单声道、跨多个块的立体声静音、空输入及添加 0 帧。重新提取原范围恢复了源 WAV。音频数据本身未超限、但 RIFF 计入填充后超限的请求也被拒绝。MCP 的静音输出和重新提取的字节符合预期，CLI 和 MCP 回归测试通过。下一步是拼接格式相同的 PCM24 文件，并将各段与源文件逐字节核对。 正式发布仍暂缓。 [添加静音步骤](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

<a id="24ビットwavを逆再生用に書き出す"></a>
## 导出反向播放的 24 位 WAV

从 develop e866b1d8 开始。独立 WAV 工具可以反转 PCM24 帧顺序。Windows CLI 的单声道 3 帧、立体声 8,201 帧和空输入结果与独立生成的 WAV 一致，两次反转恢复了原始字节。MCP 验证了 3 帧往返和输出架构。现有 CLI 和 MCP 测试通过。下一步是在 PCM24 前后添加静音，并在根据帧宽和 RIFF 大小上限计算时计入填充。 正式发布仍暂缓。 [反向导出步骤](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

<a id="24ビットwavの指定区間を切り出す"></a>
## 提取 24 位 WAV 的指定范围

从 develop 547da118 开始。独立 WAV 工具支持提取 3 字节 PCM24 范围。CLI、本地 JSON 和 MCP 保留采样值、位深、采样率与声道顺序。Windows CLI 测试涵盖奇数字节单声道、空范围、跨多个块的立体声、超范围请求及现有文件保护。MCP 输出符合架构并与 CLI 的 WAV 逐字节相同。现有 PCM16 测试通过。下一步采用相同输出头反转 PCM24 帧顺序，验证边界和填充。 正式发布仍暂缓。 [提取步骤](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

<a id="独立wavツールで24ビットpcmを解析する"></a>
## 使用独立 WAV 工具分析 24 位 PCM

从 develop 914d31db 开始。CLI、本地 JSON 和 MCP 可以分析单声道及立体声的 3 字节整数 PCM。峰值、RMS、直流偏移、峰值因数、立体声与 Mid/Side 测量均以 8,388,608 为满量程。Windows 验证覆盖奇数字节的单声道数据、跨 4,096 帧读取、左右声道相差一个量化单位、与 PCM16 比较直流偏移，以及拒绝 PCM24 输出操作。现有 PCM16 测试通过。下一步检查输出头和奇数字节填充，以便提取范围时保留 PCM24 字节。 正式发布仍暂缓。 [分析步骤](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

<a id="通知待ちでも適用済みの結果を再取得する"></a>
## 通知待发送时重新获取已应用的结果

从 develop 9fc65854 开始。Project Sync 更新通知待发送时，已获授权的客户端可获取同一请求的提交结果，响应带有 `sync: pending`。Windows VST3 和 CLAP 参考测试验证了不会重复写入、拒绝同 ID 的不同内容和旧连接的查询、推迟新编辑和撤销，以及通知恢复后的结果。OSTFP、SQLite 和 Project Sync 回归测试通过。下一步验证独立 WAV 分析中的 PCM24 读取与归一化。外部传输尚未验证。 正式发布仍暂缓。 [复现检查](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="プラグインの読み取り中に切断された操作を止める"></a>
## 在读取插件期间客户端断开时停止操作

从 develop 668784a3 开始。通用参考宿主读取插件状态后再次检查连接和权限。在 Windows VST3 和 CLAP 上复现了读取后立即断开的场景，目录访问、预览、提交、结果重取和撤销均被拒绝。核对了拒绝时的原生状态、项目修订和宿主撤销记录。现有 OSTFP、SQLite 和 Project Sync 测试通过。下一步检查通用操作入口如何区分待发送的同步通知与已应用的结果。独立 DAW 和远程连接尚未验证。 正式发布仍暂缓。 [复现检查](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="処理前後のクレストファクターを比較する"></a>
## 比较处理前后的峰值因数

从 develop df4faf1a 开始。可以比较相同范围和窗口的峰值因数。实际文件中，增益减半时比值保持，增益加倍使一个样本削波，比值从约 1.8974 降至 1.7888。任一侧为静音时差值为 null。CLI 与本地 JSON 结果一致，包括 MCP 架构验证在内的现有测试通过。下一步检查独立 WAV 读取器对 PCM24 的支持。 正式发布仍暂缓。 [比较步骤](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)

<a id="独立portable-dspでwavのクレストファクターを測る"></a>
## 使用独立 Portable DSP 测量 WAV 的峰值因数

从 develop d921f7f7 开始。可以按选定范围和窗口获取 PCM16 WAV 各声道的峰值与 RMS 比值。五帧立体声样例左声道为 √5，右声道为 √(5/2)。验证了静音、空选区和较短的末尾窗口。CLI 与 MCP 的 JSON 一致，现有 CLI、本地 JSON 和 MCP 测试通过。下一步是比较处理前后相同窗口的比值。 正式发布仍暂缓。 [Portable DSP 分析指南](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

<a id="カタログ差分の読込失敗から再取得する"></a>
## 在目录增量读取失败后重试

从 develop 5088a122 开始。先读到实际 VST3 或 CLAP 设备的目录变更，随后另一设备读取失败。unavailable 不返回部分结果，重试时每项未获取的更新只返回一次。第二次读取期间更换订阅，无论读取成功与否均返回 closed。两种格式的 OSTFP、SQLite、撤销和 Project Sync 回归测试均通过。下一步是在独立 Portable DSP 中用峰值与 RMS 测量 WAV 的峰值因数。 正式发布仍暂缓。 [复现重试](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="閲覧権限のあるカタログだけ差分を取得する"></a>
## 只获取有权读取的目录变更

从 develop 918873a2 开始。参考宿主的订阅客户端可以查询目录增量。VST3 和 CLAP 的名称变更可在不推进 Project Sync 修订的情况下检测到。响应排除了无权限的条目。双向验证了重新获取、替换订阅、重新连接、移除可读目标及断开连接。两种格式的 OSTFP、SQLite 和 Project Sync 回归测试均通过。下一步验证增量查询期间的读取失败、订阅失效和重试。 正式发布仍暂缓。 [复现增量查询](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="1つのプロジェクトで各デバイスのカタログ改訂を独立に扱う"></a>
## 在同一项目中独立维护各设备的目录修订

从 develop ce5457ca 开始。同时打开专用的 VST3 和 CLAP 测试设备后，通知只更新发出通知的设备目录。宿主拒绝该设备的过期提案，可应用另一设备已预览的提案。应用编辑后，共享项目修订推进并拒绝旧提案。撤销恢复两个设备的状态字节并保留各自的目录修订。OSTFP、SQLite 和 Project Sync 回归测试通过。下一步是让客户端独立于项目修订检测权限范围内的目录变更。 正式发布仍暂缓。 [使用测试插件复现](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="vst3のパラメーター名変更を共通カタログへ反映する"></a>
## 将 VST3 参数名变化反映到共用目录

从 develop 2cf5de8e 起，专用 VST3 测试模块恢复状态时发出 kParamTitlesChanged。宿主重新读取 Recalled gain，将目录版本推进一次，值和项目版本不变。旧提案被拒绝，新编辑的 Undo 恢复状态字节。对应 CLAP 测试、常规 VST3 音频及两种格式的 OSTFP、SQLite、Project Sync 均通过。下一步核对同一项目中一个设备的通知不会推进另一个设备的目录版本。正式发布暂缓。 [VST3 复现步骤](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

<a id="clapのメタデータ通知でカタログ改訂を進める"></a>
## 收到 CLAP 元数据通知时推进目录版本

从 develop e37949f5 起，专用 CLAP 测试插件恢复状态时把显示名从 Gain 改为 Recalled gain，并同时发出元数据与数值通知。参考宿主将目录版本推进一次，两套 SDK 均核对了变化后的名称。增益与项目版本保持，旧提案被拒绝。再收到仅数值通知时目录版本不变；新编辑及 Undo 核对原始状态字节。11 项 CLAP 测试和 VST3、CLAP 保存及同步回归通过。下一步将 VST3 标题变化通知接入同一目录路径。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

<a id="clapの状態復元で実機の値更新通知を受け取る"></a>
## 恢复 CLAP 状态时接收原生数值刷新通知

从 develop 560c7e79 起，CLAP 测试宿主向参考客户端返回原生数值刷新通知次数。每次有效恢复收到一次 CLAP_PARAM_RESCAN_VALUES；损坏的状态不触发通知或写入。恢复到 25% 时保留目录和项目版本，拒绝旧提案，再应用新提案到 50%。Undo 恢复 25% 的状态字节。十项 CLAP 测试以及 VST3、CLAP 保存、SQLite 与 Project Sync 通过。下一步沿同一路径验证元数据变化通知与目录版本。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="ローカルharmonyワーカーへ固定拍子を渡す"></a>
## 将固定拍号传给本地 Harmony 工作进程

从 develop f933dbf3 起，两套 SDK 的本地工作进程示例可显式选择协议 2。独立工作进程区分同为 2880 tick 的 3/4 和 6/8 并按拍号选择进行。旧响应版本、拍号与小节长度不相符的响应均被拒绝。随附进程在新旧协议下的 6/8 Core 哈希一致。包括既有协议 1 在内的七项测试通过。下一步在参考宿主检查真实 CLAP 的目录更新通知。正式发布暂缓。 [本地工作进程示例](../../../MUSIC_GENERATION_ENGINE.zh.md#local-harmony-provider)

<a id="harmony-providerへ固定拍子を渡す"></a>
## 把固定拍号传给 Harmony Provider

从 develop aec96133 起，两套 SDK 通过 HarmonyGenerationContext.meter 传递固定拍号，可区分等长的 3/4 和 6/8。省略拍号的旧候选与原乐谱复核后可应用，指定错误拍号的候选被拒绝。145 项 JavaScript、116 项 Python 与五项既有本地工作进程测试通过。重生成固定 6/8 四小节时，两套 SDK 的 Core 与此前 5622 字节完全相同。下一步增加向本地工作进程显式传递拍号的路径。正式发布暂缓。 [API 参考](../sdk/API_REFERENCE.md)

<a id="固定68の4小節をコード生成から試聴までつなぐ"></a>
## 连接固定 6/8 四小节的和弦生成与试听

从 develop 4a5ecddc 起，两套 SDK 的既有作曲示例接入固定 6/8 模板。种子 4 的 C、Dm、F、C 每个和弦持续 1440 Source Tick。带八个主旋律音、八个贝斯音和 32 个鼓点的 5622 字节 Core 在两套 SDK 中一致，Validator 无诊断。独立 Portable DSP 将 96 个事件渲染为 48 kHz 的 288000 个立体声帧，两种 257 与 4096 帧分块的 WAV 完全一致。七项生成与作曲及六项试听测试通过。下一步传递拍号，让 Harmony Provider 区分等长的 3/4 与 6/8。正式发布暂缓。 [图解和试听步骤](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="固定68の2小節を独立portable-dspで試聴する"></a>
## 用独立 Portable DSP 试听两个固定 6/8 小节

从 develop e6b1798f 起，两套 SDK 的两小节生成示例和试听支持固定 6/8。包含四个主旋律音、四个贝斯音及 16 个鼓点的 3397 字节 Core 一致，两种 Validator 均无诊断。独立 C ABI 以 48 kHz 生成 144000 帧立体声 WAV，在 257 与 4096 帧分块下逐字节一致。六项生成及五项试听测试通过。下一步在四小节 compose-offline 中将和弦生成连到固定 6/8 试听。正式发布暂缓。 [生成与试听指南](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="カタログ更新後に旧undoの実機書き込みを止める"></a>
## 目录更新后阻止旧 Undo 写入实际设备

从 develop 9884d42e 起，Windows VST3、CLAP 提交 62.5% 增益后改动测试映射。旧 Undo 返回 catalog-changed，保留实际设备状态和项目版本。使用当前目录的 12.5% 编辑可执行，其 Undo 完整恢复 62.5% 时的状态字节。既有 OSTFP、SQLite、Project Sync 测试通过。下一步用两套 SDK 生成固定 6/8 两小节 Phrase，再用独立 Portable DSP 试听。正式发布暂缓。 [参考测试](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="カタログ更新後の古いゲイン編集案を止める"></a>
## 目录更新后阻止过期的增益提案

从 develop ec01949e 起，VST3、CLAP 测试适配器复现了预览后及宿主验证后的目录变化。旧版本返回 catalog-changed，授权目录中已消失的 ID 返回 denied。两种情况均保留实际设备状态、项目版本和 Undo。使用同一请求 ID 的新提案可执行并撤销。真实音频、OSTFP、SQLite 和八步 Project Sync 测试通过。下一步核对应用后目录变化时旧 Undo 与新编辑的行为。正式发布暂缓。 [参考测试](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="意味idが同じ複数デバイスから操作先を選ぶ"></a>
## 从共享语义 ID 的多个设备中选择目标

从 develop 670dafc6 起，VST3 与 CLAP 都找到相同语义 ID 的增益时，参考客户端会等到选定目标才创建编辑提案。保留两台设备的状态字节和项目版本 1。只读连接及无目标权限的连接也不创建提案。选定后的真实设备编辑、Undo 和既有 OSTFP、SQLite、Project Sync 测试通过。下一步验证目标选定后目录版本变化时重新查询和拒绝旧提案。正式发布暂缓。 [参考测试](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3とclapのゲインを意味idで見つける"></a>
## 按语义 ID 查找 VST3 和 CLAP 增益

从 develop 9eb0cbe8 起，两种格式的参考宿主都连同说明、语义 ID 和来源公开用于测试的线性增益。客户端在授权目录中核对含义与单位，再以参数本身的 ID 提案。Windows 的 VST3 ID 17 和 CLAP ID 0 核对相同请求、25% 音频、读回和 Undo。既有 JavaScript、Python 目录验证、OSTFP 保存与恢复、SQLite 和 Project Sync 测试通过。共用词汇、外部连接、独立 DAW、AU、AAX 未验证。下一步验证多个候选的语义 ID 相同时，在选定目标前不写入。正式发布暂缓。 [参考测试](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="固定68のbassとphraseを生成する"></a>
## 生成固定 6/8 的 Bass 和 Phrase

从 develop 733912f9 起，Bass 分别为根音和五度生成一个附点四分音符。480 PPQ 示例的起点为 Source Tick 1440、2160，各持续 720 tick。核对自定义 Provider 收到的 6/8 拍信息、保留其他轨道，以及读回包含两个旋律音、两个贝斯音和八个鼓点的 Phrase。两套 SDK 的 Core 字节一致，Validator 均无诊断。通过 145 项 JavaScript 和 116 项 Python 测试。正式发布暂缓。下一步按多插件设计验证参考宿主的跨格式共用操作边界。 [生成指南](../../../MUSIC_GENERATION_ENGINE.zh.md) · [OSTF Tools 设计](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="固定68のメロディーを付点四分音符2つで生成する"></a>
## 用两个附点四分音符生成固定 6/8 的旋律

从 develop 6cb56992 起，固定 6/8 的空片段可将根音和五度各放一拍。960 PPQ 示例起于 Source Tick 2880、4320，各持续 1440 tick。两套 SDK 向自定义 Provider 提供 6/8 和两拍间隔，生成相同的 980 字节 Core。重开仅含乐谱的 OSTFP 得到同一 Core，两种 Validator 均无诊断。拒绝奇数 PPQ、保护范围、错误音数和错误拍间隔。下一步用同一时钟验证固定 6/8 Bass。正式发布暂缓。 [Melody API](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

<a id="clap音源で1ブロックに128件の音量変更を処理する"></a>
## 在 CLAP 音源的一个块内处理 128 次音量变化

从 develop 45804d58 起，把相同音量事件送入独立 DSP 和八声部 CLAP 音源，在 48 kHz、256 帧的连续 128 个块中输出一致。Windows 参考宿主测量三次，每次每条路径记录两万次回调。CLAP 中位数为 30.4–31.8 µs，P99 为 108.7–157.2 µs。超过 5.33 ms 的次数分别是 4、4、1。既有 Pitch Bend 测量和全部十项 CLAP 测试通过。下一步让离线 Melody Generator 支持固定 6/8。正式发布暂缓。 [测量条件和复现方法](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

<a id="独立clap音源で発音中のノートの音量を変える"></a>
## 在独立 CLAP 音源改变发声音符的音量

从 develop ea4a1c59 起，单声部和八声部 CLAP 参考音源将指定 MIDI 声道和琴键的音量事件接到现有 `note_gain`。按顺序把力度得出的增益乘以 0.5、2、0.5，其他声道相同琴键维持原音量。128 帧一起处理和每块 64 帧的输出与独立 DSP 逐采样相同。含无效值的块保留输出及发声状态。Windows 十项 CLAP 测试通过。下一步测量大量音符音量事件的耗时与输出。正式发布暂缓。 [真实设备测试](../sdk/portable-dsp/README.md#clap-sine-note-volume)

<a id="実機を元に戻せないときは旧セッションを終了する"></a>
## 无法恢复实际设备时关闭旧会话

从 develop e2985587 起，在 VST3 和 CLAP、以及两个相同 VST3 的配置中，复现第二个恢复失败且第一个也无法回滚。宿主不发同步通知，撤销旧订阅和本地查看、编辑及结果获取。保留版本 14 的 ZIP 并重开恢复两个状态。新会话保存版本 15 的编辑，再通过版本 16 的 Undo 恢复原 ZIP。下一步验证独立 Portable DSP CLAP 音源的单音符音量表达。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="再読込中に確定した新しい保存を保持する"></a>
## 保留重读期间提交的新保存

从 develop a32da9d8 起，真实设备恢复保存版本 10 期间，另一 Node 进程提交版本 11。VST3 与 CLAP、两个 VST3 两种配置都将实时状态回滚至恢复前，保留版本 11 ZIP 和之前的同步视图。重开的会话从版本 11 开始，经版本 12 编辑及版本 13 Undo，完整恢复获胜 ZIP。下一步验证当原生回滚本身失败时订阅和权限会失效。正式发布暂缓。 [复现步骤](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="別プロセスが保存したostfpを複数デバイスに反映する"></a>
## 将另一进程保存的 OSTFP 应用到多个设备

从 develop 2433eb44 起，多个设备可以重读另一 Node 进程保存的下一个 OSTFP。真实 VST3 和 CLAP、以及同产品两个 VST3 的配置下，让第二个恢复失败也会回滚第一个，保留已保存 ZIP 和同步版本。重试恢复两个设备后只发布一次版本。新编辑的 Undo 恢复另一进程的 ZIP。下一步验证恢复期间又提交更新保存的竞争。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="同じvst3製品を2つ挿したときの状態を区別する"></a>
## 区分同一 VST3 产品的两个实例状态

从 develop d01ba45d 起，可按声道 ID 和设备 ID 指定保存目标。在同一 Production 声道打开同一产品的两个实例，用实际模块核对分别保存、对第二个执行 Undo、以及重开。两套 SDK 解析到相同的各自引用，Undo 保留首个已保存值并恢复第二次保存前的 ZIP。在恢复状态前拒绝两个实例分配同一目标。既有 VST3、CLAP 保存与自动化也通过。下一步将另一进程保存的共用检查点应用到所有已打开的原生实例。正式发布暂缓。 [复现步骤](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="vst3とclapを同じostfpに保存する"></a>
## 将 VST3 与 CLAP 保存到同一个 OSTFP

从 develop 203a1f10 起，真实 VST3 与 CLAP 共享 SQLite 中的同一 OSTFP 检查点。依次保存 VST3 50% 和 CLAP 37.5%，Undo CLAP 后完整恢复先前 VST3 仍为 50% 的 ZIP。保留乐谱、WAV 和另一设备状态，两套 SDK 解析到相同保存引用。另一设备有未保存值时暂停发布同步视图，同时保留已提交 ZIP 与未保存值。重开后也验证了编辑和 Undo。下一步在插入同一产品的多个实例时按保存目标的设备 ID 区分状态。正式发布暂缓。 [两个真实设备的验证步骤](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="複数デバイスの編集確定と同期ビュー発行をまとめる"></a>
## 统一多设备编辑提交与同步视图发布

从 develop 7a329955 起，真实 VST3、CLAP 参考宿主的 Apply、Undo 和同步视图发布走同一处理路径。预览、过期提案、断开后的操作及重试没有新版本。视图获取失败测试保留实际设备数值及最后已发布视图，只重试同步即可送达新版本。两种格式既有 OSTFP 测试各通过 17 个阶段。当前共用路径处理内存中的即时数值变化。下一步将两种格式绑定到一个 OSTFP 检查点，验证保存和 Undo 不影响另一个设备。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="複数デバイスの操作権限をproject-sync購読に結ぶ"></a>
## 将多设备操作权限绑定到 Project Sync 订阅

从 develop 393da969 起，VST3 与 CLAP 参考宿主把客户端操作权限绑定到订阅。VST3 订阅改为仅曲名后，旧连接的枚举、读取、编辑、结果恢复和 Undo 均失效。重连也不能取旧回执，仍连接的客户端可读取提交结果，并编辑及 Undo CLAP。既有 OSTFP 保存和 Undo 在两种格式中各核对 17 个阶段。本示例由宿主在提交后显式发布视图。下一步统一提交与视图发布，验证失败和重试不会额外发出版本。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="接続ごとにデバイスの表示と編集結果を制限する"></a>
## 按连接限制设备可见范围和编辑结果

从 develop b7e8ad77 起，两个编辑者与一个只读客户端连接同一 VST3、CLAP 项目。按客户端限制可见范围，对同一 VST3 以相同请求 ID 提交的两项结果可分开获取。拒绝他人的 Undo、旧版本和只读编辑，也拒绝来自已断开客户端的枚举、读取、重试和 Undo。剩余客户端可 Undo VST3 修改，并继续编辑 CLAP 和恢复原状态。既有单体、OSTFP、SQLite 和 Project Sync 测试通过。正式发布暂缓。下一步将多设备客户端绑定到 Project Sync 订阅，核对范围变化和失效。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="1つのプロジェクトからvst3とclapのゲインを操作する"></a>
## 在同一项目控制 VST3 和 CLAP 增益

从 develop 1974b343 起，一个参考宿主同时打开真实 VST3 和 CLAP，JavaScript 客户端用同一流程枚举、预览、提交、读取和 Undo。两种格式都验证 25% 的音频，Undo 恢复原状态字节。另一设备状态保持不变，拒绝隐藏目标、目标 ID 不符、旧版本以及撤销写权限后的 Undo。既有 OSTFP、SQLite 和 Project Sync 测试通过。公开 SDK API 和正式发布的处理沿用上一阶段。下一步在同一项目按用户隔离权限与结果。 [复现步骤](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="保存済みの点の削除とundoを別toolに同期する"></a>
## 将已保存点的删除与 Undo 同步给另一 Tool

从 develop 7ab2392a 起，Python、JavaScript 和两个真实 VST3 Tool 核对了同一点删除、Undo、竞争值更新及复核后删除的 12 个阶段。预览、撤权、竞争失败提案、过期值及删除最后一点的请求均未额外读取。保留 CLAP 选择，并验证 VST3 和 CLAP 音频以及既有插入、替换同步。独立 DAW、AU 和 AAX 未验证，正式发布暂缓。下一步研究 VST3、CLAP 参考宿主，使用统一入口枚举、查询、编辑及 Undo。 [同步复现步骤](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

<a id="実vst3-toolから保存済みの点を削除する"></a>
## 从真实 VST3 Tool 删除已保存的点

从 develop 71aead03 起，真实 VST3 提案以已确认值作为 `before`、以 `after: null` 表示删除，保存字节与两套 SDK 一致。另一连接先在该点保存 0.75 时拒绝过期删除；基于最新值的提案 Undo 完整恢复获胜 ZIP。也核对了撤权、删除最后一点、音频及既有插入和替换同步回归。正式发布暂缓。下一步验证其他 Tool 收到已提交删除、Undo 与竞争结果。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="保存済みオートメーションの点を削除する"></a>
## 删除已保存的自动化点

从 develop 3ad7636b 起，两套 SDK 均可删除数值型设备阶跃轨道的一个现有点。删除 Source Tick 1 生成相同 ZIP，真实 VST3 和 CLAP 在帧 1 与 2 保留前值。删除首点后，直到新首点前基准值未解析。拒绝删除最后仅存的一点。另一进程 Undo 恢复原 ZIP 和 VST3 音频，既有插入、替换与同步测试通过。下一步从 Tool 提议删除，核对已确认值和原 ZIP。正式发布暂缓。 [API 契约](../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="挿入undo競合で確定した点を別toolに同期する"></a>
## 将插入、Undo 与竞争中获胜的点同步给另一 Tool

从 develop f42987ac 起，Python、JavaScript 和两个真实 VST3 Tool 核对 13 个阶段，包括空闲位置、插入、Undo、另一轨道保存、以及同一位置的竞争。监视 VST3 的 Tool 读取 `null → 0.125 → null`，也取得先保存到该位置的 `0.375`。预览、拒绝和旧提案重试没有增加读取。既有替换与重新提案的同步通过。正式发布暂缓。下一步在两套 SDK 验证删除既有点后继承的值和 Undo。 [真实设备同步示例](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="実vst3-toolの挿入案で保存とundoを検証する"></a>
## 验证真实 VST3 Tool 插入提案的保存与 Undo

从 develop 02d50f5b 起，Windows 真实 VST3 Tool 声明空闲 Source Tick 插入能力，并经共用接口返回提案。返回字节与两套 SDK 一致，Tool 拒绝另一轨道和 `before` 为数值的请求。宿主核对回复，在 SQLite 保存，拒绝同一 Tick 的冲突，并通过 Undo 完整恢复原 ZIP。正式发布暂缓。下一步在另一 Tool 的 Project Sync 视图检查插入、先获胜的竞争保存及 Undo 的提交结果。 [真实 Tool 复现步骤](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="空き位置への挿入をtoolから提案する"></a>
## 从 Tool 提议在空闲位置插入

从 develop 423a5845 起，Tool 可通过 `insert-saved-device-automation-point` 和 `before: null` 提议在空闲位置新增点。两套 SDK 的提案字节一致，只有替换权限无法协商插入。既有 SQLite 参考宿主验证了预览、撤权、提交和 Undo。另一连接先保存同一个 Tick 时拒绝过期提案，重新指定最新 ZIP 也会为已占用位置返回 `occupied-point`。真实 VST3 和 CLAP 音频以及既有替换与同步测试通过。下一步接入会返回插入提案的真实 VST3 Tool。正式发布暂缓。 [提案复现步骤](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="保存済みの空いているsource-tickに点を挿入する"></a>
## 在已保存自动化的空置 Source Tick 插入一个点

从 develop dd8bd82d 起，两套 SDK 可指定数值型设备阶跃轨道，在空闲位置插入一个点。在 Source Tick 2 插入得到相同 ZIP，Windows 的真实 VST3 输出只有采样帧 2 从 0.5 变为 0.125。CLAP 音频、已有点和其他成员保留，Undo 恢复原 ZIP 与音频。竞争保存后重新插入的 Undo 也保留预先保存的 CLAP 编辑。既有替换与同步、音乐生成的数组插入回归也通过。下一步接入检查空闲位置和原 ZIP 的 Tool 提案。正式发布暂缓。 [API](../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="型付きパラメーター提案の検証を両sdkで公開する"></a>
## 在两套 SDK 公开带类型的参数提案验证

从 develop a9f9e054 起，原先位于参考示例中的带类型提案验证可直接在 TypeScript/JavaScript 和 Python 开发版 SDK 使用。23 项即时编辑、26 项自动化中，拒绝原因的顺序、值及单位、块和帧的上限判断一致。真实 VST3 布尔与自动化、真实 CLAP 选项、两种格式的保存、Undo、重开 17 阶段均通过。API 索引和四语文档已更新。正式发布暂缓。下一步在已保存自动化的空置 Source Tick 插入点，验证时序和 Undo。 [API 契约](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

<a id="保存履歴17段階を実vst3-toolで読み直す"></a>
## 在真实 VST3 Tool 上重读 17 阶段保存历史

从 develop 070ab42c 起，对于真实 VST3 与 CLAP 各自的保存历史，把 Python 与 JavaScript 生成的视图数据送给两个真实 VST3 Tool，逐字节核对 17 阶段。重开时替换两份订阅，并拒绝旧连接的通知及低于请求版本的响应。重复通知和被拒绝编辑均不引起额外读取。重建的探针通过既有参数同步与保存自动化回归。下一步将带类型提案验证做成两套 SDK 的公共 API。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存と再オープンをjavascriptでも照合する"></a>
## 在 JavaScript 中也核对带类型编辑的保存与重开

从 develop fb73cc7c 起，JavaScript 也读取 Python 参考宿主使用真实 VST3、CLAP 分别记录的 17 阶段 OSTFP。编辑、Undo、保存竞争、重开后编辑的 ZIP 一致性、显示增益、同步版本及通知均匹配。旧实例快照被拒绝。既有八步真实 VST3 ABI 测试通过。下一步用真实 VST3 同步 ABI 重放新历史，核对重开时订阅替换。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="最新の保存から新しい実プラグインを開き直す"></a>
## 用新的真实插件实例打开最新保存

从 develop b48cfdd3 起，可把保存的 OSTFP 加载到新的声音处理实例，保留保存版本并启动另一个 Project Sync 会话。Windows 的新真实 VST3、CLAP 进程恢复 SQLite 版本 8，拒绝旧会话的提案。新编辑和 Undo 保存为 SQLite 版本 9、10，同步侧通知新实例的版本 2、3。Undo 原样恢复重开时的 ZIP 与实际插件状态。下一步在 JavaScript 侧也重放并核对这段保存和重开历史。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="応答の回収より後続の保存が先だった場合に最新のzipを保つ"></a>
## 后续保存早于响应恢复时保留最新 ZIP

从 develop 7ab4bc7a 起，真实 VST3、CLAP 的 Apply 保存版本 7，返回原响应之前另一 Node 进程保存了版本 8。仍可从 SQLite 核对版本 7 的记录，但不会发出过期通知，保留最新 ZIP 和此前音频。预览和应用要求重开，之前提交的结果仍可获取。下一步从最新保存打开新会话，拒绝旧请求并验证新编辑和 Undo。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="undoの保存応答が途切れたときに復元結果を回収する"></a>
## Undo 保存响应中断时恢复撤销结果

从 develop 2b928789 起，Undo 也核对同样的 SQLite 保存记录。真实 VST3 与 CLAP 验证，提交前中断时保留上次编辑与重试 Undo 的能力，提交后响应丢失时对恢复原 ZIP 的版本 3 只通知一次。另一进程也可取得同一 Undo 回执，首次应用的结果保留。下一步测试响应恢复前另一进程已作后续保存，确认要求重开而不公布旧状态。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存応答が途切れたときに結果を回収する"></a>
## 带类型编辑的保存响应中断时恢复结果

从 develop 73f4c0bd 起，保存响应中断时按原版本、保存候选字节和操作 ID 核对 SQLite 记录。真实 VST3 与 CLAP 中，提交前中断会还原状态；另一提案提交后丢失响应时，返回已保存的版本 2 并且只通知一次。恢复提交结果及重试均不重写插件或 SQLite，Undo、竞争和重读测试也通过。下一步制造 Undo 提交后响应丢失，验证只通知一次恢复后的 ZIP 与版本。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="競合に勝った保存を再読込して編集を再開する"></a>
## 重读获胜保存并继续编辑

从 develop bef6c84b 起，竞争保存后参考宿主可重读下一已提交版本。真实 VST3 和 CLAP 中，目标 37.5%、另一设备 50% 的版本 4 只通知一次，旧的失败提案被拒绝。新提案以 62.5% 保存为版本 5；Undo 原样恢复获胜 ZIP 和原生状态，并通知版本 6。错过多个版本时要求重开，不更新显示或音频。下一步验证提交后响应丢失时从 SQLite 应用结果恰好反映一次版本。正式发布暂缓。 [重读步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集が保存競合に負けたときの音声を復元する"></a>
## 带类型编辑在保存竞争中失败时恢复音频

从 develop a6584c7f 起，带类型编辑把真实插件改为 50% 后，在 OSTFP 保存前由另一个 Node 进程将另一设备保存到 SQLite。真实 VST3 和 CLAP 中，竞争失败的编辑均返回 `stale`，并恢复 25% 音频和原生状态字节。保留先提交的版本 4 ZIP，失败编辑没有通知或有效的 Undo。下一步在参考宿主重读获胜保存，拒绝旧提案，并验证可从新版本编辑。正式发布暂缓。 [保存竞争复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付きパラメーターの適用とundoを保存同期する"></a>
## 保存并同步带类型的参数应用与 Undo

从 develop c4b31e7b 起，参考路径先将实际插件已提交值保存为 OSTFP 设备状态，再通知 Project Sync。Windows VST3、CLAP 中将目标从 25% 改到 50% 后保存版本 2，另一客户端读回 50%。另一设备保持 25%，Undo 恢复原 ZIP 和 25% 并通知版本 3。预览、单位错误、旧请求及已提交重试均无新通知。下一步制造真实 SQLite 保存竞争，确认失败编辑恢复音频且不产生通知或 Undo。正式发布暂缓。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="接続解除と同時にパラメーター操作の権限を閉じる"></a>
## 客户端断开时撤销参数操作权限

从 develop b36ded60 起，参考宿主的参数操作绑定 Project Sync 订阅。Windows 真实 VST3 和 CLAP 验证，断开一个客户端只会解除该客户端对目录、结果、编辑与同步订阅的访问。改为仅乐谱的订阅或关闭项目也会撤销旧操作路径。重连使用新范围。既有保存重开、SQLite 与真实 VST3 八步同步通过。正式发布暂缓。下一步将带类型的 Apply 和 Undo 接到已保存设备状态检查点，确认另一连接仅收到已提交值。 [参考宿主复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="クライアントごとに適用結果を分ける"></a>
## 按客户端隔离应用结果

从 develop e3d4b91a 起，参考宿主按客户端发放范围，仅接受宿主和客户端都允许的操作。Windows 真实 VST3 和 CLAP 上，两个客户端独立使用相同请求 ID，不能读取对方结果。验证只读、已撤销、重新发放的范围；Undo 恢复原状态字节。既有同时重试、保存、SQLite 和真实 VST3 同步也通过。正式发布暂缓。下一步在断开宿主时撤销该客户端查询参数与结果的权限。 [复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用中の同時再送を一つの変更にまとめる"></a>
## 在应用期间将同时重试合并为一次变更

从 develop 0c03ba9c 起，参考宿主串行处理查询、应用和 Undo。Windows 真实 VST3 与 CLAP 测试在首次写入后、记录应用结果前暂停，同步发送同 ID 重试与不同提案。两者等首个提交完成；同请求取得原结果，不同提案因冲突被拒绝。仅写入原生插件一次，一次 Undo 恢复音频和状态字节。SQLite 和真实 VST3 八步同步也通过。正式发布暂缓。下一步将请求 ID 绑定到宿主发出的调用方范围，核对其他客户端不能取得结果。 [复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用応答を失ったときに同じ結果を回収する"></a>
## 应用响应丢失后取得同一结果

从 develop b582505c 起，带类型即时编辑的参考宿主支持请求 ID。Windows 真实 VST3、CLAP 上重发同一 ID 和提案字节，即使 Undo 之后也只返回最初应用结果。更改提案会冲突，撤销权限则拒绝，插件写入次数不增加。保存、重开、SQLite 和真实 VST3 八步同步通过。当前参考实现覆盖顺序调用和会话内存保留。正式发布暂缓。下一步在 `plugin_parameter_host.py` 串行化并发调用，确认同时重试只应用一次。 [复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="ネイティブ値の精度エラーでも直前のundoを保つ"></a>
## 原生数值精度出错后保留上一次 Undo

从 develop dd1aea41 起，尝试在真实 CLAP 中通过带类型操作把 25% 改到 25.5%。数值在公开范围内，预览通过；但无法从 Float32 精确读回，因此提交返回 `invalid-value`。音频保持 25%，版本和状态字节保持上一次提交的值，既有 Undo 恢复至 37.5%。真实 VST3、CLAP 的保存、重开、SQLite 和 Project Sync 回归通过。正式发布暂缓。下一步在共用入口验证丢失响应时重发同一请求并保留 Undo。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="同じ型付き提案でvst3とclapのゲインを編集する"></a>
## 使用同一带类型提案编辑 VST3 和 CLAP 增益

从 develop 6e8e4000 起，Python 参考宿主直接接收带类型提案，核对两种格式共用的授权目录后提交与 Undo。Windows 核对两套 SDK 请求字节一致、实际插件音频按 37.5%→25%→37.5% 变化，并验证拒绝未公开 ID、单位不符、权限不符和过期提案。状态重开、SQLite 与真实 VST3 八步同步也通过。当前范围为即时数值修改。AU、AAX 和独立 DAW 尚未验证，正式发布暂缓。下一步在 `check_native_parameter.py` 从宿主入口重现 CLAP 表示精度导致的拒绝，并核对版本及既有 Undo。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグイン形式を横断するostf-tools操作を設計する"></a>
## 设计跨插件格式的 OSTF Tools 操作

以 develop 18614e30 为基准，核查既有 Parameter Catalog、真实 VST3 和 CLAP 测试及供应方公开资料。提案从共用入口开始，由宿主管理公开参数查询、应用、原生读回和 Undo。真实 AU 核对及将 AAX 集成到独立宿主的条件尚未确认。本阶段更新资料。下一步用 `examples/sdk/tools-editing/typed_parameter_gate.py` 与实时参考示例验证即时数值写入的共用边界。 [调研与设计报告](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="保存競合と提案の再取得を実vst3-toolへ同期する"></a>
## 将保存竞争和重新获取提案同步到真实 VST3 Tool

从 develop 3221eae9 起，竞争保存、重新取提案和 Undo 的七步从两套 SDK 历史记录送到 Windows 的两个真实 VST3 Tool。视图字节与读取次数一致，已提交版本 2–5 会重新读取，竞争失败和 Undo 后的旧重试均读取零次。既有收窄访问权限的七步以及参数状态八步真实同步均通过。正式发布暂缓。下一步在空闲 Source Tick 插入数值阶跃点，核对时序与 Undo 恢复原 ZIP。 [真实 Tool 同步步骤](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="競合保存とundoの後に実vst3-toolから提案を取得し直す"></a>
## 竞争保存和 Undo 后重新向真实 VST3 Tool 获取提案

从 develop 93d69869 起，CLAP 保存先提交为版本 2 时，过期 VST3 提案被拒绝。向真实 Tool 重新取得提案并保存为版本 3。Undo 的版本 4 与版本 2 的 ZIP 相同，保留先提交的 CLAP 轨道和 12.5% 输出。即使哈希一致，版本 2 的旧提案也被拒绝；重新取得的提案可以保存至版本 5。核对了两套 SDK 的七步竞争及刷新同步、原生状态素材一致，以及既有真实 VST3 ABI 同步。正式发布暂缓。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 将七步交给真实 Tool。 [按版本对比](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="実vst3-toolから保存ポイントの編集提案を受け取る"></a>
## 从真实 VST3 Tool 接收保存点编辑提案

从 develop 5afc7680 起，Windows 真实 VST3 测试模块声明支持保存点编辑，经共用提案 ABI 接收六项选择信息并返回拟议值。返回字节与两套 SDK 提案相同。Tool 拒绝其他 CLAP 轨道，宿主拒绝版本被替换的响应。真实 Tool 提案通过权限、竞争、保存、音频、Undo 与 Project Sync 检查。既有双宿主对照的 30 组、60 个结果也通过。正式发布暂缓。下一步在外部保存或 Undo 后拒绝过期提案，只保存以当前版本取得的提案。 [真实 Tool 提案复现步骤](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="保存済みポイントの同期を実vst3-toolに届ける"></a>
## 将保存点同步送达真实 VST3 Tool

从 develop 39fd196f 起，Windows VST3 Project Sync ABI 重放两套 SDK 的七步保存点历史。每段历史用两个真实 Tool 实例核对保存与 Undo 的视图字节、拒绝旧响应和已解除订阅，以及重新读取的次数。既有八步原生同步及 SQLite、真实音频回归通过。竞争测试在 SDK 参考宿主内验证。正式发布暂缓。下一步从 `sdk/cpp/tests/tools_vst3_profile_fixture.hpp` 把编辑提案本身接入 VST3 Tool 请求 ABI。 [真实 Tool 复现步骤](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存とundoを購読中のtoolへ同期する"></a>
## 将保存与 Undo 同步给订阅中的 Tool

从 develop c33613a3 起，已保存自动化点的提交检查点传给两套 SDK 的 Project Sync。七个重放步骤和三个竞争步骤的可见内容与通知一致。保存版本 2 时 VST3 为 0.125，Undo 版本 3 后回到 0.25。将权限收窄为曲名时拒绝先前订阅的响应和通知。预览、被拒、过期以及竞争失败的提案没有额外通知；仅已赢得竞争的 CLAP 提交发出通知。既有八步 VST3 ABI 同步测试也通过。保存点同步在 SDK 参考宿主内验证。正式发布暂缓。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 将七步测试交给真实 VST3 Tool。 [通知与视图范围复现](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="toolの保存編集提案を権限改訂保存競合で照合する"></a>
## 核对 Tool 保存提案的权限、版本及保存竞争

从 develop 86e35638 起，Tool 提案可编辑已保存自动化点。TypeScript 和 Python 生成相同的提案字节，仅有播放权限时不达成编辑协商。Python 参考宿主核对目标、范围、版本、ZIP 哈希和当前值，并在提交前重查权限。SQLite 竞争方先保存时，不覆盖目标 ZIP，也不给被拒提案记录 Undo。仅获批编辑使真实音频变为 12.5%，另一进程 Undo 恢复原 ZIP 和 25% 输出。正式发布暂缓。下一步用 `examples/sdk/tools-editing/native_parameter_sync.py` 将保存和 Undo 传达给已授权 Tool，并验证拒绝时不发布更新。 [提案契约及复现步骤](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="保存済みのデバイスオートメーションを編集してundoする"></a>
## 编辑已保存的设备自动化并撤销

从 develop df07b393 起，TypeScript 与 Python 提供按 Source Tick 更新一个已有数值阶跃点的保存候选 API。两套 SDK 的候选 ZIP 一致，仅修改目标 Production 值及 Manifest 哈希，Score、WAV、原生状态保留原字节。VST3 从 25% 到 12.5%，CLAP 保持 25%。重读 SQLite 版本 2 后，另一进程的 Undo 在版本 3 恢复原 ZIP 与 25% 输出。过期 ZIP、不存在的点、无效值及线性轨道均被拒绝。正式发布暂缓。下一步用 `examples/sdk/tools-editing/typed_parameter_gate.py` 连接保存示例，按当前权限和版本核对 Tool 的编辑提案。 [API 与复现步骤](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="シーク先の保持ゲインを復元してから再生する"></a>
## 恢复跳转位置的增益后再播放

从 develop 3f4d14d4 起，VST3 与 CLAP 测试模块验证跳转到采样 2。把保存轨道的 50% 准备为专用原生状态并在播放前恢复后，单声道或左声道输出 0.5、0.25、0、0。未准备的实例、原有 100% 状态和其他格式的状态均不会开始渲染。连续块复验和十项 CLAP CTest 通过。需要音频历史的处理留待后续。正式发布暂缓。下一步经既有保存与 Undo 路径按 Source Tick 编辑一条阶跃轨道，保留原始 Score 和原生状态字节。 [跳转复现步骤](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="同じ実プラグインで隣接ブロックの値を引き継ぐ"></a>
## 在同一真实插件中跨相邻块继承数值

从 develop cf97c90a 起，同一个 VST3、CLAP 实例连续播放绝对采样 0、4、8 开始的块。首块输出为 1、0.5、0.5、0.25，第二块继承 25% 后在偏移 0 静音。无事件的第三块维持静音。首块结束后，两种格式都拒绝错误的 100% 第二块起始值。两套 SDK 的六份计划、既有 VST3 增益与 Tool 发现及十项 CLAP CTest 通过。正式发布暂缓。下一步对比跳转时显式恢复继承值和拒绝未经准备的播放两条路径。 [相邻块音频表](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存レーンを途中から始まるブロックに割り当てる"></a>
## 将已保存轨道映射到从中途开始的块

从 develop f3db23d1 起，两套 SDK 核对从采样 0、1、2、4、5 开始的四帧计划。继承开始之前的数值，左边界的变化以偏移 0 保留。右边界的变化交给下一块，没有变化的区间只保留起始值。舍入冲突拒绝和首块实测音频也重新验证。中途的块验证到计划级。正式发布暂缓。下一步用现有 CLAP 和 VST3 探针，在同一真实实例连续播放从采样 0 和 4 开始的相邻块。 [五个块的对照表](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存したデバイスレーンを実プラグインで再生する"></a>
## 在真实插件上播放已保存的设备轨道

从 develop 643dedb8 起，将 VST3 和 CLAP 设备轨道保存到 OSTFP，并用两套 SDK 重读。48 kHz 时跨越速度变化的 Source Tick 0、1、4、6 精确对应采样 0、1、3、4。两个适配器将归一化值转换为共用增益，输出相同。第 4 帧留到下一块，因舍入落到同一帧的冲突在应用前被拒绝。核对原始原生状态字节，共用提案回归也通过。正式发布暂缓。下一步在 `examples/sdk/tools-editing/check_saved_automation.py` 和 `read-saved-automation.mjs` 加入轨道中段的块起始值与边界验证。 [保存轨道复现步骤](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="vst3とclapのオートメーション出力を照合する"></a>
## 对比 VST3 和 CLAP 自动化输出

从 develop 692890e8 起，VST3 增加多点验证模式。Windows 将同一提案交给 VST3 参数队列和 CLAP 事件列表，核对单声道与左声道的四个采样（1、0.5、0.5、0.25），并确认下一块继承 25%。VST3 在应用前拒绝后段有无效偏移的队列，保留输出和增益。既有 VST3 即时增益、选项式、Tool 发现与十项 CLAP CTest 也通过。正式发布暂缓。下一步用 Production 设备自动化求值与 `readCoreSourceFramePositions` 把已保存的 Source Tick 轨道转换为块提案。 [两种格式的复现步骤](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="clapで指定フレームにオートメーションを適用する"></a>
## 在指定帧应用 CLAP 自动化

从 develop 81aa6b63 起，获批提案交给真实 CLAP Gain 模块。Windows 四帧左右增益均为 100%、50%、50%、25%，最终读回 25%。两套 SDK 判断一致。预览、撤权和重发同一块 ID 均未额外渲染，原生当前值与提案期望不符也被拒绝。十项 CLAP CTest 通过。正式发布暂缓。下一步在 `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` 添加多点验证模式，核对同一提案的单声道输出。 [音频采样与复现步骤](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="オートメーション提案をブロック単位で検証する"></a>
## 按块验证自动化提案

从 develop 3a250357 起，自动化提案包括宿主签发的块 ID 和采样帧位置。两套 SDK 对 24 项判断一致，既有 20 项即时编辑也通过。核对读取和自动化权限，拒绝只有常规写权限的操作、过期块和重复、越界或逆序帧位置。本次验证覆盖应用前的判断。正式发布暂缓。下一步将已验证的提案送到 `sdk/portable-dsp/examples/clap/host_test.cpp` 核对立体声输出。 [自动化提案复现](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3とclapで3択の提案を照合する"></a>
## 在 VST3 和 CLAP 核对三选一提案

从 develop ef478285 起，VST3 三选一模块使用独立类 ID。VST3 归一化数值 0、0.5、1 和 CLAP 整数 0、1、2 映射到相同提案 ID。Windows 验证 VST3 单声道和 CLAP 立体声的静音、等倍与两倍。两套 SDK 的判断、Undo 恢复原采样和状态字节、另一实例重现两倍均一致。既有 VST3 布尔、数值增益和 Tool 检测通过。正式发布暂缓。下一步从 `sdk/portable-dsp/examples/clap/host_test.cpp` 着手验证采样帧级自动化提案和显式权限。 [两种格式的复现](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="clapの3択をidで適用する"></a>
## 按 ID 应用 CLAP 三选一

从 develop 1325873b 起，CLAP 增加独立 ID 的三选一验证模块。显示顺序和原生数值顺序不同，两套 SDK 核对稳定的选项 ID。Windows 验证等倍、两倍和静音的立体声输出，Undo 恢复采样和状态字节，新实例重现保存的两倍增益。拒绝显示标签、数值、未知 ID、失效权限及旧版本。十项 CLAP CTest 与 CLAP、VST3 布尔复验通过。正式发布暂缓。下一步在 `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` 加入三选一验证模式。 [选项复现步骤](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="vst3とclapで同じ真偽値の提案を照合する"></a>
## 在 VST3 和 CLAP 核对同一布尔提案

从 develop 4c40265f 起，VST3 开关测试模式有独立类 ID。Windows 将与 CLAP 相同的布尔提案发送到 VST3，拒绝类型错误、权限失效和旧版本。VST3 四个单声道采样和 CLAP 每声道四个采样均验证静音、Undo 恢复状态与输出、另一实例重现静音。既有 VST3 增益和 Tool 检测也通过。正式发布暂缓。下一步从 `sdk/portable-dsp/examples/clap/gain_plugin.cpp` 开始，将选项 ID 映射到三个原生值。 [VST3 和 CLAP 复现](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="clapの真偽値で無音化undo再読込を照合する"></a>
## 核对 CLAP 布尔静音、Undo 与重开

从 develop b627ebb0 起，Portable DSP CLAP 示例新增独立验证开关。原生 0/1 映射为 JSON 布尔值，两套 SDK 对同一提案判断一致。Windows 核对立体声每声道四个采样，确认获批后静音、Undo 恢复原采样和状态字节、另一实例重现静音。拒绝数值 0、失效权限和旧版本。九项 CLAP CTest 以及既有数值编辑、保存与同步测试通过。正式发布暂缓。下一步在 `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` 增加独立 ID 的 VST3 验证开关，用两个真实格式核对同一提案。 [布尔值图解与复现](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="型付き提案を実プラグインのゲインに適用する"></a>
## 将带类型的提案应用于真实插件增益

从 develop af304fe3 起，Python 参考宿主的类型检查接入 Windows VST3 与 CLAP 增益。单位不符与权限撤销都被拒绝，不进行原生写入并保留原状态字节和音频。两个模块获批后应用及 Undo 均为 37.5%→25%→37.5%。OSTFP 重开、SQLite 冲突和 VST3 Project Sync 测试通过。正式发布暂缓。下一步从 `sdk/portable-dsp/examples/clap/gain_plugin.cpp` 和 `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` 着手，通过原生值与音频验证布尔值。 [真实插件复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="型付きの編集提案を適用前に照合する"></a>
## 在应用前核对带类型的编辑提案

从 develop bdec4d78 起，JavaScript 和 Python 示例预先检查带类型的提案。检查目标 ID、两处版本、当前读写权限、原值及新值的类型和范围。共用 20 个案例判断一致，两套实现的既有数值编辑测试均通过。本示例的验证范围为应用前检查。正式发布暂缓。下一步将 `examples/sdk/tools-editing/check_native_parameter.py` 的真实增益路径接入该检查，核对拒绝时状态和音频不变。 [验证复现步骤](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグインのパラメーターを共通の型で照会する"></a>
## 通过共用类型目录查询插件参数

从 develop 79f7abae 起，TypeScript 和 Python 可读取参数目录。两套 SDK 验证了数值、布尔和选项类型、范围、单位、当前值及读写、自动化、调制权限。共用 17 项拒绝测试通过。Windows 用两个 SDK 读取 VST3 与 CLAP 增益，核对从 37.5% 提交到 25%，再 Undo 至 37.5%。既有保存冲突与 VST3 Project Sync 测试通过。真实插件中的布尔及选项写入、自动化、调制、AU、AAX 和独立 DAW 未验证。正式发布暂缓。 [目录图解](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

下一步以 `sdk/fixtures/tool-parameter-catalog.json` 及 `examples/sdk/tools-editing/plugin-parameter-host.mjs` 为起点，在宿主核对提案的目标 ID、版本、当前写权限和数值类型。

<a id="プラグイン状態ビューをvst3の同期インターフェースで届ける"></a>
## 通过 VST3 同步接口传送插件状态视图

从 develop 27360ade 起，Windows 的两个真实 VST3 Tool 实例分别重放 JavaScript 和 Python 各自记录的八步视图。核对了取得的字节、拒绝旧版本响应与权限收窄前入队的通知，以及重复或保存冲突时不额外读取。常规 VST3 同步测试也通过。独立 DAW 尚未验证。正式发布暂缓。 [VST3 复现步骤](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

下一步把插件公开参数的类型、范围、单位、转换和可执行操作定义为不依赖宿主格式的目录，并在两套 SDK 中验证。

<a id="別のtoolへ許可範囲内でプラグイン状態を同期する"></a>
## 在权限范围内将插件状态同步到另一个 Tool

从 develop b040f67f 起，保存真实插件状态的 SQLite 八步测试已接入两套 SDK 的 Project Sync。选中 CLAP 的 Tool 保留选择，在后台重新读取 VST3 从 25% 到 62.5% 的变化与 Undo；另一个 Tool 只获得 VST3。通知只传订阅 ID 和版本。测试涵盖权限收窄为曲名后读取旧订阅及延迟响应、重复通知、竞争导致的保存拒绝。验证范围是进程内参考实现。正式发布暂缓。 [同步图示](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

下一步通过既有 VST3 Project Sync 传送将视图送到原生 Tool 实例，确认收窄权限后旧视图不会恢复。

<a id="状態の保存とundoをsqliteで競合させる"></a>
## 用 SQLite 验证状态保存与 Undo 的并发冲突

从 develop 3f4972ba 起，原生状态替换接入 SQLite 条件保存。单独检查点保留原 ZIP 与编辑后标识，另一进程查询提交回执后执行 Undo。Windows 的回滚日志和 WAL 模式中，版本 3 的 Undo 与原 OSTFP 完全一致。另一进程的 CLAP 保存先完成时，拒绝旧 VST3 保存且不为未提交编辑发出 Undo。保存推进至版本 6 后的过期 Undo 也被拒绝。两模式重读 ZIP 一致，实际模块核对版本 3 为 25% 和 25%，版本 6 为 62.5% 和 25%。独立 DAW 集成未验证。正式发布暂缓。 [保存与 Undo 图示](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

下一步将已提交插件状态反映到 Project Sync 授权视图，并检查过期版本和权限失效。

<a id="既存ostfpのvst3状態だけを差し替える"></a>
## 仅替换现有 OSTFP 的 VST3 状态

从 develop 1f30a9b2 起，TypeScript 和 Python 提供有条件替换 OSTFP 2.0.0 原生状态的 API。Windows 上两套 SDK 的更新 ZIP 完全一致，新实例恢复到 VST3 62.5%、CLAP 25%。Core、无关 WAV 与 CLAP 状态逐字节保留。过期 ZIP 标识及不同插件 ID 被拒绝。状态相同时返回原 ZIP，长度变化更新到两处声明。正式发布暂缓。 [API 契约](../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state) · [真实模块复现步骤](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

下一步在已持久化项目中让状态替换与其他编辑竞争，核对提交、Undo 和重开结果。

<a id="ostfpからプラグイン状態と音声を復元する"></a>
## 从 OSTFP 恢复插件状态与音频

从 develop ed10fb12 起，真实 VST3 和 CLAP 状态可存于同一 OSTFP，并由各 Production 设备经 Manifest 解析。JavaScript 与 Python 读取的插件 ID、字节数、SHA-256 一致。新实例均恢复到 25%，音频与再取得的字节也一致。绑定交换、缺失及 ZIP 内字节篡改在恢复之前被拒绝。按现行 6.0 模式检查 Manifest、Production、Core 无错误，八项 Windows CLAP 宿主及验证器检查通过。独立 DAW 间恢复未验证。正式发布暂缓。 [保存与重开图示](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

下一步在现有 OSTFP 中有条件替换一个设备的原生状态，并核对其他槽位及素材保持不变。

<a id="保存したプラグイン状態を新規インスタンスで復元する"></a>
## 在新实例中恢复保存的插件状态

从 develop 348a4b47 起，将提交后的原生状态按格式分别保存到临时文件，再读入 Windows 的新 VST3 和 CLAP 实例。两者恢复到 25% 及预期音频，重新取得的状态与原件相同。截断、头部篡改、尾部多余数据和另一格式均被拒绝，保留已恢复的数值、音频与状态。VST3 独有的 25.5% 案例和八项既有 CLAP 测试也通过。OSTFP 保存和独立 DAW 行为未验证。正式发布暂缓。 [状态恢复图示](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

下一步将原生状态绑定到 OSTFP 的 pluginState 素材，并从重新读取所得原始字节恢复新实例。

<a id="同じ操作でvst3とclapの音声を照合する"></a>
## 用同一操作比较 VST3 与 CLAP 音频

从 develop 996930ec 起，独立 Portable DSP 的 CLAP 增益接入共用参考宿主。Windows 将 VST3 ID 17 和 CLAP ID 0 映射到共用 Gain，使用同一请求和结果核对了 37.5%、25%、37.5%。过期 Undo 不改另一操作写入的 50%。CLAP 的 Float32 无法准确读回 25.5%，因此提前拒绝。首次 LLVM-MinGW 构建找不到运行库；改为静态链接后通过八项 CLAP 宿主及验证器测试，以及两种格式的桥接测试。独立 DAW 和 OSTFP 状态保存未验证。正式发布暂缓。 [对比复现步骤](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

下一步取得已编辑的原生状态，在同一模块的新实例中恢复数值和音频。

<a id="共通の編集要求とundoを実vst3に接続する"></a>
## 将共用编辑请求与 Undo 接入真实 VST3

从 develop 4e2c1aa2 起，Python 参考宿主验证两套 SDK 字节一致的请求并应用到持续运行的 Windows VST3。应用和 Undo 依次读回 35%、25.5%、35%，并核对各阶段四个单声道采样。撤权和另一实例的请求被拒绝。经另一途径改到 50% 后，过期 Undo 与基于陈旧原生值的写入被拒绝，保持 50%。保存重开、时间线自动化和独立 DAW 验证尚待完成。正式发布暂缓。 [图示与复现步骤](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

下一步将同一请求用于独立 Portable DSP 的 CLAP 增益，并与 VST3 比较参数和音频读回。

<a id="vst3の設定変更が音声に届くことを確認する"></a>
## 确认 VST3 参数变化传到音频

从 develop 88eff80f 起，VST3 测试模块的常规效果器公开 Gain。Windows 验证只改控制器值时处理不变，在块开头排入值后，四个采样按 35%→25.5%→35% 变化。偏移 1 被拒绝，保留输出和处理值。既有 Tool 发现和力度提案也通过。两套 SDK 的提案接入、保存重开和独立 DAW 验证尚待完成。正式发布暂缓。 [Windows 复现步骤](../sdk/cpp/README.md#windows-native-module-smoke-test)

下一步向原生宿主发送共用参数请求，并在同一实例核对已授权变更和 Undo。

<a id="2つの参照ホストでプラグインの操作結果を照合する"></a>
## 在两个参考宿主比较插件操作结果

从 develop 62b298f5 起，新增 Python 参考宿主。JavaScript 和 Python 重放同样的 19 个步骤，查询、提交、拒绝、Undo 的结果及请求字节的 SHA-256 一致。提交后的混合量为 25.5%，Undo 后为 35%。Windows 上 JavaScript 通过 18 项，Python 通过既有 12 项及共用的 19 步测试。验证使用模拟后端。正式发布暂缓。 [共用测试](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

下一步给 VST3 测试模块增加公开参数，并以实际处理块核对宿主操作。

<a id="模擬プラグインの公開パラメーターを操作する"></a>
## 操作模拟插件公开的参数

从 develop 78a30599 起，Node.js 参考宿主使用既有 OSTF Tools 提案，将混响混合量从 35% 改为 25%，再用 Undo 恢复 35%。Windows 通过三项参考测试及 14 项既有协商和编辑测试。原生接入、保存和重开尚未验证。正式发布暂缓。 [复现步骤](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

下一步将相同操作接入 Python 参考宿主，核对同一请求和结果。
