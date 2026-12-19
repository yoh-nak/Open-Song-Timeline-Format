"""Short plain hold between two written bends over a tempo change."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_curve_vibrato_entry import FLAGS, mixed
from check_curve_join import JOIN
from check_high_join import level
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def song(edit=False):
    data = json.loads(mixed())
    clip = data["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    for events in (clip["notes"], perf["phonemeEvents"]):
        events[-2]["duration"] = 240
        events[-1].update(start=1200, duration=1680)
    points = perf["pitchCurves"][-1]["points"]
    points[0]["at"] = 1200
    if edit:
        points[-1]["value"] -= 50
    return encode(data)


def split_hold(job, data, profile):
    split = deepcopy(job)
    for group in ("notes", "phonemes"):
        items = split[group]
        left = items[-2]
        right = dict(left, id=left["id"]+".split", startFrame=64800)
        left["endFrame"] = 64800
        if group == "notes":
            left["endTick"] = right["startTick"] = 2016
        else:
            right["resolvedNoteId"] = split["notes"][-2]["id"]
            right["note_id"] = right["resolvedNoteId"]
            left["end_tick"] = right["start_tick"] = 2016
        items.insert(-1, right)
    caps = job["capabilities"]
    result = render(split, caps, profile)
    assert base64.b64decode(result["audio"]) == data
    tail = suffix(split, result["checkpoints"][3], 3)
    assert base64.b64decode(render(tail, caps, profile)["audio"]) == data[2*(64800-21000):]


def threshold(job, profile):
    # Frame-domain renderer probes. The final 110 ms depend on the bend time.
    for ms in (140, 599, 600, 601):
        probe = deepcopy(job)
        edge = 60000+48*ms
        for key in ("notes", "phonemes"):
            probe[key][-2]["endFrame"] = probe[key][-1]["startFrame"] = edge
        probe["pitchCurves"][-1]["points"][0]["frame"] = edge
        caps = probe["capabilities"]
        raw = base64.b64decode(render(probe, caps, profile)["audio"])
        if ms == 140:
            off = render(probe, dict(caps, curveVibratoExit=False), profile)
            assert raw == base64.b64decode(off["audio"])
        elif ms == 599:
            reference = raw[:2*(60000+480*48-21000)]
            assert max(map(abs, pitch_cents(samples(raw), 15000, 79))) > 18
        else:
            assert raw[:len(reference)] == reference


def verify(root, name, cmd, output):
    policy = json.loads(POLICY)
    row = policy["choices"][0]
    row.update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    for field in ("sourceTicks", "ticks"):
        row["timing"][field][3] = 2160

    def save(label, prior=None):
        flags = FLAGS+["--curve-vibrato-entry"]
        if label != "old":
            flags += ["--curve-vibrato-exit"]
        reports = run(song(label in ("edit", "fresh")), root/label, EXTENDED+JOIN,
                      routes={"voice.lead": cmd+flags}, strict=True, mix=True, ipa_choices=encode(policy),
                      reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name, label, modes, flush=True)
        return modes

    save("old")
    assert save("new", "old") == ["full", "reused"]
    job, data, _ = previous(root/"new", 0)
    old, dry, _ = previous(root/"old", 0)
    assert job["pcm"]["startFrame"] == 21000 and len(data) == len(dry) == 135480*2
    assert data[:78000] == dry[:78000]
    for key in ("notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert job[key] == old[key]
    pair = samples(dry), samples(data)
    before, after = [pitch_cents(x, 15000, 79) for x in pair]
    print(name, max(map(abs, before)), max(map(abs, after)), after[-1], flush=True)
    assert max(map(abs, before)) < 1 and 6 < max(map(abs, after)) < 13
    assert abs(after[-1]) < 1 and max(abs(a-b) for a, b in zip(after, after[1:])) < 4
    for x in pair:
        for frame, target in ((48000, 7850), (76200, 7905), (114000, 7950)):
            peak = max(range(7700, 8101, 5), key=lambda p: level(x, frame-21000, p/100))
            assert abs(peak-target) <= 5
    compare(output/(name+".wav"), pair)
    split_hold(job, data, PROFILES[name])
    if name == "compact":
        threshold(job, PROFILES[name])
    assert save("edit", "new")[1] == "reused"
    save("fresh")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"edit/mix.wav").read_bytes() != (root/"new/mix.wav").read_bytes()


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"short.ostf").write_bytes(song())
    for name, cmd in (("compact", COMPACT), ("extended", EXTENDED)):
        with TemporaryDirectory() as temp:
            verify(Path(temp), name, cmd, output)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
