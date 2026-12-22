"""Export bounded Core 6.0.0 vocal tracks to SMF 1 without rendering audio."""
import argparse
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import struct

from ostf_sdk import SdkError, read_core_lyric_window, validate_core_vocal_references
from import_smf import END, LIMIT, convert, shared_channel_info
from preview import vlq

CORE_LIMIT = 32 * LIMIT


def chunk(data, tail):
    data += vlq(tail) + END
    return b"MTrk" + struct.pack(">I", len(data)) + data


def conductor(timeline, duration, report, click_source, clocks_per_click):
    meters = timeline["meterChanges"]
    if not isinstance(meters, list) or not 1 <= len(meters) <= 4096:
        raise ValueError("expected 1–4096 meter events")
    if timeline.get("barOrigin", 0) != 0:
        raise ValueError("nonzero bar origin cannot be represented")
    if click_source is not None:
        if clocks_per_click is not None:
            raise ValueError("choose either a click source or a fixed interval")
        # Re-read the MIDI bytes, never trust an editable report. Lyric continuations
        # in the donor do not affect its meter map or the destination lyrics.
        _, donor = convert(click_source, extend=True)
        if donor["ppq"] != report["ppq"] or donor["meterMap"] != meters:
            raise ValueError("click source requires identical PPQ and meter events")
        report["clickSourceSha256"] = donor["sourceSha256"]
        report["clickMode"] = "source"
        intervals = [event["clocksPerClick"] for event in donor["clickMap"]]
    else:
        report["clickMode"] = "default" if clocks_per_click is None else "fixed"
        clocks = 24 if clocks_per_click is None else clocks_per_click
        if type(clocks) is not int or not 1 <= clocks <= 255:
            raise ValueError("expected 1–255 MIDI clocks per click")
        intervals = [clocks] * len(meters)
    report["clickMap"] = []
    events = []
    last = 0
    for index, meter in enumerate(meters):
        tick, num, den = meter["at"], meter["numerator"], meter["denominator"]
        if (set(meter) != {"at", "numerator", "denominator"} or type(tick) is not int
                or tick >= duration or (tick <= last if index else tick != 0)
                or type(num) is not int or not 1 <= num <= 64
                or type(den) is not int or den not in (1, 2, 4, 8, 16, 32)):
            raise ValueError(f"invalid or unsupported meter event {index}")
        clocks = intervals[index]
        report["clickMap"].append(dict(at=tick, clocksPerClick=clocks))
        events.append((tick, b"\xff\x58\x04" + bytes([num, den.bit_length() - 1, clocks, 8])))
        last = tick
    report["meterMap"] = meters
    changes = timeline["tempoChanges"]
    if not isinstance(changes, list) or not 1 <= len(changes) <= 4096:
        raise ValueError("expected 1–4096 tempo events")
    last = 0
    for index, change in enumerate(changes):
        tick, bpm = change["at"], change["bpm"]
        if (set(change) != {"at", "bpm"} or type(tick) is not int or tick >= duration
                or (tick <= last if index else tick != 0)
                or type(bpm) not in (int, Decimal) or not 0 < bpm <= 1000):
            raise ValueError(f"invalid tempo event {index}")
        rate = 60000000 / Fraction(bpm)
        micros = round(rate)
        if not 60000 <= micros <= 0xffffff:
            raise ValueError(f"tempo outside SMF range at tick {tick}")
        events.append((tick, b"\xff\x51\x03" + micros.to_bytes(3, "big")))
        report["tempoMap"].append(dict(at=tick, sourceBpm=str(bpm),
                                       microsecondsPerQuarter=micros, rounded=micros != rate))
        last = tick
    # Stable ordering writes meter before tempo when both change at the same tick.
    data = bytearray()
    last = 0
    for tick, message in sorted(events, key=lambda event: event[0]):
        data += vlq(tick - last) + message
        last = tick
    return chunk(data, duration - last)


