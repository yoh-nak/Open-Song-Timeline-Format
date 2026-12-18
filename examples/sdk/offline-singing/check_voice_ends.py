"""Preserve four releases while a fifth singer continues over the next beat."""
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

from check_mapping import EXTENDED, refuse
from check_origin import HELD, POLICY, ROUTING, encode, mix, quartet
from negotiate import exchange, run
from reuse import previous_by_voice, validate_bodies


def quintet(extra=960):
    score = quartet()
    score["song"]["title"] = "One more beat"
    track = deepcopy(score["tracks"][-1])
    track.update(id="late", name="late")
    clip = track["clips"][0]
    duration = 2880 + extra
    clip.update(id="clip.late", duration=duration,
                notes=[dict(id="late.0", start=0, duration=duration, pitch=57)])
    clip["vocalPerformances"] = [dict(
        id="perf.late", voiceId="voice.late", noteIds=["late.0"],
        phonemeEvents=[dict(id="a.late", noteId="late.0", unitId="unit.sa", alphabet="ipa",
                            symbol="a", start=0, duration=duration)])]
    score["tracks"].append(track)
    lyrics = score["lyrics"]
    lyrics["voices"].append(dict(lyrics["voices"][0], id="voice.late", trackId="late"))
    lyrics["alignments"].append(dict(id="link.late", voiceId="voice.late", noteIds=["late.0"],
                                     unitIds=["unit.sa"]))
    return score


def verify(root):
    four, five = encode(quartet()), encode(quintet())
    (root / "quintet.ostf").write_bytes(five)

    def save(name, source, prior=None, inspect=False, separate=True):
        return run(source, root / name, EXTENDED, routes=ROUTING, strict=True, holds=HELD,
                   ipa_choices=POLICY, start_frame=18000, mix=True, voice_ends=separate,
                   reuse=root / prior if prior else None, inspect_only=inspect)

    plan = save("dry", five, inspect=True)
    assert not (root / "dry").exists()
    assert [p["pcm"]["frameCount"] for p in plan] == [138000]*4 + [186000]
    assert [p["outputPcm"]["frameCount"] for p in plan] == [138480, 138480, 138960, 138480, 186480]
    assert all(p["mixPcm"]["frameCount"] == 186480 for p in plan)

    # The latest body and the latest tail need not belong to the same singer.
    close = save("close", encode(quintet(5)), inspect=True)
    assert close[-1]["outputPcm"]["frameCount"] == 138730
    assert close[-1]["mixPcm"]["frameCount"] == 138960
    for key in ("notes", "phonemes"):
        score = quintet()
        clip = score["tracks"][-1]["clips"][0]
        items = clip["notes"] if key == "notes" else clip["vocalPerformances"][0]["phonemeEvents"]
        items[0]["duration"] -= 240
        assert save("short", encode(score), inspect=True)[-1]["pcm"]["frameCount"] == 186000

    save("four", four, separate=False)
    with patch("negotiate.exchange", wraps=exchange) as calls:
        added = save("added", five, "four")
        removed = save("removed", four, "added")
        rendered = [c.args[1]["voice"]["id"] for c in calls.call_args_list
                    if c.args[1]["operation"] == "render"]
        assert rendered == ["voice.late"]
    assert [r["mode"] for r in added] == ["reused"]*4 + ["full"]
    assert all(r["mode"] == "reused" for r in removed)
    assert mix(root / "four") == mix(root / "removed")
    close_reports = save("overlap", encode(quintet(5)), "added")
    assert [r["mode"] for r in close_reports] == ["reused"]*4 + ["full"]
    overlap = struct.unpack("<138960h", mix(root / "overlap"))
    lower = struct.unpack("<138960h", previous_by_voice(root / "four")["voice.lower"][1])
    # The last 230 samples belong solely to the lower engine's longer release.
    assert any(overlap[138730:]) and overlap[138730:] == tuple(v//5 for v in lower[138730:])
    save("fresh", five)
    assert (root / "added/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    manifest = json.loads((root / "added/mix.json").read_bytes())
    assert manifest["format"] == "offline-mix/2" and manifest["bodyFrameCount"] == 186000
    assert manifest["pcm"] == plan[0]["mixPcm"] and manifest["divisor"] == 5
    assert json.loads((root / "four/mix.json").read_bytes())["format"] == "offline-mix/1"
    stems = previous_by_voice(root / "added")
    original = previous_by_voice(root / "four")
    fresh = previous_by_voice(root / "fresh")
    streams = []
    for p, stem in zip(plan, manifest["stems"], strict=True):
        voice = stem["voiceId"]
        job, pcm, points = stems[voice]
        assert job["pcm"] == p["pcm"] and stem["bodyFrameCount"] == p["pcm"]["frameCount"]
        assert len(pcm) == 2 * stem["frameCount"] == 2 * p["outputPcm"]["frameCount"]
        assert (pcm, points) == fresh[voice][1:]
        if voice in original:
            assert (pcm, points) == original[voice][1:]
        assert any(pcm[2*stem["bodyFrameCount"]:])
        streams.append(struct.unpack("<186480h", pcm.ljust(2*186480, b"\0")))
    audio = struct.unpack("<186480h", mix(root / "added"))
    assert all(v == sum(row)//5 for v, row in zip(audio, zip(*streams), strict=True))
    assert any(audio[186000:])
    jobs = [s[0] for s in stems.values()]
    refuse(validate_bodies, jobs, False)
    for field in ("frameCount", "startFrame"):
        invalid = deepcopy(jobs)
        invalid[-1]["pcm"][field] += 1
        refuse(validate_bodies, invalid, True)
    print("five tails present, 186480 mix frames verified, only rendered", rendered)
    print("song end including release", 18000 + len(audio), "last 480 peak", max(map(abs, audio[-480:])))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
