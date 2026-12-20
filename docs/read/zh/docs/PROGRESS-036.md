<a id="開発引き継ぎ記録"></a>

[SDK 1.1.27 · 集成候选版](releases/SDK-1.1.27.md) · OSTF 6.0.0
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-036.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-036.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-036.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-036.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[HPSS 持续声和打击成分](../sdk/source-separation/README.md) 在 Windows x64 上验证了迁移后的共享库和静态库。独立 C 宿主将 16 kHz 的 2,880,037 个立体声帧分为 44 块，两路输出与整段处理逐位一致。验证了三个取消点、短读及拒绝写入。合成敲击泄漏到持续声的量为 −3.69 dB。真实录音与其他系统待验证。下一步在 Linux 和 macOS 上运行 ctest --test-dir build-client -C Release -V。

[单音歌声区间编辑](../sdk/portable-dsp/README.md#pitch-range-v1) 已在 develop 的 a74088f09 上验证。Windows 通过六项编辑和十三项分析测试。一位歌手的四次录音平均绝对误差为 0.792 音分，最大 3.489。八处边界均无跳变变化，全长和区间外 PCM 一致。尚未进行听感与 DAW 测试。下一步用多位歌手录音做边界盲听。

[核查并修正 PDF 乐谱](../examples/sdk/score-recognition/README.md) 已在 develop 实现。在 Windows 上运行 python examples/sdk/score-recognition/verify.py，核对了矢量与模拟扫描中两小节的七个音符、一个休止符、临时记号以及拒绝无法读取或冲突的数据。修正后的 Core 候选逐字节一致。实际扫描和外部引擎待验证。下一步使用授权明确的实际扫描件。

[选区生成验收测试](../examples/sdk/scoped-generation/README.md) 已在 develop 的 0a3cea3c0 验证。SDK 1.1.26 TypeScript 构建及四项测试通过。Python 和 JavaScript 核对六种选区各两个方案、一次性应用方案 B，并通过撤销恢复原字节。验证了 3/4 到 6/8、持续的 F 音以及周围旋律和选区外数据的保留。实际 DAW 与全套测试待运行。下一步定义 5/4 拍组后重测。

[离线歌声接入示例](../examples/sdk/offline-singing/README.md) 在 Windows 上用 Python 和 Node.js 验证了辅音提前、速度变化、两声部 PCM 位置及音高变化。使用了测试音。歌唱质量、多语种发音与实时处理尚未评估。下一步验证延迟补偿。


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

[全部记录](PROGRESS.md) · 3501–3532

<a id="2026-12-18-sdk-1126を正式公開"></a>
## 2026-12-18 正式发布 SDK 1.1.26

六个发布文件的 SHA-256 均一致。已发布的 npm 和 wheel 通过验收 ZIP 复现，重新打开和撤销后 WAV 一致。

<a id="2026-12-18-independent-distributions"></a>
## 2026-12-18 独立分发

[发布清单](../../../releases/APPROVAL.txt) · FEATURES.tsv · Keys 0.24.0 · Windows x64 MSVC · 48000 samples · energy 113.58265251 · 2/2 ZIP.

[HPSS + Portable DSP 2026.12.18-rc.1](../../../releases/receipts/Independent-2026.12.18-rc.1.json) · GitHub 预发布 · 5c1cc1f30 · Windows x64 · C 1/1 · C++ 6/6 · SHA-256 一致 · 清理 1,460 个文件，释放 318,184,008 字节。

## 2026-12-18 Keys 0.24.0

[Instrument DSP](../../../../sdk/instrument-dsp/README.md) · C++17 · Windows x64 · 测试通过，30 个 WAV 完全一致。18 种负载条件中部分出现超时。下一步将单独测量 CPU 时间。

<a id="2026-12-18-受入zipで復元判定からundoまで検証"></a>
## 2026-12-18 从验收 ZIP 验证恢复预检和撤销

隔离安装的开发版重放了十四种恢复场景。使用同一验收 ZIP，通过 Python、JavaScript 和 Package C 核验了七项错误输入、预设恢复、重新打开与撤销。原始归档和既有输出均保留，恢复后的 WAV 一致。

<a id="2026-12-18-ネイティブ状態の復元を事前判定"></a>
## 2026-12-18 加载前评估原生状态恢复

Python 和 JavaScript Plugin API 在十四种恢复场景中一致，包括渲染器缺失、格式、ID 或版本变化、旁路、缺失保存状态和归档过期。检查保留了原始 OSTFP 和保存状态的标识。

<a id="2026-12-18-配布zipからostfp試験を再現"></a>
## 2026-12-18 从分发 ZIP 重放 OSTFP 测试

使用 1.1.26 候选 npm 和 wheel，七项保留音频诊断与 Package C 一致。恢复的 WAV 在重新打开及撤销后均一致。重放拒绝了错误的 ZIP 哈希和已修改的工程。

<a id="2026-12-18-sdk-1126-配布候補"></a>
## 2026-12-18 SDK 1.1.26 分发候选版

SDK 1.1.26 统一保留音频和不透明文档绑定的诊断。将基于候选提交在三个操作系统上验证分发产物和兼容性。

<a id="2026-12-18-代替音声一覧の型違いを診断"></a>
## 2026-12-18 诊断保留音频列表的类型错误

在 Windows x64 上，C ABI、Python 和 JavaScript 对类型有误的列表或项报告了相同的位置。31 个保留音频用例全部通过，恢复预设后也再现了同一 WAV。

<a id="2026-12-18-保存済み音声の範囲オブジェクトを検証"></a>
## 2026-12-18 验证保存音频的覆盖范围对象

在 Windows x64 上，当覆盖范围对象缺失或为文本时，C ABI、Python 和 JavaScript 返回相同的替代音频 ID 和覆盖范围 JSON Pointer。保存音频的 28 项检查以及预设恢复后的 WAV 回放均通过。

<a id="2026-12-18-保存済み音声の試聴範囲を検証"></a>
## 2026-12-18 验证保存音频的试听覆盖范围

在起始 Tick 缺失或时长为文本时，Windows x64 C ABI、Python 和 JavaScript 均阻止试听，并指出同一替代音频的覆盖范围。保存音频的 26 项检查全部通过，撤回和恢复预设后的回放生成了逐字节一致的 WAV。

<a id="2026-12-18-付随文書の素材紐付けを診断"></a>
## 2026-12-18 随附文档绑定诊断

Windows x64 C ABI、Python 和 JavaScript 拒绝了四种指向必需或可选 supplement 和 metadata 文档的无效绑定。清单行、资源 ID、原档及乐谱概览的可用性一致。也测试了无绑定的随附文档的现有行为。

<a id="2026-12-18-sdk-1125-正式公開"></a>
## 2026-12-18 SDK 1.1.25 正式发布

SDK 1.1.25 已正式发布。Windows、Ubuntu 和 macOS 的分发与原生验收全部通过。从公开页面下载的六个文件均与记录的字节数和 SHA-256 一致。发布同时包含 OSTFP 验收素材、预期诊断及复现步骤。

<a id="2026-12-18-sdk-1125-配布候補"></a>
## 2026-12-18 SDK 1.1.25 分发候选版

已准备 SDK 1.1.25 分发候选版，包含 OSTFP 诊断、记谱预览和独立宿主 CLAP 跳转验证。已发布规范仍为 6.0.0。三平台分发和原生验收使用同一候选提交。

<a id="2026-12-18-ostfp紐付けの欠落と重複を診断"></a>
## 2026-12-18 OSTFP 绑定缺失与重复诊断

Windows x64 C ABI、Python 和 JavaScript 能区分未声明的素材 ID、目标文档缺失和资源绑定重复。三种方式在清单行、资源 ID 和拒绝原因上保持一致，并保留对原档和乐谱概览的访问。现有的严格 C ABI 拒绝了这三种情况，未写入输出。

<a id="2026-12-18-ostfp素材種別の診断"></a>
## 2026-12-18 OSTFP 资源类型诊断

在 Windows x64 上，当 DSP 资源被指定为 Expression 类型时，C ABI、Python 和 JavaScript 一致返回清单绑定位置、资源 ID 和拒绝原因。旧版 DLL 漏报了错误。原始归档和乐谱概览仍可用，相关操作被拒绝。现有的外部素材复检和已保存音频试听测试也通过了。

<a id="2026-12-18-歌声合成の内部プレビュー"></a>
## 2026-12-18 内部歌声合成预览

基于 develop 的 e5995aea7 添加了 [Python 歌声合成示例](../examples/sdk/singing/README.md) 。在 Windows 上使用 check.py 和 preview.py 验证了三个 OSTF 6.0.0 声部，每个五秒，24 kHz、16 位。两种音色的起始独唱 D4 均估算为 292.68 Hz。听感和外部编辑器导入尚未验证。下一步处理显式指定的辅音提前发音。规范和公共 API 保持原样。

<a id="2026-12-18--保存した音声の再読込"></a>
## 2026-12-18 — 重新打开已保存的音频

在哈希、媒体类型或字节长度不符的三个本地绑定案例中，C ABI 1、Python 和 JavaScript 返回了相同的诊断代码、素材 ID 和绑定位置。原件和已验证的乐谱概要仍可用，整个版本的读取、编辑、预览及渲染均被阻止。

原生读取器的跨平台汇总现要求移设恢复与三种语言的打开报告指向同一原件和已验证的外部文件，并检查同一素材 ID 在不同文档中的绑定不会相互干扰。旧版发布证据仍可按原有条件复验。Ubuntu 文档检查报告过期的四种语言 API 索引已重新生成。

移设后的 Package C 回放会在恢复外部素材后，将剩余的本地绑定诊断与脚本版样例比较。Windows x64 上通过了五个案例、两项输入对照、两项缓冲区重叠对照和本地文件复检。

Package C 现在也会报告 Core、Portable DSP 和 Musical Expression 资源缺少本地绑定的情况。共用 ID 的测试中，完全未绑定时报告三项，只绑定 DSP 后仍报告 Core 和 Expression 两项。C ABI 1、Python 与 JavaScript 的结果一致。旧 DLL 未通过新增验收检查。

Package C 打开评估在验证外部预设和音频后，也会报告尚未绑定的 Production 素材。对同一 OSTFP，Windows x64 C ABI 1、Python 与 JavaScript 的诊断代码、成员路径和素材 ID 一致。原件标识以及已验证的外部素材标识仍可查询。重新打开和撤销检查通过。

在同一个 Transit 进程内通过预演确定音频线程，并仅对该线程进行等待采样。59 次查询的最短耗时为 28.9852 ms，最长的实测回调仅为 0.2952 ms。没有查询完整落在回调区间内。跳转后的 PCM 与参考一致。当前环境下，Windows 拒绝启动更精细的 WPR 采集配置。

播放中跳转验证器现在可接收独立的 Windows 等待观测。Null Audio 测试中跳转后的 PCM 与参考一致。35 个样本中没有一个完全落在目标线程的回调内。报告提供覆盖情况和无法归属的原因。调度等待仍待验证。

使用校准后的计数器复测了两个宿主的播放中跳转。边界的两次回调均未记录受监测的内存分配、释放或 I/O 增量。Transit 在跳转后的另一次回调期间记录到宿主进程的其他 I/O 增加一次。两个处理器的输出均与参考一致，并通过 QPC 记录了回调间隔。等待原因和设备输出仍待验证。

第二个 Windows x64 宿主在播放中跳回第 0 帧，使用同一个已恢复的预设逐字节重现了全部 48,000 帧。Null Audio 会话的素材从第 4096 帧开始。宿主状态与插件的工程时钟分别记录。未观察到显式重置。

Windows x64 WASAPI 宿主在播放中跳回第 0 帧。跳转前 28,800 帧和跳转后 48,000 帧均与参考 PCM 逐字节一致。跟踪未记录显式处理器重置。本次采集未测量内存分配、阻塞或设备输出。验证器与指南区分播放中跳转和停止后重播。

Windows x64 上的 CLAP 参考宿主验证了载入已恢复预设后的显式重置。不重置时，检测器的历史状态改变了第一块的输出。重置后，按 256 和 509 帧分块处理得到的 48,000 帧 PCM 与已保存预设均逐字节一致。仍需验证实际 DAW 播放中的跳转，以及本项测试在 Linux 和 macOS 上的结果。

SDK 1.1.24 已正式发布。Windows、Ubuntu 和 macOS 均通过分发验证。从 GitHub Releases 重新下载的六个文件，其哈希与字节长度全部匹配。

第二个宿主使用 WASAPI，在重启后匹配了全部 48,000 帧参考 PCM。核验工具现在也支持从工程第零帧开始的素材。

独立宿主使用恢复后的预设，在回放中停止并从第零帧重新播放。重启后 48,000 个立体声帧与参考 PCM 一致。未观察到 CLAP 重置调用。核验程序拒绝了错误起点、缺少重启、被更改的 PCM 和超时回调。

参考命令使用独立核验过的哈希检查回调 ZIP。首次回放和重新打开后的四份捕获均匹配参考音频。命令拒绝了被修改的 WAV、重复成员、错误的起始帧以及 OSTFP 未声明的预设。

在 Windows x64 上，使用 WASAPI 的 REAPER 7.86 和使用 Null Audio 的 Transit 0.7.6 共用同一重新打包的 OSTFP 和已核验的 CLAP 预设。首次回放和新进程重新打开后，48 kHz 下 48,000 个立体声 Float32 帧均与参考数据逐字节相同。REAPER 每次为 334 个 144 帧回调，Transit 每次为 94 个 512 帧回调，均未超出块时限。Transit 宿主进程首次记录 1 次其他 I/O，重新打开后记录 12 次。未测量阻塞和 Transit 的物理输出。

已准备 SDK 1.1.24 发布候选版本。基准提交通过本地 TypeScript 构建及各 SDK 的 26 项记谱测试。候选提交仍待三平台分发验证及正式发布。

重新打包的 OSTFP 通过了新的 SHA-256 核验，并恢复了必需的 CLAP 预设。256 和 509 帧离线处理结果与 48 kHz 下 48,000 帧参考 PCM 一致。REAPER 7.86 首次打开和新进程重新打开均在 334 次回调中匹配参考。实测块长为 144 帧，未超过块时限。首次运行观察到宿主 I/O，未测量阻塞。

将 Transit 会话和素材移动到新目录，并在临时移开原目录的 WAV 后重新打开。48 kHz 的 36,000 帧 Float32 输出与移动前完全一致。参考工具拒绝缺失的保存 WAV 或更改后的单个样本。32 项回归测试通过。五项旧验证文件或 Rust 文件经哈希核验转移到 E 盘，C 盘可用空间增加了 89,710,592 字节。

Transit 0.7.6 直接打开了同一 DAWproject。移动后撤销恢复了 12,000 至 24,000 帧的放置范围，在新进程中重新打开保存的会话后也保留了该范围。两次 Float32 输出的 36,000 帧完全匹配。计入声像规律后，左右声道相对参考的最大误差均为 2.5e-8。

重新打包的 OSTFP 外部音频导出为 DAWproject，在 REAPER 7.86 中保存并在新进程中打开。两次导出的 48 kHz 单声道 PCM16 共 36,000 帧全部匹配，其中包括第 12,000 至 24,000 帧的音频和两侧静音。31 项参考测试全部通过。

参考保存程序现已结合 Package C 和脚本验证。对需要外部音频和预设的 OSTFP，Python 与 Package C 对新 ZIP 哈希及两项素材的标识取得一致。缺少音频的重试保留了先前的保存结果。六个旧 Rust 库复制至 E 盘并通过哈希核验，C 盘可用空间增加了 49,319,936 字节。

参考示例核验外部预设并重新打包 OSTFP。使用 SDK 1.1.23 时，Python 保存的十个成员与原件字节一致，JavaScript 使用新哈希后返回相同的打开诊断。测试确认拒绝旧哈希、缺失或不匹配的素材以及已占用的保存路径。删除四个共 69,233,450 字节的旧 Rust 中间文件后，C 盘可用空间增加了 51,748,864 字节。

开发从 SDK 1.1.23 恢复。Web 接收方在启动浏览器前核验 PCM 报告、原始 OSTFP、采样率和片段位置。使用隔离安装的公开 Python wheel，30 项测试以及 Edge 中 44.1 kHz 和 48 kHz 的比较全部通过。

<a id="2026-12-17--外部プリセットの復旧再検査"></a>
## 2026-12-17 — 外部预设恢复与复验

> SDK 1.1.23 已正式发布。Windows、Ubuntu 和 macOS 上的分发与原生验收均已通过，重新下载的十项发布文件的字节数和 SHA-256 全部一致。根据用户要求，发布核验后暂停自动开发。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.23) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50043687368) · [发布记录](../../../releases/receipts/SDK-1.1.23.json)

