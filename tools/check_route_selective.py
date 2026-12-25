"""Local incremental analysis of three reviewed self-contained project fixtures."""
from dataclasses import dataclass
from fractions import Fraction
import json
import math
import struct

import check_route_dependencies as deps
from route_history import encode

PCM = "source-pcm16/1"
GAIN = "isolated-gain-energy/1"
FIR = "fir-taps/1"
EXPRESSION = "expression-point-range/1"
TEMPO = "tempo-range/1"
FULL = "member-inventory/1"


@dataclass(frozen=True)
class Result:
    inputs: bytes
    value: tuple


def analyze(source, edition, previous=None):
    # Always validate the whole package before consulting any cached measurement.
    snapshot, package = deps.inspect(source, edition, "local-route-selective/1")
    manifest = json.loads(package.read_member("manifest.json").copy_bytes())
    hashes = dict(snapshot.members)
    results, decisions = {}, {}

    def evaluate(operation, inputs, calculate):
        key = encode([edition, snapshot.project, snapshot.analysis, operation, inputs])
        old = (previous or {}).get(operation)
        if old is not None and old.inputs == key:
            results[operation] = old
            decisions[operation] = "reuse"
        else:
            results[operation] = Result(key, calculate())
            decisions[operation] = "measure"
        return results[operation]

    def member(path):
        return package.read_member(path).copy_bytes()

    def tempo():
        changes = json.loads(member(package.score_path))["timeline"]["tempoChanges"]
        values = [row["bpm"] for row in changes]
        return min(values), max(values)

    evaluate(TEMPO, snapshot.score, tempo)
    # No narrow dependency declaration: retain every path and digest.
    evaluate(FULL, snapshot.members, lambda: (len(snapshot.members), deps.cr.digest(encode(snapshot.members))))
    documents = {d["role"]: d for d in manifest["documents"]}
    if "expression" in documents:
        path = documents["expression"]["path"]

        def point_ranges():
            lanes = json.loads(member(path))["lanes"]
            return tuple((lane["id"], min(values), max(values)) for lane in lanes
                         if (values := [p["value"] for p in lane["points"]]))

        evaluate(EXPRESSION, (path, hashes[path]), point_ranges)
    audio = [a for a in manifest["assets"] if a["purpose"] == "audioSource"]
    if audio:
        asset, = audio
        wav = asset["path"]
        pcm = evaluate(PCM, (asset["id"], wav, hashes[wav]), lambda: deps.pcm_stats(member(wav)))
    if "dsp" in documents:
        doc = documents["dsp"]
        dsp = json.loads(member(doc["path"]))
        graph = dsp["graphs"][0]
        level = graph["nodes"][0]
        if level["kind"] != "gain" or not audio:
            raise ValueError("expected a leading gain and one source")
        gain = Fraction(str(level["gain"]))
        # Counterfactual scalar gain only, before rounding, clipping or any other node.
        def energy():
            value = pcm.value[1] * gain ** 2
            return value.numerator, value.denominator

        evaluate(GAIN, (pcm.inputs.decode(), doc["id"], graph["id"], level["id"],
                        gain.numerator, gain.denominator), energy)
        kernels = [n["kernel"] for n in graph["nodes"] if n["kind"] == "fir"]
        if kernels:
            kernel, = kernels
            binding, = [b for b in manifest["bindings"] if b["documentPath"] == doc["path"]
                        and b["resourceKind"] == "dspResource" and b["resourceId"] == kernel["resourceId"]]
            coefficients, = [a for a in manifest["assets"] if a["id"] == binding["assetId"]]
            taps = coefficients["path"]

            def decode_taps():
                data = member(taps)
                if len(data) != kernel["coefficientCount"] * 8:
                    raise ValueError("coefficient count mismatch")
                values = tuple(v for v, in struct.iter_unpack("<d", data))
                if not all(map(math.isfinite, values)):
                    raise ValueError("non-finite coefficient")
                return values

            evaluate(FIR, (kernel, binding, taps, hashes[taps]), decode_taps)
    return results, decisions


EXPECTED = {
    "repack": set(), "expression": {EXPRESSION, FULL}, "gain": {GAIN, FULL},
    "audio": {PCM, GAIN, FULL}, "coefficients": {FIR, FULL},
}


def audit():
    rows = []
    for path, edition, changes in deps.CASES:
        source = (deps.cr.ROOT / path).read_bytes()
        baseline, _ = analyze(source, edition)
        for change in ("repack", *changes):
            trial = deps.variant(source, change)
            cached, actions = analyze(trial, edition, baseline)
            fresh, _ = analyze(trial, edition)
            measured = {k for k, v in actions.items() if v == "measure"}
            changed = {k for k in fresh if fresh[k].value != baseline[k].value}
            rows.append(dict(file=path, change=change, actions=actions, changed=sorted(changed),
                             passed=cached == fresh and measured == changed == EXPECTED[change]))
    return dict(contract="local-route-selective/1", results=rows,
                reused=sum(a == "reuse" for r in rows for a in r["actions"].values()),
                measured=sum(a == "measure" for r in rows for a in r["actions"].values()),
                passed=all(r["passed"] for r in rows))


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
