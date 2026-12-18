<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-004.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-004.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-004.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-004.md)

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

[全部记录](PROGRESS.md) · 301–400

<a id="2026-11-28--試作ostfpの素材の完全性と参照先を照合"></a>
## 2026-11-28 — 试用OSTFP的资产的完整性和参考点

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 查看资产的条例。同一 ZIP 交付给两SDK,确认接受正确的声明,并拒绝将大字母和小字母的差异,声明长的差异,SHA-256在相同长度不同的实际工作,与未声明的资源的束缚。四是拒绝。 `SDK.INVALID_MANIFEST`是的。在 Node 24.19.0、Python 3.13.9 和 Ajv 8.17.1 中进行了试用程序测试。SDK本库的变化和分配物重建没有。

下面是有效的核心资源束缚的解决方案,以及文档方面的媒体型和黑客长度的不一致性。

<a id="2026-11-28--zip階層の通常ファイルとディレクトリを照合"></a>
## 2026-11-28 — 连接 ZIP 层的常规文件和目录

清晰、隐藏的父母指南和,大小字母折叠时与父母相匹配的常规文件的案例安排。在 Node 24.19.0 和 Python 3.13.9 的 SDK 中,前两次阅读和后两次阅读。 `SDK.INVALID_PACKAGE_HEADER` 我确认了。试验规格的例子。SDK本库的变化和分配物重建没有。

接下来,从试验Manifest的ZIP输入测试转到资产绑定测试,并通过共同输入诊断声明通道和资产的实际工作不一致。

<a id="2026-11-28--unicodeのzip名と衝突を両sdkで検証"></a>
## 2026-11-28 — 用SDK验证 Unicode 的 ZIP 名称和冲突

固定Manifest 1.4 `#/$defs/path` 和SDK的Unicode 15处理,添加了NFC的真实名称,分解形状的真实名称,并在Unicode案例文件夹中碰撞的两个共同ZIP的测试。Node 24.19.0 和 Python 3.13.9 的 SDK 都接受了 NFC 名称,分解和冲突。 `SDK.INVALID_PACKAGE_HEADER` 我拒绝了。现有 AJV 8.17.1 测试也成功了。SDK本体没有变化。

下面是层名文件与目录的冲突,以及明确目录和隐藏目录的处理。

<a id="2026-11-28--manifestの実メンバー参照を照合"></a>
## 2026-11-28 — 参见 Manifest 的真实成员

固定 5.4.0 的 Manifest `#/$defs/path` 并参见了两SDK的名称处理,并在试用规格中描述了与真实名称完全一致。真名 `score.json` 只对声明。 `Score.json` 加入了共同的ZIP。Ajv 8.17.1 接受宣言的格式,并在 Node 24.19.0 和 Python 3.13.9 的 SDK 两者 `SDK.INVALID_MANIFEST` 我拒绝了。SDK本体没有改变。

接下来,您可以使用相同的ZIP验证Unicode 15的正规化和案例文件夹冲突。

<a id="2026-11-28--任意補足文書の保持と移行診断"></a>
## 2026-11-28 — 随意补充文件的保留和过渡诊断

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 并参见Manifest 1.4,并记录了试验Manifest的补充文件的接受条件的规格和SDK应对表。在两SDK中,如果已知的补充声明有不正当的JSON本文,转移计划也保持了原来的ZIP,并修正以便将诊断返回对象通道。

Ajv 8.17.1、Node 24.19.0 和 Python 3.13.9 相同的 4 个输入。已知的随意补充文件在转移和5.4投影中保持了全职工作,必备、未知、不正当的本文的补充文件被转移计划拒绝。TypeScript 5.9.3 正式构建、45 个 TypeScript 和 36 个 Python 成功。分配物的重建尚未进行。

接下来,关于Manifest的路径限制,试验计划的结构测试和两SDK的实际成员名称和冲突判断。

<a id="2026-11-28--manifest履歴参照を両sdkで照合"></a>
## 2026-11-28 — Manifest 历史参考与 SDK 相结合

添加了同样的OSTFP转移到TypeScript和Python的开发时测试。Ajv 8.17.1 不包含历史字段 `migration` 拒绝,接受了与空的历史序列相关的参考结构。此参考前 ID 不存在的 ZIP 和 Node 24.19.0 和 Python 3.13.9 的 SDK `SDK.INVALID_MANIFEST` 我拒绝了。目前已进行的JV测试。

下面是关于随意补充文件,比较已知家庭的接受、强制指定拒绝、未知家庭的转移时保留和诊断。

<a id="2026-11-28--coreとmanifestのスキーマ継承を照合"></a>
## 2026-11-28 — Core和Manifest的斯基马遗产

对于固定 5.4.0 核心和OSTFP Manifest 1.4 方案,D6-101 和 D6-103 的试用差异被记录在转换记录中。生產計劃的測試中添加了固定元的比特合和差區位置的雙方向合,並在測試規格中列出變化範圍及意義測試的對象。

在 Node 24.19.0 中,我们创建了 18 个图表,并在 Ajv 8.17.1 中确认了 2 个继承许可证和现有转移、编写和拒绝例。在另一个测试目录的Core `song` 改變,並確認被拒絕為沒有帳號的差別。可见,我看到了19个类别的合适性记录。SDK 来源没有变化,语言单独测试和分配材料的重建在该项目中未进行。

接下来,将Manifest的随机补充文件的处理和历史宣言的相互参考进行比较,并在计划和SDK中使用相同的输入。

<a id="2026-11-28--配布検査の再実行と正式リリース条件の整理"></a>
## 2026-11-28 — 重新进行分配检查和正式释放条件的安排

`tools/check_sdk_distribution.mjs` 添加了。确认已固定的TypeScript和setuptools,并在Git管理之外的新目录中构建npm档案和Python轮子,并在离线安装本地,并进行共享分布的CLI测试。成功之时 `verification.json` 在运行环境的版本,两分配物的SHA-256和记录长度。

在Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3上运行了脚本,并成功进行了正式的构建、双分配的重新安装、CLI的审查和Validator和Converter的测试。在开发计划中,记录了6.0的标准本文、识别标、转移和合适性、各SDK的响应范围、目标环境和使用前所剩下的工作。

随后,我们创建了固定 5.4.0 到 18 图表,并进行了 Ajv 8.17.1 Draft 2020-12 的所有现有测试。转移的例子03、04、05、试验的会议、证据、产出和拒绝的例子、重新发布的固定0.7事件的预期结果确认。接下来将 D6-101 和 D6-103 试用 Core 和 Manifest 的变更与固定 5.4.0 相匹配,并确定正式化所需的额外验证。

<a id="2026-11-28--インストール済みcliでのpcm監査検証"></a>
## 2026-11-28 — 已安装的CLI的PCM审计验证

`tools/check_installed_sdk_clis.mjs` 扩展并从安装的npm SDK固定 5.4.0 例09 衍生OSTFP 和合成 PCM 组成。对于由频道不一致创建的本地审计记录,将通过CLI分发正常重新审查和共诊表的6个案例进行检查。如果您已交付 Python 运行路径,请在安装的 wheel 的输入点检查相同的输入。

通过 TypeScript 5.9.3 进行类型测试,修复了 SDK 的资源 ID、文档范围和序列访问等类型错误。在 Python 3.13.9 运行中发现的审计测试的变量上写下,修复了转换测试未进口、旧标准投影不足的论点以及转换时的 JSON 空白差异。现有共同维克特的预期保持。

TypeScript 正式构建、针对构建产物的 45 项测试、针对 TypeScript 源码的 45 项测试，以及针对 Python 源码的 36 项测试全部通过。隔离安装了本地 npm 包和 Python wheel。两个 CLI 均通过包含一个正常审计和六个诊断用例的分发检查。已核对 19 类符合性记录的引用。构建依赖为 TypeScript 5.9.3 和 setuptools 77.0.3。下一步整理可复现的隔离环境配置，并核对剩余发布条件。

<a id="2026-11-28--pcm監査cliの共通診断表"></a>
## 2026-11-28 — PCM审查CLI的常见诊断表

添加了两SDK的混合PCM测试中阅读的诊断表。对于外部资产的缺陷、变更、输入文件的缺陷、资产 ID 的重复、16 MiB 以上的单元资产、64 MiB 以上的外部资产总额,请注意终止代码、阶段和诊断代码。最高限度测试在测试期间产生临时文件,并将数字和诊断预期值存储在记录中。

TypeScript 的源 CLI 确认了 6 个案例的预期结果,并确认了符合性记录 19 分类的参考点。Python 运行和正式的 TypeScript 构建未执行。接下来,安装的CLI可以运行两种语言的相同案例的验证路径。

<a id="2026-11-28--旧pcm監査レコードのcli範囲指定"></a>
## 2026-11-28 — 指定旧PCM审计记录的CLI范围

兩個SDK `--pcm-audit` 為 `--scope` 添加了。即使没有测试范围的版本1记录,也可以选择直接资产或包括依赖、过程、观测环境的组合。在保留范围的审计中,拒绝明确指定矛盾。指定的忽视时的行为和外部本地资产的上限保持。

在混合PCM的TypeScript对象测试中,确认了旧审查和明确范围指定的CLI合并、范围忽视和矛盾、重复托克的拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,将CLI的证据输入限制和失败时诊断总结为两种语言的共同执行验证表。

<a id="2026-11-28--pcm監査のcli照合"></a>
## 2026-11-28 — PCM审计的CLI

兩個SDK的Validator CLI `--pcm-audit` 添加了。审计和个人资料的JSON,Claim ID,证据指数,OSTFP,报告会员名称输入,外部资产只阅读明确的资源ID和本地文件组。单独应用16 MiB,总64 MiB的最高限度,并呼叫现有包装审计API。使用保存的测试范围。

TypeScript 对象测试中,CLI 和 SDK 的结果一致,资产缺失时的终端代码 1 和重复的外部 ID 的终端代码 2 被验证。Python 运行和正式的 TypeScript 构建未执行。接下来,在CLI中为没有测试范围的版本1的审计记录设置明确的范围指定。

<a id="2026-11-28--パッケージpcm監査の一括照合"></a>
## 2026-11-28 — 包装PCM审查一集

