<a id="score-recognition--experimental-json-interface-01"></a>
# 乐谱识别 · 实验性 JSON 接口 0.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/score-recognition/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/score-recognition/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/score-recognition/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/score-recognition/README.md)


[两种 PDF 读取器及验证](../../examples/sdk/score-recognition/README.md)

宿主使用独立识别引擎审查单声部单页，生成 Core 6.0.0 候选。Python CLI 不载入引擎，也无需解析 PDF。原始 PDF 和请求分开提交，原件、结果、更正和批准保存在 Core 外。已安装接口不变。

<a id="wire-contract"></a>
## 传输约定

使用 Python 运行 [bridge.py](../../../../../sdk/score-recognition/bridge.py) 并传入以下位置参数。BARS 后每个文件为无重复键的 UTF-8 JSON，最多 256 KiB。字段必填，不接受额外字段。成功向 stdout 输出一个响应。非零退出须丢弃输出。

* `request PDF BARS` 生成以下请求。PDF 以 %PDF- 开始，最大 16 MiB。BARS 是确认的首页完整小节数 1–16。桥接器核对头部和身份，引擎核验文件、页和布局。不得把细分四舍五入为整拍。
* `validate PDF BARS RESULT` 核对请求、来源和所有单元，按顺序返回待确认 ID。结构有效仍可有漏读拍。
* `preview PDF BARS RESULT FIXES` 更正后重算音高和时间，返回原始单元、事件、更正标记、引擎、请求、结果和候选的 SHA-256、速度及省略项。有歧义即停止。
* `stage PDF BARS RESULT FIXES APPROVAL` 仅在明确确认后提交完整预览。返回候选前重新计算，检查时效性而非身份认证。调用方控制采用。

study.pdf 请求示例

~~~json
{"profile":"ostf.score-recognition/0.1","sha256":"641e79130e4f36b87b089dad0a812810b87df83b9c2b251a77ef6e353acab8c7","page":1,"bars":2}
~~~

RESULT 含原样 request、engine 和 version（各 1–96 个 ASCII 字母数字或 . _ : -）及 cells。4/4 每拍一格，从 m1b1 到 m1b4，再到 m2b1。拒绝遗漏、重复、乱序或多余拍。ID 确定起点和时长。

~~~json
{"id":"m1b1","page":1,"box":[0.159375,0.15,0.21875,0.75],"confidence":1,"choices":[{"kind":"note","step":"F","octave":4,"accidental":"sharp"}]}
~~~

* box 为旋转后从左上角起算的左、上、右、下坐标，范围 [0,1]，宽高为正。漏读也需给出区域。confidence 为 [0,1] 有限值，不能自动批准。
* choices 含 0–8 个不同候选。空为漏读，多个为未确定，单个仍是提议。休止为 {"kind":"rest"}。音符用 A–G、八度 0–8，变音为 none、sharp、flat、natural。无调号或移调。同音名同八度的临时记号延续至下一记号或小节，休止不清除。
* FIXES 将已有 ID 映射到完整修正事件。无需更正时用 {}。确认者可另作解释。示例修正漏读的 F 和有争议的升号。

