<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-011.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-011.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-011.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-011.md)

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

[全部记录](PROGRESS.md) · 1001–1100

<a id="保存renderの再発行と未知拡張のレビューを区別"></a>
## 保存Render的重新发布与未知扩展的评论区分

重新发布的转移计划只有在成功的情况下写出,如果未知扩展的保留留留下,则要保留对象通道和原件的规格和SDK README添加。基于现有 Windows 两个Converter 测试的文档变更。CI 46258978642 在记录时未完成。

<a id="保存renderと未知のproduction拡張が併存する移行を検証"></a>
## 保存 Render 和未知的 Production 扩展相结合的转移验证

可重新发布的 5.4 输入添加了未知主机扩展的对比,并在重新发布后,两家转换器都要求production.json 的评论,并确保保持原始。Windows 受试者通过了考试。附加案例的隔离分配CI未确认。

<a id="保存renderのレビュー抽出を隔離配布で確認"></a>
## 保存 Render 的评论 通过隔离分配检查提取物

CI 46258573400 的 4 个工作都成功了。对象生产的完整字节提取和上写拒绝以隔离npm·wheel确认,后续评论对外Score拒绝与Windows实验区分。反映在公开政策和应对表中。接下来,候选人可以阅读的Production的未知扩展将与Render相结合的情况下进行过渡保留。

<a id="保存renderレビュー抽出の対象境界を確認"></a>
## 保存Render评论提取物的目标界限

随后提取保留的Production文件,指定相同的ZIP评论以外的分数,确保两者转换器返回SDK.UNRESOLVED_RESOURCE并不会产生输出。Windows 测试成功了。添加拒绝对抗的隔离分配未确认。

<a id="保存renderの抽出条件を適合資料へ反映"></a>
## 保存Render的提取条件反映在合适的文件中

保存的Render的重新发行未指定情况的诊断,Production原件的提取,出力上写拒绝的确认范围反映在转移草案和SDK应表。CI 46258573400 是在记录时运行。仅仅是由于文件变更而没有添加SDK运行。

<a id="保存renderのconverter移行手順を整備"></a>
## 保存Render的Converter转换程序

符合现有CLI测试和规格,从转移保留到Production提取、明确重新发行、候选人历史验证等,SDK README中列出。此外,还添加了从目标Render中识别身份验证的方法。文档变更没有新的CLI执行。

<a id="converterで保存renderの移行レビューを照合"></a>
## 在 Converter 中保存Render 的转换评论

固定 5.4 存储 Render 在转移保留时,两者都确认Converter 将 Production 原件提取出来并返回相同的诊断、通道、原 ZIP 和输出标识符。通过重新执行,拒绝了上文,并保留了前ZIP。Windows 测试已通过。隔离分配的额外案例未确认。

<a id="保存renderの移行レビューでproduction原本を抽出"></a>
## 保存Render的转换评论中提取Production原件

在固定 5.4 存储 Render 通常的转移保留的情况下,确认 SDK 将返回目标通道、诊断、原生和原 ZIP 的完整字符。如果提取的最高限度比原文少1位,则通过SDK.RESOURCE_LIMIT拒绝。Windows 测试已通过,隔离分配未确认。

<a id="stft窓係数の隔離配布結果を反映"></a>
## STFT 窗口因子隔离分配结果反映

CI 46258004416的Ubuntu 和 MacOS 的所有 4 个工作都经过了,并通过 SDK 的候选人插入确认了窗户连接和指数长的对比。保存Render的输入缺陷和黑客不一致被区分为后续的Windows实验。下面是从 5.4 转移计划需要保存 Render 审查时返回原文的路径。

<a id="保存renderのstft窓ハッシュ不一致を検証"></a>
## 保存Render的STFT窗口黑客不一致检查

保持相同的窗口资产和Manifest的束缚,保存Render的输入黑客只有不同的候选人,SDK在SDK.INVALID_MANIFEST拒绝。Windows 的音频模型考试已通过。目前的隔离分配尚未确认。

<a id="保存renderのstft窓入力欠落を検証"></a>
## 保存Render的STFT窗口输入缺陷检查

在候选人OSTFP保持正确的长度的窗户资产和Production连接,并确认,从Render的dataInputs中仅删除窗户的输入,两SDK都拒绝在SDK.INVALID_MANIFEST。Windows 的音频模型考试已通过。隔离分布和音频处理未确认。

<a id="stft素材窓のバイト形式と診断を仕様に追記"></a>
## STFT asset 将窗口的工作形式和诊断添加到规格

指数格式和长度,对属性生产的明确束缚,保存Render的数据输入所需的黑客。基于 Windows 验证的正常例子和两种诊断的文档变更。隔离分配CI 46258004416在记录时运行。接下来,用面具窗口资产的保存Render独立检查数据输入缺陷。

<a id="候補stft窓係数の束縛と長さを両sdkで検証"></a>
## 候选人STFT窗因子的束缚和长度通过SDK进行验证

FFT 尺寸 2 接收了有 2 个 Float64le 指数和 Render 输入的候选人,窗户资产通过单独的诊断拒绝了未解决的候选人和 1 个指数的候选人。Windows 音频模型测试在 SDK 中的两者都成功了。隔离分配和音频处理的执行未确认。

<a id="stftマスクの束縛条件を仕様に反映"></a>
## STFT面具的束縛條件反映在規格上

对于候选人OSTFP的STFT面具阅读,ZIP内部存在资产的情况下,也需要在所有制生产文件中明确的束缚。根据前两项SDK的对立,文件变更。以前的正常案例的CI 46257672564是两位OS原始成功,隔离分配在记录时进行。下面是STFT窗口因子资产时的明确束缚和比特数量相匹配。

<a id="候補stftマスクの明示束縛を検証"></a>
## 候选人STFT面具的清晰封锁检查

保持ZIP中的资产和黑客,仅取出Production的面具束缚的候选人,SDK在SDK.UNRESOLVED_RESOURCE中都被拒绝。Windows 中的音频模型考试已通过。新案例的隔离分配未确认。

