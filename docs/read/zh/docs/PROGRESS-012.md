<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-012.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-012.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-012.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-012.md)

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

[全部记录](PROGRESS.md) · 1101–1200

<a id="midiテイクの参照切れを移行前に報告"></a>
## MIDI take 引用终止之前报告

保持无音Comp的选择的候选人Score,即使指定不存在的Comp,Converter也允许转移。在固定Core 5.4.0 和OSTFP 1.4.0 转移之前,SDK 继承的 Take Group 和 Clip Choice 已修订。单独的 `/takeGroups/0/activeCompId`在包中,返回其位置和Manifest的Score通道。正常的候选人得分可以通过固定版本和草案以工作一致恢复。在Windows上使用TypeScript 5.9.3的构建,`bytes.test.mjs` 38个Python `test_bytes.py` 已有34件。接下来,将两分布的CLI的转变结果与现有输出力保持一致。

使用相同固定版本的ZIP,从构建的TypeScript和源的Python运行了两个CLI。正常的選擇從轉移後的Score重新閱讀。参考终止是计划、执行和终止代码1 ,输入是工作一致,没有新输出,现有输出也是一工作一致。以下项目是通过清洁分配品的确认,包括此修正案,以及对正式版本的继承系列的回应表。

<a id="候補validatorの隔離配布を3環境で確認"></a>
## 在3个环境中确认候选人Validator的隔离分配

清洁的 `4a9790f` 在Windows中重新构建和隔离npm和wheel。经过单个Score和OSTFP的正常例子和参考错误测试,以独立的验证脚本与分配物品的哈什和开始和结束时的承诺相匹配。當地的記錄 `artifacts/sdk-distribution-JkOM1e/verification.json`是的。Ubuntu 24.04 和 macOS 15 也成功了分离分配和原住民候选人的四个工作。[CI 执行记录](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46276850873)

<a id="候補scoreのmidi-take-group検査を両sdkvalidatorに接続"></a>
## 将MIDI Take Group测试连接到SDK和Validator。

固定 5.4.0 `midiTakeGroup51` 从继承的选择、参考、Clip Choice的测试,连接到候选版的公开API。返回单元和OSTFP中的Score与JSON Pointer相同的诊断代码。文件和样品 `examples/sdk/midi-take-selection.candidate.ostf` 分享它。在 Windows 中使用 TypeScript 构建`bytes.test.mjs` 37个Python。 `test_bytes.py` 已有33个通道。已选择无音Comp,已被引用,原始保留,测试量最高限度,输入版拒绝。接下来,从清洁的命令重建npm和wheel,并检查单元和包装的CLI。

<a id="固定版と候補版の配布cliで分数フレームの診断を照合"></a>
## 固定版本和候选版本的分布CLI以分数框的诊断

继承Take/Comp §8 `fit` 使用仪式,添加了100个框分配给3Tick的输入。中央1 Tick 存储在整数区(33,67)中,CLI 和 CLI 都报告了原来的理想区(100/3,200/3)并指出了输出区域。基因费德是一致的,终端代码是1的,测试后ZIP是比特一致的。在Windows中使用19bf89b的npm和wheel引入隔离,`tools/check_installed_sdk_clis.mjs` 它已经完成了。验证的对象是固定OSTFP 1.4.0 和候选人 2.0.0。接下来,候选人Core的MIDI Take Group诊断将以单个Score和包装组成。

<a id="audio-take-group-cliを隔離配布で検証"></a>
## Audio Take Group CLI 以隔离分配验证

在Windows上,从19bf89b到npm和wheel在离线建造并引入隔离。通过了固定和候选人诊断和候选人的成功,终止代码和输入保持等TypeScript 14考试和Python 12考试。此分類上一篇: Artifacts/audio-take-cli-ad89dd05添加了在 SDK 响应范围内验证的版本和诊断。接下来,在Validator的JSON输出中确认包括分数框在内的克罗普诊断的两种语言一致性。

<a id="候補ostfpのaudio-take-group-cli自動判別を検証"></a>
## 候选人OSTFP的Audio Take Group CLI自动识别验证

在固定版和候选版的两CLI中,检测到管理対象区域的自动化,并将诊断与SDK相结合。正常的候选人是终止代码0、不一致的候选人是1、输入ZIP也被保留。在Windows上,TypeScript 14测试和Python 12测试已经完成。接下来,包括此案的隔离分配审查。

<a id="audio-take-group診断をvalidator-cliから取得"></a>
## 通过Validator CLI获得Audio Take Group诊断

兩種語言的 CLI 加入 --audio-take-groups --auto。固定 5.4 测试输入,保存选项的诊断和对象位置与 SDK 输出相匹配,终点代码为 1。在Windows上成功完成了TypeScript 14测试和Python 12测试。接下来,在候选人OSTFP中进行自动判断和检查新CLI的隔离分配。

<a id="comp選択render退役を隔離配布で検証"></a>
## Comp 選擇·Render 退役分配以隔離分配檢查

在清洁的Ed3e261中,重新构建和引入了非线npm包和轮子,并进行了TypeScript 14测试和Python 12测试,包括Comp选项的预检、保存和Render退役。分布的CLI、Audio Model、转移和会议的现有审查也成功了。记录在本地 artifacts/sdk-distribution-ByLh8l/verification.json 中。在正常运行中,无法获得现有setuptools的代码数据,并在已批准的运行中重新测试。

<a id="固定54向けのcomp選択事前検査"></a>
## 固定 5.4 的 Comp 選擇預測

从两个SDK的公开API,可以获得影响的保存Render和输入ZIP识别器,在写固定版本之前。写入时的参考位置与预检查结果一致,并拒绝将识别符转换为另一个ZIP。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。接下来,将分布包装引入隔离环境,并检查新API的导线。

