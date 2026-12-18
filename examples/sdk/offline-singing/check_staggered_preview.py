"""Render staggered Japanese and Spanish syllables over two internal rests."""
import json
from pathlib import Path
import sys

from check_long_breath import db
from check_palatal_flow import compare
from check_vowel_preview import TRIAL, encode, sing, unison
from duet_preview import protect_rests, read_stem, save
from reuse import previous


def song(edited, vowel="i"):
    data = json.loads(unison(vowel))
    clip = data["tracks"][1]["clips"][0]
    notes = clip["notes"]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    # Move the lower voice's first /to/ later, keeping its original end.
    notes[4]["start"] += 48
    notes[4]["duration"] -= 48
    phones[4]["duration"] += 48
    phones[5]["start"] += 48
    phones[6]["start"] += 48
    phones[6]["duration"] -= 48
    # Release /i/ before the lead, then advance the following /t/.
    notes[11]["duration"] -= 48
    phones[18]["duration"] -= 48
    phones[19]["start"] -= 48
    phones[19]["duration"] += 48
    # Keep the bend on the delayed note and let the parts diverge gently.
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    curves[0]["points"][0]["at"] = notes[4]["start"]
    curves[0]["points"][1]["value"] = 12
    curves.append(dict(id="lower.fall", targetNoteId=notes[11]["id"], unit="cents",
                       interpolation="linear", points=[dict(at=3600, value=0),
                                                      dict(at=4032, value=-18)]))
    if edited:
        # Keep the vowel clock and start the Spanish tap earlier.
        phones[24]["duration"] -= 48
        phones[25]["start"] -= 48
        phones[25]["duration"] += 48
    return encode(data)


def prepare(root):
    for label, edited, prior in (("before", False, None), ("timing", True, root / "before"),
                                 ("full", True, None), ("vowel", True, root / "full"),
                                 ("fresh", True, None)):
        data = song(edited, "a" if label in ("vowel", "fresh") else "i")
        (root / f"{label}.ostf").write_bytes(data)
        reports = sing(data, root / label, "extended", True, prior, trial=TRIAL)
        print(label, [r["mode"] for r in reports], flush=True)


def controls():
    def events(*edges):
        return dict(pcm=dict(startFrame=100), phonemes=[
            dict(startFrame=a+100, endFrame=b+100) for a, b in edges])

    mask = bytearray([1])*40000
    assert not protect_rests(events((6000, 9000), (0, 8500), (9000, 15000)), mask)
    assert all(mask)
    # 5 ms, 30 ms and 200 ms gaps. The last short phrase must not erase
    # the end of its neighbour, even if a long release would reach back.
    job = events((0, 9600), (9840, 19200), (20640, 21600), (31200, 40000))
    assert protect_rests(job, mask) == [7680, 16320, 20640]
    assert all(mask[:7680]) and not any(mask[7680:9600])
    assert all(mask[9600:16320]) and not any(mask[16320:19200])
    assert all(mask[19200:20640]) and not any(mask[20640:21600])
    assert all(mask[21600:])


def verify(root):
    controls()
    for label, fresh, modes in (("timing", "full", ["reused", "full"]),
                                ("vowel", "fresh", ["partial", "partial"])):
        for i in (0, 1):
            report = json.loads((root / label / f"{i}.report.json").read_bytes())
            assert report["mode"] == modes[i]
            if label == "vowel":
                assert report["resumedAt"] == 124800 and report["verifiedOverlapFrames"] == 4800
            assert previous(root / label, i) == previous(root / fresh, i)
        assert (root / label / "mix.wav").read_bytes() == (root / fresh / "mix.wav").read_bytes()
        assert save(root / label, phrase_ends=True) == save(root / fresh, phrase_ends=True)
    folder = root / "full"
    dry = read_stem(folder / "mix.wav")
    old = save(folder, vowels_only=True)
    new = read_stem(folder / "phrases.wav")
    assert len(dry) == len(new) == 209280 and new != dry
    for i in (0, 1):
        job = previous(folder, i)[0]
        assert job["pcm"]["startFrame"] == 24000
        phones = job["phonemes"]
        assert [phones[j]["startFrame"] for j in (5, 19, 25)] == (
            [45600, 143520, 166200] if i == 0 else [46800, 142080, 164400])
        for p in phones:
            if p["symbol"] not in ("a", "i", "ɯ", "e", "o"):
                a, b = p["startFrame"]-24000, p["endFrame"]-24000
                assert dry[a:b] == new[a:b]
    rows = []
    for end, following in ((67200, 71520), (137760, 143520)):
        a, b = end-24000-5760, following-24000
        assert new[a:b] == dry[a:b]
        offsets = [db(old, k, 960)-db(dry, k, 960) for k in range(a, a+5760, 960)]
        assert max(map(abs, offsets)) > 1
        rows.append(dict(endFrame=end, priorDeltaDb=offsets))
    assert new[-11040:] == dry[-11040:]
    compare(root / "comparison.wav", (old, new))
    (root / "releases.json").write_bytes(encode(rows))
    print(rows)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    verify(root)
