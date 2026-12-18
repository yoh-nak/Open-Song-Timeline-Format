<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-014.md)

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

[全部记录](PROGRESS.md) · 1301–1400

<a id="和声の読み取り元が遅れても曲名側を更新"></a>
## 和声读取来源滞后时仍更新曲名

从 develop 3397509d 开始，VST3 回放中仅和声读取来源停在重载修订 10。修订 11 通知后曲名一方先读取一次。和声不返回旧视图，迟到的修订 10 通知也不降低对 11 的请求。来源追上后无需额外通知便读取一次。回放 JavaScript 与 Python 两份记录，Windows VST3 探针重建及独立 Core、含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 尚未验证。下一步在等待中撤销和声订阅。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="再読込と直後の編集の通知を逆順で再生"></a>
## 逆序回放重载与紧接的编辑通知

从 develop f8cb5abb 开始，`sdk/cpp/tests/tools_project_sync_vst3.cpp` 对 JavaScript 和 Python 记录进行乱序回放。先发音阶提交修订 11，再发重载修订 10 和重复修订 11。曲名与和声 Tool 各读取修订 11 一次；读取后迟到的修订 10 不触发额外读取。Windows 探针重建及含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 尚未验证。下一步让一个读取来源停在修订 10。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="javascriptとpythonの通知を同じwindows-vst3で照合"></a>
## 在同一 Windows VST3 核对 JavaScript 与 Python 通知

从 develop c5d2c852 开始，Python 参考宿主用独立 SQLite 记录十阶段通知及曲名与和声视图。各阶段修订号、是否通知及 JSON 解析值与 JavaScript 一致。两份记录分别在两个 Windows VST3 实例回放，保存冲突或成功保存不增加读取，重做、重载、应用音阶、撤销各增加一次。纯 JavaScript 与 Python 组合含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步回放迟到的重载与应用通知。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の競合と復旧をwindows-vst3の取得回数で照合"></a>
## 测量重做后冲突与恢复期间的 Windows VST3 读取次数

从 develop 34604bd0 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 记录 JavaScript 宿主通知及订阅视图。在两个 Windows VST3 实例回放时，连接、重做、确认重载、应用和撤销时各读取一次。失败保存、重试、被拒重载和成功保存均无额外读取。C++ 探针重建及含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 与 Python 通知的原生回放尚未验证。下一步在同一探针回放独立 Python 记录。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo後の保存競合から外部の保存版を読み込み直す"></a>
## 重做后发生保存冲突时重载外部保存

从 develop ff4bf29e 开始，两套 SDK 拒绝普通重载和针对过期修订的丢弃确认。显式确认丢弃修订 9 后，将先保存 OSTFP 读为修订 10，保留订阅并结束旧撤销与重做历史。新 VST3 提案以修订 11 保存，保留另一进程设定的曲名及 WAV。JavaScript 与 Python 所有成员一致，撤销后保存逐字节恢复外部 ZIP。Windows VST3 独立 Core 与含音频 OSTFP 的 Python 组合测试通过。第三方 DAW 尚未验证。下一步核对实际原生读取次数。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="redo直後の保存競合を独立プロセスで検証"></a>
## 用独立进程验证重做后的保存冲突

从 develop 62bbecfa 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `project_sync_reload.py` 允许另一进程先保存 OSTFP。两套 SDK 拒绝保存和重试，保留已保存修订 8、工作中重做修订 9 及曲名和和声视图。失败后无额外通知，先保存 OSTFP 的所有成员含 WAV 一致。Windows VST3 含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步显式丢弃并重载后保存新提案。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

<a id="undoで同じファイルに戻っても旧提案が失効したままであることを確認"></a>
## 即使撤销恢复相同字节，旧提案仍保持失效

从 develop 9934a88f 开始，Windows VST3 含音频 OSTFP 示例保存两次撤销，精确恢复原 ZIP。两套 SDK 仍拒绝旧修订上从未采纳的提案，不写入也不通知。两次重做先恢复曲名，再恢复曲名和音阶。修订 6、7 的视图及保存 ZIP 与对应检查点一致。两套 SQLite 组合测试通过。第三方 DAW 尚未验证。下一步检查重做后立即发生外部保存冲突。正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="提案の取得後に入ったホスト編集を保護する"></a>
## 保护提案获取后发生的宿主编辑

从 develop d9dbaf5a 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 和 `project_sync_reload.py` 覆盖审批等待时宿主编辑曲名并保存。即使和声视图与订阅 ID 相同，两套 SDK 仍拒绝旧修订提案，不改变存储或通知。按新修订再请求返回相同提案字节，保存音阶时保留曲名。包括 WAV 在内的 ZIP 成员一致。依次保存两次撤销，准确恢复仅改曲名的 ZIP 和原 ZIP。使用 Windows 参考 VST3 与独立 SQLite。第三方 DAW 尚未验证。下一步检查撤销至相同内容后旧的未采纳提案失效及重做。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="読み取り専用で再接続したvst3-toolの提案を拒否する"></a>
## 拒绝以只读权限重连的 VST3 Tool 的提案

从 develop 51c11187 开始，同一 Windows VST3 Tool 在旧连接、只读连接与可编辑连接给出相同音阶提案。两宿主拒绝只读或被替换订阅。仅可编辑订阅应用并保存，两个 SDK 保存成员及撤销后的 ZIP 一致。重建探针后 C++ 单测、独立 Core 和 Windows VST3 含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步检查提案获取后、审批前插入宿主编辑的情况。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後のvst3提案をjavascriptとpythonで照合"></a>
## 在 JavaScript 与 Python 中核对重连后的 VST3 提案

从 develop aecd3eec 开始，`examples/sdk/tools-editing/project_sync_reload.py` 让 Python 处理同一 VST3 提案。独立 SQLite 中拒绝旧订阅和已采纳提案，无额外写入或通知。所有 OSTFP 成员含 WAV 与 JavaScript 一致，撤销并保存后两套 SDK 的 ZIP 均与输入一致。Windows VST3 含音频 OSTFP 与 Python 组合测试通过。第三方 DAW 尚未验证。下一步拒绝只读提案并在恢复编辑权限后测试首个提案。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後に採用したvst3提案の再送とundoを検証"></a>
## 验证重连后已采纳的 VST3 提案的重试与撤销