<a id="固定54の保存render付きcomp選択を検証"></a>
## 固定 5.4 保存 Render 与 Comp 选择 检查

在固定OSTFP中,如果因选项解除而保存Render的输出发生变化,则被拒绝提到相关参考。在相同的Render 参见独立的转换输出的对比中,取消了选项,并确认了重新录制后的 Audio Model 和 Render 音频的原始字符。在Windows上,TypeScript 14测试和Python 12测试已经完成。接下来将公布固定版本的保存前检查,并与书面诊断相结合。

<a id="固定54のaudio-modelを検証してcomp選択を保存"></a>
## 检查固定 5.4 音频模型,保存 Comp 选项

在保存之前和重新下载后运行固定版本Validator。两SDK 只保留了资产的音频模型,并确认拒绝与准确的 JSON Pointer 相匹配的 SHA-256 资产。在Windows上,TypeScript的构建和14个测试,Python12个测试通过了。接下来,准备包含固定版本的保存Render的对比输入。

<a id="固定54のcomp選択を同じ版で保存"></a>
## 将固定 5.4 计算选项保存到相同版本

TypeScript 和 Python 的公开 API 可存储 OSTFP 1.4.0/Core 5.4.0 的现有 Comp 选项。分享候选人版本的写入和提前考试。取消选项后,Score、音频资产、Visit指定仍保持,当原始Comp重新选择时,考试的ZIP完全一致。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。接下来,我们将考虑与固定版Audio Model的存储条件。

<a id="固定54の管理対象region診断を検証"></a>
## 固定 5.4 的管理対象区域诊断检查

OSTFP 1.4.0/Core 5.4.0 测试输入确定了Take 候选人和Comp 输出的单独自动化列,并确认报告两个位置。原来的ZIP和Production的工作保持,没有列因的对比没有诊断。在Windows上,TypeScript 14测试和Python 12测试已经完成。接下来,检查与候选人共享的范围,以便可以保存固定 5.4 的现有Comp选项。

<a id="管理対象regionの自動化を保存前に検出"></a>
## 在保存管理区域的自动化之前检测

Audio Take Group 的 Validator 添加了管理区域的自动化诊断,并在 Comp 存储的预检查中还返回了相关列的 JSON Pointer。输入可以阅读和保存。在Windows上,TypeScript的构建和比特工具50测试,Python的工具12测试。接下来,同样的诊断也应确认固定 5.4 的合适例子。

<a id="複数render退役後のvisitと素材束縛を検証"></a>
## 多 Render 退休后检查Visit 和 Asset 绑定

如果两个Render 覆盖一个Comp的全部输出,则明确表示两者同时退役并明确选择另一个Comp的Visit、元资产、Render 资产的完整比特和元 ZIP 历史。其中一方缺席的请求被拒绝。在现有测试中使用的管理对区的自动化被拒绝在Visit再生测试中进行,因此修复到有效的频道自动化。在Windows上,TypeScript 14测试和Python 12测试已经完成。接下来,写入前检查也将诊断受管理的区域的自动化不整合。

<a id="複数出力の退役条件と自動化の保持を検証"></a>
## 检查多输出退出条件和保持自动化

只有一部分被退役的多输出Comp确认,对 ZIP 是否合理拒绝保存。退役成功时,独立频道的穆特自动化也在重新录制后一致。在 Windows 中,TypeScript 14 测试和 Python 12 测试都通过了 19 分类和 89 个固定文件的参考。接下来是多输出所有退役的情况下独立Visit和资产绑定的确认。

<a id="comp管理下の保存renderを退役"></a>
## Comp 管理下的保存 Render 退出

如果在交换后没有选择路径,并且可以针对同一Comp的全部输出,则将相关Comp和输出区域从现行文件中删除。两SDK在退休后拒绝重新选举和确认了前ZIP的完整保留。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。接下来,如果只有一部分多输出被退役,并检查保持独立自动化。

<a id="保存renderを素材と元zipを保持して退役"></a>
## 保存 Render 保持资产和旧 ZIP 退役

Comp 交换时只删除现有集合所显示的 Render,并将原始候选人 ZIP 存储在现有历史格式中。已被转换,仅适用于Comp管理以外的输出。在SDK中,双方都拒绝了原始ZIP和音频资产的完整比特和受管理的输出。Windows的TypeScript构建和14测试,Python12测试通过。接下来,当当前的Comp输出引用时,设计替代输出或选择解除。

<a id="comp選択の影響を保存前に取得"></a>
## Comp 選擇的影響保存之前獲得

兩個SDK都加入了閱讀專門的測試API。返回所需的 ZIP 标识符和相关变更的 Render 区域 参考位置。保存处理使用相同的判断。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。接下来,明确关闭受影响的Render,并制定保留资产的编辑合同。

<a id="comp選択の変更が影響するrender参照を特定"></a>
## Comp 选择的变化影响的 Render 参见确定

保存Render的输出保持固定,只添加了输入区域的模块变化的对比。TypeScript 和 Python 都拒绝存储,并在 JSON Pointer 中返回对象覆盖的AudioRegionIds 元素。只有输出而改变的对比显示 outputAudioRegionIds。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。接下来,我们将考虑保存的Render的终止和保留资产的编辑合同。

<a id="pythonでcomp選択と保存renderの依存を検証"></a>
## 在Python中选择Comp和保存Render的依赖验证

通过启用现有Comp的更改,保存Render的输出区域的图案发生变化时拒绝输入。在指向独立输出区域的对比中,重新录制后相匹配了Audio Model和Render音频的原比特。在Windows上,Python的12个工具测试已经通过。接下来,检查保存Render的输入侧是否发生变化。

<a id="audio-comp選択と保存renderの依存を照合"></a>
## Audio Comp 选择和保存 Render 的依赖