按照固定 5.4.0 的资源连接和完整的字符合规则,并添加了包装审查的单一测试API到两SDK。报告和任何OSTFP识别,Manifest的供应区分,选择的观测的资产 ID集,内部和外部资产的完整工作。使用相同的资产解决方案处理API重新计算,不收购URI或PCM比较。

在混合PCM的TypeScript对象测试中,确认了对单一合并、外部资产的缺陷和变更、总比特上限、供应区分正确但需要依赖资产在审计列表中缺乏的情况拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将制定CLI可用的测试范围和结果的形式。

<a id="2026-11-28--pcm監査レコードのostfp全体の識別子"></a>
## 2026-11-28 — PCM审计记录的OSTFP整体识别器

按照固定 5.4.0 的完整比特合规原则,并确保从包装中产生的 PCM 审计记录随意保存OSTFP 整体 SHA-256 和长度。可预定保存,可以明确忽略。审计供应区分检查,如果有识别符,将符合全职工作。没有标识符的现有版本1将报告和Manifest连接在传统范围内。

TypeScript 对象测试确认原始包的接收、仅改变 Manifest 的改编而拒绝重新包装、忽略识别标签的审查,同样的重新包装的束缚可以相匹配。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,制定供应区分和覆盖性可以通过一次操作检查的范围。

<a id="2026-11-28--監査記録の供給区分とmanifestの照合"></a>
## 2026-11-28 — 审计记录的供应区别与Manifest相匹配

使用固定 5.4.0 Reproducibility 资源连接,并添加了 API 将 PCM 审计记录的外部供应 ID 与包装相匹配。报告的完整工作和观测的描述,将资产的识别符合并并并确认对审计列表中的每个资产的Manifest无关紧要和外部供应ID的整合。此测试不包括外部工作重收或整个ZIP的身份证。

TypeScript 对象测试确认了正确的供应区分和外部 ID 添加、缺乏或不同报告拒绝。可见,我看到了19个类别的合适性记录。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将制定如何在审计记录中随机保留整个原始包装。

<a id="2026-11-28--processと観測環境を含む監査範囲の共通検証"></a>
## 2026-11-28 — 审计范围的共同验证,包括过程和观测环境

按照固定 5.4.0 Reproducibility 段落 3 至 5 、8 ,两 SDK 的混合 PCM 测试中,添加了三个资产,即过程的参数,其流动依赖和不同的观测环境的组成。将审计记录重新阅读为 JSON,并在没有额外的范围的情况下将所有资产重新编写。如果三种资产中的任何一个都缺席,则拒绝。

TypeScript 的 45 個來源測試成功,並確定了符合性帳 19 分類的参考點。Python 运行和正式的 TypeScript 构建未执行。接下来,审计记录的外部供应ID可以与原始OSTFP的Manifest连接相匹配的范围。

<a id="2026-11-28--pcm監査レコードに検査範囲を保存"></a>
## 2026-11-28 — 在 PCM 审计记录中保存检查范围

固定 5.4.0 Reproducibility 的观测与区分管理的本地审计格式版本 1 到任何 `evidenceScope` 添加了。兩個SDK的出力以三個真實值記錄,包括依賴、過程和觀察環境的資產。覆盖性检查使用记录的条件,如果呼叫方的明确指示矛盾,则拒绝。在传统版本1记录中,呼叫方可以指定范围。

TypeScript 对象测试中,确认了保存范围恢复、旧版本 1 记录接受、矛盾和虚假拒绝。可见,我看到了19个类别的合适性记录。Python 运行和正式的 TypeScript 构建未执行。接下来,安排了实际添加进程和观测环境资产的存储和重新审查的共同案例。

<a id="2026-11-28--選択した観測に対する監査素材の網羅性"></a>
## 2026-11-28 — 对所选择的观测进行审计资产的覆盖性

固定 5.4.0 Reproducibility 3、5、8 节中的资产参考的现有处理重新利用,并将审计记录的选择范围检查添加到两SDK。Implementation Profile 解决了 PCM 观测所需的资产,并将审计记录列表和 ID 集合结合起来。依赖、流程、环境是否由呼叫方选择。还可以使用现有列表中的资产重新连接的API。

在混合PCM的TypeScript对象测试中,确认了接受正确的列表、缺乏选择资产、完全比特相匹配范围之外的资产拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,制定后面兼容的方法,以保持对审计记录的审计范围声明。

<a id="2026-11-28--ローカル監査レコードの証拠再照合"></a>
## 2026-11-28 — 重新审查当地审计记录的证据

按照固定 5.4.0 Reproducibility 段落 3 和 8 ,在 SDK 中的版本 1 的 PCM 审计记录中列出的报告和资产的完整字符重新结合的 API 添加。报告的观测ID、Claim ID、报告状态和基础,并将每个记录的资产与审计记录和报告的资源声明相匹配。比较的重新执行或在审计记录中列出的资产的覆盖性不包括在审计范围内。

共用混合PCM测试添加了JSON保存后重新调整、报告状态的变化和外部资产缺陷的拒绝。Python 运行和正式的 TypeScript 构建未执行。接下来,审计记录的资产列表是否符合选项范围的检查。

<a id="2026-11-28--pcm比較不能のローカル監査記録"></a>
## 2026-11-28 — PCM 不可比拟的本地审计记录

固定 5.4.0 Reproducibility 3、8 节中的证据同一性和观测的区别 `PcmComparisonUnavailableError` 添加了可转换为JSON的本地审计记录的API。版本 1 包含报告和合并资产的 SHA-256 长度,Claim 和 Observation ID,原始报告状态和基础,不一致值,外部供应 ID。原始字符串和计算值不包含。

混合PCM的对象测试中添加了审计记录的JSON行程、资产的同一性和原始报告状态的保留。Python 运行和正式的 TypeScript 构建未执行。接下来,将审计记录与原始报告和资产重新结合的范围定义。

<a id="2026-11-28--比較条件が不一致の場合の照合済みpcm証拠"></a>
## 2026-11-28 — 比较条件不一致的情况下,符合PCM证据

固定 5.4.0 Reproducibility 3、6.3 和 6.4 节,两SDK 均可与 PCM 比较条件相匹配 `PcmComparisonUnavailableError` 扩展到。完成完整工作、解码声明、选项窗的合并时,保留证据和不一致点和两值。如果您将包内外的资产结合起来,则还会保留外部提供的资产 ID。现有SDK诊断代码继承,并不会产生比较值。

TypeScript 对象测试发现了频道框架数量不一致、外部输入的原比特和报告状态保持以及外界诊断的区别。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将考虑一个可持久的审计形式,而无需发出比较不合理的原因和验证结果。

<a id="2026-11-28--混合pcmのレートチャンネル診断"></a>
## 2026-11-28 — 混合PCM的速度频道诊断

固定 5.4.0 Reproducibility 符合 6.3 和 6.4 节的比较条件,在两个 SDK 中单独诊断 PCM 的样品率、频道数量和选择框数量的不一致性。共用维克特,添加了48kHz的斯特里奥包装资产与44.1kHz的斯特里奥或48kHz的单元外部WAVE的比较条件。外部资产的黑客和解码声明与各WAVE相匹配,以检查比较条件的不一致性。

TypeScript 对象测试,两个案例 `SDK.UNSUPPORTED_FORMAT` 并确认了包括实验条件的诊断。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将考虑在比较不可能的情况下保持验证资产的事实的结果形式。

<a id="2026-11-28--混合pcmの無効な比較窓と診断位置"></a>
## 2026-11-28 — 混合PCM的无效比较窗口和诊断位置

按固定版 5.4.0 Reproducibility 第 6.3、6.4 节，共用 PCM 向量新增两种情况：包内素材与外部素材的显式窗口长度不同，以及外部引用窗口越过文件末尾。两个 SDK 的越界诊断均附有报告中对应 Claim 和比较窗口的 JSON Pointer。

TypeScript 测试,长度不一致 `SDK.UNSUPPORTED_FORMAT` 而在范围之外。 `SDK.UNRESOLVED_RESOURCE` 好吧 `/claims/0/reference/selector/window` 我确认了。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。下面是混合PCM的样品率频道不一致,并检查每个诊断范围。

<a id="2026-11-28--パッケージ内外のpcmと異なる開始位置のrms比較"></a>
## 2026-11-28 — 与包内外的PCM与不同起点的RMS比较

根据固定 5.4.0 Reproducibility 6.4 和 8 节,添加了对共用 PCM 维克特的框架 1 和外部参考框架 0 的比较条件。在两种SDK测试中,RMS的预期值为0.375、比较框数1和报告的测量值相匹配。比较窗口在一个框架上,可以连接完整WAVE的总值为104位。

TypeScript 对象测试成功,并确认了 103 位的拒绝。Python 运行和正式的 TypeScript 构建未执行。接下来,通过将包内外的资产结合的路径检查显示窗口的长度不一致和范围之外。

<a id="2026-11-28--パッケージ内外のpcm素材を併用する共通検証"></a>
## 2026-11-28 — 包含包内外的PCM资产的共同验证

根据固定 5.4.0 Reproducibility 3、6.3、8 节,已在现有共用 PCM 维克特中添加了将包内对象与外部供应的比较参考结合的条件。兩個SDK的測試從相同的StereoPCM列組成WAVE,並重新計算出來的OSTFP沒有外部資產的Manifest連結的最大絕對錯誤。2个框架,总限度为104位,外部资产的缺陷和相同尺寸的变化也被检查。

TypeScript 的 45 個來源測試成功。Python 运行和正式的 TypeScript 构建未执行。接下来,在相同的资产配置中检查与 RMS 不同开始位置的明示窗口,并记录SDK的执行验证范围。

<a id="2026-11-28--明示的に供給したパッケージ外証拠の照合"></a>
## 2026-11-28 — 清晰提供的包装外部证据。

固定 5.4.0 Reproducibility 第三、八节的资源同一性和 URI 处理,并将外部资产地图添加到两SDK 包装重新计算 API。只接受在选项范围内的无限ID,并将Manifest的无限资产与共同的班位上限合并到完整的班位。重新计算结果将返回用于外部供应的ID。URI 或 Manifest 未进行更改。

TypeScript 对象测试确认了外部依赖的补充、共享上限的边界、相同长度的修改、被绑定ID的上写和对外ID的拒绝。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,将包装和外部资产结合的PCM重新计算的共同验证数据编制。

