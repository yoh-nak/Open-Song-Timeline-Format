<a id="ostfp曲名編集の参照更新例"></a>
# OSTFP曲名編集に伴う参照の更新

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-title-rebinding.md) [![日本語](../../../../images/nav/lang-ja.svg)](ostfp-title-rebinding.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-title-rebinding.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-title-rebinding.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/ostfp-title-rebinding.md)



ManifestがPortable DSP 1.0、Expression 1.0、Production 0.7の順に列挙し、前二者がともにProductionを参照するパッケージを想定する。各文書のScore参照は編集前のScoreのSHA-256と一致しているものとする。

1. 元パッケージを `previewOstfpScoreTitleEdit` または `preview_ostfp_score_title_edit` に渡して変更対象と確認対象を調べる。確認対象が空なら、各参照の更新後SHA-256は resultingSha256（Pythonでは resulting_sha256）に入る。同じ対象を指す参照は同じ更新後SHA-256を報告する。無圧縮ZIP32の出力バイト数と上限超過フラグも確認する。例えば入力が圧縮済みで、無圧縮出力だけが設定されたアーカイブ上限を超える場合、プレビューは出力長と超過を報告し、保存はリソース制限エラーを返す。
2. 元パッケージの識別子と新しい曲名を `replaceOstfpScoreTitle` または `replace_ostfp_score_title` に渡す。
3. 出力では各文書の `/score/sha256` が新しいScoreを指し、ExpressionとDSPの `/productionSha256` が更新後のProductionを指す。Manifestの文書ダイジェストは各更新後バイト列に対応する。ローカル素材のバイト列は保持される。

例えばExpressionに既存のレポートが含まれる場合、プレビューの確認対象に載るため、曲名を書き換える限定出力には進めない。この例は期待結果を示す。実行は未実施。

## 独立Coreで既存の副題を置換する例

Core 5.4.0の独立ファイルで、原本にある `"subtitle": "春"` を `"subtitle": "初春"` に変更する場合、まず previewCoreSubtitleEdit または preview_core_subtitle_edit で変更前後の値と識別子を確認する。その原本の識別子と新しい副題を `replaceCoreSubtitle` または `replace_core_subtitle` に渡す。期待する出力差分は文字列トークンだけで、空白や他のメタデータは保持される。原本に副題がない場合は未対応エラーとなる。この例は未実行。

OSTFPでは同じ入力からパッケージ原本の識別子を取得し、その識別子と新しい副題を `replaceOstfpScoreSubtitle` または `replace_ostfp_score_subtitle` に渡す。対応範囲内の同梱文書では、手順3と同じダイジェスト更新が適用される。保存前に previewOstfpScoreSubtitleEdit または preview_ostfp_score_subtitle_edit で副題の変更前後、影響を受ける参照、確認対象、該当する場合のZIP32出力容量を確認できる。この例は未実行。

独立Coreの Song が `{"title":"季節"}` なら、追加APIに空文字列を渡した場合の期待出力は `{"title":"季節","subtitle":""}` となる。この出力の識別子で削除APIを呼ぶと、期待出力は元のSongと同じになる。これは期待結果を示す例で、実行は未実施。

空文字列の副題を追加するプレビューは追加前を null（Pythonでは None）、追加後を空文字列として報告する。削除プレビューは逆の関係を報告する。OSTFPで追加・削除を保存する場合はパッケージ原本の識別子を使い、出力後の同梱文書とManifestの参照更新を確認する。

OSTFPで空文字列の副題を追加する前には previewOstfpScoreSubtitleAddition または preview_ostfp_score_subtitle_addition を使う。削除前には previewOstfpScoreSubtitleRemoval または preview_ostfp_score_subtitle_removal を使う。どちらも保存が必要とする確認対象を報告し、確認対象がない場合には無圧縮ZIP32の出力長と上限超過の有無も報告する。この例は未実行。
