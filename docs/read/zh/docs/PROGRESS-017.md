<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-017.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-017.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-017.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-017.md)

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

[全部记录](PROGRESS.md) · 1601–1700

<a id="独立cアプリでサイン波の単音音源を使う"></a>
## 在独立 C++ 应用中使用单音正弦音源

从 develop cf3010cb 起，Portable DSP 新增由音符事件触发的单音 `SineVoice`。Windows Clang 23.1.6 通过库 CTest 11 项和使用已安装库的独立程序 CTest 五项。左右八个采样相同，为 0、0.5、0、−1、0、0.5、0、0。验证了分块处理、发声中改频、忽略早先音符的关闭事件、重置及无效事件时保留状态。 [四语音源 API 与示例](../sdk/portable-dsp/README.md#standalone-sine-voice)

这一步采用 C++ 交错输出。下一步支持直接写入逐声道缓冲区，并验证用作 CLAP 乐器输入的发音事件。正式发布暂缓。

<a id="melodybassrhythmを一つのフレーズに反映する"></a>
## 将 Melody、Bass 和 Rhythm 一并应用到 Phrase

从 develop 37097efa 起，Phrase API 批量生成和核对同一 Core 与小节的三个候选。示例把主奏四音、贝斯三音和鼓击 12 次分别加入片段，两套 SDK 输出的 2,891 字节完全相同，Core Validator 无诊断。调用方在外部 Provider 运行期间修改输入时，仍按已获取的源数据处理。过期输入、篡改声部、重复轨道和 ID、不同小节及容量超限均拒绝整次应用。Windows 通过全部 110 项 JavaScript 和 97 项 Python SDK 测试。 [四语 Phrase API 与示例](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Phrase 面向独立 Core 中的三个片段。下一步在独立 Portable DSP 中实现单音乐器基础组件，在指定帧处理发音和消音。正式发布暂缓。

<a id="同じ小節に3パートを配置できることを確認する"></a>
## 验证三声部可安排在同一小节

从 develop 6d3a4271 起，四语 Phrase 设计将 Melody、Bass、Rhythm 绑定到同一原始 Core 和 4/4 小节。两个 SDK 从组合示例的 Source Tick 1920 起读到主奏四音、贝斯三音和鼓击 12 次。Core Validator 读取输入及 2,891 字节输出均无诊断。各片段首 Tick 为 240、480、480，但在整首歌的起点一致。 [三个声部的位置和输入](../../../MUSIC_GENERATION_ENGINE.zh.md#first-phrase-generator)

下一步实现 Phrase API，对同一源字节重新验证每个声部，仅在全部有效时返回一个 Core。独立 Portable DSP 另行继续。正式发布暂缓。

<a id="選んだドラムキットでオフラインのビートを生成する"></a>
## 用所选鼓组离线生成节奏

从 develop f84687cb 起，两个 SDK 可通过所选鼓组的 Sound Slot 生成并应用一小节。示例包含底鼓、军鼓和踩镲共 12 个事件，两套 1,919 字节输出完全一致，Core Validator 无诊断。检查了 Provider 顺序归一、同音槽重复发声、鼓组之外的音色、重复鼓组 ID、无法用整数 Tick 表示的网格、保护区、篡改候选和过期乐谱。Windows 通过全部 108 项 JavaScript 与 95 项 Python SDK 测试。 [四语 API 与运行示例](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

此操作支持独立 Core 的固定 4/4 和三个显式 Sound Slot。下一步验证同一小节中的 Melody、Bass、Rhythm 如何核对并作为一个 Phrase 应用。正式发布暂缓。

<a id="rhythm-generator用のキットとノートの形を確認する"></a>
## 确认 Rhythm Generator 的鼓组和音符结构

从 develop b5e3a2bc 起，四语 4/4 节奏设计使用显式鼓组和三个 Sound Slot。两个 SDK 从手写 PPQ 480 示例读出位置和 ID 一致的两次底鼓、两次军鼓和八次踩镲，也保留同时发声。Core Validator 读取空输入和示例均无诊断。 [音符布局与输入乐谱](../../../MUSIC_GENERATION_ENGINE.zh.md#first-rhythm-generator)

下一步在两个 SDK 实现离线 Provider 与应用 API，验证鼓组外音槽、重复击打和选择范围。正式发布暂缓。

<a id="独立clapリミッターからホストへ先読み遅延を返す"></a>
## 从独立 CLAP 限制器向宿主报告前瞻延迟

从 develop c41d789e 起，可选 CLAP 构建加入只使用已安装 Portable DSP 的立体声限制器。Windows Clang 23.1.6 和 CLAP 1.2.7 通过四项 CTest。48 kHz 的 48 帧和 44.1 kHz 的 45 帧在通知、延迟查询和实际输出中一致。检查了相同延迟重新启用、失败帧重试、重置和原位处理。clap-validator 0.4.1 结果为通过 18 项、跳过 26 项，失败和警告均为零。 [四语延迟报告与实现](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

制作 DAW 的延迟补偿和实时性能尚未验证。下一步验证使用显式 Core 鼓组和空片段的最小 Rhythm Generator。正式发布暂缓。

<a id="選んだクリップにオフラインでベースを生成する"></a>
## 在所选片段中离线生成贝斯

从 develop 5349dd4a 起，TypeScript/JavaScript 和 Python 可在指定片段中提出并应用贝斯候选。PPQ 480 示例生成一个二分音符和两个四分音符。两个 1,332 字节输出完全一致，Core Validator 无诊断。验证了自定义 Provider、减三和弦的五度音、与既有演奏或保护区重叠、过期乐谱和修改候选。Windows 通过全部 106 项 JavaScript 和 93 项 Python SDK 测试。 [四语 API 与运行示例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

贝斯生成覆盖独立 Core 的固定 4/4 一小节。下一步设计并验证独立 CLAP 适配器向宿主报告前瞻帧数。正式发布暂缓。

<a id="オフラインベース生成の最初のスコア構造を確認する"></a>
## 确认离线贝斯生成的初始乐谱结构

从 develop aa771dd2 起，四语设计在现有贝斯片段中放置根音、五度音、根音。两个 SDK 重新读取手写 PPQ 480 示例，得到相同音高 36、43、36 和 Source Tick 范围 1920–2880、2880–3360、3360–3840。片段保存位置为 240、1200、1680。保留现有主奏轨，Core Validator 读取输入和输出均无诊断。 [设计和输入乐谱](../../../MUSIC_GENERATION_ENGINE.zh.md#first-bass-generator)

下一步复用片段选择和验证，通过两个 SDK 的 Provider 生成并应用同一模式。Portable DSP 将另外验证独立插件报告延迟。正式发布暂缓。

<a id="ローカルmcpから先読みしたwavを出力する"></a>
## 通过本地 MCP 输出前瞻处理后的 WAV

从 develop c9d7c7f8 起，本地 PCM16 服务器提供前瞻操作。Windows 使用当前 DLL 和两个旧 DLL 检查可用操作。前瞻两帧时，MCP 与直接 CLI 在不同块长下得到相同 JSON 和逐字节一致的 WAV。容量不足、无效前瞻和覆盖均被拒绝。 [四语 MCP 参数和响应](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

插件宿主的延迟通知和实时性能尚未验证。四语指南已介绍该功能，目录重新生成仍缺部分译文。下一步在现有 Core 验证独立贝斯轨上一小节 4/4 的约定。正式发布暂缓。

<a id="pcm16-wavの先読み遅延を補正する"></a>
## 补偿 PCM16 WAV 的前瞻延迟

从 develop cb1903e8 起，独立 WAV 命令支持设置前瞻。去掉开头静音，将排空的音频写在文件末尾。Windows 上通过七项专项和 20 项既有共享 I/O 测试。立体声以 1、2、3、5 帧分块的 WAV 一致。空输入和短于延迟的输入保持原长度，截断 WAV、容量不足和现有目标均被拒绝。 [四语 WAV 命令和输出示例](../sdk/portable-dsp/README.md#limit-wav-lookahead)

下一步在可选本地 MCP 中增加前瞻操作，验证与 CLI 的输出一致性和旧库下的显示行为。正式发布暂缓。

<a id="既存ostfpにメロディーを反映する"></a>
## 将旋律应用到现有 OSTFP

从 develop 66a97869 起，TypeScript/JavaScript 和 Python 可将选定片段的旋律候选应用到含混音路由与附件的 OSTFP。两个 SDK 的 3,931 字节输出完全一致，Validator 的 OSTFP 2.0 模式无诊断。保留目标片段外的乐谱，更新 Production 和 Manifest 引用，并保留文本附件和混音路由。检查了拒绝过期 OSTFP、过期源乐谱及含 Audio Model 的项目。Windows 上通过全部 104 项 JavaScript 与 91 项 Python SDK 测试。 [API、运行示例和 OSTFP 样本](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

实现支持只含混音路由的 Production。Expression、DSP、制作音频和插件状态的重新检查及外部 AI 连接尚未验证。下一步为独立 Portable DSP 增加补偿前瞻延迟的 PCM16 WAV 输出。正式发布暂缓。

<a id="独立したpythonアプリから先読みリミッターを使う"></a>
## 从独立 Python 应用使用前瞻限制器

从 develop 310b18e6 起，前瞻示例通过 Python 标准库 ctypes 调用已安装的 C 库。Windows 的七项针对性测试均通过。示例延迟和排空各两帧，与 C++ 输出一致。旧 DLL 仍可零前瞻，并会说明前瞻符号缺失。既有压缩器四项通过，早于压缩器功能的 DLL 的可选测试未运行。 [四语 Python 说明和示例](../sdk/portable-dsp/README.md#python-limiter-lookahead)

PCM16 WAV 前瞻需要去除开头延迟并在末尾排空。Music Generation 下一步检查将旋律应用于现有 OSTFP 时的引用和辅助文档。正式发布暂缓。

<a id="独立したcアプリから先読みリミッターを使う"></a>
## 从独立 C 应用使用前瞻限制器

从 develop e1a5fd5e 起，C ABI 1 增加前瞻创建、获取延迟和排空。Windows Clang 23.1.6 通过库 CTest 十项以及仅使用已安装库的 C 消费者 CTest 一项。检查了两帧前瞻、分段排空、错误时保留缓冲区和重置后再次处理。DLL 保留原有 26 个符号并新增三个。 [四语 C API 指南](../sdk/portable-dsp/README.md#c-abi-limiter-lookahead)

Python 和 WAV 示例当时仅支持零前瞻。宿主延迟通知与实时性能尚未验证。下一步为独立 Python 增加相同契约，同时研究把旋律应用于现有 OSTFP 时的引用更新。正式发布暂缓。

<a id="独立portable-dspで先読みリミッターを使う"></a>
## 在独立 Portable DSP 中使用前瞻限制器

从 develop 7a5bb6ce 起，C++ 限制器增加显式延迟、准备阶段的历史内存上限及输入结束后的音频排空 API。Windows Clang 23.1.6 通过库 CTest 十项及已安装库消费者 CTest 四项。立体声示例的延迟与排空均为两帧。也检查了分块、短输入、无效输入后的重试和既有零前瞻。 [四语说明和示例](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

插件宿主延迟通知和实时性能尚未验证。下一步在 C ABI 增加前瞻创建、读取延迟及排空，用仅依赖已安装文件的 C 消费者验证。正式发布暂缓。

<a id="既存クリップに1小節のメロディーを作る"></a>
## 在现有片段中生成一小节旋律

从 develop 171369ba 起，TypeScript/JavaScript 和 Python 提供生成与核对一小节旋律的 API。示例从指定和弦生成 MIDI 60、64、67、64 并写入片段内的位置。两个 SDK 输出的 1,401 字节 Core 完全一致，Validator 无诊断。检查覆盖其他 Provider、保护范围、原件过期、音高被修改、其他片段的重叠音符、后方轨道与片段，以及省略未指定的力度。Windows 通过 103 项 JavaScript 和 90 项 Python 测试，最后修改后两种语言各通过八项针对性测试。 [四语 API 与运行示例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

这一步用独立 Core 验证。下一步是在独立 Portable DSP 中验证插件等用途的前瞻延迟与输入结束后的排空。正式发布暂缓。

<a id="既存クリップにメロディーを生成する設計を検証する"></a>
## 验证在现有片段中生成旋律的设计

从 develop 300f434a 起，以四语记录了向现有旋律片段增加一小节音符的设计。两个 SDK 均可读取手工制作的输出：片段从 3360 开始，相对位置 480、1440、2400、3360 对应 Source Tick 3840、4800、5760、6720。Validator 读取原件和输出均无诊断，伴奏轨保留。生成 API 留待下一步实现。正式发布暂缓。 [文件布局和生成方案](../../../MUSIC_GENERATION_ENGINE.zh.md#first-melody-generator) · [输入 Core](../../../../examples/sdk/melody-clip.ostf)

<a id="ローカルmcpでwavの上限を指定する"></a>
## 通过本地 MCP 设置 WAV 上限

从 develop cae7ab00 起，可通过可选 MCP 服务器调用独立 WAV 限制器。Windows 上 MCP 每块一帧、CLI 每块三帧，写出的 WAV 逐字节一致。检查了 −1 dBFS 上限、拒绝无效设置和覆盖，以及旧库两种情况下不公布工具。既有压缩和测量联动通过。下一步研究 Core 旋律片段和音符契约并验证最小离线生成示例。正式发布暂缓。 [MCP 参数和结果](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

<a id="pcm16-wavに書き出してもピーク上限を守る"></a>
## 导出 PCM16 WAV 时保持峰值上限

从 develop 54c5d2fc 起，PCM16 WAV 命令使用独立限制器。−1 dBFS 对应的整数振幅不超过 29,204，取整后也遵守上限。Windows 通过限制器四项和共享 I/O 既有测试 20 项。验证了 1、2、3、5 帧分块的 PCM 一致、0 dBFS 的正负端点、−120 dBFS 的静音、空 WAV、截断输入和拒绝覆盖。下一步接入本地 MCP 并与 CLI 比较 WAV。正式发布暂缓。 [WAV 命令和参数](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

<a id="pythonから独立リミッターを呼び出す"></a>
## 从 Python 调用独立限制器

从 develop 25f56fd8 起，示例使用 Python 标准库调用已安装的 C ABI 限制器。Windows 四项通过，分块输出一致，块后半出现无穷大时保留缓冲区和增益。也检查了重置、已关闭句柄和旧 ABI 1 缺少导出函数。既有压缩器五项和四语指南的 Python 代码通过。下一步处理 PCM16 WAV 并确认量化后仍遵守上限。正式发布暂缓。 [Python 代码与错误处理](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

<a id="独立リミッターをc-abiから使う"></a>
## 通过 C ABI 使用独立限制器

从 develop ec5a2286 起，可选的 C ABI 版本 1 增加四个独立限制器函数。Windows 通过十项原生和 C 测试，以及使用已安装 DLL 的 C 项目一项测试。既有 22 个公开函数新增四个，验证了无效设置保留输出指针、数值异常时保留音频和衰减状态。四语指南的 C 示例输出 0.5 和 −1。 [C ABI 示例](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

02620d66 的 Ubuntu 独立 DSP 和 Windows、macOS 分发通过，Ubuntu 分发停在既有翻译检查。下一步用 Python ctypes 调用已安装的 C ABI，验证旧库检测、分块和出错时保留缓冲区。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47459621676)

<a id="独立cでサンプルピークを制限する"></a>
## 在独立 C++ 中限制采样峰值

从 develop 02620d66 起，独立 C++ 库加入零前瞻采样峰值限制器。左右声道共用增益延续到下一帧，交错和逐声道布局的输出一致。处理期间无需分配内存，数值无效或输出缓冲区重叠导致块被拒绝时保留音频和增益。Windows Clang 通过 10 项原生和 C 测试，以及使用已安装库的 3 项独立 C++ 测试。下一步通过 C ABI 向其他语言提供该限制器。正式发布暂缓。 [设置与立体声示例](../sdk/portable-dsp/README.md#sample-peak-limiter)

<a id="自然短音階でオフライン和声を生成する"></a>
## 使用自然小调离线生成和声

从 develop c6e65aa1 起，TypeScript/JavaScript 和 Python 的四小节和声生成可用自然小调。在 A 小调指定第五级结束，得到 Am、F、Bdim、Em。核对并保留已有 Key 及带时间范围的 Harmony Scale，拒绝与和声小调 Scale 冲突的候选。调式会传给 Provider。默认大调保持不变。Windows 上验证了两种语言打开现有 OSTFP 的示例、全部 101 项 JavaScript 测试、88 项 Python 测试及四语 API 索引。 [调式设置和运行示例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

c6e65aa1 的 Ubuntu 独立 DSP 及 Windows、macOS 分发任务通过。Ubuntu 分发停在既有翻译检查。下一步在 Portable DSP 独立 C++ 运行时增加零前瞻采样峰值限制器。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47458677510)

<a id="別のmcp接続で圧縮前後を測る"></a>
## 通过不同 MCP 连接测量压缩前后

从 develop 00d69f13 起，外部客户端通过一个本地 MCP 连接压缩 WAV，用另一连接测量原始和输出的同一区间。Windows 上从 PCM 重算左右声道的区间峰值和 RMS，也检查了很短的末尾区间和空 WAV。左声道前两帧的峰值从 1 到 0.5，RMS 从约 0.790569 到 0.401764。将已有的两个 LLVM-MinGW 运行时文件放在 Windows 测试程序旁，解决了先前检测程序的启动问题。下一步验证能否在 Core 现有小调中生成四小节候选。正式发布暂缓。 [测量示例与图表](../sdk/portable-dsp/README.md#measure-wav-compression)

<a id="オフライン和声の最後のコードを指定する"></a>
## 指定离线和声的最后一个和弦

从 develop 33e3e8f0 起，TypeScript/JavaScript 和 Python 的四小节和声生成支持 `ending`。在 C 大调落到主和弦时给出 C、F、G、C，在属和弦上衔接后续时给出 C、Am、Dm、G。显式设置会传给 Provider，外部候选也会核对末尾级数。再次应用候选时也核对该设置。两种语言打开现有 OSTFP 的示例验证了属和弦输出。四语使用指南和 API 索引已更新。 [和声示例与 API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

33e3e8f0 的 Windows、macOS 分发任务在隔离分发环境中通过修正后的现有 OSTFP 测试。Ubuntu 独立 DSP 任务通过，包括两个 MCP 连接。Ubuntu 分发任务停在既有翻译检查。下一步连接本地压缩与 WAV 测量，对比同一区间的峰值和 RMS。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47457154798)

<a id="ローカルmcpからpcm16-wavを圧縮する"></a>
## 通过本地 MCP 压缩 PCM16 WAV

从 develop 764124df 起，面向 PCM16 的本地 MCP 服务器提供独立压缩器。Windows 上验证了兼容库的工具发现、旧 ABI 1 库不公布该工具、输入与输出模式，以及保留现有文件和原始输入。MCP 每块处理 1 帧，直接 CLI 每块处理 3 帧，输出 WAV 逐字节一致。既有的独立 WAV 检测进程在本地 Windows 退出时超时，联动检测暂缓。 [本地 MCP 示例](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

764124df 的 Windows 分发测试把 ZIP 内的原 Core 与检出后换行格式不同的单独 Core 作了比较。JavaScript 和 Python 测试均已改用 ZIP 成员的实际字节。a6285558 的 Windows、macOS 分发和 Ubuntu 独立检查通过。两个提交的 Ubuntu 分发均停在既有翻译检查。下一步为离线和声增加终止目标及 Provider 候选验证。正式发布暂缓。 [764124df 的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47456105219) · [a6285558 的 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47454528539)

<a id="既存ostfpに和声候補を適用する"></a>
## 将和声候选应用到现有 OSTFP

从 develop a6285558 起，TypeScript/JavaScript 和 Python 可将和声候选应用到现有 OSTFP 2.0。分别核验 ZIP 和内含 Core，并更新相应 Production Session 引用和 Manifest 哈希。示例保留附属素材的字节、制作设置和素材绑定。含相同 Core 的另一 ZIP、以及由另一 Core 生成的候选均作为过期输入拒绝。带 Audio Model 的项目可以读取，但因需独立审查而拒绝应用候选。 [四语图解与示例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Windows 上通过全部 99 项 JavaScript 测试、86 项 Python 测试和两个示例。两种语言生成的 ZIP 均为 3,138 字节，SHA-256 为 `a54de399bc5eb1603ea936c4c527345e3a9dac0d5c73c28793e36d564f5dcf7f`。Validator 自动识别读取两份输入及输出，均无诊断。宿主保存、撤销和真实 AI 通信不在本次验证范围内。下一步是通过本地工具调用独立 DSP 的 WAV 压缩器，并与直接运行 CLI 生成的 PCM 比对。正式发布暂缓。

<a id="独立コンプレッサーでpcm16-wavを書き出す"></a>
## 用独立压缩器写出 PCM16 WAV

从 develop f667f708 起，独立 Python 客户端可处理单声道或立体声 PCM16 WAV 并写入新 WAV。保留原采样率和帧数，尾音为 0 帧。左右共用增益和释放在按 1、2、4、10 帧分块时生成相同 PCM。Windows 上通过 5 项 WAV 压缩器、5 项 Python 压缩器和 5 项既有 WAV FIR 测试。截断输入不会留下部分输出，已有目标文件不会被覆盖。增加了四语指南和机器可读的设置描述。 [WAV 图解和命令](../sdk/portable-dsp/README.md#compress-pcm16-wav)

下一步验证将和声候选应用到现有 OSTFP 的限定事务，检查 Score 和 Production 的固定引用更新、无关成员的字节完整保留，以及拒绝需审查的附属文档。独立 DSP 将继续实现从外部工具调用 WAV 压缩器的路径。正式发布暂缓。

<a id="4小節の和声をオフラインで生成する"></a>
## 离线生成四小节和声

从 develop ecc97555 起，TypeScript/JavaScript 和 Python 可针对 OSTF Core 6.0.0 指定范围生成并核对四小节和弦候选。内置引擎在 C 大调给出 C、F、G、C，替换的 Provider 以另一 PPQ 给出 D♭、B♭m、Cdim、A♭。两个 SDK 保留原始字节，仅修改 harmony.chords，并从新的 OSTFP 重新读取。检查覆盖受保护区间、与现有和弦重叠、候选被修改、源字节过期、ID 冲突和不支持的条件。Windows 上通过全部 98 项 JavaScript 测试、85 项 Python 测试和两个示例。API 索引和 Overview 均已更新四语版本。 [图解与运行示例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

两个 SDK 生成的 Core 逐字节一致，SHA-256 为 `3dfb958ce664c7832a447626b9031731dcd5ea5f24fa4c00164f366700786b68`。Validator 打开时没有诊断。ecc97555 的 Windows、macOS 分发及 Ubuntu 独立任务通过，Ubuntu 分发停在既有翻译检查。下一步用独立 Portable DSP Python 客户端处理 PCM16 WAV，验证输入、输出和异常时保持原状，再利用现有 OSTFP 的附属文档引用检查和声候选的应用。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47451248208)

<a id="pythonから使う独立コンプレッサー"></a>
## 从 Python 使用独立压缩器

从 develop aa68a121 起，Python 示例通过标准库 ctypes 调用已安装的 Portable DSP C 库。Windows 的 5 个用例检查了左右共用增益和释放、无效配置与缓冲区、数值异常时保持原状、使用后释放，以及不含压缩器的旧 ABI 1 DLL。运行示例和四语指南也已核对。 [Python 指南](../sdk/portable-dsp/README.md#python-compressor)

Music Generation Engine 的方向获批后，首先验证四小节和声候选以及向 Core 的限定保存。Portable DSP 的下一项是在 Python 客户端处理 PCM16 WAV。正式发布暂缓。

<a id="c-abiから使う独立コンプレッサー"></a>
## 通过 C ABI 使用独立压缩器

从 develop fd77dc54 起，ABI 版本 1 新增四个 Float32 压缩器函数供外部程序调用。Windows Clang 通过了独立源码的 9 项原生与 C 测试，以及使用已安装 DLL 的独立 C 项目的 1 项测试。检查覆盖复制配置、失败时保留输出指针、缓冲区和内部状态、重置及空块。四语指南中的 C 代码编译后得到 2 和 −1，DLL 保留了既有的 18 个符号并新增 4 个。 [C ABI 指南](../sdk/portable-dsp/README.md#c-abi-compressor)

独立 C++ 版本 59016cf1 的 Windows、macOS 分发及 Ubuntu 独立任务通过。Ubuntu 分发停在既有翻译检查。下一步是用 Python 标准库调用 C ABI，验证设置、缓冲区和句柄释放。Music Generation Engine 的设计已记录，实施尚待批准。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47449460316)

<a id="オフライン生成と外部aiを共通化する設計提案"></a>
## 统一离线生成与外部 AI 的设计提案

以 develop 59016cf1 为基准，调查了 Core 和声、Generative Music 1.2、Generation Exchange 1.1、AI 连接、Analysis、Validator 和 Converter 的实现范围。增加了四语设计资料和 Overview 入口。手写的 Core 6.0 和弦方案经两个 Validator 检查均无诊断。生成引擎、和声变更、将候选结果采纳到 OSTFP 及面向 6.0 的外部交换仍待实现。计划在批准后验证和声候选的范围并开始最小离线生成。Portable DSP 的下一项是独立压缩器的 C ABI。正式发布暂缓。 [Music Generation Engine 设计提案](../../../MUSIC_GENERATION_ENGINE.zh.md)

<a id="独立c版のステレオコンプレッサー"></a>
## 独立 C++ 库中的立体声压缩器

从 develop d7de317f 开始，独立 C++17 Portable DSP 库加入了 Float32 压缩器。Windows Clang 构建了独立副本，共通过 9 项原生与既有 C ABI 测试，以及另一个使用已安装库的项目中的 3 项测试。检查覆盖分块、交错及逐通道处理、软拐点、重新初始化以及出错时保留缓冲区与包络。示例输出为 (2, −1) 和约 (0.3535534, −1.414214)。生成了四语独立使用指南，并检查了图示和示例链接。 [独立使用指南](../sdk/portable-dsp/README.md#stereo-compression)

d7de317f 的 Windows 与 macOS 分发任务以及 Ubuntu 独立任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是为外部使用者实现压缩器的 C ABI，并另外参照现有 Generative Music 和 Generation Exchange 撰写 Music Generation Engine 设计提案。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47448285523)

<a id="左右共通のコンプレッサー"></a>
## 左右联动压缩器

从 develop 921693aa 开始，两个 SDK 的串行图加入了带内部检测器的压缩器。振幅更大的声道决定左右共用的增益。两个示例针对输入 (4, −2) 都施加了 0.5 倍增益。硬拐点、软拐点、独立的起音与释放、补偿增益、数值异常时已完成的帧均与独立十进制参考值吻合。串行渲染器会报告外部检测器尚未支持。为适配新增能力声明，测试中的声明大小上限从 16 KiB 调整到 32 KiB。 [四语图解与 OSTFP](../../../guides/zh/audio.md#linked-compressor)

Windows 上的 TypeScript 构建、全部 72 项 JavaScript 测试、65 项 Python 测试、两个示例及 API 索引检查通过。921693aa 的 Windows 与 macOS 分发任务以及 Ubuntu 独立任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是在独立 C++17 运行时中实现同一内部检测器，检查 Float32 缓冲区布局、块边界、重置及失败时缓冲区和状态的保留。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47447309608)

<a id="ステレオリミッターの先読みと出力位置"></a>
## 立体声限制器的前瞻与输出位置

从 develop 27fa8401 开始，两个 SDK 实现了前瞻限制器的延迟与左右联动峰值检测。前瞻两帧时，后续右声道峰值把输入第 0 帧的两个声道都衰减至四分之一，再送到原始输出的第 2 帧。测试涵盖开头静音、末尾零输入和剩余延迟输出、声明的补偿数值、峰值窗口更新及内存上限。Windows 上的 TypeScript 构建、全部 71 项 JavaScript 测试、64 项 Python 测试和两个示例均通过。两种语言新增的释放检查也通过。 [图解与运行示例](../../../guides/zh/audio.md#sample-peak-limiter)

下一步是在两个 SDK 中实现带内部检测器的压缩器，检查硬拐点与软拐点、起音与释放、左右联动增益和补偿增益。正式发布暂缓。

27fa8401 的 Windows 与 macOS 分发任务以及 Ubuntu 独立任务通过。Ubuntu 分发任务停在既有翻译检查。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47446461668)

<a id="先読みゼロのステレオリミッター"></a>
## 零前瞻立体声限制器

从 develop f4001d60 开始，两个 SDK 的串行图都实现了左右联动的采样峰值限制器。两个示例结果相同：左声道先越过上限，共用增益随后恢复，右声道的峰值再次触发衰减。Portable DSP 1.0.0 和 1.1.0 的测试涵盖与增益、延迟组合，数值出错时只返回已完成的帧，以及拒绝正前瞻。Windows 上的 TypeScript 构建、全部 71 项 JavaScript 测试、64 项 Python 测试和 API 索引检查均通过。f4001d60 的 Windows 与 macOS 分发任务以及 Ubuntu 独立任务通过。Ubuntu 分发任务停在既有翻译检查。 [四语指南](../../../guides/zh/audio.md#sample-peak-limiter)

下一步是在两个 DSP 渲染器中实现正前瞻，检查延迟缓冲区、左右共用的前瞻范围、末尾补零、图的延迟补偿和内存上限。正式发布暂缓。

<a id="符号なしpcm8のwav区間をfir係数として読む"></a>
## 将无符号 PCM8 WAV 区间读取为 FIR 系数

从 develop 55af494c 开始，两个 SDK 的 FIR 均可读取无符号 PCM8，并将 128 转为零振幅。Windows 上通过了 TypeScript 构建、12 项相关 JavaScript 测试、11 项串行 Python 测试、两个运行示例和 API 索引生成检查。核对了 0、128 和 255 的转换、左右通道共享单声道系数、奇数长度 RIFF 数据的读取及对缺少填充的拒绝。 [四语指南](../../../guides/zh/audio.md#pcm8-fir)

575cf0e1 的 Ubuntu 独立任务及 Windows 和 macOS 分发任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是在两个 SDK 的串行渲染器中实现零前瞻采样峰值限制器，检查左右通道联动衰减与释放，以及现有处理链中途出错的情况。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47443242481)

<a id="ieee-float32のwav区間をfir係数として読む"></a>
## 将 IEEE Float32 WAV 区间读取为 FIR 系数

从 develop 575cf0e1 开始，两个 SDK 的 FIR 均支持标准 IEEE Float32 和扩展 WAV 的浮点子类型。Windows 上通过了 TypeScript 构建、全部 69 项 JavaScript 测试、全部 62 项 Python 测试、两个运行示例和 API 索引生成检查。检查覆盖振幅超过 1，以及所选区间内对 NaN 和无穷大的拒绝。原有整数 PCM 验证继续拒绝浮点 WAV。 [四语指南](../../../guides/zh/audio.md#float32-fir)

9448d3d4 的 Ubuntu 独立任务及 Windows 和 macOS 分发任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是从无符号 PCM8 WAV 读取 FIR 系数，测试 0、128 和 255 对应的振幅，以及立体声通道共享单声道响应。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47442411649)

<a id="整数pcm32のwav区間をfir係数として読む"></a>
## 将整数 PCM32 WAV 区间读取为 FIR 系数

从 develop 9448d3d4 开始，两个 SDK 均可把全部位均有效的有符号 PCM32 WAV 指定区间读作 FIR 系数。Windows 上通过了 TypeScript 构建、10 项相关 JavaScript 测试、全部 61 项 Python 测试、两个运行示例和 API 索引生成检查。等振幅 PCM16、PCM24 和 PCM32 得到了相同的 FIR 响应，并核对了有符号端点值和一个量化步长的系数。 [四语对照示例](../../../guides/zh/audio.md#wav32-fir) · [OSTFP 测试文件](../../../../examples/sdk/serial-wav32-fir.ostfp)

c7ce7bb2 的 Ubuntu 独立任务及 Windows 和 macOS 分发任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是分别支持 IEEE Float32 WAV，验证绝对振幅超过 1 的有限值，以及所选区间内的非有限值。整数 PCM 比较将继续按原有范围测试。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47441451347)

<a id="pcm24のwav区間をfir係数として読む"></a>
## 将 PCM24 WAV 区间读取为 FIR 系数

从 develop c7ce7bb2 开始，PCM 比较与 FIR 共用有符号 PCM16 和 PCM24 解码，也支持有效位数为 24 的扩展 PCM24。Windows 上通过了 TypeScript 构建、67 项 JavaScript 测试、60 项 Python 测试、两个运行示例和 API 索引生成检查。核对了等振幅 PCM16 和 PCM24 的 FIR 响应、正负端点值以及一个量化步长的系数。 [四语对照示例](../../../guides/zh/audio.md#wav24-fir) · [OSTFP 测试文件](../../../../examples/sdk/serial-wav24-fir.ostfp)

下一步是在两个 SDK 的 FIR 中支持有符号 PCM32 WAV 区间，验证正负端点值及与 16 位和 24 位数据的振幅一致性。正式发布暂缓。

<a id="wavの指定区間をfir係数として使う"></a>
## 将指定 WAV 区间用作 FIR 系数

从 develop f107ffba 开始，两个 SDK 均可把 Production Session 声明的 PCM16 WAV 指定区间读作 FIR 系数。Windows 上通过了 TypeScript 构建、每种语言各七项相关测试、两个运行示例和 API 索引生成检查。检查覆盖所有通道共用单声道响应，以及左右通道各用独立响应。采样率、范围或通道不匹配，以及绑定或摘要引用缺失时均拒绝处理，当时也会报告 PCM24 尚未支持。 [四语图解](../../../guides/zh/audio.md#wav-fir) · [OSTFP 测试文件](../../../../examples/sdk/serial-wav-fir.ostfp)

f107ffba 的 Ubuntu 独立任务及 Windows 和 macOS 分发任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是在两个 SDK 的 `dsp-render` 中支持 PCM24 系数，核对正负端点值及与 PCM16 的振幅一致性。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47440050698)

<a id="ostfpの係数リソースをfirの入力にする"></a>
## 将 OSTFP 系数资源用作 FIR 输入

从 develop 9738631e 开始，两个 SDK 的 Portable DSP 1.0.0 和 1.1.0 串行图均可读取 Manifest 绑定的 binary64 系数。Windows 上通过了 TypeScript 构建、每种语言各六项相关测试、两个脉冲示例和 API 索引生成检查。检查覆盖资源类型、系数数量、字节长度、非有限值、绑定缺失以及处理量与历史记录上限。 [四语图解](../../../guides/zh/audio.md#resource-fir) · [OSTFP 测试文件](../../../../examples/sdk/serial-resource-fir.ostfp)

7de4bfc6 的 Ubuntu 独立任务及 Windows 和 macOS 分发任务通过。Ubuntu 分发任务停在既有翻译检查。下一步是在两种语言的 `dsp-render` 中复用现有 PCM 解析器，将 Production Session 绑定的 WAV 指定区间用于 FIR。计划验证共享单声道和逐通道响应、采样率及范围匹配。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437607015)

<a id="mcpでfirの出力を受け取りピークrmsとテールを測る"></a>
## 在不同 MCP 会话中测量 FIR 的峰值、RMS 与尾音

从 develop d9fbfa43 起，示例将 FIR 返回的 WAV 文件名传给另一 MCP 会话中的检测器。Windows 使用 MCP 1.30.0 验证了与输入相同区间的峰值和 RMS、单独测量新增尾音、精确的 PCM 与空 WAV。既有延迟和低通的衔接也通过。 [四语测量示例](../sdk/portable-dsp/README.md#fir-mcp-analysis)

下一步是在 `sdk/typescript/src/dsp-render.ts` 与 `sdk/python/src/ostf_sdk/_dsp_render.py` 中把 Manifest 绑定的 binary64 系数素材载入 FIR。计划使用两种语言共享的数据检查系数数量与字节长度、非有限值、素材缺失和处理上限。正式发布暂缓。

<a id="mcpクライアントからwav用firを発見して実行する"></a>
## 从 MCP 客户端发现并运行 WAV FIR

从 develop 7de4bfc6 起，本地 PCM16 MCP 适配器提供 FIR。Windows 上使用 MCP 1.30.0 验证了工具发现、立体声输出与尾音、日文文件名、无效系数或路径，以及数值错误后不发布输出。使用两份缺少 FIR 的旧库时列表未公布该工具。既有延迟与低通分析流程以及四语指南生成也通过。 [四语指南](../sdk/portable-dsp/README.md#fir-wav)

0856d2c2 的 Ubuntu 独立任务以及 Windows、macOS 分发通过。Ubuntu 分发在既有翻译检查处停止。下一步是在 `sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py` 运行 FIR，并把返回的文件名传给检测器，测量原始区间的峰值与 RMS 和新增尾音。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437088149)

<a id="pcm16-wavにfirを適用し操作をjsonで発見できるようにする"></a>
## 对 PCM16 WAV 应用 FIR 并以 JSON 提供操作描述

从 develop 0856d2c2 起，独立 Python CLI 可对 PCM16 WAV 应用固定系数 FIR。无需打开文件或库即可用 JSON 查询系数数组、尾音选项和结果字段。Windows 通过了 5 项 FIR 测试、10 项既有延迟与低通测试，以及四语资料的生成检查。验证了尾音、分块、空 WAV、无效系数和中途处理失败时清理暂存输出。 [四语指南](../sdk/portable-dsp/README.md#fir-wav)

9e2803e8 的 Ubuntu 独立任务以及 Windows 和 macOS 分发通过，Ubuntu 分发在既有翻译检查处停止。下一步是在 `sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py` 中加入 FIR，并用独立客户端验证支持库上的发现、处理和错误，以及旧库公布的操作范围。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436686019)

<a id="共有ライブラリのfirを独立したpythonコードから使う"></a>
## 从独立 Python 代码使用共享库的 FIR

从 develop 9e2803e8 起，Python 示例可调用已安装 Portable DSP 的 FIR。Windows 使用新旧库通过了共 31 项测试。FIR 检查涵盖立体声历史、重置、区分无效大小与数值错误，并实际加载缺少 FIR 函数的 ABI 版本 1 DLL 验证诊断。公开示例与可运行示例显示同样的三抽头响应。 [四语 Python 指南](../sdk/portable-dsp/README.md#python-fir)

560643bc 的 Ubuntu 独立任务以及 Windows 和 macOS 分发通过。Ubuntu 分发在既有翻译检查处停止。下一步是使用 `sdk/portable-dsp/examples/c-api/pcm16_wav.py` 实现 PCM16 WAV FIR，并验证机器可读的操作描述、尾音、分块及失败时的输出。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436195960)

<a id="オプションのc-abiから固定係数firを使う"></a>
## 通过可选 C ABI 使用固定系数 FIR

从 develop 560643bc 起，ABI 版本 1 支持 FIR 准备、处理、重置和释放。Windows 通过了 8 项核心库与 C 测试、使用安装共享库的独立 C 测试以及四语 C 示例。验证了复制系数、区分无效大小与数值错误、失败后样本与历史以及重置。 [四语 C ABI 指南](../sdk/portable-dsp/README.md#c-abi-fir)

下一步是在 `sdk/portable-dsp/examples/c-api` 中增加直接调用共享库的 Python 示例，复用现有流生命周期，并验证打开缺少 FIR 函数的旧库时的诊断。正式发布暂缓。

<a id="ostfファイルなしで固定係数firを使う"></a>
## 无需 OSTF 文件即可使用固定系数 FIR

从 develop aa0a930c 起，独立 C++ 库加入 `portable_dsp::Fir`。准备时复制系数，支持交错或按声道分开的 Float32。Windows 通过了 8 项核心库和 C ABI 测试、2 项使用安装库的独立项目测试和四语共享示例。验证了抽头顺序、立体声历史、布局切换，以及数值错误后保留样本与历史。 [四语指南](../sdk/portable-dsp/README.md#standalone-fir)

下一步是通过 `sdk/portable-dsp/include/portable_dsp/c_api.h` 和 `sdk/portable-dsp/src/c_api.cpp` 提供独立 FIR，并在独立 C 构建中验证系数复制、区分缓冲区大小和数值错误、重置。正式发布暂缓。

<a id="直列グラフでインラインfirを処理する"></a>
## 在串行图中处理内联 FIR

从 develop 7168ea47 起，Portable DSP 1.0.0 与 1.1.0 串行图可应用内联系数 FIR。Windows 通过了 TypeScript 构建、64 项 JavaScript 测试、57 项 Python 测试、两种语言的示例及 API 索引检查。验证了冲激、立体声历史、抽头顺序、次正规数、尾音、数值错误、处理与历史上限。使用含素材的既有 OSTFP 测试时，外部资源或音频素材指定的滤波核返回不支持诊断。安装后的分发测试留待 CI 确认。 [四语图解](../../../guides/zh/audio.md#inline-fir) · [共享测试数据](../../../../sdk/fixtures/serial-inline-fir.json)

2cbbca00 的 Windows 和 macOS 分发通过了已安装 SDK 的二阶滤波器测试。Ubuntu 分发仍待通过既有翻译检查。下一步是在 `sdk/portable-dsp` 中加入无需 OSTF 项目的固定系数 FIR，并用共享冲激和立体声输入验证 C++ Float32 输出。正式发布暂缓。 [分发 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432957286)

<a id="独立版portable-dspでも安定限界付近の係数を扱う"></a>
## 在独立 Portable DSP 中处理接近稳定边界的系数

从 develop 2cbbca00 起，独立 C++ 与 TypeScript/Python 图处理使用相同的分母检查，避免单位圆附近的舍入误差。Windows 通过了 7 项 C++ 与 C ABI 测试、1 项使用安装库的独立 C 测试和 4 项 Python ctypes 测试。验证了拒绝边界上的极点，以及使用略靠内侧的系数得到冲激响应。 [四语指南](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

74e7b600 的 Windows 和 macOS 分发任务与 Ubuntu 独立任务通过。Ubuntu 分发在既有翻译目录检查处停止。下一步是在 `sdk/typescript/src/dsp-render.ts` 与 `sdk/python/src/ostf_sdk/_dsp_render.py` 中加入内联系数 FIR，用共享输入核对按升序乘加、各声道历史、处理与历史上限。正式发布暂缓。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432354551)

<a id="ゲイン2次フィルターディレイを同じグラフで検証する"></a>
## 在同一串行图中验证增益、二阶滤波与延迟

从 develop 74e7b600 起，共享案例覆盖了节点列表与连接顺序不同、延迟尾音、处理上限和数值错误中止的帧位置。新增单位圆附近的稳定系数因舍入被拒绝的案例，并修正了两个 SDK。Windows 通过了 TypeScript 构建和两种语言各 4 项相关测试，分发 CI 在安装软件包后也运行相同测试。 [四语图解](../../../guides/zh/audio.md#biquad) · [共享测试数据](../../../../sdk/fixtures/serial-biquad.json)

下一步是在同一边界条件下验证 `sdk/portable-dsp/src/biquad.cpp` 的稳定性判断并增加 C++ 与 C ABI 测试，之后实现串行图的内联 FIR。正式发布暂缓。

<a id="ostf-sdkの直列グラフで2次フィルターを処理する"></a>
## 在 OSTF SDK 串行图中处理二阶滤波器

从 develop 03ad05c2 起，TypeScript/JavaScript 和 Python 支持 Portable DSP 文档中的固定系数二阶滤波器。Windows 通过了 TypeScript 构建、63 项 JavaScript 测试和 56 项 Python 测试。两种语言的示例打开同一 OSTFP 得到相同冲激响应。1.0.0 和 1.1.0 图验证了按声道保留历史、次正规数、尾音，以及发生数值错误时返回失败帧之前的完整帧。 [四语图解](../../../guides/zh/audio.md#biquad) · [共享测试数据](../../../../sdk/fixtures/serial-biquad.json)

develop 03ad05c2 的独立 Python 示例通过了 Ubuntu 独立任务。同次运行的 Ubuntu 分发任务因既有文档中有 7,534 项译文未登记，在整体本地化检查中停止。macOS 和 Windows 分发任务均通过。 [独立任务](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467687) · [本地化检查](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467571)

下一步是扩展 `sdk/fixtures/serial-biquad.json` 和两种语言的字节契约测试，检查增益、二阶滤波与延迟置于同一串行图时的处理顺序、尾音、帧数上限和重复执行。正式发布暂缓。

<a id="pythonから2次フィルターを使い数値エラーを区別する"></a>
## 从 Python 使用二阶滤波器并区分数值错误

从 develop ff99e058 起，独立 Python 示例接收五个归一化系数。它与其他示例共享句柄所有权及缓冲区验证，并以不同异常区分无效块大小与数值错误。Windows 通过了使用已安装 DLL 的 16 项测试和四语示例。验证了非有限输入或溢出后的样本和历史。 [四语指南](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

下一步是在 Ubuntu 验证独立 Python 示例，并在 `sdk/typescript/src/dsp-render.ts` 与 `sdk/python/src/ostf_sdk/_dsp_render.py` 中加入 OSTF 既有的静态二阶滤波器。计划用共享样本验证每次 `float64-ordered` 运算后的次正规数处理，以及失败时只返回完整帧。正式发布暂缓。

<a id="c-abiで2次フィルターの数値エラーを区別する"></a>
## 区分二阶滤波器 C ABI 的数值错误

从 develop 754edf60 起，可选 C ABI 提供归一化二阶滤波器的准备、处理、重置和释放。无效块大小返回状态 1，非有限输入或结果超出 Float32 返回状态 4。Windows 通过了 7 项核心库与 C 测试、1 项使用安装库的独立 C 测试和四语 C 示例。验证了失败块的样本及历史保持不变。 [四语指南](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

develop ff99e058 在 Ubuntu 通过了使用已安装库的独立 C 测试。Windows 使用 ctypes 加载 `artifacts/portable-low-pass-1796418227/install-c-biquad/bin/libportable_dsp_c.dll`，与参考值对比了两种状态及出错后的冲激响应。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429765603/job/145379655649)

<a id="独立cランタイムに正規化係数の2次フィルターを追加する"></a>
## 为独立 C++ 运行库加入归一化二阶滤波器

从 develop b8eb1757 起，独立 Portable DSP 增加 `Biquad`。它按 5.4 的 Portable DSP §9.1 所规定的系数顺序更新 binary64 历史，并将验证后的音频块以 Float32 返回。Windows 通过了 7 项核心库和 C 测试，涵盖独立计算的冲激、分块、按声道分开的缓冲区、拒绝不稳定系数，以及输入非有限数或发生溢出时保留样本与历史。四语代码示例也使用已安装的库编译运行。 [四语指南](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

develop 754edf60 在 Ubuntu 通过了包含二阶滤波器的独立测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429143476/job/145377538546)

<a id="ローパスの出力をmcpの区間比較に渡す"></a>
## 将低通输出交给 MCP 分窗比较

从 develop de4da719 起，示例在已有的双连接 MCP 客户端中串联低通处理、峰值与 RMS 比较。Windows 独立测试和四语示例以每窗两帧比较共三帧，验证了左声道峰值从 `[32767,32768]/32768` 变为 `[23987,22266]/32768`，也检查了各窗的 RMS。 [四语指南](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

develop b8eb1757 通过了 Ubuntu 上使用两个连接的低通比较测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47428590768/job/145375537461)

<a id="wavのローパス処理をローカルmcpで公開する"></a>
## 通过本地 MCP 提供 WAV 低通滤波

从 develop 4c2222d8 起，新增 PCM16 低通功能描述。安装库提供相应的 C 函数时，现有本地 MCP 服务会提供该滤波器。Windows 上运行了 10 项 WAV 测试、独立 MCP 测试和四语示例，验证了功能发现、输出 PCM、拒绝奈奎斯特频率，以及使用仅提供延迟的旧 DLL 启动和处理。 [四语指南](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

develop de4da719 在 Ubuntu 通过了本地 MCP 测试。 [Ubuntu MCP 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427886918/job/145373086330)

<a id="pcm16-wavを小さなブロックでローパス処理する"></a>
## 用小块对 PCM16 WAV 进行低通滤波

从 develop d9ca1ebd 起，Python 示例使用已安装的 C 库对 PCM16 WAV 进行低通滤波并写入新 WAV，与延迟共用 WAV 输入输出。Windows 上的 4 项低通 WAV 测试、5 项延迟 WAV 测试、MCP 集成和四语示例均通过。按 1、2、3 帧分块的输出 PCM 一致，也验证了半值舍入。 [四语指南](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

develop 4c2222d8 在 Ubuntu 通过了使用已安装库的 PCM16 低通测试。 [Ubuntu WAV 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427110476/job/145370403418)

<a id="pythonから1次ローパスを呼び出す"></a>
## 从 Python 调用一阶低通

从 develop 6ef6c181 起，独立 Python 示例通过 C ABI 使用一阶低通。它与延迟共用句柄所有权管理和 Float32 缓冲区检查，支持分块处理、重置历史和退出时释放。Windows 使用已安装 DLL 的 18 项测试及四语示例均通过。 [四语指南](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

develop d9ca1ebd 在 Ubuntu 通过了使用已安装库的 Python 低通测试。Windows 在 48 kHz 采样率、12 kHz 截止频率下，将输入 `[32767,0,0,0,-32768,0]` 按 1、2、3 帧分块处理，得到了预期的 PCM16 `[23987,0,6427,0,-22266,0]`。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47426384973/job/145367884503)

<a id="c-abiから1次ローパスを呼び出す"></a>
## 通过 C ABI 调用一阶低通

从 develop 9d9653c5 起，可选 C ABI 支持创建一阶低通、处理交错音频、重置和释放，并与固定延迟共用参数检查。Windows 通过了 6 项核心库和 C 测试、1 项使用已安装库的独立 C 测试、9 项既有 Python 增益与延迟测试，以及四语 C 示例。还验证了 10 个导出符号和跨两块的冲激响应。 [四语指南](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

develop 6ef6c181 在 Ubuntu 通过了使用已安装库的独立 C 测试。Windows 使用 ctypes 加载 `artifacts/portable-low-pass-1796418227/install-c-low-pass/bin/libportable_dsp_c.dll`，确认分块冲激响应与 C++ 参考一致。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425797456/job/145365843668)

<a id="独立cランタイムに1次ローパスを追加する"></a>
## 为独立 C++ 运行库加入一阶低通

从 develop 58d2e56b 起，独立 C++ 库提供 `OnePoleLowPass`。它处理交错或按声道分开的 Float32 缓冲区，并跨块保留各声道的历史。Windows 的 6 项核心库和 C 测试验证了 48 kHz 与 96 kHz 采样率下 6 kHz 截止点的振幅约为 0.7071、冲激响应，以及拒绝重叠缓冲区和无效设置。四语 C++ 示例均使用已安装的库编译运行。 [四语指南](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

develop 9d9653c5 在 Ubuntu 通过了包含一阶低通的独立程序测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425244984/job/145363911573)

<a id="wavディレイの生成物を別のmcpツールで検査する"></a>
## 用另一项 MCP 工具检查 WAV 延迟的输出

从 develop 680f9228 起，客户端示例通过两个 MCP 会话串联 WAV 延迟与峰值检查。它将延迟输出的文件名和帧数传给第二项工具。Windows 独立测试和四语命令验证了两声道的峰值均从第 0 帧移到第 2 帧，输出 PCM 一致，空输入时两个峰值位置及差值均为 null。 [四语指南](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

develop 58d2e56b 通过了 Ubuntu 上使用两个连接的 MCP 客户端测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47424575881/job/145361604223)

<a id="wavディレイをローカルmcpツールとして公開する"></a>
## 将 WAV 延迟公开为本地 MCP 工具

从 develop b5c1ac84 起，可选 stdio MCP 适配器使用已安装的 C 延迟，并复用现有功能描述和 WAV 渲染。Windows 独立客户端与四语示例验证了工具发现、包含尾音的 PCM、Unicode 输出文件名、拒绝文件夹之外的名称，以及保留已有输出。 [四语指南](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

develop 680f9228 在 Ubuntu 上通过了独立 MCP 测试。外部 AI 客户端与网络连接尚未验证。 [Ubuntu MCP 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423916530/job/145359339304)

<a id="wavディレイの引数と結果を機械可読にする"></a>
## 以机器可读形式描述 WAV 延迟的参数与结果

从 develop 823dbbfb 起，独立 Python WAV 延迟提供 `--describe`。外部程序可在打开 C 库或 WAV 前获取所需的 ABI、音频格式、参数和帧数汇总的 JSON Schema。Windows 上的 5 项独立 WAV 测试和四语指南命令均通过，描述中的默认值与结果字段也与实际输出一致。 [四语指南](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

develop b5c1ac84 通过了 Ubuntu 上包含功能描述的独立 WAV 测试。 [Ubuntu 功能描述验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423354228/job/145357368766)

<a id="pythonからpcm16-wavに固定ディレイをかける"></a>
## 从 Python 对 PCM16 WAV 应用固定延迟

从 develop 1c005aed 起，独立 Python 示例将 PCM16 WAV 分成小块，并使用已安装的 C 延迟处理。输出可以保持原长度或包含尾音。Windows 上的 4 项测试与四语示例验证了 PCM16 极值、短单声道和空输入、原始输入保留，以及保留处理期间其他用户创建的输出文件。 [四语指南](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

develop 823dbbfb 通过了 Ubuntu 上使用安装库的 Python WAV 测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422891036/job/145355770289)

<a id="インストール済みの固定ディレイをpythonから使う"></a>
## 从 Python 使用已安装的固定延迟

从 develop 032a7108 起，独立示例在 Python 中持有 C 固定延迟，处理音频块、重置历史并在退出上下文时释放句柄。Windows 使用已安装 DLL 通过了 5 项延迟测试和 4 项增益测试，四语示例也通过。验证内容包括跨块历史、无效长度时保留输入和历史、异常时释放，以及拒绝已释放的句柄。 [四语指南](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

develop 1c005aed 在 Ubuntu 通过了使用安装库的 Python 延迟测试。Windows 对含极值的输入 `[(-32768,32767),(16384,-1200),(1,-1)]` 应用两帧延迟，验证 PCM16 中两帧静音后严格保留原始三帧。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422478479/job/145354326271)

<a id="c-abiで音声ブロックをまたいで固定ディレイをかける"></a>
## 通过 C ABI 跨音频块应用固定延迟

从 develop 2c13bc39 起，不透明的 C 句柄保存已创建的固定延迟，用于就地处理 Float32 音频块、重置历史和释放。Windows 上通过了 5 项核心库及 C 测试、1 项从独立安装目录使用的 C 测试和 4 项现有 Python 增益测试。四语 C 示例也均已编译运行。Windows 使用静态链接消除了添加延迟后引入的额外编译器 DLL 依赖。 [四语指南](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

develop 032a7108 在 Ubuntu 上通过了使用已安装库的 C 测试及现有 Python 增益测试。Windows 通过 ctypes 直接调用已安装的 DLL，验证了创建、跨块处理两帧延迟、重置和释放。尚未强制注入内存分配失败，也未构建 macOS 版本。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47421618087/job/145351335790)

<a id="インストール済みのc-abiをpythonから使う"></a>
## 从 Python 使用已安装的 C ABI

从 develop 8b1a1dc4 起，独立示例使用标准库 ctypes 加载 Portable DSP 共享库。示例检查 ABI 版本，就地处理对齐、可写、连续的 Float32 缓冲区。Windows 上从另一目录加载安装 DLL 的 4 项测试和四语示例均通过。测试覆盖了 ABI 不匹配、只读、不连续、未对齐缓冲区、无效增益和空输入。 [四语指南](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

develop 2c13bc39 上，Ubuntu 通过了使用安装库的 Python 测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420651102/job/145347969289)

<a id="独立アプリ向けのc-abiで固定ゲインを処理する"></a>
## 在独立应用中通过 C ABI 应用固定增益

从 develop 744588ef 起，Portable DSP 的可选共享库提供 ABI 版本查询和 Float32 固定增益。公开头文件为 `sdk/portable-dsp/include/portable_dsp/c_api.h`。Windows LLVM-MinGW 通过 5 项核心库及 C 示例测试、1 项独立 C 安装库测试，以及默认的仅 C++ 构建和安装。DLL 导出了声明的两个符号，C 输出符合 `[0.25,-0.25,0.5,-0.125]`。 [四语指南](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

develop 8b1a1dc4 在 Ubuntu 通过了使用安装库的独立 C 测试。Windows 上的 Python 加载 `artifacts/portable-c-abi-1796416351/install/bin/libportable_dsp_c.dll`，验证了 ABI 版本 1、相同输出，以及无限增益时缓冲区保持不变。macOS 构建、外部 AI 客户端连接和长期二进制兼容性尚未验证。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420107985/job/145346084670)

<a id="対応する区間でmidsideのピークとrmsを同時に比較する"></a>
## 同时比较对齐窗口内的 Mid/Side 峰值和 RMS

从 develop 1d322488 起，独立对比 JSON、本地 JSON 和 stdio MCP 还返回 Mid/Side 最大绝对幅值及其差值，可在一次请求中同时选择峰值和 RMS。Windows 的 WAV 与独立 MCP 测试及四语示例确认，处理后的第二个窗口中两个分量的峰值均为 0.25，RMS 约为 0.176777。 [四语指南](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

含峰值对比的 develop 744588ef 通过 Ubuntu 独立构建和 stdio MCP 测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47419357902/job/145343491618)

<a id="対応する区間ごとにmidside-rmsを比較する"></a>
## 比较对齐窗口的 Mid/Side RMS

从 develop d0c4ad99 起，独立对比 JSON、本地 JSON 和 stdio MCP 提供各窗口处理前后的 Mid/Side RMS 和带符号差值。Windows 的 WAV 与独立 MCP 测试及四语示例验证了声道极性、静音立体声、单声道的 null、单帧尾段和半采样幅值。 [四语指南](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

develop 1d322488 通过了 Ubuntu 独立构建和 stdio MCP 测试。Windows 的既有检查也确认同一组 WAV 的峰值，处理前为 `[(0.25,0),(0.125,0.125),(0,0)]`，处理后为 `[(0,0.25),(0.25,0.25),(1/65536,65535/65536)]`。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418787059/job/145341487639)

<a id="極性補正から区間別の比較とモノラル化をつなぐ"></a>
## 将极性校正接入分窗比较和单声道混音

从 develop d8c72584 起，示例将 MCP 极性反转返回的文件名直接传给分窗比较和单声道混音。Windows 独立 MCP 测试和四语示例验证了前两帧相似度从 −1 变为 1，静音尾段前后均为 null。还验证了校正前后的单声道输出分别为 `[0,0,0]` 和 `[8192,-4096,0]`，两份立体声 WAV 均保留。 [四语指南](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

含极性校正的 develop d0c4ad99 通过 Ubuntu 独立构建和 stdio MCP 测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418100275/job/145339088265)

Mid/Side 测试 WAV 的前两帧静音，后续样本处理前为 `[(8192,8192),(-8192,-8192),(8192,0),(0,8192),(0,0)]`，处理后为 `[(8192,-8192),(-8192,8192),(16384,0),(0,0),(32767,-32768)]`。起始帧为 2、长度为 5、窗宽为 2 时，处理前的 RMS 为 `[(0.25,0),(0.125,0.125),(0,0)]`，处理后为 `[(0,0.25),(0.25/√2,0.25/√2),(1/65536,65535/65536)]`。

<a id="対応する区間ごとに左右チャンネルの類似度を比較する"></a>
## 比较对齐窗口内左右声道的相似度

从 develop 66fec18d 起，独立程序的对比 JSON、本地 JSON 和 stdio MCP 提供处理前后的左右声道相似度及带符号差值。Windows 上的 WAV 测试、独立 MCP 测试和四种语言的示例验证了从 1 到 −1、点积为零、单侧静音、单声道和仅剩一帧的尾段。 [四语指南](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

含对比功能的 develop 647cd368 通过了 Ubuntu 独立构建和 stdio MCP 测试。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47416994981/job/145335243640)

下一步是将分窗对比接入 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 和四语指南中的极性校正与单声道混音流程。Windows 本地 JSON 路径只反转 `opposed-pair.wav` 的右声道后，前两帧的相似度从 −1 变为 1，静音尾帧前后均为 null。PCM 校正前为 `[0,0,0]`，校正后为 `[8192,-4096,0]`。外部 AI 客户端连接尚未验证，正式发布暂缓。

<a id="加工前後のピークを中心に音声を切り出す"></a>
## 分别以处理前后的峰值为中心提取片段

从 `628e22a2` 开始，MCP 比较前后峰值，并分别以左侧峰值为中心提取三帧立体声。Windows MCP 和四语言示例分别从源第 2、3 帧提取，输出第二帧均为峰值。12 个 PCM 样本与参考一致，两输入均保留。 [四语言指南](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

`c99c680b` 的 Ubuntu 独立构建与 MCP stdio 通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47414693134/job/145327171623)

下一步在 `sdk/portable-dsp/examples/standalone/wav_preview.py` 比较各窗前后的立体声相似度。Windows 在两个静音帧后安排处理前 `[(4096,4096),(4096,4096),(4096,0),(0,4096),(4096,0)]`，处理后 `[(4096,-4096),(4096,-4096),(4096,4096),(4096,4096),(4096,4096)]`。从第 2 帧起取 5 帧，以 2 为窗宽，得到 `[1,0,null]` 与 `[-1,1,1]`。外部 AI 未验证，正式发布暂缓。

<a id="対応する区間ごとに加工前後のピーク位置を比較する"></a>
## 比较对齐窗口的前后峰值帧位置

从 `a22d0623` 开始，独立比较 JSON、本地 JSON 与 MCP 返回各通道前后的峰值位置及带符号帧差。位置从文件开头计，静音侧及依赖它的差值为 null。Windows WAV 与 MCP 验证了同值取最早、正负偏移、一帧末窗及保留两文件。四语言示例均运行。 [四语言指南](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

`d2064829` 的 Ubuntu 独立构建与 MCP stdio 通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47413360443/job/145322493499)

下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 验证分别以左侧峰值第 3、4 帧为中心的三帧提取。Windows JSON 返回起点 2、3，PCM 为 `[(0,0),(500,-500),(-500,100)]` 和 `[(0,500),(500,-500),(0,700)]`。外部 AI 未验证，正式发布暂缓。

<a id="ゲイン処理のクリップ数と保存wavの上下限サンプルを照合する"></a>
## 比较实际削波次数和已保存 WAV 的端点计数

从 `43a263d5` 开始，MCP 直接将增益输出文件名传给分窗比较。Windows MCP 和四语言示例验证削波两次、端点三个、各窗新增一个上端点。独立试验匹配 6 个输出 PCM 值，比较前后两文件均保留。 [四语言指南](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

`12e953db` 的 Ubuntu 独立构建与 MCP stdio 通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47412330146/job/145318866480)

下一步在 `sdk/portable-dsp/examples/standalone/wav_preview.py` 比较对齐窗口中各通道的峰值位置。Windows 使用起始帧 3、窗宽 2、长度 5。处理前 `[(500,-500),(-500,100),(0,0),(0,0),(100,100)]`，处理后 `[(0,500),(500,-500),(0,700),(0,0),(100,0)]`，前 3 帧为静音。峰值位置分别匹配 `[[3,3],[null,null],[7,7]]` 和 `[[4,3],[null,5],[7,null]]`。外部 AI 未验证，正式发布暂缓。

<a id="対応する区間ごとにpcm16の上下限の件数を比較する"></a>
## 比较对齐窗口的 PCM16 上下限计数

从 `fb4c97e3` 开始，独立比较 JSON、本地 JSON 与 MCP 返回各窗各通道在 −32768 和 32767 的次数及带符号差。Windows WAV、独立 MCP 与四语言示例核对移位起点、一帧末窗、排除邻近端点数值以及保留两文件。 [四语言指南](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

`5e5455cb` 的 Ubuntu 独立构建与 MCP stdio 通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47410403617/job/145312063096)

为准备增益连续操作，Windows 本地 JSON 处理了 6 帧单声道，实际削波 2 次，输出端点 3 个，两窗各新增一个上端点。6 个 PCM 值匹配且原文件保留。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 扩展 `check_gain_window_limits`。外部 AI 未验证，正式发布暂缓。

<a id="全体のdcを除去した後に残る区間の偏りを確認する"></a>
## 检查移除全文件直流偏移后的局部偏差

从 `390e8896` 开始，MCP 串联全文件直流校正与对齐窗口比较。Windows 中两通道全局均值归零，前两窗仍有相反偏移，末帧两通道均为零。独立 MCP 核对校正 PCM 并保留两文件，四语言示例均已运行。 [四语言指南](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

`c20382e8` 的 Ubuntu 独立构建与 MCP stdio 通过。 [Ubuntu 验证结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408974929/job/145307066251)

下一步在 `sdk/portable-dsp/examples/standalone/wav_preview.py` 按窗按通道比较 PCM16 端点。Windows 对两个 WAV 运行 `--inspect --include-window-pcm16-limits`，核对从 3、5、7 开始的分窗正负计数及手算差值，末窗为一帧。参考位于 `artifacts/wav-gain-1796352668/window-endpoint-compare-reference.json`。外部 AI 未验证，正式发布暂缓。

<a id="対応する区間ごとのdcオフセットを比較する"></a>
## 比较对齐窗口的直流偏移

从 `5ea180ed` 开始，独立比较 JSON、本地 JSON 与 MCP 增加按窗口和通道的直流偏移及带符号差。Windows 的移位起点、短末窗和跨 PCM16 端点差值 `±65535/32768` 与参考一致。两个 CTest、MCP 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

`5c87188b` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 比较全局校正后的局部偏移。Windows 本地 JSON 确认全局均值归零后前两窗仍有相反偏移，输出 PCM 正确且原文件保留。参考位于 `artifacts/wav-gain-1796352668/wav-dc-removal-residual-reference-diudle81/reference.json`。外部 AI 未验证，正式发布暂缓。 [分窗直流偏移比较的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408038223/job/145303735247)

<a id="ゲイン処理後に指定範囲を比較する"></a>
## 比较应用增益后的指定范围

从 `41489e59` 开始，MCP 将增益减半并比较同一源帧范围。Windows MCP 和四语言示例核对从第 5、7、9 帧开始的 2、2、1 帧窗口。末窗左右差均为 −0.015625。独立试验确认无削波、PCM 与参考一致且两文件均保留。 [四语言指南](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

`70de8890` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/wav_preview.py` 返回分窗直流偏移及差值。Windows 的三个移位窗口与 `artifacts/wav-dc-window-comparison-reference-4w226qpi/reference.json` 一致，首窗跨 PCM16 端点的差值为 `65535/32768` 和 `-65535/32768`。外部 AI 未验证，正式发布暂缓。 [连续试验的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47407052827/job/145300306813)

<a id="加工前後のrmsを区間ごとに比較する"></a>
## 比较连续窗口的处理前后 RMS

从 `099c6e24` 开始，独立比较 JSON、本地 JSON 与 MCP 可返回每窗处理前、处理后和带符号的 RMS 差。Windows 两个 CTest、MCP、CLI 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

`d1458f48` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 验证从文件中间开始且末窗较短的增益操作。Windows 本地 JSON 的第 5、7、9 帧起始的 2、2、1 帧窗口与参考一致。参考位于 `artifacts/wav-gain-rms-window-reference-0dp2ub70/reference.json`。外部 AI 未验证，正式发布暂缓。 [分窗 RMS 比较的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47313388140/job/144974168517)

<a id="片チャンネルのピーク前後を書き出す"></a>
## 导出单侧通道峰值前后的音频

从 `65752670` 开始，MCP 获取右侧峰值，先提取周围的立体声片段，再将右侧导出为单声道。Windows 从源第 7 帧前后提取三帧，确认输出 PCM `[0, -16384, 0]`。独立 MCP 保留两个输入文件，四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

下一步确认 Ubuntu 连续试验，并在 `sdk/portable-dsp/examples/standalone/wav_preview.py` 的前后比较中返回分窗 RMS 和差值。正式发布暂缓。

<a id="区間ごとに各チャンネルのピーク位置を調べる"></a>
## 按窗寻找各通道的首次峰值帧

从 `f197724c` 开始，`--include-window-peak-frames` 和 JSON/MCP `includeWindowPeakFrames` 返回各窗口各通道从文件开头计的首次峰值位置，静音通道为 `null`。Windows 参考、两个 CTest、MCP 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

`6fff8d3c` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 提取某侧峰值前后并只导出该侧。Windows 本地 JSON 确认右侧峰值为第 7 帧，输出 `[0, -16384, 0]`。参考：`artifacts/wav-gain-1796352668/wav-right-peak-excerpt-8jbskv8s/reference.json`。外部 AI 未验证，正式发布暂缓。 [峰值位置的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47310971895/job/144965926534)

<a id="ゲイン処理前後のpcm16端点を区間ごとに比較する"></a>
## 比较应用增益前后的分窗 PCM16 端点

从 `bde77908` 开始，MCP 示例按窗检查单声道 WAV、应用增益并复查。Windows 发现输出三个端点、实际削波两次。第一窗有一个样本恰好达到 32767，另两个在下一窗。独立 MCP 核对了 PCM 和原文件字节，也运行了四语言示例。 [四语言指南](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

下一步确认 Ubuntu 并在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 按窗返回各通道从文件开头计的首次峰值位置。参考：`artifacts/wav-channel-window-peak-frames-4gqfjf3i/reference.json`。正式发布暂缓。

<a id="区間ごとのpcm16端点のサンプルを数える"></a>
## 按窗统计 PCM16 端点样本

从 `07740bd8` 开始，`--include-window-pcm16-limits` 和 JSON/MCP `includeWindowPcm16Limits` 按通道返回每窗 −32,768 和 32,767 的次数。Windows 的移位起点、端点邻值、短末窗及空范围与参考一致。两个 CTest、MCP 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

`4d24ec0e` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 比较恒定增益前后的分窗端点数。Windows 本地 JSON 确认输出有三个端点样本，实际削波两次。参考位于 `artifacts/wav-gain-1796352668/wav-gain-window-limits-4vnpu309/reference.json`。外部 AI 未验证，正式发布暂缓。 [分窗端点检查的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47309658765/job/144961446339)

<a id="rmsが最も高い区間を切り出す"></a>
## 提取指定通道 RMS 最高的窗口

从 `63074e0b` 开始，MCP 示例比较通道 RMS 并提取最高的窗口。Windows 独立试验和四语言示例所得左通道峰值最大窗口从第 0 帧开始，RMS 最高窗口从第 3 帧开始。后者的三帧立体声已复制并核对，原文件保持不变。 [四语言指南](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

下一步确认 Ubuntu 并在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 加入分窗 PCM16 端点计数。参考：`artifacts/wav-window-pcm16-limits-reference-egm9l_nr/reference.json`。正式发布暂缓。

<a id="区間ごとのチャンネル別rmsを測る"></a>
## 按窗口测量各通道的 RMS

从 `9842588c` 开始，`--include-window-rms` 与 JSON/MCP `includeWindowRms` 按文件通道顺序返回单声道或立体声窗口的 RMS。Windows 的移位起点、短末窗和空范围均与参考一致。两个 CTest、MCP 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

`5b6f0fdf` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 区分高峰值的短音与高 RMS 的持续音。Windows 本地 JSON 得到峰值最大窗口从第 0 帧开始，RMS 最大窗口从第 3 帧开始，并提取后者。参考位于 `artifacts/wav-gain-1796352668/wav-channel-rms-excerpt-haky86vt/reference.json`。外部 AI 未验证，正式发布暂缓。 [分窗 RMS 的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47308340826/job/144956977599)

<a id="偏りのある区間だけを補正する"></a>
## 仅校正有偏移的窗口

从 `3f130be5` 开始，MCP 在全局直流均值为零时也能定位有偏移的窗口，再提取、校正和复查。Windows 得到两通道直流偏移均为零、PCM `(1024, 1024), (-1024, -1024)`，没有削波。原文件与未校正片段均保留。独立 MCP 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

下一步确认 Ubuntu，并在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 增加单声道和立体声的按窗通道 RMS。参考位于 `artifacts/wav-channel-window-rms-reference-_dwt15zp/reference.json`。正式发布暂缓。

<a id="区間ごとのdcオフセットを測る"></a>
## 按窗口测量直流偏移

从 `84693eba` 开始，`--include-window-dc-offset` 和 JSON/MCP `includeWindowDcOffset` 按通道返回各窗平均线性振幅。短末窗使用实际帧数，空范围没有窗口。Windows 参考核对、两个 CTest、MCP 和四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

`dcaa29cb` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 提取并校正有偏移的窗口。Windows 的本地 JSON 与校正 PCM 参考一致，原文件保留。参考位于 `artifacts/wav-window-dc-correction-reference-6d3lxtya/reference.json`。外部 AI 未验证，正式发布暂缓。 [分窗直流偏移的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47305753749/job/144948192374)

<a id="逆極性の区間をモノラル試聴用に切り出す"></a>
## 提取反极性窗口供单声道试听

从 `428738cd` 开始，MCP 查找相似度为负的窗口，提取后转为单声道。参考的全局相似度为零，窗口依次为 `1, -1, null`。Windows MCP 试验得到两个零值单声道帧，两个输入文件字节未变。四语言指南示例也已运行。 [四语言指南](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

下一步确认 Ubuntu CI，并在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 增加分窗直流偏移检查。参考位于 `artifacts/wav-window-dc-reference-h49va1zr/reference.json`。外部 AI 未验证，正式发布暂缓。

<a id="区間ごとにステレオの相似度を調べる"></a>
## 比较连续窗口的立体声相似度

从 `1d787c8e` 开始，`--include-stereo-window-similarity` 和 JSON/MCP `includeStereoWindowSimilarity` 返回各窗口的归一化内积，单侧静音或单声道为 `null`。 [四语言指南](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

Windows 核对同相、反相、内积零、单侧静音与空范围。两个 CTest、MCP 和四语言示例通过，`18e0951f` 的 Ubuntu CI 也通过。 [分窗相似度的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47304441094/job/144943759919)

Windows 本地 JSON 从全区间相似度为零的 WAV 提取 2 帧反极性样本，转为单声道后两帧均为零。参考位于 `artifacts/wav-gain-1796352668/wav-negative-window-preview-euhg935t/reference.json`。下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 增加同一试验。外部 AI 未验证，正式发布暂缓。

<a id="区間ごとのmidside-rmsを測る"></a>
## 按窗测量 Mid/Side RMS

从 `6d00c7d7` 开始，`--include-mid-side-window-rms` 和 JSON/MCP `includeMidSideWindowRms` 返回舍入前的 RMS。短末窗按实际帧数计算，单声道窗为 `null`，空范围没有窗口。 [四语言指南](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

Windows 用独立 WAV 核对移位起点、短末窗和空范围。两个 CTest 与 MCP 通过。四语言示例的两个窗口具有相同 Side 峰值，但 RMS 分别为 `0.25` 和 `0.25 / sqrt(2)`。`cd249aba` 的 Ubuntu CI 通过。 [分窗 RMS 的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47303538033/job/144940743851)

下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 返回分窗立体声相似度。`artifacts/wav-window-similarity-reference-b1hyj7lj/reference.json` 记录同相、反相、内积为零和单侧静音。Windows 逐窗调用与参考一致。外部 AI 未验证，正式发布暂缓。

<a id="sideピークが最も強い区間を切り出す"></a>
## 提取 Side 峰值最强的窗口

从 `f582b613` 开始，MCP 比较各窗口 Side 峰值，并提取最强窗口的准确峰值位置与周围 PCM。Windows 选中短末窗，提取第 9 帧及前一帧。独立 MCP 与四语言示例通过。 [四语言指南](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

`22f9dd62` 的 Ubuntu CI 通过。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 增加按窗 Mid/Side RMS。移位起点及短末窗的参考在 `artifacts/wav-gain-1796352668/mid-side-window-rms-reference.json`。Windows 逐窗调用与参考一致。外部 AI 未验证，正式发布暂缓。 [连续试验的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47301951533/job/144935412460)

<a id="区間ごとのmidsideピークを測る"></a>
## 测量连续窗口的 Mid/Side 峰值

从 `0e85cb1d` 开始，`--include-mid-side-window-peaks` 和 JSON/MCP `includeMidSideWindowPeaks` 按正宽度窗口返回舍入前的峰值。单声道窗口为 `null`，空范围没有窗口。 [四语言指南](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

Windows 的非零起点、短末窗及空范围与独立参考一致。两个 CTest、MCP 和四语言指南通过。下一步验证 Ubuntu，并用 MCP 查找和提取 Side 峰值最强的窗口。正式发布暂缓。

<a id="ピーク位置の前後を切り出す"></a>
## 提取峰值前后的帧

从 `5b7c688e` 开始，MCP 示例获取 Mid/Side 峰值位置并请求其前后各一帧。6 帧样例中，首帧 Mid 与末帧 Side 的区间限制为 `[0, 2)` 和 `[4, 6)`。Windows MCP 和四语言示例核对输出 PCM，且保留源文件。 [四语言指南](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

`3dd5f321` 的 Ubuntu CI 通过连续试验。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 一次返回多个窗口的 Mid/Side 峰值。独立参考 `artifacts/wav-mid-side-windows-reference-_qs0vnax/reference.json` 包含非零起点、短末窗及空区间。Windows 逐窗调用得到相同峰值。外部 AI 未验证，正式发布暂缓。 [连续试验的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47300753147/job/144931388228)

<a id="midとsideのピーク位置を調べる"></a>
## 找出 Mid 和 Side 峰值的首次帧位置

从 `85343676` 开始，`--include-mid-side-peak-frames` 和 JSON/MCP `includeMidSidePeakFrames` 返回从文件开头计的 Mid 与 Side 最大绝对振幅的首次位置。零分量的位置是 `null`，单声道的整个结果是 `null`。 [四语言指南](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

Windows 两个 CTest、MCP、指南示例和生成检查通过。范围起点从 480 移到 481 时，同值 Mid 峰值位置从 480 移到 481，Side 仍为 482。`8d39a3f7` 的 Ubuntu CI 也通过。 [峰值位置的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47299902537/job/144928548549)

下一步在 `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` 增加限制在文件范围内的提取例。Windows 本地 JSON 提取了首尾峰值周围的 PCM，与 `artifacts/wav-peak-excerpt-reference-b59y0xfd/reference.json` 一致。外部 AI 未验证，正式发布暂缓。

<a id="wavのmidsideピークを測る"></a>
## 测量 WAV 的 Mid/Side 峰值

从 `92d522fb` 开始，`--include-mid-side-peak` 和 JSON/MCP `includeMidSidePeak` 返回选区内 PCM16 舍入前的 Mid、Side 最大绝对振幅。立体声静音或空范围均为零，单声道返回 `null`。 [四语言指南](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

Windows 六个独立参考案例一致，包括孤立峰值、半步长及 PCM16 端点。两个 CTest、MCP 和四语言示例通过。下一步验证 Ubuntu，并在 `wav_gain.cpp` 返回各峰值从文件开头计的首次帧位置。正式发布暂缓。

<a id="丸め前のmidと書き出したモノラルwavを比較する"></a>
## 比较未舍入的 Mid 和导出的单声道 WAV

从 `82bf154f` 开始，MCP 对左右平均值落在相邻 PCM16 数值之间的 3 帧执行分析、转单声道和复查。Windows 得到舍入前 Mid RMS `1/65536`、导出 PCM `[1, -1, -1]`、单声道 RMS `1/32768`。独立 MCP 与四语言示例通过。 [比较处理前后](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

`99c97b87` 的 Ubuntu CI 通过半步长连续试验。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 获取选区 Mid/Side 峰值。块边界附近的峰值、PCM 端点、半步长、静音和空范围参考位于 `artifacts/wav-mid-side-peak-reference-3z06wpqy/reference.json`。外部 AI 未验证，正式发布暂缓。 [连续试验的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47296539291/job/144917372220)

<a id="wavのmidside-rmsを測る"></a>
## 测量 WAV 的 Mid/Side RMS

从 `ee2eecc3` 开始，`--include-mid-side-rms` 和 JSON/MCP `includeMidSideRms` 返回左右半和及半差在 PCM16 舍入前的线性 RMS。立体声静音或空范围两者为零，单声道返回 `null`。 [四语言指南](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

Windows 的 6 个独立案例一致，包括半步长及 4,103 帧接近满幅的反极性样本，Mid 仍为 `1/65536`。两个 CTest、MCP 和四语言生成通过。下一步确认 Ubuntu，并在 `test_wav_gain_mcp.py` 比较转单声道前后的 RMS。外部 AI 未验证，正式发布暂缓。

<a id="極性を補正してモノラル化の結果を比較する"></a>
## 校正极性并比较单声道结果

从 `f74d509e` 开始，MCP 示例先比较左右，显式反转右侧，再重新分析并转单声道。Windows 的相似度从 −1 变为 1，单声道 PCM 从 `[0, 0, 0]` 变为 `[8192, -4096, 0]`。四语言示例也得到相同结果。 [极性校正示例](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

`d845b78a` 的 Ubuntu CI 通过连续试验。下一步在 `sdk/portable-dsp/examples/standalone/wav_gain.cpp` 求左右和的一半与差的一半的 RMS。未舍入的参考覆盖低于一个样本量化步长、4,103 帧满幅反极性、静音及空范围，位于 `artifacts/wav-mid-side-rms-reference-tcfqiyg5/reference.json`。外部 AI 未验证，正式发布暂缓。 [极性校正的 Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47295196022/job/144912913192)

<a id="wavの左右チャンネルを比較する"></a>
## 比较 WAV 左右通道

从 `6803721b` 开始，`--include-stereo-similarity` 及 JSON/MCP 的 `includeStereoSimilarity` 对选区返回一个 `stereoSimilarity`。它计算同一帧左右样本的归一化内积，包含直流偏移。单声道、单侧静音或空区间返回 `null`。 [四语言指南](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

Windows 得到与独立参考相同的 `1, -1, 0, null, null` 并保留原文件。两个 CTest、MCP 与四语言示例通过。下一步确认 Ubuntu，并在 `test_wav_gain_mcp.py` 串联比较、显式反转极性、复查和转单声道。外部 AI 未验证，正式发布暂缓。
