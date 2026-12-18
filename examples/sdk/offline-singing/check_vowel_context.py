"""Compare frozen vowel probes with a real pa → pu edit in both vocal parts."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from blind_phrase import encode, song, take
from check_air_handoff import measure, sweep, TRIAL
from check_brief_entry import sing
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from reuse import previous


def score(vowel):
    data = json.loads(song())
    lyrics = data["lyrics"]
    phrase = lyrics["phrases"][0]
    phrase["text"] = phrase["text"].replace("para", f"«P{vowel}ra»,")
    data["song"]["title"] = phrase["text"]
    unit = lyrics["units"][14]
    unit.update(text="P"+vowel, pronunciation="p"+vowel)
    unit["phonetics"][0]["symbols"] = ["p", vowel]
    for track in data["tracks"]:
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        assert phones[24]["unitId"] == unit["id"]
        phones[24]["symbol"] = vowel
    data["tracks"][0]["clips"][0]["notes"][14]["pitch"] = 69
    return encode(data)


def prepare(root):
    for vowel in "au":
        (root / f"p{vowel}.ostf").write_bytes(score(vowel))
    for name in ("extended", "compact"):
        prior = root / (name+"-pa")
        sing(score("a"), prior, name, True, trial=TRIAL)
        reports = sing(score("u"), root / (name+"-edit"), name, True, prior, trial=TRIAL)
        print(name, [(r["mode"], r.get("resumedAt"), r.get("verifiedOverlapFrames")) for r in reports],
              flush=True)
        sing(score("u"), root / (name+"-pu"), name, True, trial=TRIAL)
    listen(root)


def listen(root):
    # Both takes are fresh renders, never the intentionally stale state.
    for name in ("extended", "compact"):
        for part in ("lead", "duet"):
            takes = [take(root / f"{name}-p{v}", part) for v in "au"]
            compare(root / f"{name}-{part}-pa-pu.wav", takes)


def frozen(job, state, profile):
    # Intentional negative control: this checkpoint did not see the new vowel.
    part = suffix(job, state, 24)
    part.update(phonemes=part["phonemes"][:1], pcm=dict(part["pcm"], frameCount=5400))
    answer = render(part, job["capabilities"], PROFILES[profile])
    return measure(samples(base64.b64decode(answer["audio"])), 0)["dip"]


def verify(root):
    results = {}
    for vowel in "au":
        assert (root / f"p{vowel}.ostf").read_bytes() == score(vowel)
    for singer in ("extended", "compact"):
        edit = root / (singer+"-edit")
        full = root / (singer+"-pu")
        assert (edit / "mix.wav").read_bytes() == (full / "mix.wav").read_bytes()
        for i in (0, 1):
            name = "compact-wide" if i else singer
            job, pcm, states = previous(full, i)
            old, raw, prior = previous(root / (singer+"-pa"), i)
            assert (job, pcm, states) == previous(edit, i)
            report = json.loads((edit / f"{i}.report.json").read_bytes())
            assert report["mode"] == "partial"
            assert report["resumedAt"] == 124800 and report["verifiedOverlapFrames"] == 4800
            assert job["notes"] == old["notes"] and job["tempos"] == old["tempos"]
            assert job["pcm"] == old["pcm"] and job["pitchCurves"] == old["pitchCurves"]
            p, u = job["phonemes"][23:25]
            assert p["symbol"] == "p" and u["symbol"] == "u"
            assert old["phonemes"][24]["symbol"] == "a"
            assert p["startFrame"] == 157920 and p["endFrame"] == u["startFrame"] == 160800
            assert states[23] == prior[23] and states[24] != prior[24]
            origin = job["pcm"]["startFrame"]
            x,y = samples(raw), samples(pcm)
            changed = origin+next(k for k,(a,b) in enumerate(zip(x,y)) if a!=b)
            assert 159648 <= changed < 160800
            assert report["resumedAt"]+report["verifiedOverlapFrames"] <= changed
            if i and singer == "compact":
                assert previous(full, i) == previous(root / "extended-pu", i)
                continue
            # A valid restart may use either the common stop checkpoint or
            # the new vowel checkpoint, never the old vowel state.
            for k, state in ((23, prior[23]), (24, states[24])):
                reply = render(suffix(job, state, k), job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*(state["frame"]-origin):]
                assert reply["checkpoints"] == states[k:]
            actual = measure(y, 160800-origin)
            assert actual["dip"] == 0
            probes = sweep(job, states, name, include_stop=True)
            note = next(n for n in job["notes"] if n["id"] == u["resolvedNoteId"])
            if not i:
                matched = next(r for r in probes if r["midi"] == note["midi"] and r["symbol"] == "u")
                assert matched["after"] == actual
            results[name] = dict(firstChange=changed, actual=actual, staleDip=frozen(job, prior[24], name),
                                 midi=note["midi"], probes=probes)
            print(name, changed, actual["dip"], flush=True)
    # Reproduce the earlier F4 /pa/ checkpoint probe against the A4 /pu/ onset.
    job, _, points = previous(root / "extended-pa", 0)
    part = deepcopy(suffix(job, points[23], 23))
    part["notes"][14]["midi"] = 65
    part["phonemes"] = part["phonemes"][:2]
    part["pcm"]["frameCount"] = 8280
    stale = render(part, job["capabilities"], PROFILES["extended"])["checkpoints"][1]
    edited = previous(root / "extended-pu", 0)[0]
    dip = frozen(edited, stale, "extended")
    assert 4.44 < dip < 4.46
    results["extended"]["staleF4Dip"] = dip
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(parents=True, exist_ok=False)
        prepare(dest)
        verify(dest)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder))
            verify(Path(folder))
