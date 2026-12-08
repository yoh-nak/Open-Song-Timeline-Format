# SPDX-License-Identifier: MIT
"""Compare retained PCM16 and PCM24 sidechain measurements across runs."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import wave

from portable_dsp_wav_identity import read_measurement_json, verify_sidechain_levels, verify_sidechain_wavs


def _read_pcm16(path, channels):
    with wave.open(str(path), "rb") as audio:
        if (audio.getnchannels(), audio.getsampwidth(), audio.getframerate(), audio.getnframes()) != (channels, 2, 48000, 3):
            raise ValueError(f"{path.name}: expected {channels} channels of three-frame 48 kHz PCM16.")
        payload = audio.readframes(3)
        if len(payload) != channels * 2 * 3:
            raise ValueError(f"{path.name}: truncated PCM16 payload.")
        return tuple(struct.iter_unpack("<" + "h" * channels, payload))


def _read_pcm24_automation(directory):
    report = read_measurement_json(directory / "block-boundary-report.json")
    identities = verify_sidechain_wavs(report, directory)
    if [identities[role]["name"] for role in ("program", "detector", "output")] != [
        "program-3.wav", "detector.wav", "block-boundary-render.wav",
    ]:
        raise ValueError("Unexpected WAV roles in the PCM24 automation report.")
    levels = verify_sidechain_levels(report, directory, identities)
    if (levels != {"sampleRateHz": 44100, "channels": 1, "startFrame": 0, "frames": 8201, "windows": 3}
            or report["comparison"]["framesPerWindow"] != 4100):
        raise ValueError("Expected two 4100-frame PCM24 windows and the final frame at 44.1 kHz.")
    audio = report["audioResult"]
    if ("sourceContainerBits" in audio or "detectorContainerBits" in audio
            or (audio.get("sampleBits"), audio.get("detectorSampleBits")) != (24, 16)
            or (audio.get("attackFrames"), audio.get("releaseFrames")) != (3, 5)):
        raise ValueError("Unexpected PCM24 automation settings.")
    plan_path = directory / "block-boundary-curve.json"
    plan = read_measurement_json(plan_path)
    if report["sidechain"].get("curvePlan") != plan or [point["frame"] for point in plan["events"]] != [
        0, 256, 257, 4095, 4096, 8200,
    ]:
        raise ValueError("Expected the saved PCM24 curve with the six boundary events.")
    replay = read_measurement_json(directory / "block-replay.json")
    if replay != {"verifiedFileIdentities": identities, "verifiedLevels": levels,
                  "replayBlockFrames": [257, 4096], "replayedOutput": identities["output"]}:
        raise ValueError("The PCM24 block-replay summary does not match the measured WAVs.")
    return {"curveSha256": sha256(plan_path.read_bytes()).hexdigest(), **replay}


def _read_producer(path):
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


def read_capture(directory, *, require_pcm24_automation=False):
    plan_path = directory / "curve.json"
    plan = read_measurement_json(plan_path)
    source = _read_pcm16(directory / "program.wav", 2)
    detector = _read_pcm16(directory / "detector.wav", 1)
    if source != ((-32768, 32767), (16384, -1200), (1, -1)) or detector != ((-32768,),) * 3:
        raise ValueError("Unexpected program or detector samples.")
    if plan != {"events": [{"frame": 1, "thresholdDb": -24.082399653118497, "ratio": 4}]}:
        raise ValueError("Unexpected sidechain curve plan.")
    observations = {}
    for kind, output_name, left_at_change in (("fixed", "sidechain-measured.wav", 8192),
                                              ("automated", "sidechain-curve-measured.wav", 2048)):
        report = read_measurement_json(directory / f"{kind}.json")
        identities = verify_sidechain_wavs(report, directory)
        if [identities[role]["name"] for role in ("program", "detector", "output")] != [
            "program.wav", "detector.wav", output_name,
        ]:
            raise ValueError(f"Unexpected WAV roles in {kind} report.")
        sidechain = {"detector": "detector.wav"}
        if kind == "automated":
            sidechain["curvePlan"] = plan
        if report["sidechain"] != sidechain:
            raise ValueError(f"The {kind} report refers to a different sidechain plan.")
        pcm = _read_pcm16(directory / output_name, 2)
        if pcm[1][0] != left_at_change:
            raise ValueError(f"The {kind} render has an unexpected left sample at frame 1.")
        levels = verify_sidechain_levels(report, directory, identities)
        if (levels["startFrame"], levels["frames"], levels["windows"]) != (0, 3, 3):
            raise ValueError("Expected three one-frame comparison windows.")
        observations[kind] = {"fileIdentities": identities, "pcm16": pcm}
    summary = {"curveSha256": sha256(plan_path.read_bytes()).hexdigest(), **observations}
    pcm24 = directory / "pcm24-automation"
    if require_pcm24_automation or pcm24.exists():
        summary["pcm24Automation"] = _read_pcm24_automation(pcm24)
    producer = directory / "producer.json"
    if producer.exists():
        summary["producer"] = _read_producer(producer)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captures", type=Path, nargs="+", help="Directories containing retained CI measurements")
    parser.add_argument("--require-pcm24-automation", action="store_true", help="Require the block-boundary capture")
    parser.add_argument("--require-source-commit", help="Require this Git commit in every producer record")
    parser.add_argument("--require-platform", action="append", default=[],
                        help="Require one capture for this platform; repeat to check a complete platform set")
    options = parser.parse_args()
    if options.require_source_commit is not None and not re.fullmatch("[0-9a-f]{40}", options.require_source_commit):
        parser.error("--require-source-commit requires a full Git commit SHA.")
    captures = {}
    expected = expected_pcm24 = None
    observed_platforms = []
    source_commit = options.require_source_commit
    for directory in options.captures:
        try:
            if directory.name in captures:
                raise ValueError("Use distinct capture directory names.")
            observed = read_capture(directory, require_pcm24_automation=options.require_pcm24_automation)
            producer = observed.get("producer")
            if producer is None and (options.require_source_commit or options.require_platform):
                raise ValueError("Missing required sidechain producer metadata.")
            if producer is not None:
                if source_commit is None:
                    source_commit = producer["sourceCommit"]
                if producer["sourceCommit"] != source_commit:
                    raise ValueError("The sidechain producer reports a different source commit.")
                observed_platforms.append(producer["platform"])
            measurement = (observed["curveSha256"], *(
                (observed[kind]["fileIdentities"]["program"], observed[kind]["fileIdentities"]["detector"],
                 observed[kind]["pcm16"]) for kind in ("fixed", "automated")
            ))
            if expected is None:
                expected = measurement
            if expected != measurement:
                raise ValueError("Inputs, plan or rendered PCM16 differ from the first capture.")
            if "pcm24Automation" in observed:
                if expected_pcm24 is None:
                    expected_pcm24 = observed["pcm24Automation"]
                if expected_pcm24 != observed["pcm24Automation"]:
                    raise ValueError("PCM24 automation evidence differs between captures.")
        except (KeyError, TypeError, ValueError, OSError, RuntimeError, wave.Error, EOFError, struct.error) as error:
            parser.exit(1, f"{directory.name}: {error}\n")
        captures[directory.name] = observed
    if options.require_platform and sorted(observed_platforms) != sorted(options.require_platform):
        parser.exit(1, "Sidechain captures do not match the required platform set.\n")
    print(json.dumps({"captures": captures}, indent=2))


if __name__ == "__main__":
    main()
