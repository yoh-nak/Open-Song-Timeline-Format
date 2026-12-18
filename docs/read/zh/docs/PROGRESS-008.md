<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-008.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-008.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-008.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-008.md)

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

[全部记录](PROGRESS.md) · 701–800

<a id="2026-11-29--rust-sdkのexpressiongenerationreproducibility素材参照"></a>
## 2026-11-29 — Rust SDK 的Expression、Generation、Reproducibility Asset 查看

6.0 候选人符合Expression 1.1.0 和固定 5.4 的Expression 1.0.0、Generation 1.1.0 和 Reproducibility 1.0.0 的资产声明。Reproducibility 检查缺失ID、重复边缘、循环。6.0 候选人Generation Reproducibility 遵循现有证据文件政策。参考基于固定 5.4 响应方案 `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` 角色和束缚规则。Windows Rust 1.85.1 共有 9 个单一的虚拟测试(7 个案例)。5.4 Expression 的实际包装测试,依赖资产本身的单一解决,整个文件的意义验证仍然存在。


<a id="2026-11-29--rust-sdkの参照元文書の素材宣言検証"></a>
## 2026-11-29 — Rust SDK 的参考原文档的资产 声明验证

Score、Production Session、Portable DSP 附加了本文中的资源声明和Manifest 的资产信息相关的输入。在 Windows Rust 1.85.1 中,他从两个候选人的附件中获得了资产,并在共享Score考试中拒绝了SHA-256不一致、声明缺乏和重复ID。共9次,共6次考试通过。接下来是表达、世代、重生能力的宣言和依赖验证。

<a id="2026-11-29--rust-sdkの埋め込み素材バインディング"></a>
## 2026-11-29 — Rust SDK 的内置资产连接

在 Manifest 中添加了从文件通道、类型、资源ID中提取嵌入资产的输入。对象文件、资产声明和重复可以检查,并在所有会员的生意合并后可以参见资产。在 Windows Rust 1.85.1 中,我从候选OSTFP的Production Session和Portable DSP中获取了资产,并确认了种类差异和不存在的ID的处理。共9次,共5次考试。接下来是参见旧文件的声明。

<a id="2026-11-29--rust-sdkのmanifest-jsonデコーダー"></a>
## 2026-11-29 — Rust SDK 的 Manifest JSON 存储器

添加了Rust内置的JSON编码器来阅读本地会员声明。UTF-8、JSON 文法、深度上限、斯凯普解决后重复密钥进行测试,并将声明上的长度作为安全的非负数。Windows Rust 1.85.1 已通过了 9 个单一和候选OSTFP 的所有声明会员。候选人使用内置的JSON和SHA-256。接下来,请参见Binding和Actset。

<a id="2026-11-29--rust-sdkの内蔵sha-256"></a>
## 2026-11-29 — Rust SDK 内置 SHA-256

根据 FIPS 180-4 添加了 SHA-256 字符串,并在候选人OSTFP 的 Manifest 照明测试中取代了外部黑客处理。在Windows的Rust 1.85.1中,空入、短入、多区块的插入已知值相匹配,单一7次和候选人Manifest考试通过。接下来,拒绝重复密钥的Manifest JSON记录器和资产参考解决。

<a id="2026-11-29--rust-sdkのmanifest素材識別検証"></a>
## 2026-11-29 — Rust SDK 的 Manifest Asset 身份验证

由主持人分析的Manifest宣言,添加了相应版本,当地成员的过度和重复,长度,SHA-256验证,并返回Score的原始字段的API。在Windows的Rust 1.85.1中使用候选OSTFP的真实Manifest,确认了所有会员在试用Node适配器中不一致,资产黑客不一致,长度缺陷,资产声明缺陷拒绝。严格的JSON装饰器和SHA-256实施的合并,参考解决方案仍然存在。

<a id="2026-11-29--rust-sdkの単一ディスクzip64"></a>
## 2026-11-29 — Rust SDK 的单磁盘 ZIP64

ZIP64的终端、火箭、中央和本地的64位额外字段、签名和无签名显示器的API添加。Windows Rust 1.85.1 共有 6 个单一和 4 个共享幻想。ZIP64资产获得,火箭不一致,压缩大小顶部32位不一致的拒绝确认。接下来是Manifest和资产SHA-256的合并。

<a id="2026-11-29--rust-sdkのdeflateコールバックと固定54原本"></a>
## 2026-11-29 — Rust SDK 的 Deflate 通话和固定 5.4 原始

ZIP32的压缩会员加入了主机API,将其部署到确认的顶端输出滑板上。在Windows的Rust 1.85.1和测试的Node zlib,我读了6个固定 5.4压缩OSTFP原件和签名显示器的候选资产,并确认了原件保持和会员CRC。拒绝了Decoder的失败和CRC的不一致性。单独6件,共享3件幻想通过。Rust 同包的 Deflate 实施、ZIP64、Manifest 文本验证仍在留下。

<a id="2026-11-29--rust-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — Rust SDK 的 ZIP32 数据显示器

非压缩会员的签名、未签名的纪录片应以以下物理本地标题或中央目录的长度确定。在Windows的Rust 1.85.1中,共有6个单一和2个共享幻想测试。确认与签名相同的CRC值无签名格式、CRC尺寸相匹配、尺寸不一致的拒绝。接下来是Deflate成员的上限。

<a id="2026-11-29--rust-sdkの非圧縮zip32検査"></a>
## 2026-11-29 — Rust SDK 不压缩 ZIP32 测试

保留原创,将中央目录与物理顺序相匹配,以便在CRC确认后可以参见部署上限内的会员。在 Windows 的 Rust 1.85.1 中,有 5 次常规测试和 1 次候选OSTFP 的实文件测试。在实际文件测试中,拒绝了CRC不一致、终端切断、件数和尺寸上限。下面是Deflate数据显示器兼容和Manifest的声明验证。

<a id="2026-11-29--rust-sdkのostfp先頭ヘッダー検査"></a>
## 2026-11-29 — Rust SDK 的 OSTFP 首头标题测试

Rust 的原始保留,添加了一个API,以识别Manifest的本地标题,其次是前面的非压缩mimetype。正式的Rust 1.85.1编辑器和标准图书馆被黑客化,并将其分布在工作文件夹中,并在Windows MSVC上进行了Rust的4个测试。确认了原始工作、切断、不响应旗和上限诊断。接下来是ZIP中央目录和成员CRC的检查。

<a id="2026-11-29--juce接続試験のcmake再現"></a>
## 2026-11-29 — JUCE连接考试的CMake重新启动

添加了任何JUCE目标到外部CMake主机。在 Windows 的 MSVC 2022 和 Ninja 将 JUCE 9.0.5 和 SDK 连接到相同的建筑,并确认 5.4 分布案例、6.0 候选人、Studio 旧版本、版本不一致时的卡索尔恢复。Studio 集成到下载屏幕的整合仍未被验证。

<a id="2026-11-29--juce-fileinputstreamとc-sdkの接続試験"></a>
## 2026-11-29 — JUCE FileInputStream 和 C++ SDK 的连接测试

将 JUCE 输入连接到 SDK 的绝对外套下载,并添加了参考例子,以便在正常结束和错误时返回原始卡索尔位置。与 Studio 相同的 JUCE 9.0.5 和 MSVC 2022 的 C++20 一起,测试了 5.4 分布案例、6.0 候选人、Studio 旧版示范和版本不一致的 4 件。JUCE因拒绝MinGW而在MSVC实施。工作室的UI 将继续整合。

<a id="2026-11-29--studioの入力ストリームとsdkの接続"></a>
## 2026-11-29 — Studio 输入流和 SDK 连接

