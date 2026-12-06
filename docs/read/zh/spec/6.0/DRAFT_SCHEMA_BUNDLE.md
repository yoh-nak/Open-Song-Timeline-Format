<a id="ostf-60-試作スキーマと54継承状況"></a>
# 草案模式及从 5.4 继承的内容

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/DRAFT_SCHEMA_BUNDLE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/DRAFT_SCHEMA_BUNDLE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/DRAFT_SCHEMA_BUNDLE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](DRAFT_SCHEMA_BUNDLE.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)



从存储库的路线,将标准版本在已部署状态下输入新目录。

```text
node tools/build_native_draft_schemas.mjs native-draft-schemas
```

入口是 `baseline.lock.json` 记录在 5.4.0 成员和 `registry/native-migration-draft-1.json`是的。确认输入成员的长度和SHA-256,发出本地试用方案,参考 5.4 计划,许可证。原版的参考先方案将以完整的字符复制。出力为试用版公开 `$id` 不要设置。参考是带内的名称或继承的现有 `$id` 請在檢查器上註冊,以便可以解決。在兼容性测试中,将离线验证ID分配给内存复制,并将文件间参考转换为绝对ID。使用固定 5.4 ID 和内容来确保继承方案的结构测试结果与原始草案带相同。检查转移记录。 `publicSchemaNamespaceProposal` 使用公开 ID 候选人,候选人 ID 是草案列表 `proposedId` 要记录。草案计划的文件本中不写候选人ID。

| 继承的目的 | 结构的基础 | SDK的现状和残留工作 |
|---|---|---|
| 核心、MIDI、Timeline、lyrics、Voice、Special Tracks | Core 5.4.0 的所有属性 `$defs`是的。只将最高级别的版本定数更改为试用版。 | 限制阅读、转移和保留旧工作。所有参考,MIDI/lyrics/歌曲的含义验证和处理未完成。 |
| 音乐模型、音乐模型、交流 | 基因的参考先计划和其依赖先继承。 | 保留前工作。所有记录、交换操作、外部形式的旅行尚未完成。 |
| OSTFP 资产史 | 在 Manifest 1.4.0 中,将实验版和角色组合和历史结构应用到会员结构中。 | 兩個SDK都會測試物理ZIP和有限束縛。系统验证不包括完整的ZIP依赖关系测试。 |
| 生产、表达、可携带DSP | 5.4 继承侧结构,更改版本和Score pin。 | 有限的转移和静态坐标和依赖测试。一些报告、扩展、音频模型、实时处理和音频比较仍在继续。 |
| 分布式会议,生成和重复性 | 添加的试用文件的序列。 | 它有Snapshot、Visit交换、生成要求、结果、招聘和限制绑定功能。5.4 所有事件、生成和观测记录的活跃转移未完成。 |
| 小型、代替、有效交换 | 5.4 独立版本的标准。 | 5.4 各方的处理正在单独实施。与新Core合并的合同尚未完成。 |
| 插件、C++、Rust、主机合作 | 请参见 Plugin Context、SDK Contract 和独立主机的相互操作要求。 | 共用界面和现实环境的整合,正式发布需要验证。 |

Manifest 方案的角色和版本限制符合生成时的试用记录。`companionSchemaFiles` 相应的角色和文件名,并在Bandle审查中的每个文件 `profile` 和 `profileVersion` 把它合成。Distributed Session 的事件方案也被列入同一系列的目录中。在 Manifest 中作为活跃的分布式会议存储的文件是Snapshot。Generation 和 Reproducibility 使用相同的证据方案。试验中的六个活跃的角色,每一个都将达到一个顶端。在兼容性测试中,每个角色都以Ajv进行正确的描述、不同的系列、版本和重复角色测试。ZIP 包含不同版本的描述,即使是 SDK 的读者也确认拒绝。草案领袖在解释每个合作伙伴内容之前将活跃角色重复诊断为Manifest的违反。虽然身份证和护照不同,但两项相同的角色都被拒绝。相应的文档本体版本也将分开。在嵌入证据中,将系列和版本的不一致与结构不一致的情况区分为相应的证据对象不一致的情况。连接类允许 coreResource、productionAsset、expressionResource 和 dspResource。最后三种要求相应的文件存在。例如,如果在生成证据中指定 generationResource 时,试用方案将被拒绝。试验证据是针对Manifest射影,5.4的独立生成和重复资产记录由继承的5.4 Reader处理。声明通道和实际所有权文件和资产的响应在Reader中相匹配。即使是结构上可接受的合作伙伴,SDK的转换和重新编辑也有另一个前提条件。SDK的实施情况 `docs/SDK_COVERAGE_PLAN.md` 要看见。

