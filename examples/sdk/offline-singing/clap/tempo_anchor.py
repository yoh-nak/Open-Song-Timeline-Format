"""Worker-side tempo anchors for already validated, rendered OSTF scores."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

if __name__=="__main__":
    sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"sdk/python/src"))

from ostf_sdk._offline_singing import _clock


def _unique(pairs):
    doc = {}
    for k,v in pairs:
        if k in doc:
            raise ValueError("duplicate score key")
        doc[k] = v
    return doc


def tempo_anchor(before,after,tick,rate,old_sha,new_sha):
    """Return both absolute host positions, with tick expressed in the old PPQ."""
    if type(rate) is not int or rate not in (44100,48000,96000):
        raise ValueError("unsupported host rate")
    if type(tick) is not int or not 0<=tick<2**53:
        raise ValueError("invalid old tick")
    def read(raw,pin):
        if sha256(raw).hexdigest()!=pin:
            raise ValueError("score digest mismatch")
        doc = json.loads(raw,object_pairs_hook=_unique)
        if (not isinstance(doc,dict) or doc.get("format")!="OSTF" or doc.get("version")!="6.0.0"
                or type(doc.get("ppq")) is not int or not 0<doc["ppq"]<2**53):
            raise ValueError("expected OSTF 6.0.0 with a positive PPQ")
        try:
            return doc["ppq"],_clock(doc,rate=rate)
        except (KeyError,TypeError) as exc:
            raise ValueError("invalid tempo map") from exc
    p,old = read(before,old_sha)
    q,new = read(after,new_sha)
    target,remainder = divmod(tick*q,p)
    if remainder:
        raise ValueError("beat position is not an integer tick at the destination PPQ")
    a,b = old(tick),new(target)
    if max(a,b)>=2**53:
        raise ValueError("unsafe host frame")
    return dict(format="vocal-tempo-anchor/1",rateHz=rate,oldTick=tick,newTick=target,
                oldFrame=a,newFrame=b,oldSha256=old_sha,newSha256=new_sha)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    parser.add_argument("--tick",type=int,required=True)
    parser.add_argument("--rate",type=int,required=True)
    parser.add_argument("--old-sha256",required=True)
    parser.add_argument("--new-sha256",required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(tempo_anchor(args.before.read_bytes(),args.after.read_bytes(),
                                     args.tick,args.rate,args.old_sha256,args.new_sha256)))
    except (ValueError,OSError,RecursionError) as error:
        parser.error(str(error))