工作室 `MainComponent::loadSong` 和 `songReader_` 确认,并添加了与定义的最高限度的下载API到SDK。Windows 外部 CMake 主机确认 5.4 候选人、Studio 旧版本的下载、短下载拒绝、超越上限的呼叫回报。Studio 方面的工作布兰奇有针对UI 文件的未承诺编辑,本体的更改在该项目中没有进行。接下来将参考专用显示连接到工作侧的工作。

<a id="2026-11-29--c-sdkのホスト向け参照専用読込入口"></a>
## 2026-11-29 — C++ SDK 主持人参考专用下载输入

ZIP、Unicode、JSON的组合、清晰的下载限制、版本分布 `inspectOstfpReadOnly` 我收集了。将独立例子和外部CMake主机转换为同一API,在Windows 5.4、6.0候选人的概述,Studio旧版本的现有读者分配,并确认拒绝Score版不一致。接下来,在 Studio 应用程序中呼叫这个输入,并检查现有 UI 的显示和版本的分布。

<a id="2026-11-29--外部cmakeホストからのc-sdkリンク"></a>
## 2026-11-29 — 从外部CMake主机的C++ SDK链接

SDK 的 `add_subdirectory` 进去,主人。 `ostf::package` 添加了一个独立的考试项目,仅链接。在 Windows C++17 中,我们可以查看 5.4 分布例和 6.0 候选人的曲名,并将 Studio 旧版本的演示列为现有读者路径。工作室的UI 将继续整合。

<a id="2026-11-29--c-sdkのcmakeビルド入口"></a>
## 2026-11-29 — C++ SDK 的CMake 建筑输入

`ostf::zip` 随机的Windows。 `ostf::package` 作为CMake的目标添加。在现有CMake、Ninja、LLVM-MinGW、zlib 和jsoncons 中组成和构建最小主机,并确认了 5.4、6.0 候选人、Studio 旧版本的示威分配。接下来,从Studio 的CMake 中插入并在实用应用程序中验证下载。

<a id="2026-11-29--cのostfp参照専用ホスト例"></a>
## 2026-11-29 — C++ 的OSTFP 参考专用主机例

SDK 的公开API 仅限于读取原文,并添加了例子,以 JSON 返回参考专用概述或现有主机下载指示。在Windows C++17中,确认了 5.4 正式分发案例、6.0 候选人、Studio 旧版示范的输出和版本不一致的拒绝。接下来将这个界限连接到Studio本体的文件选择和显示,并通过实际应用程序验证。

<a id="2026-11-29--cとtypescriptのサンプルフレーム分数の照合"></a>
## 2026-11-29 — C++ 和 TypeScript 的样品框分数相匹配

TypeScript SDK 的多重长度操作产生了四种PPQ、四种样品率和七种区域预期值。在 Windows C++17 中,已有112个数字相匹配。小型BPM 包括多个区域之间的分数加算、速度界限、空区间。超過 C++ 的 64 位演奏範圍的入口和 Studio 實際播放,不受此一致確認的範圍。

<a id="2026-11-29--c-sdkのサンプルフレーム分数"></a>
## 2026-11-29 — C++ SDK 的示例框分数

重新利用了 tempo 区域之间的共用处理,并添加了样品框交换 API,以将 BMM 的双准确值视为分数。在 Windows C++17 中,确认了完整的框架、44.1 kHz 的 1 tick 端数、小型 BPM 和 64 位演算上限的诊断,并通过了现有OSTFP 回归测试。TypeScript 的多倍长范围和 Studio 播放的集成仍然存在。

<a id="2026-11-29--c-sdkのテンポ区間による経過秒"></a>
## 2026-11-29 — C++ SDK 的速度 按区域分秒

每個 BPM 變點都會積累 Score tick 範圍,並添加一個返回顯示秒的 API。如果在 Windows C++ 17 中,多个区域、变量界限、空区或起始位置没有有效的速度,则已确认更改位置重复。5.4 分布案例、6.0候选人、Studio旧版示威的回归考试也经过。样品位置的严格计算和Studio本体的整合仍然存在。

<a id="2026-11-29--c-sdkのセクションと調の参照専用概要"></a>
## 2026-11-29 — C++ SDK 部分和序列的参考专用概述

部分范围和`song.key` 初步和 `timeline.keyChanges` 更改已添加到 C++ 概述中。在 Windows C++17 中,确认了部分长度、婴儿写作、保留独特模式名称、不调变、tick 0 调变的拒绝。5.4 分布案例、6.0候选人、Studio旧版示威的回归考试也经过。接下来是时间转换,以计算 tempo 区域,并确认实际的 Studio 显示。

<a id="2026-11-29--c-sdkのテンポと拍子の参照専用概要"></a>
## 2026-11-29 — C++ SDK 的速度和时间签名的参考简介

参考专用评分概述添加了节奏变化、时间签名变化、任何额外的拍数组、曲长度和字符串起点的声明值。Windows C++17 确认了一些小型BPM和多个变更,7/8的加算组,条点起点,拍集组总不一致的拒绝。5.4 分布案例、6.0候选人、Studio旧版示威的回归考试也经过。接下来是显示部分和关键签名、时间转换和在Studio 集体中进行集成验证。

<a id="2026-11-29--c-sdkの音符表示とsound-slot参照"></a>
## 2026-11-29 — 顯示 C++ SDK 的筆記和 Sound Slot 參閱

参见专门的评分概述中添加了笔记的相对、绝对点数、长度、Pitch 或Sound Slot、随机速度和有效状态。Windows C++17 确认负相对标签成为有效的绝对位置,保持速度忽略,未宣布的Sound Slot拒绝。5.4 分布案例、6.0候选人、Studio旧版的回归考试也经过。接下来是时间线显示,包括 tempo 和 time signature 以及在 Studio 中验证。

<a id="2026-11-29--c-sdkのクリップ表示用概要"></a>
## 2026-11-29 — C++ SDK 的剪辑显示概述

在 Score 概述中,添加了 clip ID、任何名称、启动标签、长度、启用和笔记的数量。在 Windows C++17 中,共存了 5.4 正式分发的 Music Expression 例子的 2 个剪辑,并确认了零长度拒绝。6.0候选人和Studio旧版示威的现有考试也通过了。下面是参考专用视图中的使用和笔记本文/参考的验证。

<a id="2026-11-29--c-sdkの参照専用score概要"></a>
## 2026-11-29 — C++ SDK 的参考专用Score概述

5.4 和 6.0 候选人得分,并添加了获得曲名、PPQ、轨道 ID、名称和剪辑数量的 API。在 Windows C++17 中,我们检查了6个固定 5.4 分布案例和6.0 候选人,并确认了空的轨道的正规样本。概述的对象字段将被检查,但 clip 本文和整个乐曲的含义仍然存在验证。接下来,我们将检查工作室的参考专用视图中的使用。

<a id="2026-11-29--c-sdkの単体score版識別と参照専用読込の拒否試験"></a>
## 2026-11-29 — C++ SDK 的单个Score 版本识别和参考专用下载拒绝测试

在单一OSTF和嵌入式Score中添加了共同的版本识别API。候选人Manifest和Score的SHA-256相匹配,只有本文创造了一个OSTFP宣布5.4。在 Windows C++17 中,我们单独识别了两项声明,并确认参考专门的API拒绝不一致。5.4 分布案例和6.0候选人,Studio 演示的现有考试也通过了。接下来,我们将继续对参考专用显示所需的Score结构进行验证。

<a id="2026-11-29--studio向け参照専用scoreの受け渡し"></a>
## 2026-11-29 — 向 Studio 提交专用Score