试用版不空的生产 `hostExtensions`不空的Expression扩展和实施报告、证据的报告、不空的DSP文件和图表扩展 `unassessed`／`authored-fixture` 除保存的其他列车,也拒绝在试用程序中符合SDK的下载范围。5.4 和前 ZIP 保持。文件的限制,如识别解决方案或资产的SHA-256等,通过SDK进行检查。在正式版本的候选人生产继承了固定5.4主机扩展序列和元素的结构。适用于候选人带和公开预订配置,读者将保持未解释的数据。

试用音频模型架构继承了 1.0.0 的 Source、Object、waveform、curve、stft-mask、opaque Representation。试用阅读器将检查资产的完整字符连接和SHA-256、生产的框数频道、框区和原源的循环。例如 `startFrame = frameCount - 1` 可以选择一个框架。将分析的输入区域结合起来,并在同一分析中组中可选择最多1个Hypothesis。准备的EditPlan将处理gain、pitch-shift、formant-shift、reverse、time-warp、replace、pitch-curve、gain-curve、spectral-mask、engine-operation 的声明。包括对象的假设在计划中,以元资产的框架表明坐标。同一对象的时刻变更可达1个。例如,如果原始框区是 [10, 14),则Time-warp 的第一和最后的原始 anchor 将是 10 和 14.将替换波形样品率与目标相匹配,并包含在保存Render的输入pin中操作的资产。Pre-channel replacement Render 记录将与现有Score、从计划中获取的音频资产、另一个输出资产、生产区相关联。分析和排序的设置资产符合Manifest的束缚和声明SHA-256。计划参考的分析和レンダー自己的设置资产的Render `dataInputs` 包括在其中。分析proxy 作为对转换元直接在父母的分析-proxy 资产进行测试。离定和正向倾斜是已约合理的数字,要求转换器的半开放间隔内最后一个进化框的位置。行列以数为proxy的频道数量,转换器的频道数量以列数。保存Render的输入pin 包含两个资产。曲线放在相同的元资产上,Pitch编辑为Hz或Sent差,Gene编辑为dB。保持终端边界点和null。STFT 面具与对象的原框区相匹配,检查尺寸、实用长、因素限制性和 [0.1] 范围。在保存Render中,将面具和窗口资产作为数据输入而绑定。音源分解将组成波形和对象的响应、样品率、选择频道的行列和剩余差异相匹配。例如,如果要为2频道输入提供1频道波形,则需要2行1列的行列。样品一致的声明需要具有线性总和输入相同的比较框数的证据。非线形处理资产将由Manifest绑定。engine-operation 设置和参数资产被Manifest 绑定,并将其列入保存 Render 的数据输入。例如,可以保存记录单独功能的render要求的计划。如果试用阅读器不符合的阅读要求,则将原始数据保留在预订指定中,而在拒绝或转换Fallback指定中则将不符合。处理器的功能声明将作为声明保存。opaque 表达式将资产束缚与形式ID 和版本相匹配,并保持内容不解释。在未解决的计划中,保留明确的缺席对象的ID。保存Render 伴随未解决的计划输出是常规区域,不允许自动化转换。例如,如果您选择保存更换区域,则拒绝指定将以相同的选项播放原始对象区域。在 delta 中,频道、开始Tick 长度相匹配的源和输出量均为一对一。以原和输出为native配置,结合框架数量、样品率和频道数量。差距输出在 0 dB 中没有费德,有效的差距输出也选择了原区。通常在播放和Visit的指定位置重新检查选项。信号的分数和添加,Visit全域的验证,编辑的执行,PCM的解码,重组的实测,替代播放和排序是剩余工作。

试用阅读器将检查继承的3个伴侣的路径和Score pin的必需和许可字段,生产的最低1频道,Expression和DSP的文档ID。例如,空白生产。 `channels` 即使对SHA-256的声明是正确的,领导人却拒绝。对所有内斯特的领域进行结构验证,与此测试不同。