兩個 SDK 都會拒絕寫入,如果該區域改變轉換器被用於保存 Render 的輸入或出口。TypeScript 确认拒绝相关的 Render 和保持独立的 Render。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。使用非空的Render在Python中进行对比测试和相关的Render播放后续。

<a id="素材のみを記述するaudio-modelでcomp選択を保存"></a>
## 只存储在Audio Model中所描述的Comp选项

在OSTFP中,候选人检查并保留了Audio Model的资产声明,并在两个Comp之间交换并重新录制。只有继承默认的Visit交换,出力ZIP完全符合预期。在Windows上,TypeScript构建和14个测试,Python12个测试通过了。Render 的 Audio Model 更改仍在需要审查。下面是保存Render的应用范围,并通过选择更改测试旧Render的判断。

<a id="複数audio-comp間の切替と有限visitを検証"></a>
## 多音频 Comp 之间的交换和有限Visit 验证

相同的候选人OSTFP的资产参见两个存储的Comp之间改变了选择。重新加载后,只有继承默认的Visit将其转换为新的选项,无声指定和原始Comp的明确指定保持。完全符合ZIP的预期,包括输出量和重新计算的Manifest。在Windows上,有14个TypeScript和12个Python通过。接下来,如果您在包含音频模型的包中更改保存选项,请检查Render依赖和清晰度处理。

<a id="候補ostfpの保存済みaudio-comp選択を更新"></a>
## 候选人OSTFP保存的Audio Comp选项更新

在 TypeScript 和 Python 中添加了保存的 Comp 选择和解除 API。检查原来的 ZIP 标识符,同时更新 Production 选择和输出模块,重新计算 Manifest 的黑客。Windows 的 TypeScript 构建和焦点测试,以及 12 个 Python 工具测试成功。接下来,检查多个Comp之间的交换和独立有限Visit指定的组合。恢复的Render的生成和依赖文件的重新计算尚未实施。

<a id="製品非依存の公開契約と対応台帳"></a>
## 产品不依赖的公开合同与应书簿

搜索现有SDK、规格、测试和样品,并确保产品专用API的定义不在现有代码中。从 STATUS.json 删除产品单元的测试描述,将 SDK 兼容表和样品集成到操作名称。过去的进展、变革历史和固定 5.4 文件将保持为历史。SDK的执行测试没有进行,确认了JSON的下载和差异。下面是候选人OSTFP的Audio Comp选项保存的共同API。

<a id="audio-compの保存選択とミュートの不一致を特定"></a>
## 识别 Audio Comp 的存储选项和模块不一致

Audio Comp 的选择被解除的候选人表示,如果输出区域的单曲不一致,则该区域的单曲。在 Windows 中,TypeScript 和 Python 发现了不一致性,并接受了与 ActiveCompId 和 mute 同时安排的对比。在共享测试中,框架边界考试也通过了。SDK API 将输入音频计算选项后续。

<a id="候補audio-comp出力の1フレーム超過を検出"></a>
## 候选人Audio Comp输出超过1个框

候选人的笔记分配后,在保存的Audio Comp的输出区域中只增加了1个sourceFrameCount,并更新了Production的Manifest黑客。Windows 的 SDK 都报告了指 SourceFrameCount 的 region-frame-window-outside-asset,并以完整的资产获得了原始资产和Render资产。经过了 12 个 TypeScript 焦点测试和 Python 工具测试。音频编辑的输入和Render的重生,这一点不适用。

<a id="候補ostfpのaudio-takescomps検査api"></a>
## 候选人OSTFP的Audio Takes/Comps测试API

固定 5.4 的相同选择和克罗普诊断可用于候选人Reader。Windows 的 TypeScript 焦点测试和 12 个 Python 工具测试成功了。候选人在Note分配后,Audio Takes/Comps诊断和原资产保存Render的完整工作仍保持。音频Take的编辑和框架准确的编辑证据后续。

<a id="audio-modelの適合性台帳から配布試験とサンプルを参照"></a>
## 在 Audio Model 的兼容性记录中查看分发测试和样品

Audio Model 簿中添加了源测试、隔离分配审查、证据独立验证和使用例的参考。Windows 上的计算机测试成功了。CI 46268141732的原始工作在两台操作系统中都成功,分发工作在确认时进行。以下音频验证是Takes/Comps编辑后框界限,保存Render的清晰度,保留原始资产。

<a id="候補audio-modelの診断サンプルを追加"></a>
## 添加候选人Audio Model的诊断样本

在 CLI 和 TypeScript 和 Python 的 API 中,我添加了Production 文档的诊断位置和保留 Render 阅读的例子。在 Windows 中,对正常候选人进行两种语言的编码。缺失的面具窗口的诊断顺序已在现有异常系统测试中确认。

<a id="audio-modelの配布cli検証を成果物に保存"></a>
## Audio Model 的分布 CLI 验证保存到结果中

在隔离分配中,确认了两CLI的STFT诊断、依赖Render的保留和原始保留的记录,将与Bit长和SHA-256一起报告和CI成果。在Windows的源测试中,我确认了登录输出。独立验证接受了正确的考试报告,拒绝了成功记录的缺陷和记录内容的变化。新隔离分配CI未确认。

<a id="stftのマスク窓素材を独立に診断"></a>
## STFT的面具窗口资产独立诊断

如果表达式结构有效,诊断API将检查相同表达式的面具和窗户。作为一个候选人没有资产比特存在,只有两条连接,Windows的TypeScript和Python CLI分别返回了两个诊断,并保留了依赖的Render,因为第一次诊断。终止代码1和输入的完整保留也符合。

<a id="不正なstft素材idにも参照位置を付ける"></a>
## STFT Asset ID 也将引用虚假的位置。

按现有识别子规则检查面具和窗口的资产ID,并在失败时将其与该领域连接。在Windows上,两台SDK将同样的诊断返回虚假的窗口ID。此前的CLI格式识别和短窗资产的隔离分配测试在CI 46267371324上也成功了Ubuntu macOS。

