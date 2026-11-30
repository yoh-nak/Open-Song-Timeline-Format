<a id="候補ostfpのタイトル変更と証拠再発行"></a>
# Cambiar el título de un OSTFP candidato y volver a emitir sus evidencias

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-manifest-evidence.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-manifest-evidence.ja.md) [![Español](../../../../images/nav/lang-es.svg)](candidate-manifest-evidence.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-manifest-evidence.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/candidate-manifest-evidence.ja.md)



A continuación, los candidatos que incluyen las pruebas de Generación y Reproducibilidad: `input.ostfp` El `renamed.ostfp` Un ejemplo para guardar. Para cada función existente, especifica sólo un nuevo ID. La versión de este documento es el candidato del Manifiesto OSTFP 2.0.0.

<a id="typescript--javascript"></a>
## Título / JavaScript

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

Si ambos ejemplos tienen archivos de salida existentes, se niega a escribir. Si se conservan las antiguas pruebas, los resultados `reissued` Todos los que están incluidos `original` Conserva el papel original y el ID. El contenido de Score, otros documentos y activos que se encuentran en el paquete mantendrá el bito original.

[SDK API Referencia](../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)
