"""Choose a whole lower take for two aligned, octave-doubled offline voices."""
import json
from pathlib import Path
import struct
import sys
import wave

from check_palatal_flow import compare, samples
from check_pulse_phase import measure
from duet_preview import VOWELS
from reuse import previous
from unison_mix import settings


def signature(job):
    return {k: v for k, v in job.items() if k not in ("requestId", "capabilities")}


def select(base, candidate):
    lead, low = [previous(base, k) for k in range(2)]
    other, shifted = [previous(candidate, k) for k in range(2)]
    a, b, c = lead[0], low[0], shifted[0]
    if (lead != other or signature(b) != signature(c) or settings(b) != settings(c)
            or a["unsupported"] or b["unsupported"] or a["pitchCurves"] or b["pitchCurves"]):
        raise ValueError("expected the same lead and only a lower pulse-phase change, without bends")
    notes = a["notes"]
    if not notes or len(notes) != len(b["notes"]) or any(
            x["midi"]-y["midi"] != 12 or x["startFrame"] != y["startFrame"]
            or x["endFrame"] != y["endFrame"] for x, y in zip(notes, b["notes"])):
        raise ValueError("expected simultaneous octave notes")
    gates = [[(p["startFrame"], p["endFrame"], p["symbol"]) for p in j["phonemes"]]
             for j in (a, b)]
    if not gates[0] or gates[0] != gates[1] or gates[0][-1][2] not in VOWELS:
        raise ValueError("expected matching phonemes ending on a shared vowel")
    start, end, _ = gates[0][-1]
    origin = a["pcm"]["startFrame"]
    span = (max(start, end-9600)-origin, end-origin)
    rows = []
    mixes = []
    for take in (low, shifted):
        rows.append(dict(requestId=take[0]["requestId"],
                         phase=take[0]["capabilities"].get("pulsePhaseCycles", 0),
                         phrase=measure(lead, take), release=measure(lead, take, span)))
        mixes.append([(x+y)//2 for x, y in zip(samples(lead[1]), samples(take[1]), strict=True)])
    # Keep one phase for the whole phrase. Do not trade a worse ending for
    # a better average, or mask cancellation with excess reinforcement.
    use = True
    for region in ("phrase", "release"):
        x, y = [row[region] for row in rows]
        use &= (x["windows"] == y["windows"] and y["worstDb"] >= x["worstDb"]
                and y["bestDb"] <= max(1., x["bestDb"]) and y["rmsDb"] <= x["rmsDb"])
    use &= rows[1]["phrase"]["rmsDb"] < rows[0]["phrase"]["rmsDb"]
    return mixes, dict(selected=int(use), sourceSha256=a["sourceSha256"], lead=a["requestId"],
                       startFrame=origin, frameCount=len(mixes[0]), rateHz=48000, takes=rows)


def save(base, candidate, output):
    mixes, report = select(base, candidate)
    output.mkdir(parents=True, exist_ok=False)
    x = mixes[report["selected"]]
    with wave.open(str(output/"selected.wav"), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(x)}h", *x))
    compare(output/"compare.wav", mixes)
    (output/"selection.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    return report


if __name__ == "__main__":
    save(*map(Path, sys.argv[1:]))