核心的 `timeline`、`tempo`、`meter`、`section` 和生产。 `channel`、`send` 关于,将与 5.4 的定义相匹配的试用阅读器进行部分测试。例子是时间。 `0 < bpm ≤ 1000`频道基因 `-120 ≤ gainDb ≤ 24`是的。时间签名 `beatGroups` 在某种情况下,将整体和分子结合起来。生产的 `kind: "track"` Core Track ID 可用,可用。 `trackId` 不能指定。对于受试以外的辅助领域和其他内斯特类型,还使用生成方案进行测试。

核心的Track、Clip、Note 检查了继承的字段名称,并将其列入 `pitch` 和 `soundSlotId` 排除,检查 Sound Slot 的存在, MIDI 值和 velocity 变化后范围。如果剪辑从Tick 240开始,而Note的本地起点位置为-120,则Score绝对位置将成为Tick 120,保持其离线。绝对位置负面的输入被拒绝。

核对逻辑 MIDI 总线、歌词的文档、短语与单元、Voice 的文档与 Track，以及 Alignment 的单元与 Note。当 Alignment 显式指定 Voice 时，要求单元属于同一文档，且有音高的 Note 位于该 Voice 的 Track 上。固定触发音不能作为 Voice 的歌唱 Note。VocalPerformance 核对所属 Clip 的 Track 与 Voice，并核对显式指定的 `noteIds` 只允许此剪辑的参考。

MIDI事件的类型 `clip.start + midiEvent.start` 检查并保持负的Clip内外套,将成为非负的整体数量。phoneme 的 lyrics 单元在 Voice 文档中解决, phoneme 曲线和演奏方式的 Note 参考在同一 Clip 的 PitchNote 中。特殊跟踪的角落参见在同一个人资料中的语音声明。MIDI 的所有消息值和歌曲曲线的补充和输出验证分别进行。

Notation 将重复共享 ID、Part 与Staff、Voice、Measure、Event 的所有权关系、Instrument、Musical Model Object、lyrics Event 和 Core Performance Plan 的参照进行检查。在Interchange中,参考记录的父母关系与循环、保存资源宣言SHA-256相匹配。`originalPreserved: true` 如果原始文件和存储片段在试用OSTFP,请求对实际工作的资产绑定。例如,在保存原始MusicXML的例子中,您将URI和SHA-256记录到Score。`coreResource` 添加了束缚。此验证不评估URI或收集器,并将对所有对象和乐观的合理数小时检查进行单独的实施。

Notation 中的Layout,Interchange `mapped`／`estimated`音乐模型关系 `proposed`／`confirmed` 参考是由Core、Model、Notation的类型ID和OSTFP内的Production的类型ID解决。如果你指的是Core Note `ownerId` 与真实的Clip ID相匹配。不活跃的反应将保持为原始数据。Notation 中的 Measure 中的 Anker 和 Event 的终端位置将合理数与整数交叉相匹配,允许 bar 结尾一致。例如,在四个酒吧的长度。 `11/3 + 1/3` 被接受,`11/3 + 2/3` 被拒绝。装饰的声音很长。 `0/1` 然后,检查同一部分的安卡和一致顺序,拒绝安卡的循环。Audio Model 的参考和 Time Map 本身的含义测试是剩余工作。

在Musical Model中,Score Performance 的Tick 手表与实际Score 的PPQ相匹配,有限计划的所有者是Performance 手表和其 Visit 指向的Occurrence 和 bar 的所有者是四分之一的笔记手表。试用OSTFP 将音频手表的所有者解决为 Production 的音频资产,并将模型框架手表与资产的样品率相匹配。Time Map 探讨了不同手表、2点以上的安卡、预定合理数和两轴的严格增加。例如,目标 `1/3` 从 `1/2` 如果你进去,接受。`1/4` 如果回来,我拒绝。测试不进行补充或外插。

在评估API中,呼叫方选择了 `valid` 仅在时间地图的关闭区域,包括第一个和最后一个安卡之间的线形补充。例如,源。 `0 → 1`是目标 `1/3 → 1/2` 如果是索斯。 `1/2` 是目标 `5/12` 要做。输出是约分配的随意精度的合理数量,并且不会对框架或Tick进行整数旋转。使用OSTFP来评估包括音频时钟,可以检查生产的所有权关系。

<a id="固定例による構造検証"></a>
## 基于固定案例的结构验证

