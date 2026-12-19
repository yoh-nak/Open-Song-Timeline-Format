"""Compare lower-part vibrato phase on the same ending in two singer assignments."""
import base64
import hashlib
import json
from pathlib import Path
import secrets
from statistics import correlation, mean, pstdev
import struct
import sys
import wave

from blind_expression import summarize
from blind_phrase import blind
from blind_turn import page
from check_vibrato_phase import (PROFILES, capabilities, contour, encode, previous,
                                read_stem, render, samples, wind)
from wind_song import connected_singer

PAIRS = {"early": (0, 60), "late": (0, -60), "opposite": (-60, 60), "control": (0, 0)}
CASES = [(name, part) for name in ("extended", "compact") for part in PAIRS]
CONTROLS = {case for case in CASES if case[1] == "control"}
FRAMES = 86880


def clip(folder, part):
    name, mode = folder.name.split("-")
    degrees = PAIRS[part][("base", "revised").index(mode)]
    return read_stem(folder.parent/f"{name}-{degrees}.wav")


def prepare(source, root, name):
    tag = "-swap" if name == "compact" else ""
    old, new = [source/(k+tag) for k in ("old", "new")]
    lead = previous(old, 0)
    if lead != previous(new, 0):
        raise ValueError("lead changed")
    before, after = previous(old, 1), previous(new, 1)
    job, raw, states = before
    command = connected_singer(name)+["--phrase-v7", "--z-entry", "--z-opening"]
    digest = hashlib.sha256(wind()).hexdigest()
    for request, pcm, points in (lead, before, after):
        if (request["sourceSha256"] != digest or request["unsupported"] or len(pcm) != 423360
                or request["pcm"]["startFrame"] != 21600 or points[29]["frame"] != 196800):
            raise ValueError("unexpected wind stem")
    if (job["capabilities"] != capabilities(command)
            or after[0]["capabilities"] != capabilities(command+["--vibrato-phase", "-60"])
            or {k for k in job if job[k] != after[0][k]} != {"capabilities", "requestId"}):
        raise ValueError("unexpected treatments")
    melody = contour(lead)
    rows = []
    for degrees, entry, folder in ((0, before, old), (-60, after, new), (60, None, None)):
        if entry is None:
            # A changed engine identity requires a fresh render, never a
            # checkpoint from one of the other phase settings.
            caps = capabilities(command+["--vibrato-phase", "60"])
            result = render(dict(job, capabilities=caps), caps, PROFILES[name])
            entry = (job, base64.b64decode(result["audio"]), result["checkpoints"])
        if entry[1][:2*187680] != raw[:2*187680] or entry[2][:30] != states[:30]:
            raise ValueError("unexpected change before vibrato onset")
        mix = tuple((a+b)//2 for a, b in zip(samples(lead[1]), samples(entry[1]), strict=True))
        if folder and mix != read_stem(folder/"mix.wav"):
            raise ValueError("mix and stems disagree")
        ending = mix[-FRAMES:]
        if ending[0] or ending[-1]:
            raise ValueError("audition cut outside silence")
        with wave.open(str(root/f"{name}-{degrees}.wav"), "wb") as out:
            out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            out.writeframes(struct.pack(f"<{FRAMES}h", *ending))
        lower = contour(entry)
        gap = [a-b for a, b in zip(melody, lower, strict=True)]
        rows.append(dict(lower=name, degrees=degrees, correlation=correlation(melody, lower),
                         meanLowerCents=mean(lower), intervalMeanCents=mean(gap),
                         intervalSdCents=pstdev(gap), intervalPeakCents=max(map(abs, gap))))
    return rows


def pack(source, root):
    if (source/"wind.ostf").read_bytes() != wind():
        raise ValueError("unexpected score")
    root.mkdir(parents=True)
    (root/"wind.ostf").write_bytes(wind())
    rows = prepare(source, root, "extended")+prepare(source, root, "compact")
    (root/"intervals.json").write_bytes(encode(rows))
    blind(root, secrets.randbits(63), cases=CASES, reader=clip, controls=CONTROLS)
    key = json.loads((root/"key.json").read_bytes())
    for item in key["pairs"]:
        item.update(score="wind.ostf", scoreSha256=hashlib.sha256(wind()).hexdigest(), frames=FRAMES)
    (root/"key.json").write_bytes(encode(key))
    page(root, CASES, frames=FRAMES)


def results(root, answers):
    if (root/"wind.ostf").read_bytes() != wind():
        raise ValueError("unexpected score")
    report = summarize(root, answers, cases=CASES, scores=dict.fromkeys(PAIRS, "wind"),
                       reader=clip, controls=CONTROLS)
    # The meaning of A/B and base/revised changes by pair. Never pool them.
    trials = []
    for row in report["trials"]:
        a, b = PAIRS[row["feature"]]
        pick = row["preference"]
        trials.append(dict(file=row["file"], lower=row["profile"], notes=row["notes"],
                           preference={None: "unanswered", "tie": "tie", "base": a, "revised": b}[pick],
                           takes=[dict(degrees=a, **row["base"]), dict(degrees=b, **row["revised"])]))
    return dict(trials=trials, controls=report["controls"])


if __name__ == "__main__":
    if len(sys.argv) == 3:
        pack(Path(sys.argv[1]), Path(sys.argv[2]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--score":
        report = results(Path(sys.argv[2]), json.loads(Path(sys.argv[3]).read_bytes()))
        sys.stdout.buffer.write(encode(report))
    else:
        raise SystemExit("blind_phase.py PHASE_FOLDER NEW_FOLDER | --score FOLDER RESPONSES.json")
