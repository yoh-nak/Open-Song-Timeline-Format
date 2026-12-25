"""Render Spanish tap and trill from one 48 kHz timing template."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_bound_singer import cast
from check_tap_r import kara, encode, matched, previous, pitch, rms
from continuous import render
from candidates import EXTRA_READINGS
from negotiate import SingerBindingError, SingerLanguageError, UnsupportedPhonemes, run


def word(text, ticks=120):
    score = json.loads(kara(ticks))
    lyrics = score["lyrics"]
    lyrics["documents"][0]["language"] = "es"
    score["song"]["title"] = lyrics["phrases"][0]["text"] = text
    phones = EXTRA_READINGS["es", text]
    for i, unit in enumerate(lyrics["units"]):
        unit["text"] = text[:2] if not i else text[2:]
        unit.pop("pronunciation")
        unit["phonetics"] = [dict(alphabet="ipa", language="es", symbols=phones[i*2:i*2+2])]
    lyrics["units"][0]["phonetics"].append(dict(alphabet="ipa", language="es", symbols=["o"]))
    for track, seq in zip(score["tracks"], (phones, ["o"]), strict=True):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for e, symbol in zip(events, seq, strict=True):
            e["symbol"] = symbol
    return encode(score)


def route(singer):
    opts = cast(singer)
    opts["default"] += ["--velar-k", "--tap-r", "--trill-r"]
    opts["language_policies"] = {
        v: dict(singerBinding=deepcopy(pin), ipaByLanguage={"es": ["k","o","ɾ","r"] if v=="voice.lead" else ["o"]})
        for v,pin in opts["singer_bindings"].items()}
    return opts


def initial(root):
    root.mkdir(parents=True, exist_ok=False)
    for name in ("extended","compact"):
        for text in ("coro","corro"):
            raw = word(text)
            (root/(text+".ostf")).write_bytes(raw)
            run(raw, root/(name+"-"+text), strict=True, mix=True, **route(name))
            print(name,text,flush=True)


def verify(root):
    from continuous import PROFILES
    import wave
    for name in ("compact","extended"):
        labels = [name+"-"+t for t in ("coro","corro")]
        samples = matched(root, labels)
        assert previous(root/labels[0],1)[1] == previous(root/labels[1],1)[1]
        for label, x in samples.items():
            job, pcm, states = previous(root/label,0)
            event = job["phonemes"][2]
            origin = job["pcm"]["startFrame"]
            start = event["startFrame"]-origin
            assert event["endFrame"]-event["startFrame"] == 6000
            levels = [rms(x[start+48*i:start+48*(i+6)]) for i in range(120)]
            low = [v < .46*max(levels) for v in levels]
            dips = sum(b and not a for a,b in zip([False]+low, low))
            hz = pitch(x,start+10800)
            print(label, dips, hz, flush=True)
            assert dips == (4 if label.endswith("corro") else 1) and abs(hz-349.23)<.6
            if event["symbol"] == "r":
                for i in (2,3):
                    frame = job["phonemes"][i]["startFrame"]
                    split = frame-origin
                    shape = dict(job["pcm"],startFrame=frame,frameCount=job["pcm"]["frameCount"]-split)
                    suffix = dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:])
                    answer = render(suffix, job["capabilities"], PROFILES[name])
                    assert base64.b64decode(answer["audio"]) == pcm[2*split:]
                    assert answer["checkpoints"] == states[i:]
        with wave.open(str(root/(name+"-ab.wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for i,label in enumerate(labels):
                with wave.open(str(root/(label+".wav"))) as f:
                    if i:
                        out.writeframes(bytes(24000))
                    out.writeframes(f.readframes(f.getnframes()))


def guards(root):
    for reason, error in (("short",ValueError),("language",SingerLanguageError),
                          ("model",SingerBindingError),("version",SingerBindingError),
                          ("engine",UnsupportedPhonemes)):
        opts = route("extended")
        lead = "voice.lead"
        pin = opts["singer_bindings"][lead]
        policy = opts["language_policies"][lead]
        if reason == "language":
            policy["ipaByLanguage"]["es"].remove("r")
        if reason == "version":
            pin["singer"]["version"] = "2"
        if reason == "model":
            pin["model"] = dict(id="missing",version="2",sha256="a"*64)
        if reason == "engine":
            opts["default"].remove("--trill-r")
            del opts["language_policies"]
        policy["singerBinding"] = deepcopy(pin)
        try:
            run(word("corro",46 if reason=="short" else 120), root/"denied", strict=True, **opts)
        except error as exc:
            if reason == "short":
                assert "s.next" in str(exc) and "2304" in str(exc),exc
            print(reason, str(exc)[:85], flush=True)
        else:
            raise AssertionError(reason)
        assert not (root/"denied").exists()


def notation(root):
    from timed_notation import transcribe
    from xsampa_host import render as bounce
    for name in ("compact","extended"):
        for text in ("coro","corro"):
            label = name+"-"+text
            score, issues = transcribe(json.loads(word(text)), ["unit.sa","unit.su"],"ipa","xsampa")
            assert not issues
            out = root/(label+"-xs")
            _, audit = bounce(encode(score),out,**route(name))
            assert not audit["diagnostics"] and len(audit["conversions"]) == 5
            for f in ("0.wav","1.wav","mix.wav"):
                assert (out/f).read_bytes() == (root/label/f).read_bytes()
            print(label,"X-SAMPA PCM PASS",flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    initial(root)
    verify(root)
    guards(root)
    notation(root)
