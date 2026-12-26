# OSTFPのオーディオクリップ編集

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/AUDIO_CLIP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](AUDIO_CLIP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/AUDIO_CLIP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/AUDIO_CLIP_EDITING.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/AUDIO_CLIP_EDITING.ja.md)


DAW上のオーディオクリップは、OSTFPではProduction SessionのAudio Regionとして保存されます。Python・TypeScript・JavaScriptのSDKは、元のPCM WAVを保持したまま、参照する素材の範囲または曲上の配置を変更する保存候補を作れます。

| DAWの操作 | 変更する値 | 保持する値 |
|---|---|---|
| 素材範囲をトリミング | 元のWAV上の `sourceStartFrame` と `sourceFrameCount` | 曲上の開始・長さ、チャンネル、既存フェード、WAV |
| クリップを移動 | 元スコアのSource Tickで `startTick` | 曲上の長さ、素材範囲、チャンネル、既存フェード、WAV |

SDKはレビューしたOSTFPの識別子と編集対象を照合します。PCM WAVのフレーム数、サンプルレート、保存されているチャンネル数を実ファイルと比較し、食い違う場合は保存候補を返しません。チャンネル数を省略できる入力ではWAVヘッダーで確認します。候補ではProduction Sessionと対応する参照ダイジェストを更新します。値が同じ場合は元のバイト列を返します。

```mermaid
flowchart LR
  A["OSTFPと編集対象のリージョン"] --> B["SDKで配置・WAV・参照を照合"]
  B --> C["移動または素材範囲の候補"]
  C --> D["候補を開いて確認"]
  D --> E["ホストが改訂を照合して保存しUndoを記録"]
```

安定保証の対象は、PCM WAVが解決済みで、デバイスを含まないProduction Sessionの対応リージョンです。空の対象リストを持つExpression・DSP付属文書へのダイジェスト更新や、明示レビュー付きの保存証拠の更新も、公開APIに記載した条件で利用できます。DAWの波形表示、ユーザーによる確定、クロスフェード生成、クリップの分割、タイムストレッチ、実時間再生は個別の操作です。

リポジトリのルートからSDKのTypeScriptビルド後に以下を実行すると、PythonとJavaScriptが生成した候補、保存・再読込、変更前へのUndo、48 kHzの参照PCMを照合できます。

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[公開API](API_REFERENCE.md#stage-a-native-audio-region-crop) · [機能別成熟度](../../../../sdk/features/maturity.ja.md#scope-native-audio-region-edit) · [Python・JavaScriptの照合手順](../../../../tools/check_production_wave_binding.py)
