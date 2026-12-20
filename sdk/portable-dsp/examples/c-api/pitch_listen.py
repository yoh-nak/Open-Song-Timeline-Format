# SPDX-License-Identifier: MIT
"""Prepare randomized listening pairs from locally supplied pinned recordings."""

import argparse
import csv
import hashlib
import html
import json
from pathlib import Path
import random
import struct
import wave

from measure_pitch_range import _audit


def _pair(directory, number, rate, start, count, before, after, swap):
    # Keep identical context, gain and duration. Score only the internal joins.
    pad = rate // 4
    end = start + count
    if start < pad or end + pad > len(before):
        raise ValueError("Insufficient surrounding audio")
    for label, samples in zip("AB", (after, before) if swap else (before, after)):
        with (directory / f"{number:02}-{label}.wav").open("xb") as stream:
            with wave.open(stream, "wb") as wav:
                wav.setparams((1, 2, rate, 0, "NONE", "not compressed"))
                excerpt = samples[start - pad:end + pad]
                wav.writeframes(struct.pack(f"<{len(excerpt)}h", *excerpt))
    return "A" if swap else "B"


def prepare(sources, target):
    manifest = json.loads(Path(__file__).with_name("pitch_listen.json").read_text("utf-8"))
    trials = manifest["results"]
    for row in trials:
        source = sources / row["file"]
        if hashlib.sha256(source.read_bytes()).hexdigest() != row["sourceSha256"]:
            raise ValueError(f"Wrong recording: {source.name}")
    rng = random.SystemRandom()
    rng.shuffle(trials)
    target.mkdir()
    listen = target / "listen"
    listen.mkdir()
    key = []
    ratings = []
    for number, case in enumerate(trials, 1):
        source = sources / case["file"]
        start = case["startFrame"]
        pcm = []
        result = _audit(source, start, case["cents"], capture=pcm)
        if result["sourceSha256"] != case["sourceSha256"]:
            raise ValueError("Changed source")
        if (any(result["seamStepChangePCM16"]) or max(map(abs, result["pitchErrorsCents"])) > 5
                or any(post > 2 * pre for pre, post in result["fadePeakStepsBeforeAfter"])):
            raise ValueError(f"Review measurement for {source.name}")
        rate = result["sampleRateHz"]
        count = result["frameCount"]
        edited = _pair(listen, number, rate, start, count, *pcm, rng.choice((False, True)))
        key.append(dict(pair=number, edited=edited, measurement=result))
        for label in "AB":
            ratings.append([f"{number:02}-{label}.wav", rate // 4, rate // 4 + count, "", ""])
    (listen / "CREDITS.txt").write_text(manifest["credits"] + "\n", encoding="utf-8")
    with (listen / "ratings.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["file", "entryFrame", "exitFrame", "entryClick", "exitClick"])
        writer.writerows(ratings)
    key_text = json.dumps(key, indent=2) + "\n"
    (target / "key.json").write_text(key_text, encoding="utf-8")
    run_id = hashlib.sha256(key_text.encode()).hexdigest()[:16]
    page = Path(__file__).with_suffix(".html").read_text("utf-8")
    page = page.replace("__CREDITS__", html.escape(manifest["credits"])).replace("__RUN__", run_id)
    (listen / "index.html").write_text(page, encoding="utf-8")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    prepare(args.sources, args.target)
