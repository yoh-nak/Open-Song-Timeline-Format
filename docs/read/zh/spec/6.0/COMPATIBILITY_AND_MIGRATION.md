<a id="ostf-60-互換性移行の開発方針"></a>
# 兼容与迁移

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](COMPATIBILITY_AND_MIGRATION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)



**状态** 工作德拉夫特。试验转移和验证范围 [原生转型合同](NATIVE_MIGRATION_DRAFT.md) 和 [试用方案和 5.4 继承情况](DRAFT_SCHEMA_BUNDLE.md) 参见。

<a id="単体liteの拡張子developで採用した改訂"></a>
## 独立 Lite 文件扩展名（develop 分支修订）

OSTF 5.4.0 的发行样例名为 `01-song.ostfl.json`。Lite 阅读器必须继续接受这种旧命名。对于名为 `song.ostf.json` 的文件，如果内容确实是受支持的 Lite 歌曲，也可以读取。三种名称都须检查格式标识、版本和歌曲结构。

要采用新扩展名，只需重命名独立 Lite 文件，无需重新序列化。字节、SHA-256 和展开规则均相同。如有路径引用，请相应更新。打开已有文件时应保留原名，除非用户要求重命名或另存副本。

[D6-112](SPECIFICATION.md#lite-filename)

<a id="portable-dspの生出力を比較する条件"></a>
## Portable DSP 的生產能力比較條件

比较从固定版 1.0.0 迁移到候选版 1.1.0 的图的渲染结果时，须确认图、初始状态、输入流、采样率、通道宽度和尾音请求一致。按处理时钟的帧序记录原始输出，按各图声明的补偿量定位。若因数值错误停止，记录已完成的帧数和失败位置。在实现声明中列出支持的原语和连接。沿用既有的运算顺序、重置、信号宽度和浮点规则，迁移无需新增模式。[固定可携带 DSP 标准](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PORTABLE_DSP.md)

<a id="固定版の再現性記録を持ち越す場合"></a>
## 如果您将固定版本的重复性记录转移到

在固定Reproducibility 1.0.0 中进行的比较对象是指定的准确资产和收集器。保存的预期值和此时进行的观测,将另一个ID添加到比较时的环境、目标工作和结果中。在提名版作为历史记录时,可以继续参见在原入中进行的观察。对新状态的要求需要对该状态进行另一种评估。[固定版本的比较和观察规则](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/REPRODUCIBILITY.md)

<a id="musical-expressionのsource-tickの継承"></a>
## 音乐表达的Source Tick的继承

在候选人Expression 1.1.0 中,当您将固定版本 1.0.0 的相同尺寸、单位和点列转移时,您将从相同的 Source Tick 获得相同的列值。目标范围包括开始票,除终端票外。终端点可用于前手线形补充,如果终端点在终端前面,则在范围内保持其值。范围之外没有价值。此操作的输入与Score相关的列和其词汇定义,不需要参见作者保存报告。目的地属性和竞争的解决,按照Interpretation的另一个程序。继承现有图表、保存工作和解释报告的含义。[固定规则的第3至9节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/MUSICAL_EXPRESSION.md)

在候选人表达中,计算的建议和作者保存的预期值保持独立。用来提议笔记的解释、贡献的雷恩和竞争原因可以用固定版本的报告表达。保存新计算报告的主机将其连接到运行时的Score Express,并将同一ID的保存报告不上写,并将新ID分配。在应用到笔记时,重新检查当前输入、保护范围和强制条件。[解释报告和招聘继承人](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/MUSICAL_EXPRESSION.md)

<a id="implementation-profileの版と機能の照合"></a>
## Implementation Profile 的版本和功能相匹配

当实施与6.0候选人和固定版本相结合时,在Implementation Profile 1.0.0的每个声明中写下实际操作的家庭和版本。在将固定Lite 部署到 Core 5.4.0 然后以另一个操作转移到候选版本的主机,Lite 转换声明仅限于固定版本的 I/O。接收者将参考相同的报价所引用的转换方向、限制和依据。这种处理可以使用固定版本的图表和现有文件。[继承人的规则](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)

主持人在一个报价中,每个要求的模块合同版、操作、文件系列、文档版、功能、上限和依赖关系。固定Lite的完整转换合同包括扩展和缩短的两方向。如果无法判断有限的索赔的限制,或者如果无法解释名称空间功能的含义,则将被视为未解决。参考SDK按声明顺序评估,首先返回符合所有条件的报价的ID和评估过程。这是参考实施中的优先事项,主机可以明确地评估和评估个别的报价。

<a id="現在検証できるostfpの経路"></a>
## 目前可以查看OSTFP的路径

5.4 从父母提取音乐幻灯片时,参考SDK会识别生成和播放性文件和交换信息,除了专属于它们的资产。如果音乐文档和历史记录的两者都参见相同的资产 ID,则将留下音乐文档侧的束缚和完整的资产字符。在生產要求中記錄的過去入口保留給父母。新的Snapshot的识别器将计算为这一次获得的ZIP的完整比特。未能确定不符合的文件或扩展依赖,此投影将保留。[继承包装规则](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md#42-musical-snapshot)

在固定版本编辑开始时,主持人可以识别已准备的音乐幻灯片的所有成员。参考SDK 是相同的规则,创建背景的世代,确认相应的音乐文档和资产的属性。如果收到的目录包含生成、重复性文件或交换信息,请重新黑客目录。 `musical-snapshot` 说实话,检查就失败了。[固定版本的音乐Snapshot](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md#42-musical-snapshot)

将固定版本的项目转移到Efficient Exchange 1.0.0。 `full-project` 在Manifest 1.4.0 和所有会员可以交付。Score、Expression、DSP、Asset、生成史、重复性记录和任何未知文档的每个字符串保持,并将实际的Manifest与目录中的显示值相匹配。如果剩下外部资产声明,则无法创建关闭的目录。参考SDK保留依赖于必需未知文件的解释。编辑交易确认除了历史之外的音乐依赖 `musical-snapshot` 你需要的。将原始 ZIP 引用的生成记录继续使用整个 ZIP 标识符。[固定规则第3、4节](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EFFICIENT_EXCHANGE.md)

| 目的 | 入力 出力 | 答案条件与结果 |
|---|---|---|
| 转向草案 | Manifest 1.4.0 / Score 5.4.0 → 2.0.0-draft.1 / 6.0.0-draft.1 | 更新相应的文件和附件,并将原始 5.4 ZIP 存储在历史上。如果有未知的必备文件,则保留转移。 |
| 转向候选人 |点数 6.0.0| 重新连接相关的活跃文件。现有资产的存储和存储。附加条款请参见转会协议草案。 |
| 将当前编辑推向 5.4 |得分 5.4.0| 转换与当前Score相匹配的依赖文件。以结果报告未包含的历史ID。 |
| 恢复转移元 | 草案或候选人OSTFP → 历史中的前 ZIP | 将宣布的 5.4 转换元与独立的上限相匹配,并返回原始 ZIP 的完整字符。 |

例如,如果候选人更改曲名,则 5.4 投影将包含编辑后曲名,而从历史回复时将返回转换前曲名。单一的OSTF [单一核心投影条件](NATIVE_MIGRATION_DRAFT.md#単体coreの54への逆投影) 参见。

使用固定 Portable DSP 例04 比较这些结果 [运行样品](../../../../../examples/sdk/candidate_migration_roundtrip.mjs) 他们准备好了。建造 SDK 后,在存储库的路线上运行。

```text
node examples/sdk/candidate_migration_roundtrip.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp
```

<a id="1-互換性を分けて扱う"></a>
## 1、与“兼容性”分配。

| 类型 | 意义 | 不像同一事物那样待事。 |
|---|---|---|
| 认识 | 可以识别版本的类型。 | 所有内容的理解和编辑 |
| 阅读入 | 可以正确地解释所宣布的范围。 | 音频播放、歌曲合成、全功能编辑 |
| 保持 | 无法失去旧数据或未知信息。 | 以原始的方式了解这些信息。 |
| 转换 | 正確的出發形式與到達形式之間的表現轉移 | 永远是无损的 |
| 再生、处理 | 使用真正的依赖发动机来产生结果。 | 与发动机相匹配的波形。 |
| 返回 | 输出指定的范围,并说明回归时的性质。 | 所有工作、意义、外观、声音都相匹配。 |

第一次 SDK 所可接受和宣布的范围仅限于实施的操作和对象。这个启动器本身不会宣布完成所有旧版本的SDK。

<a id="2-基準となる既存の-family-組み合わせ"></a>
## 二、现有家庭组合的标准

下面是 5.4 的。 `PACKAGE_AND_MIGRATION.md` 相继的组合。6.0 新组合的猜测并不添加。

| Score | 制作 | 分布式 | 原生音乐 |
|---|---|---|---|
| 4.3.0 | 0.2.0 | `OSTF-Distributed-Session-0.2` / 0.2 | 没有 |
| 5.0.0 | 0.3.0 | `OSTF-Distributed-Session-0.3` / 0.3 | 没有 |
| 5.1.0 | 0.4.0 | `OSTF-Distributed-Session-0.4` / 0.4 | 没有 |
| 5.2.0 | 0.5.0 | `OSTF-Distributed-Session-0.5` / 0.5 | 没有 |
| 5.3.0 | 0.6.0 | `OSTF-Distributed-Session-0.6` / 0.6 | 1.0.0 |
| 5.4.0 | 0.7.0 | `OSTF-Distributed-Session-0.7` / 0.7 | 1.1.0 |

Manifest 1.4 保留了表中所示的组合。Companion 是随意的,不需要创建全部。新版Expression、DSP 和 Reproducibility 的原始文件仅限于 5.4 组合。旧的个人资料具有类似的名称,并不是一个好理由与任何核心相结合。

4.4、4.1 或 4.2 等答案添加时,**准确的版本**解决原始、输入和转换规则。4.3 Schema 只存在,不声明它符合 4.x 整体。如果您使用标准ZIP中的旧手册或插件档案,则将记录实际采用的版本和来源。

<a id="54の各系列を60候補と併用する場合"></a>
### 5.4 各系列与 6.0 候选人相结合时

固定Efficient Exchange 1.0.0 的提议将同一项目的完整固定 5.4 音乐截图连接到更改之前后目录。每个文件的许可和保护由 JSON Pointer 通过该文件解决,资产需要单独的变更声明。添加错误时,接收者将获得相同的SHA-256位长的目录。如果食谱是空的,可以通过完整的资产转移重建。在从候选项目使用这个路径时,先检查可以用固定 5.4 投影表达的范围。基于固定分配。 `docs/EFFICIENT_EXCHANGE.md` 和 `docs/SDK_CONTRACT.md` §3。[提出建议的例子](../../../../../examples/sdk/score-proposal-intent.json)

Efficient Exchange 1.0.0 中的 `blobRequest` 和 `blobChunk` 它不依赖于传输的文件的OSTF版本。接收者要求的是对完整资产的SHA-256 位长的半开班区。主持人确认和解决与客户共享范围,SDK 只应对要求区域,以满足允许的全职任务的识别。空的资产使用0、长度0。答案包括完整的资产的识别,区域,实际区域SHA-256,Base64表达,请求信息的参考。基于固定版本 `SDK_CONTRACT.md` 第3章`EFFICIENT_EXCHANGE.md` §6。

候选人Expression 1.1.0 是固定版本的解释报告和 `evidenceResourceIds` 把它拿走。`implementation-report` 发行人将执行的解释和证据与原始输入联系起来。在转移到另一个分数后,保持原始,以便您可以参见旧报告。要记录对新输入的执行结果,请在该输入中进行解释。

候选人可携带的 DSP 1.1.0 将固定版本转换为音源 `relationship`（`unassessed` 又是 `approximation`)和 `basis`（`author-declaration` 又是 `authored-fixture`)可以记录。这些代表作者的联系,播放的区域遵循生产的选择。测试的音频比较记录在Reproducibility文件中。SDK 未限量转换的声明也可以在同包文件获取 API 中保存原件。

左版代表了固定 5.4.0 分布式系列版本。候选字段的“固定版本”表示使用该版本作为独立输入或交换协议。嵌入式定义显示定义原版,同伴在右侧处理中获取的文档版本。各操作的实施范围 [SDK 相应表](../../../../../sdk/SCOPE.json)候选人斯基马的文件名 [合适性和版管理](CONFORMANCE_AND_VERSIONING.md) 参见。

| 系列密钥 | 5.4 版本 | 候选人使用的版本 | 保存和交换。 |
|---|---|---|---|
| `core` | 5.4.0 | 6.0.0 | 转换得分,保持稳定ID和时间位置。 |
| `manifest` | 1.4.0 | 2.0.0 | 将 Score 文档、资产的参考和黑客结合起来,并将原件存储在历史上。 |
| `production` | 0.7.0 | 0.8.0 | 更新相应的会议的Score参考。包含未处理的扩展的转移保留。 |
| `distributed` | 0.7 | 0.8 | 保持参与者、权限和承诺的弗雷斯活动。可選擇為準備狀態的輕量格式0.1.0。 |
| `plugin-context` | 1.4.0 | 固定版 | 作为一个独立的插件Context。编辑仅限于主持人允许的操作。 |
| `common` | 1.0.0 | 1.0.0 | 继承其他方案所引用的共同定义。 |
| `musical-model` | 1.0.0 | 1.0.0 | 继承音乐模型的定义与笔记的所有权关系。 |
| `notation` | 1.0.0 | 1.0.0 | 在 Score 中继承记录信息和音乐项目的参考。 |
| `interchange` | 1.0.0 | 1.0.0 | 继承 I/O 报告和存储的原资产的束缚。 |
| `audio-model` | 1.0.0 | 1.0.0 | 加入生产,应用候选人的编辑计划和STFT的额外限制。 |
| `special-tracks` | 1.0.0 | 1.0.0 | Score 中的 lyrics、歌曲、科拉斯等将与合法所有者联系起来。 |
| `generative-music` | 1.1.0 | 1.2.0 | 描述新 6.0 背景、要求、候选人和招聘。您也可以选择轻量级Package Evidence 0.1.0。 |
| `generation-exchange` | 1.1.0 | 固定版 | 处理请求、候选人和结果以原始交换形式,保存接收的ZIP工作。 |
| `musical-expression` | 1.0.0 | 1.1.0 | 更新相应的表达文档的Score参考与相关的Production参考。 |
| `portable-dsp` | 1.0.0 | 1.1.0 | 更新相关图表的参考,并保持所宣布的资源和资产的联系。 |
| `reproducibility` | 1.0.0 | 1.1.0 | 记录新6.0对象的资源、主张和观察。您也可以选择轻量级Package Evidence 0.1.0。 |
| `implementation-profile` | 1.0.0 | 固定版 | 能力宣言的操作、对象版、验证证据以原文解释。 |
| `lite` | 1.0.0 | 固定版 | Core 5.4.0 将其转移到 Core 5.4.0。逆向适用于固定核心的投影和严格的Lite转换。 |
| `efficient-exchange` | 1.0.0 | 固定版 | 保持旗帜、建议、交易的原始和会议的确认规则。 |

例如,Lite 的正常化可能会改变 JSON 的空白。如果需要原始身份,则保存输入字符。如果在旅行中合并乐曲内容,则将返回的Lite重新部署并比较固定Core的内容。固定版本 `examples/01-song.ostfl.json` 其中包括日本语的lyrics和分数时刻笔记。[固定版本的接收和部署](../../baseline/README.md)

<a id="独立して交換する固定版文書の識別"></a>
### 独立交换的固定版本文件的识别

6.0 与候选人合并的下列文件将适用于固定 5.4.0 分配品的规则文本、计划的原件和每个文件的版本。接收者将与路线的标识符和版本相结合。文件名或主机相应的Score版本不确定。應用程式的應用程式 [標準帳中的 `fixedExchangeEntryPoints`](../../../../../registry/specification-plan.json) 是的。各行 `family` 应对。 `baselineSchema.id` 和 `fragment` 接口将成为测试的入口。

| 识别字段和值 | 版本字段和值 | 适用固定滑板的部分 |
|---|---|---|
| `protocol = OSTF-Plugin-Context` | `protocolVersion = 1.4.0` | Plugin Context 路径。参见Score的版本是4.3.0、5.0.0、5.1.0、5.2.0、5.3.0、5.4.0。 |
| `protocol = OSTF-Generation-Exchange` | `protocolVersion = 1.1.0` | 通用代替路线。申请和候选人参考适用于固定版Generative Music的条款。 |
| `profile = OSTF-Implementation-Profile` | `profileVersion = 1.0.0` | Implementation Profile 的路径。由 Claim 和 Offer 处理的相关版本应在文件中公布。 |
| `format = OSTF-Lite` | `version = 1.0.0` | Lite 根对象。展开后为 Core 5.4.0。 |
| `format = OSTF-Lite-Conversion-Report` | `version = 1.0.0` | 小小的 `#/$defs/ConversionReport`是的。成功、拒绝、创作例和执行结果在文档中区分。 |
| `protocol = OSTF-Efficient-Exchange` | `protocolVersion = 1.0.0` | 有效的交换路线。检查每条邮件操作和Payload。 |
| `format = OSTF-Transfer-Inventory` | `version = 1.0.0` | 有效的交换 `#/$defs/Inventory`是的。包装的Manifest遵循固定版本的参考先行。 |

例如,Plugin Context 1.4.0。 `score.version` 為 `6.0.0` 所写的文件,却不能接受。处理固定版本的人,将交付符合投影的Score和其工作的识别信息。要在固定版本Generation Exchange中招聘受访者,必须符合对象和标准状态,并执行招聘操作。文档结构验证的项目不会改变歌曲。

如果您在离线上进行测试,则固定ZIP。 `schema/` 读到各个文件,原来 `$id` 然后登记。相似的参见是参见。 `$id` 以标准解决。固定例子08和13是多场景的描述目录。测试的目的是 `scenarios[].messages[]` 例如,在第08个字母中,我们 `artifacts[]` 其长度·SHA-256 相匹配后按适当的定义进行测试。

<a id="厳密なlite書き出しの拒否"></a>
### 严厉的小写拒绝

Lite 1.0.0 的正规代码列选择最短的重复,以便在所有栏中的音频标签和无代码位置一起播放(固定版本) `docs/OSTF_LITE.md` 第五条、第九条。四条酒吧 `["C","G",null,null]` 保持四个元素。`[null,"G",null,"G"]` 是的 `[null,"G"]` 可缩短。即使连续出现相同的标签,在重新部署时,每条酒吧都会恢复单独的事件。

在将候选人核心转向固定核心后,Lite 1.0.0 的严格写作将对整个投影的分数进行判断。转换报告 `source` 它显示了这个固定核心的URI 哈什比特长。投影元候选人Core的原始和识别信息将保持反投影结果。拒绝的报告 `status` 以 `rejected` 是的,`output` 忽略它。

固定版 `docs/OSTF_LITE.md` 第9 - 10 条 `$defs/ConversionReport` 以损失分类为主。如果您无法将多个轨道缩短到一个旋律 `multiple-tracks` 以 `/tracks` 要记录。如果不能重复 lyrics 文档、句子、单元和序列的序列长,则将其列入相关序列位置。 `lyrics-structure` 要记录。例如,在Score中,包括日本语的lyrics和其他文档的翻译,`/lyrics/documents` 和 `/lyrics/phrases` 报告两者。通过将两者分开,可以显示主持人看到哪些信息留下。

如果您在 Score 中有记录文件 `/notation` 為 `notation-data` 要记录。到Clip `midiEvents` 如果有的话,在这个序列的位置。 `midi-expression` 要记录。例如,在Pedal的Control Change中,只有在取出笔记时才会失去。即使可以自我转换笔记,但拒绝严格转换包括这些的Score。

如果固定OSTFP直接写到Lite,则拒绝报告 `source` 它会识别整个输入ZIP。當Manifest的標題和Score的曲名不同時,Lite只會保留一個曲名。`manifest.json` 是的 `/title` 以 `unsupported-field` 作为报告。如果在 Score 方面也出现损失,则Manifest 指定的Score 成员名称将损失。 `documentPath` 要设置。

固定版本 `examples/06-lite-loss-report.json` 按照,Lite 无法收集的同包文件,Manifest 的 `documents[].path` 以 `documentPath`将整个文件列为空字符列。 `pointer`损失分类 `unsupported-companion` 要做。适用于任何补充文件的相同规则。SDK在传统的Manifest Score诊断后,将文件列入Manifest宣言顺序。如果整个诊断超过64个最高限度,则应报告缺陷。这些变更可以以固定版本的报告形式表达。

如果您无法确定是否应该保持固定OSTFP的项目ID,则保持输入ZIP;`manifest.json` 是的 `/projectId` 為 `identity-change` 要报告。除非拉珀专用和明确的ID与Manifest值相匹配,否则可以忽略此身份。标题、附件、资产和Score中的编辑信息将独立进行检查。

<a id="3-最初に実装する移行前の経路"></a>
## 3、第一次实施的转移前路径

首先,完成“将 5.4 作为 5.4 下载并保持不变的内容”路径。SDK 可转换为内部类的格式转换不被称为完成。如果未编辑,则保留原文和资产的字符串,并且只有故意重写时才会产生新的黑客和参考。

5.4 处理新 SDK `version:"6.0.0"` 不需要改写。将新 SDK 版本与保存文件版本分开。

<a id="4-54--60-の変換を定義する順序"></a>
## 5.4 → 6.0 定义转换的顺序

上述试验转移适用于明确的候选人范围。正式的转换规则以以下顺序具体化。

1. 保留原始文件、包和真实身份证。
2. 列出新 Core 和 Companion 的含义、Profile 组合和必需条件。
3. 未改變的所有者保持其意義,對移動、分割和整合的領域作出明確的反應。
4. 更新 ID、JSON Pointer、音乐参考、时间和单位、笔记和音频的兼容性。
5. Score/Production 的黑客、Companion 的 pin、Active 文件的 bindings、manifest 的角色和黑客,以便对完成的结果进行调整。
6. 原来的生成请求、候选人、能力声明和观测历史将被视为过去的准确工作列。对于新标准状态的请求或候选人不得用过去的识别器替换。
7. 创建新的整体结果和转换报告作为另一个成果。不要在保存前冲突中消除原始项目。

简单的版本字符串更换不满足3至6。如果 Schema 结构相似,则在决定不需要转换之前记录意义与依赖关系。

<a id="5-後方書き出しの判断表"></a>
## 5、后面写作的评论表

<a id="60候補ostfpから54への投影"></a>
### 6.0候选人从OSTFP投影到5.4

拍摄为Manifest `1.4.0` 和Score `5.4.0` 是它的组合。即使通过候选人的入门考试,也会在符合下表条件的范围内出发。如果多种条件重复,必须满足一切。

| 候选人的文件和数据 | 5.4 出力 | 條件及返回資訊 |
|---|---|---|
| Score | 目前的Score `5.4.0` 以投影 | 5.4 检查可表达的结构和参考,并更新 Manifest 的 Score 黑客。 |
| `productionSession` | 制作 `0.7.0` | 更新 Score Pin。未知的主机扩展需要单独的评论。包含保存的Render的候选人将检查共同的重新发布历史。 |
| `expression`、`dsp` | 每个人 `1.0.0` | 在符合范围内更新Score和所需的Production的Pin。如果有未能确认重新连接的安全性扩展等,则将被取消。 |
| `distributedSession` | 分布式会议 `0.7` | 明确的参与者表和重新发布的顶限。候选人的初步位置将返回结果。旧文件不存储候选人的位置和手表信息。 |
| `generation`、`reproducibility` | 除候选人和候选人的证据外 | 需要明确的档案限制。证据本身将原职和身份分开。 |
| 随意的 `OSTF-Authored-DSP-Example` 1.0.0,资产 | 保留剩余的文件和资产的旧工作 | 通过输出阅读,重新检查参照和束缚。 |
| 移行史及到来史 | 5.4 ZIP 除外 | 返回未包含的历史ID。从历史上恢复的原始ZIP以单独操作进行。 |

每个职位的未解决条件和诊断 [原生转型合同](NATIVE_MIGRATION_DRAFT.md#同梱文書の逆投影を阻む条件) 请参见。

<a id="audio-modelの移行レビュー"></a>
### Audio 模型的转换评论

即使在固定 5.4 方案中有效,但在候选版本中包含 STFT 窗口和窗口资产 ID 的附件,以及 `ready` 拒绝将计划与未解决的对象ID合并。在转移时,将原始的生产文件和OSTFP保持,并将其组合作为候选人的有效状态,直到决定窗户选择或处理未解决的对象。删除资产 ID、窗口类型或计划状态的变化需要确认原始工作意图和关联。

如果窗户设计使用资产,`window: "asset"` 宣布,并将因子资产的束缚和完整的工作合并。如果计划未解决,则候选人 `state: "unresolved"` 可以记录未解决的ID。如果有存储的Render,则还会确认过渡后计划和对绑定的重新发行和应用条件。结构上接受的计划的执行结果将单独审查。

<a id="音楽情報ごとの互換性"></a>
### 音乐信息的兼容性

| 信息 | 在旧形式处理时。 | 报告的限制 |
|---|---|---|
| 现有笔记、代码、MIDI、配置 | 将其转移到对象版中所表达的范围。 | 新表达和演奏信息失败时的对象 |
| 乐观和音乐模型 | 符合对象版的实际结构和时间表达 | 在 MIDI 投影中,记录可能无法完全保存。 |
| lyrics , 声音 , Special Tracks | 遵循标准版的转换规则,保持 lyrics、语音、phoneme、Voice 的原文 | lyrics 复制的结果不一致,缺乏 phoneme 或歌曲特性 |
| Audio Model 编辑计划 | 可理解的范围,保留的原文,实际的声音区分。 | 保持音频,可能会失去重新编辑的可能性。 |
| Expression | 保存原目的,如果有具体的演奏变更,则将其记录 | 老读者不能解释意图。 |
| 移动 DSP | 使用可表达的实用替代处理、音频,或者其范围不可写作。 | 同一名称的参数也没有确认音效等值。 |
| Native 插件状态 | 保持原始识别和现状数据 | 可在接收环境中使用插件 |
| Generation / Reproducibility 歷史 | 保留原来的准确字符串、版本和成果的关系 | 旧的条例不能用相同的意义更改。 |
| Lite | 透露正式展开、严格缩短、损失的投影。 | 不要沉默地删除音频、制作设置、多条轨道等。 |
| 未知的扩展 | 保存为可存储的原始数据,如果需要的含义不明,将完全停止编辑和转换。 | 未知不应对。 |

如果使用替代音频,需要真正的资产、对象范围、播放选择和原处理的抑制。尚未执行的雷达命令不被视为完成的声音。

<a id="6-変換記録に必要な情報"></a>
## 6、转换记录所需的信息

首先,使用当前的Interchange/Lite等中的实际报告结构。如果没有需要的项目,则将其补充到 6.0 变更案例中,而单独的 JSON 不能被称为标准个人资料。

在开发时的转型案例中,可以提供以下信息:

| 項目 | 内容 |
|---|---|
| 方向 | 出发与到达的准确形式、版本、家庭组合 |
| 范围 | 文件、轨道、时间范围、ID、资产、对象操作 |
| 回应 | 原来的位置、ID 与新位置、ID 的关系 |
| 处理 | 保持意义、接近、保留旧工作、损失、不回应或 |
| 资产 | 现有资产、出力和依然需要依赖 |
| 历史 | 原始档案、请求、观察的识别人与新成果的关系 |
| 实行 | 转换器、版本、执行条件 |
| 状态 | 实现状态及其依据：未实现、已实现但未运行，或实际运行结果 |

只添加原始文件,不被称为转换的原始无损转换。JSON 值是相同的,比特列是相同的。

<a id="7-将来の具体的な受け入れ例"></a>
## 7、未来的具体接受例子

下面是**计划的案例**但是,在本斯特拉特上没有运行。

- 关于未编辑的 5.4 项目,保留未知的随机数据,原文和资产。
- 如果缺乏已知的必需条件,则不返回空虚的成功值,并显示缺席对象。
- 对于与同一分数相同的Expression更改的输入,不会将旧生成候选人作为新状态。
- 当编辑一个笔记时,更新相关的 pin 并不故意改变另一个 track、lyrics、语音或历史。
- 當發送到不符合可移動專用處理的舊版本時,沒有真正的替代品,忠實的音效處理的寫作不會成功。
- 4.x 為 lyrics 用字符串投影,保持與原始 ID 的關係,並報告無法表達的元素。
- 如果 JSON 空白或 ZIP 压缩仅发生变化,则会区分结果字段的变化和音乐状态的变化。

未来的实施报告显示了所选择的案例和实际结果。这里所写的预期行动,不留在合格记录中。

<a id="8-関連資料"></a>
## 8、相关资料

<a id="m5設計判断案の根拠"></a>
### M5 设计决策的根源

试用先标识符、历史成员、Profile的活跃路径和pin更新合同 [原生转型合同](NATIVE_MIGRATION_DRAFT.md) 要看见。

- 过渡前检查确认ZIP的物理结构,记录原档的标识符、个人资料和资产声明。如果可以检查现有组合,则将文件和资产的束缚检查附上。支持之外的版本保留声明,不确定意义验证或转换结果。
- 单一核心保留了旧JSON的标识符。在已知的 5.4.0 中,Meta 数据和Song 参照顺序进行检查,依赖的真实资产将被记录为未确认。旧版本的声明或未知字段将保留,并不会进行更改。

- 在 Generation Exchange 1.1 的固定例子中,历史和工作的连接取决于原始要求的 JSON 和OSTFP 整个字符识别器。转移前的文件、资产、状态将新标识分配,原件提交和候选人的记录将以旧工作引用。以便将现有工作作为转会点提交,需要新的请求和请求。
- 固定集成手册的Generation Exchange §4 将要求 ZIP 中列为OSTFP 1.3。5.4 的规则 `PACKAGE_AND_MIGRATION.md` 固定例子 10、12 使用 Manifest 1.4.0 和 Score 5.4.0。目前SDK的证据范围是后者组合。1.3 的实体将保留原始字母作为另一个版本,并且不能以未经验证的形式将其更改为1.4。
- 波林的回复先 ID 被推荐在固定Generation Exchange § 2 中。无 ID 的回应将报告与呼叫方提交的请求与Job 求职 迪杰斯特·卡索尔的相匹配。未来的转移处理也不应补充无证据的回复前ID。

[ARCHITECTURE.md](ARCHITECTURE.md)、[DECISIONS.md](DECISIONS.md)標準發展後 [PACKAGE_AND_MIGRATION.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)、[SDK_CONTRACT.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md) 要看见。
