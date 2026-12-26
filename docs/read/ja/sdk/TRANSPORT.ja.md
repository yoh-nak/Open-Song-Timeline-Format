# 再生・停止・ループのフレーム制御

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TRANSPORT.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](TRANSPORT.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TRANSPORT.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TRANSPORT.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/TRANSPORT.ja.md)


DAW、OSTF Tool、オフライン処理が同じ再生区間を選べるよう、Python SDKの `plan_transport_block` は次のブロックで読む区間と、処理後の再生位置を返します。音声を出すホストも、画面なしで検証するスクリプトも同じAPIを使えます。

```mermaid
flowchart LR
  A["保存された反復・ジャンプ"] --> B["Performance Planで演奏順を解決"]
  B --> C["ホストがサンプルレートを決めて再生フレームへ変換"]
  C --> D["SDKが再生位置とループ区間から読み出し区間を計算"]
  D --> E["ホストが音源・DSP・音声出力を駆動"]
```

| 操作 | SDKへの指定と結果 |
|---|---|
| 再生・再開 | 現在位置と `playing=True` を渡します。戻り値の `spans` は順番に読む区間です |
| 停止 | `playing=False` で位置を維持し、ブロック全部を無音として返します |
| シーク | ホストが指定した再生フレームを `position_frame` として渡します |
| ループ | 開始を含み終端を含まない `(start, end)` を渡します。終端に到達したら開始へ戻り、必要な回数だけ区間を分割します |
| 曲末 | 残りを無音とし、`playing=False` を返します |

`spans` の要素は `(開始フレーム, フレーム数)` です。ブロック内の出力位置は各区間の長さを先頭から累積して求めます。ループ終端とブロック終端が一致する場合、次の位置はループ開始です。ループ終端以降をシーク先として明示した場合は、曲末へ向かって再生します。

たとえば再生位置3から7フレーム、ループ範囲 `[4, 8)` なら、フレーム3から5フレームと、フレーム4から2フレームを読み、次の位置は6になります。

```python
from ostf_sdk.core import plan_transport_block

block = plan_transport_block(3, 20, 7, playing=True, loop=(4, 8), max_spans=4)
assert block.spans == ((3, 5), (4, 2))
assert (block.next_frame, block.silence_frames, block.playing) == (6, 0, True)
```

このAPIが扱うのは、反復展開済みの演奏フレームです。保存された反復・ジャンプの解決には `inspect_score_performance_plan_route`、OSTFPで再生フレームに対応するスコア位置を取得するには `inspect_plan_source_ticks` を使います。ホストはテンポとサンプルレートの決定、音声出力、発音中のノートやDSP状態の復元を担当します。停止やシークで音源に送るイベント、コールバック内での使用、外部DAWとの同期にはそれぞれの検証が必要です。

リポジトリ直下で `python -B examples/sdk/check_transport_block.py sdk/python/src` を実行すると、1フレームずつ進む期待モデルと照合します。ブロック分割を変えても結果が同じかを確認できます。

[APIリファレンス](API_REFERENCE.md#plan-a-playback-frame-block) · [4言語の機能別成熟度](../../../../sdk/features/maturity.ja.md#scope-transport-frame-control) · [再現コード](../../../../examples/sdk/check_transport_block.py)
