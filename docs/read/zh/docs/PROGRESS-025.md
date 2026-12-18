<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-025.md)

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

[全部记录](PROGRESS.md) · 2401–2500

<a id="モノラルトラックからステレオbusへの経路をvisit編集で保持する"></a>
## 在 Visit 编辑中保留单声道音轨到立体声总线的路由

将一条单声道和一条立体声音轨送入立体声检测器总线。Windows 上的 JavaScript 和 Python 参考宿主在同一个 OSTFP 上用等幅复制和等功率居中声像对比了 110 帧。保存和撤销保留通道数和路由。直接连接检测端口仍须匹配通道数。

<a id="モノラルの検出用busをvisit編集で保持する"></a>
## 在 Visit 编辑中保留单声道检测器总线

先将两条单声道音轨汇入单声道总线，再进行硬削波。Windows 上的 JavaScript 和 Python 对比了 110 帧，验证二种检测取样与旁通。将一条音轨在重复段静音后，另一条仍有信号。保存和撤销保留 WAV 与路由。

<a id="sendのゲインと有効状態をvisit編集で保持する"></a>
## 在 Visit 编辑中保留发送增益和启用状态

验证了保存时禁用、播放时启用的发送。按原始 Source Tick 求值时，发送在跳转目的地开启，在重复段开头再次关闭。Windows 上的 JavaScript 和 Python 参考宿主对比了 110 个立体声帧的阶梯和线性发送增益。保存清除覆盖的结果时保留两条自动化轨道，撤销恢复原始 OSTFP。

<a id="sendで検出用busへ送る経路をvisit編集で保持する"></a>
## 在 Visit 编辑中保留送入检测器总线的发送

保留音轨到主控的主输出，并将发送接入检测器总线。Windows 上的 JavaScript 和 Python 参考宿主对比了 110 个立体声帧。发送增益作用于两种取样，音轨推子和声像仅作用于推子后发送。静音音轨或禁用发送会移除该路贡献。保存清除重复段覆盖的结果并撤销时，发送和独立主输出保持不变。

<a id="入れ子のbusを通る検出経路をvisit編集で保持する"></a>
## 在 Visit 编辑中保留经过嵌套总线的检测路径

将两条音轨送入内层总线求和并硬削波，再在外层总线加入第三条音轨。内层总线的推子、声像和静音只作用于该分支。Windows 上的 JavaScript 和 Python 参考宿主对比了 110 个立体声帧以及保存和撤销，并保留内层总线的自动化。循环路由会被拒绝。

<a id="3本以上のトラックが入る検出用busをvisit編集で保持する"></a>
## 在 Visit 编辑中保留三条或更多输入音轨的检测器总线

将三条音轨直接送入一条检测器总线。第三条仅送到右声道，静音后恢复双输入对照。Windows 上的 JavaScript 和 Python 宿主验证了重复段显式静音、保存和撤销，以及两个压缩器读取同一总线上不同的取样点。超出检查预算的路由会被拒绝。

<a id="検出用busで合流後にかけるエフェクトをvisit編集で保持する"></a>
## Visit 编辑中保留检测器总线求和后的效果

将两条音轨求和后，在检测器总线上应用硬削波。Windows 上的 JavaScript 和 Python 对比了 110 个立体声帧，验证结果不同于对各输入分别削波。总线效果送达两种取样，总线增益与声像仅影响推子后取样。保存清除覆盖的结果时保留路由与图，撤销恢复原始 OSTFP。

<a id="bus入力の直列エフェクトをvisit編集で保持する"></a>
## 在 Visit 编辑中保留总线输入的串联效果器

在直接输出到总线的音轨上串联增益和硬削波。逆序处理会改变检测器信号。旁通增益时与仅硬削波的对照一致。Windows 上的 JavaScript 和 Python 对比了 110 个立体声帧。清除重复段选择并保存时保留效果器顺序和图，撤销可恢复原始 OSTFP。

<a id="bus入力のfirで参照wavとフィルター履歴を保持する"></a>
## 保留总线输入 FIR 的 WAV 绑定和滤波历史

把左右系数不同的两抽头 WAV 绑定到其中一条总线输入音轨的 FIR。Windows 上的 JavaScript 和 Python 对比了跨源时间跳转及重复段的 110 个立体声帧。将该音轨在重复段设为静音后，FIR 多使用一帧的先前样本，另一条音轨继续播放。保存清除覆盖的结果并撤销时，WAV 字节和绑定保持不变。缺少绑定或超出检查预算会拒绝编辑。

<a id="bus入力のエフェクトとフェーダーの順番をvisit編集で保持する"></a>
## 在 Visit 编辑中保留总线输入的效果器和推子顺序

直接输出到总线的音轨可使用一个受支持的 Portable DSP 效果器。Windows 上的 JavaScript 和 Python 参考宿主按硬削波、音轨增益及声像、总线求和的顺序处理，并对比了 110 个立体声帧。清除重复段选择后仍保留效果器图与设置。撤销恢复原始 OSTFP。

<a id="busへ入力するトラックのゲインとパンをvisit編集で保持する"></a>
## 在 Visit 编辑时保留总线输入音轨的增益和声像

