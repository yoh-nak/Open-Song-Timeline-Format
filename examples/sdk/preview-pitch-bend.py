# SPDX-License-Identifier: MIT
"""Make a standalone sine audition from one held Score note and its Pitch Bend points."""

from argparse import ArgumentParser
import json
import math
from pathlib import Path

from ostf_sdk import SdkError, read_core_midi_event_window, read_core_note_window, read_core_source_frame_positions


SAMPLE_RATE = 48000
ATTACK_FRAMES = 240
RELEASE_FRAMES = 2400
INPUT_LIMIT = 65536
CHECK_LIMIT = 5000
SOURCE_END = (1 << 53) - 1
MAX_WAV_FRAMES = (0xffffffff - 36) // 4


def make_program(core, *, track_id, clip_id, bend_range):
    if not math.isfinite(bend_range) or bend_range <= 0:
        raise ValueError("The audition needs an explicit positive receiver bend range in semitones.")
    notes = read_core_note_window(core, 0, SOURCE_END, INPUT_LIMIT, CHECK_LIMIT, track_id, clip_id)
    if len(notes) != 1 or notes[0].pitch is None or notes[0].probability != 1:
        raise ValueError("Select a clip with one deterministic pitched note.")
    note = notes[0]
    messages = read_core_midi_event_window(core, track_id, clip_id, 0, SOURCE_END, INPUT_LIMIT, CHECK_LIMIT)
    if any(message.type != "pitchBend" or message.target_note_id != note.id
           or not note.start_tick <= message.start_tick < note.end_tick for message in messages):
        raise ValueError("Every control must be a Pitch Bend point targeting the held note inside its gate.")
    ticks = [note.start_tick, *(message.start_tick for message in messages), note.end_tick]
    positions = read_core_source_frame_positions(core, ticks, SAMPLE_RATE, INPUT_LIMIT, CHECK_LIMIT)
    on_frame, off_frame = positions[0].sample_frame, positions[-1].sample_frame
    if off_frame <= on_frame:
        raise ValueError("The selected note needs at least one sample frame.")
    if off_frame > MAX_WAV_FRAMES - RELEASE_FRAMES:
        raise ValueError("The audition exceeds the stereo PCM16 WAV size limit.")
    base_hz = 440 * 2 ** ((note.pitch - 69) / 12)
    velocity = 127 if note.velocity is None else note.velocity
    events = [{"frame": on_frame, "kind": "note-on", "noteId": 1, "frequencyHz": base_hz,
               "linearGain": .25 * velocity / 127}]
    for message, position in zip(messages, positions[1:-1], strict=True):
        frame = position.sample_frame
        if frame >= off_frame:
            raise ValueError("The Pitch Bend point rounds to the note-off frame.")
        offset = message.value14 - 8192
        normalized = offset / (8192 if offset < 0 else 8191)
        semitones = normalized * bend_range
        try:
            frequency = base_hz * 2 ** (semitones / 12)
        except OverflowError as error:
            raise ValueError("Pitch Bend produces an unrenderable frequency.") from error
        if not 0 < frequency < SAMPLE_RATE / 2:
            raise ValueError("The bent frequency must be below Nyquist and above zero.")
        events.append({"frame": frame, "kind": "note-frequency", "noteId": 1, "frequencyHz": frequency})
    events.append({"frame": off_frame, "kind": "note-off", "noteId": 1})
    return {"programVersion": 1, "sampleRateHz": SAMPLE_RATE, "channels": 2, "frames": off_frame + RELEASE_FRAMES,
            "attackFrames": ATTACK_FRAMES, "releaseFrames": RELEASE_FRAMES, "events": events}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("program", type=Path, help="Unused path for the standalone DSP program.")
    parser.add_argument("--track", default="lead")
    parser.add_argument("--clip", default="bend")
    parser.add_argument("--bend-range", required=True, type=float, help="Receiver range in semitones in either direction.")
    options = parser.parse_args()
    try:
        with options.score.open("rb") as source:
            core = source.read(INPUT_LIMIT + 1)
        program = make_program(core, track_id=options.track, clip_id=options.clip, bend_range=options.bend_range)
        with options.program.open("x", encoding="utf-8") as output:
            json.dump(program, output, indent=2)
            output.write("\n")
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
