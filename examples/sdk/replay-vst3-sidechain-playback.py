# SPDX-License-Identifier: MIT
"""Retain and replay two rates of VST3 sidechain software playback evidence."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
from runpy import run_path
from shutil import copyfile
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
TRACE = run_path(str(HERE / "check-vst3-sidechain-callback-trace.py"))
EXPORT = run_path(str(HERE / "check-vst3-sidechain-host-exports.py"))
PROBE = TRACE["PROBE"]
MODULE = "ostf_vst3_sidechain_fixture.vst3"
RATES = (44100, 48000)
CASE_FILES = ("host-observation.json", "first.project", "program.wav", "detector.wav",
              "trace/vst3-sidechain-0.json", "trace/vst3-sidechain-0.f32le")


def replay(directory, reference):
    def member(name):
        return PROBE["retained"](directory, name)

    module = member(MODULE)
    results = {}
    for rate in RATES:
        observation, project, program, detector, trace, pcm = (
            member(f"{rate}/{name}") for name in CASE_FILES)
        result = TRACE["verify"](reference, observation, module, trace, pcm)
        host = json.loads(observation.read_bytes())
        host_identity = host["host"]
        if (type(host_identity["byteLength"]) is not int or host_identity["byteLength"] <= 0
                or not re.fullmatch(r"[a-f0-9]{64}", host_identity["sha256"])):
            raise ValueError(f"Invalid recorded host identity at {rate} Hz.")
        project_identity = PROBE["identity"](project)
        if project_identity != host["processes"][0]["project"] or result["sampleRateHz"] != rate:
            raise ValueError(f"Native project or sample rate differs from the {rate} Hz observation.")
        if result["callsExceedingBlockDuration"]:
            raise ValueError(f"A measured processor call exceeded its block duration at {rate} Hz.")
        _, _, fixtures = EXPORT["fixture"](reference, rate)
        inputs = {}
        for wav in (program, detector):
            if wav.stat().st_size != len(fixtures[wav.name]) or wav.read_bytes() != fixtures[wav.name]:
                raise ValueError(f"The {rate} Hz input differs from the reference: {wav.name}.")
            inputs[wav.name] = PROBE["identity"](wav)
        results[str(rate)] = {**result, "host": host_identity, "project": project_identity, "inputs": inputs}
    if results["44100"]["host"] != results["48000"]["host"]:
        raise ValueError("Expected one host build across both sample rates.")
    return {"format": "OSTF-Vst3SidechainPlaybackPair-1",
            "scope": "realtime-processor-call-software-playback", "rates": results}


def retain(directory, reference, destination, report):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".playback-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        staged.mkdir()
        probe = PROBE["verify"](reference, require_partitions=True)
        PROBE["retain_verified"](reference, staged / "probe", probe, None)
        names = [MODULE] + [f"{rate}/{name}" for rate in RATES for name in CASE_FILES]
        for name in names:
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(PROBE["retained"](directory, name), target)
        if replay(staged, staged / "probe") != report:
            raise ValueError("Playback evidence changed while retaining it.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--reference", type=Path, help="Use a reference receipt outside the playback directory")
    parser.add_argument("--retain", type=Path, help="Copy the verified inputs into a new directory")
    args = parser.parse_args()
    reference = args.reference if args.reference is not None else args.directory / "probe"
    try:
        report = replay(args.directory, reference)
        if args.retain is not None:
            retain(args.directory, reference, args.retain, report)
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay VST3 playback evidence: {error}\n")


if __name__ == "__main__":
    main()