<a id="2026-11-28--パッケージ内証拠による観測値の再計算"></a>
## 2026-11-28 — 根据包内证据的观测值重新计算

根据固定 5.4.0 Reproducibility 节 3、6、8 添加了从两个 SDK 连接到 Manifest 的资产重新计算观测值的 API。重复使用现有比较处理,不受束缚的资产是错误。在复制资产之前,应用了个别和总比特上限,PCM要求框架上限。依赖跟踪是默认有效的,并且不会从URI获得资产。

TypeScript 对象测试确认了包内比特比较和 PCM 最大错误的重新计算、无束力依赖、比特上限和 PCM 框架上限。Python 的运行和正式的 TypeScript 构建尚未执行。接下来,我们将考虑召集包外资产的合约,如果双方明确提供。

<a id="2026-11-28--選択した観測のパッケージ内素材可用性"></a>
## 2026-11-28 — 选择的观察包内资产可用性

固定 5.4.0 `docs/REPRODUCIBILITY.md` 按照第3、5、8节,在两SDK中选择了Implementation Profile 留下的观测,并添加了API,以确认有必要的资产的Manifest 连接。共享现有完整的字符和资产的选择处理。在初始设置中依赖,过程和观测环境的资产可选。URI 没有得到。

TypeScript 的 45 個來源測試成功。已确认,将返回两份被绑定资产和一份不绑定依赖资产,排除无关的声明,并仅选择直接资产。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,我们将从此结果中使用包内提供的资产进行重新计算的API。

<a id="2026-11-28--manifestで束縛されていない証拠素材"></a>
## 2026-11-28 — 未经 Manifest 束缚的证据资产

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第三、十节和 `docs/PACKAGE_AND_MIGRATION.md` 他们确认了资源的限制。兩個SDK的OSTFP Validator在包裝檢查成功時返回最多32個Manifest無關的Reproducibility資源。CLI 也输出相同的可用性信息,终端代码保持成功。URI 保持,没有获得或身份估计。

TypeScript 对象测试和 CLI 显示,33 件中有 32 件被添加,并返回了错过旗帜,并确认正常的诊断是空中结束代码0。相应性簿19分类的参考先证。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,要制定所需的资产和依赖于其有限可用性相匹配。

<a id="2026-11-28--大規模依存グラフとostfpの所見上限"></a>
## 2026-11-28 — 大规模依赖图和OSTFP的可见上限

固定 5.4.0 `docs/SPECIFICATION.md` 和 `docs/PACKAGE_AND_MIGRATION.md` 我确认了。在Manifest 1.4中,最多有1个具有相同作用的活跃文件,因此使用单一 Reproducibility 报告来验证上限。两SDK的OSTFP Validator将资源依赖测试转化为专门阶段,并解决了周期成员测试先完成的问题。通常的播放拒绝循环,如往常一样。

TypeScript 的 45 個來源測試成功。确认了12000个依赖链末端的自我循环,OSTFP内33个独立循环的32个和上限诊断,并拒绝正常下载。Python 运行和正式的 TypeScript 构建未执行。接下来,在报告中进行检查后,我们将确认Manifest的资源限制无法提供的证据的诊断范围。

<a id="2026-11-28--独立した循環の集約"></a>
## 2026-11-28 — 独立循环集合

固定 5.4.0 Reproducibility 第 5 节的非循环性测试扩展,以便在两个 SDK 中循环的每个强化连接组件中恢复其可见性。同一组件中的路径差异不重复报告,组件的ID最多为16个。未使用返回,收集件数的最高限度与参考诊断共享。

共通的维克特 `sdk/fixtures/reproducibility-cycles.json` 使用,在TypeScript的对象测试中,确认了两个资源和过程的两个组成部分,除了仅依赖循环的行,最高限度1和2个边界。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,检查一个大依赖图和多份报告的包装诊断上限。

<a id="2026-11-28--依存配列の位置と循環の診断"></a>
## 2026-11-28 — 依赖序列的位置和循环的诊断

按照固定 5.4.0 Reproducibility 第 5 节,让两 SDK 返回 JSON Pointer 附加到依赖序列的未解决、重复元素。同一序列的解决区域用于循环测试。循环诊断包括从实际循环路径中最多16个ID,仅参见循环的线条除外。

TypeScript 对象测试同时确认来自未解决元素、重复元素和相同依赖序列的循环。相应性簿19分类的参考先证。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,将独立报告多个循环的范围和验证的维克特安排。

<a id="2026-11-28--資源依存とprocess単位の診断"></a>
## 2026-11-28 — 资源依赖和过程单位的诊断

根据固定 5.4.0 Reproducibility 第 5 节,在 SDK 和资源依赖和过程依赖进行单元检查。该过程的相关参考检查从依赖边界独立,以确保一方缺陷而不消失另一行诊断。循环将通过参考先可解决的依赖列表进行检查。解决问题的过程行,除已解决的列表外。

TypeScript 对象测试显示,资源、软件、Process 和 Claim 的 4 个未解决的参照同时返回位置。相应性簿19分类的参考先证。Python 运行和正式的 TypeScript 构建未执行。接下来,将依赖列表中的附件和循环相关的ID添加到诊断中。

<a id="2026-11-28--reproducibilityの複数所見と上限"></a>
## 2026-11-28 — 多种可再生性观点和上限

固定 5.4.0 报告中的独立参考检查可以集成到两种 SDK。站阿隆API的顶限由呼叫方指定。OSTFP Validator 将返回最多 32 件,如果发现额外的可见,则将进行最高诊断。常见的第一個錯誤。修复了在以前的 Python 实施中存在的Claim Observation 位置变量错误。

在 TypeScript 对象测试和 CLI 中,我们在同一 Observation 中确认了未解决的 Claim 环境参考。上限1、2的边界和合适性簿19分类的参考先点也确认。Python 运行和正式的 TypeScript 构建未执行。接下来,将过程和资源的图表诊断归还为单一组。

<a id="2026-11-28--reproducibility参照エラーの位置とcli照合"></a>
## 2026-11-28 — Reproducibility 参考错误位置和 CLI 相匹配

根据固定 5.4.0 报告结构,在 SDK 中的 Claim、Observation、Process 和 Environmental Asset 的参考诊断中添加了 JSON Pointer 作为报告成员的起点。像循环一样,不属于单一领域的诊断指向整个成员。接下来,实际上启动CLI的TypeScript,并与固定例09衍生包的SDK相同。 `/observations/0/claimId` 我确认要回来。Python 运行和正式的 TypeScript 构建未执行。接下来,将多个独立的参考错误集成到上限。

<a id="2026-11-28--ostfp-validatorへのreproducibility参照検査の統合"></a>
## 2026-11-28 — OSTFP Validator 的 Reproducibility 参考测试集成

固定 5.4.0 `docs/REPRODUCIBILITY.md` 3、5、7至8节应对的报告的参考检查,将其整合到两SDK的OSTFP Validator。ZIP、Manifest、会员和资源结构的检查后 `reproducibility-graph` 执行的。返回失败报告的会员名称,路由指标,诊断代码和详细信息,保持档案和下载项目。

TypeScript 的固定例子09 和仅在 Observation 的 Claim 引用中更改,重新计算 Manifest 的衍生包。Python 运行和正式的 TypeScript 构建未执行。接下来,将 JSON Pointer 插入报告中的参考错误,并在 CLI 和 SDK 中返回相同位置。

<a id="2026-11-28--reproducibility報告書全体の局所参照検査"></a>
## 2026-11-28 — Reproducibility 全局参考检查

固定 5.4.0 `docs/REPRODUCIBILITY.md` 按照第3至5、7至8节和相应的计划,在两SDK中添加了不需要观测选择的测试API。检查资源和过程的循环,环境资产,过程的本地参考。如下项目,Claim的资产、方法、过程和观察的Claim、环境、过程、证据的参考也被审查。保持原来的报告工作。

TypeScript 对象测试确认了固定例09 接收、原始字节、未选择的过程循环和未解决的Claim 拒绝。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,从OSTFP Validator 召回此测试,并将观点与目标成员相关联。

<a id="2026-11-28--公式developへの保存と再計算時の証拠範囲"></a>
## 2026-11-28 — 在官方开发中保存和重新计算时的证据范围

正式连接到GitHub,并承诺在开发中标准,SDK,文档和测试 `dbc0e26` 作为 `develop` 我把它推了。未来的操作记录在AGENTS.md上。固定 5.4.0 的原始 ZIP 符合 SHA-256 折叠,并排除部署的参考目录。

对等值比较和PCM错误的重新计算,并添加了对间接依赖、流程资产、观测环境资产的相应选择的论点。在比较您选择的资产的比率之前,共享现有上限。TypeScript 对象测试确认了环境资产的重新计算和资产缺陷的诊断。Python 运行和正式的 TypeScript 构建未执行。下面是固定 5.4.0 Reproducibility 宣言图的范围,从 Validator 无观察选择进行检查。

<a id="2026-11-28--observationが指定する環境素材の完全バイト照合"></a>
## 2026-11-28 — Observation 指定的环境资产的完整字符

固定 5.4.0 `docs/REPRODUCIBILITY.md` 3、4、8 和相应的方案的 Environment、Software、RandomStream 已验证。兩個SDK都使觀察環境宣告的構成、軟體成果、混數位和初始狀態可用於個別選項。如果没有程序,也可以使用。每个资产 ID 只计算一次在共通的顶限内,并将依赖跟踪结合起来,环境资产也加入起点。在不指定环境的人类评估中,返回空的ID列表。

TypeScript 的 44 個來源測試成功。共享资产、依赖跟踪、资产比特和声明的缺乏,总上限确认。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来,直接,处理,观测环境的每个测试范围同时指定的情况使用例,并安排报告重新计算API的应用范围。

<a id="2026-11-28--process由来の素材の完全バイト照合"></a>
## 2026-11-28 — 过程源的资产的完整比特

固定 5.4.0 `docs/REPRODUCIBILITY.md` 参见3至5、8节和相应的方案,并实施了将Process 产生的资产添加到两SDK的证据合并的选项。除每个资产 ID 的重复外,在现有个别和总比特上限中确认长度和SHA-256。结合依赖跟踪选项,添加的资产也将成为起点。接下来,我们测试了合并时的起点和依赖的结果。