<a id="正常な候補audio-modelの原本保持を両sdkで照合"></a>
## 正常候选人将音频模型的原始保留与SDK相结合

同一个候选人在TypeScript和Python中打开OSTFP,并确认了与前ZIP和明确连接的STFT面具资产的比特一致性。Windows 测试成功了。CI 46257331232 包括以前的拒绝对抗,两台操作系统的所有 4 个工作都成功了。新正常对抗的隔离分配未确认。

<a id="audio-model読込の検証範囲を対応表に反映"></a>
## 音频模型录制的验证范围反映在响应表中

草案和候选人的两SDK确认的拒绝案例以及TypeScript的候选人正常下载记录在SDK响应表中。CI 46257331232 成功地完成了两台操作系统的原始候选人考试,并在记录时进行隔离分配,包括额外的音频模型考试。接下来的分发结果,候选人正常形式的Python下载也将与同一输入相匹配。

<a id="audio-modelの旧入力を移行レビューで扱う条件を明記"></a>
## Audio Model 的旧输入在转换评论中处理的条件明确

集成窗口和资产ID、准备和未解决ID的矛盾,反映在兼容性文件中处理旧ZIP和Production文件保持的政策。隔离分配审计机构确认选择了对象的两项SDK测试。CI 46257331232 在记录时正在运行。此时此刻的修改仅限于文件。

<a id="候補ostfpのaudio-model読込を草案の診断と照合"></a>
## 候选人OSTFP的音频模型阅读与草案的诊断

创建了合并候选版的Score和Production版本的Hash的对比。整合窗口和资产ID的合记、准备和未解决的对象的合记,SDK两人同草案同诊断拒绝。Windows 的音频模型考试已通过。隔离分布和音频处理未确认。

<a id="audio-modelのスキーマ対照を両sdkの読込で確認"></a>
## Audio Model 的 屏幕对比 通过 SDK 的下载

嵌入式STFT窗口和资产 ID的附加,以及准备编辑计划和未解决ID的附加,同一草案OSTFP输入添加了两SDK拒绝的回归测试。Windows 的音频模型测试成功。候选版Reader的相同输入、隔离分配和处理引擎的运行,这一次未确认。

<a id="audio-modelのeditplan状態の構造差分を対照"></a>
## 对抗 Audio Model 的 EditPlan 状态结构差异

固定 5.4 计划允许的准备和未解决 ID 附加了被拒绝的返回考试,以候选人的本地和公开预定 ID。已确认准备的正常形状和未解决ID的Unresolved存储形状。Windows TypeScript 候选人合格考试成功。Python、隔离分配和Audio Model 目前尚未推出。

<a id="stft窓参照の54と候補の構造差分を実測"></a>
## STFT 窗口参见 5.4 和候选人的结构差异

已确认,集成窗口和资产 ID 的合并将被拒绝在固定 5.4 计划中,而 6.0 候选人的本地和预定公开 ID 则将被拒绝。候选人的内置窗口(没有资产ID)和资产窗口的正常对比也经过了。在Windows中,TypeScript候选人合格考试成功。Python、隔离分配和实用处理目前尚未实施。

<a id="固定54と60候補の構造差分を整理"></a>
## 固定 5.4 和 6.0 候选人的结构差异

将转型图书的JSON Pointer与候选方案相结合,并将六系统的结构差异和转型影响添加到图书文件中。當地的候選繼承評論和TypeScript側的候選合格考試成功。Python 和隔离分配不再运行。接下来,根据候选人的限制需要审查的音频模型输入与固定版本的对比进行检查。

<a id="公開予定スキーマと現行規範資料の一致を再確認"></a>
## 公开计划和现行规则文件一致性重新确认

7616c36 创建了候选配置,确认了 16 个带文件的合并、 15 个架构的离线编辑和同包标准材料的工作树的比特一致性。加入了公开政策的重建程序。没有公开的URL。接下来,具体的分类变更和公开计划的继承关系。

<a id="履歴退避と原本復元の隔離配布結果を記録"></a>
## 记录历史脱离和原始恢复的隔离分配结果

CI 46256197194的Ubuntu 和 macOS 的所有 4 个工作都成功了。随机补充的候选人从原始恢复和Windows确认的当前状态的5.4投影分为相应表。正式发布的标准本文、身份证确认和剩余SDK合同的验证将继续进行。

<a id="退避済み補足文書が現在状態の54投影に出ないことを確認"></a>
## 确保已避免的补充文件未出现在当前状态的 5.4 投影

从候选人投影现状到5.4 ,退出文件和原始ZIP不包括在输出中,除外的历史ID将返回结果。Windows 设计方案符合性测试以 0 结束代码完成。添加的投影对抗隔离分配未确认。

<a id="候補の履歴復元と現在状態の投影の扱いを明記"></a>
## 候选人的历史恢复和现状投影处理

随机补充文件的明确避免,可以追踪转换为候选人,元ZIP恢复,现状的5.4投影。除了Windows SDK的实验测试外,Ubuntu的隔离分布CI 46256197194通过了。macOS 隔离分配在记录时运行。接下来的两个SDK直接检查,目前状态的投影中避免的会员不混合。

<a id="任意補足文書の退避でパスの大文字小文字を検証"></a>
## 避免随意补充文件,检查路径的大字母小字母

通过与 Manifest 不同的大字母小字母的路径,并添加了两SDK 拒绝的回归案例 SDK.INVALID_ARGUMENT。包括完全一致的指定候选人转移和原始恢复,Windows的草案方案符合性考试以结束代码0完成。包括此案的隔离分配CI未确认。

<a id="任意補足文書の候補移行復元を手順化"></a>
## 随意补充文件的候选人转移和恢复程序

与现有 Converter 兼容性测试相匹配,从过渡计划转换为 6.0 候选人,并将 5.4 原始的完整恢复添加到 SDK README。明示通道、未使用的输出先、恢复时的标识符。由于文件变更,没有进行新的执行考试。包括额外的API返回,CI 46256197194在记录时正在运行。

