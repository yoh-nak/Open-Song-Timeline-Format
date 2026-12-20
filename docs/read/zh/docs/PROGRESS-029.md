<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-029.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-029.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-029.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-029.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 2801–2900

<a id="aaxを操作対象から外し保存済みデータを保持することを検証"></a>
## 验证保留原生操作范围之外的已保存 AAX 数据

候选 npm 包和 wheel 更新同一包内的 VST3 状态时，均保留了已有 AAX 设备的声明、状态及包内素材。两者都拒绝直接编辑 AAX 状态。 [插件状态 API](../sdk/API_REFERENCE.md#replace-saved-plug-in-state)

<a id="候補npmとwheelで実vst3のproject-syncとundoを確認"></a>
## 使用候选 npm 和 wheel 验证原生 VST3 的 Project Sync 与撤销

使用已安装的候选 SDK 验证了从原生 VST3 提案到编辑、保存、撤销、重做和重新打开的 11 个阶段，以及导出的 7 个 OSTFP。另一个进程重新打开了保存的项目，并确认过期的提案或订阅未产生影响。 [Project Sync 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="別リポジトリのdawで実vst3から編集済みコピーを保存"></a>
## 在其他仓库构建的 DAW 中应用真实 VST3 提案并保存编辑副本

在现有 Windows DAW 构建中测试了音符拆分、音阶提案和指定范围的力度编辑。使用 Core 5.4 与 6.0 的独立歌曲文件和 OSTFP 共验证 16 个案例，重新打开保存的副本，并核对原始文件及未修改的包内文件。

<a id="dawの実行ファイルと操作ログを検証報告に記録"></a>
## 在验证报告中记录 DAW 可执行文件和事务日志

OSTF Tools 启动验证同时保存 DAW 可执行文件及事务日志的 SHA-256，以备后续复核。 [外部 Tool 验证步骤](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="sqlite保存の応答前に終了した場合の復旧を検証"></a>
## 验证 SQLite 写入进程在应答前退出时的恢复

在正式版与候选版 npm 和 wheel 的四种组合中，写入进程均在保存提交后退出。另一个 SDK 重新打开已保存的 OSTFP，并根据保留的标识找到保存回执。 [与正式发布包对照](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="npmとwheelの間でostfpとsqliteの保存記録を引き継ぐ"></a>
## 在 npm 与 wheel 之间交接 OSTFP 和 SQLite 保存回执

使用正式版与候选版组成四种组合，重新读取已编辑的 OSTFP、核对保存回执并恢复原始字节。Python 的每个步骤均在独立进程中执行。 [与正式发布包对照](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版の間でsqliteの保存を引き継ぐ"></a>
## 在正式版与候选版之间交接 SQLite 保存记录

在两个方向重新连接后，均验证了已编辑的 OSTFP 及其回执。针对过期修订的写入被拒绝，原始 OSTFP 可以恢复为新修订。 [与正式发布包对照](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版でostfpの編集と再読込を検証"></a>
## 在正式版与候选版上验证 OSTFP 编辑和重新打开

同一份 TypeScript 代码将 OSTFP 音符的力度从 80 改为 96，并在重新打开时确认修改。两个 SDK 均保留原始归档，并拒绝使用原标识或原力度值再次编辑。 [与正式发布包对照](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版で既存のtypescriptコードを検証"></a>
## 在正式版和候选版上验证现有 TypeScript 代码

使用 npm 公开根入口的同一份代码，在 SDK 0.12.0 和 Windows 候选版上通过类型检查和运行验证。读取 Core 和 OSTFP 均返回音高 69，封装后的歌曲文件也保留了原始字节。 [与正式发布包对照](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="正式版と候補版でpython-apiの引数を照合する"></a>
## 比较正式版与候选版的 Python API 参数

除公开名称外，还核对了位置参数顺序、关键字名称、参数种类和可选性。Windows 候选 wheel 保留了 SDK 0.12.0 的 557 个调用签名。修改关键字名称并添加必填参数的测试副本被拒绝。 [与正式发布包对照](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="windowsの配布検査を通しで実行し成果物を照合"></a>
## 在 Windows 上完成配发检查并复核产物

使用隔离的 npm 和 wheel 安装验证了功能分组 API、CLI、OSTF Tools，以及候选 Core 和 OSTFP 的往返操作。重新生成了 18 个公开模式及随包发布的规范文本，并复核了配发报告、软件包和日志。验证在包含本地修改的工作树上执行。 [分发验证说明](RELEASE_POLICY.ja.md)

<a id="windowsでrustとportable-dspの公開入口を検証"></a>
## 在 Windows 上验证 Rust 和 Portable DSP 的公开入口

验证了 Rust 单元测试、功能分组 API 和候选 OSTFP 读取，共 34 项。构建了启用 C ABI 的 Portable DSP，并使用安装包运行独立的 C++ 和 C 示例。还核对了 64 个 C 导出符号和 35 个能力 ID。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md)

<a id="録音付きスコアの移行をconversion-apiから呼ぶ"></a>
## 通过 Conversion API 迁移含录音的歌曲文件

TypeScript 和 Python 的 Conversion API 可将独立 Core 5.4 文件及其录音迁移至 Core 6.0。它们复用根入口的函数，并保留录音的相对路径和字节内容。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)

<a id="ostf-toolsの起動記録に使用したsdkを残す"></a>
## 在 OSTF Tools 启动记录中注明使用的 SDK

报告记录参考宿主加载 SDK 的方式，以及已安装包的名称、版本和 SHA-256 指纹。已在 Windows 上使用 npm 和 wheel 安装包记录并复核 26 个案例。 [外部 Tool 验证步骤](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="配布sdkでostf-toolsの発見と外部起動を検証する"></a>
## 用已安装的 SDK 验证 OSTF Tools 的发现与外部启动

参考宿主可以使用隔离安装的 npm 和 wheel。安装路径不存在时会启动失败。 [外部 Tool 验证步骤](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="保存の読み直しで改訂番号と照合したバイト列を結び付ける"></a>
## 核对保存结果时保留已验证字节对应的修订号

TypeScript 和 JavaScript 的检查点恢复会保留保存后同一次读取的修订号与字节。即使在核对字节时重用响应对象，也不会把另一个修订号报告为已保存。 [保存结果核对](../sdk/API_REFERENCE.md#sqlite-save-receipts)

<a id="sqliteの保存と保存記録を同時に確定する"></a>
## 同时提交 SQLite 检查点及其保存回执

当保存回执缺失时，两个 SQLite 适配器都会回滚检查点更改。仍可读取先前保存的修订和原始字节。 [SQLite 保存回执](../sdk/API_REFERENCE.md#sqlite-save-receipts)

<a id="project-syncの照合で曖昧な観測値を拒否する"></a>
## 拒绝有歧义的 Project Sync 观测值

保存和重新打开的验证器会拒绝跟踪与报告中的重复 JSON 键、因舍入而改变的数值及布尔类型的音符位置。已重新验证参考宿主保存的 VST3 记录。 [Project Sync 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="windowsでnpmとwheelの配布検査を完了する"></a>
## 完成 Windows 上的 npm 和 wheel 分发验证

两个 SDK 的隔离安装均通过 CLI、OSTF Tools、转换、往返和候选模式检查。重新生成了公开布局中的 18 个模式，并核对了布局的一致性和分发报告。此记录对应本地开发工作区。 [分发验证说明](RELEASE_POLICY.ja.md)

<a id="ノート分割とスケール追加で呼び出し時の変更案を保持する"></a>
## 保留音符拆分和音阶添加调用时的方案

TypeScript 和 JavaScript 调用方在开始保存 Core 或 OSTFP 后可以重用方案缓冲区。音符拆分的选区与新 ID、OSTFP 的 ZIP 限制和 Core 标识核对均使用调用时的值。 [编辑 API](../sdk/API_REFERENCE.md)

<a id="ベロシティの一括編集とcomp出力編集で呼び出し時の入力を保持する"></a>
## 保留力度批量编辑和 Comp 输出编辑的调用输入

Core 和 OSTFP 的批量编辑以及 Comp 输出编辑现在会保留调用时的输入。后续修改选区或方案不会改变已发起的编辑。调用时已经过期的 Core 标识会被拒绝。 [批量编辑和 Comp 输出编辑](../sdk/API_REFERENCE.md)

<a id="ostfpのベロシティ編集は呼び出し時の変更案を保存する"></a>
## OSTFP 力度编辑保存调用时提供的方案

TypeScript 和 JavaScript 的单剪辑编辑会在异步处理开始时保存目标、选区、力度值和 ZIP 限制。调用方可以在处理期间准备下一次编辑，原请求的结果保持一致。 [保存 API](../sdk/API_REFERENCE.md)

<a id="正式公開されたsdkの公開名を照合する"></a>
## 核对已发布 SDK 的公开名称

将正式发布的 SDK 0.12.0 软件包与 Windows 开发构建进行了比较。根入口和 SQLite 入口、311 个 JavaScript 公开名称、467 个 TypeScript 声明以及 568 个 Python 公开名称均得到保留。另行检查了 SQLite 入口的声明。 [核对步骤](../sdk/API_ARCHITECTURE.ja.md#正式配布の公開名を照合する)

<a id="sdkの機能別入口と互換性を照合する"></a>
## 检查 SDK 功能入口及其兼容性

功能 API 设计记录了 Studio 转换、输出和分析的迁移条件，并提出转换结果和长时间任务的契约。npm 和 wheel 的分发检查验证八个分组各自的一个主要公开名称，并核对它与根入口的绑定一致。 [功能 API 架构](../sdk/API_ARCHITECTURE.ja.md)

<a id="portable-dspのwavを宣言どおりの長さで確定する"></a>
## 按声明的长度保存 Portable DSP 的 WAV

Python WAV 写入会按声明的帧数核对实际 PCM 字节数。写入不足或过多会丢弃临时文件，同时保留在此期间创建的目标文件。 [WAV 写出示例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="pythonから読み取り専用のチャンネル別音声を処理する"></a>
## 使用 Python 处理只读音频平面

Portable DSP Python 示例在提供可写输出时接受只读 Float32 输入。适配器在复制只读输入前检查已配置的帧数上限，并直接借用可写缓冲区。 [声道缓冲区](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

<a id="musicxmlの冒頭テンポ取り込みを機能照会に追加する"></a>
## 在能力查询中声明 MusicXML 起始速度导入

JavaScript 与 Python 的 Implementation Profile 声明同一个 offer。应用可查询支持的 MusicXML 和 Core 版本、Core 上限和仅限起始速度的范围。 [起始速度 API](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="typescriptのconversion-apiでmusicxmlの冒頭テンポを取り込む"></a>
## 使用 TypeScript Conversion API 导入 MusicXML 起始速度

预览和候选生成可从根入口及 Conversion 组调用。已安装 npm 包的类型检查可区分拒绝与包含候选的结果。 [起始速度 API](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="typescriptもmusicxmlの冒頭テンポをcore候補に反映する"></a>
## 在 TypeScript 中将 MusicXML 起始速度写入 Core 候选

比较 TypeScript 和 Python 针对同一 XML 和 Core 返回的预览、转换结果与候选字节。保存的 BPM 或速度标记存在精确的小数差异时会报告冲突。 [速度候选验证步骤](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="typescriptがmusicxmlのバイト列から冒頭テンポを読む"></a>
## TypeScript 从 MusicXML 字节读取起始速度

Node.js 直接读取原始 XML，并与 Python 核对速度和省略位置。它拒绝无效 UTF-8、DTD、格式错误的 XML 和超限输入。 [起始速度验证步骤](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="typescriptでmusicxmlの冒頭テンポ情報を抽出する"></a>
## 使用 TypeScript 提取 MusicXML 起始速度

提取器从已解析的 XML 中读取播放速度、印刷速度标记和省略位置。它用整数比计算附点时值和长十进制数，并将结果与 Python 预览核对。 [起始速度验证步骤](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="pythonのconversion-apiでmusicxmlの冒頭テンポを取り込む"></a>
## 使用 Python Conversion API 导入 MusicXML 起始速度

使用预览的两个哈希核对原始 XML 和基础 Core。应用收到候选与省略位置后决定是否保存。 [起始速度 API](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

<a id="musicxmlの冒頭テンポ処理をpython-sdk内で共有する"></a>
## 在 Python SDK 中复用起始速度处理

Python 包包含 MusicXML 解析、导入预览和 Core 候选生成。参考命令调用同一实现，并保留原有的输入、输出和诊断。 [速度候选参考示例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlのテンポ候補を別のsdkで開く"></a>
## 使用另一种 SDK 打开 MusicXML 速度候选

分发检查在 JavaScript 中核对 Python 示例的四个转换结果，并验证候选字节、源文件标识、省略位置和长十进制表示。 [打开速度候选结果](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlのテンポ候補と省略の報告を照合する"></a>
## 将 MusicXML 速度候选结果与省略报告关联

参考结果标识输入 MusicXML、基础 Core 和输出候选。默认在报告省略时拒绝生成候选。明确允许后，返回候选结果与省略位置。 [速度候选参考示例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

<a id="musicxmlの冒頭テンポを取り込むときの診断"></a>
## 导入 MusicXML 起始速度时的诊断

预览报告与起始速度位于同一指示内的文本和力度记号的位置。生成 Core 候选结果前会校验原始 MusicXML 的 SHA-256。 [速度导入参考示例](../examples/sdk/musicxml-playback/README.md#preview-an-import-into-an-existing-score)

<a id="機能別apiの入口を配布物から照合する"></a>
## 验证已安装软件包的功能 API 入口

分发检查在隔离环境中安装 npm 包和 wheel，并确认现有八个分组公开的值和函数与根入口一致。Audio Processing 使用独立的 Portable DSP 分发检查。 [公共 API 功能分组架构](../sdk/API_ARCHITECTURE.ja.md)

<a id="portable-dspの移設先からcとcをビルドする"></a>
## 移动 Portable DSP 后构建 C 和 C++ 应用

CMake 分发检查验证头文件、静态库、DLL 和导入库均从指定安装位置解析。在 Windows 上，将包含空格的自定义安装布局移动后，成功构建了 C 和 C++ 示例。 [构建 Portable DSP](../sdk/portable-dsp/README.md#build-and-run)

<a id="portable-dspのチャンネル別バッファーの重複を検出する"></a>
## 检测 Portable DSP 声道缓冲区重叠

C++ 的 Gain Smoother 和 Delay 会在修改音频、渐变状态或延迟历史之前拒绝重复或重叠的声道缓冲区。针对旧版 C ABI 链接的客户端也能使用新版 DLL 运行。 [声道缓冲区](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

<a id="ostfpの一覧取得と外部素材の照合をメタデータから独立させる"></a>
## 支持含无关元数据的 OSTFP 清单与外部素材检查

在 5.4 系列和 6.0 系列 OSTFP 中，即使清单的无关元数据包含高精度值，宿主仍可列出保存的文档和素材。外部素材检查将调用方提供的字节与声明核对，并保留原始 OSTFP。 [宿主 API](../sdk/API_REFERENCE.md#ostfp-host-inventory)

<a id="オーディオ範囲とvisitのcompを編集してもmanifestの精度を保つ"></a>
## 编辑音频区域与 Visit Comp 时保留清单精度

裁剪或移动 Audio Region，以及设置或清除某个 Visit 的 Comp 时，会更新 Production 的 SHA-256，并保留清单中无关元数据的原始十进制写法。检查会比较 TypeScript 与 Python 生成的候选 OSTFP。 [音频编辑 API](../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop)

<a id="ostfpの曲名と副題を編集してもmanifestの精度を保つ"></a>
## 编辑 OSTFP 曲名或副标题时保留清单精度

TypeScript 和 Python 编辑候选版 OSTFP 的曲名或副标题时，会更新受影响的 SHA-256，并保留清单中其他十进制数值的原始写法。曲名修改以及副标题的添加和移除也会在隔离安装的 SDK 分发包中验证。 [编辑 API](../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

<a id="musicxmlの保存検証でjsonの値と型を照合する"></a>
## 在 MusicXML 播放保存验证中核对 JSON 值与类型

比较保存的 Manifest、Core 和 Production 时，会保留数值精度，并拒绝将布尔值替换为数值。等值的数值写法仍会被接受。 [复核步骤](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="musicxmlの再生報告にdawのビルドと操作ログを記録する"></a>
## 在 MusicXML 播放报告中记录 DAW 构建与事务日志

MusicXML 播放报告可记录 DAW 可执行文件和事务日志的 SHA-256 以及指定的源码提交。复核时先核对采集阶段提供的归属信息，再检查保存的 OSTFP、WAV 和审批记录。 [复核步骤](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="フリーズの受入報告にdawのビルドと操作ログを記録する"></a>
## 在冻结验收报告中记录 DAW 构建与事务日志

采集报告可记录 DAW 可执行文件与事务日志的 SHA-256，以及指定的源码提交。复核时会比对原文件和验证器，并检查采集的 OSTFP 和音频。 [验证 DAW 导出结果](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="cとrustのネイティブ読取記録を再照合する"></a>
## 重新核验 C++ 与 Rust 原生读取记录

将日志和六个可执行文件一同保存，可在其他环境核对测试数量、文件 SHA-256 与所记录的提交。现有 Windows 记录通过复核。修改日志、计数或可执行文件会被拒绝，来自有未提交改动的工作树的报告也无法归属到发布候选。 [分发验证说明](RELEASE_POLICY.ja.md)

<a id="配布候補のcli記録で移行と検証の結果を照合する"></a>
## 核对候选版 CLI 日志中的迁移与验证结果

Windows、macOS 和 Linux 的产物验证器检查 npm 和 wheel 是否记录了迁移结果和验证器诊断。即使重新计算日志哈希，缺少结果的日志也无法通过验证。 [分发验证说明](RELEASE_POLICY.ja.md)

在 Windows 上重新运行完整分发检查，验证了隔离安装、候选架构，以及独立 Score 与 OSTFP 的往返转换。随后重新核对同一分发产物的哈希、软件包元数据和诊断记录。 [运行记录](../../../../STATUS.json)

<a id="配布sdkでlite変換とostfp検証の境界を確かめる"></a>
## 在分发版 SDK 中检查 Lite 转换与 OSTFP 验证的边界

创建仅含乐曲数据的 5.4 OSTFP 和一个 6.0 OSTFP，使用各自的验证器检查并核对原始字节。Lite 转换保留 5.4 示例的音符位置和音高，对于 6.0 输入或无法保持精度的速度值则返回 SDK 错误。这些情况已纳入 npm 和 wheel 分发检查。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md)

<a id="rustプレビューにcoreとvalidationの入口を追加する"></a>
## Rust 预览版新增 Core 与 Validation 入口

现有声明也可从功能模块导入。Windows 外部 crate 构建验证了时间计算、资源检查和错误仍与原有公开类型兼容。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md) · [Rust API 与示例](../sdk/reference/rust/README.md)

<a id="フリーズ解除の保存検証で微小なセンドゲイン変更を検出する"></a>
## 冻结采集验证可检测解冻后发送增益的微小变化

直接比较 Production Session 和清单中的数值，保留精度并接受等值的写法。PCM 比较沿用现有容差。Windows 上通过了 30 项采集检查和 13 项 Project Sync 检查。 [验证 DAW 输出](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="project-syncの保存検証で微小なテンポ変更を検出する"></a>
## 在 Project Sync 保存验证中检测微小速度变化

为检查力度编辑之外的变更，验证器以精确十进制值比较 Score、Production Session 和 Manifest 中的数字。它接受等值表示，并能检测此前被二进制浮点舍入掩盖的速度变化。 [DAW 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="musicxml再生の採取結果を保存済み報告と照合する"></a>
## 将 MusicXML 播放采集与已保存的报告进行核对

可使用已保存的 DAW 验证报告重新检查 OSTFP、WAV、保存记录、MusicXML 和时序审批记录。即使保存状态或音频等效，只要文件字节与采集时不同，JSON 诊断也会指出该文件。 [MusicXML 再验证步骤](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

<a id="トラックフリーズの採取ファイルを保存済み報告と照合する"></a>
## 将轨道冻结采集文件与已保存的报告进行核对

可使用已保存的报告再次验证轨道冻结时采集的 OSTFP 和 WAV 文件。即使音频采样相同，SHA-256 校验也能检测到 WAV 字节变化。 [重新验证 DAW 输出](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

<a id="project-syncの報告にdawの実行ファイルとログを記録する"></a>
## 在 Project Sync 报告中记录 DAW 可执行文件和日志

报告可以记录可执行文件和事务日志的 SHA-256 指纹，并与 DAW 导出文件对应。Windows SDK 参考宿主和实际运行的 VST3 生成了 11 个阶段和 7 个 OSTFP 文件。导入和离线验证均通过。 [DAW 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="公開済みvalidatorの拒否結果を保つ"></a>
## 保留已发布验证器的拒绝结果

如果 OSTFP 6.0 包中的 Reproducibility 资源存在循环依赖或无法解析的依赖，验证器会保留 SDK 0.12.0 的错误代码与退出码，并报告包内文件和引用位置。打开包后才会提供清单。 [诊断例子](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

<a id="公開済みのostfp検査インターフェースを保つ"></a>
## 保留已发布的 OSTFP 检查接口

与 SDK 0.12.0 已发布的 npm 包和 wheel 比较后发现，现有 OSTFP 检查类型和构造函数增加了必填项。TypeScript 通过读取结果提供音频帧和侧链操作，Python 在打开项目时设置这些操作。现有类型和位置参数仍可使用。 [公共 API 架构](../sdk/API_ARCHITECTURE.ja.md)

<a id="60-ostfpのgeneration-contextで拒否の位置を返す"></a>
## 定位 OSTFP 6.0 中的 Generation Context 错误

如果活动 ID、Score 引用或快照资源 ID 导致验证中止，TypeScript 和 Python 的验证器会返回包内文件名和 JSON Pointer。绑定缺失、ZIP 损坏或音乐状态不同时，诊断会指向快照引用。 [诊断例子](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

<a id="60-ostfpの依存関係の診断位置を返す"></a>
## 定位 OSTFP 6.0 的依赖诊断

TypeScript 和 Python 的 Validation API 与 CLI 会报告 Reproducibility 的循环依赖、包内文件名和 JSON Pointer。在 Windows 上，含 33 处循环的输入返回了 32 条诊断和上限提示。严格读取接口拒绝了该输入，CLI 也定位了导致验证中止的字段。 [诊断例子](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

<a id="crustのネイティブ試験結果を個別に記録"></a>
## 单独记录 C++ 和 Rust 原生测试

原生 CI 记录共用案例数、Rust 测试总数和可执行文件及日志的哈希。软件包分发和独立 DAW 验证继续通过各自的证据跟踪。

<a id="cとrustで同じostf入力を検証"></a>
## 使用 C++ 和 Rust 验证同一 OSTF 输入

在 Windows 上构建了 C++ 与 Rust，两种实现分别核验了 54 个资源案例和 74 个音频帧位置案例。Rust CI 现已纳入十项基于样例的测试，涵盖 ZIP32、ZIP64、Manifest 素材绑定及 5.4 Deflate 样例。

<a id="機能別apiの隔離インストールを照合"></a>
## 核验隔离安装后的功能 API 导入

在 Windows 上重新安装 npm 和 wheel 后，八个功能入口均引用与公开根入口相同的对象。生成测试也在 CI 指定的 Node.js 和 Python 版本上通过。

<a id="dawが出力したproject-syncの記録を直接検証"></a>
## 直接核验 DAW 导出的 Project Sync 记录

检查器可在不启动适配器的情况下，核验 DAW 测试保存的跟踪、OSTFP 及 VST3 请求和响应。导入报告记录导出文件的哈希以便复核。 [DAW 复现步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="ostf-toolsのネイティブ提案を保存結果と照合"></a>
## 核对 OSTF Tools 原生提案与保存的编辑

参考宿主保留原始 VST3 描述符、编辑请求和提案，并与已提交的音符编辑核对。Windows 参考测试使用有状态 VST3 验证了保存、重新打开、撤销及拒绝后的保存检查点。 [DAW 复现步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="clapの再生記録と実行バイナリを照合"></a>
## 核对 CLAP 重放记录与原生二进制

CLAP 侧链参考测试保留宿主可执行文件和插件，并按保存与重新打开记录核对文件长度和 SHA-256。报告分别记录二进制核验、重新打开请求和 PCM 差异。

<a id="サイドチェーン計測に実行時のバイナリを保存"></a>
## 保留侧链测量所使用的二进制

侧链证据现在包含测量时使用的共享库和 WAV 检查工具，并核对所记录的长度与 SHA-256。使用独立库重新渲染的结果另行记录。

<a id="portable-dspの旧cクライアントで状態付き処理を検証"></a>
## 使用历史 Portable DSP C 客户端验证有状态处理

重新构建了侧链曲线加入前的 C 客户端，并让同一个可执行文件分别使用原版和当前 DLL 运行。在 Windows 上，延迟、滤波器、侧链和前瞻限幅等客户端断言均通过。 [库替换验证步骤](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="audio-analysisの機能別入口"></a>
## Audio Analysis 功能入口

TypeScript 和 Python 的 Audio Analysis 入口集中提供现有的 WAVE 比较及 PCM 审计 API。两个隔离安装均比较了 PCM16 和 PCM24 的两帧，并得出相同的振幅差，即一个 PCM24 量化步长。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

<a id="generationの機能別入口"></a>
## Generation 功能入口

TypeScript 和 Python 的 Generation 入口集中提供现有的和声、旋律、贝斯、节奏与乐句 API。两个隔离安装均生成了三拍子的乐句，应用后的音符数量一致。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

<a id="renderingの機能別入口"></a>
## Rendering 功能入口

可通过 TypeScript 和 Python 的 Rendering 入口调用现有的串行 DSP 图渲染器。FIR 示例在两个隔离安装中输出了相同的三帧。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

<a id="toolsとpluginの機能別入口"></a>
## Tools 和 Plugin 功能入口

Tools 集中提供操作协商、编辑预览和同步。Plugin 读取宿主提供的参数信息，并按类型、权限和修订号检查提案。参考测试在隔离安装的 npm 和 wheel 上运行。 [入口和可运行示例](../sdk/API_ARCHITECTURE.ja.md#tools-plugin-entry-points)

<a id="windowsのsdk配布とtools参照ホストを再検証"></a>
## 重新验证 Windows SDK 分发与 Tools 参考宿主

本地 npm 和 wheel 通过分发检查及 Core、OSTFP 往返测试。全部 18 个公开布局模式均已编译，并核对了重新生成的目录和分发产物标识。另一次测试通过 Python 和 JavaScript 参考宿主执行了从发现到撤销的 26 个 Tools 案例，并重新核验所保留的证据。

<a id="windowsで旧c-abiの実行ファイルを再検証"></a>
## 在 Windows 上重新验证旧 C ABI 可执行文件

安装 Portable DSP 后运行了独立 C 示例和 25 项 C++ 测试。同一个链接到历史 ABI 1 的可执行文件在加载旧 DLL 与当前 DLL 时输出一致。 [ABI 库替换步骤](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="coreの機能別入口"></a>
## Core 功能入口

Core 导入入口现支持打开独立 Score 和 OSTFP、读取附带文档的原始字节及查询 Score 区间。指南说明 5.4 与 6.0 的支持范围，并演示如何读取 6.0 项目的首个音符。 [Core 支持范围](../sdk/API_ARCHITECTURE.ja.md#core-entry-points)

<a id="60-ostfpの検査をsdkから呼ぶ"></a>
## 从 SDK 调用 6.0 OSTFP 验证

Validation API 现与 CLI 共用 6.0 包检查。选段引用、Generation Context 和 Reproducibility 的检查会提供可确定的包内成员名和 JSON Pointer。 [诊断的例子](../examples/sdk/validator-diagnostics.ja.md)

<a id="windowsでcパッケージ読取を照合"></a>
## 在 Windows 上核对 C++ 包读取器

Windows 候选 CI 已接入共用的 C++ 读取试验。本地 MSVC 构建验证了 Stored 和 Deflate，拒绝了无效引用与摘要，并通过 54 个资源案例和 74 个音频帧位置案例。GitHub Actions 已配置为从源代码构建固定版本的 zlib，尚待执行。 [zlib 1.3.2](https://github.com/madler/zlib/releases/tag/v1.3.2)

<a id="coreとostfpのvalidation入口"></a>
## Core 与 OSTFP 的 Validation 入口

TypeScript 和 Python 现通过 Validation 入口提供八项现有检查。Core 选段检查可用 JSON Pointer 指出 6.0 中失效的引用。OSTFP 分阶段检查适用于 5.4，现有 CLI 可检查 6.0 OSTFP。 [支持版本与检查范围](../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

<a id="lite変換の機能別入口"></a>
## Lite 转换的功能入口

[API 功能架构](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)已加入 Lite 转换的导入方式与结果说明。Windows 隔离安装确认两个入口引用相同函数，并通过 Core 和 OSTFP 到 Lite 的七个案例。下一步核对 Validation 候选操作的检查范围及诊断位置。

<a id="4言語で同じcoreの音声フレーム計算を照合"></a>
## 用四种语言核对同一 Core 输入的音频帧计算

Core 5.4 与 6.0 共通用例已加入 TypeScript、Python、C++ 和 Rust 的测试。测试根据各 API 契约核对跨速度变化的分数、半帧舍入、64 位分子分母上限和安全整数位置上限。

<a id="sdk-10候補の検証範囲を整理"></a>
## 梳理 SDK 1.0 稳定化候选的验证范围

公开 API 架构列出了九个功能组的证据和待验证项。分发作业选用源 tick 到音频帧的试验。Windows 上已安装的 npm 与 wheel 验证了 5.4 非零位置及 6.0 跨速度变化的精确分数与舍入。

<a id="sdk候補の3環境の配布記録を一括で照合"></a>
## 联合核对三个环境的 SDK 候选分发记录

新增汇总作业，对 Ubuntu、macOS 和 Windows 候选分发重新验证，并比较源提交、SDK 与运行时版本、能力声明及公共模式身份。本地使用合成的平台记录确认缺少或不一致的证据会被拒绝。

<a id="lite変換の実行記録を配布成果物に含める"></a>
## 将 Lite 转换结果与分发制品一同保留

分发报告绑定隔离 npm 与 wheel 安装中执行的七个 Lite 转换案例。制品验证器将两种语言的结果与仓库输入核对，并检查候选内容和身份以及拒绝诊断的位置。

<a id="ostfpからliteへの変換を共通の結果で扱う"></a>
## 以共通结果处理 OSTFP 到 Lite 的转换

OSTFP 到 Lite 的转换也使用同一套完整、部分和拒绝结果类型。检查区分报告中的 Manifest 和内部 Score 路径，并确认输入归档身份与成功转换时一致。

<a id="coreからliteへの変換を共通の結果で扱う"></a>
## 以共通结果处理 Core 到 Lite 的转换

TypeScript 和 Python 为独立 Core 到 Lite 的转换返回完整、部分或拒绝结果以及现有报告。调用方显式授权省略的 Song 字段。数字表示可能不同，因此比较数据和诊断，并将摘要与各 SDK 返回的字节核对。下一步评估同一结果契约能否适用于 OSTFP 到 Lite。

<a id="sdk-10に向けた機能別api設計"></a>
## 面向 SDK 1.0 的功能 API 设计

已核对 SDK 公开 API 和 Studio 转换代码，记录功能职责、转换损失报告及保留公开名称的迁移顺序。SDK 图解参考已添加设计入口。下一步用现有 Lite 转换跨语言对照损失报告。变更保留在本地。

<a id="musicxmlの繰り返し候補をostfpに追加"></a>
## 在 OSTFP 中加入 MusicXML 反复候选

已将独立 Core 反复候选扩展到 OSTFP。参考实现更新 Score 和纯路由 Production 的摘要，原样保留绑定 WAV。拒绝其间发生的保存、被篡改的获准成员列表和未声明的成员。Windows 上 102 项 MusicXML 测试通过。变更保留在本地。

<a id="musicxmlの繰り返しを既存coreに追加する候補を作成"></a>
## 生成可加入现有 Core 乐曲的 MusicXML 反复候选

独立 Core 参考工具通过 Notation 小节和 Core 段落 ID 映射 MusicXML 小节，在时间范围一致时提出 Visit 方案。生成候选前验证已接受的预览和三个原始输入，并保留现有乐曲内容。Windows 验证了前奏后追加、现有计划复用、播放顺序和 tick，以及拒绝输入变更和范围不一致。变更保留在本地。

<a id="musicxmlの小節をcore-visitのtick範囲に変換"></a>
## 将 MusicXML 小节转换为 Core Visit 的 tick 范围

MusicXML 参考工具现在可指定 PPQ，从小节起始 tick 和时长生成有序 Core Visit 候选。测试覆盖和弦、装饰音、多声部以及小节间 divisions 变化。各声部长度不一致或小节无法用整数 tick 表示时会返回诊断。现有 SDK 验证了重复小节保留相同的源 tick，同时音符播放位置继续前进。变更保留在本地。

<a id="musicxmlの繰り返しから小節の再生順を取得"></a>
## 从 MusicXML 反复记号读取小节播放顺序

MusicXML 4.0 参考工具新增从一组显式反复以及第一和第二结尾推导有限小节顺序的功能。验证涵盖跨小节结尾、前后小节，以及对声部指令不一致或不支持的跳转的拒绝。已发布的示例保持原样。测试在内存副本中移除了结尾内的反复次数属性，并用推导顺序构建 Core Visit，核对音符播放位置。变更保留在本地。

<a id="jsonパイプの切断後に残った編集要求を止める"></a>
## 在 JSON 管道断开后拦截未处理的编辑

修复了 OSTF Tools JSON 管道在检测到断开后，已缓冲或等待确认的请求仍能更改参数的问题。适配器会在分发请求前及写入前检查连接。断开前已提交的编辑仍然可见，新连接无法使用旧连接的回执或撤销项。Windows 验证覆盖模拟参数和实际的 VST3、CLAP 参考组件。变更保留在本地。

<a id="異常終了したostf-toolの提案を保存前に止める"></a>
## 在保存前拦截异常退出的 OSTF Tool 所提交的提案

在 Windows 上重现了工具返回完整提案后异常退出时，参考宿主先应用再撤销编辑，随后才报告连接失败的问题。JavaScript 和 Python 参考宿主现在会等待工具正常退出，再将提案交给预览。测试验证了回复前、回复途中或完整回复后立即异常退出时，独立乐曲文件、已保存 OSTFP 的修订和撤销历史均保持不变。变更保留在本地。

<a id="project-syncで拒否後の保存改訂を照合"></a>
## 核对 Project Sync 拒绝提案后的保存修订

在 Windows VST3 参考宿主中，首次保存、撤销后保存和重做后保存生成了不同的保存修订。拒绝过期提案、无权限提案及旧会话提案后，保存修订和 OSTFP 均保持不变。实时采集和离线复核覆盖了 11 个阶段和 7 个 OSTFP 导出文件。验证器将存储适配器的修订标识视为字符串，可用于 SQLite 以外的适配器。独立 DAW 验证尚待进行。变更保留在本地。

<a id="project-syncで再読込前の編集接続を拒否"></a>
## Project Sync 在重新打开后拒绝先前的编辑订阅

Windows VST3 参考宿主在独立进程中重新打开项目。已关闭会话中有编辑权限的订阅以新会话的修订号 1 提交提案。宿主未调用编辑处理程序，也没有新增通知、读取或更改已保存的 OSTFP。实时采集和离线复核覆盖了 11 个阶段和 7 个 OSTFP 导出文件。独立 DAW 验证尚待进行。变更保留在本地。

<a id="windowsでrustとcの読取プレビューを検証"></a>
## 在 Windows 上验证 Rust 和 C++ 读取预览版

在 Windows x64 上，22 项 Rust 单元测试和 1 项读取 TypeScript 生成的 OSTFP 的互操作测试均已通过。Rust 和 C++ 均通过了 65 项选区时长用例和 54 项独立乐曲文件的素材引用用例。C++ 还核验了 OSTFP 中的 DSP 素材哈希，并拒绝了过期的 Expression 引用。分发 CI 已加入 Windows 上的 Rust 测试。变更保留在本地。

<a id="配布報告のosとcpuアーキテクチャを照合"></a>
## 核对分发报告中的操作系统及 CPU 架构

分发报告新增 Node.js 和 Python 运行环境记录。采集本地 Windows x64 环境后，使用已保存的分发产物通过了新检查。验证器拒绝了操作系统或架构不一致、32 位 Python 及缺少记录的情况。Linux 和 macOS 使用示例记录进行检查，实际环境下的分发测试仍待完成。变更保留在本地。

<a id="配布アーカイブの名前と版を隔離インストールの記録と照合"></a>
## 将分发包的名称和版本与隔离安装记录比对

在 Windows 上隔离安装了 SDK 0.12.0 的 npm 和 wheel 包，并比对其包名、版本和实现配置声明。仅修改所声明的版本后，即使报告中的哈希也已更新，两个包仍被拒绝。含有多份元数据的 wheel 也被拒绝。变更保留在本地。

Windows 的完整分发测试和独立产物验证均已通过。测试涵盖安装后的命令行工具、OSTF Tools、离线生成、18 个公开候选架构的重新生成，以及 Core 和 OSTFP 的往返转换。该记录来自尚未提交的 SDK 0.12.0 工作树。

<a id="配布ciで候補スキーマの検証記録を必須にする"></a>
## 在分发 CI 中要求候选架构的验证记录

分发产物的独立验证新增选项，要求记录候选架构合规测试、公开架构目录的重新生成和使用公开架构的往返测试。验证器接受了 Windows 上保存的 SDK 0.12.0 报告，并分别拒绝了三种缺少单项证据的报告。GitHub CI 尚未执行这项变更。变更保留在本地。

<a id="旧版cアプリでportable-dspの共有ライブラリを入れ替える"></a>
## 为旧版 C 应用替换 Portable DSP 共享库

在 Windows x64 上验证了用旧版 ABI 1 头文件和库链接的 C 可执行文件。缺少 DLL 时程序无法启动，使用旧版和当前 DLL 时均通过处理检查且输出一致。分发 CI 已加入 Linux 和 macOS 步骤，在可执行文件旁替换共享库。Linux 和 macOS 上的实际运行尚待验证。变更保留在本地。

<a id="project-syncで古い改訂の提案を拒否"></a>
## 在 Project Sync 中拒绝过期提案

Undo 将工程推进到修订号 3 后，获准编辑的连接以新 ID 提交了基于修订号 1 的原提案。Windows VST3 参考宿主在调用编辑处理前拒绝了它，没有新增通知、读取或保存变更。在线运行与离线复验均核对了十个阶段和六个 OSTFP 文件，原版本 2 报告也通过复验。独立 DAW 的行为尚待验证。更改保留在本地。

<a id="project-syncでundoとredoの保存結果を照合"></a>
## 验证 Project Sync 中已保存的 Undo 和 Redo

面向独立 DAW 的验证工具现在可以核对 Undo、拒绝未授权编辑和 Redo 后的 OSTFP 保存点。Windows 原生 VST3 参考宿主验证了九个阶段与五个 OSTFP 文件，并通过离线复验。拒绝前后的包逐字节一致，另一进程打开了 Redo 后的保存结果。独立 DAW 的运行尚待验证。更改保留在本地。

<a id="sdk-10に向けたwindowsの互換性確認"></a>
## 面向 SDK 1.0 的 Windows 兼容性检查

已安装的 0.12.0 SDK 在 Node 22.0.0 和 Python 3.11.9 上均通过 Core 音符读取和原始字节哈希检查。Node 22.13.1 与 Python 3.11.9 的独立进程交换 SQLite 保存回执，并确认重试不会推进修订号。84 项 MusicXML、15 项 Portable DSP 和一项独立 C 应用测试通过。重新生成了公开 API 中的 Python 源码行链接，并核对四种语言版本。更改保留在本地。

Windows 隔离环境中的 npm 与 wheel 分发测试也通过了。测试覆盖已安装的 CLI、离线生成、OSTF Tools、候选模式，以及独立 Core 与 OSTFP 的往返处理。独立验证工具核对了产物哈希和验证报告。这是未提交本地工作树的基线记录。SDK 1.0 候选版的分发验证仍待完成。
