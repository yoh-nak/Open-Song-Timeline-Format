"""Keep a marked syllable audible when a singer maps Spanish i and Mandarin y to i."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_mapping import SCORE
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import COMPACT, render
from mixed_entries import FULL, SMALL, entries, mapping
from negotiate import run
from ostf_sdk._offline_singing import _requests
from reuse import previous

SUPPORT = ["--close-support", "--close-join"]


def phrase(jump=0):
    song = json.loads(SCORE)
    clip = song["tracks"][0]["clips"][0]
    for i, (midi, start, end) in enumerate(((77, 0, 200), (81, -200+jump, -100)), 2):
        note = clip["notes"][i]
        note["pitch"] = midi
        at = note["start"]
        clip["vocalPerformances"][0]["pitchCurves"].append(dict(
            id=f"bend.{i}", targetNoteId=note["id"], unit="cents", interpolation="linear",
            points=[dict(at=at, value=start), dict(at=at+note["duration"], value=end)]))
    return encode(song)


def save(data, root, label, join=False, prior=None):
    lead = _requests(data)[0]
    cmd = SMALL+SUPPORT+(["--curve-join"] if join else [])
    ids = entries(lead, *mapping(cmd))
    assert ids == ["a.lead.3"]
    cmd += ["--reattack="+ids[0]]
    caps, policy = mapping(cmd)
    assert entries(lead, caps, policy) == caps["reattackEvents"]
    return run(data, root / label, FULL+SUPPORT, routes={"voice.lead": cmd}, strict=True,
               mix=True, ipa_map=policy, reuse=root / prior if prior else None)


def levels(job, raw):
    x = samples(raw)
    edge = job["phonemes"][5]["startFrame"]-job["pcm"]["startFrame"]
    return [level(x, edge+t*48, 79) for t in (-48, -24, 0, 32, 48)]


def verify(root):
    source = phrase()
    (root / "mixed-bends.ostf").write_bytes(source)
    full = FULL+SUPPORT
    run(source, root / "native", full, strict=True, mix=True)
    old = save(source, root, "before", prior="native")
    new = save(source, root, "after", True, "before")
    for reports in (old, new):
        assert [r["mode"] for r in reports] == ["full", "reused"]
        changes = [(d["language"], d["source"], d["requested"]) for d in reports[0]["ipaDecisions"]
                   if d["action"] == "approximation"]
        assert changes == [("ja", "ɯ", "u"), ("en", "ɑ", "a"), ("zh", "y", "i"), ("fr", "ɛ", "e")]
    assert old[0]["ipaDecisions"] == new[0]["ipaDecisions"]
    original, native, _ = previous(root / "native", 0)
    before, raw, _ = previous(root / "before", 0)
    job, pcm, states = previous(root / "after", 0)
    for field in ("sourceSha256", "units", "notes", "pitchCurves", "tempos", "pcm"):
        assert original[field] == before[field] == job[field]
    for src, mapped in zip(original["phonemes"], job["phonemes"], strict=True):
        assert dict(src, symbol=mapped["symbol"]) == mapped
    assert job["phonemes"] == before["phonemes"]
    assert previous(root / "native", 1)[1] == previous(root / "after", 1)[1]
    compare(root / "compact-ab.wav", (samples(raw), samples(pcm)))
    compare(root / "switch-ab.wav", (samples(native), samples(pcm)))
    a, b = levels(before, raw), levels(job, pcm)
    dips = [(row[0]+row[-1])/2-row[2] for row in (a, b)]
    print("marked dip dB", dips, flush=True)
    assert dips[0] > 20 and 5 < dips[1] < 12
    origin = job["pcm"]["startFrame"]
    edge = 156000-origin
    assert pcm[:2*(edge-1440)] == raw[:2*(edge-1440)]
    # A matching pitch alone must not connect two distinct lyric units.
    for caps in (before["capabilities"], job["capabilities"]):
        result = render(job, dict(caps, reattackEvents=[]), COMPACT)
        if caps is before["capabilities"]:
            unmarked = result["audio"]
        else:
            assert result["audio"] == unmarked
    for i in (4, 5, 6):
        start = states[i]["frame"]
        offset = start-origin
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        reply = render(part, job["capabilities"], COMPACT)
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[i:]
    changed = phrase(jump=1)
    modes = save(changed, root, "partial", True, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save(changed, root, "fresh", True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    edited, changed_pcm, _ = previous(root / "fresh", 0)
    control = render(edited, before["capabilities"], COMPACT)
    assert base64.b64decode(control["audio"]) == changed_pcm
    restored = run(source, root / "restored", full, strict=True, mix=True, reuse=root / "after")
    assert [r["mode"] for r in restored] == ["full", "reused"]
    assert (root / "native/mix.wav").read_bytes() == (root / "restored/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(dict(beforeDb=a, afterDb=b, dipsDb=dips)))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
