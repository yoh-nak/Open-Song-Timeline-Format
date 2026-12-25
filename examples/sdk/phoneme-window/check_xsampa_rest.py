"""Fixed host origin across isolated and combined articulation edits."""
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import wave

from check_xsampa_host import HOST, render
import negotiate


def samples(path):
    with wave.open(str(path)) as w:
        assert w.getparams()[:4] == (1, 2, 48000, 208080)
        return struct.unpack("<208080h", w.readframes(208080))


def verify(root):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    clip = score["tracks"][0]["clips"][0]
    clip["notes"][1]["duration"] = 840
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    phones[2].update(duration=840, alphabet="xsampa", symbol="A")
    phones[3].update(start=1840, duration=80, alphabet="xsampa", symbol="s")
    score["timeline"]["tempoChanges"][1]["at"] = 2736
    source = json.dumps(score).encode()
    origin = 12000
    lead = "voice.lead"
    release = dict(voiceId=lead, releaseId="a.lead.1", fromTick=2760, toTick=2720)
    onset = dict(voiceId=lead, eventId="s.lead.2", fromTick=2800, toTick=2752)
    edits = dict(version=3, sourceSha256=sha256(source).hexdigest(), startFrame=origin,
                 moves=[release, onset])
    cmd = [sys.executable, "-B", str(HOST/"continuous.py"), "--singer"]
    options = ["extended", "--glottal", "--phrase-dynamics", "--soft-ending",
               "--breath-release", "--gradual-release", "--breath-tail", "--early-breath-tail",
               "--rest-dynamics", "--short-rest", "--brief-gap-release"]

    def run(name, changes=None, start=origin, **kwargs):
        return render(source, root/name, cmd+options, {"voice.lower": cmd+["compact-wide"]},
                      boundaries=changes, start_frame=start, **kwargs)

    with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
        for changes, start in [(edits, 12001), (edits, True), (None, 21001),
                               (dict(edits, moves=[onset]), origin),
                               (dict(edits, moves=[release, dict(onset, toTick=2720)]), origin)]:
            try:
                run("invalid", changes, start)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid placement or closed rest")
        assert not calls.called and not (root/"invalid").exists()

    _, base = run("base")
    run("auto", start=None)
    for stem in ("0.wav", "1.wav", "mix.wav"):
        with wave.open(str(root/"auto"/stem)) as stream:
            natural = stream.readframes(stream.getnframes())
        with wave.open(str(root/"base"/stem)) as stream:
            padded = stream.readframes(stream.getnframes())
        assert padded == bytes(9000*2) + natural, stem
    _, earlier = run("release", dict(edits, moves=[release]), reuse=root/"base")
    _, preview = run("dry", dict(edits, moves=[onset, release]), inspect_only=True)
    rows, both = run("both", edits, reuse=root/"release")
    _, fresh = run("fresh", edits, start=None)
    assert [r["mode"] for r in rows] == ["full", "reused"]
    assert not (root/"dry").exists() and preview == both == fresh
    assert both == json.loads((root/"both/notation.json").read_bytes())
    assert both["boundaryMoves"][0]["gapFrames"] == 1200
    assert base["outputByVoice"] == earlier["outputByVoice"] == both["outputByVoice"]
    for shape in base["outputByVoice"].values():
        assert (shape["startFrame"], shape["frameCount"]) == (origin, 208080)
    for file in ("0.wav", "1.wav", "mix.wav"):
        assert (root/"both"/file).read_bytes() == (root/"fresh"/file).read_bytes()
    for name, end, pickup in [("base", 69600, 71600), ("release", 68000, 71600),
                              ("both", 68000, 69200)]:
        job = json.loads((root/name/"0.request.json").read_bytes())
        vowel, consonant, following = job["phonemes"][2:5]
        assert (vowel["endFrame"], consonant["startFrame"], consonant["endFrame"],
                following["startFrame"]) == (end, pickup, 75600, 75600)
        assert (vowel["symbol"], consonant["symbol"]) == ("ɑ", "s")
        audio = samples(root/name/"0.wav")
        assert not any(audio[:21000-origin]) and any(audio[end-origin-480:end-origin])
        assert not any(audio[end-origin:pickup-origin]) and audio[pickup-origin]
        assert (root/name/"1.wav").read_bytes() == (root/"base/1.wav").read_bytes()
        assert any(samples(root/name/"1.wav")[end-origin:pickup-origin])
        mix = samples(root/name/"mix.wav")
        gain = 2200 / math.sqrt(sum(x*x for x in mix)/len(mix))
        matched = [round(x*gain) for x in mix]
        with wave.open(str(root/(name+"-matched.wav")), "wb") as w:
            w.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            w.writeframes(struct.pack("<208080h", *matched))
        print(name, "silent lead frames", pickup-end, "peak", max(map(abs,matched)))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
