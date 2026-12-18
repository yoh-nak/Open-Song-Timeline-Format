<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-006.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-006.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-006.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-006.md)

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

[全部记录](PROGRESS.md) · 501–600

<a id="2026-11-28--候補renderの履歴検証cli"></a>
## 2026-11-28 — 候选人Render的历史验证CLI

兩個轉換器 `verify-candidate-render` 添加了。保留Render和两个证据的输入从CLI重新发行到候选版本,并确认两CLI的候选ZIP和历史的重复结果相匹配。编辑Manifest 被 CLI 拒绝在 STALE_ARTIFACT 中。这次是CLI考试。接下来的工作将与保存Render的候选人转换和历史验证分发CLI也进行。

<a id="2026-11-28--候補ostfpへの変換を両配布cliに追加"></a>
## 2026-11-28 — 加入候选人OSTFP转换为两分配CLI

`ostf-convert migrate-candidate` 添加了。隔离安装的npm和wheel固定案例04由来的草案转换,报告,输出工作,现有输出的非上文。保存Render 选项已向 CLI 发布,但此分配测试不包含保存Render 输入。當地記錄 `artifacts/sdk-distribution-Oj3eSi/verification.json`是的。接下来的项目将使候选人Render的历史验证能够通过CLI进行操作。

<a id="2026-11-28--隔離配布版の候補validatorを検証"></a>
## 2026-11-28 — 隔离分配版的候选人Validator 检查

在安装的npm从固定案例04产生候选OSTFP,并确认从分布的npm和轮子的CLI的版本、长度、SHA-256与相同的报告返回。已确认,如果将固定 5.4 交付给候选模式的拒绝,并在正常模式接受。當地記錄 `artifacts/sdk-distribution-W5jJ4K/verification.json`是的。这次,我们进行了CLI和OSTF Tools的分布测试,并且没有重新执行计划测试。接下来的项目将使候选人包的转换能够从分布CLI操作。

<a id="2026-11-28--両validator-cliから候補ostfpを検査"></a>
## 2026-11-28 — 兩個 Validator CLI 的候選人OSTFP 檢查

`--candidate` 添加,并从候选人Reader的结果返回版本和档案评分的共享 JSON 格式识别器。接入案例04的候选人,两CLI的报告一致。固定 5.4 案例在候选路线上被拒绝,并确认通过现有 CLI 路线接受。接下来的项目将安装候选人的测试,并添加到CLI的分配考试。

<a id="2026-11-28--studio受入用の候補ostfpを生成"></a>
## 2026-11-28 — 创建工作室接收的候选人OSTFP

隔离安装的npm从Portable DSP例04的候选人写出并产生 `expected.json` 确认其长度 SHA-256 与实际文件相匹配。工作室 `7e1dbd8` 预览的接收差距为 1.0.0 至 1.2.0。2.0.0 候选人的产品接收未进行。接下来的项目是处理候选形式的产品路径的实施和接收。

<a id="2026-11-28--配布検証に候補スキーマの識別情報を固定"></a>
## 2026-11-28 — 将分配验证的候选人斯基马的识别信息固定

隔离分配测试重新进行,并在考试前后确认候选带16文件的长度与SHA-256相匹配。當地的 `artifacts/sdk-distribution-4tQCc9/verification.json` 从npm,wheel,草案19文件,候选16文件重新审查。考验副本的候选人Core相同长度的案例被拒绝,SHA-256不一致。接下来的项目将符合官方版本的分发结构和产品接收的证据。

<a id="2026-11-28--配布版sdkで候補ostfpの適合試験"></a>
## 2026-11-28 — 在 SDK 中分布式OSTFP 候选人合格考试

`check_sdk_distribution.mjs` 加入了候选人考试,在隔离环境中安装了新的npm和wheel。候选人执行了15个计划,固定案例03至05的转移,候选人资产绑定,嵌入证据,准备会议,草案合适性和现有CLI和OSTF工具考试也通过。當地記錄 `artifacts/sdk-distribution-Lw4uSX/verification.json`是的。接下来的项目将候选人计划的身份信息也固定在分配验证记录中。

<a id="2026-11-28--埋込証拠の改変拒否と保存renderとの併用"></a>
## 2026-11-28 — 嵌入证据的修改拒绝和保存与Render的结合

兩個SDK都拒絕改變了世代證據的對象,並更新了描述的SHA-256的候選人ZIP。在两种证据和保存Render结合的转型草案中,一个历史记录保持了原始ZIP,并在两个SDK中与候选ZIP的SHA-256一致。历史上的重新发行文件也通过了。接下来的项目将适用于候选人的合适考试分发SDK。

<a id="2026-11-28--generationreproducibilityの埋込証拠を候補へ再発行"></a>
## 2026-11-28 — Generation・Reproducibility的入门证件重新发送给候选人

候选人系列OSTF-Package-Evidence 0.1.0 添加到图书馆、候选人计划和SDK。在两项有证据的草案中,确认了前ZIP的完整工作保持,两项证据都指向同一候选人Manifest的射影,Reproducibility是未知的,两SDK的候选人ZIP的SHA-256一致。考验了15个候选人。接下来的项目是修改的候选人证据和保存Render相结合的案例验证。

<a id="2026-11-28--準備済みdistributed-sessionを候補ostfpへ移行"></a>
## 2026-11-28 — 准备好将分布式会议转移到候选人OSTFP

候选人系列是OSTF-Prepared-Distributed-Session 0.1.0,并在两SDK中实施了准备的Snapshot的转换和重新录制。JSON 数字托克的重新排序中产生的语言差异被转换为版本托克的范围编辑,并解决了。候选人14计划,参见候选人Score,确认了相同的候选人ZIP的SHA-256。接下来的项目是对Generation和Reproducibility的嵌入证据的回应。

<a id="2026-11-28--保存renderの候補zipを草案履歴から検証"></a>
## 2026-11-28 — 保存Render的候选人ZIP从草案历史验证

兩個SDK選擇的草案歷史在獨立的ZIP上限開放,重新發行並添加了一個API,將候選人的整個ZIP識別符合成。确认了两SDK的重复一致,在TypeScript中超越历史上最高限度和拒绝修改Manifest。接下来的项目将符合未确定的候选版的活跃文件合同。

<a id="2026-11-28--保存renderを候補ostfpへ明示的に再発行"></a>
## 2026-11-28 — 保存 Render 向候选人 OSTFP 明确重新发布

兩個 SDK 加入保存 Render 的重新發行。保持原始的ZIP,音频工作,现有历史,并将新的Render与候选人分数连接起来。在同一草案输入中,两SDK的候选人ZIP的SHA-256一致,并在TypeScript考试中结合了历史和声音的完整比特。接下来的项目是从候选人Reader的历史中重新发布的路径。

<a id="2026-11-28--候補ostfpの移行対象と拒否ケースを検証"></a>
## 2026-11-28 — 候选人OSTFP的转会对象和拒绝案例检查

通过草案将固定案例03、04、05从两SDK转换为候选版,并确认候选ZIP的SHA-256一致和资产史的完整工作保持。具有活跃的Generation证据的ZIP草案在两SDK中都被拒绝。包含保存Render的输入拒绝已在TypeScript的现有Audio Model测试中确认。接下来的项目将创建保存Render的候选转会规则和验证。

<a id="2026-11-28--両sdkで草案ostfpを候補版に変換"></a>
## 2026-11-28 — 在SDK中将OSTFP草案转换为候选版

固定案例04转移到草案,确认两SDK的候选转换将返回相同的ZIP标识符。候选人重新阅读ZIP,保持原始、资产、现有历史的完整比特,并与更新Manifest和Score结构相结合。接下来的项目将延伸未回应的角色、保存Render的拒绝和候选转变的验证对象。

<a id="2026-11-28--両sdkで候補ostfpの読み込み"></a>
## 2026-11-28 — 在 SDK 中,您可以使用OSTFP 提名。

候选人Manifest 2.0.0 和 Core 6.0.0 的公开阅读器都加入了 SDK。重新利用现有ZIP、资源束缚和历史检查,拒绝在候选人中未确定招聘范围的活跃角色。重新构建 TypeScript 并在 SDK 中阅读相同资产的候选人 ZIP,并确认资产和原件保持。候选人编辑是下一个项目。

<a id="2026-11-28--両sdkの単体core候補変換"></a>
## 2026-11-28 — 兩個SDK的單一核心候選人轉換

添加了公开API将Core的草案版本转换为候选人6.0.0和候选人Core的测试API。使用现有 5.4 投影和重新转换的完整字符串,保持输入版本的代币之外。TypeScript 构建和候选人方案合适的例子,Python 的公开 API 保留原始,输出字符和候选人的重新加载。接下来的项目是OSTFP的合作伙伴,资产和历史保持的候选人转换。

