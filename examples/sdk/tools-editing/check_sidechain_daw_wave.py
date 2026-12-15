"""Prepare a DAW-neutral sidechain WAV fixture and check the resulting stereo export."""

from argparse import ArgumentParser
from bisect import bisect_right
from itertools import chain, islice
import json
from math import isfinite
from pathlib import Path
import struct
import sys

from check_clap_sidechain_evidence import (
    PROCESSOR, identity, pack_stereo, read_verified_native_detector_inputs, reference_sidechain_frames,
)


FORMAT = "OSTF-Sidechain-DAW-Wave-1"
ROUTE_FORMAT = "OSTF-Sidechain-DAW-Route-1"
MAX_WAVE_BYTES = 1024 * 1024
MAX_HOST_ARTIFACT_BYTES = 64 * 1024 * 1024
MAX_PLAYBACK_BYTES = 8 * 1024 * 1024
MAX_CAPTURE_RECEIPT_BYTES = 2 * 1024 * 1024
FLOAT_GUID = bytes.fromhex("0300000000001000800000aa00389b71")
PCM_GUID = bytes.fromhex("0100000000001000800000aa00389b71")
TOLERANCE = 1 / (1 << 22)


def float_wave(samples, channels, rate):
    width = channels * 4
    fmt = struct.pack("<HHIIHHH", 3, channels, rate, rate * width, width, 32, 0)
    body = b"WAVEfmt " + struct.pack("<I", len(fmt)) + fmt
    body += b"fact" + struct.pack("<II", 4, len(samples) // width)
    body += b"data" + struct.pack("<I", len(samples)) + samples
    return b"RIFF" + struct.pack("<I", len(body)) + body


def read_wave(path, expected_channels=2, *, max_bytes=MAX_WAVE_BYTES):
    with path.open("rb") as stream:
        data = stream.read(max_bytes + 1)
    return decode_wave(data, expected_channels, max_bytes=max_bytes)


def decode_wave(data, expected_channels=2, *, max_bytes=MAX_WAVE_BYTES):
    if not 12 <= len(data) <= max_bytes:
        raise ValueError("Invalid WAV size.")
    head, size, wave = struct.unpack_from("<4sI4s", data)
    if head != b"RIFF" or size != len(data) - 8 or wave != b"WAVE":
        raise ValueError("Expected a complete RIFF/WAVE file.")
    offset, fmt, samples = 12, None, None
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("Truncated WAV chunk header.")
        kind, length = struct.unpack_from("<4sI", data, offset)
        start = offset + 8
        offset = start + length + (length & 1)
        if offset > len(data):
            raise ValueError("Truncated WAV chunk.")
        if kind == b"fmt ":
            if fmt is not None or length < 16:
                raise ValueError("Missing or repeated WAV format.")
            fmt = data[start:start + length]
        elif kind == b"data":
            if fmt is None or samples is not None:
                raise ValueError("Missing format or repeated WAV data.")
            samples = data[start:start + length]
    if fmt is None or not samples:
        raise ValueError("Missing WAV format or samples.")
    encoding, channels, rate, byte_rate, alignment, bits = struct.unpack_from("<HHIIHH", fmt)
    if encoding == 0xfffe:
        if len(fmt) < 40:
            raise ValueError("Missing extensible WAV format fields.")
        extra, valid_bits, mask, guid = struct.unpack_from("<HHI16s", fmt, 16)
        speaker_mask = 4 if expected_channels == 1 else 3
        if not 22 <= extra <= len(fmt) - 18 or valid_bits != bits or mask not in (0, speaker_mask):
            raise ValueError("Unsupported extensible WAV layout.")
        encoding = {FLOAT_GUID: 3, PCM_GUID: 1}.get(guid)
    if channels != expected_channels or rate <= 0 or (encoding, bits) not in {(3, 32), (1, 24)}:
        layout = "stereo" if expected_channels == 2 else "mono"
        raise ValueError(f"Expected {layout} Float32 or packed PCM24 WAV.")
    if alignment != channels * (bits // 8) or byte_rate != rate * alignment or len(samples) % alignment:
        raise ValueError("Invalid WAV frame alignment.")
    if encoding == 3:
        values = tuple(value for (value,) in struct.iter_unpack("<f", samples))
    else:
        values = tuple(int.from_bytes(samples[index:index + 3], "little", signed=True) / (1 << 23)
                       for index in range(0, len(samples), 3))
    if not all(isfinite(value) for value in values):
        raise ValueError("WAV contains a non-finite sample.")
    return rate, values, identity(data), "float32" if encoding == 3 else "pcm24"


def fixture(source):
    observed, wet, program, detector = read_verified_native_detector_inputs(source)
    capture = observed["capture"]
    rate = capture["sampleRate"]
    frames = capture["frames"]
    files = {"program.wav": float_wave(program, 2, rate), "detector.wav": float_wave(detector, 1, rate),
             "reference-wet.wav": float_wave(wet, 2, rate)}
    manifest = {
        "format": FORMAT, "sampleRateHz": rate, "frames": frames, "programChannels": 2, "detectorChannels": 1,
        "expectedStartFrame": 0, "device": observed["device"],
        "processor": {**PROCESSOR, "releaseFrames": (rate + 19) // 20},
        "sourceArchive": observed["openedArchive"], "referenceFloat32": observed["capture"]["sha256"],
        "files": {name: identity(data) for name, data in files.items()},
    }
    return manifest, files, wet


def verified_fixture(source, folder):
    manifest, files, wet = fixture(source)
    with (folder / "fixture.json").open("rb") as stream:
        declarations = stream.read(65537)
    if len(declarations) > 65536 or json.loads(declarations) != manifest:
        raise ValueError("WAV fixture declaration differs from the verified reference.")
    for name, expected in files.items():
        with (folder / name).open("rb") as stream:
            if stream.read(len(expected) + 1) != expected:
                raise ValueError(f"The prepared WAV changed: {name}.")
    return manifest, files, wet, identity(declarations)


def compare_frames(manifest, rate, actual, file_identity, encoding, expected_pcm):
    if rate != manifest["sampleRateHz"] or len(actual) != manifest["frames"] * 2:
        raise ValueError("The export differs in sample rate or frame count. Export the exact range without retiming.")
    peak_error = 0.0
    first = None
    for index, ((expected,), sample) in enumerate(zip(struct.iter_unpack("<f", expected_pcm), actual, strict=True)):
        error = abs(sample - expected)
        peak_error = max(peak_error, error)
        if first is None and error > TOLERANCE:
            first = {"frame": index // 2, "channel": ("left", "right")[index % 2], "absoluteError": error}
    return {
        "output": file_identity, "encoding": encoding,
        "sampleRateHz": rate, "frames": manifest["frames"], "maxAbsoluteError": peak_error,
        "absoluteTolerance": TOLERANCE, "firstDifference": first, "matches": first is None,
    }


def compare_samples(manifest, rendered, expected_pcm):
    return compare_frames(manifest, *read_wave(rendered), expected_pcm)


def compare_playback(manifest, pcm, receipt, start_frame, expected_pcm):
    with receipt.open("rb") as stream:
        declaration = stream.read(MAX_CAPTURE_RECEIPT_BYTES + 1)
    if len(declaration) > MAX_CAPTURE_RECEIPT_BYTES:
        raise ValueError("Playback capture receipt exceeds its byte limit.")
    capture = json.loads(declaration)
    keys = ("processId", "sampleRateHz", "channels", "frames", "packets", "discontinuities", "timestampErrors")
    if (not isinstance(capture, dict) or any(type(capture.get(key)) is not int for key in keys)
            or capture["processId"] < 1 or capture["packets"] < 1
            or capture["sampleRateHz"] != manifest["sampleRateHz"] or capture["channels"] != 2
            or capture["discontinuities"] != 0 or capture["timestampErrors"] != 0):
        raise ValueError("Expected a continuous stereo process capture at the fixture sample rate.")
    end_frame = start_frame + manifest["frames"]
    if start_frame < 0 or end_frame > capture["frames"]:
        raise ValueError("The indicated playback range exceeds the process capture.")
    with pcm.open("rb") as stream:
        payload = stream.read(MAX_PLAYBACK_BYTES + 1)
    if len(payload) > MAX_PLAYBACK_BYTES or len(payload) != capture["frames"] * 8:
        raise ValueError("Playback Float32 bytes differ from the reported frame count or exceed the byte limit.")
    actual = tuple(value for (value,) in struct.iter_unpack("<f", payload[start_frame * 8:end_frame * 8]))
    if not all(isfinite(value) for value in actual):
        raise ValueError("The compared process capture has a non-finite sample.")
    result = compare_frames(manifest, capture["sampleRateHz"], actual, identity(payload), "float32", expected_pcm)
    return {**result, "captureReceipt": identity(declaration), "captureFrameRange": [start_frame, end_frame],
            "processId": capture["processId"]}


def host_artifact_identity(path):
    with path.open("rb") as stream:
        data = stream.read(MAX_HOST_ARTIFACT_BYTES + 1)
    if not 1 <= len(data) <= MAX_HOST_ARTIFACT_BYTES:
        raise ValueError("Host project and routing artifacts must be nonempty and at most 64 MiB.")
    return identity(data)


def verified_route_record(source, manifest, files, saved_project_id, routing_record, route_inputs):
    program_wave, detector_wave, host_executable, module = route_inputs
    observed, _, _, _ = read_verified_native_detector_inputs(source)
    if (observed["openedArchive"] != manifest["sourceArchive"] or observed["device"] != manifest["device"]
            or observed["capture"]["sha256"] != manifest["referenceFloat32"]):
        raise ValueError("The source observation changed during route verification.")
    device, detector = observed["device"], observed["detector"]
    origin = {"archive": observed["openedArchive"], "programChannelId": device["channelId"],
              "detectorChannelId": detector["sourceChannelId"], "routeId": detector["routeId"],
              "deviceId": device["deviceId"], "portId": detector["livePortId"], "pluginId": device["pluginId"]}
    with routing_record.open("rb") as stream:
        declaration = stream.read(16385)
    if len(declaration) > 16384:
        raise ValueError("The saved route declaration exceeds its byte limit.")
    record = json.loads(declaration)
    if not isinstance(record, dict) or record.get("format") != ROUTE_FORMAT or record.get("source") != origin:
        raise ValueError("The route declaration differs from the selected OSTFP archive, route, device or port.")
    binaries = {"hostExecutable": host_artifact_identity(host_executable), "processorModule": host_artifact_identity(module)}
    if (record.get("binaries") != binaries or record.get("savedProject") != saved_project_id
            or record.get("pluginState") != device["state"]):
        raise ValueError("The route declaration differs from the saved project, binaries or bound plug-in state.")
    route = record.get("hostRoute")
    if not isinstance(route, dict):
        raise ValueError("The route declaration has no host routing details.")
    program_track, detector_track = route.get("programTrackId"), route.get("detectorTrackId")
    fader = route.get("detectorGainDb")
    if (not all(isinstance(track, str) and track.strip() for track in (program_track, detector_track))
            or program_track == detector_track or route.get("keyFromTrackId") != detector_track
            or route.get("keyToTrackId") != program_track or route.get("keyToPortId") != origin["portId"]
            or route.get("tapPoint") not in ("preFader", "postFader") or route.get("enabled") is not True
            or route.get("detectorMuted") is not False or route.get("detectorDirectOutput") is not False
            or type(fader) not in (int, float) or (type(fader) is float and not isfinite(fader))
            or any(type(route.get(field)) not in (int, float) or route[field] != 0
                   for field in ("detectorTrimDb", "keyGainDb"))):
        raise ValueError("Expected a distinct, enabled mono detector with a finite fader routed only to the program key input.")
    media = {}
    for name, channels, path in (("program", 2, program_wave), ("detector", 1, detector_wave)):
        rate, samples, wave_id, _ = read_wave(path, channels)
        expected_length = manifest["frames"] * channels * 4
        pcm = struct.pack(f"<{len(samples)}f", *samples)
        if (rate != manifest["sampleRateHz"] or len(pcm) != expected_length
                or pcm != files[f"{name}.wav"][-expected_length:]):
            raise ValueError(f"The host {name} WAV differs from the prepared input PCM.")
        media[name] = wave_id
    if record.get("hostMedia") != media:
        raise ValueError("The supplied host media bytes differ from the route declaration.")
    if "faderAutomation" in route:
        checked_fader_automation(route["faderAutomation"], manifest["frames"])
    return {"verification": "verified-source-and-declared-host-route", "source": origin,
            "scope": "prepared-input-media", "hostRoute": route, "binaries": binaries, "hostMedia": media,
            "routingRecord": identity(declaration)}


def linear_gain(db):
    try:
        scale = 10 ** (db / 20)
    except OverflowError as error:
        raise ValueError("The detector fader gain is outside the reference's finite range.") from error
    if not isfinite(scale) or scale <= 0:
        raise ValueError("The detector fader gain is outside the reference's finite range.")
    return scale


def checked_fader_automation(automation, frames):
    if not isinstance(automation, dict) or automation.get("interpolation") != "linear-amplitude-per-block":
        raise ValueError("Expected a supported detector automation interpolation.")
    points, blocks = automation.get("points"), automation.get("blockFrames")
    if (not isinstance(points, list) or not 2 <= len(points) <= 4096 or not isinstance(blocks, dict)
            or set(blocks) != {"offline", "playback"}):
        raise ValueError("Expected bounded detector automation points and explicit offline and playback block sizes.")
    for sizes in blocks.values():
        if type(sizes) is int and 1 <= sizes <= 65536:
            continue
        if (not isinstance(sizes, list) or not 1 <= len(sizes) <= 4096
                or any(type(size) is not int or not 1 <= size <= 65536 for size in sizes)
                or sum(sizes) != frames):
            raise ValueError("A variable callback partition must cover the fixture with positive block lengths.")
    previous = -1
    for point in points:
        if not isinstance(point, dict):
            raise ValueError("Expected detector automation points with frame and gainDb.")
        frame, db = point.get("frame"), point.get("gainDb")
        if (type(frame) is not int or not previous < frame < frames
                or type(db) not in (int, float) or (type(db) is float and not isfinite(db))):
            raise ValueError("Detector automation must have ordered source frames and finite dB values.")
        linear_gain(db)
        previous = frame
    if points[0]["frame"] != 0:
        raise ValueError("Detector automation must start at fixture frame zero.")
    return points, blocks


def automation_scales(automation, frames, mode):
    points, blocks = checked_fader_automation(automation, frames)
    positions = [point["frame"] for point in points]

    def gain_at(frame):
        index = bisect_right(positions, frame) - 1
        a = points[index]
        if index == len(points) - 1:
            return linear_gain(a["gainDb"])
        b = points[index + 1]
        fraction = (frame - a["frame"]) / (b["frame"] - a["frame"])
        return linear_gain(a["gainDb"] + fraction * (b["gainDb"] - a["gainDb"]))

    block_sizes = blocks[mode]
    if type(block_sizes) is int:
        size = block_sizes
        block_sizes = (min(size, frames - start) for start in range(0, frames, size))
    start = 0
    for length in block_sizes:
        end = start + length - 1
        first, last = gain_at(start), gain_at(end)
        span = max(1, end - start)
        for frame in range(start, end + 1):
            yield first + (last - first) * ((frame - start) / span)
        start = end + 1


def routed_wet(manifest, files, wet, route, mode="offline", *, reset_before=(), gain_prefix=()):
    fader, automation = route["detectorGainDb"], route.get("faderAutomation")
    use_original_detector = route["tapPoint"] == "preFader" or (fader == 0 and automation is None)
    if use_original_detector and not reset_before:
        return wet
    frames = manifest["frames"]
    stereo = struct.iter_unpack("<ff", files["program.wav"][-frames * 8:])
    detector = struct.iter_unpack("<f", files["detector.wav"][-frames * 4:])
    if use_original_detector:
        keyed = [sample for (sample,) in detector]
    elif automation is None:
        scale = linear_gain(fader)
        keyed = [sample * scale for (sample,) in detector]
    else:
        scales = automation_scales(automation, frames, mode)
        if gain_prefix:
            scales = chain(gain_prefix, islice(scales, len(gain_prefix), None))
        keyed = [sample * scale for (sample,), scale in
                 zip(detector, scales, strict=True)]
    if not all(isfinite(sample) for sample in keyed):
        raise ValueError("The scaled detector signal contains a non-finite sample.")
    return pack_stereo(reference_sidechain_frames(stereo, keyed, manifest["processor"], reset_before=reset_before))


def compare(source, folder, rendered, host_name, host_build, *, reopened=None, detector_off=None,
            saved_project=None, routing_record=None, playback=None, route_inputs=None):
    if (reopened is None) != (detector_off is None):
        raise ValueError("Provide both the reopened and detector-off exports.")
    if (saved_project is None) != (routing_record is None) or (saved_project is not None and reopened is None):
        raise ValueError("Provide the saved project and routing record together with the three WAV exports.")
    if route_inputs is not None and (saved_project is None or playback is None):
        raise ValueError("Bound routing evidence needs a saved project, route declaration and process capture.")
    manifest, files, wet, fixture_id = verified_fixture(source, folder)
    binding, playback_wet = None, wet
    if route_inputs is not None:
        bound_project_id = host_artifact_identity(saved_project)
        binding = verified_route_record(source, manifest, files, bound_project_id, routing_record, route_inputs)
        playback_wet = routed_wet(manifest, files, wet, binding["hostRoute"], mode="playback")
        wet = routed_wet(manifest, files, wet, binding["hostRoute"])
    result = {
        "format": FORMAT, "host": {"name": host_name, "build": host_build},
        "fixture": fixture_id, **compare_samples(manifest, rendered, wet),
    }
    if reopened is not None:
        # fixture() writes the Float32 PCM as the final chunk and it was verified above.
        dry = files["program.wav"][-len(wet):]
        if not any(abs(a - b) > 2 * TOLERANCE for (a,), (b,) in
                   zip(struct.iter_unpack("<f", dry), struct.iter_unpack("<f", wet), strict=True)):
            raise ValueError("This fixture cannot distinguish the active detector from the dry program.")
        reopened_check = compare_samples(manifest, reopened, wet)
        off_check = compare_samples(manifest, detector_off, dry)
        result.update(reopened=reopened_check, detectorOff=off_check,
                      matches=result["matches"] and reopened_check["matches"] and off_check["matches"])
    if saved_project is not None:
        project_id = host_artifact_identity(saved_project)
        route_id = host_artifact_identity(routing_record)
        if project_id == route_id or any(
                item["output"] in (project_id, route_id) for item in (result, result["reopened"], result["detectorOff"])):
            raise ValueError("The project, routing record and WAV exports must be separate artifacts.")
        result["hostArtifacts"] = {"savedProject": project_id, "routingRecord": route_id,
                                   "verification": "byte-identity-only"}
        if binding is not None:
            if binding["routingRecord"] != route_id or bound_project_id != project_id:
                raise ValueError("The host project or routing record changed during verification.")
            result["routeBinding"] = binding
    if playback is not None:
        playback_check = compare_playback(manifest, *playback, playback_wet)
        result.update(playback=playback_check, matches=result["matches"] and playback_check["matches"])
    return result


def prepare(source, directory):
    manifest, files, _ = fixture(source)
    directory.mkdir()
    for name, data in files.items():
        (directory / name).write_bytes(data)
    (directory / "fixture.json").write_bytes((json.dumps(manifest, indent=2) + "\n").encode())


def main():
    parser = ArgumentParser(description=__doc__)
    command = parser.add_subparsers(dest="action", required=True)
    export = command.add_parser("prepare")
    export.add_argument("reference", type=Path, help="Verified native detector replay directory")
    export.add_argument("directory", type=Path, help="New directory for the DAW fixture")
    check = command.add_parser("compare")
    check.add_argument("reference", type=Path)
    check.add_argument("directory", type=Path)
    check.add_argument("render", type=Path, help="Stereo WAV exported by the host")
    check.add_argument("--host-name", required=True)
    check.add_argument("--host-build", required=True)
    check.add_argument("--reopened", type=Path, help="Stereo WAV after reopening the saved DAW project")
    check.add_argument("--detector-off", type=Path, help="Stereo control WAV with only the detector route disabled")
    check.add_argument("--saved-project", type=Path, help="Retain the exact identity of the native DAW project")
    check.add_argument("--routing-record", type=Path, help="Retain an operator or host record of the tested route")
    check.add_argument("--playback-pcm", type=Path, help="Stereo Float32 PCM from a process-scoped capture")
    check.add_argument("--playback-receipt", type=Path, help="JSON output from the process capture probe")
    check.add_argument("--playback-start-frame", type=int, help="Captured frame corresponding to fixture frame zero")
    check.add_argument("--verify-report", type=Path, help="Recompute and compare a previously retained JSON report")
    check.add_argument("--bind-route", nargs=4, type=Path,
                       metavar=("HOST_PROGRAM_WAV", "HOST_DETECTOR_WAV", "HOST_EXECUTABLE", "HOST_MODULE"),
                       help="Verify a saved route declaration against source IDs, host files and prepared input PCM")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    try:
        if args.action == "prepare":
            prepare(args.reference, args.directory)
            return 0
        if not args.host_name.strip() or not args.host_build.strip():
            parser.error("The host name and build are required.")
        playback = (args.playback_pcm, args.playback_receipt, args.playback_start_frame)
        if any(value is not None for value in playback) and any(value is None for value in playback):
            parser.error("Provide the playback PCM, receipt and explicit start frame together.")
        result = compare(args.reference, args.directory, args.render, args.host_name, args.host_build,
                         reopened=args.reopened, detector_off=args.detector_off,
                         saved_project=args.saved_project, routing_record=args.routing_record,
                         playback=playback if args.playback_pcm is not None else None,
                         route_inputs=args.bind_route)
        if args.verify_report is not None:
            with args.verify_report.open("rb") as stream:
                report = stream.read(65537)
            if (len(report) > 65536
                    or json.dumps(json.loads(report), sort_keys=True) != json.dumps(result, sort_keys=True)):
                raise ValueError("The retained report differs from the verified capture artifacts.")
        print(json.dumps(result, indent=2))
        return 0 if result["matches"] else 1
    except (AssertionError, KeyError, OSError, ValueError) as error:
        print(json.dumps({"format": FORMAT, "status": "refused", "reason": str(error)}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