将直接输入总线的音轨的阶梯和线性自动化应用于求和之前，并确认两种检测器取样中均只有该音轨的信号发生变化。Windows 上的 JavaScript 和 Python 参考宿主对比了 110 个立体声帧。清除重复段选择后，两套 SDK 生成相同的保存候选文件。撤销逐字节恢复原始 OSTFP。

<a id="busのゲインとパンのオートメーションをvisit編集で保持する"></a>
## 编辑 Visit 时保留总线增益和声像自动化

针对直接连接侧链的总线，在原始 Source Tick 上核对了阶梯式和线性增益与声像自动化。Windows 上的 JavaScript 和 Python 宿主对比了 110 个立体声帧，确认控制只应用于推子后信号。清除重复段选择产生了相同的文件，并保留两条自动化轨道和素材。撤销恢复了原始字节。

<a id="busのフェーダー前の信号とミュートの扱いを検証する"></a>
## 验证总线推子前信号及静音策略

两条音轨直接汇入总线时，Visit 编辑现在也能保留推子前连接。Windows 上的 JavaScript 和 Python 参考宿主对比了全部 110 个立体声帧，确认总线增益与声像只影响推子后信号。总线静音会断开主输出路径，检测器信号按连接设置保留或切断。在保留检测信号的连接上清除了重复段的选择并保存，撤销可以恢复原始 OSTFP。

<a id="bus経由のサイドチェーンを保ったままvisitのテイクを編集する"></a>
## 保留总线侧链并编辑 Visit 的演奏选择

两条立体声音轨直接输出到总线时，Visit 编辑可以清除重复段的演奏选择，也可以设置显式静音。Windows 上 JavaScript 和 Python 生成的候选文件逐字节一致。清除覆写后，检测器和压缩器输出与保存的默认演奏一致。带修订检查的保存和撤销可以恢复原始 OSTFP 的精确字节。嵌套总线输入会被拒绝。

<a id="2本のオーディオトラックからbus経由でサイドチェーンへ送る"></a>
## 通过总线将两条音轨送入侧链

保存后的 OSTFP 将两条音轨的输出送入总线，再将推子后的信号传给压缩器检测器。更换重复段中一条音轨的演奏会改变检测信号。将它静音后，另一条音轨仍有信号。Windows 上的 JavaScript 和 Python 参考宿主对比了全部 110 个立体声帧的检测信号与压缩器输出。在这次测试时，Visit 编辑 API 仍会拒绝清除该总线路由上的选择。[复现测试](../../../../tools/check_production_wave_binding.py)

<a id="線形オートメーションの最初と最後の制御点を検証する"></a>
## 验证线性自动化的首个和最后一个控制点

首个声像点之前使用保存值，越过最后一个推子点后保持该值。测试核对包括播放源跳转与重复的全部 110 帧，确认声像不在首个控制点之前渐变，推子不在最后一个控制点之后继续变化。保存、重新打开和撤销均保留两条自动化轨道。

<a id="線形フェーダーとパンをvisitのフレームで照合する"></a>
## 逐帧验证 Visit 的线性推子和声像

参考宿主将各输出帧映射到原始 Source Tick，并核对增益与声像的线性插值。播放跳转后，曲线使用目标位置的时间值。重复播放从其首个输出帧对应的时间恢复。清除 Comp 覆盖设置后保存、重新打开和撤销，均保留两条轨道。

<a id="段階式フェーダーとパンを同じサイドチェーンで使う"></a>
## 在同一侧链来源上使用阶跃推子和声像

参考宿主在每次 Visit 的原始 Source Tick 处计算声像和推子。推子增益从一半变为单位增益的区段，推子后检测信号的振幅是只改变声像的对照信号的两倍。推子前的信号一致。清除覆盖设置、保存和撤销均保留两条轨道。

<a id="visitの元の時刻でサイドチェーンのパンを評価する"></a>
## 在各 Visit 的原始 Source Tick 处计算侧链声像

每次播放均在原始 Source Tick 处计算阶跃声像。播放源跳转时应用中间变化，进入重复段时恢复初始值。变化仅影响推子后取样。清除覆盖设置、保存和撤销均保留自动化。

<a id="保存したパンをサイドチェーンの読み取り結果に加える"></a>
## 在侧链读取结果中提供已保存的声像

侧链读取结果提供已保存的来源声像。参考宿主确认，向右调整声像只会降低推子后左声道电平，推子前的信号不受声像和推子影响。清除 Visit 覆盖设置和撤销操作均保留声像。

<a id="左右別のwav係数でサイドチェーンを処理する"></a>
## 使用左右独立的 WAV 系数处理侧链

两个 SDK 从立体声 WAV 的指定窗口读取分声道 FIR 系数，对比逐声道卷积和压缩器应用于两侧的共同增益。测试覆盖清除 Visit 覆盖设置、静音，以及保存和撤销时保留 WAV 与路由。需要独立立体声系数时，引用单声道 WAV 会拒绝编辑。

<a id="wavの指定フレームを使うサイドチェーンのfir"></a>
## 对侧链 FIR 使用 WAV 帧窗口

从 OSTFP 内保存的 WAV 中间读取两帧作为系数，复现了内联版本的输出。清除 Visit 覆盖设置并保存后，仍保留 WAV 的原始字节。帧范围、采样率或声道数与声明不符时拒绝编辑。

<a id="ostfp内の係数ファイルを使うサイドチェーンのfir"></a>
## 使用 OSTFP 内的系数文件进行侧链 FIR 处理

