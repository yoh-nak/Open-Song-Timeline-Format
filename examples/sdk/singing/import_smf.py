"""Bounded SMF 1 singing example. See import-smf.md for the accepted event order."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import struct

from ostf_sdk import SdkError, validate_core_vocal_references
from ostf_sdk._json import parse_json

LIMIT = 1 << 20
REPORT_LIMIT = 32 * LIMIT
END = b"\xff\x2f\x00"


class Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0
        self.running = None
        self.omitted = 0

    def take(self, size):
        start = self.pos
        if start + size > len(self.data):
            raise ValueError(f"truncated data at offset {start}")
        self.pos += size
        return self.data[start:self.pos]

    def note_message(self, first):
        if first >= 128:
            if not 128 <= first <= 159:
                raise ValueError("expected MIDI note status")
            self.running = first
            pitch, velocity = self.take(2)
        else:
            if self.running is None:
                raise ValueError("missing MIDI status at track or meta boundary")
            self.omitted += 1
            pitch, velocity = first, self.take(1)[0]
        return self.running, pitch, velocity

    def expect(self, value):
        if self.take(len(value)) != value:
            raise ValueError(f"expected {value.hex()} ending at offset {self.pos}")

    def finish(self):
        if self.pos != len(self.data):
            raise ValueError("unexpected trailing bytes")

    def chunk(self):
        self.expect(b"MTrk")
        return Reader(self.take(int.from_bytes(self.take(4), "big")))

    def vlq(self):
        value = 0
        for _ in range(4):
            byte = self.take(1)[0]
            value = (value << 7) | (byte & 127)
            if byte < 128:
                return value
        raise ValueError("oversized MIDI variable length quantity")

    def text(self):
        value = self.take(self.vlq()).decode("utf8")
        if not value.strip():
            raise ValueError("empty name or lyric")
        return value


def conductor(reader, ppq):
    changes, timing = [], []
    meters, clicks = [], []
    tick = elapsed = 0
    while True:
        delta = reader.vlq()
        tick += delta
        reader.expect(b"\xff")
        kind = reader.take(1)[0]
        if kind == 47:
            reader.expect(b"\0")
            reader.finish()
            if not changes or not meters:
                raise ValueError("tempo and meter required at tick 0")
            return changes, timing, meters, clicks, tick
        if kind == 88:
            if len(meters) >= 4096:
                raise ValueError("more than 4096 meter events")
            if (not meters and tick) or (meters and tick <= meters[-1]["at"]):
                raise ValueError("meter ticks must start at zero and strictly increase")
            reader.expect(b"\x04")
            numerator, exponent, clocks, thirty_seconds = reader.take(4)
            if not clocks or thirty_seconds != 8:
                raise ValueError(f"unsupported metronome or notation scale at tick {tick}")
            if not 1 <= numerator <= 64 or exponent > 5:
                raise ValueError("unsupported meter")
            meters.append(dict(at=tick, numerator=numerator, denominator=2**exponent))
            clicks.append(dict(at=tick, clocksPerClick=clocks))
            continue
        if kind != 81 or len(changes) >= 4096:
            raise ValueError(f"unsupported conductor event or tempo limit at tick {tick}")
        if (not changes and tick) or (changes and tick <= changes[-1]["at"]):
            raise ValueError("tempo ticks must start at zero and strictly increase")
        reader.expect(b"\x03")
        micros = int.from_bytes(reader.take(3), "big")
        if micros < 60000:
            raise ValueError(f"unsupported tempo at tick {tick}")
        if timing:
            # Interleaved meter events consume MIDI deltas but do not reset the tempo clock.
            elapsed += (tick - timing[-1]["at"]) * timing[-1]["microsecondsPerQuarter"]
        # Integrate the original MIDI clock before converting any rate to BPM.
        time = Fraction(elapsed, ppq)
        bpm = 60000000 / micros
        changes.append(dict(at=tick, bpm=bpm))
        timing.append(dict(at=tick, microsecondsPerQuarter=micros,
                           elapsedMicroseconds=[time.numerator, time.denominator],
                           bpmRounded=Fraction(str(bpm)) != Fraction(60000000, micros)))


def vocal(reader, index, lyrics, extend):
    reader.expect(b"\0\xff\x03")
    name = reader.text()
    key = f"t{index}"
    doc, phrase, voice = "d." + key, "p." + key, "v." + key
    lyrics["documents"].append(dict(id=doc))
    lyrics["voices"].append(dict(id=voice, trackId=key, documentId=doc))
    notes, words = [], []
    tick = 0
    channel = None
    while True:
        tick += reader.vlq()
        status = reader.take(1)[0]
        text = None
        if status == 255:
            reader.running = None
            kind = reader.take(1)[0]
            if kind == 47:
                reader.expect(b"\0")
                reader.finish()
                break
            if kind != 5:
                raise ValueError(f"unsupported meta event {kind} at tick {tick}")
            text = reader.text()
            reader.expect(b"\0")
            status = reader.take(1)[0]
        status, pitch, velocity = reader.note_message(status)
        if not 144 <= status <= 159 or channel not in (None, status - 144):
            raise ValueError(f"expected single-channel note-on at tick {tick}")
        channel = status - 144
        duration = reader.vlq()
        if pitch > 127 or not 1 <= velocity <= 127 or not duration:
            raise ValueError("invalid note-on or duration")
        status, key_off, release = reader.note_message(reader.take(1)[0])
        if key_off != pitch or not (status == 128 + channel and release <= 127
                                    or status == 144 + channel and release == 0):
            raise ValueError(f"invalid note ending at tick {tick + duration}")
        if len(notes) >= 2048:
            raise ValueError("more than 2048 notes in one track")
        suffix = f"{key}.{len(notes)}"
        note = "n." + suffix
        event = dict(id=note, pitch=pitch, velocity=velocity, start=tick, duration=duration)
        if status == 128 + channel:
            event["releaseVelocity"] = release
        notes.append(event)
        if text is not None:
            words.append(text)
            unit = "u." + suffix
            lyrics["units"].append(dict(id=unit, phraseId=phrase, text=text))
            lyrics["alignments"].append(dict(id="a." + suffix, voiceId=voice,
                                             unitIds=[unit], noteIds=[note]))
        elif extend and words:
            lyrics["alignments"][-1]["noteIds"].append(note)
        else:
            raise ValueError(f"missing lyric at tick {tick}")
        tick += duration
    if not notes:
        raise ValueError("empty vocal track")
    lyrics["phrases"].append(dict(id=phrase, documentId=doc, text="".join(words)))
    clip = dict(id="c." + key, start=0, duration=tick, notes=notes)
    return dict(id=key, name=name, trackType="melodic", clips=[clip]), channel


def restore_clips(source, raw_report, ppq, tracks, channels):
    if len(raw_report) > REPORT_LIMIT:
        raise ValueError("clip report exceeds 32 MiB")
    # Reject duplicate keys, excessive nesting and unsafe numbers before using
    # the original integer tokens for clip offsets and counts.
    parse_json(raw_report)
    saved = json.loads(raw_report)
    if (not isinstance(saved, dict) or saved.get("midiSha256") != hashlib.sha256(source).hexdigest()
            or type(saved.get("ppq")) is not int or saved["ppq"] != ppq
            or not isinstance(saved.get("tracks"), list) or len(saved["tracks"]) != len(tracks)):
        raise ValueError("clip report does not match MIDI bytes, PPQ or track count")
    for track, channel, row in zip(tracks, channels, saved["tracks"]):
        flat = track["clips"][0]
        notes = flat["notes"]
        if (not isinstance(row, dict) or type(row.get("channelZeroBased")) is not int
                or row["channelZeroBased"] != channel or type(row.get("notes")) is not int
                or row["notes"] != len(notes) or not isinstance(row.get("clips"), list)
                or not 1 <= len(row["clips"]) <= len(notes)):
            raise ValueError("invalid track in clip report")
        clips = []
        cursor = stop = 0
        for index, entry in enumerate(row["clips"], 1):
            if (not isinstance(entry, dict) or set(entry) != {"start", "duration", "notes"}
                    or any(type(v) is not int for v in entry.values())):
                raise ValueError("invalid clip fields")
            start, length, count = entry["start"], entry["duration"], entry["notes"]
            if (start < stop or length <= 0 or start + length > flat["duration"]
                    or count <= 0 or cursor + count > len(notes)):
                raise ValueError("invalid clip interval or note count")
            stop = start + length
            local = []
            for note in notes[cursor:cursor + count]:
                if note["start"] < start or note["start"] + note["duration"] > stop:
                    raise ValueError("note outside reported clip")
                local.append(dict(note, start=note["start"] - start))
            cursor += count
            key = flat["id"] if len(row["clips"]) == 1 else f'{flat["id"]}.{index}'
            clips.append(dict(id=key, start=start, duration=length, notes=local))
        if cursor != len(notes) or stop != flat["duration"]:
            raise ValueError("clip report does not cover the MIDI track")
        track["clips"] = clips


def shared_channel_info(tracks, channels):
    """Use absolute ticks. The caller has checked monophony within each part."""
    shared = sorted({ch for ch in channels if channels.count(ch) > 1})
    gates = {}
    for track, channel in zip(tracks, channels):
        if channel not in shared:
            continue
        for clip in track["clips"]:
            for note in clip["notes"]:
                start = int(clip["start"] + note["start"])
                end = start + int(note["duration"])
                key = (channel, int(note["pitch"]))
                gates.setdefault(key, []).append((start, end, track["id"], note["id"]))
    first = None
    for (channel, pitch), rows in gates.items():
        rows.sort()
        for previous, current in zip(rows, rows[1:]):
            start, _, track, note = current
            if previous[2] == track or start > previous[1]:
                continue
            if first is None or start < first["at"]:
                first = dict(at=start, channel=channel + 1, pitch=pitch,
                             kind="same-tick" if start == previous[1] else "overlap",
                             tracks=[previous[2], track], notes=[previous[3], note])
            break
    return dict(sharedChannels=[ch + 1 for ch in shared], firstChannelConflict=first)


def convert(source, extend=False, *, clip_report=None):
    if len(source) > LIMIT:
        raise ValueError("input exceeds 1 MiB")
    reader = Reader(source)
    reader.expect(b"MThd\0\0\0\x06\0\x01")
    count, ppq = struct.unpack(">HH", reader.take(4))
    if not 2 <= count <= 9 or not 1 <= ppq <= 32767:
        raise ValueError("expected PPQ and 1–8 vocal tracks")
    changes, timing, meters, clicks, conductor_end = conductor(reader.chunk(), ppq)
    lyrics = {key: [] for key in ("documents", "phrases", "units", "voices", "alignments")}
    tracks, channels = [], []
    omitted = 0
    for index in range(1, count):
        try:
            part = reader.chunk()
            track, channel = vocal(part, index, lyrics, extend)
            omitted += part.omitted
        except ValueError as exc:
            raise ValueError(f"track {index}: {exc}") from exc
        tracks.append(track)
        channels.append(channel)
    reader.finish()
    duration = max(conductor_end, max(t["clips"][0]["duration"] for t in tracks))
    if clip_report is not None:
        restore_clips(source, clip_report, ppq, tracks, channels)
    if changes[-1]["at"] >= duration:
        raise ValueError("last tempo must precede the end of the score")
    if meters[-1]["at"] >= duration:
        raise ValueError("last meter must precede the end of the score")
    score = dict(format="OSTF", version="6.0.0", ppq=ppq, song=dict(title="Imported vocals"),
                 timeline=dict(duration=duration, sections=[], meterChanges=meters,
                               tempoChanges=changes),
                 tracks=tracks, lyrics=lyrics, harmony=dict(chords=[], scales=[]),
                 resources=[], soundSlots=[])
    candidate = json.dumps(score, ensure_ascii=False, indent=2).encode()
    validate_core_vocal_references(candidate, len(candidate))
    report = dict(sourceSha256=hashlib.sha256(source).hexdigest(),
                  candidateSha256=hashlib.sha256(candidate).hexdigest(),
                  microsecondsPerQuarter=timing[0]["microsecondsPerQuarter"],
                  bpmRounded=any(t["bpmRounded"] for t in timing), tempoMap=timing,
                  conductorEndTick=conductor_end, meterMap=meters, ppq=ppq, clickMap=clicks,
                  channelsZeroBased=channels, extendMissingLyrics=extend,
                  channelMap={track["id"]: channel + 1 for track, channel in zip(tracks, channels)},
                  generated=["title", "IDs", "one concatenated phrase per track"],
                  omitted=["channel routing", "metronome settings in standalone Core"],
                  unavailable=["phonetics", "timbre", "original alignment IDs"])
    report.update(shared_channel_info(tracks, channels))
    report["omittedStatusBytes"] = omitted
    report["implicitNoteOffNotes"] = [n["id"] for t in tracks for c in t["clips"]
                                      for n in c["notes"] if "releaseVelocity" not in n]
    report["clipMode"] = "single" if clip_report is None else "report"
    if clip_report is not None:
        report["clipReportSha256"] = hashlib.sha256(clip_report).hexdigest()
    return candidate, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("midi", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--extend-missing-lyrics", action="store_true")
    parser.add_argument("--clip-report", type=Path, help="restore clip timing from the matching export report")
    args = parser.parse_args()
    try:
        with args.midi.open("rb") as stream:
            source = stream.read(LIMIT + 1)
        layout = None
        if args.clip_report is not None:
            with args.clip_report.open("rb") as stream:
                layout = stream.read(REPORT_LIMIT + 1)
        candidate, report = convert(source, args.extend_missing_lyrics, clip_report=layout)
        args.output.mkdir()
        (args.output / "source.mid").write_bytes(source)
        (args.output / "candidate.ostf").write_bytes(candidate)
        (args.output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    except (ValueError, OSError, SdkError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