C++ SDK 将 5.4 和 6.0 候选人的版本组合定义,并添加了参考专门的 API 来检查所有声明成员的 Score 标题,以返回 Score 原始字符。在 Windows C++17 上,有 5.4 分布的OSTFP 6 和 6.0 候选人、旧 Studio 演示版识别、混合版分类。接下来是Studio本体的参考专用显示,并对其前提的Score整体的含义验证。

<a id="2026-11-29--studio読込経路に向けたc版識別"></a>
## 2026-11-29 — C++ 版本识别到 Studio 录制路径

工作室 `src/ui/OstfpPreview.cpp` 确认了Manifest版本限制,并添加了C++ SDK的版声明阅读控制线的API。在 Windows C++17 中,工作室演示文件中有两个OSTFP 1.1.0/Core 5.1.0、OSTFP 1.2.0/Core 5.2.0 和候选人OSTFP 2.0.0/Score 6.0.0。现有SDK考试也通过了。下面是Studio本体侧的阅读先分区和参考专用显示的整合。

<a id="2026-11-29--c-unicode-150公式正規化ケース"></a>
## 2026-11-29 — C++ Unicode 15.0 正式定制案例

已确定 Unicode Consortium 的 15.0.0 NormalizationTest.txt 的 SHA-256。从19.074行5列中获取的95,370输入通过Windows C++17的OSTFP通道,通过与官方NFC列一致的接收和拒绝,并在接收时确认固定文件夹密钥。传统差异302,718件也重新执行。接下来,我们将检查Studio的实际OSTFP录制路径中的整合。

<a id="2026-11-29--c-unicode-15パス照合の差分試験"></a>
## 2026-11-29 — C++ Unicode 15 通道差异测试

固定Unicode 15的全集代码点,正规分解形状,多个连接字母以及由Python 3.13.9的NFC和固定案例文件夹产生的预期值。在 Windows C++17 中,有 302,718 个密钥与非 NFC 拒绝结果相匹配。Unicode Consortium 的官方多字符兼容测试和Studio 集成尚未进行。接下来是托管中的加载API的集成和合适范围的确认。

<a id="2026-11-29--c-sdkのunicode-15パス照合実装"></a>
## 2026-11-29 — C++ SDK 的 Unicode 15 通道合并实施

重新利用现有SDK的固定字体范围和所有案例文件夹,并产生相同字体范围的正常分解和合成数据,并添加了C++的任何适配器。在 Windows C++17 中,确认了日语名称、所有案例文件夹冲突、Hangul合成、引用字母和Kawi的连接顺序。5.4 分布案例和候选人OSTFP也重新测试。Unicode 将与所有合适的数据相匹配,并保持 Studio 集成。

<a id="2026-11-29--c-sdkのutf-8パスとunicode照合境界"></a>
## 2026-11-29 — C++ SDK 的 UTF-8 通道和 Unicode 接口界限

在 C++ 的OSTFP 阅读中,我们检查了 UTF-8 旗帜、符号化和相对通道,并添加了一个 API,将 Unicode 15 的 NFC 字体范围和案例文件夹交给主持人。地元和中央的名称与以前的工作相比。Windows C++17的试用通话和TypeScript的现有实施,确认了日本资产名称的保留和所有案例文件夹的冲突拒绝。C++ 的多元化Unicode 15实施和实体主机的集成验证仍在继续。

<a id="2026-11-29--c-sdkのreproducibility依存グラフ"></a>
## 2026-11-29 — C++ SDK 的 Reproducibility 依赖图

Reproducibility asset 获取时,在文档中的依赖图进行非回归检查。在Windows C++17和TypeScript中,确认了相同的四个案例,接受了依赖链,拒绝了参考缺点、相同依赖的重复和循环。5.4 正式分配例和候选人OSTFP的现有考试也通过了。下面是ZIP的非ASCII通道规则和意义验证的响应范围。

<a id="2026-11-29--zip64ディスクリプターのsdk間照合"></a>
## 2026-11-29 — ZIP64 顯示器的 SDK 連接

ZIP64 磁盘和 32 位压缩尺寸的顶部只有 ZIP64 磁盘,并且没有签名,产生了不同的错误。Windows C++17 和 TypeScript 的 ZIP 加密验证了相同的 3 件,并将正常的资产获取与虚假的拒绝一致。ZIP64 以外的附加字段不适用于现有 SDK 的两个字段。接下来,我们将符合路线规则和Reproducibility依赖图。

<a id="2026-11-29--c-sdkのzip64終端とメンバーサイズ"></a>
## 2026-11-29 — C++ SDK 的 ZIP64 终端和会员大小

添加了一个单磁盘ZIP64下载API。将终端、路由器、中央指南和本地头部的64位信息合并。在 Windows C++17 中,解决了 ZIP64 的资产参考,并确认错误的位置被拒绝。ZIP64 显示器的专门测试,未知的附加字段,非 ASCII 通道仍然存在。

<a id="2026-11-29--c-sdkのzip32中央ディレクトリ順とdeflateディスクリプター"></a>
## 2026-11-29 — C++ SDK 的 ZIP32 中央目录顺序和Deflate 显示器

中央目录以本地标题的外套顺序进行处理,以确保它与物理记录相匹配,而不依赖于中央目录的描述顺序。在 Windows C++17 中,我们将所有目录元件转顺,并从OSTFP中获得了正确的资产比特,其中最终的Deflate 资产具有签名的显示器。传统的非压缩磁盘、5.4 原件和候选OSTFP 也重新测试。下面是处理ZIP64的终端信息和会员大小。

<a id="2026-11-29--c-sdkのzip32データディスクリプター"></a>
## 2026-11-29 — C++ SDK 的 ZIP32 数据显示器

ZIP32 数据显示器是由非先驱成员签署的,并且没有,以长度确定到下一个本地标题或中央目录,并添加了与 CRC 相匹配的处理和两大小。在 Windows C++17 中,没有压缩签名和压缩大小不一致的拒绝被验证,并测试了传统候选人和固定分配案例。如果与 Deflate 和 磁盘相结合的个别图形,ZIP64,指南顺序与物理顺序不同,则下列验证范围。

<a id="2026-11-29--c-sdkでdeflate付きostfp原本を読込"></a>
## 2026-11-29 — 使用 C++ SDK 加载 OSTFP 原始

添加了任何zlib适配器和API,将ZIP32的会员扩展交给主机。在 Windows C++17 和 Studio 的 Zlib 1.3.2 中,我们没有重新存储 6 个固定 5.4 分布例,并将所有声明成员和 15 个资产链接结合起来,并确认原始字符的保留。空流、切断、后续数据和部署长度不一致也被验证。ZIP64,数据显示器,依赖图表如下范围。

<a id="2026-11-29--c-sdkで54正式配布例の素材照合"></a>
## 2026-11-29 — C++ SDK 5.4 正式分配例的资产合并

固定分配ZIP和6个部署OSTFP的SHA-256被锁定。通过 TypeScript SDK 将每个 OSTFP 部署到非压缩 ZIP 32 重新存储,并确保所有会员的比特完全一致。在 Windows C++17 中,有6个Manifest宣言和所有本地成员以及15个资产链接。在分发时的OSTFP原件都包括压缩成员。原始C++下载所需的Deflate兼资源依赖图表的验证。

<a id="2026-11-29--c-sdkの付属文書リソース種別の照合"></a>
## 2026-11-29 — C++ SDK 附件文件资源类型

