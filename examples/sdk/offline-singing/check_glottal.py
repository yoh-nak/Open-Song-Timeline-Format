"""Compare a five-mora phrase with two excitation sources and verify stateful edits."""
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_continuous import COMMAND, example
from check_join import rms
from check_mapping import EXTENDED
from check_melisma import POLICY, SOURCE, pitch
from check_voice_choices import encode
from negotiate import run
from reuse import previous
from vowel_gaps import inspect_render

BASE = EXTENDED + ["--soft-s", "--soft-onset"]
PULSE = BASE + ["--glottal"]


def metrics(folder):
    job, pcm, _ = previous(folder, 0)
    origin = job["pcm"]["startFrame"]
    samples = struct.unpack(f"<{len(pcm)//2}h", pcm)
    levels = [rms(samples[p["startFrame"]-origin:p["endFrame"]-origin])
              for p in job["phonemes"] if p["symbol"] != "s"]
    end = job["pcm"]["frameCount"]
    return dict(vowelRms=levels, spreadDb=20*math.log10(max(levels)/min(levels)),
                last5msRms=rms(samples[end-240:end]), peak=max(map(abs, samples)))


def verify(root):
    score = example()
    source = encode(score)
    (root / "song.ostf").write_bytes(source)

    def save(name, command, data=source, **options):
        return run(data, root / name, command, strict=True, mix=True, **options)

    save("before", BASE)
    reports = save("after", PULSE, reuse=root / "before")
    assert [r["mode"] for r in reports] == ["full", "full"]
    for i in (0, 1):
        old, before, _ = previous(root / "before", i)
        job, after, _ = previous(root / "after", i)
        assert job["capabilities"]["range"]["stateFormat"] == "glottal-state-le/1"
        for key in ("pcm", "notes", "phonemes", "pitchCurves", "sourceSha256"):
            assert old[key] == job[key]
        assert len(before) == len(after) and before != after
    values = {label: metrics(root / label) for label in ("before", "after")}
    (root / "metrics.json").write_bytes(encode(values))
    print(values)
    assert values["after"]["spreadDb"] < values["before"]["spreadDb"]
    assert values["after"]["last5msRms"] < values["before"]["last5msRms"] / 2
    assert not any(v["gaps"] or v["levelDips"] for v in inspect_render(root / "after", True)["voices"])

    score["tracks"][0]["clips"][0]["notes"][2]["pitch"] += 2
    edited = encode(score)
    edits = save("partial", PULSE, edited, reuse=root / "after")
    save("full", PULSE, edited)
    assert [r["mode"] for r in edits] == ["partial", "reused"]
    for i in (0, 1):
        assert previous(root / "partial", i) == previous(root / "full", i)
    assert (root / "partial/mix.wav").read_bytes() == (root / "full/mix.wav").read_bytes()

    save("held", COMMAND + ["--glottal"], SOURCE, ipa_choices=POLICY)
    samples = struct.unpack("<135480h", previous(root / "held", 0)[1])
    for start, midi, cents in [(24000, 62, 0), (60000, 65, 50), (108000, 69, -25)]:
        measured = pitch(samples, start - 21000 + 9000)
        print(start, round(measured, 2))
        assert abs(measured - 440 * 2 ** ((midi - 69 + cents/100) / 12)) < .5
    print("Three pitches, source switch, voice reuse and partial PCM/state equality verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