def vocal(source, track, channel, duration, report):
    clips = track["clips"]
    if not clips or not 1 <= sum(len(c["notes"]) for c in clips) <= 2048:
        raise ValueError("expected 1–2048 notes per vocal track")
    bounds, layout, releases = {}, [], {}
    stop = 0
    for clip in sorted(clips, key=lambda c: c["start"]):
        start, length = clip["start"], clip["duration"]
        if (type(start) is not int or type(length) is not int or start < stop
                or length <= 0 or start + length > duration or not clip["notes"]
                or clip.get("vocalPerformances")):
            raise ValueError("expected nonempty, nonoverlapping clips without vocal overrides")
        stop = start + length
        bounds[clip["id"]] = (start, stop)
        # The lyric window exposes attack velocity only. Join release data by ID,
        # since clip storage order need not match the playback order.
        for event in clip["notes"]:
            if "releaseVelocity" in event:
                value = event["releaseVelocity"]
                if type(value) is not int or not 0 <= value <= 127:
                    raise ValueError(f"invalid releaseVelocity for {event['id']}")
                releases[event["id"]] = value
        layout.append(dict(start=start, duration=length, notes=len(clip["notes"])))
    window = read_core_lyric_window(source, track["id"], 0, duration, CORE_LIMIT, 2000000)
    notes = sorted(window.notes, key=lambda n: n.start_tick)
    if len(notes) != sum(c["notes"] for c in layout):
        raise ValueError("disabled or out-of-range notes")
    links = {}
    positions = {n.id: i for i, n in enumerate(notes)}
    for group in window.alignments:
        if len(group.unit_ids) != 1:
            raise ValueError("expected one lyric unit per alignment")
        start = positions.get(group.note_ids[0])
        for offset, key in enumerate(group.note_ids):
            if start is None or positions.get(key) != start + offset or key in links:
                raise ValueError("ambiguous or nonconsecutive lyric alignment")
            links[key] = (group.unit_ids[0], offset)
    name = track["name"]
    if not isinstance(name, str) or not name.strip():
        raise ValueError("expected a nonempty track name")
    encoded = name.encode()
    data = bytearray(b"\0\xff\x03" + vlq(len(encoded)) + encoded)
    last = 0
    running = None

    def message(status, pitch, velocity):
        nonlocal running
        if report["runningStatus"] and running == status:
            report["omittedStatusBytes"] += 1
        else:
            data.append(status)
        data.extend((pitch, velocity))
        running = status

    for note in notes:
        begin, end = bounds[note.clip_id]
        if (note.id not in links or note.pitch is None or note.probability != 1
                or note.start_tick < max(last, begin) or note.end_tick > end):
            raise ValueError(f"unsupported gate, pitch, probability or lyrics for {note.id}")
        data += vlq(note.start_tick - last)
        unit, offset = links[note.id]
        if not offset:
            running = None  # Lyric meta events cancel running status.
            lyric = window.unit_text[unit].encode()
            if not window.unit_text[unit].strip():
                raise ValueError("empty lyric")
            data += b"\xff\x05" + vlq(len(lyric)) + lyric + b"\0"
        else:
            report["extendMissingLyrics"] = True
        if note.velocity is None:
            report["defaultVelocityNotes"].append(note.id)
        message(144 + channel, note.pitch, note.velocity or 88)
        data += vlq(note.end_tick - note.start_tick)
        if note.id in releases:
            message(128 + channel, note.pitch, releases[note.id])
        else:
            message(144 + channel, note.pitch, 0)
            report["implicitNoteOffNotes"].append(note.id)
        if len(data) > LIMIT:
            raise ValueError("SMF exceeds 1 MiB")
        last = note.end_tick
    report["tracks"].append(dict(id=track["id"], channelZeroBased=channel, notes=len(notes), clips=layout))
    return chunk(data, stop - last)


def channel_identity(track):
    """Compare note identity and timing independently of clip splits and release edits."""
    notes = []
    end = 0
    for clip in track["clips"]:
        if set(clip) != {"id", "start", "duration", "notes"}:
            raise ValueError("channel restoration requires plain imported clips")
        start = clip["start"]
        end = max(end, start + clip["duration"])
        for note in clip["notes"]:
            saved = dict(note, start=start + note["start"])
            # Older imports omitted releaseVelocity even for explicit zero.
            saved.pop("releaseVelocity", None)
            notes.append(saved)
    # vocal() still verifies clip bounds, monophony and lyric references.
    return ({key: value for key, value in track.items() if key != "clips"},
            end, sorted(notes, key=lambda n: n["start"]))


def resolve_channels(tracks, report, channel_map, channel_source, allow_shared_channels):
    ids = [track["id"] for track in tracks]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate track IDs")
    if channel_source is not None:
        if channel_map is not None:
            raise ValueError("choose either a channel source or explicit channels")
        original, donor = convert(channel_source, extend=True)
        # Imported IDs are local to a song. Match the actual vocal tracks too.
        expected = {t["id"]: channel_identity(t) for t in json.loads(original)["tracks"]}
        if donor["ppq"] != report["ppq"] or expected != {t["id"]: channel_identity(t) for t in tracks}:
            raise ValueError("channel source requires matching PPQ, track IDs, absolute notes and track ends")
        channel_map = donor["channelMap"]
        report["channelSourceSha256"] = donor["sourceSha256"]
        report["channelMode"] = "source"
    elif channel_map is not None:
        report["channelMode"] = "explicit"
    else:
        report["channelMode"] = "track-order"
        channel_map = {key: index for index, key in enumerate(ids, 1)}
    if not isinstance(channel_map, dict) or set(channel_map) != set(ids):
        raise ValueError("provide one channel for every track ID, without extra IDs")
    values = list(channel_map.values())
    if any(type(n) is not int or not 1 <= n <= 16 for n in values):
        raise ValueError("MIDI channels must be integers from 1 to 16")
    if len(set(values)) != len(values) and allow_shared_channels is not True:
        raise ValueError("repeated channel assignment requires --allow-shared-channels")
    report["channelMap"] = {key: channel_map[key] for key in ids}
    return [channel_map[key] - 1 for key in ids]