<a id="stft窓idの宣言欠落と素材未束縛の診断を区別"></a>
## STFT 窗口 ID 的声明缺乏与资产 无束缚的诊断区分

如果 window 是 asset,则 windowsAssetId 必备,如果插入的窗口,则将忽略现有合同。在 Windows 中,候选人和SDK 都拒绝了 ID 缺陷,而 SDK 将 SDK.INVALID_MANIFEST 返回 stft/windowAssetId。ID 没有资产的束缚,还保留了返回 SDK.UNRESOLVED_RESOURCE 的对比。隔离分配CI未确认。

<a id="配布audio-model-validatorの形式判別を検査"></a>
## 分布 Audio Model Validator 的格式识别测试

隔离npm 轮的CLI考试固定 5.4 和候选人返回各个范围,Manifest 草案在格式检测中否认。在Windows的源CLI中,两种语言的JSON和终端代码相匹配了三种案例。隔离分配未确认。

<a id="validator-cliでaudio-modelの診断と保留renderを取得"></a>
## 通过 Validator CLI 获得 Audio Model 的诊断和保留 Render

TypeScript 和 Python CLI 添加了 --audio-model --auto。在 Windows 固定 5.4 和候选人的正常例子,以及窗口资产的长度被检查为不正当的候选人。在异常案例中,诊断、保留Render和终止代码1一致,保持输入ZIP。隔离分配CI中使用的焦点测试添加。

<a id="候補audio-modelの診断apiとstft素材の位置"></a>
## 候选人Audio Model的诊断API和STFT资产的位置

TypeScript 和 Python 添加了候选 OSTFP 的 Audio Model 测试 API。STFT 资产的长度、限制性、束缚的失败与参考领域的位置有关。在 Windows 中,SDK 将面具的 assetId 和窗口的 stft/windowAssetId 区分开来,并在缺陷、长度和无限值的对比下返回了 Production 文档中的相同位置。隔离分配的结果未确定。

<a id="候補stftの窓係数とマスク係数の範囲を区別"></a>
## 候选人STFT的窗口因子和面具因子的范围区分

同包的资产·明确束縛·Render pin 添加了正确整合的对照。Windows 的 TypeScript 和 Python 接受了负数、1 以上有限窗口函数,并拒绝了 NaN 负数的无限大小,SDK.INVALID_MANIFEST。TypeScript 包含了窗口资产的完整比特。在候选标准中,明确了窗因子的有限性和面具范围的差异。隔离分配CI未确认。

<a id="audio-modelの同梱先production版を生成スキーマで明示"></a>
## Audio Model 同包的Production 版本在生成方案中明确

将生成的 Audio Model 说明中的 Production 0.5.0 更正为清单指定的目标版本：草案为 0.8.0-draft.1，候选版为 0.8.0。Audio Model 本身仍为 1.0.0，结构约束不变。继承清单记录了文字差异，公开分发目录检查核对候选版本。在 Windows 上，草案清单、TypeScript 候选符合性测试及 15 个候选模式的编译均通过。

<a id="候補の共通識別定義をソースと照合"></a>
## 与候选人的共同定义相匹配。

即使公开安排的目录正确更新,SHA-256的定义被替换为32个数字的方案将与检查输出相结合拒绝。在Windows上,我确认了这个对比和TypeScript的候选匹配测试。此外,在CI 46266033302的Ubuntu macOS的隔离分配中,已准备的路径CLI的两SDK的证据记录和合并通过。

<a id="候補の識別情報スキーマから草案証拠のルートを除外"></a>
## 从候选人的身份信息计划中排除草案证据的路线

候选人evidence.schema.json 保留了个人身份和工作身份信息的共同定义,并且不接受路线上的草案证据文件。理由是目前的候选人参考限于零件,候选人的证据文件必须遵循package-evidence.schema.json。草案生成、参考先的片段和SDK的文档版将保持。在Windows上,15个计划的公开安排和两SDK的候选考试顺序已经通过。旧分销报告也经过了独立检查。

<a id="候補の公開スキーマ対応表を配布目録と照合"></a>
## 候选人公开投票表与分配目录相匹配

预计公开的候选方案中,10个中泄漏的表中,列出了Audio Model、过渡历史和识别信息的辅助定义。明确补助定义和Manifest文件角色的差异,并在合适性记录检查中确保符合表中的发布文件与目录完全相匹配。在Windows上,在图书检查和公开安排中包含的15个图表的编辑成功了。

<a id="配布報告で準備済み経路cliの個別証拠を照合"></a>
## 在分发报告中准备的路径CLI的个别证据

隔离npm 轮子为每个 CLI 测试添加了成功标志。两件报告生成和独立验证。在 Windows 中,重新审查了旧报告,并确认了两者都接受了测试报告,并且拒绝了没有Python方面的测试报告。新隔离分配的实施正在等待CI。

<a id="配布validatorの不正な準備済みセッション拒否を試験"></a>
## 分布Validator的非法准备会议拒绝测试

仅在Snapshot中更改了Score长,并将Manifest文件SHA-256更新的候选人添加到隔离分布CLI考试。在Windows的源CLI确认了相同的SDK.STALE_ARTIFACT,终端代码1和输入ZIP的完整保存。隔离分配的执行结果等待CI。

<a id="validator-cliから準備済み経路を取得"></a>
## 從 Validator CLI 獲得已準備的路線

在 TypeScript 和 Python Validator 中添加了 -prepared-session-route --auto。在Windows上,正常的候选人,没有会议,不正当的Snapshot的JSON和终端代码都与CLI相匹配。隔离npm/wheel的CLI考试添加了接受案例。

<a id="3環境の準備済み経路の配布証拠をsdk対応表へ反映"></a>
## 3 环境准备的路径分配证据反映在SDK响应表中