TypeScript SDK 构建后,在使用环境中指定 Ajv 8.17.1 的 Draft 2020-12 模块。此验证脚本不会添加SDK的分布依赖。

```text
node tools/check_native_draft_schemas.mjs native-draft-schemas PATH_TO_AJV/dist/2020.js
```

在2026-11-28的开发测试中,从固定输入中产生了18个计划,并在Ajv 8.17.1中结合了现有接受和拒绝的例子。对象是转移的例子03、04、05、试验会议、证据、生成和重新发行固定0.7的生命周期输出。测量范围仅限于测试脚本中包含的结构案例。

固定例子03至05转移,并检查产生的Manifest、Score和每个对象的合作伙伴。JSON Schema 的结构限制。`format` 外部验证器和播放时的音乐和资产的意义验证不包括。

Audio Model 测试Validator 在阅读时进行同样的测试,并将 Production 成员的路径和 JSON Pointer 插入。编辑、分解和编辑操作分别进行检查,并将独立问题集成并报告。源序列、分析、对象、代表和计划的不一致,以ID单元跟踪,并在保留依赖的Render时检查独立的Render。预订结果包括Render的ID和文件上的位置,以及第一次到达的原因诊断。例如,如果父母源缺席,则父母ID将作为写下的序列元素的原因。通常的阅读停止在第一個錯誤。例如,如果您在第一波形表达中超越了资产的终端,则在Production中指示 /audioModel/representations/0/waveform/frameCount。没有个别位置的测试指向 /audioModel。ZIP 或 Manifest 等音频模型测试之前的错误将作为常见的阅读错误返回。

Audio Model Object 将以相同的 Score 和 Production 模型 ID 解决。例如,在音频操作的参考中指定 ownerId 并将其与另一个计划的同名操作区分开来。音乐的连接不会导致编辑的传播。parentObjectIds 和 supersedesObjectIds 将循环进行测试,并保留依赖的 Render,如果先前记录被关闭。

分析的 supersedesAnalysisIds 和 EditPlan 的 supersedesPlanIds 参见每个集中的先例记录。每张图表都是非循环的,如果前置不有效,则保留后置存储Render。例如,计划A取代B的声明被拒绝,而计划B取代A。如果您将以前的音频资产添加到现行计划输入中,则将其列为现行计划输入。

试用包装的证据的主体是生成Manifest图表,不允许证据家庭的描述。例如,将原始Manifest留在主体中,并拒绝包含自己的描述子的形式。与父母Manifest的差异和实际工作相匹配,包括顺序,是读者的责任。验证工具包括SDK发布的证据、预备的扫描和自我描述、错误的绑定式、非零预备的修正等拒绝案例。

试验的Manifest、历史、会议和证据,参见相同的ID和SHA-256的定义。ID 最多为 128 个字符,字节长度为安全全数范围。例如,空资产的sizeBytes 可以使用 0 ,而历史和证据的完整 byte ID 的 byteLength 则需要 1 或以上。在试用Manifest和历史的会员通道中,拒绝空点部分、百分比、列和控制字母。例如, a/.. 和 a% 2fb 不合适。NFC、Unicode Reports、真实会员的存在和黑客是由Reader合并的。继承人 5.4 计划不变。

外部证据的历史参考、生成要求的baseContext、生成结果的request、baseContext、outputContext 是由ID 和完整的字体识别组成的相同的束缚定义。生成要求的指示和TrackId不允许孤立的SaloGate。例如,旋律符号的Unicode尺寸值是允许的。要求范围的终端,对象跟踪解决方案,结果与原产物的差异,完整的工作合并是SDK的测试。

生成要求的输入范围为半开放间隔。如果起点长度为 9,007,199,254,740,990,终端将处于安全整数范围内,长度2将被拒绝。字符串的微小、虚假值的Tick是结构错误。生成结果将要求文档的完整字符束缚起来,因此如果同一 JSON 值添加终端空白,则会失败的亮度合并。共通的确认数据是 sdk/fixtures/draft-generation-scope-cases.json。

笔记更改后的区域必须在要求的半开放间隔内。例如,如果 Notes 区域是 [320, 560),则相同范围的要求将符合边界。拒绝将开始321或终端缩小到559。可在兼容范围内重新连接Production的Score pin,但不允许对资产进行更改。即使在资产交换后将Manifest和Production的黑客集成在一起,则不符合保留原始资产的条件。

