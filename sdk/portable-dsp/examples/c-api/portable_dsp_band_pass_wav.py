# SPDX-License-Identifier: MIT
"""Isolate a frequency band in a PCM16 or packed PCM24 WAV with standalone Portable DSP."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_band_pass
from portable_dsp_filter_wav import describe_centered_biquad_wav, process_designed_biquad_wav, run_centered_wav_cli


def describe_band_pass_wav():
    return describe_centered_biquad_wav(
        "portable_dsp_wav_band_pass", "Apply a unity-peak band-pass to a PCM16 or packed PCM24 WAV.", "bandPass",
        q_description="Positive Q. Higher values produce a narrower passband.", extra={},
    )


def process_band_pass_wav(library_path, source, destination, *, center_hz, quality_factor,
                          block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a filtered WAV at the source sample rate and duration."""
    center_hz, quality_factor = map(float, (center_hz, quality_factor))
    result = process_designed_biquad_wav(library_path, source, destination, design=design_band_pass,
                                        settings={"center_hz": center_hz, "quality_factor": quality_factor},
                                        block_frames=block_frames)
    return result | {"centerHz": center_hz, "qualityFactor": quality_factor}


def main(argv=None):
    run_centered_wav_cli(__doc__, describe_band_pass_wav, process_band_pass_wav, argv)


if __name__ == "__main__":
    main()
