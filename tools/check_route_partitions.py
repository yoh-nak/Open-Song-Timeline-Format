"""Check adjacent read windows on two fixed scores. No edits or playback."""
from dataclasses import dataclass
import json

import capability_routes as cr
import check_route_core as core
from lite_timing_oracle import expected_rows
from route_history import encode

LITE = "sdk/fixtures/routes-six.ostfl"
CORE = "examples/sdk/stacked-notes.ostf"
CUTS = (0, 320, 321, 1919, 1920, 2880, 2881, 3360, 5760)


@dataclass(frozen=True)
class Binding:
    revision: str
    source: cr.sdk.ArtifactIdentity
    scope: tuple
    ppq: int


@dataclass(frozen=True)
class CachedWindow:
    binding: Binding
    start: int
    end: int
    rows: bytes


class StaleWindow(ValueError):
    pass


def checked_parts(binding, edges, pieces):
    """Validate all identities against the requested revision before decoding any row."""
    if (len(edges) < 2 or len(pieces) != len(edges) - 1
            or any(type(x) is not int or x < 0 for x in edges)
            or any(a >= b for a, b in zip(edges, edges[1:]))):
        raise ValueError("invalid adjacent windows")
    for i, item in enumerate(pieces):
        if item.binding != binding:
            raise StaleWindow(f"stale source or scope at part {i}")
        if (item.start, item.end) != (edges[i], edges[i + 1]):
            raise StaleWindow(f"wrong interval at part {i}")
    return [json.loads(item.rows) for item in pieces]


def join(parts, order, gates):
    """Keep full note gates once, preserving IDs and the source's order."""
    seen = {}
    for rows in parts:
        local = set()
        for row in rows:
            key = row[0] if gates else row["id"]
            if key in local or (not gates and key in seen):
                raise ValueError("duplicate row")
            if key in seen and encode(seen[key]) != encode(row):
                raise ValueError("conflicting gate")
            local.add(key)
            seen[key] = row
    if len(order) != len(set(order)) or set(order) != set(seen):
        raise ValueError("missing or unexpected identity")
    if not gates and list(seen) != order:
        raise ValueError("message order changed")
    return [seen[key] for key in order]


def windows(path, data, revision):
    """Return independent expected and measured (gates, points) for each interval."""
    if not isinstance(revision, str) or not revision.strip():
        raise ValueError("explicit revision required")
    original = cr.sdk.ByteSequence.capture(data, cr.MAX_BYTES)
    data = original.copy_bytes()
    score = json.loads(data)
    if path == LITE:
        binding = Binding(revision, original.identify(), (path, "lite.melody"), 960)

        def read(left, right):
            expected = (expected_rows(data, (left, right)), [])
            actual = (json.loads(cr.read_notes(data, (left, right))), [])
            return expected, CachedWindow(binding, left, right, encode(actual))
        ids = [f"lite.note.{i}.{j}" for i, section in enumerate(score["sections"], 1)
               for j in range(1, len(section.get("notes", [])) + 1)]
        return CUTS, read, (ids, []), binding
    if path != CORE or (score["format"], score["version"], score["ppq"]) != ("OSTF", "6.0.0", 24000):
        raise ValueError("unsupported fixture")
    track, = score["tracks"]
    clip, = track["clips"]
    binding = Binding(revision, original.identify(), (path, track["id"], clip["id"]), score["ppq"])

    def read(left, right):
        expected = core.expected(clip, (left, right))
        notes = cr.sdk.read_core_note_window(data, left, right, len(data), 2000, track["id"], clip["id"])
        events = cr.sdk.read_core_midi_event_window(data, track["id"], clip["id"], left, right, len(data), 2000)
        gates = [[n.id, n.start_tick, n.end_tick, n.pitch, n.velocity] for n in notes]
        return expected, CachedWindow(binding, left, right, encode((gates, [core.message(e) for e in events])))
    events = sorted(clip["midiEvents"], key=lambda e: (e["start"], e.get("order", 0)))
    return tuple(range(9)), read, ([n["id"] for n in clip["notes"]], [e["id"] for e in events]), binding


def verify(cuts, read, order, binding):
    if not 3 <= len(cuts) <= 12 or any(a >= b for a, b in zip(cuts, cuts[1:])):
        raise ValueError("invalid split grid")
    cache = {}
    errors = []
    for i, left in enumerate(cuts):
        for right in cuts[i + 1:]:
            expected, item = read(left, right)
            actual, = checked_parts(binding, [left, right], [item])
            if encode(expected) != encode(actual):
                errors.append(dict(window=[left, right], expected=expected, observed=actual))
            cache[left, right] = item
    if errors:
        return dict(passed=False, errors=errors, partitions=0, windows=len(cache))
    full, = checked_parts(binding, [cuts[0], cuts[-1]], [cache[cuts[0], cuts[-1]]])
    count = 1 << (len(cuts) - 2)
    naive_failures = 0
    for mask in range(count):
        edges = [cuts[0], *(x for i, x in enumerate(cuts[1:-1]) if mask & (1 << i)), cuts[-1]]
        pieces = checked_parts(binding, edges, [cache[a, b] for a, b in zip(edges, edges[1:])])
        naive = tuple([row for part in pieces for row in part[k]] for k in range(2))
        naive_failures += encode(naive) != encode(full)
        try:
            merged = tuple(join([p[k] for p in pieces], order[k], k == 0) for k in range(2))
        except ValueError as exc:
            errors.append(dict(edges=edges, error=str(exc)))
            continue
        if encode(merged) != encode(full):
            errors.append(dict(edges=edges, error="joined selection differs"))
    return dict(passed=not errors, errors=errors, partitions=count, windows=len(cache),
                naiveFailures=naive_failures, notes=len(full[0]), messages=len(full[1]))


def revision_trials(path, data, cuts, read, binding):
    # Retag the exact bytes, then change only the title while reusing the original label.
    score = json.loads(data)
    title = (score if path == LITE else score["song"])["title"].encode()
    edited = data.replace(title, title.swapcase(), 1)
    if edited == data or len(edited) != len(data):
        raise ValueError("expected equal-length title substitution")
    variants = {"revision": windows(path, data, "fixture-2"),
                "source": windows(path, edited, binding.revision)}
    rejected = {name: 0 for name in variants}
    for middle in cuts[1:-1]:
        edges = [cuts[0], middle, cuts[-1]]
        left = read(edges[0], middle)[1]
        right = read(middle, edges[-1])[1]
        for name, (_, other, _, _) in variants.items():
            stale = other(middle, edges[-1])[1]
            if stale.rows != right.rows:
                raise ValueError("expected identical rows in revision trial")
            try:
                checked_parts(binding, edges, [left, stale])
            except StaleWindow:
                rejected[name] += 1
    return rejected


def audit():
    results = []
    for path in (LITE, CORE):
        data = (cr.ROOT / path).read_bytes()
        cuts, read, order, binding = windows(path, data, "fixture-1")
        result = verify(cuts, read, order, binding)
        rejected = revision_trials(path, data, cuts, read, binding)
        result["passed"] &= all(n == len(cuts) - 2 for n in rejected.values())
        results.append(dict(file=path, **binding.source.as_dict(), revision=binding.revision,
                            ppq=binding.ppq, cuts=cuts, rejected=rejected, **result))
    return dict(contract="local-route-partitions/2", reviewOnly=True, results=results,
                passed=all(r["passed"] for r in results))


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
