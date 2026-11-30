<a id="候補ostfpのタイトル変更と証拠再発行"></a>
# Rename a candidate OSTFP and reissue its evidence

[![English](../../../../images/nav/lang-en.svg)](candidate-manifest-evidence.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-manifest-evidence.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-manifest-evidence.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-manifest-evidence.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/candidate-manifest-evidence.ja.md)



The following candidates include both evidence of Generation and Reproducibility: `input.ostfp` The `renamed.ostfp` Examples to preserve. For each existing role, only one new ID is specified. The document is the candidate for OSTFP Manifest 2.0.0.

## TypeScript / JavaScript

```js
import { readFile, writeFile } from "node:fs/promises";
import { replaceCandidatePackageTitleAndReissueEvidence } from "ostf-sdk-development";

const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const result = await replaceCandidatePackageTitleAndReissueEvidence(
  await readFile("input.ostfp"), limits, "New package title",
  { generation: "generation-v2", reproducibility: "claim-v2" }, 16_384,
);
await writeFile("renamed.ostfp", result.output.copyBytes(), { flag: "wx" });
```

## Python

```python
from pathlib import Path
from ostf_sdk import OstfpLimits, replace_candidate_package_title_and_reissue_evidence

limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=100)
result = replace_candidate_package_title_and_reissue_evidence(
    Path("input.ostfp").read_bytes(), limits, "New package title",
    {"generation": "generation-v2", "reproducibility": "claim-v2"}, 16_384,
)
with Path("renamed.ostfp").open("xb") as output:
    output.write(result["output"].copy_bytes())
```

If both examples have an existing output file, we refuse to write. If you have the old evidence, the result. `reissued` Each of them is included. `original` Save it along with the original role and ID. The content of the Score, other co-packed documents and assets keeps the original bit.

[SDK API Reference](../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)
