"""Run independent, reproducible timing checks against both local SDK routes."""
import json
import capability_routes as cr
from lite_timing_oracle import core_rows, expected_rows

CASES = {
    "seven": [(0, 10080), (0, 6720), (6720, 6721), (7039, 7040), (7040, 7041),
              (7041, 7041), (7760, 10079), (10079, 10080), (10080, 10081)],
    "five": [(0, 3600), (0, 240), (960, 1200), (1200, 1440), (1440, 2400),
             (2399, 2401), (2400, 2592), (2592, 3600), (3600, 3601)],
}


FIELDS = ("noteId", "clipId", "startTick", "endTick", "pitch", "velocity")
HINTS = {
    cr.CORE: "Check section offsets and exact quarter-to-tick expansion.",
    cr.LITE: "Check strict collapse against original section-local fractions.",
    cr.NOTES: "Check half-open intersection and retain the complete gate.",
}


def difference(expected, observed):
    """Compare in authored order, preserving duplicate notes and JSON types."""
    if not isinstance(observed, list):
        raise ValueError("expected note rows")
    for index, (before, after) in enumerate(zip(expected, observed)):
        if not isinstance(after, list) or len(after) != len(FIELDS):
            return dict(row=index, field="shape", expected=before, observed=after)
        for field, a, b in zip(FIELDS, before, after):
            if type(a) is not type(b) or a != b:
                return dict(row=index, field=field, expected=a, observed=b)
    if len(expected) != len(observed):
        return dict(row=min(len(expected), len(observed)), field="count",
                    expected=len(expected), observed=len(observed))
    return None


def review_candidate(first, expected):
    delta = first["evaluation"]
    field = delta["field"]
    hint = HINTS[first["target"]]
    if field in ("noteId", "clipId", "pitch", "velocity", "shape"):
        hint = "Check authored order, identifiers and literal note fields without defaults."
    candidate = dict(kind="review-only", feature=first["feature"], hint=hint)
    if field in ("startTick", "endTick") and type(delta["observed"]) is int:
        # A local regression target, never a global timing adjustment.
        row = expected[delta["row"]]
        candidate["regressionTarget"] = dict(noteId=row[0], clipId=row[1], field=field,
                                             expectedTick=delta["expected"],
                                             errorTicks=delta["observed"] - delta["expected"])
    return candidate


def assess(source, window, overrides=None):
    expected = expected_rows(source, window)

    def inspect_step(target, data):
        if target == cr.CORE:
            rows = core_rows(data, window)
        elif target == cr.LITE:
            rows = expected_rows(data, window)
        elif target == cr.NOTES:
            rows = json.loads(data)
        else:
            raise ValueError("unsupported timing checkpoint")
        return difference(expected, rows)

    report = cr.probe(source, window, inspect_step=inspect_step, overrides=overrides)
    findings = []
    failures = []
    checkpoints = 0
    for run in report["runs"]:
        steps = run["steps"]
        if "failure" in run:
            failures.append(dict(features=run["planned"], **run["failure"]))
            steps = steps[:-1]
        checkpoints += len(steps)
        first = next((s for s in steps if s["evaluation"] is not None), None)
        if first is not None:
            findings.append(dict(features=run.get("planned") or [s["feature"] for s in steps],
                                 expected=expected, observed=run["rows"],
                                 firstDivergence=first,
                                 finalMatches="failure" not in run and steps[-1]["evaluation"] is None,
                                 candidate=review_candidate(first, expected)))
    return dict(window=window, routeAgreement=report["agree"] if not failures else None,
                checks=len(report["runs"]) - len(failures), failures=failures,
                checkpoints=checkpoints, findings=findings,
                passed=not failures and not findings and report["agree"])


def fixtures():
    return tuple((name, (cr.ROOT / "sdk/fixtures" / f"routes-{name}.ostfl").read_bytes(),
                  tuple(windows)) for name, windows in CASES.items())


def audit(inputs=None, overrides=None):
    results = []
    for name, source, windows in fixtures() if inputs is None else inputs:
        results.append(dict(file=f"routes-{name}.ostfl", sha256=cr.digest(source),
                            windows=[assess(source, w, overrides) for w in windows]))
    checks = [item for song in results for item in song["windows"]]
    profile = cr.sdk.describe_capabilities()
    return dict(evaluator="lite-timing/3", profileSha256=cr.digest(profile),
                implementation=json.loads(profile)["implementation"], results=results,
                windows=len(checks), comparisons=sum(x["checks"] for x in checks),
                checkpoints=sum(x["checkpoints"] for x in checks),
                failedRoutes=sum(len(x["failures"]) for x in checks),
                passed=bool(checks) and all(x["passed"] for x in checks))


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
