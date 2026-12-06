<a id="ostf-60-ネイティブ移行契約案"></a>
# 原生格式迁移约定草案

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/NATIVE_MIGRATION_DRAFT.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/NATIVE_MIGRATION_DRAFT.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/NATIVE_MIGRATION_DRAFT.md) [![简体中文](../../../../images/nav/lang-zh.svg)](NATIVE_MIGRATION_DRAFT.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/NATIVE_MIGRATION_DRAFT.md)



**状态**　6.0 发布前转会条款。`-draft.1` 用于初步草案。被提名并验证的Core、Manifest和附件文件的版本合并和SkymaURI在D6-101中采用。固定 5.4 文件和独立交换格式可在原版中参见。[版本和架构](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)

<a id="分散生成再現性のアクティブ文書"></a>
## 分散、生成、再生性活跃文件

Manifest 2.0.0 为每个角色分配一份文件。D6-103 将 5.4 分散 0.7、生成 1.1.0 和再生性 1.0.0 的整个结构与 6.0 文件相连,以以下条件:轻量级准备会议0.1.0 或 Package Evidence 0.1.0 仍然可供选择。同时指定相同角色的两种格式到一个Manifest,因为无法识别活跃的所有者而被关闭。

- 分散 0.8 的 Snapshot 和 Event 指的是 SHA-256 的完整字符,文件 ID,改造 ID,有限的性能计划。參與者、權限、狀態改變、發行人、句子確定、延遲參與的規則從0.7 繼承。在转到新Score时,授权人将发行新的会议ID和初始状态。旧会议的事件的编写或重新发送,无法获得新的权限。
- Generative Music 1.2.0 将 Pine 连接到真实的Score 和 OSTFP 无历史,包括活跃的音乐状态。对象包括有效的生产,表达,DSP和其必需资源。继承背景、要求、候选人、招聘的权威和清晰度。如果使用以前版本的阅读专用背景为条件,则保持原版和身份。独立交换的Envelope使用该版本所定义的插件。
- Reproducibility 1.1.0 的处理记录、主张和观察保持其对象、执行环境、资源和比较条件。旧入口的观察可以作为对其对象的证据。为了对新对象进行实验结果,实际上对该对象进行比较。
- 生成 `generationResource` 和重生性。 `reproducibilityResource` 它将被绑定到适用的完整形式的文件护照。分享相同的资产时,也将对所有文件构成束缚。轻量级证据不属于资源记录。从历史恢复原始操作与现状旧版投影独立。

<a id="版とスコープ"></a>
## 版与斯科普

候选人的音乐表达和可携带的DSP可以在文档路线上保持 5.4 名称空间扩展。DSP图的扩展也适用同样的合同。例如 `{"org.example.music":{"version":"1","data":{"noteIds":["n1"]}}}` 它在结构上有效。主持人无法解决附件引用的笔记或资产的含义,将保留原始文件,并保留影响对象的编辑和转换。第一草案的空地图限制适用于该草案的阅读和写作。

根据 Manifest 的Score 或同包文件进行提取操作,应在对象的实行通道上作出一致声明,要求会员的 SHA-256 符合。将您选择的文件和 ZIP 原件保留为一个字段。选择外的资产的黑客,扩展内部参见,重新绑定的可能性,由各个测试判断。

从固定Core 5.4.0 转到草案时,转到Score。 `takeGroups` 又是 `clipChoices` 如果有的话,Converter 将事先检查继承的选择、参考和资产的完整性。存在的无音Comp是有效的选择,保持其ID和Clip状态。指的是不存在的Comp `activeCompId` 是的 `unresolved-active-comp` 然后返回目标字段的 JSON Pointer。在固定OSTFP 1.4.0 中,Manifest 指定的Score 将相同的规则应用到阻碍项目 `path` 包括其成员的名称。

如果诊断留下,请保持输入,并保留转移结果的记录。候选人从核心转向5.4的逆投图也确保能够在相同条件下重新转移。兩個SDK的過渡測試可容認最多100,000次測試操作,超過 `SDK.RESOURCE_LIMIT` 作为记录。这个上限是参考实施的处理限制。继承计划和保存形式没有变化。[无音Comp选择候选人Score](../../../../../examples/sdk/midi-take-selection.candidate.ostf)

| 成果 | 固定 5.4 | 第1条 草案 | 6.0 候选人 |
|---|---|---|---|
| 单身Score | `format: "OSTF"`, `version: "5.4.0"` | `format: "OSTF"`, `version: "6.0.0-draft.1"` | `format: "OSTF"`, `version: "6.0.0"` |
| 包装 | `packageFormat: "OSTFP"`, `packageVersion: "1.4.0"` | `packageFormat: "OSTFP"`, `packageVersion: "2.0.0-draft.1"` | `packageFormat: "OSTFP"`, `packageVersion: "2.0.0"` |

ZIP的物理格式、mimetype、Pass、成员的完整工作标识符、资产连接的所有者将继承标准版规则。试用版的Manifest 添加了历史学成员的清晰度,并提前转变元的参考。核心的音乐结构继承了标准版本的路线版限制之外,每个内置档案的版本和所有权关系都符合原文。新伴奏、歌声、兰德模型的处理不适用于本合同。

第一版的试用处理单个Score和包装,包括生产、表达和可携带DSP,满足以下条件。正式版本的功能继承需要确定下表中的活跃路径,并添加相应的新版本和验证。转移记录 `companionVersionTransitions` 记录每个活跃角色的继承人和实验所进行的操作。区分限制重新绑定,新创作的Snapshot,历史保存和新创作的证据。在草案目录中,还可以包含固定版本的斯基马文件。

第一版的试用包 `documents` 可宣布最多 1 次 Production、Expression、Portable DSP 和已准备的分布式会议。固定例04、05 可用。 `OSTF-Authored-DSP-Example` 1.0.0 可以保持声明和实际工作。文档的 `format` 和 `version` 与宣言一致,`authorship` 但是 `authored-fixture`、`executed` 和 `verificationPerformed` 但是 `false` 要检查自己是什么。ZIP 中的文件将以预订的 2 个会员,分数,文档,资产和历史的任何一个表示。存档文件不能在资产上被绑定。

如果您准备好存储的扫描截图,Manifest的角色 `distributedSession`、`family` 是的 `OSTF-Draft-Distributed-Session`、`version` 是的 `0.1.0-draft.1` 要做。例如 `session/prepared.json` 在保存,并宣布文件的实际工作SHA-256。SDK 保持了Score和历史的真实工作,并在下载时重新检查Score pin、计划、Visit和初始状态。原始分布 0.7 的事件不会自动转移,并留在原始 ZIP 中。

| 5.4 主持人 | 活跃路线条件 |
|---|---|
| Score 插入 模型 笔记 交换 特殊轨道 | 确保原始 ID、单位、时间线和参考意义相同。 |
| 生產 0.7 , 分布 0.7 | 需要一个明确允许新Score的个人资料和所有活跃的Score、Production状态的Pin。 |
| 表达式 1.0、可携带 DSP 1.0 | 需要对新Score的Profile兼容声明、准确的Score Production的pin和真实资产的束缚。 |
| 生成音乐 1.1、播放性 1.0 | 现有阿塞拜疆的过去对象保持。关于新音乐状态的活跃文件将重新发行并与此状态相关联。 |
| 代替 1.1、效率优化 1.0 | 过去的要求、候选人、库存、提议和交易将以原始线和标识符保持。在新状态下进行新的交换。 |
| Plugin 背景、实施配置、通用、小型 | 每個保持獨立版本和操作範圍。如果与试作Core进行交换、写入或部署,则将分别应用范围列出。 |

分布式 0.7 的原文 `schema/ostf-distributed-session-0.7.schema.json` 是的 `snapshot` 和 `event` 兩者之間 `scoreSha256`、`documentId`、`revisionId`、`performancePlanId` 要求的。原始事件列将以前Score和状态修改为参考留在历史上。在新会议的路径中,您需要明确创建指向新Score的幻灯片,并检查其权限、有限播放计划和Visit。正在运行的会议的转会条件分别安排。

`OSTF-Draft-Distributed-Session` `0.1.0-draft.1` 新会议的外部 `snapshot` 代表一下。使用者指定會議 ID、授權人 ID、Performance Plan ID、Visit ID。SDK 确认和适用于 Score 的文档、修正 ID 和完整的字符标识符。 `orderedFinite` 检查计划中的所有Visit的ID和来源范围。从 Visit 顺序和到目前为止范围长的总数中选择Visit 的Performance Tick。在 6.0 候选 SDK 中,Visit 中的源区作为半开放间隔进行测试。被宣布 `timeline.duration` 与终端相匹配的区域是有效的,超越区域将被关闭。错过 duration 时,不设置额外的终端。连续的多个部分参见不会以 Source Tick 排序,而是在指定的顺序中投射到播放位置。初步状态 `prepared`状态改造 `0`是的。形状是 `native-session-snapshot.draft-1.schema.json` 参见。

如果您正在更新在提名或提名保存准备的SnapShot的Score参考,从旧Score和更新后Score解决相同的有限计划。除了访问的ID和序列顺序,以及各区域的源头点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点点。显示的计划名称不包括在这个比较中。相同的Visit初始位置和总演奏长,如果后续区间的来源移动,则拒绝重新束縛。TypeScript 和 Python 的候选处理和生成候选的保存和验证处理使用相同的比较。

试用生命周期 `sessionStarted`超過0次 `visitChanged`随意的。 `sessionStopped` 顺序,每次新接收的事件进行状态改进。事件是 `recordType: "event"`就像Snapshot一样。 `profile`・`profileVersion`・`sessionId`、`issuerParticipantId`、`eventId`、`baseStateRevision`、`resultStateRevision`、`kind`接收之前的完整工作身份证。 `prior` 持有。接收的事件相同工作重新发送和修改 `prior` 保持它。

事件的形式 `native-session-event.draft-1.schema.json` 以定义。经过结构检查的事件将与发行人、即时前的全职工作识别、状态修正、参与者记录、有限计划和手表安卡相结合。例如,在重生中空白。 `assignedTrackIds` 在解除分数后,即使重发相同的事件,下一个Visit转换将首先接受解除的班 `prior` 最后设置的时钟安卡的标准。

0.7 的生命周期重新发行需要认证的记录试验历史,符合完整的比特的 5.4 投影评分,新的会议ID。固定 `ostf-distributed-session-0.7.schema.json` 是的 `event` 和 `position` 因此,对于启动和Visit更改,转换UTC安卡到RFC 3339日期,用户将每个事件进行 `uncertaintyMs` 提出的。交换和停止使用的部分 `effectivePerformanceTick` 提出的。这些值在缺席时不会补充。在新会议中保留已接受的修正和事件ID,并与相应的试用原件输出一起返回。停止的Tick代表观察的背景。

接收者的状态事件合并使用主机可靠的权限扫描和实际的Score字符。0.7 路线上的会议,文档,修正,有限计划,Score SHA-256 和认证发行商相匹配。主持人的现状修正将成为基点,并检查仅从其值前进的声明。因事件内容而转移、接受的ID的重送判定、状态保存应以不同的工程处理。

