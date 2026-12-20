"""Check absolute millisecond lead time across a 60 to 120 BPM boundary."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_variant_edits import members
from edit_variants import advance_for_ms, edit, read_prior, update
from make_transfer import HERE, build, digest, package
from ostf_sdk._offline_singing import _clock

SYLLABLE = ("u.2", "sí", "sí", "s", "i")


def check(root, original, pin):
    score, _ = read_prior(original, pin)
    frame = _clock(score)
    assert [frame(t) for t in (2736, 2832, 2880)] == [100800, 105600, 106800]
    for ms, ticks in (("12.5",24), ("25",48), ("25.520833",48), ("25.53",49),
                      ("100",120), ("125",144)):
        assert advance_for_ms(frame, 2880, ms) == ticks
    # A target exactly halfway between consecutive ticks selects the shorter duration.
    assert advance_for_ms(lambda t:t*24, 100, "1.25") == 2
    for ms in ("-5","0","0.01","NaN","1e3","3000","1/2",""):
        try:
            advance_for_ms(frame,2880,ms)
        except ValueError:
            continue
        raise AssertionError(ms)
    try:
        edit(score,syllable=SYLLABLE,advance_ms="125",advance_ticks=144)
    except ValueError as error:
        assert "one advance unit" in str(error)
    else:
        raise AssertionError("conflicting units")

    dest = root/"new.ostfp"
    result = update(original,pin,dest,syllable=SYLLABLE,advance_ms="125")
    assert result["onsets"] == [dict(voiceId="voice.lead",eventId="s.lead.2",
                                    startFrame=100800,endFrame=106800,ticks=144,frames=6000)]
    assert digest(original.read_bytes()) == pin
    old, new = members(original), members(dest)
    assert new["score.ostf"] == edit(score,syllable=SYLLABLE,advance_ticks=144)
    control = root/"control.ostfp"
    package(control,new["score.ostf"],True)
    assert new == members(control)
    for key, report in result["renders"].items():
        path = "assets/"+key+".wav"
        if "lower" in key:
            assert report["mode"] == "reused" and old[path] == new[path]
        else:
            assert report["mode"] == "full"
            left, right = (44+2*(f-21000) for f in (100800,148800))
            assert old[path][:left] == new[path][:left]
            assert old[path][left:right] != new[path][left:right]
            assert old[path][right:] == new[path][right:]
    for cast in (("extended","compact"),("compact","extended")):
        prefix = root / (cast[0]+"-")
        # Start inside /s/, span the tempo boundary, and end inside the vowel.
        reports = json.loads(subprocess.check_output(["node",HERE/"receive_variants.mjs",
            dest,result["sha256"],prefix,*cast,"allow-approximation","--frames","101001","110001",sys.executable]))
        assert len(reports) == 2
        for i, row in enumerate(reports):
            assert row["route"] == "resynthesized" and row["resumedAt"] == (60000 if i else 100800)
            assert (row["startFrame"],row["frameCount"]) == (101001,9000)
            wav = new[f'assets/{row["voice"]}.{cast[i]}.wav']
            offset = 44+2*(101001-21000)
            assert Path(f"{prefix}{i}.wav").read_bytes()[44:] == wav[offset:offset+18000]
    print("125 ms = 144 ticks = 6000 frames, eight members and four resumed slices identical")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if sys.argv[1:]:
            check(root,Path(sys.argv[1]),sys.argv[2])
        else:
            src = root/"before.ostfp"
            check(root,src,build(src,mixed=True,tempo_onset=True))