8981e2c的CI 46264950631通过了Ubuntu和macOS的隔离分布和原住民候选人工作。已准备的路径一致、固定 0.7 投影、C++ 启动包括Visit 和全路径输出。两台OS的公开证据结果的ID为15311483340和15311334403。Windows 隔离分配报告和 OS 的工作都反映在 SCOPE.json 上。

<a id="windowsの隔離npmwheelで準備済み経路を確認"></a>
## Windows 隔离npm 轮子准备的路径查看

从清洁的8981e2c在Windows上创建的npm轮子隔离安装,分销审计sdk-distribution-hJZsOw通过。已准备的路径一致,固定 0.7 投影后没有候选路径,CLI 候选人回归和公开配置的重生确认。独立验证也一致了现行报告、源委员会、成果的识别人。CI 46264950631的Ubuntu MacOS 原始工作也通过了。

<a id="準備済み経路apiを配布適合試験に追加"></a>
## 已准备的路径API分配合适考试添加

通过分布审计的候选方案验证,我们添加了TypeScript和Python的准备路径一致性,并在固定 0.7 明确投影后没有候选路径的测试。在Windows上,使用SDK的来源和Ajv 8.17.1的候选人验证模型通过了15个图表。隔离npm 轮子的新考试等待CI。

<a id="typescriptpythonの準備済み経路全体をsdk間で照合"></a>
## TypeScript 和 Python 的整個已準備的路徑在 SDK 中連接

共享候选人开始Visit和附件,并在JSON上比较了所有Visit区和部分设置,并在Windows上确认一致。即使在呼叫侧编辑 Python 的回归值,下一个获取结果仍然保持着原始路径。与此同时,我们还添加了相同的比较。

<a id="typescriptpythonの準備済み経路api"></a>
## TypeScript 和 Python 已准备的路径 API

从下载时验证的扫描截图中保持计划ID、Visit ID、启动附件,并在呼叫时返回现有Score路线。在Windows上构建TypeScript,并确认了两个SDK的启动附件1、路径一致、没有会议的回报值。其余的CI不确认。

<a id="分散セッションがない候補でもscore経路を保持"></a>
## 沒有分散會議的候選人也保持Score路線

与同一分数的没有会议的候选人添加到共享考试。Windows 的 C++ 返回了没有准备的路径,得分概述完全符合如果有会议。TypeScript 和 Python 也确认了从 Score 获得的有限路径一致性。Rust 和 OS 以外的 CI 未確認。

<a id="cの準備済みセッション経路で全visit区間とパート設定を照合"></a>
## C++ 已准备的会议路径将所有 Visit 区域和部分设置相匹配

CLI 的路径输出包括有限Performance Plan 的所有区域和部分设置。在Windows上,无压缩、Deflate再存储、无列表的所有候选人都符合Score概述,再存储前的路径JSON也完全一致。与此相同的比较。

<a id="cで検証済み分散セッションのvisit経路を取得"></a>
## 通过 C++ 验证分散会议的 Visit 路径

从候选人OSTFP的验证会议中,添加了LimitPerformance Plan和启动Visit的附件返回API。区域与现有Score概述相同。在 Windows 中,由于没有列表,我们确认在逆行中列出的Visit顺序顺序顺序顺序顺序顺序顺序顺序。OS 別 CI 會檢查已準備的路線的 CLI 重新儲存版本。

<a id="準備済みセッションの空の名簿と権限担当者の欠落を拒否"></a>
## 拒绝准备的会议空白列表和授权官员缺席

承认清单的忽视,如果明确,将现有候选人合同,包括空而不是授权人,列入转会草案。在Windows的TypeScript、Python和C++中,确认了两种对比的拒绝。Rust 和 OS 以外的 CI 未確認。

<a id="参加者名簿を省略した準備済みセッションも受理"></a>
## 忽略了参与者名单,准备了会议也接受了。

除了任何參與者以外的候選人加入了共享考試。在 Windows 中,TypeScript、Python、C++ 接受,而在 Rust 中,CI 会检查具有明确列表的候选人相同的 Visit 路径。添加了封闭的形状拒绝对抗,CI 46263894337在Ubuntu MacOS本地工作中取得了成功。

<a id="pythonで共有の準備済み分散セッションを検証"></a>
## 在Python中查看已准备的共享分布式会议

在Windows上确认正常的候选人下载和5个案例拒绝。对象包括Score长、Visit、负责Track、Snapshot和Score识别信息的附加字段。Ubuntu 和 MacOS 的同一测试添加到 CI。直前更改的CI 46263894337在确认时正在执行。

<a id="crustの準備済みセッション検証を候補スキーマの閉じた形に合わせた"></a>
## C++ 和 Rust 已准备的会议验证符合候选人计划的封闭形式

添加了未允许在候选人的Session-snapshot和Score Identity添加字段的测试。在Windows上,C++和TypeScript接受了正常的候选人,并拒绝对每个层添加未知的字段的对比。Rust 和 OS 以外的 CI 未確認。

<a id="cで分散セッションの参加者と担当trackを検査"></a>
## 在 C++ 中查看分散会议的参与者和负责人Track

准备好的候选人参与者ID、类型、权威官员属性、负责Track的存在和重复性进行检查。在Windows上,C++和TypeScript接受了正常的候选人,并拒绝对不存在的Track分配。Rust 和 OS 以外的 CI 的额外考试未确认。此事件的重演是此目的之外的。

<a id="cで準備済みセッションのvisit参照を照合"></a>
## C++ 已准备的会议参见

使用 Score 概述的有限Performance Plan 来检查会议所指定的 Visit 的属性。在Windows上接受正常候选人,并拒绝将其替换为未知的Visit,保持Score和Manifest的整合。TypeScript 也拒绝了同一候选人。Rust 和 OS 以外的 CI 的额外考试未确认。接下来是参与者和负责的Track。

