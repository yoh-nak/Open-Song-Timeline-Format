# SPDX-License-Identifier: MIT
"""Compare a direct CLAP score audition with a retained native VST3 host pair."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, pack
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError

vst3 = import_module("replay-vst3-score-tuning")


def assess(pair, state, captured):
    plan = pair["observations"]["primary"]
    frames = plan["frames"]
    if sha256(state).hexdigest() != plan["stateSha256"]:
        raise ValueError("CLAP schedule bytes differ from the VST3 Score projection.")
    observed = json.loads(captured)
    if (not isinstance(observed, dict) or observed.get("sampleRateHz") != plan["sampleRateHz"]
            or observed.get("frames") != frames or observed.get("blockPartitions") != [[257, 509], [113]]):
        raise ValueError("The CLAP capture must compare both specified block partitions at 48 kHz.")
    events = plan["events"]
    releases = [{"frame": event["frame"] + vst3.planner.RELEASE_FRAMES, "noteId": event["noteId"], "pitch": event["pitch"]}
                for event in events if event["kind"] == "note-off"]
    releases.sort(key=lambda event: (event["frame"], event["noteId"], event["pitch"]))
    if observed.get("endEvents") != releases:
        raise ValueError("The CLAP end notifications differ from the Score note addresses or release frames.")
    samples = observed.get("pcm")
    if (not isinstance(samples, list) or len(samples) != frames * 2
            or any(type(value) not in (int, float) or not -8 <= value <= 8 or not isfinite(value) for value in samples)):
        raise ValueError("Expected complete finite CLAP Float32 stereo PCM.")
    pcm = pack(f"<{len(samples)}f", *samples)
    return pcm, {"endEvents": releases, "blockPartitions": observed["blockPartitions"],
                 "maxAbsoluteReferenceError": vst3.score_pcm_error(events, pcm, frames)}


def compare(pair_directory, state, captured):
    pair = vst3.replay_pair(pair_directory)
    pcm, result = assess(pair, state, captured)
    comparison = {}
    for role, capture in pair["observations"].items():
        native = vst3.read_bounded(pair_directory / role / "first/audio.f32le", len(pcm))
        identity = sha256(native).hexdigest()
        if identity != capture["captures"]["first"]["pcmSha256"]:
            raise ValueError(f"Native PCM for {role} changed during verification.")
        error = max(abs(a - b) for (a,), (b,) in zip(iter_unpack("<f", pcm), iter_unpack("<f", native), strict=True))
        if error > vst3.TOLERANCE:
            raise ValueError(f"CLAP and {role} VST3 PCM differ beyond the fixture tolerance.")
        comparison[role] = {"maxAbsoluteDifference": error, "samePcmBytes": pcm == native,
                            "nativePcmSha256": identity}
    return {"status": "verified", "scope": "direct-clap-reference-and-retained-vst3-score-pair",
            "sdkVersion": SDK_VERSION, "scoreSha256": pair["observations"]["primary"]["scoreSha256"],
            "stateSha256": sha256(state).hexdigest(), "clapCaptureSha256": sha256(captured).hexdigest(),
            "clapPcmSha256": sha256(pcm).hexdigest(), "absoluteTolerance": vst3.TOLERANCE,
            **result, "vst3Comparison": comparison}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pair", type=Path, help="Verified two-host VST3 Score Tuning capture")
    parser.add_argument("--native", nargs=2, type=Path, metavar=("HOST", "MODULE"))
    parser.add_argument("--export", type=Path, help="New output directory for a live CLAP capture")
    parser.add_argument("--verify", type=Path, help="Replay captured PCM without launching a module")
    parser.add_argument("--retain", type=Path, help="Copy a verified capture into a new directory")
    args = parser.parse_args()
    if not ((args.native and args.export and not args.verify) or (args.verify and not args.native and not args.export)):
        parser.error("Supply either --native with --export, or --verify.")
    if args.retain and not args.verify:
        parser.error("--retain requires --verify.")
    try:
        if args.verify:
            directory = args.verify
            state = vst3.read_bounded(directory / "schedule.bin", 2060)
            captured = vst3.read_bounded(directory / "clap.json", 1_000_000)
            report = compare(args.pair, state, captured)
            receipt = vst3.read_bounded(directory / "report.json", 16_384)
            saved = json.loads(receipt)
            if report != saved["comparison"]:
                raise ValueError("The regenerated CLAP comparison differs from the retained report.")
            if args.retain:
                args.retain.mkdir()
                for name, data in (("schedule.bin", state), ("clap.json", captured), ("report.json", receipt)):
                    (args.retain / name).write_bytes(data)
        else:
            host, module = (path.resolve(strict=True) for path in args.native)
            plan = vst3.replay_pair(args.pair)["observations"]["primary"]
            state = vst3.planner.encode(plan["events"])
            with TemporaryDirectory() as temporary:
                path = Path(temporary) / "schedule.bin"
                path.write_bytes(state)
                command = [str(host), str(module), "--sine-native-score-tuning", str(path)]
                captured = subprocess.check_output(command, timeout=30)
                path.write_bytes(state[:-1])
                rejected = subprocess.run(command, capture_output=True, timeout=30, check=False)
                if rejected.returncode != 3 or rejected.stdout:
                    raise ValueError("The reference CLAP host accepted a truncated schedule.")
            report = compare(args.pair, state, captured)
            args.export.mkdir()
            (args.export / "schedule.bin").write_bytes(state)
            (args.export / "clap.json").write_bytes(captured)
            (args.export / "report.json").write_text(json.dumps({
                "hostSha256": sha256(host.read_bytes()).hexdigest(),
                "moduleSha256": sha256(module.read_bytes()).hexdigest(),
                "truncatedScheduleRejected": True, "comparison": report,
            }, indent=2) + "\n", encoding="utf-8")
    except (KeyError, OSError, ValueError, SdkError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not verify the CLAP score audition: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
