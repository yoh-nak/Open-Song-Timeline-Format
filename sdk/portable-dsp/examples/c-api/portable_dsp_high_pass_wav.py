# SPDX-License-Identifier: MIT
"""Filter a PCM16 or packed PCM24 WAV using the installed Portable DSP high-pass design."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_first_order_high_pass
from portable_dsp_filter_wav import describe_cutoff_wav, process_designed_biquad_wav, run_cutoff_wav_cli


def describe_high_pass_wav():
    return describe_cutoff_wav(
        "portable_dsp_wav_high_pass", "Apply a first-order high-pass to a PCM16 or packed PCM24 WAV.",
        "first-order-high-pass",
    )


def process_high_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES,
                          start_frame=None, frame_count=None):
    cutoff_hz = float(cutoff_hz)

    result = process_designed_biquad_wav(library_path, source, destination, design=design_first_order_high_pass,
                                        settings={"cutoff_hz": cutoff_hz}, block_frames=block_frames,
                                        start_frame=start_frame, frame_count=frame_count)
    return result | {"cutoffHz": cutoff_hz}


def main(argv=None):
    run_cutoff_wav_cli(__doc__, describe_high_pass_wav, process_high_pass_wav, argv)


if __name__ == "__main__":
    main()
