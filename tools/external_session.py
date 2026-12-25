"""Experimental local JSON interface. No network, device I/O or project adoption."""
import argparse
import base64
import ctypes
import json
import math
import virtual_device
import device_receiver
import device_clock
from pathlib import Path
import sys

import ostf_sdk as sdk
import capability_routes as routes

PROTOCOL = "ostf-local/1"
MAX_REQUEST = 2 << 20
LIMITS = sdk.OstfpLimits(2 << 20, 8, 2 << 20)
ERRORS = {
    "request": "Check JSON, version, fields and parameter bounds.",
    "unsupported": "Operation not enabled. Query describe.",
    "limit": "Request or decoded score exceeds the byte limit.",
    "sdk": "SDK refused the input. See sdkCode.",
    "verify": "Reopened score differs or needs deferred validation.",
    "dsp": "Native gain processing failed.",
}


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError
    return obj


def native_gain(path):
    if path is None:
        return None, "unconfigured"
    try:
        lib = ctypes.CDLL(str(Path(path).resolve(strict=True)))
        version = lib.portable_dsp_c_abi_version
        version.argtypes, version.restype = [], ctypes.c_uint32
        if version() != 1:
            return None, "abi-mismatch"
        capability = lib.portable_dsp_c_capability_id
        capability.argtypes, capability.restype = [ctypes.c_size_t], ctypes.c_char_p
        for index in range(1024):
            name = capability(index)
            if name is None:
                break
            if name == b"gain":
                gain = lib.portable_dsp_c_process_gain
                gain.argtypes = [ctypes.POINTER(ctypes.c_float), ctypes.c_size_t, ctypes.c_float]
                gain.restype = ctypes.c_int32
                return gain, "ready"
        return None, "missing-gain"
    except (OSError, AttributeError):
        return None, "library-unavailable"


def failure(code, **extra):
    return {"error": {"code": code, "message": ERRORS[code], **extra}}


def number(value, low, high):
    return type(value) in (int, float) and low <= value <= high


