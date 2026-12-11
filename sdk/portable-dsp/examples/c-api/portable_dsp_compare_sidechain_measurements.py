# SPDX-License-Identifier: MIT
"""Compare retained PCM16 and PCM24 sidechain measurements across runs."""

import argparse
from functools import partial
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import wave

from portable_dsp_wav_identity import (
    native_binary_identity, read_measurement_json, read_sidechain_producer, replay_sidechain_output,
    verify_sidechain_levels, verify_sidechain_wavs,
)


def _read_pcm16(path, channels, frames=3):
    with wave.open(str(path), "rb") as audio:
        if audio.getparams()[:4] != (channels, 2, 48000, frames):
            raise ValueError(f"{path.name}: expected {channels} channels and {frames} frames of 48 kHz PCM16.")
        payload = audio.readframes(frames)
        if len(payload) != channels * 2 * frames:
            raise ValueError(f"{path.name}: truncated PCM16 payload.")
        return tuple(struct.iter_unpack("<" + "h" * channels, payload))


def _replay_report(name, report, directory, observation, library):
    if library is None:
        return
    for block_frames in observation["replayBlockFrames"]:
        try:
            replay_sidechain_output(report, directory, observation["verifiedFileIdentities"],
                                    library, block_frames=block_frames)
        except (ValueError, RuntimeError) as error:
            raise ValueError(f"{name}: {error}") from error


def _read_detector_handoff(directory, replay_library, verify_wavs):
    plan = read_measurement_json(directory / "handoff-curve.json")
    if plan != {"events": [{"frame": 2, "thresholdDb": -24.082399653118497, "ratio": 4}]}:
        raise ValueError("Unexpected detector handoff automation plan.")
    if (_read_pcm16(directory / "program.wav", 2, frames=4) != ((16384, -8192),) * 4
            or _read_pcm16(directory / "mono-key.wav", 1, frames=4) != ((0,), (-32768,), (-32768,), (0,))):
        raise ValueError("Unexpected detector handoff program or mono detector.")
    with wave.open(str(directory / "stereo-key.wav"), "rb") as audio:
        expected_key = b"".join(sample.to_bytes(3, "little", signed=True)
                                for sample in (0, 0, 1, -8388608, -8388608, 1, 0, 0))
        if audio.getparams()[:4] != (2, 3, 48000, 4) or audio.readframes(4) != expected_key:
            raise ValueError("The packed PCM24 detector must switch from right to left.")
    observations = {}
    for mode, handoff in (("fixed", (8192, -4096)), ("automated", (2048, -1024))):
        for layout, channels, bits in (("stereo", 2, 24), ("mono", 1, 16)):
            name = f"{mode}-{layout}"
            report = read_measurement_json(directory / f"{name}-detector.json")
            identities = verify_wavs(report, directory)
            levels = verify_sidechain_levels(report, directory, identities)
            if (levels != {"sampleRateHz": 48000, "channels": 2, "startFrame": 0, "frames": 4, "windows": 4}
                    or [identities[role]["name"] for role in ("program", "detector", "output")]
                    != ["program.wav", f"{layout}-key.wav", f"{name}.wav"]
                    or (report["audioResult"]["detectorChannels"], report["audioResult"]["detectorSampleBits"])
                    != (channels, bits) or report["sidechain"].get("curvePlan") != (plan if mode == "automated" else None)):
                raise ValueError(f"Unexpected detector handoff measurement for {name}.")
            if _read_pcm16(directory / f"{name}.wav", 2, frames=4) != (
                (16384, -8192), (8192, -4096), handoff, (16384, -8192),
            ):
                raise ValueError(f"Unexpected detector handoff output for {name}.")
            observations[name] = {"verifiedFileIdentities": identities, "verifiedLevels": levels,
                                  "replayBlockFrames": [1, 2, 3], "replayedOutput": identities["output"]}
            _replay_report(name, report, directory, observations[name], replay_library)
        if (directory / f"{mode}-mono.wav").read_bytes() != (directory / f"{mode}-stereo.wav").read_bytes():
            raise ValueError(f"Mono and stereo detector WAVs differ in {mode} mode.")
        replay = read_measurement_json(directory / f"{mode}-replay.json")
        if replay != observations[f"{mode}-stereo"]:
            raise ValueError(f"The {mode} replay does not match the saved detector handoff WAVs.")
    return observations


