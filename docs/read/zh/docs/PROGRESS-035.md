<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-035.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-035.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-035.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-035.md)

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

[全部记录](PROGRESS.md) · 3401–3500

<a id="受け渡し資料を開く前に審査済みostfpを照合"></a>
## 在读取交付文件之前核对已审查的 OSTFP

JavaScript 接收宿主现在会在尝试读取缺失的暂存文件或预设前，在与 Python 相同的位置拒绝已改动的 OSTFP。Windows 的三项测试覆盖了保留已有输出、使用已安装 npm 包完成已审查交付、使用原有命令交付状态，以及宿主检查点与撤销。

<a id="ostfpの読込拒否時にサイドチェーン収録の検証を中止"></a>
## OSTFP 无法读取时停止重放侧链录制

Python 和 JavaScript 接收示例会在读取受阻时停止打开播放证据。若配置要求重放验证，诊断会报告选中的图。Windows 上使用已安装的候选 npm 包通过 11 项测试。CLI 实测保留了原始归档和单独核验的乐谱概览。SDK 1.1.18 完成发布核验前，此修改在另一分支管理。

两个接收示例均验证了来自两个独立宿主的同一份 96,000 帧录制。重放策略接受了已记录的 PCM 与时序。由于其中一个宿主记录到回调活动，零活动策略仍拒绝实时执行。原始 OSTFP 和已核验的乐谱保持不变。

<a id="sdk-1118の公開候補を準備"></a>
## 准备 SDK 1.1.18 候选版

SDK 1.1.18 已正式发布。重新下载的 8 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.18) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49874943241) · [发布记录](../../../releases/receipts/SDK-1.1.18.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.18/OSTFP-external-asset-acceptance.json)

SDK 1.1.18 候选版汇总了外部素材授权、ID、SHA-256 诊断和混合恢复功能，适用规范仍为 OSTF 6.0.0。分发流程会与 SDK 1.0.0 及已发布的 SDK 1.1.17 比较兼容性。发布以候选提交的实测结果为依据。

<a id="開封時に外部素材のsha-256欄の誤りを特定"></a>
## 在打开时定位格式有误的外部素材 SHA-256 声明

在 Windows 上，C ABI 1、Python 和 JavaScript 对过短、大写和数字形式的 SHA-256 报告了相同的素材 ID 与清单位置，并保留了原始归档和已验证的乐谱概览。旧 C 客户端通过原有入口拒绝了全部三种无效输入。同一轮测试覆盖了可选预设的四种状态及多诊断恢复。接下来比对 Windows、Ubuntu 和 macOS 的 CI 结果。

## OSTF Source Separation

从 35ebe86f6 在 codex/stem-hpss 实现离线 HPSS。Windows x64 通过 Clang 23.1.6 Release CTest 和 Python WAV 往返测试。在 sdk/source-separation 构建后运行 ctest --test-dir build -V。下一步用独立录音测量串音。

<a id="インストラメントの実機再生とpressure未伝達の対照を保存"></a>
## 保留设备播放及压力未送达的对照记录

Python 与 JavaScript 的 Project Sync 参考示例在同一修订上将编辑授权改为只读。两者均拒绝旧订阅和新订阅的编辑，并保留工作文件、通知状态以及重做。

Windows x64 的 REAPER 验证适配器在可以重做时撤销了编辑权限。两次拒绝前后的 DAW 音符和已保存修订一致，重做和重新打开后的 OSTFP 也逐字节一致。现场采集和离线检查验证了 11 个阶段和 7 个文件。其他 DAW 的应用和撤销流程尚待实测。

第二个宿主 Transit 使用相同提案，应用、撤销、重做及重新打开后的 OSTFP 均与 REAPER 逐字节一致。修订 3 上的两次拒绝保留了音符、已保存的数据和撤销历史。Transit 串行处理已保存的提案。实时 Tool 协商和并发编辑下的原子提交仍需另行验证。

验收 ZIP 可以包含两个 DAW 的 Project Sync 记录和比较工具。离线重放使用随附 SDK 核对拒绝结果、历史和保存点，无需启动 DAW。若用撤销阶段的文件替换重新打开后的 OSTFP，打包阶段会拒绝。

Transit 的外部适配器与独立 Tool 进程完成能力协商，并取得修订 1 和 3 的提案。Tool 在启动时撤回操作后，适配器在请求提案前就拒绝了它，并保留原生音符和撤销历史。两次权限拒绝，以及应用、撤销、重做和重新打开后的 OSTFP，均与 REAPER 的记录一致。

Transit 检查预览后，另一个进程将力度从 90 改为 103。未复查时，旧提案将其覆盖为 80，撤销后恢复为 103。复查拒绝了已变更的选区，也能在力度恢复为 90 后检测到历史已推进。拒绝均保留了音符、历史与已保存文件。要求 DAW 原子检查修订的操作仍会被拒绝。

验收 ZIP 可重放 Transit 的交错编辑对照和 REAPER 的 DAW 内修订检查。验证涵盖旧提案的覆盖、复查拒绝、DAW 提交时拒绝以及撤销和重做。打包前拒绝修改过的提案和原生观察记录。

Windows x64 的 REAPER 验证适配器在可以重做时撤销了编辑权限。两次拒绝前后的 DAW 音符和已保存修订一致，重做和重新打开后的 OSTFP 也逐字节一致。现场采集和离线检查验证了 11 个阶段和 7 个文件。其他 DAW 的应用和撤销流程尚待实测。

SQLite 参考宿主现在会在启动 Tool 之前核对重新打开的 OSTFP 工作副本。即使并发保存的内容相同，也会在初始化和预览阶段检查修订并拒绝旧修订。

只有两个音符都在同一 Group 和通道发音时，MIDI 2.0 Pressure 对照才会改用另一个 Note Index。复验分别报告文件保存后稳定存在的损失、回调中收到的七个数据包，以及未传递的独立对照。

验收 ZIP 包含单实例 VST3 音符 ID 与重开后的数字输出。以 SHA-256 检查宿主和保存项目的独立性。若哈希相同，仅修改报告大小的对照会被拒绝。

验收 ZIP 已包含同音高重叠音符的乐器实测记录。复验核对已授权的预设、音符起止、首个音符的 Pressure 和未处理的第二声部。原生 Pressure 路径与独立实例增益编辑在误差范围内一致，缺少 Pressure 的对照会复现不同的音频。

Package C ABI 与 Python 接收示例核对了同一 OSTFP 的外部素材。缺少可选 WAV 时，保存的渲染仍可使用，该 WAV 的独立区间未解析。已审核的 WAV 可以解析该区间，修改后的 WAV 则被拒绝并指向 Manifest 的摘要位置。重新打包后素材仍匹配，原归档审核失效。

验收 ZIP 现已包含独立宿主的原生项目、相对路径素材、三次渲染和位置拒绝记录。解压后将素材与 OSTFP 生成的参考核对，并重新计算重开和移动后的波形一致性以及指定位置的不一致。

Windows x64 上的 LMMS 将 OSTFP 中的两个音频素材保存为原生项目。通过相对路径引用素材，并比较原始项目、重开的包和移动后的包的 96,000 帧立体声 PCM 与静音区间。两个片段的内部波形均晚于参考一帧，严格位置校验拒绝了这些导出。

启动前检查现在会将本地 DAW 可执行文件与验证记录核对。Windows x64 的 Transit 和 REAPER 可执行文件分别与各自记录一致。对照试验选用 Transit 核对 REAPER 记录，在启动前即被拒绝。REAPER 命令行导出在 35 秒内没有生成 WAV。

验收 ZIP 现在可以复验原生宿主的启动前检查和已保存的渲染。已批准的 OSTFP 可以通过检查，产生相同音频的重新打包版 OSTFP 会返回 `SDK.STALE_ARTIFACT` 。复验会核对保存及重新打开的项目、关联素材、全部 54,128 帧波形和静音区间。解压后可在没有 DAW 和音频设备的环境中执行复验。