<a id="未対応の任意補足文書を候補の履歴から復元"></a>
## 未回应的随意补充文件从候选人历史恢复

不符合和任何补充文件被明确指定的排除,转换为候选人,在候选人中文件不活跃,并在历史恢复中确认原来的5.4 ZIP完全一致。Windows 设计方案符合性测试以 0 结束代码完成。隔离分配CI的额外案例未确认。

<a id="dsp補足文書のハッシュ検証が両osの隔離配布で通過"></a>
## DSP补充文件的黑客验证通过了两台OS的隔离分配

在 CI 46255726775 的Ubuntu MacOS中,原住民候选人考试和隔离分配考试的所有四个工作都成功了。哈什拒绝以隔离分配的候选人合适确认。SDK 符合表和状态更新。接下來,不符合的任意文件被退出歷史的候選人行程和明確選擇所需條件。

<a id="dsp補足文書の隔離配布と製品非依存の検証範囲"></a>
## DSP补充文件的隔离分配和产品不依赖的验证范围

在 CI 46255458309 中,Ubuntu 和 macOS 的隔离分布和原始测试经过,并在分布版中确认了附加文件的流程。添加了黑客拒绝的CI 46255726775通过了两个OS的原始测试,隔离分配在记录时进行。SDK 答表包含在独立考试中获得的证据的组成。

<a id="補足文書の対応範囲を適合台帳から参照可能にした"></a>
## 补充文件的应对范围可从适当的图书馆查看。

从Manifest分类链接到随意补充文件的标准草案,并反映了DSP补充文件的保留和黑客不一致的SDK的实质性对应表。在合适的记录检查中,确认了19个分类和固定89个文件。没有额外的SDK运行。CI 46255726775是Ubuntu原始成功的,其余3个工作是在记录时运行。

<a id="dsp補足文書の適合条件を規範草案へ反映"></a>
## DSP补充文件的符合条件反映在规则草案中

候选人Reader在将这篇文章解释为JSON之前,补充说,他们将完成的完整工作与Manifest的SHA-256相匹配。逆投影表确定了目前应有的随意补充文件的家庭和版本。基于以前的Windows试验的文档变更,新的执行试验未进行。

<a id="dsp補足文書の完全バイト照合に拒否ケースを追加"></a>
## 添加 DSP 补充文档的完整字符合并拒绝案例

添加了补充文件的JSON只改编,并添加了旧SHA-256的Manifest保存的输入。结构性有效的声明也确认,两SDK将返回SDK.INVALID_MANIFEST。此前的旅行测试在CI 46255458309的Ubuntu MacOS本地工作和Ubuntu分发工作中取得了成功,而macOS分发工作正在记录时进行。添加拒绝案例的隔离分配结果未确认。

<a id="任意のdsp補足文書の逆投影を両sdkで照合"></a>
## 将任何 DSP 补充文件的逆投影与 SDK 相结合

固定 5.4 案例04 ,候选人编辑后, 5.4 投影后,补充文件的 Manifest 宣言和完整的字符相匹配,Python 方面也确认了。ZIP 的 SHA-256 与 TypeScript 相匹配。Windows 的所有候选合格考试都以 0 结束代码完成。隔离分配CI的额外案例未确认。

<a id="候補ostfpから54への投影条件を役割別に記録"></a>
## 候选人从OSTFP到5.4的投影条件分别记录

TypeScript 和 Python 的逆投影执行、候选匹配测试、转换合同,并在后文章中添加了每个文件的输出版本和例外。保存Render、预备会议、证据的单独返回、旧输出未包含的历史区别。仅因文件变更而进行考试未进行。接下来将随意补充文件的完整工作保留作为候选人返回的验证点。

<a id="候補スキーマの識別子と文書版を対応付け"></a>
## 答应候选人斯基马的身份证和文档版本

合适性和版管理的本文添加了候选人URI的组成方式和Core、OSTFP、六个同包文件角色的响应表。创建了候选人版的公开配置,并确认了16个记录文件的识别和15个图表的离线编辑。SDK 没有区别。接下来的 5.4 的投影可用性与文件的角色相匹配。

<a id="配布監査の記録を再照合"></a>
## 重新审查分布记录

将 Windows 的隔离分布结果连接到Commit ecbe0fe,并重新验证了npm、wheel、CLI 会话记录的黑客。Ubuntu 和 MacOS 成功地在 CI 46254744555 中验证和上传成果,并通过公开 API 确认成果 ID 和 ZIP 的 SHA-256。由于无法从下载URL中获取ZIP,所以CI以外的字符连接尚未确认。接下来,我们将确认候选人计划的标识符和规则本文的响应。

<a id="有限visit時間比較の仕様判断を記録"></a>
## 有限Visit时间比较规格评论记录

整個計劃的時間軸、Visit順序、Section順序和Score duration的無限界限反映在6.0決定記錄中。Windows 隔离npm 轮子中确认的行为描述的变化,SDK 运行时间没有变化。在修正委员会80073b9的GitHub Actions 46254744555中,Ubuntu MacOS的原始候选人测试和隔离分配工作分别成功。上载结果的独立重新审查未进行。在正式发布的方向上,继续确认候选斯基马识别和合适性记录的响应。

<a id="配布ciの候補score時間比較を修正"></a>
## 分布CI的候选人Score时间比较修正

Ubuntu 和 MacOS 的隔离分布 CI 失败在 Windows 审查中重复。该草案修正了6.0.0的拒绝预期,并添加了未回应的6.1.0的拒绝。在Windows中使用TypeScript和Python的整个草案图表审查以0结束代码完成。接下来,修正委员会的Ubuntu、macOS分布CI和结果查看。

<a id="有限visit時間比較の隔離配布監査"></a>
## 有限Visit时间比较隔离分配审计

