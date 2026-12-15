# SPDX-License-Identifier: MIT
"""Render an authorized OSTFP instrument using an independent Standard MIDI File player."""

import argparse
from hashlib import file_digest, sha256
from importlib import import_module
import json
from pathlib import Path
import platform
import struct
import subprocess
import wave

from ostf_sdk import read_core_source_frame_positions

reference = import_module("check-mpe-fluidsynth")
RATE = reference.RATE


def variable_length(value):
    octets = [value & 127]
    while value >> 7:
        value >>= 7
        octets.append((value & 127) | 128)
    return bytes(reversed(octets))


def standard_midi(trace, preroll_frames=0, *, stereo_pan=True):
    # A 500000 µs quarter note at PPQN 24000 gives one tick per 48 kHz frame.
    track = bytearray(b"\x00\xff\x51\x03\x07\xa1\x20")
    if stereo_pan:
        track.extend(b"\x00\xb1\x0a\x00\x00\xb2\x0a\x7f")
    previous = -preroll_frames
    for frame, _, message in trace:
        track.extend(variable_length(frame - previous))
        track.extend(message)
        previous = frame
    track.extend(variable_length(RATE // 4))
    track.extend(b"\xff\x2f\x00")
    return struct.pack(">4sIHHH4sI", b"MThd", 6, 0, 1, RATE // 2, b"MTrk", len(track)) + track


def render(player, font, midi, output, block):
    command = [str(player), "-n", "-i", "-C", "0", "-R", "0", "-r", str(RATE),
               "-o", "synth.min-note-length=0", "-o", "player.timing-source=sample"]
    if block is None:
        command.extend(("-O", "s16", "-T", "wav", "-F", str(output)))
    else:
        command.extend(("-a", "file", "-z", str(block), "-o", "audio.file.type=wav", "-o", "audio.file.format=s16",
                        "-o", f"audio.file.name={output.resolve()}"))
    command.extend((str(font), str(midi)))
    result = subprocess.run(command, capture_output=True, timeout=30, check=True)
    output.with_suffix(".log").write_bytes(result.stdout + b"\n" + result.stderr)
    with wave.open(str(output), "rb") as audio:
        if (audio.getframerate(), audio.getnchannels(), audio.getsampwidth()) != (RATE, 2, 2):
            raise ValueError("Expected 48 kHz stereo PCM16.")
        count = audio.getnframes()
        if not reference.FRAMES <= count <= RATE * 10:
            raise ValueError("Rendered program has unexpected length.")
        samples = struct.unpack(f"<{count * 2}h", audio.readframes(count))
    return samples[::2], samples[1::2]


def digest(path):
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("player", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--file-driver-block", type=int, choices=(128, 256, 512),
                        help="Use the player audio driver with this period in frames and record to a file")
    args = parser.parse_args()
    player = args.player.resolve(strict=True)
    archive, score, replay = reference.planner.read_replay_plan(args.plan)
    font = reference.test_soundfont()
    authorized, findings = reference.authorize_soundfont(archive, font)
    args.output.mkdir()
    project, instrument = (args.output / name for name in ("external-soundfont.ostfp", "instrument.sf2"))
    project.write_bytes(authorized)
    instrument.write_bytes(font)
    positions = read_core_source_frame_positions(score, sorted({row[0] for row in replay["messages"]}), RATE, len(score), 2000)
    frames = {pos.source_tick: pos.sample_frame * reference.STRETCH for pos in positions}
    trace = [(frames[tick], kind, raw) for tick, _, kind, raw in replay["messages"]]
    midi, control = (args.output / name for name in ("performance.mid", "without-pressure.mid"))
    midi.write_bytes(standard_midi(trace))
    control.write_bytes(standard_midi(row for row in trace if row[1] != "pressure"))
    performance_wav, control_wav = (args.output / name for name in ("performance.wav", "without-pressure.wav"))
    left, right = render(player, instrument, midi, performance_wav, args.file_driver_block)
    plain_left, plain_right = render(player, instrument, control, control_wav, args.file_driver_block)
    settled = slice(frames[3] + 256, frames[4] - 128)
    pressure_peak = reference.peak(left[settled])
    control_peak = reference.peak(plain_left[settled])
    right_peak = reference.peak(right[settled])
    # PCM16 output may add independent one-bit dither. Audio differences are measured above it.
    right_delta = max(abs(a - b) for a, b in zip(right[:reference.FRAMES], plain_right[:reference.FRAMES], strict=True))
    before_delta = max(abs(a - b) for a, b in zip(left[:frames[3] - 128], plain_left[:frames[3] - 128], strict=True))
    if not (0 < pressure_peak < control_peak * 0.8 and right_peak > 0 and right_delta <= 2 and before_delta <= 2):
        raise AssertionError((pressure_peak, control_peak, right_peak, right_delta, before_delta))
    channels = (left, right)
    first_sound = [next(index for index, value in enumerate(channel) if abs(value) > 2) for channel in channels]
    last_sound = [len(channel) - 1 - next(index for index, value in enumerate(reversed(channel)) if abs(value) > 2)
                  for channel in channels]
    for onset, cutoff, start, end in zip(first_sound, last_sound, (0, frames[2]), (frames[8], frames[6]), strict=True):
        if not (start <= onset <= start + 256 and end <= cutoff <= end + 768):
            raise AssertionError("A note started late, sounded before its scheduled onset, or missed its release window.")
    if digest(instrument) != findings["declaredSha256"]:
        raise AssertionError("The offered SoundFont bytes changed while the player was running.")
    report = {
        "sdkVersion": reference.planner.SDK_VERSION,
        "playerVersion": subprocess.check_output([str(player), "--version"], timeout=10, text=True).splitlines()[0],
        "playerSha256": digest(player), "os": platform.system(), "architecture": platform.machine(),
        "mode": "fast-render" if args.file_driver_block is None else "file-driver", "periodFrames": args.file_driver_block,
        "sampleRate": RATE, "frames": len(left), "controlFrames": len(plain_left), "scoreSha256": replay["scoreSha256"],
        "externalSoundFont": findings, "positions": frames,
        "observedPeaks": {"leftWithPressure": pressure_peak, "leftWithoutPressure": control_peak, "right": right_peak},
        "audibleFramesByChannel": {"first": first_sound, "last": last_sound},
        "measuredPcmFrameCount": reference.FRAMES,
        "measuredChannelMajorPcmSha256": sha256(struct.pack(f"<{reference.FRAMES * 2}h",
                                                          *left[:reference.FRAMES], *right[:reference.FRAMES])).hexdigest(),
        "unaddressedChannelMaxDelta": right_delta, "beforePressureMaxDelta": before_delta,
        "files": {path.name: digest(path) for path in (project, instrument, midi, control, performance_wav, control_wav)},
    }
    result = json.dumps(report, indent=2) + "\n"
    (args.output / "report.json").write_text(result, encoding="utf-8")
    print(result, end="")


if __name__ == "__main__":
    main()
