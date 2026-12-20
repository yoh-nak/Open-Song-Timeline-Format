"""Compare independently accumulated frame positions and edited mixed singing stems."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_tempo_onset import SYLLABLE
from check_variant_edits import members
from edit_variants import read_prior, update
from make_transfer import HERE, build, package
from ostf_sdk._offline_singing import _clock


def compare_clocks(score):
    ticks = list(range(score["timeline"]["duration"]+1))
    script = """
      import {scoreClock} from "./receive_transfer.mjs";
      import {readFileSync} from "node:fs";
      const {score,ticks} = JSON.parse(readFileSync(0,"utf8"));
      console.log(JSON.stringify(ticks.map(scoreClock(score,"singing-transfer/2"))));
    """
    frames = json.loads(subprocess.check_output(["node","--input-type=module","-e",script],cwd=HERE,
                        input=json.dumps(dict(score=score,ticks=ticks)).encode()))
    assert frames == list(map(_clock(score),ticks))
    return frames


def check(root, src, pin):
    score, _ = read_prior(src,pin)
    frames = compare_clocks(score)
    assert [frames[t] for t in (8,24,840,1111,1440,2832,2880,5760)] == [
        188,562,19688,26039,36162,86324,87491,167792]
    # 256 successive segments each lasting 17 ticks. Rounding per segment drifts.
    tempos = [dict(at=17*i,bpm=97.5 if i%2 else 123.456) for i in range(256)]
    dense = compare_clocks(dict(ppq=960,timeline=dict(tempoChanges=tempos,duration=4352)))
    separate = sum(round(17*3000/t["bpm"]) for t in tempos)
    assert dense[-1] != separate
    print("clock positions",len(frames)+len(dense),"dense end",dense[-1],"per-segment",separate,flush=True)

    dest = root/"edited.ostfp"
    result = update(src,pin,dest,syllable=SYLLABLE,advance_ms="125")
    assert result["onsets"] == [dict(voiceId="voice.lead",eventId="s.lead.2",startFrame=81495,
                                    endFrame=87491,ticks=182,frames=5996)]
    assert min(range(1921,2881),key=lambda t:abs(frames[2880]-frames[t]-6000)) == 2698
    old, new = members(src), members(dest)
    full = root/"full.ostfp"
    package(full,new["score.ostf"],True)
    assert members(full) == new
    for key in result["renders"]:
        path = f"assets/{key}.wav"
        assert (old[path] == new[path]) == ("lower" in key)
    for cast in (("extended","compact"),("compact","extended")):
        for start,end in ((25001,37001),(81500,90100),(167792,168272)):
            prefix = root / f"{cast[0]}-{start}-"
            reports = json.loads(subprocess.check_output(["node",HERE/"receive_variants.mjs",dest,
                result["sha256"],prefix,*cast,"allow-approximation","--frames",str(start),str(end),sys.executable]))
            assert len(reports) == 2
            for i, row in enumerate(reports):
                assert row["route"] == "resynthesized",row
                assert row["startFrame"] == start and row["frameCount"] == end-start
                wav = new[f'assets/{row["voice"]}.{cast[i]}.wav']
                offset = 44+2*(start-19688)
                assert Path(f"{prefix}{i}.wav").read_bytes()[44:] == wav[offset:offset+2*(end-start)]
    print("eight members and twelve ranges matched")

    # Exercise a failed write without filling the disk or modifying an existing package.
    failed = root/"failed.ostfp"
    with patch("make_transfer.tone_stems"), patch("make_transfer.ZipFile.writestr",side_effect=OSError(28,"full")):
        try:
            package(failed,new["score.ostf"],False)
        except OSError as exc:
            assert exc.errno == 28 and not failed.exists()
        else:
            raise AssertionError("write failure ignored")
        try:
            package(dest,new["score.ostf"],False)
        except FileExistsError:
            assert members(dest) == new
        else:
            raise AssertionError("existing package overwritten")
    print("failed write cleaned, existing package preserved")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if sys.argv[1:]:
            check(root,Path(sys.argv[1]),sys.argv[2])
        else:
            src = root/"before.ostfp"
            check(root,src,build(src,mixed=True,fractional=True))