在 Windows x64 中, ecbe0fe 已在 npm 包和 Python 轮子上构建,并在新隔离站上安装。sdk-distribution-kj8I4w 以 0 结束代码完成,从 duration 忽略、逆顺序Section、前Visit 的外套、两端的范围之外的拒绝、严格的十进度比较确认。最近的更改在OS上未进行验证。接下来,将符合候选人规格发布判决所需的验证点和现有CI证据。

<a id="有限visit時間比較の先行visitオフセット"></a>
## 有限Visit 时间比较 预览Visit Offset

480 Tick 的预先Visit 放置在序列后面,并确保按照规定的播放顺序解决后续Visit 范围。在 Windows 已建造的 TypeScript 和 Python 源,从 720 到 1440 相比,并确认了拒绝在开始前和结束。更新了隔离分配的回报案例。隔离分配的结果尚未确认。

<a id="並べ替えた有限visitの区間をまたぐ時間比較"></a>
## 排序的有限Visit区的时间比较

從後的Section 轉向前的Section 創建Visit,並在不同速度界限的部分範圍內檢查了嚴格時間。在Windows上,TypeScript构建的输出和Python源只接受0.60秒,并拒绝0.599999999999秒。同样的对比被添加到隔离分配审计。隔离环境的结果未确定。接下来的Visit的长度将被添加到前期Offset的情况。

<a id="有限visitの厳密時間比較でscoreのduration省略に対応"></a>
## 有限Visit的严格时间比较,以应对Score的 duration错过

明确比较API在忽视时使用有限Visit的源范围。在Windows上建立了TypeScript,并在SDK上验证了0.96秒的声明,稍微短的上限,明确的null和Visit终端以下。隔离分配审查中添加了错误案例。分配CI的执行结果未得到确认。接下来,我们将对多个源区进行比较。

<a id="sdkの製品非依存方針を現行資料に反映"></a>
## SDK的产品不依赖政策反映在现行文件中

从开发计划和状态记录中取出产品独特的集成目标和测试项目,以独立主机和工具相互操作为目标。音层添加、笔记分割、速度变更作为共同操作,并将描述和测试名称列入操作名称。搜索现有实施和公开合同,并确认已删除的产品专用API适配器没有留在现行路线上。过去的进展记录和固定 5.4 文件将被视为历史。执行时间没有变化。接下来是有限Visit的时间限制比较,检查候选人Score的任何领域的处理。

<a id="候補60の有限visitに厳密十進時間比較を適用"></a>
## 适用于候选人6.0的有限Visit严格十次时间比较

明确的时间限制比较API,除了传统的5.4和草案,接受候选人的6.0.0分。在Windows上重建TypeScript,并确认候选人960 Tick和62.5 BPM的0.96秒只是接受,0.95999999999999999999秒拒绝。隔离分配审计中添加相同的对比。规格的假设、存储形式、现有提供的电缆规则不会改变。正式发行的判断依据统一为产品不依赖的合适证据。

<a id="visit再生前提の照会に有効な演奏ロールを追加"></a>
## 添加有效的演奏角色到 Visit 播放前提的视图

TypeScript 和 Python 以 Visit Part、Source Tick 的 PlayingRole 和 Track 的默认值顺序解决,并返回值和源。使用相同的路线照相同的部分替换验证,固定笔记门保持传统。5.4 OSTFP 候选人和逆投影的角色交换,不同Visit 的相同源时的角色,半开端的Track 默认值相匹配。在Windows中,候选人合适的脚本、TypeScript 构建和音频模型回归成功。隔离分配的CI结果未确认。

<a id="ostfp移行前後でvisitの再生前提を照合"></a>
## OSTFP 转移后,维西特的重建前提

5.4 原始、6.0 候选人和 5.4 逆投影,确认了固定部分的 Notes 以 320 Tick 发音,并在 Visit 终端 480 Tick 结束。下一个开放部分要求外部实现,不会返回固定笔记门。在Windows的候选匹配脚本中,TypeScript和Python都通过了。输出是预照,没有音频雷达。

<a id="ostfp往復で有限visit共有素材productionのscore-pinを照合"></a>
## OSTFP 旅行中有限Visit、共享资产、Production 的Score pin 接收

有限Visit 和明确角色交换的Score 通过 Production、Expression、Core 和 Expression 共享资产的 OSTFP 进行验证。5.4 从 OSTFP 提议和候选人之后,投影到 5.4 ,并将路径、部分资产 束縛、生产的Score 哈什合并。原始 5.4 ZIP 從歷史中恢復了全位,兩個 SDK 的投影包 SHA-256 相同。Windows的候选匹配脚本成功。隔离分配CI的额外案例未确认。

<a id="候補core移行で有限visitのpartを完全バイト保持"></a>
## 候选人Core转移有限Visit的部分保持完整工作

5.4的对比得分草案,候选人转到6.0和5.4投影。将访问列入顺序逆行,包括相同的Track的明确方向替换和空序列。在Windows接受了候选方案,确认了TypeScript和Python的候选字符一致性,两SDK路径一致性以及5.4投影与原字符的完整一致性。执行是符合候选人脚本的源SDK路线。额外的案例也适用于分配CI。接下来,与资产和生产相关的候选人OSTFP 相同条件。

<a id="有限performance-planの隔離validatorを3環境で確認"></a>
## 有限Performance Plan的隔离Validator在3个环境中验证

清晰的7bb5583的Windows审计 sdk-distribution-L2cwBh和CI 46252021493的Ubuntu macOS分布,注册npm轮子输入返回了5.4个单点和候选OSTFP的计划相同的价值,拒绝了缺乏的计划。CI 已下载 2 件结果,并重新验证分布 ZIP 的 SHA-256、执行命令、内包文件和 CLI 成功记录。Windows 的此审查没有插入方案。接下来,在世代间的过渡中,我们将检查维持计划的实现条件和参考范围。

<a id="隔離npmwheelの有限計画validator試験を追加"></a>
## 隔离npm、wheel的有限计划Validator考试添加

