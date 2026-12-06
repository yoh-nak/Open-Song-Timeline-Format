<a id="ostf-tools-相互運用試作"></a>
# OSTF Tools 互操作草案

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](OSTF_TOOLS_DRAFT.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)



OSTF Tools 是主机和工具之间的随机合同。歌曲文件的阅读兼容和工具的主机兼容是独立的。本书的标识符是试用作用,ABI的固定和正式化是在独立实施后进行的。

要在不同的DAW中确认和保存相同工具的编辑结果的必需条件,[OSTF Tools 编辑档案](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)以定义。在此匹配区分中,除了发现之外,还检查到共同操作的确认、Undo、重读。

<a id="能力と発見"></a>
## 能力与发现

各工具,合适的整数合同回报和操作。 `operation`、`target`、`requiredHostFeatures` 宣告的。主持人选择共用重定向的最大值,仅提供对轨道和可选对象进行的操作,并提供所有必要功能。如果没有共同的回报或可用的操作,则不包括在候选人中。能力宣言不授予个人编辑的批准。

如果同一操作中有多个声明,则如果一个声明满足对象和必需功能,则将返回操作ID一次。退款顺序是首先符合条件的声明顺序。TypeScript 和 Python 的共同测试`sdk/fixtures/tool-negotiation-cases.json` 使用入口。

| 操作 | 目标 | 处理 |
|---|---|---|
| `edit-scale` | `harmony-range` | 阅读代码的背景和将重写到标准Scale的范围 |
| `edit-note-velocity` | `note-selection` | 选择时固定的Track,Clip,Take,Note 的 Atak velocity 提议 |
| `split-notes` | `note-selection` | 在您选择的笔记中分发后提议发音 |
| `process-note-events` | `track-event-stream` | 将播放区块中的演奏活动发送到下一个阶段 |

音频剪辑编辑是未来的独立操作。音源的数量和工具框的显示将交给主持人。在同一轨道上可以结合多种工具和音源。只启用播放处理的工具按顺序,发送到下一个音源。编辑确认不从播放处理或其参数的自动化启动。

### VST3

