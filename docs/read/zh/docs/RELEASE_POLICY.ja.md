<a id="ostf-60以降の成果物と公開状態"></a>
# OSTF 发布状态与分发政策

[![English](../../../images/nav/lang-en.svg)](../../en/docs/RELEASE_POLICY.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/RELEASE_POLICY.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/RELEASE_POLICY.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](RELEASE_POLICY.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../RELEASE_POLICY.ja.md)



<a id="sdk-1-0-release-qualification"></a>

<a id="sdk-10候補の公開判定"></a>
## SDK 1.0 候选版发布判定

已发布规范为 OSTF 6.0.0，兼容性基线是 SDK 0.15.0。发布记录涵盖 Windows、Ubuntu 和 macOS 上九项稳定候选操作的最低运行时测试、SDK 分发包与 Portable DSP C ABI 兼容性核验。 [SDK 0.15.0 发布核验记录](../../../releases/receipts/SDK-0.15.0.json) · [稳定性候选操作](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

| 1.0 候选版检查项 | 核验证据 |
| --- | --- |
| 公开 API 与兼容性 | 将隔离安装的候选包与已发布的 0.15.0 分发包比较，核对九项操作的声明、调用形式和任何兼容性变更的审查记录。 |
| 运行环境 | 在 Windows、Ubuntu 和 macOS 上测试候选提交生成的 npm 与 wheel。分别记录九项操作在最低运行时上的结果以及 Portable DSP ABI 核验结果。 |
| 源代码与分发包的一致性 | 核对同一提交生成的源代码 ZIP、npm 和 wheel。在源代码 ZIP 内检查 SDK 范围表、npm 锁文件及两种包的版本。正式发布后重新下载分发包，并与发布前的长度及 SHA-256 记录核对。 |

本地发布候选版按计划版本 1.0.0 构建 TypeScript 和 JavaScript 的 npm 包以及 Python wheel。本地验证结果见开发记录。正式分发产物固定候选提交后在三个平台进行验证。

<a id="過去の正式公開"></a>
## 历史正式发布

SDK 0.5.0 符合 Core 6.0.0 的有限播放计划的 track 分。发行対象委員會、CI、公開分配物5點的調查結果記錄。 [公开结果](../../../releases/receipts/SDK-0.5.0.json) · [发行笔记](releases/SDK-0.5.0.md)

SDK 0.4.0 是针对 OSTF 6.0.0 的现有有限播放计划的 SDK 单版。记录了从 GitHub Releases 获取的 5 个文件的长度和 SHA-256、发行命令和每个 OS 的验证结果。 [公开结果](../../../releases/receipts/SDK-0.4.0.json) · [发行笔记](releases/SDK-0.4.0.md)

SDK 0.3.0 包含核心区域搜索和所有语言的图形API参考。验证委员会·CI执行和公开文件识别信息记录。 [公开结果](../../../releases/receipts/SDK-0.3.0.json)

SDK 0.2.0 是 SDK 单一版本,添加了 Lite 1.0.0 的区域搜索。標準和所有字段的参照使用已發行的 6.0.0。3 环境分布考试通过的委员会发布了npm、wheel、图像、样品输入源 ZIP。公布后所有文件的身份信息[SDK 0.2.0 相容记录](../../../releases/receipts/SDK-0.2.0.json)是的。 [发行笔记](releases/SDK-0.2.0.md)

**2026 - 11 - 30 点**

標準、SDK、SDK的執行記錄和獨立實施的整合狀態,各自由獨立管理。这项政策不构成新的对话批准的关节。遵循工作时的用户指示和环境权限和公开政策。

[SDK 0.6.0](releases/SDK-0.6.0.md) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278)

<a id="1-現在の状態"></a>

<a id="1-ostf-600初回公開時の状態"></a>
## 1. OSTF 6.0.0 首次发布时的状态

