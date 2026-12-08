# SPDX-License-Identifier: MIT
"""Verify the WAV identities in a saved sidechain measurement report."""

import argparse
from hashlib import sha256
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import stat
from tempfile import TemporaryDirectory
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks, _read_pcm_frame_bytes


def audio_name(name):
    return (
        isinstance(name, str)
        and name.lower().endswith(".wav")
        and len(name) > 4
        and not any(mark in name for mark in '/\\:<>\"|?*')
        and not any(ord(character) < 32 or 0xD800 <= ord(character) <= 0xDFFF for character in name)
        and not PureWindowsPath(name).is_reserved()
    )


def _regular_file_stamp(info):
    if not stat.S_ISREG(info.st_mode):
        return None
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def source_stamp(path):
    try:
        return _regular_file_stamp(path.stat(follow_symlinks=False))
    except FileNotFoundError:
        return None


def check_measurement_stamp(path, expected, *, operation="sidechain measurement"):
    if source_stamp(path) != expected:
        raise RuntimeError(f"The WAV changed during the {operation}: {path.name}")


def _file_snapshot(path, kind):
    stamp = source_stamp(path)
    if stamp is None:
        raise ValueError(f"Expected a regular {kind}: {path.name}")
    digest = sha256()
    with path.open("rb") as stream:
        # Some Windows runtimes report different device IDs for stat and fstat.
        opened = _regular_file_stamp(os.fstat(stream.fileno()))
        if opened is None or opened[2] != stamp[2]:
            raise RuntimeError(f"The {kind} changed before hashing: {path.name}")
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
        if _regular_file_stamp(os.fstat(stream.fileno())) != opened:
            raise RuntimeError(f"The {kind} changed while hashing: {path.name}")
    if source_stamp(path) != stamp:
        raise RuntimeError(f"The {kind} changed during hashing: {path.name}")
    return stamp, {"name": path.name, "byteLength": stamp[2], "sha256": digest.hexdigest()}


def wav_snapshot(path):
    return _file_snapshot(path, "WAV")


def native_binary_identity(path):
    return _file_snapshot(path.resolve(strict=True), "native binary")[1]


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate report key: {key}")
        result[key] = value
    return result


def read_measurement_json(path):
    with path.open(encoding="utf-8-sig") as source:
        return json.load(source, object_pairs_hook=_unique_object)


def read_sidechain_producer(path):
    producer = read_measurement_json(path)
    if (not isinstance(producer, dict) or type(producer.get("version")) is not int or producer["version"] != 1
            or not isinstance(producer.get("sourceCommit"), str)
            or not re.fullmatch("[0-9a-f]{40}", producer["sourceCommit"])
            or any(not isinstance(producer.get(field), str) or not producer[field]
                   for field in ("platform", "architecture"))):
        raise ValueError("Invalid sidechain producer metadata.")
    binaries = producer.get("binaries")
    if not isinstance(binaries, dict) or binaries.keys() != {"library", "inspector"}:
        raise ValueError("Expected a producer identity for the library and WAV inspector.")
    for record in binaries.values():
        if (not isinstance(record, dict) or not isinstance(record.get("name"), str) or not record["name"]
                or any(character in record["name"] for character in "/\\:")
                or type(record.get("byteLength")) is not int or record["byteLength"] < 1
                or not isinstance(record.get("sha256"), str) or not re.fullmatch("[0-9a-f]{64}", record["sha256"])):
            raise ValueError("Invalid native binary identity in sidechain producer metadata.")
    return producer


