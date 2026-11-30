<a id="efficient-exchange-100の在庫要求を検査する例"></a>
# Efficient Exchange 1.0.0の在庫要求を検査する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/efficient-inventory-request.md) [![日本語](../../../../images/nav/lang-ja.svg)](efficient-inventory-request.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/efficient-inventory-request.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/efficient-inventory-request.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/efficient-inventory-request.md)



次のJSONをUTF-8で符号化し、inspectEfficientInventoryRequest または inspect_efficient_inventory_request に渡す。

```json
{"protocol":"OSTF-Efficient-Exchange","protocolVersion":"1.0.0","messageId":"request.1","operation":"inventoryRequest","payload":{"projectId":"project.1","limits":{"maxInventoryBytes":65536}}}
```

期待する結果は原本バイト列、メッセージID、プロジェクトID、宣言された上限。ダイジェストを省略したこの要求は、受信側に現在の凍結在庫を求める。SDKの検査自体は在庫の取得や公開を行わない。この例は未実行。

応答から取り出したBoundInventoryレコードのバイト列は inspectBoundInventory または inspect_bound_inventory に渡せる。例えば同じJSON内容でも、dataBase64が示す原本の空白を変えると、sha256もその原本に合わせる必要がある。valueの再直列化を使って照合することはない。この例は未実行。

ローカルに manifest.json だけがある場合は、その正確なパスとByteSequenceを対応付けてBoundInventoryの検査に渡す。原本の長さ・SHA-256・JSON値が一致すればManifestは verified、未提供のScoreは missing となる。この例は未実行。

照合済みScoreの音声リソース宣言がManifestの素材属性と一致する場合、該当バインディングの状態は matched-declaration になる。素材バイト列を供給していない場合でも、そのメンバーの状態は別途 missing として残る。この例は未実行。

在庫応答の全体を検査する場合は inspectEfficientInventoryResponse または inspect_efficient_inventory_response を使う。共通確認用データではManifestとScoreだけをローカルに供給し、素材は missing、リソース宣言は matched-declaration を期待する。この例は未実行。

6バイトのblobの末尾2バイトを要求する場合、offsetを4、byteLengthを2にする。inspectEfficientBlobRequest または inspect_efficient_blob_request で要求を検査し、その結果と応答をチャンク検査へ渡す。同じblobでも範囲が異なる応答は拒否される。この例は未実行。

6バイトのblobを [3,6) と [0,4) の順に受け取っても、3番目のオフセットの重複バイトが一致すれば assembleEfficientBlob または assemble_efficient_blob で組み立てられる。全体のダイジェストが一致した場合だけ結果を返す。この例は未実行。

ローカルに完全なblobがある場合は、検査した要求とそのblobを makeEfficientBlobChunk または make_efficient_blob_chunk に渡す。照合された元バイト列から要求区間だけを含む応答を生成する。組み立ての境界ケースは [共通確認データ](../../../../../sdk/fixtures/efficient-blob-cases.json) に記載した。実行は未実施。

fragmentRequestの選択子で documentPath を score.ostf、pointer を /song/title、purpose を context にすると、固定在庫内の曲名を参照用として要求できる。現在のSDKは要求の構文まで検査する。この例は未実行。

検査済みの要求と在庫にローカルScoreを添えて resolveEfficientFragment または resolve_efficient_fragment を呼ぶと、Scoreの /song/title の値と文書SHA-256を取得できる。配列に /tracks/01 を指定した場合は not-found になる。TypeScriptのソース実行テストで両方を確認済み。Pythonは未実行。

Scoreの /tracks/0 を選ぶ場合、entity に domain core、type track、実際のトラックIDを指定できる。応答の検査では選択子ごとに一つの結果または省略が必要で、同じ結果の重複は拒否される。TypeScriptのソース実行で確認済み。