<a id="cで準備済み分散セッションのscore参照を照合"></a>
## C++ 已准备好分散会议的Score参考

候选人配备预定分布式会议 0.1.0 的版本、状态、文件和改进 ID 和 Score 的 SHA-256 的长度。尽管在Windows上接受了正常的候选人,并重新计算了Manifest的文档黑客,但Score主席拒绝了不同的候选人。TypeScript 也拒绝了相同的对比。Rust 和 OS 以外的 CI 未確認。C++的Visit路径和参与者的联系是后续工作。

<a id="sdkの素材解決契約をapiリファレンスに反映"></a>
## SDK 的 Asset 解决协议反映在 API 参考中

例如,DSP指数,ZIP的会员获得和Manifest的三个元素的文档参考添加到API参考。此分類上一篇: 沒有明確的聯繫的共享對抗通過CI 46263123489的Ubuntu MacOS 原始工作。错误绑定的CI 46263297835在确认时正在运行。

<a id="dsp素材が別素材に誤って束縛された候補を拒否"></a>
## DSP Asset 拒绝被错误绑在其他资产的候选人

添加了同一长度、媒体类型和另一个SHA-256的资产,只取代了连接。Windows 的 TypeScript 和 Python 是候选人,而 C++ 通过了 Score 参考文献后获得资产后返回了 SDK.INVALID_MANIFEST。Rust 和 OS 以外的 CI 未確認。

<a id="素材の直接取得と文書参照の違いを規格草案に反映"></a>
## 直接收购资产与文档参考的差异反映在标准草案中

候选转移草案的资产束縛节中,列出了Portable DSP的指数例和,如果没有束縛,参考解决协议。没有改变 SDK 或 SDK 行为。CI 46263010073的Ubuntu 和 macOS 原始工作取得了成功,Python 获得指数、长度不一致,C++ 的Deflate 版本得到确认。没有明确的关联的OS单独测试可通过CI 46263123489验证。

<a id="zip内に存在する素材の暗黙解決を検査"></a>
## 检查 ZIP 中存在的资产的隐藏解决方案

DSP指数保持了资产、宣言和黑客,并添加了共享对比,除了Manifest的明确限制。在Windows上,TypeScript和Python打开包并直接阅读资产,但拒绝解决文档参考。C++ 宣言资产收回 SDK.ASSET_NOT_FOUND。Rust 和 OS 等待其他额外考试。

<a id="pythonでも共有候補のdsp素材を照合"></a>
## Python 的 DSP 资产共享

在Windows上,Python SDK从共享候选人的明确封锁中获得了8个字符,并在SDK.INVALID_MANIFEST中拒绝了不同文件侧长度的候选人。同样的测试添加到Ubuntu MacOS的CI。在 Windows 的 C++ 下载例中,Deflate 重新存储版本也符合 SHA-256 函数。

<a id="portable-dsp素材のos別検証とdeflate版の照合"></a>
## Portable DSP Asset 的 OS 和 Deflate 版本的兼容性

在 CI 46262537957 上,Ubuntu MacOS的候选人和分发工作都成功了。在 CI 46262741994 的两台操作系统的原始工作中,C++ 的资产分数和Rust 的资产完全分数相匹配。此外,同样的C++测试也适用于现有Deflate再存储版本。Deflate 版本的 Asset 附件的运行结果未确认。

<a id="dsp素材宣言の長さ不一致を照合"></a>
## DSP Asset 声明的长度不一致

DSP文档中只改变了因素资产的长度,并重新计算了Manifest文档SHA-256。在Windows上,TypeScript的候选人Reader拒绝了。C++ 文档参考条例是正确的,在获得证券时拒绝了 SDK.INVALID_MANIFEST。Rust 和 OS 的其他运行由 CI 确认。

<a id="候補portable-dspの宣言素材をsdk間で照合"></a>
## 候选人在SDK之间将Portable DSP的声明资产合并

共享候选人添加了8比特的因素资产和明确束缚。在Windows的TypeScript中,转移前资产比特相匹配,在C++例中通过验证文件侧资产声明和约束的SHA-256相匹配。Rust的考试中,我添加了完整的班分。以前的CI 46262537957在确认时正在运行。DSP 图的解释和执行不受此验证的约束。

<a id="候補ostfpのportable-dsp本文版を照合"></a>
## 候选人OSTFP的Portable DSP本文版

已添加一个可携带的 DSP 文档,该文档具有 Production 引用。在对比中,只将本文的版本返回旧版本,并重新计算了Manifest的文件SHA-256。在 Windows 中,TypeScript 和 C++ 接受了正常候选人,而本文版拒绝了不一致的候选人在 SDK.INVALID_MANIFEST 中。Rust 和 OS 以外的 CI 未確認。接下来,我们将查看候选人的 DSP 图和资产的下载响应范围。

<a id="候補ostfpのproduction依存の対照試験"></a>
## 候选人OSTFP的生产依赖的对抗考试

只改變了Expression的Production SHA-256並添加了Manifest的Expression Hash重新計算的對比。除了包装证据文件外,从不例子中分为产生的 Evidence 不一致。在Windows中,TypeScript候选人Reader和C++同包文件的合并拒绝了旧的Score修正和Production依赖不一致的SDK.INVALID_MANIFEST。Rust 和 OS 的其他运行由 CI 确认。接下来,添加一个独特的对比的Portable DSP。

<a id="候補ostfpのc同梱文書照合"></a>
## 候选人OSTFP的C++同包文件

C++ 清晰验证 API 将与候选人OSTFP 的 Production Session、Musical Expression、Portable DSP 版本和Score 参考相结合,并进行声明的 Production 依赖测试。在Windows中接受了TypeScript生成的正常例子,并更新了Manifest的黑客,但Expression的参考修正拒绝了旧例子。Ubuntu 和 MacOS 的 CI 和 Portable DSP 的独特对比尚未确认。接下来,将生产依赖不一致和可携带DSP的对比添加到共享测试。