在 GitHub Releases 中正式发布的对象是OSTF Core 6.0.0、OSTFP Manifest 2.0.0、TypeScript 和 Python SDK 0.1.0。標準固定了19系列的遺產和差異,並在分布目錄版7中提供18個計劃和整個領域的参照。SDK的目标是两种语言的API,Validator,Converter,本地引入的npm档案和wheel。相应的操作和限制记录在公布的SDK能力声明和响应表中。[改变历史](../CHANGELOG.md)・[应对范围](../../../../sdk/SCOPE.json)

| 确认对象 | 照相方法 |
|---|---|
| 标准的完整性 | 固定 5.4 原始 ZIP 的 89 个文件、19 系列的招聘条款、18 个方案的参考解决方案、每个活跃角色和旧版投影的接收或拒绝案例。 |
| 公开API | 将公开名称连接到宣言元的指数、具体操作的参考、入门条件和响应范围相匹配。背景阅读、编辑、执行和观察的每个操作都表明。 |
| 分配物 | 从相同的源委员会创建TypeScript类型和npm,Python的轮子,并在Windows、Ubuntu、macOS中实施隔离。SDK 版本、CLI 输出、合适测试结果、分配物的 比特长 SHA-256 记录。 |
| 未来的扩展 | 使用任何OSTF 工具、额外的 DSP 优先端、音频发动机、C++ 和 Rust 扩展以及实用产品的相互操作,各实施的版本和操作均可单独检查。 |

<a id="発行対象と検証結果"></a>
### 发行及验证结果

