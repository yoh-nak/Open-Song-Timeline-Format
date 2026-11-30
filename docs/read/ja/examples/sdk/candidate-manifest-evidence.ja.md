# 候補OSTFPのタイトル変更と証拠再発行

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-manifest-evidence.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](candidate-manifest-evidence.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-manifest-evidence.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-manifest-evidence.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/candidate-manifest-evidence.ja.md)



以下はGenerationとReproducibilityの両証拠を含む候補 `input.ostfp` を `renamed.ostfp` に保存する例です。既存の役割ごとに、新しいIDを一つだけ指定します。対象文書の版はOSTFP Manifest 2.0.0の候補です。

<a id="typescript--javascript"></a>
## タイトル / JavaScript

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

両例とも既存の出力ファイルがある場合は書き込みを拒否します。旧証拠を保管する場合は、結果の `reissued` に含まれる各 `original` を元の役割とIDとともに保存してください。Score、その他の同梱文書、素材の内容は元のバイトを保持します。

[SDK APIリファレンス](../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)
