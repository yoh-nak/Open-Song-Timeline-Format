<a id="schema-and-documentation-development-contract"></a>
# Maintaining schemas and documentation

[![English](../../../images/nav/lang-en.svg)](SCHEMA_AND_DOCUMENTATION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SCHEMA_AND_DOCUMENTATION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SCHEMA_AND_DOCUMENTATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SCHEMA_AND_DOCUMENTATION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../SCHEMA_AND_DOCUMENTATION.md)



## Preserve the exact baseline

The 5.4 archive contains 44 schemas, 19 of which form the current reference set. `baseline.lock.json` pins the actual files. Their identifiers and declared combinations remain the authority for implementing 5.4. Decision D6-101 adopts the identifiers for the 6.0 edition.

## SDK API declarations

The [public API index](../sdk/PUBLIC_API_INDEX.md) links each root TypeScript export, the SQLite subpath and every Python `__all__` entry to its declaration. To update it, run `node tools/check_public_api_index.mjs PATH_TO_TYPESCRIPT_JS PYTHON --write` with the repository's pinned TypeScript compiler. Running the command without `--write` compares the published index with the source. [Operation semantics and examples](../sdk/API_REFERENCE.md)

## Offline field reference

For the complete source edition, run `python tools/package_source.py --edition` in a Git checkout. The ZIP contains the specification, SDK sources, API guides, examples, tests, license notices and pinned 5.4 archive from one commit. Open `FILE_INDEX.md` in the extracted directory. Run `python tools/bootstrap_baseline.py` there to read links into the original 5.4 manuals and examples.

From the repository root, run the following commands with Python 3.11+ and Node.js 22+. Use a new output directory.

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs ostf-edition --candidate-public-layout
```

Open `ostf-edition/reference/index.html` in a browser. Select a schema, then search for a field name or a JSON Pointer. For example, open the OSTFP Manifest and find `/$defs/score/properties/version` to see the Score version constraint. Follow a `$ref` link to read the referenced definition offline. Parent objects list their required fields. Conditional branches have their own entries. The catalog identifies each page by byte length and SHA-256. The edition includes the 5.4 release archive for families inherited in their original format.

If you use the same index in Japanese, you will open the same index. Choose the target scheme, limit items, parents. `required`Please check the conditions and reference. The owner of the clock, the unit, and the reference meanings.[The standard text.](../spec/6.0/SPECIFICATION.md)I can check it.

The adopted master specification is `reference/ostf-5.4.0/docs/SPECIFICATION.md`; its complete manual contains earlier adopted normative bodies. The Japanese manual is an implementation guide. Examples illustrate a contract; they cannot override its normative timing, ownership, scope or state rules.

## When selecting a 6.0 change

Record the exact 5.4 rule, the motivating input and the intended difference in `spec/6.0/DECISIONS.md`. Identify whether the change is a clarification, optional extension, bug correction or incompatible representation change. Assign native family versions only after this distinction is clear. Do not publish guessed schema URLs as a working registry.

For an adopted change update the normative rule, relevant structural constraints, cross-document semantics, SDK behavior, conversion/loss description, capability claim and example together. Keep algorithms or evidence required to realize audio distinct from representations that merely describe them.

## Offline resolution

Implement schema loading through an explicit version-to-local-file registry. Schema `$id` and `$ref` strings are identities; they are not authorization to fetch a network resource. Preserve base URI and fragment resolution semantics and avoid replacing unknown references with an empty accepting schema. Resolve only available pinned inputs or return an explicit diagnostic.

Duplicate JSON keys, nonfinite values, numeric bounds, rational timing and bytes-versus-values identity require explicit SDK handling. JSON Schema validation covers structural constraints; package closure, reference targets, clocks, protected changes and freshness require semantic checks. A complete validator must not imply success for unimplemented semantic checks.

## Generating references

The baseline provides `tools/build_reference.py` and `tools/build_manual.py`. They target that release's files and section map. Read them before adapting their logic. Running an old generator in a new directory is not a 6.0 reference migration; do not overwrite the fixed reference tree or change historical text to match current implementation.

A new generator should take an explicit current-family registry and document map, produce stable anchors, link every public definition/field/constraint to a source, and keep normative source text separate from generated summaries. Generated-file counts measure coverage of declarations, not correctness or runtime capability. Mark generated output with its input identities and regenerate from those inputs.

## Documentation layers

| Layer | Responsibility |
|---|---|
| Normative specification | Exact observable meaning, clocks, ownership, failure and compatibility |
| Structural reference | Complete definitions, fields, constraints and references for selected schema versions |
| SDK API reference | Actual implemented public APIs, input/output/errors and version scope |
| Japanese / English manual | Tasks, integration paths, examples, limitations and migration explanations |
| Samples | Authored input/output fixtures and separately identified actual execution outputs |
| Evidence / status | What was run, exact environment, results and untested scope |

The first useful API reference should document the actual small SDK surface. Do not generate pages suggesting that all 17 conceptual SDK operations are implemented. Add detailed API documentation with each real implementation.

## Source licensing

The local fixed baseline remains under its included licenses. Link to external standards and official toolchain documentation; do not copy whole external manuals into this repository. New specification prose and new code follow `LICENSE-POLICY.md`.

## Comprehensive inherited materials

After local baseline preparation, the pinned release provides the [complete parameter reference](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PARAMETER_REFERENCE.md), the [complete integrated manual](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.md), the [Japanese manual](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.ja.md), and the [sample guide](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md) with its [machine-readable catalog](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLE_CATALOG.json). Preserve these as the inherited 5.4 references. Track draft changes in the 6.0 registry and decision log, and place new usage examples in the project-owned examples tree. Update reference, manual and examples together when a rule or supported operation changes.

## GitHub reader editions

Readers can choose English, Japanese, Spanish or Simplified Chinese on the overview, API reference and documentation directory. The published specification and release evidence remain the authoritative originals. Code fences, public identifiers, file names and diagnostic codes keep their spelling across the editions.

The four overview diagrams and the API landing pages are edited by language. For derived pages, update the reviewed terms in `tools/reader_text.json` and the affected translations in `tools/reader_catalog/`. Run `python tools/render_reader_editions.py collect tools/reader_catalog --pending artifacts/reader-pending.json` to identify missing segments and `python tools/render_reader_editions.py write tools/reader_catalog` to render them. Use `python tools/render_reader_editions.py check tools/reader_catalog` to detect stale editions. Run `python tools/check_reader_editions.py` to compare navigation, links, code and API entries. Future changes to the SDK use the existing public API index generation command first.

The overview, API use cases and outcomes, and specification entry text have editorial translations. The initial draft of longer reference and historical prose used the M2M100 418M model from the CTranslate2 conversion `michaelfeil/ct2fast-m2m100_418M` at revision `06bd83294674f3737eb929e501aa5beafaa229d8`. The checked-in dictionaries are sufficient to render the editions offline with Python. Review changes to quantities, musical terms and normative requirements against the original before accepting a translation.
