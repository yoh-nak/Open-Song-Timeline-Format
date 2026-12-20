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