<a id="2026-11-28--候補ostfpのexpression素材束縛を検査"></a>
## 2026-11-28 — 候选人OSTFP的Expression Asset 绑定测试

候选人加入了ZIP的Expression资产,跟随了文件通道、资源ID、资产ID,并将实际工作长度与SHA-256相匹配。同一长度的资产修改,不存在的资源ID,拒绝对其他文件的约束。13名候选人计划的生成和测试进行了重新执行。这是测试工具中的一个例子,两SDK的候选版本转换尚未实施。接下来的项目将在SDK方面实施通用转移程序,将输入重新绑定。

<a id="2026-11-28--候補ostfpのzip実バイトと参照を照合"></a>
## 2026-11-28 — 候选人OSTFP的ZIP实际工作和参考

重新生成候选人13个图表,并添加了通过TypeScript的ZIP组件的适应性测试。Score 和 3 文档的 SHA-256 是真实的,正确的 ZIP 也记录了旧例子和文件记录更新,而 Score Production 参考却拒绝了旧例子。候选人版的公开SDK和资产转换未被验证。接下来的项目将与资产包的束缚和转移路径相结合。

<a id="2026-11-28--候補コンパニオンの文書本体を検査"></a>
## 2026-11-28 — 查看候选人公司的文件本体

加入了 Production、Expression、DSP 的候选文件。从候选人Score和Production的JSON比特计算SHA-256并接受文件和Manifest设置的例子,并确认3文件分别拒绝固定版和草案版本的Payload和草案的Score指定。ZIP 中的黑客和 SDK 的候选版本的阅读和写作未被验证。接下来的项目将这些例子存储在实际OSTFP中,并添加了修改时的测试。

<a id="2026-11-28--候補coreとmanifestの受理拒否例"></a>
## 2026-11-28 — 候选人Core和Manifest的接受或拒绝案例

候选人创建了13个新方案,并用可重复的测试工具编译。候选人Core和Manifest的接受,旧版和草案的版本指定,角色重复,候选人未定的角色拒绝确认。这次在斯基马的结构测试中,SDK和ZIP的意义验证没有进行。接下来的项目将测试与资产合作伙伴ZIP的变更后的Score和文档哈什的相匹配。

<a id="2026-11-28--m5再束縛対象の候補スキーマを生成"></a>
## 2026-11-28 — M5 重新绑定对象的候选人计划

生成工具 `--candidate-rebind` 添加了。候选人在Ajv上编写了13个图表,并确认了Manifest的Core指定3个角色和随机补充版本。常规草案18计划也重新生成,通过了记录审查。此时,SDK的操作还没有重新运行。接下来的项目将测试候选人包的积极合适例子,并在转移时进行Pin更新。

<a id="2026-11-28--再束縛するコンパニオンの版候補"></a>
## 2026-11-28 — 重新连接的公司版候选人

生产 0.8.0、Expression 1.1.0 和 DSP 1.1.0 被列为 M5 的候选人,并符合 5.4 版本、草案系列和更新的束缚顺序。18个计划重新创建,包括6个角色在内的记录审查通过。这一次,SDK没有重新启动。接下来的项目反映了确定的结构差异在候选方案的产生。

<a id="2026-11-28--coreとmanifestの正式版候補の版結合"></a>
## 2026-11-28 — Core和Manifest的正式版候选人版本合并

D6-101 和转移记录中注册了 Core 6.0.0,OSTFP Manifest 2.0.0,Manifest 的Score指定为 6.0.0。在台帳監査中,檢查了標準目標、草案系列和Manifest的Score指定的一致性。SDK 的 I/O 更改或重新运行将远离此范围。接下来的项目将与每个合作伙伴的版候选人和兼容差异相匹配,反映在候选转变的实施中。

<a id="2026-11-28--m5で正式版候補に引き継ぐ移行試験"></a>
## 2026-11-28 — M5 正式提交候选人转会考试

在开发计划中,从固定 5.4 的过渡、编辑后原始恢复和现状投影、版与角色不一致、草案的过渡到正式版候选人。确认了现有分布SDK考试的相关案例。这一次,标准文件的更新和差异检查进行了,SDK没有重新执行。接下来的项目将采用的变更集和每个写入版本的回应。

<a id="2026-11-28--配布sdkの適合試験を草案ワイヤ版と照合"></a>
## 2026-11-28 — 配布SDK的合适性考试与草案线版相匹配

在离线重建和安装npm和wheel,并进行了两分布的CLI,编辑和草案兼容性测试。验证报告 `testedDraftWireVersions` 与草案列表相匹配。试用副本拒绝将Manifest的Score版本更改为5.4.0,旧格式的报告也继续可验证。接下来的项目是M5的招聘情况和正式版候选人所需的转会案例。实际产品接收验证是单独的。

<a id="2026-11-28--配布目録にワイヤ版の組み合わせを記録"></a>
## 2026-11-28 — 在分发目录中记录了线路版本的组合

草案目录中提交了Core、OSTFP、Manifest的 Score 版本和随机补充的组合。正式版候选人符合的方案和两SDK的条件在分发文件中列出。在新的临时目录中,我们创建了18个图表,并确认了6个角色、19个文件、65个参考的审查和目录输出。SDK的重新执行不包括在此验证中。接下来的项目将连接到分布SDK的合适测试结果标签的线路版本。

<a id="2026-11-28--公式リポジトリ名に対応する公開スキーマid候補"></a>
## 2026-11-28 — 符合官方存储名称的公开计划ID候选人

公开计划版的名称空间候选人被记录在转移登记簿。草案目录将输出候选人ID,并检查与继承的固定5.4 ID的冲突。在 Ajv 中,他没有网络连接的候选人登记,并编制了18个方案,以便与传统的正例和不例例的判断相匹配。

台帳監査和Ajv和SDK兩項草案的合適性檢查進行。URL 的配置未被验证。接下来的项目将符合招聘候选人的电缆版本的组合,以及正式分配带的兼容条件。

<a id="2026-11-28--正式リリース条件を成果物ごとに照合"></a>
## 2026-11-28 — 正式释放条件,以满足每个成果。

公开政策的现状表从初步开始更新。固定 5.4 資料、6.0 草案、兩個 SDK、兼容轉移、工作室、第三方主機、分配的各項目,列出已確認範圍及正式版留下的條件。保存的npm、wheel、目录和Skema19文件通过识别子检查重新验证。这一次,SDK没有重新启动。

接下来的项目将具体化公共身份证和M5招聘条款所需的条件。由产品构建的接收将独立跟踪。

<a id="2026-11-28--保存済み配布検査の成果物を再照合"></a>
## 2026-11-28 — 保存已分配的测试结果重新查看

`tools/verify_sdk_distribution_artifacts.mjs` 添加了。隔离分布目录的npm、wheel、草案图表和所有记录在目录中的文件都以SHA-256的长度相匹配。以前的项目 `sdk-distribution-DrIJIV` 在19文件中确认,并以另一个试用副本将Core 图像变更为相同长度时,哈希不一致拒绝。

这一次,我们检查了结果的相同性。接下来的项目将验证的分配物和规格草案的版本列入正式版所需条件列表。

<a id="2026-11-28--配布検査で同じスキーマの目録を保存"></a>
## 2026-11-28 — 在分布测试中保存相同的图表目录

`check_sdk_distribution.mjs` 将图表复制到测试目录,并将其副本的目录生成和分发进行SDK测试。生成的目录的SHA-256和长度与npm和轮子识别器相同 `verification.json` 要记录。记录在旧目录复制目录中的 19 个文件的识别符一致,解决了 65 个文件间参考。

分布式CLI、OSTF Tools、AJV和SDK的兼容性测试成功。目录的识别和验证JSON也确认了一致性。行程在Git管理之外 `artifacts/sdk-distribution-DrIJIV/`是的。接下来的项目将使用此验证记录,以满足每件发行所需的结果的验证范围和剩余条件。

<a id="2026-11-28--配布版converterで移行操作を検証"></a>
## 2026-11-28 — 分布版Converter 检查转换操作

npm 和 wheel 在离线重建并安装在隔离点,转移评论文档的提取和Generation 历史转移在分布SDK进行。确认了原文的完整一致性,现有输出的非上写,固定例12的原 ZIP 恢复。现有分配CLI、OSTF Tools 测试和 AJV 和 SDK 的草案兼容性测试也经过。

`artifacts/sdk-distribution-6qxHAS/` 在分配物品的识别和测试结果 `verification.json`同样的检查系统的独立审查 `schema-audit.json` 保存了它。接下来的项目将配布测试中包含斯基马目录的同时输出,并将正式版本的残留条件应对各成果。

<a id="2026-11-28--generation履歴移行を両converter-cliへ接続"></a>
## 2026-11-28 — 将 Generation 历史转换连接到 Converter CLI

