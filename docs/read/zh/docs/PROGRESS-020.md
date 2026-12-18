<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-020.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-020.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-020.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-020.md)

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

[全部记录](PROGRESS.md) · 1901–2000

<a id="windowsとmacosの保存記録をlinuxで再検証する"></a>
## 在 Linux 复核 Windows 与 macOS 的记录

Windows 发布了 VST3/CLAP 捕获，该记录通过严格离线校验。Linux 同时下载两端捕获的任务仍待确认。 `5c466cd5`. **命令和标识符** `windows-tools-checkpoint`, `--expect-fixture`, `tools-checkpoint-evidence`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7884dc3a3d22f76e7d06d55ac753968a9bf56887/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7884dc3a3d22f76e7d06d55ac753968a9bf56887/docs/PROGRESS.md#windows%E3%81%A8macos%E3%81%AE%E4%BF%9D%E5%AD%98%E8%A8%98%E9%8C%B2%E3%82%92linux%E3%81%A7%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [Windows CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/job/145883959592) · [Windows CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/artifacts/15960598863)

<a id="windows-ciでvst3clapの保存とundoを照合する"></a>
## 在 Windows CI 核对 VST3、CLAP 的保存和 Undo

Visual Studio 的原生验证在本地通过，并接入 Windows 分发检查。 `d56489a9`. **命令和标识符** `actionlint`, `windows-tools-checkpoint`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c466cd5563fe6b08077de58efbef3ec70d9f3f0/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c466cd5563fe6b08077de58efbef3ec70d9f3f0/docs/PROGRESS.md#windows-ci%E3%81%A7vst3clap%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

<a id="保存の証跡を必須にして実vst3clapを照合する"></a>
## 要求 VST3 与 CLAP 提供保存证据

Windows 的严格配置通过原生音频和已保存 OSTFP 的验证。 `f9a39675`. **命令和标识符** `--require-saved-ostfp`, `tools-au-reference`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d56489a9147174b1539da89d41eca50c706ab3e4/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d56489a9147174b1539da89d41eca50c706ab3e4/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E5%BF%85%E9%A0%88%E3%81%AB%E3%81%97%E3%81%A6%E5%AE%9Fvst3clap%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

<a id="外部ホストの一覧から再起動後のプラグインを照合する"></a>
## 从宿主列表识别重启后的插件

核对 JavaScript 宿主重启后各会话的实例和产品标识。 `dabc4bac`. **命令和标识符** `list-instances`, `tools-au-reference`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9a39675ca1f4f96e3920a88c572ffde56a8a04d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9a39675ca1f4f96e3920a88c572ffde56a8a04d/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AE%E4%B8%80%E8%A6%A7%E3%81%8B%E3%82%89%E5%86%8D%E8%B5%B7%E5%8B%95%E5%BE%8C%E3%81%AE%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585316510/job/145878877954) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="外部ホスト独自のインスタンスidで保存とundoを照合する"></a>
## 用宿主自定义实例 ID 验证保存和 Undo

默认 ID 和调用者提供的 ID 都通过，调换或重复的 ID 被拒绝。 `ba23b10a`. **命令和标识符** `--instance-ids`, `check_parameter_checkpoint.py --instance-ids`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dabc4bac592da146c565b2bc77ef31acbdba04d2/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dabc4bac592da146c565b2bc77ef31acbdba04d2/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E7%8B%AC%E8%87%AA%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%82%BF%E3%83%B3%E3%82%B9id%E3%81%A7%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="スコアの表示小節番号で試聴区間を選ぶ"></a>
## 按显示的小节编号选择试听范围

CLI 与 MCP 将显示编号为零和起点偏移的情况与源小节序号核对。 `f6551427`. **命令和标识符** `--display-bar`, `timeline.barOrigin`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ba23b10ae448a07eff7678a744be84b667f3d4fa/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ba23b10ae448a07eff7678a744be84b667f3d4fa/docs/PROGRESS.md#%E3%82%B9%E3%82%B3%E3%82%A2%E3%81%AE%E8%A1%A8%E7%A4%BA%E5%B0%8F%E7%AF%80%E7%95%AA%E5%8F%B7%E3%81%A7%E8%A9%A6%E8%81%B4%E5%8C%BA%E9%96%93%E3%82%92%E9%81%B8%E3%81%B6) · [参考](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [Ubuntu CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47584219815/job/145875377731)

<a id="選んだ小節をローカルmcpでレンダーする"></a>
## 通过本地 MCP 渲染选定小节

MCP 客户端生成所选小节的 WAV，并与直接渲染结果核对。 `9b695f21`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f6551427727d4a609f8869d3430333059876bdbd/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f6551427727d4a609f8869d3430333059876bdbd/docs/PROGRESS.md#%E9%81%B8%E3%82%93%E3%81%A0%E5%B0%8F%E7%AF%80%E3%82%92%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%ABmcp%E3%81%A7%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [参考](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583775152/job/145873974365)

<a id="作曲済みcoreから選んだ小節だけを試聴する"></a>
## 试听已作曲 Core 的指定小节

示例把源小节映射为音频帧，保留音符边界，只播放选定区间。 `d506e582`. **命令和标识符** `--start-bar`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b695f21234f528366c586309effe6d2432b4b51/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b695f21234f528366c586309effe6d2432b4b51/docs/PROGRESS.md#%E4%BD%9C%E6%9B%B2%E6%B8%88%E3%81%BFcore%E3%81%8B%E3%82%89%E9%81%B8%E3%82%93%E3%81%A0%E5%B0%8F%E7%AF%80%E3%81%A0%E3%81%91%E3%82%92%E8%A9%A6%E8%81%B4%E3%81%99%E3%82%8B) · [参考](../../../MUSIC_GENERATION_ENGINE.zh.md#audition-four-composed-bars) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583355349/job/145872644453)

<a id="保存再起動の証跡をホストなしで再検証する"></a>
## 无需启动宿主即可复验保存记录

离线校验器使用捕获记录复核音频、保存和重启。 `2fd23d7c`. **命令和标识符** `--verify-evidence`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d506e582280ed02187f448f467e47f7a0df1bd7d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d506e582280ed02187f448f467e47f7a0df1bd7d/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E5%86%8D%E8%B5%B7%E5%8B%95%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AA%E3%81%97%E3%81%A7%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

<a id="外部ホストのpcmと保存の証跡を出力する"></a>
## 输出外部宿主的 PCM 与保存证据

VST3/CLAP 参考宿主导出两路 PCM 及复验所需记录。 `60acb564`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fd23d7ca3e42f6351f9c8311ad678b2e839cb31/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fd23d7ca3e42f6351f9c8311ad678b2e839cb31/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%81%AEpcm%E3%81%A8%E4%BF%9D%E5%AD%98%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E5%87%BA%E5%8A%9B%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582525454/job/145870043648)

<a id="vst3とclapの保存再起動後のpcmを照合する"></a>
## 核对 VST3 与 CLAP 保存和重启后的 PCM

Windows 外部原生验证核对了重启后的 PCM 和项目恢复。 `2467b16c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/60acb564b3cdb1bb2a994d95599d0b45135f4346/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/60acb564b3cdb1bb2a994d95599d0b45135f4346/docs/PROGRESS.md#vst3%E3%81%A8clap%E3%81%AE%E4%BF%9D%E5%AD%98%E5%86%8D%E8%B5%B7%E5%8B%95%E5%BE%8C%E3%81%AEpcm%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581993082/job/145868310582)

<a id="auv3のostfp保存を外部チェッカーに接続する"></a>
## 将 AUv3 的 OSTFP 保存接入外部校验器

Windows 适配器验证 SQLite、重试与精确 Undo。macOS 的原生 AUv3 验证待确认。 `b8b815de`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/70280710a0657051d0f1f16d79d6d46f8e79d98a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/70280710a0657051d0f1f16d79d6d46f8e79d98a/docs/PROGRESS.md#auv3%E3%81%AEostfp%E4%BF%9D%E5%AD%98%E3%82%92%E5%A4%96%E9%83%A8%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC%E3%81%AB%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

<a id="外部アダプターの保存と再起動を共通手順で照合する"></a>
## 用共同流程核对外部适配器的保存和重启

Windows 上的另一适配器执行了相同的保存校验协议。 `aa5e1ec8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b8b815de7d7e49d11e2a985698a2003c1568b5e6/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b8b815de7d7e49d11e2a985698a2003c1568b5e6/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8%E5%86%8D%E8%B5%B7%E5%8B%95%E3%82%92%E5%85%B1%E9%80%9A%E6%89%8B%E9%A0%86%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