def _read_pcm24_automation(directory, replay_library, verify_wavs):
    report = read_measurement_json(directory / "block-boundary-report.json")
    identities = verify_wavs(report, directory)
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
    _replay_report("pcm24-automation", report, directory, replay, replay_library)
    return {"curveSha256": sha256(plan_path.read_bytes()).hexdigest(), **replay}


def _read_detector_gain(directory, plan, replay_library, verify_wavs):
    for name in ("program.wav", "detector.wav", "curve.json"):
        if (directory / name).read_bytes() != (directory.parent / name).read_bytes():
            raise ValueError(f"Detector gain capture uses a different {name}.")
    with wave.open(str(directory / "detector-pcm24.wav"), "rb") as audio:
        if audio.getparams()[:4] != (2, 3, 48000, 3) or audio.readframes(3) != b"\0\0\0\0\0\x80" * 3:
            raise ValueError("Expected a full-scale right-channel PCM24 detector.")
    observations = {}
    cases = (
        ("attenuated", "detector.wav", -6.020599913279624, {"curvePlan": plan}, (3444, -252)),
        ("boosted", "detector-pcm24.wav", 6.020599913279624, {}, (5793, -424)),
    )
    for name, detector, gain_db, curve, expected_sample in cases:
        report = read_measurement_json(directory / f"{name}.json")
        identities = verify_wavs(report, directory)
        levels = verify_sidechain_levels(report, directory, identities)
        if ([identities[role]["name"] for role in ("program", "detector", "output")]
                != ["program.wav", detector, f"{name}.wav"] or report["sidechain"] != {"detector": detector, **curve}
                or report["audioResult"].get("detectorGainDb") != gain_db):
            raise ValueError(f"Unexpected detector gain settings in the {name} report.")
        if _read_pcm16(directory / f"{name}.wav", 2)[1] != expected_sample:
            raise ValueError(f"Unexpected detector gain output for {name}.")
        observations[f"gain-{name}"] = {"verifiedFileIdentities": identities, "verifiedLevels": levels,
                                       "replayBlockFrames": [1, 3], "replayedOutput": identities["output"]}
        _replay_report(f"gain-{name}", report, directory, observations[f"gain-{name}"], replay_library)
    return observations


def _read_detector_gain_curve(directory, replay_library, verify_wavs, *, variant="explicit"):
    event = {"thresholdDb": -12.041199826559248, "ratio": 2}
    expected_plan = {"events": [event | {"frame": 0, "detectorGainDb": -6.020599913279624},
                                event | {"frame": 1, "thresholdDb": -18.06179973983887},
                                event | {"frame": 3, "detectorGainDb": 6.020599913279624},
                                event | {"frame": 4, "detectorGainDb": 0}]}
    if variant != "explicit":
        for point, omitted in zip(expected_plan["events"], (
            ("thresholdDb", "ratio"), ("ratio",), ("ratio",), ("thresholdDb", "ratio"),
        ), strict=True):
            for field in omitted:
                del point[field]
    if variant == "split":
        events = expected_plan["events"]
        change = events[2]
        events[2:3] = [{"frame": 3, "detectorGainDb": change["detectorGainDb"]},
                       {"frame": 3, "thresholdDb": change["thresholdDb"]}]
    prefix = "" if variant == "explicit" else f"{variant}-"
    output_name = f"{prefix}rendered.wav"
    plan = read_measurement_json(directory / f"{prefix}curve.json")
    report = read_measurement_json(directory / f"{prefix}report.json")
    identities = verify_wavs(report, directory)
    levels = verify_sidechain_levels(report, directory, identities)
    if (plan != expected_plan or report["sidechain"] != {"detector": "detector.wav", "curvePlan": plan}
            or report["audioResult"].get("detectorGainDb") != 6.020599913279624
            or [identities[role]["name"] for role in ("program", "detector", "output")]
            != ["program.wav", "detector.wav", output_name]):
        raise ValueError("Unexpected detector gain curve settings.")
    if _read_pcm16(directory / "program.wav", 2, frames=5) != ((16384, -8192),) * 5:
        raise ValueError("Unexpected detector gain curve program samples.")
    with wave.open(str(directory / "detector.wav"), "rb") as audio:
        if audio.getparams()[:4] != (2, 3, 48000, 5) or audio.readframes(5) != b"\0\0\0\0\0\x80" * 5:
            raise ValueError("Expected a full-scale right-channel PCM24 detector for the gain curve.")
    if (_read_pcm16(directory / output_name, 2, frames=5)
            != ((11585, -5793), (8192, -4096), (8192, -4096), (5793, -2896), (8192, -4096))
            or levels["windows"] != 5):
        raise ValueError("Detector gain curve does not reproduce the five expected output frames.")
    observation = {"verifiedFileIdentities": identities, "verifiedLevels": levels,
                   "replayBlockFrames": [1, 2, 5] if variant == "explicit" else [1, 5],
                   "replayedOutput": identities["output"]}
    case_name = "gain-curve" if variant == "explicit" else f"gain-curve-{variant}"
    _replay_report(case_name, report, directory, observation, replay_library)
    return observation


