# SPDX-License-Identifier: MIT
"""Query scoped instrument observations by replaying an adoption matrix."""

from argparse import ArgumentParser
from importlib import import_module
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys

runner = import_module("check-sdk-adoption")
OPERATIONS = {
    "midi1-entry-preparation": "sdk-message-preparation",
    "midi1-independent-callback-control": "native-midi1-control",
    "mpe-live-delivery": "addressed-fixture-callback",
    "midi2-reference-ump-delivery": "reference-fixture-callback",
    "midi2-independent-ump-delivery": "independent-fixture-callback",
    "midi2-file-reopen": "native-save-and-file-export",
    "clap-midi1-channel-bend-reopen": "host-authored-midi1-channel-bend-to-clap-after-project-reload",
    "clap-bend-saved-readback": "independent-daw-saved-midi-gates-and-bend",
    "clap-bend-addressed-playback": "independent-daw-native-note-dialect-offline-playback",
    "preset-retained-offline-render": "exported-wav-import-and-reopen",
    "preset-native-state-recall": "independent-native-state-offline-reopen",
    "preset-note-overlap-delivery": "independent-offline-clap-overlap-delivery",
    "preset-note-split-instances": "independent-offline-clap-split-instances",
    "preset-note-split-pressure": "independent-offline-clap-split-pressure",
    "preset-note-isolated-gain": "independent-offline-clap-isolated-output-gain",
    "preset-note-isolated-gain-playback": "native-clap-isolated-output-gain-playback",
    "preset-note-isolated-gain-master": "native-clap-isolated-gain-master-and-process",
    "preset-inventory-fallback": "receiving-host-inventory-adapter-replay",
    "preset-live-fallback": "independent-clap-fixture-callback",
    "ostfp-native-fallback": "daw-native-ostfp-selection",
    "physical-output": "audio-device-output",
}
PROFILE_LIMIT = 65536
RECALL_OPERATION = "preset-native-state-recall"
ISOLATED_GAIN_OPERATION = "preset-note-isolated-gain"
ISOLATED_GAIN_PCM_TOLERANCE = 2**-22
PROFILE_OPERATIONS = {
    "midi1-entry-preparation": ("midi", "OSTF", "6.0.0", "read"),
    "midi1-independent-callback-control": ("midi", "OSTF", "6.0.0", "read"),
    "mpe-live-delivery": ("midi", "OSTF", "6.0.0", "render"),
    "midi2-reference-ump-delivery": ("midi", "OSTF", "6.0.0", "render"),
    "midi2-independent-ump-delivery": ("midi", "OSTF", "6.0.0", "render"),
    "midi2-file-reopen": ("midi", "OSTF", "6.0.0", "exchange"),
    "clap-midi1-channel-bend-reopen": ("midi", "OSTF", "6.0.0", "render"),
    "clap-bend-saved-readback": ("midi", "OSTF", "6.0.0", "read"),
    "clap-bend-addressed-playback": ("midi", "OSTF", "6.0.0", "render"),
    "preset-retained-offline-render": ("production", "OSTFP", "2.0.0", "render"),
    "preset-native-state-recall": ("production", "OSTFP", "2.0.0", "render"),
    "preset-note-overlap-delivery": ("midi", "OSTF", "6.0.0", "render"),
    "preset-note-split-instances": ("midi", "OSTF", "6.0.0", "render"),
    "preset-note-split-pressure": ("midi", "OSTF", "6.0.0", "render"),
    "preset-note-isolated-gain": ("midi", "OSTF", "6.0.0", "render"),
    "preset-note-isolated-gain-playback": ("midi", "OSTF", "6.0.0", "render"),
    "preset-note-isolated-gain-master": ("midi", "OSTF", "6.0.0", "render"),
    "preset-inventory-fallback": ("production", "OSTFP", "2.0.0", "render"),
    "preset-live-fallback": ("production", "OSTFP", "2.0.0", "render"),
    "ostfp-native-fallback": ("production", "OSTFP", "2.0.0", "render"),
    "physical-output": ("audio", "OSTFP", "2.0.0", "render"),
}
DAWPROJECT_OPERATIONS = {
    "dawproject-clap-isolated-gates": "two-host-clap-note-delivery",
    "dawproject-clap-isolated-pcm": "offline-mix-to-callback-sum",
    "dawproject-clap-peer-native-note-ids": "peer-isolated-instance-clap-address",
    "dawproject-vst3-exact-onsets": "direct-import-vst3-note-frame",
    "dawproject-vst3-offline-mode": "direct-import-vst3-process-mode",
}


