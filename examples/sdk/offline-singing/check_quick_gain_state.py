"""Check v3 resume framing, PCM extrema and the long-gate bypass."""
import base64
from pathlib import Path
import struct
import sys

from check_quick_level import previous, suffix, continuous


def check(folder,label):
    old,_,prior=previous(folder/"base",0)
    job,_,points=previous(folder/"revised",0)
    i=6 if label=="extended" else 5
    saved=bytearray(base64.b64decode(points[i]["state"]))
    # In this fixture no later optional state fields follow the duration.
    assert len(saved)==len(base64.b64decode(prior[i]["state"]))+1
    assert 0<saved[-3]<=250 and int.from_bytes(saved[-2:],"little")==2040
    for request,caps in ((suffix(job,points[i],i),old["capabilities"]),
                         (suffix(old,prior[i],i),job["capabilities"])):
        try:
            continuous.render(request,caps,continuous.PROFILES[label])
        except ValueError as exc:
            assert "incompatible reattack checkpoint length" in str(exc)
        else:
            raise AssertionError("unexpected mixed checkpoint versions")
    saved[-3]=251
    invalid=dict(points[i],state=base64.b64encode(saved).decode())
    try:
        continuous.render(suffix(job,invalid,i),job["capabilities"],continuous.PROFILES[label])
    except ValueError as exc:
        assert "invalid light reattack gain" in str(exc)
    else:
        raise AssertionError("gain outside the 2.5 dB bound")


if __name__=="__main__":
    for label in ("extended","compact"):
        check(Path(sys.argv[1])/label,label)
    for arriving in (False,True):
        raw=bytearray(struct.pack("<hh",-32768,32767)*216)
        continuous._quick_gain(raw,0,250,arriving=arriving)
        assert struct.unpack_from("<hh",raw)==(-32768,32767)
    falling=struct.pack("<960h",*([8000]*816+[1000]*144))
    assert continuous._quick_dip(falling,960,2880)==0
    assert continuous._quick_dip(falling,960,2400)==250
    print("checkpoint and gain controls passed")
