# SPDX-License-Identifier: MIT
"""Prepare or decode local A/B trials around natural breaks in VocalSet."""
import argparse
import base64
import contextlib
import json
import secrets
import sys
import tempfile
from pathlib import Path

from pitch_edge_listen import EXAMPLES, HALF, clip, identity, page, pairs, score
from pitch_session import _document, _json, _require, _sha
from pitch_transition_study import render_candidate
from test_pitch_phrases import check
from test_pitch_edges import CASES, check as check_edges
from test_pitch_motion import STARTS, verify as verify_motion
from test_pitch_native_adjacent import check as check_adjacent

# Absolute source frame positions from the two verified two-second analyses.
CENTERS = {"m2": (79380, 90972, 142860, 167580), "f1": (273420, 302676, 338556, 361620)}
EDGES = tuple(f"{singer}@{frame}" for singer, frames in CENTERS.items() for frame in frames)
# Binds all sixteen labeled WAV clips, independently of random trial order.
MANIFEST = "76f55d48ba399e41243e4782303fa9b838ade1951fa4736e174024f834511f92"


def excerpts(singer, raw, edited):
    _require(len(raw) == len(edited), "changed-length")
    clips = {}
    for center in CENTERS[singer]:
        _require(center >= HALF and 44+2*(center+HALF) <= len(raw), "short-context")
        for label, audio in (("baseline", raw), ("trial", edited)):
            clips[f"{singer}@{center}/{label}"] = clip(audio, center)
    return clips


PHRASE = "pitch-phrase-key/1"
ADJACENT = "pitch-adjacent-key/1"
SIDES = "pitch-sides-key/1"
DOUBLE = ("f1@448776:down-up", "m2@63480:up-down")
SIDE_EDGES = tuple(f"{join}:{side}:{other}" for join in DOUBLE
                   for side in ("before", "after") for other in ("off", "on"))
SIDE_MANIFEST = "9ba006014e62c8886b51aba1b761a768c8b3b23bd60c3016af3d229f00ef76c0"
ADJACENT_EDGES = ("f1@448776:down-up", "f1@448776:up-down", "f2@163944:down-up",
                  "m1@202584:down-up", "m2@63480:down-up", "m2@63480:up-down")
ADJACENT_MANIFEST = "ca7434eee44936a9a771f16e485144479adc7aff3b5d86e6dbe6e74c67d09a58"
FADES = "pitch-fade-key/1"
FADE_EDGES = ("m2@90615:up", "m2@143038:up", "m2@143038:down", "m2@167406:down",
              "f1@338616:up", "f1@361558:up", "f1@361558:down")
FADE_MANIFEST = "1fbd71f45c0045399eb1831073f2a1e32ca83ac8592249bacdfdabd821b7a220"
TRANSITION = "pitch-transition-key/1"
PEAKS = ("m2@166504:up", "m2@166575:down", "f1@361039:up", "f1@361035:down")
PEAK_MANIFEST = "ad3bd7b1ce0b5712279c5720d76918dd9cff909606fcf963ce94579d9a0e6c01"


def review_page(key, clips):
    content = page(key, clips)
    if key["format"] == SIDES:
        content = content.replace("中央の継ぎ目でクリックや音量の落ち込みが気になるか聴いてください。",
                                  "中央で移調の向きが切り替わります。直前と直後の両方に耳を傾け、"
                                  "クリックや音量の落ち込みを比べてください。")
    if key["format"] == ADJACENT:
        content = content.replace("中央の継ぎ目でクリックや音量の落ち込みが気になるか聴いてください。",
                                  "中央で移調の向きが切り替わります。AとBは同じ移調設定です。"
                                  "切り替わる前後のクリックや音量の落ち込みに注目してください。")
    if key["format"] == FADES:
        content = content.replace("中央の継ぎ目でクリックや音量の落ち込みが気になるか聴いてください。",
                                  "AとBの移調量は同じです。中央付近のクリックや音量の落ち込みに注目してください。")
    if key["format"] == TRANSITION:
        content = content.replace("中央の継ぎ目でクリックや音量の落ち込みが気になるか聴いてください。",
                                  "音程の好みは脇に置き、中央付近のクリックや音量の落ち込みに注目してください。")
    return content