def query_dawproject_acceptance(root):
    from adoption_bundle_inventory import check_inventory

    names = check_inventory(root)
    bundle = import_module("replay-adoption-bundle")
    base = "evidence/dawproject-notes/"
    group = "dawproject-note-acceptance"
    check = import_module("replay-dawproject-note-acceptance")

    def run(_python, _bytecode_flag, _script, directory):
        return json.dumps(check.replay(root / directory)).encode("utf-8")

    if bundle.replay_matrix_capture(root, names, run, base, "OSTF-DawprojectNoteReplayInventory-1",
                                    bundle.DAWPROJECT_NOTES) != [group]:
        raise ValueError("The bundle has no DAWproject note acceptance capture.")
    observed, evidence = report(root, base + group)
    expected = json.loads((root / "expected-adoption.json").read_bytes())
    if observed["sdkVersion"] != expected["sdkVersion"]:
        raise ValueError("The DAWproject capture and bundled SDK versions differ.")
    clap, vst3 = observed["clapReplay"], observed["vst3ExpectedRefusal"]
    capture = root / base / group
    implementations = {
        protocol: {
            role: json.loads((capture / protocol / "reopen" / role / "observation.json").read_bytes())["implementation"]
            for role in ("primary", "peer")
        } for protocol in ("clap", "vst3")
    }

    def result(operation, status, **details):
        return {"status": status, "scope": DAWPROJECT_OPERATIONS[operation], "evidence": evidence, **details}

    def findings(code, cause):
        return [{**row, "targetId": row["instanceId"], "phase": phase, "cause": cause}
                for phase, capture in vst3["hosts"]["primary"]["phases"].items()
                for row in capture["diagnostics"] if row["code"] == code]

    peer = clap["hosts"]["peer"]
    note_ids = [{"code": "REFERENCE.CLAP_NOTE_ID_NOT_DELIVERED", "targetId": row["instanceId"], "phase": phase,
                 "frame": row["startFrame"], "cause": "The host delivered the gate with note ID -1."}
                for phase, capture in peer["phases"].items() for row in capture["gates"] if row["noteId"] == -1]
    operations = {
        "dawproject-clap-isolated-gates": result("dawproject-clap-isolated-gates", "verified",
                                                sampleRateHz=peer["sampleRate"],
                                                addressing={role: row["addressing"] for role, row in clap["hosts"].items()}),
        "dawproject-clap-isolated-pcm": result("dawproject-clap-isolated-pcm", "verified", pcm=clap["pcm"]),
        "dawproject-clap-peer-native-note-ids": result(
            "dawproject-clap-peer-native-note-ids", "observed-unavailable" if note_ids else "verified",
            hostRole="peer", addressing=peer["addressing"], diagnostics=note_ids),
        "dawproject-vst3-exact-onsets": result("dawproject-vst3-exact-onsets", "observed-unavailable",
                                               hostRole="primary", diagnostics=findings(
                                                   "vst3-note-on-frame", "The onset differs from the reviewed frame.")),
        "dawproject-vst3-offline-mode": result("dawproject-vst3-offline-mode", "observed-unavailable",
                                               hostRole="primary", diagnostics=findings(
                                                   "vst3-process-mode", "The callback did not declare offline mode.")),
    }
    return {"sdkVersion": observed["sdkVersion"], "dawproject": clap["dawproject"], "pitch": clap["pitch"],
            "implementations": implementations, "operations": operations}


def report(root, group, step=1):
    name = f"{group}-{step}.stdout"
    identity = runner.identity(root / name)
    return json.loads((root / name).read_bytes()), {"group": group, "path": name,
                                                    "sha256": identity["sha256"], "byteLength": identity["byteLength"]}