主持人是从普通VST3班级列表中提名的候选人 `IComponent` 生成它,`FUnknown::queryInterface` 共用试验IID `20fda269-4a56-44e5-9749-5ef691965433` 要照亮。Steinberg SDK 中使用的四个字 `20FDA269 4A5644E5 97495EF6 91965433`是的。将平台转换为TUID表达式,按照SDK的IID宏。类 ID 会识别产品,共同的 IID 会识别合同。产品名称、制造商名称或控制器的名称猜测不适用。获取的参考由主持人释放。即使保存扫描结果,也会重新查看插入时的真实实例。通话是在控制线上进行的。 [Steinberg 未知](https://github.com/steinbergmedia/vst3_pluginterfaces/blob/master/base/funknown.h) · [Steinberg I组件](https://github.com/steinbergmedia/vst3_pluginterfaces/blob/master/vst/ivstcomponent.h)

发现的界面 `FUnknown` 不久之后的 `getToolDescription(char*, uint32, uint32*)` 添加一个试用ABI。巴菲特是主持人所拥有的。容量声明不包含BOM和终端NUL的UTF-8 JSON,高达65536位。在保留所见的参考时,将返回相同声明。宣言的 `revisions` 序列和 `operations` 放下序列。 [C++ 标题和最小主机参见](../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp)

接收尺寸,将泡沫称为null,容量称为0。成功的时候 `kResultOk` 返回所需工作数量。复制时,用足够的容量写下全部工作。`kResultOk` 返回真正的长度。缺少容量,不换布法。`kResultFalse` 返回所需的长度。如果输出长度的指标是null,或者如果巴法是null,则容量不为零。 `kInvalidArgument` 返回。ABI 不能超越例外。主持人检查了JSON的尺寸、长度和结构,然后进行能力谈判。

未受欢迎的主机遵循常规VST3等级提供的巴士连接。项目编辑只有在OSTF Tools 连接时才有效。

在谈判能力之前,检查描述子中的两个序列。修正将是1个或多个安全整数、每个操作的标识符和对象以及每个必需功能名称不空的字符列。必需功能列表在序列中显示。额外的领域不包括在试验谈判条件中。

产品独特的IID也公开的组件,使共同的IID能够独立观看。描述者宣布该工具实际提供的操作。C++ SDK 的内容 `writeToolDescription` 他们遵守了上面的巴菲特规则。 [插件侧的整合程序](../../sdk/cpp/README.md)

<a id="共通提案搬送の設計方針"></a>
### 共同提案 运输设计政策

试验的共同建议转移,发现和能力谈判后,相同 `IComponent` 為 `IToolProposal` 试用IID `3F0C1B63-0C31-4662-8D38-F14AFC3E2453` 要照亮。单一的 `getProposal(const char*, uint32, char*, uint32, uint32*)` 接到控制线。入口是 `revision`、`operation`、`target`、`input` 它是JSON对象。改造、操作、使用已达成协议的组合,`input` JSON 将其定义为每个操作。请求和答案是无BOM、终端NUL的UTF-8,每个字段低于65,536位。尺寸和副本相同的要求,输出巴法规则与发现界面相同。

附加操作将通过版付费合同和能力声明扩展。没有提议的团体,没有提议。 `kResultFalse` 返回。主持人不处理的操作将从谈判对象中排除,答案的验证、修正的合并、确认和Undo由主持人进行。在实时游戏中使用不同的路径。

要求对象的关键是上述四个,拒绝重复和未定义的关键。修正是安全的单数,操作ID和对象是空的字符串。SDK 要求生成 API 将目标、操作和可用的功能结合起来,并将呼叫方交付的输入 JSON 集成,而无需重新序列。佩洛德的意义和建议的适用条件将通过操作独特的合同进行审查。

现有发现 IID 和 Scale、Velocity、Note Split 提议 IID 保持。对于不存在共同IID的旧工具,现有操作主持人可以继续使用相关试用IID。共通路线返回的提议拒绝,不作为另一条路线重新要求的理由。独立的测试工具与相同的共用IID的现有速度提议和测试 `example.org/quantize-clip-v1` 返回。最后的操作是考试中使用的扩展合同。

<a id="編集と演奏"></a>
## 编辑和演奏

<a id="ノート分割提案"></a>
### 注意分配建议

VST3组件在发现描述器中重新视图1 `split-notes`对象 `note-selection`必备主机功能 `edit-transaction` 可以宣布。接下来的主持人 `INoteSplitProposal` 试用IID `C05C4ED0-50BE-4BC6-88BB-B72A6FE8DAD0` 把它放在相同的组件上。您可以通过UTF-8 JSON 序列发送选项。各元素均一。 `noteId` 以Score Tick的非负数表示。 `startTick`・`endTick` 持有。开始比结束之前。每个输入和输出值为65,536位以下。将相同的输入交给大小和副本,工具在两者中产生相同的提议。通话是在控制线上进行的。

主持人将审查项目、轨、 take、选择、修改时的提议。需要分配的新Note ID 由主持人预订。应用程序连接到主机编辑交易和Undo。

在最小的Windows主机和独立测试VST3的合规考试中,从公开IID获得的建议将以两种语言的隔离SDK存储在固定5.4和6.0候选人的OSTFP中,并将重新阅读后的分数匹配。實際產品的兼容性與Undo是另一個接收項目。

在独立主机的SQLite考试中,确认候选人OSTFP在编辑前保存修订。拒绝旧的保存修订和旧的选择,并保持不同的项目的名称空间。Undo 确认后,重新连接到商店,并确保与原来的候选人 ZIP 完全兼容。

主持人将保持所选择的笔记 ID 和原始半开Score Tick 区域。最多 65,536 位的 UTF-8 JSON 序列,每個元素都可 `noteId` 和 `strokes` 要指定。每個發音 `startTick`・`endTick`1 到 127 的全数 `velocity` 持有。发音的长度是正确的,在原始笔记区内,并且不重复在开始顺序。发音之间的空白是允许的。没有序列的笔记和空白 `strokes` 持有的笔记不会改变。 [共用考试例子](../../../../../sdk/fixtures/tool-note-split-cases.json)

主持人在预览期间使用的选择和修改之前,将重新确认。在合约中,发出产生的发音。

确认候选人将留下原始的Note ID在每个笔记的第一个发音中。第二次发音将由主机预订的新ID分配到现有Score和保留的编辑,以便按建议顺序。检查 ID 号、字体和冲突。引用到原始笔记继续指的是第一个发音。对其他发音的参考不复制,并在确认现有参考的含义之前进行检查。

单一Core 5.4.0、6.0.0-draft.1 和 6.0.0 候选人的保存路径仅限于不依赖于 Harmony、Lyrics、Take Group 等单一剪辑的直接笔记。将目标笔记的 MIDI 点击和有效状态转换为从 Score Tick 转换为 Clip 相对 Tick。具有速度偏差等额外属性的对象笔记将拒绝,直到确认继承规则。检查原来的Score的字符识别器,并保持现有字符在选项笔记的替代点之外。

在单个剪辑中直接分配笔记时,您可以保持 Core 5.4.0 的有限Performance Plan。计划和Visit的ID,Visit的连续序号,源范围或部分参见,部分的跟踪参见和游戏方式检查。Visit Part 的角色指定与同一 Track 时间相同 `playingRole` 如果你想和竞争,请与Visit的源区交叉相应的Direction ID。 `replacesDirectionIds` 要明示。拒绝重复、未解决、其他跟踪区以外的参考,原始Direction和Visit Part在保存时不得更换。编辑 主题Track `pitchRange` 检查并保持半开点区,同类区域的非重复,0至127的上限顺序,指定的乐器的可播放音域。这是播放和生成指南,所以当分配现有具体笔记时保持原点。 `improvisation` 是的 `explicitScale` 要检查和保持主音的写作,包括0的无重复的半音间隔(0至11),应用区和遵守政策。相同的Track的 Improvisation 区域不能重复。在现有具体笔记的分布中,不会对音层进行调整。`songScale` 清晰的歌曲音层检查,在缺席时拒绝。`effectiveKeyScale` 与开关开始时有效的关键和半开放间隔内的关键变化相匹配。大、小、多里安、弗里西亚人、利迪安人、混合利迪安人、洛克里安人,不估计不顺序、未指定、未知的模式。这些声明不会在保存时进行更改。 `harmonyScales` 按时解决Scale,并在指向范围内检查参见Scale不重复。顺序的优先事项不设定。已有關 Section、Track、Clip、Note 的連結在可解決的情況下保持。直接连接到分割的笔记将保持旧ID的对象,并在其后立即将添加的笔记 ID 插入发音开始顺序。保持 Scale 的有效区域,适用于每个片段的区域由 Scale 和片段的时间交叉决定。沒有分割的筆記的束縛保持在同樣。Core 5.4.0 的 Chord 会检查并保持单一的 ID、Tick 区域、标签、指定路径、半音间隔、基于声音。指 Chord 的 Scale 对象 ID 保持。Core 5.4.0 扩展指南检查并保持点的at 或 start 和 duration 区域,以及名称空间的参数。数据中的单独参考不被解释或转换,在单独的工具方面判断分配后应用。分裂后发音将以原始Score Tick坐标重新评估。参观和派对声明将保持。

每個新發音的分割,都會明確地表達舊的筆記。 `releaseVelocity`将(0至127的全数)转移。在未指定的情况下,将保持忽视。核心 5.4.0 `probability` 每个笔记的发音可能性,并且没有定义可以同时发音多个笔记的提取。保存路径将忽略、明确值0、明确值1转移到每个发音。比 0 大于 1 以下值的选项笔记不符合。

明顯的 `velocityDeviation` 将相应值转移到每个发音中。在旧笔记和所有分区点上,速度和偏差的总数必须为1至127。例如,如果从原来的 velocity 40、偏差+50 提出 2 个发音的 velocity 70 和 80 ,后者将被拒绝,因为其端点为 130。忽略是被忽视的,固定拖拉机仍然被排除在对象之外。使用现有 Core 5.4.0 字段,不需要更改或转换图表。

OSTFP 1.4 的初始存储处理同一分数范围,如果没有Companion 文件,或包含有限范围的生产 0.7.0 处理路由和单个音频区域。此后还更新了Production中的Score SHA-256和Manifest的Production SHA-256。其他公司文件和生产状态需要单独确认。Portable DSP 1.0 的保留列(固定 5.4.0 文件的 Portable DSP § 13 ) 参见与旧Score 连接的图形设备和源频道上的半开点区。在分割之前,区域相匹配,但发音频和强度会有所改变,所以只有Score的黑客才能更新,以便保持列表的适用性无法转移。固定案例05在此保存路径中被拒绝。将原来的 ZIP 标识符合并并更改得分时,更新Manifest 的得分参考。當地資產的業務和連結保持。外部资产、Manifest meta数据和扩展的重新验证将是未来应对的。

<a id="スケール編集の和声範囲"></a>
### 尺寸编辑的和谐范围

TypeScript 和 Python 的 OSTFP 参考主机在阶段与原始和修正相结合,创建验证的候选人,并在确认时重新考虑并采用修正。拒绝选择其他项目或消费交易。Undo 恢复了整个档案,直到确认之前,并继续修改。在确认之前被废除的候选人不会影响歌曲或修改。

VST3的音频组件在发现字符串中重新视图1 `edit-scale`对象 `harmony-range`必备主机功能 `edit-transaction` 可以宣布。经过协议,主持人试验IID `B0C2B047-5898-4963-B3F8-4338BD236222` 是的 `IScaleProposal` 要照亮。C++宣言称为Help [VST3 SDK 标题](../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp) 是的。

要求是 `ppq`、`startTick`、`endTick`、`chords`、`scales` 它是UTF-8 JSON 对象。Harmony 项目保持原始的 Core 声明和顺序。在控制线上,使用65,536位的相同要求用于大小照和复制。成功时,返回下列额外序列。如果没有建议 `kResultFalse` 返回。主持人管理区域和修正,并且仅收到报价而不会改变歌曲。Core 和 Production 计划不需要更改。

Harmony 背景的阅读结果包括原始、PPQ、要求区和半开放间隔交叉的 Chord Scale。保持原始顺序和各个项目的所有字段。拒绝重复同类ID和不合法时刻,包括区域外。确认时的ID测试适用于整个Score。

主持人有Score的PPQ,允许写入半开放间隔 `[startTick,endTick)`与此区重复。 `harmony.chords` 和 `harmony.scales` 把背景交给。從區域前進行的和音,包括原始開始Tick和長度保持。对象在Score的Tick中显示,在Visit播放时刻转换将留给主持人。

第一個形式是標準的。 `$defs/scale` 只需要5个项目的额外序列。例如 `[{"id":"scale.1","start":480,"duration":480,"tonic":{"step":"C","alter":0},"intervals":[0,2,4,7,9]}]`是的。序列最多为 65,536 位元,每个 Scale 的整个区域都包含在写作范围内。与现有ID的冲突、与现有Scale的竞争、修正和参考的完整性在确认时由主持人检查。更换、删除现有 Scale 或个别 `targets` 提出的合同将随后制定。继承的Core计划没有任何变化。

第一次主持人执行时,选择时间和当前修正号相匹配,并要求添加的 ID 不存在于现有Scale。添加的半开放间隔不能与现有Scale 区域和同一提议中的其他区域重复。终端和初端接近的区域允许。这是一个额外的专用试用应用条件,并且不会改变Core接受现有重复的条件。测试结果将被用作确认候选人,主持人在保存时也将确认修正一致。

在创建确认候选人之前,拒绝现有Scale的空、缺、重复ID和错误时刻作为结构错误。

在单一核心的试用存储中,选择时获得的SHA-256和长度与当前字符串相匹配。`harmony.scales` 添加到序列。现有Score字节将保持在插入点外,以扩展序列。主持人在永久化输出之前,也应遵守自己的修正。

在 OSTFP 1.4 的试用存储中,与选择时的整个 ZIP 的 SHA-256 相匹配,并将更新的 SHA-256 反映在 Manifest。保持本地资产的内容和束缚。对于处理路由和单个音频区域的Production 0.7.0,在速度保存的同等许可范围内,Production 的Score 参考和Manifest 的 SHA-256 文件也将更新。保留列表和其他伴侣文件、外部资产、Manifest的甲数据或扩展将不受此保存路径的约束。在 Production Session 0.7.0 中,无论是有效、无效或Bipass状态,在原始VST3的utility或instrument中,可保留无可携带DSP、专用自动化的设备列,每个ID都有单一的所有权频道,并且经过路线检查时可存储。按顺序、启用、交换、插件描述和指定的onUnavailable 保持。与 Score 编辑相关的工具不会重新运行或重新生成列表。如果有 stateAssetId,则将明确绑定的本地pluginState 保持在原始字符中。如果状态参考未解决,则报告 production-plugin-state-unresolved。SDK 不会加载插件,发现是在主机侧的 IID 查询中进行的。

<a id="ベロシティ編集"></a>
### 速度编辑

独立 Score 的参考实现可处理 Core 5.4.0、6.0.0-draft.1 及候选 6.0.0 中直接隶属于 Clip 的 Note。沿用现有依赖约束，保留目标值以外的字节及文档版本。Chord 和 Section 的范围解析也支持这三个版本。候选 OSTFP 的包保存属于单独的符合性项目。

尺寸编辑的参考实施从目标范围中阅读Core 6.0.0候选人的代码和现有尺寸。可以确定候选人单个Score和候选人OSTFP在相同范围内添加规模。使用主机选择时的标识符,并在包装中应用现有包装文件和资产的检查。

在候选人OSTFP的单片确认、多片单片确认、指定Comp的输出笔记确认中,主持人在选择时交付ZIP的SHA-256和长度。主持人可以通过提前检查候选包,获得相同的ZIP识别和评论要求。在保存时,更新与Score相关的黑客,保持资产转让历史的会员,并在候选人Reader中重新检查。无法安全更新依赖的配置符合现有评论条件。

velocity 提议的空序列表示没有变更。主持人不会写出或登记Undo,也不会继续修改号码。

從 Note 選擇、Chord、Section 和 Take 編輯中,主機將現在的 Take 筆記集成到共同的 Score Tick 坐標,並將對象組成 half-open interval。 `[startTick,endTick)` 要解决。发音开始 Tick 是指区域内的笔记。如果有明确的选择,将与集合交叉。未设置的速度是建议的。 `before` 在 null 中保持,可使用主机指定的默认值来计算。现有选择时和确认时的项目和修订照将继续由主持人进行。

Chord 是 `harmony.chords`部分是 `timeline.sections` 从解决一个具有相同ID的项目,从开始Tick和长度获得区域。如果主机指定可编辑范围,则使用该共享部分。如果共享部分是空的,则没有编辑候选人,如果ID未解决或模糊,则将返回诊断。此操作不选择采用Take。

如果招聘Take在路上交换,主持人将与Track Clip Take的所有者和每个招聘区之间的差异。SDK 将与要求区交叉的部分返回初端顺序,如果要求区间有空白或重复,则将返回诊断。换Tick 的 Note 发音属于下一个 half-open 间隔。各区间的笔记从其所有者的笔记列表中提取。招聘区和计算区的招聘来源由主持人决定。

已选择的Core Comp `compRegions` 如果使用,`source` 区内 `takeId` 和 `clipId` 把它当作所有者。`silence` 没有编辑前,要求范围无声的单一编辑将作为未解决的返回。主持人先检查选择Comp和参考点。

在接收 Score 字符的输入中,使用托管所指定的 Take Group 和 Comp ID。SDK 在指定的测试范围内验证Core的Take Group,并且在使用范围之外的Clip或未解决的Take-Clip参考时不会返回编辑范围。此阅读适用于 Core 5.4.0 和 Core 5.2.0。明确 ID 解决方案不包含 Visit 或 Live 选项的自动评估。编辑、保存的对版和确定的时期的现有修改、保存的对象的相匹配,应遵守各保存合同。

主持人选择Comp `noteLinks` 因此,您可以找到输出笔记和源笔记的明确响应。SDK 检查两端的参考,并返回声明顺序的响应。如果没有链接,将空白列表返回。在编辑的决定中,主持人将与所有者相匹配,并不会根据同一点或时间补充链接。

在听 Comp 的投影并编辑输出笔记的路径中,主机选择的Comp `outputClipIds` 在内获得笔记的所有者和原值。无论在招聘中还是在接收中,都使用相同的明确ID,而不是保存源笔记的链接。从 SDK 的阅读结果中,主机将为已测试的输出Clip提供建议。

在单一核心 5.4.0 的输出笔记存储中,将指定Comp 与明确选项相匹配,并在选择时将分数识别器为标准创建一个单一存储候选人。如果编辑未使用的Comp,则已保存。 `activeCompId`保持输出Clip的有效状态,源笔记,笔记链接。主持人将重新确认修正案,并将其候选人永久化。

OSTFP 1.4 的输出笔记存储将与原始 ZIP 识别符相匹配,并应用与正常速度存储相同的Companion 测试。更新与最终分数相匹配的路由专门生产的参考。Comp的招聘状态和源笔记的处理符合单一Core的合同。

笔记列表分为Track Clip Take。即使 Note ID 出现在另一个 Take 中,则选项和原始 velocity 只会与相应列表匹配。如果没有必要的列表,或者如果同一所有者的列表有多个,则将返回诊断。留下所有者到结果,并将其转换为主持人可以写的剪辑编辑。

从复合选项转向单一存储时,主持人与每个所有者先写下Track·Clip的响应,并将原来的所有者添加到从工具中获取的变更。SDK 会确认候选人笔记和原值,并拒绝提出将相同的 Track 剪辑笔记物理上多次更改。對實際Score的所有權、選擇和原價值的檢查也會在保存路徑上進行。试验的响应仅限于在输入前和同一笔记 ID 的直接Clip Note。

在转型Tick 480的常见试验例中,Clip中的Tick 320被视为Score Tick 320和Tick 480的Clip中的Score Tick 800。预览侧的Clip ID与写前Clip ID的连接由主持人提供。 [兩個SDK的考試例](../../../../../sdk/fixtures/tool-adopted-velocity-cases.json)

在多个剪辑编辑中,主机将变更分为Track ID和Clip ID,并将相同的所有者的编辑集成到一个。单核心的试用SDK 与选择时的SHA-256的长度相匹配,检查每个剪辑的明确选择和变更前值,并在所有案例成功时返回一个候选人。直接针对在Clip中存储的笔记,旧Score不会改变。每个中间候选人也适用工作限制。主持人将候选人确定为一个Undo单位。

OSTFP 1.4 单一存储会检查选择时的 ZIP 识别器和 Companion 的限制,就像单一剪辑的 velocity 存储一样。所有剪辑经过测试后,更新与Manifest相匹配的路由专门生产的参考,以满足最终分数。保持本地资产的工作,并返回一个已测试的ZIP候选人。

在选项笔记的速度编辑中,该工具将转移到主持人保持的选项背景的UTF-8 JSON 变更序列。例如 `[{"noteId":"n1","before":60,"after":72}]`是的。最多 65,536 位元,序列不能空。每個元素有三個項目,Note ID 不允許空字母或重複。`before` 1 至 127 的完整或未设置的 null 表示,`after` 总数为1至127。项目、修正、跟踪、剪辑、取出和选择在主持人保留并接受的变更之前进行执行。

修改 1 的 velocity 编辑 同意的主持人,相同 `IComponent` 為提案的試用IID `78219be3-bd45-4255-8ba1-a3c439356fc8` 要照亮。`FUnknown` 接下来的方法 `getVelocityProposal(const char*, uint32, char*, uint32, uint32*)`是的。输入是选项笔记。 `noteId` 现在的价值 `before` 序列,例子 `[{"noteId":"n1","before":60}]`是的。输入量高达65,536位UTF-8 JSON。将相同的输入交给大小和复印件,工具在两个通话中返回相同的提议。出力巴法规则与能力描述者相同,如果不能提议 `kResultFalse` 未保留或确认的返回。呼叫是在控制线上进行的,工具不会改变主机的状态。

主持人将项目例子、标准修正、选择脚本和原值固定并发送阅读和接收的幻灯片。工具返回具有稳定ID和变更前后值的建议。如果对象不受选择、被删除、其他项目或旧标准修正,则拒绝应用。主持人已签订SDK合同 `makeProposal`・`stageProposal`・`commitProposal` 应对,并在所有变更验证后作为一个Undo单元应用。通过提议的破坏或项目中断,听证会结束。要改變 Harmony 的整個歌曲,必須明確顯示這段歌曲。

播放时发送的起点、手表、时间签名由主持人指定。速度转换的播放过程只会改变Note On的强度,并保持Note Off和发音位置。不要在音频通话背景下进行编辑交易或Undo。被拜帕斯的段落将通过播放过程,确定的数据将保持在其中。

TypeScript 的内存参考主机是针对 1 个项目例子的 1 Take,并使用主机独特的不透明操作来选择和保留操作。`stage` 是目的、原值、范围、保持 `velocityDeviation` 要检查终点。未指定的原值 `null` 以便明确。`commit` 将改造重新结合并一次应用,并在一个Undo中恢复原始值和未指定状态。安德烈也将进行修正。拒绝重新使用操作器。此参考主机的内存状态转移将与固定SDK合同永久存储上的重送处理不同进行验证。

单一核心的写出和参考执行仅适用于直接存储在指定的Track Clip中存储的选项笔记。现有的 `velocity` 取代值或未指定的笔记。 `velocity` 添加它。原值在输入之前相匹配,并保持其他笔记、保存的偏差和其他未改变的字节。例如,在未指定的笔记中确认50值为标准。 `velocity` 它可以重新阅读,甚至没有工具。TakeGroup的选择,包内文档pin的重新连接,项目的可持续性需要与主机的另一个连接。

TypeScript 和 Python 使用相同的 Core I/O 例子。在 OSTFP 1.4 中,确认原始ZIP的长度和SHA-256并将改变Score的SHA-256反映在Manifest中。保留资产和其束缚,然后重新阅读结果后返回。

包括 Companion 的第一個應用範圍是 Production 0.7.0 宣布沒有裝置的 Track、Audio Track、Bus Master 的路由。将 Track 引用与原点相匹配,并确认与输出和桑德相匹配的图表的引用和非循环性。桑德指的是巴士。例如,您可以直接从Track 到 Master 输出,并将 6 dB 的预交信送到巴士,然后从Bus 到 Master 输出。由于此设置不引用笔记 ID 或列表,因此在分割等Score编辑后保持路由设置。有循环或未解决路径的候选人拒绝保存。对于使用现有字段,不需要转换或更改图表。更新SHA-256的分数在生产中,并将改变后的SHA-256反映在Manifest中。频道的gainDb、pan-mute 和Send 的gainDb-enabled 自动化,如果所有者单一解决,则可以保存列和点在 Production 0.7.0 范围内。这个范围的Score编辑保持自动化字符,因为它不会改变频道和Sand的ID和自动化Score Tick坐标系统。其它对象是 `production-automation-target` 以不同的方式来确认。生產的自由描述 `notes` 清晰的空中。 `devices` 保持它。在没有设备或其他Companion的存储范围内,`purpose: "audioSource"` 和 `purpose: "other"` 可以保留资产。单独的音频区域将放置在Track或Audio Track频道上。请参见本地连接的音频资产,确保半开放的Tick区和源框范围已有效,并确保费德总额不超过区域长。在保存中,保持配置和重生设置的工作。没有 Comp。 `activeCompId: null` 音频Take Group 可以保持,如果管理的候选人属于同一个频道,被调整,并在组范围内。在同一Take内的候选区和同一频道的组区之间不能重复。有限Visit 的存储选项可在 Performance Plan 和 Visit 一致解决,并且Visit 的源区与 Voice Take Group 交叉时保持。重复指定到相同的Visit或不存在的Comp的指定被拒绝。已明确 `compId: null` 表示其Visit的无声,而未指定的Visit遵循Group保存的选项。适用于更改的Score API允许保持性能计划时。直播选项政策保持在当前的Comp候选人参考和重量有效的情况下。选择历史的序列是严格的升级,过去删除的Comp ID也保持在历史中。与保存相关的直播抽取和历史添加不会进行。Section 连接可以单意解决原点的 Section,并在该 Tick 区域与 Group 交叉时保持。候选人的父母Take可以在同一组中解决,并要求衍生关系不循环。出发和评估保持为记录。检查 ID 和字段的形状,评分值要求 0 到 1.出來的URI 或 PROMPT 不會在保存期間解釋或執行。保留期间不接受候选人。已保存的Comp`outputMode: "regions"` 以源和无音区为基础,覆盖整个团体。输出区域不太覆盖源区,不放置在无声区。候选人和输出的框架应对,基因和费德必须一致。例如, [如果800、920)是源,如果920,1040是无声的,则输出将覆盖800、920。选择的输出和未选择的输出保持了原始变形状态。在线形转移的区域方法Comp的诊断中,只计算一次宣布的重复区,并将源区的整体和输出和集合结合起来。即使重复是正确的,如果前后输出缺点或无声区间有漏洞,则报告‘transition-output-coverage’。如果输出在转移窗外,并在一个源选项中,即使转移到相同的Comp,则输出和候选人的框架响应,基因,费德进行检查。区域是半开的比较,所以如果输出和转移窗只接近端点,则不会重复。在移行窗口重增的输出,将线形费德出向左候选人,线形费德因向右候选人应对。如果输出与其来源选择和宣布的延伸范围相匹配,则将对资产框架、基因、转移费德进行检查。在同一区之间无法一致确定方向的团体或通过多次迁移应对不同候选人的出力未解决。如果前候选人的福德和转移在同一侧重复,则诊断无法确认忠实的重复。要保存线形转移的Comp,必须能够在全输出中确认框架兼容性、基因和费德一致性。保持转移和输出的原文和资产的工作。`outputMode: 'rendered' 的输出使用与前候选人的 `audioSource` 声明不同,而不是其他排序音频声明。Validator 将同一组的候选资产重新使用视为“rendered-output-reuses-source-asset”。参考分离不被视为资产的生成方式或音频平等的证据。现有排序的Comp可以与同一组的候选人与另一个本地音频资产相关联,并在存储的输出、框架范围、招聘和转换状态和转换记录合并时保持。在 Score 编辑中,不要重新合成 Comp 并保持列纳资产和候选资产的原始资产。音频资产需要媒体型1至768,000Hz的样品率,积极的安全总数框数,1或2频道的声明。在这里,验证是宣言和局部的束缚,编码内容和宣言的一致性是另一个验证。斯基玛不需要更改。每份声明都需要一个“productionAsset”和一个本地Manifest资产,指的是相同的Production文件,并符合SHA-256和宣布的长度和媒体类型。没有从 URI 进行探索。无束力是‘production-asset-unbound’ ,其它用途是‘production-asset-purpose’。保留雷达的规则不适用。没有添加或转换字段以应对设备等。(共用样品)](../../../../../sdk/fixtures/tool-mixer-automation.json)

如果伴随着未经验证的Render、未解决的设备状态资产、Expression、Portable DSP 或附加文件,则拒绝保存。这些参考和结果的有效性将在速度变更后分别进行评估。引用历史的身份识别者也将是另一个项目。

兩個SDK拒絕時。 `SDK.UNSUPPORTED_FORMAT` 然后返回Manifest顺序的确认对象列表。每个项目都有文件护照、角色和确认理由。`production-device-routing` 设备路径,`production-audio-state` 音频模型、区域Take`production-routing-invalid` 出力或桑德的参照不足或循环,`production-configuration` 显示其他不符合的生产组成。 `expression-state` 演奏的解释和报告的重新审视,`dsp-graph` 依赖于图表。`dsp-retained-render` 保持レンダー替代的可用性,`companion-role` 它表明,其他角色需要确认。例如,固定案例05 报告 DSP 文档中的图表和保存列表的两个原因。原因是指确认的对象,不会自动启动或重新发行雷达。

<a id="保存と採用"></a>
## 保存和招聘

确定的尺寸是核心的和谐,确定的速度是核心的笔记。工具顺序、比帕斯、设置和实例 ID 优先于生产会议的现有设备信息中可表达的部分。未能表达前段的笔记链的部分将分别决定采取随意扩展。保持未安装工具的状态和顺序,并报告无法执行的段落。Core 和 OSTFP 不添加新必备密钥。

招聘考试使用独立的最小主机和VST3测试,产品名称和制造商名称不包含OSTF。同一二元的IID发现,不符合的类除外,确认到同一Take和Undo,旧修正和不同项目拒绝,检查保存路径。Windows 的最小主機實現了測試模組,並確定只有從工廠生成的兩個班級中找到相容的班級。DAW的带搜索、VST3编辑、Undo、双实工具、永久化和运行时重复是剩余工作。

如果发现失败,可以区分IID图像、图标大小获取、图标副本在哪里停止。在 IID 會議中 `kNoInterface` 被视为正常的不应对。如果在阅读字符中返回相同值,则将被视为获取错误。主持人要提交工具,需要获得描述和内容的验证。

主机将记录模块的负载和组件初步化失败的结果,并将其与IID清单中确定的不响应区分。

在使用匿名Windows VST3的分布测试中,Plobe将获得的单一描述交给两SDK,并在选项笔记中达成速度操作协议和主持人 `edit-transaction` 不适当的情况下,不提供。 [在Windows中运行程序](../../sdk/cpp/README.md)

在分布测试中,最小主机获得匿名的Windows VST3的描述和建议。兩個SDK將以所獲得的記錄證明合意,檢查變更,保存OSTF和OSTFP。如果您将 TypeScript 和 Python 结合起来,则将相反的 SDK 保存的文件重新打开,并将 Score 的完整字段结合起来。未指定匿名VST3的分布测试将从JSON测试数据中提供相同的变化。

<a id="独立ホストでの受け入れ条件"></a>
### 独立主持人接受条件

打开由独立主机创建的 .ostf 和 .ostfp,并找到与公共 IID 操作相应的工具。确认编辑速度的尺寸和选择笔记,并确认Undo和重新下载。在 .ostfp 中,您可以重新阅读工具配置,并确保您可以从没有工具的环境中阅读确认的音乐数据。独立实施的行程未被验证。

Windows 测试主机将从 VST3 工厂获得的类 ID 按 GUID 的字段顺序 32 位 16 位数。 `pluginId` 保留的。重新打开后,只生成相同模块的相关类别,并通过 IID 重新查看工具能力。类 ID 是模块中的类识别程序,由现有主持人保存的独特 `pluginId` 不添加转换标签的规则。

考验主持人从重新开放的项目的明确封锁获得的状态比特,选择VST3组件的初步化后 `setState` 把它交给。在测试工具中,通过以下建议的差异检查恢复的存在,并确认不适当状态的拒绝。状态格式、对控制器的应用、实际产品的恢复条件应由适当的适配器处理。

<a id="ostfpベロシティ編集の保存前照会"></a>
## OSTFP velocity 编辑的保存预览

主持人可以在更改OSTFP 1.4 的分数之前,专门阅读和获取有关档案的识别信息、Manifest 全部重新确认的要求以及每份Companion 文件重新确认的理由。文件将返回Manifest顺序。在保存时将使用的档案的识别信息交付,并在保存路径中重新验证现有档案、编辑对象和变更前的速度。即使视图结果是空的,个人编辑的可用性由保存时的验证决定。


重新打开时保存的设备列按 channel.deviceIds 顺序获取。可以返回 enabled、bypass、plugin 描述器、onUnavailable 和状态资产的解决状态,并仅以原始资产获得已解决的本地资产。这是存储时间的值,自动化应用后的状态将单独评估。TypeScript 使用 project.inspectProductionDeviceChain(channelId),Python 使用 project.inspect_production_device_chain(channel_id)。

<a id="複数clipのベロシティ編集と拡張依存"></a>
## 多片的速度编辑和扩展依赖

如果您将明确选择的多个剪辑作为一个候选人,则必须在所有剪辑中满足相同的清晰度和扩展依赖条件。即使在后续剪辑中发现需要确认的扩展,仅适用前续剪辑的候选人也不会返回。固定Core 5.4 和 Manifest 1.4 的测试依赖于后续Clip的笔记 `SDK.UNSUPPORTED_FORMAT` 然后,我可以返回 JSON Pointer 扩展,并将输入 ZIP 重新加载。
