"""Frame-domain stress cases for rested E. No synthetic timing enters a saved score."""
import base64
import copy
from pathlib import Path
import sys

import continuous
from checkpoint_excerpt import plan
from check_upper_rest_e import encode, level, previous


def test(folder, i, profile):
    job,_,states = previous(folder,i)
    left,event = job["phonemes"][18:20]
    start = left["startFrame"]
    part = plan(job,states,start,start+1)
    rows = []
    for gap in (19,20,21,40,60,80,99,100,101,180):
        trial = copy.deepcopy(part)
        leading,vowel = trial["phonemes"][:2]
        edge = leading["endFrame"]+gap*48
        shift = edge-event["startFrame"]
        for key in ("startFrame","endFrame"):
            vowel[key] += shift
            for note in trial["notes"]:
                if note["id"] == event["resolvedNoteId"]:
                    note[key] += shift
        trial["phonemes"] = [leading,vowel]
        trial["pcm"]["frameCount"] = vowel["endFrame"]-start

        def render(depth, mode, enabled=True):
            probe = copy.deepcopy(trial)
            if depth is not None:
                probe["pitchCurves"].append(dict(id="test",targetNoteId=event["resolvedNoteId"],
                    unit="cents",interpolation=mode,points=[dict(frame=edge,value=0),
                    dict(frame=edge+2400,value=depth),dict(frame=edge+8400,value=0)]))
            caps = dict(job["capabilities"],upperRestE=enabled)
            out = continuous.render(probe,caps,continuous.PROFILES[profile])
            return base64.b64decode(out["audio"])[2*(edge-start):2*trial["pcm"]["frameCount"]]

        plain = render(None,"linear")
        for mode in ("linear","step"):
            assert render(0,mode) == plain, (profile,gap,mode)
        dry = render(None,"linear",False)
        gain = level(plain,2400,4320)-level(dry,2400,4320)
        assert -.001 <= gain <= 3.51
        if gap <= 20 or i:
            assert dry == plain
        rows.append(dict(gapMs=gap,gainDb=gain))
    for depth in (1,5,10,20,34,35,36):
        wet,dry = render(depth,"step"),render(depth,"step",False)
        if depth >= 35 or i:
            assert dry == wet
        elif depth <= 5:
            assert level(wet,2400,4320)-level(dry,2400,4320) > 3
    print(profile, [round(r["gainDb"],3) for r in rows],flush=True)
    return rows


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    results = [test(folder/"revised-dry",i,p) for i,p in enumerate(("compact-unrounded","extended"))]
    (folder/"rest-gaps.json").write_bytes(encode(results))
