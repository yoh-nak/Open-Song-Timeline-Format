<a id="validatorでostfとostfpの診断を読む"></a>
# Read OSTF and OSTFP validator diagnostics

[![English](../../../../images/nav/lang-en.svg)](validator-diagnostics.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/validator-diagnostics.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/validator-diagnostics.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/validator-diagnostics.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/validator-diagnostics.ja.md)



Run the development SDK that deals with fixed 5.4 and 6.0 candidates in an installed environment. The npm and Python versions can be started with the same command name. If you check both, use the same input in each installation environment.

```sh
ostf-validate --auto-core score.ostf
ostf-validate --auto project.ostfp
```

Single Score is JSON text, and the package determines the version from Manifest within ZIP. If the version is known, the fixed version. `--core` Or only the file name, the candidate. `--candidate-core` or `--candidate` Use the same test directly.

```mermaid
flowchart TD
    Input["単体Score または OSTFP"] --> Read["入力を制限付きで読み取る"]
    Read -->|読み取り失敗| Io["input"]
    Read --> Detect["JSON本文またはManifestで版を判別"]
    Detect -->|判別失敗・未対応版| Format["format-detection"]
    Detect -->|固定5.4| Baseline["固定版の検証"]
    Detect -->|候補6.0| Candidate["候補版の検証"]
    Baseline --> Report["診断と終了コードを確認"]
    Candidate --> Report
```

<a id="audio-modelの診断と保留render"></a>
## Diagnosis and retention of Audio Model