def load_isolated_gain(root, python_site):
    matrix = runner.load_verified_matrix(root)
    group = runner.INSTRUMENT_RECALL_EVIDENCE
    if not runner.replay_direct_sidechain(root, matrix, python_site, group, runner.INSTRUMENT_RECALL_CHECKER,
                                         input_flag=("--evidence",)):
        raise ValueError("A replayed instrument recall capture is required for each OS.")
    recall, evidence = report(root, group)
    gain = recall.get("isolatedGain")
    if not gain or gain["scope"] != OPERATIONS[ISOLATED_GAIN_OPERATION]:
        raise ValueError("Each OS must have its own verified isolated gain observation.")
    directory = root / group
    audio = import_module("check-retained-dawproject-capture")
    frames, pcm = audio.float32_wave(audio.read_bounded(directory / "split-gain/saved.wav", 2_000_000), 2)
    host = recall["hosts"][gain["hostRole"]]["host"]
    retained_ids = recall["inputSha256"]
    common = {"archiveSha256": retained_ids["source.ostfp"], "presetSha256": retained_ids["preset.bin"],
              "instrumentId": recall["hosts"][gain["hostRole"]]["result"]["instrumentId"],
              "sdkVersion": recall["sdkVersion"], "sampleRateHz": 48000, "channels": 2, "frameCount": frames,
              "route": gain["route"], "sharedInstanceControl": gain["sharedInstanceControl"]}
    capture = {"environment": matrix["environment"], "sourceCommit": matrix.get("sourceCommit"),
               "abiVersion": matrix["native"]["abiVersion"], "host": host["name"],
               "hostExecutableSha256": host["hostExecutableSha256"],
               "instrumentExecutableSha256": gain["instrumentExecutableSha256"],
               "savedProjectSha256": retained_ids["split-gain/saved-project"],
               "matrixSha256": runner.identity(root / "matrix.json")["sha256"], "evidence": evidence,
               "deliveredGainStep": gain["deliveredGainStep"], "matchedAfterReopen": gain["matchedAfterReopen"]}
    return common, capture, pcm


def compare_isolated_gain(first_root, second_root, python_site=None):
    left, first, pcm_first = load_isolated_gain(first_root, python_site)
    right, second, pcm_second = load_isolated_gain(second_root, python_site)
    if first["environment"]["os"] == second["environment"]["os"]:
        raise ValueError("Isolated gain comparison requires captures from two different operating systems.")
    if any(first[key] == second[key] for key in ("hostExecutableSha256", "instrumentExecutableSha256")):
        raise ValueError("The two captures must come from distinct platform binaries.")
    if left != right:
        raise ValueError("The captures differ in the fixture, SDK version, route or refusal control.")
    maximum = 0.0
    first_outside = None
    for index, ((a,), (b,)) in enumerate(zip(struct.iter_unpack("<f", pcm_first),
                                           struct.iter_unpack("<f", pcm_second), strict=True)):
        error = abs(a - b)
        maximum = max(maximum, error)
        if first_outside is None and error > ISOLATED_GAIN_PCM_TOLERANCE:
            frame, channel = divmod(index, left["channels"])
            first_outside = {"code": "REFERENCE.ISOLATED_GAIN_PCM_DIFFERS", "targetId": left["route"]["targetNoteId"],
                             "frame": frame, "channel": channel, "absoluteError": error,
                             "cause": "The rendered sample exceeds the cross-platform PCM tolerance."}
    return {"version": 1, "operation": ISOLATED_GAIN_OPERATION, "scope": OPERATIONS[ISOLATED_GAIN_OPERATION],
            "status": "matched" if first_outside is None else "pcm-differs",
            "fixture": left, "captures": [first, second],
            "pcm": {"byteEqual": pcm_first == pcm_second, "maxAbsoluteError": maximum,
                    "absoluteTolerance": ISOLATED_GAIN_PCM_TOLERANCE},
            "diagnostics": [first_outside] if first_outside else []}


def verify_entry(root, matrix, npm):
    group = "midi-entry"
    previous, evidence = report(root, group, 2)
    env = os.environ.copy()
    if npm is not None:
        env["OSTF_TEST_INSTALLED_NPM"] = str(npm.resolve(strict=True))
    result = subprocess.run(["node", str(runner.HERE / "check-midi-entry.mjs"), str(root / group)],
                            cwd=runner.ROOT, env=env, capture_output=True, check=False, timeout=30)
    if result.returncode or json.loads(result.stdout) != previous or previous["sdkVersion"] != matrix["sdk"]["comparedVersion"]:
        raise ValueError("MIDI entry preparation differs from the recorded SDK replay.")
    return previous, evidence