`plan-migration` 和 `migrate-draft` 為 `--archive-generation PATH` 添加了。在固定例12中,确认了没有明确指定的保留、指定时的计划和转移、同一指定的重复拒绝。移行后活跃的Generation文件除外,CLI `restore-source` 以前的ZIP完全一致。

Ajv 和 SDK 的草案兼容性测试和 CLI 测试进行了。接下来的任务是重建本地分布,并从分布中重新执行附加的CLI操作。

<a id="2026-11-28--converter-cliから移行レビュー文書を抽出"></a>
## 2026-11-28 — 从 Converter CLI 提取转换评论文档

TypeScript 和 Python 转换器 `extract-migration-review` 添加了。只在新文件中写出明确的会员护照的旧文件,并将诊断和旧 ZIP 文件的识别标记返回 JSON。在共同测试中,确认了两者CLI的报告、出力班、对外通道的拒绝、现有出力的非上写。

Ajv 和 SDK 的草案合适性和 CLI 测试进行了。接下来的项目是重新执行包括新的提取物的本地分布测试,并连接CLI的Generation历史转换选项。

<a id="2026-11-28--移行前の確認対象を元バイトのまま抽出"></a>
## 2026-11-28 — 转移前的确认对象将被提取到旧工作中

添加了前合作伙伴的提取API,这两个SDK都需要有限重新绑定评论。除了原始ZIP的完整字符和标识符,还返回对象通道、诊断、文件的完整字符和标识符。在 Production、Expression 和 DSP 的未知扩展操作中,检查了与相关文件完全相匹配,并通过指定低于 1 比特的提取上限拒绝。

TypeScript Building、Ajv 和 SDK 的设计兼容性测试。接下来的项目将使评论材料的提取物从开发CLI中获取。

<a id="2026-11-28--空の拡張欄を含むexpressiondspの往復移行"></a>
## 2026-11-28 — 包含空白扩展栏的Expression 和 DSP 的转移

Expression 和 Portable DSP 文档路径,DSP 图 `extensions` 如果是空的对象,就让SDK和草案计划都接受了。固定案例03和05的衍生案例转移到草案,返回5.4并合并了相关文件的工作。未空的未知扩展将继续在事先检查中保留。

TypeScript 构建和 AJV 和 SDK 的设计兼容性检查。接下来,如果存在未知的扩展,将与重束无伴存储、提取的路径的应对范围相匹配。

<a id="2026-11-28--固定版コンパニオンの未知拡張と移行診断を検証"></a>
## 2026-11-28 — 固定版本的合作伙伴未知扩张和过渡诊断验证

从固定例子03、05 创建了产品 0.7.0、Expression 1.0.0、Portable DSP 1.0.0 各个未知扩展的包。固定版本的计划和Reader接受了文件,该草案的过渡预检查显示了目标通道。两SDK保持了包括原始ZIP和扩展的文件的完整字符,并确认拒绝了实际转移。

Ajv 和 SDK 的草案符合性检查。接下来的项目将考虑,如果可以解决明确的扩张依赖的情况下,可以允许保持或重新绑定的条件。

<a id="2026-11-28--草案コンパニオンの継承元と移行方式を版台帳へ記録"></a>
## 2026-11-28 — 草案公司的继承和转移方式记录到版簿

所有6个活跃角色都应对固定 5.4 系列、版和计划,并将项目的转型方式列出标志。生产,表达,DSP是有限的重新绑定,分布为准备的新创作的SnapShots,Generation和Reproducibility记录为历史保存和新证据创作。官方版号的字段尚未确定。

创建了草案带,并审查了固定版本系列和图表,6个角色,19个文件和65个文件之间的参考。此更改适用于笔记本和验证工具,SDK操作没有重新运行。下篇文章将对被限制重封拒绝的有效 5.4 文件保持和新版本的阅读方式相匹配。

<a id="2026-11-28--全6役割でコンパニオン本体の版を検証"></a>
## 2026-11-28 — 查看所有 6 個角色的公司本體版本

从每个角色的有效作例中,只改变了文档本体的版本,并保持了Manifest的版本,更新了文档黑客。考验了Ajv和SDK两者都拒绝。生成和重演性嵌入证据的读者将本体系列和版本的差异视为结构诊断,并将相应证据的对象与旧案例的诊断区分。

TypeScript 构建、Ajv 和 SDK 的设计兼容性测试、TypeScript 的所有 58 件和 Python 的所有 47 件都进行了。接下来的项目将符合与正式版合并相应的文件和SDK范围。

<a id="2026-11-28--固定版草案未発行版の版結合を検証"></a>
## 2026-11-28 — 固定版、草案、未出版版的版本连接验证

從同一最小的Score,使用固定版本和草案的正確組合,Manifest和Score描述器的混合,描述器和成員實體的混合,未發行版本的7個ZIP。SDK 的固定版Reader 和草案Reader 只接受了相应的正例,保留了原始 ZIP 并拒绝了其余版本不一致。

Ajv 和 SDK 的草案合适性检查进行了。此测试旨在区分版本,官方版本的兼容性和公开识别不确定。接下来,正式候选人将分别安排每个合作伙伴继承固定版本的意义的条件。

<a id="2026-11-28--スキーマ識別子の切替をオフラインで検証"></a>
## 2026-11-28 — 查看滑板识别器的替换离线

6.0 草案的图表复制,分配了确认的绝对ID。从草案到另一个文件的参考,以验证的ID或固定5.4的现有ID解决,继承方案没有改变注册。通过 Ajv 编译了 18 个文件,并确保现有正例和不例例的结构测试与原始带相匹配。

由 Ajv 和 SDK 两项草案的合适性检查进行。ID 交换的附件是由 AJV 的结构检查,无线版本的变更未被验证。接下来,将发布的每个系列版本连接和名称空间与固定 5.4 的兼容条件相匹配。

<a id="2026-11-28--草案スキーマの参照先を配布目録で検査"></a>
## 2026-11-28 — 提交的目录 提交的目录 提交的目录

生成器和目录审查使用相同的参考解决方案。从创建的带输入参考元、参考字符串、参考先文件标签,并将相同文件和不同文件的JSON Pointer合并。其他文件有65个参照,Manifest的历史参照不存在的显示器的副本在审查中被拒绝。

班德制作和记录审查成功。该项目没有添加SDK的执行验证。接下来将转移到公开识别人时的参考先候选人,使用此目录进行审查。

<a id="2026-11-28--草案の役割とスキーマファイル名を台帳で照合"></a>
## 2026-11-28 — 草案的角色和斯基马文件名在图书中列出

所有6个角色的文件名都被记录在转移记录中,并从构建审查和兼容性检查中获取参考。在草案目录中输出角色、系列、版本和文件名。分布式会议的幻灯片和事件是不同的文件,Generation 和 Reproducibility 参见共同的证据图。

创建的 18 个图表和许可证 19 个文件与以前的带完全相匹配,图书检查和 AJV 和 SDK 的设计兼容性检查成功。公开的SkymaID尚未确定。接下来的项目将从草案目录中确认,在正式提名时应更新的身份证和参考。

<a id="2026-11-28--草案manifestの重複役割を読込時に診断"></a>
## 2026-11-28 — 草案Manifest的重复作用在阅读时诊断

TypeScript 和 Python 的 OSTFP Reader 在解释伴侣内容之前,检查了 Manifest 的活跃角色重复。宣布所有6个角色有不同的ID和通道的2名成员,并确认两SDK将返回相同的诊断,包括角色名称。固定 5.4 阅读规则如往常一样。

TypeScript 构建和 AJV 和 SDK 的设计兼容性测试成功。接下来的项目将考虑到将其留在公开版招聘候选人中,合作伙伴版名和文件名的完整性。

<a id="2026-11-28--草案manifestの全6役割を版系列件数で照合"></a>
## 2026-11-28 — 草案Manifest的所有6个角色都以版、系列、件数照

从试用记录中组成了所有六个角色的描述子,在Ajv中接受了正确的组合结构,并确认拒绝了不同的版本、系列和重复角色。我在SDK中阅读了完整的ZIP,包括不同的版本,并确认了Manifest诊断的全部角色。

草案计划和SDK的合适性检查。此测试是对描述和版本的组合进行的,试验版识别器将继续使用。接下来的项目将检查与实体相同的角色重复,并在两个SDK进行验证。

<a id="2026-11-28--配布sdkでostf-tools編集試験を実行"></a>
## 2026-11-28 — 使用 OSTF Tools 编辑测试

在本地分布测试中,我们添加了在隔离前安装的npm和wheel上进行共同的OSTF Tools测试的项目。后续的Clip依赖冲突导致单曲编辑拒绝,Core扩展保持,Production重新绑定分发SDK检查。13 個 TypeScript 和 11 個 Python 成功。将分配程序添加到SDK指南中。

