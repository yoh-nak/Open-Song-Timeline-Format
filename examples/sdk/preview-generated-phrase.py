# SPDX-License-Identifier: MIT
"""Build an independent DSP audition program for reviewed Phrase or composition examples."""

from argparse import ArgumentParser
from decimal import Decimal
import json
from pathlib import Path

from ostf_sdk import MAX_SAFE_INTEGER, OstfpLimits, SdkError, inspect_edition_ostfp, read_core_note_window
from portable_dsp_preview_clock import source_frame_clock


SAMPLE_RATE = 48000
ATTACK_FRAMES = 240
RELEASE_FRAMES = 2400
INPUT_LIMIT = 65536
PROJECT_LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_expanded_bytes=16 * 1024 * 1024, max_members=256)
DRUM_CUES = ((55, .12), (180, .08), (1600, .04))
PITCHED_PARTS = {"lead": .25, "bass": .2}
PART_IDS = (*PITCHED_PARTS, "drums")


def read_score(source):
    with source.open("rb") as file:
        packaged = file.peek(2).startswith(b"PK")
        limit = PROJECT_LIMITS.max_archive_bytes if packaged else INPUT_LIMIT
        data = file.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"The {'OSTFP' if packaged else 'Core'} exceeds the audition input limit.")
    if packaged:
        core = inspect_edition_ostfp(data, PROJECT_LIMITS).score.original
        if core.byte_length > INPUT_LIMIT:
            raise ValueError("The Core exceeds the audition input limit.")
        return core.copy_bytes()
    return data


def bar_interval(timeline, ppq, start_bar, display_bar, bar_count):
    if display_bar is not None:
        origin = timeline.get("barOrigin")
        if (type(origin) is Decimal and origin.is_finite() and 0 <= origin <= MAX_SAFE_INTEGER
                and origin == origin.to_integral_value()):
            origin = int(origin)
        if type(origin) is not int or not 0 <= origin <= MAX_SAFE_INTEGER:
            raise ValueError("Displayed bar selection requires an explicit nonnegative timeline.barOrigin.")
        if type(display_bar) is not int or display_bar < origin or start_bar is not None:
            raise ValueError("Select one displayed bar at or after timeline.barOrigin.")
        start_bar = display_bar - origin + 1
    elif start_bar is None:
        start_bar = 1
    if type(start_bar) is not int or start_bar <= 0:
        raise ValueError("The audition start bar must be positive.")
    if bar_count is None:
        bar_count = 2
    if type(bar_count) is not int or bar_count <= 0:
        raise ValueError("The audition bar count must be positive.")
    meters = timeline["meterChanges"]
    if not meters or meters[0].get("at") != 0:
        raise ValueError("The Phrase audition expects meter changes starting at Source Tick zero.")
    segments = []
    first_bar = 0
    for meter in meters:
        fields = [meter.get(key) for key in ("at", "numerator", "denominator")]
        if any(type(value) not in (int, Decimal) or not 0 <= value <= MAX_SAFE_INTEGER
               or value != int(value) for value in fields):
            raise ValueError("Meter changes require integer Source Ticks, numerators and denominators.")
        tick, numerator, denominator = map(int, fields)
        if numerator < 1 or denominator < 1:
            raise ValueError("Meter numerators and denominators must be positive.")
        if segments:
            _, previous_tick, previous_width = segments[-1]
            distance = tick - previous_tick
            if distance <= 0 or distance % previous_width:
                raise ValueError("Meter changes must fall on increasing bar boundaries. Use --source-ticks for an explicit interval.")
            first_bar += distance // previous_width
        width, remainder = divmod(ppq * 4 * numerator, denominator)
        if width <= 0 or remainder:
            raise ValueError("Each measure must end on an integer Source Tick.")
        segments.append((first_bar, tick, int(width)))

    def boundary(bar):
        for first, tick, width in reversed(segments):
            if first <= bar:
                return tick + (bar - first) * width

    ticks_per_bar = segments[0][2] if len(segments) == 1 else None
    start_index = start_bar - 1
    return start_bar, ticks_per_bar, boundary(start_index), boundary(start_index + bar_count)


