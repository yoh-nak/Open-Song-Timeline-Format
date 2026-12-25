# Generation Exchange 1.1.0 · Candidate diagnostics

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/generation-validation/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/generation-validation/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/generation-validation/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/generation-validation/README.md)


[English](#validation) · [日本語](#validation.ja) · [Español](#validation.es) · [简体中文](#validation.zh)

<a id="validation"></a>
## Stable diagnostic contract

Use the inspected binding for one selected candidate to show missing outputs and unresolved dependencies before adoption. Retain the original bytes and inspect the cited evidence. An empty list means these checks found no issue. The host still decides whether to apply the candidate.

<a id="validation.ja"></a>
## 生成候補の検証の安定範囲

選択した1案の検査済みデータを渡すと、必須出力の欠落や未解決の依存関係を採用前に表示できます。元のバイト列を保ち、診断の参照先を確認します。空の結果はこの検査で問題が見つからなかったことを示します。候補を採用するかはホストが決めます。

<a id="validation.es"></a>
## Contrato estable de diagnóstico

Pase los datos inspeccionados de una propuesta para detectar salidas obligatorias ausentes y dependencias sin resolver. Conserve los bytes originales y consulte las evidencias. Un resultado vacío indica que estas comprobaciones no detectaron problemas. El anfitrión decide si aplica la propuesta.

<a id="validation.zh"></a>
## 稳定的候选诊断约定

传入已检查的单个候选数据，在采纳前查看缺少的必需输出和未解析的依赖项。保留原始字节并查阅诊断所指的证据。空结果表示这些检查没有发现问题。是否采纳仍由宿主决定。

### Python / TypeScript

```python
findings = ostf_sdk.validate_generation_candidate(binding)
for finding in findings:
    print(finding.severity, finding.code, finding.output_id, finding.evidence_index)
```

```ts
const findings = sdk.validateGenerationCandidate(binding);
for (const item of findings) console.log(item.severity, item.code, item.outputId, item.evidenceIndex);
```

Use the result of `inspect_generation_candidate_binding` or `inspectGenerationCandidateBinding`. Python returns a tuple of frozen diagnostics and TypeScript returns a frozen array of frozen records. Unused fields are None in Python or absent in TypeScript. Each diagnostic preserves the status. Output findings carry output and requirement IDs. Missing outputs carry the requirement ID alone. Indexes are zero-based within the corresponding evidence list.

| Order / 順序 | Code | Error / エラー | Warning / 警告 |
|---|---|---|---|
| 1 | missing-required-output | missing | — |
| 2 | context-projection | mismatch | unsupported |
| 3 | resource-binding | unbound, undeclared | — |
| 4a | output-selection | required and unresolved | optional unresolved or unsupported |
| 4b | output-coverage | — | required complete coverage unverified |
| 4c | audio-dependency | unresolved or inconsistent | unsupported |
| 4d | score-dependency | unresolved or inconsistent | unsupported |

Base context precedes active context. Repeat 4a–4d per output in source order. Preserve evidence order, including positions skipped for successful checks. The stable contract covers this mapping for inspected evidence. Discovery of new dependency kinds, schema completeness, generator behavior, audio quality and adoption remain outside the guarantee. SDK 1.1.27 callers need no migration. Keep the original SDK 1.0 release scope unchanged.

基準コンテキスト、アクティブコンテキストの順に検査し、出力ごとに4aから4dを繰り返します。証拠番号は正常な項目を含めた元の一覧での位置です。安定範囲は検査済み情報から診断への変換です。未知の依存関係の発見、スキーマ全体の適合性、音質、採用処理は含みません。

### Replay / 再現手順

```powershell
$env:PYTHONPATH = "sdk/python/src"
npm --prefix sdk/typescript run build
python examples/sdk/generation-validation/check.py
node --test examples/sdk/generation-validation/check.mjs
```

[Python](../../../../../../examples/sdk/generation-validation/check.py) · [Node.js](../../../../../../examples/sdk/generation-validation/check.mjs) · [Shared cases](../../../../../../examples/sdk/generation-validation/cases.json) · [Original candidate](../../../../../../examples/5.4/12-generation-candidate.ostfp)

Windows x64, CPython 3.12.14 and Node.js 24.19.0, sdk-v1.1.27 source and develop. The original candidate yields zero findings. Four altered publications fail during inspection (sequence, job, request digest, output list). The 16 shared cases inject inspection evidence to isolate diagnostic behavior. They do not represent 16 real project archives. No live engine or DAW. Machine-assisted translations.
