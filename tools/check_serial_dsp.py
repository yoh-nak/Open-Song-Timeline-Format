# SPDX-License-Identifier: MIT
"""Independent package builder and Python consumer for check_serial_dsp.mjs."""
import base64
import hashlib
import io
import json
from pathlib import Path
import struct
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def encode(data):
    return base64.b64encode(data).decode("ascii")


def variant(name, change):
    """Edit only the test copy and rebind the DSP document."""
    with zipfile.ZipFile(ROOT/f"examples/sdk/serial-{name}.ostfp") as z:
        members = {key: z.read(key) for key in z.namelist()}
    doc = json.loads(members["dsp.json"])
    change(doc["graphs"][0])
    members["dsp.json"] = json.dumps(doc, separators=(",", ":")).encode()
    manifest = json.loads(members["manifest.json"])
    manifest["documents"][0]["sha256"] = hashlib.sha256(members["dsp.json"]).hexdigest()
    members["manifest.json"] = json.dumps(manifest, separators=(",", ":")).encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for key, value in members.items():
            z.writestr(zipfile.ZipInfo(key), value)
    return buf.getvalue()


def vectors():
    def case(name, graph, channels, samples, expected, *, archive=None, error=None,
             failure=None, side=None, **changes):
        raw = archive or (ROOT/f"examples/sdk/serial-{name}.ostfp").read_bytes()
        opts = dict(channels=channels, sampleRateHz=48000, includeTail=True,
                    maxFrames=1024, maxNodeSamples=65536, maxDelaySamples=8388608)
        opts.update(changes)
        return dict(name=name, archive=encode(raw), graph=graph, options=opts,
                    pcm=encode(struct.pack(f"<{len(samples)}d", *samples)), expected=expected,
                    side=side, error=error, failure=failure)

    for name in ("biquad", "inline-fir", "limiter", "compressor", "hard-clip", "tanh",
                 "resource-fir", "wav-fir", "wav8-fir", "wav24-fir", "wav32-fir", "wav-float-fir"):
        f = json.loads((ROOT/f"sdk/fixtures/serial-{name}.json").read_bytes())
        if "cases" in f:
            for v in f["cases"]:
                if v is not f["cases"][0] and "exampleGraph" not in v:
                    continue
                yield case(name, v.get("exampleGraph", f["graph"]), v.get("channels", 2),
                           v["input"], v["output"])
        elif "outputs" in f:
            for graph, out in f["outputs"].items():
                yield case(name, graph, 2, f["input"], out)
        elif "extremaGraph" in f:
            yield case(name, f["extremaGraph"], 2, f["input"], f["extremaOutput"])
        else:
            yield case(name, f["graph"], 1 if name == "resource-fir" else 2, f["input"], f["output"])

    # Delay is declared before gain but comes second in the actual path.
    def delay(samples, out, graph="delayed-inversion", **kw):
        return case("delay", graph, 2, samples, out, **kw)
    yield delay([1, -.5, .25, -1, 0, 0], [0, 0, 0, 0, -2, 1, -.5, 2, 0, 0])
    yield delay([1, -.5, .25, -1, 0, 0], [0, 0, 0, 0, -2, 1], includeTail=False)
    for n in (0, 1, 2, 3, 17, 129):
        data = [(i % 17-8)/16 for i in range(2*n)]
        for tail in (False, True):
            frames = n + 2*tail
            yield delay(data, ([0]*4+[-2*x if x else 0 for x in data])[:2*frames],
                        includeTail=tail, maxFrames=frames, maxNodeSamples=frames*4, maxDelaySamples=4)
    for lag in (1, 2, 3, 4, 4194304):
        archive = variant("delay", lambda g: g["nodes"][0].update(delayFrames=lag))
        yield delay([1, -.5, .25, -1, .25, 0], ([0]*(2*min(lag, 3))+[-2, 1, -.5, 2])[:6],
                    archive=archive, includeTail=False, maxDelaySamples=2*lag)
        yield delay([1, 0], None, archive=archive, maxDelaySamples=2*lag-1,
                    error=["SDK.RESOURCE_LIMIT", "/graphs/0/nodes/0/delayFrames"])
    for bad, node in [(float("inf"), None), (float("nan"), None), (sys.float_info.max, "level")]:
        yield delay([1, 0, .25, bad], [0, 0], includeTail=False,
                    failure=dict(frame=1, channel=1, nodeId=node))
    for args, code, pointer in [
        (dict(sampleRateHz=44100), "INVALID_ARGUMENT", "/invocation/sampleRateHz"),
        (dict(graph="missing"), "UNRESOLVED_RESOURCE", "/graphId"),
        (dict(maxFrames=2), "RESOURCE_LIMIT", None),
        (dict(maxNodeSamples=11), "RESOURCE_LIMIT", None),
    ]:
        yield delay([1, 0], None, **args, error=["SDK."+code, pointer])
    cycle = variant("delay", lambda g: g["connections"][1].update({"from": {"kind": "node", "id": "delay"}}))
    yield delay([1, 0], None, archive=cycle, error=["SDK.INVALID_STRUCTURE", "/graphs/0/connections/1/from"])

    def detector(g):
        g["inputs"].append(dict(id="key", binding="sidechain", channels=2, required=True))
        g["connections"].append({"from": dict(kind="input", id="key"),
                                 "to": dict(kind="node", id="shape", port="detector")})
    key = variant("compressor", detector)
    for side, expected, error in [([4, 0, 0, 1], [.5, -.5, 1, -1], None),
                                  (None, None, ["SDK.UNRESOLVED_RESOURCE", "/invocation/sidechain"]),
                                  ([1, 2], None, ["SDK.INVALID_ARGUMENT", "/invocation/sidechain/inputF64le"])]:
        yield case("compressor", "compress", 2, [1, -1, 1, -1], expected, archive=key,
                   side=side, error=error)


def run(v):
    raw = base64.b64decode(v["archive"])
    project = sdk.inspect_ostfp(raw, sdk.OstfpLimits(max_archive_bytes=1000000,
                                max_expanded_bytes=1000000, max_members=25))
    pcm = bytearray(base64.b64decode(v["pcm"]))
    options = v["options"].copy()
    if v["side"] is not None:
        options["sidechain"] = dict(portId="key", inputF64le=struct.pack("<"+"d"*len(v["side"]), *v["side"]))
    try:
        result = render(project, v["graph"], pcm, options)
        if result["output"].copy_bytes() != render(project, v["graph"], pcm, options)["output"].copy_bytes():
            raise ValueError("reset mismatch")
        output = result.pop("output")
        result["pcm"] = encode(output.copy_bytes())
    except sdk.SdkError as exc:
        result = dict(error=[exc.diagnostic.code, exc.pointer])
    if encode(pcm) != v["pcm"] or project.original.copy_bytes() != raw:
        raise ValueError("mutated source")
    return dict(vector=v, result=result)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    import ostf_sdk as sdk
    from ostf_sdk.rendering import render_portable_dsp_serial as render
    if render is not sdk.render_portable_dsp_serial:
        raise ValueError("rendering entry mismatch")
    print(json.dumps([run(v) for v in vectors()], allow_nan=False))