def study(kind):
    _require(kind in (PHRASE, TRANSITION, FADES, ADJACENT, SIDES), "unknown-study")
    if kind == SIDES:
        return SIDE_EDGES, SIDE_MANIFEST, "pitch-sides-summary/1"
    if kind == ADJACENT:
        return ADJACENT_EDGES, ADJACENT_MANIFEST, "pitch-adjacent-summary/1"
    if kind == FADES:
        return FADE_EDGES, FADE_MANIFEST, "pitch-fade-summary/1"
    if kind == TRANSITION:
        return PEAKS, PEAK_MANIFEST, "pitch-transition-summary/1"
    return EDGES, MANIFEST, "pitch-phrase-summary/1"


def transition_clips(singer, start, raw, root, pair, *, fades=False):
    # Restore real context on both sides of the two-second edit, with no padding.
    lo, hi = 44+2*start, 44+2*(start+pair["checks"]["frames"])
    _require(raw[lo:hi] == (root/"clip.wav").read_bytes()[44:], "wrong-context")
    clips = {}
    for direction, cents in (("up", 200), ("down", -200)):
        pcm = (root/str(cents)/"preview.wav").read_bytes()[44:]
        _require(len(pcm) == hi-lo, "changed-length")
        if fades:
            rows, candidate = render_candidate(root, pair, direction, cents)
            baseline = raw[:lo]+pcm+raw[hi:]
            trial = raw[:lo]+candidate+raw[hi:]
            for row in rows:
                if not row["use"]:
                    continue
                center = start+row["joinFrame"]
                edge = f"{singer}@{center}:{direction}"
                _require(edge in FADE_EDGES and center >= HALF and 44+2*(center+HALF) <= len(raw),
                         "unexpected-fade")
                clips[edge+"/baseline"] = clip(baseline, center)
                clips[edge+"/trial"] = clip(trial, center)
            continue
        peaks = [side for span in pair["spans"] if "transitionSteps" in span
                 for side in span["transitionSteps"][direction].values()]
        best = max(peaks, key=lambda side: side["maxIncrease"])
        _require(best["maxIncrease"] > 0, "no-increase")
        center = start+best["maxIncreaseFrame"]
        edge = f"{singer}@{center}:{direction}"
        _require(edge in PEAKS and center >= HALF and 44+2*(center+HALF) <= len(raw),
                 "unexpected-transition")
        clips[edge+"/baseline"] = clip(raw, center)
        clips[edge+"/trial"] = clip(raw[:lo]+pcm+raw[hi:], center)
    return clips


def publish(folder, clips, kind=PHRASE):
    edges, manifest, _ = study(kind)
    hashes = {name: _sha(audio) for name, audio in clips.items()}
    _require(identity(hashes) == manifest, "unexpected-clips")
    order = pairs(edges)
    secrets.SystemRandom().shuffle(order)
    key = dict(format=kind, clips=hashes, order=order, nonce=secrets.token_hex(16))
    content = review_page(key, clips)
    if folder.exists():
        raise FileExistsError(folder)
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)/"review"
        stage.mkdir()
        (stage/"key.json").write_text(json.dumps(key, indent=2), "utf8")
        (stage/"listen.html").write_text(content, "utf8")
        stage.rename(folder)
    return identity(key)


def validate_key(key):
    _require(isinstance(key, dict) and set(key) == {"format", "clips", "order", "nonce"},
             "invalid-phrase-key")
    edges, manifest, _ = study(key["format"])
    _require(identity(key["clips"]) == manifest
             and isinstance(key["nonce"], str) and len(key["nonce"]) == 32
             and isinstance(key["order"], list) and len(key["order"]) == 3*len(edges)
             and all(pair in key["order"] for pair in pairs(edges)), "invalid-phrase-key")
    return edges


