<a id="ostf-60-アーキテクチャ案--architecture-proposal"></a>
# OSTF 6.0 架构提案

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/ARCHITECTURE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/ARCHITECTURE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/ARCHITECTURE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](ARCHITECTURE.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/ARCHITECTURE.md)



**状态:工作提案 · 此初始人未发出本地6.0计划**

<a id="1-日本語概要"></a>
## 1、日本语概述

5.4 的现行 19 方案将单独定为继承对象。6.0 开发将文件格式、SDK 内部模型、真实音频发动机和应用程序操作权限分开。第一個 SDK 處理已有的 5.4 數據,並從實施中決定是否需要新的 6.0 儲存格式。

这种安排不会无意地将音乐信息传递给其他所有者。Core、Production 和 Companion 的所有权关系、参考先、时间和黑客规则将保持原版。

<a id="2-layers-and-responsibility"></a>
## 二。层和责任

| 层级 | 职责 | 初步工作 | 明确的边界 |
|---|---|---|---|
| 规则来源和记录 | 正確的家庭/版本身份,性別,依賴性和變化記錄 | 索引所有19个现行方案和通过的规范文本 | 计划版不是接受的本地文档版本 |
| 包装和包装 I/O | 原始比特、不可变的资源身份、限制ZIP/会员访问 | 5.4 `.ostf` 和 OSTFP 1.4 阅读/保存 | Parsing 不会启动网络、插件、模型或播放 |
| 序列适配器 | ID/参考/时间/所有权规则支持的准确家庭 | 核心、明确和有限的生产/伴侣分辨率 | 未支持的所需内容仍然可见和保存 |
| 项目/编辑模型 | 冷冻项目视图、单独拥有的草案编辑和原子一致结果 | 依赖性阅读/保存后限制编辑 | 内部舒适的对象不会沉默地变成一个新的电线格式 |
| 可选操作 | 微型转换、表达解释、交换、生成适配器、DSP执行 | 按时添加一个宣布的行动 | 输入、计划、结果和测量观察仍然是不同的记录 |
| 主持人集成 | 用户/项目权威,存储政策,执行环境,UI,播放和模型/插件可用性 | 适配限制和独立主机要求 | 即时或能力文件不能由生产当局提供 |

一个实施可以使用任何内部阶级结构。相同的可观察的含义、版本数据和错误类别必须存活两种语言联系。基本SDK合同是概念性的,而不是固定ABI。

<a id="3-nineteen-current-schema-families"></a>
## 3、十九家现行计划家庭

下列行描述保存的来源含义和草案6.0工作。他们是 **SDK 支持声明**是的图表URL保持其识别意义;本地分辨率并不意味着每个URL都被公开托管。链接在基线bootstrap之后可用。