class Session:
    def __init__(self, dsp_library=None):
        raw = sdk.describe_capabilities()
        profile = sdk.inspect_implementation_profile(raw, len(raw))
        adapters = routes.registry(profile)
        self.expand = adapters.get("lite.expand")
        self.notes = adapters.get("org.ostf.sdk.lite-note-window.v1")
        self.gain, self.native_status = native_gain(dsp_library)

    def describe(self):
        return {
            "sdk": sdk.__version__, "runtime": "local Python + ostf_sdk",
            "mode": "offline", "realtime": False, "devices": [],
            "deviceControl": False, "maxRequestBytes": MAX_REQUEST, "errors": ERRORS,
            "operations": {
                "device.rehearse": virtual_device.description(),
                "device.receive": device_receiver.description(),
                "device.ensemble": device_receiver.ensemble_description(),
                "device.align": device_clock.description(),
                "device.simulate": {
                    "available": self.notes is not None, "maturity": "Experimental",
                    "api": "read_lite_note_window", "abi": None,
                    "device": "virtual channel 1", "clock": "song ticks, 960 PPQ",
                    "input": {"lite": "base64 OSTF-Lite 1.0.0", "stopTick": "integer",
                              "defaultVelocity": "integer for absent velocities"},
                    "limits": {"stopTick": [1, 61440], "defaultVelocity": [1, 127],
                               "maxScoreBytes": routes.MAX_BYTES, "maxEvents": routes.MAX_EVENTS},
                    "output": "events with tick, id, MIDI 1 hex and OSC /note ,ii hex",
                    "scope": "dry run from zero, no overlapping equal pitches, forced release at stop",
                },
                "project.create": {
                    "available": self.expand is not None, "maturity": "Experimental",
                    "api": ["convert_lite_to_core", "package_score", "open_project",
                            "validate_core_interchange"],
                    "abi": None, "offer": "standalone-lite",
                    "input": {"lite": "base64 OSTF-Lite 1.0.0", "projectId": "SDK project ID",
                              "title": "manifest title"},
                    "limits": {"maxScoreBytes": routes.MAX_BYTES, "maxEvents": routes.MAX_EVENTS},
                    "output": "candidate base64 OSTFP 1.4.0 / OSTF 5.4.0 + scoreSha256",
                    "scope": "Core interchange subset and exact score readback",
                },
                "audio.gain": {
                    "available": self.gain is not None, "maturity": "Experimental",
                    "api": "portable_dsp_c_process_gain", "abi": "Portable DSP C 1 Preview",
                    "status": self.native_status,
                    "input": {"samples": "mono float32 array", "linearGain": "number"},
                    "limits": {"frames": [1, 4096], "sample": [-1, 1], "linearGain": [0, 1]},
                    "output": "mono float32 samples", "scope": "attenuation only",
                },
            },
        }

    def create(self, args):
        if self.expand is None:
            return failure("unsupported")
        if set(args) != {"lite", "projectId", "title"} or not all(
                isinstance(v, str) for v in args.values()):
            return failure("request")
        source = base64.b64decode(args["lite"], validate=True)
        if len(source) > routes.MAX_BYTES:
            return failure("limit")
        score = self.expand.process(source, None)
        project = sdk.package_score(score, LIMITS, args["projectId"], args["title"])
        data = project.original.copy_bytes()
        saved = sdk.open_project(data, LIMITS).score.original.copy_bytes()
        if saved != score or sdk.validate_core_interchange(saved, routes.MAX_BYTES).deferred_targets:
            return failure("verify")
        return {"candidate": base64.b64encode(data).decode("ascii"),
                "scoreSha256": routes.digest(saved)}

    def simulate(self, args):
        if self.notes is None:
            return failure("unsupported")
        stop, default = args.get("stopTick"), args.get("defaultVelocity")
        if (set(args) != {"lite", "stopTick", "defaultVelocity"}
                or not isinstance(args["lite"], str) or type(stop) is not int
                or not 1 <= stop <= 61440 or type(default) is not int or not 1 <= default <= 127):
            return failure("request")
        source = base64.b64decode(args["lite"], validate=True)
        if len(source) > routes.MAX_BYTES:
            return failure("limit")
        gates = []
        for key, _, start, end, pitch, velocity in json.loads(self.notes.process(source, (0, stop))):
            level = default if velocity is None else velocity
            if not (0 <= start < min(end, stop) and 1 <= level <= 127):
                return failure("request")
            gates.extend([(start, 1, pitch, level, key), (min(end, stop), 0, pitch, 0, key)])
        active = set()
        events = []
        for tick, on, pitch, level, key in sorted(gates):
            if on:
                if pitch in active:
                    return failure("request")
                active.add(pitch)
            else:
                active.remove(pitch)
            events.append(dict(tick=tick, id=key, **virtual_device.packets(pitch, level)))
        return {"events": events, "simulated": True}

    def attenuate(self, args):
        if self.gain is None:
            return failure("unsupported")
        samples = args.get("samples")
        if (set(args) != {"samples", "linearGain"} or not isinstance(samples, list)
                or not 1 <= len(samples) <= 4096 or not number(args["linearGain"], 0, 1)
                or not all(number(x, -1, 1) for x in samples)):
            return failure("request")
        buf = (ctypes.c_float * len(samples))(*samples)
        if self.gain(buf, len(buf), args["linearGain"]) or not all(map(math.isfinite, buf)):
            return failure("dsp")
        return {"samples": list(buf)}

    def handle(self, data: bytes) -> dict:
        if len(data) > MAX_REQUEST:
            result = failure("limit")
        else:
            try:
                request = json.loads(data.decode("utf8"), object_pairs_hook=unique)
                if (not isinstance(request, dict) or set(request) != {"protocol", "op", "args"}
                        or request["protocol"] != PROTOCOL or not isinstance(request["args"], dict)
                        or not isinstance(request["op"], str)):
                    raise ValueError
                op, args = request["op"], request["args"]
                if op == "describe":
                    result = failure("request") if args else self.describe()
                elif op == "project.create":
                    result = self.create(args)
                elif op == "audio.gain":
                    result = self.attenuate(args)
                elif op == "device.simulate":
                    result = self.simulate(args)
                elif op == "device.rehearse":
                    result = virtual_device.rehearse(args)
                elif op == "device.receive":
                    result = device_receiver.replay(args)
                elif op == "device.ensemble":
                    result = device_receiver.ensemble(args)
                elif op == "device.align":
                    result = device_clock.align(args)
                else:
                    result = failure("unsupported")
            except sdk.SdkError as exc:
                result = failure("sdk", sdkCode=exc.diagnostic.code)
            except (ValueError, RecursionError, OverflowError):
                result = failure("request")
        return {"protocol": PROTOCOL, **result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dsp-library", type=Path, help="Trusted host-supplied library only")
    session = Session(parser.parse_args().dsp_library)
    response = session.handle(sys.stdin.buffer.read(MAX_REQUEST + 1))
    print(json.dumps(response, allow_nan=False))
    sys.exit(int("error" in response))