Manifest 引用的系数文件产生了与内联系数相同的检测信号和压缩器输出。保存清除 Visit 覆盖设置后的项目时保留了系数文件的原始字节，撤销恢复了原始 OSTFP。缺少绑定、系数数量不符或系数非有限时拒绝编辑。

<a id="firを経由するサイドチェーンでvisitの境目を検証する"></a>
## 验证侧链经过 FIR 时的 Visit 边界

两个 SDK 对双抽头 FIR 的检测信号进行了核对。上一采样对播放跳转和重复边界处的输出有贡献。第二次 Visit 静音时，该成分仅保留在首帧。测试验证了清除设置后的保存、重新打开和撤销，以及拒绝超过验证上限的系数。

<a id="送信元のハードクリップとフェーダーの順序を検証する"></a>
## 验证源轨道硬削波与推子的顺序

已验证的路由依次应用固定增益、硬削波和推子，再将检测信号送入压缩器。调换效果顺序或先应用推子都会改变检测信号。清除第二次 Visit 的 Comp 覆盖设置时，保留已保存的设备顺序和路由。

<a id="固定ゲインを通るサイドチェーンのvisit編集"></a>
## 编辑经过固定增益侧链的 Visit

源轨道的固定增益应用于推子前和推子后取样。参考宿主核对 4 倍增益、减半的推子增益和效果旁路，并对清除第二次 Visit 的 Comp 覆盖设置执行保存、重新打开和撤销。

<a id="左右で異なる検出信号を使うサイドチェーンのvisit編集を検証する"></a>
## 验证左右侧链信号不同的 Visit 编辑

立体声检测信号在第一次 Visit 的峰值位于左声道，第二次位于右声道。两个 SDK 的全部 110 帧一致，并用每帧的最大峰值计算同时应用于左右声道的增益。测试覆盖清除第二次 Visit 的设置、静音、保存和撤销。单声道路由连接到立体声检测器时，两个 SDK 都拒绝编辑。

<a id="サイドチェーン付きのvisit別comp指定を解除する"></a>
## 清除带已保存侧链的 Visit Comp 覆盖设置

清除第二次播放的 Comp 覆盖设置时，保留由另一条 Audio Track 通往压缩器的路由。保存和撤销均保留该路由。测试核对第二次播放时检测信号和输出的变化。必需的检测连接被停用时会拒绝编辑。

<a id="外部の検出信号でportable-dspコンプレッサーを実行する"></a>
## 使用外部检测信号运行 Portable DSP 压缩器

串行渲染器现可接收端口 ID 和检测 PCM。参考宿主使用从 Visit 组装的检测信号，并核对两个 SDK 的全部 110 帧压缩器输出。测试验证拒绝错误端口、长度不匹配及缺少必需输入，并在检测到非有限样本时返回故障之前的完整帧。

<a id="visitごとにサイドチェーンへ送る検出信号を確認する"></a>
## 核对每次 Visit 送入侧链的检测信号

参考宿主沿着保存的侧链路由找到另一 Audio Track 上的 Portable DSP 压缩器检测端口，并从每次 Visit 所选的 WAV 组装输入。测试比较了推子前后、跟随静音、连接禁用，以及仅第二次 Visit 静音的结果。两个 SDK 在每种状态下的全部 110 帧检测信号一致。

<a id="エフェクトチェーン付きのvisit別comp編集を保存undoする"></a>
## 保存和撤销带效果链的指定 Visit Comp 编辑

参考宿主预览并保存了在四插槽效果链 OSTFP 中清除 Comp 覆盖的编辑，并在撤销时精确恢复编辑前的 OSTFP。两个宿主重新打开每种结果，包括并发静音编辑先保存的情况，并核对设备顺序、旁路、DSP 引用和全部 110 帧 PCM。

<a id="visit再生でエフェクトの順序とバイパスを保持する"></a>
## 在 Visit 播放中保留效果顺序和旁路设置

对含增益、硬削波和 FIR 的 Audio Track 编辑指定 Visit 的 Comp 后，仍保留已保存的设备顺序和旁路设置。两个参考宿主都按该顺序处理，并直接通过旁路插槽。全部 110 帧一致；调换顺序或取消旁路都会改变输出。

<a id="繰り返すvisitの全区間を保存済みのfirに通す"></a>
## 让重复的两次 Visit 全程经过已保存的 FIR

参考宿主为两次 Visit 使用连续输出时钟，将选中的房间录音送入已保存的双抽头 FIR。测试确认在硬切和重复边界处，前一个样本仍会影响 FIR 输出。与未经处理的立体声轨道混合后，默认录音、另一录音、静音和清除覆盖的全部 110 帧 PCM 在两个 SDK 中一致。

<a id="audio-trackのportable-dspエフェクトを保持してvisitを編集する"></a>
## 编辑 Visit 时保留 Audio Track 的 Portable DSP 效果

保留已分配给 Audio Track 的 Portable DSP 效果时，现可设置指定 Visit 的 Comp、静音或清除覆盖。参考宿主解析已保存的设备和图，从选定 WAV 的 Visit 起始位置读取一帧并传给 FIR。两个 SDK 在默认、另一录音和静音状态下的输出一致，图与轨道的声道数不匹配时拒绝编辑。