def verify_sidechain_wavs(report, directory, *, require_curve_digest=False):
    roles = ("program", "detector", "output")
    identities = report.get("fileIdentities") if isinstance(report, dict) else None
    if not isinstance(identities, dict) or identities.keys() != set(roles):
        raise ValueError("Expected program, detector and output WAV identities.")
    for role in roles:
        identity = identities[role]
        if (
            not isinstance(identity, dict) or identity.keys() != {"name", "byteLength", "sha256"}
            or not audio_name(identity["name"])
            or type(identity["byteLength"]) is not int or identity["byteLength"] < 0
            or not isinstance(identity["sha256"], str) or not re.fullmatch("[0-9a-f]{64}", identity["sha256"])
        ):
            raise ValueError(f"Invalid WAV identity for {role}.")
    for field, key, role in (("sidechain", "detector", "detector"), ("artifact", "name", "output")):
        entry = report.get(field)
        if not isinstance(entry, dict) or entry.get(key) != identities[role]["name"]:
            raise ValueError(f"The report refers to a different {role} WAV.")
    if "curvePlanSha256" in report:
        _verify_curve_identity(report)
    elif require_curve_digest and "curvePlan" in report["sidechain"]:
        raise ValueError("Missing required sidechain curve SHA-256.")
    for role in roles:
        expected = identities[role]
        _, actual = wav_snapshot(directory / expected["name"])
        if actual != expected:
            raise ValueError(f"WAV identity does not match for {role}: {expected['name']}")
    return identities


def _verify_curve_identity(report):
    from portable_dsp_compressor_wav import _curve_plan_sha256

    plan = report["sidechain"].get("curvePlan")
    digest = report.get("curvePlanSha256")
    if "curvePlanSha256" in report:
        if plan is None or not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError("Expected a saved sidechain curve and its SHA-256.")
    if plan is None:
        return None
    actual = _curve_plan_sha256(plan)
    if digest is not None and digest != actual:
        raise ValueError("The saved sidechain curve does not match its SHA-256.")
    return actual


def _comparison_integer(record, field, minimum=0):
    value = record.get(field)
    if type(value) is not int or not minimum <= value <= 2**32 - 1:
        raise ValueError(f"Invalid comparison {field}.")
    return value


def _levels(reader, frames, width, channels):
    scale = 1 << (8 * min(width, 3) - 1)
    peaks = [0] * channels
    squares = [0] * channels
    for block in _read_pcm_blocks(reader, frames, width, channels, DEFAULT_BLOCK_FRAMES):
        for channel in range(channels):
            for normalized in block[channel::channels]:
                magnitude = abs(int(normalized * scale))
                peaks[channel] = max(peaks[channel], magnitude)
                squares[channel] += magnitude * magnitude
    return [peak / scale for peak in peaks], [math.sqrt(square / frames) / scale for square in squares]


def _check_level_field(row, field, expected, *, tolerance=0.0):
    actual = row.get(field)
    if (not isinstance(actual, list) or len(actual) != len(expected)
            or any(type(observed) not in (int, float)
                   or not -1 <= observed <= 1
                   or not math.isclose(observed, calculated, rel_tol=0.0, abs_tol=tolerance)
                   for observed, calculated in zip(actual, expected))):
        raise ValueError(f"Frame {row['startFrame']}: {field} does not match the saved PCM samples.")


def _verify_curve_plan(sidechain, audio, frames):
    from portable_dsp_compressor_wav import _read_curve_events

    if "curvePlan" not in sidechain:
        if "eventCount" in audio:
            raise ValueError("A fixed sidechain report must not declare curve events.")
        return
    plan = sidechain["curvePlan"]
    events = _read_curve_events(plan)
    if _comparison_integer(audio, "eventCount", 1) != len(plan["events"]):
        raise ValueError("audioResult eventCount does not match the saved sidechain curve.")
    if events[-1].frame_offset >= frames:
        raise ValueError("A sidechain curve event lies outside the saved WAVs.")