def query(root, npm=None, python_site=None, *, reviewed_recall_sha256=None):
    matrix = runner.load_verified_matrix(root)
    checks = matrix["checks"]
    header = {"matrix": {key: value for key, value in runner.identity(root / "matrix.json").items() if key != "name"},
              "sdkVersion": matrix["sdk"]["comparedVersion"], "environment": matrix["environment"]}
    reviewed_source = None
    if reviewed_recall_sha256 is not None and checks.get(runner.INSTRUMENT_RECALL_EVIDENCE, {}).get("status") == "pass":
        source_path = f"{runner.INSTRUMENT_RECALL_EVIDENCE}/source.ostfp"
        source = next((entry for entry in matrix["artifacts"] if entry["path"] == source_path), None)
        if source is None:
            raise ValueError("The recall evidence inventory has no source OSTFP.")
        reviewed_source = {key: source[key] for key in ("byteLength", "sha256")}
        if reviewed_source["sha256"] != reviewed_recall_sha256:
            return {**header, "operations": {RECALL_OPERATION: {
                "status": "unverified", "scope": OPERATIONS[RECALL_OPERATION], "evidence": None,
                "diagnostics": [{"code": "SDK.STALE_ARTIFACT", "targetId": RECALL_OPERATION,
                                 "pointer": "/archiveIdentity/sha256", "expectedSha256": reviewed_recall_sha256,
                                 "observedSha256": reviewed_source["sha256"],
                                 "cause": "The retained recall was captured from a different OSTFP."}],
            }}}
    replayed = set(runner.replay_addressed_routes(root, matrix, python_site)
                   + runner.replay_preset_fallback(root, matrix, npm)
                   + runner.replay_preset_live(root, matrix, python_site)
                   + runner.replay_direct_sidechain(root, matrix, python_site, runner.INSTRUMENT_RECALL_EVIDENCE,
                                                    runner.INSTRUMENT_RECALL_CHECKER, input_flag=("--evidence",)))
    observed = {}

    def add(name, status, evidence, **details):
        observed[name] = {"status": status, "scope": OPERATIONS[name], "evidence": evidence, **details}

    if checks.get("midi-entry", {}).get("status") == "pass":
        entry, evidence = verify_entry(root, matrix, npm)
        explicit = next(case for case in entry["cases"] if case["id"] == "explicit")
        missing = next(case for case in entry["cases"] if case["id"] == "missing-bank")
        add("midi1-entry-preparation", "verified", evidence, messages=explicit["messages"],
            refusal={"code": missing["delivery"], "targetId": missing["eventId"]})

    if runner.DUAL_MPE_ISOLATION_EVIDENCE in replayed:
        result, evidence = report(root, runner.DUAL_MPE_ISOLATION_EVIDENCE)
        accepted = result["accepted"]
        if result["status"] != "matched" or accepted["selectedRoute"] != "mpe-member-channels":
            raise ValueError("Expected replayed MPE delivery and address isolation.")
        add("mpe-live-delivery", "verified", evidence, packets=accepted["packets"], reopened=accepted["repeat"])
    elif runner.ADDRESSED_ROUTE_EVIDENCE in replayed:
        result, evidence = report(root, runner.ADDRESSED_ROUTE_EVIDENCE)
        if result["status"] != "matched" or result["selectedRoute"] != "mpe-member-channels":
            raise ValueError("Expected replayed MPE delivery.")
        add("mpe-live-delivery", "verified", evidence, packets=result["packets"], reopened=result["repeat"])

    if runner.UMP_CONTRAST_EVIDENCE in replayed:
        contrast, evidence = report(root, runner.UMP_CONTRAST_EVIDENCE)
        reference, independent = contrast["reference"], contrast["independent"]
        if (reference["status"], independent["status"]) != ("matched", "refused"):
            raise ValueError("Expected the measured reference and independent delivery contrast.")
        add("midi2-reference-ump-delivery", "verified", evidence, packets=len(reference["before"]["observedPackets"]),
            callbacks=reference["before"]["callbackCount"], reopenedCallbacks=reference["reopened"]["callbackCount"])
        add("midi2-independent-ump-delivery", "observed-unavailable", evidence,
            hostDialects=independent["before"]["hostDialects"], callbacks=independent["before"]["callbackCount"],
            reopenedCallbacks=independent["reopened"]["callbackCount"], diagnostics=independent["before"]["diagnostics"])

    if runner.MIDI1_CALLBACK_CONTROL in replayed:
        operation = "midi1-independent-callback-control"
        control, evidence = report(root, runner.MIDI1_CALLBACK_CONTROL)
        if (control["status"], control["scope"]) != ("observed", OPERATIONS[operation]):
            raise ValueError("Expected replayed native MIDI 1.0 callback observations.")
        phases = {phase: {"messages": row["observedMidi1"], "hostDialects": row["hostDialects"],
                          "callbackCount": row["callbackCount"], "diagnostics": row["diagnostics"]}
                  for phase, row in control["phases"].items()}
        add(operation, "observed", evidence, host=control["host"], phases=phases)

    if runner.UMP_FILE_REOPEN_EVIDENCE in replayed:
        reopened, evidence = report(root, runner.UMP_FILE_REOPEN_EVIDENCE)
        if (reopened["scope"], reopened["status"]) != ("file-export-only", "stable"):
            raise ValueError("Expected replayed MIDI 2.0 file evidence.")
        add("midi2-file-reopen", "verified" if reopened["losslessAudition"] else "verified-with-loss", evidence,
            diagnostics=reopened["reopened"]["diagnostics"], exportBytesEqual=reopened["exportBytesEqual"],
            **({"pressureControl": reopened["pressureControl"]} if "pressureControl" in reopened else {}),
            **({"packetDiagnostics": reopened["reopened"]["packetDiagnostics"]}
               if "packetDiagnostics" in reopened["reopened"] else {}))

    if any(checks.get(name, {}).get("status") == "pass" or (root / name).exists()
           for name in (runner.CLAP_CHANNEL_BEND_EVIDENCE, runner.CLAP_BEND_CONTRAST_EVIDENCE)):
        bends = runner.replay_clap_bend_evidence(root, matrix, python_site)
        if runner.CLAP_CHANNEL_BEND_EVIDENCE in bends:
            operation = "clap-midi1-channel-bend-reopen"
            capture, evidence = report(root, runner.CLAP_CHANNEL_BEND_EVIDENCE)
            if (capture["status"], capture["scope"]) != ("verified", OPERATIONS[operation]):
                raise ValueError("Unexpected host-authored MIDI 1.0 CLAP bend evidence.")
            add(operation, "verified", evidence, host=capture["host"], frames=capture["frames"],
                sampleRateHz=capture["sampleRateHz"], pcmSha256=capture["pcmSha256"],
                bendRangeSemitones=capture["bendRangeSemitones"])
        if runner.CLAP_BEND_CONTRAST_EVIDENCE in bends:
            capture, evidence = report(root, runner.CLAP_BEND_CONTRAST_EVIDENCE)
            if capture["status"] != "verified-delivery-loss" or capture["savedDataPreserved"] is not True:
                raise ValueError("Expected saved bend preservation with a measured delivery loss.")
            add("clap-bend-saved-readback", "verified", evidence, inputSha256=capture["inputSha256"],
                sampleRateHz=capture["sampleRateHz"], savedNoteOffFrames=capture["savedNoteOffFrames"])
            operation = "clap-bend-addressed-playback"
            routes = {route: data["diagnosticCodes"] for route, data in capture["routes"].items()}
            add(operation, "verified-with-loss", evidence, sampleRateHz=capture["sampleRateHz"],
                nativeTuningDelivery=capture["capabilities"]["nativeTuningDelivery"],
                diagnostics=[{"code": "REFERENCE.CLAP_BEND_ADDRESS_OR_TUNING_LOST", "targetId": operation,
                              "expectedNoteOffFrames": capture["savedNoteOffFrames"],
                              "actualNoteOffFrames": capture["deliveredNoteOffFrames"],
                              "routeDiagnostics": routes,
                              "cause": "The callback changed note lifetimes and did not deliver native Tuning."}])

    if runner.PRESET_FALLBACK_EVIDENCE in replayed:
        retained, evidence = report(root, runner.PRESET_FALLBACK_EVIDENCE)
        add("preset-retained-offline-render", "verified", evidence, frames=retained["frames"],
            pcmSha256=retained["pcmSha256"], reopenedMatches=retained["afterReopenMatches"])
        discovery = retained.get("discovery")
        if discovery:
            if discovery["scope"] != OPERATIONS["preset-inventory-fallback"]:
                raise ValueError("Unexpected receiver scan evidence scope.")
            add("preset-inventory-fallback", "verified", evidence, hostDeclared=discovery["hostDeclared"],
                selections={name: run["selection"] for name, run in discovery["runs"].items()})
    if runner.PRESET_LIVE_EVIDENCE in replayed:
        live, evidence = report(root, runner.PRESET_LIVE_EVIDENCE)
        suite = live["suite"]
        add("preset-live-fallback", "verified", evidence, hosts=[{
            **suite[key]["host"], "callbacks": suite[key]["cases"]["restore"]["callbacks"],
            "routes": suite[key]["cases"]["restore"]["routes"],
        } for key in ("primary", "peer")], betweenHostsMaxPcm24CodeError=suite["betweenHostsMaxPcm24CodeError"])
    if runner.INSTRUMENT_RECALL_EVIDENCE in replayed:
        operation = RECALL_OPERATION
        recall, evidence = report(root, runner.INSTRUMENT_RECALL_EVIDENCE)
        if recall["scope"] != OPERATIONS[operation]:
            raise ValueError("Unexpected independent instrument recall scope.")
        if reviewed_source is not None and any(
            host["result"].get("archiveIdentity") != reviewed_source for host in recall["hosts"].values()
        ):
            raise ValueError("The replayed recall does not identify the reviewed OSTFP.")
        add(operation, "verified", evidence, eventScope=recall["eventScope"],
            hosts=[{"name": row["host"]["name"], "frameCount": row["result"]["frameCount"],
                    "sampleRateHz": row["result"]["sampleRateHz"],
                    "pcmSha256": row["result"]["recalledPcmSha256"],
                    "stateSha256": row["result"]["savedInstrumentStateSha256"]}
                   for row in recall["hosts"].values()], betweenHosts=recall["betweenHosts"])
        if reviewed_source is not None:
            observed[operation]["archiveIdentity"] = reviewed_source
        if not recall["betweenHosts"]["pcmEqual"]:
            observed[operation]["diagnostics"] = [{
                "code": "REFERENCE.HOST_PCM_DIFFERS", "targetId": operation,
                "frame": recall["betweenHosts"]["firstDifferentFrame"],
                "cause": "Each host reproduced its own saved output. PCM differs between hosts.",
            }]
        if "delivery" in recall:
            operation = "preset-note-overlap-delivery"
            delivery = recall["delivery"]
            if delivery["scope"] != OPERATIONS[operation]:
                raise ValueError("Unexpected independent instrument delivery scope.")
            diagnostics = [{"code": "REFERENCE.CLAP_NOTE_DELIVERY_DIFFERS", "targetId": operation,
                            "host": role, "case": case, "reason": host["status"],
                            **({"frame": host["firstDifferentFrame"]} if "firstDifferentFrame" in host else {}),
                            "cause": "The observed CLAP note delivery differs from the authored overlap."}
                           for case, result in delivery["cases"].items() for role, host in result["hosts"].items()
                           if host["status"] in ("delivery-differs", "note-ids-do-not-pair")]
            add(operation, "verified-with-loss" if diagnostics else "observed", evidence,
                cases=delivery["cases"], diagnostics=diagnostics)
        if "splitInstances" in recall:
            operation = "preset-note-split-instances"
            split = recall["splitInstances"]
            if split["scope"] != OPERATIONS[operation]:
                raise ValueError("Unexpected split-instance instrument scope.")
            add(operation, "verified", evidence, sampleRateHz=split["sampleRateHz"], frameCount=split["frameCount"],
                hosts=[{"name": recall["hosts"][role]["host"]["name"], **row} for role, row in split["hosts"].items()],
                betweenHostsPcmEqual=split["betweenHostsPcmEqual"],
                betweenHostsMaxAbsoluteError=split["betweenHostsMaxAbsoluteError"])
        if "splitPressure" in recall:
            operation = "preset-note-split-pressure"
            pressure = recall["splitPressure"]
            if pressure["scope"] != OPERATIONS[operation]:
                raise ValueError("Unexpected split-instance pressure scope.")
            hosts = [{"name": recall["hosts"][role]["host"]["name"], **row}
                     for role, row in pressure["hosts"].items()]
            diagnostics = [{"code": "REFERENCE.CLAP_PRESSURE_NOT_DELIVERED", "targetId": pressure["targetNoteId"],
                            "projectFrame": pressure["projectFrame"], "host": host["name"],
                            "cause": "No CLAP pressure reached the target instance in the tested route."}
                           for host in hosts if host["status"] == "observed-unavailable"]
            status = ("observed-unavailable" if len(diagnostics) == len(hosts)
                      else "verified-with-loss" if diagnostics else "verified")
            add(operation, status, evidence, targetNoteId=pressure["targetNoteId"],
                projectFrame=pressure["projectFrame"], hosts=hosts, diagnostics=diagnostics)
        if "isolatedGain" in recall:
            operation = "preset-note-isolated-gain"
            gain = recall["isolatedGain"]
            if gain["scope"] != OPERATIONS[operation]:
                raise ValueError("Unexpected isolated output gain scope.")
            add(operation, "verified", evidence, host=recall["hosts"][gain["hostRole"]]["host"]["name"],
                route=gain["route"], deliveredGainStep=gain["deliveredGainStep"],
                sharedInstanceControl=gain["sharedInstanceControl"], matchedAfterReopen=gain["matchedAfterReopen"],
                nativePressureMaxAbsoluteError=gain["nativePressureMaxAbsoluteError"])
        if "isolatedGainPlayback" in recall:
            operation = "preset-note-isolated-gain-playback"
            playback = recall["isolatedGainPlayback"]
            if playback["scope"] != OPERATIONS[operation]:
                raise ValueError("Unexpected isolated output gain playback scope.")
            add(operation, "verified", evidence, host=recall["hosts"][playback["hostRole"]]["host"]["name"],
                frameCount=playback["frameCount"], sampleRateHz=playback["sampleRateHz"],
                identicalPcmAcrossPlaybackRuns=playback["identicalPcmAcrossPlaybackRuns"], runs=playback["runs"])
        if "isolatedGainMaster" in recall:
            operation = "preset-note-isolated-gain-master"
            master = recall["isolatedGainMaster"]
            if master["scope"] != OPERATIONS[operation]:
                raise ValueError("Unexpected isolated gain master and process scope.")
            diagnostics = [{"code": "REFERENCE.PROCESS_STARTUP_RAMP", "targetId": operation, "case": case,
                            "frame": run["process"]["waveformDifferences"][0]["masterFrame"],
                            "differingFrames": run["process"]["differingFrames"],
                            "cause": "The Windows process capture differs from the master during the first block."}
                           for case, run in master["runs"].items()
                           if run["process"]["status"] == "observed-startup-ramp"]
            add(operation, "verified-with-loss", evidence, sampleRateHz=master["sampleRateHz"],
                frameCount=master["auditionFrames"], runs=master["runs"], diagnostics=diagnostics)

    for name, scope in OPERATIONS.items():
        if name not in observed:
            observed[name] = {"status": "unverified", "scope": scope, "evidence": None, "diagnostics": [{
                "code": "REFERENCE.OPERATION_UNVERIFIED", "targetId": name,
                "cause": "This matrix has no replayed evidence for the requested operation and scope.",
            }]}
    return {**header, "operations": {name: observed[name] for name in OPERATIONS}}


