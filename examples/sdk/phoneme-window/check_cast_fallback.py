"""Compare offline-cast/1 live PCM with independent OSTFP playback."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile
from cast_fallback import deliver, bounce
from unittest.mock import patch

from check_formant_bank import BANK, PIN, cast, fixture, bank_route
import negotiate


def check(root):
    root.mkdir(parents=True, exist_ok=False)
    raw, edits = fixture()
    profile = cast("extended")
    local = root / "relocated.json"
    local.write_bytes(BANK.read_bytes())
    registry = {"alto": bank_route(local, PIN),
                "full": (profile["default"], profile["singer_bindings"]["voice.lead"])}
    def choice(key):
        return dict(route=key, binding=registry[key][1])
    lead, lower = "voice.lead", "voice.lower"
    doc = dict(format="offline-cast/1", sourceSha256=sha256(raw).hexdigest(),
               voices={lead: dict(route="alto", binding=bank_route(BANK, PIN)[1]),
                       lower: choice("full")})
    saved = json.dumps(doc).encode()
    (root/"cast.json").write_bytes(saved)
    (root/"source.ostf").write_bytes(raw)
    project = root/"cast.ostfp"
    settings = dict(start_frame=12000, **edits)
    pin = deliver(project, raw, saved, registry, **settings)
    (root/"pin.txt").write_text(pin, encoding="ascii")

    def take(routes, start=104000, end=116000, source=raw, selection=saved,
             file=project, approved=pin, options=settings):
        return bounce(source, selection, routes, start, end, project=file, approved=approved, **options)

    live = take(registry, file=None, approved=None)
    assert live["mode"] == "live" and len(live["mix"]) == 24000 and any(live["mix"])
    with patch("negotiate.exchange", side_effect=AssertionError("engine contacted")):
        for routes in ({}, {"full": registry["full"]}):
            stored = take(routes)
            assert stored["mode"] == "stored" and stored["mix"] == live["mix"]
            assert "voice.lead" in stored["reason"]
        try:
            take({"full": registry["alto"]})
        except negotiate.SingerBindingError:
            pass
        else:
            raise AssertionError("later pin mismatch hidden by missing lead")
        with ZipFile(project) as archive:
            pcm = archive.read("assets/mix.wav")[44:]
            for start, end in ((12000,12001), (23999,24001), (252000,252480)):
                assert take({}, start, end)["mix"] == pcm[2*(start-12000):2*(end-12000)]
            broken = root/"broken.ostfp"
            with ZipFile(broken, "w") as out:
                for name in archive.namelist():
                    data = archive.read(name)
                    if name == "assets/mix.wav":
                        data = data[:-1] + bytes([data[-1]^1])
                    out.writestr(name, data)
        changed = deepcopy(settings)
        changed["pitch_edit"]["cents"] += 1
        try:
            bounce(raw, saved, {}, 104000, 116000, project=project, approved=pin,
                   voice_id=lead, **settings)
        except ValueError as exc:
            assert "unconfirmed" in str(exc)
        else:
            raise AssertionError("mix returned as an isolated voice")
        for bad in (dict(approved="0"*64), dict(options=changed), dict(source=raw+b" "),
                    dict(selection=saved+b" "), dict(start=11999), dict(end=252481),
                    dict(file=broken, approved=sha256(broken.read_bytes()).hexdigest())):
            try:
                take({}, **bad)
            except ValueError:
                pass
            else:
                raise AssertionError("stale or unverified mix accepted")
    wrong = dict(registry, alto=(profile["default"], registry["alto"][1]))
    try:
        take(wrong)
    except negotiate.SingerBindingError:
        pass
    else:
        raise AssertionError("live mismatch hidden")
    print("PASS live vs stored 12000 frames, three edge slices, seven refusals, local and live mismatches")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
