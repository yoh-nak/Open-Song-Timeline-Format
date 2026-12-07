# SPDX-License-Identifier: MIT
"""Compress a mono or stereo PCM16 or PCM24 WAV with the standalone Portable DSP library."""

import argparse
from functools import partial
import json
import operator
import sys
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav,
                       process_pcm16_or_pcm24_wav_with_sidechain)
from portable_dsp_compressor import Compressor
from portable_dsp_native import ABI_VERSION


_DB = {"type": "number", "minimum": -120, "maximum": 24}
_RATIO = {"type": "number", "minimum": 1, "maximum": 1000}
_KNEE = {"type": "number", "minimum": 0, "maximum": 48}
_TIME = {"type": "integer", "minimum": 0, "maximum": 16777216}


def describe_compressor_wav(*, sidechain=False):
    """Describe the file operation without opening a WAV or loading the native library."""
    descriptor = describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_sidechain_compressor" if sidechain else "portable_dsp_wav_compressor",
        ("Compress PCM16 or packed PCM24 against a separate synchronized detector WAV."
         if sidechain else "Compress PCM16 or packed PCM24 with an internal linked peak detector and write a new WAV."),
        {"abiVersion": ABI_VERSION, "requires": "compressor-sidechain" if sidechain else "internal-detector-compressor"},
        required={
            "thresholdDb": _DB | {"description": "Detector threshold in dBFS."},
            "ratio": _RATIO | {"description": "Compression ratio above the threshold."},
        },
        optional={
            "kneeDb": _KNEE | {"default": 0, "description": "Transition width in dB."},
            "attackFrames": _TIME | {"default": 0, "description": "Attack time in input sample frames."},
            "releaseFrames": _TIME | {"default": 0, "description": "Release time in input sample frames."},
            "makeupDb": _DB | {"default": 0, "description": "Gain added after compression, in dB."},
        },
        output={
            "tailFrames": {"const": 0}, "thresholdDb": _DB, "ratio": _RATIO, "kneeDb": _KNEE,
            "attackFrames": _TIME, "releaseFrames": _TIME, "makeupDb": _DB,
        },
    )
    if sidechain:
        inputs = descriptor["inputSchema"]
        inputs["required"].append("sidechain")
        inputs["properties"]["sidechain"] = inputs["properties"]["source"] | {
            "description": "Mono or stereo detector WAV with the same sample rate and frame count as the program.",
        }
        result = descriptor["outputSchema"]
        result["required"].extend(("detectorChannels", "detectorSampleBits"))
        result["properties"].update({"detectorChannels": {"enum": [1, 2]}, "detectorSampleBits": {"enum": [16, 24]}})
        if sys.version_info >= (3, 12):
            result["properties"]["detectorContainerBits"] = {"const": 32}
    return descriptor


def process_compressor_wav(library_path, source, destination, *, threshold_db, ratio,
                           knee_db=0, attack_frames=0, release_frames=0, makeup_db=0,
                           block_frames=DEFAULT_BLOCK_FRAMES, sidechain=None):
    """Process a WAV in blocks, retaining its initial sample rate and frame count."""
    threshold_db, ratio, knee_db, makeup_db = map(float, (threshold_db, ratio, knee_db, makeup_db))
    attack_frames, release_frames = operator.index(attack_frames), operator.index(release_frames)
    prepare = partial(Compressor, library_path, threshold_db=threshold_db, ratio=ratio,
                      knee_db=knee_db, attack_frames=attack_frames, release_frames=release_frames, makeup_db=makeup_db)
    if sidechain is None:
        result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames)
    else:
        result = process_pcm16_or_pcm24_wav_with_sidechain(
            source, sidechain, destination, prepare=prepare, block_frames=block_frames,
        )
    return result | {
        "thresholdDb": threshold_db, "ratio": ratio, "kneeDb": knee_db,
        "attackFrames": attack_frames, "releaseFrames": release_frames, "makeupDb": makeup_db,
    }


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe_compressor_wav()))
        return
    if argv == ["--describe-sidechain"]:
        print(json.dumps(describe_compressor_wav(sidechain=True)))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor alone.")
    parser.add_argument("--describe-sidechain", action="store_true", help="Print only the sidechain JSON descriptor.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--threshold-db", type=float, required=True)
    parser.add_argument("--ratio", type=float, required=True)
    parser.add_argument("--knee-db", type=float, default=0)
    parser.add_argument("--attack-frames", type=int, default=0)
    parser.add_argument("--release-frames", type=int, default=0)
    parser.add_argument("--makeup-db", type=float, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--sidechain", help="Detector WAV aligned with the input WAV")
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    if options.describe_sidechain:
        parser.error("--describe-sidechain must be used on its own")
    try:
        result = process_compressor_wav(
            options.library, options.source, options.destination, threshold_db=options.threshold_db,
            ratio=options.ratio, knee_db=options.knee_db, attack_frames=options.attack_frames,
            release_frames=options.release_frames, makeup_db=options.makeup_db, block_frames=options.block_frames,
            sidechain=options.sidechain,
        )
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