为释放 C 盘空间，删除了 native-media-check 与 overview-proof 中 656 个过期的 Rust 增量编译缓存文件，共 98,404,036 字节。保留了已链接的二进制文件和验证记录。

两个 Edge 进程分别从不同路径重新打开已保存的 DAWproject，生成的 WAV 字节完全一致。44.1 kHz 的 88,200 帧单声道 PCM16 全部匹配已审核窗口。29 项参考测试全部通过。

接收方宿主的 PCM 比较器支持指定窗口报告的 SHA-256。即使嵌入的 PCM 及其哈希同时被替换，它也会在打开音频前拒绝该报告。同一报告通过了独立 DAW 的 48 kHz 保存输出和 Web 接收方的 44.1 kHz 输出核验。

SDK 1.1.23 候选版包含外部素材恢复、乐谱编辑和 CLAP 侧链播放验证。规范保持 6.0.0，兼容性检查覆盖 SDK 1.0 的九项稳定操作和现有 ABI。

分发 CI 检出过时链接后，重新生成了 JavaScript 和 TypeScript 归档 API 参考，并更新了四种语言中指向 OSTFP 交接示例行的链接。将九个生成的调试符号文件复制到 E 盘，核对 SHA-256 后删除 C 盘上的重复副本，释放 76,001,280 字节。