在 Node 24.19.0 中,有 44 个 TypeScript 源测试成功。混数西德的比特缺乏、修改、总上限、依赖跟踪的合并在对象测试中确认。Python 运行和正式的 TypeScript 构建未执行。接下来,我们将考虑从没有过程的观察环境直接参考的资产的独立的分配范围。

<a id="2026-11-28--processと実行環境の局所参照"></a>
## 2026-11-28 — 查看过程和执行环境的地点

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第4、5、8节和 `schema/ostf-reproducibility-1.0.schema.json` 根据此,在SDK中检查到 Claim 和 Observation 引用的可访问的过程。确保过程依赖图没有循环,并在指定的环境中解决软件和混乱流。随后,添加了配置、运行文件、混数页和初始状态的资产ID在资源记录中解决的处理。参见的测试结果 `provenance` 作为返回。

TypeScript 源测试 44 次,确认到达顺序、循环、软件和侧面未解决的参考。Python 的运行验证和正式的 TypeScript 构建尚未执行。接下来的项目是召唤过程来源的资源,并明确包含在完整的字符串中的一面API和上限的设计和验证。

<a id="2026-11-28--観測証拠の間接依存素材"></a>
## 2026-11-28 — 观察证据的间接依赖资产

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第三、五、八节和 `schema/ostf-reproducibility-1.0.schema.json` 是的 `Resource.dependencies` 随后,添加了两个SDK直接从资产到达的依赖资产的完整比特的选项。共享依赖只计算一次,并适用现有个别和总比特的最高限度。循环判断重新利用包装资源图的检查。随后,他们为审计提供了起点ID和每个资产的依赖先ID。现有通话将直接与传统通话进行。

TypeScript 的 44 个主题和源测试成功。共享依赖、总上限界限、供应工作和声明缺席、循环和审计结果确认。在19个类别的合适性图书中确认了参考先行。Python 运行和正式的 TypeScript 构建未执行。接下来是第五条规则。 `Process` 并将观测环境的局部参考。

<a id="2026-11-28--外部手法評価プロトコルの証拠照合"></a>
## 2026-11-28 — 外部方法和评估协议的证据

固定 5.4.0 `docs/REPRODUCIBILITY.md` 第三、七、八节和 `schema/ostf-reproducibility-1.0.schema.json` 随后,两SDK的证据。 `methodResourceId` 和 `protocolResourceId` 添加了。该资产在现有资产上限内将完整的资产合并,并保留原始报告和资产。人类的判断 `human-decision` 请求,返回原来的问题。作为下一项工作,添加了从报告方法的测量值、单位、密度值中确认报告中的整合性的处理。方法的执行和测量值的重复性确认留在外部。

TypeScript 的源测试发现了外部资产的缺陷、相同尺寸的变化、判断基础的不一致性、报告值的缺陷、一致性、不一致性、单元差异。Python 运行和正式的 TypeScript 构建未执行。接下来,使用第5节的资源依赖图,将直接从资产中获取的依赖的完整比特视为另一个检查范围。

<a id="2026-11-28--pcm誤差の再計算と測定記録の照合"></a>
## 2026-11-28 — PCM 错误的重新计算和测量记录

固定 5.4.0 `reference/ostf-5.4.0/docs/REPRODUCIBILITY.md` 6.3、6.4、8 和同一版本的 `schema/ostf-reproducibility-1.0.schema.json` 我看见了。在两SDK中,使用明确的解码器从16位PCM WAVE实现了最大绝对错误和RMS错误重新计算的API。确认所提供的资产的完整工作和解码声明,处理整体、共同窗户、个别框窗户。作为下一个项目,Masurement的值、单位、框数、频道数量也实现了。比较单位是正规化振幅,分别返回重新计算状态和测量记录的合并结果。

在 Node 24.19.0 中,有 44 个 TypeScript 源测试成功。共通的维克特 `sdk/fixtures/pcm-observation-comparison.json` 在最大错误差0.5、RMS约0.3535533905932738、范围选择、上限、甲状数据不一致,测量范围一致、不一致、不正值也在对象测试中确认。Python 运行时间和正式的 TypeScript 构建尚未实施。接下来是固定标准。 `identified-method` 和 `human-protocol` 将其外部成果与报告内容相结合,并保持属于执行和人类评估的信息。

<a id="2026-11-28--等価比較の測定記録との照合"></a>
## 2026-11-28 — 相同值比较的测量记录

固定 5.4.0 `REPRODUCIBILITY.md` 第8章 和 `ostf-reproducibility-1.0.schema.json` 是的 `Measurement` 参见,并通过两SDK的独立重新计算,确保相应测量记录的比较类型、单位、虚假值。缺点、类型、单位不足、多名候选人、一致、不一致等。与报告状态相矛盾,原来的报告不会改变。

Node 24.19.0 的 44 次源测试成功。使用从固定例09创建的测试专用衍生报告,测量值与重新计算相匹配,但报告状态相矛盾的案例,数字0、单位差、比较种差、重复测量确认。Python 和正式的 TypeScript 构建尚未实施。在接下来的研究中,确认现有PCM处理主要涉及资产和框架信息的检查。下面是定义固定标准 6.3 和 6.4 节的 PCM 错误可重新计算的输入和解码条件。

<a id="2026-11-28--reproducibilityのバイトjson値比較"></a>
## 2026-11-28 — Reproducibility 的 JSON 值比较

固定 5.4.0 `REPRODUCIBILITY.md` 3、6.1、6.2 和 `ostf-reproducibility-1.0.schema.json` 基于证据资产合并后,在SDK `bytes-equal` 和 `json-value-equal` 添加了重新计算的API。处理字段范围、JSON Pointer、局部ID,分发报告状态和重新计算结果。没有比较的参考。 `preserved-result` 工作比较,确认整个对象的标识符。

Node 24.19.0 的 44 次源测试成功。固定例09的不同标签的JSON在比特中不一致,并且在JSON值中不一致。范围和地方ID选择,重复ID,失去准确的数字,虚假Unicode也被检查。Python 和正式的 TypeScript 构建尚未实施。接下来将报告的测量中包含的比较类型、单位和值与重新计算结果相匹配。

<a id="2026-11-28--observationの対象証拠素材の直接照合"></a>
## 2026-11-28 — 观察对象、证据资产的直接接触

固定 5.4.0 `REPRODUCIBILITY.md` 第三、八节和 `ostf-reproducibility-1.0.schema.json` 是的 `Subject`、`Observation`、`Resource` 随后,在SDK。 `met`／`unmet` 和报告的观察对象,比较参考,必备资产,附加证据,与供应的全班的SHA-256的长度相匹配。相同的资产 ID 只计算一次,并检查观察员和日期记录和环境参考。报告的结果不会重新计算,测试范围仅限于直接资产组合。

Node 24.19.0 的 44 次源测试成功。固定例09 创建的专用测试衍生数据,包括资产的重复排除、资产不足、相同长度的变化、总比特上限、`not-run` 我确认了拒绝。Python 和正式的 TypeScript 构建尚未实施。接下来,将固定标准的比特比较和JSON值比较标准重新计算,使用完整的对象资产。

<a id="2026-11-28--implementation-profileの証拠参照照合"></a>
## 2026-11-28 — Implementation Profile 的证据

固定 5.4.0 `IMPLEMENTATION_PROFILES.md` 第9章 和 `REPRODUCIBILITY.md` 参见第 8 节,并将 SHA-256 位元的证据文件与两 SDK 相结合,并添加了 API 以记录 ID 解决 Reproducibility 1.0 的 Claim 或 Observation。Observation 确认同一报告中的 Claim 的参考。外部报告将返回完整的工作合并结果,内容不会被解释。

Node 24.19.0 的 44 個源測試成功,同時也成功的對象測試添加了相同長度的改變。固定例子07、09 `authored-fixture` 和 `not-run` 保留,引用前类别不同不一致与执行的改编到fixture 的拒绝确认。Python 和正式的 TypeScript 构建尚未实施。接下来,具体化执行、独立评估、人判断报告所拥有的证据和对象的相匹配。

<a id="2026-11-28--implementation-profileの単一offer要求照合"></a>
## 2026-11-28 — Implementation Profile 的单一Offer 要求

固定 5.4.0 `IMPLEMENTATION_PROFILES.md` 按照第 7 至 10 节,要求的模块、家庭版、行动和指定数字条件的单一报价相匹配的 API 添加到两个 SDK。查找符合各行要求的Claim,匹配上限和符合值集。如果不能确定限制范围,如果所要求的上限未被宣布,则具体的生成报价未解决的情况将不明地报告。依赖的使用不可和声明上的一致性分开处理。

Node 24.19.0 的 43 个源测试成功。固定案例07一致、版错误、未宣布操作、上限违规、单独对其他Offer操作、不可用依赖和生成Offer未解决的确认。Python 和正式的 TypeScript 构建尚未实施。接下来,请求方提供的报告的完整工作与证据参考相匹配的处理。

<a id="2026-11-28--implementation-profileのoffer条件"></a>
## 2026-11-28 — Implementation Profile 的优惠条件

固定 5.4.0 `ostf-implementation-profile-1.0.schema.json` 是的 `Limits` 和 `IMPLEMENTATION_PROFILES.md` 按照第7、8节,在两SDK中,Offer自己和参考Claim的上限和响应值相匹配。返回数字上限的最小值和相应值的积累,并明确空白的项目。依赖者将通过 ID 重复排除本报价和参考Claim 的分数,并在宣言时保持可用性。

Node 24.19.0 的 43 次源测试成功,确认了更严格的顶限、仅 48 kHz 的积累、频道不一致、与不同提供的分离、依赖的重复排除和违法限制的拒绝。Python 和正式的 TypeScript 构建尚未实施。接下来,当指定所需的家庭、操作、数字条件时,将继续到满足单一报价的条件或符合的项目。

<a id="2026-11-28--implementation-profile-10の宣言検査"></a>
## 2026-11-28 — Implementation Profile 1.0 的声明测试

固定 5.4.0 `ostf-implementation-profile-1.0.schema.json` 和 `IMPLEMENTATION_PROFILES.md` 基于2、6至9节,在两SDK中添加了阅读和API。保持输入的完整工作、宣布操作范围、Claim 报价依赖关系。拒绝重复本地ID,参考,家庭版本范围,无限的限制,仅基于声明参考的报告观察。外部证据的获取或验证不包括在本检查中。

