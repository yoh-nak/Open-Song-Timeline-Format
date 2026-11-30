<a id="schema-and-documentation-development-contract"></a>
# 模式与文档的维护

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SCHEMA_AND_DOCUMENTATION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SCHEMA_AND_DOCUMENTATION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SCHEMA_AND_DOCUMENTATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](SCHEMA_AND_DOCUMENTATION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../SCHEMA_AND_DOCUMENTATION.md)



<a id="preserve-the-exact-baseline"></a>
## 保持准确的基线

5.4 档案包含 44 个图表,其中 19 个是当前参考集。 `baseline.lock.json` 打开真实的文件。其标识和声明组合仍然是执行 5.4 的权威。决议 D6-101 采用 6.0 版的标识符。

<a id="sdk-api-declarations"></a>
## SDK API 声明

 [公共 API 指数](../sdk/PUBLIC_API_INDEX.md) 链接每个根 TypeScript 出口,SQLite 子路和每个 Python `__all__` 进入其声明。要更新,运行 `node tools/check_public_api_index.mjs PATH_TO_TYPESCRIPT_JS PYTHON --write` 与存储库的粘贴 TypeScript 编译器。执行命令 无 `--write` 与发布的指数与来源进行比较。 [手术研讨会和例子](../sdk/API_REFERENCE.md)

<a id="offline-field-reference"></a>
## 非线域参考

完整的源版,运行 `python tools/package_source.py --edition` 在 Git Checkout 中。ZIP 包含规格、 SDK 来源、 API 指南、示例、测试、许可通知和 5.4 个从一个组合中编写的档案。开放 `FILE_INDEX.md` 在提取的目录中。跑步 `python tools/bootstrap_baseline.py` 在这里可以阅读原始 5.4 手册和示例的链接。