Ubuntu 分发任务通过了两项素材的本地恢复测试。后续试听交接测试仍要求旧版诊断结构，因此更新为将新增字段与未提供本地素材时的初始评估比较。分发验证现在要求三个运行环境的归档标识、素材标识和各项操作判定一致。

可分发的 Package C 验收测试现在支持核验迁移到其他目录的必需音频文件和预设。在 Windows 上从源码树外重放后，归档和乐谱标识保持不变，依赖素材的操作从被阻止转为需要单独检查。分发 CI 已加入同一项测试。

当本地恢复文件无法读取时，Package C 参考宿主现在也会返回归档标识、乐谱概要和各项操作判定。Windows 上的 C、Python 和 JavaScript 对第一个或第二个文件缺失以及文件超限的情况结果一致。若归档哈希有变化，则在读取素材之前拒绝恢复。

若指定文件缺失或超过容量上限，Python 和 JavaScript 参考宿主会返回素材 ID、输入位置、归档标识和各项操作判定。使用已发布的 SDK 1.1.22 验证，两种宿主均保留乐谱概要，并在收到正确文件后恢复读取同一份 OSTFP。

侧链核验器可直接读取同一次录制的 Windows 内核原始事件。它核验进程、QPC 频率及录制范围，并自动选择回调和阳性对照线程。本机 WPR 拒绝启动采集（0x80070005）。原始事件转换已通过测试数据验证。独立宿主持续播放的实际采集仍待验证。

