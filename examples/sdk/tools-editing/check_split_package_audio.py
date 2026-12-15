# SPDX-License-Identifier: MIT
"""Capture or verify a split-notes transaction beside a bound PCM region."""

from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
from struct import pack
import subprocess
import sys
import wave
from zipfile import ZipFile

from check import (
    CHECKPOINT_FILE, HOSTS, check_edited_score, check_sqlite_checkpoint, check_wire, expected_wire,
    fixture_selection, read_artifact, read_wire, sha256,
)
from check_companion_edits import check_archive
from check_native_note_split import verify as verify_native_split
from check_sidechain_daw_wave import host_artifact_identity
from companion_edit_fixtures import write_routing_package
from host import FEATURE, HOST, LIMITS, SqliteProject, capture_proposal_input, open_score, run, sdk, stage


OPERATION = "split-notes"
CASES = {
    "preview": ("previewed", [0, 0, 0]),
    "preview-apply": ("committed-and-undone", [0, 1, 0]),
    "preview-stale": ("stale", [0, 0, 0]),
}


def source_wave(offset):
    data = BytesIO()
    with wave.open(data, "wb") as output:
        output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        output.writeframes(b"".join(pack("<h", (frame * 257 + offset) % 32749 - 16374)
                                    for frame in range(24032)))
    return data.getvalue()


def configuration(mode):
    return fixture_selection(OPERATION, mode, native=False)


def capture(folder, javascript=False, vst3=None):
    folder.mkdir()
    source = folder / "source.ostfp"
    rival = folder / "concurrent.ostfp"
    write_routing_package(source, instrumental=True, audio=source_wave(0))
    write_routing_package(rival, instrumental=True, audio=source_wave(1))
    with ZipFile(source) as archive:
        (folder / "native-audio.wav").write_bytes(archive.read("assets/retained.wav"))
    capture_host(folder, source, rival, "py")
    if javascript:
        (folder / "javascript").mkdir()
        capture_host(folder / "javascript", source, rival, "js")
    if vst3:
        directory = folder / "vst3"
        directory.mkdir()
        capture_host(directory, source, rival, "py", vst3)
        (directory / "implementation.json").write_text(json.dumps(vst3_identity(vst3), indent=2), encoding="utf-8")


def vst3_identity(paths):
    return {name: host_artifact_identity(path) for name, path in zip(("loader", "module"), paths, strict=True)}


def capture_host(folder, source, rival, host, vst3=None):
    for mode in CASES:
        output = folder / mode
        output.mkdir()
        working = output / "working.ostfp"
        working.write_bytes(read_artifact(source))
        selection = configuration(mode)
        if vst3:
            selection["native"] = [str(path) for path in vst3]
        else:
            selection["stdioToolCommand"] = [sys.executable, str(Path(__file__).with_name("tool.py"))]
        selection["recordDescription"] = True
        if mode == "preview-stale":
            selection["concurrent"] = str(rival)
        if host == "py":
            receipt = {}
            database = SqliteProject(output) if vst3 else None
            receipt["status"] = run(working, selection, output, receipt, database)
        else:
            config = output / "selection.json"
            config.write_text(json.dumps(selection), encoding="utf-8")
            receipt = read_wire(subprocess.check_output([*HOSTS[host], working, config, output], timeout=35))
        (output / "result.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")


def audio_placement(package):
    project = sdk.inspect_native_ostfp_candidate(package, LIMITS)
    media = project.resolve_resource("production.json", "productionAsset", "retained-wave").copy_bytes()
    return media, project.inspect_native_audio_region_placement("retained-region", 4096)