通过C++参考解决方案测试了固定 5.4 和候选人版本的组合,并对候选人Musical Expression 和固定 5.4 的Generative Music 和 Reproducibility 进行了回应。Windows C++17 确认了 3 个附件文档虚拟,Score 的 URI 缺陷和虚假类别拒绝,现有候选人生产会议和可携带 DSP 的解决方案。接下来,检查实际的固定 5.4 分布例和依赖图。

<a id="2026-11-29--c-sdkのscore素材バインディング試験"></a>
## 2026-11-29 — C++ SDK 的 Score Asset 连接测试

TypeScript 的现有 ZIP32 编写器中,仅限于 Score 资源声明的 4 个测试OSTFP。Windows C++17 确认可以从正确的声明中获取资产,Score 本身的黑客是正确的资产 SHA-256 不一致,声明缺乏,拒绝重复 ID。此外,已通过了现有生产会议和可移动DSP考试。接下来,将其他附件的资源类型和必需字段与标准相匹配。

<a id="2026-11-29--c-sdkの文書内リソース宣言の照合"></a>
## 2026-11-29 — C++ SDK 文档中的资源声明

对于 Score、Production Session 和 Portable DSP 而言,我阅读了 Manifest 的参考文档,并添加了与宣布的资源 ID 和资产 meta 数据相匹配的 API。在Windows LLVM-MinGW的C++17中,解决了来自候选OSTFP的生产会议和可携带DSP的参考,并确认与资产 ID直接获得的比特相匹配。Score 路径的实际文件测试,文档声明不一致的测试,其他附件文件和完整的含义验证的目标如下:

<a id="2026-11-29--c-sdkのmanifest素材バインディング"></a>
## 2026-11-29 — C++ SDK 的 Manifest Asset 连接

C++ 的候选人OSTFP 阅读中添加了从文档通道、资源类型、资源ID 获取嵌入资产的 API。在 Manifest 上确认文件和资产声明,拒绝从同一参考来源重复链接。在Windows LLVM-MinGW的C++17中,确认候选OSTFP的所有连接将返回相同的比特,直接获得资产 ID,拒绝未宣布的资产重复连接。接下来,将文档的资源声明和链接合并。

<a id="2026-11-29--c-sdkの埋め込み素材id解決"></a>
## 2026-11-29 — C++ SDK 集成资产 ID 解决

在任何jsoncons 适配器中,您可以阅读Manifest 的内置资产 ID,并添加 API 从 ID 获取资产后,所有本地成员的资产。Windows LLVM-MinGW的C++17警告错误处理的候选人OSTFP验证,并确认所有宣布的资产的SHA-256,不存在的ID,重复的ID拒绝。接下来,我们将与文档的起点相关的资产链接。外部资产和Studio产品的集成未被验证。

<a id="2026-11-29--c-sdkの候補manifest-jsonデコーダー"></a>
## 2026-11-29 — C++ SDK 候选人Manifest JSON 编码器

添加了使用现有jsoncons 1.5.0(Boost Software License 1.0)的任何编码器到 Studio 侧。C++ 只读了候选人OSTFP 的 Manifest 文本,并在 Windows 中运行了包括Score、Asset 和历史的实体会员。包括斯凯普的重复密钥,插入器重复,评论,后续JSON,无效UTF-8,深度超越拒绝确认。所有方案的含义验证和参考解决,与Studio产品的集成未完成。

<a id="2026-11-29--c-sdkのmanifestメンバー宣言の一括照合"></a>
## 2026-11-29 — C++ SDK 的 Manifest 會員宣言

添加了一个API,将原始Manifest交给主机的JSON编码器。返回的声明,固定 5.4 或候选人版本组合,会员的过度,长度,SHA-256 确认,并返回得分比。在 Windows 中,使用候选人Manifest获得的声明,检查正常系统、错误版本、黑客不一致性、资产长度缺陷、未宣布资产、重复通道和下载上限。在 C++ 中,JSON 存储器的集成和参考解决方案仍然存在。

<a id="2026-11-29--c-sdkのostfpメンバー識別照合"></a>
## 2026-11-29 — C++ SDK 的OSTFP 会员识别

从测试的非压缩ZIP32获得了指定的通道的完整比特,以达到最高限度,使其能够匹配长度和SHA-256。建造了Windows版本,并确认了候选OSTFP的Score和资产的Manifest声明的一致性,缺陷的路径,长度和黑暗不一致,超越上限。在测试中,我们在Python中获得了Manifest宣言,而C++的Manifest分析和参考解决方案尚未实施。

<a id="2026-11-29--c-sdkの非圧縮zip32メンバー検査"></a>
## 2026-11-29 — C++ SDK 不压缩 ZIP32 会员测试

添加了C++ API,符合中央目录和本地标题、CRC、会员范围、数量和部署大小上限。在Windows的LLVM-MinGW阅读了候选人OSTFP,并确认原始保持,修改CRC和当地声明的不一致,切断,超越上限的拒绝。支持 ASCII 通道的连续非压缩 ZIP32。Manifest本文,资产的SHA-256,参考解决方案如下范围。

<a id="2026-11-29--c-sdkのostfp先頭検査"></a>
## 2026-11-29 — C++ SDK 的 OSTFP 初步测试

固定 5.4 和候选人OSTFP 共享的mimetype 和 Manifest 的先驱本地标题识别的 C++ API 添加。使用类似于 TypeScript 和 Python 的初级测试和诊断。在工作室的LLVM-MinGW,候选人检查了ZIP,超越比特上限,mimetype名称差异,描述器旗帜,切割。中央指南和Manifest本文·资产的实际工作是后续实施的对象。

<a id="2026-11-29--c-sdkのwindows原本識別"></a>
## 2026-11-29 — C++ SDK 的 Windows 原始识别

使用 Windows CNG 的 C++ 原始识别 API 已实施。返回字母长和小字母SHA-256。在工作室的LLVM-MinGW中,我们进行了警告错误处理的建筑,并结合了空入口、前泡更改后二元、16 MiB以上的分割输入。二元和分配输入的预期值在Node中计算。其他OS的识别和格式阅读尚未实施。

<a id="2026-11-29--c-sdkの上限付き原本保持"></a>
## 2026-11-29 — C++ SDK 保持原始限度

C++ 添加了原件的独立副本和上限范围副本。TypeScript 和 Python 相同的安全整数范围、超大小、超范围的诊断顺序。在工作室的LLVM-MinGW中,C++17以警告错误处理构建,从输入变更进行分离、范围复制、终端空白范围和失败时进行诊断。在 C++ 中,SHA-256、OSTF/OSTFP 阅读和 Studio 实施的集成未完成。

<a id="2026-11-29--rust-sdkの原本保持プリミティブ"></a>
## 2026-11-29 — Rust SDK 的原始保留优先

Rust 开发信件的输入副本、阅读专用访问、上限范围副本和共享诊断实施。TypeScript 和 Python 的安全整数界限和测试顺序,并添加测试,以确认原始独立性和范围界限。由于 Cargo 和 Rustc 无法使用,Rust 的编辑和运行未完成。Cargo.toml 分析和源分配的对象文件选择已验证。将Rust的建筑输出排除添加到分销工具中,现有日本语README也被注册为分销对象。接下来,在Rust运行环境中检查并添加SHA-256和格式下载。

<a id="2026-11-29--cの公開iid診断と現行最小ホスト"></a>
## 2026-11-29 — C++ 公开的 IID 诊断和现行最小主机

