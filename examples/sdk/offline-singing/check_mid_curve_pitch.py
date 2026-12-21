"""Compare oscillator frequency with the authored 400-cent excursion."""
from pathlib import Path
import math
import sys

from check_held_slide_level import measure, previous


def check(folder,label):
    job,_,_=previous(folder/"base",0)
    before=measure(folder/"base",label)
    after=measure(folder/"revised",label)
    assert before==after and before
    note=job["notes"][-1]
    start=note["startFrame"]
    reference=440*2**((note["midi"]-69)/12)
    errors=[]
    for offset in range(14400):
        target=max(0.,400*(1-abs(offset-7200)/4800))
        actual=1200*math.log2(after[start+offset]/reference)
        errors.append(abs(actual-target))
    print(folder.parent.name,label,max(errors),flush=True)
    assert max(errors)<1e-6


if __name__=="__main__":
    for vowel in "eo":
        for label in ("compact","extended"):
            check(Path(sys.argv[1])/vowel/label,label)