def verify(folder, javascript=False, vst3=None):
    source = folder / "source.ostfp"
    original, rival = (read_artifact(folder / name) for name in ("source.ostfp", "concurrent.ostfp"))
    score = open_score(source, original)
    original_media, placement = audio_placement(original)
    rival_media, rival_placement = audio_placement(rival)
    assert original_media == source_wave(0) == read_artifact(folder / "native-audio.wav")
    assert rival_media == source_wave(1) and rival_media != original_media
    assert placement == rival_placement and open_score(source, rival) == score
    assert (placement.sample_rate_hz, placement.source_start_frame) == (48000, 19)
    with ZipFile(BytesIO(original)) as before, ZipFile(BytesIO(rival)) as after:
        assert sorted(before.namelist()) == sorted(after.namelist())
        assert {name for name in before.namelist() if before.read(name) != after.read(name)} == {
            "manifest.json", "production.json", "assets/retained.wav",
        }
        production = json.loads(before.read("production.json"))
        next(asset for asset in production["assets"] if asset["id"] == "retained-wave")["sha256"] = sha256(rival_media)
        assert production == json.loads(after.read("production.json"))
        manifest = json.loads(before.read("manifest.json"))
        next(asset for asset in manifest["assets"] if asset["id"] == "retained-wave-member")["sha256"] = sha256(rival_media)
        manifest["documents"][0]["sha256"] = sha256(after.read("production.json"))
        assert manifest == json.loads(after.read("manifest.json"))

    description = read_artifact(folder / "preview" / "description.json")
    summaries = {}
    for host, location in (("py", folder), ("js", folder / "javascript")):
        if host == "js" and not javascript:
            continue
        summaries[host] = verify_host(location, host, source, original, rival, score, description, original_media, placement)
    vst3_report = {}
    if vst3:
        location = folder / "vst3"
        binaries = vst3_identity(vst3)
        assert binaries == json.loads(read_artifact(location / "implementation.json"))
        native_description = read_artifact(location / "preview" / "description.json")
        statuses = verify_host(location, "py", source, original, rival, score, native_description,
                               original_media, placement, sqlite=True)
        for mode in CASES:
            proposal = read_wire(read_artifact(location / mode / "proposal.json"))
            assert proposal == read_wire(read_artifact(folder / mode / "proposal.json")), mode
            assert read_artifact(location / mode / "preview.ostfp") == read_artifact(folder / mode / "preview.ostfp"), mode
        vst3_report["vst3"] = {
            "binaries": binaries, "descriptorSha256": sha256(native_description),
            "statuses": statuses, "finalCheckpointRevisions": {"preview": 1, "preview-apply": 3, "preview-stale": 2},
        }
    return {"sdkVersion": sdk.SDK_VERSION, "operation": OPERATION, "statuses": summaries["py"],
            **({"javascriptStatuses": summaries["js"]} if javascript else {}),
            **vst3_report,
            "regionId": placement.region_id, "sampleRateHz": placement.sample_rate_hz,
            "sourceStartFrame": placement.source_start_frame, "sourceFrameCount": placement.source_frame_count,
            "timelineStartFrame": placement.start.sample_frame, "timelineEndFrame": placement.end.sample_frame}


def verify_host(folder, host, source, original, rival, score, description, original_media, placement, *, sqlite=False):
    descriptor = sdk.parse_draft_tool_description(description)
    core = json.loads(score)
    statuses = {}
    for mode, (status, depths) in CASES.items():
        output = folder / mode
        receipt = json.loads(read_artifact(output / "result.json"))
        assert receipt["status"] == status and receipt["undoDepth"] == depths, mode
        statuses[mode] = status
        selection = configuration(mode)
        assert read_artifact(output / "description.json") == description, mode
        request = read_artifact(output / "request.json")
        proposal = read_artifact(output / "proposal.json")
        check_wire((read_wire(request), read_wire(proposal)), expected_wire(core, OPERATION, mode, native=False),
                   host, ".ostfp", OPERATION, mode)
        assert read_artifact(output / "preview-working.ostfp") == original, mode
        preview = read_artifact(output / "preview.ostfp")
        if host == "py":
            selected, payload = capture_proposal_input(score, selection)
            assert request == sdk.encode_draft_tool_proposal_request(HOST, descriptor, "note-selection",
                                                                   {FEATURE}, OPERATION, payload), mode
            assert preview == stage(source, original, score, selection, selected, payload, proposal), mode
        assert audio_placement(preview) == (original_media, placement), mode
        preview_score = open_score(source, preview)
        check_archive(preview, original, preview_score)
        check_edited_score(json.loads(preview_score), core, ".ostfp", OPERATION, host)
        stale = mode == "preview-stale"
        assert read_artifact(output / "working.ostfp") == (rival if stale and not sqlite else original), mode
        if sqlite:
            check_sqlite_checkpoint(read_artifact(output / CHECKPOINT_FILE), mode, original, rival, None)
        if mode == "preview-apply":
            assert receipt["previewUndoDepth"] == 0
            saved = read_artifact(output / "saved.ostfp")
            assert saved == preview
            assert read_artifact(output / "reopened.ostf") == preview_score, mode
        else:
            assert not (output / "saved.ostfp").exists() and not (output / "reopened.ostf").exists(), mode
        if stale:
            pointer = "/project/revision" if sqlite else "/project/sha256"
            assert (receipt["diagnostic"], receipt["pointer"]) == ("SDK.STALE_ARTIFACT", pointer)
            if sqlite:
                assert (receipt["expectedProjectRevision"], receipt["currentProjectRevision"]) == ("1", "2")
    return statuses


