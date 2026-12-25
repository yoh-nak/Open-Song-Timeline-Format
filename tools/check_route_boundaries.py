"""Local half-open selection experiments, limited to the two reviewed fixtures."""
import argparse
import json

import check_route_holdout as hold
from route_history import encode


# Expected membership in authored row order, independent of the selector under test.
GATES = (
    (4320, 4880, [1]), (4879, 4881, [0, 1, 2]), (4880, 4881, [0, 2]),
    (4880, 4880, []), (5360, 5760, [2]), (5760, 6000, []),
    (6000, 7200, [3]), (7200, 7201, []),
)
POINTS = (
    (0, 480, []), (480, 720, [0]), (719, 721, [1]), (720, 720, []),
    (720, 960, [1]), (721, 960, []), (960, 961, [2]), (961, 1200, []),
)


def select(rows, left, right, gates, faulty=False):
    if not 0 <= left <= right:
        raise ValueError("invalid interval")
    if faulty:
        # Simulate onset-only selection with reversed endpoint inclusion.
        return [r for r in rows if left < (r[2] if gates else r["startTick"]) <= right]
    if gates:
        return [r for r in rows if max(left, r[2]) < min(right, r[3])]
    return [r for r in rows if left <= r["startTick"] < right]


def differences(expected, actual, gates):
    def key(row):
        return row[0] if gates else row["id"]

    original = {key(r): r for r in expected}
    if len(original) != len(expected):
        raise ValueError("ambiguous expected identities")
    ids = [key(r) for r in actual]
    common = [i for i in ids if i in original]
    return dict(missing=[i for i in original if i not in ids],
                extra=[i for i in ids if i not in original],
                duplicates=sorted({i for i in ids if ids.count(i) > 1}),
                changed=[key(r) for r in actual if key(r) in original
                         and encode(r) != encode(original[key(r)])],
                reordered=list(dict.fromkeys(common)) != [i for i in original if i in common])


def check_window(full, observed, expected, left, right, gates):
    before = differences(expected, observed, gates)
    # Only propose a new selection for a pure membership error. Never overwrite
    # an edited value, duplicate, unknown event or reordered selection.
    known = differences(full, observed, gates)
    safe = not any(known[k] for k in ("extra", "duplicates", "changed", "reordered"))
    candidate = select(full, left, right, gates) if safe else None
    after = differences(expected, candidate, gates) if safe else None
    return dict(window=[left, right], before=before, after=after,
                eligible=safe and not any(after.values()))


def experiment(gates):
    path, authored, cases = ((hold.LITE, hold.NOTES, GATES) if gates
                             else (hold.MIDI, hold.MESSAGES, POINTS))
    data = (hold.cr.ROOT / path).read_bytes()

    def read(left, right):
        if gates:
            return json.loads(hold.cr.read_notes(data, (left, right)))
        return [hold.core.message(r) for r in hold.cr.sdk.read_core_midi_event_window(
            data, "lead", "bend", left, right, len(data), 2000)]

    full = read(0, max(end for _, end, _ in cases))
    if encode(full) != encode(authored):
        raise ValueError("full selection does not match authored source")
    results = []
    for left, right, indices in cases:
        expected = [authored[i] for i in indices]
        control = read(left, right)
        trial = select(full, left, right, gates, faulty=True)
        item = check_window(full, trial, expected, left, right, gates)
        item["controlMatches"] = encode(control) == encode(expected)
        results.append(item)
    return dict(file=path, sha256=hold.cr.digest(data), windows=results,
                missing=sum(len(w["before"]["missing"]) for w in results),
                extra=sum(len(w["before"]["extra"]) for w in results),
                affected=sum(any(w["before"].values()) for w in results),
                passed=all(w["controlMatches"] and w["eligible"] for w in results))


def audit(key, directory=hold.history.STORE):
    prior = hold.check(key, directory)
    if not prior["passed"]:
        raise ValueError("timing checks failed")
    results = [experiment(True), experiment(False)]
    if [(r["file"], r["sha256"]) for r in results] != [
            (r["file"], r["sha256"]) for r in prior["results"]]:
        raise ValueError("source changed since timing check")
    return dict(contract="local-route-boundaries/1", record=key, synthetic=True,
                reviewOnly=True, results=results,
                passed=all(r["passed"] and r["missing"] > 0 and r["extra"] > 0 for r in results))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", help="local-cross-history/1 record ID")
    args = parser.parse_args()
    report = audit(args.id)
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
