# Compare OSTF Tools edits in two hosts

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tools-editing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/tools-editing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tools-editing/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/tools-editing/README.md)



## Try one plug-in parameter edit

The experimental Node.js host lists the granted parameters of an already loaded instance. The simulated vocal reverb moves from 35% to 25% wet mix after confirmation and returns to 35% with Undo.

```mermaid
flowchart LR
    Read["Read 35%"] --> Check["Propose and check 25%"]
    Check --> Apply["Confirm → set and read back 25%"]
    Apply --> Undo["Undo → read back 35%"]
```

The example uses the SDK request envelope with revision 1, operation `set-plugin-parameter` and target `plugin-parameter`. Its input has `projectId`, `instanceId`, `parameterId`, `baseRevision`, `catalogRevision`, `before`, `after` and `unit`. The host checks the scope, permissions, revisions, range and current value again at confirmation. Only the host supplies confirmation. Replaying an applied request is stale.

The simulated backend keeps one continuous numeric value in memory, reads it back synchronously and supports one Undo slot. The following examples exercise native plug-ins and saved state.

```sh
npm --prefix sdk/typescript run build
node --test examples/sdk/tools-editing/plugin-parameter.test.mjs
python examples/sdk/tools-editing/test_plugin_parameter.py
```

[Reference host](../../../../../../examples/sdk/tools-editing/plugin-parameter-host.mjs) · [Runnable checks](../../../../../../examples/sdk/tools-editing/plugin-parameter.test.mjs)

Both reference hosts replay the same 19 steps. The shared request stream is byte-identical, and both hosts report 25.5% after Apply and 35% after Undo. [Shared cases](../../../../../../examples/sdk/tools-editing/plugin-parameter-vectors.json)

## Apply the same request to a live VST3

Build the Windows VST3 fixture and loader, then run the bridge below. Both SDKs encode the same proposal bytes. The Python reference host checks the grant and revision before sending a compare-and-set to the native loader. The loader keeps the same plug-in instance active and verifies four rendered samples on each change.

```mermaid
flowchart LR
  Request["Identical JavaScript and Python requests"] --> Host["Python host · grant and revision"]
  Host --> VST["VST3 loader · set and read back"]
  VST --> Audio["Audio · 35% → 25.5% → 35%"]
```

The replay refuses a revoked grant and an edit for another instance. After a separate edit sets 50%, stale Undo leaves the audio at 50%. The Windows fixture tests immediate gain changes at block start. Project files and timeline automation are separate work.

```powershell
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3
```