接下来的项目是OSTF Tools的产品主持人接收和对草案计划正式化的未确定的项目进行调整。

<a id="2026-11-28--一括ベロシティ編集の拡張依存衝突を検証"></a>
## 2026-11-28 — 查找一带 velocity 编辑的扩展依赖冲突

在 2 个剪辑中,我添加了 5.4 个例子,仅依赖于有效的扩展编辑后续剪辑的笔记。首页单曲编辑成功,单曲处理拒绝返回与SDK的Core和OSTFP API的扩展指标。OSTFP 重新加载输入字符,并确保Score 和本地资产完全相匹配。

13个TypeScript工具测试,11个Python工具测试成功。对象是SDK的候选人创建,产品主机的文件更换未被验证。接下来,分布SDK也将同样的编辑诊断结合起来,反映在发布审查中。

<a id="2026-11-28--comp出力の編集でcore拡張の依存を検証"></a>
## 2026-11-28 — 通过编辑 Comp 输出来验证 Core 扩展的依赖性

Core 5.4 明确选择的 Comp 输出速度 更改路径,输出笔记依赖的扩展需要评论,并确认在两个 SDK 中,仅依赖于元Take 的笔记依赖的扩展将保持在比特单位。更新了标准草案和SDK应对范围。

TypeScript 的 13 個工具測試,Python 的 11 個工具測試成功。这次扩展的Comp考试将针对单一Core。接下来,输出转换为多个Clip的编辑,确保部分依赖冲突时不会回来结果。

<a id="2026-11-28--拡張保持とproduction再束縛を同時に検証"></a>
## 2026-11-28 — 延伸保持和生产重新连接同时验证

包括 Core 5.4.0 的扩展,Manifest 1.4.0 的OSTFP 结合了 Production Session 0.7.0 的路由、混合器自动化和资产连接。笔记分割后重新阅读,测试了Score和Production的黑客、单编辑与相同的Score、Score黑客以外的Production字符、连接前资产的完整一致性。

TypeScript 的 13 个工具测试和 Python 的 11 个工具测试成功。考试是限量分配和保存的,再生未进行。接下来,比较对采用的Comp的编辑和其他ID变更操作的依赖确认。

<a id="2026-11-28--拡張付きostfpのnote分割と再読込を検証"></a>
## 2026-11-28 — 通过扩展OSTFP的笔记分割和重新阅读验证

在固定Core 5.4.0 和 Manifest 1.4.0 的例子中,依赖于分配的笔记的扩展OSTFP 被拒绝与目标指标。依赖于独立笔记的扩展,OSTFP在保存后重新阅读,单个编辑和Score字符一致,同包资产也完全一致。更新了标准草案和验证范围。

TypeScript 的 13 個工具測試,Python 的 11 個工具測試成功。测试包不包含生产文件。接下来的项目是扩展与同时重新连接生产的组合,以及其他ID变更路径的结合。

<a id="2026-11-28--core拡張の依存確認をnote分割へ適用"></a>
## 2026-11-28 — 将核心扩展依赖验证应用到笔记分割

兩個 SDK 直接使用相同的依賴確認來改變和分割 Notes 的速度。即使在固定 5.4 分割中将旧笔记 ID 留在第一片中,依赖于旧笔记的有效扩展也需要审查。依赖于其他Note的扩展保留了包含空白和数字标记的原比特。更新了标准草案和API参考。

13个TypeScript构建和工具测试,11个Python工具测试成功。将继续直接验证扩展OSTFP的分配的情况,并适用于分配以外的ID变更。

<a id="2026-11-28--局所参照を持つcore拡張とベロシティ編集を照合"></a>
## 2026-11-28 — 与本地参考的Core扩展和Vesity编辑相结合

兩個SDK的直接Clip編輯,現在有效的擴展的本地引用以型和ID解決。更改的笔记和附属的Clip Track参考需要评论,并且可以随意解决的无关的笔记扩展保持了原始工作。还确认了未解决的参考拒绝。未能确定影响范围的其他参考类型被审查。

TypeScript 的 1 个目的是构建,Python 的 11 个工具测试成功。更新了标准草案和API参考。接下来,请确保编辑 ID 或属性变更,如 Notes 分割等,可以应用相同的参考保护。

<a id="2026-11-28--文書全体に依存するcore拡張の編集前確認"></a>
## 2026-11-28 — 依赖于整个文档的Core扩展编辑前确认

兩個SDK的直接Clip velocity Writer,現在有效的文書依賴的整體擴展拒絕評分的價值變化,並返回對象的JSON Pointer。固定 5.4 和 6.0 草案的输入检查了拒绝,并确认了保持不依赖的未验证扩展的现有案例。更新了标准草案和SDK参考。

TypeScript 构建和所有 58 个,Python 运行了 47 个。接下来的 `scope: objects` 使用本地参考,区分影响的编辑和独立编辑。

<a id="2026-11-28--限定編集を挟んだ未知core拡張の保持を検証"></a>
## 2026-11-28 — 限制编辑中未知的Core扩展保持检查

状态 `unverified`依赖范围 `none` 在一个常见的例子,包括未知的扩展,从 5.4 Core 转移到试用核心,然后编辑选项笔记的速度,然后返回 5.4。完全符合预期的分数,并保持了扩展中的滑板、指数标记和空白。该标准草案中列出了此验证范围。

TypeScript 的 1 个对象和 Python 的 11 个工具测试成功。对于宣布目前依赖的未知扩展,在编辑前后可以保持状态的条件将单独检查。

<a id="2026-11-28--固定54からの継承と60草案の境界を照合"></a>
## 2026-11-28 — 固定 5.4 的继承与 6.0 草案的边界相匹配

在合适性书簿的19系列中,记录了继承方案、试验差异、历史和证据试验、固定版本参考的系列差异。在审查中检查系列的过缺和参考草案本文。斯基马班德尔文件中描述了区别的意义。

`check_conformance_inventory.mjs` 19系列,89标准成员,草案带19文件被验证。在此项目中没有添加SDK操作考试。接下来,通过个别采购判断,可以保持现有扩展和成果的读者和编辑时条件相匹配。

<a id="2026-11-28--草案スキーマ配布物の版とバイト識別を監査"></a>
## 2026-11-28 — 草案计划分配物的版本和工作识别审查

审计工具允许输出创建目录的文件识别器。将复制的固定程序和许可证与原始工作相匹配,并检查草案没有公开声明的ID。18个计划和许可证成功,改变许可证的考试输入被拒绝。用法草案的使用方式。下一篇 工作将明确继承的章节与替换的章节的边界,在决定正式识别人之前。

<a id="2026-11-28--ローカル配布npmでgeneration履歴サンプルを検証"></a>
## 2026-11-28 — 在本地分布npm验证Generation历史样本

`check_sdk_distribution.mjs` 从新包装和安装的npm输入运行现有样本,并检查一个变更和Expression报告路径。将输出存储在分配测试的JSON中。与开发树的执行结果进行比较,包括要求和候选人的标识符一致。

建造了本地npm和Python轮子离线,安装的CLI和草案方案符合性测试成功。在正常运行中无法访问现有 Python 环境中的setuptools 数据,因此在允许的运行中重新测试包装测试。接下来的项目是正式的计划的残留条件和Studio实际产品的接收范围。

<a id="2026-11-28--generation履歴から候補を作る実行例を追加"></a>
## 2026-11-28 — 從 Generation 歷史中創建候選人 添加執行例子

`examples/sdk/generation_from_history.mjs` 在固定 5.4 案例 12 从历史中完全恢复,创建新的背景和要求,并将手写的 1 笔记变更作为候选人验证。预先确认的对象、识别符的合并以及旧Expression报告的明确历史记录可以从API参考中查看。

在 Node 中运行并确认输出 1 个更改笔记、存储历史的Expression 文档通道、要求和候选人的身份证。例如,提交候选人的编制和验证。接下来的工作是确认可以从分布SDK执行相同的例子,并符合6.0的剩余合适条件。

<a id="2026-11-28--generation履歴から新しい要求を発行する経路を検証"></a>
## 2026-11-28 — 從 Generation 歷史發行新要求的路徑檢查

固定例12存储历史后恢复,并为已有候选人输出能力转移的成果创造了新的要求。在两SDK中,检查了旧ZIP的完整一致性、候选人的到来历史和新要求的对象标识符。制定了标准草案和API参考程序。

所有 58 個 TypeScript 和 47 個 Python 都成功了。新生成处理和结果的重新发布没有进行。现有考试手稿候选人的认可和招聘也成功了。接下来,让这次旅行作为独立使用SDK的例子进行。

