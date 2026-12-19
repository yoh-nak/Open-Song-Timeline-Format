"""Stagger a bilingual duet's breaths, then bring both voices back together."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import struct
import wave
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_bilingual_gaps import db
from check_bend_turn import reprise
from check_inhale_preview import FLAGS
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from duet_preview import read_stem
from inhale_preview import clear_span, layer, save
from negotiate import run
from reuse import previous


def score(edit=False):
    data = json.loads(reprise())
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        shift = 200 if v else (-160 if edit else -200)
        clip["notes"][8]["duration"] += shift
        perf["phonemeEvents"][16]["duration"] += shift
        perf["pitchCurves"][-1]["points"][-1]["at"] += shift
        # The next two syllables share the timing adjustment. Consonant
        # lengths stay fixed and the final note returns to the common grid.
        for i, offset in enumerate((shift, shift//2)):
            note = clip["notes"][9+i]
            note["start"] += offset
            note["duration"] -= shift//2
            onset, vowel = perf["phonemeEvents"][17+2*i:19+2*i]
            onset["start"] += offset
            vowel["start"] += offset
            vowel["duration"] -= shift//2
    return encode(data)


def guards(job, dry, other):
    a, b = job["phonemes"][16:18]
    start, end = a["endFrame"], b["startFrame"]
    mask = deepcopy(other)
    p = dict(mask["phonemes"][17], startFrame=start+4800, endFrame=end-4800)
    mask["phonemes"] = [p, dict(p, startFrame=start+5000, symbol="?")]
    assert clear_span(job, [mask], start, end) == (end-4800, end)
    for probe, reason in ((mask, "no clear"), (job, "distinct"),
                          (dict(other, sourceSha256="different"), "aligned"),
                          (dict(other, pcm=dict(other["pcm"], startFrame=0)), "aligned")):
        try:
            layer(job, dry, a["id"], b["id"], others=[probe])
        except ValueError as error:
            assert reason in str(error)
        else:
            raise AssertionError(reason)


def write_audio(path, values):
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(values)}h", *values))


def preview(folder, output):
    voices = [previous(folder, v) for v in (0, 1)]
    dry = [samples(item[1]) for item in voices]
    raw, adjusted = [], []
    for v, (job, pcm, _) in enumerate(voices):
        other = voices[1-v][0]
        guards(job, pcm, other)
        assert job["phonemes"][22]["startFrame"] == 182280
        a, b = job["phonemes"][16:18]
        assert b["startFrame"]-a["endFrame"] == 12000
        unprotected, _ = layer(job, pcm, a["id"], b["id"])
        data, span = save(folder, v, a["id"], b["id"], output/("lead" if not v else "lower"),
                          protect_voices=True)
        assert span["protectedRequests"] == [other["requestId"]]
        assert (span["startFrame"], span["endFrame"]) == ((141000, 150264), (155880, 162312))[v]
        left, right = span["startFrame"]-21600, span["endFrame"]-21600
        raw.append(samples(unprotected))
        adjusted.append(samples(data))
        assert not any(dry[v][left:right]) and any(dry[1-v][left:right])
        print(v, left+21600, right+21600, round(db(adjusted[v][left:right]), 3), flush=True)
        assert previous(folder, v) == voices[v]
    assert raw[0] == adjusted[0] and raw[1] != adjusted[1]
    assert any(raw[1][130200:133080]) and not any(adjusted[1][130200:133080])
    assert not any(a and b for a, b in zip(*adjusted, strict=True))

    def combine(layers):
        return tuple((a+b+c+d)//2 for a, b, c, d in zip(*dry, *layers, strict=True))

    plain, protected = combine(raw), combine(adjusted)
    original = read_stem(folder/"mix.wav")
    assert len(protected) == len(original) == 175560
    assert protected[130200:133080] == original[130200:133080]
    assert protected[140712:] == original[140712:]
    assert protected[:119400] == original[:119400]
    compare(output/"compare.wav", [plain, protected])
    write_audio(output/"duet.wav", protected)
    assert read_stem(output/"duet.wav") == protected
    return adjusted


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"relay.ostf").write_bytes(score())
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for label in ("base", "edit", "fresh"):
            reports = run(score(label != "base"), root/label, engine("compact")+FLAGS,
                          routes={"voice.lower": engine("extended")+FLAGS}, strict=True, mix=True,
                          reuse=root/"base" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            # Changing phoneme boundaries invalidates checkpoints for that voice.
            assert modes == (["full", "reused"] if label == "edit" else ["full", "full"])
        prior = preview(root/"base", output)
        for v in (0, 1):
            assert previous(root/"edit", v) == previous(root/"fresh", v)
        assert previous(root/"edit", 1)[1] == previous(root/"base", 1)[1]
        updated = []
        for label in ("edit", "fresh"):
            job = previous(root/label, 1)[0]
            a, b = job["phonemes"][16:18]
            data, span = save(root/label, 1, a["id"], b["id"], root/(label+"-breath"),
                              protect_voices=True)
            assert span["startFrame"] == 157080
            assert samples(data) != prior[1]
            updated.append((data, span))
        assert updated[0] == updated[1]


if __name__ == "__main__":
    check(Path(sys.argv[1]))
