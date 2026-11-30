<a id="固定した継承元"></a>
# 固定したOSTF 5.4.0の継承元

[![English](../../../images/nav/lang-en.svg)](../../en/baseline/README.md) [![日本語](../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../images/nav/lang-es.svg)](../../es/baseline/README.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/baseline/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../baseline/README.md)



`OSTF_5.4.0_GitHub_Release.zip` は、この会話で作成・保存された正式版用配布物の元のバイトです。内容を6.0へ書き換えていません。

- 元の版：5.4.0
- 元のバイト数：6,177,555
- SHA-256：`49e3e9dcc372a83603fc52383598c9429e90b94d8cd3d88e2c84fc2718f7d1cd`
- 外側の収録ファイル：89
- 現行スキーマ：19／収録スキーマ：44
- 旧5.3の完全アーカイブを内包し、その中に以前の版の資料も保持
- 元の公開方針：文書仕様として公開、動作検証・スキーマ検証未実施

公開先として指定されたリポジトリは [オープン・ソング・タイムライン・フォーマット 5.4](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4) です。この開始セットではリモートのコミットやタグを取得したという主張はしていません。上記ZIPのハッシュが参照元の正確な識別子です。

展開するには、開始セットのルートで次を実行します。

```text
python tools/bootstrap_baseline.py
```

展開先は `reference/ostf-5.4.0/`。先に読む資料は次のとおりです。

1. `docs/SPECIFICATION.md`
2. `docs/SDK_CONTRACT.md`
3. `docs/IMPLEMENTATION_PROFILES.md`
4. `docs/PACKAGE_AND_MIGRATION.md`
5. `docs/EXAMPLES_GUIDE.md`
6. 作業対象のスキーマと規範文書

`docs/COMPLETE_MANUAL.md` には採用された以前の規範本文も統合されています。最初から全文を会話へ読み込まず、対象の定義・見出しを検索します。`docs/COMPLETE_MANUAL.ja.md` は日本語の実装ガイドです。

5.4の記述に疑問が見つかった場合、元ファイルは保持し、6.0側の判断記録に根拠を残します。旧資料を変更して矛盾がなかったように扱いません。
