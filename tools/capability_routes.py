"""Local Phase 1 probe. Only reviewed, in-process adapters can run."""
from dataclasses import dataclass, replace
from hashlib import sha256
import json
from pathlib import Path
from typing import Callable

import ostf_sdk as sdk

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples/sdk/note-window/phrase.ostfl"
LITE = ("OSTF-Lite", "1.0.0")
CORE = ("OSTF", "5.4.0")
NOTES = ("song-tick-notes-960ppq", "1")
MAX_BYTES = 1 << 20
MAX_EVENTS = 4096


@dataclass(frozen=True)
class Adapter:
    feature: str
    offer: str
    claim: str
    action: str
    source: tuple[str, str]
    target: tuple[str, str]
    process: Callable[[bytes, tuple[int, int]], bytes]
    module: str = "lite"
    module_version: str = "1.0.0"


def conversion(operation):
    def run(data, window):
        return operation(data, MAX_BYTES, MAX_BYTES, MAX_EVENTS).output.copy_bytes()
    return run


def read_notes(data, window):
    notes = sdk.read_lite_note_window(data, *window, MAX_BYTES, MAX_EVENTS)
    rows = [[n.id, n.clip_id, n.start_tick, n.end_tick, n.pitch, n.velocity] for n in notes]
    return json.dumps(rows, separators=(",", ":")).encode()


LOCAL = (
    Adapter("lite.expand", "standalone-lite", "standalone-lite-conversion", "convert",
            LITE, CORE, conversion(sdk.convert_lite_to_core)),
    Adapter("lite.collapse", "standalone-lite", "standalone-lite-conversion", "convert",
            CORE, LITE, conversion(sdk.convert_core_to_lite)),
    Adapter("org.ostf.sdk.lite-note-window.v1", "lite-note-window", "lite-note-window",
            "read", LITE, NOTES, read_notes),
)


def registry(profile, adapters=LOCAL):
    claims = {c["id"]: c for c in profile["claims"]}
    offers = {o["id"]: o for o in profile["offers"]}
    available = {}
    for step in adapters:
        claim, offer = claims.get(step.claim), offers.get(step.offer)
        if not claim or not offer or offer["claimIds"] != (step.claim,):
            continue
        # No resolver or limit-intersection support in this probe.
        if (claim["dependencyIds"] or offer["dependencyIds"] or offer["effectiveLimits"]
                or offer["emptyLimitIntersections"] or claim["limits"] or offer["limits"]):
            continue
        families = {(f["family"], v) for f in claim["families"] for v in f["versions"]}
        if (claim["module"], claim["moduleVersion"]) != (step.module, step.module_version):
            continue
        if step.feature not in claim["featureIds"] or step.action not in claim["actions"]:
            continue
        if step.source not in families or (step.target != NOTES and step.target not in families):
            continue
        if step.feature in available:
            raise ValueError("duplicate adapter")
        available[step.feature] = step
    return available


def routes(available, source, target, path=()):
    """Enumerate bounded paths, allowing a format round trip but no repeated operation."""
    if source == target:
        yield path
    elif len(path) < 3:
        for key in sorted(available):
            step = available[key]
            if step.source == source and key not in path:
                yield from routes(available, step.target, target, path + (key,))


def digest(data):
    return sha256(data).hexdigest()


def probe(source, window, *, inspect_step=None, overrides=None):
    if len(source) > MAX_BYTES:
        raise ValueError("input byte limit")
    source = bytes(source)
    raw = sdk.describe_capabilities()
    profile = sdk.inspect_implementation_profile(raw, len(raw))
    available = registry(profile)
    for key, process in (overrides or {}).items():
        if key not in available or not callable(process):
            raise ValueError("unknown or invalid local adapter")
        available[key] = replace(available[key], process=process)
    paths = list(routes(available, LITE, NOTES))
    if not any(len(p) == 1 for p in paths) or not any(len(p) > 1 for p in paths):
        raise ValueError("direct and composed paths required")
    runs = []
    for path in paths:
        data = source
        trace = []
        for key in path:
            step = available[key]
            record = dict(feature=key, source=step.source, target=step.target,
                          inputSha256=digest(data))
            trace.append(record)
            phase = "execute"
            try:
                output = step.process(data, window)
                phase = "output"
                if not isinstance(output, bytes) or len(output) > MAX_BYTES:
                    raise ValueError("invalid output or byte limit")
                record["outputSha256"] = digest(output)
                if inspect_step is not None:
                    phase = "evaluate"
                    record["evaluation"] = inspect_step(step.target, output)
            except (sdk.SdkError, ValueError, KeyError, TypeError, ArithmeticError) as exc:
                if inspect_step is None:
                    raise
                # Do not copy exception text, filenames or arbitrary input into diagnostics.
                code = exc.diagnostic.code if isinstance(exc, sdk.SdkError) else type(exc).__name__
                runs.append(dict(steps=trace, rows=None, planned=path,
                                 failure=dict(phase=phase, code=code, step=record)))
                break
            data = output
        else:
            runs.append(dict(steps=trace, rows=json.loads(data)))
    catalog = [c for c in profile["claims"] if any(s.claim == c["id"] for s in available.values())]
    return dict(contract="local-note-routes/1", implementation=profile["implementationId"],
                claims=catalog, maxBytes=MAX_BYTES, maxEvents=MAX_EVENTS,
                version=profile["implementationVersion"], profileSha256=digest(raw),
                window=window, runs=runs,
                agree=all("failure" not in r and r["rows"] == runs[0]["rows"] for r in runs))


if __name__ == "__main__":
    result = probe(SAMPLE.read_bytes(), (3600, 4320))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["agree"] else 1)
