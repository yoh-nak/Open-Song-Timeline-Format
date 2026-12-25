"""Check the /si/ crest envelope for scoops, falls and held offsets."""
import json
import math
from pathlib import Path
import subprocess
import sys

from check_s_i_bend_crest import cast, level, phrase_pairs, probe


def held_level(x, midi):
    period = 48000/(440*2**((midi-69)/12))
    def power(start, width):
        return sum(v*v for v in x[start:start+width])/width
    return 10*math.log10(power(576, round(2*period)) /
                         power(1920, round(int(1920/period)*period)))


def check(root):
    bad = subprocess.run(cast("extended")["default"]+["--s-i-offset-crest"],
                         input=b"",capture_output=True)
    assert bad.returncode and b"requires --s-i-bend-crest" in bad.stderr
    root.mkdir(parents=True)
    rows = []
    for singer, job, old, new, _ in phrase_pairs(root, offset=True):
        for pitch in (52,60,64,72):
            for offset in (-60,-45,-30,30,45,60):
                for delta in (0, -math.copysign(36,offset)):
                    x,y = [probe(job,pitch,6000,caps,singer,bend=delta,offset=offset)
                           for caps in (old,new)]
                    assert x[:288] == y[:288] and x[1920:] == y[1920:]
                    assert all(abs(v) <= abs(u) for u,v in zip(x,y))
                    midi = pitch + offset/100
                    left,right = [level(v,midi,delta) if delta else held_level(v,midi)
                                  for v in (x,y)]
                    weight = {30:1.,45:.5,60:0.}[abs(offset)]
                    expected = left - weight*min(2.,.8*max(0.,left-1.))
                    assert abs(right-expected)<.015, (singer,pitch,offset,delta,left,right,expected)
                    if not weight or left <= 1.:
                        assert x==y
                    rows.append([singer,pitch,offset,delta,left,right,x!=y])
            for delta in (None,0,-36,36):
                assert probe(job,pitch,6000,old,singer,bend=delta) == probe(
                    job,pitch,6000,new,singer,bend=delta)
        print(singer, "exact restart and zero-offset regression", flush=True)
    for size in (30,45,60):
        group = [r for r in rows if abs(r[2])==size]
        print(size,sum(r[-1] for r in group),max(r[4] for r in group),max(r[5] for r in group))
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
