"""Switch one offline singer before and after a reviewed /s/ timing edit."""
from copy import deepcopy
from pathlib import Path
from hashlib import sha256
import json
import math
import struct
import sys
import wave
from unittest.mock import patch

from check_bound_singer import cast, HOST
from check_inventory_exchange import fixture, pin
from check_inventory_timing import encode, events
from inventory_exchange import exchange, recall_timing, switch_inventory
from xsampa_host import render
from reuse import previous
import negotiate


def attack(folder):
    req=json.loads((folder/'0.request.json').read_bytes())
    v=next(e for e in req['phonemes'] if e['id']=='a.lead.2')
    start=v['startFrame']-req['pcm']['startFrame']
    with wave.open(str(folder/'0.wav')) as wav:
        wav.setpos(start)
        samples=struct.unpack('<3840h',wav.readframes(3840))
    def db(a,b):
        values=samples[a*48:b*48]
        return 10*math.log10(sum(x*x for x in values)/len(values))
    body=db(40,80)
    return [round(db(a,b)-body,3) for a,b in [(0,2),(2,6),(6,12),(12,24),(24,40)]]


def previews(root):
    """Match full lead RMS for four audition files, retaining untouched raw stems."""
    from check_air_valley import preview, samples

    for name in ("short-old", "long-old", "short-new", "long-new"):
        preview(root/(name+".wav"), samples(root/name))


def check(root):
    root.mkdir(parents=True)
    options, tables, pins = fixture()
    old = tables, options["singer_bindings"], pins
    new_options = cast("compact-wide", "compact-wide")
    lead = "voice.lead"
    new_tables = deepcopy(tables)
    table = new_tables[lead]
    table.update(version="3", singerBinding=new_options["singer_bindings"][lead])
    for entry in table["entries"]:
        entry["token"] = "new-" + entry["token"]
    selected = new_tables, new_options["singer_bindings"], pin(new_tables)
    doc = json.loads((HOST/"mixed.ostf").read_bytes())
    doc["timeline"]["tempoChanges"][1]["at"] = 2700
    base, receipt = exchange(encode(doc), *old, to_ipa=False)
    external = json.loads(base)
    for obj in (doc, external):
        left, right = events(obj)[2:4]
        left["duration"] -= 120
        right["start"] -= 120
        right["duration"] += 120
    edited = encode(external)
    req = dict(sourceSha256=sha256(base).hexdigest(), rateHz=48000, startFrame=12000,
               moves=[dict(voiceId=lead, left="a.lead.1", right="s.lead.2",
                           fromFrame=70500, toFrame=66000)])
    _, review = recall_timing(base, edited, req, *old, receipt=receipt)
    updated = review["receipt"]
    rejected, why = switch_inventory(edited, old, selected, receipt=receipt)
    assert rejected is None and why["stage"] == "source" and "receipt" not in why
    incomplete = deepcopy(new_tables)
    del incomplete[lead]["entries"][4]
    rejected, why = switch_inventory(edited, old, (incomplete, selected[1], pin(incomplete)),
                                     receipt=updated)
    assert rejected is None and why["stage"] == "target" and "receipt" not in why
    issue, = why["diagnostics"]
    assert (issue["eventId"], issue["code"]) == ("a.lead.2", "unmapped-token")
    real = negotiate.exchange
    sent = []
    def trace(command, message):
        if message.get("operation") != "capabilities":
            sent.append(message["voice"]["id"])
        return real(command, message)

    metrics = {}
    for name, raw, record in (("short",base,receipt),("long",edited,updated)):
        projected, report = switch_inventory(raw, old, selected, receipt=record)
        assert report["changedVoices"] == [lead]
        assert json.loads(projected)["tracks"][1] == json.loads(raw)["tracks"][1]
        assert all(e["namespace"]=="example.host@3" and e["symbol"].startswith("new-")
                   for e in events(json.loads(projected)))
        restored, _ = exchange(projected, *selected, to_ipa=True, receipt=report["receipt"])
        original, _ = exchange(raw, *old, to_ipa=True, receipt=record)
        assert restored == original
        if name == "long":
            assert json.loads(restored) == doc
        back, _ = switch_inventory(projected, selected, old, receipt=report["receipt"])
        assert json.loads(back) == json.loads(raw)
        prior, dest = root/(name+"-old"), root/(name+"-new")
        render(original, prior, start_frame=12000, **options)
        sent.clear()
        with patch.object(negotiate, "exchange", trace):
            reports, _ = render(restored, dest, start_frame=12000, reuse=prior, **new_options)
        assert sent == [lead] and [r["mode"] for r in reports] == ["full","reused"]
        assert (dest/"0.wav").read_bytes() != (prior/"0.wav").read_bytes()
        assert previous(prior,1) == previous(dest,1)
        fresh = root/(name+"-fresh")
        render(original, fresh, start_frame=12000, **new_options)
        for i in (0,1):
            assert previous(dest,i) == previous(fresh,i)
        assert (dest/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        for folder in (prior,dest):
            metrics[folder.name] = attack(folder)
            print(folder.name, metrics[folder.name], flush=True)
    previews(root)
    (root/"attack-db.json").write_bytes(encode(metrics))
    print("PASS two switches, reverse mappings, exact fresh PCM and states, two refusals")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
