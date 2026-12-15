# SPDX-License-Identifier: MIT
"""Check one OSTF instrument fixture from score ID through native voice PCM."""

from array import array
import argparse
from dataclasses import replace
from hashlib import sha256
import json
from math import sin, tau
from pathlib import Path
import platform

from ostf_sdk import (
    SDK_VERSION, OstfpLimits, inspect_edition_ostfp, package_score, read_core_midi_event_window,
    read_core_source_frame_positions, read_core_visit_note_window,
)

from portable_dsp_native import ABI_VERSION
from portable_dsp_sine_voice import SineEvent, SineVoicePool


RATE = 48000
FRAMES = 8
CHECKS = 2000


def inspect_project(source):
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
    packaged = package_score(source, limits, "stacked-a4", "Two voices on A4")
    reopened = inspect_edition_ostfp(packaged.original.copy_bytes(), limits)
    score = reopened.score.original.copy_bytes()
    if score != source:
        raise AssertionError("OSTFP did not retain the exact score.")
    size = len(score)
    visits = read_core_visit_note_window(score, "stacked-plan", 0, 8, size, CHECKS)
    pressure, = read_core_midi_event_window(score, "lead", "stacked", 0, 8, size, CHECKS)
    if [(v.visit_id, v.note.id, v.note.pitch, v.performance_start_tick, v.performance_end_tick)
            for v in visits] != [("stacked-visit", "first-a", 69, 0, 4), ("stacked-visit", "second-a", 69, 2, 6)]:
        raise AssertionError("Unexpected Visit gates or note identities.")
    if (pressure.type, pressure.channel, pressure.pitch, pressure.start_tick,
            pressure.target_note_id, pressure.value) != ("polyPressure", 1, 69, 3, "first-a", 32):
        raise AssertionError("Unexpected pressure event or target identity.")
    ticks = sorted({pressure.start_tick} | {
        tick for visit in visits for tick in (visit.note.start_tick, visit.note.end_tick)
    })
    positions = read_core_source_frame_positions(score, ticks, RATE, size, CHECKS)
    return reopened, visits, pressure, {pos.source_tick: pos.sample_frame for pos in positions}


def midi1_preflight(visits, pressure):
    # This proposed target assigns the whole track to one fixed MIDI 1.0 channel.
    first, second = visits
    if not first.performance_start_tick <= second.performance_start_tick < first.performance_end_tick:
        raise AssertionError("The fixture must overlap on the target MIDI key.")
    outcome = [
        {"code": "MIDI1_SHARED_KEY_NOTE_ID_LOSS", "targetIds": [first.note.id, second.note.id],
         "sourceTick": second.note.start_tick, "channel": 1, "pitch": 69,
         "cause": "The chosen channel and key provide no distinct note-instance identifier."},
        {"code": "MIDI1_POLY_PRESSURE_TARGET_LOSS", "targetIds": [pressure.id, pressure.target_note_id],
         "sourceTick": pressure.start_tick, "channel": 1, "pitch": 69,
         "cause": "MIDI 1.0 polyphonic key pressure addresses the channel and key."},
    ]
    return {"target": "MIDI 1.0 fixed channel", "status": "refused", "findings": outcome}


def render(library, visits, pressure, frames):
    note_ids = {visit.note.id: index for index, visit in enumerate(visits, 1)}
    events = []
    for visit in visits:
        note = visit.note
        native_id = note_ids[note.id]
        events.extend([
            SineEvent(frames[note.start_tick], "note-on", native_id, 440, note.velocity / 128),
            SineEvent(frames[note.end_tick], "note-off", native_id),
        ])
    # An explicit host rendering choice for this example: map saved pressure to gain.
    events.append(SineEvent(frames[pressure.start_tick], "note-gain", note_ids[pressure.target_note_id],
                            linear_gain=pressure.value / 128))
    events.sort(key=lambda event: event.frame_offset)
    expected = [
        sin(tau * 440 * frame / RATE) * (0.5 if frame < 3 else 0.25 if frame < 4 else 0.0)
        + (sin(tau * 440 * (frame - 2) / RATE) * 0.75 if 2 <= frame < 6 else 0.0)
        for frame in range(FRAMES)
    ]
    options = dict(sample_rate_hz=RATE, max_block_frames=FRAMES, channels=1,
                   max_voices=2, release_frames=0, max_storage_bytes=4096, max_events=len(events))
    with SineVoicePool(library, **options) as pool:
        whole = array("f", [0]) * FRAMES
        pool.render(whole, events)
        pool.reset()
        offset = 0
        parts = (3, 1, 4)
        split = array("f")
        for count in parts:
            block = array("f", [0]) * count
            pool.render(block, [
                replace(event, frame_offset=event.frame_offset - offset)
                for event in events if offset <= event.frame_offset < offset + count
            ])
            split.extend(block)
            offset += count
        pool.reset()
        silent = array("f", [1]) * FRAMES
        pool.render(silent)
    difference = max(abs(actual - target) for actual, target in zip(whole, expected, strict=True))
    if whole.tobytes() != split.tobytes() or difference > 2e-7 or any(silent):
        raise AssertionError("The note-scoped render, partition comparison or reset failed.")
    return {"nativeIds": note_ids, "sampleRateHz": RATE, "partitions": [[FRAMES], list(parts)],
            "frames": list(whole), "maxAbsoluteDifference": difference, "tolerance": 2e-7, "resetSilent": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Trusted local Portable DSP C ABI library")
    parser.add_argument("score", type=Path, help="examples/sdk/stacked-notes.ostf")
    args = parser.parse_args()
    source = args.score.read_bytes()
    project, visits, pressure, frames = inspect_project(source)
    result = {
        "sdkVersion": SDK_VERSION, "abiVersion": ABI_VERSION, "environment": platform.platform(),
        "architecture": platform.machine(), "librarySha256": sha256(args.library.read_bytes()).hexdigest(),
        "sourceSha256": sha256(source).hexdigest(), "archiveSha256": sha256(project.original.copy_bytes()).hexdigest(),
        "visitGates": [[v.visit_id, v.note.id, v.note.pitch, v.performance_start_tick, v.performance_end_tick]
                       for v in visits],
        "pressure": [pressure.id, pressure.target_note_id, pressure.channel, pressure.start_tick, pressure.value],
        "sourceFrames": frames, "midiPreflight": midi1_preflight(visits, pressure),
        "native": render(args.library, visits, pressure, frames),
    }
    if args.score.read_bytes() != source:
        raise AssertionError("The source changed during the check.")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
