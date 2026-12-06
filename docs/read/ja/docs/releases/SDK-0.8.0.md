<a id="sdk-080-release-candidate"></a>
# SDK 0.8.0 リリース候補

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.8.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.8.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.8.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.8.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.8.0.md)



この開発版ではTypeScript／JavaScriptとPythonのSDKに3つの操作が加わります。既存のOSTFファイルを引き続き利用できます。正式規格はOSTF 6.0.0です。

選択したクリップの区間に記録されたコントローラー、プレッシャー、ベンドなどのイベントを、元の時間軸で読み取れます。

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [MIDI](../../../../guides/ja/score.md#midi-messages)

手元のファイルをCoreの素材IDで照合します。スコアにハッシュがあればテイクの一致を確認でき、省略時には今回渡したファイルの識別情報を取得できます。

`inspectSuppliedCoreResource` · `inspect_supplied_core_resource` · [Daybreak](../../../../OVERVIEW.ja.md#standalone-media)

旧版の曲を開くエディターは、移行後も同じ録音をスコアの横に置けます。開発版のこのAPIは、変換に対応する曲について、単体のCore 5.4.0を読み取り、Core 6.0.0を返します。

`migrateCoreWithSuppliedResources` · `migrate_core_with_supplied_resources` · [Core 5.4 → 6.0](../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

C++とRustはプレビューを継続します。録音とプロジェクトの例はローカルファイルで検証しています。ネットワーク通信、音声のデコード、MIDIのリアルタイム再生はホストが担当します。

[効率的な交換](../../../../guides/ja/workshop.md#exchange) · [SDK API](../../../../../sdk/reference/README.ja.md)
