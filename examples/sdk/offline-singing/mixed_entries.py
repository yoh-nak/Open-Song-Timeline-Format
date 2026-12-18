"""Example host policy for adjacent lyric vowels collapsed by an explicit IPA map."""
import json
from pathlib import Path
import sys

from continuous import COMPACT, _can_repeat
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


def mapping(command):
    # Only the bundled compact singer uses the bundled approximation policy.
    caps = exchange(command, dict(protocol=_VERSION, operation="capabilities"))
    rows = json.loads((HERE / "compact.json").read_bytes())["engines"]["formants-compact/1"]
    return caps, json.dumps(dict(format="ipa-map/1", engines={caps["engineId"]: rows})).encode()


def entries(request, caps, policy):
    projected, decisions = _map_phones(request, caps, _read_map(policy))
    notes = {n["id"]: n for n in request["notes"]}
    phones = projected["phonemes"]
    ids = []
    for i, right in enumerate(phones[1:], 1):
        left = phones[i-1]
        a, b = decisions[i-1:i+1]
        if (left["alphabet"] == "ipa" and right["symbol"] in COMPACT
                and a["source"] != b["source"] and "approximation" in (a["action"], b["action"])
                and _can_repeat(left, right, notes)):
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


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or (len(sys.argv) == 4 and sys.argv[3] != "--reentry-slide"):
        raise SystemExit("mixed_entries.py SCORE.ostf OUTPUT_FOLDER [--reentry-slide]")
    reports = sing(Path(sys.argv[1]).read_bytes(), Path(sys.argv[2]), slide=len(sys.argv) == 4)
    print(json.dumps(reports[0]["ipaDecisions"], ensure_ascii=True, indent=2))
