# SPDX-License-Identifier: MIT
"""Measure a 44.1 or 48 kHz WAV using the locally compiled loudness_meter example."""

import argparse
import hashlib
import json
import sys
from pathlib import Path
import subprocess
import wave

from pcm16_wav import _open_pcm_wav, _read_pcm_blocks


def measure_wav(source, executable, *, report=False, start_frame=0, frame_count=None):
    with _open_pcm_wav(source, (2, 3)) as (wav, width, channels, rate):
        frames = wav.getnframes()
        if rate not in (44100, 48000) or not frames:
            raise ValueError("Expected a nonempty 44.1 or 48 kHz mono or stereo PCM16/24 WAV.")
        if type(start_frame) is not int or not 0 <= start_frame < frames:
            raise ValueError("Invalid selection start.")
        if frame_count is not None and (type(frame_count) is not int or not 0 < frame_count <= frames-start_frame):
            raise ValueError("Invalid selection length.")
        if not report and (start_frame or frame_count is not None):
            raise ValueError("Selections require --report.")
        frames = frames-start_frame if frame_count is None else frame_count
        wav.setpos(start_frame)
        command = [str(Path(executable).resolve(strict=True)), "--native-float", str(channels), str(frames)]
        if report:
            command[1] = "--report"
            command.extend([str(rate), str(start_frame)])
            digest = hashlib.sha256()
        elif rate != 48000:
            command.append(str(rate))
        with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
            # The worker writes one small report only after end of input.
            with process.stdin:
                for block in _read_pcm_blocks(wav, frames, width, channels, 4096):
                    process.stdin.write(block.tobytes())
                    if report:
                        if sys.byteorder == "big":
                            block.byteswap()
                        digest.update(block)
            data = process.stdout.read()
            if process.wait():
                raise ValueError("The loudness worker rejected the input.")
        result = json.loads(data)
        if (result["frames"], result["channels"], result["sampleRateHz"]) != (frames, channels, rate):
            raise ValueError("Unexpected worker output clock.")
        if report:
            interval = [start_frame, start_frame+frames]
            if (result.get("contract") != "portable-dsp.loudness/1" or
                    result.get("requested") != interval or result.get("processed") != interval):
                raise ValueError("Unexpected worker measurement contract or coverage.")
            result["pcmF32LeSha256"] = digest.hexdigest()
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("executable", help="Path to the compiled loudness_meter example")
    parser.add_argument("--report", action="store_true", help="Include v1 comparison metadata")
    parser.add_argument("--start-frame", type=int, default=0)
    parser.add_argument("--frame-count", type=int)
    try:
        print(json.dumps(measure_wav(**vars(parser.parse_args())), allow_nan=False, indent=2))
    except (ValueError, OSError, wave.Error) as error:
        parser.error(str(error))