侧链播放示例可将 Windows 内核等待与文件读取关联到已与 PCM 核验的回调区间。它排除所选回调外的事件，并拒绝事件丢失、线程覆盖不足以及仅含标记的记录。独立宿主持续播放的内核采集仍待验证。

将 Windows 独立等待观察与八秒侧链播放进行比对。等待对照成功，但 185 个样本中没有一个可归属到回调线程的回调区间。该结果无法确认回调是否等待。PCM 在停止后达到上限时，完整播放窗口仍可核验。播放区间不完整和来自不同进程的样本均被拒绝。

独立 DAW 在另一进程重新打开后，以 48 kHz 连续播放八秒，重现了全部八次阈值切换和 384,000 帧立体声 PCM。每次 750 个回调均未超过块周期。回调线程的 Debug CRT 分配和释放为零，进程范围内分别记录到 19 和 45 次其他 I/O。未测量逐线程 I/O 和等待。

保留的 96 kHz 宿主比对将五份回调记录和四份 Float32 混音汇集在一个 ZIP 中。从另一目录复核了事件位置和 PCM，无需加载原宿主或插件。复核拒绝了不匹配的摘要、额外成员以及对 PCM 或测量记录的更改。

第二个 DAW 接收了 96 kHz 素材和 dBFS 阈值，保存后在另一进程重新打开时仍能保留。它的 1024 帧离线回调与第一个宿主的 144 帧回调均在第 21120 帧送达变化，比较的 14,400 帧全部一致。第二个 DAW 在静音设备上以 512 帧回调实时播放，也复现了相同的 PCM。

同一阈值和释放测试在独立 DAW 的 44.1 和 96 kHz 离线导出中运行。在每种采样率下，另一进程重新打开保存的会话后，220 ms 的事件位置和回调 PCM 均一致。各次导出的 Float32 WAV 对应区间也与回调一致。音频设备播放仍为 48 kHz，其跟踪记录无法作为其他采样率的证据。

独立 DAW 在 48 kHz 下于第 10560 帧送达阈值阶跃，即 144 帧回调块内的偏移 48。在另一进程重新打开保存的工程后，事件位置和全部 7200 帧 PCM 得以重现。检测输入在第 11040 帧静音，解析包络最大误差约为 1.49e-8。验证器分别拒绝了延迟一帧的事件和被改动的 PCM。

Windows x64 的 CLAP 参考宿主在 44.1、48 和 96 kHz 下验证了 20 ms 的阈值变化和 30 ms 的检测输入关闭。各采样率下，单次回调与不等长回调逐字节一致，与包络解析解的最大误差约为 1.42e-8。另一次 Debug 测试检测到阳性对照，各采样率的 512 次回调内均未观察到 CRT 分配、释放或同步 I/O。

