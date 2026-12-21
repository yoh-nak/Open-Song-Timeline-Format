# SPDX-License-Identifier: MIT
"""Build a local fixed-context comparison for the f2 upward offset sweep."""
import argparse
import base64
import html
import io
import json
import math
from pathlib import Path
import struct
import wave

from pitch_edge_offsets import EXAMPLES, RATE, _render, _require, _sha, classify, offsets
from pitch_edge_study import EDGE, GUARD, blend, compare, energy, peak
from pitch_session import _document, _json


def explain(source, base, end):
    """Diagnose a bypass without relaxing the renderer's acceptance thresholds."""
    state = classify(end)
    result = dict(state=state, **end)
    if state != "retained":
        return result
    cap = peak(source, EDGE)
    power = energy(base)
    candidates = [blend(source, base, step) for step in range(1, 17)]
    feasible = [t for t in candidates if peak(t, EDGE) <= cap]
    safe = [t for t in feasible if peak(t, GUARD) <= peak(base, GUARD)]
    if not feasible:
        result.update(reason="peak", lowestPeak=min(peak(t, EDGE) for t in candidates))
    elif not safe:
        result.update(reason="guard")
    else:
        changes = [abs(10*math.log10(energy(t)/power)) for t in safe if power and energy(t)]
        if changes:
            _require(min(changes) > .25, "unexpected bypass")
            result.update(reason="level", minAbsDb=round(min(changes), 4))
        else:
            result.update(reason="silence")
    return result


def snippet(raw, start, stop):
    # Keep the same clock, gain and context for all placements. Taper only
    # the outer cut, over 220 samples well outside the edited selection.
    samples = list(struct.unpack_from(f"<{stop-start}h", raw, 44 + 2*start))
    for i in range(220):
        for j in (i, -1-i):
            samples[j] = round(samples[j]*i/219)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wav:
        wav.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        wav.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    return buf.getvalue()


def prepare(takes, folder):
    refs = _json(_document(EXAMPLES / "pitch_listen.json"))
    ref = next(r for r in refs["results"] if r["file"] == "f2_long_straight_a.wav" and r["cents"] == 200)
    with (takes / ref["file"]).open("rb") as f:
        raw = f.read(45 + 2*ref["inputFrames"])
    _require(_sha(raw) == ref["sourceSha256"], "wrong take")
    report = _json(_document(folder / "index.json"))
    _require(report["format"] == "pitch-edge-offsets/1", "wrong index")
    rows = [r for r in report["ranges"] if r["name"] == "f2"]
    _require([r["offset"] for r in rows] == list(map(list, offsets())), "incomplete sweep")
    first = ref["startFrame"]
    last = first + ref["frameCount"]
    start, stop = first - RATE//10, last + RATE//10
    clips, views = {}, []

    def add_clip(wav):
        data = snippet(wav, start, stop)
        digest = _sha(data)
        clips[digest] = base64.b64encode(data).decode()
        return digest

    original = add_clip(raw)
    for row in rows:
        left, right = row["offset"]
        a, b = first + left, last + right
        _require([a, b] == [row["start"], row["end"]] and row["spans"] == [[a, b, "voiced"]],
                 "unexpected interval")
        cases = [e for e in row["edits"] if e["key"] == "up"]
        _require(len(cases) == 1, "missing or duplicate up edit")
        case = cases[0]
        filename = f"f2-{a}-{b}-up.json"
        data = _document(folder / filename)
        _require(case["record"] == filename and _sha(data) == case["sha256"], "stale record")
        saved = _json(data)
        info, curve = _json(saved["analysis"]), _json(saved["curve"])
        _require(saved["format"] == "pitch-edge-replay/1" and saved["policy"] == "cosine-441-1103-16-025/1"
                 and info["source"] == dict(sha256=ref["sourceSha256"], frames=ref["inputFrames"],
                                            sampleRateHz=RATE)
                 and info["regions"] == [[a, b, "mono"]] and curve["points"] == [[a, 200], [b, 200]],
                 "wrong session")
        x = list(struct.unpack_from(f"<{b-a+2}h", raw, 44 + 2*(a-1)))
        pcm, spans = _render(x[1:-1], info, _sha(saved["analysis"].encode()), curve)
        base = [x[0], *struct.unpack(f"<{b-a}h", pcm), x[-1]]
        trial, ends = compare(x, base)
        final = struct.pack(f"<{b-a}h", *trial[1:-1])
        _require(spans == row["spans"] and ends == case["edges"]
                 and [e["steps16"] for e in ends] == saved["steps16"]
                 and _sha(final) == saved["selectionSha256"], "wrong edge result")
        view = dict(offset=row["offset"], start=a, end=b,
                    edges=[explain(x[::side][:GUARD+1], base[::side][:GUARD+1], e)
                              for side, e in zip((1, -1), ends)])
        for key, selection, field in (("base", pcm, "baselineSha256"), ("trial", final, "wavSha256")):
            rendered = raw[:44+2*a] + selection + raw[44+2*b:]
            _require(_sha(rendered) == saved[field], "wrong render")
            view[key] = add_clip(rendered)
        views.append(view)
    return dict(original=original, clips=clips, views=views, start=start, stop=stop), refs["credits"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        state, credits = prepare(args.takes, args.folder)
        template = Path(__file__).with_suffix(".html").read_text("utf8")
        content = template.replace("@CREDITS@", html.escape(credits)).replace("@STATE@", json.dumps(state))
        with args.output.open("x", encoding="utf8", newline="\n") as f:
            f.write(content)
        print(len(state["views"]), "placements,", len(state["clips"]), "unique clips")
    except (OSError, ValueError, KeyError, TypeError, RecursionError, struct.error) as exc:
        parser.exit(2, f"pitch offset preview: {exc}\n")
