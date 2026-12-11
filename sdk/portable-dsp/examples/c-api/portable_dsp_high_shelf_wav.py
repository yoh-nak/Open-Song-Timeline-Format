# SPDX-License-Identifier: MIT
"""Adjust the high end of a PCM16 or packed PCM24 WAV with standalone Portable DSP."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_high_shelf
from portable_dsp_filter_wav import (
    describe_centered_biquad_wav, describe_centered_preview, preview_designed_biquad_wav,
    process_designed_biquad_wav, run_centered_wav_cli,
)


def describe_high_shelf_wav():
    return describe_centered_biquad_wav(
        "portable_dsp_wav_high_shelf", "Apply a monotonic high shelf to a PCM16 or packed PCM24 WAV.",
        "biquad-design-high-shelf",
        extra={"gainDb": {"type": "number", "description": "Signed high-frequency gain in dB. Zero produces bypass."}},
    )


def process_high_shelf_wav(library_path, source, destination, *, center_hz, gain_db,
                          block_frames=DEFAULT_BLOCK_FRAMES, start_frame=None, frame_count=None,
                          reject_clipping=False, include_clipping=False, expected_input_identities=None):
    """Write a high-shelf-filtered WAV or selected range at the source sample rate."""
    settings = {"center_hz": float(center_hz), "gain_db": float(gain_db)}
    return process_designed_biquad_wav(
        library_path, source, destination, design=design_high_shelf, filter_name="biquad-design-high-shelf",
        settings=settings, block_frames=block_frames, start_frame=start_frame, frame_count=frame_count,
        reject_clipping=reject_clipping, include_clipping=include_clipping,
        expected_input_identities=expected_input_identities,
    )


def describe_high_shelf_preview():
    return describe_centered_preview(
        describe_high_shelf_wav(), name="portable_dsp_wav_preview_high_shelf", effect="high-shelf filtering",
        accepts_gain=True, accepts_quality_factor=False,
    )


def preview_high_shelf_wav(library_path, source, *, center_hz, gain_db, block_frames=DEFAULT_BLOCK_FRAMES,
                          start_frame=None, frame_count=None, frames_per_window=None, include_clipping=False,
                          include_input_identities=False):
    settings = {"center_hz": float(center_hz), "gain_db": float(gain_db)}
    return preview_designed_biquad_wav(
        library_path, source, design=design_high_shelf, filter_name="biquad-design-high-shelf",
        settings=settings, block_frames=block_frames, start_frame=start_frame, frame_count=frame_count,
        frames_per_window=frames_per_window, include_clipping=include_clipping,
        include_input_identities=include_input_identities,
    )


def main(argv=None):
    run_centered_wav_cli(
        __doc__, describe_high_shelf_wav, process_high_shelf_wav, argv,
        preview=(describe_high_shelf_preview, preview_high_shelf_wav), accepts_gain=True, accepts_quality_factor=False,
    )


if __name__ == "__main__":
    main()
