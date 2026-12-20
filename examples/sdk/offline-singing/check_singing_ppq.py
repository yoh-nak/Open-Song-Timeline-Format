"""Verify the mixed score at three exact PPQ resolutions and two singer assignments."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_fractional_clock import compare_clocks
from check_tempo_onset import SYLLABLE
from check_variant_edits import members
from edit_variants import edit, update
from make_transfer import HERE, build, digest

RESOLUTIONS = (480, 960, 1920)


def compare(root, cases):
    reference = {}
    for q, original, edited, pin in cases:
        for phase, path in enumerate((original, edited)):
            files = members(path)
            score = json.loads(files["score.ostf"])
            assert score["ppq"] == q and score["timeline"]["duration"] == 8*q
            assert score["harmony"]["chords"][1]["start"] == 4*q
            assert score["timeline"]["sections"][1]["start"] == 4*q
            assert score["harmony"]["scales"][0]["duration"] == 4*q
            frames = compare_clocks(score)
            t = json.loads(files["assets/transfer.json"])
            assert t["scoreSha256"] == digest(files["score.ostf"])
            wavs = {k:v for k,v in files.items() if k.endswith(".wav")}
            assert len(wavs) == 4
            checkpoints = []
            for i, voice in enumerate(t["voices"]):
                j = voice["request"]
                assert j["ppq"] == q and j["clipStartTick"] == q
                assert j["pcm"]["startFrame"] == 21000 and j["pcm"]["frameCount"] == 157800
                assert [p["frame"] for p in j["pitchCurves"][0]["points"]] == (
                    [24000,36000] if i else [24000,36000,60000])
                unit = [e for e in j["phonemes"] if e["unit_id"]=="u.2"]
                assert unit[-1]["startFrame"] == 106800
                if not i:
                    assert j["phonemes"][0]["clip_offset_tick"] == -q//8
                    assert unit[0]["startFrame"] == (100800 if phase else 102000)
                for r in voice["renders"]:
                    checkpoints.append(r["resumeIndex"]["points"])
            evidence = (wavs,checkpoints,frames[::q//480])
            assert evidence == reference.setdefault(phase,evidence)
        assert digest(edited.read_bytes()) == pin
        timings = []
        edit(score,syllable=SYLLABLE,advance_ms="101.5",timings=timings)
        assert timings[0]["frames"] == {480:4900,960:4850,1920:4875}[q]
        for cast in (("extended","compact"),("compact","extended")):
            prefix = root/f"{q}-{cast[0]}-"
            rows = json.loads(subprocess.check_output(["node",HERE/"receive_variants.mjs",edited,pin,
                prefix,*cast,"allow-approximation","--frames","101001","110001",sys.executable]))
            assert len(rows) == 2
            for i, row in enumerate(rows):
                assert row["route"] == "resynthesized", row
                assert row["resumedAt"] == (60000 if i else 100800)
                wav = wavs[f'assets/{row["voice"]}.{cast[i]}.wav']
                offset = 44+2*(101001-21000)
                assert Path(f"{prefix}{i}.wav").read_bytes()[44:] == wav[offset:offset+18000]
        print(q,"PPQ: clocks, WAVs, checkpoints and four resumed slices matched",flush=True)

    for options, reason in ((dict(mixed=True,ppq=480,fractional=True),"/timeline/tempoChanges/1/at"),
                            (dict(mixed=True,ppq=0),"integer PPQ"),
                            (dict(mixed=True,ppq=960001),"integer PPQ"),
                            (dict(ppq=480),"requires --mixed")):
        bad = root/"bad.ostfp"
        try:
            build(bad,**options)
        except ValueError as exc:
            assert reason in str(exc) and not bad.exists(), exc
        else:
            raise AssertionError(options)
    print("unrepresentable tempo tick, PPQ bounds and legacy mode rejected")


def generate(root):
    for q in RESOLUTIONS:
        original, edited = root/f"{q}.ostfp", root/f"{q}-edited.ostfp"
        pin = build(original,mixed=True,tempo_onset=True,ppq=q)
        result = update(original,pin,edited,syllable=SYLLABLE,advance_ms="125")
        assert result["onsets"][0]["ticks"] == 3*q//20
        yield q, original, edited, result["sha256"]


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        root = Path(folder)
        compare(root,generate(root))
