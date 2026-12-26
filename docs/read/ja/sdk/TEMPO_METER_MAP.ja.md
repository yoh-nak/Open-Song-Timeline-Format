# Coreのテンポ・拍子マップ

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TEMPO_METER_MAP.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](TEMPO_METER_MAP.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/TEMPO_METER_MAP.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TEMPO_METER_MAP.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/TEMPO_METER_MAP.ja.md)


DAWで曲の途中まで含むテンポレーンと拍子マーカーを表示するには、Python SDKの `read_core_tempo_meter_map` を使います。Core 5.4.0と6.0.0の `timeline.tempoChanges[]` と `timeline.meterChanges[]` を、元のスコアの Source Tickで取得できます。OSTFPでは、検証済みの `project.score.original.copy_bytes()` を入力に渡せます。

| 得られる情報 | 使い方 |
|---|---|
| `ppq` | 四分音符あたりのTick数 |
| `tempos` | 各 `source_tick` から有効な段階テンポ。BPMは十進JSONの値と等しい既約分数で返る |
| `meters` | 拍子の開始Tickと分子・分母。指定された `beat_groups` は分母の音価を単位としたグループ |
| `duration_ticks`、`bar_origin` | 保存された長さと小節番号の起点。省略されていれば `None` |

たとえばPPQ 480の曲で、テンポをTick 480で120から90.125 BPMに変え、拍子をTick 1920で4/4から5/8（2＋3）へ変えられます。テンポ点と拍子点は別の時刻に置けます。拍子やグループは表示の目盛りに使い、ノートのTickや音声フレーム換算には影響しません。

```mermaid
flowchart LR
    A["CoreのSource Tick"] --> B["テンポ点"]
    A --> C["拍子点と拍のグループ"]
    B --> D["各テンポ区間を積分して音声フレームへ"]
    C --> E["拍子・アクセントの表示"]
```

テンポ・拍子の両マップがTick 0から始まり、各マップ内で位置が重複せず昇順であることを検査します。判定できない入力にはSDKの診断を返し、既定のテンポや拍子は補いません。指定したバイト数と合計点数を上限にします。

Source Tickと音声フレームの換算には、同じ段階テンポを使う既存の `read_core_source_frame_positions` と `read_core_source_tick_positions` を使えます。反復展開後の演奏位置は別途Performance Planで解決します。

安定保証の対象はCoreの保存済みマップの読取です。任意のテンポ・拍子編集、曲中のMusicXML・SMFの全変更の入出力、テンポ曲線、外部クロック同期、メトロノームの再生は別の契約です。MusicXMLから冒頭テンポを取り込む既存の対応範囲は、変換のカタログで確認できます。

```sh
python -B examples/sdk/check_core_tempo_meter_map.py sdk/python/src
```

[公開APIリファレンス](API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [機能別の成熟度](../../../../sdk/features/maturity.ja.md#scope-core-tempo-meter-map) · [再現コード](../../../../examples/sdk/check_core_tempo_meter_map.py)
