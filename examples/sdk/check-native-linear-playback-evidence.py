# SPDX-License-Identifier: MIT
"""Replay 96 kHz native gain and rate-converted capture evidence from retained inputs."""

import argparse
from importlib import import_module
import json
from pathlib import Path
import wave

from ostf_sdk import SDK_VERSION, inspect_edition_ostfp
from ostf_sdk import validation
from ostfp_handoff_preview import LIMITS, digest
from preset_map_inputs import read_bounded


FIXTURES = import_module("check-ostfp-handoff")
PLAYBACK = import_module("check-native-linear-gain-playback")
RECEIVER = import_module("receive-retained-effect")
CAPTURE_BYTES = 96000 * 10 * PLAYBACK.FRAME_BYTES
NATIVE_PROJECT_BYTES = 8 * 1024 * 1024


def verify(directory, retain=None):
    if not callable(getattr(validation, "preflight_edition_ostfp", None)):
        raise ValueError("Native linear playback evidence requires the development SDK preflight_edition_ostfp API.")
    files = {}

    def read(name, limit=65536):
        data = read_bounded(directory / name, limit)
        files[name] = data
        return data

    archive = read("source.ostfp", LIMITS.max_archive_bytes)
    receipt = read("receipt.json")
    recorded = json.loads(read("capture.json"))
    native_project = read("native-project", NATIVE_PROJECT_BYTES)
    if not native_project or digest(native_project) != recorded["nativeProjectSha256"]:
        raise ValueError("The retained native project differs from the capture record.")
    mapping = json.loads(read("automation-map.json", 4096))
    inventory = read("scan.json", RECEIVER.inventory_contract.INVENTORY_LIMIT)
    plan, state = RECEIVER.prepare(archive, receipt, recorded["receiptSha256"], inventory,
                                   select_native=True, automation_mapping=mapping)
    if state is None or plan != json.loads(read("plan.json")):
        raise ValueError("The native gain plan does not replay from the retained archive and receipt.")
    reference = FIXTURES.native_gain_reference_96k(inspect_edition_ostfp(archive, LIMITS))
    if (plan["sampleRateHz"] != reference["sampleRateHz"]
            or plan["automationPlan"]["segments"] != reference["automationPlan"]["segments"]
            or reference != json.loads(read("native-reference.json"))):
        raise ValueError("The authored reference differs from the archived gain plan.")
    exports = PLAYBACK.verify_exports(reference, read("before.wav", CAPTURE_BYTES),
                                      read("reopened.wav", CAPTURE_BYTES))
    callback = read("callback.f32le", CAPTURE_BYTES)
    callbacks, (left, right) = PLAYBACK.verify_callbacks(reference, json.loads(read("trace.json", 262144)), callback)
    endpoint = json.loads(read("endpoint-control.json"))
    if (endpoint["status"] != "observed" or endpoint["channels"] != 2
            or endpoint["sampleRateHz"] != reference["sampleRateHz"]
            or endpoint["endpointMixRateHz"] != 48000 or endpoint["sharedModeRateConversion"] is not True
            or endpoint["preparedPcmMatched"] is not True):
        raise ValueError("Expected the separate 96 kHz shared-format conversion control.")
    trace = json.loads(read("packet-clock.json", 1_048_576))
    if trace["sampleRateHz"] != reference["sampleRateHz"]:
        raise ValueError("The process capture rate differs from the native reference rate.")
    captured = read("loopback.f32le", CAPTURE_BYTES)
    packet_clock = PLAYBACK.PACKETS
    observed = packet_clock.inspect(trace, captured, [recorded["captureStartFrame"]])
    alignment, = observed["anchors"]
    compared = packet_clock.compare_master(trace, captured, alignment, callback, left, (left, right),
                                          require_continuity=True)
    if (compared["comparedFrames"] != callbacks["activeFrames"]
            or compared["continuity"]["issueCodes"] != ["master-window-differing-pcm"]):
        raise ValueError("The capture must cover the active window and reproduce the PCM refusal alone.")
    if retain is not None:
        retain.mkdir()
        for name, payload in files.items():
            (retain / name).write_bytes(payload)
    return {
        "scope": "native-linear-gain-and-shared-format-capture-control",
        "sdkVersion": SDK_VERSION,
        "host": recorded["host"],
        "archiveIdentity": reference["archiveIdentity"],
        "receiptSha256": digest(receipt),
        "settingsSha256": digest(state),
        "exports": exports,
        "callbacks": callbacks,
        "capture": {"status": "refused", "issueCodes": compared["continuity"]["issueCodes"],
                    "comparedFrames": compared["comparedFrames"], "differingFrames": compared["differingFrames"],
                    "unobservedMasterRanges": compared["unobservedMasterRanges"]},
        "separateEndpointControl": {"clientSampleRateHz": endpoint["sampleRateHz"],
                                    "endpointMixRateHz": endpoint["endpointMixRateHz"],
                                    "sharedModeRateConversion": endpoint["sharedModeRateConversion"]},
        "inputSha256": {name: digest(payload) for name, payload in files.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.directory, args.retain), indent=2))
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
