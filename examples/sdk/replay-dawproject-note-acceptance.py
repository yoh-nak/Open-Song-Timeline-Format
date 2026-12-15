# SPDX-License-Identifier: MIT
"""Replay the retained DAWproject note delivery and sample-accurate refusal."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path

DELIVERY = import_module("check-dawproject-note-delivery")


def replay(root):
    clap = DELIVERY.verify(root / "clap/reopen", root / "clap/delivery", compare_pcm=True)
    if clap["status"] != "matched" or not clap["pcm"]["phases"]["after"]["exact"]:
        raise ValueError("Expected an exact two-host CLAP gate and PCM replay")

    vst3 = DELIVERY.verify(root / "vst3/reopen", root / "vst3/delivery")
    primary = vst3["hosts"]["primary"]
    if (vst3["dawproject"] != clap["dawproject"] or vst3["pitch"] != clap["pitch"]
            or primary["protocol"] != "vst3" or primary.get("requiredProcessMode") != 2
            or vst3["status"] != "mismatch"):
        raise ValueError("Expected the offline VST3 refusal for the same DAWproject and pitch")
    for phase, row in primary["phases"].items():
        timing = [item for item in row["diagnostics"] if item["code"] == "vst3-note-on-frame"]
        modes = [item for item in row["diagnostics"] if item["code"] == "vst3-process-mode"]
        if (len(timing) != 1 or timing[0]["expected"] != 0 or timing[0]["actual"] != 1
                or len(modes) != len(row["traceSha256"]) or any(mode["actual"] != [0] for mode in modes)
                or len(row["diagnostics"]) != len(timing) + len(modes)
                or vst3["hosts"]["peer"]["phases"][phase]["status"] != "matched"):
            raise ValueError(f"{phase}: did not reproduce the recorded onset and process-mode differences")
    return {"sdkVersion": DELIVERY.EXPORT.SDK_VERSION, "clapReplay": clap, "vst3ExpectedRefusal": vst3}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(replay(args.capture), indent=2))
    except (KeyError, OSError, TypeError, ValueError, DELIVERY.EXPORT.SdkError) as error:
        parser.exit(1, f"{error}\n")