已发布的 SDK 1.1.22 Windows x64 C ABI 验证了 44.1、48 和 96 kHz 的侧链压缩。10 ms 起音和 20 ms 释放按各采样率换算为帧。分块时，20 ms 的曲线切换恰在块起点。每种采样率下不同分块的 PCM 字节完全一致，且全部帧都符合包络解析解的容差。

Windows x64 的 Web Audio 将同一素材离线转换为 44.1 kHz，片段末尾向下取整至 [11025,38587)，且无尾音。其边界和全部 88,200 个 PCM 帧已单独核验，DAW 的末尾向上取整并带有 41 帧尾音。

验证了接收端 44.1 kHz 导出。48 kHz 区间 [12000,42000) 经末尾向上取整映射为 [11025,38588)。未声明尾音时在第 38588 帧拒绝。提供单独导出的 41 帧尾音后，完整的 88,200 帧 PCM 一致。

在独立接收宿主中载入保留 WAV，并将 48 kHz 的 96,000 帧渲染与 JavaScript 检查点区间逐字节比较。修改静音区域的一个采样后，返回了不匹配的绝对帧。

Python 试听读取器改为使用只读 SQLite。对比了 Python 与 JavaScript 在路径缺失、无关 SQLite、非 SQLite 数据、试听记录缺失和无效 UTF-8 时的诊断。未创建文件，源字节保持一致。

JavaScript 参考读取器可从已保存的试听结果返回绝对帧区间的 PCM16。撤销前后，片段边界、静音区间和零帧区间均与 Python 结果逐字节一致。

SDK 1.1.22 已正式发布。重新下载的 10 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.22) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50003029927) · [发布记录](../../../releases/receipts/SDK-1.1.22.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-offline-preset-acceptance.zip) · [跨宿主原生状态恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.22/OSTFP-cross-host-native-recall.zip)

Python 与 JavaScript 的已保存 PCM16 采样率、帧数及 SHA-256 一致。将帧范围延长一帧后重新计算路径哈希，两者仍拒绝该配置，并保留 SQLite 和 WAV 字节。

已准备 SDK 1.1.22 分发候选版本，保留 OSTF 6.0.0。候选提交通过三平台检查后将核验分发文件。

JavaScript 参考读取器通过原检查点 SHA-256 识别出具有相同修订号、素材和 WAV 的重新打包 OSTFP。它在打开外部文件前拒绝替换，并保留了两个保存结果和 WAV。

通过 C ABI、Python 和 JavaScript 比对了同一 OSTFP 的五种双素材恢复情况。部分恢复保留原始字节，并继续阻止试听和离线渲染。两项均恢复后，两种操作分别进入自己的核验流程。

Windows 和 Linux 分发任务发现 TypeScript 公共 API 索引中的声明行号过时。已重新生成索引，并更新全部四种语言中的声明链接。

使用同一 OSTFP 和预设，在撤销前后重新打开 Python 试听检查点，与 C ABI 1 的开封诊断进行比对。必需素材缺失、不匹配以及恢复后的试听判定一致，已保存的 WAV 得以保留。

通过只读 SQLite 在 JavaScript 中重新核验了 Python 保存的试听检查点。比较了正确、缺失、不匹配的预设、过期修订和撤销后重新打开的情况。核验保留了 SQLite 和已保存 WAV 的字节。

删除了四个可重新生成的 CLAP 测试调试符号文件，在 C 盘释放了 36,986,880 字节。核验在 E 盘进行。

SQLite 试听检查点现在保存打开时核验的外部素材标识。重新打开和撤销后可再次核验同一素材；缺失或不匹配时，试听选择、PCM 和工程修订号保持一致。

JavaScript 在写入经 Python 审核的保留音频或原生状态前，会用 SDK 重新核验同一 OSTFP 和素材。必需预设缺失或不匹配时返回 Manifest 中的位置。成功保存的 WAV 字节与原有的交付评估保持一致。

C、Python 和 JavaScript 现在报告已核验外部素材的 ID、Manifest 位置、摘要及字节数。Windows 上用同一个 OSTFP 核对了预设缺失、不匹配、恢复、原始归档过期和损坏的情况。恢复后仍按操作分别判断。

已将不依赖 DAW 的验收测试加入分发 CI。测试区分必需预设缺失和不匹配，检查提供正确字节后的恢复，拒绝移动后的片段，并核对撤销后保存的新关联记录与 PCM。

在 REAPER 7.86 中导入从同一 DAWproject 提取的 WAV，分别保存移动后和撤销后的工程，并在独立进程中重新打开。移动后的存档被拒绝，撤销后 48 kHz 的 96,000 帧单声道 PCM 与初次导出完全一致。接收端也核对实际导入 WAV 的 SHA-256。

在 Transit 中将片段从第 12,000 帧移到第 24,000 帧并保存后，接收端拒绝了该存档。仅恢复声明的位置时，混音核验仍在第 12,005 帧失败。撤销并重新保存后，48 kHz 的 96,000 帧立体声全部一致，关联记录也在独立进程中通过核验。

在 Transit 0.7.6 中添加空 MIDI 轨道、另存工程，并在独立进程中重新打开。新轨道得以保留，48 kHz 的 96,000 帧立体声 PCM 和片段位置一致。新关联记录需要旧工程和旧关联记录，并拒绝不匹配的上一个工程。

接收端重新核验前后两份原生工程和先前的关联记录，再写入替换后的关联。已用两份真实 DAW 的归档记录验证交接，并拒绝来自其他存档的关联记录及原始归档不同的情况。

DAWproject 接收端在独立文件中保存原始 OSTFP 与原生工程的关联，供新进程复核。测试确认会拒绝使用未核验的来源保存记录、覆盖现有记录或将记录用于其他 DAW 工程存档。