生成候选人创建的API将呼叫方提供的改进项目Score与现有需求相关联。例如,如果您只改變 Notes 插件,請更新 Production 的 Score 插件,並重新計算 Expression DSP 的 Score 插件和 Manifest 的相應插件。输出候选人、Context和Outcome在通过现有候选范围测试后返回。招聘以另一种程序进行。

如果在创建候选人时得分发生变化,则保存Render和报告需要单独重新发布。目前的候选人Writer将通过相关文件护照拒绝。招聘将受试的候选人、Context、Outcome交给现有本地招聘API,并将现有的ZIP与前的ZIP的识别符进行比较。同一招聘ID的完整一致性将返回同一接收记录,并将从旧ZIP到更新检查点采用不同的ID,则将成为竞争。

包含准备的会议的笔记候选人将从结构值中播放截图,仅更新了相应的Score的完整字符识别器。保留原始文件、修改ID、有限计划、所有Visit的启动信息、选择Visit、会议ID和授权人。例如,原与权威不同的候选人,即使候选人ZIP的束缚本身已经建立,却拒绝作为变更范围之外。附加或删除笔记的候选人应遵守现有同包文件限制。

相同包的生成和重复性证据可以重新发行,如果在 Notes Update 候选人中显示了每个角色的新 ID。原始证据文件的路径、角色、版本保持,更新音乐状态和依赖文件的Manifest射影。例如,具有生成和重复性两者的候选人需要不同的新ID,而重复性声明保持不明。原来的证据仍然留在旧项目中。

<a id="54から60候補へのスキーマ差分"></a>
## 5.4 到 6.0 候选人的计划差异

[转会图书的“schemaInheritance”](../../../../../registry/native-migration-draft-1.json) 在 JSON Pointer 中列出与固定版本的差异。候选团的审计,检查是否符合记录在书中记录的差异范围,并且是否符合已返回固定版本的限制。

| 斯基玛 | 6.0 与候选人的结构差异 | 转移的影响 |
|---|---|---|
| Core | 识别信息和路线版本。继承的音乐数据的字段定义相同。 | 将文件格式识别和转移,OSTFP还将更新同包Score的版本和黑客。 |
| 制作 | Profile 和 Score Pin 的版本,请参见 Audio Model。候选人是固定版本。 `hostExtensions` 恢复序列限制。 | 您可以查看未知的主机扩展。限制重束和逆投影的可见性分别确认。 |
| 音频模型 | EditPlan 和 STFT 具有试用性结构限制。 | 不限于所有有效的固定版本的计划都会被候选人接受。进行和保存数据的检查区分。 |
| 音乐表达 | 更新个人资料版本和Score pin的参考点。扩展,解释报告的基础,证据资产 ID 继承了固定版本的结构。 | 實施記錄的報告,在對象變化時保留為舊對象的證據。 |
| 移动 DSP | 更新个人资料版本和Score pin的参考点。文件、图表扩展、替代音源的关系和申诉人所示的根源继承了固定版本的结构。 | 存储的替代音源声明与原始图和Production相连。再束縛時,應用先檢查。 |
| OSTFP 宣言 | 版本、路径、识别器、尺寸限制、同包作用和束缚、历史和转移参见。 | 符合文件和资产声明,不符合的文件应遵守转会记录的保留或拒绝条件。 |

此表显示了候选方案与固定版本的比较。根据STFT的结构测试,`window: "hann"` 和 `windowAssetId` 附件通过固定 5.4 计划,但在 6.0 候选计划中拒绝。候选人如果插入窗口,则错过了资产ID,使用因素资产的窗口。 `window: "asset"` 并宣布 Asset ID。编辑计划,`state: "ready"` 為 `unresolvedObjectIds` 加入,在固定 5.4 计划中通过,但候选人拒绝。候选人是 `state: "unresolved"` 只要有,请求未解决的ID列表,并允许保存计划。这些是结构的对比,资产、对象ID的解决和处理结果的验证是不同的项目。

如果候选人在OSTFP中阅读STFT面具,请参阅面具的资产,并将其音频模型带来的生产文件 `productionAsset` 被束縛解決。资产会员在ZIP中,即使Manifest上的黑客是正确的,如果没有相关的约束 `SDK.UNRESOLVED_RESOURCE` 返回。在Windows上,确认两个SDK都拒绝同一个候选人,并在绑架有效时将面具资产和原始ZIP保持完整的Bit。

