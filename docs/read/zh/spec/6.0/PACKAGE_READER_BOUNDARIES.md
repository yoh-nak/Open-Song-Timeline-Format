<a id="パッケージ読み取りと互換性の境界60開発草案"></a>
# 工程包读取与兼容性边界

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/PACKAGE_READER_BOUNDARIES.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/PACKAGE_READER_BOUNDARIES.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/PACKAGE_READER_BOUNDARIES.md) [![简体中文](../../../../images/nav/lang-zh.svg)](PACKAGE_READER_BOUNDARIES.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/PACKAGE_READER_BOUNDARIES.md)


<a id="d6-111--60採用"></a>
## D6-111 · 6.0 采用

将下列 Unicode Pass 比较程序应用到 Manifest 2.0.0。5.4 的原始版本没有指定 Unicode 数据版本,因此不将此限制添加到固定 5.4 的位置。如果固定版本的下载实施诊断出超越响应范围的输入,则将被视为其实施限制。5.4 允许的 ZIP64 也可使用 6.0。应对测试的存储方式和资源上限在实施声明中列出。下面是考虑时的观察和SDK处理的部分记录。

5.4 `docs/PACKAGE_AND_MIGRATION.md` 第一至第三条要求物理ZIP、Manifest、实体成员和资产的结合。被继承。 `docs/COMPLETE_MANUAL.md` 在“OSTF Project Package 1.1” §2–6 包含处理目录项目,NFC 案例文件夹的通道一致性,ZIP64 允许,完整原始和重新存储后的差异。這些意思也會在 6.0 發展中傳達。

<a id="実装で明確になった点"></a>
### 實施時已明確。

- **路径比较程序。** 继承文件的 §2 要求 NFC 和案例文件,但没有显示规格和比较的详细信息或 Unicode 数据版本。例如 `assets/Straße.wav` 和 `assets/STRASSE.wav` 只有小字母化,不同名称,在Unicode的完整案例文件夹中碰撞。在 6.0 中,我们将考虑标准化Unicode数据版本、比较密钥的生成顺序和与目录项目的冲突判断的建议。在此SDK中,使用以下Unicode 15.0.0固定的比较:
- **包装的兼容范围和SDK的兼容范围。** 5.4 允许 ZIP64。目前的 SDK 支持单磁盘 ZIP32 和有限的 ZIP64 和无签名/无签名的数据显示器。ZIP64 的扩展数据区域和 ZIP64 以外的附加字段将被视为后续工作。例如,即使在 ZIP64 附加字段中存储固定尺寸的相同资产,资产的 SHA-256 不会改变,档案识别会改变。6.0 将考虑独立宣布物理应对范围和存储内容的验证范围的建议。
- **Asset 解決與歌曲意義的測試。** `(documentPath, resourceKind, resourceId)` 由完全一致的资产获得,独立于在乐曲中的所有参考和可再生性确认。例如,同一 `resourceId` 可以在另一个文件中提到另一个资产。结果可以带有测试范围和未解决的对象。将现有Manifest添加补贴领域的建议目前不被采用。
- **Score 投影的兼容性。** 现行实施的投影将返回与Manifest 1.4.0相关的Core 5.4.0的字符串,列出错过的成员,并将原来的档案保留分开。噪音源、生产和可用的连接的削减将被视为输出积分损失。从旧版本的意义转换需要每个版本和转换方向不同的规则。

原名改名、计划版更改、兼容性破坏的转变,这一次不引入。上面的例子是为了确认规则而描述的,执行观测尚未取得。实施范围和限制 [SDK API](../../sdk/API_REFERENCE.md) 参见。

<a id="データディスクリプタとzip64の照合"></a>
### 数据显示器与ZIP64相结合

APPNOTE 按照 § 4.3.9 , § 4.3.14–16 , § 4.5.3 中央目录的尺寸要求存储数据的终端,并从下一个本地标题或中央目录的间隔确定显示器的长度。由于没有签名的情况下,CRC 是 0x08074b50 ,所以只有前四个字符就不会被认为是签名。ZIP64 与传统字段相结合,0x0001 的字段顺序,64 位尺寸。由于会员存储方式的差异,不需要更改Manifest的SHA-256 ,ZIP原始识别从每个原始字符串计算。[PKWARE APPNOTE](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)

这种实施将扩大 5.4 的阅读范围。6.0 新格式识别器、图表变更或现有文件的编辑不伴随。作者创作的例子和预期值在SDK开发者手册中记录,执行结果未取得。

<a id="manifest-140の構造と補助文書"></a>
### Manifest 1.4.0 的结构和辅助文件

固定 5.4.0 schema/ostf-package-manifest-1.4.schema.json 路径和 $defs 的每个字符串,以及 docs/PACKAGE_AND_MIGRATION.md §1–2 遵循。关闭的路径和字符串拒绝非声明密钥,并允许有任何会员的对象在metadata 和 extensions。例如,路径下方的 vendorNote 会出现结构错误,而 extensions.vendorNote 的内容则会留在原始位置。

对于 Generation Exchange 1.0/1.1、Efficient Exchange 1.0、Implementation Profile 1.0、Lite 1.0,Manifest 的 family/version 和实体的 protocol/protocolVersion、profile/profileVersion 或 format/version 组合相匹配。例如,如果Manifest 宣布OSTF-Lite 1.0.0,而会员表示“OSTF”格式,则即使 SHA-256 相匹配,文档识别不一致。识别人同意的辅助文件也将作为不透明文件报告,并未宣布有意义的解释或执行能力。

6.0 也将关闭的结构、扩展物体、文件识别和处理能力分别描述。此时,新的Skyma识别器和转换编辑将不会被引入。實施範圍是Manifest 1.4.0 和 Core 5.4.0 的組合,未經執行的書面確認例。

<a id="unicodeパス比較の手順"></a>
### Unicode Pass 比较方法

5.4 继承手册 §2 和 Manifest 1.4.0 图表中的 #/$defs/path 要求 NFC 的 POSIX 相对通道和案例文件夹的统一性。将比较数据的版本和处理顺序固定并执行如下。

