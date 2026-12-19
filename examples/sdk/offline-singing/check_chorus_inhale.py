"""A three-part refrain with staggered breaths and overlapping /kʲ/ onsets."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_inhale_preview import FLAGS
from check_palatal_flow import compare, samples
from check_staggered_inhale import score, write_audio
from check_voice_choices import encode
from duet_preview import read_stem
from inhale_preview import ensemble, layer
from negotiate import run
from reuse import previous_by_voice

ANCHORS = {"voice."+v: (v+".n8.p1", v+".n0.p0.again") for v in ("lead", "middle", "lower")}


def trio(*, reverse=False, edit=False):
    data = json.loads(score())
    lyrics = data["lyrics"]
    track = deepcopy(data["tracks"][0])
    track.update(id="middle", name="middle")
    clip = track["clips"][0]
    clip["id"] = "clip.middle"
    perf = clip["vocalPerformances"][0]
    perf.update(id="perf.middle", voiceId="voice.middle")
    for note, pitch in zip(clip["notes"], (59, 62, 64, 67, 65, 62, 59, 57, 59, 59, 62, 64), strict=True):
        note.update(id=note["id"].replace("lead.", "middle."), pitch=pitch)
    for p in perf["phonemeEvents"]:
        for field in ("id", "noteId"):
            p[field] = p[field].replace("lead.", "middle.")
    for curve in perf["pitchCurves"]:
        for field in ("id", "targetNoteId"):
            curve[field] = curve[field].replace("lead.", "middle.")
    # Delay the middle part by 25 ms (or 40 ms on edit), and converge
    # on the final syllable without moving either outer part.
    delay = 64 if edit else 40
    clip["notes"][8]["duration"] += delay
    perf["phonemeEvents"][16]["duration"] += delay
    perf["pitchCurves"][-1]["points"][-1]["at"] += delay
    for i, offset in enumerate((delay, delay//2)):
        note = clip["notes"][9+i]
        note["start"] += offset
        note["duration"] -= delay//2
        onset, vowel = perf["phonemeEvents"][17+2*i:19+2*i]
        onset["start"] += offset
        vowel["start"] += offset
        vowel["duration"] -= delay//2
    data["tracks"].append(track)
    lyrics["voices"].append(dict(lyrics["voices"][0], id="voice.middle", trackId="middle"))
    for link in lyrics["alignments"][:]:
        if link["voiceId"] == "voice.lead":
            lyrics["alignments"].append(dict(link, id=link["id"].replace("lead.", "middle."),
                voiceId="voice.middle", noteIds=[n.replace("lead.", "middle.") for n in link["noteIds"]]))
    if reverse:
        data["tracks"].reverse()
        lyrics["voices"].reverse()
    return encode(data)


def synth(source, folder, reuse=None):
    return run(source, folder, engine("compact")+FLAGS,
               routes={"voice.lower": engine("extended")+FLAGS,
                       "voice.middle": engine("compact")+FLAGS+["--pulse-phase", "0.375"]},
               strict=True, mix=True, reuse=reuse)


def mix(voices, layers):
    stems = []
    for key, (_, dry, _) in voices.items():
        signal = samples(dry)
        if key in layers:
            air = samples(layers[key][0])
            assert not any(a and b for a, b in zip(signal, air, strict=True))
            signal = tuple(a+b for a, b in zip(signal, air, strict=True))
        stems.append(signal)
    return tuple(sum(row)//len(row) for row in zip(*stems, strict=True))


def overlap(layers):
    a, b = [layers[voice][1] for voice in ("voice.lead", "voice.middle")]
    return max(0, min(a["endFrame"], b["endFrame"])-max(a["startFrame"], b["startFrame"]))


def verify(folder, output):
    voices = previous_by_voice(folder)
    assert set(voices) == set(ANCHORS)
    old = {key: layer(job, dry, *ANCHORS[key],
                      others=[v[0] for k, v in voices.items() if k != key])
           for key, (job, dry, _) in voices.items()}
    new = ensemble(voices, ANCHORS)
    assert ensemble(voices, dict(reversed(list(ANCHORS.items())))) == new
    assert ensemble(voices, {"voice.lower": ANCHORS["voice.lower"]})["voice.lower"] == old["voice.lower"]
    assert overlap(old) == 8064 and overlap(new) == 2208
    assert new["voice.lower"] == old["voice.lower"]
    print("overlap ms", overlap(old)/48, overlap(new)/48, flush=True)
    metadata = []
    for key, (data, span) in new.items():
        job = voices[key][0]
        assert job["phonemes"][22]["startFrame"] == 182280
        assert len(data) == 175560*2 and len(span["protectedRequests"]) == 2
        assert 90*48 <= span["endFrame"]-span["startFrame"] <= 320*48
        assert old[key][1]["startFrame"] <= span["startFrame"] < span["endFrame"] <= old[key][1]["endFrame"]
        print(key, span["startFrame"], span["endFrame"], flush=True)
        filename = key+".wav"
        write_audio(output/filename, samples(data))
        metadata.append(dict(span, voiceId=key, requestId=job["requestId"], file=filename,
                             pcmSha256=hashlib.sha256(data).hexdigest()))
    (output/"breaths.json").write_text(json.dumps(dict(
        pcm=dict(voices["voice.lead"][0]["pcm"], frameCount=175560), stems=metadata), indent=2)+"\n",
        encoding="utf8")
    raw, independent, protected = mix(voices, {}), mix(voices, old), mix(voices, new)
    assert raw == read_stem(folder/"mix.wav")
    for job, _, _ in voices.values():
        for p in job["phonemes"]:
            if p["symbol"] not in ("a", "i", "o"):
                a, b = p["startFrame"]-21600, p["endFrame"]-21600
                assert raw[a:b] == protected[a:b]
    assert raw != protected and independent != protected
    write_audio(output/"chorus.wav", protected)
    compare(output/"compare.wav", [independent, protected])
    return new


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"chorus.ostf").write_bytes(trio())
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for label in ("base", "reverse", "edit", "fresh"):
            reports = synth(trio(reverse=label == "reverse", edit=label in ("edit", "fresh")),
                            root/label, root/"base" if label in ("reverse", "edit") else None)
            modes = {r["voiceId"]: r["mode"] for r in reports}
            print(label, modes, flush=True)
            assert modes == {k: ("reused" if label == "reverse" or label == "edit" and k != "voice.middle"
                                 else "full") for k in ANCHORS}
        original = verify(root/"base", output)
        reverse = previous_by_voice(root/"reverse")
        assert list(reverse) == list(reversed(previous_by_voice(root/"base")))
        reordered = ensemble(reverse, ANCHORS)
        for key, (pcm, span) in original.items():
            assert pcm == reordered[key][0]
            assert all(reordered[key][1][k] == value for k, value in span.items() if k != "protectedRequests")
        assert mix(reverse, reordered) == read_stem(output/"chorus.wav")
        changed, fresh = [previous_by_voice(root/k) for k in ("edit", "fresh")]
        assert changed == fresh
        layers = ensemble(changed, ANCHORS)
        assert layers == ensemble(fresh, ANCHORS)
        assert layers["voice.lower"][1]["startFrame"] == 157800
        assert layers["voice.lower"][0] != original["voice.lower"][0]
        assert mix(changed, layers) == mix(fresh, ensemble(fresh, ANCHORS))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