从 develop f3ad3206 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 以当前修订重发已采纳的原生提案 ID。撤销前后 SDK 均拒绝重复应用，无额外写入或通知。撤销发布新修订，条件保存逐字节恢复编辑前的 OSTFP，独立检查点不变。C++ 单测、Windows VST3 及结合 Python 的 Core 与含音频 OSTFP 测试通过。重连提案在 JavaScript 验证，Python 和第三方 DAW 尚未验证。下一步用 Python 参考宿主核对。SDK 正式发布仍暂缓。 [图示与参考测试](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="同じ改訂番号の旧接続と新しい接続の提案を区別する"></a>
## 区分相同修订号的旧连接与新连接提案

从 develop be285dd1 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 和 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 让 VST3 Tool 重连并提出音阶编辑。旧、新连接均为修订 1 且提案字节相同。撤权订阅的提案被拒绝，无写入或通知。新提案成功应用与保存，核对已保存 OSTFP 的音阶和 WAV，并保持原检查点。C++ 单测、Windows VST3 和组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证重复应用被拒绝和撤销恢复原始字节。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

<a id="再接続後の最初の編集をvst3-toolで読む"></a>
## 用 VST3 Tool 读取重连后的首次编辑

从 develop 6b356443 开始，Windows VST3 探针收到新编辑的曲名。即使旧连接的修订 4 通知到达，新连接 Tool 仍只读取一次修订 2。重复通知未增加读取，原会话和另一项目的 Tool 也未更新。LLVM-MinGW 重建后，C++ 单测及组合 Python 的独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步将重连 Tool 的提案交给宿主并与旧连接提案区分。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り待機中に接続を失効させる"></a>
## VST3 等待读取期间撤销连接

从 develop f3b86388 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 和 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 将等待修订 4 的 Tool 断开并连接到已保存 OSTFP 的新会话。重连前后均丢弃旧通知，读取来源追上修订 4 后旧连接仍被拒绝。新订阅从修订 1 获取曲名，JavaScript 拒绝迟到的旧视图。其他 Tool 获取次数不变。LLVM-MinGW 重建后 C++ 单测及组合 Python 的独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证新会话编辑后的实机修订 2 读取。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="vst3の読み取り元が遅れても要求改訂を保持する"></a>
## VST3 读取来源落后时保留请求修订

从 develop e936e23b 开始，Windows VST3 段落读取来源停在修订 2 时，Tool 收到修订 3 的通知。首次读取不返回视图，另一项目仍正常获取。修订 2 的迟到通知未降低请求修订。来源追上后，无需额外修订 3 通知便只读取一次。LLVM-MinGW 重建后 C++ 单测及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步在等待时切换连接，确认旧请求不留在新连接。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="順不同のvst3通知でも各ostfpの最新改訂を取得する"></a>
## VST3 通知乱序时仍读取各 OSTFP 最新修订

从 develop a5f3bd5f 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 在两个独立 OSTFP 会话创建修订 2 和 3，混合逆序、重复、跨项目及撤权连接通知。每个 Tool 仅获取一次修订 3，修订 2 迟到时不重取。JavaScript 拒绝中间修订及另一项目的同号视图。重建探针后 C++ 单测与组合 Python 的独立 Core、含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证读取来源落后于请求修订时的重读。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="別プロジェクトのvst3-toolに通知が混ざらないことを確認"></a>
## 验证不同项目之间 VST3 通知隔离

从 develop 5f415dd0 开始，Windows 含音频 OSTFP 测试将第三个 VST3 Tool 接到另一项目。两个项目互投通知均被拒绝，JavaScript 也拒绝其他订阅的视图。第三个 Tool 仅因本项目编辑刷新，原两个 Tool 未增加读取。LLVM-MinGW 重建后，C++ 单测、Windows VST3 及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步验证乱序通知不会回退请求修订。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="c参照ホストでtoolごとの通知振り分けを共通化"></a>
## 在 C++ 参考宿主中共用按 Tool 路由通知的逻辑

从 develop 13d575e4 开始，`sdk/cpp/tests/tools_project_sync_reference_host.hpp` 将待发送通知绑定各 Tool 的连接。丢弃发往其他 Tool、旧连接或断开中的 Tool 的通知，连接切换失败则保留原连接。在 Windows VST3 中替换一方读取范围后，另一方仍收到有效通知。LLVM-MinGW 重建后，C++ 单测、Windows VST3 和组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步将第三个原生 Tool 接到另一项目验证通知隔离。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

<a id="保存済みostfpへの再接続で旧セッションの通知を破棄する"></a>
## 重连到已保存 OSTFP 时丢弃旧会话通知

从 develop 83f3453d 开始，保存后断开显示段落的 VST3 Tool，再连接从 SQLite 打开同一 OSTFP 的新会话。丢弃旧修订 9 的待发通知，新订阅读取修订 1 的段落。已撤权来源拒绝读取，原连接中读取曲名的 Tool 未额外获取。用 LLVM-MinGW 重建测试程序，C++ 单测、Windows VST3 和组合 Python 的独立 Core 及含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步将 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 的通知路由提取为可复用参考宿主逻辑并验证连接独立。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="ostfp再読込後にvst3-toolの閲覧範囲を差し替える"></a>
## 重载 OSTFP 后替换 VST3 Tool 的读取范围

从 develop fddcf961 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 在重载后立即将一个 Tool 从所选音符切换至段落数据。Windows 宿主丢弃同一修订中旧连接的待发送通知，已撤权读取来源拒绝再次读取，JavaScript 也拒绝旧订阅响应。段落订阅不能编辑曲名，读取曲名的 Tool 保持原订阅。下一次编辑分别刷新两者一次，保存不额外读取。LLVM-MinGW 重建后，C++ 单测、Windows VST3、组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步连接另一项目并检查旧项目待发送通知。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="再読込後の編集と保存でvst3-toolの取得回数を照合"></a>
## 核对重载后编辑与保存时的 VST3 Tool 读取次数

从 develop 671005b0 开始，Windows VST3 测试在重载含音频 OSTFP 后编辑曲名并条件保存。每个 Tool 对编辑修订各读取一次；保存不产生额外通知或读取。经另一 SQLite 连接重载的曲名和所选音符与编辑视图一致。重建原生测试程序，C++ 单测及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步在重载后替换一方读取范围并拒绝旧响应进入新订阅。SDK 正式发布仍暂缓。 [图示与参考步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="破棄再読込後の音声付きostfpを2つのvst3-toolで確認"></a>
## 从两个 VST3 Tool 核对丢弃并重载后的含音频 OSTFP

从 develop c2b3444e 开始，`examples/sdk/tools-editing/project-sync-saved.mjs` 与 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 将 JavaScript 会话重载前后的视图按权限交给两个 Windows VST3 实例。曲名变化，所选音符保持，两个 Tool 均拒绝过期响应。重复读取同一修订不再查询来源。用 LLVM-MinGW 重建程序、加载器和模块。C++ 单测及组合 Python 的独立 Core 与含音频 OSTFP 测试通过。第三方 DAW 尚未验证。下一步区分重载后的编辑与保存通知。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpへの複数の保存操作の記録を分ける"></a>
## 将同一 OSTFP 的多次保存操作记录分开

从 develop f673bb48 开始，两项操作分别记录以同一 SQLite 修订保存相同 ZIP 字节的意图。任意重试顺序下，只有提交操作获得回执，另一项冲突。重试已提交操作不改变修订或 WAV。纯 Node.js 及 Python 组合跨进程测试通过，Python 验证先提交和遇到冲突两种情形。第三方 DAW 和普通文件恢复尚未验证。下一步核对显式丢弃与重载后多个 Windows VST3 Tool 的视图。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpの保存再試行を両sdkで照合する"></a>
## 在两套 SDK 中核对使用保留 OSTFP 的保存重试

从 develop 7c456b15 开始，Python 读取 JavaScript 的保存前记录与保留 ZIP，重试原操作。提交、查询回执、冲突、不同的有效 ZIP 和无候选 ZIP 五个用例在两套 SDK 中的保存结果及当前 ZIP、WAV 标识一致。无 ZIP 或标识不符不写入且保留事前记录。纯 Node.js 与 Python 组合流程通过。下一步验证同一 OSTFP 的多项未确认保存具有独立记录与回执。第三方 DAW 和普通文件恢复尚未验证。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="保持したostfpで停止した保存を再試行する"></a>
## 使用保留的 OSTFP 重试中断保存

从 develop de264403 开始，`examples/sdk/daw-extensions/shared-session-processes.mjs` 将候选 ZIP 与保存前记录分开保留以便显式重试。另一 JavaScript 进程验证候选标识，提交原操作 ID 和存储修订。存储未变化则提交一次，已提交则返回原回执，其他保存先完成则产生冲突。重复操作未推进修订，所有 WAV 与原始数据一致。两种流程通过。Python 重试、第三方 DAW 和普通文件恢复尚未验证。下一步用 Python 重试并验证候选标识不符时拒绝写入。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

<a id="pythonが停止した音声付きostfpの保存をjavascriptで判定する"></a>
## 用 JavaScript 判断中断的 Python OSTFP 保存是否提交

从 develop 904e84c6 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 允许 Python 写入保存前记录，在 SQLite 提交前后立即退出。八个用例覆盖不同原协调器及后续保存前后。两套 SDK 的恢复判定、原修订及当前 ZIP 和 WAV 一致。纯 Node.js 与 Python 组合跨进程测试通过。第三方 DAW 与普通文件恢复尚未验证。下一步验证保留候选后显式重试既不重复也不覆盖。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="停止後のostfp復旧結果をjavascriptとpythonで照合"></a>
## 在 JavaScript 和 Python 中核对停止后的 OSTFP 恢复

从 develop 2575951e 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 查询 JavaScript 写入的保存前记录。四个用例涵盖提交前后停止以及另一协调器保存前后。两套 SDK 的原提交状态和保存修订、当前曲名和 SQLite 修订、ZIP 和 WAV 的 SHA-256 与字节长度一致。查询未改变记录及当前保存。纯 Node.js 和 Python 组合跨进程测试通过。第三方 DAW 与普通文件恢复尚未验证。下一步反向验证 Python 写入并停止后由 JavaScript 恢复。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="管理プロセスが停止した後に音声付きostfpを復旧する"></a>
## 协调进程停止后恢复含音频 OSTFP

从 develop dd428a29 开始，`examples/sdk/daw-extensions/shared-session-processes.mjs` 分别在含音频 OSTFP 保存提交前后停止协调器。另一进程读取 SQLite 保存前记录，判断原操作是否提交。后来写入相同内容不会确认未提交操作，后来写入不同内容也不会删除原已提交回执。重载和查询未改变存储，WAV 与原始字节一致。运行 Core 与 OSTFP 跨进程测试，现有 Python 组合冲突恢复测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步在 Python 读取同一保存前记录。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

<a id="別言語の管理役が先に保存した場合の競合復旧"></a>
## 当另一语言的协调器先保存时恢复冲突

从 develop caf87a51 开始，Python 编辑含音频 OSTFP 时，另一 JavaScript 协调器先保存曲名。拒绝 Python 的旧修订保存，保留本地编辑与先保存的 OSTFP。显式丢弃并重载后，Python 使用新修订保存。另一 JavaScript 进程核对三份确认回执、被拒操作无回执、曲名与段落位置以及 ZIP 和 WAV 标识。两种跨进程流程均通过。第三方 DAW 和普通文件恢复尚未验证。下一步在保存响应前停止协调器，重启后核对回执和 WAV。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="pythonで編集保存したostfpをjavascriptに戻す"></a>
## 将 Python 编辑保存的 OSTFP 交还 JavaScript

从 develop 8286fe58 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 以继承的 SQLite 修订为条件修改并保存曲名。新的 JavaScript 协调进程核对 ZIP 标识、新曲名、原段落位置、WAV 的 SHA-256 和字节长度及两份回执。新会话拒绝旧订阅 ID。纯 Node.js 与 Python 组合跨进程测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步验证 Python 接管同一检查点后另一 JavaScript 协调器先保存的情况。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="javascriptからpythonへ保存済みostfpを引き継ぐ"></a>
## 将已保存的 OSTFP 从 JavaScript 交给 Python

从 develop b4498772 开始，`examples/sdk/daw-extensions/reopen_shared_ostfp.py` 用独立 Python 协调进程打开 JavaScript 冲突恢复后的 SQLite，核对 ZIP 与 WAV 的 SHA-256 和字节长度、存储修订及操作 ID 对应回执。新订阅读取曲名和段落位置，旧 ID 被拒绝。SQLite 修订不变。纯 Node.js 与 Python 组合参考流程通过。下一步使用继承修订保存编辑，再从 JavaScript 重开。第三方 DAW 和普通文件恢复尚未验证。SDK 正式发布仍暂缓。 [图示与示例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="独立プロセスで音声付きostfpの競合復旧と再起動を検証"></a>
## 跨独立进程验证含音频 OSTFP 的冲突恢复与重启

从 develop 84cc65e3 开始，`examples/sdk/daw-extensions/shared-session-processes.mjs` 增加含音频 OSTFP 冲突恢复。编辑器和效果器运行于不同 Node.js 进程。协调器确认本地修订并丢弃和重载后，两个订阅仍有效，旧响应被拒绝。拒绝客户端发起的丢弃。下一次条件保存保留 WAV，新的协调器重新打开同一 ZIP 并发放新订阅。跨进程测试和 Windows VST3 跨 SDK 含音频 OSTFP 核对通过。第三方 DAW、普通文件冲突恢复及由 Python 协调进程接管同一数据库尚未测试。下一步从 Python 核对 ZIP、存储修订、视图和 WAV。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="競合後に手元の編集を明示的に破棄して再読込する"></a>
## 冲突后显式丢弃本地编辑并重载

TypeScript 构建、83 项 JavaScript 和 72 项 Python 测试及 API 索引重生成与核对通过。

从 develop f0bef2ea 开始，TypeScript/JavaScript 和 Python 外部会话增加显式丢弃及重载。确认过期或视图生成失败时保护本地编辑和历史。成功后通知现有订阅，下一次保存使用重读的 SQLite 修订。Windows VST3 独立 Core 与跨 SDK 含音频 OSTFP 测试通过，五个 OSTFP 的所有成员在两种语言间一致。第三方 DAW 与普通文件恢复尚未验证。下一步在 `examples/sdk/daw-extensions/shared-session-processes.mjs` 用独立客户端测试。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

<a id="同じostfpを保存した別の操作と元の保存を区別する"></a>
## 区分原保存操作与另一次写入相同 OSTFP 的操作

从 develop 6f20122f 开始，JavaScript 和 Python 验证原保存未到达 SQLite、另一操作写入相同 ZIP 字节的情况。能查到另一操作回执，原操作即使用同一 ID 查询和重试也未确认。重试保留保存数据与本地编辑，未发同步通知。撤销恢复原始字节并发布新修订，因此仍拒绝显式重载。Windows VST3 独立 Core 与跨 SDK 含音频 OSTFP 测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步为两套外部会话 SDK 定义并实现显式丢弃和重载。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込に失敗した場合の再試行"></a>
## 重试含音频 OSTFP 的重载失败

从 develop 285ceb77 开始，两套 SDK 示例模拟视图生成失败。本地修订、现有视图和保存条件保持不变，外部文件未改动。重试成功后才继承新保存条件。Windows VST3 独立 Core 和跨 SDK 含音频 OSTFP 核对通过。第三方 DAW 和普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 验证另一操作保存相同字节时不会将未提交的保存视为成功。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="新しい保存のあとでも元の保存結果を確認する"></a>
## 在新保存发生后仍确认原保存结果

从 develop 5508eff6 开始，JavaScript 和 Python 示例丢弃保存响应，随即经另一连接保存不同曲名。查询返回原操作修订，SQLite 保留较新文件；显式重载后显示新曲名。两种语言四个 OSTFP 快照的全部成员逐字节一致。Windows VST3 独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 与普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 模拟重载时视图生成失败，确认保留 SQLite 修订后可重试。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="再読込後に失われた保存応答をsqliteで確認する"></a>
## 用 SQLite 确认重载后丢失响应的保存

从 develop 441674cd 开始，JavaScript 含音频 OSTFP 示例丢弃重载后首次保存响应。另一 SQLite 连接以操作 ID、保存前修订和已写入字节查询，不重写也不发送额外同步通知即可确认保存修订及内容。Windows VST3 的独立 Core 和含 Python 对照的 OSTFP 测试通过。Python 响应丢失、竞争方提交后续修订后的查询、第三方 DAW 与普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project_sync_reload.py` 增加响应丢失测试。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

<a id="音声付きostfpの再読込と保存競合を両sdkで照合"></a>
## 在两套 SDK 中核对含音频 OSTFP 的重载与保存冲突

从 develop a55eefa2 开始新增 `examples/sdk/tools-editing/project_sync_reload.py`。JavaScript 和 Python 分别在 SQLite 中重载并保存外部曲名变更，继承字节相同的修订变化，并在后续冲突中保留本地编辑与先保存文件。已保存、未保存和竞争方保存的三个 OSTFP 中，含 WAV 的全部 ZIP 成员名称及内容一致。Windows VST3 的独立 Core 和含音频 OSTFP 测试通过。第三方 DAW 和普通文件恢复尚未验证。下一步在 `examples/sdk/tools-editing/project-sync-saved.mjs` 丢弃重载后的保存响应并查询 SQLite 保存结果。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="ostfpの再読込でsqliteの改訂を保存条件に引き継ぐ"></a>
## 重载 OSTFP 时继承 SQLite 修订作为保存条件

从 develop ccdd9bc2 开始，含音频 OSTFP 示例重载另一连接保存的曲名，并用该 SQLite 修订执行下一次保存。若字节相同而存储修订推进，只更新保存条件，不通知同步。若另一连接再次先保存，则保留本地编辑和含音频素材的外部保存。独立 Core 与含 Python 对照的 OSTFP 参考测试通过。下一步用 Python 核对同样的重载和冲突。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

<a id="未保存編集を保護し外部の保存内容を明示的に再読込"></a>
## 显式重载外部保存时保护未保存编辑

从 develop b268f869 开始，JavaScript 和 Python 共享会话增加重载 API。拒绝未保存编辑和过期修订，相同字节不改变通知或历史。新保存内容会通知现有订阅新修订并结束旧撤销历史。SQLite 示例验证视图生成失败时保留状态，以及基于重载内容后续保存成功。TypeScript 构建、83 项 JavaScript、72 项 Python、独立进程示例、Windows 含音频 OSTFP 保存冲突测试与四种语言 API 核对通过。下一步在 OSTFP 重载时传递存储修订令牌。实际 DAW 和普通文件尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

<a id="ostfpの保存競合を検出し同期の余分な通知を防ぐ"></a>
## 检测 OSTFP 保存冲突并防止产生额外同步通知

从 develop 020b36eb 开始，含音频 OSTFP 示例中另一 SQLite 连接先保存。拒绝旧协调器保存、重试及撤销后保存，逐字节保留先保存的包。仅实际重做与撤销产生同步通知，失败保存不推进修订也不发通知。独立 Core 与含 Python 比较的 OSTFP 示例通过。下一步验证保护未保存编辑的显式外部重载。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpの保存とundoを両sdkで照合"></a>
## 在两套 SDK 中核对含音频素材的 OSTFP 保存与撤销

从 develop 8baa818d 开始，JavaScript 和 Python 参考宿主分别向同一 Windows VST3 请求音阶编辑并保存至不同 SQLite。请求、提案字节及保存 ZIP 的所有成员一致，两者撤销后均恢复原 ZIP。实机 VST3 同步使用 JavaScript 重载数据。独立 Core 与含音频 OSTFP 示例，以及原生 Editing Profile 30 个用例的 60 项结果通过。下一步确认含音频 OSTFP 的保存冲突与同步通知。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="音声素材付きostfpでvst3の編集同期undoを検証"></a>
## 验证含音频素材的 OSTFP 中 VST3 编辑、同步与撤销

从 develop c2d79b19 开始，Windows 测试使用 `examples/sdk/mixer-sends/two-sends.ostfp`。保存提案音阶后经另一连接重载，核对 Manifest 和 Production Session 中的引用哈希。保留 WAV 字节、素材 ID 绑定、音频区间及混音设置。撤销后与原始 ZIP 完全一致。独立 Core 和 OSTFP 的原生同步测试均通过。下一步用 Python 参考宿主保存同一项目并比较两种语言的结果。实际 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="実vst3の提案をcore保存undo同期につなぐ"></a>
## 将实机 VST3 提案接入 Core 保存、撤销与同步

从 develop 2f631639 开始，经通用提案接口请求测试 VST3 添加音阶，并将返回提案用于保存、撤销和 Project Sync。拒绝使用过期修订再次应用。核对了保存的音阶，撤销后 Core 与原始数据一致。同步测试的两个实例独立于请求提案启动。重建的加载器和 VST3 在两个参考宿主中执行 Editing Profile 的 30 个用例，60 项结果通过。下一步扩展到含音频素材的 OSTFP，核对 Manifest 和未更改成员。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="保存したcoreの編集とundoを実vst3のビューで照合"></a>
## 在实机 VST3 视图中核对已保存的 Core 编辑与撤销

从 develop 3c7765aa 开始，向 Core 添加音阶，保存至 SQLite 后经另一连接重载。两个测试 VST3 实例获得已保存乐曲视图，范围受限一方仅收到所选音符，另一方收到和声变更。撤销、保存并重载后，Core 恢复原始字节。用 LLVM-MinGW 重建程序和测试 VST3，运行现有同步和已保存乐曲测试。下一步经同一 VST3 通用提案接口接受音阶编辑。实际 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

<a id="別プロセスの参加者を接続したまま購読を差し替え"></a>
## 在另一进程仍连接时替换订阅

从 develop 2388fb69 开始，JavaScript SQLite 参考示例保持参与者连接，将编辑权限改为只读段落。同一传输路径拒绝旧订阅读取、通知和编辑，其他参与者也无法使用新 ID。撤销后丢弃延迟曲名，仅重取获授权的段落。SQLite 保存修订未推进。JavaScript 独立进程测试通过。下一步将 Windows VST3 测试接入已保存乐曲的视图。第三方 DAW 尚未验证。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="sdkで読み取り範囲と編集権限を同時に切り替え"></a>
## 在 SDK 中同时替换读取范围和编辑权限

从 develop e56fcf78 开始，JavaScript 和 Python Project Sync 宿主与共享会话协调器增加订阅替换 API。从 SQLite 重载曲名后，测试将编辑权限改为只读段落。旧订阅无法读、收通知或编辑。撤销后丢弃延迟曲名，仅重取段落。无效范围保留原订阅。TypeScript 构建、83 项 JavaScript 和 72 项 Python 测试、两种语言示例和四种语言 API 核对通过。第三方 DAW 尚未验证。下一步在其他进程仍连接时替换权限。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

<a id="実vst3の購読を切り替えたときに旧通知を破棄"></a>
## 切换实机 VST3 订阅时丢弃旧通知

从 develop 3f421ebf 开始，Windows VST3 参考测试在旧项目修订 4 通知待发送时切换到新项目读取权限。宿主丢弃旧通知，已撤权来源拒绝读取。Tool 在修订 1 读取新段落，并在修订 2 通知后刷新。LLVM-MinGW 重建的实机 VST3 和 C++ 单元测试通过。第三方 DAW 尚未验证，实际宿主控制路径、保存与撤销的互操作仍待确认。SDK 正式发布仍暂缓。 [图示与步骤](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

<a id="管理役が停止しても保存前の記録から結果を照会"></a>
## 协调器停止后用保存前记录查询结果

从 develop 51072729 开始，JavaScript 与 Python 新增按 SHA-256 和字节长度查询保存记录。保存前在 SQLite 写入操作信息，在提交前或刚提交后停止 JavaScript 协调器，再从另一进程验证恢复。已提交操作返回原保存修订；无记录的操作即使另一协调器后来保存相同字节也仍未确认。运行 TypeScript 构建、两种语言专项测试和交叉查询示例及 JavaScript 跨进程示例。实际 DAW 和普通文件恢复尚未验证。下一步在 `sdk/cpp/tests/tools_project_sync_vst3.cpp` 原生测试中替换授权范围。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

<a id="javascriptとpythonで同じsqliteの保存記録を照合"></a>
## 用 JavaScript 和 Python 核对同一 SQLite 保存回执

从 develop cc5d0a7d 开始，独立 JavaScript 与 Python 进程依次打开同一个 SQLite 文件，用不同操作 ID 保存同一乐曲，并双向核对对方的保存修订。重复同一操作，存储修订保持为 2。实际 DAW 和普通文件的保存恢复尚未验证。下一步在 `examples/sdk/daw-extensions/shared-session-processes.mjs` 保存前持久化操作身份，并验证协调器在响应发出前停止时能否查询保存回执。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

<a id="保存応答を失ってもsqliteの操作記録から確定を確認"></a>
## 保存响应丢失后从 SQLite 操作记录确认提交

从 develop 1dc96a70 开始，JavaScript 和 Python SQLite 适配器同时提交检查点和保存回执。JavaScript 示例丢弃响应后通过一次查询确认原写入，无需重发。即使另一协调器后来保存，也可取得该操作的修订。两种语言验证操作 ID 不匹配及回执创建失败时的原子回滚。TypeScript 构建、83 项 JavaScript、72 项 Python 测试与四种语言参考核对通过。实际 DAW 和普通文件尚未验证。下一步用 JavaScript 和 Python 核对同一 SQLite 中的保存回执。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

<a id="管理役が同じ保存先を使うときの上書き競合を検証"></a>
## 验证协调器共用保存目标时的覆盖冲突

从 develop 5f856bc8 开始，测试验证另一协调器先写入 SQLite 后，旧协调器的覆盖会被拒绝。即使另一进程将乐曲恢复为原始字节，因存储修订已推进，仍能检测冲突。正在编辑的修订 3、存储中的新内容和修订均被保留。运行 JavaScript 独立进程示例和两种语言的共享会话示例。实际 DAW 和普通文件的条件保存尚未验证。下一步模拟保存提交后立即丢失响应，并在重试前查询是否保存。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

<a id="管理役の再起動後に保存済みスコアから復帰"></a>
## 协调器重启后恢复已保存的乐曲

从 develop 452f9f8e 开始，JavaScript 示例在不同协调器进程运行。逐字节恢复 SQLite 中修订 2 的乐曲，未保存的修订 3 编辑没有出现。拒绝旧订阅 ID，新订阅从修订 1 开始。恢复前后 SQLite 修订不变。JavaScript 跨进程示例及两种语言现有共享会话示例通过。实际 DAW 尚未验证。下一步检查另一协调器先保存到同一 SQLite 存储时的冲突。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

<a id="daw拡張機能の共有セッションを独立プロセスで検証"></a>
## 在独立进程中验证 DAW 扩展共享会话

从 develop 0a728950 开始，JavaScript 参考示例分离编辑与效果器进程。曲名编辑后，效果器仅按最新修订重读段落时间。拒绝另一进程的订阅 ID、未授权编辑及延迟的旧视图。重新打开内存会话须重新订阅。运行 JavaScript 跨进程测试及两种语言的现有共享会话示例。下一步在独立进程重启协调器并从 SQLite 已保存乐曲恢复。实际 DAW 和正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

<a id="取消応答を失っても状態照会で受付を復元"></a>
## 取消响应丢失后从状态查询恢复受理记录

从 develop eb613209 开始，TypeScript/JavaScript 和 Python SDK 可返回提供方记录的取消受理。JavaScript 经认证本地 HTTP 与 Python 本地适配器均重现 SQLite 保存后立即丢失响应。重连后查询得知已受理，没有重发生成或取消，也未改变存储修订。运行 TypeScript 构建、Generation Exchange 的 9 项 JavaScript 和 5 项 Python 测试，以及两种语言各三个连接示例。真实服务、DAW 和分布式存储尚未验证。下一步将 `examples/sdk/daw-extensions/shared-session.mjs` 的参与方拆为独立进程。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

<a id="復帰した生成ジョブの状態照会と取消を認証付きhttpで検証"></a>
## 通过经认证的 HTTP 验证恢复作业的状态和取消

从 develop 6a906c54 开始，JavaScript 参考提供方接入状态查询和取消。拒绝无取消权限、超范围或不同用户的调用，SQLite 写入之前撤权也保持修订不变。有效取消记录受理，处理方确认后查询才返回 `cancelled`。运行两种语言的重启示例和 Generation Exchange 测试。真实服务、DAW 和分布式存储尚未验证。下一步模拟 SQLite 保存后响应丢失，并检查重新授权后能否查询到受理记录。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

<a id="認証付きhttpで再起動後の生成ジョブに復帰"></a>
## 通过经认证的 HTTP 在重启后恢复生成作业

从 develop 31a2f7cf 开始，TypeScript/JavaScript 与 Python 提供方 SDK 新增检查恢复授权的回调。TypeScript 构建、Generation Exchange 的 9 项 JavaScript 和 5 项 Python 测试及两种语言的重启示例通过。JavaScript 本地 HTTP 用新授权恢复同一作业，并拒绝过期、查询中撤权、不同提供方、歌曲范围或用户，以及请求字节变化。恢复未重复发送或改变 SQLite 修订。真实认证及 DAW 尚未验证。下一步在 `examples/sdk/daw-extensions/generation-ai-restart.mjs` 接入经认证的状态查询和取消，验证撤权后不保存取消。SDK 正式发布仍暂缓。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

<a id="クライアント再起動後も生成依頼を再送せずに復帰"></a>
## 客户端重启后不重发即可恢复生成请求

从 develop 55969c55 开始，SDK 在发送前保存请求身份，并使用新授权和原始字节查询既有作业。TypeScript/JavaScript 与 Python 示例启动独立客户端进程，受理响应遗失后恢复同一作业，不再发送或更新保存目标。拒绝认证主体或字节不同的恢复请求，以及重复发送已保存的请求。下一步在经认证的传输上核对撤权与重新授权。SDK 正式发布仍暂缓。 [图解与步骤](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

<a id="apiリファレンスの一覧を表に統一"></a>
## 统一 API 参考索引为表格

从 develop 32f69639 开始，TypeScript、JavaScript、Python、C++ 和 Rust 的分类、A–Z 及分领域 API 页面统一使用表格，列出 API 名称、使用场景和所得结果。公开成员及声明索引也表格化。重新生成四种语言阅读版，核对 GFM 分类与 A–Z 的说明一致，并以桌面和手机宽度渲染日语 Lite 分类。本阶段更新文档及生成程序。SDK 继续处理重启后的 AI 连接恢复。 [API 参考](../../../../sdk/reference/README.zh.md)

<a id="受理応答を失った生成依頼を再送せずに復帰"></a>
## 丢失受理响应后不重发即可恢复生成请求

从 develop 7dd51505 开始，TypeScript/JavaScript 和 Python 可以只读查询已保存的 Submission。SQLite 参考提供方受理请求后丢弃响应，客户端重连后恢复同一作业。拒绝不同 Submit 内容、其他请求者或其他消息的响应。恢复时未再次 Submit，也未更新保存目标。下一步在客户端重启后恢复授权与请求的关联。真实服务与 DAW 尚未验证。SDK 正式发布仍暂缓。 [恢复图解和步骤](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="sdkのai接続管理をgeneration-exchange-11へ接続"></a>
## 将 SDK AI 连接管理接入 Generation Exchange 1.1

从 develop c30c1448 开始，TypeScript/JavaScript 和 Python 新增固定 Submit 适配器。SQLite 参考提供方使用实际消息核对批准字节不匹配、拒绝不同响应 ID 或请求者、重连后防止重发，以及区分取消拒绝、受理和确认。实际服务认证、网络传输、实际 DAW 和协调器重启尚未验证。下一步验证受理响应丢失后恢复同一作业。SDK 正式发布仍暂缓。 [消息流与复现步骤](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

<a id="overviewのai接続図とsdkの共通接続管理"></a>
## 从全景链接 AI 接入图并共用 SDK 连接管理

从 develop 6788d9a5 开始，全景链接四种语言的连接图，TypeScript/JavaScript 和 Python 新增同进程连接管理器。模拟提供方验证超范围发送、其他调用方、断开后响应、重复发送、重连后查询同一作业及区分待确认与已确认的取消。下一步将参考适配器接入现有 Generation Exchange 消息。提供方认证、实际 DAW 连接及重启后恢复尚未验证。SDK 正式发布仍暂缓。 [图解](../../../OVERVIEW.zh.md#generation) · [参考示例](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

<a id="ai接続切断を共通仕様として草案化"></a>
## 起草通用 AI 连接与断开契约

从 develop 3d466939 开始，图解草案涵盖 DAW 和扩展的 AI 连接、发送权限、采纳候选、断开、取消和重连既有作业。核对了四种语言的图示与导航。本阶段不涉及 SDK 变更或真实服务连接。下一步使用模拟提供方重现撤权、丢弃延迟响应、确认取消和重连同一作业。 [AI 连接与断开草案](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

<a id="overviewの全体図にostf非対応dawでの利用経路を追加"></a>
## 在全景中加入不支持 OSTF 的 DAW 的使用路径

从 develop 95535fa3 开始，四种语言的全景与相关图说明外部 Core 或 OSTFP 经过兼容插件向 DAW 输出音频，并介绍多参与者的协调器及确认 OSTF Tools 编辑的兼容宿主。浏览器渲染了五张全景图，检查文字布局与导航。本阶段更新文档。继续进行产品间通信参考测试。 [OSTF 全景](../../../OVERVIEW.zh.md#daw-extensions)

<a id="ostf非対応dawで使うプラグインの動作を図解"></a>
## 图解插件如何在不支持 OSTF 的 DAW 中工作

从 develop 145ac026 开始，图解展示如何用外部 OSTF 生成歌声、在共享会话中通知修订和撤销，以及保存目标冲突。浏览器渲染了日语、英语、西班牙语和简体中文的 12 张图，并检查文字溢出与重叠。规范草案、全景和 Tools 指南均链接到图解。本阶段更新文档。产品间通信和普通文件的条件覆盖仍待验证。 [图解指南](../../../guides/zh/external-ostf.md)

<a id="ostf非対応daw向けの共有セッションをsdkに実装"></a>
## 在 SDK 中为不支持 OSTF 的 DAW 实现共享会话

从 develop b6f74bd2 开始，TypeScript/JavaScript 和 Python 新增共享会话协调器。两种语言使用 Core 乐曲验证按权限读取、拒绝过期与重复提案、提交、撤销和重做、跨 SQLite 连接保存冲突与独立 .ostf 另存。更新了时序图、公开 API 索引、参考和示例。实际 DAW、产品间通信和普通文件条件覆盖尚未验证。下一步拆分参考会话进程，将订阅绑定到连接以验证撤权与重连。SDK 正式发布仍暂缓。 [图示与复现步骤](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

TypeScript 构建、现有 14 项 Tools 测试、Python 的 12 项 Tools 测试、读取与同步参考示例、公开 API 索引重新生成和核对，以及规范与示例链接检查均通过。

<a id="ostf非対応dawでのファイル保存とプラグイン間共有を策定"></a>
## 定义不支持 OSTF 的 DAW 中文件保存与插件间共享

从 develop 7009b07f 开始，草案说明独立导入、文件交换与共享会话，明确加入协调器、编辑与撤销、保存冲突及引用素材保留。已核对四种语言导航与进度 JSON。SDK、传输及外部保存实现尚未验证。下一步按草案一致性测试，使用两个参考客户端与协调器重现保存冲突。 [共享会话草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

<a id="daw拡張機能の読み取り同期プロファイルを具体化"></a>
## 明确 DAW 扩展读取与同步配置

从 `develop` 的 `02997877` 开始，定义了修订 1 的请求、授权、读取和结束操作、Source Tick 时间范围、部分视图与权限撤销。成功构建 TypeScript SDK 0.12.0-dev.0。运行 `node examples/sdk/daw-extensions/read-sync.mjs` 验证独立文件导入、分别获取歌词和段落、提交与撤销、丢弃旧响应、撤权、重连和有效空视图。现有 Tools 同步示例也通过。

实际歌声与音频处理、VST3 与 M4L 传输及回写宿主尚未验证。下一步检查 `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` 的读取契约，并在独立原生参考客户端重现范围、旧响应与撤权测试。 [图示与步骤](../../../../examples/sdk/daw-extensions/README.md)

<a id="daw拡張機能のostf相互運用を草案化"></a>
## 起草 DAW 扩展的 OSTF 互操作规范

从 `develop` 的 `a5d84237` 开始，草案定义了文件导入、宿主读取、同步与编辑提案，涵盖歌唱音源、效果器和 M4L 的读取权限、播放时切换状态以及宿主提交和撤销。核对了四种语言导航、草案与指南间的相对链接和 STATUS.json 语法。本阶段不涉及 SDK 变更及新连接的运行验证。下一步按一致性测试表在同一项目中验证音源和效果器的读取与同步。

[DAW 扩展互操作规范草案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## 用五张图说明 OSTF Tools

以四种语言图解发现与协商、编辑提交、同步、VST3 传输和保存位置。

[OSTF Tools 如何工作](../../../OVERVIEW.zh.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## 将 OSTF Tools 的同步客户端应用到 SDK

TypeScript 和 Python 工具方面添加了基于最新修正的重新获取、旧回复破坏、切断时视图禁用。在两种语言中,运行相同的和谐编辑和Undo,并确保旧回复或其他订阅回复没有进入显示视图。事实VST3也确认了旧回复拒绝、重复通知、阅读权限更改的重新连接。正式发布保留。

[工具侧的同步程序](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## 将 OSTF Tools 的同步主机应用到 SDK

添加了 TypeScript 和 Python 的订阅、修改通知和扫描图。即使编辑了 harmony,同时保持笔记侧的选择,内部的 harmony 也被更新,Undo 也确认在两种语言中将作为新的修改。正式发布保留。在Windows上打开相同的VST3两次,并确认编辑和Undo的视图都将更新。在独立的DAW中保持确认。

[项目同期规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## 打开OSTF Tools的项目同步

添加了通知所有订阅的工具,无论屏幕显示范围如何,同一项目的变更的规格。每个工具都会自动更新允许的背景数据,旧的建议无法确定。SDK 订阅处理和连接到 VST3 尚未实施。

[项目同期规格](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## 向第三方DAW公开接受程序

将外部主机连接到实际VST3的共同考试,使DAW的存储、重新录制、Undo能够合并。参考主机连接到外部入口,检查了测试器。第三方DAW的合适性结果在该DAW的适配器进行同样的考试。

[第三方DAW的考试程序](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## 真实的VST3的共同建议和SQLite的Undo验证

从匿名的Windows VST3接受了3操作的共同IID的建议,并在单一Core和OSTFP比较。Python 参考主持人重新连接 SQLite 并确认拒绝旧修正,Undo 后原始一致和其他项目的维护。在第三方DAW中,仍然有同样的测试输入的实际编辑和连接到Undo并验证的项目。

[VST3考试的重复程序](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## 共用OSTF Tool 连接两个参考主机

同样的测试工具连接到JavaScript和Python的参考主机,并将单个分数与OSTFP编辑、重新阅读、Undo比较。接下来,我们将检查共同建议的实际插件转移和独立DAW存储和连接到Undo。

[2 主持人重建程序](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## OSTF Tools 编辑文件

兩個DAW定義了同一工具的筆記操作和音層添加的共同合同,以確定、保存和重新閱讀。接下来,将共通路径连接到参考主机,并使用相同的工具与输入进行两位主机的结果比较。

[编辑档案](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## 冷冻和解除保存规格

定义了 Production Session 的冷冻状态、列车参考、保持原行的交换、解除和失败时处理。结构测试以 JSON 图表的碎片进行。SDK实施和实音之旅考试是下一个项目。

[弗里斯特](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## 制作四语言 JSON 结构图并核对格式清单

生成英语、日语、西班牙语和简体中文的完整字段图。索引收录规范的 19 个格式系列及 7 个固定 JSON 入口。在原有 57 个架构之外增加了 13 个开发草案及 OSTF Tools 运行时消息图。

已确认四种语言的行号和引用目标一致。本次文档改动未运行 SDK 测试。今后更新架构时，同时更新变更说明的翻译和字段全图。

[打开 JSON 字段全图](../../../OVERVIEW.zh.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## 将全部 JSON 参数生成为静态规范图

静态图包含完整层级、架构说明和引用编号。索引提供各格式与跨文件引用图。

[JSON 参数静态图](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## 从架构生成相互链接的 JSON 树

生成器为当前版本创建可浏览的参数树。可选离线包加入 5.4 基线固定的全部架构。

[JSON 参数树](../../../OVERVIEW.zh.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## 图解 MIDI、乐谱转换与插件状态

六张图说明 MIDI 2.0、表情、DAWproject、MusicXML、乐谱标记与插件状态。提案保留原标记并记录生成播放值的决策。

[转换与播放设计](../../../guides/zh/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## 图解歌唱数据与编辑器交换

三张图说明声部时序、演唱表情和传给 Synthesizer V 或 VOCALOID 的设计。原生项目转换及来回验证尚未完成。

[DAW](../../../guides/zh/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## 图解作品与项目的 JSON

图中用真实样例区分作品 tick、相对片段的音符位置、原音采样帧和 ZIP 素材绑定，也标出了运行时走带、反复演奏、录制选段及自动化。

[DAW](../../../OVERVIEW.zh.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## 追踪轨道数据与混音器的连接

四种语言的图说明轨道、MIDI、歌唱、音源、录音输入、混音控制与总线的关联。示例包含同一通道的直接输出和发送。

[DAW](../../../OVERVIEW.zh.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## 将两个通道发送到同一总线

旋律和录音都发送到同一并行总线。整个混音器的发送 ID 须唯一，停用的发送也遵守此规则。报告用 duplicate-send-id 标出后出现的重复项。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## 说明人声轨道与原生服务器请求

总览将旋律、和声人声、显示歌词和发音对应到字段。C++ 打开 OSTFP，Rust 打开 Core，两种示例都向浏览器返回曲名和轨道名。

[DAW 轨道](../../../OVERVIEW.zh.md#daw-tracks) · [服务器请求路径](../../../OVERVIEW.zh.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## DAW 轨道与主通道的保存位置

总览图将五类 DAW 轨道对应到 Lite、Core 和 Production Session。含制作文档的示例将旋律与录音送至同一个主通道，仅含 Core 的示例没有制作文档。Windows 上无图形界面的 C++ 和 Rust 示例读出了相同的曲名和轨道名。Web 接口由应用提供。

两张图均已用四种语言渲染，文字均位于面板内。读取 Core 原始速度的实现通过了 Windows、Linux 和 macOS 上的全部五项 CI 作业。

[DAW](../../../OVERVIEW.zh.md#daw-tracks) · [SDK](../../../OVERVIEW.zh.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## 按保存的速度计算音频边界

在 Windows 上，C++ 和 Rust 示例分别通过 65 项检查，包括与原始十进制数独立算出的分数对比及拒绝无效输入。两个 C++ 示例共用文件读取代码后，录音素材识别示例的 54 项检查也全部通过。

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## 在音频选区边界保留帧的小数部分

Rust 读取原始十进制速度，在 44100 Hz 下测得首个源 tick 为 441/10 帧、两拍为 63504/1 帧。Windows 库测试通过 22 项，跳过 10 项需要外部样例的测试。示例程序的结果符合 112 个 C++ 参考向量和 72 个独立计算的分数时长。

Lite 扩展名修订的五个 CI 作业已在 Windows、Linux 和 macOS 上全部通过。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

C++ 概览以 double 保存 BPM，帧数分数精确对应此存储值。在 480 PPQ 和 44100 Hz 下，120.1 BPM 的一个 tick 在 C++ 概览中为 64651283713228800/1408547695956241，Rust 从源文件读取则为 55125/1201。120 BPM 时两者都是 735/16。

<a id="liteの曲を-ostfl-で保存する"></a>
## 将 Lite 歌曲保存为 .ostfl

6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

两个 SDK 展开了五个重命名样例和一个 5.4 原版样例，得到相同的歌曲内容。六个样例用 Python CLI 往返转换后内容一致。五个重命名文件的 SHA-256 均保持原值。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## 在 Rust 预览版中计算选区时长

Rust 预览版测得跨越 62.5 和 125 BPM 的两拍共 1.44 秒。Windows 库测试通过 20 项，跳过 10 项需要外部测试样本的用例。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## 试用两个 3/4 拍小节

两种安装后的 SDK 均展开了图示的两个 3/4 拍小节，并还原了相同的音乐数据。Python CLI 报告与实际输入输出字节一致。每种 SDK 还验证了九个用例，涉及重复键、数值舍入、修改 ID、超出段落的音符时值，以及歌曲语言与歌词语言的区别。

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## 切换歌曲后仍可识别转换来源

验证了五种公开 JavaScript 转换操作和一次项目导出拒绝。通过继承的 getter 提供 URI，并在调用后切换文件。每份报告仍记录初始选择和项目中的 Score 路径。

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## 根据打开的文件选择导出操作

两个 SDK 现在分别声明独立 Score 和仅含 Score 项目的有限转换能力。两种语言各通过两项能力声明与选择测试。先前超时的 CLI 测试使用相同的安装包重新运行后通过。另一项 JavaScript 检查发现，导出期间切换文件会把新 URI 与原 Score 指纹关联起来。下一步将保存调用时的输入和输出 URI。

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## 从仅含 Score 的项目导出四个和弦

JavaScript 和 Python 从 music/rehearsal.ostf 中导出四个和弦，逐项记录允许省略的字段。测试覆盖语言列表未经授权、项目 ID 不符和存在附属文档三种拒绝情形。输出指纹按各 SDK 实际生成的字节计算。TypeScript 严格类型检查下可以访问完成报告中的省略项。

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Lite 导出被拒绝时保留原曲

只允许省略副标题时，原先两种 SDK 仅返回语言列表的位置，没有拒绝报告。开发版现在记录完整输入的身份、请求的策略和剩余的拒绝原因。JavaScript 和 Python 各通过三项针对性回归测试。四种语言的指南复用相同和弦进行图。下一步将该投影扩展到仅含乐曲的可省略封装，同时验证原始项目身份和乐曲成员路径。

在 Windows 上，安装后的 npm 包和 wheel 返回了相同的拒绝报告。示例 Score 和报告均通过各自的模式验证。在仅含 Score 的项目中，两种严格转换均识别了归档文件，并在子目录中的 Score 内定位到副标题和语言列表。

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [从 Core 转为 Lite](../../../guides/zh/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## 候选版测试统一使用已安装的验证器

在 d15fae7c，混合位深示例与双向审计交换通过全部五项 CI。9b6edad0 新增的隔离测试调用了源码树中的验证器，但 Linux 环境未编译源码。修正后，图和审计检查均使用待验证 npm 安装包中的验证器。

修正测试后，Windows 本地安装包验证已通过。根据维护者的选择，本次仅在 develop 分支开发，正式发布暂缓。

下一个 Lite 里程碑已复现一个问题：输入同时含副标题和语言列表，但调用方只允许省略副标题。SDK 返回了语言列表的位置，却没有提供能标识输入的拒绝报告。下一项检查将核对输入身份、请求策略、拒绝原因以及没有生成 Lite 输出。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## 保留微弱差异并固定 SDK 候选版范围

在 d15fae7c 中，先计算 33 个最大差值，再计算 34 个单步差值，得到的均方根为 1.4036199695327995。在容差 1.4036199695328 下，调换样本对的顺序竟会改变判定。修正后两种 SDK 以两种顺序均得到 1.4036199695328022，与整数和 Decimal 独立计算一致。安装包验证现包含完整观测回归测试。

从干净提交验证 SDK 0.11.0 候选版。在三个 CI 环境核对安装包身份、能力声明、两个 PCM 示例和双向审计交换，检查源码 ZIP 及校验和。固定候选版内容后继续开发计划内的下一项通用操作。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## 跨 SDK 交换声道数不匹配的审计记录

Windows 上安装的 JavaScript 和 Python SDK 分别为含 24 位立体声录音和 16 位单声道参考的测试项目生成了审计记录。两个验证器均核对了对方保存的记录、项目和两份录音的标识，并拒绝六种无效输入。未计算峰值差或均方根。四种语言的指南通过两个帧的样本解释了停止比较的原因。

dedc7a76 的分发 CI 发现三个生成的 API 页面仍指向旧测试，未指向新的可运行示例。已重新生成这些页面及各语言版本。下一步验证干净提交的分发任务，并按既定录音比较范围固定候选版。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/zh/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