def verify_bridge(folder, native, executable, package):
    """Compare a separate DAW capture with the reference edit and exact audio placement."""
    report = verify_native_split(native, executable)
    for name in ("description.json", "request.json", "proposal.json"):
        assert read_artifact(native / name) == read_artifact(folder / "preview" / name), name
    assert read_artifact(native / "native-audio.wav") == read_artifact(folder / "native-audio.wav")
    expected = [package[key] for key in ("sampleRateHz", "timelineStartFrame", "timelineEndFrame", "sourceStartFrame")]
    for phase in ("before", "applied", "reopened", "undone"):
        name = f"audio-{phase}.csv"
        observed = read_artifact(native / name).decode("ascii").strip()
        assert observed == ",".join(map(str, expected)), name
    return {**report, "audioPlacement": dict(zip(("sampleRateHz", "startFrame", "endFrame", "sourceStartFrame"), expected))}


def verify_rendered_audio(folder, native, package):
    """Check a mono 48 kHz render with the native clip's ten millisecond fades."""
    rate = package["sampleRateHz"]
    end = package["timelineEndFrame"]
    offset = package["sourceStartFrame"]
    fade = 480
    tail = 500
    counts = end + tail
    with wave.open(BytesIO(read_artifact(folder / "native-audio.wav"))) as media:
        media.setpos(offset + fade)
        source = media.readframes(end - 2 * fade + 1)
    digests = {}
    for phase in ("before", "applied", "undone", "offset-control"):
        rendered = native / "audio-renders" / f"{phase}.wav"
        with wave.open(BytesIO(read_artifact(rendered))) as stream:
            assert (stream.getnchannels(), stream.getsampwidth(), stream.getframerate(), stream.getnframes()) == (
                1, 2, rate, counts), phase
            pcm = stream.readframes(counts)
        assert len(pcm) == 2 * counts and pcm[2 * end:] == bytes(2 * tail), phase
        shift = int(phase == "offset-control") * 2
        assert pcm[2 * fade:2 * (end - fade)] == source[shift:shift + 2 * (end - 2 * fade)], phase
        digests[phase] = sha256(pcm)
    assert digests["before"] == digests["applied"] == digests["undone"]
    assert digests["offset-control"] != digests["before"]
    return {"frames": counts, "sampleRateHz": rate, "comparedSourceFrames": [offset + fade, offset + end - fade],
            "pcmSha256": digests}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--verify", action="store_true", help="Verify existing evidence without rewriting it")
    parser.add_argument("--javascript", action="store_true", help="Include the independent JavaScript host")
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("LOADER", "MODULE"),
                        help="Include the VST3 Editing Profile fixture with a durable checkpoint")
    parser.add_argument("--native", nargs=2, type=Path, metavar=("CAPTURE", "HOST_EXECUTABLE"),
                        help="Also verify a bridged DAW capture and its audio placement")
    parser.add_argument("--rendered-audio", action="store_true", help="Also verify its PCM renders and offset control")
    args = parser.parse_args()
    if args.rendered_audio and not args.native:
        parser.error("--rendered-audio requires --native")
    vst3 = tuple(path.resolve(strict=True) for path in args.vst3) if args.vst3 else None
    if not args.verify:
        capture(args.folder.resolve(), args.javascript, vst3)
    report = verify(args.folder, args.javascript, vst3)
    if args.native:
        report["nativeBridge"] = verify_bridge(args.folder, *args.native, report)
    if args.rendered_audio:
        report["nativeBridge"]["renderedAudio"] = verify_rendered_audio(args.folder, args.native[0], report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
