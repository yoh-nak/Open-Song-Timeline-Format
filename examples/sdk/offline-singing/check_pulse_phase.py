"""Choose one lower pulse phase over a bilingual duet, then pin it for edits."""
import base64
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_moon import command, encode, lead_choices, moon, take
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from duet_preview import vowel_mask
from negotiate import run
from reuse import previous


def measure(lead, lower, span=None):
    """Compare summed power with independent power in joint vowel windows."""
    (a, left, _), (b, right, _) = lead, lower
    if (a["pcm"] != b["pcm"] or a["pcm"]["rateHz"] != 48000 or len(left) != len(right)
            or a["sourceSha256"] != b["sourceSha256"]):
        raise ValueError("expected two aligned 48 kHz stems of the same score")
    x, y = samples(left), samples(right)
    masks = [vowel_mask(job, len(x)) for job in (a, b)]
    gains = []
    for start in range(0, len(x)-1920+1, 960):
        stop = start+1920
        if span is not None and (start < span[0] or stop > span[1]):
            continue
        if any(mask.find(b"\0", start, stop) >= 0 for mask in masks):
            continue
        xx = yy = xy = 0
        for i in range(start, stop):
            xx += x[i]*x[i]
            yy += y[i]*y[i]
            xy += x[i]*y[i]
        if min(xx, yy) <= 1920*100**2:
            continue
        gains.append(10*math.log10(max(.001, 1+2*xy/(xx+yy))))
    if not gains:
        raise ValueError("no jointly voiced vowel windows")
    return dict(windows=len(gains), worstDb=min(gains), bestDb=max(gains),
                rmsDb=math.sqrt(sum(v*v for v in gains)/len(gains)))


def save(root, label, name, phase, prior=None, data=None):
    source = data or moon()
    lower = command("compact-wide", True)+["--pulse-phase", str(phase)]
    reports = run(source, root / label, lower, routes={"voice.lead": command(name, True)},
                  strict=True, mix=True, voice_choices={"voice.lead": lead_choices(source)},
                  reuse=root / prior if prior else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "moon.ostf").write_bytes(moon())
    (root / "lead.json").write_bytes(lead_choices(moon()))
    modes = save(root, "extended", "extended", 0)
    assert modes == ["full", "full"]
    rows = []
    for k in range(8):
        phase = k/8
        label = f"p{k}"
        modes = save(root, label, "compact", phase, "p0" if k else "extended")
        assert modes == (["reused", "full"] if k else ["full", "reused"])
        lower = previous(root / label, 1)
        scores = [measure(previous(root / v, 0), lower) for v in ("extended", "p0")]
        rows.append(dict(folder=label, phase=phase, scores=scores,
                         cost=max(row["rmsDb"] for row in scores)))
    best = min(rows, key=lambda r: r["cost"])
    (root / "selection.json").write_bytes(encode(dict(candidates=rows, selected=best["phase"])))
    modes = save(root, "switch", "extended", best["phase"], best["folder"])
    assert modes == ["full", "reused"]
    data = json.loads(moon())
    data["tracks"][1]["clips"][0]["notes"][-1]["pitch"] += 2
    edit = encode(data)
    (root / "edit.ostf").write_bytes(edit)
    for label, prior in (("edit", "switch"), ("fresh", None)):
        modes = save(root, label, "extended", best["phase"], prior, edit)
        assert modes == (["reused", "partial"] if prior else ["full", "full"])


def pulse_positions(job, pcm, profile="compact-wide"):
    # Rests may contribute silent PCM without calling the oscillator.
    positions = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        positions.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        result = render(job, job["capabilities"], PROFILES[profile])
    assert base64.b64decode(result["audio"]) == pcm
    assert positions
    return positions


def verify(root):
    selection = json.loads((root / "selection.json").read_bytes())
    rows = selection["candidates"]
    best = min(rows, key=lambda r: r["cost"])
    assert best["phase"] == selection["selected"] == .625
    assert best["cost"] < rows[0]["cost"]/2
    for before, after in zip(rows[0]["scores"], best["scores"]):
        assert before["windows"] == after["windows"]
        assert after["worstDb"] > before["worstDb"]+2
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert take(root / "edit", "duet") == take(root / "fresh", "duet")
    chosen = root / best["folder"]
    assert previous(root / "extended", 0) == previous(root / "switch", 0)
    assert previous(root / "p0", 0) == previous(chosen, 0)
    assert previous(root / "switch", 1) == previous(chosen, 1)
    base, old, _ = previous(root / "p0", 1)
    job, pcm, states = previous(chosen, 1)
    for key in ("pcm", "tempos", "notes", "phonemes", "pitchCurves", "alignments", "units"):
        assert job[key] == base[key]
    assert pcm != old and len(pcm) == len(old) == 211680*2
    original = pulse_positions(base, old)
    shifted = pulse_positions(job, pcm)
    print("pulse calls", len(original), flush=True)
    assert shifted == [(v+best["phase"]) % 1 for v in original]
    for k in (8, 10, 17, 23):
        part = suffix(job, states[k], k)
        reply = render(part, job["capabilities"], PROFILES["compact-wide"])
        assert reply["checkpoints"] == states[k:]
        assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-21600):]
    for name, a, b, part in (("extended", "extended", "switch", "duet"),
                            ("compact", "p0", best["folder"], "duet"),
                            ("lower", "p0", best["folder"], "lower")):
        compare(root / (name+".wav"), [take(root / label, part) for label in (a, b)])
    print(rows[0], best)


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
