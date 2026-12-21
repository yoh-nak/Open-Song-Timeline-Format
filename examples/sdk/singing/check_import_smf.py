"""Run from the repository root with sdk/python/src on PYTHONPATH."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from ostf_sdk import read_core_lyric_window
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
       source.replace(b"\x82\x3c", b"\x82\x3d"), source.replace(b"\x82\x3c", b"\x92\x3c"),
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
assert len(convert(fixture(part, initial + step * 4095 + bytes.fromhex("01 ff2f00")))[1]["tempoMap"]) == 4096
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

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "song.mid"
    output = Path(folder) / "result"
    cmd = [sys.executable, str(Path(__file__).with_name("import_smf.py")), str(path), str(output)]
    path.write_bytes(extended)
    assert subprocess.run(cmd, capture_output=True).returncode == 2 and not output.exists()
    path.write_bytes(mapped)
    mapped_output = Path(folder) / "mapped"
    subprocess.run([*cmd[:-1], str(mapped_output)], check=True)
    assert (mapped_output / "candidate.ostf").read_bytes() == result
    assert json.loads((mapped_output / "report.json").read_bytes()) == timing
    path.write_bytes(source)
    subprocess.run(cmd, check=True)
    assert subprocess.run(cmd, capture_output=True).returncode == 2
    assert (output / "source.mid").read_bytes() == source
    assert (output / "candidate.ostf").read_bytes() == candidate
    saved = json.loads((output / "report.json").read_bytes())
    assert saved["sourceSha256"] == hashlib.sha256(source).hexdigest()
    assert saved["candidateSha256"] == hashlib.sha256(candidate).hexdigest()
print(sys.version.split()[0], "24 events matched,", len(bad) + len(source), "invalid inputs rejected, CLI OK")
