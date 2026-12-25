"""Deterministic offline device adapter. No sockets, wall clock or hardware."""
import struct

MAX_STEPS = 512
MAX_MS = 60000
LEASE_MS = 250
VOICES = 8
COMMANDS = {
    "connect": (), "disconnect": (), "inspect": (), "arm": (), "stop": (),
    "emergency": (), "reset": (), "heartbeat": ("epoch", "seq"),
    "on": ("epoch", "seq", "pitch", "velocity"), "off": ("epoch", "seq", "pitch"),
}


def packets(pitch, velocity):
    midi = bytes([0x90 if velocity else 0x80, pitch, velocity])
    osc = b"/note\0\0\0,ii\0" + struct.pack(">ii", pitch, velocity)
    return {"midi": midi.hex(), "osc": osc.hex()}


def description():
    return {
        "available": True, "maturity": "Experimental", "api": "virtual-device/1", "abi": None,
        "device": "virtual MIDI channel 1 and OSC /note", "clock": "virtual milliseconds",
        "input": {"steps": "ordered objects with atMs, action and exact action fields",
                  "actions": {key: list(fields) for key, fields in COMMANDS.items()}},
        "limits": {"maxSteps": MAX_STEPS, "atMs": [0, MAX_MS], "leaseMs": LEASE_MS,
                   "voices": VOICES, "pitch": [0, 127], "velocity": [1, 127],
                   "epoch": [1, MAX_STEPS], "seq": [1, MAX_STEPS]},
        "output": "journal with state, epoch, lastSeq, active pitches and simulated packets",
        "scope": "offline only, connect / inspect / arm, explicit heartbeat, automatic final stop",
    }


def validate(args):
    steps = args.get("steps")
    if set(args) != {"steps"} or not isinstance(steps, list) or not 1 <= len(steps) <= MAX_STEPS:
        raise ValueError
    previous = 0
    for step in steps:
        if not isinstance(step, dict) or not isinstance(step.get("action"), str):
            raise ValueError
        fields = COMMANDS.get(step["action"])
        if fields is None or set(step) != {"atMs", "action", *fields}:
            raise ValueError
        for name, value in step.items():
            if name != "action" and type(value) is not int:
                raise ValueError
        if not (previous <= step["atMs"] <= MAX_MS and 0 <= step.get("pitch", 0) <= 127
                and 1 <= step.get("velocity", 1) <= 127
                and 1 <= step.get("epoch", 1) <= MAX_STEPS and 1 <= step.get("seq", 1) <= MAX_STEPS):
            raise ValueError
        previous = step["atMs"]
    return steps


class VirtualDevice:
    def __init__(self):
        self.connected = self.checked = self.latched = False
        self.epoch = self.seq = 0
        self.deadline = None
        self.active = set()
        self.journal = []

    def halt(self):
        releases = [packets(pitch, 0) for pitch in sorted(self.active)]
        self.active.clear()
        self.deadline = None
        self.checked = False
        return releases

    def record(self, now, action, outcome, messages):
        self.journal.append(dict(atMs=now, action=action, outcome=outcome, packets=messages,
                                 connected=self.connected, inspected=self.checked, emergency=self.latched,
                                 armed=self.deadline is not None, deadlineMs=self.deadline,
                                 epoch=self.epoch, lastSeq=self.seq, active=sorted(self.active)))

    def command(self, step):
        action, now = step["action"], step["atMs"]
        if action in ("disconnect", "emergency", "stop"):
            if action == "disconnect":
                self.connected = False
            if action == "emergency":
                self.latched = True
            return "ok", self.halt()
        if action == "connect":
            if self.connected:
                return "already-connected", []
            self.connected = True
            return "ok", []
        if not self.connected:
            return "disconnected", []
        if action == "reset" and self.latched:
            self.latched = False
            return "ok", []
        if self.latched:
            return "emergency-latched", []
        if action == "inspect" and self.deadline is None:
            self.checked = True
            return "ok", []
        if action == "arm" and self.checked and self.deadline is None:
            self.epoch += 1
            self.seq = 0
            self.deadline = now + LEASE_MS
            return "ok", []
        if not COMMANDS[action]:
            return "invalid-state", []
        if self.deadline is None:
            return "disarmed", []
        if step["epoch"] != self.epoch:
            return "stale-epoch", []
        if step["seq"] != self.seq + 1:
            return "out-of-order", []
        self.seq += 1
        if action == "heartbeat":
            self.deadline = now + LEASE_MS
            return "ok", []
        pitch = step["pitch"]
        if action == "on":
            if pitch in self.active:
                return "duplicate-note", []
            if len(self.active) >= VOICES:
                return "voice-limit", []
            self.active.add(pitch)
        else:
            if pitch not in self.active:
                return "inactive-note", []
            self.active.remove(pitch)
        return "ok", [packets(pitch, step.get("velocity", 0))]


def rehearse(args):
    steps = validate(args)
    device = VirtualDevice()
    for step in steps:
        now = step["atMs"]
        if device.deadline is not None and device.deadline <= now:
            expired = device.deadline
            device.record(expired, "timeout", "halted", device.halt())
        outcome, messages = device.command(step)
        device.record(now, step["action"], outcome, messages)
    # No pending lease survives a one-shot request, even if the peer goes silent.
    if device.deadline is not None:
        expired = device.deadline
        device.record(expired, "timeout", "halted", device.halt())
    return {"simulated": True, "journal": device.journal}
