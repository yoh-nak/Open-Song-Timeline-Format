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
