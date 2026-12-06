<a id="ostf-toolsのマルチプラグイン操作設計"></a>
# OSTF Tools multi-format plug-in operation design

[![English](../../../images/nav/lang-en.svg)](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)



**Design proposal.** The snapshot under review is `8506af22` on `develop`. The published baselines are `ostf-v6.0.0` and `sdk-v0.6.0`. The observations below come from development-branch reference implementations. The common host contract is proposed. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases)

<a id="1-現行実装"></a>
## 1. Current implementation

| Area | Verified or implemented scope |
| --- | --- |
| Tool discovery and edit requests | The C++ header supplies a shared VST3 IID and proposal transport. The host checks selection and capabilities and owns accepted edits and Undo. [Editing Profile](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) |
| Read and compare values | TypeScript and Python parse Parameter Catalog revision 1: numbers, booleans, choices, ranges, units, semantic IDs with provenance, current values, grants, and project and catalog revisions. [Parameter Catalog](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) |
| Native plug-in operations | Windows references verify immediate writes, readback, audio, Undo and block steps for exposed VST3 and CLAP gain. CLAP also exercises real Boolean and choice writes. Evidence covers each tested fixture and operation. [Reference tests](../examples/sdk/tools-editing/README.md) |
| Persistence and synchronization | Both SDKs verify replacement of an existing device step in OSTFP. A live VST3 Tool supplied the proposal; tests cover resubmission after conflict and refresh of two open Tools after commit and Undo. [Project Sync](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) |
| AI and external apps | Local JSON pipes and MCP reference adapters expose immediate operations, receipts, Undo and some timed rendering. AI connection, delegation and disconnection have a separate contract. Selecting intent-matched parameters from natural language and a shared independent DAW connection are proposals. [AI connection draft](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) · [MCP reference](../../../../examples/sdk/tools-editing/parameter_mcp.py) |

