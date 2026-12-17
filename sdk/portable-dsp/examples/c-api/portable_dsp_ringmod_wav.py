# SPDX-License-Identifier: MIT
"""Multiply a PCM WAV by a sine oscillator or a synchronized carrier WAV."""

import argparse
from contextlib import nullcontext
import json
import math
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav,
                       process_pcm16_or_pcm24_wav_with_sidechain)


class _Ring:
    supports_sidechain = True

    def __init__(self, channels, mix, step, phase):
        self.channels = channels
        self.mix = mix
        self.step = step
        self.phase = phase
        self.frame = 0

    def process(self, block):
        for i in range(0, len(block), self.channels):
            # Absolute frame index keeps the oscillator independent of block boundaries.
            carrier = math.sin(math.tau * ((self.frame * self.step + self.phase) % 1))
            gain = (1 - self.mix) + self.mix * carrier
            for ch in range(self.channels):
                block[i+ch] *= gain
            self.frame += 1

    def process_sidechain(self, samples, detection, *, detector_channels):
        if detector_channels > self.channels:
            raise ValueError("A stereo carrier requires a stereo source.")
        for i in range(len(samples)):
            j = i if detector_channels == self.channels else i // self.channels
            samples[i] *= (1 - self.mix) + self.mix * detection[j]


def render(source, destination, *, carrier_hz=None, carrier_wav=None, phase_deg=None,
           mix=1, block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a new WAV with the source layout. Return render statistics."""
    if type(mix) not in (float, int) or not 0 <= mix <= 1:
        raise ValueError("Mix must be between 0 and 1.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")
    if carrier_wav is None:
        carrier_hz = 110 if carrier_hz is None else carrier_hz
        phase_deg = 0 if phase_deg is None else phase_deg
        if type(carrier_hz) not in (float, int) or not 0 < carrier_hz < 48000:
            raise ValueError("Use a positive carrier frequency below 48000 Hz.")
        if type(phase_deg) not in (float, int) or not -360 <= phase_deg <= 360:
            raise ValueError("Use a phase between -360 and 360 degrees.")
    elif carrier_hz is not None or phase_deg is not None:
        raise ValueError("Frequency and phase apply only to the internal oscillator.")

    def prepare(*, sample_rate_hz, channels, max_block_frames):
        if not 16000 <= sample_rate_hz <= 96000:
            raise ValueError("Use a 16–96 kHz source.")
        if carrier_hz is not None and carrier_hz >= sample_rate_hz / 2:
            raise ValueError("Carrier frequency must be below Nyquist.")
        return nullcontext(_Ring(channels, mix, (carrier_hz or 0)/sample_rate_hz, (phase_deg or 0)/360))

    options = dict(prepare=prepare, block_frames=block_frames)
    if carrier_wav is None:
        info = process_pcm16_or_pcm24_wav(source, destination, **options)
    else:
        info = process_pcm16_or_pcm24_wav_with_sidechain(source, carrier_wav, destination, **options)
    return info | dict(carrierHz=carrier_hz, phaseDeg=phase_deg, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    carrier = parser.add_mutually_exclusive_group()
    carrier.add_argument("--carrier-hz", type=float)
    carrier.add_argument("--carrier-wav")
    parser.add_argument("--phase-deg", type=float)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