在分布的CLI审查中,对 5.4 个单点和 6.0 个候选人OSTFP 的有限计划的固定预期符合,并检查不存在的计划的 JSON 诊断和终止代码。固定计划和输入,使用npm 轮的注册运行输入。JS 结构和差异测试。隔离分配审查的结果将下次记录。

<a id="有限performance-planのvalidator-cliを追加"></a>
## 添加有限性能计划的Validator CLI

将 --performance-plan PLAN_ID 添加到 TypeScript 和 Python 的 CLI。重复使用现有版本识别和Score、OSTFP的计划验证,成功时将区域与部分,失败时将JSON诊断返回。在 Windows 中,候选人单一和候选人OSTFP 都用 CLI 进行测试,全输出均一致,缺席计划在全部组合中完成1、SDK.INVALID_STRUCTURE。同一候选人OSTFP的成功案例加入了CI候选人。正常的Validator路径仍然存在。

<a id="準備済みセッションの再束縛でvisit-part変更を拒否"></a>
## 已准备的会议重新连接,拒绝更改Visit Part

TypeScript 和 Python 将区域添加到默认实现方式与 Visit 的部分声明进行比较。保持演奏时间的状态下将开放变成沉默的候选人拒绝,只有计划名称变更的候选人可以接受。在 Windows 中与 TypeScript 构建共享输入拒绝案例、Python 拒绝和允许案例。候选人CI也添加了对党变更的反对意见。现有存储格式不会改变。

<a id="typescriptpythonの有限経路でtrack-partを検証"></a>
## 在 TypeScript 和 Python 的有限路径中验证 Track Part

使用单个Score和验证的OSTFP路线API,测试和投影Visit Part的实现方式、相同Track的角色以及与源区交叉的替代点。放弃和保持空序列,拒绝重复相关Track的playingRole。在Windows上编写TypeScript,并确认相同的候选人的Part输出与Python相匹配,两者都拒绝在区域外更换。加入了与 C++ 的共同CI 联系。再生是另一个项目。

<a id="typescriptpythonの検証済みostfpから有限計画を取得"></a>
## 通过 TypeScript 和 Python 验证 OSTFP 获得有限计划

在现有OSTFP测试结果中添加了有限计划阅读方法。使用单一路径相同的处理,从验证的Score到Title等编辑或创建会议后获得区域。在 Windows 中,TypeScript 构建和两种语言的单一候选OSTFP 会议之间的区域连接成功。与候选人CI相同的比较。部分的意义测试是下一个项目。

<a id="typescriptpythonで単体scoreの有限経路を取得"></a>
## 使用 TypeScript 和 Python 获得单个Score 的有限路径

通过 ID 获得单核心计划,并添加了默认实现方式、Visit 开始位置和全区间返回的公开 API。共享会议验证和区域处理,保持现有会议输入和安卡。在 Windows 中编译 TypeScript 并确保相同候选人Score 的单语投影和会议投影一致。Python 的终端生命周期测试也成功了。部分的验证和OSTFP的直接入口是下一个项目。

<a id="rustのostfp読み取りから有限計画を直接参照"></a>
## 从 Rust 的OSTFP 阅读直接查看有限计划

未复制已验证的OSTFP的Score byte,并添加了获取计划、区域、部分的输入。与Manifest的Score版本相匹配,以单个Score API相同的处理进行投影。添加对比,可以只一次更换相同的playingRole,在逆序的两个区域之间旋转。Windows Rust 1.85.1 通常有 19 個,共 1 個候選人成功。此前的CI 46250741858的Ubuntu MacOS候选人也成功了。

<a id="rustのvisitロール照合で重複と重複区間を拒否"></a>
## Rust的Visit 角色相反拒绝重复和重复区域

固定 5.4 COMPLETE_MANUAL 的同一跟踪的playingRole 不重复规则,开始相关跟踪的角色,检查按点顺序,拒绝重复ID。而不是每次访问查看全部方向,请在Track 单元中重新使用指数,并查找与源区交叉的范围。同一方向与多个源区交叉,则将替代点视为一个。Windows Rust 1.85.1 通常有 19 個和 1 個候選人相互運作成功。

<a id="共通候補ostfpでrustのvisit-part投影を照合"></a>
## 共通候选人OSTFP对Rust的Visit Part投影

TypeScript 所产生的共同候选人OSTFP 添加了Visit 取代相同 Track 的 playingRole,并在 Direct 终止和启动界限中无交叉的空白替代Visit。Rust 将实现方式和角色交换返回顺序,区域路径将继续与准备的会议一致。Windows Rust 1.85.1 通常有 19 个和 1 个相互操作成功。C++ 侧的共通输入的新案例等待 CI。

<a id="rustの単体score経路でvisit-partとロール置換を検査"></a>
## 在Rust的单个Score路径中检查Visit Part和角色交换

路径的实现方式,随机的角色,替代的错过和空序列返回。确认相同的Track有效的playingRole和半开源区之间的交叉,拒绝未解决的Track、竞争的替代漏洞、区域外的替代。由于固定 5.4 分布的现有例子没有发现有限计划,因此创建了 5.4 格式的对比输入。Windows Rust 1.85.1 通常有 19 個和 1 個候選人互動成功。播放和音频处理不适用。

<a id="rustで単体scoreの有限performance-planを取得"></a>
## 在Rust中获得单个Score的有限Performance Plan

指定計劃ID,並添加了預定實現方式、Visit順序和整個區域之間的開始位置及長度獲得的閱讀專門API。使用已准备的会议相同的区域验证,保持现有API。Windows Rust 1.85.1 通常有 18 件和 1 件的额外,完全符合从 TypeScript 创建的候选人OSTFP 提取的 Score 计划和会议路径。部分设置和重建是无目的的。接下来,将单个 5.4 输入的合适范围匹配。

<a id="githubの候補配布成果物を取得して再検証"></a>
## 获取 GitHub 候选人分发结果并重新审查

