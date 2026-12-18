"""Compare automatic and pinned WAV origins when an earlier fourth voice enters."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch
import wave

from check_duet import HOLDS, POLICY, ROUTES
from check_mapping import COMPACT, EXTENDED, refuse
from check_trio import trio
from negotiate import exchange, run
from reuse import previous_by_voice

ROUTING = {**ROUTES, "voice.middle": COMPACT}
HELD = HOLDS + [("voice.middle", "a.middle")]


def quartet():
    score = trio()
    score["song"]["title"] = "An earlier consonant"
    track = deepcopy(score["tracks"][0])
    track.update(id="early", name="early")
    clip = track["clips"][0]
    clip.update(id="clip.early", notes=[dict(id="early.0", start=0, duration=2880, pitch=53)])
    clip["vocalPerformances"] = [dict(
        id="perf.early", voiceId="voice.early", noteIds=["early.0"],
        phonemeEvents=[dict(id=event, noteId="early.0", unitId="unit.sa", alphabet="ipa",
                            symbol=symbol, start=start, duration=duration)
                       for event, symbol, start, duration in
                       [("s.early", "s", -240, 240), ("a.early", "a", 0, 2880)]])]
    score["tracks"].append(track)
    lyrics = score["lyrics"]
    lyrics["voices"].append(dict(lyrics["voices"][0], id="voice.early", trackId="early"))
    lyrics["alignments"].append(dict(id="link.early", voiceId="voice.early", noteIds=["early.0"],
                                     unitIds=["unit.sa"]))
    return score


def encode(score):
    return json.dumps(score, ensure_ascii=False, indent=2).encode()


def mix(folder):
    with wave.open(str(folder / "mix.wav"), "rb") as f:
        return f.readframes(f.getnframes())


def verify(root):
    three, four = encode(trio()), encode(quartet())
    (root / "trio.ostf").write_bytes(three)
    (root / "quartet.ostf").write_bytes(four)

    def save(name, source, origin=None, prior=None, inspect=False):
        return run(source, root / name, EXTENDED, routes=ROUTING, strict=True, holds=HELD,
                   ipa_choices=POLICY, mix=True, start_frame=origin, inspect_only=inspect,
                   reuse=root / prior if prior else None)

    with patch("negotiate.exchange") as contact:
        for value in (-1, True, 0.5, "0", 18001, 21000):
            refuse(save, "invalid", four, value)
        late = quartet()
        for track in late["tracks"]:
            track["clips"][0]["start"] += 32000
        late["timeline"]["duration"] += 32000
        try:
            save("invalid", encode(late), 0)
        except ValueError as exc:
            assert "30 second preview limit" in str(exc)
        else:
            raise AssertionError("overlong pre-roll accepted")
        contact.assert_not_called()
    assert not (root / "invalid").exists()
    plan = save("inspect", four, 0, inspect=True)
    assert not (root / "inspect").exists()
    assert all(p["pcm"]["startFrame"] == 0 and p["pcm"]["frameCount"] == 156000
               and p["mixPcm"]["frameCount"] == 156960 for p in plan)

    assert [p["outputPcm"]["frameCount"] for p in plan] == [156480, 156480, 156960, 156480]
    pinned = save("inspect", four, 18000, inspect=True)
    auto = save("auto", three)
    assert all(r["pcm"]["startFrame"] == 21000 for r in auto)
    moved = save("moved", four, prior="auto")
    assert all(r["mode"] == "full" and r["pcm"]["startFrame"] == 18000 for r in moved)
    back = save("back", three, prior="moved")
    assert all(r["mode"] == "full" for r in back)
    assert mix(root / "auto") == mix(root / "back")

    save("fixed", three, 18000)
    with patch("negotiate.exchange", wraps=exchange) as calls:
        added = save("added", four, 18000, "fixed")
        removed = save("removed", three, 18000, "added")
        rendered = [c.args[1]["voice"]["id"] for c in calls.call_args_list
                    if c.args[1]["operation"] == "render"]
        assert rendered == ["voice.early"]
    for expected, report in zip(pinned, added, strict=True):
        assert expected["pcm"] == report["pcm"] and expected["outputPcm"] == report["outputPcm"]
    assert [r["mode"] for r in added] == ["reused"]*3 + ["full"]
    assert all(r["mode"] == "reused" for r in removed)
    assert mix(root / "fixed") == mix(root / "removed") == bytes(6000) + mix(root / "auto")
    assert mix(root / "added") == mix(root / "moved")
    assert len(mix(root / "added")) == 2 * 138960 and any(mix(root / "added")[:6000])

    original = previous_by_voice(root / "auto")
    fixed = previous_by_voice(root / "fixed")
    moved = previous_by_voice(root / "moved")
    added = previous_by_voice(root / "added")
    for voice, (job, pcm, points) in original.items():
        assert fixed[voice][1] == bytes(6000) + pcm and fixed[voice][2] == points
        assert fixed[voice][1:] == moved[voice][1:] == added[voice][1:]
        for key in ("notes", "pitchCurves", "phonemes"):
            assert job[key] == fixed[voice][0][key]
    assert moved["voice.early"][1:] == added["voice.early"][1:]
    onset = added["voice.early"][0]["phonemes"][0]
    assert (onset["startFrame"], onset["endFrame"]) == (18000, 24000)
    print("Automatic origin 21000 -> 18000 -> 21000. Pinned origin 18000, renders", rendered)
    print("Verified 3000 leading frames, identical stems, checkpoints and 138960-frame mix.")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
