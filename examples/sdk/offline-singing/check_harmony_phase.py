"""Compare and assemble lower-voice takes only across shared silent rests."""
import json
from pathlib import Path
import sys
import wave

from check_moon import LEAD, encode, lead_choices, moon, take
from check_palatal_flow import compare, samples
from check_pulse_phase import measure, save
from reuse import previous


def harmony():
    intervals = (12, 7, 9, 7, 12, 4, 3, 4, 3, 4, 3, 4, 12, 7, 5, 4, 7, 12)
    data = json.loads(moon())
    for note, high, gap in zip(data["tracks"][1]["clips"][0]["notes"], LEAD, intervals, strict=True):
        note["pitch"] = high-gap
    return encode(data)


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    source = harmony()
    (root / "harmony.ostf").write_bytes(source)
    (root / "lead.json").write_bytes(lead_choices(source))
    save(root, "extended", "extended", 0, data=source)
    for k in range(16):
        save(root, folder(k), "compact", k/16, "p0" if k else "extended", source)


def folder(k):
    return f"q{k}" if k%2 else f"p{k//2}"


def spans(stems):
    job, pcm, _ = stems[0]
    origin = job["pcm"]["startFrame"]
    gates = [(p["startFrame"], p["endFrame"]) for p in job["phonemes"]]
    for other, raw, _ in stems:
        if (other["pcm"] != job["pcm"] or len(raw) != len(pcm)
                or other["sourceSha256"] != job["sourceSha256"]
                or [(p["startFrame"], p["endFrame"]) for p in other["phonemes"]] != gates):
            raise ValueError("expected identical gates, score and PCM clocks")
    edges = [0]
    for (_, end), (start, _) in zip(gates, gates[1:]):
        if start-end >= 960:
            a, b = end-origin, start-origin
            if not 0 <= a < b <= len(pcm)//2 or any(any(raw[2*a:2*b]) for _, raw, _ in stems):
                raise ValueError("expected a silent gap in all takes")
            edges.append((a+b)//2)
    edges.append(len(pcm)//2)
    return list(zip(edges, edges[1:]))


def select(leads, takes):
    plans = [[] for _ in leads]
    for span in spans(leads+takes):
        for plan, lead in zip(plans, leads, strict=True):
            scores = [measure(lead, low, span) for low in takes]
            base = scores[0]
            valid = [i for i, s in enumerate(scores) if s["windows"] == base["windows"]
                     and s["worstDb"] >= base["worstDb"]]
            index = min(valid, key=lambda i: scores[i]["rmsDb"])
            plan.append(dict(span=span, index=index, scores=scores))
    return plans


def assemble(plan, takes):
    pcm = bytearray()
    for row in plan:
        a, b = row["span"]
        pcm.extend(takes[row["index"]][1][2*a:2*b])
    return bytes(pcm)


def mix(lead, low):
    return [(a+b)//2 for a, b in zip(samples(lead), samples(low), strict=True)]


def verify(root):
    assert (root / "harmony.ostf").read_bytes() == harmony()
    leads = [previous(root / label, 0) for label in ("extended", "p0")]
    takes = [previous(root / folder(k), 1) for k in range(16)]
    for k, (job, _, _) in enumerate(takes):
        assert job["capabilities"].get("pulsePhaseCycles", 0) == k/16
        assert previous(root / folder(k), 0) == leads[1]
    # Neither a ringing tail in a rest nor a displaced stem may be spliced.
    job, raw, states = takes[0]
    for bad in ((job, raw[:93960]+b"X"+raw[93961:], states),
                (dict(job, pcm=dict(job["pcm"], startFrame=21601)), raw, states)):
        try:
            spans(leads+[bad])
        except ValueError:
            continue
        raise AssertionError("unsafe preview splice")
    plans = select(leads, takes)
    assert [[r["index"] for r in plan] for plan in plans] == [[0, 14, 5], [13, 6, 0]]
    assert [row["span"] for row in plans[0]] == [(0, 46980), (46980, 118980), (118980, 211680)]
    assert all(lead[0]["pcm"]["startFrame"] == 21600 for lead in leads)
    assert [t["bpm"] for t in leads[0][0]["tempos"]] == [120, 100, 80]
    assert mix(leads[1][1], takes[0][1]) == list(take(root / "p0", "duet"))
    results = {}
    for name, lead, plan in zip(("extended", "compact"), leads, plans, strict=True):
        low = assemble(plan, takes)
        assert len(low) == 423360
        # Only measure the composite. Never reuse a candidate's checkpoints for it.
        composite = (takes[0][0], low, None)
        metrics = [measure(lead, stem) for stem in (takes[0], takes[10], composite)]
        assert metrics[0]["windows"] == metrics[2]["windows"] == 132
        assert metrics[2]["rmsDb"] < metrics[0]["rmsDb"]
        assert metrics[2]["worstDb"] >= metrics[0]["worstDb"]
        results[name] = dict(lead=lead[0]["requestId"], sections=plan, metrics=metrics)
        print(name, metrics, flush=True)
        compare(root / (name+".wav"), [mix(lead[1], x) for x in (takes[0][1], low)])
        with wave.open(str(root / (name+"-lower.wav")), "wb") as stream:
            stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            stream.writeframes(low)
    (root / "preview.json").write_bytes(encode(dict(startFrame=21600, rateHz=48000,
        frameCount=len(low)//2, candidates=[t[0]["requestId"] for t in takes],
        phases=[k/16 for k in range(16)], results=results)))


def check_edit(root):
    plan = json.loads((root / "preview.json").read_bytes())["results"]["extended"]["sections"]
    k = plan[-1]["index"]
    data = json.loads(harmony())
    data["tracks"][1]["clips"][0]["notes"][-1]["pitch"] += 2
    source = encode(data)
    (root / "edit.ostf").write_bytes(source)
    for label, prior in (("extended-edit", folder(k)), ("extended-fresh", None)):
        modes = save(root, label, "extended", k/16, prior, source)
        assert modes == ["full", "partial" if prior else "full"]
    for i in range(2):
        assert previous(root / "extended-edit", i) == previous(root / "extended-fresh", i)
    cut = plan[-1]["span"][0]
    fresh = previous(root / "extended-fresh", 1)[1]
    old = previous(root / folder(k), 1)[1]
    assert fresh != old and fresh[:2*cut] == old[:2*cut]
    with wave.open(str(root / "extended-lower.wav"), "rb") as stream:
        prefix = stream.readframes(cut)
    partial = previous(root / "extended-edit", 1)[1]
    assert prefix+partial[2*cut:] == prefix+fresh[2*cut:]
    assert previous(root / "extended-fresh", 0)[1] == previous(root / "extended", 0)[1]


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
    check_edit(destination)
