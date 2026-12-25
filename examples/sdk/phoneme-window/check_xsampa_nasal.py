"""Check direct IPA and timed X-SAMPA on the same delayed nasal openings."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HOST = Path(__file__).resolve().parent.parent/"offline-singing"
sys.path.insert(0,str(HOST))
from check_cv_opening import score, trial, samples
from timed_notation import transcribe
from xsampa_host import prepare, render


def check(root):
    original = json.loads(score())
    ids = [u["id"] for u in original["lyrics"]["units"]]
    xs, errors = transcribe(original,ids,"ipa","xsampa")
    assert not errors and xs["lyrics"] == original["lyrics"]
    assert transcribe(xs,ids,"xsampa","ipa") == (original,[])
    raw = json.dumps(xs,ensure_ascii=False).encode()
    data,audit = prepare(raw)
    assert json.loads(data) == original and len(audit["conversions"]) == 36
    assert sum(row["ipa"] == "n" for row in audit["conversions"]) == 6
    assert original == json.loads(score())
    singer = "extended"
    flags = ["--delayed-vowel-balance","--delayed-nasal-release"]
    direct = trial(root,singer,flags,"ipa")
    command = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--nasal-m",
               "--nasal-n","--singer",singer]+flags
    dest = root/singer/"xsampa"
    render(raw,dest,command,start_frame=0)
    assert samples(dest) == direct
    phones = xs["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    event = next(e for e in phones if e["symbol"] == "n")
    event["symbol"] = "N"
    result,audit = prepare(json.dumps(xs).encode())
    assert result is None and not audit["conversions"]
    error, = audit["diagnostics"]
    assert error["eventId"] == event["id"] and error["code"] == "unmapped-token"
    print("36 timed events, 6 n, identical PCM frames",len(direct),"N rejected")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp))