DAWproject 交付记录现在标识原始 OSTFP 的乐谱、制作文档、DSP、输入、设置及保留的 WAV。已在 Windows 上重新核对两份实际 DAW 的保存记录，确认工程与 PCM 的字节保持一致，并拒绝了不匹配的 DSP。

OSTFP 预览与交付示例现共用保存失败诊断。在 Windows 上可明确指定 Python，以免覆盖的方式发布到 exFAT。已检查 NTFS 的链接路径及 exFAT 的发布、拒绝和并发保存。

参考宿主随留存音频的播放选择保存原始 OSTFP、已批准媒体、DSP 与设置标识。重新打开时会拒绝具有相同 PCM 的另一份归档。已验证旧检查点仍可播放。

如果缺少设备状态字节，OSTF Tools 参考宿主会在写入前拒绝 Apply、Undo 和重新加载。Undo 或回滚完成后会复查所有已采集的设备，识别不完整的恢复。

验证器可将 DAW 的回调 JSON 和 PCM 直接与已审查的 OSTFP 对照。两个宿主的三次 48 kHz 回放具有相同插入 PCM。已拒绝修改的 PCM 及早先运行的录制，并通过人工事件验证了自动 QPC 区间。

共用录制流程通过了 GitHub Actions 上的 Windows 对照测试。真实 DAW 在 48 kHz、256 帧下记录了 211 次回调及两项 QPC 对照。插入 PCM 与以前的验证结果一致。仍未获得该次 DAW 运行的内核事件。 [Windows 内核回调证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49971580154)

将 Windows 内核归属绑定到已固定散列的原生增益回放报告及原始 OSTFP。两个独立 DAW 保留的四次 48 kHz 回放具有相同的已验证插入 PCM。人工事件测试区分回调等待和后台读取，并拒绝过期报告、覆盖不全和外部进程线程。

Windows 对照试验通过，共记录 5,913 条原生内核事件且无丢失。回调线程与另一线程的等待和读取得以区分，保留的 JSON 可用公共校验器重放。实际 DAW 的回调归属仍待测试。

新增 Windows 验收任务，将独立采集的内核等待和读取与对照及回调时间窗进行比较。托管环境验证待完成。

新增 Windows 原始 ETL 解码和限定线程选择，再进行回调归属分析。MSVC 从公开 QPC ETL 解码了 1,342 条线程生命周期记录，拒绝了不完整的跟踪，37 项 Python 检查通过。Windows 拒绝此账户进行实时系统采集。

