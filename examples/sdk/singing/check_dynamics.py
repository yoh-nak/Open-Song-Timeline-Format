"""Measure phrase dynamics on actual PCM, with and without vibrato."""
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_air import write_audio, roughness
from check_legato import rms, source_bytes
from check_vibrato import moving
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render


def shaped(plan, attack=6, release=10):
    return dict(plan, previewDynamics={"lead": dict(attackDb=attack, releaseDb=release)})


def check(directory=None):
    doc = json.loads(source_bytes())
    doc["lyrics"]["units"][0].update(text="さ", pronunciation="さ",
                                    phonetics=[dict(alphabet="ipa", language="ja", symbols=["s","a"])])
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    plan = moving(_plan(raw, ["lead"]), 5.5, 25)
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        dry = _render(plan, cast)
        wet = _render(shaped(plan), cast)
        assert dry == _render(shaped(plan, 0, 0), cast)
        assert wet == _render(shaped(plan), cast)
        assert dry[:1092] == wet[:1092] and any(wet[:1092])
        # Includes legato, the new syllable at 60000 and its consonant.
        assert dry[6960:79725] == wet[6960:79725]
        assert not any(wet[88125:90000])
        assert dry[95280:111600] == wet[95280:111600]
        for a, b, target in [(1680,2160,6),(87645,88125,10),
                             (90000,90480,6),(119520,120000,10)]:
            loss = 20 * math.log10(rms(dry[a:b]) / rms(wet[a:b]))
            tilt = roughness(wet[a:b]) / roughness(dry[a:b])
            print(singer, a, round(loss, 2), round(tilt, 3))
            assert target - .5 < loss < target + 2 and tilt < 1
        # Both tracks share the score but only lead receives the curve.
        duo = moving(_plan(raw, ["lead","upper"]), 5.5, 25)
        pair = {"lead":singer, "upper":"bright"}
        before = _render(duo, pair)
        after = _render(shaped(duo), pair)
        assert max(abs(2*(y-x)-(b-a)) for x,y,a,b in zip(before,after,dry,wet)) <= 3
        if directory:
            directory.mkdir(parents=True, exist_ok=True)
            (directory/"phrase.ostf").write_bytes(raw)
            write_audio(directory/(singer+"-flat.wav"), dry)
            write_audio(directory/(singer+"-shaped.wav"), wet)

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        score = root/"phrase.ostf"
        score.write_bytes(raw)
        cmd = [sys.executable, "-B", str(Path(__file__).with_name("preview.py")),
               str(root/"take"), "--score", str(score), "--tracks","lead",
               "--vibrato","lead","5.5","25","--dynamics"]
        for args in [["upper","6","10"],["lead","nan","5"],["lead","4","13"],
                     ["lead","4","10","--dynamics","lead","4","10"]]:
            result = subprocess.run(cmd+args, capture_output=True)
            assert result.returncode == 2 and not (root/"take").exists()
        subprocess.run(cmd+["lead","6","10"],check=True)
        saved = json.loads((root/"take/plan.json").read_bytes())
        assert saved["previewDynamics"] == shaped(plan)["previewDynamics"]
        assert (root/"take/source.ostf").read_bytes() == raw
    print("PASS attack, release, consonant, rest, legato, track isolation, CLI")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
