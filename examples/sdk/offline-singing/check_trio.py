"""Grow a duet, reorder voices and change one engine without positional cache hits."""
from copy import deepcopy
import json
from pathlib import Path
import shutil
import struct
import sys
import tempfile
from unittest.mock import patch
import wave

from check_duet import HOLDS, POLICY, ROUTES, SOURCE
from check_mapping import COMPACT, EXTENDED, refuse
from negotiate import exchange, run
from reuse import previous, previous_by_voice


def trio():
    score = json.loads(SOURCE)
    score["song"]["title"] = "Three independent voices"
    track = deepcopy(score["tracks"][1])
    track.update(id="middle", name="middle")
    clip = track["clips"][0]
    clip.update(id="clip.middle", start=1440, duration=2400)
    clip["notes"] = [dict(id=f"mid.{i}", start=600*i, duration=600, pitch=midi)
                     for i, midi in enumerate((57, 60, 62, 64))]
    perf = clip["vocalPerformances"][0]
    perf.update(id="perf.middle", voiceId="voice.middle")
    perf["phonemeEvents"][0].update(id="a.middle", duration=2400)
    score["tracks"].append(track)
    lyrics = score["lyrics"]
    lyrics["voices"].insert(0, dict(lyrics["voices"][1], id="voice.middle", trackId="middle"))
    lyrics["alignments"].append(dict(lyrics["alignments"][1], id="link.middle", voiceId="voice.middle",
                                     noteIds=[n["id"] for n in clip["notes"]]))
    return score


def verify(root):
    def save(name, score, prior=None, routes=None):
        source = json.dumps(score, ensure_ascii=False, indent=2).encode()
        holds = HOLDS + [("voice.middle", "a.middle")]
        with patch("negotiate.exchange", wraps=exchange) as calls:
            reports = run(source, root / name, EXTENDED, routes=routes, strict=True, mix=True,
                          holds=holds, ipa_choices=POLICY, reuse=root / prior if prior else None)
        (root / name / "score.ostf").write_bytes(source)
        renders = [c.args[1]["voice"]["id"] for c in calls.call_args_list if c.args[1]["operation"] == "render"]
        modes = {r["voiceId"]: r["mode"] for r in reports}
        assert renders == [v for v in modes if modes[v] != "reused"]
        manifest = json.loads((root / name / "mix.json").read_bytes())
        assert [s["voiceId"] for s in manifest["stems"]] == list(modes)
        assert manifest["divisor"] == 3 and manifest["pcm"]["startFrame"] == 21000
        print(name, modes, "frames", manifest["pcm"]["frameCount"])
        return reports

    def compare(first, second):
        a, b = (previous_by_voice(root / name) for name in (first, second))
        assert a.keys() == b.keys()
        for voice in a:
            assert a[voice][1:] == b[voice][1:]
        assert (root / first / "mix.wav").read_bytes() == (root / second / "mix.wav").read_bytes()

    run(SOURCE, root / "duet", EXTENDED, routes=ROUTES, strict=True, holds=HOLDS, ipa_choices=POLICY)
    routes = {**ROUTES, "voice.middle": COMPACT}
    score = trio()
    added = save("added", score, "duet", routes)
    assert [r["mode"] for r in added] == ["full", "reused", "reused"]
    assert added[0]["holdExpansions"][0]["frames"] == [36000, 66000, 96000, 126000, 156000]
    save("fresh", score, routes=routes)
    compare("added", "fresh")
    with wave.open(str(root / "added/mix.wav"), "rb") as f:
        assert f.getnframes() == 135960
        audio = struct.unpack("<135960h", f.readframes(135960))
    stems = []
    for _, pcm, _ in previous_by_voice(root / "added").values():
        stems.append(struct.unpack("<135960h", pcm.ljust(2 * len(audio), b"\0")))
    assert all(sample == sum(values)//3 for sample, values in zip(audio, zip(*stems), strict=True))

    score["lyrics"]["voices"].reverse()
    score["tracks"].reverse()
    reverse = save("reverse", score, "added", dict(reversed(list(routes.items()))))
    assert all(r["mode"] == "reused" for r in reverse)
    compare("added", "reverse")
    edit = deepcopy(score)
    middle = next(t for t in edit["tracks"] if t["id"] == "middle")
    middle["clips"][0]["notes"][2]["pitch"] = 63
    partial = save("edited", edit, "added", routes)
    assert [r["mode"] for r in partial] == ["reused", "reused", "partial"]
    # The compact singer anticipates by 1440 frames, so resume one note earlier.
    assert partial[2]["voiceId"] == "voice.middle" and partial[2]["resumedAt"] == 66000
    assert partial[2]["replacedFrames"] == [96000 - 1440, 156480]
    assert partial[2]["verifiedOverlapFrames"] == 28560
    save("edited-fresh", edit, routes=routes)
    compare("edited", "edited-fresh")

    switched = {"voice.middle": COMPACT}
    changed = save("changed", score, "reverse", switched)
    assert [r["mode"] for r in changed] == ["full", "reused", "reused"]
    assert changed[0]["voiceId"] == "voice.lower" and changed[0]["outputPcm"]["frameCount"] == 135480
    save("changed-fresh", score, routes=switched)
    compare("changed", "changed-fresh")
    back = save("back", score, "changed", routes)
    assert [r["mode"] for r in back] == ["full", "reused", "reused"]
    compare("added", "back")
    reduced = run(SOURCE, root / "reduced", EXTENDED, routes=ROUTES, strict=True, holds=HOLDS,
                  ipa_choices=POLICY, reuse=root / "back", mix=True)
    assert all(r["mode"] == "reused" for r in reduced)
    with wave.open(str(root / "reduced/mix.wav"), "rb") as f:
        assert struct.unpack("<135960h", f.readframes(135960)) == tuple(
            (a+b)//2 for a, b in zip(stems[1], stems[2]))

    with tempfile.TemporaryDirectory() as folder:
        verify_invalid(root, Path(folder))


def verify_invalid(root, bad):
    for suffix in ("request.json", "report.json", "wav"):
        for i in (0, 1):
            shutil.copyfile(root / "added" / f"0.{suffix}", bad / f"{i}.{suffix}")
    refuse(previous_by_voice, bad)
    for suffix in ("request.json", "report.json", "wav"):
        shutil.copyfile(root / "duet" / f"0.{suffix}", bad / f"1.{suffix}")
    refuse(previous_by_voice, bad)
    for suffix in ("request.json", "report.json", "wav"):
        shutil.copyfile(root / "added" / f"1.{suffix}", bad / f"1.{suffix}")
    report = json.loads((bad / "1.report.json").read_bytes())
    report["voiceId"] = "voice.other"
    (bad / "1.report.json").write_text(json.dumps(report), encoding="utf8")
    refuse(previous_by_voice, bad)
    shutil.copyfile(root / "added/1.report.json", bad / "1.report.json")
    assert len(previous_by_voice(bad)) == 2
    (bad / "2.wav").write_bytes(b"")
    refuse(previous_by_voice, bad)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
