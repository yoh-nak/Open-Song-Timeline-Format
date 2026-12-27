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

<a id="global-lane-audition"></a>

<a id="グローバルレーンのtool試聴を保存復元する"></a>
## Save and Restore Global Lane Tool Listening

If you choose a global lane such as a code or scale, the host will draw a dedicated sound source and FX order from the lane ID.The lane’s music information remains in Core’s existing item, and the listening setting is in the Production Session. `hostExtensions` Save it.Non-consolidated `.ostf` When working with the same configuration, the host will manage it.

```mermaid
flowchart LR
  C["Coreのグローバルレーンと選択範囲"] --> H["ホストが試聴を開始"]
  P["OSTFPのProduction Session hostExtensions"] --> R["レーンIDから音源・FXを照合"]
  R --> H
  H --> I["割り当てた音源"]
  I --> F["FXを配列順に処理"]
  F --> O["ホストの試聴出力"]
```

An example of a host-only payload that uses an existing storage contract.Namespace `org.example.lane-audition` Versions `1` is for sample.The lane ID and slot ID are supported by the host.

```json
{
  "routes": [
    {"laneId": "harmony.chords", "instrument": "chord.keys", "effects": ["filter", "delay"]},
    {"laneId": "harmony.scales", "instrument": "scale.keys", "effects": ["gain"]}
  ]
}
```

| The item | ⁇ |
|---|---|
| `routes[].laneId` | Stable identifiers defined by the host.It does not depend on the display name or the position on the screen.Specify the same lane only once. |
| `routes[].instrument` | Logic ID to solve the sound source slot.Hosts support plug-ins and built-in sound sources. |
| `routes[].effects` | Array of logical IDs of FX slots arranged in the order of processing.The empty array is only a sound source.Each lane has a dedicated processing path. |

The host is responsible for resolving the plugin’s entity, preset and binary status.In the implementation that refers to the existing Production device, the state of the device and the matching of the material are [Read device columns and ⁇](ostfp-production-attachment.md) ⁇The absolute path of the file is placed in the host's local configuration.If there is no corresponding lane, or if the specified sound source or FX cannot be solved, the saved allocation will be retained.The sample stops listening preparation in the lane unit.

When saving, call the above addition/replacement API, and read the applicable extension when reopening.If you want to listen to the tool, the host will manage the start/stop of the selection and hearing, and will only provide a trial event for the resolved route.Normal MIDI tracks, CC, Bend, and ATs are not created in the score.Existing `track-tick-range` If you want to use the hearing test for the global lane, you need to agree with the different subjects and abilities.

This example ⁇ s reading and allocation recovery.It is necessary to verify the logic ID between the hosts of other companies, such as applying and listening to the actual state.If you have other documents depending on the production digest, follow the existing editing ⁇ s.

```sh
python -B examples/sdk/global-lane-audition.py
```

[Python Round-trip Test](../../../../../examples/sdk/global-lane-audition.py)
