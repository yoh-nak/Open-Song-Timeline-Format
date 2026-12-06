<a id="ostf-60-互換性移行の開発方針"></a>
# Compatibility and migration

[![English](../../../../images/nav/lang-en.svg)](COMPATIBILITY_AND_MIGRATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)



**The state.** The work draft. The scope of testing and verification. [The Native Transition Agreement](NATIVE_MIGRATION_DRAFT.md) and [Test schema and 5.4 inheritance situation](DRAFT_SCHEMA_BUNDLE.md) to see.

<a id="単体liteの拡張子developで採用した改訂"></a>
## Standalone Lite filenames (develop amendment)

The OSTF 5.4.0 release ships `01-song.ostfl.json`. A Lite reader must continue to accept that naming convention. A file supplied as `song.ostf.json` may also be opened as Lite when its content identifies a supported Lite song. For all three spellings, check the discriminator, supported version and song structure.

To adopt the new spelling, rename a standalone Lite file without reserializing it. Its bytes, SHA-256 and expansion rules stay the same. Update any references you maintain to its path. Opening an existing file must preserve its name unless the user requests a rename or a new copy.

[D6-112](SPECIFICATION.md#lite-filename)

<a id="portable-dspの生出力を比較する条件"></a>
## Compare the productivity of Portable DSP.

To compare renders after migrating a graph from pinned 1.0.0 to candidate 1.1.0, identify the same graph, initial state, input stream, sample rate, channel width and tail request. Record raw output in processing-clock frame order and use each graph’s declared compensation for placement. If a numerical error stops processing, record the completed frame count and the failure location. Declare supported primitives and connections. The inherited operation order, reset, signal-width and floating-point rules apply without adding a migration schema.[Standard DSP standard.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PORTABLE_DSP.md)

<a id="固定版の再現性記録を持ち越す場合"></a>
## If the fixed version is recorded.

The comparison conducted in Fixed Reproducibility 1.0.0 is the exact asset and selector that the claim specifies. Saveed expectations and the observations that are performed add a different ID to the environment, target bits and results at the time of comparison. When entering the candidate version as a history, you can continue to refer to the observations carried out in the original entry. The claim to the new state of the candidate will require a different assessment of the state.[Fixed version comparison and observation rules.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/REPRODUCIBILITY.md)

<a id="musical-expressionのsource-tickの継承"></a>
## Heritage of Music Expression’s Source Tick

When you move the same dimension, units and point lines of the fixed version 1.0.0 in the candidateExpression 1.1.0, you get the same line value from the same Source Tick. The target range includes the starting ticket except the end ticket. The end point can be used as a linear substrate, and if the end point is ahead of the end, it will keep its value within the range. There is no value outside. The input of this operation is linked to Score with the line and its vocabulary definition, and you do not need to refer to the author's storage report. The solution of the destination's belonging and competition is followed by another procedure by Interpretation. Wear the meaning of existing schemes, storage jobs, and interpretation reports.[Sections 3 to 9 of the fixed standard.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/MUSICAL_EXPRESSION.md)

In the candidate Expression, it keeps independently the calculated proposals and the expectations stored by the author. Interpretation, contributed Len and competition reasons used for the proposal to note can be expressed in a fixed report. The host that saves the newly calculated Report connects it to the Score Express during running, not to write the saved Report of the same ID, and assigns a new ID. When applied to note, re-confirm the current input, protection range and compulsory conditions.[Interpretation of the report and the inheritance.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/MUSICAL_EXPRESSION.md)

<a id="implementation-profileの版と機能の照合"></a>
## Implementation Profile Version and Functions

When the implementation combines a 6.0 candidate with a fixed version, it is written the family and version that actually operates on each claim in the Implementation Profile 1.0.0. For hosts who deploy a fixed Lite to Core 5.4.0 and then move to a candidate version by another operation, the declaration of the Lite Conversion is limited to the fixed I/O. The recipient shall refer to the conversion direction, limitations and grounds of claims referred by the same offer. This processing can be used in a fixed version of the scheme and existing files.[Hereditary standards.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/IMPLEMENTATION_PROFILES.md)

The host in one offer, each requests module contractual version, operation, document series, document version, functionality, upper limit, and dependence relationships. The full conversion contract of the fixed Lite includes both the directions of expansion and reduction. If the limitation of a limited claim is not assessed or if the meaning of the name space function is not interpreted, it is treated as unresolved. The reference SDK evaluates according to the order of the declaration and returns first the ID of the offer that meets all conditions and the evaluation process. This is a priority in the reference implementation, and hosts can also express and evaluate individual offers.

<a id="現在検証できるostfpの経路"></a>
## The OSTFP route can be checked.

5.4 When exporting music snapshots from parents, the reference SDK identifies the document and exchange messages of productivity and reproductivity, with the exception of the assets that are dedicated to them. If both the music document and history refer to the same asset ID, the music document will leave a binding and complete asset byte. The previous entries recorded in the production requirements are kept by parents. The new snapshot ID is calculated for the full byte of the ZIP that this time was obtained. Unless the dependence of non-compliant documents or extensions can be determined, this project is reserved.[Hereditary packaging rules.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md#42-musical-snapshot)

When the fixed editing begins, hosts can identify all members of the ready-made music snapshot. The reference SDK is the same rule as Generation's context creation, verifying the corresponding music documents and assets. If the receiving directory contains a document or exchange message of generation/replayability, re-hash the directory. `musical-snapshot` If it is said, the test fails.[Fixed version of music snapshot.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md#42-musical-snapshot)

The host to transfer a fixed version of the project is Efficient Exchange 1.0.0. `full-project` Manifest 1.4.0 and all members can be handed over. Score, Expression, DSP, asset, generation history, reproductive records, and any unknown document keep each byte line and match the actual Manifest and display values in the directory. If an external asset declaration remains, a closed directory cannot be created. The reference SDK reserves the interpretation of dependence on mandatory unknown documents. The editing transactions confirmed music dependence except history. `musical-snapshot` will be needed. Generation records that refer to the original ZIP continue to use the entire ZIP ID.[Section 3 and 4 of the fixed standard.](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EFFICIENT_EXCHANGE.md)

| The purpose | Entrance and output. | Conditions and results. |
|---|---|---|
| Transition to the draft. | Manifest 1.4.0 / Score 5.4.0 → 2.0.0-draft.1 / 6.0.0-draft.1 | Updates the corresponding documents and boundaries and storage the original 5.4 ZIP in history. If there are unknown documents, the transfer will be retained. |
| Transfer to candidate. |Score 6.0.0| Restart the active documents. The existing history and assets are retained. Additional conditions are referred to in the transition agreement. |
| The current editing to 5.4. |Score 5.4.0| Convert dependent documents that match the current score. Report the history ID not included in the output. |
| Restore the transition. | Proposal or candidate OSTFP → Previous ZIP in history | The declared 5.4 transition is combined with an independent upper limit and returns the full bit of the former ZIP. |

For example, if a candidate changes the song name, 5.4 projections will include the song name after editing and recovery from history will return the song name before transition. The OSTF is [Projects of a single core.](NATIVE_MIGRATION_DRAFT.md#単体coreの54への逆投影) to see.

Use Fixed Portable DSP Example 04 to compare these results [Execute the sample.](../../../../../examples/sdk/candidate_migration_roundtrip.mjs) They are preparing. After building the SDK, run on the root of the repository.

```text
node examples/sdk/candidate_migration_roundtrip.mjs reference/ostf-5.4.0/examples/04-portable-dsp.ostfp
```

<a id="1-互換性を分けて扱う"></a>
## The first one is to “compatibility”.

| Type of | meaning | Not treated as the same thing. |
|---|---|---|
| recognition | You can identify the type of version. | Understand and edit all content. |
| read in. | You can interpret the meaning of the declared scope correctly. | Audio playback, singing synthesis, all functional editing |
| Keep it. | You can not lose your original data or unknown information. | To understand this information native. |
| transformed | Transfer expression between the exact starting and arrival form. | Always be lost. |
| Reproduction and processing. | Use the actual dependent engine to produce results. | It coincides with the engine. |
| Returns | Exit the specified range and express the nature of when returned. | Every work, meaning, appearance and sound are consistent. |

The scope that can be declared and supported in the first SDK is limited to the operations implemented and the objects. This starter itself does not announce the completion of SDK that will download all the old versions.

<a id="2-基準となる既存の-family-組み合わせ"></a>
## The existing family combination is a standard.

The following is 5.4. `PACKAGE_AND_MIGRATION.md` It is a combination of inheritances. No new combination of 6.0 is estimated and added.

| Score | Production | Distributed | Native Generative Music |
|---|---|---|---|
| 4.3.0 | 0.2.0 | `OSTF-Distributed-Session-0.2` / 0.2 | No |
| 5.0.0 | 0.3.0 | `OSTF-Distributed-Session-0.3` / 0.3 | No |
| 5.1.0 | 0.4.0 | `OSTF-Distributed-Session-0.4` / 0.4 | No |
| 5.2.0 | 0.5.0 | `OSTF-Distributed-Session-0.5` / 0.5 | No |
| 5.3.0 | 0.6.0 | `OSTF-Distributed-Session-0.6` / 0.6 | 1.0.0 |
| 5.4.0 | 0.7.0 | `OSTF-Distributed-Session-0.7` / 0.7 | 1.1.0 |

Manifest 1.4 retains the combinations shown in this table. Companion is arbitrary and you don’t have to create everything. The new original documents in Expression, DSP and Reproducibility are limited to a combination of 5.4. The fact that the old Profile is similar is not a good reason to combine it with any Core.

If you have a 4.1, 4.2 or 4.4 reaction, then**The accurate version.**Resolve the original, input and conversion rules. It does not declare that the Schema of 4.3 is compatible with 4.x as a whole. If you are using the old manual or archive of entries within the standard ZIP, record the version and source that you have actually adopted.

<a id="54の各系列を60候補と併用する場合"></a>
### 5.4 if each series is combined with 6.0 candidates

Fixed Efficient Exchange 1.0.0 proposals bind the full fixed 5.4 music snapshots of the same project to the post-chart before change. The permission and protection of each document is resolved by JSON Pointer and the asset requires a individual change declaration. When the attachment is missed, the recipient receives the same SHA-256 byte directory. If the recipe is empty, it can be rebuilt with a full asset transfer. When using this path from a candidate project, first check the range that can be expressed in a projection to fixed 5.4. Based on fixed distribution. `docs/EFFICIENT_EXCHANGE.md` and `docs/SDK_CONTRACT.md` §3。[Examples of the proposal.](../../../../../examples/sdk/score-proposal-intent.json)

in Efficient Exchange 1.0.0 `blobRequest` and `blobChunk` It does not depend on the OSTF version of the file you are delivering. The recipient requires a full asset SHA-256 byte-long half-open byte range. The host verifies and solves the shared range with the client, and the SDK responds only to the request range after matching the permitted full-bits identification. For the empty asset, use offset 0 and length 0. Answers include full asset identification, intervals, real intervals SHA-256 and Bas64 expressions, and references to request messages. Based on a fixed version. `SDK_CONTRACT.md` § 3 .`EFFICIENT_EXCHANGE.md` §6。

The candidate's Expression 1.1.0 is a fixed version of the interpretation report and `evidenceResourceIds` to take over.`implementation-report` The publisher connects the interpretation and evidence performed with the original entry. After moving to another score, keep the original so that you can refer to the old report. To record the performance results for a new entry, perform the interpretation in that entry.

The candidate's Portable DSP 1.1.0 is a fixed version of the alternative sound source. `relationship`（`unassessed` or `approximation`and `basis`（`author-declaration` or `authored-fixture`You can record it. These represent the association by the author, and the play area follows the choice of Production. The sound comparison is recorded in the Reproducibility document. Declarations that do not enter the limited conversion of SDK can also save the original in the API for the acquisition of the same package document.

The left version represents a series version of the fixed 5.4.0 distribution. The "Fixed Version" in the candidate box indicates that the version is used as a separate input or exchange protocol. In the integrated definition, it shows the version of the definition origin, and in the companion, the version of the document obtained by processing the right box. The scope of each operation. [SDK Response Table](../../../../../sdk/SCOPE.json)The file name of the candidate. [Compatibility and version management.](CONFORMANCE_AND_VERSIONING.md) to see.

| The series key. | Version 5.4 | The version used by candidates. | Conservation and exchange. |
|---|---|---|---|
| `core` | 5.4.0 | 6.0.0 | Transfer the score and maintain a stable ID and time position. |
| `manifest` | 1.4.0 | 2.0.0 | Combine the references and hashes of the Score Document and Asset and save the original in history. |
| `production` | 0.7.0 | 0.8.0 | Updates the score reference for the corresponding session. Transfers including extensions that are not processed are reserved. |
| `distributed` | 0.7 | 0.8 | Participants, authorities and committed express events. The lightweight format 0.1.0 can also be selected for the prepared state. |
| `plugin-context` | 1.4.0 | The fixed version. | It is considered as an independent plugin. The editing is limited to the operations permitted by the host. |
| `common` | 1.0.0 | 1.0.0 | Heir the common definitions referred to by other schemes. |
| `musical-model` | 1.0.0 | 1.0.0 | The definition of the music model within Score and the property relationship of note. |
| `notation` | 1.0.0 | 1.0.0 | Wear records and references to music items within Score. |
| `interchange` | 1.0.0 | 1.0.0 | Hered the bond to the I/O report and the original asset stored. |
| `audio-model` | 1.0.0 | 1.0.0 | Incorporate in Production and apply the candidate editing plan and additional restrictions on STFT. |
| `special-tracks` | 1.0.0 | 1.0.0 | It connects the lyrics, singing and coral in Score with the legitimate owners. |
| `generative-music` | 1.1.0 | 1.2.0 | Description of the new 6.0 context, requirements, candidates and recruitments. Package Evidence 0.1.0 can also be selected. |
| `generation-exchange` | 1.1.0 | The fixed version. | Treat the request, candidate and results in the original exchange form and save the receiving ZIP bits. |
| `musical-expression` | 1.0.0 | 1.1.0 | Updates the Production reference related to the corresponding expression document score reference. |
| `portable-dsp` | 1.0.0 | 1.1.0 | Updates the references to the corresponding charts and maintain the declared resources and asset bonds. |
| `reproducibility` | 1.0.0 | 1.1.0 | Recording resources, claims and observations on new 6.0 objects. Package Evidence 0.1.0 can also be selected. |
| `implementation-profile` | 1.0.0 | The fixed version. | Interpretation of the operation, subject version and verification evidence in the original document. |
| `lite` | 1.0.0 | The fixed version. | The core 5.4.0 will be deployed and then switched. The reverse direction applies the projection to fixed core and the strict Lite conversion in order. |
| `efficient-exchange` | 1.0.0 | The fixed version. | Maintain the original and fixed rules of the flags, proposals, transactions and sessions. |

For example, the normalization of Lite may change the JSON emptiness. If the original identity is required, the input byte will be saved. If you’re going to match the song content on your journey, re-planning the returned Lite and compare the content of fixed Core. The fixed version. `examples/01-song.ostfl.json` It includes Japanese lyrics and note of time.[Fixed version and development.](../../baseline/README.md)

<a id="独立して交換する固定版文書の識別"></a>
### Identification of independently exchanging fixed versions of documents

The following documents that are combined with the 6.0 candidate shall apply the standard text of fixed 5.4.0 distribution, the original scheme and the version of each document. The recipient side combines the identity and version of the root. Not determined by the file name or host’s matching Score version. The implementation table. [“FixedExchangeEntryPoints”](../../../../../registry/specification-plan.json) is there. each of them. `family` to respond. `baselineSchema.id` and `fragment` The connection is the entrance to the test.

| Identify fields and values. | Version field and value. | The fixed scheme applied. |
|---|---|---|
| `protocol = OSTF-Plugin-Context` | `protocolVersion = 1.4.0` | The Plugin Context. Reference Score versions are 4.3.0, 5.0.0, 5.1.0, 5.2.0, 5.3.0, and 5.4.0. |
| `protocol = OSTF-Generation-Exchange` | `protocolVersion = 1.1.0` | The Generation Exchange. Applications and candidate references apply to the terms of a fixed version of Generative Music. |
| `profile = OSTF-Implementation-Profile` | `profileVersion = 1.0.0` | The implementation profile. The subject version of Claim and Offer shall be declared in the document. |
| `format = OSTF-Lite` | `version = 1.0.0` | The Lite root. It expands to Core 5.4.0. |
| `format = OSTF-Lite-Conversion-Report` | `version = 1.0.0` | a little. `#/$defs/ConversionReport`and Success, refusal, creation and implementation results are distinguished within the document. |
| `protocol = OSTF-Efficient-Exchange` | `protocolVersion = 1.0.0` | Routes of Efficient Exchange. Check the operations and pages of each message. |
| `format = OSTF-Transfer-Inventory` | `version = 1.0.0` | Efficient exchange `#/$defs/Inventory`and Inbounded Manifest follows the reference of the fixed version. |

Plugin Context 1.4.0 `score.version` to `6.0.0` The documents written cannot be accepted. The person who deals with the fixed version will be given the corresponding score and the identification information of the job. To hire a candidate received in a fixed version of Generation Exchange, you need to match the objects and standards and carry out the hiring operations. In the process of verifying structural documents, the music does not change.

If you want to check off-line, fixed ZIP. `schema/` I read the files, and I read them. `$id` and to register. Relative reference is reference. `$id` to resolve the standards. Fixed Examples 08 and 13 are a catalogue for multiple scenarios. The subject of the test. `scenarios[].messages[]` In the same case, the original inventory of 08 is `artifacts[]` The length of SHA-256 is tested according to the definitions.

<a id="厳密なlite書き出しの拒否"></a>
### Strictly refusing to write.

Lite 1.0.0's regular code row chooses the shortest repetition to play together the sound labels of all bars and no-code positions (Fixed Version) `docs/OSTF_LITE.md` § 5 and 9). of 4 bars. `["C","G",null,null]` Keep in four elements.`[null,"G",null,"G"]` and `[null,"G"]` can be reduced. Even if the same label appears consistently, it restores separate events for each bar when re-planning.

After re-projecting the candidate Core to fixed Core, the strict scripture of Lite 1.0.0 is judged against the entire projected Score. The conversion report. `source` It shows this fixed core’s URI Hash byte head. The original and identification information of the candidate core of the projector is retained with the reverse projection result. Refusing report. `status` The `rejected` and the`output` to ignore it.

The fixed version. `docs/OSTF_LITE.md` §§ 9–10 and `$defs/ConversionReport` Classification of losses. If you can’t cut multiple track to one melody. `multiple-tracks` The `/tracks` to record it. If you can't reproduce the line-up of the document, phrase, unit and alignment in lyrics, go to the location of the corresponding line-up. `lyrics-structure` to record it. For example, in Japanese lyrics and other text translations,`/lyrics/documents` and `/lyrics/phrases` Report both of them. By dividing both, the host can show which information he has visited to keep.

If you have a score profile. `/notation` to `notation-data` to record it. to clip. `midiEvents` If there is, in the position. `midi-expression` to record it. For example, the control change in the pedal is lost only when the note is removed. Notes can be converted themselves, but the strict conversion of Scores including these is refused.

If the fixed OSTFP is written directly to Lite, the refusal report `source` Identify the entire input ZIP. When the title of the Manifest and the song name of the Score differ, Lite can only retain a single song name.`manifest.json` The `/title` The `unsupported-field` I report as. If there is a loss on the Score side, each loss will be given to the Score member name specified by Manifest. `documentPath` to set up.

The fixed version. `examples/06-lite-loss-report.json` According to the Lite, the same package documents that cannot be recorded in the Manifest `documents[].path` The `documentPath`A full list of documents. `pointer`Classification of losses. `unsupported-companion` to do it. The same rules apply to any additional documents. SDK follows the traditional Manifest Score diagnosis and lists documents in the Manifest Declaration order. If the total diagnosis exceeds the maximum of 64 cases, it is ⁇  that there is a dismissal. This change can be expressed in a fixed version of the report form.

If you cannot determine whether you should keep a fixed OSTFP project ID, maintain the input ZIP,`manifest.json` The `/projectId` to `identity-change` I report it. This identity may be ignored unless the Rapper-specific and specified ID corresponds to the value of Manifest. The edited information in the title, co-packing documents, asset and score is independently checked.

<a id="3-最初に実装する移行前の経路"></a>
## The first route to implement before the transition.

First, complete the path "Lad 5.4 as 5.4 and keep the content unchanged." What can be converted to an internal class of SDK is not called the formate transition completion. If not edited, keep the original document and asset byte lines and generate new hashes and references only if deliberately rewrite.

5.4 to handle the new SDK `version:"6.0.0"` You don’t need to change writing. Divide the version of the new SDK and the version of the stored file.

<a id="4-54--60-の変換を定義する順序"></a>
## 5.4 to 6.0 defining the conversion order

The above test transitions shall apply to the specified range of candidates. The formal conversion rules will be specificated in the following order.

1. Keep the original document package and real IDs.
2. New Core and Companion meanings, profile combinations, and requirements list.
3. Unchanged owners maintain their meaning and give a clear response to the fields moving, divided and integrated.
4. Update your ID, JSON Pointer, music references, time and units, Notation and Audio compatibility.
5. The hash of Score/Production, the pin of Company, the asset and document bindings, the role of Manifest and the hash are set to the finished result.
6. Original production requests, candidates, capacity declarations, and observation history are treated as precise work lines of the past. No requests or candidates for a new standard status may be replaced by past identifiers.
7. Create new overall results and conversion reports as a different result. Do not eliminate the original project in a conflict.

A simple version replacement of the string does not meet 3 to 6. Even if the Schema structure is similar, it records the meaning and dependency relations before it decides that conversion is not necessary.

<a id="5-後方書き出しの判断表"></a>
## 5 – The remarkable post of the post.

<a id="60候補ostfpから54への投影"></a>
### 6.0 candidates from OSTFP to 5.4 projections

Showing a Manifest. `1.4.0` and scores. `5.4.0` The combination. If the candidate passes the entrance test, it will come out to the scope that meets the conditions set out below. If several conditions are repeated, you need to meet everything.

| Data and candidate documents. | 5.4 output | Conditions and return information. |
|---|---|---|
| Score | The current score. `5.4.0` to project. | Check the structures and references that can be expressed in 5.4 and update the Manifest’s Score Hash. |
| `productionSession` | Production `0.7.0` | Update the Score Pin. Unknown host expansion requires a separate review. Candidates, including the saved Render, verify the common re-publishing history. |
| `expression`、`dsp` | Each of them `1.0.0` | Updates the score and required Production pin in the corresponding range. If there is an extension that cannot verify the safety of re-binding, it will be canceled. |
| `distributedSession` | Distributed Session `0.7` | Identify the list of participants and the upper limit for re-editing. The candidate’s starting position returns to the result. The old documents do not store the location and clock information of the candidate. |
| `generation`、`reproducibility` | Except for the candidate and members of the certificate. | A clear archive limit is required. The proof itself returns the original job and identification. |
| by arbitrary. `OSTF-Authored-DSP-Example` 1.0.0 and asset | Keep the remaining documents and asset's previous jobs. | Re-examination of the output read and link. |
| Transitional history and history. | 5.4 Except for ZIP | Returns a history ID not included in the output. The original ZIP recovery from history is done by individual operations. |

Unresolved conditions and diagnoses. [The Native Transition Agreement](NATIVE_MIGRATION_DRAFT.md#同梱文書の逆投影を阻む条件) Please see it.

<a id="audio-modelの移行レビュー"></a>
### Review of the Audio Model

Fixed 5.4 scheme is valid, but the candidate version incorporates STFT window and window asset ID, and `ready` Refuse the combination of plan and unresolved object ID. During the transition, the original Production document and OSTFP are kept and the combination is not included as valid for the candidate until the choice of the window or the treatment of unresolved objects is decided. The deletion of the asset ID, window sort and change in the plan state will require confirmation of the original work intention and binding.

If the window is designed to use asset,`window: "asset"` Declaring and matching the bond of the factor asset and full job. If the plan is not resolved, the candidate `state: "unresolved"` You can record unresolved IDs. When there is a stored Render, we will also verify the re-release and application conditions for the post-transition plan and binding. The results of the implementation of a structually accepted plan are verified separately.

<a id="音楽情報ごとの互換性"></a>
### Compatibility with music information.

| Information | Processing in the old form. | Limitations to report. |
|---|---|---|
| Existing note, code, MIDI, and configuration | In the subject version, the extent of expression is clearly revealed. | If new expressions or play information falls. |
| Music and Musical Models. | React to the actual structure and time expression of the target version. | Projections to MIDI may not keep records completely. |
| Lyrics, Voice and Special Tracks | Follow the standard version conversion rules and keep the original text of lyrics, sound, phoneme, voice. | Lyrics copied results failure, phoneme or song characteristics lack |
| The Audio Model Editing Plan | Distinguish the range that can be understood in the target version, the original document to be kept, the actual sound. | Keeping the sound, you may lose the possibility of re-edit. |
| Expression | Save the original intention and, if there is a specific game change, record otherwise. | The old readers can not interpret the intention. |
| Portable DSP | Use the actual alternative processing or sound that the target version can be expressed, or the scope of it is not written. | Parameters of the same name do not determine sound equality. |
| Native Plugin Status | Keep the original ID and real status data. | Possibility of using plugins in the receiving environment. |
| Generation / Reproducibility History | Save the original accurate byte line, version and result relationship. | It is not possible to replace the old protocol in the same sense. |
| Lite | Explain any of the formally implemented, strict cuts, and loss-related projections. | Do not silently delete sound, production settings, multiple track, etc. |
| Unknown expansion. | Keep it as a storable original data and, if the meaning is unknown, stop editing and conversion completely. | Not to deal with the unknown. |

If you use alternative sound, you need the actual asset, the target range, the selection of play and the refining of the original processing. The rendering command that has not yet been executed will not be treated as a finished sound.

<a id="6-変換記録に必要な情報"></a>
## Information required for the conversion record.

First, use the actual reporting structure in Interchange/Lite. If there is no item needed, add 6.0 amendments and do not allow your JSON to be named standard Profile.

In the case of conversion during development, the following information is provided.

| The item | The content |
|---|---|
| The direction | Exact form, version and family combination of starting and arrival. |
| The range | Document, track, time range, ID, asset, target operations |
| Response to | The original location and the new location. |
| Processed | Keeping meaning, close, keeping your previous job, losing or unsuccessful. |
| Asset | Real asset output and still needed dependence. |
| History of | The original archive, request and observation identifiers and the relationship of new results. |
| implemented | Converter and version, implementation conditions |
| The state. | Implementation status and evidence: not implemented, implemented but not run, or actual execution results |

Only adding the original file does not call it a native, no loss conversion. It also divides that the JSON values are the same and the byte line is the same.

<a id="7-将来の具体的な受け入れ例"></a>
## Examples of future concrete acceptance

The following**The planned case.**It does not work in this starter.

- 5.4 on unedited projects, any unknown data, original documents, and assets are kept.
- If the known condition is missing, it does not return the empty success value and indicates the missing object.
- For entries that have changed the same Score, the expression does not adopt the old generation candidate as a new state.
- When you edit one note, update the relevant pin and do not intentionally change another track, lyrics, audio, or history.
- When it comes out to the old version that does not match portable dedicated processing, a faithful audio processing writing will not succeed without real alternatives.
- 4.x for lyrics in vocal coral projections, keeping the original ID related and reporting elements that cannot be expressed.
- If JSON's empty or ZIP's compression only has changed, it distinguishes the changes in the result byte and the changes in the music state.

The future implementation report shows the case selected and the actual result. The expectations that are written here do not be translated into the record.

<a id="8-関連資料"></a>
## 8 Related documents

<a id="m5設計判断案の根拠"></a>
### The M5 design proposal.

Test IDs, History Members, Active Profile Pathways and PIN Update Agreements [The Native Transition Agreement](NATIVE_MIGRATION_DRAFT.md) to see it.

- Pre-transition testing verifies the physical structure of ZIP and records the identifiers, profiles and asset declarations of the original archives. If the existing combination can be tested, the document and asset bonding check shall be accompanied. Out-supported versions keep the declaration and do not confirm meaning verification or transition results.
- The single core retains the identity of the former JSON. In known 5.4.0, the metadata and Song references are tested in order and the actual assets dependent are recorded as uncertified. Old versions of the declarations and unknown fields are kept and not read.

- In a fixed example of Generation Exchange 1.1 the history and job connectivity depend on the original requirements JSON and the entire OSTFP byte ID. New identification is assigned to the transfer document, asset status and the original submission and candidate record are referred to in the former job. To treat existing jobs as a submission to the transfer place, new Request and request will be required.
- In the fixed integration manual, Generation Exchange §4 is listed as OSTFP 1.3 in the ZIP requirement. The standard of 5.4. `PACKAGE_AND_MIGRATION.md` And fixed examples 10 and 12 use Manifest 1.4.0 and Score 5.4.0. The current SDK proof range is the combination of the latter. The 1.3 entity retains the original byte as a separate version and cannot be read to 1.4 in unchecked form.
- The Poling Reply ID is recommended in fixed Generation Exchange §2. A non-ID response will report the correspondence of Job Request Digest Carson with the request submitted by the calling party. The future transition processing should not be supplemented with a non-proof response ID.

[ARCHITECTURE.md](ARCHITECTURE.md)、[DECISIONS.md](DECISIONS.md)After the standard. [PACKAGE_AND_MIGRATION.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)、[SDK_CONTRACT.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md) to see it.