状态事件的播放与分配的参与者跟踪,指定Visit中的累积Tick和源Tick的响应,开始和交换地点的有效速度相匹配。Visit 更改的位置将与目标 Visit 的前面相匹配。时间测试的实施范围通常为 RFC 3339 日时。固定 0.7 重送符合认证和Score pin 确认后接受 ID 的完整 JSON 值。同等值的重送不需要修正,不同值和新旧的修正被拒绝。在重送历史中,认证、一致和保存的原子性分别实施。

在接收API中,主持人可以从记录中交付符合固定会议和事件ID的接受比特。当有此输入时,应考虑到属于同一会议发行人,已到达的修正事件。空白和属性顺序的差异不会影响JSON值的比较。结果的 `resultStateRevision` 返回主持人的现有修正,并保留原来的接收记录和此输入。试用事件的完整工作重发规则继续使用完整工作。

固定 0.7 的状态历史可以通过无可靠位置的准备扫描仪进行检查。每次接收新事件,都会进行改进。開始準備,Visit 變更和停止限於播放期間。Visit 更改仅限于另一个Visit,在同一时钟域内积累Tick。配分将更新准备和重演的参与者记录,并保持最后位置。停止保持最后验证的位置,拒绝新的状态事件。已接收事件的同值重送不会改变状态或接收顺序。这是一个地方的历史检查,保存的原子性留在主持人的合同。

持久性设计草案将固定预备扫描、Score ID 和接收的事件的原始工作记录存储在同一检查点上。重新启动时重新验证历史,保存时将存储版本进行比较并一次更新。如果不同内容在同一基点上竞争,请重新阅读保存的历史记录,确定是否将相同值重发或竞争,并且不会沉默地取代状态或修正。存储版本和 0.7 的状态修正程序是独立的。

兩個SDK的實驗實施為當地儲存 `OSTFS07` 和版Bit1继续与长度的旧Score,准备的Snapshot,接收顺序的事件。每个长度是32位大印第安人,没有符号。保存竞赛将返回呼叫方,重新执行时将检查当前历史。如果保存回复丢失,则将所有检查点的长度和SHA-256重新阅读并符合确认。这个表达式是SDK中的试用保存形式。

空白记录、超越范围的长度、不符合版本、接收事件的重复是保存历史的结构错误。如果历史记录中的分数与SHA-256的Snapshot不同,则作为旧标识符拒绝。共通的 `sdk/fixtures/baseline-session-checkpoint.json` 包括日本语在内的Score和整形JSON保持在原工作,并显示所有工作长和SHA-256等待接收的准备后立即和第一次分配事件。

开始和交换。 `position` 為 `visitId`第一, `sourceTick`是累积 `performanceTick`、`clockId` 不负数的全部 `utcEpochMs` 必然需要。交换是固定有限计划允许比现在更后的Visit,`targetVisitId` 和 `position.visitId` 与此签名相匹配。即使重复的源点小,则按计划顺序和累积点来判断前后。使用相同的手表,将更换时间比前位置的时间更晚。要停止 `position` 不能放下。发行人与主持人认证的授权人身份相匹配。飞行Visit的运行从记录中没有估计。随着时间和速度的整合,时刻同步,再生发动机的启动将成为未来目标。

随意为Snapshot做好准备 `participants` 可以记录。參與者 ID 包含單意授權人員,每個 Track 分配為固定Score 中一致的 Track ID 的序列。与笔记本的Snapshot在准备和重生中 `assignmentChanged` 处理它,`participantId` 关于现有参与者 `assignedTrackIds` 取代整个列表。空序列表示分配。在此事件中 `position` 和 `targetVisitId` 不要放置,维持Visit、时钟和播放状态。未经现有书籍的文件可以阅读,分配变更需要书籍。当您将预备图表的预备图表投影到 5.4 时,请指定相同的初始图表。

<a id="coreとmanifestのスキーマ継承"></a>
## Core和Manifest的架构继承

<a id="60候補の規範の適用順"></a>
### 6.0 候选人规则的适用顺序

1. 识别输入格式和版本的组合,然后选择相应的图表。单身的 `OSTF 6.0.0` 和,`OSTFP 2.0.0` 我指的是 `OSTF 6.0.0` 将此条款应用。固定 5.4 `OSTFP 1.4.0` 和 `OSTF 5.4.0` 将其组合适用固定 5.4 的规则。草案第一版将作为个别版本。
2. 结构限制的原文是固定 5.4 计划和转型记录。 `schemaInheritance` 记录的候选人差异。候选人提交的投票差异 `candidateRestoresBaseline` 按照原始 5.4 限制,适用。将继承的结构应用在差异范围之外。
3. 意义限制继承了固定 5.4 规则本文,并将符合本合同的候选人规格的明确条款适用于所指定的对象。必须满足在方案中可表达的结构和所有者、参考先、完整工作识别等意义条件。SDK 不符合的诊断将独立记录与标准不符合。
4. 在版本间转换中,保持原始识别和完整的字符。活跃文件的参考将重新解决转换的实体成员。如果需要改变输入失去意义,将报告其影响。例如,在 5.4 表达中重新使用 SHA-256 的 Score 作为 6.0 候选人的 Score 的输入将被拒绝,即使文件的版本符合候选人。