| # | 现任家庭 | 巴塞罗那版 | 正確的源程式 | 保留的含义 | 6.0 發展治療 |
|---:|---|---|---|---|---|
| 1 | 核心分数 | `5.4.0` | [ostf-5.4.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-5.4.0.schema.json) | 源时间线、和谐、MIDI/笔记、语音/声音、稳定的实体以及现有扩展所有权。 | 保持现有所有者/手表。决定一个新的歧视者只有在确定的真正的本地变革后。 |
| 2 | 生产会议 | `0.7.0` | [ostf 生產會議 0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-production-session-0.7.schema.json) | 音源资产、区域、路由、设备、自动化、Takes/Comps和明确的本地/可携带的雷达选项。 | 保留设备命令和一个选择的传输器。没有自动发动机或音频界面实施。 |
| 3 | 分布式会议 | `0.7` | [ostf 分布式会议-0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-distributed-session-0.7.schema.json) | 会议权威、审查、履行承诺和确定的信息/国家参数。 | 运输和SDK适配器不能取代会议权威。新版本仍未被分发。 |
| 4 | OSTFP 宣言 | `1.4.0` | [ostf 包装 - 示威 1.4.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-package-manifest-1.4.schema.json) | 精确的家庭组合,本地文档角色,会员比特和资源联系。 | 保持严格的本地 ZIP 会员/路径/承诺规则为 5.4.明确决定任何新组合。 |
| 5 | Plugin 背景 | `1.4.0` | [ostf-plugin-context-1.4.schema.json 中的内容](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-plugin-context-1.4.schema.json) | 插件背景和继承支持的突变允许列表。 | 不要通过新的一般 SDK 操作扩展突变许可。 |
| 6 | 常见原始 | `1.0.0` | [ostf-common-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-common-1.0.schema.json) | 共享类型、稳定识别器和 EntityRef 域名为核心/模型/评论/制作/音频。 | 这是一个计划资源,而不是一个原住民的个人资料文件;不要添加根歧视者。 |
| 7 | 音乐模型 | `1.0.0` | [ostf 音乐模型-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-model-1.0.schema.json) | 独立的音乐实体和与其核心所有者的关系。 | 保持当前的内置配置;不要重复授权笔记所有者。 |
| 8 | 记谱 | `1.0.0` | [ostf-notation-1.0.schema.json 编辑](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-notation-1.0.schema.json) | 合理的评分时间、声音、写作/声音关系以及与表演音乐的链接。 | 不要将评分减少到 MIDI 字符或声称加重/OMR 从分裂。 |
| 9 | 数据交换 | `1.0.0` | [ostf 交换1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-interchange-1.0.schema.json) | 转换来源、地图和确定的代表性之间的损失。 | 在提议新的移民数据之前使用现有报告结构。 |
| 10 | 音频模型 | `1.0.0` | [ostf 音频模型-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-audio-model-1.0.schema.json) | 音频演示、音响对象和非破坏性编辑计划的语法。 | 单独存储的计划,可执行的编辑,源隔离和实际 render。 |
| 11 | 特殊轨道 | `1.0.0` | [ostf-special-tracks-1.0.schema.json 编辑](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-special-tracks-1.0.schema.json) | Lyric、Vocal 和 Chorus Track 引用到 Canonical Lyric/Voice 所有者。 | 保留有序的所有权和明确的4.x投影;没有重复的诗歌权威。 |
| 12 | 生成音乐 | `1.1.0` | [首頁 〉外文書 〉文學 〉西洋文學 〉Ostf-generative-music-1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generative-music-1.1.schema.json) | 冻结的请求,能力/报价,完整的背景,候选人,评估和采用历史。 | 在活跃音乐关闭中包含表达/DSP;保存原始请求和历史身份。 |
| 13 | 世代交换 | `1.1.0` | [ostf-generation-exchange-1.1.schema.json 交换](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generation-exchange-1.1.schema.json) | 十个操作工作交换与准确的请求/项目文件,终端状态和取消规则。 | 运输客户不是一个模型。候选人出版与主持人收养不同。 |
| 14 | 音乐表达 | `1.0.0` | [ostf-音乐表达-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-expression-1.0.schema.json) | 宣布的词汇、规模/单位、分散曲线、解释提案和冲突处理。 | 保持建议/采用区别和准确的词汇意义;没有普遍的情感测量。 |
| 15 | 移动 DSP | `1.0.0` | [ostf-portable-dsp-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-portable-dsp-1.0.schema.json) | 十五个原始,编写的处理图表,参数,时钟/状态/重新设置,资源和数字分数。 | 图形阅读器和处理引擎有单独的能力;参考引擎是后来的工作。 |
| 16 | Reproducibility | `1.0.0` | [ostf 可再生性-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-reproducibility-1.0.schema.json) | 艺术品/环境/过程描述,七种独立的索赔类型和实际或未进行的观察。 | 保持声明、预期的调整和测量分开,避免历史/自我查询周期。 |
| 17 | 实施资料 | `1.0.0` | [ostf-implementation-profile-1.0.schema.json 编辑](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-implementation-profile-1.0.schema.json) | 七个主要模块,五个扩展模块,八个独立行动,准确的版本和一致的报价。 | 使用有限的真实声明;一个字符或方法名称不执行行动。 |
| 18 | OSTF 小 | `1.0.0` | [ostf-lite-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-lite-1.0.schema.json) | 有限的输入、准确的核心扩展/故障/ID/时间和明确的崩溃损失。 | Current Lite 扩展到 Core 5.4.0;一个 6.0 扩展目标需要一个单独识别的规则。 |
| 19 | 有效交换 | `1.0.0` | [ostf-efficient-exchange-1.0.schema.json 以色列](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-efficient-exchange-1.0.schema.json) | 十三个操作的存储/切割/分裂/德尔塔/阶段/委托协议与钢基和退缩学。 | 保持原始存储/提议比特和主机原子性;不要将碎片视为完整的项目。 |

五个内置的本地个人资料(音乐模型、笔记、交换、音频模型和特殊轨道)保留了实际内置所有者。他们的实施个人资料家庭名称不添加根 `profile` 到这些物体的地点。共通是共享方案的资源。分布使用其确切现有 `OSTF-Distributed-Session-0.7` 识别;它不为方便而重新写成一般配置/版本对。

<a id="4-three-identities-stay-separate"></a>
## 4、三个身份保持分开

| 标识 | 它所识别的 | 影响 |
|---|---|---|
| 实体身份 | 特定笔记、语音单位、剪辑、接收、资源声明或其他所有权实体 | 同等值或相同的比特不合并单独的实体 |
| 艺术品身份 | 准确的原始文件、资产、请求、存储或ZIP比特 | 改造 JSON 或重新压缩 ZIP 改变其 byte 身份 |
| 音乐国家身份 | 完整的活跃所有者,描述者身份和真实资源关闭在本地Snapshot规则下 | 表达/DSP 变化可能会使请求停止,即使分数不变 |

