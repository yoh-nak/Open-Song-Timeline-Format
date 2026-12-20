<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-030.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 2901–3000

<a id="wavと処理設定をプレビューと照合して書き出す"></a>
## 导出时核对 WAV 和预览设置

预览提供 WAV 和处理设置的 SHA-256 标识。在 Windows 测试中，可以更改块长，WAV 或设置发生变化时会拒绝导出。处理中更新输入文件也会停止导出，且不会生成目标文件。

[Portable DSP 示例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wavを書き出す前に処理後の最大値を確認"></a>
## 在导出 WAV 前检查输出峰值

只读操作运行含前瞻补偿的处理链，并采用与导出相同的 PCM 舍入和上限报告各声道峰值。在 Windows 上，PCM16 和 PCM24 预览报告与导出一致。MCP 使用三种架式滤波支持不同的库进行了验证。

[Portable DSP 示例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wav処理チェーンで低域と高域を調整"></a>
## 在 WAV 处理链中调节低频和高频

低架和高架滤波位于低通和限幅之间。在 Windows 上，使用不同块长生成的 PCM24 输出与交错处理的参考 WAV 逐字节一致。MCP 根据加载的库显示两个选项、仅低架选项，或不显示架式滤波选项。

[Portable DSP 示例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="sdk-0140を正式公開"></a>
## SDK 0.14.0 正式发布

同一提交通过了 Windows、Ubuntu 和 macOS 的分发检查。发布内容包括 npm 包、Python wheel、源代码 ZIP、验证报告和 SHA-256 清单。重新下载的五个文件与发布前的验证产物逐字节一致。规范版本为 OSTF 6.0.0。

[公开照记录](../../../releases/receipts/SDK-0.14.0.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

<a id="sdk-0140の公開判定"></a>
## SDK 0.14.0 发布评估

SDK 0.14.0 包含低架和高架滤波器以及分发兼容性检查，采用 OSTF 6.0.0。发布前需对候选提交进行 Windows、Ubuntu 和 macOS 分发测试，并核对产物哈希。SDK 1.0 稳定 API 声明和独立 DAW 互操作仍待完成。

<a id="高域シェルフを追加"></a>
## 新增高频搁架滤波器

现有双二阶滤波器现可提升或衰减高频。C++、C ABI 1、Python、WAV 导出和本地 MCP 均可使用。现有串行渲染器可重放 OSTFP 中保存的系数。

<a id="低域シェルフをwavとostfpで利用"></a>
## 在 WAV 和 OSTFP 中使用低频搁架滤波器

Portable DSP 新增了低频搁架 PCM WAV 导出与 MCP 测量。导出时可核对预览使用的源文件与参数。将相同系数保存到 OSTFP 后，使用原生库和两种 SDK 比较了渲染结果。

<a id="低域シェルフの係数設計を追加"></a>
## 新增低频搁架滤波器系数设计

Portable DSP 在 C++、C ABI 1 和 Python 示例中新增现有双二阶滤波器的低频搁架系数设计。分发 CI 在三个平台上记录公开 C 符号和功能 ID，并保留旧客户端的替换测试。

<a id="安定化候補のapiを操作単位で照合"></a>
## 按操作核对稳定性候选 API

兼容性报告逐项记录已发布和候选包的 TypeScript 声明与 Python 调用形式。报告检查根入口和功能入口，并将差异关联到受影响的操作。汇总时与范围表核对，拒绝缺少操作或 API 名称的记录。

<a id="3環境の最低バージョン検証を配布ciへ追加"></a>
## 分发 CI 加入三平台最低版本验证

分发 CI 在 Windows、Ubuntu 和 macOS 上分别用 Node.js 22.0.0 和 Python 3.11.0 运行 npm 包和 wheel。汇总步骤核对九项稳定性候选操作的日志、MusicXML 结果、运行环境和分发包的 SHA-256。

<a id="windowsの最低対応バージョン候補で9項目を照合"></a>
## 在 Windows 建议最低版本上验证九项操作

已发布的 SDK 0.13.2 npm 包和 wheel 与发布记录一致。Windows x64 上的 Node.js 22.0.0 和 Python 3.11.0 通过了九项候选操作。MusicXML 的起始速度与反复段落结果和已发布的 Ubuntu 产物逐字节一致。macOS、Linux 和 1.0 候选版本需要各自的验证。

<a id="typescriptの公開関数が参照する型も照合"></a>
## 兼容性检查追踪 TypeScript 导出声明引用的类型

SDK 0.13.2 的公开 npm 包和 wheel 现为兼容性基准。TypeScript 检查沿参数与返回值的类型引用追踪变化，并指出受影响的公开名称与入口。

<a id="sdk-0132を正式公開"></a>
## SDK 0.13.2 正式发布

同一提交通过 Windows、Ubuntu 和 macOS 的 CI 并加上发布标签。发布内容包括 npm 包、Python wheel、源码 ZIP、验证报告和 SHA-256 清单。重新下载的五个文件与发布前核对的文件大小和 SHA-256 一致。规范继续使用 OSTF 6.0.0。

[公开照记录](../../../releases/receipts/SDK-0.13.2.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

<a id="sdk-0132の公開範囲"></a>
## SDK 0.13.2 发布范围

SDK 0.13.2 是 OSTF 6.0.0 的维护候选版。它加强与 0.13.1 的兼容性检查，并提供对照 OSTF Tools 事务日志、跟踪和已保存 OSTFP 文件的流程。发布前将在 Windows、Ubuntu 和 macOS 验证同一提交生成的分发包。

<a id="実vst3の参照ホストが取引ログを採取"></a>
## 原生 VST3 参考宿主采集事务日志

Windows 参考宿主使用已发布的 SDK 0.13.1 接收原生 VST3 提案并采集事务日志。编辑与保存、重新打开分别在不同进程中执行。重放核对了八个事务事件、十一个 Project Sync 阶段和七个 OSTFP 文件。仅篡改拒绝时存储修订号的日志在导入时被拒绝。

<a id="独立dawのproject-sync取引ログを照合"></a>
## 核对独立 DAW 的 Project Sync 事务

Project Sync 验证器可将宿主事务日志与适配器跟踪和 OSTFP 导出比对。检查八项事件，涵盖保存、撤销、重做、重新打开、拒绝时的修订号、提案结果和保存内容哈希。十五项回归测试通过，包括使用测试日志验证导入、重放及拒绝不匹配数据。独立 DAW 的采集仍待完成。

<a id="公開ソースでportable-dspのwindows-c-abiを照合"></a>
## 用发布源码核对 Windows 上的 Portable DSP C ABI

用 SDK 0.13.1 的已发布源码分别以 MSVC 和 LLVM-MinGW 构建 Windows x64 DLL。为 0.13.0 链接的 C 可执行文件更换两种 DLL 后输出一致，能访问 ABI 1 的 64 个函数和 35 个功能 ID。MSVC 的外部 C、C++ 示例与 Debug 堆探针也通过了验证。

<a id="windowsの下限に近いランタイムで安定化候補を実行"></a>
## 在接近拟定最低版本的 Windows 环境中复测

核对已发布的 SDK 0.13.1 npm 包和 wheel 后，在 Windows 上用 Node.js 22.0.0 和 Python 3.11.9 运行九项稳定性候选操作对应的测试。MusicXML 开头速度与反复段落的结果同发布时 CI 产物逐字节一致。

<a id="sdk-10の安定化候補を操作単位で記録"></a>
## 按操作记录 SDK 1.0 稳定性候选范围

以已发布的 SDK 0.13.1 为基准，记录九项操作的公开名称、输入格式及分发验证出处。隔离安装的 npm 包和 wheel 通过了包含候选公开名称的八个功能入口检查。候选范围包括 Core 和 OSTFP 读取、转换和验证、有限范围的 DSP 和 PCM 处理，以及离线乐句生成。

<a id="typescriptの型差分を公開名と入口で特定"></a>
## 按入口和公开名称定位 TypeScript 声明改动

除比对整个声明文件外，检查还将每个入口的公开名称映射到其直接声明，并记录改动前后的 SHA-256。在测试副本中收窄 generatePhrase 的参数类型后，根入口与 Generation 入口都报告了同一改动。

<a id="pythonの引数省略時の互換性を確認"></a>
## 验证 Python 省略参数的兼容性

分别检查发布 wheel 和候选安装中的模块，确认实时音频 Comp 的默认值与模块内的省略标记为同一对象。复测覆盖 138 个方法签名和 14 个默认值，并拒绝了改成其他对象或 None 的版本。加权选择中，省略参数与显式传入 None 的行为也已在发布 wheel 上验证。

<a id="python公開クラスのメソッド互換性を検証"></a>
## 验证 Python 公开类的方法兼容性

将已发布的 SDK 0.13.1 wheel 与隔离安装的同一版本进行比对，检查根模块和功能入口中的 138 个方法签名。八个可比对的常量默认值一致，另有六个默认值需要人工核查，已列入报告。

<a id="sdk-0131を互換性検証の基準に更新"></a>
## 将 SDK 0.13.1 用作兼容性基准

在隔离目录中用已发布的 npm 包和 wheel 重新验证公开 API，并核对发布记录中的 SHA-256。验证覆盖 30 组导出名称、66 个声明文件、八组 Python 调用签名，以及 SQLite 交接和恢复。汇总工具拒绝了七份缺漏或不一致的测试报告。更新后的托管 CI 尚未运行。

<a id="sdk-0131を正式公開"></a>
## SDK 0.13.1 正式发布

同一提交通过 Windows、Ubuntu 和 macOS 的 CI 并加上发布标签。发布内容包括 npm 包、Python wheel、源码 ZIP、验证报告和 SHA-256 清单。重新下载的五个文件与发布前核对的文件大小和 SHA-256 一致。规范继续使用 OSTF 6.0.0。

[公开照记录](../../../releases/receipts/SDK-0.13.1.json) · [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

<a id="sdk-0131の公開範囲"></a>
## SDK 0.13.1 发布范围

SDK 0.13.1 是加强分发和兼容性验证的维护候选版本，继续使用 OSTF 6.0.0。打标签前必须通过对应提交的 Windows、Ubuntu 和 macOS 分发测试，并核对同一提交的产物。独立 DAW 互操作和 SDK 1.0 稳定 API 范围仍待完成。

<a id="累積変更を分離したソースツリーで検証"></a>
## 在独立源码目录中验证累计改动

将 54 个有本地改动的文件覆盖到解包后的临时源码目录，验证了四种语言的文档。未跟踪的草案保留在原来的位置。636 个页面、89,683 个本地链接、195 张图、公开 API 索引及分发工作流静态检查均通过。

<a id="ostf-tools検証スクリプトの改行を環境間で統一"></a>
## 统一 OSTF Tools 验证脚本的换行符

将 Windows 中的检查器恢复为发布提交所用的 LF，并为两个参考宿主脚本固定 LF。启用 Windows 自动换行转换后提取的三个文件仍与提交逐字节一致。macOS 的 AUv3 和 AUv3/CLAP 混合验证也通过了工作树内检查器的复核。

<a id="公開時のmacos-auv3clap保存記録をwindowsで再照合"></a>
## 在 Windows 上复核已发布的 macOS AUv3 和 CLAP 保存记录

下载了 SDK 0.13.0 发布提交的两份 macOS CI 工件，并与 GitHub 的 SHA-256 核对。使用公开源码 ZIP 中的检查器，验证了 AUv3 双实例和 AUv3 与 CLAP 混合会话各 8 份 OSTFP 导出，以及一份 AUv3 直接保存报告。在 Windows 上离线复核了 macOS 实测的 PCM、Undo 和设备状态保留。

<a id="公開sdkでvst3とclapの混在保存を照合"></a>
## 使用已发布的 SDK 核对 VST3 和 CLAP 混合保存

Windows 参考宿主使用已发布的 SDK 0.13.0 的 npm 包和 wheel，将 VST3 与 CLAP 设备保存在同一个 OSTFP 中。通过 8 个 OSTFP 导出确认，只有被编辑设备的状态发生变化，重启后两路 PCM 均一致，过期编辑被拒绝，Undo 正常工作。导出文件及两种插件的标识均经过离线复核。

<a id="nodejs-22131とpython-3119で実vst3の同期を照合"></a>
## 在 Node.js 22.13.1 和 Python 3.11.9 上验证原生 VST3 同步

Windows 参考宿主在 Node.js 22.13.1 和 Python 3.11.9 上使用已发布的 SDK 0.13.0，通过了基于 SQLite 的 Project Sync 共 11 个阶段。7 个 OSTFP 文件、3 个 VST3 消息文件和同步跟踪均与 Node.js 24.19.0 和 Python 3.12.14 的记录逐字节一致。

<a id="更新したproject-sync検査を実vst3で再実行"></a>
## 使用原生 VST3 重新验证更新后的 Project Sync 检查器

在隔离安装的已发布 SDK 0.13.0 中，Windows 参考宿主使用同一个原生 VST3 测试插件重跑了 Project Sync 的 11 个阶段。保存、重新打开、Undo、Redo 和拒绝情况下导出的 7 个 OSTFP 文件，以及 VST3 描述符、请求和提案，均与上次逐字节一致。更新后的检查器也通过了离线复核。

<a id="project-syncの実ホスト検査で取引ログの更新を確認"></a>
## 在 Project Sync 实时验证中检查事务日志是否更新

为实时 Project Sync 提供 DAW 可执行文件和事务日志时，验证器拒绝空日志或运行前后未变化的日志。导入和离线验证会核对保留的非空日志及其标识。Windows 上的 14 项模拟回归测试均通过，独立 DAW 实测仍待完成。

<a id="検証済み配布物で草案候補スキーマの工程を実行"></a>
## 在已验证的软件包上执行草案和候选模式检查

根据 Windows 分发报告核对 npm 和 wheel 的哈希，并在同一安装中运行额外的草案和候选模式检查。公开布局的 18 个模式均编译通过，重新生成的目录与前一次 Windows 检查结果一致。独立 Core 和 OSTFP 均通过标题与副标题编辑、重新打开及拒绝范围外改动的检查。

<a id="windowsの配布検査を再実行しレポートを照合"></a>
## 完成 Windows 分发复测并核对报告

使用与 CI 相同的 600 秒子进程上限，完成 npm 和 wheel 构建及分发检查，包括此前超时的 CLI 阶段。核对了报告、归档、功能声明、许可证和 MusicXML、Lite、SQLite 的测试记录。此次未启用额外的草案与候选模式检查，工作树也有未提交的修改，因此该报告仅作为本地验证记录。

<a id="python-wheelの生成時刻をソースコミットに揃える"></a>
## Python wheel 构建使用源码提交时间

在 Windows 上重新构建的 wheel 中，82 个文件的内容全部一致，差异仅在 ZIP 时间戳。使用源码提交时间进行的两次构建逐字节一致，分发 CI 现已采用这一设置。

<a id="conversion-apiの配布検査をsdk対応表と連動"></a>
## 将已安装的 Conversion API 与 SDK 支持范围核对

检查会从 SDK 支持范围读取 Core 和 OSTFP 转 Lite 的报告 API 名称，并核对两种语言的功能入口。MusicXML 起始速度的功能 ID 也来自同一支持范围，用于核对已安装 SDK 的功能声明。已发布的 0.13.0 中，七个 Lite 转换用例的结果、候选和诊断在两种语言中均符合约定。

<a id="展開したソースzipから資料と曲サンプルを検証"></a>
## 从解包的源码 ZIP 验证文档和乐曲示例

从解包的源码 ZIP 恢复 5.4 参考资料，并核对四种语言的 636 个页面及 89,615 个本地链接。固定的 13 个 5.4 乐曲示例以及成对的 6.0 Core 和 OSTFP 文件均通过验证。验证器现在将自动生成的索引链接与所有文件核对，并拒绝缺失链接和错误目标。

<a id="規格とsdkのソースzipを全ファイル照合"></a>
## 核对规范与 SDK 源码 ZIP 中的全部文件

分发 CI 现在会核对源码 ZIP 的 SHA-256 和接收记录、全部成员的校验和、规范与 SDK 版本，以及源码提交。在 Windows 上，从 develop 的同一提交生成的两个 ZIP 逐字节一致，每个 ZIP 的 2,913 个文件均通过核对。测试 ZIP 中缺少校验和、成员内容被修改、版本或提交不一致的情况均被拒绝。

<a id="配布互換性とc-abiの比較基準を統一"></a>
## 统一软件包与 C ABI 的发布基准

npm 和 wheel 兼容性检查、Portable DSP C ABI 复测和分发结果汇总均使用同一份 SDK 0.13.0 发布记录。标签与记录对应同一提交。比较 Git 与公开 ZIP 中 Portable DSP 的 179 个文件后，95 个逐字节一致，84 个仅换行符不同。工作流静态检查通过。

<a id="portable-dspのabi再試験結果をci成果物に追加"></a>
## 将 Portable DSP ABI 复测结果保留为 CI 工件

使用 SDK 0.13.0 的 C 可执行文件进行共享库替换测试时，将可执行文件及新旧库的 SHA-256 和实测输出保存为 JSON。Linux、Windows 和 macOS 作业均可保留报告。Windows 使用字节完全相同的 DLL 成功保存了报告，工作流静态检查也已通过。更新后的 GitHub Actions 作业尚未运行。

<a id="portable-dspのdebugrelease導入を検証"></a>
## 验证 Portable DSP 的 Debug 和 Release 安装

从已发布的 SDK 0.13.0 源码 ZIP 中提取 Portable DSP，并在 Windows 上使用 MSVC 构建。安装文件的哈希确认，使用同一前缀时，两种 CMake 配置均指向最后安装的库。使用独立前缀后，每种配置的 23 项 C++ 示例测试和 1 项 C ABI 示例测试均通过。已更新四种语言的安装说明。

<a id="npm配布物のtypescript型宣言66件を照合"></a>
## 对照 npm 包中的 66 个 TypeScript 声明文件

统一换行符后，已发布 SDK 0.13.0 与 Windows 本地包中的 66 个声明文件全部一致。在将乐句生成参数从数值改为字符串的测试副本中，公开名称和现有使用示例检查均通过，兼容性报告记录了修改的文件。

<a id="配布ciの集約で互換性試験の結果を確認"></a>
## 在汇总分发 CI 时检查兼容性测试结果

分发 CI 读取兼容性报告时，会检查公开 API 的保留情况、TypeScript 使用示例的结果，以及 SQLite 的双向交接与中断恢复。即使候选提交和包的哈希一致，也会拒绝缺少必要测试结果的报告。

<a id="jsonの全項目図を4言語で再生成して照合"></a>
## 重新生成并核对四种语言的 JSON 参数图

根据现行 6.0、固定的 5.4 参考和草案重新生成参数图。统一换行符后，584 个文件全部与仓库中的版本一致，其中每种语言有 70 张图。索引列出了 19 个系列和 7 个已登记的入口。 [JSON 参数图](../../../images/schema-diagrams/ja/README.md)

<a id="公開版とローカル配布物でフレーズ生成を照合"></a>
## 对照已发布包和本地包的乐句生成结果

使用已发布的 SDK 0.13.0 和在 Windows 上构建的本地包，JavaScript 和 Python 将离线生成的候选乐句写入 4/4 和 3/4 拍的 OSTFP 项目并重新打开。同一拍号的四份输出逐字节一致。验证涵盖主旋律、贝斯和鼓的音符数量、原有路由和素材的保留，以及 Manifest 和 Production Session 的哈希更新。

<a id="ローカルの配布検査を一通り実行"></a>
## 执行完整的本地分发检查

在 Windows 上从当前工作树重新构建 npm 包和 wheel，并在隔离安装后核对 CLI、分组 API、模式符合性以及 Core 和 OSTFP 往返。包含声明文件的产物复核和与 SDK 0.13.0 正式版的兼容性检查也已通过。由于工作树有未提交更改，要求候选版提交必须干净的检查拒绝了该报告。 [分发验证说明](RELEASE_POLICY.ja.md)

在 Node.js 22.0.0 和 Python 3.11.9 上验证了同一批发布包。分组 API 可以加载，MusicXML 开头速度和反复导入结果与分发记录逐字节一致。

<a id="配布物のライセンスと第三者通知を照合"></a>
## 核对分发包中的许可证与第三方声明

将 SDK 0.13.0 发布 npm 包和 wheel 中的五份许可证与声明与源码核对，并核对发布源码 ZIP 与本地安装中的 Portable DSP 许可证。检查拒绝缺少第三方声明的 npm 包、修改 Unicode 声明的 wheel，以及更改声明散列的验证记录。 [许可证适用范围](../LICENSE-POLICY.md)

<a id="変換apiの初回収録版と機能宣言を照合"></a>
## 核对转换 API 的首次发布版本及能力声明

从发布包确认，MusicXML 导入 API 与 Lite 转换报告首次随 SDK 0.13.0 发布。两个 SDK 的能力声明都包括开头速度导入。反复导入通过 Python 公开 API 提供，并有执行记录。范围表已记录这些区别，分组入口的分发检查通过。 [SDK 接收范围](../../../../sdk/SCOPE.json)

<a id="公開sdkとの互換性比較を配布ciに追加"></a>
## 在分发 CI 中比较候选 SDK 与已发布 SDK

Ubuntu 分发作业增加了核对 SDK 0.13.0 发布包并与候选版安装对比的步骤。在 Windows 上使用 CI 固定的 Node.js 和 Python 核对了按语言和入口划分的 30 项公开范围及分组 TypeScript 使用示例。更新后的 Ubuntu 作业仍待运行。 [公开 API 兼容性检查](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

兼容性报告记录候选提交以及 npm 和 wheel 的 SHA-256，分发汇总时会再次核对。修改一个已安装的 Python 文件后，检查在比较公开 API 前拒绝了测试副本。

使用 SDK 0.13.0 发布时的三个环境记录，在本地重放了更新后的汇总检查。原命令逐字节复现了已发布报告。新版检查纳入兼容性报告，并拒绝了修改 wheel SHA-256 的测试副本。

<a id="portable-dspの配布ciにsdk-0130のc-abi比較を追加"></a>
## 在分发 CI 中加入 SDK 0.13.0 的 C ABI 对比

在 Windows x64 上，与发布版 SDK 0.13.0 链接的 C 可执行文件改用本地重新构建的 DLL 后，输出保持一致。两个库的字节完全相同时，检查仍记录运行结果和字节一致性。更新后的 GitHub Actions 作业仍待运行。 [Portable DSP 验证步骤](../sdk/portable-dsp/README.md)

<a id="python公開apiの既定値を照合"></a>
## 核对 Python 公开 API 的默认值

对比 SDK 0.12.0 发布 wheel 与 0.13.0 安装，确认根入口的 240 个默认值保持一致。0.13.0 自校验核对了 261 项，并记录了函数等 9 项无法自动比较的默认值。测试副本保留参数名称和可选性但修改数值默认值，检查器将其拒绝。 [公开 API 兼容性检查](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="typescriptの機能別入口を使う利用側コードを検証"></a>
## 验证通过分组入口调用 SDK 的 TypeScript 代码

使用已发布的 SDK 0.13.0 对 TypeScript 示例进行类型检查和运行。示例将 MusicXML 的开头速度 108.125 应用到 Core，通过 Project Sync 接收更新，并验证 OSTFP。测试副本保留转换函数的公开名称但新增一个必填参数，类型检查拒绝了该副本。 [公开 API 兼容性检查](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="portable-dspの公開版どうしでc-abiを照合"></a>
## 对比 Portable DSP 发布版的 C ABI

从 SDK 0.12.0 和 0.13.0 的发布标签构建了 Windows x64 DLL。旧版的 48 个导出 C 函数和 5 个公开结构声明均得到保留。使用 0.12.0 链接的 C 可执行文件换用 0.13.0 DLL 后输出一致。两个版本均报告 ABI 1，0.13.0 提供枚举能力 ID 的函数。 [C ABI 动态库替换验证](../sdk/portable-dsp/README.md)

<a id="sdk-0130の公開配布物でproject-syncを検証"></a>
## 使用 SDK 0.13.0 发布包验证 Project Sync

在 Windows 上隔离安装了已发布的 npm 包和 wheel。参考宿主与原生 VST3 测试模块验证了 11 个阶段和 7 个 OSTFP 文件，包括保存、重新打开、撤销、重做，以及拒绝来自重新打开前连接的请求。独立 DAW 的验证需要能记录该 DAW 实际编辑和保存操作的适配器。 [Project Sync 验证步骤](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="sdk-0130の機能別apiを互換性検証に追加"></a>
## 将 SDK 0.13.0 的分组 API 纳入兼容性验证

核对了已发布 npm 包的 10 个入口和已发布 wheel 的 8 个分组模块。测试副本若从 Core 分组删除了根入口仍保留的公开名称，或修改了已安装的发布版 npm 包，都会被拒绝。与 0.12.0 的原有对比也已通过。 [公开 API 兼容性检查](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="sdk-0130の正式公開"></a>
## 正式发布 SDK 0.13.0

在 Windows、Ubuntu 和 macOS 上构建并隔离安装了 npm 包与 wheel。重新下载了全部五个发布文件，并核对文件大小和 SHA-256。规范版本仍为 OSTF 6.0.0。 [公开结果](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

<a id="sdk-0130の正式公開に向けた候補を整理"></a>
## 整理 SDK 0.13.0 的正式发布范围

SDK 0.13.0 以已发布的 OSTF 6.0 为基础，涵盖功能分组 API、限定范围的 MusicXML 转换、Project Sync 和 Portable DSP。确认兼容性和同一提交的发行包后公开。 [SDK 0.13.0 发布说明](releases/SDK-0.13.0.md)

<a id="musicxmlの下限試験を配布アーカイブと照合"></a>
## 将 MusicXML 最低运行版本测试与发行归档核对

运行 MusicXML 测试前，核对已安装 SDK 文件与原始 npm 包和 wheel 的内容。即使替换的文件不影响转换结果，检查也会拒绝。 [SDK 发行验证步骤](RELEASE_POLICY.ja.md)

<a id="不正な通知を拒否してproject-syncの更新を続ける"></a>
## 拒绝格式错误的通知并继续更新 Project Sync

读取尚未完成时，两种 SDK 都会为格式错误的通知返回相同诊断。待处理的读取保留订阅 ID 和修订号，仍可通过有效响应刷新视图。 [Project Sync 可运行示例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="不正な読み取り範囲をostf-toolsの共通診断で拒否"></a>
## 用一致的 OSTF Tools 诊断拒绝无效读取范围

如果订阅的读取范围收到对象或数组，Python 和 JavaScript 现在返回相同的诊断。测试使用原有订阅和编辑权限添加音阶，再通过撤销恢复原始内容。 [Project Sync 可运行示例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="ostf-toolsの初期接続を記録して再検証"></a>
## 记录并回放 OSTF Tools 初始化

独立 Core 和 OSTFP 的编辑测试会保留宿主提交的能力，以及工具返回的身份、操作和设置架构。回放验证记录摘要和交互内容。 [DAW 互操作验证步骤](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="javascriptの機能別apiを実行時に照合"></a>
## 在运行时核对 JavaScript API 分组

检查从应用使用的同一入口加载已安装的 npm 包，确认源码声明的运行时 API 齐全。8 个分组共 66 项匹配。保留类型声明但删除 Core 运行时导出的副本被拒绝。 [已安装 API 分组检查](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="pythonの機能別apiをソースとwheelで照合"></a>
## 核对源码和 wheel 中的 Python API 分组

检查 wheel 中 Python API 分组的所有公开名称是否与源码一致。正常 wheel 的 8 个分组共 138 项全部匹配。从 Core 公开名称列表中移除 `package_score` 的副本被拒绝。 [已安装 API 分组检查](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

TypeScript 也增加了同样的比对。正常 npm 包的 130 项声明全部匹配，删除了 Rendering 仅类型导出的副本被拒绝。

<a id="機能別apiの型宣言を配布検査で照合"></a>
## 在安装包中核对各 API 分组的类型声明

检查已安装 npm 包的功能入口是否与包根入口共用声明，包括仅类型导出。正常包的 8 组共 130 项声明通过比对，替换了 Rendering 类型定义的副本被拒绝。 [已安装 API 分组检查](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="portable-dspのc-abiで先読みより短い入力を検証"></a>
## 通过 Portable DSP 的 C ABI 验证短于前瞻长度的输入

当前瞻为 3 帧、输入为 1 帧时，从处理和排空的连续输出中去掉开头的 3 帧，即可得到 1 帧限幅后的输出。验证使用已安装的 Windows 库，并在平面和交错缓冲区之间切换。 [C ABI 限幅器](../sdk/portable-dsp/README.md)

<a id="reproducibilityの依存先idの診断を統一"></a>
## 统一 Reproducibility 依赖 ID 的诊断

对于固定的 OSTFP 5.4，若字符串依赖 ID 重复，资源检查会指出数组位置。对于非字符串值，它会指出各元素的位置。JavaScript 与 Python 现在返回一致的诊断。 [验证器约定](../sdk/API_REFERENCE.md)

<a id="60-ostfpのスコア検証にメンバーパスを追加"></a>
## 在 OSTFP 6.0 乐曲文件验证中添加成员路径

当 OSTFP 6.0 内的乐曲文件存在声部引用缺失等问题时，验证会同时返回 JSON Pointer 和 Manifest 指定的实际成员路径。 [验证器约定](../sdk/API_REFERENCE.md)

<a id="musicxmlの反復記号と括弧の省略を報告"></a>
## 报告 MusicXML 反复记号与反复房省略的细节

无法保留反复记号的装饰或第一、第二反复房的显示文字时，诊断会指出原来的声部、小节及小节线位置。独立 Core 和 OSTFP 均须明确允许省略后，才返回带有播放顺序的部分转换结果。 [反复导入示例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="musicxmlのテンポ記号で省略される書式を報告"></a>
## 报告 MusicXML 速度标记中省略的格式

导入起始速度时，如果无法保留速度标记的括号、字体等格式，诊断会指出标记的位置。默认不返回候选结果。明确允许省略后，会返回包含速度数值和基本标记的部分转换结果。 [MusicXML 导入示例](../examples/sdk/musicxml-playback/README.md)

<a id="sqliteの確定直後にプロセスが終了した場合を検証"></a>
## 验证进程在 SQLite 提交后立即退出时的恢复

使用已安装的 npm 包和 wheel 验证了写入进程在 SQLite 中提交事件并在响应前退出时，另一种语言的 SDK 仍可重新读取检查点。重发同一事件后，修订号和已保存的字节保持不变。 [分发审计步骤](RELEASE_POLICY.ja.md)

<a id="crustプレビューの試験記録を3環境で照合"></a>
## 在三个平台比对 C++ 和 Rust 预览版的测试记录

原生读取器的汇总流程会核对 Linux、macOS 和 Windows 产物中的采集系统、提交、日志与二进制文件的 SHA-256，以及测试用例数。 [原生读取器验证步骤](RELEASE_POLICY.ja.md#native-reader-matrix)

<a id="windowsのmusicxml下限試験を配布報告と照合"></a>
## 将 Windows 的 MusicXML 最低运行时测试与分发报告核对

分发 CI 汇总会核对 Windows 最低运行时测试记录的 Node.js 和 Python 版本、两种 MusicXML 结果以及原始分发报告的 SHA-256。 [分发审计步骤](RELEASE_POLICY.ja.md)

<a id="配布用cとrustで単体スコアの読み取りを検証"></a>
## 使用 C++ 和 Rust 分发包验证独立乐曲文件的读取

在 Windows 上，从独立于 SDK 的 C++ 和 Rust 使用方项目验证了独立乐曲文件中的分数采样帧位置和录音素材的 SHA-256。C++ 使用已安装的 CMake 软件包，Rust 使用新构建的 crate。分发工作流已加入相同的检查。 [C++ 使用步骤](../sdk/cpp/README.md#use-the-installed-c-reader) · [Rust 使用步骤](../sdk/rust/README.md)

<a id="sdkの対応下限でmusicxmlとsqliteを検証"></a>
## 在最低运行时版本下验证 MusicXML 和 SQLite

使用 Node.js 22.0.0 和 Python 3.11.9 运行已安装的 SDK，得到与分发测试一致的 MusicXML 结果。相同比较已加入 Windows 流程。SQLite 的保存冲突和重新打开已在 Node.js 22.13.1 上验证。 [分发包验证步骤](../sdk/README.md#隔離した配布物の検証)

<a id="musicxmlの公開範囲と配布apiを照合"></a>
## 核对 MusicXML 的公开范围和分发版 API

按操作和语言记录 MusicXML 导入的支持范围。确认分发版 Conversion 组提供所需函数，并重新核对与已发布 SDK 0.12.0 软件包的兼容性。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md)

<a id="保存したclapサイドチェーンを配布sdkで再現"></a>
## 使用分发版 SDK 重现已保存的 CLAP 侧链设置

Windows 上的 MSVC 和 LLVM-MinGW 构建能够重新打开对方保存的侧链曲线。LLVM-MinGW 构建还验证了在 Linux 和 macOS 上保存的示例。探针确认恢复原生状态后才会开始渲染，状态损坏时会中止渲染。 [保存和重新打开的步骤](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

<a id="インストール済みportable-dspでclapを検証"></a>
## 使用已安装的 Portable DSP 验证 CLAP

使用 Windows 上的 LLVM-MinGW 将 CLAP 模块链接到已安装的 Portable DSP 软件包。参考宿主和独立验证器在 PATH 仅包含 Windows 系统目录的情况下运行。CLAP 音源和 C ABI 的立体声输出在 PCM16 和 PCM24 下均一致。 [CLAP 构建说明](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="windowsの異なるコンパイラ間でportable-dspのc-abiを照合"></a>
## 在 Windows 的不同编译器之间验证 Portable DSP C ABI

一个现有的 MSVC 链接的 C 应用和一个 LLVM-MinGW 链接的 C 应用，在换用另一编译器生成的 DLL 后输出保持一致。验证只在临时测试目录使用原导入名称，并记录两个文件名。 [C ABI 验证步骤](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="vst3とclapの状態を配布sdkで照合"></a>
## 使用分发版 SDK 核对 VST3 和 CLAP 的状态

使用分发版 wheel 依次编辑 VST3 和 CLAP 的增益，并核对保存、重启和撤销后的 PCM。分发版 npm 也打开了八份 OSTFP，确认另一插件保持原状态，且撤销能够恢复之前的状态。 [检查点验证步骤](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

<a id="配布sdkでvst3の保存と再読込を検証"></a>
## 使用分发版 SDK 验证 VST3 保存与重新打开

VST3 保存和重新打开的对比测试在主进程以及写入和重新打开的子进程中使用同一套已安装的 SDK。参考宿主采集了 11 个 Project Sync 阶段和 7 份 OSTFP 导出文件，并完成离线核验。 [VST3 验证步骤](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="sdk配布報告でmusicxmlの反復試験を確認"></a>
## 在 SDK 分发报告中核对 MusicXML 反复测试

当前分发报告必须提供 MusicXML 起始速度和反复导入的测试记录。常规验证仍可依据当时记录的证据核对历史报告。

<a id="ostfpの反復取り込みをpython-conversion-apiで公開"></a>
## 通过 Python Conversion API 提供 OSTFP 反复导入

可在核对小节映射和受影响成员之后生成 OSTFP 保存候选文件。若含有录音，还可核对每次 Visit 引用的源 WAVE 范围。 [OSTFP 反复导入 API](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

<a id="ostfpの反復取り込みをpython-sdkの内部に移設"></a>
## 将 OSTFP 反复导入移入 Python SDK

Python 软件包已包含归档验证、录音范围检查和反复候选文件生成。反复和速度导入参考命令共用这些处理。

<a id="ostfpの反復候補を承認済みの入力から作る"></a>
## 使用已确认的输入生成 OSTFP 反复候选文件

OSTFP 参考实现会在打开归档之前拒绝预览后发生更改的归档，并对无法用 JSON 表示的值返回诊断信息。重新应用已有方案时，返回原始归档的字节。

<a id="musicxmlの反復をpythonのconversion-apiから取り込む"></a>
## 通过 Python Conversion API 导入 MusicXML 反复

wheel 已包含根据明确的小节映射将 MusicXML 反复导入现有独立 Core 所需的预览和候选生成功能。保留现有 API 和参考命令，外部应用可以直接调用新的 Python 入口。 [反复导入 API](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

<a id="musicxmlの反復を録音付きostfpでプレビュー"></a>
## 在带录音的 OSTFP 中预览 MusicXML 反复

包含 PCM WAVE 录音的项目可预览每次 Visit 引用的源帧及是否到达素材范围的末尾。生成候选结果时要求确认相同的预览，并保留 WAV 字节。 [导入包含录音的反复](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの反復候補をnpmとwheelで照合"></a>
## 用 npm 和 wheel 核验 MusicXML 反复候选结果

npm SDK 打开使用 Python wheel 生成的 Core 和 OSTFP 候选结果，核对八次 Visit 的音符顺序和 WAV 的保留情况。预览后小节映射若发生改变，独立 Core 和 OSTFP 返回相同的诊断。 [导入 MusicXML 反复记号](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの冒頭テンポと同じ位置にある強弱ペダルの省略を報告"></a>
## 报告 MusicXML 初始速度处省略的力度及踏板指示

初始速度所在的 sound 元素中的播放力度和踏板指示会记录为省略。严格转换不生成候选结果。允许省略时，返回速度候选结果以及原始位置。 [MusicXML 转换步骤](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="rustのcargoアーカイブを外部アプリから利用"></a>
## 从外部应用使用 Rust Cargo 归档

API 分组测试现在随 crate 提供一份小型乐曲，可直接从本地 Cargo 归档执行。发行验证也会通过独立 Cargo 项目读取曲名和轨道名称。 [从其他应用使用 Rust SDK](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

<a id="インストールしたc-sdkを外部プロジェクトから利用"></a>
## 在外部项目中使用已安装的 C++ SDK

在 Windows 上，独立 CMake 项目从新位置使用 C++ SDK，读取了未压缩及 Deflate 压缩的 OSTFP。仅使用 ZIP 检查的配置也通过了测试。发行验证保留外部示例的执行日志与可执行文件。 [C++ SDK 安装步骤](../sdk/cpp/README.md#use-the-installed-c-reader)

<a id="ostf-toolsの起動編集記録を配布検証の集約ジョブで照合"></a>
## 发行汇总任务核验 OSTF Tools 启动与编辑记录

三个运行器的记录现在包含采集时的操作系统。汇总任务会再次核验关闭确认、保存、撤销和冲突后的重启。 [分发验证说明](RELEASE_POLICY.ja.md)

<a id="外部ホスト検証にostf-toolsの終了応答を追加"></a>
## 外部宿主验证新增 OSTF Tools 关闭确认

针对独立 Core 和 OSTFP，检查正常确认后的编辑及撤销，并核验 ID 不匹配或拒绝时原状态是否保留。保存工具收到的请求与准备的响应后，无需启动宿主即可再次核验。 [启动和编辑验证步骤](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="ostf-toolsの接続終了を2つの参考ホストで確認"></a>
## 在两个参考宿主中验证 OSTF Tools 关闭流程

工具声明支持关闭确认时，JavaScript 和 Python 参考宿主在预览或应用提案前会检查确认响应和正常退出。Windows 上的 14 项测试全部通过，包括旧版工具通过 EOF 退出。确认不匹配、被拒绝或超时均未改变乐曲、SQLite 检查点或撤销状态。独立 DAW 和其他操作系统尚待验证。 [参考宿主的行为](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="portable-dspのrelease-dllでブロック処理時間を測定"></a>
## 使用 Portable DSP Release DLL 测量音频块处理时间

独立的 Windows C 程序依次调用 FIR、自动化侧链压缩和前瞻限幅。在 48 kHz、每块 256 帧的三次测量中，每次测量 20,000 个块，中位数为 43.5 至 44.9 µs，p99 为 138.0 至 148.2 µs。超过 5.333 ms 音频块周期的次数分别为 1、0、0。 [C ABI 堆调用测量步骤](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのdllをまたぐメモリー確保を検証"></a>
## 验证跨 Portable DSP DLL 的堆调用

使用 Windows Debug 构建，通过 C API 测量了延迟、增益渐变、FIR、侧链压缩、前瞻限幅处理和尾部排空。探针在延迟准备和销毁时观测到 CRT 分配和释放，而在预备后的处理过程中两者均为零。 [C ABI 堆调用测量步骤](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのcハンドルを並行処理で検証"></a>
## 验证 Portable DSP 的独立 C 句柄并行处理

通过 Windows 上安装的 C ABI，三个线程各自处理不同的延迟长度。在交错和分平面缓冲区之间切换时，各句柄始终保持自己的历史数据。两个此前链接到 ABI 1 的 C 程序使用替换后的 DLL 时输出完全一致。 [使用 Portable DSP](../sdk/portable-dsp/README.md)

<a id="musicxml変換結果を配布監査に保存"></a>
## 在分发审计中保留 MusicXML 转换结果

分发验证记录现已保留起始速度转换结果，便于在 Windows、Ubuntu 和 macOS 三个环境中核对结果。使用三个模拟环境时，验证器检测到了结果缺失和被修改的情况。 [分发验证步骤](RELEASE_POLICY.ja.md)

<a id="冒頭テンポ変更後の録音クリップの出力を検証"></a>
## 验证改变起始速度后的录音播放

从 SDK 参考宿主保存的五个 OSTFP 检查点中各提取了两个 WAV。另一款 DAW 的离线片段引擎以 48 kHz 分别渲染了这十条音轨，并与原始采样比较。切换到 100 BPM 后，录音起点从第 24,000 帧移至第 28,800 帧，加录起点从第 36,000 帧移至第 43,200 帧。源采样偏移和尾部静音也一致。 [录音播放验证步骤](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="保存済みの再生テンポを使うmusicxml取り込みを検証"></a>
## 验证使用已保存播放速度的 MusicXML 导入

用例保留有效 Core 6.0 乐曲的 108.125 BPM，并添加附点四分音符每分钟 90 拍的速度标记。npm 和 wheel 的输出字节一致。该输入和四个输出均通过公开 Core 架构验证。 [验证起始速度](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

来自另一个代码库的 Windows DAW 打开独立 Core 和 OSTFP 文件，改变六个音符的力度并另存。重新打开后，两份乐曲一致，播放时间线和印刷速度标记均保留。

同一 DAW 的离线播放引擎使用了一个测试音源，每收到一个 Note On 就输出一个短脉冲。在 48 kHz 下，108.125 BPM 的一个四分音符后，脉冲出现在第 26,636 帧。保持印刷标记并将播放速度改为 120 BPM 后，脉冲移到第 24,000 帧。添加速度标记前后以及 DAW 重新保存前后的 PCM 分别完全一致。硬件音频输出和使用常规音源的播放尚待验证。

<a id="conversionからostfpのスコアを取り出す"></a>
## 通过 Conversion 提取 OSTFP 乐曲

TypeScript 和 Python 的功能入口现已提供乐曲提取操作。使用带音频素材的项目验证了原始 OSTFP 的字节、提取的乐曲字节以及省略的成员列表。 [API 功能架构](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
