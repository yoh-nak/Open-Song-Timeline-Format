# OSTF SDK 0.5.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.5.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.5.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.5.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.5.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.5.0.md)



同じ小節を2回演奏し、2回目だけリズムを休ませる譜面を、TypeScript／JavaScriptとPythonで読み取れます。1回目はメロディー1音と伴奏の候補2音、2回目は960〜1200 tickの別テイクのメロディー1音です。 [図解と実行例](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/ja/score.md#visit-parts)

用途 `readCoreVisitNoteWindow` あるいは `read_core_visit_note_window` は、単体Core 6.0.0のorderedFiniteプランでトラックごとに固定演奏や無音を選ぶPartに対応します。明示されたPartをプランの既定値より優先します。各Visitの全トラックが解決できれば既定値は省略できます。未確定のPartや解決できない既定値があると、クエリ全体が未対応形式の診断を返します。引数は従来どおり6個で、返すノートの項目も同じです。無音のプランでは空リストを返せます。次を確認してください。 `core-visit-part-note-window` 複数の SDK バージョンを統合する能力 [英語ガイド](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/en/score.md#visit-parts) · [API契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

- Node.js 22+ では、ダウンロードされたアーカイブをインストールします。 `npm install --offline ./ostf-sdk-development-0.5.0.tgz`.
- Python 3.11+ の使い方 `python -m pip install --no-index ./ostf_sdk_development-0.5.0-py3-none-any.whl`.
- ZIP ソースには、仕様、フィールドおよび API 参照リソース、イラストされたマニュアルおよび実行可能なサンプルが含まれています。JSONとSHA-256の検証は、この構造を特定します。

OSTF は 6.0.0 に留まります。C++ と Rust は、プレビュー API を保持しています。Live improvisation、Clip Choices、外部デバイススケジュール、追加のDSPエンジンは、新しいリクエストの外に残ります。