新增启动原生宿主前的预检。在 Windows x64 上，独立的 Transit 进程分别打开保存后和重新打开的项目，并与参考波形核对了全部 54,128 帧立体声 Float32。生成相同音频的另一 OSTFP 在第三次启动前被拒绝，已有 WAV 的哈希保持一致。

本机 DAW 捕获复验可以通过哈希固定已验证的报告。OSTFP 或交接凭据不一致时，会在读取 DAW 文件之前拒绝。已复验保存的 Transit 和 REAPER 捕获，并核对验收矩阵中的 188 个文件。

接收示例现在可以把此前导出的 DAWproject 与当前 OSTFP 进行对照。Windows x64 上的 Chromium 两次打开已验证的文件，每次均有 54,128 帧 PCM 与预期一致。修改过外部 WAV 的文件在启动浏览器前被拒绝，原始 ZIP 得以保留。

为 Windows、Linux 和 macOS CI 增加了独立 C 调用程序，测试迁移安装位置后的 Package C ABI。Windows 本地运行通过五个用例和两个对照。Linux 和 macOS 的 CI 结果仍待确认。

Windows x64 C ABI 预览可以与 C 示例、头文件、导入库、测试素材和许可证一起加入验收 ZIP。已从另一个解压目录核对完整 ZIP。修改预期诊断的对照即使重新计算哈希也被拒绝。

OSTFP 外部素材预检新增 C 接口。独立的 C 示例在 Windows x64 加载已安装的库，核对了五个用例的诊断和原始归档标识。还验证了缓冲区不足或输入错误时会保留调用方的输出。

Rust 预览加入了 OSTFP 外部素材预检。在 Windows x64 上使用与 C++、Python 和 JavaScript 相同的测试素材，核对了五组诊断、原始归档标识、可选素材缺失和输入 ID 重复。

C++ 预览加入了外部素材预检。Windows x64 参考实现在五个用例中与 Python 和 JavaScript 的预期诊断及归档哈希一致。还验证了可选素材缺失和输入 ID 重复。新旧读取器在两个乐谱测试中的结果一致。

OSTFP 预检在一次调用中报告能够检查的外部素材阻塞项。Python 和 TypeScript 对两个必需文件缺失、两个哈希不匹配和一个未声明的 ID 得出了相同结果。原有读取和验证会返回首个拒绝原因。提供正确素材后保留了归档原始字节和备用音频。试听报告了与请求范围重叠的另一音频区域及其位置。

现在可以通过验收矩阵和验收 ZIP 回放两个宿主的 44.1 kHz CLAP 采集。素材保留立体声节目、单声道检测信号、OSTFP 图及各宿主输出模式。回放使用随附的 Python 和 TypeScript SDK 重新处理保存的图。

现在可使用 WASAPI 数据包的设备位置独立检查信号区间内的帧连续性。48 kHz 端点采集在启用效果的试验和两次对照中均含连续的 8982 帧。进程采集的设备位置不变，因而未能验证位置连续性。时间戳重叠仍阻止严格对齐。

在第二个独立的 Windows DAW 中从新建工程配置了音轨和侧链。44.1 kHz 软件输出的处理器回调与第一个 DAW 通过真实音频设备播放的同一项目区间逐字节一致，共 8191 帧。两者分别以 441 帧和 1024 帧为块处理。

在同一个 DAW 和设备上关闭效果器后，将侧链试验的 44.1 kHz 预期波形播放两次。两次 48 kHz 进程与端点录音均复现了数据包时间戳重叠。按各自的信号起点对齐后，在 8982 帧内进程录音最大差为 1.79 × 10⁻⁷，端点录音为 2.24 × 10⁻⁸。44.1 kHz 的 CLAP 处理器输出仍逐字节一致。

同一次 Windows 播放取得了 44.1 kHz 的 CLAP 输出，以及 48 kHz 的进程与音频端点录音。回调中的 8191 帧与预期 PCM 逐字节一致。两条数字录音对应同一进程和采集开始时钟，但数据包时间戳重叠，无法严格对齐。仅对齐信号起点后，PCM 仍存在差异。

新增 44.1 kHz 验收素材，包含不同的左右节目声道以及带静音段的单声道检测信号。两个 SDK、C ABI 与 CLAP 参考宿主的 8191 帧 Float32 输出逐字节一致，改变分块也保持相同输出。验证工具拒绝左右调换、混成单声道、声道复制、检测信号缺失以及一帧偏移。

在一个 Windows DAW 中使用音频设备以 44.1 kHz 实际播放时，19 次回调覆盖的 8191 帧也与预期 PCM 逐字节一致。处理器调用最长为 124.3 微秒。第二个 DAW 在 WASAPI 共享模式下以 48 kHz 运行，其 44.1 kHz 软件输出未提供播放位置。

使用相同的输入和设置，将两个独立 Windows DAW 留存的 CLAP 侧链输出与保存的 Portable DSP 图进行比较。48 kHz 下的 131,069 帧逐字节一致，覆盖舍入为 Float32 的 Python 和 TypeScript 输出、复用各宿主块边界的 C ABI 输出以及 CLAP 回调。测试使用已留存的实机观测。

在 Windows x64 上，将相同的立体声节目和单声道检测信号送进 Python、TypeScript 的保存图、C ABI 和 CLAP 参考宿主。44.1 和 48 kHz 下，Float32 路径与独立计算结果的最大误差为 1.416 × 10⁻⁸。测试在新进程中恢复 CLAP 设置，确认一次处理四帧和按 1、2、1 帧处理时的 PCM 一致，并确认检测静音时输出原始音频。分发工作流已为 Windows、Linux 和 macOS 加入回放测试。本地验收 ZIP 核对了 810 个文件的哈希，并在隔离安装随附的 SDK 1.0.0 后复现了两种采样率的 PCM。

静态 DSP 侧链与连接诊断已能定位保存的输入和连接。19 个共用用例覆盖直接连接和单位增益矩阵的输出、省略可选输入时的静音，以及缺少必需输入或错误接线的拒绝。两个 SDK 对新增的 13 个位置给出一致结果，并保留了此前的代码、消息及成功时的 PCM。C ABI 对同一单声道检测信号分别以一个块和三个块处理，得到相同输出。

Python 和 TypeScript 的静态 DSP 渲染器现在可以定位增益、延迟及双二阶滤波器的错误。共用试验选择保存文档中的第二个图，验证两个 SDK 返回相同的十个字段或节点 JSON Pointer。十六个用例的诊断代码、消息和成功输出的 PCM 均与旧 SDK 一致。

新增了机器可读目录，为静态 Portable DSP 的增益、延迟和双二阶滤波器记录保存字段、单位、范围及归一化控件映射。Python 和 TypeScript 的 16 个共用用例结果一致，包括六项输出、九项无效或缺失字段拒绝，以及一项历史内存超限拒绝。四个双二阶用例也与 C ABI 一致，包括接受用例的 Float32 输出及稳定边界拒绝。

验收 ZIP 的重放结果已绑定到候选 npm 和 Python 软件包及版本源码验证。同一版本号但软件包字节不同，或解压文件与原始 ZIP 不一致时，命令会拒绝。Linux 版本验证会检查源 ZIP 是否包含重放脚本及其输入。

SDK 验收 ZIP 现可附带播放位置跳转及备用音源取消的验证材料。解压到其他目录后可以临时安装包内 SDK，并用所附脚本重新核对已保存的音符、乐器波形、DAW 主输出及 WASAPI 回录。

当新的跳转替代原跳转时，工作线程可以中断此前的音源准备。在 256 帧设备测试中，第一次准备在处理 12,288 帧后中止，随后重置备用音源以准备新位置。在 12 个块即 64 毫秒内到达指定边界时，采用了最新的目标。验证按实际准备区间比对了音符日志，还确认乐器输出与 DAW 主输出一致。

