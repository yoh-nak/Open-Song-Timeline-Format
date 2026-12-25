"""Mixed notation, ranked vowels and a consonant crossing a tempo change."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import wave

from check_xsampa_host import HOST, events, prepare, render
import negotiate


def verify(root):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    score["timeline"]["tempoChanges"][1]["at"] = 2700
    unit = score["lyrics"]["units"][2]
    unit["phonetics"].extend(dict(alphabet="ipa", language="es", symbols=["s", v])
                             for v in ("y", "a"))
    for event in events(score):
        if event["id"] in ("s.lead.2", "a.lead.2", "a.lead.3", "a.lead.4"):
            event.update(alphabet="xsampa", symbol={"ɛ": "E"}.get(event["symbol"], event["symbol"]))
    source = json.dumps(score).encode()
    projected, _ = prepare(source)
    move = dict(voiceId="voice.lead", left="a.lead.1", right="s.lead.2", fromTick=2760, toTick=2640)
    changes = dict(version=1, sourceSha256=sha256(source).hexdigest(), moves=[move])
    row = dict(voiceId="voice.lead", unitId="u.2", language="es",
               eventIds=["s.lead.2", "a.lead.2"], sourceSymbols=["s", "i"],
               candidates=[["s", "y"], ["s", "a"]])
    policy = {"voice.lead": json.dumps(dict(format="ipa-choice/5", choices=[row])).encode()}
    cmd = [sys.executable, "-B", str(HOST/"continuous.py"), "--singer"]
    opts = dict(default=cmd+["compact"], routes={"voice.lower": cmd+["extended"]},
                ipa_map=(HOST/"compact.json").read_bytes())

    def run(name, **extra):
        return render(source, root/name, **opts, **extra)

    with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
        for bad in [dict(changes, sourceSha256=sha256(projected).hexdigest()),
                    dict(changes, moves=[dict(move, toTick=2880)]),
                    dict(changes, moves=[dict(move, voiceId="voice.lower")])]:
            try:
                run("bad", boundaries=bad)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid boundary accepted")
        assert not calls.called and not (root/"bad").exists()

    run("original")
    args = dict(voice_choices=policy)
    vowel, _ = run("vowel", reuse=root/"original", **args)
    assert [r["mode"] for r in vowel] == ["partial", "reused"]
    run("vowel-fresh", **args)
    for name in ("0.wav", "1.wav", "mix.wav"):
        assert (root/"vowel"/name).read_bytes() == (root/"vowel-fresh"/name).read_bytes()
    args["boundaries"] = changes
    _, preview = run("dry", inspect_only=True, **args)
    assert not (root/"dry").exists()
    reports, audit = run("moved", reuse=root/"vowel", **args)
    assert audit == preview == json.loads((root/"moved/notation.json").read_bytes())
    assert audit["projectedSha256"] == sha256(projected).hexdigest()
    assert changes["sourceSha256"] == audit["sourceSha256"] == sha256(source).hexdigest()
    assert audit["boundaryMoves"] == [dict(voiceId="voice.lead", eventId="s.lead.2",
                                           fromTick=2760, toTick=2640, fromFrame=70500, toFrame=66000)]
    assert [(d["requested"], d["candidateRank"], d["startFrame"], d["endFrame"])
            for d in audit["selections"]] == [("s", 2, 66000, 76500), ("a", 2, 76500, 124500)]
    assert [r["mode"] for r in reports] == ["full", "reused"]
    run("fresh", **args)
    for name in ("0.wav", "1.wav", "mix.wav"):
        assert (root/"moved"/name).read_bytes() == (root/"fresh"/name).read_bytes()
    jobs = [json.loads((root/d/"0.request.json").read_bytes()) for d in ("original", "vowel", "moved")]
    assert jobs[-1]["sourceSha256"] == audit["renderSourceSha256"]
    for key in ("units", "notes", "pitchCurves", "pcm"):
        assert jobs[0][key] == jobs[1][key] == jobs[2][key]
    for a, b, c in zip(*(job["phonemes"] for job in jobs), strict=True):
        assert b == (dict(a, symbol="a") if a["id"] == "a.lead.2" else a)
        if b["id"] not in ("a.lead.1", "s.lead.2"):
            assert b == c
    start = jobs[-1]["pcm"]["startFrame"]
    for d in ("original", "vowel", "moved"):
        assert (root/d/"1.wav").read_bytes() == (root/"original/1.wav").read_bytes()
        with wave.open(str(root/d/"0.wav")) as w:
            pcm = w.readframes(w.getnframes())
        for gate in [76500, 124500, 172500]:
            pos = (gate-start)*2
            assert any(pcm[pos-480:pos]) and any(pcm[pos:pos+480])
    with wave.open(str(root/"vowel/0.wav")) as w:
        prior = w.readframes(w.getnframes())
    first = 2*(66000-start)
    assert prior[:first] == pcm[:first] and prior[first:first+2] != pcm[first:first+2]
    print("PASS", vowel[0]["replacedFrames"], vowel[0]["pcmDifference"])


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