CI 46249954906 的Ubuntu MacOS 成果。符合 GitHub API 的 ZIP SHA-256 ,在部署后,npm 轮子、候选方案、标准文件、审计记录和旅行测试输入已经过验证。兩個檢查開始和結束都符合20c7de8的清潔工作樹。将 Visit 全区间使用例添加到 API 参考中,并在 Windows 中重建 TypeScript 后,确认了与 Python 相同的区域输出。第一次本地验证使用旧的dist 失败。正式发行和未回应的区域仍然存在。

<a id="ci成果物を期待するソースコミットに照合"></a>
## CI 期待成果的源委员会

在结果验证器中添加了 --source-commit。在 CI 中,审计的开始和结束是清晰的,如果两个委员会与执行委员会一致,则进行审计。在本地的Windows审计结果中,我们接受了记录的命令,拒绝了不同的命令,并确认已经存在的 --scope 接口也通过了。以前的CI 46249954906在确认时正在进行中,远程结果的下载处理未进行。

<a id="配布ciの候補証拠を再検証可能な形で保存"></a>
## 分布CI的候选人证据以可重新验证的形式保存

每個成功的OS分布工作中加入了14天的執行成果。对象包括隔离考试的npm、wheel、目录、草案和候选计划、审计日志、固定旅行考试输入。安装前和现金不适用。从 Windows 的清洁审计结果中,我们只提取了相同的集合,并确保与 SDK 兼容范围的验证器成功。在 GitHub 上传和下载后重新联系,可以通过以下CI查看。

<a id="クリーンなwindows候補配布の全監査を完了"></a>
## 清洁的Windows候选人分配的全部审查完成

在Windows x64的Node 24.19.0、Python 3.13.9、TypeScript 5.9.3 和setuptools 77.0.3 中, e225cdf 的清晰开始和结束记录。sdk-distribution-wlL0vm 隔离npm 轮子,候选人合适记录,公开候选人 15 计划,重生目录,重新发送和存储旅行验证。结果物检测器以SDK响应范围重新运行。此前的CI 46249293989成功了Ubuntu、macOS候选人和分发的4个工作。正式发行和未验证的区域仍然存在。

<a id="候補配布の生成元照合を仕様資料に反映"></a>
## 候选人分配的产源照在具体资料中反映

候选生成时的原典照合、历史成果的重新验证、发行前的回应工作照合在分销目录的文件中列出。在合适的图书中,确认了19系列、固定文件89件参见。CI 46249293989 在确认时正在运行。接下来,在文档更新后清洁的工作树,执行Windows隔离分布审查,包括候选人计划。

<a id="配布候補の規範資料を生成元のチェックアウトと照合"></a>
## 分配候选人的标准文件与生成者的检查出

在候选分配审查中收集的标准资料,将改正后生成元文件与完整的字符进行比较。传统的历史成果验证保持与同包目录相匹配。當地接受正常的候選人配置,改變標準資料,更新目錄的黑客也確認,生產元合拒絕。这个对比被添加到候选分配考试中。实际发行先和正式识别是不同的项目。

<a id="公開候補の再生成と目録外ファイル拒否をciに組み込み"></a>
## 将公开候选人的重生和非目录文件拒绝纳入CI

创建了两个独立的输出目录的候选人公开配置,目录和记录22个文件的比特匹配,并确认了15个图表的离线编辑。在候选人、继承、标准资料和路线的四个地方确认了额外文件拒绝,并将相同的对比纳入分配审计中。目录v2使用整个集体测试,旧目录保持传统的测试。在分布CI的额外案例执行结果未确认。

<a id="公開候補スキーマ配置の未収録ファイルを拒否"></a>
## 拒绝公开候选人计划配置未记录的文件

在本地播放了 v2 目录的公开候选人,在非线编译了 15 个图表,固定 5.4 文件 89 件和 19 系列的参照。验证器除了标准文件之外,还将与配置路线、候选方案和继承方案的真实文件集合标记相匹配。确认接受正常配置,并拒绝将未注册文件添加到路线、候选人和继承人的各个位置。正式身份证和发行前的联系将留下。

<a id="隔離配布sdkで分散セッションの再配送と監査ログを確認"></a>
## 通过隔离分配SDK重新发送分散会议和审计记录

CI 46248605108 通过了 Ubuntu 和 macOS 的分布评估和候选工作。在公开政策中列出了分配审计程序,包括重发考试和独立记录的合并。Windows 的本地审计 sdk-distribution-IlcXsk 也成功了 TypeScript 5.9.3 构建、隔离npm 轮子运行、重新传输日志和分配品识别器的合并。在此执行中,没有使用图表输入,并且由于审查中有文档更新,不允许属于单一清洁的任务。不包括实时网络或时间同期考试。接下来,将分布对象环境中的再生性和公开计划的残留条件相匹配。

<a id="分散セッションの再配送結果を配布監査ログに束縛"></a>
## 分散会议的重新发送结果将被分散审计记录绑在分散审计记录中

隔离SDK的审查将重新发送结果输出到独立的JSON日志,结果物验证器确认与长度、SHA-256、审查报告内容一致。旧报告通过传统的测试路径进行处理。在本地合成成果中确认了旧形式和正常日志的接受、报告不一致、日志变更、识别信息缺乏的拒绝。完整的隔离分配审计由CI跟踪。

<a id="分散セッションの順序逆転と再配送を照合"></a>
## 分散会议顺序转换和重新交付

在独立的测试主机中,请在开始之前交付停止,并确保Python没有保存状态而拒绝。经过顺序接收启动和停止后,TypeScript重新启动了相同的SQLite,并同意时钟安卡、事件原件和延迟启动的重新发送不会有更改。Windows Node 24.19.0、现有的TypeScript构建和Python源的审计脚本成功。实际网络和时钟同步时间不受考试对象。在隔离分配物的同样的考试等待CI。

<a id="分散セッションの候補適合証拠を台帳に登録"></a>
## 分散会议候选人合适证据登记簿