C++ 发现测试中添加了视觉失败、成功处理的 null、大小取得失败、复制失败、阶段、输出保持、参考释放。使用 Studio 的现有LLVM-MinGW 和 JUCE 9.0.5 相包的 VST3 标题,重建并运行单个测试、最小主机和测试模块。考试模块的编辑建议和通常VST3的区别通过。现有产品的Velocity Shaper发现,Scale Editor Effects版本重新确认在IID视图中返回Tresult 1。Rust 编译器无法在工作环境中的 PATH 和默认配置中找到,Rust 运行未进行。

<a id="2026-11-29--証拠付き候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — 与证据的候选人OSTFP的检查点添加

两SDK都添加了一个API,将历史附件和Generation Reproducibility重新发行集成到一个经过测试的输出。6 角色包含的候选文件中重新发布了两项证据,并从保存的历史中完全恢复了原来的 ZIP。TypeScript 也确认了必需 ID 缺乏的拒绝,两个源SDK 的候选匹配考试结束代码为 0。兩個Converter 添加了附加命令,並重新發行證據。兩個來源CLI指定了新的Generation Reproducibility ID,並從互相的出口恢復了原始ZIP,並確認SHA-256一致性。添加分配的补充和恢复回归测试,隔离npm 轮(sdk-distribution-d8ZuWL)的分配测试结束代码0。另一份重新发行两项证据的确认,相互恢复的ZIP的SHA-256与输入相匹配。分配物品、候选人匹配日志、公开预定配置和Git的记录重新合并。

<a id="2026-11-29--候補ostfpのチェックポイント追記"></a>
## 2026-11-29 — 候选人OSTFP的检查点

兩個 SDK 都添加了 API 以指定歷史 ID 和路由器添加输入 ZIP 本身。通过 TypeScript 保持现有会员的字符,确认了两次添加后恢复历史记录的第一次回复,并拒绝重复历史ID。Python 也确认了添加和恢复的原个字符一致性,候选人合格考试结束代码为 0。添加了两个转换器的附加命令,并将源CLI从相互输出中恢复相同的输入ZIP,并将SHA-256合并。返回考试处理了隔离CLI的补充和恢复。隔离npm 轮分配验证(sdk-distribution-ZtuP3D)的终端代码为0。恢复相互输出,并与入口ZIP的SHA-256相匹配。以入侵证据为基础,CLI两人无力拒绝。将目录和成果重新结合起来,并与证据重新发布的附件进行下列工作。

<a id="2026-11-29--候補ostfpの履歴スナップショットの復元"></a>
## 2026-11-29 — 候选人OSTFP的历史Snapshot恢复

TypeScript 和 Python SDK 添加了以历史 ID 恢复候选人的 ZIP 的公开 API。候选人合格考试结束代码0。兩個 SDK 存储的 ZIP 黑客和外部原始保留,內部獨立的尺寸上限確認。TypeScript 也拒绝将候选人 ZIP 宣布为旧版本的例子。将历史恢复命令添加到两个Converter。兩個來源CLI儲存的候選人ZIP與出力的完整比特一致,缺乏ID和已有的出力拒絕確認。sdk-distribution-56Bo2w的隔离npm 轮子分配测试完成。兩個轉換器的恢復 ZIP 與存储的 ZIP 相同的 SHA-256 。配件、候选匹配日志和公开预定计划重新审查,并在开始和结束时清洁的HEAD c360385标签中确认。接下来,我们将考虑安全添加候选人Snapshot的API。

<a id="2026-11-29--60候補識別子の開発基準を採用"></a>
## 2026-11-29 — 6.0 採用候選人識別子發展標準

在 D6-101 中,Core 6.0.0、Manifest 2.0.0 和版的公开配置被采用为候选人的开发标准。固定5.4、第1草案和候选人应答表在转会合同的开始。重新审查了候选人的分配记录和斯基马。正式发行和公开分配未进行。接下来确定候选人支持的历史恢复和投影操作界限。

<a id="2026-11-29--配布目録のgit作業ツリー記録"></a>
## 2026-11-29 — 分布目录的Git工作树记录

在分发运行开始和结束时记录Git HEAD和工作树的状态在验证目录。Git 无信息的源分发和传统目录也处理。斯克里普特结构测试和上次结果的重新审查成功。委托6cb0bd7的隔离分配验证结束代码0。sdk-distribution-HAt6z5的目录中,开始和结束都记录了相同的HEAD和clean:true。npm 轮子、架构目录、候选匹配日志、Studio 接收合成输入也重新调整。

<a id="2026-11-29--converterで候補のタイトル変更と証拠再発行"></a>
## 2026-11-29 — 在 Converter 中更改候选人的标题和重新发行证据

两种语言的Converter添加了一个子命令,改变了候选人Manifest的标题和重新发布证据。兩個來源在CLI保存相同的输入,候選人Validator接受了兩個出口沒有診斷。确保现有输出在两CLI中成为终端代码1 ,SHA-256不会改变。还添加了CLI的回归考试。在重建的隔离npm 轮(sdk-distribution-WaBZBz)中,在候选人Validator中重新编写了两个证据的新ID的输出,并与报告的输出识别符相匹配。如果 ID 缺席,确保 CLI 将返回终端代码 1 并无法创建输出文件。整个分配的考试结束代码为0。npm、wheel、草案、候选人、公开计划、候选人匹配日志、Studio接收的合成输入重新加入了目录。接下来,将符合产品匹配的剩余条件和候选版的标准范围。

<a id="2026-11-29--公開予定スキーマの配布ファイルを台帳化"></a>
## 2026-11-29 — 公开计划的Skyma的分发文件记录

转会记录中列出10个候选方案和固定5.4的5个计划许可证,以便审查公开预算目录的过度缺陷。添加了缺席、拒绝额外项目的回归考试。新生成和15个方案的编辑,现有分配品的重组,候选合格考试的TypeScript路径通过。生成器也连接了相同的笔记本连接,如果目录有过度缺陷,则在创建输出指南之前拒绝。新配置的生成、编译和现有回归测试重新运行,结束代码0。公开的Uri仍然是候选人。

<a id="2026-11-29--公開配置のmanifest履歴参照を照合"></a>
## 2026-11-29 — 以公开配置的Manifest历史参考

对公开预定配置的审查,添加了Manifest的history·migration和共同SHA-256·ID定义的参考。现有 15 个计划在非线上成功编辑。history 被替换为现实的移民定义,拒绝更新目录的长度和黑客的衍生输入。4 参见 添加了所有错误线到候选合格考试。被替换到实际的定义,拒绝了四个案例更新目录的长度和SHA-256的候选人适合的TypeScript路径的考试结束代码0。正式公认的招聘和公开未进行。

<a id="2026-11-29--velocity-shaper製品の候補ostfp相互読込"></a>
## 2026-11-29 — Velocity Shaper 产品候选人OSTFP 相互阅读

最小的Windows主持人获得的实际产品提议,适用于相同的候选OSTFP在分布的npm和wheel的两个SDK。互相重新阅读保存结果,确认得分的完整比特一致和维持VST3保存状态。两SDK拒绝了旧档案识别器。第三方DAW和Studio本部的相互操作,以及Scale Editor的产品验证仍然存在。

<a id="2026-11-29--velocity-shaper製品提案の候補ostfp保存"></a>
## 2026-11-29 — Velocity Shaper 产品提议的候选人OSTFP 保存

在公开的IID中发现的现有Studio Velocity Shaper的实质建议已被隔离npm的候选人OSTFP Writer确认。通过重新加载选择的笔记的更改、未对象的笔记和保存的VST3状态字符,拒绝使用旧档案识别器进行重新编辑。最小是主机的验证,第三方DAW和Studio本体的执行验证仍然存在。

<a id="2026-11-29--証拠再発行のsdk保存例"></a>
## 2026-11-29 — 重新发行证据的SDK存储例

