"""Paired local timing experiment. Only pass trusted in-process functions."""
import json

import check_route_timing as timing


def compare(baseline, candidate):
    inputs = timing.fixtures()
    before = timing.audit(inputs, baseline)
    after = timing.audit(inputs, candidate)
    if before["profileSha256"] != after["profileSha256"]:
        raise ValueError("implementation profile changed")
    if not inputs or any(not windows for _, _, windows in inputs):
        raise ValueError("missing comparison cases")
    changes = []
    for left, right in zip(before["results"], after["results"], strict=True):
        if left["sha256"] != right["sha256"] or left["file"] != right["file"]:
            raise ValueError("different source")
        for old, new in zip(left["windows"], right["windows"], strict=True):
            if old["window"] != new["window"]:
                raise ValueError("different window")
            if old["failures"] or new["failures"]:
                changes.append(dict(file=left["file"], window=old["window"], outcome="incomplete"))
            elif old["passed"] != new["passed"]:
                changes.append(dict(file=left["file"], window=old["window"],
                                    outcome="resolved" if new["passed"] else "regressed"))
    # Even a lower failure count is insufficient if any candidate window failed.
    if not after["passed"]:
        decision = "reject"
    elif before["failedRoutes"]:
        decision = "incomplete-baseline"
    elif before["passed"]:
        decision = "no-measured-gain"
    else:
        decision = "review"
    return dict(contract="local-timing-comparison/1", decision=decision,
                changes=changes, baseline=before, candidate=after)


def delayed_reader(data, window):
    """Synthetic shared fault for the CLI demonstration only."""
    rows = json.loads(timing.cr.read_notes(data, window))
    for row in rows:
        row[2] += 1
    return json.dumps(rows).encode()


if __name__ == "__main__":
    reader = timing.cr.LOCAL[-1].feature
    result = compare({reader: delayed_reader}, {})
    result["experiment"] = "synthetic +1 tick onset versus unchanged SDK"
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["decision"] == "review" else 1)
