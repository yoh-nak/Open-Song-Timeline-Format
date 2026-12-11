<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-030.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2901–2945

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
