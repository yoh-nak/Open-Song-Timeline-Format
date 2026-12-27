# OSTF SDK

[![English](../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/README.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/README.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/README.md)



[Keys 0.26.0-rc.1 · Play a two-part keyboard arrangement](../../../../sdk/instrument-dsp/START.en.md)

[Singing DSP / C++17](singing-dsp/README.md#ja)

[Separate sustained sounds and attacks offline](source-separation/README.md)

[Compare audio measurements and review edit guides](../examples/sdk/audio-analysis/README.md)

Install the stable SDK 1.1.27 from GitHub Releases. The specification and SDK are versioned independently. This branch's scope lists features under development.

[Read the MIDI messages under a held note](../../../guides/en/score.md#midi-messages) · [Read the consonant before a note](../../../guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../../../guides/en/score.md#lyric-window)

[Piano roll and MIDI editing maturity](../../../../sdk/features/maturity.md#area-midi-editing) · [Design and execution of DAW editing using without screen](HEADLESS_DAW.ja.md)

[Choose an SDK for your app and try the C++ and Rust examples](../../../OVERVIEW.md#choose-sdk)

[Portable DSP standalone C++ preview](portable-dsp/README.md) shows how a standalone application applies fixed gain with the installed library. Run `git archive --format=zip --output=PortableDSP-source.zip HEAD:sdk/portable-dsp` from the repository root to archive only this component's source.

SDK 0.5.0 lets you choose whether a track plays a pinned take or rests on each Visit of the same song. [Mute the accompaniment on the second pass](../../../guides/en/score.md#visit-parts)

[OSTF overview and APIs by area](../../../OVERVIEW.md)

To read notes in playback order, specify a fixed, finite Performance Plan and a time range. [SDK 0.5.0 example](../../../guides/en/score.md#visit-note-window)

[Illustrated API reference](../../../../sdk/reference/README.md)

[Functional API groups and migration to SDK 1.0](API_ARCHITECTURE.ja.md)

[SDK 1.1.27 release notes](../docs/releases/SDK-1.1.27.md)

[SDK 1.1.26 release notes](../docs/releases/SDK-1.1.26.md)

<a id="目的別の図解"></a>
## Illustrated guides by task

[Install the SDK and check its version](../../../guides/en/start.md) · [Develop with Codex or Claude Code](../../../guides/en/build.md)

[Scores and singing data](../../../guides/en/score.md) · [Distributed sessions, collaboration and AI](../../../guides/en/sessions.md) · [Standalone audio operations](../../../guides/en/audio.md). The flag buttons open the same chapter in another language.

<a id="利用を始める"></a>
## Getting started

Download the npm archive or wheel from GitHub Releases for a local installation. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [TypeScript / JavaScript](typescript/README.md) · [Python](python/README.md)

Both TypeScript and Python read `.ostf` and `.ostfp`, preserve original bytes, inspect asset references and support scoped editing, saving and migration. Ask `describeCapabilities` or `describe_capabilities` which operations and limits are offered. The Validator reports the scope it checked. The Converter reports what it converted and why it rejected an input. [API reference](API_REFERENCE.md) · [Developer guide](DEVELOPER_GUIDE.ja.md) · [Tested scope](../../../../sdk/SCOPE.json)

Choose the pinned 5.4 or 6.0 specification and examples for the feature you are implementing. [6.0 standard](../spec/6.0/SPECIFICATION.md) · [Examples](../../../../examples/sdk) · [Build DAWs and tools with AI coding assistants](../docs/AI_DEVELOPMENT_GUIDE.ja.md)

<a id="対象環境と契約"></a>
## Runtime environments and contracts

TypeScript targets Node.js. Python uses its standard library. The [contract coverage table](../docs/SDK_COVERAGE_PLAN.md) lists the inputs, operations, diagnostics and outstanding work for the SDK’s 17 contracts. [C++](cpp/README.md) and [Rust](rust/README.md) are independent development previews.

<a id="3-ツールチェーンの初期選択"></a>
## The initial choice of the tool chain

| Objective | The initial choice. | Reasons and Conditions |
|---|---|---|
| JavaScript run time | Node.js 22 or more | Uses Web Crypto. The SQLite entry point requires Node.js 22.13 or later on the 22.x line, with node:sqlite enabled. |
| TypeScript | **5.9.3** It is dependent on development. | Select the actual version published by Microsoft. This does not mean the latest version. |
| Python | **More than 3.11** | Execution code uses a standard library. The fixed version of the isolated distribution CI is 3.13.9. |
| Python Buildback End | **setuptools 77.0.3** | It complies with the declaration and use version of metadata during the isolation building. |

TypeScript compiler and complete hash. `typescript/package-lock.json` I record it. The runtime and operations used in the distribution test are performed. `verification.json` I can check it.

TypeScript’s library console uses Web Crypto and does not call I/O dedicated to the file network nodes. However, the distribution and response environment declarations for the browser need separate verification and arrangement. If the supplier of SHA-256 is unavailable, it fails with a clear diagnosis.

<a id="4-今後の開発で使用するコマンド"></a>
## Command used in future development.

**The following command is not executed when this set is created.** Use the development tasks with execution, and if there is no verification instructions, perform the results. `not-run` I keep recording. Follow the current host permissions and user instructions and do not add unnecessary approval confirmations to each normal local work.

From the repository routes, the first setup and build of TypeScript is in the following order.

```sh
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
```

TypeScript is a real test. `dist/index.js` I read it. There is no alternative process that will be treated successfully unbuilt.

```sh
npm --prefix sdk/typescript test
node examples/sdk/byte_identity.mjs
```

Python's Local Source Test and Examples are a configuration that can be run without the installation of the package.

```sh
python -m unittest discover -s sdk/python/tests -p "test_*.py"
python examples/sdk/byte_identity.py
```

When installing Python in a development environment, you will be able to install it in a virtual work environment. `python -m pip install -e sdk/python` can be used. In the publicated 0.5.0 user page, you can use the above distributed archive.

<a id="5-次に実装する順序"></a>
## The next order to implement.

1. The standard version 5.4 will be read with accurate original, scheme group, and capacity declaration.
2. Implement the duplicate key, full number accuracy, JSON depth and capacity limit, the parser that deals with untouched versions and the model that keeps the downloaded original.
3. Read the minimum Core 5.4 and keep the ID, time and reference meaning. In the package, we don’t silently drop unknown data.
4. Keep the original and member asset connections of OSTFP. It does not confuse the value after the implementation with the previous ZIP hash.
5. Implement limited editing in both languages according to the same fiction and meaning.
6. Add Lite, conversion, exchange, production co-operation, DSP, etc., according to dependence and actual use requirements.

The introduction of 4.x, 5.x and the transition to 6.0 are linked to the standard side's compatibility assessment. Based only on what the low-level byte identity has written, we do not declare transition success or loss-free.

C++ and Rust’s development forecasts provide common formatting testing and limited reading. For each language, see the SDK correspondence table and individual README.

<a id="6-小さな範囲での制約"></a>
## Limitations in a small scale.

To keep the full byte line in memory, it is not yet supported for the streaming processing of large audio asset. Copies that exceed the upper limit given by the calling party are refused, but it is not a function to control the memory secured before the call. TypeScript rejects shared backstore, and Python refuses `bytes` / `bytearray` I only accept it. In Python side, avoid simultaneous changes from outside in capture on the call side.

The API table in both languages. [API_REFERENCE.md](API_REFERENCE.md) Please see it. The internal error name belongs to the SDK name space for development and is not automatically converted into the default code in Generation Exchange or Efficient Exchange.

<a id="7-参照した一次資料"></a>
## 7 The document that we have viewed.

The following are the documents used for design confirmation in 2026-11-26. SDK is not a record conducted or verified.

- [Microsoft TypeScript 5.9.3 release](https://github.com/microsoft/TypeScript/releases/tag/v5.9.3) — Fixed version of the compiler.
- [Node.js Web Crypto](https://nodejs.org/api/webcrypto.html) — `globalThis.crypto.subtle` and the SHA-256 digest API.
- [npm package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/) — Package metadata. `private` of treatment.
- [Python Packaging: writing pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) — Buildback end and project metadata.
- [Python version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/) — The development version. `.devN` The list.
- [Python hashlib](https://docs.python.org/3/library/hashlib.html) — The SHA-256 byte.
- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html) — Reading and expressing specific data.

The code is MIT. License for Standard Edition Specifications and Schemes, etc., maintain the Standard Edition and Route License Policy.

Before performing a fixed return test for Generation Exchange,`python tools/bootstrap_baseline.py` They are standard ZIP. If the fixed case is not implemented, the relevant scenario will show the reasons for the ski.

<a id="typescriptのソース検証"></a>
### Sources of TypeScript.

Use Node.js 24.19.0 to run fixed 5.4 files in a displaysed repository.

~~~text
node --experimental-transform-types tools/check_typescript_sdk_source.mjs
~~~

Read the SDK source in Node type conversion and run both test files. Formal build and type testing use the npm command in sdk/typescript separately.

<a id="efficient-exchange-の受信を再開する"></a>
### Re-start the receipt of Efficient Exchange

On the application side, save the original bit of the request and response checked in a pair. When reboot, the original pair is transferred to the restore API and combined with a newly tested short range of chancks. The completed blob is used after the combination of the entire digest and length. Storage and retention periods are administered by the application. For a common sample, see fixtures/efficient-blob-cases.json resume-with-retained-pieces.

### MIDI audition and take adoption

The [Python session preview](python/README.md#midi-session-preview) connects a revision 1 Tool to host callbacks for selection, audition, atomic adoption and Undo. [Installed consumer](../examples/sdk/tool-session/README.md#installed-midi-session)

### Score edit CLI preview

Use the [development Python CLI](python/README.md#score-workspace--python-cli-preview) to review, save and undo velocity edits, note splits or scale additions in a local SQLite working copy. [Run the six installed-wheel cases](../examples/sdk/tools-editing/README.md#compare-score-edits).

### OSTFP Validator CLI

The ostf-validate FILE.ostfp of both SDKs test a fixed 5.4.0 OSTFP. In the installed Python SDK, you can also run Python -m ostf_sdk.validate_cli FILE.ostfp. The TypeScript source in the repository uses Node 24 and node --experimental-transform-types tools/check_typescript_sdk_source.mjs --validator FILE.ostfp. The upper limit is 16 MiB input, 64 MiB deployment, 1000 members.

The standard JSON output includes reportVersion, Stage, Diagnostics and Error. The end code is unseen 0; the test view or package error is 1, the argument or input error is 2. Input files are processed for reading.

One Core 5.4.0 is tested with ostf-validate --core FILE.ostf. From the source, after the --validator command above, specify the --core FILE.ostf. Returns the structure view and Song reference errors in reportVersion 1. The memberPath for the single file diagnosis is null. The end code and the entry limit are common to the OSTFP mode.

In the PCM audit. `ostf-validate --pcm-audit [--scope SCOPE] AUDIT.json PROFILE.json CLAIM_ID EVIDENCE_INDEX FILE.ostfp MEMBER [RESOURCE_ID LOCAL_FILE ...]` to use. The evidence index begins with 0.`MEMBER` It is a report in the OSTFP. The external asset repeatedly specifies the resource ID and file pass groups. Each input file is up to 16 MiB and the total comparative asset is up to 64 MiB. When Success `auditVerification` The end code 0 returns the error 1 and the input or use error 2 when it fails.

In the case of non-reserved audits,`--scope direct` Select only the asset.`--scope dependencies,process,environment` You can also include all three, and you can only specify the necessary items. When missing, use the storage range and choose the asset directly without the storage range. A clear indication that is contrary to the storage range will be a matching error.

Common Diagnostic Data of CLI Audit `sdk/fixtures/pcm-audit-cli-cases.json` is there. If an external asset file does not exist, and if the asset is not enough to ignore the file designation, the JSON testing phase and end code are different.

Distributed in locals. `node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]` I can check it. It requires a fixed 5.4.0 reference document. If you have tested the success of PCM audits and common diagnostics 6 cases in npm version, then the same case will be executed in the wheel's console entry point installed in that environment.

<a id="隔離した配布物の検証"></a>
### Verification of isolated distribution.

Planning fixed 5.4.0 documents on the repository routes and preparing Node/npm, TypeScript 5.9.3, Python 3.11 or higher, and setuptools 77.0.3 The previous environment was Node 24.19.0 and Python 3.13.9. Prepare npm dependency and prepare Python Build dependency first and run with the following command.

```text
node tools/check_sdk_distribution.mjs TSC_JS PYTHON [PIP_ZIPAPP [SCHEMA_DIRECTORY AJV_2020_MODULE_PATH]]
```

To recheck only the API groups, supply the installed npm consumer directory and the Python installation directory.

```text
node tools/check_installed_sdk_api_groups.mjs TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

The Windows distribution workflow runs the same installations on Node.js 22.0.0 and Python 3.11.9 and compares the MusicXML opening-tempo and repeat evidence byte for byte against the distribution run.

`TSC_JS` It is a fixed compiler. `typescript/bin/tsc`、`PYTHON` The Python file is a prepared environment. Usually using the Python environment’s pips, which are built-in. `pip.pyz` You can indicate the third argument.

The limit time for each subprocess is 180 seconds. To change the environment in accordance with the verification environment, the environmental variable before implementation `OSTF_DISTRIBUTION_TIMEOUT_MS` Set it in milliseconds. PowerShell has 600 seconds. `$env:OSTF_DISTRIBUTION_TIMEOUT_MS = '600000'` is .

Check out with the same check-out. `node tools/build_native_draft_schemas.mjs NEW_DIRECTORY` Exercise and make output. `SCHEMA_DIRECTORY` I give it. Distribution verification is copied into the input creation directory and compared the bandage generated from the current source with the full file name SHA-256 byte length. If there is a difference, report the file name and finish before the package building.

If the draft scheme and AJV are specified and the SDK compatibility test is passed,`verification.json` The `testedDraftWireVersions` The test band’s wire version will be recorded. In the test of the preserved results, the value was fixed by identification information. `schema-audit.json` and to compare. The response range of each operation shall refer to the results of the appropriate test.

Generate the candidate scheme locally in the same run and use the installed npm packages and wheel to move to the candidate version, asset binding, prepared session, and test the embedded evidence. The result is `installedCandidateSchemaAndSdkChecks` to record it. The actual file of the public layout is matched with the structure that has changed the reference to the candidate band and is used for the same corresponding case. The file length of each candidate band and SHA-256 `candidateSchemaFiles` It is recorded before and after the test and during the test of the preserved results.

Tests build TypeScript without a network to create npm archives, and Python wheel also build. both of them `artifacts/sdk-distribution-*` Install in the new directory within and perform the same CLI test, successfully processing system version and both distribution SHA-256/length. `verification.json` to record it. Distribution and verification directories are left outside Git’s control. In an environment where you can get information,`verification.json` The `sourceCheckout` In checking the start and end of the head and the work tree status. This is a two-point observation, and the identity of the result continues to be verified by hash.

The distribution test will run the same OSTF Tools test on installed npm and wheel. The latter clip’s extension dependency conflict refuses one-time editing and also cases where the original OSTFP can be read again. The result is `installedToolsEditingTests` to record it. Anonymous Scale Exam Module and Minimum Hosts `OSTF_VST3_FIXTURE` and `OSTF_VST3_PROBE` When specified, the VST3 proposal obtained from the host creation code is also confirmed by both SDK candidate OSTFP reference hosts, comparing both score byte, competitive refusal, and the original after Undo.

If you add the location of the generated trial scheme and the AJV 2020 module as two arguments to the end, you will also do a trial test using the distributed version. If you use a normal pip, specify the empty letter to the third argument. It shows the installing place and Python runs in isolated mode. This test, in addition to both SDK's Portable DSP follow-up replacement, parallel re-transmission, and revised competition, will carry out the Converter transition review document extract and Generation history transfer and former ZIP recovery. The result is `installedDraftSchemaAndSdkChecks` to record it. The entry scheme is the test directory. `draft-schemas/` Copy it and copy it. `schema-audit.json` to create. Distributed SDK compatibility testing also uses the same copy.`verification.json` The `draftSchemaCatalog` SHA-256 and the job manager in the directory.

`ostf-validate --auto FILE.ostfp` It identifies the fixed OSTFP 1.4.0 and the candidate 2.0.0 from Manifest. Uncompatible version of the package reference as a candidate `--candidate` The same diagnosis is returned. The Manifest is `format-detection` Reporting out of response. for a single score. `ostf-validate --auto-core FILE.ostf` to use. Core 5.4.0 and candidate 6.0.0 are identified by the JSON Declaration.[How to read and perform Validator diagnosis](../examples/sdk/validator-diagnostics.ja.md)See also.

`node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY` You can re-connect the stored npm wheel scheme catalogue and the size of the scheme file recorded in the catalogue with SHA-256 . It is an operation to verify the identity of the distribution and the SDK operating test is performed separately.

If you have passed the structural test, check to the take-groups stage for single Core and OSTFP scores. The diagnosis keyword contains the Take Group diagnosis code, and the MemberPath contains a score pass within OSTFP. In one core, memberPath is null.

The list of hosts for the OSTFP candidates. `ostf-validate --candidate-inventory FILE.ostfp` You can get it. In addition to the regular candidate test, only when successful. `inventory` Returns the list of asset documents and history.

Testing the Audio Model. `ostf-validate --audio-model --auto FILE.ostfp` to use. Identify the fixed 5.4 and 6.0 candidates and enter the JSON Render that has kept the diagnosis in the Production document and the test for lack of prescription. If diagnosis is made, the end code 1 is returned. Except for automatic identification. `format-detection` in the stage. `SDK.UNSUPPORTED_FORMAT` I return it.

Prepared to start a distributed session Visit and check the route. `ostf-validate --prepared-session-route --auto FILE.ostfp` to use. by JSON. `preparedSessionRoute` Plan, Visit ID, start attachment, return all areas and without the target session. `null` I return it. False snapshots return the diagnosis with end code 1.

If you have a limited plan. `ostf-validate --performance-plan PLAN_ID --auto-core FILE.ostf` or `ostf-validate --performance-plan PLAN_ID --auto FILE.ostfp` to use. The time of success. `performancePlan` Returns the Visit order, play area and track part. Unresolved planning, disintegration of the area, invalid part replacement returns end code 1 and JSON diagnosis.

<a id="ostfpのlite変換"></a>
### Conversion of OSTFP

`ostf-convert collapse-package-lite FILE.ostfp OUTPUT` Tests whether fixed OSTFP 1.4.0 can be strictly converted to Lite 1.0.0 and returns the results to standard output with JSON. The project ID is preserved. Rappers are specified and implemented in the case of confirmation. [Sample for developers.](../examples/sdk/lite-expansion.md) to see.

<a id="ostfp保持原本の出力"></a>
### OSTFP keeps the original output.

ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT will write the verified original into a new file. When successful, the original SHA-256 and the job manager will be ⁇  on JSON. Input and deployment limits are common with Validator. The output parent directory needs to support the hardlink. The writing of the existing output is a mistake. From the source, the check command in Node 24 --validator instead of --converter extract-original FILE.ostfp SOURCE_ID OUTPUT is specified.

```text
ostf-convert extract-migration-review FILE.ostfp MEMBER_PATH OUTPUT
```

`plan-migration` Identify the path of the document ⁇  as a review subject. Both CLIs write the original byte of the selected one document and return the diagnostic code and the identity of the original ZIP document in JSON. For example, unknown documents. `draft-companion-unsupported`The necessary non-transparent documents. `required-opaque-document` and returns. The former ZIP will remain. The outdoors are erroneous and the existing output files are not written.


If you want to remove the history of any add-on,`plan-migration` and `migrate-draft` for both. `--archive-optional-supplement MEMBER_PATH` to designate it. The pass is fully compatible with the Manifest. The JSON Success. `archiveOptionalSupplementPath` There is a choice of passport. Identification of the necessary documents is a mistake.

For example, a transition plan. `extras/unknown.json` If you report as any non-respondered supplementary document, you can clearly avoid it in the following order and restore a fixed 5.4 original from the 6.0 candidate. Replace entrance names and membership passes with real values and specify unused output points.

```text
ostf-convert plan-migration original.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-draft original.ostfp draft.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-candidate draft.ostfp candidate.ostfp
ostf-convert restore-candidate-source candidate.ostfp restored-original.ostfp
```

`candidate.ostfp` Then remove the supplementary documents from active members and keep the original ZIP, including the supplementary documents, in the transition history. The last command is returned. `identity` and the`original.ostfp` SHA-256 is compatible with the job manager.

`ostf-convert restore-source DRAFT.ostfp OUTPUT` The transition is recorded in the ZIP project. If the candidate is recovered directly from OSTFP `ostf-convert restore-candidate-source CANDIDATE.ostfp OUTPUT` to use. When successful, JSON includes historyId and the identity of the ZIP. Use the same entry limit and exclusive output as other Converter operations. From the TypeScript source --converter restore-source DRAFT.ostfp OUTPUT is specified.

ostf-convert plan-migration FILE.ostfp returns the identity, target version, transitionability and diagnosis of the transitor in JSON. ostf-convert migrate-draft FILE.ostfp OUTPUT only writes the trial ZIP and adds the output ID if it is transmitted. in both commands. `--archive-reproducibility PATH` or `--archive-generation PATH` When you specify, keep the documents that belong to that role in history with the original ZIP. For example, the 12th case. `ostf-convert migrate-draft 12-generation-candidate.ostfp migrated.ostfp --archive-generation generation.json` You can move. The output. `archiveGenerationPath` Select the passport,`restore-source` You can restore the ZIP. The existing output is not written. The final code of the plan is 0, unnecessary 1 and error in the argument form 2.

If there is an incompatibility with the Special Tracks references or IDs,`blockers` to `special-track-references-unverified`The Score Member Pass,`/specialTracks`The SDK diagnosis is in place. The diagnosis of the identity conflict shows the declaration point of the opposite party.

When you specify --reissue-audio-renders in plan-migration and migrate-draft, the audio render record will be re-edited under existing SDK restrictions. Returns the specified value to JSON's reissueAudioRenders. Use the stored output and do not re-render.`--archive-reproducibility` and `--archive-generation` If possible, repeat designation will be a argument error.

Save 5.4 OSTFP with Render `draft-production-review-required` If it comes out, you can extract the origin of Production from the path shown in the plan. The next example is the target pass. `production.json` in the case. If the transition plan with a re-editing designation is successful, we will write a draft and candidate to the unused output point. If you need a review with unknown Production Host Extension after designation, save the target pass and original and keep the transition. in reservation. `migrate-draft` When you call it, it does not create output, but the standard JSON output. `eligible: false` and `blockers` Returns and ends with the end code 1.

```text
ostf-convert plan-migration original.ostfp
ostf-convert extract-migration-review original.ostfp production.json production-review.json
ostf-convert plan-migration original.ostfp --reissue-audio-renders
ostf-convert migrate-draft original.ostfp draft.ostfp --reissue-audio-renders
ostf-convert verify-render-migrations draft.ostfp
ostf-convert migrate-candidate draft.ostfp candidate.ostfp --reissue-audio-renders
ostf-convert verify-candidate-render candidate.ostfp HISTORY_ID
```

`HISTORY_ID` It was recorded in the Render re-published in the candidate's Production document. `org.ostf.render-candidate-migration` to extend `data.sourceHistoryId` I will replace it. The output result. `sourceIdentity` and `identity` You can match the original ZIP and extract documents. The verification is aimed at the reproduction of the transition using the stored output.

ostf-convert verify-render-migrations DRAFT.ostfp combines the transfer-based Render record and returns the identity of the former Render ID and history ZIP and output byte in JSON. The status is verified, invalid or absent. The end code is verified when 0 and invalid absent when 1. The output files are not created.

If the SDK package test fails after reading the entries in verify-render-migrations, the status invalid and diagnosis will be returned in JSON. The documentPath and pointer errors in SDK that cannot identify the location are null.

ostf-convert trace-render DRAFT.ostfp RENDER_ID [--max-hops N] records the stored Render history. The default 16 stages, 64 MiB of history ZIP accumulation, 256 MiB of deployment accumulation, each ZIP will also apply the normal upper limit. When you reach the fixed version, baseline and end code 0 returns unlinked or incomplete and end code 1. The form of error is 2.

ostf-convert restore-snapshot DRAFT.ostfp HISTORY_ID OUTPUT is a new output of the designated trial history project in full byte. If you are successful, return your history ID and identity with JSON. To remove a fixed 5.4.0 converter, use restore-source.
Conversion of a single core to TypeScript. `migrateDraftCoreToCandidate` or by Python. `migrate_draft_core_to_candidate` to use. The input can be projected to 5.4 and reproduced with a full job. `6.0.0-draft.1` The core. Both operations return the original, candidate output, and both identificators.
Distribution of the CLI exam. `ostf-validate --candidate FILE.ostfp` The report is matched with the identificator of the candidate file and confirms the refusal if you have passed a fixed 5.4 OSTFP to the candidate mode.
To write the OSTFP proposal to the candidate. `ostf-convert migrate-candidate DRAFT.ostfp OUTPUT` to use. If you want to re-publish the Render, then at the end. `--reissue-audio-renders` to designate it. When successful, you return the input and output byte ID, and the output Manifest Score version with JSON. If there is an existing power. `CLI.OUTPUT_EXISTS` I return it.
In the single OSTF version,`ostf-convert set-candidate-core-title CANDIDATE.ostf "New title" OUTPUT.ostf` You can change the song name. Returns the SHA-256 byte length for JSON input and output. Rejection to the existing file is refused in end code 1. The score is included in the OSTFP. `set-candidate-score-title CANDIDATE.ostfp TITLE OUTPUT` I use it.

Add and replace the OSTF subtitle. `ostf-convert set-candidate-score-subtitle CANDIDATE.ostfp "Subtitle" OUTPUT.ostfp`to remove it. `ostf-convert remove-candidate-score-subtitle CANDIDATE.ostfp OUTPUT.ostfp` to use. Both operations return the input and output ID and re-binded document pass in JSON, and the existing files are not written above.

If you specify the value that is saved in the title or subtitles of the candidate OSTFP, the output will save the full byte of the original ZIP. The input and output ID of JSON is the same.`rebound` It will be a air line. If you are a candidate with no subtitles to remove. `SDK.UNSUPPORTED_FORMAT` I return it.

A single OSTF candidate can use the following commands in both TypeScript and Python versions. The JSON response returns the SHA-256 byte length of input and output, and the recording to the existing file is refused with end code 1.

```sh
ostf-convert set-candidate-core-subtitle CANDIDATE.ostf "補足" WITH_SUBTITLE.ostf
ostf-convert remove-candidate-core-subtitle WITH_SUBTITLE.ostf WITHOUT_SUBTITLE.ostf
```

To change the OSTFP Manifest title, TypeScript `replaceCandidatePackageTitleAndReissueEvidence` or by Python. `replace_candidate_package_title_and_reissue_evidence` to use. Input ZIP, download upper limit, new title, existing proof roles each new ID, proof document pass the bits upper limit. The return value. `output` with a re-tested ZIP.`reissued` You can get the full job of old evidence and new identification information. Score, Prepared Distributed Session and asset keep the original bit. [TypeScript and Python.](../examples/sdk/candidate-manifest-evidence.ja.md)

In CLI, it is saved in the following command. There is no evidence for the role. `-` I give it. If the output is already available, it will be refused. JSON reports include re-published roles and old ID, new ID and new byte identification. The old evidence remains in the input file. If necessary, use the report’s membership pass and enter the file. `extract-candidate-evidence` and take it out.

```text
ostf-convert reissue-candidate-package-title INPUT.ostfp "New title" generation-v2 claim-v2 OUTPUT.ostfp
```

Save the Render candidate transfer from history to check. `ostf-convert verify-candidate-render CANDIDATE.ostfp HISTORY_ID` to use. If the entire ZIP is consistent, re-publish from history and identify the entry history and candidate output. `status: "verified"` Return to JSON. If not consistent. `status: "invalid"`Structured diagnosis, end code 1 returns.

The 5.4 Save Render converted from the candidate OSTFP can be verified by indicating the original candidate ZIP. In the embedded proof example, the proof bite maximum is specified as well as when projecting.

```console
ostf-convert verify-candidate-render-projection BASELINE.ostfp CANDIDATE.ostfp --max-archived-evidence-bytes 65536
```

by JSON. `verified` The sequence includes the original and after-conversion Render ID, both ZIP ID, and Production Document Pass. After checking all declared projections, the end code 0 will be returned, if there is a diagnosis or if there is no projection declaration, the end code 1 will be returned. If you are prepared for the session. `--prepared-session FILE.json` can be used.
The distribution test passes the same input, including the stored Render and the embedded evidence to both Converter, and also confirms the conversion to the candidate version, ZIP replay from history, and the refusal of the post-edited ZIP. The result is `verification.json` The `installedCandidateRenderCliChecks` to record it.
Convert a single OSTF project to a candidate Core. `ostf-convert migrate-candidate-core DRAFT.ostf OUTPUT` to use. The corresponding entries can reproduce the original design byte with a projection and re-transition to fixed 5.4. When successful, the original and output byte ID and output score version are returned with JSON.
To add the ZIP candidate to the stored history,`ostf-convert append-candidate-snapshot CANDIDATE.ostfp HISTORY_ID MEMBER_PATH OUTPUT` to use. New history ID and ZIP pass (e.g. `history/checkpoint.ostfp`to designate it. If there is evidence of entrance. `ostf-convert append-candidate-snapshot-with-evidence CANDIDATE.ostfp HISTORY_ID MEMBER_PATH GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT` to use. A new ID to the existing evidence role, a non-existing role. `-` to designate it. The report includes history ID, old and new evidence ID, and the identification of the re-published byte. To remove the ZIP history stored in the candidate version,`ostf-convert restore-candidate-snapshot CANDIDATE.ostfp HISTORY_ID OUTPUT` to use. Check the candidate version of your history and complete byte and save the read results within the independent ZIP top limit. If the power exists, we refuse it.

The current status of the OSTFP is fixed to 5.4. `ostf-convert project-candidate CANDIDATE.ostfp OUTPUT` to use. When successful, the output Manifest version, Score version, byte ID and missed history ID are returned with JSON. In the entrance with proof. `--max-archived-evidence-bytes N` When specified, the 5.4 output returns the pass, role and identification of the evidence missed. The full proof is from the original candidate. `ostf-convert extract-candidate-evidence CANDIDATE.ostfp MEMBER_PATH OUTPUT` I can get out. The range of responses refer to the API reference.
If you want to project the prepared session to fixed 0.7. `project-candidate` to `--prepared-session FILE.json` to designate it. for JSON. `participants` and the right number. `maxDocumentBytes` to designate it. Success reporting. `preparedSession` It shows the 0.7 snapshots ID and the original Visit and coordinates. `anchor` It is included.

`ostf-validate --audio-take-groups --auto FILE.ostfp` Identify the fixed OSTFP 1.4.0 and candidate OSTFP 2.0.0, and check the Comp selection and Visit designation during storage. The diagnosis includes the Production member pas, JSON Pointer, and the target ID. The end code is 0 without diagnosis, 1 with diagnosis or reading and format error, and 2 with argument or file input error.

### Managed Project Sync

Python development preview [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) exposes ProjectSession, ProjectView and Subscription for scoped background refresh and one in-memory Undo/Redo level. [Installed host and JS replay](../examples/sdk/tools-editing/README.md#managed-project-sync). Persistence and independent DAWs remain separate.

### Stored Project Sync

Python development preview [StoredProjectSession](python/README.md#stored-project-sync-preview) adds conditional SQLite saves and confirmed reload to ProjectSession. [Two connections and lost responses](../examples/sdk/tools-editing/README.md#stored-project-sync). No automatic merge, process crash recovery of unsaved edits or independent DAW verification.
