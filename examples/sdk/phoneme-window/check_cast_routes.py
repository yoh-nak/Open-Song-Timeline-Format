"""Two independent local registrations, saved assignments and a region bounce."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
import wave
from unittest.mock import patch

from check_formant_bank import BANK, PIN, cast, fixture, render, bank_route
from cast_routes import FileBank, MissingRoute, resolve_cast
from xsampa_host import render_score_region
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
    # Resolve one file per alias without conflating separate registrations
    # that happen to share bytes. A new request must recheck availability.
    shared = deepcopy(doc)
    shared["voices"][lower] = deepcopy(shared["voices"][lead])
    same = json.dumps(shared).encode()
    absent = root / "not-installed.json"
    files = {"alto": FileBank(local, registry["alto"][1]),
             "copy": FileBank(absent, registry["alto"][1])}
    with patch("cast_routes.bank_route", wraps=bank_route) as calls:
        resolved = resolve_cast(raw, same, files)
        assert calls.call_count == 1
        assert resolved["routes"][lead] is not resolved["routes"][lower]
        shared["voices"][lower]["route"] = "copy"
        separate = json.dumps(shared).encode()
        try:
            resolve_cast(raw, separate, files)
        except MissingRoute as error:
            assert error.missing_banks == (lower,)
        else:
            raise AssertionError("missing alias resolved from another path")
        assert calls.call_count == 3
        absent.write_bytes(BANK.read_bytes())
        resolve_cast(raw, separate, files)
        assert calls.call_count == 5
        shared["voices"][lower] = deepcopy(shared["voices"][lead])
        shared["voices"][lower]["binding"]["singer"]["version"] = "different"
        try:
            resolve_cast(raw, json.dumps(shared).encode(), files)
        except ValueError as error:
            assert lower in str(error), error
        else:
            raise AssertionError("second singer binding skipped")
    print("PASS shared route read once, separate same-digest paths rechecked, second binding checked")
    saved = json.dumps(doc).encode()
    (root/"cast.json").write_bytes(saved)
    (root/"source.ostf").write_bytes(raw)
    options = resolve_cast(raw, (root/"cast.json").read_bytes(), registry)
    assert str(local.resolve()) in options["routes"][lead]
    with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
        for bad in (saved.replace(b'"alto"', b'"missing"'),
                    saved.replace(PIN.encode(), b"0"*64),
                    saved.replace(b'"format":', b'"format":"duplicate","format":', 1),
                    saved.replace(b'"route":', b'"argv":["untrusted"],"route":', 1),
                    saved.replace(doc["sourceSha256"].encode(), b"0"*64),
                    json.dumps(dict(doc, voices={lead: doc["voices"][lead]})).encode()):
            try:
                render(raw, root/"bad", **resolve_cast(raw, bad, registry), start_frame=12000)
            except ValueError:
                pass
            else:
                raise AssertionError("accepted invalid cast")
        assert not calls.called and not (root/"bad").exists()
        wrong = deepcopy(registry)
        wrong["alto"] = (profile["default"], registry["alto"][1])
        try:
            render(raw, root/"bad", **resolve_cast(raw, saved, wrong), start_frame=12000)
        except negotiate.SingerBindingError as exc:
            assert "singer-identity-mismatch" in str(exc)
        else:
            raise AssertionError("accepted wrong live singer")
        assert calls.called and all(c.args[1]["operation"]=="capabilities" for c in calls.call_args_list)
        assert not (root/"bad").exists()
    print("PASS six rejected casts and live singer mismatch", flush=True)
    args = dict(start_frame=12000, **edits)
    render(raw, root/"original", **profile, **args)
    reports, audit = render(raw, root/"switch", reuse=root/"original", **options, **args)
    assert [r["mode"] for r in reports] == ["full", "reused"]
    assert audit["singerBindings"] == options["singer_bindings"]
    for name in ("0.wav", "1.wav", "mix.wav"):
        assert ((root/"switch"/name).read_bytes()==(root/"original"/name).read_bytes()) == (name=="1.wav")
    region, trace = render_score_region(raw, start=104000, end=116000, **options, **args)
    with wave.open(str(root/"switch"/"mix.wav")) as f:
        f.setpos(104000-12000)
        assert f.readframes(12000)==region["mix"]
    assert trace["singerBindings"] == audit["singerBindings"]
    print("PASS relocated bank, unchanged chorus, 12000-frame mix with pitch and boundary edits")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
