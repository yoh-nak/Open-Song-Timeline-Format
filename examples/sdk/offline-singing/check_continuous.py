"""Render a five-mora example and compare checkpoint resumes with full WAVs."""
import json
from pathlib import Path
import struct
import sys
import tempfile
import wave

from negotiate import run
from ostf_sdk._singing_checkpoints import _checkpoints, _resume
from ostf_sdk._singing_transport import _wire
from reuse import previous

HERE = Path(__file__).resolve().parent
COMMAND = [sys.executable, str(HERE / "continuous.py")]


def example():
    score = json.loads((HERE / "phrase.ostf").read_bytes())
    score["song"]["title"] = "さいせいを"
    score["lyrics"]["phrases"][0]["text"] = "さいせいを"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "さいせいを", "サイセイオ",
                                     ["sa", "i", "se", "i", "o"]):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
        for track in score["tracks"]:
            for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
                if event["unitId"] == unit["id"] and event["symbol"] == "a":
                    event["symbol"] = ipa[-1]
    return score


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("invalid checkpoint accepted")


def mix(folder):
    """Both example stems share the same 48 kHz placement and tail length."""
    left, right = (previous(folder, i)[1] for i in range(2))
    assert len(left) == len(right)
    data = bytearray(len(left))
    for i in range(0, len(data), 2):
        a = struct.unpack_from("<h", left, i)[0]
        b = struct.unpack_from("<h", right, i)[0]
        struct.pack_into("<h", data, i, (a+b)//2)
    with wave.open(str(folder / "duet.wav"), "wb") as f:
        f.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        f.writeframes(data)


def verify(root):
    score = example()

    def save(label, prior=None):
        source = json.dumps(score, ensure_ascii=False, indent=2).encode()
        (root / (label + ".ostf")).write_bytes(source)
        target = root / label
        return run(source, target, COMMAND, strict=True, reuse=prior)

    original = root / "original"
    save("original")
    lead = score["tracks"][0]["clips"][0]
    lead["notes"][2]["pitch"] += 2
    for label, parent, resume in [("middle", "original", 102000), ("last", "middle", 204000)]:
        if label == "last":
            lead["notes"][4]["pitch"] -= 2
        prior = root / parent
        report, lower = save(label, prior)
        full = save("full-" + label)
        assert report["resumedAt"] == resume and report["replacedFrames"] == [resume, 252480]
        assert lower["mode"] == "reused"
        for i, r in enumerate([report, lower]):
            target = root / label / f"{i}.wav"
            assert target.read_bytes() == (root / ("full-" + label) / f"{i}.wav").read_bytes()
            assert r["renderSha256"] == full[i]["renderSha256"]
            assert r["checkpoints"] == full[i]["checkpoints"]
        _, before, _ = previous(prior, 0)
        _, after, _ = previous(root / label, 0)
        offset = 2 * (resume - 21000)
        assert before[:offset] == after[:offset] and before[offset:] != after[offset:]
        assert any(after[-960:]) and after[-2:] == b"\x00\x00"
        if label == "middle":
            # A later, unedited note inherits different phase after the pitch change.
            assert before[2*(156000-21000):2*(157000-21000)] != after[2*(156000-21000):2*(157000-21000)]
        print(label, "resume", resume, "rendered", report["contextPcm"]["frameCount"],
              "body frames; both WAVs and states identical to full render")

    for label in ("original", "middle", "last"):
        mix(root / label)

    # Both voices use this lyric unit. Replace the written vowel as well as the reading.
    score["lyrics"]["phrases"][0]["text"] = "さいせえを"
    unit = score["lyrics"]["units"][3]
    unit.update(text="え", pronunciation="エ")
    unit["phonetics"][0]["symbols"] = ["e"]
    for track in score["tracks"]:
        for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if event["unitId"] == unit["id"]:
                event["symbol"] = "e"
    reports = save("vowel", root / "last")
    controls = save("full-vowel")
    for i, report in enumerate(reports):
        assert report["resumedAt"] == 156000
        assert report["checkpoints"] == controls[i]["checkpoints"]
        assert (root / "vowel" / f"{i}.wav").read_bytes() == (root / "full-vowel" / f"{i}.wav").read_bytes()
        assert (root / "vowel" / f"{i}.wav").read_bytes() != (root / "last" / f"{i}.wav").read_bytes()
    print("vowel: both voices resumed at 156000, identical WAVs and states")
    old, _, states = previous(original, 0)
    new, _, _ = previous(root / "middle", 0)
    context, _, _ = _resume(old, new, states)
    points = next(i for i, p in enumerate(states) if p["frame"] == 102000)
    suffix = states[points:]
    reject(_checkpoints, context, [dict(suffix[0], state=states[0]["state"]), *suffix[1:]])
    reject(_checkpoints, old, states[:-1])
    reject(_checkpoints, old, [dict(states[0], frame=21001), *states[1:]])
    changed = json.loads(_wire(new))
    changed["capabilities"]["range"]["stateFormat"] = "other"
    assert _resume(old, changed, states) is None
    changed["capabilities"]["timing"]["lookaheadFrames"] = 1
    assert _resume(changed, changed, states) is None
    path = original / "0.report.json"
    saved = path.read_bytes()
    invalid = json.loads(saved)
    invalid["checkpoints"][1]["state"] = states[0]["state"]
    try:
        path.write_bytes(_wire(invalid))
        reject(previous, original, 0)
    finally:
        path.write_bytes(saved)

    with wave.open(str(root / "middle" / "0.wav"), "rb") as f:
        assert f.getnframes() == 231480 and f.getframerate() == 48000
        samples = struct.unpack("<231480h", f.readframes(231480))
        print("lead peak", max(map(abs, samples)), "frames", len(samples))
        assert 1000 < max(map(abs, samples)) < 32767


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