候选人分配时的标准URL `publicSchemaNamespaceProposal` 以版名为空间。由候选人创建的计划之间的参考与其名称空间相连,从 5.4 继承的依赖文件 `$id` 全职工作保持。只有相同包装的目录和方案才能解决相关参考。文件名、字节长、SHA-256 和参考文件的确认方式 [候选人 斯基马班德尔](DRAFT_SCHEMA_BUNDLE.md#公開予定の配置と仕様の対応) 跟随我。公开URL的分配、合并和正式发布将以不同的项目记录。

固定 5.4.0 `schema/ostf-5.4.0.schema.json` 和 `schema/ostf-package-manifest-1.4.schema.json` 对试验的位置更改 `registry/native-migration-draft-1.json` 是的 `schemaInheritance` 列入列表。在核心中,系统的识别信息和版本的固定数量会改变,音乐数据的结构会继承。例如 `song` 改變後,遺產檢查失敗。

在《宣言》中,试验的识别信息、共同的ID、通道、长度限制、文件的作用和束缚以及过渡历史的变化。路径限制设置,以避免在SDK和试用方案中出现模糊的解决方案。例如,如果旧版本的保存输入不符合新限制,则在转移时保留原来的路径和字符,而更改名称或参考更新需要明确的转移判断。

来自Manifest的会员参考要求与真实名称完全一致。例如,ZIP。 `score.json` 如果是宣言。 `Score.json` 经过结构测试,但两SDK `SDK.INVALID_MANIFEST` 返回。Unicode 15 的案例文件夹用于确定名称冲突。

存储在 UTF-8 的 NFC `café.json` 可以用相同的标签来参见。如果用 ZIP 名称分解的不同标签,则在下载时将其定义并不接受。 `SDK.INVALID_PACKAGE_HEADER` 返回。相同的ZIP `Straße.bin` 和 `STRASSE.bin` 同样的诊断也被拒绝,因为Unicode案例福尔德之后的名称碰撞。

`music/score.json` 父母的导演是沉默的,空的。 `music/` 可以作为输入说明。与父母相同的冲突识别密钥的常规文件(例如 `MUSIC`如果有的话,请阅读包装。 `SDK.INVALID_PACKAGE_HEADER` 返回。

`tools/check_native_draft_schemas.mjs` 将固定文件的长度与SHA-256相匹配,并检查生成结果的差异和记录。差分簿记录列出的位置的变化。位置分配的含义、参考点一致性、资产的完整生计和历史的独立上传限制,以SDK测试和合适性案例进行评估。

<a id="coreとmanifestの原典対応表"></a>
### Core 和 Manifest 的原始回应表

以下要求ID是使用D6-106的开发参考名称。5.4.0 路径是固定分配 ZIP 中的相对路径,差异的适用范围仅限于 6.0 候选人。

| 需要ID | 固定 5.4.0 的原文 | 6.0 适用于候选人的规则 | 判定例子 |
|---|---|---|---|
| CORE-VERSION | `schema/ostf-5.4.0.schema.json` 是的 `/properties/version/const`、`docs/PACKAGE_AND_MIGRATION.md` §1 | [斯基玛继承](#coreとmanifestのスキーマ継承) 使用候选人版本的定数。音乐数据的结构继承。 | 在相同的Score数据中,选择适合每个版本的结构测试。 |
| MANIFEST-SCORE | `schema/ostf-package-manifest-1.4.schema.json` 索引宣言,`docs/PACKAGE_AND_MIGRATION.md` 第1条第5条 | [候选人版合并](#版とスコープ) 并将活跃Score的完整比特合并结合起来。 | Manifest 2.0.0 拒绝输入,宣布 5.4.0 的分数是活跃的。 |
| MANIFEST-BINDING | `docs/PACKAGE_AND_MIGRATION.md` §3 | [资产的完整性和束缚性](#素材の完全性と束縛) 按照,将目标文件、资源类型、资源ID和资产相匹配。 | 即使存在同名资产,如果没有明确的束缚,就不会引导连接。 |
| MANIFEST-SUPPLEMENT | `docs/PACKAGE_AND_MIGRATION.md` 第2章 十 | [随意补充文件](#任意補足文書) 适用,并保留在转会时,包括不符合文件。 | 未知的必备文件保留转移,并保留原件可恢复状态。 |
| MANIFEST-HISTORY | `docs/PACKAGE_AND_MIGRATION.md` 四、八、十条 | [宣言的历史区](#manifestの履歴領域) 以 ZIP 存储历史,[反向投影](#現在の試作ostfpの54への逆投影) 以恢复的结果为主。 | 编辑后的标题反映在逆投影中,在元ZIP的恢复中,转换前的字符将返回。 |

例的执行基础是通过候选方案审查、两SDK的合适性测试和固定可携带DSP案例的转移、投影和恢复进行跟踪。此符合表是现有规则的索引,并且不会对图表或保存版本进行更改。

<a id="有限visitの順序"></a>
## 限量Visit的顺序

播放前提的视图与Visit Part的角色,视图时的Source Tick有效 `playingRole`按 Track 的默认角色顺序应用。要将 Visit Part 与比赛时间相关的角色列出,则在同一跟踪上明确取代相应的方向。更换仅适用于其Visit,而其他Visit则将重新评估相同源位置的Direction。角色列不会编辑或重生现有笔记。

试用转向核心和投影到5.4的Visit序列和每个 `ordinal` 保持它。例如,序列中的序列数。 `[1, 0]` 但是,转型不会改变序列。如果在 Generation Exchange 中解决了 Performance Tick 范围,则不连续序数的计划范围将未解决。

在转移到候选人和投影到5.4中,每个Visit的部分声明、跟踪 ID、实现方式、角色和方向替换的序列值都保持不明确。例如,0 到 480 Tick `playingRole` 如果您将其替换为第一个Visit,并在下一个Visit宣布空的替代点,从480 Tick开始,则将其保持在原始跟踪和源时。这些声明在演奏中反映的处理将与阅读和投影分开进行验证。

在Generation Exchange 1.1的Submit测试中,即使插入安卡指的是第一个Visit,则检查了包括后续Visit在内的整个计划的序列数量。例如,有2次访问。 `[1, 0]` 但是,你可以解决第一次访问的开始点。`[2, 0]` 同样的起点。 `unresolved` 和报告。

固定 `ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` 继承半开放间隔和单一Visit的限制。如果是960 Tick的边界,请参观前的Visit `[959, 960)` 接下来的访问 `[960, 961)` 可以解决范围,以便与报价的最高时间限制进行比较。已指定前访问。 `[959, 961)` 但是,要越过边界,报价就决定了时间限。 `unconfirmed` 和报告。在测试例中,提交一个比1 Tick 更短的顶限,如果可以解决 `incompatible` 和区分。

如果您将相同的Visit区域连接,则将选项范围和重复部分返回每个源区,并在每个位置上以有效的速度计算实时。例如,在 960 PPQ 中,60 BPM 的背部部分先播放960 Tick,前部部分 120 BPM 中播放480 Tick,240 BPM 中播放480 Tick,总时间为1375 秒。如果最高限度为1375秒,则没有提到时间限度,如果最高限度为13749秒,则没有提到最高限度为13749秒。 `incompatible` 要做。这次访问 `[480, 1440)` 时间为0.75秒。

试用SDK的报价合并确定了时间限制,然后确保所有源区之间有有效的起点速度。如果第一个速度指定为480 Tick,则包含从0 Tick开始的区域范围 `unconfirmed` 要做。这个判决不符合区域连接顺序。480 Tick 开始的部分范围可以使用此时启动的速度。

固定 5.4.0 Core `#/$defs/performanceVisit` 和 `COMPLETE_MANUAL.md` 继承其规则。试用会议准备和固定 0.7 事件的位置检查,Visit `ordinal` 确保从 0 连续,并且不会重复,然后按顺序计算Performance Tick。例如,序列 `[ordinal: 1, ordinal: 0]` 顺序,首先要重生。 `ordinal: 0` 是他的访问。缺点、重复、范围之外 `SDK.INVALID_STRUCTURE` 返回。Score 的原件保留。

<a id="素材の完全性と束縛"></a>
## 资产的完整性和束缚性

資源ID的有效範圍是宣言原文。例如,Core和Expression的两面。 `bound-resource` 即使宣布,每个人都可以将不同的资产绑定起来。束縛品種與宣言元的作用相一致。以核心的路径 `expressionResource` 如果您指定,即使包含相同 ID 的Expression 文件在包内存在 `SDK.INVALID_MANIFEST` 返回。

多个资源 ID 可以参见相同的资产 ID。例如,如果相同的Expression文档中的两个资源共享一个JSON资产,则从文件通道、绑定类型和资源ID的每个组中解决相同的资产字符。如果重复同一组,则将分配的资产 ID 相同。 `SDK.INVALID_MANIFEST` 返回。

表达式 `resources[]` 固定 1.0.0 的。 `#/$defs/Resource` 从 `mediaType`、`byteLength`、`sha256` 要继承。例如 `expressionResource` 连接 JSON 资产时,文件侧的媒体类型、长度、SHA-256 与资产相匹配时将返回实际工作。只用表达式的媒体。 `text/plain` 如果改變,或增加一比特的長度,構造效應 `SDK.INVALID_MANIFEST` 返回。

`coreResource` 解决方案是使用Score的会员通道,连接种类,核心资源ID组。例如 `uri: "logical-source.json"` 其資源 `media/data.json` 将资产绑定后,SDK 将返回该资产的全部资产。以核心 `sha256` 如果有的话,将与Manifest的资产相匹配。如果不同,即使资产本身与Manifest相匹配 `SDK.INVALID_MANIFEST` 返回。继承的核心 `#/$defs/resource` 它不宣布媒体类型和长度。持有兩項目的補助文件的資源,應根據相應補助文件的規則進行檢查。

资产的完整性测试会识别符合Manifest通道的ZIP成员,并将其实际工作长度和SHA-256符合声明。例如,如果将资产替换为相同长度的不同内容,并保持ZIP侧的完整性,但声明的黑客仍然是旧内容,那么两SDK都将 `SDK.INVALID_MANIFEST` 返回。虽然资产本身相匹配,但它却被绑定了。 `resourceId` 如果未在相关文件中宣布,则将返回相同的诊断。

<a id="任意補足文書"></a>
## 随意补充文件

在Manifest 2.0.0中,独立的文件 `supplement` 又是 `metadata` 可以作为包装。描述器具有独特的ID通道,不空的系列名称和版本,会员SHA-256。不要将活跃的个人资料名称用于这些角色。固定版本的Generation Exchange、Efficient Exchange、Implementation Profile、Lite `supplement` 此外,本文的标识和版本也将被列入。收集的组合和预订名称是转账簿 `opaqueDocumentRoles` 是的。

未知的文件可以是双重的。接收者可以保留完整的工作、字符、元ZIP。`required: true` 如果无法理解,则不能表示符合所要求的使用阶段。未知改變的影響編輯/轉移將顯示對象並保留。一般的SDK下载将保留的路径和必需指定路径返回。下列初步草案和限制编辑器仅处理相应文件的组合。

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 和Manifest 1.4区分补充文件的角色和标识符。试用版的活跃Manifest接收的补充文件是随意的 `OSTF-Authored-DSP-Example` 限于 1.0.0。例如 `required: false` 在文档中,这篇文章 `authorship` 但是 `authored-fixture`、`executed` 和 `verificationPerformed` 和一起 `false` 因此,将转移和投影到5.4的补充文件的比特和直播保持。本文的标识人也与宣言一致。

6.0 继承了已知 DSP 操作例的接受条件。相应的曲名编辑和 5.4 投影,保持原始描述和作例的完整字符。如果 DSP 案例是强制性的,或者不符合本文条件,则拒绝。例如,本文 `executed` 但是 `true` 如果 SHA-256 符合本文,则不能作为例子接受。本文中的SHA-256 符合由 ZIP 部署的完整工作。如果没有更改结局,更新声明的SHA-256的候选人Reader `SDK.INVALID_MANIFEST` 返回。

如果未知的家庭或不符合此识别条件的附加文件,转移计划将保留旧ZIP和附加文件,并将其转移到目标通道。 `draft-companion-unsupported` 要报告。不透明的文件,必备的。 `required-opaque-document` 要报告。例如,在宣言中,已知的文本 `{` 在这种情况下,只有宣言的结构通过了计划。评估本条的适用性,双方都拒绝转会。转换评论提取可以获得这些经纪人的目标成员的原生工作和前ZIP的标识符。如果多个对象诊断指的是相同的路径,则将计划的先头相关诊断并仅提取一次。提取的最高限度适用于提取的成员的总工作人数。

明确选择的随机补充文件可在兼容转换时保持为原始 5.4 ZIP 内的历史。選擇與大字母小字母等Manifest的路径相匹配,角色 `supplement` 必须是随意的文件。从转移地点,除了其活跃的描述和成员,将原始ZIP存储在历史上,以完整的工作。其他文件共享的资产也将保持在转会前。从草案转换为6.0候选人时,将被拒绝的文件激活。 `documents` 不要回来,保留旧ZIP。由候选人明确恢复,将返回 5.4 ZIP 的完整字母,包括未解释的数据的补充文件。目前的 5.4 投影将无法将历史中的附加文件恢复到当前的输出。必需的不透明文件不能通过这种方式被排除,并保留转移。

從OSTFP提名回復的前ZIP,`migration.sourceHistoryId` 选择历史输入,`kind: "project"`、`formatVersion: "1.4.0"` 与全职工作识别相结合。将 ZIP 开启到另一个顶端,然后作为包含固定核心 5.4.0 的包装进行测试,然后返回原始字节。候选人的现行编辑不适用于恢复的ZIP。

<a id="manifestの履歴領域"></a>
## 宣言的历史区

候选人OSTFP存储的候选人版本的Snapshot,`kind: "project"`、`formatVersion: "2.0.0"` 以历史ID选择。恢复处理检查外部,并将选择的ZIP的长度与SHA-256相匹配后,内部以独立的ZIP上限作为候选OSTFP进行测试。返回是存储的ZIP的完整工作。原始 5.4 转换器恢复,投影到 5.4,主持人的 Undo 应用程序,每个操作都不同。

在添加检查点时,将输入ZIP的完整字符存储在新的历史ID和通道中。保持现有Score、文件、资产、历史成员,并将Manifest的新历史行合并。如果有嵌入式证据,则在修改Manifest时,其对象也会发生变化,因此如果每个证据角色的新ID被披露,则更新后的历史声明将重新发布,包括证据对象。添加和重新发行反映在一个输出,并确保整个输出可以下载。

`migration` 如果你宣布 `history` 需要的,`sourceHistoryId` 所指的内容必须在历史上存在。例如 `history: []` 和 `migration: {"sourceHistoryId":"missing-source"}` 团队通过结构检查,但两SDK的包装下载 `SDK.INVALID_MANIFEST` 返回。發展時的共通入力 `tools/check_native_draft_schemas.mjs` 他们会组成。在测试命令的第三个论点中指定 Python 运行文件时,同样的 ZIP 将与 Python SDK 相匹配。

`history` 随意的序列,`migration` 它是任何物体。在转换中制作的包装中放置两者。`migration.sourceHistoryId` 指的是前包的历史记录。

例如 `history/source.ostf` 以 `kind: "core"` 可以保存的。这个历史的ID。 `migration.sourceHistoryId` 用于这一用途时，即使通过结构检查，两个 SDK 仍会 `SDK.INVALID_MANIFEST` 返回。可以被指定为转型。 `project` 是的。

历史记录 `id` 在历史集合中的一面。 `path` 是ZIP中的相似成员,`sha256` 和 `byteLength` 是这个真正的职位的认证人,`kind` 是的 `core`、`project`、`generation-message`、`efficient-message` 哪一? `formatVersion` 记录存储的真实版本。 `project` 指的是完全的ZIP。 `path` 不能重复与活跃的分数、文件、资产或其他历史。适用于所有历史记录成员的常规ZIP测试和SHA-256字长的合并。这些不一致或不存在的转换器 ID 被拒绝通过外部包装阅读,在您在历史记录中的 ZIP 打开之前。

历史会员不会在包中的活跃所有者或资产登记簿中注册。如果要查看参考,则只在接收者选择的对象上开放。不会自动部署历史的ZIP,也不会重新发送内包的工作。新包不能将自己视为历史。

将其转移到原始恢复的历史ZIP的档案长、开发长、会员数量的最高限度与外部OSTFP开放的最高限度独立。例如,如果在转移到固定例03之后只改变Manifest的标题,恢复结果将与更改前的固定ZIP和比特单元相匹配。5.4 的投影将输出更改后标题,并报告错过的历史ID。如果您将历史恢复的顶限降低,则打开相同外部OSTFP,则恢复 `SDK.RESOURCE_LIMIT` 返回。

历史记录的路径遵循常规会员名称规则。已预订 `mimetype` 和 `manifest.json` 包括,使用Unicode 15的比较密钥继承了路径冲突,并使用完全符合实用任务的会员名称。例如,候选人的活跃分数。 `score.json` 如果是历史护照。 `SCORE.JSON` 被拒绝作为冲突。即使有不同的路径的历史,也不能共享相同的历史ID。外部 ZIP 和历史的包容关系的确认是包装的验证义务,历史领域的检查不会检查输入器的格式或版本。

例如,历史。 `project` 声明,如果实际工作长度和SHA-256相匹配,则在正常下载中保持历史成员。明顯的 5.4 原始恢復,如果歷史的宣言版本是 1.4.0 除外。 `SDK.UNSUPPORTED_FORMAT`如果声明是1.4.0,但内部的ZIP则是另一个版本。 `SDK.INVALID_MANIFEST`要让会员作为ZIP打开。 `SDK.INVALID_PACKAGE_HEADER` 返回。在忽略历史的现状投影中,这些成员不会分散,而会报告对象的历史ID。此区别也适用于候选版本。例如,如果历史记录声明为1.4.0,而实体为2.0.0,则外部候选人读者将保持历史记录的完整字段,只有历史记录恢复会报告版本的不一致性。

`migration.sourceHistoryId` 我要参见。 `project` 这是转换前的ZIP的完整工作。您不需要将原始ZIP中的历史重新创建到个别的原始历史。如果现有要求或候选人依赖于其他外部成果,则将其可用性分别记录。

<a id="変換手順と失敗"></a>
## 转换过程与失败

如果 5.4.0 的评分没有特殊轨道,并且在核心的歌曲和歌曲参考中出现不一致,则转换前测试将报告“vocal-references-unverified”。在包中返回对象的Score护照和参考诊断。如果您可以识别参考字段,则将返回真实的 JSON Pointer。保留转换,直到可验证适用性,并保持输入的完整工作。例如,VocalPerformance指示非语音簿的ID的输入不会转换版本字符串。


包装的初步转移判断,Manifest `documents` 将所有内容报告为外部。包括任何未知的文件,以免在转移时被处理在6.0中的未确定的声明。历史会员的职务合并应对被召唤方以最高限度提取的会员进行,并将其与整个历史结构和参考检查相结合。

1. 在转移前检查中,确认原始工作、版本、必需依赖。未知的必备所有者,未解决的资产,如果有活跃的新版本未定义的个人资料,报告其位置和原因。
2. 创建一个新的分数作为另一个字符串,保持音乐的ID,手表,单元和未知的任何数据。影响活跃意义的变化,说明了反应。
3. 根据新活跃文件所需的 pin 按顺序计算。相同内容的资产保持原始工作和代码,并将新代码添加到重写的Score文件中。
4. 未能将旧Score 和其 PIN 的文件或通知转换为新 PIN 以保存为过去记录。转移史将保持旧工作。
5. 检查完成的新ZIP,接收新全标识符和转移报告后将其交给用户。不要输入 ZIP。只避免未响应的活跃意义进入历史,而不是互动转变的成功。

单个Score的转换元位将与创建的Score不同。如果要包装,请使用上面的历史规则。逆向的输出能否在标准版本中单独测试每个Owner的含义和pin。

如果 Production 0.7 具有 Audio Model 1.0.0,保存 Render 是空的或未指定的,则音频模型和资产连接通过试验测试将被转移。例如,有分析和音源分解的Production将更新外部版本和Score pin,而Audio Model 的 Token 和 Asset 将保持原始。

保存Render的转移需要明确指定。原来的Score、计划、资产 pin 和区域经过试验测试,计划准备好,如果没有扩展到旧的Render,可以发行新的记录。活跃的Score的变化仅限于版本的Token,并保持输出资产和编辑计划。新记录是旧ID和不重复ID,新Score的SHA-256、`stored-output-only` 持有。例如,旧ID。 `migration-render-1` 如果是新候选人。 `migration-render-2` 走向前进。

Render 的存在 `extensions` 使用结构,`org.ostf.render-migration` 版的 `1.0.0` 為 `sourceHistoryId`、`productionPath`、`renderId`、`scoreSha256` 要记录。参考历史是原始的完整ZIP,不会改变旧Render和pin。此记录表明,已有音频重新使用的转换,另一个处理系统的音频重复性仍然未经验证。历史参考将由使用方指定上限。

转移证据的合并将现有Production的指定Render作为起点,并将参考历史ID与Manifest的直前转移元进行比较。从开启的原始ZIP以试用Writer相同的规则重新配置Score和Production,并将两份文件的完整字符识别器和Production asset 连接的 SHA-256 长度进行比较。例如,如果只改變 Render 筆記,更新 Manifest 的 SHA-256 ,現在的文档也會與原來的轉移输出相匹配。成功时,返回旧的Render ID和历史和输出资产的标识符。

Validator 只在一个独立的上限上打开前 ZIP 仅一次,适用于明确的 Render 转换证据。诊断包括对象成员和JSON Pointer。转移参考值是Production的扩展字段,历史ZIP问题是Manifest的历史输入,整个文档的比特差异指的是该文档的路径。

单曲转换的试用范围可以下载为Core 5.4.0,以解决歌曲的旋律和语音参考,`resources` 是空的Score。如果有资产声明,需要包路线或未来的单一资产解决协议来处理解决方案的证据。单个试用阅读将与资产解决方案独立,保持原职。转换结果将包含源和输出的完整工作识别。

<a id="アクティブコンパニオン移行の設計案"></a>
## 积极的合作伙伴转型设计

5.4.0 的 `schema/ostf-production-session-0.7.schema.json` 是Score。 `formatVersion` 以 `5.4.0` 要固定。`schema/ostf-musical-expression-1.0.schema.json` 和 `schema/ostf-portable-dsp-1.0.schema.json` 為 `productionSha256` 有。正确的顺序是确定Score的完整字符,确定Production与新的Score pin,然后确定Expression和DSP依赖于Production,然后更新Manifest指向每个成员的日程。例如,当 DSP 引用 Production Asset 时,旧的 Production 存储在旧的 ZIP 中,而活跃的 DSP 则与转移后的 Production 连接。

`OSTF-Production-Session` 试用版是 `0.8.0-draft.1` 要做。将其转移到旧版本0.7.0的结构,`profileVersion` 和 `score.formatVersion` 将定数替换为试用版。Manifest 文件宣言也使用相同版本和实用 SHA-256。Score 文件 ID 和修改 ID,Production 的路径和 ID,资产的连接保持。`audioModel` 支持源、对象、波形描述的下载,从原版自动转换将继续单独考虑。不是空 `hostExtensions` 它是试验的外观。`portableDspGraphId` 如果有的话,需要相应的图表的存在和DSP的Production pin。

`OSTF-Musical-Expression` 和 `OSTF-Portable-DSP` 各自的 `1.1.0-draft.1` 要做。将其转移到 1.0.0 版本的结构,并更新版本和Score pin。`productionSha256` 如果宣布,转移后更新到SHA-256的生产。文件宣言的顺序保持。表达式 `extensions` DSP的文件和图表扩展需要单独考虑。

Expression 报告如固定例子03 `basis: "authored-fixture"` 如果不提到证据资产,则可以通过试验转移保存。报告 ID 是一致的,可以解决参考的Interpretation 和其 Lane,每个Mapping 都有一项评分,并检查评估贡献的 Lane 是否包含在 Interpretation 的输入 Lane 中。报告和解释的字符保持,建议值不适用于Score。实施报告和有证据的报告需要另一个转会协议,以确保原始执行对象和证据的起源。

DSP的 `renderAlternatives` 是的,`relationship: "unassessed"` 和 `basis: "authored-fixture"` 可以保持联系。检查生产 pin、设备、图表、频道、区域、Tick 范围和附带音频资产,并保持现有存储选项和音频字符。固定例05 `retained-region` 转移后还留在保存选项中。因转换而不会出现雷达或音效等值的声明。

在其他公司的路径中,还将确定每个新版本的识别符和可接受的组合。如果您无法确定保存的列表或生成轴承的含义是否会保持在新版本中,则保留旧ZIP并将其报告为阻碍活跃转移的因素。

<a id="コンパニオンの原典対応表"></a>
### 公司的原始反应表

固定 5.4.0 的角色和参考原文 `docs/PACKAGE_AND_MIGRATION.md` §2、§3、§5 和各角色的固定方案。候选人和活跃的六个角色版本,转会图书 `companionVersionTransitions` 与候选人Manifest·佩洛德的固定数量相匹配。

| 角色 | 固定版本 5.4.0 | 6.0 候选人版 | 候选人确认的条件 |
|---|---|---|---|
| `productionSession` | 生產會議 0.7.0 | 生產會議 0.8.0 | 将活跃的Score版本与完整的Bit识别符合并,并以宣布的束缚解决资源。 |
| `expression` | 音乐表达 1.0.0 | Musical Expression 1.1.0 | 将 Score pin 和 Production pin 连接到现有成员。固定例03的保留条件符合上述报告规则。 |
| `dsp` | 移动 DSP 1.0.0 | 移动 DSP 1.1.0 | 符合 Score・Production pin 和 asset 参考,并适用固定例04・05 的保留条件。 |
| `distributedSession` | 分布式会议 0.7 | 准备分布式会议 0.1.0 | 将准备好状态与候选人Score束缚。固定 0.7 的现有会议可转换[版与斯科普](#版とスコープ)跟随我。 |
| `generation` | 音乐 1.1.0 | 包装证据 0.1.0 | 過去的生產要求和結果將與原始對象結合並保持。如果要创建候选人的证据文件,应明确现有对象。 |
| `reproducibility` | 可再生性 1.0.0 | 包装证据 0.1.0 | 保持过去的主张和观察与原来的对象联系在一起。候选人的证据表明现有对象,仅保留不显示执行结果。 |

例如,如果候选人Production和Expression分别经过结构测试,而Expression 的任何Production pin 都指向旧版本的完整字符,则作为一个活跃的候选人包,它会失败的意义测试。答表是现有候选规则的索引,不添加版本或保存格式。

<a id="生成と再現性の証拠"></a>
### 生產與再生性的證據

Generative Music 1.1.0 的 `contexts` 是的 `projectResourceId` 和 `scoreSha256` 持有,按需要 `productionSha256` 也持有。固定案例10的要求是原文,固定案例12的候选人是原文和输出文脈。转移后只更新外部Score pin,将过去的要求和候选人与当前状态混淆。如果您将要求应用到新的状态,则确定新的背景,并明确创建新的要求。过去的候选人和评分将保持在原目的上。

创建新的关闭背景的设计,固定 5.4.0 `COMPLETE_MANUAL.md`继承了“3.2 History-free context snapshot”的依赖条件。在Snapshot中宣布的资产通过内部连接解决,`externalAssets` 放弃或放空。父母任意部分资产的描述留给父母。在固定例10中,如果只添加到内部的随机资产,并与外部的SHA-256更新长度,也不能被视为关闭的背景。可以保存原始通讯记录和转移元ZIP。

可重复性 1.0.0 `claims[].subject` 随意的。 `reference` 表明证据的对象。固定例子09 `observations` 与原来的主张相连。如果你提出新的状态,你会揭示新的对象,并获得对象的证据。即使在历史上查看以前的声明和观察,但在新的状态下验证结果不会改变。

试用 SDK 将包含两份文件的包装转移到活跃的转移 `draft-evidence-reissue-required` 返回。存储在历史上的旧包装,是使用方的 `project` 只在指定记录的ID和另一个ZIP上限时打开。确认原来的Manifest 1.4.0,并在该包的文档通道和附带图表中获取证据。没有处理从包装包中发送请求或将候选人应用到现行包。

<a id="新状態の束縛を作成する試作プロファイル"></a>
### 创建新状态连接的试用文件

包装中的试用文件 `OSTF-Draft-Package-Evidence` `0.1.0-draft.1` 是角色。 `generation` 和 `reproducibility` 每人最多可提交一份。`subject` 这是一个宣言。 `documents` 从这个家庭的描述单独删除的JSON对象。相应其余的描述符的顺序、得分、资产、束缚、历史等值。文档的 `id` 与Manifest的描述相匹配。为了将自己和其他人的证据文件的描述子从射影中移除,可以随顺序添加生成文件和重复性文件。例如,在提前添加分布式会议的包中,该描述将被列入两份文件的对象。如果要改变对象的值,则将创建新的证据文件。计划是 `native-package-evidence.draft-1.schema.json` 参见。

此包内文件是记录对象,生成文件不存储要求或候选人,再生性文件 `assertion` 是的 `unknown` 要做。5.4 的原始执行、候选和观察保持原始成果和历史。

宣言的 `title` 在修改的试验处理中,将未使用的ID在存储的每个证据文件中明确并重新发行。在更改后,重新配置Manifest的对象,同时保持证据文件的路径,更新Manifest的文档ID和目录。Score 和其他 ZIP 成員保持原任工作。与结果一起返回完整的ZIP和旧证据文件之前编辑。例如 `context-bound` 从 `context-reissued` 重新发布将符合新包的标题。得分的 `song.title` 如果要改变,则需要另一个操作。

得分的 `song.title` 在编辑操作中,只取代现有字符串的托克,并保持Manifest的标题。以 Score、Production、Production 引用的Expression、DSP、Manifest 的顺序确认对象,并在更新后从Manifest 射影中重新发行证据文件。Score 文件 ID、修改 ID、历史和资产保持。如果有文件需要单独确认参考原始标识符,如已准备的分布式会议、表达报告、保存的列表或扩展,则拒绝编辑。保留旧ZIP,然后重新阅读新ZIP。

试点评分的副标题可以用字符串添加或更换,并以明确的null删除。将与标题相同的参考更新和证据重新发布。没有保存Render的Audio Model将保持为已验证的文件,并更新生产的外部Score参考。如果包含保存Render,则在Manifest的标题编辑中可以保留Score和Production的完整比特和Render历史参考。如果没有嵌入式证据,新证据文件ID的指定将是空的。

保存Render的Score标题和副标题的更改需要明确的重新发布指定。对象是已测试的准备计划的Render,Render的扩展仅限于试用的Render转换和Score编辑的起源记录。旧记录存储在编辑前的完整ZIP,并将其ZIP `kind: "project"`、`formatVersion: "2.0.0-draft.1"` 添加到历史的成员。现有的 `migration.sourceHistoryId` 它将继续指向原来的转变。

新 Render ID 使用编辑前 ZIP 的 SHA-256 序列创建,以避免与现有 ID 发生冲突。与新SHA-256的Score `stored-output-only` 要记录。扩展 `org.ostf.render-score-edit` 版的 `1.0.0` 是的 `sourceHistoryId`、`productionPath`、`renderId`旧的Score `scoreSha256`编辑对象 `field`（`title` 又是 `subtitle`)有。出力资产的再生不会发生。编辑后,可以通过阅读测试确认现有参考可解决。打开旧ZIP时,使用另一个ZIP上限。

根据重新发布的证据,仅将宣布的字段应用到编辑前Score,要求现有Score和完整的Bit ID相匹配。按照相同的重新发布规则,重定义Production,并将包括旧Render ID、旧Score pin在内的完整字符识别器和Production asset绑定器进行比较。例如,如果您将标题和副标题同时更改的内容记录为一个标题编辑,则会失败。还检查现有历史记录和转移元参考的保持。

多个阶段的合并从指定的Render向前的历史顺序,适用段数、历史ZIP的累积大小和累积分布量的最高限度。例如,如果在编辑标题和副标题编辑后返回 5.4 转换器,则将编辑为 2 个阶段,转换为 1 个阶段。5.4 到达,在没有源链接的记录中结束,区分中断。在中断时,返回中断的步骤和中断位置的文档通道JSON Pointer。

當地實驗 `OSTF-Draft-Evidence` `0.1.0-draft.1` 是指定的包装的外部文件。形状是 `native-evidence.draft-1.schema.json` 参见。通话方与新ID `generation-context` 又是 `reproducibility-claim` 要明示。试用SDK 重新测试 ZIP,并在外部的完整 ZIP 和 Score 的 SHA-256 和 比特数量 `subject` 要记录。通过对 ZIP 的完全目标,指定具体成果,包括生产、表达、DSP、资产和束缚。用同一音乐内容重新压缩的作品也将成为另一个对象。对 ZIP 的内部会员存储需要另一种不自我参考的识别方式。

随意的 `historicalSource` 在 ZIP 中。 `project` 记录历史记录的ID和完整的字符识别器。这是将旧ZIP视为基础资料的指南,并且没有添加新的对象执行证据。例如,如果您从试用ZIP中创建一个背景,其中包含固定例10的历史,`subject.artifact` 现在的ZIP`historicalSource.artifact` 指的是固定例10的完整ZIP。重复性要求的初步值 `assertion: "unknown"` 设置它。发行要求、候选人、主张的根源和观察的活跃档案需要单独定义。

验证适用于外部文件和对 ZIP 的各个指定上限。拒绝 JSON 重复密钥,并将文件的值,除了顺序和空白,与重新计算的束缚相匹配。未知的字段、未经授权的声明值、ZIP、Score 和历史识别符的不一致性失败于验证。保持在成功时获得的JSON的旧工作。

<a id="アクティブな要求と結果の設計案"></a>
### 积极的要求和结果设计

候选人OSTFP作为生成输入的主持人,Manifest `generation` 通过角色与调用方选择的 ID 确定当前上下文。在 Package Evidence 0.1.0 中， `generation-context` 和那 `subject`检查得分、同包文件、资产的束缚,并保留输入确认,如果已知资源或必备文件有未解决的依赖关系。与历史中的同名文件 `reproducibility` 角色是选择的外在。

接收的主持人可以记录背景文件和外部OSTFP的每个完整字段的SHA-256长度。在同一输入重新启动工作时,指定原来的OSTFP ID 并重新检查。例如,即使只有Manifest的终端修正,需要相同档案的要求 `SDK.STALE_ARTIFACT` 返回。这是一个本地的输入测试,发送的历史、资产的选择、生产的执行、结果的采用分别以不同的操作处理。

生成要求的输入已被验证 `generation-context` 使用新的要求ID。5.4 的 `baseContextId` 编辑范围的合同,只能写出所指定的对象。受保护的对象和专门观看的附近背景不扩大可行的范围。手表、点数范围、对象ID和参考资产在当前背景下解决。在发送之前,重新检查相同背景的字体识别器。

外部的Context证据的创建和验证与试用ZIP和Score以及指定历史成员的识别符相匹配。在要求的基点或作为结果使用的阶段,试用SDK将进一步检查外部资产、无关声明、不可解释的必备文件和未解决资产的使用。例如,任意外部分资产留下的ZIP也可以记录识别符,但使用这些证据的要求和结果 `SDK.UNRESOLVED_RESOURCE` 要是。合并包括历史ZIP的标识符,适用于当前成果的内部依赖。线路形状和版号不变。

`OSTF-Draft-Generation-Request` `0.1.0-draft.1` 它的形状是 `native-generation-request.draft-1.schema.json` 参见。`baseContext` 具有背景 ID 和接收 JSON 的完整字符识别器。在第一次实施中,`scope` 现有 Core Track 1 件,Score Tick 手表和真实的Score PPQ,半开放间隔 `[startTick, startTick + durationTicks)` 要记录。终点低于最大安全总数。无法从现有笔记的最后位置进行编辑的终端。例如, `lite.melody` 對 Track `startTick: 0` 和 `durationTicks: 480` 它不包含Tick 480。要求的验证与生产结果的编辑范围测试不同。

结果保留要求ID和原文的标识符,并将输出文脈分开宣布。候选人的接收、输出包的合并、编辑范围的检查、招聘分别明确。固定例12中的评估和重复性主张将留在各自指定的原始成果中。对新候选人的要求,应有相关的出力和基础应对新。由于试验外部文件可以创建或验证,因此没有推测生产的执行或候选人的招聘。

试验结果文件 `OSTF-Draft-Generation-Outcome` `0.1.0-draft.1` 需要,原文,输出文脈,每個都有自己的ID和完整的字符識別。原、输出包单独检查,并对各个内容进行调整。原始和输出的背景ID不同,包装的完整字符识别也不同。要求的 JSON 重新配置后,识别器会改变。计划是 `native-generation-outcome.draft-1.schema.json` 参见。

在接收前的差异测试中,将相同ID的前后跟踪、剪辑和笔记结合起来。第一個實施對象是編輯在Clip內的Note,在變更之前,相同位置和長度。笔记中的Score Tick 范围需要添加Clip StartTick和Note的Clip内开始Tick。添加是新的范围,删除是旧范围,更新确保两个范围都完全包含在要求的半开放间隔。例如,笔记 `[320,560)` 如果有的话,`[0,480)` 我不能改变这笔记。对于其他 Score 跟踪、手表、时间线、参考地点和其他包装成员的更改,需要适当的检查合同。只有在文件的照顾下,就不能通过这种差异检查。

试用的分数差异测试应对非负面的Clip内启动位置和正面的Tick长度、全数MIDI点和任何笔记上的速度的Note的添加、删除和更新。保持未修改的 Notes 的详细字段。出于剪辑范围之外的笔记、有更改对象的详细字段的笔记、存在的笔记的相对顺序的变化,将不受此测试的约束。测试结果仅限于Score,而其他ZIP成员和Manifest的差异需要另一个测试。

在试用包区分测试中,将前后会员护照集与Score护照相匹配。在 Manifest 中,只有Score和目标伴侣的Dajest可以改变。該合作夥伴將與完全的字符串相結合,可以從接收前文件中取代Score pin和現有的Production pin。其他成员将保持其原始工作标识符,包括资产、历史和附加文件。在有活跃的合作伙伴时添加或删除笔记,或者在有报告或存储的日历时更改笔记需要更新依赖的额外合同。

招聘时,使用方明确选择的候选人完成包区分检查,确保现有的ZIP识别符与已测试的原来的ZIP识别符相匹配。永久仓库的现值与候选人的转换进行相同的原子操作。如果另一个变化被反映在前面,则不适用候选人,并重新开始对当前值进行测试。同一招聘要求的重发,只要是同一原、候选和结果文件的标识符,可以返回现有应用结果。

两个SDK的本地实施使用现有条件检查点商店。查点是四位大印第安人的头长。`OSTF-Draft-Adoption-1` 显示的 JSON 标题,完全由 ZIP 组成。标题包含采用ID和前ZIP、候选ZIP和结果文件的标识符。商店的名称空间为每个项目提供,初步化仅允许在未创建时。指定已比较的现值的存储调整,更新整个检查点。如果确认回复已停止,将保存内容重新阅读。当无法确认保存时 `unknown` 返回,并在同一操作中不再发送。

第一版的包装转换器将Score的版本字符串的位置定义为JSON。Score 的其他 比特和 资产 保持。在 Manifest 中,只修改版本、Score的直播、历史和转变原始参考。使用Stored ZIP32进行测试。如果会员数量或尺寸不达到呼叫方的顶端,则不会返回输出。历史保存站应避免与现有成员发生冲突。

<a id="照合例"></a>
## 看例子

固定例10的原始ZIP是21,793位,SHA-256位。 `314929837f4ab1940016f8d1416d0f1395e8f410bbc7064a97aec007f5781873`是的。如果将其保留为历史成员,则历史的标识符将是相同的值。固定例10有活跃的 5.4 伴侣,因此无法确定在上面的初步试验范围内可以继续移动。需要确定和验证符合的新档案和pin规则。

<a id="単体coreの54への逆投影"></a>
## 单核心 5.4 的逆向投影

包括 Special Tracks 的 Score 在输入试用转换时和 5.4 反射时,将继承的 Lyrics 文档、Voice、VocalPerformance、Chorus 参考和 Core ID 冲突进行测试。声明顺序和ID保持,没有纠正冲突或声音分配的猜测。可以从 OSTFP 的过渡历史中恢复原来的完整 ZIP。

试验转移的预测,如果Score的Special Tracks测试失败,保留原始比特识别和包装测试结果,并将Score通道和SDK诊断纳入转移阻碍因素。

针对固定 5.4.0 的核心方案和可返回参考意义的试点分数。SDK 将适用于 5.4 候选人现有过渡前测试和顺序转移,并将输出,只要输入试点以完整的字符重复。例如,如果路由版本字符串通常标记,则保持其他JSON字符串。在顺序转向中无法重复的试用版的埃斯凯普标记不符合。5.4 侧版字符列将达到 5.4.0 的标准,并且不会恢复到以前 5.4 原文中使用的版本的标签。有权威的旧ZIP的提取和现有多文档在旧版本中使用的反投影是单独处理的。后者需要重新配置文件和资产的联系,并诊断旧版本无法表达的功能。斯基玛没有变化。

<a id="現在の試作ostfpの54への逆投影"></a>
## 目前的试用OSTFP 5.4 的逆向投影

使用固定 5.4.0 的Manifest 1.4.0 和活跃的Production 0.7.0、Expression 1.0.0、Portable DSP 1.0.0 连接。例如,Expression 的productionSha256 指的是投影后 Production 的完整字段。SDK 将更新 Score、文档、Manifest 的相关版本和黑客,并将资产和任何相应的附加文件保持在完整工作中。试验独特的历史和转移参考不包括在投影先,并以结果报告历史ID。原来的试用ZIP保持在结果。如果有试验生成或重复性证据,则默认拒绝。试验预备会议可以重新发布,如果有明确的参与者表。输出将通过 5.4 包阅读和现有转移合格性测试。继承斯基马没有变化。

固定 5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 跟随,将准备好计划的保存 Render 重新连接到投影后SHA-256 的评分。输入、输出和设置的资产保持原始束缚和工作。添加新的Render ID和stored-output-only,并在org.ostf.render-baseline-projection 1.0.0 的数据中记录 sourceArchive(原试 ZIP 的 SHA-256 和 byteLength)、productionPath、renderId 和 scoreSha256。例如,在编辑的Score的Render投影时,即将到来的ScoreSha256指的是试点Score,而Render本体的ScoreSha256指的是5.4 Score。已知的转换和Score编辑历史将留在准确的试用ZIP中。未知的Render扩展或未准备的计划被拒绝。使用 5.4 的扩展格式,没有计划的变化。

在独立合并中,请先确认被召唤方交付的试用ZIP的完整字符识别,然后将Render参考与相关资产进行比较。SDK 将对提供的 ZIP 进行反射,并将 5.4 侧会员集合和每个会员的完整工作识别器结合起来。包括资产的束缚在内的Manifest也符合。例如,如果 ZIP 会员的排序被接受,并在投影后更改 Manifest 的标题或资产,则将返回相关路径。两者均设定不同的ZIP上限。未经 ZIP 获取或保存音频的验证。

一括照合是指向相同供应元ZIP的投影来史的目标。查找另一个前 ZIP 识别器,并与逆投影结果进行比较。例如,如果更换PCM,并将仅集成5.4包中的黑客,则无法重复原始ZIP的反射,因此不会出现冲击。照明是未来的验证,并且不添加 5.4 图表的变化。

<a id="同梱文書の逆投影を阻む条件"></a>
### 阻止相同包文件的反投影条件

<a id="役割別の変換診断"></a>
#### 其他角色转型诊断

在事先检查中,请通过文件护照返回下列阻碍原因。如果 Writer 因未解决的阻碍而取消转换,则 SDK 将 `SDK.UNSUPPORTED_FORMAT` 返回。已在阅读阶段发现的结构不一致或参考缺陷,应适用该阶段的诊断。

| 角色 | 操作与条件 | 预先检查阻止的原因 |
|---|---|---|
| `productionSession` | 从 5.4 转移,需要保存 Render 或未知扩展的额外判断 | `draft-production-review-required` |
| `expression` / `dsp` | 从 5.4 转移,现有有限重束中无法解释的扩展或保存的结果 | `draft-companion-review-required` |
| `distributedSession` | 不符合符合固定 0.7 文档的准备转换为扫描截图的条件 | `draft-companion-unsupported` |
| `distributedSession` | 5.4 为逆投影所需的准备会议重新发布条件未确定 | `distributed-session-state-projection-required` |
| `generation` / `reproducibility` | 没有明确指示将固定 5.4 的证据转移到当前的Manifest | `draft-evidence-reissue-required` |
| `generation` | 5.4 向逆投影,没有指定将候选人证据的前职位分开 | `generation-subject-reissue-required` |
| `reproducibility` | 5.4 向逆投影,没有指定将候选人证据的前职位分开 | `reproducibility-subject-reissue-required` |

例如,在Manifest上的证据成员的黑客是正确的,证据 `subject` 如果你提到以前的Manifest `SDK.STALE_ARTIFACT` 返回。需要对现有对象进行重新发布。上表中阻碍的原因是TypeScript和Python的转换预测试,Rust的阅读API在同一诊断中报告候选证据的对象不一致。在Render中保存 `draft-production-review-required` 如果返回,评论提取物将返回对象的Production文件的完整字母和原来的ZIP标识符。在抽出中,不会重新发行,抽出的最高限度适用于所要求的文件的完整字母。Render 的清晰重新发行允许,直到相应的存储输出重新绑定。如果未知的Production主机扩展合并,则适用独立的评论条款,并将其保留在同一Production通道上。

在 5.4 包中,有 0.7 固定运行事件,将保留原始 ZIP 和事件文件的完整比特,包括固定分数在评论的提取结果。例如 `sessionStarted` 可以更换UTC的图标或状态修改,并不能作为6.0候选人准备的扫描截图被采用。如果您正在进行固定事件的播放或重组多个时刻的事件列,请遵循固定 0.7 侧合同和原始事件历史。

试验生成和重复性证据是针对Manifest的射影。要将固定 5.4.0 schema/ostf-generative-music-1.1.schema.json 和 schema/ostf-reproducibility-1.0.schema.json 转换为基于活跃的证据,需要对投影后对象的基准和明确的重新发布。固定 5.4.0 schema/ostf-distributed-session-0.7.schema.json 的幻灯片包含Score 文档、修正 ID 和黑客,需要从试验准备状态到旧版本状态的图像,并同时确认对投影后Score的束缚。

如果一个ZIP包含三种文件,则将返回Manifest的三种阻碍原因。例如, generation-subject-reissue-required 包含生成文档的路径、版本和原始描述子位置。这是对同包文档的作用进行检查,整个转换能力由Writer单独检查。斯基玛没有变化。SDK 将无法投影的文档返回,以元 ZIP 的完整字符识别、原始 Manifest 位置、每个文档的完整字符列和字符识别为保存目的结果。例如,如果同一包中有生成和重复性证据,则将两份文件列入原始顺序,并适用于文档字节总额的指定上限。旧版文件的重新发行将分别明确。

分布式 0.7 的固定方案不需要为预备的位置。兩個SDK的獨立發行API,從明確的參與者ID、類型和負責跟踪列表中創建參與者表。确保试验权限者在参与者表中存在,负责的Track在Score中存在,试验扫描和Score被绑定。5.4 Score 与只修改路由版本的预期字符串相匹配。将其SHA-256记录在新准备文件中。例如,选择第二个Visit的试用状态的开始信息将返回API结果。没有位置和时钟信息的旧版本文件不添加Visit位置。将原文和原 ZIP ID 保持在结果中,并且不会进行图表变更。5.4 如果与 OSTFP 相匹配,则保持现有文件 ID、路径和角色,并将 Manifest 家庭视为 OSTF-Distributed-Session-0.7 和 version 0.7。将文件的 SHA-256 和投影后Score 连接重新测试为 5.4 Reader。例如, session/prepared.json 的试用文件将被相同行程的 0.7 文件取代,原始文档字节将保留在结果的原始 ZIP。如果没有明确的参与者表,则返回同样的阻碍理由。在独立合并中,呼叫方将与前ZIP和参与者表单分开。兩個 SDK 都會重新執行反射,包括重新發行,並將 5.4 ZIP 的每個成員和 Manifest 連接到一個完整的工作識別器。例如,当参与者负责的跟踪列表不同时,会报告会议文档的路径中的不一致。如果您只呼叫登记日历,则使用会议日历来确认与独立指定的参与者日历相匹配,以便从 5.4 文档中阅读重复使用的参与者表。

<a id="54逆投影の外部来歴"></a>
### 5.4 逆投影的外部历史

候选人从OSTFP到5.4的投影,Manifest 1.4 将被接受 `onMissing: "warn"` 保持外部资产的声明。未获得资产,保持未解决状态和许可要求。 `onMissing: "fail"` 缺点在阅读时被拒绝,其他投影条件也适用。初步草案的投影和从 5.4 转移的反应范围如往常一样。

使用固定 schema/ostf-reproducibility-1.0.schema.json 的资源,在逆投影的重复光后,将原试 ZIP 源,并将 5.4 ZIP 作为输出记录为外部报告。output dependencies 是指源。兩個資源都有不同的明確的URI和完整的比特識別,報告的Score pin指示投影後的Score。例如,如果包含预备会议,则使用原始参与者表进行重复视图。执行、观察和重复性主张不添加。通过将报告放在 ZIP 之外,避免报告自己的黑客参考。继承斯基玛不会改变。

固定 schema/ostf-generative-music-1.1.schema.json 的 Context 要求音乐状态的 snapshot-project 不包含过去的生成、播放或交换历史。兩個SDK的發行路線將獨立開啟該ZIP,並確認與Score、Production、Expression、Portable DSP有限的同包文件和完全連結。外部文档记录了新的ID、明确的URI、整个ZIP ID、Score和所需的Production的黑客。例如,如果重新压缩与以前 ZIP 相同的音乐内容,则 Context 的资源黑客将变成不同的值。旧要求、候选人和招聘未发出,计划没有变更。在明确的证据保留和逆投影中,在指定的字体上限内,将生成和重复性证据的描述子和成员从 5.4 输出中移除。例如,在 evidence/claim.json 的完整字符和标识符,Manifest 位置保持在结果中,并返回原始 ZIP。其他文档的托克和资产遵守传统的反投影规则。外部来史的发行、Render 个别、单一照合、准备会议照合也以相同的选项重演。如果要重新发行生成背景,将 5.4 输出存储直后,并将其作为一个独立的扫描截图与父母OSTFP相结合。例如,旧生成证据留在旧ZIP中,父母的新1.1生成文件指的是已测试的5.4音乐状态。

相同的API将父母的Score、Production、Expression、Portable DSP 和 Asset Binding 与 Snapshots 进行比较,并将新文件、Asset 和 GenerationResource 的描述添加到新文件中。例如, generation/snapshot.ostfp 将原始的 snapshot ZIP 保持在完整的字段。如果有另一个Snapshot,请检查音乐状态一致性。如果有现有生產文件,否認,並不提前的要求或候選人。输出重新阅读,解决资源,并确保相同的音乐状态。斯基玛没有变化。对于现有生成文档,请检查 ActiveContextId 和 ProjectResourceId 并将解决的 Snapshot-project ZIP 的 Score、Production、音乐文档和 Asset 相匹配。例如,如果没有 generationResource 连接,则将诊断返回 /contexts/0/projectResourceId 在生成文档中。没有生成文件的包将返回absent。外部 ZIP 的结构错误会变成 SDK 错误,并将另一个顶限应用到 snapshots。测试仅限于活跃的音乐背景。

<a id="note候補の保存render依存"></a>
### Note 候选人保存 Render 依赖

遵循 AUDIO-RENDER-01 以便在 Notes 更改后将旧的 Render 插件替换为 Score。预测将返回旧ZIP、新旧Score、旧出力资产的识别符和Render的scoreSha256位置。例如,即使delta 的输出资产仍然留在前 ZIP 中,如果分数不同,则不会有任何理由对现任候选人表示有效性。候选人提出,表示对象Render拒绝。现有合同适用于代码编辑和版本转换时,单独适用。新Score 单独供应的 Render 需要与新Score pin 输出资产的所有者签订合同,以检查全职工作和播放条件。

单独提供的替代Render将以原和候选人在各自的顶限内开放并合并。候选人得分必须符合呼叫方指定的变更后的完整工作。保持生产路径、计划、音频和设置输入的pin、对象区域、模式和段。新Render ID 与旧Render 组不重复,新输出具有与原始不同的资产 ID 和完整的字符识别。例如,可以对旧的delta进行测试。只更新旧工作pin 的案例被拒绝。这项测试是针对选择Render的束缚。候选人全域的差异、语音合适性、招聘认证分别进行。

替代Render的包装差异是指包含完整字符的生成要求和结果,以及在范围内进行Note更新。允许的变更仅限于单一的Render ID、Score pin、Out Source、Out Zone Asset ID、新输出资源、Source、Binding 的每件,以及Production 和Manifest 的兼容黑客。保留旧资产、旧源、其他现有成员。例如,在Production.notes中更改的候选人拒绝,即使所有黑客都被整合。Expression 和 Portable DSP 只允许更新现有 Score 和 Production 黑客字段。例如,Portable DSP 的productionSha256 使用 Production 的完整字符识别器,包括替代Render 和新资产。确保其他文件字符与重复结果相匹配,现有报告和替代列表的文件将被排除在相关范围之外。替代Render的明确采用后,检查包装差异后,确认旧ZIP和当前检查点的一致性。将新旧的Render ID与原、候选、Outcome的完整工作标识符一起存储在接收记录中。同一ID的相同记录可以重新测试,从旧元的新招聘将返回竞争。

在试用途中,将 Reproducibility 文件明确转移到历史,将文件、原始链接和资产保留在原始 ZIP 中。在试用版的现行集合中保持共享资产。新对象的外部证据使用新的ID和unknown,不重新发布旧观测。

原件包的完整字符恢复以 migration.sourceHistoryId 作为起点,将历史识别器与独立的 ZIP 顶端相匹配。共享资产留在现集中的衍生测试中,还会返回存储在历史上的前 ZIP 的完整字符。

试验转移的计划移民只会返回计划,而在同一条件下可转移的情况下,移民移民计划会产生新的成果。可选的历史化在文档护照中明确,将转变元当时的观察和主张视为历史。

试用Converter的Audio Render重新发布需要明确的选项。转移可符合 SDK 的限制条件,可以从重新发行记录中跟踪存储的输出巴特和原始ZIP。

在转移的Render的CLI合并中,可以区分没有记录的情况和存储的比特的历史可以验证的情况。验证是针对保存的成果和历史,不要求发动机重复。

Render 歷史的 CLI 限制了個別歷史的 ZIP 和累積閱讀。即使没有到达固定版本,也将报告已被调整的段落和停留位置,并不会被视为重新排序的结果。

<a id="固定540の証拠文書を含む移行例"></a>
## 包含固定 5.4.0 证据的转移例

在固定例09(Reproducibility)和固定例10、12(Generation)中,通常的过渡前检查与相关文件的通道相同。 `draft-evidence-reissue-required` 要报告。以前的ZIP将保持完整。第09章 打电话,你会说话 `reproducibility.json` 可以透露存储历史的转移。除了 ZIP 项目的活跃文档之外,可以从历史中以字符单元恢复全元 ZIP。第1012章 我选择了 `generation.json` 可以以相同的方式存储到旧ZIP的历史。只有转移到历史文件的资产,除活跃集合外,与活跃文件共享的资产将保持。可以创建新的Context和要求,以便从历史中恢复的固定例12的候选人输出。新要求将候选人输出的SnapShot与转移的成果相关联,原来的父母包、候选人和要求的识别信息将保持为未来历史。要将执行结果作为活跃的证据重新发布,需要对新对象进行观察。

<a id="独立したcore拡張を保持する限定編集"></a>
## 保持独立的核心扩展的有限编辑

核心 5.4.0 `extensions` 保持宣言。试用转向Core和逆投影到5.4的速度限制编辑,在未知的名称空间中依赖范围 `none` 在状态下 `unverified` 对于例子,保持原始扩展字符,包括 JSON 滑板和指数标记。未知的扩展的含义,以及其扩展依赖的对象编辑时的安全性,不能从这条路径中确定。

即使是候选OSTFP的有限曲名编辑和投影到5.4,这个条件的核心扩展保持原始JSON标签。在适当的例子中,包括指数标签和Unicode 轴承的核心扩展在同一个候选人中,即在Manifest宣布的无限制的二进制资产。确保在更新 Score 和 Manifest 的 ID 之后,两位元字符都将保持。

如果真正改名或副标题,`status: "current"` 和 `dependencies.scope: "document"` 如果有核心扩展,则单一OSTF和OSTFP。 `SDK.UNSUPPORTED_FORMAT` 要求确认依赖。由于延伸文本保持,无法在新Score中确认其有效性。相同值的重新指定将返回旧工作。依赖范围的形状继承了固定 5.4 核心,并且计划不会改变。

使用固定 5.4 Core 路径扩展 `legacy33/$defs/ref` 没有将曲名或副标题字段定义为参考对象。例如 `scope: "objects"` 如果只参见现有Track,则曲名和副标题的有限编辑将保持Track和扩展文本。改變 Track 本身的操作,以別途檢查其依賴。

如果在直接的Clip velocity编辑中改变值,`status: current` 和 `dependencies.scope: document` 如果有核心的扩展,需要一个理由可以保持对整个文件的主张。兩個SDK的限制Writer拒絕編輯,包括其擴展的JSON Pointer的診斷。可以通过阅读保存原始。`dependencies.scope: objects` 对于目前有效的扩展,固定Core类型和ID的每个参考单一解决。更改的笔记和其剪辑和跟踪作为编辑的影响范围。如果所有引用不在其范围之外的 Notes Clip Track 或 Section Chord 未在编辑中进行更改,则将扩展保持原始字段。任何一意可解决的要求,参考的不足、不透明度、影响范围之间的交叉以及其他参考类型都被诊断为需要审查。固定核心 5.4.0 的有限笔记分配也适用相同的条件。即使第一個零件將原來的Note ID交付,但依賴於分割前的Note也需要評論。分区对象之外确认的扩展内容将保持旧工作。在明确选择的Comp输出速度变更时,对目标输出笔记的依赖需要评论。只解决旧Take的笔记没有变更的参考,即使笔记链接连接两者,则保持其参考和扩展的字符。Manifest 1.4.0 的有限OSTFP存储路径,在重新连接和重新加载Score时,也会获得相同的Score输出。独立的本地资产将保留在原职位。在包含 Production Session 0.7.0 的路由和混合器自动化的操作例中,只会更换 Production 的 Score 黑客,并在 Manifest 中记录新的 Score 和 Production 黑客。由生产的资产依赖保持。

固定 5.4 兼容包中的 Notes 分配的合适例子包括不变的 Notes Section Chord 同时参考的 Core 扩展。重新加载的分数符合单个分配中获得的预期比特,并确保Manifest的分数和Production的标识符,以及Production获得的资产可以匹配。

<a id="固定版コンパニオンの未知拡張を含む移行"></a>
## 包含固定版合作伙伴未知扩展的转移

生產 0.7.0 `hostExtensions` 和Expression 1.0.0、Portable DSP 1.0.0 的文档路径 `extensions` 如果有未知的名称空间,保持已阅读的文件和原始ZIP的固定版本。对草案的有限重新绑定将保留在目标通道上,直到可以验证扩展的动作和与新Score的关系。如果Expression 和 DSP 文档路径以及 DSP 图的扩展栏是空的对象,则由于未知数据不存在,可以通过转换和逆投影保持该栏。即使资产绑定或其他文件的黑客是正确的,但本条款适用。固定例03、05 所产生的合适性测试使用通过固定版本计划的扩展。如果候选人可以阅读主机扩展,则从固定 5.4 到通过草案的标准转换 `draft-production-review-required` 返回。评论提取器返回文件通道、原始工作、前ZIP的标识符。主持人确认Score的ID、修正、时间线范围和外部状态依赖,并确认候选人同样的依赖。当主持人注册已审查的包装时,原始固定OSTFP 1.4 和候选OSTFP 的 SHA-256 和长度,以及原始扩展的名称空间和版本。SDK 确认原件扩展一致存在,只要候选人同一组未登记,则遵守候选人的额外扩展规则。

评论的提取操作将返回前伴侣的完整比特和SHA-256长度,以及前ZIP的识别符号,需要确认有限重新绑定。提取的上限适用于所涉及文件的总和,与ZIP检查的上限独立处理。提取的文件是从旧ZIP保存的文件,不会导致新Score的束缚或转向草案。
<a id="m5の再束縛対象と版候補"></a>
### M5的重封对象和版候选人

| 形式的阶段 | 宣言版 | 包装中的Score版本 |
|---|---|---|
| 固定 5.4 | 1.4.0 | 5.4.0 |
| 第1条 草案 | 2.0.0-draft.1 | 6.0.0-draft.1 |
| 6.0 候选人 | 2.0.0 | 6.0.0 |

候选人提名,Manifest `packageFormat: "OSTFP"` 和 `packageVersion: "2.0.0"` 宣布,Score 描述和真实的文件一起 `OSTF` 6.0.0 要求显示。SHA-256 必须与真实文件相匹配。Manifest 单个图表测试不会检查 ZIP 内部的 Score 集体。在包装上下载时,SHA-256 相匹配,Score 也相匹配。 `format` 和 `version` 从真实的文件中读取并查看。固定 5.4 和第 1 草案使用相应的阅读路径。保持历史的旧版本不会添加到活跃的Score版本组合。

股票依赖的参考 `documentPath`、`resourceKind`、`resourceId` 在团队中识别。通道将与Manifest宣布的字母和大字母小字母相匹配,仅解决该文件宣布的相关资源类型。同一参考源的重复绑定被拒绝。不同文件的参考来源可以共享相同的资产。如果候选人在OSTFP 5.4 投影中保持得分资源,则解决包内的本地束缚,如果得分宣布 SHA-256 将与实际工作相匹配。单一核心投影不能使用包装束缚。参见先 `assetId` 它指的是相同的Manifest的资产声明,与资产文件的长度和SHA-256相匹配。例如,Expression 的词汇资源无法解决,即使在 Production 文档中指定相同的 ID。

即使您可以直接在包中获得资产,则无法从文件中获取参考。例如,如果 Portable DSP 宣布指数,并且包含相同的 URI 长度、SHA-256 的资产,`dspResource` 如果没有明确的条约,文件参考的解决方案将无法实现。包装的结构阅读、文件中的资产解决、参考必需的处理的可行性,应以各操作进行检查。Asset 解决的 API 表示未建立的呼叫。具体的回报值和诊断代码符合SDK的API合同。

未经已知文件提及的资产,`assets` 如果被宣布的会员,将与长度SHA-256相匹配,并保持全职。相应范围的曲名编辑和 5.4 投影不会对该资产产生任何新的束缚。如果 ZIP 成员不属于预订会员、分数、文件、资产或历史,则候选人Reader 将拒绝提交包。

候选人Manifest的活跃文件使用以下版本的组合。每个文件的完整字母 SHA-256 必须符合描述字符,本体的个人资料名称和版本也必须符合描述字符。如果将文档替换为旧版本,并更新描述子的黑客,则版本的不一致性仍然存在。

| 角色 | 固定 5.4 系列版 | 候选家庭 | 候选版 | 适用规则 |
|---|---|---|---|---|
| `productionSession` | `production` 0.7.0 | OSTF 生产会议 | 0.8.0 | 继承资产,编辑和主机状态的意义,并重新连接得分版本和完整的比特参考。 |
| `expression` | `musical-expression` 1.0.0 | OSTF - 音乐表达式 | 1.1.0 | 继承词汇和地图的含义,并与Score和宣布的Production参考相匹配。 |
| `dsp` | `portable-dsp` 1.0.0 | OSTF - 可携带DSP | 1.1.0 | 继承 DSP 图和依赖的含义,并将分数、生产参考和资产相匹配。 |
| `distributedSession` | `distributed` 0.7 | OSTF - 准备分配会议 | 0.1.0 | 准备好的Snapshot将与候选人Score束缚。固定 0.7 的事件列保持在原始历史上。 |
| `generation` | `generative-music` 1.1.0 | OSTF - 包装证明 | 0.1.0 | 原件要求和候选人保持在历史上,对新Manifest `generation-context` 要创造。 |
| `reproducibility` | `reproducibility` 1.0.0 | OSTF - 包装证明 | 0.1.0 | 原告保留在历史上,对新Manifest `reproducibility-claim` 是的 `assertion: "unknown"` 要做。 |

每个活跃的角色最多在同一包中包含一个。`generation` 和 `reproducibility` 他们分享家庭,但作为另一个角色计算。模型和版本的相似之处 [候选人斯基马的配置表](DRAFT_SCHEMA_BUNDLE.md#公開予定の配置と仕様の対応)固定版本的原文 [合适的图书](../../../../../registry/conformance-inventory.json) 在各系列中展示。

Core 6.0.0 和 OSTFP Manifest 2.0.0 的组合将为 Production Session 0.8.0、Musical Expression 1.1.0、Portable DSP 1.1.0 提供重新连接的候选人。系列名称继承从固定 5.4 。例如,由于Production 0.7.0的Score pin已固定到5.4.0,因此如果与新Score相结合,则在Production 0.8.0的候选方案中检查版本和Score pin。如果同一包中的Expression 和 DSP 有 Production 代码,则将从新 Production 的全位重新计算。原始文件和身份信息可在转移历史上恢复。

准备好了Snapshot的候选人 `OSTF-Prepared-Distributed-Session` 0.1.0。从草案迁移时，先核对文档 ID、修订 ID、Visit 计划及坐标，再将绑定更新为候选 Score 的 SHA-256 和字节长度。状态修订号为 0 的就绪快照可以重新绑定到计划与 Visit 相同的候选 Score。运行中的状态和已有的 Distributed Session 0.7 事件序列不能通过此路径迁移。就绪快照可以省略参与者名册，同一 Score 仍会给出相同的 Visit 路径。若显式提供名册，须至少列出一人，并且`authorityParticipantId` 包括相同的参与者。

Generation 和 Reproducibility 的插入证据候选人 `OSTF-Package-Evidence` 0.1.0。将完整的草案 ZIP 加入历史记录，以移除两个证据描述符后的候选 Manifest 作为新对象。重新签发的 Reproducibility 声明 `unknown` 要做。这种处理不伴随着生产或重复的执行。

保存Render和嵌入式证据同时重新发行时,将同一输入的ZIP草案作为一个历史成员。证据的对象包括其历史和重新发布的Production的描述。即使改变证据内容,更新了描述的黑客,但不符合候选人Manifest获得的对象,读者 `SDK.STALE_ARTIFACT` 返回。

`node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-rebind` 因此,可以创建这个重新连接范围的本地候选方案。该宣言讨论了生产、表达、DSP、准备分布式会议、世代可再生性的内置证据和随意补充。候选人不得公开登记。

兩個SDK的候選轉換後,檢查草案OSTFP,更新文件,參考得分,生產,生產,Manifest順序的版本和黑客。现有资产、历史和相应的补充文件将保持在完整的字符中,转换前的外部 ZIP 也将返回结果。重新审查候选人读者中写的 ZIP。未确定的候选人版本的活跃文件将返回诊断。

保存Render的重新发布将明确启用。将整个 ZIP 保持为新项目历史,并将新 ID 与候选人 SHA-256 评分列入,`stored-output-only` 设置它。保持音频和 I/O 参考。`org.ostf.render-candidate-migration` 1.0.0 记录了历史 ID、旧Production Pass、旧Render ID 和旧Score 的黑客。原始扩展将留在历史上,如果包含未知的Render扩展,则拒绝转换。在完全一致的验证中,选择的历史在独立的ZIP上限开放,进行重新发布,并比较候选人的整个ZIP的标识符。

固定例03(Expression)、04(Portable DSP)、05(DSP fallback)和例03中添加了两种证据的例子,在两个SDK中产生了相同的候选ZIP。

TypeScript SDK 開發後,`node tools/check_native_candidate_schemas.mjs NEW_DIRECTORY AJV_2020_MODULE_PATH` 因此,候选人可以查看Core Manifest和三种合作伙伴文件的结构。测试工具使用SDK的ZIP I/O,将重新阅读的分数和文档的真实工作与Manifest的SHA-256相匹配。雖然文件中的SHA-256是正確的,但舊的評分和產品的引用例子被拒絕。候选SDK的公开读者和作者的验证是不同的项目。
在Expression asset的合适例子中,从文件通道和资源ID解决Manifest的资产 ID,并将ZIP中的资产长度和SHA-256与资产声明和文件资源声明相匹配。即使其他文件具有相同的资源ID,则不会取代该文件。
兩個SDK的單一核心候選轉換是指向 5.4 的投影和重新轉移到計劃,可以重複整個入口字符。转换更新了顶级版本的代币,并返回原始和输出的字符和标识符。候选人Core的测试是针对Meta数据和Song参考。OSTFP的候选转换不属于此操作。

候选人从核心到 5.4 的投影将通过草案版本进行现有 5.4 符合范围的检查。例如,如果候选版本的值使用Unicode 滑板,并且不能在更换版本的代币中播放,则拒绝,因为无法保证完整的字节存储。
候选人OSTFP的Score副标题将以字符串添加、替换,并以明确的null删除。同一曲名编辑的重束,保持资产和历史。候选人,包括嵌入证据,准备会议和保存Render,拒绝在这个路线上改变值。

如果您指定同一曲名或副标题保存到已测试的候选人OSTFP,则将返回原始ZIP的完整字符,因为没有任何变更。没有再连接或添加历史。如果副标题不存在,将单一包装中删除。 `SDK.UNSUPPORTED_FORMAT` 要做。该草案的证据重新发行操作将需要实际变更。

单个候选人OSTF的副标题可以通过字符串添加或更换,并且可以用明确的null删除现有副标题。副标题编辑也将与前职位的身份相匹配。

如果在同一候选人Score的字符串中应用相同的副标题编辑,则单个编辑结果与候选人OSTFP中保存的Score的字符串相匹配。在候选人OSTFP的保存中,单独更新依赖文件对变更后的Score的约束。

如果单个候选人在OSTF中编辑曲名,则下载的元字段的SHA-256和长度将成为编辑对象的标识符。如果标识符一致 `/song/title` 只取代字符串的托克,保持候选版本的标识符和其他字符。如果指定相同字符串,则将返回原始字符。如果通过此操作编辑候选人OSTFP中的Score,则在包装程序中更新依赖文件的条约。

候选OSTFP 5.4 投影将与当前分数相匹配的 Production、Expression、DSP 参考更新到 5.4。保持资产的完整工作,并且无法存储在 5.4 Manifest 的历史将返回丢失ID。例如,在编辑标题后投影一个候选人时,在 5.4 的评分中留下编辑的标题。在转移前获得ZIP的操作将被视为历史恢复。如果明确保留嵌入式证据,除5.4输出的证据描述外,将证据的原件和识别信息分开返回。最高限度适用于两项证据的总数。已准备的会议将显示参与者列表,并将其投影为 0.7 的已准备的滑板。原始Visit和坐标作为投影结果的安卡返回。保存Render 将显示所有记录都指的是相同的重新发布历史,并从该草案历史中可重复候选 ZIP 的 SHA-256 和长度。保持存储音频,并发行新的存储输出单独记录,以获取候选人的 ZIP 输出,并将其重新绑在 5.4 的评分上。随后编辑的候选人将通过完全一致的审查拒绝。5.4 如果要验证出力,则指定候选人的完整ZIP,并在Render历史的起源识别标签相匹配下重新执行投影。5.4 方将Manifest 与所有成员的识别符进行比较,因此在 ZIP 中可以检查顺序不同。