def _read_library_replays(directory, producer, expected):
    if producer is None:
        raise ValueError("Library replay evidence requires sidechain producer metadata.")
    library = producer["binaries"]["library"]
    replays = {}
    for kind, measurement in expected.items():
        replay = read_measurement_json(directory / f"{kind}.json")
        if not isinstance(replay, dict):
            raise ValueError(f"Invalid recorded library replay for {kind}.")
        actual_library = replay.get("verifiedProducerLibrary")
        if not isinstance(actual_library, dict) or any(
            actual_library.get(field) != library[field] for field in ("byteLength", "sha256")
        ):
            raise ValueError(f"The recorded replay library for {kind} does not match the producer.")
        blocks = replay.get("replayBlockFrames")
        if (not isinstance(blocks, list) or any(type(block) is not int for block in blocks)
                or any(replay.get(field) != value for field, value in measurement.items())):
            raise ValueError(f"The recorded library replay for {kind} does not match the saved measurement.")
        replays[kind] = replay
    return replays


def read_capture(directory, *, require_pcm24_automation=False, require_library_replays=False,
                 require_detector_handoff=False, require_detector_gain=False, require_detector_gain_curve=False,
                 require_sparse_detector_curve=False, require_split_detector_curve=False,
                 require_curve_digest=False, require_producer_binaries=False,
                 replay_handoff_library=None, replay_library=None):
    verify_wavs = partial(verify_sidechain_wavs, require_curve_digest=require_curve_digest)
    plan_path = directory / "curve.json"
    plan = read_measurement_json(plan_path)
    source = _read_pcm16(directory / "program.wav", 2)
    detector = _read_pcm16(directory / "detector.wav", 1)
    if source != ((-32768, 32767), (16384, -1200), (1, -1)) or detector != ((-32768,),) * 3:
        raise ValueError("Unexpected program or detector samples.")
    if plan != {"events": [{"frame": 1, "thresholdDb": -24.082399653118497, "ratio": 4}]}:
        raise ValueError("Unexpected sidechain curve plan.")
    observations = {}
    expected_replays = {}
    for kind, output_name, left_at_change in (("fixed", "sidechain-measured.wav", 8192),
                                              ("automated", "sidechain-curve-measured.wav", 2048)):
        report = read_measurement_json(directory / f"{kind}.json")
        identities = verify_wavs(report, directory)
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
        expected_replays[kind] = {"verifiedFileIdentities": identities, "verifiedLevels": levels,
                                  "replayedOutput": identities["output"], "replayBlockFrames": [1, 2]}
        _replay_report(f"pcm16-{kind}", report, directory, expected_replays[kind], replay_library)
    summary = {"curveSha256": sha256(plan_path.read_bytes()).hexdigest(), **observations}
    pcm24 = directory / "pcm24-automation"
    if require_pcm24_automation or pcm24.exists():
        automation = _read_pcm24_automation(pcm24, replay_library, verify_wavs)
        summary["pcm24Automation"] = automation
        expected_replays["pcm24-automation"] = {field: value for field, value in automation.items() if field != "curveSha256"}
    handoff = directory / "linked-stereo-detector"
    if require_detector_handoff or replay_handoff_library is not None or handoff.exists():
        summary["detectorHandoff"] = _read_detector_handoff(handoff, replay_handoff_library or replay_library, verify_wavs)
        for mode in ("fixed", "automated"):
            expected_replays[f"handoff-{mode}"] = summary["detectorHandoff"][f"{mode}-stereo"]
    gain_directory = directory / "detector-gain"
    if require_detector_gain and not gain_directory.is_dir():
        raise ValueError("Missing required detector-gain capture.")
    if gain_directory.exists():
        summary["detectorGain"] = _read_detector_gain(gain_directory, plan, replay_library, verify_wavs)
        expected_replays.update(summary["detectorGain"])
    gain_curve = directory / "detector-gain-curve"
    if (require_detector_gain_curve or require_sparse_detector_curve or require_split_detector_curve) and not gain_curve.is_dir():
        raise ValueError("Missing required detector-gain-curve capture.")
    if gain_curve.exists():
        summary["detectorGainCurve"] = _read_detector_gain_curve(gain_curve, replay_library, verify_wavs)
        expected_replays["gain-curve"] = summary["detectorGainCurve"]
        for variant, required, summary_key in (("sparse", require_sparse_detector_curve, "sparseDetectorGainCurve"),
                                               ("split", require_split_detector_curve, "splitDetectorGainCurve")):
            plan, report, output = (gain_curve / f"{variant}-{name}" for name in ("curve.json", "report.json", "rendered.wav"))
            variant_files = (plan, report, output)
            if required or any(path.exists() for path in variant_files):
                if not all(path.is_file() for path in variant_files):
                    raise ValueError(f"Missing required {variant} detector gain curve files.")
                summary[summary_key] = _read_detector_gain_curve(gain_curve, replay_library, verify_wavs, variant=variant)
                expected_replays[f"gain-curve-{variant}"] = summary[summary_key]
                if output.read_bytes() != (gain_curve / "rendered.wav").read_bytes():
                    raise ValueError(f"The {variant} detector gain curve output differs from the explicit curve output.")
    producer = directory / "producer.json"
    if producer.exists():
        summary["producer"] = read_sidechain_producer(producer)
    retained = directory / "producer-binaries"
    if require_producer_binaries or retained.exists():
        if "producer" not in summary:
            raise ValueError("Retained producer binaries require sidechain producer metadata.")
        for role, declared in summary["producer"]["binaries"].items():
            path = retained / role
            if not path.is_file():
                raise ValueError(f"Missing retained producer {role}.")
            actual = native_binary_identity(path)
            if any(actual[field] != declared[field] for field in ("byteLength", "sha256")):
                raise ValueError(f"The retained producer {role} differs from its recorded identity.")
        summary["verifiedProducerBinaries"] = summary["producer"]["binaries"]
    replay_directory = directory / "library-replays"
    if require_library_replays or replay_directory.exists():
        summary["libraryReplays"] = _read_library_replays(replay_directory, summary.get("producer"), expected_replays)
    if replay_library is not None:
        summary["freshReplayBlocks"] = {
            f"pcm16-{kind}": expected_replays[kind]["replayBlockFrames"] for kind in ("fixed", "automated")
        }
        if "pcm24-automation" in expected_replays:
            summary["freshReplayBlocks"]["pcm24-automation"] = expected_replays["pcm24-automation"]["replayBlockFrames"]
        summary["freshReplayBlocks"].update({
            f"handoff-{kind}": report["replayBlockFrames"] for kind, report in summary.get("detectorHandoff", {}).items()
        })
        summary["freshReplayBlocks"].update({
            name: report["replayBlockFrames"] for name, report in summary.get("detectorGain", {}).items()
        })
        for kind in ("gain-curve", "gain-curve-sparse", "gain-curve-split"):
            if kind in expected_replays:
                summary["freshReplayBlocks"][kind] = expected_replays[kind]["replayBlockFrames"]
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captures", type=Path, nargs="+", help="Directories containing retained CI measurements")
    parser.add_argument("--require-pcm24-automation", action="store_true", help="Require the block-boundary capture")
    parser.add_argument("--require-library-replays", action="store_true", help="Require replay receipts using the producer library")
    parser.add_argument("--require-producer-binaries", action="store_true", help="Require and hash the retained producer library and inspector")
    parser.add_argument("--require-detector-handoff", action="store_true", help="Require the linked stereo detector capture")
    parser.add_argument("--require-detector-gain", action="store_true", help="Require the attenuation and boost capture")
    parser.add_argument("--require-detector-gain-curve", action="store_true", help="Require the frame-addressed detector gain capture")
    parser.add_argument("--require-sparse-detector-curve", action="store_true", help="Require the sparse gain curve and explicit comparison")
    parser.add_argument("--require-split-detector-curve", action="store_true", help="Require the same-frame split gain curve and explicit comparison")
    parser.add_argument("--require-curve-digest", action="store_true", help="Require a verified SHA-256 in every automated report")
    replay_options = parser.add_mutually_exclusive_group()
    replay_options.add_argument("--replay-handoff-library", type=Path,
                                help="Re-render every handoff report with this local Portable DSP C ABI library")
    replay_options.add_argument("--replay-library", type=Path,
                                help="Re-render all retained reports with this local Portable DSP C ABI library")
    parser.add_argument("--require-source-commit", help="Require this Git commit in every producer record")
    parser.add_argument("--require-platform", action="append", default=[],
                        help="Require one capture for this platform; repeat to check a complete platform set")
    options = parser.parse_args()
    if options.require_source_commit is not None and not re.fullmatch("[0-9a-f]{40}", options.require_source_commit):
        parser.error("--require-source-commit requires a full Git commit SHA.")
    captures = {}
    expected = None
    expected_groups = {}
    observed_platforms = []
    source_commit = options.require_source_commit
    try:
        library = options.replay_library or options.replay_handoff_library
        replay_library = library.resolve(strict=True) if library is not None else None
        replay_identity = native_binary_identity(replay_library) if replay_library is not None else None
    except (ValueError, OSError) as error:
        parser.exit(1, f"Replay library: {error}\n")
    for directory in options.captures:
        try:
            if directory.name in captures:
                raise ValueError("Use distinct capture directory names.")
            observed = read_capture(directory, require_pcm24_automation=options.require_pcm24_automation,
                                    require_library_replays=options.require_library_replays,
                                    require_detector_handoff=options.require_detector_handoff,
                                    require_detector_gain=options.require_detector_gain,
                                    require_detector_gain_curve=options.require_detector_gain_curve,
                                    require_sparse_detector_curve=options.require_sparse_detector_curve,
                                    require_split_detector_curve=options.require_split_detector_curve,
                                    require_curve_digest=options.require_curve_digest,
                                    require_producer_binaries=options.require_producer_binaries,
                                    replay_handoff_library=replay_library if options.replay_handoff_library else None,
                                    replay_library=replay_library if options.replay_library else None)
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
            for key, label in (("pcm24Automation", "PCM24 automation"), ("detectorHandoff", "Detector handoff"),
                               ("detectorGain", "Detector gain"), ("detectorGainCurve", "Detector gain curve"),
                               ("sparseDetectorGainCurve", "Sparse detector gain curve"),
                               ("splitDetectorGainCurve", "Split detector gain curve")):
                if key in observed and expected_groups.setdefault(key, observed[key]) != observed[key]:
                    raise ValueError(f"{label} evidence differs between captures.")
        except (KeyError, TypeError, ValueError, OSError, RuntimeError, wave.Error, EOFError, struct.error) as error:
            parser.exit(1, f"{directory.name}: {error}\n")
        captures[directory.name] = observed
    if options.require_platform and sorted(observed_platforms) != sorted(options.require_platform):
        parser.exit(1, "Sidechain captures do not match the required platform set.\n")
    result = {"captures": captures}
    if replay_identity is not None:
        try:
            if native_binary_identity(replay_library) != replay_identity:
                raise ValueError("The native library changed during replay.")
        except (ValueError, OSError) as error:
            parser.exit(1, f"Replay library: {error}\n")
        if options.replay_library:
            render_count = sum(len(blocks) for capture in captures.values() for blocks in capture["freshReplayBlocks"].values())
            result["fullReplay"] = {"library": replay_identity, "renderCount": render_count}
        else:
            render_count = sum(len(report["replayBlockFrames"]) for capture in captures.values()
                               for report in capture["detectorHandoff"].values())
            result["handoffReplay"] = {"library": replay_identity, "renderCount": render_count}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
