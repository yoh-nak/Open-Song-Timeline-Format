# SPDX-License-Identifier: MIT
"""Suppress a narrow band in a PCM16 or packed PCM24 WAV with standalone Portable DSP."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_notch
from portable_dsp_filter_wav import (
    describe_centered_biquad_wav, describe_centered_preview, preview_designed_biquad_wav,
    process_designed_biquad_wav, run_centered_wav_cli,
)


def describe_notch_wav():
    return describe_centered_biquad_wav(
        "portable_dsp_wav_notch", "Apply a notch to a PCM16 or packed PCM24 WAV.", "notch",
        q_description="Positive Q. Higher values produce a narrower notch.", extra={},
    )


def process_notch_wav(library_path, source, destination, *, center_hz, quality_factor,
                      block_frames=DEFAULT_BLOCK_FRAMES, start_frame=None, frame_count=None,
                      reject_clipping=False, include_clipping=False):
    """Write a filtered WAV or selected range at the source sample rate."""
    center_hz, quality_factor = map(float, (center_hz, quality_factor))
    result = process_designed_biquad_wav(library_path, source, destination, design=design_notch,
                                        settings={"center_hz": center_hz, "quality_factor": quality_factor},
                                        block_frames=block_frames, start_frame=start_frame, frame_count=frame_count,
                                        reject_clipping=reject_clipping, include_clipping=include_clipping)
    return result | {"centerHz": center_hz, "qualityFactor": quality_factor}


def describe_notch_preview():
    return describe_centered_preview(describe_notch_wav(), name="portable_dsp_wav_preview_notch",
                                     effect="notch filtering")


def preview_notch_wav(library_path, source, *, center_hz, quality_factor, block_frames=DEFAULT_BLOCK_FRAMES,
                       start_frame=None, frame_count=None, frames_per_window=None, include_clipping=False):
    settings = {"center_hz": float(center_hz), "quality_factor": float(quality_factor)}
    return preview_designed_biquad_wav(library_path, source, design=design_notch, settings=settings,
                                       block_frames=block_frames, start_frame=start_frame, frame_count=frame_count,
                                       frames_per_window=frames_per_window, include_clipping=include_clipping)


def main(argv=None):
    run_centered_wav_cli(__doc__, describe_notch_wav, process_notch_wav, argv,
                         preview=(describe_notch_preview, preview_notch_wav))


if __name__ == "__main__":
    main()