def verify_sidechain_levels(report, directory, identities):
    """Verify stream accounting and recompute the saved peak and RMS windows."""
    comparison = report.get("comparison")
    if not isinstance(comparison, dict) or comparison.get("operation") != "comparePeaks" or (
        _comparison_integer(comparison, "resultVersion", 1) != 1
    ):
        raise ValueError("Expected a revision 1 peak comparison.")
    channels = _comparison_integer(comparison, "channels", 1)
    rate = _comparison_integer(comparison, "sampleRateHz", 1)
    start = _comparison_integer(comparison, "startFrame")
    frames = _comparison_integer(comparison, "frames")
    window_size = _comparison_integer(comparison, "framesPerWindow", 1)
    windows = comparison.get("windows")
    if not isinstance(windows, list) or len(windows) != (frames + window_size - 1) // window_size:
        raise ValueError("The comparison windows do not cover the reported frame range.")
    before = directory / identities["program"]["name"]
    after = directory / identities["output"]["name"]
    key = directory / identities["detector"]["name"]
    with (_open_pcm_wav(before, (2, 3, 4)) as (dry, dry_width, dry_channels, dry_rate),
          _open_pcm_wav(after, (2, 3)) as (wet, wet_width, wet_channels, wet_rate),
          _open_pcm_wav(key, (2, 3, 4)) as (detector, key_width, key_channels, key_rate)):
        if (channels, rate) != (dry_channels, dry_rate) or (channels, rate) != (wet_channels, wet_rate):
            raise ValueError("WAV channel count or rate does not match the comparison.")
        if start != 0 or frames != dry.getnframes() or frames != wet.getnframes():
            raise ValueError("The comparison must cover both saved WAVs in full.")
        if detector.getnframes() != frames or key_rate != rate:
            raise ValueError("The detector WAV must match the program's frame count and sample rate.")
        if wet_width != min(dry_width, 3):
            raise ValueError("The rendered WAV does not use the expected packed PCM width.")
        audio = report.get("audioResult")
        if not isinstance(audio, dict):
            raise ValueError("Missing audioResult metadata.")
        expected_audio = {
            "sampleRateHz": rate, "channels": channels, "sourceFrames": frames, "outputFrames": frames,
            "tailFrames": 0, "detectorChannels": key_channels, "detectorSampleBits": min(key_width, 3) * 8,
            "sampleBits": 24 if wet_width == 3 else None,
            "sourceContainerBits": 32 if dry_width == 4 else None,
            "detectorContainerBits": 32 if key_width == 4 else None,
        }
        for field, value in expected_audio.items():
            actual = audio.get(field)
            if (value is None and field in audio) or (
                value is not None and (type(actual) is not int or actual != value)
            ):
                raise ValueError(f"audioResult {field} does not match the saved WAVs.")
        if "detectorGainDb" in audio:
            from portable_dsp_compressor_wav import detector_gain_linear

            detector_gain_linear(audio["detectorGainDb"])
        _verify_curve_plan(report["sidechain"], audio, frames)
        for _ in _read_pcm_frame_bytes(detector, frames, key_width, key_channels, DEFAULT_BLOCK_FRAMES):
            pass
        for prefix, width in (("before", dry_width), ("after", wet_width)):
            # The inspector omits bit-depth metadata for a pair of PCM16 files.
            sample_bits = min(width, 3) * 8 if max(dry_width, wet_width) >= 3 else None
            container_bits = 32 if width == 4 else None
            if (comparison.get(f"{prefix}SampleBits"), comparison.get(f"{prefix}SourceContainerBits")) != (
                sample_bits, container_bits,
            ):
                raise ValueError(f"The comparison reports a different {prefix} PCM format.")
        for index, row in enumerate(windows):
            offset = index * window_size
            count = min(window_size, frames - offset)
            if (not isinstance(row, dict) or _comparison_integer(row, "startFrame") != start + offset
                    or _comparison_integer(row, "frames", 1) != count):
                raise ValueError("A comparison window does not match the measured frame range.")
            before_levels = _levels(dry, count, dry_width, channels)
            after_levels = _levels(wet, count, wet_width, channels)
            for measure, original, rendered in zip(("Peak", "Rms"), before_levels, after_levels, strict=True):
                tolerance = 0.0
                if measure == "Rms":
                    # The native inspector can use double precision to accumulate PCM24 energy.
                    tolerance = max(2e-15, count * math.ulp(1.0)) if max(dry_width, wet_width) >= 3 else 2e-15
                _check_level_field(row, f"before{measure}Linear", original, tolerance=tolerance)
                _check_level_field(row, f"after{measure}Linear", rendered, tolerance=tolerance)
                delta = [current - prior for prior, current in zip(original, rendered, strict=True)]
                _check_level_field(row, f"{measure.lower()}DeltaLinear", delta, tolerance=tolerance)
    return {"sampleRateHz": rate, "channels": channels, "startFrame": start, "frames": frames, "windows": len(windows)}