<a id="javascript試験ホストを再起動して保存値と音声を照合する"></a>
## 重启 JavaScript 测试宿主并核对保存值与音频

JavaScript 实现保存、恢复参数，并核对重新打开后的 PCM。 `b083499c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/aa5e1ec8ee8f5e2fab830d0a66c93746775ecb9c/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/aa5e1ec8ee8f5e2fab830d0a66c93746775ecb9c/docs/PROGRESS.md#javascript%E8%A9%A6%E9%A8%93%E3%83%9B%E3%82%B9%E3%83%88%E3%82%92%E5%86%8D%E8%B5%B7%E5%8B%95%E3%81%97%E3%81%A6%E4%BF%9D%E5%AD%98%E5%80%A4%E3%81%A8%E9%9F%B3%E5%A3%B0%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

<a id="javascriptの別実装へ共通ゲイン要求を送る"></a>
## 向另一 JavaScript 宿主发送共同增益请求

独立的 JavaScript 参考实现在相同的增益约定下通过测试。 `2f40ceae`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b083499c8ca1ffae35adab572459a99703f9899e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b083499c8ca1ffae35adab572459a99703f9899e/docs/PROGRESS.md#javascript%E3%81%AE%E5%88%A5%E5%AE%9F%E8%A3%85%E3%81%B8%E5%85%B1%E9%80%9A%E3%82%B2%E3%82%A4%E3%83%B3%E8%A6%81%E6%B1%82%E3%82%92%E9%80%81%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580262620/job/145862861923)

<a id="外部ホストを指定して共通ゲイン操作を検証する"></a>
## 指定外部宿主验证共同增益操作

校验器能够启动指定宿主，并在 Windows 原生参考中验证增益变更。 `2e598308`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2f40ceae7a28cd3558dbafe0de47923713f9681a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2f40ceae7a28cd3558dbafe0de47923713f9681a/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%83%9B%E3%82%B9%E3%83%88%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%97%E3%81%A6%E5%85%B1%E9%80%9A%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="jsonパイプとmcpでundoの再送を照合する"></a>
## 核对 JSON 管道和 MCP 的 Undo 重试

两种传输均返回旧结果，无需再次确认或写入。 `45875da0`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2e5983080c8a77ce156f5394b09335185973bab5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2e5983080c8a77ce156f5394b09335185973bab5/docs/PROGRESS.md#json%E3%83%91%E3%82%A4%E3%83%97%E3%81%A8mcp%E3%81%A7undo%E3%81%AE%E5%86%8D%E9%80%81%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

<a id="別プロセスからauv3を操作し2台の音声を照合する"></a>
## 从另一进程控制 AUv3 并比较两路音频

本地管道客户端已接入 AUv3 测试装置。当时仍需在 CI 验证两路原生音频。 `a72b713d`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/45875da0c1f3c5dc9b96282693a912d8baf2fd55/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/45875da0c1f3c5dc9b96282693a912d8baf2fd55/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89auv3%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%972%E5%8F%B0%E3%81%AE%E9%9F%B3%E5%A3%B0%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

<a id="共通のゲイン操作を別プロセスから実行する"></a>
## 在另一进程执行共同增益操作

外部客户端和 Windows 原生会话通过本地管道使用同一约定。 `56681fec`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a72b713d0fcb371002332c7e41ba5b28ec60c348/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a72b713d0fcb371002332c7e41ba5b28ec60c348/docs/PROGRESS.md#%E5%85%B1%E9%80%9A%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

<a id="3形式の即時ゲイン操作を共通の手順で照合する"></a>
## 用同一流程核对三种格式的即时增益

Windows 的 VST3 与 CLAP 参考测试通过，同时记录了 macOS 的 AUv3 结果。 `023f09a6`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/56681fecedef238d25f78bd0b69de1e73ecea772/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/56681fecedef238d25f78bd0b69de1e73ecea772/docs/PROGRESS.md#3%E5%BD%A2%E5%BC%8F%E3%81%AE%E5%8D%B3%E6%99%82%E3%82%B2%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E5%85%B1%E9%80%9A%E3%81%AE%E6%89%8B%E9%A0%86%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578678462/job/145857856669)

<a id="ホストが用意したステレオ信号でランプを試聴する"></a>
## 用宿主提供的立体声试听增益斜坡

Windows 验证了宿主提供可变立体声输入时的渲染。 `a24be929`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/023f09a668af6565ea7d9f8cdb19f47024b8b613/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/023f09a668af6565ea7d9f8cdb19f47024b8b613/docs/PROGRESS.md#%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%94%A8%E6%84%8F%E3%81%97%E3%81%9F%E3%82%B9%E3%83%86%E3%83%AC%E3%82%AA%E4%BF%A1%E5%8F%B7%E3%81%A7%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E8%A9%A6%E8%81%B4%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578128849/job/145856131692)

<a id="pythonでチャンネル別のバッファーを借用する"></a>
## 在 Python 中借用分声道缓冲区

Windows 的 Python 平面缓冲区和 MCP 测试通过。 `d84983fb`. **命令和标识符** `supports_planar`, `process_planar`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a24be929f63d127d9343508b19bd68d1a57c85d5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a24be929f63d127d9343508b19bd68d1a57c85d5/docs/PROGRESS.md#python%E3%81%A7%E3%83%81%E3%83%A3%E3%83%B3%E3%83%8D%E3%83%AB%E5%88%A5%E3%81%AE%E3%83%90%E3%83%83%E3%83%95%E3%82%A1%E3%83%BC%E3%82%92%E5%80%9F%E7%94%A8%E3%81%99%E3%82%8B) · [参考](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577866860)

<a id="c-abiでチャンネル別の音声にランプを引き継ぐ"></a>
## 通过 C ABI 将斜坡延续到分声道音频

安装后的 C 客户端验证了跨块保留状态的平面缓冲区处理。 `5c27793a`. **命令和标识符** `portable_dsp_c_gain_smoother_process_planar`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d84983fb1327e7c27ec1d24e7df0e96f7b609365/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d84983fb1327e7c27ec1d24e7df0e96f7b609365/docs/PROGRESS.md#c-abi%E3%81%A7%E3%83%81%E3%83%A3%E3%83%B3%E3%83%8D%E3%83%AB%E5%88%A5%E3%81%AE%E9%9F%B3%E5%A3%B0%E3%81%AB%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90) · [参考](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577157751/job/145853017107)

<a id="pythonでportable-dspのランプを実行しmcpで回復する"></a>
## 在 Python 中处理斜坡并通过 MCP 恢复结果

Windows 验证了 Python 增益平滑器和原生 MCP 的结果恢复。 `3d610367`. **命令和标识符** `GainSmoother`, `GainEvent`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c27793a1f0e6845d20b2f4b7f9afd3533358f8e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5c27793a1f0e6845d20b2f4b7f9afd3533358f8e/docs/PROGRESS.md#python%E3%81%A7portable-dsp%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%AE%9F%E8%A1%8C%E3%81%97mcp%E3%81%A7%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [参考](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576908058/job/145852210317)

<a id="portable-dspのc-abiでランプをブロック間に引き継ぐ"></a>
## 用 C ABI 跨块保持 Portable DSP 斜坡

ABI 1 预览在调用间保留斜坡状态，并通过 Windows 测试。 `10d798f4`. **命令和标识符** `portable_dsp_c_gain_smoother`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3d610367847dfb83f1dac90d9099b6b55ef5300b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3d610367847dfb83f1dac90d9099b6b55ef5300b/docs/PROGRESS.md#portable-dsp%E3%81%AEc-abi%E3%81%A7%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E9%96%93%E3%81%AB%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%90) · [参考](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576440187/job/145850704100)

<a id="portable-dspの処理ブロック幅を変えてもランプのpcmが一致する"></a>
## 比较不同块长的斜坡 PCM

Windows 上同一 Portable DSP 渲染采用不同分块方式时结果一致。 `bffb582b`. **命令和标识符** `sdk/portable-dsp/include/portable_dsp/c_api.h`, `sdk/portable-dsp/src/c_api.cpp`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b044367028db5de17f005fdb8965c2b1b6217c20/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b044367028db5de17f005fdb8965c2b1b6217c20/docs/PROGRESS.md#portable-dsp%E3%81%AE%E5%87%A6%E7%90%86%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E5%B9%85%E3%82%92%E5%A4%89%E3%81%88%E3%81%A6%E3%82%82%E3%83%A9%E3%83%B3%E3%83%97%E3%81%AEpcm%E3%81%8C%E4%B8%80%E8%87%B4%E3%81%99%E3%82%8B) · [参考](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

<a id="portable-dspで線形ランプを処理しmcpで音声を回復する"></a>
## 处理线性斜坡并通过 MCP 恢复音频

Windows 通过独立 Portable DSP 的斜坡处理和 MCP 音频恢复测试。 `5a01c8e2`. **命令和标识符** `GainTimeline`, `GainSmoother`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bffb582b0426505769b7ce56885fa35459fecfeb/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bffb582b0426505769b7ce56885fa35459fecfeb/docs/PROGRESS.md#portable-dsp%E3%81%A7%E7%B7%9A%E5%BD%A2%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E5%87%A6%E7%90%86%E3%81%97mcp%E3%81%A7%E9%9F%B3%E5%A3%B0%E3%82%92%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [参考](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575336138/job/145847247582)

<a id="独立したportable-dspの試聴音声をmcpで回復する"></a>
## 通过 MCP 恢复独立 Portable DSP 的试听音频

Windows 通过使用 Portable DSP C ABI 的定时试听验证。 `6ebafd1c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5a01c8e211c46bbc69a81eaf19948d827426adad/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5a01c8e211c46bbc69a81eaf19948d827426adad/docs/PROGRESS.md#%E7%8B%AC%E7%AB%8B%E3%81%97%E3%81%9Fportable-dsp%E3%81%AE%E8%A9%A6%E8%81%B4%E9%9F%B3%E5%A3%B0%E3%82%92mcp%E3%81%A7%E5%9B%9E%E5%BE%A9%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

