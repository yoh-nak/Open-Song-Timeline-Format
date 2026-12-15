# OSTF SDK 1.1.9

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.9.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.9.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.9.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.9.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.9.md)



SDK 1.1.9はOSTF 6.0.0向けのパッチ候補です。SDK 1.0の安定契約9操作とPackage C ABI 1を引き継ぎます。

Package Cは、同梱メンバーの欠落・重複、破損したアーカイブと版宣言、保存済みDSPレンダーのProduction照合値の欠落を報告します。ホストは原本を保持し、条件が揃えば個別に照合したスコアを読めます。

PythonとJavaScriptの参照ホストは必須プリセットの復旧後、互いが保存したOSTFPを開き直します。Windows・Ubuntu・macOSで保存とUndoのアーカイブ、プリセットと添付ファイルの識別情報、2回目の編集を照合します。

公開は候補と同じコミットの配布ワークフローと成果物照合が成功してから行います。独立CLAPバリデーターの時間計測も個別に確認します。

[SDK 範囲](../../../../../sdk/SCOPE.json) · [採用ガイド](../SDK_ADOPTION.md) · [API 参照](../../../../../sdk/reference/README.ja.md)