`window: "asset"` 當時的 `windowAssetId` 必定,在内置窗口中忽略。资产窗口 `windowAssetId` 相同的制作文件。 `productionAsset` 被束縛解決。窗口资产继承了固定 5.4 的定义,`fftSize` 一个有限的 `float64le` 指数、总数 `8 × fftSize` 存储工作。例如,FFT 尺寸 2 需要 16 位元。如果不解决资产的关联 `SDK.UNRESOLVED_RESOURCE`如果解决资产的长度与声明不同,或者因子为NaN或无限大 `SDK.INVALID_MANIFEST` 返回。窗因子不适用面具因子的范围(0,1)。音频模型测试的诊断是对面具资产的表达。 `assetId`关于窗口资产的相同表达 `stft/windowAssetId` 指示的。如果表达结构有效,诊断API将对面具资产和窗户资产进行测试。如果两者都有问题,按摩面具、窗口顺序报告并保留依赖的Render。如果已保存的Render 使用该窗口,则在 Render 的数据输入中也记录了窗口资产和其黑客。

被候选人限制的职能规则应用和转变反应将继续追踪,直到正式化。

<a id="版の検討に使う継承境界"></a>
## 使用版的遗产界限

`registry/conformance-inventory.json` 是的 `draftBoundaries` 适用于符合固定 5.4 标准文件的 19 系列。Core 和 Manifest 参见对继承结构的试验差异。Common、Musical Model、Notation、Interchange 和 Special Tracks 保持固定方案的参考。Production、Distributed Session、Audio Model、Expression 和Portable DSP 具有单独描述的试用范围。Generation 和 Reproducibility 除了固定版本的规则之外,还有新的状态的证据和历史的试用规则。Plugin Context、Generation Exchange、Implementation Profile、Lite 和 Efficient Exchange 的行列可参见固定版本的标准文件和版本。

该分类是为了符合本草案和固定5.4的,不代表SDK的支持声明或6.0正式版本的批准。例如,Lite 的现行部署先线为 Core 5.4.0,试用 Core 是否可以作为输入来决定另一个合同。

<a id="manifestとscoreの版結合の検証"></a>
## Manifest 和 Score 版本的结合验证

原型固定版读取器核对 Manifest 1.4.0 和 Score 5.4.0，草案读取器核对 Manifest 2.0.0-draft.1 和 Score 6.0.0-draft.1。须同时核对 Manifest 的 Score 描述符声明的版本和经哈希验证的 Score 成员内部的版本。在七个 ZIP 用例中，混用固定版与草案或使用未发布版本时会 `SDK.UNSUPPORTED_FORMAT` 要检查它是如何。
<a id="配布時のワイヤ版の互換条件"></a>
## 配送时的电缆版本的兼容条件

草案列表 `wireVersions` 显示 Score 格式、版本、Manifest 格式、版本和所要求的 Score 版本以及保留对象的任何补充。活跃文件的 role-family 版本在同一目录中 `companions` 写在其中。该草案将 Core 6.0.0-draft.1 和 OSTFP 2.0.0-draft.1 结合起来。

正式版本的候选人验证,确保Manifest的 Score 和 Core 图表相匹配,并确保每个活跃文档的 role-family 图表相匹配。随机补充的保持范围与活性功能的响应范围不同。请确保您在分发的两个 SDK 中可以阅读和写出相同的组合,并且可以单独下载和保存固定 5.4 格式。从草案转换为正式版本,将通过过渡规则和合适性考试处理。
在候选人计划的合适性考试中,将以当地名称和公开预定ID相同的接受或拒绝案例相结合。公开ID的考试解决了新方案之间的参考候选人URL,固定5.4的参考现有ID。

Core、Manifest、Production、Audio Model、Expression 和Portable DSP 的草案和候选人的继承审查,将固定 5.4 代码与记录的 SHA-256 长度相匹配。与 JSON Pointer 单元进行比较。`schemaInheritance` 只有在宣布的变更点才会有所不同。如果候选人要求恢复固定 5.4 结构,则将草案的限制点列入记录中。 `candidateRestoresBaseline` 要明确的。生产的主持人扩展序列如此例。候选人Core的PPQ上限等未宣布的变更在审查中被拒绝。