现有固定0.7 历史和 SQLite 记录中,添加了逆顺Section 路径的 4 种语言合并、后续区变更的重新连接拒绝、Rust 的终端、重复、总演奏长的验证点。node tools/check_conformance_inventory.mjs 运行,并确认了 19 系列和 89 个固定文件的参考。此测试不适用于SDK。公开名称空间和版本连接仍然是候选人,独立主机的时钟和交付界限沿着恢复的执行证据仍然存在。

<a id="後続区間の変更を拒否する再束縛契約を記録"></a>
## 记录后续区间变更拒绝的重新绑定合同

在 CI 46247998990 的Ubuntu MacOS 候选人工作中,TypeScript 和 Python 拒绝只在后续区域内移动 1 Tick。确认代码,从草案转向候选人和生成候选人的保存和合并通过相同的比较反映在标准草案和应对表。这一次没有代码更改。接下来,我们将检查会议的有限路线以外的候选人公开要求。

<a id="逆順section経路を固定期待値で照合"></a>
## 顺序Section路径以固定预期值相匹配

CI 46247897903 确认了Ubuntu MacOS候选人的成功。对于同一输入,TypeScript、Python、C++的所有区域都一致,Rust也满足了开始Tick和长度的固定预期值。3 语言比较也添加了相同的固定预期值,以便在所有实施中能够检测到相同错误结果的情况。仅在后续区域移动的重新绑定测试CI 46247998990正在确认时进行。检查了JSON的差异和状态。

<a id="visitの後続区間だけを移動した候補の再束縛を拒否"></a>
## 仅移动后续区的访问者拒绝重新绑定候选人

CI 46247748415的Ubuntu macOS候选人工作中确认了TypeScript、Python、C++的全区域一致性。额外的考试将保持源点,每个Visit开始点,播放长度,并将后续区域之间的源点位置转移到1点。TypeScript 和 Python 在重新连接时返回 SDK.UNSUPPORTED_FORMAT。结构和差异已被检查。附加案例和Rust全区之间的最终CI结果未确认。

<a id="rustで準備済みvisitの全区間を取得"></a>
## Rust 已准备好,Visit 的所有区域

设立了额外的API,以便在候选人OSTFP的准备路线中获得整个区域。保持现有路径型和API,验证是共同的。在逆顺序Section的共用测试输入中,将三区之间的Source・Performance开始Tick与长度相匹配。差距已测试,Rust运行等待CI。

<a id="有限visitの全区間をセッション検証から取得"></a>
## 從會議檢查中獲得有限Visit的所有區域

TypeScript 和 Python 的验证结果中,添加了源、性能开始Tick 和长度。候选人在重新绑定时要求不仅领先位置,而且整个区域均相同。保持现有 anchor 和 wire 格式。在逆顺序Section的共入中,将C++与CI的全区间接添加到CI。结构和差异已检查,执行等待CI。下面是Rust的整个区域投影。

<a id="有限visitのtimeline終端対照がubuntumacosで通過"></a>
## 有限Visit的Timeline终端对比通过Ubuntu、macOS

在16971e1的CI 46247527801中,TypeScript和Python公开API考试的终端一致与1 Tick超越,以及Rust候选考试的终端对比、零和总播放长度超越的步骤的成功在两台OS中确认。在确认时,C++候选人和分配审查正在进行中。接下来的项目将多个Section区间投影与语言相结合。

<a id="有限visitの候補ciに固定54資料の展開を追加"></a>
## 有限Visit的候选人CI添加了固定5.4文件部署

CI 46247346906的Ubuntu MacOS候选人工作中,终端测试过程失败。在 Ubuntu 记录中,使用公开会议测试的固定 5.4 的 10-generative-portable-project.ostfp 尚未部署,并且没有到达测试本体。候选人修正了CI运行现有bootstrap_baseline.py,然后进行测试。差异已检查。接下来,在修正后,CI 查看 TypeScript、Python 和 Rust 的运行结果。

<a id="有限visitの境界規則を移行草案に明記"></a>
## 限制Visit的边界规则 转移草案

候选人SDK处理的半开放间隔、终端一致性、宣言终端忽视和参见顺序在转型草案中列出。Rust的对比案例添加了duration的明确null,总演员的超越声明表明Timeline终端的超越和不可隐藏的输入。差异已检查。CI 46247346906在确认时正在进行中,Rust 案例的运行等待下一个CI。

<a id="timeline終端の公開api試験を候補ciで実行する設定を追加"></a>
## Timeline 终端的公开 API 考试与候选人 CI 进行的设置添加

CI 46247008673的Ubuntu macOS候选人工作成功了逆行Visit 部分的共同输入。添加终端对比的TypeScript和Python测试不包括在常规分布审计所选择的测试名称中,因此候选人CI添加了执行程序。步骤选择各语言的公开会议API的适当测试。查看 JSON 的差异和状态。新程序的执行结果等待了CI。

<a id="有限visitのtimeline終端対照を追加"></a>
## 添加有限Visit的Timeline终端对比

TypeScript 和 Python 的公開會議創建 API 試用 SDK.INVALID_STRUCTURE 如果接收與終端 3840 相匹配,並且 1 Tick 超過。Rust 的候选人会议连接也连接到符合终端30的现有Section路线和1 Tick 超越的直接范围。C++ 有相同的现有候选人CI案例。JS 定义与差异。行程等待。

<a id="有限visitのソース終端を4言語で統一"></a>
## 将有限Visit的源端集成到四种语言中

在 CI 46246922749 中,Ubuntu MacOS的候选人成功工作,并确认了三种语言的Visit 启动位置。这一次,与现有C++测试相结合,我们将拒绝通过TypeScript、Python和Rust宣布超越Timeline终端的源区解决。与终端相匹配的半开放间隔是允许的,而在延长时,不估计额外的终端。差距已检查,执行验证等待CI。接下来是终端一致和1 Tick超越的共同对比考试。

<a id="逆順のvisitとsectionを共通適合入力に追加"></a>
## 将逆序的Visit和Section添加到合适输入中

