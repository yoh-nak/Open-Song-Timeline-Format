"""Measure post-s attacks and resume exactly at the vowel without replaying s."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_continuous import COMMAND
from check_join import SOURCE, SOFT, rms
from check_melisma import pitch
from check_negotiation import node
from negotiate import run
from reuse import previous


def example(ticks):
    score = json.loads(SOURCE)
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[1]["duration"] = events[2]["start"] = 1320 - ticks
    events[2]["duration"] = ticks
    return score


def verify(root):
    def save(label, score, engine, prior=None):
        data = json.dumps(score, ensure_ascii=False, indent=2).encode()
        reports = run(data, root / label, engine, routes={"voice.lower": node}, strict=True,
                      hold_end_pitch=True, voice_ends=True, mix=True, reuse=root / prior if prior else None)
        job, pcm, states = previous(root / label, 0)
        return job, struct.unpack(f"<{len(pcm)//2}h", pcm), states, reports

    for ticks in (4, 24, 120):
        score = example(ticks)
        name = f"s-{ticks}"
        (root / (name + ".ostf")).write_text(json.dumps(score, ensure_ascii=False, indent=2), encoding="utf8")
        old, a, _, _ = save(name, score, SOFT)
        job, b, states, reports = save(name+"-soft", score, SOFT + ["--soft-onset"], name)
        assert [r["mode"] for r in reports] == ["full", "reused"]
        assert job["capabilities"]["postSAttackFrames"] == 288
        assert job["capabilities"]["range"]["stateFormat"] == "formant-onset-state-le/1"
        assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "pcm"):
            assert old[key] == job[key]
        consonant, vowel = job["phonemes"][-2:]
        start = vowel["startFrame"] - job["pcm"]["startFrame"]
        length = 50 * ticks
        assert vowel["startFrame"] == consonant["endFrame"] == 78000
        assert consonant["startFrame"] == 78000 - length
        assert struct.unpack("<9dII", base64.b64decode(states[-1]["state"]))[-1] == length
        assert a[start-length:start] == b[start-length:start] and any(b[start-length:start])
        assert a[start+4800:] == b[start+4800:]
        hz = pitch(b, start+4800)
        assert abs(hz - 349.23) < .25
        left, right = (rms(x[start:start+48]) for x in (a, b))
        print(length, "consonant frames, first 1 ms RMS", round(left, 2), round(right, 2), "Hz", round(hz, 2))
        assert 0 < right < left

    # The same unit offers two vowels. Only the final timed token changes.
    score = example(4)
    score["lyrics"]["units"][1]["phonetics"].append(
        dict(alphabet="ipa", language="ja", symbols=["s", "i"]))
    causal = COMMAND + ["--soft-onset"]
    save("before", score, causal)
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]["symbol"] = "i"
    job, pcm, points, reports = save("resume", score, causal, "before")
    assert reports[0]["mode"] == "partial" and reports[0]["resumedAt"] == 78000
    assert reports[1]["mode"] == "reused"
    assert job["capabilities"]["timing"]["lookaheadFrames"] == 0
    _, fresh, full_points, _ = save("fresh", score, causal)
    assert pcm == fresh and points == full_points
    assert (root / "resume/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()

    # A 200-frame vowel limits the attack to 100 frames even after a long s.
    short = example(120)
    short["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = 4
    _, brief, _, _ = save("brief", short, SOFT + ["--soft-onset"])
    assert brief[:start] == b[:start]
    assert rms(b[start:start+48]) < rms(brief[start:start+48]) < rms(a[start:start+48])
    assert not any(brief[start+200:])

    # A gap clears the s history before the following vowel.
    gap = example(24)
    gap["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["duration"] -= 1
    _, normal, _, _ = save("gap", gap, COMMAND)
    _, smooth, checkpoints, _ = save("gap-soft", gap, causal)
    assert normal[start:] == smooth[start:]
    assert base64.b64decode(checkpoints[-1]["state"])[-4:] == bytes(4)
    print("resume at 78000 matched fresh PCM and checkpoints, gap cleared onset")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