<a id="製品非依存の方針を開始手順と適合試験に反映"></a>
## 产品不依赖政策反映在开始程序和合适性测试

目前的SDK、标准、样品CI确认没有Studio独特的公开口或集成路径。将启动程序和开发计划与共同的API政策相结合,并将不透明扩展数据的试用名称扩展。接下来,候选人OSTFP的C++同包文件参考验证进行。

<a id="cとrustの候補読込の検査境界を明確化"></a>
## C++ 和 Rust 的候选人阅读测试界限

确认了C++的阅读实施,并区分了Manifest和Score成员的合并,以及Expression本身的Score修正参考和Production依赖的合并。Rust README 添加了共享 ZIP 和旧修改参考的对比生成和配置的程序。只有文件变更,没有额外的执行考试。

<a id="sdk間の候補ostfp試験に古いexpression改訂参照を追加"></a>
## SDK 之间的候选人OSTFP 考试添加旧的表达改编参考

与 TypeScript 生成的对比 ZIP 仅改变了Expression 的Score 修正参考,并更新了 Manifest 的文件 SHA-256。TypeScript 被拒绝使用 SDK.INVALID_MANIFEST。在Rust通过同一ZIP的会员联盟后,加入了与合作伙伴联盟API拒绝的考试。Windows 生成、运行 TypeScript 和 Rust 型测试成功。Rust 正在等待。

<a id="別sdk生成の候補にproductionとexpressionの依存を追加"></a>
## 添加Production和Expression依赖于其他SDK生成候选人

通过 TypeScript 创建的共同候选人OSTFP 添加了 Production 和 Expression,并将 Score 的文档 ID、修改 ID 和 Expression 的 Production SHA-256 连接到真实文件。在 Windows 中,创建项目和候选人、TypeScript重新阅读成功。Rust 相互操作考试添加了两个角色和候选人pin 的测试。Rust 可通过 CI 进行验证。

<a id="rust候補expressionのscore識別子を対照"></a>
## Rust 候选人对抗Expression 的Score ID

使用ScoreHash和Production依赖相匹配的候选人,并添加了明确的documentId和revisionId一致的例子,分别改变了拒绝的例子。Windows 的 Rust 1.85.1 已通过测试类型和警告测试。额外的对抗执行将由OS 单CI 确认。

<a id="rust候補expressionの版照合がubuntuで通過"></a>
## Rust 候选人Expression 的版本已通过 Ubuntu

在 CI 46261271965的Ubuntu原住民工作中,Rust单个考试和TypeScript生成候选人的下载通过了。候选人Expression本文版、Score pin版、Production依赖的完整比特合并案例。macOS 原始工作正在记录时等待。

<a id="rust候補文書の版とハッシュ検査を台帳に接続"></a>
## 将 Rust 候选文件版本和黑客测试连接到图书馆

在Rust README中,申请人Expression的本文版、Score pin和Production完整字符的验证,并从合适记录中添加了对象单个考试的参考。图书馆的19个分类和固定89个文件进行了检查。c12829b的CI 46261271965在确认时等待。

<a id="rustの候補expressionに対するscore版の対照を追加"></a>
## 添加Rust的候选人对Expression的Score版本的对比

除了候选人Expression本文的任何版本,Score 黑客是正确的,但只有Score pin的版本添加了 5.4.0 输入。在Windows上使用rustc 1.85.1的全型测试和警告测试成功。链接和执行将通过CI验证。

<a id="rust候補readerの文書版不一致の対照を追加"></a>
## 添加 Rust 候选人 Reader 的文档版不一致的对抗

候选人Expression 1.1.0的Manifest声明添加了内部测试回归案例,仅将本文的版本为1.0.0,同时保持了Score和Production的黑客。Windows 的 Rust 单人测试在此会议上没有进行。查看 Ubuntu MacOS 的 Cargo 测试。

<a id="crustの候補読込を現行ci証拠へ更新"></a>
## C++ 和 Rust 的候选人阅读更新到现行CI 证据

Ubuntu 和 MacOS 的原始CI 确认了 C++17 的候选人 ZIP 和 SHA-256 接口以及 Rust 1.85.1 的单一测试和单独的 SDK 生成的候选人下载。SDK/SCOPE.json 两种语言的参考更新到相同的 b30cd83 和 OS 分类工作。未添加书面和分配的应对范围。

<a id="sdkの機械可読対応表を新しい隔離配布へ更新"></a>
## SDK 机械可读的响应表更新到新隔离分配

SDK/SCOPE.json的Windows分布证据更新到清洁的b30cd83报告格式1。除了现有操作之外,还反映了STFT、EditPlan、Render转移保留和DSP补充文件的验证范围。现行格式必备和 -scope 结合了实际分配物、源、运行时间和候选配置。官方版本的回应声明未实施。

<a id="現行の配布ciで報告形式版を必須化"></a>
## 现行分布CI 必备报告格式版

目前的CI的独立验证添加了--require-current-report。在 Windows 中,我们确认已承诺以定义接收格式1的存储结果,并在常规验证中接受没有版本字段的旧报告,并在现有格式时必需拒绝。改變後的CI結果未確認。

<a id="形式版1の配布報告の拒否条件を照合"></a>
## 符合形式版1的分发报告拒绝条款

在Windows的隔离分发结果的复制中,不符合的报告格式版本、不符合日志、未执行声明和候选证据的矛盾都被不同的诊断拒绝。未进行候选考试的报告的零合同也被添加到公开政策。实际包装和原产物没有任何变化。

<a id="報告形式1のubuntumacos配布ciを確認"></a>
## 报告格式1的Ubuntu、macOS分布CI验证