在分布npm 轮子(sdk-distribution-Y57Hdd)中,从同一候选人OSTFP执行了指南列出的两个代码例子。输出在候选人Validator重新阅读,没有诊断,并确认Score的SHA-256一致性。通过 SDK 使用程序引导样本。接下来,我们将继续在以公开IID为基础的Scale Editor建筑中接收产品。

<a id="2026-11-29--証拠再発行の配布検証とstudio製品試験"></a>
## 2026-11-29 — 证据重新发行分配验证和Studio产品测试

sdk-distribution-Y57Hdd的隔离npm·wheel的候选人Manifest标题编辑和证据重新发行包括分配验证结束代码0。结果、计划和候选合适日志的标识符重新调整。工作室主机HEAD e9f97ca的预览来源将继续接受Manifest 1.2.0。目前的Windows产品模块在最小主机单独测试,Velocity Shaper(SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98)在公开IID中发现,并确认编辑建议和OSTFP重新阅读。Scale 编辑器的Effects 建筑(6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8)和Synth 建筑(7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6)返回了QueryInterface 1 ,未完成产品编辑测试。现有Binary的元建筑委员会尚未确认。确认了 Studio 的 ScaleEditor.cpp,确定了 VST3 照会处理了 Studio 中的两个 IID 并将公开的 IID 交给 JUCE。附上合作指南产品方面的接收条款。接下来,我们将重新测试提供公开合同的产品建筑。

<a id="2026-11-29--候補manifestのタイトル変更と証拠再発行"></a>
## 2026-11-29 — 候选人Manifest的标题更改和证据重新发布

兩個SDK都添加了一個公開API,改寫了候選人Manifest的標題,並以新的ID重新發行證據。保存和重新阅读6个角色包,并在TypeScript中重新阅读Python输出。证据 JSON 的含义相匹配,其他文件和资产相匹配于原始工作。SDK 之间的 ZIP 整体 SHA-256 不同。TypeScript 型测试和两个源SDK 的候选匹配考试通过。SDK API 引用添加了论点、输出和拒绝条件。更新后,我开始通过分离npm轮的分布验证,并确认了TypeScript 5.9.3的建筑过渡。

<a id="2026-11-29--6役割が共存する候補ostfpの適合"></a>
## 2026-11-29 — 6 角色共存的候选人OSTFP合适

由 ZIP 组成,包括所有 6 份文件、Score 和 附属资产。Score 生产参考和两项证据被解决,隔离npm 轮子输入的 ZIP 保持在完整的字段。仅改變宣言的標題,兩個SDK都拒絕了舊的證據,而在TypeScript中也拒絕編輯沒有證據重新發行的Score標題。合适考试,包括候选人计划的本地和公开安排,结束代码为0。接下来,将更新时重新发布和保存的验证扩展。

<a id="2026-11-29--候補ostfpの同梱本文と役割の照合"></a>
## 2026-11-29 — 候选人OSTFP的本文和角色相匹配

Distributed Session、Generation、Reproducibility的本文被替换为旧版、草案版,保留了候选人Manifest的声明并确认拒绝。Reproducibility 角色也添加了在候选方案中放置合适的 Generation 文本的例子。尝试了原始和重新计算的黑客,分离npm轮的诊断代码一致。候选斯基马考试和差异考试通过。接下来,检查6个角色共存的实际包装依赖和保存界限。

<a id="2026-11-29--候補manifestの6役割の版照合"></a>
## 2026-11-29 — 候选人Manifest的6个角色版

从转移图书中发表了6个角色系列和版本的合适性草案。候选计划的本地配置和公开安排,确认了六个角色共存、额外三个角色旧版、草案版、草案系列以及重复拒绝。sdk-distribution-gIKAJ3的隔离npm和wheel指定的候选人合格考试结束代码0。接下来,我们将对这篇文章的附加3个角色,不仅是Manifest的宣言,还会检查旧版和草案版本的组合。

<a id="2026-11-29--候補単体scoreのinterchange検査"></a>
## 2026-11-29 — 候选人单个Score的Interchange测试

将 TypeScript 和 Python 的候选单读者连接到现有 Interchange 测试。固定 5.4 Interchange 1.0 所规定的附加资源的参考,SHA-256 和父母源的完整性在下载时相匹配。从单个文件中下载外部资产的处理没有添加。TypeScript 类型测试和差异测试通过。在两SDK中,执行了3个符合候选方案的案例。合理的源被接受,缺乏的资源是SDK.UNRESOLVED_RESOURCE,不一致的指示返回SDK.STALE_ARTIFACT。合适性草案明确了单一读者应对的声明和OSTFP应对的实际工作界限。包括现行实施的隔离npm 轮的分配验证以终端代码0完成。sdk-distribution-gIKAJ3的候选匹配日志、npm、wheel、草案、候选人、公开计划和Studio考试幻想的相同性重新考虑。Validator 的诊断例中添加了 Interchange 的确认点。接下来的规则文本与未确定的版本相结合。

<a id="2026-11-29--候補参照診断の配布試験を追加"></a>
## 2026-11-29 — 候选人参考诊断分配考试添加

在隔离npm和wheel中,添加了Musical Model的时钟和Notation的Span Anker可以解决的例子和缺少的例子,以单个Score和OSTFP测试案例。通过明确指定和自动判断,将终止代码和诊断JSON相匹配。测试脚本的编写检查,现行草案图表的生成和目录检查,TypeScript 5.9.3 建筑通过。隔离npm和wheel的两Validator确认了对象案例一致(`artifacts/sdk-distribution-9rMPVv`)。经过此验证,Python CLI的后续测试时间为默认180秒,验证目录未创建。限制600秒,全检查重新进行,完成后重新调整结果。

<a id="2026-11-29--候補musical-modelnotationの参照検査"></a>
## 2026-11-29 — 候选人Musical Model/Notation的参考测试

确认了从固定 5.4 的参考规则,并将现有草案的参考测试连接到候选人单点的音乐模型和笔记,以及候选人OSTFP的笔记。在符合方案的候选人,Time Map指示的时钟和Span的事件栏安卡都与SDK相结合,不存在的参考被拒绝,创建的例子保留了原始字符。接下来,在隔离安装的分布Validator中检查相同的测试。

<a id="2026-11-29--候補special-tracksの配布validator適合"></a>
## 2026-11-29 — 候选人Special Tracks的分配Validator合适

在隔离npm和wheel的Validator,空的Special Tracks和不存在的Vocal参考Chorus在单个Score和OSTFP进行测试。明确指定和自动判断的接受或拒绝的JSON一致,缺少的参考返回SDK.UNRESOLVED_RESOURCE。公开计划的配送经证通过,`artifacts/sdk-distribution-DhpVnc/verification.json` 把分配物和斯基马目录重新结合起来。接下来,请参见候选形式的Musical Model/Notation依赖性参考。

<a id="2026-11-29--継承profileの照合と候補special-tracks参照検査"></a>
## 2026-11-29 — 继承个人资料和候选人Special Tracks参考测试

固定 5.4 的 19 系列和候选方案阅读器的范围安排在 SDK 响应表中。在候选人的单个Score和OSTFP中,应用了现有验证处理到Special Tracks的参考测试。提到在图表上合理或不存在的Vocal,Chorus拒绝了SDK.UNRESOLVED_RESOURCE。接下来,在候选人Validator的分发版本中确认相同的参考拒绝。Studio 实际产品未被验证。

<a id="2026-11-29--validator診断の実測例と利用手順"></a>
## 2026-11-29 — Validator 诊断的实例和使用程序

