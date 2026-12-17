# SPDX-License-Identifier: MIT
"""Transfer a modulator WAV's band envelopes to a synchronized carrier WAV."""

import argparse
from contextlib import ExitStack
import json
import math
import wave

from pcm16_wav import (DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks,
                       new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples)
from portable_dsp_biquad import Biquad, design_band_pass

CENTERS = tuple(125 * 2**(i/3) for i in range(18))


class _Band:
    def __init__(self, analysis, synthesis, key_channels, channels):
        self.key_channels, self.channels = key_channels, channels
        self.analysis, self.synthesis = analysis, synthesis
        self.envelope = 0.0

    def add(self, source, key, output, attack, release):
        voice, tone = key[:], source[:]
        self.analysis.process(voice)
        self.synthesis.process(tone)
        # Link after filtering to avoid cancelling opposite-polarity control signals.
        for i, j in zip(range(0, len(tone), self.channels),
                        range(0, len(voice), self.key_channels), strict=True):
            peak = abs(voice[j])
            if self.key_channels == 2:
                peak = max(peak, abs(voice[j+1]))
            speed = attack if peak > self.envelope else release
            self.envelope += speed * (peak - self.envelope)
            for ch in range(self.channels):
                output[i+ch] += tone[i+ch] * self.envelope


def render(library, carrier, modulator, destination, *, attack_ms=4, release_ms=35,
           gain_db=12, mix=1, block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a new WAV in the carrier layout. Mix zero preserves the carrier."""
    for name, value, lo, hi in (("attack_ms", attack_ms, .1, 500), ("release_ms", release_ms, .1, 2000),
                                ("gain_db", gain_db, -36, 36), ("mix", mix, 0, 1)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    with ExitStack() as stack:
        src, width, channels, rate = stack.enter_context(_open_pcm_wav(carrier, (2, 3, 4)))
        key, kw, kc, kr = stack.enter_context(_open_pcm_wav(modulator, (2, 3, 4)))
        frames = src.getnframes()
        if not 16000 <= rate <= 96000 or rate != kr or key.getnframes() != frames:
            raise ValueError("Use matching frame counts and sample rates from 16 to 96 kHz.")
        attack, release = (-math.expm1(-1000/(rate*ms)) for ms in (attack_ms, release_ms))
        wet = mix * 10**(gain_db/20)
        banks = []
        for hz in CENTERS:
            coeff = design_band_pass(library, sample_rate_hz=rate, center_hz=hz, quality_factor=4.3)
            filters = [stack.enter_context(Biquad(library, sample_rate_hz=rate, channels=n,
                                                  max_block_frames=block_frames, coefficients=coeff))
                       for n in (kc, channels)]
            banks.append(_Band(*filters, kc, channels))
        create, write = ((new_pcm16_wav, write_pcm16_samples) if width == 2
                         else (new_pcm24_wav, write_pcm24_samples))
        with create(destination, channels=channels, rate=rate, frames=frames) as out:
            sources = _read_pcm_blocks(src, frames, width, channels, block_frames)
            controls = _read_pcm_blocks(key, frames, kw, kc, block_frames)
            for source, control in zip(sources, controls, strict=True):
                summed = [0.0]*len(source)
                for band in banks:
                    band.add(source, control, summed, attack, release)
                result = [(1-mix)*x + wet*y for x, y in zip(source, summed)]
                write(out, result, reject_clipping=True)
    return dict(sampleRateHz=rate, channels=channels, modulatorChannels=kc, outputFrames=frames,
                sampleBits=min(width, 3)*8, bands=len(CENTERS), gainDb=gain_db, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("library", "carrier", "modulator", "destination"):
        parser.add_argument(name)
    for name, default in (("attack-ms", 4), ("release-ms", 35), ("gain-db", 12), ("mix", 1)):
        parser.add_argument("--" + name, type=float, default=default)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