def export(source, *, click_source=None, clocks_per_click=None, channel_map=None, channel_source=None,
           allow_shared_channels=False, running_status=False):
    if type(running_status) is not bool:
        raise ValueError("running_status must be boolean")
    validate_core_vocal_references(source, CORE_LIMIT)
    score = json.loads(source, parse_float=Decimal)
    timeline, tracks, ppq = score["timeline"], score["tracks"], score["ppq"]
    duration = timeline.get("duration")
    if (score["version"] != "6.0.0" or type(ppq) is not int or not 1 <= ppq <= 32767
            or type(duration) is not int or not 1 <= duration < 2**53 or not 1 <= len(tracks) <= 8):
        raise ValueError("expected Core 6.0.0, SMF PPQ, explicit duration and 1–8 vocal tracks")
    report = dict(sourceSha256=hashlib.sha256(source).hexdigest(), ppq=ppq, tempoMap=[], tracks=[],
                  runningStatus=running_status, omittedStatusBytes=0,
                  defaultVelocity=88, defaultVelocityNotes=[], implicitNoteOffNotes=[], extendMissingLyrics=False,
                  omitted=["original IDs", "clip boundaries in standalone MIDI", "phonetics", "timbre", "expression", "port routing",
                           "harmony", "sections", "other score data"])
    data = bytearray(struct.pack(">4sIHHH", b"MThd", 6, 1, len(tracks) + 1, ppq))
    data += conductor(timeline, duration, report, click_source, clocks_per_click)
    channels = resolve_channels(tracks, report, channel_map, channel_source, allow_shared_channels)
    for track, channel in zip(tracks, channels):
        data += vocal(source, track, channel, duration, report)
        if len(data) > LIMIT:
            raise ValueError("SMF exceeds 1 MiB")
    report["midiSha256"] = hashlib.sha256(data).hexdigest()
    report.update(shared_channel_info(tracks, channels))
    conflict = report["firstChannelConflict"]
    if conflict:
        raise ValueError(f"channel {conflict['channel']} pitch {conflict['pitch']} "
                         f"{conflict['kind']} at tick {conflict['at']} between "
                         f"{conflict['tracks'][0]} and {conflict['tracks'][1]}")
    return bytes(data), report


def parse_channels(entries):
    if entries is None:
        return None
    result = {}
    for entry in entries:
        key, _, number = entry.rpartition("=")
        if not key or key in result or not number.isascii() or not number.isdecimal():
            raise ValueError("expected a unique TRACK_ID=CHANNEL for each track")
        result[key] = int(number)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("output", type=Path)
    clicks = parser.add_mutually_exclusive_group()
    clicks.add_argument("--clicks-from", type=Path, metavar="MIDI",
                        help="copy click intervals from a matching vocal SMF 1 file")
    clicks.add_argument("--clocks-per-click", type=int, help="fixed MIDI clocks per click (1–255, default 24)")
    channels = parser.add_mutually_exclusive_group()
    channels.add_argument("--channel", action="append", metavar="TRACK_ID=N",
                          help="repeat for every track, channels 1–16, distinct by default")
    channels.add_argument("--channels-from", type=Path, metavar="MIDI",
                          help="restore channels from matching imported tracks by ID")
    parser.add_argument("--allow-shared-channels", action="store_true",
                        help="allow separate tracks on one channel if equal pitches never overlap or touch")
    parser.add_argument("--running-status", action="store_true",
                        help="omit repeated note status bytes within each track, resetting after lyrics")
    args = parser.parse_args()
    try:
        with args.score.open("rb") as stream:
            source = stream.read(CORE_LIMIT + 1)
        donor = None
        if args.clicks_from is not None:
            with args.clicks_from.open("rb") as stream:
                donor = stream.read(LIMIT + 1)
        channel_source = None
        if args.channels_from is not None:
            with args.channels_from.open("rb") as stream:
                channel_source = stream.read(LIMIT + 1)
        data, report = export(source, click_source=donor, clocks_per_click=args.clocks_per_click,
                              channel_map=parse_channels(args.channel), channel_source=channel_source,
                              allow_shared_channels=args.allow_shared_channels, running_status=args.running_status)
        args.output.mkdir()
        (args.output / "source.ostf").write_bytes(source)
        (args.output / "voices.mid").write_bytes(data)
        (args.output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    except (SdkError, ValueError, OSError, KeyError, TypeError, IndexError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
