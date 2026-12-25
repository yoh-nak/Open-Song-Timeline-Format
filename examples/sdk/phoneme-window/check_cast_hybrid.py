"""Verify partial availability in both directions against a fresh two-voice render."""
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
from cast_routes import FileBank



def reject_stale_request(root, archive, source, saved, unavailable, settings):
    with ZipFile(archive) as z:
        files = {name:z.read(name) for name in z.namelist()}
    clock = json.loads(files["assets/clock.json"])
    clock["stems"][0]["requestId"] = "0"*64
    raw = json.dumps(clock).encode()
    files["assets/clock.json"] = raw
    manifest = json.loads(files["manifest.json"])
    row = next(a for a in manifest["assets"] if a["id"] == "clock")
    row.update(sizeBytes=len(raw), sha256=sha256(raw).hexdigest())
    files["manifest.json"] = json.dumps(manifest).encode()
    path = root/"stale.ostfp"
    with ZipFile(path, "x") as z:
        for name, data in files.items():
            z.writestr(name, data)
    with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
        try:
            bounce(source, saved, unavailable, 104000, 116000, project=path,
                   approved=sha256(path.read_bytes()).hexdigest(), hybrid=True, **settings)
        except ValueError as exc:
            assert "stored cast request mismatch" in str(exc), exc
        else:
            raise AssertionError("stale request accepted")
        assert [c.args[1]["operation"] for c in calls.call_args_list] == ["capabilities"]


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
    archive = root/"cast.ostfp"
    digest = deliver(archive, source, saved, routes, include_stems=True, **settings)

    def take(registry, start=12000, end=252480, pin=digest):
        return bounce(source, saved, registry, start, end, project=archive, approved=pin,
                      hybrid=True, **settings)

    live = take(routes)
    assert live["mode"] == "live"
    with ZipFile(archive) as z:
        assert live["mix"] == z.read("assets/mix.wav")[44:]
    assert take({})["mix"] == live["mix"]
    for alias, active, absent in (("alto", lead, lower), ("full", lower, lead)):
        with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
            result = take({alias:routes[alias]})
            assert result["voiceModes"] == {active:"live", absent:"stored"}
            assert result["mode"] == "hybrid" and result["mix"] == live["mix"]
            assert result["unregistered"] == [absent]
            assert [c.args[1]["voice"]["id"] for c in calls.call_args_list
                    if c.args[1]["operation"] != "capabilities"] == [active]
    unavailable = dict(routes, alto=FileBank(root/"absent.json", pin))
    part = take(unavailable, 104000, 116000)
    assert part["missingBanks"] == [lead] and part["mix"] == live["mix"][184000:208000]

    # Deliberately perturb one valid live PCM sample. A replay-only path would
    # pass the equal-waveform comparisons but fail to propagate this delta.
    exchange = negotiate.exchange
    with ZipFile(archive) as z:
        lower_pcm = z.read("assets/stem.1.wav")[44:]
    offset = next(i for i, (x,) in enumerate(struct.iter_unpack("<h", lower_pcm)) if 0 < abs(x) < 20000)
    def change_one(command, request):
        reply = exchange(command, request)
        if request["operation"] != "capabilities":
            pcm = bytearray(base64.b64decode(reply["audio"]))
            value, = struct.unpack_from("<h", pcm, 2*offset)
            struct.pack_into("<h", pcm, 2*offset, value+20)
            reply["audio"] = base64.b64encode(pcm).decode()
        return reply
    with patch("negotiate.exchange", side_effect=change_one):
        changed = take(unavailable, 12000+offset, 12002+offset)
    first, second = struct.unpack_from("<hh", live["mix"], 2*offset)
    assert changed["mix"] == struct.pack("<hh", first+10, second)
    with patch("negotiate.exchange", side_effect=AssertionError("unverified project")):
        try:
            take(unavailable, pin="0"*64)
        except ValueError:
            pass
        else:
            raise AssertionError("accepted stale archive")
    reject_stale_request(root, archive, source, saved, unavailable, settings)
    print("PASS both 240480-frame directions, 12000-frame bank absence, live delta, stale pin and request")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