<a id="長い試聴結果をauv3の連続ブロックで生成する"></a>
## 用 AUv3 连续块生成较长试听

连续块验证已编写，macOS 原生运行待确认。 `d093e39d`. **命令和标识符** `examples/sdk/tools-editing/check_timed_audio_mcp.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3b5b4d0b2345bca85797bae8a07c767ef76ca170/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3b5b4d0b2345bca85797bae8a07c767ef76ca170/docs/PROGRESS.md#%E9%95%B7%E3%81%84%E8%A9%A6%E8%81%B4%E7%B5%90%E6%9E%9C%E3%82%92auv3%E3%81%AE%E9%80%A3%E7%B6%9A%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

<a id="レンダー完了後に失われた音声idを照会し直す"></a>
## 渲染后恢复丢失的音频 ID

Windows 客户端在取消 MCP 响应后恢复了已完成渲染的描述信息。 `d8ff842b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d093e39dc04945459b2b7c372e8982000e683810/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d093e39dc04945459b2b7c372e8982000e683810/docs/PROGRESS.md#%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E5%AE%8C%E4%BA%86%E5%BE%8C%E3%81%AB%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E9%9F%B3%E5%A3%B0id%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%97%E7%9B%B4%E3%81%99) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574012118/job/145843094818)

<a id="1件の応答に収まらない試聴pcmを分割取得する"></a>
## 分块读取超过单次响应上限的试听 PCM

Windows 验证了限定会话的分块读取；macOS 原生验证待确认。 `51bef891`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d8ff842bcf2fbdd45ff77234ac8db15be1f9044d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d8ff842bcf2fbdd45ff77234ac8db15be1f9044d/docs/PROGRESS.md#1%E4%BB%B6%E3%81%AE%E5%BF%9C%E7%AD%94%E3%81%AB%E5%8F%8E%E3%81%BE%E3%82%89%E3%81%AA%E3%81%84%E8%A9%A6%E8%81%B4pcm%E3%82%92%E5%88%86%E5%89%B2%E5%8F%96%E5%BE%97%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47573698804/job/145842095672)

<a id="外部クライアントが時間指定操作の応答を検証できるようにする"></a>
## 验证定时操作的响应模式

外部客户端对照公开模式验证了 Windows 原生适配器的响应。 `ee11b3df`. **命令和标识符** `describe`, `tools/list`, `examples/sdk/tools-editing/parameter_pipe.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d46102480f33168b3a626cf9dbc6e472d60f51a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d46102480f33168b3a626cf9dbc6e472d60f51a/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%99%82%E9%96%93%E6%8C%87%E5%AE%9A%E6%93%8D%E4%BD%9C%E3%81%AE%E5%BF%9C%E7%AD%94%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572949960/job/145839732615)

<a id="mcpのレンダー応答からpcmの並び順を読めるようにする"></a>
## 从 MCP 渲染响应读取 PCM 排列方式

Windows 验证了明确的音频元数据；当时 AUv3 原生用例待确认。 `f9b00639`. **命令和标识符** `audioFormat`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ee11b3dfd2994f4f62e72992b1daa1bd069665a2/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/ee11b3dfd2994f4f62e72992b1daa1bd069665a2/docs/PROGRESS.md#mcp%E3%81%AE%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E5%BF%9C%E7%AD%94%E3%81%8B%E3%82%89pcm%E3%81%AE%E4%B8%A6%E3%81%B3%E9%A0%86%E3%82%92%E8%AA%AD%E3%82%81%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

<a id="vst3clapのステップを別プロセスのmcpからレンダーする"></a>
## 通过另一进程的 MCP 渲染 VST3、CLAP 阶跃

原生 VST3 和 CLAP 适配器通过 MCP 客户端的阶跃渲染测试。 `0f2adc94`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9b006394efbd273a61f726985226dec6a100cd1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9b006394efbd273a61f726985226dec6a100cd1/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AEmcp%E3%81%8B%E3%82%89%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E6%99%82%E5%88%BB%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B%E6%93%8D%E4%BD%9C%E3%81%AE%E5%85%AC%E9%96%8B)

<a id="vst3clapのステップを同じ時間指定契約で再生する"></a>
## 用同一定时约定播放 VST3、CLAP 阶跃

Windows 验证了共同定时约定及仅限当前连接的授权。 `29a28c8c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0f2adc945a59022900c44309f5be16a928d19165/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0f2adc945a59022900c44309f5be16a928d19165/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97%E3%82%92%E5%90%8C%E3%81%98%E6%99%82%E9%96%93%E6%8C%87%E5%AE%9A%E5%A5%91%E7%B4%84%E3%81%A7%E5%86%8D%E7%94%9F%E3%81%99%E3%82%8B) · [参考](../../../../examples/sdk/tools-editing/check_native_automation.py)

<a id="照会したブロックを別プロセスから一度だけレンダーする"></a>
## 从另一进程将已查询块渲染一次

本地管道和 MCP 已实现单次渲染，macOS 验证待确认。 `a8738030`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/29a28c8cd7b197cfc83e26c94c1375d966d3d13a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/29a28c8cd7b197cfc83e26c94c1375d966d3d13a/docs/PROGRESS.md#%E7%85%A7%E4%BC%9A%E3%81%97%E3%81%9F%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E4%B8%80%E5%BA%A6%E3%81%A0%E3%81%91%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385)

<a id="外部のローカルクライアントが時刻指定の許可を照会する"></a>
## 从外部本地客户端查询定时权限

管道和 MCP 客户端验证了限定范围的发现；当时 macOS 原生定时验证待确认。 `09c11d4e`. **命令和标识符** `read-timed-offer`, `ostf_read_timed_offer`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a8738030535e2481fe13ceb6f0fb867f94924e77/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a8738030535e2481fe13ceb6f0fb867f94924e77/docs/PROGRESS.md#%E5%A4%96%E9%83%A8%E3%81%AE%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%81%AE%E8%A8%B1%E5%8F%AF%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263)

<a id="前のブロックから続くランプの途中に新しい操作を予約しない"></a>
## 在跨块斜坡结束前拒绝新预定

