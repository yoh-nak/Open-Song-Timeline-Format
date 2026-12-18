"""Check the same vowel across three note gates, including a tempo boundary."""
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

from check_continuous import mix
from check_mapping import EXTENDED, refuse
from negotiate import run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _choices
from reuse import previous

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "melisma.ostf").read_bytes()
POLICY = (HERE / "melisma.json").read_bytes()


def pitch(samples, start, frames=4800):
    """Minimize period error over a window (default 100 ms), then interpolate."""
    def error(lag):
        return sum((samples[i] - samples[i+lag])**2 for i in range(start, start+frames))
    values = {lag: error(lag) for lag in range(95, 191)}
    best = min(values, key=values.get)
    assert 95 < best < 190 and values[best] > 0
    a, b, c = (values[i] for i in (best-1, best, best+1))
    return 48000 / (best + .5*(a-c)/(a-2*b+c))


def verify(root):
    def save(label, score, policy=POLICY, prior=None):
        data = json.dumps(score, ensure_ascii=False).encode() if isinstance(score, dict) else score
        dest = root / label
        reports = run(data, dest, EXTENDED, strict=True, ipa_choices=policy, reuse=prior)
        mix(dest)
        return reports

    reports = save("melody", SOURCE)
    lead, pcm, states = previous(root / "melody", 0)
    original = json.loads(json.dumps(_requests(SOURCE)[0]))
    for key in ("pcm", "sourceSha256", "notes", "units", "pitchCurves", "alignments"):
        assert lead[key] == original[key]
    events = lead["phonemes"]
    assert [p["symbol"] for p in events] == ["s", "a", "a", "a"]
    assert [p["resolvedNoteId"] for p in events] == ["lead.0", "lead.0", "lead.1", "lead.2"]
    assert [p["frame"] for p in states] == [21000, 24000, 60000, 108000]
    assert events[0]["clip_offset_tick"] == -120 and events[0]["endFrame"] == 24000
    assert reports[0]["timingChanges"][0]["frames"] == [21000, 24000, 60000, 108000, 156000]
    assert len(pcm) == 2 * 135480 and any(pcm[:6000])
    samples = struct.unpack("<135480h", pcm)
    for start, midi, cents in [(24000, 62, 0), (60000, 65, 50), (108000, 69, -25)]:
        hz = pitch(samples, start - 21000 + 9000)
        expected = 440 * 2 ** ((midi - 69 + cents/100) / 12)
        print("frame", start, "measured Hz", round(hz, 2), "expected", round(expected, 2))
        assert abs(hz - expected) < .25

    # A single sustained note is an independent reference for the two joins.
    flat = json.loads(SOURCE)
    clip = flat["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    del perf["pitchCurves"]
    for note in clip["notes"]:
        note["pitch"] = 62
    save("flat", flat)
    clip["notes"] = [dict(clip["notes"][0], duration=2880)]
    perf["noteIds"] = ["lead.0"]
    perf["phonemeEvents"] = [perf["phonemeEvents"][0], dict(perf["phonemeEvents"][1], duration=2880)]
    flat["lyrics"]["alignments"][0]["noteIds"] = ["lead.0"]
    save("held", flat, None)
    assert (root / "flat/0.wav").read_bytes() == (root / "held/0.wav").read_bytes()

    edited = json.loads(SOURCE)
    edited["tracks"][0]["clips"][0]["notes"][1]["pitch"] += 2
    changed = save("edited", edited, prior=root / "melody")
    control = save("full", edited)
    assert [r["mode"] for r in changed] == ["partial", "reused"]
    assert changed[0]["replacedFrames"] == [58560, 156480]
    assert changed[0]["checkpoints"] == control[0]["checkpoints"]
    for i in range(2):
        assert (root / "edited" / f"{i}.wav").read_bytes() == (root / "full" / f"{i}.wav").read_bytes()
    assert previous(root / "edited", 0)[1] != pcm
    alt = json.loads(POLICY)
    alt["choices"][0]["symbols"] = ["s", "ɑ"]
    save("alternate", SOURCE, json.dumps(alt).encode(), root / "melody")
    alt_job, alt_audio, _ = previous(root / "alternate", 0)
    assert [p["symbol"] for p in alt_job["phonemes"]] == ["s", "ɑ", "ɑ", "ɑ"]
    assert alt_audio[:6000] == pcm[:6000] and alt_audio[6000:] != pcm[6000:]
    print("held reference, alternate vowel, incremental edit and lower reuse passed")

    with patch("negotiate.exchange") as engine:
        for field, bad in (("noteIds", ["lead.0", "lead.0", "lower.a", "lead.2"]),
                           ("noteIds", ["lead.0", "lead.0", "lead.2", "lead.1"]),
                           ("noteIds", ["lead.0", "lead.0", "lead.0", "lead.2"]),
                           ("ticks", [840, 960, 1919, 2880, 3840]),
                           ("symbolIndices", [0, 1, 0, 1]), ("symbolIndices", [0, 0, 1, 1]),
                           ("symbolIndices", [0, True, 1, 1]), ("symbolIndices", [0, 2, 2, 2])):
            invalid = json.loads(POLICY)
            invalid["choices"][0]["timing"][field] = bad
            refuse(run, SOURCE, root / "invalid", EXTENDED, ipa_choices=json.dumps(invalid).encode())
        refuse(run, SOURCE, root / "invalid", EXTENDED,
               ipa_choices=POLICY.replace(b"ipa-choice/3", b"ipa-choice/2"))
        engine.assert_not_called()
    requests = _requests(SOURCE)
    for case in ("gap", "owner", "alignment"):
        bad = deepcopy(requests)
        if case == "gap":
            bad[0]["notes"][1]["startTick"] += 1
        elif case == "owner":
            bad[0]["phonemes"][1]["note_id"] = None
        else:
            bad[0]["alignments"].append(bad[0]["alignments"][0])
        refuse(_choices, bad, POLICY)
    print("invalid owners, gap, alignment, boundary and token controls refused")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
