"""Move the lower /zik/ earlier and later without shifting the final note end."""
import json
from pathlib import Path
import sys

from duet_vibrato import RATE, encode, generate, overlaps, previous, score, verify


def staggered():
    data = json.loads(score())
    clip = data["tracks"][1]["clips"][0]
    notes = clip["notes"]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    for n, i, delay, release in ((17, 29, 16, -16), (35, 60, -16, 32)):
        notes[n-1]["duration"] += delay
        notes[n]["start"] += delay
        notes[n]["duration"] -= delay
        phones[i-2]["duration"] += delay
        phones[i-1]["start"] += delay
        phones[i]["start"] += delay
        phones[i]["duration"] += release-delay
        phones[i+1]["start"] += release
        phones[i+1]["duration"] -= release
    return encode(data)


def check(root):
    # No shared cycle, an exact threshold and two vowels inside a longer one.
    minimum = RATE*530//1000
    first = {(0, 3*RATE): "lead"}
    second = {(0, minimum-1): "short", (RATE, RATE+minimum): "one",
              (2*RATE, 3*RATE): "two", (3*RATE, 4*RATE): "later"}
    assert list(overlaps(first, second)) == [
        ((RATE, RATE+minimum), "lead", "one"), ((2*RATE, 3*RATE), "lead", "two")]
    assert not list(overlaps({(0, RATE): "a"}, {(RATE, 2*RATE): "b"}))
    verify(root, source=staggered(), expected=((197400, 228600), (429600, 462000)))
    for tag in ("", "-swap"):
        for folder in ("new", "chosen", "partial", "fresh"):
            job, pcm, states = previous(root/(folder+tag), 1)
            assert [states[i]["frame"] for i in (28, 29, 30, 59, 60, 61)] == [
                193800, 197400, 228600, 428400, 429000, 463200]
            assert [n["startFrame"] for n in (job["notes"][17], job["notes"][35])] == [197400, 429000]
            assert job["pcm"]["startFrame"] == 21600 and len(pcm) == 888960
    for row in json.loads((root/"measurements.json").read_bytes()):
        before, after = row["correlation"]
        assert before > .65 and abs(after) < .5


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, staggered())
    check(root)
