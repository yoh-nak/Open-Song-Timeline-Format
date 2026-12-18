# Open Song Timeline Format 6.0

[![English](../../../../images/nav/lang-en.svg)](SPECIFICATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/SPECIFICATION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/SPECIFICATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/SPECIFICATION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/SPECIFICATION.md)


**Published specification · OSTF 6.0.0**

Issued from `d64393976ac76e5874f2ac4789f5e077de8994b3`. The release records the exact catalog and source bytes. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

Core 6.0.0 · OSTFP Manifest 2.0.0

This edition incorporates the written OSTF 5.4.0 release and the changes identified below. A reader may resolve every schema locally. An SDK or host declares support for the particular family, version and operation it implements. The edition number identifies the interchange contract independently of any SDK version.

<a id="multi-measure-rest"></a>

<a id="長休符の標準表現d6-113developで採用"></a>
## Standard multi-measure rests (D6-113, adopted on develop)

D6-113 adds a standard span code for multi-measure rests to Notation 1.0.0. This development amendment follows the published 6.0.0 edition. Apply the structural constraints below alongside the notation schema. Existing enumeration values and version identifiers remain unchanged.

[JSON Schema](../../../../../spec/6.0/notation-multi-measure-rest.schema.json) · [OSTF](../../../../../examples/sdk/notation-melody/native-multi-rests.ostf)

~~~text
notation.spans[]    kind = other    code = ostf:multi-measure-rest
start.measureId = first.id     start.offsetQuarter = 0/1
end.measureId = last.id        end.offsetQuarter = last.durationQuarter
eventIds = absent
~~~

A multi-measure rest MUST cover at least two consecutive complete measures in written order within one part. Start at zero in the first measure and end at the actual duration of the last. Resolve measure IDs and count by measure order, never by parsing IDs, printed numbers or playback visits. Groups in a part MUST NOT overlap.

Each measure MUST retain a full-measure rest in every voice and contain no notes, grace notes, divided rests or tuplets. Exclude pickups and shortened bars. Split at internal key, meter or clef changes and repeat or jump boundaries. Show individual measures if grouping would hide required symbols. Grouping MUST NOT alter measures, rests, the timeline, playback order or attacks.

~~~json
{
  "id": "multi-rest:1",
  "kind": "other",
  "code": "ostf:multi-measure-rest",
  "start": {
    "measureId": "bar:1",
    "offsetQuarter": {
      "numerator": 0,
      "denominator": 1
    }
  },
  "end": {
    "measureId": "bar:4",
    "offsetQuarter": {
      "numerator": 4,
      "denominator": 1
    }
  }
}
~~~

The former SDK extension stored arrays of measure IDs. Preserve original bytes and verify version, order, contiguity and silence before replacing each group with an equivalent standard span. The two encodings MUST NOT coexist. Preserve unknown versions or inconsistent data and refuse the edit. Unsupported viewers can show individual rests. Clearing removes only the grouping.

~~~text
io.github.yoh-nak.ostf.multimeasure-rests 1.0.0
data.groups = [["bar:1", "bar:2", "bar:3", "bar:4"]]
multi-rests.ostf → native-multi-rests.ostf
node examples/sdk/notation-melody/check-multi-rests.mjs AJV_2020_MODULE_PATH
~~~

<a id="lite-filename"></a>

<a id="単体liteの拡張子developで採用した改訂"></a>
## Standalone Lite filenames (develop amendment)

Use one extension for a new standalone OSTF Lite song: `song.ostfl`. Writers must use `.ostfl` when choosing the filename for a new Lite file. The content is UTF-8 JSON with `format: "OSTF-Lite"` and `version: "1.0.0"`. Core scores use `.ostf` and packaged projects use `.ostfp`.

The OSTF 5.4.0 release ships `01-song.ostfl.json`. A Lite reader must continue to accept that naming convention. A file supplied as `song.ostf.json` may also be opened as Lite when its content identifies a supported Lite song. For all three spellings, check the discriminator, supported version and song structure.

To adopt the new spelling, rename a standalone Lite file without reserializing it. Its bytes, SHA-256 and expansion rules stay the same. Update any references you maintain to its path. Opening an existing file must preserve its name unless the user requests a rename or a new copy.

<a id="適用する規則"></a>
## Rules to apply

