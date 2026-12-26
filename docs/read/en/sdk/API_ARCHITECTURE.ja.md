<a id="ostf-sdkの機能別公開api設計"></a>
# OSTF SDK functional API architecture

[![English](../../../images/nav/lang-en.svg)](API_ARCHITECTURE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/API_ARCHITECTURE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/API_ARCHITECTURE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/API_ARCHITECTURE.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/API_ARCHITECTURE.ja.md)



Design proposal for SDK 1.0. The first step maps each functional group to existing public declarations and examples. Stabilization applies to a specific language, operation, input edition and runtime.

The distribution check imports Core, Conversion, Rendering, Audio Analysis, Plugin, Tools, Validation and Generation from installed npm and wheel packages. It verifies that each runtime export refers to the same value as its root export. Audio Processing uses the standalone Portable DSP C++ and C ABI entry points and is checked separately.

<a id="現在の入口と10の候補"></a>
## Current entry points and 1.0 candidates

| Group | Available entry points and coverage | Stability direction | Future candidates |
| --- | --- | --- | --- |
| [Core](reference/python/archive.md#open_project) | `openProject` / `open_project`, scoped reads of notes, MIDI events, lyrics and finite Visits, plus scoped edits | Original byte preservation, Core, Lite and OSTFP reads, stable IDs and ticks, and verified editing contracts | More documents and edit operations |
| [Conversion](API_REFERENCE.md#core-to-lite-result) | Lite conversion, migration from 5.4 to 6.0, and scoped import of MusicXML opening tempo and repeats | Lite conversion, version migration and diagnostics, opening tempo, and repeat import in Python | Bidirectional MIDI files, general MusicXML conversion, SVP export and DAWproject |
| [Rendering](reference/python/audio.md#render_portable_dsp_serial) | `renderPortableDspSerial` / `render_portable_dsp_serial` renders supported graphs to PCM. WAV examples are available. | Verified graph, PCM and CLI contracts | Sheet music PDF and images, whole-song rendering and export |
| [Audio Analysis](../../../../examples/sdk/pcm-depth/compare.py) | PCM comparison and WAV frame and consistency checks | PCM metrics and diagnostics | Pitch, note, chord and rhythm estimation and stem features |
| [Audio Processing](portable-dsp/README.md) | Standalone Portable DSP C++ and C ABI, including gain, filters and dynamics | Buffers, units, handle lifetime and compatibility for measured processing | Time stretching, pitch processing and stem separation |
| [Plugin](reference/python/tools.md#parse_draft_tool_parameter_catalog) | `parseDraftToolParameterCatalog` / `parse_draft_tool_parameter_catalog`. The reference hosts exercise parameter control and state saving for VST3, CLAP and AUv3. | Preserve current APIs. Stabilize each format based on independent host evidence. | Unified general loading and state restoration, and support for external AUv3 plug-ins. AAX is outside scope. |
| [Tools](../examples/sdk/tools-editing/README.md) | Capability negotiation, target and revision checks, proposal, commit, Undo, sync and draft batch mixing | Preserve editing contracts. Stabilize each sync capability and operation with independent host evidence. | Broader operations and standardized host capabilities |
| [Validation](reference/python/archive.md#validate_ostfp) | `validateOstfp` / `validate_ostfp`, Core reference and structure checks,`describeCapabilities` / `describe_capabilities` | Diagnostic codes, locations, checked and unchecked scope | Additional formats and semantic checks for conversion mappings |
| [Generation](reference/python/generation.md#generate_harmony) | Offline harmony, melody, bass, rhythm and phrase candidates, with external provider contracts | Candidate adoption boundary and verified provider contracts | Broader constraints, materials and analysis inputs |

SDK 0.13.0 for TypeScript has a root entry point, functional subpaths and a SQLite subpath. Python has `ostf_sdk.__all__` and grouped modules. Capability declarations report supported operations and limits. The Rust and C++ format SDKs are previews whose public functions and headers expose supported reading and inspection. The Portable DSP C ABI exposes DSP operations and has its own ABI version. SDK, OSTF specification and ABI versions are managed separately. [Public API Index](PUBLIC_API_INDEX.md) · [The range of response.](../../../../sdk/SCOPE.json) · [Rust](rust/README.md) · [C++](cpp/README.md) · [Portable DSP C ABI](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [SDK 0.13.0](../docs/releases/SDK-0.13.0.md) · [Public recording.](../../../releases/receipts/SDK-0.13.0.json)

The scope table lists the inputs and public APIs of the nine stability candidates by language. For a 1.0 candidate, verify packages built from that commit for each operation and runtime. [SDK 1.0 proposed stable operations](../docs/SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope) · [The SDK range.](../../../../sdk/SCOPE.json)

The published SDK 0.15.0 passed tests for nine stability candidates on Windows, Ubuntu and macOS with Node.js 22.0.0 and Python 3.11.0. Portable DSP C ABI 1 exposed 66 functions and 37 capability IDs on each platform. Optional SQLite storage requires Node.js 22.13 or later on the 22.x line with node:sqlite available. [Published verification report](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json)

The C++ and Rust format readers and the OSTF Tools and plug-in integrations remain previews. Portable DSP C ABI verification is tracked by operating system, library build and ABI revision, independently of the SDK for OSTF documents.

<a id="sdk-1-0-evidence"></a>

<a id="安定化候補の検証記録"></a>
## Evidence for stabilization candidates

The SDK 0.13.0 release commit passed distribution checks on Windows, Ubuntu and macOS, including the Implementation Profile offers and capability declarations. Opening-tempo import from MusicXML describes its supported inputs and operations in a separate offer. The results in the table form a baseline for comparison with a 1.0 candidate. [Public recording.](../../../releases/receipts/SDK-0.13.0.json)

| Group | Verified scope | Remaining checks |
| --- | --- | --- |
| Core | Read and preserve original bytes for 5.4 and 6.0. Read notes, lyrics, MIDI events and finite Visits. Both installed SDKs also verified Source Tick to frame conversion. | SDK 0.13.0 passed distribution verification on three environments from the same commit. Verify the 1.0 candidate on its own commit. Test DAW reading and saving separately. |
| Conversion | Verified Lite conversion and migration from 5.4 to 6.0 with media. MusicXML opening tempo and repeat results matched across all three distribution environments and on the minimum supported runtimes on Windows. | Compare MusicXML tempo and repeat playback and saving within the reference implementation's supported scope. |
| Rendering | Compared output PCM and diagnostics for invalid inputs on supported serial DSP graphs. | Specify graph edition, PCM format and tolerance for each execution environment. |
| Audio Analysis | Checked frame counts and errors for PCM16 and PCM24 comparisons. | Check supported PCM inputs and refusal conditions for each environment. |
| Audio Processing | An independent consumer program processed WAV with the Portable DSP C ABI. A C executable verified DLL compatibility between SDK 0.12.0 and 0.13.0 on Windows x64. | Load the installed library on each target OS and verify PCM output and ABI compatibility. |
| Plugin | Reference hosts checked VST3 and CLAP state persistence and supported AUv3 operations. | Use an independent host to confirm instance discovery, parameter changes and reopening. |
| Tools | The published npm package and wheel verified 11 Project Sync stages and seven OSTFP files on Windows with the reference host and native VST3 fixture. | Run the same operations in an independent DAW and verify display, Save, Undo and notifications to other tools. |
| Validation | The installed CLI checked Core and OSTFP versions and references and detected digest mismatches. | Link candidate schemas to the SDK checks and verify refusal codes and input locations. |
| Generation | Offline harmony, phrase and other candidate generation ran in isolated installations. | Verify supported meters, constraints and candidate adoption. Check each external provider connection separately. |

Use records emitted by each independent DAW to verify its Save, reopen and Undo operations, even when SDK packages declare matching capabilities. [Distribution verification instructions](../docs/RELEASE_POLICY.ja.md) · [Independent DAW verification instructions](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision) · [SDK Response Table](../docs/SDK_COVERAGE_PLAN.md)

SDK 0.13.0 includes scoped MusicXML opening-tempo import, Python repeat import, and Lite conversion reports. The Implementation Profile advertises MusicXML opening-tempo import. Repeat import is available through public Python APIs. The scope table records the first release and which MusicXML operations have a feature ID. [The SDK range.](../../../../sdk/SCOPE.json)

<a id="released-api-compatibility"></a>

<a id="正式配布の公開名を照合する"></a>
### Compare public names with released packages

Check the local published npm archive and wheel against the release receipt’s SHA-256 hashes, then compare them with the isolated candidate installations. For SDK 0.12.0, this covers the npm root and SQLite entry points, JavaScript runtime names, TypeScript declarations and Python public names. The JSON report records added entry points and names. Operation-specific tests cover signatures, behavior and supported environments. [SDK 0.12.0 distribution receipt](../../../releases/receipts/SDK-0.12.0.json)

The Python check compares positional order, keyword names, parameter kinds and optionality. It compares the values and types of numeric, string, Boolean, bytes and None defaults, including tuples containing those values. The JSON report records the counts and parameters that could not be compared automatically. Operation-specific tests cover type annotations and behavior.

For exported Python classes, the comparison includes public methods implemented by the SDK. It checks instance, class and static method binding and the arguments supplied by callers. Properties and operators have separate contracts.

For live audio Comp, both versions are checked for the SDK omission marker used as the default. The weighted-selection test executes both the fallback to the saved Comp when the draw is omitted and the rejection of an explicit None.

The same TypeScript consumer is checked in strict mode against the root npm entry point of the release and the candidate. It opens a standalone Core score and an OSTFP project, and packages the standalone score as OSTFP. The runtime check verifies that all three paths return the same note and that the packaged score retains the original bytes.

In addition to TypeScript public exports and consumer examples, the check compares declaration files shipped in the npm package with the published version. It normalizes line endings and records paths to changed, removed and added files in the compatibility report. Differences are inputs to compatibility review.

For TypeScript changes, review both the declaration file inventory and the changed names with their before and after SHA-256 values for each entry point. Check indirect changes in types referenced by those declarations using file diffs and consumer type checks.

For SDK releases with the grouped entry points introduced in 0.13.0, the same TypeScript consumer imports Core, Conversion, Tools and Validation in both installations. It receives a Score with the MusicXML opening tempo through Project Sync, packages it as OSTFP and validates the contents.

For an OSTFP containing a Core 5.4 score, the check inspects the edit scope, changes one note's velocity and reopens the edited archive. It verifies that the original archive is retained and that only the selected value changes. It also checks that requests using the original archive identity or expecting the original velocity are rejected.

The SQLite check saves an edited OSTFP with one version, closes the connection, and reopens it with the other version. It verifies save receipts, rejection of writes against stale revisions, and byte-exact restoration in both directions between the release and the candidate. It requires a Node.js version with node:sqlite available.

The release and candidate comparison includes saving with npm and reading with the wheel, and the reverse direction. Python opens SQLite in a separate process, so the check uses the bytes and receipts retained on disk.

To simulate a lost save reply, the writer process exits immediately after the SQLite commit. Another process looks up the receipt using the operation ID, revision, and byte identity retained before the save. A replay returns the original saved revision.

```text
node tools/check_sdk_release_api.mjs TYPESCRIPT_JS PYTHON RELEASE_RECEIPT ASSETS INSTALLED_NPM_PACKAGE INSTALLED_PYTHON_SITE [RELEASED_INSTALLED_NPM_PACKAGE [CANDIDATE_DISTRIBUTION_DIRECTORY]]
```

Install the SDK 0.13.0 npm package with its dependencies and pass the path to the installed release package as the last argument. The check compares those installed SDK files with the published archive. It compares public names and call signatures for the released wheel's Python modules and checks JavaScript and TypeScript's grouped entry points.

The Ubuntu distribution job checks the published SDK 0.15.0 npm package and wheel against their recorded hashes before comparing them with isolated candidate installations. It retains the result in the distribution evidence file `released-api-compatibility.json` .

For baselines from SDK 0.13 onward, the report checks the public names in all eight functional entry points, the Python call signatures for each group, and packaged TypeScript declaration counts and changed paths.

For a change to a proposed stable declaration or call form, record the operation ID, language, exported name, and released and candidate SHA-256 digests in `reviewedChanges` . Each record includes the compatibility rationale in `reason` and the verification reference in `evidence` . The distribution check rejects unreviewed changes and duplicate or unmatched records. Checks for retained public names, Python call compatibility and consumer behavior still apply. [The SDK range.](../../../../sdk/SCOPE.json)

To qualify a TypeScript API absent from the baseline, list its name for the operation in `introducedTypeScript` The distribution check confirms the API was added to both the public root and functional entry point since the baseline. Both entry points must report the same candidate declaration SHA-256. [The SDK range.](../../../../sdk/SCOPE.json)

The TypeScript compatibility report distinguishes changes to a declaration from changes to the shipped types it references. Narrowing the allowed meter for a melody affects the generation function that uses that type directly and public functions such as phrase generation that reach it through another music data type.

For each proposed stable operation, the report records fingerprints for the public TypeScript declarations and the names, kinds and defaults of Python parameters. It checks that the root and functional entry points expose the same contract and identifies changed operations and public names. Use the differences and caller examples to assess the impact of a type change.

With the candidate distribution directory supplied, the checker compares the installed files with the npm archive and wheel and records the candidate commit and both SHA-256 hashes. The distribution summary rejects compatibility reports that refer to different candidate evidence.

The TypeScript reader returns `OpenedOstfp` which can be passed as `OstfpInspection` . Use the reader’s inferred type to inspect audio frames or sidechains. The Python constructor also accepts its existing positional arguments.

<a id="installed-functional-api-groups"></a>

<a id="機能別入口の配布検査"></a>
### Check the installed entry points

In the installed JavaScript and Python packages, the check confirms that each group's public names point to the same objects as the package root. For TypeScript it checks that each group's public declarations, including type-only exports, point to the same declarations as the root.

For the Python API groups, the checker reads `__all__` from both the wheel and the source for each group. It reports missing source names and names exclusive to the wheel. The Python release comparison for 0.12.0 covers the root API. The groups were introduced later.

For TypeScript, the checker also compares the source and package public names in each group. It reports missing type-only exports, which have no runtime binding.

The JavaScript check imports each entry point from the installation. It compares names exposed at runtime with the source module and reports runtime omissions even when a type declaration still contains the name.

```text
node tools/check_installed_sdk_api_groups.mjs TYPESCRIPT_BIN_TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

<a id="責務と依存関係"></a>
## Responsibilities and dependencies

```mermaid
flowchart TD
    Apps["DAW / external apps / AI adapters"] --> Tools
    Apps --> Conversion
    Apps --> Rendering
    Apps --> Analysis["Audio Analysis"]
    Apps --> Generation
    Tools --> Plugin
    Tools --> Validation
    Conversion --> Validation
    Generation --> Validation
    Rendering --> Validation
    Validation --> Core
    Plugin --> Core
    Rendering --> DSP["Audio Processing / Portable DSP"]
    Analysis --> Audio["Shared PCM buffer contract"]
    DSP --> Audio
```

Core defines musical data, time, IDs and byte identity. PCM types are shared at an independent boundary so apps without OSTF documents can call Portable DSP. Conversion maps source formats to targets and Validation checks the target and coverage. Rendering produces output from validated scores or graphs. Plugin accesses devices through the host. Tools checks intent, target, permissions and revision before requesting an edit. The host owns commit, save and Undo.

<a id="共通の呼び出し契約"></a>
## Shared calling conventions

| The item | Recommendation |
| --- | --- |
| Naming | Names identify the operation and its target. Use camelCase in TypeScript and snake_case in Python and Rust. C ABI uses area prefixes and fixed symbols. Existing names remain callable. |
| Data | Separate OSTF source bytes from parsed data and include clocks and units on positions. PCM declares sample rate, channels, frames and layout. Applications own network and file access. |
| Diagnostics | Keep existing `SdkError` and its stable codes. New contracts return severity, entity ID or input path, location and reason. AI uses capabilities and codes when choosing actions. |
| Synchronous and asynchronous execution | Keep existing synchronous calls for short in-memory work. Add jobs for long conversions, renders and analysis where needed. Report phase and measurable progress and allow an unknown total. |
| Cancellation | Jobs check for cancellation at stage boundaries. Cancel before commit to avoid saving, and return the committed outcome after commit. Keep waits and progress notifications out of real-time processing. |
| compatibility | Version the SDK, documents, adapter contracts and C ABI independently. Expose operation limits and negotiate additional capabilities explicitly. |
| Rust and the C ABI | Keep the typed, safe Rust API. Add FFI at a separate boundary when a DSP wrapper is needed. Use fixed-width values, sized buffers, opaque handles and explicit destroy functions in the C ABI. Keep Rust and C++ internal layout outside the ABI. |

For new asynchronous contracts, the host receives progress and controls cancellation. Progress callbacks run off the processing thread. Operations that can return partial results identify the valid output range. Existing synchronous APIs, promises and error codes keep their calling conventions.

Future long-running jobs report accepted, running, completed, failed or cancelled states. Progress reports the phase, work or frames completed and the unit, with an optional total. Check the caller’s cancellation request before finalizing output. Applying or persisting results requires an explicit caller action. Rust returns typed results and diagnostics. Select C ABI operations individually and verify ranges, ownership, destruction and thread requirements.

<a id="core-entry-points"></a>

<a id="coreの機能別入口"></a>
### Core entry points

| Language | Import path |
| --- | --- |
| TypeScript / JavaScript | `ostf-sdk-development/core` |
| Python | `ostf_sdk.core` |

| Task | Supported input and operation |
| --- | --- |
| Open a Score or project | Read Core and OSTFP editions 5.4 and 6.0. |
| Package a standalone Score | Store the original Core bytes and create the matching Manifest. |
| Read the original bytes of a packaged document | Verify the path and SHA-256 declared in the Manifest. |
| Read notes, MIDI events, lyrics and phonetics in a range | Use Source Ticks in Core 6.0. A finite Visit note window uses Performance Ticks. |
| Find audio frame positions | Supply Source Ticks from Core 5.4 or 6.0 and the sample rate. |

The entry points call the same functions as the package root. Set separate limits for reading the package and each score range. [Example of reading notes from a project](API_REFERENCE.md#core-group-first-note)

<a id="conversion-entry-points"></a>

<a id="conversionの機能別入口"></a>
### Conversion entry points

The development build exposes existing Lite, Core and OSTFP conversions through the import paths below. The root and the functional imports reference the same public declarations.

| Language | Import path |
| --- | --- |
| TypeScript / JavaScript | `ostf-sdk-development/conversion` |
| Python | `ostf_sdk.conversion` |

| Operations | TypeScript / JavaScript | Python |
| --- | --- | --- |
| Convert Lite to Core | `convertLiteToCore` | `convert_lite_to_core` |
| Convert Core to Lite in strict mode | `convertCoreToLite` | `convert_core_to_lite` |
| Convert OSTFP to Lite in strict mode | `convertOstfpToLite` | `convert_ostfp_to_lite` |
| Convert Core to Lite and receive an outcome | `convertCoreToLiteResult` | `convert_core_to_lite_result` |
| Convert OSTFP to Lite and receive an outcome | `convertOstfpToLiteResult` | `convert_ostfp_to_lite_result` |
| Extract the OSTFP score and review omitted members and unresolved external assets | `projectOstfpToScore` | `project_ostfp_to_score` |
| Inspect the opening tempo in MusicXML 4.0 and stage a candidate for an existing Core score | `previewMusicXmlInitialTempo` / `stageMusicXmlInitialTempo` | `preview_musicxml_initial_tempo` / `stage_musicxml_initial_tempo` |
| Import a MusicXML repeat into standalone Core using an explicit measure map | — | `preview_musicxml_repeat` / `stage_musicxml_repeat` |
| Import a MusicXML repeat into OSTFP | — | `preview_musicxml_ostfp_repeat` / `stage_musicxml_ostfp_repeat` |
| Migrate standalone Core 5.4 to 6.0 and preserve recordings | `migrateCoreWithSuppliedResources` | `migrate_core_with_supplied_resources` |

Score extraction returns the exact Core bytes, with the original OSTFP, omitted member paths and unresolved external asset IDs reported separately. A DAW can show the bundled assets before saving the candidate as a standalone score. [The Fire Agreement](API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [JavaScript example](../../../../examples/sdk/inspect_ostfp.mjs) · [Examples of Python](../../../../examples/sdk/inspect_ostfp.py)

<a id="conversionresultの実装と拡張案"></a>
### ConversionResult implementation and proposed extensions

| Lite conversion implementation | meaning |
| --- | --- |
| `status: complete` | Complete conversion. |
| `status: partial` | Conversion with authorized omissions. |
| `status: rejected` | Structural refusal. |
| `report` | Input and output identities, coverage, and the locations of losses or refusals. |
| `candidate` | Output bytes of a complete or partial conversion. |

Invalid arguments, invalid inputs and exceeded limits follow the existing SDK error contract. [Core example](API_REFERENCE.md#core-to-lite-result) · [OSTFP example](API_REFERENCE.md#ostfp-to-lite-result)

Consider the following data structure when extending the contract to other formats or jobs. The Lite implementation reads existing fields from their locations in the report.

| The item | meaning |
| --- | --- |
| `status` | `complete`、`partial`、`rejected`, and for cancellable jobs, `cancelled`。 |
| `source` / `target` | Format, edition and profile. When supplied with source bytes, record size and SHA-256. |
| `candidate` | An output candidate for validation. Omitted after rejection or cancellation. |
| `diagnostics[]` | Code, severity, source and target locations, and reason. |
| `losses[]` | Source ID or path, source unit and value, and disposition such as unrepresentable, quantized or omitted by request. Include any substitute target location. |
| `validation` | Applied schemas and reference checks, coverage and deferred checks. |

Strict conversion is the default. If a MIDI export profile cannot carry pronunciation lyrics, reject the candidate and report where and why. A policy permitting losses can return a partial candidate with the same loss report. Review and project adoption are separate operations.

The TypeScript, JavaScript and Python development builds can import a MusicXML opening tempo into an existing Core score. The printed tempo field is `notation.marks[]` , and its playback tempo field is  `timeline.tempoChanges[]` respectively. Python can import a repeat into standalone Core using an explicit measure map. The repeat preview and staging compare the XML, Core and mapping by SHA-256. [MusicXML reference example](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="validation-entry-points"></a>

<a id="validationの機能別入口"></a>
## Validation entry points

| Language | Import path |
| --- | --- |
| TypeScript / JavaScript | `ostf-sdk-development/validation` |
| Python | `ostf_sdk.validation` |

| entrance | Check | TypeScript / JavaScript | Python |
| --- | --- | --- | --- |
| Core 5.4 | Resource declarations, Song references and take selection | `validateCoreResourceStructure`, `validateCoreSongReferences`, `validateCoreTakeGroups` | `validate_core_resource_structure`, `validate_core_song_references`, `validate_core_take_groups` |
| Core 5.4 / 6.0 | Lyric and voice references | `validateCoreVocalReferences` | `validate_core_vocal_references` |
| Core 6.0 | Take selection | `validateCandidateCoreTakeGroups` | `validate_candidate_core_take_groups` |
| OSTFP 5.4 | Staged checks, Manifest, resources and companion documents | `validateOstfp`, `validateOstfpManifestStructure`, `validateOstfpResourceStructure` | `validate_ostfp`, `validate_ostfp_manifest_structure`, `validate_ostfp_resource_structure` |
| OSTFP 6.0 | Bound members, take selection, Generation Context and Reproducibility references | `validateEditionOstfp` | `validate_edition_ostfp` |

Standalone Core diagnostics locate problems with JSON Pointers within the Score. OSTFP diagnostics also return the member path when it can be identified. Each operation applies its existing limits and error contract. [Runnable diagnostics example](../examples/sdk/validator-diagnostics.ja.md)

<a id="ostfpの検証とlite変換の対応範囲"></a>
### Scope of OSTFP validation and Lite conversion

| entrance | Validation | OSTFP to Lite conversion |
| --- | --- | --- |
| 5.4 score-only OSTFP within the Lite subset | The 5.4 validator checks the packaged data. | Returns a Lite candidate when the explicit wrapper ID matches. |
| 6.0 OSTFP | The 6.0 validator checks the packaged data. | The current converter rejects this input edition with `SDK.UNSUPPORTED_FORMAT` and refuse it. |
| 5.4 OSTFP with a tempo whose original decimal cannot round-trip | The saved package can still pass validation. | When numerical precision cannot be preserved, the conversion reports `SDK.NUMBER_RANGE` I return it. |

Distribution checks verify that each validator accepts its corresponding OSTFP edition and rejects the other. Use the Conversion contract to interpret the conversion outcome or refusal code after Validation succeeds.

<a id="rustプレビューのcoreとvalidation"></a>
### Core and Validation in the Rust preview

In Rust, use `ostf_sdk_development::core` to retain original bytes, read Core and OSTFP and calculate time. Use`ostf_sdk_development::validation` verifies Manifest bindings, supported ZIP members and SHA-256 for caller-supplied resources. Both export the same declarations as the crate root. Rust Validation stability is assessed for each of these checks. [Rust API and example](reference/rust/README.md)

<a id="tools-plugin-entry-points"></a>

<a id="toolsとpluginの機能別入口"></a>
## Tools and Plugin entry points

| Group | TypeScript / JavaScript | Python | What it provides |
| --- | --- | --- | --- |
| Tools | `ostf-sdk-development/tools` | `ostf_sdk.tools` | Negotiate operations with the host and Tool, stage scale or note splits and preview batch parameter changes. Project Sync handles authorized views and revisions. |
| Plugin | `ostf-sdk-development/plugin` | `ostf_sdk.plugin` | Read the parameter catalog supplied by the host and check proposals against current grants, values, revisions and automation blocks. |

Both entry points use the same functions as the public root. A compatible DAW or adapter handles plug-in discovery and loading, Apply and Undo, and delivery of notifications between hosts. [Execution of example.](API_REFERENCE.md#tools-plugin-group-example)

<a id="rendering-entry-points"></a>

<a id="midi試聴とテイク採用のプレビュー"></a>
### Preview of MIDI listening and take-up

Development Version Python Independent Entrance [ostf_sdk.midi_session](python/README.md#midi-session-preview) binds the Core 6.0.0 selection to a Tools revision 1 proposal. Query start, stop and selected track audition separately. Keep existing takes and prepare a new take and Comp output together. Check the source and revision again before saving.[Examples and Validation Ranges](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="renderingの機能別入口"></a>
## Rendering entry points

Use `ostf-sdk-development/rendering` for TypeScript/JavaScript and `ostf_sdk.rendering` for Python to call the existing serial graph renderer. Supply PCM and a graph ID to get output PCM and the number of processed frames. The FIR example outputs a three-frame response to a one-frame input. [Arguments, supported graphs and runnable examples](API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="audio-analysis-entry-points"></a>

<a id="audio-analysisの機能別入口"></a>
## Audio Analysis entry points

Use `ostf-sdk-development/audio-analysis` for TypeScript/JavaScript and `ostf_sdk.audio_analysis` for Python to compare PCM amplitudes and verify audits. Compute the maximum absolute or RMS error between PCM16 and PCM24 WAVE inputs with equal sample rates, channel counts and comparison frame counts. An audit can check the identities of recorded assets and reports and their bindings inside an OSTFP package. [Comparison requirements and runnable examples](API_REFERENCE.md#compare-bound-pcm-audio)

<a id="generation-entry-points"></a>

<a id="generationの機能別入口"></a>
## Generation entry points

Use `ostf-sdk-development/generation` for TypeScript/JavaScript and `ostf_sdk.generation` for Python to generate harmony, melody, bass, rhythm and phrases. With no Provider, built-in rules produce the candidates. Materialization checks the candidate against its input and returns a new Core. Harmony, melody and phrases can also be materialized in supported OSTFP packages. [Runnable example of generating and applying a candidate](API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

<a id="studioで確認できた変換と移行順"></a>
## Studio conversions and migration sequence

The local Studio checkout `dfbdc10` was inspected, including`ScoreImportData.h` for MusicXML reading,`SongMidi.cpp` for SMF export,`DawProject.cpp` for DAWproject export,`SynthVExport.cpp` for SVP export, and`Notation.cpp` for PDF export,`AudioExport.cpp` for audio export. These are source observations. Each input, output and fidelity claim needs its own test. Studio settings, selections and UI remain outside the shared SDK contract.

`MediaImport.cpp` supports SMF reading, and`DawProject.cpp` supports DAWproject reading.

Studio's save workflow also exports MusicXML. When evaluating an SDK migration, assess import and export separately and verify which notes, meters, repeats and notation marks each direction preserves.

| Paths inspected in Studio | SDK entry point and migration conditions |
| --- | --- |
| SMF import and export, DAWproject import and export, and SVP export | Conversion. Define supported versions and losses for each direction. Assess SMF and MIDI 2.0 separately. Test SVP notes and lyrics separately from voice-engine-specific expression. |
| MusicXML/MXL import and MusicXML export | Conversion. Use opening-tempo import as the starting point and qualify remaining musical elements and compressed containers as separate operations. |
| PDF notation and audio mix export | Rendering. Define notation layout inputs and outputs, and audio reproduction conditions for graphs, assets and plug-in state. Studio owns display settings and save dialogs. |
| Pitch, note and chord estimation and stem separation | Estimation belongs to Audio Analysis and returning separated audio belongs to Audio Processing. Qualify each algorithm’s inputs and outputs independently of the SDK’s current PCM comparison and standalone Portable DSP. |

1. Add a functional entry point in the official reference and link existing declarations and examples. This has no runtime or package impact.
2. Prototype loss reporting on the existing Lite conversion with matching inputs, outputs and diagnostics in TypeScript and Python. Start with an additive change that preserves names and return types.
3. Use a scoped MusicXML conversion to test the common contract for source, candidate and mismatch diagnostics. Verify notation, playback and losses with independent examples before adopting each operation.
4. Add grouped entry points for verified operations and check that they use the same declarations and objects as the root. Start with Core, Conversion, Validation, Tools, Plugin and Rendering, and exercise each new import in isolated installations.
5. For each SDK 1.0 candidate, record public names, dependencies, distribution platforms, ABI and independent host evidence. Evaluate Studio-specific code for migration once independent interoperability requirements and fixtures exist.

The first step updates docs and links. Common results need types and tests in both languages. General conversion, rendering and plugin connections need independent format-specific validation and can progress outside the 1.0 requirements.

TypeScript and Python support opening tempo and repeat import into standalone Core. Both support static routing and explicit recording-window review when importing repeats into OSTFP. Distribution tests use SCOPE.json to verify the same exports at the root and in Conversion. [SDK coverage](../../../../sdk/SCOPE.json)

<a id="project-sync-の購読管理"></a>
### Project Sync

Python version [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) receives the scope permitted by the host in ProjectView and updates each Subscription when ProjectSession changes.Undo and Redo use current privileges.[Examples](../examples/sdk/tools-editing/README.md#managed-project-sync) handles one-stage history on memory.

<a id="project-sync-の条件付き保存"></a>
### Project Sync

Python version [StoredProjectSession](python/README.md#stored-project-sync-preview) manage the revision of the subscription and the revision of SQLite.[Example of recovery](../examples/sdk/tools-editing/README.md#stored-project-sync) Then, the operation saved and the current storage contents that have lost the response are closely matched.