Later macOS reference tests queried and edited output gain in AudioToolbox's Apple Multichannel Mixer, reapplied it to a fresh instance and undid the edit. Offline samples after reapplication matched the edited samples, and Undo restored the baseline. Loading native state alone did not recover the saved gain. Independent DAWs, third-party AU, AAX and a general host API remain unverified. The SDK's VST3 Tool ABI carries OSTF edit proposals. Hosts query ordinary instrument and effect parameters through the native APIs. [macOS result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

<a id="2-共通仕様とアダプターの境界"></a>
## 2. Boundary between the common contract and adapters

In the AU timing test, the saved 25% gain point corresponded to sample 375 and Apple's mixer accepted the schedule. The first PCM change was at sample 376, and the samples matched the expected 25% output continuously from sample 1536 to the end. Verify immediate catalog writes and sample-accurate step playback separately. [macOS result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

```mermaid
flowchart LR
    Client["DAW UI / 外部アプリ / AI"] -->|"許可された照会・提案"| Core["OSTF Tools 共通契約<br/>カタログ・値・権限・結果"]
    Core --> Host["DAWホスト<br/>対象解決・確定・Undo"]
    Host --> V["VST3"]
    Host --> U["AU"]
    Host --> A["AAX<br/>利用条件の確認後"]
    Host --> C["CLAP"]
    Host --> D["Portable DSP<br/>明示的に選択した処理"]
```

The host resolves an already loaded instance using stable track and device IDs. The client receives authorized `projectId`, `instanceId`, identity hints, operations and parameters. Keep vendor IDs in format-specific namespaces. Vendor or display names and knob order cannot identify another instance. Composite addresses and 64-bit IDs round-trip as opaque strings.

The VST3 and CLAP fixture adapters put linear gain's description, semantic ID and provenance in the same Parameter Catalog. Clients search their authorized view and propose an edit using the returned ID and unit. This ID is fixture-specific; adding terms to a shared vocabulary requires separate design. [Native replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

Subscribed clients can read catalog deltas. The host compares visible parameters, values and grants with the previous view on that connection. It detects VST3 and CLAP label changes even if Project Sync revision is unchanged. Subscription replacement or disconnect ends access through the previous connection. [Metadata rescan replay](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

| Catalog information | Approach |
| --- | --- |
| ID, name, description and meaning | Reuse revision 1, include semantic provenance, and address vendor-specific parameters by native ID. Add vocabulary for EQ, compression, reverb, delay or instruments after verifying the meaning with use cases. |
| Type, current value, range, unit and choices | Use numbers, Booleans and stable choice IDs. Calculate only with verified compatible units. Display strings are for the UI and do not imply values or units. |
| Conversion | Reuse revision 1 linear conversion where applicable. Adapters own logarithmic, nonlinear and enumerated conversions and readback. Report the observed value and conversion precision. |
| Capabilities | Discover read, immediate write, saved timeline automation, timed block operations, modulation and state restoration independently. Start with existing grants and negotiation. Use a separate versioned contract for properties such as granularity that the strict catalog cannot hold. |

<a id="共通契約をどこまで定めるか"></a>
### What belongs in the common contract

| Layer | Shared responsibility |
| --- | --- |
| OSTF Tools Core | Defines catalogs, operation capabilities and versions, proposal decisions and commit results. Reuses TypeScript and Python validation at the common entry point. |
| Host | Owns project target, user and connection grants, confirmation, Undo, Save and Project Sync publication order. |
| Format adapter | Handles native IDs, conversion, plug-in limits, execution thread, notifications, readback and restore. Determines the supported operations for each instance. |
| Client connection | DAW UI, apps and AI call the same host operations. Local pipes and MCP are reference transports. Transport selection does not imply plug-in access. |

Common values include type and unit. Treat `% wet`, `dB` and normalized values as separate domains. Expose vendor controls by original ID. A semantic ID needs documentation or measurements for its target and effect. Users can specify an ID and value directly for parameters with unverified semantics. Refresh the catalog when domains, choices or grants change. Preserve native state through the existing save path; public values alone do not reconstruct the full state.

<a id="3-各形式で見込める範囲と制約"></a>
## 3. Expected coverage and limits by format

| Format | Potential native coverage | SDK and implementation conditions |
| --- | --- | --- |
| VST3 | `IEditController` exposes ParamID, normalized and display values, and flags. Send a change queue to the processor. Share operations where exposed metadata and conversions are known. Matching numeric operations were tested on Windows. | Steinberg SDK 3.8 onward is under MIT as described in the cited license. Check the selected version and trademarks. The current OSTF IID contract continues. [Parameters and automation](https://steinbergmedia.github.io/vst3_dev_portal/pages/Technical%2BDocumentation/Parameters%2BAutomation/Index.html) · [Steinberg license](https://steinbergmedia.github.io/vst3_dev_portal/pages/VST%2B3%2BLicensing/VST3%2BLicense) |
| CLAP | Read ID, plain value, range and flags in `clap.params`. Use events during processing and `flush` as applicable outside it. `clap.state` enables saving and restoring state. Reflect rescans in catalog revisions. | The official headers use MIT. Check extensions, threads and target granularity at runtime. Section 1 lists the Windows checks. [Parameters](https://github.com/free-audio/clap/blob/main/include/clap/ext/params.h) · [State](https://github.com/free-audio/clap/blob/main/include/clap/ext/state.h) · [License](https://github.com/free-audio/clap/blob/main/LICENSE) |
| AU | Use AudioToolbox C API for standard mixer gain. A separate AUv3 reference unit verified 64-bit `AUAudioUnit.parameterTree` IDs, immediate edit and Undo, `fullStateForDocument` persistence, and offline steps and ramps. Third-party AU and dynamic tree rebuild remain unverified. | Uses macOS and the Xcode macOS SDK. Apple also publishes an iOS host example. Check OS, AU generation, signing and distribution separately. [Apple host example](https://developer.apple.com/documentation/audiotoolbox/incorporating-audio-effects-and-instruments) · [AUv3 migration](https://developer.apple.com/documentation/audiotoolbox/migrating-your-audio-unit-host-to-the-auv3-api) · [Apple terms](https://developer.apple.com/support/terms/) |
| AAX | Consider public parameter access, notifications and state restore after confirming an Avid-authorized host path. Loading, querying and editing in an independent DAW remain unsupported. | The review located a plug-in development SDK requiring registration and a commercial clickwrap agreement. Developer testing requires an iLok license and distribution for regular Pro Tools requires PACE signing. The cited page did not establish independent host SDK, permissions or distribution rights. Confirm directly with Avid. [Avid AAX SDK](https://developer.avid.com/aax/) |

Published AUv3 material describes macOS, iOS and tvOS extensions. OSTF reference testing here covers macOS. Check the selected Xcode matrix for the build host and execution OS separately, and use Apple's SDK terms and the distribution route. Pro Tools Scripting SDK features under Avid's separate agreement do not establish AAX loading permission or capability for independent DAWs. [Apple platforms](https://developer.apple.com/documentation/AudioUnit) · [Xcode matrix](https://developer.apple.com/xcode/system-requirements/) · [Avid Scripting SDK](https://developer.avid.com/scripting/)

<a id="4-ai外部アプリ共通の操作入口"></a>
## 4. Shared controls for AI and external apps

The names below illustrate host operations. Additions to the SDK are decided during implementation.

1. Use `listInstances` to find authorized targets on the song and tracks. Use `readCatalog` to discover their current types, semantics and permitted operations.
2. `previewChange` reuses `set-typed-plugin-parameter` and validates `projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, `after` and the unit for numbers. Keep the displayed rationale separate from operation data. Refuse a stale proposal if grants or target change.
3. `applyChange` accepts the confirmed proposal in the host and rechecks grants, revisions and native value just before commit. The adapter transfers the value to the processing thread. Start with a single immediate numeric edit. Return the committed revision and Undo ID after successful readback.
4. Return machine-readable codes such as `applied`, `unchanged`, `denied`, `unsupported`, `stale`, `invalid-value` and `native-failure`. If recovery fails and the value is uncertain, report unknown state and requery the instance. Match the request ID and input on retries to prevent duplicate writes.
5. `undoChange` invokes host Undo and checks the revision and intervening manual edits. The host tests recovery in advance and advertises only operations it can restore exactly.

Show the selected instance, current and proposed values, rationale and semantic ID at confirmation. The host confirms each target and revalidates before committing. Results include the observed value. If the edit was applied but its reply was lost, look up the receipt on the same connection. If readback or restoration leaves the state uncertain, report it, stop new edits and reopen the target. Start with one parameter per proposal and treat multi-plug-in transactions as a separate capability.

For “reduce the reverb,” propose changing wet amount from 30% to 20% only if both the instance and exposed wet parameter are unambiguous. If the semantic mapping or unit is unavailable, return `unsupported`; verify the target if several match. “Make the synth fuller” or “sharpen the bass attack” likewise require a verified match between parameter and intent. The AI connection controls what is sent to an external AI. Read and write grants are independent.

<a id="別プロセスから即時変更を再現する"></a>
### Replay immediate edits from a separate process

In the local JSON pipe reference, one UTF-8 JSON line is one request. `describe` returns operations and their schemas. The host manages read and write grants per connection and owns approval and native operations. An independent host can start with the following exchange.

| Operation | Client input | Observed host result |
| --- | --- | --- |
| `list-instances` / `read-catalog` | List request or an `instanceId` from that list | Exposed catalog and current values. Unauthorized instances return `null`. |
| `preview-change` | `instanceId` and typed proposal as a JSON string | `checked` if target and revisions match. Preview performs neither write nor confirmation. |
| `apply-change` | The same previewed proposal and a connection-scoped `requestId` for retry | After approval and native readback, returns `applied`, project revision and actual value. A matching retry repeats neither approval nor write. |
| `read-change-receipt` | The same `instanceId` and `requestId` | The committed Apply or Undo result. A different target returns `not-found`. |
| `undo-change` | `instanceId`, committed `projectRevision` and a dedicated Undo `requestId` | Checks current approval and revision, returns original value and new revision. To recover a lost reply, resend the original revision and request ID. A different target without an eligible Undo returns `no-undo`. |

On Windows, a separate Python client replayed this sequence against native VST3 and CLAP. Each target received two approvals and writes, Apply and Undo, and recovered its original native state. The AUv3 form compares both PCM streams before approval and after the client exits. Gain addresses round-trip as decimal strings. [Pipe replay](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [AUv3 PCM comparison](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

If a managed client exits during confirmation, the reference host revokes that connection and closes its reply loop before writing to the exited process. The VST3 and CLAP fixtures verified that no commit receipt or native state change occurs.

The checker can start another host executable with `--host-adapter`. A test project with two targets verifies catalog access, wrong-target rejection, Apply and Undo, and retries. Find percentage gain by `gain.linearMultiplier` or an explicitly supplied public ID. The checker compares PCM and saved and restored state using host observations. [Run the test](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

The independent JavaScript test host uses the TypeScript SDK to validate catalogs and proposals and tracks revisions, Undo and retry results. A Python checker sent changes to two devices with distinct public IDs. The host compared Float32 PCM after Apply and Undo and recorded two writes per device. This fixture uses software gain without loading a DAW or native plug-in. [JavaScript test host](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs)

In the save test, the host saves the next revision to fixture JSON before returning Apply or Undo. Restart reproduces the stored gain and PCM. Result lookup and Undo history are per connection and do not carry forward from the previous connection. Save failure preserves revision and gain. This is the test host's contract. Verify a DAW's storage separately. [Restart replay](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py)

Give an external restart adapter the checkpoint with `--checkpoint PATH` and have it accept `--reopen`. The test project exposes `lead` and `backing` at 75% and 50%. Read public gain IDs, project ID and revision from the catalog. PCM inputs are `[0.5, -0.25, 0.125, 0]` and `[-0.5, 0.125, 0, 0.25]`. The host reports four measured samples per device as JSON lines prefixed `OSTF_PCM ` on stderr, with `phase` (`open`, `apply-change`, `undo-change`), `revision` and `pcm` arrays keyed by both IDs. Saving to a missing parent produces `checkpoint-failed`. The adapter chooses the storage format.

Both AUv3 devices use `[0.5, -0.25, 0.125, -0.5]`. The adapter embeds state in OSTFP and saves it to SQLite. Each reopen starts Project Sync with a fresh identity and revision 1. Storage revision survives. A proposal from the old connection is rejected for its mismatched target. The test checks that a failed save leaves the initial value and that Undo restores the exact preceding OSTFP. [AUv3 restart adapter](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py)

Windows VST3 and CLAP reference adapters use the same OSTFP checkpoint contract. In `--vst3-clap-fixture` observations, `pcm.lead` is mono VST3 and `pcm.backing` is left and right CLAP. The probe retains the original first-sample check and returns four samples per channel via `render-pcm`. [VST3 and CLAP restart adapter](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py)

With `--evidence` and `--host-build`, the checker writes new JSON only after all checks pass. It records five stages of requests and replies, observed PCM, SHA-256s of the executable and specified inputs, and the saved file SHA-256 read after exit. The native adapter reports the OSTFP identity within SQLite on `OSTF_SAVED ` lines. The checker compares that identity across reopen and Undo separately from the database file identity. The evidence omits file contents and command lines. [Export evidence](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Use `--verify-evidence FILE` to verify without running the host. It reconstructs edits from the reported catalog and compares all five request and reply stages, revisions, PCM and reported OSTFP identities. If original files are available, use `--identify LABEL FILE` with the original label to check their identity. Correlate provenance with CI or the host's execution log.

<a id="時刻を指定する操作の公開"></a>
### Expose timed operations

The current reference pipe and MCP `describe` advertise typed immediate edits. Compatible hosts can connect saved step points to their save path. The AUv3 offline linear ramp is negotiated separately on a host-issued block. `automate` alone establishes neither external block access nor ramp support. [Linear ramp contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

When the host enables timing on a connection, JSON `read-timed-offer` and MCP `ostf_read_timed_offer` return operation, parameter, block ID, sample rate and frame count. Only parameters with both read and automation grants are visible. The same connection uses `preview-timed-render` and `render-timed`; after approval and revalidation the host renders offline once. A different connection, expired block or grant revoked during confirmation is refused. The reference returns one PCM block. DAW playback and saved automation require their own integration and tests.

| Format | Operation checked by a separate MCP client | Verified scope |
| --- | --- | --- |
| VST3 | Step | Windows, 48 kHz, 4 mono frames. Output at frames 1 and 3 and retained 25% gain. |
| CLAP | Step | Windows, 48 kHz, 4 stereo frames. Both channels at frames 1 and 3 and retained 25% gain. |
| AUv3 | Linear ramp | macOS, 48 kHz, 512 mono frames. PCM after confirmation, refusal on a second instance and refusal of replay. |
| AAX | Unimplemented and unverified | Avid lists AAX plug-in development and Pro Tools scripting separately. The review found no public evidence for the conditions of independent host integration. |

[VST3 and CLAP replay](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [AUv3 result](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385) · [Avid SDK listing](https://developer.avid.com/audio/)

An MCP render response provides sample rate, frame count, channels and PCM layout in `audioFormat`. The CLAP fixture returns `planar`: four samples of channel 0 followed by four of channel 1. The host reports an error if the number or values of samples violate the format. [PCM response contract](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery)

The reference pipe limits a reply to under 128 KiB. For one second of 48 kHz stereo it returns a temporary audio ID, format, length and SHA-256. The same connection reads ranges up to 16 KiB and checks the assembled hash. If the render reply was lost, the same connection looks up the audio ID with the original block ID. Other connections and expired IDs are refused. A range retry yields the same bytes without another render. [Chunk reads and recovery](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit)

<a id="5-portable-dspとの関係"></a>
## 5. Relationship to Portable DSP

Portable DSP processes audio independently. The host can publish supported node catalogs as separate targets. If the original plug-in is unavailable, present audition, candidate nodes, mappings and unmigrated items. Apply the substitute only if selected. Preserve original state and references; shared names and units do not imply identical sound. Available renders and frozen audio can preserve the original sound. [Standalone Portable DSP](../sdk/portable-dsp/README.md)

The OSTF Tools reference host connects standalone C ABI fixed gain. A Windows MCP process rendered 48000 stereo frames at 48 kHz and verified both channel gains changed at frames 1 and 47997. After cancelling the original reply, it recovered the audio ID and verified 768000 interleaved bytes against SHA-256. The host adapter splits at steps and issues the audio ID. Fixed gain remains available through the standalone C ABI. [MCP replay](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Fixed gain C ABI example](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain.py)

The standalone C++ `GainTimeline` and `GainSmoother` examples handle ramps. An OSTF Tools ramp starts at the original gain, so the host passes its first changing sample one frame later. A length of 8 from OSTF frame 508 interpolates from Portable DSP frame 509 and reaches the target at 516. Windows MCP verified all 768000 stereo bytes after reply cancellation, including a second ramp starting on the first ramp's endpoint. [Standalone ramp example](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp)

The C ABI also supplies a per-stream handle retaining the C++ `GainSmoother`. Creation takes channel count, maximum block width and maximum events; audio processing uses preallocated event storage. The C ABI follows Portable DSP frame rules. The reference host translates the OSTF start frame. Windows checks ran the existing fixed gain on old and new libraries and resolved the added ramp symbols on the new library. [Current C ABI declarations](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

<a id="6-移行実装順"></a>
## 6. Adoption and implementation sequence

The common immediate gain test lists two authorized instances, sets the selected gain to 25% and invokes Undo. Each adapter maps native IDs; the client uses IDs in the public catalog. A proposal sent to another instance is rejected; retry returns the committed result. Windows VST3 and CLAP and macOS AUv3 share this procedure. [Replay instructions](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [Shared client test](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py)

| Phase | Scope and verification |
| --- | --- |
| 1. Minimum shared entry point | Reuse Parameter Catalog revision 1 and typed proposals for lookup, negotiation, immediate numerical edit, readback and Undo. Run matching TypeScript/Python requests on Windows VST3 and CLAP. Check hidden IDs, missing grants, stale revisions, rounding, manual edits, retries and Undo. Low to medium cost. Next, identify the shared callback boundary in the live fixtures. |
| 2. Compatibility with existing implementations | Keep VST3 Tool IID, proposal revisions, saved automation and Project Sync verification. The contract needs no Core or OSTFP migration. Use existing Production documents and assets where native state can be saved. Treat catalogs and grants as runtime data. |
| 3. Extend coverage | Verify choices, booleans, saved point insertion and replacement, timed block events and state restore separately. On macOS verify AU enumeration, changes, restoration and tree updates. AAX design depends on confirmed Avid terms. Medium to high cost. |
| 4. External connection | Design optional access for external apps and AI through the same host contract. MCP and REST are options. Verify project and operation grants, user confirmation, retry and recovery after disconnect. Medium cost. |

Immediate gain has a phase 1 reference implementation. Next, use `--host-adapter` to replay the same requests in a test project in an independent DAW. Compare readback and PCM for both devices, save and reopen, Undo and retries. This needs a host-specific test adapter and environment. Phase 4 already has local MCP and JSON pipe references. A network transport requires separate checks of connection grants, project binding, revocation and outcomes at each disconnect point.

For each format, record the adapter and plug-in combination, OS, supported operation, readback precision, save and reload, and measured scope. Matching the same plug-in in different hosts and reproducing the same common procedure on different plug-ins are separate conformance tests.
