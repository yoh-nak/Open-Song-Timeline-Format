"""Two voices divide one sustained lyric into different note counts."""
from copy import deepcopy
import json
from pathlib import Path
import sys

import check_phrase_unison as phrase
from check_moon import encode
from check_vibrato_level import pitch_cents
from unison_balance import _sustains


def song(edit=False):
    data = json.loads(phrase.song())
    for voice, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        for i, count in ((14, 2+voice), (1, 3-voice)):
            note = clip["notes"][i]
            vowel = next(p for p in reversed(phones) if p["noteId"] == note["id"])
            link = next(a for a in data["lyrics"]["alignments"] if a["noteIds"] == [note["id"]])
            length = note["duration"] // count
            notes, events = [], []
            for k in range(count):
                suffix = f".hold{k}" if k else ""
                part = dict(note, id=note["id"]+suffix, start=note["start"]+k*length, duration=length)
                if edit and voice and i == 14 and k == count-1:
                    part["pitch"] -= 3
                notes.append(part)
                events.append(dict(vowel, id=vowel["id"]+suffix, noteId=part["id"],
                                   start=part["start"], duration=min(length, vowel["duration"]-k*length)))
            link["noteIds"] = [n["id"] for n in notes]
            clip["notes"][i:i+1] = notes
            pos = phones.index(vowel)
            phones[pos:pos+1] = events
    return encode(data)


def check_regions(regions, jobs, stems, edited):
    for row in regions:
        groups = row["eventGroups"]
        assert row["eventIds"] == [group[0] for group in groups]
        assert list(map(len, groups)) == ([3, 2] if row["symbol"] == "i" else [2, 3])
        for job, stem, group in zip(jobs, stems, groups):
            events = [p for p in job["phonemes"] if p["id"] in group]
            assert [p["id"] for p in events] == group
            assert all(p["endFrame"]-p["startFrame"] < 48000 for p in events)
            for event in events[1:]:
                # Center 25 period estimates at 10 ms steps on each internal boundary.
                center = event["startFrame"]-job["pcm"]["startFrame"]
                cents = pitch_cents(stem, center-48*620, row["midi"])
                step = max(abs(a-b) for a, b in zip(cents, cents[1:]))
                assert 18 < max(map(abs, cents)) < 25 and step < 9
                print(event["startFrame"], round(max(map(abs, cents)), 2), round(step, 2))
    if edited:
        return
    for case in ("unit", "link", "gap", "reattack", "pitch", "unsupported"):
        other = deepcopy(jobs[1])
        event = other["phonemes"][4]
        assert event["id"] == regions[0]["eventGroups"][1][1]
        if case == "unit":
            event["unit_id"] = "another"
        elif case == "link":
            other["alignments"][1]["note_ids"].pop()
        elif case == "gap":
            event["startFrame"] += 1
        elif case == "reattack":
            other["capabilities"]["reattackEvents"] = [event["id"]]
        elif case == "pitch":
            next(n for n in other["notes"] if n["id"] == event["resolvedNoteId"])["midi"] += 1
        else:
            other["capabilities"]["supportedIPA"].remove("i")
        assert list(_sustains(jobs[0]).keys() & _sustains(other).keys()) == [(218400, 288600, "o", 65)]


def verify(root):
    phrase.verify(root, song, check_regions)


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    phrase.prepare(destination, song, ["--vibrato-join"])
    verify(destination)
