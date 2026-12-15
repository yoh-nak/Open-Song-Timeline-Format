# SPDX-License-Identifier: MIT
"""Compare file fidelity and callback delivery as separate observed boundaries."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path

file_reopen = import_module("check-addressed-ump-file-reopen")
delivery = import_module("check-addressed-note-ump-capture")
ump = file_reopen.ump
read = file_reopen.native.read_bounded


def replay(file_capture, contrast_capture, callback_captures):
    saved = file_reopen.replay_capture(file_capture, detailed=True)
    clip = read(file_capture / "source.midi2", 4096)
    expected = ump.read_clip(clip)
    contrast = delivery.replay_contrast(contrast_capture)
    if ump.read_clip(read(contrast_capture / "intent.midi2", 4096), allow_legacy_capture_clock=True) != expected:
        raise ValueError("The file and contrast captures contain different intended packet sequences.")

    callbacks = []
    for folder in callback_captures:
        recorded = json.loads(read(folder / "report.json", 65536))
        trace = json.loads(read(folder / "notes-0.json", 256000))
        result = delivery.inspect(expected, trace, folder / "notes-0.f32", callback_origin=0)
        result.update(scope="callback-render-only", callbackOrigin=0, clip=saved["source"])
        if json.loads(json.dumps(result)) != recorded or result["status"] != "matched":
            raise ValueError("The reference callback differs from its recording or intended notes.")
        callbacks.append(result)
    first, second = callbacks
    if (first["callbackCount"] == second["callbackCount"]
            or first["pcm"]["identity"] != second["pcm"]["identity"]):
        raise ValueError("Expected different callback partitions with identical aligned audio.")

    return {
        "source": saved["source"],
        "fileExport": {"status": saved["status"], "losslessAudition": saved["losslessAudition"],
                       "reopened": saved["reopened"]["identity"],
                       "pressureControl": saved["pressureControl"],
                       "diagnostics": saved["reopened"]["diagnostics"],
                       "packetDiagnostics": saved["reopened"]["packetDiagnostics"]},
        "referenceCallback": {"scope": "callback-render-only", "status": "matched",
                              "callbackCounts": [row["callbackCount"] for row in callbacks],
                              "pcm": first["pcm"]["identity"], "packetCount": len(expected)},
        "independentCallback": {"status": contrast["independent"]["status"],
                                "scope": "separate-retained-absent-delivery-control",
                                "intent": contrast["clip"], "project": contrast["project"],
                                "diagnostics": contrast["independent"]["reopened"]["diagnostics"]},
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("file_capture", type=Path)
    parser.add_argument("contrast_capture", type=Path)
    parser.add_argument("callback_captures", type=Path, nargs=2)
    args = parser.parse_args()
    try:
        print(json.dumps(replay(args.file_capture, args.contrast_capture, args.callback_captures), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not compare addressed UMP boundaries: {error}\n")


if __name__ == "__main__":
    main()
