<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-013.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-013.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-013.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-013.md)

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

[全部记录](PROGRESS.md) · 1201–1300

<a id="プロジェクト内の基準音と外部テイクを照合"></a>
## 将录音与项目内的参考音频比较

提交 99f62ce7 的 SDK 0.10.0 候选版在重试 macOS 分发任务后通过了全部五项 CI 任务。三个环境中安装的 SDK 均在容差内完成饱和度扫描。npm 包、wheel、源码 ZIP、验证报告和校验和已备于 artifacts/sdk0100-preflight/assets。源码 ZIP 与干净工作树的生成记录一致。正式发布仍待该版本授权。

在开发版 SDK 0.11.0 中，项目内含 16 位参考音频，宿主仅提供 24 位录音。Windows 安装的两种 SDK 在两个帧上均测得一个量化步长的最大差值，并将 subject 识别为唯一的外部资源。两种语言均通过六项检查，涵盖资源缺失或变更、三类上限及替换已绑定参考音频。四种语言的指南复用实测立体声图，因为录音与独立示例相同。下一步是在 CI 中验证安装包，并用项目和外部录音复核保存的审计记录。

提交 f255e85f 的五项 CI 任务全部通过。Windows、Ubuntu 和 macOS 的分发记录均证实运行前后使用同一干净提交、独立示例结果一致，且两种已安装的 SDK 均声明 wave-pcm-comparison。