隔离npm和wheel的草案Core和PPQ交给了0的候选Core,并确认两者将返回相同的JSON结束代码1。实验JSON,判断流、终止代码、阶段处理的使用例子上发布。下面是从固定 5.4 继承的每个档案,根据候选人Reader 计划和 Validator 的响应范围。

<a id="2026-11-29--単体coreのvalidator版自動判定"></a>
## 2026-11-29 — 单核心的Validator版本自动判断

兩個CLI `--auto-core` 添加了。Core 5.4.0 和 6.0.0 候选人的正常输入返回了同样的报告,当明确指定时,不正当的候选人 PPQ 拒绝了候选人的诊断,草案版在诊断项目的诊断。在源和隔离npm 轮子上确认了相同的案例。接下来,将CLI的诊断样本安排为用户适当程序。

<a id="2026-11-29--validator-cliのostfp版自動判定"></a>
## 2026-11-29 — Validator CLI 的 OSTFP 版本自动判断

npm 和 Python 的 Validator `--auto` 添加了。在Manifest中选择固定1.4和候选人2.0。识别后错误将返回您选择的Reader的诊断。兩個來源在CLI結合了候選人的成功報告和識別人。在隔离npm和wheel,确认了固定和候选人的成功报告,未回应的Manifest拒绝,候选人和旧版本的声明和这篇文章混合的4组诊断。`artifacts/sdk-distribution-kSsmAb/verification.json` 重新安装了npm 轮子识别器。这一次,我们忽略了斯基马。接下来,将与Validator的操作程序和候选人发布的诊断列表相匹配。

<a id="2026-11-29--候補productionの版不一致と診断を照合"></a>
## 2026-11-29 — 候选人Production版不一致与诊断相匹配

固定版、草案版的Production宣言、草案版的本文、草案Core指向的Production参照添加了4件。在正确的会员哈什上,隔离npm和轮子的候选人Reader都确认SDK.INVALID_MANIFEST返回,并确定了当地和公开计划计划的结构。候选人的版本结合和诊断被添加到合适性文件中。接下来,我们将检查以相同的方式自动检测的CLI版本和诊断组合。

<a id="2026-11-29--候補編集の操作別適合範囲を照合"></a>
## 2026-11-29 — 候选人编辑的适当范围

候选人Core和OSTFP的编辑分别进行操作,并将对目的版、响应范围和基础集成到SDK响应表中。隔离npm,wheel,公开计划15计划,候选人合适的日志的标识符重新结合。匿名VST3的验证,有限Visit的额外验证和Studio实体产品的残留条件记录。接下来,将安排公布的候选人Core·Manifest·Production的版本组合和诊断声明。

<a id="2026-11-29--候補note-splitterの有限performance-plan保持"></a>
## 2026-11-29 — 候选人Note Splitter的有限性能计划保持

固定 5.4 Performance Plan 的音频项目转移到候选OSTFP,并比较分配前后计划、Track Direction 3 Visit 的 Comp 选择和现有 Render 的 Asset 比特。无声的明确指定,保存的选项,Visit独特的选项保留,并拒绝取代不存在的方向的候选人得分。在源和隔离安装的环境中,有13个TypeScript和11个Python通过。接下来,将符合候选人Score编辑的合适范围和发布对象列表。

<a id="2026-11-29--候補note-splitterの配布版相互再読込"></a>
## 2026-11-29 — 候选人Note Splitter的分布版相互重新阅读

同一个候选人OSTFP分为隔离安装的npm和wheel,并在两方向重新加载确认Score byte一致和VST3状态保持。候选人添加了 Notes Splitter 的两种语言使用例子。此外,还通过了包括公开计划的分配方案在内的单一分配验证。`artifacts/sdk-distribution-THIOzk/verification.json` 已重新查看分配物、目录和候选人登记器。工作室产品的操作未被验证。接下来,将符合候选形式的有限Performance Plan和分配参考的合适性。

<a id="2026-11-29--候補形式のnote-splitter保存"></a>
## 2026-11-29 — 提名格式的 Notes Splitter 保存

在SDK中,候选人Core和候选人OSTFP的直接Note分配已被启用。单元和包的Score字符一致,保持和音和本地插件状态,确认了旧ZIP识别器拒绝。候选人单个分数的Harmony Scale保持原始笔记参考,并添加新的分数ID。通过了 13 个 TypeScript 构建和 11 个 Python 目标。接下来,重新检查分配候选格式的隔离安装的SDK。

<a id="2026-11-29--レビュー済み拡張の配布sdk検証"></a>
## 2026-11-29 — 已审查的扩展分布SDK验证

新npm和wheel离线构建,隔离安装,审查的扩展注册,候选人Score的比特保持,前ZIP和候选人ZIP双方拒绝改进竞赛等对象考试确认。通过了 13 个 TypeScript 和 11 个 Python。添加了两个ZIP相匹配的SDK使用例子。包括公开计划的分配计划的单一分配检查也完成,`artifacts/sdk-distribution-UO5h73/verification.json` npm、wheel、候选人登录和斯基马目录重新编辑。Studio 实际产品未被验证。接下来,检查候选人Score的Note Splitter保存和其参考保存。

<a id="2026-11-29--所有ホストのレビュー済み拡張を候補へ引き継ぐ"></a>
## 2026-11-29 — 所有主持人审查的扩展将转移到候选人

固定1.4和候选人OSTFP两方的识别符合并,确认原名空间和版本,然后将审查的数据注册为候选人添加到两个SDK的API。候选人得分保持工作,并确认拒绝了前ZIP和候选人ZIP的旧标识符。接下来,再检查隔离分配。Studio 实际产品未被验证。

<a id="2026-11-29--固定54ホスト拡張の移行レビューと原本抽出"></a>
## 2026-11-29 — 固定 5.4 主持人扩展的过渡评论和原始提取

5.4 OSTFP 的标准转移拒绝与 Studio 类型的主机扩展,与目标生产通道相关的评论提取,ZIP 和文档的原始字母,提取超越上限的拒绝在 SDK 两者确认。已有 13 个 TypeScript 和 11 个 Python 已通过。主持人补充了依赖性确认程序。接下来,让拥有主持人具有原文和转会对象的明确身份证的转会判断交给SDK。

<a id="2026-11-29--ホスト拡張編集の配布検証とsdk使用例"></a>
## 2026-11-29 — 主机扩展编辑的分布验证和SDK使用例子

在新npm 轮的隔离安装中,确认了候选人Production主机扩展的注册、更换、删除和依赖文件的更新拒绝。包括公开计划的分配计划,经过一次性分配验证,`artifacts/sdk-distribution-e9Ok6D/verification.json` 其分配物、目录、候选人登记。添加了 TypeScript 和 Python 主机使用例子。例如,一个代码片段描述了与SDK对象考试相同的API。Studio 实际产品未被验证。接下来是从固定 5.4 到主机扩展的过渡,并安排了可以更新参考的条件,而不会失去扩展。

<a id="2026-11-29--候補productionのホスト拡張を登録削除"></a>
## 2026-11-29 — 注册和删除候选人Production的主机扩展

兩個SDK加入了候選Production的註冊和刪除。主持人没有扩展的Production初始注册,重复拒绝,删除后重新加载和Score字节保持验证。在公开计划的合适性测试中,还添加了关于Production的Expression DSP时拒绝更新的情况。接下来,以隔离分配物进行注册、更新、删除和依赖拒绝的确认。

<a id="2026-11-29--候補productionの既存ホスト拡張を限定更新"></a>
## 2026-11-29 — 候选人Production的现有主机扩展限制更新

