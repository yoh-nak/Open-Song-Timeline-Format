<a id="ostf-60-判断記録と未確定事項"></a>
# Design decisions and open questions

[![English](../../../../images/nav/lang-en.svg)](DECISIONS.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/DECISIONS.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/DECISIONS.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/DECISIONS.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/DECISIONS.md)


**The state.**　The version 6.0 adopts the rules of association, inheritance and expansion, clock, testing and distribution. The 6.0 standard is ready to be issued.

<a id="1-この記録の使い方"></a>
## How to use this record.

This record divides the development direction already requested and the formal issues that are decided while implementing.`accepted-development` It is the development policy of Starter.`proposed` A proposal to be compared,`deferred` It is the issue that will be addressed in the later stages. These words are for development management and not OSTF’s native enum.

Ordinary local development judgments are recorded and progressed by the basis and impact. We do not ask the user for approval every time due to the presence of this document. Publication and access authorization to the outside shall be in accordance with the explicit instructions of that time and the rules of the implementation environment.

The rules and applicable examples.[6.0 of this article.](SPECIFICATION.md#継承と適合性の判断)is there. The following paragraphs also leave suggestions and observations of the time to the judgment.

<a id="2-決定一覧"></a>
## List of decisions.

| ID | The state. | The title | The first treatment. |
|---|---|---|---|
| D6-001 | accepted-development | Standards and SDK development. | Tracking documents and codes in one work range. |
| D6-002 | accepted-development | Maintain accurate 5.4 standards. | Fix the previous ZIP and not edit the reference development. |
| D6-101 | adopted-for-6.0 | The original version of the document and schema identificator. | Keep fixed 5.4, initial draft, 6.0 identification. |
| D6-102 | adopted-for-6.0 | Family, Dependency and Original Index | 19 series of versions, original and dependent draw in the edition and bookbook. |
| D6-103 | adopted-for-6.0 | Property of active documents and assets. | In Manifest 2.0.0, select the entire structure and lightweight form of distributed, productive and reproductive capacity. |
| D6-104 | adopted-for-6.0 | Common Contract of Time and Conversion. | Keep the owner and the clock, and use the original decimal value to determine the 6.0 top limit. |
| D6-105 | adopted-for-6.0 | Third party extension name space and necessary meaning. | The extension of the structure, dependency and necessary significance of all documents. |
| D6-106 | adopted-for-6.0 | Regulation of documents. | Identify the original and individual differences. |
| D6-107 | adopted-for-6.0 | SDK Open API and Operating Unit | 17 Operations are shown by each version, capacity and observed results. |
| D6-108 | deferred | DSP and edited audio reference running | Keeping data and running the engine separately. |
| D6-109 | deferred | C++ / Rust and host interoperation | Check and decide the common API with an independent host. |
| D6-110 | adopted-for-6.0 | Introduction checking, matching assessment, original preservation and conversion | The results respond to the actual test range, original, and conversion losses. |
| D6-111 | adopted-for-6.0 | Package read and compatibility. | Unicode 15.0.0 comparis key and physical ZIP compatibility range. |
| D6-112 | `adopted-on-develop` | `.ostfl` | [D6-112](SPECIFICATION.md#lite-filename) |
| D6-113 | `adopted-on-develop` | `ostf:multi-measure-rest` | [D6-113](SPECIFICATION.md#multi-measure-rest) |

<a id="3-d6-001--並行開発"></a>
## 3. D6-001 — parallel development.

**The decision:** In the initial work space. `spec/`、`registry/`、`sdk/` and developing materials. The SDK version is independent. Changes in the standard draft link the implementation, samples, and documents that affect.

**The reason:** Users are requesting a set to start creating OSTF 6.0 in Codex, and the policy is just ahead of standard and SDK parallel development. It does not require multiple repositories to synchronize from the beginning, and it makes them form that can start with one folder.

**The range:** This is the initial policy of repository management, not a change in file format. In the future, even if you cut the SDK into a different repository, the fixed method of original, release and dependence will be ⁇ ined.

<a id="4-d6-002--54-基準の固定"></a>
## 4. D6-002 — 5.4 Standards of fixation

**The decision:** `baseline/OSTF_5.4.0_GitHub_Release.zip` Keep it up and see it first. `reference/ostf-5.4.0/` I read it as an original. The editing is done in new materials or SDKs. The standard of ZIP is SHA-256 `49e3e9dcc372a83603fc52383598c9429e90b94d8cd3d88e2c84fc2718f7d1cd`The size is 6,177,555 bytes.

**The reason:** Separate from the future changes in online repositories and the disappearance of the production environment, and take over the same specific original.

**The range:** The identifying information of the file is for the purpose of keeping the original and does not mean that it has been verified in 5.4. The status of verification recorded in the past documents is also limited to its version.

<a id="5-d6-101--60-のネイティブ識別子"></a>
## 5. D6-101 — 6.0 Native IDs

**The question:** Do I need to change the 5.4 storage format to incompatible for implementation? What will change if necessary?

**The candidate:** (A) Read and write SDKs and new development materials first completed. (B) Defining a new Core/Profile combination of 6.0 for specific expression deficiencies only.

**The initial policy:** Start with A and build the basis of B. 6.0 Development is the name of existing documents. `version` not to replace. The new Schema ID, profile number, and package version are not identified.

**Public ID candidates:** Under the official repository name for the new scheme. `https://yoh-nak.github.io/Open-Song-Timeline-Format/schema/6.0.0/` to consider it. By making a pass that includes the version, you can also fix 6.0 reference points when adding 6.1 or later files. The schemes that are inherited from fixed 5.4 keep the existing IDs and resolve them offline with the same package band. The candidate ID is recorded in the draft list and the verification by AJV is done without using the network. Before publication, you need to match the full byte of the distributed URL and the distribution.

**The identity of the offline version:** The distribution-compatibility test combines the draft scheme generated from the current standard source and the full file name of the test input, SHA-256 byte head. In the public layout of the candidate, the real file for distribution is combined with the scheme of the candidate band and the corresponding case for the same version of the link is executed. The identity with the distributed public URL is verified after separate distribution.

**The decision material:** Minimum input indicating deficiencies, existing terms, meaning that cannot be expressed in the old form, new form I/O, influential owners, directional conversion, and the behavior of the old readers. If not necessary, the results will not be recorded without changing the storage format.

**The adopted version.**　OSTF Core `6.0.0`、OSTFP Manifest `2.0.0`The Manifest indicates the score. `6.0.0` Identify the ID of 6.0. Fixed 5.4 `5.4.0` and `1.4.0`The initial draft. `-draft.1` It refers to the traditional content. The Manifest can record the transition, history and new roles, and each active document is bound to the current Score. When converting from the old document, check the applicable pathway and re-calculate the modified full pin to keep the original full byte. The existing candidate data is the same as the adopted version link, so the content can be checked and downloaded.

**Identified Skema.**　6.0 for 10 items, the transfer book. `publicSchemaNamespaceProposal.base` and `candidateFiles` Use URI that connects each file name. The key to the bookbook referred to by the existing tools. Six roles. `releaseVersion` The documentary version adopted. The 5.4 scheme inherited from the fixed. `$id` Use the job line. SDK versions, HTTP distribution and release dates are independent.[Version and Role.](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)

<a id="6-d6-102--family-と原典-registry"></a>
## 6. D6-102 — family and original registry.

**The question:** How can we draw the exact family/version schema, standard document and dependence that implementation should refer to?

**The proposal:** The development index is first. The present `registry/specification-plan.json` It is the original document and not the native OSTF document. Fix the name and Schema of the existing 19 family and keep the scheduled new version null.

**to compare:** Unclearity when loading multiple versions at the same time, offline `$ref` Resolution, rejection of combination reasons, original tracking of produced documents. Do not replace the existing Schema ID to a new, easy-to-use URL.

**The decision material:** A complete 5.4 document package can only be interpreted by local original, an example of the way that does not link the old version to the wrong current family.

<a id="7-d6-103--package-の次版"></a>
## 7. D6-103 — The next version of the package.

Role, edition and resource bonds adopted in the 6.0 release preparation[The edition link.](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)is there. The following is the initial consideration.

**The question:** If I release 6.0 Core, what combination/roles/binding should I add to Manifest? Do I need to change the existing archive?

**The initial policy:** The structure of OSTFP 1.4 is handled. Extension `.ostf` / `.ostfp` There is no proposal to change. mimetype, manifest order, accurate bytes, relative passes, and declaration consistency are in accordance with the current contract.

**The decision material:** New old native family tables, mandatory meaning and unknown time treatment, updating of all assets and documents pin, download range and resource limit, independent writing to the old version. Even if the ZIP compression method and content change, we do not use past archive hash.

| The argument. | Testing and confirmed behavior. | The judgment remains until formality. |
|---|---|---|
| ZIP and Manifest 1.4 | fixed `docs/PACKAGE_AND_MIGRATION.md` The reservation members, ZIP names and members' integrity are inherited. Difference between Core and Manifest. `registry/native-migration-draft-1.json` check in the book. | Identify the official identificator and verify the interoperability of the target environment ZIP and Unicode. |
| Property of active documents and assets. | Each document declares the resources and solves the assets with the document pass, binding type and resource ID. Core and Expression can get different real jobs with the same ID, refusing the role difference. | Ensure the necessary functions of each Company and the handling of unknown documents and versions. |
| History and Transition. | Added in the test. `history` It keeps the original job and identification information. Both SDKs accepted the core units history and refused to designate the core units as a transitory project and the history occupied the active pass. Even if the hash had the right history, the internal ZIP was inexistent and the declared version was not matched, the case was rejected with a clear recovery. | Assure the format and version of the corresponding historical document and the suitability of each of its combinations. |
| 5.4 Projection and the Recovery of the Former ZIP | The corresponding projections generate 5.4 from the active state and report history IDs. The recovery of the former ZIP read history as a separate operation and obtains full job. Fixed case 09 and Render derivative case 05 have been verified. | List unreasonable and conversion losses for each project subject and establish the conditions to indicate the response of all combinations. |

Operations to re-attribute the history pass to active documents or to convert the old ZIP full-bit ID to new ZIP when ZIP is re-packed are not included in the test transfer agreement.

When opening an external test OSTFP, the history declaration, reference, length of members and SHA-256 match. Operations that project from active state to 5.4 also follow this external test. When the user returns his history, he has chosen. `project` The inside of the independent ZIP upgrades to download and match the format and version that the recovery path corresponds. The standard edition transitor and the test edition pre-editing snapshots use a different recovery pathway. This judgment does not change the scheme.

| Statement and History. | Complete reset of the transition. | Complete reset of the specified snapshot. |
|---|---|---|
| `project`、OSTFP 1.4.0、Core 5.4.0 | `migration.sourceHistoryId` to use. Confirmed in case 03. | `SDK.UNSUPPORTED_FORMAT`。 |
| `project`, OSTFP 2.0.0-draft.1, Core 6.0.0-draft.1 | `SDK.UNSUPPORTED_FORMAT`。 | Identify the history ID. In both SDKs complete bits and identifiers consistency. |
| History of single core. | Refusing the appointment as a transitor in the Manifest test. | `SDK.UNSUPPORTED_FORMAT`。 |

Common verification. `tools/check_native_draft_schemas.mjs` and execute it. Even the history with the right hash cannot be restored if the inside is not ZIP or if it differs from the declared version. In the way that keeps history members can keep that job.

The total number of bytes of the internal ZIP, the total number of bytes after deployment, and the number of members shall apply a separate maximum. The limit includes the maximum limit. If any one exceeds, recovery returns the diagnosis of the resource limit.

If the score members are compressed in Deflate, the total after deployment adds the score after deployment size. The recovery result returns the complete byte of the compressed ZIP stored in history and its ID.

<a id="8-d6-104--id時間変換"></a>
## 8. D6-104 — ID, time and conversion.

**The question:** What is needed to share the internal models of each language without breaking the meaning of different clock, owners and references?

**The proposal:** The original byte, JSON values, stable ID, JSON Pointer, tic, rational, and frame are treated as a different type of contract. It does not increase the existing EntityRef domain in Common and differentiates it from the new Companion Local ID.

**The decision material:** Small examples including clock conversion, the relationship between Notation and MIDI, the alignment of voice and note, the reference to lyrics and Voice, the history of production and the current state. Differentiating strict, close, unknown and unresponse conversion reports.

**The limitation:** Only to arrange the interior type does not require a re-design of the native Schema. There is no way to create multiple original books, forcing a string ID to a number, bringing all the numbers to floating minor points.

**Heritage and scope:**

| Fixed 5.4.0 terms. | 6.0 Tested behavior. | The remaining confirmation. |
|---|---|---|
| Core `#/$defs/performanceVisit` and `docs/COMPLETE_MANUAL.md` The limited visitor rules. | Continuing the position of the trial session and fixed 0.7 event. `ordinal` Calculate accordingly. In core transitions and projections, the sequence and sequence are kept. | In general core testing and each use pathway of sound and spectra, diagnosis and response range are determined. |
| `docs/PACKAGE_AND_MIGRATION.md` Documents are linked to resources. | I used the same ID in Core and Expression to obtain different assets for each document. He refused to repeat the same role difference and the same bond. | Organize the corresponding binding and unresolved behavior on other Companion and external assets. |
| Generation Exchange 1.1 Performance Tick anchor | Based on the fixed number of 10 and 11, the sequence number. `resolved`with a lack. `unresolved` It was confirmed by both SDK submit tests. | Conversions between the non-zero range boundaries and different clocks are verified by range. |

This range is treated as a hereditary rule and does not require any additional changes to the scheme or repair of the sequence during the form transition. Procedure and examples of the test. `NATIVE_MIGRATION_DRAFT.md` and `tools/check_native_draft_schemas.mjs` to record it. The current recruitment range is indicated in D6-104 of this article 6.0. Additional tests on the above table are traced when expanding the implementation of each operation.

**Number limit observation:** The current SDK’s Offer combination converts and compares the upper limit of the downloaded binary64 BPM to a full number ratio. At 960 PPQ, the 750 Tick of 187.5 BPM was strictly 0.25 seconds, distinguishing the upper boundary to the upper. The 62.5 BPM’s 960 Tick is strictly 24/25 seconds. The JSON top limit. `0.96` Binary 64 is less than 24/25 seconds, so both SDKs are less than 24/25 seconds. `incompatible` and report. On the upper side of the neighbor. `0.9600000000000001` I accepted it. The fixed generation 1.1 `#/$defs/EngineOffer/properties/maxDurationSeconds` It requires the positive JSON number. The interpretation of the numbers when formalizing the trial and the impact on the existing input when compared the decimal numbers.

**The compatibility assessment:** Six cases were added to verification comparing JSON's decimal tokens as reasonable numbers. The upper limit. `0.96` In addition to the examples, comparing 960 Tick with a maximum of 200 seconds in 0.3 BPM and 960 PPQ is equal to the top limit in the current SDK. `incompatible` It became. The two differences are based on each upper limit and the BMM downloading. The other four cases agreed in both ways.

The existing API that deals with Fixed Generation Exchange 1.1 ⁇ ins the observed comparison method. If you take a rigorous comparison of decimal numbers on the test side 6.0, it will clarify the target version, field and performance limit and the diagnosis of entries that cannot refer to the original number token. Even if you can inherit the JSON number type of the scheme, the limit determination results will change, so the conditions that guarantee the same result in the projection to the existing version are verified separately.

**Testing of the number 10:** From the original byte of the verified JSON, read the number tokens specified in the key of the object and sequence index and convert it to a total number ratio. for example `9.60e-1` and `960/1000` I return it. The existing token length maximum is 128 characters and the input test, and the scale required from the index and small numbers is up to the absolute value of 768 . If there is no indication or other than the number. `SDK.INVALID_STRUCTURE`Outside the scale. `SDK.NUMBER_RANGE`and When linking this test to a public comparison of 6.0, it defines the total cumulative top limit and uncomparable time reports.

**Comparison of time between a single area:** For the already selected fixed tempo range, read the original PPQ/BPM/top limit in full number ratio and time required. `60 × Tick数 / (PPQ × BPM)` Compare the upper limit. The comparison of the existing scores is up to 2048 bits, over time. `SDK.NUMBER_RANGE` I return it. The upper limit. `within-limit`and For example, 62.5 BPM, 960 PPQ, and 960 Tick are a thirteen upper limit. `0.96` Compatible with the second. Multi-zone selection, counting, clock conversion, and connection to public Offer judgment are different projects.

**Extension to multiple areas:** Choose a maximum of 128 fixed tempo intervals and add the number of seconds between each intervals in reasonable numbers. The molecules and divisions of the estimated score after each addition, and the final comparison intersection will be up to 2048 bits. exceeding the number of areas. `SDK.RESOURCE_LIMIT`exceeding the maximum number. `SDK.NUMBER_RANGE` to do it. For example, the range added by 0.96 seconds and 0.25 seconds is equal to the top 10.21 seconds. Area selection from the general Visit and connection to the public Offer judgment are separate projects.

**Connection to the Visit range:** The half-open interval of Performance Tick, which is a single limited Visit, is divided by the source area within Visit and each pace change point. For example, the entire range of Visit with a range of 0.25 seconds and 0.96 seconds is 1.21 seconds and the half-connected range between the two areas is 0.605 seconds. The range of visits beyond the limit and the start rate cannot be reached between the source areas. `SDK.UNRESOLVED_RESOURCE` I return it. The trial SDK performs a JSON score test once and refer to the original PPQ and BPM tokens used for comparison. The methods of connection to the existing Offer connection and public conditions will continue to be considered.

**The limit of the visit division:** If there is a pace change in the same position as the start Tick between the source area, use that pace. Even if there is no start-time pace at the end of the selection range, the overall comparison is unresolved. The maximum number limit is not the Visit number of entries, but the range of choices applies to the range number after the time limit is divided. It processes 128 districts from one Visit, and 129 districts. `SDK.RESOURCE_LIMIT` to do it.

**Time line and range of decisions:** The Performance Tick is the first point of the Plan, and the length of the previous Visit is calculated in order. A number of visits. `sourceSectionIds` Connect in the listed order and use the pace on the original Score of each Section. The Score. `timeline.duration` If it is specified, the end of the source area will be below that value. When missing, the existing total range shall apply to the accumulated values of each source area and Performance Tick. There is no new wire fields for the selection of areas or upper limit comparison. Fixed Generation Exchange 1.1 offers continues to maintain the traditional procedure. With Windows’s isolated npm wheel, the reverse sequence section boundaries, advance Visit, duration ignorance, and both ends are overwhelmed.

**Choice in SDK:** `compareDraftVisitDurationLimit` / `compare_draft_visit_duration_limit` The score and selected Offers receive the JSON original, the maximum byte limit for each document, the range within a single Visit. within the offer. `maxDurationSeconds` It is estimated as the original number. This call of the public API is a clear choice of comparative method, and the fixed 1.1 fusion path uses traditional comparisons. To respond to the Offer’s publisher, capacity and submit, we use an existing Generation Exchange test.

**6.0 applicable second limit comparison rules.**

When assessing the second limit using the original score and offer, it is calculated as a reasonable number from the original decimal PPQ/BPM/top limit. The area does not include the beginning and the end. In Source Tick, the time axis of Score, and in Performance Tick, the limit Visit play order divides the intervals by the limit of tempo. The number of seconds between each area. `60 × Tick数 / (PPQ × BPM)` If the totality is equal to the top limit, it fulfills the conditions. The results of using the existing 1.1-Fixed Offer lineage apply to the traditional interpretation of numbers.

For example, in 960 PPQ, the front range is 62.5 BPM, and the next 125 BPM, the front 480 Source Tick is 0.48 seconds. The first 480 Performance Tick will be 0.24 seconds. If the top limit is 0.3 seconds, the first will exceed and the latter will be within the range. No changes to the entry and wire scheme. The reference implementation is aimed at 128 tempo zones, approximate points and comparative intersection up to 2048 bits. Exercise beyond the limit returns the diagnosis.[The appropriate example.](../../../../../examples/sdk/decimal-clocks.candidate.ostf)

| Entrance and Operation. | Testing with SDK. | Confirmed until officialization. |
|---|---|---|
| Fixed OSTF 5.4.0, Local 6.0.0-draft.1 and Candidate 6.0.0 | Limited Visit may apply a clear decimal comparison. The 6.0.0 candidate can specify the Source Tick. | The form and verification records adopted at the time of official issuance. |
| Original Offer JSON and limited Visit or Source Tick | The different clock, pace changes, and top limit both sides are matched with a common candidate score. Source Tick API `timeline.duration` I ask for clarification. | The clock and run engine outside the declared range shall be verified individually. |
| Fixed Generation Exchange 1.1 | Maintain the interpretation of the current binary64 numbers. | Different judgments at the limit of 0.96 seconds or 0.3 BPM are not treated as the same during conversion or projection. |

In the OSTFP Source Frame, the Production `audioSource` with the same document. `productionAsset` solved by binding. The range is the half-open interval within the asset, and it coincides with the number of frameworks of the asset and verifies that the number of channels, number of frameworks and sample rates of real data match the declaration. The number of seconds. `frameCount / sampleRateHz` They accept the same area as the original top 10 limit. In the full-number PCM WAVE reference implementation returns uncertain diagnosis of external assets and non-resistant symbolization. Fixed version structure and reference ID are inherited.[Examples of border](../../../../../sdk/fixtures/source-frame-limits.json)

This comparison results will not be the basis for determining the overall score compatibility, the authenticity of the offer, or the possibility of the job being performed. Keep the original score and offer in combination with the existing testing API.

<a id="9-d6-105--拡張の名前空間"></a>
## 9. D6-105 — The name of extension.

**The question:** When a third party adds its own data, how will it manage the name conflict, mandatory meaning, dependence, and future standard adoption?

**The initial policy:** Keep the mechanism of an existing extension and the meaning of unknown-required-feature. Not to treat the registry within the starter as a public online registry or certification service.

**to compare:** Publishing subject name, stable URI, version, local registration, offline use, uninterpreted storage, and unknown features included editing range. It also records the conversion when a change in type name breaks the existing data.

**The decision material:** Specific examples of two extensions that use the same short name, unknown mandatory extensions, protected arbitrary extensions, and standardized extensions that change the name.

<a id="10-d6-106--規範文書の整理"></a>
## 10. D6-106 — Regulation of documents.

**The question:** What can we do to ensure that we follow the current rules without reading a long history of inheritance?

**The proposal:** The current rules establish a stable development requirements ID and original, and record the relationship of above-writing, inheritance and elimination. In the end, it is easy to read the standard text of each module, but it does not eliminate the existing conditions in a simple summary.

**The decision material:** In a small range of Core/Manifest, the response table can be shifted from the former terms to the current rules. If a new text changes the old meaning, it is treated as a format change in D6-101.

**The limitation:** The number of parameters and the number of lines generated are not indicating the completion or sound quality of the implementation. The structure of the schema alone does not determine all the rules of meaning.

**Order of the candidate:** Core’s version selection, Manifest’s Score Declaration, Asset Binding, Additional Documents, and History, the original and candidate requirements of fixed 5.4.0 were fulfilled. [Core and Manifest.](NATIVE_MIGRATION_DRAFT.md#coreとmanifestの原典対応表)

<a id="11-d6-107--api-と公開面"></a>
## 11. D6-107 — Fire and Public.

**The question:** How far to publish the existing conceptual 17 operations as a small SDK API that can be used?

**The initial policy:** Start with the path to open, keep and diagnose, then link limited editing and Lite. Do not give the operations that are not implemented as a successful stub. The names and non-synchronous methods that are appropriate for the language are acceptable, and the meaning of input, failure and result is set together.

**The decision material:** A statement of the ability to show real API examples for the same input in TypeScript and Python, the choice of exceptions and results, resource solving and cancellation, the continuity of the project, and only the implemented operations.

**The limitation:** Generation Exchange and Efficient Exchange are different contracts. The reception of the producing candidate and the operation that the host reflects into the current music are not united.

<a id="12-d6-108--dsp--編集可能オーディオ"></a>
## 12. D6-108 — DSP / Edited Audio

**The state:** The data loading, keeping and ownership relations are first handled, and the reference run engine is in the later stage.

**The reason:** 15 Reading the primitive Schema, creating processing charts, processing sound and matching with the original plugin are separate abilities. Audio editing also needs to divide the alignment, independent components, public DSP, engine re-synthesis, and real editing results.

**Reinitiated Conditions:** Choosing small tasks with the objective performance and number contracts, status, input, asset, execution environment, and expected results. It does not declare that it can be completely separated or edited from unknown mixed sound sources.

<a id="トラックのフリーズdevelop"></a>
### Freeze of the track (develop)

The existing Production Session has a way to keep rendered sound and take. The original track and freeze sound are switched exclusively and stored during discovery.[Additional specifications.](TRACK_FREEZE_DRAFT.md)to define it. Keep the public version and join it with the new Production Session.

<a id="13-d6-109--追加言語と独立ホスト"></a>
## 13. D6-109 — Additional languages and independent hosts

**The policy:** C++ and Rust are gradually responding from common contracts, such as job maintenance, packaging, and reference solutions. The implementation range is recorded in each language, and the audio execution and editing transactions are expressed on the basis of the experimental results of the route.

**Any OSTF Tools:** [Common Contract and VST3 Discovery Testing](OSTF_TOOLS_DRAFT.ja.md)Implementation and conformity are verified by public contracts and independent test host modules. The implementation and receipt of individual products are controlled by each product side.

<a id="14-新しい変更案の記録テンプレート"></a>
## New Modification Template

Each change includes the following information. Often adding in the document, you don’t need to create a lot of empty files for each case.

| The section. | The contents. |
|---|---|
| ID / status | Stable case ID and proposed / accepted / superseded etc. development status |
| The problem. | Specific entries, necessary processing, the relevant place of the current original |
| Reasons and Reasons | For example, the reason for the application and the form of application. |
| The impact | family, owners, Schema, API, assets, time, ID, permissions |
| compatibility | Loading, maintenance, directional conversion, necessary alternatives, irreversible losses |
| Specific things. | Small samples, changes, implementation work, expectation action |
| The implementation state. | Created content, executed content, not executed, remaining problems. |
| The document reflects. | Standard text, reference, manual, ability list, change history |

If you find a contradiction with the existing definition, not to modify and delete the original, but to leave the object and the basis. If the user's new instructions have changed the development policy, record the replacement while keeping the old judgment.

<a id="15-d6-110--入力検査適合判定原本保存変換"></a>
## 15. D6-110 — Introduction checking, matching assessment, original preservation and conversion

Special Tracks has a fixed 5.4.0 collision test. `COMPLETE_MANUAL.md` The 11th, 73 to 78th editions. `schema/ostf-5.4.0.schema.json` I met them. Phrase Template, Instance, Role Definition, Clip Choice Group, Candidate, Generation Process, and Scale songs are included as a Core Declaration. Notes in the template, Take/Comp’s local ID, document’sopaque ID, Generator’s implementation ID, and color reference ID have different meanings. The collision is ⁇  in a diagnosis that shows the declaration point and the ID in the input does not change automatically. Heritage and transition rules are not changed.

Fixed version of Manifest 1.4. `#/$defs/externalAsset` There is no field to show all the documents.`purpose` It is a free description. The Parents. `onMissing: "warn"` The descriptions are kept in the original test results and music dependency is determined by the internal binding of Score, Production, Expression, and DSP. Except for the history of Snapshot itself. `COMPLETE_MANUAL.md` Following the "3.2 History-free context snapshot" there is no external asset. The SDK's hereditary rules apply and the 5.4 scheme does not change.

Even if you have updated your parent's FIR factor and related hash in the same fixed case, TypeScript has resolved the reference within both projects. `SDK.STALE_ARTIFACT` became . 5.4 As an example of the “resolved resources” in paragraph 5, it is reflected in the 6.0 compliance book.

Implementation observations (2026-11-27) Fixed 5.4.0 `docs/GENERATION_INTEGRATION.md` Section 5 requires that, in addition to Score and Production, Expression and Portable DSP be combined in full byte. If you add only the modification to your parent’s Expression in Fixed Case 10 and update the SHA-256 of Manifest, the structure and hash are active and the production snapshots become older. TypeScript’s Validator is this example. `SDK.STALE_ARTIFACT` I report as. In the succession to 6.0, this requirement is ⁇ ined and the test phase is published. There is no change in form and scheme transition.

The proposal. 5.4 inherits the structure and meaning, and the API under development shows the scope of results. The extent of the proposal and the implementation of M1 [Input testing and conversion limit.](INSPECTION_AND_CONVERSION.md) to see. The core scheme. `$comment` The OSTF 5.2 is written specification.`/properties/version/const` and 5.4 `docs/SPECIFICATION.md` 2 together. `5.4.0`and To identify, we used this structural fixed number and kept the archive comments.

<a id="16-d6-111--パッケージ読み取りと互換性"></a>
## 16. D6-111 — Package read and compatibility.

The proposal.[Package read and compatibility limits.](PACKAGE_READER_BOUNDARIES.md) Regards 5.4, the minimum examples of pass comparison, implementation limitations, and future candidates for change are recorded.

<a id="generation-exchange-11-の識別子に関する実装観察"></a>
### Implementation Observation of Generation Exchange 1.1 IDs

Fixed 5.4.0 `docs/GENERATION_INTEGRATION.md` with §9 `schema/ostf-generation-exchange-1.1.schema.json` The `ProjectArtifact` Identify the ZIP. In fixed case 13, the demand ZIP is 21,793 bytes, the internal demand is 3,579 bytes, and each digest is required to match. Both SDKs keep an identifiers for each original job and use. There are currently no changes or transitions to the scheme to maintain compatibility.

In fixed 5.4.0 Generation Exchange 1.1 Submit Requirements, the bits identifier consistency and inline JSON value consistency are assessed separately. Avoid JSON redirecting during comparison and use the treatment of existing reversible numbers. Keep the fixed example 11 wire form.

Fixed 5.4.0 `GENERATION_INTEGRATION.md` In accordance with § 9, the result of the candidate notification shall be treated as separate byte lines with the standard and output context that is embedded with ZIP. The fixed 13 candidates and the result ZIP’s Generative Music 1.1 partners were matched with the JSON value. No changes in public form.

Fixed 5.4.0 `GENERATION_INTEGRATION.md` §5 and Generative Music 1.1 `Context` Accordingly, in addition to the ZIP ID of the context resource, the indexed Score and Production ID are also individually matched. It was established in both contexts of fixed examples 12. There is no change in the wire format.

Fixed 5.4.0 Generative Music 1.1 `PointerSelection`、`CandidateOutput`、`Coverage` Following, the output solution and request ID references are recorded. In fixed case 13 I confirmed the routes of both documents. Completeness assessment requires additional verification of the coverage. Wire forms are ⁇ ined.

Fixed 5.4.0 `GENERATION_INTEGRATION.md` When comparing the active state of § 5, the role of the document and logical asset ID are responded. In the fixed candidate case, the main documents and direct bonding of the context, including the parent and the productive history, coincided. Maintain wire shape and compatibility conditions.

Fixed 5.4.0 `GENERATION_INTEGRATION.md` In accordance with §5 and §9, the requirements for storage, selected Capability and Offer, and the standard context are resolved. The criteria of candidates and demands are compared in music shootings. Wire forms are ⁇ ined.

Fixed 5.4.0 Generative Music 1.1 `Coverage` Based on the definition, the complete declaration requires the consistency of the subject collection and cover collection. It was confirmed in the fixed case 13 of two outputs. The meaningful range of content and quality assessment of the results are treated separately.

Fixed 5.4.0 is common. `EntityRef` and `GENERATION_INTEGRATION.md` In accordance with § 4, the Core Track Section is compared with a stable ID in the corresponding Score sequence. The location and ID references of the JSON Pointer are treated as independent evidence, and the wire format is ⁇ ined.

Fixed 5.4.0 Generative Music 1.1 `SourceTickRange` and `PerformanceTickRange` Heir and lead the global performance coordinates with a sequential Visit connection. When comparing range, keep the time domain and target Visit.

Fixed 5.4.0 Generative Music 1.1 `SourceFrameRange` See the frame coordinates of the asset. The full-number PCM WAV was able to calculate the frame number from the RIFF chank structure of the binding asset and match the production declaration. Maintain the wire form.

Fixed 5.4.0 Generative Music time and editing limits `Scope` Accordingly, the point anchor is limited to the written objects on the standard context of insert-continue. Maintain the wire form.

Following the EntityRef reference table in the Fixed 5.4.0 Music Model, Core's Owner Conditions and Production Bindings apply to the candidate license. The same type of ID repeat or different owners are treated as unresolved. Maintain the wire form.

Following the 5.4.0 Fixed Notation and Audio Model EntityRef tables, the Notation ID is shared within the document and the Audio Operating ID is solved within the editing plan. The ID of the model corresponds to the type. Maintain the wire form.

5.4.0 Generative Music `SourceFrameRange` In line with the time and editing limits, insert/continue point indications make the frame number 0 and check the limit of the asset end. The candidate's output area requires the positive length. Wire forms are ⁇ ined.

Fixed 5.4.0 Generative Music 1.1 according to the Resource definition and the Manifest bonds, distinguishes the existence of the declaration and the bonds of the bits. Two output references in fixed case 13 are resolved to the same binding asset. Maintain the wire form.

Fixed 5.4.0 Generative Music 1.1 requires or requires restricted and continuous resource references, and the selective engine settings are on the partner. The result is recorded together with the starting point and the point. Wire forms are ⁇ ined.

Fixed 5.4.0 Audio Model Render, Edit Plan, and Source registered references follow the same context Production Declaration and Asset Binding. The cycle is identified to stop repeated tests and is not used for proof of integrity. Maintain the wire form.

In the fixed 5.4.0 Audio Model, the operating ID is set in the Edit Plan. Do not confuse the operation of another plan with the same ID, including ownership plan on the search key. Maintain the wire form.

Fixed 5.4.0 Musical Model and Notation type references and profile IDs are distinguished, and when solved, the reference source and reference point are kept. Wire forms are ⁇ ined.

Fixed 5.4.0 Notation 1.0.0 anchor and harmony reference in the corresponding table type and keep the position of the insert. Wire forms are ⁇ ined.

Fixed 5.4.0 Audio Model 1.0 Types related references are solved in the register of the same context. Relationship and editing broadcasts are treated as independent contracts. Maintain the wire form.

In the fixed 5.4.0 Audio Model Render, the input pin is linked to both Source and Manifest asset, while the score pin is linked to the original Score ID. Wire forms are ⁇ ined.

Fixed 5.4.0 Model, Notation and Audio form references are solved in the same output context. The cycle is treated to control the number of tests and the individual type of meaning limitations are evaluated separately. Wire forms are ⁇ ined.

Keeping a fixed 5.4.0 candidate and creator rating while presenting SDK’s matching results as a local diagnosis. Diagnosis does not change the job state or recruitment operations on the wire.

Follow the state order of the fixed 5.4.0 Generation Exchange and keep full snapshots in the highest order. The absence of order does not predict the intermediate state and coincides with the current state of the same order and the immutability of the end state. Wire forms are ⁇ ined.

Following the Candidate Publication Rules of Fixed 5.4.0 Generation Exchange, the Candidate and Status Delivery Order shall be independent. The identity of re-sending is matched by the candidate value and the result of the ZIP's full bit ID. Wire forms are ⁇ ined.

Fixed 5.4.0 Generation Exchange's Poling and Progress Rules. The cartel represents the receiver’s retention order, fixing the units and total amounts within the progressive phase. Maintain the wire form.

Following the Cancel Competition Rules of Fixed 5.4.0 Generation Exchange, waiting receipt notifications will respond to non-final snapshots. The final results and the status of the list of candidates are in accordance with the same Job State rules. Maintain the wire form.

Following fixed 5.4.0 Generation Exchange, the same order of storage is matched with the full snapshot value. The defects are retained and the observation of candidate publicity and the Job State list are treated as separate evidence. Maintain the wire form.

In the Fixed 5.4.0 Generation Exchange Capability query, there is no failure from the filter response. The submit choice is matched with one freezing Capability and one offer. Maintain the wire form.

Fixed 5.4.0 Generation Exchange does not treat diagnostic notifications as a state change. Keep the previous job of the notification with the presented bonds, and the job status is fully matched from a snapshot. Wire forms are ⁇ ined.

Following the coherent offer agreement of fixed 5.4.0, one offer list information is required and desired. Avoid the silent conversion of audio formats or the combination of other Offers. Wire forms are ⁇ ined.

Follow the Capability Resource Rules of Fixed 5.4.0 Generation Exchange to match the ad record settings, environmental references and storage bytes. The rocker treats it independently with the job identificator. Maintain the wire form.

We will inherit the fixed 5.4.0 Offer declaration. If the time scope is unable to be found to the explanated maximum or if a specific functional version from the limit type is unable to be verified, it is recorded as evidence of unconfirmation. Wire forms are ⁇ ined.

For the time comparison of offers, it uses a fixed 5.4.0 score tempo map to combine only the weight between the target area and each tempo area. If the reasonable number accuracy limit of the SDK exceeds, it is treated as uncertified. Wire forms are ⁇ ined.

When comparing the maximum time limit for an offer, Limited Visit uses the source range and the original pace, and the PCM frame uses the sample rate verified from the asset. Avoid the silent conversion of the coordinates and keep the wire shape.

Use the success and early cancellation of fixed case 13 as an independent compatibility verification pathway and record the scope of observed source execution in the corresponding document. No amendments to the wire form or full declaration of conformity.

Following the fixed 5.4.0 supplier equality, connect the key and Request ID within the certified client to the same byte ID. As a implementation policy, the different keys of the same Request ID and the same byte are kept as a separate name for the existing job. Maintain the wire form.

Follow the fixed 5.4.0 name space and deactivation rules and keep the keys on the booklet even when they are deactivated. Add checkpoints inside the SDK and keep the wire format.

Add a joint checkpoint inside the SDK to meet the supplier’s fixed 5.4.0 storage obligation. Keep the original message ZIP and keep it in one storage version, along with the booklet and the public list of candidates. Maintain the wire form.

The SDK stored version of the supplier retains a fixed 5.4.0 single-work status and the candidate unchanged. Do not miss past evidence and failure keys, compared with the confirmed version and updated. Maintain the wire form.

In accordance with the fixed 5.4.0 Submit equality, the receiving and re-send response from the provider is returned at the time that the necessary status can be saved. Differentiate response loss and uncertain state. Maintain the wire form.

Follow the Public Rules of Fixed 5.4.0 Generation Exchange and keep the candidate's results and the list of candidates at the time of publication in the same committee. The return is matched by the former candidate and the full ZIP ID. Maintain the wire form.

In accordance with the fixed 5.4.0 status check and cancellation rules of the provider, customer confirmation is received from host certification. Differentiate the confirmation of the receiving flag and the final transfer. Maintain the wire form.

In the fixed 5.4.0 Generation Exchange, only authorized changes by the provider are ordered. Connect workers' status changes, candidate disclosure, cancellation receipt to joint storage and maintain wire format.

In the M4 operating audit, I verified the recommended rules for Job State's responding ID and modified both SDK readings. 5.4 Manifest list differences and existing production results byte maintenance have been added to the M5 design basis.

The M5 Pre-Transition Test keeps the original physical ZIP and its ID, distinguishing the declaration list and the current asset binding test results. Results converted to uncertain 6.0 are not produced.

One-Core Pre-Transition Tests retain the original JSON and asset declaration, indicating the scope of uncertain meaning for real asset or old versions. Maintain the current wire form.

D6-101, D6-103 and D6-104 `NATIVE_MIGRATION_DRAFT.md` specified to them. We propose an internal trial version to divide and save the original byte of history with an active pathway. The old version compatibility, the profile's active bonding, and the drawing will be determined after implementation verification.