`develop` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46438199951) · `f255e85fb657ee14473ae59cfebbcf50f036a7d3` · [0.10.0 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756) · [PCM](../../../guides/zh/audio.md#pcm-depth) · [OSTFP](../../../../examples/sdk/pcm-depth/reference-project.ostfp)

<a id="16ビットと24ビットのテイクの最小差を測定"></a>
## 测量 16 位与 24 位录音间的一个量化步长

两个 SDK 在示例右声道的第二个样本上测得最大误差 1/8,388,608。Windows 上从 npm 包和 wheel 安装后，两个示例均输出“unmet 2 1”。共用测试覆盖两种指标、正负极值、单声道填充、帧窗口、不同位深以及不匹配的解码器声明。图中展示了实际样本值。

下一步是在 Linux 与 macOS 上核对安装后的输出，并确认两个分发包均提供新增的解码器与能力声明。先前饱和效果候选版的 macOS 分发作业在运行步骤前被取消，已单独请求重跑该项。

`develop` · `31cc1a6fbdb6e44dc307cbf114674b1eb22d887f` · [PCM](../../../guides/zh/audio.md#pcm-depth) · [JSON](../../../../examples/sdk/pcm-depth/report.json)

<a id="24ビット録音と参照用pcmを比較する"></a>
## 比较 24 位录音与有符号 PCM 参考数据

两个 0.10.0 候选 SDK 对七组输入的两种指标均报告不支持。对其中五组的最大误差和均方根期望值已用有理数独立核算。下一步将扩展现有 PCM 比较操作。饱和效果候选版已在单独的提交中推送。

`develop` · `99f62ce7979d5e2dae3bdc07cd1462c9fcbe5983` · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756)

<a id="sdk-0100候補版の配布物を検証する"></a>
## 验证 SDK 0.10.0 候选分发包

包元数据现已标记候选版本。安装 npm 包和 wheel，核对运行版本与 DSP 能力并重新测量立体声精度。重新打开源代码 ZIP，检查示例、测试数据、手册和 API 索引。已发布的基准版为 SDK 0.6.0。

`develop` · `4bfceefc92678d64d3ff5d63944cbddd0231dbc0` · [SDK 0.10.0](releases/SDK-0.10.0.md) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

<a id="sdkの案内から公開済みのインストーラーを開く"></a>
## 从 SDK 概览找到已发布的安装包

SDK 概览原先链接到尚未发布的标签，并显示了旧版本。已在 GitHub Releases 确认 SDK 0.6.0 的 npm 包和 wheel 文件并修正链接。开发版的支持范围表现在指向本版验证记录，指南也注明了该表所属的分支。

三个 CI 系统使用相同的 4,098 个样本验证了两个 SDK 的精度。JavaScript 和 Python 的输出字节在 Ubuntu 上一致，在 Windows 和 macOS 上哈希值不同。五项 CI 作业均已通过。下一步将对照源提交验证候选分发包。

`develop` · `b66fa4661eafdbf8634eb304d8b9e7cda7ba3f89` · [SDK](../sdk/README.md) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

<a id="インストールしたsdkでソフトサチュレーションの精度を測定"></a>
## 测量已安装 SDK 的软饱和曲线

Windows 上渲染了 2,049 个立体声帧。与 100 位十进制参考值相比，JavaScript 和 Python 的最大绝对误差分别为 1.39 × 10⁻¹⁶ 和 7.04 × 10⁻¹⁷。两者均满足 2⁻⁴⁸ 的容差，PCM 哈希值不同。

分发验证会记录输入和输出的哈希值、运行环境以及出现最大误差的声道和帧。确定候选版本前，需核对三个操作系统的 CI 报告。

`develop` · `762fb2dcb04b6c434873627989e8f4861346d65c` · [PCM](../../../guides/zh/audio.md#soft-saturation) · [Python](../../../../tools/measure_serial_tanh.py)

<a id="インストールした両sdkでtanhサチュレーションを検証"></a>
## 在已安装的两个 SDK 中验证 tanh 饱和

在 Windows 上隔离安装两个开发包后，两个 SDK 在两个 DSP 文档版本上各通过 11 组独立计算的 PCM 基准测试。npm 与 wheel 示例输出的立体声结果一致至六位小数。此前验证的 0.9.0 分发文件对同一张图返回预期的不支持格式诊断。规范及公开版本维持原状。

下一步扩大输入范围，实测传输曲线的最大绝对误差并一并记录运行环境。先前的 C++ 里程碑已通过全部五项 CI，包括 Linux 和 macOS 的原生录音核对测试。

`develop` · `671934f0f2e8406e6236d7d289f3a1038bf2fc56` · [PCM](../../../guides/zh/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json) · [C++ CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46424876437)

<a id="cとrustで同じ単体スコアの録音を照合"></a>
## C++ 和 Rust 核对同一独立歌曲的录音

Windows C++17 宿主通过了与 Rust 共用的 54 项测试。Daybreak 的原始 WAV（360,044 字节）与歌曲匹配，等长的备选录音返回 SDK.STALE_ARTIFACT。两个调用均保留原文件。之前的 Rust 提交也通过了 Linux 和 macOS 的原生 CI。

下一步验证 Linux 和 macOS 上的 C++ 宿主，同时准备静态 tanh 饱和器的基准 PCM，并按 Portable DSP 公布的误差界限测量。

`develop` · `be83812e4b6ae87d46ca696eaff6461e3172de78` · [C++](../sdk/cpp/README.md) · [Rust CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46423114115)

<a id="rustで選択した録音を単体スコアと照合"></a>
## Rust 核对明确选定的录音

在 Windows 上，Rust 预览版通过了与 JavaScript 和 Python 共用的 50 项资源测试及 4 项 Daybreak 测试。两版歌曲均能识别原始 WAV 并检测出等长的不同录音。文件由宿主选择。若歌曲没有已保存摘要，API 仍会返回实测标识。

下一步在 Linux 和 macOS 运行同一组测试，并用 C++ 预览版核对这两个 Daybreak 录音。

`develop` · `4f5e69c30b68c30bfa177d0d25d6dc4ef33b5ced` · [Rust](../sdk/rust/README.md) · [check_native_core_resource.py](../../../../tools/check_native_core_resource.py)

<a id="sdk-090候補の配布物を照合"></a>
## SDK 0.9.0 候选版分发文件已核验

候选版全部五项 CI 作业通过。三个系统的记录对应同一干净提交，并记录两份已安装示例的实测输出。已备妥 npm 包、wheel、源码 ZIP、验证记录及校验和。在另一套 Windows 安装中复核了音频输出以及 MIDI、迁移与双向传输结果。当前公开 SDK 仍为 0.6.0。后续的 Rust 目录测试也在 Linux 和 macOS 通过。

`6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46418855954) · [SDK 0.9.0](releases/SDK-0.9.0.md) · [Rust CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46420105408)

<a id="rustプレビューで単体スコアの曲名を確認"></a>
## Rust 预览版中的独立歌曲元数据

在 Windows 上使用 Rust 音乐目录示例读取 Core 5.4 和 6.0 的 Daybreak，分别测试缺少 WAV、存在同等长度的另一条录音和存在原始 WAV。六次均得到预期曲名与音轨列表，歌曲文件和已有录音的字节保持原样。这证明可离线编目。下一项原生操作将考察如何按素材 ID 与摘要识别主机提供的录音。

`develop @ 6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [Rust](../sdk/rust/README.md) · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="3-osでハードクリップの出力が一致"></a>
## 三种操作系统的硬削波输出一致

实现提交的全部五项 CI 作业通过。已公开的 0.6.0 版 JavaScript 和 Python 包均可打开同一工程，并在渲染硬削波时报告暂不支持。候选版的分发检查现将两份已安装示例的输出与包标识一同记录。下一步是核对候选提交与归档产物。

`develop @ 9c0ab617708649d0a30986203e4dbab36b959bbe` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46417660895) · [SDK 0.9.0](releases/SDK-0.9.0.md)

<a id="開発版sdkでハードクリップをレンダリング"></a>
## 开发版 SDK 的静态硬削波

JavaScript 和 Python 在两种 DSP 文档版本中均生成了预期的 PCM 字节。每个实现均通过八组信号和十七组参数或连接测试，涵盖单声道、立体声以及削波后的延迟。数值出错时只保留完整帧。新能力声明仅涵盖固定参数硬削波，自动化与 tanh 暂不支持。

在 Windows 上分别安装 npm 包和 wheel 后，分发测试通过。图解示例均输出左声道 0.625、右声道 −0.625。四种语言共 5,136 条 API 参考与索引一致。下一步是在三个操作系统的干净 CI 环境中验证同一提交。

`develop @ 8347f0cd70f1478de1bde24ae6784146b9e76d74` · [PCM](../../../guides/zh/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="ハードクリップの適合試験を準備"></a>
## 硬削波一致性测试基线

已安装的 SDK 0.8.0 的两种实现均打开了立体声示例，在两个 DSP 文档版本的八组输入上都报告暂不支持该处理图。测试向量记录了下一步实现所需核对的输出和首个数值错误的位置。

`develop @ 9bc50fceb9270b69358905cbb06075536b5b61d3` · [PCM](../../../guides/zh/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

<a id="sdk-080候補の配布物を検証"></a>
## SDK 0.8.0 候选分发包验证

同一提交的五个 CI 作业全部成功，三个操作系统都记录了干净的检出。npm 包、wheel、源码 ZIP、验证记录和校验清单已在本地备妥。另一次离线安装通过 MIDI、素材核对、迁移、双向传输和 TypeScript 严格类型检查。当前正式 SDK 为 0.6.0，后续两个版本等待逐版发布授权。

`develop @ 06c2a8948be4b9f8d0c188ff0a3828fb86330a98` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46411938875) · [SDK 0.8.0](releases/SDK-0.8.0.md)

<a id="上限ぴったりのスコアを移行する"></a>
## 迁移恰好达到字节上限的歌曲文件

两个开发版 SDK 都能在上限为 6288 字节时迁移 6288 字节的 Daybreak 文件。上限为 6287 时都报错，成功时原来的 360044 字节 WAV 保持不变。输入与最终输出分别检查，内部草案所需空间按输入大小限定。下一步核对同一候选提交生成的分发包、源码和 CI 记录。

`develop @ 22beca8dbe208a980565ce3c2172ff028e2852a7` · [SDK 0.8.0](releases/SDK-0.8.0.md)

<a id="プロジェクト更新後に転送を再開する"></a>
## 工程更新后继续传输

两种语言的接收端都能拒绝来自同样大小旧工程的保留区间，并用新响应恢复更新后的工程。正式版 0.6.0 与开发版 0.8.0 的所有组合均通过。另一项边界测试发现：迁移一个 6288 字节的独立歌曲文件时，内部草案会额外占用 8 字节限额。下一步是修正边界，并测试恰好达到上限及超出 1 字节两种情况。

`develop @ 6091bb440a0dadf1d38859a700b507d24d131e92` · [Daybreak](../../../guides/zh/workshop.md#exchange)

<a id="javascriptとpythonでプロジェクトを受け渡す"></a>
## 在 JavaScript 和 Python 之间交换工程

已安装的正式版和开发版共四种搭配都能双向还原同一个 7116 字节工程。接收端接受逆序传输和原样重发；区间缺失、回复与请求不匹配或内容被修改时均报错。此次使用本地管道交换消息。真实网络、身份验证和断线恢复另行验证。

`develop @ 98803f005cfb51cb41d04fa4ef2ae578f546f8e2` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46407575316) · [Daybreak](../../../guides/zh/workshop.md#exchange)

<a id="録音フォルダを保ってスコアを移行"></a>
## 迁移歌曲文件并保留原录音

两个已安装的 SDK 将 Daybreak 从 Core 5.4 迁移到 6.0。歌曲文件与已分发示例逐字节一致，360,044 字节的 WAV 也保持一致。每种语言通过 22 个迁移用例和 50 个现有素材检查。两个歌曲文件均通过相应官方 schema，TypeScript 使用方通过严格类型检查。接下来检验 JavaScript 和 Python 双向交换分为两段的工程文件。

`develop @ 14ccc0407b49cdb81e97d3dcc960d9e511363b1e` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404963276) · [API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

<a id="録音を参照する単体coreの移行条件"></a>
## 含外部录音的独立 Core 迁移条件

两个已安装的 SDK 在仅迁移 Core 5.4 时，不论 WAV 是否声明哈希，都会报告一个未验证的资源。独立的素材检查成功并保留原始 Core 字节。无资源的基准样例可按现有路径迁移。下一步拟支持迁移时显式提供素材，并在转换前诊断缺失或变动。

`develop @ 3c6445e9da03143c8cea9a1ae4888589807fc9fe` · [Core](../../../OVERVIEW.zh.md#edition-and-file-versions) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404326145)

<a id="単体coreの素材をidで照合する"></a>
## 按 ID 核对独立 Core 资源

开发版 SDK 可按资源 ID 核对所供完整字节。每种绑定通过两个版本共 50 个用例，覆盖重复 ID、缺少哈希、替代录音和字节上限。两个正式模式对 25 组资源列表结构的判定一致。安装后的示例验证了 Daybreak 原始录音，严格模式 TypeScript 调用方编译通过。上一曲名编辑提交的五项 CI 作业均已通过。

`develop @ 833dfd8eb3c7d11f80e50ffee27609716b738cb8` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46402454722) · [API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id)

<a id="曲名を変えたスコアから同じ録音を開く"></a>
## 修改曲名后重新打开同一录音

JavaScript 与 Python 生成的 Core 文件逐字节相同，只有曲名改变。原始 Core 和 WAV 的字节均保留。重新打开时，相对 URI 仍指向原录音。再次保存到同名文件会报错并保留该文件。上一示例的 CI 检出生成的 API 参考链接过期，现已重新生成相关条目。

`develop @ 8fd9e43f373dbcec48792d5c36afe6cc2d39b7e6` · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="単体coreと一緒に届いた録音を照合"></a>
## 核对随独立 Core 文件交付的录音

两个已安装的 SDK 均能区分等长的原始录音和另一录音。每种语言各验证五个用例，包括缺少哈希、文件缺失和未知资源 ID。图解示例使用已有的字节标识 API。下一步将检查仅编辑 Core 文件时是否保留 URI 和哈希。

`develop @ 625956fcf29cc61c065a9acd1732c09e2151b6ff` · [Daybreak](../../../OVERVIEW.zh.md#standalone-media)

<a id="インストール済みcliとスキーマの検証"></a>
## 已安装 CLI 与模式检查

MIDI 区间读取通过 Windows、Ubuntu 和 macOS 上的全部五项 CI 作业。使用相同安装包单独重跑的 Windows CLI 检查也已通过。将资源绑定用例合并到一个 Python 解释器后，208 项检查的通过结果及顺序一致。下一步将核对随独立 Core 文件提供的 WAV。

`develop @ e4658330ed65b43920336a0ce9428a32366ae484` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46398574228)

<a id="開発版sdkでmidiコントローラーレーンを表示"></a>
## 使用开发版 SDK 显示 MIDI 控制器轨

两个 SDK 均通过六种消息、左闭右开区间、提前事件、原始弯音和诊断的 50 项测试，原有 30 项音素测试也全部通过。图示与示例展示持续 D4 上的 CC、触后和弯音。索引含 TypeScript 390 项、JavaScript 276 项、Python 486 项、C++ 89 项及 Rust 37 项。

离线安装的两个包都复现了图中的四条消息，TypeScript 严格类型检查通过。各语言安装后均通过 50 项测试。随后本地整体验证在既有 CLI 检查中达到三分钟上限，正单独复测。

`develop @ 9379a295d8c807719596e9e7e1d2d2ec633b5f4b` · [MIDI](../../../guides/zh/score.md#midi-messages) · [API](../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

<a id="クリップに記録されたmidiメッセージを読む"></a>
## 读取片段中写入的 MIDI 消息

macOS 重试后五项 CI 均已通过，五个发布文件已核对，已创建本地标签。自动审批阻止了向 main 和标签的推送，等待明确授权发布 SDK 0.7.0。

下一阶段已用持续音示例核对 28 项 MIDI 消息模式和 7 项源时间轴区间的预期结果。

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

<a id="sdk-070-の配布検証"></a>
## SDK 0.7.0 分发验证

首次 macOS 分发验证在检查继承的模式时达到 15 分钟上限。Windows、Ubuntu 分发和两项原生预览检查通过，仅重新运行失败的任务。

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698)

<a id="2026-11-30sdk-070-音素区間の実装と資料"></a>
## 2026-11-30 SDK 0.7.0 音素区间

两个 SDK 均通过 30 个共享用例，示例通过 Core 6.0.0 正式模式验证。四种语言的图解和 API 索引已更新，包含 TypeScript 388 项、JavaScript 275 项、Python 484 项、C++ 89 项和 Rust 37 项。下一步是在 CI 中验证安装包，再核对公开下载。

`develop @ 424ae04079db5be92cd8473c80e972fffd5b4cc4` · [.github/workflows/sdk-distribution.yml](../../../../.github/workflows/sdk-distribution.yml) · [API](../sdk/API_REFERENCE.md#read-the-consonant-before-a-note)

<a id="2026-11-30sdk-060-正式公開"></a>
## 2026-11-30 SDK 0.6.0 正式发布

安装后的两个 SDK 在 Windows、macOS 和 Ubuntu 上均通过 16 个共享歌词用例。两项原生预览测试也通过。另在 Windows 上离线安装复现了示例输出，并通过 TypeScript 严格类型检查。重新下载的五个公开文件在字节内容及 SHA-256 上均与验证产物一致。

发布提交 `0258b7f5c0b54965588183e8330a7696a8a4578c`

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json)

下一步考虑向歌唱编辑器交付已编写的音素事件及其单位、时间轴和引用。

<a id="2026-11-30sdk-060-歌唱ガイドと公開api"></a>
## 2026-11-30 SDK 0.6.0 歌唱指南和公共 API

从公共符号生成并核对了索引：TypeScript 386 项、JavaScript 274 项、Python 482 项、C++ 89 项、Rust 37 项。四种语言的歌唱指南用副歌示例图解选区与歌词分配。示例通过已发布的 Core 6.0.0 模式验证。下一步是软件包验证和发布。

<a id="2026-11-30sdk-060-歌詞区間の実装"></a>
## 2026-11-30 SDK 0.6.0 歌词区间实现

两种语言均已实现歌词区间查询。16 个共享用例验证了音符、歌词组、边界、诊断及输入保持。下一步是 API 索引、歌唱指南和安装后验证。

<a id="2026-11-30litecoreの保存範囲とアプリでのsdkの呼び分け"></a>
## 2026-11-30 · Lite 与 Core 的保存范围及 SDK 调用位置

新增同一段 D4 长音的 Lite 和 Core 示例，对比曲式、调性和分段音阶、CC、触后、弯音、歌声及音频素材，并说明制作与协作数据的保存位置。SDK 图区分网页界面、应用 HTTP 接口、Node.js 或 Python 后端与本地 C++ 或 Rust 预览版。

四种语言的首页均将支持与反馈按钮移至语言切换器正下方。Lite 与 Core 的 JSON 对照图集中在总览页。

两个示例均通过各自正式模式的验证。TypeScript 和 Python 返回了同一个副歌 D4（第 3840 至 7680 tick）。已检查四种语言首页的按钮顺序、25 幅图的文字边界和文档内部链接。

<a id="2026-11-30単体スコアと素材フォルダの保存例"></a>
## 2026-11-30 · 独立歌曲文件及配套素材文件夹

更新了总览和 ZIP 结构图，并新增可通过相对路径引用 WAV 的独立 Core 示例。已使用 5.3、5.4 和 6.0 的正式模式验证示例，并核对 6.0 示例所引用 WAV 的 SHA-256。入门图说明用途，兼容性部分说明旧文件的素材引用和 SDK 迁移限制。

<a id="2026-11-30日本語ガイドでのファイル名と用途の表記"></a>
## 2026-11-30　日语指南中的文件名称与音乐内容

日语下载按钮标明格式名称与扩展名。指南通过和弦进行、旋律与段落介绍 OSTF Lite。JSON 标识符和示例仍使用已发布的值。

<a id="2026-11-30規格全体の版とファイルに記録する番号の案内"></a>
## 2026-11-30　规范版本与音乐文件中的版本标识

入门图改用音乐用途作为标签，并通过示例区分 6.0 的新增或扩展规则与继承自 5.4 的规则。四种语言的总览均提供 Lite、Core 和 OSTFP 文件标识对照表及迁移步骤。已对照发布的 JSON 和清单核实标识。

<a id="2026-11-30作りたいアプリから選ぶsdk入門"></a>
## 2026-11-30　按音乐应用的用途选择 SDK

语言选择图改为四种实际应用示例。在 Windows 上运行了 C++ 项目读取示例及 Rust 乐谱读取示例，两者均返回了同一首演示曲的曲名和轨道名。安装指南及 API 参考均链接到命令和预期输出。

<a id="2026-11-30jsonプロジェクト構成と実行時の全体図"></a>
## 2026-11-30　JSON、项目结构与运行时图解

四种语言的 README 现在可通过按钮打开主要文档与示例。全景图展示 Lite 与 Core 的 JSON、两个实际 OSTFP 项目的成员、Tools 的试听与提交、DSP 渲染及 SDK 0.5.0 各语言的操作示例。6.0 演示项目中的乐谱与独立文件逐字节一致。

已对照示例核对 JSON 路径、ZIP 成员、SHA-256 摘要及设备对 DSP 图的引用。已在浏览器中渲染全部 16 张新增图解和 64 个新增按钮，并确认文字均在各自的边框内。

<a id="2026-11-30github-資料の多言語化"></a>
## 2026-11-30 · GitHub 文档的四种语言版本

从 README 选择的语言会沿用到总览及图示、指南、规范阅读版和各 API 条目。切换语言时会打开同一标识符，四种阅读版均可进入同一声明与示例。[文档目录](../README.md) · [总览](../../../OVERVIEW.zh.md) · [API 参考](../../../../sdk/reference/README.zh.md)

已增加针对示例、代码块、公开名称、链接和图示的一致性检查。含机器翻译的阅读版提供原文链接。此次更新针对仓库文档；已发行的规范与 SDK 文件保留发行时的字节。日后修改 API 时同步更新各语言条目。

四种语言共 472 个阅读页面，检查覆盖 5,044 个 API 条目（每种语言 1,261 个）、58,185 个本地链接及 87 张翻译插图。另在浏览器中渲染了包括四张 OSTF 全景图在内的 91 张图，确认文字均在图像边界内。

<a id="2026-11-30sdk-050-正式公開"></a>
## 2026-11-30 SDK 0.5.0 正式发布

标签 `sdk-v0.5.0` 發行委員會 `706fd8395183b200f1551cae15e13e27e636ff02`是的。Windows、Ubuntu、macOS的分布测试和Ubuntu MacOS的原始预览的总计5个工作成功。每个分布式环境的安装包中,有43个游戏顺序、24个得分位置和Lite 13个案例通过两种语言。在Windows的新推出之前,传统的重复录像5音,第二次伴奏休息的得分4音,在JavaScript和Python中确认了发布例子,并以严格设置编写了TypeScript的公开型号。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46349240209) · [重建的分数和程序](../../../../examples/sdk/visit-note-window)

GitHub 发布的所有 5 个文件都从公开 URL 获取,并将之前的文件与全位长度、SHA-256 相匹配。标签的日本语和英语手册、演奏图、样品谱、整体图、API综合指数和Python指数也与公开URL发布的委员会一致。接下来的歌曲软件将安排将存储的 lyrics 和 note 在 score 的指定区域中交付的要求。 [公开照记录](../../../releases/receipts/SDK-0.5.0.json) · [描述](../../../guides/zh/score.md#visit-parts)

<a id="2026-11-30sdk-050-発行候補"></a>
## 2026-11-30 SDK 0.5.0 发行候选人

Core 6.0.0 的有限播放计划添加了一些例子,每个 Visit 部分可以将固定播放和无音的曲线交换为曲线。保持播放顺序搜索信号,并在TypeScript/JavaScript和Python两者中查看相同的43个案例,传统的24个案例的得分位置搜索。如果需要外部播放,并且没有指定的轨道留下,则应诊断包括在范围之外的访问。 [改變的API](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [共用案例](../../../../sdk/fixtures/core-visit-note-window.json)

从 SDK 输出,在重复时伴奏休息,产生了旋律的另一个 take 响的图像。四种语言操作例、引入指南、分发名称更新。根据 API 声明和指标,我们确认了 42 页、1261 个项目、7902 个内部链接、10 个音乐图和 135 个手册样本页的 545 个参考点。標準和字段定義足以符合6.0.0的现有部分規則。接下来,我们将进行候选委员会的隔离分配考试。 [描绘和操作例子](../../../guides/zh/score.md#visit-parts) · [发行笔记](releases/SDK-0.5.0.md)

<a id="2026-11-30sdk-040-正式公開"></a>
## 2026-11-30 SDK 0.4.0 正式发布

發行委員會 `e5d1349362e521b0b485b79b09baf6e4d7215999`标签是 `sdk-v0.4.0`是的。Windows、Ubuntu、macOS的分布测试和Ubuntu、macOS的原始验证成功。macOS 的分布测试首次在 15 分钟内推迟了 Skema 测试,并重新执行了相同委员会的相关工作。兩種語言的安裝SDK,通過了新的遊戲順序搜尋 27 個案例,既存的 score 位置搜尋 24 個案例,Lite 搜尋 13 個案例。不同语言API参考42页的1261个项目,内部链接7899个,显示音乐行为的9张图像的参见。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46344595467) · [样品 score 和阅读例子](../../../../examples/sdk/visit-note-window)

从公开URL获取5个文件,验证的分配与全比特,长度,SHA-256相匹配。标签上的全图、解释页、API综合索引、Python索引也未经认证获得,并与发行委员会的内容相匹配。在Windows的新推出中,发布的JavaScript和Python的例子产生了相同的5个声音,并通过严格设置编译了TypeScript的公开类型。接下来的一次,将固定播放和无声轨道混合在同一Visit内的案例添加到两种语言。 [公开文件的记录](../../../releases/receipts/SDK-0.4.0.json)

<a id="2026-11-30ostf全体図と仕様分野別api索引"></a>
## 2026-11-30 OSTF 整体图和规格分区API指数

一张图串联了 Lite 简谱式和弦表、用于演奏的 Core Score、包含素材的 OSTFP，以及宿主与工具交换的编辑提案。各 API 条目标明对应文档或契约，跨领域操作同时列入两个索引。符合性以已发布定义为准。已对五种语言的全部 1,261 个条目分类，核对了 42 个 API 页面中的 7,899 个内部链接、总览图的 11 个目标，以及 134 个手册和示例页面的 540 个链接目标。已在本地渲染并查看网页版总览图，并将其纳入 SDK 0.4.0 源码包。 [全部图](../../../OVERVIEW.zh.md) · [火焰参考](../../../../sdk/reference/README.zh.md)

<a id="2026-11-30sdk-040-発行候補"></a>
## 2026-11-30 SDK 0.4.0 发行候选人

前委員會 `3d424fd`是的。针对单一 Core 6.0.0 的固定有限计划,TypeScript/JavaScript `readCoreVisitNoteWindow` 和Python。 `read_core_visit_note_window`两种语言 `CoreVisitNote` 添加它。保持现有 Source Tick API。共27个案例重复,Visit不同Comp、明显无声、Section连续、差距、门切断、上限、诊断在两种语言进行验证,现有Core 24案例也通过了两种语言。[得分](../../../../examples/sdk/visit-note-window/repeat.ostf) · [合同与参数](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

图表将从SDK运行结果中绘制两个来自同一分数位置的旋律。更新目的指数、语言指数API、引入资料、日语和其他四种语言的得分手册和执行例。標準和整個字段的定義保持6.0.0,以便它足以符合已有的 Note Cut Comp 規則。C++ 和 Rust 宣言是现有预览范围。发布候选委员会的隔离分配考试和公开下载的顺序。

<a id="2026-11-30sdk-030のapiを音楽制作の目的から選ぶ"></a>
## 2026-11-30 SDK 0.3.0 的 API 可用于音乐制作。

5 语言指数中添加了“想做的事情 → 首先打电话的API”。每個公開項目的開始記錄用途和獲得的結果,論點、回歸值、型成員將在可搜尋的文本中發表。在 C++ 代码区间,从打开 score 的函数到显示代码序列的区域。[目的不API参考](../../../../sdk/reference/README.zh.md)

分割前的笔记、速度、速度和秒、代码区、表情卡布、直行DSP的输入和输出图,Core·Lite的范围选图也被列入相关操作中。在笔记分割中,在同一字符中有20tick的停留点,在DSP中,Python SDK 输出显示左频道的前例 +1 是 2 框后 −2。速度图是使用C++时钟验证例的计算例。所有8张图片都以地图为图。[编写图的输入和计算](../../../../tools/api_reference_music.py)

与公开宣言的重生比较,五种语言的42页、1256条的用途和结果、图和相互参考的链接点确认。SDK 主体的更改、分配物重建、公开标签的更新没有进行。在下一个API添加时,还会写出用途和结果,并在有限Visit 中重新访问相同栏时描述播放顺序和存储位置的图表,并与相应的实施例一起安排。

<a id="2026-11-30sdk-030-正式公開と図解リファレンスの検証"></a>
## 2026-11-30 SDK 0.3.0 正式发布和图形参考验证

发布提交 `34e9873cfacbd09ce21e701a5977a63fda7b70a5`标签 `sdk-v0.3.0`是的。TypeScript 381 宣言、JavaScript 272 运行时出口、Python 477 公开名称、C++ 预览89 宣言(包括超载)、Rust 预览37 公开项目。42页的链接5994个和参考SVG1142点被检查。与宣言进行再生比较,在三个环境分布CI进行。C++ 类型相同的字符的函数也分配了另一个图像和节点。 [语言与参考](../../../../sdk/reference/README.zh.md)

Windows、Ubuntu、macOS的分布和Ubuntu、macOS的原始验证总计5个工作成功。Windows 也推出了新的 npm 轮子,并发布了 TypeScript、JavaScript、Python 的入门例,Core 的 24 个案例和 13 个案例的 Lite 在两种实施中确认。区域图的重生结果与委托相同。C++17 和 Rust 1.85.1 的输入例子也被编译和运行。GitHub 发布的所有 5 个文件都从公开 URL 获取,并与分发前长度、SHA-256 和全位相匹配。 [验证记录](../../../releases/receipts/SDK-0.3.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46335619232)

下一步将在同一区间有有限次重复 Visit、每个 Visit 各有 Comp 的 Score 中确定播放顺序与 Source Tick 的对应关系。规范版本为 6.0.0。高级音频处理和外部引擎集成继续列入 SDK 覆盖计划。

<a id="2026-11-30sdk-030-発行候補と全公開apiの図解"></a>
## 2026-11-30 SDK 0.3.0 发行候选人和全公开API图

单一核心区域搜索以两种语言进行,并在共24个案例中确认边界、斯科普、采纳Comp、 percussion、虚假值等。五种语言的API指数,如宣言、使用例、I/O图。候选人委員會進行分配檢查,並在發行後與公開物相結合。 [描绘参考](../../../../sdk/reference/README.zh.md) · [使用例子](../../../../examples/sdk/core-note-window)

<a id="2026-11-30sdk-020-正式公開と規格楽曲ライブラリ"></a>
## 2026-11-30 SDK 0.2.0 正式发布和标准音乐图书馆

发布提交 `0b35ca83e6264ce060f213eda53320a97cf42434`标签 `sdk-v0.2.0`是的。在Windows、Ubuntu、macOS中,检查了两种语言的分布包和方案,并成功了所有CI五个工作,包括Ubuntu、macOS的原始预览。Lite区间搜索以各语言检查共13个输入案例和能力列表。在Windows上发布的针对npm 轮子新引入,阅读例子的 pitch 列 `[60, 67, 64]` 并确认重建图的工作一致性。该标准文本继承了6.0.0。

源 ZIP 包含标准指南、图解、 5.4 的原例 13 分、 6.0 的得分项目、Daybreak 的听音源。5.4 的 13 点与旧官方记录的 Git blob 相匹配。从公开URL获取了所有5个文件,并确认了与已验证的文件的比特兼容、长度、SHA-256。接下来,创建多个Core的轨道和有效Take的区域搜索合同和共同输入。 [公开版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.2.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46331487998) · [公开文件的记录](../../../releases/receipts/SDK-0.2.0.json)

<a id="2026-11-30正式規格デモ曲をリポジトリの入口に配置"></a>
## 2026-11-30 将正式的标准和示威歌曲放置在仓库门口

从四种语言的顶部6.0.0本文、正式标准ZIP、乐曲列表、听音源直接进来。5.4 相同 `docs/SPECIFICATION.md` 此分類上一篇: 經文與傳承資料旧官方报纸 `examples/` 固定分配 ZIP 连接,13 个文件 `examples/5.4/` 原来是被记录的。“A path into the chorus”在SDK的过渡路径中转换为6.0.0,并将Manifest 2.0.0项目包含与单个Score相同的Score。 `examples/6.0/` 收集了。在《Daybreak》中,可以用两个WAV来比较原文和部分编辑的差异。標準和SDK的功能沒有變更。 [標準指南](SPECIFICATION.md) · [示威歌曲](../examples/README.md)

在Windows上,SHA-256的旧版本13点与比特长、6.0曲单曲和内包Score的完整一致性。阅读了 6.0 的 2 曲 4 文件在 TypeScript 和 Python 的 Validator 两者,并检查了从 89 页到 439 个本地参考点。接下来,检查该配置的委托分配。

<a id="2026-11-30公開済み規格の出典リンクを配布検査で扱う"></a>
## 2026-11-30 以分配测试处理已公布的标准的源链接

SDK 0.2.0 候选分发包在三个环境的检查中，将 6.0.0 规范正文引用的正式发布网址误当作 ZIP 内的文件，导致检查失败。现已识别该版本的官方网址，同时继续检查本地依赖和目录、模式的哈希。失败的分发包不用于发布。规范正文、SDK、手册链接目标及插图均未更改。

<a id="2026-11-30区間検索の能力宣言"></a>
## 2026-11-30 区域搜索能力宣言

区域搜索 Implementation Profile `lite-note-window` 以便我能照亮。在两种语言的能力清单中,Lite的要求需要限制确认 `unknown`对Core的要求 `unsupported`是的。这个区别也包括在分配考试中。上面的操作符合图表不需要更改,以便显示相同的搜索结果。0.2.0 的分布使用包含能力声明的委托。

<a id="2026-11-30sdk-020-配布候補"></a>
## 2026-11-30 SDK 0.2.0 分布候选人

0.1.0 版本的分布和最新指南修正 `fd938ea` 在起点上,单一Lite旋律的区域搜索在两种语言中实施。继承所有歌曲的现有次数、单位、事件上限,并在空范围内检查输入。规格原件是固定的 5.4 `docs/OSTF_LITE.md` 第5-7、6.0.0本文的D6-102。没有规则和计划的变化。

在Windows上,我们确认了TypeScript的构建,并在两种语言中检查了13个案例(边界、同时声音、输入保持、拒绝等)。从实际数据绘制的钢琴滚和播放代码,四种语言操作例子,两SDK的参考,引入图表的包名称更新。创建了所有API指数,并检查了本地手册样本87页的参考。接下来,候选人委员会将进行3个环境隔离分布验证,并在GitHub发布中重新获取成功分布。 [使用例子](../../../guides/zh/score.md#note-window) · [发行笔记](releases/SDK-0.2.0.md)

<a id="2026-11-30sdkのインストールとコード譜の実習"></a>
## 2026-11-30 SDK 安装和编码序列的实习

更新了四种语言的安装指南。分布包的选择和版本确认显示在图中,4bar代码和阅读脚本转移到任何练习处理音乐数据。AI开发指南也可以参见此练习。 [安装指南](../../../guides/zh/start.md) · [练习代码记录](../../../guides/zh/score.md#first-chart)

在Windows的新Node.js项目和Python虚拟环境中,无需放置分数或样品脚本,并下载SDK。 `0.1.0` 我确认要显示。查看指南页面的内部链接和安卡,并更新了5点的SVG。

<a id="2026-11-30配布版sdkの導入とai開発の図解実習"></a>
## 2026-11-30 分布式 SDK 引入和 AI 开发的图形实践

在四种语言中,从GitHub Releases的文件选择到Lite代码列表的显示,以及在Codex和Claude Code中创建相同分数的重定向工具的练习。SDK的引入成功例子中,执行出力摘要,AI开发中发布了步骤图、请求文、参考差分、合并条件。旧AI指南的“分配准备”已发布,转换为 0.1.0 的路线。其余目的15个项目从输入、处理和确认方法向现有使用图和实施图前进。 [安裝、目的別指標](../../../guides/zh/start.md) · [AI 發展](../../../guides/zh/build.md) · [阅读的源泉](../../../../examples/sdk/first-chart)

在验证中,正式发布的npm轮SHA-256与手动记录相匹配。在新文件夹中,Node.js 24.19.0/npm 11.17.0 和 Python 3.12.14 的虚拟环境分别推出离线,SDK 版本为 0.1.0。原稿的四行、副本的最后G变成Dm的差异、虚假输入中的失败、输入字符的保持,两种语言的阅读记录例和参考差异确认。加入终端的力量是最后的线 `[11520,15360) G`是的。图书馆的分布内容没有变化。

4 语言 28 页的 1278 个本地链接(338 个节点链接)以及每个语言 15 个项目的使用图和实施图的连接。还通过了分发手册的现有链接检查。Codex的启动方式是当地CLI帮助和官方文件,Claude Code的启动方式符合官方文件。两种产品对话会议或生产代码的质量没有被测量。如果未来的实机操作屏幕发布,则将客户端版、目标语言、确认的作例一起记录。

<a id="2026-11-30図譜面音で追える6小節の制作実習"></a>
## 2026-11-30 图、分数、音频跟踪的6bar制作实习

四种语言的阅读和目的分开手册中添加听力练习。6/8 的歌曲“Daybreak”可以追踪由Lite共享代码、转移到Core 6.0.0、编辑特定的栏目和存储到OSTFP。JavaScript 代码显示和 Python 创建和下载在 SDK 0.1.0 分布版中进行。在另一个固定例子中,Distributed Session 0.7 的重复事件将被接受为一个事件,并确认Daybreak 的 2 分割逆序与原始 7116 位和 SHA-256 相匹配。 [练习](../../../guides/zh/workshop.md) · [输入和处理代码](../../../../examples/sdk/workshop)

由人工音转移、分离、缺陷修复,并将音节传递到歌声软件,以改变字符、倍音、共鳴、子音和呼吸的每个设置。新WAV 10点,原始Score和编辑后OSTFP,从真实数据中绘制的图3点的重生在比特单位一致。伴奏的 2 take 与指定范围之外的 PCM 相匹配,歌曲的差异仅为第 4 条基笔记。40 ms 的缺点与从周边要求的 40 框周期中的原音相匹配,歌声2 take 与初始 1020 框之后相匹配。

在 Validator 中分发两种语言版本,查看原文、编辑、lyrics 和Score 和编辑后包。Lite 1.0/Core 6.0 计划,4 语言 20 页的本地参见962 个(节约链接230 个)和分发手册的现有链接测试也通过了。接下来,当添加使用真实演奏或歌唱产品的例子时,它将符合授权的资产、发动机版本、原音和处理结果。人工智能编辑、实用乐器的分离质量、自然歌曲、实用网络的同步准确度,不受本教材的测量。

<a id="2026-11-30制作例と単機能の組み込み手順を図で対応付けた"></a>
## 2026-11-30 制作例子和单功能集成程序以图为回应

从 README 到 3 人一起创建相同的 4 bar 的例子和每个章节的实施程序。15个生产例子输入、处理、输出或分裂图添加。日本语、英语、西班牙语、简短字母中国语各包合了SVG,并在歌声的五个控制点上显示了单独听取的点。[SDK的部分引入和歌声传递](../../../guides/zh/score.md) · [自动 improvisation 的实例](../../../guides/zh/sessions.md#adlib) · [时间延长的听力](../../../guides/zh/audio.md#warp)

分布式版本SDK 0.1.0的Lite转换能力声明,4bar的和谐,语音3音的发音和Pitch开始时间(2500/3125/3750ms),会议授权者,DSP的输出。在 G 的酒吧中,五个声音在边界内收集,转换为 F 时,作为对象之外的空候选人返回。Validator 和 Lite Core 音频模型的架构测试也成功了。在四种语言的16页上,我们确认了666个本地参考和90个节点链接,并绘制了60个实施图。

48 kHz、440 Hz 的合成单音WAV 播放,并将全位合成。框架数量为24000和36000,直方向零交叉量为220次和330次。第一和最后的12000个框架都一致了。图表是由每个文件的5msRMS创建的。[WAV的生成例子](../../../../examples/sdk/anchored_sustain.py)

听力结果是具有已知周期的单音例,表演和歌曲的质量未被测量。如果下次添加实体发动机的例子,则将其记录为对象资产、发动机版本、变区和比较音源。

<a id="2026-11-304言語の目的別マニュアルと単機能の実装例"></a>
## 2026-11-30 四种语言的单用手册和单功能的实施例子

在 GitHub 的 README 和 3 本手册中,您可以选择英语、日本语、西班牙语和简短字母中文。从各个章节转换语言,转向相同主题。在15张图中,Lite谱、chord progression、歌声传递、 collaboration、分散会议、云DAW、AI生成、单功能音频工具。[歌曲和歌声](../../../guides/zh/score.md) · [合作与AI](../../../guides/zh/sessions.md) · [音频编辑](../../../guides/zh/audio.md)

在分布式版本SDK 0.1.0中,Lite的4和音分布在两种语言中,并与Lyrics和Note的响应、会议授权者和Gene Daley的输出发布例相结合。在 Validator 两种语言中测试了Score 和 会议。新型Lite和Core的样品以及音频模型的JSON5个零件都与各个图表相结合。在链接测试中,我们确认了74个文件中的283个参考点,图形和导航描绘并确认了SVG。[小 4 巴](../../../../examples/sdk/four-bars.ostfl) · [3 母音的分数](../../../../examples/sdk/three-vowels.ostf)

接下来,当合并真正的发动机时,对于这个设计例子,将记录I/O、对象区外的保持和听力结果与发动机版本。这次验证范围包括文档和SDK样本,歌声的自然性、流程分离的准确性以及网络过渡的同步时间未测量。

<a id="2026-11-30ostf-600-と汎用sdk-010を正式発行"></a>
## 2026-11-30 OSTF 6.0.0 和多功能 SDK 0.1.0 正式发布

標準和SDK的獨立標籤 `ostf-v6.0.0`、`sdk-v0.1.0` 两者都被检查了。 `d64393976ac76e5874f2ac4789f5e077de8994b3` 连接到它。上次验证的npm,wheel,源ZIP继续分发。標準ZIP與同一監査記錄的目錄和所有52檔案相結合,包裝、重新部署並檢查。

GitHub 发布的公开 URL 获取了所有 5 个文件,并未经认证,并将所有字节、长度和 SHA-256 相匹配。每个文件的识别信息 `STATUS.json` 是的 `publication.githubRelease` 保留了。SDK 代码没有更改或重建。以下开发目标包括C++、Rust的预视扩展、添加DSP、先进的音频编辑和外部发动机合作。npm 和 PyPI 的登记是另一个项目。 [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

<a id="2026-11-30ostf-60とsdk-010の発行準備完了"></a>
## 2026-11-30 OSTF 6.0 和 SDK 0.1.0 的发布准备

发行対象委員會 `d64393976ac76e5874f2ac4789f5e077de8994b3` 因此,Windows Server 2022、Ubuntu 24.04、macOS 15的npm和wheel分离引入,SDK的能力声明、CLI、兼容性测试和分配文件的合并成功。C++ 和 Rust 的预览也被测试在 Ubuntu 和 MacOS 上。 [3 环境分布考试和 2 环境原生考试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

由同一委托组成的源 ZIP 两个单元一致。在 Windows 上部署的 291 个文件的 CRC 和目录中的 290 个黑客,并恢复了固定 5.4 的 89 个文件。手册和样品从61到226个参考点确认。當地npm、wheel、源ZIP的名稱及長度 SHA-256[验证记录](../../../../STATUS.json)是的 `releasePreparation` 是的。

正式发行等待所有者的指示。额外的 DSP 处理、C++ 和 Rust 操作扩展以及实产品之间的 OSTF Tools 相互操作将作为未来的开发。

<a id="発行準備対象のsdk-010と公開api索引"></a>
## 发布准备的SDK 0.1.0和公开API指数

SDK 的分布版为 0.1.0 并提供适当的引入例和变更历史。[公开API指数](../sdk/PUBLIC_API_INDEX.md)它将TypeScript的 376 个公开声明、SQLite 的 1 个附件和 Python 的 473 个公开名称连接到每个定义。分布测试将指数与来源相匹配。即使在生成文档中忽略了外部的Production pin,也将有效背景的Production pin与内部的真实文档相匹配。

RC5的[3 隔离环境分布、原生测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313275334)它成功了。在Windows的0.1.0中,76个TypeScript测试,66个Python测试,18个图表和CLI测试,61个文档到226个参考点的链接成功。新的公开名称和声明也一致。Validator 更改后[RC5分布考试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313873041)也成功了。0.1.0 的准确分配文件和清洁环境中的实验记录在下列工作中。

<a id="validatorで入れ子の生成スナップショットと再現性グラフを検査"></a>
## 用 Validator 测试输入器的生成扫描和重复性图表

添加了OSTFP阅读和生成背景测试,并将版本指定为两种语言。在独立的顶部打开内部OSTFP,与父母的音乐状态进行比较。兩個 Validator 會自動識別新格式,並檢查重複性 1.1.0 的主張、觀察、資源和處理的參考。[火焰与回归](../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

在Windows上,包括TypeScript的构建和18个图表在内的SDK的兼容性测试成功。正常的ZIP的终点值为0。在内部存储另一个分数并更新了所有成员的数字,并指出不存在的声明的观察,两者CLI和终点值1返回相同的文件JSON Pointer。重新启动ZIP工作。接下来,将发行的文件与指定SDK分配物的隔离安装相匹配。

<a id="分散生成再現性の全構造を持つ60文書"></a>
## 包含分散、生成和再生性全结构的6.0文件

D6-103 采用了三种附件文件的版本。原典 5.4 计划的差异仅限于允许的地方,并接受轻量级准备的会议和证据文件。兩個SDK的通用下載添加了版本結合、授權者與活性ID、資源結合檢查。[独立制作例子](../../../../examples/sdk/full_companions.py)

在Windows上,TypeScript的构建和76试验,Python的66试验,所有18个图表的编译,59个文件和158个参考图表,两个SDK的公开配置和兼容测试,19系列和89原始图表的图表,旧目录版本6的重新阅读成功。新 ZIP 已确认共享的 snapshots 资源、会议事件、Score 保持、授权者、对象 ID 和 PIN 的不一致性。SDK是RC5。接下来,候选人Validator处理新角色组合的路径和分离安装的分布验证。

<a id="未知の補足文書と必須指定の保持"></a>
## 未知的补充文件和必备指定

经销目录版6的Manifest和SDK RC4的通用下载,使第三方补充和甲数据文件可处理。在 Windows 中,SDK 将随机和必备文件的二进制提取出来,并保留了 ZIP 原始和必备指定。與已知的Lite本文不一致,預訂的系列放入另一個角色,拒絕編輯曲名之外的應用範圍。15 架构的复制、版本 5 的现有分布物的重新阅读、59 件材料、157 条参考先的合并成功。[附加文件的规则](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

RC3的[隔离分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46310922639)它成功了。接下来,我们将制定如何将 5.4 生成、再生和分散会议的整个结构与新 6.0 项目相关联。

<a id="自作のscoreからostfpを作成する"></a>
## 从自己的Score创建OSTFP

SDK 到 RC3 `packageScore` / `package_score` 添加了。创建Manifest与主持人指定的ID和标题,存储Score的原始比特,并返回ZIP重新阅读的结果。固定 5.4 和 6.0 相应。[空的Score](../../../../examples/sdk/empty-score.ostf)和[两种语言的保存程序](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)添加了。

Windows TypeScript Build 76 测试,Python 66 测试,使用 15 个方案的候选人合格测试成功。兩種語言獨立生成的ZIP的SHA-256 是空的Score。 `7dd0fd71d0b0886488029a96f16b497da52f9ce799e799065e6f2f1e0971ea3f`固定例子02 `2943310fbecb362774c5056f636c049cfb4a4ce9a98f3389f116d8d4a73acbd7` 我同意了。项目ID `p1`这个名字叫做“学习”。RC3的隔离引入和在5.4中可活性使用的文档的继承到6.0后面确认。

<a id="継承時計拡張読込規則の採用"></a>
## 继承、手表、扩张、阅读规则的采用

6.0 本文添加了D6-102、104～107、110、111的应用范围和具体例子。19系列的原文、原文的十字数时定,处理未知扩展、操作各能力、保留完整的字符、Unicode 15.0.0的通道连接,可以从两SDK中独立阅读。还添加了与机械可读簿相匹配的招聘判决。[6.0 本文](../spec/6.0/SPECIFICATION.md#継承と適合性の判断)

在Windows上编写了15个图表,并在SDK中进行了6个角色和从旧版本转移的分布配置测试,59个文件和156个参见点。SDK RC2 是[3 环境隔离引入和两种原生测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46309115867)五个工作都成功了。下面是开始写新项目的步骤,以及在 5.4 活动中使用文件在 6.0 的条件。

<a id="音声モデルの相互検査を配布環境で再現する"></a>
## 在分布环境中重复音频模型的相互检查

TypeScript 将所有创建的案例转移到一个单一的隔离 Python 过程。在SDK中,比较阅读结果、资产的完整比特、诊断代码、文件和JSON Pointer,并将处理件数相匹配。在 Windows 中,包括候选人和初步草案的对象考试和两项STFT的诊断、Render 保留和输入保留的 CLI 经过。接下来,我们将查看RC2的分布环境结果和6.0的判断记录。

<a id="固定版と60を共通の入口から開く"></a>
## 将固定版本和6.0从共同输入打开

TypeScript `0.1.0-rc.2` 和Python `0.1.0rc2` 為 `openProject` / `open_project` 添加了。单个Score和OSTFP在字体上识别,并应用符合输入声明的下载处理和上限。原件可以用全职工作。Core 5.4.0、6.0.0、Manifest 1.4.0、2.0.0 等。初步草案将在专门的入口开放。[使用两种语言的例子](../sdk/DEVELOPER_GUIDE.ja.md)

在Windows上创建了TypeScript,并通过了75个源测试,在Python上通过了65个。19系列、原典89档案也通过了。RC1的[源分布版CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46307709069)在此,Ubuntu的源ZIP重演,Windows和Ubuntu的隔离引入,两种原始测试成功。在 macOS 中,音频模型的 Python 子过程在 30 秒内停止时间。接下来,将相同的试验维克特的启动总结起来,并将RC2的隔离引入与标准本文的采用范围相匹配。

<a id="正確なコミットから規格sdk資料をまとめるソース配布"></a>
## 從正確的委員會來收集標準、SDK、資料的來源分配

`python tools/package_source.py --edition` 阅读在 Git 中保存的字符,并记录标准版、SDK 版本和命令。指数和检查符号在分布的ZIP内产生。您可以一起接收标准、SDK、工具、所有样品、考试、许可证和进展记录。[接收后使用](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)

在Windows中委托 `4408634` 從兩次生成的285檔案的ZIP完全一致。尺寸 8,016,664 位元,SHA-256 位元 `52022a9bacd434a3d2e1d99fdb93fb4777fc4b152fcecfdaea52ae3a4b8f1063`是的。在展开前,我们将查克萨姆和5.4原典89文件结合起来,并从59个手册和描述样品中确认了156个地方的本地参考点。此重复测试添加到Ubuntu分布CI。SDK 分配候选人[3 环境隔离](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)和[文章参考版CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306927106)是成功。接下来,将标准判断簿和招聘范围合并,并在SDK中检查单个Score和OSTFP的使用程序。

<a id="60のオフライン項目リファレンス"></a>
## 6.0 的非线项目参考

在分布目录版本5中,添加了由相同的15个图表产生的HTML索引和序列单页。每個項目都可以閱讀 JSON Pointer、限制、子計劃、條件分區和参考點。原典 5.4 的其他版本文件也可以从 ZIP 附件中查看。英格兰在阅读中[生成程序](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)可以创建相同的文件。

在 Windows 中,我们独立分析了HTML,并将16页、4222个定义、项目等和5394个链接点结合起来。15个图表的编辑,以前的目录版本4的下载和TypeScript和Python的候选版合适测试成功。页面缺陷、比特变更、重新计算黑客的变化各个测试中发现了不一致。在Windows上推出隔离的RC1的CLI单一测试也以两种语言完成。接下来,将实际分布环境的结果和实施者使用例和应对范围相匹配。

<a id="windowsの配布cliが報告するファイルの照合"></a>
## Windows 分布的CLI报告的文件

分配候选人[CI 46305443007](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46305443007)此后,Ubuntu、macOS的分布测试和C++、Rust的测试成功。Windows 引入了 npm 和 wheel,Lite 的输出内容、SHA-256、长度和媒体类型相匹配。Python 和 Node 将临时目录名称的芯片 `~` 和 `%7E` 因此,Uri的字符串比较失败了。

在引入审查中,将URI返回本地通道,并比较输出前空白、图尔达、`#`、`%` 加入了回归案例。Windows 恢复了相同的文件名从 3 街头标签。内容标识符的比较,如往常所涉及的所有项目。清洁的本地工作树的重新试验因部署文件的阅读权限而被中断。接下来,完成修正后的Windows分发测试,并安排一个可以离线阅读的6.0项目参考。

<a id="汎用sdkの初回配布候補-010-rc1"></a>
## 多功能SDK的初始分配候选人 0.1.0-rc.1

TypeScript 是 `0.1.0-rc.1`Python 的分布数据 `0.1.0rc1` 走向前进。模块名称、CLI名称和公开API保持。npm和wheel的描述列出了当地安装,获得能力声明,单个分数验证的程序。npm 發動的锁檔案中記錄了固定編輯器的獲得和完整性黑客。[TypeScript](../sdk/typescript/README.md)・[Python](../sdk/python/README.md)

Windows 构建,TypeScript 全74 次测试,Python 全64 次测试,19 系列的图书馆编辑成功。在两张SDK的照片中,我确认了相同的SDK版本和5个报价。當地隔離分配測試成功到新的npm和wheel的安裝和版本的合併,在CLI一輪測試中達到180秒的最高限度。此前的标准分配的CI[46303808089](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303808089)于是成功了。接下来,将此SDK候选人从清洁的任务中与Windows、Ubuntu和macOS相结合,并记录每个结果的响应范围和标识符。

<a id="配布目録から読める規格本文"></a>
## 可以从分布目录中阅读的标准文本

目录版4。 `specificationEntryPoint` 它总结了6.0文档版、继承优先顺序、19系列原典、转移、保存和执行的界限。原始方案和规格章可以从相同的 5.4 原始 ZIP 恢复。测试和转换文件以及任何OSTF Tools 草案也包括在离线配置中。在日本语和英语的README中打开相同的入口。[发布的标准版本文](../spec/6.0/SPECIFICATION.md)

在Windows上编译了15个图表,并确认了从本文中解决的所有Markdown链接在配置中,19系列原始路径在固定记录中,拒绝更换输入,并在SDK中转移和恢复。现有版本3的配置也被重新验证。版识别子招聘项目分配验证[CI 46303176593](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303176593)于是成功了。接下来的项目将以初期SDK候选人版本、执行对象、分配包装相匹配的使用程序,并通过隔离安装进行验证。

<a id="d6-101で60の文書版とスキーマ識別子を採用"></a>
## D6-101 采用 6.0 文档版和图表识别器

Core `6.0.0` 和Manifest `2.0.0` 合并、附加6个角色版、新方案10个URI在标准方面确定。在申请版阅读和写作的使用前,不需要重新编写与招聘相关的数据。固定 5.4 和初步草案,各自适用传统版本的组合。[标准的判断](../spec/6.0/DECISIONS.md#5-d6-101--60-のネイティブ識別子)・[机械可读版](../../../../registry/native-migration-draft-1.json)

在Windows上比较了接收后分销目录,并将15个计划和1个许可证的全部记录匹配。在两种配置中,我们将15个滑板的离线编辑。继承19系列的图书检查、草案的18个计划、外部参考65件合并,两SDK的候选版合并考试成功。考验包括使用6个角色同时使用OSTFP,投影到5.4,恢复原始ZIP,并拒绝修改了附件文件的版本的目录。先行[DSP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301752100)和[SDK的五大优惠](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46302412589)分配的CI也成功。接下来,请确保您可以从离线分布的输入中获得 5.4 的 19 系列规则和 6.0 的差异。

<a id="利用先から照会できるsdkの操作と制限"></a>
## 可以从使用前查看的SDK操作和限制

兩個SDK的Implementation Profile 可將單一Lite轉換、Expression 的 Source Tick 列、Note velocity 提案、Portable DSP 直行列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列列主持人除了系列、版本和操作之外,还可以阅读每个索赔的限制。在Windows的源版中,两项声明都符合固定方案,五项报价和所有声明依赖声明一致。[操作列表](../sdk/API_REFERENCE.md#describe-this-implementation)

TypeScript 构建和所有 74 个测试,Python 所有 64 个测试,继承 19 系列的图书馆测试成功。隔离安装后声明一致也添加到分配审计。目前尚未取得新的分配审计结果。接下来的项目将Core、Manifest和附件文件的版本组合与标准本文、图书馆、计划生成相结合,并确定在发行之前可以确定的识别符。

<a id="portable-dspのゲインと整数遅延から音声を出力"></a>
## Portable DSP 的基因和全数延迟的音频输出

48 kHz 斯特里奥的 3 个框架,应用了逆向的 2 倍的基因和 2 个框架的延迟。泰尔插入的5个框架固定版和转换的候选版本也符合预期工作。输出修正量为1、子正常为零。如果输入是无限的,并且在登记过流中,报告了失败的框频道,并只返回之前完成的框。固定案例04的複合圖表被拒絕,以反應範圍之外。[入口图](../../../../examples/sdk/serial-delay.dsp.json)・[兩個SDK的呼叫條件](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

在Windows上,TypeScript构建所有74个测试,Python所有64个测试,固定文件和合同记录的结合,样品DSP的固定图表测试成功。固定版的所有17条合同都有有限的实施路径。整個模組的合適性,Production的混合物,工具和其他DSP节點分別檢查。接下来,将测量操作和限制从SDK的Implementation Profile中获取。观察创作项目的分布CI成功。[分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301049029)

<a id="保存結果の比較から新規observationを作成"></a>
## 从保存结果的比较中创建新的Observation

在固定例子09中,25位元的资产被保留如声明,不符合参考36位元,两位JSON值均等于TypeScript和Python。新的 Observation 记录了运行时间、观察员、环境、比较的资产 ID 和虚假值。将61位的最高限度降至60位的比较,两SDK都拒绝了。原件上有三件。 `not-run` 保持和执行结果添加一件的两种样品的输出通过了固定方案。[TypeScript 或 Node 的例子](../../../../examples/sdk/observe_equality.mjs)・[Python 的例子](../../../../examples/sdk/observe_equality.py)

在Windows上,TypeScript构建的所有73个测试,Python的所有63个测试都成功了。在固定 5.4 SDK 合同中,部分实施为 16 操作。接下来是可携带 DSP 的兼容原始,输入明确的时钟和示例列以计算实际音频输出。条件的比较和生产过程的重新执行仍在继续。此前的Expression解释的CI分发也成功了。[分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46300401463)

<a id="expressionのノート提案と競合を実行レポートに記録"></a>
## 表达的笔记 提议和竞赛执行报告记录

在固定案例03和6.0候选版本中,主持人允许的初始笔记的速度提议为60、保存值为80。相同的值不同2列。 `priority-tie` 作为两个人身份报告,没有返回数字。共14件衍生案例确认了必需列的优先事项、重量平均、双数圆、克兰普、所有Clip和发音位置等。[考试入口](../../../../sdk/fixtures/expression-velocity.json)

在Windows上,TypeScript 构建和所有 72 个测试,Python 所有 62 个测试,固定文件和合同记录都成功了。17条合同中有15项操作部分实施。接下来,实际测量 Reproducibility 的保存结果的比特一致性,并创建观察记录。Portable DSP 的真实排行榜、Expression 播放手表和其他目的地也剩下。雷恩预算的CI分布成功。[分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46299582278)

<a id="固定版と候補版のmusical-expressionレーンを計算"></a>
## 计算固定版和候选版的Musical Expression列

在固定例03和转换的候选版本中,Source Tick的7个案例都用SDK计算。在线形列车上,15、360在0.5、46,080在0.825,在终端61,440没有值。步行列车直到终点前保持了0.5。未知的词汇、预订词汇与矛盾的底限、后续点时刻重复、值范围超越也被发现。Score 的速度保持在 80.在Windows上,TypeScript构建的所有71个测试,Python的所有61个测试,固定文件19系列和89个文件的索引测试成功。[共通入口](../../../../sdk/fixtures/expression-source-lanes.json)

接下来,请使用固定例03的笔记属性、发音位置、多列优先排名、数字地图来寻求笔记的提议。此前提议创建项目的CI在Ubuntu和macOS上成功分发。Source Tick 超限工程的过去执行中,macOS 的分销工作失败,随后的音频手表、合同簿、提案制作项目中分销测试成功。[提出的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46298442609)・[過去的執行](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

<a id="閉じた音楽スナップショットから編集提案を作成"></a>
## 创建编辑建议从关闭的音乐Snapshot

兩個SDK從固定例子08創建了747位的提議,只改變曲名和重視。原始提案的SHA-256 `349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1` 同意,接收者可以从保留的两份目录和资产中重建提议,并确认文件的变更范围。被保护的歌曲名称的更改、未宣布的更改、超越上限1比特的消息被拒绝。在添加或删除 lyrics 的文本资产的另一个例子中,我们将资产声明和文档方面的参考与SDK相结合。[使用方式和传送例子](../sdk/DEVELOPER_GUIDE.ja.md#編集前後のスナップショットから提案を作る)

在Windows上,TypeScript构建的所有70个测试和Python的所有60个测试都成功了。资产的分配食谱是剩余工作。17 条款中有 14 个操作部分实施,Expression 解释、Portable DSP 排序和观察文档创建的 3 个操作未实施。接下来,使用固定例03的词汇、列因解释规则来处理实际计算的值和竞争的证据。前进的音频手表的CI分发成功。[分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46297334499)

<a id="17のsdk契約と公開apiの対応を照合"></a>
## 17 SDK 合同和公开 API 应对

关于资产范围阅读、目录、弗拉格门、交易的准备、审查、确认、破坏、生产工作接收,公开API和执行测试。记录了13个操作的部分实施。编辑提案的创建、表达的解释、可携带DSP的排序和重生可观察文档的创建4个操作仍然存在。如果 SDK 的目标范围与进展记录不同,则符合固定版本 17 操作的测试将失败。[操作其他实施和限制](../sdk/API_REFERENCE.md#sdk-contract-coverage)

在Windows上,TypeScript的全部69个测试,Python的全部59个测试,固定文件19系列、89个文件和合同簿的合并成功。接下来,从两个关闭的音乐幻灯片中,将文档编辑许可范围和保护范围相结合,创建Efficient Exchange的提议原件。原件在固定分配中。 `docs/SDK_CONTRACT.md` §3。[固定版本的开发程序](../baseline/README.md)

<a id="音声素材の時計で秒数上限を照合"></a>
## 音频资产的手表将秒数的最高限度调整到

固定例04转换为候选版,生产 `source-audio` 被绑在48,000 Hz的PCM WAVE,确认最终14,400框符合十倍值0.3秒。在终端的1框中,两SDK区分了1/48,000秒的两个十级上限。超越范围的终端、空区、上限零和Manifest方面的资产 ID 也被通用案例检查。[开发者使用的例子](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)・[共8个案例](../../../../sdk/fixtures/source-frame-limits.json)

在Windows上,TypeScript的构建,Bit合同46考试和Generation Exchange9考试,Python的Bit合同42考试和Generation Exchange5考试取得了成功。固定文件19系列和89文件的参考检查也成功了。候选 API 的范围是包装上连接的全数PCM的资产内时间。此前的分布CI正在在此记录时进行。接下来,关于SDK合同的17操作,解决机械可读的实施状态与现有执行证据的差异。[以前的项目分布](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

<a id="元の譜面と演奏順で異なる長さを比較"></a>
## 与原点和游戏顺序不同长度进行比较

对于候选人Core 6.0.0 的源点和单一有限Visit 的性能点,D6-104 采用了对原始 JSON 的 BPM 和秒的上限进行比较的规则。使用相同的SDK输入,在逆行Visit中,初始480 Tick在分数上是0.48秒,在播放顺序上是0.24秒。速度 改變 0.72 秒左右,最高限度正確 `0.719999999999999999` 超越的也被识别出来。[入口例子](../../../../examples/sdk/decimal-clocks.candidate.ostf)・[具体判断](../spec/6.0/DECISIONS.md#8-d6-104--id時間変換)

在Windows上,TypeScript Building和45测试,Python的41测试,初步草案和候选版本的Skyma SDK集成验证成功。128区和129区之间的边界,得分结束,未宣布的长度,固定 5.4 错误应用被测试。19系列、89档案的固定文件参见。接下来的任务是将音频资产的实际样品率和资产中的源框范围与同一秒的最高限度相匹配。前工程的音乐Snapshot投影在分发CI成功。[分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46295585170)

<a id="親プロジェクトから音楽スナップショットを作成"></a>
## 从父母项目创建音乐幻灯片

兩個SDK都實施了固定5.4投影。保留 Score、Production、Expression、DSP 和其附属性,除了生产、可再生、交换历史和历史专属资产。结果将返回原来的ZIP和错过的路径。如果音乐文档和历史参考相同的DSP函数,确认该函数的完整工作和音乐侧的束缚仍然存在。保留父母的投影,包括未知的辅助文件和未定义的扩展。[样品](../../../../examples/sdk/musical_snapshot.mjs)・[四个合值](../../../../sdk/fixtures/musical-snapshot-projection.json)

在Windows上,TypeScript Build 44测试和Python 40测试成功。固定例子03、09、10、12的输出ZIP的SHA-256在两种语言中相匹配。例10的执行样本留下了11名成员的父母8名成员,并创建了编辑开始的目录。预先准备的Snapshot目录的CI也成功了。下面是M5的时间比较,6.0候选人评分中的十级边界、有限Visit的合适例子和固定版Offer的比较结果。[此前的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46294597637)

<a id="準備済み音楽スナップショットをトランザクションの起点にする"></a>
## 准备好的音乐扫描,让交易的起点

兩個SDK從固定例10的內部ZIP創建了3589位音樂目錄,並以相同的SHA-256開始交易主機。创建生成背景和目录的创作,共通了音乐文档和资产的属性检查。接收方,还剩下生成、重复性、交换历史的目录 `musical-snapshot` 拒绝宣言。[使用两种语言的例子](../sdk/DEVELOPER_GUIDE.ja.md#音楽スナップショットを編集の起点にする)

Windows TypeScript Build 43 测试,Python 39 测试成功。包括生產歷史的父母,重新黑客錯誤的目錄,不屬於的資產被檢查。接下来,分类父母的历史记录和资源,并创建一个独立的幻灯片,保留了使用音乐文档的资产。直前的转移目录项目在CI成功。過去的 `186692c` MacOS 考試再次進行,但候選人計劃的時間外。在后续委员会中,同样的分配测试成功。[所有项目转移目录的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46293137454)・[過去的重新執行記錄](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827/job/141437162467)

<a id="固定54の全プロジェクトから転送目録を作成"></a>
## 创建固定 5.4 的所有项目的转移目录

兩個SDK從固定版本的六個OSTFP例中識別了所有成員,並創建了Efficient Exchange 1.0.0的BoundInventory。在例04中,除了原来的ZIP之外,该目录本质为3540个字节和传输记录为838个字节。两种语言的SHA-256列表一致。任何未知文件的原始保留、未知必备文件、外部资产、超大小拒绝也被检查。[API 和使用例子](../sdk/DEVELOPER_GUIDE.ja.md#ostfp全体を転送する目録を作る)

在Windows上,TypeScript Build 42测试,Python的38测试,19系列和89文件的参考测试成功。还添加了分配包的考试对象。接下来的资产范围回应的CI成功了。接下来的任务是检查Score、Production、Expression、DSP和资产的属性,并创建传输目录。[资产 范围 回复 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291995063)

<a id="許可された素材からefficient-exchangeの範囲要求に応答"></a>
## 从允许的资产回应Efficient Exchange范围要求

兩個SDK `readBlobRange`／`read_blob_range` 實施了。主持人对客户的访问权进行评估,SDK 确认并回复了完整资产识别、半开放间隔和支票的 SHA-256。答案的尺寸,包括JSON和Base64预算,如果超越上限,在获得资产之前拒绝。[使用例子](../sdk/DEVELOPER_GUIDE.ja.md#許可した素材の一部を返す)

在Windows上,TypeScript Build 41测试和Python 37测试成功。固定例08的答案ex-004和ex-010在两种语言都与原始值相匹配。空资产、不允许要求、选择区外的变更和答案大小1比特差异也被确认。接下来,从完整的项目描述开始创建固定1.0的Inventory。生產入口工程的CI成功。在之前的项目的macOS分布工作中,由于候选人测试达到15分钟的时间外,重新执行了失败工作。[生成入口工程的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291309849)・[重新执行目标](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827)

<a id="候補パッケージの生成入力を照合"></a>
## 加入候选人包装的输入

兩個SDK都選擇了Manifest 2.0.0的活性生成背景,並且可以檢查已解決的依賴資源、背景原件和外部ZIP識別符。在两种语言中,可以重新测试包含相同背景的不同字符的ZIP,并拒绝使用旧的ZIP识别器重启。如果指定了重复性主张ID,如果有未解决的外部资产,则也被拒绝输入第一草案。[標準](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#アクティブな要求と結果の設計案)・[使用例子](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

Windows 候选集成测试、TypeScript 构建和 40 个测试、Python 的 36 个测试成功。Python 第一草案的生成结果由依赖检查飞行的编辑回归检测到现有测试,恢复呼叫位置并重新运行。此前的报告/替代音源工程也在CI成功。下一篇:SDK合同 `readBlobRange` 需要的访问许可证,完整的职位识别,范围和查克检查处理在两种语言。[此前的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46290484426)

<a id="解釈レポートと代替音源の申告を継承"></a>
## 翻译报告和替代音源声明的继承

Expression 的解释报告和证据资产 ID 和 Portable DSP 的替代音源的关系和基础在候选方案中恢复到固定 5.4 相同的结构。5.4 保存的替代音源在两个 SDK 中打开,可以获得作者声明的关系和基础。例05的关系接近,基于创作者声明的输入,两SDK返回了相同声明和原来的相同选择区。[標準](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)・[SDK 示例](../sdk/DEVELOPER_GUIDE.ja.md#保存された代替音源の申告を表示する)

在Windows上,TypeScript Build 40测试,Python的36测试,候选方案和SDK的集成测试成功。未知的报告依据、重复的证据ID、未定义的音效等值,斯基玛拒绝了。实施报告的结构使用测试输入,没有音频测量。第一草案的重生物19文件与前版相匹配。接下来,我们将处理在生成要求中使用的候选OSTFP的活跃背景和输入识别。

<a id="expressionとportable-dspの未知の拡張を原本で受け渡す"></a>
## Expression 和 Portable DSP 的未知扩展

候选人计划恢复了 5.4 文档路线和 DSP 图的名称空间扩展。TypeScript 中的 `readOstfpDocumentBytes` 和Python。 `read_ostfp_document_bytes` 将其与Manifest宣布的准确通道和SHA-256相匹配,并返回文件和包装的原件。适用版是固定 5.4、第1草案和6.0候选人3组。[斯基玛的差异](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)・[使用SDK的例子](../sdk/DEVELOPER_GUIDE.ja.md#未知の拡張を含む同梱文書を取り出す)

在Windows上,TypeScript Build 40测试,Python的36测试,候选人的本地/公开候选人ID的图表测试和SDK集成测试取得了成功。固定例03、04、05 创建的 3 包中,包含了扩展的原始保留和对未确认意义的编辑的拒绝。错误的黑客、通道大字小字的宣言冲突以及不同版本的组合,两SDK都拒绝了。此前的分布记录v2已通过CI。接下来,我们将重新审视Expression报告和DSP替代音源声明中剩下的试用时间限制,并与证据处理相结合。[此前的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46288907781)

<a id="インストール済みsdkの機能宣言を配布記録に収録"></a>
## 安装的SDK功能声明存储在分发记录中

分布验证记录 v2 将从 npm 和 wheel 获取的 Implementation Profile 单独存储,并在离线上连接 SHA-256 、实施 ID 和 SDK 版本。在Windows中,TypeScript的816位和Python的804位,以及两个档案,候选方案和目录的播放相结合。拒绝改变一个字节和更新黑客并更换语言的例子。旧记录v1可以作为历史验证,并在要求现有记录的模式下被拒绝。Windows 记录在工作树上获得,其中包括更改。

此前的报价选择也通过了Ubuntu MacOS的分布和原始测试。接下来,我们将安排在Expression和Portable DSP中继承的扩展结构,以及两种语言的API,将未解释文档作为原始提取出来。[以前的项目CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286976383)

<a id="ホストが要求する操作を一つのofferで照合"></a>
## 主持人要求的操作以一个报价进行处理。

兩個SDK `selectOffer`・`select_offer` 實施了。主机可以同时指定模块合同版、文档版、操作、功能ID和上限。声明中记录的依赖关系也确认,并返回满足条件的第一份报价和之前审查的候选人的诊断。未知的私有功能未能解决。在固定例子中,不能选择第一次满足可在本地缩短的报价和仅查看的报价。[四个报价的样本](../../../../examples/sdk/implementation-offers.json)・[主持人的代码](../sdk/DEVELOPER_GUIDE.ja.md#複数のofferから選ぶ)

在Windows上,TypeScript构建和40个测试,Python的36个测试,候选方案集成测试成功。样品通过了固定Implementation Profile 1.0.0 图表。此前的功能宣言API是Ubuntu和macOS的两项工作成功。接下来,将候选标准的版本结合和SDK处理的文件和操作的响应范围从分配物中提取。[以前的项目CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286053902)

<a id="sdkに対応する変換方向を問い合わせる"></a>
## 问 SDK 应对转换方向

兩個 SDK 的公開 API 將返回 Implementation Profile 1.0.0 的字符串,以識別被召喚的實施。第一個供應處理單一的Lite 1.0.0和Core 5.4.0的雙方向轉換。可以阅读声明的转换方向、对象版、限制、自我宣言的理由。申请人直接提交 6.0.0 得分的请求将不适用于此报价。[API](../sdk/API_REFERENCE.md#describe-this-implementation)・[使用例子](../sdk/DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

在Windows上,TypeScript的构建39测试,Python的35测试成功。在候选方案集成考试中,两SDK的输出以固定方案进行验证,并与不同的实施ID和共同的claim、offer、依赖关系相匹配。在同一考试中,也进行了固定例的开发和严格缩写。此前的目录v3也成功了Ubuntu MacOS的CI。接下来,主持人要求的个性化功能ID与所选择的报价中的索赔相匹配。[此前的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46285527974)

<a id="候補配布物だけで固定版の規範を照合"></a>
## 只需配件,就符合固定版本的规则。

候选人目录 v3 包括 5.4.0 的官方 ZIP、合并锁和标准计划。Windows 独立创建的 2 个目录在字符单元中相匹配,并在 10 个 ZIP 序列中对 7 种和 60 个文件进行了离线验证。ZIP 被修改并指定错误定义的拒绝,旧目录 v2 被下载,候选方案和SDK 两者考试也被确认。[候选人分配的组成](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

此前的固定版本交换格式也成功了Ubuntu和macOS的四个工作。接下来,第三方主持人向SDK询问的功能声明和声明所指的实施和验证范围相匹配。正式标准的活跃文件合并和公开SDK的响应范围仍在制定中。[此前的CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284867214)

<a id="独立交換形式の版とスキーマを60候補に結合"></a>
## 将独立交换格式的版本和方案结合到6.0候选人

Plugin Context、Generation Exchange、Implementation Profile、Lite 和 Efficient Exchange 将适用于 5.4 固定方案的 ID 和版本定义,并将其列入机械可读的图书馆。我们将7种类型的文件,包括转换报告和转换记录,连接到每个路径或定义。例如,08、13从目录中提取了个别的消息,其中2个插件检查了前班特的哈什和长度。[標準與應用表](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

在Windows上,我们已经在线注册了10个原来的图表,并结构验证了60个文档和消息。每個版本 `6.0.0` 被取代的对比和仅在Plugin Context中将目标Score转换为6.0.0的对比被拒绝。候选人计划的TypeScript、Python考试,19系列和89名会员的记录测试也成功了。此前的代码重复修复在Ubuntu MacOS的分布CI中成功。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284094661)

接下来,我们将能够从正在舞台的候选人分布中参见这台机械可读书簿和固定版本的原典和计划。正式版本的活跃文件和公开SDK的操作范围是持续的挑战。

<a id="コードのない小節を含むliteを厳密に往復"></a>
## 密切导航Lite,包括无代码的bar

開發原則 `["C","G",null,null]` 4 巴,但旧SDK是错误的 `["C","G"]` 被重复选为候选人,因重新部署时不一致而拒绝转换。在两种SDK中,仅在候选周期中排除字符串时,修正以确保所有代码都显示在相同的位置关系和标签上。可以按固定规格返回有效输入。[使用例和规则](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#厳密なlite書き出しの拒否)

在Windows上,每個SDK都將從無代碼、C、G 創造的所有 9 840 條路線與獨立最短周期計算相結合,並確認重新開放的Score 的邏輯價值一致。TypeScript 构建`bytes.test.mjs` 38个Python `test_bytes.py` 已有34件。在分布测试中,添加了5个输入案例。

前工程 `b467acb` 在Ubuntu 24.04和macOS 15的分离npm轮子转换器可以确认三种形式的官方例子损失,明确的拉珀转换,保持现有输出。包括原住民候选人在内的4个工作成功。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46283592041)

在下面的项目中,将与标准相匹配,包括如果一个固定版本的方案定义了多种文档形式,如Lite本体和转换报告,并与6.0相结合的独立格式的识别和参考解决方案。

<a id="プロジェクトidを保持するostfplite変換を両converterに追加"></a>
## 保持项目 ID 的OSTFP→Lite 转换添加到两个转换器

TypeScript 和 Python 的 SDK 还会返回转换报告,即使无法指定拉珀专用 ID。`ostf-convert collapse-package-lite` 保持项目ID的默认状态。在Windows上发布了官方例子03的结果,CLI的两份报告都一致。在固定版本的例子06中确认了游戏指示、表达文件和项目识别损失。最小拉珀可以通过ID的清晰表示产生正规Lite,并在指定现有输出的重新运行中保留了存储的比特。成功和拒绝的报告与固定版本的共同定义和Lite计划相结合。[执行例子](../examples/sdk/lite-expansion.md)

在Windows上,TypeScript的构造和SDK的相关测试都经过了。直前同行文件 `f5a1828` 其分配也成功了。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282894634)

接下来,请确保有效的Lite,包括没有代码的条纹,能够进行扩展和严格的逆转。

<a id="lite書き出しで失われる同梱文書をmanifestの順に特定"></a>
## 以小写出失去的同包文件在Manifest的顺序确定

兩個SDK都以固定OSTFP的嚴格Lite轉換 `manifest.json` 是的 `/documents` 除此之外,还会返回无法转换的各文档的路径。固定 5.4.0 的官方例子03 `expression.json`第04章 正式 `production.json`、`dsp.json`、`example.json` 我确认了。每个项目都指的是整个文件,报告中的SHA-256和工作主管符合输入ZIP。补充文件63件和64件,可以区分诊断仅超过64件的最高限度。[使用例子](../examples/sdk/lite-expansion.md)

在 Windows 中创建 TypeScript`bytes.test.mjs` 38 和 Python `test_bytes.py` 34件成功了。此前一份记录和MIDI损失应对成功了Ubuntu 24.04和macOS 15的分布和原住民候选人4个工作。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282177317)

接下来,如果呼叫源保持旧项目的识别信息,则将与官方例06所示的游戏指南、表达文档和项目识别的三种损失相同输入。

<a id="記譜とmidi制御イベントをlite損失として個別に報告"></a>
## 记录和MIDI控制事件作为Lite损失单独报告

即使您可以保持相同的笔记,Lite 也无法记录乐器的部分表或 CC64 的支持笔记。兩個SDK `/notation` 為 `notation-data`、`/tracks/0/clips/0/midiEvents` 為 `midi-expression` 修正以返回。Windows 已通过了两种语言的单一包密切转换测试。输入案例是通过公开转移API成为候选核心,并完成了使用15个区域配置和公开预定配置的计划的测试。[共入考试](../../../../sdk/fixtures/lite-collapse-cases.json)

直前 `ade0410` 添加的隔离npm轮的Lite测试在Ubuntu 24.04和macOS 15的分布工作成功。原住民候选人的两份工作也成功了。`STATUS.json` GitHub 存储状态与远程开发的现实相匹配,明确了正式发布的存在。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46281624693)

接下来,在OSTFP 中包含Production 或Expression时,可以从整个包的拒绝报告中识别对象文件和意义的范围与固定版本的Lite转换规则相匹配。正式发布的剩余工作包括规范本文和版确认、公开SDK的响应范围决定、对象分配物的验证。

<a id="ostfp全体のlite書き出しで失われる位置を照合"></a>
## OSTFP的整个Lite写作中失去的位置

只有在宣言中存在的标题。 `manifest.json` 是的 `/title` 為 `unsupported-field` 作为报告,我修正了两个SDK。在同一份报告中 `arrangement/melody.ostf` 多条轨道,或 lyrics 文档和句子的损失可以通过位置获得。拒绝报告的 SHA-256 和 班长 与整个输入 ZIP 一致。在Windows上,TypeScript构建和严格转换2测试,Python兼容2测试成功。

在分布审计中,从npm和wheel进行这些4个考试。Python 测试也符合实际上下载的模块的位置。前段 `d4ec448` 在Ubuntu和macOS的4个工作中成功。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46280953809)

以下确认包括此更改的委托员的隔离分配评估和严格的Lite写作中包含记录或MIDI表达的损失分类。正式标准版本连接和SDK发布对象操作的确认仍在继续。

<a id="liteで保持できないトラック歌詞サブタイトルを特定"></a>
## Lite 无法保留的 track ・ lyrics ・ 标题识别

兩個SDK的嚴格Lite轉換,兩個 track `/tracks` 為 `multiple-tracks`以日本语的lyrics和翻译为不同的文件,例如: `/lyrics/documents` 和 `/lyrics/phrases` 為 `lyrics-structure` 修正以返回。以前,无论如何 `unknown-required-semantics` 是的。保留了现有结构上的拒绝、输入识别信息、不产生输出条件。[两种语言共用考试入门](../../../../sdk/fixtures/lite-collapse-cases.json)

添加子标题在编辑API的候选人Core,然后投影到5.4,然后尝试了严格的Lite转换。两种语言的拒绝报告都符合所有条款,固定版本的计划。 `$defs/ConversionReport` 经过了。对象在投影后固定核心,位置 `/song/subtitle`是的。在Windows中与TypeScript的构建相关的严格转换测试,Python `test_bytes.py` 34个候选人斯基马测试成功了。一前一 `dc02dd2` 在Ubuntu、macOS的分布和原住民候选人的总数4个工作成功。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46279527128)

接下来,对OSTFP的Score成员进行同样的Lite损失分类检查,并确保同时产生的Manifest方面损失和每个文件的位置保持独立。

<a id="19系列の候補対応表とliteからの往復"></a>
## 19系列候选人答案表和从Lite的旅程

关于从固定 5.4.0 继承的 19 系列,将候选人使用的文档版、固定版交换范围、保存和转移处理总结为兼容性文件。`tools/check_conformance_inventory.mjs` 全19系列版、系列过缺、固定配件共89名成员。[相容的文件](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

日本语 lyrics 和 分数 时刻 的固定Lite 例子 `examples/01-song.ostfl.json` 它在两种SDK上部署和转换,候选人Core 2,459 位字符在两种语言中相匹配。逆投影的固定核心和严格的Lite转换后重新部署的核心也符合工作。在Windows上进行了15个方案的候选测试,并在本地配置和公开安排都成功。转移修正 `f6f51a0` 隔离分布和原住民候选人也成功了Ubuntu macOS。[分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46278913014)

接下来,在候选人编辑的Score中没有不能用Lite表达的项目的情况下,严格逆转的诊断位置和原始保留将以两种语言相匹配。正式发布判决将留下各系列规则差异、公开识别和SDK的响应操作的确认。