<a id="fir素材と証跡を保持してvisit別compを保存undoする"></a>
## 保存和撤销指定 Visit 的 Comp 编辑并保留 FIR 素材与证据

参考宿主在包含固定 WAV FIR 图的 OSTFP 中保存并撤销了已审阅的指定 Visit Comp 编辑。两个宿主重新打开保存后的变更、撤销恢复的归档和并发编辑的结果，并核对 Comp 选择、FIR 资源及输出。即使包证据已更新，DSP 文档引用了过期的 Production 摘要也会阻止重新打开。

<a id="独立したportable-dspグラフを保持してvisitを編集する"></a>
## 编辑 Visit 时保留独立的 Portable DSP 图

对于仅有一个主输入且不连接 Production 设备的增益或 FIR 图，现可在 OSTFP 中设置和清除指定 Visit 的 Comp。两个 SDK 均运行了使用固定 WAV 核的 FIR，并核对编辑前后的素材引用和输出样本。写入器会拒绝带侧链输入或缺少必需 Production 引用的图。

<a id="スコアを対象とするexpressionレーンを保持してvisitを編集する"></a>
## 编辑 Visit 时保留以 Score 为目标的 Expression 轨道

为含有以整首曲目或 Core 轨道为目标的 Source Tick Expression 轨道的 OSTFP 增加了指定 Visit 的 Comp 设置和清除操作。两个 SDK 在编辑前后读取轨道，确认目标与插值结果一致。直接引用音频区域的轨道仍需通过独立编辑约定处理对当前输出的依赖。

<a id="visit別compの変更を証跡付きで保存undoする"></a>
## 保存和撤销带包证据的指定 Visit Comp 编辑

对于包含包证据的 OSTFP，SDK 在历史中保留已审阅的原始文件，并为设置或清除 Comp 后的 Manifest 重新签发证据。测试核对了附属文档的 Production 引用，并通过两个参考宿主的保存和撤销逐字节恢复了编辑前的 OSTFP。测试还涵盖缺少审阅信息和证据 ID 不完整的情况。

<a id="付随文書を保持してvisit別compを指定解除する"></a>
## 保留附属文档并设置或清除指定 Visit 的 Comp

在 Expression 和 Portable DSP 仅声明资源的 OSTFP 中，现可设置和清除指定 Visit 的 Comp。现有的 Production 引用摘要会更新，未引用 Production 的附属文档保留原始字节。两个 SDK 生成了完全一致的 OSTFP，并保留共享资源、Score 和 WAV。

<a id="visitの無音指定を保存済みプロジェクトで解除undoする"></a>
## 保存和撤销清除 Visit 的静音覆盖

JavaScript 和 Python 参考宿主使用公开 API 预览清除显式静音，再将候选保存到 SQLite。保存后第二次 Visit 使用默认房间录音，撤销后恢复原始 OSTFP 和静音覆盖。若另一条录音已先保存，宿主会拒绝过期的保存或撤销。每种结果均保留第一次 Visit 的 Comp 选择，并核对全部 110 帧立体声 PCM。

<a id="sdkからvisit別のcompを指定解除する"></a>
## 通过 SDK 设置或清除指定 Visit 的 Comp

TypeScript 和 Python 的公开 API 可以为指定 Visit 生成另一个 Comp 或显式静音的候选。清除覆盖后恢复 Take Group 的默认选择。两个 SDK 生成了完全一致的 OSTFP，并保留了另一 Visit 的选择及 WAV。包含设备或附属文档的项目编辑，以及独立 DAW 的验证仍待完成。

<a id="sdk内部でvisit別のcomp選択を書き込む"></a>
## 在 SDK 内部写入指定 Visit 的 Comp 选择

TypeScript 和 Python 的内部写入器核对已审阅的 OSTFP，并生成保存指定 Visit 的另一 Comp 或显式静音的候选。测试覆盖首次指定、为另一次 Visit 追加指定以及替换现有指定。重复指定已显式保存的值时返回原 OSTFP。写入器适用于没有设备和附属文档的 Production Session。公开 API 和涉及附属文档的编辑仍待开发。

<a id="visit別のcomp選択をプレビュー保存undoする"></a>
## 预览、保存和撤销指定 Visit 的 Comp 选择

Python 参考宿主以两次 Visit 都使用默认房间录音的 OSTFP 为起点，生成仅在第二次 Visit 使用另一条录音的候选。SQLite 测试验证了预览保留已保存状态，并发编辑后会拒绝过期的保存或撤销，以及撤销可逐字节恢复上一份 OSTFP。JavaScript 也重新打开候选和历史，保留第一次 Visit 的播放计划与两个 WAV，全部 110 帧 PCM 一致。测试样例负责写入此次编辑。通用 SDK 写入器和独立 DAW 验证仍待完成。

<a id="繰り返しの二回目だけ別のルームテイクを使う"></a>
## 仅在第二次 Visit 使用另一条房间声录音

按 Visit 保存的 Comp 选择使另一条房间声只在第二次 Visit 播放。两种 SDK 均保留第一次输出、Visit 外的默认 Comp 及两份 WAV。两个参考宿主的全部 110 个立体声 PCM 帧一致。

<a id="繰り返しの二回目だけルーム音声を無音にする"></a>
## 仅在第二次 Visit 将房间声设为静音