一个完整的项目可以保存生成、转移和复制历史。无历史的本地音乐截图包括真实的成绩,可选的制作,活跃的表达/DSP和真实的音乐资源,根据现有投影规则删除本地历史。检查片段不是一个完整的项目,也不是一个完整的音乐截图。

SDK应该明确地模拟这些观点。它不应重复使用旧档案消化器为新包装的同等项目,也不应对历史 - 仅仅是作为音乐变更的附件,在本地合同排除它们。未知的需要依赖不能被抛弃,以制作完整的截图。

<a id="5-time-and-value-representation"></a>
## 5、时间与价值代表性

Retain Core 集成字符和 PPQ, clip-local versus source-global 坐标,性能计划访问,评分合理时间和音频样本框架。转换需要明确的地图和圆形政策,源合同允许其中一个。不要将所有时钟正常化到浮点秒或全球4/4时间线。

保持单元和尺寸与表达式和 DSP 值附加。正常化的意图尺寸不是自动的速度、收益或物理测量。MIDI 字段、突出、音响 F0 和显示的笔记写作和书面字段需要明确的转换和范围。没有一个基因 `pitch` 该项目由此初创者引入。

JSON Schema 结构声明只剩下合同的一部分。跨文档插曲、关闭、范围、框架数据和国家过渡需要语法逻辑。一个层的错误不应被视为另一个层的成功空白结果。

<a id="6-native-package-preservation"></a>
## 6、原住民包装保养

对于 OSTFP 1.4,保持第一个未压缩的 `mimetype` 与准确的比特的成员 `application/vnd.ostf-project+zip`然后, `manifest.json`每次付款一次宣布。解决其实际路径的活跃分数和所有描述 / 资源链接; 传统的字符号不是权威。

保存操作保留未触摸的原始比特和模糊的数据。故意重写创建新的字节和更新每个受影响的原始字节。源档案和新结果仍然可区分。所需的未知的语法可以阻止一个忠实的完整编辑,即使他们的字节可以保存。

未来的包版变更必须说明所有本地家庭组合、成员规则、资源角色和老读者的行为。这里没有选择新的包装版本。

<a id="7-sdk-api-organization"></a>
## 7。SDK API 组织

17个基本概念入口点组成五个工作组:

| 分组 | 入口点 | 执行命令 |
|---|---|---|
| 项目 / 能力 | `openProject`, `describeCapabilities`, `selectOffer` | 首先限制阅读/保存路径,然后准确的声明 |
| 探险 / 检查 | `makeInventory`, `readBlobRange`, `readFragment` | 在精确的本地资源和比特身份处理后 |
| 交换交易 | `makeProposal`, `stageProposal`, `queryTransaction`, `commitProposal`, `discardProposal` | 经过一致的截图和范围规则 |
| 翻译 / 解释 | `expandLite`, `collapseToLite`, `interpretExpression` | 第一点:仅适用于特定地图的表达解释 |
| 发动机 / 证据 | `renderPortableDsp`, `submitGeneration`, `recordObservation` | 单独的可选模块与实际依赖和诚实记录 |

一个 TypeScript/Python 包只能展示它所执行的操作。不要创造17个成功回归的场地持有者。相同的可观察性种子是目标;不需要相同的方法或例外机械。强制特定的状态、无同步取消和错误细节必须保持相同的结果。

<a id="8-proposed-source-layout"></a>
## 8、提议的源架构

可选的 [OSTF 工具草案](OSTF_TOOLS_DRAFT.ja.md) 使用上述谈判能力和交换交易界限。它的第一個結束是VST3組件發現。主持人采用和文件兼容性可以独立推进。

用途 `spec/6.0/` 关于有权的决策和新文本, `registry/` 开发甲状腺数据, `sdk/` 语言实践,以及 `reference/ostf-5.4.0/` 只为生成的阅读仅基线提取。保持测试/样品与其声明源版本相关。不要编辑创建的基线文件以纠正 SDK 故障。

独立的包装版本允许随后将 SDK 提取到一个单独的存储库。这个架构中没有什么需要一个新的远程存储库、一个单独的帐户、一个特定的 IDE 或任何消耗应用程序的重写。

<a id="9-first-architecture-decision-checkpoint"></a>
## 9。首个建筑决策检查点

第一個支持的 5.4 閱讀/保存/編輯插件存在後,記錄實際不透明度或代表性限制 [DECISIONS.md](DECISIONS.md)是的对于每一个提议的电线变更,确定受影响的所有者,准确的旧/新含义,转换方向,无法代表的数据,所需的资源和最小的有用例子。

改名或重新安排的源文件夹不足以证明原始格式必须改变。如果所有必要的改进都是实施,保持有效的 5.4 存储和记录这个结论明确,同时继续 6.0 开发计划。

<a id="10-baseline-sources"></a>
## 10。基因来源

- [5.4 主规格](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SPECIFICATION.md)
- [SDK 合同](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [包装与移民](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [Conformance](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/CONFORMANCE.md)
- [机器可读的计划](../../../../../registry/specification-plan.json)