SDK 1.1.21 已正式发布。重新下载的 10 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [发布记录](../../../releases/receipts/SDK-1.1.21.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [跨宿主原生状态恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

SDK 1.1.21 候选版本包含两个独立宿主的重新打开与离线 PCM 对比、Windows 等待诊断和独立 Portable DSP 效果。发行 CI 将在三个平台对确切提交验证与 SDK 1.1.20 的兼容性。

第二个独立 DAW 保存并重新打开了恢复必需预设的同一编辑后 OSTFP，在 48 kHz 下进行核对。30,000 个增益值和自动化后的状态一致。每个宿主重开前后的 PCM 字节完全一致。比较全部 42,128 帧的 PCM24 和 Float32 输出，最大差异为一个 PCM24 码。检查拒绝重复使用同一宿主，以及修改预设、增益或波形的输入。

独立 DAW 对编辑后的 OSTFP 恢复原生路径并离线渲染 48 kHz 音频。初次载入状态与批准的字节一致。在新进程重新打开后，30,000 个增益值、自动化后的状态和立体声 PCM24 一致。两次渲染与参考值的最大差异均为一个 PCM24 码。验证拒绝了旧保留 WAV、错误预设以及被修改的状态和 PCM。旧记录的重放也通过。

OSTFP 接收示例现在独立评估原生状态准备和保留 WAV 比对。恢复必需预设后，会按更新的增益计划准备原生状态，同时拒绝旧的保留 WAV。47 项回归用例分批通过，其中 JavaScript 发布在 NTFS 上验证，原生恢复由重新构建的 CLAP 参考宿主验证。仍需在独立 DAW 中检查状态加载和播放。

已添加将 Windows 已解码内核事件转换为回调核对区间的处理。读取归属发起线程，等待结束于线程变为就绪时。检查会拒绝事件丢失、未配对事件、ID 重用和回调覆盖不完整。35 项回归测试全部通过。实际 DAW 内核 ETL 的获取和解码仍待验证。

Windows 测试进程记录了等待和文件读取的 ETW 事件，并用原始 QPC 时间戳进行核对。重放匹配到回调内的一次等待和一次读取，以及另一线程上的一次并发读取。事件和缓冲区均无丢失。MSVC 将警告视为错误的构建和 32 项回归测试全部通过。实际 DAW 的内核事件验证仍待完成。

Windows 独立观察器现在可以指定单个线程。使用 MSVC 将警告视为错误完成构建，检测到受控等待，确认原有的进程范围采样仍然可用，并拒绝了其他进程和已退出的线程。30 项回归测试全部通过。保留的实机记录中，初次播放和重新打开时，针对回调线程的查询分别耗时 41.2 ms 和 38.4 ms，最长回调分别为 133.1 µs 和 155.2 µs。下一步将单独评估适用于短回调的事件观测。

Windows 独立等待报告现在给出查询无法归属到回调的原因。保留素材包含 89 个回调和 44 次查询，其中 43 次来自其他线程，1 次在播放范围之外。29 项时钟和等待观测回归测试全部通过。下一次实机测试将把独立采样集中在宿主回调线程上。

SDK 1.1.20 已正式发布。重新下载的 9 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [发布记录](../../../releases/receipts/SDK-1.1.20.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

SDK 1.1.20 的首次候选检查因记录版本不同而拒绝了 1.1.19 的侧链录制。复验现保留原始记录版本，并对兼容记录校验归档、预设、素材及 PCM。已发布的 CLAP 和 VST3 素材在隔离安装的 1.1.20 wheel 中复验通过。

已准备 SDK 1.1.20。两种本地软件包在隔离环境中均报告了候选版号。安装后的 wheel 通过七项接收器回归测试。macOS 原生 AU 恢复测试也通过。发布需核对该候选提交在三个操作系统上的分发和兼容性结果。

新增了必需外部 AU 预设的验收测试。在 Windows 上根据保留的 macOS 录制重建了五组参考输入。缺少或不匹配的预设会报告资源 ID 和 Manifest 位置。授权后，44.1 kHz 和 48 kHz 的计算 PCM 均匹配，未授权重放会被拒绝。macOS CI 将验证原生 AU 状态回读和 PCM。CLAP 恢复及修正后的 API 检查已在三个系统通过。

在[分发 CI 49929734176](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49929734176)中，Linux、macOS 和 Windows 的参考宿主均成功恢复预设并重新渲染同一份在 Linux 生成的 OSTFP。该运行保留了原始素材和三份报告。[运行 49931019004](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49931019004)包含 Python API 参考链接修复。已从 E 盘删除 76,506,647 字节的临时 API 索引归档和副本。

三平台分发流程中的 Linux 恢复测试通过。分发检查因现有 Python API 示例指向旧行号而停止。重新生成参考资料后只改动了该链接，生成检查通过。

新增了必需 CLAP 预设的 OSTFP 跨平台重放。Windows x64 上的 SDK 1.1.19 拒绝了缺失和不匹配的预设以及过期的归档标识。显式授权后，按 256 和 509 帧分块输出的 48,000 帧均与参考逐字节一致，且原始归档保持不变。CI 将在 Linux 生成的 OSTFP 传到 macOS 和 Windows 复验。

CLAP 恢复验证器现可区分音频回调线程事件、同一宿主的其他线程在同一时段的事件，以及其他进程的事件。16 项回归测试通过。启用按进程筛选的 Windows 文件事件时返回访问被拒绝（5）。专用会话已停止，E 盘上 65,536 字节的临时 ETL 已删除。校准后的事件捕获仍需允许访问该提供程序的 Windows 环境。

恢复 CLAP 预设后，WASAPI 播放使用了独立的 Windows 等待链采样器。首次和重开后的 PCM 对比及互斥锁校准均通过。48 次和 50 次查询均未按线程和完整时段匹配各自选中的 101 次回调。重放现可将独立事件或等待采样与 PCM 区间关联。下一步捕获经校准的调度和文件 I/O 事件。

第二个 Windows x64 宿主在首次和重新打开后，回调及 WASAPI 进程输出均与全部 48,000 帧参考一致。数字端点在观测音量下的最大误差为 1.93 × 10⁻⁹。验证器记录 QPC 的两端，并拒绝了四种更改后的输入，包括修改单个声道。下一步用独立等待证据对照 I/O 与回调区间。

使用 SDK 1.1.19 恢复必需的 CLAP 预设后，Windows x64 WASAPI 宿主的 48 kHz 连续 48,000 帧与参考一致。334 次调用最长 305.1 µs，低于 3 ms 块时长。校准后的调试 CRT 未观察到分配或释放。宿主进程记录了一次写入和一次其他 I/O，来源与阻塞未知。四个语言版本已加入复验命令，下一步验证第二个宿主。

<a id="外部プリセットの復旧をvst3の参照ホストと独立dawで確認"></a>
## 在 VST3 参考宿主和独立 DAW 中验证外部预设恢复

Windows x64 的 VST3 参考宿主在两个进程中用立体声主输入和单声道检测器恢复了保存状态。辅助总线与 2,400 帧 PCM 相同。独立 DAW 采用单声道主输入和检测器，在启用、断开、撤销和新进程重新打开阶段，左侧信号和右侧静音均与参考一致。两份材料分别接受验证，并要求重新授权本地预设。Windows 通过了 18 项侧链测试。

<a id="独立dawで外部プリセットを復旧しサイドチェーンを再読込"></a>
## 在独立 DAW 中恢复外部预设并重新打开侧链

独立 Windows x64 DAW 恢复了非默认预设，并验证了连接、断开、撤销和在新进程中重新打开。各阶段的 2,400 帧 48 kHz 立体声 PCM 与参考一致，WAV 容器哈希不同。ZIP 使用可移植路径。在另一个目录中复验时，无授权会拒绝预设，重新授权后录制结果匹配。

<a id="外部ホストのサイドチェーン受け渡し記録からプリセットを再照合"></a>
## 根据外部宿主的侧链准备回执重新核对预设

外部宿主的准备回执记录了预设和设备标识。复验时需要再次明确授权本地文件。Windows 的 23 项测试通过。根据准备 CLI 计算的参考 PCM 与此前实际 CLAP 宿主测得的四帧一致。缺少授权、ID 不同、字节变化以及回执或保存状态被修改时均被拒绝。尚未在独立 DAW 中进行新的录制。

<a id="外部プリセットを照合して保存済みサイドチェーンを試聴"></a>
## 核对外部预设后试听已保存的侧链

参考宿主先核对 OSTFP 标识，再将指定的本地预设与设备绑定状态比较。Windows 通过七项回归测试。实际 CLAP 宿主在预设缺失时拒绝试听。恢复后，块长为 1 和 3 时，保存状态与四帧立体声 PCM 均与参考一致。过期的归档标识会在读取预设前停止，两个文件的字节均保持原样。采用指南已更新四种语言。

<a id="clap参照ホストでリージョン選択の失敗位置を報告"></a>
## CLAP 参考宿主定位区段选择失败

当区段 ID 与保存的音频区段不匹配时，接收端会指出 Production 成员和请求的 ID。若缺少 Production 文档，则指出 Manifest 的文档列表。接收端会保留已核对的 OSTFP，并在加载设备前停止。在 Windows 上安装 SDK 1.1.19 后通过了三项测试，覆盖区段缺失诊断、外部预设恢复以及实际 CLAP 排序和处理。移动 Production 成员的测试材料验证了路径。采用指南已更新四种语言。此更改与已固定的候选版本分开。

<a id="sdk-1119の公開候補を準備"></a>
## 准备 SDK 1.1.19 候选版

SDK 1.1.19 已正式发布。重新下载的 8 个公开文件与已验证的候选版本一致。 [正式版本](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [分配CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [发布记录](../../../releases/receipts/SDK-1.1.19.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

SDK 1.1.19 候选版汇总了保存状态与保留音频交付、CLAP 保存顺序、外部预设恢复及极小信号压缩优化。发布需确认与 SDK 1.0.0 和正式版 SDK 1.1.18 的兼容性，以及候选提交在三种环境的分发结果。

<a id="サイドチェイン圧縮器の極小信号域の計算を削減"></a>
## 减少极小侧链信号的重复增益计算

对低于现有检测下限的信号复用块内压缩增益，并在曲线事件后重新计算。Windows x64 上运行了 16 项 CTest 及 C ABI 的 Python 和 WAV 检查。44.1 kHz、8,191 帧立体声素材在优化前后的 CLAP、Python、JavaScript 和 C ABI 上生成的 PCM 字节一致。次正规数输入的中位时间在 48 kHz、256 帧时从 13.9 降到 6.2 微秒，在 44.1 kHz、64 帧时从 3.6–3.7 降到 1.6 微秒。两种配置仍有块超过处理周期。本地独立 CLAP 验证器通过 32 项，包括此前出现警告的项目。

<a id="外部プリセットを補って複数デバイスの処理可否を再判定"></a>
## 提供外部预设后重新检查多设备链

使用同一 OSTFP 时，接收端拒绝缺少所需预设、哈希不一致及匹配到其他实例的情况。提供正确文件后，预设与目标设备保存状态一致。Windows x64 的 CLAP 参考宿主按照保存顺序处理后，与此前独立 DAW 采集的 48 kHz 下 30,000 帧立体声 PCM 一致。归档增加了预设声明，沿用原有采集。

<a id="同種のclapを複数並べたときの保存順と状態を照合"></a>
## 核对多个同类 CLAP 效果器的状态与顺序

在 Windows x64 上，两个活动的 CLAP 增益插槽分别恢复不同的保存状态并按顺序处理输入，跳过了旁通插槽。独立 DAW 按相同顺序处理时，在 48 kHz 下 30,000 帧的立体声 PCM 与参考结果一致。反序导出首次在第 12,002 帧的左通道出现差异。验收测试还确认，第二个状态被拒绝时会给出保存的设备和状态位置，并且不会报告完整的 PCM。

<a id="独立dawで保存再オープンしたゲイン処理を照合"></a>
## 在独立 DAW 中验证保存并重新打开后的原生增益

Windows x64 上的独立 DAW 使用同一 OSTFP 的保存状态，并从输入 WAV 的第 11 帧裁切。首次以 48 kHz 导出，随后保存项目并在另一进程中重新打开后再次导出。两次导出在第 12,000 至 41,999 帧的立体声 PCM 均与参考输出一致，42,128 帧内的其余区间均为静音。负例在起点前的右声道插入一个样本，并验证了报告的位置。

<a id="状態復元とネイティブのオフライン信号処理を個別に確認"></a>
## 分别验证原生状态恢复与离线信号处理

重新编译 Windows x64 的 CLAP 参考宿主，从已审查 WAV 的输入帧 11 开始，在 48 kHz 下分别以 127 帧和 256 帧的块处理 30,000 帧。两条输出通道均与保存的增益参考值一致。线性自动化示例恢复了状态，同时报告离线比较超出范围。测试还确认了状态被拒绝后可以交付保留的 WAV，并重新生成了上一次 CI 标记过期的 Python API 参考位置。

<a id="実clapの状態復元結果で代替音声を選択"></a>
## 根据实际 CLAP 恢复结果选择保留音频

在 Windows x64 上编译了 Portable DSP 和 CLAP 参考宿主。增益效果器接受了一种状态并拒绝了另一种状态。只有拒绝才生成新记录，并在保留 OSTFP 的同时核对已审查的 WAV。宿主启动失败时不生成记录，已有记录也得到保留。测试覆盖状态恢复。

<a id="検出はできても復元できないエフェクトの代替音声"></a>
## 已发现的效果器无法恢复时使用保留音频

Windows 上的三项相关测试验证了 Python 可根据宿主记录的状态恢复失败准备替代 WAV，JavaScript 可确认相同的审批摘要和 WAV 字节。过期的失败记录会阻止两条路径。审批后记录发生变化时，JavaScript 也不创建输出。失败记录由测试素材提供，这次测试未加载实际插件。

<a id="必須プリセット復旧後に代替音声とネイティブ状態を個別に判定"></a>
## 恢复必需预设后分别判断保留音频与原生状态交付

接收示例增加了逐路径判断。Windows 的三项测试确认了缺少所需预设时两路均被拒绝、恢复后可交付替代 WAV、清单和映射匹配时可交付原生状态，以及原生自动化映射缺失仅影响该路径。使用替代音频的审批摘要确认交付时，OSTFP 和已有输入保持不变。