[Build the Windows fixture](../../../sdk/cpp/README.md#windows-native-module-smoke-test)

## Compare the live VST3 and CLAP gain controls

Use a fresh typed catalog to check a proposed gain change. The SDK checks the target, revisions, read and write grants, current value and domain. The host owns confirmation and native dispatch. Existing SDK signatures are unchanged.

For Apply and Undo the synchronous reference adapter must return the exact observed value with `applied`. A missing, mistyped or different value produces `reopen-required`. The write may already have occurred. Reopen and inspect the device before retrying. The reference host does not issue a success receipt or advance the revision in this case. The Python session also closes Project Sync and revokes client handles.

- Japanese — When applied and undo, match the type and contents of the returned value.If the result is unknown, please reopen the session, check the current value and try again.
- Español — Al aplicar o deshacer se comprueban el tipo y el valor devuelto. Si hay dudas, vuelva a abrir la sesión y consulte el valor antes de reintentar.
- 简体中文 — Check return type and content on apply and Undo. If uncertain, reopen and read current values before retrying.

After building TypeScript, run `python tools/check_selected_velocity.py --operation immediate`. The installed packages check three parameter types, all 16 grant combinations and five decisions per combination. The reference tests also inject invalid readback during Apply and Undo.

Build the independent Portable DSP CLAP gain and host test. Set `$ClapHost` and `$ClapGain` to the resulting host executable and gain module. Run the same bridge with both formats:

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain
```

The same logical Gain ID maps to each fixture's native parameter ID. Both hosts use the exact values 37.5% → 25% → 37.5% and return the same receipts. The CLAP adapter converts percent to linear gain and delivers a parameter event at the start of a stereo processing block. It refuses 25.5% in this exact-readback fixture because its Float32 gain cannot return that precise percentage. The VST3-only replay still covers 25.5%.

Both native sessions check that Undo leaves a later 50% manual edit intact. This comparison writes immediate values to the test modules. See [saved typed parameter editing](#saved-typed-parameter) for the separate OSTFP save and Project Sync replay.

The Windows VST3/CLAP and macOS AUv3 reference tests use the same client replay. It selects one device, previews a change to 25%, confirms it, reads the same receipt on retry, and restores the original value with Undo. A second device keeps its original settings and audio. Run the Windows command above or the AUv3 job in the SDK distribution workflow.

To exercise both plug-in formats in one reference session, run `check_mixed_native_parameter.py --au AU_PROBE --clap CLAP_PROBE CLAP_MODULE` on macOS with the fixtures built by `tools-au-clap-reference` in the SDK distribution workflow. On Windows, replace `--au AU_PROBE` with `--vst3 VST3_PROBE VST3_MODULE`. The client edits and undoes each device in turn, compares every rendered sample of each device with its own expected output, and checks that the other device's native state is unchanged. Add `--pipe` to run the client in another Python process over a local JSON connection. The host checks the native PCM before dispatching each approved Apply and Undo and when the client exits.

To check OSTFP save, reopen and Undo for the macOS pair, pass `--au-clap-fixture --host-adapter python3 examples/sdk/tools-editing/au_clap_checkpoint_adapter.py AU_PROBE CLAP_PROBE CLAP_MODULE` to `check_parameter_checkpoint.py`. For a saved-checkpoint trace with both device bindings, use the full command in the workflow job.

The replay also tests two retry cases. Resending the original proposal with a new request ID after Apply returns `stale` and creates no receipt. Sending a different, valid proposal with the original request ID returns `request-id-conflict` and keeps the original receipt. The same run checks the project revision, audio and Undo.

The same replay also runs from a separate Python process over local JSON pipes. Use the same four fixture paths with `check_parameter_pipe.py` to check that only the successful Apply and Undo request approval and write to each device.

The native pipe scenario also changes the selected device to 12.5% while the client’s 25% proposal is awaiting host approval. Even when the approval returns yes, Apply reports `stale`. The test checks the new native value, the untouched peer, the unchanged project revision and the absence of a receipt or Undo entry for the rejected proposal. The AUv3 probe also compares rendered samples from both devices.

For an Undo whose reply was lost, look up its receipt or resend the same request ID and the project revision supplied to the original Undo. The host returns the saved result without another approval, write, or revision change.

To test another host, open a disposable project with exactly two visible instances. Each must expose a readable and writable percentage gain that can accept 25% and starts at a different value. The checker uses a gain marked `gain.linearMultiplier` or one selected with `--gain-id INSTANCE PARAMETER`. Pass the host executable and all its arguments after `--host-adapter`. The host handles confirmation. The checker verifies client-visible results and restoration of the catalog values. Use the host's own measurements to verify audio and persistence.

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
```

To try the checker without a DAW, build the TypeScript SDK and launch the JavaScript gain fixture below. The host measures both Float32 outputs and checks that each device gets only one Apply and one Undo.

```console
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_parameter_pipe.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs
```

Before reading the instances, the checker negotiates proposal revision 1 and the `set-typed-plugin-parameter` operation on `plugin-parameter` from the host's `proposalCapabilities`. Apply and Undo must advertise host confirmation. A host can advertise other operations or revisions alongside this contract.

The checker validates each returned catalog, including omission of values that the client cannot read. Both instances must report the same project revision after Apply, receipt retry and Undo. Use `--include-unreadable-parameter` on the JavaScript fixture to exercise a catalog with an additional descriptor without a readable value.

To check mixed grants on one connection, mark one visible instance with `--read-only-instance INSTANCE`. Both gains remain readable. The checker verifies that Preview and Apply to the read-only gain are denied without a receipt or a project revision change. It then applies and undoes the writable gain while the read-only peer keeps its original value.

```console
python examples/sdk/tools-editing/check_parameter_pipe.py --read-only-instance backing --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --read-only-backing
```

The macOS AUv3 parameter-tree test runs the same mixed-grant checker with two native instances. It marks `copy` read-only, applies and undoes `mix`, and verifies the PCM of both instances at the confirmation boundaries and after Undo.

Before running any edit, the checker validates the host’s advertised proposal capabilities. Replies must be complete UTF-8 JSON objects within the frame limit. Duplicate keys and non-JSON numeric constants are rejected.

To check saving and reopening, run the checkpoint example below. It uses its own temporary JSON file and checks gains, project revisions, and the audio of both devices across fresh host processes. Old proposals are rejected after reopening and receipts stay with their original connection.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py
```

Pass `--host-adapter HOST_EXECUTABLE HOST_ARGUMENTS` to run the restart scenario against another host. The checker supplies `--checkpoint` and `--reopen`, discovers project and gain IDs from the catalog, and compares actual PCM samples reported by the adapter. The JavaScript fixture can exercise a different project ID, parameter IDs, and starting revision with `--alternate-identity`.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --host-adapter node examples/sdk/tools-editing/parameter-pipe-host.mjs --alternate-identity
```

The macOS AUv3 checkpoint adapter uses a native Audio Unit probe and saves plug-in state in OSTFP through SQLite. Build the probe with the AUv3 step in the SDK distribution workflow, then run the command below. Each reopen starts a fresh Project Sync session while retaining the saved gains and audio.

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_parameter_checkpoint.py --au-fixture --host-adapter python3 examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py AU_PARAMETER_TREE_PROBE
```

<a id="verify-vst3-clap-checkpoints"></a>

On Windows, build the VST3 loader and CLAP host probe with the fixture instructions above. Pass paths to the two probe executables and the two gain modules. The checkpoint checker compares four rendered samples per channel across save, reopen and Undo.

To use the installed SDKs for this check, set OSTF_TEST_INSTALLED_PYTHON to the isolated wheel directory and OSTF_TEST_INSTALLED_NPM to the isolated npm package directory. The native adapter uses the wheel, and the JavaScript reference host and state reader use npm.

```powershell
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --host-adapter python examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py VST3_PROBE VST3_MODULE CLAP_PROBE CLAP_MODULE
```

Add `--direct-ostfp` after `vst3_clap_checkpoint_adapter.py` in the native VST3/CLAP command to save the checkpoint as a raw OSTFP archive. The fixture keeps its storage revision and receipts in an adjacent SQLite journal. On reopen it reads the archive and requires an exact match with the journal before restoring the plug-ins. Use both files together. This fixture runs a single writer. Normal reopen refuses mismatched pairs. To finish an interrupted edit or Undo, reopen with `--direct-ostfp --reopen --recover-publication`. The fixture replaces the old file only if its exact identity matches the recorded predecessor and the journal has the receipt for the current checkpoint.

On macOS, add the same `--direct-ostfp` option after `au_parameter_checkpoint_adapter.py`. Run `python3 examples/sdk/tools-editing/test_direct_checkpoint_publication.py --native-au AU_PARAMETER_TREE_PROBE` for the AUv3 Undo interruption replay.

For an interrupted first save, the same explicit recovery publishes the staging file ending in `.initial` when its identity matches the committed initial save receipt. Keep the staging file and SQLite journal together. After a successful first publication consumes the staging file, this recovery cannot recreate a subsequently deleted OSTFP.

The Windows native Undo interruption test commits Undo to the journal and interrupts the file replacement. It verifies that the first request and its retry require reopening, then compares the recovered OSTFP byte for byte with the file from before the backing gain edit. The restarted host restores both PCM streams, rejects the prior session’s edit, and starts with fresh receipts and Undo history.

Add `--evidence FILE --host-build LABEL` before `--host-adapter` to record requests, replies, measured PCM, and SHA-256 identities in a new JSON file. Use `--identify LABEL FILE` for each adapter script or plug-in binary you want to identify. Failed checks leave no report. Native fixture reports distinguish the identity of the SQLite file from the OSTFP it contains.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --evidence checkpoint-trace.json --host-build javaScript-fixture
```

Use `--verify-evidence FILE` to recheck a report without running the host. The checker compares the recorded commands, replies, PCM, and saved OSTFP identities with the fixture's expected behavior. To verify an input file you received with the report, use `--identify LABEL FILE` with the original label.

For evidence recorded with `--source-commit`, use the exact checker bytes from that commit. The published source ZIP supplies those bytes even if a Windows checkout has converted the script to CRLF.

If an external host uses its own opaque instance IDs, pass `--instance-ids LEAD_ID BACKING_ID` before `--host-adapter`. Use the IDs from the host's catalog. The two IDs must be distinct and remain stable across the fixture's restarts. Keep the PCM observation keys `lead` and `backing` because those labels identify the test signals. The evidence records the ID mapping and uses it during offline verification. Earlier reports use the default IDs `lead` and `backing`.

If the host does not label the fixture gain with `gain.linearMultiplier`, pass `--gain-id INSTANCE PARAMETER` before `--host-adapter` for each affected instance. For example, `--gain-id lead level-a --gain-id backing level-b` selects two published IDs. Each must identify a readable and writable percentage gain. The evidence stores the mapping so `--verify-evidence` uses the same IDs after restart and without running the host.

Native checkpoint evidence uses revision 6. The checker reads `list-instances` and compares the selected devices with their catalogs before proposals in every host process. Revision 6 adds this check before the first Apply and in the save-failure trial. Reports from revisions 1–5 are replayed in their original order. The JavaScript fixture produces revision 2.

Before the first Apply in a fresh host process, the checker verifies that both selected catalogs refer to the same open project, identify the expected instances, and report the opening revision and gain values. A mismatch stops the run before it sends an edit.

The checker also verifies both catalogs immediately after reopening a saved checkpoint and after reopening the Undo result. It checks the expected session identity, revision and saved gains before sending the next receipt request or edit. The recorded request sequence stays the same.

The checker validates the adapter's live JSON replies and offline evidence with the same catalog rules. It rejects duplicate JSON members, unsupported catalogs and replies for a different instance before sending the next request.

Use `--require-instance-scope` when the test connection is authorized to see exactly its two fixture devices. At discovery and at the edit sessions after restart, `list-instances` must return exactly those IDs. The flag also checks recorded listings with `--verify-evidence` for trace revision 2 or later.

The native check opens the same saved OSTFP twice without an intervening save. A proposal previewed in the first process returns `wrong-target` in the second, even though its live revision starts at 1 again and the saved content is identical. Revision 4 records both openings so offline verification can check the rejected Apply, absent receipt, PCM, and available OSTFP identifiers against the last confirmed checkpoint.

Before Preview and the retry from a fresh session, the checker verifies that both catalogs describe the expected devices at the opening project revision and retain the saved gain values. The retry only proceeds after the checker verifies that the second session has a new project ID. Older reports preserve their recorded request order.

Use `--require-saved-ostfp` with `--evidence` or `--verify-evidence` to check OSTFP persistence. This mode requires archive observations at every stage. For a durable stage the adapter reports `medium: "sqlite"` for a SQLite container or `medium: "file"` for a directly saved OSTFP. The checker fingerprints the nonempty checkpoint at the supplied path after the process exits. For a direct OSTFP file it checks that the fingerprint equals the final archive observation. The failed-save stage must leave no checkpoint file. The first Apply must change the archive and advance storage revision once. The default mode also accepts audio-and-protocol traces without saved OSTFP identities.

With both `--require-saved-ostfp` and `--require-device-bindings`, the live checker opens each direct OSTFP checkpoint with the SDK edition reader. It compares the reported archive hash with the bytes it reads and resolves each listed device in its saved Production channel. It verifies the plug-in format, product ID and bound native state. This conformance check reads up to 16 MiB of ZIP data and allows 1,000 members and 64 MiB of expanded data. Offline replay verifies the recorded identities and reply sequence.

For a native adapter that stores the checkpoint in SQLite, add `--artifacts DIR` with `--require-saved-ostfp` and `--require-device-bindings` to retain and verify the OSTFP exports. The adapter receives `--export-ostfp PATH` and writes the final saved OSTFP bytes to that new file after it finishes the stage. The checker expects six exports named after their replay stages and skips the deliberately failed Save. Pass `--artifacts DIR` again with `--verify-evidence` to verify the saved bytes, device bindings and recorded protocol offline.

Add `--require-device-isolation` to verify saved native state before the first Apply and immediately after the second Apply. For these observations the adapter receives `--export-ostfp-observation PHASE PATH`, in addition to the final stage exports. The checker compares the bound native state bytes for both devices and requires each edit to change only its target. Pass the same flag and `--artifacts DIR` during offline verification.

The Windows distribution workflow builds the VST3 reference module and CLAP gain module, runs the strict save and Undo check, and uploads `windows-tools-checkpoint`. Download that artifact to recheck the JSON. When the four original binaries are available, use `--identify` with `vst3-probe`, `vst3-module`, `clap-probe` and `clap-module` to match them against their recorded identities.

The macOS workflow also publishes `macos-tools-checkpoint`. A separate Linux job downloads both reports and rechecks them without opening a plug-in. Use `--expect-fixture au` or `--expect-fixture vst3-clap` with `--verify-evidence` to require the expected native fixture.

The mixed AUv3 and CLAP workflow on macOS also requests the two intermediate OSTFP exports. The `macos-au-clap-checkpoint` artifact contains all eight exports in its `exports` directory. The Linux job checks both devices' saved state changes offline.

The macOS same-product AUv3 trial uses the same eight-file check with two instances of one AU component. It distinguishes the instances by their saved channel and device IDs. A synthetic package with two devices of that same product on one channel also tests an exchanged mapping.

<a id="effect-roots"></a>
### Find VST3 and CLAP in selected folders

After installing a missing effect, scan the host's absolute, trusted local roots
on the control thread. `scan_effect_roots(roots)` returns an `EffectScan` without
executing any modules. The host decides which exact candidates it trusts.
Pass a mapping from approved records to zero-argument worker factories.
Only the [inventory](#effect-discovery) step starts workers.

```python
from effect_roots import scan_effect_roots

scan = scan_effect_roots(installation_roots)
if scan.issues:
    raise ValueError(scan.issues)
approved = {item: factory_for(item.path) for item in scan.candidates if host_approves(item)}
inventory = scan.inventory(approved)
result = host.recover("lead", inventory, expected_revision=reviewed_revision)
```

| Stage | Host observation |
| --- | --- |
| Scan | One candidate per path, including overlapping roots. A bundle is one candidate. |
| Approve | Each record binds path, format and a SHA-256 digest of length-prefixed relative file names, sizes and contents. |
| Probe and load | Recheck before each worker starts. A changed file requires a new scan and approval. |
| Recover | Match the live format and product ID. Renew grants after success. |

The scan rejects links and Windows reparse points. Incomplete scans cannot create
an inventory. Limits are 64 roots, 16,384 directory entries, 16 directory levels
including each root, and per candidate 4,096 descendants, depth 24 and 512 MiB.
Use stable local directories. Digest checks cannot prevent a concurrent change
between verification and loading. The host remains responsible for code trust,
signing checks, permissions and worker isolation.

- Japanese Explore the specified folder and enumerate the candidate.Read only the candidates allowed by the host and ask for re-search and re-authorization if the content changes.
- Español　Se enumeran las carpetas indicadas. Solo se cargan candidatos autorizados. Si cambia el contenido, vuelva a buscar y autorizar.
- Scan only selected folders and load authorized candidates. Rescan and reauthorize after a change.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_effect_roots.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

<a id="effect-discovery"></a>
### Find saved effects in the host inventory

A host can open a mixed VST3/CLAP project while an effect is missing and
retry after installation. Pass only trusted, host-authorized factories. Each
factory takes no arguments and returns a context manager for a fresh worker.
The host probes each candidate once and checks format and product ID again
when loading each slot. No path from the project is executed.

```python
inventory = EffectInventory(authorized_factories)
with open_discovered_session(store, bindings, inventory, views, allow_instance, allow_parameter) as host:
    print(inventory.failures, host.unresolved)
    if "lead" in host.unresolved:
        revision = host.sync.project_revision
        updated = EffectInventory(rescan_authorized_factories())
        result = host.recover("lead", updated, expected_revision=revision)
        if result == "recovered":
            print(host.session.list_instances())
```

| Observation | Result |
| --- | --- |
| Probe failed | Factory label and exception type in `inventory.failures` |
| Zero or multiple exact matches | `not-found` or `ambiguous` |
| Worker cannot start or reports a different identity | `load-failed` or `identity-changed` |
| One verified match, current revision | `recovered` with a new session and Project Sync |

Unresolved slots follow [missing effect handling](#missing-effects). A stale
revision raises RuntimeError. Saved state errors propagate. On success renew
all access grants. On context exit all owned workers and subscriptions close.
The host supplies discovery candidates and decides which code is trusted.
This example does not enumerate system directories or certify third-party DAWs.

- Japanese Only the equipment that the format and product ID are uniquely matched will be recovered.Report product changes during duplication and loading, and keep them unconnected.Re-enable the connection after recovery.
- Español　Solo se recupera una coincidencia única de formato e identificador entre los candidatos autorizados. Los duplicados o cambios de identidad quedan sin conectar. Renueve los permisos tras recuperar el efecto.
- Restore only a unique authorized format and product match. Remain offline on duplicates or changed identity. Reauthorize after recovery.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_discovered_effects.py "$VST3_PROBE" "$VST3_MODULE" "$CLAP_PROBE" "$CLAP_MODULE"
```

[macOS 15 verification of explicit replacement and missing effects](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51041607490/job/157590904846)

<a id="missing-effects"></a>
### Open OSTFP with unavailable effects

When a worker cannot be loaded, pass `None` for that instance and provide explicit
`DeviceBinding` entries for every slot. Inspect `session.unavailable_effects` on the
trusted host control thread. Each immutable report identifies the instance, channel,
device, format, product, saved state asset and SHA-256, and the file's actual
`on_unavailable` preference. Report missing DSP to the user. No fallback sound is
rendered. Missing devices receive no parameter grants or fabricated gain values.
The project view retains the original data. Invalid or inactive bindings raise an exception
when opening the project. Reopen if a missing device's binding changes externally.

```python
session, sync = open_saved_plugin_session(
    project_id, {"lead": None, "backing": backing}, store, views,
    allows_instance, allows_parameter, bindings=bindings)
for effect in session.unavailable_effects:
    print("DSP unavailable", effect.device_id, effect.plugin_id, effect.on_unavailable)
session, sync = session.replace_saved_instance(
    "lead", None, loaded_worker, expected_revision=sync.project_revision)
```

| Windows and macOS reference run | Available controls | Saved revision |
| --- | --- | --- |
| Lead missing, edit backing, undo and edit again | Backing | 1 → 4 |
| Reopen without either worker | None | 4 |
| Reject a wrong product ID, then restore lead | Lead | 4 |
| Restore backing and renew all grants | Both | 4 |

Each successful [replacement](#saved-replacement) requires fresh grants.
Only active effects with bound state are covered. The reference test injects missing
workers and exercises all three saved preferences with both native formats.
It compares each device's state and stereo PCM after recovery.

- Japanese Unreadable equipment keeps the state of storage and designation, and reports that the host is not available.Other devices can be edited.Re-enable the connection every time it is recovered.No substitute audio is generated.
- Español　El anfitrión informa de cada efecto ausente y conserva su estado y preferencia. Permite editar los demás y renueva los permisos tras cada recuperación. No genera audio sustitutivo.
- Report missing effects and preserve state and preferences. Other devices remain editable. Reauthorize after each recovery. No substitute audio is generated.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_unavailable_effects.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_unavailable_effects.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="saved-replacement"></a>
### Replacing one worker in a saved OSTFP session

Use this when a host needs to reload an effect from its saved state while the other
worker stays open. On the control thread, call the session returned by
`open_saved_plugin_session` with the current worker and a separate, prepared
worker for the same format and product.

```python
session, sync = session.replace_saved_instance(
    "lead", old_worker, new_worker, expected_revision=catalog["projectRevision"])
```

The host owns worker lifetimes. Close the retired worker after success. A successful
handoff closes the old Project Sync and **all** client grants. Subscribe and grant
access again using the returned session and sync. The saved revision stays unchanged.
The new session starts at revision 1 with a new identity and empty Undo history.
Stale revisions and conflicting saves raise RuntimeError. Loading or validation errors
propagate. On failure discard the candidate and refresh the original session.
This single-writer fixture keeps the device binding and product unchanged.

| Operation | Saved revision | Session revision |
| --- | --- | --- |
| Edit lead | 2 | 2 |
| Reload lead from OSTFP | 2 | 1 |
| Edit and undo both devices | 6 | 5 |
| Restart both and reject the old proposal | 6 | 1 |

- Reload the same saved product and keep the other device running. Reauthorize all connections after switching. Reject the switch if another edit was saved during preparation.
- Español　Se recarga el mismo producto sin cerrar el otro dispositivo. Se renuevan todos los permisos. Si se guarda otra edición durante la carga, se cancela la sustitución y se conserva la opción de deshacer esa edición.
- Reload the same saved product while keeping the other device active. Reauthorize all connections and reject concurrent edits during loading.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_saved_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_saved_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="live-replacement"></a>
### Live VST3 and CLAP replacement

`ReferencePluginSession.replace_live_instance(instance_id, expected_backend, replacement, *, expected_revision)`
runs on the trusted host control thread. Pass the current slot ID, exact backend object,
a separate prepared backend and the last observed project revision. Only a
`replaced` result transfers routing and returns the new revision. The host owns
both lifetimes. Close the retired backend after success. On refusal keep the
current backend and refresh the catalog before retrying. Use a new client grant
for the replacement. This example excludes persistent layouts, Project Sync,
global mix transactions and real-time callbacks.

| Project revision | Reference host observation |
| --- | --- |
| 1 → 2 | Edit lead gain and preview a second change. |
| 2 → 3 | Replace with identical state. Existing clients lose only lead access. Even a fresh client cannot apply the old proposal or undo the old edit. |
| 3 → 7 | Edit and undo backing, then lead. Both native states and PCM outputs match their own baselines. |

- Replacing a device removes only that slot from existing connections. Even after reauthorization, old proposals and Undo requests remain invalid.
- Español　Al sustituir un efecto, los clientes pierden acceso solo a esa ranura. Un permiso nuevo tampoco permite reutilizar la propuesta ni deshacer el cambio anterior. Se comprueban ambos estados y señales sin persistencia ni sincronización.
- Replacement revokes access only to the affected slot. Reauthorization does not revive stale proposals or Undo.

Windows x64 · [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51011253238/job/157487863558)

Run each fixture from the repository root with its matching probe executable and module.

```sh
export PYTHONPATH=sdk/python/src
python3 examples/sdk/tools-editing/check_live_replacement.py clap "$CLAP_PROBE" "$CLAP_MODULE"
python3 examples/sdk/tools-editing/check_live_replacement.py vst3 "$VST3_PROBE" "$VST3_MODULE"
```

<a id="clap-pair"></a>
### CLAP · Two instances on one channel

[macOS 15 verification](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616050) · [Windows workflow](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50995616241) · [Source](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/49cea713cdf3694324d4dffdf06a24982a3f07fc)

The Windows x64 local run also passed with `--direct-ostfp` before the probe path. Each Windows run independently replayed eight saved OSTFP observations. The two checks use separate worker processes for persistence and one native process for shared-module isolation.

Use the same gain effect to find out that one-way changes and Undo will not affect the other's audio and storage state.Real DAW and commercial plug-ins are not verified.

Use two instances of the same gain effect. One process tests stereo samples and state after edits, inverse edits and sibling destruction. The OSTFP adapter uses two isolated worker processes. It checks two device IDs on one shared Production channel across restart. External DAWs and commercial plug-ins remain untested.

Dos instancias del mismo efecto de ganancia comparten un canal. Se comprueban el audio estéreo y el estado por separado en un proceso. Dos procesos verifican la reapertura de OSTFP y la función de deshacer.

Two gain instances on one channel keep separate states. Test stereo and isolation in one process, then reopen OSTFP and undo in two separate processes.

| Action | Lead gain | Backing gain |
|---|---:|---:|
| Open | 75% | 50% |
| Apply lead | 25% | 50% |
| Apply backing | 25% | 25% |
| Undo backing | 25% | 50% |

Build the CLAP gain module and `portable_dsp_clap_test` from `sdk/portable-dsp/examples/clap`. Run from the repository root with Python 3.12. Set PROBE and MODULE to the executable and module paths and use an unused directory for evidence.

```sh
"$PROBE" "$MODULE" --gain-pair
export PYTHONPATH=sdk/python/src
checker=examples/sdk/tools-editing/check_parameter_checkpoint.py
set -- --require-saved-ostfp --require-device-bindings --require-instance-scope --require-device-isolation --artifacts pair-exports
python3 "$checker" --clap-pair-fixture "$@" --host-build "CLAP pair" --evidence pair.json \
  --host-adapter python3 examples/sdk/tools-editing/clap_pair_checkpoint_adapter.py "$PROBE" "$MODULE"
python3 "$checker" --verify-evidence pair.json --expect-fixture clap-pair "$@"
```

The pair checks reject a mixed product, unexpected format, aliased device or different channel before editing. Use the mixed fixture for a VST3 and CLAP combination.

On Windows, `--vst3-pair-fixture` with `vst3_pair_checkpoint_adapter.py VST3_PROBE VST3_MODULE` exercises two instances of the same VST3 product on one saved Production channel. Use the same archive and device isolation flags as for the mixed fixture, and pass `--expect-fixture vst3-pair` when verifying the recorded evidence.

CI records the full source SHA with `--source-commit`. For the same check locally, use the recorded commit's checkout and supply its full SHA with `--verify-evidence`. The checker compares the expected SHA and its own file identity with the report. Earlier reports can be replayed without this option.

For a saved-device replay, add `--require-device-bindings`. The reference host lists `savedDevice.channelId` and `savedDevice.deviceId` for each selected instance. Both instances must name distinct saved devices, and each binding must survive restart. The same product can appear twice, even on one channel. This field belongs to the checkpoint test's instance listing.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence checkpoint-trace.json
```

<a id="check-saved-devices-in-an-independent-host"></a>
#### Run the saved-device check against a DAW adapter

For the VST3 and CLAP fixture, prepare an isolated DAW project at the checkpoint path with a mono VST3 gain on the lead route and a stereo CLAP gain on the backing route. Start both gains at 75% and 50%, respectively. The checker selects each gain by its catalog ID and changes it to 25%. Use the reference fixture signals and take the PCM from the DAW paths before any master processing.

```text
lead     [ 1, -0.5,  0.25, 0]
backing  [ 1, -0.5,  0.25, 0] (L)
         [-1,  0.5, -0.25, 0] (R)
```

Keep the host's instance IDs separate from its saved channel and device IDs. On each new connection, resolve `savedDevice` from the actual project and report the current instance list before accepting an edit. Emit `OSTF_PCM` and `OSTF_SAVED` on standard error from the observed host state. The live and offline checks compare the same IDs, PCM, storage revisions and archive fingerprints.

```console
python examples/sdk/tools-editing/check_parameter_checkpoint.py --vst3-clap-fixture --require-instance-scope --require-device-bindings --require-saved-ostfp --evidence daw-checkpoint.json --host-build DAW_BUILD --host-adapter HOST_EXECUTABLE HOST_ARGUMENTS
python examples/sdk/tools-editing/check_parameter_checkpoint.py --verify-evidence daw-checkpoint.json --expect-fixture vst3-clap --require-instance-scope --require-device-bindings --require-saved-ostfp
```

This procedure measures the two gain paths and their saved state. To claim independent DAW interoperability, record the tested DAW build, adapter, plug-ins and project fixture with the measured trace.

[Build the Portable DSP CLAP example](../../../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="control-vst3-and-clap-from-one-client"></a>
### Use one client for VST3 and CLAP

With the same `--clap` command, one project session opens both fixtures. The client lists its visible instances, reads the typed catalog, previews an edit, confirms it, reads back the gain, and requests Undo for the selected instance. It uses the same proposal envelope for every target. In this test, both gains reach 25%, and Undo restores each fixture’s original bytes. The untouched device retains its state. A shared project revision makes an older proposal stale even when another instance changed. The reference denies hidden instances, requests addressed to another instance, and Undo while the write grant is revoked.

For the test fixtures, each adapter explicitly describes its linear gain with `semantic.id: gain.linearMultiplier`, `source: adapter` and `unit: percent`. The client finds the control from the authorized catalog using this metadata, then uses the returned parameter ID in the proposal. The adapters supply their own native conversions. This meaning is declared for the fixtures and can be omitted for an unknown control.

If both devices match, the example requires the client to select an instance before creating an edit. Discovery leaves both native states and the project revision intact. A read-only client cannot create a proposal through this workflow.

The replay simulates a host adapter remapping its catalog ID from `gain` to `output-gain` after preview. The live plug-in and its native parameter ID stay attached. The host returns `catalog-changed` when the revision changes and `denied` once the old ID is no longer authorized. Neither result causes a native write. The adapter checks the revision again at dispatch, covering a change after host validation. The client reads the refreshed catalog and submits a fresh proposal, then verifies the edit and Undo.

When the adapter remaps the parameter after a confirmed 62.5% edit, Undo from the older catalog leaves the native state and project revision intact. The fresh proposal changes the gain to 12.5%. Its Undo restores the exact 62.5% state in both formats.

The same test opens an editor, a mixer and a read-only client. They share one project revision. The editor sees only one device, and the mixer sees both. Both editors can use the same request ID on the same VST3 instance and recover only their own confirmed result. A client can Undo its own latest eligible edit. Disconnecting the restricted editor revokes discovery, catalog, proposal, receipt and Undo access for that handle. The mixer can still read and edit both devices.

The reference also attaches each client to one Project Sync subscription. After the host changes a VST3 editor to a title-only subscription, its former handle can no longer list devices, edit, recover a receipt or Undo. A fresh attachment cannot recover the retired handle's receipt. The other client remains subscribed, sees committed gains and can edit the CLAP device. The example publishes committed revisions through Project Sync on the host control path.

The host now publishes committed gains as part of Apply and Undo, before returning their normal results. Preview, stale proposals, and receipt replay do not rebuild the view. If view capture temporarily fails, the client is told that the native edit was applied and publication is pending. The host retries publication before accepting another confirmed edit.

If a client disconnects during a native read, the reference drops the catalog response and denies preview, Apply, receipt recovery or Undo. A refused write leaves the plug-in state and project revision unchanged. The trusted host retains its Undo. The Windows VST3 and CLAP replay injects disconnect immediately after a read, including the second read before Apply.

The JSON-pipe adapter checks the supplied connection state before dispatching a received frame and again at the host's write guard. If the host observes a disconnect at either point, it drops the request and closes the client grant. A commit completed before the disconnect remains visible. A replacement connection can read the current project but cannot recover the old connection's receipt or use its Undo entry.

When Project Sync publication is pending, resending the same confirmed request ID and bytes returns the committed result with `sync: pending`. It performs no second write. A new edit or confirmed Undo waits for publication. After publication, the same receipt is returned without the pending marker.

The Python reference `ReferenceParameterClient` binds a client to its host-granted scope. `list_instances()` and `read_catalog(instance_id)` discover controls. `preview_change(instance_id, proposal)` checks the same proposal bytes that `apply_change(instance_id, proposal)` presents to the host's confirmation callback. After a decline the caller gets `confirmation-declined`. The host rechecks its grant and the proposal after approval. `undo_change(instance_id)` also asks the host to confirm and keeps the reviewed project revision as a precondition. A peer commit while the prompt is open makes that Undo `stale`. `close()` revokes this handle. The `--clap` replay checks this local interface with both live fixtures.

To recover a lost Apply response, pass a caller-chosen `request_id` to `apply_change` and call `read_change_receipt(instance_id, request_id)` on the same live client. The receipt records the committed revision and value, including after a later Undo. Lookup does not prompt, apply the proposal again or publish a view. `sync: pending` means the edit committed and the view still needs publication. A retry with the same bytes and ID returns the receipt, and changed bytes produce `request-id-conflict`. A separate client cannot read this receipt, and the original client loses access when its current read or write grant is revoked or it closes.

The local pipe reference runs the client in a separate process. Run `python examples/sdk/tools-editing/check_parameter_pipe.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` with the same native fixtures. The host starts the client with a pair of binary pipes and binds the connection to one grant. Each UTF-8 JSON message occupies one line, with a 128 KiB limit including the newline. The client supplies a `method`, the applicable `instanceId` and `requestId`, and the original proposal as a JSON string. It sends `list-instances`, `read-catalog`, `preview-change`, `apply-change`, `read-change-receipt` or `undo-change`. The host alone supplies confirmation. An oversized or incomplete frame closes the connection. A managed process that exits during confirmation loses access before the write. This is a local reference protocol.

The reference pipe and MCP advertise a reply schema for instance discovery. The list contains each visible instance ID, native format and plug-in ID. An empty list is a successful reply. The external checker also accepts earlier hosts that omit this schema.

Before the reference replay asks for an edit, it checks each catalog against the discovered instance ID, native format and plug-in ID. For the two-device fixture, both opening catalogs must describe the same project and project revision.

The same command replays the edit from a Node.js process on the same host. Build the TypeScript SDK with `npm run build` in `sdk/typescript` first. Node.js parses both typed catalogs and encodes its own proposals with the SDK. Python and Node.js each reuse the request ID `gain` on the same project with separate grants and receipts. The Node.js client checks that replaying the same bytes recovers its own result, changed bytes conflict, and Undo restores the native state in both formats.

Start a new connection with `{"method":"describe"}`. The response identifies `ostf-tools-parameter-pipe`, gives its `revision` and `maxFrameBytes`, and returns a JSON Schema for each method's request in `methods[].inputSchema`. `hostConfirmation` marks the methods that require host approval for a new edit. `proposalCapabilities` can be passed to the SDK's Tools negotiation API. The description applies to the pipe protocol. List instances and read each catalog to learn the current grants for its parameters. A read-only client can discover `apply-change`, and the host will still reject its edit.

The optional MCP stdio adapter exposes these operations as `ostf_*` tools. It derives tool input schemas from the reference pipe contract and shares request validation. Run `python examples/sdk/tools-editing/check_parameter_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` in an environment with the [optional MCP dependencies](../../../../../../sdk/portable-dsp/examples/standalone/requirements-mcp.txt). A separate JSON-RPC client discovers and calls the tools. The reference host loads the fixtures, grants access and decides whether to confirm Apply and Undo. The adapter returns the host's result as structured MCP content. This replay uses a provided test host and local stdio. [MCP tools protocol](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)

The mixed-grant MCP replay keeps both native devices visible in one connection. It refuses Preview and Apply on the read-only CLAP device, then applies and undoes the VST3 edit. The replay checks that the CLAP parameter and native plug-in state stay the same while the shared project revision advances.

A separate MCP test makes a device read-only during host confirmation. When access narrows during Apply, the proposed edit creates no write, revision, receipt or Undo. When it narrows during Undo, the previous edit and its revision remain in effect. The device stays readable in both cases.

When the device is changed manually during approval, the client receives `isError: true` with `structuredContent.status: "stale"`, and the text content carries the same result. The test reads both catalogs again and checks that the rejected proposal produced neither an Apply receipt nor an Undo entry.

```mermaid
flowchart LR
    Agent["MCP client"] -->|"tools/list · tools/call"| Adapter["MCP stdio adapter"]
    Adapter -->|"OSTF Tools"| Host["OSTF Tools host"]
    Host --> VST3
    Host --> CLAP
```

Run `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` to check cancellation and overlapping calls. A cancellation or disconnect the host observes before a native write prevents it. When cancellation arrives after an edit commits, the edit remains and the same connected client can look up the Apply receipt. The adapter does not issue a second reply to a cancelled MCP request. Two overlapping calls with the same proposal bytes and operation ID share the committed result. [MCP cancellation](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/cancellation)

A DAW integration can pass `run_on_host(operation, is_cancelled)` to `serve_parameter_mcp`. The runner schedules `operation()` on the DAW's control thread and returns its result after completion. A host confirmation dialog can watch `is_cancelled()` so it can dismiss a cancelled request. The adapter checks cancellation before calling the host's native write and queues session closure on the same host thread. Run `python examples/sdk/tools-editing/check_parameter_mcp_lifecycle.py --scheduled VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` to exercise this contract with a dedicated reference control thread.

Run `python examples/sdk/tools-editing/check_parameter_mcp_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` to use the same host thread with saved OSTFP checkpoints. The replay uses SQLite rollback journal and WAL. Cancellation after staging and before saving restores the tentative native change and leaves the previous archive in place. Cancellation after a confirmed save preserves the committed archive and its result can be recovered on the same MCP connection. Both plug-ins reopen at 25% while the Score and WAV bytes remain exact. Cancelling a staged Undo preserves the saved edit. A confirmed Undo restores the exact archive preceding that edit.

The saved MCP replay restarts the host process after an interrupted Apply that cannot roll back. The reopened session reads the last committed OSTFP, finds no success receipt for the interrupted write, and rejects proposals addressed to the closed session. A proposal created for the reopened session can save and Undo against the same committed archive.

An interrupted Undo has its own durable receipt identity. When Undo never commits, the reopened host retains the preceding Apply and its saved checkpoint. The Apply receipt remains in storage, while both request IDs from the closed MCP session are absent from the new connection.

A saved Apply can be overtaken before its reply arrives. The MCP reference preserves the exact durable receipts for both saves. If rollback of the stale live device also fails, the client must reopen. The older Apply cannot Undo over the newer checkpoint.

When recovery requires reopening the project and native rollback succeeds, the reference retains the last published catalog and refuses new writes and previews on every instance in that project. The client can reopen to read the latest checkpoint and build proposals against its current revision.

For saved projects, the reference host checks the grant again immediately before committing an Apply or Undo. If write access is revoked during staging, it restores the previous native state and preserves the exact saved OSTFP, its revision and the host’s Undo history.

The replay also revokes access after SQLite has recorded an Undo plan but before it commits the edit. The plan cannot be used without a matching save receipt. After the host restores write access, the same request can commit against the unchanged revision.

The replay also commits a CLAP gain change from 50% to 12.5% through a second client session on the same host, while an MCP request to change VST3 is awaiting approval. The MCP request returns `stale` and receives no receipt. The CLAP receipt stays with the client that committed it. Reopening the saved CLAP state reproduces 12.5%, and Undo from that client restores the exact OSTFP bytes from before its edit.

To recover an Undo response, send `requestId` and `projectRevision` together with `instanceId` in `undo-change`. Use the revision of the edit you intend to undo. After Undo commits, query `read-change-receipt` with the Undo ID on the same connection. Retrying with the same ID and revision recovers the original Undo result even if a later edit has committed. Reusing that ID with a different revision or for Apply yields `request-id-conflict`. An interrupted Undo that did not save has no receipt. Requests with only `instanceId` still use the immediate Undo path.

On macOS, compile `examples/sdk/tools-editing/au_mixer_probe.cpp` with `xcrun clang++ -std=c++17 examples/sdk/tools-editing/au_mixer_probe.cpp -framework AudioToolbox -framework CoreFoundation -o /tmp/ostf-au-mixer`, then run `PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_mixer.py /tmp/ostf-au-mixer`. The reference uses Apple's built-in Multichannel Mixer. It enumerates the native volume parameter and changes it from 100% to 25% through OSTF Tools. The probe reports whether the serialized native property list restores that gain in a fresh instance. It also verifies explicit replay of the saved, scoped parameter value in a fresh instance. Undo returns the gain to 100%. This probe targets the system Audio Unit's control path. [Apple Multichannel Mixer](https://developer.apple.com/documentation/audiotoolbox/kaudiounitsubtype_multichannelmixer)

The same AU command also renders a fixed mono Float32 signal at 48 kHz entirely offline. It compares samples at the initial gain, after the 25% edit, after replaying the saved parameter value in a new mixer and after Undo. After four 512-frame blocks, the macOS run measured `[0.125, -0.0625, 0.03125, -0.125]` at 25% for the input `[0.5, -0.25, 0.125, -0.5]`. Explicit replay matched the edited output. Undo matched the initial output. [Apple AudioUnitRender](https://developer.apple.com/documentation/audiotoolbox/audiounitrender%28_%3A_%3A_%3A_%3A_%3A_%3A%29)

The AU replay also saves the opening gain in an OSTFP. Its Production document targets the AU device and the scoped parameter ID in `automation[]`, with a numeric step point at Source Tick 0. A 25% gain is saved as the normalized value `0.25`. The test reopens the archive, checks the plug-in and parameter identities, and sends the saved value to a fresh mixer. This records an opening automation point. Native plug-in state is optional and the fixture has no `stateAssetId`.

The timed AU fixture reopens a 25% gain point at Source Tick 16 and maps it to exact sample frame 375 at 48 kHz. The native probe schedules it in the pre-render callback and reports the AudioToolbox status, the first actual PCM change and deviations from an immediate step.

On the Apple Multichannel Mixer, scheduling succeeded and read-back returned 25%. Output started changing at frame 376 and 137 samples in the block differed from the immediate step at frame 375. This mixer therefore has no verified sample-exact step playback in this fixture. [macOS measurement](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

Over a 4096-frame render with one scheduled event, the output matched the 25% waveform from frame 1536 to the end at absolute PCM tolerance 0.000001. [Extended macOS measurement](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

For this AU fixture, the common catalog permits immediate gain changes and withholds the automation grant. The proposal gate checks an immediate 25% edit and denies the same edit at frame 375.

The in-process AUv3 fixture exercises grouped AUParameter addresses through the same common host. The gain at address `9007199254740993` is edited and undone while gain at address `1` stays unchanged. The two addresses share their low 32 bits. The fixture covers parameter control.

The Node.js client reads the AUv3 catalog with the TypeScript SDK and returns an immediate edit proposal to the Python reference host. The host compares the decoded proposal with the Python SDK proposal and applies the Node.js request to the addressed gain.

The same probe opens two instances with matching product IDs, parameter addresses and starting values. Applying the first instance's proposal to the second is rejected. The second instance retains its values and has neither the first instance's receipt nor its Undo.

The AUv3 fixture renders a fixed 48 kHz mono Float32 input through each instance. Preview leaves both outputs at 75% gain. Apply changes the selected output to 25%, and Undo restores 75%. The other instance's output stays at 75%.

The AUv3 package fixture saves the same 64-bit parameter address on two distinct Production devices at Source Tick 0. After changing the mix point to 25%, the probe reopens the OSTFP and replays that value on the bound native instance. The other device's saved point and output stay at 75%.

A separate AUv3 test captures fullStateForDocument as binary property-list bytes and reopens those exact bytes from the device's OSTFP state asset. A fresh process receives that state. The test compares both saved parameters and offline PCM and checks the other instance's output.

The same state-replacement SDK calls also support format `au`. The AUv3 test replaces only the state asset bound to the chosen device and compares the complete TypeScript and Python OSTFP results byte for byte before a fresh process restores the selected state.

The AUv3 checkpoint test uses both SQLite DELETE and WAL journals. A separate connection checks the saved archive after Apply and the exact original archive after Undo. The host renders both devices when it prepares the Project Sync view so the test also checks their PCM at each saved revision.

The interrupted replay stops Apply once the native audio reaches 25% and the Undo plan is prepared, and stops Undo after the audio reaches 75%. Both interruptions restore the last committed audio, preserve the checkpoint and publish no new receipt. The test then retries both operations with their original request IDs.

The AUv3 checkpoint test also simulates a lost return from SQLite after another connection sees the committed revision and its receipt. The host recovers the Apply and Undo results from durable storage. Retrying the original request IDs leaves the archive revision and both audio outputs unchanged.

Run python examples/sdk/tools-editing/check_saved_au_mcp.py AU_PARAMETER_TREE_PROBE with the optional MCP dependencies to check the saved AUv3 host from another process. Its MCP client cancels Apply and Undo replies after commit, then reads and replays both receipts on the same connection.

The saved AUv3 MCP test also keeps the second instance visible with read-only access. It verifies that a refused edit creates no approval or receipt, and that the second instance keeps its parameter values, native state and audio while the first instance is saved and undone.

The AUv3 MCP replay revokes access to the edited instance and checks that the other instance stays visible. A new server opens the same SQLite checkpoint under a new live project ID. Old receipts are absent from the fresh connection, the old proposal targets a closed project, and the prior Undo stays with the original connection.

A separate AUv3 fixture render schedules a saved gain step at source tick 16, which maps to frame 375 at 48 kHz. The test checks all 512 samples, the following block and the second instance. This exercise uses the fixture's native scheduler; the shared editing catalog still advertises immediate edits.

The AUv3 offline host can explicitly offer one render block and grant automate access to the verified gain address. It checks the typed proposal before and after confirmation. A stale block, denied address, out-of-range point or revoked grant does not render. A valid request consumes the block offer and returns PCM.

The Node.js client reads the authorized AUv3 catalog and host-issued block, then uses the TypeScript SDK to encode and check the timed proposal. The Python host compares it with the Python SDK proposal and uses the Node.js request for the one-shot native render.

The two-point AUv3 replay reads Source Ticks 8 and 16 from OSTFP, rounding 187.5 to the even sample 188 and keeping exact sample 375. The expected gain is 75%, then 25%, then 50%. The offer refuses duplicate, reversed or excess points and the native probe checks the whole list before scheduling it.

A second consecutive AUv3 block uses the native parameter tree readback of 50% as its starting value. The client rejects the old 75% baseline and maps the next OSTFP points to absolute samples 516 and 1008, with output gains of 87.5% and 12.5%. The test checks both complete blocks and the untouched instance.

The AUv3 boundary fixture uses a tempo change at Source Tick 512. It checks absolute sample 511 at the end of the first block and sample 512 at the start of the second. A separate input with Source Ticks 512 and 513 maps both points to frame 512 after nearest-even rounding and is rejected before scheduling.

A native AUv3 ramp trial starts at sample 508 and reaches 25% at sample 516. Its first block ends at 56.25% and the next starts at 50%. The fixture keeps the ramp state across callbacks and verifies the other instance. This native ramp trial is separate from the shared step proposal.

The saved AUv3 ramp fixture reads a linear Production gain lane from OSTFP. At constant tempo it uses one native ramp. When the tempo changes at sample 512, it divides the source interval there and uses two ramps so the gain follows the original Source Tick curve. Fractional sample endpoints are refused before scheduling.

A second tempo-change fixture starts both ramps in the same block, at absolute frames 506 and 510, with the last ramp ending at frame 512. The native probe validates the complete batch before queuing anything. Out-of-block starts or overlapping ramps are rejected.

The AUv3 example offers linear gain separately from step changes. The host grants the parameter for one offline block, checks the requested start, duration and target, and renders only after confirmation. The example compares both continuous and tempo-split ramps with the saved OSTFP curve.

A host-configured connection can call read-timed-offer over the local pipe or ostf_read_timed_offer over MCP. For example, an authorized client can discover that lead gain allows two linear ramp points in a 512-frame block at 48000 Hz. The host returns a null offer after expiration. Run the timing discovery checks in test_timed_offer.py. The AUv3 MCP replay checks the same discovery against a separately launched process.

Use preview-timed-render to check the proposed ramp and render-timed to request the offline PCM. The MCP names are ostf_preview_timed_render and ostf_render_timed. Both calls use the same connection that read the offer. The host confirms rendering and consumes a successful dispatch once. The AUv3 replay compares all 512 samples and checks that another instance and repeated calls cannot use the block.

The Windows VST3 and CLAP gain fixtures use the same local pipe protocol for steps. Run check_native_automation.py for each format to verify the gain changes at frames 1 and 3, the 25 percent held value, and rejection of a second connection or a replay.

Run check_timed_step_mcp.py with the VST3 and CLAP fixtures to replay timed steps from a separate MCP client. It checks discovery, preview, host refusal, one confirmed render and rejection of replay. The VST3 fixture returns four mono samples and CLAP returns four frames in each of its two channels.

Read audioFormat before reading the PCM array. In the stereo CLAP fixture, planar layout means the four samples of channel 0 precede the four samples of channel 1. With interleaved layout, consecutive samples in a frame belong to consecutive channels. The host rejects an invalid count or a nonfinite sample.

For timed methods, the local pipe descriptor and the MCP tool list expose the same outputSchema. A client can validate offers and rendered PCM before reading the samples. The separate VST3 and CLAP MCP replay checks the published schemas against the actual responses.

When PCM is too large for one reply, the timed renderer returns audioArtifact. The client reads byte ranges with read-timed-audio or ostf_read_timed_audio, then verifies SHA-256 after joining the chunks. The sample layout comes from audioFormat. Run check_timed_audio_mcp.py to verify one second of stereo PCM from a separate process.

If a completed render reply is lost, call read-timed-audio-result or ostf_read_timed_audio_result with the original instance and block IDs on the same connection. The MCP replay cancels the original reply, recovers the descriptor, and checks every byte without rendering again.

Pass the AUv3 parameter-tree probe to check_timed_audio_mcp.py to exercise a 49152-frame mono render. The long audition spans 96 native blocks, with gain changes near its beginning and end. The client compares every recovered PCM byte and the host checks that the second plug-in instance stays at its initial gain.

Use check_timed_audio_mcp.py --portable-dsp with an installed Portable DSP C-ABI library. It applies fixed gain to three stereo spans, then verifies all 768000 bytes after cancelling the original MCP reply. The standalone library is called through its existing C ABI.

Use check_timed_audio_mcp.py --portable-ramp with the standalone portable_dsp_gain_timeline executable. The example checks two adjacent ramps across a DSP block boundary and recovers all 768000 PCM bytes after the MCP reply is cancelled.

Add --dsp-block-frames 511 to the Portable DSP ramp replay to change the processing block size. The recovered PCM matches the 512-frame case. The standalone example also checks whole-render equality at 1, 257, 1024, and 48000 frames per block.

<a id="clap-value-rescan"></a>
### Read a CLAP value notification

Build the CLAP test host and gain module, then run the value rescan check. A valid state recall produces one native `CLAP_PARAM_RESCAN_VALUES` callback. The reference reads the new value and retains both the catalog and project revisions. A proposal previewed before recall returns `stale` because its expected current value differs, and a fresh edit can be undone to the exact recalled state. A failed recall produces no notification.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-value-rescan $ClapHost $ClapGain
```

<a id="clap-metadata-rescan"></a>
### Read a CLAP metadata notification

Build `portable_dsp_metadata_clap_fixture` and run the check with its module path. The first valid recall renames `Gain` to `Recalled gain` and sends a combined info and value notice. The reference rereads the name and increments only the catalog revision. The old proposal is refused even though the gain is the same. A second recall sends only a value notice. A fresh proposal and Undo restore the original state bytes.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --clap-metadata-rescan $ClapHost $MetadataFixture
```

<a id="vst3-metadata-rescan"></a>
### Read a VST3 title notification

Build the Windows fixture with `-DOSTF_VST3_METADATA_FIXTURE`. On the first valid state recall, its controller calls `IComponentHandler::restartComponent(kParamTitlesChanged)`. The reference rereads the title as `Recalled gain`, advances only the catalog revision, and rejects the old proposal. A fresh Apply and Undo restores the exact state bytes.

```powershell
clang++ -std=c++17 -static -shared -DOSTF_VST3_METADATA_FIXTURE -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/vst3-metadata.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/vst3-metadata-probe.exe
python examples/sdk/tools-editing/check_native_parameter.py --vst3-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3
```

<a id="multi-metadata-rescan"></a>
### Verify device-scoped catalog updates

Open both metadata fixtures in one reference project. A title callback changes only the originating device’s catalog. The peer’s already-previewed proposal still applies. Once that peer edit commits, the shared project revision advances and proposals prepared against the older project revision are stale.

```powershell
python examples/sdk/tools-editing/check_native_parameter.py --multi-metadata-rescan artifacts/vst3-metadata-probe.exe artifacts/vst3-metadata.vst3 $ClapHost $MetadataFixture
```

`PluginSessionAttachment.poll_catalog_changes()` returns the current readable catalogs on the first poll. Later calls return updated catalogs when their readable parameters, values or grants change, and the IDs of previously visible catalogs that became unavailable. Comparing the readable fields means a project revision alone does not generate a catalog update. Replacing the subscription or disconnecting closes the old poll. A new connection starts from the catalogs it can read now.

If a device read fails, the poll returns `unavailable` and keeps its last successful baseline. No partial catalogs are returned. A retry can deliver the pending change. If the subscription ends during a read, the poll returns `closed`, and a new subscription starts from its current authorized catalogs.

### Restore state in fresh instances

With `--clap`, the command captures the two native states after Apply and writes one OSTFP. Each Production device points to a `pluginState` resource through `stateAssetId`. The Manifest binds the resource to its ZIP member and records its digest and size. The Core member is copied from the published example byte for byte.

```mermaid
flowchart LR
  Apply["Apply 25%"] --> Save["Capture native bytes"]
  Save --> File["OSTFP · Production → Manifest → state member"]
  File --> Open["Reopen in both SDKs → check loaded plug-in ID"]
  Open --> Check["Compare gain, samples and recaptured bytes"]
```

JavaScript and Python reopen the package and check the state bytes for each device. The reference host checks the loaded plug-in ID and restores 25% in a fresh instance using only the reopened bytes. Swapped or missing bindings and a wrong member digest stop before restore. Malformed and foreign native state cannot change the restored gain. Leaving out `--clap` verifies the VST3-only 25.5% case with a separate state file. Independent DAW recall remains to be verified.

### Replace one saved device state

The installed SDK regression covers VST3, CLAP and AU archive writes with opaque fixture bytes. It checks different-length replacements, exact no-op ZIPs, member and binding preservation, stale and mismatched requests, missing devices, and refusal of a shared state. The host replay below exercises native application separately. [Installed archive regression](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.py)

The same replay captures a second VST3 state at 62.5%. Each SDK stages the replacement against the original ZIP identity and the exact saved plug-in ID. Both SDKs produce identical ZIP bytes. In fresh instances, VST3 restores 62.5% and CLAP still restores 25%. The Score, unrelated WAV and CLAP state member remain byte-identical.

Reusing the old ZIP identity, or supplying another plug-in ID, is refused. An unchanged state returns the exact ZIP. A different byte length is staged as opaque data and its declarations are updated. The host commits the candidate and owns Undo. [API contract](../../../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state)

### Save and Undo with a competing writer

The same replay runs SQLite in rollback-journal and WAL modes. The reference host retains the original ZIP and the proposed ZIP identity before saving. Saving the edited ZIP records a receipt in the same transaction. A fresh process uses that receipt to determine if the prepared Undo can run.

```mermaid
flowchart LR
  Base["1 · Original"] --> Apply["2 · Save VST3 edit"]
  Apply --> Undo["3 · Restore original ZIP"]
  Undo --> Other["4 · Independent CLAP save wins"]
  Other --> Rebase["5 · Fresh VST3 save"]
  Rebase --> Latest["6 · Later CLAP save"]
  Latest --> Reject["Older Undo leaves revision 6 intact"]
```

An Undo retry returns its original receipt without advancing the revision. A prepared edit that loses its save race cannot be undone. The reopened ZIP at revision 3 restores both gains to 25%. Revision 6 restores VST3 to 62.5% and CLAP to 25%. Both journal modes yield the same ZIP bytes at those revisions.

### Refresh authorized plug-in views in another Tool

Both Project Sync hosts replay the same eight verified SQLite checkpoints. The editor keeps CLAP selected while its authorized background view reads the VST3 gain change from 25% to 62.5% and the Undo back to 25%. A second Tool receives only the VST3 view. Gain values come from the observed native state identities in this fixture.

```mermaid
flowchart LR
  Commit["Committed change / Undo"] --> Notice["Notice · subscription and revision"]
  Notice --> Editor["Editor · CLAP selected, VST3 view refreshed"]
  Notice --> Watcher["Watcher · authorized VST3 view"]
  Revoke["Narrow editor grant"] --> Score["New subscription · score title only"]
```

The notice carries the subscription ID and revision. Tools fetch their authorized views after notification. Rejected writes issue no new notice. After the editor grant is narrowed to the score title, the retired subscription cannot read or poll. Its delayed responses and duplicate notices cannot replace the current view. This is an in-process replay against native-state checkpoints. It has no new persisted fields.

### Replay the parameter views through VST3

Build the Windows Project Sync probe and the VST3 fixture with `OSTF_TOOLS_PROFILE_FIXTURE` as in the [native build steps](#verify-the-native-project-sync-binding). Pass their paths as `$SyncProbe` and `$SyncFixture`:

```powershell
python examples/sdk/tools-editing/check_native_parameter.py artifacts/ostf-tools-vst3-loader.exe artifacts/curve-editor-fixture.vst3 --clap $ClapHost $ClapGain --vst3-sync $SyncProbe $SyncFixture
```

The checker exports eight pairs of views from each SDK. The native host replays each set with two live VST3 Tool instances. It checks the exact returned view bytes, a response with an old revision, a queued notice from before scope narrowing, and the absence of extra reads on duplicates or refused saves. The VST3 Tool instances in this replay are fixtures. An independent DAW run remains open.

### Read a typed parameter catalog

Read one host-authorized Parameter Catalog revision 1 (up to 65,536 UTF-8 bytes) to display a control. Use the parameter ID for selection. Names and choice labels may repeat. Show the current value only with read access. Write, automation and modulation are independent grants.

The SDK validates structure and domains. Check the returned instance and product against discovery and the project and revision against the current request before displaying values. A denied pipe reply (`null`) differs from a valid empty parameter list. A mismatched reply must be discarded. Re-read before proposing an edit. SDK 1.x retains the existing signatures and diagnostics. No migration is needed.

- Japanese — Check instance ID and product even when several instances share a product. Hide values without read permission.
- Español — Compruebe la instancia y el producto aunque haya varias copias. Oculte el valor sin permiso de lectura.
- 简体中文 — Examples of the same commodity of the same type of commodities, the gang gang nucleus example ID 和产品信息.縲 縲 ❘ 縲 

After building TypeScript, run `python tools/check_selected_velocity.py --operation catalog`. The 122 paired Windows x64 cases cover three types, all 16 access combinations, identity mismatches and the UTF-8 boundary. The diagram below still describes the numeric adapters. Boolean and choice coverage comes from fixtures.

The same native replay asks JavaScript and Python to read the gain catalog before Apply, after Apply and after Undo. Both adapters present percent to the client. VST3 declares a normalized source interval and CLAP declares a linear gain ratio.

```mermaid
flowchart LR
  VST["VST3 · normalized"] --> Catalog["Authorized gain · percent"]
  CLAP["CLAP · ratio"] --> Catalog
  Catalog --> Tool["Tool · domain, permission and current value"]
```

Both parsers also validate boolean and choice rows against shared fixtures. The native replay exercises immediate numeric gain edits. It advertises neither automation nor modulation grants. [Catalog contract](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [SDK API](../../../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## Check a live VST3 auxiliary input

The Windows loader queries real VST3 buses after restoring the saved component state in a fresh instance. The fixture exposes a mono main input at index 0 and a mono auxiliary input at index 1. The reference adapter uses the class ID, bus role, index and live channel count. Both buses display the same name. The host mapping to `vst3-input.1` belongs to this reference adapter.

Both SDKs match the saved mono detector connection, report a width mismatch for a stereo source, and reject the main input as the target. A separate native block compares four audio samples with the auxiliary signal applied. The original gain fixture also runs its existing mono parameter test.

Build the Windows VST3 fixture targets with the [C++ build instructions](../../../sdk/cpp/README.md#windows-native-module-smoke-test), build the TypeScript SDK, and run the comparison with the three compiled files.

```console
cmake --build BUILD_DIR --config Release --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture ostf_vst3_gain_fixture
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_PROBE VST3_SIDECHAIN_MODULE VST3_GAIN_MODULE
```

## Check an AU auxiliary input

The AUv3 reference variant declares two input buses and reads the live indices and channel counts after restoring a saved state. For this fixture the host uses input 0 for program audio and maps input 1 to the saved detector port. The adapter supplies that mapping to the SDK. [Apple's input bus array](https://developer.apple.com/documentation/audiotoolbox/auaudiounitbusarray?language=objc)

The macOS comparison checks the mono detector binding and rejects a stereo source or the main-input ID. For a matching connection, the host follows the saved asset bindings and reads four samples each from the program and detector WAVs. The two regions start at different source frames, with extra samples outside the selected crops. The host sends only the selected samples to the AU and compares four output samples. Build the probe and TypeScript SDK before running the comparison.

```console
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o au-probe
npm --prefix sdk/typescript run build
python3 examples/sdk/tools-editing/check_au_sidechain_binding.py ./au-probe
```

Add `--evidence-directory AU_EVIDENCE` to save the opened OSTFP, mono Float32 PCM and route observation. The offline verifier reopens the project, checks the saved device state and detector binding, and compares the hashes of both input crops and the captured audio. The check covers the reference fixture. The observation reports which port the host used.

```console
python3 examples/sdk/tools-editing/check_au_sidechain_evidence.py AU_EVIDENCE
```

To check a separate host, run the following commands against the exported fixture. The adapter receives `reopen`, the input OSTFP path, the PCM and observation output paths, and the saved channel and device IDs. It opens the OSTFP read-only and writes the two output files. The checker produces a host receipt and can recheck it later from the saved files.

```console
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --host-name "AU reference host" --host-build BUILD_ID --host-adapter python3 examples/sdk/tools-editing/au_sidechain_reference_adapter.py ./au-probe
python3 examples/sdk/tools-editing/run_au_sidechain_host.py AU_EVIDENCE HOST_RUN --verify
```

The same command accepts an adapter to a DAW. The adapter supplies the actual input observation and captured PCM from that DAW. A receipt reports agreement with this fixture.

The saved-gain comparison stages the same edit in TypeScript and Python. Lowering the detector feed by about 6.02 dB halves its amplitude. The test compares the ZIP members, reopens the edited archive in a fresh AU instance and then reopens the original archive. The plug-in state and both WAV crops stay byte-identical.

```console
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py ./au-probe AU_EVIDENCE AU_GAIN_EDIT
python3 examples/sdk/tools-editing/check_au_saved_sidechain_edit.py AU_EVIDENCE AU_GAIN_EDIT --verify
```

The offline command compares the TypeScript and Python archives, checks the exact Production and Manifest changes, and verifies both PCM captures and their source identities. It uses the original reference evidence and the saved edit directory.

## Check typed proposals before dispatch

Build the JavaScript SDK and make the Python SDK importable, for example by installing the local SDK or pointing `PYTHONPATH` to the absolute `sdk/python/src` directory. From the repository root run `python examples/sdk/tools-editing/test_typed_parameter_gate.py`. Both references check 23 immediate proposals and 26 block automation proposals. The example covers numeric, boolean and choice values, wrong instances, revoked or missing access, old revisions, wrong units and stale current values.

When a host constructs the request directly, the revision must be numeric 1. A boolean revision returns `invalid-proposal` in both SDKs.

```mermaid
flowchart LR
  Tool["Tool proposal"] --> Gate["Host · check IDs, grants, revisions and values"]
  Catalog["Current authorized catalog"] --> Gate
  Gate --> Checked["checked · wait for confirmation"]
  Gate --> Rejected["Rejected · skip dispatch"]
```

The shared test compares validation decisions before native dispatch. The [Windows two-format replay](#compare-the-live-vst3-and-clap-gain-controls) passes the same typed request from both SDKs directly to `ReferenceParameterHost.typed_proposal`. The host creates its current authorized catalog from the backend snapshot, then uses the same compare-and-set and Undo path for both formats. An undisclosed ID, a wrong unit, a revoked grant, and a stale replay are rejected. Applying the proposal changes both live gains from 37.5% to 25%. CLAP rejects a subsequent 25.5% proposal at native dispatch because its Float32 gain cannot represent that value exactly. Gain, project revision, and native state bytes stay at the successful edit. Undo still restores both formats to 37.5%. [Proposal draft](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

For confirmed edits, the reference host accepts an optional `request_id` alongside the proposal bytes. The host processes catalog reads, Apply and Undo one at a time. The native check pauses the first write and submits two requests together. The identical retry returns the original receipt and the changed proposal conflicts. Resending the identical bytes with the same ID after a lost response recovers the original Apply result, including its original revision after Undo, without another write. Different bytes with the same ID return `request-id-conflict`. Revoked access returns `denied` before the host exposes the receipt. The example retains successful receipts in memory for one host session.

The host can issue a separate `caller_scope` for each attached client. The client supplies its request ID. The trusted host passes the local scope handle and enforces the intersection of host and caller grants. The same ID can be used independently in two scopes. Revoking one scope makes its catalog and receipts unavailable and leaves the other scope active. The default scope is for local host calls.

The example's `ParameterAttachment` binds that scope to an existing Project Sync subscription. Detaching removes both routes. Replacing the subscription with a score-only view, or closing the project, also invalidates the old parameter route. A replacement attachment starts with a fresh scope and its own receipts. This example connects access lifetime. Parameter revisions and saved Project Sync projections are exercised separately.

<a id="saved-typed-parameter"></a>
## Save a typed parameter edit and publish the committed view

Run the Windows VST3 and CLAP gain fixtures with the [saved typed edit verifier](../../../../../../examples/sdk/tools-editing/check_saved_typed_parameter.py). The reference backend holds one open live device and one conditional OSTFP checkpoint. It reads and stages the native state, prepares Undo, saves the archive, then publishes the corresponding Project Sync revision. The watcher reads revised gains from saved state witnesses. The other device stays at 25%. Undo restores the original ZIP bytes. A preview, a wrong unit, a stale request, and a retry of an existing receipt produce no new revision.

```mermaid
flowchart LR
    Apply["Typed Apply or Undo"] --> Native["Live gain and native state"]
    Native --> Save["Commit OSTFP checkpoint"]
    Save --> Notice["Project Sync notice"]
    Notice --> Watcher["Second client reads the saved gain"]
```

Run from the repository root. Use the current Windows loader and fixture built in the [native module smoke test](../../../sdk/cpp/README.md#windows-native-module-smoke-test) for `$VstHost` and `$VstGain`. The verifier starts the loader with `--fixture --parameter-session`. Set `$ClapHost` and `$ClapGain` to the CLAP test host and gain module from the build above.

```powershell
python examples/sdk/tools-editing/check_saved_typed_parameter.py $VstHost $VstGain $ClapHost $ClapGain
```

The verifier also commits competing edits to both devices from a separate SQLite writer while the typed edit is staged. The losing edit restores the live gain and native state bytes, leaves the winning checkpoint in place, and creates no Apply receipt, Undo or notice. The watcher stays on its last published revision until the host reconciles the competing save.

Reloading the winning checkpoint restores the saved 37.5% on the active native device and publishes revision 4 once. The other device retains the winner's 50%. A fresh proposal can then apply at revision 5. Undo publishes revision 6 and restores the exact winning ZIP. The reference reload accepts a single successor revision. It requests a project reopen when multiple saved revisions were missed.

The verifier also interrupts one save before commit, then drops the response to a different save after commit. The first attempt restores the live state without a notice or Undo. For the committed attempt, the host reads the receipt using the exact base revision, archive identity, and operation ID. It returns the committed revision and publishes one view without retrying the SQLite write or writing the native device again.

Undo uses the same receipt check when its save response is lost. A separate process can retrieve the Undo revision after the response is lost. The original Apply receipt stays available, and the restored ZIP is published once.

If another writer saves a newer checkpoint before the lost response is recovered, the old receipt remains historical. The host preserves the newer ZIP, sends no notice for the superseded revision, restores the prior live state, and asks to reopen the project before another edit.

The verifier reopens the latest SQLite checkpoint in a fresh native plug-in process and starts a new Project Sync instance. The new instance starts at view revision 1 while retaining storage revision 8 as its save baseline. Old-instance requests are rejected. Apply and Undo publish view revisions 2 and 3 and save storage revisions 9 and 10. Undo restores the reopened ZIP exactly.

The same verifier exports the SQLite checkpoint archives and replays them through JavaScript Project Sync. The live Python session and JavaScript replay agree on archive identity, visible gains, revision numbers and notification delivery across Apply, Undo, failures, the superseded save and the new session.

Pass `--vst3-sync $SyncProbe $SyncFixture` to replay both languages' exact view bytes through two live VST3 Tools. The native probe checks all 17 stages. It replaces both subscriptions on reopen, rejects delayed notices from the previous attachment and rejects a reply below the requested revision. Rejected edits and repeated notices cause no extra snapshot read. [Probe build](#replay-the-parameter-views-through-vst3)

<a id="save-both-devices-in-one-ostfp"></a>
### Save both devices in one OSTFP checkpoint

The command above also opens VST3 and CLAP in one saved project. Saving VST3 at 50% preserves CLAP at 25%. Saving CLAP at 37.5% preserves the preceding VST3 save. Undo on the latest CLAP edit restores the exact preceding ZIP. The Score and WAV stay byte-identical. Both SDKs reopen the same state bindings. After reopen, the sync revision starts again at 1 while the next save advances the existing SQLite revision.

```mermaid
flowchart LR
    A["Open · VST3 25% / CLAP 25%"] --> B["Save VST3 · 50% / 25%"]
    B --> C["Save CLAP · 50% / 37.5%"]
    C --> D["Undo CLAP · restore preceding ZIP"]
    D --> E["Reopen · VST3 50% / CLAP 25%"]
```

The verifier also inserts two instances of the same VST3 product on the same track. It addresses each by the channel and device ID. The second edit can be undone to the exact preceding ZIP while the first instance retains its saved value. Both SDKs resolve the two bindings separately. Opening two live instances on one saved device binding is refused before either instance is modified.

<a id="reload-an-external-multi-device-save"></a>
### Reload an external multi-device save

The same verifier saves a successor OSTFP from a separate Node process. It forces the second device to refuse its state after the first has already restored. The host rolls back both live devices and keeps serving the previous Project Sync view. A successful retry restores both devices and publishes one revision. A fresh edit and Undo preserve the exact externally saved ZIP.

The verifier also commits a newer archive from another Node process between the first and second native restores. The host discards the overtaken reload, restores the previous live states and keeps the previous sync view. The session must reopen because it missed two storage revisions. Reopen loads the latest archive under a fresh Project Sync identity. A new edit starts from the winning storage revision and its Undo restores the winning ZIP byte for byte.

If a device also refuses the rollback, the host ends the current session. All existing handles lose discovery, catalog, proposal, receipt and Undo access, even without a Project Sync subscription. The saved ZIP stays intact. Reopen restores both devices under a fresh identity and allows editing to resume.

The shared Python reference host can apply and undo Boolean and choice edits. The native adapter translates values, so the client sends a JSON Boolean or the catalog choice ID without a unit. Windows VST3 and CLAP fixtures exercise both types through the JSON pipe dispatcher, including readback, receipt retries and Undo.

The AUv3 reference can exercise the same two discrete edit types by mapping known gain values in its adapter. Run the AU parameter-tree checker with `--discrete` and the compiled probe. The replay measures both instances, verifies Undo, and restores the edited state into a fresh instance.

The saved reference replays Boolean and choice edits with two instances of the same plug-in product. The host saves the edited device state in OSTFP, publishes the typed values through Project Sync, and reopens both devices on fresh instances. Undo restores the original OSTFP bytes. The second device, Score and source WAV retain their original bytes throughout the edit.

The saved reference also commits a peer-device edit from a second host while the first host is awaiting confirmation. The first proposal becomes stale and leaves no receipt or native write. After explicit reconciliation, the winning OSTFP and typed Project Sync view agree. An Undo with an old revision leaves the winning archive intact.

The reference also checks a conflict after a typed write reaches the live plug-in. If a second host saves first, the original host restores the exact prior plug-in state and keeps its current Project Sync view. The losing edit has no Apply receipt or usable Undo. Explicit reconciliation then loads the saved winner.

The reference simulates a plug-in adapter reporting failure after loading the saved state. The host restores the previous live state and keeps its published revision. A successful retry loads the saved state and publishes one new revision.

If a second save overtakes a typed checkpoint during native restore, the reference host restores its previous live state and keeps the current Project Sync revision. Reopen loads the latest saved archive and publishes the restored typed values in a fresh session.

If both native restore and its rollback fail, the reference closes the affected project session. Existing catalog and edit clients lose access, and existing Project Sync subscriptions can no longer read it. A new session can load the last committed OSTFP.

After the session closes, a previously attached JSON-pipe client receives an empty instance list, a null catalog, and denied replies for preview, Apply, receipt lookup and Undo. These replies use the existing published output schemas.

A failed saved Apply or Undo can leave a staged native change. If the native device cannot be rolled back, the reference host returns reopen-required, closes client and Project Sync access, and lets a new session load the last committed OSTFP.

Revoking a client's write grant after native staging can also require rollback. The same session closure and reopen-required reply apply if that rollback fails.

Run `check_saved_discrete_parameter.py` with the format, mode (`switch` or `choice`), probe and module for VST3 or CLAP. For AUv3, run `check_au_parameter_tree.py --saved-discrete` with the compiled AU parameter-tree probe.

## Apply and undo a Boolean CLAP switch

Build the Portable DSP CLAP example with `BUILD_TESTING=ON`. Run `python examples/sdk/tools-editing/check_native_switch.py CLAP_HOST SWITCH_MODULE`, using the built `portable_dsp_clap_test` executable and `portable_dsp_switch_clap_fixture.clap` module. The switch fixture has a distinct CLAP ID and saved-state header. It signals a stepped parameter with native values 0 and 1. The catalog exposes a JSON Boolean to the Tool.

```mermaid
flowchart LR
  A["true · pass stereo audio"] -->|Confirm false| B["false · silence"]
  B -->|Undo| C["true · original samples and state bytes"]
  B -->|Save and reopen| D["fresh instance · silence"]
```

Both SDKs check the same proposal. The host dispatches only after confirmation. A numeric zero in the Boolean proposal, a revoked write grant and a stale proposal are rejected. The native probe checks four samples per channel at each step.

To repeat the same proposal with VST3, build the [Windows fixture](../../../sdk/cpp/README.md#windows-native-module-smoke-test) with `-DOSTF_VST3_SWITCH_FIXTURE` and give its module a separate output filename. Build the loader with the usual options. Run `python examples/sdk/tools-editing/check_native_switch.py --vst3 VST3_HOST SWITCH_MODULE`. The VST3 switch uses a separate class ID, `stepCount: 1`, and a distinct saved-state header. The loader checks four mono samples.

## Apply and undo a CLAP choice

Build the Portable DSP CLAP examples with `BUILD_TESTING=ON`, then run `python examples/sdk/tools-editing/check_native_switch.py --clap-choice CLAP_HOST CHOICE_MODULE` with the `portable_dsp_clap_test` executable and `portable_dsp_choice_clap_fixture.clap`.

| Proposal ID | Display text | Native CLAP value | Audio gain |
|---|---|---:|---:|
| `double-level` | Double | 2 | 200% |
| `muted-level` | Muted | 0 | 0% |
| `unity-level` | Unity | 1 | 100% |

The adapter uses the ID regardless of display order. Both SDKs reject the label `Double`, an unknown ID and the number `2` as proposal values. On confirmation the output doubles, and Undo restores the original samples and state bytes. The replay also applies the mute choice and reloads the saved doubled level in a fresh instance.

To run this replay with VST3, build the [Windows VST3 fixture](../../../sdk/cpp/README.md#windows-native-module-smoke-test) with `-DOSTF_VST3_CHOICE_FIXTURE` and a distinct output filename. Run `python examples/sdk/tools-editing/check_native_switch.py --vst3-choice VST3_HOST CHOICE_MODULE` with the rebuilt loader. VST3 uses normalized positions `0`, `0.5` and `1` with `stepCount: 2`. The same proposal IDs select mute, unity and double gain.

## Check a block automation proposal

SDK 1.x checks one revision 1 step or linear ramp proposal against an authorized catalog and host-issued block. Frame offsets must increase strictly within `[0, frameCount)`. Ramps require an explicitly enabled numeric parameter. Durations are positive integers up to the block length. A ramp may finish in the next block. The host tracks outstanding events across requests.

A `checked` result permits further review. The reference host requires boolean grants, confirms separately and rechecks access, block identity and catalog after the handoff callback. An expired or replaced offer returns `stale-block`. Revoked access returns `denied`. Neither dispatches audio. Existing SDK signatures and decisions are unchanged.

- Japanese — Reconfirm referral rights, automatic control permissions, and target blocks just before speech processing.The host is responsible for managing the lamp across the block.
- Español — Antes de procesar audio se revisan el bloque y los permisos de lectura y automatización. El anfitrión gestiona las rampas entre bloques.
- 简体中文 — Recheck target block, read and automation permissions before processing. The host manages ramps across blocks.

After building TypeScript, run `python tools/check_selected_velocity.py --operation block` against installed packages. The paired tests cover 900 combinations of frame positions, block lengths and step or ramp durations. Native audio checks below cover offline steps.

The same reference test, `python examples/sdk/tools-editing/test_typed_parameter_gate.py`, also checks 26 automation proposals in both SDKs. The host's four-frame block accepts offsets 0 through 3. The example below sets 25.5% at frame 0 and 50% at frame 3. It checks the project and catalog revision, current value, block ID and the explicit automation grant before accepting points.

| Frame offset | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Proposed gain (%) | 25.5 | 25.5 | 25.5 | 50 |

The references reject frame 4, duplicated or out-of-order offsets, values outside the parameter domain and an expired block ID. This test verifies the proposal gate. [Draft contract](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

The native replay uses the same gate with a CLAP gain fixture. Run `python examples/sdk/tools-editing/check_native_automation.py CLAP_HOST GAIN_MODULE` with the built `portable_dsp_clap_test` executable and `portable_dsp_gain_clap.clap` module. Its confirmed proposal starts at 100%, sets 50% at frame 1 and sets 25% at frame 3. The probe checks the gain at handoff, queues two native events, and returns all four samples per channel.

| Sample frame | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Left output | 1 | 0.5 | 0.5 | 0.25 |
| Right output | −1 | −0.5 | −0.5 | −0.25 |

The replay also checks that preview, a revoked grant and reusing the consumed block ID cause zero additional renders. The native probe refuses a stale expected gain.

For VST3, build the [Windows fixture](../../../sdk/cpp/README.md#windows-native-module-smoke-test) with `-DOSTF_VST3_AUTOMATION_FIXTURE` and a separate output filename. Rebuild the loader and run `python examples/sdk/tools-editing/check_native_automation.py --vst3 VST3_HOST GAIN_MODULE`. This fixture accepts the two points in one VST3 parameter queue. The mono output matches the CLAP left channel above. The probe also checks that a queue with an out-of-range second point leaves the previous samples and gain intact.

## Render a saved device automation lane

Run `python examples/sdk/tools-editing/check_saved_automation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE` with the two automation fixtures above. The replay creates an OSTFP with the original native state bytes and two Production step lanes. Each lane uses the native parameter ID. The VST3 fixture's normalized range ends at 100% gain and the CLAP fixture's range ends at 200%. The saved normalized values differ while the exposed gain proposals agree.

At 48 kHz and 24,000 PPQ the generated Score changes from 120 to 240 BPM at Source Tick 2. Both SDKs reopen the package, evaluate the saved gain points and compare exact and rounded frame positions. The four-frame block starts at sample 0.

| Source Tick | 0 | 1 | 4 | 6 |
|---|---:|---:|---:|---:|
| Absolute sample frame | 0 | 1 | 3 | 4 |
| Role in this block | Starting gain | 50% | 25% | Next block |

Both native fixtures produce the same gain at each frame of the first block. A separate saved lane exercises a rounding collision between exact frames 2 and 2.5. The reference refuses that lane before dispatch. This replay covers a numeric step lane with an explicit initial value at absolute sample 0. [Draft contract](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#block-scoped-automation-proposal-reference)

The reference also compares later block plans in both SDKs. For each one it keeps the gain from the last point before the block, then subtracts the block's absolute start from each point inside it. A point exactly on the left boundary becomes a change at offset 0. A window with no points retains its gain and needs no proposal.

| Absolute block start | Gain immediately before (%) | In-block changes (offset → gain %) |
|---:|---:|---|
| 0 | 100 | 1 → 50, 3 → 25 |
| 1 | 100 | 0 → 50, 2 → 25, 3 → 0 |
| 2 | 50 | 1 → 25, 2 → 0 |
| 4 | 25 | 0 → 0 |
| 5 | 0 | None |
| 8 | 0 | None |

Each native module also renders the adjacent windows starting at 0, 4 and 8 in a single instance. The probes compare the actual carried gain before each block. A point at absolute frame 4 mutes the second block from its first sample. The third block has no automation events and stays silent.

| Absolute start | VST3 mono / CLAP left output | Final gain (%) |
|---:|---|---:|
| 0 | 1, 0.5, 0.5, 0.25 | 25 |
| 4 | 0, 0, 0, 0 | 0 |
| 8 | 0, 0, 0, 0 | 0 |

If the second window instead claims that the current gain is 100%, both probes refuse it after rendering the first window.

The same test seeks directly to absolute sample 2. A disposable fixture opens the saved native state, sets the held gain from the saved lane to 50%, and captures the prepared native state. The playback instance restores that state before processing. The VST3 mono output and CLAP left output are `0.5, 0.25, 0, 0`. The unprepared instance, the original state still at 100% and the other format's state all fail before rendering the seek block. This reference prepares one stateless gain control. Effects with signal history require their own reproducible seek preparation.

## Edit and undo a saved device automation point

Build the VST3 fixture above with `-DOSTF_VST3_AUTOMATION_FIXTURE`, then run `python examples/sdk/tools-editing/check_saved_automation_edit.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE`. Both SDKs stage an edit to Source Tick 4 in the VST3 device step lane. The normalized value changes from 0.25 to 0.125. The test reopens both packages, compares unchanged members byte for byte, and checks VST3 audio at 12.5% and CLAP audio at its original 25%.

```mermaid
flowchart LR
  Original["OSTFP · VST3 point 0.25"] --> Staged["Stage point 0.125 · update digest"]
  Staged --> Saved["Host commits · reopen revision 2"]
  Saved --> Undo["Fresh process · Undo restores original ZIP"]
```

The host's SQLite commit is conditional on the original revision. After reopening the checkpoint, Undo restores the exact original archive and 25% VST3 gain. [API contract](../../../sdk/API_REFERENCE.md#replace-a-saved-device-automation-point)

The replay also negotiates the saved edit with the same TypeScript and Python encoders. The host checks the granted lane and tick, base revision, archive digest and previous point value before staging. It rechecks the grant on confirmation. The example revokes access after staging and makes a competing CLAP-lane save win between staging and commit. The losing proposal has no save receipt and cannot be undone. [Negotiated operation](../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

<a id="insert-a-saved-device-automation-point"></a>
## Insert a saved device automation point

The same saved-automation verifier inserts 0.125 at Source Tick 2 in the VST3 lane. Both SDKs stage the same fixture ZIP. The VST3 gain at sample frame 2 changes from 0.5 to 0.125, while the CLAP output stays the same. Undo restores the initial ZIP and sound. After an independent CLAP edit wins the save, the reference rejects the old archive, inserts into the winning ZIP, and can Undo without losing the other lane.

[SDK API](../../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

## Remove a saved device automation point

The [saved-automation verifier](../../../../../../examples/sdk/tools-editing/check_saved_automation_edit.py) removes the point at Source Tick 1. VST3 and CLAP retain the preceding gain through frames 1 and 2, then apply the existing point at frame 3. The other lane and unrelated archive members retain their original bytes. The verifier also removes the first and tail points in a separate case, checks the unresolved baseline, and confirms that removing the final point is refused.

The host's saved Undo restores the original ZIP bytes and VST3 audio. [SDK API](../../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="request-an-insertion-at-an-empty-source-tick"></a>
### Request an insertion at an empty Source Tick

A Tool negotiates `insert-saved-device-automation-point` with the `saved-automation-insert` and `edit-transaction` host features. It proposes `before: null` and a normalized `after` against the reviewed lane, Source Tick, archive hash and revision. The existing saved-automation verifier compares both SDK encodings and tests preview, grant revocation, Apply and exact Undo. When an independent save occupies the same tick after staging, the proposal loses without an Undo. A fresh proposal for that now-occupied tick returns `occupied-point`.

With a rebuilt Windows profile fixture, `--vst3-tool $VstHost $VstFixture` requests the insertion through the shared VST3 proposal interface. The returned bytes match both SDK encoders. The Tool declines a different lane or a numeric `before` value. The host applies and saves the returned proposal only after its own checks.

The Project Sync replay checks 13 checkpoints. The VST3 watcher's row is `null` at an empty tick, `0.125` after insertion, and `null` again after Undo. A concurrent insertion then wins with `0.375`. The CLAP editor retains its selection and sees authorized background values. Preview and rejected proposals leave both views at their last published revision. With `--vst3-sync`, two native VST3 Tools replay the exact scoped views from both SDKs.

<a id="request-removal-of-a-saved-device-point"></a>
### Request removal of a saved device point

The reference VST3 Tool advertises `remove-saved-device-automation-point` and returns the reviewed normalized `before` value with `after: null`. A competing save changes the same point from 0.5 to 0.75 before the removal commits. The host keeps 0.75 and refuses the old proposal. After a fresh review, removal can commit, and its Undo restores the competing ZIP bytes exactly.

<a id="sync-removal-of-a-saved-device-point"></a>
### Synchronize removal and Undo

With the saved-edit command above and both `--vst3-tool` and `--vst3-sync`, two live VST3 Tools replay 12 checkpoints from each SDK. A saved removal appears as `null`, Undo restores the point, and a winning concurrent edit appears as `0.75`. The CLAP editor retains its selection. Preview, revoked access, stale or conflicting proposals, and refusal to remove the last point add no snapshot reads.

## Request a saved point edit from VST3

On Windows append `--vst3-tool TOOL_LOADER TOOL_FIXTURE` to the saved edit command. Use the [VST3 loader and profile fixture build](#run-the-windows-vst3-comparison). The host discovers the operation and sends the project, revision, digest, lane, Tick and current value. The live VST3 fixture proposes half the current value. Its returned bytes match the TypeScript and Python proposal bytes.

The host verifies that the Tool returned the same context, then uses the native reply for the grant, save, audio and Undo tests. The fixture declines the CLAP lane and the host rejects a substituted base revision. The Tool has no archive write access.

The same command tests a competing CLAP save followed by a fresh VST3 proposal. The host discards the old proposal and obtains a new one from the current revision and archive digest.

| Revision | Saved change | VST3 gain | CLAP gain |
|---:|---|---:|---:|
| 1 | Open | 25% | 25% |
| 2 | Competing CLAP save | 25% | 12.5% |
| 3 | Fresh VST3 proposal | 12.5% | 12.5% |
| 4 | Undo the VST3 edit | 25% | 12.5% |
| 5 | New VST3 proposal after Undo | 12.5% | 12.5% |

Revision 4 restores the exact ZIP from revision 2. The proposal issued at revision 2 is stale even though the ZIP digest matches. The reference verifies the surviving CLAP sound with the real module and compares the scoped Project Sync views in both SDKs.

## Sync saved automation after commit

SDK 1.x supports one numeric device step point per edit in a supported OSTFP with one Production Session companion. Address the lane by ID and use a nonnegative safe integer Source Tick. Insert only at an empty tick. Replace or remove only an existing point. Values range from 0 to 1 inclusive. Removing the last point is refused. After removing the first point, the baseline before the next point is unresolved.

The writers return candidate bytes. They reject a stale ZIP identity and preserve the original bytes on an unchanged replacement. The reference host checks the saved revision even after an exact Undo. Only boolean `true` confirms a save or grants permission. Hosts that supplied strings or numbers must pass explicit booleans. SDK signatures are unchanged.

- Japanese — Adding is empty, changing, or deleting is subject to existing points.Use a false value to approve and write permissions.You can't reuse old proposals even if you return to the original content with Undo.
- Español — Inserte en un tick libre y cambie o borre un punto existente. Use booleanos para confirmar y autorizar. Tras deshacer debe renovar la propuesta.
- 简体中文 — Insert at empty ticks only. Update or delete existing points only. Confirmation and permission values must be Boolean. Submit a new proposal after Undo.

After building TypeScript, run `python tools/check_selected_velocity.py --operation points` for the installed wheel and npm package. The test compares complete ZIP bytes for all three edits, refuses non-boolean grants, reopens SQLite and checks exact Undo. It uses opaque fixture states. The native checks below separately measure audio and notifications.

The same edit replay reads the committed SQLite checkpoints into both SDKs' Project Sync hosts. The editor keeps its CLAP selection while the VST3 point at Source Tick 4 changes in its background view.

| Checkpoint | VST3 watcher value | Editor scope | Revision notice |
|---|---:|---|---|
| Open, preview and denied edit | 0.25 | Both lanes | None |
| Committed edit | 0.125 | Both lanes | 2 |
| Scope narrowed and stale request refused | 0.125 | Score title | None |
| Committed Undo | 0.25 | Score title | 3 |

An independent replay verifies that the winning CLAP edit sends one notice and the competing VST3 edit sends no additional notice. Old responses, retired subscription IDs and duplicate notices are rejected. This test runs the SDK hosts and clients in the reference processes.

On Windows, append `--vst3-sync SYNC_HOST SYNC_FIXTURE` to the saved automation edit command. Build the [Project Sync ABI probe and profile fixture](#verify-the-native-project-sync-binding). The probe replays two seven-stage traces from each SDK in two real VST3 Tool instances. It checks exact view bytes, the revision that causes each refresh, the revoked source after narrowing and rejection of a late revision reply. In the competing-writer trace, the losing save and stale retry after Undo cause no snapshot reads. Each new confirmed revision does.

Run both native checks together with the following command. Set the PowerShell variables to the executable and module paths from the respective builds.

```powershell
python examples/sdk/tools-editing/check_saved_automation_edit.py $VstHost $VstAutomation $ClapHost $ClapGain `
  --vst3-tool $ToolLoader $ToolFixture --vst3-sync $SyncHost $SyncFixture
```

## Compare score edits

### Score workspace · Python CLI preview

Install the development wheel in a clean Python 3.11+ environment. The following PowerShell example uses a fresh directory containing a supported Core 6.0.0 file named `song.ostf`. Prepare `velocity.json` with the proposed changes. The example assumes the named note currently has velocity 100. Use the actual IDs and value from your score.

```json
[{"noteId":"lite.note.2.1","before":100,"after":90}]
```

```powershell
$opened = ostf-score-edit init edits.sqlite song.ostf | ConvertFrom-Json
$editArgs = @('edits.sqlite', 'edit-note-velocity', 'velocity.json',
              '--track', 'lite.melody', '--clip', 'lite.clip.2', '--note', 'lite.note.2.1',
              '--base', $opened.base)
$review = ostf-score-edit preview @editArgs | ConvertFrom-Json
$review | ConvertTo-Json -Depth 8
```

After checking the IDs, before and after values and candidate digest, run the next commands to save, export and restore the original.

```powershell
$saved = ostf-score-edit apply @editArgs --approve $review.approval | ConvertFrom-Json
ostf-score-edit export edits.sqlite changed.ostf --base $saved.base
$restored = ostf-score-edit undo edits.sqlite --base $saved.base | ConvertFrom-Json
ostf-score-edit export edits.sqlite restored.ostf --base $restored.base
```

| Observed stage | Revision | Velocity | Undo available |
|---|---:|---:|---|
| Open and preview | 1 | 100 | No |
| Apply and reopen | 2 | 90 | Yes |
| Undo and reopen | 3 | 100 | No |

- Japanese — In the development Python CLI, save to SQLite for work without changing the original.Apply only the proposed proposal, and return the previous one to the original byte column even after rebooting.Even if the original is changed separately after importing, it will not be reflected in the work version.
- Español — La CLI preliminar de Python guarda una copia en SQLite. Revise la propuesta antes de aplicarla. Al volver a abrir puede deshacer el último cambio y recuperar los bytes originales. La copia es independiente del archivo importado.
- 简体中文 — The development Python CLI stores the working copy in SQLite. Review before applying. After reopening, you can undo the latest change.

[Command reference and limits](../../../sdk/python/README.md#score-workspace--python-cli-preview) · [Independent consumer](../../../../../../examples/sdk/tools-editing/check_save_contract.py)

Run `python tools/check_selected_velocity.py --operation save` from the repository root to build and install the wheel and run the actual command. The six Windows x64 cases cover velocity, splits and scales in Core and score-only OSTFP. Each races two writers and verifies stale refusal, reopened content and byte-exact Undo. The velocity cases also simulate a failed SQLite write. The published 1.1.27 wheel and the JavaScript reference host do not provide this CLI.

### Adding scales · stable SDK 1.x contract

Use revision 1 `edit-scale` with `harmony-range` to add a timed scale over an
existing chord. The [Python](../../../sdk/python/README.md#scale-additions)
and [TypeScript](../../../sdk/typescript/README.md#scale-additions) package roots
cover supported Core 5.4.0 and 6.0.0 scores and score-only OSTFP projects.
Existing public draft names and return types stay available.

For a selection from Score Tick 480 up to 960, a chord starting at 470
and ending at 500 appears in the context. The proposal below adds A minor
for the full selection. An existing scale ending at 480 or starting at 960
remains untouched.

```json
[{"id":"profile.scale","start":480,"duration":480,"tonic":{"step":"A","alter":0},"intervals":[0,2,3,5,7,8,10]}]
```

| Step | Result |
| --- | --- |
| Read and encode | Return PPQ, the half-open range and intersecting chord and scale placements in saved order. |
| Parse | Require a nonempty array, unique IDs, integral ticks and positive durations inside the range. Tonic is A–G with integer alteration −2 to 2. Intervals are distinct integers 0–11 including 0. |
| Stage | Check the live revision and all existing scale placements. Adjacent intervals are allowed. A one-tick overlap rejects the batch. |
| Write | Check source identity, chord placements and fresh IDs. Append in proposal order, keeping existing score tokens. The host checks freshness again before commit and Undo. |

Use a fresh ID of 1–128 ASCII characters starting with a letter or digit,
followed by letters, digits or `._:-`. Writers now reserve existing `id`
fields including references throughout the score, skipping opaque
`extensions` payloads. A conflicting ID requires a new proposal.
Use `SDK.INVALID_ARGUMENT` to diagnose an invalid range or revision,
`SDK.INVALID_STRUCTURE` for invalid placements, overlaps or ID conflicts,
`SDK.STALE_ARTIFACT` for a changed revision or source, and `SDK.RESOURCE_LIMIT`
when the context or proposal exceeds 65,536 UTF-8 bytes.

This contract covers additions. Replacement, deletion, key changes,
dependent documents, transport and DAW storage have separate scopes.
The existing comparison diagram applies because the transaction flow is unchanged.

- Japanese Read the specified range and the weighted code and scale in the order of saving.In the example, add a scale in a minor from 480 ticks to 960 ticks.You can share the boundaries between existing sections.If one tick is overlapped, or if the used ID is specified, it will be refused at once.
- Español　Se leen los acordes y escalas que cruzan la selección en el orden guardado. Se añade la menor desde el tick 480 hasta el 960, sin incluirlo. Se admite el contacto entre extremos. Un solapamiento o un ID ocupado rechaza el lote.
- Read overlapping chords and scales in saved order. The example adds A natural minor from tick 480 to 960 exclusive.

The [installed SDK checks](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51268778704) passed on Windows Server 2022 and Ubuntu 24.04 with Python 3.12 and Node 22.13.1. Windows x64 also passed the separate VST3 reference comparison.

Run the [Python consumer](../../../../../../examples/sdk/tools-editing/check_scale_contract.py) and [Node consumer](../../../../../../examples/sdk/tools-editing/scale-contract.mjs)
against freshly packaged SDKs.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation scale
```

### Selected note velocity · stable SDK 1.x contract

Use `edit-note-velocity` revision 1 with `note-selection` to soften a chord without
moving notes. This contract covers the [Python](../../../sdk/python/README.md#selected-velocity)
and [TypeScript](../../../sdk/typescript/README.md#selected-velocity) package roots for
direct notes of one Track and Clip in supported 5.4.0 or 6.0.0 Core and score-only
OSTFP inputs. It preserves the existing draft function names. The optional Tools
transport, comp and take resolution, multiple clips, external dependencies and
each DAW's persistence and Undo implementation have separate scopes.

| Input or action | Result |
| --- | --- |
| Select unique IDs in any order | The host sends notes in Clip order. A proposal may change a subset. |
| `[{"noteId":"n1","before":60,"after":70},{"noteId":"n2","before":null,"after":50}]` | Replace 60 with 70 and add 50 only if n2 had no attack velocity. |
| Unchanged value, including `6.00e1` → 60 | Keep the original numeric spelling. An entirely unchanged proposal creates no host Undo entry. |
| Missing or ambiguous Track or Clip | `SDK.UNRESOLVED_RESOURCE` |
| Empty or duplicate selection, unknown selected note, change outside selection or empty edit | `SDK.INVALID_ARGUMENT` |
| Stale velocity or mismatched archive identity | `SDK.STALE_ARTIFACT` |
| Duplicate proposal ID, invalid attack velocity or retained deviation endpoint outside 1–127 | `SDK.INVALID_STRUCTURE` |
| Proposal larger than 65,536 UTF-8 bytes | `SDK.RESOURCE_LIMIT` |

Validate every change before returning a candidate. Preserve the bytes outside
modified Score tokens, including unknown data allowed by the edit policy. The
host checks project identity and revision again at commit. A competing edit
prevents commit or Undo. Archive pins are updated on save. Undo restores the
original bytes in the reference hosts. Existing callers should remove duplicate
selection IDs before submission. No method rename or file migration is needed.

- SDK 1.x supports onset velocity edits on selected notes directly inside one clip. When the value is absent, use `null` . Keep both proposed and adjusted values in 1–127. Reject the whole batch on mismatch and preserve the spelling of untouched notes.
- Español　El SDK 1.x garantiza la edición de la velocidad de ataque de notas directas de un clip. Use `null` si falta el valor previo. El valor y el resultado con desviación deben quedar entre 1 y 127. Un conflicto rechaza todo el lote y se conserva la escritura de los valores intactos.
- SDK 1.x supports onset velocity edits for selected notes in one clip. When the original value is absent, use `null`Both the new value and the adjusted value must be in 1–127. Reject the whole batch on conflict and retain unchanged values exactly.

Run the [independent consumer](../../../../../../examples/sdk/tools-editing/check_velocity_contract.py) and its
[Node counterpart](../../../../../../examples/sdk/tools-editing/velocity-contract.mjs) with freshly packaged SDKs.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py
```

The Windows x64 local check and [Windows Server 2022 and Ubuntu 24.04 package tests](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51262367328) cover 147 Core cases per language,
22 paired host scenarios and 16 prelaunch refusals. It does not certify
a published package. The diagram below also applies to the selected-note
contract because the request and transaction sequence is unchanged.

### Compare the three reference operations

The JavaScript and Python samples run the same test tool. Each host builds its own request from the same score and selection, validates the reply with its SDK, commits the edit, reopens the saved file and restores the original bytes with Undo. The selection arrives in reverse click order and each host rebuilds the saved Clip order.

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

From the repository root, build the TypeScript SDK using its documented local build prerequisites and run the comparison. The Python host imports the SDK source in this checkout.

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| Operation | Result checked after reopening |
|---|---|
| Velocity | The first selected note changes from 100 to 90; all other fields and notes are preserved. |
| Split | A note in a Clip at Score Tick 30720 becomes two Clip-relative notes at 0 and 960, with a gap. The original ID stays on the first note. Each host allocates a different ID for the second. |
| Scale | The tool reads an Am chord crossing into the selection and adds an A minor scale in the selected range `[480, 960)`. |

The comparison checks each result against expected Score data. It compares request and proposal JSON by value, verifies Manifest pins, checks byte-exact Undo and exercises failed or declined edits in both file formats. The work happens on temporary copies of the [demo](../../../../../../examples/6.0/a-path-into-the-chorus.ostf). The test derives a score-only input by excluding lyric references.

In the portable run, the test tool runs as a subprocess through standard input and output. Both portable hosts use single-writer storage and inject a competing revision before commit to exercise rejection. Real DAWs must bind the same transaction to their own atomic storage and UI Undo. Runtime audio is outside the comparison.

## Refresh background harmony after a commit

SDK 1.x guarantees serialized in-process polling. Give each open project a unique ID. Poll `notice` from the last **accepted** revision, even for the sender. Repeat a missed poll. On `notify`, hide the old snapshot and use `read` and `accept` to refresh. A newer notice raises the minimum acceptable revision. Disconnect clients on close.

Publish complete authorized views after commit. A competing commit or closure during capture raises `SDK.STALE_ARTIFACT`. A changed set of scopes raises `SDK.INVALID_ARGUMENT`. Neither failure publishes the rejected views. No signature migration is needed. Persistence and external DAWs are outside this guarantee.

- Japanese — We will re-inquiry the client from the last revision.Only the latest display is used to send notifications together.
- Español — El emisor también consulta desde la última revisión aceptada. Si se agrupan avisos, solo se muestra la vista actualizada.
- 简体中文 — Search for:Notice of the latest announcement.

After building TypeScript, run `python tools/check_selected_velocity.py --operation sync` to test the installed wheel and npm tarball. Each consumer checks all 24 orders of four notices with replies in reverse order, plus a competing publication.

These two examples run the same scale edit on the host. The Tool that displays Notes reads the updated harmony without changing its selection. The examples also test a notes-only read grant, a different open project, an old proposal, coalesced notices and Undo. They drive ProjectSyncClient with a delayed reply and verify that it exposes the refreshed view only after receiving the expected revision.

```sh
node examples/sdk/tools-editing/project-sync.mjs
python examples/sdk/tools-editing/project_sync.py
```

The hosts report the same committed and Undo revisions. The client rejects an outdated reply and a reply for a different subscription.

While a refresh is pending, the examples pass malformed notices to the client and verify that the outstanding read keeps its subscription and revision. The valid reply then refreshes the view.

The same pending read also survives malformed snapshot replies. The examples check that these replies produce invalid-argument diagnostics and that a valid snapshot can still refresh the view. Replies for a different subscription, or received after the read is complete or the client disconnects, are ignored.

The examples also reject unrecognized scope names, objects and arrays during grant replacement. The existing subscription can still apply the authorized scale edit and Undo it. Set the installed SDK paths to run this check against an npm package and a wheel.

| Project revision | Background harmony | Note selection |
|---:|---|---|
| 1 | Original harmony | Initial selection |
| 2 | A minor scale `sync.scale` | Selection retained |
| 3 | Original harmony restored by Undo | Selection retained |

## Run the Windows VST3 comparison

### Selected note splitting · stable SDK 1.x contract

The [Python](../../../sdk/python/README.md#selected-split) and
[TypeScript](../../../sdk/typescript/README.md#selected-split) package roots
support revision 1 `split-notes` with `note-selection`. Use direct notes in one
Clip of supported Core 5.4.0 or 6.0.0 scores or score-only OSTFP projects.
The VST3 fixture below tests one way to carry a proposal. Discovery, native
transport, playback and a DAW's storage and Undo are separate contracts.

For a Clip starting at Score Tick 30720, split a sustained note into two
attacks with a gap. The host supplies the second ID, here `new.1`.

```json
[{"noteId":"n1","strokes":[
  {"startTick":30720,"endTick":31200,"velocity":72},
  {"startTick":31680,"endTick":32640,"velocity":88}
]}]
```

| Result | Clip-relative start | Duration | Attack |
| --- | ---: | ---: | ---: |
| n1 | 0 | 480 | 72 |
| Gap | 480 | 480 | — |
| new.1 | 960 | 960 | 88 |

Use unique selected IDs and integer half-open Score Tick intervals. Strokes
may touch or leave gaps within the original interval. The first keeps the
source ID. Reserve one distinct, unused ID for every additional stroke in
proposal order, even if the groups arrive in reverse Clip order. Use ASCII
letters or digits first, then letters, digits or `._:-`, up to 128 characters.
Retain pitch, enabled state, release velocity and supported deviation.
An omitted group, empty strokes or an identical single stroke keeps the
original note bytes. An absent velocity differs from an explicit value.
Existing names and signatures remain valid. Pass ID sequences, never a bare string.

| Rejected input | Diagnostic |
| --- | --- |
| Stale revision or changed source identity | `SDK.STALE_ARTIFACT` |
| Duplicate selection, wrong ID count or occupied new ID | `SDK.INVALID_ARGUMENT` |
| Unknown owner or note outside selection | `SDK.UNRESOLVED_RESOURCE` |
| Overlap, zero duration, out-of-range stroke or attack outside 1–127 | `SDK.INVALID_STRUCTURE` |
| Incompatible retained deviation, unsupported references or attributes | `SDK.UNSUPPORTED_FORMAT` |
| Proposal over 65,536 UTF-8 bytes | `SDK.RESOURCE_LIMIT` |

Validate the complete edit before committing a candidate. The host checks
freshness again at commit and before Undo. Review lyrics, take references
and dependent documents separately. The [independent consumer](../../../../../../examples/sdk/tools-editing/check_split_contract.py)
and [Node reader](../../../../../../examples/sdk/tools-editing/split-contract.mjs) compare every interior cut of a 240-tick
note, reverse-order groups, untouched notes and rejection of invalid batches.

- Japanese Split the selected notes in one clip into multiple notes that do not exceed the original section.Keep the first ID, sound height, and active state, and assign the host not overlapping ID to continue.If there are overlapping or old proposals between sections, it will be refused at once.
- Español　Divida notas de un clip dentro de sus intervalos originales. Se conservan la altura, la activación y el primer ID. El anfitrión asigna los demás. Un solapamiento o una revisión obsoleta impide aplicar el lote.
- Split notes within their original intervals in one clip. Preserve pitch, enabled state and first ID. The host supplies other IDs. Reject overlaps and stale revisions.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation split
```

The [installed-package checks](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51266137916) passed on Windows Server 2022 and Ubuntu 24.04 with Python 3.12 and Node 22.13.1. The native test below was verified separately on Windows x64.

### Native Windows reference test

Use the existing LLVM-MinGW, VST3 SDK header root and jsoncons 1.5.0 include root. Set `$vstSdk` and `$jsoncons` to those include paths. Build the TypeScript SDK first.

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

The loader opens the built module and calls the common proposal interface. For every operation and file format, the comparison checks a successful edit, a stale revision before commit, a conflicting edit before Undo, a decline and an unavailable host feature. The Python host reopens the SQLite database after commit and Undo. The checker verifies the stored revision and confirms that an unrelated project is preserved. The JavaScript host uses file replacement.

## Verify the native Project Sync binding

After building the Windows fixture above, compile and run the synchronization test. It loads two component instances of the same module and checks the views after attach, commit, Undo and detach.

```powershell
clang++ -std=c++17 -O2 -static -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_project_sync_vst3.cpp -o artifacts/tools-vst3-profile/project-sync-abi.exe
& ./artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

After the build above, run the standalone OSTF case and then the audio-bearing OSTFP case with the Python comparison.

Set OSTF_TEST_INSTALLED_NPM and OSTF_TEST_INSTALLED_PYTHON to the same isolated installations used by the evidence host to run these comparisons against distribution packages. The writer and reopen workers inherit the same package selections.

```powershell
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
node examples/sdk/tools-editing/project-sync-saved.mjs artifacts/tools-vst3-profile/project-sync-abi.exe artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --ostfp python
```

Run `project-sync-saved.mjs` as shown in the specification to drive the VST3 comparison with saved OSTF or OSTFP data. In the audio-bearing case two Tool instances read the title and selected notes after reload. The second Tool then switches to sections and the host drops a queued notice from the old attachment. The title Tool keeps its subscription. [Commands and expected results](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

The native example uses one [reference notice router](../../../../../../sdk/cpp/tests/tools_project_sync_reference_host.hpp) per Tool. Stamp the notice when it is queued, then deliver it on the host's control path. The host owns source grants and explicitly detaches the Tool before releasing it. A third fixture Tool on a separate OSTFP helps verify that mixed notices cannot cross projects and that each Tool captures its latest revision once. [Lifecycle diagram](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

The audio-bearing run obtains identical scale proposals from one VST3 instance under retired, read-only and writable attachments at revision 1. The host rejects the first two by grant. A separate title edit advances the revision, so the pending writable proposal also fails. The host sends a fresh VST3 request from the current score and saves the new reply with the title intact. With a Python executable, both references process the same VST3 replies in separate SQLite files and compare all saved members and both byte-exact Undo checkpoints. [Proposal sequence](../../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

The pending revision-1 proposal still fails after the exact original bytes are restored. Redo restores the title-only checkpoint and then the title and scale checkpoint. Each Save produces exactly the bytes previously saved for that checkpoint.

The same command starts `project-sync-writer.mjs` in an independent process. It saves a new title while the session holds an unsaved Redo. Save and retry report a conflict and preserve both the new stored package and the local title and harmony views.

The session then explicitly discards the reviewed local revision and adopts the stored package and its storage token. A fresh VST3 request restores the scale while keeping the external title. Save after Undo restores the exact external ZIP.

The same run replays the JavaScript host's recorded views and notices through two native Tool instances. Supply Python to record its independent run, compare the notices and views at each recorded stage across SDKs and replay its views separately. The probe verifies each view and capture count.

The probe also delivers the scale-edit notice before the queued reload notice. Duplicate and delayed notices do not cause a second capture after the Tools refresh to the scale edit.

The probe pauses the harmony source at the reload revision while the title source advances. One replay lets harmony catch up without another notice. Another revokes the pending attachment and checks that retired notices are dropped before and after connecting the Tool to the sections view recorded from a new SDK subscription at the same revision. The newly attached Tool then reads the sections view at Undo.

The recovery run also holds a native scale proposal while replacing its edit grant with a read-only sections grant. Submitting it through either grant fails before an edit handler runs. A separate authorized request can save the same change.

After Undo restores the external checkpoint, the host attempts a change to an unknown read scope. The request fails and the original grant can still apply its pending native proposal. The sample checks one application, replay rejection and exact recovery after Undo.

The probe keeps the native attachments during the rejected switch and checks that the next edit and Undo each trigger one read of the authorized view.

### Handle delayed notifications and retry Undo

The probe also queues the edit notification until after Undo. The Tools request revision 14 once even when its scoped JSON matches revision 12 and ignore late edit notices.

If the source responds with revision 13, the Tools keep the request pending at revision 14. This holds for both the previous edit data and the restored bytes returned with the older revision.

The JavaScript and Python runs also deliver those replies directly to their SDK synchronization clients. Each client ignores a current reply from a different subscription and accepts its own current view once.

The host also holds an uncommitted VST3 proposal across Edit and Undo. Even after the original ZIP bytes return, that proposal is stale. A separate request against the current revision yields the same payload and can be applied and saved on the existing grant.

For the first attempt, the sample omits the sections view. The host keeps its existing views at revision 14 and emits no notice. Once the projector supplies all views, the same proposal commits once and can be saved and undone normally.

The probe verifies no captures on the failed projection and one capture per Tool on the successful retry and Undo. The two Saves add no captures.

The reference host also reads the subscribed views while the retry candidate is prepared. A second edit, Save, grant replacement and Undo are refused during the in-flight JavaScript handler or the reentrant Python handler. The first edit then commits normally.

The same sample omits the sections view on the first Undo and Redo attempts. Once the projector returns all views, each action can be retried, and saving restores the exact corresponding OSTFP.

The Windows probe checks that neither the failed transitions nor the Saves trigger reads. Successful retries at revisions 16 and 17, and the next Undo at revision 18, trigger one read for each active Tool.

### Open the saved velocity edit in a new process

The branch check attempts a new VST3 velocity edit after undoing the scale. An incomplete projection keeps the old scale Redo available. A fresh velocity edit from the same restored ZIP changes the note from 100 to 90, clears the previous Redo entry and saves with the WAV intact.

The probe replays the branch with title and selected-note subscriptions. It checks one capture per committed revision and no extra captures when the edit fails, old Redo is rejected or the project is saved.

Before the editor undoes the velocity change, `project-sync-reopen.mjs` opens the checkpoint in a separate Node process. It reports the note and title under fresh subscriptions, checks the bound WAV, and refuses the original session's notices and read requests. The reader leaves SQLite at the saved revision.

With Python supplied, its independent reader opens the JavaScript save and the Node reader opens the Python save. The test checks the same views, identities and old-grant rejection both ways.

The Windows probe attaches the two tools to the returned title and note views, then delivers old notices on both sides of the first new capture. Each new attachment reads once, at revision 1.

Both reopened hosts then edit the title locally and report the updated views at revision 2. The Tools read each view once. The note stays at velocity 90, the WAV matches and SQLite retains the earlier saved checkpoint.

The references also run the reopened host with a conditional writer. The original host then attempts to save its Undo against an older storage revision. The write fails, and another process reads the title, note and WAV from the reopened host's saved package.

After reviewing and discarding that local Undo, the original host adopts the winning checkpoint and its storage revision. Existing title and note subscriptions receive revision 25, and a subsequent title edit saves as revision 26.

The VST3 probe checks that a rejected Save and rejected reload leave the current title and note views intact. The confirmed reload and later title edit each cause one capture per Tool.

### Recover a lost Save response by operation ID

The reopened process also records its conditional Save with an operation ID. After a later title is saved, a reader recovers the earlier receipt without writing. A query pairing the earlier operation ID with the latest package fails the identity check.

The test prepares the proposed identity before saving and interrupts the response after the commit. The host recovers the result with a read-only receipt lookup, then resumes from the saved OSTFP.

The example also interrupts before the SQLite write. The lookup finds no receipt and the stored revision and bytes stay the same. An explicit retry commits the prepared package once.

On a separate checkpoint, another writer saves the exact same OSTFP with a different operation ID. Check that only its receipt exists. The interrupted operation still has no receipt, and retrying it against the previous revision leaves the winning revision and ZIP intact.

### Verify SQLite save and read isolation

The Windows OSTFP command with a Python executable also checks the commit boundary for Node and Python writers. An open read transaction prevents the writer from acquiring the SQLite lock it needs to commit. Releasing the reader lets a fresh read see the updated OSTFP and receipt. Holding the transaction until the writer times out preserves the previous OSTFP and leaves no new receipt. The example runs both cases automatically with the default rollback journal.

In a separate SQLite database configured for WAL mode, each writer commits while an existing read transaction stays open. A fresh SDK connection reads the exact updated OSTFP and its receipt immediately after Save. The existing transaction still sees the previous file and no new receipt, and sees the new revision after starting a fresh read.

The WAL example also installs an isolated test trigger that aborts the receipt insertion on the first Save. Both readers observe the original OSTFP and no new receipt. The example drops the trigger and retries the same Save, verifying one revision advance and a matching receipt.

With the original read still open, the example saves a second title under a new operation ID. A fresh connection recovers both receipts independently and reads the second package as the current OSTFP. It rejects checks that swap the package identities between receipts.

On a separate WAL checkpoint, each reopened host saves a title edit, saves its Undo as a third operation and saves Redo as a fourth. The first Save and Undo share exact OSTFP bytes, as do the second Save and Redo. The example checks all four receipts and confirms that writes against the corresponding older revisions conflict after Undo and after Redo.

The command uses the rebuilt probe's `--wal-sync` mode to replay the seven WAL stages recorded from each SDK. It checks the title and note views in two VST3 instances and expects one capture at attach, edit, Undo and Redo. Each intervening Save keeps the capture count unchanged.

### Refresh WAL views after delayed notifications

The same mode also runs a second replay that holds the Undo notification until after the Tools read Redo. Check that each Tool keeps the previously read view while waiting, captures revision 4 only once, and retains that view when the delayed Undo and duplicate Redo arrive.

A third replay keeps the note source at Undo revision 3 while the title Tool reads Redo revision 4. The probe checks two pending note reads and a third attempt that receives the expected note bytes labeled with the old revision. Only the correctly labeled reply completes the pending read. The probe sends no new notice.

Another replay uses the pitch-only view recorded after replacing the SDK note subscription. The probe attaches that source while the full-note read is still pending. It checks that the queued notice is discarded and the retired source receives no further requests, even after it catches up. The title view stays at revision 4.

The same replay applies a later title edit through its existing grant and saves it. Both active Tools refresh once at revision 5. The pitch Tool still sees only pitch, and Save leaves both capture counts unchanged.

### Apply an edit after changing Project Sync grants

Before that edit, both hosts send the same proposal ID and payload through the retired note subscription and the pitch-only read subscription. Check that both refusals leave the edit handler uncalled, revision 4 and its receipt intact, and the Tool capture counts unchanged. The existing title subscription applies that proposal successfully.

After the valid Save, the reference retries the applied proposal using the current project revision and authorized title grant. Both SDKs return `SDK.IDEMPOTENCY_CONFLICT`. The saved receipt and OSTFP stay intact, and the Windows replay captures no additional view.

Send a different title with a fresh proposal ID after that refusal. The reference verifies the new saved OSTFP and both title-edit receipts. Both live Tools capture once at project revision 6, and Save causes no extra read.

Each SDK then reopens the other SDK's WAL checkpoint in an independent process. The new title and pitch-only subscriptions start at project revision 1 while the saved ZIP and both recent receipts keep their respective storage revisions. Replaying the retired revision-6 notices before and after the initial VST3 capture does not trigger another read.

The reopened process submits the same title proposal twice at project revision 1, first with the retired grant and then with its new grant. The first request is refused without an edit or a new receipt. The new grant applies the edit at revision 2 and saves against the reopened storage revision. Both native Tools refresh once on the edit and do not read again on Save.

A separate writer then saves a different title from the same checkpoint. The reopened host's stale Save leaves its local edit in memory and the winning OSTFP in storage. A normal reload is refused with unsaved edits present. After explicit discard and reload, both Tools read the new revision once and the pitch-only view stays within its authorized scope.

After reloading the winning OSTFP, a fresh title edit saves against that checkpoint's storage revision. The example compares the original WAV bytes and verifies the competing and resumed receipts. The Tools read once on the edit and keep their views on Save.

### Recover a WAL save after rollback and retry

The first resumed Save trips a fixture trigger during receipt insertion. The probe checks that the working edit stays visible, the saved checkpoint stays intact and there is no receipt for that attempt. After dropping the trigger, retrying the same Save advances the storage revision once.

An alternate replay uses `--wal-sync-retry-conflict`. An independent process saves different OSTFP bytes after the receipt rollback but before the retry. Both SDK hosts report a stale Save, preserve the other writer's stored OSTFP and receipt, and keep the local edit visible without another capture.

The alternate replay continues through an explicit discard and reload and a new title edit. It verifies that the new Save uses the intervening checkpoint's storage revision, while the failed retry still has no receipt.

Saving Undo then restores the intervening ZIP exactly. Look up the original and Undo receipts separately using their operation IDs and expected revisions. A write against the original storage revision conflicts even though the current package has the same bytes.

Saving Redo then restores the edited ZIP exactly. The example checks the intervening, edit, Undo and Redo receipts individually, and verifies that a write based on the earlier matching edit revision fails.

### Reopen the saved velocity edit

A separate note editor changes the selected note's velocity after Redo. Both SDK hosts check the new value in the editor's view, while the pitch-only Tool still reads only the same pitch. The example compares the two saved ZIPs, checks the bound WAV byte for byte, and looks up the new Save receipt using the saved Redo revision.

The example first tries the same proposal through the pitch-only subscription and checks that the editor handler is never called. The host keeps the saved Redo and sends no new notice. The authorized editor then applies the same payload with the same proposal ID.

The other SDK reopens the final checkpoint in a separate process and reads each fresh scope at revision 1. The previous session's IDs and notices are rejected. The reader checks the saved velocity, unchanged pitch and WAV, and both the Redo and velocity Save receipts.

The Windows VST3 replay consumes the reopened note and pitch-only views recorded by that reader. The two instances read revision 1 once and reject queued revision-10 notices from their previous attachments.

The probe withholds the first note snapshot for two read attempts. The pitch-only Tool reads on the first attempt and keeps that view, while the note Tool captures once after the snapshot becomes available without another notification.

The reopened process edits the title and saves against the velocity checkpoint. Both fresh VST3 instances read revision 2 once. The example compares the new ZIP with the expected result and checks the new Save receipt and the prior velocity receipt.

The same process saves Undo and restores the exact velocity checkpoint. Both VST3 instances read revision 3 once and keep their views through Save. The example checks the original velocity, title edit and Undo receipts independently.

The same process saves Redo. Both instances read revision 4 once, while Save produces no further capture. The example compares the exact title ZIP, checks the Redo receipt and confirms that a write based on the earlier matching title revision conflicts.

The actual VST3 component then proposes velocity 65 for the note at velocity 75. Both SDK hosts reject that native proposal through pitch-only access, accept it once through the note grant and save identical OSTFP bytes with the original WAV. The attached component returns the same proposal during native replay, and both views advance once to revision 5.

### Resolve concurrent saves using the same operation ID

The same command starts two prepared save processes from one gate. With an identical operation ID, base revision and proposed OSTFP, both get the same saved revision from a single write. The example then sends different valid OSTFP bytes under that ID from each runtime and verifies `SDK.IDEMPOTENCY_CONFLICT`, exact saved bytes and the original receipt.

With a fresh checkpoint and shared operation ID, the command starts both processes with different OSTFPs. It checks that exactly one save succeeds. The stored ZIP and receipt correspond to the successful request, and the losing bytes are refused during receipt lookup.

## Run a third-party host adapter

Use the Windows build above. Implement a command that receives exactly three trailing arguments after any adapter options: the working project file, the case JSON, and an output directory. The directory is new for each case. Operate on the supplied projects only.

```powershell
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

Add `--adapter-arg VALUE` for each argument that must precede the three test paths. Read `operation`, `target`, `noteIds`, `startTick`, `endTick`, `mode` and `native` from the case JSON. The two paths in `native` identify the supplied loader and module. Use the module in the DAW's own transport to verify integration. The loader is available for comparison.

| Case | Action and expected observation |
|---|---|
| `commit` | Confirm the proposal, use the DAW's Save and reopen, then invoke one Undo. Return `committed-and-undone`. |
| `stale` | Publish the valid competing project at `concurrent` after preparing the candidate. Reject the original candidate and return `stale`. |
| `undo-conflict` | Save and reopen the tool edit, publish the competing project from `concurrentUndo`, then try Undo. Keep the newer project and return `undo-stale`. |
| `decline` | Use the supplied selection and record the request. The module declines the proposal. Return `declined`. |
| `unavailable` | Omit the required host capability and verify that the tool operation is not offered as applicable. Return `unavailable` without contacting the proposal interface. |

Write the actual request to `request.json` when sent and the received proposal to `proposal.json` when available. For the two cases that save an edit, write the real saved project as `saved.ostf` or `saved.ostfp` and extract the Score after reopen as `reopened.ostf`. Export the final project state back to the working file. The checker compares musical content, package bindings and unrelated members. It accepts a different unique ID for the second stroke of a split.

Print one JSON object to standard output with the observed result and the number of tool edit entries on the host Undo stack before the attempt, after the attempt and after Undo. Count only Tool transactions for the tested project. A successful commit followed by Undo has this shape.

```json
{"status":"committed-and-undone","undoDepth":[0,1,0]}
```

The checker writes the evidence report only after every case passes. The report identifies the checker, adapter executable and VST3 binary by SHA-256 and records the supplied host build, inputs and observed results. This is an integration smoke test. Preserve the DAW-side records for an independent claim.

Add `--artifacts` with a new directory to retain both project inputs, the exact requests and proposals, the saved and reopened Scores, and the final working exports. The retained paths contain the fixture case names. Keep the report and directory together. The checker retains only the files it uses and limits each retained file to 4 MiB. Offline verification also applies that limit to expanded archives. The live native Python reference checks its SQLite row directly.

```powershell
python examples/sdk/tools-editing/check.py --verify-evidence artifacts/daw-tools-evidence.json --artifacts artifacts/daw-tools-artifacts
```

Offline verification checks fingerprints against the report, compares the two hosts' recorded JSON by value and checks the saved project and reopened Score against the expected edit. It checks the available final exports and the reported adapter Undo counts. For evidence of a third-party DAW run, retain the DAW's own transaction records with the export directory.

Both live and offline checks derive the request from the original Score and the case selection. They compare the proposal with the expected output for that case, including the intentionally invalid proposals. The comparison preserves array order and rejects duplicate JSON keys.

### Check a preview that is cancelled before Apply

Add `--require-preview` to a live run to include one preview-only case per operation and file format. For `mode: "preview"`, prepare the proposal with the DAW's preview path, export the candidate as `preview.ostf` or `preview.ostfp`, and capture the persisted working project during preview as `preview-working.ostf` or `preview-working.ostfp`. Cancel the preview and return `previewed`. Report the Tool Undo depth before the preview, during it and after cancellation. The three counts must match. The final working export and the during-preview snapshot must match the original bytes. The candidate must contain the expected edit.

```powershell
python examples/sdk/tools-editing/check.py --require-preview --evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
python examples/sdk/tools-editing/check.py --require-preview --verify-evidence artifacts/preview-evidence.json --artifacts artifacts/preview-artifacts
```

The flag also works with the external adapter command above. Omit it for adapters that implement the original case matrix. Offline verification uses the recorded Undo counts and the exported snapshots. Preserve the host's own preview and persistence records when documenting a DAW run.

### Check Apply from an observed preview

Add `--require-preview-apply` to include one Apply case per operation and file format. In `mode: "preview-apply"`, export the same preview files as in the cancellation case. Record `previewUndoDepth` at that point, then Apply, Save, reopen and Undo through the host. Return `committed-and-undone` with the usual three `undoDepth` observations. The preview must leave the working project and Undo depth unchanged. The saved and reopened Score must contain the previewed musical edit. The adapter may allocate the second stroke's unique ID at Apply. The reference hosts save the exact candidate bytes.

```powershell
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
python examples/sdk/tools-editing/check.py --require-preview --require-preview-apply --verify-evidence artifacts/preview-apply-evidence.json --artifacts artifacts/preview-apply-artifacts
```

SDK distribution CI runs this portable Editing Profile suite on Linux and macOS. Each runner uploads its report and exports. A separate Linux job verifies both downloads against the checked-out checker without launching either host.

### Run an external adapter over standard I/O

Omit `--vst3` to use the standard-I/O fixture with an external adapter. The case JSON supplies `stdioTool`, the path to the fixture's JavaScript entry point. Invoke it with Node.js and `describe` for capability discovery. For a proposal, pass the case mode as the argument and send the exact common request on standard input. An empty reply is a decline. Use the same candidate, saved-project and Undo observations as the other adapter cases. The portable matrix adds invalid, conflicting and no-op proposals.

```bash
python3 examples/sdk/tools-editing/check.py --host-adapter "$(command -v python3)" \
  --adapter-arg examples/sdk/tools-editing/host.py --host-build "Python SDK reference adapter (fixture)" \
  --require-preview --require-preview-apply --evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
python3 examples/sdk/tools-editing/check.py --require-preview --require-preview-apply \
  --verify-evidence artifacts/stdio-adapter.json --artifacts artifacts/stdio-adapter
```

Use `--require-undo-conflict` on the live and offline standard-I/O commands to include stale Undo checks. The host receives the competing project at `concurrentUndo` after it saves and reopens the Tool edit. Attempt Undo against that older edit and export the resulting working project. The checker expects `undo-stale`, the newer project, and one retained Tool Undo entry. VST3 runs already include this case. Linux, Windows and macOS CI enable it for standard I/O.

Pass `--adapter-arg=--sqlite` with the Python reference adapter to use SQLite for the working project. The adapter reads the preview snapshot from the store, then reopens the database for each write, Save, reopen and Undo check. Apply and Undo both compare the expected storage revision before replacing bytes. The adapter exports the final checkpoint to the working file for comparison by the harness. Linux, Windows and macOS CI use this setup for the standard-I/O cases.

Use `--require-sqlite-checkpoint` with that reference adapter and `--artifacts` to retain its closed `host.sqlite` files. Pass the same flag to offline verification. The checker matches the stored revision and exact project bytes to the expected result and confirms the second project's row is unchanged. Each of the three runners replays the retained files before uploading them. A separate Linux job then rechecks all three downloads.

Pass the full Git commit SHA with --source-commit for a new report or to verify one. Replay checks the reported commit and the checker digest and, for standard I/O, the JavaScript fixture digest. Earlier evidence without a recorded commit can still be checked by omitting this option.

For a scripted host, pass its entry file with --adapter-script and the interpreter with --host-adapter. The script is the interpreter’s first argument and any adapter arguments follow it. The report hashes both files. To compare the script on replay, pass --adapter-script again. Omit it when replaying older evidence that has no script digest.

Add --require-capability-refusal to the live and offline standard-I/O commands to check two incompatible Tools. One lacks a shared revision. The other declares the requested operation for the wrong target. Both hosts must stop before sending an edit request and preserve the original project bytes and Undo depth for standalone Core and OSTFP.

Run the same standard-I/O cases with the Python Tool by adding --stdio-tool python. In this fixture, stdioToolCommand is the locally configured interpreter and script supplied by the checker. Hosts append describe or the case mode and use the same JSON request and proposal contracts. Existing JavaScript cases continue to use stdioTool. Offline replay can require the Python Tool kind and check its digest.

To check a local Tool script with the reference hosts, supply its interpreter and the script explicitly. The Tool receives describe or the scenario name as its first script argument. It must implement the fixture operations and return the requested musical edit on standard output. The report records the script and interpreter hashes. On replay the script can be verified without launching either host or Tool.

```sh
python examples/sdk/tools-editing/check.py --tool-interpreter INTERPRETER --tool-script TOOL --source-commit SOURCE_COMMIT --evidence artifacts/external-tool.json --artifacts artifacts/external-tool
python examples/sdk/tools-editing/check.py --tool-script TOOL --source-commit SOURCE_COMMIT --verify-evidence artifacts/external-tool.json --artifacts artifacts/external-tool
```

To compare two retained standard-I/O captures, put each report.json and its exports directory in the same folder. The comparer verifies each capture and then compares requests, proposals, Score contents and Undo observations without launching a host or Tool. JSON member order and the spelling of a fresh note ID allocated by a split are allowed to differ. The captures must cover the same test cases.

```sh
python examples/sdk/tools-editing/compare_stdio_evidence.py FIRST_CAPTURE SECOND_CAPTURE
```

Add --require-descriptor-rejection to verify that both hosts reject an invalid capability descriptor before sending an edit request. The fixture supplies a string where the revisions array belongs. A passing case reports SDK.INVALID_STRUCTURE, preserves the project bytes and Undo depth, and produces no request, proposal, preview or saved project.

Use --require-description-evidence with --artifacts to retain the exact describe reply from each host run in description.json. Replay checks the file digest and decides whether the recorded revision, operation target and required host features allow the edit. Rejected cases also retain the reply, including the structurally invalid descriptor.

The offline preflight example reads existing host and Tool capability JSON. It evaluates the selected operation at Editing Profile revision 1, even if both descriptions also advertise revision 2. Pass a captured describe reply with --runtime-description to compare advertised and runtime eligibility. The command opens only the specified JSON files. The prelaunch result is advisory and the runtime agreement determines whether the host may request the operation.

```sh
python examples/sdk/tools-editing/preflight_editing_profile.py examples/sdk/tools-editing/preflight-host.json examples/sdk/tools-editing/preflight-tool.json --operation edit-note-velocity --target note-selection --host-feature edit-transaction
```

Use --require-advertised-recheck to retain an eligible prelaunch offer and the live describe reply in the unsupported-revision cases. The fixture initially offers the note velocity edit at revision 1. Its live Tool exposes revision 2 only. Both hosts must withhold the edit request and preserve the file and Undo. The evidence keeps advertised-description.json and description.json side by side.

Use --check-runtime-subset with --runtime-description to evaluate the proposed narrowing rule. The report lists added revisions, added operation-target pairs and removed host requirements. Duplicate pairs are rejected. The requestEligible value requires a compatible subset and a live agreement for the selected operation. A Tool can legitimately withdraw revision 1, which leaves a compatible subset but prevents an Editing Profile request.

Add --require-advertised-expansion to test the proposed rule against both reference hosts. The live fixture still offers the declared velocity edit but adds an undeclared scale edit. The hosts return capability-mismatch before requesting a proposal and preserve the project and Undo. A control run removes a revision while retaining revision 1 and confirms that a velocity edit can still be applied and undone.

The reference hosts read at most 65,537 bytes from an advertised capability file. They reject a missing required field, a declaration larger than 64 KiB or a duplicate operation and target before starting the Tool. Run test_advertised_host_gate.py after building the TypeScript SDK to verify this with both hosts and both project formats. An instrumented Tool records any invocation, even a capability query.

A valid prelaunch offer must still match the selected operation and target at revision 1 and require only available host features. An incompatible offer returns prelaunch-unavailable and retains the advertised bytes without starting the Tool. The host checks runtime compatibility again before requesting a proposal.

The same test probes three live offers after a valid prelaunch match. Removing a required host feature or adding an unadvertised revision returns capability-mismatch. Adding a requirement the host cannot meet returns unavailable. Both hosts retain both capability records and send only describe in all three cases.

### Plan search roots for the discovery draft

[OSTF Tools discovery and installation draft](../../../docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md)

The offline example takes folder paths resolved by the host and reports the proposed order, starting with the user root, followed by user-registered roots and system roots. The example compares path names without accessing the filesystem. Actual directory discovery and deduplication of aliases such as symbolic links belong to the scan.

```sh
python examples/sdk/tools-editing/plan_discovery_roots.py linux --home /home/demo --additional /work/tools
```

For Windows, supply LocalAppData and ProgramData resolved by the host. For macOS, supply the user home directory. The test test_plan_discovery_roots.py uses synthetic inputs for all three systems.

### Scan temporary roots for draft Tool descriptors

The schema describes the ostf-tool.json structure for a targeted scan. A host also checks the original JSON bytes, the Tool ID and version against the directory names, uniqueness of operation and entry point keys, and the location of the selected executable. The sample lists package-relative paths for Windows and Linux. [Draft descriptor schema](../../../../../../examples/sdk/tools-editing/ostf-tool.schema.json) · [Sample descriptor](../../../../../../examples/sdk/tools-editing/ostf-tool.example.json)

Run python examples/sdk/tools-editing/scan_discovery_layout.py ROOT with one or more absolute roots in priority order. The example lists descriptors at toolId/version/ostf-tool.json and checks the manifest version, tool ID and package version. It reports unreadable roots and malformed descriptors while continuing the scan. The result is an inventory for review. Capability matching, selection between versions and launch stay in separate steps.

Run python examples/sdk/tools-editing/test_scan_discovery_layout.py -v to exercise discovery with temporary folders. The symbolic-link case requires the OS to permit creating test links.

Add --platform windows --arch x86_64 to inspect a descriptor's capabilities and entry point for framed-json-stdio-v1. A descriptor with no matching entry stays in the inventory with a null entry point. A matching entry must name a local regular file inside its package. The scan reads descriptor data and file metadata, so it can verify the path without opening the executable.

### Resolve a saved Tool reference

The saved reference schema covers the Tool and instance IDs, Editing Profile revision, required operations and optional settings. Choose an exact version or an inclusive minimum with an exclusive maximum. The host checks that the range is ordered and that an installed package satisfies it. Store the selected local path and launch approval in the host's settings. [Draft reference schema](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.schema.json) · [Sample reference](../../../../../../examples/sdk/tools-editing/ostf-tool-reference.example.json)

The draft example compares the saved Tool ID, version constraint, settings schema and required operations with the static inventory. Among eligible packages it prefers the first search root, then the highest eligible version there. It reports a conflict when packages have the selected version precedence and their identity has not been established. The check leaves the reference and settings file untouched even when a package is unavailable.

```sh
python examples/sdk/tools-editing/select_discovered_tool.py REFERENCE_JSON examples/sdk/tools-editing/preflight-host.json ROOT --platform windows --arch x86_64 --host-feature edit-transaction
```

The selector reports host-feature-unavailable when adding edit-transaction alone would make an installed package eligible. It returns no candidate to launch. A missing package or incompatible version still returns unavailable. The Python initialization guard also refuses to send a frame if the caller passes a candidate with insufficient host capabilities.

If the best compatible version appears in multiple roots, automatic selection uses the preferred root when the complete version string and bounded package fingerprint match. Different contents, different build strings of equal precedence or unverified bytes leave a conflict for the host to resolve. Local launch approval is still checked after selection.

### Check a local approval before starting the Tool

Run python examples/sdk/tools-editing/test_discovered_tool_approval.py -v. The prototype binds local approval to the selected Tool ID, package version, entry point and a bounded inventory of relative file paths and SHA-256 digests. A changed descriptor requires a new scan. Changed executable, library or default settings bytes require renewed approval. The two-host fixture checks this identity before starting each Tool process.

The project reference remains portable, and the host supplies approval separately. Publisher authentication and operating-system controls on changes during launch remain draft decisions.

Both reference hosts use the same startup resolver to recheck the saved version constraint and approved package bytes before launch. The Python host calls the resolver directly. The JavaScript host invokes it with the local Python interpreter used for the test fixture. The framed test verifies that a changed descriptor needs a fresh scan, changed executable bytes need approval, and a version outside the saved constraint is refused.

Use the draft startup diagnostic to choose the host action. Host-feature-unavailable means the host cannot commit edits. Reference-incompatible means the candidate no longer satisfies the saved reference. Rescan-required means the descriptor changed. Approval-required means the candidate needs local approval. Package-unavailable means the current package could not be verified. A local approval records inspected bytes. Publisher identity and operating-system protection against changes between verification and launch are separate decisions.

Run python examples/sdk/tools-editing/check_draft_startup_adapter.py with --host-adapter, --host-build and --evidence to compare an external command with the reference host. The adapter receives the working project, case JSON and output directory as its final three arguments. The case supplies a selected Tool, saved reference and local approval. Each refusal returns connection-failed, a startup diagnostic and undoDepth. The checker compares five refusals on both standalone Core and OSTFP and writes the report after all cases pass. A reference adapter run identifies the fixture and provides a check of the harness. Use the DAW's own records as evidence of its internal behavior.

The same adapter check runs a successful preview-apply case for each file format. The Tool uses the saved velocity setting to propose the edit. Return committed-and-undone and include the Undo depth during preview. Write the request, proposal, preview, unchanged project during preview, saved project and reopened Score to the case output directory. The checker validates these outputs and verifies that Undo restored the original project bytes.

To reproduce the two-language comparison, supply your Python executable as --host-adapter and examples/sdk/tools-editing/host-framed-adapter.py as --adapter-script. The Python adapter runs the Python framed connection and the existing Python Editing Profile host. The checker compares its results with the JavaScript reference host.

The one-proposal reference adapters send `shutdown` when the Tool declares `result.shutdownAcknowledgement: true` during initialization. The Tool must acknowledge with the same request ID and `status: "ok"`. Omission or `false` uses end of input for older Tools. The adapters close Tool input and require a clean exit before handing the proposal to Preview or Apply. A missing or rejected acknowledgement, an unexpected response ID, an incomplete proposal or a nonzero exit produces `connection-failed`. The shutdown exchange and child exit share a two-second deadline. The project bytes, existing SQLite checkpoint and Undo depth stay unchanged on failure.

`--require-shutdown` captures and verifies Tool-side shutdown exchanges for Core and OSTFP. With a matching acknowledgement, the checker verifies Preview, Apply, reopen and Undo. With a wrong response ID or an explicit rejection, it checks the original project bytes, zero Undo depth and the absence of preview or saved edits. When SQLite checks are enabled, it also verifies the original checkpoint and the unrelated project. The retained trace records the request received and the response prepared by the Tool. The DAW's own transaction log is the evidence for when it applied the edit.

During offline replay, require the recorded capture system with `--require-capture-platform Windows`, `--require-capture-platform Linux` or `--require-capture-platform Darwin`. The verifier can run on a different system from the capture. Reports captured before the platform field was added still replay without this option.

Add --artifacts with a new directory to retain the project inputs, host observations, Tool launch markers and case outputs alongside --evidence. To check them without launching a host or Tool, pass the same directory with --artifacts and the report with --verify-evidence. The checker revalidates startup diagnostics, request and proposal contents, preview and saved projects, reopened Scores and exact Undo. Undo counts still come from the host observations.

To exercise the Python reference adapter with a host-local SQLite project store, pass --adapter-arg=--sqlite and --require-sqlite-checkpoint. The test checks that the exported file matches the database after Undo and that an unrelated project in the same database stays intact. Use --require-sqlite-checkpoint with --verify-evidence to require the same check during offline verification.

Add --require-conflicts to test a competing save before Apply and before Undo. The case JSON supplies the competing project at concurrent or concurrentUndo. Return stale when Apply conflicts and undo-stale when Undo conflicts. The final project export must match the competing project and the failed Undo keeps the existing Undo entry. The offline checker also checks the retained competing input and final export.

Add --require-restart with --require-conflicts to start a new host process after each conflict. The new process uses the same saved Tool reference and local approval. With --require-sqlite-checkpoint, the adapter reopens the existing database supplied at reopenSqlite and checks that it matches the newer project export. The checker compares the database before and after restart and verifies that the revision advances through the new Apply and Undo while preserving the newer project bytes.

### Verify a DAW integration against a recorded source revision

Keep the DAW scan, Tool connection and project transaction separate. The scan returns descriptor inventory and diagnostics. The connection starts after the user chooses a compatible package and the host confirms local approval. The transaction uses the DAW's own project revision, Save and Undo.

```mermaid
flowchart LR
    A[ostf-tool.json] --> B[toolId / version]
    B --> C[local approval]
    C --> D[initialize]
    D --> E[Editing Profile proposal]
    E --> F[Preview]
    F --> G[Apply / Save / Reopen]
    G --> H[Undo]
```

When starting a new integration, run the same test in three stages.

1. Use the DAW's scanner to record ordered roots, discovery diagnostics and the chosen Tool ID and version. Check missing and conflicting candidates and retry an explicit choice after approval.
2. Record the actual runtime capability agreement and both the request and proposal. Keep the project reference and settings portable across reopen. Keep the chosen path and approval in the host's local settings.
3. Exercise preview, Apply, reopen and Undo against the DAW's project model. On a competing Save, preserve the newer project through both a stale Apply and a stale Undo. Keep the host's revision and transaction records with its exports.

### Reproduce the reference reports

Run from the repository root after building the TypeScript SDK. This command creates a fresh report directory on each run and uses the Python reference adapter for comparison with the JavaScript reference host.

```powershell
$repoCommit = (git rev-parse HEAD).Trim()
$python = (Get-Command python).Source
$run = Join-Path 'artifacts' ('ostf-tools-handoff-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $run | Out-Null
$report = Join-Path $run 'report.json'
$exports = Join-Path $run 'exports'
$harness = 'examples/sdk/tools-editing/check_draft_startup_adapter.py'
$checks = @('--require-sqlite-checkpoint', '--require-conflicts', '--require-restart',
  '--require-discovery', '--require-discovery-refusals', '--require-explicit-choice',
  '--require-renewed-approval', '--require-identical-copies', '--require-initialize-trace')
& $python $harness --host-adapter $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py `
  --host-build 'Python SQLite reference adapter (fixture)' --adapter-arg=--sqlite `
  --source-commit $repoCommit --evidence $report --artifacts $exports @checks
if ($LASTEXITCODE) { throw 'Reference adapter run failed' }
& $python $harness --source-commit $repoCommit --verify-evidence $report --artifacts $exports `
  --verify-adapter-executable $python --adapter-script examples/sdk/tools-editing/host-framed-adapter.py @checks
if ($LASTEXITCODE) { throw 'Reference evidence verification failed' }
```

Use a clean checkout of the recorded commit to replay on another machine. For an independent DAW report, substitute the DAW adapter command and actual build name. Apply the optional SQLite check only if the adapter exposes the reference checkpoint schema. Preserve the adapter fingerprint, DAW build and host logs together with report.json and exports.

With `--require-initialize-trace`, the fixture retains the initialize request and response for the top-level editing cases. Replay checks the request ID, host offer, Tool identity, negotiated operation, settings schema and trace digest. Earlier reports can be replayed without this requirement.

Pass `--verify-adapter-executable` or `--adapter-script` during offline replay to compare the corresponding local file with the SHA-256 recorded in the report. The check reads the file without launching it. The adapter executable and script are hashed byte for byte before and after the live cases. For offline replay on a different platform, these flags require a copy of the original files. Leave the flags out to check the retained results without comparing local adapter files.

To use isolated installations for both reference hosts, set `OSTF_TEST_INSTALLED_NPM` to the installed npm package directory and `OSTF_TEST_INSTALLED_PYTHON` to the wheel's installation directory. Keep these paths in the environment for capture and replay. The reference hosts fail if a requested installation is missing.

The report records each reference SDK's load mode. For an installed SDK it also records the package name, version and SHA-256 of the installed file inventory and contents. The npm fingerprint covers `package.json` and `dist/`. The Python fingerprint covers `ostf_sdk/` without bytecode caches. Use `--verify-reference-packages` with the capture environment to compare this identity during offline verification. Omit the flag to replay older reports.

Pass the full checkout commit with --source-commit when recording and verifying the report. The report includes fingerprints of the checker, framed reference host, startup resolver and Tool fixture. Fingerprints normalize CRLF to LF in these source files. CI sets the commit from the checkout and puts the report and retained artifacts in the Editing Profile artifact.

Add --require-discovery to pass ordered search roots and a saved Tool reference without a preselected candidate to the adapter. Report the selected Tool ID, version, root rank and candidate count in discoverySelection. The checker expects the highest compatible version in the first eligible root and checks the subsequent launch, edit, Save, reopen and Undo.

Add --require-discovery-refusals to check a missing Tool and two compatible builds with equal precedence. These cases exercise the adapter's own scan. Return unavailable or conflict in the diagnostic and report the saved instance ID, outcome and candidate count in discoveryResolution. The checker verifies that the saved reference and project remain intact and that the adapter records no Tool launch, output or Undo entry.

Add --require-explicit-choice with --require-discovery-refusals to resolve a conflict by selecting a reviewed package in the host. The local preferredDescriptor must identify a currently eligible candidate. The host checks local approval before launching it. An incompatible or missing preferred candidate returns selection-unavailable. The project keeps its original saved Tool reference.

Add --require-renewed-approval with --require-explicit-choice to change the selected executable after approval. The old approval must yield approval-required without launching the Tool or changing the project. The next attempt uses approval for the changed package and must complete the edit and Undo with the same saved reference.

For an independent DAW run, exercise the DAW's actual descriptor scan, approval and process launch, verify its live capability agreement, then use the DAW's own preview, Save, reopen and Undo. Retain the DAW's build identity and transaction log with the report. The command fixture checks the reported selection and exported results. Platform installers and publisher identity require separate evidence.

Pass --daw-executable and --daw-log together to bind the DAW executable and transaction log to the startup report. Use the executable for the DAW itself and point the adapter at a log that it flushes before the capture ends. The checker compares the executable before and after the cases and requires a new or changed nonempty log. For offline replay, pass the same two options with the retained files. The fingerprints identify the supplied files. Verify the DAW actions against the transaction log and exported results.

Add --require-identical-copies to compare two identical installations against a pair where only the lower-ranked package has changed. The identical pair must select the preferred root and complete the edit. The changed pair must report conflict and leave the project, saved reference and Undo untouched.

### Stage and publish a Tool in a discovery root

Run python examples/sdk/tools-editing/test_publish_staged_tool.py -v. The draft installer validates a package in a staging directory and checks its reviewed identity again before renaming it to the version directory in the same Tool folder. Scans skip staged packages. Cooperating installers use a publication lock. The tests cover changed content, an occupied version path, a busy lock and stages from another root. Native installer integration and durability after power loss remain open.

After an interrupted install, call `inspect_publication` with the original root, Tool ID, version, stage path, target and reviewed package identity. `ready-to-publish` identifies a matching stage and `published` a matching installed copy. `conflict` means both paths exist or the remaining package has changed. `missing` means both paths are absent. `publication-busy` indicates a live lock or a legacy marker. Inspection moves no package files and reports filesystem and validation errors to the caller.

Cooperating installers keep a guard file at a stable path and hold an operating-system lock on it during each operation. When a process exits, the next installer can inspect the stage or installed copy without removing the guard. A subprocess test exits on both sides of the version rename and checks the reviewed identity. Another process is refused while the lock is held. Upgrade all installer processes before sharing a writable root. The new installer refuses a root with a legacy marker for the Tool, and installers that use the legacy protocol must be stopped before the switch.

The same fixture tests retirement of a reviewed, installed version. The installer uses the publication lock, checks the package identity again, and moves it under a hidden retirement directory in the same Tool folder. Discovery stops offering that version while its files remain available for later cleanup. An exact reference becomes unavailable, and a compatible range can select a remaining version. If the move fails, the installed version stays visible and the reference remains available for a later retry.

The reference installer can restore a retained version to its original discovery root when its package identity still matches the reviewed bytes. It uses the publication lock and requires the version path to be free. An exact saved reference resolves again, and the same local approval matches the restored package. The test also checks modified package contents, a busy lock, an occupied version path and a restore attempt from another root. The framed stdio tests use the restored Tool to apply and undo an edit in both standalone Core and OSTFP.

### Initialize a Tool over draft framed stdio

Build the TypeScript SDK before running the two-host test.

Run python examples/sdk/tools-editing/test_draft_stdio.py -v. The host test resolves a saved reference, then explicitly starts an independent Python Tool fixture from a temporary package. It checks the initialization response ID, transport version, selected identity, runtime capabilities and settings schemas. The fixture sends its header and body in multiple writes. The test also covers invalid frames and a time limit.

After initialization, the host embeds the exact SDK request bytes and the saved settings in a velocity proposal request. The existing Editing Profile host verifies preview cancellation, Apply, reopen and Undo for standalone Core and OSTFP. A decline or a response with the wrong ID preserves the project and Undo history.

The fixture first copies the distribution into a staging directory and checks that discovery returns no candidates. It reviews and publishes the package, then resolves the saved reference and verifies that the selected bytes match the same local approval. The two hosts start the executable from the published directory.

The test sends the same resolved Tool and saved reference to the Python and JavaScript reference hosts. Each host implements framing independently and starts its own fixture process. The comparison checks identical SDK request and proposal bytes, the resulting score and retained package members, and the same project and Undo outcomes for both formats.

A reinstall test removes the original temporary installation and confirms that the saved reference is unresolved. It installs the same package in a different root and resumes the edit with the saved settings and previous local approval. Both hosts compare Apply, reopen and Undo for standalone Core and OSTFP.

The JavaScript reference host rechecks edit-transaction before starting a Tool supplied as an already selected candidate. The test provides the candidate from a host that can commit edits and verifies that the receiving host with no such capability leaves the Tool process, score and Undo untouched.

### Preserve an unresolved Tool reference during a project save

Run python examples/sdk/tools-editing/test_saved_reference_persistence.py -v after building the TypeScript SDK. The fixture saves a title edit in standalone Core and OSTFP and reopens the result in another directory with a fixture reference file. Both SDKs preserve the reference bytes, including settings and unknown fields, when the Tool is absent or incompatible.

An optional opaque metadata document inside an OSTFP can also hold the reference in a test fixture. Both edition readers return the original document. Both candidate title writers refuse that package and preserve the original bytes. The draft still needs an adopted package document role and write contract.

### Check a standalone Score and its companion

Both draft companions use the same instances array. A standalone companion binds to the exact Score SHA-256. An OSTFP companion binds to the enclosing Manifest project ID and is read through an optional metadata declaration with its own member digest. Hosts check unique instance IDs and verify the binding before using the settings. The examples match the distributed A path into the chorus demo. The OSTFP example is a JSON member to use in the reference fixture. [Companion schema](../../../../../../examples/sdk/tools-editing/ostf-tool-companion.schema.json) · [Standalone example](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-standalone.example.json) · [OSTFP example](../../../../../../examples/sdk/tools-editing/ostf-tool-companion-ostfp.example.json)

The binding checkers accept one binding field for the selected form. They share the selector's saved reference checks, including an ordered version range, required operations and a settings value when settings are present. An invalid instance reports its array position. Valid unknown fields and settings values pass through unchanged.

Run python examples/sdk/tools-editing/check_reference_binding.py SCORE REFERENCE with explicit paths. The draft fixture uses scoreSha256 to associate the references with the exact standalone Score bytes. Moving or renaming the pair preserves the match. Replacing or editing the Score produces score-mismatch and withholds the references.

A standalone writer would need to publish the new Score and updated pin together or recover an interrupted save before attaching settings. For OSTFP, the proposal is to use a recognized optional Manifest document with its own content digest and keep reference bytes stable across unrelated Score edits. The existing opaque metadata fixture demonstrates the write limitation addressed by that proposal. The filename and document role remain draft decisions.

For a read-only recovery check, add --previous OLD_SCORE OLD_REFERENCE and --intended NEW_SCORE NEW_REFERENCE. Both retained pairs must pass the byte-pin check. If one current file is already new and the other is still old, the command names the remaining replacement. Unexpected bytes produce a conflict. A writer would need to lock and recheck both current files before applying a plan.

Run python examples/sdk/tools-editing/test_draft_reference_checkpoint.py -v to compare a host-local SQLite approach. The host stores the Score and its companion in one checkpoint revision. The test reopens the database, retries a completed save by operation ID, checks competing saves and stale Undo, and restores the exact previous pair with a current Undo. Publishing the two portable files from that checkpoint remains a separate draft decision.

Run python examples/sdk/tools-editing/test_draft_reference_export.py -v to exercise publication into a fresh, host-owned directory. The draft writer retains the intended revision and both digests, fills in missing files on retry and creates a completion marker after checking both bytes. The draft reader checks the marker and both files before returning the pair. The test covers interruption after either file, copying a completed directory, conflicting contents and a changed checkpoint. Power-loss durability and publication over an existing destination need separate design and tests.

### Bind the OSTFP companion to the package

Run python examples/sdk/tools-editing/test_ostfp_reference_binding.py -v. The existing edition reader verifies the test member against its declared digest. The draft reader then compares the companion's projectId with the Manifest. This lets unrelated Score edits retain the same companion bytes, while a companion copied into a package with a different project ID stays unresolved.

The test assembles packages around the original and edited Scores to check that proposed association. A deliberate project fork with a new project ID would need an explicit decision about carrying its settings forward.

The compatibility test compares an experimental OSTF-Tool-References family under metadata with a new toolReferences role. Both edition readers open the metadata form and preserve its bytes as opaque. Both reject the new role. Setting required marks the metadata as an unresolved required document in the current reader.

The draft recommendation is optional metadata with a dedicated family. A future writer could validate the family, project ID and member digest and preserve the original member during unrelated Score edits. The current title writers refuse all of the tested packages and leave the originals intact. The family and write contract remain proposals.

The candidate and public-layout Manifest schema checks accept the experimental family with role metadata and reject the new toolReferences role. They also accept a required flag syntactically. The proposed Tool profile would require required false so the package can carry settings for unavailable Tools.

For an initial title-edit contract, a writer would require a single known companion with the declared family and version, optional metadata role, matching project ID and verified member digest. It would leave both the companion bytes and its declaration intact and update the edited Score digest. Opaque documents outside that scope keep the existing writer policy. The experiment leaves the published schema and writer behavior intact.

| Manifest declaration | Current edition readers | Current candidate title writers |
| --- | --- | --- |
| `metadata`, `required: false` | Preserve opaque member bytes | Refuse the package |
| `metadata`, `required: true` | Preserve bytes and flag unresolved required metadata | Refuse the package |
| `toolReferences` role | Reject the Manifest | Refuse the package |

Run python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --plan-title-write to check the proposed companion boundary. A draft-companion-eligible result identifies the member path and digest to preserve. This command reads only and leaves the Score and ZIP untouched. Extra opaque documents, duplicate references, required metadata, a wrong project ID or a bad digest prevent eligibility. The existing writer continues to reject these fixture packages.

Run python examples/sdk/tools-editing/check_ostfp_reference.py PROJECT --prepare-companion INSTANCES_JSON to prepare a member and its optional metadata declaration from an array of saved Tool references. The command returns the exact memberUtf8 string, its declaration and the input package's sourceSha256. Use the member string as UTF-8 when checking the digest. Keep the proposal bound to that input package. Existing reference documents, occupied paths and duplicate instance IDs are rejected. The command leaves the OSTFP untouched.

Run python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-companion PROPOSAL_JSON COMPOSED_OSTFP to compare a prepared member with a separately composed package. The check requires the exact input package, the proposed declaration and member bytes, and unchanged existing member contents outside Manifest. The Manifest must differ only by appending that declaration. Both packages are read only.

Run `python examples/sdk/tools-editing/check_ostfp_reference.py SOURCE_OSTFP --verify-title-edit TITLE EDITED_OSTFP` to compare a staged package edit with the exact title change produced by the standalone Core SDK writer. The check requires changes only to the Score title token and its Manifest digest and verifies preservation of the Tool companion and all other members. Both packages are read only.

The title plan and witness require the Tool companion to be the only Manifest document. A project with a Production Session or another recognized companion returns `additional-companion-document` in the plan and is outside the title witness. Other opaque documents retain the separate `additional-opaque-document` diagnosis. The reference tests also check that both current SDK title writers refuse the draft Tool companion fixture with `SDK.UNSUPPORTED_FORMAT`.

### Check the adapter command with the reference host

Use the Node.js reference host to check the adapter invocation and evidence output. This run uses fixtures and records a reference host build. Use a new evidence filename for each run.

```powershell
$NodeHost = (Get-Command node).Source
$ReferenceHost = (Resolve-Path examples/sdk/tools-editing/host.mjs).Path
python examples/sdk/tools-editing/check.py `
  --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-arg $ReferenceHost --host-build "Node.js reference host (fixture)" `
  --evidence artifacts/daw-tools-reference-evidence.json --artifacts artifacts/daw-tools-reference-artifacts
```

### Verify project-wide reopening from an external host

Use a disposable project with two writable plug-in instances. After saving a valid edit on the first instance, save a newer checkpoint with a third value before delivering the first reply. Let native rollback succeed. Capture the MCP calls below and export the winning OSTFP from storage after each phase.

| Phase | MCP calls in order |
| --- | --- |
| Blocked | Blocked host: read_catalog (first), apply_change (first), read_change_receipt (first), read_catalog (first), read_catalog (peer), preview_change (peer), apply_change (peer). |
| Reopened | Fresh host: read_catalog (first), read_change_receipt (first), undo_change (first), read_catalog (peer). Use the first Apply request ID for both receipt lookups and for the reopened Undo. |

Use kind ostf-tools-mcp-reopen-gate and version 1 in trace.json. Record the exact hostBuild, a deviceBindings map from instance ID to channelId and deviceId, and the blocked and reopened observations. Each observation contains calls with tool, arguments and reply, plus the OSTFP identity in ostfp with sha256 and byteLength. Record MCP structuredContent as the reply and omit ostf_ from the tool name.

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp
```

The checker verifies both devices, the archived state bindings and the exact winning OSTFP. The trace records the host's observed tool replies. To demonstrate the storage race and native audio behavior in a DAW, retain the host's own transaction and audio measurements with this evidence.

The Windows reference fixture writes an example trace and both OSTFP exports per SQLite journal mode when check_parameter_mcp_saved.py is given --reopen-evidence DIRECTORY.

### Verify recovery after the host closes the session

Use the same two-device save race, with native rollback failing so the host closes the session. Keep the same trace fields and set kind to ostf-tools-mcp-closed-session. Record the closed-host calls in the blocked observation and use the same reopened observation and checker as above.

On the old connection, read both catalogs (first, then peer) and Apply on the first instance. Look up that Apply receipt, list instances, and read both catalogs in the same order. Then preview and Apply on the peer and request Undo on the first instance using its last published revision and a fresh request ID.

The checker requires an empty instance list, null catalogs, and denied replies for receipt lookup, preview, Apply and Undo after closure. On the new connection it checks the fresh project identity, stable device identities, the latest value and the matching OSTFP exports. The reference fixture places the closed-session sample under closed/ within each journal-mode evidence directory.

If the interrupted edit never commits and there is no later writer, use kind ostf-tools-mcp-interrupted-save and the closed-session call order. Export the checkpoint before the edit as original.ostfp and record its identity in originalOstfp. Run the checker with --original-ostfp original.ostfp. It verifies all three archives against the original and requires the reopened parameter to have its pre-edit value. The reference fixture writes this evidence under interrupted/ for each journal mode.

### Verify a fresh Apply and Undo after reopening

From the new session, make a valid proposal using its reopened catalog. Record Apply, receipt lookup, both catalogs, Undo, receipt lookup, and both catalogs, in each case reading the edited instance before the peer. Put those calls in retry and record the identities of the exports in appliedOstfp and undoneOstfp. The checker verifies that Apply changed the targeted saved device state, the peer state was preserved, and Undo restored the reopened OSTFP byte for byte.

When the report contains retry, supply --retry-ostfp applied.ostfp undone.ostfp. The Windows reference exports this extension in interrupted/ and includes original.ostfp.

```powershell
python examples/sdk/tools-editing/check_project_reopen_gate.py trace.json blocked.ostfp reopened.ostfp --original-ostfp original.ostfp --retry-ostfp applied.ostfp undone.ostfp
```

The retry fixture keeps the same OSTFP member paths and target state binding. Apply may update the target state member, Manifest and Production Session. The checker compares the original bytes of all other members, including the Score and recorded audio.

Within Manifest and Production Session, the retry checker permits only the targeted state digest and byte-length updates and the resulting Production Session digest in Manifest. JSON whitespace and object key order may differ. Channel settings, bindings and other authored values are preserved.

### Verify Project Sync in the same DAW

Run the scoped scenario with two instances of the same VST3. The separate checker gives the adapter an audio-bearing OSTFP and sends a case with `mode: "project-sync"`, the native loader and module paths, and the velocity-edit selection. The adapter uses the DAW's own control path and writes `project-sync.json`, `saved.ostfp` and `reopened.ostfp` to the supplied output directory.

```powershell
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 --host-adapter PATH_TO_ADAPTER.exe --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-evidence.json
```

Add `--artifacts artifacts/daw-project-sync-exports` to the live command to retain the exact trace and both OSTFP exports in a new directory. To verify them again without launching the DAW, pass that directory and the original report. The checker compares the three SHA-256 hashes, matches the embedded trace to `project-sync.json`, and repeats the Project Sync and OSTFP checks.

The checker compares decimal values in the saved Score, Production Session and Manifest exactly. Different spellings of the same value, such as 128.5 and 128.5000, are accepted. Even a small change to the tempo is an unexpected edit in this velocity-only test.

The trace and report require unambiguous JSON. A duplicate key or a number changed by JSON decoding causes rejection. A Note position of zero may be written as 0 or 0.0 in an observed view. A Boolean fails the same comparison.

```powershell
python examples/sdk/tools-editing/check_project_sync.py --verify-evidence artifacts/daw-project-sync-evidence.json --artifacts artifacts/daw-project-sync-exports
```

A DAW can also write the trace and checkpoint files from its own test runner and submit that directory to the offline importer. This path checks the same fixture and produces a report with `captureMode: "imported-exports"`. The operator supplies the DAW build name. The report identifies the verified export bytes.

```powershell
python examples/sdk/tools-editing/check_project_sync.py --from-exports --artifacts artifacts/daw-project-sync-exports `
  --host-build "DAW name and exact build" --evidence artifacts/daw-project-sync-imported.json `
  --require-storage-revisions --require-native-wire
```

To retain the identity of the DAW executable and its transaction log in the same report, add `--host-evidence HOST_EXECUTABLE TRANSACTION_LOG` when recording or importing. Supply the same files with that option during offline verification to check their hashes. Keep the actual DAW run and its host-side transaction record with the exports.

The live adapter must create or update a nonempty transaction log before it exits. Import accepts a retained nonempty log and records its identity with the exports. Review the logged DAW operations against the trace and saved project.

Add --require-host-transactions together with --host-evidence to check the contents of a structured DAW log during capture, import or replay. The format is version 1 of OSTF-Tools-Project-Sync-Host-Transactions. Its JSON object has format, version, hostBuild and events fields. Use the same build name as --host-build. The log is limited to 65,536 bytes and uses a Project Sync trace version 5.

Record the eight events in table order. Each event includes stage and the DAW's integer projectRevision. Include proposalId and outcome for edit, stale, denied and retired. For every event after edit, include the file name in export, the storage revision token in storageRevision, and the export digest in sha256.

| Stage | Checkpoint export |
| --- | --- |
| `edit` | — |
| `save` | `saved.ostfp` |
| `undo` | `undone.ostfp` |
| `stale` | `stale.ostfp` |
| `denied` | `denied.ostfp` |
| `redo` | `redone.ostfp` |
| `reopen` | `reopened.ostfp` |
| `retired` | `retired.ostfp` |

Collect the events through the DAW's own editing and storage paths. The audit compares the host log with the adapter trace and the validated exports. Keep the original log and executable with the report for offline verification of hostTransactionAudit.

For a live capture with transaction auditing enabled, the case includes hostTransactions with path and hostBuild. Write the structured log to that path before the adapter exits. The reference adapter records the edit and saved checkpoints in the editing process, then records the reopened checkpoint and retired-subscription refusal in a fresh process. Give the reference adapter a new log path because it creates the journal exclusively.

To test the same evidence path with the SDK reference host, use `project-sync-evidence-host.mjs`. The native VST3 generates the edit proposal. Two SDK clients read the host's authorized views, and SQLite supplies the saved and reopened OSTFP. Use the native loader and Editing Profile fixture from the build instructions above.

The adapter runs edit and save in one Node.js process. After that process exits, a fresh process reads the SQLite checkpoint, creates new subscriptions for the note and pitch views, and exports the reopened OSTFP. The reference adapter checks that the saved and reopened OSTFP files match byte for byte.

For the reference run, set OSTF_TEST_INSTALLED_NPM to the isolated npm package directory and OSTF_TEST_INSTALLED_PYTHON to the wheel installation directory. The Node adapter and its workers use the installed JavaScript SDK, and the checker uses the installed Python SDK. The live report records the configured package fingerprints, including SQLite storage from npm. Pass --verify-reference-packages with the same installations on replay to verify the recorded fingerprints.

```powershell
$NodeHost = (Get-Command node).Source
$SyncHost = (Resolve-Path examples/sdk/tools-editing/project-sync-evidence-host.mjs).Path
python examples/sdk/tools-editing/check_project_sync.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3 `
  --host-adapter $NodeHost --adapter-script $SyncHost --host-build 'SDK reference with native VST3 proposal' `
  --evidence artifacts/reference-project-sync.json --artifacts artifacts/reference-project-sync-exports
```

For the reference run with the structured journal, add the following options to the command.

```powershell
--host-evidence $NodeHost artifacts/reference-project-sync-transactions.json --require-host-transactions --require-native-wire
```

Use `--adapter-script` when an interpreter runs the adapter. The report records the script separately from the executable. On offline replay, `--verify-adapter-executable`, `--adapter-script` and `--verify-native LOADER MODULE` compare local files with their recorded hashes without executing them. The live run checks the same files again before publishing the report. Archived reports still replay with these options omitted.

The Windows tools-vst3-project-sync job builds the Editing Profile VST3 fixture and uploads the report, trace and seven checked OSTFP files as windows-project-sync-evidence. The Linux tools-checkpoint-evidence job reruns the offline checker with storage revision verification enabled.

Pass --require-history on live capture and offline replay to require trace version 2. It adds undone.ostfp, denied.ostfp and redone.ostfp to the existing exports. Save and export after Undo and Redo. After the rejected edit, export the existing Undo checkpoint without saving again. The checker verifies original velocity after Undo, identical archive bytes after refusal, and edited velocity after Redo and reopen.

Pass --require-stale on live capture and offline replay for trace version 3, which includes the history checks. After Undo, submit the original velocity proposal from revision 1 using the authorized editor and a new proposal ID. Record stale-revision and export stale.ostfp without saving. The checker requires no notices or reads at that stage and compares stale.ostfp byte for byte with undone.ostfp.

Pass --require-reopen-isolation on live capture and offline replay for trace version 4. After the host reopens at revision 1, submit a fresh proposal to change the saved velocity from 90 to 80 using the old editor subscription and the new session's revision 1. Record the retired stage with outcome stale-subscription. Export retired.ostfp from the existing checkpoint without saving. The checker requires no new notices or reads and compares retired.ostfp byte for byte with reopened.ostfp.

Pass --require-storage-revisions on live capture and offline replay for trace version 5. In the trace's checkpoints object, key each observation by its OSTFP export name and record its revision and sha256 from the checkpoint read that supplies the export. The revision is an opaque string of 1 to 256 characters without surrounding whitespace. Use a token that changes for each successful save, even if the bytes happen to match an earlier save. Save, Undo save and Redo save require distinct revisions. The stale and denied exports retain the Undo save revision. Reopening retains the Redo save revision and exact bytes, and the retired proposal retains the reopened revision. The checker compares tokens for equality, so a host can use its own storage revision scheme.

The CI capture and replay both pass `--source-commit` with the full Git SHA. Offline replay checks the recorded commit and the checker's own SHA-256 in addition to the exported files. Earlier reports can still be replayed by omitting the option.

Pass `--require-native-wire` on capture and replay to require the original VST3 descriptor, request and proposal JSON files. The checker negotiates the captured descriptor, compares the request with the fixture notes and checks that the response matches the committed edit in the trace. Keep these files alongside the exported OSTFPs. Offline replay checks the saved evidence without starting the host.

For a stateful Tool, pass `--vst3-state CLASS_ID FILE` to restore its component state during capture and check its identity on replay. Use `--single-note` during capture when the Tool applies its setting to every selected note. The neighboring note then remains an unselected control.

Use the same trailing arguments and optional `--adapter-arg` flags as for the editing checker. Export `saved.ostfp` at Save and `reopened.ostfp` after reopening through the host. The checker verifies the Score, the bound WAV, and the Manifest and Production Session digests.

| Stage | Revision | Observations |
|---|---|---|
| `open` | 1 | Two distinct note subscriptions. Both Tools read the selected note at velocity 100. |
| `edit` | 2 | Apply the VST3 proposal through the editor grant. Both Tools are notified and read velocity 90. |
| `narrow` | 2 | Replace the observer's subscription. The new observer reads only pitch 77. |
| `late` | 2 | Replay the observer's original edit notice and note reply through their old subscription. Both current subscriptions stay idle. |
| `save` | 2 | Export the actual saved project. Neither Tool gets a notice or reads again. |
| `undo` | 3 | Both Tools are notified. The editor reads velocity 100 and the observer reads pitch 77. |
| `denied` | 3 | Submit the same native proposal with a fresh ID through the pitch-only grant. Neither Tool gets a notice or reads again. |
| `redo` | 4 | Both Tools are notified. The editor reads velocity 90 and the observer reads pitch 77. |
| `reopen` | 1 | Reopen the saved project, export it and read the two views through fresh subscriptions. |

Start the trace with `{"traceVersion":1,"stages":[...]}`. Each row records `stage`, `revision`, `subscriptions` with `editor` and `observer` IDs, and arrays of `notices` and `reads`. Notices carry `subscriptionId` and `projectRevision`. Each read adds `minimumRevision` and a `view` containing either `{"notes":[...]}` with the selected Score note or `{"pitch":77}`. Record the initial capture as a read at the stage's revision. An idle stage has empty arrays. At `late`, `replayed.notice` and `replayed.reply` carry the retired ID and project revision. The reply also carries its original `view`. For `edit` and `denied`, `attempt` carries the submitting `subscriptionId`, a `proposalId`, the returned `proposal` and the observed `outcome` (`committed` or `not-authorized`).

The checker retains the reported trace and hashes of the exports, fixture, checker, adapter, loader and Tool. An external DAW claim requires the actual DAW run and its source records. Keep them with the Editing Profile report.

Both exports must also open in the SDK edition reader. It checks OSTFP ZIP layout and document bindings on live capture and offline replay. The supplied fixture uses a one-megabyte archive and expanded size limit and a 64-entry limit for each export.

The checker stops reading an OSTFP as soon as it exceeds the archive size limit. It compares members only after the SDK has validated the package within the expanded size limit. A valid replacement asset with updated digests still fails if its bytes differ from the fixture.

[OSTF Tools Editing Profile](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
### Inspect a mixed-format project inventory

Run python examples/sdk/tools-editing/test_global_mix_inventory.py -v. The Python reference joins host-provided tracks, plug-in placements, routing and authorized Parameter Catalogs from one project snapshot. The fixture includes instrument, audio, return, bus and master tracks, VST3, CLAP and AU identities, parallel signal paths and a routing cycle. A scoped view hides unauthorized tracks, devices and routes. A mismatched catalog prevents the view from being returned. The fixture supplies host facts without loading native plug-ins.

The optional parameter pipe method read-global-plugin-inventory takes no arguments. A host advertises it when it supplies a layout capture and grants inventory access to the connection. The reply contains the authorized inventory at one project revision or a status for denial or unavailable capture. The subprocess fixture reads the inventory before and after an existing parameter Apply and after Undo. It compares the current catalog with a direct catalog read and checks that the peer retained its value.

The descriptor advertises a self-contained JSON Schema for the inventory reply, including the existing single-instance catalog. Both revision identity and catalog binding still need semantic validation. Run the parameter pipe checker with --require-global-inventory and the --serve-native-inventory fixture to validate the advertised schema and compare live VST3 and CLAP catalogs before and after Apply and Undo. The host supplies a sample audio track, instrument track, return, bus and master. The native adapters provide the device parameter values.

The optional MCP adapter exposes the same snapshot as the read-only tool ostf_read_global_plugin_inventory. Call it with an empty argument object. It advertises the same output schema as the parameter pipe and requires a host-enabled inventory connection. The native MCP replay compares inventory with direct catalogs around Apply and Undo and checks that a restricted connection sees neither the hidden tracks nor their routes.

Inventory tracks can include trackRole with an ID and a user, host or score source. A host supplies a declared track-level role when available. A time-dependent playing role remains part of the Score context. Tracks may also declare input and output ports with audio or MIDI media and an optional audio channel count. Routing edges can name ports on either or both ends. An endpoint must resolve to a port on its declared track and use the correct direction. When both endpoints are supplied, they must use the same media. Unspecified roles and ports are omitted from the reply.

Each visible plug-in can report metadata with its source and the available manufacturer, product name and version. Use the loaded instance ID for later operations. The separate stateCapabilities field reports whether the host adapter can capture or restore opaque state. Each flag is optional and false denotes a confirmed lack of support. Inventory reads expose neither state bytes nor permission to operate on them. The native replay confirms state capture and restoration before exposing the flags. Product labels in the replay come from the reference host's fixture configuration.

The routing graph can list authorized externalEndpoints such as a microphone input, monitor output or MIDI connection. The host supplies project-scoped opaque endpoint IDs and grants endpoint visibility independently of track visibility. A connection can use sourceExternalEndpointId for a host input or destinationExternalEndpointId for a host output. At least one end must be a track. A visible route requires permission for both ends. Tracks can still name a port on their own end, and the host checks that the media match when both ends specify it. Without an external endpoint grant the reply keeps the track-only shape.

### Preview a Global Mix batch

Use preview-global-mix-batch on the parameter pipe or ostf_preview_global_mix_batch over MCP with a proposal string. The inventory grant enables this read-only method and the descriptor advertises its reply schema. The example previews two EQ changes in distinct tracks, then rereads the same revision and verifies there is no Undo entry. In the native MCP replay a writable VST3 target checks successfully and a read-only CLAP target causes the batch to be rejected. Both devices retain their values.

### Apply and undo a Global Mix batch in the reference host

Run python examples/sdk/tools-editing/test_global_mix_transaction.py -v. The opt-in reference host uses synchronous device adapters that can capture and restore exact state. After confirmation it rechecks the proposal, applies the changes, verifies readback and publishes one project revision. The originating client can confirm a single Undo while that revision and the captured post-edit state still match.

A failed write or failed readback triggers restoration of the attempted devices. Incomplete restoration identifies the affected instances and closes the session. The Windows native fixture verifies the VST3 and CLAP Apply and one Undo against exact original state bytes. File persistence and realtime audio scheduling are outside this reference test.

If a device cannot supply a byte snapshot, Apply, Undo and checkpoint reload return device-state-unavailable before writing. Undo checks the restored state bytes of every participating device before publishing a new revision. On failure, the host checks all captured device states again after rollback. If any still differ, it reports rollback-incomplete and closes the active editing session.

The reference client accepts a request ID for Apply and Undo and can read the committed receipt on the same open connection. An Apply retry must carry identical proposal bytes. An Undo retry must carry the same expected revision. Reusing the ID for different content or a different operation reports a conflict. The host rechecks current grants before disclosing a receipt. A committed receipt is available even while Project Sync publication is pending. A rolled-back attempt has no committed receipt and can be retried.

When the reference host enables batch transactions and grants inventory access, the pipe and MCP advertise Apply, Undo and receipt lookup with JSON schemas. Apply takes a proposal string and requestId. Undo takes projectRevision from the committed Apply and its own requestId. Receipt lookup takes only requestId and never asks for confirmation. The host confirms both mutations and validates the current grants again before committing. Run python examples/sdk/tools-editing/check_global_mix_batch_transport.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE with the optional MCP dependencies to replay these calls from a separate process.

| Operation | Parameter pipe | MCP |
| --- | --- | --- |
| Apply | apply-global-mix-batch | ostf_apply_global_mix_batch |
| Undo | undo-global-mix-batch | ostf_undo_global_mix_batch |
| Receipt | read-global-mix-batch-receipt | ostf_read_global_mix_batch_receipt |

Run python examples/sdk/tools-editing/check_global_mix_batch_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE to exercise OSTFP saving on SQLite DELETE and WAL. The first replay checks reopening both devices and restoring the original archive from a separate process. The second uses the in-process batch host with saving enabled. It stores both device states before publishing the live revision and receipt. Apply and Undo recover a lost storage reply from the matching SQLite receipt. A pre-commit failure restores both native states, and an unresolved save closes the session so the host can reopen the durable archive. Per-device writes are unsupported in this batch-only configuration.

Add the --saved option to check_global_mix_batch_transport.py to exercise the same operations against a saved host over the pipe and MCP. A separate SQLite connection publishes a newer OSTFP, and the next batch loses its conditional save. The host restores both native devices to their previous live state and returns rolled-back with cause save-stale. The winning archive and revision are preserved. Live checkpoint reload is a separate operation.

On the trusted host control path, reconcile_saved_checkpoint reloads the immediate saved successor and clears the previous batch Undo. The host verifies both restored device states and rereads the checkpoint identity before advancing the live revision. A failed restore rolls back the attempted changes. If rollback is incomplete, the host closes the session. A successful reload publishes one Project Sync revision. If publication is pending, the host retries it with flush_project_sync before accepting another edit. The saved batch replay checks this with two scoped Project Sync readers.

Run python examples/sdk/tools-editing/check_global_mix_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE to cancel saved Apply and Undo from a separate MCP client. Cancellation before the SQLite commit restores the two live devices, preserves the previous archive and leaves no receipt. Cancellation after the commit leaves the new archive active, and the originating connection can read the receipt or retry without an extra write.

Use SavedGlobalMix.reopen before exposing catalogs or subscribing to Project Sync. Give the new ReferencePluginSession a fresh project instance ID and keep the existing SQLite namespace. The native states must restore from the same saved checkpoint before the session opens. Run python examples/sdk/tools-editing/check_global_mix_batch_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE to verify that a fresh MCP host opens the saved states, starts with new subscriptions and rejects the old session's proposal. Batch receipts and Undo are scoped to the live session. A new Apply and Undo after reopening operate against the saved archive.

### Read an effect chain

Call read-effect-chain on the pipe or ostf_read_effect_chain on MCP with the trackId and projectRevision returned by the inventory. The reply lists authorized effects in order, including their instance IDs, plug-in IDs and bypass flags. An empty effects array means there are no effects visible to this connection. Hidden and missing tracks both return denied. A visible track queried at the wrong revision returns stale. The supportedOperations array describes chain edits offered to this connection, and is empty in the current reference host.

### Preview an effect-chain reorder

Send the proposal as a JSON string to preview-effect-chain on the pipe or ostf_preview_effect_chain on MCP. The draft envelope uses revision 1, operation reorder-effect-chain and target effect-chain. Its input contains projectId, projectRevision, trackId and the before and after arrays of instance IDs. The arrays contain the same unique effect IDs. The host checks the full current order and returns checked or unchanged. It returns denied when the connection cannot read every effect on the track. A successful preview leaves the live chain and revision unchanged.

An in-process ReferencePluginSession may supply replace_effect_layout to change the complete captured layout on its serialized control path. The adapter returns True after committing the desired layout or False for a comparison failure with no writes. The reference client needs an explicit allows_effect_reorder track grant and host confirmation for apply_effect_chain and undo_effect_chain. The host checks the full readback, restores the prior layout on a mismatch, and closes the session if restoration fails. Apply and Undo publish one revision each. This reference fixture verifies the in-memory layout.

On the pipe use apply-effect-chain, undo-effect-chain and read-effect-chain-receipt. MCP uses ostf_apply_effect_chain, ostf_undo_effect_chain and ostf_read_effect_chain_receipt. Check supportedOperations on the selected track for reorder. Apply takes proposal and requestId. Undo takes projectRevision from the committed edit and a new requestId. Receipt lookup takes requestId. A retry uses the same proposal bytes or Undo revision and the same request ID. Run python examples/sdk/tools-editing/check_effect_chain_mcp.py with the optional MCP dependencies to exercise an external client.

### Save the new order in OSTFP

Run python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE. This reference binds one live track's effect instance IDs to saved device IDs on a Production channel. It changes the channel's deviceIds and updates the Production digest in the Manifest. The save preserves native state assets, routing, Score and WAV. Undo writes the exact previous archive. A competing SQLite save takes precedence over an apply from an older revision. The fixture checks persisted order and byte identity. Rendering in the new order is a separate integration.

For saved edits, pass the adapter as commit_effect_layout so it can call the host guard after staging and before the SQLite write. Run python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE to cancel Apply and Undo from a separate MCP client. Before commit, both the archive and live order remain at their previous revision. After commit, the original connection can recover the receipt or retry without another write.

Use SavedEffectLayout.reopen to restore the saved effect order and bound native states before opening a new live session. Keep the existing storage namespace and choose a fresh project instance ID. Run python examples/sdk/tools-editing/check_saved_effect_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE to exercise two MCP host processes. The reopened connection can Apply and Undo a new reorder after restoring the saved chain. The old proposal targets the closed instance, and its receipt and Undo belong to the prior connection.

### Preview inserting a host-offered effect

An opted-in host provides capture_effect_insert_candidates. The client supplies an allows_effect_insert grant for the track and plug-in identity. Call list-effect-insert-candidates on the pipe or ostf_list_effect_insert_candidates on MCP with trackId and projectRevision. The reply contains catalogRevision and the permitted format, plug-in ID and display name for each effect.

Send a revision 1 insert-effect proposal targeting effect-chain to preview-effect-insert or ostf_preview_effect_insert. Its input includes projectId, projectRevision, catalogRevision, trackId, the complete before array of existing effect instance IDs and the candidate plugin with format and pluginId. The afterInstanceId is an existing effect ID or null for the first effect slot. The checked reply reports the insertion index among effects. The wire preview leaves the chain unchanged.

### Apply an insertion inside the reference host

Provide stage_effect_insert with a trusted factory for the catalog entry and a live layout writer. The host supplies the new instance ID. The factory returns a StagedEffect with its backend and a discard callback. The client calls apply_effect_insertion and the host confirms, rechecks the offer, verifies the backend identity and validates layout readback before publishing the new revision. Discard releases a staged effect when rollback is verified. If rollback cannot be verified, the host closes the session and leaves recovery to the host adapter. Run python examples/sdk/tools-editing/check_native_effect_insert.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE for the native example.

The originating client can call undo_effect_insertion with the committed revision. The host verifies the inserted layout, restores the original order and checks readback before removing the new instance from connected clients and releasing its backend. A rolled-back Undo keeps the inserted effect live for retry. The native replay checks that the original VST3 state bytes survive insertion and Undo.

### Insert and undo from an external client

With an enabled host and track grant, use apply-effect-insert, undo-effect-insert and read-effect-insert-receipt on the pipe. MCP uses ostf_apply_effect_insert, ostf_undo_effect_insert and ostf_read_effect_insert_receipt. The track must offer insert in supportedOperations. Apply takes proposal and requestId and returns a host-issued instanceId on success. Undo takes the committed projectRevision and its own requestId. Receipt lookup takes requestId. Reusing the same request ID and proposal bytes or Undo revision recovers the original result. Run the native insertion example with --mcp and the optional MCP dependencies to reproduce the separate client.

### Save an inserted effect and Undo in OSTFP

Run python examples/sdk/tools-editing/check_native_effect_insert.py --saved VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE. The Python reference host binds one track to a Production channel. After confirmation it saves the new device order and state in one conditional SQLite write. The Manifest links the new state resource to its archived bytes. Undo restores the exact previous OSTFP and releases the inserted instance. The example checks a lost reply and a competing save as well as the preserved routing, Score and WAV.

The --saved replay also starts a separate MCP host with the test's local VST3 and CLAP modules. It matches the saved format and plug-in ID to the approved local entries and restores CLAP gain 75 from the archive. The new connection sees the same effect order and instance ID. The original proposal, receipt and Undo belong to the earlier session.

The same replay sends four Float32 samples through VST3 at 50% gain. After insertion it copies the mono output to both inputs of CLAP at 75% gain. For example, input -0.5 produces -0.25 before insertion, -0.1875 per channel after insertion and reopen, and -0.25 in mono after Undo.

Run python examples/sdk/tools-editing/check_saved_effect_mcp_cancellation.py --insert VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE to exercise cancellation from an independent MCP client around both the insertion and Undo save. Check the unchanged archive after a pre-commit cancellation and recover the original receipt after a post-commit cancellation. The replay uses both SQLite DELETE and WAL modes.

### Preview removal of an existing effect

Run python examples/sdk/tools-editing/check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE. The Python reference host accepts a remove-effect proposal on effect-chain with projectId, projectRevision, trackId, instanceId and the exact before order. The caller must be allowed to preview removal and see the complete effect chain. The fixture reports automation and sidechain as dependency kinds for a VST3 with saved references, including a disabled sidechain. A CLAP without those references returns its proposed remaining order. Both replies leave the project intact. The preview covers a single supported Production companion.

The same fixture exercises both the saved layout adapter and the in-process reference client. Call apply_effect_removal with the proposal bytes and undo_effect_removal with the applied project revision. Each operation requires host confirmation. The adapter checks references again before it stages removal and preserves all state assets and their bindings. The host removes the instance from the active catalogue and retains it for Undo by the originating connection. Undo reattaches the same instance and restores the exact archive.

When the host enables removal inspection, the pipe offers preview-effect-remove and MCP offers ostf_preview_effect_remove. Both accept the proposal string and expose the same read-only preview.

When the host also enables removal writes, use apply-effect-remove, undo-effect-remove and read-effect-remove-receipt on the pipe. MCP exposes ostf_apply_effect_remove, ostf_undo_effect_remove and ostf_read_effect_remove_receipt. Apply takes proposal and requestId, and Undo takes projectRevision and requestId. Reuse the exact proposal text or Undo revision with the same request ID to recover the first result without executing again. The receipt is available only to the originating connection while it retains access.

The cancellation fixture uses check_saved_effect_mcp_cancellation.py --remove with the same four native fixture paths. It cancels removal and Undo on either side of the SQLite commit in DELETE and WAL modes.

The saved native insertion replay also removes the CLAP over MCP and reopens that checkpoint in a separate process with only the VST3 factory. It checks that the retained CLAP state asset stays exact while the remaining VST3 restores its saved gain and mono PCM.

<a id="piano-roll-tools"></a>

## Piano-roll Tools

The Python score workspace and a separate reference Tool exchange revision 1 JSON for one standalone Core 6.0.0 Clip.

```mermaid
sequenceDiagram
  participant H as Workspace host
  participant T as OSTF Tool
  participant S as SQLite score
  T->>H: Operation descriptor
  H->>T: Request with revision and selected data
  T->>H: Proposal with request SHA-256
  H->>H: Validate and show preview for approval
  H->>S: Apply approved change and record Undo atomically
  S-->>H: Saved revision for reopen or Undo
```

| Operation | Target | Host selection | Tool proposal |
|---|---|---|---|
| `read-piano-roll` | `piano-roll-range` | Track, Clip and source-tick window | Read-only. Receives intersecting Notes and saved MIDI events in the window. |
| `place-notes` | `empty-note-clip` | Window and host-reserved Note IDs | `{noteId,startTick,endTick,pitch}` for each new Note. One empty, enabled melodic Clip with nonoverlapping gates. |
| `edit-note-gates` | `note-selection` | Window and selected pitched Note IDs | `{noteId,startTick,endTick}` or `{noteId,delete:true}` for each changed Note. Note identity distinguishes overlapping pitches. |
| `edit-midi-event-values` | `midi-event-selection` | Window and selected saved event IDs | `{eventId,before,after}` for CC, PC, pitch bend, channel pressure or polyphonic pressure. Position, type and addressing are retained. |

Use `ostf-score-edit tool-describe` for the host descriptor. For a Tool descriptor saved in `TOOL.json`, call `ostf-score-edit tool-request DB OP --base BASE --track TRACK --clip CLIP --ticks START END --tool-description TOOL.json`. Add repeated `--new-id`, `--note` or `--event` for the corresponding edit. The edits require `edit-transaction`. The read operation has its own capability and never enters the write transaction.

The returned `request` string encodes the exact UTF-8 JSON envelope. Send its bytes without reserializing. Its `input` carries the workspace `base`, `selection: {trackId,clipId,startTick,endTick,ids}` and the relevant `notes` or `midiEvents` arrays with IDs and saved values. The window is half-open. A Note's `startTick` and `endTick` retain its original gate. New and modified gates must fit inside the window as well as the supported Clip. A Note may be deleted if its original gate intersects the window and its ID is explicitly selected.

The reply file contains `{requestSha256,changes}`, where the digest covers the original request bytes and `changes` contains 1–64 distinct rows from the table. The host supplies all reserved Note IDs. The request and reply each have a 65,536-byte limit. For edits, call `preview DB OP REPLY.json` and `apply DB OP REPLY.json` with the same selection, descriptor and base. Apply additionally requires the preview's `--approve TOKEN`. The host recomputes and validates the request and candidate within the transaction. A mismatched request, stale base or stale MIDI value yields `SDK.STALE_ARTIFACT`. Ineligible operations, excess selection, and invalid payload fields are rejected before save. An unchanged candidate creates no Undo step. The Tool has no path or workspace access through this protocol.

```sh
python -B examples/sdk/tools-editing/check_piano_roll_tools.py sdk/python/src
```

The script tests separate host and Tool processes, selection and revision checks, all five editable MIDI event types, persisted output after reopening and exact Undo. The Python CLI preview covers standalone Core. Dependency-aware Note edits, OSTFP edits, native plug-in transports and external DAW verification have separate acceptance requirements.

## Managed Project Sync

Run from the repository root after building the TypeScript SDK.

```sh
npm --prefix sdk/typescript run build
python tools/check_selected_velocity.py --operation sync --no-build-isolation
```

[Python host](../../../../../../examples/sdk/tools-editing/managed_sync.py) · [JavaScript client](../../../../../../examples/sdk/tools-editing/managed-sync-client.mjs) · [API](../../../sdk/python/README.md#managed-project-sync-preview) · [Separate native reference](#verify-the-native-project-sync-binding)

| Revision | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Host | Open | Add scale | Undo | Redo | Undo | New edit |
| Score | A | B | A | B | A | B |

**EN** The development wheel keeps the selected note during a harmony edit. Narrowing to notes drops the scale selection. A separate JS client skips to revision 3 and refuses the delayed revision 2. The host rejects revision 1 even when the score bytes match again. One in-memory Undo level. No external DAW or disk recovery tested.

**Japanese** The development wheel maintains the selected notes even after changing the chord, and the scale selection can be removed if you narrow down the power to the note only.JS Clients in another process will be subject to revision 2 delayed upon receiving revision 3.Revised 1 proposal will expire even if the score is restored.Undo is one step on memory.Recovery of external DAWs and preservation failures is not eligible.

**ES** La selección de notas se conserva al editar la armonía. Al limitar la vista a notas se pierde la selección de escala. El cliente JS rechaza la revisión 2 tardía tras la 3. La revisión 1 caduca aunque coincidan los bytes. Una operación de deshacer en memoria, sin DAW externo ni recuperación en disco.

**Chinese** Preserve selected notes after harmony edits. Clear scale selection when permissions narrow to notes. After revision 3 the independent JS client rejects delayed revision 2.

## Stored Project Sync

Run the [managed Project Sync commands](#managed-project-sync) to execute
[the SQLite consumer](../../../../../../examples/sdk/tools-editing/stored_sync.py) against the installed Python development wheel.
[API and recovery rules](../../../sdk/python/README.md#stored-project-sync-preview) · [Receipt reference example](#recover-a-lost-save-response-by-operation-id)

| Storage revision | 1 | 2–3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| Writer | Create | Other window | Retry after lost reply | Undo, reply lost | Other window | Reopened host |
| Stored score | Original | Original | Edited | Original | Edited | Original |

**EN** A conflicting save leaves the local edit in memory. Review both versions before discarding it. Replaying the receipt for revision 5 cannot overwrite revision 6. Unsaved edits do not survive closing the session.

**Japanese** Even if the save conflicts, the score in the editing remains in memory.Check both contents before discarding.Revised 6 will not be overwritten even if re-inquiring the saved result of revision 5.Unsave edits are lost when the session is closed.

**ES** Un conflicto conserva la edición local en memoria. Revise ambas versiones antes de descartarla. Consultar el recibo de la revisión 5 no sobrescribe la 6. Los cambios sin guardar se pierden al cerrar la sesión.

**Chinese** The pending time of preservation is still in existence.A book for both sides.Revised 5 Revised Revised Survival Revised 6.The closed-up call was not saved.