`ostf-validate --audio-model --auto project.ostfp` The Render is issued for the diagnosis location and absence of the prediction of the Audio Model. You can also see both SDK API examples.[Use of Audio Model.](ostfp-audio-model.md#candidate-ostfp-200)

<a id="診断の例"></a>
## Examples of diagnosis.

The following two are the same files transferred to the isolated installed npm and Python version and verified the same JSON with end code 1.

**Projects Core `6.0.0-draft.1` The `--auto-core` If you give it.**

```json
{
  "reportVersion": 1,
  "stage": "format-detection",
  "diagnostics": [],
  "error": {
    "code": "SDK.UNSUPPORTED_FORMAT",
    "message": "Expected an OSTF Core 5.4.0 or 6.0.0 Score."
  }
}
```

Check the version used by the creator. When making a draft file in a candidate format, use the corresponding Converter transition operation.

**The candidate core. `ppq` If it is 0.**

```json
{
  "reportVersion": 1,
  "stage": "candidate-core",
  "diagnostics": [],
  "error": {
    "code": "SDK.INVALID_STRUCTURE",
    "message": "Expected song.title and integer ppq in [1, 960000]."
  }
}
```

This entry is identified as a candidate version. Created by `ppq` Repair to valid values and re-test. The candidate in OTP. `SDK.INVALID_MANIFEST` If it comes out, check the version of the document, reference to Score Production, and SHA-256 . Diagnosis and automatic treatment. `stage` and `error.code` Use it, for people. `message` We use it to verify details.

If you want to see the candidate's Score's Horus does not exist. `SDK.UNRESOLVED_RESOURCE` I return it. The single score stage. `candidate-core`In the OSTF. `candidate-package` is . Even if the form of the declaration is in accordance with the scheme, the actual Vocal must be defined. Created by Horus. `memberTrackIds` Please attach the Vocal ID in the same Special Tracks.

Interchange Source of the Single Score. `SDK.UNRESOLVED_RESOURCE` When I go out,`interchange.sources[].resourceId` ID that responds. `resources` Make sure you are there.`SDK.STALE_ARTIFACT` When it comes out, source and resource declaration. `sha256` I agree with it. The asset SHA-256 test itself verifies the OSTFP that binds the asset.

<a id="midiテイクの選択を確認する"></a>
## Check the choice of MIDI take.

Apps can run the same check on a standalone Score through the Validation imports. These examples return diagnostics and leave the source file intact. [Edition and scope](../../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

```javascript
import { readFile } from "node:fs/promises";
import { validateCandidateCoreTakeGroups } from "ostf-sdk-development/validation";

const score = await readFile("examples/sdk/midi-take-selection.candidate.ostf");
console.log(validateCandidateCoreTakeGroups(score, 10000, 1000).diagnostics);
```

```python
from pathlib import Path
from ostf_sdk.validation import validate_candidate_core_take_groups

score = Path("examples/sdk/midi-take-selection.candidate.ostf").read_bytes()
print(validate_candidate_core_take_groups(score, 10000, 1000).diagnostics)
```

`ostf-validate --auto-core examples/sdk/midi-take-selection.candidate.ostf` So, while keeping the recorded clip, you can check the scoring that you have chosen for an unsound Comp. Copy the sample. `activeCompId` The `"absent"` If you change the Validator, the end code is 1. `unresolved-active-comp` I return it. The JSON Pointer `/takeGroups/0/activeCompId` is . The same score is stored with the same OTP. `--auto` If you are testing, diagnosis. `memberPath` It includes the score pass that is specified in Manifest.[The candidate score.](../../../../../examples/sdk/midi-take-selection.candidate.ostf)

In a fixed version of OSTFP with the same choice,`ostf-convert plan-migration project.ostfp` You can check the transfer. If the reference is terminated, the code will be 1 .`blockers` From each item. `path` and `pointer` What to do.`migrate-draft` It also ends at this stage, so you can keep the input and existing output files.

<a id="edition-package-validation"></a>

<a id="60-ostfpの診断をsdkから取得する"></a>
## Read 6.0 OSTFP diagnostics from the SDK

The SDK and CLI use the same 6.0 OSTFP checks. When a location is known, the report identifies the member name and JSON Pointer.

| The item | The content |
| --- | --- |
| `diagnostics` | Findings such as an unresolved take selection. |
| `error` | Code and message when validation cannot continue. |
| `errorMemberPath` / `errorPointer` | Member name and JSON Pointer for the error that stopped validation. The CLI includes either field when its location is known. |

For example, if the Reproducibility entry `resources[32]` belongs to a cycle, the diagnostic returns the member name and `/resources/32/dependencies` . When the number of findings exceeds 32, the same member gets an additional `SDK.RESOURCE_LIMIT` notice. The CLI exits with status 1 when it reports diagnostics.

When a cycle or unresolved dependency prevents opening the package, the CLI follows the published behavior and reports `"error": { "code": "SDK.INVALID_MANIFEST" }` . Details with locations appear in `diagnostics` . Rejected packages have no inventory output.

```javascript
import { readFile } from "node:fs/promises";
import { validateEditionOstfp } from "ostf-sdk-development/validation";

const input = await readFile("examples/6.0/a-path-into-the-chorus.ostfp");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const report = await validateEditionOstfp(input, limits);
console.log(report.diagnostics, report.error, report.errorMemberPath, report.errorPointer);
```

```python
from pathlib import Path
from ostf_sdk.validation import OstfpLimits, validate_edition_ostfp

data = Path("examples/6.0/a-path-into-the-chorus.ostfp").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
report = validate_edition_ostfp(data, limits)
print(report.diagnostics, report.error, report.error_member_path, report.error_pointer)
```

<a id="generation-context-validation"></a>

<a id="同梱した生成スナップショットを確認する"></a>
## Check the bundled generation snapshot

If the selected Generation Context does not exist, validation stops and identifies the bundled generation document and selection field.

```json
{
  "stage": "candidate-package",
  "error": { "code": "SDK.INVALID_MANIFEST" },
  "errorMemberPath": "generation.json",
  "errorPointer": "/activeContextId"
}
```

After the declarations pass validation, a missing snapshot binding or an unreadable ZIP produces a diagnostic pointing to the reference in the generation document. Check that reference, then check the binding in the Manifest and the ZIP it points to.

```json
{
  "memberPath": "generation.json",
  "pointer": "/contexts/0/projectResourceId",
  "keyword": "SDK.UNRESOLVED_RESOURCE"
}
```

Start with a working sample when investigating an incomplete input. [Example that builds the companion documents](../../../../../examples/sdk/full_companions.py)

<a id="音声compの端数フレームを確認する"></a>
## Check the audio comp end frame.

`ostf-validate --audio-take-groups --auto project.ostfp` So you can compare the stored output Region with the original Take. For example, if you allocate an asset of 100 frame to 3 Tick and only use 1 Tick in the center, the ideal starting position is 100/3 and end position is 200/3 frame. If you save the start 33 and length as a 34 frame, even if the gene and feed are consistent, there is a difference between the storage zone [33, 67) and the ideal zone.

This example of diagnosis `crop-phase-differs` is . Show output region. `pointer` within the diagnosis. `cropCheck.idealFrameRange` Please see them together.

```json
{
  "start": { "numerator": "100", "denominator": "3" },
  "end": { "numerator": "200", "denominator": "3" }
}
```

The molecule is a line of letters of 10 degrees. The end point is the frame coordinate of the original asset and does not include the end position. The diagnosis shows the difference between the two areas. Check the rounding method adopted by the host on the file creation side.

<a id="終了コード"></a>
## The end code.

| The end code. | Treated |
|---|---|
| `0` | The intended verification passed. |
| `1` | Identify or verify the form. by JSON. `stage`、`error`、`diagnostics` to record. |
| `2` | failure to read the file or error in using the command. The failure to read is JSON. `input`The error of use confirms the standard error. |

[Use of Validator.](../../sdk/README.md#ostfp-validator-cli) · [Adaptation and Adaptation of the candidate.](../../spec/6.0/CONFORMANCE_AND_VERSIONING.md#coremanifestproductionの版照合)
