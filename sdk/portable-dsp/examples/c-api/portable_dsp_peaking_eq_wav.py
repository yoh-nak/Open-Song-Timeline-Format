# SPDX-License-Identifier: MIT
"""Boost or cut a band in a PCM16 or packed PCM24 WAV with standalone Portable DSP."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_peaking_eq
from portable_dsp_filter_wav import (
    describe_centered_biquad_wav, describe_centered_preview, preview_designed_biquad_wav,
    process_designed_biquad_wav, run_centered_wav_cli,
)


def describe_peaking_eq_wav():
    return describe_centered_biquad_wav(
        "portable_dsp_wav_peaking_eq", "Apply a bell EQ to a PCM16 or packed PCM24 WAV.", "peaking-eq",
        q_description="Audio EQ Cookbook peaking Q.",
        extra={"gainDb": {"type": "number", "description": "Signed gain at the center in dB. Zero produces bypass."}},
    )


def process_peaking_eq_wav(library_path, source, destination, *, center_hz, quality_factor, gain_db,
                           block_frames=DEFAULT_BLOCK_FRAMES, start_frame=None, frame_count=None,
                           reject_clipping=False, include_clipping=False, expected_input_identities=None):
    """Write a filtered WAV or selected range at the source sample rate."""
    center_hz, quality_factor, gain_db = map(float, (center_hz, quality_factor, gain_db))

    return process_designed_biquad_wav(library_path, source, destination, design=design_peaking_eq, filter_name="peaking-eq",
                                        settings={"center_hz": center_hz, "quality_factor": quality_factor, "gain_db": gain_db},
                                        block_frames=block_frames, start_frame=start_frame, frame_count=frame_count,
                                        reject_clipping=reject_clipping, include_clipping=include_clipping,
                                        expected_input_identities=expected_input_identities)


def describe_peaking_eq_preview():
    return describe_centered_preview(describe_peaking_eq_wav(), name="portable_dsp_wav_preview_peaking_eq",
                                     effect="peaking EQ", accepts_gain=True)


def preview_peaking_eq_wav(library_path, source, *, center_hz, quality_factor, gain_db, block_frames=DEFAULT_BLOCK_FRAMES,
                       start_frame=None, frame_count=None, frames_per_window=None, include_clipping=False,
                       include_input_identities=False):
    settings = {"center_hz": float(center_hz), "quality_factor": float(quality_factor), "gain_db": float(gain_db)}
    return preview_designed_biquad_wav(library_path, source, design=design_peaking_eq, filter_name="peaking-eq", settings=settings,
                                       block_frames=block_frames, start_frame=start_frame, frame_count=frame_count,
                                       frames_per_window=frames_per_window, include_clipping=include_clipping,
                                       include_input_identities=include_input_identities)


def main(argv=None):
    run_centered_wav_cli(__doc__, describe_peaking_eq_wav, process_peaking_eq_wav, argv,
                         preview=(describe_peaking_eq_preview, preview_peaking_eq_wav), accepts_gain=True)


if __name__ == "__main__":
    main()