已编写跨块预定测试，待 macOS AUv3 运行。 `f5d00d3e`. **命令和标识符** `describe`, `examples/sdk/tools-editing/parameter_pipe.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/069c7cd724ffad69e7d4fce9fe84c8602a854c69/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/069c7cd724ffad69e7d4fce9fe84c8602a854c69/docs/PROGRESS.md#%E5%89%8D%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%8B%E3%82%89%E7%B6%9A%E3%81%8F%E3%83%A9%E3%83%B3%E3%83%97%E3%81%AE%E9%80%94%E4%B8%AD%E3%81%AB%E6%96%B0%E3%81%97%E3%81%84%E6%93%8D%E4%BD%9C%E3%82%92%E4%BA%88%E7%B4%84%E3%81%97%E3%81%AA%E3%81%84) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

<a id="確認中に取り消したランプ権限でレンダーを開始しない"></a>
## 确认时撤销斜坡权限便不开始渲染

模拟验证确认期间撤销权限会阻止向处理器发送操作。 `5ab84e84`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f5d00d3e5c6f3de474e392e05305618c25c13190/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f5d00d3e5c6f3de474e392e05305618c25c13190/docs/PROGRESS.md#%E7%A2%BA%E8%AA%8D%E4%B8%AD%E3%81%AB%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%9F%E3%83%A9%E3%83%B3%E3%83%97%E6%A8%A9%E9%99%90%E3%81%A7%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC%E3%82%92%E9%96%8B%E5%A7%8B%E3%81%97%E3%81%AA%E3%81%84) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465)

<a id="共通提案でオフラインの線形ランプを許可する"></a>
## 在共同提案中支持离线线性斜坡

共同草案操作已实现，macOS 原生验证待确认。 `767afabb`. **命令和标识符** `ramp-typed-plugin-parameter`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5ab84e8488670517127005d266cbb3c11c1d6a74/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/5ab84e8488670517127005d266cbb3c11c1d6a74/docs/PROGRESS.md#%E5%85%B1%E9%80%9A%E6%8F%90%E6%A1%88%E3%81%A7%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E3%81%AE%E7%B7%9A%E5%BD%A2%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E8%A8%B1%E5%8F%AF%E3%81%99%E3%82%8B) · [参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450)

<a id="同じauv3ブロックにテンポ変更前後のランプを予約する"></a>
## 在一个 AUv3 块内安排变速前后的斜坡

本地测试验证了块内在速度变化点分割斜坡。 `e9e397a3`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/94bd43433c96904582c36d6ae288f8a3af90d9b7/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/94bd43433c96904582c36d6ae288f8a3af90d9b7/docs/PROGRESS.md#%E5%90%8C%E3%81%98auv3%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AB%E3%83%86%E3%83%B3%E3%83%9D%E5%A4%89%E6%9B%B4%E5%89%8D%E5%BE%8C%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%82%92%E4%BA%88%E7%B4%84%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

<a id="テンポ変更をまたぐ線形ゲインをauv3で再生する"></a>
## 在 AUv3 播放跨速度变化的线性增益

本地验证按速度划分区段后原生斜坡的结果。 `3a06a1ed`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1948ee4065ae0af6dbb6989abfb90cb99f6e039/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1948ee4065ae0af6dbb6989abfb90cb99f6e039/docs/PROGRESS.md#%E3%83%86%E3%83%B3%E3%83%9D%E5%A4%89%E6%9B%B4%E3%82%92%E3%81%BE%E3%81%9F%E3%81%90%E7%B7%9A%E5%BD%A2%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92auv3%E3%81%A7%E5%86%8D%E7%94%9F%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873)

<a id="ostfpの線形ゲイン区間をauv3のランプへ渡す"></a>
## 将 OSTFP 的线性增益区段传给 AUv3

示例在本地将已保存线性自动化作为 AUv3 斜坡播放。 `615a9aa1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1e190696226003beef3aa263b4e6856a2a69904/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c1e190696226003beef3aa263b4e6856a2a69904/docs/PROGRESS.md#ostfp%E3%81%AE%E7%B7%9A%E5%BD%A2%E3%82%B2%E3%82%A4%E3%83%B3%E5%8C%BA%E9%96%93%E3%82%92auv3%E3%81%AE%E3%83%A9%E3%83%B3%E3%83%97%E3%81%B8%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567939033/job/145823880694)

<a id="auv3のゲインランプを2つのブロックで試す"></a>
## 在两个 AUv3 块中测试增益斜坡

已实现跨两个块边界的原生斜坡测试。 `e9ea49fc`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fd7fb705974b069f33d6aa8b21675498bdc7434e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fd7fb705974b069f33d6aa8b21675498bdc7434e/docs/PROGRESS.md#auv3%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E3%83%A9%E3%83%B3%E3%83%97%E3%82%922%E3%81%A4%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E8%A9%A6%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727) · [参考](https://developer.apple.com/documentation/audiotoolbox/auscheduleparameterblock)

<a id="auv3のブロック境界と丸め後の衝突を検証する"></a>
## 验证 AUv3 的块边界和舍入碰撞

本地测试验证块边界，并拒绝舍入后落在同一位置的两个点。 `153c25a8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/50f037d71bc5a3f35d35fad7f0cb942c172436b0/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/50f037d71bc5a3f35d35fad7f0cb942c172436b0/docs/PROGRESS.md#auv3%E3%81%AE%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E5%A2%83%E7%95%8C%E3%81%A8%E4%B8%B8%E3%82%81%E5%BE%8C%E3%81%AE%E8%A1%9D%E7%AA%81%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

<a id="auv3の時刻指定を連続する2ブロックで検証する"></a>
## 在两个连续 AUv3 块中核对定时和读回

连续块和参数读回的本地测试通过。 `909ca56a`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/de969d413eacce20d7f045943f9a3f975c441fff/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/de969d413eacce20d7f045943f9a3f975c441fff/docs/PROGRESS.md#auv3%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E9%80%A3%E7%B6%9A%E3%81%99%E3%82%8B2%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%A7%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317)

<a id="auv3の1ブロックに時刻指定の2点を渡す"></a>
## 向一个 AUv3 块提交两个定时点

同一块内两个定时变更的本地验证通过。 `aee09379`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d782465a6fbe8c69c0f01ff1f9ed90484e73de5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6d782465a6fbe8c69c0f01ff1f9ed90484e73de5/docs/PROGRESS.md#auv3%E3%81%AE1%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%AB%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%81%AE2%E7%82%B9%E3%82%92%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105)

<a id="typescript-sdkの時刻指定提案をauv3に渡す"></a>
## 将 TypeScript 定时提案传给 AUv3

本地用例验证了 TypeScript SDK 提案在 AUv3 流程中的处理。 `b850def1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/46f5e0878bf7a6fce0709a472f3527217529d780/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/46f5e0878bf7a6fce0709a472f3527217529d780/docs/PROGRESS.md#typescript-sdk%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E6%8F%90%E6%A1%88%E3%82%92auv3%E3%81%AB%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565253237/job/145815430212)

<a id="auv3の時刻指定をホストが発行したブロックへ限定する"></a>
## 将 AUv3 定时操作限制在宿主签发的块内

本地模拟验证离线阶跃只能在协商的块内使用。 `f212378e`. **命令和标识符** `automate-typed-plugin-parameter`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9dc791c73f760073afb8d791d8824e740a0d272/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f9dc791c73f760073afb8d791d8824e740a0d272/docs/PROGRESS.md#auv3%E3%81%AE%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%99%BA%E8%A1%8C%E3%81%97%E3%81%9F%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E3%81%B8%E9%99%90%E5%AE%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564884233/job/145814269214)

<a id="auv3試験用ユニットでサンプル位置を指定する"></a>
## 在 AUv3 测试单元指定样本位置

已核对从项目包计算出的样本位置；原生播放待确认。 `1256bdd3`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f4173496d18600ce95295c1ea4306f11a8b98ecf/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f4173496d18600ce95295c1ea4306f11a8b98ecf/docs/PROGRESS.md#auv3%E8%A9%A6%E9%A8%93%E7%94%A8%E3%83%A6%E3%83%8B%E3%83%83%E3%83%88%E3%81%A7%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E4%BD%8D%E7%BD%AE%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564420518/job/145812821276) · [参考](https://developer.apple.com/documentation/audiotoolbox/aueventsampletime)

<a id="auv3のmcp確定結果を接続権限で制限する"></a>
## 按 MCP 连接权限限制 AUv3 提交结果

