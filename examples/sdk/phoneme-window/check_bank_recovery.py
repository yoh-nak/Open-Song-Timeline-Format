"""Reopen a registered voicebank for every offline bounce, including after recovery."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_formant_bank import BANK, PIN, cast, fixture, bank_route, revised
from cast_fallback import bounce, deliver
from cast_routes import FileBank
from negotiate import SingerBindingError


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
    digest = deliver(archive, source, saved, routes, **settings)

    def take(registry, approved=digest):
        return bounce(source, saved, registry, 104000, 116000,
                      project=archive, approved=approved, **settings)

    def reject(registry, error, message, approved=digest):
        try:
            take(registry, approved)
        except error as exc:
            assert message in str(exc), exc
        else:
            raise AssertionError("unexpected playback")

    # This test owns both files inside the newly created output folder.
    offline = root/"offline.json"
    assert local.resolve().parent == offline.resolve().parent == root.resolve()
    local.rename(offline)
    with patch("negotiate.exchange", side_effect=AssertionError("unexpected engine call")):
        stored = take(routes)
        assert stored["mode"] == "stored" and stored["missingBanks"] == [lead]
        assert stored["unregistered"] == [] and any(stored["mix"])
        both = take({"alto": routes["alto"]})
        assert both["missingBanks"] == [lead] and both["unregistered"] == [lower]
        assert both["mix"] == stored["mix"]
        reject(routes, ValueError, "unconfirmed", "0"*64)
        stale = deepcopy(pin)
        stale["voicebank"]["version"] = "2"
        reject(dict(routes, alto=FileBank(local, stale)), SingerBindingError, "identity-mismatch")
        reject(dict(routes, full=bank_route(BANK, PIN)), SingerBindingError, "identity-mismatch")
        changed = root/"changed.json"
        changed.write_bytes(revised())
        reject(dict(routes, alto=FileBank(changed, pin)), ValueError, "digest mismatch")
        with patch("formant_bank.Path.open", side_effect=PermissionError("test")):
            reject(routes, ValueError, "voicebank unavailable")
    offline.rename(local)
    # A restored file must use the live route even with no valid archive pin.
    restored = take(routes, None)
    assert restored["mode"] == "live"
    assert len(restored["mix"]) == 24000 and restored["mix"] == stored["mix"]
    print("PASS missing bank, mixed absence, five refusals, exact 12000-frame recovery")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