b30cd83的CI 46260206599通过了两个OS的隔离分配和原生候选人考试。确认成果的验证和上传,并在状态记录中写出成果ID。CI 外部下载重新连接未进行。更新了公共政策分配验证链接。

<a id="形式版1の隔離配布監査と独立再照合が通過"></a>
## 格式版1的隔离分配审查和独立重新审查通过

在 Windows 中,从清洁的 b30cd83 创建了 npm 和 wheel,并进行了隔离分配、草案和候选人的合适测试、旅行测试和候选配置的重生。sdk-distribution-DeQL93 格式版 1 报告以单独的命令与命令指定进行验证,并重新连接目录、日志和分发文件的标识符。Ubuntu 和 MacOS 的 CCI 未能确认结果。

<a id="配布監査の候補証拠の必須項目を機械検査"></a>
## 分配审查的候选证据的必需品机械检查

新分布报告添加了格式版1并在候选考试成功时要求计划列表、日志、公开目录、再生目录、旅行考试。对抗添加格式版本到复制现有Ubuntu CI成果的反对,通过,拒绝切断播放目录的记录。新生成器的隔离分布未确认。

<a id="公開候補配置の再生成と版付き識別子の運用"></a>
## 公开候选人配置的重生和版与识别器的运营

f145522的源头分开输出前两次产生的目录完全一致。两方的15个计划和标准文件与相同的目录和工作树合并。正式发行委员会的目录连接和公开身份证的保留反映在公开政策中。没有正式向外公开。

<a id="候補audio-modelのcommon参照を固定54に照合"></a>
## 候选人的Audio Model的Common参考固定 5.4 相匹配

在公开配置验证中,添加了STFT窗口资产ID、STFT扩展和EditPlan未解决的对象ID的参考点。窗口资产 ID 的参考转换为相同的Common的Extensions,目录的黑客也拒绝更新了对比。Windows 候选人合格考试通过。SDK的实施没有变化,隔离分配未确认。

<a id="候補coreの継承参照先を公開配置で照合"></a>
## 候选人Core的继承参考公开配置

候选人加入了Core的Musical Model、Notation、Interchange、Special Tracks的参考与固定5.4兼容ID相匹配的测试。在Windows的候选人合格测试中确认,Noteation转向现有Interchange,目录黑客也拒绝更新对比。隔离分配未确认。

<a id="継承スキーマの完全バイト固定を検証"></a>
## 继承斯基马的完整工作固定验证

对固定 5.4 通用方案的改造被替换为空白,并添加了 JSON 值、文件长和更新后目录黑客集合的对比。公开候选人配置的验证被拒绝,因为与 5.4 固定记录不一致。Windows 候选人合格考试通过。此分离的CI不确认。

<a id="候補スキーマ識別子と配置の対照を追加"></a>
## 添加候选人计划识别器和配置的对比

添加了对比,只改变 Manifest 图表 ID 和对比,将图表中的 ID、图表和字符串集成到配置和不同的 ID。在 Windows 中重新生成候选人公开配置,并通过候选人计划匹配测试。隔离分配CI未确认。

<a id="候補スキーマ識別子の割当根拠を決定記録に追記"></a>
## 候选人斯基马身份证的分配依据添加到决议记录中

版型候选人URI和未改变内容的5.4继承方案的旧ID、完整的字符保持处理。在Windows上播放了候选人配置,并检查了16个文件和15个图表的离线编辑。正式登记和公开未进行。

<a id="移行書き出し拒否の隔離配布証拠を公開方針に反映"></a>
## 转移出发拒绝分离分配的证据反映在公开政策

CI 46259222972 成功了两个OS的隔离分配和原住民候选人的所有四个工作。未知Production扩展的写出拒绝和未创建的输出先保持被记录为验证。现有输出保护的后续对比被区分为Windows实验。在正式版的条件表中相互参见了候选公开方案和文档版的响应。

<a id="移行保留時の出力保護を対応表へ反映"></a>
## 转移保留时的输出保护回应表中反映

兩個Converter的Windows實驗反映在相應表和狀態簿中。在转移时区分了I/O保护和Audio Model下载的证据,并记录了音频重组未确认。CI 46259222972 包括先前的写作拒绝,在记录时正在进行隔离分配。

<a id="移行保留時に既存の出力先も保持することを確認"></a>
## 确保在转移保留时保持现有输出前

在未知的扩展留下的保存Render转移中,除了输出点未创建的情况外,如果指定现有文件,则确保Converter 将保持其字符串和输入 ZIP。Windows 测试成功了。以前的CI 46259222972 既是 OS 原始人成功,分发是在记录时进行的。

<a id="状態台帳の残作業を製品非依存の条件に整理"></a>
## 状态簿的残留工作安排在产品不依赖条件下

从现状记录中取消了对特定产品的整合为残条件的描述。保留过去的实验记录,并将独立主机的相互操作、Score的意义验证、再生验证列为残留工作。JSON 和 JSON 的差异CI 46259222972 包括在转会保留时写入拒绝,在记录时正在执行。

<a id="移行保留時のconverter出力契約を記録"></a>
## 转换时的转换输出合同记录

在重新发布后,未知扩展的计划在Ubuntu macOS的CI 46258978642上通过了4个工作岗位。在随后的Windows测试中确认的migrate-draft的终端值和标准输出JSON反映在手册和响应表中。写出拒绝的额外案例的隔离分配未确认。

<a id="未知拡張が残るconverter書き出しの拒否を照合"></a>
## 未知的扩展留下Converter写作拒绝

即使指定保存Render的重新发行,如果未知的扩展仍然存在,则确认两位转换器的移民导航将返回JSON的计划导航相同阻碍原因,并保留原来的ZIP而不产生输出。Windows的音频模型测试成功。额外对抗的隔离分配未确认。
