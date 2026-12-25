"""Independent receiver for real unequal-length singing stems, including undo."""
import json
from pathlib import Path
import struct
import sys
import wave

from check_bound_singer import cast, HOST
from check_mix_patch import receive, b64, make_stem_patch, previous
from xsampa_host import render as bounce


def render_cases(root):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    clip = score["tracks"][1]["clips"][0]
    clip["notes"][-1]["duration"] = 720
    clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = 720
    raw = json.dumps(score, ensure_ascii=False).encode()
    for name, parent in (("base", None), ("lead", "base"), ("both", "lead"), ("fresh", None)):
        opts = cast("extended", "compact-wide")
        if name != "base":
            opts["default"].append("--smooth-tail-end")
        if name in ("both", "fresh"):
            opts["routes"]["voice.lower"].append("--smooth-tail-end")
        if parent:
            opts["reuse"] = root/parent
        reports, audit = bounce(raw, root/name, start_frame=12000, voice_ends=True, **opts)
        modes = [r["mode"] for r in reports]
        assert modes == {"lead":["full","reused"], "both":["reused","full"]}.get(name, ["full","full"])
        print(name, modes, flush=True)


def mix(folder):
    with wave.open(str(folder/"mix.wav"), "rb") as wav:
        return wav.readframes(wav.getnframes())


def analyze(root):
    ends = []
    for i in range(2):
        job, old, points = previous(root/"base", i)
        new_job, new, states = previous(root/"fresh", i)
        assert previous(root/"both", i) == (new_job, new, states)
        assert previous(root/"lead", i)[1] == (old if i else new)
        assert points == states and job["pcm"] == new_job["pcm"]
        assert len(old) == len(new) and old[:-576] == new[:-576]
        from continuous import render, PROFILES
        from check_stop_ending import suffix
        answer = render(suffix(new_job, states[-1], len(states)-1),
                        new_job["capabilities"], PROFILES[("extended","compact-wide")[i]])
        assert answer["audio"] == b64(new[2*(states[-1]["frame"]-12000):])
        ends.append(12000 + len(old)//2)
        a, b = [struct.unpack("<288h", pcm[-576:]) for pcm in (old, new)]
        assert a != b and b[-1] == 0 and all(abs(y) <= abs(x) for x,y in zip(a,b))
        print(i, ends[-1], sum(x*x for x in a), sum(x*x for x in b))
    assert ends[0] - ends[1] == 12000
    assert mix(root/"both") == mix(root/"fresh")
    for start, end, fresh, changed in (("base","lead","lead",[0]), ("lead","both","fresh",[1]),
                                       ("base","both","fresh",[0,1]), ("both","base","base",[0,1])):
        before, after = [json.loads((root/f/"mix.json").read_bytes()) for f in (start,end)]
        assert before["format"] == after["format"] == "offline-mix/2"
        items, expected, ranges = [], {}, []
        for i, stem in enumerate(before["stems"]):
            voice = stem["voiceId"]
            header, payload = make_stem_patch(root/start, root/end, voice)
            items.append(dict(header=header, payload=b64(payload), pcm=b64(previous(root/start,i)[1])))
            expected[voice] = previous(root/fresh,i)[1]
            assert bool(payload) == (i in changed)
            if payload:
                left, right = header["startFrame"], header["endFrame"]
                assert ends[i]-288 <= left < right <= ends[i]
                ranges.append([left,right])
        receive(before, after, mix(root/start), items, mix(root/fresh), expected, sorted(ranges))
        print(start, end, sorted(ranges))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    render_cases(folder)
    analyze(folder)