Node 24.19.0 的 43 个源测试成功。第07章 固定工作 `authored-fixture` 保留、引用、版范围、范围和依据的缺陷,包括限制事项在结果后对象测试也成功。Python 和正式的 TypeScript 构建尚未实施。接下来,我们将与同一报价中的Claim和限制相匹配,并发现不相互条件。

<a id="2026-11-28--固定07チェックポイントの共通バイト検査"></a>
## 2026-11-28 — 固定 0.7 检查点的共用工作测试

兩個 SDK 都會使用相同的输入。 `sdk/fixtures/baseline-session-checkpoint.json` 添加了。包括日本语的Score,准备滑雪和接待事件保持在UTF-8的原行中,并以产品代码和独立组装创建了即时准备后、接待事件后的长度和SHA-256。切断,过长,版本差,空记录,接收记录的重复,Score的变化添加到两条连接的下载和更新测试。

Node 24.19.0 的 42 個源測試成功,Score 改變案例添加後的對象測試也成功。确认了与共同预期值的完整工作合并,并对各损坏案例拒绝、没有额外写作。Python 和正式的 TypeScript 构建尚未执行,语言之间的运行结果不一致。

查看下一个项目的标准资料。固定 5.4.0 `IMPLEMENTATION_PROFILES.md` 第六至第九节分别处理家庭版、操作、范围、依赖和证据。一方面,`sdk/SCOPE.json` 它是独立的开发记录,没有正式的个人资料识别器。下一篇 固定 `ostf-implementation-profile-1.0.schema.json` 从安全阅读的声明开始检查。

<a id="2026-11-28--固定07履歴の条件付き保存"></a>
## 2026-11-28 — 固定 0.7 历史条件保存

基于固定 5.4.0 的状态改造、重送规则和试用转移拖拉机,既存的SDK `EfficientCheckpointStorage` 添加了使用的API。将 Score、预备 snapshots 和接收事件保存在原件中,并在阅读时重新验证。比赛将保留保存的历史,并将其返回,同价重发不会被写入。如果答案丢失,则将确认现有完整的工作组合。

Node 24.19.0 的 41 个源测试成功。对 SQLite 的竞争,接受的重送,回复损失的折磨,重新启动后保持工作。Python 和正式的 TypeScript 构建尚未实施。接下来,将两种语言的存储格式与共同的测试数据相结合,并检查错误的框架和图书馆的拒绝。

<a id="2026-11-28--固定07の状態履歴検証"></a>
## 2026-11-28 — 固定 0.7 的状态历史验证

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 及继承的“Event and authority”规则是两个 SDK 新 API 的依据。该 API 从没有位置的就绪快照验证状态历史，复用已有的认证、Score 固定标识、事件和重传检查，并按接受顺序计算修订、Visit、时钟域及参与者的 Track 分配。它限制输入条数、总字节数和 Visit 遍历次数，并保留每个事件首次被接受时的字节。

Node 24.19.0 的 41 个源测试成功。启动、分配解除、Visit交换、停止后重送和不同时钟域、停止后新状态事件的拒绝。Python 和正式的 TypeScript 构建尚未实施。向持久化,使用现存版比较和一次更新的保存草案在转移德拉夫特中列出。

<a id="2026-11-28--固定07の受理済みイベント再送"></a>
## 2026-11-28 — 固定 0.7 已接受的事件重新发送

根据固定 5.4.0 的继承“事件和权威”和接受的事件重发规则,并添加了对两SDK的接收检查的论点,将主机书的原件传递给主持人。将发行人、会议、分数合并,接收的修正和相同ID的JSON值确认后重新处理。重送保持现有修正,并返回两个输入的完整工作。同一ID的不同值 `SDK.IDEMPOTENCY_CONFLICT`未经记录的旧修正 `SDK.STALE_ARTIFACT` 要是。

Node 24.19.0 的 41 个源测试成功,并确认了空白和顺序变化的同值重发、验证失败、内容冲突、未交付记录的旧事件。Python 和正式的 TypeScript 构建尚未实施。接下来,添加固定 0.7 接收的转移计算,并在多个事件中检查权限、Visit 时钟和分配状态。

<a id="2026-11-28--固定07の状態イベント内容検査"></a>
## 2026-11-28 — 固定 0.7 状态事件内容检查

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 和 `position`此分類上一篇: Event and Authority兩個SDK的接收檢查,以便與分配的參與者和Track、有限Visit上的位置、時鐘不確定、有效速度相匹配,並返回開始、Visit變更、分配、停止的類型。此前提到的Python的条件格式编写错误也被修复了。

在 Node 24.19.0 中,有 41 个源测试成功。未知的跟踪,Visit的来源Tick不一致,Score与不同的速度,没有日历日期拒绝。Python 和正式的 TypeScript 构建尚未实施。接下来,执行验证、Score pin验证后接受的事件ID和完整的JSON值相匹配的历史。

<a id="2026-11-28--固定07の状態イベント受信照合"></a>
## 2026-11-28 — 固定 0.7 状态事件接收

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 基于继承的“事件和权威”,并添加了与0.7状态事件的外部框架相匹配的API,两个SDK。可靠的权限扫描,认证发行人,参与者记录,得分完整工作,有限计划,主机的现有修订,保持原始3输入。添加了重新发行状态事件接收方的例子。

Node 24.19.0 的 41 个源测试成功。如果权限不一致,旧修正,只有Score终点改变,否认虚假发行人。Python 和正式的 TypeScript 构建尚未实施。接下来,将安排状态事件的包装检查和处理收到的ID的重发的接收方历史的合同。

<a id="2026-11-28--distributed-07再発行のスキーマ検査経路"></a>
## 2026-11-28 — Distributed 0.7 重新发布的图表测试路径

`tools/check_native_draft_schemas.mjs` 此外,已添加了固定0.7 架构的 SHA-256 与图书馆相结合下载,并将从 SDK 输出的准备扫描和开始、Visit 更改、分配更改、停止检查的案例。只有固定版本才能在另一个AJV实例中使用。兩個SDK的測試,加上重複和未使用的證據,無限時鐘不確定性,並拒絕不必要的Tick在位置事件。

Node 24.19.0 的目标源测试成功,并确认了图表测试脚本的结构。AJV 2020 模块、Python 和 TypeScript 编译器在此环境中无法使用,AJV 固定 0.7 输出验证、Python 运行和正式构建未进行。接下来,安排出发的固定 0.7 事件的接收和重新检查所需的权限,Score pin,重复事件的规则。

<a id="2026-11-28--distributed-sessionライフサイクルの07再発行"></a>
## 2026-11-28 — 分布式会议生活周期0.7 重新发布

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `event`、`position`、`sessionStateChangedPayload` 与此同时,两SDK都添加了一个API,将试用生命周期作为新的0.7 会议输出。合并认证的发行人、书籍、试验历史和5.4投影评分。開始・Visit 變更不確定使用方的時鐘,分配・停止需要使用方的Performance Tick。停止Tick 作为观察背景输出,重新发送将集成到一个已接受的事件。返回输入记录的工作和重新发布结果。

Node 24.19.0 的 41 个源测试成功,并添加了专门的停止轴承的对象测试也成功。UTC转换、分配解除和Visit交换、停止、缺乏证据的拒绝确认。Python 运行,AJV 固定 0.7 输出测试,正式的 TypeScript 构建未进行。接下来,重新发布的SnapShots和所有事件类型以固定0.7计划进行验证。

<a id="2026-11-28--再生中の割当解除とイベントスキーマ"></a>
## 2026-11-28 — 播放中分配和事件计划

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 基于测试活动的四种形式 `native-session-event.draft-1.schema.json` 更清楚,添加了斯基马生成和结构测试的对象。在两项SDK测试中,Visit在播放中分配和同一字节重发后创建了前进的历史。

在 Node 24.19.0 中,目标源测试成功。返送不消耗改造,并确认分配前的手表安卡将保持。生產工具發出 18 個計劃,並與参考先線相結合。AJV的结构测试,Python运行,正式TypeScript构建没有进行。下面是固定0.7事件接收规则与试验事件的合并方法进行比较,并明确定义可转换的记录范围。

<a id="2026-11-28--distributed-sessionのtrack割当変更"></a>
## 2026-11-28 — 分布式Session的Track分配变化

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 基于继承的“事件和权威”,并添加了任何参与者登记簿到SDK和试用滑板的计划。授权人发出。 `assignmentChanged` 在准备或播放期间将替换固定记录上的参与者跟踪列表。保持访问和手表,拒绝以预备的Snapshot的5.4投影替换初始记录的操作。

Node 24.19.0 的 41 个源测试成功,并在投影时添加了图书一致性的对象测试也成功。准备状态的分配更新、未知参与者、跟踪、位置分配、发行人不一致的拒绝确认。Python 和正式的 TypeScript 构建尚未实施。接下来将重演中的分配解除和后续事件的安卡·修正,以连续的试用生命周期相匹配。

<a id="2026-11-28--distributed-sessionの前方visit切替"></a>
## 2026-11-28 — 分布式会议前面Visit交换

固定 5.4.0 `ostf-distributed-session-0.7.schema.json` 是的 `sessionStateChangedPayload` 而继承。 `COMPLETE_MANUAL.md` 基于“事件和权威”的,在两个SDK中限于邻居Visit的试用转换扩展到前方任何Visit。固定有限计划的顺序和到达前的开始安卡。逆行,转向相同的Visit,拒绝未宣布的对象。更新了 SDK 和 Draft 的描述。

在 Node 24.19.0 的对象测试中,源Tick 返回的第 1 →第 3 次访问的滑落,累积Tick 和修改的更新,逆行和未宣布的Visit 拒绝的确认。Python 运行和正式的 TypeScript 构建未执行。接下来是固定版本。 `assignmentChanged` 試驗的參與者帳簿的差異,具体化權限和分配合同。

<a id="2026-11-28--distributed-sessionのイベント再送"></a>
## 2026-11-28 — 分布式会议活动重新发布

固定 5.4.0 `SPECIFICATION.md` 二、十节,`schema/ostf-distributed-session-0.7.schema.json`、`COMPLETE_MANUAL.md` 以“事件与权威”为主。在两SDK的试用生命周期中,修正了接受事件的完整拜特重发停止后也被视为接受。返送不更新状态版本或直前事件,如果同一ID的字符不同 `SDK.IDEMPOTENCY_CONFLICT`如果您使用新的 ID 旧状态 `SDK.STALE_ARTIFACT` 返回。接收件数量和尺寸限制也适用于重送。

