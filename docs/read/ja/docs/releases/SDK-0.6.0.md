# OSTF SDK 0.6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.6.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.6.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.6.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.6.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.6.0.md)


歌唱エディターでサビを開き、どの音をひとつの音節で歌うか表示できます。この例ではD4からF4まで「Ah」を伸ばし、次のE4には歌詞がありません。

SDK 0.6.0は両言語に読み取り操作1件と結果型2件を追加します。既存の呼び出しはそのまま使えます。OSTF 6.0.0の公開済みフィールドとC++・Rustプレビューの対応範囲は従来どおりです。

`readCoreLyricWindow` / `read_core_lyric_window` · `CoreLyricWindow` · `CoreWindowAlignment` · `core-lyric-window`

この読み取りは元のタイムラインの保存済みCompを使います。Clip Choicesは未対応です。不正な区間、参照先の欠落、上限超過はSDKの診断で区別できます。発音の推定と歌声の生成は歌唱エンジンが担当します。

[選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window) · [選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/ja/score.md#lyric-window) · [選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/es/score.md#lyric-window) · [選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/zh/score.md#lyric-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [タイトル / JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.py)
