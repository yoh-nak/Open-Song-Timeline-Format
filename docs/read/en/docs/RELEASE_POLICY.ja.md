<a id="ostf-60以降の成果物と公開状態"></a>
# OSTF releases and distribution policy

[![English](../../../images/nav/lang-en.svg)](RELEASE_POLICY.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/RELEASE_POLICY.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/RELEASE_POLICY.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/RELEASE_POLICY.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../RELEASE_POLICY.ja.md)



<a id="sdk-1-0-release-qualification"></a>

<a id="sdk-10候補の公開判定"></a>
## Qualifying the SDK 1.0 candidate

The published specification is OSTF 6.0.0 and the compatibility baseline is SDK 0.15.0. Publication evidence from Windows, Ubuntu and macOS covers the nine proposed stable operations at the minimum runtimes, the SDK distribution packages, and Portable DSP C ABI compatibility. [SDK 0.15.0 publication receipt](../../../releases/receipts/SDK-0.15.0.json) · [Proposed stable operations](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

| 1.0 candidate check | Verification evidence |
| --- | --- |
| Public APIs and compatibility | Compare the isolated candidate installations with the published 0.15.0 packages. Verify the declarations and call forms for the nine operations and the review record for any compatibility change. |
| Runtime environments | Test the npm archive and wheel from the candidate commit on Windows, Ubuntu and macOS. Record the nine operation results at the minimum runtimes and the Portable DSP ABI comparison. |
| Source and distribution consistency | Verify the source ZIP, npm archive and wheel from the same commit. Check the SDK scope, npm lockfile and both package versions in the source ZIP. After publication, download the packages again and compare their lengths and SHA-256 hashes with the prepublication record. |

The local release candidate builds the TypeScript and JavaScript npm archive and the Python wheel with the planned version 1.0.0. The development record contains local results. Qualification of the official distribution artifacts uses the fixed candidate commit on three platforms.

<a id="過去の正式公開"></a>
## Previous releases

SDK 0.5.0 supports the track separate part of the Core 6.0.0 limited play plan. The publication target committee, CI, and public distribution 5 points recorded the results. [The public result.](../../../releases/receipts/SDK-0.5.0.json) · [Release note](releases/SDK-0.5.0.md)

SDK 0.4.0 is a single SDK release that is targeted to the existing limited play plan of OSTF 6.0.0. It recorded the length of the 5 files obtained from GitHub Releases and the verification results for SHA-256 and the release committees and each OS. [The public result.](../../../releases/receipts/SDK-0.4.0.json) · [Release note](releases/SDK-0.4.0.md)

SDK 0.3.0 collects core area search and all-language API reference. Verification committee/CI executed and public file identification information recorded. [The public result.](../../../releases/receipts/SDK-0.3.0.json)

SDK 0.2.0 is a single version of SDK that adds Lite 1.0.0 area search. Standard and all field references use the already published 6.0.0. 3 Environmental Distribution Testing Committee issued NPM Wheel, Image and sample input source ZIP. Identification of all files after publication.[The SDK 0.2.0 record.](../../../releases/receipts/SDK-0.2.0.json)is there. [Release note](releases/SDK-0.2.0.md)

**2026-11-30 hours**

Standard, SDK, SDK’s execution records, and integrated implementation states are managed independently. This policy does not establish a new hub of dialogue approval. Follow the instructions of the user at the time of work and the authorities of the environment and public policy.

[SDK 0.6.0](releases/SDK-0.6.0.md) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278)

<a id="1-現在の状態"></a>

<a id="1-ostf-600初回公開時の状態"></a>
## 1. State at the first OSTF 6.0.0 publication

Officially published in GitHub Releases are OSTF Core 6.0.0, OSTFP Manifest 2.0.0, and TypeScript and Python SDK 0.1.0. The standard fixes the inheritance and differences of 19 series and provides 18 schemes and references for all fields in Distribution Catalog Version 7. SDKs are covered by both languages API, Validator, Converter, Local Implementation NPM Archive and Wheel. The corresponding operations and limitations are recorded in the SDK’s public capacity declaration and response table.[Change history.](../CHANGELOG.md)and[The range of response.](../../../../sdk/SCOPE.json)

