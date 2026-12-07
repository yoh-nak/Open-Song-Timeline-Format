# SPDX-License-Identifier: MIT
"""Compare the archived audition source against the saved graph's rendered WAV."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from ostf_sdk import OstfpLimits, inspect_native_ostfp_candidate

STANDALONE = Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/standalone"
sys.path.insert(0, str(STANDALONE))
from wav_preview import compare_peaks, draw_preview


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("audition", type=Path, help="Directory with filter.ostfp, output.wav and receipt.json")
    parser.add_argument("wav_tool", type=Path, help="Built portable_dsp_wav_gain executable")
    parser.add_argument("output", type=Path, help="Unused directory for the SVG and level evidence")
    args = parser.parse_args()

    receipt = json.loads((args.audition / "receipt.json").read_bytes())
    package_bytes = (args.audition / "filter.ostfp").read_bytes()
    limits = OstfpLimits(max_archive_bytes=1048576, max_expanded_bytes=1048576, max_members=12)
    project = inspect_native_ostfp_candidate(package_bytes, limits)
    source = project.resolve_resource(project.score_path, "coreResource", "audition-source").copy_bytes()
    rendered = (args.audition / "output.wav").read_bytes()
    source_hash, output_hash = sha256(source).hexdigest(), sha256(rendered).hexdigest()
    if (receipt.get("sourceResourceId"), receipt.get("sourceWavSha256"), receipt.get("outputWavSha256")) != (
        "audition-source", source_hash, output_hash,
    ):
        raise ValueError("The archived source or rendered WAV differs from the audition receipt.")

    wav_tool = args.wav_tool.resolve(strict=True)

    def inspect(path):
        return json.loads(subprocess.check_output(
            [wav_tool, "--inspect", path, "--frames-per-window", "384", "--include-window-rms"], timeout=30,
        ))

    with TemporaryDirectory() as staging:
        dry, wet = Path(staging) / "source.wav", Path(staging) / "output.wav"
        dry.write_bytes(source)
        wet.write_bytes(rendered)
        before, after = inspect(dry), inspect(wet)

    audio_shape = receipt["sampleRateHz"], receipt["channels"], receipt["frames"], 24
    for report in (before, after):
        if tuple(report[key] for key in ("sampleRateHz", "channels", "frames", "sampleBits")) != audio_shape:
            raise ValueError("The measured WAV does not match the audition clock or PCM24 format.")

    comparison = compare_peaks(before, after, include_rms=True, include_window_rms=True)
    comparison.update({"projectSha256": sha256(package_bytes).hexdigest(), "sourceWavSha256": source_hash,
                       "outputWavSha256": output_hash})
    svg = draw_preview(before, comparison=after, plot_rms=True)
    args.output.mkdir()
    (args.output / "source.wav").write_bytes(source)
    (args.output / "levels.json").write_text(json.dumps(comparison, indent=2) + "\n", encoding="utf8", newline="\n")
    (args.output / "levels.svg").write_text(svg, encoding="utf8", newline="\n")


if __name__ == "__main__":
    main()
