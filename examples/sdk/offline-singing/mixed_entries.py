"""Example host policy for adjacent lyric vowels collapsed by an explicit IPA map."""
import json
from pathlib import Path
import sys

from continuous import COMPACT, RATE, _can_repeat
from negotiate import exchange, run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _map_phones, _read_map
from ostf_sdk._singing_transport import _VERSION

HERE = Path(__file__).resolve().parent
BASE = [sys.executable, str(HERE / "continuous.py"), "--singer"]
OPTIONS = ["--glottal", "--soft-s", "--soft-onset", "--sibilant", "--legato",
           "--phrase-dynamics", "--vowel-entry", "--short-rest", "--rest-entry",
           "--rest-dynamics", "--friction-clock", "--breath-variation"]
FULL = BASE + ["extended"] + OPTIONS
SMALL = BASE + ["compact"] + OPTIONS
LINE = ["--close-support", "--close-join", "--curve-join", "--vibrato", "--vibrato-join",
        "--vibrato-level", "--phrase-join", "--syllable-slide", "--vowel-blend",
        "--vowel-level", "--rest-entry-level"]


def mapping(command):
    # Only the bundled compact singer uses the bundled approximation policy.
    caps = exchange(command, dict(protocol=_VERSION, operation="capabilities"))
    rows = json.loads((HERE / "compact.json").read_bytes())["engines"]["formants-compact/1"]
    return caps, json.dumps(dict(format="ipa-map/1", engines={caps["engineId"]: rows})).encode()


def entries(request, caps, policy, *, brief=False):
    projected, decisions = _map_phones(request, caps, _read_map(policy))
    notes = {n["id"]: n for n in request["notes"]}
    phones = projected["phonemes"]
    ids = []
    for i, right in enumerate(phones[1:], 1):
        left = phones[i-1]
        a, b = decisions[i-1:i+1]
        # Only equal mapped close vowels qualify below 100 ms. Keep
        # the renderer's distinct-note, lyric, namespace and timing guards.
        tract = COMPACT.get(right["symbol"])
        minimum = RATE//20 if brief and tract and tract[0] < 400 else RATE//10
        if (left["alphabet"] == "ipa" and right["symbol"] in COMPACT
                and a["source"] != b["source"] and "approximation" in (a["action"], b["action"])
                and _can_repeat(left, right, notes, minimum=minimum)):
            ids.append(right["id"])
    return ids


def sing(source, folder, prior=None, separate=True, slide=False):
    lead = next(r for r in _requests(source) if r["voice"]["id"] == "voice.lead")
    caps, policy = mapping(SMALL)
    command = SMALL.copy()
    if separate:
        for event_id in entries(lead, caps, policy):
            command.append("--reattack="+event_id)
        if command != SMALL:
            if slide:
                command.append("--reentry-slide")
            # Articulation is part of engine identity. Bind the same four
            # explicit rules to the final negotiated engine, never a wildcard.
            caps, policy = mapping(command)
            if sorted(entries(lead, caps, policy)) != caps["reattackEvents"]:
                raise ValueError("changed projection after articulation selection")
    return run(source, folder, FULL, routes={"voice.lead": command}, strict=True,
               mix=True, ipa_map=policy, reuse=prior)


def line_route(lead, singer):
    """Bind the line controls and the compact IPA rules to the selected engine."""
    if singer == "extended":
        return FULL+LINE, None
    if singer == "compact-wide":
        # Use the native inventory. No compact fallback or inferred attacks.
        return (BASE+[singer]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                             "--vowel-core", "--short-close-support"]), None
    if singer != "compact":
        raise ValueError("unknown line singer")
    command = SMALL+LINE
    caps, policy = mapping(command)
    ids = entries(lead, caps, policy, brief=True)
    if ids:
        command += ["--reattack="+v for v in ids]
        command += ["--reentry-slide", "--reattack-support", "--wide-reentry-slide",
                    "--slide-landing", "--close-reattack", "--brief-reattack", "--reattack-core"]
        caps, policy = mapping(command)
        if ids != entries(lead, caps, policy, brief=True) or sorted(ids) != caps["reattackEvents"]:
            raise ValueError("changed projection after line articulation selection")
    return command, policy


def sing_line(source, folder, singer, prior=None):
    lead = next(r for r in _requests(source) if r["voice"]["id"] == "voice.lead")
    command, policy = line_route(lead, singer)
    return run(source, folder, FULL, routes={"voice.lead": command}, strict=True,
               mix=True, ipa_map=policy, reuse=prior)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("score", type=Path)
    parser.add_argument("folder", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--reentry-slide", action="store_true")
    mode.add_argument("--line", choices=("compact", "compact-wide", "extended"))
    args = parser.parse_args()
    source = args.score.read_bytes()
    reports = (sing_line(source, args.folder, args.line) if args.line
               else sing(source, args.folder, slide=args.reentry_slide))
    print(json.dumps(reports[0].get("ipaDecisions", []), ensure_ascii=True, indent=2))
