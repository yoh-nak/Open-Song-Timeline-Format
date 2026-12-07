"""Stage a native AU detector gain edit or recheck the saved captures offline."""

import argparse
from io import BytesIO
import json
from math import log10
from pathlib import Path
import struct
import subprocess
from zipfile import ZipFile

from au_sidechain_reference_adapter import reopen
from check_au_sidechain_evidence import identity, verify_capture_files
from native_plugin_state_package import LIMITS, PRODUCTION
from ostf_sdk import inspect_edition_ostfp, replace_ostfp_sidechain_gain


HERE = Path(__file__).resolve().parent
HALF_GAIN_DB = 20 * log10(0.5)
EDITED_SAMPLES = (0.09375, -0.0625, 0.25, -0.21875)


def verify_saved_edit(reference, output):
    original = verify_capture_files(reference)
    after_dir, restored_dir = output / "after-save", output / "original-reopen"
    edited = verify_capture_files(after_dir)
    restored = verify_capture_files(restored_dir)
    archive = (reference / "project.ostfp").read_bytes()
    if identity(archive) != original["archive"] or restored["archive"] != original["archive"]:
        raise ValueError("The reference and original reopen must have the same archive identity")
    after_bytes = (after_dir / "project.ostfp").read_bytes()
    if identity(after_bytes) != edited["archive"]:
        raise ValueError("The edited OSTFP changed during verification")
    with (ZipFile(BytesIO(archive)) as before, ZipFile(BytesIO(after_bytes)) as after,
          ZipFile(output / "javascript-candidate.ostfp") as javascript):
        if not sorted(before.namelist()) == sorted(after.namelist()) == sorted(javascript.namelist()):
            raise ValueError("ZIP member paths changed during the edit")
        changed = {name for name in before.namelist() if before.read(name) != after.read(name)}
        if changed != {"manifest.json", PRODUCTION}:
            raise ValueError("The gain edit changed unexpected ZIP members")
        if any(javascript.read(name) != after.read(name) for name in after.namelist()):
            raise ValueError("The TypeScript and Python candidates differ")
        saved_production = json.loads(before.read(PRODUCTION))
        route, = [row for row in saved_production["sidechainConnections"] if row["id"] == original["routeId"]]
        if route["gainDb"] != 0:
            raise ValueError("The original reference detector gain must be zero dB")
        route["gainDb"] = HALF_GAIN_DB
        if json.loads(after.read(PRODUCTION)) != saved_production:
            raise ValueError("Only the selected saved connection gain may change")
        manifest = json.loads(before.read("manifest.json"))
        document, = [item for item in manifest["documents"] if item["path"] == PRODUCTION]
        document["sha256"] = identity(after.read(PRODUCTION))["sha256"]
        if json.loads(after.read("manifest.json")) != manifest:
            raise ValueError("Only the Production digest may change in the Manifest")

    for field in ("device", "detectorPort", "routeId", "program", "detector"):
        if edited[field] != original[field]:
            raise ValueError(f"The edited capture's {field} differs from the reference")
    if {**restored, "capture": original["capture"]} != original:
        raise ValueError("Reopening the original did not reproduce its route and source identities")
    pcm = (after_dir / "capture.f32le").read_bytes()
    if any(edited["capture"][key] != value for key, value in identity(pcm).items()):
        raise ValueError("The edited capture changed during verification")
    if struct.unpack("<4f", pcm) != EDITED_SAMPLES:
        raise ValueError("The edited capture does not match the expected output")
    return edited["capture"]["frames"]


def check(probe, reference, output):
    original = verify_capture_files(reference)
    original_path = reference / "project.ostfp"
    archive = original_path.read_bytes()
    if identity(archive) != original["archive"]:
        raise ValueError("The reference changed before the edit")
    source = inspect_edition_ostfp(archive, LIMITS)
    route_id = original["routeId"]
    channel, device = original["device"]["channelId"], original["device"]["deviceId"]
    edited = replace_ostfp_sidechain_gain(archive, source.original.identify(), LIMITS, route_id, device, HALF_GAIN_DB).copy_bytes()

    output.mkdir()
    js_candidate = output / "javascript-candidate.ostfp"
    subprocess.run(["node", HERE / "edit-sidechain-gain.mjs", original_path, js_candidate, route_id, device, str(HALF_GAIN_DB)],
                   check=True, timeout=30)

    for phase, data in (("after-save", edited), ("original-reopen", archive)):
        folder = output / phase
        folder.mkdir()
        saved = folder / "project.ostfp"
        saved.write_bytes(data)
        reopen(probe, saved, folder / "capture.f32le", folder / "observation.json", channel, device)
        if saved.read_bytes() != data:
            raise ValueError("The AU reference host changed the archive while reopening")
    return verify_saved_edit(reference, output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", nargs="?", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path, help="directory for the edited and original reopen evidence")
    parser.add_argument("--verify", action="store_true", help="verify existing evidence without opening an AU")
    args = parser.parse_args()
    if args.verify:
        if args.probe is not None:
            parser.error("--verify uses only reference and output directories")
        frames = verify_saved_edit(args.reference, args.output)
    else:
        if args.probe is None:
            parser.error("a native AU probe is required when generating evidence")
        frames = check(args.probe.resolve(strict=True), args.reference, args.output)
    print(f"Verified the shared AU gain edit and {frames} audio frames from each reopen.")