CI 46246788664 确认了Ubuntu MacOS候选人的成功。包括 C++ 的空序列、忽略和结构诊断的修正。在接下来的共通输入中,Visit的列表将其顺序转换为顺序,并将前Visit分为逆时系列的两个部分。保持前Visit的先驱源Tick 480和下一个游戏开始Tick 480,并检测将序列和源时序列分裂的实施。结构和差异检查进行。通过更新输入的运行,CI等待。

<a id="有限visitの開始位置を3言語でci照合"></a>
## 有限Visit的初始位置为3种语言。

从同一播放路径的草案和候选OSTFP,使用TypeScript和Python的会议验证和C++ Score概述来匹配Visit顺序和每个Source・Performance开始Tick。比较目标是Visit的开始位置。所有区域,Part和Rust的相同投影都是不同的项目。差距已检查,执行等待。

<a id="有限visitのci診断期待値を修正"></a>
## 有限Visit的CI诊断预期调整

CI 46246612599的Ubuntu MacOS候选人工作失败。在 Ubuntu 登录中,我正确拒绝在范围之外更换角色,并确认返回 SDK.INVALID_STRUCTURE。由于 CI 等待 SDK.UNRESOLVED_RESOURCE,因此将违反时间条件的替代、Section 重复和Timeline 终端过渡的 3 件分类为结构违规。未知Track期待参考未解决。下面是修正委员会的候选人CI和同一输入的语言之间的联系。

<a id="有限visitの空の置換先をci照合対象に追加"></a>
## 限制Visit的空位替换点添加到CI照对象

对于相同的跟踪,在第一个Visit中指定有效的替代点,而在未与现有角色交叉的下一个Visit中显示空序列。在另一个fixture 中,将关闭密钥。C++ README 添加公开顺序和忽视时处理。3651609的CI 46246612599在确认时正在运行。此时此刻,我等待的检查。接下来,将语言之间有限播放路径的相同输入合并。

<a id="cで有限visitのpart設定を公開"></a>
## 以 C++ 发布有限Visit 的部分设置

路径、实现方式、任何角色和替代点可以随之而来。保留未指定和空序列的替代点。CLI 投影的 CI 接口扩展。进行差异检查。C++ 运行结果等待 CI。接下来,我们将与游戏路线的语言相结合。

<a id="sdkの製品非依存方針を再確認"></a>
## SDK的产品不依赖政策重新确认

在搜索中,我们确认已经在实施、样品、现行CI中删除的Studio专用API和产品独特适配器没有留下。标准政策和开发计划明确了将产品实施顺序和内部规格从公开API判断标准中排除的政策。保留过去的考试记录和 5.4 固定文件。由于没有实施差异,SDK执行考试被忽略。下面是有限Performance Plan的Visit Part投影。

<a id="有限performance-planの演奏区間をc-score概要へ出力"></a>
## 将有限Performance Plan 的播放区输入到 C++ Score 概述

将 Visit 排序顺序,Section 指定的区域按规则连接,每个源头开始点击开始点击长度返回。CLI 输出与候选人分数独立计算的区域相匹配。部分的公开投影和再生仍在继续。需要重新建造的公共结构变更。差异已检查。等待你。

<a id="cで有限visitのソース区間と総演奏長を照合"></a>
## 在 C++ 中限Visit 的源区与总演奏长相匹配

根据固定版本§6 ,Visit 中的部分重复区域和声明Timeline 终端的来源被拒绝。重复定义区域顺序,但原序则不会改变。计划的总演员也限于最大安全Tick。逆序的邻近Section,重复,Timeline终端过渡添加到考试。差异检查,等待。

<a id="cでvisit内の演奏ロール置換を検査"></a>
## 在 C++ 中检查Visit中的演奏角色更换

根据固定版本的有限Visit规则,替代限于在相同的Track的playingRole中与源区交叉。如果 Visit 中的角色与现有角色相冲突,请求明确的替代。将源范围转移到 1 Tick 并添加对比测试,取代将不适用。差异检查,等待。

<a id="cで有限visitのpart参照と実現方式を検査"></a>
## 在 C++ 中查看有限Visit 的部分参考和实现方式

在访问中,请确保部分指示现有Track,不要重复指定相同的Track,并使用Fixed、Open、Silent。拒绝例子指定Clip的ID而不是Track的正常例子。任务的替代点和时间的含义测试仍然存在。差异已检查。执行结果等待。

<a id="cで有限performance-planのvisitを検査"></a>
## 在 C++ 中查看有限Performance Plan的Visit

固定核心的命令Finite计划和Visit的ID,默认政策,连续命令,独家参考范围或部分参考检查。将被列入反顺序的固体命令的接受和重复命令的拒绝添加到考试。Track Part 的含义测试和性能路径的公开性仍然存在。差异已检查。等待你。

<a id="点区間のvendor-directionを混在させる出力試験"></a>
## 点与区域的Vendor Direction混合的输出测试

将版本的点和没有版本的区域放在同一轨道上,并添加到宣言顺序、单独的时间表达、版的无存在输出照。新结果等待了。在以前的CI 46245654255和46245732533中,Phrasing的微密度和VocalFreedom的候选人列的输出都通过了OS。差异已检查。

<a id="c-direction概要でvendor宣言の識別情報を取得"></a>
## C++ Direction 概述 获取 Vendor 声明的识别信息

在点和区域的两个名称空间、名称和随机版本检查并返回总结。添加了拒绝预订org.ostf 分配的对抗考试。不透明的数据在原件中保持,而不解释内容。需要重新建造的公共结构变更。差异测试,等待结果。

<a id="c-direction概要の利用例と実測範囲を記録"></a>
## C++ Direction 概述的使用例和实验范围记录

在 README 中,阅读CLI和C++的访问方法、点区和模型设置的处理。播放角色音域和Improvisation的输出也通过了CI 46245508808、46245577466的Ubuntu MacOS。phrasing 输出通过了 46245654255 的 Ubuntu。macOS 和vocalFreedom 已被确认。
