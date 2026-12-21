# SPDX-License-Identifier: MIT
"""Replay the pinned offset sweep with optional smoothing of retained ends only."""
import argparse
import base64
from collections import Counter
import html
import json
import math
from pathlib import Path
import struct

from pitch_edge_offsets import EXAMPLES, _render, _require, _sha, classify
from pitch_edge_study import EDGE, GUARD, RATE, compare, energy, peak
from pitch_offset_preview import snippet
from pitch_session import _document, _json

INDEX = "c786b8321b1f00ab94eebf6b64f8ebc868b041f4180d5eac592a46246edcf2e7"


def smooth(source, base):
    """One symmetric pass. The context and both window endpoints stay exact."""
    _require(len(source) == len(base) == GUARD+1 and source[:2] == base[:2], "bad join")
    cap, guard, power = peak(source, EDGE), peak(base, GUARD), energy(base)
    if not power or peak(base, EDGE) <= cap:
        return base, 0
    corrections = []
    for i in range(2, EDGE):
        weight = (1 - math.cos(2*math.pi*(i-1)/(EDGE-1))) / 2
        corrections.append(weight*(base[i-1] - 2*base[i] + base[i+1])/4)
    for step in range(1, 17):
        trial = base.copy()
        for i, delta in enumerate(corrections, 2):
            trial[i] = round(base[i] + step/16*delta)
        level = energy(trial)
        if (peak(trial, EDGE) <= cap and peak(trial, GUARD) <= guard and level
                and abs(10*math.log10(level/power)) <= .25):
            return trial, step
    return base, 0


def refine(x, previous, ends):
    output, events = previous.copy(), []
    for side, end in zip((1, -1), ends, strict=True):
        if classify(end) != "retained":
            continue
        dry, old = [v[::side][:GUARD+1] for v in (x, previous)]
        new, step = smooth(dry, old)
        for i in range(2, EDGE):
            output[i if side == 1 else -1-i] = new[i]
        events.append(dict(side="start" if side == 1 else "end", steps16=step,
                           peak10=[peak(v, EDGE) for v in (dry, old, new)],
                           peak25=[peak(v, GUARD) for v in (old, new)],
                           deltaDb=round(10*math.log10(energy(new)/energy(old)), 5) if step else 0,
                           changed=sum(a != b for a, b in zip(old, new))))
    return output, events


def run(takes, folder, output):
    data = _document(folder / "index.json")
    _require(_sha(data) == INDEX, "expected original offset sweep")
    refs = _json(_document(EXAMPLES / "pitch_listen.json"))
    counts, results = Counter(), []
    page = ['<!doctype html><meta charset="utf-8"><title>Pitch A/B</title>',
            '<style>body{margin:3em auto;max-width:640px;font:17px system-ui}audio{width:100%}</style>',
            '<h1>単音歌唱 ＋200セント</h1><p>小音量で、境界のクリック、音量と音色を比較してください。</p>',
            html.escape(refs["credits"])]
    for row in _json(data)["ranges"]:
        a, b = row["start"], row["end"]
        with (takes / (row["name"]+"_long_straight_a.wav")).open("rb") as stream:
            raw = stream.read(45 + 2*next(r["inputFrames"] for r in refs["results"]
                                         if r["file"] == Path(stream.name).name))
        x = list(struct.unpack_from(f"<{b-a+2}h", raw, 44+2*(a-1)))
        for edit in row["edits"]:
            record = _document(folder / edit["record"])
            _require(_sha(record) == edit["sha256"], "stale replay")
            saved = _json(record)
            info = _json(saved["analysis"])
            _require(_sha(raw) == info["source"]["sha256"], "wrong take")
            pcm, spans = _render(x[1:-1], info, _sha(saved["analysis"].encode()), _json(saved["curve"]))
            y = [x[0], *struct.unpack(f"<{b-a}h", pcm), x[-1]]
            old, ends = compare(x, y)
            prefix, suffix = raw[:44+2*a], raw[44+2*b:]
            before = prefix + struct.pack(f"<{b-a}h", *old[1:-1]) + suffix
            _require(spans == row["spans"] and ends == edit["edges"]
                     and _sha(prefix+pcm+suffix) == saved["baselineSha256"]
                     and _sha(before) == saved["wavSha256"], "replay drift")
            new, events = refine(x, old, ends)
            counts.update(classify(e) for e in ends)
            left, right = [EDGE if classify(e) == "retained" else 2 for e in ends]
            _require(new[:2] == old[:2] and new[-2:] == old[-2:]
                     and new[left:-right] == old[left:-right], "unexpected sample change")
            after = prefix + struct.pack(f"<{b-a}h", *new[1:-1]) + suffix
            results.append(dict(record=edit["record"], sha256=_sha(after), events=events))
            if events:
                print(edit["record"], events)
                page.append(f'<h2>{a} – {b} frames</h2>')
                for event in events:
                    pos = .1 if event["side"] == "start" else .1+(b-a)/RATE
                    page.append(f'<p>{event["side"]} {pos:.4f} s</p>')
                for label, wav in (("元音声", raw), ("従来の試験処理", before), ("平滑化あり", after)):
                    clip = snippet(wav, a-RATE//10, b+RATE//10)
                    page.append(f'{label}<audio controls src="data:audio/wav;base64,{base64.b64encode(clip).decode()}"></audio>')
    page.append('<script>for(const a of document.querySelectorAll("audio")){a.volume=.3;'
                'a.onplay=()=>{for(const b of document.querySelectorAll("audio"))if(a!==b)b.pause()}}</script>')
    print(counts, len(results))
    output.mkdir()
    report = dict(format="pitch-edge-smooth/1", indexSha256=INDEX, counts=counts, results=results)
    (output/"report.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    (output/"compare.html").write_text("\n".join(page), encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("takes", "folder", "output"):
        parser.add_argument(name, type=Path)
    run(**vars(parser.parse_args()))
