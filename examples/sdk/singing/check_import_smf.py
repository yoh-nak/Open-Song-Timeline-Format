"""Run from the repository root with sdk/python/src on PYTHONPATH."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from ostf_sdk import SdkError, read_core_lyric_window
from export_smf import export
from ostf_sdk._singing import _plan
from import_smf import convert
from preview import midi

# Hand-encoded independent input, PPQ 480, 3/4, 500001 us/qn, one rest, two notes.
header = bytes.fromhex("4d546864 00000006 0001 0002 01e0")
tempo = bytes.fromhex("00 ff5103 07a121 00 ff5804 03021808 00 ff2f00")
part = bytes.fromhex("00 ff0301 41 8170 ff0503 e38182 00 923c50 8360 823c00 "
                     "00 ff0501 61 00 923e40 8170 823e00 78 ff2f00")


def fixture(data, conductor=tempo):
    return header + b"".join(b"MTrk" + len(x).to_bytes(4, "big") + x for x in (conductor, data))


source = fixture(part)
candidate, report = convert(source)
score = json.loads(candidate)
assert score["ppq"] == 480 and score["timeline"]["duration"] == 1080
assert score["timeline"]["meterChanges"] == [dict(at=0, numerator=3, denominator=4)]
assert score["timeline"]["tempoChanges"][0]["bpm"] == 60000000 / 500001
assert report["bpmRounded"] and report["channelsZeroBased"] == [2]
assert [n["velocity"] for n in score["tracks"][0]["clips"][0]["notes"]] == [80, 64]


def events(data, names):
    return [(e["beginTick"], e["endTick"], e["pitch"], e["text"], e["continuation"])
            for e in _plan(data, names)["events"]]


assert events(candidate, ["t1"]) == [(240, 720, 60, "あ", False), (720, 960, 62, "a", False)]
extended = fixture(part.replace(bytes.fromhex("ff05016100"), b""))
assert events(convert(extended, True)[0], ["t1"])[1] == (720, 960, 62, "あ", True)
bad = [extended, source + b"x", source[:12] + b"\x80" + source[13:],
       source.replace(b"\x82\x3c", b"\x82\x3d"), source.replace(b"\x82\x3c", b"\x83\x3c"),
       source.replace(b"\xe3", b"\xfe"), fixture(part[:5] + b"\x80"*4 + part[5:]),
       source.replace(b"\xff\x51", b"\xff\x52"), source.replace(b"\x92\x3c\x50", b"\x92\x3c\0")]
# Meter first, 120 BPM, then 80 BPM inside the first note, then a fractional
# BPM at the second onset. Tick 721 tests an exact sub-microsecond remainder.
initial = bytes.fromhex("00 ff5804 03021808 00 ff5103 07a120")
slow = bytes.fromhex("8360 ff5103 0b71b0")
change = bytes.fromhex("8170 ff5103 07a121")
last = bytes.fromhex("01 ff5103 061a80")
end = bytes.fromhex("00 ff2f00")
mapped = fixture(part, initial + slow + change + last + bytes.fromhex("835f ff2f00"))
result, timing = convert(mapped)
written, export_report = export(result)
# The writer assigns channel zero, while the independent fixture uses channel two.
expected_part = bytes.fromhex("00 ff0301 41 8170 ff0503 e38182 00 903c50 8360 803c00 "
                              "00 ff0501 61 00 903e40 8170 803e00 78 ff2f00")
assert written == fixture(expected_part, initial + slow + change + last + bytes.fromhex("835f ff2f00"))
assert convert(written)[0] == result
assert not export_report["defaultVelocityNotes"]
assert not export_report["implicitNoteOffNotes"] and not timing["implicitNoteOffNotes"]
# Hand-coded Note Off and Note On zero. Neither changes attack velocity.
for level in range(128):
    release_input = mapped.replace(bytes.fromhex("823c00"), bytes([0x82, 60, level]))
    release_core, info = convert(release_input)
    release_notes = json.loads(release_core)["tracks"][0]["clips"][0]["notes"]
    assert [(n["velocity"], n["releaseVelocity"]) for n in release_notes] == [(80, level), (64, 0)]
    reencoded, details = export(release_core)
    assert reencoded == written.replace(bytes.fromhex("803c00"), bytes([0x80, 60, level]))
    assert not info["implicitNoteOffNotes"] and not details["implicitNoteOffNotes"]
implicit_midi = mapped.replace(bytes.fromhex("823c00"), bytes.fromhex("923c00"))
implicit_core, implicit_info = convert(implicit_midi)
implicit_notes = json.loads(implicit_core)["tracks"][0]["clips"][0]["notes"]
assert "releaseVelocity" not in implicit_notes[0] and implicit_notes[1]["releaseVelocity"] == 0
implicit_out, implicit_report = export(implicit_core, channel_source=mapped)
assert implicit_report["implicitNoteOffNotes"] == implicit_info["implicitNoteOffNotes"] == ["n.t1.0"]
assert convert(implicit_out)[0] == implicit_core
assert implicit_out == export(result, channel_source=mapped)[0].replace(bytes.fromhex("823c00"), bytes.fromhex("923c00"))
for invalid in ("823c80", "923c01", "933c00", "923d00"):
    bad.append(mapped.replace(bytes.fromhex("823c00"), bytes.fromhex(invalid)))
assert [t["rounded"] for t in export_report["tempoMap"]] == [False, False, True, False]
legato = convert(extended, True)[0]
legato_midi, legato_report = export(legato)
assert legato_report["extendMissingLyrics"] and convert(legato_midi, True)[0] == legato
timeline = json.loads(result)["timeline"]
assert timeline["duration"] == timing["conductorEndTick"] == 1200
assert timeline["tempoChanges"] == [dict(at=0, bpm=120), dict(at=480, bpm=80),
                                     dict(at=720, bpm=60000000 / 500001), dict(at=721, bpm=150)]
assert timing["microsecondsPerQuarter"] == 500000 and timing["bpmRounded"]
assert [r["microsecondsPerQuarter"] for r in timing["tempoMap"]] == [500000, 750000, 500001, 400000]
assert [r["bpmRounded"] for r in timing["tempoMap"]] == [False, False, True, False]
assert [r["elapsedMicroseconds"] for r in timing["tempoMap"]] == [
    [0, 1], [500000, 1], [875000, 1], [420500001 // 3, 160]]
for tick, start, stop, pitch, word in [(480, 240, 720, 60, "あ"), (720, 720, 960, 62, "a")]:
    window = read_core_lyric_window(result, "t1", tick, tick + 1, len(result), 200000)
    note, = window.notes
    link, = window.alignments
    assert (note.start_tick, note.end_tick, note.pitch) == (start, stop, pitch)
    assert link.note_ids == (note.id,)
    assert window.unit_text == {link.unit_ids[0]: word}

step = bytes.fromhex("01 ff5103 07a120")
# PPQ 480. One 1/4 bar then one 1/8 bar. The first note crosses the
# first boundary. At tick 720 both meter and tempo change on the next lyric.
opening = bytes.fromhex("00 ff5804 01021808 00 ff5103 07a120")
eighth = bytes.fromhex("8360 ff5804 01031808")
compound = bytes.fromhex("8170 ff5804 06031808 00 ff5103 0b71b0")
reversed_pair = bytes.fromhex("8170 ff5103 0b71b0 00 ff5804 06031808")
tail = bytes.fromhex("8268 ff2f00")
mixed = fixture(part, opening + eighth + reversed_pair + tail)
mixed_core, mixed_report = convert(mixed)
meters = [dict(at=0, numerator=1, denominator=4), dict(at=480, numerator=1, denominator=8),
          dict(at=720, numerator=6, denominator=8)]
assert mixed_report["meterMap"] == json.loads(mixed_core)["timeline"]["meterChanges"] == meters
assert mixed_report["tempoMap"][1]["elapsedMicroseconds"] == [750000, 1]
assert json.loads(mixed_core)["tracks"] == score["tracks"]
assert json.loads(mixed_core)["lyrics"] == score["lyrics"]
mixed_out, mixed_export = export(mixed_core)
assert mixed_export["meterMap"] == meters
assert mixed_out == fixture(expected_part, opening + eighth + compound + tail)
reopened, reopened_report = convert(mixed_out)
assert reopened == mixed_core and reopened_report["tempoMap"] == mixed_report["tempoMap"]

# Two tracks with the same name but different notes, on channels 3 and 16.
def duet(first, second):
    head = bytes.fromhex("4d546864 00000006 0001 0003 01e0")
    clock = initial + bytes.fromhex("8838 ff2f00")
    return head + b"".join(b"MTrk" + len(x).to_bytes(4, "big") + x for x in (clock, first, second))


# Independent bytes: pitch zero, then a 128-tick gap and an unlabelled note.
clock = initial + bytes.fromhex("8838 ff2f00")
prefix = bytes.fromhex("00 ff0301 52 00 ff0501 61 00")
short = prefix + bytes.fromhex("92007f 8170 0000 8100 3c41 78 823c7f 00 ff0501 62 00 923e40 78 3e00 00 ff2f00")
full = prefix + bytes.fromhex("92007f 8170 920000 8100 923c41 78 823c7f 00 ff0501 62 00 923e40 78 923e00 00 ff2f00")
compact, explicit = fixture(short, clock), fixture(full, clock)
run_core, run_info = convert(compact, True)
assert run_info["omittedStatusBytes"] == 3
assert convert(explicit, True)[0] == run_core and convert(explicit, True)[1]["omittedStatusBytes"] == 0
assert export(run_core, channel_source=compact)[0] == explicit
packed, packed_report = export(run_core, channel_source=explicit, running_status=True)
assert packed == compact and packed_report["omittedStatusBytes"] == len(explicit) - len(packed) == 3
assert convert(packed, True, clip_report=json.dumps(packed_report).encode())[0] == run_core
assert export(result, running_status=True)[0] == written
assert export(result, running_status=True)[1]["omittedStatusBytes"] == 0
assert [n.get("releaseVelocity") for n in json.loads(run_core)["tracks"][0]["clips"][0]["notes"]] == [None, 127, None]
# Even if the previous event used 9n, a lyric cancels that status.
no_first = prefix + bytes.fromhex("3c40 78 3c00 00 ff2f00")
invalid_run = [
    fixture(prefix + bytes.fromhex("923c40 78 3c00 00 ff0501 62 00 3e40 78 3e00 00 ff2f00")),
    fixture(no_first), duet(short, no_first),
    fixture(prefix + bytes.fromhex("923c40 78 3c")),
    fixture(prefix + bytes.fromhex("923c40 78 3c01 00 ff2f00")),
    fixture(prefix + bytes.fromhex("923c40 78 823c00 00 3e40 78 3e00 00 ff2f00")),
    fixture(prefix + bytes.fromhex("923c40 78 3d00 00 ff2f00")),
]
for malformed in invalid_run:
    try:
        convert(malformed, True)
    except ValueError:
        continue
    raise AssertionError("invalid running status accepted")
assert convert(duet(short, short), True)[1]["omittedStatusBytes"] == 6

high = bytes.fromhex("00 ff0301 41 00 ff0501 75 00 9f4555 8360 8f4500 8458 ff2f00")
pair = duet(part, high)
pair_core, pair_info = convert(pair)
assert pair_info["channelMap"] == {"t1": 3, "t2": 16} and pair_info["channelsZeroBased"] == [2, 15]
assert export(pair_core, channel_source=pair)[0] == pair
swapped = json.loads(pair_core)
swapped["tracks"].reverse()
swapped_bytes = json.dumps(swapped).encode()
reordered, routing = export(swapped_bytes, channel_source=pair)
assert reordered == duet(high, part)
assert routing["channelMode"] == "source" and routing["channelMap"] == pair_info["channelMap"]
assert routing["channelSourceSha256"] == hashlib.sha256(pair).hexdigest()
assert [t["channelZeroBased"] for t in routing["tracks"]] == [15, 2]
assigned, assignment = export(swapped_bytes, channel_map={"t1": 1, "t2": 16})
assert assigned == duet(high, expected_part) and assignment["channelMode"] == "explicit"
assert convert(assigned)[1]["channelsZeroBased"] == [15, 0]
assert export(swapped_bytes)[1]["channelMap"] == {"t2": 1, "t1": 2}
swapped["lyrics"]["units"][0]["text"] = "お"
swapped["lyrics"]["phrases"][0]["text"] = "おa"
lyric_edit, _ = export(json.dumps(swapped).encode(), channel_source=pair)
assert convert(lyric_edit)[1]["channelsZeroBased"] == [15, 2]
assert json.loads(convert(lyric_edit)[0])["lyrics"]["units"][1]["text"] == "お"
# Same channel, different pitches can sound together. Track A's pitch 60
# begins at tick 240. Check the exact boundary against a second track.
shared_high = bytes.fromhex("00 ff0301 41 00 ff0501 75 00 924555 8360 824500 8458 ff2f00")
safe_pair = duet(part, shared_high)
safe_core, safe_info = convert(safe_pair)
assert safe_info["sharedChannels"] == [3] and safe_info["firstChannelConflict"] is None
assert pair_info["sharedChannels"] == [] and pair_info["firstChannelConflict"] is None
routed_pair, shared_info = export(pair_core, channel_map={"t1": 3, "t2": 3}, allow_shared_channels=True)
assert routed_pair == safe_pair and shared_info["sharedChannels"] == [3]
assert export(safe_core, channel_source=safe_pair, allow_shared_channels=True)[0] == safe_pair
assert export(safe_core)[0] != safe_pair
earlier = bytes.fromhex("00 ff0301 42 00 ff0501 75 00 923c55")
off = bytes.fromhex("823c00")
gap = earlier + bytes.fromhex("816f") + off + bytes.fromhex("8649 ff2f00")
touch = earlier + bytes.fromhex("8170") + off + bytes.fromhex("8648 ff2f00")
overlap = earlier + bytes.fromhex("8171") + off + bytes.fromhex("8647 ff2f00")
for event, kind in [(gap, None), (touch, "same-tick"), (overlap, "overlap")]:
    for sequence in [duet(part, event), duet(event, part)]:
        core, detail = convert(sequence)
        conflict = detail["firstChannelConflict"]
        if kind is None:
            assert conflict is None
            assert export(core, channel_source=sequence, allow_shared_channels=True)[0] == sequence
            continue
        assert (conflict["kind"], conflict["at"], conflict["pitch"], conflict["channel"]) == (kind, 240, 60, 3)
        assert set(conflict["tracks"]) == {"t1", "t2"}
        assert export(core)[1]["sharedChannels"] == []
        try:
            export(core, channel_source=sequence, allow_shared_channels=True)
        except ValueError as exc:
            assert f"channel 3 pitch 60 {kind} at tick 240" in str(exc)
        else:
            raise AssertionError("unsafe same-pitch channel reuse")
shared = duet(part, part)
channel_errors = [
    (pair_core, dict(channel_map=m)) for m in (
        {}, {"t1": 1}, {"t1": 3, "t2": 3}, {"t1": 1, "t3": 2}, {"t1": 1, "t2": 2, "x": 5},
        {"t1": 0, "t2": 2}, {"t1": 1, "t2": 17}, {"t1": True, "t2": 2}, {"t1": "1", "t2": 2})
] + [
    (pair_core, dict(channel_source=pair, channel_map=pair_info["channelMap"])),
    (pair_core, dict(channel_source=pair[:12] + bytes.fromhex("03c0") + pair[14:])),
    (pair_core, dict(channel_source=duet(high, part))),
    (pair_core, dict(channel_source=source)),
    (convert(shared)[0], dict(channel_source=shared)),
]
for core, options in channel_errors:
    try:
        export(core, **options)
    except ValueError:
        continue
    raise AssertionError(options)

# A quarter, an eighth, then a dotted quarter. No change to the Core clock.
click_events = bytes.fromhex("00 ff5804 01021808 00 ff5103 07a120 "
                             "8360 ff5804 01030c08 8170 ff5804 06032408 00 ff5103 0b71b0")
donor = fixture(part, click_events + tail)
clicked_core, clicked_report = convert(donor)
assert clicked_core == mixed_core and clicked_report["tempoMap"] == mixed_report["tempoMap"]
assert clicked_report["clickMap"] == [dict(at=0, clocksPerClick=24), dict(at=480, clocksPerClick=12),
                                      dict(at=720, clocksPerClick=36)]
assert mixed_export["clickMode"] == "default" and mixed_export["clickMap"] == mixed_report["clickMap"]
restored_clicks, click_report = export(clicked_core, click_source=donor)
assert restored_clicks == fixture(expected_part, click_events + tail)
assert click_report["clickSourceSha256"] == hashlib.sha256(donor).hexdigest()
assert click_report["clickMode"] == "source" and click_report["clickMap"] == clicked_report["clickMap"]
changed = json.loads(clicked_core)
changed["tracks"][0]["clips"][0]["notes"][0]["pitch"] = 67
changed["lyrics"]["units"][0]["text"] = "お"
changed["lyrics"]["phrases"][0]["text"] = "おa"
edited_midi, _ = export(json.dumps(changed).encode(), click_source=donor)
edited_core, edited_report = convert(edited_midi)
assert json.loads(edited_core) == changed and edited_report["clickMap"] == click_report["clickMap"]
for interval in (1, 36, 255):
    fixed, fixed_report = export(clicked_core, clocks_per_click=interval)
    assert fixed_report["clickMode"] == "fixed"
    assert [c["clocksPerClick"] for c in convert(fixed)[1]["clickMap"]] == [interval] * 3
invalid_clicks = [
    dict(clocks_per_click=0), dict(clocks_per_click=256), dict(clocks_per_click=True),
    dict(click_source=donor, clocks_per_click=24), dict(click_source=donor[:-1]),
    dict(click_source=donor[:12] + bytes.fromhex("03c0") + donor[14:]),
    dict(click_source=fixture(part, click_events.replace(b"\x83\x60", b"\x83\x61") + tail)),
    dict(click_source=fixture(part, click_events.replace(b"\x06\x03", b"\x03\x03") + tail)),
    dict(click_source=source),
]
for options in invalid_clicks:
    try:
        export(clicked_core, **options)
    except ValueError:
        continue
    raise AssertionError(options)
bad.append(fixture(part, opening + bytes.fromhex("01 ff5804 04020008") + end))

meter_step = bytes.fromhex("01 ff5804 04021808")
meter_limit = fixture(part, initial + meter_step * 4095 + bytes.fromhex("01 ff2f00"))
full_score, full_report = convert(meter_limit)
assert len(full_report["meterMap"]) == 4096
assert convert(export(full_score)[0])[0] == full_score
bad += [fixture(part, data + end) for data in (
    initial + meter_step * 4096, initial[8:] + eighth, opening + eighth + b"\0" + eighth[2:],
    opening + bytes.fromhex("8838 ff5804 04021808"),
    opening + bytes.fromhex("01 ff5804 00021808"), opening + bytes.fromhex("01 ff5804 04061808"),
    opening + bytes.fromhex("01 ff5804 04021807"))]
maximum = fixture(part, initial + step * 4095 + bytes.fromhex("01 ff2f00"))
maximum_score, maximum_report = convert(maximum)
assert len(maximum_report["tempoMap"]) == 4096
assert convert(export(maximum_score)[0])[0] == maximum_score
bad += [fixture(part, data + end) for data in (
    initial + step * 4096, initial + b"\0" + step[1:], initial + step[:4] + bytes(3),
    initial + step[:4] + (59999).to_bytes(3, "big"), initial + initial[:8],
    initial[:8] + slow, initial[8:], initial[:8], initial + bytes.fromhex("8838 ff5103 07a120"))]
for data in bad + [source[:i] for i in range(len(source))]:
    try:
        convert(data)
    except ValueError:
        continue
    raise AssertionError(data)

original = Path(__file__).with_name("voices.ostf").read_bytes()
tracks = ["lead", "upper", "lower"]
sequence = midi(json.loads(original), _plan(original, tracks), tracks)
restored, _ = convert(sequence, True)
rows = events(restored, ["t1", "t2", "t3"])
assert len(rows) == 24 and rows == events(original, tracks)
direct, direct_report = export(original)
assert len(direct_report["defaultVelocityNotes"]) == 24
assert len(direct_report["implicitNoteOffNotes"]) == 24
assert len(convert(direct)[1]["implicitNoteOffNotes"]) == 24
assert events(convert(direct)[0], ["t1", "t2", "t3"]) == rows

# A separate Core-authored case exceeds the preview's duration and pitch limits.
edited = json.loads(result)
edited["timeline"]["duration"] = 100000
edited["timeline"]["tempoChanges"] = [dict(at=0, bpm=123), dict(at=90000, bpm=60)]
edited["tracks"][0]["clips"][0]["notes"][0]["pitch"] = 24
song, changes = export(json.dumps(edited).encode())
assert changes["tempoMap"][0]["microsecondsPerQuarter"] == 487805
assert changes["tempoMap"][0]["rounded"]
again = json.loads(convert(song)[0])
assert again["timeline"]["duration"] == 100000
assert again["timeline"]["tempoChanges"][1] == dict(at=90000, bpm=60)
assert again["tracks"] == edited["tracks"] and again["lyrics"] == edited["lyrics"]

def reject_edit(mutator):
    score = json.loads(result)
    mutator(score)
    try:
        export(json.dumps(score).encode())
    except (ValueError, SdkError):
        return
    raise AssertionError(score)


edits = [
    lambda s: s["timeline"].update(barOrigin=120),
    lambda s: s["timeline"].update(meterChanges=[]),
    lambda s: s["timeline"].update(meterChanges=meters + [meters[-1]]),
    lambda s: s["timeline"].update(meterChanges=[meters[0], meters[2], meters[1]]),
    lambda s: s["timeline"].update(meterChanges=full_report["meterMap"] + [meters[0]]),
    lambda s: s["timeline"]["meterChanges"][0].update(at=1),
    lambda s: s["timeline"]["meterChanges"].append(dict(at=1200, numerator=4, denominator=4)),
    lambda s: s["timeline"]["meterChanges"][0].update(beatGroups=[1, 2]),
    lambda s: s.update(ppq=32768),
    lambda s: s["timeline"]["tempoChanges"][0].update(at=1),
    lambda s: s["timeline"]["tempoChanges"][2].update(at=480),
    lambda s: s["timeline"]["tempoChanges"][3].update(at=1200),
    lambda s: s["timeline"]["tempoChanges"][1].update(bpm=3),
    lambda s: s["timeline"]["tempoChanges"][1].update(bpm=True),
    lambda s: s["timeline"].update(duration=2**29),
    lambda s: s["timeline"]["meterChanges"][0].update(denominator=3),
    lambda s: s["tracks"][0]["clips"][0]["notes"][1].update(start=719),
    lambda s: s["tracks"][0]["clips"][0]["notes"][1].update(probability=0.5),
    lambda s: s["lyrics"]["alignments"].pop(),
    lambda s: s["lyrics"]["alignments"][0]["noteIds"].append("n.t1.1"),
]
for invalid_level in (-1, 128, True, 1.5, None):
    edits.append(lambda s, v=invalid_level: s["tracks"][0]["clips"][0]["notes"][0].update(releaseVelocity=v))
for edit in edits:
    reject_edit(edit)

# Reverse storage order, leading silence, a gap, two local offsets and a tail.
split = json.loads(candidate)
voice = split["tracks"][0]
first, second = voice["clips"][0]["notes"]
voice["clips"] = [
    dict(id="later", start=810, duration=270, notes=[dict(second, start=30, duration=120)]),
    dict(id="early", start=120, duration=600, notes=[dict(first, start=120)]),
]
split_bytes = json.dumps(split).encode()
split_midi, split_report = export(split_bytes)
split_layout = json.dumps(split_report).encode()
split_part = bytes.fromhex("00 ff0301 41 8170 ff0503 e38182 00 903c50 8360 803c00 "
                           "78 ff0501 61 00 903e40 78 803e00 78 ff2f00")
assert split_midi == fixture(split_part, tempo[7:-4] + tempo[:7] + bytes.fromhex("8838 ff2f00"))
flat, flat_info = convert(split_midi)
assert flat_info["clipMode"] == "single" and len(json.loads(flat)["tracks"][0]["clips"]) == 1
rebuilt, info = convert(split_midi, clip_report=split_layout)
assert info["clipReportSha256"] == hashlib.sha256(split_layout).hexdigest()
rebuilt_clips = json.loads(rebuilt)["tracks"][0]["clips"]
assert [(c["start"], c["duration"], c["notes"][0]["start"]) for c in rebuilt_clips] == [
    (120, 600, 120), (810, 270, 30)]
assert events(flat, ["t1"]) == events(rebuilt, ["t1"]) == [
    (240, 720, 60, "あ", False), (840, 960, 62, "a", False)]
assert export(rebuilt)[0] == split_midi
release_split = json.loads(split_bytes)
later, early = release_split["tracks"][0]["clips"]
later["notes"][0]["releaseVelocity"] = 127
early["notes"][0]["releaseVelocity"] = 1
split_out, layout = export(json.dumps(release_split).encode())
rejoined = convert(split_out, clip_report=json.dumps(layout).encode())[0]
assert [c["notes"][0]["releaseVelocity"] for c in json.loads(rejoined)["tracks"][0]["clips"]] == [1, 127]

# Import a duet with two identically named parts on 3 and 16. Split the
# first part without moving either note, then restore from the export report.
partitioned = json.loads(pair_core)
lead = partitioned["tracks"][0]
left, right = lead["clips"][0]["notes"]
lead["clips"] = [
    dict(id="verse.b", start=720, duration=360, notes=[dict(right, start=0)]),
    dict(id="verse.a", start=120, duration=600, notes=[dict(left, start=120)]),
]
partition_midi, partition_report = export(json.dumps(partitioned).encode(), channel_source=pair)
assert partition_midi == pair
partition_core, _ = convert(pair, clip_report=json.dumps(partition_report).encode())
assert export(partition_core, channel_source=pair)[0] == pair
parts = json.loads(partition_core)
parts["tracks"].reverse()
parts["lyrics"]["units"][0]["text"] = "お"
parts["lyrics"]["phrases"][0]["text"] = "おa"
parts_bytes = json.dumps(parts).encode()
parts_midi, parts_report = export(parts_bytes, channel_source=pair)
assert parts_report["channelMap"] == {"t2": 16, "t1": 3}
assert parts_midi == duet(high, part.replace("あ".encode(), "お".encode()))
assert export(rebuilt, channel_source=split_midi)[0] == split_midi
stale = [
    lambda c: c[0]["notes"][0].update(start=119),
    lambda c: c[1]["notes"][0].update(pitch=64),
    lambda c: c[1]["notes"][0].update(velocity=66),
    lambda c: c[0]["notes"][0].update(duration=479),
    lambda c: c[1].update(duration=359),
    lambda c: c[0]["notes"][0].update(id="other"),
    lambda c: c[1].update(start=719),
]
for change_clip in stale:
    changed_parts = json.loads(parts_bytes)
    change_clip(changed_parts["tracks"][1]["clips"])
    try:
        export(json.dumps(changed_parts).encode(), channel_source=pair)
    except (ValueError, SdkError):
        continue
    raise AssertionError("stale channel source accepted")

bad_layouts = [json.dumps(export_report).encode(), b"{}", b'{"ppq":480,"ppq":480}']
for index, fields in [(0, dict(start=True)), (0, dict(duration=599)), (0, dict(notes=2)),
                      (1, dict(start=710)), (1, dict(duration=269)), (1, dict(notes=0))]:
    broken = json.loads(split_layout)
    broken["tracks"][0]["clips"][index].update(fields)
    bad_layouts.append(json.dumps(broken).encode())
for broken in bad_layouts:
    try:
        convert(split_midi, clip_report=broken)
    except (ValueError, SdkError):
        continue
    raise AssertionError("accepted a mismatched clip report")

for index, fields in [(0, dict(start=700)), (1, dict(duration=599)), (1, dict(notes=[])),
                      (0, dict(duration=271)), (0, dict(enabled=False))]:
    broken = json.loads(split_bytes)
    broken["tracks"][0]["clips"][index].update(fields)
    try:
        export(json.dumps(broken).encode())
    except (ValueError, SdkError):
        continue
    raise AssertionError("accepted invalid clips")

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "song.mid"
    output = Path(folder) / "result"
    cmd = [sys.executable, str(Path(__file__).with_name("import_smf.py")), str(path), str(output)]
    path.write_bytes(extended)
    assert subprocess.run(cmd, capture_output=True).returncode == 2 and not output.exists()
    path.write_bytes(mixed)
    mapped_output = Path(folder) / "mapped"
    subprocess.run([*cmd[:-1], str(mapped_output)], check=True)
    assert (mapped_output / "candidate.ostf").read_bytes() == mixed_core
    assert json.loads((mapped_output / "report.json").read_bytes()) == mixed_report
    path.write_bytes(source)
    subprocess.run(cmd, check=True)
    assert subprocess.run(cmd, capture_output=True).returncode == 2
    assert (output / "source.mid").read_bytes() == source
    assert (output / "candidate.ostf").read_bytes() == candidate
    saved = json.loads((output / "report.json").read_bytes())
    assert saved["sourceSha256"] == hashlib.sha256(source).hexdigest()
    assert saved["candidateSha256"] == hashlib.sha256(candidate).hexdigest()
    destination = Path(folder) / "export"
    export_cmd = [sys.executable, str(Path(__file__).with_name("export_smf.py")),
                  str(mapped_output / "candidate.ostf"), str(destination)]
    subprocess.run(export_cmd, check=True)
    assert subprocess.run(export_cmd, capture_output=True).returncode == 2
    assert (destination / "source.ostf").read_bytes() == mixed_core
    assert (destination / "voices.mid").read_bytes() == mixed_out
    saved_export = json.loads((destination / "report.json").read_bytes())
    assert saved_export["sourceSha256"] == hashlib.sha256(mixed_core).hexdigest()
    assert saved_export["midiSha256"] == hashlib.sha256(mixed_out).hexdigest()
    assert saved_export["meterMap"] == meters
    donor_path = Path(folder) / "clicks.mid"
    donor_path.write_bytes(donor)
    target = Path(folder) / "with-clicks"
    cli = [*export_cmd[:-1], str(target)]
    assert subprocess.run([*cli, "--clicks-from", str(path)], capture_output=True).returncode == 2
    assert not target.exists()
    subprocess.run([*cli, "--clicks-from", str(donor_path)], check=True)
    assert (target / "voices.mid").read_bytes() == restored_clicks
    assert json.loads((target / "report.json").read_bytes()) == click_report
    fixed_target = Path(folder) / "fixed"
    subprocess.run([*export_cmd[:-1], str(fixed_target), "--clocks-per-click", "36"], check=True)
    assert (fixed_target / "voices.mid").read_bytes() == export(mixed_core, clocks_per_click=36)[0]
    duet_path = Path(folder) / "duet.mid"
    duet_path.write_bytes(pair)
    duet_score = Path(folder) / "duet.ostf"
    duet_score.write_bytes(swapped_bytes)
    routed = Path(folder) / "routed"
    route_cmd = [*export_cmd[:2], str(duet_score), str(routed)]
    for args in (["--channel", "t1=1", "--channel", "t1=3", "--channel", "t2=16"],
                 ["--channel", "t1=1", "--channels-from", str(duet_path)], ["--channel", "t1=+1"]):
        assert subprocess.run([*route_cmd, *args], capture_output=True).returncode == 2
        assert not routed.exists()
    subprocess.run([*route_cmd, "--channels-from", str(duet_path), "--clicks-from", str(duet_path)], check=True)
    assert (routed / "voices.mid").read_bytes() == reordered
    manual = Path(folder) / "manual"
    subprocess.run([*route_cmd[:-1], str(manual), "--channel", "t1=1", "--channel", "t2=16"], check=True)
    assert (manual / "voices.mid").read_bytes() == assigned
    shared_target = Path(folder) / "shared"
    shared_cmd = [*route_cmd[:-1], str(shared_target), "--channel", "t1=3", "--channel", "t2=3"]
    assert subprocess.run(shared_cmd, capture_output=True).returncode == 2 and not shared_target.exists()
    subprocess.run([*shared_cmd, "--allow-shared-channels"], check=True)
    assert (shared_target / "voices.mid").read_bytes() == duet(shared_high, part)
    unsafe_target = Path(folder) / "conflict"
    unsafe_score = Path(folder) / "touch.ostf"
    unsafe_score.write_bytes(convert(duet(part, touch))[0])
    refusal = subprocess.run([*route_cmd[:2], str(unsafe_score), str(unsafe_target), "--channel",
                              "t1=3", "--channel", "t2=3", "--allow-shared-channels"], capture_output=True)
    assert refusal.returncode == 2 and b"same-tick at tick 240" in refusal.stderr and not unsafe_target.exists()
    split_path = Path(folder) / "split.mid"
    split_path.write_bytes(split_midi)
    layout_path = Path(folder) / "layout.json"
    restored_path = Path(folder) / "restored"
    restore_cmd = [*cmd[:2], str(split_path), str(restored_path), "--clip-report", str(layout_path)]
    layout_path.write_bytes(bad_layouts[0])
    assert subprocess.run(restore_cmd, capture_output=True).returncode == 2 and not restored_path.exists()
    layout_path.write_bytes(split_layout)
    subprocess.run(restore_cmd, check=True)
    assert (restored_path / "candidate.ostf").read_bytes() == rebuilt
    duet_score.write_bytes(parts_bytes)
    restored_duet = Path(folder) / "restored-duet"
    subprocess.run([*route_cmd[:-1], str(restored_duet), "--channels-from", str(duet_path)], check=True)
    assert (restored_duet / "voices.mid").read_bytes() == parts_midi
    release_path = Path(folder) / "release.mid"
    release_path.write_bytes(implicit_midi.replace(bytes.fromhex("823e00"), bytes.fromhex("823e7f")))
    incoming, outgoing = Path(folder) / "release-in", Path(folder) / "release-out"
    subprocess.run([*cmd[:2], str(release_path), str(incoming)], check=True)
    subprocess.run([*export_cmd[:2], str(incoming / "candidate.ostf"), str(outgoing),
                    "--channels-from", str(release_path)], check=True)
    assert (outgoing / "voices.mid").read_bytes() == release_path.read_bytes()
    compact_path = Path(folder) / "compact.mid"
    compact_path.write_bytes(compact)
    run_in, run_out = Path(folder) / "run-in", Path(folder) / "run-out"
    subprocess.run([*cmd[:2], str(compact_path), str(run_in), "--extend-missing-lyrics"], check=True)
    subprocess.run([*export_cmd[:2], str(run_in / "candidate.ostf"), str(run_out),
                    "--channels-from", str(compact_path), "--running-status"], check=True)
    assert (run_out / "voices.mid").read_bytes() == compact
    for directory in (run_in, run_out):
        assert json.loads((directory / "report.json").read_bytes())["omittedStatusBytes"] == 3
print("Running status: independent bytes, 3 omissions, two tracks, 7 refusals, CLI OK")
print("Release: 0-127, implicit Note On zero, split clips, CLI bytes OK")
print("Shared channel 3: independent bytes, 239/240/241 in both orders, 4 refusals + 2 CLI")
print("Split channels: 3/16 restored, swapped lyric edit, CLI, 7 stale cases rejected")
print("Clips: independent bytes, local offsets, rests, CLI, 9 report and 5 export rejections")
print("Channels: 3/16, reordered, lyric edit, explicit 1/16,", len(channel_errors), "rejections + 3 CLI")
print("Clicks: 24/12/36, edits, fixed 1/36/255, CLI,", len(invalid_clicks), "export rejections")
print("Meter round trip: 4096 events, tick 720 at 750000 us, independent bytes OK")
print("SMF export: 4096 tempos, independent bytes, long score, continuation,", len(edits), "rejections")
print(sys.version.split()[0], "24 events matched,", len(bad) + len(source), "invalid inputs rejected, CLI OK")
