"""Render overlapping sine voices and targeted note gain with the Portable DSP C ABI."""

from argparse import ArgumentParser
from array import array
from dataclasses import replace
from pathlib import Path
import sys

from check_sidechain_daw_wave import float_wave

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/portable-dsp/examples/c-api"))
from portable_dsp_sine_voice import SineEvent, SineVoicePool


RATE = 48000
FRAMES = 24000
ATTACK = 48
RELEASE = 480
FIRST_GAIN = .125 * 64 / 127
FIRST = (SineEvent(0, "note-on", 1, 440, FIRST_GAIN), SineEvent(4800, "note-off", 1))
SECOND = (SineEvent(2400, "note-on", 2, 440, .125 * 96 / 127), SineEvent(7200, "note-off", 2))
VOLUME = SineEvent(3600, "note-gain", 1, linear_gain=FIRST_GAIN * (32 / 127))


def render(library, events, block, *, attack=ATTACK, release=RELEASE):
    samples = array("f")
    events = sorted(events, key=lambda event: event.frame_offset)
    with SineVoicePool(library, sample_rate_hz=RATE, max_block_frames=block, channels=2,
                       max_voices=8, max_storage_bytes=16384, attack_frames=attack, release_frames=release) as pool:
        for offset in range(0, FRAMES, block):
            length = min(block, FRAMES - offset)
            local_events = [replace(event, frame_offset=event.frame_offset - offset) for event in events
                            if offset <= event.frame_offset < offset + length]
            buffer = array("f", [0]) * (length * 2)
            pool.render(buffer, local_events)
            samples.extend(buffer)
    if sys.byteorder != "little":
        samples.byteswap()
    return float_wave(samples.tobytes(), 2, RATE)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Local Portable DSP C ABI library")
    parser.add_argument("output", type=Path, help="New directory for six WAV references")
    parser.add_argument("--no-envelope", action="store_true", help="Use immediate gates for the dual-dialect fixture")
    args = parser.parse_args()
    pair = FIRST + SECOND
    expression = pair + (VOLUME,)
    envelope = {"attack": 0, "release": 0} if args.no_envelope else {}
    files = {name: render(args.library, events, block, **envelope) for name, events, block in (
        ("first", FIRST, 257), ("second", SECOND, 257), ("stacked", pair, 257),
        ("stacked-block509", pair, 509), ("expressed", expression, 257), ("expressed-block509", expression, 509),
    )}
    args.output.mkdir()
    for name, data in files.items():
        (args.output / f"{name}.wav").write_bytes(data)


if __name__ == "__main__":
    main()