在 Node 24.19.0 中,一个目标测试成功。停止前后重送,旧事件的顺序和工作岗位,空白只改变了相同的ID,新旧事件确认。Python 和正式的 TypeScript 构建尚未实施。接下来,试验的邻近Visit转移和固定版本的前滑。

<a id="2026-11-27--special-tracksの移行事前診断"></a>
## 2026-11-27 — 特殊轨道的过渡前诊断

固定 5.4.0 `COMPLETE_MANUAL.md`基于“Special Tracks Profile 1.0.0”第2至第5节的测试将其与两SDK的过渡预测相连。单一核心将返回专门的诊断,OSTFP `plan-migration` 和 `migrate-draft` 相同的输入标识符、ScorePass、`/specialTracks`在JSON上报告与冲突点的诊断。保持输入ZIP,如果不可转移,则不会产生输出ZIP。

在 Node 24.19.0 中,有41次源测试成功,确认了CLI的终端代码1、诊断、输入保留和输出点缺席。Python 运行和正式的 TypeScript 构建未执行。接下来,将分布式会议 0.7 的转移和试用生命周期的边界,以记录和固定规则为照。

<a id="2026-11-27--special-tracksの試作移行と54逆投影"></a>
## 2026-11-27 — 特殊轨道的试用转换和5.4逆投影

兩個SDK的單一核心和OSTFP測試轉移和逆投影,適用了Special Tracks的参考和ID衝突測試。固定 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0”第2至第5节,以及试用转移拖拉机的保留条件。TypeScript 的起源例子显示, 5.4 → 试用→ 5.4 的分数完全符合字符,并且从历史中原来的 OSTFP 也将以完整字符恢复。与不同标题ID的冲突在转移时和逆投影时被两方拒绝。

Node 24.19.0 的 41 个源测试成功。Python 同等测试已被描述,运行和正式的 TypeScript 构建未进行。接下来,在Converter的预定中显示此拒绝原因,使用户能够在出发前确定解决点。

<a id="2026-11-27--任意core機能のid宣言と局所id"></a>
## 2026-11-27 — 随机核心功能的ID声明和局部ID

固定 `schema/ostf-5.4.0.schema.json` 和 `COMPLETE_MANUAL.md` 继承Core第11、73至78节,并添加了Phrase Library、Presentation、Clip Choices、Generation Process和曲的Scale,并将其添加到SDK的Special Tracks冲突测试中。碰撞消息包含 JSON Pointer 的声明点。Phrase Template 中的笔记、虚假文档 ID 和参考先 ID 不被视为冲突。

在 Node 24.19.0 中,一个目标测试成功。与 Template、Role Definition、Candidate的冲突、本地笔记、文档ID、参考的同名允许。Python 和正式的 TypeScript 构建尚未实施。下面是 5.4→6.0 试用→5.4 路径中可以保持特殊轨道和声音,并检查已阅读的核心参考。

<a id="2026-11-27--段階別validatorのspecial-tracks検査"></a>
## 2026-11-27 — 步骤 Validator 的 Special Tracks 测试

兩個 SDK 的步驟OSTFP Validator 和單核心的 CLI `special-tracks` 添加了。接下來檢查 Take Group 後,通過時轉向Interchange。固定 `schema/ostf-5.4.0.schema.json` 放下声明,并将歌曲的分类、信用、调性变化、声音曲线、phoneme、历史记录等添加到ID冲突的对象中。固定版本 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0”第2节和继承Core的“11”。基于“Global Core ID Uniqueness”。

TypeScript 对象测试确认了正常的OSTFP 通行和与歌曲分类相冲突的阶段诊断和输入 ZIP 的完整比特保持。Python 和正式的 TypeScript 构建尚未实施。接下来,我们确定了在Phrase Library、Presentation、Clip Choices等中的声明与本地ID和参考区分的规则。

<a id="2026-11-27--special-tracksの所有関係とostfp往復"></a>
## 2026-11-27 — 特殊轨道的所有权关系与OSTFP之旅

固定 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0” 第2、4节和继承Core的“11”。基于Global Core ID Uniqueness,Voice、Alignment和VocalPerformance的参考处理与现有试用Core在SDK上共享。Special Tracks ID 与 Notes、Clip、Direction、Voice 和 Visit 等核心声明相匹配。扩展或其他个人资料中的ID、参考对象本身不被添加到此附件。

在 Node 24.19.0 中,有 41 个源测试成功,并在OSTFP 返回案例添加后,对象测试也成功。与 Note ID 碰撞,未知的 VocalPerformance 笔记,OSTFP 旅行后确认了Score 的完整字符。Python 和正式的 TypeScript 构建尚未实施。接下来的步骤是连接到Validator,从固定程序中将Core ID 声明点排出,并补充未响应的声明。

<a id="2026-11-27--special-tracks参照検査"></a>
## 2026-11-27 — Special Tracks 参考测试

从19个家庭的记录开始,独特的测试没有注册的Special Tracks。固定 5.4.0 `COMPLETE_MANUAL.md`“Special Tracks Profile 1.0.0”第3至5节 `schema/ostf-special-tracks-1.0.schema.json` 基于,在 SDK 两者添加了文本和语音过滤器,语音声明,从Chorus到语音的参考检查API。保持原始核心工作。

在 Node 24.19.0 中,一个目标测试成功。前面参考,不同 lyrics 文档属的Voice拒绝,Lyrics 声明不能成为Chorus的成员。Python 运行和正式构建尚未实施。接下来,我们将检查与整个Core的ID冲突和VocalPerformance的所有权关系,并继续对包装进行旅行验证。

<a id="2026-11-27--生成候補の採用前依存検査"></a>
## 2026-11-27 — 生成候选人招聘前依赖测试

正常生成候选人和Render替代候选人的两项招聘API在保存之前获得了共同的结果验证。任何外部资产留下的候选人,即使提供正确的Context ID `SDK.UNRESOLVED_RESOURCE` 回来,并添加到两SDK的测试,SQLite检查点的版本,项目的完整比特和招聘记录是相同的。基于规格的固定 5.4.0 `COMPLETE_MANUAL.md`3.2 History-free context snapshot 和试用转移拖拉机的依赖条件。

在 Node 24.19.0 中,一个目标测试成功。Python 运行和正式的 TypeScript 构建未执行。接下来,关于19个家庭的规则继承和试验应对,将从图书馆重新审查公开准备不足的验证、文件和实施。

<a id="2026-11-27--試作context証拠と生成利用時の依存検査"></a>
## 2026-11-27 — 试用Context证据和生成使用时依赖测试

固定 5.4.0 `COMPLETE_MANUAL.md`已将“3.2 History-free context snapshot”与 6.0 迁移草案核对。两个 SDK 均保留原型 Context 证据完整的字节标识。当用作请求基准或结果时，会拒绝外部素材、未绑定的声明、无法解析的素材使用及不透明的必需文档。对于包含可选外部素材的派生 ZIP，证据核对通过，而创建请求或结果时会 `SDK.UNRESOLVED_RESOURCE` 将测试添加到两种语言。

Node 24.19.0 的 40 個來源測試成功。返回案例添加后,对象测试1件成功。Python 和正式的 TypeScript 构建尚未实施。接下来,试验候选人的招聘入口确认依赖测试适用的范围,并反映在适当性记录中对候选人进行。

<a id="2026-11-27--generation-exchangeと試作移行の閉包確認"></a>
## 2026-11-27 — Generation Exchange 和试用转换的封闭验证

从固定例子10和11中,在两种语言中创建了附属例子,并添加了未经格式使用的无关指数声明,并将其添加到输入者的DSP。子,父母,Submit的直径和长度重新计算,并添加了测试,以确保所有现有图表参考都可以解决。固定 5.4.0 `COMPLETE_MANUAL.md`基于“3.2 History-free context snapshot”的常见测试,TypeScript的Submit 和 6.0 试用Context 都无法创建。 `SDK.UNRESOLVED_RESOURCE` 我把回来。

Node 24.19.0 的 40 個來源測試成功。转移的阿塞션添加后,目标测试1次成功。Python 和正式的 TypeScript 构建尚未实施。接下来,将直接创建的6.0试验的外部Context证据证明的范围与转换器关闭的5.4扫描应用的条件相匹配。

<a id="2026-11-27--組み込み生成スナップショットの閉包"></a>
## 2026-11-27 — 集成生成Snapshot的包装

固定例子10的输入器Manifest添加任何外部资产描述器的衍生例,并以两种语言创建。更新外部Manifest和Generation的ZIP黑客长度,保持传统音乐资产的状态,TypeScript的步骤Validator `SDK.UNRESOLVED_RESOURCE` 回来并确保保持输入。固定 5.4.0 `COMPLETE_MANUAL.md`根据《3.2 History-free context snapshot》的规定,在两SDK的Generation Exchange和Validator共享的阅读路径中,无参考的宣布资产也需要内部连接。

Node 24.19.0 的 39 个源测试成功。Python 和正式的 TypeScript 构建尚未实施。接下来,我们将直接确认对未引用的宣布资产的转换路径拒绝,并确认与6.0试用转换的封锁检查的响应。

<a id="2026-11-27--生成コンテキスト照合と親の任意外部素材"></a>
## 2026-11-27 — 生成背景照和父母任意部分资产

固定Manifest 1.4 的外部资产描述中没有所有文件的信息。兩個SDK,父母的未解決 `onMissing: "warn"` 它留在测试结果,并修正以确认音乐所有者的内部连接所需的资产。与外部资产的Snapshot的拒绝保持。根據是固定的。 `schema/ostf-package-manifest-1.4.schema.json` 是的 `#/$defs/externalAsset`、`GENERATION_INTEGRATION.md` 第五章 和 `COMPLETE_MANUAL.md` 此分類上一篇: 3.2 History-free context snapshot

在固定例10中,TypeScript确认了如果父母添加任何外部描述,并拒绝在DSP因素的内部连接除外。Node 24.19.0 的 39 个源测试成功。Python 测试已被描述,运行和正式的 TypeScript 构建未执行。下面是将外部描述子放在Snapshot侧的衍生例子,将关闭依赖关系的要求重新检查。