验证了撤销访问权和重新打开项目时的新连接范围。 `db4f38a1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/8efaecc0558fb4a14bc4c9bb4194eba956a964fd/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/8efaecc0558fb4a14bc4c9bb4194eba956a964fd/docs/PROGRESS.md#auv3%E3%81%AEmcp%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E6%8E%A5%E7%B6%9A%E6%A8%A9%E9%99%90%E3%81%A7%E5%88%B6%E9%99%90%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

<a id="外部mcpクライアントからauv3の確定結果を読み直す"></a>
## 通过外部 MCP 客户端重查 AUv3 提交结果

本地模拟在取消保存响应后，成功恢复已提交的结果。 `f5e05efd`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c490654c9e9c979a550299c5cc80443a3470c94f/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c490654c9e9c979a550299c5cc80443a3470c94f/docs/PROGRESS.md#%E5%A4%96%E9%83%A8mcp%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8B%E3%82%89auv3%E3%81%AE%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E8%AA%AD%E3%81%BF%E7%9B%B4%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563661073/job/145810443670)

<a id="auv3のsqlite確定後に応答が失われた場合を検証する"></a>
## SQLite 提交后丢失响应时恢复 AUv3 结果

本地测试在持久提交后恢复回执，没有再次产生编辑效果。 `b73f7702`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9207961e0146b677e2ccc8433607d499f7f6bdae/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9207961e0146b677e2ccc8433607d499f7f6bdae/docs/PROGRESS.md#auv3%E3%81%AEsqlite%E7%A2%BA%E5%AE%9A%E5%BE%8C%E3%81%AB%E5%BF%9C%E7%AD%94%E3%81%8C%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E5%A0%B4%E5%90%88%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

<a id="auv3のapplyとundoを確定前に中断する"></a>
## 提交前中断 AUv3 的 Apply 与 Undo

验证了保存前取消及随后的重试。 `74f65d06`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6e82dcd133a8a849391935512cb4b24271d34e63/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/6e82dcd133a8a849391935512cb4b24271d34e63/docs/PROGRESS.md#auv3%E3%81%AEapply%E3%81%A8undo%E3%82%92%E7%A2%BA%E5%AE%9A%E5%89%8D%E3%81%AB%E4%B8%AD%E6%96%AD%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563000763/job/145808336589)

<a id="auv3の保存とundoをsqliteで照合する"></a>
## 用 SQLite 核对 AUv3 保存和 Undo

验证比较了 DELETE 和 WAL 模式下的保存、恢复和 Undo 后的项目字节。 `dc6a996c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/59d9d56bf2ed31082886e3cb3e7afaf62952d249/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/59d9d56bf2ed31082886e3cb3e7afaf62952d249/docs/PROGRESS.md#auv3%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8undo%E3%82%92sqlite%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562598306/job/145807082618)

<a id="ostfpのau状態素材を両sdkで差し替える"></a>
## 用两个 SDK 替换 OSTFP 的 AU 状态素材

两个 SDK 替换单个 AU 设备的保存状态时产生了相同结果。 `0fe73d14`. **命令和标识符** `au`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3963e4380ec27f2c13602d2cab60cb0ba76b6cec/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3963e4380ec27f2c13602d2cab60cb0ba76b6cec/docs/PROGRESS.md#ostfp%E3%81%AEau%E7%8A%B6%E6%85%8B%E7%B4%A0%E6%9D%90%E3%82%92%E4%B8%A1sdk%E3%81%A7%E5%B7%AE%E3%81%97%E6%9B%BF%E3%81%88%E3%82%8B) · [参考](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

<a id="auv3固有のドキュメント状態を別プロセスで復元する"></a>
## 在另一进程恢复 AUv3 文档状态

已准备在 macOS 新进程中重放原生文档状态。 `c2cc4224`. **命令和标识符** `fullStateForDocument`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/050ad8708081db49bf14677988faf08cef564197/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/050ad8708081db49bf14677988faf08cef564197/docs/PROGRESS.md#auv3%E5%9B%BA%E6%9C%89%E3%81%AE%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%8A%B6%E6%85%8B%E3%82%92%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%A7%E5%BE%A9%E5%85%83%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211) · [参考](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/fullstatefordocument)

<a id="auv3の開始ゲインをostfpに保存して読み戻す"></a>
## 在 OSTFP 保存并读回 AUv3 初始增益

存有起始增益的项目包已通过检查；当时原生重放待确认。 `737635fe`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a265bd62816cde1330f313f85c67d29143d1a51d/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a265bd62816cde1330f313f85c67d29143d1a51d/docs/PROGRESS.md#auv3%E3%81%AE%E9%96%8B%E5%A7%8B%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E3%81%A6%E8%AA%AD%E3%81%BF%E6%88%BB%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

<a id="auv3の編集とundoをオフライン音声で照合する"></a>
## 用离线音频核对 AUv3 编辑和 Undo

已编写 macOS 离线音频重放，用于核对编辑及撤销后的恢复。 `d7f958c1`. **命令和标识符** `[0.375, -0.1875, 0.09375, -0.375]`, `[0.125, -0.0625, 0.03125, -0.125]`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7b513f0f66ee342f217b15b36ae64e21a1de10ff/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/7b513f0f66ee342f217b15b36ae64e21a1de10ff/docs/PROGRESS.md#auv3%E3%81%AE%E7%B7%A8%E9%9B%86%E3%81%A8undo%E3%82%92%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E9%9F%B3%E5%A3%B0%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374) · [参考](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/renderblock)

<a id="同一のauv3を2個開いたときの編集先を検証する"></a>
## 核对两个相同 AUv3 实例中的编辑目标

本地测试确保编辑只作用于标识指定的实例。 `b69c36c5`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21b28f9088217a9255f0f488463f79231873d0b1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21b28f9088217a9255f0f488463f79231873d0b1/docs/PROGRESS.md#%E5%90%8C%E4%B8%80%E3%81%AEauv3%E3%82%922%E5%80%8B%E9%96%8B%E3%81%84%E3%81%9F%E3%81%A8%E3%81%8D%E3%81%AE%E7%B7%A8%E9%9B%86%E5%85%88%E3%82%92%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560670324/job/145800942206)

<a id="typescript-sdkの編集提案をauv3へ渡す"></a>
## 将 TypeScript SDK 编辑提案传给 AUv3

先在本地验证 TypeScript 提案，再安排原生 AUv3 检查。 `2e946df1`. **命令和标识符** `9007199254740993`, `1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/82b2813ad1305159eb63df6e0e00f2414719177b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/82b2813ad1305159eb63df6e0e00f2414719177b/docs/PROGRESS.md#typescript-sdk%E3%81%AE%E7%B7%A8%E9%9B%86%E6%8F%90%E6%A1%88%E3%82%92auv3%E3%81%B8%E6%B8%A1%E3%81%99) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

<a id="auv3のパラメーターツリーを共通カタログに接続する"></a>
## 将 AUv3 参数树接入共同目录

已准备进程内参数树测试，macOS 验证待确认。 `8aa3f99e`. **命令和标识符** `9007199254740993`, `1`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4dc4a61defc2f242f1310d968db94df337d58581/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4dc4a61defc2f242f1310d968db94df337d58581/docs/PROGRESS.md#auv3%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%83%84%E3%83%AA%E3%83%BC%E3%82%92%E5%85%B1%E9%80%9A%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%AB%E6%8E%A5%E7%B6%9A%E3%81%99%E3%82%8B) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560092243/job/145799127402)

<a id="auゲインの即時変更と時刻指定を区別する"></a>
## 区分 AU 即时增益和定时操作

本地验证接受即时变更，并拒绝未声明支持的定时操作。 `41e16d4b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fa321eed6b0291dc4ce29c3dee0038a74ecb17be/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fa321eed6b0291dc4ce29c3dee0038a74ecb17be/docs/PROGRESS.md#au%E3%82%B2%E3%82%A4%E3%83%B3%E3%81%AE%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%81%A8%E6%99%82%E5%88%BB%E6%8C%87%E5%AE%9A%E3%82%92%E5%8C%BA%E5%88%A5%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559643775/job/145797702785)

<a id="audio-unitのゲインが落ち着く位置を測る"></a>
## 测量 Audio Unit 增益稳定的位置

