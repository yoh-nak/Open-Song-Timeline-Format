"""Opt-in offline process draft. The score projection remains the 0.1 subset."""
import base64
import hashlib
import json

from ._offline_singing import _accept, _require

_VERSION = "offline-singing/0.2"


def _wire(value):
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def _prepare(request, caps, strict=False):
    _require(caps["protocol"] == _VERSION and caps["operation"] == "capabilities", "protocol mismatch")
    _require(isinstance(caps["engineId"], str) and caps["engineId"], "missing engine ID")
    shape = request["pcm"]
    expected = {k: shape[k] for k in ("rateHz", "channels", "format")}
    _require(any(_wire(fmt) == _wire(expected) for fmt in caps["formats"]), "incompatible PCM")
    timing = caps["timing"]
    _require(set(timing) == {"latencyFrames", "lookaheadFrames", "tailFrames"} and
             all(type(n) is int and 0 <= n <= shape["rateHz"] * 2 for n in timing.values()),
             "invalid timing")
    _require(shape["startFrame"] + shape["frameCount"] + timing["tailFrames"] <= 2**53-1,
             "tail exceeds exact frame range")
    inventory = caps["supportedIPA"]
    _require(isinstance(inventory, list) and all(isinstance(s, str) and s for s in inventory)
             and len(set(inventory)) == len(inventory), "invalid IPA inventory")
    missing = [dict(eventId=e["id"], alphabet=e["alphabet"], symbol=e["symbol"])
               for e in request["phonemes"] if e["alphabet"] != "ipa" or e["symbol"] not in inventory]
    if strict and missing:
        raise ValueError(f'{request["voice"]["id"]}: unsupported phonemes {missing}')
    job = dict(request, protocol=_VERSION, operation="render", capabilities=caps, unsupported=missing)
    del job["requestId"]
    job["requestId"] = hashlib.sha256(_wire(job)).hexdigest()
    return job


def _place(job, reply):
    caps = job["capabilities"]
    timing = caps["timing"]
    _require(reply["engineId"] == caps["engineId"] and reply["supportedIPA"] == caps["supportedIPA"]
             and _wire(reply["timing"]) == _wire(timing) and _wire(reply["pcm"]) == _wire(job["pcm"]),
             "engine contract changed")
    raw = base64.b64decode(reply["audio"], validate=True)
    start = 2 * timing["latencyFrames"]
    stop = start + 2 * job["pcm"]["frameCount"]
    _require(len(raw) == stop + 2 * timing["tailFrames"], "wrong engine buffer length")
    _require(not any(raw[:start]), "non-silent latency prefix")
    body = raw[start:stop]
    _accept(job, dict(reply, audio=base64.b64encode(body).decode()))
    return raw[start:]
