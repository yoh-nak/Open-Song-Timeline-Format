"""Compare phrase-final voicing with a deterministic breath release."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_air import write_audio
from check_dynamics import shaped
from check_legato import rms, source_bytes
from check_vibrato import moving
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render


def airy(plan, amount=.9, ms=180):
    return dict(plan, previewBreath={"lead": dict(durationMs=ms, amount=amount)})


def periodicity(x, pitch):
    period = 24000 / (440 * 2 ** ((pitch-69)/12))
    def correlation(lag):
        a, b = x[:-lag], x[lag:]
        return sum(u*v for u,v in zip(a,b)) / (len(a)*rms(a)*rms(b))
    return max(correlation(k) for k in range(round(period)-4, round(period)+5))


def check(directory=None):
    doc = json.loads(source_bytes())
    doc["lyrics"]["units"][0].update(text="さ", pronunciation="さ",
                                    phonetics=[dict(alphabet="ipa", language="ja", symbols=["s","a"])])
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    plan = shaped(moving(_plan(raw, ["lead"]), 5.5, 25))
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        dry = _render(plan, cast)
        wet = _render(airy(plan), cast)
        assert wet == _render(airy(plan), cast)
        assert dry == _render(airy(plan, 0), cast)
        assert dry[:83805] == wet[:83805] and dry[88125:115680] == wet[88125:115680]
        assert not any(wet[88125:90000]) and wet[-1] == wet[88124] == 0
        for row in (plan["events"][5],plan["events"][7]):
            t = row["end"]
            window = slice(t-960,t-288)
            a, b = [periodicity(data[window],row["pitch"]) for data in (dry,wet)]
            print(singer, t, round(a,3), round(b,3), round(rms(wet[window])))
            assert a > .95 and b < a - .1 and rms(wet[window]) > 50
        # Split a held D4 inside the breath. Neither clock nor noise may reset.
        last = plan["events"][-1]
        left = dict(last, end=118750, endTick=7600)
        right = dict(last, start=118750, beginTick=7600, joinPrevious=True)
        split = dict(plan, events=plan["events"][:-1]+[left,right])
        assert wet == _render(airy(split), cast)
        short = dict(plan, events=[dict(last,start=0,end=600,joinPrevious=False)],frames=600)
        assert _render(short, cast) == _render(airy(short,1,400), cast)
        if directory:
            directory.mkdir(parents=True, exist_ok=True)
            (directory/"phrase.ostf").write_bytes(raw)
            write_audio(directory/(singer+"-dry.wav"), dry)
            write_audio(directory/(singer+"-breath.wav"), wet)

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        score = root/"phrase.ostf"
        score.write_bytes(raw)
        cmd = [sys.executable,"-B",str(Path(__file__).with_name("preview.py")),
               str(root/"take"),"--score",str(score),"--tracks","lead",
               "--vibrato","lead","5.5","25","--dynamics","lead","6","10","--breath"]
        for args in [["lead","19","1"],["lead","401","0"],["lead","180","nan"],
                     ["upper","180","1"],["lead","180","1","--breath","lead","180","1"]]:
            r = subprocess.run(cmd+args,capture_output=True)
            assert r.returncode == 2 and not (root/"take").exists()
        subprocess.run(cmd+["lead","180",".9"],check=True)
        saved = json.loads((root/"take/plan.json").read_bytes())
        assert saved["previewBreath"] == airy(plan)["previewBreath"]
        assert (root/"take/source.ostf").read_bytes() == raw
        assert _render(saved,cast) == wet
    print("PASS breath, PCM replay, split, rest, short vowel and CLI")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