`node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-public-layout` 可在本地进行公开安排。新文件将与公布的ID相匹配的参考,`schema/6.0.0/` 把它放置。固定 5.4 的依赖方案和许可证 `baseline/` 全身工作,全身工作。在版本2的目录中记录的转会图书将描述与分布生成所使用的图书相同的公开名称空间、候选和继承文件集合、版合并和伴侣版转移。配置审计,除了单个文件的黑客,将这些值与收集的记录和分布生成部分相匹配。例如,从收集的图书馆的标准URL中删除版本,并更新其图书馆的SHA-256的目录,即使候选人图书馆仍然留下原始版本ID,则拒绝。目录和图表的版本、保存形式或继承人职位没有任何变化。

在公开配置的验证中,将它们与配置目录和固定5.4的原始记录相匹配。与原始字节不同的文件,即使配置目录的值相匹配,也被拒绝。`public-schema-catalog.json` 记录配置通道、ID、字段长、SHA-256。在分配前的照明中,请确保有同包的参考先图和URL解码的JSON Pointer的参考先图。URL 的配置是另一个项目。

`node tools/check_public_schema_layout.mjs PUBLIC_LAYOUT_DIRECTORY AJV_2020_MODULE_PATH` 将文件列表、识别信息、ID和配置路径的匹配、参考点连接到该目录,并在离线上编写图表。在分布验证中,它在生成后立即进行,并保留目录本身的SHA-256和长度。

候选人配置的名称空间应与用于验证的支票出口转会合同簿中记录的公开预定值相匹配。Core 和 Manifest 的格式和版本,以及 Manifest 所引用的 Score 版本也符合本书。即使改变的图表的SHA-256和长度反映在标签中,图表和版本的不同配置被拒绝。

活跃的Companion,由Manifest允许。 `role`・`family`・`version` 与此相匹配,与此相匹配的斯基马 `profile`・`profileVersion` 把它从笔记本上拿出来。随意补充文件允许的家庭和版本,除了描述 `required: false` 把它合成。

目录版4。 `specificationEntryPoint` 是的 `normative/spec/6.0/SPECIFICATION.md` 指示的。执行者将从本文中开启19系列的原始反应表、6.0的变更、测试和转换范围以及任何工具草案。`normativeSources` 所有的文件都将被记录在配置中。從版本3退出。 `baselineArchive` 是的 `normative/baseline/OSTF_5.4.0_GitHub_Release.zip` 在固定 5.4.0 的原文中放置,`inheritedBaseline` 它的长度和SHA-256表示。配件包括89名成员的各个ID和19系列固定架构的记录。在过去的目录中,适用于当时的文件集。

例如,要检查Lite的拒绝报告,请与附加的标准簿进行检查。 `fixedExchangeEntryPoints` 从 `OSTF-Lite-Conversion-Report` 选择的。应对。 `families[].baselineSchema.archiveMember` 從 ZIP 獲得所指定的計劃,並從原始的 `$id` 然后登记。共用定义的参考也以相同的ZIP解决,选择的行 `fragment` 使用现有的定义。標準文本和例子也可以從相同的ZIP獲得。

旧版2号。 `normative/` 在候选人的规则本文,转会记录,许可证记录, 5.4 的原始 ZIP 将以识别信息指定。配置审查会根据每个目录版本检查文件集和字体。

標準源的改變在生產時統一到LF,`normativeLineEndings: "LF"` 要记录。长度和SHA-256在配置后字符串中计算。继承方案和固定 5.4 文件的本件不受改造转换的对象。

在生成直后分布审计中,除了与目录相匹配之外,收集的6.0标准文件将与同一通道的LF正常化后字符串相匹配。修改文件及更新目录的配置,在此条款中拒绝。过去的分配成果应基于其成果的目录和记录的来源进行检查。提交候选人的URL时,答案工作会分别进行。

配置目录 `catalogVersion: 1` 表明目录结构的版本。`wireVersions` 记录了Core、Manifest、Manifest中的Score版本的组合,`inheritedBaseline` 记录继承人 ZIP 的版本、Bit Manager SHA-256。目录的版本连接以转会图书和计划定数相匹配,继承人ZIP的标识符则以原典图书相匹配。没有传统版本的甲状腺数据的分布记录可以继续通过文件识别器和图表定数进行验证。