<a id="2026-11-28--固定54のgenerationを保持して草案へ移行"></a>
## 2026-11-28 — 保持固定 5.4 世代,转向草案

TypeScript 和 Python 的转换 API 已添加了显示 Manifest 的 Generation 文档路径并将其存储在历史上的选项。共享现有可再生性存储路径,并与活跃文件共享资产。在标准草案和API参考中提到固定例子。

TypeScript 构建和 Ajv 和 SDK 的设计兼容性检查,转移固定例 10、12 以完全恢复原始 ZIP 并确认现有路径的例09。活跃证据的重新发行和Studio产品的接收未被验证。接下来,我们将重新发布和检查对历史保留包的Generation要求的对象合并。

<a id="2026-11-28--固定54の再現性生成例で移行境界を検証"></a>
## 2026-11-28 — 固定 5.4 的重复性和生成例验证过渡界限

固定案例09、10、12被添加到两SDK的过渡前检查中。在正常的转移中,报告了对文件的通道,并确认保留了原来的ZIP。例09 以清晰的历史保存转移,并确保活跃文件中没有旧 Reproducibility 留下,并且可以完全恢复原来的 ZIP。標準草案和SDK應用表中列出使用例子。

`tools/check_native_draft_schemas.mjs` 兩個 SDK 進行了 AJV 和 SDK。Generation 证据的活跃重新发行和 Studio 产品的接收未被验证。接下来,将转型条件与草案的证据格式和现有Generation候选API相匹配。

<a id="2026-11-28--studio向けostfp受入用データを生成"></a>
## 2026-11-28 — 为工作室提供OSTFP接收数据

与 SDK 相结合, Studio 加载功能的保存版本、外部资产条件和尺寸上限在协作指南中列出。从固定例05添加了原创、6.0草案、5.4投影的3个文件和预期值的例子。使用 Production 的资源 ID 将替代资产绑定,并与 ZIP 内资产的 SHA-256 相匹配。

运行生成例子,从Python重新下载3个文件,以确保TypeScript列表与保存的替代区域相匹配。工作室的接收和重建未进行。接下来,在Studio的目标建筑中记录产品下载结果,并在标准方面添加未验证的兼容性和转换项目的合适数据。

<a id="2026-11-28--ホスト向け一覧に外部素材の宣言を追加"></a>
## 2026-11-28 — 添加外部资产声明到主机列表

固定Manifest 1.4.0 的外部资产声明可通过 TypeScript 和 Python SDK 列表 API 获取。保存URI将被视为阅读和专用信息。未解决的外部 ID 和文档中的无限制资源将单独返回。更新了草案的阅读界限和工作室的程序。

TypeScript 构建和所有 58 件,Python 所有 47 件都成功了。固定 5.4 由来的测试确认了外部警告声明和无限 DSP 资源的列表。Studio 真实产品上的下载和播放未被验证。接下来的项目是创建Studio侧的下载上限和SDK可接受的存储版本的响应表,并将其与使用固定例子的产品侧的接收测试相关联。

<a id="2026-11-28--studio向けのostfp版素材束縛一覧"></a>
## 2026-11-28 — STUDIO 的OSTFP 版本、资产链接列表

TypeScript 和 Python 添加了从已测试的 OSTFP 获得原始 ZIP 识别器、Manifest Score 附件文件的保存版本和资产绑定的 API。连接的密钥是文档通道、资源类型、资源ID组,可以确认无连接、外部未解决、必然不透明的各个项目。使用现有宣言的表达式。在工作室的协作文件中提到使用例子。

与 TypeScript 构建 `check_native_draft_schemas.mjs` 它成功了。Manifest 1.4.0 的投影 ZIP 被测试为 SDK,结果列表相匹配,并确保Production 的新声音和 DSP 的旧声音分别以正确的资产解决。接下来的项目是包含无束缚、外部参考的列表示例,以及Studio 侧的 Manifest 1.4.0 接受条件的验证。Studio 真实产品上的下载和播放未被验证。

<a id="2026-11-28--フォールバック置換の54投影とstudio読込条件を照合"></a>
## 2026-11-28 — 5.4 跟踪替换的投影和Studio下载条件相匹配

兩個 SDK 都將其替代的試用OSTFP 投影為 5.4 ,並確認了 Manifest 1.4.0、Production 0.7.0、Portable DSP 1.0.0。重新阅读后,原源也被转换,新保持音响负责目标区域,旧音响作为证据获得了相同的字符。Python 也重新加载了 TypeScript 投影的 ZIP。

check_native_draft_schemas.mjs 在 AJV 和 SDK 上取得了成功,并在兼容性记录中取得了成功。引用的Studiosrc/ui/OstfpPreview.cpp接受到Manifest 1.2.0。此时的 1.4.0 的真实产品下载未经验证,需要 Studio 接收路径的处理。接下来的项目将安排Studio兼容性版本和参考条件,并将SDK方面未经验证的兼容范围平行解除。


<a id="2026-11-28--インストール済み配布sdkでフォールバック確定を検証"></a>
## 2026-11-28 — 安装的分布式SDK验证后退确认

在分布测试中,可以指定已产生的试用方案和AJV。将 npm 轮子安装到隔离点,从 npm 上加载 TypeScript 集体和 SQLite 适配器,而 Python 则在隔离模式下说明了安装点。跟踪确认的平行重新发送,不同ID的竞争,同一ID的不同候选人的拒绝,保存的ZIP的完全一致性确认了两分配SDK。

在Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3中,本地分布和CLI、Windows的测试VST3和试用程序测试成功。该分配物的识别和测试结果记录在Git管理之外的Artifacts/sdk-distribution-2lQONY/verification.json上。接下来的项目将与Studio 的现有文件下载路径 5.4 兼容投影和播放选项相结合。工作室的重建尚未进行。


<a id="2026-11-28--portable-dspフォールバック置換を原子的に確定"></a>
## 2026-11-28 — Portable DSP 原子定位后尾替换

连接到两个SDK的现有Draft Adoption存储的后置替换。固定可携带 DSP §13 的衍生候选人进行检查,并在原始识别符和保存前修订相匹配后将候选人的 ZIP 和确认记录同时保存。同一 ID 和候选人的平行要求只保存一个,另一方将返回相同的记录。如果不同候选人使用相同的ID,拒绝,如果发送旧原件与不同的ID,则将返回竞争。

TypeScript 构建和所有 58 个, Python 47 个,以及 SDK 的check_native_draft_schemas.mjs 都成功了。在 SQLite 中,确认了候选人的 ZIP 和 1 个接收记录的完整一致性。接下来的任务是重新构建Fallback替换的分配物,以及在Studio中重新阅读主持人保存的播放选项的路径。机的音效尚未验证。


<a id="2026-11-28--portable-dspフォールバック置換の差分検証api"></a>
## 2026-11-28 — Portable DSP 跟踪替换的差异验证 API

兩個SDK,實施了原始識別子和創建的候選人相匹配API。单个替代ID 符合的生产区域,与相同音频形状的新本地资产,并接收的候选人,只取代相关的黑客。Score 和其他会员将保持在字符单位,拒绝对现有资产或文档进行参考更改。API 返回已验证的候选人,持久性由呼叫方负责。

TypeScript 构建、check_native_draft_schemas.mjs 的 SDK 测试和兼容性图表合并都成功了。基准例05的候选人,区分了正确的替代,旧的原始和无关的生产笔记的变化。接下来的项目是保存存储侧重新调整的确认和重送考试。机上的音频动作未被验证。


<a id="2026-11-28--portable-dspフォールバックの素材差し替えを検証"></a>
## 2026-11-28 — Portable DSP 跟踪器的资产交换验证

基于固定可携带 DSP §13 和例05 新保持音频被绑定到生产区和DSP替代声明。在试用版的两张SDK中,确认了原源的穆特、新资产选择的重复计划、旧资产的证据绑架和转变元ZIP的完整恢复。旧的生产黑客和区域资产不一致被拒绝。新音频为测试的字节变更,音频雷达没有进行。

check_native_draft_schemas.mjs 在 AJV 和 TypeScript 和 Python 中取得了成功,并在兼容性图书馆中获得了成功。斯基玛没有变化。接下来的项目是明确的追踪替代交易,旧原件或无关的变更拒绝条件的安排。这一次范围是候选包的重新阅读,专用确认API尚未实施。


<a id="2026-11-28--レンダー置換でexpressionとdspの共有証拠を保持"></a>
## 2026-11-28 — 将Expression 和 DSP 的共享证据保留在 Render 交换中

draft-interop-cases.json 的音频模型 delta 列车替换,添加了共享旧输出的Expression 和 Portable DSP 的证据资产。在 TypeScript 和 Python 採用路徑中,播放計劃引用了原入和新出力,並確認了兩者Companion 繼續引用旧出力原入。被迫将证据的束缚转换为新的输出,两SDK都拒绝,并保持了保存的项目。没有音频雷达。