发行的 GIT 委会 `d64393976ac76e5874f2ac4789f5e077de8994b3`是的。Windows Server 2022、Ubuntu 24.04 和 macOS 15 的清洁环境中构建并引入了两款 SDK,Validator、Converter、Squema 和相互操作的测试成功。Ubuntu 和 MacOS 的 C++ 和 Rust 已被验证为预览。[3 环境分布考试和 2 环境原生考试](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

以下值是从这个命令创建本地,并识别重新连接的文件。在其他构建环境中创建的文件使用该环境的验证记录。

| 文件 | 工作主管 | SHA-256 |
|---|---:|---|
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | 8057969 | `512b7ef0747288b8e985822e00592309fc64fee5df41f1a973747bcf89457a17` |
| `ostf-sdk-development-0.1.0.tgz` | 516508 | `e3498798dc21497c3521103bbb6150e3b2b9fd479519e2d1792fad598c76aeba` |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | 315747 | `dfcbd90b412527a83bbd754758f977fe16068b50374d7ee9bf2f2594e6207c38` |

源 ZIP 包含标准、固定原文、SDK 和测试手册样本。標準和SDK的標籤 `ostf-v6.0.0` 和 `sdk-v0.1.0`是的。下载了5个公开文件,每个文件的所有字符和SHA-256相匹配。npm 和 PyPI 的登记将以不同的项目处理。 [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [发行笔记](releases/OSTF-6.0.0-SDK-0.1.0.md)

<a id="過去の配布候補と開発時点の記録"></a>
### 過去分配候選人及發展時刻的記錄

TypeScript `0.1.0-rc.1` 和Python `0.1.0rc1` 隔离分配测试成功在Windows Server 2022、Ubuntu 24.04和macOS 15。在各个环境中引入npm和wheel,并结合了版本、操作声明、CLI、固定5.4和6.0候选人的旅行和记录成果。C++ 和 Rust 的候选版测试在 Ubuntu 和 MacOS 上成功。[分配候选人的5个工作岗位](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)

標準和開發人員資料集合並獲得來源樹 `python tools/package_source.py --edition` 执行的。出力先与承认的ZIP和接收 `source-package-receipt.json` 有。把 ZIP 推开。 `python tools/bootstrap_baseline.py` 运行后,您可以阅读 5.4 的原始和所有例子的相对链接。`FILE_INDEX.md` 从标准、SDK手册、使用例开启。每个文件的相应值在ZIP中。 `SHA256SUMS.txt` 是的。

分布审计报告的格式版2将通过与隔离安装的npm和wheel联系获得的实施声明 `typescript-implementation-profile.json`・`python-implementation-profile.json` 保留的。`verification.json` 是的 `implementationProfiles` 记录每个文件名、字节长、SHA-256。获取成果的主持人,该文件 `claims` 和 `offers` 您可以阅读有关文件、操作和限制。標準的候選版連結在同一分配中 `candidate-public-layout/public-schema-catalog.json` 是的 `wireVersions` 是的。接收工具 `--require-current-report` 要要求格式版2 ,如果错过此选项,可以根据当时的记录匹配过去格式版1的成果。

| 成果 | 确认的范围 | 正式释放前的条件 |
|---|---|---|
| 固定OSTF 5.4.0 | 固定ZIP和部署89文件与图书的SHA-256长度相匹配。 | 6.0 将继承和更改的规则列为每个序列。 |
| OSTF 6.0 草案 | Core `6.0.0-draft.1`示威 `2.0.0-draft.1`他们有六个活跃的角色。草案带的18个计划和许可证,文件间参见65件进行了审查。 | 標準本文、正式版結合、公開計劃識別符,並提供一致的資料和樣本。 |
| TypeScript `0.1.0-dev.0`・Python `0.1.0.dev0` | 當地npm和輪的建造,隔離設置,CLI,OSTF工具,草案和候選版本的合適性被檢查。对象是固定案例和额外考试中进行的操作。 | 确认正式SDK表示的版本、操作和响应环境,并检查其组合。 |
| 相容的转移和投影 | 对象固定例的旅行,从历史中恢复完整的字符,保存Render的过渡评论提取量被验证。保存Render 也确认了Ubuntu MacOS的隔离分配Converter的提取和上写拒绝。 | 未符合的组合和损失/保留条件记录在记录中,并将应对表与实施相匹配。 |
| OSTF 工具 | 在SDK和独立考试主持人进行能力谈判和有限编辑。 | 表示响应的操作通过不依赖产品的测试输入进行验证。各式各样的产品相互操作的结果将以任何集成记录为跟踪。 |
| GitHub 和包配 | 源源 正式存储 `develop` 在管理和测试的分配物存储在本地。 | 正式发布的运行、标签和公开设置按照不同的指示。 |

用于验证的开发版配件和斯基马目录是本地 `artifacts/sdk-distribution-DeQL93/verification.json` 它正在记录。npm,wheel 和`schema-audit.json`草案带19文件,候选带16文件重新审查。候选人编辑操作的另一个实验范围 [候选人Score/Production编辑的验证范围](SDK_COVERAGE_PLAN.md#候補scoreproduction編集の検証範囲) 写在其中。标准和SDK的验证结果 [發展情況](../../../../STATUS.json) 和 [SDK 相应表](SDK_COVERAGE_PLAN.md) 要看见。

5.4 的档案中包含的过去报告只描述了当时的版本和工作。6.0 未被转换为验证结果。

配送配分验证,以适当的候选人考试记录 `candidate-conformance.log` 保存,其长度和SHA-256 `verification.json` 要记录。此日志是使用候选人计划和SDK进行验证的记录。接收独立实施将被视为另一个执行记录。[候选人OSTFP的合适性和接受证据](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) 要看见。

分配审计 `installed-cli.log` 和 `verification.json` 在任何原住民测试中使用的VST3模块和流量的长度SHA-256确定。结果验证器确认记录的完整性和原始测试的成功记录。原始输入文件不与审计结果相匹配,记录在重新运行时用于输入文件。

隔离安装后的 Lite 转换测试将两种语言各七个案例保存到 `lite-outcomes-javascript.json` 和 `lite-outcomes-python.json` 保留的。 `installedLiteOutcomeLogs` 记录长度和 SHA-256。制品验证器核对源示例、候选内容、诊断位置及实际输出字节。 `--require-candidate` 要求两个日志都存在。

重新核验候选版本时，`installed-cli.log` 必须包含 npm 和 wheel 的结果。验证器核对迁移源文件和原样提取的 Score、有限 Performance Plan 的行为、失效 Voice 引用的拒绝，以及 6.0 Reproducibility 诊断中的文件和 JSON Pointer 位置。

三个环境的分发检查通过后，汇总作业重新验证制品，比较源提交、SDK 版本、固定运行时、能力声明、公共模式文件身份及包名称和版本。每个平台的包与分发报告 SHA-256 记录在 `distribution-matrix-report.json` 在本地重放时，请检出该次运行的源提交，并保留三个下载目录的原名称。

```sh
node tools/verify_sdk_distribution_matrix.mjs EVIDENCE_DIRECTORY COMMIT NODE_VERSION PYTHON_VERSION PYTHON REPORT_PATH
```

起始速度转换将独立安装的 npm 和 wheel 的比对结果保存至 `musicxml-tempo-conversion-cases.json` 。分发矩阵核对各运行环境中文件的长度和 SHA-256，并确认三个环境的结果一致。此前的单次分发报告仍可重新验证。

分发 CI 在 Windows、Ubuntu 和 macOS 上使用 Node.js 22.0.0 和 Python 3.11.0 运行分发包。汇总步骤核对九项候选操作的日志和运行环境，且两项 MusicXML 结果须与相同平台的分发报告一致。

核对新记录时，在上述命令末尾添加兼容性基准发布记录，然后添加 `--runtime-floors FLOOR_EVIDENCE_DIRECTORY` . 核对旧版 Windows MusicXML 结果时，请使用解压后的 `ostf-musicxml-windows-runtime-floor` 目录。

开始最低运行版本测试前，将已安装的 npm 包和 wheel 的 Python 模块文件与发行归档内的文件名和内容核对。测试记录保存两个归档的大小和 SHA-256。汇总时将它们与发行报告核对。

在 MusicXML 反复导入检查中，参考实现使用 Python wheel，npm SDK 重新打开它生成的 Core 和 OSTFP 候选结果。检查记录反复时的音符顺序、输入身份核验与拒绝、内置 WAV 的保留情况以及更新后的摘要，见 `musicxml-repeat-conversion-cases.json` 。

OSTF Tools 的发现、启动及编辑证据保存在 `editing-profile-stdio-<runner>` 中。汇总任务读取各运行器的报告与保留的输出，核验记录的采集操作系统、相同的源代码提交、关闭确认、保存、撤销和冲突后的重启。宿主由采集任务运行。 [含关闭确认的核验步骤](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

各操作系统的原生读取测试输出 `ostf-native-reader-evidence-<OS>` 。每份报告记录 C++ 和 Rust 的共用案例数、Rust 常规和样例测试数，以及可执行文件和日志的 SHA-256。npm、wheel 审计及独立 DAW 集成结果由各自的产物记录。

解压后的原生读取验证产物包含日志和六个可执行文件。以下命令从日志重新统计测试数量、核对各文件的标识，并核验其来自指定提交的干净工作树的记录。核验过程无需运行所附的可执行文件。

```sh
python tools/record_native_reader_evidence.py EVIDENCE_DIRECTORY --verify --source-commit COMMIT
```

<a id="native-reader-matrix"></a>

<a id="crustプレビューの3環境照合"></a>
### 在三个平台核验 C++ 和 Rust 预览版

汇总任务会核对三个平台上来自同一提交的日志和分发文件。它验证 C++ 和 Rust 的独立乐曲文件测试、共用用例数，以及 Rust 的常规测试和固定样例测试数量。每份报告的 SHA-256 均记录在 `native-reader-matrix-report.json` 文件中。解压后的三个产物目录应保留下载时的名称。

```sh
python tools/verify_native_reader_matrix.py EVIDENCE_DIRECTORY COMMIT REPORT_PATH
```

原生证据包保留了外部项目链接已安装 C++ SDK 的执行日志和可执行文件。核验时， `--require-installed-consumer` 要求同时提供这两项记录。

Rust 检查会解压本地 Cargo 归档、运行测试，再通过独立 Cargo 项目读取曲名和轨道名称。核验时， `--require-rust-crate` 要求提供归档及其执行记录。

分布式会议的分布 `installed-session-checkpoint.json` 在隔离SDK之间交付检查点,从SQLite的竞争和回应损失恢复,顺序逆转的事件的重新交付结果保存。结果物检测器与记录长度和SHA-256相匹配,审计报告 `installedSessionCheckpointInterop` 确保LOG的内容符合。重新交付测试模拟交付顺序,并确认保存后时钟安卡和事件的原件。

当前分发审计会让写入进程在 SQLite 中提交修订 2 之后、响应之前退出。审计在 npm 包与 wheel 之间双向重新读取检查点，确认只保存了一条事件，并验证重发同一事件后修订号和已保存的字节保持不变。

如果 GitHub Actions 的分布审计成功,则将重新审查所需的候选方案、分布试用包、日志和固定试用输入保存为OS的其他执行结果14天。下载的成果,并在其执行的源委员会中部署 `node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY --source-commit COMMIT` 运行后,您可以重新验证文件的完整性和记录的接收结果。

目前的 SDK 响应范围和审计结果可在存储库路线上执行下列命令。

```powershell
node tools/verify_sdk_distribution_artifacts.mjs artifacts/sdk-distribution-DeQL93 --scope sdk/SCOPE.json
```

在此测试中,记录的来源委员会和运行时间,候选人的公开计划,隔离安装后CLI日志。如果在分布审计报告表格1中成功的候选合格考试,则必须列出候选方案、合格日志、公开配置和再生目录、旅行考试记录。在未完成合格考试的报告中,明确同一证据字段 `null` 要做。如果格式版本不符合,或者如果符合候选人的执行状态和证据栏不符合,则将返回错误。没有版本字段的现有报告也可以在当时记录的验证范围内进行调整。目前的CI `--require-current-report` 指定,要求所产生的报告中明确现行格式版本。使用产品的任何相互操作测试都由相关的其他分销记录管理。

当前分发报告须核对隔离安装的 SDK 对 MusicXML 起始速度和反复导入的测试记录。

<a id="公開予定スキーマをローカルで再検証する"></a>
### 将公开的计划计划重新在本地检查。

分发 CI 使用 `--require-candidate` 要求记录隔离安装 SDK 后的候选架构合规测试、公开架构目录的重新生成，以及使用公开架构的往返测试。也可以用此选项重新验证包含候选架构合规测试的本地报告。

分发 CI 会读取 npm 的 package.json 和 wheel 的 METADATA 中的包名和版本，并与隔离安装后记录在 verification.json 的 installedPackages 中的值进行比对。Python 分发包版本和 SDK 通用版本分别通过对应字段核验。要在本地重复比对，请在分发产物验证命令末尾添加以下选项。

```text
--inspect-package-metadata PYTHON
```

分发产物验证还会核对两份已保存的 Implementation Profile，确认其支持的功能、操作组合和声明的依赖关系一致。

新的分发报告在 runtimePlatform 中记录 Node.js 和 Python 实际运行的操作系统与 CPU 架构，也记录 Python 指针位宽。分发 CI 会验证运行环境是否为 64 位，以及操作系统和架构是否与运行器一致。从其他环境验证已保存的 Windows x64 产物时，也可以在验证命令末尾按下例指定预期平台。

```text
--runner-platform Windows/X64
```

原生预览版 CI 已配置为在 Windows、Linux 和 macOS 上运行 Rust 读取测试和示例。C++ 包读取器的 CI 在 Linux 和 macOS 上运行，Windows 本地验证结果记录在进度日志中。

从存储库的路径,未创建的输出目录和固定版本Ajv 8.17.1 `dist/2020.js` 要指定。

```text
node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-public-layout
node tools/check_public_schema_layout.mjs NEW_DIRECTORY AJV_2020_MODULE_PATH
```

候选人名称的URI,从旧版本继承的图表的原创,记录在目录中的版本连接和黑客,检查带内参考,并编译图表没有网络。二次生成配置,确保目录的完整字符一致,双方都可以在同一目录中验证。正式发行时将确定的目录与发行委员会联系起来。如果需要更换已公布的规格图,则将为新版本提供标识符和变更记录,并保持旧目录和标识符的响应。標準資料的內容與現在的工作樹與工作之間相匹配的檢查,將在分配檢查的再生過程中進行。公开通道的文件可用性和显示SDK的所有操作兼容性的记录将需要单独。

<a id="候補版の対応表を読むときの基準"></a>
### 阅读候选版的答案表时标准

| 确认的范围 | 規則本文、帳簿 | SDK的证据 |
|---|---|---|
| Core 和 OSTFP 的版本连接 | [转会簿](../../../../registry/native-migration-draft-1.json) 由 releaseCandidateWireVersions。Core 6.0.0 和 Manifest 2.0.0 的组合。 | [SDK 接收范围](../../../../sdk/SCOPE.json) 由CandidateDistributionEvidence。检查同一版的版本值。 |
| 5.4 从候选人转向候选人 | [兼容性和转移](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) 现在可以检查的路径。 | 在固定案例和额外的测试中,证实了资产的明确束缚、保留理由和存款历史的原始恢复。 |
| 从候选人版到5.4的投影 | [兼容性和转移](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#5-後方書き出しの判断表)。 | 从现状投影和历史的原始恢复单独检查。如果不符合相容条件,应报告原因。 |
| 路由时间与分配 | [合适性和版管理](../spec/6.0/CONFORMANCE_AND_VERSIONING.md)。 | Windows、Ubuntu 和 macOS 的审计符合测试的处理系统和承诺。Windows 原始 VST 3 的结果将与其他 OS 的 SDK 审查不同。 [报告格式1的Ubuntu MacOS运行结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46260206599) |

正式识别者采购后,SDK应对的操作和诊断将与分布测试结果联系起来,并在文件中明确未应对的路径。

<a id="2-版番号を分ける"></a>
## 二、分版号

| 管理目标 | 判断变更的单位 |
|---|---|
| 標準版 | 保存形式、必需意义、兼容性、正常处理和交换合同。 |
| 各个档案的版本 | 其个人资料的结构和含义,与Core和其他个人资料的准确联系。 |
| SDK 版本 | 向用户公开的API、实施范围、故障修正、操作条件。 |
| 使用应用程序的版本 | UI、播放、制作功能、兼容的SDK和格式、用户操作。 |
| 星星的版本 | 转移设置本身的文件、配置和开发援助的变化。 |

只需在 SDK 中修复错误,就不需要升级OSTF标准版本。相反,即使标准的格式确定,SDK的所有语言和所有模块都不需要同时完成。各式各樣的形式和操作分別列出。

我们不会因为将开发环境转移到代码而破坏性地改变保存格式。6.0 的兼容性更改包括具体原因、转移方式和旧数据处理。

<a id="3-公開する内容の区分"></a>
## 3、公开内容的区别

<a id="規格資料"></a>
### 標準資料

规则本文、方案、版本连接、变点、转移和损失规则、所有项目参考、手册、例子,从相同的决策内容更新。未确定的设计候选人将被显示为拖拉机,并不会与采用的标准混淆。

### SDK

总结源、包装定义、API描述、使用例、响应范围、依赖条件、许可证和变更历史。返回未实施的函数的成功值,不会增加API的覆盖数量。类型定义、阅读、保存、编辑、排序、生成、转换和交换。

<a id="実行相互運用の記録"></a>
### 执行和相互操作记录

如果运行,则记录了对象代码的版本、输入、环境、操作、结果和限制。创建的预期值、未进行的测试和未来的计划将分为执行结果。未执行指示的公开物品将继续解释事实。

<a id="配布パッケージ"></a>
### 分配包装

添加参考元、文件列表、所需许可证、版本和尺寸、检查标签。无法在管理源的文件数量上设置100的最高限度。第一個開始器將其整合到易於處理的尺寸,但設計的目標不是將 SDK 功能插入一個檔案。

<a id="4-記述の基準"></a>
## 4、描述的标准

| 写的状态 | 可以使用的表达式。 | 避免混乱 |
|---|---|---|
| 已计划 | “在M1上实施”“界面项目” | “已解决” |
| 源已创建,未执行 | “建造,建造,实施未完成” | “行动确认”“测试合格” |
| 有限的执行确认。 | “指定的入口和环境确认” | “在每个输入中完全兼容” |
| 保持不透明的资产 | “保持原始音频和插件状态” | “编辑、再合成、同音可重复” |
| 创建客户端实施 | “答应要求和候选人的交换” | “AI模型内置”“歌声发动机完成” |
| DSP的一部分实施 | “指定的优先和条件” | “全插件的同音重复” |

如果實際上生成 Implementation Profile,則由規範設定。 `basis` 和 `scope` 我用它。準備階段的反應表並不以原始能力宣言為形式分發。

<a id="5-検証方針と利用者の指示"></a>
## 5、验证政策与用户指示

初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步初步随后验证结果将与工作时输入、操作和执行环境一起列入进展记录。根据对象变更,验证构建、下载、保存、兼容性,并按照用户指示确定范围。

如果用户不需要验证,请求工作,则不停止批准的实施或材料制作,并进行验证结果。 `not-run` 作为记录。对于此准备套件的使用,我们不需要单独的测试批准。自动处理不会设置未进行的确认成功处理。

<a id="6-公開操作"></a>
## 6、公开操作

区分本地代码变更、文档编辑、分布的ZIP创建和向外部服务发布。了解真正的 GitHub 存档、品牌、公开范围以及用户所要求的操作,然后按照当前许可发布。

该启动器不会设置远程URL、认证信息、签名密钥、发行帐户或包名称的所有权。更换现有标签、删除过去的公开内容或对其他项目的更改不会自动作为正常版本更新的一部分进行。

如果公开已被指示或允许,则不重复要求同样的批准,并继续对对象的准备。环境拒绝的操作不会改变权限设置或指示,以避免其拒绝。

<a id="7-ライセンスと履歴"></a>
## 7、许可及历史

标准版保留原始许可证和历史。新规格、图表文件和代码的应用范围符合路线许可政策。新SDK代码是MIT,标准文件是继承现有CC0政策的组成部分。如果您引入了外部依赖或第三方资产,则将单独记录其实际许可证。

最后的公开状态、未执行事项、下一个工作 `STATUS.json` 和 [SDK 功能目录](../../../../sdk/features/README.zh.md) 我会留下。標準文件完成、SDK的實施完成、運作確認、外部公開並不被整合到一個“完成”旗帜。

<a id="8-2026-11-27の正式版準備の照合"></a>
## 8、2026-11-27正式版的准备

| 关心对象 | 目前可以确认的范围 | 剩余工作 |
|---|---|---|
| 標準與兼容性 | 固定 5.4.0 源于 17 试用方案,有限转移、逆投影、差异条件。 | 6.0 确定标准、正式识别和所有个人资料的兼容性和转换范围。 |
| TypeScript SDK 编辑 | Node 24.19.0 的源运行 30 个通道。包括试验参考、转换、招聘等有限案例。 | 固定编辑器的类型检查、正式建造物分配物的验证。 |
| Python SDK 编辑 | 有源和通用输入验证案例。 | 在 Python 3.11 或更高版本上运行,包装构建,与 TypeScript 相互验证。 |
| 合适性和实用性 | AJV 有一个试用程序验证工具,并通过源测试确认了SQLite的本地采用和交换。 | AJV验证、所有模块的实施、实机验证、音频和外部执行之间的相互操作。 |
| 使用先 | 开发计划的内容已被列入。 | C++ 和 Rust 的实施与独立主机的相互操作在实质环境中进行验证。 |

将详情记录在 STATUS.json、SDK_COVERAGE_PLAN.md 和 SDK 功能目录。发布遵循单独指示。

将常见的试用转移、逆投影、替代Render接收案例固定到 sdk/fixtures/draft-interop-cases.json。個別入口範圍為 2,000,000 位元和 100 名成員,處理固定案例 03 至 05 和小型 PCM 案件。5.4 的逆投影 ZIP 与保留的原始 ZIP 单独识别。Node 的源运行已确认,Python 运行,TypeScript 的正式构建,AJV 全程验证未获得。

<a id="2026-11-29の正式版準備の再点検"></a>
## 2026-11-29 正式版本的准备重新检查

在Rust SDK中,候选人OSTFP的资产链接和附件文件参考和Score的参考概述进行了逐步验证。TypeScript SDK 创建的候选人使用 ZIP 的测试成绩记录。標準本文和正式識別符的確定、表達回應的所有操作的適合性、對該環境分配・安裝的確認。

<a id="正式発行前に照合する項目"></a>
### 正式发行前提交的内容

目录版4。 `specificationEntryPoint` 指的是对执行者的标准。检查本文和19系列的原始答表,包括任何工具合同。版本3之前的配置与当时的文件集合相匹配。

公布计划配置的目录版3包含标准图书和继承人的 5.4.0 原始 ZIP。在分发之前,您只能输入新的配置,并获得固定版本的交换方案和例子。存储配置之前,文件的处理方式,旧目录的处理[斯基马班德尔 规格](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)写在其中。

6.0 候选人将独立版本的 5 系列,确定了 7 种文件的识别字段、固定版本和计划中的应用点。完成了60个结构验证的10个规格,确认了完整的字符。活跃合包文件的正式版本和在公开SDK中显示的操作的验证将继续按照下表进行管理。[固定版本交换形式的识别](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

| 項目 | 目前可以查看的证据 | 剩下的工作 |
|---|---|---|
| 条例本文和版 | Core Manifest 與 6 個角色版相結合[转会簿](../../../../registry/native-migration-draft-1.json)我记录了。 | 19系列的继承条款和分配差异的规则从本文中提取。 |
| 斯基玛的识别和分配目录 | D6-101 采用了 10 个版本识别器和 6 个角色版本。继承方案和 5.4 原始 ZIP 的标识符保持。 | 在发行时配备的配置和发行对象的本地目录相匹配。 |
| SDK、Validator 转换器 | [SDK 接收范围](../../../../sdk/SCOPE.json)记录的环境和操作。所涉及的例子包括Core、OSTFP、资产绑定、逆投影和原始恢复。Windows 的隔离npm 轮子已准备好分散会议路径一致和固定 0.7 的投影确认(8981e2c,sdk-distribution-hJZsOw)。未知的Production扩展留下的过渡保留和防止新输出,[Ubuntu 和 MacOS 的隔离分布 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46259222972)已确认。 | 正式的SDK版本,各语言的公开范围和诊断,不响应操作的确定,并通过清洁的分布来验证表明范围。 |
| 音乐档案与兼容性 | [合适的图书](../../../../registry/conformance-inventory.json)和[兼容性和转移](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) | 跟踪未实施、未验证的路径作为残留工作。存储、验证、转换的证据以及雷达和再生的证据,应根据合适的合同进行验证。 |
| 向读者提供文件 | [SDK 参考](../sdk/API_REFERENCE.md)、[开发者指南](../sdk/DEVELOPER_GUIDE.ja.md)、[样品](../../../../examples/sdk) | 在版和公开操作确定的时刻,将描述、执行程序、输出例子集成。 |

准备情况以操作、输入形式、处理系统和验证结果的组合记录。发行、发行和分发点的公开,按照不同的指示。