def decode(key, report):
    return score(key, report, validate_key(key))


def read_review(review):
    """Reuse verified excerpts without copying or executing the supplied HTML."""
    key = _json(_document(review/"key.json"))
    validate_key(key)
    with (review/"listen.html").open("rb") as stream:
        raw = stream.read(2**21+1)
    _require(len(raw) <= 2**21, "oversized-page")
    text = raw.decode().replace("\r\n", "\n")
    _, marker, rest = text.partition("const data = ")
    _require(marker, "missing-state")
    state = json.loads(rest.partition(";")[0])
    names = sorted(key["clips"], key=key["clips"].get)
    _require(isinstance(state, dict) and isinstance(state.get("audio"), list)
             and len(state["audio"]) == len(names), "invalid-audio")
    clips = {name: base64.b64decode(audio, validate=True)
             for name, audio in zip(names, state["audio"])}
    _require(all(_sha(v) == key["clips"][k] for k, v in clips.items()), "wrong-clip")
    _require(text == review_page(key, clips), "page-key-mismatch")
    return key["format"], clips


def reissue(review, folder):
    kind, clips = read_review(review)
    return publish(folder, clips, kind)


def side_clips(review):
    kind, clips = read_review(review)
    _require(kind == ADJACENT, "expected-adjacent-review")
    result = {}
    for join in DOUBLE:
        base, both = (clips[join+"/"+label] for label in ("baseline", "trial"))
        # Preserve the WAV header, outer fades and silence. Split both repetitions
        # at the verified cut where the two renders share the original samples.
        middle = 44+2*HALF
        for side in ("before", "after"):
            for other in ("off", "on"):
                context = both if other == "on" else base
                for label, version in (("baseline", base), ("trial", both)):
                    wav = bytearray(context)
                    for cut in (middle, len(base)-2*HALF):
                        start = cut-2*HALF if side == "before" else cut
                        wav[start:start+2*HALF] = version[start:start+2*HALF]
                    result[f"{join}:{side}:{other}/{label}"] = bytes(wav)
    return result


def _repeat(choices):
    """Classify a session after mapping A/B back to the two audio versions."""
    if choices.get("unsure"):
        return "unsure"
    if len(choices) == 1:
        return next(iter(choices))
    return "oneSame" if choices.get("same") else "oppositeVersions"


def summarize(records):
    """Each session contributes two ordered comparisons and one control per boundary."""
    seen = set()
    totals = {}
    for key, report in records:
        result = decode(key, report)
        if not seen:
            kind = key["format"]
            edges, manifest, output = study(kind)
            for edge in edges:
                controls = dict.fromkeys(("A", "B", "same", "unsure"), 0)
                patterns = ("baseline", "trial", "same", "oppositeVersions", "oneSame", "unsure")
                totals[edge] = dict(comparisons=dict.fromkeys(("baseline", "trial", "same", "unsure"), 0),
                                    controls=controls, repeatsByControl={
                                        c: dict.fromkeys(patterns, 0) for c in controls})
        _require(key["format"] == kind, "mixed-studies")
        _require(result["session"] not in seen, "duplicate-session")
        seen.add(result["session"])
        for edge, row in totals.items():
            choices = result["preferences"][edge]
            for choice, count in choices.items():
                row["comparisons"][choice] += count
            control = result["identicalPairs"][edge]
            row["controls"][control] += 1
            row["repeatsByControl"][control][_repeat(choices)] += 1
    _require(seen, "missing-session")
    return dict(format=output, manifest=manifest, sessions=len(seen), edges=totals)