check_native_draft_schemas.mjs 在 AJV 和 SDK 上取得了成功,并在 19 个家庭中获取了一份名单。斯基玛没有变化。接下来的任务是除了取代Audio Model之外,Portable DSP选择的跟踪列表本身的取代和参考保持。


<a id="2026-11-28--候補採用と旧expression報告の履歴化で共有素材を保持"></a>
## 2026-11-28 — 在招聘候选人和旧Expression报告的历史化中保持共享资产

对于固定例03的共享资产衍生案例,创建了一个生成候选人,在试验转移后改变了第一个笔记点。作者创建的旧Expression报告的历史化,并从两个SDK的SQLite采购路径重新阅读保存的项目。目前的Expression 已采用 SHA-256 的评分,并从 Core 和 Expression 获得共享资产的预算。包括旧报告的转型ZIP从历史上完全恢复。

check_native_draft_schemas.mjs 在 AJV 和 SDK 上取得了成功,并在 19 家属的兼容性记录中获得了成功。斯基玛没有变化。下一个任务是在更换DSPレンダー时保持共享资产和选择。分配物重建和Studio的实际产品转移未进行。


<a id="2026-11-28--expression参照更新時の共有素材を検証"></a>
## 2026-11-28 — Expression 参考更新时查看共享资产

基于固定 5.4.0 案例03 ,Core 和有效的Expression 添加了相同的Manifest 资产相互连接的案例。在 6.0 试用转移和 5.4 的投影中,Expression 表示现行Score 的 SHA-256 并确保共享资产的比特和两份文件都保持着联系。从历史上,整个转移的OSTFP完全恢复了。没有改变图表或存储格式。

check_native_draft_schemas.mjs 在 AJV、TypeScript 和 Python 的 SDK 上取得了成功,并通过了兼容性图书馆。接下来的项目将确认在候选人招聘中记录旧Expression报告的路径,或者替换有效的DSPレンダー的路径的共享资产。分配物重建和Studio的实际产品转移未进行。


<a id="2026-11-28--共有素材を保持したscore編集移行復元"></a>
## 2026-11-28 — 共享资产保存的Score编辑、转移、恢复

Fixed Package and Migration §3 的共享资产规则是由Core 和 Production 从文件中的不同 memo 声明中引用相同的本地资产的例子。加 Scale 更新了 Score 和 Production 的黑客链,并保留了所有比特,除了资产、双束和 Production 的黑客参考。使用其他资源的投票被拒绝。通过转移到试用版和投影到5.4的两条束缚解决了,历史恢复与编辑转换元ZIP和比特单位一致。

共有 13 个 TypeScript 相关测试和 47 个 Python 相关测试成功。在合适性记录中记录了对象和考试文件。接下来的操作是检查是否能够保持资产的所有范围,即使是活跃的Expression或重新发行DSP操作。分布物重建和Studio Scale Editor的实机转换尚未进行。


<a id="2026-11-28--固定基準資料と60試作の版結合を照合"></a>
## 2026-11-28 — 符合固定标准文件和6.0试用版的结合

合适性记录的确认,添加了 5.4.0 部署原件 89 件长度和 SHA-256 件和 19 件家庭所列的标准条例提款的相匹配。指定生成方案时,转会合同簿将确认Core版本、OSTFP的Score版本固定、6种活跃Companion和随机补充文件的版本连接。官方身份证没有改变。

创建了 18 个图表,并在 TypeScript 和 Python 中成功测试了版本连接和现有check_native_draft_schemas.mjs。除DraftSafix外,从所产生的Expression计划中取代的例子被拒绝。下一步是编辑固定Manifest的共享资产从多个文档中进行参考的兼容性测试。正式版的合适性声明和Studio制作的Scale Editor的公开适配器仍然工作。


<a id="2026-11-28--配布sdk再構築とstudio-scale-editor製品受け入れ検査"></a>
## 2026-11-28 — 分布式SDK重建和Studio Scale Editor产品接受测试

包括 Scale 要求编码器的 npm 轮子固定依赖于离线构建,独立的 Windows 测试 VST3 的 Scale 行程,Studio 制作的 Velocity Shaper 的提议确认,以及 SDK 相互加载和分配的 CLI 重新验证。

在 tools/check_installed_sdk_clis.mjs 中添加了OSTF_STUDIO_SCALE_MODULE。从指定VST3获得公开IID的提议,并将相同的提议应用的单一核心和OSTFP的分数,以及Undo之后的ZIP。考试VST3进来,就完成了。工作室的piano-dynamics-windows同包Scale Editor(SHA-256 7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6)在测试中在公开IID审查时返回kResultFalse,因此产品兼容性未确认。接下来的项目是产品建筑中重新验证,包括公共适配器,并在Studio本库中重新阅读。


<a id="2026-11-28--公開scale要求のsdkエンコードとstudio接続箇所"></a>
## 2026-11-28 — 公开Scale要求的SDK编码和Studio连接点

TypeScript 添加了公开Scale 要求的编码器到 Python。只发送 PPQ、半开放间隔、代码和尺寸,原件或修正将保留给主机。UTF-8 拒绝超过 65,536 位元的要求。研究室的ScaleEditor.cpp的VST3图点和现有ProjectWriter路径,并在官方记录中记录了公共适配器的连接和接受条件。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。SDK 所产生的要求将其转移到 Windows 测试 VST 3 ,并实际上获得了 Scale 提议。分布测试更新,呼吁新的API,但在这种变更中,分布物重建尚未进行。接下来的项目是Studio侧的公开适配器和实际的二进制旅行。


<a id="2026-11-28--pythonのscale参照ホストと配布sdk間の照合"></a>
## 2026-11-28 — Python Scale 参考主机与分发 SDK 之间的联系

将 DraftOstfpScaleHost 添加到 Python SDK。根据原件和修改,创建OSTFP的保存候选人,并通过锁保护状态转移。拒绝与其他主机的选择和竞争的确认,并应对候选人的破坏和原来的档案的Undo。Core / OSTFP 的图表没有更改。

Python 的 47 个工具和 Tools/check_sdk_distribution.mjs 成功了。与独立的Windows主持人相同的VST3建议,分布版Python和TypeScript确认后Score字段一致,并确认在Undo恢复原始ZIP。在 Studio 的 ScaleEditor.cpp 中,已经实施了 Studio 专用 IID,并且无法确认公开的 IScaleProposal 连接。接下来的项目是工作室制作的适配器和实际产品的旅行验证。


<a id="2026-11-28--vst3-scale提案のostfp確定とundo"></a>
## 2026-11-28 — VST3 Scale 提议的OSTFP 确认和Undo

添加了 TypeScript 的 DraftOstfpScaleHost。从 OSTFP 1.4 阅读选项背景,并在现有 Score 存储器中创建候选档案。根据修正,确认并在Undo恢复原来的整个档案。不同主机的选择,确保竞争,消耗交易,拒绝Undo之后的旧选择。文件格式没有更改。

tools/check_sdk_distribution.mjs 已成功。独立的Windows主机将VST3答案转移到分布式版本TypeScript SDK,并确认单核心和重新加载的OSTFP的Score字符相匹配,Undo之后的ZIP原件完全相匹配。添加 Python 参考主机,工作室制作的 Scale Editor 适配器和实际产品的旅行是剩余的工作。


<a id="2026-11-28--scale-editor用vst3提案iidの草案と実バイナリ試験"></a>
## 2026-11-28 — Scale Editor 的 VST3 提案 IID 草案和实用二进制考试

共识的edit-scale 添加了试用IScaleProposal 和 C++ 的readScaleProposal。主持人的PPQ、半开放间隔、Chord和Scale交付的两阶段巴法合同以及处理额外提案的定义在草案中。现有Velocity ABI和Core架构没有任何变化。SDK API 参考和实施程序更新。

重新构建了Windows试用二进制。主持人将包含 G 代码的请求转移到 VST3 ,并将收到的提议存储在分布式 TypeScript SDK 中,并从 Core 5.4.0 重新阅读代码和新 Scale。tools/check_sdk_distribution.mjs 的离线构建和双分布的 CLI 测试成功。接下来的任务是Studio Scale Editor的适配器和原生Scale建议的OSTFP保存·Undo验证。


<a id="2026-11-28--studio製velocity-shaperの非ゼロ編集をostfpで検証"></a>
## 2026-11-28 — 通过OSTFP验证Velocity Shaper的非零编辑

相同的以前工作室制作的Windows VST3(SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73)使用。产品独特的 JUCE 状态,指定 Selection offset +10 用于测试,从OSTFP 1.4 的明确束缚中获取并在独立主机上应用。由公开IID返回的60→70的提议存储在分布版TypeScript SDK中,并将其重新阅读并保持非对象笔记和原值未指定笔记和状态资产。

