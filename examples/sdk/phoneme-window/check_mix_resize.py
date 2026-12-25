"""Change the last note across the other voice's end, then undo."""
import json
from pathlib import Path
import subprocess
import sys

from check_mix_tails import HOST, cast, bounce, previous, mix, b64, make_stem_patch
from check_mix_patch import digest


def render_cases(root):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    clip = score["tracks"][1]["clips"][0]
    for ticks in (720, 840, 1080):
        clip["notes"][-1]["duration"] = ticks
        clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = ticks
        opts = cast("extended", "compact-wide")
        opts["routes"]["voice.lower"].append("--smooth-tail-end")
        bounce(json.dumps(score, ensure_ascii=False).encode(), root/str(ticks),
               start_frame=12000, voice_ends=True, **opts)
        print(ticks, flush=True)


def analyze(root, pairs=((720,840), (840,1080), (1080,840), (840,720))):
    from base64 import b64decode
    from stem_patch import make_stem_suffix
    for a,b in pairs:
        start, end = root/str(a), root/str(b)
        before, after = [json.loads((p/"mix.json").read_bytes()) for p in (start,end)]
        items, expected = [], {}
        for i, stem in enumerate(before["stems"]):
            v = stem["voiceId"]
            pcm = previous(start,i)[1]
            expected[v] = previous(end,i)[1]
            if v == "voice.lower":
                try:
                    make_stem_patch(start,end,v)
                except ValueError as error:
                    assert str(error) == "incompatible stem layout"
                else:
                    raise AssertionError("fixed patch accepted resize")
                header, payload = make_stem_suffix(start,end,v)
                stop = 12000 + min(after["pcm"]["frameCount"], max(len(pcm),len(expected[v]))//2)
                ranges = [[header["startFrame"],stop]]
                assert header["startFrame"] > 12000
            else:
                header, payload = make_stem_patch(start,end,v)
                assert not payload
            items.append(dict(header=header,payload=b64(payload),pcm=b64(pcm)))
        after["stems"].reverse()
        data = dict(before=before, after=after, mix=b64(mix(start)), items=items,
                    hashes=dict(beforeMix=digest(mix(start)),afterMix=digest(mix(end)),
                                afterStems=[[k,digest(v)] for k,v in expected.items()]))
        result = json.loads(subprocess.check_output(
            ["node",str(Path(__file__).with_name("check_mix_resize.mjs"))],input=json.dumps(data).encode()))
        assert result["ranges"] == ranges and b64decode(result["mix"]) == mix(end)
        assert {v:b64decode(pcm) for v,pcm in result["stems"]} == expected
        print(a,b,ranges,flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_cases(root)
    analyze(root)