<a id="2026-11-27--生成コンテキストのdsp素材差分"></a>
## 2026-11-27 — 生成背景中的 DSP 资产差异

从固定 5.4.0 的例子 10 到父母的 FIR 因子 1 个更改,并将 DSP 资源、Manifest 资产和 DSP 文件 SHA-256 相互更新的衍生例添加到 SDK 的两项测试。保留了 Score、Production、Expression 和原始的 snapshots。在父母和Snapshot的两者中,相同的资源ID在不同的字符串中解决,步骤Validator `SDK.STALE_ARTIFACT` 我把回来。根據是 `docs/GENERATION_INTEGRATION.md` 第五节。

在 Node 24.19.0 中,有 39 个 TypeScript 源测试成功。Python 和正式的 TypeScript 构建尚未实施。以下是关于同节的历史例外规则,如果未解决的无意外资产仅属于父母历史,并根据固定Manifest的计划比较音乐依赖的情况。

<a id="2026-11-27--固定版ostfpの生成コンテキスト照合"></a>
## 2026-11-27 — 固定版OSTFP的生成背景

固定 5.4.0 `docs/GENERATION_INTEGRATION.md` 第五章 和 `schema/ostf-generative-music-1.1.schema.json` 基于此,两SDK的步骤Validator添加了 generation-context。与现有专用API共享合并处理,并在结构和参考检查后使用相同的父母项目。故障时,返回文件通道、JSON Pointer、SDK诊断代码,并保持输入ZIP的完整字符。继承的规则要求没有任何变化。

在 Node 24.19.0 的源 CLI 中,固定案例03、04、05、09、10、12 未经诊断。10 和 12 到达了 generation-context。从固定例子10到父母的Expression仅改变的衍生例子被添加到两种语言测试中。TypeScript 源测试成功了 39 个,结果例子 `SDK.STALE_ARTIFACT` 并确认了入口工作。19 家人的记录也被确认了。Python 的运行和正式的 TypeScript 构建尚未执行。接下来,只使用 DSP 的依赖资产变化的衍生例子,以确保每个连接是否有效。

<a id="2026-11-27--試作履歴スナップショットの復元"></a>
## 2026-11-27 — 试用史Snapshot的恢复

在 SDK 中的两者都选择了历史 ID 的试用OSTFP,并添加了一个 API 将单独的 ZIP 顶限和识别符合并返回原始完整的字节。转换器的 restore-snapshot 以现有独家输出程序编写结果。试用版的历史是指定的操作,固定版本的转换源由 restore-source 处理。

在使用 Node 24.19.0 的实验转换器的npm包的离线引入后,确认了历史恢复、不存在的ID、现有输出拒绝和破碎的Render历史的跟踪。Python 和正式构建尚未验证。接下来,将各个标准家庭的释放准备,以应对高优先级合适性不足。

<a id="2026-11-27--render来歴の段階追跡cli"></a>
## 2026-11-27 — Render 歷史的階段追蹤 CLI

兩個SDK的Converter 添加了 trace-render DRAFT.ostfp RENDER_ID [--max-hops N]。通过现有历史测试,将Score编辑和转换,限制历史ZIP的段数、累积档案长、累积扩展长。到达固定版本,未连接的历史,直到中途的合并分为状态,以JSON返回合并的段和诊断。

TypeScript 源测试成功了 38 次。固定案例05的衍生案例中,确认了3段来史、1段上限的途中结果、未连接、负引数拒绝、输入比特保持。Python 没有时间。Python 和正式构建尚未验证。接下来,检查已安装的路径和试用历史的完整工作恢复。

<a id="2026-11-27--不正render来歴の配布cli検証"></a>
## 2026-11-27 — 虚假的Render传记分布CLI验证

从现有试用替代例子中,Production的Digest是有效的,但Render不存在的历史ID指示衍生ZIP,并添加到安装的CLI的Smoke验证。兩個SDK的CLI,即使無法開始接收歷史等包裝版本差異,也會在JSON上返回無效和SDK診斷。在此情况下,文档通道和点数将成为零。

使用 Node 24.19.0 的试用转换器引入了 npm 包,并确认了虚假历史ID、没有转换记录、包装版本差异和输入维持。Python 和正式的 TypeScript 构建未被验证。接下来,添加了多个历史的Render历史阅读CLI。

<a id="2026-11-27--移行済みrenderのcli照合"></a>
## 2026-11-27 — 已转移的Render的CLI

兩個SDK的Converter 添加了 verify-render-migrations DRAFT.ostfp。将转移源的Render记录与现有单一Validator相结合,并以JSON返回可验证的Render的原 ID、历史ZIP、存储的输出识别和诊断。如果没有可识别的记录,则将返回缺席。输出文件或重新排序不会发生。

TypeScript 源测试成功了 38 次。固定案例05的衍生案例重新发布Render与SDK结果和CLI结果一致,输入ZIP的完整字节保持,没有转移记录的情况下确认了缺席。Python 没有时间。Python、正式构建和异常历史的CLI测试未被验证。接下来,将扩大不正当历史的诊断例和分配物的验证。

<a id="2026-11-27--converterのaudio-render再発行オプション"></a>
## 2026-11-27 — 转换器的Audio Render重新发布选项

在 SDK 的 plan-migration 和 migrate-draft 中添加了 --reissue-audio-renders。计划和输出的 JSON 包含选项值。--archive-reproducibility 将被字面承认,拒绝重复指定相同的选项。使用现有试验转移的可否定判断,在重新发行时保留存储的输出比特和旧ZIP。

TypeScript 的 38 個來源測試成功。基于固定例05创建的音频模型衍生例,确认了默认拒绝、明确重新发行、SDK和CLI的完全输出一致、重复引数拒绝。Python 没有时间。Python 和正式构建尚未验证。接下来,添加了通过CLI阅读和验证已转移的Render历史的路径。

<a id="2026-11-27--converter-cliでの計画確認と試作移行"></a>
## 2026-11-27 — 在 Converter CLI 中确认计划和测试转换

在 SDK 的 Converter 中,添加了 plan-migration 和 migrate-draft。JSON 包含转移元识别、对象版、转移可否及诊断。如果需要在默认路径上重新发行证据,则不能输出,只有明确的 Reproducibility 文档可以通过 --archive-reproducibility 进行记录。创建时使用现有独家输出处理。

固定案例09的默认拒绝、明确的历史化伴随的计划和转移,以Node的源CLI进行了原始ZIP的完整拜特恢复。使用实验转型包的npm包的离线引入后,也确认了转移、拒绝和恢复。正式的TypeScript构建和Python尚未验证。接下来,我们将检查CLI和固定例子,可以说明Audio Render的重新发布。

<a id="2026-11-27--converter-cliでの移行元復元"></a>
## 2026-11-27 — 在 Converter CLI 中恢复转换元

兩個SDK的ostf-convert 添加了 restore-source DRAFT.ostfp OUTPUT。将独立的默认ZIP上限应用到历史,并输出已测试的原始ZIP。使用与现有转换器相同的独家输出处理,成功报告中包含历史ID和原始ZIP识别符。

使用 Node 24.19.0 的实验转换器在线引入了本地npm包,并确认已安装的Validator、原始提取、转换元ZIP的完整字符恢复和现有输出拒绝。正式的TypeScript构建、Python运行时间和轮子确认未进行。接下来,从转移计划的确认中添加CLI路径,以创建试用ZIP。

<a id="2026-11-27--共有素材の保持と移行元zipの復元"></a>
## 2026-11-27 — 共享资产的保留和转移的ZIP恢复

兩個 SDK 都會發現從測試OSTFP 的 Migration.sourceHistoryId 起源的 1.4.0 OSTFP,並添加一個 API,在另一個 ZIP 上限和識別子連結上返回完整的字符。在固定例09的衍生例中,我们将Reproducibility和Score的资源绑在同一资产上,并确认只有Score的资产在历史化后可以通过现有集合解决。专用资产将留在ZIP历史上。

TypeScript 源测试成功了 38 次。固定案例和衍生案例的恢复字符一致,并确认了内部ZIP的上限。Python 没有时间。Python 和正式构建尚未验证。接下来,将转换器 CLI 连接到原始 ZIP 恢复以验证分配物品。

<a id="2026-11-27--reproducibility履歴と新規対象の分離"></a>
## 2026-11-27 — Reproducibility 历史与新对象的分离

根据固定 5.4.0 的 REPRODUCIBILITY.md 和试验历史规则,添加了一个转换选项,将明确指定的 Reproducibility 文件保留到前 ZIP。从试用版的现行集合中删除与旧文件、附属文件和其他文件不共享的附属资产。对新对象的外部证据具有新的ID和无名,不重写旧观测。预定的转移拒绝仍在继续。

TypeScript 源测试成功了 38 次。固定例09确认了新的证据、旧文件的标识符、旧ZIP的完整比特、专用资产的历史化。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将进一步检查共享资产的保留,并明确地安排出原始ZIP的路径。

<a id="2026-11-27--expression履歴不一致と後続候補の検証"></a>
## 2026-11-27 — Expression 历史不一致与后续候选人验证

兩個SDK的固定例子12的衍生測試添加。历史 ZIP 中缺乏或修改的表达报告,即使Manifest 和历史 数据集合相同,则拒绝取消现有报告的候选人。从固定例子中明确保持历史的候选人从采用的结果中创建了下列笔记变更候选人,并确认原来的历史ZIP的完整工作符合。

TypeScript 源测试成功了 38 次。Python 没有时间。Python 和正式构建尚未验证。下面是固定例09的Reproducibility观测史和新对象识别器连接的重新发布的准备。

<a id="2026-11-27--履歴保持を伴うexpression報告の整理と候補採用"></a>
## 2026-11-27 — 与历史保持的Expression报告安排和候选人招聘

兩個SDK的試用候選人組成,只要召喚者透露文件的路徑,還添加了取消舊Score的 authored-fixture 報告從目前的候選人的集合的選項。转换器的固定 1.4.0 历史 ZIP,其表达文件的通道和报告的整体一致性要求。候选人的验证将重新确认相同的条件,不允许历史ZIP或其他实际工作变更。没有新的评估结果。

