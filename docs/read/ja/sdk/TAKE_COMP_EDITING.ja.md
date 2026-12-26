# 反復ごとのテイク選択・コンピング

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TAKE_COMP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](TAKE_COMP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TAKE_COMP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TAKE_COMP_EDITING.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/TAKE_COMP_EDITING.ja.md)


OSTFPでは、録音した素材をAudio Take Groupで管理します。Compは採用区間と、その再生に使うAudio Regionのまとまりです。Python・TypeScript・JavaScriptのSDKは、既に保存されたCompを、演奏順の中の特定の1回（Visit）に割り当てられます。

| 操作 | SDKへの指定 | 再読込時の動作 |
|---|---|---|
| この反復だけ別のCompを使用 | `stage_ostfp_audio_visit_comp_selection` にComp ID | 指定したVisitでそのCompを使用 |
| この反復だけ無音 | 同じAPIにPythonは `None`、JavaScriptは `null` | 指定したVisitで対象グループを無音にする |
| 指定を解除 | `clear_ostfp_audio_visit_comp_selection` | グループに保存された既定の選択に戻る |

TypeScript・JavaScriptではそれぞれ `stageOstfpAudioVisitCompSelection` と `clearOstfpAudioVisitCompSelection` を使用します。どちらもレビューしたOSTFPの識別子、Audio Take Group ID、Performance Plan ID、Visit IDが必要です。別の反復の指定、グループの既定値、Coreスコア、元の音声素材を保持します。同じ指定の繰り返しや、指定のないVisitの解除は元のOSTFPを返します。

```mermaid
flowchart LR
  A["Audio Take Groupと既定のComp"] --> B["対象のVisit"]
  B --> C["別のComp、無音、または指定の解除"]
  C --> D["変更後のVisitで使う素材を照合"]
  D --> E["ホストが候補を確認して保存・Undoを管理"]
  D --> F["不足素材を診断"]
  F --> G["正しい素材を結合し再検査"]
  G --> D
```

Compを切り替える場合と、解除で既定のCompに戻る場合は、対象Visitで新たに選ぶCompの再生区間に必要な素材の結合を確認します。不足時は `SDK.UNRESOLVED_RESOURCE` を返します。元のPCM WAVを供給できる場合は `bind_ostfp_production_wave` で保存済みの素材情報と照合して結合し、新しいOSTFPの識別子で再検査できます。

安定保証は、公開APIに記載されたProduction・Expression・Portable DSPの条件での有限Visitの選択に適用します。テイクの録音、テイクからの新規Comp作成、境界の自動編集、クロスフェードの生成、外部DAWでの実時間再生は個別の工程です。

TypeScript版をビルドした後、リポジトリのルートで次を実行すると、同じOSTFPに対するPythonとJavaScriptの選択・解除、素材の復旧、保存・再読込、Undo、48 kHz参照PCMを比較できます。

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[公開API](API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [機能別成熟度](../../../../sdk/features/maturity.ja.md#scope-audio-visit-comp-selection) · [再現試験](../../../../tools/check_production_wave_binding.py)
