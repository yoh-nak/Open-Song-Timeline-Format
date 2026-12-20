<a id="score-recognition--experimental-json-interface-01"></a>
# 楽譜認識 · 実験用 JSON インターフェース 0.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/score-recognition/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/score-recognition/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/score-recognition/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/score-recognition/README.md)


[2種類の PDF リーダーと検証](../../examples/sdk/score-recognition/README.md)

ホストは認識エンジンと原本を別に管理し、単旋律1ページを確認して Core 6.0.0 の候補を作ります。Python CLI に PDF 解析器は不要です。原本、結果、修正、承認は Core 外に保持します。SDK 宣言と形式の変更はありません。

<a id="wire-contract"></a>
## 通信仕様

Python で実行するファイル [bridge.py](../../../../../sdk/score-recognition/bridge.py) に以下の位置引数を指定します。BARS より後の各ファイルは重複キーのない UTF-8 JSON、最大256 KiB。必須項目以外は不可。成功時は標準出力に応答1件を返します。終了値が非ゼロなら出力を破棄します。

* `request PDF BARS` は次の要求を出力します。PDF は %PDF- で始まる16 MiB以内のファイル。BARS は確認済みの第1ページの完全小節数1～16。ヘッダーと同一性はブリッジ、妥当性と配置はエンジンが確認します。細分を拍に丸めません。
* `validate PDF BARS RESULT` は要求、来歴、全セルを検査し、未確定 ID を記載順に返します。形式検査の成功後も未読拍が残る場合があります。
* `preview PDF BARS RESULT FIXES` は修正後の音高と時刻を再計算し、元セル、確定イベント、修正、エンジン、要求、結果、候補の SHA-256、テンポと省略内容を返します。未解決なら停止します。
* `stage PDF BARS RESULT FIXES APPROVAL` は確認済みのプレビューと完全一致する内容を再検査して候補を返します。明示確認後のみ渡してください。同一性の確認は認証ではありません。採用は呼び出し側が管理します。

study.pdf の要求例

~~~json
{"profile":"ostf.score-recognition/0.1","sha256":"641e79130e4f36b87b089dad0a812810b87df83b9c2b251a77ef6e353acab8c7","page":1,"bars":2}
~~~

RESULT は要求の完全な複製 request、engine と version（各1～96文字、英数字と . _ : -）、cells 配列です。4/4 の各拍に1セル、m1b1～m1b4、m2b1 の順で、欠落・重複・順序違い・余分な拍は拒否します。ID は発音位置と長さを決めます。

~~~json
{"id":"m1b1","page":1,"box":[0.159375,0.15,0.21875,0.75],"confidence":1,"choices":[{"kind":"note","step":"F","octave":4,"accidental":"sharp"}]}
~~~

* box は回転後のページ左上を原点に左、上、右、下を [0,1] で指定します。幅・高さは正で、未読でも領域は必要です。confidence は [0,1] の有限値で、自動承認には使いません。
* choices は異なる候補0～8件で、空は未読、複数は未解決、1件も提案です。休符は {"kind":"rest"}。音符は A～G、オクターブ0～8、臨時記号 none、sharp、flat、natural。調号・移調は扱いません。記号は同じ音名とオクターブに小節内で継承され、休符で消えません。
* FIXES は既存 ID を完全な修正イベントに対応させます。不要なら {}。確認者は別の解釈も指定できます。下は未読の F と臨時記号の修正例です。

~~~json
{"m1b4":{"kind":"note","step":"F","octave":4,"accidental":"none"},"m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}}
~~~

PPQ 480、既定120 BPM。音符 ID はセル ID と同じで、休符は時間だけを進めます。綴りと休符は報告に残し、印刷配置・認識証跡・Notation は Core に含めません。元のスコアは変更しません。他のリズム、弱起、多声、反復、複数ページは別プロファイルが必要です。