音频录制组中按 Visit 保存的静音选择使第一次播放包含立体声和房间声，第二次只输出立体声。前 55 帧与普通重复一致，房间声 WAV 字节保持不变。

<a id="繰り返すvisitで出力サンプルの時刻を引き継ぐ"></a>
## 重复 Visit 时保持连续的采样时钟

连续播放相同的两个音频区间两次。两种 SDK 均对各 Visit 返回相同的源范围和相位。参考宿主跨 Visit 保持同一输出时钟。110 个立体声 PCM 帧全部一致，包括第二次 Visit 的小数帧起点。

<a id="有限visitの途中で飛んでも元のフェードを保持する"></a>
## 在有限 Visit 切换后保留原始淡变

重新打开跳过一个源 Tick 的有限 Visit 后核对 PCM。两个参考宿主使用原始区段位置和小数帧相位跨越切换点，输出相同的 55 帧，淡变没有重新开始。

<a id="テンポ変更の途中にあるフェードをサンプル単位で照合する"></a>
## 逐样本核验跨越速度变化的淡变

两种 SDK 的参考宿主渲染了从 128 BPM 跨到 96 BPM 的立体声淡入。48 kHz 的 86 个立体声 PCM 帧全部一致，速度边界前后、淡变转折和最后一帧的采样值均符合预期。

<a id="重なる音声リージョンのフェードをpcmで照合する"></a>
## 在 PCM 中核验重叠音频区段的淡变

移动后重新打开两个区段，应用已保存的线性淡变后相加。JavaScript 和 Python 的 48 kHz 立体声 PCM 共 47 帧全部一致，淡变起点、转折和终点附近的采样值符合预期。

<a id="重なる音声リージョンの移動でフェード設定を保持する"></a>
## 移动重叠音频区段时保留淡变

将两个普通区段移到同一区间时，两种 SDK 均保留已保存的淡变和 WAV。若淡变总长度超过区段长度，会拒绝并指向相关字段。受音频分组管理的区段也被拒绝。

<a id="テンポ変更をまたぐリージョン移動を保存してundoする"></a>
## 保存并撤销跨越速度变化的区段移动

将区段移至跨越 128 BPM 到 96 BPM 的速度变化处。两种 SDK 的精确时间线帧位置和裁剪 PCM 一致。参考宿主验证了修订检查式保存、拒绝过期确认以及通过撤销恢复。

<a id="音声リージョンの開始位置を移動する"></a>
## 移动音频区段的起点

两种 SDK 均可在保留 WAV 裁剪和区段时长的前提下，以源 Tick 设置新起点。在 48 kHz 测试中，单声道素材从帧 11250 移到帧 5625，立体声输出保持不变。

<a id="付随文書の参照更新と証拠の再発行を一度に照合する"></a>
## 一并核验配套文档引用更新和证据重新签发

一次裁剪更新了 Expression 对 Production 的引用，并逐字节保留了不含 Production 引用的 DSP 文档。两种 SDK 核验新证据与更新后的 Manifest 声明相符，并通过历史 ID 恢复裁剪前的 OSTFP。

<a id="切り出し後にexpressionとdspのproduction参照を更新する"></a>
## 裁剪后更新 Expression 和 DSP 的 Production 引用

对仅声明资源的 Expression 和 Portable DSP 文档，裁剪会刷新 Production 引用和 Manifest 摘要。两种 SDK 均重新打开包，核对共享资源与原始 WAV 字节。含已编写表情轨道的包须另行审核，此操作会拒绝。

<a id="切り出しのプレビューと確定を同じ改訂に結び付ける"></a>
## 将裁剪预览和确认绑定到同一修订

两种 SDK 的参考宿主确认预览保留已保存的数据。若同一 OSTFP 的另一项编辑率先保存，则拒绝过期确认。重放已提交请求会返回原始保存回执，同时保留当前修订。

<a id="音声リージョンの切り出しを公開sdkから準備する"></a>
## 通过公开 SDK 准备音频区段裁剪

两种 SDK 的公开入口均可准备修改已绑定 WAV 裁剪的 OSTFP。已验证带证据的编辑和不添加历史的普通编辑。已审核候选包的提交和撤销由宿主管理。

<a id="音声リージョンの切り出しをsdk内部で保存候補にする"></a>
## 在 SDK 内部暂存音频区段裁剪

两种 SDK 现在可在无设备的 Production 中暂存已绑定 PCM WAV 的裁剪。它们更新两个帧字段和相关校验数据，再重新打开包。会拒绝过期源、缺少审核或超出素材范围的请求。裁剪未改变时返回原始字节。

<a id="片方の音声リージョンだけを切り詰めて再読込する"></a>
## 仅缩短一个音频区段的裁剪并重新打开项目

参考宿主将单声道裁剪从四帧缩短至三帧。两种 SDK 重新打开包后确认立体声位置及 PCM 得到保留，而单声道输出的起始采样点和末尾按预期变化。Python 宿主还通过修订号验证了保存与撤销。

<a id="再読込した二つのwavから48-khzのpcmを照合する"></a>
## 比较两个重新打开的 WAV 产生的 48 kHz PCM

重新打开包含两条绑定的 OSTFP，并渲染已保存的裁剪区段。参考处理在转换采样率时保持前一个样本，并将单声道送往左右通道。两种 SDK 生成的立体声 PCM 逐字节一致，包括素材之间的静音。