扩展了增益稳定性测量，等待原生执行及结果。 `542bfb15`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/558a2b5194dfc53e504d23c8429d3689f1b4b5b6/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/558a2b5194dfc53e504d23c8429d3689f1b4b5b6/docs/PROGRESS.md#audio-unit%E3%81%AE%E3%82%B2%E3%82%A4%E3%83%B3%E3%81%8C%E8%90%BD%E3%81%A1%E7%9D%80%E3%81%8F%E4%BD%8D%E7%BD%AE%E3%82%92%E6%B8%AC%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

<a id="ostfpの曲中ゲインをaudio-unitのサンプル位置へ渡す"></a>
## 将 OSTFP 曲中增益传给 Audio Unit 的样本位置

已核对保存位置到样本帧的转换；原生音频待确认。 `a4d4214e`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/15cd75bd3704a06df1953842ee99ac28544932d1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/15cd75bd3704a06df1953842ee99ac28544932d1/docs/PROGRESS.md#ostfp%E3%81%AE%E6%9B%B2%E4%B8%AD%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92audio-unit%E3%81%AE%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E4%BD%8D%E7%BD%AE%E3%81%B8%E6%B8%A1%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

<a id="auの開始ゲインをostfpで保持する"></a>
## 在 OSTFP 保留 AU 初始增益

项目包保存和重新打开已验证；原生播放测试待确认。 `f459f625`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dfef1c298db2efc201d229dedad0e922f04b97a6/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/dfef1c298db2efc201d229dedad0e922f04b97a6/docs/PROGRESS.md#au%E3%81%AE%E9%96%8B%E5%A7%8B%E3%82%B2%E3%82%A4%E3%83%B3%E3%82%92ostfp%E3%81%A7%E4%BF%9D%E6%8C%81%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

<a id="macosのaudio-unitでオフライン出力を照合する"></a>
## 核对 macOS Audio Unit 离线输出

已为 macOS CI 编写离线音频的验证流程。 `e7ed6fe5`. **命令和标识符** `[0.5, -0.25, 0.125, -0.5]`, `[0.125, -0.0625, 0.03125, -0.125]`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3aedb1e6a816e7b1187f4b4547523c23d489be03/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3aedb1e6a816e7b1187f4b4547523c23d489be03/docs/PROGRESS.md#macos%E3%81%AEaudio-unit%E3%81%A7%E3%82%AA%E3%83%95%E3%83%A9%E3%82%A4%E3%83%B3%E5%87%BA%E5%8A%9B%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

<a id="macosのaudio-unitを共通操作で検証する"></a>
## 用共同操作验证 macOS Audio Unit

AudioToolbox 参考宿主已准备好在 CI 运行原生试验。 `4e6c63e2`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/55c5407e3550c676955c1ca426307004388775a9/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/55c5407e3550c676955c1ca426307004388775a9/docs/PROGRESS.md#macos%E3%81%AEaudio-unit%E3%82%92%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%81%A7%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557529637/job/145791075705)

<a id="返信を失ったundoの確定結果を照会する"></a>
## 查询响应丢失后已提交的 Undo 结果

查询恢复了 SQLite 提交后的 Undo；保存前取消的 Undo 不产生回执。 `bded839d`. **命令和标识符** `requestId`, `projectRevision`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4e6c63e2a5ae0c0f64625a778d227f83d2ffc768/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4e6c63e2a5ae0c0f64625a778d227f83d2ffc768/docs/PROGRESS.md#%E8%BF%94%E4%BF%A1%E3%82%92%E5%A4%B1%E3%81%A3%E3%81%9Fundo%E3%81%AE%E7%A2%BA%E5%AE%9A%E7%B5%90%E6%9E%9C%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpからostfpに保存し取り消しとundoを照合する"></a>
## 经 MCP 保存 OSTFP 并核对取消与 Undo

核对了在 SQLite 提交边界之前和之后取消的效果。 `a1f44a88`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bded839d8d04e7c106540db9801461f8a89ccad8/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/bded839d8d04e7c106540db9801461f8a89ccad8/docs/PROGRESS.md#mcp%E3%81%8B%E3%82%89ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%A8undo%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpの操作をホスト指定の制御スレッドで実行する"></a>
## 在宿主指定的控制线程执行 MCP 操作

生命周期测试验证宿主保有对执行线程的控制。 `c2948f47`. **命令和标识符** `run_on_host(operation, is_cancelled)`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a1f44a888843ec72a17481daff8355a146cfc0bf/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a1f44a888843ec72a17481daff8355a146cfc0bf/docs/PROGRESS.md#mcp%E3%81%AE%E6%93%8D%E4%BD%9C%E3%82%92%E3%83%9B%E3%82%B9%E3%83%88%E6%8C%87%E5%AE%9A%E3%81%AE%E5%88%B6%E5%BE%A1%E3%82%B9%E3%83%AC%E3%83%83%E3%83%89%E3%81%A7%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpの取り消しと重複要求を照合する"></a>
## 核对 MCP 取消和重复请求

验证了 MCP 标准输入输出中的回执连续性及原生写入取消。 `0e8a8899`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c2948f47c4428375cf34a7aab8c835763ec646a3/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c2948f47c4428375cf34a7aab8c835763ec646a3/docs/PROGRESS.md#mcp%E3%81%AE%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E3%81%A8%E9%87%8D%E8%A4%87%E8%A6%81%E6%B1%82%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="mcpからvst3clapの共通操作を試す"></a>
## 通过 MCP 测试 VST3、CLAP 的共同操作

Windows 使用原生 VST3 和 CLAP 测试了可选 MCP 标准输入输出服务。 `4a80eb5a`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0e8a88992b47638a9aae54937dc07ac12eff18da/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0e8a88992b47638a9aae54937dc07ac12eff18da/docs/PROGRESS.md#mcp%E3%81%8B%E3%82%89vst3clap%E3%81%AE%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="別プロセスのクライアントが操作と入力を発見する"></a>
## 从独立进程发现操作和输入

Python 和 Node.js 客户端在调用前发现了机器可读的方法。 `04671dc7`. **命令和标识符** `describe`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4a80eb5a4712b57b17a2c55e238cc2359d3f97b1/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/4a80eb5a4712b57b17a2c55e238cc2359d3f97b1/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%AE%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%81%8C%E6%93%8D%E4%BD%9C%E3%81%A8%E5%85%A5%E5%8A%9B%E3%82%92%E7%99%BA%E8%A6%8B%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="nodejsから同じvst3clapセッションを操作する"></a>
## 从 Node.js 控制同一个 VST3、CLAP 会话

Node.js 和 Python 在同一 Windows 原生会话中完成验证。 `af5faf0b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/04671dc76ac7c812b6ee199ebc27c5adaceb0a73/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/04671dc76ac7c812b6ee199ebc27c5adaceb0a73/docs/PROGRESS.md#nodejs%E3%81%8B%E3%82%89%E5%90%8C%E3%81%98vst3clap%E3%82%BB%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E6%93%8D%E4%BD%9C%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="別プロセスから共通のプラグイン操作を試す"></a>
## 从独立进程测试通用插件操作

独立的本地 Python 进程控制了 Windows 原生宿主中的 VST3 和 CLAP。 `9b409bc2`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/af5faf0b296e77fdc5ee184ae0783dd0f9d682c4/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/af5faf0b296e77fdc5ee184ae0783dd0f9d682c4/docs/PROGRESS.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="応答が失われたパラメーター変更を照会する"></a>
## 查询响应丢失的参数变更

只读查询恢复 Apply 回执，没有再次写入。 `852643d8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b409bc2bc2c45858bfb8320acbe86e7846ecc10/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/9b409bc2bc2c45858bfb8320acbe86e7846ecc10/docs/PROGRESS.md#%E5%BF%9C%E7%AD%94%E3%81%8C%E5%A4%B1%E3%82%8F%E3%82%8C%E3%81%9F%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E5%A4%89%E6%9B%B4%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="ホストが確認する共通のパラメーター操作を試す"></a>
## 测试由宿主确认的共同参数操作

本地客户端在 Windows 原生两种格式上通过宿主确认流程。 `e6f28d6f`. **命令和标识符** `ReferenceParameterClient`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/852643d82eba0bf016e9e0f19ec6560cdfe958ea/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/852643d82eba0bf016e9e0f19ec6560cdfe958ea/docs/PROGRESS.md#%E3%83%9B%E3%82%B9%E3%83%88%E3%81%8C%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E6%93%8D%E4%BD%9C%E3%82%92%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3clapのオートメーションと保存レーンを照合する"></a>
## 核对 VST3、CLAP 自动化与保存轨道

