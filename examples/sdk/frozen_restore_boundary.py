# SPDX-License-Identifier: MIT
"""Reference admission of control-side readiness at a frozen-track playback boundary."""

import re

BINDING_FORMAT = "OSTF-FrozenRestoreBoundary-1"
RETAINED_FORMAT = "OSTF-FrozenRetainedSource-1"
READY_FORMAT = "OSTF-FrozenNativeReady-1"
TIMING_FORMAT = "OSTF-FrozenSourceTiming-1"
HASHES = ("archiveSha256", "reviewSha256", "stateSha256", "waveSha256")
IDS = ("channelId", "rendererKind", "rendererId", "routeId")
COUNTERS = ("generation", "sampleRateHz", "boundaryFrame")
MAX_EXACT_INTEGER = (1 << 53) - 1


def sha256_string(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def counter(value):
    return type(value) is int and 0 <= value <= MAX_EXACT_INTEGER


def validate_binding(binding):
    if not isinstance(binding, dict) or set(binding) != {*HASHES, *IDS, *COUNTERS, "format"}:
        raise ValueError("Expected all frozen boundary binding fields.")
    if (binding["format"] != BINDING_FORMAT
            or not all(sha256_string(binding[name]) for name in HASHES)
            or not all(isinstance(binding[name], str) and binding[name].strip() for name in IDS)
            or not all(counter(binding[name]) for name in COUNTERS)
            or not binding["sampleRateHz"]):
        raise ValueError("Invalid frozen boundary binding.")


def diagnostic(code, pointer, binding, cause):
    return {"code": code, "pointer": pointer, "targetId": binding["channelId"], "cause": cause}


def admit(binding, receipt, *, native):
    root = "/prepared" if native else "/retained"
    identity = "readbackSha256" if native else "verifiedWaveSha256"
    expected = "stateSha256" if native else "waveSha256"
    fields = {"format", "binding", identity}
    if native:
        fields.add("readyFrame")
    if receipt is None:
        return diagnostic("source-unavailable", root, binding, "No source was published for the boundary.")
    if (not isinstance(receipt, dict) or set(receipt) != fields
            or receipt["format"] != (READY_FORMAT if native else RETAINED_FORMAT)
            or not sha256_string(receipt[identity]) or (native and not counter(receipt["readyFrame"]))):
        return diagnostic("invalid-source-receipt", root, binding, "The receipt fields or their types are invalid.")
    offered = receipt["binding"]
    try:
        validate_binding(offered)
    except ValueError:
        return diagnostic("invalid-source-receipt", root + "/binding", binding, "The receipt binding is invalid.")
    for names, code, cause in (
        (("archiveSha256", "reviewSha256"), "wrong-project", "The source belongs to another reviewed project."),
        (("channelId", "rendererKind", "rendererId"), "wrong-target", "The source belongs to another channel or renderer."),
        (("routeId",), "wrong-transport-route", "The source belongs to another playback activation."),
        (("generation",), "wrong-transport-generation", "The source belongs to another transport generation."),
        (("sampleRateHz", "boundaryFrame"), "wrong-playback-boundary", "The source uses another frame clock or boundary."),
        (("stateSha256", "waveSha256"), "wrong-asset-binding", "The source belongs to different approved bytes."),
    ):
        for name in names:
            if offered[name] != binding[name]:
                return diagnostic(code, f"{root}/binding/{name}", binding, cause)
    if receipt[identity] != binding[expected]:
        return diagnostic("source-identity-mismatch", root + "/" + identity, binding,
                          "The observed bytes differ from the approved source.")
    if native and receipt["readyFrame"] >= binding["boundaryFrame"]:
        return diagnostic("restore-ready-too-late", root + "/readyFrame", binding,
                          "Readiness was observed at or after this boundary.")
    return None


def admit_timing(binding, expected_frames, timing):
    root = "/timing"
    if timing is None:
        return diagnostic("source-timing-unavailable", root, binding, "No timing observation qualified this source.")
    fields = {"format", "binding", "observedFrames", "readyFrame"}
    if (not isinstance(timing, dict) or set(timing) != fields
            or timing["format"] != TIMING_FORMAT or not counter(timing["readyFrame"])):
        return diagnostic("invalid-source-timing", root, binding, "The timing receipt fields or types are invalid.")
    if timing["binding"] != binding:
        return diagnostic("source-timing-binding-mismatch", root + "/binding", binding,
                          "The observation does not bind to this playback route and revision.")
    if timing["readyFrame"] >= binding["boundaryFrame"]:
        return diagnostic("source-timing-too-late", root + "/readyFrame", binding,
                          "The timing observation did not qualify the source before the boundary.")
    frames = timing["observedFrames"]
    if not isinstance(frames, list) or len(frames) != len(expected_frames) or not all(map(counter, frames)):
        return diagnostic("invalid-source-timing", root + "/observedFrames", binding,
                          "The observation must provide one nonnegative integer frame per expected event.")
    for index, (expected, observed) in enumerate(zip(expected_frames, frames, strict=True)):
        if observed != expected:
            return {**diagnostic("source-timing-mismatch", f"{root}/observedFrames/{index}", binding,
                                 "The observed event differs from the expected project frame."),
                    "expectedFrame": expected, "observedFrame": observed}
    return None


def select_frozen_source(binding, retained=None, prepared=None, *, expected_frames=None, timing=None):
    """Return a source and diagnostics for one boundary without changing saved state."""
    validate_binding(binding)
    if expected_frames is not None and (not isinstance(expected_frames, (list, tuple))
                                        or not expected_frames or not all(map(counter, expected_frames))):
        raise ValueError("Expected at least one nonnegative project frame for sample alignment.")
    native = admit(binding, prepared, native=True)
    if native is None and expected_frames is not None:
        native = admit_timing(binding, expected_frames, timing)
    fallback = admit(binding, retained, native=False)
    if native is None:
        source = "native"
    elif fallback is None:
        source = "retained"
    else:
        source = "silence"
    return {"selectedSource": source, "diagnostics": [value for value in (native, fallback) if value is not None]}