<a id="束縛した二つのwavの配置を再読込する"></a>
## 重新读取两个已绑定 WAV 的位置

两种已安装的 SDK 均重新打开 OSTFP，并在一次读取中核对了 44.1 kHz 立体声素材和 48 kHz 单声道素材的通道、源裁剪范围和时间线位置。在绑定第二个 WAV 之前，同一请求会报告未解析的素材。

<a id="二つのwavを順に束縛して各段階を復元する"></a>
## 依次绑定两个 WAV 并恢复各阶段

在 Windows 上，两种分发版 SDK 都为同一 OSTFP 分别绑定了两个 WAV。最终的证据覆盖两条绑定，并通过各自的历史 ID 逐字节恢复了每次编辑前的归档。

<a id="wav束縛の保存とundoでホスト改訂を照合する"></a>
## 保存和撤销 WAV 绑定时检查宿主修订号

在 Windows 上，两种分发版 SDK 均重新打开了 SQLite 中保存的 OSTFP，并从历史中逐字节恢复编辑前的版本。迟到的保存和撤销保留了已先行提交的修订与数据。仍需在实际 DAW 中验证。

<a id="wav束縛後のostfpを別ファイルに保存して復元する"></a>
## 绑定 WAV 后另存并恢复 OSTFP

绑定外部 WAV 并另存为新文件后，按指定历史 ID 逐字节恢复了原始 OSTFP。在 Windows 上确认了已有的输出路径和未知的历史 ID 均会被拒绝。下一步验证宿主检查修订号的保存和撤销。

<a id="元の証拠を履歴に残してwavを束縛する"></a>
## 绑定 WAV 并在历史中保留原始证据

明确指定历史和证据 ID 后，候选会保留编辑前的 OSTFP，并创建引用新增 WAV 的包证据。可复现性标记为未知，原始证据可从历史中恢复。

<a id="履歴内の証拠を保持してproduction-wavを束縛する"></a>
## 绑定 Production WAV 并保留历史证据

绑定 WAV 后，两套 SDK 均逐字节恢复包含原始证据的历史 ZIP。当前档案上的活动证据需要另行审查，因此此操作会拒绝这类档案。

<a id="expressionとportable-dspを保持してwavを束縛する"></a>
## 绑定 WAV 并保留 Expression 和 Portable DSP

含 Musical Expression 和 Portable DSP 的 OSTFP 现在可以加入原始 Production WAV。候选档案保留两个附属文档、它们的 Production 和 Score 校验信息以及共享素材绑定。

<a id="プラグインを使わずにproduction-wavの束縛を検証する"></a>
## 在无插件项目中验证 Production WAV 绑定

在包含两个未绑定资源的 OSTFP 中，仅绑定 44.1 kHz 立体声 WAV。另一资源保持未绑定。重新打开后，音频区域能解析保存的采样率和帧数。在此前的 CLAP 绑定测试中，GitHub 上 Linux 与 Windows 对每种路径状态重新打开后的全部 3000 帧立体声音频均一致。

<a id="元のproduction-wavを両sdkで再束縛する"></a>
## 在两套 SDK 中绑定原始 Production WAV

SDK 将明确提供的原始 WAV 绑定到未绑定的 Production 素材。CLAP 参考测试对比了两套 SDK 的候选包成员，并重新打开原始音频。

<a id="clapの検出用wavを明示的に再束縛する"></a>
## 显式重新绑定 CLAP 检测用 WAV

显式提供原始 WAV，在添加 Manifest 绑定前核对已保存的哈希与音频属性。已禁用的路径继续禁用，启用的路径播放原始检测音频。此前的增益编辑测试中，Linux 与 Windows 在保存和撤销后的输出分别完全一致。

<a id="素材がない無効なclap経路のゲインを保存してundoする"></a>
## 保存并撤销源素材未绑定的已禁用 CLAP 路径增益

预览、保存、重新打开并撤销已禁用检测路径的增益更改。源素材保持未绑定，保存和撤销后的音频一致。此前的 44.1 kHz GitHub 运行中，Linux、macOS 和 Windows 重新打开后的全部 3000 帧立体声音频逐字节一致。

<a id="素材がない無効なclap検出経路を再オープンする"></a>
## 重新打开源素材未绑定的已禁用 CLAP 检测路径

OSTFP 保留区域和素材 ID，省略检测用 WAV 及其 Manifest 绑定。路径禁用时，主输入输出与 WAV 存在时一致。启用同一路径时，由于素材未绑定而拒绝播放。此前 WAV 存在的 GitHub 测试中，Linux 和 Windows 的全部 3000 帧输出一致。

<a id="無効にしたclap検出経路を再オープンする"></a>
## 重新打开已禁用的 CLAP 检测路径

保存侧链路径已禁用、源通道未静音的项目。重新打开时核对保存的路径和实际端口，并向压缩器提供静音检测信号。立体声主输入原样输出。在此前的静音策略测试中，GitHub 上 Linux 与 Windows 的结果在每种策略下的全部 3000 帧重新打开的立体声音频均逐字节一致。

<a id="clapの検出経路がミュートに追従する設定を検証する"></a>
## 验证 CLAP 检测路径是否跟随源静音

