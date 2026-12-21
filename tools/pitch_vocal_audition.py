# SPDX-License-Identifier: MIT
"""Reopen the four pinned VocalSet edits in Node and prepare local listening evidence."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import tempfile

from pitch_audition import EXAMPLES, VARIANTS, check, excerpt, page, session_digest
from pitch_session import _document, _json, _require, _session, _sha
from pitch_session_demo import _read, _save, _verify
from portable_dsp_analysis import analyze_pcm_window


def measure(samples, windows, cents):
    # Same four aligned interior windows as the earlier single-take check.
    errors = []
    for row in windows[2:10:2]:
        start, end = row["startFrame"], row["endFrameExclusive"]
        after = analyze_pcm_window([s / 32768 for s in samples[start:end]],
                                   start_frame=start, sample_rate_hz=row["sampleRateHz"])
        _require(after["pitchHz"] is not None and after["periodicity"] >= .95,
                 f"unreliable output at {start}")
        errors.append(1200 * math.log2(after["pitchHz"] / row["pitchHz"]) - cents)
    _require(len(errors) == 4, "unexpected window count")
    return dict(meanAbsCents=round(sum(map(abs, errors)) / len(errors), 4),
                errorsCents=[round(v, 4) for v in errors])


def edges(before, after, a, b, rate):
    width = rate // 100
    _require(0 < a < b < len(before) == len(after) and b-a >= 2*width, "missing context")
    for i in (a, b):
        _require(before[i-1:i+1] == after[i-1:i+1], "edge samples changed")

    def peaks(data):
        return [max(abs(data[j] - data[j-1]) for j in positions)
                for positions in (range(a, a+width), range(b-width+1, b+1))]

    return [peaks(before), peaks(after)]


def reopen(node, source, analysis, curve, output, receipt):
    prior = output.with_suffix(".receipt.json")
    _save(prior, receipt)
    other = output.with_suffix(".node.wav")
    process = subprocess.run([node, EXAMPLES / "pitch_render.cjs", "reopen", source, analysis,
                              curve, other, prior], capture_output=True, timeout=60)
    _require(process.returncode == 0, "Node replay failed: " + process.stderr.decode(errors="replace"))
    _require(_json(process.stdout) == receipt and output.read_bytes() == other.read_bytes(),
             "host mismatch")


def run(directory, node):
    rows = _json(_document(EXAMPLES / "pitch_listen.json"))["results"]
    takes = {r["file"]: r for r in rows if r["cents"] == 200}
    _require(len(takes) == 4, "expected four recordings")
    tasks, clips, bindings, results = [], {}, {}, {}
    for filename, row in sorted(takes.items()):
        name = filename.split("_")[0]
        a = row["startFrame"]
        b = a + row["frameCount"]
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            source, analysis = work / "original.wav", work / "analysis.json"
            with (directory / filename).open("rb") as stream:
                raw = stream.read(45 + 2 * row["inputFrames"])
            _require(_sha(raw) == row["sourceSha256"], f"wrong recording: {filename}")
            source.write_bytes(raw)
            info = _session(source, analysis, regions=[[a, b, "mono"]])
            _require(info["spans"] == [[a, b, "voiced"]], f"not fully voiced: {filename}")
            windows = _json(_document(analysis))["windows"]
            rate, x = _read(source)
            _require(rate == 44100 and b-a == 7728 and len(windows) == 11, "fixture changed")
            results[name] = dict(rangeFrames=[a, b], frames=len(x),
                                 meanHz=round(sum(r["pitchHz"] for r in windows)/len(windows), 2))
            views = [(name + "-pitch", name, a-rate//4, b+rate//4,
                      name + " ｜ 移調", "中央の母音の音程と音色を原音と比較"),
                     (name + "-edges", name, a-rate//10, b+rate//10,
                      name + " ｜ 境界", "開始から約0.10秒と0.28秒でクリックや途切れが増えていないか")]
            tasks.extend(views)
            for task, _, start, end, *_ in views:
                clips[task + "/source"] = excerpt(raw, start, end)
            for key in VARIANTS:
                cents = {"up": 200, "down": -200, "ramp": None}[key]
                points = ([[a, cents], [b, cents]] if cents is not None else
                          [[a, -100], [(a+b)//2, 100], [b, 0]])
                curve, output = work / (key + ".curve.json"), work / (key + ".wav")
                _save(curve, dict(format="pitch-curve-v1", analysisSha256=info["analysisSha256"],
                                  points=points))
                receipt = _session(source, analysis, curve=curve, destination=output)
                _require(receipt["spans"] == info["spans"] and receipt["outputFrames"] == len(x)
                         and receipt["latencyFrames"] == receipt["tailFrames"] == 0, "wrong timing")
                reopen(node, source, analysis, curve, output, receipt)
                bindings[name + "/" + key] = receipt
                metrics = _verify(source, output, receipt, False)
                _, y = _read(output)
                metrics["edgePeakStepsPCM16"] = edges(x, y, a, b, rate)
                if cents is not None:
                    metrics.update(measure(y, windows, cents))
                results[name][key] = metrics
                edited = output.read_bytes()
                for task, _, start, end, *_ in views:
                    clips[task + "/" + key] = excerpt(edited, start, end)
    return session_digest(bindings, clips, tasks), tasks, clips, results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--node", default="node")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", type=Path)
    mode.add_argument("--check", type=Path)
    args = parser.parse_args()
    try:
        digest, tasks, clips, results = run(args.directory, args.node)
        if args.build:
            content = page(digest, clips, tasks)
            with args.build.open("x", encoding="utf8", newline="\n") as stream:
                stream.write(content)
            print(json.dumps(dict(sessionSha256=digest, clips=len(clips), results=results)))
        else:
            print(json.dumps(check(_document(args.check), digest, tasks)))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"vocal audition: {exc}\n")