def profile_requirement(operation):
    module, family, version, action = (("midi", "OSTF", "6.0.0", "render") if operation in DAWPROJECT_OPERATIONS
                                        else PROFILE_OPERATIONS[operation])
    return {"module": module, "moduleVersion": "1.0.0", "family": family, "version": version, "action": action,
            "featureIds": [f"org.ostf.reference.instrument.{operation}.v1"]}


def check_profile(root, result, operation, profile, offer_id):
    from ostf_sdk import SDK_VERSION, SdkError, check_implementation_offer, inspect_implementation_profile
    from ostf_sdk import inspect_implementation_profile_evidence

    if SDK_VERSION != result["sdkVersion"]:
        raise ValueError("The profile SDK version differs from the matrix SDK version.")
    requirement = profile_requirement(operation)
    request = {"requirements": [requirement]}
    assessment = check_implementation_offer(profile, PROFILE_LIMIT, offer_id, request)
    inspection = inspect_implementation_profile(profile, PROFILE_LIMIT)
    selected = set(assessment["offer"]["claimIds"])
    matching = [claim for claim in inspection["claims"]
                if claim["id"] in selected and claim["module"] == requirement["module"]
                and claim["moduleVersion"] == requirement["moduleVersion"] and requirement["action"] in claim["actions"]
                and requirement["featureIds"][0] in claim["featureIds"]
                and any(family["family"] == requirement["family"] and requirement["version"] in family["versions"]
                        for family in claim["families"])]
    observation = result["operations"][operation]
    evidence = observation["evidence"]
    cited, linked, findings = [], [], []
    supplied = None
    for claim in matching:
        for index, reference in enumerate(claim["evidence"]):
            if reference["recordType"] != "external-report" or reference["recordId"] != operation:
                continue
            entry = {"claimId": claim["id"], "evidenceIndex": index}
            cited.append(entry)
            if evidence is None:
                continue
            if supplied is None:
                if evidence["byteLength"] > PROFILE_LIMIT:
                    raise ValueError("The replayed evidence report exceeds the profile evidence byte limit.")
                with (root / evidence["path"]).open("rb") as stream:
                    supplied = stream.read(PROFILE_LIMIT + 1)
                if len(supplied) != evidence["byteLength"]:
                    raise ValueError("The replayed evidence report changed while checking the profile.")
            try:
                verified = inspect_implementation_profile_evidence(profile, PROFILE_LIMIT, claim["id"], index,
                                                                   supplied, PROFILE_LIMIT)
            except SdkError as error:
                if error.diagnostic.code != "SDK.STALE_ARTIFACT":
                    raise
                findings.append({**entry, "code": error.diagnostic.code, "targetId": operation,
                                 "cause": "The declaration cites different report bytes from the replayed observation."})
                continue
            identity = verified["reportIdentity"].as_dict()
            if identity["sha256"] != evidence["sha256"]:
                raise ValueError("The replayed evidence hash changed while checking the profile.")
            linked.append({**entry, "status": verified["status"], "report": identity})
    if not matching:
        status = "feature-not-offered"
    elif linked:
        status = "linked-observation"
    elif cited:
        status = "cited-evidence-unmatched"
    else:
        status = "unlinked-observation"
    return {
        "profile": inspection["original"].identify().as_dict(),
        "implementationId": inspection["implementationId"], "implementationVersion": inspection["implementationVersion"],
        "offerId": offer_id, "request": request, "preflightStatus": assessment["status"],
        "preflightFindings": assessment["findings"], "featureClaimIds": [claim["id"] for claim in matching],
        "comparison": {"status": status, "observedStatus": observation["status"], "linkedEvidence": linked,
                       "findings": findings},
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("matrix", type=Path)
    parser.add_argument("--npm", type=Path, help="Installed npm SDK directory")
    parser.add_argument("--python-site", type=Path, help="Installed Python SDK directory")
    parser.add_argument("--operation", choices=(*OPERATIONS, *DAWPROJECT_OPERATIONS))
    parser.add_argument("--archive-sha256", help="Reviewed OSTFP SHA-256 for the preset-native-state-recall observation")
    parser.add_argument("--dawproject-acceptance-bundle", action="store_true",
                        help="Read DAWproject operations from an extracted SDK adoption bundle instead of a matrix")
    parser.add_argument("--profile", type=Path, help="Implementation Profile 1.0 document")
    parser.add_argument("--offer", help="Explicit offer ID in the supplied profile")
    parser.add_argument("--compare-isolated-gain", type=Path, metavar="OTHER_MATRIX",
                        help="Replay and compare isolated offline gain captures from two operating systems")
    args = parser.parse_args()
    if args.archive_sha256 is not None and (args.operation != RECALL_OPERATION
            or args.dawproject_acceptance_bundle or not re.fullmatch(r"[0-9a-f]{64}", args.archive_sha256)):
        parser.error("--archive-sha256 requires --operation preset-native-state-recall and a lowercase SHA-256.")
    if (args.profile or args.offer) and not (args.profile and args.offer and args.operation):
        parser.error("Profile comparison requires --profile, --offer and --operation.")
    if args.compare_isolated_gain and any((args.npm, args.operation, args.profile, args.offer)):
        parser.error("--compare-isolated-gain is a standalone comparison mode.")
    if args.dawproject_acceptance_bundle and (args.compare_isolated_gain or args.npm):
        parser.error("DAWproject bundle replay does not take an npm directory or a second matrix.")
    operations = DAWPROJECT_OPERATIONS if args.dawproject_acceptance_bundle else OPERATIONS
    if args.operation and args.operation not in operations:
        parser.error("The requested operation does not belong to the selected evidence source.")
    try:
        root = args.matrix.resolve(strict=True)
        if args.compare_isolated_gain:
            result = compare_isolated_gain(root, args.compare_isolated_gain.resolve(strict=True), args.python_site)
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "matched" else 1
        if args.dawproject_acceptance_bundle:
            if args.python_site is not None:
                sys.path.insert(0, str(args.python_site.resolve(strict=True)))
            result = query_dawproject_acceptance(root)
        else:
            result = query(root, args.npm, args.python_site, reviewed_recall_sha256=args.archive_sha256)
        if args.archive_sha256 is not None and result["operations"][RECALL_OPERATION]["status"] == "unverified":
            result["operations"] = {RECALL_OPERATION: result["operations"][RECALL_OPERATION]}
            print(json.dumps(result, indent=2))
            return 1
        if args.profile:
            if args.python_site is not None:
                sys.path.insert(0, str(args.python_site.resolve(strict=True)))
            with args.profile.open("rb") as stream:
                profile = stream.read(PROFILE_LIMIT + 1)
            result["operations"][args.operation]["declaration"] = check_profile(
                root, result, args.operation, profile, args.offer,
            )
        if args.operation:
            result["operations"] = {args.operation: result["operations"][args.operation]}
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not query instrument evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    sys.exit(main())