tools/check_sdk_distribution.mjs 的非线npm 轮子建设,产品二进制的额外测试,现有匿名VST3的SDK旅行和分发CLI测试都成功了。产品编辑确认通过TypeScript路径进行验证。在 Studio 集群中重新下载和 Undo 和 Scale Editor 的公开 IID 兼容是下一个项目。


<a id="2026-11-28--studio製velocity-shaperの公開iidと変更なし提案を検証"></a>
## 2026-11-28 — 由 Studio 制作的 Velocity Shaper 公开 IID 和 未修改的提议 验证

工作室的piano-dynamics-windows分配的Velocity Shaper(SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73)在独立的Windows主机中发现。公开提议的IID以默认值返回空序列,传统的两SDK都拒绝了。使空序列可以无变阅读,并添加了《不发放Undo和保存的合同》草案。

重建了 C++ 考试主机,并将 VST3 的真实答案转交给两SDK。与 TypeScript 构建相关的 13 个测试,Python 的 47 个测试成功。已确认的 Scale 编辑器在 IID 图中返回 kResultFalse。在非零设置中,Velocity 编辑确认、Scale Editor 发现、Studio 旅行未验证。接下来的项目是实行Velocity设置的应用和确认。


<a id="2026-11-28--ostfpから試験vst3のコンポーネント状態を復元"></a>
## 2026-11-28 — 从 OSTFP 恢复 VST3 测试的组件状态

Windows 测试主机从重新打开的 OSTFP 1.4 的 Production Session 0.7.0 获得保存的类 ID 和明确的状态资产。同一班的初步化,并通过专门阅读的IBStream将其转移到IComponent::setState。在试用工具中,同一选择的建议从70到66被改变,不合适的状态被拒绝。更新了标准草案和C++程序,包装格式没有改变。

在 C++17 中重建了测试模块和主机,并通过tools/check_sdk_distribution.mjs 进行了非线npm 轮子建设、相互重新阅读和分发的 CLI 测试。接下来的项目是Studio制作的适配器和官方版本的残留条件。控制器状态、实际产品状态恢复和重建未经验证。


<a id="2026-11-28--保存済みvst3クラスidで試験ホストを再接続"></a>
## 2026-11-28 — 保存 VST3 类 ID 重新连接考试主机

Windows 测试主机将从 VST3 工厂获得的类 ID 以 GUID 字段顺序输出。在Core 5.4.0/OSTFP 1.4分布测试中,我们将获得的值存储在Production Session 0.7.0的pluginId中,并在重新打开后只产生相应的类。重新获得了测试工具的能力和建议,并确认与普通班级的区别,未知ID的拒绝,16字符的大字母小字母。现有随机插件ID 标签和标准格式保持。

通过固定编辑器重建了Windows测试模块和主机,并在tools/check_sdk_distribution.mjs的离线npm轮子建设,相互重新阅读和分发CLI测试成功。由于从正常环境中无法运行编辑器,经过批准的运行重新尝试。接下来的项目是对实际组件的状态应用的测试。Studio 实际产品未被验证。


<a id="2026-11-28--windows-vst3の提案を配布sdkで保存相互再読込"></a>
## 2026-11-28 — Windows VST3 提议在 SDK 中存储和相互重新阅读

Windows的独立主机发现了VST3试验二进制的IID,并在安装的npm轮子上检查了返回的Velocity建议。Core 5.4.0 / OSTFP 1.4 保存后,我们确认对手SDK 可以阅读相同的Score。OSTFP 配备了 Production Session 0.7.0 的 utility 和 instrument 和 Local Status 资产,并将序列、政策和原始字段重新阅读。

tools/check_sdk_distribution.mjs 的离线构建、安装和分发CLI测试成功。由于旧充电器没有接受测试论点,所以使用现有试验,实施了建议。固定 Python 依赖通常无法在 Sandbox 中阅读,因此在允许的运行中被验证。存储状态和插槽识别器是测试数据。接下来的项目将检查存储的插件ID和实类的响应和状态应用。Studio 实际产品未被验证。


<a id="2026-11-28--同一trackのvst3音源とツールをscore編集後も保持"></a>
## 2026-11-28 — 保持相同跟踪的 VST3 音源和工具在编辑结果后

Production Session 0.7.0 使用现有的device.role 和channel.deviceIds,并添加了原始的 VST3 工具到有限的分数保存。重新加载的 API 也返回onUnavailable,未指定则为 null/None。更新了标准草案、API、响应表和使用例。斯基玛没有变化。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。為 Scale 和 Velocity 的工具,後段的音源放在一個Track 上,在 Scale 確定後重新閱讀順序、當地狀態的 Asset 跟隨指示。接下来的项目是主持人执行时的恢复和额外依赖。实际产品的恢复和状态未被验证。


<a id="2026-11-28--有効なネイティブvst3-utilityを含むscore保存"></a>
## 2026-11-28 — 有效的原始VST3实用性含有Score保存

根据 Production Session 0.7.0 的 Device 定义,保存的 VST3 utility 已有效且非バイ帕斯,允许路径单意连接并仅依赖于本地资产的有限Score 编辑。onUnavailable 的现有 3 值和保存的旗帜、顺序和状态资产。Portable DSP、设备自动化和未经验证的列纳依赖将留在现有验证对象中。斯基玛没有改变。

TypeScript 构建和所有 58 件,Python 的 47 件都成功了。非Bipass Scale 插槽和Bipassed Velocity 插槽的混合物,本地状态字符串,确认后保存了指定的跟踪政策。接下来的项目是由同一Track上包含原始音源的组成组合。实际的插件操作未被验证。


<a id="2026-11-28--ホスト向けに保存済みデバイス列の読取apiを追加"></a>
## 2026-11-28 — 为主机添加保存的设备列阅读API

使用 Production Session 0.7.0 的channel.deviceIds,并在 SDK 中返回频道中的设备列和存储的旗帜、字符串和本地状态解决方案的结果。顺序不取决于设备声明的顺序。更新了标准草案、API、响应表和使用例。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。宣言顺序和逆转的插槽顺序、束缚状态工作、不束缚诊断重新阅读确认。与实体主机状态应用和有效设备列相关的Score存储未验证。接下来的项目将确认有效工具列的依赖关系。


<a id="2026-11-28--バイパス済みvst3ツールの状態素材を保持"></a>
## 2026-11-28 — 保留VST3工具的状态资产

使用 Production Session 0.7.0 的stateAssetId 和 OSTFP 1.4 的productionAsset 连接。如果现有测试可以解决PluginState的本地连接,那么在Score编辑后,在SDK中保持状态字符。如果未解决,则报告 production-plugin-state-unresolved 并拒绝保存。標準草案和SDK資料更新,標準計劃保持。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。在编辑Scale之后,未经文本状态的字符被重新阅读与同一束缚,并确认是否删除束缚的诊断。接下来的工作是确认有效工具列的依赖关系和实际主机的恢复条件。对插件的应用状态未被验证。


<a id="2026-11-28--score編集後にバイパス済みvst3ツール構成を保持"></a>
## 2026-11-28 — Score 编辑后,维持 VST3 工具配置

使用 Production Session 0.7.0 的 Device、Plugin 和 Channel.deviceIds 保持 VST3 实用性,没有被转移到有限的Score 编辑状态资产。TypeScript 测试主机将 IID 的能力连接到相同的行程。在两SDK中,我确认了2个插槽的顺序和设置,更新后的Score。斯基玛没有改变。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。接下来的项目是状态资产的保留条件和实际产品的旅行验证。实际插件的运行和存储与状态资产的组成未被验证。


<a id="2026-11-28--scale-editorのostfp往復試験"></a>
## 2026-11-28 — Scale 编辑器的OSTFP 旅行测试

在不依赖于Studio的SDK测试中,主持人从OSTFP 1.4中阅读了创建的Core 5.4.0代码,并使用路径提出了Scale。修正与附带的步骤,保存后重新阅读代码和新的Scale,资产的原始。还确认将旧档案识别器重新保存,也被拒绝。OSTF Tools 草案中记录了考试范围。

TypeScript 的 13 次相关测试,Python 的 47 次成功。接下来的项目将发现和工具组成的保存连接到这次旅行。Studio 产品的相互操作未被验证。


<a id="2026-11-28--scale-editorの和声文脈を読むapi"></a>
## 2026-11-28 — 阅读 Scale Editor 的 Harmony 背景 API

基于核心 5.4.0 的 harmony.chords 和 harmony.scales 和 OSTF Tools 草案,在两个 SDK 中编辑的半开放间隔和交叉的 Harmony 提取。保持原创歌曲的时间和顺序、和谐元素、PPQ、原创。OSTFP 可以从现有Score 阅读结果中获取。标准草案、应对表、API参考更新。

