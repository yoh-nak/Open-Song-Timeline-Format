<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-033.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-033.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-033.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-033.md)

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

[全部记录](PROGRESS.md) · 3201–3300

<a id="保存済みゲインの変化点とフィルターディレイの処理順を検証"></a>
## 验证保存的增益变化与滤波、延迟的处理次序

测试将 Production Session 增益变化转为采样位置，并通过 C ABI 执行平均滤波和延迟。48 kHz 与 96 kHz 的 PCM 在四种块划分下完全一致，包含速度变化与末尾四帧。交换增益和滤波的次序会改变帧 4，检查也拒绝更改了设备次序的资料。 [数值测试与复核步骤](SDK_ADOPTION.md#render-saved-gain-steps-before-a-filter-and-delay)

<a id="代替レンダーのdaw検証を適合試験に追加"></a>
## 在验收矩阵加入保留渲染的 DAW 验证

验收矩阵保存 REAPER 和 Transit 的扫描、已保存工程及导出，可在无需启动 DAW 的情况下重新验证。数值渲染和 DAW 重开结果分别记录。移动资料后，检查器也拒绝了对素材起始偏移、混音器增益和复制音频的替换。 [复核验收矩阵](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="エフェクトが見つからないdawへ代替レンダーを引き継ぐ"></a>
## 向缺少已保存效果器的 DAW 交接保留渲染

接收示例依据效果器扫描清单选择经增益、平均滤波与延迟处理的音频。REAPER 与 Transit 保存和重开工程，核验了速度变化前后的 30,000 帧波形及位置。原效果器设置保留于 OSTFP。 [复核保留渲染](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="凍結済みostfpのプリポストフェーダーセンドを引き継ぐ"></a>
## 从冻结的 OSTFP 交接推子前与推子后发送

接收计划现包含冻结乐谱轨道的发送。检查器核对了 REAPER 和 Transit 保存的抽头，并将输出 PCM 与通过原生分轨和保留 WAV 计算的混音比较。即使更新观察报告中的工程摘要，交换抽头后的存档也会被拒绝。 [复核发送设置](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結済みostfpからバスとゲインを引き継ぐ"></a>
## 从冻结的 OSTFP 交接总线与增益

接收计划加入了 Production Session 的总线和通道增益。REAPER 与 Transit 将 CLAP 乐器经总线送至主输出，并将保留的 WAV 直接送至主输出。重开后，各 DAW 的 PCM 与原始渲染相同。更改的路由、过期审核及不支持的声像被拒绝，原始 OSTFP 和已有 ZIP 均保留。 [复核总线和增益](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="同じ複数トラックostfpを2つのdawで再現"></a>
## 在两款 DAW 中复现同一个多轨 OSTFP

Transit 从同一冻结 OSTFP 选择原生乐器状态和保留的 WAV，然后保存并重开工程。与 REAPER 比较，全部 10,240 帧相差至多一个 PCM24 量化单位。检查器拒绝了六项对保存的音符、输出路由、复制音频或渲染结果的替换。 [两款 DAW 的复核步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="公開済みsdk-10と開発版のostfp試験を分ける"></a>
## 分别测试发布版 SDK 1.0 和开发版的 OSTFP

已发布的 Python 和 JavaScript SDK 1.0.0 验证了旧版迁移、原样保留、保留音频、可选预设校验和缺少必需预设时的拒绝。开发版另行验证预检、授权后重开和外部音频放置。 [使用发布版 SDK 验证](SDK_ADOPTION.md#check-the-published-sdk-10-ostfp-reader)

<a id="複数トラックの引き継ぎを保存済み資料から再検証"></a>
## 用保存的资料复核多轨交接

符合性测试检查路径选择与已保存的 DAW 工程。无需启动 DAW 即可比较两次 PCM 渲染，并拒绝了六项对选定状态、WAV、输出路由或渲染音频的替换。 [交接复核步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="複数トラックのネイティブ音源と代替音声を同時に引き継ぐ"></a>
## 同时交接多条原生乐器与备用音频轨道

接收示例从冻结的 OSTFP 为每条轨道选定路径。REAPER 中一轨使用原生乐器，另一轨使用保留的 WAV。首次渲染和重新打开后的渲染在全部 10,240 个 PCM 帧上都与已验证分轨的总和一致。缺少可选预设时报告了它的位置。缺少必需预设的对照被拒绝，并保留了已有输出。 [多轨接收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保存済みostfpを受信アダプターで直接開く"></a>
## 在接收适配器中直接打开已保存的 OSTFP

接收端可以依据已冻结的 OSTFP、审核过的回执和接收清单提取备用 WAV 或保存的乐器状态。在 REAPER 中，使用 OSTFP 中的音符位置和状态构建了一个新的原生测试会话。备用路径的初次、重开后与原生路径的全部 10,240 帧一致，原始 OSTFP 得以保留。 [直接打开的步骤](SDK_ADOPTION.md#open-the-frozen-audition-directly-from-ostfp)

<a id="別メーカーのdawでもostfpの代替経路を検証"></a>
## 在第二款 DAW 中验证 OSTFP 的备用路径

REAPER 的隔离 CLAP 扫描实现了与 Transit 相同的路径选择。缺少乐器时，初次渲染和另起进程重新打开后的渲染均与保留音频的全部 10,240 帧一致。存在乐器时恢复了保存的状态，原生输出与同一 DAW 之前的试听完全一致。 [两款宿主的验证范围](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="ostfpの代替経路の選択を適合試験で再検証"></a>
## 在采用测试矩阵中复核 OSTFP 备用路径的选择

采用测试矩阵保留了接收宿主的扫描清单、保存的项目、提取的乐器状态和三份音频导出。将矩阵移至其他位置后，无需运行 DAW，即可复核首次备用选择、重开后的备用选择和恢复后的原生选择。能力查询将接收适配器的选择标记为已验证，将 DAW 原生 OSTFP 选择标记为尚未验证。 [复核步骤](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="受信ホストの検出結果でostfpの代替レンダーを選択"></a>
## 根据接收宿主的扫描选择 OSTFP 备用渲染

参考适配器将 DAW 的 CLAP 扫描与 OSTFP 中验证的格式及稳定 ID 比较。乐器缺失时选择备用 WAV，另起进程重新打开前后的 10,240 帧 PCM24 完全一致。乐器存在时，在已有的原生测试会话中恢复保存的状态，无需生成备用 WAV。不同格式的清单被拒绝，原始 OSTFP 和已有 WAV 得以保留。 [使用发现结果的步骤](SDK_ADOPTION.md#select-the-retained-audition-from-a-receiver-scan)

<a id="収録pcmの差をデバイス位置と同じ時刻軸で照合"></a>
## 在设备时钟上定位采集 PCM 的差异

WASAPI 进程回环记录了各数据包的时间戳和复制帧位置。在 48 kHz 的暂停提交对照中，首个 PCM 差异的估计 QPC 时间落在暂停期间，前后硬件位置是设备第 37,920 帧和第 41,760 帧。正常播放比较通过，数据包记录不完整的对照被拒绝。 [时钟比对步骤](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="デバイス位置とプロセスループバックを同じ実行で測定"></a>
## 在同一次运行中测量设备位置和进程回环

WASAPI 参考宿主在 48 kHz 下，对正常播放和故意暂停提交的两次运行各测量了 250 次设备位置。正常采集与 96,000 帧的测试信号相同。对照中的设备位置在暂停期间仍然推进，但采集 PCM 从标记信号第 33,123 帧开始出现差异。采集数据包没有不连续标志或时间戳错误。 [测量与复核步骤](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="ホストのマスター出力とプロセス収録の連続性を検証"></a>
## 检查从宿主主输出到进程回环的连续性

在 11 份 Windows 48 kHz 采集中，将主输出的 144,000 帧与 WASAPI 进程回环进行比较。7 份的整个区间 PCM 完全一致，1 份缺少开头的 1,280 帧。3 份故意暂停采集的对照分别报告了帧缺失和恢复采集后的 PCM 差异。物理输出和整个宿主的时限尚未验证。 [连续性检查步骤](SDK_ADOPTION.md#check-master-window-continuity)

<a id="サイドチェインの処理時間をホストのコールバック周期と照合"></a>
## 将侧链处理耗时与宿主回调周期比较

重新验证了 48 kHz 的实际宿主采集，按宿主回调汇总 DSP 调用耗时。Transit 的五次 480 帧回调和 REAPER 的两次 1024 帧回调均在周期内。部分观测的回调单独计数。只增加记录耗时的对照比父回调周期长 1 纳秒，虽然 PCM 匹配，检查仍然失败。整个宿主及音频设备的时限尚未验证。 [试验步骤](SDK_ADOPTION.md#compare-actual-processor-spans-during-daw-playback)

<a id="float32の書き出しをpcm24の検査音声と照合"></a>
## 用 PCM24 测试音频核对 Float32 导出

通用重开检查器核对了两条路径在重开前后的 44.1 kHz WAV。一路是 Studio Pro 的直接导入 VST3，另一路是 Transit 经 MIDI 桥接的 CLAP。Float32 数值能精确表示为 PCM24 时，检查器会比较起音位置与采样值。换算后全部 196,000 个立体声帧相同。Studio Pro 测试会话只提供 44.1 kHz，所以 48 kHz 的直接导入 VST3 路径之间的比较仍未验证。 [重现检查的命令](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="2つ目のdawでは最初のvst3発音がフレーム0"></a>
## 第二款 DAW 的首个 VST3 起音位于第 0 帧

在 Windows x64 的 Fender Studio Pro 8.0.0.110141 中，为导入的两轨分配了测试 VST3 乐器。44.1 kHz 的初次导出和同一进程中重新打开后的导出，196,000 帧立体声 Float32 均逐字节一致。两声道首个脉冲均在第 0 帧，全部 16 个起音位置与制谱 MIDI 推算结果一致。分配乐器前后的音符数据逐字节相同。 [VST3 测量步骤](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3の先頭発音差をホスト入力で確認"></a>
## 在宿主输入处定位 VST3 起始发音差异

采集了 Transit 0.7.6 发送给 VST3 测试乐器的事件。两声道的首个 Note On 都到达项目第 0 帧对应音频块内的偏移 1。乐器接收的全部 16 个音符的位置与 PCM 一致。初次保存和重新打开后均可复现，启用跟踪没有改变 PCM。 [VST3 输入跟踪](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3検査音源を追加し先頭の1フレーム差を測定"></a>
## 添加 VST3 测试乐器并测量起始处的一帧差异

在 Windows x64 上构建左右两款 VST3 测试乐器，并使用参考宿主在 44.1 和 48 kHz 下验证块首和块内起音位置。在 Transit 0.7.6 中用 VST3 渲染相同的直接导入项目时，与 CLAP 相比，两轨均只有首个起音延后一帧。其余 14 个起音和第 2 帧起的 PCM 一致。重新打开后差异仍然存在，并被起音精确校验拒绝。 [测试乐器和结果](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="dawprojectの直接取り込み後に音声を照合"></a>
## 验证直接导入 DAWproject 后的音频

在 Windows x64 的 Transit 0.7.6 中，为直接导入的两轨分配了测试 CLAP 乐器。原生文件初次保存和在另一进程中重新打开后的 16 个音符及 48 kHz 立体声 PCM24 的全部 213,333 帧均一致。全部起音位置与制谱应用的 MIDI 一致。验证程序拒绝了延迟一帧的 WAV。 [直接导入和音频验证范围](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="dawprojectの再読込記録を再照合できるようにした"></a>
## 复核 DAWproject 重新打开后的观察记录

将两款 DAW 的观察记录从 480 和 960 PPQ 精确换算后，与预览和独立 MIDI 进行比对。移动采用测试矩阵后，78 个文件通过验证。即使更新清单中的文件哈希，最后一个大提琴音符的结束位置被改动后仍会被拒绝。采集时需要各自的 DAW，无需启动 DAW 即可复核已保存的记录。 [复核步骤](../examples/sdk/musicxml-playback/README.md#replay-saved-observations)

<a id="同じdawprojectを2つのdawで保存再読込"></a>
## 在两款 DAW 中保存并重新打开同一 DAWproject

在 Windows x64 上，Fender Studio Pro 8.0.0.110141 直接打开了 Transit 0.7.6 使用的同一份 DAWproject。保存为原生文件后将其关闭，在同一进程中重新打开并另存一份。两款 DAW 的初次保存和重新打开后的结果一致，包括两轨 16 个音符的音高、起止位置、力度、108 BPM 和 1/4 拍。制谱应用导出的 MIDI 的音高和起音位置也一致。对照程序检测到观察副本中最后一个大提琴音符的变化。乐器未分配，音频渲染尚未测量。 [DAWproject 交接步骤](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="反復後の2トラックをdawprojectで引き継ぐ"></a>
## 用 DAWproject 交接反复展开后的两条轨道

将有限 Visit 计划展开，作为按拍定位的两条 MIDI 轨道导出到 DAWproject。Windows x64 上的 Transit 0.7.6 导入文件，并在另一进程重新打开已保存的项目。16 个音符的音高、起止位置、108 BPM 和 1/4 拍号均一致。导出前的预览列出省略项。导出器会拒绝已被修改的预览和覆盖现有文件的尝试。 [DAWproject 交接步骤](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="441-khzの反復レンダーと2レートの証拠を検証"></a>
## 验证 44.1 kHz 的反复渲染并保留两种采样率的证据

在 Windows x64 上，REAPER 7.86 和 Transit 0.7.6 保存了同样的 16 个音符。44.1 kHz 下，保存前和重开后的四次捕获在全部 196,000 帧上 PCM 一致。48 kHz 的报告逐字节复现，冒充 44.1 kHz 的其他采样率捕获也被拒绝。采用验证矩阵保留两种采样率的原生项目、音符和 WAV，可在无需启动 DAW 的情况下复验。 [捕获结果核对步骤](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2つのdawで反復のノートとレンダーを照合"></a>
## 在两个 DAW 中核对反复音符及渲染结果

Windows x64 上的 Transit 0.7.6 导入了同一个 OSTFP 展开所得的 16 个音符，并在另一进程重新打开所保存的会话。包括 REAPER 7.86 的两次捕获在内，四次 48 kHz 离线渲染的 213,333 帧 PCM 完全一致。比较拒绝了左右声道混合的对照结果。验证工具新增了比较两个 DAW 捕获结果的选项。 [捕获结果核对步骤](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="複数パートの反復をdawの保存再読込で照合"></a>
## 在 DAW 保存并重开后核对多声部反复

在 Windows x64 的 REAPER 7.86 中，将 OSTFP 展开反复后的音符导入两个轨道。在另一进程重新打开项目后，16 个音符的音高及起止 tick 仍然一致。48 kHz 测试音频的 213,333 帧 PCM 完全一致。对照试验修改了大提琴的最后一个音符，音符检查和音频检查分别发现了差异。 [捕获结果核对步骤](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2パートの反復を楽譜アプリのmidiと照合"></a>
## 用制谱应用的 MIDI 核对双声部反复

MuseScore Studio 4.7.8 导出中，钢琴与大提琴共 16 个音符的起音位置和音高与两个 SDK 的反复计划一致。删除大提琴的反复标记或将反复起点提前一个小节后，两个 SDK 均报告 P2 不一致。测试素材保留原始导出和实测值。 [双声部测试素材](../examples/sdk/musicxml-playback/README.md#notation-multipart-export)

<a id="楽譜アプリが書き出したmusicxmlで変換を検証"></a>
## 用制谱应用导出的 MusicXML 验证转换

在 Windows x64 上，用 MuseScore Studio 4.7.8 导出测试乐谱。Python 和 Node.js 检查原文件，确认速度为 108 BPM，共演奏八个小节。两者均报告节拍器的位置和两个反复结尾的格式，并在确认省略之前不生成候选结果。测试素材保留未经修改的导出 XML。 [原始导出文件和复现步骤](../examples/sdk/musicxml-playback/README.md#notation-app-export)

<a id="標準のmusicxml宣言付きでテンポと反復を取り込む"></a>
## 导入带标准 MusicXML 声明的速度和反复

Python 和 Node.js 的开发版在导入速度和反复时跳过 MusicXML 4.0 Partwise 的标准声明。有无声明生成的数据相同，预览会记录包含声明的原文件哈希。删除声明后再次应用、替换外部 DTD 或定义自有实体均会被拒绝。下一项验证将比较制谱应用实际导出的文件。 [输入条件与复现步骤](../examples/sdk/musicxml-playback/README.md)

<a id="実装プロファイルの申告と音源の測定結果を照合"></a>
## 查询在同一份 JSON 中返回 Implementation Profile 中声明的操作以及验收矩阵中的观测。即使示例声明独立 DAW 可传递 UMP，关联的录制结果仍显示未传递。备用音频示例关联了已核验的观测。同一报告中的其他操作与过期摘要均无法通过关联检查。

比较 Implementation Profile 声明和音源观测

<a id="音源の対応状況を操作別の証跡から照会"></a>
## 查询分别提供 SDK 的 MIDI 1.0 消息准备、MPE 传递、MIDI 2.0 文件重开和回调传递，以及保留音频输出的结果。移动 Windows x64 的组合矩阵后核验了 148 个文件。即使重新生成文件清单，将独立宿主的 UMP 未传递记录改为成功仍被拒绝。

按操作查询音源适配证据

<a id="2つのdawでライブ代替音声の収録を照合"></a>
## 核对两个 DAW 的实时备用音频录制

CLAP 测试模块在 Transit 0.7.6 的空音频实时引擎中使用相同的音色状态和 PCM。在 48 kHz 下录制了 60 次回调。恢复、在新进程重新打开以及禁止恢复的三份 Float32 录制均与 REAPER 对应结果逐字节一致。验收矩阵保留六份录制和已核验的 OSTFP，无需启动 DAW 即可复核。

<a id="独立dawのライブ再生で代替pcmから音源へ復帰"></a>
## Windows x64 上的 REAPER 7.86 使用 WASAPI 运行预加载已核验状态和 PCM 的 CLAP 测试模块。报告的块大小为 144 帧，录制了 214 次回调，并在两个边界处分割了音频块。输出依次为备用 PCM、静音和恢复的音源。重新打开工程后录制的 Float32 完全一致。禁止恢复的对照在最后一个周期保持静音，向过期周期注入非零采样的录制结果被拒绝。

在独立 DAW 实时播放中从保留 PCM 恢复原生音源

<a id="同じ代替pcmで参照ホストのコールバック切り替えを検証"></a>
## 使用同一份备用 PCM 核验参考宿主的回调切换

处理前从 OSTFP 加载了已核验的音色状态和 PCM。在 Windows x64 的 CLAP 参考宿主中，准备延迟期间 PCM 完全一致，两个候选都过期时输出静音，原生音源恢复后的误差不超过一个 PCM24 量化单位。使用 257 帧和 509 帧测量了 185 次回调，未观测到共享 Debug CRT 分配或进程 I/O。独立 DAW 实时切换尚未验证。

<a id="代替音声の引き継ぎを2つのsdkで再検証"></a>
## 使用两种 SDK 复核保留音频交接

JavaScript SDK 1.0 核对了原始音色映射和试听乐谱，并逐字节重现了 Python 生成的 OSTFP 冻结包。缺少音源时，DAW 重新打开前后的 PCM 均与 OSTFP 绑定的素材一致。验收矩阵保存了录制结果，移动后核验了 98 个文件。即使重新生成文件清单，也拒绝了对重新打开后的 PCM 所做的单字节改动。

<a id="音源がないdawに検証済みの代替音声を引き継ぐ"></a>
## 将两个宿主已核验的试听保存为 OSTFP 冻结草案，并绑定到原始 Visit 和音色状态。WAV 缺失或被修改、状态被修改以及未审核的凭据均被拒绝。Windows x64 上的 Transit 0.7.6 在缺少音源的情况下导入 WAV，保存并重新打开前后的全部 10240 帧 PCM24 均与源音频一致。解冻也保留了原始音源状态和 WAV。

将在两个宿主中核对过的试听结果保存为 OSTFP 冻结草案，并绑定原始 Visit 与音色状态。检查拒绝缺少或修改后的 WAV、变更后的状态和未经批准的验证记录。Windows x64 上的 Transit 0.7.6 在音源不可用时导入 WAV，保存和重开前后，10240 帧 PCM24 均与原音频完全一致。解冻后保留了原始音色状态和 WAV。

<a id="2つのdawで同じ音色状態と書き出しを照合"></a>
## 在两个 DAW 中核对相同的音色状态及导出音频

通过外部转换在 Windows x64 的 Transit 0.7.6 中应用同一份 CLAP 状态。重新打开及在缺少音源时再次保存后，12 字节的状态均一致。Transit 与 REAPER 7.86 渲染了相同的测试音符。两个 DAW 各自在重新打开前后的 PCM 完全一致。宿主之间的差异最多为一个 PCM24 量化单位，两个缺少音源的录制结果均为静音。验收矩阵可复核两组录制结果。

<a id="dawで音色マップの保存前と再読込後のpcmを照合"></a>
## 核对重新打开音色映射工程前后的 DAW PCM

Windows x64 上的 REAPER 7.86 使用外部转换写入的 0.5 增益状态渲染单音。重新打开前后的 48 kHz 立体声 PCM 完全一致。起音、释放和增益比在一个 PCM24 量化单位内与参考一致，缺少音源的对照全程静音。验收矩阵可保存并复核四个 WAV，无需加载音源。DAW 自动导入和实时传递尚未验证。

<a id="音色マップを独立照合し参照音源で試聴"></a>
## 独立核对音色映射并使用参考音源试听

现有 MIDI Entry 测试现在可以重新生成音色映射、OSTFP 文件、检查结果和外部 SoundFont。在 Windows x64 上，Python 和 JavaScript SDK 1.0 核对了相同的绑定。CLAP 参考宿主恢复了 0.5 的增益，FluidSynth 2.6.3 重现了现有 Float32 PCM 哈希。过期结果和缺失素材在加载音源前被拒绝。实际 DAW 中的应用和数据传递尚未验证。

验收矩阵已加入试听结果。移动文件夹后核验了 83 个文件。即使重新生成文件清单，对外部音源 PCM 单字节的改动仍被拒绝。核验保存的证据无需加载音源。

另一项测试通过外部转换将已核验的 12 字节 CLAP 状态写入 REAPER 7.86 的测试工程。重新打开时确认增益为 0.5，再次保存后状态字节一致。搜索目录为空时音源不可用，但保存的工程仍保留该状态。DAW 自动导入映射和音频输出尚未验证。

<a id="音色の割り当てを共有する草案と事前検査"></a>
## 共享音色映射的草案和预检

JSON 草案将同一 Program Change 绑定至 OSTFP 内的原生状态或已授权外部音色库中的 Bank 和 Program。SDK 1.0 在 Windows 上验证了两种绑定，并拒绝了乐谱或状态不匹配、素材缺失及未提供的渲染器。音源状态应用和播放由接收引擎单独验证。

<a id="独立dawのmidi-20保存試験を受入マトリクスに保持"></a>
## 在验收矩阵中保留独立 DAW 的 MIDI 2.0 保存试验

现在可以一并保存原始剪辑、保存前和重新打开后的导出、原生文件及更改压力目标的对照。复核会比较重新打开前后的演奏事件，并重新计算相对于源文件的转换差异。对照仅可更改音符目标地址。

<a id="独立dawの保存再読込とmidi-20変換の損失を照合"></a>
## 检查独立 DAW 重新打开及 MIDI 2.0 转换损失

MultitrackStudio Lite 11.4.2 导入了修正后的 120 BPM 剪辑。保存项目及 MIDI 后，将两者复制到另一个目录，由新进程重新打开。保存前和重新打开后的导出具有相同的通道语音序列。与源文件相比，组、Note On 的音高属性、部分事件时序和剪辑结束点发生变化。只修改重新打开后的压力目标的对照被拒绝。CLAP 交付仍需单独测试。

<a id="独立dawの読み込みでmidi-20クリップのテンポ誤りを検出"></a>
## 独立 DAW 导入时发现 MIDI 2.0 剪辑的速度错误

MultitrackStudio Lite 11.4.2 将旧试听剪辑以 1,200 BPM 导入并在导出时保留该速度。修正生成器的 Set Tempo 后，JZZ 重新保存时保留了 120 BPM 和七条 UMP。早期记录仍可用来复核明确帧位置上的交付。由于无法写入公共插件目录，尚未进行独立 DAW 的 CLAP 检查。

<a id="保存したプロジェクト内のmidi-20クリップを照合"></a>
## 验证已保存项目中的 MIDI 2.0 剪辑

检查器从 ZIP 项目内的剪辑读取 UMP 及其时序，并独立判断字节是否一致。在 Windows 上，UAPMD 0.7.0 能显示帮助并报告项目文件不存在。发布的示例和未使用插件的对照项目都在记录加载开始之前超时。已匹配对照 ZIP 中存储的七条 UMP，尚未观测到宿主交付。

<a id="midi-20の配送成功と未配送を保存済みの収録から再判定"></a>
## 用已保存的记录复核 MIDI 2.0 交付和未交付

同一个验收矩阵可以保留参考宿主的两次记录，以及独立 DAW 保存前和重新打开后的记录。参考用例验证七条 UMP、时序和 PCM 一致，独立用例验证宿主未声明 MIDI 2.0 且未交付 UMP。矩阵还校验已保存项目和 PCM 的哈希。候选独立宿主 UAPMD 0.7.0 在 Windows 上启动和离线渲染时超时，未观测到 UMP 是否交付。

<a id="設定外midiとプレッシャー誤配送の証跡を再検証"></a>
## 复验未分配 MIDI 和压力投递错误的证据

同一份证据可复验保存并重新打开后的音符位置、未分配通道的发音及止音，以及已配置的 MPE 波形。拒绝用例仅改动压力地址并共享原始 PCM。验收矩阵会从保留的数据重新计算通过和拒绝两种结果。

<a id="設定外のmidiがclapの音声処理を止めないことを確認"></a>
## 验证路径外 MIDI 不影响 CLAP 音频处理

未分配的 MIDI 通道不再占用音符处理配额。REAPER 在保存前后均记录到通过通道 9 发送的音符，两个 MPE 成员的 PCM 与参考零误差一致。参考宿主在发声时插入 257 条未分配消息后得到相同的 PCM。Windows 上的独立 CLAP 验证器报告 33 项通过、0 项失败、11 项跳过。

<a id="同じclap音源でmidi-20とmpeの経路を照合"></a>
## 在同一 CLAP 乐器中验证 MIDI 2.0 和 MPE 路径

参考乐器声明 MIDI 2.0 和原始 MIDI。REAPER 7.86 经配置的 MPE 路径交付了七条消息。原生保存前和在新进程重新打开后，8,000 帧立体声与 C ABI 参考零误差匹配。同一模块在 MIDI 2.0 参考宿主中核对了七个 UMP 和参考 PCM。单次回调混入两种编码时被拒绝，原有输出保持完整。

<a id="独立dawのmidi-20宣言と配送を分けて確認"></a>
## 分别核对独立 DAW 的 MIDI 2.0 声明和交付

Windows x64 上的 REAPER 7.86 加载了仅支持 MIDI 2.0 的 CLAP 乐器，并在另一个进程重新打开项目。作为对照的 MIDI 文件保留了两个音符的位置。宿主声明支持 CLAP 音符和 MIDI 1.0，在前后分别 426 和 450 次回调中均无 UMP 到达。检查器分别诊断声明和实际交付。

<a id="再読込したmidi-20クリップをclap音源に送る"></a>
## 将重新打开的 MIDI 2.0 剪辑发送给 CLAP 乐器

参考宿主从外部库重新保存的剪辑中取出七个 UMP，并发送到 CLAP MIDI 2.0 音符端口。48 kHz 下单块和 509 帧分块输出的 PCM 完全一致，应用输出增益后也与独立接收端逐字节一致。在 Windows 共享 Debug CRT 上确认可检测分配、释放和同步读取后，17 次处理回调中的堆操作与进程 I/O 均为零。

<a id="midi-20クリップの外部保存と再読込を照合"></a>
## 在外部实现中验证 MIDI 2.0 剪辑的保存和重新打开

将相同的两个音符导出为 MIDI 2.0 Clip File，经另一实现保存，再由单独的进程打开。七个数据包和整个文件字节完全一致，离线接收端的 PCM 也完全一致。外部库能读取有意发往另一个发声音符的压力数据包。检查器定位到第 3600 帧并在播放前拒绝。

<a id="同じ2音の演奏表現をmidi-20の独立受信機で照合"></a>
## 使用独立 MIDI 2.0 接收端验证相同的两个音符及其表情

MIDI 2.0 试听与 MPE 检查使用相同的 Core 样本、48 kHz 时间轴以及发音、止音和压力的时刻。Windows x64 上的 C++ 接收端当场播放了七个 UMP 数据包。8,000 帧 PCM 与独立参考的最大误差约为 1.02e-7。重新打开 OSTFP 后，乐谱数据、数据包和 PCM 的字节完全一致。缺少 Per-Note Management 时会在输出前拒绝。将压力发往另一个发声中的音符时，第 3601 帧出现差异。

<a id="同音高の2音をmpeで送り保存前後の表現を照合"></a>
## 验证重新打开前后两个同音高 MPE 音符的表情

相同的两个音符使用不同的 MPE 成员通道。REAPER 在保存前和新进程重新打开后，都在预定位置传递七条消息，包括第一个音符的压力。8,000 帧立体声 PCM 与参考零误差，前后字节完全一致。检查器拒绝了将压力移到第二个通道的记录，并在同一报告中给出原生 CLAP 路径的拒绝原因。

采用验收矩阵可保留记录，并从原始事件及 PCM 重新计算保存的判定。复验无需启动 DAW 或插件。

<a id="保存ノートclapの宛先再読込後の音声を個別に照合"></a>
## 分别检查保存音符、CLAP 地址和重新打开后的音频

在 REAPER 中以相同音高和通道叠加两个音符时，保存观测将第二音符的结束位置从 7200 改为 4800。分通道对照的时段和仅门控的 PCM 匹配。两种捕获均缺少不同的 CLAP 音符 ID 和定址压力，因而定址表达检查拒绝它们。重新打开前后的观测一致。

<a id="2つの独立dawの単体ostfp書き出しを照合"></a>
## 比较两个独立 DAW 的独立 OSTFP 导出

REAPER 和 Transit 应用了同一工具提案，保存并重新打开，并验证一次撤销。两者导出的 OSTFP 字节一致。REAPER 记录撤销和重做栈顶，Transit 记录撤销列表。验收矩阵分别重放两份捕获，再比较共同的编辑和导出。

<a id="独立dawの保存とostfp書き出しを受入マトリクスで再検証"></a>
## 在验收矩阵中重放独立 DAW 的保存与 OSTFP 导出

证据将 Transit 的保存、重新打开和撤销观测与独立 OSTFP 导出打包。移到其他目录后仍复核出字节相同的导出和两类拒绝。即使更新文件清单的哈希，篡改的拒绝原因仍会被重放验证拒绝。

<a id="独立dawの保存状態を確認してからostfpを書き出す"></a>
## 导出 OSTFP 前检查独立 DAW 的保存状态

在独立进程中打开已编辑的 Transit 原生项目。核对保存文件与观察到的音符后，导出的 OSTFP 与候选逐字节一致。检测到竞争编辑导致的音符变化后拒绝导出。撤销恢复原音符后重新保存改变了原生文件身份，验证器也拒绝了导出。

<a id="保存したclap収録をプロジェクトの事前検査に接続"></a>
## 将保留的 CLAP 捕获用于项目预检

预检对与固定立体声图和采样率匹配的四种捕获进行了重算。缺少必需捕获时标记为需核查，采样率不匹配或结果被篡改时返回诊断。重放与目标宿主的实时评估分别返回结果。

<a id="実dawの収録を元のバイナリなしで再検証"></a>
## 无需原始二进制即可复核实际 DAW 捕获

将时间线、跳转、循环和旁路录制纳入独立的 SDK 验收用例。无需启动原 DAW 或插件，即可复核四份 Windows 捕获并得到原结论。即使重新生成文件清单，篡改的旁路判定仍会在信号重算时被拒绝。

<a id="実dawのバイパス出力と解除後の履歴を照合"></a>
## 验证实际 DAW 的旁路输出及恢复后的 DSP 历史

Basic Graph 后的单位增益 CLAP 测量点记录旁路期间的干声和重新启用后的处理输出。REAPER 与重置参考完全一致，Transit 与暂停历史的参考完全一致。搜索范围和实测切换帧分别记录。

<a id="ループ折り返しの短いブロックとdsp履歴を実dawで照合"></a>
## 在实际 DAW 中验证循环边界的短块和 DSP 历史

REAPER 和 Transit 以 48 kHz 播放时均在循环边界拆分块，并保留 DSP 历史。包含三次回绕的输出与参考完全一致。Basic Graph 参考实现在预分配的上限内处理短块，并报告低于宿主所报最小值的块数。

<a id="シーク境界のリセットとdsp履歴を実dawで照合"></a>
## 在实际 DAW 中比较跳转重置与 DSP 历史

在 Windows x64 的 REAPER 和 Transit 中加载同一 CLAP 插件，并在播放时跳到第 64,800 帧。REAPER 在边界重置，Transit 保留此前四帧历史。两者均与各自的参考输出完全一致。要求重置时，检查器拒绝 Transit 的追踪并在诊断中报告边界帧。

<a id="portable-dspの出力位置を実dawの再生時刻で照合"></a>
## 用实际 DAW 的播放时间验证 Portable DSP 输出位置

REAPER 和 Transit 通过 CLAP 提供播放时间以定位项目第 0 帧。基础图在该位置与全部 96,000 个参考立体声帧完全一致。位置检查拒绝了时钟不连续或素材覆盖不完整的记录。

Windows 参考宿主启用追踪，在 44.1 和 48 kHz 下分别连续执行 512 次 144 帧处理。包括准备调用在内的 1,038 次调用未发现共享 CRT 堆操作或进程 I/O 计数增加。

<a id="portable-dsp基本グラフを独立した2つのdawで検証"></a>
## 在两个独立 DAW 中验证 Portable DSP 基础图

同一个 CLAP 模块在 Windows x64 的 REAPER 7.86 和 Transit 0.7.6 中以 48 kHz 运行。插件插入点的增益、滤波和延迟输出与参考的 96,000 个立体声帧完全一致。三种块长下的 1,487 次调用均在各自周期内完成。单独的参考宿主在 44.1 和 48 kHz 的 14 次调用中未观察到共享 CRT 分配、释放或进程 I/O 增加。仍需验证实际 DAW 中的分配和 I/O，以及其他操作系统。

<a id="ostfp受入試験の結果をos間で比較"></a>
## 跨操作系统比较 OSTFP 验收结果

采集记录现包含运行环境及 SDK 版本。比较器跨操作系统核对 Manifest 内容和成员字节。仅 ZIP 头部不同的测试对照通过，替换已保存 OSTFP 的记录遭到拒绝。已验证 Windows 上的执行，CI 也配置了 Linux 和 macOS 比较。

<a id="windows全体試験でtoolsの実行時間を調整"></a>
## 调整 Windows 采用测试中 Tools 的运行时间

新的 OSTFP 验收项目通过了首次 Windows 矩阵测试。原有 Tools 检查超过整体时限，因此现在可以同时运行两个隔离用例并报告进度。单次宿主调用的时限保持不变。

<a id="dawを使わずにostfpの編集と保存を受入試験"></a>
## 无需 DAW 即可验收 OSTFP 编辑和保存

新的验收流程生成输入 OSTFP 和测试 Tool，并检查 Python 与 JavaScript 的编辑结果一致。嵌入模式验证重开和撤销；独立导出模式保留源文件及已有输出。测试也覆盖模式、Profile 或修订不匹配的拒绝情况。

<a id="ostfpの保存経路をimplementation-profileで照合"></a>
## 使用 Implementation Profile 核对 OSTFP 保存模式

宿主内联合编辑和独立导出使用不同的受限 Offer。Python 与 JavaScript SDK 返回一致的诊断。保存模式或字节上限不匹配时拒绝启动 Tool；暂存后 Profile 发生变化时拒绝应用。

<a id="ostfpのプレビューを適用直前のホスト状態と照合"></a>
## 应用前对照宿主状态检查 OSTFP 预览

预览绑定宿主项目 ID、修订号、选中的音符以及来源和候选 OSTFP。应用前再次核对同一保存模式的能力。修订号、音符、归档或能力发生变化时，可以拒绝过时的提案。

<a id="ostfpの保存方法をtool起動前に判定"></a>
## 在启动 Tool 前检查 OSTFP 保存模式

适配器分别检查原生音符与嵌入 OSTFP 的联合撤销能力和独立 OSTFP 导出能力。缺少所需能力时拒绝启动 Tool，并保留请求的模式。导出可要求模式和候选摘要与预检记录一致。

<a id="別のdawでostfpを引き継ぎ追加編集を書き出す"></a>
## 将 OSTFP 交接给另一个 DAW 并导出后续编辑

Transit 端适配器读取 REAPER 测试导出的 OSTFP，并根据保存的 Tool 引用取得将力度从 90 改为 80 的提案。实验核对了原生保存、重开与撤销，并将编辑后的 OSTFP 导出为新文件。Transit 再保存时丢弃未知项目字段，因此此流程将 OSTFP 保留为独立文件。

<a id="dawプロジェクトに埋め込んだostfpをノートと一緒にundo"></a>
## 在 DAW 项目中一并撤销嵌入的 OSTFP 和音符

Windows x64 上的真实 DAW 通过一次撤销恢复音符和嵌入的 OSTFP。独立进程重开编辑后及撤销后的项目，核对音符与归档。仅嵌入的 OSTFP 发生变化时，旧提案被拒绝，较新的归档得以保留。

<a id="javascriptとpythonで同じostfp編集を照合"></a>
## 比较 JavaScript 和 Python 中的同一 OSTFP 编辑

两个 SDK 处理了同一力度提案。Manifest 内容一致，谱面、Production、Tool 引用、WAV 和附件逐字节匹配。Python 参考宿主保存 JavaScript 候选，并在新进程中重新打开它。撤销恢复了原始归档，拒绝过时的撤销后保留了较新的编辑。

<a id="tool参照を保ったostfpを保存再読込undo"></a>
## 保留工具引用并保存、重开和撤销 OSTFP

力度编辑生成新的 OSTFP，保留草案工具引用和 WAV。参考宿主保存修改后，新进程成功重开。撤销逐字节恢复原归档。后续编辑保存后拒绝过期撤销，并保留较新版本。

<a id="tool参照をostfpで別のdawへ引き継ぐ"></a>
## 通过 OSTFP 将工具引用交接给另一个 DAW

OSTFP 的可选元数据成员携带从 REAPER 读取的工具引用。Transit 适配器核对工程 ID 和实例，发现兼容工具，并验证原生编辑、保存、重开和一次撤销。没有兼容版本时拒绝启动，并保留引用、音频与原 OSTFP。

<a id="移動したdawプロジェクトからtool参照を再読込"></a>
## 从迁移后的 DAW 工程重新读取工具引用

REAPER 7.86 工程保存了可移植工具引用。新进程打开另一目录中的副本，从目标搜索根目录发现工具，并验证应用、重开和撤销。无本地批准时，引用、音符和撤销历史保持，工具未启动。

<a id="発見したostf-toolの提案を独立dawに適用"></a>
## 在独立 DAW 中应用已发现的 OSTF 工具提案

从 Transit 0.7.6 的原生选择出发，适配器比对三个描述符，并通过标准输入输出连接已批准的工具。提案把力度从 100 改为 90，重开后仍保留，一次撤销恢复。工具包字节发生变化时须在启动前重新批准，原生音符和撤销历史保持不变。

<a id="実vst3から提案を取得してグループ付きクリップを分割"></a>
## 使用实际 VST3 提案拆分已分组片段

REAPER 编辑脚本记录选中音符、分组引用和工程变更计数，再从独立进程中的 VST3 加载器获得 Editing Profile 拆分提案。脚本在写入音符前重新核对选择。保存并重开及一次撤销均保留分组引用。

<a id="グループに属するクリップを同じidのまま分割"></a>
## 保留原 ID 并拆分已分组片段

Windows x64 的 REAPER 7.86 拆分 MIDI 片段的音符时保留了同组音频、双方 ID 与分组。另一个进程重开后仍一致，在编辑会话中撤销一次即可恢复原音符。预览后仅分组发生变化，也会在音符仍一致时阻止应用。

<a id="依存するクリップの置き換えを適用前に拒否"></a>
## 在应用前拒绝替换有依赖的片段

在 Transit 0.7.6 中直接粘贴覆盖已分组片段会让新片段脱离组。参考预检拒绝三种情况：已知分组、无法确认依赖覆盖以及预览后新增分组。应用前的片段和撤销历史均得到保留。

<a id="2つ目のdawでノート分割を1回のundoで復元"></a>
## 在第二个 DAW 中撤销一次恢复音符拆分

Windows x64 的 Transit 0.7.6 将同一 OSTF Tools 拆分提案生成的片段一次粘贴到目标轨道。在新进程中重开后仍保留拆分音符；在编辑会话中撤销一次可恢复原片段 ID 和音符。另一个 48 kHz WAV 的位置及解码样本也已核对。

<a id="実vst3のノート分割提案で音声付きostfpを編集"></a>
## 使用实际 VST3 的音符拆分提案编辑含音频的 OSTFP

Windows C++ 参考加载器从支持 Editing Profile 的 VST3 取得拆分提案。Python 参考宿主将修改提交到 SQLite，重新连接后读出已拆分的乐谱，一次撤销恢复原 OSTFP。有竞争保存时保留先保存的 WAV。VST3 与标准输入输出参考工具产生相同的拆分结果。

<a id="素材を含むostfpでノート分割を検証"></a>
## 验证含素材的 OSTFP 音符拆分

保存并重开 OSTFP 中的拆分结果后，内附 WAV、附件和音频位置均保持。撤销逐字节恢复原 ZIP。预览后若仅 WAV 变化，便拒绝保存。在 Windows x64 的 REAPER 7.86 中经桥接应用同一提案。应用前、应用后、在新进程中重开以及撤销后，音频片段的位置均一致。

<a id="独立dawでノート分割を保存再読込undo"></a>
## 在独立 DAW 中保存、重开并撤销音符分割

Windows x64 的 REAPER 7.86 根据 OSTF Tools 的提案保存了两个音符及其间 480 Tick 的休止。另一进程重新打开后位置一致，一次撤销恢复原始音符。拒绝过期提案时保留了竞争编辑。Transit 0.7.6 的独立命令可生成相同音符，但需要两次撤销。此试验经 Core 投影到原生宿主。

<a id="ostf-toolsの保存undo発見を受入証拠から再検証"></a>
## 重放 OSTF Tools 的保存、撤销与发现证据

验收矩阵可重新验证两个参考宿主的编辑、重开及撤销，也可检查附随文档的冲突及工具发现和初始化。它读取保存的输入与输出，并与记录的验证摘要比对。重放时不启动宿主或工具。

<a id="受入証拠からostfp引き継ぎとレンダーを再検証"></a>
## 根据保留的验收证据重跑 OSTFP 交接与渲染

矩阵验证现用保存的 OSTFP、音频和预设重跑检查。若含保留渲染，会重跑 DSP 图，并核对延迟补偿、速度边界、媒体偏移和超出一个 Tick 的拒绝。验证可指定已安装的 JavaScript SDK，旧矩阵可重跑各自记录的用例。

<a id="auv3で外部wavとプリセットを照合する試験を追加"></a>
## 添加 AUv3 外部 WAV 和预设校验

macOS 作业现可输入 OSTFP 外部 WAV 的指定范围，并在另一进程中重载已授权预设。Windows 使用模拟探针验证了正常情况、一帧偏移、非增益参数被替换以及媒体或探针不一致。AUv3 探针编译和新路径实测等待 macOS 运行。

<a id="vst3プリセットと外部wavを別のdawで再読込"></a>
## 在另一个 DAW 中重新打开 VST3 预设和外部 WAV

Windows x64 的 Transit 0.7.6 校验 VST3 预设类和组件状态，并与外部 WAV 一起保存。使用新进程重新打开后，两种增益设置的状态和左声道全部 24500 个采样均匹配，右声道静音。类或状态不符及右声道泄漏均被拒绝。宿主导入 DAWproject，参考适配器将预设状态传给原生工程。

<a id="外部wavとclapプリセットを同じdawプロジェクトで再読込"></a>
## 在同一 DAW 工程中重新打开外部 WAV 和 CLAP 预设

Windows x64 的 REAPER 7.86 保存并重新打开了外部 WAV 的位置及参考 CLAP 增益 0.5 和 1.0 的状态。状态字节和 PCM 一致。旁通半增益效果器时保留了状态并输出单位增益 PCM，宿主撤销后恢复原有 PCM。与绑定状态字节不同的已校验预设仍被拒绝。DAW 接收的是转换后的工程。

<a id="照合済み外部wavの配置を独立dawで検証"></a>
## 在独立 DAW 中验证已授权外部 WAV 的位置

在 48 kHz 下，将外部 WAV 的第 17 至 12016 帧置于歌曲的第 12000 至 23999 帧。Windows x64 的 REAPER 7.86 打开保存工程后导出两次，连同前后静音在内的 PCM 完全一致。偏移一帧的对照在第 12000 帧被拒绝。预设哈希亦匹配。插件加载与直接导入 OSTFP 留待分别验证。

<a id="ostfpの複数の必須外部素材を一度に照合"></a>
## 一次检查 OSTFP 的多个必需外部素材

参考示例可以同时指定必需的预设和 WAV。在 Windows x64 验证了素材匹配、WAV 缺失或被替换、本地读取失败、素材 ID 重复和过期的归档选择。Python 和 JavaScript 预检一致，OSTFP 及提供的文件保持不变。跨系统比较可收录此结果，本次采集在 Windows 上运行。

<a id="実際にロードできる対照dllでabiと能力照会を検証"></a>
## 使用可加载的对照 DLL 验证 ABI 和能力查询

Windows x64 分别拒绝了 ABI 0、ABI 2、缺少能力声明、缺少函数导出和能力 ID 重复。OSTFP 预检仅阻止原生实时路径，读取及离线处理状态和原始归档哈希保持一致。历史 ABI 1 客户端使用原始 DLL 和当前 DLL 时输出一致。两项 C 示例测试和十一项 Python 测试通过。macOS 和 Linux 的分发任务尚待验证。

<a id="auv3のテンポ境界とゲイン変化を照合する収録手順を追加"></a>
## 新增 AUv3 速度边界增益捕获流程

现有 AUv3 测试可保存 OSTFP 和两份 PCM 以供离线复核。第511、512帧设为不同增益，即使两份捕获具有相同的单帧延迟也会被拒绝。在 Windows 上使用 SDK 1.0.0 通过五项测试，包括实例输出隔离和模拟重开。新原生录制尚未在 macOS 运行。

<a id="別の独立dawでvst3のノートid欠落を確認"></a>
## 在第二个独立 DAW 中确认 VST3 音符 ID 缺失

同一验收矩阵独立检查了来自固定调度适配器的原生 ID 与通道和音高兼容路径，并验证81个文件。对照将两份 PCM 做相同改动，仍在计算参考波形比较中被拒绝。

使用独立 DAW 播放时钟的参考适配器将同通道同音高的两个音符按 ID 17和23传给 VST3。Volume 仅作用于 ID 17，两音分别消音。新进程重开工程后，事件序列和10000帧 PCM 均完全一致。结果限定于适配器的固定调度。

验收矩阵分别记录原生 ID、通道与音高兼容、拒绝重叠和重开。使用 VST3 实际捕获的矩阵验证了74个证据文件。即使重新生成了文件清单，重放保留输入也拒绝了被改写的能力判定。

可选模式用唯一的通道与音高识别无 ID 事件。独立 DAW 中相同音高分通道的两音分别发声和消音，Poly Pressure 仅作用于第一音。同通道重叠被拒绝。各10000帧 PCM 捕获均与新进程重新打开后的输出逐字节一致。

VST3 参考乐器加入无参数控制器和空保存状态后，第二个 DAW 可以保存并重新打开。分通道音符起止位置保留，但重开前后边界的五个事件均无指定 ID，接收端拒绝发音。追踪窗口可排除停止后的事件，同时拒绝窗口内的时钟不一致。

<a id="独立dawの待機インスタンス切り替えを収録から再検証"></a>
## 从独立 DAW 捕获复核切换至备用实例

独立 DAW 在乐器之前加入宿主侧 MIDI 判定阶段。过滤旧 Note Off 后未收到事件；对照在块起始8192后的976帧收到1条。左右声道都从第9168帧开始出现差异。两个工程均在新进程中重新打开，并逐字节复现各自的 Float32 输出。

独立 DAW 实时播放在第9168帧切换时送达旧代次 Note Off。过滤后的捕获与 OSTFP 授权音频匹配，不过滤的对照从第9168帧起左右声道均有差异。已添加可选 CLAP 试验模块与复核说明。

验收示例将独立 DAW 的三份既有捕获与 OSTFP 授权音频、工作线程就绪时间和观测路由对照。144帧和1024帧正常用例的三个区间均匹配，延迟对照仅第三区间静音。校验拒绝过早切换、报告超时及静音帧缺失。本次没有新录制。

<a id="再生切り替え後に届いた古いnote-offを除外"></a>
## 拒绝播放切换后到达的旧 Note Off

在 VST3 实时处理模式下，切换备用实例前后的 PCM 仍一致，允许旧事件的对照仍产生变化。使用 Windows x64 Debug CRT 观测131次处理调用，未检测到 CRT 分配、释放或进程 I/O 计数增加。校准检测到了分配、释放和一次同步读取。调用由参考宿主驱动，设备回调时限需要单独验证。

VST3 在第二个实例中准备了前4000帧的发音状态，并在边界切换输出。拒绝旧 Note Off 后，两路与连续播放完全一致，预定消音保留。将其标记为当前代次后，首块的左右声道均发生变化。该测试在 Windows x64 参考宿主上离线运行。

VST3 在四次跳转中复用了通用队列。过滤旧的 Note Off 和音符表情后，左右声道 PCM 与连续播放完全一致。去掉代次后，各对照的首个处理块均发生变化。Windows x64 上的直接运行与加载 VST3 模块的两项测试均通过。

切换到准备好的 CLAP 实例后，收到同一路由、通道和音高的旧 Note Off。按代次过滤后，立体声 PCM 与连续播放完全一致，当前代次的 Note Off 按计划结束发声。对照中去掉代次后，切换处的波形发生变化。在 Windows x64 上通过了三项 CLAP 测试，并使用已安装的 Python SDK 1.0.0 重新打开 OSTFP。仍需验证 DAW 的回调处理。

<a id="収録準備と再生指示を同期し取得遅延で欠落を再現"></a>
## 同步捕获就绪与播放指令并以读取延迟重现缺口

捕获就绪和播放指令使用同一 QPC 时钟测量。未注入延迟时，轮询与事件通知捕获的三个周期均与主轨完全一致。事件通知对照中一次约 148 毫秒的读取延迟未改变乐器与主轨波形，但 WASAPI 出现 5760 个未观测帧，紧随其后的 64 个收到帧也有差异。读取延迟在试验中重现了此模式，此前自然发生的偏差成因仍未确定。

<a id="wasapiの取得時刻を記録しイベント通知とポーリングを比較"></a>
## 用获取时刻比较 WASAPI 事件通知和轮询

使用两种等待方式各捕获同一 48 kHz 循环三次。三周期比较窗口内未出现包时钟跳变，所有收到的 PCM 帧均与主轨一致。一次轮询捕获未观测到窗口开头的 1280 帧。此前的循环中段缺口未复现，因此这些测量尚不能确定原因。新记录保留获取时刻，旧记录仍可核验。