使用两个源通道已静音的 OSTFP 项目，仅切换推子后路径的 followMute。跟随时检测信号变为静音，独立时立体声输出与源通道静音前一致。在此前的 GitHub 取样点测试中，Linux 与 Windows 上每种取样点重新打开后的 3000 帧立体声输出均逐字节一致。

<a id="clapのプリポストフェーダーを再オープンで照合する"></a>
## 重新打开后验证 CLAP 推子前与推子后取样

混合相同区域，用路径增益将振幅减半。推子后取样还应用源通道增益，使振幅再次减半。两个参考宿主和独立的重新打开进程验证两种输出。在此前的 GitHub 44.1 kHz 测试中，Linux 和 Windows 的结果在重新打开请求和全部 3000 帧立体声音频上均逐字节一致。

<a id="保存したリージョンゲインでclapを再生する"></a>
## 使用保存的区域增益重放 CLAP

将主输入区域和稍后重叠的检测区域的振幅减半，较早开始的检测区域保持原增益。重新打开项目时应用已保存的增益，并核对素材片段的哈希和处理后的音频。

<a id="441-khzで主入力と検出入力を再生する"></a>
## 以 44.1 kHz 播放主输入和检测输入

新增包含 44.1 kHz WAV 的 OSTFP。两个参考宿主以相同采样率读取素材和运行 CLAP，并核对区域位置和 50 毫秒的释放时间。也验证在独立进程中重新打开后生成的音频。跨平台比较也会核对 44.1 kHz 的重新打开请求和输出 PCM。此前 GitHub 分发检查因 API 示例链接的行号过时，在 CLAP 比较前停止。已重新生成 TypeScript 和 JavaScript 参考文档。

<a id="別プロセスで開き直したclap出力をos間で照合する"></a>
## 跨操作系统比对独立进程重新打开后生成的 CLAP 输出

在 Linux、macOS 和 Windows 的比较中加入在独立进程中重新打开原生主输入和检测输入的成果。验证器从原始 OSTFP 重建重新打开请求，并核对请求哈希、输入布局和输出音频。

<a id="音声のレイアウトを明記して別プロセスで開き直す"></a>
## 以明确的音频布局在独立进程中重新打开工程

在 CLAP 观测记录中加入采样率和通道顺序。独立参考适配器收到主输入为左至右、检测输入为单声道的请求后重新打开 OSTFP。测试比对输入观测和输出音频，并拒绝左右顺序颠倒的设置。

<a id="clapのステレオ主入力を保存した位置に配置する"></a>
## 将立体声 CLAP 主输入放在保存的位置

分数帧测试通过与检测输入相同的位置 API 读取主输入，并在保存范围外输出静音。它记录每个输入的裁剪范围和混合信号，并与输出音频一起进行离线比对。

<a id="ネイティブリージョンの配置を一括で取得する"></a>
## 批量读取原生区域位置

两个 SDK 新增批量查询，保留请求顺序和重复 ID，并按采样率仅计算一次各个边界。CLAP 参考宿主通过一次调用获取多个检测区域的位置。

<a id="保存したネイティブリージョンの配置をsdkから読む"></a>
## 从 SDK 读取保存的原生区域位置

两个 SDK 都可以按区域 ID 读取精确的起止位置、采样率和源裁剪范围。CLAP 参考宿主在固定速度、速度变化和分数帧测试中使用该查询。

<a id="サンプルの間に始まる検出リージョンを再生する"></a>
## 播放起点位于两个采样点之间的检测区域

新增边界位于采样点之间的测试。两个参考宿主都在原始相位进行插值，到达保存范围末尾时不会读取范围外的素材。观测记录保留精确边界和渲染帧数。

<a id="テンポ変更をまたぐ検出リージョンを照合する"></a>
## 比对跨越速度变化的检测区域

新增了一个从 128 BPM 变为 96 BPM 的 OSTFP。在 48 kHz 下，检测区域从第 750 帧开始，速度变化时在第 2500 帧结束，固定速度时在第 2250 帧结束。两个 SDK 的参考宿主及离线检查器确认素材保持保存的采样率继续播放。

<a id="複数リージョンの検出信号を3つのosで照合する"></a>
## 在三个操作系统间比较多区域检测信号

在 Linux、macOS 和 Windows 的比较任务中加入包含重叠区域的 CLAP 导出结果。任务离线验证各份结果，并比对裁剪及其位置、混合检测信号和立体声输出，同时记录各操作系统的最大采样差。

<a id="複数リージョンの実clap出力をオフラインで検証する"></a>
## 离线验证多区域的原生 CLAP 输出

现在可从导出的 OSTFP 重建源裁剪片段和检测信号，无需运行 CLAP 即可比对观测记录和立体声输出。Windows 验证了 3000 帧，并拒绝位置被改动的片段、取消区域静音后重新打包的 OSTFP，以及被修改的混合信号或输出音频。

<a id="重なる検出リージョンを2つの参考ホストで照合する"></a>
## 在两个参考宿主中比对重叠的检测区域

JavaScript 参考宿主打开同一个 OSTFP，独立解析区域的时间线位置与源片段。测试与 Python 的结果比对各片段的哈希、混合后的检测信号和实际 CLAP 的立体声输出，并导出 OSTFP、音频和观测 JSON。

<a id="重なるオーディオリージョンをclapの検出入力に送る"></a>
## 将重叠的音频区域送入 CLAP 检测器

