"""Stage a saved AU detector gain edit in both SDKs and verify native reopening."""

import argparse
from io import BytesIO
import json
from math import log10
from pathlib import Path
import struct
import subprocess
from zipfile import ZipFile

from au_sidechain_reference_adapter import reopen
from check_au_sidechain_evidence import verify_capture_files
from native_plugin_state_package import LIMITS, PRODUCTION
from ostf_sdk import inspect_edition_ostfp, replace_ostfp_sidechain_gain


HERE = Path(__file__).resolve().parent


def check(probe, reference, output):
    original = verify_capture_files(reference)
    original_path = reference / "project.ostfp"
    archive = original_path.read_bytes()
    source = inspect_edition_ostfp(archive, LIMITS)
    gain = 20 * log10(0.5)
    route_id = original["routeId"]
    channel, device = original["device"]["channelId"], original["device"]["deviceId"]
    edited = replace_ostfp_sidechain_gain(archive, source.original.identify(), LIMITS, route_id, device, gain).copy_bytes()

    output.mkdir()
    js_candidate = output / "javascript-candidate.ostfp"
    subprocess.run(["node", HERE / "edit-sidechain-gain.mjs", original_path, js_candidate, route_id, device, str(gain)],
                   check=True, timeout=30)
    with ZipFile(BytesIO(archive)) as before, ZipFile(BytesIO(edited)) as after, ZipFile(js_candidate) as javascript:
        assert set(before.namelist()) == set(after.namelist()) == set(javascript.namelist())
        assert {name for name in before.namelist() if before.read(name) != after.read(name)} == {"manifest.json", PRODUCTION}
        assert all(javascript.read(name) == after.read(name) for name in after.namelist())
        saved_production = json.loads(before.read(PRODUCTION))
        route, = [row for row in saved_production["sidechainConnections"] if row["id"] == route_id]
        assert route["gainDb"] == 0
        route["gainDb"] = gain
        assert json.loads(after.read(PRODUCTION)) == saved_production

    for phase, data in (("after-save", edited), ("original-reopen", archive)):
        folder = output / phase
        folder.mkdir()
        saved = folder / "project.ostfp"
        saved.write_bytes(data)
        reopen(probe, saved, folder / "capture.f32le", folder / "observation.json", channel, device)
        assert saved.read_bytes() == data
        observed = verify_capture_files(folder)
        for field in ("device", "detectorPort", "routeId", "program", "detector"):
            assert observed[field] == original[field], field
        if phase == "after-save":
            assert struct.unpack("<4f", (folder / "capture.f32le").read_bytes()) == (0.09375, -0.0625, 0.25, -0.21875)
        else:
            assert {**observed, "capture": original["capture"]} == original
    print("Both SDKs saved the same AU detector gain edit. Fresh AU reopens matched the edited and original audio.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path, help="new directory for the edited and original reopen evidence")
    args = parser.parse_args()
    check(args.probe.resolve(strict=True), args.reference, args.output)
