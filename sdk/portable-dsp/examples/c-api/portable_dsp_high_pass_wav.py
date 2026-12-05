# SPDX-License-Identifier: MIT
"""Filter a PCM16 WAV in blocks using the installed Portable DSP high-pass design."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_wav
from portable_dsp_biquad import Biquad, design_first_order_high_pass
from portable_dsp_filter_wav import describe_cutoff_wav, run_cutoff_wav_cli


def describe_high_pass_wav():
    return describe_cutoff_wav(
        "portable_dsp_wav_high_pass", "Apply a first-order high-pass to a PCM16 WAV and write a new file.",
        "first-order-high-pass",
    )


def process_high_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES):
    cutoff_hz = float(cutoff_hz)

    def prepare(*, sample_rate_hz, max_block_frames, channels):
        coefficients = design_first_order_high_pass(library_path, sample_rate_hz=sample_rate_hz, cutoff_hz=cutoff_hz)
        return Biquad(library_path, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                      channels=channels, coefficients=coefficients)

    result = process_pcm16_wav(source, destination, prepare=prepare, block_frames=block_frames)
    return result | {"cutoffHz": cutoff_hz}


def main(argv=None):
    run_cutoff_wav_cli(__doc__, describe_high_pass_wav, process_high_pass_wav, argv)


if __name__ == "__main__":
    main()