Python 参考宿主根据 OSTFP 中保存的位置和源裁剪范围混合重叠区域。混合时排除静音区域，源范围耗尽的区域随即静音。新增测试比较实际 CLAP 插件的立体声输出。

<a id="デバイスに接続したサイドチェーンを一覧する"></a>
## 列出连接到设备的侧链

两个 SDK 都可按保存的设备 ID 和文档顺序读取侧链连接。列表包含已禁用的连接，CLAP 和 AU 参考宿主据此选择输入。修复了 GitHub CI 指出的 Portable DSP 日语、西班牙语和简体中文标题链接。

<a id="保存済みサイドチェーンの設定をsdkから読む"></a>
## 通过 SDK 读取保存的侧链控制值

两套 SDK 新增了按连接 ID 读取源、目标、保存的增益、取样点和静音设置的 API。Windows 的 CLAP 参考测试核对了取样点和静音场景，也在 Windows 复核了 macOS 生成的 AU 增益编辑和两份重开结果。

<a id="auのゲイン変更と元の状態をオフラインで照合する"></a>
## 离线核对 AU 增益修改和原始结果

新增命令无需启动 AU，即可一并核对两套 SDK 的 OSTFP、增益修改后的重开以及原始 OSTFP 的重开。Windows 模拟测试拒绝了被替换的 TypeScript 编辑文件，以及被当作原始重开结果的编辑后捕获。

<a id="保存したauの検出ゲインを開き直して比較する"></a>
## 重新打开并比较保存的 AU 检测增益

下载 macOS 独立 AU 宿主的凭据，并在 Windows 上复核。新增测试使用两套 SDK 保存相同的 AU 连接增益，并重新打开修改后的 OSTFP 和原始文件。Windows 模拟探针确认降低约 6.02 dB 会使检测信号减半，同时保留状态素材和 WAV。编辑后的原生 AU 输出将在 macOS 验证。

<a id="別プロセスで取得したauの音声と接続を照合する"></a>
## 核对独立宿主进程采集的 AU 音频和路由

下载 macOS CI 的原生 AU 证据，并在 Windows 复核 OSTFP、观测记录和四个输出采样。新增 CLI 在独立进程中调用适配器，并能重新检查同一组文件及宿主凭据。Windows 使用模拟适配器确认输入被修改、端口错误或凭据被改动时均会拒绝。

<a id="auの入力範囲と出力の検証結果を保存する"></a>
## 保存 AU 输入范围与输出的验证结果

macOS 上，实际 AU 接收从保存的 WAV 截取的主信号和检测信号，并产生四个预期输出。新增流程导出 OSTFP、输出 PCM、端口与素材观测，以进行离线复核。Windows 的模拟探针验证了截取范围、端口、状态或输出被修改时会拒绝该记录。

<a id="保存済みwavをauのメイン入力と補助入力に渡す"></a>
## 将保存的 WAV 送入 AU 主输入和辅助输入

macOS CI 验证了实际 AU 辅助输入及四个输出采样。新增测试从 OSTFP 中保存的两个 WAV 的不同源帧起点各截取四个采样，并送入主输入和辅助输入。Windows 上使用模拟探针验证了截取和两套 SDK 的核对流程。新增的原生回放将在 macOS CI 验证。

<a id="auの補助入力を検証する参照試験を追加する"></a>
## 添加 AU 辅助输入的参考测试

新增了具有独立标识的 AUv3 辅助输入变体。macOS CI 增加了恢复保存状态并使用两套 SDK 核对绑定的测试。Windows 使用模拟探针通过了 Python 和 JavaScript 检查流程。原生 AU 构建和音频比较将在 macOS 上验证。

<a id="vst3の補助入力を保存済みサイドチェーンと照合する"></a>
## 将 VST3 辅助输入与保存的侧链进行核对

Windows 参考宿主重新打开 VST3，并使用两套 SDK 核对实际的单声道辅助输入。单声道源匹配，立体声源和主输入均被拒绝。在 VST3 应用辅助信号后的四个采样值也符合预期，原有增益测试通过。

<a id="保存済みサイドチェーンを実際の入力ポートと照合する"></a>
## 将已保存侧链与实际输入端口进行核对

TypeScript 和 Python SDK 将宿主观察到的插件标识、端口 ID 和声道数与保存的连接进行核对。在 Windows 上，原生 CLAP 验证了匹配、声道数不匹配和禁用连接等情况。实际 VST3 和 AU 输入仍未验证。

<a id="検出入力のチャンネル数を接続前に確認する"></a>
## 连接前检查检测输入的声道数

新样例尝试将声明为立体声的源接入原生 CLAP 的单声道检测输入。在 Windows 上，Python 和 JavaScript 参考回放在音频处理前拒绝了连接，离线验证也拒绝了该样例。正常的 4,500 帧回放和保存比对均已通过。

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## 编辑多条已保存侧链连接中的一条

为同一个 CLAP 效果器的两个实例各保存了一条检测输入连接。Windows 回放比较了 TypeScript 和 Python 的结果，确认仅第二条连接发生变化。禁用的第一条连接保留了保存值。重新打开后，它的检测输入保持静音，立体声输出与原始输入一致。

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## 验证已保存的侧链增益

如果已保存连接的增益为非数值或超出范围，两套 SDK 都会拒绝修改。参考回放同时覆盖这两种无效的保存值和有效修改。