与 TypeScript 构建相关的 13 个测试,Python 47 个成功。排除与边界相匹配的代码,从范围开始之前获得的代码,保留原始,重复ID拒绝,单一Core写下新Scale后重新加载。接下来的项目将从阅读到编辑确认和重读连接为独立主机。Studio 实际产品未被验证。


<a id="2026-11-28--scale-editorの確定候補で既存scale-idを検査"></a>
## 2026-11-28 — 在 Scale Editor 的确认候选人中检查现有 Scale ID

与 Studio 的单一 Core 和 OSTFP 的额外存储路径以及主机使用的确认候选 API 相结合。否认现有Scale ID 的缺点、空值和重复,作为两个SDK的结构错误。在Python中,现有区域之间的项目缺陷也被统一到SDK诊断。Core 5.4.0 的 harmony.scales 图表没有改变。

与 TypeScript 构建相关的 13 个测试和 Python 的 47 个测试成功。接下来的项目将与现有阅读API相匹配,并将其传递给Scale Editor的 harmony 背景。目前,在 Studio 产品上没有进行返回验证。


<a id="2026-11-28--note-splitterで拡張directionを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持扩展Direction

Core 5.4.0 的固定方案是 vendorPointDirection、vendorRangeDirection、vendorDirectionParameters 和 COMPLETE_MANUAL.md 的第 98 条、第 110 条至 111 条。在SDK中,检查时间和名称空间的参数,并在分配后保持单独的数据。Score 中的独特参考的含义和播放时的动作是未经验证的。

13 个 TypeScript 构建和 Tool-negotiation 和 47 个 Python 成功。OSTFP旅行中确认了点和区间方向的内容。Studio 实际产品验证和分配物重建未进行。就释放条件开始了。STATUS.json 未确定原始格式和正式格式,并且未确认 SDK 的正式兼容性。接下来的项目将符合 Studio 的存储API 和实际产品旅行所需的验证范围。


<a id="2026-11-28--note-splitterでchordを指すharmony-scaleを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持 Harmony Scale 指示Chord。

Core 5.4.0 的harmony.chords 可单独查询,以解决 Scale 的 Chord 对象。将 Chord 和 Scale ID 预订为新 Notes 零件 ID 的接收号。通过 OSTFP 编辑和重新加载,保留了无代码基础、扩展字符串、重复音响和未指定速度。指的是不存在的Chord,Scale拒绝。更新了标准草案、API参考、SDK兼容表和使用例。

TypeScript 的 npm run build 和 npm test (58 件),Python 的 -m unittest discover -s sdk/python/tests (47 件) 成功。配件重建和Studio实品的转移未进行。接下来的项目是扩展Direction的合同和保存条款的遵守。


<a id="2026-11-28--分割したnoteにharmony-scale対象を引き継ぐ"></a>
## 2026-11-28 — 将 Harmony Scale 转移到分割的 Notes

如果 Core 5.4.0 中的 Scale 直接指向分割的 Notes,则保持旧 ID 的主题 字符串,然后立即将新片 ID 添加到发音顺序中。Scale 区域和其他对象保持。目标添加在工作限内进行,途中候选人不会向外公开。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。在 n2 指向的 Scale 中添加了 n2.split,如果没有分割,则将保留前Score 的所有字符。配件重建和Studio实品的转移未进行。

作为下一个项目,我们确认Chord会随时在Harmony和Scale对象中出现。通过包括Chord在内的Score,可以使用稳定的Chord ID来验证条件。延伸指南的处理仍在继续。

<a id="2026-11-28--note-splitterで時刻付きharmony-scale参照を保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持Harmony Scale 与时钟的参考

Core 5.4.0 的 improvisation 处理 HarmonyScales。两SDK 都检查了 Scale 的音层、区域、ID,并解决了对 Section、Track、Clip 和 Note 的现有联系。在方向和每个Scale的交叉区之间,如果参考先相互重复,则拒绝。直接连接到分割的笔记被拒绝保持未解决的编辑意义,而其他Scale声明和参考不会改变。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP的Score分割和重新阅读保持时间与Scale和Clip的束缚,并确认拒绝对1Tick的重复和直接连接到分割对象的Note。分配物重建和Studio实际产品转移未进行。

作为下一个项目,我确认可以指定Note对Scale的对象。分割后将对Note ID的对象束缚的规则与旧ID和新ID的处理相匹配。包括Chord在内的Harmony和扩展Direction这一次不适用。

<a id="2026-11-28--note-splitterでsong音階と有効なkey参照を保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持音层和有效的关键参考

Core 5.4.0 的 improvisation 保持 SongScale 和 Effective KeyScale。第一個會檢查明示的歌曲層,後一個會在開始時與有效的Key和半開間隔內的Key變化相匹配。兩個SDK都沒有改變現有的Note、Key、音階宣言的意義,也沒有推測未知的調節。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP的分割和重新录制中,使用Song音层和区域内关键更改的Direction保持。明确的Song音层缺乏和区域内未知模式拒绝,结束Tick确认没有任何不调整在区域判断中包含。分配物重建和Studio实际产品转移未进行。

接下来的项目将检查 HarmonyScales 引用的按时 Scale 的范围、重复和对 Notes 剪辑等的对象束缚。直接连接到分割的Note的Harmony Scale处理需要单独判断。扩展指南也未能解决。

<a id="2026-11-28--note-splitterでexplicitscaleのimprovisationを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持 explicitScale 的 improvisation

Core 5.4.0 编辑对象跟踪中的 improvisation 的explicitScale 保持。主音的写作,不重复的半音间隔,包括0,严格/偏好,半开放Tick范围,同类Direction的非重复。旧笔记的Pitch不会改变。更新了规格草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 分割和重新阅读后,Direction 和 pitch 也一致,拒绝对 0 间隔的缺陷和间隔的重复。工作室实用产品的旅行和分配物品的重建未进行。

如下工作,确认了固定 5.4.0 文件。effectiveKeyScale使用有效的Key和Key更改,SongScale需要明确的Song音层。harmonyScales 使用引用的 Scale 时刻,并且在重量化引用中没有序列顺序优先。这些参考类型的存储和扩展方向的响应尚未完成。

<a id="2026-11-28--note-splitterでpitchrange-directionを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持 pitchRange Direction

Core 5.4.0 编辑对象Track 中保持pitchRange。兩個SDK中半開Tick區間,同類區間的非重複,0至127上限順序,檢查指定的工具音域的包含。播放和生成的音域指定保持在原文中,而不是在特定笔记分配中更改原始字符。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 重新加载后,与 Direct 分开的 Notes 字符串仍然保持,拒绝转换上限。分配物重建和Studio实用产品的转移未进行。

在下一个项目中,将 improvisation 的匹配词典分为直接在Direction内持有的explicitScale 和参考关键歌曲和Harmony的方式。编辑对象Track中的improvisation和扩展Direction此时不响应。

<a id="2026-11-28--note-splitterでvisit-partのplayingrole置換を保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持Visit Part的PlayingRole 替代

Core 5.4.0 的单片直接笔记分配,处理编辑的Track 的playingRole Direction 和有限Visit Part 的replacesDirectionIds。交换点属于相同的Track,仅限于与Visit源区交叉的playingRole。竞争的角色需要明确的替代。原始的Direction Visit 部分不可替换。更新了规格、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 可以分割和重新阅读,以保持Direction 和 Visit 指定,拒绝替代竞争对手角色漏洞和未知 ID 指定。分布物重建,在Studio实产品之旅,这一次没有进行。

作为下一个工作,我们确认了编辑Track的标准Direction中尚未允许的improvisation和pitchRange的定义。确认笔记的分割与字典和音域限制的关系,并确定可以保持其他类型的Direction的范围。

<a id="2026-11-28--note-splitterで有限performance-planを保持"></a>
## 2026-11-28 — 在 Note Splitter 中保持有限性能计划

Core 5.4.0 的直接笔记分配使有限Performance Plan 可保持。在SDK中,Plan和Visit的ID、序号、源区和Section参见、Part的Track和播放方式进行检查。方向的替代部分是不同的项目。有限Visit的诊断重新利用了现有顺序和源范围测试。更新了标准草案、API、使用例。

已通过了 58 个 TypeScript 构建和 47 个 Python。OSTFP 1.4 被分割保存和重新加载后,计划一致,并在三个Visit中保持了无声、保存选项、Visit独特选项的结果。序数拒绝重复计划。分布物重建和Studio实产品之旅,这一次没有进行。

在下一个项目中,我们将研究Core 5.4.0的Visit Part取代的Direction参照,并在分割之前确定属性跟踪和范围测试,以保持角色指定的意义。
