"""Offline alignment of receiver observations. Never adjusts a watchdog clock."""
from fractions import Fraction
import re

from device_receiver import MAX_STEPS, Receiver, decode_packet

MAX_US = 2**53 - 1
MAX_PPM = 1000
RESIDUAL_US = 250
ID = r"[A-Za-z][A-Za-z0-9_-]{0,31}"


def description():
    return {
        "available": True, "maturity": "Experimental", "api": "osc-clock/1", "abi": None,
        "device": "virtual receivers", "clock": "integer microseconds",
        "input": {"devices": "array of {id, epoch, anchors, frames}",
                  "anchors": "ordered {hostUs, localUs}, host starts at zero, shared end",
                  "frames": "ordered {localUs, osc} with optional cue for matching note edges"},
        "limits": {"devices": [2, 8], "idAndCue": ID, "anchorsPerDevice": [3, 32],
                   "maxTotalFrames": MAX_STEPS, "maxLocalUs": MAX_US,
                   "durationUs": [1000000, 60000000], "maxAbsPpm": MAX_PPM,
                   "maxAnchorErrorUs": RESIDUAL_US},
        "output": "clocks, journal on local and host clocks, matched cue spreads in us",
        "scope": "offline affine interpolation only, local watchdog unchanged, no physical sync",
    }


def valid_id(value):
    return isinstance(value, str) and re.fullmatch(ID, value)


def calibration(anchors):
    if not isinstance(anchors, list) or not 3 <= len(anchors) <= 32:
        raise ValueError
    host = local = -1
    for point in anchors:
        if not isinstance(point, dict) or set(point) != {"hostUs", "localUs"}:
            raise ValueError
        h, t = point["hostUs"], point["localUs"]
        if (type(h) is not int or type(t) is not int or not host < h <= 60_000_000
                or not local < t <= MAX_US):
            raise ValueError
        host, local = h, t
    if anchors[0]["hostUs"] != 0 or host < 1_000_000:
        raise ValueError
    origin = anchors[0]["localUs"]
    span = local - origin
    ppm = Fraction((span - host) * 1_000_000, host)
    if abs(ppm) > MAX_PPM:
        raise ValueError

    def project(t):
        return Fraction((t - origin) * host, span)

    error = max(abs(project(p["localUs"]) - p["hostUs"]) for p in anchors[1:-1])
    if error > RESIDUAL_US:
        raise ValueError
    return origin, local, host, project, dict(originUs=origin, driftPpm=float(ppm),
                                              maxAnchorErrorUs=float(error))


def align(args):
    devices = args.get("devices")
    if set(args) != {"devices"} or not isinstance(devices, list) or not 2 <= len(devices) <= 8:
        raise ValueError
    clocks, cues, journal = {}, {}, []
    total = duration = 0
    for device in devices:
        if not isinstance(device, dict) or set(device) != {"id", "epoch", "anchors", "frames"}:
            raise ValueError
        key, frames = device["id"], device["frames"]
        if not valid_id(key) or key in clocks or not isinstance(frames, list):
            raise ValueError
        total += len(frames)
        origin, end, host_duration, project, clocks[key] = calibration(device["anchors"])
        if total > MAX_STEPS or duration not in (0, host_duration):
            raise ValueError
        duration = host_duration
        rx = Receiver()
        rx.arm(device["epoch"], 0)
        previous = origin
        seen = set()

        def record(t, row, cue=None):
            mapped = round(project(t))
            entry = dict(deviceId=key, localUs=t, hostUs=mapped, **row)
            if cue is not None:
                entry["cue"] = cue
                if row["outcome"] == "note":
                    edge = row["packets"][0]["midi"][:2]
                    cues.setdefault(cue, []).append((edge, t, t - origin, mapped))
            journal.append(entry)

        def advance(now):
            due = rx.deadline
            if due is not None and due <= now:
                record(origin + due // 1000, rx.receive(due))

        for item in frames:
            if not isinstance(item, dict) or set(item) not in ({"localUs", "osc"},
                                                               {"localUs", "osc", "cue"}):
                raise ValueError
            t, cue = item["localUs"], item.get("cue")
            if type(t) is not int or not previous <= t <= end:
                raise ValueError
            if "cue" in item:
                if not valid_id(cue) or cue in seen:
                    raise ValueError
                seen.add(cue)
                cues.setdefault(cue, [])
            previous = t
            now = (t - origin) * 1000
            advance(now)
            record(t, rx.receive(now, decode_packet(item["osc"])), cue)
        advance((end - origin) * 1000)
        if rx.deadline is not None:
            record(end, rx.halt("capture-end"))

    measurements = {}
    for cue, rows in sorted(cues.items()):
        if len(rows) != len(devices) or len({r[0] for r in rows}) != 1:
            measurements[cue] = {"matched": False}
            continue
        raw, elapsed, corrected = [max(col) - min(col) for col in list(zip(*rows))[1:]]
        measurements[cue] = dict(matched=True, rawUs=raw, offsetOnlyUs=elapsed, alignedUs=corrected)
    journal.sort(key=lambda row: (row["hostUs"], row["deviceId"]))
    return dict(simulated=True, durationUs=duration, clocks=clocks, journal=journal, cues=measurements)
