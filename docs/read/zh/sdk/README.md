# OSTF SDK

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/README.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/README.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/README.md) [![简体中文](../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/README.md)



[密钥 0.26.0-rc.1 ▁* 播放一个 two-part 键盘安排](../../../../sdk/instrument-dsp/START.en.md)

[正在唱 DSP / C++17](singing-dsp/README.md#ja)

[离线分离持续音和打击音](source-separation/README.md)

[比较音频测量结果并审核编辑建议](../examples/sdk/audio-analysis/README.md)

可从 GitHub Releases 安装正式版 SDK 1.1.27。规范与 SDK 分别管理版本。本分支的范围表也列出正在开发的功能。

[读取持续音期间的 MIDI 消息](../../../guides/zh/score.md#midi-messages) · [读取提前进入的辅音](../../../guides/zh/score.md#phoneme-window) · [读取所选唱段的音符和歌词](../../../guides/zh/score.md#lyric-window)

[钢琴卷和MIDI编辑成熟度](../../../../sdk/features/maturity.zh.md#area-midi-editing) · [使用不带屏幕的 DAW 编辑的设计和操作](HEADLESS_DAW.ja.md)

[按应用用途选择 SDK，并运行 C++ 和 Rust 示例](../../../OVERVIEW.zh.md#choose-sdk)

[Portable DSP 独立 C++ 预览](portable-dsp/README.md)展示了独立应用如何调用已安装的库来应用固定增益。在仓库根目录执行 `git archive --format=zip --output=PortableDSP-source.zip HEAD:sdk/portable-dsp`，即可将这一组件的源码单独打包为 ZIP。

SDK 0.5.0 支持在同一首歌的每次 Visit 中，选择让一条轨道播放指定录次或休止。[让伴奏在第二次演奏时休止](../../../guides/zh/score.md#visit-parts)

[OSTF 全景图和分领域 API](../../../OVERVIEW.zh.md)

要按演奏顺序读取音符，请指定固定且有限的 Performance Plan 和时间范围。[SDK 0.5.0 示例](../../../guides/zh/score.md#visit-note-window)

[图解 API 参考](../../../../sdk/reference/README.zh.md)

[功能 API 分组与 SDK 1.0 迁移](API_ARCHITECTURE.ja.md)

[SDK 1.1.27 发布说明](../docs/releases/SDK-1.1.27.md)

[SDK 1.1.26 发布说明](../docs/releases/SDK-1.1.26.md)

<a id="目的別の図解"></a>
## 按任务查阅图解指南

[安装 SDK 并检查版本](../../../guides/zh/start.md) · [使用 Codex 或 Claude Code 开发](../../../guides/zh/build.md)

[乐谱与歌唱数据](../../../guides/zh/score.md) · [分布式会话、协作与 AI](../../../guides/zh/sessions.md) · [独立音频操作](../../../guides/zh/audio.md)。使用国旗按钮可以切换到同一章节的其他语言版本。

<a id="利用を始める"></a>
## 开始使用

从 GitHub Releases 下载 npm 归档或 wheel 后可在本地安装。 [GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [TypeScript / JavaScript](typescript/README.md) · [Python](python/README.md)

TypeScript 和 Python 都支持读取 `.ostf` 和 `.ostfp`、保留原始字节、检查素材引用，以及在限定范围内编辑、保存和迁移。通过 `describeCapabilities` 或 `describe_capabilities` 可查询具体操作及限制。验证器报告实际检查范围，转换器报告转换对象及拒绝原因。[API 参考](API_REFERENCE.md) · [开发指南](DEVELOPER_GUIDE.ja.md) · [已测试范围](../../../../sdk/SCOPE.json)

根据要实现的功能，查阅固定版 5.4 或 6.0 的规范正文和示例。[6.0 规范](../spec/6.0/SPECIFICATION.md) · [示例](../../../../examples/sdk) · [使用 AI 编程助手开发 DAW 和工具](../docs/AI_DEVELOPMENT_GUIDE.ja.md)

<a id="対象環境と契約"></a>
## 运行环境与契约

TypeScript 面向 Node.js，Python 使用标准库。[契约覆盖表](../docs/SDK_COVERAGE_PLAN.md)列出了 SDK 的 17 项契约各自支持的输入、操作、诊断及待完成工作。[C++](cpp/README.md) 与 [Rust](rust/README.md) 是独立的开发预览版。

<a id="3-ツールチェーンの初期選択"></a>
## 3、工具链的初步选择

| 目标 | 初步选择 | 原因和状态 |
|---|---|---|
| JavaScript 运行时间 | Node.js 22 以上 | 使用 Web Crypto。在 Node.js 22 系列中，SQLite 入口需要 22.13 或更高版本，并启用 node:sqlite。 |
| TypeScript | **5.9.3** 坚持发展依赖。 | 选择 Microsoft 发布的实用版本。没有最新版本。 |
| Python | **3.11 以上** | 运行代码使用标准图书馆。隔离分配CI的固定版本是3.13.9。 |
| Python 构建后端 | **设置工具 77.0.3** | 在隔离建筑时,将Meta数据的声明和使用版本相匹配。 |

TypeScript 编辑器的获取和完整性黑客 `typescript/package-lock.json` 我记录了。分布测试中使用的运行时间和操作,每个运行 `verification.json` 我可以检查一下。

TypeScript 图书馆本库使用 Web Crypto 并不呼叫专门的 I/O 文件、网络和节点。然而,对浏览器的分发和响应环境的声明需要单独确认和安排。如果 SHA-256 供应商无法使用,则明确的诊断将失败。

<a id="4-今後の開発で使用するコマンド"></a>
## 4、未来的开发中使用的命令

**下一个命令在创建此组时不运行。** 使用与执行相关的开发任务,如果有不验证指示,执行结果 `not-run` 保持记录。请遵循现有的主机权限和用户指示,不要在每次正常的本地工作中添加不必要的批准确认。

从存储路径,TypeScript的初始设置和构建顺序如下。

```sh
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
```

TypeScript 测试是构建的真实 `dist/index.js` 我会读到。没有一个未建成成功的替代程序。

```sh
npm --prefix sdk/typescript test
node examples/sdk/byte_identity.mjs
```

Python 的本地资源测试和示例是无法安装包的配置。

```sh
python -m unittest discover -s sdk/python/tests -p "test_*.py"
python examples/sdk/byte_identity.py
```

在开发环境中安装Python时,在虚拟工作环境中 `python -m pip install -e sdk/python` 可以使用。已公布的 0.5.0 使用方可以使用上述分布档案。

<a id="5-次に実装する順序"></a>
## 5、下一个安排。

1. 標準版 5.4 的正確原文、計劃集、能力宣言可閱讀。
2. 重复密钥、整数准确性、JSON深度、容量限制、处理不兼容版本的折叠器以及保持下载原始的模型。
3. 阅读最小的核心 5.4 保持识别、时间和参考的含义。在包装中,不要沉默地放弃未知的反应数据。
4. 保持 OSTFP 的原始、各成员资产的联系。開發後的價值與前ZIP的哈希不相同。
5. 限制范围的编辑,以相同的幻想和意义在两种语言实施。
6. Lite、转换、交换、生成协作、DSP等,按依赖关系和实际使用要求添加。

4.x、5.x 和 6.0 的转换与标准方的兼容性判断有关。基于低水平的byte身份写的,转移成功或无损声明。

C++ 和 Rust 的开发预览提供共同的格式测试和有限的阅读。请参见每个语言的兼容范围SDK兼容表和个别阅读。

<a id="6-小さな範囲での制約"></a>
## 6、小范围限制

为了保持完整的字符串在内存中,我们还没有支持大音频资产的流程处理。虽然被拒绝超过通话者提供的顶限的副本,但它不允许控制在通话之前保留的内存。TypeScript 拒绝共享备份,Python 拒绝共享备份 `bytes` / `bytearray` 我只接受。在 Python 侧,请在呼叫侧避免从 capture 中外部进行同步变更。

两种语言的API表 [API_REFERENCE.md](API_REFERENCE.md) 请参见。内部错误名称属于开发SDK的名称空间,并且不会自动转换为Generation Exchange或Efficient Exchange的默认代码。

<a id="7-参照した一次資料"></a>
## 7、一见的文件

下面是2026-11-26的设计验证使用的文件。SDK 不是执行或验证的记录。

- [Microsoft TypeScript 5.9.3 发布](https://github.com/microsoft/TypeScript/releases/tag/v5.9.3) — 编辑器的固定版本。
- [Node.js Web 加密](https://nodejs.org/api/webcrypto.html) — `globalThis.crypto.subtle` 和SHA-256 digest的API。
- [npm package.json 编辑](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/) — 包装与数据 `private` 处理的。
- [Python 包装:写 pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) — 构建背景和项目数据。
- [Python 版本规格](https://packaging.python.org/en/latest/specifications/version-specifiers/) — 开发版 `.devN` 标签。
- [Python 哈希利布](https://docs.python.org/3/library/hashlib.html) — 字符串中的SHA-256。
- [Python 数据类](https://docs.python.org/3/library/dataclasses.html) — 阅读专用数据的表达。

代码是MIT。标准版的规格和图书等许可证将遵守标准版和路线许可政策。

在进行 Generation Exchange 固定回归测试之前,`python tools/bootstrap_baseline.py` 以 ZIP 标准为准。如果固定例子未展开,则该场景将显示滑雪原因。

<a id="typescriptのソース検証"></a>
### TypeScript 的源验证

使用 Node.js 24.19.0 以便在已部署的存储路线上运行固定 5.4 文件。

~~~text
node --experimental-transform-types tools/check_typescript_sdk_source.mjs
~~~

在 Node 型转换中,阅读 SDK 来源并运行两个测试文件。正式构建和类型测试使用sdk/typescript的npm命令单独。

<a id="efficient-exchange-の受信を再開する"></a>
### 重新启动 Efficient Exchange 接收

在应用程序方面,将检查的请求和答案的原始工作保存为对。在重新启动时,将原始对转移到恢复API,并将其与新测试的缺陷范围组成。完成的 blob 将用于整个直径和长度的合并后。保存前和保存期由应用程序管理。共用样本请参见 fixtures/efficient-blob-cases.json 的 resume-with-retained-pieces。

<a id="midi-audition-and-take-adoption"></a>
### MIDI 试镜和收养

 [Python▁会话预览](python/README.md#midi-session-preview) 连接一个修订版 1 工具, 用于主机调用回调, 用于选择、 试镜、 原子采纳和 Undo 。 [安装的消费者](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="score-edit-cli-preview"></a>
### 分数编辑 CLI 预览

请使用 [开发 Python CLI](python/README.md#score-workspace--python-cli-preview) 以审查、保存和取消本地 SQLite 工作副本中的速度编辑、注释分出或缩放添加。 [运行6个已安装的轮子](../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="ostfp-validator-cli"></a>
### OSTFP 验证器 CLI

兩個 SDK 的 ostf-validate FILE.ostfp 測試固定 5.4.0 OSTFP。安装的 Python SDK 也可以运行 Python -m ostf_sdk.validate_cli FILE.ostfp。在记录中,TypeScript 来源使用 Node 24 中的 node --experimental-transform-types tools/check_typescript_sdk_source.mjs --validator FILE.ostfp。最高限度为输入16 MiB,部署64 MiB,1000成员。

JSON 标准输出包含 reportVersion、stage、diagnostics 和 error。终端代码是 0 未见,测试或包装错误 1 和论点或输入错误 2 。输入文件专门用于阅读。

单一 Core 5.4.0 以 ostf-validate --core FILE.ostf 进行测试。从源头指定上述执行命令 --validator 后 --core FILE.ostf。将资源行的结构视图和歌曲参考错误返回报告版本1。单个文件诊断的 memberPath 是 null。终端代码和输入上限与OSTFP模式相同。

PCM 审查中的一部分 `ostf-validate --pcm-audit [--scope SCOPE] AUDIT.json PROFILE.json CLAIM_ID EVIDENCE_INDEX FILE.ostfp MEMBER [RESOURCE_ID LOCAL_FILE ...]` 使用。证据指数从0开始。`MEMBER` 是OSTFP中的报告通道。外部资产重复指定资源ID和文件通道组。每个输入文件最多16 MiB,比较资产的总值最多64 MiB。成功的时候 `auditVerification` 结尾代码0、触合失败时1、输入或使用方式错误返回2。

但是,在没有保留范围的审查中,`--scope direct` 只选择直接的资产。`--scope dependencies,process,environment` 可以包含所有三个,也可以指定所需的项目。错过时使用存储范围,没有存储范围直接选择资产。与存储范围相矛盾的明确指示将成为合并错误。

对CLI的共同诊断数据 `sdk/fixtures/pcm-audit-cli-cases.json` 是的。如果外部资产文件不存在,如果文件指定错过并缺乏资产,则JSON的检查阶段和终止代码不同。

安装在本地的分配 `node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]` 可以检查。需要固定 5.4.0 的参考文件。如果在 npm 版本的 CLI 中尝试了 PCM 审查的成功和共识的 6 个案例,并交付了 Python 运行路径,则在该环境中安装的 wheel 的 console entry point 中也进行同样的案例。

<a id="隔離した配布物の検証"></a>
### 隔离分配物品的检查

在存储库的路径上部署固定 5.4.0 文件,并准备 Node/npm、TypeScript 5.9.3、Python 3.11 或更高版本、setuptools 77.0.3。以前的环境是 Node 24.19.0 和 Python 3.13.9。npm 依赖的准备和 Python 构建依赖的准备先完成,然后按照下一个命令运行。

```text
node tools/check_sdk_distribution.mjs TSC_JS PYTHON [PIP_ZIPAPP [SCHEMA_DIRECTORY AJV_2020_MODULE_PATH]]
```

若只需重新检查 API 功能组，请指定已安装的 npm 使用方目录和 Python 安装目录。

```text
node tools/check_installed_sdk_api_groups.mjs TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

Windows 分发流程使用 Node.js 22.0.0 和 Python 3.11.9 运行同一套安装，并逐字节比较 MusicXML 起始速度与反复导入的测试记录和分发验证记录。

`TSC_JS` 是固定编辑器。 `typescript/bin/tsc`、`PYTHON` 已准备的环境的Python运行文件。通常使用Python环境的pip,并在内置环境中提供。 `pip.pyz` 可以将其列入第三条。

每个子过程的限制时间为180秒。根据环境检查,在运行之前改变环境变量。 `OSTF_DISTRIBUTION_TIMEOUT_MS` 请在毫秒内设置。使用 PowerShell 的 600 秒 `$env:OSTF_DISTRIBUTION_TIMEOUT_MS = '600000'` 是的。

与斯基马一起检查,同样的检查。 `node tools/build_native_draft_schemas.mjs NEW_DIRECTORY` 运行,其出力。 `SCHEMA_DIRECTORY` 交给我。分布验证将复制到输入创建工作目录,并将从现有来源播放的带与所有文件名、SHA-256 字节长进行比较。如果有差异,报告文件名并在包装构建之前完成。

指定草案方案和AJV,并通过分配SDK的合适性考试,`verification.json` 是的 `testedDraftWireVersions` 在此中,将记录受试的带带的线性版本。在保存的结果测试中,它们通过识别信息确定了它们的值。 `schema-audit.json` 和合并。每个操作的响应范围将参见适当测试的执行结果。

在同一运行中生成本地的候选方案,并使用安装的npm包和轮子进行转移到候选版本,资产绑定,准备会议,嵌入证据的测试。结果是 `installedCandidateSchemaAndSdkChecks` 要记录。公开配置的真实文件与改编候选带参考的结构相匹配,并用于相同的合适案例。每个候选人带的文件长度和SHA-256 `candidateSchemaFiles` 记录,并在考试前和保存的结果测试时相匹配。

测试将构建没有网络的TypeScript,创建npm档案,并构建Python wheel。两者 `artifacts/sdk-distribution-*` 安装到内部的新目录,执行相同的CLI测试,成功时处理系统版本和两分配物的SHA-256长度 `verification.json` 去记录。配件和验证目录将被Git控制之外。在可以获取信息的环境中,`verification.json` 是的 `sourceCheckout` 在检查开始和结束时记录头和工作树的状态。这是两个点观测,结果的同一性仍在黑客中确认。

分布测试对已安装的npm和wheel进行同样的OSTF Tools测试。包括后续剪辑的延伸依赖冲突中拒绝一次性编辑,可以随时重新阅读原始OSTFP的情况。结果是 `installedToolsEditingTests` 要记录。现有匿名Scale测试模块和最小主机 `OSTF_VST3_FIXTURE` 和 `OSTF_VST3_PROBE` 指定到,从主机创建代码中获取的VST3提议也确定了SDK的候选OSTFP参考主机,并比较了两者的Score byte、竞争拒绝和Undo之后的原件。

如果您将所产生的试用方案的位置和Ajv 2020模块添加为结尾的两个论点,则使用分布式版本进行试用测试。如果使用正常的pip,则在第三个论点中指定空字母。显示安装时间,Python在隔离模式下运行。在此测试中,除了SDK的Portable DSP跟踪替换、平行重送和改进竞赛之外,还将通过Converter进行转换评论文档提取和Generation历史转换和旧ZIP恢复。结果是 `installedDraftSchemaAndSdkChecks` 要记录。输入图为测试目录。 `draft-schemas/` 把它复制出来,复制出来。 `schema-audit.json` 要创造。配送SDK的兼容性测试也使用相同的副本,`verification.json` 是的 `draftSchemaCatalog` 在目录中记录SHA-256和工作主。

`ostf-validate --auto FILE.ostfp` 固定OSTFP 1.4.0 和候选人 2.0.0 由 Manifest 分辨。作为候选人认定的包装版本和参考版不一致 `--candidate` 相同的诊断。该计划Manifest `format-detection` 接下来,我会向外报告。单一的Score `ostf-validate --auto-core FILE.ostf` 使用。Core 5.4.0 和候选人 6.0.0 在 JSON 文本声明中分辨。[如何阅读和执行Validator诊断](../examples/sdk/validator-diagnostics.ja.md)也参见。

`node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY` 您可以将保存的npm、wheel 图表目录和图表中记录的图表文件大小和 SHA-256 重新连接。这是确认分配物的身份操作,SDK的操作测试是单独进行的。

如果经过结构测试,则对单一Core和OSTFP中的Score进行 take-groups 测试。诊断的关键词包含 Take Group 的诊断代码,memberPath 则包含OSTFP 中的 Score Pass。在单一Core中, memberPath 是 null。

候选人OSTFP的主持人名单 `ostf-validate --candidate-inventory FILE.ostfp` 可以得到的。除了常见的候选人测试之外,只有在成功时 `inventory` 返回资产、文件及历史等列表。

对音频模型进行测试。 `ostf-validate --audio-model --auto FILE.ostfp` 使用。确定固定 5.4 和 6.0 候选人,并将产品文件中的诊断和预先缺陷保留测试的 Render 输入到 JSON。如果有诊断,则返回终端代码1。论文版Manifest等自动识别的对象 `format-detection` 在阶段 `SDK.UNSUPPORTED_FORMAT` 返回。

准备好分散会议开始Visit和路径查看 `ostf-validate --prepared-session-route --auto FILE.ostfp` 使用。JSON的 `preparedSessionRoute` 计划、Visit ID、启动附件、全区域返回,如果没有目标会议 `null` 返回。虚假的Snapshot返回结尾代码1和诊断。

如果你想设定一个有限的计划 `ostf-validate --performance-plan PLAN_ID --auto-core FILE.ostf` 又是 `ostf-validate --performance-plan PLAN_ID --auto FILE.ostfp` 使用。成功之时 `performancePlan` 返回Visit顺序、播放区和Track Part。未解決的計劃,區域不整合,無效的部分替代返回終端代碼1和JSON診斷。

<a id="ostfpのlite変換"></a>
### OSTFP的Lite转换

`ostf-convert collapse-package-lite FILE.ostfp OUTPUT` 检查是否可以严格将固定OSTFP 1.4.0 转换为 Lite 1.0.0,并以 JSON 返回标准输出结果。在默认情况下,保持项目ID。拉普特的具体和确认方法和执行例子 [小型开发人员的样本](../examples/sdk/lite-expansion.md) 参见。

<a id="ostfp保持原本の出力"></a>
### OSTFP 保持原始输出

ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT 将验证的原件写入新的文件中。成功时,原来的SHA-256和工作经理在JSON上报告。输入和扩展限制与Validator共通。出力先的父母指南需要支持硬链接。写到现有输出源的内容是错误的。从源源中,在 Node 24 检查命令中指定 --validator 而不是 --converter extract-original FILE.ostfp SOURCE_ID OUTPUT。

```text
ostf-convert extract-migration-review FILE.ostfp MEMBER_PATH OUTPUT
```

`plan-migration` 在评论中指定报告的文件的路径。兩個 CLI 都會寫出所選擇的 1 文件的原始字母,並以 JSON 返回診斷代碼和原始 ZIP 文件的識別符。例如,未知的附件。 `draft-companion-unsupported`需要不透明的文件。 `required-opaque-document` 又回来。以前的ZIP仍然保持着。外部路径是错误的,现有输出文件不会上写。


如果你想避免随意补充历史,`plan-migration` 和 `migrate-draft` 兩者之間 `--archive-optional-supplement MEMBER_PATH` 要指定。路径与Manifest完全一致。成功的JSON `archiveOptionalSupplementPath` 选择的路线就进来了。必须提交的文件是错误的。

例如,转型计划。 `extras/unknown.json` 如果您报告任何未符合的补充文件,您可以按照下列顺序明确退出并从6.0候选人恢复固定5.4原件。请将输入名称和会员通道替换为实际值,并指定未使用的输出点。

```text
ostf-convert plan-migration original.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-draft original.ostfp draft.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-candidate draft.ostfp candidate.ostfp
ostf-convert restore-candidate-source candidate.ostfp restored-original.ostfp
```

`candidate.ostfp` 然后将补充文件从活跃的会员中删除,并将包括补充文件在内的原始ZIP保存到转移历史。最后的命令返回。 `identity` 是的,`original.ostfp` SHA-256 和 班长 相匹配。

`ostf-convert restore-source DRAFT.ostfp OUTPUT` 将提交在 ZIP 草案中记录的转移元。如果候选人直接从OSTFP恢复 `ostf-convert restore-candidate-source CANDIDATE.ostfp OUTPUT` 使用它。成功时的 JSON 包含 historyId 和元 ZIP 的身份。使用与其他转换器操作相同的输入上限和独家输出。从 TypeScript 来源指定 --converter restore-source DRAFT.ostfp OUTPUT。

ostf-convert plan-migration FILE.ostfp 以 JSON 返回转移元的识别、目标版本、可转移和诊断。ostf-convert migrate-draft FILE.ostfp OUTPUT 只在可移动的情况下输出试用 ZIP 并添加输出识别器。兩個命令 `--archive-reproducibility PATH` 又是 `--archive-generation PATH` 指定时,将其所属的文件与前 ZIP 保持在历史上。例如,固定例12。 `ostf-convert migrate-draft 12-generation-candidate.ostfp migrated.ostfp --archive-generation generation.json` 可以移动。出力 `archiveGenerationPath` 要记录选择的路径,`restore-source` 可以恢复以前的ZIP。既存的输出不写。计划的终端代码是可用的0、不可用的1、论点形式的错误2。

如果特殊轨道的参考或ID不一致,`blockers` 為 `special-track-references-unverified`是Score的成员,`/specialTracks`SDK诊断。ID冲突的诊断文表显示对方声明点。

在 plan-migration 和 migrate-draft 中指定 --reissue-audio-renders 时,在现有 SDK 的限制条件下重新发布音频流录。返回 JSON 的 reissueAudioRenders 的指定值。使用已存储的输出,不再进行雷达。`--archive-reproducibility` 是的 `--archive-generation` 可以结合,重复指定将成为论点错误。

保存 5.4 OSTFP 包含 Render `draft-production-review-required` 如果出现,您可以从计划中显示的路径中提取Production原件。下一个例子是目的路线。 `production.json` 是的,如果。如果重新发行指定的过渡计划成功,将向未使用的输出站提交草案和候选人。如果您需要评论,如指定后未知的Production主机扩展等,则将保留对目的行程和原件,并保留转移。保留状态 `migrate-draft` 打电话时,不会产生输出,而会为标准输出的JSON `eligible: false` 和 `blockers` 返回并以终止代码1结束。

```text
ostf-convert plan-migration original.ostfp
ostf-convert extract-migration-review original.ostfp production.json production-review.json
ostf-convert plan-migration original.ostfp --reissue-audio-renders
ostf-convert migrate-draft original.ostfp draft.ostfp --reissue-audio-renders
ostf-convert verify-render-migrations draft.ostfp
ostf-convert migrate-candidate draft.ostfp candidate.ostfp --reissue-audio-renders
ostf-convert verify-candidate-render candidate.ostfp HISTORY_ID
```

`HISTORY_ID` 被记录在候选人的生产文件中重新发布的Render `org.ostf.render-candidate-migration` 扩展 `data.sourceHistoryId` 要替换。抽出结果 `sourceIdentity` 和 `identity` 您可以将原始 ZIP 和提取文件相结合。验证的目的是使用存储的输出的转变重复。

ostf-convert verify-render-migrations DRAFT.ostfp 将转移源的 Render 记录结合起来,并将旧的 Render ID 和历史的 ZIP 和输出字符的 ID 返回 JSON。是否有 verified、invalid 或 absent 的状态?终端代码是 verified 时0 ,invalid 时1。输出文件不会创建。

如果在 verify-render-migrations 中阅读输入后,SDK 包装测试失败,则将返回 JSON 的状态不良和诊断。无法识别位置的 SDK 错误的 documentPath 和 pointer 是 null。

ostf-convert trace-render DRAFT.ostfp RENDER_ID [--max-hops N] 显示存储的 Render 历史。默认16段、历史ZIP积累64 MiB、扩展积累256 MiB,每个ZIP都适用正常上限。到达固定版本后,基线和终端代码0、未连接或途中终端将返回 unlinked 或 incomplete 和终端代码1.论点形式的错误是2。

ostf-convert restore-snapshot DRAFT.ostfp HISTORY_ID OUTPUT 将指定试用版的历史项目以完整的字符输出。成功时,将历史ID和身份返回JSON。若要移除固定 5.4.0 的转换器,则使用 restore-source。
单一Core的候选人转换为TypeScript `migrateDraftCoreToCandidate` 或者是Python。 `migrate_draft_core_to_candidate` 使用。输入可在 5.4 投影并以完整工作重复。 `6.0.0-draft.1` 核心的。兩個操作都返回原件、候選出力和兩個識別符。
在CLI的分配考试中 `ostf-validate --candidate FILE.ostfp` 将报告与候选文件的识别符相匹配,并确认是否将固定 5.4 OSTFP 交付给候选模式。
提交OSTFP的候选人版 `ostf-convert migrate-candidate DRAFT.ostfp OUTPUT` 使用。保留Render 重新发布时,最终 `--reissue-audio-renders` 要指定。在成功时,输入和输出的字符识别器和输出的Manifest Score版本将返回JSON。如果有现有功率 `CLI.OUTPUT_EXISTS` 返回。
在单一的OSTF版本中,`ostf-convert set-candidate-core-title CANDIDATE.ostf "New title" OUTPUT.ostf` 可以改变歌曲名称。返回 JSON 输入和输出的 SHA-256 位长。已有文件的上传被拒绝在终止代码1中。在 OSTFP 中包含的Score `set-candidate-score-title CANDIDATE.ostfp TITLE OUTPUT` 我用它。

添加或更换OSTFP副标题的候选人 `ostf-convert set-candidate-score-subtitle CANDIDATE.ostfp "Subtitle" OUTPUT.ostfp`为了删除 `ostf-convert remove-candidate-score-subtitle CANDIDATE.ostfp OUTPUT.ostfp` 使用。兩個操作都會以 JSON 返回输入和出口識別子和重新連結的文書之路,並且既存的檔案不會上寫。

如果您指定已存储的 OSTFP 曲名或副标题值,则输出将保存原始 ZIP 的完整字符。此时,JSON的输入和输出识别器是相同的。`rebound` 将成为空序列。未提名的候选人将被删除 `SDK.UNSUPPORTED_FORMAT` 返回。

单个候选人OSTF 可以使用以下命令,无论是 TypeScript 还是 Python 版本。返回 JSON 答案输入和输出的 SHA-256 位长,并拒绝以终端代码 1 在现有文件上写。

```sh
ostf-convert set-candidate-core-subtitle CANDIDATE.ostf "補足" WITH_SUBTITLE.ostf
ostf-convert remove-candidate-core-subtitle WITH_SUBTITLE.ostf WITHOUT_SUBTITLE.ostf
```

若要更改OSTFP的Manifest标题,请使用TypeScript。 `replaceCandidatePackageTitleAndReissueEvidence` 或者是Python。 `replace_candidate_package_title_and_reissue_evidence` 使用。输入ZIP、下载上限、新标题、现有证据角色,每个新ID、证据文件都交付了字体上限。返回值 `output` 经过重新测试的ZIP`reissued` 您可以获得旧证据的完整工作和新的身份信息。Score 或 Prepared Distributed Session 和 Asset 保持原始比特。 [TypeScript 和 Python 的存储例子](../examples/sdk/candidate-manifest-evidence.ja.md)

在 CLI 中保存下列命令。没有证据的作用。 `-` 把它交给。如果输出已经存在,则拒绝。JSON 报告包含重新发布的角色和旧 ID、新 ID 和新字符识别信息。旧证据将留在输入文件中。如果需要的话,请使用报告的会员护照,从输入文件 `extract-candidate-evidence` 然后拿出。

```text
ostf-convert reissue-candidate-package-title INPUT.ostfp "New title" generation-v2 claim-v2 OUTPUT.ostfp
```

保存Render的候选人转移从历史上查看 `ostf-convert verify-candidate-render CANDIDATE.ostfp HISTORY_ID` 使用。從歷史重新發行,如果整個 ZIP 相一致,請將入門歷史和候選出力識別符。 `status: "verified"` 返回JSON。如果不一致 `status: "invalid"`结构化诊断,终止代码1返回。

从候选人OSTFP转换的 5.4 保存 Render 可以指定并验证原来的候选人 ZIP。在嵌入式证据的例子中,我们将与投影时相同地指定证据工作限制。

```console
ostf-convert verify-candidate-render-projection BASELINE.ostfp CANDIDATE.ostfp --max-archived-evidence-bytes 65536
```

JSON的 `verified` 序列包含原始和后转换的Render ID、ZIP ID、Production 文档通道。检查所有宣布的投影后,终止代码0、如果有诊断或没有投影声明,则返回终止代码1。如果你准备好安排会议 `--prepared-session FILE.json` 可以使用。
分布测试将同一输入,包括保存Render和嵌入证据,交付给两个转换器,并确认转换为候选版本,从历史上ZIP重复,后编辑的ZIP拒绝。结果是 `verification.json` 是的 `installedCandidateRenderCliChecks` 要记录。
单一草案OSTF转换为候选Core `ostf-convert migrate-candidate-core DRAFT.ostf OUTPUT` 使用。相应的输入可以通过投影和重新转移到固定 5.4 重复原始草案字符。成功时,将原始和输出的字符识别器和输出的Score版本返回JSON。
候选人 ZIP 自己保存并添加到存档中,`ostf-convert append-candidate-snapshot CANDIDATE.ostfp HISTORY_ID MEMBER_PATH OUTPUT` 使用。新历史 ID 和 ZIP 中的通道(例如) `history/checkpoint.ostfp`要指定。如果有入口的证据 `ostf-convert append-candidate-snapshot-with-evidence CANDIDATE.ostfp HISTORY_ID MEMBER_PATH GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT` 使用。现有证据的角色新ID,不存在的角色 `-` 要指定。报告包含历史ID、旧证据和新证据的ID以及重新发布的字符的识别信息。若要在候选人版本中存储的历史ZIP,`ostf-convert restore-candidate-snapshot CANDIDATE.ostfp HISTORY_ID OUTPUT` 使用。检查历史的候选版本和完整的字符,并保存在独立的ZIP上限内重新阅读的结果。如果有能量,则拒绝。

候选人将OSTFP的现状预测到固定 5.4 `ostf-convert project-candidate CANDIDATE.ostfp OUTPUT` 使用。成功时,将输出的Manifest版、Score版、Bit ID 和丢失的历史 ID 返回 JSON。入口有存入证据 `--max-archived-evidence-bytes N` 指定时,将从 5.4 输出中错过的证据的路径、角色和标识符也返回。全部证据从候选人原件 `ostf-convert extract-candidate-evidence CANDIDATE.ostfp MEMBER_PATH OUTPUT` 可以拿出来。答案范围请参见API参考。
如果您将准备好的会议投影到固定0.7 `project-candidate` 為 `--prepared-session FILE.json` 要指定。JSON的 `participants` 正确的整数。 `maxDocumentBytes` 要指定。成功报告 `preparedSession` 顯示 0.7 snapshots 的識別符和原始 Visit 和座標 `anchor` 包括在其中。

`ostf-validate --audio-take-groups --auto FILE.ostfp` 确定固定OSTFP 1.4.0 和候选OSTFP 2.0.0,并检查保存时的Comp选择和Visit指定。诊断包括Production的会员护照、JSON Pointer和对象ID。终端代码是 0 没有诊断,1 是诊断或阅读和格式错误,2 是论点或文件输入错误。

<a id="managed-project-sync"></a>
### 管理项目同步

Python 开发预览 [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) 显示项目会议、项目查看和订阅,以更新范围背景和一个模拟倒置/重置级别。 [安装了主机和 JS 重放](../examples/sdk/tools-editing/README.md#managed-project-sync). 持久性和独立性 DAWs 继续分开。

<a id="stored-project-sync"></a>
### 存储的工程同步

Python 开发预览 [StoredProjectSession](python/README.md#stored-project-sync-preview) 将有条件的 SQLite 保存和确认的重新装入到项目会议 。 [两次连接和失联反应](../examples/sdk/tools-editing/README.md#stored-project-sync). ▁没有自动合并,处理未保存编辑的崩溃恢复或独立的 DAW 验证.
