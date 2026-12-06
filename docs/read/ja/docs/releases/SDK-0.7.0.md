# OSTF SDK 0.7.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.7.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.7.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.7.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.7.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.7.0.md)



「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

SDK 0.7.0は両言語に音素の読み取り操作1件とイベント型1件を追加します。既存の呼び出しとファイルに移行作業はありません。規格はOSTF 6.0.0、C++・Rustは既刊のプレビュー範囲です。

結果はスコア上の開始順です。同じ開始位置に順序を指定する場合は、全イベントに異なる値が必要です。全件で省略した場合は表示用にファイル内の並びを保ち、発音順は未確定です。歌詞に読み方があっても、音素の時刻を記録していないクリップでは空の一覧が返ります。

`readCorePhonemeWindow` · `read_core_phoneme_window` · `CoreWindowPhoneme` · `core-phoneme-window`

[EN](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/en/score.md#phoneme-window) · [JA](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/ja/score.md#phoneme-window) · [ES](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/es/score.md#phoneme-window) · [ZH](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/zh/score.md#phoneme-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.py)
