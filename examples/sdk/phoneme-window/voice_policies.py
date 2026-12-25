"""Bind saved pronunciation edits to voice-specific offline-singing policies."""
import json

from batch import _rebuild
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _voice_choices


def _encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()


def voice_policies(source, journal, selections):
    """Return reconstructed score bytes and ipa-choice/5 bytes keyed by voice ID.

    Each voice selects edit indices. Repeated units give an explicit ranking.
    No automatic choice from an unselected variant or a different voice.
    """
    if not isinstance(selections, dict) or not selections:
        raise ValueError("expected voice selections")
    score, variants = _rebuild(source, journal)
    raw = _encode(score)
    requests = _requests(raw)
    by_voice = {r["voice"]["id"]: r for r in requests}
    policies = {}
    for voice, indices in selections.items():
        if voice not in by_voice:
            raise ValueError("unknown voice")
        if (not isinstance(indices, list) or not indices
                or any(type(i) is not int or not 0 <= i < len(variants) for i in indices)
                or len(set(indices)) != len(indices)):
            raise ValueError("invalid edit selection")
        groups = {}
        for event in by_voice[voice]["phonemes"]:
            groups.setdefault(event["unit_id"], []).append(event)
        rows = {}
        for index in indices:
            uid, variant = variants[index]
            if variant["alphabet"] != "ipa" or "namespace" in variant:
                raise ValueError("expected unqualified IPA for " + uid)
            if uid not in groups:
                raise ValueError("missing timed unit: " + voice + "/" + uid)
            events = groups[uid]
            if uid not in rows:
                rows[uid] = dict(voiceId=voice, unitId=uid, language=variant["language"],
                                 eventIds=[e["id"] for e in events],
                                 sourceSymbols=[e["symbol"] for e in events], candidates=[])
            if rows[uid]["language"] != variant["language"]:
                raise ValueError("mixed candidate languages for " + uid)
            rows[uid]["candidates"].append(variant["symbols"])
        policies[voice] = _encode(dict(format="ipa-choice/5",choices=list(rows.values())))
    # Require the same event positions and consonants as the offline host.
    _voice_choices(requests, policies, {})
    return raw, policies


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def main():
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("journal", type=Path)
    parser.add_argument("selections", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--boundaries", type=Path, help="move event boundaries, lead-ins or pre-rest releases in score ticks")
    args = parser.parse_args()
    try:
        inputs = [json.loads(p.read_bytes(), object_pairs_hook=_unique)
                  for p in (args.score, args.journal, args.selections)]
        raw, policies = voice_policies(*inputs)
        if args.boundaries:
            from boundaries import adjust_boundaries
            changes = json.loads(args.boundaries.read_bytes(), object_pairs_hook=_unique)
            raw, report = adjust_boundaries(raw, changes)
        args.output.mkdir(parents=True, exist_ok=False)
        (args.output/"selected.ostf").write_bytes(raw)
        if args.boundaries:
            (args.output/"boundaries.json").write_bytes(_encode(report))
        files = {}
        for i, (voice, data) in enumerate(policies.items()):
            # Voice IDs are data only and never become paths or commands.
            files[voice] = f"{i}.choices.json"
            (args.output/files[voice]).write_bytes(data)
        (args.output/"voices.json").write_bytes(_encode(files))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