1. ZIP的ASCII名称,或多元旗比特11明确的严格UTF-8名称。當地標題名稱與中央目錄和字符串相結合。
2. 限制范围到 Unicode 15.0.0 的分配尺寸值,要求原名为 NFC。将名称定义和接受,或修正Manifest的路径,并以完全一致的方式解决。
3. 比较密钥是 NFC(full-default-case-fold(NFD(path))。使用CaseFolding的C/F,土耳其语规则不适用。除此之外,在目录项目的结尾 / 比较之前,拒绝与相同的密钥或文件亲属的路径。
4. 比较密钥是专门用于档案中的冲突测试,不适用于保留的名称、会员字符串、SHA-256。

这个案例会导致 assets/Straße.wav 和 assets/STRASSE.wav 碰撞。可以保存日本语NFC名称。使用新符号位置或其他字符代码的文件可以存储,但目前的SDK将不受检查。SDK 从CPython的Unicode 15.0.0 数据中创建两种语言的兼容表,并使用 NFC/NFD 的同一版本及以后的运行环境。在 Python 3.11 的 Unicode 14 环境中,SDK 补充了 Unicode 15 连接类的添加。在 Windows x64 的隔离分布审查中,确认了非ASCII 的 ZIP 输入。

[Unicode 15.0.0 CaseFolding 编辑](https://raw.githubusercontent.com/unicode-org/unicodetools/main/unicodetools/data/ucd/15.0.0/CaseFolding.txt) · [Unicode 正常化](https://www.unicode.org/reports/tr15/)

<a id="宣言された依存とローカル束縛"></a>
### 被宣告依赖和当地束缚

5.4 固定版本基于 docs/PACKAGE_AND_MIGRATION.md §3–5 和 docs/REPRODUCIBILITY.md §5。即使宣布的资源有效,但没有明确的Manifest限制,SDK 无法解决本地资产。结果包括宣言原文的路径、种类和ID。例如,如果只有一个具有相同身份证的核心资产和Expression资产被绑定,则不假设另一个资产获得了相同的本地比特。档案外资产的 onMissing 和在文档方面宣布但不受约束的资产列表是不同的信息。

Reproducibility 1.0.0 的 resources [].dependencies 作为相同资源记录中的非循环图表进行测试。如果 A 依赖于 B 而 B 依赖于 A 的例子,如果两种资产的 SHA-256 相匹配,则依赖性测试将失败。依赖格拉夫有合理性,也不能确定参见前的所有工作或重生和重复的执行条件已满足。

虽然 Production 0.7 的 asset.purpose 包含 renderedAudio,而 Manifest 1.4 的 asset.purpose 则不具有相同的值。继承“OSTF Project Package 1.1”第5条的宣言用途条款适用时,Production 的 renderedAudio 和 Manifest 的 other 不会自动被视为相同用途。现有用途不转换为上写,存储角色和音乐用途不同时的明确图像将成为未来的候选人。

在 6.0 中,各用途依赖封面将分为宣言依赖、包内资产集合的依赖、执行环境满足的依赖。这一次,我们没有改变原始识别器、计划转移规则,并增加了SDK的测试结果。确认例子是作者创建的,执行观测未取得。

<a id="参照箇所に基づく依存報告"></a>
### 基于参考点的依赖报告

沿用 5.4.0 的 docs/MUSICAL_EXPRESSION.md 第 3–4 节和报告规则，以及 docs/PORTABLE_DSP.md 第 2、9.3 节和采样播放、替代渲染规则。Expression 的词汇、校准和报告证据属于其自身的素材清单。外部 FIR 系数引用 DSP 清单；采样播放、FIR 脉冲响应和替代渲染的音频引用 Production 的 audioSource 清单。显式固定的 Production 标识与实际内容不一致时，检查仍会失败。

SDK 将对象显示在 JSON Pointer 文件中的路径、类型、ID 文档中,并区分未宣言、种类不一致、无束缚、无生产、无生产线、无束缚。例如,即使同一 ID 的 FIR 资产存在于 DSP 和 Production 簿中, kernel.resourceId 只会解决 DSP 方面。报告证据和未选择图的资产也可能出现在参考结果中。在创建操作必备资产集时,将对象从操作和选择状态等重演、解释、观察等中缩小。

格式识别、图表和转换规则不会改变。比较的预期是描述的,但执行的观测尚未取得。函数内容、音频样本格式、处理图表的含义测试和完整依赖封闭是后续工作。

<a id="dsp素材の宣言同士の照合"></a>
### DSP Asset 声明相匹配

符合固定 5.4.0 的 docs/PORTABLE_DSP.md §9.3、§11.2 和 Production 0.7.0 的 audioSource 定义。将外部FIR的宣言长与指数×8比特相匹配。对于样品播放器和音频IR,将图表的样品率、使用的频道数量和源的半开框区与Production的资产声明相匹配。物品共享的IR需要一个频道的资产,并行的IR需要一个频道的资产和节点的相同数量。

例如,在宣布16位因子为三位的参数中,如果资产指数和Manifest 连接相匹配,则会出现长度不一致。长度和音频甲数据的不一致性,无需上写束缚状态,每参考报告。使用 DSP 图表 ID 限制明确指定的图表的直接参考。生产所选择的设备和图表的可用性,轮区,指数值,音频编码,流动依赖包将成为未来的处理范围。

本次的草案和SDK实施将具体化现有规则5.4。格式识别、计划、转移处理未发生变化,确认例的执行观测未取得。

<a id="レンダー選択出力の祖先全ノードの評価"></a>
### 雷达选择,输出的祖先,所有节点的评估

固定 5.4.0 docs/PORTABLE_DSP.md §2–4 使用 Production 的 rendererSelection 作为设备的处理方式,每个框架评估所选图表的所有节点。例如,即使是远离输出路径的samplePlayer,只要属于选项图,该资产可能需要进行评估。如果将资产仅限于输出节点的祖先集合,取消它,就会改变现有意义。

SDK 会对静态可携带的 Production 设备进行图形ID、角色、Production 点和连接端点的检查。连接到输出的祖先节点和选项图中的所有声明资产参考单独返回。在 enabled:false 的静态状态下,不需要处理资产。在 enabled:true 中,bypass:true 将留下申报资产参考,以便情况继续进展。连接检查处理终点和输出数量、输入端的重复,不确认因果顺序,考虑到信号型、必需输入或延迟。

11.2 的 gate-loop 要求源窗中包含的正长度的 half-open 间隔。例如,在窗口 [100,200) 中,轮子 [150,200) 是区域内, [150,201) 是区域外。one-shot 沒有輪子界限。SDK 将其与声明值相匹配,不会进行音频解码。

格式识别人、斯基马和转换规则没有改变。动态有效的/Bipass交换,频道路由和侧链依赖,执行的可行性和因果日程延迟。这里的例子是由作者创建的,执行观测未取得。

<a id="型付き端点と瞬時依存"></a>
### 模型端点和瞬间依赖

基于固定 5.4.0 的 docs/PORTABLE_DSP.md §3–4 和 Portable DSP 1.0.0 的 Graph Connection 各节点的定义。音频1/2频道和扫描控制将作为另一个信号相结合。必需输入只有一张,随机输入最多1张。输出只连接一个图形宽的音频。例如,如果连接一个频道的控制轴承到一个频道的音频,则信号类型不一致。

在即时依赖,检查所有节点的旋转,除了有效的正数完整框延迟节点进入的边缘。从输出无法到达的循环也包括在测试中。例如, gain → gain 的自我回归是 instantaneous-cycle,而 gain → delay → gain 如果有有效的延迟,则通过这个循环测试。出力先祖的计算保持延迟输入的边缘,资产参考保持整个选项图。

SDK 报告测试结果。它不会产生框架运行顺序或同等排序节点的序列,也不会进行DSP处理。生产的插槽宽、侧链分配和处理参数的完整验证后续。5.4 的原始、形式识别、计划和转换规则不会改变。确认案例的执行观测未取得。

<a id="productionスロットとサイドチェーン"></a>
### 生产路线和侧链

固定 5.4.0 docs/PORTABLE_DSP.md §2–3,继承Production的设备链和侧链规则,并遵循Production 0.7.0计划的频道/侧链连接。确定所选择的可携带设备的属性与 deviceIds 完全一致,并将 Effect/utility 的图表输出宽与插槽相匹配。侧链以 targetPortId 的完全一致方式解决相同设备的 sidechain 输入,并将另一个非主管频道作为音源。不要让多个输入密切连接到相同的端口。

列出没有有效连接的必需端口。例如,如果用有效的斯特里奥关键信号连接到物品的必备端口,则会同时报告宽度不一致和必备端口不足。随机端口未连接不符合 5.4 的零输入规则,不列入缺陷列表。已关闭的连接不满足必需端口。对于 mute、tapPoint、followMute、自动化、上流处理和整个路由,与这个静态连接报告区分。

作为6.0的建议,图表单元的合理性和静态分配在Production内,单独表明实际输入信号的可用性。未引入新的原始识别,计划更改,现有文件的转移。确认案例的执行观测未取得。

<a id="productionの宣言グラフ"></a>
### 生产宣言图

沿用 5.4.0 的 docs/COMPLETE_MANUAL.md 中 Production 的通道、输出、发送和侧链规则，以及 Production 0.7.0 的 channel、send 和 SidechainConnection。输出和发送在通道间形成依赖边。侧链从音源通道指向拥有目标效果器的通道。master 是逻辑终点，发送的目标为 bus。侧链表达依赖，其信号不会混入正常输出。

将输出、桑德和侧链的声明结合起来,检查循环。enabled:false 也包括在宣言依赖。例如,如果在 track → bus 的输出中添加了 effect 的侧链,则在 track → bus 的输出中添加了 Effect 的侧链,但侧链不起作用,但声明图表中有一个循环。如果有参考漏洞,循环没有找到,结果将是不可确定的。如果形成循环的解决点,就会被发现。

该草案和SDK保留现有路线宣言,并将其与实际有效的处理、资产集合和正在保持的替代日历区分。格式识别人、计划和转换规则不变。原始设备的端口可用性,点击信号,播放路径,播放后关闭后续。确认案例未执行。

<a id="保存時選択とaudio-regionの直接再生前提"></a>
### 存储时间选项和音频区域直播前提

固定 5.4.0 的继承Take/Comp 规则“Materialized output, saved flags and atomicity” § 6 和 Production 0.7.0 的 audioRegion、audioTakeGroup51 和 audioComp51 适用。存储时的播放条件适用于普通非穆特区和由activeCompId 指定的 Comp 的实体化输出。Take 候选人和非选项Comp 输出存储,并且不包括在存储时的资产要求中。null 选项代表团体的无声。如果声明和mute 相矛盾,SDK 将不会隐藏地修正。如果您保留解除选项 `activeCompId: null` 以其管理的区域为主。 `mute: true` 以相同的更新确认。如果频道与所有权关系合并,只有穆特不合并,诊断位置是区域 `mute` 指示的。其它在 Visit 中明确的选项将继续适用于该 Visit 的评估时。

例如,当一个未自动播放的候选人区域 C 指定资产 X 时,选择Comp 的输出区域 R 指定资产 Y 时,存储时的直接资产测试将针对 R 的 Y。查看区域所有渠道、audioSource 的用途、宣言框架范围、Manifest 连接。选择的 Portable DSP 的资产将与现有设备分区报告相结合。

6.0 提案分别显示存储时间选项和 Visit/Live 选项、资产可用性以及实际播放。原始插件状态、频道和区域的自动化、替代レンダー的历史检查、资产编码等。识别人、计划、转移规则没有变化,确认例未执行。

<a id="装置状態と保持レンダーの関連付け"></a>
### 装置状态与维护兰德的连接

固定 5.4.0 的 docs/PORTABLE_DSP.md §2·§13 和 docs/COMPLETE_MANUAL.md 的继承生产设备状态规则适用。Production 0.7.0 的 stateAssetId 指的是 pluginState。在选择中记录有效的native设备的宣布状态作为保存时的前提。可携带选项中的 native 状态将被保存,并且不会添加到图表中的资产。它不会自动获得 URI,也不会解释或应用状态。

保留列表的声明,在Pin 留下的生产中的设备、音频资产、区域和可携带的 DSP 图表,以及覆盖的源渠道和安全的半开点区之间相匹配。记录参见的区域中保存时通常的区域或选择Comp输出的ID也显示。例如,当替代区域被转换时,即使替代音频的连接是完整的,但仅保存替代记录不会加入播放对象。

6.0 草案将对设备状态与替代记录的相关性,与选择、执行、音质基础不同。宣布的覆盖和实体化区域的完整响应,覆盖的原信号阻止,Visit/Live选项和插件的运行将延迟。身份证、计划、转移规则没有变化,确认例未执行。

<a id="有限visitの音声comp選択とソースtick区間"></a>
### 有限Visit的音频Comp选择与源点区之间

使用固定 5.4.0 的 docs/COMPLETE_MANUAL.md 中的继承Take/Comp §9.1 和 Core 5.4.0 的performanceVisit,Production 0.7.0 的takeVisitSelection51 。如果有有限Plan/Visit 的准确组的选择,则将保存Comp 优先,而明确的 null 将无声。要求各源区间的交叉单独,不填补非连续区域之间的交叉。候选区不添加再生候选人,只使用选择Comp的实体化输出。

例如,如果Visit 选择 [0,100) 和 [200,300] ,而通常区域则位于 [80,220) ,则对象将是 [80,100) 和 [200,220) 两个。保存时的mute 不编辑,结果将以阅读和专门写作为选项。即使在 Visit 中,Core 笔记被指定为 Silent,则不会排除 Production Audio Region。切断点的样品费德的分数和速度的计算是未来的执行功能范围,并不会在Tick区间的提取时确定。

6.0 草案将区分有限Visit 和自由直播选项。SDK 不启动直播周期随机重量,也不会改变现有格式、规则或转换规则。下面是作者创作的例子,执行观测未取得。

<a id="自由ライブ起動の選択入力"></a>
### 自由直播启动选项输入

固定 5.4.0 的继承Take/Comp §9.2 和 Production 0.7.0 的 takeLiveSelection51、takeLiveCandidate51 跟随。fixed 将保存Comp,手册将选择主机明确表示的Comp或无声。循环的 0 开始启动号码由主持人交付,随机和重量主持人则将同样的提取值交付。Weighted 以 Binary64 序列的累积选出,除重量 0 的候选人外。SDK 没有混数发电机、启动次数存储、启动处理。

例如,如果候选人 A 或 B 的重量为 0 或 2,则选择 B 对范围内提取值。如果没有启动号码或提取值,或者手动Comp 无法找到,则有理由返回保存时选项。不正当的候选人名单和保存旗的矛盾被诊断,不会自行修复。有限Visit的选择保持在传统的不同API中。

6.0 草案将区分选项政策与主机的状态和提取输入。要重复历史选择,将实际决策向有限计划明确。格式识别器、计划、原件没有更改,确认例未执行。

<a id="結合切断境界とregionの元の位相"></a>
### 连接、切断边界和区域的原点

基于固定 5.4.0 的继承手册“Performance Plan re-entry”§24.1–2和Take/Comp §9.1。将 Visit 中的源区连接到声明顺序,显示原始 Tick 和 Visit 中的相对 Tick。接下区域的起点只有在直前区域的源端严格等于后区的起点时才会被定义为连续。不要以相对坐标连接与另一个Visit的边界,也不会将飞往源的跳跃中的Ticks添加到Visit时。

切断的区域也使用从原始区域开始的Tick差异。理想的框架位置是 sourceStartFrame + sourceFrameCount × offsetTicks / durationTicks。例如,如果从960 Tick的位置进入 1920 Tick 和 11025 框的区域,原始源头框是 0 ,则理想位置为 5512.5。SDK 将两端的准确分子和共通分子返回 10 字符串,而不会进行框架旋转。区域内的原始外套也可以使用费德评估,但不返回应用费德的波形。

native 模式要求从 Region 开始积累原来的 tempo 以后查找框位置。该实施仅限于返回原始框窗和区域内的Tick Offset的阶段。速度 积分,费德指数的评估,原窗的枯燥位置,整个计划的时间,自动化后续。识别人、计划、转移规则没有变化,确认案例的执行观测尚未取得。

<a id="nativeモードのソーステンポ積分"></a>
### native 模式的源 tempo 积分

固定 5.4.0 的 Take/Comp § 9.1 的原位相同保存和集成手册中记录的继承生产“性能计划重新输入” § 24.2 的公式。后者还留下旧版本的候选人和批准等待的描述,所以SDK的合理数编算将具体化为6.0草案。核心的PPQ,原源的区分固定BPM,生产的宣言样品率,从原始区域开始后积累区域。飞翔的源Ticks也为位置作出了贡献,并且不添加到Visit内腕表。

兩個SDK 將讀到的binary64 的 BPM 作為正確的分數,並將分子和分子返回約 10 位字符列。例如,如果PPQ 960,120 BPM,48000 Hz,启动框0,从前区域开始960 Tick的位置为24000框。如果宣言窗口有 24000 框,则从此开始的 slice 将是 exhausted-at-entry。如果只有终端界限是枯燥点,则会成为 reaches-window-end,这并不意味着在 half-open 间隔内删除最后一个样本。

如果区域开始时的速度未定义,则不会补充120 BPM等。无效的速度表和样品率不足,约4096位后分准确度上限以不同的状态报告。交叉和速度区之间的处理数量都消耗了呼叫的最高限度。BPM 的字面作为随机精度的 10 倍值重新解释的功能,不包括音频编码、旋转、切割缩短、DSP 和费德应用。现有格式、方案、转换规则未改变,确认例未执行。

<a id="productionオートメーションのソースtick評価"></a>
### 生产自动化的来源Tick评论

在固定 5.4.0 集成手册中包含的继承生产的自动化和“性能计划重新输入”§24.3,Take/Comp 的管理区域规则,Production 0.7.0 的自动化和自动化目标见。第24条 留下旧候选人的笔记。6.0 草案明确规定,在维持每个 Visit 的值的情况下,将所有列都以源点评。

采用与时刻相匹配的点,在点之间指定的步骤/线路,最后点后使用保持。在第一点之前,使用原型定定的静态值。例如,频道gainDb 可以使用静态值,但在可怕的设备参数中,它不会估计 0 或第一个点,并返回未解决的值。区域之外的区域将被排除在对象之外,管理区域的mute 不得用列替换。

列的ID、对象、点顺序和值范围确认的阅读处理,不包括播放的有效/无效合成、预先事件的生成、插件的加载或控制。格式识别符、方案和转换规则保持,确认例未执行。

<a id="指定ソースtickの静的再生前提"></a>
### 指定源Tick的静态再生前提

固定 5.4.0 继承生产自动化和 Take/Comp 保存时选择,并将设备状态与docs/PORTABLE_DSP.md §2 相结合。在任何原源点击,请参阅区域的半开放间隔和保存Comp选项,并从原始自动化中查看区域和频道的mute、设备的enabled/bypass。候选人、非选择的Comp输出在此存储时的观点上不需要资产。即使普通区域静态转动,如果Tick 自动化解除,则直接检查资产。

频道的模块和区域的资产要求分别显示。例如,即使频道是模拟的,followMute:false 的侧链也可能使用该信号。有效的可携带设备在Bipass中保持资产参考,并且不会排除通过Tick启用的设备仅存储时无效的旗帜。在选择的native设备上宣布的状态资产也将重新评估。

此 SDK 报告仅限于单一 Tick 中的存储时间选项的前提。实际处理、路径、单一、侧链信号、源耗尽、Visit/Live选项的合成仍在后续。存储值、识别符、计划和转换规则不会改变。确认案例未执行。

<a id="指定tickの出力センドキー信号"></a>
### 指定Tick的输出、Sand Key信号

固定 5.4.0 集成手册的继承 生产的输出和三侧链规则和参见第 22.3 条的候选人描述。6.0 草案将指定源Tick 的本地条件分为宣言图。通常的输出和有效的发射跟随源频道的mute,而发射者则使用该Tick的自动化。侧链检查设备的有效状态,连接启用,followMute,并不使用来达到音频输出。如果对象是可携带的,请求插槽和端口的解决方案,而不是预测连接出生端口。

例如,在穆特中的频道的输出和传输被阻止。同一频道的关键信号是followMute 假,如果其他地方条件设置,则将留在过渡候选人身上。通往大师的频道通常只需要输出和发音,如果声明有未解决的路径或循环,则不会确定列表。此通行条件不确认源选择、solo/tap 的真实信号或可播放性。

格式识别、图表、保存值和转换规则不变。确认的例子未由作者创作。接下来,我们将描述Solo/SoloSafe和不包含运行时间条件的源选项的界限。

<a id="solosolosafeのソース選択"></a>
### Solo/SoloSafe 的源选项

固定 5.4.0 集成手册中记录的继承生产 §22.1–3 的可携带 0.2 候选人将具体化为 6.0 草案的静态审查。老板的Solo不会开始选择。如果没有其他Solo,选择Track和AudioTrack。如果有其他Solo,选择源自Solo,源自SoloSafe,或有效的正常输出和交付通过Solo巴士到达。巴士的soloSafe 或侧链不添加上流源。选择的图表不适用mute,选择后主路径和关键信号候选人反映了本地mute的规则。

例如,如果自动关闭从轨道A到单一公交车B的单一通道,则A不会有其他选择原因。信号是否实际存在,Core Track的笔记是否有效,主机和插件的状态将被单独评估。即使 followMute 是 false,但没有选择的上流源的侧链也不会提名。如果声明图表不确定,Solo结果也不确定。

现有识别、图表、存储值和转换规则不会改变。确认案例和操作检查未进行。

<a id="visit相対tickとproduction状態の合成"></a>
### Visit 相对 Tick 和 Production 状态合成

固定 5.4.0 的继承Take/Comp §9.1 和集成手册的Production 重新输入 §24.1–3 见。从 Visit 中半开放间隔中识别原始源点,并通过此点重新评估生产自动化和本地路径。Visit 指定的 Comp 将是保存时管理输出mute 的阅读专用上文。候选人区域不被选中,普通区域的mute 遵循原始自动化。原始区域开始标准为1Tick分的位置。

例如,在源(0,100)和Visit(200,300),Visit相对Tick 100将成为源Tick 200。它不承担前区的最终状态,使用源Tick 200的自动化。當您在 Visit 指定中選擇別的Comp 時,保留時被轉換的Comp 出力將以條件為目標,並且不同時要求保留時所選擇的Comp。

此列表将存储时分类和实效mute 结合起来,不会更改存储值。指定的处理上限、资产声明、位置和路径分别显示。真实信号,源源的输入实现,设备运行后续。格式识别符、方案和转换规则保持,确认例未执行。

<a id="有限visitのcore-track入力とproduction素材"></a>
### 有限Visit的Core Track输入和生产资产

固定 5.4.0 Core 5.4.0 performancePlan、visitPart、Track.enabled 继承集成手册的有限Visit、Production source types规则。顯示部分優先於計劃的默认實現,如果Track.enabled 是假的,Score 不會滿足來源输入條件。区分 fixed、open、silent、unspecified,并且不估计可发音的Clip、Note、MIDI事件存在。

生产的轨道频道连接到完全一致的轨道ID,并且没有相应的频道的Core Track也报告。例如,即使 Core Track 被禁用,则不会被认为是同一生产频道的独立 Audio Region 和 Asset 被禁用。频道的Solo选择和主路径将作为Core方面的实现政策和另一个项目返回。

它是专门阅读的列表,保存值、识别符、计划或转换规则不会改变。Clip/Note 的有效性、LimitVisit 中的实际事件、开放的外部实现和发音能力等延迟。确认案例未执行。

<a id="固定visitのnoteゲートとmidi参照"></a>
### 固定Visit的笔记门和MIDI参见

固定 5.4.0 的 Core 5.4.0 跟踪,剪辑,笔记,midiEvent 和集成手册的继承固定Visit 的发音和切断规则见。SDK 会搜索相同的 Visit 中连续源区,包括指定Tick,并在该区域内选择将本地位置添加到 Clip 开始时的发音。门将到原始结束或连续区间的终点。Clip Choice 的应用范围如下。

例如,在Visit 中选择 [0,100], [100,200] 和 [300,400] 的发音 90 和 350 结束的笔记将以 100 重新发音,而不是 200 切断,而不是 300 重新发音。指定Tick 的 MIDI 引用报告了跟踪的有效门。条件的概率不被提取,不会产生外部控制器的初始状态或与Tick事件顺序。格式标识符、图表或保存值未改变。确认案例未执行。

<a id="core-midi-takecompの固定visit選択"></a>
### Core MIDI Take/Comp 的固定Visit 选择

固定 5.4.0 `schema/ostf-5.4.0.schema.json` 是的 `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` 和,`docs/COMPLETE_MANUAL.md` 继承Take/Comp 适用第 6 条、第 9.1 条。在固定跟踪中,优先选择与实际交叉的Plan/Visit不同。忽视时使用保存时选项,明确的null是组无声。例如,当保存时Visit 选择 B 对 Comp A 时,B 的实体化 Clip 会被视为。排除候选人剪辑,保存旗帜。输出和Comp地图的音乐相同性需要单独验证。格式、格式或转换规则不会有任何变化。

<a id="core-midi-compマップの区間と参照"></a>
### 查看 Core MIDI Comp 地图的区域

5.4.0 `schema/ostf-5.4.0.schema.json` 是的 `midiCompRegion51` 并遵循集成手册的继承Take/Comp §5。在固定跟踪视图中,可以检查保存顺序的正面半开放间隔是否会将整个组分裂或分裂。源区列入指定Take的候选Clip,而Silence区不包含Take或Clip的参考。例如,在 [0,200] 的群体中,可以对候选人范围 [20,100) 进行无声录制 [0,20) 和 [100,200] 。SDK 执行未验证的操作。保存形式和转移规则不会改变。

继承Take/Comp §6、§7 和 5.4.0 方案 `takeNoteLink51` 基于,`noteLinks` 解決兩端的同一群的候選人和對象Comp的出口。一对多和多对一的允许,并诊断相同组的重复。對於無聲的 [100,200] 只接近 [80,100] 的門,而 [80,101) 交叉。有效和发音率不为零的输出笔记的存储门,并在应用Visit切割之前确定。MIDI 事件、语音无声界限、Comp 生成结果的整体一致性仍在考虑。保存形式和转移规则保持。实施未经验证的操作。

接下来的项目将固定Visit的MIDI诊断存储在MIDI Bus和频道上,分别记录路径解决方案和外部设备的初始状态。

<a id="固定visitでのclip-choice適用範囲"></a>
### 固定Visit的Clip Choice应用范围

继承Core §67、§77 和 5.4.0 方案 `clipChoices`、`clipChoiceGroup`、`clipCandidate` 基于。属于 current 的单一组的 Clip 将被列入选项候选人中,并在保存时有效的情况下将被视为视图。明确的null 排除所有会员。Take Group 的独家属性也被检查。

继承Core §77 指的是,其中一个是两个组参考相同的Clip选择该Clip,而另一个则没有确定合成的情况为null。SDK 报告了多个组共享的 Clip 和非当前组相关的固定跟踪不响应。保持保存值、计划和转换规则。确认案例未执行。

<a id="外部midi初期状態の照会方針案"></a>
### 外部MIDI初始状态照明政策草案

固定 5.4.0 `docs/COMPLETE_MANUAL.md` 关于固定Visit的规则和同一手册描述 `examples/17-fixed-note-source-cut.ostf` 以解释的例子为基础。如果连续连接中未重新发送已选择的控制器,并且在切断之前所需的CC、Program、Bend状态未解决,则明确诊断。例如,忽略的漏洞。 `ctrl-omitted-gap` 没有重新发送,并在下一个区域的入口记录。 `program-on-source-entry` 只选择一次。SDK 诊断与记录Tick 保存的事件不同,不包括设备设置或补充状态的处理。在两项SDK的实施中,在现行连续区域开始之前的有效剪辑上的笔记无参考的CC、Program Change、Pitch Bend 将列为表明未解决的可能性的基础。在连续连接中,区间的入口不更新。将频道排除为零。路径依赖状态的必要性,入口上写,实机的状态将被判定为不适用。判决仅限于SDK的阅读结果,并不会对计划和转移规则进行任何变化。实施未经验证的操作。

<a id="外部midi診断の論理経路"></a>
### 外部MIDI诊断的逻辑路径

5.4.0 `schema/ostf-5.4.0.schema.json` 是的 `midi`、`midiBus`、`trackMidi` 和统一手册的继承Core §82-84 和 §96 适用。警告列出跟踪的巴士参考ID和文件上的解决状态。保持在事件中显示的频道,如果在单频道Track中忽略了事件指定,则Track侧将成为有效值。如果命名不行,则保留解决方案。多频道的MPE没有从忽视中估计频道。保存形式和转移规则没有改变,实施操作未验证。

在入口事件照明中,继承Core §86、§92 和 5.4.0 计划 `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` 沿着,在当前连续区间的入口中的笔记 无参考的对象事件, 巴士和频道的每个组 `order` 检查钥匙。忽视时的密钥是1 ,CC 0的忽视和Program Change的明确值1与同一组相冲突。单独报告冲突和未解决路径。unique-key 表示在视觉对象中的统一意义。包括所有事件在内的线路顺序以及在入口中设置了哪些设备状态的决定将是未来对象。形式和转移规则没有变化,实施操作未验证。

<a id="入口に明示されたmidi値"></a>
### 在入口中显示的 MIDI 值

5.4.0 模式中的 `controlChangeEvent.value`、`programChangeEvent.program`、`pitchBendEvent.value14` 使用保存值。对于已解决的公交车频道,将输入笔记无参考事件分为每个参数,并报告以最大顺序密钥写的值。如果最多键输入多个,则值未解决。例如,如果只记录CC7则不会补充CC11的初始值。各个参数列表中,报告了 Program Change 的存储号码。设备的实质状况将是未来对象。保存形式和转移规则保持。实施未经验证的操作。

<a id="入口のbank-selectとprogram-change"></a>
### 输入银行选择和程序更改

基于继承Core §86、§92的相同入口Tick、解决的Bus和频道,分别连接最新的CC 0、32与程序变更较小的顺序密钥。如果上方和下方的两者都被明确 `explicit`如果有缺点 `missing-bank` 要做。如果 Program Change 和 Bank 字符串顺序相同,最新相同的银行项目按顺序重复,或者多个 Program Change 顺序相同 `ambiguous-order` 要做。例如,顺序 1 的 CC 0 ,顺序 2 的 CC 32 ,顺序 3 的 Program Change 可匹配。顺序 3 之后的 CC 不适用于该程序变更。其他Tick的银行值、端口、设备的运作不估计。形式和转移规则保持,实施操作未验证。

<a id="core-midi-takecompのclip重複"></a>
### Core MIDI Take/Comp 的 Clip 重复

固定 5.4.0 的继承Take/Comp §3、§4、§6 适用。固定跟踪中的同一Take中的候选人Clip、同一Comp中的输出Clip、同一Track中的Take Group中,每个人都会诊断半开放间隔的重复。同一Track的Clip不属于组,也不能与组范围交叉。例如, [0,100) 和 [100,200] 只是因为相容而被允许。[0,100) 和 [99,200) 是相同的Take 重复,但如果另有Take 可以作为候选人保持。排序仅适用于检查区域,保存顺序、计划和转移规则保持。实施未经验证的操作。

<a id="core-midi-take-groupのsectionアンカーと親take"></a>
### Core MIDI Take Group 的 Section 安卡和父母 Take

固定 5.4.0 `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` 继承Take/Comp 按照第 3 条、第 4 条。指定的部分必须在文件中一致解决,源Tick的半开放间隔必须与组交叉。例如,群体 [80,120) 与 部分 [0,100] 交叉,但仅与 [120,200] 相匹配。父母Take在同一组中解决,并诊断自己为父母的参考和通过多个Take的循环。会计结果有限的变化,保存形式和转移规则保持。实施未经验证的操作。

<a id="保存済みcore-midi-visit上書きの参照整合性"></a>
### 保存的Core MIDI Visit上写的参考完整性

5.4.0 `takeVisitSelection51` 并继承Take/Comp § 9.1 适用。在固定跟踪组中存储的每个字符上,请检查有限Plan/Visit组的重复、参考点和组内Comp的解决以及实际源区之间的交叉点。例如,选择 [0,100) 和 [200,300] 的Visit 不会与群体 [100,200) 交叉。明确的 null 是有效的无声指定。在其他Visit中保存的上文也将被检查,但仅适用于查看结果的指定组。保存形式和转移规则保持。实施未经验证的操作。

<a id="保存済みproduction-audio-visit上書きの参照整合性"></a>
### 保存 保存的Production Audio Visit上写的参考整合性

固定 5.4.0 `schema/ostf-production-session-0.7.schema.json` 是的 `audioTakeGroup51`、`takeVisitSelection51` 并继承Take/Comp § 9.1 适用。在核心MIDI和Production Audio上,有限Plan/Visit,组一致性,实际源区之间的交叉测试共享。Audio Comp ID 在所属组内单一解决。其次Visit的上文包括在测试对象中,音频幻灯片只反映了指定的组。例如,如果Visit 只选择 [0,100] 和 [200,300] 参见组(100,200),则会出现交叉错误。形式和转移规则保持,实施操作未验证。

<a id="production-audio-take-groupのsectionアンカーと親take"></a>
### Production Audio Take Group的Section 安卡和父母Take

固定 5.4.0 的生产 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` 继承Take/Comp §3、§4 适用。与Core MIDI共享部分安卡的一致解决方案和半开放间隔交叉,同一组内的父母参考和循环测试。例如, [100,200] 的 Audio Take Group 和 [200,220) 的 Section 没有交叉。保持音频资产或原件不变,保持形式和转换规则。实施未经验证的操作。

<a id="production-audio-comp編集マップの区間と参照"></a>
### 查看 Production Audio Comp 编辑地图的区域

固定 5.4.0 的生产 0.7 `audioComp51`、`audioCompRegion51` 继承Take/Comp 按照第 5 条第 6 条。在 Audio Visit 视图中,保存的编辑地图,包括非选项Comp,将组分为顺序,并检查源区是否属于指定Take 的候选区域。沉默区没有候选人参考,如果整个区域无声,输出和转换将是空的。例如,对候选人(120、180)的选择(120、181)是无限的。保存形式和转移规则保持,实施操作未验证。

<a id="production-audio-compトランジション窓"></a>
### Production Audio Comp 转换窗口

固定 5.4.0 的生产 0.7 `takeTransition51` 继承Take/Comp §8 遵守。转换窗口必须密切包装与不同候选人交换的连接点,并在附近的选择区之间的范围和两个候选人的保存源Tick范围。连续选出相同候选人区域,在投票时将集合。窗户互相重复,无声旋转的窗户`regions` 在我 `equalPower`・`customRendered` 要诊断。例如,如果在窗口 [150、160] 的开端放置Tick 150,则会出现错误。原始、计划和转会规则保持。实施未经验证的操作。

<a id="production-audio-compの線形出力フェード"></a>
### Production Audio Comp 的线形输出效应

固定 5.4.0 的Production 0.7 的RegionFeed 定义和继承Take/Comp §8 遵循。`regions` 在输出中,实体化区域的重复与宣布的线形窗相匹配一对一,并检查先前区域的费德外和后区的费德因与窗主相匹配。例如,在窗口 [140,160) 中,双侧将为20 Tick。`rendered` 它不适用同样的测试,也不会重新应用保存的费德。保存形式和转移规则保持,实施操作未验证。

<a id="production-audio-comp構成regionのフレーム範囲とフェード総長"></a>
### Production Audio Comp 配置区域框架范围和费德总干事

固定 5.4.0 的Production 0.7 区域、audioSource 的定义和继承符合 Take/Comp § 8。候选人和全方位(`rendered` 包括) 关于保存Tick 范围在组内,费德总额在区域内,积极的资产框范围宣布 `frameCount` 要检查它是否在里面。例如,48000框的 [47000,48000] 是有效的,而 [47000,48001) 是外界的。这是一个声明的数据测试,不会伴随着音频的编码或存储值的变化。形式和转移规则保持。实施未经验证的操作。

<a id="production-audio-compクロップ位相の照会"></a>
### Production Audio Comp 拍摄

继承Take/Comp §8 基于,没有转让 `regions` 出力在单一候选人选择时相匹配。`fit` 比较开始框和率的整体比例,`native` 根据源率的积分,开始位置与资产枯竭考虑到结束位置进行比较。例如,答应候选人将1000个框架分配给 [0,100] 的 [20,60] `fit` 出力是200、长度为400。差异将作为诊断结果返回,并且不将所有被允许的圆形均视为无效。`rendered` 波形和多候选人的出力等值将不受判断。保存形式和转移规则保持。实施未经验证的操作。

<a id="クロップのゲインと端数フレームの開示"></a>
### 克罗普的基因和终数框的揭示

固定 5.4.0 的 生产 0.7 区域 `gainDb` 根據Take/Comp §8的基礎,可識別單位候選人的克羅普將保存基因與位相對比。理想的框界限,如果可以计算,将分子和分子以字符列返回。例如,100个框架。 [被分配为 0.3 的 `fit` 候选人 [1.2) 应对 100/3 至 200/3 框架。保存方所采用的圆形方式和兰德结果是本照明的对象之外。在 Windows 中,两种语言的分布CLI提供了相同的固定版本和候选版本包,并确认了存储区的诊断位置、理想区、基因和费德一致性。(诊断例子)](../../examples/sdk/validator-diagnostics.ja.md#音声compの端数フレームを確認する)

<a id="クロップのregionローカルフェード包絡"></a>
### 克罗普的区域地点福特包装

固定 5.4.0 的Production 0.7 的RegionFeed 规则和继承Take/Comp §8 遵守。在没有转换的单个候选人的输出范围内,源Tick 检查原始线形宽灯是否完全包含或完全排除。要保持的灯长与保存费德进行比较,如果只包含部分,则将区域端标准的费德报告为不可表达。例如,如果 [0,100) 的候选人有 20 Tick 的费丁,则 [0,40] 可以保持灯光,而 [10,40] 则从灯光中开始。基因和位置将作为不同的点保持。保存形式和转移规则没有改变,实施操作未验证。

<a id="production-audio-takeの区間所有"></a>
### Production Audio Take 區域所有

固定 5.4.0 的生产 0.7 `audioTake51`、`audioTakeGroup51` 继承Take/Comp §3、§4 适用。在同一Take中诊断候选人区域,在同一频道中的Audio Take Group,在同一频道中的未属区域和组中半开放间隔的重复。未属区在穆特状态下也受所有范围的检查。候选人(100、130)和(130,160)被允许作为邻居,并允许其他Take的候选人的重复。保存顺序、计划和转换规则保持。实施未经验证的操作。

<a id="take-groupのlive選択と履歴"></a>
### Take Group 的现场选择与历史

固定 5.4.0 Core 生产 0.7 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` 继承Take/Comp 按照第 9.2 条第 12 条。Live 政策候选人将无重复参见同一组的现行Comp。重量的每重都是不负的,至少一个是正确的。历史的序列在安全整数范围的非负值上大幅增加,可保持已删除的Comp ID。分享 Core 和 Audio 的有限Visit 和 Audio 的 Live 视频的测试。有限Visit 的选择是基于保存时的Comp和Visit上写的。保存形式和转移规则保持,实施操作未验证。

<a id="take-groupの識別子所有者保存時選択"></a>
### Take Group 的 ID、所有者、保存时间选择

固定 5.4.0 的继承Take/Comp 按照 § 4 、§ 5。Take Group ID 在 Core MIDI 和 Production Audio 的各个系统中均为一致。`activeCompId` 指同一组的Comp或明确的null。核心的Visit视图 `open` 是的 `silent` 属于Track的组也检查身份证、所有者和保存时选项。在生产中,保留现有存储时的选择诊断,所有频道不存在,或者种类不存在。 `track`・`audioTrack` 诊断其他群体。例如,即使出口空,公交车也不能成为所有者。形式和转移规则保持。实施未经验证的操作。

<a id="core-take-group識別子のvalidator照会"></a>
### Core Take Group ID 的 Validator 图

固定 5.4.0 的继承Take/Comp 符合 § 4 、§ 5 并提供 Core 的Take Group ID、所有者Track、集体内Comp ID、保存时Comp 的参考作为独立的参考。诊断将返回输入文件中的JSON Pointer。例如,如果第二组存储时无法解决Comp `/takeGroups/1/activeCompId` 我要展示。同样的测试在有限Visit照会中共享。结构故障和工作上限的超越是SDK错误,诊断的空序列仅限于测试范围的结果。形式和转移规则保持。实施未经验证的操作。

<a id="production-audio保存時選択のパッケージvalidator"></a>
### Production Audio 保存时选择的包 Validator

根据固定 5.4.0 的Production 0.7 和继承Take/Comp § 4–6 的存储时间选择的诊断,可从包 Validator 获得。所有频道、存储时间Comp、候选人和出口区域参考的现有诊断中将Manifest会员护照和输入文件的JSON Pointer插入。例如,在未解决的存储时选择前一组 `/audioTakeGroups/0/activeCompId` 我要展示。生产文件的缺席明确,区分结构不正确的SDK错误和意义诊断。保存形式和转移规则保持。实施未经验证的操作。

<a id="production-audioの保存済みvisit上書き診断"></a>
### Production Audio 已保存Visit上写诊断

固定 5.4.0 `takeVisitSelection51` 基于Take/Comp § 9.1 的继承。兩個 SDK 包 Validator 會診斷存储的上文組的重複、有限Plan/Visit 不解決、源選錯誤、與團體不交叉、Comp 不解決。例如,如果Visit 同时指定范围和 Section 列表 `invalid-visit-source` 显示生产方面的参考位置。分享重生照会和区域和参考检查。如果超越工作限制,则返回SDK错误。形式和转移规则保持,实施操作未验证。

<a id="live選択ポリシーと履歴のvalidator診断"></a>
### Live 選擇政策與歷史 Validator 診斷

固定 5.4.0 `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` 根据Take/Comp §9.2、§12的继承,Core Validator和Production包Validator将以现有候选人、重量和历史顺序问题的输入位置返回。例如,如果第二名候选人重新指定相同的Comp `liveSelection/candidates/1/compId` 重复报告。您可以保存已删除的Comp ID。分享播放和测试,Validator不会执行实际的现场选择。形式和转移规则保持,实施操作未验证。

<a id="sectionアンカーと親takeのvalidator診断"></a>
### Section 安卡和父母Take Validator 诊断

按 5.4.0 继承的 Take/Comp 第 3、4 节，Core 和 Production 验证器报告无法解析或不唯一的 Section 锚点、无效或不相交的区间、重复的 Take ID，以及父 Take 引用断裂或成环。循环按存储顺序遍历，JSON Pointer 指向闭合循环的引用。例如 A→B→A 从 A 开始，在 B 处闭环，对应 `parentTakeId` 我要展示。在生产中,Manifest会员护照也返回。分享再生照和测试,保持形式和转移规则。实施未经验证的操作。

<a id="take-groupと候補素材の区間validator診断"></a>
### Take Group 和候选资产的区域Validator 诊断

根据固定 5.4.0 的继承Take/Comp §3、§4 报告群体区间的欺诈、同一所有者群体重复、同一Take内候选人重复、候选人参考缺乏、群体范围之外、群体和未属资产重复。在 Core 和 Production 中使用相同区域测试。例如,同一Take 的 [0,100) 和 [99,200) 是重复的,但 [0,100) 和 [100,200) 是允许作为邻居。候选人的问题是参考项目,未属资产的重复显示资产本身的JSON Pointer。保存顺序、形式和转换规则保持。实施未经验证的操作。

<a id="comp編集マップのvalidator診断"></a>
### Comp 编辑地图的 Validator 诊断

固定 5.4.0 `midiCompRegion51`生產率 0.7 `audioCompRegion51` 继承Take/Comp § 5 遵守。Core 和 Production 的 Validator 报告存储顺序区域分裂中产生的差距、重复和范围之外的差距。在源区内,将候选人限制为指定Take,并检查该资产区内是否相匹配。安静区的参照也被诊断出来。例如 [0,80) 和 [90,200] 之间的差距是后续区域之间的差距。 `/startTick` 向我展示。保存形式和转移规则保持。实施未经验证的操作。

<a id="comp実体化済み出力のvalidator診断"></a>
### Comp 实体化出力 Validator 诊断

固定 5.4.0 的继承Take/Comp 按照 § 4 、§ 6。SDK 的 Core 和 Production Validator 都报告了Comp 的输出缺陷,包括源,全无音的Comp 的输出或相关信息,输出区域和区域的属性和区域,管理对象的重复使用,保存旗帜的矛盾。同一Comp的MIDI输出Clip相互重复检查。例如,在源区的Comp的空输出列表显示在其列表中的JSON Pointer。通过音频转换允许的输出重复将不受此区域重复测试的约束。保存形式和转移规则保持。实施未经验证的操作。

<a id="core-midi-compのnoteリンクと無音のvalidator診断"></a>
### Core MIDI Comp的笔记链接和无声的Validator诊断

固定 5.4.0 `takeNoteLink51` 继承Take/Comp 按照第 6 条第 7 条。在 Core Validator 中,候选人和输出的笔记集的链接两端的参考结束,同一组的重复,与候选人相冲突的输出笔记 ID 以输入位置报告。允许一对多和多对一。对无声(100、200)有效,发音概率为零的输出门(80,101)将返回输出剪辑中的笔记位置的诊断。终点100是允许作为邻居。形式和转移规则保持。实施未经验证的操作。

<a id="audio-compトランジションと出力フェードのvalidator診断"></a>
### Audio Comp 转换和输出费的 Validator 诊断

固定 5.4.0 的生产 0.7 `takeTransition51` 根据Take/Comp §8的继承,在Audio Visit和包Validator共享窗口、连接点、候选范围、输出模式、实体化输出重复和费德测试。在每个Comp中报告文件通道和目标窗口或输出参考的JSON Pointer的第一个不一致。如果编辑地图或资产描述的错误没有进行检查,则显示Comp的位置。例如,如果窗主20对保存费德19,则在宣言窗中 `transition-fade-mismatch` 返回。形式和转移规则保持。实施未经验证的操作。

<a id="audio-comp構成regionのメタデータ診断"></a>
### Audio Comp 配置区域的甲状数据诊断

固定 5.4.0 的Production 0.7 Region·audioSource 和继承Take/Comp §8 遵循,检查候选人和输出的费德长、总长、参考资产、框架开始位置和长度。包Validator 将首先检测到的问题显示在该区域的相关字段。假如资产的声明框数是虚假的 `/assets/{index}/frameCount` 显示并阻止相同地点的重复报告。例如,区域长60 Tick对FedIn20 Out41 `fadeOutTicks` 将总经理的诊断返回。测试使用存储的数据。形式和转移规则保持,实施操作未验证。

<a id="audio-compクロップ照合のvalidator診断"></a>
### 音频计算机的验证诊断

基于固定 5.4.0 继承Take/Comp §8 的有限的折叠,从 SDK 包 Validator 使用。单个候选人应对无转变的区域输出,将其与区域的JSON Pointer连接到位置、保存基因、保存费德差异、部分费德无法表达的输出。诊断将附上原始接收结果。例如,如果基因从 -3 dB 转换为 -2 dB,则输出 `gainDb` 我要展示。端数框的分区差不算将保存值关闭,返回比较结果。未解決的狀況不報告為差異,保留形式和轉移規則。实施未经验证的操作。

<a id="coreの保存済みvisit上書きvalidator診断"></a>
### 核心保存的Visit上写Validator诊断

固定 5.4.0 `takeVisitSelection51` 继承Take/Comp 遵循第 9.1 条。在核心单元的Validator,检查上面的组重复,有限计划和Visit参考,实际源区与组交叉,参见本地Comp。在 Production Validator 和播放照中使用相同的参考和区域解决方案。如果计划无法解决 `performancePlanId`如果在现有计划中无法解决Visit `visitId` 我要展示。形式和转移规则保持。实施未经验证的操作。

<a id="core-clip-choiceのvalidator診断"></a>
### Core Clip Choice 的 Validator 诊断

固定 5.4.0 `clipChoices`、`clipChoiceGroup`、`clipCandidate` 和继承Core §67、§77、继承Take/Comp §4 参见。在独立的核心验证器,重复ID,当前的候选人和Clip参考缺乏,模糊的Clip ID,检查与Take Group的所有权竞争。如果同一组中的不同候选人共享Clip,则允许。如果不同组参见了相同的剪辑,则将输入位置显示为组合不确定的状态。Stale Unverified 的参照关闭。保存形式和转移规则保持。实施未经验证的操作。

<a id="clip-choice依存参照のvalidator診断"></a>
### Clip Choice 依赖参考 Validator 诊断

固定 5.4.0 `dependencies`、`ref`、`clipChoices` 基于Core §67的继承。兩個SDK的依賴斯科普,描述形式,`type` 和 `id` 检查组的重复。目前的对象依赖将对Section、Track、Clip、Note、MIDI Bus 事件、Track Direction、Plan、Visit 和 Clip Choice 的群体候选人进行参考和多重解决方案报告。不可解决的类型与未解决的区别。stale·unverified 保留了描述,不要求参考点存在。诊断不包括返回输入的JSON Pointer,并估计依赖的清晰度,并改变状态的处理。实施未经验证的操作。

<a id="clip-choiceのハーモニー歌詞依存参照"></a>
### Clip Choice 的 Harmony Lyrics 依赖 参见

固定 5.4.0 `ref`、`harmony`、`timeline`、`lyrics` 基于定义。根据 current 的依赖参考,代码和规模、调节变更、文本、句子、单元和顺序语音以指定类型的保存ID解决。例如 `type:"lyricUnit"` 是的 `lyrics.units` 请参见 ID 的同名 lyrics 句子 不会提前。缺陷、多重解决、不受回应的类型继续区分。保存形式和转移规则保持,实施操作未验证。

<a id="clip-choiceの素材音源識別情報への依存参照"></a>
### Clip Choice 的资产、音源、识别信息依赖

固定 5.4.0 Core `ref` 与列表和存储点相结合,添加了资产、Sound Slot、Drum Kit、贡献者、信用、风格、模式、别标题、角色定义、语音图书馆、生成、历史和集合互动。在独立的Core Validator中,所有固定方案都与当前依赖 `ref.type` 以指定类型的保存ID查看。例如 `credit` 是的 `song.credits`、`contributor` 是路线。 `contributors` 要看见。没有URI的收获和清晰度的估计。形式和转移规则保持。实施未经验证的操作。

<a id="固定visitでのclip-choice依存診断"></a>
### 固定Visit的Clip Choice依赖诊断

Core Validator 和固定Visit 照明的固定 5.4.0 `dependencies`・`ref` 分享测试。Clip Choice 的依赖率最高。 `clipChoices` 要属于整体,如果依赖有矛盾,候选人将与Clip的固定跟踪报告为不响应。例如 `current` 当指的是不存在依赖的资产时,返回依赖参考的位置,并未确定相关的跟踪门或事件。保持与不相关的固定跟踪和独立的Production Audio视图。保存形式和转移规则不会改变。实施未经验证的操作。

<a id="独立coreの曲名限定編集m2"></a>
## 独立核心曲名限制编辑(M2)

固定 5.4.0 `schema/ostf-5.4.0.schema.json` 遵循,独立的核心 `/song/title` 只要改变。如果原始 SHA-256 和 字符长符合呼叫时的预期值,则将返回只取代所涉及的 JSON 字符串 字符串的字符列。例如 `extensions` 值、标签、其他标题和同一字母的不同字段将保持原始状态。如果指定相同的曲名,则将返回原始字符串。没有上写原始数据,保持形式识别和转换规则。兩個SDK的實施是未經檢查的運作。

<a id="独立core曲名編集のプレビュー"></a>
### 獨立韓國曲名編輯的預觀

使用相同的字节生成处理,在两个SDK中编辑曲名,返回原始和结果的SHA-256和字节长、更改后字符串和更改的JSON Pointer。如果曲名是相同的,则两个标识符均等,变点列表将空白。预览不会改变原件,适用时将原件识别符重新匹配。例如,如果在预览后只改变了原始空白,则编辑要求 `SDK.STALE_ARTIFACT` 要做。斯基玛转型规则保持。实施未经验证的操作。

<a id="ostfp曲名編集の影響プレビュー"></a>
### OSTFP 曲名编辑的影响预览

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 根据第1条第2款。由曲名更改影响的Manifest的ScoreDigest,原始文档的Score参考,Manifest的文档Digest和Production的固定参考列出与文档通道和JSON Pointer。预览将返回包标识符和Score编辑前后标识符。包含历史的文件、不透明的文件和任何Manifest meta 数据都将被列入确认对象,不得被替换。形式和转移规则保持。实施未经验证的操作。

<a id="最小ostfpの曲名限定出力"></a>
### 最小OSTFP的曲名限制输出

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 基于第1条。3 個成員的OSTFP 沒有相關文件、資產、資產結合和不透明的Manifest 數據,並與原始包 SHA-256 相結合。得分的 `/song/title` 和Manifest。 `/score/sha256` 更新值的代币,保持其他文档字符和原始Score路径。宣言的独立表达名称保持。出力从头开始。 `mimetype`、`manifest.json`按分数顺序的无压缩ZIP32,记录每个成员的CRC-32和尺寸在当地头和中央目录。同一曲名称的指定将返回原始工作。形式和转移规则保持。实施未经验证的操作。

<a id="ローカル素材付きostfpの曲名限定出力"></a>
### 与本地资产的OSTFP曲名限制输出

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 遵循第1、第3条。对于没有相关文件和外部资产,并且没有不透明的Manifest meta 数据的OSTFP,将原始识别符合并并并更新Score和Manifest的Score数字。输出是无压缩的ZIP32,前面 `mimetype`、`manifest.json`随后,在Manifest列表顺序中,将本地资产存储在同一行和字符串中。Asset 迪吉斯特 明示链接 外部应解决的原始信息不添加手。保持最低OSTFP专用API限制。形式和转移规则保持,实施操作未验证。

<a id="productionのみを持つostfpの曲名再結合"></a>
### 仅生产的OSTFP曲名重新连接

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 根据第2条,如果唯一相关文件是Production 0.7,更新了SHA-256的Score的Production `/score/sha256` 和Manifest。 `/score/sha256` 反映在,更新后生产的SHA-256的Manifest `/documents/0/sha256` 反射的。每份文件只取代所需的托克,并保持本地资产和连接。Audio Model 的列表信息独立 `scoreSha256` 由于有固定引用,主机扩展也无法确认意义,所以这些有Production是预览的确认对象,拒绝改变输出。形式和转移规则保持,实施操作未验证。

接下来的项目将探讨Expression和Portable DSP固定的Score Production的连接,以及通过曲名更改安全重新连接的范围。

<a id="曲名編集時のネイティブ文書参照"></a>
### 阅读编辑时的原创文档

固定 5.4.0 `docs/PACKAGE_AND_MIGRATION.md` 根据第 2 条和Expression 1.0 和 Portable DSP 1.0 的规格,在明确的曲名编辑中,Score 新 SHA-256 每个相应的文件 `/score/sha256` 反射的。生产的新SHA-256是Expression和DSP保持的现有。 `/productionSha256` 反映在,最后更新Manifest的每份文档日志。例如,即使在Manifest中,DSP 被宣布在 Production 之前,但 DSP 的固定参考则指的是更新后的 Production 字符串。

此实施范围适用于现有 5.4 包,不包含图表变更或版本转换。可能有其他依赖性,如扩展、历史、产生的报告、替代列表或音频模型等的输入需要在更改时确认。兩個SDK的實施未被檢查。预览和输出共享相同的文档更新处理。预览显示每个参考指定的会员的更新后SHA-256 ,如果需要确认,则将忽略更新后值。如果没有确认的变更,预览将以相同的计算方式进行保存处理,报告无压缩ZIP32的输出比特数量和成员数量和部署量限制的过度。

<a id="coreの副題を置換する限定編集"></a>
### 取代核心副主题的有限编辑

5.4.0 schema/ostf-5.4.0.schema.json 的 #/$defs/song/properties/subtitle 将原文的副标题定义为任何字符串。如果要更换现有字符串,则将原始SHA-256与字符长相匹配,仅更新相关的JSON字符串代币。如果值相同,则返回原件。例如,如果副标题是“春”,则可以用“初春”替换。预览需要从相同的字符串进行更换后更新SHA-256和字符长。相同值的情况下,返回原始标识符,变点将空白。即使在 OSTFP 中更换现有副标题,也可以根据固定 5.4.0 的 docs/PACKAGE_AND_MIGRATION.md §2 在曲名编辑的同等限制下更新Score、同包文档和Manifest的直播。OSTFP的副标题预览也列出受曲名预览相同程序影响的参考和确认对象。未经确认的变更将报告更新后输出和无压缩ZIP32的输出容量。相同值的情况下,参考和确认物品列表将空白,ZIP32的输出容量不会报告。在独立核心中,将原文合并,如果没有副标题,则在曲名值后立即插入副标题的成员。如果有副标题,将以明确的删除与该会员附近的1个<unk>取消。空字列也保持为有效的副标题。这些操作保持了 5.4.0 的随机字符串的定义。在独立核心中,在添加和删除的预览中计算出力识别器,并以null表示属性缺席。使用 OSTFP 存储和添加或删除相同的处理,从更改后Score 更新同包文件和Manifest 参考。OSTFP 的添加和删除预览也报告了改进后副标题和分数识别器,影响的参考,确认对象和未确认的更新后SHA-256和ZIP32的输出容量。空字列的副标题和项目缺席区分。现有版本或版本不会改变。兩個SDK的實施未被檢查。

<a id="liteからcoreへの展開"></a>
### 從小到核心的發展

按照固定 5.4.0 的 docs/OSTF_LITE.md §§3–8 和 schema/ostf-lite-1.0.schema.json,将 Lite 1.0.0 的逻辑值扩展到新的 Core 5.4.0 文档中。PPQ 是 960。例如,如果 3/4 的 2 bar 是 5760 Tick,而 1/3 四分之一的笔记将转换为 320 Tick。null 字符串不会产生代码事件。原版、规定的默认值和生成ID保持。SDK 的输出事件的最高限度是实施资源的限制,格式的限制没有添加。在字符输入中保持原始,拒绝输入 JSON 重复密钥和时间值与 0.25 四分之一笔记符符相匹配。例如,在阅读时,0.2500000000001 的值不会修复到0.25。BPM 不需要此标志。如果您明确要求核心的比特输出,则适用 I/O 每个顶限,并要求从实际的元比特列和输出比特列中 SHA-256 和比特长。5.4.0 docs/OSTF_LITE.md §§1·10 规定的,在叙利亚雷泽之间不需要 JSON 标签的一致性或共用性。按照固定 5.4.0 的 docs/OSTF_LITE.md §9 要求从独立核心的逻辑值中最短的代码模式和标准时间表。重新部署后,除了 JSON 对象的属性顺序外,将整个文件进行比较,如果因 ID、忽略、排序等差异而失去信息,则拒绝。独立核心的字符转换将返回输入和输出的真实字符串的标识符。等值十级表格(如12010和120.1等)被接受,并拒绝输入将十级值转换为旋转到浮动小点。在结构上的拒绝中,SDK 会收集最多 64 个可独立判断的结构上的不一致,并返回原因和原来的 JSON 指标。如果发现了额外的不一致性,则设置truncated。如果不能创建重新部署候选人,因为早期拒绝,就不能列出全部损失的名单。如果需要重新部署的成员不在原件中,则指的是父母对象。例如,如果笔记 ID 已更改,则报告 /tracks/0/clips/0/notes/0/id。这种诊断与 5.4.0 §10 的全部损失列表的转换报告不同,OSTFP 基于固定 5.4.0 docs/OSTF_LITE.md §9 没有相同包装文件、资产、链接、 meta 数据、扩展,并且仅限于Manifest 的曲名符合Score。5.4.0 没有必需的 ProjectId 的默认值,因此 SDK 明确符合已确定呼叫方仅用于拉珀的 ID。OSTFP 将原始 ID 作为转换元返回。兩個SDK的實施未被檢查。

<a id="lite変換の実装レポート"></a>
### 微小的转换实施报告

按照固定 5.4.0 的 docs/OSTF_LITE.md §10 和 schema/ostf-lite-1.0.schema.json 的 ConversionReport,如果严格的扩展和逆转成功,则记录指定的 URI 和实行字符串的 SHA-256 字符长。JSON 是 application/json,OSTFP 是 application/vnd.ostf-project+zip。completed 表示输出字符串的产生时刻。无法访问 URI。拒绝报告未实施。

根据固定 5.4.0 docs/OSTF_LITE.md §10 的严格逆转的结构性拒绝,确认原来的结果,并在规定的损失代码中描述发现的不一致。例如,Manifest 的同包文件是 unsupported-companion,而更改的 note ID 则是 identity-change。拒绝报告没有输入点,可以检查的范围在细节中写下。分析错误或资源上限的失败将以传统的SDK错误返回。

在Lite的严格逆转中,我们收集了在OSTFP测试中打开的相同档案的Manifest和Score的独立结构性拒绝。每个项目的文档通道和JSON Pointer都指出了原件。如果创建的Lite候选人无法通过结构测试,则不使用候选人的位置作为原来的位置,并指示得分的路径。即使不能分析得分,也保留了已经获得的Manifest拒绝理由。

候选人生成时的速度、时间签名、部分长度、代码开始位置、笔记门等,应在核心原始位置报告。例如,超越Section的笔记是指 /tracks/0/clips/0/notes/0/duration 以回应timing-not-representable。5.4.0 docs/OSTF_LITE.md §9 的严格转换条件保持。损失可接受转换需要根据第10条明确的转换政策和损失列表,目前尚未实施。

<a id="liteの限定的な損失許容変換"></a>
### Lite 的有限损失允许转换

基于固定 5.4.0 的 docs/OSTF_LITE.md §10 的初始 SDK 政策,只有由呼叫方指定的独立核心的现有 /song/subtitle 和 /song/description 字符串才能被忽略。例如,如果只指定副标题,则在同一核心上有解释,则由于剩下的解释,严格的联系会失败。将实际丢失的各个项目记录为信息损失,其余的核心将重新部署并完全比较。原件和投影结果分别识别了实际工作列。斯基玛的变化不伴随。

将固定 5.4.0 的 Core Song 方案中的 languages 添加到损失允许的明确指定中。不空字列的序列被视为对象,空字列也允许。忽视小字母的重复拒绝。损失将被记录为 /song/languages 的整个项目,并保留文档的语言。由于风格和模式具有稳定的ID,因此应对范围将扩展到参考和ID消失处理后。

兩個SDK的LiteBit分布使用相同的逆轉值的十進重量測試。除了 0.2500000000001 的时间外,120100000000000001 的 BPM 也不会被圆形接受。这是与SDK的数字表达的限制,而 5.4.0 的 Lite 图表本身不会有任何变化。Python 输出将 Unicode 写入 UTF-8 ,而单个字幕将保持为 JSON 滑板。出力的共用直径不规则。

在 SDK 的常见确认数据中,数字字符在转换之前保持为 JSON 字符串。输出上限应确认每个SDK所产生的实位列的长度和小于1位的情况。5.4.0 不需要特定的 JSON 直列,因此不需要语言之间的输出字符串一致性。确认数据未进行。

Lite 的本地CLI 呼吁固定 5.4.0 的转换实施。报告的 completed 符合字符串的生成,文件存储的成果由CLI的终结结果传达。I/O URI 指定用于本地识别。

固定 5.4.0 的 Lite 實施檔案將分別處理展開與逆轉的反應。共用确认数据处理独立核心的标准Lite输出和符合实际成果的成功和拒绝报告。超過64個拒絕理由的例子是診斷上限的確認,並且不顯示完整的損失清單。数据未执行。

添加最小OSTFP的发射器识别,Manifest和Score的文档拒绝,以及明确的metadata错误的共同确认数据。除此之外,否定者将被拒绝。确认数据未进行。

<a id="efficient-exchangeの在庫要求"></a>
### Efficient Exchange 的存款要求

按固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §§2·5 和 schema/ostf-efficient-exchange-1.0.schema.json 进行检查,以便输入 inventoryRequest。inventorySha256的忽略表明需要最新冻结库存,并在指定时要求保留的准确库存。宣布的限制是对对方的要求,不显示可用性或权限。SDK 保持原始工作,目前正在处理要求检查。

按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §§3–4 编码BoundInventory 的Base64 并符合实行字符串长度、SHA-256 和阅读用 JSON 值。将 Manifest 宣言和库存列表的文件名和描述子目录结合起来,并检查资产的长度和媒体类型。相同的文件名的冲突判断适用于现有的Unicode 15规则。目前的结果是对宣言上的封锁进行检查,实际会员的可用性、Manifest工作列和原生依赖关系将在未来进行检查。

按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §4 将本地实行列提供的会员与声明的 SHA-256 联系。在 Manifest 中,将 JSON 值进行比较。Manifest Binding 的文件通道、资产 ID 和密钥重复也进行检查。文档中的资源ID、类型、指示等相关内容,应在下列阶段处理。

在 Efficient Exchange 的本地库存检查中,您可以根据现有OSTFP 检查规则阅读与识别符相匹配的文件的资源声明。每個 Manifest 連結,區分文件的不一致性、宣言的錯誤性、類型、ID 和 meta 數據的不一致性以及宣言的一致性。相同性记录与资产字符串的可用性不同。所有原始依赖关系的合并未实现。

按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §§2–5 保持存储回应的完整封面和复制存储原件分开。消息ID和回复点是相互用途的,仅用于存储日志计算的代码原件。

根据固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §6 ,blobRequest 检查了半开放间隔和上限,并实际上只允许零长度在空白的blob的前面。blobChunk 将合并的要求与范围/blob ID 进行比较,如果有回应先的 ID,则会合并。将其与 SHA-256 进行测试,如果单个支包覆盖整个,则将其与 SHA-256 进行比较。多种支柱的组装尚未实施。

按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §6 ,在两个SDK 的本地配置中,不依赖接收顺序,并检查重复部分一致性和整个区域之间的满足。确认完整的范围,然后确保输出,并合并整个SHA-256。可以指定查克数量和整个巴特数量的最高限度。在这里,我们处理了每个召唤的组装,永久化没有实现。

在 Efficient Exchange §6 的本地范围回应中,呼叫者与要求相匹配的完整blob 识别符号,并记录范围的字符串、SHA-256 和回应前 ID。对整个查克和答案的最高限度。不允许由要求中包含的直播器外部访问或转移。

按照固定 5.4.0 的 docs/EFFICIENT_EXCHANGE.md §7 检查fragmentRequest 的存储标识符、选项标识符、文档通道、JSON Pointer、目的、任何EntityRef。空的 Pointer 代表路线。要求的检查和从存储中固定的实际文件中的价值的解决处理在不同的阶段。

固定 5.4.0 Efficient Exchange §7 的本地格式生成,将存储识别器与文档字符合并并并获得指定的 JSON 指标的值。如果无法获取,请记录错误原因,并在路上不根据UTF-8输出最高限度切断值。如果需要依赖关系列表,则在当前阶段将返回不完整。

固定 5.4.0 Efficient Exchange §7 符合 Fragment 答案的实际付款长、存储和会员代码、选项值或缺点。发送方所描述的依赖状态将被视为未验证声明。在本地生成中,不指定所有者的核心跟踪和部分,确认固定文件中的集合、位置和ID一致。

在收到碎片时,可以将已提供的固定文件的字符识别符合并并,然后与您选择的JSON值和响应值进行比较。如果未提供文件,则不会被验证。在核心 /resources 序列中,选择个别资源声明,并在库存检查中确认响应,则列出直接资产依赖。循环封闭保持不完整,因为未实施。

固定 5.4.0 Efficient Exchange 按照 § 8 处理 BlobRecipe 的复印件和文本。copy 符合指定的完整输入和其 half-open 间隔,literal 符合 Bas64、长度、SHA-256。每个部分的总长和最终SHA-256相匹配时,只会返回输出。恢复并不意味着提议的接受或接受。

固定 5.4.0 Efficient Exchange 按照 §§ 3、8–9 保持 Propose Emblope 和 BoundProposal 的分数字符串。检查供应的库存的识别,音乐-snapshot的类型,Score版本和项目的一致性,如果有结果库存,将符合食谱输出的属性。文档、资产变更的覆盖性和写入范围应以不同的项目进行检查。

固定 5.4.0 Efficient Exchange § 9 规定,文件和资产的变更声明符合标准和结果库存。添加、删除所需的路径范围、许可和保护Pointer的文本、标准和结果SHA-256、未变更成员的标识符和描述符。实文中的写入范围和Manifest的连接变更,应在下列工作中进行审查。

固定 5.4.0 Efficient Exchange § 9 要求,原文提供的替代品将 JSON 值与不允许范围的保护值进行比较。序列的结构变更需要整个序列的许可。如果仅限于单个元素,则变元素的相同性应在单一稳定ID在同一位置相匹配的范围内确认。Manifest Binding的差异与相应文件和资产的变更声明相匹配。真正的连接的意义、权限和应用在不同的阶段进行处理。

Efficient Exchange §10 的提议预测将符合所提供的标准和结果库存与实际会员,并报告缺少的准确识别。所有情况下,将原始的Manifest合并,并应用现有OSTFP阅读的原始连接检查和文件范围检查。通过此确认获得的 local-checks-passed 是 SDK 的结果,主机的准备状态和权限评估分别进行。

固定 5.4.0 Efficient Exchange 按照 §§ 8–10 预先检查可以从食谱中恢复缺少的成员。使用本地完成的复印件,不要再使用相同提案中的恢复结果作为下一个复印件。恢复后,不改变原始输入地图,并应用结果的SHA-256和现有原始测试。

固定 5.4.0 Efficient Exchange § 10 规定,主持人在认证的通话源和服务单位进行交易。同一交易、密钥、提议识别器的重新发送将返回同一状态,拒绝竞争重复使用。當地事先檢查通過,直到主持人接收為止也不會準備好。在 SDK 中表示此间为等iting-host,而不会添加到通信状态。如果达到保留的最高限度,拒绝添加,不会隐藏地破坏已完成的标识符。

按照固定 5.4.0 Efficient Exchange § 10 将 StatusRequest 和 Discard 与交易 ID 和 SHA-256 相匹配。要求下载的处理本身不会改变状态。ProposalStatus 输出保留的通信状态和单一状态号,而内部等待主机不会转换。在拒绝状态中,主持人应对原因的诊断代码。

固定 5.4.0 Efficient Exchange §10 遵循,在收到 ProposalStatus 时,应检查交易ID、提案 SHA-256、状态号和诊断。同一状态号的相同播放,如果以另一个Envelope ID重新发送,则将被视为相同状态。同一号的不同状态或从终止状态的新迁移被拒绝。

固定 5.4.0 Efficient Exchange §10 的保留要求支持的 SDK 内部存储格式,处理具有版本和主机指定名称空间的交易检查点。在恢复时重复的交易ID、密钥等,拒绝不正当的身份证、状态,保持终端状态。恢复的接受交易需要重新检查,在此期间不会使通信状态落后。保存的原子性和最新记录的选择是主持人负责。

根据固定 5.4.0 Efficient Exchange §11 的规定,参考主机将固定标准与当前的 musical-snapshot 会员识别、描述和连接进行比较。Manifest和mimetype的包装字符的差异,以及宣言列表的顺序是从比较中排除的。主持人的权限和依赖关系确认后,在内存中的所有结果和接收记录将以同一处理方式更新。永久化和障碍后未知结果的调解未实现。

根据固定 5.4.0 Efficient Exchange §11 的规定,commitResult 应对原始交易ID、提议和密钥,并在适用情况下要求对固定结果进行调整。未應用、結果不明的情況下,沒有結果的診斷,結果不明的情況下,就會進行 outcome-unnown 診斷。通信上的接收记录并不意味着提议的重新应用。

为了支持固定 5.4.0 Efficient Exchange §11 的恢复,本地主机的检查点将现有存储识别、存储交易和接收记录列入相同存储数据中。在恢复中,适用的交易和接收记录相互匹配,最后的适用记录与提供的现有库存相匹配。如果没有指定密钥的记录,结果将被返回不明。储存的原子性和防止回归到旧检查点,应在下一个阶段进行处理。

将本地共享检查点原子存储在 SQLite 的单一记录中,并仅在更新之前的存储版本相匹配时取代。如果保存答案不明,请重新阅读当前值,并判断它是新版本,仅在建议的字符串和SHA-256 长度相匹配时保存。除此之外,将无名返回,不会自动返回。存储回收和外部编辑的防止由主持人负责。

<a id="ホストに渡す外部素材の状態"></a>
## 向主持人交付外部资产的状态

固定Manifest 1.4.0 `assets` 和 `externalAssets` 将其视为另一个宣言。目前的本地资产限制将解决ZIP中的资产。主持人列表将返回外部资产的URI和合并的任何SHA-256作为声明,而不会获得URI。无法在下载时获得的外部资产 `onMissing: warn` 未解决的报告,`onMissing: fail` 拒绝包装检查。文档中的无限制资源将以文档护照和类别为另一个状态报告。这是读者边界草案,Manifest的结构和过渡规则不会改变。

开发版 SDK 读取清单 2.0.0 时可按素材 ID 接收宿主授权的字节。只有与声明的 SHA-256 相符才会解除缺失状态。已校验的字节不加入 ZIP 条目或内部绑定。使用素材渲染须另行验证。清单模式与固定版本的读取契约保持有效。 [接入指南](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)


<a id="候補ostfpの保存済みaudio-compを選択する"></a>
## 候选人OSTFP 保存的 Audio Comp 选择

相容的 SDK 将与原始 ZIP 的 SHA-256 和 比特长相匹配,并在指定的 Audio Take Group 中选择现有 Comp。null(在Python中,None)表示解选。更新 activeCompId 和每个Comp 输出区域的mute 一次保存。录制候选人,明确的Visit指定,Score,资产保持。相同选项输入将返回原始 ZIP。在更新时,更新Production的Manifest黑客,然后重新下载并检查保存选项。音频模型在保存Render所涉及的任何输入和输出区域中,如果不发生突变,则会检查绑架和黑客并保持原始描述。将改变的区域参见保存的Render、Audio Model 扩展、主机扩展、附件文件和相关评论的Manifest meta 数据需要另一个输入路径。如果 Render 参与区域发生更改,SDK 将通过 JSON Pointer 返回产品中的相关输入或输出参考。

在保存之前的测试中,使用相同输入ZIP和选项值写的相同参考解决方案返回保存Render的所有参考位置,参见变量区域。ZIP ID、Production 会员护照、现有 Comp ID 以及其他文件和扩展的相关评论旗帜也返回。测试不会更换包或Render资产。

<a id="影響を受ける保存renderの明示的な退役"></a>
### 受影响的保存Render的明确退出

候选人OSTFP的Comp交换,可以指定并退出保存前测试中发现的所有Render ID 和新历史 ID。每个Render的输出必须在交换后进行转换,并且必须远离默认、明确Visit、直播选项和转换自动化对象。Comp 控制下的输出仅限于同一 Comp 的所有输出都被一起排除,而输出没有自动化。除现行文件中所属的Comp和输出区域外,随后选择,以确保旧输出无法播放。如果 ID 不足、重复或过量,则拒绝保存。

原名候选人ZIP `history/<履歴ID>.ostfp` 保持在完整的工作,并注册Manifest的现有项目历史。从当前的音频模型中删除指定的Render记录。在同一操作中,选择Comp、输出区域的模块和Production的Manifest黑客更新、重新下载和检查。保持资产、资产绑定、编辑计划和其他Render。使用现有系统。旧版的重定向和重定向是另一个项目。

保存之前的音频接收组测试将自动化为直接针对Take候选人或Comp输出管理的区域。 `managed-region-automation` 返回。例如,如果第一列指的是管理的区域,则生产 `/automation/0/target/audioRegionId` 我要展示。输入 ZIP 可以阅读和保留,并拒绝在诊断解除之前提前检查和编写Comp 选项。针对频道的自动化将不受本规则的约束。

固定OSTFP 1.4.0/Core 5.4.0 的Comp 选项也可以用同一输入版本的 Reader 进行检查和保存。更新选项和相关模块,重新计算Production的Manifest黑客。Score 字符、音频资产和明确Visit 指定保持。如果有音频模型,则用固定版Validator 将编辑前后点击,如果有诊断,则拒绝保存。如果保存Render的输入和输出发生突变,则将返回现有参考诊断。Render退休需要另一种路径。
