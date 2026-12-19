"""Offline high-register listening pack with independently rendered null pairs."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import secrets
import sys

from blind_expression import summarize
from blind_phrase import blind, encode
from blind_turn import page
from check_balanced_breath import BASE, COMPACT, EXTENDED, read_stem, run
from check_n_fundamental import scores
from check_ni_range import OPTIONS
from reuse import previous

REGISTERS = {"high": 86, "control": 65}
SCORES = {"high-lead": "high", "high-harmony": "high", "high-duet": "high", "control-duet": "control"}
CASES = [(profile, part) for profile in ("extended", "compact") for part in SCORES]
CONTROLS = {case for case in CASES if case[1] == "control-duet"}


def render_pair(args):
    root, profile, mode, register = args
    lead, lower = (EXTENDED, COMPACT) if profile == "extended" else (COMPACT, EXTENDED)
    flags = [*BASE, "--breath-fade", *OPTIONS, "--ni-bridge", "--ni-balance"]
    if mode == "revised":
        flags.append("--ni-range")
    source = (root/f"{register}.ostf").read_bytes()
    dest = root/f"{profile}-{mode}"/register
    run(source, dest, lower+flags, routes={"voice.lead": lead+flags}, strict=True, mix=True, voice_ends=True)
    print(profile, mode, register, flush=True)


def render_all(root):
    root.mkdir(parents=True)
    for register, top in REGISTERS.items():
        (root/f"{register}.ostf").write_bytes(scores(top)[0])
    jobs = []
    for profile in ("extended", "compact"):
        for mode in ("base", "revised"):
            (root/f"{profile}-{mode}").mkdir()
            jobs.extend((root, profile, mode, register) for register in REGISTERS)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(render_pair, jobs))


def read_clip(folder, part):
    file = {"high-lead": "0.wav", "high-harmony": "1.wav"}.get(part, "mix.wav")
    return tuple(read_stem(folder/SCORES[part]/file))


def check_sources(root):
    for register, top in REGISTERS.items():
        data = (root/f"{register}.ostf").read_bytes()
        if data != scores(top)[0]:
            raise ValueError("unexpected listening score")
        for profile in ("extended", "compact"):
            folders = [root/f"{profile}-{mode}"/register for mode in ("base", "revised")]
            for v in range(2):
                (old, raw, _), (job, pcm, _) = [previous(d, v) for d in folders]
                if (job["sourceSha256"] != hashlib.sha256(data).hexdigest() or job["unsupported"]
                        or old.keys() != job.keys()
                        or {k for k in old if old[k] != job[k]} != {"capabilities", "requestId"}):
                    raise ValueError("different inputs or unsupported phones")
                if (old["capabilities"].get("niRange") or not job["capabilities"].get("niRange")
                        or (pcm == raw) != (register == "control")):
                    raise ValueError("incorrect treatment or control")


def pack(root, seed=None):
    check_sources(root)
    blind(root, secrets.randbits(63) if seed is None else seed, cases=CASES,
          reader=read_clip, controls=CONTROLS)
    key = json.loads((root/"key.json").read_bytes())
    for row in key["pairs"]:
        score = SCORES[row["part"]]+".ostf"
        row.update(score=score, scoreSha256=hashlib.sha256((root/score).read_bytes()).hexdigest(),
                   frames=len(read_clip(root/(row["profile"]+"-base"), row["part"])))
    (root/"key.json").write_bytes(encode(key))
    page(root, CASES, frames={row["file"]: row["frames"] for row in key["pairs"]})


def results(root, answers):
    check_sources(root)
    return summarize(root, answers, cases=CASES, scores=SCORES, reader=read_clip, controls=CONTROLS)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        render_all(root)
        pack(root)
    elif len(sys.argv) == 3:
        report = results(Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_bytes()))
        sys.stdout.buffer.write(encode(report))
    else:
        raise SystemExit("blind_ni.py NEW_FOLDER | FOLDER RESPONSES.json")