def adjacent_clips(takes, hashes, node, workers):
    _require(len(workers) == 2 and all(p.is_absolute() for p in workers),
             "absolute-worker-path-required")
    clips = {}
    for singer, start in STARTS.items():
        source = takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(sys.stderr):
            root = Path(tmp)
            reports = verify_motion(source, hashes[source.name], start, root, node)
            for (name, order), report in zip((("wet", "down-up"), ("reverse", "up-down")),
                                             reports, strict=True):
                folder = root/name
                pcm = check_adjacent(source, folder, report, node, *workers)
                baseline = (folder/"preview.wav").read_bytes()
                if pcm == baseline[44:]:
                    continue
                cut = report["spans"][1]["startFrame"]
                edge = f"{singer}@{cut}:{order}"
                _require(edge in ADJACENT_EDGES, "unexpected-adjacent-edit")
                clips[edge+"/baseline"] = clip(baseline, cut)
                clips[edge+"/trial"] = clip(baseline[:44]+pcm, cut)
    return clips


def prepare(takes, folder, node, transitions=False, *, fades=False, adjacent=None):
    _require(sum((transitions, fades, adjacent is not None)) <= 1, "mixed-studies")
    _require(not folder.exists(), "output-exists")
    refs = _json(_document(EXAMPLES/"pitch_listen.json"))["results"]
    hashes = {row["file"]: row["sourceSha256"] for row in refs}
    if adjacent is not None:
        return publish(folder, adjacent_clips(takes, hashes, node, adjacent), ADJACENT)
    clips = {}
    if transitions or fades:
        for singer, start, left, right, kind in CASES:
            source = takes/(singer+"_long_straight_a.wav")
            with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(sys.stderr):
                root = Path(tmp)
                pair = check_edges(source, hashes[source.name], start, left, right, kind, root, node)
                clips.update(transition_clips(singer, start, source.read_bytes(), root, pair, fades=fades))
        return publish(folder, clips, FADES if fades else TRANSITION)
    for singer, frames in CENTERS.items():
        source = takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            check(source, hashes[source.name], frames[0], root, node)
            clips.update(excerpts(singer, (root/"dry/preview.wav").read_bytes(),
                                  (root/"2/preview.wav").read_bytes()))
    return publish(folder, clips)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("prepare")
    create.add_argument("takes", type=Path)
    create.add_argument("folder", type=Path)
    create.add_argument("--node", default="node")
    modes = create.add_mutually_exclusive_group()
    modes.add_argument("--transitions", action="store_true", help="center on measured step increases")
    modes.add_argument("--fades", action="store_true", help="compare fades at the same pitch shift")
    modes.add_argument("--adjacent", type=Path, nargs=2, metavar=("PITCH", "EDGE"),
                       help="compare opposite adjacent shifts using two trusted absolute worker paths")
    read = commands.add_parser("decode")
    read.add_argument("key", type=Path)
    read.add_argument("answers", type=Path)
    repeat = commands.add_parser("reissue")
    repeat.add_argument("review", type=Path)
    repeat.add_argument("folder", type=Path)
    sides = commands.add_parser("sides", help="isolate each fade in an adjacent review")
    sides.add_argument("review", type=Path)
    sides.add_argument("folder", type=Path)
    summary = commands.add_parser("summarize")
    summary.add_argument("--pair", nargs=2, type=Path, action="append", required=True,
                         metavar=("KEY", "ANSWERS"))
    args = parser.parse_args()
    if args.action == "prepare":
        print(prepare(args.takes, args.folder, args.node, args.transitions, fades=args.fades,
                      adjacent=args.adjacent))
    elif args.action == "reissue":
        print(reissue(args.review, args.folder))
    elif args.action == "sides":
        print(publish(args.folder, side_clips(args.review), SIDES))
    elif args.action == "summarize":
        print(json.dumps(summarize((_json(_document(k)), _json(_document(r)))
                                   for k, r in args.pair), indent=2))
    else:
        print(json.dumps(decode(_json(_document(args.key)), _json(_document(args.answers))), indent=2))