def replay_sidechain_output(report, directory, identities, library, *, block_frames=DEFAULT_BLOCK_FRAMES):
    """Render from the saved settings and compare the output file bytes."""
    from portable_dsp_compressor_wav import describe_compressor_wav, process_compressor_wav

    audio = report["audioResult"]
    controls = describe_compressor_wav()["outputSchema"]["properties"]
    settings = {}
    for wire_name, argument in (("thresholdDb", "threshold_db"), ("ratio", "ratio"), ("kneeDb", "knee_db"),
                                ("attackFrames", "attack_frames"), ("releaseFrames", "release_frames"),
                                ("makeupDb", "makeup_db")):
        field = controls[wire_name]
        value = audio.get(wire_name)
        valid_types = (int,) if field["type"] == "integer" else (int, float)
        if type(value) not in valid_types or not field["minimum"] <= value <= field["maximum"]:
            raise ValueError(f"Invalid saved compressor setting {wire_name}.")
        settings[argument] = value
    source = directory / identities["program"]["name"]
    detector = directory / identities["detector"]["name"]
    expected = identities["output"]
    curve_plan = report["sidechain"].get("curvePlan")
    curve_digest = _verify_curve_identity(report)
    expected_inputs = {role: identities[role] for role in ("program", "detector")}
    if curve_digest is not None:
        expected_inputs["curvePlanSha256"] = curve_digest
    with TemporaryDirectory(prefix="portable-dsp-sidechain-replay-") as folder:
        destination = Path(folder) / expected["name"]
        replayed = process_compressor_wav(library, source, destination, sidechain=detector,
                                          curve_plan=curve_plan,
                                          detector_gain_db=audio.get("detectorGainDb"),
                                          expected_input_identities=expected_inputs,
                                          block_frames=min(block_frames, max(1, audio["sourceFrames"])), **settings)
        _, output = wav_snapshot(destination)
        if output != expected:
            raise ValueError(f"The replayed WAV bytes differ from the saved output at block length {block_frames}.")
        if any(audio.get(field) != value for field, value in replayed.items()):
            raise ValueError("The replayed compressor metadata differs from the saved report.")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("audio_directory", type=Path)
    parser.add_argument("--verify-levels", action="store_true", help="Also recompute the reported peak and RMS windows")
    parser.add_argument("--replay-library", type=Path,
                        help="Recreate the output with this installed Portable DSP C library and check its bytes")
    parser.add_argument("--require-producer-library", type=Path, metavar="PRODUCER_JSON",
                        help="Require the replay library to match the binary hash in this producer record")
    parser.add_argument("--replay-block-frames", type=int, action="append",
                        help="Replay with this block length; repeat to test multiple lengths")
    args = parser.parse_args()
    if args.replay_block_frames and (args.replay_library is None or min(args.replay_block_frames) < 1):
        parser.error("--replay-block-frames requires --replay-library and a positive frame count.")
    if args.require_producer_library and args.replay_library is None:
        parser.error("--require-producer-library requires --replay-library.")
    try:
        report = read_measurement_json(args.report)
        identities = verify_sidechain_wavs(report, args.audio_directory)
        result = {"verifiedFileIdentities": identities}
        if args.verify_levels or args.replay_library is not None:
            result["verifiedLevels"] = verify_sidechain_levels(report, args.audio_directory, identities)
        if args.replay_library is not None:
            library = args.replay_library.resolve(strict=True)
            if args.require_producer_library:
                expected = read_sidechain_producer(args.require_producer_library)["binaries"]["library"]
                actual = native_binary_identity(library)
                if any(actual[field] != expected[field] for field in ("byteLength", "sha256")):
                    raise ValueError("The replay library does not match the recorded producer library.")
                result["verifiedProducerLibrary"] = actual
            for block_frames in args.replay_block_frames or (DEFAULT_BLOCK_FRAMES,):
                result["replayedOutput"] = replay_sidechain_output(
                    report, args.audio_directory, identities, library, block_frames=block_frames,
                )
            if args.replay_block_frames:
                result["replayBlockFrames"] = args.replay_block_frames
    except (OSError, ValueError, RuntimeError, AttributeError, wave.Error, EOFError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()