并添加了一个API,仅取代了名称空间和版本所指定的现有扩展数据。保持得分参考,更新Manifest的Production黑客。依赖于黑客、嵌入式证据和保存的音频模型列车的配置需要评论。包括资产的候选人确认更新结果和旧Score状态文件一致,旧ZIP识别器拒绝。配件和Studio的产品未被验证。下面是依赖文件的拒绝和扩展的新注册或删除合同的验证。

<a id="2026-11-29--候補productionのホスト拡張を適合試験に組み込み"></a>
## 2026-11-29 — 加入候选人Production的主机扩展到合适的考试

候选人将返回固定 5.4 架构的点记录在继承书中,并组合了草案和候选人的差异审查。候选人合适考试,名称空间的格式测试,引用生产的Expression和DSP的黑客合并,以及SDK的原始阅读,反投影拒绝。新 NPM 轮子分离验证已通过。`artifacts/sdk-distribution-s0IMOn/verification.json` npm 轮子,候选人合适的日志和公开计划的 15 个计划的标识符重新结合。Studio 实际产品未被验证。接下来,我们将考虑更新候选人包的主机扩展的合同,而不会改变Score参考。

<a id="2026-11-29--候補productionのホスト拡張を読み取り可能に"></a>
## 2026-11-29 — 候选人可以阅读Production的主机扩展

候选人计划和SDK的读者都接受了同一固定5.4的Production主机扩展结构,并使其能够在名称空间和版本中获得。Score 更改时,除了现有有限保存之外,还对产生的参考更新和逆投影进行了审查。候选人的原始工作和Production成员一致,如果版本不同,未检测,限制保存拒绝在SDK两者确认。创建草案、候选方案,并在AJV确认同一扩展草案拒绝和候选人接受。接下来,将进行公开计划计划和隔离分配物组合的验证。

<a id="2026-11-29--候補productionのホスト拡張制約を再現"></a>
## 2026-11-29 — 候选人Production的主机扩展限制重新启动

在候选人OSTFP中添加了Studio类型的不透明的Production扩展,并将Manifest的文档黑客也更新到SDK的案例。候选人Reader拒绝了非空的主机扩展,并确认固定 5.4 API 可以获得原始插件和原始。通过了 13 个 TypeScript 构建和 11 个 Python。接下来,我们将同时修改候选人和Reader,并定义在阅读、保存和转换中允许的范围。

<a id="2026-11-29--候補ostfpのベロシティ編集事前検査"></a>
## 2026-11-29 — 候选人OSTFP的 velocity 编辑前检查

TypeScript 和 Python 的预先测试 API 添加了候选人Reader 指定。生产链的候选人返回了相同的ZIP识别,包装甲数据的候选人提前要求审查,并确认拒绝保存。通过了 13 个 TypeScript 构建和 11 个 Python 目标。配件和产品未被验证。下面是候选OSTFP的Production主机扩展的阅读路径。

<a id="2026-11-29--studio-scale-editor向け候補形式の受入条件"></a>
## 2026-11-29 — Studio Scale 编辑器的候选格式入学条件

产品模块的随机入学考试也扩展到候选人OSTFP。在同一公开的VST3建议中,比较单核心和OSTFP的Score比特,并确认竞争确认拒绝和Undo完全恢复。隔离连接到npm,匿名VST3进入产品指标字段的对抗案件中,旧版和候选版本的两条接收路径经过。产品适配器尚未确认。接下来,我们将通过具有公开IID的Studio制作模块和第三方主机进行入学考试。

<a id="2026-11-29--匿名vst3提案の候補ostfp受入試験"></a>
## 2026-11-29 — 匿名VST3提议的候选人OSTFP入学考试

在分布的CLI考试中,从匿名VST3获得的相同的Scale建议被证实为SDK候选OSTFP参考主机,并添加了Score比特一致性,竞争拒绝性,Undo之后的原始一致性验证的路径。`artifacts/sdk-distribution-P8Oao1` 隔离的npm和wheel运行,确认旧OSTFP和候选OSTFP的确认、重新阅读、Undo。CLI、OSTF Tools 和 Render 转型测试也经过,重新合并了 npm 和 wheel 的识别信息。在此分配过程中,我们忽略了斯基马测试。独立流程的Studio的section-tools-windows同步Scale Editor(SHA-256) `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`)也确认,公开的IID的照明返回了Tresult1。产品编辑确认需要具有公共界面的建筑。

<a id="2026-11-29--候補scaleの参照ホストと一括配布検証"></a>
## 2026-11-29 — 候选人Scale的参考主持人和一次性分配验证

延长限制的单一分配检查已完成。`artifacts/sdk-distribution-JGbywS/verification.json` 在隔离SDK的CLI、OSTF Tools、草案和候选方案进行了验证,并重新结合了成果和目录的识别。随后,两SDK的Scale参考主机添加了候选OSTFP的选择、阶段和确认。在13个TypeScript和11个Python的源测试中,Undo拒绝确认竞争和恢复ZIP原创。参考主机添加后重新分发验证和Studio产品未被验证。接下来将使用匿名VST3的候选人OSTFP的参考主机考试添加到分发验证。

<a id="2026-11-29--隔離インストール済みsdkで候補tools編集を検証"></a>
## 2026-11-29 — 隔离安装SDK的候选工具编辑验证

建立新的npm和wheel离线,`artifacts/sdk-distribution-5d7AeK` 安装在隔离前。指定已安装的SDK,直接运行OSTF Tools 测试,并通过 13 个 TypeScript 和 11 个 Python。包括候选人Scale的单一包装旅行和候选人Velocity的单一Clip、单一Comp输出。由于单次分配测试在CLI项目中超过了默认180秒,所以设置延长并单途重新运行。Studio ScaleEditor.cpp 的视图路径使用专门的界面,并继续对产品进行验证,包括公共适配器。

<a id="2026-11-29--候補coreostfpのscale-editor読み取りと保存"></a>
## 2026-11-29 — 候选人CoreOSTFP的Scale Editor阅读和保存

在两SDK中,我阅读了候选人Score的主机创建代码,并将相同的规模提议存储在单个Score和候选人OSTFP上。重新加载的Score字符一致,保持本地状态,确认了旧ZIP识别器拒绝。通过了 13 个 TypeScript 构建和目标测试,11 个 Python 测试。分布物和Studio Scale Editor的实用机尚未验证。接下来,我们将通过分布的SDK重新审查候选人的编辑路径。

<a id="2026-11-29--候補ostfpのcomp出力ベロシティ保存"></a>
## 2026-11-29 — 候选人OSTFP的Comp输出速度保存

两SDK的Comp输出存储API可处理候选OSTFP。包括生產的 5.4 來源的候選 ZIP 保存了所選擇的 Comp 出力筆記的速度,並確認重新閱讀後的值和範圍外的筆記拒絕。通过了 13 个 TypeScript 构建和目标测试,11 个 Python 测试。配件和产品未被验证。接下来的项目是候选人Core和OSTFP的Scale Editor阅读和保存路径。

<a id="2026-11-29--候補ostfpの複数clipベロシティ編集を一括保存"></a>
## 2026-11-29 — 提名OSTFP的多个Clip velocity编辑同时保存

兩個SDK一連保存API可指定候選人Reader。保存了两个不同的剪辑在一个候选人的ZIP,并验证了Score编辑结果,资产历史的比特保持,旧的ZIP识别器和第二个旧的编辑前值的单一拒绝。通过了 13 个 TypeScript 构建和目标测试,11 个 Python 测试。配件和Studio的产品未被验证。接下来的项目将确认Comp输出的候选保存与所有权关系和保存范围。
