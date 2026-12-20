<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-010.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-010.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-010.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-010.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)


[五线谱与小节位置检测 0.1.0-rc.1 预览版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[全部记录](PROGRESS.md) · 901–1000

<a id="c-direction概要でvocalfreedomの設定と候補を取得"></a>
## 通过 C++ Direction 概述,获得 VocalFreedom 的设置和候选人

Voice、lyrics、Melodie 政策、遵守政策、随意发音类型、替代Phrase 的候选人列以模型返回。保持候选人和Phrase的排序,并将CLI输出与候选人Score相匹配。由于公共结构的变化,使用方将重建。差距已测试,执行结果等待CI。

<a id="c-direction概要でphrasingの設定を取得"></a>
## C++ Direction 概述 以 Phrasing 设置

遵守政策、长度、安定密度范围、扩展、圆角、能量、motif参考等。更新包括 CLI 例子和分数密度的候选人的比较。需要重新建造的公共结构变更。差距已测试,等待额外的CI。

<a id="c-direction概要からimprovisationのピッチ指定を取得"></a>
## 從 C++ Direction 概述中獲得 Improvisation 的 Pitch 指定

遵守政策、匹配源类型、Harmony Scale ID的字符顺序、明示Scale的主音、Pitch、随意标签以模型返回。CLI 案例比较对象中添加了 4 种方法参数。为了改变公共结构,使用方需要重建。差异已检查。执行结果等待。

<a id="c-direction概要から演奏ロールと音域を取得"></a>
## 從 C++ Direction 概述中獲得演奏角色和音域

将playingRole 和 pitchRange 的模型值添加到公开概述中,并在 CLI 例子中与原始Score 相匹配。其它类型的参数仍然公开。公共结构变更后,使用方将重建。差异已检查。等待更多。此前的phrasing列表值测试在CI 46245289218上通过了Ubuntu和macOS。

<a id="c-score概要でtrack-directionの時刻と種類を取得"></a>
## C++ Score 概述 查找 Track Direction 的时间和类型

Track 分别以宣言顺序返回Direction ID、类型、时间和标签,以无长度区分点与区域。更新了CLI例子与候选人Score的比较。参数的公开投影仍存在。公共结构变更后,使用方将重建。差距已测试,CI等待结果。

<a id="phrasingとvocalfreedomの対照試験を両osで確認"></a>
## 查看 phrasing 和vocalFreedom 的对比测试

在Ubuntu macOS的原始测试中,确认了短语长转(46245115825),未声明声音(46245173810),其他文档的替代短语(46245224766)的拒绝。正常的例子也被接受了。列表值的新CI 46245289218正在运行中。更新了 STATUS.json 和 SDK 兼容表。

<a id="cでphrasingの列挙値を検査"></a>
## 在 C++ 中测试phrasing 的列表值

固定核心的development、contour、energyShape 以独立的值集合相结合。在contour中有效的ascending 被放入energyShape 的拒绝例子与rising 的接受例子相反。差异已检查。执行结果等待。

<a id="vocalfreedomの候補phrase文書所属を対照試験に追加"></a>
## vocalFreedom的候选人 将句子文件附加到对比考试中

Voice 的 lyrics 文件中提到两个候选人的接收例和一个句子转移到另一个现有文件的拒绝例添加。Phrase ID 的存在确认与 Voice 文件中的属性区分。差距已测试,执行结果等待CI。

<a id="cでvocalfreedomのvoiceと歌詞候補を照合"></a>
## C++ 将 VocalFreedom 的 Voice 和 Lyrics 候选人联系起来

從相同的Track解決聲音,並檢查 lyrics、旋律政策、adherence、任意vocalizationKind。只需在 alternatives 中要求候选人,并将每个句子与 Voice 的 lyrics 文档相匹配。添加了正确的声音和未声明的声音对比考试。差距已测试,执行结果等待CI。

<a id="cでphrasing-directionの長さ密度motif参照を検査"></a>
## 用 C++ 来测试 Phrasing Direction 的长度、密度、动机参见。

跟随固定核心的phrasingDirectionParameters,检查 adherence,音乐属性存在,长度和密度的数字范围,motifRef的Phrase Template参见。长度上限等同接受例和逆转拒绝例添加。如圆角等列表值和vocalFreedom的详细信息留下。差异检查,等待。

<a id="cでpitchrangeとplayingroleのパラメーターを検査"></a>
## 在 C++ 中测试pitchRange 和 playingRole 的参数

检查音域的上限为0至127,上下顺序,严格/偏好,播放角色拒绝空字母。添加了同一匹点指定到上下限的接受例和只下限1的拒绝例。差异已检查。等待额外的考试。

<a id="vendor-directionの点と区間を混在させる入力を検査"></a>
## 检查输入将 vendor Direction 的点与区域混合

点指定添加了包括不透明数据在内的接收例和同一声明开始和期限附加的拒绝例。考试也确保不解释不透明数据的内容。差异检查,等待。此前的实效Key全区考试通过了CI 46244803566。

<a id="cでtrack-directionの点と区間の時刻を検査"></a>
## 在 C++ 中测试Track Direction 点和区域时间。

区分卖家点指定和范围指定,而其他方向也将开始和终端限制为安全的Tick范围。playingRole的终端将上限的候选人和超过1 Tick的候选人添加到对比考试。差异已检查。执行结果等待。

<a id="cでtrack-directionの宣言idを共通集合へ登録"></a>
## 在 C++ 中,将Track Direction ID 列入共享集合中。

将 Direction ID 与 Track、Clip、Note 等未经阅读的声明相结合,并将重新使用 Track ID 的候选人添加到拒绝案例中。差异已检查。等待额外的考试。此前的CI 46244669035、46244741717中,Harmony Scale 范围和全曲和明示Scale 的测试通过了Ubuntu MacOS。实效Key的全区间考试正在CI 46244803566上进行。

<a id="cでimprovisationの全区間にわたり実効keyを検査"></a>
## 在 C++ 中,在 Improvisation 的所有区域中进行实用密钥测试。

根据方向的开始和范围内的调整。如果在范围之外的终结Tick不顺利,接受并添加了拒绝的对抗测试,如果同一方向延迟1Tick不顺利。差异已检查。CI 结果未确认。

<a id="cでimprovisationの曲全体scaleと明示scaleを検査"></a>
## 在 C++ 中,查看 Improvisation 的全曲 Scale 和 显示 Scale

Core 5.4 继承的Direction 开始、期限和适应性检查,当SongScale 被选中时,需要现有全曲的 Scale。explicitScale 测试主音和 pitch。全曲Scale 沒有 和 顯示 Scale 的考試 添加。有效KeyScale区域的全部解决方案将面临未来目标。差距已测试,执行结果等待CI。

<a id="和声scale参照の欠落とdirection範囲外の重複を試験"></a>
## Harmony Scale 缺点参考和重复在方向范围之外的测试

除了指向的Scale 之外,Direction 添加了拒绝例子和相同重复的接收例子,在指向的半开放间隔之外。等待额外的考试。在 CI 46244442985 中,有效的Key 7模式通过了Ubuntu和macOS。差异已检查。

<a id="cでimprovisation-directionの和声scale重複を検査"></a>
## C++ 测试 Improvisation Direction 的 Harmony Scale 重复

按照《完整手册》第103条,解决 HarmonyScales 的参考,并检查在Direction 中交叉的半开放间隔。参考顺序反之亦然接收邻居区,重复拒绝的考试添加。差距已测试,执行结果等待CI。以前的7模式测试通过了CI 46244442985的Ubuntu,MacOS尚未完成。

<a id="実効keyの境界競合試験と和声の順序を両osで確認"></a>
## 实效Key的界限、竞争测试和和谐顺序在两台OS上验证

修正后,CI 46244373067 确认了 Harmony 对象的顺序、波音速度序列的忽视以及实效Key 的交换、未知模式、竞争和恢复。Ubuntu 和 MacOS 的原始测试已经完成。7 模式全件增幅的CI 46244442985 在确认时正在运行。更新了 STATUS.json 和相应表。

<a id="実効key-scaleで規定7モードを試験"></a>
## 用 Key Scale 测试 7 模式。

将 minor、phrygian、lydian、mixolydian、locrian 添加到现有 major 和 dorian,并将指定Tick 的完整 pitch 集合结合起来。未知模式和同时竞争的恢复案例也保持。差异已检查。此前CI 46244373067和额外考试的结果等待确认。

<a id="実効keyのciを止めていた和声試験データを修正"></a>
## 修正了已关闭CI的实效Key测试数据

CI 46244243771在两台操作系统上阅读了正常的Harmony顺序例子时失败。由於從同一Chord發生的兩個宣言都擁有相同的ID,所以他們將其分配為超過速度序列的獨特ID。差异已检查。修正后 Harmony 顺序、实效 Key 的验证等待CI。

<a id="c実効key-scaleの未知モード競合回復を試験"></a>
## C++ 实用 Key Scale 的未知模式、竞争和恢复测试

在未知模式和同一时间的Tick的多重调整中,未解决的继续,随后的单独调整将重新启动解决方案的候选OSTFP的CLI考试。差异已检查。CI 结果未确认。

<a id="実効key-scaleをcli例と候補試験に接続"></a>
## 将 Key Scale 连接到 CLI 案例和候选人考试

阅读例的任意 KEY_TICK 论点呼叫 API。候选人在OSTFP中直前交换C major、交换时D DC dorian、不调整开始时未解决。既存的分数 1 个输出力保持。差异已检查。考试结果等待了。

<a id="cで有効なkeyから規定のscaleを導出"></a>
## 在 C++ 中从有效的Key 引出规定的Scale

根据固定 5.4 文件的完整手册 §101 ,从指定的Tick的初始关键或即时调整引出7种默认模式。无調、未指定、未知模式、同時的競爭中,返回未解決。全曲的 Scale 和 Harmony Scale 是独立的 API。差异已检查。API独特的执行考试未进行。

<a id="曲全体のscaleのc出力を両osで確認"></a>
## 全曲 Scale 的 C++ 输出可在两台操作系统中验证

在 CI 46243959419 的Ubuntu 和 macOS 原始考试中,SongScale 与候选人得分相匹配。对 Harmony 区域、对象、Pitch 和 Boysing 进行验证的输出范围也被 SDK 响应表中列入。CI 46244027813 结合多对象顺序和速度顺序排序,在确认时正在运行。实用Scale的选择仍然存在。

<a id="和声概要で複数対象の順序と速度配列の省略を検査"></a>
## Harmony 概述 检查多对象的顺序和速度序列的忽视

同名候选人添加了与Note Chord Track的顺序相匹配的Scale和没有速度序列的Chord 调音。以元Score和CLI概述相匹配顺序和忽略。新的CI未被确认。此前的CI 46243873243中,重复点和零速度输出通过了Ubuntu MacOS。差异已检查。

<a id="c和声概要で曲全体のscaleを取得"></a>
## C++ Harmony 概述 获取全曲的 Scale

添加到 OstfScoreOverview 的任何 songScale 并返回歌曲中所描述的 ID、主音、pitch 标签。CLI 例子也出,加入了候选人Score。需要重新建造的公共结构变更。差异已检查。等待额外的考试。此前的CI 46243741183、46243805162中,分类对象和Pitch等输出通道也通过了Ubuntu和macOS。

<a id="c和声概要でボイシングを取得可能にする"></a>
## C++ Harmony 可用音响。

從 Chord 獲得所記錄的順序和任何速度順序。重复点,没有速度序列,保持个别的null,并将现有对比例和CLI输出合并。需要重新建造才能改变公共结构。差距已测试,执行结果等待CI。

<a id="cの和声概要から和声の主音根音音程を取得"></a>
## 從 C++ 的 Harmony 概述中獲得 Harmony 的主音、根音、Pitch

经过测试的Scale主音和Pitch,Chord的根音和基于Pitch反映在公开概述和CLI例子中。保持Pitch的顺序。更新了与候选人Score和出力相匹配的考试。由于公共结构变更,使用方将重建。差异已检查。CI 结果未确认。

<a id="cの和声概要でscale対象を取得可能にする"></a>
## 通过 C++ 的 Harmony 概述,可实现 Scale 对象。

在 Harmony 区域中,在种类和 ID 组中添加了 Scale 的明确对象。保持宣言顺序,CLI例子也将对象提交。候选人Score的出力图中添加了目标。为了改变公共结构,使用方需要重建。Pitch 主音的投影仍然存在。差异检查,等待。

<a id="cのscore概要からchordscaleの区間を取得可能にする"></a>
## 通过 C++ 的 Score 概述,可以获得 Chord 和 Scale 区域。

在 OstfScoreOverview 结束时,添加 Harmony 区域列表,并返回每个类型的宣言顺序 ID、开始、长度和随机标签。CLI 例子也输出相同的信息,并在 CI 中与候选人Score相匹配。由于公共结构的布局增加,使用方将重建。pitch 和对象的公开投影,实效 Scale 选项仍然存在。差异已检查。等待结果。此前的音响测试通过了CI 46243546410的Ubuntu MacOS。

<a id="cの和声参照と曲全体のscaleを両osで確認"></a>
## C++ 和谐 参见和整个歌曲的 Scale 在两台操作系统中查看

CI 46243278644、46243354963、46243414264、46243474208的原始测试通过了Ubuntu MacOS。不同品种的Scale 对象,Pitch 0 缺乏,全曲的Scale ID 冲突和Pitch 重复拒绝。最新的Chord音响测试正在CI 46243546410上进行中。STATUS.json 和 SDK 相应表中记录。

<a id="cで構造化chordとボイシングを検査"></a>
## 在 C++ 中测试结构化Chord和语音

参见 Core 5.4 的Chord,检查路径和字符组,基础字符,声音的字符和随机速度的响应。重复接收和零速度,并添加了测试拒绝与速度序列的长度不一致。差异检查,等待。

<a id="曲全体のscaleにもcの音程id検査を適用"></a>
## 全曲的 Scale 也适用 C++ 的 Pitch ID 测试

Core 5.4 的 song.scale 也适用 Harmony Scale 相同的字体和字体集的测试,并将 ID 列入共同声明集。正常例子,与Track的ID冲突,重复Pitch等拒绝测试添加。差异已检查。等待结果。

<a id="cで和声scaleの主音と音程集合を検査"></a>
## 在 C++ 中测试 Harmony Scale 的主音和 pitch 集合

遵循核心的spelledPitchClass和Scale的间隔,测试主音的字体和不重复的0到11的字体集,包括0。除0以外的候选人加入了与现有正常例相匹配。差距已测试,CI等待结果。Scale 的有效選擇是無目的的。

<a id="cで和声scaleの対象参照を種別とidで解決"></a>
## 在 C++ 中,Harmony Scale 以类型和 ID 解决对象参考。

Core 5.4 将 Scale 对象的 Section、Track、Clip、Chord 笔记粘贴并拒绝错误、种类差异或重复。将相同的Chord ID 作为Chord 引用的接收示例添加,并将被引用为笔记的拒绝示例添加。差异已检查。等待结果。有效的Scale选择和Pitch测试仍然存在。

<a id="c概要のid時刻照合に和声chordsとscalesを追加"></a>
## C++ 概述的 ID 和 时刻 附加 Harmony Chords 和 Scales

将 Core 5.4 继承的 Harmony 事件列入共同声明 ID,并在安全的 Tick 范围内检查时间。接受了独特的ID的Chord,并添加了拒绝与Track相同的ID的对抗测试。Harmony 对象参考/Pitch 的详细信息留下。差异已检查。执行结果等待。前空套件未宣言Slot和下方MPE的考试通过了CI 46243087225和46243013890的两台OS。

<a id="ドラムキットを指定できる推論trackをcで検査"></a>
## 可以指定鼓套件的推理Track 用 C++ 测试

遵循 Core 5.4 的 drumKitId 的描述,如果在被忽略的Track上只有PitchNote,则拒绝指定套件。包括空Track和Slot在内的Track处理保持。拒绝的例子加入了CI。差异已检查。执行结果未确认。

<a id="ドラムキットのnote所属を対照試験に追加"></a>
## 将 Drum Kit 的 Notes 添加到对比考试中

在同一分数内宣布的Sound Slot 已被注明,并添加了一个测试,仅在指定套件的成员时返回概述。只改变套件列表,区分Slot的存在和套件属性。差异已被测试,CI结果未确认。

<a id="cでドラムキットのsound-slot参照とtrack所属を検査"></a>
## 在 C++ 中,查找 Drum Kit 的 Sound Slot 参考和 Track 属性

Core 5.4 继承的drumKit 的 ID 和 Sound Slot 列表,并发现使用未宣布插槽、未宣布套件和套件外插槽的笔记。空套件接受并拒绝未知Slot的对抗考试添加。差异已检查。执行结果等待。

<a id="mpe下側ゾーンのメンバー対照試験を追加"></a>
## MPE 附加下方区域的会员对比考试

上方区域的会员接收和拒绝大师通过CI 46242855732和Ubuntu macOS。如果在下方区域宣布一个会员,接受频道2并添加了考试拒绝在一般MIDI范围内的3个非会员。差异已检查。新考试等待。

<a id="cのmidi-note参照と明示チャンネルを両osで確認"></a>
## 在 C++ 中查看 MIDI Note 参考和显示频道

在 CI 46242707208 检查了 MIDI 事件的笔记参考,并拒绝跟踪 ID。在 46242779192 中,Note 接受了 16 频道,拒绝了 17。兩個OS的原始考試通過。MPE 會員的 CI 46242855732 在確認時進行。STATUS.json 和 SDK 相应表中记录了验证范围。

<a id="cでmpe-noteの明示チャンネルをゾーンと照合"></a>
## 在 C++ 中,将 MPE Note 的显示频道与区域相匹配。

Core 5.4 Complete Manual 根据第 93 至 94 条计算会员频道范围。接收了上方区域的频道15并添加了对抗测试,拒绝了Master16作为Note的清晰频道。频道的处理方式没有改变。差异已检查。新考试等待。此前的CI 46242525094在原始和分发的两种操作系统中都成功,MIDI时钟和Pitch Bend值测试也成功,在46242582254和46242641234的两种操作系统中都成功。

<a id="cでnoteに明示されたmidiチャンネルを検査"></a>
## 在 C++ 中检查在笔记中显示的 MIDI 频道

Core 5.4 按照 1 到 16 的规定,通过接受 16 频道并拒绝 17 的对比测试。由Track继承和MPE成员的有意义的解决方案尚未实施。差异已检查。等待额外的考试。

<a id="cでmidiイベントのnote参照を解決"></a>
## 在 C++ 中解决 MIDI 事件的 Notes 参考

将 Core 5.4 的 MIDI 事件的 targetNoteId 连接到 Score 中的 Notes,并拒绝其他有效 ID。此外,您还可以查看没有参考的程序变更和频道模式。Pitch Bend 的有效性测试和同一事件指向 Track ID 的拒绝测试。频道皮奇的意思是整合性。差异已检查。执行结果等待。

<a id="cでmidiイベント型ごとの値を検査"></a>
## 在 C++ 中测试每个 MIDI 事件类型的值

以 6 个事件类型进行测试所需的全数值。Control Change 和 Channel Mode 区分控制器范围,Pitch Bend 可分为 14 位元。16383和16384的对比考试添加。物理输出、频道解决、参考笔记的含义整合性仍然存在。差异已检查。执行结果等待。

<a id="cでmidiイベントのid絶対tick明示チャンネルを検査"></a>
## 在 C++ 中,检查 MIDI 事件的 ID、绝对点击、显示频道。

Core 5.4 的 Clip 相对起点可以转换为在 Score 上位置的范围内进行测试,如果绝对位置不负,则允许负相对起点。MIDI 事件 ID 与未经阅读的声明相匹配,显示频道为 1 至 16。以0 Tick的得分接受,并添加了1 Tick拒绝的对比考试。事件类别的其他值和路由测试将留下。差距已测试,执行结果等待CI。

<a id="cでtrackのmidiモードとmpeゾーンを検査"></a>
## 在 C++ 中测试跟踪的 MIDI 模式和 MPE 区域

Core 5.4 继承的trackMidi 和 mpeSettings 的条件,查找频道 1 至 16,每个模式的独家设置,MPE 上/下和会员数量 1 至 15.MPE成员15和16的对比考试添加。差距已测试,执行结果等待CI。事件单位的MIDI检查仍在继续。

<a id="c-score概要で論理midiバス参照を検査"></a>
## C++ Score 概述 逻辑 MIDI 巴士参考测试

阅读 Core 5.4 继承的 midi.buses,并在同一分数中解决 Track 的任何busId。巴斯ID符合主要声明。只改了巴士宣言的接受和拒绝对抗考试。MIDI 模式、事件意义验证、物理端口分配不适用。差异已检查。执行结果等待。此前的 ID 控制测试,CI 46242292311 确认通过了 Ubuntu 原产地。

<a id="c歌唱カーブの制御点検査を読みやすく整理"></a>
## C++ 歌曲卡布的控制点测试很容易阅读

从Vocal Performance的参考解决方案中提取了控制点测试到函数。皮奇曲线将目标笔记的区域交给,而面向曲线则不会交给区域。诊断和检查条件保持。差异已被检查,后的CI结果未确认。此前的CI 46242212100中,对资产 ID 的交换和反对冲突通过了Ubuntu。

<a id="調変更と素材宣言の固有idを受理する対照試験"></a>
## 交换和资产声明的独特ID接受的对抗考试

对于跟踪和重复拒绝的例子,只添加了单独命名ID的调整和资产声明的正常例子。差异已检查。执行结果等待。此前的CI 46241991617的Ubuntu macOS确认了Clip的最大安全终端接收和超过1 Tick的拒绝。

<a id="調変更の衝突例を正しいキー構造に修正"></a>
## 修正调整冲突例到正确的密钥结构

前考的合成对象不完整,身份验证前的结构测试也可能失败。根据候选人Core,他设置了状态和字符的tonic,并将Track和资产声明的ID冲突添加到考试中。差异已检查。修正后考试等待。以前的CI 46241991617通过了Ubuntu的Clip终端过度拒绝和上限接受。

<a id="c-score概要のid照合に調変更と素材宣言を追加"></a>
## C++ Score 概述的 ID 附加和添加资产声明

正如Rust概述一样,调整和Core的资源的ID与主要声明相匹配。添加了对候选人OSTFP的拒绝考试,以便通过调整 Track ID 重新使用。对资产的黑客和依赖关系进行检查的处理与不同。差距已测试,额外的考试等待CI。

<a id="cの歌詞なし候補とclip終端超過の検証状況を更新"></a>
## C++ 的 Lyrics 没有候选人和 Clip 终端过渡的验证状态更新

lyrics 未宣言的声音没有区块的参考拒绝确认在CI 46241791277的Ubuntu macOS。Clip 终端过渡拒绝已在 CI 46241924973 的 Ubuntu 上确认,macOS 正在运行中。最终的任何对比考试都在CI 46241991617上进行。更新了 STATUS.json 和 SDK 兼容表。

<a id="最大安全tickちょうどで終わるclipの対照試験"></a>
## 最大安全点击即将结束的Clip对抗测试

開始 1 Tick 早期和終端最安全的Tick 相匹配的正常例子,加入了否認終端超過的现有試驗。差异已检查。执行结果等待。在前面的CI 46241702278中,MacOS方面也检查了匹配控制点的边界和呼吸强度。

<a id="cで安全なtick範囲を越えるclip終端を拒否"></a>
## 拒绝在 C++ 中超越安全的Tick范围的Clip终端

剪辑开始和长度组合,如果两者单独在范围内或终端超越最大安全Tick,拒绝。添加了最大Tick的返回测试,放置1个空片长度。差异已检查。等待额外的考试。lyrics 未宣布无封锁的投票候选人在CI 46241791277的Ubuntu确认拒绝。macOS 已保留。

<a id="ピッチ制御点の対照試験をubuntuで確認"></a>
## 在Ubuntu上查看Pitch控制点的对比测试

在CI 46241702278的Ubuntu原始测试中,受害者接受了注明开始Tick的控制点,并拒绝了结尾Tick的控制点和呼吸强度。MacOS 正在等待。lyrics 没有参考测试CI 46241791277 也未在确认时完成。在 C++ README 中,阅读时的 lyrics ・歌曲参考和诊断范围。

<a id="歌詞ブロックなしのscoreでも歌唱参照を検査"></a>
## lyrics 没有区块的Score 歌曲参见检查

lyrics 没有区块的Score 也测试了Vocal Performance。没有声音声明,歌曲引用的案例添加到回归考试中。差异已检查。等待额外的考试。此前的CI 46241647343在Ubuntu上通过了呼吸强度范围之外的拒绝。

<a id="ピッチ制御点の開始tickと終了tickを対照試験で確認"></a>
## 点击控制点的开始点和结束点在对比考试中确认

对于对象笔记的终点Tick中放置的控制点的拒绝,添加了与同一个候选人单独转移控制点到Tick的正常例子。比较半开放间隔的两端。终止Tick的拒绝是CI 46241574737通过Ubuntu,macOS等待库。对比考试和强度考试未确认。差异已检查。

<a id="cで歌唱イベントの強度を検査し先行ciを確認"></a>
## 在 C++ 中,检查歌曲事件的强度,并预先确认CI。

Technique Breath Event 的任何强度限于 0 至 1 的数字。添加了呼吸强度1.5的拒绝测试,并进行了差异测试。新考试等待。46241157184通过了两台OS的原始和分销审查。46241230316和46241314997通过了两台OS的原始测试,明确表示Note属于矛盾和phoneme的未知Note拒绝。歌曲卡布控制点的CI 46241574737在确认时尚未完成。

<a id="cで歌唱カーブの制御点と値を検査"></a>
## 在 C++ 中测试歌曲的控制点和值

检查补充方式、匹配单位、表情参数、不空的上升顺序控制点、Clip时间范围、表情值0至1。点控制仅限于对象笔记的半开放间隔,并将终端点添加到拒绝测试中。差异已检查。原生CI等待结果。

<a id="cで同時刻の音素順序を照合"></a>
## C++ 将同时的 phoneme 顺序列入

在同一声音的同时组中重复明确命令,并与Rust相同拒绝明确和忽视的混合。与不同ID相同时刻和命令的phoneme的候选人OSTFP添加到回归考试。差距已测试,执行结果等待CI。基因控制点和值测试仍存在。

<a id="cで音素技法呼吸イベントの時刻を検査"></a>
## 用 C++ 测试 phoneme 技术和呼吸事件的时刻

确保事件的开始不超过0点点,并且具有正长度,并且不会超过剪辑的终端。添加了从剪辑结束开始的呼吸事件拒绝的例子。同時的 phoneme 順序和碳控制點及值的檢查仍存在。差距已测试,额外的考试等待CI。

<a id="cで歌唱カーブ技法の対象noteを照合"></a>
## C++ 中的歌曲卡布技术的对象笔记

Pitch Curve 的对象是属于Vocal Performance的Pitch Note,拒绝将Pitch Curve 重复到同一笔记。Expression Curve 和 Technique 确认属性,如果对象明确。包括 Breath Event 等各式各樣的事件 ID 也會被列入。不知不觉的Pitch Curve对象的返回测试添加。差距已测试,额外的考试等待CI。时间、控制点和值的检查仍然存在。

<a id="cで音素イベントの歌詞unitとnote所属を検査"></a>
## 在 C++ 中检查 phoneme 事件的 lyrics Unit 和 Notes 属性

phoneme 事件的 Units 与 Voice 的 Lyrics 文档相匹配。如果没有明确的笔记列表,请使用语音和Clip内笔记的集合,以便将任何笔记的 phoneme 参见。已添加了未知的Note拒绝考试。phoneme 的时间、值和其他歌曲事件将以未来为主题。差异已检查。等待额外的考试。经过对比测试的修正后,CI 46241157184的Ubuntu原产地工作通过了。

<a id="歌詞アラインメントとvocal-performanceの明示note所属を照合"></a>
## lyrics 和Vocal Performance 的清晰笔记

如果指定声音的序列参见相同的剪辑中的笔记,则检查Vocal Performance的明确笔记列表是否包含该笔记。只指定另一个实存在笔记的候选人被添加到拒绝考试。使用的秘密属性事件检查未实施。差异已检查。等待确认。

<a id="special-tracksなしのci対照試験をcli出力に合わせる"></a>
## 与CLI输出相匹配的CI对比测试没有特殊轨道

在Ubuntu CI 46241010030上,C++的构造和候选OSTFP的阅读成功,但对比案例的JSON比较失败。概述 CLI 将预期值与实际输出合同相匹配,因为在特殊轨道列表空缺时会错过关键。下一个失败时记录案例名称和观测值。差异已检查。修正后的CI未确认。

<a id="c-score概要に歌詞アラインメント参照検査を追加"></a>
## C++ Score 概述中添加 Lyrics 序列参考测试

解决任何单元、笔记、语音参考。如果要清晰的声音,则会与Unit的lyrics文档和Note的Track相匹配。已添加了未知的Note拒绝考试。由安排的Vocal Performance的沉默的Note属性不响应。差异已检查。执行结果等待。

<a id="c-score概要で歌詞phraseunitの親参照を確認"></a>
## C++ Score 概述 Lyrics Phrase·Unit 的父母参考

从 Phrase 到 Lyrics 文档,从 Unit 到 Phrase 的参考解决,并将两份声明的 ID 列入共同集合。被指定为未知父母的候选人OSTFP添加到CI拒绝考试。阿里安特不受影响。差距已测试,执行结果等待CI。此前的CI 46240807751拒绝在Clip中重复Voice。

<a id="special-tracksなしの歌唱付きscoreを受理する対照試験"></a>
## Special Tracks 无歌曲Score接受对抗考试

只剩下特殊轨道的正确参考候选人OSTFP添加。与现有试验拒绝未知的组成笔记,如果有正常的歌曲参考,检查Special Tracks列表可以阅读空白的概述。差异已检查。等待额外的考试。在以前的CI 46240737614中,与Special Tracks的候选人失踪的笔记拒绝通过了Ubuntu和macOS。

<a id="歌詞を含むscoreでspecial-tracksがなくても歌唱参照を照合"></a>
## lyrics 含的Score 與特別 Tracks 無需歌曲参照

在Lyrics 区块的Score 中,无论有 Special Tracks,都适用于Lyrics 文档、Voice、Vocal Performance 的阅读测试。从现有未知的Note测试中添加了例子,除了Special Tracks。lyrics 无区块的路径, lyrics 安排和事件详细信息是未来的目标。差异已检查。执行结果等待。

<a id="同一clipで同じvoiceを使うvocal-performanceの拒否試験を追加"></a>
## 在同一剪辑中使用相同的声音添加Vocal Performance拒绝测试

将相同的Voice分配给另一个ID的Vocal Performance,并添加了拒绝在Clip中重复Voice的情况。差异已检查。执行结果等待。此前的CI 46240620609拒绝在Ubuntu和macOS中对Voice和Track的声明ID冲突。

<a id="c-special-tracks読取でvocal-performanceの所属を検査"></a>
## C++ Special Tracks 查看语音性能

检查音频属于相同的Track,在Clip中不会重复音频,并显示在相同的Clip中有明确的笔记参考。Vocal Performance ID 也符合已阅读的声明。候选人OSTFP添加了拒绝考试,设置未知的笔记。来自安排的附属输出、事件时间和参数检查以及没有特殊轨道的路线不符合。差距已测试,执行结果等待CI。

<a id="sectionのid衝突拒否を両osで確認"></a>
## 部分的 ID 冲突拒绝在两个操作系统中确认

在 CI 46240480301 的Ubuntu macOS本地测试中,确认拒绝跟踪和Section的ID冲突。lyrics 文件的额外拒绝案例通过了CI 46240549941的Ubuntu,MacOS在确认时正在运行。声拒绝案例的CI 46240620609 未完成。接下来,除了 C++ 概述的 ID 合并之外,还可以确定Vocal Performance 的 Voice 和 Note 是否属于正确的 Track Clip。

<a id="cのspecial-tracks読取でvoiceと他の宣言とのid重複を拒否"></a>
## 拒绝在 C++ 的 Special Tracks 阅读中与 Voice 和其他声明的 ID 重复

在解决 Special Tracks 时,将阅读的 Voice 添加到共同 ID 附件中。留下现有语音参考,并添加到CI的拒绝例子,以添加与Track相同的ID的语音。差异已检查。新考试等待。在以前的CI 46240419559中,Track 和 Clip 的冲突拒绝通过了 Ubuntu 和 MacOS。

<a id="cの共通宣言id照合をsectionと歌詞文書へ拡張"></a>
## 将 C++ 的共同声明 ID 连接扩展到 Section 和 Lyrics 文档

已在概述中阅读的Section 和 lyrics 文件包含在主要声明 ID 附件中。添加到CI考试的输入,以重复Track和Section的ID,并保持现有lyrics参考。lyrics 文档的合并适用于解决主要 lyrics 或 Special Tracks 的阅读路径。差异已检查。再考的结果等待。

<a id="c-score概要の主要な宣言で種類をまたぐid重複を拒否"></a>
## C++ Score 概述的主要声明拒绝重复类型的 ID

就像Rust一样,Sound Slot Track Clip Note 与同一声明 ID 集合相匹配。参考的解决点将继续根据声明类别确定。添加了候选人OSTFP拒绝考试,将相同的ID放在Track和Clip上。差异已检查。执行结果等待。

<a id="c-score概要でtrackをまたぐclip-id重複を拒否"></a>
## C++ Score 概述 拒绝重复 Clip ID 以跟踪

Clip ID 已扩展到全Score。在不同的跟踪中放置相同的Clip ID,并将额外侧笔记空白的候选人OSTFP添加到返回考试中。差异已检查。CI 46240352954的Ubuntu MacOS本地测试。

<a id="c-score概要でclipをまたぐnote-id重複を拒否"></a>
## C++ Score 概述 拒绝重复 Note ID 以复制剪辑

在 Score 中插入 Not ID 并在 SDK.INVALID_STRUCTURE 中拒绝同一 ID。在另一个Clip ID中添加了同一笔记的候选OSTFP回归考试。差异已检查。CI 46240211757的Ubuntu MacOS本地考试。此前的CI 46239773895 通过了 Ubuntu MacOS 的原始和 npm 轮配的所有 4 个工作。

<a id="cでspecial-tracksと追加のcore宣言を照合"></a>
## C++ 与特殊轨道和额外的核心声明相结合

与 Rust 概述相比,我们添加了 Provenance 记录、Presentation 角色、Phrase Library、Generation 过程、Clip Choice 组和候选人。Clip Choice 重新使用候选人 ID 的输入添加到 C++ CI 的拒绝例子中,只有同一结构的 ID 与不同的阅读成功例子相匹配。此输入用于概述的ID测试,而不是完整的方案合适例子。CI 46240003804的Ubuntu 和 macOS 原始工作中,两件案件都经过了。

<a id="製品非依存の配布監査をubuntumacosで確認"></a>
## 在Ubuntu、macOS中查看非依赖产品分销评估

0c7b444的CI 46239525070分离npm轮的分布工作,原生候选人工作通过了两台OS。SDK 回应表的开始更新到现行审计。另一个CI 46239773895 包括未知的 C++ 回归测试在确认时正在运行。官方版本的全部适用性仍未确认。

<a id="c概要で未知データと宣言idを区別する回帰試験"></a>
## C++概述区分未知数据和声明ID的回归测试

如果您将相同的 ID 放在已知的替代曲名声明中,则拒绝,如果您将其放在未知的 meta 数据中,则 CI 会检查候选人的OSTFP 概述是否一致。SDK 的有限阅读操作,不确定未知字段的图表兼容性或保存。CI 46239773895的Ubuntu macOS本地工作,通过了与已知宣言的冲突拒绝和包括未知领域的候选人的概述一致。

<a id="cのspecial-tracks-id衝突検査を相互運用ciで確認"></a>
## C++ 中的 Special Tracks ID 冲突测试与相互操作的 CI 进行验证

候选人将Core的Special Tracks个人资料和每个声明的ID与主题范围曲名、lyrics、track、note等的Core声明相匹配。在 CI 46239525070 的 Ubuntu 和 MacOS 两项工作中,确认了 TypeScript 生成候选人的阅读和替代曲名重复个人资料 ID 并拒绝重新计算 Manifest 的输入。全Core宣言的覆盖检查将继续工作。与CI的npm 轮分发工作正在此记录时进行。

<a id="共通編集操作の名称とabiの位置付けを明確化"></a>
## 共同编辑操作的名称和ABI的位置明确

OSTF Tools 草案和 SDK 指南将其列入操作名称,并将尺寸添加和笔记分配的个别 IID 列为与先前草案相匹配的路径。共同的提议转移为新操作的入口,现有识别和公开信号保持。进行了差异检查。

<a id="sdkと適合検証を製品非依存に統一"></a>
## SDK 和符合性验证与产品不依赖的统一

随后,Studio专用适配器接收程序被删除,分销验证器的产品分辨率和旧产品专用报告的阅读分区被删除。若要重新验证旧报告,则使用其生成时的验证器。测试和样品的主机扩展使用示例名称空间,保持SDK的公开信号,OSTF的计划和现有文件中的任何主机扩展处理。开发计划和发布条件是标准合同和独立主机相互运营的标准。我检查了两个改编的JavaScript的结构和Git的差异。接下来,我们将查看现行分配审查的CI结果。

<a id="c-score概要にspecial-tracksの読取と参照解決を追加"></a>
## 在 C++ Score 概述中添加 Special Tracks 阅读和参考解决方案

lyrics·语音科拉斯的声明顺序获取, lyrics 文档和语音响应、语音的轨道和语音科拉斯的声明相匹配。TypeScript 生成候选人共同输入,Ubuntu MacOS 的 CI 46239154777 通过了无压缩、Deflate 阅读和未解决的角落参考拒绝。整个分数的ID冲突和歌曲事件的意义测试在这个C++概述的验证范围之外。

<a id="cで主旋律トラックと主要歌詞文書を解決"></a>
## C++ 解决主旋律 track 和主要 lyrics 文档

将 primaryMelodyTrackId 和 primaryLyricDocumentId 添加到候选人的评分概述中,并将其与已宣布的 ID 相匹配。更新 Manifest 黑客的输入,如果没有参考点,则返回 SDK.UNRESOLVED_RESOURCE。修复了考试的hashlib进口缺陷,并从直前的内容恢复了编辑时暂时空白的CI文件。修正后,在CI 46238810857上,Ubuntu MacOS的原始测试通过了。特殊轨道的C++概述将是未来目标。

<a id="macosでもネイティブsdkの候補ostfp読取を検証"></a>
## macOS 查看原始 SDK 的候选人OSTFP 阅读

在Ubuntu和macOS都运行了相同的原住民候选人工作,并在CI 46238151086取得了成功。在 macOS 中,使用OpenSSL 3以CMake构建C++ Reader,并测试了存储和Deflate候选人的OSTFP概述和Manifest黑客不一致的拒绝。在Rust中,通常的测试和TypeScript生成候选人的相互操作进行了。将 macOS 的实验记录添加到两种语言的对话表中。

<a id="c-readerがzipとして正常なscoreのハッシュ不一致を拒否"></a>
## C++ Reader 拒绝像 ZIP 那样正常的 Score 黑客不一致

添加空白到候选人Score,保持JSON内容,并创建更新Deflate和ZIP CRC的输入。Manifest的Score SHA-256没有更新,Linux的C++ Reader没有返回SDK.INVALID_MANIFEST并输出概述。GitHub Actions 46237998121的原始测试通过了。

<a id="linuxでcパッケージreader全体をビルド実行"></a>
## 在Linux上构建和运行全 C++ 包Reader

在Ubuntu的CI 46237822887中,使用JSoncons 1.5.0的固定命令、系统zlib、OpenSSL 3构建了CMake的Reader和例子。TypeScript 创建的候选人OSTFP 和其成员的字体保持Deflate 重新压缩版下载,并将版本、曲名、PPQ、轨列表和剪辑数量与旧Score相匹配。编辑和全部意义的检查在这些证据范围之外。

<a id="cの素材識別をopenssl-3でlinuxに接続"></a>
## 使用 OpenSSL 3 连接到 Linux 的 C++ 资产识别

在 C++ 的任何包 Reader 配置中,选择 Windows 的 CNG 和其他 OpenSSL Crypto 环境。在Ubuntu的CI 46237621338空白、二元16 MiB超過SHA-256、TypeScript生成候選人OSTFP的Score 成員一致,錯誤的長度和拒絕的黑客確認。包括 jsoncons 和 zlib 的CMake 包 Reader 整个 Linux 构建未执行。

<a id="linuxでc17とtypescript候補ostfpのzip読取を照合"></a>
## 在Linux中使用C++17和TypeScript候选人OSTFP的ZIP阅读

在Ubuntu CI 46237391416中,C++17的ByteSequence和存储的ZIP测试进行了,并通过了TypeScript生成候选人的OSTFP的原始Byte保持,本地和中央目录,CRC异常和输入上限测试。在Linux中确认的范围是可携带的ZIP层,使用Windows CNG和外部JSON依赖的Manifest验证不适用于此工作。我在反应表中记录了实验。

<a id="linuxでrustプレビューとtypescriptの候補ostfpを照合"></a>
## 在Linux中使用Rust预览和TypeScript的候选人OSTFP

在 Rust 1.85.1 中,有 18 次常规测试和 1 次单独的互动测试成功阅读了 TypeScript 生成的候选人OSTFP。候选人保持ZIP,评分概述,准备会议的Visit路线,包装证据确认。GitHub Actions 的 Rust Jobs 141265607202 已被列入相应表中。此前的委员会9ce59b3的隔离分配审查也通过了Ubuntu和macOS,确认了评论的Score提取和未列出的路径拒绝。

<a id="レビュー抽出後の修正と候補移行を通しで確認"></a>
## 评论提取后通过修正和候选转会确认

提取了转移保留的Score,在测试中明确和修正了意图的声音,并创建了一个新的OSTFP,更新了Score束缚的SHA-256。在两SDK中,重新规划已成为适用,转向草案、候选人、歌曲参考的重新审查、修正版ZIP的完整恢复确认。原来的不整合的ZIP工作也被保留了。Windows 的目标测试通过了两SDK。

<a id="移行診断からレビュー用scoreを取得する手順を整備"></a>
## 从过渡诊断中获得评论的Score的程序安排

开发者指南添加了计划移民的诊断位置、原始提取和编辑后重新检查的程序。在指定未列出的路径时,我将诊断修正为Score的常见声明,并确认Windows的CLI两者都无法产生输出。此案被添加到隔离分配审查中。

<a id="移行保留時にレビュー用score原本を抽出"></a>
## 在转移保留时,为评论提取Score原件

从 5.4.0 OSTFP 保留了转移的歌曲参考,以便在现有评论提取合同和CLI中获得Score的完整工作。在两SDK的对象考试中,确认了原始一致和提取上限。兩個Converter CLI 都報告了相同的Score 输入識別符,並確認了在 TypeScript CLI 中,已有的出力被上寫拒絕。隔离分配审计中添加了CLI的提取和上写拒绝。

<a id="歌唱参照の移行診断に実フィールドのjson-pointerを追加"></a>
## 添加 JSON Pointer 实场到歌曲参考转移诊断

在Lyrics 和VocalPerformance的未解决语音参考中,两个SDK的过渡前诊断指的是对象领域。在 Windows 中,TypeScript 构建和 SDK 都经过了对象测试,并确认CLI 转换器将返回 /tracks/0/clips/0/vocalPerformances/0/voiceId。此外,该预期也增加了隔离分配审计。

<a id="隔離converterで歌唱参照の移行拒否を検証"></a>
## 隔离转换器检查歌曲参考转换拒绝

5.4.0 使用 OSTFP 的未解决语音,转换器的计划移民和移民编辑将相同的资产识别、Score 通道诊断代码返回并添加到分布审计中保持输入而不产生输出的情况。通过了Windows的CLI验证和使用隔离SDK的Ubuntu macOS的CI 46236144103。

<a id="未解決の歌唱参照を54移行前に診断"></a>
## 5.4 转移前诊断未解决的歌曲参考

在转移之前,确定没有特殊轨道的 5.4.0 Core 和 OSTFP 与 Validator 相同的参考测试。未解决的参考被报告为语音参考 - unverified,在OSTFP中保持Score通道和诊断。TypeScript 构建和对象测试,Python 的全部 49 件都通过了。确认,在两SDK中将保留包装转换。

<a id="隔離validatorの歌唱参照回帰を両osで確認"></a>
## 隔离Validator的歌曲参考回归确认在两个OS

为 5.4.0 和候选 6.0.0 添加了独立文档和 OSTFP 用例，其中 Voice 无法解析且没有 Special Tracks。隔离安装的 npm 包与 wheel 验证器给出相同退出码、诊断阶段和诊断码。GitHub Actions 运行 46235513567 中的 Ubuntu 和 macOS 分发审计全部通过。SDK 覆盖表已记录这些实测结果。