| confirmed objects. | The method. |
|---|---|
| The integrity of the standard. | Fixed 5.4 Original ZIP 89 files, 19 series of adoption conditions, 18 schemes reference solutions, each active role and the old edition of projections receiving and rejecting examples. |
| Open API | The public name is linked to the declaration source index, specific operations reference, input conditions and response range. The context of reading, editing, execution and observation is indicated by each operation. |
| Distributed | From the same source committee, create TypeScript type and npm, Python wheel and introduce isolation in Windows, Ubuntu and macOS. Record the SDK version, CLI output, matching test results, and SHA-256 of the distribution. |
| The future expansion. | Any OSTF Tools, additional DSP primitives, audio engines, C++ and Rust extensions, and interaction using real products, each implementation will be verified individually for the version and operations that correspond to. |

<a id="発行対象と検証結果"></a>
### Subject and verification results.

The GIT committee. `d64393976ac76e5874f2ac4789f5e077de8994b3`and Windows Server 2022, Ubuntu 24.04 and macOS 15 built and introduced both SDKs in a clean environment, and validator, converter, schema, and interoperability tests were successful. Ubuntu and MacOS C++ and Rust were tested as a preview.[3 Environmental Distribution Exam and 2 Environmental Native Exam](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

The following value is created locally from this commitment and identifies the re-connected files. Files created in other build environments use the verification record of that environment.

| The file | The job manager. | SHA-256 |
|---|---:|---|
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | 8057969 | `512b7ef0747288b8e985822e00592309fc64fee5df41f1a973747bcf89457a17` |
| `ostf-sdk-development-0.1.0.tgz` | 516508 | `e3498798dc21497c3521103bbb6150e3b2b9fd479519e2d1792fad598c76aeba` |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | 315747 | `dfcbd90b412527a83bbd754758f977fe16068b50374d7ee9bf2f2594e6207c38` |

Source ZIP contains standard, fixed original and both SDK and test manual samples. Standard and SDK notes. `ostf-v6.0.0` and `sdk-v0.1.0`and We downloaded five public files and all byts of each file matched SHA-256 . Registration for npm and PyPI is handled in a different project. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [Release note](releases/OSTF-6.0.0-SDK-0.1.0.md)

<a id="過去の配布候補と開発時点の記録"></a>
### Recording of past distribution candidates and development times.

TypeScript `0.1.0-rc.1` and Python. `0.1.0rc1` The isolated distribution test was successful with Windows Server 2022, Ubuntu 24.04 and macOS 15. The implementation of npm and wheel in each environment, edition, operating declarations, CLI, fixed 5.4 and 6.0 candidates travel and recorded results. The C++ and Rust candidate test was successful with Ubuntu and macOS.[5 jobs for the candidate.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)

To collect standards and developer documents and receive it in the source tree. `python tools/package_source.py --edition` to execute. It will be used to identify the ZIP and receiving the ZIP. `source-package-receipt.json` There is. Develop the ZIP. `python tools/bootstrap_baseline.py` When running, you can read the relative link, including the original and all examples of 5.4.`FILE_INDEX.md` Open the standard, SDK manual and use examples. Each file is in ZIP. `SHA256SUMS.txt` is there.

Distribution Audit Report's Formal Version 2 is the implementation declaration obtained by contacting the isolated installed npm and wheel. `typescript-implementation-profile.json`and`python-implementation-profile.json` to save it.`verification.json` The `implementationProfiles` The file name, byte length and SHA-256 are recorded. The host that received the results, the file. `claims` and `offers` You can read the target documents, operations and limitations. The candidate version of the standard is in the same distribution. `candidate-public-layout/public-schema-catalog.json` The `wireVersions` is there. The tool. `--require-current-report` The formate 2 is required, and if this option is missed, the results of the former formate 1 can also be matched according to the record at that time.

| Results | The confirmed range. | Conditions until official release. |
|---|---|---|
| Fixed OSTF 5.4.0 | Fixed ZIP and implemented 89 files matched the SHA-256 length of the book. | 6.0 defines the rules to be inherited and modified in each series. |
| The OSTF 6.0 project | Core `6.0.0-draft.1`、Manifest `2.0.0-draft.1`He has six active roles. We reviewed the 18 schemes and licenses of the draft band, and 65 references between files. | Identify the standard text, official version association, public scheme identification and prepare consistent materials and samples. |
| TypeScript `0.1.0-dev.0`by Python `0.1.0.dev0` | Local npm and wheel buildings, isolated installations, CLI, OSTF Tools, designs and candidate versions have been verified. The objects are the operations carried out in fixed cases and additional tests. | Identify the version, operating and compatible environment that is stated as a formal SDK and verify its combination. |
| Compatible transition and projection. | The target fixed case travel, complete byte recovery from history, and saved Render transition review extract verified. Save Render also confirmed the extract and rejection of top-noted distribution in Ubuntu and macOS. | Not-response combinations and loss and maintenance conditions are recorded in the register, matching the response table and implementation. |
| OSTF Tools | The SDK and independent test host verified capacity negotiations and limited editing. | The operation to demonstrate response is verified by non-dependent product test input. The results of the interoperation of individual products are traced as any integrated record. |
| GitHub and Package Distribution | Source of the official repository. `develop` The controls and test distribution are stored locally. | The execution, tag, and public settings of the official release follow the separate instructions. |

The development version distribution and schema directory used for verification is local. `artifacts/sdk-distribution-DeQL93/verification.json` It is recorded. NPM and Wheel.`schema-audit.json`The project bandel 19 files, candidate bandel 16 files were re-covered. The form of the candidate is a different scope of analysis. [Score and Production Editing Certificate](SDK_COVERAGE_PLAN.md#候補scoreproduction編集の検証範囲) to be written. The standard and SDK verification results. [The development situation.](../../../../STATUS.json) and [SDK Response Table](SDK_COVERAGE_PLAN.md) to see it.

The past reports contained in the archives of 5.4 only describe the current version and work. It is not used as a verification result of 6.0.

The scheme with the distribution verification provides the candidate's corresponding test log. `candidate-conformance.log` Keep in, its length and SHA-256 `verification.json` to record it. This log is a record of verification using the candidate scheme and SDK. The receipt of independent implementation is treated as another implementation record.[Compatibility and admission of the candidate OSTFP](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) to see it.

Distribution audit. `installed-cli.log` and `verification.json` Identify the VST3 modules and flows used in any indigenous test with SHA-256 length. The result verifier verifies the integrity of the log and the success record of the native test. Native input files are not packed with the audit results, and records are used for re-execution input.

The isolated Lite conversion test saves seven cases for each language in `lite-outcomes-javascript.json` and `lite-outcomes-python.json` to save it. `installedLiteOutcomeLogs` records the length and SHA-256. The artifact verifier checks the source fixtures, candidate contents, diagnostic locations and exact output bytes. `--require-candidate` requires both logs.

To reverify a candidate,`installed-cli.log` must include the results for both npm and wheel. The verifier checks that migration preserves the source and exact Score extraction, finite Performance Plan behavior, rejection of dangling Voice references, and file and JSON Pointer locations in 6.0 Reproducibility diagnostics.

After all three distribution checks pass, the aggregate job reverifies the artifacts. It compares the source commit, SDK version, pinned runtimes, capabilities, public schema file identities and package names and versions. It records the SHA-256 of each platform's packages and distribution report in `distribution-matrix-report.json` For a local replay, check out the commit used for the run and retain the three downloaded directories under their original names.

```sh
node tools/verify_sdk_distribution_matrix.mjs EVIDENCE_DIRECTORY COMMIT NODE_VERSION PYTHON_VERSION PYTHON REPORT_PATH
```

The isolated npm and wheel installations compare the opening-tempo conversion results. The file `musicxml-tempo-conversion-cases.json` records those results. The distribution matrix verifies each runner's file length and SHA-256 and checks that all three environments produced the same results. Historical single-run reports can still be replayed.

Distribution CI runs packages on Windows, Ubuntu and macOS with Node.js 22.0.0 and Python 3.11.0. The aggregation verifies logs for nine proposed stability operations and the runtime platforms. The two MusicXML results must match the corresponding platform distribution report.

To verify the new evidence, append the compatibility baseline release receipt followed by `--runtime-floors FLOOR_EVIDENCE_DIRECTORY` . When checking legacy Windows MusicXML results, pass the extracted `ostf-musicxml-windows-runtime-floor` directory.

Before testing at the minimum runtime versions, match the installed npm package and wheel's Python module files against the corresponding archive filenames and contents. The replay record includes the size and SHA-256 of both archives. The aggregation step matches these values against the distribution report.

For MusicXML repeat import, the reference implementation runs with the Python wheel and the npm SDK reopens its Core and OSTFP candidates. The check records the repeated note order, input identity checks and refusals, preservation of the bundled WAV, and updated digests in `musicxml-repeat-conversion-cases.json` .

OSTF Tools discovery, startup and editing evidence is stored in `editing-profile-stdio-<runner>` . The aggregation job reads the report and retained outputs from each runner and verifies the recorded capture OS, the shared source commit, shutdown acknowledgements, Save, Undo and restart after a conflict. The capture jobs run the hosts. [Verification procedure with shutdown acknowledgements](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

The native reader tests on each OS emit `ostf-native-reader-evidence-<OS>` . Each report records the shared C++ and Rust case counts, ordinary and fixture-backed Rust test counts, and SHA-256 hashes of the executables and logs. The npm and wheel audit and independent DAW integration results remain in their respective artifacts.

The extracted native reader evidence includes logs and six executables. The following command recounts tests from the logs, checks each file identity and verifies the record of a clean worktree at the specified commit. Verification can run without launching the bundled executables.

```sh
python tools/record_native_reader_evidence.py EVIDENCE_DIRECTORY --verify --source-commit COMMIT
```

<a id="native-reader-matrix"></a>

<a id="crustプレビューの3環境照合"></a>
### Verify the C++ and Rust previews across three platforms

The aggregation job checks the logs and distribution files from the same commit on all three platforms. It verifies the C++ and Rust standalone score tests, the shared case counts, and the counts from the ordinary Rust and fixture test runs. Each report’s SHA-256 is recorded in the `native-reader-matrix-report.json` file. Keep the original download names for the three extracted artifact directories.

```sh
python tools/verify_native_reader_matrix.py EVIDENCE_DIRECTORY COMMIT REPORT_PATH
```

The native evidence bundle retains the execution log and executable from the external project that links to the installed C++ SDK. During replay, `--require-installed-consumer` requires both records.

The Rust check unpacks the local Cargo archive, runs its tests and reads the song and track names from a separate Cargo project. During replay, `--require-rust-crate` requires the archive and its execution record.

Distribution of Sessions. `installed-session-checkpoint.json` To transfer the checkpoint between isolated SDKs and save the result of the re-distribution of the events that have been turned in order, recovery from SQLite’s competition and response loss. The result material verifier corresponds to the length of the log and SHA-256 and the audit report. `installedSessionCheckpointInterop` Make sure the log content is consistent. The re-delivery test simulates the delivery order and verifies the after-save clock anchor and the original event.

The current distribution audit exits the writer after it commits revision 2 to SQLite and before it replies. The audit reopens the checkpoint from npm to wheel and from wheel to npm, checks that exactly one saved event exists, and confirms that resending it preserves the revision and stored bytes.

When the distribution audit of GitHub Actions is successful, the candidate schemes, the distribution test packages, logs, and fixed test entries that are required to be re-tested will be saved for 14 days as an OS other performance result. Download the results and implement the source committees. `node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY --source-commit COMMIT` After running, you can re-check the fullness of the file and recorded matching results.

The current SDK response range and audit results can be performed and matched by the following commands in the repository routes.

```powershell
node tools/verify_sdk_distribution_artifacts.mjs artifacts/sdk-distribution-DeQL93 --scope sdk/SCOPE.json
```

This test combines the recorded source committees and runtime, candidate public scheme, and CLI logs after isolated installation. If the candidate conformity exam is successful in the form 1 of the reporting of the distribution audit, the list of candidate schemes, the correspondence logs, the list of public layouts and reproductions, and the record of the travel exam will be required. In the report that the candidate did not conduct the matching exam, the same proof box is clearly `null` to do it. If the format version is not matched or if the performance status of the candidate is not matched with the proof box, the error will be returned. The existing reports without the version field can also be matched within the verification scope recorded at that time. At present, I. `--require-current-report` It specifies and requires that the present format version of the generated report is clearly stated. Any interoperational testing using the product shall be managed by the different relevant distribution records.

Current distribution reports are checked against tests for both MusicXML opening-tempo and repeat import using isolated SDK installations.

<a id="公開予定スキーマをローカルで再検証する"></a>
### We will re-examinate the scheduled scheme locally.

Distribution CI uses `--require-candidate` makes installed SDK candidate conformance, regeneration of the public schema layout, and a round trip against the public schemas mandatory. The option also works for rechecking a local report from a run that included candidate conformance.

Distribution CI compares the package names and versions in the npm package.json and wheel METADATA with the installedPackages values recorded in verification.json after isolated installation. It checks the Python distribution version and the shared SDK version in their respective fields. To repeat the comparison locally, append the following option to the distribution artifact verifier command.

```text
--inspect-package-metadata PYTHON
```

Artifact verification also checks that the two captured Implementation Profiles agree on capabilities, supported combinations of operations and declared dependencies.

New distribution reports record the OS and CPU architecture on which Node.js and Python ran in runtimePlatform. They also record the Python pointer width. Distribution CI checks for a 64-bit runtime matching the runner's OS and architecture. When verifying retained Windows x64 artifacts from another environment, append the expected platform as follows.

```text
--runner-platform Windows/X64
```

The native preview CI is configured to run Rust reader tests and examples on Windows, Linux and macOS. C++ package reader CI runs on Linux and macOS, and local Windows results are tracked in the progress log.

From the root of the repository, the uncreated output directory and fixed version of AJV 8.17.1 `dist/2020.js` to designate it.

```text
node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-public-layout
node tools/check_public_schema_layout.mjs NEW_DIRECTORY AJV_2020_MODULE_PATH
```

Candidate’s URI, the original of the scheme inherited from the old version, the listed version link and hash, check the references within the band, and compile the scheme without a network. Generate the layout twice to ensure that the full byte of the directory is consistent and that both sides can verify in the same directory. At the time of official release, the list is confirmed to the issuing committee. If there is a need to replace the publiced standard scheme, prepare the new version of the ID and changes record and maintain the correspondence of the previous directory and ID. The testing that corresponds the content of the standard material with the current work tree and the job is carried out in the reproduction process of the distribution audit. Availability of the files actually placed on the public path and records that show the compatibility of all operations of the SDK will be required separately.

<a id="候補版の対応表を読むときの基準"></a>
### Criteria for reading the candidate version.

| The scope to verify. | The rules of the book. | Proof of SDK. |
|---|---|---|
| Core and OSTFP. | [The transfer book.](../../../../registry/native-migration-draft-1.json) Release of CandidateWireVersions. The combination of Core 6.0.0 and Manifest 2.0.0. | [The SDK range.](../../../../sdk/SCOPE.json) The candidate is DistributionEvidence. Check the same edition value as the book. |
| 5.4 Transition to the candidate version | [Compatibility and Transition.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) The path can be checked now. | In fixed cases and additional tests, the asset was confirmed with explicit bonds, reservation reasons, and original recovery from the insert history. |
| Projects from the candidate version to 5.4. | [Compatibility and Transition.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#5-後方書き出しの判断表)。 | Check the original recovery from the current state and history separately. If the conditions are not met, the reasons will be ⁇ . |
| Runtime and Distribution. | [Compatibility and version management.](../spec/6.0/CONFORMANCE_AND_VERSIONING.md)。 | Windows, Ubuntu, and macOS audits respond to the tested processing system and commitments. The results of the native VST3 for Windows are recorded differently from other OS SDK audits. [Report Form 1 of Ubuntu and MacOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46260206599) |

Even after the adoption of the official identifier, the SDK corresponding operations and diagnoses are linked to the results of the distribution test, and the non-responsible pathway is clarified in the document.

<a id="2-版番号を分ける"></a>
## Divide the edition number.

| The management objective | The unit to judge the change. |
|---|---|
| Version of the standard. | Form of storage, mandatory meaning, compatibility, standard processing and exchange agreement. |
| Version of each profile. | The structure and meaning of the Profile, accurate association with Core and other Profiles. |
| The SDK version. | Public API to the user, implementation scope, failure correction, operating conditions. |
| Use of the application version. | UI, play and production features, SDK and format, and user-to-use operations. |
| The Starter version. | Changes in the material, layout and development assistance. |

You don’t have to update the OSTF standard version just if you have fixed the failure in SDK. On the contrary, even if the standard format is established, all SDK languages and modules do not need to be completed at the same time. The form and operations to be described individually.

We do not change the storage format destructively only because we have moved the development environment to Codex. 6.0 compatibility changes include specific reasons, methods of transfer, and the treatment of old data.

<a id="3-公開する内容の区分"></a>
## Difference between the content that is published.

<a id="規格資料"></a>
### The standard documentation.

Standard text, scheme, edition association, change points, transition and loss rules, all item references, manuals, and examples are updated from the same decision content. Uncertain design candidates are shown as a draft and are not mixed with the standard adopted.

### SDK

Summary of sources, package definitions, API descriptions, usage cases, range of responsibilities, dependence conditions, licenses, and change history. Returns the success value to unimplemented functions, not increasing the number of API coverages. Type definition, reading, keeping, editing, rendering, generating, converting, and exchanging.

<a id="実行相互運用の記録"></a>
### Execution and interoperability records.

If executed, it will record the version, input, environment, operations, results and limitations of the target code. Created expectations, unrealized tests, and future plans are divided by implementation results. Public things prepared with non-execution instructions will continue to explain the fact.

<a id="配布パッケージ"></a>
### Distributed package

Add a reference source, file list, required license, version and size, and check-sams. No maximum of 100 files are set to manage the source. The first starter is set to a easy-to-be size, but it does not design the goal of embedding SDK features into one file.

<a id="4-記述の基準"></a>
## Criteria of description.

| The state of writing. | Examples of expressions. | Avoid confusion. |
|---|---|---|
| Planned | “M1 is planned to be implemented,” the interface project. | “Reacted” |
| Source is created, not executed. | “The construction is implemented, the building is not implemented.” | “Activity confirmed” and “Test passed”. |
| A limited performance confirmation. | Check in the entrance and environment. | “Total compatibility with every entrance.” |
| Keep an untransparent asset. | Keep the original sound and plugin status. | “Editing, re-synthesis and homogeneous reproduction is possible.” |
| Create a client implementation. | “Request and exchange of candidates” | “AI model built” and “Song Sound Generation Engine Completed” |
| Part of the DSP. | “Primitive and Conditions” | “All the plugins are rebounded.” |

If the Implementation Profile is actually generated, it is defined by the standard. `basis` and `scope` I use it. The preparation stage response table will not be distributed as a native capacity declaration.

<a id="5-検証方針と利用者の指示"></a>
## Verification Policy and User Instructions

At the time of preparation for the initial starter, there was no check-up. The subsequent verification results will be recorded in the input, operation and execution environment during work. In accordance with the objective changes, build, download, store and compatibility is verified and the range is determined according to the user's instructions.

If the user has requested work as not verified, it does not stop the implementation of approved documents and the results of verification. `not-run` I will record it. For the use of this preparation set, we do not require separate testing approval. The automated processing does not set the confirmation that has not been executed to be successfully treated.

<a id="6-公開操作"></a>
## Public Operations

It distinguishes local code changes, document arrangements, creation of distributed ZIPs and publication to external services. After understanding the actual GitHub repositories, brands, public scope and the operations that the user requires, it will be published in accordance with the current permission.

This starter does not set the property of remote URLs, authentication information, signature keys, issued accounts, and package names. Replacement of existing tags, deletion of past publicities, or changes to other projects do not automatically run as part of the usual version updates.

If the publication is already directed or permitted, the same approval will not be requested repeatedly and the subject will be prepared. The operations rejected by the environment do not change the permission settings or instructions to avoid their rejection.

<a id="7-ライセンスと履歴"></a>
## Licence and History

The standard version retains the original license and history. The new specifications and scema materials and the scope of application of the code are in accordance with the root license policy. The new SDK code is MIT, and the standard document is a configuration that inherits the existing CC0 policy. If you’ve introduced external dependence or third-party asset, the actual license will be recorded separately.

The final state of publicity, unrealized things, the next work. `STATUS.json` and [SDK feature catalog](../../../../sdk/features/README.md) I will leave it. Standard document completion, SDK implementation completion, operation confirmation, and external publication are not summarized into one "complete" flag.

<a id="8-2026-11-27の正式版準備の照合"></a>
## The official version of 2026-11-27 is prepared.

| The subject matter. | The extent that can be verified now. | The work. |
|---|---|---|
| Standard and compatibility. | Fixed 5.4.0 is derived from 17 trial schemes, limited transition and reverse projections, differentiation conditions. | 6.0 Standards, official identifiers, and the compatibility and transition range of all profiles. |
| TypeScript SDK | Node 24.19.0 has 30 passes with the source running. Includes limited cases, such as reference, conversion, and recruitment of trials. | Fixed compiler type testing and official building distribution verification. |
| Python SDK | There is a common source and input verification case. | Run in Python 3.11 or higher, build package, interconfirm with TypeScript. |
| Compatibility and Real Operation. | There was a test scheme verification tool for AJV, which confirmed the local use and exchange of SQLite in source tests. | AJV verification, the implementation of all modules and the mechanical verification, the interaction between sound and external implementation. |
| Use first. | The development plan is listed. | Check the implementation of C++ and Rust and the interaction of independent hosts in real environment. |

Record details in STATUS.json, SDK_COVERAGE_PLAN.md and the SDK feature catalog. Follow separate publication instructions.

The common trial transition, reverse projection and alternative Render adoption case is fixed to sdk/fixtures/draft-interop-cases.json. Individual entries are in a range of 2,000,000 bytes and 100 members, fixed cases 03 to 05 and deal with small PCM cases. 5.4 reverse projection ZIP is identified individually with the previous ZIP that is ⁇ ined. Node’s source running has been confirmed, Python running, TypeScript’s official building, AJV’s entire scheme verification has not been obtained.

<a id="2026-11-29の正式版準備の再点検"></a>
## Reviews of the official version of 2026-11-29

Rust SDK gradually verified the candidate OSTFP’s asset binding and attached document reference and the score reference resume. The test results using the candidate ZIP generated by TypeScript SDK are in progress record. The standard text and the official identificator will be confirmed, the conformity of all operations that indicate responsibility, the distribution and installation of each target environment will remain confirmed.

<a id="正式発行前に照合する項目"></a>
### Subjects to be submitted before official release.

In the edition 4. `specificationEntryPoint` This is a standard for the implementers. This article and 19 series of original correspondence tables, including any Tools contracts. The previous edition of the edition 3 is complied with the data collection at that time.

The list version 3 of the publicly scheduled layout includes the standard book and the 5.4.0 original ZIP of the successor. Before distribution, you can only enter a new layout and get a fixed version exchange scheme and examples. How to save the layout, how to match the files, how to handle the old directory.[Skyscanner is specified.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)to be written.

For the 5 series that took over a separate version with 6.0 candidates, seven types of documents identified fields, fixed versions, and application points within the scheme. 60 structural checks were conducted with 10 schemes fixed full bits. The official combination of active co-packing documents and the verification of operations indicated in the public SDK will continue to be managed in the following table.[Identification of fixed version exchange form](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

| The item | Proof can be found now. | The remaining work. |
|---|---|---|
| The text and version. | Core Manifest and 6 Role Edition.[The transfer book.](../../../../registry/native-migration-draft-1.json)I recorded it. | The 19 series of heritage terms and differences to the distribution of the rules should be drawn from this text. |
| Skema ID and Distribution List. | In D6-101, we adopted 10 versions with identificators and 6 role versions. The hereditary scheme and the 5.4 original ZIP ID are retained. | The local catalogue of the placement and the subject of the issuance. |
| SDK and Validator Converter | [The SDK range.](../../../../sdk/SCOPE.json)Environment and operations recorded. The objective examples include Core, OSTFP, asset binding, reverse projection, and original recovery. Windows’s isolated npm wheel confirmed the consistency and fixed 0.7 projections of the prepared distribution session path (8981e2c, sdk-distribution-hJZsOw). Unknown Production extension remains in the event of transition reservations and prevention of new output,[Distribution of Ubuntu and MacOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46259222972)and confirmed. | Official version of the SDK, the public scope and diagnosis of each language, determining the non-response operations, and verifying the scope to express with clean distribution. |
| Compatibility with music profiles. | [The appropriate book.](../../../../registry/conformance-inventory.json)and[Compatibility and transition.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) | Tracking the unrealized and unchecked routes as remaining work. The evidence of storage, verification and conversion and the evidence of rendering and reproduction shall be confirmed by each corresponding contract. |
| Documents for readers. | [SDK Reference](../sdk/API_REFERENCE.md)、[Developer Guide](../sdk/DEVELOPER_GUIDE.ja.md)、[The sample.](../../../../examples/sdk) | At the time the version and public operation are established, describe, execute procedures and output examples. |

Preparation is recorded in a combination of operations, input form, processing system and verification results. Publishing, releasing, and distributing to publication shall follow separate instructions.
