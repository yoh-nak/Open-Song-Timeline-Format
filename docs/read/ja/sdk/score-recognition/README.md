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

<a id="located-review-02"></a>
## 位置レビュー 0.2

[ソースツリーCLI](../../../../../sdk/score-recognition/review.py) · [再現性のある入力](../../examples/sdk/score-recognition/README.md#review-02)

0.1のオプトインの兄弟。 既存のクライアントは Bridge.py を保ちます。 ホストがコア候補を採用する前に、不確実なシンボルを表示する必要がある場合は、view.py を使用します。 パッケージのエクスポート、SDK ABI、またはスキーマの変更はありません。 このツールは、チェックアウトと既存のPython SDKに依存します。

~~~text
python review.py request SOURCE TYPE BARS
python review.py inspect SOURCE TYPE BARS RESULT
python review.py correct SOURCE TYPE BARS RESULT FIXES
python review.py stage SOURCE TYPE BARS RESULT FIXES APPROVAL
~~~

TYPE は、 electronic-pdf, scan-pdf または scan-png. 実証済みの実績を明示的に宣言する. A PDF ヘッダだけはスキャンを区別できません. bind リクエスト sourceType, オリジナル SHA-256, ページ 1、棒およびプロフィール ostf.score-recognition/0.2. 異なるタイプの同じファイルがレビューを無効にします。. エンジンはソースを解読しなければなりません. 同じサイズおよび JSON 限界として 0.1.

RESULTは、要求をエコーし、エンジン、バージョン、セルを0.1のように運び、マークオブジェクトをプラスします。 各必須マークには、セルと同じ座標と範囲でページ、ボックス、自信、選択があります。 利用条件 [] 不明な場合は、無位置測定や音声を省略しないでください。 利用可能な検索領域を最大ページ全体に指定します。 未解決測定で4つのセルプレースホルダーを供給します。 変形したワイヤデータは、音楽診断とは別に拒否されます。 構造的な選択肢は、最大8文字のほとんどの48文字の異なる非空のASCIIトークンです。 例えば、メートルはあるかもしれません ["3/4","4/4"]. 以下の表は、このコンバーターによって表すすべての値を指定します。

| 必須ID | 対応通訳 |
|---|---|
| レイアウト | 単一システム |
| メートル | 4/4 |
| キーキー | 0 (署名なし、書面による偶発的使用は適用されません) |
| mN.measure | エントリー |
| mN.voice | シングル |
| mN.beam | なし なし |
| mN.repeat | なし なし |

N は 1 から始まります。 これらのマークは、1つのシステム、一定のメートルおよびキーおよびper-measureの特性を記述します。 レポートの変更、部分的な対策、追加の音声、ビーム、およびサポートされていない値または未解決の代替として明示的に繰り返す。 出力を得るためにそれらを捨てないでください。

元の選択、エンジンの信任、有効な価値、訂正および正しいリターンの完全な項目のリストを点検し、正しい戻して下さい needsReview フラグ. 各ブロックの問題の診断はid、カテゴリ、コード、ページ、箱および支えられた価値を与えます. IDs 元のソースを参照して下さい. 順序はレイアウト、メートル、キーです、 measure/voice/beam/repeat 棒ごと, 書き込みビート. 空の選択肢は、未読、代替品があいまい、および下の単一の提案を収めます 0.8 low-confidence. 編集後でも、単一のサポートされていない値が優先されます. このしきい値は、校正精度の見積もりではなく、プレビュープロファイルの見直し方針です。

FIXESは {"resultSha256" の検索結果<raw RESULT SHA-256>","edits":{"meter":"4/4","m2.voice":"single"}}. 毎回完全な累積編集セットを提出してください。 ホストは、自信が低い値であることを明示的に確認することができます。 ビート編集は、完全な0.1イベントオブジェクトを使用します。 ソースが保証しない限り、サポートされたトークンを供給しないでください。 未解決の解釈は、コマンドが成功してもcanStage=falseと候補=nullを与えます。 それ以外の候補には、効果的なダニ、ピッチ、省略、提案された消化が含まれます。 承認のための全応答を提示します。ステージは、再び正確な応答を確認し、コアバイトのみを書き込みます。 承認は、署名ではなく、ローカルホストの同意です。 0.1 と同じ出力制限が適用されます。

<a id="eighth-pairs-03"></a>
## 8 組 0.3

次を指定して有効にします `review.py --eighth-pairs` 各操作の前に。 デフォルトは0.2のままです。 リクエスト、エンジン結果、修正、承認を一緒に再生します。 バージョン 0.3 はプロフィールを使用します `ostf.score-recognition/0.3` 同じ時計、ソースのアイデンティティ、検証ルール。 [測定された例](../../examples/sdk/score-recognition/README.md#eighth-notes).

1つの四半期ビートセルは、単一のビームペアを表すことができます。 ビート全体を修正するときに、この同じ選択形状を使用します。

~~~json
{"kind":"eighthPair","notes":[{"kind":"note","step":"F","octave":4,"accidental":"none"},{"kind":"note","step":"G","octave":4,"accidental":"none"}]}
~~~

正確に2つのピッチングイベントを書いて、ビートボックスと自信を共有します。 対応するmN.beam値は、ペアb1、ペアb2、ペアb3、またはペアb4で、そのビートにする必要があります。 ペアがない場合、どれも使用しないでください。 棒ごとのほとんどの1組。 影響を受けたビートとビームが解決したら、resolution.rhythm-conflict でステージングする不一致または追加のペアブロック。 再グループ化時に両方のフィールドを一緒に固定します。 未読のビートを空に保ちます。 ペア内のネストされたグループやレストはありません。

m1b2 を打つために、候補の行が持っている IDs m1b2.1 そして、 m1b2.2, sourceId m1b2および durationTick 240 で、 PPQ 480. 注文に誤って適用して下さい. コアノートはタイミングとピッチを保持します。. ビーム彫刻、書かれた綴りとイメージの証明のためのレビューを保って下さい. ノテーション無しか馬小屋 SDK エクスポートを追加。

<a id="long-rests-04"></a>
## ロングレスト 0.4

二分休符または4/4のサイレンスの完全なバーを一直線に揃えたため、操作の前に --long-rests を渡します。 replay.py で同じフラグを使用します。 これは、8対を含むostf.score-recognition/0.4を選択します。 デフォルトと--eighth-pairsは変更されません。 プロファイルの切り替え時にリクエスト、結果、修正、承認を再作成します。 [入力とチェック](../../examples/sdk/score-recognition/README.md#long-rests).

第3拍からの二分休符を選択または訂正する例は {"kind":"longRest","value":"half","startBeat":3}. Repeat it in both covered cells. A half starts at beat 1 or 3. A whole starts at beat 1 and repeats {"kind":"longRest","value":"whole","startBeat":1} in all four cells. Beat numbers are one-based within the measure. Use the same source box for cells referring to the same glyph. Never infer these choices from empty cells.

ホストはすべてのカバーされたレビューをレビューします IDs. 競合する解決された値の収量 event.rest-conflict ビートで. 解決されていない選択は元の診断を保ちます. 無効な開始は、タイプと形状が拒否されます。. 半分に全体を分割するには、コアバイトが同じままであっても、すべての4つのセルを交換し、新しいレビューを承認します。. 列は、各四半期にまだ1回前方. コアは、サイレントタイムを保存し、期間を追跡します. 書かれた休符グループを回復するためにレビューを続けて下さい. 新しいコアフィールドやパッケージエクスポートはありません。

<a id="mixed-eighths-05"></a>
## 混合された8hs 0.5

ostf.score-recognition/0.5 の replay.py または review.py 操作の前に --mixed-eighths を使用します。 このプロファイルは、0.4 を含み、1 つの混合ビートを追加します。. 古いリクエストは、その形状を保持します。 プロファイルを変更する際に要求、観察、補正、承認を再生します。

~~~json
{"kind":"mixedEighths","notes":[{"kind":"rest"},{"kind":"note","step":"F","octave":4,"accidental":"none"}]}
~~~

選択または完全なビート補正は、正確に1つのノートと書かれた順序で1つの残りを含まなければなりません。 ビームマークは、そのビートにビームペアを割り当ててはいけません。 半分は、ソースボックスと自信を共有します。 2つの候補の列は、sourceId と whileTick 240 を PPQ 480 で運ぶ。 サウンドコアノートは、実際のスロットの .1 または .2 のサフィックスを保持します。 ノートの更新の誤った状態だけ。 注文を逆転させると、アタックを240ティックで変更し、以前のレビューを無効化します。 書面による休符とスペルに関するレポートを保管します。 [Example](../../examples/sdk/score-recognition/README.md#mixed-eighths).

対象 [8hs の競合](../../examples/sdk/score-recognition/README.md#mixed-eighth-conflicts), スタッフグリッド 0.18 空のビート選択リストと自信 0. 音声ボックスは、その測定で対立したビートを覆います。 各ビートは、隣接したビートが修正された後も、独自のボックスを保持します。 測定箱は別々に残ります。 で の の に の で は に あります 。 [バルライン研究](../../examples/sdk/score-recognition/README.md#barline-review)、検出されたバリネットおよび音声証拠の混合されたビート ボックスの端は自身の測定でとどまります。 次のビートを維持しながら、未読に打ち勝つテストされた残りの最初の最後のビートの葉に欠落した茎またはフラグ。 ザ・オブ・ザ・ザ・ [ピッチ・ポジション・スタディ](../../examples/sdk/score-recognition/README.md#final-beat-pitch-and-position) 最初のシンボルがシフトしたときに同じ JSON フィールドを保持します。 単独で編集するイベント `voice.unread` そして、 `measure.unread` これらのマークが解決されるまでブロックします。 0.5のワイヤー フォーマットは変更されません。 新しい結果の消化に対する応答補正。
