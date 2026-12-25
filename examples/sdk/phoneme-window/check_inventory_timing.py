"""Independently edit an exported consonant and compare both voices at 48 kHz."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
import wave

from check_inventory_exchange import fixture, render_score_region
from inventory_exchange import exchange, recall_timing


def encode(doc):
    return json.dumps(doc, ensure_ascii=False, indent=2).encode()


def events(doc):
    return doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]


def check(folder):
    options, tables, pins = fixture()
    from check_bound_singer import HOST
    source = json.loads((HOST / "mixed.ostf").read_bytes())
    source["timeline"]["tempoChanges"][1]["at"] = 2700
    args = tables, options["singer_bindings"], pins
    exported, receipt = exchange(encode(source), *args, to_ipa=False)
    move = dict(voiceId="voice.lead", left="a.lead.1", right="s.lead.2",
                fromFrame=70500, toFrame=66000)
    request = dict(sourceSha256=sha256(exported).hexdigest(), rateHz=48000, moves=[move])

    def edit(doc):
        left, right = events(doc)[2:4]
        left["duration"] = 720
        right.update(start=1680, duration=240)
        return doc

    changed = edit(json.loads(exported))
    external = encode(changed)
    def accept(data, req=request):
        return recall_timing(exported, data, req, *args, receipt=receipt)
    ipa, report = accept(external)
    assert not report["diagnostics"] and json.loads(ipa) == edit(deepcopy(source))
    offset, = report["offsets"]
    assert (offset["fromTick"],offset["toTick"],offset["actualFrame"]) == (2760,2640,66000)
    assert exchange(external, *args, to_ipa=True, receipt=receipt)[0] is None
    fresh, audit = exchange(external, *args, to_ipa=True, receipt=report["receipt"])
    assert not audit["diagnostics"] and json.loads(fresh) == json.loads(ipa)
    for field in ("language", "symbol", "lower", "time"):
        bad = deepcopy(changed)
        if field == "language":
            bad["lyrics"]["units"][1]["phonetics"][0]["language"] = "es"
        elif field == "symbol":
            events(bad)[3]["symbol"] = "V1"
        elif field == "lower":
            bad["tracks"][1]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]["duration"] -= 1
        else:
            events(bad)[3]["duration"] -= 1
        result, failure = accept(encode(bad))
        assert result is None and failure == dict(diagnostics=[dict(code="unexpected-inventory-edit")])
    try:
        accept(external, dict(request,sourceSha256="0"*64))
    except ValueError as exc:
        assert "stale exported" in str(exc)
    else:
        raise AssertionError("stale request")
    print("PASS revised receipt, 6 refusals", offset)
    def take(raw):
        region, audit = render_score_region(raw, start=21000, end=133000, start_frame=12000,
                                            event_plan=True, **options)
        assert region, audit
        return region
    before, after, direct = map(take, (encode(source), fresh, encode(edit(deepcopy(source)))))
    assert before["pcm"] == after["pcm"] == direct["pcm"]
    assert after["mix"] == direct["mix"] != before["mix"]
    for voice in args[1]:
        assert after["stems"][voice]["audio"] == direct["stems"][voice]["audio"]
    def stem(region, voice):
        return region["stems"]["voice."+voice]["audio"]
    assert stem(before,"lower") == stem(after,"lower") and any(stem(after,"lower"))
    left,right = (stem(r,"lead") for r in (before,after))
    diff = [21000+i//2 for i in range(0,len(left),2) if left[i:i+2] != right[i:i+2]]
    assert diff and 66000 <= min(diff) < 70500
    print("PASS lower unchanged, both stems and mix match direct IPA", min(diff),max(diff),len(diff))
    folder.mkdir(parents=True)
    for name, data in (("before",left),("after",right)):
        with wave.open(str(folder/(name+".wav")), "wb") as wav:
            wav.setparams((1,2,48000,0,"NONE",""))
            wav.writeframes(data)
    (folder/"report.json").write_bytes(encode(report))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
