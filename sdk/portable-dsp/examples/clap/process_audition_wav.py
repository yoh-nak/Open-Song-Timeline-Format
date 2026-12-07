# SPDX-License-Identifier: MIT
"""Apply high-pass and gain to the CLAP audition and verify the rendered PCM."""

import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

from compare_native_wav import CHANNELS, RATE, read_pcm


FRAMES = 67584
CUTOFF_HZ = 880
WINDOW = 384
CHOKE_FRAME = 61440


def run(*command):
    return subprocess.check_output(command, text=True, timeout=30)


def half_pcm(sample):
    return (sample + 1) // 2 if sample >= 0 else -((-sample + 1) // 2)


def solo_rms(samples):
    solo = samples[49152 * CHANNELS:53760 * CHANNELS]
    return math.sqrt(sum(sample * sample for sample in solo) / len(solo))


def process(library, wav_tool, source, output):
    examples = Path(__file__).resolve().parent.parent
    high_pass = examples / "c-api" / "portable_dsp_high_pass_wav.py"
    preview = examples / "standalone" / "wav_preview.py"
    filtered, wet = output / "high-pass.wav", output / "high-pass-half-gain.wav"
    dry_pcm = read_pcm(source, 3, FRAMES)

    def filter_wav(path, block):
        run(sys.executable, "-B", high_pass, library, source, path,
            "--cutoff-hz", str(CUTOFF_HZ), "--block-frames", str(block))
        return read_pcm(path, 3, FRAMES)

    filtered_pcm = filter_wav(filtered, 127)
    with tempfile.TemporaryDirectory() as folder:
        if filter_wav(Path(folder) / "other-blocks.wav", 509) != filtered_pcm:
            raise ValueError("The high-pass rendered different PCM with a different block size")

    run(wav_tool, filtered, wet, "0.5")
    wet_pcm = read_pcm(wet, 3, FRAMES)
    if any(actual != half_pcm(prior) for prior, actual in zip(filtered_pcm, wet_pcm, strict=True)):
        raise ValueError("The gain stage did not halve the filtered PCM")

    choke = CHOKE_FRAME * CHANNELS
    settled = (CHOKE_FRAME + WINDOW) * CHANNELS
    if any(dry_pcm[choke:]) or not any(wet_pcm[choke:settled]) or any(wet_pcm[settled:]):
        raise ValueError("Expected a short filter decay after the source choke and then silence")

    # Check the sustained A4 against the first-order filter's steady-state response.
    pole = 2 / (1 + math.tan(math.pi * CUTOFF_HZ / RATE)) - 1
    angle = math.tau * 440 / RATE
    high_pass_ratio = (1 + pole) * math.sin(angle / 2) / math.sqrt(1 + pole**2 - 2 * pole * math.cos(angle))
    dry_rms = solo_rms(dry_pcm)
    if dry_rms == 0:
        raise ValueError("The comparison input has no sustained A4")
    measured = solo_rms(wet_pcm) / dry_rms
    expected = high_pass_ratio * 0.5
    if abs(measured - expected) > 0.002:
        raise ValueError(f"Unexpected A4 level ratio: {measured:.6f}, expected {expected:.6f}")

    before, after = output / "before.json", output / "after.json"
    for audio, report in ((source, before), (wet, after)):
        report.write_text(run(wav_tool, "--inspect", audio, "--frames-per-window", str(WINDOW)),
                          encoding="utf-8")
    run(sys.executable, "-B", preview, before, output / "before-after.svg", "--compare", after)
    return {"frames": FRAMES, "sampleBits": 24, "cutoffHz": CUTOFF_HZ, "linearGain": 0.5,
            "measuredSoloRmsRatio": measured, "expectedSoloRmsRatio": expected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP C ABI library")
    parser.add_argument("wav_tool", type=Path, help="Built portable_dsp_wav_gain executable")
    parser.add_argument("source", type=Path, help="clap-24.wav from compare_native_wav.py --audition")
    parser.add_argument("output", type=Path, help="New directory for the processed WAVs and comparison")
    args = parser.parse_args()
    paths = [path.resolve(strict=True) for path in (args.library, args.wav_tool, args.source)]
    args.output.mkdir()
    print(json.dumps(process(*paths, args.output)))


if __name__ == "__main__":
    main()