~~~json
{"m1b4":{"kind":"note","step":"F","octave":4,"accidental":"none"},"m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}}
~~~

PPQ 480，默认 120 BPM。音符 ID 对应单元格，休止只推进时间。报告保留音名与休止，Core 不含排版、识别证据或 Notation。原文件不变。其他节奏、弱起、多声、反复和多页需另用配置。

<a id="located-review-02"></a>
## 地点审查 0.2

[源树CLI](../../../../../sdk/score-recognition/review.py) · [▁可复制投入](../../examples/sdk/score-recognition/README.md#review-02)

选入兄弟会0.1分. 现有客户保持 Bridge.py. 使用 review.py▁当一个主机在通过 Core 候选前必须显示不确定的符号时. ▁没有软件包导出, SDK ABI 或分数计划变化 。 ▁这个工具依赖于取出和现有的Python SDK.

~~~text
python review.py request SOURCE TYPE BARS
python review.py inspect SOURCE TYPE BARS RESULT
python review.py correct SOURCE TYPE BARS RESULT FIXES
python review.py stage SOURCE TYPE BARS RESULT FIXES APPROVAL
~~~

TYPE是电子pdf,扫描-pdf或扫描-png. 明确声明出处. ▁一个 PDF 头无法区分扫描 。 请求绑定了源代码Type,原始编号SHA-256,第1页,栏和剖面符号ostf.score-councility/0.2。 具有不同类型相同的文件使复议无效. 引擎必须解码源. 尺寸和JSON的限制与0.1相同.

RESULT响应请求,并像0.1中那样携带引擎,版本和单元格,外加一个标记对象. ▁每个强制标记都有页面,框,信心和选择,其坐标和范围与单元格相同. 使用 [] ▁对于未知的,永远不要省略一个未定位的度量或语音. 提供最佳的搜索区域, 最多整个页面 。 ▁为每个未解决的措施提供4个单元格占位符。 错误的有线数据与音乐诊断被分别拒绝. 结构选择是显著的非空ASCII标志,最多48个字符,可达8个. ▁例如,测量仪可能具有 ["3/4","4/4"]. ▁下表指定了该转换器可代表的所有值。

| 强制性 ID | 支持的解释 |
|---|---|
| 版式 | 单系统 |
| 公尺 | 4/4 |
| 键 | 0 (没有签名, 书面意外事件仍然适用) |
| mN.measure | 完成( E) |
| mN.voice | 单人 |
| mN.beam | ▁无 |
| mN.repeat | ▁无 |

N从1开始. ▁这些标记描述了一个系统,一个恒定的度量衡和键,以及每个度量的属性. 报告变化、部分措施、额外声音、光束和重复明确作为不支持的价值观或未解决的替代品。 永远不要丢弃它们以获得输出 。

检查并更正完整物品清单,并附有原选择、引擎置信度、有效值、更正和 needsReview 旗帜. ▁对于每个封存问题诊断给出 ID, 类别, 代码, 页面, 框和所支持的值. IDs 参考原始来源. 顺序是布局 仪表 键 measure/voice/beam/repeat ▁每个栏,然后写出节拍. 空洞的选择产生未读取,替代方案模糊不清,下面只有一个提案 0.8 low-confidence. ▁一个没有支持的数值在编辑后优先. ▁此阈值是预览配置的检讨政策,而不是校正的准确性估计.

FIXES 实值 {"resultSha256":"<raw RESULT SHA-256>","edits":{"meter":"4/4","m2.voice":"single"}}. ▁每次提交完整的累积编辑集 。 ▁一个主机可以明确确认一个低信心值. ▁比特编辑使用完整的0.1事件对象. ▁除非来源授权, 绝不提供支持的代号 。 ▁未解决的解释给CanStage=false和候选者=null,即使命令成功. ▁否则,候选者包括有效的滴答、投出、遗漏和拟议摘要。 将整个回复提交批准。 阶段检查是否再次准确回复,▁只写出核心字节 。 批准是当地东道方的同意,而不是签名. 产出限制与0.1相同。

<a id="eighth-pairs-03"></a>
## 第八对0.3

选择使用 `review.py --eighth-pairs` ▁在每次行动之前。 缺省数仍为0.2. 重新生成请求,引擎结果,修正和批准一起进行. 0.3版本使用配置文件 `ostf.score-recognition/0.3` 和相同的时钟、源身份和验证规则。 [计量实例](../../examples/sdk/score-recognition/README.md#eighth-notes).

▁一个四分之一拍的细胞可以代表一对光束相对. ▁在修正整个节拍时使用相同的选择形状.

~~~json
{"kind":"eighthPair","notes":[{"kind":"note","step":"F","octave":4,"accidental":"none"},{"kind":"note","step":"G","octave":4,"accidental":"none"}]}
~~~

完全两起按书面顺序排列的事件 分享节奏和信心 相应的mN.束值必须是对-b1,对-b2,对-B3或对-b4来表示该节拍. ▁如果没有对, 则不使用 。 ▁每个酒吧最多一对 ▁一旦受影响者击倒并击倒了梁后,即与束.rhythm-相冲突进行不匹配或附加对接的块相接. 重新组合时将两个球场并列固定. 保持未读的节拍为空. ▁没有巢地组团 或停留在一对内。

▁对于击出M1b2,候选行有 IDs m1b2.1 财务报告和已审计财务报表 m1b2.2, sourceId ▁m1b2 和 (单位:千美元) durationTick 240 时间: PPQ 480. ▁按顺序应用意外. 核心笔记保留时间和投出. 保留梁刻、书面拼写和图像出处的审查. ▁无标记或稳定 SDK 添加导出。

<a id="long-rests-04"></a>
## 长期停留 0.4

半个休息时间或一个完全的沉默时间 4/4,通过 --long-rests ▁在操作前 review.py. 使用相同的旗号 replay.py. ▁此选择 ostf.score-recognition/0.4 包括第八对. 默认和 --eighth-pairs 不变. ▁在切换配置时重现请求、结果、修正和批准。 [投入和检查](../../examples/sdk/score-recognition/README.md#long-rests).

从第 3 拍开始的二分休止符选择或修正示例为 {"kind":"longRest","value":"half","startBeat":3}. Repeat it in both covered cells. A half starts at beat 1 or 3. A whole starts at beat 1 and repeats {"kind":"longRest","value":"whole","startBeat":1} in all four cells. Beat numbers are one-based within the measure. Use the same source box for cells referring to the same glyph. Never infer these choices from empty cells.

主办方审查所有涉及的问题 IDs. 确定的价值值相冲突 event.rest-conflict ▁在它的节奏中. ▁未解之取而作之之取而取之之之取以原诊也.. 无效的起始节拍、类型和形状被拒绝. 将整体分成一半, 替换所有四个单元格并批准新的审查,▁即使核心字节保持不变. ▁每行仍提前四分之一. 核心存储静态时间和跟踪持续时间. 继续审核,以恢复书面的剩余分组. ▁没有新的核心领域或一揽子出口。

<a id="mixed-eighths-05"></a>
## 混合八进制0.5

▁在每回放.py或review.py操作前使用-mixed-dothers来进行ostf.score-councilization/0.5. ▁这个简介包括了0.4并增加了一个混合节拍. 年长的要求保持其形状。 ▁在改变配置时重现请求、观察、更正和批准。

~~~json
{"kind":"mixedEighths","notes":[{"kind":"rest"},{"kind":"note","step":"F","octave":4,"accidental":"none"}]}
~~~

选择或完整的节拍更正必须包含准确的一注并按书面顺序进行休息。 光束标记不能给那节拍指定一对光束. ▁二分之一都分享源框和信心。 ▁两个候选行在PPQ 480上搭载出源Id和持续时间Tick 240. 发音 Core 注释保留其实际档次的后缀 1或 2. ▁只有注释更新意外状态 。 推翻命令会使攻击改变240个滴答,使之前的检讨无效. 保留报告 书面休息和拼写。 [Example](../../examples/sdk/score-recognition/README.md#mixed-eighths).

适用于 [相冲突 第八](../../examples/sdk/score-recognition/README.md#mixed-eighth-conflicts), staff-grid 0.18 返回空拍选择列表并信任 0 。 语音盒覆盖了这一度量中相冲突的节拍. ▁每节节拍即使在相邻节拍被修正后仍保留自有的收放箱. 量子盒仍为相分. ▁在那个... [巴林语研究](../../examples/sdk/score-recognition/README.md#barline-review),混合节拍盒在被检测出条形线上结束,声音证据则按自己的尺度保留. 被测试的休息后第一回拍上缺少一面干子或旗子会打出未读的叶子,同时保留下回拍. 密码 [投球和位置研究](../../examples/sdk/score-recognition/README.md#final-beat-pitch-and-position) ▁当第一个符号移动时,保持相同的JSON字段. ▁一个事件独自编辑后离开 `voice.unread` 和 `measure.unread` 屏蔽,直到这些标记解决。 0.5线条格式不变. ▁根据新结果摘要重新校正。
