# SPDX-License-Identifier: MIT
"""Export VST3 sidechain fixture inputs and verify independent mono-route stereo bounces."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
from struct import iter_unpack, pack
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "tools-editing"))
from check_sidechain_daw_wave import float_wave, read_wave

PROBE = run_path(str(HERE / "check-sidechain-process-evidence.py"))
FORMAT = "OSTF-Vst3SidechainMonoExport-1"


def fixture(evidence, rate):
    report = PROBE["verify"](evidence, require_partitions=True)
    case = next(case for case in report["vst3Partitions"] if case["observation"]["sampleRateHz"] == rate)
    frames = case["observation"]["frames"]

    def repeat(pattern):
        return (pack("<4f", *pattern) * ((frames + 3) // 4))[:frames * 4]

    expected = (evidence / case["pcm"]["baseline"]["name"]).read_bytes()[:frames * 4]
    return frames, expected, {
        "program.wav": float_wave(repeat(PROBE["PARTITION_PROGRAM"]), 1, rate),
        "detector.wav": float_wave(repeat(PROBE["PARTITION_DETECTOR"]), 1, rate),
        "expected-left.wav": float_wave(expected, 1, rate),
    }


def prepare(directory, evidence, rate):
    _, _, files = fixture(evidence, rate)
    directory.mkdir()
    for name, content in files.items():
        (directory / name).write_bytes(content)


def verify(directory, evidence, rate, first, reopened):
    frames, expected, files = fixture(evidence, rate)
    for name, content in files.items():
        if (directory / name).read_bytes() != content:
            raise ValueError(f"DAW input fixture differs: {name}")
    reference = tuple(value for value, in iter_unpack("<f", expected))
    exports = {}
    decoded = {}
    for label, path in (("first", first), ("reopened", reopened)):
        actual_rate, samples, identity, encoding = read_wave(path, max_bytes=2 * 1024 * 1024)
        if (actual_rate, len(samples), encoding) != (rate, frames * 2, "float32"):
            raise ValueError(f"Unexpected Float32 export rate, length or encoding: {label}")
        if any(samples[1::2]):
            raise ValueError(f"Right channel is not silent for the mono left route: {label}")
        maximum = max(abs(actual - wanted) for actual, wanted in zip(samples[::2], reference))
        if maximum > 2 ** -24:
            raise ValueError(f"Export differs from the mono left reference: {label} ({maximum})")
        exports[label] = {"wav": identity, "maxAbsoluteError": maximum}
        decoded[label] = pack(f"<{len(samples)}f", *samples)
    if decoded["first"] != decoded["reopened"]:
        raise ValueError("Decoded output PCM changed after reopening.")
    return {"format": FORMAT, "sampleRateHz": rate, "frames": frames, "exports": exports,
            "scope": "offline-float32-export",
            "inputs": {name: {"byteLength": len(content), "sha256": sha256(content).hexdigest()}
                       for name, content in files.items()},
            "probeReceipt": PROBE["identity"](evidence / "receipt.json"),
            "decodedPcmSha256": sha256(decoded["reopened"]).hexdigest(), "reopenedPcmByteEqual": True}


def compare(first, peer):
    for key in ("sampleRateHz", "frames", "inputs", "probeReceipt", "decodedPcmSha256"):
        if first[key] != peer[key]:
            raise ValueError(f"Host export comparison differs at {key}.")
    return {"format": "OSTF-Vst3SidechainHostExportPair-1", "first": first, "peer": peer,
            "pcmByteEqualBetweenHosts": True}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--rate", type=int, choices=(44100, 48000), required=True)
    parser.add_argument("--exports", nargs=2, type=Path, metavar=("FIRST_WAV", "REOPENED_WAV"))
    parser.add_argument("--peer", nargs=3, type=Path, metavar=("FIXTURE", "FIRST_WAV", "REOPENED_WAV"),
                        help="Also verify a second host's exports and require identical decoded PCM.")
    args = parser.parse_args()
    if args.peer and not args.exports:
        parser.error("--peer requires --exports.")
    try:
        if args.exports:
            result = verify(args.directory, args.evidence, args.rate, *args.exports)
            if args.peer:
                directory, *exports = args.peer
                if directory.resolve() == args.directory.resolve():
                    raise ValueError("Host comparison requires separate fixture directories.")
                result = compare(result, verify(directory, args.evidence, args.rate, *exports))
            print(json.dumps(result, indent=2))
        else:
            prepare(args.directory, args.evidence, args.rate)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Sidechain host export check failed: {error}\n")


if __name__ == "__main__":
    main()
