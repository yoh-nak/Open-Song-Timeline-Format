# SPDX-License-Identifier: MIT
"""Filter a PCM16 or packed PCM24 WAV using the installed Portable DSP C low-pass."""

from contextlib import contextmanager
from functools import partial
import operator

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav
from portable_dsp_filter_wav import describe_cutoff_wav, run_cutoff_wav_cli
from portable_dsp_low_pass import OnePoleLowPass
from portable_dsp_native import ABI_VERSION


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


def describe_low_pass_retune_wav():
    settings = {
        "cutoffHz": {"type": "number", "exclusiveMinimum": 0, "description": "Initial cutoff below input Nyquist."},
        "changeFrame": {"type": "integer", "minimum": 0, "description": "Zero-based input frame that uses the new cutoff."},
        "targetCutoffHz": {"type": "number", "exclusiveMinimum": 0, "description": "New cutoff below input Nyquist."},
    }
    return describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_low_pass_retune", "Change the low-pass cutoff at a source frame, retaining filter history.",
        {"abiVersion": ABI_VERSION, "requires": "low-pass-retune"},
        required=settings, optional={}, output=settings,
    )


class _CutoffChange:
    def __init__(self, processor, channels, frame, cutoff_hz):
        self.processor = processor
        self.channels = channels
        self.frame = frame
        self.cutoff_hz = cutoff_hz
        self.position = 0
        self.applied = False

    def process(self, block):
        end = self.position + len(block) // self.channels
        if not self.applied and self.frame < end:
            offset = (self.frame - self.position) * self.channels
            samples = memoryview(block)
            if offset:
                self.processor.process(samples[:offset])
            self.processor.set_cutoff(self.cutoff_hz)
            self.processor.process(samples[offset:])
            self.applied = True
        else:
            self.processor.process(block)
        self.position = end


def process_low_pass_retune_wav(library_path, source, destination, *, cutoff_hz, change_frame, target_cutoff_hz,
                                block_frames=DEFAULT_BLOCK_FRAMES):
    if isinstance(change_frame, bool):
        raise ValueError("The change frame must be an integer.")
    change_frame = operator.index(change_frame)
    if change_frame < 0:
        raise ValueError("The change frame must be nonnegative.")
    cutoff_hz, target_cutoff_hz = float(cutoff_hz), float(target_cutoff_hz)

    @contextmanager
    def prepare(**settings):
        with OnePoleLowPass(library_path, cutoff_hz=cutoff_hz, **settings) as low_pass:
            # Validate the target against the actual source rate before processing the first frame.
            low_pass.set_cutoff(target_cutoff_hz)
            low_pass.set_cutoff(cutoff_hz)
            processor = _CutoffChange(low_pass, settings["channels"], change_frame, target_cutoff_hz)
            yield processor
            if not processor.applied:
                raise ValueError("The change frame must be inside the input WAV.")

    result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames)
    return result | {"cutoffHz": cutoff_hz, "changeFrame": change_frame, "targetCutoffHz": target_cutoff_hz}


def main(argv=None):
    run_cutoff_wav_cli(__doc__, describe_low_pass_wav, process_low_pass_wav, argv,
                       retune=(describe_low_pass_retune_wav, process_low_pass_retune_wav))


if __name__ == "__main__":
    main()