在 256、512 和 1024 帧三种条件下，同时采集了 DAW 主输出、WASAPI 回录及乐器输出。各条件的主输出均与乐器输出一致。进程回录和数字端点在相同区间出现差异，涉及的帧数分别为 4826、734 和 1245。在 256 帧下，原有准备时间不足，参考实现跳过此次切换并保持播放。新增了以毫秒指定最低准备时间的设置。设置为 240 毫秒后，复测成功采用最新的跳转目标。

在两个 Windows DAW 播放期间，宿主连续发出了两次位置跳转。首次准备结果被丢弃，乐器只在最新跳转所对应的块边界切换。在 48 kHz 下，两个宿主的乐器输出与独立计算的波形一致，最大误差在 1.115e-8 以内。WASAPI 进程回录和数字端点在一个宿主上一致，在另一个宿主上仍有差异。下一步将差异与数据包时刻对齐，查明差异在 DAW 输出路径中的发生阶段。

两个 Windows DAW 在持续播放中，通过试验适配器向前和向后切换预备好的 VST3 实例。记录等待区间及实际切换点，并将乐器输出、进程采集和数字输出分别与独立计算的波形核对。向后切换后，两个 DAW 在同一源区间的乐器输出逐字节一致。

新增在独立线程准备 VST3 定位目标的参考试验。准备期间，原乐器继续播放。控制侧收到音频侧的回执后才复用槽位。在 44.1 和 48 kHz 下，向前与向后切换的输出均与连续播放逐字节一致。

新增使用两个 VST3 乐器实例的参考试验。目标未准备好或不匹配时继续当前播放，在 44.1 和 48 kHz 下分别验证了 512 帧。随后切换到准备好的实例，定位后的立体声与连续播放逐字节相同，旧世代的消音事件被拒绝。

从两个音符重叠且其中一个已应用 Volume 的位置播放前，先恢复乐器状态。两个 DAW 在 44.1 kHz 的 5,513 帧与 48 kHz 的 6,000 帧上，输出均分别与连续播放逐字节一致。

VST3 乐器的停止与重启也通过了 44.1 kHz 验证。两个 DAW 分别使用 256 帧和 441 帧的处理块，重启后的 9,188 帧乐器输出逐字节一致。44.1 kHz 采集位于乐器处理之后。保留的 WASAPI 数字输出结果对应 48 kHz。

两个 Windows DAW 在仍有音符发声时停止，并使用同一个已加载的 VST3 乐器从头播放。一个 DAW 停止时仍有两枚音符，另一个仍有一枚。重新播放时复现了音符 ID 和 Volume 变化。两个 DAW 重启后的 10,000 帧进程采集逐字节相同，数字输出采集也逐字节相同。

在两个 Windows DAW 的初次播放及重新打开工程后，测量了 82 次 VST3 乐器处理调用，并与数字采集核对。最长调用耗时 107.9 微秒。观察范围内的 CRT 分配和释放计数以及进程 I/O 计数均无增长。播放前的对照测到了乐器组件的创建和释放以及一次同步模块读取。

同一项验收试验可重放两个 DAW 的 VST3 乐器初次播放和重新打开后的采集，并核验同音高音符的起止与各音符的音量变化。四次 10,000 帧的进程采集相互逐字节一致，四次数字端点采集也相互逐字节一致。移动证据后仍复现了同样的结果。

Windows 适配器试验核验了一台 VST3 乐器中同音高的两个重叠音符，覆盖数字输出。开头的 12,000 帧静音避开了播放启动时的音量变化。Volume 仅作用于 ID 17，两枚音符分别结束，新进程重新打开已保存的工程后复现了结果。

