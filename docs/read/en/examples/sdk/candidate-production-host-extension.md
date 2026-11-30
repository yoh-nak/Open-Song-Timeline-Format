<a id="候補ostfpのホスト拡張を保存する"></a>
# Save host extensions in a candidate OSTFP

[![English](../../../../images/nav/lang-en.svg)](candidate-production-host-extension.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-production-host-extension.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-production-host-extension.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-production-host-extension.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/candidate-production-host-extension.md)



The target is the OSTFP candidate with Production. For example, the host will manage it. `org.example.daw` Save the setting. Keep the length of the ZIP SHA-256 at the time you started editing and give the current ZIP at the time of confirmation. If the other editing is confirmed before, SDK `SDK.STALE_ARTIFACT` I return it.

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

`openedBytes` / `opened_bytes` ZIP at the beginning of editing.`currentBytes` / `current_bytes` The ZIP is clear.`limits` It is the reading limit set by the host. Just before you save the returned ZIP, make sure that the standard amendments have not changed in the host-party transaction. The host that offers Undo will keep the job prior to confirmation.

If you remove it,`removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` Give the same package, ID, name space and version. If you have an Expression or DSP that refer to the stored render, embedded evidence, and Production hash, a separate review is required.

[The API Reference](../../sdk/API_REFERENCE.md)

<a id="固定54のホスト拡張を移行前に確認する"></a>
## Check the fixed 5.4 host extension before moving.

If there is a host extension to Production with a fixed 5.4 OSTFP, the standard draft transition will turn the target document into review. by TypeScript. `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`In Python. `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` Using it, you can obtain the original ZIP ID and the Production original that is reviewed. Diagnosis `draft-production-review-required` Based on the document pass, the transfer agent can identify the object.

To advance the transition, the extension owners will check the score ID, modification, range, and external status. If you can confirm that the dependence is established with a new score, the host will `transferReviewedProductionHostExtension` or `transfer_reviewed_production_host_extension` In review time, the original ZIP and candidate ZIP ID, the subject name space and version, reviewed JSON pass and register. Depending on the results of the dependency confirmation, the owner hosts will be able to use the original payload or transfer the payload adapted to the candidate. Please keep the original ZIP and reviewed documents able to track the judgment results.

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

The two identifiers were obtained at the beginning of the review,`reviewedPayload` / `reviewed_payload` It gives the UTF-8 byts of the JSON object confirmed by the owner. The SDK will verify that there is a specified extension originally and that the candidate has the same name space and version group not registered. If any of the ZIPs have been changed, please review the current content again.
