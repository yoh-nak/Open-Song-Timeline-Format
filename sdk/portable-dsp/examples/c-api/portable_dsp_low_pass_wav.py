# SPDX-License-Identifier: MIT
"""Filter a PCM16 or packed PCM24 WAV using the installed Portable DSP C low-pass."""

from functools import partial

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_filter_wav import describe_cutoff_wav, run_cutoff_wav_cli
from portable_dsp_low_pass import OnePoleLowPass


def describe_low_pass_wav():
    return describe_cutoff_wav(
        "portable_dsp_wav_low_pass", "Apply a one-pole low-pass to a PCM16 or packed PCM24 WAV.",
        "one-pole-low-pass",
    )


def process_low_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES):
    cutoff_hz = float(cutoff_hz)
    result = process_pcm16_or_pcm24_wav(
        source, destination, prepare=partial(OnePoleLowPass, library_path, cutoff_hz=cutoff_hz),
        block_frames=block_frames,
    )
    return result | {"cutoffHz": cutoff_hz}


def main(argv=None):
    run_cutoff_wav_cli(__doc__, describe_low_pass_wav, process_low_pass_wav, argv)


if __name__ == "__main__":
    main()