验收矩阵保留两条输出一致的播放路径，分别采用音符压力和隔离实例增益。一个 DAW 保存了压力事件，但该事件未送达乐器，数字端点输出与干净参考一致。重放分别核验两条路径和未送达对照。 [复现步骤](SDK_ADOPTION.md#verify-two-overlapping-instrument-voices-through-device-playback)

<a id="同音高の2声部と片方だけの表現を実機再生で照合"></a>
## 通过设备播放核对同音高声部与定向表情

两个实例播放同音高的重叠音符，且只改变先发声的一部。两个 DAW 分别发送音符压力与隔离实例增益变化，未受影响的声部与其独奏参考一致。每份 12,000 帧进程采集均与离线参考逐字节一致，设备端点输出在实测电平下处于容差范围内。 [复现步骤](SDK_ADOPTION.md#verify-two-overlapping-instrument-voices-through-device-playback)

<a id="clapの処理計測を受入マトリクスに保存"></a>
## 在验收矩阵中保留 CLAP 处理器测量

矩阵保留两个 DAW 的 CLAP 处理器 PCM、回调时间和耗时、Debug CRT 与 I/O 校准记录以及数字输出采集。迁移后可重新验证处理器参考区间、校准有效性和两路输出。 [复现步骤](SDK_ADOPTION.md#measure-clap-sidechain-processing-on-a-device)

<a id="2つのdawでclapサイドチェインの処理時間と資源使用を測定"></a>
## 在两个 DAW 中测量 CLAP 侧链处理耗时和资源活动

在 48 kHz 下，两个 DAW 的 CLAP 处理器输出都与全部 131,069 帧参考 PCM 逐字节一致。480 帧块的最长调用为 354.2 µs，512 帧块为 184.9 µs。两个试验中的 Debug CRT 分配和释放均为零。宿主进程记录的其他 I/O 分别为 17 次和 0 次，活动来源和阻塞情况仍待确认。 [复现步骤](SDK_ADOPTION.md#measure-clap-sidechain-processing-on-a-device)

<a id="clapの実機収録を受入マトリクスで再検証"></a>
## 在验收矩阵中复验 CLAP 设备播放采集

矩阵保留两个 DAW 的测试素材、模块、原始项目、进程采集和端点采集。将记录迁移到其他目录后，仍可验证进程 PCM 的逐字节一致性和端点输出的容差。 [复现步骤](SDK_ADOPTION.md#compare-marked-clap-sidechain-playback)

<a id="2つのdawでclapサイドチェインの実機出力を照合"></a>
## 在两个 DAW 中核对 CLAP 侧链设备播放输出

在 Windows x64 的两个 DAW 中，以 48 kHz 播放带位置标记的 CLAP 侧链素材。进程回环的全部 131,069 帧逐字节一致。设备侧数字输出在观测电平下也符合容差。每个采集的 274 个位置标记都没有偏移。 [复现步骤](SDK_ADOPTION.md#compare-marked-clap-sidechain-playback)

<a id="2つのdawの実機再生と開始フェードを受入マトリクスに保存"></a>
## 使用验收矩阵保留两个 DAW 的实际设备播放和起始淡入

验收矩阵将两个 DAW 结果一致的试验和其中一个 DAW 出现起始淡入的另一次试验保存为一项。迁移后仍可核对测试素材、项目、跟踪、回环 PCM 和记录的宿主标识。 [复现步骤](SDK_ADOPTION.md#compare-the-same-device-fixture-in-two-daws)

<a id="2つのdawのデバイス再生と開始フェードを照合"></a>
## 比较两个 DAW 的设备播放和起始淡入

两个 Windows x64 DAW 使用了相同的跟踪版 VST3 模块和测试素材。在第二个 DAW 中，素材随播放一起开始时，输出的前 512 帧产生了线性淡入。加入 4,096 帧前置静音后，两个 DAW 的处理器及进程采集均与参考逐字节一致，共 131,069 帧。设备侧采集在观测电平下也符合容差。 [复现步骤](SDK_ADOPTION.md#compare-the-same-device-fixture-in-two-daws)

<a id="wasapiの位置ずれをパケット時刻と照合"></a>
## 对照数据包时间戳核实 WASAPI 位置偏移

发生位置偏移的试验中，进程采集的数据包时间戳跳变了相当于 960 帧的时间，且未标记不连续。端点则报告了不连续和 864 帧的位置跳变。相关区间内 VST3 调用仍约每 10 ms 进行一次，处理器 PCM 与参考一致。验收矩阵可以复验完整试验和发生偏移的试验。 [复现步骤](SDK_ADOPTION.md#distinguish-endpoint-level-from-missing-frames)

<a id="wasapi出力のレベル差とフレーム位置を分離"></a>
## 分别测量 WASAPI 输出电平和帧位置

在 Windows x64 上使用带位置标记的侧链素材进行了两次设备播放测试。通过的测试中，VST3 处理器和进程回环逐字节一致。应用观测到的 −21.6058 dB 后，设备数字侧的全部 131,069 帧均在容差内。重试时 VST3 处理器仍一致，但进程采集和端点采集分别发生 −960 帧和 −864 帧的位置偏移，原因尚未确定。 [复现步骤](SDK_ADOPTION.md#distinguish-endpoint-level-from-missing-frames)

<a id="vst3のデバイス再生をwasapiで照合"></a>
## 使用 WASAPI 验证 VST3 设备播放

独立 DAW 以 48 kHz 播放时，VST3 处理器和进程回环均与参考 PCM 的全部 131,069 帧一致。首次试验中处理器输出一致，但进程采集缺失末尾的 8,544 帧。重试期间同时采集的设备侧数字信号在比较范围内出现了数据包不连续和波形差异。 [复现步骤](SDK_ADOPTION.md#compare-device-playback-with-wasapi-loopback)

<a id="vst3の再生記録を受入マトリクスに追加"></a>
## 将 VST3 播放记录纳入验收矩阵

验收矩阵可保留 44.1 kHz 和 48 kHz 的项目、输入 WAV、VST3 模块、PCM 和处理调用记录。复验时会核对输入、逐字节对照参考 PCM，并重新计算每次调用的耗时。导出和撤销仍由原有项目验证。 [复现步骤](SDK_ADOPTION.md#trace-the-vst3-processor-during-daw-playback)

<a id="独立dawのソフトウェア再生でvst3処理時間を記録"></a>
## 在独立 DAW 的软件播放中记录 VST3 处理时间

在 Windows x64 DAW 中播放 VST3 侧链，44.1 kHz 的 32,765 帧和 48 kHz 的 131,069 帧均与参考 PCM 逐字节一致。两种采样率分别记录了 70 次和 256 次处理调用，最长耗时为 25.0 和 27.6 µs。项目帧位置连续，测得的所有调用均在各自块时长内完成。测量范围为软件播放期间的处理器本体。

<a id="2つのdawのvst3書き出しとundoを受入マトリクスで再検証"></a>
## 在验收矩阵中重放两个 DAW 的 VST3 导出与撤销证据

验收矩阵保存两个 DAW 的项目、路由观测与 WAV，以及撤销证据。重放无需再次录制，即可将导出和恢复后的音频与参考核对。验证会拒绝重复的宿主标识、重复使用的重开进程 ID，以及不匹配的路由或项目。

<a id="2つの独立dawでvst3サイドチェインの再読込結果を照合"></a>
## 在两个独立 DAW 中核对 VST3 侧链重开结果

两个 Windows x64 DAW 使用相同的 VST3 二进制文件和检测信号。在 44.1 和 48 kHz 下，各 DAW 重开前后的导出 PCM 以及两个 DAW 之间的导出 PCM 均逐字节一致。第二个宿主还在 48 kHz 下保存断开检测路由的项目并撤销修改。恢复后的导出与重新打开的活动路由一致。

<a id="独立dawのオフライン出力をvst3参照pcmと照合"></a>
## 将独立 DAW 的离线输出与 VST3 参考 PCM 核对

将参考试验的左声道节目和单声道检测信号导出为 WAV，并送入独立 DAW 的 VST3 路径。44.1 kHz 的 32,765 帧及 48 kHz 的 131,069 帧中，左声道与参考结果完全一致，右声道为静音。分别打开项目后的导出文件解码为完全一致的 PCM 字节。

<a id="vst3サイドチェインの分割試験を保存済みpcmから再検証"></a>
## 从留存的 PCM 重放 VST3 侧链分块测试

分发验证保存 44.1 和 48 kHz 两种采样率的两份波形和回调观测。重放将每份采集和预期 Float32 字节核对。即使重新计算哈希，同时修改两份波形或修改回调次数也会被拒绝。

<a id="同じレートでvst3サイドチェインのブロック分割を比較"></a>
## 比较同一采样率的 VST3 侧链分块

Windows x64 Debug 参考宿主重新准备同一组件，只改变块大小，保持输入和采样率不变。44.1 kHz 的 32,765 帧及 48 kHz 的 131,069 帧 PCM 均字节一致。未观测到共享 Debug CRT 堆活动或进程 I/O 计数增加。分发 CI 执行相同测试并保存 CTest 日志。

<a id="ソースzipの受入結果を配布記録に結び付ける"></a>
## 将源码 ZIP 的验收结果关联到分发记录

采集和重放前，先将解压后的源码文件与 ZIP 核对。汇总 CI 重新验证源码 ZIP 和分发记录，并确认结果对应此 ZIP、npm 归档和 Python wheel。即使 SDK 版本相同，也拒绝其他 ZIP 或分发包的结果。

<a id="ソースzipにsdk受入試験の再現素材が揃うことを検証"></a>
## 验证源码 ZIP 包含 SDK 采纳测试素材

分发 CI 在打开源码 ZIP 前检查能力查询与 DSP 的测试素材、预期 PCM 和诊断，以及独立 Tool 宿主文件。ZIP 索引链接到重放说明。即使源码树中没有索引和校验清单，打包时也会生成这两个文件。

<a id="ostf-toolsの発見インストール草案を4言語で読む"></a>
## 以四种语言阅读 OSTF Tools 发现与安装草案

已新增日语、英语、西班牙语和简体中文阅读版。三个图分别说明搜索位置、运行时能力协商和向用户所选 DAW 发出连接邀请。通信与持久化示例和原文一致。草案与参考宿主操作说明可相互跳转。

<a id="導入済みsdkで独立toolホストの編集を検証"></a>
## 使用已安装的 SDK 验证独立 Tool 宿主编辑

Linux、macOS 和 Windows 的分发 CI 已纳入独立 JavaScript 和 Python 宿主的编辑、保存、撤销、重开以及启动时能力协商测试。每个平台的采集结果关联其 npm 归档和 wheel，汇总 CI 要求六项 Tools 测试全部通过。从解压后的规范和 SDK 源码 ZIP 重放时使用相同的分发记录。

<a id="sdk受入結果を配布アーカイブに結び付ける"></a>
## 将 SDK 验收结果关联到分发归档

执行验收前，将已安装的 JavaScript 和 Python SDK 文件与 npm 归档及 wheel 进行核对。重放要求使用同一份分发记录。汇总 CI 作业将每个平台的采集结果与其分发证据核对。Windows 本地采集和重放通过，修改后的分发记录和错误的 npm 哈希均被拒绝。GitHub Actions 的运行尚待验证。

<a id="portable-dspのc-abi受入zipを配布ciで検証"></a>
## 在分发 CI 中验证 Portable DSP C ABI 验收 ZIP

新增了验收 ZIP 比较流程，要求三个操作系统从同一源码提交解包并完成验证。比较测试素材哈希、公共 C 符号名、能力 ID、ABI 版本、离线 PCM 和不支持输入的拒绝结果。Windows x64 实测重放和四组模拟记录测试均通过。Linux 和 macOS 的本轮实测结果待分发 CI 运行后取得。

在 Linux、macOS 和 Windows 的 SDK 分发 CI 中加入了已安装 C ABI 的 ZIP 打包、异地解压、ABI 与 PCM 对比、CMake 使用方测试及验证记录。Windows x64 本地运行验证了 ABI 1、66 个公开符号、37 项能力标识、6 个 PCM 用例和 2 项 CMake 使用方测试。三平台的 GitHub Actions 运行尚待验证。下一步将 SDK 验收证据关联到 CI 构建的包。

<a id="移動したportable-dspのc-abiを独立したプロジェクトから検証"></a>
## 用独立项目验证重定位后的 Portable DSP C ABI

将 Windows x64 Release 安装打包后，在解压的安装目录之外构建了独立 C 项目。确认 ABI 1 有 66 个公开符号和 37 个能力 ID。在 44.1 和 48 kHz 下核对四个基本图和两个侧链用例的 PCM、分块及拒绝时缓冲区的保留。CMake 调用端独立拒绝了五个不兼容的对照库。

<a id="リポジトリから独立した受入試験セットを作成"></a>
## 生成独立于仓库的验收套件

ZIP 汇集已验证的 SDK 软件包及离线依赖、能力查询和 DSP 测试素材、Tools 参考实现以及保存的宿主对照。重验会检查文件哈希，并将 SDK 安装到临时目录。运行两个参考 Tools 宿主是可选的。

<a id="現行sdkのインストール済みパッケージで受入記録を再検証"></a>
## 使用当前已安装的软件包重验验收证据

离线从工作树构建 TypeScript tarball 和 Python wheel，并在没有 SDK 源代码的目录中验证。两种 SDK 的能力查询与离线 DSP 报告一致，还重验了 231 份保留文件。三个素材缺失案例的原文件保留、预览拒绝及错误代码一致。当前两个软件包还报告了相同的缺失路径、JSON Pointer 和素材 ID。

<a id="独立プレーヤーでwindows共有端点の差を切り分け"></a>
## 用独立播放器区分 Windows 共享端点差异

独立播放器输出同一份 Float32 主混音，进程混音与原 PCM 完全一致。DAW 与播放器在共享端点的有声样本一致，电平差异与实测端点音量相符。两次测量的设备位置连续，但 QPC 数据包映射存在重叠。

<a id="連続再生中のwindowsプロセスミックスを照合"></a>
## 核对持续播放中的 Windows 进程混音

重新打开 Transit 保存的工程后，分别以轮询和事件驱动方式采集 WASAPI 进程输出。48 kHz 下两种方式的 216,000 帧均与预期 PCM 完全一致。数据包时间戳覆盖两个片段及窗口内的静音，插入效果输出也通过了单独的验证。设备物理输出及阻塞等待尚未验证。

<a id="2つのdawで復元したclapゲインの出力を照合"></a>
## 比较两个 DAW 恢复后的 CLAP 增益输出

Transit 在 48 kHz、480 帧块大小下，记录了保存后 137 次回调，以及在新进程重新打开后 124 次回调。使用同一 CLAP 二进制和状态时，两份插入效果输出均与 REAPER 完全一致。单独导出的 Transit 主混音将处理后的片段和外部 WAV 放在预定位置。重新打开后，宿主进程其他 I/O 计数增加两次，来源尚待确认。

<a id="復元したclapゲインの再生時刻をwindows共通クロックで記録"></a>
## 用 Windows QPC 时钟记录已恢复 CLAP 增益的播放

REAPER 播放时记录了 256 帧下的 211 次回调及 1024 帧下的 53 次回调的 QPC 时间戳和线程 ID。复用的侧链验证要求系统跟踪包含同步读取和等待两个对照事件。Windows 系统性能跟踪策略再次拒绝启动 WPR，因此尚未匹配实测等待事件。

<a id="復元したclapゲインのコールバックで資源使用を観測"></a>
## 测量已恢复 CLAP 增益的回调资源使用

Windows x64 上的 REAPER 7.86 使用 48 kHz 虚拟音频设备，以 256 帧执行了 211 次播放回调，以 1024 帧执行了 53 次回调。校准检测到一次分配、一次释放和一次同步读取。实测回调线程的调试 CRT 内存事件和宿主进程的 I/O 计数增量均为零。阻塞等待及物理设备上的持续处理仍待验证。

<a id="復元したclapゲインのコールバック記録を再検証"></a>
## 重放恢复 CLAP 增益后的回调记录

重新打开的工程和 CLAP 状态用于校验 256 帧和 1024 帧的播放记录。重放会检查各回调的播放位置、效果器输出 PCM 和回调周期，并与内存分配及 I/O 观察分开记录。

<a id="インストール済みclapの復元結果を受入試験へ追加"></a>
## 将已安装的 CLAP 状态恢复纳入验收检查

核验器从首次保存及重新打开后的 REAPER 工程读取效果 ID、启用状态和状态字节。两次导出均符合由干声 WAV 重新计算的原生增益、外部 WAV 及片段间静音。原生结果与备用渲染的结果分别记录。

<a id="2クリップの受信プロジェクトをネイティブdawで再読込"></a>
## 在原生 DAW 中重新打开双片段接收工程

Transit 直接导入 DAWproject，并验证了外部 WAV 的移动与撤销。REAPER 接收同一个包中的 WAV 和位置信息。两个宿主均保存并重新打开原生工程，保留了原有位置和片段间的静音。

<a id="代替レンダーと外部wavを一つの受信プロジェクトに配置"></a>
## 将备用渲染和外部 WAV 放到同一个接收工程

示例将备用 WAV 和裁剪后的外部 WAV 放在 DAWproject 的不同轨道上。如果接收端的渲染在任一片段或中间静音区间内出现差异，核验器会报告首个不同的帧。原始 OSTFP 保留设置与可编辑数据。

<a id="ostfp受信例で複数の許可済み外部素材を照合"></a>
## 在 OSTFP 接收示例中核验多个已授权外部素材

接收端通过清单中的 ID 接收外部 WAV 和预设。报告分别列出哈希值已核验的素材和在 Production 中尚未解析的资源绑定。如果所提供的文件与声明的哈希值不符，接收端会在导出备用 WAV 前拒绝。

<a id="代替レンダーの対象範囲外にある外部wavを区別"></a>
## 区分备用渲染区间之外的外部 WAV

另一条轨道上位于覆盖区间之外的可选 WAV 可以缺失。接收端会报告其位置并核验备用 WAV。若缺少必需的外部 WAV，或其他音频片段在覆盖区间内开始，参考评估会拒绝。

<a id="ostfpの代替レンダーをファイル出力前に検査"></a>
## 在导出前核验 OSTFP 的备用渲染

接收示例在保留源 OSTFP 和插件设置的同时，检查备用 WAV 的帧范围及哈希值。若未提供可选外部预设，报告会指出它在清单中的位置，已核验的 WAV 仍可使用。缺少必需预设或提供的预设哈希值不符时，接收端会拒绝。

<a id="javascriptのostfp受信例で連続サイドチェインの記録を照合"></a>
## 在 JavaScript OSTFP 接收示例中核验持续侧链记录

JavaScript 接收示例打开 OSTFP，并使用通用的 Python 验证器重新核验持续侧链记录。Node.js 应用接收策略并核对源归档的标识。

<a id="ostfpを開くときに連続サイドチェインの記録を照合"></a>
## 打开 OSTFP 时核对连续侧链证据

接收示例现在可以把连续侧链采集记录与原始 OSTFP 核对。既可以要求重验 PCM 和回调周期，也可以额外要求资源活动为零。Transit 记录通过前一策略，后一策略拒绝实时处理。读取和离线处理的判定保持不变。

<a id="連続サイドチェイン試験をsdk受入マトリクスに追加"></a>
## 将连续侧链试验纳入 SDK 采用验收矩阵

96,000 帧的 PCM 与周期比较新增了独立的资源零增量检查。即使 PCM 和时序检查通过，也会保存并重验 Transit 因其他 I/O 计数实测增加而被拒绝的结果。

<a id="サイドチェインを96000フレーム連続で検証"></a>
## 验证侧链连续处理 96,000 帧

REAPER 和 Transit 连续处理 32 份相同的 48 kHz 样本，并保留压缩器状态。全部 869 次回调均在周期内完成，两个 PCM 输出均匹配参考。Transit 的进程计数器在处理窗口增加了 4 次其他 I/O，要求零增量的检查拒绝了这份记录。该计数无法确定发起线程及是否阻塞。

<a id="サイドチェインのqpc区間を外部イベントと照合"></a>
## 将侧链 QPC 区间与外部事件关联

新增了把等待和文件 I/O 事件与相同进程和线程的回调窗口进行关联的检查。覆盖不完整、事件丢失或缺少阳性对照时会拒绝。将合成事件加入两款 DAW 的实际回调记录后，验证了回调线程变化时的关联。实际外部跟踪仍需要性能分析权限。

<a id="サイドチェインのコールバックにqpc時刻とスレッドidを記録"></a>
## 记录侧链回调的 QPC 时间和线程 ID

Windows 侧链记录新增了 QPC 开始与结束时间、进程 ID 及回调线程 ID。每个时间区间可与原回调的起始帧和块大小进行核对。由于当前性能分析权限不足，Windows Performance Recorder 未能启动，外部跟踪的等待时间验证仍待完成。

<a id="サイドチェインのリソース観測をプラグイン処理全体に拡大"></a>
## 将侧链资源观测扩展至完整的插件处理窗口

REAPER 和 Transit 再次运行同一 Debug CLAP 模块，计数范围覆盖侧链增益计算和样本记录。48 kHz 的 29 次回调都在周期内完成，两份 PCM 均匹配参考。窗口内未观察到 Debug CRT 的分配与释放，进程 I/O 计数也没有增量。阻塞等待需要另行测量。

<a id="2つのdawでサイドチェインのコールバック全体を計測"></a>
## 在两款 DAW 中测量侧链插件的回调

REAPER 和 Transit 运行了同一 CLAP 模块。计时包括侧链增益计算、DSP 和内存采样记录。22 次 144 帧回调和 7 次 480 帧回调均在周期内。两份 3,000 帧记录均匹配各宿主的参考结果。校准过的计数器在 DSP 区间内未观察到 CRT 分配、释放或进程 I/O 增量。

<a id="dspのホスト間比較とレート間比較を受入マトリクスへ追加"></a>
## 将 DSP 宿主间与采样率间比较加入 SDK 验收矩阵

矩阵现在可分别检查相同采样率下的两个宿主和不同采样率下的记录。每组保留输入 WAV、回调跟踪、PCM 和采集报告。移动目录后，可直接重做比较，无需启动宿主或插件。

<a id="2つのdawで441-khzの挿入点pcmを照合"></a>
## 比较两款 DAW 在 44.1 kHz 的插入点 PCM

基本图在 REAPER Dummy Audio 中以 44.1 kHz 运行。256 和 1,024 帧的回调与 Transit 的 441 帧配置逐字节匹配了 96,000 个立体声帧。三份记录的所有回调均在周期内。新增的比较命令会拒绝同一宿主或不同采样率的记录。证据包包含 44.1 和 48 kHz 记录。

<a id="共通dspグラフの441-khzと48-khzの実測を照合"></a>
## 比较基本 DSP 图在 44.1 和 48 kHz 的测量

Transit 0.7.6 用相同输入采样在 44.1 kHz 运行基本图，并与已保留的 48 kHz 记录进行比较。对齐后的 96,000 个立体声帧逐字节一致。320 次 441 帧回调和 274 次 480 帧回调均在周期内。新增了比较命令，以及拒绝不同输入或模块的测试。测量覆盖同一宿主的插件插入点。

<a id="改訂照合の参照試験をsdk受入マトリクスへ追加"></a>
## 将带修订检查的 Apply 参考测试加入 SDK 采用验收矩阵

SDK 采用验收矩阵增加了带修订检查的 Apply 参考测试。ZIP 包内含已发布的 Python SDK 1.0.0 wheel、双音符 OSTFP、参考宿主、Tool 和测试。已在仓库外离线运行，三项测试全部通过。移动后的矩阵核对了包括测试日志在内的 47 个文件。第二个 DAW 的原生编辑路径需要另行验证。

<a id="参照ホストで競合する確定を検証"></a>
## 验证参考宿主中的并发 Apply 请求

SQLite 参考宿主让两个连接在读到相同修订并准备各自的候选内容后竞争提交。只有一个请求成功提交并添加撤销记录，另一个因修订过期被拒绝。已验证与独立 Tool 的能力协商、不匹配候选的拒绝、撤销、重做和重新打开。宿主使用已发布的 Python SDK 1.0.0。第二个 DAW 的原生编辑路径仍待验证。

<a id="改訂照合付きostfp編集の受入記録を再検証"></a>
## 重放带修订检查的 OSTFP 编辑验收记录

已发布的 Python SDK 1.0.0 重放了带修订检查的预览，以及权限撤销后和因能力不足而在启动 Tool 前被拒绝的场景。哈希绑定原始和候选 OSTFP、选区、修订及 Tool 交互。隔离解压后离线重放成功。移动后的矩阵核对了 63 个文件，拒绝了 5 个被改动的输入，52 项测试通过。本次覆盖预览和 Apply 预检。第二个原生宿主中的带保护提交与撤销尚未验证。

<a id="ネイティブ改訂を照合できるdawに確定を限定"></a>
## 为受保护的原生提交要求修订检查

嵌入 OSTFP 编辑草案可要求在原生 Apply 的提交操作中检查修订号。如果宿主缺少该能力，适配器会在启动前指出对应工具和缺失能力。Apply 也会检查预览所保留的要求。测试覆盖了 REAPER 的带修订检查提交，以及 Transit 公开命令路径在工程保持原样时的拒绝。 [验收步骤](SDK_ADOPTION.md#require-a-revision-check-inside-native-apply)

<a id="2編集者の記録を受入マトリクスに追加"></a>
## 将双编辑器采集记录纳入采用矩阵

采用矩阵保留两款工具从同一修订提交编辑提案的试验记录和原始 DAW 可执行文件的散列值。迁移后的证据验证了操作拒绝、撤销与重做的栈顶项以及新进程重新打开工程的结果。矩阵分别记录采集时的 DAW 和复核环境。 [验收步骤](SDK_ADOPTION.md#verify-two-editors-working-from-the-same-revision)

<a id="2つのtoolの同一改訂からの編集と権限を検証"></a>
## 验证两个工具从同一修订进行编辑时的权限

在 REAPER 中，VST3 工具和独立进程中的 JavaScript 工具从同一修订读取并分别提出力度变更。JavaScript 提出的 75 先提交，VST3 提出的 90 因修订过期被拒绝。重新读取 75 后提交新提案，将力度改为 65。撤销恢复 75，重做和重新打开工程恢复 65。适配器拒绝了只读客户端编辑、借用其他订阅 ID 和修改授权范围之外的音符。 [验收步骤](SDK_ADOPTION.md#verify-two-editors-working-from-the-same-revision)

<a id="実dawでプレビュー後の編集競合と監視通知を検証"></a>
## 在 DAW 中验证预览后的编辑冲突和观察者通知

工具提议将力度从 100 改为 90 后，REAPER 又将其改为 75 并保存。原生事务拒绝旧修订的提案，并保留已保存的 OSTFP 和撤销、重做的栈顶项。新提案将 75 改为 65，撤销恢复 75，重做和在新进程中重新打开均恢复 65。独立 JavaScript 观察客户端仅读取音高，并拒绝旧回复以及重新打开前的订阅通知。 [验收步骤](SDK_ADOPTION.md#replay-a-native-edit-made-after-a-tool-preview)

<a id="実dawのundoと保存をostf-toolsの変更通知に接続"></a>
## 从 DAW 原生撤销和保存操作发布 OSTF Tools 通知

在 Windows x64 的 REAPER 7.86 中，将 VST3 工具的力度修改提案同时应用到原生 MIDI 音符和工程内嵌的 OSTFP。一次撤销恢复两者，重做则恢复编辑。仅能读取音高的观察者也收到通知。测试拒绝旧范围的回复及被重新打开操作停用的订阅所提交的编辑。SDK 1.0.0 验证了 11 个同步阶段和 7 个 OSTFP 导出文件。 [验收步骤](SDK_ADOPTION.md#publish-project-sync-from-native-daw-transactions)

<a id="2つ目のdawでvst3音源切替と保存後の復元を検証"></a>
## 在第二款 DAW 中验证 VST3 切换与保存状态恢复

Windows x64 上的 REAPER 7.86 检测到了同一 VST3。在 48 kHz 下，实测回调大小为 144 和 1,024 帧，两种大小均验证了播放期间的切换和在新进程中重新打开项目后的恢复播放。四次主输出与参考音源的误差均在一个 PCM24 量化单位以内。验收 ZIP 的复核会拒绝混接的立体声输入和损坏的 VST3 控制器状态。 [验收步骤](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="実dawでvst3音源切替とプロジェクトの再読込を検証"></a>
## 在 DAW 中验证 VST3 音源切换和工程重新打开

在 Windows x64 上，Transit 0.7.6 根据 VST3 扫描结果加载选择模块。在 48 kHz 静音设备上，状态匹配时在播放期间切换音源，状态不符则继续播放保留的 WAV。新进程重新打开保存的工程，无需再次切换，从首个可听音频块开始播放乐器。四次主输出采集与独立参考的误差在一个 PCM24 量化单位内。使用 MiniFuse 4 时，切换也发生在 480 帧回调边界，WASAPI 进程环回的 55,232 帧与主输出完全一致。 [验收步骤](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="vst3参照ホストでclapと同じ音源切替規則を検証"></a>
## 在独立 VST3 宿主中验证与 CLAP 相同的音源切换规则

将音源选择提取为共用代码，并测试 VST3 的主、辅助立体声输入。独立参考宿主在 44.1 和 48 kHz、13 帧与 257 帧条件下验证了块中途的延迟切换和选择状态恢复。由于插件扫描未完成，REAPER 中的 VST3 实机测试仍待进行。 [验收步骤](SDK_ADOPTION.md#check-the-same-source-selection-through-vst3)

<a id="reaperの2つのブロックサイズの受入記録をzipで配布可能に"></a>
## 将 REAPER 的两种块大小纳入验收 ZIP

验收 ZIP 在 Transit 采集的基础上加入 REAPER 的切换记录。在仓库之外的新环境中使用随包提供的 SDK 1.0.0 核对了 140 个文件和两款宿主的试验结果。打开四个解压后的 REAPER 工程，确认每个保存中的 75 个音频项目均能解析，并核对了切换前后的选择器值。 [验收步骤](SDK_ADOPTION.md#replay-a-second-daw-at-two-callback-sizes)

<a id="reaperでも実測144と1024フレームで音源切替を確認"></a>
## 在 REAPER 验证 144 帧和 1,024 帧的音源切换

在 REAPER 7.86 中通过 WASAPI 使用相同的 CLAP 选择器，实测了两种块大小。跳转后读回确认已批准的乐器状态，再从正在发声的保留 WAV 切换。两次主输出与参考值最多相差一个 PCM24 量化单位。Windows 的性能分析权限阻止了内核跟踪的启动。 [验收步骤](SDK_ADOPTION.md#replay-a-second-daw-at-two-callback-sizes)

<a id="音源切替のコールバックでメモリー確保とioを計測"></a>
## 测量音源切换回调的内存分配和 I/O

CLAP 音源选择器和参考宿主使用同一 MSVC Debug CRT。在 44.1、48 和 96 kHz 客户端条件下共测量 1,152 次回调，观测到的分配、释放和进程 I/O 增量均为零。逐采样核对还确认块中途的事件在下一块才生效。渲染唤醒时缓冲区填充为零的六次情况单独记录为调度观测。 [验收步骤](SDK_ADOPTION.md#audit-source-selection-inside-the-reference-callback)

<a id="実機の切替をパケット時刻と出力音量で検証"></a>
## 用数据包时钟和输出电平验证实机切换

在 MiniFuse 4 上通过事件驱动和固定时长的 WASAPI 采集，包含切换点的 55,232 帧进程回环音频在两次运行中都与主输出一致。将实测输出电平纳入计算后，共享端点 PCM 的最大绝对误差为 2.4 × 10⁻¹⁰。设备位置的 384 帧跳变发生在对比窗口之前。实机回调大小为 480 帧。其他实机回调大小下的连续播放仍需验证。 [验收步骤](SDK_ADOPTION.md#check-the-switch-on-a-windows-audio-device)

<a id="transitの切替記録を受入zipから再検証"></a>
## 从验收 ZIP 复核 Transit 音源切换

压缩包内含发声中切换、重新打开后切换和状态不匹配三个案例，连同保存的工程、音频和复核脚本。在仓库之外的新建虚拟环境中安装随包提供的 SDK 1.0.0，验证了 117 个文件的哈希和各案例结果。两次生成的 ZIP 逐字节一致。 [验收步骤](SDK_ADOPTION.md#switch-audible-sources-at-a-callback-boundary)

<a id="transitで発音中に音声ブロック単位で再生元を切替"></a>
## 在 Transit 音频块边界切换正在发声的音源

使用一个立体声选择器在保留 WAV 和预加载的乐器之间切换。首次播放及重新打开后，跳转之后的状态读回完全匹配，两路输入均有信号时在音频块边界切换。读回不匹配时保留 WAV。三次主输出与各自参考值最多相差一个 PCM24 量化单位。 [验收步骤](SDK_ADOPTION.md#switch-audible-sources-at-a-callback-boundary)

<a id="transitでシーク後に音源を照合して再生元を切替"></a>
## 在 Transit 跳转后核对乐器并选择音源

跳转后保持播放，同时保存并读回乐器状态。匹配已批准状态时，在下一个提示音之前切换到乐器。不匹配时继续使用保留 WAV。两种主输出与各自的预期混音最多相差一个 PCM24 量化单位。另一项测试发现，加载预设的响应与读回结果不同。下一步验证播放中应用状态和在音频块边界切换。 [验收步骤](SDK_ADOPTION.md#select-a-preloaded-instrument-after-a-seek)

<a id="transitで保持音声を流したままシーク"></a>
## 在 Transit 播放保留音频时跳转

我们在 Windows x64 上用 Transit 0.7.6 测量了保留 WAV 经总线和推子前后发送进入主输出的结果。首次播放和重新打开后都从帧 20480 跳到 61440，所有播放中的立体声块与预期结果相差不超过一个 PCM24 量化单位。我们还从另一个文件夹重新验证，并确认工具拒绝了修改发送取样点的会话文件。下一步是验证宿主能否在跳转后重新检查乐器并切换播放源。 [验收步骤](SDK_ADOPTION.md#replay-a-retained-mix-across-a-seek-in-transit)

<a id="javascriptとpythonで同じ復元通知を照合"></a>
## JavaScript 和 Python 使用相同的恢复凭据进行核对

新增一套独立的 JavaScript 参考实现。两套实现用跳转和拒绝令牌的实测记录相互核对，确认音源选择与诊断一致。验收 ZIP 也包含 JavaScript 复核。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="シークの実測を持ち運べる受入試験に同梱"></a>
## 将实测跳转加入可移植验收包

将 REAPER 工程副本的媒体引用改为相对路径，并清除本地导出目标。软件包登记改写前后的工程哈希，仅用 ZIP 即可核验跳转位置与主输出。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="実際のシークで復元通知を無効化"></a>
## 实际跳转使之前的恢复通知失效

在 REAPER 播放中向前跳转，主输出与主奏切换模块记录了相同的帧跳过区间。跳转前发布的就绪通知使保留音频继续播放；跳转后重新确认状态则允许在下一边界切换至乐器。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="古い再生世代と別の再生経路の通知を拒否"></a>
## 拒绝上一代播放与其他播放路径的就绪通知

新增恢复就绪与工程、素材和播放区间之间的通用契约。在 REAPER 中实测，注入旧代令牌或另一条播放路径的令牌后，保留音频仍然继续播放。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="再生中の音源復元を受けて切替を確定"></a>
## 在播放中恢复乐器状态后确认切换

REAPER 在播放持续期间恢复了乐器状态，并且只有回读状态匹配时才在下一边界切换到乐器。恢复晚于边界的对照中，保留音频与另一轨继续播放。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="daw自身のミキサーでフリーズ音声の切替を実測"></a>
## 在 DAW 自身的混音器实测冻结音频切换

REAPER 将保留音频和恢复的主奏乐器置于不同轨道。按保存的顺序播放，在初次、重新打开后和停用乐器的对照条件下，核对经过原有总线及发送的主输出。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="フリーズ復元の受入試験を単独で再実行可能に"></a>
## 冻结恢复验收可独立重放

ZIP 包含离线保存和重开记录、实时切换记录、失败示例及正式发布的 SDK wheel。可在独立于仓库的 Python 环境中重新核验保存的结果。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="リード音源の切替中ももう一方のトラックを再生"></a>
## 主奏乐器切换时另一轨持续播放

从同一个冻结 OSTFP 准备两份获准的音频和已保存的状态。实时处理拒绝主轨的过期状态，另一轨继续播放。两款 DAW 中的 CLAP 测试输出相互核对，包含恢复后的乐器。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="別のdawでも切替後のバスとセンドを再現"></a>
## 第二个 DAW 也能在切换后重现总线和发送

在 Transit 中实测到状态回读不一致，随后从同一 OSTFP 选择获准的 WAV。保存并重新打开两个 DAW 的工程后，核对各自的路由并比较含总线及发送的导出音频。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保持音声への切替後もバスとセンドを再現"></a>
## 切换到保留音频后仍可重现总线与发送

乐器拒绝恢复状态后，将两份已审核的 WAV 分配到原有通道。REAPER 保存并重新打开推子前和推子后发送，并核对了保存的路由与导出的音频。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="別のdawでネイティブ設定の復元拒否と切替を確認"></a>
## 在第二个 DAW 中验证原生状态恢复被拒绝及回退

实测确认 REAPER 拒绝了不兼容的保存状态，并接受了兼容对照。保存切换到已核验 WAV 的项目，在新进程中再次打开，并与此前的 Transit 输出对照。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結トラックの4つの切替経路を移動先で再検証"></a>
## 显式选择、恢复拒绝、读回不一致和试听不一致可用同一格式复验。验证器从原始 OSTFP 重新选择轨道，并核对 DAW 导入的素材和重开前后的音频。

从移动后的目录复验冻结轨道的四种路径 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="設定が一致しても音が異なる場合の切替を検証"></a>
## 验证状态一致但音频不同时的回退

保存的状态字节一致，因此另行核对试听区间的 PCM。计划标明首次超过容差的帧和声道，并在保留原状态的同时选择审阅过的 WAV。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="dawの設定復元を応答と実際の出力で照合"></a>
## 对照 DAW 的状态恢复应答与实际输出

向兼容性不同的乐器版本提交相同状态，分别采集 DAW 应答、保存状态和音频。若实际读出不一致，接收端可以保留两份哈希并选择已核验的 WAV。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="音源が設定を復元できないときに保持レンダーへ切替"></a>
## 乐器拒绝恢复状态时选择保留的渲染音频

接收端将恢复拒绝记录与 OSTFP、审阅记录、扫描结果、目标通道和原状态哈希核对。匹配时选择已核验的 WAV，并在 OSTFP 中保留原状态。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="検出済みの音源でも保持レンダーを選択可能に"></a>
## 检测到乐器时也可选择保留的渲染音频

接收 OSTFP 冻结轨道时，可以针对指定通道显式选择已核验的 WAV。记录插件发现结果以及原状态的素材 ID 和哈希，同时保留原始 OSTFP。 [验收步骤](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="sdk配布物と反復tuningの受入試験をまとめる"></a>
## 将 SDK 分发包与重复演奏 Tuning 验收一起打包

现在可将两个宿主的保存与重开记录、直接 CLAP 的采集记录、复验脚本和已发布的 Python wheel 收入同一个 ZIP。写入 ZIP 前，按发布时的哈希核对 wheel 并进行离线复验。 [操作步骤](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="反復のtuningを2つのdawで保存再読込"></a>
## 在两个 DAW 中保存并重新打开重复演奏的 Tuning

将重复演奏作为参考适配器状态保存在两个 DAW 中。验证重新打开后的状态及 VST3 事件、第二次 Visit 的 Tuning 目标，以及与直接 CLAP 路径的 PCM 差异。 [复现步骤](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="反復位置に基づくclapのtuningを検証"></a>
## 验证反复演奏位置上的 CLAP Tuning

将含速度变化的双音乐句演奏两遍，为每次 Visit 的音符分配单独的 ID。用 CLAP 跟踪记录验证播放位置和 Tuning 目标，并拒绝第二次 Visit 指向第一次音符 ID 的记录。 [复现步骤](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="インストラメントの照会で保存と音程配信を個別に確認"></a>
## 分别查询弯音数据的保存与乐器事件的传递

乐器查询现已覆盖重开后的通道弯音、保存事件的读出以及对指定音符的传递。若保存成功但 Note Off 位置改变且 Tuning 未送达，结果会给出对比使用的帧位置。 [查询步骤](SDK_ADOPTION.md#query-instrument-evidence-by-operation)

<a id="clapのtuningをホストの再生位置で照合"></a>
## 按宿主播放位置验证 CLAP Tuning

新增验证器，将原始 CLAP 跟踪与从 OSTF 得出的音符和音高变化进行核对。验证器在 Note On 时绑定宿主的音符 ID，并检查播放位置、目标音符、半音数、音符结束和 PCM。 [验收步骤](SDK_ADOPTION.md#verify-addressed-tuning-against-the-clap-transport)

<a id="保存と配信の差を受入マトリクスで再検証"></a>
## 在验收矩阵中复验数据保留与事件传递的差异

可在其他目录重新验证原始 MIDI、保存的项目、跟踪记录和音频。记录分别说明保存时保留了哪些数据，以及回放时缺失了哪些能力。 [验收步骤](SDK_ADOPTION.md#check-for-pitch-expression-loss-between-saving-and-playback)

<a id="独立dawで保存とclap配信の差を確認"></a>
## 比较独立 DAW 中的数据保存与 CLAP 事件传递

Transit 保存了 MIDI 并在新进程中打开项目。项目保留了两条通道和三个弯音点。插件输入合并了通道并改变了 Note Off 的时刻。CLAP 原生路径交付了配对的音符 ID，但没有交付 Tuning。 [验收步骤](SDK_ADOPTION.md#check-for-pitch-expression-loss-between-saving-and-playback)

<a id="dawのpitch-bend採取記録を受入マトリクスに統合"></a>
## 将 DAW 的 Pitch Bend 采集记录纳入验收矩阵

保留已保存的项目、重开前后的 MIDI 位置、CLAP 跟踪记录和音频，无需启动 DAW 即可在其他目录重新验证。 [验收步骤](SDK_ADOPTION.md#reopen-a-host-authored-midi-clip-and-check-clap-channel-bend)

<a id="dawで編集したpitch-bendを保存しclapで再生"></a>
## 保存 DAW 编辑的 Pitch Bend 并通过 CLAP 播放

在 REAPER 中将两个同音高的音符放在不同 MIDI 通道上，仅为其中一条设置 Pitch Bend。在新进程中重新打开项目后，CLAP 收到的事件与保存的位置一致。重新打开前后的 10000 帧音频逐字节一致。DAW 编辑的 CLAP 原生 Tuning 仍需实测。 [验收步骤](SDK_ADOPTION.md#reopen-a-host-authored-midi-clip-and-check-clap-channel-bend)

<a id="同じostfからclapとvst3のノート表現を照合"></a>
## 同一 OSTF 演奏数据以原生 CLAP 音符表情直接处理。两种分块产生完全相同的 PCM 字节，并独立核对了两个音符的 NOTE_END。结果与两份已保存的 VST3 采集均在容差内，与其中一份字节完全一致。可通过验收矩阵复查。

用同一 OSTF 乐谱核对 CLAP 和 VST3 音符表情 [验收步骤](SDK_ADOPTION.md#compare-direct-clap-tuning-with-the-saved-vst3-captures)
