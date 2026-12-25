"""Exercise two pinned inventories, including language-dependent homographs."""
from copy import deepcopy
import json
from check_bound_singer import cast, HOST
from inventory_exchange import exchange, fingerprint
from xsampa_host import render_score_region


def pin(data):
    return {v:fingerprint(t) for v,t in data.items()}


def fixture():
    options = cast("extended", "compact-wide")
    bindings = options["singer_bindings"]
    pairs = [("ja","s","S"), ("ja","ɯ","V"), ("en","ɑ","V"),
             ("es","s","S"), ("es","i","V"), ("zh","y","V"), ("fr","ɛ","V")]
    tables = {voice: dict(format="offline-inventory/1", namespace="example.host",
                          version=str(i), singerBinding=deepcopy(binding),
                          entries=[dict(language=l, ipa=p, token=t+str(i)) for l,p,t in pairs])
              for i,(voice,binding) in enumerate(bindings.items(), 1)}
    pins = pin(tables)
    return options, tables, pins


def check():
    options, tables, pins = fixture()
    original = (HOST / 'mixed.ostf').read_bytes()
    bindings = options['singer_bindings']
    lead, lower = 'voice.lead', 'voice.lower'
    projected, audit = exchange(original, tables, bindings, pins, to_ipa=False)
    assert not audit["diagnostics"], audit
    exported = json.loads(projected)
    assert exported["lyrics"] == json.loads(original)["lyrics"]
    for i, track in enumerate(exported["tracks"], 1):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        assert all(e["namespace"] == "example.host@"+str(i) for e in events)
        assert [e["symbol"] for e in events] == [x+str(i) for x in ("SVVSVVV" if i==1 else "VVVVV")]
    receipt = json.loads(json.dumps(audit))
    restored, audit = exchange(projected, tables, bindings, pins, to_ipa=True, receipt=receipt)
    assert not audit["diagnostics"] and json.loads(restored) == json.loads(original)
    stale = deepcopy(exported)
    stale["lyrics"]["units"][1]["phonetics"][0]["language"] = "es"
    stale_bytes = json.dumps(stale, ensure_ascii=False).encode()
    out, report = exchange(stale_bytes, tables, bindings, pins, to_ipa=True, receipt=receipt)
    assert out is None and report["diagnostics"] == [{"code":"stale-inventory-export"}]
    changed = deepcopy(tables)
    changed[lead]["entries"][2]["ipa"] = "a"
    out, report = exchange(projected, changed, bindings, pin(changed), to_ipa=True, receipt=receipt)
    assert out is None and report["diagnostics"] == [{"code":"stale-inventory-export"}]

    def reject(data, code, reverse=False, expected=None):
        out, report = exchange(projected if reverse else original, data, bindings,
                               pin(data) if expected is None else expected, to_ipa=reverse)
        assert out is None and "resultSha256" not in report and report["diagnostics"]
        assert {x["code"] for x in report["diagnostics"]} == {code}, report
        return report["diagnostics"]
    bad = deepcopy(tables)
    bad[lead]["entries"].append(dict(language="ja",ipa="u",token="V1"))
    reject(bad, "inventory-content-mismatch", expected=pins)
    assert reject(bad, "ambiguous-inverse")[0]["eventId"] == "a.lead"
    reject(bad, "ambiguous-token", True)
    bad = deepcopy(tables)
    bad[lead]["version"] = "2"
    reject(bad, "unexpected-notation", True)
    bad = deepcopy(tables)
    bad[lower]["singerBinding"]["singer"]["version"] = "2"
    reject(bad, "singer-identity-mismatch")
    bad = deepcopy(tables)
    del bad[lower]["entries"][4]
    missing, = reject(bad, "unmapped-token")
    assert (missing["voiceId"],missing["language"],missing["symbol"]) == (lower,"es","i")
    print("PASS 12 events, 5 language labels, 2 inventories, 8 refusals")
    def take(source):
        region, audit = render_score_region(source, start=21000, end=133000,
                                            start_frame=12000, event_plan=True, **options)
        assert region, audit
        return region
    a,b = take(original), take(restored)
    assert a["pcm"] == b["pcm"] and a["mix"] == b["mix"] and any(a["mix"])
    for v in bindings:
        assert a["stems"][v]["audio"] == b["stems"][v]["audio"] and any(a["stems"][v]["audio"])
    print("PASS identical non-silent stems and mix", a["pcm"])


if __name__ == "__main__":
    check()