1. For a standalone score, check `format` and `version`. For OSTFP, check the Manifest fields `packageFormat` and `packageVersion`, the score declaration and the actual member. Apply the version bindings for the fixed 5.4.0 release, the early draft or 6.0.0 as appropriate. The [version binding table](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) lists the adopted 6.0 schema URIs and sidecar versions.
2. For 5.4.0, use the original versioned schemas for structure and `docs/SPECIFICATION.md` and its adopted normative texts in the original ZIP for semantics. Clauses adopted in 5.3 or earlier carry forward unless subsequently changed. Apply the 6.0 [structural changes and semantic rules](NATIVE_MIGRATION_DRAFT.md) only to their named subjects. Restrictions specific to the first draft do not apply to 6.0 inputs.
3. Use the [19-family compatibility table](COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合) to choose document owners, embedding, migration sources and projection targets. Find each pinned schema and SHA-256 under `families` in the [specification registry](../../../../../registry/specification-plan.json), and the original normative chapter paths under the same family key in the [conformance inventory](../../../../../registry/conformance-inventory.json). The fields `witnessPaths` and `nextWitness` document development tests and pending work.
4. Record separate observations for byte-for-byte preservation, structural checks, reference checks, editing, playback or rendering, and adoption of generated material. Defer an edit or conversion affected by required semantics the implementation cannot interpret, and identify the target and reason. Do not record success for skipped checks. [Inspection and conversion results](INSPECTION_AND_CONVERSION.md)

<a id="実装時の読み方"></a>
## Reading the specification as an implementer

<a id="継承と適合性の判断"></a>
### Inheritance and conformance

The following decisions are adopted in 6.0. Each implementation may claim support for the documents, versions and operations it actually handles, within its stated limits.

| Decision | Rule for implementers | Example |
|---|---|---|
| D6-102 | Identify the 19 bundled 5.4 families by registry version, identifier and original ZIP path. Rebind them to 6.0 only for the adopted roles and combinations. | Fixed Lite 1.0.0 expands to Core 5.4.0. Migrate explicitly after expansion if Core 6.0 is needed. |
| D6-103 | For each active role in Manifest 2.0.0, choose exactly one format from the version binding table. Resolve generation and reproducibility resources by owning document path, resource type and resource ID. | One ZIP may hold a new session, a generation snapshot and a reproducibility record. A shared asset may have one declaration but needs a binding for each owner. |
| D6-104 | Resolve references within the declared owner and domain. Distinguish Source Tick, Performance Tick and Source Frame. Conversions between clocks use tempo, finite Visits or bound assets. For 6.0 limits, calculate from the original decimals. Intervals include the start and exclude the end. | The same 480 ticks can take different times along different routes. Keep existing 5.4 exchange decisions under the original comparison rules. |
| D6-105 | The owning document defines an extension's location, namespace, version, dependencies and required status. Preserve unknown optional data. Defer operations whose effect on unknown required semantics or a protected scope cannot be determined, reporting the target and reason. | A title edit can preserve the bytes of an independent Core extension. Defer it if an unknown extension depends on the entire current document. |
| D6-106 | Check version, structure and semantics in the order above. Apply only the explicitly documented 6.0 differences. Locate the originals using the bundled ZIP and versioned inventory. | Even if the score declaration matches, a differing SHA-256 for the actual score prevents acceptance. |
| D6-107 | Inherit the fixed SDK contract's 17 operations by observable inputs, outputs and failures. A support claim identifies versions, operations, dependencies and limits. Function naming, host product and implementation of all 17 at once are independent choices. | A partial DSP renderer identifies supported graphs and actual outputs. Committing a received generation candidate requires host authority and a current-state check. |
| D6-110 | Associate each result with the scope inspected, the scope of its conformance claim, the exact source bytes, and the identity and losses of conversion. | When extracting only the score from OSTFP, report omitted sidecars and assets and retain the original ZIP identity separately. |
| D6-111 | Manifest 2.0.0 paths use UTF-8 in NFC with scalar values assigned in Unicode 15.0.0. For collision detection remove the directory's trailing `/` and use `NFC(full-default-case-fold(NFD(path)))`. Implicit parent directories must not collide with files. Resolve references by exact original name. | `assets/Straße.wav` and `assets/STRASSE.wav` cannot coexist. If migration finds an old name collision or unsupported characters, report the affected names and retain the original ZIP. |