验证了 Windows 原生操作与四种语言的指南内容。 `d360e7aa`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e6f28d6f1a3ed419851d0ed34652de6a38876024/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e6f28d6f1a3ed419851d0ed34652de6a38876024/docs/PROGRESS.md#vst3clap%E3%81%AE%E3%82%AA%E3%83%BC%E3%83%88%E3%83%A1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A8%E4%BF%9D%E5%AD%98%E3%83%AC%E3%83%BC%E3%83%B3%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3clapの真偽値と選択肢を照合する"></a>
## 核对 VST3、CLAP 的布尔值和选项

在 Windows 复核两种格式的布尔控制和选项，并核对指南。 `fda20353`. **命令和标识符** `examples/sdk/tools-editing/check_native_switch.py`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d360e7aa53833b1ca2488879307f8c5dc4978126/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d360e7aa53833b1ca2488879307f8c5dc4978126/docs/PROGRESS.md#vst3clap%E3%81%AE%E7%9C%9F%E5%81%BD%E5%80%A4%E3%81%A8%E9%81%B8%E6%8A%9E%E8%82%A2%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="ostfpに保存した実プラグイン状態の復元を照合する"></a>
## 核对从 OSTFP 恢复原生插件状态

验证了原生状态的重新打开、替换和竞争写入时的拒绝。 `69cc2739`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fda20353796fd69438276493ce2401cac53c96a5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/fda20353796fd69438276493ce2401cac53c96a5/docs/PROGRESS.md#ostfp%E3%81%AB%E4%BF%9D%E5%AD%98%E3%81%97%E3%81%9F%E5%AE%9F%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3%E7%8A%B6%E6%85%8B%E3%81%AE%E5%BE%A9%E5%85%83%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

<a id="clapとvst3の値メタデータ通知を照合する"></a>
## 核对 CLAP 与 VST3 的数值和元数据通知

原生通知和各设备独立目录查询都通过验证。 `66c7650e`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/69cc27390f9bc69addf650bf3ba34209502f48bb/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/69cc27390f9bc69addf650bf3ba34209502f48bb/docs/PROGRESS.md#clap%E3%81%A8vst3%E3%81%AE%E5%80%A4%E3%83%A1%E3%82%BF%E3%83%87%E3%83%BC%E3%82%BF%E9%80%9A%E7%9F%A5%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="最初のパラメーター編集とvst3clapの共通クライアントを照合する"></a>
## 核对首次参数编辑与 VST3、CLAP 共同客户端

首次编辑及两种格式的共同客户端流程通过。 `2fcf7e69`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/66c7650ec53f9ad4dd2956e8e9a2db2a443365a3/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/66c7650ec53f9ad4dd2956e8e9a2db2a443365a3/docs/PROGRESS.md#%E6%9C%80%E5%88%9D%E3%81%AE%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E7%B7%A8%E9%9B%86%E3%81%A8vst3clap%E3%81%AE%E5%85%B1%E9%80%9A%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit) · [参考](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="型付きカタログと提案の事前照合を再検証する"></a>
## 复核带类型目录和提案预检

再次验证目录以及应用原生变更前的预检。 `0c7e8a39`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fcf7e691dd661d3614fc4a0d36fef4da3244b8b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/2fcf7e691dd661d3614fc4a0d36fef4da3244b8b/docs/PROGRESS.md#%E5%9E%8B%E4%BB%98%E3%81%8D%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%A8%E6%8F%90%E6%A1%88%E3%81%AE%E4%BA%8B%E5%89%8D%E7%85%A7%E5%90%88%E3%82%92%E5%86%8D%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="第三者daw用の検証コマンドを参照ホストで試す"></a>
## 在参考宿主试验第三方 DAW 的验证命令

验证了参考适配器调用方式及其返回的证据。 `a52fbec8`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0c7e8a398c114a4b871eb7a72e2c1d3d0800bfe7/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/0c7e8a398c114a4b871eb7a72e2c1d3d0800bfe7/docs/PROGRESS.md#%E7%AC%AC%E4%B8%89%E8%80%85daw%E7%94%A8%E3%81%AE%E6%A4%9C%E8%A8%BC%E3%82%B3%E3%83%9E%E3%83%B3%E3%83%89%E3%82%92%E5%8F%82%E7%85%A7%E3%83%9B%E3%82%B9%E3%83%88%E3%81%A7%E8%A9%A6%E3%81%99) · [参考](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

<a id="walの保存再試行と同じ操作idの競合を確認する"></a>
## 核对 WAL 保存重试和重复操作 ID 冲突

验证了原生重试、精确 Undo 以及相同 ID 下不兼容操作的拒绝。 `cd8d579a`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a52fbec80b46eed538646f9ff2540a1fd3d0ea1b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/a52fbec80b46eed538646f9ff2540a1fd3d0ea1b/docs/PROGRESS.md#wal%E3%81%AE%E4%BF%9D%E5%AD%98%E5%86%8D%E8%A9%A6%E8%A1%8C%E3%81%A8%E5%90%8C%E3%81%98%E6%93%8D%E4%BD%9Cid%E3%81%AE%E7%AB%B6%E5%90%88%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#recover-a-wal-save-after-rollback-and-retry)

<a id="walの通知順序とproject-syncの権限切り替えを説明する"></a>
## 说明 WAL 通知顺序和 Project Sync 权限切换

各语言版补充了通知顺序和授权范围切换。 `b0302caa`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/cd8d579a8fa9ea775b657c9273175eaec0ed068e/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/cd8d579a8fa9ea775b657c9273175eaec0ed068e/docs/PROGRESS.md#wal%E3%81%AE%E9%80%9A%E7%9F%A5%E9%A0%86%E5%BA%8F%E3%81%A8project-sync%E3%81%AE%E6%A8%A9%E9%99%90%E5%88%87%E3%82%8A%E6%9B%BF%E3%81%88%E3%82%92%E8%AA%AC%E6%98%8E%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [参考](../examples/sdk/tools-editing/README.md#apply-an-edit-after-changing-project-sync-grants)

<a id="保存応答の回収とsqliteの読み取りを照合する"></a>
## 核对保存回执恢复和 SQLite 读取