TypeScript 源测试成功了 38 次。在固定例12中确认了默认拒绝、保持明确的历史、笔记变更1件、候选人招聘。Python 没有时间。Python 和正式构建尚未验证。接下来,添加了未来的报告缺席和内容发生变化的情况下的负例。

<a id="2026-11-27--移行済み要求の候補とexpression報告の再発行"></a>
## 2026-11-27 — 已转移的申请人和Expression报告的重新发布

对于固定例12而言,已转移的输出内容为标准创建了针对整个先头笔记的新要求,仅手动更改了点数。确认,申请人被拒绝,因为需要重新发布Expression.json的报告。添加了文件通道和相关字段,并保持了传统的SDK诊断代码。当未能创建候选人时,我们确认招聘商店的旧ZIP和接收历史没有改变。

TypeScript 的 38 個來源測試成功。Python 没有时间。固定案例12的候选人出力和招聘,由于Expression报告的重新发布未实施未达成。接下来,将设计明确的重新发布和历史化,将报告的清晰度与原证保持相结合,并将其连接到候选人创作。

<a id="2026-11-27--移行済みcontextを基準とする新規要求"></a>
## 2026-11-27 — 已转移的Context基准的新要求

兩個SDK都加入了與試用Context和原來的候選人相結合的來自歷史後,創造新的要求的API。跟踪、点击范围和指示从呼叫源中明确输入,拒绝重复使用过去的要求ID。将试用ZIP和外部接口固定到相同的获取字符,并单独返回要求和历史。

TypeScript 源测试成功了 38 次。从固定例12创建的试用要求重新验证,并确认拒绝新的指示、外部联系人识别和历史要求ID。Python 没有时间。Python 和正式构建尚未验证。接下来,将这些要求基于合成的候选人和结果,并检查编辑范围和招聘界限。

<a id="2026-11-27--新規contextとgeneration候補の来歴照合"></a>
## 2026-11-27 — 接下来的Context和Generation候选人

兩個SDK都添加了一個與新Context和過去候選人明確指定相匹配的API。选择的候选人的标准/输出Context,返回旧项目和Generation文件的标识符、要求、候选人、Context ID、新内容和试用ZIP的标识符。验证历史ZIP一致性,从旧SnapShot重新运行试用转移,并将输出识别符合并。请求内容的复制或招聘不会进行。

TypeScript 源测试成功了 38 次。例如12的输出与Context一致,并确认拒绝相同的新文件符合标准Context的情况。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将检查新背景为明确创造的试验要求标准使用的路径。

<a id="2026-11-27--移行スナップショットからの新規context作成"></a>
## 2026-11-27 — 從轉移 SnapShot 創建新文脈

兩個 SDK 都指定了固定 5.4.0 歷史文脈,並添加了一條路徑,將已整合的原始幻灯片轉移到現有的測試轉移處理,創造新的外部世代文脈。要求新的ID,并将旧的SnapshotZIP保持在历史上。以前的项目要求和候选人将被视为历史记录,而不会复制到新的文档。

TypeScript 源测试成功了 38 次。固定例12的输出Context创建的新背景与现有证据Validator相结合,确认历史ZIP的完整字符和ID拒绝重复使用。Python 没有时间。Python 和正式构建尚未验证。接下来,将新背景明确输入的重新发行操作与过去要求和候选人的识别符相关。

<a id="2026-11-27--過去のgeneration要求候補とcontextの対応"></a>
## 2026-11-27 — 上一代的要求、候选人和Context的响应

固定 5.4.0 的 GENERATION_INTEGRATION.md 和 ostf-generative-music-1.1.schema.json 的请求和候选人,并添加了要求和候选人的参考簿,以便准备重新发布 SDK。符合要求的标准Context、候选人的原要求和标准、出力Context。参考缺陷、标准内容不一致、Snapshot测试所产生的诊断分辨和返回。

TypeScript 源测试成功了 38 次。固定案例10和12确认了要求和候选人的响应,前Snapshot上限的诊断传输。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将从转换的音乐幻灯片中实施创建新一代文档的步骤。

<a id="2026-11-27--generation文脈の再発行準備"></a>
## 2026-11-27 — 重新发布世代背景

基于固定 5.4.0 的 GENERATION_INTEGRATION.md,将过去的Context和SnapShot相匹配的计划API添加到两个SDK。从证据提取结果来应对原始项目资源、完整的工作识别器、过去的 activeContextId、Score/Production的黑客和个别诊断。将独立的ZIP上限应用到Snapshot。過去的活性指定不被採用為現在的主張,轉移可用性符合原來的計劃。

TypeScript 源测试成功了 38 次。固定例 10、12 的 snapshots 和上限超越相匹配。Python 没有时间。Python 和正式构建尚未验证。接下来,确认原始要求、候选人记录和Context的响应,并将其连接到创建新的Context。

<a id="2026-11-27--移行前の証拠素材の台帳"></a>
## 2026-11-27 — 转移前证据资产的记录

按照固定 5.4.0 的 PACKAGE_AND_MIGRATION.md 第 3 节,通过两SDK 的证据提取,将文件通道和资源类型、ID 与Manifest 连接。資源宣言,重生可依賴的ID,連結資源的資產通道和完整的退款。未束缚的资源也保持声明,并不会获得URI。

TypeScript 源测试成功了 38 次。固定例子09、10、12 与资源ID、资产的哈什和长度、完整比特相匹配。Python 没有时间。Python,正式构建,证据的重新发布未经验证或实施。接下来,将Generation的背景纳入起点,将提取的识别符纳入一个明确的重新发布计划。

<a id="2026-11-27--固定例の移行判定と証拠抽出"></a>
## 2026-11-27 — 固定案例转变判决和证据提取

固定 5.4.0 的例子02 添加到单一核心的完整字符返回案例中,并将例子09、10、12 添加到需要重新发行证据的情况下。兩個SDK的新API,除了轉移計劃之外,還會返回需要重新發行的Reproducibility・Generation文件的原件和識別符。输出是测试结果,可转换到试用版的可根据现有规则确定。

TypeScript 源测试成功了 38 次。例02的逆投影的完整字符一致,例09、10、12的固定ZIP识别,对文档的完整字符,未重新发行的转移拒绝确认。Python 运行时间和正式的 TypeScript 编译器不适用,Python 和正式的构建器未被验证。接下来,将从证据文件中提到的资产记录,并将其连接到重新发行程序。

<a id="2026-11-27--インストール済みsdk-cliの検証手順"></a>
## 2026-11-27 — 已安装的SDK CLI验证程序

添加 tools/check_installed_sdk_clis.mjs。从安装的npm包中组建验证OSTFP,并将Validator、Converter的原始字母和识别器和现有输出的非上文结合在不同的目录中。如果您已转移到 Python 虚拟环境,则从安装的 meta 数据中识别console_scripts,并执行相同的输入和预期值。

Node 24.19.0 的实验转换器提供的临时JS 通过 npm pack 和 npm install 推出,安装的 npm 路线的 Smook 验证成功。官方的TypeScript 5.9.3编辑器无法使用,并且在新的离线现金中不存在。Python 没有时间。正式建造、型测试、Python wheel 尚未验证。没有发送到任何分配记录。

<a id="2026-11-27--原本抽出converter-cli"></a>
## 2026-11-27 — 原始提取Converter CLI

并将 ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT 添加到两个 SDK。重新利用现有的原始提取API和Validator的输入限制,并在同一父母指南中写下临时输出后,通过硬链接的独家创建确定。保留现有输出,并在新输出成功时返回 JSON 的标识符。

Node 24.19.0 源测试 38 次成功。在 Converter 子过程中,确认了原始字符和标识符、现有输出拒绝和留字符。Validator 的固定例子04 和 Converter 的帮助也被确认。Python 添加了实施和测试,但没有运行环境。正式建造和安装的CLI未被验证。接下来,将从包装中进行验证,使两种CLI可重复。

<a id="2026-11-27--interchange保持原本の抽出と損失参照"></a>
## 2026-11-27 — Interchange 保持原始提取和损失 参见

固定版Interchange的源与损失,以及COMPLETE_MANUAL.md的Interchange第2、第5节。兩個SDK都指定了OSTFP的源 ID,並加入了原始預備宣言和連結黑客的操作,以返回原始字符。损失记录的Mapped·approximated转换点与模型参考里佐尔栏连接。被遗弃的参考将保持为历史。

TypeScript 的 38 個來源測試成功。确认了原始的完整的字符和标识符,不存在的源,无法解决的地图参考和omitted保持。Python 没有时间。Python 和正式构建尚未验证。接下来将保留原始提取物连接到Converter CLI,以保护输出先的现有文件。

<a id="2026-11-27--interchange変換記録と損失申告"></a>
## 2026-11-27 — Interchange 转换记录和损失声明

固定版 COMPLETE_MANUAL.md 的Interchange 第 5 节和 schema/ostf-interchange-1.0.schema.json 的Conversion Loss 相匹配。在SDK中,检查损失行的必需字符列、分区、重度、原文参考和在semanticSubset中表示的各个特征的响应记录。宣布存储输出的OSTFP将其资源束缚,byteIdentical的存储输出将与保存原始黑客相匹配。外部输出的实际工作测试和转换的执行在这个阶段之外。

TypeScript 源测试成功了 38 次。未登记的特性,无法解决的原材料,输出束缚缺乏,byteIdentical的黑客不一致确认。Python 没有时间。Python、正式构建和所有符合标准未被验证。接下来,我们将检查损失线的模型转换先和保存原始使用的输出操作。

<a id="2026-11-27--interchangeロケータの構文と元バイト範囲"></a>
## 2026-11-27 — Interchange 路由器的结构和前工作范围

固定版 COMPLETE_MANUAL.md 的Interchange 3 至 4 节和 schema/ostf-interchange-1.0.schema.json 的Locator 相匹配。在SDK中,检查路由器的形状、byteRange和midiEvent的十层文本、pageRegion的正规化坐标以及名称空间的字符串类型。OSTFP 可以从 OSTFP 获取的原材料的实用范围相匹配,而 stale、unresolved、conflicted 范围不会再适用于现有任务。XPath 包含的任何选择器都不会运行。

TypeScript 源测试成功了 38 次。长度零,终点,仅仅超越范围,确认保持作为钢。Python 没有时间。Python 和正式构建尚未验证。接下来,我们将查看固定版Interchange的转换记录和损失记录中的资源参考。