To compare a 6.0 duration with a limit in seconds, divide the range at tempo changes and add `60 × ticks / (PPQ × BPM)` for each interval. For Performance Tick, follow the specified finite Visits in performance order. For Source Frame, use `frames / sampleRateHz` for the bound asset. Defer the decision if a required reference or clock cannot be resolved. A duration equal to the limit is within bounds. [Finite Visit order](NATIVE_MIGRATION_DRAFT.md#有限visitの順序)

For worked examples, see [Migration with extensions](NATIVE_MIGRATION_DRAFT.md#独立したcore拡張を保持する限定編集) and [Package reader rules](PACKAGE_READER_BOUNDARIES.md). The fixed 5.4 schemas and identifiers remain authoritative for that version. These decisions add no required fields to them.

<a id="操作別の入口"></a>
### Entry points by operation

| Operation | Inputs and checks |
|---|---|
| Open a score | Preserve ownership, stable IDs, original clocks and units for notes, scores, lyrics, voices, choruses, harmony and takes. Check the version of each embedded profile separately. |
| Open a project | Check the ZIP central directory, local headers, paths and sizes. Verify actual member bytes against the lengths and digests declared in the Manifest. Resolve assets from the owner declaring the binding. [Package reader rules](PACKAGE_READER_BOUNDARIES.md) |
| Edit and save a project | Check the edit scope against the current score, sidecars and assets. On save, update pins and bindings that refer to changed bytes. Identify the preserved original and the 5.4 projection of the current musical state separately. [Migration and loss](COMPATIBILITY_AND_MIGRATION.md) |
| Work with sound | Apply an Expression proposal through a commit to the target notes. Associate the Production selection, Portable DSP graph, nondestructive edit plan, stored audio and actual render with the corresponding target identities. |
| Work with generation and sessions | Retain 5.4 requests, candidates, events and observations bound to their original targets. Explicitly identify the new state when creating a prepared session or Package Evidence. Do not claim automatic migration of the full semantics of inherited ongoing sessions or generation and reproducibility documents into new evidence documents. |
| Exchange with tools | Use implementation declarations to select the version, operation and limits. The host checks the target project and authorized scope. The additional [OSTF Tools interoperability draft](OSTF_TOOLS_DRAFT.ja.md) is an optional contract under development. |

A 6.0 Manifest may package third-party supplementary and metadata documents. Retain the declaration and exact bytes of an uninterpreted document and convey any required status to consumers. Edition 6 of the distribution catalog includes the descriptor structure. [Supplementary document rules](NATIVE_MIGRATION_DRAFT.md#任意補足文書)

<a id="オフライン資料"></a>
## Offline materials

Since catalog edition 5, `referenceEntryPoint` points to `reference/index.html`. For every included schema (18 in catalog edition 7), use JSON Pointer to look up fields, definitions and conditional branches and follow references offline. Each page's byte length and SHA-256 are recorded under `referenceFiles`.

In distribution catalog edition 4, `specificationEntryPoint` points to this text. At the root, `public-schema-catalog.json` lists the schema paths, identifiers, byte lengths and SHA-256 digests. Verify the pinned 5.4 materials against the [original ZIP](../../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) and the [individual file inventory](../../../../../baseline.lock.json). In the extracted ZIP, open the following paths.

| Original ZIP path | Purpose |
|---|---|
| `docs/SPECIFICATION.md`, `docs/COMPLETE_MANUAL.md` | Master specification and integrated normative text, including clauses adopted from earlier versions. |
| `docs/PARAMETER_REFERENCE.md`, `docs/COMPLETE_MANUAL.ja.md` | 5.4 parameter index and Japanese implementation guide. Use the table above for version and role changes in 6.0. |
| `docs/EXAMPLES_GUIDE.md`, `docs/EXAMPLE_CATALOG.json`, `examples/` | Fixed inputs, recorded expectations and usage examples. When recording verification results, identify the actual input and environment used. |
| `docs/SDK_CONTRACT.md`, `docs/IMPLEMENTATION_PROFILES.md` | Observable meaning of the 17 SDK operations and the format for declaring the supported operation scope. |
