# SPDX-License-Identifier: MIT
"""Map a saved Bank/Program to an explicitly authorized external SoundFont preset."""

import argparse
from importlib import import_module
import json
from pathlib import Path
import platform
from struct import pack
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError, inspect_edition_ostfp
from preset_map_inputs import read_bounded

patch = import_module("check-midi-patch-map")
receiver = import_module("check-mpe-fluidsynth")
ASSET = "mpe-external-soundfont"
RENDERER = ("soundfont2", "local-soundfont-receiver")
DESTINATION = {"bank": 3, "program": 42}


def prepare_saved_map(project, mapping, asset):
    if mapping["format"] != "OSTF-Reference-Instrument-Patch-Map-1":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported reference patch map.", pointer="/map.json/format")
    entry, = mapping["entries"]
    destination = entry["destination"]
    target = {"format": destination["renderer"]["kind"], "pluginId": destination["renderer"]["id"],
              "stateId": destination["asset"]["manifestId"], "sha256": destination["asset"]["sha256"],
              "bank": destination["preset"]["bank"], "program": destination["preset"]["program"]}
    if (type(target["bank"]) is not int or not 0 <= target["bank"] <= 16383
            or type(target["program"]) is not int or not 0 <= target["program"] <= 127):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid receiving bank or preset.", pointer="/map.json/entries/0/destination/preset")
    return patch.prepare_patch(project, mapping["planId"], mapping["visitId"], [(entry["selection"], target)],
                               {RENDERER}, {ASSET: asset})


def audition(synth, font, target):
    trace = [(0, [0x91, 69, 80]), (4096, [0x81, 69, 0])]
    left, right = synth.render(font, trace, bank=target["bank"], program=target["program"])
    if receiver.peak(left[:4096]) <= 0 or receiver.peak(left[5120:]) > 1e-7 or receiver.peak(right) > 1e-7:
        raise AssertionError("The host did not play and release the mapped preset in isolation.")
    return pack(f"<{receiver.FRAMES * 2}f", *left, *right)


