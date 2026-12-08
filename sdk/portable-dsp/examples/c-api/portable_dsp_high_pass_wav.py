# SPDX-License-Identifier: MIT
"""Filter a PCM16 or packed PCM24 WAV using the installed Portable DSP high-pass design."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_first_order_high_pass
from portable_dsp_filter_wav import (
    describe_cutoff_wav, describe_fixed_cutoff_preview, prepare_designed_biquad, preview_fixed_filter,
    render_fixed_filter, run_cutoff_wav_cli,
)


def describe_high_pass_wav():
    return describe_cutoff_wav(
        "portable_dsp_wav_high_pass", "Apply a first-order high-pass to a PCM16 or packed PCM24 WAV.",
        "first-order-high-pass",
    )


def process_high_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES,
                          start_frame=None, frame_count=None, expected_input_identities=None, reject_clipping=False,
                          include_clipping=False):
    cutoff_hz = float(cutoff_hz)
    prepare = prepare_designed_biquad(library_path, design=design_first_order_high_pass, settings={"cutoff_hz": cutoff_hz})
    return render_fixed_filter(source, destination, prepare=prepare, filter_name="first-order-high-pass",
                               parameters={"cutoffHz": cutoff_hz}, block_frames=block_frames, start_frame=start_frame,
                               frame_count=frame_count, expected_input_identities=expected_input_identities,
                               reject_clipping=reject_clipping, include_clipping=include_clipping)


def describe_high_pass_preview():
    return describe_fixed_cutoff_preview(describe_high_pass_wav(), name="portable_dsp_wav_preview_high_pass",
                                         filter_name="high-pass")


def preview_high_pass_wav(library_path, source, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES,
                          frames_per_window=None, include_clipping=False, start_frame=None, frame_count=None,
                          include_input_identities=False):
    cutoff_hz = float(cutoff_hz)
    prepare = prepare_designed_biquad(library_path, design=design_first_order_high_pass,
                                      settings={"cutoff_hz": cutoff_hz})
    return preview_fixed_filter(source, prepare=prepare, filter_name="first-order-high-pass", parameters={"cutoffHz": cutoff_hz},
                                block_frames=block_frames, frames_per_window=frames_per_window,
                                include_clipping=include_clipping, start_frame=start_frame, frame_count=frame_count,
                                include_input_identities=include_input_identities)


def main(argv=None):
    run_cutoff_wav_cli(__doc__, describe_high_pass_wav, process_high_pass_wav, argv,
                       fixed_preview=(describe_high_pass_preview, preview_high_pass_wav))


if __name__ == "__main__":
    main()
