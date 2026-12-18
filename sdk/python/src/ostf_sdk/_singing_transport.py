"""Opt-in offline process draft. The score projection remains the 0.1 subset."""
import base64
import hashlib
import json

from ._offline_singing import _accept, _require

_VERSION = "offline-singing/0.2"
_END_PITCH = "hold-last-frame/1"


def _end_pitch_request(request):
    """Only negotiate for a curved note crossed by one timed phoneme."""
    curves = {c["targetNoteId"] for c in request["pitchCurves"]}
    ends = {n["id"]: n["endFrame"] for n in request["notes"] if n["id"] in curves}
    for event in request["phonemes"]:
        end = ends.get(event["resolvedNoteId"])
        if end is not None and event["startFrame"] < end < event["endFrame"]:
            return dict(request, endPitch=_END_PITCH)
    return request


def _wire(value):
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def _prepare(request, caps, strict=False):
    _require(caps["protocol"] == _VERSION and caps["operation"] == "capabilities", "protocol mismatch")
    _require(isinstance(caps["engineId"], str) and caps["engineId"], "missing engine ID")
    if "endPitch" in request:
        modes = caps.get("endPitchModes")
        _require(request["endPitch"] == _END_PITCH and isinstance(modes, list) and _END_PITCH in modes,
                 f'{request["voice"]["id"]}: engine does not support {_END_PITCH}')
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
    _require(reply.get("endPitch") == job.get("endPitch"), "end pitch acknowledgement mismatch")
    raw = base64.b64decode(reply["audio"], validate=True)
    start = 2 * timing["latencyFrames"]
    stop = start + 2 * job["pcm"]["frameCount"]
    _require(len(raw) == stop + 2 * timing["tailFrames"], "wrong engine buffer length")
    _require(not any(raw[:start]), "non-silent latency prefix")
    body = raw[start:stop]
    _accept(job, dict(reply, audio=base64.b64encode(body).decode()))
    return raw[start:]
