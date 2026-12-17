# SPDX-License-Identifier: MIT
"""Measure a 44.1 or 48 kHz WAV using the locally compiled loudness_meter example."""

import argparse
import json
from pathlib import Path
import subprocess
import wave

from pcm16_wav import _open_pcm_wav, _read_pcm_blocks


def measure_wav(source, executable):
    with _open_pcm_wav(source, (2, 3)) as (wav, width, channels, rate):
        frames = wav.getnframes()
        if rate not in (44100, 48000) or not frames:
            raise ValueError("Expected a nonempty 44.1 or 48 kHz mono or stereo PCM16/24 WAV.")
        command = [str(Path(executable).resolve(strict=True)), "--native-float", str(channels), str(frames)]
        if rate != 48000:
            command.append(str(rate))
        with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
            # The worker writes one small report only after end of input.
            with process.stdin:
                for block in _read_pcm_blocks(wav, frames, width, channels, 4096):
                    process.stdin.write(block.tobytes())
            data = process.stdout.read()
            if process.wait():
                raise ValueError("The loudness worker rejected the input.")
        result = json.loads(data)
        if (result["frames"], result["channels"], result["sampleRateHz"]) != (frames, channels, rate):
            raise ValueError("Unexpected worker output clock.")
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("executable", help="Path to the compiled loudness_meter example")
    try:
        print(json.dumps(measure_wav(**vars(parser.parse_args())), allow_nan=False, indent=2))
    except (ValueError, OSError, wave.Error) as error:
        parser.error(str(error))
