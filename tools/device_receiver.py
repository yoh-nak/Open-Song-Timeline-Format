"""Receiver-side OSC experiment. No remote arm, physical output or implicit clock."""
import struct
import re

from virtual_device import LEASE_MS, MAX_MS, MAX_STEPS, VOICES, packets

NOTE = b"/ostf/1/note\0\0\0\0,iiii\0\0\0"
BEAT = b"/ostf/1/beat\0\0\0\0,ii\0"
NS_PER_MS = 1_000_000
LEASE_NS = LEASE_MS * NS_PER_MS


def frame(epoch, seq, pitch=None, velocity=None):
    if pitch is None and velocity is None:
        return BEAT + struct.pack(">ii", epoch, seq)
    return NOTE + struct.pack(">iiii", epoch, seq, pitch, velocity)


def description():
    return {
        "available": True, "maturity": "Experimental", "api": "osc-receiver/1", "abi": None,
        "device": "virtual receiver", "clock": "local elapsed milliseconds",
        "input": {"epoch": "positive int32", "frames": "ordered {atMs, osc} objects, hex datagrams",
                  "/ostf/1/note": ",iiii epoch seq pitch velocity (0 releases)",
                  "/ostf/1/beat": ",ii epoch seq"},
        "limits": {"maxFrames": MAX_STEPS, "maxMs": MAX_MS, "leaseMs": LEASE_MS,
                   "voices": VOICES, "pitch": [0, 127], "velocity": [0, 127], "maxBytes": 40},
        "output": "journal of accepted, ignored and halted events with local packets",
        "scope": "offline, one locally armed epoch per trace, halt on gap or expiry",
    }


class Receiver:
    """One host-owned receiver. Timestamps come from the local adapter only."""

    def __init__(self):
        self.epoch = self.seq = self.now = 0
        self.deadline = None
        self.active = set()

    def arm(self, epoch, now):
        if (self.deadline is not None or type(epoch) is not int
                or not self.epoch < epoch <= 0x7fffffff or now < self.now):
            raise ValueError
        self.epoch, self.seq, self.now = epoch, 0, now
        self.deadline = now + LEASE_NS

    def result(self, outcome, messages=()):
        return dict(outcome=outcome, active=sorted(self.active), lastSeq=self.seq,
                    armed=self.deadline is not None, packets=list(messages))

    def halt(self, reason):
        releases = [packets(pitch, 0) for pitch in sorted(self.active)]
        self.active.clear()
        self.deadline = None
        return self.result(reason, releases)

    def receive(self, now, data=None):
        if self.deadline is None:
            return self.result("disarmed")
        if now < self.now:
            return self.halt("clock-regression")
        self.now = now
        if now >= self.deadline:
            return self.halt("timeout")
        if data is None:
            return self.result("waiting")
        if data.startswith(NOTE) and len(data) == len(NOTE) + 16:
            epoch, seq, pitch, velocity = struct.unpack_from(">iiii", data, len(NOTE))
            if not (0 <= pitch <= 127 and 0 <= velocity <= 127):
                return self.result("malformed")
        elif data.startswith(BEAT) and len(data) == len(BEAT) + 8:
            epoch, seq = struct.unpack_from(">ii", data, len(BEAT))
            pitch = None
        else:
            return self.result("malformed")
        if epoch != self.epoch:
            return self.result("wrong-epoch")
        if seq <= self.seq:
            return self.result("replay")
        if seq != self.seq + 1:
            return self.halt("gap")
        self.seq = seq
        if pitch is None:
            self.deadline = now + LEASE_NS
            return self.result("heartbeat")
        if velocity:
            if pitch in self.active or len(self.active) >= VOICES:
                return self.halt("voice-conflict")
            self.active.add(pitch)
        elif pitch in self.active:
            self.active.remove(pitch)
        else:
            return self.halt("inactive-note")
        return self.result("note", [packets(pitch, velocity)])


def decode_packet(raw):
    if not isinstance(raw, str) or len(raw) > 80:
        raise ValueError
    data = bytes.fromhex(raw)
    if len(data) * 2 != len(raw):
        raise ValueError
    return data


def replay(args, *, stop_ms=None):
    frames = args.get("frames")
    if set(args) != {"epoch", "frames"} or not isinstance(frames, list) or len(frames) > MAX_STEPS:
        raise ValueError
    receiver = Receiver()
    receiver.arm(args["epoch"], 0)
    journal = []
    previous = 0

    def advance(until):
        due = receiver.deadline
        if due is None:
            return
        if stop_ms is not None and stop_ms * NS_PER_MS <= min(due, until):
            journal.append(dict(atMs=stop_ms, **receiver.halt("group-stop")))
        elif due <= until:
            journal.append(dict(atMs=due // NS_PER_MS, **receiver.receive(due)))

    for item in frames:
        if not isinstance(item, dict) or set(item) != {"atMs", "osc"}:
            raise ValueError
        at, raw = item["atMs"], item["osc"]
        if type(at) is not int or not previous <= at <= MAX_MS:
            raise ValueError
        data = decode_packet(raw)
        previous = at
        now = at * NS_PER_MS
        advance(now)
        journal.append(dict(atMs=at, **receiver.receive(now, data)))
    advance((MAX_MS + LEASE_MS) * NS_PER_MS)
    return {"simulated": True, "journal": journal}


def ensemble_description():
    return {
        "available": True, "maturity": "Experimental", "api": "osc-ensemble/1", "abi": None,
        "device": "virtual receivers", "clock": "shared elapsed milliseconds",
        "input": {"devices": "array of {id, epoch, frames} using device.receive",
                  "stopAtMs": "optional host stop before frames and expiry at the same time"},
        "limits": {"devices": [2, 8], "id": "[A-Za-z][A-Za-z0-9_-]{0,31}",
                   "maxTotalFrames": MAX_STEPS, "maxMs": MAX_MS, "leaseMs": LEASE_MS},
        "output": "journal by atMs, stops first, then device ID and per-device input order",
        "scope": "offline only, isolated receiver faults, shared host stop",
    }


def ensemble(args):
    devices = args.get("devices")
    stop = args.get("stopAtMs")
    if (set(args) - {"devices", "stopAtMs"} or not isinstance(devices, list)
            or not 2 <= len(devices) <= 8 or ("stopAtMs" in args and
            (type(stop) is not int or not 0 <= stop <= MAX_MS))):
        raise ValueError
    ids = set()
    total = 0
    journal = []
    for device in devices:
        if not isinstance(device, dict) or set(device) != {"id", "epoch", "frames"}:
            raise ValueError
        key = device["id"]
        if (not isinstance(key, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,31}", key)
                or key in ids or not isinstance(device["frames"], list)):
            raise ValueError
        ids.add(key)
        total += len(device["frames"])
        if total > MAX_STEPS:
            raise ValueError
        trace = replay({"epoch": device["epoch"], "frames": device["frames"]}, stop_ms=stop)
        journal.extend(dict(deviceId=key, **row) for row in trace["journal"])
    journal.sort(key=lambda row: (row["atMs"], row["outcome"] not in ("group-stop", "timeout"),
                                  row["deviceId"]))
    return {"simulated": True, "journal": journal}
