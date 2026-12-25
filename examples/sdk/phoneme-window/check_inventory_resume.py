"""Trace actual synthesis requests after a host-approved external timing edit."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import json
import sys

from check_inventory_timing import encode, events, fixture
from check_bound_singer import HOST
from inventory_exchange import exchange, render_timing
from xsampa_host import render
from reuse import previous
import negotiate


def check(root):
    root.mkdir(parents=True)
    options, tables, pins = fixture()
    source = json.loads((HOST / "mixed.ostf").read_bytes())
    source["timeline"]["tempoChanges"][1]["at"] = 2700
    args = tables, options["singer_bindings"], pins
    exported, receipt = exchange(encode(source), *args, to_ipa=False)
    external = json.loads(exported)
    for doc in (source, external):
        left, right = events(doc)[2:4]
        left["duration"] -= 120
        right["start"] -= 120
        right["duration"] += 120
    move = dict(voiceId="voice.lead", left="a.lead.1", right="s.lead.2",
                fromFrame=70500, toFrame=66000)
    request = dict(sourceSha256=sha256(exported).hexdigest(), rateHz=48000,
                   startFrame=12000, moves=[move])
    changed = encode(external)
    calls = []
    real = negotiate.exchange

    def trace(command, message):
        if message.get("operation") != "capabilities":
            calls.append((message["voice"]["id"], message["pcm"]))
        return real(command, message)

    def take(name, data, prior):
        calls.clear()
        with patch.object(negotiate, "exchange", trace):
            return render_timing(exported, data, request, *args, receipt=receipt,
                                 dest=root/name, default=options["default"],
                                 routes=options["routes"], reuse=root/prior)

    invalid, audit = take("invalid", exported, "absent")
    assert invalid is None and audit["diagnostics"] and not calls and not (root/"invalid").exists()
    base, _ = exchange(exported, *args, to_ipa=True, receipt=receipt)
    initial, _ = render(base, root/"base", start_frame=12000, **options)
    reports, audit = take("incremental", changed, "base")
    assert audit["receipt"]["resultSha256"] == sha256(changed).hexdigest()
    print("modes", [r["mode"] for r in reports], calls, flush=True)
    lead, lower = reports
    print({k:lead.get(k) for k in ("resumedAt","verifiedOverlapFrames","replacedFrames","pcmDifference")}, flush=True)
    assert [r["mode"] for r in reports] == ["partial","reused"]
    assert calls == [("voice.lead", lead["contextPcm"])]
    assert lead["resumedAt"] > 12000 and lead["resumedAt"] <= 66000
    assert lead["verifiedOverlapFrames"] == lead["replacedFrames"][0]-lead["resumedAt"]
    prior_frames = [p["frame"] for p in initial[0]["checkpoints"]]
    assert lead["resumedAt"] == max(f for f in prior_frames if f <= lead["replacedFrames"][0])
    assert lead["verifiedOverlapFrames"] > 0
    assert lead["pcmDifference"]["startFrame"] == 66001
    # The job binds the exact source bytes. Serialize the independent edit like adjust_boundaries.
    direct = json.dumps(source, ensure_ascii=False, allow_nan=False, separators=(",",":")).encode()
    assert sha256(direct).hexdigest() == audit["receipt"]["sourceSha256"]
    full, _ = render(direct, root/"full", start_frame=12000, **options)
    assert all(r["mode"] == "full" for r in initial + full)
    for i in (0,1):
        assert previous(root/"incremental", i) == previous(root/"full", i)
    assert (root/"incremental/mix.wav").read_bytes() == (root/"full/mix.wav").read_bytes()
    assert (root/"base/1.wav").read_bytes() == (root/"incremental/1.wav").read_bytes()
    assert (root/"base/0.wav").read_bytes() != (root/"incremental/0.wav").read_bytes()
    repeated, _ = take("repeated", changed, "incremental")
    assert [r["mode"] for r in repeated] == ["reused","reused"] and not calls
    assert (root/"repeated/mix.wav").read_bytes() == (root/"full/mix.wav").read_bytes()
    print("PASS exact jobs, checkpoints, stems and mix, no repeated synthesis")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
