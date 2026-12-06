# SPDX-License-Identifier: MIT
"""Apply standalone Portable DSP tanh saturation to a PCM16 or PCM24 WAV."""

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_saturation_wav import describe_saturation_wav, process_saturation_wav, run_saturation_cli
from portable_dsp_tanh_saturator import TanhSaturator


def describe_tanh_wav():
    return describe_saturation_wav(
        "portable_dsp_wav_tanh_saturation", "Apply tanh to the driven wet signal in PCM16 or packed PCM24 and blend it with the dry input.",
        "tanh-saturation",
    )


def process_tanh_wav(library_path, source, destination, *, drive=1, ceiling=1, mix=1,
                     block_frames=DEFAULT_BLOCK_FRAMES):
    return process_saturation_wav(TanhSaturator, library_path, source, destination,
                                  drive=drive, ceiling=ceiling, mix=mix, block_frames=block_frames)


def main(argv=None):
    run_saturation_cli(__doc__, describe_tanh_wav, process_tanh_wav, argv)


if __name__ == "__main__":
    main()
