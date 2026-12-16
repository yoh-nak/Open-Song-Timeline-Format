# OSTF SDK 1.1.13

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.13.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.13.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.13.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.13.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.13.md)



SDK 1.1.13はOSTF 6.0.0向けの互換パッチです。SDK 1.0の安定した9操作と2つのC ABIの版を引き継ぎます。

付属の受入素材は独立した2つのWindows DAWのマスター収録を再現します。復旧、取り消し、別プロセスでの再オープンを照合します。第二のホストでは、本来音が鳴る区間内での有効化イベントも収録しています。

校正済みのコールバックトレースには、コールバックスレッドのDebug CRT確保・解放と、プロセス単位のI/Oカウンターを個別に記録しています。検証した再生区間では増加が観測されませんでした。物理出力とブロッキング待機は別途計測が必要です。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入試験が通過しました。公開配布物6点のサイズとSHA-256は検証記録と一致しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156) · [公開証跡](../../../../releases/receipts/SDK-1.1.13.json)

[受入フィクスチャ](../../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [API 参照](../../../../../sdk/reference/README.ja.md)
