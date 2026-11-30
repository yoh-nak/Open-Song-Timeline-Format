<a id="候補ostfpのタイトル変更と証拠再発行"></a>
# 修改候选 OSTFP 标题并重新生成验证记录

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-manifest-evidence.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-manifest-evidence.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-manifest-evidence.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](candidate-manifest-evidence.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/candidate-manifest-evidence.ja.md)



下面是包括Generation和Reproducibility两项证据的候选人 `input.ostfp` 以 `renamed.ostfp` 保存的例子。每个现有角色只指定一个新的ID。该文件的版本是OSTFP Manifest 2.0.0的候选人。

<a id="typescript--javascript"></a>
## 字体 / JavaScript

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

如果两种例子都有现有输出文件,则拒绝输入。如果你保留了旧的证据,结果 `reissued` 其中包含的各 `original` 请与原始角色和ID一起保存。Score、其他附加文件和资产的内容将保持原始比特。

[SDK API 参考](../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)
