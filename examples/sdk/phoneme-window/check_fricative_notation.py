"""Check one-token X-SAMPA fricatives with two externally selected singers."""
import json
from pathlib import Path
import sys
import wave
import struct
import math

from check_xsampa_host import HOST, events, render, UnsupportedPhonemes
from timed_notation import transcribe


def check(root):
    score = json.loads((HOST / "mixed.ostf").read_bytes())
    lead = events(score)
    lead[0]["symbol"], lead[3]["symbol"] = "ɸ", "ɕ"
    units = [u["id"] for u in score["lyrics"]["units"]]
    xs, errors = transcribe(score, units, "ipa", "xsampa")
    assert not errors and xs["lyrics"] == score["lyrics"]
    assert [events(xs)[i]["symbol"] for i in (0, 3)] == ["p\\", "s\\"]
    assert transcribe(xs, units, "xsampa", "ipa") == (score, [])
    source = json.dumps(xs).encode()
    cmd = [sys.executable, "-B", str(HOST / "continuous.py"), "--singer"]
    routes = {"voice.lower": cmd + ["extended"]}
    try:
        render(source, root/"blocked", cmd + ["extended"], routes, inspect_only=True)
    except UnsupportedPhonemes as exc:
        assert exc.report["blockedVoiceCount"] == 1
        assert exc.report["unsupportedEventCount"] == 2
        assert not (root/"blocked").exists()
        assert [(v["voiceId"], e["eventId"], e["symbol"])
                for v in exc.report["voices"] for e in v["unsupported"]] == [
                    ("voice.lead", "s.lead", "ɸ"), ("voice.lead", "s.lead.2", "ɕ")]
    else:
        raise AssertionError("unavailable fricatives accepted")
    previous = None
    for singer in ("extended", "compact-wide"):
        engine = cmd + [singer, "--glottal", "--bilabial", "--fricative-sh"]
        ipa, out = root/(singer+"-ipa"), root/singer
        render(json.dumps(score).encode(), ipa, engine, routes)
        reports, audit = render(source, out, engine, routes, reuse=previous)
        assert len(audit["conversions"]) == 12 and not audit["diagnostics"]
        for name in ("0.wav", "1.wav", "mix.wav"):
            assert (ipa/name).read_bytes() == (out/name).read_bytes()
        if previous:
            assert [r["mode"] for r in reports] == ["full", "reused"]
            assert (previous/"0.wav").read_bytes() != (out/"0.wav").read_bytes()
            assert (previous/"1.wav").read_bytes() == (out/"1.wav").read_bytes()
        request = json.loads((out/"0.request.json").read_bytes())
        with wave.open(str(out/"0.wav")) as wav:
            assert wav.getframerate() == 48000 and wav.getnchannels() == 1
            for i in (0, 3):
                phone = request["phonemes"][i]
                wav.setpos(phone["startFrame"] - request["pcm"]["startFrame"])
                assert any(wav.readframes(phone["endFrame"] - phone["startFrame"]))
                print(singer, phone["symbol"], phone["startFrame"], phone["endFrame"], flush=True)
            wav.rewind()
            pcm = struct.unpack(f"<{wav.getnframes()}h", wav.readframes(wav.getnframes()))
            gain = 2000 / math.sqrt(sum(x*x for x in pcm) / len(pcm))
            matched = [round(x*gain) for x in pcm]
            assert max(map(abs, matched)) < 32768
            with wave.open(str(root/(singer+"-matched.wav")), "wb") as demo:
                demo.setparams(wav.getparams())
                demo.writeframes(struct.pack(f"<{len(matched)}h", *matched))
            print("matched", len(matched), max(map(abs, matched)), flush=True)
        previous = out


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