def reopen_saved(directory, library, output):
    report_bytes = read_bounded(directory / "report.json", 65_536)
    expected = json.loads(report_bytes)
    map_bytes = read_bounded(directory / "map.json", 65_536)
    archive = read_bounded(directory / "external-instrument.ostfp", patch.LIMITS.max_archive_bytes)
    asset = read_bounded(directory / "instrument.sf2", patch.LIMITS.max_expanded_bytes)
    for name, actual, saved in (
        ("map.json", patch.digest(map_bytes), expected["mapSha256"]),
        ("external-instrument.ostfp", patch.digest(archive), expected["archiveSha256"]),
        ("instrument.sf2", patch.digest(asset), expected["external"]["declaredSha256"]),
        ("receiverLibrary", patch.digest(library.read_bytes()), expected["receiverLibrarySha256"]),
    ):
        if actual != saved:
            raise SdkError("SDK.STALE_ARTIFACT", "Saved receiver input differs from its recorded identity.", pointer=f"/{name}")
    project = inspect_edition_ostfp(archive, patch.LIMITS, external_assets={ASSET: asset})
    decision = prepare_saved_map(project, json.loads(map_bytes), asset)
    score_sha = patch.digest(project.score.original.copy_bytes())
    if decision != expected["prepared"] or decision["target"] is None or score_sha != expected["scoreSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The reopened Visit or receiver selection differs from the saved decision.",
                       pointer="/prepared")
    with TemporaryDirectory(prefix="ostf-patch-replay-", dir=output.parent) as staging:
        font = Path(staging) / "instrument.sf2"
        font.write_bytes(asset)
        playback = audition(receiver.FluidSynth(library), font, decision["target"])
    pcm_sha = patch.digest(playback)
    if pcm_sha != expected["pcmSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The reopened preset produced different Float32 PCM.", pointer="/pcmSha256")
    result = {"basis": "saved-reference-receiver", "sdkVersion": SDK_VERSION,
              "savedReportSha256": patch.digest(report_bytes), "archiveSha256": patch.digest(archive),
              "mapSha256": patch.digest(map_bytes), "scoreSha256": score_sha, "prepared": decision, "pcmSha256": pcm_sha}
    output.mkdir()
    (output / "channel-major.f32le").write_bytes(playback)
    (output / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Explicit MIDI-entry OSTFP, or a saved receiver directory in replay mode")
    parser.add_argument("library", type=Path, help="Trusted FluidSynth shared library")
    parser.add_argument("output", type=Path, help="New directory for the map and observed output")
    parser.add_argument("--replay-saved", action="store_true", help="Reopen a saved reference receiver selection")
    args = parser.parse_args()
    library = args.library.resolve(strict=True)
    if args.replay_saved:
        try:
            result = reopen_saved(args.source, library, args.output.resolve())
        except SdkError as error:
            parser.exit(1, json.dumps({"code": error.diagnostic.code, "cause": error.diagnostic.message,
                                       "pointer": error.pointer}) + "\n")
        except (KeyError, TypeError, ValueError):
            parser.exit(1, json.dumps({"code": "SDK.INVALID_STRUCTURE",
                                       "cause": "Invalid saved reference receiver data."}) + "\n")
        print(json.dumps(result, indent=2))
        return
    with args.source.open("rb") as source_file:
        source = source_file.read(patch.LIMITS.max_archive_bytes + 1)
    asset = receiver.test_soundfont(**DESTINATION)
    archive, asset_check = receiver.authorize_soundfont(source, asset)
    project = inspect_edition_ostfp(archive, patch.LIMITS, external_assets={ASSET: asset})
    vectors = json.loads(Path(__file__).with_name("midi-patch-vectors.json").read_bytes())
    plan_id, visit_id, selection = vectors["planId"], vectors["visitId"], vectors["selection"]
    mapping = {
        "format": "OSTF-Reference-Instrument-Patch-Map-1", "planId": plan_id, "visitId": visit_id,
        "entries": [{"selection": selection, "destination": {
            "renderer": {"kind": RENDERER[0], "id": RENDERER[1]},
            "asset": {"manifestId": ASSET, "sha256": patch.digest(asset)},
            "preset": DESTINATION,
        }}],
    }
    map_bytes = json.dumps(mapping, separators=(",", ":")).encode("utf-8")
    prepared = prepare_saved_map(project, json.loads(map_bytes), asset)
    refused = patch.prepare_patch(project, plan_id, visit_id, [], {RENDERER}, {ASSET: asset})
    if prepared["selection"] != selection or prepared["target"] is None or prepared["diagnostic"] is not None:
        raise AssertionError(prepared)
    if refused["diagnostic"]["code"] != "REFERENCE.PATCH_MAP_MISSING" or refused["target"] is not None:
        raise AssertionError(refused)
    args.output.mkdir()
    font = args.output.resolve() / "instrument.sf2"
    font.write_bytes(asset)
    synth = receiver.FluidSynth(library)
    playback = audition(synth, font, prepared["target"])
    # A valid asset digest does not imply that the requested bank and preset exist.
    direct_bank = selection["bankMsb"] * 128 + selection["bankLsb"]
    direct_program = selection["program"]
    try:
        with synth.open(font, direct_bank, direct_program):
            raise AssertionError("The source Bank/Program was unexpectedly available in the receiving sound bank.")
    except RuntimeError as error:
        if "fluid_synth_program_select refused" not in str(error):
            raise
    (args.output / "channel-major.f32le").write_bytes(playback)
    if font.read_bytes() != asset or args.source.read_bytes() != source or project.original.copy_bytes() != archive:
        raise AssertionError("Preset preparation or audition changed an input.")
    report = {
        "sdkVersion": SDK_VERSION, "os": platform.system(), "architecture": platform.machine(),
        "receiverVersion": synth.lib.fluid_version_str().decode("ascii"), "receiverLibrarySha256": patch.digest(library.read_bytes()),
        "archiveSha256": patch.digest(archive), "scoreSha256": patch.digest(project.score.original.copy_bytes()),
        "sourceArchiveSha256": patch.digest(source), "mapSha256": patch.digest(map_bytes),
        "external": asset_check, "prepared": prepared, "unmapped": refused,
        "unavailablePreset": {"code": "REFERENCE.PATCH_PRESET_UNAVAILABLE", "targetId": ASSET,
                              "eventId": refused["diagnostic"]["eventId"], "sourceTick": refused["diagnostic"]["sourceTick"],
                              "bank": direct_bank, "program": direct_program,
                              "cause": "The authorized receiver asset has no preset at the source Bank and Program."},
        "sampleRateHz": receiver.RATE,
        "frames": receiver.FRAMES, "pcmSha256": patch.digest(playback),
    }
    (args.output / "external-instrument.ostfp").write_bytes(archive)
    (args.output / "map.json").write_bytes(map_bytes)
    (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
