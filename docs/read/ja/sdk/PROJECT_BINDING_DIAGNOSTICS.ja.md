# OSTFPの素材結合を検証する

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](PROJECT_BINDING_DIAGNOSTICS.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)


Manifestの `bindings[]` は、文書パス（`documentPath`）、リソース種別（`resourceKind`）、リソースID（`resourceId`）の組で識別します。同じ組は1回だけ宣言できます。同じ素材を複数の異なるリソースに参照させることはできます。

| 操作 | 重複した場合の契約 |
|---|---|
| 対応版のOSTFPを読む | `SDK.INVALID_MANIFEST` と、後から現れた行のJSON Pointer `/bindings/<index>` を返す |
| OSTFP 2.0.0を検証する | `validate_edition_ostfp` / `validateEditionOstfp` はコード、`manifest.json`、同じPointerを返す。開発版では `error_target_id` / `errorTargetId` で対象リソースIDを取得できる |
| OSTFP 2.0.0を開く前に確認する | `preflight_edition_ostfp` / `preflightEditionOstfp` の `findings` に対象IDと位置が入る。読込を止め、原本保持は利用できる |

表示メッセージは利用者に理由を説明するために使い、条件分岐にはエラーコードと構造化されたフィールドを使います。位置の番号はゼロ始まりです。重複する2行が同じ素材を指していても、異なる素材を指していても、どちらを採用するかSDKが推測することはありません。対象IDを特定できない場合、Pythonは `None` を返し、TypeScript・JavaScriptでは `errorTargetId` を省略します。

次の回帰試験では、旧OSTFP 1.4.0の読込と、OSTFP 2.0.0の検証・読込前確認を扱います。ネイティブABIの判定は、その公開契約と環境の証拠で別に確認します。

- [Python回帰試験](../../../../sdk/python/tests/test_bytes.py)
- [TypeScript・JavaScript回帰試験](../../../../sdk/typescript/tests/bytes.test.mjs)
- [公開API](API_REFERENCE.md#ostfp-host-inventory)