検査済みの固定Scoreを受信側に提供すると、応答に含まれる曲名を原本と照合できる。応答の曲名だけを変更した例では value-mismatch になる。 /resources/0 の選択に対しては、対応が確認できた素材を依存一覧に載せる。TypeScriptのソース実行テストで確認済み。

BlobRecipeで abcdef のオフセット1から2バイトをcopyし、!をliteralとして連結すると、出力候補は bc! となる。入力全体・literal・出力のSHA-256をそれぞれ照合する。TypeScriptのソース実行テストで確認済み。Pythonは未実行。

proposeを inspectEfficientProposal または inspect_efficient_proposal で検査すると、結果在庫がある場合にレシピ出力の識別子がその在庫に属するかを確認する。結果在庫が未提供なら recipeOutputsChecked は false のままになる。TypeScriptのソース実行テストで両ケースを確認済み。

基準・結果在庫で素材のSHA-256が異なる場合、そのパスに対するreplaceと両方のSHA-256を宣言する。宣言がなければ在庫差分検査で拒否される。TypeScriptのソース実行テストで確認済み。

曲名だけを置き換える提案には /song/title を許可範囲として指定できる。原本と結果のScoreを両方渡すと、その差分を照合する。/song を保護した場合や、許可を /timeline のみに変更した場合は拒否される。TypeScriptのソース実行テストで確認済み。

在庫とManifest、Scoreだけを供給した場合、checkEfficientProposalResources は不足する素材識別子を返す。正しい素材を追加するとローカル検査が通り、同じキーに別のバイト列を置くと拒否される。TypeScriptのソース実行で確認済み。

提案内のレシピで結果Scoreをcopy、結果Manifestをliteralで供給できる。copy元が未提供ならそのSHA-256と長さが不足一覧に入り、正しい原本を加えると事前検査を続行する。TypeScriptのソース実行テストで確認済み。

ローカルの取引保持では、不足ありで登録した提案を同じ内容で再送しても同じ状態番号を返す。事前検査が通ると awaiting-host に進み、ホストの受理後に ready となる。破棄後に同じ提案を再送しても破棄済みの状態を返す。TypeScriptのソース実行で確認済み。

statusRequestの取引IDと提案SHA-256から保持済み状態を取得し、要求メッセージIDを inReplyTo に使って ProposalStatus を作れる。discardも同じ識別子を照合し、ホストが破棄を決めた後に状態を通知する。TypeScriptのソース実行テストで確認済み。

sequence 3 の discarded を保持しているときに sequence 2 の ready が届いても、状態は戻らない。sequence 3 の ready が届く場合は同番号の内容が矛盾するため拒否する。TypeScriptのソース実行で確認済み。

同じホスト名前空間のチェックポイントから破棄済み取引を復元すると、再送は保持済みの破棄状態を返す。受理済み取引の復元後には再検査とホスト受理が必要になる。TypeScriptのソース実行で確認済み。

参照ホストで受理済みの提案を適用すると、同じコミットキーの再送は保持済みの結果を返す。別の取引が古い基準を指定した場合は stale-base となり、現在の状態を保持する。TypeScriptのソース実行で確認済み。

コミット受領記録を検査するときは、元の要求と提案が固定した結果在庫のSHA-256を渡す。違う結果を指す applied は拒否され、outcome-unknown の診断を伴う unknown は結果が確定していないものとして保持される。TypeScriptのソース実行で確認済み。

現在の在庫と同じ名前空間でコミットのチェックポイントを復元すると、同じキーの再送には保存済みの受領記録を返す。記録されていないキーの復旧照会は unknown となる。TypeScriptのソース実行で確認済み。

共同チェックポイントをSQLiteに保存する際は、前回読み取った版を指定する。別の書き込みで版が進んでいれば競合となる。保存後に応答だけを失った場合は、新しい版に保存されているバイト列を照合して復旧できる。Node.jsのソース実行テストでデータベースの再オープンを含めて確認済み。