def make_program(core, *, start_bar=None, display_bar=None, bar_count=None, source_ticks=None, drum_cues=False,
                 note_velocity=False, parts=None, lead_track="lead", bass_track="bass", drum_track="drums",
                 kick_slot="bd", snare_slot="sd", hat_slot="hh", include_score_clock=False):
    if parts is None:
        parts = PART_IDS if drum_cues else tuple(PITCHED_PARTS)
    elif drum_cues or not parts or any(part not in PART_IDS for part in parts):
        raise ValueError("Select one or more of lead, bass and drums, or use drum cues with the default parts.")
    track_ids = {"lead": lead_track, "bass": bass_track, "drums": drum_track}
    if len({track_ids[part] for part in parts}) != len(set(parts)):
        raise ValueError("Select distinct Track IDs for the auditioned parts.")
    score = json.loads(core, parse_float=Decimal)
    timeline = score["timeline"]
    ppq = score["ppq"]
    ticks_per_bar = None
    if source_ticks is None:
        start_bar, ticks_per_bar, start_tick, end_tick = bar_interval(timeline, ppq, start_bar, display_bar, bar_count)
    else:
        if any(value is not None for value in (start_bar, display_bar, bar_count)):
            raise ValueError("Source Tick selection cannot be combined with bar selection.")
        start_tick, end_tick = source_ticks
        if type(start_tick) is not int or type(end_tick) is not int or not 0 <= start_tick < end_tick <= MAX_SAFE_INTEGER:
            raise ValueError("Expected a nonnegative half-open Source Tick interval with start before end.")
    frame_at = source_frame_clock(timeline["tempoChanges"], ppq, SAMPLE_RATE)
    origin_frame = frame_at(start_tick)

    def local_frame(tick):
        return round(frame_at(tick) - origin_frame)

    notes_to_render = []
    counts = {}

    def add_note(note, frequency, gain):
        if note.start_tick < start_tick or note.end_tick > end_tick:
            raise ValueError(f"Note {note.id} crosses an audition boundary.")
        start, end = local_frame(note.start_tick), local_frame(note.end_tick)
        if end - start < 3:
            raise ValueError(f"Note {note.id} occupies fewer than three audition frames.")
        if note_velocity and note.velocity is not None:
            gain *= note.velocity / 127
        notes_to_render.append((start, end, frequency, gain))

    for part, gain in PITCHED_PARTS.items():
        if part not in parts:
            continue
        track_id = track_ids[part]
        notes = sorted(
            read_core_note_window(core, start_tick, end_tick, INPUT_LIMIT, 2000, track_id=track_id),
            key=lambda note: note.start_tick,
        )
        if not notes:
            raise ValueError(f"Expected notes on the {track_id} track.")
        counts[track_id] = len(notes)
        previous_end = 0
        for note in notes:
            if note.pitch is None or note.probability != 1 or note.start_tick < previous_end:
                raise ValueError(f"The audition requires fixed, nonoverlapping pitched notes on {track_id}.")
            add_note(note, 440 * 2 ** ((note.pitch - 69) / 12), gain)
            previous_end = note.end_tick

    if "drums" in parts:
        slots = (kick_slot, snare_slot, hat_slot)
        if len(set(slots)) != 3:
            raise ValueError("Select three distinct drum cue Sound Slot IDs.")
        cue_by_slot = dict(zip(slots, DRUM_CUES, strict=True))
        notes = read_core_note_window(core, start_tick, end_tick, INPUT_LIMIT, 2000, track_id=drum_track)
        if not notes:
            raise ValueError(f"Expected notes on the {drum_track} track for this audition.")
        counts[drum_track] = len(notes)
        for note in notes:
            cue = cue_by_slot.get(note.sound_slot_id)
            if cue is None or note.probability != 1:
                raise ValueError(f"Expected deterministic in-range drum notes using {kick_slot}, {snare_slot} or {hat_slot}.")
            add_note(note, *cue)

    attack, release = ATTACK_FRAMES, RELEASE_FRAMES
    shortest = min(end - start for start, end, _, _ in notes_to_render)
    if shortest <= release:
        # The voice pool shares one envelope. Leave at least half of the shortest gate for the attack.
        release = shortest // 2
        attack = min(attack, shortest - release)
    events = []
    for note_id, (start, end, frequency, gain) in enumerate(notes_to_render, start=1):
        events.extend((
            {"frame": start, "kind": "note-on", "noteId": note_id, "frequencyHz": frequency, "linearGain": gain},
            {"frame": end - release, "kind": "note-off", "noteId": note_id},
        ))
    events.sort(key=lambda event: (event["frame"], event["kind"] == "note-on"))
    program = {"programVersion": 1, "sampleRateHz": SAMPLE_RATE, "channels": 2, "frames": local_frame(end_tick),
               "attackFrames": attack, "releaseFrames": release, "events": events}
    summary = {"tracks": counts, "frames": program["frames"], "eventCount": len(events)}
    if display_bar is not None:
        summary.update(startBar=start_bar, displayBar=display_bar)
    if source_ticks is not None:
        summary.update(startTick=start_tick, endTick=end_tick)
    if note_velocity:
        summary["noteVelocity"] = True
    if release < RELEASE_FRAMES:
        summary.update(attackFrames=attack, releaseFrames=release)
    if include_score_clock:
        def clock_position(tick):
            frame = frame_at(tick) - origin_frame
            return {"sourceTick": int(tick), "frameNumerator": str(frame.numerator),
                    "frameDenominator": str(frame.denominator), "sampleFrame": round(frame)}

        boundaries = [start_tick, *(change["at"] for change in timeline["tempoChanges"]
                                    if start_tick < change["at"] < end_tick), end_tick]
        score_clock = {
            "ppq": ppq, "sampleRateHz": SAMPLE_RATE, "boundaries": [clock_position(tick) for tick in boundaries],
        }
        if ticks_per_bar is not None:
            score_clock["ticksPerBar"] = ticks_per_bar
        meter_positions = [
            clock_position(meter["at"]) | {"numerator": int(meter["numerator"]), "denominator": int(meter["denominator"])}
            for meter in timeline["meterChanges"]
            if meter["at"] > 0 and start_tick <= meter["at"] < end_tick
        ]
        if meter_positions:
            score_clock["meterChanges"] = meter_positions
        summary["scoreClock"] = score_clock
    return program, summary


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, help="Reviewed Core or OSTFP containing the reviewed Core Score")
    parser.add_argument("program", type=Path, help="Unused path for the independent DSP program")
    start = parser.add_mutually_exclusive_group()
    start.add_argument("--start-bar", type=int, help="One-based bar counted from Source Tick zero (default: 1).")
    start.add_argument("--display-bar", type=int, help="Displayed number based on the score's timeline.barOrigin.")
    start.add_argument("--source-ticks", type=int, nargs=2, metavar=("START", "END"), help="Half-open Source Tick interval.")
    parser.add_argument("--bars", type=int, help="Number of bars to render from the selected start (default: 2).")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--drum-cues", action="store_true", help="Add pitched drum cues to lead and bass.")
    selection.add_argument("--part", action="append", choices=PART_IDS, help="Audition only this part. Repeat to include others.")
    parser.add_argument("--note-velocity", action="store_true", help="Scale each audition gain by its saved note velocity.")
    parser.add_argument("--include-score-clock", action="store_true",
                        help="Report exact excerpt-relative frame positions at Source Tick boundaries.")
    parser.add_argument("--lead-track", default="lead", help="Core Track ID for the lead audition part.")
    parser.add_argument("--bass-track", default="bass", help="Core Track ID for the bass audition part.")
    parser.add_argument("--drum-track", default="drums", help="Core Track ID for the drum audition part.")
    parser.add_argument("--kick-slot", default="bd", help="Sound Slot ID that uses the kick cue.")
    parser.add_argument("--snare-slot", default="sd", help="Sound Slot ID that uses the snare cue.")
    parser.add_argument("--hat-slot", default="hh", help="Sound Slot ID that uses the hi-hat cue.")
    options = parser.parse_args()
    if options.source_ticks is not None and options.bars is not None:
        parser.error("--source-ticks and --bars are mutually exclusive")
    try:
        core = read_score(options.score)
        program, summary = make_program(core, start_bar=options.start_bar, display_bar=options.display_bar,
                                        bar_count=options.bars, source_ticks=options.source_ticks, drum_cues=options.drum_cues,
                                        note_velocity=options.note_velocity, parts=options.part,
                                        lead_track=options.lead_track, bass_track=options.bass_track,
                                        drum_track=options.drum_track, kick_slot=options.kick_slot,
                                        snare_slot=options.snare_slot, hat_slot=options.hat_slot,
                                        include_score_clock=options.include_score_clock)
        with options.program.open("x", encoding="utf-8") as file:
            json.dump(program, file, indent=2)
            file.write("\n")
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
