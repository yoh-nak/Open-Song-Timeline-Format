"""Measure unequal latency and release clocks across two offline routes."""
from zipfile import ZipFile
import negotiate
import struct
import base64
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_formant_bank import BANK, PIN, cast, fixture, bank_route
from cast_fallback import bounce, deliver
from cast_routes import FileBank, resolve_cast
from xsampa_host import render



def check(root):
    root.mkdir(parents=True, exist_ok=False)
    source, edits = fixture()
    profile = cast("extended")
    lead, lower = "voice.lead", "voice.lower"
    pin = bank_route(BANK, PIN)[1]
    full = profile["singer_bindings"][lower]
    local = root/"alto.json"
    local.write_bytes(BANK.read_bytes())
    routes = {"alto": FileBank(local, pin), "full": (profile["default"], full)}
    saved = json.dumps(dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                            voices={lead: dict(route="alto", binding=pin),
                                    lower: dict(route="full", binding=full)})).encode()
    settings = dict(start_frame=12000, **edits)
    undelayed = dict(routes)
    delayed = profile["default"] + ["--latency-frames", "317", "--tail-frames", "240"]
    routes["full"] = (delayed, full)
    archive = root/"cast.ostfp"
    observed = []
    exchange = negotiate.exchange

    def measure(command, request):
        reply = exchange(command, request)
        if request["operation"] == "render" and request["voice"]["id"] == lower:
            data = base64.b64decode(reply["audio"], validate=True)
            assert len(data) == 2*(317+240000+240) and not any(data[:634])
            observed.append(data[634:])
        return reply

    with patch("negotiate.exchange", side_effect=measure):
        digest = deliver(archive, source, saved, routes, include_stems=True, **settings)

    def take(registry, start=12000, end=252480, voice=None):
        return bounce(source, saved, registry, start, end, project=archive, approved=digest,
                      hybrid=voice is None, voice_id=voice, **settings)

    with ZipFile(archive) as z:
        clock = json.loads(z.read("assets/clock.json"))
        assert [(s["voiceId"], s["frameCount"], s["capabilities"]["timing"]["latencyFrames"])
                for s in clock["stems"]] == [(lead,240480,0), (lower,240240,317)]
        a,b,mix = [z.read(f"assets/{key}.wav")[44:] for key in ("stem.0","stem.1","mix")]
    assert observed == [b]
    baseline = take(undelayed, voice=lower)["audio"]
    assert b[:480000] == baseline[:480000]
    first = 12000+next(i for i,(x,) in enumerate(struct.iter_unpack("<h", b)) if x)
    print("first nonzero frame", first, flush=True)
    assert any(b[480000:]) and any(a[len(b):])
    assert b[-2:] == bytes(2)
    assert all(x//2 == y for (x,), (y,) in zip(struct.iter_unpack("<h", a[len(b):]),
                                              struct.iter_unpack("<h", mix[len(b):]), strict=True))
    for alias in ("alto", "full"):
        result = take({alias:routes[alias]})
        assert result["mode"] == "hybrid" and result["mix"] == mix
    for registry in (routes, {}):
        solo = take(registry, 251999, 252480, lower)
        assert solo["audio"] == b[479998:] + bytes(480)
    for start, end in ((first-1,first+2), (252239,252241), (252240,252480)):
        assert take({"full":routes["full"]}, start, end)["mix"] == mix[2*(start-12000):2*(end-12000)]
    try:
        take({"full":undelayed["full"]})
    except ValueError as exc:
        assert "mismatch" in str(exc)
    else:
        raise AssertionError("different timing accepted")
    check_pickup(root, source, saved, routes, settings, a)
    print("PASS 317-frame delay, 240/480 tails, unchanged body, both mixes, solo padding, stale clock")


def check_pickup(root, source, saved, routes, settings, reference):
    # Independent project with a longer release on the voice carrying pickup /s/.
    cmd, binding = bank_route(root/"alto.json", PIN)
    lead = "voice.lead"
    profile = (cmd + ["--latency-frames", "997", "--tail-frames", "960"], binding)
    archive = root/"pickup.ostfp"
    digest = deliver(archive, source, saved, dict(routes, alto=profile),
                     include_stems=True, **settings)
    with ZipFile(archive) as z:
        a = z.read("assets/stem.0.wav")[44:]
        mix = z.read("assets/mix.wav")[44:]
    assert len(a) == len(mix) == 2*240960 and a[:480000] == reference[:480000]
    assert not any(a[:18000]) and any(a[18000:18002])
    assert any(a[2*(102000-12000):2*(102001-12000)])
    assert a[-2:] == bytes(2)
    for alias, route, start, end in (("alto", profile, 20999, 24001),
                                     ("full", routes["full"], 101999, 109201)):
        r = bounce(source, saved, {alias:route}, start, end, project=archive,
                   approved=digest, hybrid=True, **settings)
        assert r["mode"] == "hybrid"
        assert r["voiceModes"][lead] == ("live" if alias == "alto" else "stored")
        assert r["mix"] == mix[2*(start-12000):2*(end-12000)]
    options = resolve_cast(source, saved, dict(routes, alto=profile))
    render(source, root/"prior", **options, start_frame=settings["start_frame"])
    reports, _ = render(source, root/"edit", **options, **settings, reuse=root/"prior")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    with ZipFile(archive) as z:
        for output, asset in (("0", "stem.0"), ("1", "stem.1"), ("mix", "mix")):
            assert (root/"edit"/(output+".wav")).read_bytes() == z.read("assets/"+asset+".wav")
    print("PASS delayed partial edit and reused chorus")
    print("PASS 997-frame lead delay, pickups 21000/102000, 960-frame release")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