在公开配置的验证中,确保Manifest的Score描述和Production的Score pin都参见了各自的定义。Expression 和 Portable DSP 参见相同的Production的Score pin,准备分布式会议定义比特识别器,包装证据的主题是候选人Manifest,Production的audioModel参见候选人的Audio Model。与参照的存在相结合,这些参照符合URI和Production的Score版本指定。Manifest的历史和转变符合转变历史计划的单独定义,SHA-256和ID见证方案相应的共同定义。在公开配置的审计中,每个参考都应对指定的URI和弗拉格门。
<a id="公開予定の配置と仕様の対応"></a>
### 公开安排和规格应对。

下列路径是本地产生的候选人公开配置的相对路径。根据表的规格,检查合适范围。

| 斯基玛 | 答应的特性 |
|---|---|
| `schema/6.0.0/core.schema.json` | [核心的继承](NATIVE_MIGRATION_DRAFT.md#coreとmanifestのスキーマ継承) |
| `schema/6.0.0/ostfp-manifest.schema.json` | [版本连接](NATIVE_MIGRATION_DRAFT.md#m5の再束縛対象と版候補)、[资产与束缚](NATIVE_MIGRATION_DRAFT.md#素材の完全性と束縛)、[补充文件](NATIVE_MIGRATION_DRAFT.md#任意補足文書) |
| `schema/6.0.0/production.schema.json` | [活跃文件的转移](NATIVE_MIGRATION_DRAFT.md#アクティブコンパニオン移行の設計案) |
| `schema/6.0.0/audio-model.schema.json` | [包含保存Render的转换](NATIVE_MIGRATION_DRAFT.md#変換手順と失敗) |
| `schema/6.0.0/expression.schema.json` | [文件和资产的重新连接](NATIVE_MIGRATION_DRAFT.md#m5の再束縛対象と版候補) |
| `schema/6.0.0/portable-dsp.schema.json` | [文件和资产的重新连接](NATIVE_MIGRATION_DRAFT.md#m5の再束縛対象と版候補) |
| `schema/6.0.0/session-snapshot.schema.json` | [准备好会议。](NATIVE_MIGRATION_DRAFT.md#版とスコープ) |
| `schema/6.0.0/package-evidence.schema.json` | [生產與再生性的整合證據](NATIVE_MIGRATION_DRAFT.md#生成と再現性の証拠) |
| `schema/6.0.0/migration-history.schema.json` | [歷史領域及恢復](NATIVE_MIGRATION_DRAFT.md#manifestの履歴領域) |
| `schema/6.0.0/evidence.schema.json` | [新状态的束缚与识别](NATIVE_MIGRATION_DRAFT.md#新状態の束縛を作成する試作プロファイル) |
| `baseline/ostf-common-1.0.schema.json` | 固定 5.4 Common |
| `baseline/ostf-musical-model-1.0.schema.json` | 固定 5.4 音乐模型 |
| `baseline/ostf-notation-1.0.schema.json` | 固定 5.4 Notation |
| `baseline/ostf-interchange-1.0.schema.json` | 固定 5.4 交换 |
| `baseline/ostf-special-tracks-1.0.schema.json` | 固定 5.4 Special Tracks |

公开日程列表的文件集合 [转会簿](../../../../../registry/native-migration-draft-1.json) 和它完全一致。生成器在创建输出目录之前,审计工具将相同的文件集合与下载目录相匹配。固定 5.4 的依赖方案和许可证的原始识别 [原典图书](../../../../../baseline.lock.json) 它正在记录。各式各樣的標準資料及適合考試 [合适的图书](../../../../../registry/conformance-inventory.json) 参见。

<a id="配布監査の実行結果と成果物の照合"></a>
### 分配审查的结果和成果的相应性

分布审计以隔离的SDK进行合适案例,并识别包装、计划和执行日志的信息 `verification.json` 要记录。存储后的粘贴将其报告所指定的真实文件重新加载,并检查其长度和SHA-256的架构识别器、继承文件和分布目录的完整性。在各OS中,相同的成果相匹配。如果要指定 SDK 兼容表,则使用该表所参考的个别审计记录。

在分布审计中,从同一输入到另一个目录也产生了候选人公开配置。将两个配置的目录的完整字符和记录在其中的计划、继承资料和标准文本相结合,并将重生配置的目录识别器存储在执行记录中。

版2的公开配置,`normative/` 下列文件和中间目录集合 `normativeSources` 符合规则的路径。如果包含未列出的文件或通常非文件的项目,则在配置审查中拒绝。