从存储库根中,使用 Python 3.11+ 和 Node.js 22+ 运行下列命令。使用新的输出目录。

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs ostf-edition --candidate-public-layout
```

打开 `ostf-edition/reference/index.html` 在一个浏览器中。选择一个图表,然后搜索一个字段名称或一个 JSON 指标。例如,打开 OSTFP 宣言并找到 `/$defs/score/properties/version` 看到 Score 版本的限制。跟随A `$ref` 请点击此链接,阅读参考定义在线。父母对象列出他们所需的字段。条件分支有自己的输入。该目录以字节长度和SHA-256识别每个页面。该版本包含 5.4 版的家庭遗产档案,以其原始格式。

如果用日本语,就打开相同的指标。選擇對象計劃,對象限制,父母 `required`请点击条件,参见前方。时钟、单位、参考的所有者和转变的意义[標準本文](../spec/6.0/SPECIFICATION.md)我可以检查一下。

采用的主规格是 `reference/ostf-5.4.0/docs/SPECIFICATION.md`其完整手册包含以前通过的规范机构。日本手册是实施指南。示例描述合同;它们不能超越其规范时间、所有权、范围或国家规则。

<a id="when-selecting-a-60-change"></a>
## 选择 6.0 变更时

记录准确的 5.4 规则,动机输入和意图的差异 `spec/6.0/DECISIONS.md`是的确定是否变更是澄清、可选扩展、错误纠正或不兼容的代表性变更。指定本地家庭版本只有在这个区别是明确的后。不要将假设的图表URL作为工作记录发布。

对于通过的变更,更新了规范规则、相关结构限制、跨文档语法、SDK行为、转换/损失描述、能力要求和例子。保持算法或所需的证据,以使音频不同于仅描述它们的表现。

<a id="offline-resolution"></a>
## 离线决议

通过一个明确的版本到本地文件登记簿进行实施图表。计划 `$id` 和 `$ref` 线条是身份;它们不是权限来征收网络资源。保留基 URI 和分裂分辨率,避免用空的接受方案取代未知参考。解决只有可用的粘贴输入或返回明确的诊断。

双重 JSON 密钥、无限值、数字界限、合理时间和比特对值身份需要明确的 SDK 处理。JSON Schema 验证涵盖结构限制;包装关闭、参考目标、手表、保护的变化和新鲜度需要对性检查。一个完整的验证器不应意味着未实施的性别检查的成功。

<a id="generating-references"></a>
## 创建参考

基线提供 `tools/build_reference.py` 和 `tools/build_manual.py`是的他们针对该发布的文件和部分地图。阅读它们,然后调整它们的逻辑。在新目录中运行旧发电机并不是6.0参考转换;不要过写固定参考树或更改历史文本以匹配当前实施。

新发电机应采取明确的当前家庭记录和文档地图,产生稳定的轴承,将每个公共定义/领域/限制链接到一个来源,并将规范源文本与所产生的总结分开。生成文件计算了声明的覆盖,不准确性或运行时间能力。品牌以其输入身份产生产量,并从这些输入中恢复。

<a id="documentation-layers"></a>
## 文档层

| 层级 | 职责 |
|---|---|
| 规范规格 | 准确可观察的含义、时钟、所有权、失败和兼容性 |
| 结构性参考 | 完整的定义、字段、限制和参考选定的图表版本 |
| SDK API 参考 | 现行实施的公共API、输入/输出/错误和版本范围 |
| 日本语 / 英语手册 | 任务、整合路径、例子、限制和移民解释 |
| 示例 | 作者输入/输出设置和单独识别的实际执行输出 |
| 证据 / 状态 | 什么是运行,准确的环境,结果和未测试范围 |

第一個有用的 API 引用應該記錄實際小 SDK 表面。不要创建所有 17 个概念 SDK 操作的页面。添加详细的 API 文档与每个实际实施。

<a id="source-licensing"></a>
## 来源许可

當地固定基線仍在其附加許可之下。链接到外部标准和官方工具链文档;不要将整个外部手册复制到该存储库中。新规格预测和新代码跟踪 `LICENSE-POLICY.md`.

<a id="comprehensive-inherited-materials"></a>
## 丰富的继承材料

當地基線準備後,粘落的解放提供了 [完整的参数参考](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PARAMETER_REFERENCE.md)但是,The [完整集成手册](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.md)但是,The [日本手册](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.ja.md),以及 [样品指南](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md) 与其 [机器可读的目录](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLE_CATALOG.json)是的保留这些作为继承的 5.4 参考。跟踪 6.0 登记和决策日志中的草案变更,并将新使用示例放在项目所属的示例树中。更新参考、手册和示例,当规则或支持的操作发生变化时。

<a id="github-reader-editions"></a>
## GitHub 多语阅读版

总览、API 参考和文档目录提供英语、日语、西班牙语及简体中文。已发布的规范和发布验证记录以原件为准。各版保留代码块、公开标识符、文件名及诊断码的原始拼写。

按语言编辑总览图和 API 首页。对于派生页面，在 `tools/reader_text.json` 更新已核对的表达，并在 `tools/reader_catalog/` 更新相应译文。运行 `python tools/render_reader_editions.py collect tools/reader_catalog --pending artifacts/reader-pending.json` 列出未翻译片段，运行 `python tools/render_reader_editions.py write tools/reader_catalog` 生成页面，用 `python tools/render_reader_editions.py check tools/reader_catalog` 检查是否过期，再用 `python tools/check_reader_editions.py` 核对导航、代码和 API 条目。SDK 变更时先重新生成公开 API 索引。

总览、各 API 的使用场景和结果以及规范入口正文经单独翻译。较长的参考和历史资料初稿使用 M2M100 418M 的 CTranslate2 转换版本 `michaelfeil/ct2fast-m2m100_418M`，修订号为 `06bd83294674f3737eb929e501aa5beafaa229d8`。使用仓库内的词典和 Python 即可离线生成阅读版。接受译文变更前，请核对原文中的数值、音乐术语和规范要求。
