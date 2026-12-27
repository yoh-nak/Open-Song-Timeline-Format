# 候補OSTFPのホスト拡張を保存する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-production-host-extension.md) [![日本語](../../../../images/nav/lang-ja.svg)](candidate-production-host-extension.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-production-host-extension.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-production-host-extension.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/candidate-production-host-extension.md)



対象はProductionを同梱した候補OSTFPです。例ではホスト自身が管理する `org.example.daw` の設定を保存します。編集を開始した時点のZIPのSHA-256と長さを保持し、確定時に現在のZIPを渡してください。別の編集が先に確定した場合、SDKは `SDK.STALE_ARTIFACT` を返します。

## TypeScript

```ts
const namespace = "org.example.daw";
const version = "1";
const context = { candidate: true };
const previous = await inspectOstfpProductionHostExtension(openedBytes, limits, namespace, version, context);
const base = await ByteSequence.capture(openedBytes, limits.maxArchiveBytes).identify();
const write = previous ? replaceCandidateProductionHostExtension : addCandidateProductionHostExtension;
const payload = new TextEncoder().encode(JSON.stringify({ toolOrder: ["scale", "velocity"] }));
const output = await write(currentBytes, base, limits, namespace, version, payload);
const saved = await inspectOstfpProductionHostExtension(output.copyBytes(), limits, namespace, version, context);
```

## Python

```python
import json

namespace, version = "org.example.daw", "1"
previous = inspect_ostfp_production_host_extension(opened_bytes, limits, namespace, version, candidate=True)
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
write = replace_candidate_production_host_extension if previous else add_candidate_production_host_extension
payload = json.dumps({"toolOrder": ["scale", "velocity"]}).encode("utf-8")
output = write(current_bytes, base, limits, namespace, version, payload)
saved = inspect_ostfp_production_host_extension(output.copy_bytes(), limits, namespace, version, candidate=True)
```

`openedBytes` / `opened_bytes` は編集開始時のZIP、`currentBytes` / `current_bytes` は確定直前のZIP、`limits` はホストが設定するSDKの読み取り上限です。返されたZIPを保存する直前にも、ホスト側のトランザクションで基準改訂が変わっていないことを確認します。Undoを提供するホストは、確定前のバイトを保持します。

削除する場合は、`removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` に同じパッケージ・識別子・名前空間・版を渡します。保存済みレンダー、埋込証拠、Productionハッシュを参照するExpressionやDSPがある場合は別途レビューが必要です。

[APIリファレンス](../../sdk/API_REFERENCE.md)

## 固定5.4のホスト拡張を移行前に確認する

固定5.4のOSTFPでProductionにホスト拡張がある場合、標準の草案移行は対象文書をレビューに回します。TypeScriptでは `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`、Pythonでは `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` を使うと、元ZIPの識別子とレビュー対象のProduction原本を取得できます。診断 `draft-production-review-required` の文書パスを基に、移行担当者が対象を特定できます。

移行を進めるには、拡張の所有ホストが、参照するScoreのID、改訂、範囲、外部状態を確認します。新しいScoreで依存が成立することを確認できた場合に限り、所有ホストが `transferReviewedProductionHostExtension` または `transfer_reviewed_production_host_extension` にレビュー時の元ZIPと候補ZIPの識別子、対象の名前空間と版、レビュー済みJSONを渡して登録します。依存確認の結果に応じて、所有ホストは元のペイロードを使うか、候補用に調整したペイロードを渡せます。元のZIPとレビュー対象文書は、判断結果を追跡できるよう保持してください。

```ts
const migrated = await transferReviewedProductionHostExtension(
  currentBaselineBytes, reviewedBaselineIdentity,
  currentCandidateBytes, reviewedCandidateIdentity,
  limits, "org.example.host", "1.0", reviewedPayload,
);
```

```python
migrated = transfer_reviewed_production_host_extension(
    current_baseline_bytes, reviewed_baseline_identity,
    current_candidate_bytes, reviewed_candidate_identity,
    limits, "org.example.host", "1.0", reviewed_payload,
)
```

2つの識別子はレビュー開始時に取得し、`reviewedPayload` / `reviewed_payload` は所有ホストが確認したJSONオブジェクトのUTF-8バイトを渡します。SDKは元に指定の拡張が存在することと、候補に同じ名前空間と版の組が未登録であることを確認します。いずれかのZIPが変更された場合は、現在の内容をレビューし直してください。

<a id="global-lane-audition"></a>

## グローバルレーンのTool試聴を保存・復元する

コードやスケールなどのグローバルレーンを選んで試聴する場合、ホストはレーンIDから専用の音源とFXの順序を引きます。レーンの音楽情報はCoreの既存項目に残し、試聴設定はProduction Sessionの `hostExtensions` に保存します。単体の `.ostf` で作業する場合、同じ設定はホスト側で管理します。

```mermaid
flowchart LR
  C["Coreのグローバルレーンと選択範囲"] --> H["ホストが試聴を開始"]
  P["OSTFPのProduction Session hostExtensions"] --> R["レーンIDから音源・FXを照合"]
  R --> H
  H --> I["割り当てた音源"]
  I --> F["FXを配列順に処理"]
  F --> O["ホストの試聴出力"]
```

既存の保存契約を使うホスト専用ペイロードの例です。名前空間 `org.example.lane-audition` と版 `1` はサンプル用です。レーンIDとスロットIDの対応は所有ホストが決めます。

```json
{
  "routes": [
    {"laneId": "harmony.chords", "instrument": "chord.keys", "effects": ["filter", "delay"]},
    {"laneId": "harmony.scales", "instrument": "scale.keys", "effects": ["gain"]}
  ]
}
```

| 項目 | 解釈 |
|---|---|
| `routes[].laneId` | ホストが定義する安定した識別子。表示名や画面上の位置に依存しません。同じレーンは一度だけ指定します。 |
| `routes[].instrument` | 音源スロットを解決する論理ID。ホストがプラグインや内蔵音源と対応付けます。 |
| `routes[].effects` | FXスロットの論理IDを処理順に並べた配列。空配列は音源のみです。異なるレーンはそれぞれ専用の処理経路を持ちます。 |

プラグインの実体、プリセットやバイナリ状態の解決はホストが担います。既存Productionデバイスを参照する実装では、デバイスの状態と素材の照合には既存の [デバイス列と状態の読込](ostfp-production-attachment.md) を利用できます。ファイルの絶対パスはホストのローカル設定に置きます。対応するレーンがない場合や、指定された音源・FXを解決できない場合も、保存済みの割り当てを保持します。サンプルはレーン単位で試聴の準備を止めます。

保存時は上記の追加・差し替えAPIを呼び、再オープン時は該当する拡張を読みます。Toolに試聴を許可するホストは、選択と試聴の開始・停止を別途管理し、解決済みの専用経路にだけ試聴イベントを送ります。通常のMIDIトラックやCC・Bend・ATはスコアに作成しません。既存の `track-tick-range` を対象とする試聴操作をグローバルレーン向けに流用する場合は、別の対象と能力の合意が必要です。

この例は、読込と割り当ての復元までを検証します。実機での状態適用・試聴や、他社ホスト間での論理IDの共通化は個別の検証が必要です。Productionのダイジェストに依存する他の文書がある場合は、既存の編集制約に従います。

```sh
python -B examples/sdk/global-lane-audition.py
```

[Python往復テスト](../../../../../examples/sdk/global-lane-audition.py)
