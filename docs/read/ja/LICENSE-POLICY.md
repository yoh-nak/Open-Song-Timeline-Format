<a id="license-scopes"></a>
# ライセンスの適用範囲

[![English](../../images/nav/lang-en.svg)](../en/LICENSE-POLICY.md) [![日本語](../../images/nav/lang-ja.svg)](LICENSE-POLICY.md) [![Español](../../images/nav/lang-es.svg)](../es/LICENSE-POLICY.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/LICENSE-POLICY.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../LICENSE-POLICY.md)


`LICENSE` と `LICENSE-CODE` の本文はOSTF 5.4.0のリリースから引き継いでいます。継承資料と第三者のライセンスもそのまま適用されます。

| 対象 | 適用ライセンス |
|---|---|
| OSTF独自の規格草案、スキーマ・台帳の宣言、マニュアル、規格の例 | `LICENSE` に収録するCC0 1.0 |
| 独自のTypeScript・Python SDK雛形、コード例とテスト、プロジェクト設定、Pythonの作成・梱包ツール | `LICENSE-CODE` に収録するMIT |
| 両SDKで使うUnicode 15.0.0由来データ | 両方の配布物にUnicode License V3を収録する。 [Unicodeデータの通知](../../../sdk/python/UNICODE-LICENSE) |
| TypeScript／JavaScript SDKが利用するXMLパーサー | npm SDKはsaxesに依存し、saxesはxmlcharsを使用する。npmアーカイブに両方の通知を収録する。 [第三者通知](../../../sdk/typescript/THIRD-PARTY-NOTICES) |
| Instrument DSP Keys の C++ ヘッダー、設定例、プログラムと試験 | MIT、参照先 [license](../../../sdk/instrument-dsp/LICENSE) |
| Portable DSPの独立C++ライブラリ、コード例、テスト | MIT。`LICENSE-CODE` の写しを `sdk/portable-dsp/LICENSE` として収録 |
| CLAPサンプルの任意の依存関係 | 公式CLAP 1.2.7ヘッダーは別途取得します。[上流のMITライセンス](https://github.com/free-audio/clap/blob/1.2.7/LICENSE)が適用されます。ソースツリーにはヘッダーを同梱していません。 |
| ルートのガイダンス、プロンプト、開発指示 | CC0 1.0 |
| 固定した原典アーカイブとその内容 | 同梱された元のライセンスと告知 |
| 外部規格、ツールチェーン、OpenAIの文書 | 参考リンク。所有権やライセンス変更を主張しません |
| 今後追加する外部依存、プラグイン、モデル、音声素材、寄稿コード | それぞれのライセンス。追加時に確認し、告知を保存します |

スターターに記載したSDKパッケージ名は開発用の識別子です。レジストリでの名称の空き状況や予約を示すものではありません。ソースアーカイブに第三者のインストール済みパッケージ、モデルの重み、商用プラグインのコードは含まれません。グラフやアダプターの公開は、外部エンジンの使用許諾を与えません。

ソースコメントでは `SPDX-License-Identifier: MIT`、独自の規範文書ではCC0を示すことがあります。追加の際は適用範囲を保ち、継承物や外部資料にルートのライセンスを一律に適用しないでください。