验证了保存回执恢复及另一 SQLite 连接中的修订可见性。 `1cebf608`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b0302caa60897640ab58bdbccf49f24d57fbb867/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b0302caa60897640ab58bdbccf49f24d57fbb867/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E5%BF%9C%E7%AD%94%E3%81%AE%E5%9B%9E%E5%8F%8E%E3%81%A8sqlite%E3%81%AE%E8%AA%AD%E3%81%BF%E5%8F%96%E3%82%8A%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [参考](../examples/sdk/tools-editing/README.md#verify-sqlite-save-and-read-isolation)

<a id="vst3のundo後の通知と別プロセスからの再読込を確認する"></a>
## 核对 VST3 撤销通知及另一进程的重新打开

验证了 Undo、Redo 后延迟通知和另一进程重新打开。 `758197d4`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1cebf6084f833bc025885f310e0f987caad9e683/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1cebf6084f833bc025885f310e0f987caad9e683/docs/PROGRESS.md#vst3%E3%81%AEundo%E5%BE%8C%E3%81%AE%E9%80%9A%E7%9F%A5%E3%81%A8%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E3%81%AE%E5%86%8D%E8%AA%AD%E8%BE%BC%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo) · [参考](../examples/sdk/tools-editing/README.md#open-the-saved-velocity-edit-in-a-new-process)

<a id="実vst3で保存再読込購読権限を照合する"></a>
## 用原生 VST3 核对保存、重新打开和订阅权限

验证了含 Score 和音频的已保存项目重放，并核对指南链接。 `e54a18f9`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/758197d46a3a9912130b8761f2511b7e1891607f/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/758197d46a3a9912130b8761f2511b7e1891607f/docs/PROGRESS.md#%E5%AE%9Fvst3%E3%81%A7%E4%BF%9D%E5%AD%98%E5%86%8D%E8%AA%AD%E8%BE%BC%E8%B3%BC%E8%AA%AD%E6%A8%A9%E9%99%90%E3%82%92%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="スコア編集の両sdk比較と背景和声の同期を確認する"></a>
## 比较两个 SDK 的 Score 编辑和后台和声同步

验证了可移植与原生 Score 编辑，以及后台和声更新。 `f1e96e3b`. **命令和标识符** `lite.note.2.1`, `sync.scale`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e54a18f935ba7c8103808ff42bf10c778353f953/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/e54a18f935ba7c8103808ff42bf10c778353f953/docs/PROGRESS.md#%E3%82%B9%E3%82%B3%E3%82%A2%E7%B7%A8%E9%9B%86%E3%81%AE%E4%B8%A1sdk%E6%AF%94%E8%BC%83%E3%81%A8%E8%83%8C%E6%99%AF%E5%92%8C%E5%A3%B0%E3%81%AE%E5%90%8C%E6%9C%9F%E3%82%92%E7%A2%BA%E8%AA%8D%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="vst3の保存編集提案とproject-syncを一度に検証する"></a>
## 联合验证 VST3 保存提案和 Project Sync

联合测试同时核对原生保存编辑提案和 Project Sync。 `710ca34b`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f1e96e3bee33228e870e24dd41cf23e07162a202/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/f1e96e3bee33228e870e24dd41cf23e07162a202/docs/PROGRESS.md#vst3%E3%81%AE%E4%BF%9D%E5%AD%98%E7%B7%A8%E9%9B%86%E6%8F%90%E6%A1%88%E3%81%A8project-sync%E3%82%92%E4%B8%80%E5%BA%A6%E3%81%AB%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存済みオートメーション点の変更挿入削除を4言語で照合する"></a>
## 以四种语言核对保存自动化点的修改、插入和删除

更新四种语言的指南，并重放三种改动的原生测试。 `eb04c623`. **命令和标识符** `OSTF_VST3_AUTOMATION_FIXTURE`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/710ca34b68e73b36754b827d364f54844a9f7737/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/710ca34b68e73b36754b827d364f54844a9f7737/docs/PROGRESS.md#%E4%BF%9D%E5%AD%98%E6%B8%88%E3%81%BF%E3%82%AA%E3%83%BC%E3%83%88%E3%83%A1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%82%B9%E3%81%AE%E5%A4%89%E6%9B%B4%E6%8C%BF%E5%85%A5%E5%89%8A%E9%99%A4%E3%82%924%E8%A8%80%E8%AA%9E%E3%81%A7%E7%85%A7%E5%90%88%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="型付きパラメーターの保存undoと再読込の手順を再生成する"></a>
## 重新生成带类型参数的保存、Undo 和重新打开流程

重新生成带类型保存、共享 OSTFP 检查点和从外部重新打开的章节。 `99aa1b89`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/eb04c623ffc8093384b161434d3bb1169a7fbd9a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/eb04c623ffc8093384b161434d3bb1169a7fbd9a/docs/PROGRESS.md#%E5%9E%8B%E4%BB%98%E3%81%8D%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%81%AE%E4%BF%9D%E5%AD%98undo%E3%81%A8%E5%86%8D%E8%AA%AD%E8%BE%BC%E3%81%AE%E6%89%8B%E9%A0%86%E3%82%92%E5%86%8D%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="外部dawの同期記録の書き方を翻訳データに登録する"></a>
## 补齐外部 DAW 同步记录流程的译文

核对了面向外部 DAW 的同步捕获说明能以四种语言重新生成。 `b1999626`. **命令和标识符** `tools/reader_text.json`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/99aa1b8959eb554b3ce7c0566270de1bb7783be5/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/99aa1b8959eb554b3ce7c0566270de1bb7783be5/docs/PROGRESS.md#%E5%A4%96%E9%83%A8daw%E3%81%AE%E5%90%8C%E6%9C%9F%E8%A8%98%E9%8C%B2%E3%81%AE%E6%9B%B8%E3%81%8D%E6%96%B9%E3%82%92%E7%BF%BB%E8%A8%B3%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="ostf-toolsの保存と外部dawの同期手順を4言語でそろえる"></a>
## 同步 OSTF Tools 保存与外部 DAW 同步指南的四种语言版

四种语言的指南已对齐，原生保存编辑测试再次运行。 `1a774631`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b19996265d32008477d8b9356399ae4c1b6eb30c/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/b19996265d32008477d8b9356399ae4c1b6eb30c/docs/PROGRESS.md#ostf-tools%E3%81%AE%E4%BF%9D%E5%AD%98%E3%81%A8%E5%A4%96%E9%83%A8daw%E3%81%AE%E5%90%8C%E6%9C%9F%E6%89%8B%E9%A0%86%E3%82%924%E8%A8%80%E8%AA%9E%E3%81%A7%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B) · [参考](../examples/sdk/tools-editing/README.md#saved-typed-parameter) · [CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544920129)

<a id="配布sdkの68拍子試験とportable-dspガイドをそろえる"></a>
## 对齐分发 SDK 的 6/8 测试与 Portable DSP 指南

修复 6/8 测试文件准备流程，并核对 Portable DSP 指南中的代码。 `64b2d1b4`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1a77463156fbd6f612abd4615ce06f74f0c9893a/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/1a77463156fbd6f612abd4615ce06f74f0c9893a/docs/PROGRESS.md#%E9%85%8D%E5%B8%83sdk%E3%81%AE68%E6%8B%8D%E5%AD%90%E8%A9%A6%E9%A8%93%E3%81%A8portable-dsp%E3%82%AC%E3%82%A4%E3%83%89%E3%82%92%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B) · [Ubuntu CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544105724/job/145748722760) · [参考](../sdk/portable-dsp/README.md#streaming-dc-block)

<a id="ubuntuで24ビットwavの取り込みを照合し配布検証の停止箇所を修正する"></a>
## 在 Ubuntu 核对 24 位 WAV 导入并处理分发失败

Ubuntu 的 WAV 验证通过，分发检查中出现的问题已在本地修正。 `3ea4320c`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/64b2d1b45f10e271e2bc2672aa146bb295f0aa4b/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/64b2d1b45f10e271e2bc2672aa146bb295f0aa4b/docs/PROGRESS.md#ubuntu%E3%81%A724%E3%83%93%E3%83%83%E3%83%88wav%E3%81%AE%E5%8F%96%E3%82%8A%E8%BE%BC%E3%81%BF%E3%82%92%E7%85%A7%E5%90%88%E3%81%97%E9%85%8D%E5%B8%83%E6%A4%9C%E8%A8%BC%E3%81%AE%E5%81%9C%E6%AD%A2%E7%AE%87%E6%89%80%E3%82%92%E4%BF%AE%E6%AD%A3%E3%81%99%E3%82%8B) · [Ubuntu CI 结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

<a id="32ビット幅に格納された24ビットpcmを取り込む"></a>
## 导入 32 位容器中的 24 位 PCM

Windows 将检查和提取与 3 字节 PCM24 对照，并验证了有符号样本和填充。 `c9e6b453`. **命令和标识符** `sourceContainerBits`, `sampleBits`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3ea4320c2e84d4c47e7ab2f26243e6473773ec26/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/3ea4320c2e84d4c47e7ab2f26243e6473773ec26/docs/PROGRESS.md#32%E3%83%93%E3%83%83%E3%83%88%E5%B9%85%E3%81%AB%E6%A0%BC%E7%B4%8D%E3%81%95%E3%82%8C%E3%81%9F24%E3%83%93%E3%83%83%E3%83%88pcm%E3%82%92%E5%8F%96%E3%82%8A%E8%BE%BC%E3%82%80) · [参考](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="wave_format_extensibleのpcmを読み取る"></a>
## 读取 WAVE_FORMAT_EXTENSIBLE PCM

Windows CLI 核对经典和可扩展格式，MCP 验证了可扩展格式的单声道 PCM24。 `cab41422`. [英文详细验证记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c9e6b45376e52fecd9a7b5d5e3fc4473c9562223/STATUS.json#L2) · [日文原始记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/c9e6b45376e52fecd9a7b5d5e3fc4473c9562223/docs/PROGRESS.md#wave_format_extensible%E3%81%AEpcm%E3%82%92%E8%AA%AD%E3%81%BF%E5%8F%96%E3%82%8B) · [参考](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)
