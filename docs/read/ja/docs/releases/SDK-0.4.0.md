# OSTF SDK 0.4.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.4.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.4.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.4.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.4.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.4.0.md)



同じフレーズを繰り返す演奏で、何回目にどのテイクの音が鳴り得るかを調べられます。サンプルのメロディーは、1回目がMIDI 67、2回目がMIDI 60です。どちらも譜面では240 tickから始まります。演奏上の開始位置は240と960 tickです。

用途 `readCoreVisitNoteWindow` タイプスクリプトやJavaScriptで、または `read_core_visit_note_window` Pythonでは、資格のあるノートゲートは半開いたパフォーマンスタックウィンドウを覆います。それぞれのイベントには、 Visit ID、オリジナルのスコアノート、実際のパフォーマンスの間隔がハードカットまで付いている。Queries は、保存された Comp または、沈黙を含む、明確な per-Visit override を使用します。ツアー内の継続的なセクションは、閉鎖されたゲートを保有します。

- [スコア、グラフ、使用](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/en/score.md#visit-note-window) · [日本語](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/ja/score.md#visit-note-window)
- [OSTF エコシステムマップ: Lite、Core、OSTFP、ツール、および API エリア](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/OVERVIEW.md)」すべての5言語は、彼らが処理しているSTF文書や契約によってグループ公的入力をインデックスします。
- [実行例](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.4.0/examples/sdk/visit-note-window) · [API 言語による参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/sdk/reference/README.md)
- このリリースからファイルをダウンロードします。Node.js 22+ で実行する `npm install --offline ./ostf-sdk-development-0.4.0.tgz`」Python 3.11+ で実行する `python -m pip install --no-index ./ostf_sdk_development-0.4.0-py3-none-any.whl`.
- ZIP ソースには、仕様、例、グラフ、API、フィールド参照リソースが含まれています。JSON 検証は、試された承諾および配布パッケージを特定します。ダウンロードを比較する `SHA256SUMS.txt`.

これは、OSTF 6.0.0 のための追加 SDK アップデートです。既存のソースタック呼び出しは、現在のAPIを保持することができます。新しいリクエストは、スタンダルコア6.0.0、固定注文終了プラン、空の訪問部品をサポートしています。条件記録はその確率を維持します。クリップオプション、ライブ実現、MIDIデバイスのスケジュール、追加のDSPおよび外部オーディオエンジンは別々の作業に残ります。C++ と Rust は、以前のプレビュー表面を保持しています。
